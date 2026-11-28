---
id: ENG-exclusive-window-serial-access
titleZh: >-
  需要独占窗的执行单元必须串行或错峰获取
titleEn: >-
  Agents needing an exclusive window must serialize or stagger
tags: [scheduling, resources]
type: process-discipline
related-skill: cw-dispatch-protocol
provenance:
  - heavypiece-leafsplit-20261122
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：并行叶单元各自需要独占窗资源（编译容量、温控窗）时，获取必须串行或错峰。三个并行段各自抢窗，导致段二始终未能启动、段三只完成 24 件中的 6 件。

**为什么**：独占窗是串行资源；并行抢用会把排期变成饥饿，看起来还像单元故障。

**怎么用**：

- 需要独占窗的单元串行化，或错开各自的窗口请求。
- 成本用继承补偿：从已验证的逐字节相同件继承结果，而不是重编。

## EN mirror

### What

When parallel leaf agents each need an exclusive-window resource (compile capacity, thermal-guard windows), their acquisition must be serialized or staggered. Three parallel segments each grabbing the exclusive window starved segment two before launch and forced segment three to close at 6 of 24 pieces.

### Why

An exclusive window is a serial resource; parallel grabbing turns a scheduling plan into starvation that looks like a agent failure.

### How to apply

- Serialize agents that need exclusive windows, or stagger their window requests.
- Recover the cost by inheriting results from already-verified byte-identical pieces instead of recompiling.
