---
id: ENG-mtime-back-to-back-write-flake
titleZh: >-
  背靠背两次写盘让 mtime 严格比较成为概率性抖动
titleEn: >-
  Back-to-back fixture writes make mtime strictness a flake
tags: [testing, filesystem, flakiness]
type: tool-lesson
related-skill: null
provenance:
  - mtime-backtoback-write-flake-20261116
  - mtime-backtoback-write-flake-20261117
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：夹具先写一个文件再写另一个，然后断言后者的修改时间严格更大，这是概率性抖动：写入间隔小于时间戳粒度时（NTFS 约 1 毫秒），两个文件落在同一刻。40 轮背靠背检测实测 65% 同刻。

**为什么**：同一机制在任何上下文以同概率翻转；「套件红、单跑绿」只是伯努利采样，容易被误诊为内容回归或环境故障。

**怎么用**：

- 修夹具，不动判据：判定前显式钉差，例如 os.utime(v, (vo_m - 10.0, vo_m - 10.0))。真实编译产物在时间上相距很远，工具的严格大于判据对真实输入仍然正确。
- 单发检测在九成红的面上也可能采到绿；任何隔离处置前要至少 8 轮单跑证据。
- 唯一可信的判别是 40 轮背靠背同刻率检测。
- 冻结件内的残差走升级登记并钉修复行；不要手写咨询名册。

## EN mirror

### What

A fixture that writes two files back to back and then asserts the second's mtime is strictly greater is a probabilistic flake. With sub-millisecond write gaps, NTFS timestamps (about 1 ms granularity) land both files on the same tick; a 40-round probe measured 65 percent same-tick.

### Why

The same mechanism flips with the same probability in any context, so a suite-level red with single-run greens is Bernoulli sampling, not order dependence; it is easy to misdiagnose as a content regression or an environment fault.

### How to apply

- Fix the fixture, not the criterion: pin the difference explicitly before judging, for example os.utime(v, (vo_m - 10.0, vo_m - 10.0)). Real compile artifacts are far apart in time, so the tool's strict-greater criterion stays correct for real inputs.
- A single-shot guard probe can sample green on a 90-percent-red face; require at least 8 single-run rounds of evidence before any move-apply quarantine.
- The only trusted discriminator is the 40-round back-to-back same-tick-rate probe.
- Residuals inside frozen tools go to the escalated ledger with a pinned repair row; do not hand-edit advisory rosters.
