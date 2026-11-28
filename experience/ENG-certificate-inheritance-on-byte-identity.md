---
id: ENG-certificate-inheritance-on-byte-identity
titleZh: >-
  逐字节相同先继承证书，再考虑复验
titleEn: >-
  Inherit certificates on byte identity before re-verifying
tags: [verification, inheritance, md5]
type: process-discipline
related-skill: cw-ci-sop
provenance:
  - cert-inheritance-completion-20261122
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：补齐部分完成的验证批时，先试继承再做复验：把每个剩余件的 md5 与已验证集快照在三处来源（工作树、验证卷、卷内同步树）逐件核对，git blob 对象 md5 作第三证。逐字节相同的件直接继承证书，来源登记为「继承」；只有核对失败的件才走新鲜复验。

**为什么**：一个实际批次的 48 个剩余件全部继承收齐、零件复验，省下数小时的编译级成本。

**怎么用**：

- 前提：已验证集快照已存档、工作树与已验证树一致（HEAD 含全部件、状态干净）、逐件 md5 可取。
- 伴随核对：确认每条通过运行记录都已存档；读取二进制进度字节时用 grep -a。
- 完成记录里写明判定范围：批次补齐不等于端到端结论。

## EN mirror

### What

To complete a partially verified batch, try inheritance before re-verification: compare each leftover item's md5 against the verified-set snapshot across three sources (the live worktree, the verification volume, and the volume's sync-tree), with the git blob object md5 as a third witness. Byte-identical items inherit their certificates, and provenance records the inheritance; only mismatched items get fresh verification.

### Why

One live batch collected all 48 leftover items with zero fresh re-verifications, saving hours of build-level compile cost.

### How to apply

- Preconditions: a verified-set snapshot on file, the worktree identical to the verified tree (HEAD contains the pieces, porcelain clean), and per-item md5 available.
- Companion audit: confirm every green-run record is on file; read binary-progress bytes with grep -a.
- State the judgment scope in the receipt: batch completion is not an end-to-end verdict.
