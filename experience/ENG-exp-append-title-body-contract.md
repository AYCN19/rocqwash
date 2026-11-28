---
id: ENG-exp-append-title-body-contract
titleZh: >-
  exp_append 只吃标题加正文，整文件卡要先重铸
titleEn: >-
  exp_append ingests title and body; reforge whole-file cards first
tags: [mcp, knowledge-base]
type: tool-lesson
related-skill: null
provenance:
  - repo-exp-candidates.md section C (feeding note)
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：MCP 的 exp_append 工具按标题与正文两个字段收纳。外来的经验卡自带 YAML frontmatter 和首行来源注记；把整个文件灌进工具是错误形态。

**为什么**：整文件灌入会把 YAML 与注记噪音写进记录库，破坏卡片格式，殃及以后的每个读者。

**怎么用**：

- 喂入前剥掉来源注记行，把每张卡重铸成标题加正文的形态。
- 喂入前先做查重：先检索经验索引的症状表与记忆卡库。

## EN mirror

### What

The MCP exp_append tool ingests title and body fields. External exp cards arrive with YAML frontmatter and a source-annotation first line; feeding the whole file into the tool is the wrong shape.

### Why

Whole-file dumps put YAML and annotation noise into the ledger and break the card format for every later reader.

### How to apply

- Strip source-annotation lines and reforge each card into title and body form before ingest.
- Before feeding, run the dedup pass: search the exp INDEX symptom table and the memory card library first.
