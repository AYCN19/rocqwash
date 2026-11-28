---
id: ENG-five-gate-language-discipline
titleZh: >-
  五项语言检查与以登记为准的豁免制
titleEn: >-
  Five language gates with a registration-based exemption system
tags: [language-gates, deliverables]
type: process-discipline
related-skill: cw-crossline-assets
provenance:
  - five-gate-language-ops-20261117
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：五项检查约束交付面：措辞检测器（36 个词面加 em-dash 电池，密度上限每千字符 1 个，目标 0）；术语表 62 条，命中须为 0；新代码面 CJK 为 0；30 行内五字段英文头（Purpose、Interface、Dependencies、Evidence、Exit-codes）；doc_lint 加术语表自检。豁免只经由登记存在（文件、行、类、理由）；未登记的命中即违规。

**为什么**：不自证的单元会不知不觉交出带缺陷的面；常见三漏是 em-dash 密度、豁免登记与自证义务本身。

**怎么用**：

- 每个单元对自己改过的文件自证。
- 语域判据用一句话检验：mathlib 评审会不会接受这句表述？
- 改了运行时字符串，就要在同一轮更新对应测试断言。

## EN mirror

### What

Five gates bind deliverable surfaces: the ai_flavor detector (36 wording faces plus the em-dash battery, density cap 1 per 1000 characters, target 0), the norm_lint jargon list (62 entries, findings 0), CJK equals 0 on new code faces, the five-field English header within 30 lines (Purpose, Interface, Dependencies, Evidence, Exit-codes), and doc_lint with norm_lint selftest. Exemptions exist only through registration with file, line, class, and reason; an unregistered hit is a violation.

### Why

Agents that skip self-attestation report partial without noticing; the three common misses are em-dash density, exemption registration, and the self-attestation duty itself.

### How to apply

- Every agent self-attests the files it changed.
- Use a register test for wording: would a mathlib reviewer accept this sentence?
- A runtime string change must update its test assertion in the same round.
