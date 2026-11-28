---
id: ENG-acceptance-readings-full-set
titleZh: >-
  验收读数取自全量集合，而不是截断视图
titleEn: >-
  Acceptance readings come from full sets, not truncated views
tags: [verification, tooling, acceptance]
type: tool-lesson
related-skill: null
provenance:
  - rocqwash-idle-driver-blobfidelity-20261127
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：一个用 top-N 视图（most_common(12)）展示措辞报告的读数方式，藏掉了 10 条基线命中，让修复后的运行看起来像「新增 3 条发现」而不是减少。

**为什么**：截断展示是视图，不是测量；来自截断视图的虚假增减会误导修复与验收的循环，甚至触发一次错误的二次修复。

**怎么用**：

- 验收用完整的（行号，词面）配对集合核对；通过的证明形态是「新增集合为空，仅存在移除」。
- 关闭事项之前，用全量核对取代任何来自截断视图的读数。

## EN mirror

### What

A reader that renders a top-N view (most_common(12)) over a wording report hid 10 baseline hits, so the post-fix run looked like 3 new findings instead of a reduction.

### Why

A truncated display is a view, not a measurement; phantom deltas from truncated views mislead the fix-verify loop and can trigger a wrong second fix.

### How to apply

- Verify with the full (line, term) pair set; the proof shape is ADDED empty plus removals-only.
- Supersede any phantom reading with a full-set comparison before closing the ticket.
