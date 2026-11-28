---
id: ENG-coqc-loadpath-ambiguity-mirror
titleZh: >-
  用硬链接镜像诊断 coqc 装载路径二义
titleEn: >-
  Diagnose coqc loadpath ambiguity with a hard-link mirror
tags: [coq, loadpath, diagnostics]
type: tool-lesson
related-skill: coq-toy-replacement
provenance:
  - coqc-multi-q-ambiguity-mirror-20261119
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：coqc 带多个共享空前缀的 -Q 旗标，且两处挂载里有同名 stem 的 .vo 时，报「Required library X matches several files in path」。两个实际根因：多个已挂载世界存有同名件；以及 shell 的持久工作目录在曾进入某个世界树之后，被 Coq 以额外空前缀自动挂载。

**为什么**：报错只点名冲突的库，不点名冲突的挂载；心里没有这两个根因，修复就会去追其实干净的环境变量与配置。

**怎么用**：

- 跨世界核对用镜像法：同卷硬链接把执行世界复制成镜像目录（近零成本），删掉镜像里与成品同 stem 的 .vo、.vos、.glob，再用两个 -Q 旗标分别挂成品目录与镜像。
- 绝不向镜像写内容：硬链接直穿 inode；镜像内若存在编译目标同名件必须先删（只删 .glob 不够）。
- 编译一律在项目根执行，不在世界或树目录里跑；诊断用 Print LoadPath 对比进出目录前后。

## EN mirror

### What

coqc with several -Q flags sharing an empty prefix fails with "Required library X matches several files in path" when two same-stem .vo files are visible. Two live root causes: multiple mounted worlds holding same-stem files, and the shell's persistent working directory auto-mounting as an extra empty prefix after an earlier cd into a world tree.

### Why

The error names the colliding library but not the colliding mounts; without the two root causes in mind, the fix chases env vars and configs that are actually clean.

### How to apply

- Mirror method for cross-world verification: hard-link the agent world into a mirror directory on the same volume (near-zero cost), delete from the mirror the .vo, .vos, and .glob files that collide with the artifact stems, then mount the artifact directory and the mirror with two -Q flags.
- Never write content into the mirror: hard links write through inodes, and a compile target name in the mirror must be removed first (deleting only .glob is not enough).
- Always run compiles from the project root; never run them from inside a world or tree directory. Diagnose with Print LoadPath compared before and after a cd.
