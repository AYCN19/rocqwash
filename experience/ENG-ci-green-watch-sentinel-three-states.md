---
id: ENG-ci-green-watch-sentinel-three-states
titleZh: >-
  CI 绿监视脚本三种退出状态，各有各的下一步
titleEn: >-
  CI green sentinel: three exit states, each with its own move
tags: [ci, sentinel, scripting]
type: tool-lesson
related-skill: cw-ci-sop
provenance:
  - ci-green-watch-sentinel-usage-20261117
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：CI 绿监视脚本读取 NETRC 与 REPO 环境变量，以三种状态退出：0 加 GREEN（立即对齐：取回、快进、锚点核验）；2 加 RED（自动修复在处理，不要动，稍后再轮询）；3 加 CAP（窗口未决，升级或重新布防）。脚本轮询主干最新运行，剔除自修复运行，20 轮、每轮间隔 120 秒。

**为什么**：绿窗口是对齐成本最低的时刻；对错误状态行动，要么打断正在进行的自动修复，要么让已就绪的对齐干等。

**怎么用**：

- 登记而不绕过一处已知缺口：脚本内部用裸 python 解析，在 python 指向商店占位程序的主机上静默失败（退出码 49）；修复要把调用改到真实解释器路径，并等待授权的修改窗口。

## EN mirror

### What

The CI green sentinel script takes NETRC and REPO environment variables and exits in three states: 0 with GREEN (align immediately: fetch, ff-only, anchor verify), 2 with RED (self-heal is handling it; do not touch; re-poll later), 3 with CAP (window undecided; escalate or re-arm). It polls the latest run on main excluding self-heal runs, 20 rounds at 120-second sleep.

### Why

The green window is the cheapest moment to align; acting on the wrong state either preempts an active self-heal or stalls a ready alignment.

### How to apply

- Register one known gap instead of improvising around it: the script's internal bare python call fails silently on hosts where python resolves to a Store stub (exit 49); the fix moves the call to the real interpreter and waits for an authorized change window.
