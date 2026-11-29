# rocqwash CAPABILITY-INDEX (Tool Capability Contract Surface)

Purpose.  The single contract surface for rocqwash tool capability: one entry
  per tool, transcribed line-by-line from the same-batch word-face census, so
  that callers (workflow tickets, automation tasks, a future MCP layer) invoke
  straight from the entry line instead of hand-writing paths and arguments.
Interface.  Documentation face; each entry carries seven fields: path, one-line
  purpose, invocation form (restored from the argparse word face), a copyable
  example, imports, network face, and the SKIP face.
Dependencies.  Transcribed from the census outputs `census.md` and
  `census-tools.json` (27 `.py` files under `tools/`, AST word-face level) and
  the AST-level flag-shape table `flag-shape.json`; invocation prefixes follow
  each tool's documented form.
Evidence.  Entry lines are transcribed verbatim from the census outputs; the
  light-probe ledger in section 4 records rc and output face for the 8 probed
  items; the transcription-fidelity checks in section 5 record the line-count
  reconciliation.
Exit-codes.  None of its own; exit-code semantics are runtime evidence not
  measured at cast time (census boundary, section 3.1), described per entry as
  documented, with measured rc values for the 8 probed items.


Version anchor: `2a1fe8fab9374d9a6aa7f672071aacfbab73e21e`, measured locally on November 21, 2026 (`git rev-parse HEAD` on the working tree; the remote `main` sits five commits ahead at `02da21f213e23d89d117c5706a3cfed60c29b263` with the tool face unchanged there: 60 `.py` under `tools/` and `TOOL_SPECS` = 42 at that sha, measured). The census re-scan was executed at this anchor (the μ-2 version-anchor re-sync of requirement book v2-B): the census outputs `census.md`, `census-tools.json`, and `flag-shape.json` (60 `.py` files) now sit in this directory beside the builder `census_tools_build.py`. Prior anchors stay on record: the regen generation at `0765d671a63193430de86faf3a9790f2d8a086a0` (November 20, 2026, landed at commit `13cefb0`), the census cast at `5829f6d18a9ee2bc63c19ef46caad115e34a0c85` (November 14, 2026), and the construction-base annotation `d6d0ec75747edee957e334d1ff9391707cb39f21` (November 15, 2026); the pre-regen §1/§2 transcribed lines remain their cast-time word-face facts, and entries added since carry their own integration notes (section 2). At this same HEAD and working tree, the tree_audit registration increment (the `tree_audit` MCP face over the landed `tools/tree_audit.py` census CLI, November 21, 2026) re-ran the census builder into `docs/census-tools.json` (`docs/census.md` section 1 command, same anchor; `meta.py_files_censused` = 60, scope unchanged; the census-provenance note in `docs/census.md` section 8 names the two re-measured faces, `mcp_server.py` and `net_probe.py`) and the MCP roster reading advanced from 42 to 43 (the four-number cross-table below; the §1/§2 transcribed lines of this INDEX stay their cast-time word-face facts, the working-tree drift of the two modified faces is carried by the census provenance note, and the `net_probe` transport-import reading there gains `ssl` from that tool's own unverifiable-registration increment). At the D4-1 count-face cures increment (November 23, 2026, branch `supply/zgx/direction-d1d4-20261123`, working tree at commit `80bde8a`, measured), the four standing counts re-read: census scope 70 (the committed `census-tools.json` meta `py_files_censused` = 70, a re-scan generation newer than the `2a1fe8f` 60), INDEX entries 56 (same count, re-measured), tree `.py` files 72 (`ls tools/*.py | wc -l` = 72, committed face equal), MCP roster 51 (`SELFTEST_ROSTER_COUNT` = 51, `EXPECTED_TOOLS` = 51, `python3 -I tools/mcp_server.py --selftest` word face "MCP-SERVER-SELFTEST PASS (roster 51 specs)"; 50 cli + 1 file faces); the `cw.sh` case-route face reads 74 and is verified by `tools/doc_lint.py` (`docs=74 help_run=74/74`, cap 79); the four-number cross-table below carries the new generation.

## Four-Number Cross-Table (the D4-1 count-face re-sync generation, November 23, 2026)

The four standing counts of the tool face, each bound to its own time point and basis; none is derivable from another (the caller note of `docs/census.md` section 5 applies verbatim). Source of the November 23, 2026 readings: the D4-1 count-face cures increment, measured locally at commit `80bde8a` (branch `supply/zgx/direction-d1d4-20261123`; base `origin/main` = `204f4a4`, drift-verified before the edits). The μ-2 re-sync readings (70-scope predecessor 60 / entries 56 / tree 60 / roster 43 at `2a1fe8f`, November 21, 2026) and the November 20, 2026 regen readings (27 / 59 / 54 / 59 / 25 at `0765d671`, sourced then from the count cross-table deliverable `D:/ComplexAnalysis/attn/_rqw_mcp_regen_20261120/count-table.md`) stay on record in git history as the prior generations' own facts.

| Face | Count | Anchor | Time point | Measurement |
|---|---|---|---|---|
| Census-time cast | 27 | `5829f6d` | November 14, 2026 | transcribed record (the November 14, 2026 census; kept as history, not re-measured) |
| Census re-scan scope | 70 | `80bde8a` | November 23, 2026 | `census-tools.json` meta `py_files_censused` = 70, measured this increment (the committed re-scan product, a generation newer than the μ-2 re-scan); `docs/census.md` section 5; the `2a1fe8f` reading was 60 |
| INDEX entries | 79 | `aa9d0bc` | November 28, 2026, at the repo-sync registration increment (branch `supply/desk-offpeak/stranger-call-beta-20261128`, base `origin/main` = `aa9d0bc` (the probe-proof-face landing), drift-verified by fetch before the edits) | `command grep -c "^### tools/" docs/CAPABILITY-INDEX.md` = 79, measured this increment on the increment tree; advanced by one entry to 79: `repo_sync_status.py` (this increment, live-transcribed from the tool's own `--help` word face and module docstring, not a census product); the `e9146ed` reading was 78 (the capability-ratchet landing increment, branch `supply/rsi-capability-ratchet-20261125`, rebased onto base `origin/main` = `e9146ed` from the `ba47e98` cast base), measured on the merged tree; advanced by one entry to 78: `capability_ratchet.py` (this increment, live-transcribed from the tool's own `--help` word face and module docstring, not a census product); the `5bb53043` reading was 77 (the lean-axiom-sweep registration increment, branch `supply/rec-d2t17-20261126`, base `origin/main` = `5bb53043` (the rec-d2t10 landing), drift-verified by api.github.com before the edits), 76 (the jargon-map-sync registration increment, advanced by `jargon_map_sync.py`), 75 (the periscope registration increment, advanced by `periscope.py`), 74 (the vacgen-coq registration increment, advanced by `vacgen_coq.py`) and 73 (the release-chain registration increment, advanced by `release_chain.py`), the same construction base carrying all four of these increments; the `f46c55d6` reading was 72 (the lean-parity-crosswalk registration increment, advanced by `lean_parity_crosswalk.py`) and 71 (the statement-identity registration increment, advanced by `statement_identity.py`); the `8af55bc3` reading was 70 (the attest-join registration increment, advanced by `attest_join.py`), 69 (the claim-watch registration increment, advanced by `claim_watch.py`) and 68 (the axiom-audit registration increment, advanced by `axiom_audit.py`); the `1b768a80` reading was 67 (the source-fetch registration increment, advanced by `source_fetch.py`; the same construction base also carries the numeric-probe reading 66); the `d3ca903a` reading was 65 (the sweep-verdict registration increment, advanced by `sweep_verdict.py`); the `c08cdbe7` reading was 64 (the exp-port registration increment, advanced by `exp_port.py`); the `2af7129` reading was 63 (the census-rescan registration increment); the `8954650` reading was 62; the cast-time reading on the increment's own branch base `ba47e98` was 57 on the increment's lineage (56 on the main lineage at the same sha, advanced to 57 by the capability_ratchet entry itself) |
| Tree `.py` files | 83 | `aa9d0bc` | November 28, 2026, at the repo-sync registration increment (branch `supply/desk-offpeak/stranger-call-beta-20261128`, base `origin/main` = `aa9d0bc` (the probe-proof-face landing), drift-verified by fetch before the edits) | `ls tools/*.py \| wc -l` = 83; committed face `git ls-tree HEAD tools/` = 83 `.py` (measured this increment); advanced by one file to 83: this increment's `repo_sync_status.py`; the `e9146ed` reading was 82 (the capability-ratchet landing increment, branch `supply/rsi-capability-ratchet-20261125`, rebased onto base `origin/main` = `e9146ed` from the `ba47e98` cast base), measured on the merged tree; committed face `git ls-tree HEAD tools/` = 82 `.py`; `find tools -name '*.py'` = 82 (no nested `.py` outside the top level); advanced by one file to 82: this increment's `capability_ratchet.py`; the `e9146ed` reading was 81; the `8954650` reading was 80 (the independence-screener registration increment); the `98e2bc9` reading was 79 (the require-rewire registration increment); the `ce1cc72` reading was 78 (the T8/T7 registration generation); the `8773461` reading was 75, advanced nine files since (pipeline_lite `413d7a6`, anchor_guard `d71d538`, count_guard `9c6ed2a`, mutant_manifest + coqtop_batch + qed_cost_lint + require_rewire + independence_screener + census_rescan of November 26); the `80bde8a` reading was 72; the `2a1fe8f` reading was 60; the cast-time reading on branch base `ba47e98` was 76 (75 on the base tree, advanced by this increment's `capability_ratchet`) |
| MCP roster | 68 | working tree (uncommitted) | November 29, 2026, at the M-U async-task registration increment (this increment, on the skills/experience/memory builtin read-face increment tree `aa9d0bc`, measured locally, zero network) | `TOOL_SPECS` in `tools/mcp_server.py` = 68 (`SELFTEST_ROSTER_COUNT` = 68) and `EXPECTED_TOOLS` in `tests/t_mcp_face.py` = 68, set-equal, zero duplicates on either side, measured this increment; 57 cli + 1 file + 6 builtin + 4 task faces; the live word face `python -I tools/mcp_server.py --selftest` reads "MCP-SERVER-SELFTEST PASS (roster 68 specs, name map complete, schema validation green)", rc 0; advanced by four faces to 68: this increment's four in-server async task faces (`tasks_create` / `tasks_status` / `tasks_cancel` / `tasks_result`, spec kind task: no backing CLI at call time, the slow-lane admission family served in-process by the shared dispatcher over the bounded worker queue - queue cap 4 with the typed TASK-QUEUE-FULL overflow refusal, duplicate-lane debounce TASK-LANE-BUSY, whole-tree cancel (Windows taskkill /T /F, POSIX killpg on the child's own process group), the 1800 s default deadline landing failed with the reason naming timeout, the artifact log under the system temp directory with md5 taken at finalize, the verdict law PASS only for a done task with rc 0, never a false PASS; zero network at the face, the generic lane's flag set exactly the registered exposure surface of its target tool so no withheld write face can be formed from the task wire); the `aa9d0bc` reading was 64 (`SELFTEST_ROSTER_COUNT` = 64; 57 cli + 1 file + 6 builtin faces; the live word face `python3 -I tools/mcp_server.py --selftest` reads "MCP-SERVER-SELFTEST PASS (roster 64 specs, name map complete, schema validation green)", rc 0; advanced by six faces to 64: that increment's six in-server builtin read faces (`skills_list` / `skills_get` / `exp_list` / `exp_get` / `memory_list` / `memory_get`, spec kind builtin: no backing CLI, served in-process by the shared dispatcher, zero network, zero writes, ungated, every payload passing the serve-time credential scan, a hit the typed CREDENTIAL-SCAN-REFUSAL error result)); the `aa9d0bc` reading was 58 (`SELFTEST_ROSTER_COUNT` = 58; 57 cli + 1 file faces; advanced by one face to 58: the `repo_sync_status` read-only face, the server-side require-fresh staleness gate and the initialize repository block hanging their contracts on that measurement); the `e9146ed` reading was 57 (56 cli + 1 file, the capability-ratchet landing increment, branch `supply/rsi-capability-ratchet-20261125`), measured on the merged tree; the chain before it: `TOOL_SPECS` in `tools/mcp_server.py` = 57 (`SELFTEST_ROSTER_COUNT` = 57, `tools/mcp_server.py:96`) and `EXPECTED_TOOLS` in `tests/t_mcp_face.py` = 57, set-equal, zero duplicates on either side, measured this increment; 56 cli + 1 file faces; the live word face `python3 -I tools/mcp_server.py --selftest` reads "MCP-SERVER-SELFTEST PASS (roster 57 specs, name map complete, schema validation green)", rc 0; advanced by one face to 57: this increment's `capability_ratchet` read/plan face (the ledger `--append` face staying CLI-side per the ledger-append-face layer law); the `e9146ed` reading was 56 (55 cli + 1 file; the row count token was corrected 55 to 56 at the count-face cures increment (branch `supply/count-face-cures-20261125`, November 26, 2026): the `55` token was a token-swap of the `9dc8058` historical reading while every live face reads 56 (code, both README roster lines, and the selftest word face), first caught machine-side by `tools/count_guard.py` R3 and independently reported by the external evaluation follow-up); the `9dc8058` reading was 55 (54 cli + 1 file, the R2-122 formal-audit trust-face registration generation, advanced by the anchor_guard exposure-list gate face carrying only the read-only standalone `--selftest` face); the `80bde8a` reading was 51 (50 cli + 1 file, the count-face cures increment generation, advanced by the four R2-122 faces attest_join/frozen8/verify_vo/gate4_comment_guard); the `2a1fe8f` reading was 43 (41 cli + 2 file), the re-scan generation reading was 42 (40 cli + 2 file), advanced by one face then via `tree_audit`; the `0765d671` reading was 25, advanced across the MCP roster expansion work streams (work stream 1 `a07403e` measured 25 to 31) |

Delta note, current at this increment: tree 72 against index 56 leaves sixteen `.py` files without an index entry (`attest_join.py`, `axiom_audit.py`, `capability_index.py`, `claim_watch.py`, `exp_port.py`, `jargon_map_sync.py`, `lean_axiom_sweep.py`, `lean_parity_crosswalk.py`, `mcp_server.py`, `numeric_probe.py`, `periscope.py`, `release_chain.py`, `source_fetch.py`, `statement_identity.py`, `sweep_verdict.py`, `vacgen_coq.py`; re-measured this increment — `mcp_server.py` deliberately carries no hand-written entry per section 6, the rest await their own lanes, the tool-table routing debt this note recorded (drift=2: `attest_join.py` and `lean_parity_crosswalk.py` without a `cw.sh` case route, plus `count_guard.py` which landed unrouted after this note was written) was retired at the count-face routing increment of November 26, 2026 (branch `supply/rec-t2-20261126`): all three now carry the four-place `cw.sh` route and the `doc_lint` tool-table face reads unrouted=none; the names still lack index entries and await their own lanes). Index entries pointing at absent files: 0 (re-measured this increment).

Update note, November 26, 2026, driver2 registration lane: the awaiting-lanes list above is closed — `exp_port.py`, `sweep_verdict.py`, `numeric_probe.py`, `source_fetch.py`, `axiom_audit.py`, `claim_watch.py`, `attest_join.py`, `statement_identity.py`, `lean_parity_crosswalk.py`, `release_chain.py`, `vacgen_coq.py`, `periscope.py`, `jargon_map_sync.py`, and `lean_axiom_sweep.py` carry section-2 entries as of the `supply/rec-d2t4-20261126` through `supply/rec-d2t17-20261126` increments (index entries 63 to 77, each increment's reading on the cross-table row above; every entry transcribed from its live `--help` word face and module docstring under the registration precedent, all four-place `cw.sh` routes pre-existing, `doc_lint` unrouted=none at every step); `capability_index.py` stays excluded per this note's self-reference carve-out and `mcp_server.py` per section 6, so no entryless `.py` remains on the tree beyond those two deliberate faces. Index entries pointing at absent files: 0 (re-measured this increment).

Delta note, current at the section-1 backfill increment (re-measured on the increment branch, November 27, 2026): tree 82 against index 80 leaves two `.py` files without an index entry (`capability_index.py` — the self-reference carve-out, `mcp_server.py` — deliberately no hand-written entry per section 6; the carve-out convention is entry-level, and both files carry section 1 census rows like every other censused file as of the backfill increment). The missing-entries debt (count_guard.py and pipeline_lite.py, entries landed PR #94) and the summary-table backfill face are both closed: the section 1 table now carries 82 rows == the census's 82 files, set-equal by name, sorted, zero duplicates — the cast table had carried 58 of the 82, the missing-entries supplement added two (PR #94), and this backfill adds the remaining 22 rows transcribed mechanically from the generation-3 census with the kind-to-token mapping disclosed in the landing commit. `capability_ratchet.py` carries the `cw.sh` case route `capability-ratchet` (four registration places); the route count is 86, the distinct routed targets 84, the registry union 84, and the README-cw title/targets tokens 86/84 (re-measured this increment). Index entries pointing at absent files: 0 (re-measured this increment).

Delta note, current at the repo-sync registration increment (re-measured on the increment tree, November 28, 2026): tree 83 against index 81 leaves two `.py` files without an index entry (`capability_index.py` — the self-reference carve-out, `mcp_server.py` — deliberately no hand-written entry per section 6; both carry section 1 census rows like every other censused file as of the backfill increment). `repo_sync_status.py` carries the four-place `cw.sh` route `repo-sync-status` (registered this increment, the route face landed with the entry, no standing debt); the route count is 87, the distinct routed targets 85, the registry union 85, and the README-cw title/targets tokens 87/85 (re-measured this increment). Index entries pointing at absent files: 0 (re-measured this increment).

Delta note, current at the M-U async-task registration increment (re-measured on the increment tree, November 29, 2026): tree 83 against index 81, both unchanged from the repo-sync generation - the four task faces are in-server faces of `tools/mcp_server.py` (spec kind task), no new `.py` file lands, and the two deliberate entryless faces stay `capability_index.py` (the self-reference carve-out) and `mcp_server.py` (no hand-written entry per section 6); the MCP roster row above carries this increment (64 -> 68, the four task faces `tasks_create` / `tasks_status` / `tasks_cancel` / `tasks_result`). Index entries pointing at absent files: 0 (re-measured this increment).

Update note, November 29, 2026, the M-U async-task registration lane: the four new faces (`tasks_create`, `tasks_status`, `tasks_cancel`, `tasks_result`) declare spec kind `task` - in-server async faces with no backing CLI at call time, the skills/experience/memory builtin-kind precedent generalized to the process-spawning admission family - so they owe no section 2 tool entry and no section 1 row of this file. Their lane targets are the existing registered surfaces (`tools/capability_ratchet.py --measure`, `tests/test_tool_selftests.py`, `tests/run_tests.sh`, `tools/vacgen.py` with the caller --in/--out family, and the generic lane over registered tools/ CLI faces), the generic lane's flag set is exactly the flags those registered MCP faces already expose (no withheld write face can be formed from the task wire), and the four named lanes are the recommended route for all long-running lane work (M-U5). The awaiting-lanes list stays closed; no route face changes (the four faces ride the shared dispatcher, not `cw.sh`).

## 0. Positioning and How to Read


**Positioning**: this file is the single contract surface for rocqwash tool capability. One entry per tool, transcribed line-by-line from the same-batch word-face census; callers (workflow tickets, automation tasks, a future MCP layer) invoke straight from the entry line instead of hand-writing paths and arguments. Each entry carries seven fields: path, one-line purpose, invocation form (restored from the argparse word face), a copyable example, imports, network face, and the SKIP face.

When invoking from an entry, record the HEAD sha used as the version anchor; after HEAD advances, re-check the entry face following the sync duty.

**Evidence and boundary**:
- Per-item lines are transcribed verbatim from the census outputs `census.md` and machine-readable `census-tools.json` (AST word-face level; run under `python -I` with zero network; the census executed, imported, and spawned no tool). The census outputs in this directory are the re-scan generation: 60 `.py` files under `tools/`, re-scanned November 21, 2026 at HEAD `2a1fe8fab9374d9a6aa7f672071aacfbab73e21e` (the μ-2 re-sync; the prior generation, 59 `.py` files at `0765d671a63193430de86faf3a9790f2d8a086a0` of November 20, 2026, stays on record in git history at `13cefb0`). The first cast (27 `.py` files, census time November 14, 2026 at `5829f6d18a9ee2bc63c19ef46caad115e34a0c85`) stays on record as the source generation of the original transcribed entries; entries cast after a census carry their own integration notes (section 2), and the ten regen-generation entries carry the missing-entries supplement's measured faces with that supplement's own negative-finding boundary.
- Example lines are restored from the argparse/usage word faces (AST-level flag-shape table `flag-shape.json`; classification rule: `action=store_true/store_false/count` is boolean, everything else is value-taking) with no invention: positional arguments appear as `<name>` placeholders, value-taking flags as `--flag <value>`, boolean flags copyable as written. An example shows the call form, not a statement of which options are required; the invocation line carries the full flag face.
- Invocation prefixes follow each tool's documented form (`python` or `python3`); use the interpreter available in the calling environment.
- Exit-code semantics are runtime evidence not measured at cast time (census boundary §1); the light-probe ledger in §4 records rc and output face for the 8 measured items; the remaining items await the later verification step.
- Non-`.py` faces in `tools/` sit outside the census scope, recorded as metadata; their contract faces are not in this index. At the first cast, `cpu_guard.sh` (4,053 B) was the only such file; at the re-scan (November 20, 2026) the metadata face is `cpu_guard.sh` (4,581 B), `taxonomy.json` (3,560 B), `vacgen_env_note.md` (5,639 B), twelve `.py.zh.md` archive files, and `__pycache__/`; at this re-scan (November 21, 2026) it is `cpu_guard.sh` (4,581 B), `taxonomy.json` (11,939 B), `vacgen_env_note.md` (5,639 B) plus its `.zh.md` sibling archive, twelve `.py.zh.md` archive files, and `__pycache__/` (census section 1 boundary).

## 1. Summary Table

| File | Bytes | Lines | Doc | Arg | Pos/Opt | Network face (word) | Env markers | Basis |
|---|---|---|---|---|---|---|---|---|
| _abl1_4b_compile.py | 3,451 | 80 | Y | N | 0/0 | zero | ocaml(15) | usage |
| _gen_fin_mac.py | 9,001 | 166 | Y | Y | 0/6 | zero | ocaml(7), coq(12), thermal(3), runner(1) | arg |
| _http_backoff.py | 5,082 | 110 | Y | N | 0/0 | zero | none | usage |
| ai_flavor.py | 20,687 | 481 | Y | Y | 0/5 | zero | none | arg |
| ai_flavor_apply.py | 54,124 | 1,299 | Y | Y | 0/7 | urllib.request | env | arg |
| anchor_guard.py | 58,990 | 1,333 | Y | Y | 0/7 | zero | env (ROCWASH_ROCQ, ROCWASH_COQCHK) | arg |
| attest_join.py | 46,468 | 1079 | Y | Y | 0/5 | zero | coq(12) | arg |
| auto_merge.py | 28,831 | 636 | Y | Y | 0/10 | zero | none | arg |
| auto_round.py | 84,108 | 1,898 | Y | Y | 2/22 | zero | none | arg |
| axiom_audit.py | 43,335 | 994 | Y | Y | 0/10 | zero | env (ROCWASH_ROCQ), coq(31), lean(22) | arg |
| axiom_guard.py | 22,281 | 504 | Y | Y | 0/7 | zero | env (ROCWASH_ROCQ, ROCWASH_COQCHK) | arg |
| b_gate_audit.py | 21,052 | 498 | Y | Y | 0/1 | zero | none | arg |
| baseline_diff.py | 41,200 | 800 | Y | Y | 2/2 | zero | none | arg |
| bus_feeder.py | 33,027 | 749 | Y | Y | 1/4 | zero | none | arg |
| calibration_ledger.py | 32,404 | 747 | Y | Y | 0/12 | zero | env (ROCWASH_EXPERIENCE_DIR) | arg |
| capability_index.py | 26,815 | 641 | Y | Y | 0/3 | zero | none | arg |
| capability_ratchet.py | 78,135 | 1,629 | Y | Y | 0/10 | zero | none | arg |
| census_rescan.py | 26,326 | 600 | Y | Y | 0/6 | git: git git push | ocaml(4), coq(9), thermal(2), runner(1), lean(4), win(3), mac(5) | arg |
| chain_graph.py | 14,854 | 335 | Y | Y | 1/3 | zero | none | arg |
| ci_triage.py | 121,218 | 2,194 | Y | Y | 0/11 | urllib.request | coq(109), win(4), runner(2) | arg |
| claim_watch.py | 66,458 | 1443 | Y | Y | 0/6 | git: fetch / socket+ssl+urllib.request | none | arg |
| contrib_intake.py | 62,133 | 1,365 | Y | Y | 0/11 | git: clone | coq(23) | arg |
| coqtop_batch.py | 11,107 | 267 | Y | Y | 0/4 | zero | env (ROCWASH_COQTOP), coq(19) | arg |
| count_guard.py | 25,212 | 620 | Y | Y | 0/3 | zero | env (ROCWASH_TOOLS_DIR), coq(5) | arg |
| cw_doctor.py | 58,988 | 1,176 | Y | Y | 0/15 | zero | env, coq(5), dyld(31), thermal(5) | arg |
| cw_sentinel.py | 119,753 | 2,168 | Y | Y | 0/23 | http.client, socket, urllib.request | coq(1), thermal(3) | arg |
| doc_lint.py | 61,486 | 1,291 | Y | Y | 0/3 | zero | none | arg |
| evolution_dashboard.py | 38,249 | 811 | Y | Y | 0/8 | zero | none | arg |
| evolve.py | 90,890 | 1,819 | Y | Y | 0/19 | zero | coq(7) | arg |
| exp_port.py | 23,301 | 541 | Y | Y | 1/13 | zero | env (ROCWASH_EXPERIENCE_DIR) | arg |
| flaky_guard.py | 49,683 | 1,173 | Y | Y | 0/18 | zero | env (ROCWASH_ADVISORY_ROSTER, ROCWASH_PY, ROCWASH_TESTS_EXCLUDE, ROCWASH_TESTS_ONLY) | arg |
| gap_cluster.py | 30,859 | 657 | Y | Y | 0/4 | zero | none | arg |
| i18n_pipeline.py | 80,939 | 1,939 | Y | Y | 0/4 | zero | env | arg |
| i18n_translate.py | 45,371 | 1,301 | Y | Y | 0/13 | urllib.request | env | arg |
| i18n_verify.py | 47,407 | 1,030 | Y | Y | 0/13 | zero | none | arg |
| independence_screener.py | 14,432 | 338 | Y | Y | 0/4 | zero | coq(8) | arg |
| jargon_apply.py | 41,610 | 967 | Y | Y | 0/10 | zero | none | arg |
| jargon_map_sync.py | 81,054 | 1749 | Y | Y | 0/6 | zero | none | arg |
| lean_axiom_sweep.py | 127,022 | 2514 | Y | Y | 0/8 | zero | lean(243), win(1) | arg |
| lean_parity_crosswalk.py | 62,468 | 1307 | Y | Y | 0/11 | zero | env (ROCWASH_ROCQ), coq(40), lean(62) | arg |
| lean_sweep.py | 57,056 | 1,089 | Y | Y | 0/16 | zero | lean(23), thermal(1) | arg |
| learning_feedback.py | 35,331 | 740 | Y | Y | 0/1 | zero | none | arg |
| ledger_sync.py | 26,938 | 549 | Y | Y | 0/5 | zero | none | arg |
| mcp_server.py | 167,481 | 3213 | Y | Y | 0/4 | http.client | env (ROCWASH_COQCHK), ocaml(2), coq(11), lean(37), thermal(1) | arg |
| mutant_manifest.py | 11,473 | 261 | Y | Y | 0/5 | zero | coq(8) | arg |
| net_probe.py | 19,076 | 412 | Y | Y | 0/7 | socket, urllib.request | none (network is its subject) | arg |
| netname_normalize.py | 15,059 | 332 | Y | Y | 0/4 | zero | none | arg |
| norm_lint.py | 32,256 | 823 | Y | Y | 0/8 | zero | none | arg |
| numeric_probe.py | 37,496 | 818 | Y | Y | 0/3 | zero | none | arg |
| periscope.py | 75,772 | 1720 | Y | Y | 0/6 | literal only | lean(3) | arg |
| pin_repair.py | 38,338 | 899 | Y | Y | 0/4 | zero | none | arg |
| pipeline_lite.py | 42,272 | 924 | Y | Y | 1/19 | zero | coq(11), lean(1) | arg |
| pushci.py | 108,070 | 2,134 | Y | Y | 0/21 | urllib.request, git: push+ls-remote | env, coq(11) | arg |
| qed_cost_lint.py | 10,003 | 238 | Y | Y | 0/5 | zero | coq(3) | arg |
| red_dispatch.py | 48,353 | 935 | Y | Y | 0/10 | zero | coq(5), thermal(1) | arg |
| registry_audit.py | 51,476 | 1,054 | Y | Y | 0/11 | zero | coq(12) | arg |
| registry_fix.py | 60,064 | 1,161 | Y | Y | 0/8 | zero | env, coq(5) | arg |
| registry_regen.py | 61,590 | 1,346 | Y | Y | 0/15 | zero | coq(37) | arg |
| registry_union.py | 42,872 | 931 | Y | Y | 0/14 | zero | coq(4) | arg |
| release_chain.py | 64,517 | 1314 | Y | Y | 0/11 | urllib.request | none | arg |
| render_events.py | 26,635 | 547 | Y | Y | 0/5 | zero | none | arg |
| repair_scope.py | 78,951 | 1,856 | Y | Y | 0/12 | zero | thermal(1) | arg |
| repair_weekly.py | 34,095 | 769 | Y | Y | 0/13 | zero | none | arg |
| repo_sync_status.py | 10,348 | 230 | Y | Y | 0/3 | zero | none | arg |
| require_rewire.py | 18,721 | 411 | Y | Y | 0/7 | zero | coq(2) | arg |
| roster_resync.py | 27,142 | 619 | Y | Y | 0/4 | zero | none | arg |
| row_render.py | 66,691 | 1,867 | Y | Y | 0/16 | urllib.request | lean(15) | arg |
| scheduler_lite.py | 29,088 | 695 | Y | Y | 1/11 | zero | none | arg |
| select_audit.py | 32,930 | 654 | Y | Y | 0/6 | zero | ocaml/opam token(2) | arg |
| selfevolve_round.py | 31,385 | 732 | Y | Y | 0/4 | urllib.request | env | arg |
| source_fetch.py | 39,817 | 844 | Y | Y | 0/9 | urllib.request | none | arg |
| statement_identity.py | 48,926 | 1114 | Y | Y | 0/4 | zero | none | arg |
| sweep_verdict.py | 31,939 | 696 | Y | Y | 0/3 | zero | none | arg |
| symbiosis_bus.py | 39,500 | 878 | Y | Y | 1/9 | zero | none | arg |
| termbase.py | 22,477 | 520 | Y | Y | 0/5 | zero | none | arg |
| toolchain_dyld_doctor.py | 23,777 | 492 | Y | Y | 0/6 | zero | env, coq(32), dyld(39), thermal(5) | arg |
| tree_audit.py | 17,762 | 411 | Y | Y | 0/3 | zero | none | arg |
| unclog.py | 103,325 | 1,943 | Y | Y | 0/30 | zero | coq(5), thermal(2) | arg |
| uplink.py | 59,383 | 1,392 | Y | Y | 1/15 | zero | none | arg |
| vacgen.py | 122,111 | 2,625 | Y | Y | 0/20 | zero | lean(64), thermal(3) | arg |
| vacgen_coq.py | 68,194 | 1530 | Y | Y | 0/5 | zero | lean(5) | arg |
| verdict_diff.py | 33,797 | 668 | Y | Y | 0/6 | zero | none | arg |
| wash_shape.py | 110,172 | 2,285 | Y | Y | 0/16 | zero | env, coq(6) | arg |


Legend: Doc = module docstring present; Arg = argparse import present; Pos/Opt = positional/optional flag counts; Network face = three-channel word-face reading (zero = no hit in any channel); Env markers = marker families with word-face hit counts (ocaml = ocamlc/ocamldep/opam; coq = coqc/coqtop/coqchk/coqdep/rocq family; thermal = cpu_guard/_THERMAL family; runner = self-hosted/actions-runner; win = Windows guard wording; env = ROCWASH_* environment variables; dyld = macOS dyld tooling face; lean = lake/mathlib/Lean/elan family). Env markers are word-face hits, not proof of runtime requirements (boundary in §3.1). Basis = invocation reconstruction source (arg = argparse; usage = usage string).

## 2. Per-Item Contract Lines

78 items in filename order; each entry transcribes the census verbatim; the only added line is the Example line. (Count line advanced 57 to 77 on November 26, 2026, at the lane-closure count-line increment, branch `supply/rec-d2t21-20261126`: the earlier registration increments left this line at its cast-time 57 while the live count lived on the cross-table row; with the driver2 registration lane closed — fourteen entries landed across `supply/rec-d2t4-20261126` through `supply/rec-d2t17-20261126`, index entries 63 to 77 — the live-count rule is applied to this header face too, `command grep -c "^### tools/" docs/CAPABILITY-INDEX.md` = 77 measured that increment, matching the cross-table row reading. Advanced 77 to 78 at the capability-ratchet landing increment, branch `supply/rsi-capability-ratchet-20261125` (rebased onto `e9146ed`): `command grep -c "^### tools/" docs/CAPABILITY-INDEX.md` = 78 measured on the merged tree, matching the cross-table row reading. Advanced 78 to 80 at the missing-entries supplement increment, branch `supply/rec-idx-debt-20261127` (rebased onto `284dff5`): `count_guard.py` and `pipeline_lite.py` — the two names the delta note recorded as awaiting their own lanes — carry entries now, `command grep -c "^### tools/" docs/CAPABILITY-INDEX.md` = 80 measured this increment on the increment tree.)

Integration note (the capability-ratchet ticket A increment, at cast, November 25, 2026): the capability_ratchet entry below is inserted in filename order (between bus_feeder and calibration_ledger); the purpose, invocation, and example lines are transcribed from this tree's live `python -I tools/capability_ratchet.py --help` word face (rc=0, measured) and the module docstring (not a census product; the same supplement-era negative-finding boundary governs); the section 1 row carries this session's live measurements (Bytes/Lines via `wc`, Doc/Arg/Pos-Opt from the argparse word face, the network and environment cells from the word-face scan: zero transport-class import faces, zero `ROCWASH_*` literals); the Status line is this batch's added line (declared single-line addition). The MCP `capability_ratchet` face (`tools/mcp_server.py` TOOL_SPECS + `SELFTEST_ROSTER_COUNT` 56 to 57, `tests/t_mcp_face.py` EXPECTED_TOOLS 56 to 57, `docs/mcp.md` section 3 row) hangs its contract on this entry; the ledger `--append` face stays CLI-side per the ledger-append-face layer law. The section header count line above is advanced to the live entry count per the live-count rule (56 to 57); the census-scope count, the aggregates at the end of this section, and the section 5 fidelity line stay the records of their own cast times and are not rewritten. Re-measured at the same increment after the tool's hardening pass (read-only in-process derivation, the `--measure --compare` card form made to compare, the `tree_state` record, and the `--append` non-clean-tree guard): the section 1 row carries the re-measured Bytes/Lines and the flag count 0/9 to 0/10 (`--allow-dirty-anchor`), and the entry lines below are transcribed from the re-run live `--help` word face (rc=0) and module docstring.

Integration note (the engine-body ticket, at integration): the seven engine-body entries are inserted in filename order, transcribed from docs/engine-body-capabilities.md (the lane-8 draft) and re-verified live by the integration agent per file (--selftest); the Status line is this batch's added line (declared single-line addition); the section 1 rows carry live measurements on the integration tree; the aggregates below stay the census-time word-face facts.

Integration note (the symbiosis ticket, at integration): the symbiosis_bus entry below is inserted in filename order; the purpose, invocation, and example lines are transcribed from this tree's live `python tools/symbiosis_bus.py --help` word face and the module docstring (not a census product; this entry is transcribed from the live word face); the section 1 row carries live measurements on the integration tree; the Status line is this batch's added line (declared single-line addition). The `symbiosis_status` MCP face in `tests/t_mcp_face.py` (the 25-capability roster) hangs its contract on this entry. `tools/uplink.py` sits on disk untracked (the uplink ticket's deliverable); its census-grade entry awaits that lane's own integration increment and is deliberately not hand-written here.

Integration note (the uplink ticket, at integration): the uplink entry below is inserted in filename order; the purpose, invocation, and example lines are transcribed from this tree's live `python tools/uplink.py --help` word face and the module docstring (not a census product; this entry is transcribed from the live word face); the section 1 row carries live measurements on the integration tree; the Status line is this batch's added line (declared single-line addition). The `cw.sh uplink` route (header table / usage / hint_for / case, all four places) lands with this increment; the measured `grep -c uplink cw.sh` count rides with this note as its evidence. The register file `docs/uplink-intake.jsonl` (schema `rocqwash-uplink/1`, comment-header form, zero real rows) and `tests/t_uplink_shape.py` (run directly, deliberately not rostered in tests/run_tests.sh: the roster count is coupled to the README count lines, whose rewrite belongs to the work stream holding that authorization) hang their contracts on this entry. `docs/uplink_sop.md` is the operation manual.

Integration note (the evolution-dashboard ticket, at integration): the evolution_dashboard entry below is inserted in filename order; the purpose, invocation, and example lines are transcribed from this tree's live `python -I tools/evolution_dashboard.py --help` word face and the module docstring (not a census product; this entry is transcribed from the live word face); the section 1 row carries live measurements on this tree; the Status line is this batch's added line (declared single-line addition). The `cw.sh evolution-dashboard` route (header table / usage / hint_for / case, all four places) lands with this increment, together with the `DEFAULT_HELP_CAP` bump 47 to 48 under the same registered-tool precedent. `tests/t_evolution_dashboard_shape.py` (run directly, deliberately not rostered in tests/run_tests.sh: the roster count is coupled to the README count lines, whose rewrite belongs to the work stream holding that authorization) hangs its contract on this entry. Current-tree state: `docs/round-ledger.jsonl` and `docs/vacgen-reports/` are absent, which is a data state inside the tool's contract (reported as present=false); the curve goes live once the first round row and the first vacgen report land.

Integration note (the bus-feeder ticket, at integration): the bus_feeder entry below is inserted in filename order (between baseline_diff and chain_graph); the purpose, invocation, and example lines are transcribed from this tree's live `py -I -B tools/bus_feeder.py --help` word face and the module docstring (not a census product; this entry is transcribed from the live word face); the section 1 row carries live measurements on this tree; the Status line is this batch's added line (declared single-line addition). The `cw.sh bus-feeder` route (header table / usage / hint_for / case, all four places) lands with this increment, together with the `DEFAULT_HELP_CAP` bump 48 to 49 under the same registered-tool precedent (under concurrent writers, the 47 to 48 bump was landed first by the evolution-dashboard lane). `tests/t_bus_feeder_shape.py` (run directly, deliberately not rostered in tests/run_tests.sh: the roster count is coupled to the README count lines, whose rewrite belongs to the work stream holding that authorization) and `docs/symbiosis_sop.md` section 6 (the feed-face contract increment) hang their contracts on this entry. The recognition-set divergence is on record: the `tools/gap_cluster.py` category token escape `\u5748` (U+5748) differs in code point from the token its own producer emits (U+5751, `tools/vacgen.py` line 2470) and reads only the `category` key spelling, so the feeder pins U+5751 itself and reads both key spellings (the divergence is documented in that tool's extended contract comment and in the SOP section boundary line); the gap_cluster body is outside this ticket's write face.

Integration note (the substrate compile-loop and axiom-guard ticket, at integration): the axiom_guard entry below is inserted in filename order (between auto_round and i18n_pipeline); the purpose, invocation, and example lines are transcribed from this tree's live `py -B tools/axiom_guard.py --help` word face and the module docstring (not a census product; this entry is transcribed from the live word face); the section 1 row carries live measurements on this tree; the Status line is this batch's added line (declared single-line addition). The `cw.sh axiom-guard` route (header table / usage / hint_for / case, all four places) lands with this increment, together with the `DEFAULT_HELP_CAP` bump 49 to 50 under the same registered-tool precedent. This tool is the package's axiom guard (the owner of the repo's most serious misalignment named in audit report section 3.2): compile tri-classification (compile-ok / compile-broken debt register / skip-no-toolchain) plus two-level detection on compile-ok files (light face = per-theorem Print Assumptions census; heavy face = coqchk -o kernel recheck as the authority; the token-quarantine face is not adopted per the gate5 precedent: quarantine only, never a verdict). `ROCWASH_ROCQ` / `ROCWASH_COQCHK` environment gating (unconfigured = rc 111 honest skip). Write faces: the caller-named `--out` report volume plus a private temp workdir (the .vo output face is temp-only; the repository tree gains zero bytes); the byte-identical double run is measured and on record. Two destructive-matrix rows (this tool's compile-leg write face and the cure_applier compile-leg write face) hang on this entry as `tests/test_destructive_matrix.py` additions of the same batch.

Integration note (the recursive three-gap batch, at cast): the b_gate_audit, learning_feedback, and pin_repair entries below are inserted in filename order at their alphabetical slots (b_gate_audit between ai_flavor_apply and baseline_diff; learning_feedback between jargon_apply and ledger_sync; pin_repair between norm_lint and pushci); the three tools are this batch's parallel deliverables and the entries are cast from the batch contract faces under the contract-first rule (the entry text rides the contract, not a live tool face, and does not wait for the tool lanes); each entry carries a Status line as this batch's added line (declared single-line addition). The section 1 rows carry the same contract-face declarations (Doc/Arg/Pos-Opt/Network face/Env markers/Basis from the contract-mandated faces); the Bytes and Lines cells stay `pending` until the tool lanes' own integration increments carry the on-disk measurements. The section header count line above is advanced to the live entry count per the live-count rule; the census-scope count (27 `.py` files at census time), the aggregates at the end of this section, and the section 5 fidelity line stay the records of their own cast times and are not rewritten.

Integration note (the A-batch closed loop, at cast): the selfevolve_round entry below is inserted in filename order (between select_audit and symbiosis_bus); the tool predates this increment on disk (the standing cron round, the cw.sh route selfevolve-round) but carried no index entry at the cast base, so the entry is cast here from the A-batch contract faces under the contract-first rule (the entry text rides the contract, not a live --help face: the tool reads its flags from sys.argv, carries no argparse, and its live flag face grows by the tool lane's own increment); the section 1 row carries the contract-face declarations (Doc Y; Arg N, no argparse import on the tree word face; Pos/Opt 0/2, the boolean flags --dry-run and --pin-repair; Network face from the word face, urllib.request plus the git push token; Env markers: env; Basis: usage), and the Bytes and Lines cells stay `pending` until the tool lane's own integration increment carries the on-disk measurements. The section header count line is advanced to the live entry count per the live-count rule (43 to 44); the census-scope count, the aggregates at the end of this section, and the section 5 fidelity line stay the records of their own cast times and are not rewritten.

Integration note (the four-[contracted] pending-slot backfill, at integration): the pending Bytes and Lines cells of the four [contracted] section 1 rows (b_gate_audit, learning_feedback, pin_repair, selfevolve_round) are filled from the four-tool measurement of the regen work stream (read-only AST probe under `python -I` plus `wc` cross-check plus `--help` light probes, rc=0 on all four, at HEAD `0765d671` on November 20, 2026; all four files clean against HEAD, so the values are committed values). The selfevolve_round row advances three cells to the measured face per that measurement's divergence table (Arg N to Y, Basis usage to arg, Pos/Opt 0/2 to 0/4) and its Invocation line advances to the measured `--help` face; the A-batch note above stays as written for its own time. The four entries' itemized import slots are filled with the measured lists. Three divergence readings stay deliberately unintegrated, riding the tool lane's own re-check: the contract SKIP face's `ROCQWASH_REPAIR_PLAN_LEDGER` token is absent from the current selfevolve_round word face (the section 1 env cell keeps its cast-time reading); the live learning_feedback `--help` face says seven selftest vectors against the four-vector wording of the entry line; and the measured `git push` subprocess token on selfevolve_round is recorded in the measurement and not carried into the section 1 network cell.

Integration note (the missing-entries supplement, at integration): the ten entries below are inserted in filename order (auto_merge between ai_flavor_apply and b_gate_audit; calibration_ledger between bus_feeder and chain_graph; flaky_guard between axiom_guard and i18n_pipeline; lean_sweep between jargon_apply and learning_feedback; repair_scope, repair_weekly, roster_resync, and row_render between render_events and select_audit; scheduler_lite between row_render and select_audit; verdict_diff between vacgen and wash_shape); the entries are transcribed verbatim from the missing-entries supplement of the regen work stream, cast from live `--help` word faces (rc=0 on all ten) plus module docstrings at HEAD `0765d671` on November 20, 2026 (not census products; the supplement's negative-finding boundary governs); each entry's Status line is this batch's added line (declared single-line addition), and the supplement's phrase "the INDEX integration increment rides the census lane's own re-run" reads as this integration, the same re-scan generation that lands the census trio in this directory. The ten section 1 rows carry the supplement's live measurements; the section header count line above is advanced to the live entry count per the live-count rule (44 to 54); the census-scope count, the aggregates at the end of this section, and the section 5 fidelity line stay the records of their own cast times and are not rewritten.

Integration note (the MCP roster-expansion work stream 1, the M1 ticket, at integration): the MCP roster grows 25 to 31 with six new faces (`termbase`, `verdict_diff`, `learning_feedback`, `b_gate_audit`, `evolution_dashboard`, `gap_cluster` in `tools/mcp_server.py`, `tests/t_mcp_face.py` EXPECTED_TOOLS, and `docs/mcp.md` section 3), and every one of the six hangs its spec contract on this file's section 2 entry lines. Five of the six entries already stood in this section at the ticket's baseline `c48a548a` (termbase, verdict_diff, learning_feedback, b_gate_audit, evolution_dashboard); the one entry this increment adds is the gap_cluster entry below, inserted in filename order (between flaky_guard and i18n_pipeline), transcribed from the live `python -I tools/gap_cluster.py --help` word face (rc=0, measured November 21, 2026) and the module docstring at HEAD `c48a548a` (not a census product; the same supplement-era negative-finding boundary governs), and its Status line is this batch's added line (declared single-line addition). The gap_cluster section 1 row carries this session's live measurements (Bytes/Lines via `wc`, Doc/Arg/Pos-Opt from the argparse word face, the network and environment cells from the word-face scan: zero transport-class import faces, zero `ROCWASH_*` literals). The section header count line above is advanced to the live entry count per the live-count rule (54 to 55); the census-scope count, the aggregates at the end of this section, the section 5 fidelity line, and the cross-table rows above stay the records of their own cast times and are not rewritten.

Integration note (the MCP roster-expansion work stream 2, the M2 ticket, at integration): the MCP roster grows 31 to 42 with eleven read/plan/partial faces (`repair_weekly`, `roster_resync`, `scheduler_lite` plan; `axiom_guard` read; `symbiosis_bus_export`, `uplink_verify`, `i18n_translate_handoff`, `i18n_verify`, `red_dispatch_report`, `ai_flavor_apply_plan`, `row_render_check` partial, in `tools/mcp_server.py`, `tests/t_mcp_face.py` EXPECTED_TOOLS, and `docs/mcp.md` section 3, per the roster survey table 2 rows 7-17), and every one of the eleven hangs its spec contract on this file's section 2 entry lines. All eleven entries already stood in this section at the ticket's baseline `a07403e3` (the missing-entries supplement's ten plus the axiom_guard and uplink integration notes), so no entry line or section 1 row lands with this increment and the section header count line above stays at the live entry count; the census-scope count, the aggregates at the end of this section, the section 5 fidelity line, and the cross-table rows above stay the records of their own cast times and are not rewritten. The face boundaries transcribed into the MCP schemas are the survey's: the apply, import, intake, ingest, and auto-tier faces (the ledger-append and rewrite legs) stay CLI-side, the three http provider legs stay unregistered, and the schema enums declare the withheld choices (the registered `i18n_pipeline_dryrun` stage form).

Integration note (the P0 audit increment, at integration): the tree_audit entry below is this increment's added entry, inserted in filename order (between toolchain_dyld_doctor and unclog), transcribed from the live `python -I tools/tree_audit.py --help` word face (rc=0, measured November 21, 2026) and the module docstring, at the P0 audit-increment working tree of the intake contract `contract-audit-p0.md` (the tool is new on disk with this increment; the commit and push are the closing block's). The cw.sh route (`tree-audit`, the case table plus the three listing places) lands with the same increment and the doc_lint tool-table reconciliation names it as the route this entry hangs on. The section 1 row carries this session's live measurements (Bytes/Lines via `wc`, Doc/Arg/Pos-Opt from the argparse word face, the network and environment cells from the word-face scan: zero transport-class import faces, zero `ROCWASH_*` literals). The section header count line above is advanced to the live entry count per the live-count rule (55 to 56); the census-scope count, the aggregates at the end of this section, the section 5 fidelity line, and the cross-table rows above stay the records of their own cast times and are not rewritten.

Integration note (the toolchain-pin increment on the `axiom_sweep` MCP face, at integration, November 22, 2026): `tools/lean_axiom_sweep.py` carries no section 2 entry of this file yet (its INDEX entry awaits its own lane, the standing delta-note record), so this note is the declared single-line addition recording the increment here: the CLI grew the target `lean-toolchain` pin gate (nearest pin file walking up from the root, checked against the `elan toolchain list` installed list; an installed pin is honored with `LEAN_TOOLCHAIN` injection over the cwd pin lookup and the report's toolchain block carries pin/target_pin/match; a missing or unverifiable pin is the honest rc 112 skip upgraded with a doctor block naming the exact `elan toolchain install <pin>` fix, zero rows judged; no pin keeps the PATH-default behavior) plus the standalone `--toolchain-doctor` diagnostic face (schema `rocqwash-toolchain-doctor/1`, every field `{value, basis}`, exit 0 always), the MCP `axiom_sweep` spec grows the matching `toolchain_doctor` boolean flag (`tools/mcp_server.py` arg_map and schema, `tests/t_mcp_face.py` EXPECTED_AXIOM_SWEEP_ARGS, `docs/mcp.md` section 3 row), the MCP roster count stays 50, and this file's section 1 row for the tool is still owed by the entry lane that lands it.

Integration note (the anchor-guard registration increment, at integration: cast November 24, 2026, re-aligned November 25, 2026 onto upstream `main` = `ba47e98`): the anchor_guard entry below is inserted between axiom_guard and flaky_guard, transcribed from the live `python -I tools/anchor_guard.py --help` word face (rc=0, measured November 24, 2026 and re-measured November 25, 2026 on the committed file, the `d71d5388c9` tool blob `9b301150`, 59,067 bytes, 1,333 lines; the section 1 row's byte figure is the November 24, 2026 cast reading, 77 bytes short of the committed file) and the module docstring of that same file (the tool file `tools/anchor_guard.py`, its companion mutation library `tools/mutants-v1.json`, schema `rocqwash.mutants/1`, and the shape test `tests/t_anchor_guard_shape.py` landed upstream in `d71d5388c9`, the mutation library expanded upstream by `31c885ae4440`; this increment adds their registration, the `cw.sh` route, the section 1 row and this entry; not a census product; the Status line is this batch's added line (declared single-line addition); against that tip the tree file count does not move with this increment, 75 `.py` files under `tools/` measured, and the index count advances by this one entry, 56 to 57, so the true delta on this tree is eighteen `.py` files without an index entry, the sixteen names the delta note above records plus `pipeline_lite.py` and `count_guard.py` (that note's text is the tip's and is not rewritten here); the two names it records as also lacking a `cw.sh` case route are unchanged by this ticket, which routes `anchor_guard.py`). The `cw.sh anchor-guard` route (header table / usage / hint_for / case, all four places) lands with this increment; under the registered-tool precedent the `DEFAULT_HELP_CAP` bump face has no step to take since `a07403e` automated the criterion (the manual constant was retired; the check-3 cap is derived at run time as the measured registry size plus the `HELP_CAP_MARGIN` margin constant, measured November 25, 2026 on the re-aligned tree at registry 77 and derived cap 82, the registry union itself unchanged because the tool file is already on the tree, so the registration carries no manual increment). `tests/t_anchor_guard_shape.py` (landed upstream in `d71d5388c9`; run directly at the tip; rostered in `tests/run_tests.sh` as `t_anchor_guard_shape` at the count-face cures increment of November 26, 2026, branch `supply/count-face-cures-20261125`, which owned the coupled README count-line rewrite the deliberate-not-rostered note deferred to) is a shape test of the tool module and does not read this entry, and the README-cw.md title count advances to 76 routes over 77 tools under the same increment (the doc-count face one-way re-derived: 76 = the `cw.sh` case routes, 77 = the registry union). Toolchain-tier facts carried from the November 24, 2026 cast record, not re-measured at this alignment: `python -I tools/anchor_guard.py --selftest` runs the pure-Python vector tier and honestly skips the toolchain tier (rc 111, rocq and coqchk unconfigured at that cast); `python -I tools/ai_flavor.py --file tools/anchor_guard.py` reads VERDICT CLEAN rc 0 and `python -I tools/norm_lint.py --file tools/anchor_guard.py` reads error=0 warn=0 rc 0, both measured after that cast's own tool-header reshape (the docstring compressed to the 30-line header budget with the extended contract moved to the comment block per the ai_flavor.py form, and the docstring exit-code field aligned to the annotation-standard `Exit-codes.` literal).
Integration note (the skills/experience/memory builtin read-face registration increment, November 28, 2026): the MCP roster grows 58 to 64 with six new in-server builtin faces (`skills_list`, `skills_get`, `exp_list`, `exp_get`, `memory_list`, `memory_get` in `tools/mcp_server.py`, `tests/t_mcp_face.py` EXPECTED_TOOLS, and `docs/mcp.md` section 3, registration order as listed). The six declare the third spec kind `builtin` next to the standing cli/file kinds: in-server read faces with no backing CLI and no subprocess (the `capability_index`/`symbiosis_status` file-face precedent generalized to parameterized reads), so they owe no section 2 tool entry of this file and no section 1 row; their data surfaces are the in-repo canon `skills/_index.json` plus the `skills/` directory (SKILL.md files), the experience canon `experience/_index.json` plus its card files, and the memory root (env `ROCQWASH_MEMORY_ROOT`, else the in-repo fixture root `tests/fixtures/memory` with three synthetic cards minted for the suite, one carrying fake credential shapes as the typed-refusal negative vector). Zero network, zero writes, ungated; every payload passes the serve-time credential scan (frozen tokens `ghp_` / `github_pat_` / `PRIVATE KEY` / `password=` / `api_key=`, a hit the typed CREDENTIAL-SCAN-REFUSAL error result with the payload never returned), and the memory list/get pair carries the privacy boundary (frontmatter summaries on the list face, bodies only on the scanned get face). The cross-table MCP roster row above carries this generation (64 = 57 cli + 1 file + 6 builtin); the census-scope count, the INDEX entries count, the tree `.py` count, and the section 5 fidelity line stay the records of their own cast times and are not rewritten.

Integration note (the M-U async-task registration increment, November 29, 2026): the MCP roster grows 64 to 68 with four new in-server faces of spec kind `task` (`tasks_create`, `tasks_status`, `tasks_cancel`, `tasks_result` in `tools/mcp_server.py`, `tests/t_mcp_face.py` EXPECTED_TOOLS, and `docs/mcp.md` sections 1/3, registration order as listed). The four declare the fourth spec kind `task` next to the standing cli/file/builtin kinds: in-server async faces with no backing CLI at call time (the builtin-kind precedent generalized to the process-spawning admission family), so they owe no section 2 tool entry of this file and no section 1 row; `tasks_create` returns one `tsk_` serial immediately over the frozen five-lane table (ratchet_measure = `tools/capability_ratchet.py --measure`, meta_selftests = `tests/test_tool_selftests.py`, run_tests = `tests/run_tests.sh`, vacgen_batch = `tools/vacgen.py` with the caller --in/--out family, generic = one registered tools/ CLI face of this server), a daemon worker thread later spawns the lane child (cwd = the repository root, `PYTHONUTF8=1` forced, captured pipes drained while it runs), and the poll/cancel/result faces answer the statuses queued/running/done/failed/cancelled/not-run, the whole-tree kill (Windows `taskkill /T /F`, POSIX killpg on the child's own process group), and the terminal verdict (rc, verdict, artifactPath, md5, the <=2KB stdout tail). Disciplines: the unfinished queue is bounded (cap 4, the typed TASK-QUEUE-FULL overflow refusal, never a silent drop), the same unfinished lane is debounced (typed TASK-LANE-BUSY), the registry is one threading.Lock (a Condition wakes the worker), the default deadline is 1800 s (env `ROCQWASH_MCP_TASKS_TIMEOUT`) killing the tree into failed with the reason naming timeout, the artifact log lands under the system temp directory with its md5 taken at finalize (zero repository bytes), and the verdict law is PASS only for a done task with rc 0 — every failed finish is FAIL, the never-started / cancelled states are NOT-RUN, never mixed (M-U6). Zero network at the face; the generic lane resolves only registered tools/ CLI faces with only the flags those faces' arg_maps already expose (the server's one dash-exempt schema array, the handler owning the whitelist), so no withheld write face can be formed from the task wire, and a net-gated generic target is refused TASK-NET-GATED without the opt-in (default deny preserved). The cross-table MCP roster row above carries this generation (68 = 57 cli + 1 file + 6 builtin + 4 task); the census-scope count, the INDEX entries count, the tree `.py` count, and the section 5 fidelity line stay the records of their own cast times and are not rewritten.

### tools/_abl1_4b_compile.py
- Purpose: Internal helper: incremental OCaml compilation of an extracted module directory in dependency fixpoint order (interface files first), optionally linking and running a driver; exits loudly if `ocamlc`/`ocamldep` are absent from PATH (`_abl1_4b_compile.py:12-20`).
- Invocation: `python3 _abl1_4b_compile.py <extract_dir> [driver.ml]` (restored from the usage string; this file has no argparse)
- Example: `python3 _abl1_4b_compile.py <extract_dir>`
- Imports: os, re, shutil, subprocess, sys (all standard library)
- Network face: zero (three channels, zero hits)
- SKIP face: needs the OCaml toolchain (ocaml/ocamldep word face, 15 hits); the caller supplies its own opam environment

### tools/_gen_fin_mac.py
- Purpose: Internal helper: renders a probe template into a target-environment form (source module, module name, world name, output directory, and requires list all parameterized).
- Invocation: `python tools/_gen_fin_mac.py [--source] [--module] [--world] [--world-name] [--outdir] [--requires]`
- Example: `python tools/_gen_fin_mac.py --source <value>`
- Imports: argparse, io, json, os, sys + in-repo `names/mac_stmt_names.py` (cross-directory reference via sys.path injection)
- Network face: zero
- SKIP face: ocaml/opam word face (7), coq family word face (12), cpu_guard word face (3), actions-runner word face (1); the generated targets face a specific compile environment

### tools/_http_backoff.py
- Purpose: Internal shared helper: pure-function HTTP rate-limit backoff with a frozen-vector selftest, no transport and no IO; imported by ci_triage, cw_sentinel, and pushci (word face).
- Invocation: `python3 tools/_http_backoff.py --selftest` (restored from the usage string; this file has no argparse)
- Example: `python3 tools/_http_backoff.py --selftest`
- Imports: sys (single item)
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/ai_flavor.py
- Status: [live](engine-body ticket lane 1 deliverable, integrated at the merge, the E1 detection body)
- Purpose: Wording detection body: a 36-face battery (10 zh, 15 en stems, 8 sentence, 3 paragraph-initial) plus a separate em-dash battery (U+2014 count, target 0); the word map is read-only from `seeds/ai_flavor/word-map.json` (regex literals transcribed verbatim); hits are data, not errors; pure exports `detect_text(text, word_map)` and `load_word_map(path)`.
- Invocation: `python -I tools/ai_flavor.py --file <p> [--json <out>]` / `--tree <dir>` (*.py *.sh *.md *.json *.ts) / `--selftest`
- Example: `python -I tools/ai_flavor.py --file docs/report.md --json out/ai-flavor-report.json`
- Imports: argparse, json, os, re, sys (all standard library)
- Network face: zero
- SKIP face: report-first, zero writes; exit 1 = hits present (data); the em-dash target covers the whole scope including this file itself; the `--selftest` self-exemption covers only the wording battery (data-exemption rule), not the em-dash battery

### tools/ai_flavor_apply.py
- Status: [live](engine-body ticket lane 3 deliverable, integrated at the merge, the E1 apply face)
- Purpose: Advisory apply face: all writes are advisory and gated behind the write gate (`--apply-handoff` / `--provider http`); rewrites always go through the rewrite provider (the handoff form is zero-network by default: `--emit-handoff` emits the segment package, and after backfill `--apply-handoff` validates and writes; the http leg is default-deny); the 10 zh ban faces are never machine-written, stem faces take the register-neutral plain form, and sentence faces are deleted or restated; the budget cap is one round per target file per class (`--state`, default `<file>.aiflavor-state.json` beside the target file); after rewriting, the detection re-run must reach residue zero to gate GREEN.
- Invocation: `python -I tools/ai_flavor_apply.py --file <p> [--json <out>] [--emit-handoff <out.jsonl> | --apply-handoff <in.jsonl> --state <p>] [--provider handoff|http]`
- Example: `python -I tools/ai_flavor_apply.py --file docs/report.md --emit-handoff out/handoff.jsonl --state out/state.json`
- Imports: argparse, importlib.util, io, json, os, re, sys, tempfile, time, urllib.request + in-repo `tools/ai_flavor.py` (same directory)
- Network face: handoff face zero; http leg non-zero (default-deny: `ROCQWASH_MCP_ALLOW_NET=1` plus `ROCQWASH_LLM_ENDPOINT` / `ROCQWASH_LLM_MODEL` / `ROCQWASH_LLM_KEY`: missing any of the three refuses loudly and names the missing item; each call writes a NETRED ledger line including failures; credential values never hit disk or logs)
- SKIP face: the 10 zh faces are disposition=human, never machine-written; handoff ingest refuses fail-loud (`rejected[]` reported as-is); without model configuration the handoff form is fully functional (the model site plays the executing-agent role)
- MCP elicitation strategy (M-U8..U10): the `ai_flavor_apply_plan` face in `tools/mcp_server.py` carries `{identifierParam: "file", message: "...Confirm the target file of this run before release."}`; a `tools/call` without both control fields `confirm_token`/`confirm_identifier` is answered by the structured `elicitationRequired` challenge and released only on the verbatim identifier plus a live nonce (300 s, single use, bound to the exact call); every outcome appends one pure-fact event to the audit ledger (default `docs/elicitations.jsonl`, env `ROCQWASH_ELICITATION_LOG`; docs/mcp.md section 5b)

### tools/auto_merge.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/auto_merge.py --help` word face (rc=0) and the module docstring, `auto_merge.py:3-30`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: X5 auto-merge gate judge and safety rail: judges one pull request against the six-verdict mergeability enum (merge-ok / hold-red / hold-conflict / already-landed / superseded-landed-elsewhere / escalate-unknown) from caller-gathered facts (schema `rocqwash-automerge-facts/1`; the CI verdict, mergeability, and containment signals are caller-gathered via `git rev-list base...head` plus a tree-level containment check), then runs the safety rail: only merge-ok with a `supply/*` head branch is auto-execution eligible, under a daily budget cap (default 3) against the append-only merge ledger (default `docs/auto-merge-ledger.jsonl`); post-merge red prescribes revert (content) / rerun window (transient) / escalation (unknown); dry run by default.
- Invocation: `python3 tools/auto_merge.py --facts F.json [--head-branch BR] [--allow-prefix P] [--daily-cap N] [--ledger P] [--merge-sha SHA] [--post-merge FAM] [--apply] [--json OUT] | --selftest` (`--post-merge` takes one of the four post-merge families green / transient / content / unrecognized and runs the revert arc against the ledger instead of the judge)
- Example: `python3 tools/auto_merge.py --facts <value> --json <value>`
- Imports: argparse, json, os, shutil, sys, tempfile, time (all standard library; the doc face states zero third-party imports and no subprocess)
- Network face: zero (no transport-class imports, no subprocess; the CI verdict, mergeability, and containment inputs ride the caller-gathered facts file, so the network face belongs to the caller, not this judge)
- SKIP face: exit 0 completed (verdicts are data); 1 refused (rail refusal or duplicate); 2 usage; 9 missing or malformed input; `--selftest` 0 all vectors pass / 2 assertion failure (frozen vectors: calibration samples S-1..S-5, the unrecognized-family escalation, ordering pins, whitelist both ways, budget cap, dry-run zero-write, duplicate refusals, the revert arc four families, byte-identical reruns, CLI codes); the only write faces are the `--apply` ledger append and the `--json` report; schemas `rocqwash-automerge-facts/1` (facts) and `rocqwash-automerge/1` (report, ledger)

### tools/b_gate_audit.py
- Status: [contracted](B-gate audit deliverable, cast from the batch contract face under the contract-first parallel rule; the [live] marker rides the tool lane's own integration increment)
- Purpose: B-level generalization threshold audit: per class, counts the instances (admissions occurrences in the round ledger, deduplicated within one round) and the distinct admitting rounds, and issues a readiness verdict against the threshold of 3 instances with at least 1 admitted round each; a class is ready when instances >= 3 and rounds >= 1; writes `docs/b-gate-audit.json` (schema `rocqwash.b-gate-audit/1`) carrying the threshold, the per-class readings (`class`/`instances`/`rounds`/`ready`/`gap`), the ready-class list, `verdict`, and `remaining_to_b`; an empty record reads verdict `not-ready` with remaining 3, reported as data and never padded.
- Invocation: `python -I tools/b_gate_audit.py [--selftest]` (the default run reads the round ledger, the round state, and the taxonomy word table, and writes the audit file plus a stdout summary)
- Example: `python -I tools/b_gate_audit.py --selftest`
- Imports: standard library only per the contract face (argparse CLI, JSON reading, tempfile fixtures); the itemized import list, measured at HEAD `0765d671` (the four-tool backfill): argparse, contextlib, io, json, os, sys, tempfile at module level, no function-local imports, zero in-repo imports
- Network face: zero (no network by design per the contract face)
- SKIP face: exit 0 = readings are data (a `not-ready` verdict on empty or below-threshold classes is a data state, never padded); a bad ledger row or a missing record lands in an `error` field and the stdout summary fails loud, continuing rather than silently skipping; the only write face is `docs/b-gate-audit.json`; `--selftest` runs four offline vectors on tempfile fixtures (a threshold-passing class, a single-instance class, an empty record, bad-row tolerance), zero network, zero touches of the real records

### tools/baseline_diff.py
- Purpose: Compares two baseline files and reports additions and removals (JSON and markdown output).
- Invocation: `python tools/baseline_diff.py <old> <new> [--json] [--md]`
- Example: `python tools/baseline_diff.py <old> <new> --json <value>`
- Imports: argparse, io, json, os, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/bus_feeder.py
- Status: [live](gap-ledger feeder ticket deliverable, integrated, added by this batch)
- Purpose: Gap-ledger feeder for symbiosis swap packages: `feed` reads one offline swap package (schema `rocqwash-symbio/1`, the export face of `tools/symbiosis_bus.py`), selects gap-class entries by the three-rule recognition set (the producer's real pitfall category token U+5751 under the top-level `category` key or the source dict's `category` / zh key spellings; the literal `TODO-SEAT` token in points or evidence; the literal `status=todo_seat` token in evidence), and lands exactly one gap row per selected entry in the gap feed ledger (default `docs/gap-feed-ledger.jsonl`, `--ledger` overrides): the row keeps the entry verbatim (schema `rocqwash-exp/1`, the fingerprint domain untouched) plus three schema increments outside the fingerprint domain (`correlationId` = `feed:<sourceRepo>@<anchor>`, `shapeKey` from the `tools/gap_cluster.py` family-shape key chain, `recognition` = the rule name); repeated ids and fingerprints skip loudly with zero writes (idempotent, byte-identical replay); `status` reports row counts, routes, the shape-to-rows mapping, and per-package present/new readings. Ids and time points ride entry content, never a clock; the gap feed ledger is the only write face; zero network by design.
- Invocation: `python tools/bus_feeder.py [--selftest] {feed,status} --swap SWAP.jsonl [--ledger P] [--dry-run]` (`--swap` exactly one on the feed face, repeatable on the status face)
- Example: `python tools/bus_feeder.py feed --swap docs/symbiosis-swap-round1.jsonl --ledger docs/gap-feed-ledger.jsonl --dry-run`
- Imports: argparse, json, os, sys + in-repo `tools/symbiosis_bus.py` (same directory; swap-package reading, envelope validation, shared exit-code exceptions, canonical line form) + in-repo `tools/gap_cluster.py` (family-shape key chain and shape abstraction)
- Network face: zero (three channels, zero hits; no network by design)
- SKIP face: exit 0 = readings are data (skip rows / zero hits / zero gap rows all reported as-is); 1 = selftest vector group failing; 2 = usage or IO; 9 = missing or damaged input (swap package / ledger row bad JSON, envelope drift, fingerprint distortion) with zero writes; the recognition-set divergence (gap_cluster category token code point U+5748 vs the producer's U+5751) is on record in that tool's extended contract comment and the `docs/symbiosis_sop.md` section-6 boundary line; real-sample dry-run reading `would-feed=1 nonGap=26 total=27`

### tools/capability_ratchet.py
- Status: [live](capability-ratchet ticket A increment, cast November 25, 2026: transcribed from the live `python -I tools/capability_ratchet.py --help` word face (rc=0) and the module docstring at branch `supply/rsi-capability-ratchet-20261125`, base `ba47e98`; not a census product)
- Purpose: The nine-metric capability ratchet (schema `rocqwash-capability-ratchet/1`): capability becomes an append-only reading series that only rolls forward.  Nine frozen metrics - four capability-carrier faces (triage_classes, regression_vectors, taxonomy_rows, cure_patterns) and five mechanism faces (mcp_roster, selftest_vectors, repair_action_rate, b_gate_ready_classes, calibration_agreement_rate) - are re-derived at every run from their source accounts, never hand-filled, and a derivation writes nothing inside the repository (two owning tools are spawned for their stdout faces, two are rendered in-process without their tracked writes); every reading carries {metric, family (strength or gap-fill), value, basis, window {from_sha, to_sha}, source}; calibration_agreement_rate is null while the calibration ledger has zero entries (unmeasured is null, never 0).  --gate --baseline is the regression wall (strictly-below rc 1, flat-or-above rc 0; the baseline file may be a plain snapshot or the ledger itself, its head line anchoring); --compare validates the whole append-only hash chain (seq, prev_digest, digest) and requires fresh equality with the ledger head, so a hand-edited value or a deleted historical line is rejected, and `--measure --compare` (the external recompute card form) prints the readings and lets the compare verdict decide the exit code; every snapshot carries tree_state {dirty, changed_paths, scope} because readings come from the working tree while the window anchor is HEAD (a non-clean tree is disclosed on stderr); the ledger --append face refuses a non-clean tree unless --allow-dirty-anchor is given and stays CLI-side (the ledger-append-face layer law).
- Invocation: `python -I -B tools/capability_ratchet.py [--repo DIR] [--measure [--json [PATH]]] [--gate --baseline FILE] [--compare LEDGER] [--append LEDGER [--allow-dirty-anchor]] [--from-sha SHA] [--selftest]`
- Example: `python -I -B tools/capability_ratchet.py --measure --compare docs/capability-ratchet.jsonl`
- Imports: argparse, contextlib, datetime, hashlib, importlib, io, json, os, re, subprocess, sys, tempfile (all standard library; two source tools spawn read-only as `[sys.executable, ...]` children, two are imported in-process)
- Network face: zero (git rev-parse HEAD and git status --porcelain -uall, for the window anchor and the tree state, are local; every derivation reads repository files in place, spawns two owning tools' local stdout faces, or renders two owning tools' summaries in-process; a non-repo tree fails loud rc 2, never a synthetic sha)
- SKIP face: exit 0 green (measure / gate at-or-above / compare equal / append landed / selftest pass); 1 red (gate regression, compare mismatch); 2 usage, shape, IO, or environment fault (incoherent flag shape, missing or damaged baseline or ledger, missing source, unresolvable anchor, reading without basis) - fail loud on every fault path, no advisory downgrade; --selftest runs the frozen twenty-three-vector offline group (canned sources, private temporary ledgers, zero network, zero repository writes) and its last stdout line is exactly `selftest: <n> vector(s), <k> FAIL`

### tools/calibration_ledger.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/calibration_ledger.py --help` word face (rc=0) and the module docstring, `calibration_ledger.py:3-32`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: W4 calibration ledger for the experience ledger: pairs each per-row predicted confidence in a vacgen v2 report with the measured compile-leg rc face and appends one calibration entry per paired row into `docs/exp-ledger.jsonl` (schema `rocqwash-exp/1`, carrying `correlationId` = the report id) through the experience-bus port's idempotent seen set, so a rerun writes zero new rows; rows whose gap reaches the signal threshold (default 0.75) form the row-rot signal face, and signals are data, not errors; the confidence scale maps HIGH to 1.0 and MID to 0.5, the measured side is 1.0 pass / 0.0 fail, and the fingerprint helper stays byte-identical to `tools/exp_port.py` (the seen-set key contract).
- Invocation: `python -I tools/calibration_ledger.py --report R.json --rc-file RC.json [--leg-map LM.json] [--default-leg NAME] [--ledger P] [--batch B] [--ts TS] [--signal-threshold F] [--signals-out P] [--strict] [--dry-run] [--selftest]` (ledger resolution: `--ledger` wins, then `ROCWASH_EXPERIENCE_DIR`, then `<repo>/docs/exp-ledger.jsonl`)
- Example: `python -I tools/calibration_ledger.py --report <value> --rc-file <value> --dry-run`
- Imports: argparse, datetime, hashlib, io, json, os, shutil, sys, tempfile (all standard library; the `exp_port.py` relationship is a byte-identical-helper contract, not an import)
- Network face: zero
- SKIP face: exit 0 appended / duplicate-skip / answered (signals are data); 1 selftest red; 2 usage error; 4 `--strict` with a signal row present; 9 bad input; every rc face declares its "expected" side (green|red) so red legs are judged by declared semantics, never inferred; writes go through append-only opens (existing lines are never rewritten) plus the `--signals-out` JSON (schema `rocqwash-calibration/1`); `--dry-run` validates and reports, writes nothing

### tools/census_rescan.py

- Path: `tools/census_rescan.py`
- One-line purpose: AST word-face census re-scan generator - the in-repo reproduction face of the census lane (the standing docs/census-tools.json was produced by a lane-side one-off absent from the repository; this tool re-produces records under its own documented v1 rules and --merge appends the missing tools to the standing census with the old rows preserved verbatim and the meta carrying an explicit generation split - mixed-generation lineage is data, never passed off as one method)
- Invocation: `python -I tools/census_rescan.py --repo DIR [--tools DIR] [--only NAME[,NAME]] [--stand FILE] [--merge] [--out FILE] | --selftest`
- Example: `python -I tools/census_rescan.py --repo . --merge --out docs/census-tools.json.new`
- Imports: argparse, ast, datetime, hashlib, io, json, os, re, subprocess, sys (module level; `shutil`, `tempfile` sit at function level inside the selftest harness)
- Network face: zero (the subprocess import is selftest-harness-only over canned fixtures; the scan face spawns nothing)
- SKIP face: none (zero toolchain, zero network; the write face is the caller-named `--out` and the `--selftest` temp fixtures, removed on exit)

### tools/chain_graph.py
- Purpose: Merges multiple probe ledgers into a chain-root graph and a ranked list.
- Invocation: `python tools/chain_graph.py <ledgers> [--json] [--md] [--top]`
- Example: `python tools/chain_graph.py <ledgers> --json <value>`
- Imports: argparse, io, json, os, re, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/ci_triage.py
- Purpose: Fetches and triages logs of failing CI runs; `--offline` switches to local log input.
- Invocation: `python tools/ci_triage.py [--offline] [--repo] [--run] [--logs] [--no-dump-filter] [--netrc] [--baseline-seconds] [--baseline-step] [--timeout] [--retry-max] [--json]`
- Example: `python tools/ci_triage.py --offline <value> --logs`
- Imports: argparse, datetime, io, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request + in-repo `tools/_http_backoff.py`
- Network face: non-zero (urllib.request; plus a subprocess-bridge token hit)
- SKIP face: coq family word face (109, including log-parsing vocabulary), Windows guard word face (4), self-hosted runner word face (2); runs need a network window except with `--offline`

### tools/contrib_intake.py
- Purpose: Contribution intake inspector: a read-only four-gate check that issues a verdict (contribution repo, base repo, refs, paths, and jargon map all parameterized).
- Invocation: `python tools/contrib_intake.py [--contrib-repo] [--contrib-ref] [--base-repo] [--base-ref] [--paths] [--order-path] [--project-path] [--lane-prefix] [--jargon-map] [--rocq-cmd] [--json]`
- Example: `python tools/contrib_intake.py --contrib-repo <value>`
- Imports: argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile + in-repo `tools/registry_union.py`
- Network face: non-zero (git subprocess token face: `clone`; no transport-class imports)
- SKIP face: coq family word face (23); runs involve git clone (network)

### tools/coqtop_batch.py

- Path: `tools/coqtop_batch.py`
- One-line purpose: batch statement feed through coqtop with per-statement error classification - one stdin-fed session chunks on the toplevel prompt markers (`Rocq < ` / legacy `Coq < `, nested proof prompts never split a chunk) and every error lands at once with statement attribution (the interactive-batch face beside probe_engine's single-error compile face)
- Invocation: `python -I tools/coqtop_batch.py --input FILE [--coqtop BIN] [--timeout SEC] [--json OUT] | --selftest`
- Example: `python -I tools/coqtop_batch.py --input session.v --coqtop /path/coqtop.exe --json report.json`
- Imports: argparse, io, json, os, re, subprocess, sys
- Thermal contract: no embedded guard; guarded real runs with the on-machine toolchain are wrapped by `tools/cpu_guard.sh` (the coqtop child stays in the guard's process tree; the selftest and the honest-skip face never launch a toolchain)
- Network face: zero
- SKIP face: `SKIP: coqtop not configured (flag or ROCWASH_COQTOP); the batch collector honestly skips and judges nothing (rc 111)` (verify/ rc 111 convention)

### tools/claim_watch.py

- Path: `tools/claim_watch.py`
- One-line purpose: native resident claim watch (ticket 13) - one watch round over a signal config (schema `rocqwash-claim-watch-config/1`): fetch every signal's source once, judge it, and append one honest ledger row per signal to an append-only actor-namespaced JSONL; registrations are data, never errors: keyword hits carry the verbatim quote (forwarding to adjudication), a stale heartbeat_at registers target silent death (its own outcome class), hash_pin and round-over-round digests are the drift baselines (fetch failures never enter the drift branch), and TLS/DNS/timeout register unverifiable per tools/net_probe.py, never fabricated
- Invocation: `python -I tools/claim_watch.py --config JSON [--round-label LABEL] [--ledger JSONL] [--actor NAME] | --selftest` (alias `--offline-selftest`: the frozen canned vector group V1-V10, zero network)
- Example: `python -I tools/claim_watch.py --config docs/claim-watch-config.json --round-label wave1 --actor desk`
- Imports: argparse, base64, datetime, hashlib, io, json, os, re, shutil, sys, tempfile, time, urllib.error, urllib.parse, urllib.request + in-repo `tools/_http_backoff.py` (retry face + exponential backoff) and `net_probe` (classify_unverifiable), resolved through an explicit sys.path injection because -I does not add the script directory
- Network face: non-zero by subject (the live face is the network face; the offline selftest face is zero-network)
- SKIP face: exit 0 = round completed with every signal registered (a registration is data) or selftest green; 1 = ledger invariant failure (append or read-back); 2 = usage or schema error; 9 = missing input (config file absent, ledger directory not writable)

### tools/count_guard.py
- Status: [live](missing-entries supplement cast, November 27, 2026: transcribed from the live `python3 -I tools/count_guard.py --help` word face (rc=0) and the module docstring, `count_guard.py:3-33`, at base `origin/main` = `284dff5` on this increment's branch; not a census product; the section 1 row above is the census transcription of the generation-3 refresh, branch `supply/rec-census-gen3-20261127`, PR #93)
- Purpose: the six-face roster count reconciler (check-only): one read-only check that re-derives every standing tool-count face from its sources and fails loudly on cross-face inequality - R1 tools count / R2 tree face / R3 MCP roster pair and docs/mcp.md capability-table tokens / R4 `cw.sh` route face / R5 routed-target face / R6 census declared-lag (rc-neutral, anchor-pinned, never a token-swap target: the cure is the census_rescan `--merge` reproduction face); both faces of any inequality are named with file:line and both values, repair by token-swap; the standing machine gate for external evaluation #2 finding P0-1, CI-wired as a `ci.yml` selftest job step whose rc 2 fails the step red
- Invocation: `python3 -I tools/count_guard.py [--repo DIR] [--json OUT] | --selftest`
- Example: `python3 -I tools/count_guard.py --repo .`
- Imports: argparse, ast, importlib.util, io, json, os, re, shutil, sys, tempfile, time (all standard library) + robust candidate-search loads of `doc_lint.parse_cw_sh` and `repair_scope.doc_count_derive` (`ROCWASH_TOOLS_DIR` relocates the search when the script runs as a detached temp copy)
- Network face: zero (docstring contract: zero network, zero subprocesses)
- SKIP face: exit 0 all six green (an unequal R6 census is the declared-lag verdict, rc-neutral); 1 drift; 2 missing-face (outranks drift when both fire; a blind guard alarms, never skips); `--selftest`: V1-V6 frozen vectors (clean fixture, drift injection, missing-face, declared-lag, roster break, wall-clock budget), red = 1; the only write face is the caller-named `--json` report (schema `rocqwash-count-guard/1`, sort_keys determinism)

### tools/cw_doctor.py
- Purpose: Aggregate health checker rolling up several domains (registry, source, world, worker, dyld, endpoints, guard domains all present in the flag face).
- Invocation: `python tools/cw_doctor.py [--json] [--workdir] [--registry] [--src] [--sample] [--world] [--worker] [--donor] [--endpoints] [--guard] [--guard-reg] [--guard-maxwait] [--timeout] [--rocq-cmd] [--injector]`
- Example: `python tools/cw_doctor.py --json <value>`
- Imports: argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile
- Network face: zero (the `--endpoints` flag is a parameter face; domain probes may be delegated externally)
- SKIP face: the `ROCWASH_ROCQWORKER` environment variable, coq family word face (5), dyld tooling face (31), cpu_guard word face (5)

### tools/cw_sentinel.py
- Purpose: Resident real-time watcher over a repo, ledgers, and the build log, emitting a JSONL event stream, with on-red hooks and a loop mode.
- Invocation: `python tools/cw_sentinel.py [--once] [--loop] [--interval] [--max-rounds] [--watch-repo] [--branch] [--watch-ledgers] [--watch-buildlog] [--state-file] [--emit] [--emit-max-bytes] [--rebuild-state] [--on-red] [--on-red-preset] [--on-red-arg] [--netrc] [--timeout] [--retry-max] [--net-retries] [--subproc-timeout] [--injector] [--sleep-scale] [--json]`
- Example: `python tools/cw_sentinel.py --interval <value> --once`
- Imports: argparse, datetime, http.client, io, json, os, re, shutil, socket, subprocess, sys, tempfile, time, urllib.error, urllib.request + in-repo `tools/_http_backoff.py`
- Network face: non-zero (http.client, socket, urllib.request; a subprocess-bridge token hit)
- SKIP face: coq family word face (1), cpu_guard word face (3); runs need a network window

### tools/doc_lint.py
- Purpose: Docs-versus-implementation consistency checker: routing tables, the face of cw.sh, and the `--help` face.
- Invocation: `python tools/doc_lint.py [--repo] [--json] [--help-cap]`
- Example: `python tools/doc_lint.py --repo <value>`
- Imports: argparse, io, json, os, re, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/evolution_dashboard.py
- Status: [live](self-evolution dashboard ticket deliverable, integrated, added by this batch)
- Positioning: the dashboard is the standing **a KPI aggregation read-out** face over the three ledgers; the rocqos rename candidate awaiting adjudication (rename is a candidate, not an applied change)
- Purpose: Self-evolution dashboard: aggregates the three standing accounts (the experience ledger `docs/exp-ledger.jsonl` schema `rocqwash-exp/1`, the round ledger `docs/round-ledger.jsonl` schema `rocqwash-round/1`, and the vacgen v2 report JSON file family) into one dashboard: the coverageLowerPct curve (one point per report run, ordered by content-borne time point, with a per-point TODO-SEAT delta and rise flag), the rounds conversion face (greenPct = the share of rounds with verify_rc 0; classConversionPct = admissions against classes_applied), and the thermometer reading (the latest curve point). An absent default-path account is a data state (present=false, reported as-is); an explicitly flagged absent path exits 9. The only writes are the caller-named `--json-out` / `--md-out` files; zero network by design.
- Invocation: `python -I tools/evolution_dashboard.py [--repo <root>] [--exp-ledger <p>] [--rounds <p>] [--reports <p>]... [--json-out <p>] [--md-out <p>] [--stdout markdown|json] [--selftest]`
- Example: `python -I tools/evolution_dashboard.py --json-out docs/dashboard.json --md-out docs/dashboard.md`
- Imports: argparse, json, os, shutil, sys, tempfile (all standard library)
- Network face: zero (no socket face; no network by design)
- SKIP face: exit 0 = readings are data (absent accounts / zero entries / zero rounds / zero report runs all marked as-is); 1 = selftest failing; 2 = usage error (including a bad `--stdout` value); 9 = explicitly flagged absent path / ledger row or report not JSON / no vacgen face / output write failure (zero writes); time points always ride input content, never a clock; the `--reports` directory expands to a sorted *.json sequence

### tools/evolve.py
- Purpose: Self-evolution engine v1: drafts evolution proposals from watcher events and ledger faces (sentinel, suite, and registry flag families present).
- Invocation: `python tools/evolve.py [--draft-out] [--json] [--repo-root] [--top] [--baseline] [--jargon-map] [--watch-repo] [--sentinel-state] [--sentinel-state-seed] [--sentinel-branch] [--sentinel-events] [--sentinel-injector] [--suite-ledger] [--suite-now] [--registry-git] [--registry-ref] [--git-path-order] [--git-path-project] [--registry-baseline]`
- Example: `python tools/evolve.py --draft-out <value> --suite-now`
- Imports: argparse, io, json, os, re, shutil, subprocess, sys, tempfile + in-repo `certify/frozen8.py` (cross-directory reference via sys.path injection)
- Network face: zero (git subcommand token face, local operations only: status/commit/add)
- SKIP face: coq family word face (7)

### tools/exp_port.py

- Path: `tools/exp_port.py`
- One-line purpose: experience-bus port for docs/exp-ledger.jsonl (schema `rocqwash-exp/1`, idempotent seen set) - `append` validates a four-field entry (tool / points / evidence / batch) and appends exactly one line under an entry id (caller-supplied verbatim or minted `EXP-<YYYYMMDD>-<NNNN>` per-date sequence); a repeat of an already-seen entry (same explicit id or same content fingerprint) is a loud no-op returning the existing id, so retries stay idempotent; `query` reads entries back by id, tool or batch substring; a finding (duplicate, zero matches) is data and never escalates the exit code; corruption is loud
- Invocation: `python -I tools/exp_port.py append --tool T --points P [--evidence E] [--batch B] [--actor A] [--id ID] [--ts TS] [--source-file P] [--correlation-id ID] [--ledger P] [--dry-run]` | `python -I tools/exp_port.py query [--id ID] [--tool SUB] [--batch SUB] [--limit N] [--ledger P]` | `python -I tools/exp_port.py --selftest`
- Example: `python -I tools/exp_port.py append --tool wash_engine --points "prefix patch idempotent, skip face fail-loud" --evidence wash/wash_engine.py:159 --batch rec-d2`
- Imports: argparse, datetime, hashlib, json, os, shutil, sys, tempfile (all standard library)
- Network face: zero
- SKIP face: exit 0 = appended / duplicate-skip / query answered (matches are data); 1 selftest red; 2 usage error; 9 missing or corrupt input (a corrupt ledger fails loud without writing); ledger resolution: `--ledger` wins, then `ROCWASH_EXPERIENCE_DIR`, then `<repo>/docs/exp-ledger.jsonl`

### tools/auto_round.py
- Status: [live](engine-body ticket lane 9 deliverable, integrated at the merge, the round-ledger / rollback / salvage body)
- Purpose: Auto round ledger body: dual-gear admission from `autonomy.json` (auto self-approves, gated waits for human approval; the same code path `admission_decision`), a ten-key round ledger JSONL per §7.2 (append-only), commit trailers (`Rocqwash-Round`/-Mode/Salvage-Of), a lightweight ref `refs/rocqwash/rounds/\<n\>`, rollback = archive to `refs/rocqwash/drift/` first then a single revert back to the anchor (zero reset, zero force, zero push), a salvage refinement-package round-trip, an oscillation alarm, and a soft stop on `max_unreviewed_rounds` (`--continue` releases it explicitly), plus the three query faces status/list/log.
- Invocation: `python -I tools/auto_round.py <command> [--repo-root <p>] [--autonomy <p>] [--state <p>] [--ledger <p>] [--continue]`; commands: commit / approve / anchor / rollback / salvage / merge-salvage / status / list / log; plus `--selftest`
- Example: `python -I tools/auto_round.py status --repo-root .`
- Imports: argparse, datetime, json, os, shutil, subprocess, sys, tempfile (all standard library)
- Network face: zero (the V18 anti-network self-scan: socket/urllib/ftplib/smtplib/http.client word faces are negative-scan tokens, not call faces)
- SKIP face: the git commit face runs via subprocess (alive only when git is present); every change face verifies before writing; the round ledger is append-only (rewriting historical rows is forbidden)

### tools/axiom_audit.py

- Path: `tools/axiom_audit.py`
- One-line purpose: beyond-platform axiom audit over a .v tree - one machine-readable transitive axiom census: each .v file compiles in a private temp workdir and every statement is driven through Print Assumptions; the tree-wide axiom surface lands as a reverse provenance map (axiom -> introducing file -> consuming statements), every axiom carries a four-level grade (stdlib / classical / funext / custom), and the report lands under schema `rocqwash.b-axiom-audit/1` with a Lean parity table (report form, no Lean engine); complements axiom_guard (the coqchk kernel authority): this tool owns the graded census face, the exit contract is the gate form
- Invocation: `python -I tools/axiom_audit.py audit --repo DIR [--rocq BIN] [--timeout SEC] [--allow-axiom NAME]... [--json OUT] [--keep]` | `python -I tools/axiom_audit.py census --repo DIR [same flags]` | `python -I tools/axiom_audit.py report --repo DIR --out FILE [same flags minus --json]` | `python -I tools/axiom_audit.py classify --name NAME [--name NAME]... [--declared NAME]...` | `--selftest`
- Example: `python -I tools/axiom_audit.py census --repo .`
- Imports: argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile (all standard library)
- Network face: zero (the compile engine from flags, ROCWASH_ROCQ or PATH; never downloaded, never simulated)
- SKIP face: exit 0 = green (zero non-allowlisted axioms; compile-broken is debt, not red); 1 = red (a non-allowlisted axiom, or a selftest FAIL); 2 = usage error; 9 = fail-loud environment; 111 = honest skip (engine unconfigured; --selftest skips the live group loudly)

### tools/axiom_guard.py
- Status: [live](substrate compile-loop and axiom-guard ticket deliverable, integrated, added by this batch)
- Purpose: Repo-wide axiom guard: compiles and tri-classifies every .v file under the repo (23 files at the reference HEAD, .git excluded): compile-ok / compile-broken into the debt register with error tails / skip-no-toolchain, and judges every compile-ok file at two levels: the light face, a per-theorem Print Assumptions census (statement names extracted through a comment/string masking scanner, one batched census compile attributed in order, per-statement fallback when the marker count mismatches), and the heavy face, a coqchk -o kernel recheck whose CONTEXT SUMMARY Axioms section is the only judged section (stdlib index-relaxation sections are never judged) as the authoritative verdict. The token-quarantine face is not adopted (the gate5 precedent: quarantine only, never a verdict). The repo standard is Closed zero axioms with an empty default whitelist (`--allow-axiom` repeats); a light-face axiom fails the file (pre-screen), a heavy-face axiom or an unjudgeable heavy face fails the file (unjudgeable is not green); compile-broken files are debt, not red. Compiles run in a private temp workdir (the .vo output face is temp-only; the repository tree gains zero bytes; the source directory is mapped -Q read-only so built sibling worlds resolve); the report volume is `axiom-guard-report.json` under the caller-named `--out` (sorted inputs, no wall clock, byte-identical double run).
- Invocation: `python3 tools/axiom_guard.py --repo <dir> [--out <dir>] [--rocq <bin>] [--coqchk <bin>] [--allow-axiom <name>]... [--timeout <sec>] [--keep] [--strict] [--strict-exclude <path>]... [--selftest]`
- Example: `ROCWASH_ROCQ=/path/rocq ROCWASH_COQCHK=/path/coqchk python3 tools/axiom_guard.py --repo . --out evid/t0-2`
- Imports: argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile (all standard library) + external binaries rocq / coqchk (provided by flag or env; missing either = skip, never simulated)
- Network face: zero (subprocesses are local rocq/coqchk compile and kernel recheck only; no network by design)
- SKIP face: exit 0 = PASS (compile-broken files sit in the debt register, not red); 1 = failing (an axiom outside the whitelist, an unjudgeable heavy face, or a `--selftest` red; under `--strict` compile-broken files and trust-surface alarm files are also red, default debt register, listed in report["strict_red"]; a `--strict-exclude` entry (repeatable) contributes no strict red of any kind, keeps its compile-broken files as debt, and is named in the sorted report["strict_excluded"], trust-surface alarms never excludable, inert without `--strict`); 2 = usage error; 9 = fail-loud (a configured binary path does not exist / `--repo` missing); 111 = rocq or coqchk unconfigured (neither flag nor env) as an honest skip, judging nothing rather than simulating (carrying the verify/ rc 111 convention); `ROCWASH_ROCQ` / `ROCWASH_COQCHK` environment gating; the token-quarantine face is not adopted (the gate5 precedent: quarantine only, never a verdict); real runs must be wrapped by `tools/cpu_guard.sh` (carrying the extract_magic_check contract form)

### tools/anchor_guard.py
- Status: [live](the anchor-guard registration increment cast, November 24, 2026, re-aligned November 25, 2026 onto upstream `main` = `ba47e98`: transcribed from the live `python -I tools/anchor_guard.py --help` word face (rc=0; re-measured November 25, 2026 on the committed file) and the module docstring, `anchor_guard.py:3-31`, of the file that landed upstream in `d71d5388c9` (the tool file `tools/anchor_guard.py` and its companion volume `tools/mutants-v1.json`, schema `rocqwash.mutants/1`, are committed there; this increment adds their registration; not a census product; the section header count line above is advanced to the live entry count per the live-count rule, 56 to 57))
- Purpose: anchor and certificate guard for one module directory (a certificate that cannot fail proves nothing): answers two questions mechanically: is every declared anchor actually anchored (the certificate compiles, rests on zero axioms through the coqchk kernel face, and holds at the declared sample points through the Print Assumptions probe plus the vm_compute evaluation probe), and is every certificate mutation-killing (when a declared semantic defect is injected into a scratch copy of the module, does at least one certificate verdict flip); a certificate that kills zero mutants is flagged VACUOUS and is red; a non-hold baseline is an unanchored anchor; module compile-broken is red (the subject is unjudgeable and unjudgeable is not green); v1 has no axiom whitelist; mutant entries are copied into the manifest by the author from `mutants-v1.json` (the guard never loads the library file itself; single-input tool)
- Invocation: `python -I tools/anchor_guard.py --repo DIR --manifest FILE [--out DIR] [--rocq BIN] [--coqchk BIN] [--timeout SEC] [--keep]` plus `--selftest` (dispatched before argparse, takes no other flags, never listed by --help)
- Example: `python -I tools/anchor_guard.py --repo <module-dir> --manifest certificates.json --out /tmp/evid/anchor`
- Imports: argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile (all standard library) + external binaries rocq / coqchk (flag or env; unconfigured = honest skip, never simulated)
- Network face: zero (subprocesses are local rocq compile and coqchk kernel recheck only; no network by design)
- SKIP face: exit 0 = PASS (module compile-ok; heavy face clean; every anchor baseline hold; every certificate kills at least one injected-and-judged mutant; not-applicable/stillborn/survived mutants sit in the debt register without blocking PASS); 1 = red (any unanchored anchor, any VACUOUS certificate, or module compile-broken); 2 = usage error (manifest missing, unparsable, or a V1-V10 violation; --selftest combined with other flags; selftest assertion failure); 9 = fail-loud (--repo directory missing; a configured binary path nonexistent; report write failure; probe infrastructure failure such as a subprocess launch error or temp setup failure); 111 = honest skip (rocq or coqchk not configured via flag or environment: the guard honestly skips and judges nothing, reported as a SKIP line, the verify/ rc 111 convention; the selftest toolchain tier takes the same face); write faces: the caller-named --out report volume (anchor-guard-report.json) plus the private temp workdir, removed unless --keep; real runs must be wrapped by `tools/cpu_guard.sh` (carrying the extract_magic_check contract form)

### tools/attest_join.py

- Path: `tools/attest_join.py`
- One-line purpose: side-by-side join of the cw.attest/v1 module archive and the rocqwash.b-axiom-audit/1 audit report (juxtaposition, never an equality check) - archive modules (keys "<Stem>.v" / "Local/<Stem>.v", entries {vo_sha256, size} over the compiled .vo bytes) join the audit report's files[] entries (repo-relative .v paths carrying the source md5, the file classification and the statement-level census) on the exact module key; the two hash faces are different objects (compiled bytes vs source bytes), so rows record both verbatim and no equality verdict exists; keys land in matched / matched_local (directory-prefixed) / attest_only / audit_only; per-module verdicts stay unaggregated statement-level sets pending the upstream contract decision; `--basename-fallback` joins on basename + .v for misaligned roots, ambiguous basenames fail loud
- Invocation: `python -I tools/attest_join.py --attest ARCHIVE --report AUDIT_JSON --out JOINED_JSON [--basename-fallback] | --selftest`
- Example: `python -I tools/attest_join.py --attest evid/attest/archive.json --report evid/audit/report.json --out evid/join.json`
- Imports: argparse, hashlib, json, os, shutil, subprocess, sys, tempfile (all standard library)
- Network face: zero (reads only the two caller-named inputs; writes only --out; zero engine launch)
- SKIP face: exit 0 = join table written; 3 = archive side unusable (unreadable, contract mismatch, tree_sha256 self-consistency broken) so the table degrades to empty buckets and never weakens; 2 = structural fail-loud (audit-side contract break, duplicate report keys, ambiguous basename fallback, output write failure, usage error); deterministic byte-identical reruns (sorted keys, no wall clock)

### tools/flaky_guard.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/flaky_guard.py --help` word face (rc=0) and the module docstring, `flaky_guard.py:3-31`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: repair class E2-3, order-dependence detection and advisory-roster quarantine: classifies each red case in a suite log by an isolation probe (suite-red plus alone-green = order-dependent; red in both contexts = content red that stays visible) and, on `--apply`, moves an order-dependent case into `tests/advisory_roster.txt` so the default suite drops it (loud ADVISORY-OUT line) while the CI flaky-watch lane keeps observing it; applies are scope-checked against `tools/repair_scope.py`, budget-capped at 2 per class per branch, and ledgered (`docs/repair-ledger.jsonl`, rows `rocqwash-repair-ledger/1`); `--restore` returns a case after green-round evidence (default 3 consecutive rounds); dry run is the default and `--apply` is the only write face; report schema `rocqwash-flaky-detect/1`.
- Invocation: `python -I tools/flaky_guard.py --detect --log LOG [--json OUT] [--no-probe] | --probe CASE | --move CASE [--apply] | --restore CASE [--apply] [--green-rounds N] | --status | --selftest` plus the shared flags `--budget N` (override the per-branch repair budget, default from repair_scope), `--probe-timeout S` (default 300), `--repo DIR`, `--roster PATH` (default `tests/advisory_roster.txt`), `--ledger PATH` (default `docs/repair-ledger.jsonl`), `--suite PATH` (default `tests/run_tests.sh`), `--py EXE` (interpreter for the suite's child processes, default this interpreter)
- Example: `python -I tools/flaky_guard.py --detect --log <value> --json <value>`
- Imports: argparse, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, time (all standard library) + in-repo `tools/repair_scope.py` (loaded by path; mandatory, absence is a fail-loud rc 9, never a silent inline fallback)
- Network face: zero (no transport-class imports; the subprocess faces are the local suite entry run through bash and a local `git rev-parse --abbrev-ref HEAD`)
- SKIP face: exit 0 accounted (verdicts, plans, refusals are data); 1 refused (frozen target, budget cap, content-red, not-yet-green) or selftest red; 2 usage or malformed input; 9 missing input; the isolation probe reads rc 0 alone-green / 1 content-red / 2 selection error (unknown case) / 111 canonical skip (no evidence either way) / timeout = no evidence; `--status` is read-only; write faces (roster, ledger, `--json` report) land only behind `--apply`; the `--selftest` sandbox vector group drives a mini-suite through the full arc with zero real-repo writes

### tools/gap_cluster.py
- Status: [live](the MCP roster-expansion work stream 1 cast, November 21, 2026: transcribed from the live `python -I tools/gap_cluster.py --help` word face (rc=0) and the module docstring, at HEAD `c48a548a`; not a census product; the entry-less listing this file's delta note records reads one name smaller from this increment)
- Purpose: aggregate TODO-SEAT and gap entries into a family-shape-keyed gap ledger (schema `rocqwash-gap-ledger/1`): collects gap entries from two local faces, the experience ledger (`docs/exp-ledger.jsonl`, schema `rocqwash-exp/1`, gap-class entries carrying the protocol tokens) and vacgen report JSON files (`assumptions[]` entries with status `todo_seat`), and aggregates them by family shape key for the row-rendering stage; aggregation is a pure function of the input bytes: fixed ordering rules, no wall clock, no absolute paths in the report (basenames only), so equal inputs give byte-identical output; zero gaps is data (empty cluster list, exit 0).
- Invocation: `python -I tools/gap_cluster.py [--ledger P]... [--reports P]... [--out FILE] [--json]` (both input flags repeatable and a `--reports` directory expands to its `*.json` files in sorted order; `--json` prints the gap ledger to stdout; with `--out` alone stdout carries a one-line summary)
- Example: `python -I tools/gap_cluster.py --ledger <value> --out <value>`
- Imports: argparse, hashlib, json, os, re, subprocess (function level, inside the selftest harness), sys, tempfile
- Network face: zero
- SKIP face: exit 0 aggregated (empty is data); 1 selftest red; 2 usage error; 9 missing or corrupt input, or report write failure; the only write is the explicit caller-named `--out` file; input schemas are read as data (`rocqwash-exp/1` ledger lines and the vacgen v2 `assumptions[]` element key surface)

### tools/i18n_pipeline.py
- Status: [live](engine-body ticket lane 4 deliverable, integrated at the merge, the E4 orchestration body P0/P1/P3/P6)
- Purpose: zh<->en four-linkage pipeline orchestration body with six immutable operation signatures (carried from `seeds/i18n/pipeline_stub.py`): P0 policy pre-check (the repo/paper/supplement regime table; a refusal is a legal exit-0 ledgered outcome), P1 segmenter (protection list; a segment is a contiguous prose-line range; the ten-key segment ledger includes policy_precheck_ref), P3 four-linkage orchestration (L1 termbase lookup, L2 jargon projection, L3 CJK zero residue plus em-dash density, L4 ai_flavor detection), and P6 segment-ledger closure verification.
- Invocation: `python -I tools/i18n_pipeline.py --manifest <run.json> --stage p0|p1|p3|p6 [--json <out>]` / `--selftest`
- Example: `python -I tools/i18n_pipeline.py --manifest out/run.json --stage p1 --json out/segments.json`
- Imports: argparse, io, json, os, re, subprocess, sys, tempfile + in-repo `tools/jargon_apply.py` / `tools/i18n_translate.py` / `tools/i18n_verify.py` / `tools/termbase.py` (the assembly face)
- Network face: zero (the P2 network face lives entirely in the `tools/i18n_translate.py` provider)
- SKIP face: a P0 refusal is a legal outcome, not a failure (the ledger carries its row); closure verification refuses to close fail-loud when unsatisfied; the assembly leg fails loud when the lane-5/lane-6 modules are absent

### tools/i18n_translate.py
- Status: [live](engine-body ticket lane 5 deliverable, integrated at the merge, the E4 model-site layer P2)
- Purpose: Model-site layer P2: the handoff form is zero-network by default (`--emit` emits the segment package; after backfill `--ingest` runs ten-key validation including policy_precheck_ref; a missing model_id or missing annotation is a violation and the ingest refuses fail-loud); the http form is optional default-deny (an OpenAI-compatible endpoint is called per segment and annotated per segment with `annotation_site="model"`; the NETRED ledger carries one line per call including failures); the prompt template comes from `--prompts <dir>` (built-in constants by default).
- Invocation: `python -I tools/i18n_translate.py --segments <p> --emit <out.jsonl> [--prompts <dir>]` / `--ingest <in.jsonl>` / `--provider handoff|http`
- Example: `python -I tools/i18n_translate.py --segments out/segments.json --emit out/handoff.jsonl`
- Imports: argparse, io, json, os, re, sys, tempfile, time, urllib.request
- Network face: handoff face zero; http leg non-zero (default-deny: the three environment-gate variables refuse loudly when any is missing and name the missing item; a NETRED ledger line per call including failures; credential values never hit disk or logs)
- SKIP face: the only network face in the ticket is the http provider leg; a missing environment gate refuses rather than degrades; a machine segment with zero annotations is a pipeline violation refused by the ten-key ingest (including policy_precheck_ref)

### tools/i18n_verify.py
- Status: [live](engine-body ticket lane 6 deliverable, integrated at the merge, the E4 P4/P5 body)
- Purpose: P4 mechanical verification orchestration (subprocess calls to `tools/ai_flavor.py` / `tools/norm_lint.py --jargon-map` / `tools/doc_lint.py`, merged into the verification matrix JSON `rocqwash.i18n.verify/1`); P5 human ten-point form (`--emit-tenpoint` emits the review form, taking a variant per target-face shape; `--ingest-tenpoint` validates verdicts and writes them back to the segment ledger field `tenpoint_verdict`; the engine never judges for the human).
- Invocation: `python -I tools/i18n_verify.py --verify-target <p> [--json <out>]` / `--emit-tenpoint <target>` / `--ingest-tenpoint <verdicts.json>` / `--selftest`
- Example: `python -I tools/i18n_verify.py --emit-tenpoint docs/report.en.md --json out/tenpoint-form.json`
- Imports: argparse, io, json, os, subprocess, sys, tempfile + local instrument subprocesses (`tools/ai_flavor.py` / `tools/norm_lint.py` / `tools/doc_lint.py`)
- Network face: zero (subprocesses are local tools in read-only probe runs)
- SKIP face: the P5 ten-point form is a human gate (the engine emits the form and writes verdicts back, it never produces a verdict); a missing subprocess target fails loud; the verdicts file schema is `rocqwash.tenpoint.verdicts/1`

### tools/jargon_apply.py
- Status: [live](engine-body ticket lane 2 deliverable, integrated at the merge, the E2 apply face plus pure-function library)
- Purpose: Jargon-to-standard apply face: data read-only from `seeds/jargon/jargon-map.json` (62 entries); only `disposition:"replace"` entries are machine-written; `rewrite_or_delete` entries are never machine-written (findings list their disposition as human); guarded rows refuse by default (`--guarded-interactive` emits the per-row query file); the preserve carve-out rides the exempt mechanism; identifier positions are never rewritten (backtick spans are masked); the default plan writes nothing and lists before/after pairs; `--apply` rescans to residue zero before exit 0; idempotent.
- Invocation: `python -I tools/jargon_apply.py --file <p> | --tree <dir> [--plan | --apply] [--json <out>] [--guarded-interactive]` / `--selftest`
- Example: `python -I tools/jargon_apply.py --tree docs --plan --json out/jargon-plan.json`
- Imports: argparse, importlib.util, io, json, os, re, shutil, subprocess, sys, tempfile + in-repo `tools/norm_lint.py` (the same-source matcher)
- Network face: zero
- SKIP face: zero writes by default; `rewrite_or_delete` rows are disposition=human; a non-zero rescan residue exits non-zero (verification failing); idempotent (a second apply reports zero would-fix)

### tools/jargon_map_sync.py

- Path: `tools/jargon_map_sync.py`
- One-line purpose: sync the md jargon mapping table into the seed map - one-way sync of docs/jargon-to-standard-mapping-v1.md (detector map) into seeds/jargon/jargon-map.json (apply map) plus contract-prov-v2 S1 provenance: `--apply` re-signs v2 pins (repo to the blob sha of current bytes, external to the md5 of LF-normalized snapshot bytes) and refuses a v1-shaped seed; `--migrate` flips v1 path+md5 sources to locator/pin in one pass, writes snapshots as LF-normalized bytes into seeds/jargon/_snapshots/, then runs the consumer suite as the exit gate (rollback when red); plan is the default and zero-write
- Invocation: `python -I tools/jargon_map_sync.py [--md P] [--map P] [--apply] [--migrate] [--json P] | --selftest`
- Example: `python -I tools/jargon_map_sync.py --md docs/jargon-to-standard-mapping-v1.md --map seeds/jargon/jargon-map.json --json evid/jms/plan.json`
- Imports: argparse, contextlib, hashlib, importlib.util, io, json, os, re, shutil, sys, tempfile (all standard library)
- Network face: zero
- SKIP face: exit 0 = green; 1 = findings or refusal; 2 = usage; 9 = missing input; 5 = migrate rolled back after a red consumer smoke

### tools/lean_axiom_sweep.py

- Path: `tools/lean_axiom_sweep.py`
- One-line purpose: per-theorem axiom-closure classifier for Lean claim audits - makes "0 sorry 0 axiom" claims mechanically reproducible per theorem: the declaration face of the target .lean file(s) is enumerated and each declaration is probed with `#print axioms <decl>` via the copy-append form (the target file is copied to a private temp checker file and one probe line per declaration is appended to the copy, so private declarations are probed in their own file's context); the checker runs in the target's own lake environment (`lake env lean`) or against a direct lean binary, and the output is parsed into axiom sets and classified: CLEAN / BENIGN-STANDARD (subset of propext, Classical.choice, Quot.sound) / SORRY-ALARM (sorryAx) / CUSTOM-AXIOM-ALARM (any other name, verbatim) / PRIVATE-COVERED; deterministic snapshot face (schema `rocqwash-axiom-closure-snapshot/1`, sorted, double-run byte-identical) plus a baseline diff face with the diff_alarm payload rider
- Invocation: `python -I tools/lean_axiom_sweep.py --root FILE|DIR [--json OUT] [--snapshot OUT] [--baseline SNAPSHOT] [--toolchain-doctor] [--allow-axiom NAME]... [--timeout SEC] | --selftest`
- Example: `python -I tools/lean_axiom_sweep.py --root claims/lean/A.lean --json evid/lean-sweep/a.json --snapshot evid/lean-sweep/a.snapshot.json`
- Imports: argparse, json, os, re, shutil, subprocess, sys, tempfile (all standard library)
- Network face: zero (the Lean toolchain is local, lake env or a direct binary; never downloaded, never simulated)
- SKIP face: exit 0 = green (every classified declaration CLEAN, BENIGN-STANDARD or PRIVATE-COVERED, zero UNPARSED rows, zero errors; also the `--toolchain-doctor` diagnostic face, always); 1 = red (any SORRY-ALARM, CUSTOM-AXIOM-ALARM or UNPARSED row, or any recorded error: unjudgeable is not green; unchanged by the diff face - diff_alarm rides the payload); 2 = usage error (including an unreadable or wrong-schema --baseline, and --toolchain-doctor combined with scan flags); 112 = no usable Lean toolchain (the honest skip names the requirement) or the target lean-toolchain pin cannot be honored (running the unverified PATH default would be the toolchain drift this gate exists to prevent)

### tools/lean_parity_crosswalk.py

- Path: `tools/lean_parity_crosswalk.py`
- One-line purpose: the Lean/Rocq axiom parity crosswalk engine - puts the Lean face (tools/lean_axiom_sweep.py) and the Rocq face (tools/axiom_audit.py) side by side and judges their agreement row by row over one shared sample set: both sides are enumerated by their own tools' pure functions, joined on the five mirror proposition keys (clean / classical / funext / custom / sorry), and each row asserts map(rocq grade) == lean class plus the axiom-set mirror; the mapping is read verbatim from axiom_audit.LEAN_PARITY_ROWS (never a second table) and the Rocq Admitted <-> Lean sorryAx row is the design-frozen mirror rule (axiom_audit.LEAN_PARITY_NOTE); schema `rocqwash.parity.lean-census/1`
- Invocation: `python -I tools/lean_parity_crosswalk.py [--fixtures DIR] [--rocq-face] [--lean-face] [--rocq BIN] [--lean-sweep-json FILE] [--census-json FILE] [--snapshot OUT] [--baseline SNAP] [--json OUT] [--timeout SEC] | --selftest`
- Example: `python -I tools/lean_parity_crosswalk.py --rocq-face --json evid/parity/report.json`
- Imports: argparse, importlib.util, json, os, shutil, subprocess, sys, tempfile (all standard library; both parent tools loaded by file path and their pure functions reused unchanged)
- Network face: zero (engine-gated faces need the Rocq engine --rocq / ROCWASH_ROCQ / PATH and a usable Lean toolchain; never downloaded, never simulated)
- SKIP face: exit 0 = green (verdict MATCH under every face that ran); 1 = red (any MISMATCH pair, count inequality, or error: unjudgeable is not green); 2 = usage error; the suite hook owns the SKIP code 111 for absent engines (engine-gated faces record loud SKIP legs with reasons and fail loud on a configured-but-broken engine); deterministic offline trunk (frozen vectors, sorted rows, byte-identical reruns)

### tools/lean_sweep.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/lean_sweep.py --help` word face (rc=0) and the module docstring, `lean_sweep.py:2-31`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: Lean vacuity probe batch sweep orchestrator (seed completion): bins vacuity probe files (witness, boundary, the canonical five refutation forms full / point / tactics / noclassic / band) into per-lane compile shots, dedups every probe against the union of all prior lane ledgers (skip-existing on the canonical key batchId|idx|probe), casts merged shots with a row-offset map plus a zero-compile syntax precheck, and fires only when `--fire` is given and the toolchain probe passes; the compile leg is a designed SKIP in the default face (loud declaration, no spawn); a lane that trips the ALERT gate writes its marker and stops before its next shot (judge side = `verdict_diff.py`, the double gate), with a bisect fallback and a stop-race terminal recheck; batches plan schema `rocqwash-lean-sweep.batches/1`, status JSON schema `rocqwash-lean-sweep.status/1`, lane ledgers in the canonical five-column form batchId|idx|probe|status|rc; `--taxonomy` pins the consumer contract for row_render candidate rows (the C3.4 row contract mirrored from vacgen.py validate_row plus the canonical five-form caliber).
- Invocation: `python -I tools/lean_sweep.py --batches B.json --out DIR [--json F] [--fire] [--worktree WT] [--lake PATH] [--guard PATH] [--core N] [--lanes N] [--skip-ledgers [F ...]] [--taxonomy FILE] [--max-shot-items N] [--big-item-bytes N] [--liveness-interval S] [--bisect-max N] [--timeout-s S] | --selftest` (defaults: cores 4, lanes 12 (1..16), shot cap 30, slow-lane threshold 51200 bytes, liveness 70 s, bisect budget 8, per-shot timeout 600 s)
- Example: `python -I tools/lean_sweep.py --batches <value> --out <value>` (the default face: designed SKIP, shots cast and prechecked as plan artifacts, nothing spawns)
- Imports: argparse, hashlib, json, os, re, shutil, subprocess, sys, time (all standard library)
- Network face: zero (no transport-class imports; the fire leg shells out to the local lake binary, optionally wrapped in the thermal guard, and only after the toolchain probe passes)
- SKIP face: exit 0 ok (designed skips declared loud; `--fire` with lake absent prints SKIP-TOOLCHAIN-ABSENT and the compile leg stays a declared skip with rc 0); 1 failing sweep data; 2 ALERT freeze (stop-work) or usage or malformed form (the banner names which); 3 syntax precheck refusal, nothing fires; 9 missing input path; `--fire` without `--worktree` is a usage error (rc 2); lean/lake/mathlib word face (23 hits) and cpu_guard word face (1 hit) are word-face facts, and the compile-verification leg needs a Lean toolchain (a design SKIP face)
- Note: `--selftest` is documented on the doc face and dispatched via `sys.argv` before argparse (`lean_sweep.py:912-913`); the argparse flag face (16 flags) does not list it. Recorded as the doc-versus-argparse divergence form (the `net_probe` precedent in INDEX section 2).

### tools/independence_screener.py

- Path: `tools/independence_screener.py`
- One-line purpose: name-level independence screening over a `rocqwash.anchor/1` manifest against the `rocqwash.mutants/1` defect library - the mechanical first-pass face of the authoring obligation the library's independence_note records and anchor_guard honestly leaves as future work beyond V7's non-emptiness (site identifiers extracted from the regex-source pattern/replacement fields vs derivation tokens, underscore-part intersections of length >= 3 flagged as collisions; prose can never false-positive because a part counts only when it equals a real library fragment part; no-name rows recorded, never judged; screening is not proof - the report records the library independence_note verbatim)
- Invocation: `python -I tools/independence_screener.py --manifest FILE --library FILE [--out FILE] | --selftest`
- Example: `python -I tools/independence_screener.py --manifest certificates.json --library tools/mutants-v1.json --out screen.json`
- Imports: argparse, io, json, os, re, subprocess, sys (module level; `shutil`, `tempfile` sit at function level inside the selftest harness)
- Network face: zero
- SKIP face: none (zero toolchain, zero network; the write faces are the caller-named `--out` report and the `--selftest` temp fixtures, removed on exit)

### tools/learning_feedback.py
- Status: [contracted](learning-feedback deliverable, cast from the batch contract face under the contract-first parallel rule; the [live] marker rides the tool lane's own integration increment)
- Purpose: Scheduling feedback edge: reads the three standing accounts (`docs/round-ledger.jsonl`, `docs/round-state.json`, `docs/exp-ledger.jsonl`) and computes the scheduling-readable feedback file `docs/scheduling-feedback.json` (schema `rocqwash.scheduling-feedback/1`): the round totals with the auto and human-approved split, the approval rate over all rounds (human-approved rounds stay in the denominator), the per-class gear and confidence readings, and the four-state repair outcome tally (repaired / escalated / watch-only-guard-correct, with rows that fit no state honestly counted as `unrecorded`); the feedback edge is computed, never hard-coded: three states (`closed` = the scheduler consumes `approval_rate_auto` end to end with the `scheduling_input` trace on a round-ledger row, `partial` = consumed at the plan face with the record site live but the ledger trace not yet landed, `open` = no live consumption, the kill-test state), derived by an AST scan of `tools/scheduler_lite.py` (the standing consumer; comments never survive a parse, so a commented-out consumption path scans absent) plus the round-ledger trace scan, every deciding boolean carried on the face (ratchet ticket B, November 25, 2026)
- Invocation: `python -I tools/learning_feedback.py [--selftest]` (the default run reads the three accounts, AST-scans the standing consumer, and writes the feedback file plus a stdout summary)
- Example: `python -I tools/learning_feedback.py --selftest`
- Imports: standard library only per the contract face (argparse CLI, JSONL reading, tempfile fixtures); the itemized import list, measured at HEAD `0765d671` (the four-tool backfill): argparse, json, os, re, shutil, sys, tempfile at module level, no function-local imports, zero in-repo imports
- Network face: zero (no network by design per the contract face)
- SKIP face: exit 0 = readings are data (a missing account or a damaged row lands in an `error` field, the stdout summary fails loud, and the run continues rather than silently skipping; `repair_action_rate` reads null on a zero denominator, reported as declared, never padded); the only write face is `docs/scheduling-feedback.json`; `--selftest` runs fourteen vectors on tempfile fixtures (the round, tolerance, empty-ledger and outcome-state faces, the three calibration forms, the promotion row lock and the exp_port interop, and the four feedback-edge faces: closed, the two partial forms, the open kill shape plus the selftest-face exclusion, tolerant-absent), zero network, zero touches of the real accounts

### tools/ledger_sync.py
- Purpose: TSV merge synchronizer between the probe ledger and the status ledger (policy parameterized).
- Invocation: `python tools/ledger_sync.py [--probe] [--ledger] [--out] [--report] [--policy]`
- Example: `python tools/ledger_sync.py --probe <value>`
- Imports: argparse, io, json, os, re, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/mutant_manifest.py

- Path: `tools/mutant_manifest.py`
- One-line purpose: anchor_guard manifest skeleton generator - the deterministic bridge from the frozen mutation library (`tools/mutants-v1.json`, schema `rocqwash.mutants/1`) to a `rocqwash.anchor/1` draft: selected mutant rows copied verbatim, the anchors array deliberately empty (anchor_guard rejects an empty anchors array by rule), the authoring checklist printed loudly on stdout
- Invocation: `python -I tools/mutant_manifest.py --library FILE --module NAME.v [--families ID[,ID...]] [--out FILE] | --selftest`
- Example: `python -I tools/mutant_manifest.py --library tools/mutants-v1.json --module cwb_rs_weighted.v --families OB1-001,DEN-001 --out manifest.json`
- Imports: argparse, io, json, os, sys
- Network face: zero
- SKIP face: no toolchain needed; no environment word-face markers

### tools/net_probe.py
- Purpose: Network-window probe: bare-GET reachability over all endpoints for N rounds; a window counts as stable only after two consecutive all-endpoint passes.
- Invocation: `python tools/net_probe.py [--endpoints] [--rounds] [--interval] [--stable-window] [--jitter] [--seed] [--json]` (flag-value details: `--endpoints` is a comma-separated endpoint list, `--rounds`/`--interval` are numeric; see the per-flag kwargs face of `argparse.add_argument` in the JSON)
- Example: `python tools/net_probe.py --endpoints <value> --stable-window`
- Imports: argparse, datetime, io, json, os, random, shutil, socket, subprocess, sys, tempfile, time, urllib.error, urllib.request
- Network face: non-zero (socket, urllib.request; the network is the probe's subject)
- SKIP face: no toolchain markers; runs need a network window (its own job)
- Note: The docstring usage line (`net_probe.py:20`) documents `--selftest`, dispatched manually via `sys.argv` before argparse (`net_probe.py:317-319`; `selftest()` defined at line 173); the argparse flag face (7 flags) does not list it. Recorded as a doc-versus-argparse divergence for the light-probe step to verify.

### tools/netname_normalize.py
- Purpose: Normalizes doubled `.v.v` suffixes (map can be emitted or applied with `--apply`).
- Invocation: `python tools/netname_normalize.py [--dir] [--apply] [--map] [--json]`
- Example: `python tools/netname_normalize.py --dir <value> --apply`
- Imports: argparse, hashlib, io, json, os, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/norm_lint.py
- Purpose: Annotation-face normalization lint, report-first form (jargon map, CJK threshold, and whitelist parameterized; built-in `--selftest`).
- Invocation: `python tools/norm_lint.py [--tree] [--file] [--jargon-map] [--cjk-threshold] [--cjk-whitelist] [--json] [--md] [--selftest]`; integration addition (engine-body ticket, at integration): `[--ai-flavor-map]` (optional ai-flavor report face; byte-identical report when absent by default)
- Example: `python tools/norm_lint.py --tree <value> --selftest`
- Imports: argparse, fnmatch, io, json, os, re, shutil, sys, tempfile, tokenize
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/numeric_probe.py

- Path: `tools/numeric_probe.py`
- One-line purpose: exact-arithmetic re-verification gate for claimed numerical verifications (Fraction only, zero floats, zero subprocess, zero network) - reads a claim file (JSON array; rows carry id, kind, statement, the discriminating field left|interval|target, source_anchor) and mechanically re-verifies each claim: rational-bound executes A < B / A <= B / A = B, interval-containment executes x in [lo, hi], transcendental-plan (zeta/theta/psi/ln) emits a bound-discipline verification plan and returns PLANNED (the honest plan-only face, never a fabricated numeric verdict); entries parse to closed rational intervals ("p/q" an exact point, a decimal with d written fraction digits carries value +/- 10^-d/2 with explicit precision k overriding d, a bare integer exact); unparseable numbers land honest UNPARSED rows; verdicts PASS / FAIL / PLANNED / UNPARSED, one JSON report line, every top-level key but schema and scan_face wrapped {"value", "basis"} (the tree_audit shape)
- Invocation: `python -I tools/numeric_probe.py --claim CLAIMS.json [--out OUT.json] | --selftest`
- Example: `python -I tools/numeric_probe.py --claim claims/t1-psi.json --out evid/t1/numeric-report.json`
- Imports: argparse, fractions.Fraction, json, os, re, shutil, sys, tempfile (all standard library)
- Network face: zero
- SKIP face: rc 0 iff no FAIL and no UNPARSED row; rc 1 names every red row id on stderr (fail loud); rc 2 usage (missing --claim, flag conflicts, unreadable path); zero writes beyond the caller-named --out; the frozen 42-vector selftest group runs in-process

### tools/periscope.py

- Path: `tools/periscope.py`
- One-line purpose: six-source peripheral-intelligence sweep with a sentinel companion window log and a judgment draft template (config schema `rocqwash-periscope-config/1`) - sweeps a configurable observation list of six sources (mathlib PR search, a single pull request, two arXiv legs, the coordination issue with its comments sub-face, and an upstream commit tip checked against a frozen prefix), writes raw bodies plus a per-shot NETRED ledger, keeps a sentinel window log with zero silent gaps, and emits a judgment draft skeleton (per-source digest, three-state collision screening, C1 trigger verdict, mandatory four-element negative findings, five-item window-scheduling advice); read-only GET only; every finding, including a negative one, is data and never an error; bearer credentials come from a netrc file passed straight to `curl --netrc-file`, never read, logged, or written by this tool
- Invocation: `python -I tools/periscope.py --config CONFIG --out OUT [--rounds N] [--netrc FILE] [--dry-run] | --selftest`
- Example: `python -I tools/periscope.py --config docs/periscope-config.json --out evid/periscope/run1 --rounds 10`
- Imports: argparse, copy, datetime, io, json, os, shutil, subprocess, sys, tempfile (all standard library; `curl` on PATH for real runs, never invoked by --dry-run or --selftest)
- Network face: non-zero by subject (read-only GET; the dry-run and selftest faces are zero-network zero-write)
- SKIP face: exit 0 = run/dry-run/selftest green (negative findings and a C1 trigger are data, reported loudly, never an error); 1 = selftest red or a draft invariant red; 2 = usage or config-schema error; 9 = missing input (config absent, output root not writable)

### tools/pipeline_lite.py
- Status: [live](missing-entries supplement cast, November 27, 2026: transcribed from the live `py -I tools/pipeline_lite.py --help` word face (rc=0) and the module docstring, `pipeline_lite.py:3-30`, at base `origin/main` = `284dff5` on this increment's branch; not a census product; the section 1 row above is the census transcription of the generation-3 refresh, branch `supply/rec-census-gen3-20261127`, PR #93)
- Purpose: gap-to-admission pipeline executor, D2-2 data layer: joins the standing chain into one run - scheduler_lite (trigger plan, verdict imported, never re-derived) -> gap_cluster (clusters) -> row_render (emit packet, ingest backfill, draft rows carry tenpointVerdict PENDING); automation ends at the first code-layer boundary: ten-point review, taxonomy row integration, apply passes and auto_round commit/approve stay human-gated, never composed (D2-2 open item 2); one summary line per run (`--json`: the `rocqwash.pipeline-lite.run/1` run report); quiet or blocked writes nothing; pending stops are data (exit 0); report paths are basenames only (no wall clock)
- Invocation: `py -I tools/pipeline_lite.py run [--plan FILE | re-derive via scheduler_lite] [--gap-ledger P]... [--reports P]... [--rounds P] [--autonomy P] [--state P] [--ef-marker P] [--threshold N] [--now-utc ISO8601Z] [--gap-out/--render-gaps/--packet-out FILE] [--backfill/--draft-out FILE] [--b-gate-audit P] [--policy-ref S] [--stop-at {data,human}] [--json] | --selftest`
- Example: `py -I tools/pipeline_lite.py run --json`
- Imports: argparse, json, os, re, subprocess, sys (all standard library) + subprocess calls to the sibling `scheduler_lite.py`, `gap_cluster.py` and `row_render.py` (absent sibling exits 9; a sibling failure exits with the sibling's code; the report carries `docs/b-gate-audit.json` read-only when present)
- Network face: zero (the sibling calls are local subprocesses; the selftest's zero-network audit vector asserts the hook)
- SKIP face: exit 0 the run face answered (quiet, blocked, pending-backfill and pending-human are data); 1 selftest red or a gate refusal; 2 usage; 9 corrupt or explicitly missing input; `--selftest`: 12 tmp vectors (quiet/blocked/plan-import no-ops, due data steps, ingest-to-PENDING with the gate boundary asserted, stop-at matrix, fail-loud exit 9, determinism, zero-network hook, source probe)

### tools/pin_repair.py
- Status: [contracted](pin-repair deliverable, cast from the batch contract face under the contract-first parallel rule; the [live] marker rides the tool lane's own integration increment)
- Purpose: Pin-drift repair executor for the R15 class: reads the seed JSON's `provenance.sources` array and checks each pinned source, runs the sync tool's zero-write plan (`python -I tools/jargon_map_sync.py`), and proceeds only on the `VERDICT IN-SYNC` reading (any other verdict means content retagging, which belongs to human adjudication: exit 3 with the raw verdict reported); `--plan` reports the drifted sources (path, pinned value, current value) with zero writes; `--apply` re-signs the seed's pin fields from the sources' current evidence (JSON key order and 2-space indent preserved, only pin values change) and re-runs `python -I tests/t_engines_seeds.py` as the local verification gate, restoring the seed from the pre-apply byte snapshot (exit 4, fail-loud) when verification is not green. Provenance v2 form (schema face `docs/pin-provenance-v2.md`): repo sources are judged by the committed blob sha of their content (`git rev-parse HEAD:<path>`), external sources by two layers (the in-repo snapshot md5 everywhere; the upstream freshness layer canonical-only, an absent upstream reported as a declared skip, never a silent one); the sync tool's one-shot migration form (`python -I tools/jargon_map_sync.py --migrate`) converts the v1 seed (absolute-path md5 pins) to v2 and lands the snapshot files.
- Invocation: `python -I tools/pin_repair.py --selftest | --plan | --apply [--seed <path>]` (`--seed` defaults to `seeds/jargon/jargon-map.json`)
- Example: `python -I tools/pin_repair.py --plan`
- Imports: hashlib, io, json, subprocess named by the contract face (standard library only); the itemized import list, measured at HEAD `0765d671` (the four-tool backfill): argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile at module level, no function-local imports, zero in-repo imports
- Network face: zero (the subprocesses are the local sync tool and the local seeds suite; no network by design)
- SKIP face: exit 0 = plan reported or apply verified green (`action:"none"` when nothing drifted, `action:"plan"` on the report face, `verify:"seeds-suite-green"` after a green apply); 3 = non-IN-SYNC plan verdict (content retagging needs human adjudication, reported with the raw verdict, never machine-applied); 4 = post-apply verification not green, seed restored from the pre-apply byte snapshot, fail-loud; stdout carries one JSON result line, the human-readable process goes to stderr, and no credential value is printed; `--selftest` runs four vectors on tempfile fixtures (in-sync, drifted, absent source, non-IN-SYNC), zero network, zero touches of the real seed

### tools/pushci.py
- Purpose: One-shot push-then-CI orchestrator: push, ls-remote confirmation, CI watching, verdict reading, and heal rounds (steps, heal cap, and watch cadence parameterized).
- Invocation: `python tools/pushci.py [--repo-path] [--branch] [--base-ref] [--remote] [--pre-scan-gate4] [--pr] [--merge] [--merge-method] [--max-heal] [--watch-interval] [--probe-interval] [--watch-max-rounds] [--timeout] [--retry-max] [--steps] [--injector] [--git-caller] [--sleep-scale] [--netrc] [--json] [--dry-run]`
- Example: `python tools/pushci.py --repo-path <value> --pre-scan-gate4`
- Imports: argparse, io, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request + in-repo `tools/_http_backoff.py`
- Network face: non-zero (urllib.request; git subprocess token face: `push`, `ls-remote`; a subprocess-bridge token hit)
- SKIP face: the `ROCWASH_MASK` environment variable, coq family word face (11); runs need a network window and remote repository access rights
- MCP elicitation strategy (M-U8..U10): the `pushci_status` face in `tools/mcp_server.py` carries `{identifierParam: "repo_path", message: "...Confirm the repository pushed by this run before release."}`; a `tools/call` without both control fields `confirm_token`/`confirm_identifier` is answered by the structured `elicitationRequired` challenge and released only on the verbatim identifier plus a live nonce (300 s, single use, bound to the exact call); the default-deny net gate stays ahead of this pre-gate and never interacts with it; every outcome appends one pure-fact event to the audit ledger (default `docs/elicitations.jsonl`, env `ROCQWASH_ELICITATION_LOG`; docs/mcp.md section 5b)

### tools/red_dispatch.py
- Purpose: Red-event dispatcher: routes an event file to preset actions (cooldown, state file, dry-run, and built-in `--selftest`).
- Invocation: `python tools/red_dispatch.py [--event-file] [--preset] [--json] [--state-file] [--cooldown] [--repo-path] [--param] [--on-args] [--dry-run] [--selftest]`
- Example: `python tools/red_dispatch.py --event-file <value> --dry-run`
- Imports: argparse, contextlib, io, json, os, re, shutil, subprocess, sys, tempfile, time
- Network face: zero
- SKIP face: coq family word face (5), cpu_guard word face (1)

### tools/qed_cost_lint.py

- Path: `tools/qed_cost_lint.py`
- One-line purpose: candidate Qed-cost lint over Proof..Qed blocks (the source face of the three-source design volume docs/qed-cost-lint-design-20261126.md - long non-fast blocks surface as candidates, fast-closure blocks demote, report-only by default; the kernel slow-path grind is a recorded blind spot, the coqc -time log face is the follow-up ticket)
- Invocation: `python -I tools/qed_cost_lint.py --file F.v [--threshold N] [--gate] [--json OUT] | --tree DIR [same flags] | --selftest`
- Example: `python -I tools/qed_cost_lint.py --tree wash --json qed-report.json`
- Imports: argparse, io, json, os, re, sys
- Network face: zero
- SKIP face: no toolchain needed; no environment word-face markers

### tools/registry_audit.py
- Purpose: Read-only hygiene audit over the two registry files, emitting a deterministic fix plan.
- Invocation: `python tools/registry_audit.py [--order] [--project] [--git] [--ref] [--git-path-order] [--git-path-project] [--live-src] [--anchor-src] [--fix-plan] [--json] [--md]`
- Example: `python tools/registry_audit.py --order <value> --fix-plan`
- Imports: argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile + in-repo `tools/registry_union.py`
- Network face: zero
- SKIP face: coq family word face (12)

### tools/registry_fix.py
- Purpose: Applies the fix plan produced by registry_audit (`--apply`; `ROCWASH_REGISTRY_FIX_INJECT_BLAST` is a blast-injection test hook).
- Invocation: `python tools/registry_fix.py [--audit-json] [--order] [--project] [--anchor-src] [--apply] [--work-dir] [--audit-tool] [--json]`
- Example: `python tools/registry_fix.py --audit-json <value> --apply`
- Imports: argparse, hashlib, io, json, os, shutil, subprocess, sys, tempfile + in-repo `tools/registry_union.py`
- Network face: zero
- SKIP face: the `ROCWASH_REGISTRY_FIX_INJECT_BLAST` environment variable, coq family word face (5)
- MCP elicitation strategy (M-U8..U10): the `registry_fix` face in `tools/mcp_server.py` carries `{identifierParam: "project", message: "...Confirm the target _CoqProject book of this run before release."}`; a `tools/call` without both control fields `confirm_token`/`confirm_identifier` is answered by the structured `elicitationRequired` challenge and released only on the verbatim identifier plus a live nonce (300 s, single use, bound to the exact call); every outcome appends one pure-fact event to the audit ledger (default `docs/elicitations.jsonl`, env `ROCQWASH_ELICITATION_LOG`; docs/mcp.md section 5b)

### tools/registry_regen.py
- Purpose: Regenerates contribution registration rows onto the merge-target line (base and contribution repos, refs, piece table, and path table parameterized).
- Invocation: `python tools/registry_regen.py [--base-repo] [--base-ref] [--contrib-repo] [--contrib-ref] [--pieces] [--anchor-src] [--dep-source] [--seq] [--base-path-order] [--base-path-project] [--contrib-path-order] [--contrib-path-project] [--out] [--apply] [--json]`
- Example: `python tools/registry_regen.py --base-repo <value> --apply`
- Imports: argparse, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile + in-repo `tools/registry_union.py`
- Network face: zero
- SKIP face: coq family word face (37)
- MCP elicitation strategy (M-U8..U10): the `registry_regen` face in `tools/mcp_server.py` carries `{identifierParam: "out", message: "...Confirm the output directory of this run before release."}`; a `tools/call` without both control fields `confirm_token`/`confirm_identifier` is answered by the structured `elicitationRequired` challenge and released only on the verbatim identifier plus a live nonce (300 s, single use, bound to the exact call); every outcome appends one pure-fact event to the audit ledger (default `docs/elicitations.jsonl`, env `ROCQWASH_ELICITATION_LOG`; docs/mcp.md section 5b)

### tools/registry_union.py
- Purpose: Three-way union merger for the registry (base/main/branch inputs; re-anchoring and kind selection parameterized).
- Invocation: `python tools/registry_union.py [--base] [--main] [--branch] [--git] [--ref-base] [--ref-main] [--ref-branch] [--git-path] [--kind] [--reanchor] [--anchor-src] [--out] [--apply] [--json]`
- Example: `python tools/registry_union.py --base <value> --apply`
- Imports: argparse, collections, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: coq family word face (4)

### tools/render_events.py
- Purpose: Renders a JSONL event stream into a markdown ledger.
- Invocation: `python tools/render_events.py [--events] [--dir] [--md] [--json] [--top]`
- Example: `python tools/render_events.py --events <value>`
- Imports: argparse, io, json, os, re, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: no special environment word-face markers

### tools/release_chain.py

- Path: `tools/release_chain.py`
- One-line purpose: release chain face (issue -> GitHub Release -> Zenodo) with separately gated publish steps - emits the three-layer plan (issue body update -> GitHub Release per-asset upload -> Zenodo deposit create + bucket PUTs + publish) as a checklist with exact API calls; DEFAULT dry-run (zero network), actual steps need `--confirm-publish`, each layer stopping for verification before the next (publish stop-gates, never bundled); minted URLs/DOIs are read verbatim from responses, never assembled; stages 1 issue body / 2 Release + uploads / 3 deposit + bucket PUTs / 4 publish (irreversible, needs --deposit-id); schema `rocqwash-release-chain/1`, every counter wrapped {value, basis}, top-level scan_face
- Invocation: `python -I tools/release_chain.py --issue N --release-title TITLE --assets DIR [--zenodo-metadata JSON] [--confirm-publish] [--dry-run] [--repo OWNER/NAME] [--stage 1|2|3|4] [--release-id N] [--deposit-id N] [--timeout SEC] | --selftest`
- Example: `python -I tools/release_chain.py --issue 22 --release-title "audit wave 1" --assets evid/rel --stage 1`
- Imports: argparse, hashlib, json, os, re, subprocess, sys, urllib.error, urllib.parse, urllib.request + in-repo `tools/_http_backoff.py` and `net_probe` (retry/backoff + transport classes) via explicit sys.path injection so `python -I` is clean
- Network face: non-zero on the staged legs; env-gated (`ROCWASH_MCP_ALLOW_NET=1`); credentials pre-flight from GH_TOKEN/GITHUB_TOKEN and ZENODO_TOKEN/ZENODO_ACCESS_TOKEN
- SKIP face: exit 0 = dry-run plan, or stage 4 complete (chain closed); 1 = red data (non-2xx, transport failure, or drift; JSON carries the excerpt); 2 = usage; 3 = stop-gate (next layer needs verification + re-invocation); 9 = missing path/credential/handle; 111 = gated
- MCP elicitation strategy (M-U8..U10): the `release_chain` face in `tools/mcp_server.py` carries `{identifierParam: "release_title", message: "...Confirm the release title (it pins the deterministic tag slug) of this run before release."}`; a `tools/call` without both control fields `confirm_token`/`confirm_identifier` is answered by the structured `elicitationRequired` challenge and released only on the verbatim identifier plus a live nonce (300 s, single use, bound to the exact call); the elicitation gate is the OUTER pre-gate - the CLI's own `--confirm-publish`/`--deposit-id` publish stop-gates (stage 4 irreversible) stay in force behind it untouched, and the default-deny net gate stays ahead of it; every outcome appends one pure-fact event to the audit ledger (default `docs/elicitations.jsonl`, env `ROCQWASH_ELICITATION_LOG`; docs/mcp.md section 5b)

### tools/repair_scope.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/repair_scope.py --help` word face (rc=0) and the module docstring, `repair_scope.py:3-32`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run; docstring range refreshed to `repair_scope.py:3-34` by the fixture-exclusion increment `supply/ris-1-fixture-guard-20261127`, which added `dir_family_exclusion` and the nested-family note to the Interface line)
- Purpose: shared exclusion roster for the repair apply faces: one source of truth for the faces a repair class never targets, namely the frozen ledger rows (LEDGER8 and CHECKERS read at runtime from `certify/frozen8.py` parsed as an AST literal, the module body never executed, with a pinned snapshot tuple as the loud fallback), the append-only ledger document, and the frozen directory families; the provider functions (`frozen8_ledger`, `frozen8_checkers`, `ledger_doc`, `exclusion_roster`, `full_frozen_files`) are imported by the repair classes, which append below the append-zone marker with a read-merge-write edit and never a whole-file rewrite; the CLI answers is-excluded queries (`--check`, verdict EXCLUDED or REPAIRABLE, a verdict is data; `--a2-table` adds the F1 single-source A2 mapping table to the exclusion set for that one query), prints the registered repair-class budget registry (`--classes`), and carries the class-1 ghost-lane face (`--lane-detect` dry run / `--lane-apply`) and the class-4 doc-count face (`--doc-count-detect` report-first drift scan / `--doc-count-apply` minimal count-token repairs under the exclusion and budget gates); bare invocation defaults to `--selftest`.
- Invocation: `python -I tools/repair_scope.py [--selftest] [--repo DIR] [--check REL [REL ...]] [--a2-table P] [--classes] [--lane-detect] [--lane-apply] [--suite SUITE] [--ledger LEDGER] [--json-out P] [--doc-count-detect] [--doc-count-apply]` (`--check`, the lane face, the doc-count face, and `--classes` are mutually exclusive; the CLI names the conflict and exits 2)
- Example: `python -I tools/repair_scope.py --classes`
- Imports: argparse, ast, datetime, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile (all standard library; `subprocess` sits at the branch-guard face, `doc_lint` is loaded at the doc-count face) + in-repo `certify/frozen8.py` read as an AST literal (never executed)
- Network face: zero (the subprocess face is a local `git rev-parse --abbrev-ref HEAD` read)
- SKIP face: exit 0 all vectors pass, or a clean `--check` / `--classes` / detect face answer; 1 a data verdict (an EXCLUDED classification, detected drift or residual, or a failed selftest vector); 2 usage error or a mutually exclusive face conflict; 9 a missing `--repo` directory or missing input path; consumers load this module by path (importlib), the same way `jargon_apply` loads `norm_lint`; `--lane-detect` and `--doc-count-detect` are zero-write faces by design

### tools/repair_weekly.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/repair_weekly.py --help` word face (rc=0) and the module docstring, `repair_weekly.py:3-32`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: repair-outcome ledger weekly distribution face (repair class E6): aggregates the repair-outcome ledger (`docs/repair-ledger.jsonl`, append-only JSONL) into the weekly distribution face, the per-red outcome census under the E6 vocabulary (repaired / escalated(evidence-package) / watch-only(guard-correct: R), R in cancel-intent | superseded | budget | out-of-scope), the class and ticket distributions, and the ISO-week slice of `--date`; `/1` rows carry the free-form outcome field and are normalized by the token before the first parenthesis (unrecognized tokens stay data; an escalated `/1` row without evidence lands in the escalated-without-evidence-package line, counted, never reclassified); `/2` rows carry repair-outcome verbatim under the enforced vocabulary (a missing repair-outcome field on a `/2` row is fail-loud); `--record` appends one per-red outcome row (schema `rocqwash-repair-ledger/2`, append-only, no dedup) and plans without `--apply`; report schema `rocqwash-repair-weekly/1`; the aggregate and JSON faces carry no wall clock (identical inputs produce byte-identical reruns).
- Invocation: `python -I tools/repair_weekly.py [--ledger P] [--date YYYY-MM-DD] [--out FILE] [--json P] | --record --class CLASS --target T --repair-outcome VALUE [--ticket K] [--evidence-file J] [--reason S] [--apply] | --selftest` (the documented route face is `cw.sh repair-weekly`, bash 3.2 compatible)
- Example: `python -I tools/repair_weekly.py --date <value> --json <value>`
- Imports: argparse, datetime, io, json, os, sys, time (module level; `hashlib`, `shutil`, `subprocess`, `tempfile` sit at function level inside the selftest harness)
- Network face: zero
- SKIP face: exit 0 report produced (an absent default-path ledger is a zero-row report); 1 selftest red; 2 usage error, malformed row, or vocabulary refusal; 9 missing input (an explicitly named `--ledger` or `--evidence-file` path absent); `--out` and `--json` are the only write faces (the record face writes the ledger only behind `--apply`); the write faces are pinned by the K rows of `tests/test_destructive_matrix.py`
- Note: the doc face states "zero subprocess"; the AST word face carries a selftest-only `subprocess` import (the CLI exit-code mapping vector, `repair_weekly.py:592-598`). The aggregate and record faces spawn nothing. Recorded as a doc-versus-AST divergence (the `net_probe` precedent form).

### tools/require_rewire.py

- Path: `tools/require_rewire.py`
- One-line purpose: module-retirement rewiring orchestrator - given a retirement plan (module M retires onto successor S), scans a `.v` tree for every Require face referencing M via the three wash_shape-anchored line shapes (From Stdlib / From `<dir>` / bare, each with optional Import/Export), classifies Import vs Export per consumer, and emits a wash_engine-compatible patch ledger (tag/old/new/expect, the exact-string count-asserted form) so the standing engine applies the rewiring itself - the orchestrator plans, wash/wash_engine.py executes; the standalone `--verify` closure face fails loud on any surviving M reference and never requires the successor
- Invocation: `python -I tools/require_rewire.py --tree DIR --retire M --successor S [--out FILE] | --plan FILE [same flags] | --tree DIR --retire M --verify [--out FILE] | --selftest`
- Example: `python -I tools/require_rewire.py --tree src --retire OldModule --successor NewModule --out report.json`
- Imports: argparse, io, json, os, re, subprocess, sys (module level; `shutil`, `tempfile` sit at function level inside the selftest harness)
- Network face: zero
- SKIP face: none (zero toolchain, zero network; the write faces are the caller-named `--out` report plus the sibling `.patches.json` ledger and the `--selftest` temp fixtures, removed on exit)

### tools/repo_sync_status.py
- Status: [live](repo-sync registration increment, cast November 28, 2026: transcribed from the live `python -I tools/repo_sync_status.py --help` word face (rc=0) and the module docstring, `repo_sync_status.py:1-27`, at branch `supply/desk-offpeak/stranger-call-beta-20261128`, base `origin/main` = `aa9d0bc` (the probe-proof-face landing), drift-verified by fetch before the edits; not a census product; the MCP face, the server-side require-fresh flag, and the initialize repository block hang their contracts on this entry)
- Purpose: local repository sync offset reader, the staleness face a remote consumer checks before trusting this checkout: one read-only measurement of how far HEAD is ahead of and behind the last fetched `refs/remotes/origin/main`, with head_sha, tag, origin_sha, and the up_to_date verdict, every field a `{value, basis}` pair (schema `rocqwash-repo-sync-status/1`); an offset that cannot be taken (not a git work tree, no fetched origin/main) is exit 9 with the reason on stderr, never a guessed zero; this is the measurement the server-side require-fresh staleness gate and the MCP initialize repository block report on demand.
- Invocation: `python -I tools/repo_sync_status.py [--repo DIR] [--json OUT] | --selftest` (`--repo` defaults to the working directory, which under the MCP face is the server's `ROCWASH_HOME`; `--json` writes the report object to the named path)
- Example: `python -I tools/repo_sync_status.py --repo <value> --json <value>`
- Imports: argparse, json, os, shutil, subprocess, sys, tempfile (all standard library)
- Network face: zero (three local git calls per measurement - rev-parse HEAD, rev-parse --verify refs/remotes/origin/main, rev-list --left-right --count - plus the local describe --tags face; the origin side of the comparison is the last fetched ref, never a live remote query)
- SKIP face: exit 0 measured (every offset state is data, including up-to-date) or selftest green; 2 usage error; 9 not measurable (the stderr reason names which face failed); the six frozen selftest vectors cover the three offset states (up-to-date, ahead, behind), the two refusal forms, and the report schema closed key set, on private temporary git fixtures

### tools/roster_resync.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/roster_resync.py --help` word face (rc=0) and the module docstring, `roster_resync.py:3-38`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: roster count drift guard (E2 repair class 2), one-way recount and sync: the suite roster (the CASES block of `tests/run_tests.sh`) is the only count authority; the guard recounts the roster, then rewrites every drifted count line in `tests/README.md` and `README.md` to the roster value, using the four count-line shapes imported from `doc_lint` (COUNT_PATTERNS + CASES_RE) so the shapes can never diverge from the doc_lint oracle; one-way roster to docs, the roster file is never written; dry-run by default, `--apply` is the only write face, every repaired line appends one ledger row (schema `rocqwash-repair/1`), and the shared exclusion table (`tools/repair_scope.py`, class RosterResyncScope) gates every target before any byte lands; the per-class per-branch repair budget is 2.
- Invocation: `python3 tools/roster_resync.py [--repo DIR] [--apply] [--ledger P] [--json OUT] | --selftest` (`--ledger` defaults to `docs/repair-ledger.jsonl` under the repo root; `--json` writes the plan report, schema `rocqwash-roster-resync/1`, sort_keys determinism)
- Example: `python3 tools/roster_resync.py --json <value>`
- Imports: argparse, io, json, os, subprocess, sys, time (all standard library) + in-repo `doc_lint` (COUNT_PATTERNS + CASES_RE) and `repair_scope` (RosterResyncScope), same-directory imports with an explicit `sys.path` insertion so they survive isolated interpreters (`-I` never prepends the script directory, `roster_resync.py:48-55`)
- Network face: zero (the subprocess faces are the local doc_lint verification run and a local `git rev-parse`)
- SKIP face: exit 0 clean or repaired to clean; 1 drift found (dry-run) or an escalation landed (budget cap / refused face / missing count shape / post-repair assertion); 2 usage error; 9 missing input (no roster block, unreadable count file, corrupt ledger); every outcome is loud (a red is data, never a silent pass); the roster file bytes never change and the ledger stays untouched on dry-run

### tools/row_render.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/row_render.py --help` word face (rc=0) and the module docstring, `row_render.py:1-29`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: refinery W2 row renderer: renders a gap-cluster ledger (the W1 face) into candidate taxonomy rows for `docs/drafts/taxonomy-candidates.json` through the E4 P2 handoff form: emit a render packet, an external model-side agent backfills one candidate row per gap, and ingest admits every row only when the vacgen admission gate (validate_row, C3.4) passes; the renderer delegates and never re-implements row judgment (admission from the vacgen host, the provider and NETRED faces from the i18n host, the ten-point face from the verify host, all loaded by path, a broken host is a loud failure naming the path and the face); the draft (schema `rocqwash.taxonomy-candidates/1`) carries per-row provenance (sourceGapId, sourceLane "row-render-handoff"), a flat tenpointVerdict field that starts PENDING and is rewritten by the ten-point ingest, and the four-element negative-finding boundary in its provenance block; any rejection or uncovered gap aborts the draft write (fail loud, no partial draft); re-render with the same ledger and the same backfill reproduces the draft bytes.
- Invocation: `python -I tools/row_render.py --gaps GAPS (--emit EMIT | --ingest INGEST | --check-draft D | --emit-tenpoint T | --ingest-tenpoint T --draft-out D | --provider http --netred-ledger N) [--vacgen P] [--prompts DIR] [--policy-ref R] [--ledger-out P] [--json P] [--timeout S] [--selftest]` (`--provider` takes handoff (default, zero network) or http (default-deny gate); `--vacgen` resolves flag, then the `ROW_RENDER_VACGEN` env var, then the sibling `tools/vacgen.py`; the verify host resolves `ROW_RENDER_VERIFY` then the sibling; `--timeout` defaults to 60 s)
- Example: `python -I tools/row_render.py --gaps <value> --emit <value> --json <value>`
- Imports: argparse, datetime, importlib.util, io, json, os, re, sys, tempfile, urllib.error, urllib.request (all standard library) + dynamic host loads of the sibling modules `tools/vacgen.py`, `tools/i18n_translate.py`, and `tools/i18n_verify.py`
- Network face: handoff face zero; http leg non-zero (urllib.request; default-deny gate via the i18n host's `check_net_env`: `ROCWASH_MCP_ALLOW_NET=1` plus `ROCWASH_LLM_ENDPOINT` / `ROCWASH_LLM_MODEL` / `ROCWASH_LLM_KEY` all set; one NETRED ledger line per call including failures; `--netred-ledger` is required for the http provider; credentials never enter packets, ledger rows, reports, or log lines)
- SKIP face: exit 0 success; 1 data verdict red (rejections, incomplete gap coverage, admission failures, invalid draft rows); 2 usage or environment refusal (each named on stderr); 9 input or output file unreadable; the engine never judges (the ten-point form is a human gate; the renderer only supplies the ten row-review point texts and writes the verdict frame back); the renderer-side row contract requires schemaVersion 2 and the thirteen rendered fields, keeps refutationForms inside the W6 vocabulary, and applies the trace check against declared sample faces; lean-family word face (15 hits) rides the vacgen adjacency vocabulary and is a word-face fact, not a runtime requirement
- Note: the ten-point ingest reviews the draft and writes the frame back through `--draft-out`; the admission gate and the target enum come from the loaded vacgen host (`ROW_FLAG_MAP`, `flags_int`, `MATCH_TARGETS`), so a vacgen version advance moves this tool's admission face with it.

### tools/scheduler_lite.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `py -I tools/scheduler_lite.py --help` word face (rc=0) and the module docstring, `scheduler_lite.py:3-29`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: TODO-SEAT threshold trigger face for the jargon tier-B auto gear (the lite scheduler of recursive batch 3, ticket X2): watches the TODO-SEAT gap account (the gap feed ledger `docs/gap-feed-ledger.jsonl` plus the vacgen report directory, aggregated by `tools/gap_cluster.py`) and the round cadence (`docs/round-ledger.jsonl`), and decides whether a jargon-class auto round is due under the tier-B auto gear (`autonomy.json` mode auto, admitted roster `docs/round-state.json`); ignition stays behind the EF all-green marker gate (`--ef-marker`); the face plans only and never fires (dry-run by design, the single command `plan`); the plan document (schema `rocqwash.scheduler-lite.plan/1`) carries the verdict quiet | due | blocked with reason tokens, absent defaults are data, and corrupt explicit input exits 9; the round-interval default is a measured backfill (40566 s, the round 1 to round 2 tail pair of the round ledger) and `--interval-seconds` amends the same knob; `--now-utc` overrides the plan clock so equal inputs stay byte-identical; the plan cadence consumes `rounds.approval_rate_auto` from `docs/scheduling-feedback.json` (`--feedback`, default the standing document): below 0.5 the round interval doubles, 0.5 and up (or an unreadable rate) keeps the measured cadence, and the applied influence rides the plan document as `schedulingInput` (ratchet ticket B, November 25, 2026).
- Invocation: `py -I tools/scheduler_lite.py plan [--gap-ledger P]... [--reports P]... [--rounds P] [--autonomy P] [--state P] [--feedback P] [--ef-marker P] [--threshold N] [--interval-seconds N] [--now-utc ISO8601Z] [--out FILE] [--json] | --selftest` (the positional command takes only `plan` and defaults to it; the path flags are repeatable)
- Example: `py -I tools/scheduler_lite.py plan --json`
- Imports: argparse, datetime, importlib.util, json, os, re, sys (module level; `shutil`, `subprocess`, `tempfile` sit at function level inside the selftest harness) + in-repo `tools/gap_cluster.py` (loaded by path as the same-source gap aggregator; absent module exits 9); `tools/learning_feedback.py` is loaded by path inside the selftest's edge vectors only (the grade face imported, never re-implemented)
- Network face: zero (no transport-class imports; the ignition-step constants in the source name `jargon_apply` / `auto_round` command shapes and are informational only, this face executes neither step)
- SKIP face: exit 0 the plan face answered (quiet and blocked are data); 1 selftest red; 2 usage; 9 corrupt or explicitly missing input; `--out FILE` is the only write face; the `--json` form prints the plan document on stdout; `--selftest` fixture vectors run on tmp inputs with zero writes
- Note: `--selftest` is documented on the doc face and dispatched via `sys.argv` before argparse (`scheduler_lite.py:932-933`); the argparse flag face (12 flags plus the positional) does not list it (the `net_probe` precedent form).

### tools/select_audit.py
- Purpose: Audits a batch selection against the tree's order file by full-table grep.
- Invocation: `python tools/select_audit.py [--order] [--select] [--grep] [--requires] [--world] [--json]`
- Example: `python tools/select_audit.py --order <value>`
- Imports: argparse, io, json, os, re, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: opam word face (2, semantics pending the light-probe judgment)

### tools/selfevolve_round.py
- Status: [contracted](A-batch closed-loop deliverable, cast from the batch contract face under the contract-first parallel rule; the [live] marker rides the tool lane's own integration increment)
- Purpose: One deterministic mechanical round on the cron face: census (jargon_apply --plan on the tree) -> apply -> verify (py_compile / bash -n hard gates, norm_lint / doc_lint advisory) -> auto_round commit -> push -> route the CI judge. The A-batch increment adds two faces: (1) the environment-aware pin-repair leg, active only behind the explicit `--pin-repair` flag (the hosted cron form passes no flag, zero scheduled behavior change): it plans the seed (`python -I tools/pin_repair.py --plan --seed <seed>`); pinned sources absent on the host (the hosted structural blind, absolute paths outside the repo) = one ledger row (action=plan, note=hosted-blind), then a clean zero-commit skip; drift with plan rc=0 = apply (`--apply --seed <seed>`) and one independent commit (class R15-repair, message naming the IN-SYNC plan verdict and the armed verify-rollback) carried by the round's existing push; apply rc nonzero = fail-loud, zero commit; zero drift = a one-line no-op; the leg is fenced so the round main chain never blocks on it (one ok:false ledger row, then continue). (2) consumption v2: the round report carries `cadence_hint`, read from `docs/scheduling-feedback.json` (schema rocqwash.scheduling-feedback/1; a missing file reads hint normal, note absent) and mapped by a finite constant tier table: escalated >= 3, or repaired == 0 with total repair actions >= 5, reads alert; repair_action_rate < 0.2 reads slow; otherwise normal; an alert reading also appends one cadence-alert row to `docs/repair-plan-ledger.jsonl` (schema rocqwash.repair-plan/1) and prints loud. The workflow cron expression is untouched: cadence modulation is a desk order, the report carries the hint only.
- Invocation: `python -I tools/selfevolve_round.py [--dry-run] [--pin-repair] [--seed SEED] [--selftest]` (argparse flag face, measured at HEAD `0765d671` by `--help`, rc=0; `--dry-run` is the local testing form; `--pin-repair` is the desk/local opt-in for the repair leg; the contract-era "no argparse; the flag face is read from sys.argv" reading is superseded by this measurement)
- Example: `python -I tools/selfevolve_round.py --dry-run --pin-repair`
- Imports: json, os, subprocess, sys, urllib.request (all standard library; urllib.request is the function-local import of the CI judge routing leg); the itemized import list, measured at HEAD `0765d671` (the four-tool backfill): argparse, json, os, shutil, subprocess, sys, tempfile, time, types at module level plus urllib.request function-local inside `gh_dispatch`, zero in-repo imports
- Network face: non-zero (urllib.request; the git push subprocess token face)
- SKIP face: exit 0 = green terminal states (a clean no-op pass on zero qualifying fixes, the dry-run report, or a completed round; a hosted-blind or zero-drift repair leg is a ledger data state, never a failure); nonzero exits are the fail-loud gates (unreadable census report, apply residue nonzero, admission refusal, push refusal); the repair-plan ledger path honors the `ROCQWASH_REPAIR_PLAN_LEDGER` environment override (default `docs/repair-plan-ledger.jsonl`); cadence tiers are a finite constant table (normal / slow / alert), never generated at run time; `round-plan.json` and `round-apply.json` are round runtime products

### tools/source_fetch.py

- Path: `tools/source_fetch.py`
- One-line purpose: audit fetch face: pinned, dual-source, trap-sniffing fetcher for the audit line - NETRED retry/backoff; sha256 pin from the caller or from a CI file fetched at `--sha256-source` (the constant-fetched-from-CI-file-at-source pattern, never a tool constant); optional `--mirror` cross-pin demands both byte streams hash-equal; `--trap-sniff` registers HTML-trap responses TRAP-DETECTED and never silently saves them (the alpo.ge any-path-returns-200 precedent); only verified bytes reach `--out`; schema `rocqwash-source-fetch/1`, one JSON report line, every counter wrapped {value, basis}, top-level scan_face
- Invocation: `python -I tools/source_fetch.py --url URL [--sha256 HEX64] [--sha256-source URL] [--mirror URL] [--trap-sniff] [--out DIR] [--timeout SEC] [--retries N] [--backoff-base SEC] | --selftest`
- Example: `python -I tools/source_fetch.py --url https://example.org/a.pdf --sha256-source https://ci.example.org/a.pdf.sha256 --mirror https://mirror.example.org/a.pdf --trap-sniff --out evid/a`
- Imports: argparse, hashlib, json, os, re, sys, urllib.error, urllib.parse, urllib.request + in-repo `tools/_http_backoff.py` (retry + backoff) and `net_probe` unverifiable classes via explicit sys.path injection so `python -I` is clean
- Network face: non-zero by subject; the live face is env-gated (`ROCWASH_MCP_ALLOW_NET=1`, else rc 111 honest skip)
- SKIP face: exit 0 = verified (or fetched-unverified, said honestly); 1 = red data (mismatch/trap/mirror/source/fetch faces - loud, JSON still emitted); 2 = usage; 9 = output path unusable; 111 = network gated
- MCP elicitation strategy (M-U8..U10): the `source_fetch` face in `tools/mcp_server.py` carries `{identifierParam: "url", message: "...Confirm the fetch target URL of this run before release."}`; a `tools/call` without both control fields `confirm_token`/`confirm_identifier` is answered by the structured `elicitationRequired` challenge and released only on the verbatim identifier plus a live nonce (300 s, single use, bound to the exact call); the default-deny net gate stays ahead of this pre-gate and never interacts with it; every outcome appends one pure-fact event to the audit ledger (default `docs/elicitations.jsonl`, env `ROCQWASH_ELICITATION_LOG`; docs/mcp.md section 5b)

### tools/statement_identity.py

- Path: `tools/statement_identity.py`
- One-line purpose: challenge<->proven two-face statement identity prober (the encoding audit-line generation-3/4 method: does the proven thing equal the claimed thing?) - takes a claimed face (challenge-side statement file) and a proven face (the certified counterpart), enumerates both statement faces (line-start theorem/lemma/def vernaculars over comment/string-masked text, the frozen sibling regex face), normalizes them for matching (whitespace collapse, declared-name placeholder, binder identifiers replaced with appearance-order placeholders, operators/head symbols kept), and answers the identity question mechanically at the statement face: an identity matrix (claimed x proven) whose cells are MATCHED / SEAM:<class> / UNMATCHED; UNMATCHED claimed-side cells are the uncast regions (matrix-uncast-area detection, generation-3 method); file+file is one pair, dir+dir is pairwise matching by normalized name (casefolded alphanumeric stem, non-recursive, *.v only), a file/dir mix is refused at the front door (usage error); schema `rocqwash-statement-identity/1`, every counter wrapped {value, basis}, top-level scan_face four-element field
- Invocation: `python -I tools/statement_identity.py --claimed FILE|DIR --proven FILE|DIR [--out JSON] | --selftest`
- Example: `python -I tools/statement_identity.py --claimed claims/S05.v --proven src/src/S05.v --out evid/identity/s05.json`
- Imports: argparse, hashlib, io, json, os, re, sys (all standard library)
- Network face: zero (zero compile, zero subprocess; the prober itself runs nothing)
- SKIP face: exit 0 = report emitted (seams and uncast rows are findings, loud in the JSON, not failures - the seam_probe caliber); 2 = usage error (file/dir mix, missing argument, bad --out) or selftest vector failure; 9 = missing input path; deterministic report (no wall clock, basenames only on the report face, sort_keys)

### tools/sweep_verdict.py

- Path: `tools/sweep_verdict.py`
- One-line purpose: mechanical verdict face over per-lane sweep ledgers - unions every per-lane result .tsv in the `--lanes` directory into one judgment table with dedup on (idx, probe) and emits the GREEN / EXCEPTION / MISSING verdict table with listings (schema `rocqwash-sweep-verdict/1`, one JSON report line, every counter wrapped {value, basis}, top-level scan_face); per-lane split ledgers are the canonical semantics and the shared-append-ledger anti-shape (the first audit sweep's root cause) is refused at the front door (a file path where a directory is required is a usage error); the `--expected-red` file interlocks with the baselinediff semantics: a matched by-design-fail row stays out of EXCEPTION (baselined red is not failing, no false alarm), an unmatched one is a live alarm, a ghost baseline row is recorded MISSING
- Invocation: `python -I tools/sweep_verdict.py --lanes DIR [--expected-red FILE] [--out JSON] | --selftest`
- Example: `python -I tools/sweep_verdict.py --lanes evid/sweep1/lanes --expected-red evid/sweep1/expected-red.tsv --out evid/sweep1/verdict.json`
- Imports: argparse, json, os, sys, io (all standard library)
- Network face: zero
- SKIP face: exit 0 = verdict clean (no exception/missing/conflict/malformed); 1 = failing data (loud, JSON still emitted); 2 = usage error (no --lanes, a file where the per-lane directory is required, a bad header); 9 = missing input path (lanes dir absent, no .tsv inside, expected-red file absent); zero compile, deterministic double run (no wall clock on the report face)

### tools/symbiosis_bus.py
- Status: [live](symbiosis-bus ticket lanes 1-3 deliverable, integrated at the merge, the four-face body of specification §1.1)
- Purpose: Cross-repository experience bus: export renders the local ledger as an offline swap package (schema `rocqwash-symbio/1`, one envelope line carrying `sourceRepo`/`anchor`/`entryCount`, then one verbatim entry line per entry); import lands each entry through the `tools/exp_port.py` append face (duplicate ids and fingerprints skip idempotently; a `symbio:<sourceRepo>@<anchor>` correlationId marks the route); status counts both directions from entry content; diff lists the entry-id difference of two ledgers. No network face by design (exchange walks offline files; the NETRED register row states no network by design).
- Invocation: `python tools/symbiosis_bus.py [--selftest] {export,import,status,diff} [--out SWAP.jsonl] [--swap SWAP.jsonl] [--ledger P] [--source-repo NAME] [--anchor HEX] [--a LEDGER_A] [--b LEDGER_B] [--dry-run]` (`--swap` exactly one on the import face, repeatable on the status face; a real export run needs `--out`)
- Example: `python tools/symbiosis_bus.py export --ledger docs/exp-ledger.jsonl --out swap-round1.jsonl --source-repo rocqwash`
- Imports: argparse, json, os, sys + in-repo `tools/exp_port.py` (same directory; the import leg rides its append contract and ledger parsing)
- Network face: zero (three channels, zero hits; no network by design)
- SKIP face: exit 0 = readings are data (duplicate-skip / zero diff / zero counts); 1 = selftest vector group error exit; 2 = usage or IO; 9 = missing or damaged input, zero writes; timestamps ride entry content, never a clock; write faces = the export `--out` file plus the ledger reached through the append face on import

### tools/termbase.py
- Status: [live](engine-body ticket lane 6 deliverable, integrated at the merge, the E3 offline lookup thin layer)
- Purpose: Read-only terminology thin layer: `seeds/termbase/termbase.json` read-only (stdlib json, schema validation fails loud), `lookup(term) -> entries` exact-face lookup (stress and fullwidth brackets stripped, faces split on separators), plus `--selftest`; zero network; the E3 net interface and DIY channel stay candidates of their own seed SPECs.
- Invocation: `python -I tools/termbase.py --lookup <term> [--db <p>] [--json <out>]` / `--schema-check` / `--selftest`
- Example: `python -I tools/termbase.py --selftest`
- Imports: argparse, json, os, sys (all standard library)
- Network face: offline zero (the networked interface is an E3 candidate, default-deny, outside this ticket)
- SKIP face: the built-in snapshot is never edited in place (the upstream terminology table is the single maintenance point); a miss is data (an empty result exits 0)

### tools/toolchain_dyld_doctor.py
- Purpose: Diagnoses broken macOS dyld toolchain links (worker/donor locating and a smoke probe, parameterized).
- Invocation: `python tools/toolchain_dyld_doctor.py [--worker] [--donor] [--smoke] [--coqc] [--guard] [--json]`
- Example: `python tools/toolchain_dyld_doctor.py --worker <value> --smoke`
- Imports: argparse, io, json, os, shutil, subprocess, sys, tempfile
- Network face: zero
- SKIP face: the `ROCWASH_ROCQWORKER` environment variable, coq family word face (32), dyld tooling face (39), cpu_guard word face (5); the diagnostic target is the macOS-specific tooling face

### tools/tree_audit.py
- Status: [live](the P0 audit-increment cast, November 21, 2026: transcribed from the live `python -I tools/tree_audit.py --help` word face (rc=0) and the module docstring, `tree_audit.py:3-32`, at the P0 audit-increment working tree of the intake contract `contract-audit-p0.md` (uncommitted at cast; the commit and push are the closing block's); not a census product; the entry-less listing this file's delta note records reads one name larger from this increment)
- Purpose: read-only tree health audit over `.lean`/`.v` source trees: one JSON-line census of file/byte/line totals, declaration counts (`theorem|lemma|def|instance|abbrev`), the unsound-feature sweep (sorry, sorryAx, axiom, opaque, native_decide, unsafe, implemented_by, extern, ofReduceBool), comment faces, per-directory and largest-file tables, zero-declaration files, and the import-root histogram; counting is byte-literal and lowercase, calibrated one-to-one to the sandbox census oracle so a same-tree cross-check is field-for-field equal; the fast path reads each file once in binary and runs literal-gated regex passes (an absent required literal skips its regex with the count provably unchanged): zero subprocess, zero network, zero imports of the scanned tree, zero tree writes.
- Invocation: `python -I tools/tree_audit.py --root DIR [--json OUT] | --selftest`
- Example: `python -I tools/tree_audit.py --root <value>`
- Imports: argparse, json, os, re, shutil, sys, tempfile
- Network face: zero
- SKIP face: exit 0 green (complete scan or green selftest); 1 red (a selftest vector fails, a file read fails, or the --json write fails); 2 usage (missing or non-directory --root, --selftest combined with scan flags, unknown flags); the only write is the explicit caller-named --json file (selftest fixtures live under tempfile and are removed)

### tools/unclog.py
- Purpose: Blockage-clearing engine for compilation: candidate-chain probing and multi-round clearing (`--rounds`/`--apply`/`--audit`, guard coupling, and loop face parameterized).
- Invocation: `python tools/unclog.py [--src] [--world] [--candidates] [--chain-ledgers] [--repo-path] [--rounds] [--apply] [--audit] [--top] [--scan-ids] [--pack] [--probe-resume] [--probe-parallel] [--rocq-cmd] [--guard] [--guard-reg] [--guard-front] [--guard-mid] [--guard-maxwait] [--timeout] [--workdir] [--json] [--events] [--once] [--loop] [--interval] [--loop-max] [--sleep-scale] [--injector] [--state-file]`
- Example: `python tools/unclog.py --src <value> --apply`
- Imports: argparse, hashlib, io, json, os, shutil, subprocess, sys, tempfile, time
- Network face: zero
- SKIP face: coq family word face (5), cpu_guard word face (2); the clearing target faces the Coq/Rocq compile environment

### tools/uplink.py
- Status: [live](uplink ticket, three deliverables, integrated at the merge, the three-face body of specification §1.2)
- Purpose: Standard intake gate for external return packages: `verify` compares the package zip against its md5 sidecar (a 32-hex string or sidecar file) and md5sum-line manifest member by member, printing the per-file evidence list to stdout (ok / mismatch / missing / unlisted / declared-surface / dir / info plus a summary line; any mismatch or missing declared member is fail-loud rc=1); `intake` re-runs the same comparison (a red result refuses and writes nothing) and, only on green, appends exactly one register row (schema `rocqwash-uplink/1`, six fields `package` / `source-seat` / `md5` / `verified` / `landed-ref` / `exit`, verified rows only, duplicate-skip idempotent on identical parameters, `--dry-run` reports the would-append line and writes nothing); `pr-prep` renders the pull-request description draft of one register row (verified rows only, zero git calls, never opens a pull request). The zip reader is self-contained (central directory plus RFC 1951 inflate, stored and deflate members, CRC-32 checked); ZIP64, encrypted, unknown-method, multi-disk, and over-budget (2 GiB) archives are structured refusals rc=9. Deterministic byte-identical output; no clock in the logic (the register schema carries no timestamp). No network face by design (all exchange rides offline files; the NETRED register row states no network by design).
- Invocation: `python tools/uplink.py [--selftest] {verify,intake,pr-prep} --package P.zip [--digest HEX|SIDECAR] [--manifest M.md5] --source-seat SEAT --landed-ref REF [--register PATH] [--dry-run] --out DRAFT.md [--signature LINE]` (`--register` and `--registry` are dual spellings of the same slot; the verify face needs `--digest` or `--manifest`, at least one; the intake face also needs `--source-seat` and `--landed-ref`; the pr-prep face needs `--out`)
- Example: `python tools/uplink.py verify --package return.zip --manifest MANIFEST.md5`
- Imports: argparse, hashlib, json, os, re, sys (all standard library)
- Network face: zero (three channels, zero hits; no network by design)
- SKIP face: exit 0 = green terminal state (appended / duplicate-skip / dry-run / draft written); 1 = fail-loud (mismatch / missing member / unverified row / selftest vector error, zero silent skips); 2 = usage, IO, or illegal input content (a non-zip package, a malformed manifest line; refusing to read a damaged register row is not in this class); 9 = missing input or structured refusal (package / sidecar / manifest absent, register row bad JSON, ZIP64, encrypted, unknown compression method, multi-disk, over budget); write faces = the intake register file (default `docs/uplink-intake.jsonl`) plus the pr-prep `--out` file, zero other bytes in the repository tree (the shape test asserts a whole-tree checksum); `--selftest` runs 19 frozen vectors on temporary fixtures (zero writes outside the fixtures)
- MCP elicitation strategy (M-U8..U10): the `uplink_verify` face in `tools/mcp_server.py` carries `{identifierParam: "package", message: "...Confirm the package under judgment of this run before release."}`; a `tools/call` without both control fields `confirm_token`/`confirm_identifier` is answered by the structured `elicitationRequired` challenge and released only on the verbatim identifier plus a live nonce (300 s, single use, bound to the exact call); the intake append leg stays unregistered over MCP and outside this strategy; every outcome appends one pure-fact event to the audit ledger (default `docs/elicitations.jsonl`, env `ROCQWASH_ELICITATION_LOG`; docs/mcp.md section 5b)

### tools/vacgen.py
- Purpose: Lean vacuity probe skeleton generator with a four-layer shape-recognition engine (premise decomposition, taxonomy lookup, confidence scoring, tiered harness), including a zero-compile coverage preflight and a difficulty map (`--preflight-all`); present on disk at census time and newly added to tools/, self-described as v2 in its docstring.
- Invocation: `python tools/vacgen.py [--in] [--out] [--toolchain] [--snapshot] [--audit-id] [--name] [--worktree] [--lake] [--guard] [--core] [--force] [--taxonomy] [--preflight-all] [--census] [--root] [--cluster-table] [--report] [--exp-draft] [--verify-anchors] [--mathlib] [--allow-bare-type-limb]`
- Example: `python tools/vacgen.py --in <value> --force`
- Imports: argparse, datetime, fractions, hashlib, json, os, re, sys (all standard library; the file header self-describes zero third-party dependencies)
- Network face: zero
- SKIP face: lean/lake/mathlib/elan word face (64), cpu_guard word face (3); the skeleton-casting face runs zero-compile, the compile-verification leg needs a Lean toolchain (a design SKIP face)
- Note: the integration and route faces are in §3.3.

### tools/vacgen_coq.py

- Path: `tools/vacgen_coq.py`
- One-line purpose: Rocq statement-face coverage prober with shape recognition (the Coq-side sibling of tools/vacgen.py, ticket 14 work stream 1; a four-layer engine with taxonomy-as-data) - enumerates the audited repo's own Rocq statement faces (*.v, line-start Rocq assertion statements), splits each statement into premise and conclusion faces, classifies every face against a data-driven taxonomy table (chain: `--taxonomy` flag > `VACGEN_COQ_TAXONOMY` env > tool-adjacent taxonomy-coq.json > builtin starter row; zero family knowledge in-engine), and reports the Coq-L3 coverage (recognized premises + conclusions / total) per statement and per batch; every unmatched face is a counted TODO-SEAT row; batch mode emits one JSON per statement plus summary.json under `--out`
- Invocation: `python -I tools/vacgen_coq.py --from-v FILE|DIR [--taxonomy TAXONOMY] [--out OUT_DIR] [--limit LIMIT] | --selftest` (in-process vectors, zero network, zero compile; the only disk face is one batch vector inside a TemporaryDirectory removed on exit)
- Example: `python -I tools/vacgen_coq.py --from-v src/src --out evid/vacgen-coq/batch1`
- Imports: argparse, contextlib, io, json, os, re, sys, tempfile (all standard library)
- Network face: zero
- SKIP face: exit 0 = verdict ok=true (batch complete with per-statement failures counted as honest UNPARSED rows, never crashes; or all selftest vectors green); 1 = batch-level fail-loud (taxonomy admission, unreadable input, zero statements enumerated) or any selftest vector red; 2 = usage error (missing --from-v, non-positive --limit); --selftest: 0 = all vectors green, 1 = any vector red, 111 = conclusion vectors skipped (tool-adjacent taxonomy-coq.json absent; loud reason printed, the engine is still vector-proven on the builtin chain end)

### tools/verdict_diff.py
- Status: [live](missing-entries supplement cast, November 20, 2026: transcribed from the live `python -I tools/verdict_diff.py --help` word face (rc=0) and the module docstring, `verdict_diff.py:2-31`, at HEAD `0765d671`; not a census product; the INDEX integration increment rides the census lane's own re-run)
- Purpose: mechanical judge for vacuity probe sweep results: merges the per-lane sweep ledgers (canonical five-column form batchId|idx|probe|status|rc) into one judgment table with the canonical verdict buckets GREEN / ALERT / BLOCKED / MISSING / SKIPPED-TIERT plus a named exception list, records lane conflicts (same key with differing rc or status resolves max-lane, later glob order wins, and stays on the conflict list), and with `--baseline` diffs two judgment tables under the baseline-diff convergence caliber (the verdict reads only failing-key movement: fewer failing is converged); judged per item (batchId|idx): ALERT = any canonical falsify rc=0 (stop-work freeze, judge side of the double gate with `lean_sweep.py`'s lane marker); BLOCKED = witness or boundary fired with rc != 0; GREEN = witness rc=0 AND all five canonical falsify forms at rc=1 AND boundary rc=0 or SKIP-TIERT (a tier-skipped boundary stays GREEN and is listed in the SKIPPED-TIERT annotation bucket, an item appears in exactly one primary bucket); MISSING = expected item with zero rows (only with an expected universe via `--expected` or `--batches`, otherwise declared not-computed); EXCEPTION = every unjudgeable shape, each with a reason; report schema `rocqwash-verdict-diff/1`; deterministic, no wall clock on the report face.
- Invocation: `python -I tools/verdict_diff.py --results-lane GLOB [--expected F | --batches B.json] [--baseline OLD.json] [--json F] [--md F] | --selftest` (`--results-lane` is a glob such as `DIR/results-lane*.tsv`; `--expected` and `--batches` are alternatives feeding the MISSING face; `--json` writes the report, `--md` the human-readable table)
- Example: `python -I tools/verdict_diff.py --results-lane <value> --json <value> --md <value>`
- Imports: argparse, glob, json, os, sys (module level; `shutil`, `subprocess`, `tempfile` sit at function level inside the selftest harness)
- Network face: zero (the doc face states zero network and zero compile; lane-ledger reading and judgment are local file work)
- SKIP face: exit 0 clean table; 1 failing data (BLOCKED / MISSING / EXCEPTION, or baseline degraded; a failing result is data, loud on stdout); 2 ALERT freeze gate (stop-work) or usage or malformed form (the banner names which); 9 missing input path; lane-ledger readers tolerate rows with extra columns and count malformed rows loud instead of dropping them silently; only the canonical forms full / point / tactics / noclassic / band judge GREEN, legacy faces land in the exception list
- Note: `--selftest` is documented on the doc face and dispatched via `sys.argv` before argparse (`verdict_diff.py:597-598`); the argparse flag face (6 flags) does not list it (the `net_probe` precedent form).

### tools/wash_shape.py
- Purpose: Shape-normalizing five-stage pipeline for annotation faces (header maps and presets, multi-round loop, and event stream parameterized). Integration note (engine-body ticket, at integration): wash 6 (`jargon`) was added (`tools/jargon_apply.py` machine-writes replace entries) and wash 7 (`ai-flavor`, advisory: the plan lists suggestions, `--apply` only emits the handoff segment package, writes ride the rewrite-provider round-trip); `--only` accepts `jargon` / `ai-flavor` / `6` / `7`; `--dir` also collects the .py/.sh/.md (.json/.ts) prose faces when either wash is selected.
- Invocation: `python tools/wash_shape.py [--file] [--dir] [--exclude] [--only] [--header-map] [--header-map-preset] [--anchor-src] [--repo-root] [--json] [--apply] [--loop] [--interval] [--sleep-scale] [--max-rounds] [--events] [--injector]`
- Example: `python tools/wash_shape.py --file <value> --apply`
- Imports: argparse, datetime, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile, time
- Network face: zero
- SKIP face: the `ROCWASH_HEADER_MAP` environment variable, coq family word face (6)

### Aggregates for this section

Aggregates transcribed from census §4 (each line is a word-face fact at census time):

- Argparse face: 25/27 files carry an argparse import and a flag face; 2 files (`_abl1_4b_compile.py`, `_http_backoff.py`) have no argparse, their invocation form restored from usage strings (the former parses `sys.argv` positional arguments by hand, the latter documents `--selftest` on its doc face).
- Subcommand face: zero `add_parser` word-face hits across all 27 files (per-file AST scan): all are flat flag forms with no subcommand routing face.
- Network face: 22/27 files with zero hits across the three word-face channels; 5 non-zero (ci_triage, cw_sentinel, net_probe, pushci carry transport-class imports; contrib_intake carries the git `clone` subprocess token face).
- Special-environment face: 18/27 files hit at least one marker family; 9 carry no marker at all (baseline_diff, chain_graph, doc_lint, ledger_sync, netname_normalize, norm_lint, render_events, _http_backoff, plus net_probe which needs only a network window).
- Docstring face: 27/27 files carry a file-header docstring; the verbatim text is recorded in the JSON.
- Dependency face: all 27 files import standard-library or in-repo modules only, zero third-party dependencies; two in-repo cross-directory references (`evolve.py` to `certify/frozen8.py`, `_gen_fin_mac.py` to `names/mac_stmt_names.py`, both via sys.path injection) and one in-repo same-directory shared helper (`tools/_http_backoff.py`, imported by the three network tools).
- `--selftest` token face: 24/27 files carry the `--selftest` word face in source; norm_lint and red_dispatch carry an argparse flag position, net_probe dispatches manually via argv (see the §2 note), and the flag positions of the rest await the light-probe check.
- Internal-item convention: the 3 files whose names begin with `_` (`_abl1_4b_compile.py`, `_gen_fin_mac.py`, `_http_backoff.py`) self-describe as internal helper/shared items, consistent with their names.
- File size span: 3,451 B to 122,111 B; line counts 80 to 2,625.
- `vacgen.py` is a newly added file under tools/ (present on disk at census time; the earlier external account was a 23-tool snapshot; this census tabulates the current 27 files item by item, compatible with the 28/25 bookkeeping in section 6 of the reconciliation receipt: 28 = 27 py + cpu_guard.sh).

## 3. Tail

### 3.1 Negative-Finding Boundaries (four elements)

Each item below is a negative finding of that scan, not an absolute claim (transcribed from census §5).

**5.1 "zero third-party dependencies"**
1. Scanned: the module names of all import statements across the 27 files, compared three ways against the set of stdlib module names, the same-directory file names under tools/, and the full-repo `.py` file-name set (AST word face, November 14, 2026).
2. Not scanned: runtime dynamic imports (`importlib` / `__import__` call faces not dug into one by one); non-Python dependency faces (the shell environment `cpu_guard.sh` needs).
3. Not an absolute claim: only this word-face scan's zero third-party module-name hits are claimed.
4. Aliases not exhausted: import forms that build module names by dynamic string concatenation are not exhaustively ruled out.
Re-check condition: re-scan whenever a file is added under tools/ or this census re-runs.

**5.2 "22 files with a zero network face"**
1. Scanned: transport-class import faces (socket/ssl/urllib.request/http.client/requests and similar lists), subprocess-bridge token faces (curl/wget/api host names), and git network-subcommand token faces (push/fetch/clone/pull/ls-remote, three channels; November 14, 2026).
2. Not scanned: actual runtime connection behavior; dynamically constructed host names and URLs (f-string assembly forms not semantically restored one by one); the network behavior of the external programs these tools call (coqc/lake/git bodies).
3. Not an absolute claim: only this three-channel word-face scan's zero hits are claimed, not "these tools are necessarily zero-network at runtime".
4. Aliases not exhausted: endpoint injection through environment variables and network calls through shell aliases/wrapper scripts are not exhaustively ruled out.
Re-check condition: re-check together with the light-probe step measuring `--help` and exit codes; re-scan after tool versions advance.

**5.3 "zero subcommand face"**
1. Scanned: a whole-tree AST scan of `add_parser` call faces across the 27 files (0 hits).
2. Not scanned: non-argparse manual subcommand routing (`sys.argv[1]` branch-routing forms) not dug into file by file.
3. Not an absolute claim: only the argparse subcommand mechanism's word-face zero hits are claimed.
4. Aliases not exhausted: subcommand semantics carried by flag combinations (such as `--steps`, `--mode`) are not exhaustively ruled out (pushci's flag face carries `--steps`, semantics pending the light probe).
Re-check condition: re-check when the light-probe step spot-checks flag semantics.

**5.4 "18 files with special-environment faces"**
1. Scanned: word-face counts and samples for the 9 marker families (ocaml/opam, the coq/rocq family, lean/lake/mathlib, macOS dyld tooling, the Windows guard, GPG, cpu_guard thermal, self-hosted runner, `ROCWASH_*` environment variables).
2. Not scanned: real runtime environment needs; dynamically assembled environment-variable names (`"ROCWASH_" + suffix` forms) not exhaustively ruled out.
3. Not an absolute claim: marker hits are word-face facts, not proof of "required at runtime"; some sample hits come from comment and help vocabulary faces (e.g. ci_triage's coq word face is mostly log-parsing vocabulary).
4. Aliases not exhausted: other environment-dependency forms (containers, specific shells, PATH layouts) not systematically surveyed.
Re-check condition: verify item by item at the light-probe step and at later real invocations.

### 3.2 Zero-Network Declaration


**Cast face (this file itself)**: this file was cast with zero network. Casting actions were limited to: word-face reads of the pinned clone (the census AST face, the AST flag-shape face, read-only `git show --stat` and `grep` commands) and 8 local light probes (`--help` on 7 tools, `--selftest` on 1, local processes, no network); no network call occurred during casting.


**Per-item face (network reading of the 27 tools)**: the 22 zero-network readings are negative findings of the three-channel word-face scan, not absolute runtime claims; the four elements are in §3.1 item 5.2. For the five tools with a non-zero network face (ci_triage, cw_sentinel, net_probe, pushci, contrib_intake), callers must assess the network window and remote access rights against each SKIP face before invoking. The re-check conditions of §3.1 item 5.2 and the light-probe ledger (§4) apply together; re-scan after tool versions advance.

### 3.3 vacgen Section (integration note)

- **Integration facts (first-hand measured)**: `tools/vacgen.py` landed on November 13, 2026 via graft commit `5829f6d` (the version anchor of this file). `git show --stat` measured four files: `tools/vacgen.py` 2,625 lines, `docs/vacgen_sop.md` 384 lines, `tests/t_vacgen_shape.py` 51 lines, `更新账.md` +1 line. Integration-package note: RQW02.
- **Two faces**: a zero-compile face (skeleton casting runs without a Lean environment) plus a compile-verification leg (needs a Lean toolchain, a design SKIP face); the three-channel word faces (lean/lake/mathlib/elan, 64 hits) and the SKIP face are transcribed in the §2 vacgen entry. Detailed procedure = `docs/vacgen_sop.md`; shape regression selftest = `tests/t_vacgen_shape.py`.
- **Route face (re-measured November 14, 2026, current)**: the cw.sh vacgen branch has landed (commit `8e04cc6`, all four places present: header table / usage / hint_for / case; `grep -c vacgen cw.sh` = 6 measured); both `bash cw.sh vacgen ...` and the direct `python tools/vacgen.py ...` invocation forms are valid.
- **CI anchor**: the run at this head, #43421710372, concluded success (reconciliation receipt channel N3, measured November 13, 2026; the three prior runs at earlier heads were all success).

### 3.4 Provenance

- Scan tree: pinned clone `D:/ComplexAnalysis/rocqwash` at `5829f6d18a9ee2bc63c19ef46caad115e34a0c85` (measured locally via `git rev-parse HEAD`, November 14, 2026; working tree porcelain 0 lines).
- Per-item source: `census.md` plus `census-tools.json` (with per-file sha256 anchors; builder `census_tools_build.py` in the same directory, stdlib-only, `python -I`).
- Example flag-shape basis: `flag_shape_probe.py` (AST-level read-only pass; no tool executed or imported) produced `flag-shape.json`; five counter-intuitive flags (`--offline`, `--stable-window`, `--suite-now`, `--fix-plan`, `--once`) were additionally spot-checked at source-line level, agreeing with the AST reading.
- Cast time: November 14, 2026.

Re-scan generation (November 20, 2026), the four lines above kept as written for their own time:

- Scan tree: working tree `D:/ComplexAnalysis/rocqwash` at HEAD `0765d671a63193430de86faf3a9790f2d8a086a0` (`git rev-parse HEAD` immediately before the scan; `origin/main` equal at this sha per the count cross-table; working-tree porcelain at scan time: 2 designed live-state rows, `round-plan.json` and `docs/exp-ledger.jsonl`, read-only for the census).
- Per-item source: `docs/census.md` plus `docs/census-tools.json` (59 files, per-file sha256 anchors; JSON sha256 `b5850d9bb32c5081e3a2e3318c035ffc605eb2ece085919ffc9d55383fc8e301`) plus `docs/flag-shape.json` (59 records; sha256 `bf1745afa63604d52e45d0ec7614cc9c78cf7b84735a4eec0b808d5d5c3faa4c`); the builder `census_tools_build.py` (the November 14, 2026 cast instrument, run unmodified; stdlib-only, `python -I`) now sits in this directory beside the outputs.
- Example flag-shape basis: `flag-shape.json` of this generation (AST-level read-only pass; no tool executed or imported).
- Cast time: November 20, 2026 (UTC timestamp in `census-tools.json` field `meta.generated_at_utc`).

Re-sync generation (November 21, 2026, the μ-2 version-anchor re-sync), the blocks above kept as written for their own time:

- Scan tree: working tree `D:/ComplexAnalysis/rocqwash` at HEAD `2a1fe8fab9374d9a6aa7f672071aacfbab73e21e` (`git rev-parse HEAD` immediately before the scan; the remote `main` sits five commits ahead at `02da21f213e23d89d117c5706a3cfed60c29b263` with the `tools/` face unchanged there: 60 `.py`, `TOOL_SPECS` = 42, measured). Working-tree porcelain at scan time: 17 modified paths and 3 untracked files; of the censused `.py` faces, four (`exp_port.py`, `mcp_server.py`, `render_events.py`, `vacgen.py`) carry uncommitted modifications, so their measured bytes/sha256 are working-tree values at scan time, not committed values at the recorded HEAD; the census read file bytes only and touched nothing.
- Per-item source: `docs/census.md` plus `docs/census-tools.json` (60 files, per-file sha256 anchors; JSON sha256 `f8ec20b2b52d411904a77ea5a518d5b902ae4157248944199ef9abd02fca5e94`) plus `docs/flag-shape.json` (60 records; sha256 `98d621f30e8280f96187731a3ab7600f37147d8b1d33c6e80bdf345152c045ea`); the builder `census_tools_build.py` (the November 14, 2026 cast instrument, this generation run from the in-repo `docs/` copy, run unmodified; stdlib-only, `python -I`) sits in this directory beside the outputs.
- Example flag-shape basis: `flag-shape.json` of this generation (AST-level read-only pass; no tool executed or imported).
- Cast time: November 21, 2026 (UTC timestamp in `census-tools.json` field `meta.generated_at_utc`).

## 4. Light-Probe Ledger

Measured November 14, 2026; command form `python -I tools/<name>.py --help` (run from the pinned clone root); rc and output face recorded per item. Light tools only; the five network-face tools and special-environment/heavy tools are marked SKIP and not probed, awaiting the later verification pass.

| # | Tool | Command | rc | Output face (head) | Verdict |
|---|---|---|---|---|---|
| 1 | baseline_diff.py | `--help` | 0 | `usage: baseline_diff [-h] [--json out.json] [--md out.md] OLD.json NEW.json` | PASS, matches the invocation form; the two positional arguments render as metavar `OLD.json` / `NEW.json` |
| 2 | chain_graph.py | `--help` | 0 | `usage: chain_graph [-h] [--json out.json] [--md out.md] [--top N] [LEDGER.json ...]` | PASS, matches |
| 3 | doc_lint.py | `--help` | 0 | `usage: doc_lint [-h] [--repo DIR] [--json out.json] [--help-cap N]` | PASS, matches |
| 4 | ledger_sync.py | `--help` | 0 | `usage: ledger_sync [-h] [--probe FILE] [--ledger FILE] [--out FILE] [--report FILE] [--policy {unprobed-only,annotate-only}]` | PASS, matches; `--policy` carries a choices face |
| 5 | render_events.py | `--help` | 0 | `usage: render_events [-h] [--events FILE.jsonl] [--dir DIR] [--md out.md] [--json out.json] [--top N]` | PASS, matches |
| 6 | norm_lint.py | `--help` | 0 | `usage: norm_lint [-h] [--tree DIR \| --file PATH] [--jargon-map JARGON_MAP] ...` | PASS, matches; `--tree`/`--file` form a mutually exclusive group |
| 7 | netname_normalize.py | `--help` | 0 | `usage: netname_normalize [-h] [--dir DIR] [--apply] [--map out.tsv] [--json JSON]` | PASS, matches |
| 8 | _http_backoff.py | `--selftest` | 0 | selftest PASS on one line (backoff sequence / cap / retry face / Retry-After subitems all pass) | PASS, the usage-face documented form holds |


Probe-side details (measured `--help` face, absent from the census word face): `--json` is value-taking repo-wide (examples show `--json <value>`); `ledger_sync --policy` choices are `{unprobed-only, annotate-only}`; `norm_lint --tree`/`--file` form a mutually exclusive group. All three are first-hand facts of the `--help` output face, with no contradiction against the census invocation face.


SKIP (not probed by this agent, awaiting the later verification pass): the five network-face tools ci_triage / cw_sentinel / net_probe / pushci / contrib_intake (their runs need a network window or remote access); special-environment/heavy tools _abl1_4b_compile (usage face; a bare call triggers the compile face), _gen_fin_mac, cw_doctor, evolve, red_dispatch, registry_audit, registry_fix, registry_regen, registry_union, select_audit, toolchain_dyld_doctor, unclog, vacgen, wash_shape. The `net_probe` `--selftest` divergence (§2 note) also awaits that step.

### 4.1 Follow-up probes

Measured November 14, 2026 against HEAD `8e04cc6f9b6ee118e8e2729e9ae3edd6a163bf79`. The census anchor above stays the cast-time anchor; this block extends the light-probe ledger without re-casting the census, and the caller duty at §0 governs re-checks after HEAD advances. Uncommitted worktree lanes were held by a concurrent integration during measurement (recorded, not attributed).

- `evolve.py` help probe rc=0: the §2 entry line matches the live help face (all 19 flags present, no incompatible names).
- One full evolve round via the §2 example line: rc=0, stdout `evolve rocqwash-evolve/1: signals=3 candidates=5 drafted=5` (baseline + suite-now + maintained sentinel events/state inputs; draft and report written to the caller's work directory).
- The §2 registry pair aimed at this tool repo: rc=9 fail-loud REGISTERED (git show main:order.txt fatal: path does not exist): `git ls-tree main` carries no order.txt and no _CoqProject anywhere in the tree; the registry signal stays pointed at the serviced books only.
- Suite face, bash form: 51 pass / 12 failing / 4 skip / 67 total, rc=1; the 12 failing cases are lane-level and tool faces registered in the cycle accounts (Windows-lane environment faces for dyld/taskpolicy, the wash_shape report fd face, the unclog cure md5 text-mode face, the red_dispatch selftest vector face, the registry_audit reanchor-order face, and the probe/verify faces owned by their own lanes). The ask's literal interpreter form against a `.sh` file is a category error (Python parses the script); the bash form is the executable face.

## 5. Register Self-Check Assertion

The authored text of this file was checked with the instrument `ai_flavor_selfcheck.sh` (36 wording faces plus the em-dash U+2014 battery; register source: glossary §4.6/§5), target = this whole file. Measured output is appended below at closing time.

Credential-face check (value-shape regex and bare-literal passes, grep over this file): 0 hits; no credential value or credential wording anywhere.

Measured output (closing time):

```
CH_3FAMILIES_10FACES lines=0
EN_WORD_STEMS_15FACES lines=0
EN_SENTENCE_8FACES lines=0
EN_PARA_INITIAL_3FACES lines=0
EM_DASH_U2014 count=0 (target 0)
TOTAL_WORDING_LINES=0
VERDICT CLEAN (36 faces = 0; em-dash = 0)
```

Execution: `sh ai_flavor_selfcheck.sh CAPABILITY-INDEX.md`, exit 0. Instrument copy: `D:/ComplexAnalysis/attn/_vacgen_20261112/selftest/ai_flavor_selfcheck.sh` (cast November 12, 2026, the same instrument as the census).

Transcription-fidelity checks (closing time): census §3 five-field lines 135 = 135, diffs=0; negative-finding four-element rows 16 = 16, diffs=0; entry count / example lines / SKIP face 27 = 27 = 27; all 7 light-probe `--help` flag faces present (baseline_diff positional arguments render as metavars).

## 6. Anchor-lag register (growth cycle 3)

Register note (November 15, 2026, work stream-2 annotation closeout): the version anchor at the top advanced to `d6d0ec7` (the engine-body batch integration commit) as a construction-base annotation. The census cast stays pinned at `5829f6d`; no census re-scan ran (the census re-scan awaits the next work stream). The cycle-3 entry below is kept as written for its own time.

Cycle-3 entry, kept as written: the version anchor then at the top (5829f6d) lagged the working-tree HEAD (8e04cc6) by seven commits. Facts measured on the lagged state, per the caller duty in section 0:

- Committed tool count at HEAD is 28 `.py` files under `tools/` (`git ls-tree HEAD tools/`), one above the census count 27 recorded in section 1: `tools/mcp_server.py` was added after the census snapshot. Its contract face is reachable directly (`python -I tools/mcp_server.py --help`; the capability mapping is documented in `docs/mcp.md`). A census-grade entry awaits the census lane's own re-run; this register deliberately does not hand-write one.
- Two further tools sit on disk untracked: `tools/exp_port.py` (experience-bus port, schema rocqwash-exp/1, `append`/`query` faces plus `--selftest`) and `tools/periscope.py` (collection legs; operation manual at `docs/periscope_sop.md`). They join the index only once their own commits exist on the tracked face.
- Consequence for callers: entries in section 2 stay valid for the 27 censused tools at their recorded faces; for the three faces above, invoke from each tool's own `--help` word face and record the HEAD used, exactly as the caller duty requires.
