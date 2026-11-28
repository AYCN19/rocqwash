---
id: ENG-stale-vo-digest-cascade
titleZh: >-
  旧 .vo 的陈旧是摘要级联，由装载器报错驱动修复
titleEn: >-
  Stale .vo staleness is a digest cascade driven by the loader error
tags: [coq, build, caching]
type: tool-lesson
related-skill: coq-toy-replacement
provenance:
  - coqc-multi-q-ambiguity-mirror-20261119
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：重编一个模块会让所有嵌入了它摘要的下游 .vo 失效。装载器报 「Compiled library X makes inconsistent assumptions over library Y」，其中 X（装载方，第一组）才是陈旧件，Y 不是；反复重编 Y 永不收敛（实测 24 轮）。

**为什么**：mtime 测不出摘要陈旧：git reset --hard 不重写未变文件，所以看起来新鲜的 .vo 可能嵌着旧依赖的摘要。

**怎么用**：

- 由装载器报错驱动修复：重编装载方 X，再从当前源按依赖序递归重编全部消费方。
- 重编前先删陈旧的 .vo；留着旧 .vo 会靠 mtime 新鲜检查把真红变成伪通过。
- 本地缓存停止维护的 API 直投时期，先用 mtime 扫闭包找陈旧面并重建，再做批量验证；权威闭包仍由新鲜的 CI 构建承接，PR 描述披露重建域。
- .vo 被跟踪时，git stash -u 会把它们一并收走；只 stash 已跟踪的修改。

## EN mirror

### What

Recompiling one module invalidates every downstream .vo that embedded its digest. The loader reports "Compiled library X makes inconsistent assumptions over library Y" where X, the loading library (first group), is the stale one and Y is not; rebuilding Y in a loop never converges (24 rounds observed).

### Why

mtime cannot detect digest staleness: git reset --hard preserves untouched files, so a fresh-looking .vo can still embed an old dependency's digest.

### How to apply

- Drive the repair from the loader error: rebuild the loading library X, then recurse over the consumer closure in dependency order from current sources.
- Delete a stale .vo before recompiling its source; an old .vo left in place turns a true red into a fake green through the mtime freshness check.
- In API-direct eras where local caches stop being maintained, mtime-scan the closure for stale faces and rebuild it before batch verification; the authoritative closure stays with a fresh CI build, and the PR body declares the rebuilt domain.
- When .vo files are tracked, git stash -u collects them too; stash tracked modifications only.
