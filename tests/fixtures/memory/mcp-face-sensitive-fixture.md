---
name: mcp-face-sensitive-fixture
description: Synthetic negative-vector fixture card: the body carries deliberately fake credential-shaped strings for the memory_get serve-time scan refusal test; no value below is real.
metadata:
  node_type: memory
  type: project
  originSessionId: fixture-session-not-a-real-session
---

FIXTURE NOTE: this card is a synthetic negative vector for
tests/t_mcp_face.py (the memory_get typed-refusal probe). Every
credential-shaped string below is fake placeholder text minted for that
scan test; no value here is a real credential and none ever contacted any
service.

Example fake GitHub token heads (classic and fine-grained):

- ghp_FIXTURE0000000000000000000000000000
- github_pat_FIXTURE00000000000000000000

Example fake PEM private-key block head:

- -----BEGIN PRIVATE KEY-----
- FIXTUREBLOCKNOTAKEY
- -----END PRIVATE KEY-----

Example fake assignment forms:

- password=fixture-not-a-real-password
- api_key=fixture-not-a-real-key
