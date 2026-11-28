---
id: ENG-verify-blob-eol-before-rewrite
titleZh: >-
  工具改写仓库文件前，先按字节核对已提交内容的行尾
titleEn: >-
  Verify a blob's line endings before any tool rewrites it
tags: [git, line-endings, blobs, plumbing]
type: tool-lesson
related-skill: null
provenance:
  - rocqwash-idle-driver-blobfidelity-20261127
updated: 2026-11-28
status: canon
---

## 中文正本

**是什么**：任何工具重写已被跟踪的文件之前，先对已提交版本做字节级行尾核对。曾有一个 CRLF 行尾的 JSON 文件经 LF 序列化工具重写后整体翻线：79,970 字节变成 77,912 字节，出现 2,058 行噪音差异，而起因只是一次合法的单值重签。

**为什么**：.gitattributes 的声明可能对个别文件失实；整文件行尾翻转会把真实改动淹没在几千行噪音差异里，破坏评审，也掩盖真正的问题。

**怎么用**：

- 用 git show HEAD:<path> 取出已提交内容，用 Python 统计 b'\r\n' 出现次数；MSYS 环境下的 grep 对回车符不可靠。
- 要保真 CRLF 行尾，走完整的底层命令链：git hash-object -w --no-filters、update-index --cacheinfo、write-tree、commit-tree。
- 对仅替换一个定位值的修改，在原始字节上做字符串替换，并断言结果逐字节一致。

## EN mirror

### What

Before any tool rewrites a tracked file, verify the committed blob's line endings at byte level. A CRLF blob pushed through an LF-serializing tool rewrites every line: a 79,970-byte CRLF JSON file came back as 77,912 LF bytes with a 2,058-line noise diff, triggered by a legitimate single-value re-sign.

### Why

.gitattributes claims can be wrong for individual files (the claim that every blob is already LF was false for this file); a whole-file line-ending flip drowns the real change, poisons review, and inflates diff noise by thousands of lines.

### How to apply

- Run git show HEAD:<path> and count b'\r\n' occurrences in Python; grep for carriage returns under MSYS is unreliable.
- To preserve a CRLF blob, use the full plumbing chain: git hash-object -w --no-filters, update-index --cacheinfo, write-tree, commit-tree.
- For pin-style single-value edits, do a string replacement on the original bytes and assert the result byte-for-byte.
