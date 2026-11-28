---
name: cw-crossline-assets
description: >-
  Cross-line asset area and three-way union discipline. The area is a document zone visible to all sessions, future sessions, and dispatchers, with its charter at the area root. Experience cards follow a search-first rule with four-way deduplication, INDEX backfill in the same round, and dated correction blocks instead of silent retirement. Skills load at step zero for packaging, auditing, dispatching, card, and area tasks; hosted bundles such as dynamic-workflows are skipped by policy. Updated and new skills and cards must be replicated into return packages with a UNION register and a recomputed MANIFEST. Five language gates (internationalization, standardization, English-facing, no jargon, no AI flavor) bind deliverable surfaces under a registration-based exemption system. Load before receiving, auditing, or dispatching packages, minting or resealing return packages, reading or writing cards or skills, and handling dispatcher unions.
descriptionZh: >-
  跨线资产区与三向并集纪律——区=attn\跨线资产\分析与工单（全会话&未来会话&派发方可见文档区·区宪章在区根）·经验卡检索/沉淀/反向修订（先检索后动手·四重去重·INDEX 回填·勘误块禁静默弃用）·技能加载政策（零步载本技能·任务包 skills∪本地 bak 先行·dynamic-workflows 等托管捆绑件跳过）·回传包复刻义务（本波更新/新建技能与经验卡复刻入回传包 exp/+skills/+UNION-登记·MANIFEST 重算·派发方并集处理）·五闸语言纪律（国际化/标准化/英文化/剔黑话/剔工程话/剔AI味→ai_flavor 36 面+norm_lint 62 条+CJK=0+五字段头+doc_lint·豁免登记制）。凡涉以下任务必先加载本技能：收包/审包/投递包、回传包铸造或重封、经验卡读写、技能增改同步、跨线资产区文件读写、派发方并集处理。
descriptionEn: >-
  Cross-line asset area and three-way union discipline. The area is a document zone visible to all sessions, future sessions, and dispatchers, with its charter at the area root. Experience cards follow a search-first rule with four-way deduplication, INDEX backfill in the same round, and dated correction blocks instead of silent retirement. Skills load at step zero for packaging, auditing, dispatching, card, and area tasks; hosted bundles such as dynamic-workflows are skipped by policy. Updated and new skills and cards must be replicated into return packages with a UNION register and a recomputed MANIFEST. Five language gates (internationalization, standardization, English-facing, no jargon, no AI flavor) bind deliverable surfaces under a registration-based exemption system. Load before receiving, auditing, or dispatching packages, minting or resealing return packages, reading or writing cards or skills, and handling dispatcher unions.
---

# 跨线资产区与三向并集纪律（v1.0 · 20261115 炼油厂一期 B2 交付后用户令立律）

## §一 区法（正本=区根 README-区宪章.md·本节为执行浓缩）

- 区路径字面：`D:\ComplexAnalysis\attn\跨线资产\分析与工单`。
- 布局：`外发工作流包-*/`（入站包·**路径冻结**——工作流脚本字面引用·禁移动禁改名）；`exp\`（跨线经验卡库正典·INDEX.md 症状表）；`docs\`（跨会话账面副本·头注 canonical 指针）；宪章在区根。
- 凡产出「对其他会话/未来会话/派发方可见」的数据&文档→落本区；会话级工作区（OUT 等）件会随清理·持久面在本区。

## §二 三向并集

1. **包→本地**（收包）：任务包 `skills/`∪本地 `~/.zcode/skills/`——**先 `.bak-<日期>-<事由>` 再 cp**·md5 三面对表；纯超集判定用 `diff --strip-trailing-cr`（行尾差会放大假差异·仅本地行数=0 才是纯超集）·有本地独有实文→并集增补禁覆丢；`dynamic-workflows` 等宿主托管捆绑件跳过不覆（登记即可）。
2. **本地→回传包**（交包）：本波更新/新建的技能与经验卡**复刻入回传包**——exp/（收包方 9 卡∪本线新卡）＋skills/（∪新技能）＋UNION-登记.md（delta 清单·md5·并集指引）＋MANIFEST 全量重算——派发方按登记并集处理。
3. **派发方→本区**：回执面勘误反向修订入本区·卡内带日期勘误块·禁静默弃用。

## §三 经验卡纪律（继承 experience-card-discipline·本区执行形）

- **先检索后动手**：遇错先 grep `exp\INDEX.md` 症状表（三组关键词：错误消息原文首 40 字符＋失败战术名＋涉及面名）＋本线 auto-memory＋包内 exp＋判例卷——四重去重后才立新卡。
- **落卡同轮回填 INDEX**（症状串｜关键词｜卡｜一句话）·卡面带 frontmatter（name/description）＋正形＋判例＋Why＋How to apply。
- **卡非真理**：消费前现库实勘；裁决序＝用户法＞工单＞卡面；勘误=卡内带日期勘误块保留原文并列。
- **检索台账**：回执每阻塞点一行「症状串｜关键词｜命中卡｜是否采用」。

## §四 五闸语言纪律（六项口令→五闸映射·详卡 five-gate-language-discipline-20261115）

剔AI味→ai_flavor 36 面+em-dash｜剔黑话/剔工程话→norm_lint 62 条｜国际化→CJK=0｜标准化→五字段英文头≤30 行＋doc_lint 零新增｜英文化→运行时串英文+断言同步。豁免必登记（件:行·类·依据）。对外交付面 CLEAN·内部工程文书守尺可用内部语。

## §五 同步工序铁律

覆盖式同步全式＝bak→cp→三面 md5→区宪章/登记件随改随刷；存史副本禁并集禁触碰；废弃卡/技能目录清空+留指引 README 非物理删除。

## 修订日志

- v1.0 20261115 立律（用户令：多波执行经验制度化·区=attn\跨线资产\分析与工单·回传包复刻义务）

## EN summary

One shared document area carries assets across sessions, future sessions, and dispatchers, with its charter at the area root. Cards are searched before work, deduplicated four ways, backfilled into the index in the same round, and corrected through dated blocks rather than silent retirement. Union discipline runs in three directions: incoming packages merge over the local tree with backups and md5 checks, updated skills and cards are replicated into return packages, and corrections flow back as dated revisions. Five language gates with registration-based exemptions bind deliverable surfaces.
