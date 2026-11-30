# Changelog

All notable changes to TokenMaster are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project aims to follow semantic versioning.

## [Unreleased]

### Added

- VS Code Copilot agent support through the shared Copilot harness: Agent Plugins
  1.0 metadata, ownership-safe `TokenMaster` Lean and `TokenMaster Full` custom
  agents, native `mcp-config.json` / hook reuse, read-only `/token-master status`,
  VS Code installation/usage diagnostics, and an explicit support matrix separating
  repo brief + R6 MCP navigation from unsupported per-request R2 tool-schema routing
  and Copilot-owned prompt-cache control.

- R2 zero-network distilled local capability router, symmetric pragmatic discourse deixis, and 2-stage warm-cache Bayes
  resume escalation (`brainspace/local_router.py`, `brainspace/local_router_weights.py`, `--router {auto,regex,r2,md1}` /
  `TOKENMASTER_ROUTER`, `--resume-escalate {off,v1,r2}` / `TOKENMASTER_RESUME_ESCALATE`, `router` + `router_ms` telemetry
  in `brainspace_copilot_bridge.py`, and `--local-only` 3-way benchmark in `evals/md1_routing_eval.py`), evaluated across
  two sequential pre-registered multi-turn live studies (`160` 3-turn sessions / `480` launches across `start` →
  `--resume <id>` → `--continue`, `0` aborts, `100%` offline verification on `tm_r2`) on Copilot CLI `1.0.112`
  (`gpt-6-astra`, this repository `@ a9275d8d`): a `24.7 KB` zlib-compressed `int16` 7-family classifier (`1.000` recall on
  both `29/29` `CASES` and `13/13` `HELD_OUT` at `0.060 ms` standalone median) suppresses intra-session `"Turn 1"` / `"that
  response"` false positives on `session_store_sql`, boosts non-quoted cross-session history markers, and weighs mid-session
  capability-miss loss against actual cached-prefix rewrite cost from `<COPILOT_HOME>/session-store.db`. Round 1 ($k = 1$,
  $\alpha_1 = 0.0304$, `evidence/r2-stateful-routing-20261120/`, `64` sessions / `192` launches across `4` arms) passed all
  `3` primary Holm tests (`−37.43%` cold USD and `−50.44%` raw tokens vs `stock`, `22.6x` faster routing vs cloud `MD-1`,
  and `7/8` mid-session capability recall vs `0/8` on default `tm_locked`). Confirmation Round 2 ($k = 2$, $\alpha_2 =
  0.0076$, `evidence/r2-stateful-routing-confirm-20261120/`, `96` sessions / `288` launches across `32` fresh workflows,
  `max_jaccard = 0.533 < 0.55`) passed `3/4` Holm-Bonferroni hypotheses (`H1`: `−37.87%` cold USD and `−50.11%` raw tokens
  vs `stock`, Holm $p = 2.79 \times 10^{-9}$; `H2`: `36.49 ms` vs `914.47 ms` live launcher median, **`25.1x` faster**,
  Holm $p = 1.86 \times 10^{-9}$; `H4`: **`−24.97%` resumed Turn 2+3 billed USD vs `tm_md1_v1`**, `$0.1852 → $0.1390`, Holm
  $p = 0.0122$, `0` unneeded mid-session tool mutations vs `6`, `−46.2%` on intra-session deixis workflows) and passed
  `Bet.lean`'s exact integer `max-bet-v1` token gate against `stock` (`wealth = 1.0162 >= 1.0` vs `0.4995` for `tm_md1_v1`),
  while recording `harm_count = 2` vs `Gate.lean` limit `1` (`C21`, `C24`, `decision = "not_certified"`); `--router auto`
  and `--resume-escalate off` remain the conservative defaults.

- R6 skeletal class projection and `@overload` 1-step resolution in `read_symbol` (`brainspace/symbol_index.py`,
  `navigation_mcp.py`, and default `--class-skeleton r6` / `--class-skeleton v1` in `setup.py`, preserving `NavCap.lean`
  `OUTPUT_BUDGET = 2,400`), evaluated across two sequential pre-registered 3-arm live studies (`150` sessions, `150/150`
  passed) on Copilot CLI `1.0.112` (`gpt-6-astra`, this repository `@ dcd73c4a` and `pallets/click` `8.1.8 @ 934813e4`):
  oversized containers (`> 120` lines) project header + class attributes + full `__init__`/`__new__`/`__post_init__` (`<=
  80` lines) + 1-line member signatures with exact `Lstart-end` spans, contiguous `@overload` stubs + implementation
  resolve in one call, and duplicate short names emit actionable `path:start-end` spans. Round 1 ($k = 1$, $\alpha_1 =
  0.0304$, `evidence/class-skeleton-r6-20261119/`, `72` sessions) certified `tm_r6` vs `stock` on both PR `#35` exact
  integer gates (`−56.3%` raw tokens, `71,324 → 31,137`, `0` harms, `max-bet-v1` wealth `1.0065 >= 1.0` vs `0.9211` for
  `tm_v1`; `−18.7%` vs `tm_v1` on the `4/16` tasks that did not name target methods in the prompt). Confirmation Round 2
  ($k = 2$, $\alpha_2 = 0.0076$, `evidence/class-skeleton-r6-discovery-20261119/`, `78` sessions across `26` paired tasks
  with mechanical anti-leakage guards) triggered R6 on `15/18` oversized tasks, cutting `tool_result_tokens` `33.0%` vs
  `tm_v1` (`15W/0T/3L`, Holm $p = 0.0047$; `read_symbol` tokens `−39.8%`, $p = 0.00038$), cutting billed cost `17.8%` on
  `10/10` (`100%`) naturalistic class-discovery traces (`$0.1405 → $0.1154`, exact Wilcoxon $p = 0.00195$; `−6.2%` pooled,
  $p = 0.0296$), and cutting raw tokens `48.0%` vs `stock` (Holm $p < 10^{-6}$), while raw `total_tokens` vs `tm_v1`
  improved `−9.4%` on discovery traces and `−2.5%` on `Buckets A + B` (Holm $p = 0.504$) due to cached-prefix turns on
  2-step skeleton → method lookups and multi-turn edit/`pytest` variance.

- R1 submodular knapsack & marginal graph-coverage brief synthesis (`BRIEF_SCHEMA = 2` in `brainspace/repo_brief.py`,
  default `--brief-algorithm r1` with `--brief-algorithm v1` retained in `setup.py` for exact A/B baselines) and
  pre-registered 72-session 3-arm live study on Copilot CLI `1.0.112` (`evidence/repo-brief-r1-20261118/`, `gpt-6-astra`
  across 24 paired tasks on this repository and `pallets/click` `8.1.8` built from identical multi-session `recall.jsonl`
  logs and the same `<= 320`-token cap): exact-integer monotone submodular marginal graph-coverage maximization under
  partition-matroid role floors (`FLOOR_HUB = FLOOR_RECALL = FLOOR_ENTRY = 3`, strict 1-anchor-per-module Phase 2a +
  Phase 2b slack fill), recency + low-in-degree island VoI recall filtering, core-vs-auxiliary layout separation, and
  lossless `@root=<prefix>/` path folding expanded warm brief coverage from `5 → 10` distinct modules (`0 → 3`
  entrypoints, `312t → 304t`) on this repository and `7 → 11` of `16` core modules (`293t → 309t`) on Click. All 3 arms
  passed `24/24` (`72/72` live sessions, `0` harms, `certification.harm_passes = True` at `quality_margin = 0.20`);
  against `tm_v1_recall`, `tm_r1_recall` raised Turn-1 direct `read_symbol`/`impact` jumps from `58.3%` to `79.2%`
  (`8.3%` on `tm_lean`), cut orientation calls `38.1%` (`1.75 → 1.08`, Wilcoxon $p = 0.0078$; `−59.4%` vs `tm_lean`,
  $p = 8.0 \times 10^{-6}$), cut model calls `11.1%` ($p = 0.0469$; `−18.5%` vs `tm_lean`, $p = 0.0015$), cut billed
  cost `7.0%` (`$2.73 → $2.54`, $p = 0.0417$; `−6.9%` vs `tm_lean`, $p = 0.0491$), and cut raw tokens `11.4%` (`828,943
  → 734,142`, 95% CI `−20.5%` to `−3.7%`, raw Wilcoxon $p = 0.0680$) and `14.9%` vs `tm_lean` (`862,683 → 734,142`, 95%
  CI `−26.2%` to `−4.2%`, where fixed-slot `v1` stalled at `−3.9%`, $p = 0.90$).
- Pre-registered 96-session 4-arm Pillar 5 repo-brief & cross-session recall study on Copilot CLI `1.0.112` under
  default GitHub routing (`evidence/repo-brief-20261117/`, `gpt-6-astra` across 24 paired tasks on this repository and
  `pallets/click` `8.1.8` spanning cold architecture, cross-session recall, and direct-symbol negative controls): all 4
  arms passed 24/24 (`96/96` live sessions); adding the one-shot `<= 320`-token `hooks.sessionStart` brief raised Turn-1
  direct `read_symbol`/`impact` jumps from `0.0%` (`0/24`) to `62.5%` (`15/24`), cut orientation calls 43.9% (`2.75 →
  1.54`) and cut raw tokens an additional 14.9%–15.3% beyond `--lean` (`41,253 → 34,957` / `35,118`; −49.9% to −50.1%
  raw tokens, −45.0% to −45.1% cold-repriced cost and −33.1% to −33.4% billed cost vs stock).
- Pillar 5 (*Recall over re-establishment*) repository brief and one-shot session-start hook (`brainspace/repo_brief.py`,
  `brainspace_sessionstart.py`, `setup.py --refresh-brief`, and default-on `--copilot-repo-brief` / `--no-copilot-repo-brief`
  in `brainspace_setup.py`): `setup.py` writes a deterministic `<= 320`-token `cl100k_base` brief (`.token-master/brief.md`
  via `symbol_index._assemble`) from `symbols.sqlite`, `graph.json` and AST-verified prior-session MCP navigation logs
  (`.token-master/recall.jsonl`, appended without mutating `brief.md` mid-session); `hooks.sessionStart` injects it once on
  new sessions (`source == "new"` / `"startup"`), skips `--resume`, and `tokenomics.py` subtracts recorded `brief` tokens
  alongside `nav` on every call (`0.7–2.4` token agreement with empirical Call-1 `input_tokens` deltas).
- Two opt-in gate settings for new profile-learning registries, fixed at `initialize-profile` and repeated on
  `learn-profile`. `--quality-margin DELTA` (0 < DELTA < 1) replaces the quality side with an exact binomial test on the
  number of tasks the incumbent passes and the candidate fails, against the true-off incumbent only, so margins cannot
  add up across promotions. `--token-test max-bet-v1` replaces the Hoeffding token bound with an exact fixed-bet test of
  the same mean saving, for totals counted at most `--token-cap`: at the default cap and 128 tasks a constant saving
  passes from 3,326 reference tokens per task, where Hoeffding needs 25,577. Both are decided in integers, run fixed
  rounds of at most 4,000 tasks and store their own gate label (`GateComparisonSpec`, `GateOptimizerConfig`), and
  `plan-feasibility` reports the harm limit and both minimums for such registries. Without the flags nothing changes:
  existing registries, certificates and feasibility reports stay byte-identical. `proofs/TokenMasterProofs/Gate.lean`
  and `Bet.lean` prove the pass rule, that margins do not add up along a chain of correct certificates, and the bet's
  false-pass bound for tasks with finitely many outcomes and rational probabilities; the binomial coverage of the harm
  test is cited, not proved.
- Pre-registered 48-session (`144`-launch, `410`-call) 4-arm multi-turn resume study on Copilot CLI `1.0.112` under
  default GitHub routing (`evidence/resume-multiturn-20261116/`, `gpt-6-astra` across 12 paired 3-turn workflows:
  `start` → `--resume <id>` → `--continue` across pure-coding, mid-session capability-escalation and capability-shrink
  buckets): all 4 arms passed 12/12; shipped `tm_locked` (`Routing.resume_same_list`) cut raw tokens 46.2% (`1.93M →
  1.04M`), Turn-1-cold-normalized cost 34.3% (`$6.57 → $4.32`, −15.4% vs pre-PR-#20 per-turn re-routing) and resumed-turn
  billed cost 25.3% (`$3.70 → $2.76`), while documenting Copilot CLI `1.0.112`'s 2-stage `<session_context>` resume cache
  boundary (`57.7%` / `37.1%` hit on Launch 2 `--resume` vs `97.3%` / `92.6%` on Launch 3 `--continue`).
- Opt-in `TOKENMASTER_RESUME_ESCALATE=1` monotonic resume escalation in `brainspace_copilot_bridge`: when set, a
  `--lean` launch tied to a recorded `--lean` session intersects the session's recorded excluded list with the resume's
  own routed list, unlocking newly triggered tool families without re-excluding previously kept ones (`4/4` native
  capability recall vs `0/4` on mid-session escalation workflows, at the cost of prompt-cache rewrites when the tool list
  narrows). Off by default so `Routing.resume_same_list` remains the default.
- Pre-registered 45-session 3-arm live MD-1 routing study on Copilot CLI `1.0.112` under default GitHub routing
  (`evidence/md1-live-routing-20261115/`, `gpt-6-astra` across 5 pure-coding, 5 indirect multi-capability and 5
  lookalike coding tasks): `--lean` + MD-1 cut raw tokens 41.4% and cold-repriced cost 33.6% while passing 15/15 and
  recalling 5/5 indirect capability phrasings (against 45.2% / 37.2%, 14/15 passed and 0/5 indirect phrasings recalled
  for regex-only `--lean`).
- Copilot CLI `1.0.112` fixed-prompt calibrations (`CALIBRATIONS["1.0.112"]`, `CLI_VERSION = "1.0.112"`) and workflow
  tool weights (`"run_dynamic_workflow": 1190`, `"dynamic_workflows_manage": 848` in `LEAN_WEIGHTS`) in `tokenomics.py`,
  covering all 13 `LEAN_EXCLUDED_TOOLS` (`evidence/md1-live-routing-20261115/probe_1_0_112.py`).
- Opt-in Microsoft-Decision-1 (MD-1) routing for `--lean`: with `TOKENMASTER_MD1_ENDPOINT` set, the launcher asks the
  user's own MD-1 deployment one yes/no question per tool family. For each family MD-1 answers on, its score replaces
  that family's keyword pattern (falling back per family to the pattern on error), so the routing theorems in
  `Routing.lean` hold unchanged. On 22 held-out prompts MD-1 kept 13 of 13 needed families with 2 false keeps, against
  3 of 13 for the keyword rules alone (`evals/md1_routing_eval.py`, `evidence/md1-routing-20261108`). Off by default;
  the routing finding stays open.
- `proofs/TokenMasterProofs/Tuning.lean`: a keyword pattern that fires on no prompt outside its family needs a branch for
  every independent phrasing it covers (`Tuning.branches_ge_phrasings`).
- `site/src/`: the sources and build script of the interactive deck. `python site/src/build.py` assembles
  `site/index.html` from `body.html`, `style.css` and `app.js`, and makes the wordmark and the results data from
  `assets/generate_logo.py` and `evidence/*/analysis.json`. It checks the proof slides against `proofs/`: it stops if a
  theorem or test name on a slide no longer exists, or if the write-up's claims or findings no longer match the slides.
  `--check` fails when `site/index.html` is stale. `site/src/checks/` holds the Playwright, touch and axe-core checks
  that run against the page, and `site/src/README.md` has the republish steps.

### Fixed

- `tokenomics`: match resumed TokenMaster launches (`launch["session"] == call["session"]`) in addition to session-start
  launches, exclude sessions with any TokenMaster launch from `stock_first_cached()`, and deduct warm-resume tool-list
  mutation `cache_write` penalties using Copilot CLI `1.0.112`'s 2-stage resume cache boundary (static tool+instruction
  prefix on Launch 2 vs full conversation prefix on Launch 3+). Previously, multi-turn resumed calls went unattributed
  (`27.4% → 100.0%` across `303/303` multi-turn TokenMaster calls) and poisoned stock cache baselines.
- `brainspace_copilot_bridge`: validate `TOKENMASTER_MD1_THRESHOLD` and per-family MD-1 `noul` scores as finite
  probabilities in `[0, 1]` before applying MD-1 per-family precedence, so `NaN`, `±Infinity`, booleans or out-of-range
  values fall back cleanly (`MD1_THRESHOLD` for the threshold; per-family regex fallback for invalid family scores) and
  recalibrate `CALIBRATIONS["1.0.112"][...]["nav"]` against `navigation_mcp.py` rather than legacy `graphify_mcp.py`.
- `brainspace_copilot_bridge.select_excluded_tools`: when `TOKENMASTER_MD1_ENDPOINT` returns a score for a tool family,
  let `score >= threshold` decide that family's prompt trigger instead of taking the union with `CAPABILITY_GROUPS`
  regexes. Previously, lookalike words in ordinary coding prompts (`workflow`, `sql`, `in the background`, `previous
  sessions`) overrode MD-1's `"false"` verdicts on 5 of 5 Bucket C tasks (`+2,952` schema+instruction tokens/call on
  average) and raised held-out false keeps from 2 to 4. Explicit CLI flags, slash commands, installed skill and agent
  names, and `TOKENMASTER_KEEP_TOOLS` remain unconditional, and omitted families or HTTP errors fall back to regexes.

### Changed

- The gate docs describe the two opt-in settings: `TOKEN_EFFICIENCY.md` (the rules and their proofs),
  `PLAN_FEASIBILITY.md` (the new report fields), `PROFILE_LEARNING.md` (the flags, the true-off rule, both token floors
  and the call budget a 128-task round needs), `EVALUATION_PROTOCOL.md`, `VERIFICATION.md`, `ACTIVE_EVALUATION_GOAL.md`,
  `PRODUCT_RUNTIME.md`, `SKILL.md` and a dated note in `PROOFS-AND-CONTINUOUS-IMPROVEMENT.md`. Section 6.4 of
  `APPLICABILITY.md` gains a dated amendment that admits both settings for a profile registry created under an approved
  pre-registration note merged before any live call, and `MISSION.md` admits a certified, pre-registered quality margin
  where it says "at equal quality".
- The deck and the README describe the proofs by what they establish and how they are checked, not by how many theorems,
  tests or findings there are. The cover's proof strip no longer carries counts.
- The docs catch up with `--lean` becoming opt-in, the November 1 and November 15 runs, `1.0.112` `tokenomics.py`
  calibration and MD-1 routing. The README, `SKILL.md`,
  `MISSION.md`, `COPILOT_BRIDGE.md`, `TOKENOMICS.md`, `COPILOT_CLI_RESULTS.md`, the docs index and the demo script
  and slide no longer say that every published saving was measured with the lean tool set, or that no run measured
  the launcher under GitHub's default routing. They give the November 1 runs on Copilot CLI 1.0.105: 52.6% fewer raw
  tokens with `--lean` and 19.1% without it, and the November 15 3-arm MD-1 study on Copilot CLI 1.0.112.
  `COPILOT_BRIDGE.md` lists the `TOKENMASTER_KEEP_TOOLS` family names,
  `TOKENOMICS.md` says what the estimate gives for a launch without `--lean`, and the README and the deck name #28 among
  the pull requests that changed routing and the proofs together. The lean tool set became opt-in on October 31, 2026,
  not October 30. The MD-1 docs no longer say the 22 held-out prompts were written before the questions were tuned,
  which `evals/md1_routing_eval.py` contradicts; they say the prompts were not used to choose the questions or the
  threshold. `proofs/README.md` names the test that checks the tuning bound's independence hypothesis and updates the
  recorded-session counts to 581 sessions, 96 of which list both cache prices.
- The README hero has a line on opt-in MD-1 routing reporting both the 22 held-out prompt evaluation and the 45-session
  3-arm live study on Copilot CLI 1.0.112, while keeping the headline savings figures from the November 1 runs with
  MD-1 off.

### Fixed

- The deck's link previews had no thumbnail: the page set no `og:image`, and its title and description used `--lean` and
  Lean 4. It now points at `site/og.png`, a 1200 by 630 card made by `site/src/make_og.py`, and the title and
  description are plain.
- A lone surrogate in a tool output made the pinned counter raise inside `rewrite_request`, so the BYOK bridge failed
  that call and every later call that resent the output (proofs finding 1). `shape_tool_result` now leaves an output
  UTF-8 cannot encode as it came, and the bridge writes a lone surrogate as a JSON `\uXXXX` escape, so the bytes it
  sends are valid UTF-8 and stay the same on every call. `test_bridge_passes_a_lone_surrogate_through` replaces the
  finding's test, and the remaining findings are renumbered.
- The README lists what the full test suite needs: a full clone, the cl100k vocabulary through
  `TOKENMASTER_TEST_TOKENIZER_FILE` or `TIKTOKEN_CACHE_DIR`, and on Windows a WSL `Ubuntu` with Python 3.12, which
  `wsl --install -d Ubuntu` no longer installs.

## [0.3.0] - 2026-11-01

### Fixed

- A Copilot CLI session resumed through the launcher with `--lean` gets the `--excluded-tools` it started with
  (`skills/token-master/brainspace_copilot_bridge.py`). The launcher routed every launch again, and `--resume` and
  `--continue` kept `session_store_sql`, so a resume changed the list: 12 tools excluded instead of 13 after a plain
  launch, and 5 tools different after a launch with `-p "spawn an agent to review this"`. In probes with Copilot CLI
  1.0.105, a resume's first request started with the earlier request's whole input and carried the new launch's tools,
  and microsoft/TokenEconomizer's `docs/PLUGIN.md` reports the same on 1.0.102. Providers cache a prompt by its prefix,
  tools first in Anthropic's documented order, so another list cannot read the history from the cache; no run has
  measured that cost or the saving. The start record in `launches.jsonl` now names the session a launch resumes, and a
  resume gets the list of the session's latest launch that resumed it, else of the launch that started it: the only
  new launch in the session's folder that saw it start in its first two minutes, and saw no other session start.
  `TOKENMASTER_KEEP_TOOLS` still adds tools on a `--lean` resume. The launcher finds the session as Copilot
  CLI 1.0.105 did in probes (`evidence/session-tools-20261030/`): an ID, or a prefix of 7 or more characters, after
  `--resume` or `-r`; an ID after `--session-id`; and for `--continue` the session updated last in
  `<COPILOT_HOME>/session-store.db`, which with `-p` means in any folder (14 of 14 runs) and without it means in the
  working folder's GitHub repository, else in the folder, else anywhere (9 of 9 runs). Copilot CLI's changelog
  promises the folder and repository preference for `--continue` in general; prompt mode ignored it. A resume the
  launcher cannot tie to a record (a session started without the launcher or with the user's own tool flags, a session
  name, a picker, two launches at once in one folder) is routed as before. The start record's folder is now the `-C`
  folder when one is given, so `/tokenomics` also matches those sessions. `Routing.resume_same_list` and
  `Routing.resume_chain_keeps_first_list` prove that a resume keeps the recorded list, and `proofs/README.md` moves
  this gap from its findings to its fixes.
- Graph navigation covers Rust again. Rust became a first-class language in `9b86c8a` (#10), but the v7 symbol index
  (`brainspace/symbol_index.py`) took code symbols only from `.py` and `.pyi` files, so `locate`, `read_symbol` and
  `impact` found no Rust function, type or caller. It now parses `.rs` files with the pinned `tree-sitter-rust`:
  functions, methods, types, traits, inline modules, constants and macros, with callers through `use ... as` aliases
  and inside macro arguments such as `assert_eq!`. Targets accept Rust paths (`Store::new`,
  `src/store.rs::Store::new`) and pytest-style `path::Class::method`, which used to return an error. `impact` lists
  same-language callers only, and leaves out calls that name another concrete type or a standard-library item, such
  as `std::path::Path::new()` for `Store.new` or `fs::read()` after `use std::fs` for the crate's own `fs::read`,
  with the graphify edges built on them: graphify 0.9.17 resolves such calls to the file's own function. A call stays
  listed when it goes through the method's trait (`FromStr::from_str`), a type that implements the trait, a generic
  parameter or a type alias. A graphify edge that rests on such a path, or on a same-named type from another crate
  (`dep::Error::new()` for the crate's own `Error.new`), is marked `[inferred]`. Cargo's `target/` build output is
  not indexed. The index schema moves to version 5, so an existing `.token-master/symbols.sqlite` is rebuilt on
  first use.
- `/token-master` runs both Copilot installers: `setup.py` for graph navigation, then `brainspace_setup.py` for the
  `view` hook, the launcher and `/tokenomics` (`skills/token-master/SKILL.md`). It ran only `setup.py` before, so the
  README's launcher command pointed at a file that setup never copied.
- The skill looks for the pinned runtime in `<COPILOT_HOME>/token-master-runtime`, then an activated virtual
  environment, and stops with the one-time setup commands when neither exists. It no longer tries another interpreter
  that fails the pin check.
- The missing-`graphify` hint in `setup.py` names the real PyPI package, `graphifyy`. No package named `graphify`
  exists on PyPI.
- The missing-tokenizer error (`hosts/tokenizer.py`) gives the command that caches `cl100k_base`, and reports a
  mistyped `--tokenizer-file` or `BRAINSPACE_TOKENIZER_FILE` as not found.
- `config_lock` (`hosts/config.py`) retries on Windows while a just-released lock is still delete-pending. Creating it
  then raised `PermissionError` in 1.4% to 2.3% of contended lock attempts, which also made
  `test_concurrent_updates_do_not_lose_other_server` flaky.
- `test_runtime_cli.py` and `test_isolated_sandbox_savings.py` no longer read fixtures from the untracked
  `evidence/controlled-scorecard-20261008/` folder, which made 26 tests fail in any fresh clone. They take the verified
  `cl100k_base` vocabulary from `TOKENMASTER_TEST_TOKENIZER_FILE` or tiktoken's cache and skip without it; the pinned
  Ponytail export comes from `TOKENMASTER_TEST_PONYTAIL_EXPORT` or the local copy. Tests that fail before the
  tokenizer loads still run without a vocabulary.
- `test_native_cli.py` and `test_native_source_cli.py` now restore `BRAINSPACE_TOKENIZER_FILE` after each test even
  when it was unset. `native_cli` assigns it directly, and their fixtures registered it only when it was already set,
  because `monkeypatch.delenv(..., raising=False)` records nothing for a missing key. The missing-tokenizer test's
  temporary path then stayed set for the rest of the run, so a single pytest process on a fresh clone had 62 failed
  tests and 45 errors in five later files, each of which passed on its own.
- Navigation results stay within 2,400 tokens (`brainspace/symbol_index.py`). Footer lines such as `[223 more]` sat
  outside the budget `_fit` got, and `_lines` compared the header and the body counted apart, so `locate` returned
  2,401 tokens under cl100k and `read` 2,401 under the fallback estimate. `_assemble` now measures each result whole,
  footer and newlines included, and shows one entry fewer until it fits; the uncut range and the `read` note are
  measured the same way.
- `fold_search` refuses to fold when a line it would copy looks like a folded entry (`  12: text`), which made two
  different outputs fold to the same text; `fold_paths` keeps trailing newlines. Both folds now give back their
  exact input.
- In the native runtime, policy v6 without guidance no longer changes an earlier message, except to stay under a
  `max_input_tokens` cap. `plan_v6_request`, and the runtime's final wire guard and composition step, measured the
  whole request on the JSON wire, where a newline or a backslash takes two characters, and reverted every message of
  the request when that count was not smaller. A fold that saved tokens on the decoded text, which is what a provider
  bills, could measure no smaller there, so the call missed the provider's cached prefix. v6 shaping is no longer
  reverted on the whole request's token count; the byte checks remain and cannot fire. When shaping would push the
  request over a `max_input_tokens` cap, the runtime still sends the unshaped request if it fits, as before, rather
  than failing the call.
- A search result that ended in a newline no longer digests to an extra, empty file (`7 more files: ..., (0)`):
  `_digest_lines` ignores trailing empty lines.
- `proofs/README.md` renders its math on GitHub. GitHub's renderer rejects `\operatorname` and `\textbackslash`, which
  left four formulas as error boxes, and it applies Markdown's backslash escapes inside inline `$...$` math, so `\!`
  and `\,` never reached MathJax. The formulas use `\mathrm{map}` and `\backslash`, and the 11 inline formulas that
  need `\!` or `\,` are written as ``$`...`$``.
- `assets/generate_logo.py` writes the three brand SVGs as UTF-8 bytes, so they keep LF line endings. Text mode wrote
  CRLF on Windows, and each rerun showed the files as modified; a rerun now reproduces the committed files byte for
  byte.

### Changed

- The README hero reads "up to" on its first two figures and gives the no-flags figure as a range. "Up to 53% fewer
  tokens" and "up to 54% lower cold-start cost" are the best pooled results of any run under GitHub's default routing
  (raw tokens 47.4% on October 27 and 52.6% on November 1; cold-start cost 45.4% and 54.4%). 54% is also the best
  cold-start cost of any run; PRS-6's relay run on an older build reached 58.5% fewer tokens, which the caption
  names. The no-flags range, 9% to 29%, is the 95% CI of the November 1 default-setup run (point estimate 19.1%).
  The hero image URL carries `?v=2` so GitHub's five-minute image cache cannot keep showing the previous hero after
  a merge.
- The README hero and tagline quote two runs on Copilot CLI 1.0.105 under GitHub's default routing (November 1,
  2026), each against its own stock arm on the same day: with `--lean`, 52.6% fewer raw tokens (95% CI 48.5% to
  56.5%) and 54.4% lower cold-start cost (52.6% to 56.0%); with no flags, 19.1% fewer raw tokens (8.5% to 28.7%). They
  replace "up to 58% fewer tokens" and "up to 54% lower cold-start cost", the best cell of PRS-6's relay run, which the
  October 27 default-routing run did not reach. The runs used 15 short
  Django caller lookups and one model; `COPILOT_CLI_RESULTS.md` has the tables and limits, including an 8.6% gap
  between the two stock arms. `assets/generate_logo.py` draws the new hero.
- The launcher's lean tool set is opt-in (`skills/token-master/brainspace_copilot_bridge.py`). By default the launcher
  now passes the Copilot CLI command through unchanged, so Copilot CLI sends every built-in tool. `--lean` before `--`
  turns the lean tool set on: it removes the 13 tools on its fixed list unless the prompt, a flag or
  `TOKENMASTER_KEEP_TOOLS` keeps their family. Removing tools from a fixed list or by prompt keywords, without evidence
  of what a session needs, is now an explicit choice. `--all-tools` is still accepted and changes nothing; it cannot
  be combined with `--lean`. `TOKENMASTER_KEEP_TOOLS`, the prompt rules and the resume reuse apply only with `--lean`,
  and a resume without `--lean` sends every tool. The launcher adds no other removal, and never touches `web_search`
  or switches off `github-mcp-server`. The published savings (the README, `COPILOT_CLI_RESULTS.md`, PRS-6) were
  measured with the lean tool set on, so they apply with `--lean`, and the eval harnesses now pass it:
  `default_routing_ab.py`, and `run_prs5_study.py` with the three that reuse it (`django_ab.py`,
  `quick_copilot_ab.py`, `relay_control_ab.py`). No run has measured the new default.
  `Routing.default_excludes_nothing` proves that a launch without `--lean` excludes nothing. The README, MISSION.md,
  SKILL.md, COPILOT_BRIDGE.md, COPILOT_CLI_RESULTS.md, `docs/DEMO_SCRIPT.md` and the demo deck describe the new
  default; the demo's `tmc` wrapper has to pass `--lean`.
- The launcher's lean tool set also removes `run_dynamic_workflow` and `dynamic_workflows_manage`
  (`skills/token-master/brainspace_copilot_bridge.py`). Copilot CLI sends both under default routing and, from
  1.0.104, in every mode: 2,041 cl100k tokens on every call as Copilot CLI sends them (2,210 at first, counted on JSON
  re-serialized with spaces; `evidence/skill-agents-cost-20261029/`). None of the 60 Django sessions of October 27
  called them (`evidence/relay-control-20261027/`, `evidence/default-routing-20261027/`). A prompt that mentions a
  workflow (CI workflows included) or starts a skill, or `TOKENMASTER_KEEP_TOOLS=workflows`, keeps them. Copilot
  CLI 1.0.95-3, 1.0.96-2, 1.0.98-2, 1.0.103 and 1.0.104 all accept the two names in `--excluded-tools`, including
  builds that do not send these tools. No live run has measured the change yet, and `/tokenomics` does not count it
  yet.
- A prompt that starts a skill now also keeps the subagent tools `task`, `read_agent`, `write_agent` and `list_agents`
  (`skills/token-master/brainspace_copilot_bridge.py`). A skill may hand work to a subagent, and the lean tool set
  left such sessions without `task`; `TOKENMASTER_KEEP_TOOLS=skills` (or `skill`) keeps them too. Requests that
  Copilot CLI 1.0.104 sent to a closed upstream (`gpt-6-astra`, Responses API, BYOK mode) put the cost at about 2,670
  cl100k tokens a call with no custom agents installed: about 1,690 for the four definitions and about 985 for the
  subagent instructions Copilot CLI adds to its system prompt. With the operator's custom agents listed in `task` it
  was about 5,010 (`evidence/skill-agents-cost-20261029/`).
- The launcher decides that a prompt starts a skill only from an explicit invocation, so a path, a route or a plain
  word no longer keeps the skill, workflow and subagent tools (`skills/token-master/brainspace_copilot_bridge.py`).
  A slash command counts when it names an installed skill, in any case, at the start of the prompt or after a space,
  quote, backtick or bracket: `/src/app.py`, `POST /users` and `the /login route` keep nothing. Copilot CLI's
  changelog says skill commands work mid-input from 1.0.44 and in any case from 1.0.71. "use the X skill" (or
  "using", "load", "invoke", "run", "apply") counts, as do "use the skill tool" and an installed skill's name right
  after one of those verbs, with or without "the", "my" or "our" (`Run humanizer on the README`). A name used as a
  plain word does not count (`fix the infinite loop in parser.py` with a `loop` skill installed). Before it reads skill
  and agent names, the launcher drops negated invocations ("not", "n't", "never", "without", "dont" or "avoid", then
  a verb and a name), so `Do not use the review skill` keeps nothing; the other families still see the whole prompt.
  Custom-agent names follow the same rule, with "ask" (`Ask the auditor to check this diff`) and "<name> agent". With
  the 127 skills Copilot CLI listed on the test machine, the 145 coding prompts in the repository's evals kept the
  skill tools twice before and never after (`evidence/skill-trigger-20261029/`). In prompt mode Copilot CLI passes a
  slash command to the model as text and lists the installed skills only while `skill` is kept, so these prompts need
  it. Keeping `skill` adds 438 cl100k tokens a call with three skills installed and about 3,990 with the 128 skills
  of the test machine (Copilot CLI listed 20 of them), so a prompt that starts a skill costs about 5,150 to 8,700
  tokens a call with the workflow and subagent tools and no custom agents, and about 11,000 with the operator's
  agents.
- The launcher also reads the prompt of `-i` and `--interactive`, and installed skill names from the folders that
  Copilot CLI loads skills from, at any depth: `.github/skills`, `.agents/skills` and `.claude/skills` from the
  working folder (or `-C`) up to the repository root, except `~/.claude/skills`, and `.claude/commands`;
  `<COPILOT_HOME>/skills`; `~/.agents/skills` while `COPILOT_HOME` is unset; installed plugins; `--add-dir` and
  `--plugin-dir` folders; `copilot skill add` folders and `COPILOT_SKILLS_DIRS`; and Copilot CLI's built-in skills.
  Names of any length count, since Copilot CLI lists one- and two-letter skill names such as `ui`. In six setups it
  found every skill that `copilot skill list` (Copilot CLI 1.0.105) showed, each scan in under 0.4 s.
- `--fleet`, and `/fleet` at the start of a prompt, keep the subagent tools and `sql`; `/review`, `/security-review`
  and `/research` at the start of a prompt keep the subagent tools; `-r` (also `-r ID` and `-rID`) keeps session
  history like `--resume`. In an interactive Copilot CLI 1.0.104 session (requests sent to a closed upstream),
  `/review`, `/security-review` and `/research` tell the model to use `task` with an agent type, and fleet mode
  dispatches subagents with `task` and tracks them in the `sql` tool's `todos` table. `/rubber-duck` is unconfirmed:
  it sent no request, and keeps nothing.
- `/tokenomics` credits each launch with the part of the `lean` saving that it removed. The launcher's start record
  lists the tools it excluded (tool names, no prompt text), and each of the 11 calibrated tools has a weight: what
  keeping it adds to a call on Copilot CLI 1.0.104 (`gpt-6-astra`, Responses API), its family's cost split over the
  family's tools by definition size. A launch that kept the subagent tools gets 56% of `lean` instead of all of it,
  one whose prompt started a skill 48%, one with `--fleet` 44%. Records written before this change get the full
  `lean`, as before.
- README Quickstart: install from the marketplace (`copilot plugin marketplace add All-The-Vibes/TokenMasterX`, then
  `copilot plugin install token-master@token-master`), with a new "Prepare the runtime" step. Commands use `$HOME`
  instead of `~`, which Windows PowerShell 5.1 passes to native programs literally, and the launcher runs on the
  runtime's Python, whose `tiktoken` BYOK shaping needs.
- README hero: a TokenMasterX logo and banner (`assets/tokenmasterx-mark.svg`, `tokenmasterx-logo.svg`,
  `tokenmasterx-hero.svg`), drawn from token chips by `assets/generate_logo.py` so they render the same everywhere
  with no fonts to embed. The intro drops session and task counts, CLI versions and the word "real", and the "up to
  80% back to back" figure: it came from bring-your-own-model runs on CLI `1.0.78-3`, where the bridge fixed a
  per-session cache miss that `1.0.98` no longer has.
- Docs cleanup: the README hero now credits its numbers to the pre-registered study, where both versions passed every
  task. `MISSION.md` drops its October 23 status and open-levers sections for a pointer to current results.
  `DUAL_HOST_PLAN.md` is removed; `harness-command-design.md` and `token-efficient-harness-research.md` move to
  `docs/history/` and `docs/research/` with superseded notes.

### Added

- `site/index.html`: an interactive deck of the results, the proofs and the install steps, published at
  https://all-the-vibes.github.io/TokenMasterX/ from the `gh-pages` branch. It is one file with inline CSS and
  JavaScript, system fonts and no external requests. Its figures come from `evidence/*/analysis.json`, and its proof
  figures are counted from `proofs/` and `test_proof_conformance.py`. Two slides cover the proofs: the ten claims with
  their Lean theorems, and how each is checked. The organization disables GitHub Actions for this repository, so there
  is no deploy workflow: a change to `site/index.html` reaches the site when `gh-pages` is updated by hand.
- README: a "Proof-driven development" section lists the ten proved claims with their Lean theorems, how the proofs are
  validated (Lean's kernel, the conformance tests, the written assumptions, the findings) and the two commands that
  check them, and the nav row links the deck.
- Uninstall: `/token-master uninstall` runs both installers with `--uninstall`, and the README documents the full
  removal order, including the backup copies that uninstall keeps.
- `setup.py` warns when the repository has Rust files but the `--python` runtime cannot import `tree-sitter-rust`:
  navigation would skip every `.rs` file without saying so. The warning names the plugin's
  `requirements-runtime.txt`, and setup still succeeds. Python-only repositories skip the check.
- `proofs/`: Lean 4 proofs of the invariants behind tool routing, cache-safe shaping, the stable session prefix,
  the navigation budget and the measurement method. Lean's kernel checks all 46 theorems, with no `sorry` and no
  added axiom. `test_proof_conformance.py` checks the proofs' hypotheses against the Python. Writing the proofs
  found eight gaps; five are fixed above, and `proofs/README.md` lists the three that remain.
- `evals/default_routing_ab.py` and `evidence/default-routing-20261027/`: an A/B run of stock Copilot CLI against
  TokenMaster under GitHub's default routing, with the protocol committed before the 30 sessions. On Django 5.2 D01 to
  D15 with `gpt-6-astra` and Copilot CLI 1.0.104, TokenMaster used 47.4% fewer raw tokens (95% CI 41.7% to 52.8%) and
  cost 45.4% less with every first call cold; both arms passed 15 of 15. `COPILOT_CLI_RESULTS.md` has the results.
- `evals/relay_control_ab.py` and `evidence/relay-control-20261027/`: an exploratory control that repeats PRS-6's relay
  on Copilot CLI 1.0.104 with the default-routing run's account, lanes and tasks, and a protocol committed before the 30
  sessions. TokenMaster used 48.6% fewer raw tokens (95% CI 41.9% to 54.1%), against 47.4% under default routing.
  `COPILOT_CLI_RESULTS.md` compares both runs with PRS-6's 58.5%.
- `evidence/default-nolean-20261101/` and `evidence/lean-20261101/`: the protocols (hashed before the sessions),
  wrappers around `evals/default_routing_ab.py`, analyses and per-call records of the two November 1 runs.

## [0.2.0] - 2026-10-26

### Added

- **Pre-registered PRS-6 confirmatory study on real GitHub Copilot CLI `1.0.98`**
  (`token-master-plugin/docs/PRS6_PROTOCOL.md`, commit `19443fc`; evidence and recount script in
  `evidence/prs6-copilot-1.0.98-20261026/`):
  - Verified `Version number: 1.0.98` across all 176 session captures (`0` recount mismatches; per-call
    `total_nano_aiu` matching calculated USD within `$0.0001`).
  - **29-task repository benchmark (`P01`–`P24` + `H01, H02, H03, H05, H06`, 116 sessions):** `gpt-6-astra` cut raw
    tokens by **49.5%** (`2,449,067 → 1,237,510`; 95% CI −55.9% to −42.3%; Holm $p < 0.0001$; lower on 27/29 tasks),
    cold-repriced cost by **41.5%** (`$8.91 → $5.21`; Holm $p < 0.0001$), and back-to-back cost by **50.2%**
    (`$6.83 → $3.40`), passing **29/29 vs 29/29**. `claude-opus-5.5` cut raw tokens by **38.0%**
    (`2,672,316 → 1,655,797`; 95% CI −44.7% to −31.3%; Holm $p < 0.0001$; lower on 27/29 tasks), cold-repriced cost
    by **34.0%** (`$4.23 → $2.79`; Holm $p < 0.0001$), and back-to-back cost by **40.1%** (`$2.72 → $1.63`), passing
    **29/29 vs 29/29**.
  - **15-task Django 5.2 caller replication (`D01`–`D15`, 60 sessions):** `gpt-6-astra` cut raw tokens by **58.5%**
    (`707,799 → 293,779`; lower on 15/15 tasks), cold cost by **53.5%** (`$3.40 → $1.58`), and back-to-back cost by
    **70.7%** (`$2.36 → $0.69`), passing **15/15 vs 15/15**. `claude-opus-5.5` cut raw tokens by **53.7%**
    (`989,925 → 457,875`; lower on 15/15 tasks), cold cost by **46.0%** (`$1.81 → $0.98`), and back-to-back cost by
    **61.2%** (`$1.11 → $0.43`), passing **15/15 vs 15/15**.
- **Dynamic capability-aware tool routing (`brainspace_copilot_bridge.py`):** replaced static 11-tool pruning with
  `CAPABILITY_GROUPS`, `select_excluded_tools()`, and `_installed_names()`. The launcher now inspects CLI flags
  (`--agent`, `--resume`, `--continue`), prompt intent (`-p` / `--prompt`), installed skills and agents in
  `<COPILOT_HOME>` and `.github/` / `.claude/`, and `TOKENMASTER_KEEP_TOOLS` to keep needed auxiliary tool families
  automatically while pruning unused schemas via `--excluded-tools`.
- **Import-alias resolution in `impact` (`brainspace/symbol_index.py`, `SCHEMA_VERSION = 4`):** `_aliases()` and
  `_Calls` now resolve `import a.b as c` and `from a import b as c` back to the imported symbol or module name
  (excluding shadowed function parameters), enabling `impact("django/contrib/auth/__init__.py::login")` to find
  `auth_login(...)` callers in `django/contrib/auth/views.py` (`D13`) and raising `D01`–`D15` caller recall from
  `54/56` to `56/56`.
- **Out-of-sample `/tokenomics` validation on Copilot CLI `1.0.98` (`docs/TOKENOMICS.md`, `tokenomics.py`):**
  validated the pre-frozen October 23 `1.0.98` calibration against the four PRS-6 runs (`59.0%` to `123.9%` of
  measured token savings and `56.0%` to `103.6%` of measured USD savings).
- **Live demo runbook and interactive HTML deck:** added `docs/DEMO_SCRIPT.md` and `docs/tokenomics-demo-slide.html`.

### Changed

- **Plugin-first `README.md` and Swiss editorial `assets/tokenmaster-hero.svg`:** streamlined `README.md` into a
  concise, scannable guide leading with `copilot plugin install All-The-Vibes/TokenMasterX:token-master-plugin`,
  `/token-master`, and `/tokenomics`, with full experimental protocols and results linked under
  `token-master-plugin/docs/`.
- Bumped plugin and package version metadata to `0.2.0` (`.claude-plugin/marketplace.json`,
  `token-master-plugin/.claude-plugin/plugin.json`, `brainspace/__init__.py`, `package.json`).

### Fixed

- **Legacy cross-platform test failures:** added `token-master-plugin/evals/repository-cases.json -text` to
  `.gitattributes` to preserve its pinned CRLF SHA-256 (`f4ebd67e...`) and added `@pytest.mark.skipif` in
  `tests/test_native_responses.py` when the local October 9 capture file is absent (`4,450 passed, 5 skipped, 0
  non-WSL failures` across all `106` test files, plus `6/6` study `self-test`s).
- **Real-CLI evaluation harness (`run_prs5_study.py`, `quick_copilot_ab.py`, `django_ab.py`):** pinned
  `COPILOT_CLI_DIST_DIR` to the target `CLI_VERSION` package directory, set
  `COPILOT_PROVIDER_MAX_OUTPUT_TOKENS=32000` for Anthropic models on `1.0.98+`, switched `run_prs5_study.reset_lane`
  to `robocopy /MIR`, cached `TEMPLATE_MANIFESTS`, and ignored CRLF-only rewrites via `same_content()` in
  `changed_files()`.

### Correction: the real-CLI runs used Copilot CLI 1.0.78-3, not 1.0.98 — October 23, 2026

- Every real-CLI A/B run, PRS-5 and the bridge checks passed `--no-auto-update`. With that flag, the WinGet
  launcher runs its bundled build, 1.0.78-3, even when the installed 1.0.98 package is present. The harnesses
  recorded `copilot --version` without the flag, which printed 1.0.98. All 403 local session captures from the
  Django runs say "Version number: 1.0.78-3". The documents now say 1.0.78-3. The evidence records that said 1.0.98
  now carry a correction note; the frozen protocol `PRS5_PROTOCOL.md` keeps its text.
- `run_prs5_study.cli_version` now checks the version with the same flags as the sessions. With the October flags,
  the version check stops `django_ab.py` and `quick_copilot_ab.py`, because `CLI_VERSION` names 1.0.98.
- A probe compared the two versions (`evidence/copilot-version-probe-20261023/`). On 1.0.98, stock Copilot CLI's
  first call is smaller (11,083 tokens with `gpt-6-astra`, 18,104 with `claude-opus-5.5`, against 13,507 and
  20,723). The lean tool set still removes about half of it: 5,558 and 9,727 tokens, against 6,775 and 11,552.
  When another 1.0.98 session ran shortly before, stock 1.0.98 read 6,450 and 11,226 tokens from the cache on its
  first call, in both folders tested.
- The bridge makes the system prompt the same only for sessions in the same working folder: the system prompt
  also names that folder. The documents now say so.
- With `claude-opus-5.5`, 1.0.98 asked for 32,000 output tokens and stopped when the provider limit was 16,000
  (`evidence/copilot-version-probe-20261023/opus-1.0.98-output-limit.txt`).
- As of October 23, no A/B run had used 1.0.98 yet (subsequently completed on October 26 in `0.2.0` PRS-6 above).

### `/tokenomics` dashboard for Copilot CLI — October 23, 2026

- New `tokenomics.py`: a ccusage-style report (daily, weekly, monthly, session) of Copilot CLI usage. It reads
  Copilot CLI's own per-call records in `<COPILOT_HOME>/session-store.db`: tokens, cache reads and writes, and
  GitHub's charge for each call. It opens the database read-only, or reads a copy if Copilot CLI holds it.
- It estimates TokenMaster's savings for each TokenMaster call: fewer fixed tokens per call (lean tool set, less the
  navigation tools), and the first call's prompt-cache write against stock's. The estimate assumes the same model
  calls as stock. It uses Copilot CLI 1.0.98 values from the probe. With the 1.0.78-3 values, on the measured A/B
  runs, it gave 72% to 125% of the measured token saving (`evidence/tokenomics-validation-20261023/`). See
  `docs/TOKENOMICS.md`.
- The launcher appends a start and an end record for each Copilot CLI launch to
  `<COPILOT_HOME>/token-master/launches.jsonl` (time in milliseconds, folder, lean tool set, bridge, navigation
  tools; no prompt text). A session counts as TokenMaster only if its first call came during a launch in its folder.
  Before this rule, a stock session that ran up to 5 seconds before a launch in the same folder counted as
  TokenMaster (`evidence/tokenomics-check-20261023/readme-example.txt`).
- `brainspace_setup.py --host copilot` installs `tokenomics.py` and a personal skill,
  `<COPILOT_HOME>/skills/tokenomics/SKILL.md`. Uninstall removes the skill only if TokenMaster wrote it. The skill
  pre-approves no tool: Copilot CLI asks before it runs the command, unless it started with `--allow-all-tools`.
- When a range has no TokenMaster calls, the dashboard prints the launcher command with the full path of its own
  Python. On some Windows machines, `python` on PATH is only the Microsoft Store placeholder.
- Stock's usual first-call cache read now comes from the store's own stock sessions (median per model); the
  calibration value applies only to a model without stock sessions. In a real Copilot CLI 1.0.98 home with default
  GitHub routing, all 6 stock first calls read 0 tokens from the cache, so the calibration's 6,450 had turned two
  measured savings (33% and 41% lower cost) into a small negative estimate. The validation results do not change.
- Live checks (`evidence/tokenomics-check-20261023/`): typed in an interactive session, `/tokenomics` works on
  Copilot CLI 1.0.78-3 and 1.0.98, although the lean tool set removes the `skill` tool. It took 2 model calls,
  16,445 tokens and $0.16 on 1.0.98. The `!` shell form needs no model call. With `-p`, Copilot CLI passes
  `/tokenomics` to the model as text and does not run the skill.

### Real Copilot CLI: 45-task Django run, graphify 0.9.91 and documentation — October 22, 2026

- Documentation now leads with the real Copilot CLI results. The new
  `docs/COPILOT_CLI_RESULTS.md` gives their method, numbers and limits. README, MISSION,
  `docs/COPILOT_BRIDGE.md`, the documentation index, the skill guide and the slide were updated.
  PRS-1 to PRS-4 are now labeled as studies in a replica harness.
- A 45-task Django 5.2 run measured stock Copilot CLI, TokenMaster without graphify and
  full TokenMaster, with `gpt-6-astra` and `claude-opus-5.5` (270 sessions, exploratory). The client was
  Copilot CLI 1.0.78-3; this entry said 1.0.98 until October 23 (see that day's entry).
  - Raw tokens, full TokenMaster against stock: −53.4% (95% CI −57.1% to −49.1%) and −51.6%
    (−55.7% to −47.2%). Fewer raw tokens on all 45 tasks with each model.
  - Cost with sessions back to back: $11.55 → $2.33 (`gpt-6-astra`) and $3.31 → $1.30
    (`claude-opus-5.5`). Re-priced with every first call cold: −49.5% and −46.0%.
  - Correct answers: stock 90/90, each TokenMaster version 88/90. The 4 errors were model errors.
  - Graphify cut a further 15.4% and 9.8% of the raw tokens that TokenMaster without graphify
    used.
  - The tasks were committed before the run (`0516a82`); results `5d27601`.
  - `evidence/django-scale-20261022/analyze.py` gives the confidence intervals and the cold
    re-pricing. `evidence/copilot-lean-analysis-20261022/` does the same for the 27-task run of
    October 19.
- `evidence/django-scale-20261022/audit.py` recounts the run from the committed per-call
  records. Its totals match, and GitHub's own per-call charges add up to the same costs
  (`f3e6c36`).
- `evals/django_ab.py` runs these Django A/Bs (`dd1f38a`). It resets each workspace with
  `robocopy /MIR` and hashes each template once per run (`0516a82`). A reset of the 289 MB
  TokenMaster workspace now takes 0.3 seconds instead of minutes. `--self-test` covers both.
- Graphify was upgraded from 0.9.84 to 0.9.91, the newest version that the company package feed
  served (`35bc10b`). On Django, `impact` found the same 54 of 56 answer-key callers with either
  version. Both versions miss calls through an import alias.
- Two smaller Django runs earlier that day (`dd1f38a`, `d34b5c3`) used 15 of the 45 tasks. The
  45-task run repeated them and supersedes them.

### Lean tool set for Copilot CLI and the first real-CLI A/Bs — October 18–19, 2026

- `setup.py` now adds `graphify-out/` to `.gitignore`. Before, `rg` searched graphify's 9.5 MB
  `graph.json` (`319d1b2`, October 19).
- Without a model, a repository-wide `rg` for "who uses X" printed 128,279 tokens for 40 Django
  symbols; `impact` returned 8,401. For "where is X defined", `rg` printed 992 tokens and
  `locate` returned 2,116 (`319d1b2`). These are raw `rg` outputs; Copilot's search tool shortens
  long results.
- The launcher now applies a lean tool set by default (`981444d`, October 19).
  - It passes `--excluded-tools` for 11 built-in tools that no session called in the October 18
    runs: `session_store_sql`, `task`, `read_agent`, `write_agent`, `list_agents`, `skill`,
    `sql`, `read_powershell`, `stop_powershell`, `list_powershell` and
    `fetch_copilot_cli_documentation`. One later stock session (P13, October 19) called `task`.
  - It skips this when the user passes `--all-tools`, chooses tools, or runs a subcommand.
  - Without a provider URL, it runs Copilot CLI with its normal routing and the lean tool set.
  - In a one-task probe (Copilot CLI 1.0.78-3), the `gpt-6-astra` system prompt fell from 7,216 to
    5,117 tokens, and
    the session from 27,255 to 13,702 raw tokens.
- A 27-task A/B on this repository (`c5681a7`, October 19, exploratory): full TokenMaster used
  44.8% (`gpt-6-astra`) and 53.5% (`claude-opus-5.5`) fewer raw tokens than stock. Cost fell
  62.8% and 51.2% with sessions back to back, and 40.8% and 43.9% with every first call
  re-priced as cold. Passed: stock 27/27 and 27/27; TokenMaster 27/27 and 26/27.
- The bridge also supports Anthropic Messages, because GitHub's API serves `claude-opus-5.5`
  only on Anthropic Messages and Chat Completions (`5524197`, October 18). An A/B before the
  lean tool set raised raw tokens by 7.6% (`gpt-6-astra`) and 2.4% (`claude-opus-5.5`), and
  lowered cost by 14.3% and 19.8%.
- `brainspace_setup.py --host copilot` no longer installs the `brainspace` MCP server
  (`763d451`, October 18). Its 5 tools got no calls in live sessions, and their definitions
  added about 500 tokens to each call. `--brainspace-mcp` installs it; a reinstall removes an
  owned one. The navigation tool descriptions now say which searches and reads they replace.
- PRS-5, a pre-registered real-CLI study (`dec1bb2`, `3f2b5a9`), stopped after 10 of 32
  sessions on October 18. Its partial data are kept as evidence, not as a study result.

### Copilot CLI bridge and a live fix for the v6 hook — October 18, 2026

- New opt-in `brainspace_copilot_bridge.py` runs Copilot CLI in bring-your-own-key mode through
  a local bridge. The bridge applies the cache-stable system prompt and v6 shaping (grep, glob
  and whole-file view results) to every request. Copilot CLI keeps its full tool set. The bridge
  never reads, stores or adds credentials. `brainspace_setup.py --host copilot` installs it.
  See `docs/COPILOT_BRIDGE.md`.
- Live checks with Copilot CLI 1.0.78-3: through the bridge, every later session's first call
  read about 13,400 tokens from the cache. Without the bridge, no first call did. One-line edits
  through the bridge were correct, and an interactive session worked. (Corrected October 23: the
  later checks were labeled 1.0.98, but `--no-auto-update` ran the bundled 1.0.78-3 there too.)
- Fix: Copilot CLI 1.0.78-3 sends the hook's `toolArgs` as a JSON string, so the v6
  `view` hook changed nothing. The hook now parses the string. In live sessions, the model then
  received a 1,799-character digest instead of a 20,112-character view. 1.0.98 was not checked.
- Finding: Copilot CLI refuses plain whole-file views of larger files. It refused a 22.4 KB file
  and a 37.3 KB file. v6 read digests apply only below that limit. In both live hook sessions,
  the model then read the file again with `forceReadLargeFiles`, so the hook saved nothing there.

### Cache-stable system prompt and PRS-4 — October 18, 2026

- The native Copilot route moves Copilot CLI's per-session `Session folder:` line from the
  system prompt to the first user message (`stable_session_prefix` in
  `brainspace/native_transport.py`; transport version `native-responses-transport-v2`).
  - The system prompt is then the same for every session in the same working folder.
  - A new session's first call can then read that prompt from the provider's cache. This
    works only if another session sent the same prompt within the cache lifetime.
  - The rewrite is a no-op when the line is absent or ambiguous. It gives the same bytes on
    every call of a session.
- PRS-4 (pre-registered, 360 live sessions, 24 fresh blind-authored tasks) measured billed
  cost per finished task against stock. Every arm passed 120/120.
  - Under continuous use, v7 with the cache-stable system prompt cost 49.8% less (95% CI
    −57.1% to −42.9%).
  - v7 alone cost 18.2% less.
  - Re-priced as if every first call missed the cache, v7 with the cache-stable system prompt
    cost 18.9% less.
  - See `docs/PRS4_RESULTS.md`.
- In one cache-lifetime probe, the cached prompt was still in the cache after 6.5 minutes. It
  was gone after 31 minutes.

### v6 as the default for Copilot — October 18, 2026

- The native Copilot route (`brainspace_tools.py native-copilot`) now defaults to
  `request-policy-v6`, the configuration measured in PRS-2 and PRS-3. Before, its
  default turned the optimizer off. `--runtime-policy` still overrides it.
- The native transport now keeps the client's `parallel_tool_calls` instead of
  forcing it to `false`; when the client sends no value it defaults to on. Copilot
  CLI sends `true`.
- The Copilot output hook applies `request-policy-v6` to whole-file `view` results
  instead of lossless JSON whitespace compaction. v6 does not compact JSON, and the
  measured v6 configuration did not either.
- `brainspace_setup.py --host copilot` installs the hook by default.
  `--no-copilot-output-hook` skips it. If the user has set `disableAllHooks`, the
  hook is skipped but the MCP server still installs; an explicit
  `--copilot-output-hook` still fails in that case.
- The v6 hook has offline contract tests only. It has not yet had a native Copilot
  CLI lifecycle run.

### v7 navigation in host setup — October 18, 2026

- `setup.py` now installs one MCP server, `tokenmaster-nav` (`navigation_mcp.py`),
  with the three v7 tools. Only the server and the three modules it imports are
  copied. The symbol index is prebuilt, and the server builds it on first use if it
  is missing.
- Pre-v7 graph servers are removed on install and uninstall, but only when
  TokenMaster's ownership receipt says it installed them: `graphify-nav`, which
  exposed graphify's 6 tools, and `codegraph`. Codegraph provisioning
  (`--install-codegraph`) is gone; PRS-2 measured its `codegraph_explore` source
  dumps as the most expensive graph tool.
- The Claude and Copilot agent templates replace 1,383 tokens of routing rules with
  the 66-token hint tested in PRS-3. Their task-discipline, memory and freshness
  sections remain. Those sections were not part of the PRS-3 configuration.
- Added `tests/test_navigation_mcp.py`, which runs the installed layout over MCP
  stdio. The setup test now covers the upgrade path.

### Graph-first navigation (v7) and PRS-3 — October 18, 2026

- Added `brainspace/symbol_index.py` (v7). It keeps a SQLite index of Python
  symbols, Markdown sections and JSON keys with exact line ranges, and offers three
  compact tools:
  - `locate` finds a symbol, or returns a file's outline.
  - `read_symbol` returns exactly one symbol, file or line range.
  - `impact` lists callers. Call sites resolved by graphify come first; call sites it
    missed are added from name matches and marked `[name]`; edges from files edited
    since the graph was built are dropped.
  - Every result stays under 2,400 tokens, and the three tool definitions cost 269
    tokens.
- Added `evals/run_prs3_study.py`, `evals/prs3_tasks.json`,
  `docs/PRS3_PROTOCOL.md` and `docs/PRS3_RESULTS.md`.
- PRS-3 (pre-registered, 480 live sessions, 24 fresh blind-authored tasks):
  - v7 lowered cost by 22.0% against stock (95% CI −35.4% to −8.9%, Holm
    p = 0.006). Quality was unchanged at 120/120.
  - v6 replicated, at −13.0% against stock.
  - v7 against v6 was −10.4%, which is not significant (p = 0.16). The goal of at
    least 30% savings is not met.
- v7 is not yet wired into host setup.

### `request-policy-v6` and PRS-2 — October 18, 2026

- Added `request-policy-v6` (`brainspace/v6_shaping.py`):
  - Each tool result is shaped by a deterministic, position-independent function,
    so earlier messages never change and provider prompt caches stay valid.
  - Search and list output is folded losslessly.
  - Oversized results become digests that state what was omitted and how to fetch it.
  - Tool notices are kept verbatim.
  - v6 adds no recovery tool and cannot be combined with prompt guidance.
- `ResponsesTransport` gained a `parallel_tool_calls` flag (default unchanged).
- PRS-2 (pre-registered, 216 live sessions):
  - On 12 fresh tasks, v6 lowered cost by 11.6% (95% CI −20.8% to −3.8%) and raw
    tokens by 17.2%, with quality unchanged at 36/36.
  - On 12 older tasks, it lowered cost by 16.8%.
  - Graph tools as shipped raised cost by 12.9%.

### PRS-1 pre-registered study and retraction — October 18, 2026

- Retracted the October 17 savings claims (−83.29%, −73.19%, −65.68%, −48.51%,
  −44.20%, −43.14%). They came from synthetic padded modules, scripted file reads,
  unused tools in the baseline, a misconfigured Headroom adapter, and ignored
  prompt caching.
- Added `evals/run_prs1_study.py`, `evals/prs1_tasks.json`,
  `docs/PRS1_PROTOCOL.md` and `docs/PRS1_RESULTS.md`. Together they make up a
  pre-registered 252-session live study on 12 blind-authored tasks from this
  repository, with 7 arms and the real Copilot CLI system prompt.
- Results:
  - No TokenMaster configuration significantly reduced total tokens: v5 +7.8%,
    graph −1.1%, graph + v5 +4.8%.
  - v5 raised cache-weighted cost by 61.6% (95% CI +19.6% to +111.0%).
  - Every TokenMaster arm passed 36/36.
- Recorded product gaps, left unfixed:
  - `parallel_tool_calls` is forced to `false`.
  - v5 breaks the provider's prompt cache.
  - `exact_reuse` skips `view` reads.
  - The agent text names stale codegraph tools.

### Experimental `request-policy-v5` — October 17, 2026

- Added `request-policy-v5` (`brainspace/v5_reducer.py`). It is wired into
  `request_policy.py`, `pipeline.py`, `runtime_policy.py` and `runtime.py`, and
  preserves the `v1`–`v4` policy identities.
- v5 keeps the newest tool result verbatim. It compacts older reads (code
  skeletons, JSON overviews, Markdown and log summaries) behind one
  `compact-root-v1` reference (`[[BR:<64-hex>|r=1]]`) backed by SQLite `CCR`.
- Qualified GitHub Copilot CLI `1.0.98` in `native_copilot.py` and `native_runtime.py`.
- Added synthetic sandbox harnesses (`run_isolated_sandbox_savings.py`,
  `run_native_copilot_sandbox.py`, `run_2m_4way_sandbox_study.py`,
  `run_full_stack_graph_v5_study.py`). Their savings figures are retracted; see
  the October 18 entry.

### Conservative request-policy repair — October 8, 2026

- Added opt-in V3 exact visible-read reuse: retain unique evidence, require
  bound executor receipts, verify full reconstruction, and guard the complete
  request without lossy callbacks, external recovery, or task-mode instructions.
- Added the explicit `request --conservative --source-reads` CLI path and
  preserved disabled defaults and legacy V1/V2 transformation behavior.
- Fixed successful `fetch_artifact` alias receipts to retain the actual
  model-facing tool identity; failed and mismatched reads remain untrusted.
- Replayed 69 prior baseline requests unchanged. A new frozen paired run matched
  baseline on six reading questions and used 9.9% fewer gateway-reported task
  tokens on four deliberate repeated-read probes, with all answers correct
  and no extra requests. This is not a general savings or promotion claim.
- Added corruption, CLI/installed-copy, negative-control, and failure-accounting
  tests. Historical captures and the previous unsuccessful scorecard are retained.

### Token-only foundations and conservative parity work — October 4, 2026

- Added pinned reference measurement identities, complete task/call inventories,
  sealed learning accounting, and independent fixed/anytime confirmation.
- Added a durable bounded hill-climber with immutable safe policy neighbors,
  registry-only promotion, stale-version checks, cancellation and rollback.
- Added the opt-in typed Jev client. Jev remains advisory; it never provides
  authorization or its own correctness certificate. No credentials are persisted.
- Added task/session contracts, bounded review, explicit request planning and
  protected instructions, tool pairs, recent results and declared stable prefixes.
- Repaired the recovery benchmark: it now retrieves emitted references and checks
  exact equality, distinguishes root/fragment/no-op/unverified results, and never
  equates storage recovery with successful task completion.
- Made code/prose conservative by default; skeletons and lossy overviews are
  explicit. Added final representation guards and removed savings footers.
- Added scoped, digested, paged Unicode recovery and bounded exact search.
- Added schema-preserving Claude output adapters, explicit Codex configuration,
  safe owned-setting install/uninstall, and pinned offline-at-launch runtimes.
- Added graph provenance, source/index freshness and bounded enumeration.
- Replaced current README efficiency/host claims with explicit evidence boundaries.
  No monetary objective or model-weight changes are part of this implementation.
- Added a frozen-source real-model challenge runner, separately graded synthetic
  workspaces, bounded WSL code execution and complete visible call captures.
- Added an offline whole-task savings audit with exact recounting, source/call/
  outcome hashes, explicit review opt-in, separate bridge-reported diagnostics,
  per-pair results and retained-receipt verification. No statistical certificate
  is issued from the non-IID pilot.
- Added compact task-contract rendering without machine/session telemetry, and
  repaired a Windows cleanup-test startup race with bounded readiness and an
  exact retained descendant handle.
- Repaired native Claude MCP text-result handling using captured bare content
  arrays; preserved mixed media, structured strings, errors and interruption
  bypasses under an explicit updated contract.
- Added an 11-cell native envelope matrix and real temporary user-settings
  install/uninstall verification, with complete provider-result comparisons,
  helper-source integrity checks and unrelated-configuration preservation.

**Historical notes below describe the earlier implementation and measurements.**
Their blanket losslessness, stable-ratio, default-skeletonization, unpinned-launch
and host-verification claims are superseded by the current contracts and
verification matrix. They are retained for history, not current release evidence.

### Added — Rust as a first-class language

Both token-economics layers now treat Rust the way they treat Python.

- **Brainspace code compressor skeletonizes Rust** (`brainspace/compressors/code_compressor.py`).
  The compressor is now spec-driven: a small per-language table names the grammar
  to load and the node roles that drive the walk, so Python and Rust share one
  engine. For Rust it elides `function_item` bodies (including trait *default*
  methods), recurses into `impl` / `trait` / `mod` blocks, and keeps the
  structural signal verbatim — `struct` / `enum` fields, bodiless trait method
  signatures, `use`, `const`, `///` doc comments and `#[attributes]`. Lossless
  recovery and determinism hold exactly as for Python.
- **Language is resolved from the file extension** (`brainspace/router.py`). The
  router now threads a `lang` (`.rs` → `rust`, `.py`/`.pyi` → `python`) into the
  code compressor; without it every code output was parsed as the Python default,
  so Rust silently passed through. The `PostToolUse` hook now uses the tool's
  input file path as its routing hint (`brainspace_posttooluse.py`) so a `Read`
  of `foo.rs` actually resolves to Rust.
- **Graph routing surfaces Rust trait implementors** (`graphify_mcp.py`).
  `inheritors` now reads `implements` edges (Rust `impl Trait for Type`) in
  addition to class `inherits`, so "what implements / overrides X" works in
  trait-based languages. graphify already indexes Rust natively via tree-sitter
  with a dense call graph (measured 0.21 `calls`/symbol on a real 4.1k-LOC crate —
  well clear of the sparse-warning floor), so `find` / `callers` / `callees` /
  `impact` / `explain` needed no change.
- **Install wires the grammars so code compression actually runs**
  (`brainspace_setup.py`). The MCP server and hook previously launched with
  `--with mcp` only, which made the code compressor lazy-import-degrade to a no-op
  in every real install (Python included). They now launch with `tree-sitter`,
  `tree-sitter-python`, `tree-sitter-rust`, and `tiktoken`, declared once in a
  shared `RUN_WITH`.

Measured on a real Rust crate (korg, ~4.1k LOC): **66.2% pooled token reduction**
on code outputs across 22 files (`tiktoken cl100k_base`).

### Added — Brainspace, the compression layer

A second token-economics layer that complements graph routing. Routing collapses
the cost of *re-deriving structure*; Brainspace shrinks the *raw tool outputs*
(directory listings, test logs, file dumps) that sit in the transcript and get
re-sent on every subsequent turn. Different token populations, so the savings
compound.

- **Compression engine** (`brainspace/`): a `ContentRouter` that detects content type
  (JSON / code / logs / prose) and dispatches to a per-type compressor, backed by
  the **CCR** (Content-addressed, Cached, Reversible store) — lossy *display*,
  lossless *recovery*. Originals are stashed under `sha256(content)` and replaced
  with stable `[[BR:...]]` placeholders; the model calls `brainspace_retrieve` to get
  exact bytes back. Content-addressing gives free dedup and a cache-stable
  placeholder (it never perturbs the provider's prompt-cache prefix).
- **Dual-host delivery**:
  - **Claude Code** — full layer: a `PostToolUse` hook auto-compresses tool output
    at the append boundary (via the `updatedToolOutput` field) plus model-invoked
    `brainspace_compress` / `brainspace_retrieve` / `brainspace_stats` MCP tools.
  - **GitHub Copilot CLI** — MCP-only (Copilot has no documented output-rewriting
    hook), so compression is model-invoked. Verified end-to-end against the real
    `copilot` binary.
- **`brainspace_benchmark.py`** — a self-serve benchmark that measures compression on
  *your own* files, directories, or piped output, in real `tiktoken` tokens, with
  lossless recovery verified per placeholder. Modes: file/dir args, `--stdin`,
  `--json`, and a no-args demo. Reports per-type results plus an area-under-curve
  projection (a compressed output is re-sent every turn it lingers).
- **`brainspace_setup.py`** — dual-host installer, idempotent and reversible by key
  (`--uninstall` removes only the `brainspace` keys it added). Honors
  `CLAUDE_HOME` / `COPILOT_HOME` for sandboxed installs.

### Measured impact

Real artifacts, real `tiktoken cl100k_base` tokens (reproduce with
`brainspace_benchmark.py`):

| Content type | Example | Reduction | Ratio |
| --- | --- | --- | --- |
| JSON | directory listing, 200 files | 88.0% | 8.36x |
| log | live `pytest -v` run | 83.3% | 5.97x |
| code | real engine source | 35.3% | 1.55x |
| prose | README + research doc | 0.5% | 1.01x (honest negative) |

- Claude `PostToolUse` hook, end-to-end: a 3,226→98 token output (97.0%) with the
  buried `ValueError` preserved.
- GitHub Copilot CLI, real binary, end-to-end: `brainspace_compress` invoked on
  8,299 chars → 303; tool-reported 2,075→55 tokens (97.3%).

### Fixed

- **Never-expand guard now bills tokens, not characters** (`brainspace/router.py`).
  A content-addressed placeholder can be fewer *characters* than the body it
  replaces while tokenizing to *more* tokens (hex hashes and long identifiers don't
  BPE-merge), so a char-based guard could silently cost tokens on code with many
  tiny functions. The guard keeps a cheap char fast-path, then confirms the result
  is token-smaller before accepting. Surfaced by `brainspace_benchmark.py` itself.
- **Markdown / rST now route to prose, not code** (`brainspace/router.py`). Doc files
  embedding code-fence keywords (`import`, `def`) were misdetected as code; the
  filename hint now classifies them as prose first.
- **Code-compressor reduction test de-flaked**: the assertion sat exactly on a 30%
  threshold that real tiktoken measured at 29.5%, making it pass/fail by which
  tokenizer happened to be installed. Lowered to a 25% floor both backends clear.

### Tests

- 120 unit tests across the four compressors, the router (including the
  never-expand-in-tokens regression and code-language resolution), and the
  never-expand invariant — green on both the `tiktoken` and heuristic token
  backends. Rust coverage: skeletonization, lossless recovery, struct/signature
  preservation, determinism, reduction, and graceful no-op when the grammar is
  absent.
- Isolated sandbox harnesses (`sandbox_brainspace/`, kept out of the shipped plugin):
  MCP stdio protocol conformance via the official client, and an 18/18 dual-host
  install + end-to-end verification that never touches the real CLI config.
