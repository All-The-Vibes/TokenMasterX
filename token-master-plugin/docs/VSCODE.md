# TokenMasterX for VS Code Copilot

TokenMasterX's VS Code integration uses the shared **Copilot harness**. The setup does
not install a VS Code extension and does not use the deprecated editor-managed
`.vscode/mcp.json` destination. It shares `$COPILOT_HOME` configuration with Copilot
CLI, while repository data remains in `.token-master/`.

## What works in VS Code

| Capability | VS Code behavior |
| --- | --- |
| Repo brief | A shared Copilot `sessionStart` hook injects `.token-master/brief.md` on a new session. It emits no brief on resume. |
| Navigation | Native `tokenmaster-nav` MCP tools provide `locate`, `read_symbol`, and `impact`. |
| R6 class skeletons | `read_symbol` uses skeletal class projection by default. |
| Output shaping | The shared `postToolUse` hook applies TokenMaster's conservative whole-file view policy when the live host contract accepts it. |
| Lean coding profile | The `TokenMaster` custom agent exposes a stable navigation/read/search/edit/execute tool set. |
| Full fallback | `TokenMaster Full` keeps the complete Copilot tool inventory while retaining compact-navigation guidance. |
| Tokenomics | `/tokenomics` is installed as a personal Copilot skill. Its estimates depend on available local session telemetry. |

## Current limits

VS Code does not expose a supported pre-request interceptor that lets TokenMasterX
change Copilot's tool definitions on every prompt. Consequently, the VS Code integration
does **not** implement the CLI launcher's R2 per-prompt schema routing.

Likewise, TokenMasterX does not control VS Code's prompt cache or receive a public
guarantee about cache behavior. It avoids breaking the prefix itself by:

1. injecting the repo brief only for `source == "new"`;
2. keeping the selected custom agent's tool list stable;
3. avoiding resume-time TokenMaster hook output.

This is a structural safeguard, not a claim of a particular VS Code cache-hit rate.
The actual provider cache remains Copilot-owned. Status output states these limits.

## Install

1. Open the repository and select **Copilot** in the VS Code Session Target control.
2. Run **Chat: Open Customizations**, select **Plugins**, and install TokenMasterX
   from the TokenMaster marketplace. Review the plugin and workspace trust prompts.
3. Prepare the runtime described in the root [Quickstart](../../README.md#2-prepare-the-runtime-once).
4. In a new Copilot chat, run:

   ```text
   /token-master setup
   ```

5. Approve the dependency/indexing commands shown by Copilot. Setup creates
   `.token-master/`, registers native MCP and hook configuration in `$COPILOT_HOME`,
   and installs the `TokenMaster` and `TokenMaster Full` user agents.
6. Start a new chat and select **TokenMaster** from the Agent dropdown.

An existing Copilot CLI installation is reused. Do not install a second editor-only
MCP configuration. In a remote or container session, install the runtime and run
setup in the environment where the Copilot harness executes.

## Verify

Run:

```text
/token-master status
```

The status report should distinguish:

- repository artifacts (`graph.json`, `symbols.sqlite`, `brief.md`);
- the native `tokenmaster-nav` MCP registration;
- the session-start and output hooks;
- the Lean and Full agents;
- unavailable exact R2 routing and Copilot-owned cache behavior.

For a live connection check, start a new `TokenMaster` chat and ask:

```text
Use tokenmaster-nav to locate the main entrypoint in this repository.
Do not change files.
```

Expand the tool call and confirm that `locate` returned a path and line range. Then
open **Agent Customizations → Hooks** and confirm there is no `Won't run` badge for
the repository hook. File existence alone does not prove host acceptance.

The repository also includes a reproducible shared-harness functional probe at
`token-master-plugin/evals/vscode_copilot_probe.py`; the first recorded run is
summarized in `evidence/vscode-copilot-20261126/REPORT.md`. It validates actual
MCP calls, not VS Code UI or provider-cache behavior.

## Use

For ordinary coding, keep `TokenMaster` selected:

```text
Find every caller of SymbolIndex.read, explain the behavior, and update only the
affected tests.
```

The agent should use `locate` and `read_symbol` before broad search. Large classes are
returned as R6 skeletons with exact line spans, allowing a one-step targeted read.

Select `TokenMaster Full` or the standard Copilot agent for a request that explicitly
needs agents, workflows, session-history search, or Copilot documentation tools.
Copilot may retain host-required standard tools in the Lean profile. This avoids
hiding capability loss behind probabilistic model instructions.

## Refresh and uninstall

```text
/token-master refresh
/token-master status
/token-master uninstall
```

`refresh` rebuilds the graph, symbol index, and brief. A brief-only recall refresh is
available through `/token-master refresh` when the user explicitly requests only the
brief. `uninstall` removes only TokenMaster-owned agent, MCP, hook, and skill entries;
it does not recursively delete the runtime or indexed repository data.
