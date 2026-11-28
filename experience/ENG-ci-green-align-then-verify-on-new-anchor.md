---
id: ENG-ci-green-align-then-verify-on-new-anchor
titleZh: >-
  云端检查全绿后立即对齐并基于新锚点复验
titleEn: >-
  On CI green, align and verify against the new anchor immediately
tags: [ci, alignment, git]
type: process-discipline
related-skill: cw-ci-sop
provenance:
  - ci-green-align-anchor-verify-20261116
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：云端 CI 转绿后，立即把本地对齐到远端，并基于新锚点复跑工作流校验；校验不等到 PR 合并阶段。对齐有三个不可省略的时点：生成前、PR 组装前、PR 提交前；第四道在 CI 全绿后再对齐一次。

**为什么**：合并后才发现漂移意味着返工加二次付费。squash 合并使「内容在主干但提交号不是祖先」成为常态，锚点核对必须做祖先关系判读以避免噪音差异。

**怎么用**：

- 监视循环轮询分支上的 CI（绿退出、红退出、限时等待）。红时不抢跑：正在进行的自动修复是信号，不是邀请。
- 绿时：取回（施工占用树时只取回不合）、用 merge-base --is-ancestor 判读分支与主干关系、变基或在 PR 描述里声明合并次序，并在新锚点复跑轻量检查。

## EN mirror

### What

When cloud CI turns green, align local to remote immediately and run workflow verification against the new anchor. Verification does not wait for the PR-merge phase. Alignment has three points that may not be skipped: before generation, before PR assembly, and before PR submission; a fourth gate repeats the alignment after CI green.

### Why

Drift discovered after merge means rework and a second payment. Squash merges make content-on-main-but-sha-not-an-ancestor the steady state, so anchor checks need merge-base ancestry judgment to avoid diff noise.

### How to apply

- Sentinel: poll CI on the branch (green exits, red exits, capped wait). On red, do not preempt; an active self-heal is a signal, not an invitation.
- On green: fetch (fetch-only when a build occupies the tree), judge branch-versus-main ancestry with merge-base --is-ancestor, rebase or declare the merge order in the PR body, and re-run light gates on the new anchor.
