#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""t_mcp_face.py - tests/ suite shell for the RQW13 MCP face expansion
(tools/mcp_server.py).

Purpose.  Spawn the expanded MCP stdio server as a child process and drive
  one newline-delimited JSON-RPC session line by line, asserting the
  68-capability face: the RQW08 legacy 8, the RQW13 batch-1 zero-network 13,
  the engine-body ticket's three capabilities (graduated from
  docs/drafts/mcp-tool-specs-engine-body.md by the integration agent), the
  symbiosis ticket's one read-only capability (symbiosis_status, a
  capability_index-style file face over docs/symbiosis_sop.md, registered
  from the symbiosis ticket's spec section 1.1), the MCP
  roster-expansion work stream 1's six capabilities (the M1 ticket, five
  INDEX entries already standing plus the gap_cluster entry that lands with
  the
  same increment), the MCP roster-expansion work stream 2's eleven
  read/plan/partial capabilities (the M2 ticket, survey table 2 rows 7-17:
  all eleven INDEX entries already standing), the tree_audit
  registration increment's one capability (tree_audit, a read-only audit
  face over the landed census CLI tools/tree_audit.py), the
  axiom_sweep registration increment's one capability (axiom_sweep, a
  read/plan face over the landed Lean axiom-closure classifier
  tools/lean_axiom_sweep.py; its spec description is transcribed from the
  tool's frozen CLI contract header, the INDEX entry awaiting its own
  lane; the closure-snapshot increment extends its arg_map and schema
  with the snapshot/baseline mappings, the beyond-platform
  closure-evolution audit face - deterministic machine closure snapshots
  schema rocqwash-axiom-closure-snapshot/1 plus a snapshot-vs-snapshot
  closure_diff with the top-level diff_alarm, the diff reading only the
  two snapshots' data, no Lean needed), and the claim_watch registration
  increment's one capability
  (claim_watch, the net-gated live watch face over the landed native
  resident watch CLI tools/claim_watch.py, ticket 13; its spec
  description is likewise transcribed from the tool's frozen CLI
  contract header), and the v2-B audit-line registration increment's
  three capabilities (source_fetch, the net-gated pinned dual-source
  trap-sniffing fetch face over the landed CLI tools/source_fetch.py;
  sweep_verdict, the zero-network mechanical verdict judge over the
  landed CLI tools/sweep_verdict.py; release_chain, the net-gated
  release chain face over the landed CLI tools/release_chain.py, whose
  schema carries dry_run default true and whose confirm_publish
  description warns it is the publish stop-gate key; each spec
  transcribed from its tool's own frozen CLI contract header, the
  INDEX entries awaiting their own lane), each new capability
  transcribed from its docs/CAPABILITY-INDEX.md section 2 entry line or,
  for the later increments, from the tool's frozen CLI contract header (the
  symbiosis INDEX entry line lands with the integration increment). The
  numeric-probe registration increment adds the last two capabilities:
  numeric_probe, the exact-arithmetic claim-gate face over the landed CLI
  tools/numeric_probe.py, and statement_probes, the two v2 batch
  statement-ingestion faces over the landed vacgen v2 batch flags
  tools/vacgen.py --from-statements/--from-repo; each spec likewise
  transcribed from its tool's frozen CLI contract header, the INDEX
  entries awaiting their own lane.  The vacgen-coq registration
  increment adds the last capability: vacgen_coq_generate, the Rocq-domain
  batch coverage face over the landed Coq-side sibling CLI
  tools/vacgen_coq.py (ticket 14 wave 1, the Rocq domain support; the Lean
  vacgen_generate stays for the Lean domain, dual-domain coverage; its
  spec likewise transcribed from the tool's real argparse flag face).
  The skills/experience/memory builtin read-face registration increment
  adds the last six capabilities: skills_list / skills_get / exp_list /
  exp_get / memory_list / memory_get, six in-server builtin faces (spec
  kind builtin: no backing CLI, served in-process by the shared
  dispatcher; zero network, zero writes, ungated; every payload passing
  the serve-time credential scan, a hit being the typed
  CREDENTIAL-SCAN-REFUSAL error result; the memory list face returns
  per-card frontmatter summaries only and never a body, the privacy
  boundary whose get-side counterpart is memory_get; the memory root is
  env ROCQWASH_MEMORY_ROOT, else the in-repo fixture root
  tests/fixtures/memory).

Interface.  `python3 tests/t_mcp_face.py` (rostered in tests/run_tests.sh
  as case t_mcp_face on 20261115, audit finding P0-6; the roster count is
  derived one-way from the CASES block in tests/run_tests.sh by doc_lint's
  second check).

Probes (zero network; probes 1-6 run one session in order, probe 7 is a
  separate --help invocation, probe 4h a separate child session with the
  two ROCWASH toolchain keys stripped, probes 8-9 separate allow-net
  sessions of the same child shape, and probe 13 two temp-port loopback
  HTTP child servers whose environment carries the token gate and pins
  the intake directory and the upload ledger at temporary paths):
  1  initialize -> protocolVersion echo plus serverInfo name rocqwash-mcp
  2  notifications/initialized -> no response line
  3  tools/list -> exactly the 68 expected names in registration order,
     each with a description and a closed-object inputSchema; plus the
     micro-ticket schema-face vectors over three faces (schema-only):
     exp_append carries the optional actor string
     property outside the required list (mu-1); vacgen_generate mirrors
     the full 20-flag argparse face of tools/vacgen.py one-to-one
     (mu-3); the render_events spec and its events property declare both
     accepted row shapes, rocqwash-sentinel-event/1 and rocqwash-exp/1
     (mu-4)
  4  live-call spot checks (three of the new batch, all zero network):
     4a http_backoff (no arguments; fixed --selftest) -> exit code: 0 with
        the frozen-vector pass face
     4b norm_lint {"selftest": true} -> exit code: 0 with the selftest
        final PASS line
     4c chain_graph {"ledgers": [a.json, b.json]} on two synthetic tmp
        ledgers -> exit code: 0 and a chain root in the markdown output
        (evidence for the array positional path: two array elements land
        as two positional LEDGER.json paths in one call)
     4d tree_audit {"selftest": true} -> exit code: 0 with the
        fixture-vector green face (the selftest final PASS line)
     4e axiom_sweep {"selftest": true} -> exit code: 0 with the
        fixture-vector green face (the canned offline vectors; zero
        toolchain launch)
     4f sweep_verdict {"lanes": <one synthetic tmp lane dir>, "out":
        <tmp json>} -> exit code: 0 with the GREEN verdict face (the
        v2-B audit-line judge on a temporary fixture; zero network, the
        only write is the caller-named tmp out path)
     4g numeric_probe {"selftest": true} -> exit code: 0 with the
        frozen-vector green face (the 42-vector group printing
        "[SELFTEST] numeric_probe green: 42 vector(s), 0 fail"; the
        numeric-probe registration increment's face vector; zero
        network, zero repository writes)
     4i the six builtin read faces (the skills/experience/memory
        registration increment's face vectors, all on the in-repo
        fixture/canon data, zero writes): skills_list {} -> the
        rocqwash-skills-list/1 roster with the directory cross-check;
        skills_get {"name": "coq-toy-replacement"} -> the SKILL.md full
        text; exp_list {"tag": "mcp"} -> the filtered index rows;
        exp_get {"id": "ENG-verify-blob-eol-before-rewrite"} -> the
        canon card full text; memory_list {} -> three frontmatter
        summaries with the body_face withheld (the sensitive card's
        fake credential shape must not appear - the privacy boundary);
        memory_get {"id": <clean fixture>} -> the full card text;
        memory_get {"id": <sensitive fixture>} -> isError true with the
        typed CREDENTIAL-SCAN-REFUSAL token naming the hit shapes and
        never the fake credential value; memory_get {"id": <unknown>}
        -> the fail-loud not-found face
     4h anchor_guard {"selftest": true} on a separate child session
        whose environment has ROCWASH_ROCQ and ROCWASH_COQCHK removed
        -> the honest skip face: isError true carrying "exit code: 111"
        and the "SKIP:" line (the toolchain tier unconfigured, rc 111
        honest skip deterministic on any host; the anchor-guard
        registration increment's face vector; zero network, the child
        writes only its own removed temporary directory)
  5  default deny -> tools/call net_probe returns isError true and names
     ROCQWASH_MCP_ALLOW_NET (the env is removed from the child); the
     same deny face is asserted for claim_watch (probe 5b), the net-gated
     registration increment, whose only ungated face is the offline
     selftest, and for source_fetch and release_chain (probes 5c/5d),
     the two net-gated v2-B audit-line faces, whose live faces are the
     network faces and whose offline faces stay outside the wire face
     (source_fetch's --selftest route) or behind the gate (release_chain
     probe 9)
  6  error faces -> resources/list -32601; unknown tool -32602; unknown
     argument on a new capability -32602; an array item starting with "-"
     -32602; a withheld enum choice on a command-shaped capability (the
     red_dispatch auto preset) -32602; a malformed line -32700 with id null;
     a leading-dash name and a path-separator name on the builtin
     skills_get face -32602 (the no-leading-dash law and the bare-segment
     guard both enforce on the builtin kind too)
  7  help gate -> the server's own --help invocation exits 0 with the
     argparse usage face on stdout (the "usage" anchor word and the prog
     name; locks the argparse flag gate against regression)
  8  claim_watch offline-selftest face under the gate (the face vector of
     the claim_watch registration increment, the offline-selftest face
     only): a separate session with ROCQWASH_MCP_ALLOW_NET=1 calls
     claim_watch {"offline_selftest": true} -> exit code: 0 with the
     CLAIM-WATCH-SELFTEST PASS line (canned transport, virtual clock,
     zero network; no live watch face is exercised by this suite)
  9  release_chain offline dry-run face under the gate (the face vector
     of the v2-B audit-line increment, the offline face only): a separate
     session with ROCQWASH_MCP_ALLOW_NET=1 calls release_chain
     {"issue": 7, "release_title": ..., "assets": <tmp dir>}; the call
     without the confirm fields is answered by the M-U8 elicitation
     challenge first (the outer pre-gate, the net opt-in does not skip
     it), the re-call with confirm_token = the nonce and
     confirm_identifier = the release_title value verbatim releases the
     original call -> exit code: 0 with the dry-run plan face (the
     dry_run schema default true keeps the face offline; zero network,
     "zero calls sent"; the CLI's own confirm_publish/deposit_id
     stop-gates stay in force behind the released outer gate - the
     release carries no confirm_publish, so no publish face is exercised
     by this suite)
  12 elicitation confirmation-token face (M-U8..U10): one interactive
     session calls registry_fix on a temporary fixture (empty fix plan,
     two books, minimal dry-run form) and walks the challenge - response
     law: no confirm fields -> the structured elicitationRequired
     challenge {elicitationRequired:true, challenge, identifierParam,
     message}; the immediate repeat of the same arguments -> the same
     structure with the same nonce (the repeat-challenge idempotence);
     confirm with a wrong identifier -> the typed
     ELICITATION-REFUSED-IDENTIFIER-MISMATCH error; confirm with the
     nonce and the verbatim project value -> the release (exit code: 0
     with the rocqwash-registry-fix/1 dry-run report); a second
     confirmation attempt with the consumed nonce -> the typed
     ELICITATION-REFUSED-UNKNOWN-CHALLENGE error (single use); a
     net-gated strategy face (pushci_status) called with fabricated
     confirm fields but without the ALLOW_NET opt-in keeps the default
     deny (M-U9: the confirm fields cannot bypass the net gate); the
     audit ledger at the env-pinned temporary path carries the three
     outcomes (challenge-issued / confirmed / refused-mismatch), each
     line exactly the five fact fields ts/tool/args-digest/challenge/
     outcome, pure facts and no self-verdict (M-U10)
  13 HTTP upload face (M-U11..U13): two real loopback HTTP child servers
     (each spawned with --http 0, the OS-assigned bound port read from
     the ready line; the intake directory env ROCWASH_UPLOAD_DIR
     and the ledger env ROCWASH_UPLOAD_LEDGER pinned at temporary paths,
     ROCWASH_MCP_TOKEN configured; zero network beyond 127.0.0.1, zero
     repository bytes, the roster untouched because the face adds zero
     MCP tools).  u1 the happy path: POST /upload (small JSON, class
     json, the correct sha256) with the token -> 200 {ok, path, md5,
     bytes, sha256, class}; the md5 and bytes match the payload, the
     file exists on disk under the content-addressed name carrying
     exactly the uploaded bytes, the ledger carries one pure-fact line
     {ts, class, sha256, md5, bytes, path}, and the response body never
     carries the content marker (large payloads bypass the chat
     context).  u2 sha256 declared wrong -> 400 digest-mismatch, no
     file, no ledger line.  u3 the dual-source trap: sha256 correct plus
     sha256_source a different valid digest -> 400 digest-ambiguity even
     though the declared sha256 is the correct one (fail-loud, the
     server never silently picks one source), no file, no ledger line.
     u4 class exe -> 400 policy-executable (the executable blacklist is
     checked first).  u5 class zip -> 400 policy-extension.  u6 gate
     independence: POST /upload without the token -> 401; POST /mcp
     without the token -> 401 (the standing MCP face keeps its own
     gate); POST /mcp with the token -> 200 (the MCP face is unharmed);
     GET /upload -> 405 with Allow: POST.  u7 on a second child whose
     environment pins ROCWASH_UPLOAD_MAX_BYTES=16: a payload past the
     cap (class txt, correct sha256) -> 413 policy-size

Dependencies.  Python 3 stdlib only; the server and every called CLI are
  stdlib-only; probes 4a/4b/4c/4f, probe 9 and probe 12 run selftest faces
  or temporary fixtures only; the elicitation audit ledger is env-pinned
  at a temporary file (ROCWASH_ELICITATION_LOG, M-U10) so no repository
  byte is written; probe 13's two HTTP children serve loopback ports only
  and pin the intake directory, the upload ledger, and the token at
  temporary values, so a suite run writes zero repository bytes; zero
  network beyond 127.0.0.1.

Evidence.  Every probe asserts a first-hand response line from the child
  server on this machine; nothing is inferred from source reading.

Exit-codes.  0 = all probes pass; 1 = any probe red (fail-loud, the red
  probe is printed; no silent downgrade).
"""
import base64
import hashlib
import http.client
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = os.path.join(REPO, "tools", "mcp_server.py")

EXPECTED_TOOLS = [
    # RQW08 legacy 8 (integration order)
    "sentinel_status", "net_probe", "baselinediff", "ci_triage",
    "vacgen_generate", "exp_append", "pushci_status", "capability_index",
    # RQW13 batch-1 zero-network 13 (expansion-ticket order)
    "chain_graph", "doc_lint", "ledger_sync", "netname_normalize",
    "norm_lint", "render_events", "select_audit", "registry_audit",
    "registry_fix", "registry_regen", "registry_union", "abl1_4b_compile",
    "http_backoff",
    # the engine-body ticket's batch (3, graduated from the lane-8
    # draft docs/drafts/mcp-tool-specs-engine-body.md by the integration agent)
    "ai_flavor_detect", "jargon_plan", "i18n_pipeline_dryrun",
    # the symbiosis ticket's one read-only capability (spec section 1.1:
    # a capability_index-style file face over docs/symbiosis_sop.md; its
    # INDEX entry line lands with the integration increment)
    "symbiosis_status",
    # the MCP roster-expansion work stream 1 (the M1 ticket's six read/plan
    # faces:
    # termbase/verdict_diff/learning_feedback/b_gate_audit read,
    # evolution_dashboard/gap_cluster plan; each spec transcribed from its
    # docs/CAPABILITY-INDEX.md section 2 entry line)
    "termbase", "verdict_diff", "learning_feedback", "b_gate_audit",
    "evolution_dashboard", "gap_cluster",
    # the MCP roster-expansion work stream 2 (the M2 ticket's eleven
    # read/plan/partial faces, survey table 2 rows 7-17: repair_weekly /
    # roster_resync / scheduler_lite plan, axiom_guard read,
    # symbiosis_bus_export / uplink_verify / i18n_translate_handoff /
    # i18n_verify / red_dispatch_report / ai_flavor_apply_plan /
    # row_render_check partial; the three http provider legs stay
    # unregistered, and the apply, import, intake, ingest, and auto-tier
    # faces stay CLI-side per the plan-first layer law; each spec
    # transcribed from its docs/CAPABILITY-INDEX.md section 2 entry line)
    "repair_weekly", "roster_resync", "scheduler_lite", "axiom_guard",
    "symbiosis_bus_export", "uplink_verify", "i18n_translate_handoff",
    "i18n_verify", "red_dispatch_report", "ai_flavor_apply_plan",
    "row_render_check",
    # the tree_audit registration increment (one read-only audit face over
    # the landed census CLI tools/tree_audit.py)
    "tree_audit",
    # the axiom_sweep registration increment (one read/plan face over the
    # landed Lean axiom-closure classifier tools/lean_axiom_sweep.py)
    "axiom_sweep",
    # the claim_watch registration increment (ticket 13 rocqwash side: the
    # net-gated live watch face over the landed native resident watch CLI
    # tools/claim_watch.py; default deny, the offline selftest face is the
    # only ungated face)
    "claim_watch",
    # the v2-B audit-line registration increment (three faces over the
    # landed audit-line CLIs: source_fetch, the net-gated pinned
    # dual-source trap-sniffing fetch face; sweep_verdict, the
    # zero-network mechanical verdict judge; release_chain, the
    # net-gated release chain face whose schema carries dry_run default
    # true and whose confirm_publish description warns it is the publish
    # stop-gate key; each spec transcribed from its tool's own frozen
    # CLI contract header, the INDEX entries awaiting their own lane)
    "source_fetch", "sweep_verdict", "release_chain",
    # the numeric-probe registration increment (two faces over the landed
    # claim-gate CLI tools/numeric_probe.py --claim/--out/--selftest and
    # the landed vacgen v2 batch flags tools/vacgen.py
    # --from-statements/--from-repo; both zero-network and ungated; each
    # spec transcribed from its tool's own frozen CLI contract header,
    # the INDEX entries awaiting their own lane)
    "numeric_probe", "statement_probes",
    # the vacgen-coq registration increment (ticket 14 wave 1, the Rocq
    # domain support: one zero-network batch coverage face over the landed
    # Coq-side sibling CLI tools/vacgen_coq.py; the Lean vacgen_generate
    # stays for the Lean domain, dual-domain coverage)
    "vacgen_coq_generate",
    # the R2-122 formal-audit trust-face registration increment of four
    # (wiring existing differentiated CLIs, zero new tool code:
    # attest_join = tools/attest_join.py join-table face, frozen8 =
    # certify/frozen8.py exposure-list gate carrying only --selftest/
    # --ledger with every write and network leg withheld, verify_vo =
    # verify/verify_vo.py four-piece green-verdict check with
    # --require-fresh withheld, gate4_comment_guard =
    # verify/gate4_comment_guard.py scan face with the ledger-emit
    # write faces withheld; registration order as listed)
    "attest_join", "frozen8", "verify_vo", "gate4_comment_guard",
    # the R2-129 anchor-guard registration increment (one exposure-list
    # gate face over the landed anchor/certificate guard CLI
    # tools/anchor_guard.py: the read-only standalone --selftest vector
    # suite only; the guard run itself (--repo/--manifest), its --out
    # report write, its --keep workdir retention, and every rocq/coqchk
    # toolchain leg stay CLI-side - no such token can be formed from the
    # exposed argument set)
    "anchor_guard",
    # the capability-ratchet registration increment (one read/plan face
    # over the landed nine-metric capability ratchet CLI
    # tools/capability_ratchet.py, schema rocqwash-capability-ratchet/1:
    # measure (with the --json single-object print), gate --baseline (the
    # blocking below-baseline wall; no suite or workflow call site is
    # registered for it yet), and compare --ledger (the
    # hash-chain anti-tamper equality check) plus the read-only standalone
    # --selftest vector face; the ledger --append face and the --from-sha
    # window override stay CLI-side per the ledger-append-face layer law -
    # no such token can be formed from the exposed argument set)
    "capability_ratchet",
    # the repo-sync registration increment (one read-only local-git
    # staleness face over the landed tools/repo_sync_status.py: the
    # ahead/behind offset of the working HEAD against the last fetched
    # refs/remotes/origin/main, with head_sha, tag, origin_sha, and the
    # up_to_date verdict, every field a {value, basis} pair; zero
    # network, the unmeasurable faces are exit 9 with the reason; the
    # server-side --require-fresh flag and the initialize repository
    # block hang their contracts on this measurement)
    "repo_sync_status",
    # the skills/experience/memory builtin read-face registration
    # increment (six in-server builtin faces, spec kind builtin: no
    # backing CLI, served in-process by the shared dispatcher; zero
    # network, zero writes, ungated; every payload passing the
    # serve-time credential scan, a hit the typed
    # CREDENTIAL-SCAN-REFUSAL error result; memory_list returns
    # frontmatter summaries only, the privacy boundary; memory root =
    # env ROCQWASH_MEMORY_ROOT, else tests/fixtures/memory;
    # registration order as listed)
    "skills_list", "skills_get", "exp_list", "exp_get",
    "memory_list", "memory_get",
    # the M-U async-task registration increment (four in-server faces of
    # spec kind task, registration order as listed: tasks_create /
    # tasks_status / tasks_cancel / tasks_result -- no backing CLI, the
    # slow-lane admission family served in-process by the shared
    # dispatcher over a bounded worker queue; the four named lanes
    # ratchet_measure / meta_selftests / run_tests / vacgen_batch plus
    # the generic lane over registered tools/ CLI faces; bounded queue
    # cap 4 with the typed TASK-QUEUE-FULL refusal, duplicate-lane
    # debounce with TASK-LANE-BUSY, whole-tree cancel (Windows taskkill
    # /T /F, POSIX killpg), 1800s default timeout landing failed with
    # the reason naming timeout, artifact log binding with md5 taken at
    # finalize, and the verdict law PASS only for done with rc 0 -- a
    # failed finish is FAIL and never a false PASS, the never-started /
    # cancelled states are NOT-RUN, never mixed with failed)
    "tasks_create", "tasks_status", "tasks_cancel", "tasks_result",
]

# Frozen micro-ticket vector (mu-3): the full argparse flag face of
# tools/vacgen.py in argparse declaration order; the vacgen_generate
# schema properties must match this list one-to-one (the schema was
# expanded from the previous 11-flag subset; a roster change would
# re-freeze EXPECTED_TOOLS, a vacgen flag change re-freezes this list).
EXPECTED_VACGEN_ARGS = [
    "input", "out", "toolchain", "snapshot", "audit_id", "name",
    "worktree", "lake", "guard", "core", "force", "taxonomy",
    "preflight_all", "census", "root", "cluster_table", "report",
    "exp_draft", "verify_anchors", "mathlib", "allow_bare_type_limb",
]

# Frozen tree_audit vector: the full argparse flag face of
# tools/tree_audit.py in argparse declaration order (--root, --json,
# --selftest, main()); the tree_audit schema properties must match this
# list one-to-one, exactly the EXPECTED_VACGEN_ARGS discipline.
EXPECTED_TREE_AUDIT_ARGS = ["root", "json_out", "selftest"]

# Frozen axiom_sweep vector: the full argparse flag face of
# tools/lean_axiom_sweep.py (root, json, allow_axiom, selftest, timeout,
# snapshot, baseline, toolchain_doctor) in the registration contract's
# arg_map order; the axiom_sweep schema properties must match this list
# one-to-one, exactly the EXPECTED_TREE_AUDIT_ARGS discipline (the
# contract order differs from the argparse declaration order by the last
# flags; the closure-snapshot increment appended snapshot/baseline, the
# beyond-platform closure-evolution audit face, and the toolchain-pin
# increment appended toolchain_doctor, the standalone diagnostic face
# over the pin resolution chain, exit 0 always).
EXPECTED_AXIOM_SWEEP_ARGS = ["root", "json_out", "allow_axiom", "selftest",
                             "timeout", "snapshot", "baseline",
                             "toolchain_doctor"]

# Frozen claim_watch vector: the full argparse flag face of
# tools/claim_watch.py (config, round_label, ledger, actor,
# offline_selftest) in the registration contract's arg_map order; the
# claim_watch schema properties must match this list one-to-one, exactly
# the EXPECTED_AXIOM_SWEEP_ARGS discipline.
EXPECTED_CLAIM_WATCH_ARGS = ["config", "round_label", "ledger", "actor",
                             "offline_selftest"]

# Frozen source_fetch vector: the full argparse flag face of
# tools/source_fetch.py (url, sha256, sha256_source, mirror, trap_sniff,
# out, timeout, retries, backoff_base) in argparse declaration order;
# the source_fetch schema properties must match this list one-to-one,
# exactly the EXPECTED_CLAIM_WATCH_ARGS discipline (the tool's --selftest
# route is pre-argparse, so it is not an argparse flag and stays out of
# the vector).
EXPECTED_SOURCE_FETCH_ARGS = [
    "url", "sha256", "sha256_source", "mirror", "trap_sniff", "out",
    "timeout", "retries", "backoff_base",
]

# Frozen sweep_verdict vector: the full argparse flag face of
# tools/sweep_verdict.py (lanes, expected_red, out) in argparse
# declaration order; the sweep_verdict schema properties must match this
# list one-to-one, exactly the EXPECTED_CLAIM_WATCH_ARGS discipline (the
# tool's --selftest route is pre-argparse, so it is not an argparse flag
# and stays out of the vector).
EXPECTED_SWEEP_VERDICT_ARGS = ["lanes", "expected_red", "out"]

# Frozen release_chain vector: the full argparse flag face of
# tools/release_chain.py (issue, release_title, assets, zenodo_metadata,
# confirm_publish, dry_run, repo, stage, release_id, deposit_id,
# timeout) in argparse declaration order; the release_chain schema
# properties must match this list one-to-one, exactly the
# EXPECTED_CLAIM_WATCH_ARGS discipline (the tool's --selftest route is
# pre-argparse, so it is not an argparse flag and stays out of the
# vector; deposit_id rides as a string, the CLI declares no int type).
EXPECTED_RELEASE_CHAIN_ARGS = [
    "issue", "release_title", "assets", "zenodo_metadata",
    "confirm_publish", "dry_run", "repo", "stage", "release_id",
    "deposit_id", "timeout",
]

# Frozen numeric_probe vector: the full argparse flag face of
# tools/numeric_probe.py (claim, out, selftest) in argparse declaration
# order; the numeric_probe schema properties must match this list
# one-to-one, exactly the EXPECTED_RELEASE_CHAIN_ARGS discipline.
EXPECTED_NUMERIC_PROBE_ARGS = ["claim", "out", "selftest"]

# Frozen statement_probes vector: the registered arg_map covers exactly
# the two real argparse batch flags of tools/vacgen.py (from_statements,
# from_repo); the v1-face flags and the tool's own --selftest stay
# outside this face, so the schema properties must match this list
# one-to-one, exactly the EXPECTED_NUMERIC_PROBE_ARGS discipline.
EXPECTED_STATEMENT_PROBES_ARGS = ["from_statements", "from_repo"]

# Frozen vacgen_coq_generate vector: the full argparse flag face of
# tools/vacgen_coq.py (from_v, taxonomy, out, limit, selftest) in
# argparse declaration order; the vacgen_coq_generate schema properties
# must match this list one-to-one, exactly the
# EXPECTED_STATEMENT_PROBES_ARGS discipline (the tool's --selftest is a
# real argparse store_true flag here, unlike the pre-argparse selftest
# routes, so it belongs to this face; ticket 14 wave 1).
EXPECTED_VACGEN_COQ_ARGS = ["from_v", "taxonomy", "out", "limit", "selftest"]

# Frozen repo_sync_status vector: the full argparse flag face of
# tools/repo_sync_status.py (repo, json, selftest) in argparse declaration
# order; the repo_sync_status schema properties must match this list
# one-to-one, exactly the EXPECTED_VACGEN_COQ_ARGS discipline (the tool's
# --selftest is a pre-argparse route that shares the flag name, so it
# stays in this face; the repo-sync registration increment).
EXPECTED_REPO_SYNC_STATUS_ARGS = ["repo", "json", "selftest"]

# Frozen builtin read-face vectors (the skills/experience/memory
# registration increment): the wire parameter face of each new builtin
# face, one-to-one against its schema properties, exactly the
# EXPECTED_REPO_SYNC_STATUS_ARGS discipline (a builtin face declares no
# CLI argv mapping, so the vector pins the params tuple instead; the two
# list faces carry the empty parameter face).
EXPECTED_SKILLS_LIST_ARGS = []
EXPECTED_SKILLS_GET_ARGS = ["name"]
EXPECTED_EXP_LIST_ARGS = ["tag", "type"]
EXPECTED_EXP_GET_ARGS = ["id"]
EXPECTED_MEMORY_LIST_ARGS = []
EXPECTED_MEMORY_GET_ARGS = ["id"]

# Frozen task-face vectors (the M-U async-task registration increment):
# the wire parameter face of each task face, one-to-one against its
# schema properties, exactly the EXPECTED_MEMORY_GET_ARGS discipline (a
# task face declares no CLI argv mapping, so the vector pins the params
# tuple instead; the create face carries the closed lane enum).
EXPECTED_TASKS_CREATE_ARGS = ["lane", "tool", "args"]
EXPECTED_TASKS_STATUS_ARGS = ["taskId"]
EXPECTED_TASKS_CANCEL_ARGS = ["taskId"]
EXPECTED_TASKS_RESULT_ARGS = ["taskId"]
EXPECTED_TASKS_LANES = [
    "ratchet_measure", "meta_selftests", "run_tests", "vacgen_batch",
    "generic",
]
# The typed guard-refusal tokens of the task faces (the suite asserts the
# token in the -32602 message, the code in the probe group).
TASK_TOKENS = [
    "TASK-LANE-UNKNOWN", "TASK-LANE-BUSY", "TASK-QUEUE-FULL",
    "TASK-TOOL-CONFLICT", "TASK-ARGS-CONFLICT", "TASK-ARGS-FLAG",
    "TASK-ARGS-EMPTY", "TASK-TOOL-UNKNOWN", "TASK-NET-GATED",
    "TASK-UNKNOWN-ID", "TASK-NOT-CANCELLABLE", "TASK-NOT-TERMINAL",
]
TASKS_TIMEOUT_ENV = "ROCQWASH_MCP_TASKS_TIMEOUT"

# The memory fixture ids minted for this suite (tests/fixtures/memory/;
# the third card is the negative vector: its body carries fake
# credential-shaped strings and its memory_get call must land the typed
# refusal without the fake value reaching the wire).
MEMORY_FIXTURE_IDS = [
    "mcp-face-clean-project", "mcp-face-clean-insight",
    "mcp-face-sensitive-fixture",
]
MEMORY_FIXTURE_SENSITIVE_ID = "mcp-face-sensitive-fixture"
MEMORY_FIXTURE_CLEAN_ID = "mcp-face-clean-project"
# The fake credential value minted inside the sensitive fixture card; the
# refusal face must never carry it (this literal is fixture text, not a
# credential).
MEMORY_FIXTURE_FAKE_VALUE = "FIXTURE0000000000000000000000000000"


_ELICITATION_LOG_PATH = None  # pinned by main() once the tmp root exists


def _child_env():
    """Child environment shared by every server invocation.  The M-U10
    audit ledger rides the temporary file pin (ROCQWASH_ELICITATION_LOG)
    so an elicitation event can never land in the real docs/ tree during
    a suite run."""
    env = dict(os.environ)
    env["ROCQWASH_HOME"] = REPO
    env.pop("ROCQWASH_MCP_ALLOW_NET", None)  # probe 5 exercises default deny
    if _ELICITATION_LOG_PATH:
        env["ROCQWASH_ELICITATION_LOG"] = _ELICITATION_LOG_PATH
    else:
        env.pop("ROCQWASH_ELICITATION_LOG", None)
    return env


def _session(requests):
    """Run one stdio session; requests are dicts or raw (malformed) strings."""
    env = _child_env()
    payload = "".join(
        (r if isinstance(r, str) else json.dumps(r)) + "\n" for r in requests
    )
    proc = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", "-B", SERVER],
        input=payload.encode("utf-8"),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        cwd=REPO, env=env, timeout=120,
    )
    lines = []
    for raw in proc.stdout.decode("utf-8", errors="replace").splitlines():
        raw = raw.strip()
        if raw:
            lines.append(json.loads(raw))
    return proc.returncode, lines, proc.stderr.decode("utf-8", errors="replace")


def _interactive_session(env, timeout_s=180):
    """One live stdio server session held open across requests (the tasks
    probe shape): the task registry lives in the server process, so the
    create -> poll -> result walk must stay inside one session.  Returns
    (proc, call); call(request, deadline_s) writes one JSON-RPC line and
    reads until the matching response line arrives."""
    proc = subprocess.Popen(
        [sys.executable, "-I", "-X", "utf8", "-B", SERVER],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        cwd=REPO, env=env,
    )
    lines = queue.Queue()

    def _pump():
        try:
            for raw in iter(proc.stdout.readline, b""):
                lines.put(raw)
        finally:
            lines.put(None)

    threading.Thread(target=_pump, daemon=True).start()

    def call(request, deadline_s=90):
        proc.stdin.write((json.dumps(request) + "\n").encode("utf-8"))
        proc.stdin.flush()
        if "id" not in request:
            # A JSON-RPC notification gets no response line; the write is
            # the whole call (the server consumes it silently).
            return None
        end = time.time() + deadline_s
        while True:
            left = end - time.time()
            if left <= 0:
                raise TimeoutError(
                    "no response for id %r within %ss" % (request.get("id"), deadline_s))
            raw = lines.get(timeout=left)
            if raw is None:
                raise RuntimeError("server stdout closed before the response")
            line = json.loads(raw.decode("utf-8", errors="replace"))
            if line.get("id") == request.get("id") \
                    and ("result" in line or "error" in line):
                return line

    return proc, call


def _json_text(line):
    """Parse the single-line JSON body of a task-face text result; returns
    None when the result is missing, an error envelope, or not JSON."""
    try:
        if line is None or line.get("result", {}).get("isError"):
            return None
        return json.loads(_result_text(line))
    except ValueError:
        return None


def _by_id(lines, msg_id):
    for line in lines:
        if line.get("id") == msg_id and ("result" in line or "error" in line):
            return line
    return None


def _result_text(line):
    try:
        return line["result"]["content"][0]["text"]
    except (KeyError, IndexError, TypeError):
        return ""


def _make_ledgers(tmp):
    """Two synthetic ledgers in the W13 shape (chain_graph selftest shape)."""
    la = {"LibX": {"file": "LibX", "rc": 0, "red": ""},
          "B1": {"file": "B1", "rc": 1,
                 "red": "Error: Unable to locate library | LibX"}}
    lb = {"B2": {"file": "B2", "rc": 0, "red": ""},
          "D1": {"file": "D1", "rc": 1,
                 "red": "Error: Unable to locate library | LibX"}}
    fa = os.path.join(tmp, "ledgerA.json")
    fb = os.path.join(tmp, "ledgerB.json")
    with open(fa, "w", encoding="utf-8") as h:
        json.dump(la, h)
    with open(fb, "w", encoding="utf-8") as h:
        json.dump(lb, h)
    return fa, fb, os.path.join(tmp, "graph.json"), os.path.join(tmp, "top.md")


def main():
    global _ELICITATION_LOG_PATH
    fails = []
    tmp = tempfile.mkdtemp(prefix="t_mcp_face_")
    _ELICITATION_LOG_PATH = os.path.join(tmp, "elicitations.jsonl")
    try:
        fa, fb, jf, mf = _make_ledgers(tmp)
        # synthetic offline fixtures for the v2-B audit-line probes: one
        # clean sweep_verdict lane (probe 4f) and one one-file release
        # assets dir (probe 9's dry-run plan inputs)
        lanes_dir = os.path.join(tmp, "lanes")
        os.mkdir(lanes_dir)
        with open(os.path.join(lanes_dir, "lane-1.tsv"), "w",
                  encoding="utf-8", newline="\n") as h:
            h.write("idx\tprobe\tstatus\tnote\n7\twitness\tok\tclean\n")
        sv_out = os.path.join(tmp, "sweep-verdict.json")
        rc_assets = os.path.join(tmp, "rc-assets")
        os.mkdir(rc_assets)
        with open(os.path.join(rc_assets, "receipt.md"), "wb") as h:
            h.write(b"# fixture receipt\n")
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "t_mcp_face"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "http_backoff", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
             "params": {"name": "norm_lint",
                        "arguments": {"selftest": True}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call",
             "params": {"name": "chain_graph",
                        "arguments": {"ledgers": [fa, fb],
                                      "json_out": jf, "md_out": mf}}},
            {"jsonrpc": "2.0", "id": 6, "method": "tools/call",
             "params": {"name": "net_probe", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 7, "method": "resources/list"},
            {"jsonrpc": "2.0", "id": 8, "method": "tools/call",
             "params": {"name": "no_such_tool", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 9, "method": "tools/call",
             "params": {"name": "chain_graph",
                        "arguments": {"ledgers": [fa], "bogus": True}}},
            {"jsonrpc": "2.0", "id": 10, "method": "tools/call",
             "params": {"name": "chain_graph",
                        "arguments": {"ledgers": ["-x"]}}},
            {"jsonrpc": "2.0", "id": 11, "method": "tools/call",
             "params": {"name": "red_dispatch_report",
                        "arguments": {"preset": "auto"}}},
            {"jsonrpc": "2.0", "id": 12, "method": "tools/call",
             "params": {"name": "tree_audit",
                        "arguments": {"selftest": True}}},
            {"jsonrpc": "2.0", "id": 13, "method": "tools/call",
             "params": {"name": "axiom_sweep",
                        "arguments": {"selftest": True}}},
            {"jsonrpc": "2.0", "id": 14, "method": "tools/call",
             "params": {"name": "claim_watch", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 15, "method": "tools/call",
             "params": {"name": "sweep_verdict",
                        "arguments": {"lanes": lanes_dir,
                                      "out": sv_out}}},
            {"jsonrpc": "2.0", "id": 16, "method": "tools/call",
             "params": {"name": "source_fetch", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 17, "method": "tools/call",
             "params": {"name": "release_chain", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 18, "method": "tools/call",
             "params": {"name": "numeric_probe",
                        "arguments": {"selftest": True}}},
            {"jsonrpc": "2.0", "id": 19, "method": "tools/call",
             "params": {"name": "skills_list", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 20, "method": "tools/call",
             "params": {"name": "skills_get",
                        "arguments": {"name": "coq-toy-replacement"}}},
            {"jsonrpc": "2.0", "id": 21, "method": "tools/call",
             "params": {"name": "exp_list",
                        "arguments": {"tag": "mcp"}}},
            {"jsonrpc": "2.0", "id": 22, "method": "tools/call",
             "params": {"name": "exp_get",
                        "arguments": {"id": "ENG-verify-blob-eol-before-rewrite"}}},
            {"jsonrpc": "2.0", "id": 23, "method": "tools/call",
             "params": {"name": "memory_list", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 24, "method": "tools/call",
             "params": {"name": "memory_get",
                        "arguments": {"id": MEMORY_FIXTURE_CLEAN_ID}}},
            {"jsonrpc": "2.0", "id": 25, "method": "tools/call",
             "params": {"name": "memory_get",
                        "arguments": {"id": MEMORY_FIXTURE_SENSITIVE_ID}}},
            {"jsonrpc": "2.0", "id": 26, "method": "tools/call",
             "params": {"name": "memory_get",
                        "arguments": {"id": "mcp-face-no-such-card"}}},
            {"jsonrpc": "2.0", "id": 27, "method": "tools/call",
             "params": {"name": "skills_get",
                        "arguments": {"name": "-x"}}},
            {"jsonrpc": "2.0", "id": 28, "method": "tools/call",
             "params": {"name": "skills_get",
                        "arguments": {"name": "no/slash/name"}}},
            "this line is not json",
        ]
        rc, lines, err = _session(requests)

        # Probe 1: initialize
        init = _by_id(lines, 1)
        info = (init or {}).get("result", {}).get("serverInfo", {})
        if not init or "result" not in init:
            fails.append("probe1 initialize should return a result")
        elif info.get("name") != "rocqwash-mcp":
            fails.append("probe1 serverInfo.name should be rocqwash-mcp, "
                         "got %r" % (info.get("name"),))
        elif not init["result"].get("protocolVersion"):
            fails.append("probe1 protocolVersion echo missing")
        else:
            # the repository version block (the repo-sync registration
            # increment): four measured fields, each a {value, basis}
            # pair; the values depend on the serving checkout, the shape
            # does not.
            repo_block = info.get("repository")
            if not isinstance(repo_block, dict) or sorted(repo_block.keys()) != \
                    ["census_count", "head_sha", "selftest_digest", "tag"]:
                fails.append("probe1 serverInfo.repository should carry "
                             "head_sha, tag, census_count, selftest_digest, "
                             "got %r" % (sorted(repo_block.keys())
                                         if isinstance(repo_block, dict)
                                         else repo_block,))
            else:
                for key in repo_block:
                    pair = repo_block[key]
                    if not isinstance(pair, dict) or "value" not in pair \
                            or "basis" not in pair:
                        fails.append("probe1 repository.%s should be a "
                                     "{value, basis} pair, got %r"
                                     % (key, pair,))
                        break

        # Probe 2: the notification gets no response line
        responses = [l for l in lines if "id" in l or "error" in l]
        if any(l.get("id") is None and l.get("error", {}).get("code")
               not in (None, -32700) for l in lines):
            fails.append("probe2 unexpected response for the notification")
        for l in lines:
            if l.get("method") == "notifications/initialized":
                fails.append("probe2 notification echoed back")

        # Probe 3: tools/list carries exactly the expected names in
        # registration order (the count is the EXPECTED_TOOLS data, never a
        # frozen literal)
        listing = _by_id(lines, 2)
        tools = (listing or {}).get("result", {}).get("tools", [])
        names = [t.get("name") for t in tools]
        if names != EXPECTED_TOOLS:
            fails.append("probe3 tools/list face drift\nexpected=%r\nactual=%r"
                         % (EXPECTED_TOOLS, names))
        for t in tools:
            if not t.get("description"):
                fails.append("probe3 %s missing description" % t.get("name"))
            schema = t.get("inputSchema")
            if not isinstance(schema, dict) or schema.get("type") != "object" \
                    or schema.get("additionalProperties") is not False:
                fails.append("probe3 %s inputSchema not a closed object"
                             % t.get("name"))

        # Probe 3b: micro-ticket schema-face vectors (schema-only).
        by_name = {t.get("name"): t for t in tools}
        exp_spec = by_name.get("exp_append") or {}
        exp_schema = exp_spec.get("inputSchema") or {}
        exp_props = exp_schema.get("properties") or {}
        if exp_props.get("actor", {}).get("type") != "string":
            fails.append("probe3b exp_append actor should be a first-class "
                         "string property (mu-1)")
        if "actor" in (exp_schema.get("required") or []):
            fails.append("probe3b exp_append actor must stay optional "
                         "(empty default, mu-1)")
        vac_props = list((by_name.get("vacgen_generate") or {})
                         .get("inputSchema", {}).get("properties") or {})
        if vac_props != EXPECTED_VACGEN_ARGS:
            fails.append("probe3b vacgen_generate schema flags must match the "
                         "argparse face one-to-one (mu-3)\nexpected=%r\nactual=%r"
                         % (EXPECTED_VACGEN_ARGS, vac_props))
        re_spec = by_name.get("render_events") or {}
        re_events_desc = ((re_spec.get("inputSchema") or {})
                          .get("properties", {}).get("events", {})
                          .get("description", ""))
        if "rocqwash-sentinel-event/1" not in re_events_desc \
                or "rocqwash-exp/1" not in re_events_desc:
            fails.append("probe3b render_events events description should "
                         "declare both accepted shapes, sentinel-event/1 "
                         "and exp/1 (mu-4)")
        if "rocqwash-sentinel-event/1" not in re_spec.get("description", "") \
                or "rocqwash-exp/1" not in re_spec.get("description", ""):
            fails.append("probe3b render_events spec description should "
                         "declare both accepted shapes, sentinel-event/1 "
                         "and exp/1 (mu-4)")

        # Probe 3c: tree_audit schema-face vectors (schema shape mirrors the
        # tool's real argparse flag face one-to-one; the spec description
        # declares the basis annotations and the top-level scan_face field).
        ta_spec = by_name.get("tree_audit") or {}
        ta_props = list((ta_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if ta_props != EXPECTED_TREE_AUDIT_ARGS:
            fails.append("probe3c tree_audit schema flags must match the "
                         "argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_TREE_AUDIT_ARGS, ta_props))
        if "root" in ((ta_spec.get("inputSchema") or {}).get("required")
                      or []):
            fails.append("probe3c tree_audit root must stay optional (the "
                         "tool usage-errors rc 2 without --root; --selftest "
                         "runs without it)")
        ta_desc = ta_spec.get("description") or ""
        if "basis" not in ta_desc or "scan_face" not in ta_desc:
            fails.append("probe3c tree_audit description should declare the "
                         "per-field {value, basis} annotations and the "
                         "top-level scan_face field")

        # Probe 3v: repo_sync_status schema-face vectors (schema shape
        # mirrors the tool's real argparse flag face one-to-one; the spec
        # description declares the {value, basis} field annotations, the
        # zero-network fetched-ref posture, and the schema name; the
        # repo-sync registration increment).
        rs_spec = by_name.get("repo_sync_status") or {}
        rs_props = list((rs_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if rs_props != EXPECTED_REPO_SYNC_STATUS_ARGS:
            fails.append("probe3v repo_sync_status schema flags must match "
                         "the argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_REPO_SYNC_STATUS_ARGS, rs_props))
        rs_desc = rs_spec.get("description") or ""
        if "rocqwash-repo-sync-status/1" not in rs_desc or "basis" not in rs_desc:
            fails.append("probe3v repo_sync_status description should declare "
                         "the schema name and the per-field {value, basis} "
                         "annotations")

        # Probe 3d: axiom_sweep schema-face vectors (schema shape mirrors
        # the tool's real argparse flag face one-to-one; the spec
        # description declares the five-class classifier face and the
        # rc-112 toolchain gate; the closure-snapshot increment adds the
        # snapshot/baseline properties, whose descriptions name the
        # rocqwash-axiom-closure-snapshot/1 schema and the beyond-platform
        # closure-evolution audit rationale).
        as_spec = by_name.get("axiom_sweep") or {}
        as_props = list((as_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if as_props != EXPECTED_AXIOM_SWEEP_ARGS:
            fails.append("probe3d axiom_sweep schema flags must match the "
                         "argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_AXIOM_SWEEP_ARGS, as_props))
        if "root" in ((as_spec.get("inputSchema") or {}).get("required")
                      or []):
            fails.append("probe3d axiom_sweep root must stay optional (the "
                         "tool usage-errors rc 2 without --root; --selftest "
                         "runs without it)")
        as_desc = as_spec.get("description") or ""
        for token in ("BENIGN-STANDARD", "SORRY-ALARM", "CUSTOM-AXIOM-ALARM",
                      "UNPARSED", "112"):
            if token not in as_desc:
                fails.append("probe3d axiom_sweep description should name "
                             "the classification face token %s" % token)
        as_snap = ((as_spec.get("inputSchema") or {})
                   .get("properties", {}).get("snapshot") or {})
        if "rocqwash-axiom-closure-snapshot/1" \
                not in as_snap.get("description", "") \
                or "closure evolution" not in as_snap.get("description", "") \
                or "byte-identical" not in as_snap.get("description", ""):
            fails.append("probe3d axiom_sweep snapshot description should "
                         "name the rocqwash-axiom-closure-snapshot/1 "
                         "schema, the determinism face and the "
                         "beyond-platform closure-evolution rationale")
        as_base = ((as_spec.get("inputSchema") or {})
                   .get("properties", {}).get("baseline") or {})
        if "closure_diff" not in as_base.get("description", "") \
                or "diff_alarm" not in as_base.get("description", "") \
                or "NEW-DEPENDENCY" not in as_base.get("description", "") \
                or "closure evolution" not in as_base.get("description", ""):
            fails.append("probe3d axiom_sweep baseline description should "
                         "name the closure_diff block, diff_alarm, "
                         "NEW-DEPENDENCY and the beyond-platform "
                         "closure-evolution rationale")
        for token in ("closure evolution", "closure_diff", "diff_alarm",
                      "rocqwash-axiom-closure-snapshot/1"):
            if token not in as_desc:
                fails.append("probe3d axiom_sweep spec description should "
                             "name the closure-evolution token %s" % token)
        # the toolchain-pin increment: the toolchain_doctor property is
        # the standalone diagnostic face over the pin resolution chain
        as_doc = ((as_spec.get("inputSchema") or {})
                  .get("properties", {}).get("toolchain_doctor") or {})
        for token in ("rocqwash-toolchain-doctor/1", "exit 0", "--root",
                      "elan toolchain install", "{value, basis}"):
            if token not in as_doc.get("description", ""):
                fails.append("probe3d axiom_sweep toolchain_doctor "
                             "description should name the doctor-face "
                             "token %s" % token)
        for token in ("lean-toolchain pin", "pin/target_pin/match",
                      "elan toolchain install", "112"):
            if token not in as_desc:
                fails.append("probe3d axiom_sweep spec description should "
                             "name the pin-gate token %s" % token)

        # Probe 3e: claim_watch schema-face vectors (schema shape mirrors
        # the tool's real argparse flag face one-to-one; the spec
        # description declares the default-deny net gate and the
        # offline-selftest face, the ticket 13 registration increment).
        cw_spec = by_name.get("claim_watch") or {}
        cw_props = list((cw_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if cw_props != EXPECTED_CLAIM_WATCH_ARGS:
            fails.append("probe3e claim_watch schema flags must match the "
                         "argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_CLAIM_WATCH_ARGS, cw_props))
        if "config" in ((cw_spec.get("inputSchema") or {}).get("required")
                        or []):
            fails.append("probe3e claim_watch config must stay optional "
                         "(the live face usage-errors rc 9 without it; "
                         "--offline-selftest runs without it)")
        cw_desc = cw_spec.get("description") or ""
        for token in ("ROCQWASH_MCP_ALLOW_NET", "offline", "append-only",
                      "verbatim", "unverifiable"):
            if token not in cw_desc:
                fails.append("probe3e claim_watch description should name "
                             "the contract token %s" % token)

        # Probe 3f: the v2-B audit-line schema-face vectors (each schema
        # shape mirrors its tool's real argparse flag face one-to-one;
        # the release_chain schema carries dry_run default true and the
        # confirm_publish description warning that it is the publish
        # stop-gate key; stage pins its four gated layers in the enum).
        sf_spec = by_name.get("source_fetch") or {}
        sf_props = list((sf_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if sf_props != EXPECTED_SOURCE_FETCH_ARGS:
            fails.append("probe3f source_fetch schema flags must match the "
                         "argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_SOURCE_FETCH_ARGS, sf_props))
        sv_spec = by_name.get("sweep_verdict") or {}
        sv_props = list((sv_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if sv_props != EXPECTED_SWEEP_VERDICT_ARGS:
            fails.append("probe3f sweep_verdict schema flags must match the "
                         "argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_SWEEP_VERDICT_ARGS, sv_props))
        rc_spec = by_name.get("release_chain") or {}
        rc_schema = rc_spec.get("inputSchema") or {}
        rc_props = list(rc_schema.get("properties") or {})
        if rc_props != EXPECTED_RELEASE_CHAIN_ARGS:
            fails.append("probe3f release_chain schema flags must match the "
                         "argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_RELEASE_CHAIN_ARGS, rc_props))
        rc_dry = (rc_schema.get("properties") or {}).get("dry_run") or {}
        if rc_dry.get("default") is not True:
            fails.append("probe3f release_chain dry_run should carry the "
                         "schema default true (the default face is the "
                         "offline dry-run plan)")
        rc_cpd = ((rc_schema.get("properties") or {})
                  .get("confirm_publish") or {}).get("description", "")
        if "STOP-GATE" not in rc_cpd:
            fails.append("probe3f release_chain confirm_publish description "
                         "should warn that it is the publish stop-gate key")
        rc_stage = (rc_schema.get("properties") or {}).get("stage") or {}
        if rc_stage.get("enum") != [1, 2, 3, 4]:
            fails.append("probe3f release_chain stage should pin the four "
                         "gated layers in the schema enum")

        # Probe 3g: the numeric-probe registration increment's schema-face
        # vectors (each schema shape mirrors its tool's real argparse flag
        # face one-to-one; the numeric_probe description declares the
        # three claim kinds, the honest UNPARSED row and the {value,
        # basis} + scan_face wrap; the statement_probes arg_map covers
        # exactly the two v2 batch flags of vacgen.py, and no live call
        # runs in this suite: the batch face's only write root is the CLI
        # default vacgen_batch_out under the repository root, and the
        # suite writes zero repository bytes).
        np_spec = by_name.get("numeric_probe") or {}
        np_props = list((np_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if np_props != EXPECTED_NUMERIC_PROBE_ARGS:
            fails.append("probe3g numeric_probe schema flags must match the "
                         "argparse face one-to-one\nexpected=%r\nactual=%r"
                         % (EXPECTED_NUMERIC_PROBE_ARGS, np_props))
        if "claim" in ((np_spec.get("inputSchema") or {}).get("required")
                       or []):
            fails.append("probe3g numeric_probe claim must stay optional "
                         "(--selftest runs without it; the probe face "
                         "usage-errors rc 2 without --claim)")
        np_desc = np_spec.get("description") or ""
        for token in ("rational-bound", "interval-containment",
                      "transcendental-plan", "UNPARSED", "scan_face",
                      "PLANNED", "42-vector"):
            if token not in np_desc:
                fails.append("probe3g numeric_probe description should "
                             "declare the contract token %s" % token)
        sp_spec = by_name.get("statement_probes") or {}
        sp_props = list((sp_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if sp_props != EXPECTED_STATEMENT_PROBES_ARGS:
            fails.append("probe3g statement_probes schema flags must match "
                         "the vacgen v2 batch argparse face one-to-one"
                         "\nexpected=%r\nactual=%r"
                         % (EXPECTED_STATEMENT_PROBES_ARGS, sp_props))
        sp_desc = sp_spec.get("description") or ""
        for token in ("--from-statements", "--from-repo", "UNPARSED",
                      "mutually exclusive", "Zero network",
                      "vacgen-batch-summary/1"):
            if token not in sp_desc:
                fails.append("probe3g statement_probes description should "
                             "declare the contract token %s" % token)

        # Probe 3h: the vacgen-coq registration increment's schema-face
        # vectors (ticket 14 wave 1; the schema shape mirrors the tool's
        # real argparse flag face one-to-one; the spec description names
        # the Rocq domain support, the ticket, and the dual-domain
        # coverage law under which the Lean vacgen_generate stays for the
        # Lean domain).
        vc_spec = by_name.get("vacgen_coq_generate") or {}
        vc_props = list((vc_spec.get("inputSchema") or {})
                        .get("properties") or {})
        if vc_props != EXPECTED_VACGEN_COQ_ARGS:
            fails.append("probe3h vacgen_coq_generate schema flags must "
                         "match the argparse face one-to-one"
                         "\nexpected=%r\nactual=%r"
                         % (EXPECTED_VACGEN_COQ_ARGS, vc_props))
        if "from_v" in ((vc_spec.get("inputSchema") or {}).get("required")
                        or []):
            fails.append("probe3h vacgen_coq_generate from_v must stay "
                         "optional (--selftest runs without it; the batch "
                         "face usage-errors rc 2 without --from-v)")
        if ((vc_spec.get("inputSchema") or {}).get("properties", {})
                .get("limit", {}).get("type")) != "integer":
            fails.append("probe3h vacgen_coq_generate limit should be an "
                         "integer property (CLI flag --limit, type=int)")
        vc_desc = vc_spec.get("description") or ""
        for token in ("ticket 14", "Rocq", "vacgen_generate", "Lean",
                      "Zero network", "TODO-SEAT"):
            if token not in vc_desc:
                fails.append("probe3h vacgen_coq_generate description "
                             "should name the contract token %s" % token)

        # Probe 3x: the skills/experience/memory builtin read-face
        # registration increment's schema vectors.  Each builtin face has
        # no CLI argv, so the frozen vector pins the wire parameter face
        # (the params tuple, mirrored by the schema properties) one-to-one,
        # exactly the EXPECTED_REPO_SYNC_STATUS_ARGS discipline; the two
        # list faces carry the empty parameter face.  The memory-face
        # descriptions must name the root chain (env ROCQWASH_MEMORY_ROOT,
        # the in-repo fixture default), the privacy boundary, and the
        # serve-time credential scan with its frozen token set.
        builtin_vectors = [
            ("skills_list", EXPECTED_SKILLS_LIST_ARGS,
             ("skills_get", "cross_check", "summaryZh")),
            ("skills_get", EXPECTED_SKILLS_GET_ARGS,
             ("SKILL.md", "bare single path segment",
              "CREDENTIAL-SCAN-REFUSAL")),
            ("exp_list", EXPECTED_EXP_LIST_ARGS,
             ("exp_get", "tag", "type", "zero-count")),
            ("exp_get", EXPECTED_EXP_GET_ARGS,
             ("experience/_index.json", "repository root",
              "CREDENTIAL-SCAN-REFUSAL")),
            ("memory_list", EXPECTED_MEMORY_LIST_ARGS,
             ("ROCQWASH_MEMORY_ROOT", "tests/fixtures/memory",
              "memory_get", "never a card body",
              "C:/Users/Live/.zcode/cli/memories/projects/<key>/memory")),
            ("memory_get", EXPECTED_MEMORY_GET_ARGS,
             ("ROCQWASH_MEMORY_ROOT", "CREDENTIAL-SCAN-REFUSAL", "ghp_",
              "github_pat_", "PRIVATE KEY", "password=", "api_key=",
              "bare single path segment")),
        ]
        for face_name, want_args, tokens in builtin_vectors:
            fb_spec = by_name.get(face_name) or {}
            fb_props = list((fb_spec.get("inputSchema") or {})
                            .get("properties") or {})
            if fb_props != want_args:
                fails.append("probe3x %s schema params must match the wire "
                             "parameter face one-to-one\nexpected=%r\nactual=%r"
                             % (face_name, want_args, fb_props))
            fb_desc = fb_spec.get("description") or ""
            for token in tokens:
                if token not in fb_desc:
                    fails.append("probe3x %s description should name the "
                                 "contract token %s" % (face_name, token))

        # Probe 3t: the M-U async-task registration increment's schema
        # vectors.  Each task face has no CLI argv, so the frozen vector
        # pins the wire parameter face one-to-one, exactly the
        # EXPECTED_MEMORY_GET_ARGS discipline; the create face must pin
        # the closed lane enum (the five-lane frozen table), every face
        # description must carry the typed refusal tokens of its law and
        # the M-U5 routing note, and the tasks_create schema must refuse
        # an undeclared lane at the guard (the enum enforcement).
        task_vectors = [
            ("tasks_create", EXPECTED_TASKS_CREATE_ARGS,
             ("ratchet_measure", "meta_selftests", "run_tests",
              "vacgen_batch", "generic", "TASK-QUEUE-FULL",
              "TASK-LANE-BUSY", "TASK-TOOL-UNKNOWN", "TASK-NET-GATED",
              "M-U5")),
            ("tasks_status", EXPECTED_TASKS_STATUS_ARGS,
             ("queued", "running", "done", "failed", "cancelled",
              "not-run", "TASK-UNKNOWN-ID", "M-U6", "M-U7")),
            ("tasks_cancel", EXPECTED_TASKS_CANCEL_ARGS,
             ("taskkill /T /F", "killpg", "TASK-UNKNOWN-ID",
              "TASK-NOT-CANCELLABLE", "not-run")),
            ("tasks_result", EXPECTED_TASKS_RESULT_ARGS,
             ("PASS", "FAIL", "NOT-RUN", "md5", "stdoutTail",
              "TASK-NOT-TERMINAL", "TASK-UNKNOWN-ID", "M-U6")),
        ]
        for face_name, want_args, tokens in task_vectors:
            tk_spec = by_name.get(face_name) or {}
            tk_props = list((tk_spec.get("inputSchema") or {})
                            .get("properties") or {})
            if tk_props != want_args:
                fails.append("probe3t %s schema params must match the wire "
                             "parameter face one-to-one\nexpected=%r\nactual=%r"
                             % (face_name, want_args, tk_props))
            tk_desc = tk_spec.get("description") or ""
            for token in tokens:
                if token not in tk_desc:
                    fails.append("probe3t %s description should name the "
                                 "contract token %s" % (face_name, token))
        tk_lane_enum = (((by_name.get("tasks_create") or {})
                         .get("inputSchema") or {})
                        .get("properties", {}).get("lane", {})
                        .get("enum"))
        if tk_lane_enum != EXPECTED_TASKS_LANES:
            fails.append("probe3t tasks_create lane enum must be the frozen "
                         "five-lane table\nexpected=%r\nactual=%r"
                         % (EXPECTED_TASKS_LANES, tk_lane_enum))

        # Probe 4a: http_backoff live call
        r3 = _by_id(lines, 3)
        text3 = _result_text(r3)
        if not r3 or r3.get("result", {}).get("isError"):
            fails.append("probe4a http_backoff should not be an error\n%s"
                         % text3)
        elif "exit code: 0" not in text3 or "SELFTEST PASS" not in text3:
            fails.append("probe4a http_backoff exit 0 + pass face missing\n%s"
                         % text3)

        # Probe 4b: norm_lint selftest live call
        r4 = _by_id(lines, 4)
        text4 = _result_text(r4)
        if not r4 or r4.get("result", {}).get("isError"):
            fails.append("probe4b norm_lint selftest should not be an error\n%s"
                         % text4)
        elif "exit code: 0" not in text4 or "PASS english-clean" not in text4:
            fails.append("probe4b norm_lint exit 0 + english-clean face "
                         "missing\n%s" % text4)

        # Probe 4c: chain_graph two-ledger merge (array positional path)
        r5 = _by_id(lines, 5)
        text5 = _result_text(r5)
        if not r5 or r5.get("result", {}).get("isError"):
            fails.append("probe4c chain_graph merge should not be an error\n%s"
                         % text5)
        elif "exit code: 0" not in text5:
            fails.append("probe4c chain_graph exit 0 missing\n%s" % text5)
        else:
            with open(mf, "r", encoding="utf-8") as h:
                md = h.read()
            if "LibX" not in md:
                fails.append("probe4c chain root LibX missing from md face")

        # Probe 4d: tree_audit selftest live call (fixture vectors on
        # temporary directories, zero network, zero repository writes)
        r12 = _by_id(lines, 12)
        text12 = _result_text(r12)
        if not r12 or r12.get("result", {}).get("isError"):
            fails.append("probe4d tree_audit selftest should not be an "
                         "error\n%s" % text12)
        elif "exit code: 0" not in text12 or "tree_audit green" not in text12:
            fails.append("probe4d tree_audit exit 0 + fixture-vector green "
                         "face missing\n%s" % text12)

        # Probe 4e: axiom_sweep selftest live call (canned fixture vectors,
        # zero network, zero toolchain launch, zero repository writes)
        r13 = _by_id(lines, 13)
        text13 = _result_text(r13)
        if not r13 or r13.get("result", {}).get("isError"):
            fails.append("probe4e axiom_sweep selftest should not be an "
                         "error\n%s" % text13)
        elif "exit code: 0" not in text13 \
                or "lean_axiom_sweep green" not in text13:
            fails.append("probe4e axiom_sweep exit 0 + fixture-vector green "
                         "face missing\n%s" % text13)

        # Probe 4f: sweep_verdict live call on one synthetic clean lane
        # (the v2-B audit-line judge's offline face; zero network, the
        # only write is the caller-named tmp out path)
        r15 = _by_id(lines, 15)
        text15 = _result_text(r15)
        if not r15 or r15.get("result", {}).get("isError"):
            fails.append("probe4f sweep_verdict clean lane should not be "
                         "an error\n%s" % text15)
        elif "exit code: 0" not in text15 \
                or "rocqwash-sweep-verdict/1" not in text15 \
                or '"verdict_exception": {"value": 0' not in text15:
            fails.append("probe4f sweep_verdict exit 0 + GREEN verdict "
                         "face missing\n%s" % text15)
        else:
            with open(sv_out, "r", encoding="utf-8") as h:
                sv_json = h.read()
            if "rocqwash-sweep-verdict/1" not in sv_json:
                fails.append("probe4f sweep_verdict out face missing the "
                             "report schema token")

        # Probe 4g: numeric_probe selftest live call (the frozen 42-vector
        # group on synthetic claim files in a system temporary directory;
        # zero network, zero subprocess inside the probe, zero repository
        # writes)
        r18 = _by_id(lines, 18)
        text18 = _result_text(r18)
        if not r18 or r18.get("result", {}).get("isError"):
            fails.append("probe4g numeric_probe selftest should not be an "
                         "error\n%s" % text18)
        elif "exit code: 0" not in text18 \
                or "numeric_probe green" not in text18:
            fails.append("probe4g numeric_probe exit 0 + 42-vector green "
                         "face missing\n%s" % text18)

        # Probe 4i: the six builtin read faces (the skills/experience/
        # memory registration increment's face vectors; all in-repo
        # fixture/canon data, zero network, zero writes; the memory-list
        # privacy boundary and the memory-get typed refusal negative
        # vector ride here too).
        r19 = _by_id(lines, 19)
        text19 = _result_text(r19)
        if not r19 or r19.get("result", {}).get("isError"):
            fails.append("probe4i skills_list should not be an error\n%s"
                         % text19)
        else:
            try:
                sl = json.loads(text19)
            except ValueError as exc:
                fails.append("probe4i skills_list should be one JSON "
                             "object (%s)\n%s" % (exc, text19[:200]))
                sl = None
            if sl is not None:
                if sl.get("schema") != "rocqwash-skills-list/1" \
                        or sl.get("count", 0) < 1 \
                        or "coq-toy-replacement" not in \
                        [s.get("name") for s in sl.get("skills", [])] \
                        or set(sl.get("cross_check", {})) != \
                        {"in_index_missing_on_disk",
                         "on_disk_missing_in_index"}:
                    fails.append("probe4i skills_list JSON face drifted\n%s"
                                 % text19[:300])
        r20 = _by_id(lines, 20)
        text20 = _result_text(r20)
        if not r20 or r20.get("result", {}).get("isError"):
            fails.append("probe4i skills_get should not be an error\n%s"
                         % text20)
        elif "coq-toy-replacement" not in text20:
            fails.append("probe4i skills_get should carry the SKILL.md "
                         "frontmatter name\n%s" % text20[:200])
        r21 = _by_id(lines, 21)
        text21 = _result_text(r21)
        if not r21 or r21.get("result", {}).get("isError"):
            fails.append("probe4i exp_list should not be an error\n%s"
                         % text21)
        else:
            try:
                el = json.loads(text21)
            except ValueError as exc:
                fails.append("probe4i exp_list should be one JSON object "
                             "(%s)\n%s" % (exc, text21[:200]))
                el = None
            if el is not None:
                if el.get("schema") != "rocqwash-exp-list/1" \
                        or el.get("count", 0) < 1 \
                        or el.get("total", 0) < el.get("count", 0) \
                        or el.get("filters") != {"tag": "mcp", "type": None} \
                        or any("mcp" not in (e.get("tags") or [])
                               for e in el.get("entries", [])):
                    fails.append("probe4i exp_list tag filter face drifted\n%s"
                                 % text21[:300])
        r22 = _by_id(lines, 22)
        text22 = _result_text(r22)
        if not r22 or r22.get("result", {}).get("isError"):
            fails.append("probe4i exp_get should not be an error\n%s"
                         % text22)
        elif "ENG-verify-blob-eol-before-rewrite" not in text22 \
                or "## 中文正本" not in text22:
            fails.append("probe4i exp_get should carry the canon card full "
                         "text (id line plus the Chinese-canon section)\n%s"
                         % text22[:200])
        r23 = _by_id(lines, 23)
        text23 = _result_text(r23)
        if not r23 or r23.get("result", {}).get("isError"):
            fails.append("probe4i memory_list should not be an error\n%s"
                         % text23)
        else:
            try:
                ml = json.loads(text23)
            except ValueError as exc:
                fails.append("probe4i memory_list should be one JSON "
                             "object (%s)\n%s" % (exc, text23[:200]))
                ml = None
            if ml is not None:
                ids = [c.get("id") for c in ml.get("cards", [])]
                if ml.get("schema") != "rocqwash-memory-list/1" \
                        or sorted(ids) != sorted(MEMORY_FIXTURE_IDS) \
                        or "withheld" not in str(ml.get("body_face", "")):
                    fails.append("probe4i memory_list roster face drifted\n%s"
                                 % text23[:300])
                # the privacy boundary: no card body on the list face, and
                # the sensitive card's fake credential shape must not leak
                if "Fixture body (project)" in text23 \
                        or "Fixture body (insight)" in text23 \
                        or "ghp_" in text23 \
                        or MEMORY_FIXTURE_FAKE_VALUE in text23:
                    fails.append("probe4i memory_list leaked card-body or "
                                 "credential-shape content (privacy "
                                 "boundary red)\n%s" % text23[:300])
        r24 = _by_id(lines, 24)
        text24 = _result_text(r24)
        if not r24 or r24.get("result", {}).get("isError"):
            fails.append("probe4i memory_get clean card should not be an "
                         "error\n%s" % text24)
        elif "name: mcp-face-clean-project" not in text24 \
                or "Fixture body (project)" not in text24:
            fails.append("probe4i memory_get clean card should carry the "
                         "full card text (frontmatter plus body)\n%s"
                         % text24[:200])
        r25 = _by_id(lines, 25)
        text25 = _result_text(r25)
        if not r25 or not r25.get("result", {}).get("isError"):
            fails.append("probe4i memory_get sensitive card should land "
                         "the typed refusal (isError true)\n%s" % text25)
        elif "CREDENTIAL-SCAN-REFUSAL" not in text25 \
                or "ghp_" not in text25 or "api_key=" not in text25:
            fails.append("probe4i memory_get typed refusal should name the "
                         "CREDENTIAL-SCAN-REFUSAL token and the hit "
                         "shapes\n%s" % text25[:250])
        elif MEMORY_FIXTURE_FAKE_VALUE in text25:
            fails.append("probe4i memory_get refusal leaked the fake "
                         "credential value (the payload must never reach "
                         "the wire)\n%s" % text25[:250])
        r26 = _by_id(lines, 26)
        text26 = _result_text(r26)
        if not r26 or not r26.get("result", {}).get("isError"):
            fails.append("probe4i memory_get unknown id should be a "
                         "fail-loud not-found error\n%s" % text26)
        elif "memory card not found" not in text26:
            fails.append("probe4i memory_get unknown id should carry the "
                         "not-found face\n%s" % text26[:200])

        # Probe 5: default deny negative sample
        r6 = _by_id(lines, 6)
        text6 = _result_text(r6)
        if not r6 or not r6.get("result", {}).get("isError"):
            fails.append("probe5 net_probe should be denied by default\n%s"
                         % text6)
        elif "ROCQWASH_MCP_ALLOW_NET" not in text6:
            fails.append("probe5 denial should name ROCQWASH_MCP_ALLOW_NET\n%s"
                         % text6)

        # Probe 5b: the claim_watch registration increment is net-gated
        # too (the same default-deny face; the offline selftest face is
        # its only ungated face and is exercised under the gate in
        # probe 8)
        r14 = _by_id(lines, 14)
        text14 = _result_text(r14)
        if not r14 or not r14.get("result", {}).get("isError"):
            fails.append("probe5b claim_watch should be denied by "
                         "default\n%s" % text14)
        elif "ROCQWASH_MCP_ALLOW_NET" not in text14:
            fails.append("probe5b denial should name ROCQWASH_MCP_ALLOW_NET"
                         "\n%s" % text14)

        # Probe 5c/5d: the two net-gated v2-B audit-line faces carry the
        # same default-deny face (the live faces are the network faces;
        # source_fetch's only other face is its pre-argparse --selftest
        # route, not exposed over the wire, and release_chain's offline
        # dry-run face is exercised under the gate in probe 9)
        r16 = _by_id(lines, 16)
        text16 = _result_text(r16)
        if not r16 or not r16.get("result", {}).get("isError"):
            fails.append("probe5c source_fetch should be denied by "
                         "default\n%s" % text16)
        elif "ROCQWASH_MCP_ALLOW_NET" not in text16:
            fails.append("probe5c denial should name ROCQWASH_MCP_ALLOW_NET"
                         "\n%s" % text16)
        r17 = _by_id(lines, 17)
        text17 = _result_text(r17)
        if not r17 or not r17.get("result", {}).get("isError"):
            fails.append("probe5d release_chain should be denied by "
                         "default\n%s" % text17)
        elif "ROCQWASH_MCP_ALLOW_NET" not in text17:
            fails.append("probe5d denial should name ROCQWASH_MCP_ALLOW_NET"
                         "\n%s" % text17)

        # Probe 6: error faces
        r7 = _by_id(lines, 7)
        if not r7 or r7.get("error", {}).get("code") != -32601:
            fails.append("probe6a resources/list should be -32601")
        r8 = _by_id(lines, 8)
        if not r8 or r8.get("error", {}).get("code") != -32602:
            fails.append("probe6b unknown tool should be -32602")
        r9 = _by_id(lines, 9)
        if not r9 or r9.get("error", {}).get("code") != -32602:
            fails.append("probe6c unknown argument should be -32602")
        r10 = _by_id(lines, 10)
        if not r10 or r10.get("error", {}).get("code") != -32602:
            fails.append("probe6d array item starting with '-' should be "
                         "-32602")
        r11 = _by_id(lines, 11)
        if not r11 or r11.get("error", {}).get("code") != -32602:
            fails.append("probe6f a withheld enum choice (the red_dispatch "
                         "auto preset) should be refused at the guard "
                         "-32602, never forwarded to the CLI")
        r27 = _by_id(lines, 27)
        if not r27 or r27.get("error", {}).get("code") != -32602:
            fails.append("probe6g a leading-dash name on the builtin "
                         "skills_get face should be refused at the guard "
                         "-32602 (the no-leading-dash law applies to the "
                         "builtin kind too)")
        r28 = _by_id(lines, 28)
        if not r28 or r28.get("error", {}).get("code") != -32602:
            fails.append("probe6h a path-separator name on the builtin "
                         "skills_get face should be refused at the guard "
                         "-32602 (the bare-segment guard applies to the "
                         "builtin kind too)")
        parse_errors = [l for l in lines
                        if l.get("error", {}).get("code") == -32700]
        if len(parse_errors) != 1 or parse_errors[0].get("id") is not None:
            fails.append("probe6e malformed line should be exactly one "
                         "-32700 with id null")

        if rc != 0:
            fails.append("server process should exit 0 on stdin EOF, got %d"
                         % rc)
        if err and "Traceback" in err:
            fails.append("server stderr carries a traceback\n%s" % err[-500:])

        # Probe 7: --help gate (separate invocation, same child shape)
        help_run = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-B", SERVER, "--help"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            cwd=REPO, env=_child_env(), timeout=120,
        )
        help_out = help_run.stdout.decode("utf-8", errors="replace")
        if help_run.returncode != 0:
            fails.append("probe7 --help should exit 0, got %d\n%s"
                         % (help_run.returncode, help_out))
        elif "usage" not in help_out or "mcp_server.py" not in help_out:
            fails.append("probe7 --help output should carry the argparse "
                         "usage face (usage anchor word plus prog name)\n%s"
                         % help_out)

        # Probe 8: claim_watch offline-selftest face under the gate (the
        # registration increment's face vector, the offline-selftest face
        # only): a separate allow-net session, one call, canned fixtures,
        # zero network; no live watch face is exercised by this suite.
        gated_env = _child_env()
        gated_env["ROCQWASH_MCP_ALLOW_NET"] = "1"
        gated_requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "t_mcp_face"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
             "params": {"name": "claim_watch",
                        "arguments": {"offline_selftest": True}}},
        ]
        payload = "".join(
            (r if isinstance(r, str) else json.dumps(r)) + "\n"
            for r in gated_requests
        )
        gated_run = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-B", SERVER],
            input=payload.encode("utf-8"),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            cwd=REPO, env=gated_env, timeout=120,
        )
        gated_lines = []
        for raw in gated_run.stdout.decode("utf-8", errors="replace") \
                .splitlines():
            raw = raw.strip()
            if raw:
                gated_lines.append(json.loads(raw))
        g2 = _by_id(gated_lines, 2)
        g2_text = _result_text(g2)
        if not g2 or g2.get("result", {}).get("isError"):
            fails.append("probe8 claim_watch offline_selftest should not "
                         "be an error\n%s" % g2_text)
        elif "exit code: 0" not in g2_text \
                or "CLAIM-WATCH-SELFTEST PASS" not in g2_text:
            fails.append("probe8 claim_watch exit 0 + offline-selftest "
                         "pass face missing\n%s" % g2_text)

        # Probe 9: release_chain offline dry-run face under the gate (the
        # v2-B audit-line registration increment's face vector, the
        # offline face only): a separate allow-net interactive session,
        # one call without confirm_publish on temporary fixtures.  The
        # M-U8 elicitation pre-gate answers first (the net opt-in does
        # not skip it); the re-call with confirm_token = the nonce and
        # confirm_identifier = the release_title value verbatim releases
        # the original call, the dry_run schema default true keeps the
        # face at the plan (zero network, "zero calls sent"), and the
        # release carries no confirm_publish, so the CLI's own
        # confirm_publish/deposit_id stop-gates stay in force behind the
        # released outer gate (M-U9: no publish face is exercised by
        # this suite).
        rc_proc, rc_call = _interactive_session(gated_env)
        try:
            rc_call({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                     "params": {"protocolVersion": "2024-11-05",
                                "capabilities": {},
                                "clientInfo": {"name": "t_mcp_face"}}},
                   deadline_s=60)
            rc_call({"jsonrpc": "2.0", "method": "notifications/initialized"},
                    deadline_s=10)
            rc_args = {"issue": 7,
                       "release_title": "Fixture Release",
                       "assets": rc_assets}
            p2 = rc_call({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                          "params": {"name": "release_chain",
                                     "arguments": dict(rc_args)}},
                         deadline_s=90)
            p2_text = _result_text(p2)
            p2_body = _json_text(p2)
            if p2_body is None or not p2_body.get("elicitationRequired"):
                fails.append("probe9 release_chain without confirm fields "
                             "should be answered by the M-U8 elicitation "
                             "challenge first\n%s" % p2_text)
            else:
                if p2_body.get("identifierParam") != "release_title":
                    fails.append("probe9 the challenge should name the "
                                 "release_title identifierParam\n%s" % p2_text)
                challenge_nonce = p2_body.get("challenge")
                p3 = rc_call({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                              "params": {"name": "release_chain",
                                         "arguments": dict(
                                             rc_args,
                                             confirm_token=challenge_nonce,
                                             confirm_identifier="Fixture "
                                                 "Release")}},
                             deadline_s=90)
                p3_text = _result_text(p3)
                if not p3 or p3.get("result", {}).get("isError"):
                    fails.append("probe9 release_chain dry-run should not "
                                 "be an error after the confirmation "
                                 "release\n%s" % p3_text)
                elif "exit code: 0" not in p3_text \
                        or "rocqwash-release-chain/1" not in p3_text \
                        or "zero calls sent" not in p3_text:
                    fails.append("probe9 release_chain exit 0 + offline "
                                 "dry-run plan face missing after the "
                                 "release\n%s" % p3_text)
        finally:
            try:
                rc_proc.stdin.close()
            except OSError:
                pass
            rc_proc.wait(timeout=30)

        # Probe 12: the elicitation confirmation-token face (M-U8..U10),
        # one interactive session, everything on temporary fixtures: the
        # registry_fix dry-run form (empty fix plan, two books) walks the
        # challenge - response law end to end, the M-U9 net-gate
        # independence rides a pushci_status call with fabricated confirm
        # fields (the default deny must stay), and the M-U10 audit
        # ledger is read back from the env-pinned temporary file.
        # (Label probe12: probe11 is the standing M-U7 timeout block
        # above.)
        e_tmp = tempfile.mkdtemp(prefix="t_mcp_face_elic_")
        try:
            e_order = os.path.join(e_tmp, "order.txt")
            e_project = os.path.join(e_tmp, "_CoqProject")
            with open(e_order, "w", encoding="utf-8") as h:
                h.write("ToyA.v#R3-ffffff\n")
            with open(e_project, "w", encoding="utf-8") as h:
                h.write("-Q src Toy\n")
            e_plan = os.path.join(e_tmp, "plan.json")
            with open(e_plan, "w", encoding="utf-8") as h:
                json.dump({
                    "schema": "rocqwash-registry-audit/1",
                    "mode": "files",
                    "inputs": {"order": e_order, "project": e_project},
                    "sections": {"duplicates": [], "anchors": [],
                                 "orphans": []},
                    "fix_plan": {"dedup": [], "reanchor": [], "orphan": [],
                                 "unresolvable": []},
                }, h)
            e_args = {"audit_json": e_plan, "order": e_order,
                      "project": e_project}
            e_proc, e_call = _interactive_session(_child_env())
            try:
                e_call({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                        "params": {"protocolVersion": "2024-11-05",
                                   "capabilities": {},
                                   "clientInfo": {"name": "t_mcp_face"}}},
                       deadline_s=60)
                e_call({"jsonrpc": "2.0",
                        "method": "notifications/initialized"}, deadline_s=10)

                def _e_call(req_id, arguments):
                    return e_call({"jsonrpc": "2.0", "id": req_id,
                                   "method": "tools/call",
                                   "params": {"name": "registry_fix",
                                              "arguments": arguments}},
                                  deadline_s=90)

                # e1: no confirm fields -> the structured challenge.
                e1 = _e_call(2, dict(e_args))
                e1_body = _json_text(e1)
                if e1_body is None:
                    fails.append("probe12 registry_fix without confirm "
                                 "fields should carry the structured "
                                 "elicitationRequired challenge\n%s"
                                 % _result_text(e1))
                    e1_body = {}
                if sorted(e1_body.keys()) != ["challenge", "elicitationRequired",
                                              "identifierParam", "message"]:
                    fails.append("probe12 the challenge structure must be "
                                 "exactly {elicitationRequired, challenge, "
                                 "identifierParam, message}\n%s"
                                 % json.dumps(e1_body))
                if e1_body.get("elicitationRequired") is not True \
                        or e1_body.get("identifierParam") != "project" \
                        or not e1_body.get("message"):
                    fails.append("probe12 the challenge must name the "
                                 "project identifierParam with a non-empty "
                                 "strategy message\n%s" % json.dumps(e1_body))
                e_nonce = e1_body.get("challenge", "")
                if not (isinstance(e_nonce, str) and len(e_nonce) == 32
                        and all(c in "0123456789abcdef" for c in e_nonce)):
                    fails.append("probe12 the challenge must be the 32-hex "
                                 "in-process nonce\n%s" % repr(e_nonce))

                # e2: the immediate repeat of the same arguments is the
                # repeat-challenge idempotence (same structure, same
                # nonce, TTL refreshed server-side).
                e2 = _e_call(3, dict(e_args))
                e2_body = _json_text(e2) or {}
                if sorted(e2_body.keys()) != sorted(e1_body.keys()) \
                        or e2_body != e1_body:
                    fails.append("probe12 the repeat challenge of the same "
                                 "arguments must be idempotent (same "
                                 "structure, same nonce)\n%s vs %s"
                                 % (json.dumps(e1_body), json.dumps(e2_body)))

                # e3: a confirmation with a wrong identifier is the typed
                # IDENTIFIER-MISMATCH refusal (nonce stays unconsumed).
                e3 = _e_call(4, dict(e_args, confirm_token=e_nonce,
                                     confirm_identifier="D:/elsewhere/"
                                         "_CoqProject"))
                e3_text = _result_text(e3)
                if not e3 or not e3.get("result", {}).get("isError") \
                        or not e3_text.startswith(
                            "ELICITATION-REFUSED-IDENTIFIER-MISMATCH:"):
                    fails.append("probe12 a wrong confirm_identifier should "
                                 "be the typed IDENTIFIER-MISMATCH "
                                 "refusal\n%s" % e3_text)

                # e4: the verbatim identifier plus the nonce releases the
                # original call -> the dry-run report face.
                e4 = _e_call(5, dict(e_args, confirm_token=e_nonce,
                                     confirm_identifier=e_project))
                e4_text = _result_text(e4)
                if not e4 or e4.get("result", {}).get("isError") \
                        or "exit code: 0" not in e4_text \
                        or "rocqwash-registry-fix/1" not in e4_text:
                    fails.append("probe12 the confirmation with the verbatim "
                                 "identifier should release the original "
                                 "call to the dry-run report face\n%s"
                                 % e4_text)

                # e5: the nonce is single use - replaying it is the typed
                # UNKNOWN-CHALLENGE refusal.
                e5 = _e_call(6, dict(e_args, confirm_token=e_nonce,
                                     confirm_identifier=e_project))
                e5_text = _result_text(e5)
                if not e5 or not e5.get("result", {}).get("isError") \
                        or not e5_text.startswith(
                            "ELICITATION-REFUSED-UNKNOWN-CHALLENGE:"):
                    fails.append("probe12 replaying a consumed nonce should "
                                 "be the typed UNKNOWN-CHALLENGE refusal "
                                 "(single use)\n%s" % e5_text)

                # e6: M-U9 net-gate independence - a net-gated strategy
                # face called with fabricated confirm fields but without
                # the ALLOW_NET opt-in keeps the default deny; the confirm
                # fields can never bypass the net gate (the elicitation
                # gate sits behind it and never sets or reads the env).
                e6 = e_call({"jsonrpc": "2.0", "id": 8, "method": "tools/call",
                             "params": {"name": "pushci_status",
                                        "arguments": {"repo_path": e_tmp,
                                                      "confirm_token":
                                                          "ab" * 16,
                                                      "confirm_identifier":
                                                          e_tmp}}},
                            deadline_s=30)
                e6_text = _result_text(e6)
                if not e6 or not e6.get("result", {}).get("isError") \
                        or "ROCQWASH_MCP_ALLOW_NET" not in e6_text:
                    fails.append("probe12 pushci_status with confirm fields "
                                 "but without the ALLOW_NET opt-in must keep "
                                 "the default deny (M-U9 net-gate "
                                 "independence)\n%s" % e6_text)
            finally:
                try:
                    e_proc.stdin.close()
                except OSError:
                    pass
                e_proc.wait(timeout=30)

            # e7: M-U10 audit ledger - the env-pinned temporary file
            # carries the three outcomes of the walk above, every line
            # exactly the five fact fields (ts/tool/args-digest/challenge/
            # outcome), pure facts and no self-verdict field.
            e_events = []
            with open(_ELICITATION_LOG_PATH, "r", encoding="utf-8") as h:
                for raw in h:
                    raw = raw.strip()
                    if raw:
                        e_events.append(json.loads(raw))
            e_outcomes = {}
            for event in e_events:
                if sorted(event.keys()) != ["args-digest", "challenge",
                                            "outcome", "tool", "ts"]:
                    fails.append("probe12 every audit event must carry "
                                 "exactly the five fact fields ts/tool/"
                                 "args-digest/challenge/outcome (M-U10 "
                                 "pure facts, no self-verdict)\n%s"
                                 % json.dumps(event))
                    break
                e_outcomes[event["outcome"]] = e_outcomes.get(
                    event["outcome"], 0) + 1
            for outcome in ("challenge-issued", "confirmed",
                            "refused-mismatch"):
                if e_outcomes.get(outcome, 0) < 1:
                    fails.append("probe12 the audit ledger must carry at "
                                 "least one %s event (observed: %s)"
                                 % (outcome, json.dumps(e_outcomes)))
            # The shared suite ledger also carries probe 9's release_chain
            # dance (the env pin covers every child session); every event
            # must name one of the seven strategy faces, the registry_fix
            # events of this walk must all be present, and the registry_fix
            # walk shares one canonical args-digest across its events.
            e_gated = {"registry_fix", "registry_regen",
                       "ai_flavor_apply_plan", "pushci_status",
                       "source_fetch", "release_chain", "uplink_verify"}
            if not e_events or any(ev.get("tool") not in e_gated
                                   for ev in e_events):
                fails.append("probe12 every audit event must name one of "
                             "the seven strategy faces\n%s"
                             % json.dumps(e_events[:3]))
            e_fix_events = [ev for ev in e_events
                            if ev.get("tool") == "registry_fix"]
            if not e_fix_events:
                fails.append("probe12 the registry_fix walk must leave "
                             "audit events in the ledger")
            else:
                e_fix_digests = {ev.get("args-digest")
                                 for ev in e_fix_events}
                if len(e_fix_digests) != 1:
                    fails.append("probe12 the registry_fix walk shares one "
                                 "canonical args-digest across its events "
                                 "(observed %d)" % len(e_fix_digests))
        finally:
            shutil.rmtree(e_tmp, ignore_errors=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # Probe 13: the M-U11..U13 HTTP upload face over two real loopback
    # HTTP child servers (ephemeral temp port, the token gate configured,
    # the intake directory and the upload ledger pinned at temporary
    # paths; zero network beyond 127.0.0.1, zero repository bytes).  The
    # roster stays untouched: the face is HTTP-only and adds zero MCP
    # tools, asserted by probe 3's unchanged 68-name list and by the
    # server selftest V11.
    u_tmp = tempfile.mkdtemp(prefix="t_mcp_face_upload_")
    try:
        u_dir = os.path.join(u_tmp, "intake")
        u_ledger = os.path.join(u_tmp, "uploads-ledger.jsonl")
        u_token = "t-mcp-face-upload-token"

        def _u_env(cap=None):
            env = _child_env()
            env["ROCWASH_MCP_TOKEN"] = u_token
            env["ROCWASH_UPLOAD_DIR"] = u_dir
            env["ROCWASH_UPLOAD_LEDGER"] = u_ledger
            if cap is not None:
                env["ROCWASH_UPLOAD_MAX_BYTES"] = str(cap)
            else:
                env.pop("ROCWASH_UPLOAD_MAX_BYTES", None)
            return env

        def _u_spawn(env):
            """Spawn one --http 0 child (an OS-assigned ephemeral port
            avoids the Windows port-prediction race) and read the actual
            bound port from the ready line; (proc, stderr, port-or-None)."""
            proc = subprocess.Popen(
                [sys.executable, "-I", "-X", "utf8", "-B", SERVER,
                 "--http", "0"],
                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, cwd=REPO, env=env)
            stderr_lines = []

            def _drain():
                for raw in iter(proc.stderr.readline, b""):
                    stderr_lines.append(
                        raw.decode("utf-8", errors="replace"))

            threading.Thread(target=_drain, daemon=True).start()
            deadline = time.time() + 30
            port = None
            while time.time() < deadline and proc.poll() is None:
                match = re.search(
                    r"http server ready: POST http://127\.0\.0\.1:(\d+)/mcp",
                    "".join(stderr_lines))
                if match:
                    port = int(match.group(1))
                    break
                time.sleep(0.05)
            return proc, "".join(stderr_lines), port

        def _u_post(port, path, body, headers):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=30)
            try:
                conn.request("POST", path, body=body, headers=headers)
                resp = conn.getresponse()
                return (resp.status, dict(resp.getheaders()),
                        resp.read().decode("utf-8", errors="replace"))
            finally:
                conn.close()

        def _u_get(port, path, headers):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=30)
            try:
                conn.request("GET", path, headers=headers)
                resp = conn.getresponse()
                return (resp.status, dict(resp.getheaders()),
                        resp.read().decode("utf-8", errors="replace"))
            finally:
                conn.close()

        def _u_request(content, cls="json", sha=None, source=None):
            request = {
                "class": cls,
                "data": base64.b64encode(content).decode("ascii"),
                "sha256": (
                    sha if sha is not None
                    else hashlib.sha256(content).hexdigest()
                ),
            }
            if source is not None:
                request["sha256_source"] = source
            return json.dumps(request).encode("utf-8")

        def _u_files():
            if not os.path.isdir(u_dir):
                return []
            return sorted(os.listdir(u_dir))

        def _u_records():
            if not os.path.isfile(u_ledger):
                return []
            with open(u_ledger, "r", encoding="utf-8") as handle:
                return [json.loads(line) for line in handle if line.strip()]

        def _u_kill(proc):
            proc.terminate()
            try:
                proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=30)

        def _u_json(body):
            try:
                return json.loads(body)
            except ValueError:
                return {}

        u_proc, u_err, u_port = _u_spawn(_u_env())
        try:
            if u_port is None:
                fails.append("probe13 the loopback upload server never came "
                             "ready\n%s" % u_err[-500:])
            else:
                if "http server ready" not in u_err \
                        or "/upload" not in u_err:
                    fails.append("probe13 the ready face must name the MCP "
                                 "endpoint and the upload intake\n%s"
                                 % u_err[:300])
                u_content = b'{"probe": "t-mcp-face-upload-u1", "n": 42}'
                u_sha = hashlib.sha256(u_content).hexdigest()
                u_md5 = hashlib.md5(u_content).hexdigest()
                auth_headers = {"Content-Type": "application/json",
                                "X-ROCQWASH-TOKEN": u_token}

                # u1: the happy path -> 200 {ok, path, md5, bytes}.
                u_status, _, u_body = _u_post(
                    u_port, "/upload", _u_request(u_content), auth_headers)
                u_payload = _u_json(u_body)
                if u_status != 200 or u_payload.get("ok") is not True:
                    fails.append("probe13 u1 the happy-path upload should "
                                 "answer 200 ok:true\nstatus=%s body=%s"
                                 % (u_status, u_body[:300]))
                if u_payload.get("md5") != u_md5 \
                        or u_payload.get("bytes") != len(u_content) \
                        or u_payload.get("sha256") != u_sha \
                        or u_payload.get("class") != "json":
                    fails.append("probe13 u1 the digest summary must match "
                                 "the payload (md5/bytes/sha256/class)\n%s"
                                 % u_body[:300])
                u_path = u_payload.get("path", "")
                if not (isinstance(u_path, str) and u_path
                        and os.path.isfile(u_path)
                        and os.path.dirname(u_path) == u_dir
                        and os.path.basename(u_path) == u_sha + ".json"):
                    fails.append("probe13 u1 the intake path must be the "
                                 "content-addressed <sha256>.json under the "
                                 "pinned directory\n%s" % u_path)
                else:
                    with open(u_path, "rb") as handle:
                        if handle.read() != u_content:
                            fails.append("probe13 u1 the stored bytes must "
                                         "be exactly the uploaded bytes")
                if "t-mcp-face-upload-u1" in u_body:
                    fails.append("probe13 u1 the response must carry the "
                                 "path and the digests only, never the "
                                 "content (the chat-context bypass)")
                u_records = _u_records()
                if (len(u_records) != 1
                        or sorted(u_records[0].keys())
                        != ["bytes", "class", "md5", "path", "sha256", "ts"]
                        or u_records[0]["md5"] != u_md5
                        or u_records[0]["bytes"] != len(u_content)):
                    fails.append("probe13 u1 the ledger must carry one "
                                 "pure-fact line {ts, class, sha256, md5, "
                                 "bytes, path} keyed by md5 and bytes\n%s"
                                 % json.dumps(u_records))
                u_count = len(_u_files())

                # u2: a wrong declared sha256 -> digest-mismatch.
                u_status, _, u_body = _u_post(
                    u_port, "/upload",
                    _u_request(u_content, sha="ab" * 32), auth_headers)
                u_payload = _u_json(u_body)
                if u_status != 400 \
                        or u_payload.get("error", {}).get("reason") \
                        != "digest-mismatch":
                    fails.append("probe13 u2 a wrong declared sha256 must "
                                 "answer 400 digest-mismatch\nstatus=%s "
                                 "body=%s" % (u_status, u_body[:300]))
                if len(_u_files()) != u_count or len(_u_records()) != 1:
                    fails.append("probe13 u2 a refused upload must write "
                                 "no file and no ledger line")

                # u3: the dual-source trap -> digest-ambiguity even with
                # the correct sha256 (never a silent pick of one source).
                u_status, _, u_body = _u_post(
                    u_port, "/upload",
                    _u_request(u_content, source="cd" * 32), auth_headers)
                u_payload = _u_json(u_body)
                if u_status != 400 \
                        or u_payload.get("error", {}).get("reason") \
                        != "digest-ambiguity":
                    fails.append("probe13 u3 the dual-source disagreement "
                                 "must answer 400 digest-ambiguity even "
                                 "when the declared sha256 is the correct "
                                 "one (fail-loud, never a silent pick)\n"
                                 "status=%s body=%s"
                                 % (u_status, u_body[:300]))
                if len(_u_files()) != u_count or len(_u_records()) != 1:
                    fails.append("probe13 u3 the ambiguous request must "
                                 "write no file and no ledger line")

                # u4/u5: the extension policy (executable checked first).
                u_status, _, u_body = _u_post(
                    u_port, "/upload", _u_request(u_content, cls="exe"),
                    auth_headers)
                u_payload = _u_json(u_body)
                if u_status != 400 \
                        or u_payload.get("error", {}).get("reason") \
                        != "policy-executable":
                    fails.append("probe13 u4 the exe class must answer 400 "
                                 "policy-executable (the blacklist is "
                                 "checked first)\nstatus=%s body=%s"
                                 % (u_status, u_body[:300]))
                u_status, _, u_body = _u_post(
                    u_port, "/upload", _u_request(u_content, cls="zip"),
                    auth_headers)
                u_payload = _u_json(u_body)
                if u_status != 400 \
                        or u_payload.get("error", {}).get("reason") \
                        != "policy-extension":
                    fails.append("probe13 u5 a class off the whitelist must "
                                 "answer 400 policy-extension\nstatus=%s "
                                 "body=%s" % (u_status, u_body[:300]))
                if len(_u_files()) != u_count:
                    fails.append("probe13 u4/u5 the policy refusals must "
                                 "write no file")

                # u6: the gate independence face - no token on /upload is
                # 401, no token on /mcp is 401, the token on /mcp still
                # serves the standing MCP face, and GET /upload is 405.
                u_status, _, u_body = _u_post(
                    u_port, "/upload", _u_request(u_content),
                    {"Content-Type": "application/json"})
                if u_status != 401:
                    fails.append("probe13 u6 a tokenless POST /upload must "
                                 "answer 401\nstatus=%s body=%s"
                                 % (u_status, u_body[:200]))
                u_status, _, u_body = _u_post(
                    u_port, "/mcp",
                    json.dumps({"jsonrpc": "2.0", "id": 1,
                                "method": "initialize",
                                "params": {"protocolVersion":
                                               "2024-11-05"}}).encode("utf-8"),
                    {"Content-Type": "application/json"})
                if u_status != 401:
                    fails.append("probe13 u6 a tokenless POST /mcp must "
                                 "still answer 401 (the MCP gate is "
                                 "unchanged by the upload face)\nstatus=%s"
                                 % u_status)
                u_status, _, u_body = _u_post(
                    u_port, "/mcp",
                    json.dumps({"jsonrpc": "2.0", "id": 2,
                                "method": "initialize",
                                "params": {"protocolVersion":
                                               "2024-11-05"}}).encode("utf-8"),
                    {"Content-Type": "application/json",
                     "X-ROCQWASH-TOKEN": u_token})
                u_payload = _u_json(u_body)
                if u_status != 200 \
                        or u_payload.get("result", {}).get(
                            "serverInfo", {}).get("name") != "rocqwash-mcp":
                    fails.append("probe13 u6 the tokened POST /mcp must "
                                 "still serve the MCP face\nstatus=%s "
                                 "body=%s" % (u_status, u_body[:300]))
                u_status, u_headers, u_body = _u_get(u_port, "/upload", {})
                if u_status != 405 \
                        or "POST" not in u_headers.get("Allow", ""):
                    fails.append("probe13 u6 GET /upload must answer 405 "
                                 "with Allow: POST\nstatus=%s headers=%s"
                                 % (u_status, u_headers))
        finally:
            _u_kill(u_proc)
        if "Traceback" in u_err:
            fails.append("probe13 the upload server stderr carries a "
                         "traceback\n%s" % u_err[-500:])

        # u7: the size cap face on a second child whose environment pins
        # ROCWASH_UPLOAD_MAX_BYTES=16 (the cap is read per request, so
        # the same face serves the 20 MB default on child A).
        u_proc2, u_err2, u_port2 = _u_spawn(_u_env(cap=16))
        try:
            if u_port2 is None:
                fails.append("probe13 the size-cap upload server never came "
                             "ready\n%s" % u_err2[-500:])
            else:
                u_count2 = len(_u_files())
                u_big = b"x" * 2048
                u_status, _, u_body = _u_post(
                    u_port2, "/upload", _u_request(u_big, cls="txt"),
                    {"Content-Type": "application/json",
                     "X-ROCQWASH-TOKEN": u_token})
                u_payload = _u_json(u_body)
                if u_status != 413 \
                        or u_payload.get("error", {}).get("reason") \
                        != "policy-size":
                    fails.append("probe13 u7 a payload past the cap must "
                                 "answer 413 policy-size\nstatus=%s body=%s"
                                 % (u_status, u_body[:300]))
                if len(_u_files()) != u_count2:
                    fails.append("probe13 u7 the size refusal must write "
                                 "no file")
        finally:
            _u_kill(u_proc2)
        if "Traceback" in u_err2:
            fails.append("probe13 the size-cap server stderr carries a "
                         "traceback\n%s" % u_err2[-500:])
    finally:
        shutil.rmtree(u_tmp, ignore_errors=True)

    # Probe 4h: anchor_guard selftest live call (the anchor-guard
    # registration increment's face vector, the read-only standalone
    # selftest face only): a separate child session whose environment
    # has ROCWASH_ROCQ and ROCWASH_COQCHK removed, so the embedded
    # toolchain tier is unconfigured and the tool answers its honest
    # rc 111 skip deterministically on any host (the SKIP line rides
    # stderr; the fail-loud result shape surfaces the non-zero exit as
    # isError true, docs/mcp.md table note 4; zero network, the child
    # writes only its own removed temporary directory).
    h_env = _child_env()
    h_env.pop("ROCWASH_ROCQ", None)
    h_env.pop("ROCWASH_COQCHK", None)
    h_payload = "".join(
        json.dumps(r) + "\n" for r in [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "t_mcp_face"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
             "params": {"name": "anchor_guard",
                        "arguments": {"selftest": True}}},
        ]
    )
    h_run = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", "-B", SERVER],
        input=h_payload.encode("utf-8"),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        cwd=REPO, env=h_env, timeout=120,
    )
    h_lines = []
    for raw in h_run.stdout.decode("utf-8", errors="replace").splitlines():
        raw = raw.strip()
        if raw:
            h_lines.append(json.loads(raw))
    h2 = _by_id(h_lines, 2)
    h2_text = _result_text(h2)
    if not h2 or not h2.get("result", {}).get("isError"):
        fails.append("probe4h anchor_guard honest skip should surface "
                     "isError true (exit 111)\n%s" % h2_text)
    elif "exit code: 111" not in h2_text or "SKIP:" not in h2_text:
        fails.append("probe4h anchor_guard exit 111 + SKIP honest-skip "
                     "face missing\n%s" % h2_text)

    # Probe 10: the M-U async-task live spot (one interactive session; the
    # task registry lives in the server process, so the create -> poll ->
    # result walk stays inside one session).  Burst: one generic task on
    # the fast lane (capability_index --mode summary, the capability_index
    # summary fast lane, budget <=10s), a duplicate-lane refusal, three
    # further queued lanes (vacgen_batch no args = the CLI usage rc 2; the
    # heavy meta_selftests and run_tests lanes stay queued and are
    # cancelled while queued, so their children never start), a
    # queue-cap refusal at the fourth unfinished task, an unknown-lane
    # refusal, an unknown-id cancel refusal, then the poll -> result walk
    # over all four terminal faces (rc, verdict, artifactPath, md5
    # recomputed over the artifact bytes, stdout tail, NOT-RUN honesty).
    t_env = _child_env()
    t_proc, t_call = _interactive_session(t_env)
    try:
        t_call({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                "params": {"protocolVersion": "2024-11-05",
                           "capabilities": {},
                           "clientInfo": {"name": "t_mcp_face"}}},
               deadline_s=60)
        t_call({"jsonrpc": "2.0", "method": "notifications/initialized"},
               deadline_s=10)

        def _create(req_id, arguments):
            return t_call({"jsonrpc": "2.0", "id": req_id, "method": "tools/call",
                           "params": {"name": "tasks_create",
                                      "arguments": arguments}},
                          deadline_s=30)

        create1 = _create(2, {"lane": "generic",
                              "tool": "capability_index",
                              "args": ["--mode", "summary"]})
        body1 = _json_text(create1)
        if body1 is None or "taskId" not in (body1 or {}):
            fails.append("probe10 tasks_create should return one JSON line "
                         "with a taskId\n%s" % _result_text(create1))
            body1 = {}
        task1 = (body1 or {}).get("taskId", "tsk_missing_1")
        if (body1 or {}).get("lane") != "generic":
            fails.append("probe10 tasks_create should echo the lane\n%s"
                         % _result_text(create1))

        # duplicate-lane debounce: the same lane refused while task1 is
        # unfinished (the child cannot finish before this next request is
        # processed, it takes >= an interpreter startup)
        dup = _create(3, {"lane": "generic", "tool": "capability_index",
                          "args": ["--mode", "summary"]})
        if not dup or dup.get("error", {}).get("code") != -32602 \
                or "TASK-LANE-BUSY" not in dup.get("error", {}).get("message", ""):
            fails.append("probe10 duplicate-lane admission should be the "
                         "typed -32602 TASK-LANE-BUSY refusal\n%s"
                         % json.dumps(dup))

        # fill the bounded queue: vacgen_batch (no args, the child lands
        # the honest usage rc 2 fast), then the two heavy named lanes,
        # which stay queued behind task1 and are cancelled while queued
        # (their children never start)
        create2 = _create(4, {"lane": "vacgen_batch"})
        body2 = _json_text(create2)
        create3 = _create(5, {"lane": "meta_selftests"})
        body3 = _json_text(create3)
        create4 = _create(6, {"lane": "run_tests"})
        body4 = _json_text(create4)
        task2 = (body2 or {}).get("taskId", "tsk_missing_2")
        task3 = (body3 or {}).get("taskId", "tsk_missing_3")
        task4 = (body4 or {}).get("taskId", "tsk_missing_4")
        for label, body in (("vacgen_batch", body2),
                            ("meta_selftests", body3),
                            ("run_tests", body4)):
            if body is None or "taskId" not in (body or {}):
                fails.append("probe10 tasks_create on the %s lane should "
                             "return one JSON line with a taskId\n%s"
                             % (label, json.dumps(body)))

        # queue cap: the fifth unfinished task (a fresh lane) is refused
        cap = _create(7, {"lane": "ratchet_measure"})
        if not cap or cap.get("error", {}).get("code") != -32602 \
                or "TASK-QUEUE-FULL" not in cap.get("error", {}).get("message", ""):
            fails.append("probe10 the fifth unfinished task should be the "
                         "typed -32602 TASK-QUEUE-FULL refusal\n%s"
                         % json.dumps(cap))

        # unknown lane refusal: the closed schema enum refuses it at the
        # shared guard (-32602, the declared-enum wire face); the handler's
        # typed TASK-LANE-UNKNOWN token is the second line of defense and
        # is pinned by the server selftest V9 direct-call vector
        bad_lane = _create(8, {"lane": "no_such_lane"})
        bad_msg = (bad_lane or {}).get("error", {}).get("message", "")
        if not bad_lane or bad_lane.get("error", {}).get("code") != -32602 \
                or "lane" not in bad_msg or "must be one of" not in bad_msg:
            fails.append("probe10 an undeclared lane should be refused -32602 "
                         "at the schema enum guard naming the lane choices\n%s"
                         % json.dumps(bad_lane))

        # cancel while queued: the heavy lanes never start (M-U6 honest
        # NOT-RUN), and an unknown id is the typed cancel refusal
        def _cancel(req_id, tid):
            return t_call({"jsonrpc": "2.0", "id": req_id, "method": "tools/call",
                           "params": {"name": "tasks_cancel",
                                      "arguments": {"taskId": tid}}},
                          deadline_s=30)

        cancel3 = _cancel(9, task3)
        c3 = _json_text(cancel3)
        if c3 is None or (c3 or {}).get("status") != "not-run":
            fails.append("probe10 cancelling the queued meta_selftests task "
                         "should land not-run\n%s" % _result_text(cancel3))
        cancel4 = _cancel(10, task4)
        c4 = _json_text(cancel4)
        if c4 is None or (c4 or {}).get("status") != "not-run":
            fails.append("probe10 cancelling the queued run_tests task "
                         "should land not-run\n%s" % _result_text(cancel4))
        cancel_unknown = _cancel(11, "tsk_9999")
        if not cancel_unknown or cancel_unknown.get("error", {}).get("code") != -32602 \
                or "TASK-UNKNOWN-ID" not in cancel_unknown.get("error", {}).get("message", ""):
            fails.append("probe10 cancelling an unknown id should be the "
                         "typed -32602 TASK-UNKNOWN-ID refusal\n%s"
                         % json.dumps(cancel_unknown))

        def _status(req_id, tid):
            return t_call({"jsonrpc": "2.0", "id": req_id, "method": "tools/call",
                           "params": {"name": "tasks_status",
                                      "arguments": {"taskId": tid}}},
                          deadline_s=30)

        def _result(req_id, tid):
            return t_call({"jsonrpc": "2.0", "id": req_id, "method": "tools/call",
                           "params": {"name": "tasks_result",
                                      "arguments": {"taskId": tid}}},
                          deadline_s=30)

        # poll the fast task to its terminal state (budget 60s of wall
        # time, far above the <=10s lane budget; capability_index
        # --mode summary measures ~0.2s on this host)
        deadline = time.time() + 120
        stat1 = None
        s1 = {}
        while time.time() < deadline:
            stat1 = _status(12, task1)
            s1 = _json_text(stat1) or {}
            if s1.get("status") in ("done", "failed", "cancelled", "not-run"):
                break
            time.sleep(0.2)
        if s1.get("status") != "done":
            fails.append("probe10 the capability_index summary fast task "
                         "should land done within its 10s budget\n%s"
                         % _result_text(stat1))
        else:
            if not isinstance(s1.get("elapsed"), (int, float)) \
                    or s1["elapsed"] < 0 or s1["elapsed"] > 10.0:
                fails.append("probe10 the fast task elapsed should be a "
                             "number within the 10s budget\n%s"
                             % json.dumps(s1))
            if s1.get("rc") != 0:
                fails.append("probe10 the fast task rc should be 0\n%s"
                             % json.dumps(s1))
            if not s1.get("artifactPath"):
                fails.append("probe10 the fast task should bind an artifact "
                             "path\n%s" % json.dumps(s1))
        # a queued task stays queued-or-further until the worker reaches
        # it; the queued meta_selftests task is already not-run (cancelled
        # while queued) and rc null -- NOT-RUN never mixed with failed
        stat3 = _status(13, task3)
        s3 = _json_text(stat3) or {}
        if s3.get("status") != "not-run" or s3.get("rc") is not None:
            fails.append("probe10 the queued-cancelled task must be the "
                         "honest not-run state with rc null, never failed\n%s"
                         % json.dumps(s3))

        def _wait_terminal(tid):
            end = time.time() + 120
            snap = {}
            while time.time() < end:
                line = _status(99, tid)
                snap = _json_text(line) or {}
                if snap.get("status") in ("done", "failed", "cancelled",
                                          "not-run"):
                    return line, snap
                time.sleep(0.2)
            return None, snap

        _line2, s2 = _wait_terminal(task2)
        if s2.get("status") != "failed" or s2.get("rc") != 2:
            fails.append("probe10 the vacgen_batch usage task should land "
                         "failed with the honest rc 2 (rc != 0 is never "
                         "done)\n%s" % json.dumps(s2))

        # the result faces: PASS for the rc-0 fast task with the artifact
        # md5 recomputed over the exact artifact bytes; FAIL for the rc-2
        # usage finish (never a false PASS); NOT-RUN for the
        # queued-cancelled heavy lane
        res1 = _result(14, task1)
        r1 = _json_text(res1) or {}
        if r1.get("verdict") != "PASS" or r1.get("rc") != 0:
            fails.append("probe10 tasks_result on the rc-0 task should be "
                         "the PASS verdict\n%s" % _result_text(res1))
        else:
            art = r1.get("artifactPath") or ""
            if not art or not os.path.isfile(art):
                fails.append("probe10 the bound artifact path should exist "
                             "on disk\n%s" % json.dumps(r1))
            else:
                with open(art, "rb") as h:
                    digest = hashlib.md5(h.read()).hexdigest()
                if r1.get("md5") != digest:
                    fails.append("probe10 the result md5 should match the "
                                 "artifact bytes\n%s" % json.dumps(r1))
            tail = r1.get("stdoutTail") or ""
            if not tail or len(tail) > 2048:
                fails.append("probe10 the stdout tail should be non-empty "
                             "and within 2KB\n%s" % json.dumps(r1))
            if "capability" not in tail and "mcp_server" not in tail \
                    and "py" not in tail:
                fails.append("probe10 the stdout tail should carry the "
                             "capability_index summary output\n%s" % tail[:200])
        res2 = _result(15, task2)
        r2 = _json_text(res2) or {}
        if r2.get("verdict") != "FAIL" or r2.get("rc") != 2:
            fails.append("probe10 tasks_result on the rc-2 usage task must "
                         "be the FAIL verdict, never a false PASS\n%s"
                         % _result_text(res2))
        if not r2.get("artifactPath") or not r2.get("md5"):
            fails.append("probe10 the failed task still binds its artifact "
                         "path and md5\n%s" % json.dumps(r2))
        res3 = _result(16, task3)
        r3t = _json_text(res3) or {}
        if r3t.get("verdict") != "NOT-RUN" or r3t.get("rc") is not None \
                or r3t.get("artifactPath") is not None:
            fails.append("probe10 the queued-cancelled task's result must be "
                         "NOT-RUN with rc null and no artifact (never "
                         "failed, never PASS)\n%s" % _result_text(res3))
        res_unknown = _result(17, "tsk_9999")
        if not res_unknown or res_unknown.get("error", {}).get("code") != -32602 \
                or "TASK-UNKNOWN-ID" not in res_unknown.get("error", {}).get("message", ""):
            fails.append("probe10 tasks_result on an unknown id should be "
                         "the typed -32602 TASK-UNKNOWN-ID refusal\n%s"
                         % json.dumps(res_unknown))
    finally:
        try:
            t_proc.stdin.close()
        except OSError:
            pass
        try:
            t_proc.wait(timeout=60)
        except subprocess.TimeoutExpired:
            t_proc.kill()
        t_err = t_proc.stderr.read().decode("utf-8", errors="replace")
        if t_proc.returncode not in (0, None):
            fails.append("probe10 the server process should exit 0 on stdin "
                         "EOF, got %s" % t_proc.returncode)
        if "Traceback" in t_err:
            fails.append("probe10 the server stderr carries a traceback\n%s"
                         % t_err[-500:])

    # Probe 11: the M-U7 timeout face (separate interactive session with a
    # 2s deadline): the meta_selftests lane child is killed by the
    # whole-tree kill at the deadline and lands failed with the reason
    # naming timeout, rc null, verdict FAIL -- never a false PASS.  The
    # lane child is [sys.executable, -I, -B, tests/test_tool_selftests.py]
    # (absolute interpreter and script paths, measured 3m24s runtime, no
    # PATH-resolved bash): the deadline face must not depend on the
    # serving environment's PATH resolving `bash` (the run_tests lane
    # rides `bash tests/run_tests.sh` and honestly spawn-fails on a
    # bash-less PATH, which would exercise the spawn-failure reason, not
    # the deadline kill this vector owns).
    p11_env = _child_env()
    p11_env[TASKS_TIMEOUT_ENV] = "2"
    p_proc, p_call = _interactive_session(p11_env)
    try:
        p_call({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                "params": {"protocolVersion": "2024-11-05",
                           "capabilities": {},
                           "clientInfo": {"name": "t_mcp_face"}}},
               deadline_s=60)
        p_call({"jsonrpc": "2.0", "method": "notifications/initialized"},
               deadline_s=10)
        pc = p_call({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                     "params": {"name": "tasks_create",
                                "arguments": {"lane": "meta_selftests"}}},
                    deadline_s=30)
        pbody = _json_text(pc) or {}
        ptask = pbody.get("taskId", "tsk_missing_timeout")
        end = time.time() + 120
        psnap = {}
        pline = None
        while time.time() < end:
            pline = p_call({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                            "params": {"name": "tasks_status",
                                       "arguments": {"taskId": ptask}}},
                           deadline_s=30)
            psnap = _json_text(pline) or {}
            if psnap.get("status") in ("done", "failed", "cancelled",
                                       "not-run"):
                break
            time.sleep(0.2)
        if psnap.get("status") != "failed" \
                or "timeout" not in (psnap.get("reason") or ""):
            fails.append("probe11 the 2s-deadline meta_selftests task should "
                         "land failed with the reason naming timeout\n%s"
                         % _result_text(pline))
        elif psnap.get("rc") is not None:
            fails.append("probe11 a timeout kill carries rc null (the OS "
                         "code of the kill is never the child's verdict)\n%s"
                         % json.dumps(psnap))
        pr = p_call({"jsonrpc": "2.0", "id": 4, "method": "tools/call",
                     "params": {"name": "tasks_result",
                                "arguments": {"taskId": ptask}}},
                    deadline_s=30)
        prbody = _json_text(pr) or {}
        if prbody.get("verdict") != "FAIL":
            fails.append("probe11 the timeout finish must be the FAIL "
                         "verdict, never a false PASS\n%s" % _result_text(pr))
        if not prbody.get("artifactPath") or not prbody.get("md5"):
            fails.append("probe11 the timeout task still binds its artifact "
                         "path and md5\n%s" % json.dumps(prbody))
    finally:
        try:
            p_proc.stdin.close()
        except OSError:
            pass
        try:
            p_proc.wait(timeout=60)
        except subprocess.TimeoutExpired:
            p_proc.kill()
        p_err = p_proc.stderr.read().decode("utf-8", errors="replace")
        if p_proc.returncode not in (0, None):
            fails.append("probe11 the server process should exit 0 on stdin "
                         "EOF, got %s" % p_proc.returncode)
        if "Traceback" in p_err:
            fails.append("probe11 the server stderr carries a traceback\n%s"
                         % p_err[-500:])

    if fails:
        for line in fails:
            sys.stderr.write("T_MCP_FACE FAIL %s\n" % line)
        return 1
    sys.stdout.write("T-MCP-FACE SUITE SHELL PASS (13 probe groups, "
                     "%d capabilities, 20 live-call spot checks)\n"
                     % len(EXPECTED_TOOLS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
