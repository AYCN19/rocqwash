---
id: ENG-report-slice-truncation-kills-pending-items
titleZh: >-
  报告切幅只服务展示，待决字段全文先写盘
titleEn: >-
  Slice reports for display only; decision fields go to disk in full
tags: [reporting, scripting]
type: tool-lesson
related-skill: cw-wf-dispatch
provenance:
  - report-slice-truncation-20261122
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：报告切幅只用于展示面。承载决策的字段（缺件详情、上报项、待决事项）必须先全文写到磁盘，报告只发摘要加文件坐标。一次对 supply 字段的 slice(0, 250) 切幅，删掉了后续单元建任务清单所需的缺件详情。

**为什么**：待决项是别人任务清单的输入；截断它并不会缩短工作，只是删掉输入、迫使重新调查。

**怎么用**：

- 写脚本时先自查：检索 .slice(0, 调用；凡作用于上报、缺口或待决字段的，改成双通道：全文写入输出目录，报告发摘要加路径。
- 后续单元遇到决策字段上的截断标记时，必须把该项显式登记为待补勘事项。

## EN mirror

### What

Report slicing is for display only. Decision-bearing fields (missing-piece details, escalations, pending adjudications) must be written to disk in full before the report sends a summary plus file coordinates. A slice(0, 250) on a supply field deleted the detail a receipt agent needed to build its task list.

### Why

A pending adjudication item is an input to somebody's task list; truncating it does not shorten the work, it deletes the input and forces a re-survey.

### How to apply

- Audit minted scripts for slice calls acting on escalate, gap, or pending-item fields; convert them to a dual channel: full text written to the output directory, summary plus path in the report.
- A receipt agent that meets a truncation marker on a decision-bearing field must register the item explicitly as a pending re-survey entry.
