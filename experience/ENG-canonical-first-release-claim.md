---
id: ENG-canonical-first-release-claim
titleZh: >-
  认领题目先核对主干已落内容，再动工
titleEn: >-
  Check what already landed before claiming a topic
tags: [process, claiming, github-api]
type: process-discipline
related-skill: null
provenance:
  - rocqwash-idle-driver-blobfidelity-20261127
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：认领题目之后，先通过内容接口比对该分支与主干在涉及文件上的内容标识（blob sha），确认目标内容是否已由他人落进主干。

**为什么**：内容可能在认领期间已进入主干；悬空的认领会招出一个零差异的 PR，对评审者是纯噪音。

**怎么用**：

- 逐文件比较内容标识；若全部逐字节相同，就带着标识对照表发布释放说明，并引用承载这些字节的主干提交。
- 不开零差异的 PR。

## EN mirror

### What

After claiming a topic, compare branch versus main blob SHAs through the contents API across the affected files before doing any work.

### Why

Content can land on main while a claim is in flight; a hanging claim invites a zero-diff PR, which is pure noise for reviewers.

### How to apply

- Compare the affected blob SHAs; if all are byte-identical, post the release claim with the SHA table as evidence and cite the main-line commit that carried the bytes.
- Never open a zero-diff PR.
