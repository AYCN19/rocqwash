---
id: ENG-heavy-piece-split-into-leaves
titleZh: >-
  重件拆成叶子面，逐叶独立证书并行推进
titleEn: >-
  Split heavy pieces into leaf faces with per-leaf certificates
tags: [methodology, scheduling, splitting, parallelism]
type: methodology
related-skill: cw-dispatch-protocol
provenance:
  - heavypiece-leafsplit-20261122
  - leaf-face-heavy-split-directive-20261121
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：凡命中重件判据的单单元、单命令或单份任务说明，都要拆成叶子面：每叶持有独立证书并行运行，另设合流单元以真实栅栏收束。判据（任一命中即拆）：任务说明横跨多窗、多件或全带；单命令预计超过 1800 秒；同一单元在多件循环里超过 30 分钟未落定；勘形定价工作跨单元时级。

**为什么**：单体硬磨以小时计且不可控；叶子面形态把一条链的单件计算从二三十分钟压到分钟级冷编，且逐叶证书支持续跑。树内已有两个先例（一个 97 叶模块与一条 39 件链）。

**怎么用**：

- 每叶给独立证书：编译退出码，加逐条 Print Assumptions，加机器判定。
- 把慢命令律写进每叶单元的岗位设定；合流单元阻塞等待全部叶结果，栅栏留有记录。
- 在飞修改用 AmendWorkflow 作标准通道：已落定相保留字节缓存，只重跑重件相。
- 磨件单元触帽时，升格为叶子面改造任务，不要放任继续磨。

## EN mirror

### What

Any single agent, command, or ask that hits a heavy-piece criterion must be split into leaf faces: per-leaf independent certificates running in parallel, plus a merge agent that closes with a true barrier. Criteria, any one hit: the ask spans many windows, many pieces, or a whole band; a single command is expected to run over 1800 seconds (the SLOW law); the same agent stays in flight over 30 minutes without settle inside a multi-piece loop; survey or pricing work runs at cross-agent time scale.

### Why

Monolithic grinding is hours-long and uncontrollable; the leaf-face form cut one chain from 25-30 minutes per item of single-shot compute to a minutes-long cold build with resumable per-leaf certificates. Two in-tree precedents (a 97-leaf module and a 39-piece chain) carry the pattern.

### How to apply

- Give each leaf an independent certificate: compile exit code plus per-item Print Assumptions plus a machine verdict.
- Burn the SLOW law into every leaf agent persona; the merge agent blocks on all leaves and its barrier is recorded.
- Use AmendWorkflow as the standard in-flight surgery channel: settled phases keep their byte cache and only the heavy phase re-runs.
- When a grinding agent trips its cap, escalate into a leaf-face adaptation order instead of letting it grind on.
