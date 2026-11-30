#!/usr/bin/env python
"""Functional VS Code-oriented Copilot harness probe.

This verifies the shared Copilot customizations that VS Code consumes: native MCP
configuration, user agents, and Copilot lifecycle hooks. It deliberately does
not use brainspace_copilot_bridge.py, so the probe cannot claim CLI R2 routing.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import time


PLUGIN = Path(__file__).resolve().parents[1]
SKILL = PLUGIN / "skills" / "token-master"
TASKS = (
    {
        "id": "locate-symbol",
        "prompt": (
            "Use tokenmaster-nav locate to find SymbolIndex in "
            "token-master-plugin/skills/token-master/brainspace/symbol_index.py. "
            "Return its path and line number. Do not change files."
        ),
        "tool": "tokenmaster-nav-locate",
    },
    {
        "id": "read-class-skeleton",
        "prompt": (
            "Use tokenmaster-nav read_symbol to inspect SymbolIndex and report the "
            "exact line span for _container_skeleton. Summarize its members in at "
            "most three bullets. Do not change files."
        ),
        "tool": "tokenmaster-nav-read_symbol",
    },
)


def _which(name: str) -> str:
    found = shutil.which(name)
    if not found:
        raise SystemExit(f"{name} is required")
    return str(Path(found).resolve())


def _token() -> str:
    for name in ("COPILOT_GITHUB_TOKEN", "GH_TOKEN", "GITHUB_TOKEN"):
        if os.environ.get(name):
            return os.environ[name]
    gh = _which("gh")
    result = subprocess.run(
        [gh, "auth", "token"],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    if not result.stdout.strip():
        raise SystemExit("No GitHub authentication token is available")
    return result.stdout.strip()


def _tokenizer(explicit: str | None) -> Path:
    if explicit:
        path = Path(explicit)
    else:
        candidate = os.environ.get("TOKENMASTER_TEST_TOKENIZER_FILE") or os.environ.get(
            "BRAINSPACE_TOKENIZER_FILE"
        )
        if not candidate:
            raise SystemExit("Pass --tokenizer-file or set BRAINSPACE_TOKENIZER_FILE")
        path = Path(candidate)
    path = path.resolve()
    if not path.is_file():
        raise SystemExit(f"tokenizer file not found: {path}")
    return path


def _env(home: Path, tokenizer: Path) -> dict[str, str]:
    env = dict(os.environ)
    profile = home / "profile"
    local = home / "local"
    roaming = home / "roaming"
    temp = home / "temp"
    for path in (home / "copilot", profile, local, roaming, temp):
        path.mkdir(parents=True, exist_ok=True)
    env.update({
        "HOME": str(profile),
        "USERPROFILE": str(profile),
        "APPDATA": str(roaming),
        "LOCALAPPDATA": str(local),
        "TEMP": str(temp),
        "TMP": str(temp),
        "COPILOT_HOME": str(home / "copilot"),
        "COPILOT_ALLOW_ALL": "true",
        "PYTHONUTF8": "1",
        "PYTHONIOENCODING": "utf-8",
        "BRAINSPACE_TOKENIZER_FILE": str(tokenizer),
        "TOKENMASTER_TEST_TOKENIZER_FILE": str(tokenizer),
        "GH_TOKEN": _token(),
    })
    return env


def _run(command: list[str], *, cwd: Path, env: dict[str, str], timeout: int = 900) -> dict:
    started = time.monotonic()
    result = subprocess.run(
        command,
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        stdin=subprocess.DEVNULL,
    )
    return {
        "command": command,
        "exit": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "seconds": round(time.monotonic() - started, 3),
    }


def _parse_events(stdout: str) -> dict:
    tools: list[str] = []
    advertised_tools: list[str] = []
    answer = ""
    cli_version = None
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except (TypeError, ValueError):
            continue
        if not isinstance(event, dict):
            continue
        data = event.get("data") if isinstance(event.get("data"), dict) else {}
        if event.get("type") in ("session.start", "session.resume"):
            cli_version = data.get("copilotVersion") or cli_version
        elif event.get("type") == "tool.execution_start" and data.get("toolName"):
            tools.append(str(data["toolName"]))
        elif event.get("type") == "session.usage_checkpoint":
            cache_states = data.get("promptCacheBreakState")
            if isinstance(cache_states, list) and cache_states:
                break_state = cache_states[-1] if isinstance(cache_states[-1], dict) else {}
                models = break_state.get("models")
                if isinstance(models, dict):
                    for metrics in models.values():
                        names = metrics.get("tools") if isinstance(metrics, dict) else None
                        if isinstance(names, list):
                            advertised_tools = [
                                str(item["name"]) for item in names
                                if isinstance(item, dict) and item.get("name")
                            ]
        elif event.get("type") == "assistant.message" and isinstance(data.get("content"), str):
            if data.get("phase") == "final_answer" or not answer:
                answer = data["content"].strip()
    return {
        "cli_version": cli_version,
        "tools": tools,
        "advertised_tools": advertised_tools,
        "answer_chars": len(answer),
    }


def _usage(home: Path) -> list[dict]:
    path = home / "copilot" / "session-store.db"
    if not path.is_file():
        return []
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    try:
        rows = connection.execute(
            "SELECT model, input_tokens, output_tokens, cache_read_tokens, cache_write_tokens "
            "FROM assistant_usage_events ORDER BY id"
        ).fetchall()
    finally:
        connection.close()
    return [dict(row) for row in rows]


def _public_status(status: dict) -> dict:
    return {
        "client": status["client"],
        "ready": status["ready"],
        "artifacts": {name: item["present"] for name, item in status["artifacts"].items()},
        "runtime_present": status["runtime"]["present"],
        "navigation_server_present": status["navigation_server"]["present"],
        "mcp": {
            "configured": status["mcp"]["configured"],
            "transport": status["mcp"]["transport"],
            "tools": status["mcp"]["tools"],
        },
        "hooks": status["hooks"],
        "agents": {name: item["present"] for name, item in status["agents"].items()},
        "capabilities": status["capabilities"],
        "limits": status["limits"],
    }


def static_checks() -> dict:
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    lean = (SKILL / "agent.template.copilot.md").read_text(encoding="utf-8")
    full = (SKILL / "agent.template.copilot-full.md").read_text(encoding="utf-8")
    return {
        "agent_plugin_schema": manifest.get("$schema", ""),
        "portable_plugin_name": manifest.get("name"),
        "lean_strict_tools": "strict-tools-list: true" in lean,
        "lean_excludes_advanced_tools": "read', 'search', 'edit', 'execute" in lean,
        "full_profile": "tools: ['*']" in full,
        "limitations_documented": "does not reproduce" in lean or "Do not claim" in lean,
    }


def live_probe(
    repo: Path,
    output: Path,
    python: Path,
    tokenizer: Path,
    model: str,
) -> dict:
    copilot = _which("copilot")
    graphify = _which("graphify")
    output.mkdir(parents=True, exist_ok=True)
    work_home = output / "isolated-home"
    env = _env(work_home, tokenizer)
    env["PATH"] = os.pathsep.join([
        str(Path(graphify).parent),
        str(Path(python).parent),
        str(Path(copilot).parent),
        env.get("PATH", ""),
    ])

    setup_results = []
    commands = (
        [str(python), "-B", str(SKILL / "setup.py"), str(repo), "--host", "copilot",
         "--client", "vscode", "--python", str(python)],
        [str(python), "-B", str(SKILL / "brainspace_setup.py"), "--host", "copilot",
         "--client", "vscode", "--python", str(python), "--tokenizer-file", str(tokenizer)],
    )
    for command in commands:
        result = _run(command, cwd=repo, env=env)
        setup_results.append({"script": Path(command[2]).name if len(command) > 2 else "",
                              "exit": result["exit"], "seconds": result["seconds"]})
        if result["exit"]:
            raise RuntimeError(result["stdout"] + result["stderr"])

    status_cmd = [
        str(python), "-B", str(SKILL / "copilot_status.py"), str(repo),
        "--client", "vscode", "--json", "--strict",
    ]
    status_result = _run(status_cmd, cwd=repo, env=env)
    if status_result["exit"]:
        raise RuntimeError(status_result["stdout"] + status_result["stderr"])
    status = json.loads(status_result["stdout"])

    runs = []
    model_flags = [] if model in ("", "auto", "default") else [
        "--model", model, "--reasoning-effort", "low"
    ]
    for task in TASKS:
        command = [
            copilot,
            "-p",
            task["prompt"],
            "--agent",
            "token-master",
            *model_flags,
            "--disable-builtin-mcps",
            "--allow-all-tools",
            "--no-ask-user",
            "--no-auto-update",
            "--secret-env-vars=GH_TOKEN,GITHUB_TOKEN,COPILOT_GITHUB_TOKEN",
            "--output-format",
            "json",
        ]
        result = _run(command, cwd=repo, env=env, timeout=300)
        parsed = _parse_events(result["stdout"])
        runs.append({
            "id": task["id"],
            "exit": result["exit"],
            "seconds": result["seconds"],
            "expected_tool": task["tool"],
            "expected_tool_called": task["tool"] in parsed["tools"],
            "cli_version": parsed["cli_version"],
            "tools": parsed["tools"],
            "advertised_tools": parsed["advertised_tools"],
            "answer_chars": parsed["answer_chars"],
            "error": result["stderr"][-4000:] if result["exit"] else "",
        })

    report = {
        "kind": "shared Copilot harness functional probe, not VS Code UI or cache telemetry",
        "repository": repo.name,
        "copilot": Path(copilot).name,
        "model": model,
        "static": static_checks(),
        "setup": setup_results,
        "status": _public_status(status),
        "runs": runs,
        "usage": _usage(work_home),
        "passed": bool(status["ready"])
        and all(
            run["exit"] == 0
            and run["expected_tool_called"]
            and "task" not in run["advertised_tools"]
            and "run_dynamic_workflow" not in run["advertised_tools"]
            for run in runs
        ),
        "limits": [
            "The probe runs the shared Copilot CLI harness, not the VS Code UI.",
            "It does not measure VS Code token routing, request prefix changes, or provider cache behavior.",
            "It validates MCP, hooks, agents, and R6 navigation configuration plus actual tool calls.",
        ],
    }
    (output / "report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path)
    parser.add_argument("--python", type=Path, default=Path(sys.executable))
    parser.add_argument("--tokenizer-file")
    parser.add_argument("--model", default="gpt-6-astra")
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args(argv)
    if not args.live:
        print(json.dumps(static_checks(), indent=2))
        return 0
    if args.output is None:
        raise SystemExit("--output is required with --live")
    if args.output.exists():
        raise SystemExit("output must be a new directory")
    report = live_probe(
        args.repo.resolve(),
        args.output.resolve(),
        args.python.resolve(),
        _tokenizer(args.tokenizer_file),
        args.model,
    )
    print(json.dumps({key: report[key] for key in ("kind", "passed", "runs", "limits")}, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
