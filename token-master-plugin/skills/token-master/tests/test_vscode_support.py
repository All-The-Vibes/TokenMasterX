"""VS Code Copilot packaging, agent, and diagnostic regression tests."""
import importlib.util
import json
import os
from pathlib import Path
import sys

import pytest


SKILL = Path(__file__).resolve().parents[1]
PLUGIN = SKILL.parents[1]
sys.path.insert(0, str(SKILL))


def load(name):
    spec = importlib.util.spec_from_file_location("test_vscode_" + name, SKILL / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def home(tmp_path, monkeypatch):
    copilot_home = tmp_path / "copilot home"
    monkeypatch.setenv("COPILOT_HOME", str(copilot_home))
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.delenv("TOKEN_MASTER_HOST", raising=False)
    return copilot_home


def test_agent_plugin_manifest_is_portable_and_preserves_legacy_manifest():
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    legacy = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    assert manifest["name"] == legacy["name"] == "token-master"
    assert (PLUGIN / "skills" / "token-master" / "SKILL.md").is_file()
    assert manifest["version"] == legacy["version"]


def test_copilot_agents_describe_supported_vs_unsupported_routing():
    lean = (SKILL / "agent.template.copilot.md").read_text(encoding="utf-8")
    full = (SKILL / "agent.template.copilot-full.md").read_text(encoding="utf-8")
    assert "strict-tools-list: true" in lean
    assert "target:" not in lean
    assert "'tokenmaster-nav/*', 'read', 'search', 'edit', 'execute'" in lean
    assert "does not reproduce the CLI launcher's" in lean or "Do not claim" in lean
    assert "does not apply the CLI" in full
    assert "tools: ['*']" in full
    assert "target:" not in full


def test_status_reports_ready_shared_configuration_and_limits(home, tmp_path):
    from hosts import host_home, wire_copilot_session_hook, wire_mcp
    from hosts.files import owned_file
    from copilot_status import AGENT_FILES, collect

    repo = tmp_path / "repo"
    (repo / ".git").mkdir(parents=True)
    (repo / ".token-master").mkdir()
    for name in ("graph.json", "symbols.sqlite", "brief.md"):
        (repo / ".token-master" / name).write_bytes(b"x")
    wire_mcp("copilot", "tokenmaster-nav", {
        "command": sys.executable, "args": ["navigation_mcp.py"],
        "env": {"PYTHONUTF8": "1"},
    })
    hook = {
        "type": "command", "exec": sys.executable,
        "args": ["brainspace_sessionstart.py"], "timeoutSec": 10,
    }
    wire_copilot_session_hook(home, hook)
    for profile, filename in AGENT_FILES.items():
        target = host_home("copilot") / "agents" / filename
        owned_file(target, (
            "---\nname: TokenMaster\n"
            f"strict-tools-list: {'true' if profile == 'lean' else 'false'}\n"
            "---\nUse tokenmaster-nav.\n"
        ).encode())

    status = collect(repo, "vscode")
    assert status["ready"] is True
    assert status["capabilities"] == {
        "repo_brief": True,
        "r6_navigation": True,
        "lean_agent": True,
        "full_agent": True,
        "dynamic_r2_tool_routing": False,
        "warm_cache_control": "stable-profile-only",
    }
    assert "not reproduce per-prompt R2" in "\n".join(status["limits"])
    (host_home("copilot") / "agents" / AGENT_FILES["lean"]).write_text(
        "---\nname: TokenMaster\nstrict-tools-list: true\n---\nuser edit tokenmaster-nav\n",
        encoding="utf-8",
    )
    assert collect(repo, "vscode")["capabilities"]["lean_agent"] is False


def test_status_is_diagnostic_on_malformed_config(home, tmp_path):
    from copilot_status import collect
    from hosts import config_path

    path = config_path("copilot")
    path.parent.mkdir(parents=True)
    path.write_text("{bad", encoding="utf-8")
    status = collect(tmp_path, "vscode")
    assert status["ready"] is False
    assert "error" in status["mcp"]


def test_status_parser_does_not_modify_files(home, tmp_path, capsys):
    setup = load("setup")
    rc = setup.main(["not-a-path", "--status", "--host", "copilot", "--client", "vscode"])
    assert rc == 0
    output = capsys.readouterr().out
    assert "TokenMasterX vscode status" in output
    assert not (home / "token-master").exists()


def test_live_probe_parses_host_advertised_tools_and_sanitizes_status(home):
    spec = importlib.util.spec_from_file_location(
        "vscode_copilot_probe",
        PLUGIN / "evals" / "vscode_copilot_probe.py",
    )
    probe = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(probe)
    events = "\n".join(json.dumps(event) for event in (
        {"type": "session.start", "data": {"copilotVersion": "1.0.114"}},
        {"type": "session.usage_checkpoint", "data": {"promptCacheBreakState": [
            {"models": {"gpt": {"tools": [
                {"name": "tokenmaster-nav-locate"},
                {"name": "rg"},
            ]}}}
        ]}},
        {"type": "tool.execution_start", "data": {"toolName": "tokenmaster-nav-locate"}},
    ))
    parsed = probe._parse_events(events)
    assert parsed["cli_version"] == "1.0.114"
    assert parsed["tools"] == ["tokenmaster-nav-locate"]
    assert parsed["advertised_tools"] == ["tokenmaster-nav-locate", "rg"]
    public = probe._public_status({
        "client": "vscode",
        "ready": True,
        "artifacts": {"brief": {"present": True, "path": "/private"}},
        "runtime": {"present": True},
        "navigation_server": {"present": True},
        "mcp": {"configured": True, "transport": "stdio", "tools": ["*"], "path": "/private"},
        "hooks": {"repo_brief": True},
        "agents": {"lean": {"present": True, "path": "/private"}},
        "capabilities": {},
        "limits": [],
    })
    assert "path" not in json.dumps(public)
    assert "/private" not in json.dumps(public)
