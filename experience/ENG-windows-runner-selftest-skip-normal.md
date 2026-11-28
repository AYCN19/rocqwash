---
id: ENG-windows-runner-selftest-skip-normal
titleZh: >-
  Windows 自托管运行器跳过自检任务是常态，不是故障
titleEn: >-
  A skipped self-test job on a Windows self-hosted runner is normal
tags: [ci, windows, runners]
type: tool-lesson
related-skill: cw-ci-sop
provenance:
  - rocqwash-idle-driver-blobfidelity-20261127
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：Windows 自托管运行器上，自检（self-test）任务被跳过是稳定形态；三个 PR 都呈现同样形态，而同机的清单监视 Windows 任务正常执行。

**为什么**：把跳过当故障会触发重跑与上报，浪费时间还掩盖真信号。

**怎么用**：

- 用确实在运行的任务判断 Windows 运行器的健康；不要仅凭自检被跳过就上报或重跑。

## EN mirror

### What

On Windows self-hosted runners, a skipped self-test job is the steady state, not a fault; three pull requests showed the same shape while the roster-watch Windows job ran normally.

### Why

Treating the skip as a fault triggers reruns and escalations that cost time and hide real signals.

### How to apply

- Judge Windows runner health by the jobs that do run; do not escalate or rerun over a skipped self-test alone.
