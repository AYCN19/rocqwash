---
id: ENG-verify-fingerprint-before-citing-canonical
titleZh: >-
  引用单源正本前先实测指纹
titleEn: >-
  Re-measure the fingerprint before citing a single-source canonical
tags: [process, single-source, integrity]
type: process-discipline
related-skill: cw-crossline-assets
provenance:
  - single-source-md5-pointer-drift-20261117
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：引用单源正本文件前，重新实测它的 md5 与大小。一次核查里，卡面记录的 md5 与区根指针件双双过期：指针件还指向一份过期的会话副本，而正本在登记之后又被修订过，登记的指纹没有跟着更新。

**为什么**：单源信任建立在可验指纹上；指针过期会让读者引错措辞源，对法律与披露文本而言等于信任链断裂。

**怎么用**：

- 引用时实测指纹；把卡面记录的哈希与指针文件当作待核对的声明，不是事实。
- 指针文件的修正走区治理流程，附日期勘误块；禁止静默改写。

## EN mirror

### What

Before citing a single-source canonical document, re-measure its md5 and size. In one audit, both the md5 recorded in cards and a root-level pointer file were stale: the pointer still targeted an expired session copy, and the canonical had been revised after registration without updating recorded fingerprints.

### Why

Single-source trust rests on verifiable fingerprints; a stale pointer makes the reader quote the wrong wording source, which for legal and disclosure text breaks the trust chain.

### How to apply

- Measure the fingerprint at citation time; treat card-recorded hashes and pointer files as claims to verify, not facts.
- Fix pointer files through the area's governance process with a dated correction block; never silently rewrite them.
