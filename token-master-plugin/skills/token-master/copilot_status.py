#!/usr/bin/env python
"""Read-only TokenMaster diagnostics for Copilot CLI and VS Code Copilot."""
import argparse
import hashlib
import json
from pathlib import Path

from hosts import config_path, copilot_hook_status, copilot_session_hook_status, host_home
from hosts.config import parse, read


AGENT_FILES = {
    "lean": "token-master.agent.md",
    "full": "token-master-full.agent.md",
}


def _repo_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / ".git").exists():
            return candidate
    return start


def _artifact(path: Path) -> dict:
    return {
        "path": str(path),
        "present": path.is_file(),
        "bytes": path.stat().st_size if path.is_file() else 0,
    }


def _agent_status(path: Path) -> dict:
    result = _artifact(path)
    if result["present"]:
        text = path.read_text(encoding="utf-8", errors="replace")
        receipt = path.with_name(path.name + ".token-master-owned.json")
        owned = False
        try:
            receipt_data = parse(read(receipt).decode("utf-8"))
            owned = receipt_data.get("sha256") == hashlib.sha256(path.read_bytes()).hexdigest()
        except (OSError, ValueError, UnicodeError):
            owned = False
        result.update({
            "owned": owned,
            "name_declared": "name: TokenMaster" in text,
            "navigation_referenced": "tokenmaster-nav" in text,
            "strict_tools": "strict-tools-list: true" in text,
        })
    else:
        result.update({
            "owned": False,
            "name_declared": False,
            "navigation_referenced": False,
            "strict_tools": False,
        })
    return result


def _mcp_status(home: Path) -> dict:
    path = config_path("copilot")
    status = {"path": str(path), "configured": False, "transport": None, "tools": []}
    try:
        data = parse(read(path).decode("utf-8-sig"))
        entry = data.get("mcpServers", {}).get("tokenmaster-nav")
        if isinstance(entry, dict):
            status.update({
                "configured": True,
                "transport": entry.get("type"),
                "tools": entry.get("tools", []),
                "command": entry.get("command"),
            })
    except (OSError, ValueError, UnicodeError) as exc:
        status["error"] = str(exc)
    return status


def collect(repo: Path, client: str = "vscode") -> dict:
    repo = _repo_root(repo.resolve())
    home = host_home("copilot")
    tm_dir = repo / ".token-master"
    artifacts = {
        "graph": _artifact(tm_dir / "graph.json"),
        "symbols": _artifact(tm_dir / "symbols.sqlite"),
        "brief": _artifact(tm_dir / "brief.md"),
        "recall": _artifact(tm_dir / "recall.jsonl"),
    }
    try:
        output_hook = copilot_hook_status(home)
    except (OSError, ValueError) as exc:
        output_hook = {"error": str(exc)}
    try:
        brief_hook = copilot_session_hook_status(home)
    except (OSError, ValueError) as exc:
        brief_hook = {"error": str(exc)}
    agents = {name: _agent_status(home / "agents" / filename)
              for name, filename in AGENT_FILES.items()}
    runtime = home / "token-master" / "brainspace-runtime.json"
    server = home / "token-master" / "navigation_mcp.py"
    mcp = _mcp_status(home)
    lean_ready = (
        agents["lean"]["present"]
        and agents["lean"]["owned"]
        and agents["lean"]["name_declared"]
        and agents["lean"]["navigation_referenced"]
        and agents["lean"]["strict_tools"]
    )
    full_ready = (
        agents["full"]["present"]
        and agents["full"]["owned"]
        and agents["full"]["name_declared"]
        and agents["full"]["navigation_referenced"]
    )
    core_ready = all(artifacts[name]["present"] for name in ("graph", "symbols", "brief"))
    core_ready = core_ready and mcp["configured"] and lean_ready and full_ready and bool(brief_hook is True)
    limits = [
        "Copilot, not TokenMasterX, controls the underlying prompt cache and cache telemetry.",
        "A configured MCP server or hook is not proof that a live Copilot session accepted it.",
    ]
    if client == "vscode":
        limits[0:0] = [
            "VS Code uses a stable lean agent profile; it does not reproduce per-prompt R2 schema pruning.",
            "Copilot may retain host-required standard tools even when the agent requests a strict profile.",
        ]
    else:
        limits.insert(
            0,
            "R2 routing is opt-in and exists only when Copilot CLI is launched through the TokenMaster bridge.",
        )
    return {
        "client": client,
        "repository": str(repo),
        "copilot_home": str(home),
        "ready": core_ready,
        "artifacts": artifacts,
        "runtime": _artifact(runtime),
        "navigation_server": _artifact(server),
        "mcp": mcp,
        "hooks": {
            "output_shaping": output_hook,
            "repo_brief": brief_hook,
        },
        "agents": agents,
        "capabilities": {
            "repo_brief": bool(brief_hook is True),
            "r6_navigation": mcp["configured"],
            "lean_agent": lean_ready,
            "full_agent": full_ready,
            "dynamic_r2_tool_routing": "launcher-opt-in" if client == "cli" else False,
            "warm_cache_control": "bridge-opt-in" if client == "cli" else "stable-profile-only",
        },
        "limits": limits,
    }


def render(status: dict) -> str:
    checks = {
        "runtime receipt": status["runtime"]["present"],
        "repository graph": status["artifacts"]["graph"]["present"],
        "symbol index": status["artifacts"]["symbols"]["present"],
        "repo brief": status["artifacts"]["brief"]["present"],
        "navigation MCP": status["mcp"]["configured"],
        "sessionStart brief hook": status["hooks"]["repo_brief"] is True,
        "output hook": status["hooks"]["output_shaping"] is True,
        "TokenMaster agent": status["agents"]["lean"]["present"],
        "TokenMaster Full agent": status["agents"]["full"]["present"],
    }
    lines = [
        f"TokenMasterX {status['client']} status",
        f"Repository: {status['repository']}",
        f"Copilot home: {status['copilot_home']}",
        f"Ready: {'yes' if status['ready'] else 'no'}",
    ]
    lines.extend(f"- {name}: {'yes' if value else 'no'}" for name, value in checks.items())
    if status["client"] == "vscode":
        lines.append("- dynamic R2 schema routing: unavailable in VS Code")
        lines.append("- warm-cache protection: stable profile only; Copilot owns cache behavior")
    else:
        lines.append("- dynamic R2 schema routing: opt-in through the Copilot CLI launcher")
        lines.append("- warm-cache protection: opt-in R2 bridge; Copilot still owns cache behavior")
    if status["mcp"].get("error"):
        lines.append(f"- MCP diagnostic: {status['mcp']['error']}")
    lines.extend("- " + limit for limit in status["limits"])
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default=".")
    parser.add_argument("--client", choices=("vscode", "cli"), default="vscode")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true",
                        help="exit nonzero unless all core VS Code artifacts and configuration are ready")
    args = parser.parse_args(argv)
    status = collect(Path(args.repo), args.client)
    print(json.dumps(status, indent=2) if args.json else render(status))
    return 0 if not args.strict or status["ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
