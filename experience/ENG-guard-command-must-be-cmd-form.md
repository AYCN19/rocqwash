---
id: ENG-guard-command-must-be-cmd-form
titleZh: >-
  温控包裹的 -Command 串必须是 cmd 形，不是 PowerShell 形
titleEn: >-
  The thermal-guard -Command string must be cmd form, not PowerShell
tags: [windows, cmd, thermal-guard]
type: tool-lesson
related-skill: cw-dispatch-protocol
provenance:
  - cpu-guard-command-cmd-form-20261119
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：温控包裹的 -Command 参数经 cmd.exe /c 执行，命令串必须是 cmd 形。PowerShell 语法会坏：& 变成命令分隔符，单引号空串以字面标识符到达子进程，环境引用不展开。

**为什么**：两个实际失败呈现同一形态：coqc 收到两个本意是空参数的字面单引号字符；一个带 & 前缀的路径被解析成命令分隔符加非法路径。

**怎么用**：

- 包裹形：powershell -NoProfile -ExecutionPolicy Bypass -File <包裹脚本> -Command "<cmd 形命令>"。
- 空参数用双引号；cmd 会原样传递空的双引号参数。
- 此类主机上的裸 python 可能是商店垫片，静默退出码 49；按路径调用真实解释器。

## EN mirror

### What

The thermal-guard wrapper's -Command parameter is executed through cmd.exe /c, so the command string must be in cmd form. PowerShell syntax breaks: ampersands become command separators, single-quoted empty strings reach the child as literal identifiers, and env references do not expand.

### Why

Two live failures showed the shape: coqc received two literal single-quote characters where an empty argument was intended, and an ampersand-prefixed path was parsed as a command separator plus an illegal path.

### How to apply

- Wrap as: powershell -NoProfile -ExecutionPolicy Bypass -File <guard> -Command "<cmd-form command>".
- Quote empty arguments as double quotes; cmd passes an empty double-quoted argument intact.
- A bare python on such hosts can be a Store shim that exits 49 silently; call the real interpreter by path.
