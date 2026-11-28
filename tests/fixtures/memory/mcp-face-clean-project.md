---
name: mcp-face-clean-project
description: Synthetic fixture card for the memory MCP faces: a clean project note used by tests/t_mcp_face.py as the memory_get positive vector.
metadata:
  node_type: memory
  type: project
  originSessionId: fixture-session-not-a-real-session
---

Fixture body (project): the memory_list face returns only this card's
frontmatter summary (id, name, type, description); memory_get returns this
body in full after the serve-time credential scan. This card carries no
credential shape, so the get face must pass it through unchanged.
