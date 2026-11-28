---
id: ENG-interpolate-pinned-paths-into-asks
titleZh: >-
  脚本内定死的常量对执行单元不可见，要内插进任务说明
titleEn: >-
  Script-pinned constants are invisible to agents; interpolate them into asks
tags: [assignment, toolchain, cache]
type: process-discipline
related-skill: cw-dispatch-protocol
provenance:
  - toolchain-preamble-broadcast-20261124
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：工作流脚本里写死的工具链常量，执行单元看不到：单元的上下文只有任务说明文本。注册在 MCP 服务配置里的环境变量键同样传不到单元的 shell。

**为什么**：找不到所需坐标的执行单元会误判「本机没有工具链」，以诚实的跳过（返回码 111）交付，而实际本可全量执行；曾有一个运行整个因此损失。

**怎么用**：

- 从第一版起，把工具链可执行文件的绝对路径写进共享纪律串或任务说明，让缓存免费携带。
- 已经起飞的运行禁止改共享串：改了就作废所有含它的缓存。缺的坐标用升级答复或授权的文件指针补投。
- 把环境变量当不可靠通道；显式旗标与内插坐标才是可靠通路。

## EN mirror

### What

Script-pinned constants are invisible to agents: an agent's context contains only its ask text. Environment keys registered in an MCP server config do not reach agent shells either.

### Why

An agent that cannot find the pinned toolchain misdiagnoses the host as tool-less and delivers an honest skip (rc=111) although full execution was possible; one live case lost a whole run this way.

### How to apply

- Put the absolute paths of the pinned toolchain binaries inside the shared discipline string or the ask text, from run version 1, so the cache carries them for free.
- For a run already in flight, never edit the shared string: that invalidates every cached ask containing it. Deliver the missing coordinates by escalation reply or an authorized file pointer instead.
- Treat env keys as unreliable transport; explicit flags and interpolated coordinates are the dependable channel.
