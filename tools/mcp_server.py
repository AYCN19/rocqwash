"""mcp_server.py - rocqwash MCP server, stdio plus optional HTTP transport (rocqwash tools/).
Purpose.  Expose the repository tool capability surface over the Model
  Context Protocol (MCP) through two transports served by one shared
  dispatcher: the newline-delimited JSON-RPC 2.0 stdio face, and the
  --http face (POST application/json on /mcp, streamable-style
  request/response; Python stdlib http.server, zero new dependencies).
  68 registered capabilities (64 standing plus the four async task
  faces); default deny for the network and heavy capabilities,
  credential zero contact, per-call timeout.
Interface.  `python -I mcp_server.py [--stdio] [--http PORT [--http-host HOST]]
  [--require-fresh] [--selftest]`; the flag gate runs before any service
  loop: --selftest exits with the frozen vectors, --help exits 0, an
  unknown flag exits 2, no flag serves stdio; --require-fresh refuses
  (exit 1) a tree behind the last fetched origin/main, naming the
  refresh command.  The service face needs ROCWASH_HOME at the repository
  root and answers one compact JSON-RPC 2.0 object per request (contract:
  docs/mcp.md; the HTTP binding and auth posture in the extended contract).
Dependencies.  Python 3 standard library only (argparse, atexit,
  base64 [upload intake], collections, hashlib [digest faces], hmac
  [selftest token gate], http.client [selftest smoke only], http.server,
  json, os, signal [POSIX tree kill], shutil [selftest temp cleanup],
  subprocess, sys, tempfile [task artifacts], time, threading);
  registered CLIs resolve under ROCWASH_HOME.
Evidence.  tests/t_mcp_face.py asserts the 68-name roster and the wire
  contract; --selftest self-proofs the frozen interface-shape and
  dispatcher round-trip vectors (initialize with the repository version
  block, tools/list, one tools/call shape, the require-fresh refusal),
  socket smoke gated behind ROCWASH_MCP_HTTP_SMOKE=1.
Exit-codes.  0 green (selftest pass, --help, stdin end of file); 1 selftest
  red, HTTP bind failure, or a --require-fresh staleness refusal; 2 usage
  error (unknown flag, out-of-range --http port); wire codes per docs/mcp.md.
"""

# Extended contract (kept outside the five-field header so the header
# stays within the 30-line budget of the annotation standard; the moved
# facts are carried over from the former header verbatim in substance):
#
# Default deny: the network and heavy capabilities (sentinel_status,
#   net_probe, ci_triage, pushci_status, claim_watch, source_fetch,
#   release_chain) fail until ROCWASH_MCP_ALLOW_NET=1; a failed tool
#   result names that variable.
# Credential zero contact: no credential store, token file or netrc path
#   is read; child stdout and stderr are captured, never merged into the
#   protocol stream; every call runs under ROCWASH_MCP_TIMEOUT (default
#   300) and a timed-out child is reported as failed.
# Async task layer (the M-U tasks faces): the four task-kind faces
#   (tasks_create/tasks_status/tasks_cancel/tasks_result) admit, poll,
#   cancel and judge slow-lane children in one background worker thread
#   per server process.  Discipline: the unfinished-task queue is bounded
#   (TASKS_QUEUE_CAP = 4; overflow is the typed TASK-QUEUE-FULL refusal,
#   never a silent drop); the same unfinished lane refuses a second
#   admission (typed TASK-LANE-BUSY); the registry is one threading.Lock
#   (a Condition on the same lock wakes the worker); a child past its
#   deadline (ROCWASH_MCP_TASKS_TIMEOUT, default 1800 s) and a
#   tasks_cancel both kill the whole process tree (Windows taskkill /T /F,
#   POSIX killpg on the child's own process group).  Honesty: every task
#   binds one artifact path (the captured-output log under the system
#   temp directory, md5 taken at finalize -- zero repository bytes) and
#   the verdict is PASS only for a done task with rc 0; a failed finish
#   (non-zero rc, spawn failure, timeout) is FAIL and a never-started or
#   cancelled task is NOT-RUN, the two never mixed.  Lane children run
#   with cwd = the repository root and PYTHONUTF8=1; the generic lane's
#   flag set is exactly the flags the target tool's registered MCP faces
#   already expose, so no withheld write face can be formed from the
#   task wire.
# Protocol elicitation face (M-U8..U10): seven write-bearing faces
#   (registry_fix, registry_regen, ai_flavor_apply_plan, release_chain,
#   source_fetch, uplink_verify, pushci_status) carry an elicitation
#   strategy {identifierParam, message} in their spec.  Every tools/call
#   to a strategy face without both control fields confirm_token and
#   confirm_identifier answers one JSON line
#   {elicitationRequired:true, challenge, identifierParam, message}
#   (the challenge is the in-process nonce) and appends a
#   challenge-issued event to the audit ledger; the re-call with
#   confirm_token = the nonce and confirm_identifier = the verbatim
#   identifierParam value releases the original call (outcome
#   confirmed); an unknown/expired (300 s TTL) nonce or a non-verbatim
#   identifier is the typed ELICITATION-REFUSED error result (outcome
#   refused-mismatch).  The nonce is single use and binds the exact
#   (tool, arguments) pair; a repeat challenge of the same arguments
#   inside the TTL is idempotent (same nonce, expiry refreshed).  Gate
#   independence (M-U9): the elicitation gate is the server-side outer
#   pre-gate in front of argument validation and the child invocation -
#   the default-deny net gate stays ahead of it (confirm fields can
#   never bypass ROCQWASH_MCP_ALLOW_NET) and the CLI's own
#   confirm_publish/deposit_id stop-gates stay in force behind it; the
#   control fields are popped before the argv build, so no child sees
#   them.  Audit ledger (M-U10): one append-only JSONL line per outcome
#   {ts, tool, args-digest, challenge, outcome} - pure facts, never a
#   self-verdict - at docs/elicitations.jsonl under ROCWASH_HOME,
#   redirectable with env ROCQWASH_ELICITATION_LOG (the suite pins it
#   at a temporary file).
# HTTP face detail: the listener binds 127.0.0.1 unless --http-host
#   widens it (trusted-network-only: the endpoint performs no
#   authentication unless ROCWASH_MCP_TOKEN is configured - then every
#   POST must carry X-ROCQWASH-TOKEN or Authorization: Bearer, else 401;
#   unconfigured prints one loud auth-disabled warning at startup and
#   stays open, never fail-closed); --http 0 binds an OS-assigned
#   ephemeral port and prints the bound port on the ready line (the
#   suite's face; a predictable port stays the operator's choice); GET
#   /mcp answers 405 with a plain hint, other methods and paths answer
#   404, and a malformed body answers a JSON-RPC parse-error object,
#   never a traceback; an internal Mcp-Session-Id response header rides
#   the streamable-style response.
# Transport resilience: --stdio --http PORT serves both faces in one
#   process, so a dead stdio pipe or a dead HTTP session costs one
#   transport, never the tool registry.
# HTTP upload face (M-U11..U13): POST /upload on the same HTTP listener,
#   an HTTP-only intake channel, never an MCP tool (the roster count is
#   untouched).  The request is one JSON object {class, data, sha256,
#   [sha256_source]}: class = the declared extension token, data = the
#   file bytes in strict standard base64, sha256 = the declared digest,
#   sha256_source = an optional second declared digest.  The ingest law:
#   a sha256 and sha256_source that are both present and disagree is the
#   typed digest-ambiguity refusal (fail-loud, never a silent pick of one
#   source); a sha256 that disagrees with the freshly computed digest of
#   the decoded bytes is the typed digest-mismatch refusal; a payload
#   past the size cap (ROCWASH_UPLOAD_MAX_BYTES, default 20 MB) is the
#   typed policy-size refusal; a class on the executable blacklist is
#   policy-executable; a class off the whitelist (.vo/.log/.json/.glob/
#   .txt) is policy-extension (the executable check runs first so the
#   sharper security reason is the one reported).  An accepted upload
#   writes the bytes to the intake directory (env ROCWASH_UPLOAD_DIR,
#   default <ROCWASH_HOME>/uploads, created on demand; on the default
#   path the repository .gitignore gains an uploads/ line when missing)
#   under the content-addressed name <sha256>.<class>, appends one
#   pure-fact ledger line {ts, class, sha256, md5, bytes, path} to
#   docs/uploads-ledger.jsonl (env ROCWASH_UPLOAD_LEDGER), and answers
#   {ok, path, md5, bytes, sha256, class} - path and digests only, never
#   the content (large payloads bypass the chat context).  The token gate
#   is the same per-request gate the /mcp face answers to, checked
#   independently per endpoint: the upload face neither bypasses the MCP
#   gate nor weakens it, and an unauthenticated POST answers 401 exactly
#   as on /mcp.  Protocol status (as-is): the upstream MCP specification
#   marks its attachment/upload face coming soon; this is the
#   repository-local HTTP face, not an MCP protocol feature, and
#   alignment with the upstream protocol is deferred until its GA.
# Server self-description: the initialize response serverInfo carries a
#   repository block next to name and version - head_sha, tag,
#   census_count, selftest_digest, each a {value, basis} pair measured at
#   initialize time (local git plumbing plus the standing census meta;
#   zero network, no remote contact).  A field that cannot be measured
#   carries an empty or null value and a basis naming the reason, so a
#   stale or unusual checkout is visible to the consumer, never guessed.
# Staleness gate: --require-fresh (opt-in, default off) measures the sync
#   offset before any service loop starts and refuses to serve a tree
#   that is behind the last fetched origin/main, or whose offset cannot
#   be measured (exit 1; the refusal names the refresh command) - the
#   flag means "serve only what is verifiably fresh".  The standalone
#   measurement face of the same offset is the repo_sync_status
#   capability (tools/repo_sync_status.py).


import argparse
import atexit
import base64
import collections
import hashlib
import hmac
import http.client
import http.server
import json
import os
import signal
import shutil
import subprocess
import sys
import tempfile
import threading
import time

PROTOCOL_VERSION_DEFAULT = "2024-11-05"
SERVER_NAME = "rocqwash-mcp"
SERVER_VERSION = "0.1.0"
DEFAULT_TIMEOUT_S = 300
ALLOW_NET_ENV = "ROCQWASH_MCP_ALLOW_NET"
TIMEOUT_ENV = "ROCQWASH_MCP_TIMEOUT"
HOME_ENV = "ROCQWASH_HOME"
# R-1 HTTP transport: the HTTP face shares the stdio dispatcher; the
# listener binds the loopback default unless --http-host widens it
# (trusted-network-only), and the socket smoke stays env-gated out of
# the default selftest.
HTTP_ENDPOINT_PATH = "/mcp"
HTTP_DEFAULT_HOST = "127.0.0.1"
HTTP_SESSION_HEADER = "Mcp-Session-Id"
HTTP_SMOKE_ENV = "ROCQWASH_MCP_HTTP_SMOKE"
AUTH_TOKEN_ENV = "ROCWASH_MCP_TOKEN"
HTTP_MAX_BODY_BYTES = 32 * 1024 * 1024
# M-U11 upload face: HTTP-only intake endpoint on the same listener,
# never an MCP tool (the roster count and EXPECTED_TOOLS stay untouched).
UPLOAD_ENDPOINT_PATH = "/upload"
UPLOAD_DIR_ENV = "ROCWASH_UPLOAD_DIR"
UPLOAD_LEDGER_ENV = "ROCWASH_UPLOAD_LEDGER"
UPLOAD_MAX_BYTES_ENV = "ROCWASH_UPLOAD_MAX_BYTES"
UPLOAD_MAX_BYTES_DEFAULT = 20 * 1024 * 1024
UPLOAD_LEDGER_PARTS = ("docs", "uploads-ledger.jsonl")
# M-U13 type/size policy: the whitelist is the only allowed family, the
# executable blacklist is defense in depth checked first so the sharper
# security reason is the one reported (a .exe upload answers
# policy-executable, never the weaker policy-extension).
UPLOAD_ALLOWED_EXTENSIONS = (".vo", ".log", ".json", ".glob", ".txt")
UPLOAD_EXECUTABLE_EXTENSIONS = (
    ".exe", ".dll", ".bat", ".cmd", ".ps1", ".psm1", ".sh", ".py", ".pyc",
    ".pyo", ".pyd", ".js", ".mjs", ".cjs", ".vbs", ".wsf", ".scr", ".com",
    ".msi", ".jar", ".rb", ".pl", ".php", ".so", ".dylib", ".elf", ".bin",
)
# Typed refusal reason codes (docs/mcp.md section 5c); bad-request and
# upload-dir-unresolved cover the request-shape and operator-env faces
# outside the five policy reasons named by the ticket.
UPLOAD_REASON_BAD_REQUEST = "bad-request"
UPLOAD_REASON_EXTENSION = "policy-extension"
UPLOAD_REASON_SIZE = "policy-size"
UPLOAD_REASON_EXECUTABLE = "policy-executable"
UPLOAD_REASON_DIGEST_MISMATCH = "digest-mismatch"
UPLOAD_REASON_DIGEST_AMBIGUITY = "digest-ambiguity"
UPLOAD_REASON_DIR_UNRESOLVED = "upload-dir-unresolved"
# Frozen selftest vector: the M2 roster (25 standing specs, six M1
# additions, eleven M2 ticket additions, the tree_audit registration
# increment, the axiom_sweep registration increment, the claim_watch
# registration increment, the v2-B audit-line batch of three:
# source_fetch, sweep_verdict, release_chain, plus the numeric-probe
# registration batch of two: numeric_probe, statement_probes, plus the
# vacgen-coq registration increment (ticket 14 work stream 1, one face:
# vacgen_coq_generate, plus the formal-audit trust-face registration
# increment of four: attest_join, frozen8, verify_vo, gate4_comment_guard
# (R2-122; the MCP faces wire existing differentiated CLIs, zero new tool
# code; the frozen8 face is an exposure-list gate carrying only its two
# read-only top-level flags), plus the capability-ratchet registration
# increment (one read/plan face over the landed nine-metric ratchet CLI
# tools/capability_ratchet.py: measure/gate/compare/selftest, the ledger
# --append face staying CLI-side), plus the repo-sync registration
# increment (one read-only local-git staleness face over the landed
# tools/repo_sync_status.py; the server-side --require-fresh flag and
# the initialize repository block hang their contracts on this
# measurement), plus the M-U async-task registration increment (four
# in-server faces of spec kind task: tasks_create, tasks_status,
# tasks_cancel, tasks_result -- no backing CLI, the slow-lane admission
# family served in-process by the shared dispatcher over a bounded
# worker queue); a roster change re-freezes this value and
# EXPECTED_TOOLS in tests/t_mcp_face.py in the same round.
# The skills/experience/memory builtin read-face registration increment
# (six faces, all zero-network, all ungated) lands the third spec kind
# "builtin" next to the two standing kinds cli/file: in-server read faces
# over the in-repo skills index, the experience index, and the memory
# root (env ROCQWASH_MEMORY_ROOT, else tests/fixtures/memory), served
# in-process by the shared dispatcher, every payload passing the
# serve-time credential scan (a hit is the typed CREDENTIAL-SCAN-REFUSAL
# error result).
SELFTEST_ROSTER_COUNT = 68

PARSE_ERROR = -32700
INVALID_REQUEST = -32600
METHOD_NOT_FOUND = -32601
INVALID_PARAMS = -32602
INTERNAL_ERROR = -32603


class InvalidParams(Exception):
    """Raised when tools/call parameters fail validation."""


def _object_schema(properties, required=()):
    """Build an inputSchema: an object with a closed property set."""
    return {
        "type": "object",
        "properties": properties,
        "required": list(required),
        "additionalProperties": False,
    }


# ---- the skills/experience/memory builtin read-face registration
# increment.  Six zero-network read faces served in-process by the shared
# dispatcher (spec kind "builtin": no subprocess, no argv build, no gate;
# the closed-schema argument guard and the home gate stay shared).  A
# serve-time credential scan rides every builtin face payload: a hit
# raises the typed SensitiveContentError and the tools/call path converts
# it into the typed CREDENTIAL-SCAN-REFUSAL error result; the payload
# itself never reaches the wire.

MEMORY_ROOT_ENV = "ROCQWASH_MEMORY_ROOT"
# The frozen scan token set: the credential value shapes the serve-time
# scan refuses on sight (GitHub classic and fine-grained PAT heads, a PEM
# private-key head, and the two key=value assignment forms).  These
# literals are the scan's own definitions, not credentials.
CREDENTIAL_SCAN_TOKENS = ("ghp_", "github_pat_", "PRIVATE KEY", "password=", "api_key=")


class SensitiveContentError(Exception):
    """Typed refusal: the serve-time credential scan hit a credential
    value shape inside a builtin face payload.  The tools/call path turns
    it into the typed CREDENTIAL-SCAN-REFUSAL error result; the payload
    never reaches the wire."""

    def __init__(self, hits):
        super(SensitiveContentError, self).__init__(", ".join(hits))
        self.hits = list(hits)


def _scan_refusal_text(hits):
    """The typed refusal body: it names the hit token shapes, never the
    payload that carried them."""
    return (
        "CREDENTIAL-SCAN-REFUSAL: this read face's payload matched credential "
        "value shapes ({0}); the content is refused and is not returned. "
        "Remove the credential from the source face, then retry."
    ).format(", ".join(hits))


def _credential_scan_or_refuse(text):
    """Serve-time desensitization scan over a builtin face payload: any
    frozen token hit raises SensitiveContentError; a clean payload passes
    through unchanged."""
    hits = [token for token in CREDENTIAL_SCAN_TOKENS if token in text]
    if hits:
        raise SensitiveContentError(hits)
    return text


def _require_bare_segment(arg_name, value):
    """Refuse any wire-supplied name/id that is not a single path segment
    (no separators, no drive colon, no dot segments): the read cannot
    traverse out of its base directory."""
    invalid = (
        not value
        or "/" in value
        or "\\" in value
        or ":" in value
        or value in (".", "..")
        or "\x00" in value
    )
    if invalid:
        raise InvalidParams(
            "Invalid params: argument '{0}' must be a bare single path "
            "segment".format(arg_name)
        )


def _builtin_read_or_none(path):
    """One UTF-8 read for a builtin face; OSError returns None so the
    caller answers a fail-loud execution result, never a traceback and
    never a guessed empty read."""
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except OSError:
        return None


def _fm_scalar(value):
    """One frontmatter scalar: strip one pair of matching quotes."""
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _parse_frontmatter(text):
    """Hand-rolled frontmatter reader for memory cards (stdlib only, no
    yaml dependency): a leading '---' block of 'key: value' scalars plus
    a nested 'metadata:' mapping; the '>' and '|' block-scalar indicators
    (with or without '-') fold their more-indented following lines.
    Returns (mapping, body_text); a card without a well-formed block
    yields ({}, text) and the caller degrades honestly."""
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    mapping = {}
    nested = None
    for i in range(1, len(lines)):
        stripped = lines[i].strip()
        if stripped == "---":
            return mapping, "\n".join(lines[i + 1:])
        if not stripped:
            continue
        if lines[i][:1] in (" ", "\t"):
            if nested is not None and ":" in stripped:
                key, _, value = stripped.partition(":")
                nested[key.strip()] = _fm_scalar(value.strip())
            continue
        if ":" not in stripped:
            continue
        key, _, value = stripped.partition(":")
        key = key.strip()
        value = value.strip()
        if value in (">", ">-", "|", "|-"):
            block = []
            j = i + 1
            while j < len(lines) and lines[j][:1] in (" ", "\t"):
                block.append(lines[j].strip())
                j += 1
            sep = "\n" if value in ("|", "|-") else " "
            mapping[key] = sep.join(block)
            nested = None
            continue
        if value == "":
            mapping[key] = {}
            nested = mapping[key]
            continue
        mapping[key] = _fm_scalar(value)
        nested = None
    return mapping, ""


def _memory_root(home):
    """The memory root as (path, basis): the ROCQWASH_MEMORY_ROOT
    environment variable when set, else the in-repo fixture root
    tests/fixtures/memory (the CI-testable default); the live memory root
    is served by pointing the variable at a CLI memories project memory
    directory."""
    raw = os.environ.get(MEMORY_ROOT_ENV, "")
    if raw:
        return raw, "environment variable {0}".format(MEMORY_ROOT_ENV)
    return (
        os.path.join(home, "tests", "fixtures", "memory"),
        "default in-repo fixture root (set {0} to serve a live memory root)".format(
            MEMORY_ROOT_ENV
        ),
    )


def _load_index(msg_id, face, rel_parts):
    """Read and parse one in-repo index JSON for a builtin face; returns
    (entries, None) on success or (None, fail-loud error result)."""
    home = os.environ.get(HOME_ENV, "")
    path = os.path.join(home, *rel_parts)
    raw = _builtin_read_or_none(path)
    if raw is None:
        return None, _tool_result(
            msg_id,
            "capability '{0}': index not found: {1}".format(face, path),
            True,
        )
    try:
        entries = json.loads(raw).get("entries")
    except ValueError as exc:
        return None, _tool_result(
            msg_id,
            "capability '{0}': index unreadable: {1} ({2})".format(face, path, exc),
            True,
        )
    if not isinstance(entries, list):
        return None, _tool_result(
            msg_id,
            "capability '{0}': index unreadable: {1} (entries is not a list)".format(
                face, path
            ),
            True,
        )
    return entries, None


def _face_skills_list(msg_id, arguments):
    """skills_list: the skill roster at progressive disclosure - per skill
    the name and its two one-line summaries verbatim from the index,
    never a body; the index is cross-checked against the skills/
    directory, every mismatch counted loud in the payload."""
    del arguments  # the closed schema carries no parameters on this face
    entries, err = _load_index(msg_id, "skills_list", ("skills", "_index.json"))
    if err is not None:
        return err
    home = os.environ.get(HOME_ENV, "")
    skills_dir = os.path.join(home, "skills")
    try:
        disk = set(
            name
            for name in os.listdir(skills_dir)
            if os.path.isfile(os.path.join(skills_dir, name, "SKILL.md"))
        )
    except OSError as exc:
        return _tool_result(
            msg_id,
            "capability 'skills_list': skills directory unreadable: {0} ({1})".format(
                skills_dir, exc
            ),
            True,
        )
    listed = []
    in_index = set()
    unparsable = 0
    for entry in entries:
        if not isinstance(entry, dict):
            unparsable += 1
            continue
        name = entry.get("name")
        if not isinstance(name, str) or not name:
            unparsable += 1
            continue
        in_index.add(name)
        listed.append(
            {
                "name": name,
                "summaryZh": entry.get("summaryZh", ""),
                "summaryEn": entry.get("summaryEn", ""),
            }
        )
    payload = {
        "schema": "rocqwash-skills-list/1",
        "count": len(listed),
        "skills": listed,
        "unparsable_entries": unparsable,
        "cross_check": {
            "in_index_missing_on_disk": sorted(in_index - disk),
            "on_disk_missing_in_index": sorted(disk - in_index),
        },
    }
    return _tool_result(
        msg_id,
        _credential_scan_or_refuse(
            json.dumps(payload, ensure_ascii=False, sort_keys=True)
        ),
        False,
    )


def _face_skills_get(msg_id, arguments):
    """skills_get: the full SKILL.md text of one skill by name, resolved
    inside the skills/ directory only."""
    name = arguments["name"]
    _require_bare_segment("name", name)
    home = os.environ.get(HOME_ENV, "")
    path = os.path.join(home, "skills", name, "SKILL.md")
    text = _builtin_read_or_none(path)
    if text is None:
        return _tool_result(
            msg_id,
            "capability 'skills_get': SKILL.md not found for skill '{0}': {1}".format(
                name, path
            ),
            True,
        )
    return _tool_result(msg_id, _credential_scan_or_refuse(text), False)


def _face_exp_list(msg_id, arguments):
    """exp_list: index-level experience card rows with the optional tag
    and type filters (both optional, AND-composed); a zero-count result
    is a legal outcome, never an error."""
    entries, err = _load_index(msg_id, "exp_list", ("experience", "_index.json"))
    if err is not None:
        return err
    tag = arguments.get("tag")
    ctype = arguments.get("type")
    rows = []
    unparsable = 0
    for entry in entries:
        if not isinstance(entry, dict):
            unparsable += 1
            continue
        if tag is not None and tag not in (entry.get("tags") or []):
            continue
        if ctype is not None and entry.get("type") != ctype:
            continue
        rows.append(entry)
    payload = {
        "schema": "rocqwash-exp-list/1",
        "count": len(rows),
        "total": len(entries),
        "filters": {"tag": tag, "type": ctype},
        "unparsable_entries": unparsable,
        "entries": rows,
    }
    return _tool_result(
        msg_id,
        _credential_scan_or_refuse(
            json.dumps(payload, ensure_ascii=False, sort_keys=True)
        ),
        False,
    )


def _face_exp_get(msg_id, arguments):
    """exp_get: the full text of one experience card by id, read at the
    index entry's path resolved inside the repository root only."""
    card_id = arguments["id"]
    entries, err = _load_index(msg_id, "exp_get", ("experience", "_index.json"))
    if err is not None:
        return err
    entry = next(
        (e for e in entries if isinstance(e, dict) and e.get("id") == card_id),
        None,
    )
    if entry is None:
        return _tool_result(
            msg_id,
            "capability 'exp_get': card id not found in the experience index: "
            "{0}".format(card_id),
            True,
        )
    rel = entry.get("path")
    if not isinstance(rel, str) or not rel:
        return _tool_result(
            msg_id,
            "capability 'exp_get': index entry for '{0}' carries no path".format(
                card_id
            ),
            True,
        )
    home_abs = os.path.abspath(os.environ.get(HOME_ENV, ""))
    full = os.path.abspath(os.path.join(home_abs, rel))
    if full != home_abs and not full.startswith(home_abs + os.sep):
        return _tool_result(
            msg_id,
            "capability 'exp_get': index path escapes the repository root: "
            "{0}".format(rel),
            True,
        )
    text = _builtin_read_or_none(full)
    if text is None:
        return _tool_result(
            msg_id,
            "capability 'exp_get': card file not found: {0}".format(full),
            True,
        )
    return _tool_result(msg_id, _credential_scan_or_refuse(text), False)


def _face_memory_list(msg_id, arguments):
    """memory_list: per-card frontmatter summaries only (id, name, type,
    description) - the privacy boundary: this face never returns a card
    body; bodies ride memory_get."""
    del arguments  # the closed schema carries no parameters on this face
    home = os.environ.get(HOME_ENV, "")
    root, basis = _memory_root(home)
    if not os.path.isdir(root):
        return _tool_result(
            msg_id,
            "capability 'memory_list': memory root not found: {0} "
            "(basis: {1})".format(root, basis),
            True,
        )
    try:
        names = sorted(os.listdir(root))
    except OSError as exc:
        return _tool_result(
            msg_id,
            "capability 'memory_list': memory root unreadable: {0} ({1})".format(
                root, exc
            ),
            True,
        )
    cards = []
    unreadable = 0
    non_card_files = 0
    for name in names:
        path = os.path.join(root, name)
        if not os.path.isfile(path):
            non_card_files += 1
            continue
        if not name.endswith(".md"):
            non_card_files += 1
            continue
        card_id = name[:-3]
        text = _builtin_read_or_none(path)
        if text is None:
            unreadable += 1
            cards.append(
                {
                    "id": card_id,
                    "name": card_id,
                    "type": "unknown",
                    "description": "",
                    "read": "failed",
                }
            )
            continue
        mapping, _body = _parse_frontmatter(text)
        meta = mapping.get("metadata")
        if not isinstance(meta, dict):
            meta = {}
        cards.append(
            {
                "id": card_id,
                "name": mapping.get("name", card_id),
                "type": meta.get("type", "unknown"),
                "description": mapping.get("description", ""),
            }
        )
    payload = {
        "schema": "rocqwash-memory-list/1",
        "root": root,
        "root_basis": basis,
        "count": len(cards),
        "unreadable_cards": unreadable,
        "non_card_files": non_card_files,
        "body_face": "withheld: this list face never returns card bodies; bodies ride memory_get",
        "cards": cards,
    }
    return _tool_result(
        msg_id,
        _credential_scan_or_refuse(
            json.dumps(payload, ensure_ascii=False, sort_keys=True)
        ),
        False,
    )


def _face_memory_get(msg_id, arguments):
    """memory_get: the full text of one memory card by id under the
    memory root, the payload passing the serve-time credential scan
    before it may reach the wire."""
    card_id = arguments["id"]
    _require_bare_segment("id", card_id)
    home = os.environ.get(HOME_ENV, "")
    root, basis = _memory_root(home)
    path = os.path.join(root, card_id + ".md")
    text = _builtin_read_or_none(path)
    if text is None:
        return _tool_result(
            msg_id,
            "capability 'memory_get': memory card not found: {0} "
            "(root basis: {1})".format(path, basis),
            True,
        )
    return _tool_result(msg_id, _credential_scan_or_refuse(text), False)


# ---- M-U async task layer (the tasks faces).  Four in-server faces of
# spec kind "task": tasks_create (slow-lane admission), tasks_status
# (poll), tasks_cancel (tree kill), tasks_result (terminal verdict).
# Like the builtin read faces they are served in-process by the shared
# dispatcher, but they are not read faces: tasks_create returns one
# taskId immediately and a daemon worker thread later spawns the lane
# child (cwd = the repository root, PYTHONUTF8=1 forced, captured pipes
# drained while the child runs), so a call never blocks on lane work.
# Discipline (M-U7): the unfinished-task queue is bounded
# (TASKS_QUEUE_CAP; overflow is the typed TASK-QUEUE-FULL refusal, never
# a silent drop), the same unfinished lane refuses a second admission
# (typed TASK-LANE-BUSY), the registry is guarded by one threading.Lock
# (a threading.Condition on the same lock wakes the worker), a child
# past its deadline (ROCWASH_MCP_TASKS_TIMEOUT, default
# TASKS_DEFAULT_TIMEOUT_S) dies by the whole-tree kill (Windows
# taskkill /T /F, POSIX killpg on the child's own process group) and
# lands failed with the reason naming timeout, and tasks_cancel kills
# the tree the same way.  Honesty (M-U6): every task binds one artifact
# path (the captured-output log under the system temp directory -- zero
# repository bytes) with its md5 taken at finalize, the verdict is PASS
# only for a done task with rc 0, every failed finish is FAIL, and the
# never-started / cancelled states are NOT-RUN -- NOT-RUN and failed
# never mix.  Routing (M-U5): the four named lanes
# (ratchet_measure / meta_selftests / run_tests / vacgen_batch) are the
# recommended route for all long-running lane work; the generic lane
# runs one registered tools/ CLI face of this server with only the flags
# its own registered MCP faces already expose, so no withheld write face
# can be formed from the task wire.  Typed guard refusals ride the
# shared -32602 wire code with the token in the message
# (TASK-LANE-UNKNOWN, TASK-LANE-BUSY, TASK-QUEUE-FULL, TASK-TOOL-CONFLICT,
# TASK-ARGS-CONFLICT, TASK-ARGS-FLAG, TASK-ARGS-EMPTY, TASK-TOOL-UNKNOWN,
# TASK-NET-GATED, TASK-UNKNOWN-ID, TASK-NOT-CANCELLABLE,
# TASK-NOT-TERMINAL).

TASKS_QUEUE_CAP = 4
TASKS_DEFAULT_TIMEOUT_S = 1800
TASKS_TIMEOUT_ENV = "ROCQWASH_MCP_TASKS_TIMEOUT"
TASKS_STDOUT_TAIL_CHARS = 2048
# Per-server-process artifact root: two servers mint the same tsk_ serials,
# so the pid-qualified subdirectory keeps one process from overwriting
# another's bound artifact (the md5 binding stays byte-true per process).
TASKS_ARTIFACT_DIR = os.path.join(
    tempfile.gettempdir(), "rocqwash-task-artifacts", str(os.getpid())
)
TASKS_TERMINAL_STATES = ("done", "failed", "cancelled", "not-run")

# The registry: one lock guards the task table, the admission counter
# and every state transition; the Condition on the same lock wakes the
# worker when a task is admitted or cancelled.
_TASKS_LOCK = threading.Lock()
_TASKS_COND = threading.Condition(_TASKS_LOCK)
_TASKS = {}
_TASKS_QUEUE = collections.deque()
_TASKS_COUNTER = 0
_TASKS_WORKER = None
_TASKS_SHUTDOWN = False

# The frozen slow-lane table (the M-U5 route): each named lane fixes its
# whole child command line; only the generic lane takes a caller-named
# tool and only the generic and vacgen_batch lanes take caller args.
_TASKS_LANES = (
    "ratchet_measure",
    "meta_selftests",
    "run_tests",
    "vacgen_batch",
    "generic",
)


def _tasks_lane_argv(lane, home, tool, args_tail):
    """Build the child command line for one admitted lane task (M-U5).

    Named lanes pin their whole command line; generic resolves the
    registered face's underlying CLI under the repository root; the
    caller args tail rides only where the lane law allows it."""
    if lane == "ratchet_measure":
        return [
            sys.executable, "-I",
            os.path.join(home, "tools", "capability_ratchet.py"),
            "--measure",
        ]
    if lane == "meta_selftests":
        return [
            sys.executable, "-I", "-B",
            os.path.join(home, "tests", "test_tool_selftests.py"),
        ]
    if lane == "run_tests":
        return ["bash", os.path.join("tests", "run_tests.sh")]
    if lane == "vacgen_batch":
        return [sys.executable, "-I", os.path.join(home, "tools", "vacgen.py")] + list(args_tail)
    if lane == "generic":
        cli_path = os.path.join(home, TOOLS_BY_NAME[tool]["cli"])
        return [sys.executable, "-I", cli_path] + list(args_tail)
    raise InvalidParams(
        "TASK-LANE-UNKNOWN: lane '{0}' is not one of: {1}".format(
            lane, ", ".join(_TASKS_LANES)
        )
    )


def _tasks_registered_flags(tool):
    """The flag set the target tool's registered MCP faces already expose:
    the union of its arg_map value flags (positional '@N' rows carry no
    flag token).  A task can never pass a flag outside its tool's
    registered exposure surface, so no withheld write face can be
    formed from the task wire."""
    spec = TOOLS_BY_NAME.get(tool)
    if spec is None:
        return set()
    return {flag for _key, flag in spec.get("arg_map", ()) if not flag.startswith("@")}


def _tasks_vacgen_batch_flags():
    """The vacgen_batch lane's allowed flag family: the union of the two
    registered vacgen.py faces (vacgen_generate, statement_probes), which
    is the registered exposure surface of tools/vacgen.py (the
    --in/--out family rides here)."""
    flags = set()
    for name in ("vacgen_generate", "statement_probes"):
        flags |= _tasks_registered_flags(name)
    return flags


def _tasks_check_args(lane, flags_allowed, args):
    """Validate one caller args array for the lanes that take one: every
    item is a non-empty string; a flag item (leading dash) must already
    be exposed on the lane's registered face set.  Values pass through.
    Returns the argv tail."""
    tail = []
    for item in args:
        if item == "":
            raise InvalidParams(
                "TASK-ARGS-EMPTY: lane '{0}' refuses an empty args item".format(lane)
            )
        if item.startswith("-") and item not in flags_allowed:
            raise InvalidParams(
                "TASK-ARGS-FLAG: lane '{0}' refuses flag '{1}'; only flags already "
                "exposed on the tool's registered MCP faces may be passed".format(
                    lane, item
                )
            )
        tail.append(item)
    return tail


def _tasks_admit_locked(lane):
    """Admission law under the held registry lock: the same unfinished
    lane refuses a second admission (TASK-LANE-BUSY) and the unfinished
    queue is bounded (TASK-QUEUE-FULL; cap TASKS_QUEUE_CAP).  Both are
    typed refusals, never a silent drop."""
    unfinished = 0
    unfinished_lanes = set()
    for record in _TASKS.values():
        if record["status"] in ("queued", "running"):
            unfinished += 1
            unfinished_lanes.add(record["lane"])
    if lane in unfinished_lanes:
        raise InvalidParams(
            "TASK-LANE-BUSY: lane '{0}' already has an unfinished task; poll it "
            "with tasks_status or cancel it with tasks_cancel before admitting "
            "another".format(lane)
        )
    if unfinished >= TASKS_QUEUE_CAP:
        raise InvalidParams(
            "TASK-QUEUE-FULL: {0} unfinished tasks already fill the bounded "
            "queue (cap {1}); drain one with tasks_status/tasks_result before "
            "admitting another".format(unfinished, TASKS_QUEUE_CAP)
        )


def _tasks_ensure_worker_locked():
    """Start the daemon slow-lane worker on first admission (registry lock
    held); one worker thread serves the whole process."""
    global _TASKS_WORKER
    if _TASKS_WORKER is not None and _TASKS_WORKER.is_alive():
        return _TASKS_WORKER
    _TASKS_WORKER = threading.Thread(
        target=_tasks_worker, name="rocqwash-tasks-worker", daemon=True
    )
    _TASKS_WORKER.start()
    atexit.register(_tasks_shutdown)
    return _TASKS_WORKER


def _tasks_spawn(argv, home):
    """Spawn one lane child: cwd = the repository root, PYTHONUTF8=1
    forced into the child environment, stdin = DEVNULL, captured pipes,
    and on POSIX the child leads its own process group (start_new_session)
    so the tree kill reaches every descendant."""
    env = dict(os.environ)
    env["PYTHONUTF8"] = "1"
    kwargs = {}
    if os.name != "nt":
        kwargs["start_new_session"] = True
    return subprocess.Popen(
        argv,
        cwd=home,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
        **kwargs
    )


def _tasks_kill_tree(pid):
    """Kill one whole child process tree: Windows taskkill /T /F on the
    pid, POSIX killpg SIGKILL on the child's own process group.  An
    already-dead target is success, never an error."""
    if os.name == "nt":
        try:
            subprocess.run(
                ["taskkill", "/T", "/F", "/PID", str(pid)],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
                timeout=15,
            )
        except (OSError, subprocess.TimeoutExpired):
            pass
    else:
        try:
            os.killpg(os.getpgid(pid), signal.SIGKILL)
        except (OSError, ProcessLookupError, PermissionError):
            pass


def _tasks_timeout_s():
    """The per-child deadline (M-U7): ROCWASH_MCP_TASKS_TIMEOUT when it
    parses to a positive integer, else the 1800 s default."""
    raw = os.environ.get(TASKS_TIMEOUT_ENV, "")
    if not raw:
        return TASKS_DEFAULT_TIMEOUT_S
    try:
        value = int(raw)
    except ValueError:
        _log("invalid {0}={1!r}; using default {2}s".format(
            TASKS_TIMEOUT_ENV, raw, TASKS_DEFAULT_TIMEOUT_S))
        return TASKS_DEFAULT_TIMEOUT_S
    return value if value > 0 else TASKS_DEFAULT_TIMEOUT_S


def _tasks_tail(text):
    """The stdout tail bound into the result face: at most the last
    TASKS_STDOUT_TAIL_CHARS characters of child stdout."""
    if not text:
        return ""
    return text[-TASKS_STDOUT_TAIL_CHARS:]


def _tasks_verdict(status, rc):
    """The verdict law (M-U6): PASS only for a done task with rc 0; every
    failed finish (non-zero rc, spawn failure, the timeout tree kill) is
    FAIL -- never a false PASS; the never-started and cancelled states
    are NOT-RUN.  NOT-RUN and failed never mix."""
    if status == "done" and rc == 0:
        return "PASS"
    if status in ("cancelled", "not-run"):
        return "NOT-RUN"
    return "FAIL"


def _tasks_finalize(record, rc, status, reason, out, err):
    """Finalize one task from the worker side: fill whatever the cancel /
    shutdown paths left unset (status, rc, reason, ended_at), write the
    artifact log once (child stdout, then the stderr section, then the
    server note), take its md5 over the exact written bytes, and store
    the stdout tail.  A never-started (not-run) task binds no artifact.
    Idempotent; the registry lock is held for the whole body."""
    with _TASKS_COND:
        if record["status"] in ("queued", "running"):
            record["status"] = status
        if record["status"] == "cancelled":
            # The OS return code of a tree kill is the killer's artifact,
            # not the child's verdict: a cancelled task carries rc null.
            rc = None
        if record["rc"] is None and rc is not None:
            record["rc"] = rc
        if record["reason"] is None and reason is not None:
            record["reason"] = reason
        if record["ended_at"] is None:
            record["ended_at"] = time.monotonic()
        if record["status"] != "not-run" and record["artifact_path"] is None:
            body = out if out else "(no stdout)\n"
            if err:
                body += "--- stderr ---\n" + err
            if record["reason"]:
                body += "--- server note ---\n" + record["reason"] + "\n"
            data = body.encode("utf-8")
            os.makedirs(TASKS_ARTIFACT_DIR, exist_ok=True)
            artifact_path = os.path.join(TASKS_ARTIFACT_DIR, record["taskId"] + ".log")
            with open(artifact_path, "wb") as handle:
                handle.write(data)
            record["artifact_path"] = artifact_path
            record["md5"] = hashlib.md5(data).hexdigest()
            record["stdout_tail"] = _tasks_tail(out)


def _tasks_public(task_id):
    """The closed public projection of one task record (no argv, no raw
    buffers, no live process handles), read under the registry lock.
    None when the id is unknown to this server process."""
    with _TASKS_LOCK:
        record = _TASKS.get(task_id)
        if record is None:
            return None
        now = time.monotonic()
        started = record["started_at"]
        ended = record["ended_at"]
        elapsed = (ended if ended is not None else now) - (
            started if started is not None else record["created_at"]
        )
        return {
            "taskId": task_id,
            "lane": record["lane"],
            "status": record["status"],
            "elapsed": round(elapsed, 3),
            "rc": record["rc"],
            "artifactPath": record["artifact_path"],
            "md5": record["md5"],
            "stdoutTail": record["stdout_tail"],
            "reason": record["reason"],
        }


def _tasks_worker():
    """The daemon slow-lane worker: pop one queued task, spawn its child,
    drain the child pipes while it runs, watch the deadline, and
    finalize the record.  Exits when the shutdown flag is set."""
    while True:
        with _TASKS_COND:
            task_id = None
            while task_id is None:
                if _TASKS_SHUTDOWN:
                    return
                while _TASKS_QUEUE:
                    candidate = _TASKS_QUEUE.popleft()
                    record = _TASKS.get(candidate)
                    if record is not None and record["status"] == "queued":
                        task_id = candidate
                        break
                if task_id is None:
                    _TASKS_COND.wait(timeout=0.5)
            record = _TASKS[task_id]
            record["status"] = "running"
            record["started_at"] = time.monotonic()
            argv = list(record["argv"])
        home = os.environ.get(HOME_ENV, os.getcwd())
        proc = None
        spawn_error = None
        try:
            proc = _tasks_spawn(argv, home)
        except OSError as exc:
            spawn_error = str(exc)
        if proc is None:
            _tasks_finalize(
                record, None, "failed",
                "spawn failed: {0}".format(spawn_error), "", "",
            )
            continue
        with _TASKS_LOCK:
            record["proc"] = proc
            killed_early = record["status"] == "cancelled"
        if killed_early:
            # Cancelled between the running flip and the spawn: kill the
            # fresh child at once and let the finalize face land the
            # cancelled state.
            _tasks_kill_tree(proc.pid)
        sink_out = []
        sink_err = []

        def _drain(handle, sink):
            """One pipe drainer: read the child stream to EOF so the pipe
            never fills and blocks the child."""
            try:
                sink.append(handle.read().decode("utf-8", "replace"))
            except (OSError, ValueError):
                sink.append("")

        drain_out = threading.Thread(target=_drain, args=(proc.stdout, sink_out), daemon=True)
        drain_err = threading.Thread(target=_drain, args=(proc.stderr, sink_err), daemon=True)
        drain_out.start()
        drain_err.start()
        timeout_s = _tasks_timeout_s()
        deadline = time.monotonic() + timeout_s
        rc = None
        timed_out = False
        while True:
            try:
                rc = proc.wait(timeout=0.2)
                break
            except subprocess.TimeoutExpired:
                pass
            if time.monotonic() >= deadline:
                timed_out = True
                _tasks_kill_tree(proc.pid)
                try:
                    rc = proc.wait(timeout=15)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    rc = proc.wait(timeout=15)
                break
        for drain in (drain_out, drain_err):
            drain.join(timeout=15)
        out = sink_out[0] if sink_out else ""
        err = sink_err[0] if sink_err else ""
        if timed_out:
            _tasks_finalize(
                record, None, "failed",
                "timeout after {0}s: process tree killed".format(timeout_s),
                out, err,
            )
        else:
            _tasks_finalize(
                record, rc,
                "cancelled" if record["status"] == "cancelled" else ("done" if rc == 0 else "failed"),
                None, out, err,
            )


def _tasks_shutdown():
    """Kill every running lane child and drain the queue (queued tasks
    become the honest not-run state); idempotent, safe from any thread.
    The stdio loop calls it at stdin EOF and atexit carries the same
    face for the HTTP transport and abnormal exits."""
    kill_pids = []
    with _TASKS_COND:
        _TASKS_SHUTDOWN = True
        for record in _TASKS.values():
            if record["status"] == "queued":
                record["status"] = "not-run"
                record["reason"] = "not-run: server shutdown before the lane child started"
                record["ended_at"] = time.monotonic()
            elif record["status"] == "running":
                proc = record.get("proc")
                if proc is not None and proc.poll() is None:
                    kill_pids.append(proc.pid)
                    record["status"] = "cancelled"
                    record["reason"] = "cancelled: server shutdown killed the process tree"
                    record["ended_at"] = time.monotonic()
        _TASKS_QUEUE.clear()
        _TASKS_COND.notify_all()
    for pid in kill_pids:
        _tasks_kill_tree(pid)


def _face_tasks_create(msg_id, arguments):
    """tasks_create: validate the lane, admit under the bounded queue,
    return the taskId immediately; the worker spawns the lane child in
    the background."""
    lane = arguments["lane"]
    tool = arguments.get("tool")
    args = arguments.get("args", [])
    if lane not in _TASKS_LANES:
        raise InvalidParams(
            "TASK-LANE-UNKNOWN: lane '{0}' is not one of: {1}".format(
                lane, ", ".join(_TASKS_LANES)
            )
        )
    if lane == "generic":
        if not tool:
            raise InvalidParams(
                "TASK-TOOL-UNKNOWN: the generic lane requires the registered "
                "tool name argument"
            )
        spec = TOOLS_BY_NAME.get(tool)
        if spec is None or spec.get("kind") != "cli":
            raise InvalidParams(
                "TASK-TOOL-UNKNOWN: '{0}' is not a registered tools/ CLI face "
                "of this server".format(tool)
            )
        if spec.get("net_gated") and os.environ.get(ALLOW_NET_ENV) != "1":
            raise InvalidParams(
                "TASK-NET-GATED: '{0}' is a default-deny network face; the "
                "generic lane refuses it unless {1}=1 is set (the same "
                "security face as the sync call)".format(tool, ALLOW_NET_ENV)
            )
        args_tail = _tasks_check_args(lane, _tasks_registered_flags(tool), args)
    elif lane == "vacgen_batch":
        if tool:
            raise InvalidParams(
                "TASK-TOOL-CONFLICT: the vacgen_batch lane pins its own CLI; "
                "no tool argument"
            )
        args_tail = _tasks_check_args(lane, _tasks_vacgen_batch_flags(), args)
    else:
        if tool:
            raise InvalidParams(
                "TASK-TOOL-CONFLICT: lane '{0}' pins its own command; no tool "
                "argument".format(lane)
            )
        if args:
            raise InvalidParams(
                "TASK-ARGS-CONFLICT: lane '{0}' takes no args argument".format(lane)
            )
        args_tail = []
    home = os.environ.get(HOME_ENV, "")
    argv = _tasks_lane_argv(lane, home, tool, args_tail)
    global _TASKS_COUNTER
    with _TASKS_COND:
        _tasks_admit_locked(lane)
        _TASKS_COUNTER += 1
        task_id = "tsk_{0:04d}".format(_TASKS_COUNTER)
        record = {
            "taskId": task_id,
            "lane": lane,
            "argv": argv,
            "status": "queued",
            "created_at": time.monotonic(),
            "started_at": None,
            "ended_at": None,
            "rc": None,
            "reason": None,
            "artifact_path": None,
            "md5": None,
            "stdout_tail": "",
            "proc": None,
        }
        _TASKS[task_id] = record
        _TASKS_QUEUE.append(task_id)
        _tasks_ensure_worker_locked()
        _TASKS_COND.notify_all()
    body = {"taskId": task_id, "lane": lane, "status": "queued"}
    return _tool_result(msg_id, json.dumps(body, sort_keys=True), False)


def _face_tasks_status(msg_id, arguments):
    """tasks_status: the poll face -- one JSON line with the status, the
    elapsed seconds, the rc (null until a real child exit is known) and
    the bound artifact path (M-U6: not-run and failed never mix)."""
    snap = _tasks_public(arguments["taskId"])
    if snap is None:
        raise InvalidParams(
            "TASK-UNKNOWN-ID: no task '{0}' is registered in this server "
            "process".format(arguments["taskId"])
        )
    body = {
        key: snap[key]
        for key in ("taskId", "lane", "status", "elapsed", "rc", "artifactPath", "reason")
    }
    return _tool_result(msg_id, json.dumps(body, sort_keys=True), False)


def _face_tasks_cancel(msg_id, arguments):
    """tasks_cancel: flip the record first (cancelled / not-run under the
    registry lock), then kill the whole process tree; the worker observes
    the dead child and finalizes."""
    task_id = arguments["taskId"]
    was_running = False
    pid = None
    with _TASKS_COND:
        record = _TASKS.get(task_id)
        if record is None:
            raise InvalidParams(
                "TASK-UNKNOWN-ID: no task '{0}' is registered in this server "
                "process".format(task_id)
            )
        status = record["status"]
        if status in TASKS_TERMINAL_STATES:
            raise InvalidParams(
                "TASK-NOT-CANCELLABLE: task '{0}' is already terminal ({1})".format(
                    task_id, status
                )
            )
        if status == "queued":
            record["status"] = "not-run"
            record["reason"] = "not-run: cancelled while queued; the lane child never started"
            record["ended_at"] = time.monotonic()
            _TASKS_COND.notify_all()
        else:
            was_running = True
            record["status"] = "cancelled"
            record["reason"] = "cancelled: process tree killed by tasks_cancel"
            proc = record.get("proc")
            pid = proc.pid if proc is not None and proc.poll() is None else None
    if was_running and pid is not None:
        _tasks_kill_tree(pid)
    snap = _tasks_public(task_id)
    body = {key: snap[key] for key in ("taskId", "lane", "status", "reason")}
    return _tool_result(msg_id, json.dumps(body, sort_keys=True), False)


def _face_tasks_result(msg_id, arguments):
    """tasks_result: the terminal-verdict face -- rc, verdict (M-U6 law:
    PASS only for done with rc 0), artifact path, md5 and the <=2KB
    stdout tail; a queued or running task is the typed
    TASK-NOT-TERMINAL refusal."""
    task_id = arguments["taskId"]
    snap = _tasks_public(task_id)
    if snap is None:
        raise InvalidParams(
            "TASK-UNKNOWN-ID: no task '{0}' is registered in this server "
            "process".format(task_id)
        )
    if snap["status"] in ("queued", "running"):
        raise InvalidParams(
            "TASK-NOT-TERMINAL: task '{0}' is still {1}; tasks_result answers "
            "terminal states only".format(task_id, snap["status"])
        )
    body = {
        "taskId": task_id,
        "lane": snap["lane"],
        "status": snap["status"],
        "rc": snap["rc"],
        "verdict": _tasks_verdict(snap["status"], snap["rc"]),
        "artifactPath": snap["artifactPath"],
        "md5": snap["md5"],
        "stdoutTail": snap["stdoutTail"],
        "reason": snap["reason"],
    }
    return _tool_result(msg_id, json.dumps(body, sort_keys=True), False)


TOOL_SPECS = [
    {
        "name": "sentinel_status",
        "kind": "cli",
        "cli": os.path.join("tools", "cw_sentinel.py"),
        "net_gated": True,
        "fixed_args": ["--once"],
        "arg_map": (
            ("watch_repo", "--watch-repo"),
            ("branch", "--branch"),
            ("state_file", "--state-file"),
            ("timeout", "--timeout"),
            ("sleep_scale", "--sleep-scale"),
        ),
        "schema": _object_schema(
            {
                "watch_repo": {"type": "string", "description": "repository path to watch; CLI flag --watch-repo"},
                "branch": {"type": "string", "description": "branch to watch; CLI flag --branch"},
                "state_file": {"type": "string", "description": "sentinel state file path; CLI flag --state-file"},
                "timeout": {"type": "number", "description": "per step timeout in seconds; CLI flag --timeout"},
                "sleep_scale": {"type": "number", "description": "sleep scale factor; CLI flag --sleep-scale"},
            }
        ),
        "description": (
            "Run one watch round of the resident sentinel over a repo, ledgers and the "
            "build log (tools/cw_sentinel.py --once, event stream output). Default deny: "
            "the tool carries a non-zero network face in CAPABILITY-INDEX; requires "
            "ROCQWASH_MCP_ALLOW_NET=1."
        ),
    },
    {
        "name": "net_probe",
        "kind": "cli",
        "cli": os.path.join("tools", "net_probe.py"),
        "net_gated": True,
        "fixed_args": [],
        "arg_map": (
            ("endpoints", "--endpoints"),
            ("rounds", "--rounds"),
            ("interval", "--interval"),
            ("stable_window", "--stable-window"),
            ("seed", "--seed"),
        ),
        "schema": _object_schema(
            {
                "endpoints": {"type": "string", "description": "comma separated endpoint list; CLI flag --endpoints"},
                "rounds": {"type": "integer", "description": "number of probe rounds; CLI flag --rounds"},
                "interval": {"type": "number", "description": "seconds between rounds; CLI flag --interval"},
                "stable_window": {
                    "type": "integer",
                    "description": "consecutive all-pass rounds for a stable window; CLI flag --stable-window",
                },
                "seed": {"type": "integer", "description": "jitter seed; CLI flag --seed"},
            }
        ),
        "description": (
            "Probe bare GET reachability over endpoints for N rounds with a two round "
            "stable window rule (tools/net_probe.py). Default deny: network probing is "
            "the tool's own subject; requires ROCQWASH_MCP_ALLOW_NET=1."
        ),
    },
    {
        "name": "baselinediff",
        "kind": "cli",
        "cli": os.path.join("tools", "baseline_diff.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("old", "@0"),
            ("new", "@1"),
            ("json_out", "--json"),
            ("md_out", "--md"),
        ),
        "schema": _object_schema(
            {
                "old": {"type": "string", "description": "path of the old baseline JSON file (positional OLD)"},
                "new": {"type": "string", "description": "path of the new baseline JSON file (positional NEW)"},
                "json_out": {"type": "string", "description": "write the JSON report to this path; CLI flag --json"},
                "md_out": {"type": "string", "description": "write the markdown report to this path; CLI flag --md"},
            },
            required=("old", "new"),
        ),
        "description": (
            "Compare two baseline JSON files and report additions and removals "
            "(tools/baseline_diff.py OLD NEW, JSON and markdown output). Zero network face."
        ),
    },
    {
        "name": "ci_triage",
        "kind": "cli",
        "cli": os.path.join("tools", "ci_triage.py"),
        "net_gated": True,
        "fixed_args": [],
        "arg_map": (
            ("repo", "--repo"),
            ("run", "--run"),
            ("logs", "--logs"),
            ("offline", "--offline"),
            ("timeout", "--timeout"),
            ("retry_max", "--retry-max"),
        ),
        "schema": _object_schema(
            {
                "repo": {"type": "string", "description": "repository slug for the CI query; CLI flag --repo"},
                "run": {"type": "integer", "description": "CI run number to triage; CLI flag --run"},
                "logs": {"type": "boolean", "description": "include fetched log dumps in the output; bare CLI flag --logs"},
                "offline": {"type": "string", "description": "path to a jobs JSON file to triage from local input instead of fetching (CLI --offline JOBS.json)"},
                "timeout": {"type": "number", "description": "network timeout in seconds; CLI flag --timeout"},
                "retry_max": {"type": "integer", "description": "maximum retries; CLI flag --retry-max"},
            }
        ),
        "description": (
            "Fetch and triage logs of failing CI runs and emit a verdict (tools/ci_triage.py). "
            "Default deny: requires ROCQWASH_MCP_ALLOW_NET=1; the gate is tool level, so "
            "--offline calls are gated here too."
        ),
    },
    {
        "name": "vacgen_generate",
        "kind": "cli",
        "cli": os.path.join("tools", "vacgen.py"),
        "net_gated": False,
        "fixed_args": [],
        # Full MCP flag face of tools/vacgen.py (21 flags, argparse
        # declaration order).  Count convention (baseline 20/23, unchanged
        # by the cast-repair work stream): the argparse face now holds 24
        # add_argument sites; the 3 mode flags stay outside this schema on
        # purpose (--from-statements/--from-repo ride the statement_probes
        # MCP face, --selftest is not exposed), so 24 - 3 = 21 here.  The
        # micro-ticket expanded this schema from the previous 11-flag
        # subset; the cast-repair work stream appended the opt-in
        # allow_bare_type_limb W5 waiver flag; properties and arg_map stay
        # one-to-one.
        "arg_map": (
            ("input", "--in"),
            ("out", "--out"),
            ("toolchain", "--toolchain"),
            ("snapshot", "--snapshot"),
            ("audit_id", "--audit-id"),
            ("name", "--name"),
            ("worktree", "--worktree"),
            ("lake", "--lake"),
            ("guard", "--guard"),
            ("core", "--core"),
            ("force", "--force"),
            ("taxonomy", "--taxonomy"),
            ("preflight_all", "--preflight-all"),
            ("census", "--census"),
            ("root", "--root"),
            ("cluster_table", "--cluster-table"),
            ("report", "--report"),
            ("exp_draft", "--exp-draft"),
            ("verify_anchors", "--verify-anchors"),
            ("mathlib", "--mathlib"),
            ("allow_bare_type_limb", "--allow-bare-type-limb"),
        ),
        "schema": _object_schema(
            {
                "input": {"type": "string", "description": "input Lean source file (the statement-face file of the audited artifact; mutually exclusive with preflight_all); CLI flag --in"},
                "out": {"type": "string", "description": "output four-account skeleton directory; CLI flag --out"},
                "toolchain": {"type": "string", "description": "Lean toolchain pin recorded in the headers; CLI flag --toolchain"},
                "snapshot": {"type": "string", "description": "mathlib snapshot window recorded in the headers; CLI flag --snapshot"},
                "audit_id": {"type": "string", "description": "audit identifier stamped into the skeleton header; CLI flag --audit-id"},
                "name": {"type": "string", "description": "artifact name (default: the sanitized input file stem); CLI flag --name"},
                "worktree": {"type": "string", "description": "compile working tree recorded in the build command line; CLI flag --worktree"},
                "lake": {"type": "string", "description": "lake executable recorded in the build command line; CLI flag --lake"},
                "guard": {"type": "string", "description": "cpu_guard wrapper recorded in the build command line; CLI flag --guard"},
                "core": {"type": "integer", "description": "core count recorded in the build command line; CLI flag --core"},
                "force": {"type": "boolean", "description": "overwrite the generator-owned targets if they exist; bare CLI flag --force"},
                "taxonomy": {"type": "string", "description": "taxonomy table path (chain: this flag, then the VACGEN_TAXONOMY environment variable, then the tool-adjacent taxonomy.json, then the builtin starter row); CLI flag --taxonomy"},
                "preflight_all": {"type": "boolean", "description": "preflight mode over census-qualified files: zero-compile coverage pass into a difficulty map (mutually exclusive with input); bare CLI flag --preflight-all"},
                "census": {"type": "string", "description": "census.json path (required with preflight_all; read-only); CLI flag --census"},
                "root": {"type": "string", "description": "clone root the census walk used (required with preflight_all); CLI flag --root"},
                "cluster_table": {"type": "string", "description": "optional cluster keyword table JSON (the stratify key surface) for by-cluster aggregation; CLI flag --cluster-table"},
                "report": {"type": "string", "description": "coverage report JSON path in cast mode, or difficulty map path in preflight mode (default difficulty-map.json in the working directory); CLI flag --report"},
                "exp_draft": {"type": "string", "description": "experience-ledger draft JSON path written in cast mode; CLI flag --exp-draft"},
                "verify_anchors": {"type": "boolean", "description": "re-run the anchor admission gate over the loaded taxonomy table; bare CLI flag --verify-anchors"},
                "mathlib": {"type": "string", "description": "mathlib checkout root used by verify_anchors; CLI flag --mathlib"},
                "allow_bare_type_limb": {"type": "boolean", "description": "opt-in W5 waiver: release a cast through the bare-type-conjunct-limb front gate when a limb head resolves neither as the audited file's own def : Prop nor as a Mathlib/Std predicate family head; every released limb is registered loud on stdout and in the report JSON (report.waiver); the default (flag off) stays fail-loud rc=1; bare CLI flag --allow-bare-type-limb"},
            }
        ),
        "description": (
            "Cast a Lean vacuity probe skeleton with the four layer shape recognition engine "
            "(tools/vacgen.py, zero-compile casting face). The schema mirrors the tool's "
            "argparse flag face minus the 3 mode flags (--from-statements/--from-repo live on "
            "the statement_probes face, --selftest is not exposed): all 21 flags, one-to-one. "
            "Zero network face. The compile "
            "verification leg needs a Lean toolchain and stays a design SKIP face when the "
            "toolchain is absent."
        ),
    },
    {
        "name": "exp_append",
        "kind": "cli",
        "cli": os.path.join("tools", "exp_port.py"),
        "net_gated": False,
        "fixed_args": ["append"],
        "arg_map": (
            ("tool", "--tool"),
            ("points", "--points"),
            ("evidence", "--evidence"),
            ("batch", "--batch"),
            ("actor", "--actor"),
        ),
        "schema": _object_schema(
            {
                "tool": {"type": "string", "description": "tool name of the entry"},
                "points": {"type": "string", "description": "one-line takeaways of the entry"},
                "evidence": {"type": "string", "description": "evidence pointer of the entry"},
                "batch": {"type": "string", "description": "batch label of the entry"},
                "actor": {"type": "string", "description": "optional actor (seat or operator name) carried verbatim on the appended ledger row; empty default (the field is first-class since the micro-ticket that promoted the points-line prefix workaround; it stays outside the idempotent fingerprint seen set); CLI flag --actor"},
            },
            required=("tool", "points"),
        ),
        "description": (
            "Append one structured experience entry to the in-repo experience ledger "
            "(tools/exp_port.py append, schema rocqwash-exp/1, idempotent seen set: "
            "re-appending an already-seen entry returns the existing id and writes "
            "nothing). The optional actor field rides the appended row verbatim when "
            "provided and stays outside the fingerprint seen set. The returned text "
            "carries the entry id of the ledger line."
        ),
    },
    {
        "name": "pushci_status",
        "kind": "cli",
        "cli": os.path.join("tools", "pushci.py"),
        "net_gated": True,
        "fixed_args": [],
        "arg_map": (
            ("repo_path", "--repo-path"),
            ("branch", "--branch"),
            ("base_ref", "--base-ref"),
            ("dry_run", "--dry-run"),
            ("watch_interval", "--watch-interval"),
            ("watch_max_rounds", "--watch-max-rounds"),
            ("timeout", "--timeout"),
        ),
        "schema": _object_schema(
            {
                "repo_path": {"type": "string", "description": "local repository path to push; CLI flag --repo-path"},
                "branch": {"type": "string", "description": "branch to push and watch; CLI flag --branch"},
                "base_ref": {"type": "string", "description": "base ref for comparison; CLI flag --base-ref"},
                "dry_run": {"type": "boolean", "description": "plan without pushing; CLI flag --dry-run"},
                "watch_interval": {"type": "number", "description": "watch poll interval in seconds; CLI flag --watch-interval"},
                "watch_max_rounds": {"type": "integer", "description": "maximum watch rounds; CLI flag --watch-max-rounds"},
                "timeout": {"type": "number", "description": "network timeout in seconds; CLI flag --timeout"},
            }
        ),
        "description": (
            "One-shot push then CI orchestration: push, ls-remote confirmation, run watching, "
            "verdict reading and heal rounds (tools/pushci.py). Default deny: network and "
            "remote write face; requires ROCQWASH_MCP_ALLOW_NET=1."
        ),
        "elicitation": {
            "identifierParam": "repo_path",
            "message": (
                "pushci_status pushes the named local repository and watches the CI run "
                "(a remote write face). Confirm the repository pushed by this run before "
                "release."
            ),
        },
    },
    {
        "name": "capability_index",
        "kind": "cli",
        "cli": os.path.join("tools", "capability_index.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("mode", "--mode"),
            ("tool", "--tool"),
        ),
        "schema": _object_schema(
            {
                "mode": {"type": "string", "enum": ["full", "summary"], "description": "index render: full (default) emits the complete per-tool record set sorted by tool name, summary emits exactly one line per tool (name, one-phrase purpose, MCP face count) and exists because the full index overran harness response caps in two measured rounds (130KB against 50KB); CLI flag --mode"},
                "tool": {"type": "string", "description": "optional single-tool filter rendering one full record (tool base name with or without .py, e.g. chain_graph or chain_graph.py); full mode only, a summary/tool combination is refused as usage on the CLI; CLI flag --tool"},
            }
        ),
        "description": (
            "Tool capability index rendered from the census masters "
            "(tools/capability_index.py reads docs/census-tools.json and "
            "docs/flag-shape.json, plus the TOOL_SPECS roster of this server "
            "read AST-level, so a summary count and a full record cannot "
            "disagree). mode=full (default, unchanged by the summary "
            "increment) renders the complete index, one full record per "
            "censused tool, sorted by tool name; mode=summary renders one "
            "line per tool (name, one-phrase purpose, MCP face count); "
            "tool=<name> renders the single full record of one tool and "
            "equals that tool's block in full mode. Zero network face, "
            "read-only; the --selftest face stays CLI-side."
        ),
    },
    # ---- zero-network capabilities: thirteen specs, each transcribed
    # from its docs/CAPABILITY-INDEX.md section 2 entry line.
    # baseline_diff was already on this face as baselinediff (above) and
    # is not re-registered.
    {
        "name": "chain_graph",
        "kind": "cli",
        "cli": os.path.join("tools", "chain_graph.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("ledgers", "@0"),
            ("json_out", "--json"),
            ("md_out", "--md"),
            ("top", "--top"),
        ),
        "schema": _object_schema(
            {
                "ledgers": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "probe ledger JSON paths, merged into one chain-root graph (positional LEDGER.json list)",
                },
                "json_out": {"type": "string", "description": "write the rocqwash-chain-graph/1 JSON report to this path; CLI flag --json"},
                "md_out": {"type": "string", "description": "write the markdown report to this path; CLI flag --md"},
                "top": {"type": "integer", "description": "ranked-list length cap; CLI flag --top"},
            },
            required=("ledgers",),
        ),
        "description": (
            "Merge probe ledgers into a chain-root graph and a ranked list (tools/chain_graph.py, "
            "graph schema rocqwash-chain-graph/1; the ledgers array carries one LEDGER.json path "
            "per element). Zero network face. The CLI also dispatches a --selftest frozen-vector "
            "face before argparse; it is not part of the INDEX entry line and not exposed here."
        ),
    },
    {
        "name": "doc_lint",
        "kind": "cli",
        "cli": os.path.join("tools", "doc_lint.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("repo", "--repo"),
            ("json_out", "--json"),
            ("help_cap", "--help-cap"),
        ),
        "schema": _object_schema(
            {
                "repo": {"type": "string", "description": "audited repository root; CLI flag --repo (defaults to the repo holding the tool)"},
                "json_out": {"type": "string", "description": "write the rocqwash-doclint/1 report to this path; CLI flag --json"},
                "help_cap": {"type": "integer", "description": "check-3 real --help run cap; CLI flag --help-cap"},
            }
        ),
        "description": (
            "Docs-versus-implementation consistency three-check over a repository: the tool table "
            "(cw.sh four-place mutual inspection plus the tools/ generic-entry reconciliation), the "
            "count check (suite roster versus README count lines) and the flag check (doc-cited "
            "flags versus real --help output, capped) (tools/doc_lint.py, schema rocqwash-doclint/1). "
            "Zero network face; the flag check runs in-repo tools with --help only (read-only)."
        ),
    },
    {
        "name": "ledger_sync",
        "kind": "cli",
        "cli": os.path.join("tools", "ledger_sync.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("probe", "--probe"),
            ("ledger", "--ledger"),
            ("out", "--out"),
            ("report", "--report"),
            ("policy", "--policy"),
        ),
        "schema": _object_schema(
            {
                "probe": {"type": "string", "description": "probe ledger TSV path; CLI flag --probe"},
                "ledger": {"type": "string", "description": "status ledger TSV path; CLI flag --ledger"},
                "out": {"type": "string", "description": "merged TSV output path; CLI flag --out"},
                "report": {"type": "string", "description": "sync report output path; CLI flag --report"},
                "policy": {"type": "string", "description": "merge policy name; CLI flag --policy"},
            }
        ),
        "description": (
            "TSV merge synchronizer between the probe ledger and the status ledger, with the "
            "merge policy parameterized (tools/ledger_sync.py). Zero network face."
        ),
    },
    {
        "name": "netname_normalize",
        "kind": "cli",
        "cli": os.path.join("tools", "netname_normalize.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("dir", "--dir"),
            ("apply", "--apply"),
            ("map", "--map"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "dir": {"type": "string", "description": "world directory indexed by os.walk; CLI flag --dir"},
                "apply": {"type": "boolean", "description": "apply the renames instead of reporting only; bare CLI flag --apply"},
                "map": {"type": "string", "description": "write the rename mapping table to this TSV path; CLI flag --map"},
                "json_out": {"type": "string", "description": "write the audit JSON to this path; CLI flag --json"},
            }
        ),
        "description": (
            "Normalize doubled .v.v file suffixes over a world directory; the mapping table can be "
            "emitted (--map) or applied (--apply, the write face) (tools/netname_normalize.py). "
            "Zero network face; --apply renames only inside the directory given by --dir."
        ),
    },
    {
        "name": "norm_lint",
        "kind": "cli",
        "cli": os.path.join("tools", "norm_lint.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("tree", "--tree"),
            ("file", "--file"),
            ("jargon_map", "--jargon-map"),
            ("cjk_threshold", "--cjk-threshold"),
            ("cjk_whitelist", "--cjk-whitelist"),
            ("json_out", "--json"),
            ("md_out", "--md"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "tree": {"type": "string", "description": "directory to lint (mutually exclusive with file); CLI flag --tree"},
                "file": {"type": "string", "description": "single file to lint (mutually exclusive with tree); CLI flag --file"},
                "jargon_map": {"type": "string", "description": "jargon mapping file path; CLI flag --jargon-map"},
                "cjk_threshold": {"type": "number", "description": "CJK ratio threshold; CLI flag --cjk-threshold"},
                "cjk_whitelist": {"type": "string", "description": "CJK whitelist file path; CLI flag --cjk-whitelist"},
                "json_out": {"type": "string", "description": "write the rocqwash-norm-lint/1 report to this path; CLI flag --json"},
                "md_out": {"type": "string", "description": "write the human-readable report to this path; CLI flag --md"},
                "selftest": {"type": "boolean", "description": "run the built-in frozen-vector selftest; bare CLI flag --selftest"},
            }
        ),
        "description": (
            "Annotation-face normalization lint in report-first form over one tree or one file, "
            "with the jargon map, CJK threshold and whitelist parameterized (tools/norm_lint.py, "
            "schema rocqwash-norm-lint/1). Zero network face; the built-in --selftest "
            "frozen-vector face is on the INDEX entry line and exposed here."
        ),
    },
    {
        "name": "render_events",
        "kind": "cli",
        "cli": os.path.join("tools", "render_events.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("events", "--events"),
            ("dir", "--dir"),
            ("md_out", "--md"),
            ("json_out", "--json"),
            ("top", "--top"),
        ),
        "schema": _object_schema(
            {
                "events": {"type": "string", "description": "event stream JSONL path; accepted row shapes, declared per the tool's measured behavior: rocqwash-sentinel-event/1 rows (the native cw_sentinel.py stream) or any JSON-object-per-line stream such as rocqwash-exp/1 experience-ledger rows (unknown keys are ignored; missing kind counts as other, missing family/action as (none)); CLI flag --events"},
                "dir": {"type": "string", "description": "event directory alternative input; every *.jsonl file inside is merged (same accepted row shapes as events); CLI flag --dir"},
                "md_out": {"type": "string", "description": "markdown ledger output path; CLI flag --md"},
                "json_out": {"type": "string", "description": "JSON report output path; CLI flag --json"},
                "top": {"type": "integer", "description": "ranked-list length cap; CLI flag --top"},
            }
        ),
        "description": (
            "Render a JSONL event stream into a markdown ledger (tools/render_events.py; input "
            "via --events or --dir, output via --md or --json). Accepted input shapes, declared "
            "per the tool's measured behavior (an exp/1 stream of 58 rows rendered with "
            "bad_lines=0): rocqwash-sentinel-event/1 rows, the native cw_sentinel.py stream, "
            "and any JSON-object-per-line stream, e.g. rocqwash-exp/1 experience-ledger rows; "
            "rows not matching the native shape render with kind counted as other and "
            "family/action as (none), and bad lines are skipped and counted, never fatal. "
            "Zero network face."
        ),
    },
    {
        "name": "select_audit",
        "kind": "cli",
        "cli": os.path.join("tools", "select_audit.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("order", "--order"),
            ("select", "--select"),
            ("grep", "--grep"),
            ("requires", "--requires"),
            ("world", "--world"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "order": {"type": "string", "description": "certification tree order.txt full table (read-only); CLI flag --order"},
                "select": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "batch selection list paths, repeatable (one array element per --select occurrence)",
                },
                "grep": {"type": "string", "description": "single-name full-table grep name; CLI flag --grep"},
                "requires": {"type": "string", "description": "requires file (.v) to audit against; CLI flag --requires"},
                "world": {"type": "string", "description": "world directory for the closure face; CLI flag --world"},
                "json_out": {"type": "string", "description": "write the audit JSON to this path; CLI flag --json"},
            }
        ),
        "description": (
            "Audit a batch selection against the tree order file by full-table grep (tools/"
            "select_audit.py; the select array carries one selection-list path per element and "
            "maps to repeated --select occurrences). Zero network face."
        ),
    },
    {
        "name": "registry_audit",
        "kind": "cli",
        "cli": os.path.join("tools", "registry_audit.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("order", "--order"),
            ("project", "--project"),
            ("git", "--git"),
            ("ref", "--ref"),
            ("git_path_order", "--git-path-order"),
            ("git_path_project", "--git-path-project"),
            ("live_src", "--live-src"),
            ("anchor_src", "--anchor-src"),
            ("fix_plan", "--fix-plan"),
            ("json_out", "--json"),
            ("md_out", "--md"),
        ),
        "schema": _object_schema(
            {
                "order": {"type": "string", "description": "order.txt path; CLI flag --order"},
                "project": {"type": "string", "description": "_CoqProject path; CLI flag --project"},
                "git": {"type": "string", "description": "repository to read the registry pair from; CLI flag --git"},
                "ref": {"type": "string", "description": "git ref to read; CLI flag --ref"},
                "git_path_order": {"type": "string", "description": "order.txt path inside the git tree; CLI flag --git-path-order"},
                "git_path_project": {"type": "string", "description": "_CoqProject path inside the git tree; CLI flag --git-path-project"},
                "live_src": {"type": "string", "description": "live source directory; CLI flag --live-src"},
                "anchor_src": {"type": "string", "description": "anchor source directory; CLI flag --anchor-src"},
                "fix_plan": {"type": "boolean", "description": "emit the deterministic fix plan; bare CLI flag --fix-plan"},
                "json_out": {"type": "string", "description": "write the audit JSON to this path; CLI flag --json"},
                "md_out": {"type": "string", "description": "write the markdown report to this path; CLI flag --md"},
            }
        ),
        "description": (
            "Read-only hygiene audit over the two registry files, emitting a deterministic fix "
            "plan with --fix-plan (tools/registry_audit.py, the producer side of the audit-fix "
            "pair). Zero network face; local git reads only. Aimed at serviced Coq books: on a "
            "repository whose tree carries no order.txt or _CoqProject the audit exits nonzero "
            "with its REGISTERED fail-loud face (measured; CAPABILITY-INDEX section 4.1)."
        ),
    },
    {
        "name": "registry_fix",
        "kind": "cli",
        "cli": os.path.join("tools", "registry_fix.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("audit_json", "--audit-json"),
            ("order", "--order"),
            ("project", "--project"),
            ("anchor_src", "--anchor-src"),
            ("apply", "--apply"),
            ("work_dir", "--work-dir"),
            ("audit_tool", "--audit-tool"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "audit_json": {"type": "string", "description": "fix-plan JSON produced by registry_audit; CLI flag --audit-json"},
                "order": {"type": "string", "description": "order.txt path; CLI flag --order"},
                "project": {"type": "string", "description": "_CoqProject path; CLI flag --project"},
                "anchor_src": {"type": "string", "description": "anchor source directory; CLI flag --anchor-src"},
                "apply": {"type": "boolean", "description": "write the plan instead of dry running; bare CLI flag --apply"},
                "work_dir": {"type": "string", "description": "scratch work directory; CLI flag --work-dir"},
                "audit_tool": {"type": "string", "description": "registry_audit path for the same-parameter re-audit; CLI flag --audit-tool"},
                "json_out": {"type": "string", "description": "write the execution JSON to this path; CLI flag --json"},
            }
        ),
        "description": (
            "Apply the fix plan produced by registry_audit (tools/registry_fix.py, the executor "
            "side of the audit-fix pair; dry run by default, --apply writes under staged "
            "in-memory assertions with rollback). Zero network face. The opt-in --orphan-add face "
            "is not exposed here: it is absent from the INDEX entry line transcribed above."
        ),
        "elicitation": {
            "identifierParam": "project",
            "message": (
                "registry_fix executes the registry_audit fix plan against the two registry "
                "books and --apply rewrites the _CoqProject and order.txt books in place "
                "(staged assertions with rollback). Confirm the target _CoqProject book of "
                "this run before release."
            ),
        },
    },
    {
        "name": "registry_regen",
        "kind": "cli",
        "cli": os.path.join("tools", "registry_regen.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("base_repo", "--base-repo"),
            ("base_ref", "--base-ref"),
            ("contrib_repo", "--contrib-repo"),
            ("contrib_ref", "--contrib-ref"),
            ("pieces", "--pieces"),
            ("anchor_src", "--anchor-src"),
            ("dep_source", "--dep-source"),
            ("seq", "--seq"),
            ("base_path_order", "--base-path-order"),
            ("base_path_project", "--base-path-project"),
            ("contrib_path_order", "--contrib-path-order"),
            ("contrib_path_project", "--contrib-path-project"),
            ("out", "--out"),
            ("apply", "--apply"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "base_repo": {"type": "string", "description": "base repository; CLI flag --base-repo"},
                "base_ref": {"type": "string", "description": "base ref; CLI flag --base-ref"},
                "contrib_repo": {"type": "string", "description": "contribution repository; CLI flag --contrib-repo"},
                "contrib_ref": {"type": "string", "description": "contribution ref; CLI flag --contrib-ref"},
                "pieces": {"type": "string", "description": "piece table, comma separated module names; CLI flag --pieces"},
                "anchor_src": {"type": "string", "description": "anchor source directory; CLI flag --anchor-src"},
                "dep_source": {"type": "string", "description": "dependency source selector; CLI flag --dep-source"},
                "seq": {"type": "integer", "description": "row sequence number; CLI flag --seq"},
                "base_path_order": {"type": "string", "description": "order.txt path in the base repo; CLI flag --base-path-order"},
                "base_path_project": {"type": "string", "description": "_CoqProject path in the base repo; CLI flag --base-path-project"},
                "contrib_path_order": {"type": "string", "description": "order.txt path in the contribution repo; CLI flag --contrib-path-order"},
                "contrib_path_project": {"type": "string", "description": "_CoqProject path in the contribution repo; CLI flag --contrib-path-project"},
                "out": {"type": "string", "description": "output directory for the apply face; CLI flag --out"},
                "apply": {"type": "boolean", "description": "write the regenerated rows (requires out); bare CLI flag --apply"},
                "json_out": {"type": "string", "description": "write the regeneration JSON to this path; CLI flag --json"},
            }
        ),
        "description": (
            "Regenerate contribution registration rows onto the merge-target line (tools/"
            "registry_regen.py; base and contribution repos, refs, piece table and path table "
            "parameterized; dry run by default, --apply writes only under an explicit out). "
            "Zero network face; local git reads only."
        ),
        "elicitation": {
            "identifierParam": "out",
            "message": (
                "registry_regen regenerates contribution registration rows and --apply writes "
                "them into the caller-named output directory. Confirm the output directory of "
                "this run before release."
            ),
        },
    },
    {
        "name": "registry_union",
        "kind": "cli",
        "cli": os.path.join("tools", "registry_union.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("base", "--base"),
            ("main", "--main"),
            ("branch", "--branch"),
            ("git", "--git"),
            ("ref_base", "--ref-base"),
            ("ref_main", "--ref-main"),
            ("ref_branch", "--ref-branch"),
            ("git_path", "--git-path"),
            ("kind", "--kind"),
            ("reanchor", "--reanchor"),
            ("anchor_src", "--anchor-src"),
            ("out", "--out"),
            ("apply", "--apply"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "base": {"type": "string", "description": "base registry file; CLI flag --base"},
                "main": {"type": "string", "description": "main registry file; CLI flag --main"},
                "branch": {"type": "string", "description": "branch registry file; CLI flag --branch"},
                "git": {"type": "string", "description": "repository to read the registries from; CLI flag --git"},
                "ref_base": {"type": "string", "description": "ref for the base registry; CLI flag --ref-base"},
                "ref_main": {"type": "string", "description": "ref for the main registry; CLI flag --ref-main"},
                "ref_branch": {"type": "string", "description": "ref for the branch registry; CLI flag --ref-branch"},
                "git_path": {"type": "string", "description": "registry path inside the git tree; CLI flag --git-path"},
                "kind": {"type": "string", "description": "kind selection name; CLI flag --kind"},
                "reanchor": {"type": "string", "description": "re-anchor name list, comma separated; CLI flag --reanchor"},
                "anchor_src": {"type": "string", "description": "anchor source directory; CLI flag --anchor-src"},
                "out": {"type": "string", "description": "merged output file; CLI flag --out"},
                "apply": {"type": "boolean", "description": "write the merged file; bare CLI flag --apply"},
                "json_out": {"type": "string", "description": "write the union JSON to this path; CLI flag --json"},
            }
        ),
        "description": (
            "Three-way union merger for the registry (tools/registry_union.py; base/main/branch "
            "inputs with re-anchoring and kind selection parameterized; dry run by default, "
            "--apply writes). Zero network face; local git reads only."
        ),
    },
    {
        "name": "abl1_4b_compile",
        "kind": "cli",
        "cli": os.path.join("tools", "_abl1_4b_compile.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("extract_dir", "@0"),
            ("driver", "@1"),
        ),
        "schema": _object_schema(
            {
                "extract_dir": {"type": "string", "description": "extracted module directory to compile (positional EXTRACT_DIR)"},
                "driver": {"type": "string", "description": "optional driver .ml to link and run (positional DRIVER.ML)"},
            },
            required=("extract_dir",),
        ),
        "description": (
            "Internal helper: incremental OCaml compilation of an extracted module directory in "
            "dependency fixpoint order, interface files first, optionally linking and running a "
            "driver (tools/_abl1_4b_compile.py, positional EXTRACT_DIR plus optional DRIVER.ML). "
            "Zero network face. Design SKIP face: the tool exits loudly when ocamlc/ocamldep are "
            "absent from PATH, so this capability needs an OCaml toolchain on the host."
        ),
    },
    {
        "name": "http_backoff",
        "kind": "cli",
        "cli": os.path.join("tools", "_http_backoff.py"),
        "net_gated": False,
        "fixed_args": ["--selftest"],
        "arg_map": (),
        "schema": _object_schema({}),
        "description": (
            "Internal shared helper: pure-function HTTP rate-limit backoff with a frozen-vector "
            "selftest, no transport and no IO (tools/_http_backoff.py). This capability exposes "
            "the --selftest face only; the helper's other face is module import by ci_triage, "
            "cw_sentinel and pushci. Zero network face."
        ),
    },
    # ---- three zero-network capability specs graduated from the draft
    # docs/drafts/mcp-tool-specs-engine-body.md; additive after the block
    # above (the existing specs and schemas untouched); the draft's only
    # network face (the i18n http provider leg) stays unregistered.
    {
        "name": "ai_flavor_detect",
        "kind": "cli",
        "cli": os.path.join("tools", "ai_flavor.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("file", "--file"),
            ("tree", "--tree"),
            ("json_out", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "file": {"type": "string", "description": "target file to scan; CLI flag --file"},
                "tree": {"type": "string", "description": "target directory to scan (*.py *.sh *.md *.json *.ts); CLI flag --tree"},
                "json_out": {"type": "string", "description": "write the rocqwash.ai-flavor.report/1 report to this path; CLI flag --json"},
                "selftest": {"type": "boolean", "description": "run the clean and polluted probe pair; bare CLI flag --selftest"},
            }
        ),
        "description": (
            "Run the 36-face AI-flavor wording battery plus the em-dash battery over a file "
            "or a directory tree (tools/ai_flavor.py, schema rocqwash.ai-flavor.report/1). "
            "Zero network face, zero writes, report-first. Exit codes: 0 clean, 1 hits "
            "(findings are data, not errors), 2 usage."
        ),
    },
    {
        "name": "jargon_plan",
        "kind": "cli",
        "cli": os.path.join("tools", "jargon_apply.py"),
        "net_gated": False,
        "fixed_args": ["--plan"],
        "arg_map": (
            ("file", "--file"),
            ("tree", "--tree"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "file": {"type": "string", "description": "target file to plan; CLI flag --file"},
                "tree": {"type": "string", "description": "target directory to plan; CLI flag --tree"},
                "json_out": {"type": "string", "description": "write the zero-write plan report (before/after pairs) to this path; CLI flag --json"},
            }
        ),
        "description": (
            "Plan jargon-to-standard rewrites over a file or a tree with zero writes "
            "(tools/jargon_apply.py --plan; before/after pairs from the 62-entry map "
            "seeds/jargon/jargon-map.json). Zero network face. The apply face is not "
            "exposed over MCP; callers carrying write duty use the CLI directly, where "
            "plan also stays the default."
        ),
    },
    {
        "name": "i18n_pipeline_dryrun",
        "kind": "cli",
        "cli": os.path.join("tools", "i18n_pipeline.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("manifest", "--manifest"),
            ("stage", "--stage"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "manifest": {"type": "string", "description": "run manifest path (i18n SPEC section 9 run manifest shape); CLI flag --manifest"},
                "stage": {"type": "string", "enum": ["p0", "p1"], "description": "dry-run stage: p0 policy pre-check (a refusal is a legal exit-0 outcome with its ledger row) or p1 segmentation with the protection list; p3/p6 are write-bearing and withheld from this face; CLI flag --stage"},
                "json_out": {"type": "string", "description": "write the stage report to this path; CLI flag --json"},
            },
            required=("manifest", "stage"),
        ),
        "description": (
            "Dry-run the analysis stages of the i18n pipeline over a run manifest "
            "(tools/i18n_pipeline.py --stage p0|p1): p0 policy pre-check and p1 "
            "segmentation with the protection list (segment ledger rows, i18n SPEC "
            "section 9 nine-key shape). Zero network face (the P2 model stage lives in "
            "tools/i18n_translate.py and is not part of this face). Write face: stage "
            "account rows go to the ledger path named by the manifest; the target face "
            "is never written at the exposed stages."
        ),
    },
    # ---- one read-only capability registered on the capability_index
    # wiring (a file-kind spec over docs/symbiosis_sop.md section 1.1;
    # no subprocess, no gate); additive after the block above (the
    # existing specs and schemas untouched).
    {
        "name": "symbiosis_status",
        "kind": "file",
        "path": os.path.join("docs", "symbiosis_sop.md"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "schema": _object_schema({}),
        "description": (
            "Return the full text of docs/symbiosis_sop.md, the single "
            "symbiosis-bus contract surface, resolved from ROCQWASH_HOME. "
            "Read-only file face on the capability_index wiring: zero "
            "network face, no subprocess, no side effects."
        ),
    },
    # ---- the MCP roster-expansion work stream 1 (the M1 ticket): six
    # read/plan
    # faces over the terminology seed, the sweep judgments, and the standing
    # account reports. Each spec is transcribed from its
    # docs/CAPABILITY-INDEX.md section 2 entry line (the gap_cluster entry
    # lands with this increment), additive after the block above: the
    # existing specs and schemas untouched. Layer law: zero apply face, zero
    # ledger-append face, zero credential face, zero network gate; the two
    # plan faces write only caller-named output files, and the two account
    # faces declare their single fixed derived-report writes.
    {
        "name": "termbase",
        "kind": "cli",
        "cli": os.path.join("tools", "termbase.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("lookup", "--lookup"),
            ("schema_check", "--schema-check"),
            ("selftest", "--selftest"),
            ("db", "--db"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "lookup": {"type": "string", "description": "term to look up against the current-term faces; CLI flag --lookup"},
                "schema_check": {"type": "boolean", "description": "validate the database schema only; CLI flag --schema-check"},
                "selftest": {"type": "boolean", "description": "run the selftest vectors; CLI flag --selftest"},
                "db": {"type": "string", "description": "database path (default: the built-in seed); CLI flag --db"},
                "json_out": {"type": "string", "description": "write the report to this path instead of stdout; CLI flag --json"},
            }
        ),
        "description": (
            "Read-only terminology lookup thin layer over the E3 seed "
            "(tools/termbase.py --lookup; schema validation fails loud). "
            "Zero network face; zero repository writes; the only output faces "
            "are stdout and the caller-named --json report."
        ),
    },
    {
        "name": "verdict_diff",
        "kind": "cli",
        "cli": os.path.join("tools", "verdict_diff.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("results_lane", "--results-lane"),
            ("expected", "--expected"),
            ("batches", "--batches"),
            ("baseline", "--baseline"),
            ("json_out", "--json"),
            ("md_out", "--md"),
        ),
        "schema": _object_schema(
            {
                "results_lane": {"type": "string", "description": "glob of per-lane ledgers, e.g. DIR/results-lane*.tsv; CLI flag --results-lane"},
                "expected": {"type": "string", "description": "expected universe JSON for the MISSING face (alternative to --batches); CLI flag --expected"},
                "batches": {"type": "string", "description": "sweep batches plan JSON as the expected universe (alternative to --expected); CLI flag --batches"},
                "baseline": {"type": "string", "description": "prior judgment-table report for the convergence diff; CLI flag --baseline"},
                "json_out": {"type": "string", "description": "write the report JSON (schema rocqwash-verdict-diff/1) to this path; CLI flag --json"},
                "md_out": {"type": "string", "description": "write the human-readable markdown table to this path; CLI flag --md"},
            },
            required=("results_lane",),
        ),
        "description": (
            "Mechanical judge for vacuity probe sweep results: merges per-lane "
            "ledgers into the judgment table plus a named exception list, with "
            "an optional baseline convergence diff (tools/verdict_diff.py "
            "--results-lane). Zero network face; outputs go to stdout and the "
            "caller-named --json/--md paths. The tool's pre-argparse --selftest "
            "route is not exposed (the registered chain_graph precedent); "
            "callers needing it use the CLI directly."
        ),
    },
    {
        "name": "learning_feedback",
        "kind": "cli",
        "cli": os.path.join("tools", "learning_feedback.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "selftest": {"type": "boolean", "description": "run the fourteen selftest vectors on temporary fixtures (zero repository paths); CLI flag --selftest"},
            }
        ),
        "description": (
            "Scheduling feedback face over the three standing ledgers: the "
            "round ledger, the round state, and the experience ledger are read "
            "strictly read-only and cast into the scheduling feedback face "
            "(schema rocqwash.scheduling-feedback/1). The feedback edge is "
            "computed, never hard-coded: closed / partial / open derived from "
            "an AST scan of the standing consumer tools/scheduler_lite.py "
            "plus the round-ledger scheduling_input trace. The default run writes "
            "exactly one derived report, docs/scheduling-feedback.json (a "
            "deterministic regeneration; the three inputs are never written); "
            "missing or corrupt inputs are named in the errors list and exit 1 "
            "fail-loud (tools/learning_feedback.py). --selftest runs the fourteen "
            "vectors on temporary fixtures. Zero network face."
        ),
    },
    {
        "name": "b_gate_audit",
        "kind": "cli",
        "cli": os.path.join("tools", "b_gate_audit.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "selftest": {"type": "boolean", "description": "run four offline vectors on temporary files; CLI flag --selftest"},
            }
        ),
        "description": (
            "Measure the B-level generalization gate from round records: reads "
            "the round ledger, round state and taxonomy files strictly "
            "read-only and writes the derived audit report "
            "docs/b-gate-audit.json (schema rocqwash.b-gate-audit/1, sorted "
            "keys, deterministic) plus a stdout summary; a not-ready verdict "
            "is data and exits 0, read errors are named in the errors field "
            "and exit 1 fail-loud (tools/b_gate_audit.py). --selftest runs the "
            "vectors offline on temporary files. Zero network face."
        ),
    },
    {
        "name": "evolution_dashboard",
        "kind": "cli",
        "cli": os.path.join("tools", "evolution_dashboard.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("repo", "--repo"),
            ("exp_ledger", "--exp-ledger"),
            ("rounds", "--rounds"),
            ("reports", "--reports"),
            ("json_out", "--json-out"),
            ("md_out", "--md-out"),
            ("stdout", "--stdout"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "repo": {"type": "string", "description": "repository root (default: the parent of tools/); CLI flag --repo"},
                "exp_ledger": {"type": "string", "description": "experience ledger path (default docs/exp-ledger.jsonl under the repo root; an explicit path must exist); CLI flag --exp-ledger"},
                "rounds": {"type": "string", "description": "round ledger path (default docs/round-ledger.jsonl under the repo root; an explicit path must exist); CLI flag --rounds"},
                "reports": {"type": "array", "description": "vacgen report file or directory, repeatable (default docs/vacgen-reports under the repo root); CLI flag --reports"},
                "json_out": {"type": "string", "description": "write the JSON face to this file; CLI flag --json-out"},
                "md_out": {"type": "string", "description": "write the markdown face to this file; CLI flag --md-out"},
                "stdout": {"type": "string", "enum": ["markdown", "json"], "description": "full face printed to stdout (default markdown); CLI flag --stdout"},
                "selftest": {"type": "boolean", "description": "frozen fixture vectors; zero writes outside one temporary directory; CLI flag --selftest"},
            }
        ),
        "description": (
            "Self-evolution dashboard over the experience ledger, the round "
            "ledger, and vacgen v2 TODO-SEAT report faces "
            "(tools/evolution_dashboard.py). The plan face prints to stdout by "
            "default and writes only the caller-named --json-out/--md-out "
            "files; absent accounts are data (reported as present=false), not "
            "faults. Zero network face."
        ),
    },
    {
        "name": "gap_cluster",
        "kind": "cli",
        "cli": os.path.join("tools", "gap_cluster.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("ledger", "--ledger"),
            ("reports", "--reports"),
            ("out", "--out"),
            ("json", "--json"),
        ),
        "schema": _object_schema(
            {
                "ledger": {"type": "array", "description": "experience ledger JSONL (schema rocqwash-exp/1), repeatable; CLI flag --ledger"},
                "reports": {"type": "array", "description": "vacgen report JSON file or a directory of *.json files, repeatable; CLI flag --reports"},
                "out": {"type": "string", "description": "write the gap ledger JSON (schema rocqwash-gap-ledger/1) to this caller-named file; CLI flag --out"},
                "json": {"type": "boolean", "description": "print the gap ledger JSON to stdout; CLI flag --json"},
            }
        ),
        "description": (
            "Aggregate TODO-SEAT and gap entries from the experience ledger "
            "and the vacgen report faces into a family-shape-keyed gap ledger "
            "(tools/gap_cluster.py). Aggregation is a pure function of the "
            "input bytes: fixed ordering rules, no wall clock, basenames only, "
            "so equal inputs give byte-identical output; the only write is the "
            "explicit caller-named --out gap ledger; --json prints to stdout; "
            "zero gaps is data (empty cluster list, exit 0); missing or "
            "corrupt input exits 9 fail-loud. Zero network face."
        ),
    },
    # ---- the MCP roster-expansion work stream 2 (the M2 ticket): eleven
    # read/plan/partial faces over the repair and roster guards, the
    # scheduler, the axiom guard, the cross-repository bus and uplink
    # gates, the i18n handoff faces, the red dispatcher, and the row
    # renderer.  Each spec is transcribed from its
    # docs/CAPABILITY-INDEX.md section 2 entry line (the roster survey
    # table 2 rows 7-17), additive after the block above: the existing
    # specs and schemas untouched.  Layer law face by face: zero apply
    # face, zero ledger-append face, zero credential face, zero network
    # leg (the three http provider legs stay unregistered, the provider
    # argument never enters the schemas, so the call forms carry the
    # default zero-network providers).  The apply, import, intake,
    # ingest, and auto-tier faces stay CLI-side per the plan-first layer
    # law (the jargon_plan and i18n_pipeline_dryrun precedents);
    # choice-pinned faces declare their withheld choices in the schema
    # enum (the registered i18n_pipeline_dryrun stage form).
    {
        "name": "repair_weekly",
        "kind": "cli",
        "cli": os.path.join("tools", "repair_weekly.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("ledger", "--ledger"),
            ("date", "--date"),
            ("out", "--out"),
            ("json_out", "--json"),
            ("record", "--record"),
            ("record_class", "--class"),
            ("target", "--target"),
            ("repair_outcome", "--repair-outcome"),
            ("ticket", "--ticket"),
            ("evidence_file", "--evidence-file"),
            ("reason", "--reason"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "ledger": {"type": "string", "description": "repair-outcome ledger JSONL path (default docs/repair-ledger.jsonl under the repo root; an explicit path must exist); CLI flag --ledger"},
                "date": {"type": "string", "description": "ISO date YYYY-MM-DD selecting the weekly window (required for the aggregate face); CLI flag --date"},
                "out": {"type": "string", "description": "write the weekly markdown face to this caller-named file; CLI flag --out"},
                "json_out": {"type": "string", "description": "write the weekly JSON face (schema rocqwash-repair-weekly/1) to this caller-named path; CLI flag --json"},
                "record": {"type": "boolean", "description": "plan one per-red outcome row: the would-append row is printed with zero writes (needs --class, --target, --repair-outcome); CLI flag --record"},
                "record_class": {"type": "string", "description": "repair class of the planned row (with --record); CLI flag --class"},
                "target": {"type": "string", "description": "target of the planned row (with --record); CLI flag --target"},
                "repair_outcome": {"type": "string", "description": "outcome token of the planned row (with --record); CLI flag --repair-outcome"},
                "ticket": {"type": "string", "description": "optional ticket key of the planned row; CLI flag --ticket"},
                "evidence_file": {"type": "string", "description": "optional evidence path of the planned row; CLI flag --evidence-file"},
                "reason": {"type": "string", "description": "optional reason text of the planned row; CLI flag --reason"},
                "selftest": {"type": "boolean", "description": "run the selftest vectors on temporary fixtures (takes no other flag); CLI flag --selftest"},
            }
        ),
        "description": (
            "Weekly distribution face over the repair-outcome ledger "
            "(tools/repair_weekly.py, repair class E6): the aggregate face "
            "reads the ledger strictly read-only and casts the per-red "
            "outcome census under the E6 vocabulary plus the class and "
            "ticket distributions for the ISO week of --date (an absent "
            "default-path ledger is a zero-row report); --record plans one "
            "row and prints the would-append JSON with zero writes. Zero "
            "network face. The --apply append face is not exposed over "
            "MCP (the ledger-append face stays CLI-side); outputs are "
            "stdout and the caller-named --out/--json paths."
        ),
    },
    {
        "name": "roster_resync",
        "kind": "cli",
        "cli": os.path.join("tools", "roster_resync.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("repo", "--repo"),
            ("ledger", "--ledger"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "repo": {"type": "string", "description": "audited repository root (default: the parent of tools/); CLI flag --repo"},
                "ledger": {"type": "string", "description": "repair ledger path (default docs/repair-ledger.jsonl under the repo root; untouched on this face); CLI flag --ledger"},
                "json_out": {"type": "string", "description": "write the drift plan report (schema rocqwash-roster-resync/1, sort_keys determinism) to this caller-named path; CLI flag --json"},
            }
        ),
        "description": (
            "Roster count drift guard recount face (tools/roster_resync.py, "
            "E2 repair class 2): recounts the suite roster (the CASES "
            "block of tests/run_tests.sh, the only count authority) "
            "against the doc_lint count lines of tests/README.md and "
            "README.md and reports the drift plan; dry-run by construction "
            "on this face, the roster file bytes never change, and every "
            "outcome is loud (a red is data, exit 1 on drift found). Zero "
            "network face. The --apply rewrite face is not exposed over "
            "MCP (the README count-line rewrite is an authorization face "
            "owned by another lane); the pre-argparse --selftest route is "
            "not exposed (the registered chain_graph precedent); the plan "
            "report goes to stdout and the caller-named --json path."
        ),
    },
    {
        "name": "scheduler_lite",
        "kind": "cli",
        "cli": os.path.join("tools", "scheduler_lite.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("gap_ledger", "--gap-ledger"),
            ("reports", "--reports"),
            ("rounds", "--rounds"),
            ("autonomy", "--autonomy"),
            ("state", "--state"),
            ("ef_marker", "--ef-marker"),
            ("threshold", "--threshold"),
            ("interval_seconds", "--interval-seconds"),
            ("now_utc", "--now-utc"),
            ("out", "--out"),
            ("json", "--json"),
        ),
        "schema": _object_schema(
            {
                "gap_ledger": {"type": "array", "description": "gap feed ledger JSONL paths, repeatable (default docs/gap-feed-ledger.jsonl under the repo root); CLI flag --gap-ledger"},
                "reports": {"type": "array", "description": "vacgen report files or directories, repeatable (default docs/vacgen-reports); CLI flag --reports"},
                "rounds": {"type": "string", "description": "round ledger path (default docs/round-ledger.jsonl under the repo root); CLI flag --rounds"},
                "autonomy": {"type": "string", "description": "autonomy table path (default autonomy.json); CLI flag --autonomy"},
                "state": {"type": "string", "description": "round state path (default docs/round-state.json); CLI flag --state"},
                "ef_marker": {"type": "string", "description": "EF all-green marker path (the marker gate is reported, never fired); CLI flag --ef-marker"},
                "threshold": {"type": "integer", "description": "TODO-SEAT threshold (default from the measured constant); CLI flag --threshold"},
                "interval_seconds": {"type": "integer", "description": "round interval seconds (default: the measured backfill 40566); CLI flag --interval-seconds"},
                "now_utc": {"type": "string", "description": "plan clock override ISO8601Z so equal inputs stay byte-identical; CLI flag --now-utc"},
                "out": {"type": "string", "description": "write the plan document (schema rocqwash.scheduler-lite.plan/1) to this caller-named file; CLI flag --out"},
                "json": {"type": "boolean", "description": "print the plan document on stdout; CLI flag --json"},
            }
        ),
        "description": (
            "TODO-SEAT threshold trigger plan face for the jargon tier-B "
            "auto gear (tools/scheduler_lite.py): watches the gap account "
            "and the round cadence and decides whether a jargon-class "
            "auto round is due; the verdict quiet | due | blocked with "
            "reason tokens is data, absent defaults are data, and corrupt "
            "explicit input exits 9. The positional command takes only "
            "plan and defaults to it, so the face is plan-only by "
            "construction (the command itself is not exposed); ignition "
            "stays behind the EF all-green marker gate and no ignition "
            "face exists. Zero network face; the only write is the "
            "caller-named --out plan file; the pre-argparse --selftest "
            "route is not exposed (the registered chain_graph precedent)."
        ),
    },
    {
        "name": "axiom_guard",
        "kind": "cli",
        "cli": os.path.join("tools", "axiom_guard.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("repo", "--repo"),
            ("out", "--out"),
            ("allow_axiom", "--allow-axiom"),
            ("timeout", "--timeout"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "repo": {"type": "string", "description": "repository root to guard (tool-required for the guard face; --selftest runs without it); CLI flag --repo"},
                "out": {"type": "string", "description": "report directory (axiom-guard-report.json written under it; sorted inputs, byte-identical double run); CLI flag --out"},
                "allow_axiom": {"type": "array", "description": "axiom names admitted by the whitelist, repeatable (default empty); CLI flag --allow-axiom"},
                "timeout": {"type": "integer", "description": "per-file compile timeout seconds (default 600); CLI flag --timeout"},
                "selftest": {"type": "boolean", "description": "run the offline selftest vectors (takes no repo); CLI flag --selftest"},
            }
        ),
        "description": (
            "Repo-wide axiom guard read face (tools/axiom_guard.py): "
            "compiles every .v file under --repo in a private temp "
            "workdir (the repository tree gains zero bytes) and judges "
            "compile-ok files at two levels, the per-theorem Print "
            "Assumptions light face and the coqchk -o heavy face as the "
            "authority; the report JSON goes to the caller-named --out "
            "directory. Zero network face (local rocq/coqchk subprocesses "
            "only). The ROCWASH_ROCQ / ROCWASH_COQCHK environment "
            "variables are the registered toolchain form: with neither "
            "configured the tool exits 111 as an honest skip judging "
            "nothing rather than simulating; the --rocq and --coqchk "
            "binary-path flags and the temp-retention --keep flag are not "
            "exposed over MCP (the binary faces stay CLI-side)."
        ),
    },
    {
        "name": "symbiosis_bus_export",
        "kind": "cli",
        "cli": os.path.join("tools", "symbiosis_bus.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("command", "@command"),
            ("out", "--out"),
            ("swap", "--swap"),
            ("ledger", "--ledger"),
            ("source_repo", "--source-repo"),
            ("anchor", "--anchor"),
            ("side_a", "--a"),
            ("side_b", "--b"),
            ("dry_run", "--dry-run"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "command": {"type": "string", "enum": ["export", "status", "diff"], "description": "bus face: export renders the local ledger as an offline swap package, status counts both directions from entry content, diff lists the entry-id difference of two ledgers (import is not part of this face); CLI positional"},
                "out": {"type": "string", "description": "export: swap file to write, schema rocqwash-symbio/1 (required for a real export; a --dry-run export writes nothing); CLI flag --out"},
                "swap": {"type": "array", "description": "status: swap file paths to count, repeatable; CLI flag --swap"},
                "ledger": {"type": "string", "description": "ledger path override (default docs/exp-ledger.jsonl under the repo root); CLI flag --ledger"},
                "source_repo": {"type": "string", "description": "export: source repository name (default: this checkout's directory name); CLI flag --source-repo"},
                "anchor": {"type": "string", "description": "export: source HEAD anchor (default: the commit read from .git); CLI flag --anchor"},
                "side_a": {"type": "string", "description": "diff: first ledger path; CLI flag --a"},
                "side_b": {"type": "string", "description": "diff: second ledger path; CLI flag --b"},
                "dry_run": {"type": "boolean", "description": "export: validate and report, write nothing; CLI flag --dry-run"},
                "selftest": {"type": "boolean", "description": "run the temporary-fixture vector group (takes no command); CLI flag --selftest"},
            }
        ),
        "description": (
            "Cross-repository experience bus read/plan faces "
            "(tools/symbiosis_bus.py): export renders the local ledger as "
            "an offline swap package to the caller-named --out "
            "(timestamps ride entry content, never a clock), status "
            "counts bus rows from entry content, and diff lists the "
            "entry-id difference of two ledgers. Zero network face by "
            "design (exchange walks offline files). The import face (the "
            "exp_port append leg) is not part of this face and is not "
            "exposed over MCP (the ledger-append face stays CLI-side)."
        ),
    },
    {
        "name": "uplink_verify",
        "kind": "cli",
        "cli": os.path.join("tools", "uplink.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("command", "@command"),
            ("package", "--package"),
            ("digest", "--digest"),
            ("manifest", "--manifest"),
            ("register", "--register"),
            ("out", "--out"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "command": {"type": "string", "enum": ["verify", "pr-prep"], "description": "gate face: verify checks one return package against its declared md5 face, pr-prep renders the pull-request description draft of one register row (intake is not part of this face; --selftest takes no command); CLI positional"},
                "package": {"type": "string", "description": "return package zip path; CLI flag --package"},
                "digest": {"type": "string", "description": "verify: md5 digest, a 32-hex string or a sidecar file path (verify needs --digest or --manifest); CLI flag --digest"},
                "manifest": {"type": "string", "description": "verify: md5sum-line manifest path (verify needs --digest or --manifest); CLI flag --manifest"},
                "register": {"type": "string", "description": "pr-prep: register file to read the row from (default docs/uplink-intake.jsonl; verified rows only); CLI flag --register"},
                "out": {"type": "string", "description": "pr-prep: draft markdown path to write (required for pr-prep; zero git calls, never opens a pull request); CLI flag --out"},
                "selftest": {"type": "boolean", "description": "run the 19 frozen vectors on temporary fixtures (takes no command); CLI flag --selftest"},
            }
        ),
        "description": (
            "Standard intake gate verify and draft faces (tools/uplink.py): "
            "verify compares the package zip against its md5 sidecar or "
            "manifest member by member and prints the per-file evidence "
            "list to stdout (any mismatch or missing declared member is "
            "fail-loud rc=1); pr-prep renders the pull-request "
            "description draft of one verified register row to the "
            "caller-named --out (zero git calls, deterministic "
            "byte-identical output). Zero network face by design. The "
            "intake face (the register-row append leg) is not part of "
            "this face and is not exposed over MCP (the ledger-append "
            "face stays CLI-side)."
        ),
        "elicitation": {
            "identifierParam": "package",
            "message": (
                "uplink_verify verifies the return package zip against its declared md5 face "
                "member by member, or renders the pull-request draft of one register row. "
                "Confirm the package under judgment of this run before release."
            ),
        },
    },
    {
        "name": "i18n_translate_handoff",
        "kind": "cli",
        "cli": os.path.join("tools", "i18n_translate.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("segments", "--segments"),
            ("direction", "--direction"),
            ("emit", "--emit"),
            ("ingest", "--ingest"),
            ("prompts", "--prompts"),
            ("policy_ref", "--policy-ref"),
            ("translated_out", "--translated-out"),
            ("ledger_out", "--ledger-out"),
            ("json_out", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "segments": {"type": "string", "description": "segments JSON file (array, or object with a segments key; required for the handoff faces); CLI flag --segments"},
                "direction": {"type": "string", "enum": ["zh2en", "en2zh"], "description": "translation direction (required for the handoff faces); CLI flag --direction"},
                "emit": {"type": "string", "description": "write the handoff packet as JSONL to this caller-named path (zero network); CLI flag --emit"},
                "ingest": {"type": "string", "description": "validate a backfill JSONL file at this path (zero network; a missing model_id or missing annotation is a violation and the ingest refuses fail-loud); CLI flag --ingest"},
                "prompts": {"type": "string", "description": "prompt template dir with <direction>*.txt/.md files (default: built-in constants); CLI flag --prompts"},
                "policy_ref": {"type": "string", "description": "P0 policy pre-check pointer stamped into ingest rows; CLI flag --policy-ref"},
                "translated_out": {"type": "string", "description": "write the translated segments JSON to this caller-named path; CLI flag --translated-out"},
                "ledger_out": {"type": "string", "description": "write the segment ledger rows JSONL to this caller-named path; CLI flag --ledger-out"},
                "json_out": {"type": "string", "description": "write a run report JSON to this caller-named path; CLI flag --json"},
                "selftest": {"type": "boolean", "description": "run the offline selftest and exit (takes no other action); CLI flag --selftest"},
            }
        ),
        "description": (
            "Model-site layer P2 handoff faces (tools/i18n_translate.py): "
            "--emit writes the segment handoff packet as JSONL and "
            "--ingest runs the ten-key backfill validation including "
            "policy_precheck_ref (a missing model_id or missing "
            "annotation is a violation and the ingest refuses fail-loud); "
            "both faces are zero-network. The provider argument never "
            "enters this schema, so the call form always carries the "
            "default handoff provider: the http provider leg (the "
            "ROCWASH_LLM_* environment gate and the NETRED ledger) is "
            "not registered (the same graduation law as the registered "
            "i18n_pipeline_dryrun face)."
        ),
    },
    {
        "name": "i18n_verify",
        "kind": "cli",
        "cli": os.path.join("tools", "i18n_verify.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("verify_target", "--verify-target"),
            ("emit_tenpoint", "--emit-tenpoint"),
            ("json_out", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "verify_target": {"type": "string", "description": "run the P4 mechanical verification faces over this target (the local ai_flavor / norm_lint / doc_lint instruments at their standing paths, merged into the verification matrix JSON rocqwash.i18n.verify/1); CLI flag --verify-target"},
                "emit_tenpoint": {"type": "string", "description": "emit the P5 human ten-point review form for this target (a variant per target-face shape; the engine emits the form, it never produces a verdict); CLI flag --emit-tenpoint"},
                "json_out": {"type": "string", "description": "write the run report JSON to this caller-named path; CLI flag --json"},
                "selftest": {"type": "boolean", "description": "run the offline selftest and exit; CLI flag --selftest"},
            }
        ),
        "description": (
            "E4 P4/P5 verification faces (tools/i18n_verify.py): the P4 "
            "face runs the mechanical instruments over --verify-target in "
            "read-only probe runs and the P5 face emits the human "
            "ten-point review form for --emit-tenpoint. Zero network "
            "face. The --ingest-tenpoint face (the verdict write-back "
            "into the segment ledger) is not exposed over MCP, and the "
            "instrument-path override flags stay CLI-side (the standing "
            "sibling paths are the registered form)."
        ),
    },
    {
        "name": "red_dispatch_report",
        "kind": "cli",
        "cli": os.path.join("tools", "red_dispatch.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("event_file", "--event-file"),
            ("preset", "--preset"),
            ("json_out", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "event_file": {"type": "string", "description": "sentinel red-event JSONL path (the stdin face is not part of this registration); CLI flag --event-file"},
                "preset": {"type": "string", "enum": ["report-only", "suggest"], "description": "route face: report-only routes with zero execution (default), suggest adds the copy blocks; the auto tier (which executes local commands) is not part of this face; CLI flag --preset"},
                "json_out": {"type": "string", "description": "write the route report JSON (rocqwash-red-route/1, sort_keys) to this caller-named path; CLI flag --json"},
                "selftest": {"type": "boolean", "description": "vector self-check on temporary fixtures, offline, zero network; CLI flag --selftest"},
            }
        ),
        "description": (
            "Red-event dispatcher report faces (tools/red_dispatch.py): "
            "routes an event file to preset actions under report-only "
            "(zero side effects) or suggest (plus copy blocks, still zero "
            "side effects); only the auto tier executes and dedups, and "
            "that tier is not part of this face (the preset choices are "
            "limited to the two zero-execution faces). Zero network face; "
            "the state-file, cooldown, repo-path, and parameter flags "
            "parameterize the auto tier and stay CLI-side."
        ),
    },
    {
        "name": "ai_flavor_apply_plan",
        "kind": "cli",
        "cli": os.path.join("tools", "ai_flavor_apply.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("file", "--file"),
            ("json_out", "--json"),
            ("emit_handoff", "--emit-handoff"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "file": {"type": "string", "description": "target text file (read-only in plan and emit modes); CLI flag --file"},
                "json_out": {"type": "string", "description": "write the run report JSON to this caller-named path; CLI flag --json"},
                "emit_handoff": {"type": "string", "description": "emit the provider handoff package JSONL to this caller-named path (zero writes to the target); CLI flag --emit-handoff"},
                "selftest": {"type": "boolean", "description": "run the built-in vector suite on temporary fixtures (takes no other flag); CLI flag --selftest"},
            }
        ),
        "description": (
            "Advisory rewrite planner and handoff emitter "
            "(tools/ai_flavor_apply.py): the plan face scans the target "
            "read-only and casts the zh ban faces, stem faces, and "
            "sentence faces into suggestions (the 10 zh ban faces are "
            "never machine-written, disposition=human), and "
            "--emit-handoff writes the segment package for the human "
            "backfill loop. Zero network face. The --apply-handoff apply "
            "form and the http provider (the rewrite path and the "
            "default-deny direct-apply path, with the budget-cap state "
            "face) are not exposed over MCP; they stay CLI-side."
        ),
        "elicitation": {
            "identifierParam": "file",
            "message": (
                "ai_flavor_apply_plan scans and plans rewrites for one target text file (the "
                "registered face is read-only; the apply rewrite path stays CLI-side). Confirm "
                "the target file of this run before release."
            ),
        },
    },
    {
        "name": "row_render_check",
        "kind": "cli",
        "cli": os.path.join("tools", "row_render.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("gaps", "--gaps"),
            ("emit", "--emit"),
            ("check_draft", "--check-draft"),
            ("vacgen", "--vacgen"),
            ("prompts", "--prompts"),
            ("policy_ref", "--policy-ref"),
            ("ledger_out", "--ledger-out"),
            ("json_out", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "gaps": {"type": "string", "description": "gap-cluster ledger JSON file (required for --emit); CLI flag --gaps"},
                "emit": {"type": "string", "description": "write the render packet as JSONL to this caller-named path (zero network); CLI flag --emit"},
                "check_draft": {"type": "string", "description": "re-run the vacgen admission gate over a draft JSON (the R6 re-acceptance face); CLI flag --check-draft"},
                "vacgen": {"type": "string", "description": "admission host path (default: the ROW_RENDER_VACGEN env var, then the sibling tools/vacgen.py); CLI flag --vacgen"},
                "prompts": {"type": "string", "description": "render prompt dir with render*.txt/.md files (default: built-in constant); CLI flag --prompts"},
                "policy_ref": {"type": "string", "description": "layer-law first-admission reference stamped into gaps; CLI flag --policy-ref"},
                "ledger_out": {"type": "string", "description": "write the nine-key render ledger rows JSONL to this caller-named path; CLI flag --ledger-out"},
                "json_out": {"type": "string", "description": "write a run report JSON to this caller-named path; CLI flag --json"},
                "selftest": {"type": "boolean", "description": "run the offline selftest and exit; CLI flag --selftest"},
            }
        ),
        "description": (
            "Refinery W2 row renderer emit and check faces "
            "(tools/row_render.py): --emit renders a gap-cluster ledger "
            "into a candidate-row render packet (zero network) and "
            "--check-draft re-runs the vacgen admission gate over a "
            "draft JSON. The ingest and tenpoint faces (the draft write "
            "and the verdict write-back into "
            "docs/drafts/taxonomy-candidates.json) and the http provider "
            "leg are not exposed over MCP; they stay CLI-side under the "
            "same graduation law as the i18n handoff faces."
        ),
    },
    # ---- the tree_audit registration increment: one read-only audit face
    # over the landed census CLI (tools/tree_audit.py --root/--json/
    # --selftest, its real argparse flag face).  Additive after the block
    # above: the existing specs and schemas untouched.
    {
        "name": "tree_audit",
        "kind": "cli",
        "cli": os.path.join("tools", "tree_audit.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("root", "--root"),
            ("json_out", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "root": {"type": "string", "description": "directory to audit; every report field travels with its counting rule as {value, basis} and the root field records this directory as given; CLI flag --root"},
                "json_out": {"type": "string", "description": "additionally write the JSON report to this path (every top-level field as {value, basis} except scan_face, the top-level field that states what the scan covers and what it cannot see); CLI flag --json"},
                "selftest": {"type": "boolean", "description": "run the built-in fixture vectors on temporary directories and exit (takes no other flag); bare CLI flag --selftest"},
            }
        ),
        "description": (
            "Read-only tree health audit over .lean and .v source trees "
            "(tools/tree_audit.py): one JSON report of file, byte, line and "
            "declaration totals plus an unsound-feature sweep (sorry, "
            "sorryAx, axiom, opaque, native_decide, unsafe, implemented_by, "
            "extern, ofReduceBool).  Every top-level report field except "
            "scan_face carries {value, basis} so each number travels with "
            "its counting rule, and the top-level scan_face field states "
            "what the scan covers and what it cannot see.  Zero network "
            "face; the tree is read-only and the only write is the "
            "caller-named --json path.  --selftest runs the fixture vectors "
            "offline on temporary directories (takes no other flag).  Exit "
         "codes: 0 green, 1 red (selftest, scan or report-write "
         "failures), 2 usage (missing or non-directory --root)."
        ),
    },
    # ---- the axiom_sweep registration increment: one read/plan face over
    # the landed per-theorem Lean axiom-closure classifier
    # (tools/lean_axiom_sweep.py --root/--json/--allow-axiom/--timeout/
    # --selftest/--snapshot/--baseline/--toolchain-doctor, its real
    # argparse flag face; the closure-snapshot increment adds the
    # snapshot/baseline mappings: the beyond-platform closure-evolution
    # audit, platform tools give today's closure, nobody gives closure
    # evolution; the toolchain-pin increment appends the toolchain_doctor
    # mapping, the standalone diagnostic face over the pin resolution
    # chain, exit 0 always).  Additive after
    # the block above: the existing specs and schemas untouched.
    {
        "name": "axiom_sweep",
        "kind": "cli",
        "cli": os.path.join("tools", "lean_axiom_sweep.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("root", "--root"),
            ("json_out", "--json"),
            ("allow_axiom", "--allow-axiom"),
            ("selftest", "--selftest"),
            ("timeout", "--timeout"),
            ("snapshot", "--snapshot"),
            ("baseline", "--baseline"),
            ("toolchain_doctor", "--toolchain-doctor"),
        ),
        "schema": _object_schema(
            {
                "root": {"type": "string", "description": "target .lean file or directory (tool-required for the sweep face; --selftest runs without it); CLI flag --root"},
                "json_out": {"type": "string", "description": "additionally write the single-line JSON report (schema rocqwash-axiom-sweep/1) to this path (every counter field as {value, basis} plus the top-level scan_face coverage statement); CLI flag --json"},
                "allow_axiom": {"type": "array", "description": "extra axiom names admitted into BENIGN-STANDARD, repeatable (sorryAx is never admitted); CLI flag --allow-axiom"},
                "selftest": {"type": "boolean", "description": "run the frozen offline vector group on canned fixtures and exit (takes no other flag); bare CLI flag --selftest"},
                "timeout": {"type": "integer", "description": "per-probe subprocess timeout seconds (default 600); CLI flag --timeout"},
                "snapshot": {"type": "string", "description": "additionally write a machine closure snapshot of the sweep to this path (schema rocqwash-axiom-closure-snapshot/1: per classified declaration the full probe name, the sorted axiom set and the class; deterministic - sorted, double-run byte-identical - so a later run can diff against it); the beyond-platform closure-evolution audit face: platform tools give today's closure, nobody gives closure evolution; CLI flag --snapshot"},
                "baseline": {"type": "string", "description": "diff the current closure against this previously written snapshot file (schema rocqwash-axiom-closure-snapshot/1) and emit the closure_diff block: per-declaration UNCHANGED / AXIOM-SET-CHANGED (from -> to listed) / NEW-THEOREM / LOST-THEOREM, a {value, basis} summary per verdict kind, and a top-level diff_alarm true when any NEW-DEPENDENCY (a previously-clean declaration gaining an axiom) or any AXIOM-SET-CHANGED exists; the diff reads only the two snapshots' data, no Lean toolchain involvement - the closure evolution audit face of this beyond-platform increment; CLI flag --baseline"},
                "toolchain_doctor": {"type": "boolean", "description": "print the standalone toolchain resolution-chain report (schema rocqwash-toolchain-doctor/1: lean/lake resolved paths and version tokens, the target lean-toolchain pin and its directory, the match verdict, the elan installed-list excerpt, and the exact one-line fix (elan toolchain install <pin>) when the pin is missing; every field {value, basis}) and exit 0 always - the diagnostic face, it judges nothing and touches nothing; requires --root, takes no other flag; bare CLI flag --toolchain-doctor"},
            }
        ),
        "description": (
            "Per-theorem axiom-closure classifier for Lean claim audits "
            "(tools/lean_axiom_sweep.py): enumerates the line-start "
            "theorem/lemma/def names of the target and probes each one by "
            "the copy-append form - a copy of the target file in a private "
            "temp directory with one `#print axioms <decl>` probe line per "
            "declaration appended (each probe line carries an exact-name "
            "marker comment and output alignment is derived from the "
            "emitted probe list, never positional counting) - so private "
            "declarations are probed in their own file's context, where "
            "they resolve; the import-based checker form survives only "
            "for cross-file aggregated sweeps where copy-append is not "
            "applicable. The checker runs via the target's own lake "
            "environment or a direct lean binary, and classification is "
            "per declaration: CLEAN, BENIGN-STANDARD (subset of propext / "
            "Classical.choice / Quot.sound, the wave-2 three-axioms "
            "adjudication), SORRY-ALARM (sorryAx, never whitelisted), "
            "CUSTOM-AXIOM-ALARM (any other name, verbatim), "
            "PRIVATE-COVERED (a private declaration successfully probed "
            "via the copy-append form; its axiom closure counts normally "
            "toward the verdict, not a pass-by-absence), UNPARSED "
            "(honest; a failed or unresolved probe maps only to its own "
            "declaration, no sibling cascade). Zero network "
            "face (local lean/lake subprocesses only); the audited tree is "
            "read-only and the only write is the caller-named --json path. "
            "Without a usable Lean toolchain (lean or lake on PATH passing "
            "a version probe) the tool exits 112 as an honest skip "
            "judging nothing rather than simulating; the --selftest face "
            "runs offline on canned fixtures regardless of toolchain. "
            "Closure-evolution audit face (beyond the platform: platform "
            "tools give today's closure, nobody gives closure evolution): "
            "--snapshot writes the deterministic machine closure snapshot "
            "(schema rocqwash-axiom-closure-snapshot/1, sorted, "
            "double-run byte-identical) and --baseline diffs the current "
            "closure against a previous snapshot into the closure_diff "
            "block (per-declaration UNCHANGED / AXIOM-SET-CHANGED with "
            "from -> to listed / NEW-THEOREM / LOST-THEOREM, a summary per "
            "verdict kind, top-level diff_alarm on any NEW-DEPENDENCY or "
            "AXIOM-SET-CHANGED); the diff reads only the two snapshots' "
            "data, so the snapshot and diff faces are "
            "toolchain-independent. Toolchain pin gate: when the target "
            "carries a lean-toolchain pin (nearest such file walking up "
            "from the root), the pin must be in the elan installed list "
            "(`elan toolchain list`) for the sweep to run at all; an "
            "installed pin is honored (LEAN_TOOLCHAIN=<pin> injected into "
            "every probe child environment over the cwd lean-toolchain "
            "lookup, so the pinned binaries, never the PATH default, "
            "answer) and the report's toolchain block carries the match "
            "conclusion as pin/target_pin/match; a missing or "
            "unverifiable pin is the honest rc 112 skip upgraded with a "
            "doctor block on stdout naming the exact fix (`elan "
            "toolchain install <pin>`), zero rows judged; no pin file "
            "keeps today's PATH-default behavior."
        ),
    },
    # ---- the claim_watch registration increment (ticket 13, the
    # rocqwash side): one net-gated live watch face over the landed
    # native resident watch CLI (tools/claim_watch.py --config/
    # --round-label/--ledger/--actor/--offline-selftest, its real
    # argparse flag face).  Additive after the block above: the existing
    # specs and schemas untouched.  Default deny: the live face is the
    # network face; the offline selftest face (--offline-selftest, zero
    # network) is the only face reachable without the env opt-in.
    {
        "name": "claim_watch",
        "kind": "cli",
        "cli": os.path.join("tools", "claim_watch.py"),
        "net_gated": True,
        "fixed_args": [],
        "arg_map": (
            ("config", "--config"),
            ("round_label", "--round-label"),
            ("ledger", "--ledger"),
            ("actor", "--actor"),
            ("offline_selftest", "--offline-selftest"),
        ),
        "schema": _object_schema(
            {
                "config": {"type": "string", "description": "signal config file (schema rocqwash-claim-watch-config/1, the three frozen signal forms repo-path / status-endpoint / zulip-web-public; the seed seeds/claim-watch/signals-rh-ns.json carries the ticket 13 eight RH signals and three NS/Euler triggers); required for a live round, not for the selftest; CLI flag --config"},
                "round_label": {"type": "string", "description": "watch round label carried on every ledger row (default: the run's UTC minute stamp); CLI flag --round-label"},
                "ledger": {"type": "string", "description": "append-only round ledger JSONL (default docs/claim-watch-ledger.jsonl); one row per signal per round, every row carrying at_utc + actor + round_label; CLI flag --ledger"},
                "actor": {"type": "string", "description": "actor namespace carried on every ledger row (default claim_watch); CLI flag --actor"},
                "offline_selftest": {"type": "boolean", "description": "run the frozen canned vector group (zero network, canned transport + virtual clock) and exit; bare CLI flag --offline-selftest"},
            }
        ),
        "description": (
            "Native resident claim watch over a signal config "
            "(tools/claim_watch.py): one round fetches every signal's "
            "source once and appends one honest ledger row per signal "
            "(append-only JSONL).  Registration families: conclusion "
            "keyword hits (ok=false, the verbatim matching text quoted; "
            "forwarding to adjudication, no auto rescan, no auto "
            "disclosure), status-endpoint phase flips and heartbeat "
            "silence (heartbeat_at beyond the staleness threshold "
            "registers as target silent death, its own outcome class, "
            "never a false alarm), baseline and drift (a config hash_pin "
            "or the previous round's digest; a fetch failure never "
            "enters the drift branch), and honest non-verification "
            "(TLS/DNS/timeout registered unverifiable per net_probe's "
            "classification; a zulip 401 registers unverifiable "
            "honestly).  NETRED backoff (max-retries + schedule from "
            "the config) is built in.  Default deny: the live face is "
            "the network face and requires ROCQWASH_MCP_ALLOW_NET=1; "
            "the zero-network --offline-selftest face runs canned "
            "fixtures without the env opt-in."
        ),
    },
    # ---- the v2-B audit-line registration increment: three faces over
    # the landed audit-line CLIs (the fetch leg, the judge leg, the
    # release leg of the v2-B micro-bundle).  source_fetch and
    # release_chain are net-gated (their live faces are the network
    # faces); sweep_verdict is a zero-network judge.  Each spec is
    # transcribed from its tool's own frozen CLI contract header (the
    # axiom_sweep/claim_watch precedent; the INDEX entries await their
    # own lane), and each arg_map covers exactly the tool's real
    # argparse flag face: the three CLIs route --selftest before
    # argparse, so that route is not an argparse flag and stays out of
    # the arg_maps (the registered chain_graph precedent).  Additive
    # after the block above: the existing specs and schemas untouched.
    {
        "name": "source_fetch",
        "kind": "cli",
        "cli": os.path.join("tools", "source_fetch.py"),
        "net_gated": True,
        "fixed_args": [],
        "arg_map": (
            ("url", "--url"),
            ("sha256", "--sha256"),
            ("sha256_source", "--sha256-source"),
            ("mirror", "--mirror"),
            ("trap_sniff", "--trap-sniff"),
            ("out", "--out"),
            ("timeout", "--timeout"),
            ("retries", "--retries"),
            ("backoff_base", "--backoff-base"),
        ),
        "schema": _object_schema(
            {
                "url": {"type": "string", "description": "primary fetch target (tool-required for the fetch face; the CLI usage-errors rc 2 without it); CLI flag --url"},
                "sha256": {"type": "string", "description": "expected sha256 from the caller, lowercase 64-hex, never a tool constant (mutually exclusive with sha256_source); CLI flag --sha256"},
                "sha256_source": {"type": "string", "description": "URL of the CI file carrying the expected sha256 as its single 64-hex token (the constant-fetched-from-CI-file-at-source pattern; mutually exclusive with sha256; two or more distinct tokens is source-ambiguous, none is source-digest-missing, both fail loud); CLI flag --sha256-source"},
                "mirror": {"type": "string", "description": "mirror fetch target; both byte streams must hash-equal (the dual-source cross-pin); CLI flag --mirror"},
                "trap_sniff": {"type": "boolean", "description": "sniff fetched bodies for HTML-trap responses (the any-path-returns-200 precedent: a hit registers TRAP-DETECTED and is never saved; a clean sniff is a negative finding, the sha256 pin is the binding evidence); bare CLI flag --trap-sniff"},
                "out": {"type": "string", "description": "directory the verified bytes are written to (created if missing; only fully verified bytes land, trap and mismatch bytes are registered and never reach disk); CLI flag --out"},
                "timeout": {"type": "number", "description": "per-attempt timeout seconds (default 180); CLI flag --timeout"},
                "retries": {"type": "integer", "description": "NETRED retry cap (default 3; 403/429/5xx and the transient dns/timeout faces retry, tls-blocked and 401/404 never retry); CLI flag --retries"},
                "backoff_base": {"type": "number", "description": "exponential backoff base seconds (default 2.0); CLI flag --backoff-base"},
            }
        ),
        "description": (
            "Pinned, dual-source, trap-sniffing audit fetch face "
            "(tools/source_fetch.py, schema rocqwash-source-fetch/1): "
            "fetches the --url artifact under NETRED retry/backoff, "
            "verifies sha256 where the expected digest comes from the "
            "caller (--sha256) or from a CI file fetched at "
            "--sha256-source (the constant-fetched-from-CI-file-at-source "
            "pattern, never hardcoded), cross-pins the optional --mirror "
            "(both streams must hash-equal), and sniffs HTML-trap "
            "responses under --trap-sniff (a hit registers TRAP-DETECTED "
            "and is never saved); only verified bytes reach --out. One "
            "JSON report line; every counter travels wrapped {value, "
            "basis} with the top-level scan_face coverage statement; a "
            "fetch with no pin lands fetched-unverified and says so "
            "honestly. Default deny: the live fetch face is the network "
            "face and requires ROCQWASH_MCP_ALLOW_NET=1 (the CLI answers "
            "its own honest rc 111 net-gated face without it). The CLI's "
            "frozen-vector --selftest route is pre-argparse and not "
            "exposed here (the registered chain_graph precedent); its "
            "INDEX entry awaits its own lane."
        ),
        "elicitation": {
            "identifierParam": "url",
            "message": (
                "source_fetch fetches the named URL under the pinned sha256 verification and "
                "writes only verified bytes to the output directory. Confirm the fetch target "
                "URL of this run before release."
            ),
        },
    },
    {
        "name": "sweep_verdict",
        "kind": "cli",
        "cli": os.path.join("tools", "sweep_verdict.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("lanes", "--lanes"),
            ("expected_red", "--expected-red"),
            ("out", "--out"),
        ),
        "schema": _object_schema(
            {
                "lanes": {"type": "string", "description": "directory of per-lane result .tsv files, one lane per file, idx|probe|status|note with an optional column-naming header (tool-required; a file path where the directory is required usage-errors rc 2, the shared append ledger anti-shape that caused the first audit sweep's failure is refused at the front door); CLI flag --lanes"},
                "expected_red": {"type": "string", "description": "expected by-design-fail rows (idx<TAB>probe lines): matched rows stay out of EXCEPTION (the baselinediff interlock, a baselined red is not failing), their absent rows are recorded MISSING, and stale entries are listed; CLI flag --expected-red"},
                "out": {"type": "string", "description": "additionally write the stdout JSON payload (schema rocqwash-sweep-verdict/1) to this caller-named path; CLI flag --out"},
            }
        ),
        "description": (
            "Mechanical verdict face over per-lane sweep ledgers "
            "(tools/sweep_verdict.py, schema rocqwash-sweep-verdict/1): "
            "unions every per-lane result .tsv inside the --lanes "
            "directory with dedup on (idx, probe), judges GREEN / "
            "EXCEPTION / MISSING with full listings (unexpected status "
            "tokens quoted verbatim; a conflict keeps the later lane in "
            "sorted order and lists the divergence loud), and interlocks "
            "the --expected-red file. One JSON report line; every "
            "counter travels wrapped {value, basis} with the top-level "
            "scan_face coverage statement; MISSING is declared "
            "not-computed as null without the file, never fabricated as "
            "zero. Zero network, zero compile, deterministic. The CLI's "
            "frozen-vector --selftest route is pre-argparse and not "
            "exposed here (the registered chain_graph precedent); its "
            "INDEX entry awaits its own lane."
        ),
    },
    {
        "name": "release_chain",
        "kind": "cli",
        "cli": os.path.join("tools", "release_chain.py"),
        "net_gated": True,
        "fixed_args": [],
        "arg_map": (
            ("issue", "--issue"),
            ("release_title", "--release-title"),
            ("assets", "--assets"),
            ("zenodo_metadata", "--zenodo-metadata"),
            ("confirm_publish", "--confirm-publish"),
            ("dry_run", "--dry-run"),
            ("repo", "--repo"),
            ("stage", "--stage"),
            ("release_id", "--release-id"),
            ("deposit_id", "--deposit-id"),
            ("timeout", "--timeout"),
        ),
        "schema": _object_schema(
            {
                "issue": {"type": "integer", "description": "the issue number the chain hangs off (tool-required; the CLI usage-errors rc 2 without it); CLI flag --issue"},
                "release_title": {"type": "string", "description": "the Release title (tool-required; also pins the deterministic tag slug); CLI flag --release-title"},
                "assets": {"type": "string", "description": "directory of release assets, flat and non-recursive, bytes and sha256 pinned at plan time and re-verified at upload (tool-required; missing dir fails loud rc 9); CLI flag --assets"},
                "zenodo_metadata": {"type": "string", "description": "Zenodo deposit metadata JSON file (a JSON object with a title key); without it the Zenodo layer is listed blocked honestly; CLI flag --zenodo-metadata"},
                "confirm_publish": {"type": "boolean", "description": "PUBLISH STOP-GATE KEY: warning, this is the key that leaves the dry-run plan and executes ONE gated stage against the live services (stage 4 publish is irreversible); without it the face stays at the default dry-run plan with zero network; requires the ROCQWASH_MCP_ALLOW_NET opt-in at this face and the stage credentials at the CLI; bare CLI flag --confirm-publish"},
                "dry_run": {"type": "boolean", "default": True, "description": "plan-only dry run, the default face of this capability (schema default true; a pure computation over local inputs, zero network, the plan is the deliverable, nothing is simulated); bare CLI flag --dry-run"},
                "repo": {"type": "string", "description": "the repository owner/name carrying the issue and Release (dry-run carries the {owner}/{repo} placeholder without it; execution resolves it from this flag or git remote origin and fails loud rc 9 rather than guess); CLI flag --repo"},
                "stage": {"type": "integer", "enum": [1, 2, 3, 4], "description": "which gated layer to execute with confirm_publish, one stage per invocation: 1 issue body update, 2 Release create plus per-asset uploads, 3 deposit create plus bucket PUTs, 4 publish (irreversible; additionally demands deposit_id, the mechanical stop-gate carry); without confirm_publish the plan always covers all layers; CLI flag --stage"},
                "release_id": {"type": "integer", "description": "a stage-2 minted Release id carried into a stage-1 finalize re-run (verbatim from its log); CLI flag --release-id"},
                "deposit_id": {"type": "string", "description": "the stage-3 minted deposit id; REQUIRED for stage 4 (the publish stop-gate carry: the irreversible publish cannot run without stage 3's minted handle); the CLI declares no int type, so it rides as a string; CLI flag --deposit-id"},
                "timeout": {"type": "number", "description": "per-call timeout seconds (default 120); CLI flag --timeout"},
            }
        ),
        "description": (
            "Release chain face, issue -> GitHub Release -> Zenodo, with "
            "separately gated publish steps (tools/release_chain.py, "
            "schema rocqwash-release-chain/1): emits the three-layer "
            "checklist with exact API calls (issue body update, Release "
            "create plus per-asset uploads, Zenodo deposit create plus "
            "bucket PUTs plus publish). Default face: dry-run (the "
            "schema carries dry_run default true), a pure computation "
            "over local inputs, zero network. Default deny: the live "
            "face is the network face and requires "
            "ROCQWASH_MCP_ALLOW_NET=1; actual steps additionally need "
            "confirm_publish, the publish stop-gate key, one stage per "
            "invocation, each layer stopping for verification before the "
            "next (publish stop-gates, never bundled), and stage 4 (the "
            "irreversible publish) also demands deposit_id, the "
            "mechanical stop-gate carry. Minted URLs/DOIs are read "
            "verbatim from responses, never assembled. One JSON report "
            "line; every counter travels wrapped {value, basis} with the "
            "top-level scan_face coverage statement. The CLI's "
            "frozen-vector --selftest route is pre-argparse and not "
            "exposed here (the registered chain_graph precedent); its "
            "INDEX entry awaits its own lane."
        ),
        "elicitation": {
            "identifierParam": "release_title",
            "message": (
                "release_chain plans and executes the issue -> GitHub Release -> Zenodo chain; "
                "with confirm_publish the named stage runs against the live services and stage 4 "
                "publish is irreversible (the CLI's own confirm_publish/deposit_id stop-gates "
                "stay in force behind this confirmation). Confirm the release title (it pins the "
                "deterministic tag slug) of this run before release."
            ),
        },
    },
    # ---- the numeric-probe registration increment: one exact-arithmetic
    # re-verification gate face over the landed claim-gate CLI
    # (tools/numeric_probe.py --claim/--out/--selftest, its real argparse
    # flag face), plus one statement-ingestion batch face over the landed
    # vacgen v2 batch flags (tools/vacgen.py --from-statements/
    # --from-repo, exactly those real argparse flags).  Both zero-network,
    # both ungated.  Additive after the block above: the existing specs
    # and schemas untouched.
    {
        "name": "numeric_probe",
        "kind": "cli",
        "cli": os.path.join("tools", "numeric_probe.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("claim", "--claim"),
            ("out", "--out"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "claim": {"type": "string", "description": "claim file: a JSON array of claim objects, each carrying id, kind, statement, the discriminating field left|interval|target, and source_anchor (tool-required for the probe face; --selftest runs without it); CLI flag --claim"},
                "out": {"type": "string", "description": "additionally write the JSON report to this caller-named path; CLI flag --out"},
                "selftest": {"type": "boolean", "description": "run the frozen 42-vector group in-process and exit (takes no other flag); bare CLI flag --selftest"},
            }
        ),
        "description": (
            "Exact-arithmetic re-verification gate for claimed numerical "
            "verifications (tools/numeric_probe.py, schema "
            "rocqwash-numeric-probe/1): reads the caller-named --claim "
            "JSON array and mechanically re-verifies each claim with "
            "Fraction exact arithmetic, zero floats, zero subprocess, "
            "zero network.  kind rational-bound executes A < B / A <= B / "
            "A = B (entries as p/q strings or declared-precision decimals, "
            "a decimal carrying the band value +/- 10^-d/2 for its d "
            "written fraction digits, an explicit precision k overriding "
            "d, a bare integer an exact point); kind interval-containment "
            "executes x-band containment in [lo, hi]; kind "
            "transcendental-plan (zeta/theta/psi/ln targets) emits a "
            "bound-discipline verification plan and returns PLANNED, the "
            "honest plan-only face until a high-precision backend ticket "
            "lands, never a fabricated numeric verdict; any claim whose "
            "numbers fail to parse lands an honest UNPARSED row.  One "
            "JSON report line: per-claim verdicts (PASS / FAIL / PLANNED "
            "/ UNPARSED) with the exact executed comparison recorded in "
            "each row basis, counts wrapped {value, basis}, and the "
            "top-level scan_face coverage statement.  rc 0 iff no FAIL "
            "and no UNPARSED row; rc 1 names every red row id on stderr "
            "(fail loud); rc 2 usage.  --selftest runs the frozen "
            "42-vector group offline in-process (takes no other flag)."
        ),
    },
    {
        "name": "statement_probes",
        "kind": "cli",
        "cli": os.path.join("tools", "vacgen.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("from_statements", "--from-statements"),
            ("from_repo", "--from-repo"),
        ),
        "schema": _object_schema(
            {
                "from_statements": {"type": "string", "description": "statement-block file: theorem statements in the audited repo's own syntax, one per block, blank-line separated, text exactly as the repo states it (tool-required on this face unless from_repo is given; the two faces are mutually exclusive); CLI flag --from-statements"},
                "from_repo": {"type": "string", "description": "audited repo root: enumerate line-start theorem/lemma declarations in *.lean files (the lean_axiom_sweep enumeration face; .git skipped) and cast each as --from-statements does (tool-required on this face unless from_statements is given; the two faces are mutually exclusive); CLI flag --from-repo"},
            }
        ),
        "description": (
            "Statement-ingestion batch faces over the landed casting CLI "
            "tools/vacgen.py (the v2 batch face, zero-compile, zero "
            "network): --from-statements FILE casts statement blocks "
            "(blank-line separated, the audited repo's own syntax) through "
            "the untouched single-challenge machinery into <out>/casts/"
            "<id>/ with a per-statement JSON at <out>/reports/<id>.json, "
            "the exact block text under <out>/sources/, and <out>/summary."
            "json (schema vacgen-batch-summary/1); --from-repo DIR "
            "enumerates line-start theorem/lemma declarations in *.lean "
            "files (the lean_axiom_sweep enumeration face, .git skipped, "
            "comment bodies not masked) and casts each the same way.  The "
            "two flags are mutually exclusive and either one is "
            "tool-required (calling neither lands the v1 single-challenge "
            "face, which usage-errors rc 1 without --in).  arg_map covers "
            "exactly these two real flags; the batch output root is the "
            "CLI default vacgen_batch_out under the repository root (the "
            "--out redirect is not exposed here; caller duty rides with "
            "the underlying CLI).  Per-statement failures are counted, "
            "never raised: an unparseable statement is an honest UNPARSED "
            "row with the parse reason carried verbatim, never a silent "
            "skip; rc 0 batch complete, rc 1 batch-level fail-loud.  Zero "
            "network, zero compile: the cast writes skeletons, sources, "
            "reports and summary only; the build command line is recorded "
            "as text, never executed."
        ),
    },
    # ---- the vacgen-coq registration increment (ticket 14 work stream 1, the
    # Rocq domain support): one zero-network batch coverage face over the
    # landed Coq-side sibling CLI (tools/vacgen_coq.py --from-v/
    # --taxonomy/--out/--limit/--selftest, exactly the tool's real
    # argparse flag face).  Additive after the block above: the existing
    # specs and schemas untouched.  Dual-domain coverage law: the Lean
    # vacgen_generate face stays for the Lean domain, this face covers the
    # Rocq domain; the sibling CLIs share no code path (architecture and
    # report discipline only).
    {
        "name": "vacgen_coq_generate",
        "kind": "cli",
        "cli": os.path.join("tools", "vacgen_coq.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("from_v", "--from-v"),
            ("taxonomy", "--taxonomy"),
            ("out", "--out"),
            ("limit", "--limit"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "from_v": {"type": "string", "description": "batch input: a .v file, or a directory whose *.v files are walked recursively (.git skipped); tool-required for the batch face; --selftest runs without it; CLI flag --from-v"},
                "taxonomy": {"type": "string", "description": "taxonomy table path (chain: this flag, then the VACGEN_COQ_TAXONOMY environment variable, then the tool-adjacent taxonomy-coq.json, then the builtin starter row); CLI flag --taxonomy"},
                "out": {"type": "string", "description": "batch output root (default: vacgen_coq_batch_out under the repository root); the only disk face the batch face writes, one JSON per statement plus summary.json under it; CLI flag --out"},
                "limit": {"type": "integer", "description": "cap the number of statements processed after enumeration (must be a positive integer, usage error rc 2 otherwise; counted in summary.input.limitApplied); CLI flag --limit"},
                "selftest": {"type": "boolean", "description": "run the in-process offline vector face and exit (takes no other flag): taxonomy-load vector, recognition vectors over the fixture known families, unknown-shape todo_seat vector, hole-face degradation vector, builtin chain-end vector, L1 extraction/split vector, L3 computation vector, batch end-to-end vector inside a TemporaryDirectory; bare CLI flag --selftest"},
            }
        ),
        "description": (
            "Rocq statement-face coverage prober over the landed Coq-side "
            "sibling CLI (tools/vacgen_coq.py, ticket 14 wave 1, the Rocq "
            "domain support; the Lean vacgen_generate face stays for the "
            "Lean domain - dual-domain coverage, the sibling CLIs share no "
            "code path).  The batch face enumerates line-start Rocq "
            "assertion statements in the --from-v .v file or *.v directory "
            "walk (.git skipped), splits each statement into premise and "
            "conclusion faces, classifies every face against the data-driven "
            "taxonomy table (zero family knowledge in-engine), and reports "
            "the Coq-L3 coverage per statement and per batch, with honest "
            "TODO-SEAT degradation for unknown shapes (counted, never "
            "silent): one JSON per statement plus summary.json under --out "
            "(default vacgen_coq_batch_out).  --selftest runs the offline "
            "in-process vector face.  Zero network face, zero compile: no "
            "Rocq process is ever started, the only write root is the "
            "caller-named --out directory."
        ),
    },
    # R2-122 formal-audit trust-face registration increment of four:
    # attest_join, frozen8, verify_vo, gate4_comment_guard.  These faces
    # wire existing differentiated CLI tools (tools/attest_join.py,
    # certify/frozen8.py, verify/verify_vo.py,
    # verify/gate4_comment_guard.py) - zero new tool code, pure MCP-face
    # registration.  Danger gates are baked into the exposure lists
    # themselves: every write-bearing or network-capable flag of frozen8
    # (freeze --out/--tier2, check --json/--attest/--gpg-sig/--tsr, the
    # timestamp subcommand with its freetsa.org TSA leg) is unreachable
    # through the face because no subcommand token or such flag can be
    # formed from the arg_map; gate4_comment_guard's ledger-emit write
    # faces (--emit-ledger/--ledger-tsv, the latter with a script-dir
    # default) stay CLI-side; verify_vo's nargs=2 --require-fresh flag is
    # mechanically unexposable through the repeat-per-item argv builder
    # and stays CLI-side with its constituent judgments already carried
    # by the four-piece face.
    {
        "name": "attest_join",
        "kind": "cli",
        "cli": os.path.join("tools", "attest_join.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("attest", "--attest"),
            ("report", "--report"),
            ("out", "--out"),
            ("basename_fallback", "--basename-fallback"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "attest": {"type": "string", "description": "cw.attest/v1 module archive JSON (read-only input); the run face requires all three of attest/report/out (usage error rc 2 otherwise); CLI flag --attest"},
                "report": {"type": "string", "description": "rocqwash.b-axiom-audit/1 audit report JSON (read-only input); required for the run face; CLI flag --report"},
                "out": {"type": "string", "description": "join table JSON output path (the only disk face this tool writes; written atomically via tmp + rename, sorted keys, byte-identical reruns); required for the run face; CLI flag --out"},
                "basename_fallback": {"type": "boolean", "description": "join on basename + .v for misaligned roots; ambiguous basenames fail loud rc 2 with the ambiguity enumeration (never merged silently); CLI flag --basename-fallback"},
                "selftest": {"type": "boolean", "description": "run the frozen offline vector group (29 vectors) and exit; standalone law: --selftest rejects any run flag with usage error rc 2, and the run face rejects a missing input flag rc 2; CLI flag --selftest"},
            }
        ),
        "description": (
            "Side-by-side join table of the cw.attest/v1 module archive "
            "and the rocqwash.b-axiom-audit/1 audit report "
            "(tools/attest_join.py).  Juxtaposition, never an equality "
            "check: rows are placed side by side for human audit, no "
            "merge verdict is emitted.  Exit contract: 0 joined / 2 "
            "usage or structural ambiguity or invalid audit / 3 archive "
            "trouble degrades to the empty table (rc 3 never weakens the "
            "audit, it only reports the archive side unreadable).  Zero "
            "network face (the frozen-vector selftest self-spawns the "
            "script itself with -I -B, nothing else); the only disk "
            "write is the caller-named --out path.  --selftest runs the "
            "29-vector offline frozen vector group."
        ),
    },
    {
        "name": "frozen8",
        "kind": "cli",
        "cli": os.path.join("certify", "frozen8.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("selftest", "--selftest"),
            ("ledger", "--ledger"),
        ),
        "schema": _object_schema(
            {
                "selftest": {"type": "boolean", "description": "nine-judgment self-proof on offline scratch trees (checked before --ledger when both are passed); CLI flag --selftest"},
                "ledger": {"type": "boolean", "description": "print the ten-entry roster as md5 + relpath rows (LEDGER8 eight + CHECKERS two) and exit 0; a file missing in-roster fails loud rc 9; CLI flag --ledger"},
            }
        ),
        "description": (
            "Frozen-roster certification tool face "
            "(certify/frozen8.py) carrying ONLY its two read-only "
            "top-level faces: --selftest (nine offline judgments over "
            "temporary scratch trees) and --ledger (stdout print of the "
            "ten-entry md5 roster).  This is an exposure-list gate: the "
            "write faces (freeze --out manifest and --tier2 side "
            "roster, check --json reconciliation) and every "
            "network-capable leg (the timestamp subcommand with its "
            "freetsa.org RFC 3161 TSA request, check --attest shelling "
            "to gh, check --gpg-sig shelling to gpg) are NOT reachable "
            "through this face - no subcommand token or such flag can "
            "be formed from the exposed argument set - so the face is "
            "zero-network by construction with no environment gate "
            "needed; those rings (manifest, side roster, disk, git "
            "anchor, gpg, gh attestation, RFC 3161) stay CLI-side.  "
            "With neither flag the child prints usage to stderr and "
            "exits 2 (honest usage error).  The tool's own NETRED "
            "whitelist for its timestamp face covers the CLI lane, not "
            "this MCP face."
        ),
    },
    {
        "name": "verify_vo",
        "kind": "cli",
        "cli": os.path.join("verify", "verify_vo.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("v", "--v"),
            ("vo", "--vo"),
            ("rc", "--rc"),
            ("exit_file", "--exit-file"),
            ("log", "--log"),
            ("magic", "--magic"),
            ("json_out", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "v": {"type": "string", "description": "source .v path (read-only input); required together with vo (usage error rc 2 otherwise; --selftest runs without them); CLI flag --v"},
                "vo": {"type": "string", "description": "compiled .vo path (read-only input); required together with v; CLI flag --vo"},
                "rc": {"type": "integer", "description": "compile exit code (mutually exclusive with exit_file, rc 2 if both passed); CLI flag --rc"},
                "exit_file": {"type": "string", "description": "file whose first line holds the compile exit code (mutually exclusive with rc, rc 2 if both passed); CLI flag --exit-file"},
                "log": {"type": "string", "description": "compile log path (read-only; judged for zero Error lines); CLI flag --log"},
                "magic": {"type": "string", "description": "expected .vo magic bytes in hex (default 436f712100015ff4, the frozen Rocq 9.1 header); CLI flag --magic"},
                "json_out": {"type": "string", "description": "per-piece ledger JSON output path (the only disk face this tool writes, caller-named); CLI flag --json"},
                "selftest": {"type": "boolean", "description": "run the embedded frozen vector group (thirteen judgments) and exit; standalone, checked first; CLI flag --selftest"},
            }
        ),
        "description": (
            "Four-piece green-verdict machine check over a .v/.vo pair "
            "(verify/verify_vo.py): compile exit code (from --rc or "
            "--exit-file), compile log with zero Error lines, .vo "
            "leading 8-byte magic equal to the frozen Rocq 9.1 header, "
            "and .vo mtime strictly fresher than .v.  Exit contract: 0 "
            "PASS / 1 FAIL / 2 usage / 9 missing path or fresh-compile "
            "reject (rc 9 is fail-loud and never merged into ordinary "
            "FAIL).  Zero network, zero subprocess face; probed files "
            "are never written; the only write is the caller-named "
            "--json ledger.  Withheld from this face and CLI-side: "
            "--require-fresh (an nargs=2 flag the repeat-per-item argv "
            "mechanics cannot express; its two constituent judgments - "
            "magic and mtime freshness - are already carried by the "
            "four-piece face).  --selftest runs the thirteen-judgment "
            "embedded vector group."
        ),
    },
    {
        "name": "gate4_comment_guard",
        "kind": "cli",
        "cli": os.path.join("verify", "gate4_comment_guard.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("file", "--file"),
            ("tree", "--tree"),
            ("tree_recursive", "--tree-recursive"),
            ("baseline", "--baseline"),
            ("length_cap", "--length-cap"),
            ("length_fail", "--length-fail"),
            ("no_principle", "--no-principle"),
            ("json_out", "--json"),
        ),
        "schema": _object_schema(
            {
                "file": {"type": "array", "description": "single-file scan targets, repeatable (flag repeated per item); at least one of file/tree/tree_recursive is required (usage error rc 2 otherwise); CLI flag --file"},
                "tree": {"type": "array", "description": "flat directory scan targets (non-recursive), repeatable; CLI flag --tree"},
                "tree_recursive": {"type": "array", "description": "deep directory scan targets (recursive, the v2.1 blind-spot upgrade), repeatable; CLI flag --tree-recursive"},
                "baseline": {"type": "string", "description": "survey-result JSON to compare against (baseline compare mode, read-only); CLI flag --baseline"},
                "length_cap": {"type": "integer", "description": "header comment line-count cap (default 30); over-cap items are review-level unless length_fail is set; CLI flag --length-cap"},
                "length_fail": {"type": "boolean", "description": "promote over-cap findings to hard FAIL (default keeps them review-level, never hard-red); CLI flag --length-fail"},
                "no_principle": {"type": "boolean", "description": "skip the principle-sentence presence judgment; CLI flag --no-principle"},
                "json_out": {"type": "string", "description": "scan report JSON output path (caller-named, the only disk face this face writes); CLI flag --json"},
            }
        ),
        "description": (
            "Five-field header guard and comment-hygiene scanner "
            "(verify/gate4_comment_guard.py v2.1 EXT) over caller-named "
            "files, flat trees, or recursive trees (three domains), "
            "with optional baseline compare mode.  Exit contract: 0 "
            "clean / 1 any FAIL / 2 REVIEW or UNREADABLE or usage - "
            "review items are never hard-red unless --length-fail is "
            "passed.  Zero network, zero subprocess face; scanning is "
            "read-only (one open per file for the header parse); the "
            "only write is the caller-named --json report.  Withheld "
            "from this face and CLI-side (write-bearing): --emit-ledger "
            "(writes the exemption-ledger JSON) and --ledger-tsv (a "
            "write face whose default lands beside the tool itself).  "
            "No --selftest flag exists in the CLI (usage-proven); the "
            "verification face of record is the scan itself on "
            "caller-named inputs."
        ),
    },
    {
        "name": "anchor_guard",
        "kind": "cli",
        "cli": os.path.join("tools", "anchor_guard.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "selftest": {"type": "boolean", "description": "run the embedded two-tier vector suite and exit (tier a pure Python always; the toolchain tier only when BOTH ROCWASH_ROCQ and ROCWASH_COQCHK are present in the child environment, unconfigured = honest skip exit 111 with the SKIP line); takes no other flag (combined flags are refused exit 2 by the tool before argparse); CLI flag --selftest"},
            }
        ),
        "description": (
            "Anchor and certificate guard face (tools/anchor_guard.py) "
            "carrying ONLY its one read-only standalone top-level face: "
            "--selftest, the embedded vector suite on private temporary "
            "fixtures (tier a pure-Python vectors, tier b the guarded "
            "pipeline double-run; exits 0 all pass / 2 assertion failure "
            "/ 111 toolchain tier not configured / 9 configured binary "
            "missing).  This is an exposure-list gate: the guard run "
            "itself (--repo, --manifest) and with it the --out report "
            "write, the private temporary workdir with its --keep "
            "retention face, and every rocq/coqchk toolchain leg are NOT "
            "reachable through this face - no such argument token can be "
            "formed from the exposed argument set - so judging stays "
            "CLI-side (wrapped in tools/cpu_guard.sh there); the CLI has "
            "no standalone census/plan/report-render flags (the census "
            "rules and the stdout summary are internal faces of the "
            "run).  Zero network by construction (import scan zero hits, "
            "stdlib only; binaries resolve from flags or environment, "
            "never downloaded, never simulated); the selftest writes "
            "only its own private temporary directory and removes it.  "
            "If the operator exports both ROCWASH_ROCQ and ROCWASH_COQCHK "
            "into the server environment the selftest's embedded "
            "toolchain tier engages (still zero network, still "
            "private-temporary only).  Combined with any other flag the "
            "tool exits 2 before argparse (honest usage)."
        ),
    },
    {
        "name": "capability_ratchet",
        "kind": "cli",
        "cli": os.path.join("tools", "capability_ratchet.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("measure", "--measure"),
            ("json", "--json"),
            ("gate", "--gate"),
            ("baseline", "--baseline"),
            ("compare", "--compare"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "measure": {"type": "boolean", "description": "derive fresh readings of the frozen nine metrics from the source accounts (data files read in place; two owning tools spawned read-only for their stdout faces and two rendered in-process, so a derivation writes nothing inside the repository); with json prints the single snapshot JSON object; CLI flag --measure"},
                "json": {"type": "boolean", "description": "with measure: print exactly one JSON object, schema rocqwash-capability-ratchet/1; CLI flag --json"},
                "gate": {"type": "boolean", "description": "judge fresh readings against the baseline snapshot: any metric strictly below baseline is rc 1 (a blocking red wherever the gate is mounted, never advisory), flat or above rc 0; CLI flag --gate"},
                "baseline": {"type": "string", "description": "path of the baseline snapshot file (a capability-ratchet ledger line is itself a valid baseline); CLI flag --baseline"},
                "compare": {"type": "string", "description": "path of the capability ledger: validates the whole hash chain and requires the fresh derivation to equal the head line (anti-tamper; with measure the readings print first and the compare verdict decides the exit code); CLI flag --compare"},
                "selftest": {"type": "boolean", "description": "run the frozen twenty-three-vector offline group on canned sources and private temporary ledgers (zero network, zero repository writes; the append face and --from-sha stay CLI-side); CLI flag --selftest"},
            }
        ),
        "description": (
            "Capability ratchet face (tools/capability_ratchet.py, schema "
            "rocqwash-capability-ratchet/1): the nine-metric capability "
            "measurement and regression gate.  measure re-derives the "
            "frozen nine readings from their source accounts only (three "
            "JSON data files, one fixture directory, two owning tools' "
            "stdout faces, and two owning-tool summaries rendered "
            "in-process), never hand-filled, each reading carrying "
            "metric, family (strength or gap-fill), value, basis, "
            "window {from_sha, to_sha}, source; calibration_agreement_rate "
            "is null while the calibration ledger has zero entries "
            "(unmeasured is null, never 0).  gate --baseline is the "
            "blocking regression wall: strictly-below is rc 1, flat or "
            "above rc 0.  compare --ledger validates the append-only hash "
            "chain (seq, prev_digest, digest) and requires fresh equality "
            "with the head line, so a hand-edited or drifted ledger cannot "
            "pass.  Zero network; reads are read-only (a derivation writes "
            "nothing inside the repository); the caller-named "
            "baseline/compare paths are read faces.  Every snapshot "
            "carries tree_state {dirty, changed_paths, scope}: readings "
            "come from the working tree while the window anchor is HEAD, "
            "so a non-clean tree is disclosed on stderr, never guessed "
            "away.  The ledger --append face (it refuses a working tree "
            "that differs from HEAD under the source paths unless "
            "--allow-dirty-anchor is given) and the --from-sha window "
            "override stay CLI-side per the ledger-append-face layer law."
        ),
    },
    # ---- the repo-sync registration increment (one read-only local-git
    # staleness face over the landed tools/repo_sync_status.py; the
    # server-side --require-fresh flag and the initialize repository
    # block hang their contracts on this measurement)
    {
        "name": "repo_sync_status",
        "kind": "cli",
        "cli": os.path.join("tools", "repo_sync_status.py"),
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (
            ("repo", "--repo"),
            ("json", "--json"),
            ("selftest", "--selftest"),
        ),
        "schema": _object_schema(
            {
                "repo": {"type": "string", "description": "repository root to measure (default: the server's ROCWASH_HOME working directory); CLI flag --repo"},
                "json": {"type": "boolean", "description": "write the report JSON object to this path instead of stdout; CLI flag --json"},
                "selftest": {"type": "boolean", "description": "run the six frozen fixture vectors (three offset states, two refusal forms, the schema closed key set) on private temporary directories; zero network; CLI flag --selftest"},
            }
        ),
        "description": (
            "Repository sync offset face (tools/repo_sync_status.py, schema "
            "rocqwash-repo-sync-status/1): one read-only measurement of how "
            "far the working HEAD is ahead of and behind the last fetched "
            "refs/remotes/origin/main, with head_sha, tag, origin_sha, and "
            "an up_to_date verdict, every field a {value, basis} pair.  Zero "
            "network: the origin side is the last fetched ref, never a live "
            "remote query - a re-fetch refreshes it, the measurement stays "
            "local.  An offset that cannot be taken (not a git work tree, "
            "no fetched origin/main) is exit 9 with the reason on stderr, "
            "never a guessed zero.  This is the measurement the server-side "
            "--require-fresh staleness gate and the initialize repository "
            "block report on demand."
        ),
    },
    # ---- the skills/experience/memory builtin read-face registration
    # increment (six faces, kind "builtin": in-server read faces with no
    # backing CLI, the capability_index/symbiosis_status file-face
    # precedent; no subprocess, no gate, zero network, zero writes; the
    # shared argument guard and home gate apply unchanged; every payload
    # passes the serve-time credential scan, a hit being the typed
    # CREDENTIAL-SCAN-REFUSAL error result; registration order as listed,
    # mirrored by EXPECTED_TOOLS in tests/t_mcp_face.py)
    {
        "name": "skills_list",
        "kind": "builtin",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": (),
        "handler": _face_skills_list,
        "schema": _object_schema({}),
        "description": (
            "List the repository skill roster from skills/_index.json "
            "cross-checked against the skills/ directory (in-server builtin "
            "face, kind builtin: no subprocess, no CLI).  Progressive "
            "disclosure: the payload carries per skill only the name and its "
            "two one-line summaries (summaryZh/summaryEn verbatim from the "
            "index), never a body; the full SKILL.md text rides skills_get.  "
            "The cross_check block reports on-disk skill directories missing "
            "from the index and indexed skills missing a SKILL.md on disk, "
            "counted never silent.  Zero network, zero writes, ungated; the "
            "payload passes the serve-time credential scan and a hit is the "
            "typed CREDENTIAL-SCAN-REFUSAL error result."
        ),
    },
    {
        "name": "skills_get",
        "kind": "builtin",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("name",),
        "handler": _face_skills_get,
        "schema": _object_schema(
            {
                "name": {"type": "string", "description": "skill directory name; resolves <ROCWASH_HOME>/skills/<name>/SKILL.md"},
            },
            required=("name",),
        ),
        "description": (
            "Return the full SKILL.md text of one skill by name (in-server "
            "builtin face): the file is resolved as "
            "<ROCWASH_HOME>/skills/<name>/SKILL.md; the name argument must "
            "be a bare single path segment (no separators, no dot segments; "
            "the guard refuses anything else) so the read cannot traverse "
            "out of the skills/ directory.  A missing SKILL.md is a "
            "fail-loud isError result, never a guess.  Zero network, zero "
            "writes, ungated; the payload passes the serve-time credential "
            "scan (a hit is the typed CREDENTIAL-SCAN-REFUSAL error "
            "result)."
        ),
    },
    {
        "name": "exp_list",
        "kind": "builtin",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("tag", "type"),
        "handler": _face_exp_list,
        "schema": _object_schema(
            {
                "tag": {"type": "string", "description": "optional filter: a card matches when this tag is in its tags list"},
                "type": {"type": "string", "description": "optional filter: exact match on the card type field"},
            }
        ),
        "description": (
            "List the experience card index from experience/_index.json "
            "(in-server builtin face): index-level rows only (the index "
            "entry shape verbatim: id, titles, tags, type, status, updated, "
            "path), never a card body; the full card text rides exp_get.  "
            "Optional filters: tag (a card matches when the tag is in its "
            "tags list) and type (exact match on the card type); both "
            "optional, AND-composed, a zero-count result is a legal "
            "outcome.  Zero network, zero writes, ungated; the payload "
            "passes the serve-time credential scan (a hit is the typed "
            "CREDENTIAL-SCAN-REFUSAL error result)."
        ),
    },
    {
        "name": "exp_get",
        "kind": "builtin",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("id",),
        "handler": _face_exp_get,
        "schema": _object_schema(
            {
                "id": {"type": "string", "description": "experience card id, looked up in experience/_index.json"},
            },
            required=("id",),
        ),
        "description": (
            "Return the full text of one experience card by id (in-server "
            "builtin face): the id is looked up in experience/_index.json "
            "and the card file is read at the entry's path, resolved inside "
            "the repository root only (a path that escapes the root is a "
            "fail-loud isError result, never followed).  An unknown id or a "
            "missing card file is a fail-loud isError result.  Zero "
            "network, zero writes, ungated; the payload passes the "
            "serve-time credential scan (a hit is the typed "
            "CREDENTIAL-SCAN-REFUSAL error result)."
        ),
    },
    {
        "name": "memory_list",
        "kind": "builtin",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": (),
        "handler": _face_memory_list,
        "schema": _object_schema({}),
        "description": (
            "List memory cards with their frontmatter summaries only "
            "(in-server builtin face).  Memory root: the ROCQWASH_MEMORY_ROOT "
            "environment variable when set, else the in-repo fixture root "
            "<ROCWASH_HOME>/tests/fixtures/memory (the CI-testable default); "
            "the live memory root is served by pointing ROCQWASH_MEMORY_ROOT "
            "at a CLI memories project memory directory, e.g. "
            "C:/Users/Live/.zcode/cli/memories/projects/<key>/memory.  "
            "Privacy boundary: the payload carries per card only id, name, "
            "type and description from the frontmatter and never a card "
            "body; bodies ride memory_get.  Zero network, zero writes, "
            "ungated; the payload passes the serve-time credential scan (a "
            "hit is the typed CREDENTIAL-SCAN-REFUSAL error result)."
        ),
    },
    {
        "name": "memory_get",
        "kind": "builtin",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("id",),
        "handler": _face_memory_get,
        "schema": _object_schema(
            {
                "id": {"type": "string", "description": "memory card id (file stem); resolves <memory-root>/<id>.md"},
            },
            required=("id",),
        ),
        "description": (
            "Return the full text of one memory card by id (in-server "
            "builtin face): the card is resolved as <memory-root>/<id>.md "
            "under the same root as memory_list (ROCQWASH_MEMORY_ROOT, else "
            "the in-repo fixture root tests/fixtures/memory); the id must "
            "be a bare single path segment.  Serve-time credential scan: "
            "the payload is scanned for the frozen token shapes ghp_, "
            "github_pat_, PRIVATE KEY, password= and api_key= and a hit is "
            "the typed CREDENTIAL-SCAN-REFUSAL error result (isError true "
            "naming the hit tokens, the content never returned).  Zero "
            "network, zero writes, ungated."
        ),
    },
    {
        "name": "tasks_create",
        "kind": "task",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("lane", "tool", "args"),
        "dash_exempt_arrays": ("args",),
        "handler": _face_tasks_create,
        "schema": _object_schema(
            {
                "lane": {
                    "type": "string",
                    "enum": list(_TASKS_LANES),
                    "description": (
                        "the named slow lane (M-U5): ratchet_measure = "
                        "tools/capability_ratchet.py --measure, meta_selftests = "
                        "tests/test_tool_selftests.py, run_tests = tests/run_tests.sh, "
                        "vacgen_batch = tools/vacgen.py with the caller --in/--out "
                        "family, generic = one registered tools/ CLI face of this "
                        "server; the four named lanes are the recommended route for "
                        "all long-running lane work"
                    ),
                },
                "tool": {
                    "type": "string",
                    "description": (
                        "generic lane only: the registered MCP face name whose "
                        "underlying CLI lives under tools/ (any other value is the "
                        "typed TASK-TOOL-UNKNOWN refusal); forbidden on the named "
                        "lanes (TASK-TOOL-CONFLICT)"
                    ),
                },
                "args": {
                    "type": "array",
                    "description": (
                        "generic and vacgen_batch lanes only: the argv tail after the "
                        "CLI path; every flag item must already be exposed on the "
                        "tool's registered MCP faces (TASK-ARGS-FLAG otherwise), "
                        "empty items refused (TASK-ARGS-EMPTY); forbidden on the "
                        "ratchet_measure/meta_selftests/run_tests lanes "
                        "(TASK-ARGS-CONFLICT)"
                    ),
                },
            },
            required=("lane",),
        ),
        "description": (
            "Admit one async slow-lane task and return its taskId immediately "
            "(in-server face, spec kind task): the lane is validated against the "
            "frozen lane table, admitted under the bounded queue (cap 4 "
            "unfinished; overflow is the typed TASK-QUEUE-FULL refusal, never a "
            "silent drop) and debounced per lane (a second admission of a lane "
            "with an unfinished task is the typed TASK-LANE-BUSY refusal), then "
            "the lane child is spawned in the background (cwd = the repository "
            "root, PYTHONUTF8=1 forced, captured pipes) and the result text is "
            "one JSON line {taskId, lane, status:\"queued\"} -- the tsk_ serial "
            "returned at admission time; tasks_status is the truth for "
            "everything after.  Routing (M-U5): the four named lanes "
            "(ratchet_measure / meta_selftests / run_tests / vacgen_batch) are "
            "the recommended route for all long-running lane work.  The generic "
            "lane whitelist is the registered tool names only (TASK-TOOL-UNKNOWN "
            "otherwise), its flags must "
            "already be exposed on the tool's own registered MCP faces so no "
            "withheld write face can be formed, and a net-gated face is refused "
            "without the opt-in (TASK-NET-GATED, default deny preserved).  "
            "Typed guard refusals ride -32602 (M-U7: one threading.Lock "
            "registry, bounded queue, duplicate-lane debounce)."
        ),
    },
    {
        "name": "tasks_status",
        "kind": "task",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("taskId",),
        "handler": _face_tasks_status,
        "schema": _object_schema(
            {
                "taskId": {
                    "type": "string",
                    "description": "the tsk_ serial returned by tasks_create",
                },
            },
            required=("taskId",),
        ),
        "description": (
            "Report one async task by id (in-server face, spec kind task): one "
            "JSON line {taskId, lane, status, elapsed, rc, artifactPath, reason}. "
            "status is queued / running / done / failed / cancelled / not-run: "
            "a task cancelled while still queued is the honest not-run state and "
            "never failed (M-U6: NOT-RUN and failed never mix), a deadline kill "
            "is failed with the reason naming timeout (M-U7), elapsed is seconds "
            "(creation to the terminal time for terminal tasks, creation to now "
            "otherwise), rc stays null until a real child exit is known, and "
            "artifactPath is the bound artifact log path (null for a "
            "never-started task).  Unknown id = the typed TASK-UNKNOWN-ID "
            "refusal (-32602)."
        ),
    },
    {
        "name": "tasks_cancel",
        "kind": "task",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("taskId",),
        "handler": _face_tasks_cancel,
        "schema": _object_schema(
            {
                "taskId": {
                    "type": "string",
                    "description": "the tsk_ serial returned by tasks_create",
                },
            },
            required=("taskId",),
        ),
        "description": (
            "Cancel one async task and kill its whole process tree (in-server "
            "face, spec kind task): the record flips first under the registry "
            "lock (a running task lands cancelled, a still-queued task lands "
            "not-run because the lane child never started), then the tree dies "
            "by Windows taskkill /T /F on the child pid or POSIX killpg SIGKILL "
            "on the child's own process group.  Unknown id = the typed "
            "TASK-UNKNOWN-ID refusal; an already-terminal task refuses the "
            "typed TASK-NOT-CANCELLABLE error (-32602, no silent pretend)."
        ),
    },
    {
        "name": "tasks_result",
        "kind": "task",
        "net_gated": False,
        "fixed_args": [],
        "arg_map": (),
        "params": ("taskId",),
        "handler": _face_tasks_result,
        "schema": _object_schema(
            {
                "taskId": {
                    "type": "string",
                    "description": "the tsk_ serial returned by tasks_create",
                },
            },
            required=("taskId",),
        ),
        "description": (
            "Answer one terminal async task (in-server face, spec kind task): "
            "one JSON line {taskId, lane, status, rc, verdict, artifactPath, "
            "md5, stdoutTail, reason}.  The verdict law (M-U6) is compliant: rc "
            "0 on a done task = PASS, every failed finish (non-zero rc, spawn "
            "failure, the timeout tree kill) = FAIL -- never a false PASS -- and "
            "the never-started / cancelled states = NOT-RUN; md5 is the bound "
            "artifact log digest taken at finalize over the exact written bytes "
            "and stdoutTail is the last 2KB of child stdout.  A queued or "
            "running task is the typed TASK-NOT-TERMINAL refusal; unknown id the "
            "typed TASK-UNKNOWN-ID refusal (-32602)."
        ),
    },
]

TOOLS_BY_NAME = {spec["name"]: spec for spec in TOOL_SPECS}

_TYPE_CHECKS = {
    "string": lambda value: isinstance(value, str),
    "number": lambda value: isinstance(value, (int, float)) and not isinstance(value, bool),
    "integer": lambda value: isinstance(value, int) and not isinstance(value, bool),
    "boolean": lambda value: isinstance(value, bool),
    "array": lambda value: isinstance(value, list)
    and all(isinstance(item, str) for item in value),
}


# ---- protocol elicitation (M-U8..U10) ----
#
# Seven write-bearing faces (registry_fix, registry_regen,
# ai_flavor_apply_plan, release_chain, source_fetch, uplink_verify,
# pushci_status) declare an elicitation strategy {identifierParam,
# message} in their spec.  A tools/call to a strategy face is a
# challenge - response pair: the first call without both control fields
# confirm_token/confirm_identifier is answered with the structured
# elicitationRequired challenge (one JSON line, the in-process nonce as
# challenge) and a challenge-issued audit event; the re-call carrying
# confirm_token = the nonce plus confirm_identifier = the verbatim
# identifierParam value releases the original call (outcome confirmed);
# an unknown or expired nonce, or a non-verbatim identifier, is the
# typed ELICITATION-REFUSED error result (outcome refused-mismatch).
# The nonce is single use, binds the exact (tool, arguments) pair via
# the canonical args digest, and lives 300 s (ELICITATION_TTL_S); a
# repeat challenge of the same arguments inside the TTL is idempotent
# (same nonce returned, expiry refreshed).  Gate independence (M-U9):
# this gate is the server-side outer pre-gate in front of argument
# validation and the child invocation - it neither sets nor reads
# ROCQWASH_MCP_ALLOW_NET (the default-deny net gate stays ahead of it)
# and never touches release_chain's confirm_publish/deposit_id
# stop-gates, which live in the CLI and stay as-is; the two control
# fields are popped from the argument dict before validation and the
# argv build, so no child can ever see them.  Audit ledger (M-U10):
# one append-only JSONL line per outcome - ts, tool, args-digest,
# challenge, outcome, pure facts and never a self-verdict - at
# docs/elicitations.jsonl under ROCWASH_HOME, redirectable with env
# ROCQWASH_ELICITATION_LOG (the suite pins it at a temporary file).

ELICITATION_LOG_ENV = "ROCQWASH_ELICITATION_LOG"
ELICITATION_TTL_S = 300
ELICITATION_CONFIRM_FIELDS = ("confirm_token", "confirm_identifier")
ELICITATION_LOG_PARTS = ("docs", "elicitations.jsonl")

_ELICITATION_LOCK = threading.Lock()
_ELICITATION_BY_NONCE = {}
_ELICITATION_BY_DIGEST = {}

# The typed refusal reasons (the refusal body names the token and the
# detail, never the challenge store internals).
_ELICITATION_REFUSAL_DETAIL = {
    "UNKNOWN-CHALLENGE": (
        "the confirm_token nonce is unknown for this (tool, arguments) "
        "pair (a nonce is single use and binds exactly the challenged call)"
    ),
    "EXPIRED-CHALLENGE": (
        "the confirm_token nonce is past its {0} s TTL".format(ELICITATION_TTL_S)
    ),
    "IDENTIFIER-MISMATCH": (
        "confirm_identifier is not the verbatim identifierParam value of "
        "this call"
    ),
    "MALFORMED-CONFIRMATION": (
        "confirm_token and confirm_identifier must both be strings"
    ),
}


def _elicitation_digest(name, arguments):
    """Canonical digest of one gated call: the tool name plus the argument
    set minus the two control fields.  The confirm re-call carries the
    same argument set, so the digest binds the nonce to the original
    call and no nonce can release a different one."""
    payload = {
        "tool": name,
        "arguments": {
            key: arguments[key]
            for key in sorted(arguments)
            if key not in ELICITATION_CONFIRM_FIELDS
        },
    }
    blob = json.dumps(payload, sort_keys=True, ensure_ascii=True)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _elicitation_prune_locked(now):
    """Drop expired challenges from the store (caller holds the lock)."""
    dead = [
        nonce
        for nonce, rec in _ELICITATION_BY_NONCE.items()
        if rec["expires"] <= now
    ]
    for nonce in dead:
        rec = _ELICITATION_BY_NONCE.pop(nonce)
        if _ELICITATION_BY_DIGEST.get(rec["digest"]) == nonce:
            del _ELICITATION_BY_DIGEST[rec["digest"]]


def _elicitation_challenge(name, spec, arguments, now=None):
    """Mint (or idempotently reuse) the in-process challenge nonce for one
    gated call.  The same tool and the same arguments inside the TTL
    return the same nonce with the expiry refreshed (the repeat-challenge
    idempotence); a new argument set mints a fresh nonce.  Returns the
    (nonce, digest) pair."""
    if now is None:
        now = time.time()
    digest = _elicitation_digest(name, arguments)
    identifier_param = spec["elicitation"]["identifierParam"]
    with _ELICITATION_LOCK:
        _elicitation_prune_locked(now)
        nonce = _ELICITATION_BY_DIGEST.get(digest)
        if nonce is not None:
            _ELICITATION_BY_NONCE[nonce]["expires"] = now + ELICITATION_TTL_S
            return nonce, digest
        nonce = os.urandom(16).hex()
        _ELICITATION_BY_NONCE[nonce] = {
            "tool": name,
            "digest": digest,
            "identifier_param": identifier_param,
            "identifier_value": arguments.get(identifier_param),
            "expires": now + ELICITATION_TTL_S,
        }
        _ELICITATION_BY_DIGEST[digest] = nonce
        return nonce, digest


def _elicitation_release(name, spec, arguments, token, identifier, now=None):
    """The M-U8 release law: the nonce must be known, unexpired, and bound
    to this exact (tool, arguments) pair, and confirm_identifier must
    equal the identifierParam value of this call verbatim.  Returns None
    to release the original call, else the typed refusal reason token.
    The nonce is consumed on release (single use)."""
    if now is None:
        now = time.time()
    if not isinstance(token, str) or not isinstance(identifier, str):
        return "MALFORMED-CONFIRMATION"
    digest = _elicitation_digest(name, arguments)
    with _ELICITATION_LOCK:
        rec = _ELICITATION_BY_NONCE.get(token)
        if rec is None or rec["tool"] != name or rec["digest"] != digest:
            return "UNKNOWN-CHALLENGE"
        if rec["expires"] <= now:
            _elicitation_prune_locked(now)
            return "EXPIRED-CHALLENGE"
        expected = arguments.get(spec["elicitation"]["identifierParam"])
        if identifier != expected:
            return "IDENTIFIER-MISMATCH"
        _ELICITATION_BY_NONCE.pop(token, None)
        if _ELICITATION_BY_DIGEST.get(digest) == token:
            del _ELICITATION_BY_DIGEST[digest]
        return None


def _elicitation_refusal_text(reason):
    """The typed refusal body for one release-law failure."""
    return (
        "ELICITATION-REFUSED-{0}: {1}. Call this face again without the "
        "confirm fields to receive a fresh challenge, then resend "
        "confirm_token plus confirm_identifier (the identifierParam value "
        "verbatim)."
    ).format(reason, _ELICITATION_REFUSAL_DETAIL[reason])


def _elicitation_audit_path():
    """The audit ledger path: env override first, then
    <ROCWASH_HOME>/docs/elicitations.jsonl; None when neither resolves
    (the event is dropped with one stderr note, never a guessed path)."""
    override = os.environ.get(ELICITATION_LOG_ENV, "")
    if override:
        return override
    home = os.environ.get(HOME_ENV, "")
    if home:
        return os.path.join(home, *ELICITATION_LOG_PARTS)
    return None


def _elicitation_audit(name, digest, challenge, outcome):
    """M-U10 audit ledger: one append-only JSONL line of pure facts (ts,
    tool, args-digest, challenge, outcome); it records what happened and
    never judges itself green.  A write failure is one stderr note (the
    serving face never dies on the ledger), never a silent pretend."""
    path = _elicitation_audit_path()
    if path is None:
        _log(
            "elicitation audit dropped (no ledger path): tool={0} "
            "outcome={1}".format(name, outcome)
        )
        return
    event = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "tool": name,
        "args-digest": digest,
        "challenge": challenge,
        "outcome": outcome,
    }
    try:
        parent = os.path.dirname(path)
        if parent and not os.path.isdir(parent):
            os.makedirs(parent)
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, sort_keys=True) + "\n")
    except OSError as exc:
        _log("elicitation audit write failed: {0!r}".format(exc))


def _elicitation_gate(msg_id, name, spec, arguments):
    """The M-U8 outer pre-gate shared by every strategy face.  Pops the two
    control fields from the argument dict in place (they are protocol
    fields, not schema properties, and must stay away from validation and
    the argv build).  Returns None to release the original call, else the
    tools/call response to send instead: the structured
    elicitationRequired challenge (missing fields) or the typed refusal
    (a confirmation that fails the release law)."""
    strategy = spec.get("elicitation")
    if strategy is None or not isinstance(arguments, dict):
        return None
    token = arguments.pop("confirm_token", None)
    identifier = arguments.pop("confirm_identifier", None)
    if token is None or identifier is None:
        # No confirmation attempt (one or both control fields missing):
        # issue or idempotently reuse the challenge.
        nonce, digest = _elicitation_challenge(name, spec, arguments)
        _elicitation_audit(name, digest, nonce, "challenge-issued")
        body = {
            "elicitationRequired": True,
            "challenge": nonce,
            "identifierParam": strategy["identifierParam"],
            "message": strategy["message"],
        }
        return _tool_result(msg_id, json.dumps(body, sort_keys=True), False)
    digest = _elicitation_digest(name, arguments)
    reason = _elicitation_release(name, spec, arguments, token, identifier)
    if reason is not None:
        _elicitation_audit(
            name, digest,
            token if isinstance(token, str) else None,
            "refused-mismatch",
        )
        return _tool_result(msg_id, _elicitation_refusal_text(reason), True)
    _elicitation_audit(name, digest, token, "confirmed")
    return None


def _log(message):
    """Diagnostics go to stderr; stdout carries protocol lines only."""
    sys.stderr.write(message + "\n")
    sys.stderr.flush()


def _emit(payload):
    """Write one compact JSON-RPC line in UTF-8 and flush."""
    data = json.dumps(payload, ensure_ascii=False)
    sys.stdout.buffer.write((data + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()


def _result(msg_id, result):
    return {"jsonrpc": "2.0", "id": msg_id, "result": result}


def _error(msg_id, code, message):
    return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": code, "message": message}}


def _tool_result(msg_id, text, is_error):
    return _result(
        msg_id,
        {"content": [{"type": "text", "text": text}], "isError": bool(is_error)},
    )


def _deny_text(name):
    return (
        "denied by default security face: capability '{0}' drives network or heavy "
        "tooling and is disabled unless the environment variable {1}=1 is set. "
        "See docs/mcp.md section 5 for the security face."
    ).format(name, ALLOW_NET_ENV)


def _timeout_s():
    raw = os.environ.get(TIMEOUT_ENV, "")
    if not raw:
        return DEFAULT_TIMEOUT_S
    try:
        value = int(raw)
    except ValueError:
        _log("invalid {0}={1!r}; using default {2}s".format(TIMEOUT_ENV, raw, DEFAULT_TIMEOUT_S))
        return DEFAULT_TIMEOUT_S
    return value if value > 0 else DEFAULT_TIMEOUT_S


def _validate_arguments(spec, arguments):
    if not isinstance(arguments, dict):
        raise InvalidParams("Invalid params: arguments must be an object")
    # The task-kind faces declare their args array dash-exempt: the argv
    # tail they carry is a flag family by design, and the lane law in the
    # handler (TASK-ARGS-FLAG, only flags already exposed on the tool's
    # registered MCP faces) owns the flag whitelist instead.  Every other
    # array argument keeps the standing no-leading-dash law.
    dash_exempt = set(spec.get("dash_exempt_arrays", ()))
    properties = spec["schema"]["properties"]
    for key, value in arguments.items():
        if key not in properties:
            raise InvalidParams("Invalid params: unknown argument '{0}'".format(key))
        expected = properties[key]["type"]
        if not _TYPE_CHECKS[expected](value):
            raise InvalidParams(
                "Invalid params: argument '{0}' must be of type {1}".format(key, expected)
            )
        if expected == "string" and value.startswith("-"):
            raise InvalidParams(
                "Invalid params: argument '{0}' must not start with '-'".format(key)
            )
        if expected == "array" and key not in dash_exempt and any(
            item.startswith("-") for item in value
        ):
            raise InvalidParams(
                "Invalid params: array argument '{0}' must not contain "
                "items starting with '-'".format(key)
            )
        choices = properties[key].get("enum")
        if choices is not None and value not in choices:
            # A value outside the declared enum is refused at the guard and
            # never forwarded to the CLI: the enum is how a choice-pinned
            # face declares its withheld choices (the auto tier of the
            # red-event router, the import/intake append legs, the
            # write-bearing i18n pipeline stages).
            raise InvalidParams(
                "Invalid params: argument '{0}' must be one of: {1}".format(
                    key, ", ".join(str(item) for item in choices)
                )
            )
    for key in spec["schema"]["required"]:
        if key not in arguments:
            raise InvalidParams("Invalid params: missing required argument '{0}'".format(key))


def _build_argv(spec, arguments, cli_path):
    """Map schema arguments onto the INDEX entry-line call form.

    Booleans: True appends the flag, False omits it. Values marked '@N' are
    positional. Arrays (RQW13 batch 1): for a positional target the items
    extend the argv in order (an argparse nargs="*" face); for a value flag
    the flag is repeated once per item (an argparse action="append" face).
    Everything else is a value flag passed as --flag value.
    """
    argv = [sys.executable, cli_path]
    argv.extend(spec["fixed_args"])
    for key, flag in spec["arg_map"]:
        if key not in arguments:
            continue
        value = arguments[key]
        if isinstance(value, bool):
            if value:
                argv.append(flag)
        elif isinstance(value, list):
            if flag.startswith("@"):
                argv.extend(str(item) for item in value)
            else:
                for item in value:
                    argv.extend([flag, str(item)])
        elif flag.startswith("@"):
            argv.append(str(value))
        else:
            argv.extend([flag, str(value)])
    return argv


def _run_cli(argv, cwd):
    """Run a tool CLI with captured streams and a hard timeout."""
    timeout_s = _timeout_s()
    try:
        completed = subprocess.run(
            argv,
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout_s,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return None, "", "tool call timed out after {0}s; child process killed".format(timeout_s)
    except OSError as exc:
        return None, "", "tool call failed to start: {0}".format(exc)
    out = completed.stdout.decode("utf-8", "replace")
    err = completed.stderr.decode("utf-8", "replace")
    code = completed.returncode
    if code is None:
        return None, out, err
    return code, out, err


def _measured(value, basis):
    """One measured field: the value and where it came from."""
    return {"value": value, "basis": basis}


def _git_local(repo, *args):
    """One local git plumbing call for the self-description and staleness
    faces: local working-tree reads only, no remote contact, no credential
    contact.  (None, reason) on any failure."""
    try:
        completed = subprocess.run(
            ["git", "-C", repo] + list(args),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None, "the git call failed to run"
    if completed.returncode != 0:
        return None, completed.stderr.decode("utf-8", "replace").strip()
    return completed.stdout.decode("utf-8", "replace").strip(), ""


def _version_block(home):
    """The repository self-description block of the initialize response:
    head_sha, tag, census_count, selftest_digest, each {value, basis}.  A
    field that cannot be measured carries an empty or null value and a
    basis naming the reason, so a stale or unusual checkout is visible,
    never guessed."""
    block = {
        "selftest_digest": _measured(
            hashlib.sha256(
                "\n".join(sorted(spec["name"] for spec in TOOL_SPECS)).encode("utf-8")
            ).hexdigest(),
            "sha256 over the sorted registered capability names, one per line",
        )
    }
    if not home or not os.path.isdir(home):
        reason = "environment variable {0} is not set to a repository root".format(HOME_ENV)
        block["head_sha"] = _measured("", reason)
        block["tag"] = _measured("", reason)
        block["census_count"] = _measured(None, reason)
        return block
    sha, err = _git_local(home, "rev-parse", "HEAD")
    if sha is None:
        block["head_sha"] = _measured("", "not measurable: {0}".format(err or "git failed"))
    else:
        block["head_sha"] = _measured(sha, "git rev-parse HEAD at {0}".format(home))
    tag, terr = _git_local(home, "describe", "--tags", "--exact-match", "HEAD")
    if tag is None:
        block["tag"] = _measured("", "no tag names this commit ({0})".format(terr or "git failed"))
    else:
        block["tag"] = _measured(tag, "git describe --tags --exact-match HEAD")
    census = None
    cbasis = "docs/census-tools.json meta.py_files_censused at {0}".format(home)
    try:
        with open(os.path.join(home, "docs", "census-tools.json"), "r", encoding="utf-8") as handle:
            census = json.load(handle).get("meta", {}).get("py_files_censused")
    except (OSError, ValueError):
        cbasis = "docs/census-tools.json unreadable at {0}".format(home)
    block["census_count"] = _measured(census, cbasis)
    return block


def _sync_offset(home):
    """The staleness measurement behind --require-fresh: (ahead, behind,
    reason); ahead and behind are None when the offset cannot be taken."""
    if not home or not os.path.isdir(home):
        return None, None, "environment variable {0} is not set to a repository root".format(HOME_ENV)
    head, err = _git_local(home, "rev-parse", "HEAD")
    if head is None:
        return None, None, "git rev-parse HEAD failed at {0} ({1})".format(home, err or "git failed")
    origin, oerr = _git_local(home, "rev-parse", "--verify", "refs/remotes/origin/main")
    if origin is None:
        return None, None, (
            "refs/remotes/origin/main does not resolve at {0} ({1}); fetch the remote first".format(home, oerr or "unresolved")
        )
    counts, cerr = _git_local(home, "rev-list", "--left-right", "--count", "HEAD...refs/remotes/origin/main")
    if counts is None or len(counts.split()) != 2:
        return None, None, "the offset count failed ({0})".format(cerr or counts)
    ahead_s, behind_s = counts.split()
    return int(ahead_s), int(behind_s), ""


def _require_fresh_refusal(home):
    """The --require-fresh gate decision: "" when serving may proceed,
    otherwise the refusal text naming the refresh command."""
    ahead, behind, reason = _sync_offset(home)
    if ahead is None:
        return (
            "REQUIRE-FRESH REFUSAL: the sync offset at {0} cannot be measured ({1}).\n"
            "The flag serves only what is verifiably fresh; refresh the repository "
            "or drop the flag (tools/repo_sync_status.py reports the same offset on demand)."
        ).format(home, reason)
    if behind > 0:
        return (
            "REQUIRE-FRESH REFUSAL: the repository at {0} is behind the last fetched "
            "origin/main by {1} commit(s) (ahead {2}).\n"
            "Refusing to serve a stale tree; refresh first, then restart:\n"
            '  git -C "{3}" pull --ff-only\n'
            "(or drop --require-fresh to serve anyway; tools/repo_sync_status.py "
            "reports the same offset on demand)."
        ).format(home, behind, ahead, home)
    return ""


def _handle_initialize(msg_id, params):
    requested = ""
    if isinstance(params, dict):
        value = params.get("protocolVersion")
        if isinstance(value, str) and value:
            requested = value
    version = requested or PROTOCOL_VERSION_DEFAULT
    return _result(
        msg_id,
        {
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {
                "name": SERVER_NAME,
                "version": SERVER_VERSION,
                "repository": _version_block(os.environ.get(HOME_ENV, "")),
            },
        },
    )


def _tools_listing():
    return [
        {
            "name": spec["name"],
            "description": spec["description"],
            "inputSchema": spec["schema"],
        }
        for spec in TOOL_SPECS
    ]


def _handle_tools_call(msg_id, params):
    name = params.get("name")
    if not isinstance(name, str) or not name:
        raise InvalidParams("Invalid params: params.name must be a non-empty string")
    spec = TOOLS_BY_NAME.get(name)
    if spec is None:
        raise InvalidParams("Unknown tool: {0}".format(name))
    arguments = params.get("arguments")
    if arguments is None:
        arguments = {}
    if spec["net_gated"] and os.environ.get(ALLOW_NET_ENV) != "1":
        return _tool_result(msg_id, _deny_text(name), True)
    # The elicitation outer pre-gate (M-U8): every strategy face answers
    # the challenge first and releases the original call only on a
    # confirmation that satisfies the release law.  It sits after the
    # default-deny net gate (which stays the outermost server gate) and
    # before argument validation and the child invocation; the two control
    # fields are popped from the argument dict in place, so they never
    # reach the schema guard or a child argv.
    elicitation = _elicitation_gate(msg_id, name, spec, arguments)
    if elicitation is not None:
        return elicitation
    _validate_arguments(spec, arguments)
    home = os.environ.get(HOME_ENV, "")
    if not home:
        return _tool_result(
            msg_id,
            "capability '{0}' cannot run: environment variable {1} is not set; set it to "
            "the rocqwash repository root and restart the server (docs/mcp.md section 4).".format(name, HOME_ENV),
            True,
        )
    if spec["kind"] == "builtin":
        # In-server read face (the skills/experience/memory increment): no
        # subprocess, no argv build; the shared argument guard above
        # already enforced the closed schema.  The serve-time credential
        # scan inside the handler raises the typed refusal, which this
        # path converts into the typed isError result; the payload never
        # reaches the wire on a hit.
        try:
            return spec["handler"](msg_id, arguments)
        except SensitiveContentError as exc:
            return _tool_result(msg_id, _scan_refusal_text(exc.hits), True)
    if spec["kind"] == "task":
        # In-server async face (the M-U task layer): the call itself never
        # spawns or waits on a lane child (tasks_create admits and returns
        # at once; the daemon worker owns the child); the shared argument
        # guard above already enforced the closed schema, and the handler
        # applies the lane law -- its typed refusals raise InvalidParams,
        # which the dispatcher turns into the -32602 wire envelope.
        return spec["handler"](msg_id, arguments)
    if spec["kind"] == "file":
        path = os.path.join(home, spec["path"])
        if not os.path.isfile(path):
            return _tool_result(
                msg_id,
                "capability '{0}': file not found: {1}".format(name, path),
                True,
            )
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as handle:
                text = handle.read()
        except OSError as exc:
            return _tool_result(
                msg_id,
                "capability '{0}': read failed: {1}".format(name, exc),
                True,
            )
        return _tool_result(msg_id, text, False)
    cli_path = os.path.join(home, spec["cli"])
    if not os.path.isfile(cli_path):
        return _tool_result(
            msg_id,
            "capability '{0}': underlying CLI not found: {1}. Registered ahead of its "
            "landing; see docs/mcp.md section 6.".format(name, cli_path),
            True,
        )
    argv = _build_argv(spec, arguments, cli_path)
    code, out, err = _run_cli(argv, home)
    if code is None:
        return _tool_result(msg_id, err or "tool call failed", True)
    chunks = []
    if out:
        chunks.append(out.rstrip("\r\n"))
    if err:
        chunks.append("[stderr] " + err.rstrip("\r\n"))
    text = "\n".join(chunks) if chunks else "(no output)"
    return _tool_result(msg_id, "exit code: {0}\n{1}".format(code, text), code != 0)


def _dispatch(message):
    if not isinstance(message, dict):
        return _error(None, INVALID_REQUEST, "Invalid Request: expected one JSON object per line")
    msg_id = message.get("id")
    if "id" not in message:
        # A notification gets no response under JSON-RPC 2.0 and MCP.
        _log("notification consumed without response: {0!r}".format(message.get("method")))
        return None
    method = message.get("method")
    if not isinstance(method, str):
        return _error(msg_id, INVALID_REQUEST, "Invalid Request: method must be a string")
    if method == "initialize":
        return _handle_initialize(msg_id, message.get("params"))
    if method == "tools/list":
        return _result(msg_id, {"tools": _tools_listing()})
    if method == "tools/call":
        params = message.get("params")
        if not isinstance(params, dict):
            return _error(msg_id, INVALID_PARAMS, "Invalid params: params must be an object")
        try:
            return _handle_tools_call(msg_id, params)
        except InvalidParams as exc:
            return _error(msg_id, INVALID_PARAMS, str(exc))
        except OSError as exc:
            return _error(msg_id, INTERNAL_ERROR, "Internal error: {0}".format(exc))
    if method == "ping":
        # MCP ping, the one method R-1 adds to the dispatcher (the design
        # enumeration initialize/tools/list/tools/call/ping): it answers an
        # empty result on both transports.
        return _result(msg_id, {})
    return _error(msg_id, METHOD_NOT_FOUND, "Method not found: {0}".format(method))


def _dispatch_message(message):
    """One parsed JSON-RPC message object in, one response object out.

    The single dispatcher face both transports feed: the stdio loop and
    the HTTP endpoint call it unchanged, so a route rule lands on both
    wires at once.  A route exception becomes an INTERNAL_ERROR
    envelope, never a traceback on the wire; a notification returns None
    (no response under JSON-RPC 2.0 and MCP).
    """
    try:
        return _dispatch(message)
    except Exception as exc:  # fail loud on the wire, keep serving
        msg_id = message.get("id") if isinstance(message, dict) else None
        _log("internal error: {0!r}".format(exc))
        return _error(msg_id, INTERNAL_ERROR, "Internal error: {0}".format(exc))


def _selftest():
    """Run the frozen interface-shape and dispatcher round-trip vectors;
    return 0 green or 1 red.

    V1-V4 inspect module state only (the spec table, the name map, the
    arg_map/schema one-to-one sync, and the schema validation behavior of
    _validate_arguments); V5 round-trips the HTTP-transport dispatcher
    faces in process (body parse, initialize, tools/list, one tools/call
    shape) with no socket; V5b judges the HTTP token gate offline on
    fabricated header dicts (no socket, the env token configured and
    restored in-block); V6, the socket smoke, runs only under
    ROCWASH_MCP_HTTP_SMOKE=1 against one ephemeral loopback server.
    V9, the task-registry vectors of the M-U async-task increment, runs
    offline and in process (admission law, verdict law, tail bound, lane
    enum pin) with no lane child ever spawned.  V11, the upload-face
    vectors of the M-U11..U13 HTTP intake increment, runs offline and in
    process through the same _upload_handle_body face the /upload
    endpoint serves (policy table, digest ambiguity/mismatch law, size
    cap, happy-path ingest with ledger and .gitignore faces), every
    filesystem touch under one system temp directory, the env pins
    restored in-block.
    Zero stdin read, zero repository writes, and zero sockets in the
    default face.
    The roster count is a
    frozen vector (the M2 roster: 25 standing specs, six M1 additions,
    eleven M2 ticket additions, the tree_audit registration increment,
    the axiom_sweep registration increment, the claim_watch
    registration increment, the v2-B audit-line batch of three:
    source_fetch, sweep_verdict, release_chain, plus the numeric-probe
    registration batch of two: numeric_probe, statement_probes, plus the
    capability-ratchet registration increment of one:
    capability_ratchet, plus the repo-sync registration increment of
    one: repo_sync_status, plus the skills/experience/memory builtin
    read-face registration increment of six: skills_list, skills_get,
    exp_list, exp_get, memory_list, memory_get, plus the M-U async-task
    registration increment of four: tasks_create, tasks_status,
    tasks_cancel, tasks_result), the
    same freeze discipline as EXPECTED_TOOLS in tests/t_mcp_face.py; a
    roster change re-freezes both.
    """
    failures = []

    def check(name, cond, detail=""):
        if not cond:
            failures.append("{0}: {1}".format(name, detail or "assertion red"))

    # V1 roster count: the spec table matches the frozen roster size.
    check(
        "V1 roster count",
        len(TOOL_SPECS) == SELFTEST_ROSTER_COUNT,
        "TOOL_SPECS holds {0} specs, the frozen vector expects {1}".format(
            len(TOOL_SPECS), SELFTEST_ROSTER_COUNT
        ),
    )

    # V2 name map: TOOLS_BY_NAME is the complete identity mapping of the
    # spec table, with no duplicate or empty name.
    names = [spec.get("name") for spec in TOOL_SPECS]
    check(
        "V2 spec names are non-empty strings",
        all(isinstance(name, str) and name for name in names),
        "a spec name is missing, empty, or not a string",
    )
    check(
        "V2 spec names unique",
        len(set(names)) == len(names),
        "a duplicate spec name is present",
    )
    check(
        "V2 name map complete",
        len(TOOLS_BY_NAME) == len(TOOL_SPECS)
        and set(TOOLS_BY_NAME) == set(names)
        and all(TOOLS_BY_NAME[name] is spec for name, spec in zip(names, TOOL_SPECS)),
        "TOOLS_BY_NAME is not the identity mapping of TOOL_SPECS",
    )

    # V3 schema validation shape: every spec carries a closed object
    # schema, and _validate_arguments enforces it (empty arguments are
    # accepted exactly when the required list is empty; an unknown
    # argument is refused; a value outside a declared enum is refused).
    for spec in TOOL_SPECS:
        name = spec["name"]
        schema = spec.get("schema")
        shape_ok = (
            isinstance(schema, dict)
            and schema.get("type") == "object"
            and isinstance(schema.get("properties"), dict)
            and isinstance(schema.get("required"), list)
            and set(schema["required"]) <= set(schema["properties"])
            and schema.get("additionalProperties") is False
        )
        check(
            "V3 schema shape {0}".format(name),
            shape_ok,
            "schema is not a closed object schema",
        )
        if not shape_ok:
            continue
        try:
            _validate_arguments(spec, {})
        except InvalidParams:
            empty_refused = True
        else:
            empty_refused = False
        check(
            "V3 empty arguments {0}".format(name),
            empty_refused == bool(schema["required"]),
            "empty-argument verdict does not match the required list",
        )
        try:
            _validate_arguments(spec, {"no_such_argument": "x"})
        except InvalidParams:
            check("V3 unknown argument {0}".format(name), True)
        else:
            check(
                "V3 unknown argument {0}".format(name),
                False,
                "an unknown argument was accepted",
            )
        for key, prop in schema["properties"].items():
            choices = prop.get("enum")
            if not choices:
                continue
            outside = next(
                (item for item in ("__no_such_choice__", -1)
                 if item not in choices),
                None,
            )
            try:
                _validate_arguments(spec, {key: outside})
            except InvalidParams:
                check("V3 enum refusal {0}.{1}".format(name, key), True)
            else:
                check(
                    "V3 enum refusal {0}.{1}".format(name, key),
                    False,
                    "a value outside the declared enum was accepted",
                )

    # V4 arg_map/schema sync: every spec's schema property set matches its
    # wire-parameter face one-to-one, per kind.  A cli/file spec pins its
    # arg_map key set (a schema flag with no arg_map row would be accepted
    # at the guard and then silently dropped from the child argv; an
    # arg_map row with no schema property would be unreachable from the
    # wire).  A builtin spec carries no argv mapping; its params tuple is
    # the wire face and is pinned the same way (the same sync discipline,
    # expressed per kind; no spec escapes the one-to-one law).
    # (Micro-ticket face: this vector pins the expanded vacgen_generate
    # flag table against its schema.)
    for spec in TOOL_SPECS:
        name = spec["name"]
        if spec.get("kind") in ("builtin", "task"):
            # Handler faces (the builtin read faces and the M-U task
            # faces) declare no argv mapping; their params tuple is the
            # wire face and is pinned the same way.
            params_keys = sorted(spec.get("params", ()))
            schema_keys = sorted(spec["schema"]["properties"])
            check(
                "V4 params/schema sync {0}".format(name),
                params_keys == schema_keys,
                "params {0} != schema properties {1}".format(params_keys, schema_keys),
            )
            continue
        arg_keys = sorted(key for key, _flag in spec["arg_map"])
        schema_keys = sorted(spec["schema"]["properties"])
        check(
            "V4 arg_map/schema sync {0}".format(name),
            arg_keys == schema_keys,
            "arg_map keys {0} != schema properties {1}".format(arg_keys, schema_keys),
        )

    # V5 HTTP-transport dispatcher round trips: the shared body-parse and
    # dispatcher faces the HTTP endpoint feeds, exercised in process with
    # no socket (R-1: one dispatcher, two wires).  The initialize and
    # tools/list envelopes and one tools/call shape are pinned here so a
    # transport cannot drift from the stdio contract.
    status, init_resp = _http_handle_body(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": 101,
                "method": "initialize",
                "params": {"protocolVersion": PROTOCOL_VERSION_DEFAULT},
            }
        ).encode("utf-8")
    )
    check("V5 initialize status", status == 200, "status {0}".format(status))
    check(
        "V5 initialize round trip",
        isinstance(init_resp, dict)
        and init_resp.get("jsonrpc") == "2.0"
        and init_resp.get("id") == 101
        and init_resp.get("result", {}).get("protocolVersion")
        == PROTOCOL_VERSION_DEFAULT
        and init_resp.get("result", {}).get("serverInfo", {}).get("name")
        == SERVER_NAME,
        "the initialize envelope drifted",
    )
    status, init_default = _http_handle_body(
        json.dumps({"jsonrpc": "2.0", "id": 102, "method": "initialize"}).encode(
            "utf-8"
        )
    )
    check(
        "V5 initialize default version",
        status == 200
        and (init_default or {}).get("result", {}).get("protocolVersion")
        == PROTOCOL_VERSION_DEFAULT,
        "a params-less initialize must answer the default protocol version",
    )
    # V5a repository block: the initialize serverInfo carries the version
    # face - head_sha, tag, census_count, selftest_digest, each a
    # {value, basis} pair (the value may be empty or null when
    # unmeasurable; the basis always names where the value came from or
    # why it is absent).
    repository = (init_resp or {}).get("result", {}).get("serverInfo", {}).get("repository", {})
    check(
        "V5a repository block shape",
        isinstance(repository, dict)
        and sorted(repository.keys())
        == ["census_count", "head_sha", "selftest_digest", "tag"]
        and all(
            isinstance(repository[key], dict)
            and "value" in repository[key]
            and "basis" in repository[key]
            for key in repository
        ),
        "the initialize repository block drifted: keys {0!r}".format(
            sorted(repository.keys())
        ),
    )
    # V5b require-fresh refusal decision: an unmeasurable offset refuses
    # (the flag serves only what is verifiably fresh); a nonexistent root
    # is unmeasurable without any filesystem write.
    check(
        "V5b require-fresh refusal form",
        bool(
            _require_fresh_refusal(
                os.path.join(os.sep, "nonexistent", "rocqwash-fresh-probe")
            )
        ),
        "an unmeasurable root must refuse",
    )
    status, listing_resp = _http_handle_body(
        json.dumps({"jsonrpc": "2.0", "id": 103, "method": "tools/list"}).encode(
            "utf-8"
        )
    )
    listed = (listing_resp or {}).get("result", {}).get("tools", [])
    check(
        "V5 tools list round trip",
        status == 200
        and len(listed) == len(TOOL_SPECS)
        and [tool.get("name") for tool in listed] == [spec["name"] for spec in TOOL_SPECS]
        and all(isinstance(tool.get("inputSchema"), dict) for tool in listed),
        "the tools/list face drifted",
    )
    status, unknown_resp = _http_handle_body(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": 104,
                "method": "tools/call",
                "params": {"name": "__no_such_tool__", "arguments": {}},
            }
        ).encode("utf-8")
    )
    check(
        "V5 tools call unknown tool",
        status == 200
        and (unknown_resp or {}).get("error", {}).get("code") == INVALID_PARAMS
        and "Unknown tool"
        in (unknown_resp or {}).get("error", {}).get("message", ""),
        "an unknown tool must be an INVALID_PARAMS envelope",
    )
    status, badargs_resp = _http_handle_body(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": 105,
                "method": "tools/call",
                "params": {"name": "capability_index",
                           "arguments": {"no_such_argument": 1}},
            }
        ).encode("utf-8")
    )
    check(
        "V5 tools call argument guard",
        status == 200
        and (badargs_resp or {}).get("error", {}).get("code") == INVALID_PARAMS,
        "an unknown argument must be refused by the shared guard",
    )
    # V5 tools/call shape through the home gate: ROCQWASH_HOME is cleared
    # for this one call (restored below), so the envelope is the
    # deterministic not-set face -- no child process, no file read, no
    # socket; the dispatcher's full tools/call path (validation, gate,
    # home check) is exercised and stops deterministically.
    saved_home = os.environ.get(HOME_ENV)
    try:
        os.environ.pop(HOME_ENV, None)
        status, call_resp = _http_handle_body(
            json.dumps(
                {
                    "jsonrpc": "2.0",
                    "id": 106,
                    "method": "tools/call",
                    "params": {"name": "capability_index", "arguments": {}},
                }
            ).encode("utf-8")
        )
    finally:
        if saved_home is not None:
            os.environ[HOME_ENV] = saved_home
    call_text = (((call_resp or {}).get("result") or {}).get("content") or [{}])[
        0
    ].get("text", "")
    check(
        "V5 tools call shape",
        status == 200
        and (call_resp or {}).get("result", {}).get("isError") is True
        and HOME_ENV in call_text,
        "the tools/call shape must reach the home gate without a subprocess",
    )
    status, ping_resp = _http_handle_body(
        json.dumps({"jsonrpc": "2.0", "id": 107, "method": "ping"}).encode("utf-8")
    )
    check(
        "V5 ping round trip",
        status == 200 and (ping_resp or {}).get("result") == {},
        "ping must answer an empty result on the shared dispatcher",
    )
    status, method_resp = _http_handle_body(
        json.dumps({"jsonrpc": "2.0", "id": 108, "method": "resources/list"}).encode(
            "utf-8"
        )
    )
    check(
        "V5 method not found",
        status == 200
        and (method_resp or {}).get("error", {}).get("code") == METHOD_NOT_FOUND,
        "resources/list must stay METHOD_NOT_FOUND",
    )
    status, notification = _http_handle_body(
        json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}).encode(
            "utf-8"
        )
    )
    check(
        "V5 notification no response",
        status == 202 and notification is None,
        "a notification must produce no envelope",
    )
    status, parse_resp = _http_handle_body(b"{definitely not json")
    check(
        "V5 malformed body parse error",
        status == 400
        and (parse_resp or {}).get("error", {}).get("code") == PARSE_ERROR
        and (parse_resp or {}).get("id") is None,
        "a malformed body must be a parse-error object, never a traceback",
    )
    status, utf_resp = _http_handle_body(b"\xff\xfe\xfd")
    check(
        "V5 non-utf8 body parse error",
        status == 400
        and (utf_resp or {}).get("error", {}).get("code") == PARSE_ERROR,
        "a non-UTF-8 body must be a parse-error object",
    )

    # V5b auth gate offline vectors: _http_auth_failure judged directly on
    # fabricated header dicts (no socket); the env token is configured and
    # restored around the block (the gate reads the env per call).  These
    # always-on vectors cover the constant-time comparison face between
    # smokes, where only the V7 socket vectors exercise the gate.
    saved_token = os.environ.get(AUTH_TOKEN_ENV)
    try:
        os.environ.pop(AUTH_TOKEN_ENV, None)
        check(
            "V5b auth gate unconfigured is open",
            _http_auth_failure({}) is None,
            "no ROCWASH_MCP_TOKEN in the env = the gate answers None",
        )
        os.environ[AUTH_TOKEN_ENV] = "v5b-token-42"
        check(
            "V5b auth gate missing credential",
            _http_auth_failure({}) == "missing",
            "configured gate + no credential header = missing",
        )
        check(
            "V5b auth gate bearer mismatch",
            _http_auth_failure({"Authorization": "Bearer wrong-token"})
            == "mismatch",
            "configured gate + a wrong bearer token = mismatch",
        )
        check(
            "V5b auth gate bearer match",
            _http_auth_failure(
                {"Authorization": "Bearer v5b-token-42"}) is None,
            "configured gate + the right bearer token = None",
        )
        check(
            "V5b auth gate header match",
            _http_auth_failure(
                {"X-ROCQWASH-TOKEN": "v5b-token-42"}) is None,
            "configured gate + the right X-ROCQWASH-TOKEN = None",
        )
    finally:
        if saved_token is None:
            os.environ.pop(AUTH_TOKEN_ENV, None)
        else:
            os.environ[AUTH_TOKEN_ENV] = saved_token

    # V6 socket smoke: env-gated (default off -- the default selftest
    # opens no socket, binds no port, answers no SYN).
    if os.environ.get(HTTP_SMOKE_ENV) == "1":
        _http_smoke_vectors(check)
    else:
        _log(
            "http socket smoke skipped (default off; set {0}=1 to include it)".format(
                HTTP_SMOKE_ENV
            )
        )

    # V8 builtin credential-scan vectors (offline, in process, no
    # filesystem): each frozen token shape is detected as a hit and the
    # typed refusal carries exactly that token name, never the payload;
    # a clean payload passes through unchanged (the serve-time scan face
    # of the skills/experience/memory builtin increment).
    for token in CREDENTIAL_SCAN_TOKENS:
        try:
            _credential_scan_or_refuse("clean prefix " + token + " clean suffix")
        except SensitiveContentError as exc:
            check(
                "V8 scan hit {0}".format(token),
                exc.hits == [token],
                "hit set {0!r} != [{1!r}]".format(exc.hits, token),
            )
        else:
            check(
                "V8 scan hit {0}".format(token),
                False,
                "the token shape was not detected",
            )
    try:
        _credential_scan_or_refuse("a clean payload with no credential shape")
    except SensitiveContentError:
        check(
            "V8 scan clean pass-through",
            False,
            "a clean payload was refused",
        )
    else:
        check("V8 scan clean pass-through", True)

    # V9 tasks-registry vectors (offline, in process, no spawn): the lane
    # admission law (unknown lane token, duplicate unfinished lane,
    # bounded queue cap), the verdict law (PASS only for done with rc 0;
    # a failed finish is FAIL; never-started and cancelled are NOT-RUN),
    # the stdout tail bound, and the lane-enum pin between the frozen
    # lane table and the tasks_create schema.  Dummy records prime the
    # real registry under its own lock and are removed again before the
    # block ends (the selftest never starts the worker).
    with _TASKS_COND:
        global _TASKS_COUNTER
        saved_tasks = dict(_TASKS)
        saved_queue = list(_TASKS_QUEUE)
        saved_counter = _TASKS_COUNTER
        try:
            _TASKS.clear()
            _TASKS_QUEUE.clear()
            for lane in ("ratchet_measure", "meta_selftests", "run_tests", "vacgen_batch"):
                _TASKS["tsk_v9_{0}".format(lane)] = {
                    "taskId": "tsk_v9_{0}".format(lane),
                    "lane": lane,
                    "argv": [],
                    "status": "running",
                    "created_at": time.monotonic(),
                    "started_at": time.monotonic(),
                    "ended_at": None,
                    "rc": None,
                    "reason": None,
                    "artifact_path": None,
                    "md5": None,
                    "stdout_tail": "",
                    "proc": None,
                }
            try:
                _tasks_admit_locked("generic")
            except InvalidParams as exc:
                check(
                    "V9 admission queue cap",
                    "TASK-QUEUE-FULL" in str(exc),
                    "the cap refusal did not carry the typed token: {0}".format(exc),
                )
            else:
                check("V9 admission queue cap", False, "a full queue admitted a task")
            _TASKS["tsk_v9_generic"] = dict(_TASKS["tsk_v9_ratchet_measure"],
                                            taskId="tsk_v9_generic", lane="generic")
            try:
                _tasks_admit_locked("generic")
            except InvalidParams as exc:
                check(
                    "V9 admission duplicate lane",
                    "TASK-LANE-BUSY" in str(exc),
                    "the duplicate-lane refusal did not carry the typed token: {0}".format(exc),
                )
            else:
                check("V9 admission duplicate lane", False, "a busy lane admitted a task")
        finally:
            _TASKS.clear()
            _TASKS.update(saved_tasks)
            _TASKS_QUEUE.clear()
            _TASKS_QUEUE.extend(saved_queue)
            _TASKS_COUNTER = saved_counter
    try:
        _tasks_lane_argv("no_such_lane", ".", None, [])
    except InvalidParams as exc:
        check(
            "V9 lane argv unknown lane",
            "TASK-LANE-UNKNOWN" in str(exc),
            "the argv builder did not carry the typed token: {0}".format(exc),
        )
    else:
        check("V9 lane argv unknown lane", False, "an unknown lane built an argv")
    create_spec = TOOLS_BY_NAME["tasks_create"]
    check(
        "V9 lane enum pinned",
        create_spec["schema"]["properties"]["lane"]["enum"] == list(_TASKS_LANES),
        "the tasks_create lane enum drifted from the frozen lane table",
    )
    verdict_vectors = (
        (("done", 0), "PASS"),
        (("done", 1), "FAIL"),
        (("failed", 1), "FAIL"),
        (("failed", None), "FAIL"),
        (("cancelled", None), "NOT-RUN"),
        (("not-run", None), "NOT-RUN"),
        (("running", None), "FAIL"),
    )
    for (status, rc), expected in verdict_vectors:
        check(
            "V9 verdict {0}/{1!r}".format(status, rc),
            _tasks_verdict(status, rc) == expected,
            "verdict law drift: {0}/{1!r} -> {2}".format(
                status, rc, _tasks_verdict(status, rc)),
        )
    long_text = "x" * (TASKS_STDOUT_TAIL_CHARS + 50)
    check(
        "V9 stdout tail bound",
        len(_tasks_tail(long_text)) == TASKS_STDOUT_TAIL_CHARS
        and _tasks_tail(long_text) == long_text[-TASKS_STDOUT_TAIL_CHARS:]
        and _tasks_tail("") == "",
        "the stdout tail face drifted from the 2KB bound",
    )

    # V10 elicitation vectors (M-U8..U10, offline, in process, zero
    # writes, zero sockets): the strategy-declaration law over the seven
    # gated faces, plus the release-law walk over the challenge store
    # with a fabricated spec and a fixed clock.  The store is module
    # state, so the walk runs under a cleared-and-restored regime (the
    # V5b env-block pattern) and the audit writer is never invoked (the
    # default selftest face stays zero-write).
    gated = [spec for spec in TOOL_SPECS if spec.get("elicitation")]
    check(
        "V10 gated face count",
        sorted(spec["name"] for spec in gated)
        == sorted([
            "registry_fix", "registry_regen", "ai_flavor_apply_plan",
            "pushci_status", "source_fetch", "release_chain",
            "uplink_verify",
        ]),
        "the elicitation strategy face set drifted from the frozen seven",
    )
    for spec in gated:
        strategy = spec["elicitation"]
        shape_ok = (
            isinstance(strategy, dict)
            and strategy.get("identifierParam") in spec["schema"]["properties"]
            and isinstance(strategy.get("message"), str)
            and strategy["message"]
        )
        check(
            "V10 strategy {0}".format(spec["name"]),
            shape_ok,
            "the strategy must name a schema property and carry a message",
        )
    saved_nonce = dict(_ELICITATION_BY_NONCE)
    saved_digest = dict(_ELICITATION_BY_DIGEST)
    try:
        _ELICITATION_BY_NONCE.clear()
        _ELICITATION_BY_DIGEST.clear()
        fake = {
            "name": "elicitation_selftest_face",
            "schema": _object_schema({"target": {"type": "string"}}),
            "elicitation": {
                "identifierParam": "target",
                "message": "selftest strategy",
            },
        }
        args = {"target": "fixture.md"}
        now = 1000.0
        nonce_a, digest_a = _elicitation_challenge(
            fake["name"], fake, args, now=now)
        check(
            "V10 challenge mints a nonce",
            isinstance(nonce_a, str) and len(nonce_a) == 32,
            "the challenge nonce must be a 32-hex in-process nonce",
        )
        check(
            "V10 challenge digest binds tool and args",
            digest_a == _elicitation_digest(fake["name"], args),
            "the challenge digest must be the canonical args digest",
        )
        nonce_b, _ = _elicitation_challenge(
            fake["name"], fake, args, now=now + 10)
        check(
            "V10 repeat challenge idempotent",
            nonce_b == nonce_a,
            "the same arguments inside the TTL must reuse the nonce",
        )
        rec = _ELICITATION_BY_NONCE[nonce_a]
        check(
            "V10 repeat challenge refreshes TTL",
            rec["expires"] == now + 10 + ELICITATION_TTL_S,
            "the reused challenge must carry the refreshed expiry",
        )
        check(
            "V10 release wrong identifier refused",
            _elicitation_release(
                fake["name"], fake, args, nonce_a, "other.md",
                now=now + 20) == "IDENTIFIER-MISMATCH",
            "a non-verbatim identifier must be refused",
        )
        check(
            "V10 release unknown nonce refused",
            _elicitation_release(
                fake["name"], fake, args, "de" * 16, "fixture.md",
                now=now + 20) == "UNKNOWN-CHALLENGE",
            "an unknown nonce must be refused",
        )
        check(
            "V10 release expired nonce refused",
            _elicitation_release(
                fake["name"], fake, args, nonce_a, "fixture.md",
                now=now + 10 + ELICITATION_TTL_S + 1) == "EXPIRED-CHALLENGE",
            "a nonce past the TTL must be refused",
        )
        fresh, _ = _elicitation_challenge(
            fake["name"], fake, args, now=now + 20)
        check(
            "V10 release verbatim identifier releases",
            _elicitation_release(
                fake["name"], fake, args, fresh, "fixture.md",
                now=now + 21) is None,
            "a known unexpired nonce with the verbatim identifier must "
            "release the call",
        )
        check(
            "V10 nonce single use",
            _elicitation_release(
                fake["name"], fake, args, fresh, "fixture.md",
                now=now + 22) == "UNKNOWN-CHALLENGE",
            "a released nonce must be consumed",
        )
        check(
            "V10 nonce binds the argument set",
            _elicitation_challenge(
                fake["name"], fake, {"target": "elsewhere.md"},
                now=now + 23)[0] != fresh,
            "a different argument set must mint a fresh nonce",
        )
        check(
            "V10 refusal bodies are typed",
            all(_elicitation_refusal_text(reason).startswith(
                "ELICITATION-REFUSED-{0}:".format(reason))
                for reason in _ELICITATION_REFUSAL_DETAIL),
            "every refusal body must carry its typed token",
        )
    finally:
        _ELICITATION_BY_NONCE.clear()
        _ELICITATION_BY_DIGEST.clear()
        _ELICITATION_BY_NONCE.update(saved_nonce)
        _ELICITATION_BY_DIGEST.update(saved_digest)

    # V11 upload-face vectors (M-U11..U13; offline, in process, no
    # socket): the frozen policy table, the class normalization, the
    # digest ambiguity/mismatch law, the size cap, the closed request
    # shape, one full happy-path ingest (stored bytes, content-addressed
    # name, the pure-fact ledger line, the no-content response), the
    # default-path .gitignore append, and the zero-new-tools roster face.
    # Every filesystem touch lands under one system temp directory and
    # the four env pins are restored in-block, so the default selftest
    # writes zero repository bytes.
    saved_upload_dir = os.environ.get(UPLOAD_DIR_ENV)
    saved_upload_ledger = os.environ.get(UPLOAD_LEDGER_ENV)
    saved_upload_max = os.environ.get(UPLOAD_MAX_BYTES_ENV)
    saved_home = os.environ.get(HOME_ENV)
    v11_tmp = tempfile.mkdtemp(prefix="mcp-selftest-upload-")
    try:
        v11_dir = os.path.join(v11_tmp, "intake")
        v11_ledger = os.path.join(v11_tmp, "uploads-ledger.jsonl")
        os.environ[UPLOAD_DIR_ENV] = v11_dir
        os.environ[UPLOAD_LEDGER_ENV] = v11_ledger
        os.environ.pop(UPLOAD_MAX_BYTES_ENV, None)

        def _v11_request(content, cls="json", sha=None, source=None):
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

        def _v11_files():
            if not os.path.isdir(v11_dir):
                return []
            return sorted(os.listdir(v11_dir))

        def _v11_records():
            if not os.path.isfile(v11_ledger):
                return []
            with open(v11_ledger, "r", encoding="utf-8") as handle:
                return [json.loads(line) for line in handle if line.strip()]

        check(
            "V11 whitelist frozen",
            UPLOAD_ALLOWED_EXTENSIONS
            == (".vo", ".log", ".json", ".glob", ".txt"),
            "the M-U13 whitelist drifted from the frozen five",
        )
        check(
            "V11 blacklist carries the executable family",
            all(ext in UPLOAD_EXECUTABLE_EXTENSIONS for ext in (
                ".exe", ".dll", ".bat", ".cmd", ".ps1", ".sh", ".py",
                ".pyc", ".js",
            )),
            "the M-U13 executable blacklist lost a named family",
        )
        check(
            "V11 whitelist and blacklist disjoint",
            not (set(UPLOAD_ALLOWED_EXTENSIONS) & set(UPLOAD_EXECUTABLE_EXTENSIONS)),
            "a class cannot be both allowed and executable",
        )
        check(
            "V11 size cap default is 20 MB",
            UPLOAD_MAX_BYTES_DEFAULT == 20 * 1024 * 1024,
            "the default cap drifted from 20 MB",
        )
        check(
            "V11 endpoint path",
            UPLOAD_ENDPOINT_PATH == "/upload"
            and UPLOAD_ENDPOINT_PATH != HTTP_ENDPOINT_PATH,
            "the upload endpoint must be /upload on the same listener",
        )

        check(
            "V11 class normalization",
            _upload_normalize_class("JSON") == "json"
            and _upload_normalize_class(".Json") == "json"
            and _upload_normalize_class("json") == "json"
            and _upload_normalize_class("vo") == "vo",
            "the class token normalizes to one lowercase extension token",
        )
        check(
            "V11 class rejects malformed tokens",
            _upload_normalize_class("") is None
            and _upload_normalize_class(None) is None
            and _upload_normalize_class("a/b") is None
            and _upload_normalize_class("json.txt") is None
            and _upload_normalize_class("x" * 25) is None,
            "path separators, double extensions, and oversized tokens are "
            "the bad-request face, never a policy guess",
        )

        for token in ("exe", "EXE", ".bat", "sh", "py", "js"):
            check(
                "V11 executable {0}".format(token),
                _upload_policy_reason(_upload_normalize_class(token))
                == UPLOAD_REASON_EXECUTABLE,
                "the executable blacklist must answer policy-executable "
                "(checked first, the sharper security reason)",
            )
        for token in ("zip", "csv", "md", "pdf", "yaml"):
            check(
                "V11 extension {0}".format(token),
                _upload_policy_reason(token) == UPLOAD_REASON_EXTENSION,
                "a class off the whitelist must answer policy-extension",
            )
        for token in ("vo", "log", "json", "glob", "txt"):
            check(
                "V11 allowed {0}".format(token),
                _upload_policy_reason(token) is None,
                "a whitelisted class must pass the policy gate",
            )

        content = b'{"v": 11, "probe": "upload-selftest"}'
        good_sha = hashlib.sha256(content).hexdigest()
        other_sha = hashlib.sha256(b"other bytes entirely").hexdigest()
        status, payload = _upload_handle_body(
            _v11_request(content, source=other_sha))
        check(
            "V11 ambiguity refusal",
            status == 400
            and payload["error"]["reason"] == UPLOAD_REASON_DIGEST_AMBIGUITY
            and not os.path.isdir(v11_dir),
            "sha256 and sha256_source both declared and disagreeing is the "
            "fail-loud digest-ambiguity refusal even when sha256 is the "
            "correct digest (never a silent pick of one source); nothing "
            "is written",
        )
        status, payload = _upload_handle_body(
            _v11_request(content, sha=other_sha))
        check(
            "V11 mismatch refusal",
            status == 400
            and payload["error"]["reason"] == UPLOAD_REASON_DIGEST_MISMATCH,
            "a declared sha256 that disagrees with the freshly computed "
            "digest is the typed digest-mismatch refusal",
        )
        status, payload = _upload_handle_body(
            _v11_request(content, cls="exe"))
        check(
            "V11 executable refusal",
            status == 400
            and payload["error"]["reason"] == UPLOAD_REASON_EXECUTABLE,
            "an executable class is policy-executable even though it is "
            "also off the whitelist",
        )
        status, payload = _upload_handle_body(
            _v11_request(content, cls="zip"))
        check(
            "V11 extension refusal",
            status == 400
            and payload["error"]["reason"] == UPLOAD_REASON_EXTENSION,
            "a class off the whitelist is policy-extension",
        )
        os.environ[UPLOAD_MAX_BYTES_ENV] = "16"
        status, payload = _upload_handle_body(_v11_request(content))
        check(
            "V11 size refusal",
            status == 413
            and payload["error"]["reason"] == UPLOAD_REASON_SIZE,
            "a payload past the env cap is the typed policy-size refusal",
        )
        os.environ.pop(UPLOAD_MAX_BYTES_ENV, None)
        status, payload = _upload_handle_body(b"definitely not json")
        check(
            "V11 bad body refusal",
            status == 400
            and payload["error"]["reason"] == UPLOAD_REASON_BAD_REQUEST,
            "a body that is not one JSON object is the typed bad-request",
        )
        status, payload = _upload_handle_body(
            json.dumps({
                "class": "json", "data": "not*valid*base64!!",
                "sha256": good_sha,
            }).encode("utf-8"))
        check(
            "V11 bad base64 refusal",
            status == 400
            and payload["error"]["reason"] == UPLOAD_REASON_BAD_REQUEST,
            "data that is not strict standard base64 is refused loudly",
        )

        status, payload = _upload_handle_body(_v11_request(content))
        expected_md5 = hashlib.md5(content).hexdigest()
        expected_path = os.path.join(v11_dir, good_sha + ".json")
        check(
            "V11 accepted shape",
            status == 200
            and payload.get("ok") is True
            and payload.get("path") == expected_path
            and payload.get("md5") == expected_md5
            and payload.get("bytes") == len(content)
            and payload.get("sha256") == good_sha
            and payload.get("class") == "json",
            "an accepted upload answers {ok, path, md5, bytes, sha256, "
            "class} with the content-addressed intake path",
        )
        stored = b""
        if os.path.isfile(expected_path):
            with open(expected_path, "rb") as handle:
                stored = handle.read()
        check(
            "V11 stored bytes exact",
            stored == content,
            "the intake file must carry exactly the decoded bytes",
        )
        check(
            "V11 response carries no content",
            "upload-selftest" not in json.dumps(payload),
            "the response carries the path and the digests only, never the "
            "content (large payloads bypass the chat context)",
        )
        records = _v11_records()
        check(
            "V11 ledger pure facts",
            len(records) == 1
            and sorted(records[0].keys())
            == ["bytes", "class", "md5", "path", "sha256", "ts"]
            and records[0]["md5"] == expected_md5
            and records[0]["bytes"] == len(content)
            and records[0]["path"] == expected_path,
            "the ledger line is exactly {ts, class, sha256, md5, bytes, "
            "path}, keyed by md5 and bytes",
        )
        status, payload = _upload_handle_body(_v11_request(content))
        check(
            "V11 re-upload content-addressed",
            status == 200 and payload.get("path") == expected_path
            and len(_v11_files()) == 1 and len(_v11_records()) == 2,
            "identical content re-uploads land on the same sha256 name; "
            "every accepted upload appends its own ledger line",
        )
        status, payload = _upload_handle_body(
            _v11_request(content, sha=good_sha.upper()))
        check(
            "V11 uppercase digest accepted at the gate",
            status == 200 and payload.get("path") == expected_path
            and len(_v11_files()) == 1,
            "the digest comparison is case-insensitive over the hex; the "
            "same content lands on the same content-addressed name",
        )

        # V11 default-path face: with the intake env cleared and HOME
        # pinned at a temp repository root, the ingest materializes
        # <home>/uploads and the temp .gitignore gains exactly one
        # uploads/ line, idempotent on the second ingest.
        v11_home = os.path.join(v11_tmp, "repo")
        os.makedirs(v11_home)
        os.environ[HOME_ENV] = v11_home
        os.environ.pop(UPLOAD_DIR_ENV, None)
        status, payload = _upload_handle_body(_v11_request(content))
        check(
            "V11 default dir ingest",
            status == 200
            and payload.get("path")
            == os.path.join(v11_home, "uploads", good_sha + ".json")
            and os.path.isfile(payload.get("path", "")),
            "the default intake path is <ROCWASH_HOME>/uploads",
        )
        v11_gitignore = os.path.join(v11_home, ".gitignore")
        with open(v11_gitignore, "r", encoding="utf-8") as handle:
            gi_lines = [line.strip() for line in handle if line.strip()]
        check(
            "V11 gitignore gains uploads/",
            gi_lines.count("uploads/") == 1,
            "the default-path ingest appends one uploads/ ignore line",
        )
        _upload_handle_body(_v11_request(content))
        with open(v11_gitignore, "r", encoding="utf-8") as handle:
            gi_lines = [line.strip() for line in handle if line.strip()]
        check(
            "V11 gitignore idempotent",
            gi_lines.count("uploads/") == 1,
            "a second ingest must not duplicate the ignore line",
        )
        # V11 env-pinned face: with the intake dir pinned again, the
        # (now present) repository .gitignore is not touched further.
        os.environ[UPLOAD_DIR_ENV] = v11_dir
        _upload_handle_body(_v11_request(content))
        with open(v11_gitignore, "r", encoding="utf-8") as handle:
            gi_lines = [line.strip() for line in handle if line.strip()]
        check(
            "V11 env-pinned dir leaves the gitignore alone",
            gi_lines.count("uploads/") == 1,
            "an env-pinned intake directory writes zero repository bytes",
        )
        # V11 unresolved face: neither env resolves, the server refuses
        # loudly instead of guessing a write root.
        os.environ.pop(UPLOAD_DIR_ENV, None)
        os.environ.pop(HOME_ENV, None)
        status, payload = _upload_handle_body(_v11_request(content))
        check(
            "V11 dir unresolved",
            status == 500
            and payload["error"]["reason"] == UPLOAD_REASON_DIR_UNRESOLVED,
            "no intake directory resolvable is the typed "
            "upload-dir-unresolved refusal, never a guessed path",
        )

        # V11 zero-new-tools face: the upload endpoint is HTTP-only; no
        # spec name carries it and no name or schema mentions the
        # endpoint path (the roster count is V1's frozen vector and stays
        # untouched; the word "upload" inside unrelated descriptions, for
        # example release_chain's per-asset upload stage, is not the
        # endpoint, so only the exact path token is scanned).
        v11_surfaces = "\n".join(
            [str(spec.get("name", "")) for spec in TOOL_SPECS]
            + [json.dumps(spec.get("schema", {}), sort_keys=True)
               for spec in TOOL_SPECS]
        )
        check(
            "V11 upload is not a tool",
            UPLOAD_ENDPOINT_PATH not in v11_surfaces
            and not any("upload" in str(spec.get("name", ""))
                        for spec in TOOL_SPECS),
            "the upload face must never enter the tool registry",
        )
    finally:
        if saved_upload_dir is None:
            os.environ.pop(UPLOAD_DIR_ENV, None)
        else:
            os.environ[UPLOAD_DIR_ENV] = saved_upload_dir
        if saved_upload_ledger is None:
            os.environ.pop(UPLOAD_LEDGER_ENV, None)
        else:
            os.environ[UPLOAD_LEDGER_ENV] = saved_upload_ledger
        if saved_upload_max is None:
            os.environ.pop(UPLOAD_MAX_BYTES_ENV, None)
        else:
            os.environ[UPLOAD_MAX_BYTES_ENV] = saved_upload_max
        if saved_home is None:
            os.environ.pop(HOME_ENV, None)
        else:
            os.environ[HOME_ENV] = saved_home
        shutil.rmtree(v11_tmp, ignore_errors=True)

    if failures:
        for line in failures:
            sys.stderr.write("MCP-SERVER-SELFTEST FAIL {0}\n".format(line))
        return 1
    sys.stdout.write(
        "MCP-SERVER-SELFTEST PASS (roster {0} specs, name map complete, "
        "schema validation green)\n".format(len(TOOL_SPECS))
    )
    return 0


def _serve():
    """Serve the MCP stdio loop until stdin reaches end of file."""
    _log(
        "rocqwash MCP stdio server ready: methods initialize/tools/list/tools/call; "
        "allow-net={0}".format(os.environ.get(ALLOW_NET_ENV) == "1")
    )
    for raw in sys.stdin.buffer:
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            _emit(_error(None, PARSE_ERROR, "Parse error: line is not valid UTF-8"))
            continue
        line = text.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except ValueError:
            _emit(_error(None, PARSE_ERROR, "Parse error: line is not valid JSON"))
            continue
        response = _dispatch_message(message)
        if response is not None:
            _emit(response)
    # Stdin EOF: drain the task registry before the process exits (kill
    # any running lane child tree, queue any queued task to not-run) so
    # no lane child outlives the server that admitted it.
    _tasks_shutdown()
    return 0


# ---- R-1 HTTP transport: one shared dispatcher, two wires.  The stdio
# face keeps its loop; the HTTP face answers POST /mcp with the same
# envelopes, so a dead client connection costs one HTTP session and never
# the tool registry.


class _McpSessionTable:
    """Registry of the internal session ids handed out in the
    Mcp-Session-Id response header.

    Advisory correlation state, not an authentication face: a request
    with no id, or with an id this process never issued, is served a
    fresh session without error.
    """

    def __init__(self):
        self._lock = threading.Lock()
        self._known = set()

    def create(self):
        session_id = "mcp-" + os.urandom(12).hex()
        with self._lock:
            self._known.add(session_id)
        return session_id

    def holds(self, session_id):
        with self._lock:
            return session_id in self._known


def _http_auth_failure(headers):
    """The HTTP token gate (ROCWASH_MCP_TOKEN): when the env token is
    configured, every POST must carry it (an X-ROCQWASH-TOKEN header, or
    Authorization: Bearer <token>); an unauthenticated request answers 401.
    Unconfigured = the gate is open (never fail-closed: a runner upgrading
    to this build keeps serving); the serve faces print one loud
    auth-disabled warning at startup so the open gate is never silent.
    GET is the 405 hint face only and carries no data, so it is ungated.
    Reads the env per request, so a running server can be gated or opened
    by env changes without a restart (the smoke vectors rely on this).
    The comparison is constant time (hmac.compare_digest over the utf-8
    encodings), so request handling does not leak the token through
    comparison timing."""
    expected = os.environ.get(AUTH_TOKEN_ENV, "")
    if not expected:
        return None
    supplied = headers.get("X-ROCQWASH-TOKEN") or ""
    if not supplied:
        auth = headers.get("Authorization") or ""
        if auth.startswith("Bearer "):
            supplied = auth[len("Bearer "):].strip()
    if not hmac.compare_digest(supplied.encode("utf-8"),
                               expected.encode("utf-8")):
        return "missing" if not supplied else "mismatch"
    return None


class _McpHttpHandler(http.server.BaseHTTPRequestHandler):
    """The HTTP face of the shared MCP dispatcher.

    Contract: POST /mcp with one JSON-RPC 2.0 object as the body, one
    application/json envelope back (202 Accepted with an empty body for
    a notification), and an Mcp-Session-Id response header carrying an
    internal session id.  POST /upload is the M-U11 HTTP-only upload
    intake endpoint (docs/mcp.md section 5c), answered by the same
    per-request token gate.  GET answers 405 with a plain hint on both
    endpoints; every other method and path answers 404; a malformed body
    answers a JSON-RPC parse-error object on /mcp and a typed refusal on
    /upload, never a traceback.  Dispatch runs under the same fail-loud
    guard as the stdio loop.
    """

    server_version = SERVER_NAME + "/" + SERVER_VERSION
    protocol_version = "HTTP/1.1"
    # Injected per listener by _build_http_server: each server owns its
    # session table (the smoke listener stays isolated from a real one).
    session_table = None

    # -- response plumbing ------------------------------------------

    def _split_path(self):
        return self.path.split("?", 1)[0]

    def _respond(self, status, body, content_type, session_id=None, extra_headers=()):
        self.send_response(status)
        for key, value in extra_headers:
            self.send_header(key, value)
        if session_id is not None:
            self.send_header(HTTP_SESSION_HEADER, session_id)
        if body:
            self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body and self.command != "HEAD":
            self.wfile.write(body)

    def _respond_json(self, status, payload, session_id=None):
        body = (json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8")
        self._respond(status, body, "application/json", session_id)

    def _respond_hint(self, status, text, extra_headers=()):
        body = (text + "\n").encode("utf-8")
        self._respond(
            status, body, "text/plain; charset=utf-8", None, extra_headers
        )

    def _read_declared_body(self):
        """Drain a declared request body so keep-alive framing survives a
        response that does not consume it (wrong path, wrong method)."""
        length_header = self.headers.get("Content-Length")
        if length_header is None:
            return
        try:
            length = int(length_header)
        except ValueError:
            self.close_connection = True
            return
        if length < 0 or length > HTTP_MAX_BODY_BYTES:
            self.close_connection = True
        elif length:
            self.rfile.read(length)

    def _resolve_session(self):
        """Reuse the session id the client echoes when this process issued
        it; otherwise mint one.  Always returns a non-empty id."""
        requested = self.headers.get(HTTP_SESSION_HEADER)
        if (
            isinstance(requested, str)
            and requested
            and self.session_table is not None
            and self.session_table.holds(requested)
        ):
            return requested
        return self.session_table.create()

    # -- the method faces -------------------------------------------

    def do_POST(self):
        path = self._split_path()
        if path == UPLOAD_ENDPOINT_PATH:
            self._handle_upload_post()
            return
        if path != HTTP_ENDPOINT_PATH:
            self._read_declared_body()
            self._respond_hint(
                404,
                "Not Found: the MCP endpoint is POST {0} with a JSON-RPC 2.0 "
                "object; this path serves nothing.".format(HTTP_ENDPOINT_PATH),
            )
            return
        auth_reason = _http_auth_failure(self.headers)
        if auth_reason is not None:
            self._read_declared_body()
            self._respond_hint(
                401,
                "Unauthorized ({0}): the ROCQWASH_MCP_TOKEN gate is configured; "
                "carry the X-ROCQWASH-TOKEN header (or Authorization: Bearer "
                "<token>).".format(auth_reason),
            )
            return
        length_header = self.headers.get("Content-Length")
        if length_header is None:
            body = b""  # no declared body: the parse face answers the envelope
        else:
            try:
                length = int(length_header)
            except ValueError:
                self._respond_hint(
                    400, "Bad Request: Content-Length is not an integer."
                )
                return
            if length < 0:
                self._respond_hint(400, "Bad Request: Content-Length is negative.")
                return
            if length > HTTP_MAX_BODY_BYTES:
                # Not drained on purpose; the Connection header ends it.
                self._respond_hint(
                    413,
                    "Payload Too Large: the request body cap is {0} bytes.".format(
                        HTTP_MAX_BODY_BYTES
                    ),
                    extra_headers=(("Connection", "close"),),
                )
                return
            body = self.rfile.read(length)
        session_id = self._resolve_session()
        status, response = _http_handle_body(body)
        if response is None:
            self._respond(status, b"", "", session_id)
        else:
            self._respond_json(status, response, session_id)

    def _handle_upload_post(self):
        """The M-U11 upload endpoint face: POST /upload with one JSON
        object {class, data, sha256, [sha256_source]}.  The token gate is
        the same per-request gate the /mcp face answers to, checked here
        independently - the upload channel neither bypasses the MCP gate
        nor is it bypassed through the MCP face (M-U11 gate independence).
        The body-length discipline is the transport's own (the 32 MB
        request cap stays in force ahead of the upload policy cap); the
        ingest law, the policy table, and the ledger live in
        _upload_handle_body, the one face the offline selftest vectors
        drive too."""
        auth_reason = _http_auth_failure(self.headers)
        if auth_reason is not None:
            self._read_declared_body()
            self._respond_hint(
                401,
                "Unauthorized ({0}): the ROCQWASH_MCP_TOKEN gate is "
                "configured; carry the X-ROCQWASH-TOKEN header (or "
                "Authorization: Bearer <token>).".format(auth_reason),
            )
            return
        length_header = self.headers.get("Content-Length")
        if length_header is None:
            body = b""
        else:
            try:
                length = int(length_header)
            except ValueError:
                self._respond_hint(
                    400, "Bad Request: Content-Length is not an integer."
                )
                return
            if length < 0:
                self._respond_hint(400, "Bad Request: Content-Length is negative.")
                return
            if length > HTTP_MAX_BODY_BYTES:
                self._respond_hint(
                    413,
                    "Payload Too Large: the request body cap is {0} bytes.".format(
                        HTTP_MAX_BODY_BYTES
                    ),
                    extra_headers=(("Connection", "close"),),
                )
                return
            body = self.rfile.read(length)
        status, payload = _upload_handle_body(body)
        self._respond_json(status, payload)

    def do_GET(self):
        self._read_declared_body()
        if self._split_path() == UPLOAD_ENDPOINT_PATH:
            self._respond_hint(
                405,
                "Method Not Allowed: POST the upload request (application/"
                "json) to {0}; this endpoint serves the upload intake, not "
                "protocol JSON.".format(UPLOAD_ENDPOINT_PATH),
                extra_headers=(("Allow", "POST"),),
            )
            return
        if self._split_path() == HTTP_ENDPOINT_PATH:
            self._respond_hint(
                405,
                "Method Not Allowed: POST a JSON-RPC 2.0 object to {0} "
                "(application/json); this server answers protocol JSON, "
                "not HTML.".format(HTTP_ENDPOINT_PATH),
                extra_headers=(("Allow", "POST"),),
            )
            return
        self._respond_hint(
            404,
            "Not Found: the MCP endpoint is POST {0}.".format(HTTP_ENDPOINT_PATH),
        )

    def do_HEAD(self):
        self._respond_hint(
            404, "Not Found: only POST {0} speaks MCP JSON-RPC.".format(
                HTTP_ENDPOINT_PATH
            )
        )

    def _method_not_supported(self):
        self._read_declared_body()
        headers = (
            (("Allow", "POST"),) if self._split_path() == HTTP_ENDPOINT_PATH else ()
        )
        self._respond_hint(
            404,
            "Not Found: only POST {0} speaks MCP JSON-RPC.".format(
                HTTP_ENDPOINT_PATH
            ),
            extra_headers=headers,
        )

    def __getattr__(self, name):
        # Every method without an explicit face above (PUT, DELETE, PATCH,
        # OPTIONS, TRACE, and any exotic verb) answers 404 per the R-1
        # contract: unsupported methods are 404, never the stdlib default 501.
        if name.startswith("do_"):
            return self._method_not_supported
        raise AttributeError(name)

    def log_message(self, format, *args):  # noqa: A002 - stdlib signature
        _log("http {0} - {1}".format(self.address_string(), format % args))


class _McpHttpServer(http.server.ThreadingHTTPServer):
    """Threading HTTP listener for the shared dispatcher; daemon threads
    so a co-tenant transport's exit never waits on an open connection."""

    daemon_threads = True
    allow_reuse_address = True


def _build_http_server(host, port):
    """Bind the HTTP face on host:port; None on bind failure (the caller
    turns that into exit code 1 with the reason on stderr)."""
    table = _McpSessionTable()

    class _BoundMcpHttpHandler(_McpHttpHandler):
        session_table = table

    try:
        return _McpHttpServer((host, port), _BoundMcpHttpHandler)
    except OSError as exc:
        _log("http bind failed on {0}:{1}: {2}".format(host, port, exc))
        return None


def _http_handle_body(raw):
    """One HTTP request body in, one (status, envelope-or-None) out.

    The HTTP-side parse face onto the same shared dispatcher the stdio
    loop feeds: a body that is not valid UTF-8 JSON comes back as a
    JSON-RPC parse-error object with HTTP 400, a notification as
    (202, None), everything else as (200, envelope).  Never raises.
    """
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return 400, _error(None, PARSE_ERROR, "Parse error: body is not valid UTF-8")
    try:
        message = json.loads(text)
    except ValueError:
        return 400, _error(None, PARSE_ERROR, "Parse error: body is not valid JSON")
    response = _dispatch_message(message)
    if response is None:
        return 202, None
    return 200, response


# ---- M-U11..U13 HTTP upload face: one intake endpoint, never a tool ----
# The /upload face is HTTP-only (roster untouched); the ingest law and
# the policy table live in module functions so the offline selftest
# vectors and the socket-level suite drive the exact same face the HTTP
# handler serves.  _upload_handle_body is the single shared face: one
# request body in, one (status, payload) out, never raises.


def _upload_normalize_class(value):
    """Normalize the declared class to the bare extension token ("json",
    ".JSON" -> "json"); None when the value is not one clean extension
    token (a short token over the letters, the digits, and the "_" sign;
    at most one leading dot; no path separators, no double extensions)."""
    if not isinstance(value, str) or not value:
        return None
    token = value[1:] if value.startswith(".") else value
    if not 1 <= len(token) <= 24:
        return None
    if not all(ch.isalnum() or ch == "_" for ch in token):
        return None
    return token.lower()


def _upload_max_bytes():
    """The M-U13 size cap: env ROCWASH_UPLOAD_MAX_BYTES when it carries a
    positive integer, else the 20 MB default; an unparsable value falls
    back to the default with one stderr note (the serving face never
    guesses past the operator, it says what it did)."""
    raw = os.environ.get(UPLOAD_MAX_BYTES_ENV, "")
    if not raw:
        return UPLOAD_MAX_BYTES_DEFAULT
    try:
        value = int(raw)
    except ValueError:
        _log(
            "invalid {0}={1!r}; using the default {2} byte cap".format(
                UPLOAD_MAX_BYTES_ENV, raw, UPLOAD_MAX_BYTES_DEFAULT
            )
        )
        return UPLOAD_MAX_BYTES_DEFAULT
    if value <= 0:
        _log(
            "non-positive {0}={1!r}; using the default {2} byte cap".format(
                UPLOAD_MAX_BYTES_ENV, raw, UPLOAD_MAX_BYTES_DEFAULT
            )
        )
        return UPLOAD_MAX_BYTES_DEFAULT
    return value


def _upload_policy_reason(ext_token):
    """The M-U13 extension policy verdict: policy-executable on the
    executable blacklist (checked first, the sharper security reason),
    policy-extension off the whitelist, None when allowed.  The check
    runs on the normalized lowercase token, so ".EXE" and "exe" are the
    same refusal."""
    dotted = "." + ext_token
    if dotted in UPLOAD_EXECUTABLE_EXTENSIONS:
        return UPLOAD_REASON_EXECUTABLE
    if dotted not in UPLOAD_ALLOWED_EXTENSIONS:
        return UPLOAD_REASON_EXTENSION
    return None


def _upload_dir():
    """The intake directory: env ROCWASH_UPLOAD_DIR when set (a suite or
    an operator pins it outside the repository), else the default
    <ROCWASH_HOME>/uploads.  Returns (path, is_default); (None, False)
    when neither env resolves - the caller refuses loudly instead of
    guessing a path."""
    override = os.environ.get(UPLOAD_DIR_ENV, "")
    if override:
        return override, False
    home = os.environ.get(HOME_ENV, "")
    if home:
        return os.path.join(home, "uploads"), True
    return None, False


def _upload_ensure_gitignore(repo_root):
    """On the default intake path only: give the repository .gitignore an
    uploads/ line when it lacks one (created when the file itself is
    absent).  Idempotent by line scan; never runs when the intake
    directory was pinned by env (a suite run must write zero repository
    bytes).  A write failure is one stderr note, never a serving fault."""
    gitignore = os.path.join(repo_root, ".gitignore")
    try:
        lines = []
        if os.path.isfile(gitignore):
            with open(gitignore, "r", encoding="utf-8") as handle:
                lines = handle.read().splitlines()
        if any(line.strip() == "uploads/" for line in lines):
            return
        with open(gitignore, "a", encoding="utf-8") as handle:
            if lines and lines[-1].strip():
                handle.write("\n")
            handle.write("uploads/\n")
        _log("upload intake: added the uploads/ ignore line to {0}".format(gitignore))
    except OSError as exc:
        _log("upload intake gitignore update failed: {0!r}".format(exc))


def _upload_ledger_path():
    """The upload ledger path: env override first, then
    <ROCWASH_HOME>/docs/uploads-ledger.jsonl; None when neither resolves
    (the record is dropped with one stderr note, never a guessed path)."""
    override = os.environ.get(UPLOAD_LEDGER_ENV, "")
    if override:
        return override
    home = os.environ.get(HOME_ENV, "")
    if home:
        return os.path.join(home, *UPLOAD_LEDGER_PARTS)
    return None


def _upload_ledger_append(record):
    """M-U12 accounting: one append-only JSONL line of pure facts (ts,
    class, sha256, md5, bytes, path) per accepted upload - what landed,
    never a self-verdict and never content.  A write failure is one
    stderr note (the accepted upload itself is already durable), never a
    silent pretend."""
    path = _upload_ledger_path()
    if path is None:
        _log(
            "upload ledger dropped (no ledger path): md5={0} bytes={1}".format(
                record.get("md5"), record.get("bytes")
            )
        )
        return
    try:
        parent = os.path.dirname(path)
        if parent and not os.path.isdir(parent):
            os.makedirs(parent)
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, sort_keys=True) + "\n")
    except OSError as exc:
        _log("upload ledger write failed: {0!r}".format(exc))


def _upload_refusal(status, reason, message):
    """One typed refusal body: {ok:false, error:{reason, message}}; the
    reason code is the machine-checkable token (docs/mcp.md section 5c),
    the message is the human face."""
    return status, {
        "ok": False,
        "error": {"reason": reason, "message": message},
    }


def _upload_handle_body(raw):
    """One HTTP upload request body in, one (status, payload) out.

    The M-U11..U13 ingest law, frozen check order (docs/mcp.md section
    5c): request shape (bad-request), dual-digest ambiguity
    (digest-ambiguity - both sha256 and sha256_source present and
    disagreeing is a fail-loud refusal, never a silent pick of one
    source), base64 decode (bad-request), size cap (policy-size),
    executable blacklist (policy-executable), whitelist (policy-extension),
    and finally the fresh sha256 of the decoded bytes against the
    declaration (digest-mismatch).  An accepted upload is written to the
    intake directory content-addressed as <sha256>.<class>, ledgered by
    md5 and bytes, and answered with {ok, path, md5, bytes, sha256,
    class} - the path and the digests only, never the content.  Never
    raises; every refusal is typed."""
    try:
        message = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return _upload_refusal(
            400, UPLOAD_REASON_BAD_REQUEST,
            "bad-request: the body must be one JSON object with the fields "
            "class, data, sha256 (and the optional sha256_source)",
        )
    if not isinstance(message, dict):
        return _upload_refusal(
            400, UPLOAD_REASON_BAD_REQUEST, "bad-request: the body must be one JSON object"
        )
    unknown = sorted(set(message) - {"class", "data", "sha256", "sha256_source"})
    if unknown:
        return _upload_refusal(
            400, UPLOAD_REASON_BAD_REQUEST,
            "bad-request: unknown request field(s) {0}; the closed request "
            "shape is class, data, sha256, sha256_source".format(unknown),
        )
    cls = message.get("class")
    ext_token = _upload_normalize_class(cls)
    if ext_token is None:
        return _upload_refusal(
            400, UPLOAD_REASON_BAD_REQUEST,
            "bad-request: class must be one clean extension token (for "
            "example json, vo, log, glob, txt); got {0!r}".format(cls),
        )
    declared = message.get("sha256")
    if not isinstance(declared, str) or len(declared) != 64 \
            or any(ch not in "0123456789abcdefABCDEF" for ch in declared):
        return _upload_refusal(
            400, UPLOAD_REASON_BAD_REQUEST,
            "bad-request: sha256 must be the 64-hex digest of the payload",
        )
    source = message.get("sha256_source")
    if source is not None:
        if not isinstance(source, str) or len(source) != 64 \
                or any(ch not in "0123456789abcdefABCDEF" for ch in source):
            return _upload_refusal(
                400, UPLOAD_REASON_BAD_REQUEST,
                "bad-request: sha256_source must be a 64-hex digest when "
                "present",
            )
        if not hmac.compare_digest(
                declared.lower().encode("utf-8"),
                source.lower().encode("utf-8")):
            # M-U12 dual-source ambiguity: both digests declared, they
            # disagree, and the server refuses loudly instead of silently
            # picking one - the caller must resolve which source it trusts.
            return _upload_refusal(
                400, UPLOAD_REASON_DIGEST_AMBIGUITY,
                "digest-ambiguity: sha256 and sha256_source are both "
                "declared and disagree; resolve the two sources and resend "
                "one digest (the server never picks one silently)",
            )
    try:
        data = base64.b64decode(message.get("data"), validate=True)
    except (ValueError, TypeError):
        return _upload_refusal(
            400, UPLOAD_REASON_BAD_REQUEST,
            "bad-request: data must be strict standard base64 of the file "
            "bytes (no whitespace, standard padding)",
        )
    cap = _upload_max_bytes()
    if len(data) > cap:
        return _upload_refusal(
            413, UPLOAD_REASON_SIZE,
            "policy-size: the payload is {0} bytes past the {1} byte cap "
            "(env {2})".format(len(data), cap, UPLOAD_MAX_BYTES_ENV),
        )
    reason = _upload_policy_reason(ext_token)
    if reason is not None:
        return _upload_refusal(
            400, reason,
            "{0}: the declared class {1!r} is refused by the upload policy "
            "(whitelist {2}; executable blacklist checked first)".format(
                reason, ext_token, ", ".join(UPLOAD_ALLOWED_EXTENSIONS)
            ),
        )
    computed = hashlib.sha256(data).hexdigest()
    if not hmac.compare_digest(
            computed.encode("utf-8"), declared.lower().encode("utf-8")):
        return _upload_refusal(
            400, UPLOAD_REASON_DIGEST_MISMATCH,
            "digest-mismatch: the declared sha256 does not match the "
            "freshly computed digest {0} of the decoded bytes".format(computed),
        )
    upload_dir, is_default = _upload_dir()
    if upload_dir is None:
        return _upload_refusal(
            500, UPLOAD_REASON_DIR_UNRESOLVED,
            "upload-dir-unresolved: neither {0} nor {1} is set, so no "
            "intake directory can be resolved (set one; the server never "
            "guesses a write root)".format(UPLOAD_DIR_ENV, HOME_ENV),
        )
    try:
        os.makedirs(upload_dir, exist_ok=True)
    except OSError as exc:
        return _upload_refusal(
            500, UPLOAD_REASON_DIR_UNRESOLVED,
            "upload-dir-unresolved: the intake directory {0!r} cannot be "
            "created ({1!r})".format(upload_dir, exc),
        )
    if is_default:
        home = os.environ.get(HOME_ENV, "")
        if home:
            _upload_ensure_gitignore(home)
    target = os.path.join(upload_dir, computed + "." + ext_token)
    try:
        with open(target, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        return _upload_refusal(
            500, UPLOAD_REASON_DIR_UNRESOLVED,
            "upload-dir-unresolved: the intake file {0!r} cannot be "
            "written ({1!r})".format(target, exc),
        )
    md5_hex = hashlib.md5(data).hexdigest()
    _upload_ledger_append({
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "class": ext_token,
        "sha256": computed,
        "md5": md5_hex,
        "bytes": len(data),
        "path": target,
    })
    _log(
        "upload accepted: path={0} md5={1} bytes={2}".format(
            target, md5_hex, len(data))
    )
    return 200, {
        "ok": True,
        "path": target,
        "md5": md5_hex,
        "bytes": len(data),
        "sha256": computed,
        "class": ext_token,
    }


def _serve_http(host, port):
    """Serve the HTTP face standalone: no stdin read, no stdio face."""
    server = _build_http_server(host, port)
    if server is None:
        return 1
    bound_host, bound_port = server.server_address[:2]
    if not os.environ.get(AUTH_TOKEN_ENV):
        _log("WARNING auth-disabled: {0} unset - the HTTP face answers "
             "unauthenticated POSTs (trusted-network-only binding; set the "
             "token to require X-ROCQWASH-TOKEN on every POST)".format(AUTH_TOKEN_ENV))
    _log(
        "rocqwash MCP http server ready: POST http://{0}:{1}{2} "
        "(application/json, {3} header per response); upload intake POST "
        "http://{0}:{1}{4} (M-U11); stdio face not served; "
        "allow-net={5}".format(
            bound_host,
            bound_port,
            HTTP_ENDPOINT_PATH,
            HTTP_SESSION_HEADER,
            UPLOAD_ENDPOINT_PATH,
            os.environ.get(ALLOW_NET_ENV) == "1",
        )
    )
    try:
        server.serve_forever(poll_interval=0.2)
    except KeyboardInterrupt:
        _log("http server interrupted; shutting down")
    finally:
        server.server_close()
    return 0


def _serve_stdio_and_http(host, port):
    """Serve both faces in one process: the stdio loop on the main thread,
    the HTTP listener on a daemon thread.  A dead stdio pipe ends the
    process and the listener with it; a dead HTTP session ends only that
    one connection -- neither takes the tool registry down."""
    server = _build_http_server(host, port)
    if server is None:
        return 1
    bound_host, bound_port = server.server_address[:2]
    if not os.environ.get(AUTH_TOKEN_ENV):
        _log("WARNING auth-disabled: {0} unset - the HTTP face answers "
             "unauthenticated POSTs (trusted-network-only binding; set the "
             "token to require X-ROCQWASH-TOKEN on every POST)".format(AUTH_TOKEN_ENV))
    thread = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.2}, daemon=True
    )
    thread.start()
    _log(
        "rocqwash MCP dual transport ready: stdio plus POST http://{0}:{1}{2} "
        "(upload intake POST http://{0}:{1}{3})".format(
            bound_host, bound_port, HTTP_ENDPOINT_PATH, UPLOAD_ENDPOINT_PATH
        )
    )
    try:
        code = _serve()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5.0)
    return code


def _http_smoke_vectors(check):
    """V6 socket smoke: bind one ephemeral loopback server and run real
    HTTP round trips through it (initialize, session echo, tools/list,
    malformed body, GET 405, unknown path 404, unsupported method 404,
    notification 202).  Called only under the ROCQWASH_MCP_HTTP_SMOKE=1
    gate: the default selftest opens no socket at all."""
    import http.client

    server = _build_http_server("127.0.0.1", 0)
    if server is None:
        check("V6 smoke bind", False, "the ephemeral loopback bind failed")
        return
    port = server.server_address[1]
    thread = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
    )
    thread.start()
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:

        def _json_body(response):
            try:
                return json.loads(response.read().decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                return {}

        post_headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        connection.request(
            "POST",
            HTTP_ENDPOINT_PATH,
            body=json.dumps(
                {
                    "jsonrpc": "2.0",
                    "id": 7,
                    "method": "initialize",
                    "params": {"protocolVersion": PROTOCOL_VERSION_DEFAULT},
                }
            ),
            headers=post_headers,
        )
        response = connection.getresponse()
        body = _json_body(response)
        session_id = response.getheader(HTTP_SESSION_HEADER)
        check(
            "V6 smoke initialize status",
            response.status == 200,
            "status {0}".format(response.status),
        )
        check(
            "V6 smoke initialize content type",
            (response.getheader("Content-Type") or "").startswith("application/json"),
            "Content-Type {0!r}".format(response.getheader("Content-Type")),
        )
        check(
            "V6 smoke session header issued",
            isinstance(session_id, str) and bool(session_id),
            "no {0} response header".format(HTTP_SESSION_HEADER),
        )
        check(
            "V6 smoke initialize body",
            body.get("id") == 7
            and body.get("result", {}).get("serverInfo", {}).get("name") == SERVER_NAME,
            "body {0!r}".format(body),
        )

        echo_headers = dict(post_headers)
        echo_headers[HTTP_SESSION_HEADER] = session_id or "unissued"
        connection.request(
            "POST",
            HTTP_ENDPOINT_PATH,
            body=json.dumps({"jsonrpc": "2.0", "id": 8, "method": "tools/list"}),
            headers=echo_headers,
        )
        response = connection.getresponse()
        body = _json_body(response)
        check(
            "V6 smoke session echo",
            response.getheader(HTTP_SESSION_HEADER) == session_id,
            "session header {0!r}".format(response.getheader(HTTP_SESSION_HEADER)),
        )
        check(
            "V6 smoke tools list count",
            len(body.get("result", {}).get("tools", [])) == SELFTEST_ROSTER_COUNT,
            "tools {0}".format(len(body.get("result", {}).get("tools", []))),
        )

        connection.request(
            "POST", HTTP_ENDPOINT_PATH, body="{not json", headers=post_headers
        )
        response = connection.getresponse()
        body = _json_body(response)
        check(
            "V6 smoke malformed status",
            response.status == 400,
            "status {0}".format(response.status),
        )
        check(
            "V6 smoke malformed parse error",
            body.get("error", {}).get("code") == PARSE_ERROR and body.get("id") is None,
            "body {0!r}".format(body),
        )

        connection.request("GET", HTTP_ENDPOINT_PATH, headers={"Accept": "text/plain"})
        response = connection.getresponse()
        hint = response.read()
        check(
            "V6 smoke get 405 hint",
            response.status == 405
            and b"POST" in hint
            and response.getheader("Allow") == "POST",
            "status {0} hint {1!r}".format(response.status, hint[:120]),
        )

        connection.request("GET", "/no-such-face", headers={"Accept": "text/plain"})
        response = connection.getresponse()
        response.read()
        check(
            "V6 smoke unknown path 404",
            response.status == 404,
            "status {0}".format(response.status),
        )

        connection.request(
            "PUT", HTTP_ENDPOINT_PATH, body=b"x", headers={"Content-Length": "1"}
        )
        response = connection.getresponse()
        response.read()
        check(
            "V6 smoke unsupported method 404",
            response.status == 404,
            "status {0}".format(response.status),
        )

        connection.request(
            "POST",
            HTTP_ENDPOINT_PATH,
            body=json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}),
            headers=post_headers,
        )
        response = connection.getresponse()
        payload = response.read()
        check(
            "V6 smoke notification 202",
            response.status == 202
            and payload == b""
            and bool(response.getheader(HTTP_SESSION_HEADER)),
            "status {0} body {1!r}".format(response.status, payload[:50]),
        )
    finally:
        connection.close()
        server.shutdown()
        server.server_close()
        thread.join(timeout=5.0)

    # V7 token gate (ROCWASH_MCP_TOKEN): one fresh ephemeral server with
    # the env token configured - unauthenticated POST answers 401, the
    # authenticated POST is served, and the gate reads the env per request
    # so the finally-restore reopens the face without a restart.
    token_server = _build_http_server("127.0.0.1", 0)
    if token_server is None:
        check("V7 token gate bind", False, "the ephemeral loopback bind failed")
    else:
        token_port = token_server.server_address[1]
        token_thread = threading.Thread(
            target=token_server.serve_forever, kwargs={"poll_interval": 0.05},
            daemon=True,
        )
        token_thread.start()
        token_connection = http.client.HTTPConnection(
            "127.0.0.1", token_port, timeout=10)
        init_body = json.dumps(
            {"jsonrpc": "2.0", "id": 41, "method": "initialize",
             "params": {"protocolVersion": "2025-03-26", "capabilities": {},
                        "clientInfo": {"name": "smoke", "version": "0"}}})
        os.environ[AUTH_TOKEN_ENV] = "smoke-token-42"
        try:
            token_connection.request(
                "POST",
                HTTP_ENDPOINT_PATH,
                body=init_body,
                headers={"Content-Type": "application/json",
                         "Accept": "application/json",
                         "Content-Length": str(len(init_body))},
            )
            response = token_connection.getresponse()
            payload = response.read()
            check(
                "V7 token 401 unauthenticated",
                response.status == 401 and b"Unauthorized" in payload,
                "status {0} body {1!r}".format(response.status, payload[:50]),
            )
            token_connection.request(
                "POST",
                HTTP_ENDPOINT_PATH,
                body=init_body,
                headers={"Content-Type": "application/json",
                         "Accept": "application/json",
                         "Content-Length": str(len(init_body)),
                         "X-ROCQWASH-TOKEN": "smoke-token-42"},
            )
            response = token_connection.getresponse()
            payload = response.read()
            check(
                "V7 token authenticated passes",
                response.status == 200,
                "status {0} body {1!r}".format(response.status, payload[:50]),
            )
        finally:
            os.environ.pop(AUTH_TOKEN_ENV, None)
            token_connection.close()
            token_server.shutdown()
            token_server.server_close()
            token_thread.join(timeout=5.0)


def _build_parser():
    """The argparse flag gate, shared by main and the selftest vectors."""
    parser = argparse.ArgumentParser(
        prog="mcp_server.py",
        description="rocqwash MCP server: newline-delimited JSON-RPC 2.0 over "
        "stdin and stdout by default, with an optional HTTP transport on the "
        "same shared dispatcher (docs/mcp.md).",
    )
    parser.add_argument(
        "--selftest",
        action="store_true",
        help="run the frozen interface-shape vectors and the dispatcher "
        "round-trip vectors and exit; no service loop, no stdin read, and no "
        "socket unless {0}=1 (then one ephemeral loopback server is used for "
        "the HTTP smoke)".format(HTTP_SMOKE_ENV),
    )
    parser.add_argument(
        "--http",
        metavar="PORT",
        type=int,
        help="serve MCP JSON-RPC over HTTP on this TCP port at endpoint {0} "
        "(POST, application/json responses) plus the HTTP-only upload intake "
        "at {1} (M-U11, docs/mcp.md section 5c); 0 binds an OS-assigned "
        "ephemeral port (the bound port is printed on the ready line); "
        "combined with --stdio both transports run in one process, without "
        "--stdio the process serves HTTP only and does not read stdin".format(
            HTTP_ENDPOINT_PATH, UPLOAD_ENDPOINT_PATH
        ),
    )
    parser.add_argument(
        "--http-host",
        metavar="HOST",
        default=HTTP_DEFAULT_HOST,
        help="address for the HTTP listener (default: 127.0.0.1, local only). "
        "Widening it (for example 0.0.0.0) exposes the endpoint beyond this "
        "machine; trusted-network-only: the endpoint performs no "
        "authentication, so never expose it to an untrusted network",
    )
    parser.add_argument(
        "--require-fresh",
        action="store_true",
        help="refuse to serve when the repository is behind the last fetched "
        "origin/main, or when the offset cannot be measured: exit 1 with the "
        "refresh command (opt-in staleness gate, default off)",
    )
    parser.add_argument(
        "--stdio",
        action="store_true",
        help="serve the newline-delimited JSON-RPC stdio face on stdin and "
        "stdout (the default face when no flag selects a transport); combine "
        "with --http to run both transports in one process",
    )
    return parser


def main(argv=None):
    """Parse the CLI flag gate, then route to the selected face or faces;
    with no flag the stdio service loop is the one face."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.selftest:
        return _selftest()
    if args.require_fresh:
        refusal = _require_fresh_refusal(os.environ.get(HOME_ENV, ""))
        if refusal:
            sys.stderr.write(refusal + "\n")
            return 1
    if args.http is not None:
        if not 0 <= args.http <= 65535:
            parser.error(
                "--http PORT must be an integer between 0 and 65535 "
                "(0 = an OS-assigned ephemeral port)"
            )
        if args.stdio:
            return _serve_stdio_and_http(args.http_host, args.http)
        return _serve_http(args.http_host, args.http)
    return _serve()


if __name__ == "__main__":
    sys.exit(main())
