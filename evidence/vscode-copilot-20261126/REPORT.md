# VS Code Copilot support functional probe

**Date:** 2026-11-26  
**Scope:** Shared Copilot harness configuration consumed by VS Code Copilot.  
**Codebase:** latest `master` (`5fd7ded`) plus the VS Code support implementation in
this working tree.  
**Model:** `gpt-6-astra`  
**Copilot shared-harness runtime:** `1.0.114` (`--no-auto-update`)  
**Outcome:** PASS, 2/2 live tasks

## Method

`token-master-plugin/evals/vscode_copilot_probe.py` provisions an isolated
`COPILOT_HOME`, runs both TokenMaster installers with `--client vscode`, checks
the read-only status contract, and invokes GitHub Copilot with the generated
`TokenMaster` custom agent. It does **not** run
`brainspace_copilot_bridge.py --lean`, so the probe cannot attribute any result to
CLI R2 routing or cache-aware resume escalation.

## Observed results

| Task | Result | Observed tools |
| --- | --- | --- |
| Locate `SymbolIndex` without edits | PASS | `tokenmaster-nav-locate` |
| Read the R6 `SymbolIndex` skeleton and report `_container_skeleton` | PASS | `tokenmaster-nav-locate`, `tokenmaster-nav-read_symbol` |

Installer/setup status:

- native `mcp-config.json` registration: present, transport `stdio`;
- R1 repo-brief `sessionStart` hook: registered;
- output-shaping `postToolUse` hook: registered;
- `TokenMaster` Lean and `TokenMaster Full` agents: present and owned;
- `.token-master/graph.json`, `symbols.sqlite`, and `brief.md`: present;
- Lean advertised tool inventory: 13 tools; Full live check: 25 tools;
- dynamic R2 tool-schema routing: unavailable in VS Code;
- prompt-cache control: not claimed.

The two live sessions exited successfully, and the expected MCP tools were called.
This validates shared-harness installation and actual navigation tool execution.
Copilot retained host-required utility tools in the strict Lean profile, while
removing agents/workflows/session-history tools. It does not prove VS Code UI
discovery, a provider cache-hit rate, or end-to-end token savings in VS Code; those
remain manual/live follow-up checks.

## Reproduce

```powershell
$out = "<new-output-directory>"
$python = "C:\path\to\token-master-runtime\Scripts\python.exe"
& $python -B token-master-plugin\evals\vscode_copilot_probe.py `
  --live `
  --repo . `
  --output $out `
  --python $python `
  --tokenizer-file "<verified-cl100k-base.tiktoken>" `
  --model gpt-6-astra
```

The output directory must not already exist. The probe writes a sanitized
`report.json` without prompts, credentials, or absolute machine paths.
