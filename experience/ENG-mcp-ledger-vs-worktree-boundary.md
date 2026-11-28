---
id: ENG-mcp-ledger-vs-worktree-boundary
titleZh: >-
  MCP 记账工具写入的是服务自己的记录树，不是贡献工作树
titleEn: >-
  The MCP exp_append ledger is not the contribution worktree
tags: [mcp, tools, repo-hygiene]
type: tool-lesson
related-skill: null
provenance:
  - rocqwash-idle-driver-blobfidelity-20261127
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：MCP 的 exp_append 工具把记录写进 MCP 服务自己环境里的记录树，并不写进当前工作所用的贡献工作树。

**为什么**：环境变量键不会传入执行单元的 shell；误以为 MCP 面会写仓库，会丢失记录或写错位置。

**怎么用**：

- 仓库内的写面一律用贡献克隆自带的工具（例如 exp_port.py）。
- MCP 面只作交叉核对通道，两棵树的版本差距要如实记录。

## EN mirror

### What

The MCP exp_append tool writes to the MCP server's own ROCQWASH_HOME ledger tree, not to the contribution worktree of the repository under work.

### Why

Environment keys do not propagate into agent shells; assuming the MCP face writes the repo loses records or lands them in the wrong tree.

### How to apply

- Write in-repo surfaces with the contribution clone's own tooling (for example exp_port.py).
- Use the MCP face as a cross-check channel only, and record any version gap between the two trees.
