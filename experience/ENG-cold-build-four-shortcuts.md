---
id: ENG-cold-build-four-shortcuts
titleZh: >-
  一次冷编之后，重跑可走四条加速通路
titleEn: >-
  After one cold build, four acceleration paths apply on re-runs
tags: [methodology, build, verification]
type: methodology
related-skill: coq-toy-replacement
provenance:
  - leaf-face-heavy-split-directive-20261121
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：叶子面重件一次冷编之后，重跑有四条加速通路：旗标通路（启用字节码编译器的有界认证）、跳过通路（在覆盖断言保护下跳过新鲜的 .vo 成品）、指纹通路（逐件 md5 登记在判定处直读）与叶子面形态本身。

**为什么**：组合效果把小时级的单发计算硬磨变成分钟级可复验运行；在一条 39 件链与一个 97 叶模块上实测约 25 到 30 倍缩短。

**怎么用**：

- 新的重件任务从开工就用叶子面形态：step、build、host 三层，或叶证书加宿主引用；不让全链单发计算复活。
- 磨件单元触帽时升格为叶子面改造任务。
- 用勘验任务说明文本核实叶子面指令确实带上了；没带的单元会退回单体硬磨。

## EN mirror

### What

After one cold build of a leaf-faced heavy piece, four acceleration paths apply on re-runs: the flag path (bounded certification with the bytecode compiler enabled), the skip path (fresh .vo artifacts are skipped under a coverage assertion), the fingerprint path (a per-item md5 ledger read directly at the gate), and the leaf-face form itself.

### Why

The combination turned hour-long single-shot compute grinding into minute-level re-verifiable runs; observed as a 25-30x reduction across a 39-piece chain and a 97-leaf module.

### How to apply

- Mint new heavy-piece work orders in leaf-face form from the start: step, build, and host layers, or leaf certificates with host references; do not revive whole-chain single-shot compute.
- When a grinding agent trips its cap, escalate into a leaf-face adaptation order.
- Verify the ask actually carries the leaf-face instruction by surveying the ask text; an agent without it grinds monolithically.
