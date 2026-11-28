# experience/promote-inbox: promotion queue

## Purpose

This directory is the promotion queue for future experience cards. Cards
under `experience/` are canon: distilled, machine-gated, and listed in
`experience/_index.json`. A candidate card enters the canon set only
through this queue and only after a human review.

## PR target area

Promotions travel as pull requests that target this rocqwash repository.
The PR is the transport, not the verdict: the reviewer's approval is the
verdict.

## Human review gate

- No card reaches `experience/` with `status: canon` without a human
  approving the PR that carries it.
- No automatic merge path exists for this queue; self-adjudicated
  promotion is out of contract.
- The reviewer checks: fit for T1 (a general tool lesson, process
  discipline, or methodology; project-specific anchor tables stay out),
  dedup against existing cards and the memory library, provenance
  truthfulness (frontmatter provenance points at real source card ids),
  and the gate receipts below.

## Candidate contract (bilingual canon, 20261128 user order)

A queued candidate file carries:

- frontmatter: id (ENG-<slug>), titleZh and titleEn, tags, type
  (tool-lesson, process-discipline, or methodology), related-skill,
  provenance, updated, status (candidate while queued; canon after
  approval)
- a `## 中文正本` section first, distilled in Chinese: this is the
  machine-check carrier surface. The wording detector (ai_flavor), the
  jargon list (norm_lint), and the AI-flavor battery bite exactly this
  section, and it must stay Chinese; it is never replaced by English.
- a `## EN mirror` section after it, with What / Why / How to apply in
  plain engineering English. The mirror serves downstream and
  international readers; it is a mirror, not a substitute for the
  Chinese surface.
- distillation, not translation: machine-local paths, credentials, and
  session bookkeeping stay out of both sections.
- gate receipts: the mechanical redaction gate clean on the ten specified
  patterns; ai_flavor zero hits and zero em-dash on both sections;
  norm_lint jargon findings zero on both sections; em-dash density 0 in
  the EN mirror.

## On approval

The approved change moves the file into `experience/`, flips `status` to
canon, adds the entry to `experience/_index.json` in the same change, and
appends the per-file md5 to the batch ledger.
