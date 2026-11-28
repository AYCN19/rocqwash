---
id: ENG-donor-pin-not-consume
titleZh: >-
  外部携公理供体只钉接口，绝不进证明消费
titleEn: >-
  Pin external axiom-carrying donors; never consume them in proofs
tags: [coq, axioms, interface]
type: methodology
related-skill: coq-toy-replacement
provenance:
  - donor-pin-not-consume-20261122
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：外部解析供体携带经典公理。接线方式是只钉不耗：在桥接件头部对供体导出面逐条 Check，证明接口存在与型别正确；桥内证明全部走精确有理数面（QArith、ZArith、Qpower）；供体义务集中为消费定理上单一的具名假设参数。

**为什么**：在证明内引用并消费供体引理会破坏零公理验收：Print Assumptions 不再是 Closed。条件形是诚实披露，不是需要掩盖的缺陷；把假设消解成 Closed 定理是另一张任务单。

**怎么用**：

- 验收锚是机器证据：每个定理在全局上下文下打印 Closed，日志中检索 Axioms 块为零。
- 语句面常量只用精确有理数；机器推导的十进制展开只进注释。
- 说「零消费」之前先完成测量，不做口头声明。

## EN mirror

### What

External analytic donors carry classical axioms. Wire them by pinning only: Check each donor export at the bridge head to certify the interface exists with the right type; run every in-bridge proof on exact rational faces (QArith, ZArith, Qpower); concentrate the donor obligation into a single named hypothesis parameter on the consuming theorems.

### Why

Requiring donor lemmas and consuming them inside proofs breaks the zero-axiom acceptance: Print Assumptions stops being Closed. The conditional form is honest disclosure, not a defect to hide; resolving the hypothesis into a Closed theorem is a separate work order.

### How to apply

- Acceptance anchor is machine evidence: every theorem prints Closed under the global context, and a grep for Axioms blocks in the log returns zero.
- Keep statement-face constants to exact rationals; machine-derived decimal expansions go into comments only.
- Say zero consumption only after the measurement, never as a declaration.
