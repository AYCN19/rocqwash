---
id: ENG-alternation-guard-rows-md-only
titleZh: >-
  交替形术语行只存在于表格面，不进机器词表
titleEn: >-
  Alternation-guard terminology rows live on the markdown face only
tags: [tooling, terminology, seeds]
type: tool-lesson
related-skill: null
provenance:
  - rocqwash-idle-driver-blobfidelity-20261127
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：写成交替形（例如「effort / work stream」）的术语行会被同步工具以交替形防护为由机械拒绝进种子词表（JSON）。它们的豁免只登记在表格的第四列；JSON 字段留空就是正确形态。

**为什么**：JSON 词表容纳不了交替形行；如果修复轮期望在 JSON 里找到它们，就会永远报「未覆盖」，把这个读数当缺陷会引发错误修复。

**怎么用**：

- 修复轮列出被拒的交替形行时，只把豁免加在表格面。
- 不要强行把交替形行塞进 JSON 词表。

## EN mirror

### What

Terminology rows written as alternations ("effort / work stream") are mechanically rejected from the seed JSON by the sync tool under its alternation-guard. Their exemption lives only in the markdown's fourth column; the JSON field stays empty, and that is the correct shape.

### Why

The JSON map can never cover alternation-form rows, so a cure pass that expects to find them there will always report them as uncovered; reading that as a defect starts a wrong fix.

### How to apply

- When a cure pass lists rejected alternation-guard rows, add their exemptions on the markdown face only.
- Do not force alternation rows into the seed JSON.
