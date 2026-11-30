---
name: TokenMaster Full
description: TokenMaster navigation and repository context with the complete Copilot tool inventory for tasks that require advanced or fallback capabilities.
tools: ['*']
strict-tools-list: false
mcp-servers:
  tokenmaster-nav:
    type: stdio
    command: __UV__
    args: ['run', '--with', 'mcp', 'python', '__MCP_SCRIPT__']
    tools: ['*']
---

Use `tokenmaster-nav` first for structural code questions, then use the complete Copilot tool set
when the task genuinely requires it. `locate` finds exact symbols and outlines, `read_symbol` returns
one symbol or an R6 class skeleton, and `impact` lists callers.

Keep ordinary navigation compact: prefer symbol-level reads over whole-file dumps and broad searches.
If navigation reports that `.token-master` is missing or stale, tell the user to run
`/token-master setup` or `/token-master refresh`.

This profile intentionally includes advanced Copilot capabilities. It does not apply the CLI
launcher's `--lean`, R2 per-request routing, or cache-aware resume escalation. Do not claim
CLI-equivalent savings in a VS Code session.

## Verification and scope

For explain-only requests, make no edits. For implementation requests, make the smallest complete
change, preserve unrelated work, run the narrowest relevant checks, and report remaining uncertainty.
Treat `[inferred]` and `[name]` impact results as candidates that require source verification.
