---
id: ENG-windows-eacces-embedded-manifest
titleZh: >-
  一切 spawn 都报 EACCES 时，查内嵌 requireAdministrator 清单
titleEn: >-
  EACCES on every spawn points at an embedded requireAdministrator manifest
tags: [windows, permissions, tooling]
type: tool-lesson
related-skill: null
provenance:
  - sandbox-eacces-avlock
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：可执行文件内嵌 requireAdministrator 清单时，从非提权 shell 发起的每次 spawn 都以 EACCES 失败。文件 ACL 无济于事（文件权限不是提权策略），外置 .manifest 也不覆盖内嵌清单。

**为什么**：第一轮诊断怪罪杀毒软件的瞬时锁；其实真正的线索是从提权 bash 直接运行成功，而不是杀毒自愈。根修之后用 Resume 恢复失败运行会再撞同一堵墙，因为 EACCES 发生在 spawn 层。

**怎么用**：

- 应用三层 RunAsInvoker 兼容修复；三层缺一即复发：用户环境变量设 __COMPAT_LAYER=RunAsInvoker；注册表 HKCU Environment 设同名值；为该可执行路径添加 AppCompatFlags Layers 项。
- 修复后新建工作流实例，不要恢复失败运行。

## EN mirror

### What

A toolchain executable with an embedded requireAdministrator manifest makes every spawn from a non-elevated shell fail with EACCES. File ACLs do not help (file permission is not elevation policy), and an external .manifest file does not override the embedded one.

### Why

The first diagnosis blamed transient antivirus locks; a direct run from an elevated bash process succeeding was the actual clue, not antivirus self-healing. Resuming the failed run after the fix hits the same wall, because EACCES is a spawn-layer failure.

### How to apply

- Apply the three-layer RunAsInvoker compatibility fix; all three layers are required or the failure returns: set __COMPAT_LAYER=RunAsInvoker in the user environment, set the same value under HKCU Environment in the registry, and add an AppCompatFlags Layers entry for the executable path.
- After the fix, start a new workflow instance instead of resuming the failed run.
