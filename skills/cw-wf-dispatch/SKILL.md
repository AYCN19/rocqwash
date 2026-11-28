---
name: cw-wf-dispatch
description: >-
  Work-order package minting SOP: it turns any work order or effort into an outgoing package that CreateWorkflow can run directly, made of a .dwf.ts script, a work-order markdown, a README, and a data face. Encodes the seven-step mint sequence with survey-first discipline (no minting without a survey), the four-family constraint base (comment normalization, internationalization, English-facing, step-zero three passes, Prop-leak prevention, cache hit-rate modes) as the forced floor, adjudication-derived constraints from six precedent packages, the form-adaptation matrix (mechanical gates, comment law, four passes), the four mint self-checks, a memory-sync duty, the rocqwash MCP audit-chain priority law, and the cloud alignment and recursive-evolution topology clauses. Use whenever the user asks to mint workflow work orders, route work to other sessions, hand off work, workflowize, or raise cache hit-rate mode, and when adapting an existing package for another agent, even for a single order.
descriptionZh: >-
  ConstructiveWorld 工作流工单派发包铸造 SOP（cw-wf-dispatch）——把任一工单/战役工作流化为可直接 CreateWorkflow{path} 的外发包（.dwf.ts 脚本＋工单 md＋README＋数据面）。Use whenever the user says 生成工作流工单 / 派发 / 外派给其他会话 / 工作流化 / 提升缓存命中率模式 / 四族约束（注释规范化·国际化·英文化·第零步三道·Prop 泄露防波堤·缓存命中率），or asks to adapt an existing package for another seat (王小雪适配/曾栢源侧/我方新会话执行) — even for single work orders. Encodes six-package precedent (F123V/F4·曾栢源三单·路线2 本机版与王小雪版·C1 回填论文A·B2 K=ℚ桥).
descriptionEn: >-
  Work-order package minting SOP: it turns any work order or effort into an outgoing package that CreateWorkflow can run directly, made of a .dwf.ts script, a work-order markdown, a README, and a data face. Encodes the seven-step mint sequence with survey-first discipline (no minting without a survey), the four-family constraint base (comment normalization, internationalization, English-facing, step-zero three passes, Prop-leak prevention, cache hit-rate modes) as the forced floor, adjudication-derived constraints from six precedent packages, the form-adaptation matrix (mechanical gates, comment law, four passes), the four mint self-checks, a memory-sync duty, the rocqwash MCP audit-chain priority law, and the cloud alignment and recursive-evolution topology clauses. Use whenever the user asks to mint workflow work orders, route work to other sessions, hand off work, workflowize, or raise cache hit-rate mode, and when adapting an existing package for another agent, even for a single order.
---

# 工作流工单派发包铸造 SOP（cw-wf-dispatch）

把工单/战役铸成自足外发工作流包。本 SOP 沉淀六包判例（20261111-12），四族约束令为强制底座；其余约束按 §三裁决补充。

## 零、适用判定与包形

触发词：生成工作流工单／派发／外派给其他会话／工作流化／缓存命中率模式／四族约束／王小雪适配／曾栢源侧／我方新开会话执行。

**包形四件套**（无数据面时三件）：

```
外发工作流包-<标识>-<日期>/
├── README-外派须知[.md|-<席名>.md]     # 操作法/勿扰线/铸席声明与未跑面（如实）
├── 工单-<单号>-工作流版-<日期>.md      # 拓扑/闸/四族约束/缓存模式/验收/定装
├── wf-<标识>-<日期>.dwf.ts            # 脚本正本（实名席+phase+world.run 门+typed 结果）
└── 数据/                              # 收单席必备料（md5 manifest 六/七件·快照登记件）
```

**先读 `references/constraint-blocks.md`**——四族约束的逐字可复制块（按形态四分：Rocq 形／Lean 形／零编译形／papers 形），铸包时直接拷入脚本作共享纪律串。

## 〇·五、rocqwash MCP 审计链优先铁律（用户令 20261122·任何工作流强制·触发词：审计/铸造/盯防/记账/勘形）

凡审计/铸造/盯防/记账/勘形类工作流（无论目标仓）——**席内实弹必须优先加载并调用 rocqwash MCP 工具链/审计链**（`mcp__rocqwash__*` 注册表面·席内 `LocalToolSearch select:mcp__rocqwash__<tool>` → `DeferredToolCall`）。法定映射：**net_probe=波前闸**（开局必发）·**vacgen_generate=探针铸造正典通道**·**axiom_sweep/tree_audit/statement_probes/numeric_probe=公理/树/语句/数值面实弹**·**exp_append=记账正典**（actor+batch 必带）·**gap_cluster=遥测聚合**·**claim_watch/source_fetch/sweep_verdict/release_chain=盯防/取件/判定/发布链**。

三条执行律：①**席内实弹必走 MCP 面**——`world.run` 直跑 tools/*.py 审计工具=违律；②**不适用须如实登记**——MCP 服务 down／30 秒响应帽对重型件不适用／目标面无对应工具·三种形均须在脚本注释+回执**【不适用登记】节**写明理由与替代形·禁默不作声；③**开发自检面豁免**——`--selftest`/meta 元验证属仓内测试契约·照常 CLI 跑不违律。

铸卷落点：脚本内审计腿一律 MCP 形·验收相标题带「（MCP 面）」·回执 verified/notCovered 如实分标 MCP/CLI 形。判例背书：416 波 368 发全 MCP 零基建故障·wave-3 CLI 惯性判设计疏漏·axiom_sweep 实弹首响全绿（20261122）。

## 〇·六、云端对齐与递归演进拓扑（用户令 20261125·凡派发工作流工单必内嵌）

四条拓扑约束，写进每个派发包的约束卷与工作流脚本：

1. **与云端对齐后递归演进**：每张票三个时点各对齐一次——开工前、组装 PR 前、提交时。对齐 = fetch 云端活 tip → 本地 ref 钉同点 → 物化云端有而本地缺的文件 → tip 已前进则 rebase 到新 tip 并**同件集复验**。组装前对齐决定 base；提交时 tip 又动就重建基座再提交（409/422、non-fast-forward 都走这条路径，禁盲重试）。
2. **盯守期不空盯**：PR 提交后的 CI 等待由后台零模型进程承担（curl + 判定器，`future` 并发，不 await）；席位算力同时投入下一条演进线（下一票施工、外部复算、下一轮勘形）。
3. **背压**：同时在飞的 PR 设上限；几张票都要在同一条共享账尾部追加时，串行落岸，入账放在 rebase 之后（消除同位追加冲突）。
4. **判定器要对准触发面**：PR 头通常只触发部分 workflow（rocqwash 实测只有 `rocqwash CI` 带 pull_request 触发）——用主分支的多工作流判定器盯 PR 头会永远判 pending。随包带只看 PR 触发面的判定器。

随包确定性件（零转义风险，优于在 .dwf.ts 里内联 bash）：对齐脚本（fetch → 允许集脏检 → `rebase --autostash` → 冲突即 abort 报 conflict）、每票闸脚本（只打印标记行，脚本按退出码与标记判定）、PR 判定器、后台盯守脚本。范例包：`attn/跨线资产/分析与工单/外发工作流包-RSI能力棘轮与点火收尾-20261125/`。

## 〇·七、真正的 RSI 判据与演进方向律（用户令 20261125·派发递归演进类工单时内嵌）

递归自改进要五环同时成立，缺一环即退化为普通自动化：**度量环**（能力可测、不可自增、只向前滚）、**反馈环**（自身历史表现改变自身后续决策）、**行动环**（真实失败/漏判经机器可验准入写入能力承载件）、**消费环**（新件下一轮被工具真实消费，并有「移除即复红」证明）、**准入环**（类累积到阈值后升级，人类只守判断类）。

- 卫生动作（措辞清洗、计数同步、注释规范）不属于能力演进，不得冒充。
- 演进方向律：让强的功能更强（强项族 strength），让填补空白的功能更强更优（补白族 gap-fill）；候选评分 = 族别 × 证据强度 × 消费者数。
- 行动环的准入闸必须全机械：正控、负控（对既有样本零误伤）、幂等、移除即复红。
- 审计说「不具备 RSI」时，先读代码定位是哪一环断的（实锚 file:line），不要凭 README 自述或上轮结论作答——20261125 实勘即纠正了两处上轮转述（修复率 0.0854 实为 0.2941；「缺自治」实为「准入机制完整而喂料窄」）。

## 〇·八、首动作铁律——反席位过度规划零编译（用户令 20261128·凡含「编译/验证/修复循环」的席必嵌）

第 4 类损耗形态：席位长考零编译零写入（实测 1h08m 未执行第一步）。铸包四件硬保护：

1. **首动作＝确定性命令**：ask 首行给精确命令（逐字），席位第一个动作只能跑它——覆盖规划冲动。
2. **有界读**：只准 ±30 行报错上下文，禁长读长规划。
3. **静默违规线**：规划型沉默超 10 分钟＝违规，值守可杀席重派。
4. **根治＝首编译做进 world.run 席前机械步**：脚本形状允许时，把首编译/首验证排为席位 ask 之前的 world.run 步——席位只接编译输出进入「修一处→再编→逐轮记录」循环；机械面不经长考，LLM 只做「一次修一处」。

改老任务书四件同上。卡：exp/seat-first-action-zero-compile-20261128（ledger EXP-20261128-0002）。

## 〇·九、效果阶梯律——提取≠可用≠好用≠达预期（用户令 20261128·凡交付型席必嵌验收阶梯）

能提取代码≠代码可用，可用≠好用，可用≠达预期。四级阶梯逐级验收，交付声明写明停在几级：

1. **L1 提取级**：编译/解析过=rc0——只证"存在"不证"能用"。
2. **L2 可用级**：selftest 向量全绿＋fixture 正控——证"自己样本上对"。
3. **L3 好用级**：负控（既有全量语料零误伤）＋幂等＋性能帽＋非回归（flaky_guard/count_guard/R24 收敛入此级）——证"别人样本上不炸"。
4. **L4 预期级**：判断层的机械代理链——Acceptance 前置（七字段模板 MINE 时定）＋消费实证（真实下游＋移除即复红）＋能力棘轮不降＋漂移盯防；与 §〇·七 准入环四闸同流。

铁纪律：**交付声明禁只报 L1**；每级判据铸造时写进 ask（首命令=L1·正控向量=L2·负控语料=L3·Acceptance 复现=L4）。卡：exp/effect-ladder-four-rungs-20261128（ledger EXP-20261128-0003）。

## 一、铸包七步序（先实勘后铸包·禁零实勘铸包）

1. **实勘定谳链**：读工单正本（十件铁律/v2 修复面/回执）＋实勘环境现势（工具链/数据量/回执位/认领位/在飞线）——**数据量实勘决策随包策略**（判例：main93 全树 426MB 传不动→mach 闭包 17 件 8.7MB 随包；Set 树 HEAD 已推进→快照登记制）。
2. **形态判定**（§四矩阵）：Rocq 形／Lean 形／零编译形／papers 形——机械闸与注释律按形态映射，不适用面**在回执登记限定语**（禁默不作声）。
3. **脚本铸造**（`.dwf.ts`）：定装行→共享纪律串→撞单闸→phase 序→实名席 ask→typed 分支→终检 world.run→回执＋artifact。遵守 dynamic-workflows facade（phase 覆盖/席名唯一/world.run 命令名字面量/严格模式守卫/.find match 守卫）。
4. **工单 md**：拓扑表＋闸与前置＋四族约束＋缓存模式（§二.4）＋定装行＋验收＋风险回退。
5. **README**：包清单＋一句话＋接收会话操作法（cwd/Skill/CreateWorkflow/Resume/Amend）＋勿扰线＋**铸席声明与未跑面（如实·禁瞒）**。
6. **数据面**（如有）：cp 保结构→md5 manifest 逐目录→快照登记件（HEAD/体量/基线陈旧处置）→**机械闸工具随包**（§三.9 判例）。
7. **自检四查**（§五）→ memory 卡与索引同步。

铸造纪律：Edit-only CJK 律·文件工具铸禁 heredoc；铸前 `ls` 原路径无件（禁覆写）；零树写零 push（唯一写入=包内件）。

## 二、四族约束令＋席位级构造性红线（强制底座·逐字块见 references/constraint-blocks.md）

> **导读**：2.1-2.4 四族约束令；2.5-2.6 席位级构造性红线与术语语域纪律（20261112 增订·承白皮书 v2.5 六律＋`D:/ComplexAnalysis/规范术语/` 三正本）——**全部为强制底座·逐字块按形态从 references 拷入脚本共享纪律串**。

### 2.1 第零步三道（每席开工强制·typed 结果必带 `standards` 字段可审计）

①**载技能**（按单指定·本侧在册则载·**缺席按随包纪律不停工**）②**检索卡库**（按单点名·memory 卡库路径显式给出）③**读技术文档**（随包 techdocs/ 或正本路径）。

**任务书首段强制**（用户令 20261125 重申）：每个席位的 ask 以第零步块开头——加载技能 → 检索经验卡 → 读技术文档，逐项给出随包路径；脚本对 `standards` 为空的结果打回。

### 2.2 注释规范化＋国际化＋英文化（用户令 20261025·编译模块强制）

新铸/改形件：五字段英文头（单号/语句面清单/源路由声明/编译命令行/关联登记·**同型正本形优先**——随包放一个认证过的同型件让席照抄形）＋英文横幅 Section n 形＋步进注释全英文＋注释面禁 CJK 词面＋禁注释内 `L*)` 误闭 comment（∗ U+2217 判例）＋provenance 账外置随回执。markdown 产出件：标题行双语＋表头英文化。**gate4 英文件盲区→人工十点单随回执双轨**（机检只认中文标签）。

### 2.3 Prop 泄露防波堤（红线 v2.4·gate7 red-on-growth=新增即红·登记册冻结零新行）

逐语句消费位分类 census（data-carrying→informative 载体 bool/Id/sigT·Prop 面提取擦 `__`=violation；proof-bridge→入账带消费位证据·第一手取证·**禁只报 Prop 词面数**）·禁新增裸 Prop 数据消费语句。**机械闸按形态映射**（§四）——「派 census/注释类纪律必须随包带其机械闸工具」（gate6_statement_census.py＋gate7_extract_run.py 修复版＋gate4_comment_guard.py·用户指缺判例 20261112）。

### 2.4 缓存命中率模式七律

①实名席＝缓存键（**改名=缓存全废**）②ask 文零易变值（无时间戳/run id/席名变量/计数值内嵌——时点席自取）③可调常量只在控制流与定装行④world.run 全记录（amend/重放零费）⑤ask 传路径不传内容⑥上游 typed 结果注入安全（逐字节重放）⑦**amend 只改控制流/阈值·不改 ask 文本**。

**三条补充律**（判例沉淀）：**定装行一次定装禁改**（改=全基座重算·工单标注）；**共享纪律串=缓存脆弱点禁轻动**（动一串=全部含它的 ask 缓存废·工单必须显式标注）；**道互不依赖**（并发道单道翻车 amend 只废该道；长重放相（cache 首拉/大炮/40min coqchk）中断**优先 Resume 非 amend**）。

### 2.5 席位级构造性红线（白皮书 v2.5 六律浓缩·每一编译席 ask 必嵌·逐字块见 references §十二）

纯构造性（律一·语义四禁：零全局假设/零证明放弃/零检查弱化/零经典与选择——内核裁决 `Print Assumptions` Closed 唯一标准）·**Set 类（律二·路径 A 唯一约束：一切具名构造 Set 承载＋谓词位 QltT/QeqT 系＋内嵌位零 Prop＋Prop 语句零新铸·登记册冻结存量日落·born-clean 档=新件零例外自证）**·实质律（律三·单发空壳收尾=违规·**透明化令：定义与构造性非平凡定理一律 Defined 透明——能用透明的不用 Qed.**·Qed 保留面＝①纯 Prop 证明桥〔提取擦除面〕②透明化有实证代价〔巨证明项致下游编译爆炸/内存超限〕且显式申报登记——禁「默认 Qed」惰性）·提取执行（律四·4a-4d 全梯禁降梯·4d 实测超线=不合格唯例外登记册四件齐可豁免）·诚实接口（律五·非可判定前提要么消解要么显式披露·不可证主张 rLPO 归约形）·签名稳定（律六·改导出签名必出迁移账）。**例外总纲：无登记之例外＝违规·三重验证（席自检＋机检＋独立复审）**。正本链＝随包 CONSTRAINTS.md（在库执行法典）→白皮书 v2.5（冲突向上裁决）。

### 2.6 术语与语域纪律（稿面/注释面双轨·逐字块见 references §十三）

**双轨划界**：工单/回执/脚本系内部工程文书——内部语（席/波/回执/工单/候令等）可用；**席位产出的稿面与注释面文本按下面两册清洗**（清洗义务＝产出方·禁转嫁）：
①**注释面**：黑话→规范表述映射表正本＝注释规范白皮书 §4（`D:/ComplexAnalysis/规范术语/`·判据尺＝「mathlib 评审会不会接受这句话」）＋§4.5 修订过程性用语废止清单（席/波/回执/工单/台账/落刀/候令/收官/战役/登记册/现势/对账等——**随稿面与注释面禁用·补充材料随稿受检不存在豁免**）。
②**叙述面**：术语表唯一维护点＝`规范术语/术语表-通用-项目级-20260921.md`（旧称→规范形→英文·**分离窗口级** 20261020 现行映射·标准含义直用原则规则 0）＋AI 味词面登记册 §4.6（中文：赋能/抓手/闭环/底层逻辑族；英文：delve/underscore/leverage/foster/showcase 族＋It is worth noting that/serves as/plays a crucial role in 句式族＋em-dash 每千字符 ≤1）。

**Rocq 形注释修订机械细则**（注释白皮书 §6·逐字块见 references §十四）：行数 1:1 铁律＋CR 守恒＋剥离相等门（零语义变更机械凭证）＋`.(*` 词法陷阱＋gate4 空扫描域坑（`_` 前缀件 `--file` 显式传入）＋`.v.v` 假绿禁令＋词面遮蔽复扫。

## 三、裁决补充约束（六包判例·铸包时按适用全数烧入）

1. **撞单闸（跨会话）**：journal 按 mint-cwd 分项目键=跨会话 run 互不可见→闸走**盘面 marker**。**正形＝`files.glob` 精确名探在**（回执/认领位）——**`world.run("test",...)` 本机必炸（spawn ENOENT：test 系 shell 内建非可执行·node 不在 PATH——20261112 判例·B2 中招后修正）**。跨 cwd 场景用 files.glob 精确名＋定装行约束解包根。命中即零动作退出。
2. **基线复验 fail-loud 门**：包基线可能陈旧（判例：路线2 11-06 包·Set 桥 11-11 摘+树换代）→**第 0 相复验席**（源路由/异签映射抽验/工具链版本/manifest 对表）——漂移即零施工退出·**禁跳过复验直开工**。
3. **工具链版本硬闸**：9.3.0（Rocq）／v4.35.0-rc3（Lean）——他版禁发炮（版本漂移毁定谳·.vo 魔数 od 复验）。
4. **条37 热读数登记不闸**（用户令 20261111）：温度永不回落定谳·全席禁候窗——热读数登记随回执·发射照常（先例 coqchk 40m24s@96-97C）；外席按其环境规则替代·HARDFAULT 级「建议关机保养」同律禁发炮。
5. **NETRED 五款**：先查 /rate_limit（限流池多席共享）·批量+间隔+退避勿打满·「取件失败≠漂移」分支必写·撞号类引注红线（hexagonmath.org:2610.00200v1 禁 arXiv 同号）·**NETRED 登记表逐次取件含失败项随回执**。
6. **凭据排除**：远端 URL 内嵌 token **不入包不入脚本**（只载仓址 slug·凭据各席自带·_gh_netrc 类凭据件禁复制禁外传）。
7. **fail-loud 总条＋不臆补**：盘面冲突以盘面为准停工上报；【未送达】槽位按已证事实自铸登记面·修复席补铸件到以外来件为准；禁凑值禁降档。
8. **升级通道内建**（UPGRADE 串）：接口缺位/语句面需真改/损耗超预算（窗口类 >18 炮/件）/修复超帽/新增差件/纪律块违反——触发即 ok=false+blockers 升格·**禁带病续炮**。
9. **机械闸工具随包**：gate6_statement_census.py＋gate6_baseline.json＋gate7_extract_run.py（修复版·禁 20261104 病版·超时分级 ≤50→240s/>50→600s）＋gate4_comment_guard.py——techdocs/ 同束＋CONSTRAINTS.md 红线正本＋纪律压缩版自铸件。
10. **双钟登记**：谋略硬钟/复审钟随回执·跨钟状态如实（12-30+ 席位单大概率跨硬钟·硬钟面=定稿与收口类动作）。
11. **papers/ 授权面圈定**：唯一触碰面显式列出（三稿+编译面+Audit-Log 一条）·其余零触碰·**备份先行**（_bak_<标识>_<日期>·A9 判例）·**最小 diff 律**（恰 N 行变更其余零字节·diff 对备份逐行断言）·**双语同步律**（中文整波→EN 单波镜像→delta 账）·**随稿面语域五族禁令**（模拟评审叙事/过程称谓批化/内部编号脱前缀/称谓归属/英文对应词——稿面只写做了什么测得什么·**双防线**=回填席自查+双审席全稿独立普查）。
12. **禁裸 grep**：本机 grep 是 ugrep shim（--ignore-files 吃 .gitignore＋-I 跳 NUL→零输出 exit 1 与真零命中不可分）——正形 `command grep` 或 `python -I`。
13. **typed 结果带 standards 字段**（第零步律可审计）；WorkflowReport 四字段（conclusion/findings/verified/notCovered·中文·evidence 逐条）；**artifact 回执卡 `{primary: true}`**（try/catch 包·发布失败不影响盘面）。
14. **席时全标【外推·未校准】**＋完工回写实耗校准义务（DEP:216）；并发设计标注道依赖关系。
15. **回执体例八-十节**＋回执位独占（ls 现空铸新禁覆写）；认领 marker/开工回执制（先到先得·30 分钟开工时限）。
16. **文件名陷阱**：含空格路径（`论文A-中文终版-draft - 05.md` 判例）定装行精确书写后禁改。
17. **脚本未经编译如实声明**：接收会话 diagnostics 按 §13 律 Edit 包内脚本后 `path` 重投（禁 inline 重贴）。
18. **双机分相**（数据量大时）：收单席数据面实勘→闭包子集随包＋大面留本机→回传包清单（zip+md5）→本机判读落卷——C1 甄别（王小雪乙相三缺口）与路线2 王小雪版两判例。

## 四、形态适配矩阵（机械闸×注释律×四关）

| 形态 | Prop 泄露机械闸 | 四关 | 注释律机械面 |
|---|---|---|---|
| **Rocq 形** | gate6 `--tree --gate`（rc=1 红）＋gate7 修复版 magic=0 逐字报数 | coqc rc/语句面 grep/PA Closed/coqchk CHKRC=0 | gate4 留痕（英文件盲区→人工十点单双轨） |
| **Lean 形** | sorry/admit 零＋native_decide 禁＋**新增 axiom=红**＋`#print axioms` 逐定理（三标准公理 propext/Classical.choice/Quot.sound 容忍·sorryAx 零·逐字报数） | lake build rc/grep 面/print axioms/**无外部 checker——映射面如实登记** | gate4 不适用→人工十点单自检 |
| **零编译形** | 登记不适用（回执载限定语） | NETRED 台账/md5 对表/窗口重扫 | markdown 标题双语＋表头英文 |
| **papers 形** | 核验器活跑（CI 锚不变式+污染样本拒） | 最小 diff+双语 delta+页数双锚 | LaTeX 注释行全英文 |

## 五、铸包自检四查（铸毕必跑·全绿才交付）

```bash
# ①禁词普查（应全 0）——world.run("test") 亦在禁列（本机 spawn ENOENT 判例·撞单闸正形=files.glob）
grep -cE "^import |^export |Date\.now|Math\.random|require\(|[^.a-zA-Z]fetch\(|process\.|\bfs\.|world\.run\(\"test\"" wf-*.ts
# ②结构计数：phase 全覆盖（每个含 ≥1 ask/world.run）·席名唯一·world.run 命令名字面量
grep -c "phase(" wf-*.ts && grep -oE 'agent\("[^"]+"' wf-*.ts | sort | uniq -c
# ③引号平衡（odd-quote-lines 应 0）
awk '{n=gsub(/"/,"\""); if(n%2==1) bad++} END{print "odd="bad+0}' wf-*.ts
# ④四族覆盖 grep：第零步三道/五字段英文头/Prop 泄露防波堤/机械闸工具名/撞单闸/共享纪律串标注
# ⑤审计链腿查（〇·五铁律·20261122）：审计/铸造类脚本必含 mcp__rocqwash__ 词面（审计腿），
#   或含【不适用登记】节（〇·五三条执行律第②条·缺一=铸包不交付）
grep -c "mcp__rocqwash__" wf-*.ts; grep -c "不适用登记" wf-*.ts
# ⑥第零步留痕字段在（H10）：standards 字段缺席=未内嵌第零步
grep -c "standards" wf-*.ts
# ⑦bash 式参数展开混入 TS 模板串（${VAR#..} / ${VAR%%..} / ${VAR:-..}）会被当成 TS 插值·编译必炸·应为 0
grep -cE '\$\{[A-Za-z_]+(%%|#|:-|:[0-9])' wf-*.ts
```

**grep 自检不够（20261125 判例）**：一次整文件重写产出了残缺行，grep 自检全绿而语法已坏。脚本改写后必跑解析器校验——把脚本包进 `async function` 体（真实运行时形态，允许顶层 return），在 node 24 下用类型剥离加载；再喂「假装成功」的桩应答空跑成功路径与一条失败路径。范例脚手架：`attn/_rqw_iter4_20261122/rsi_dryrun_head.txt` + `rsi_dryrun_tail.txt`。

## 六、判例集（六包·铸新包前按形对表）

| 包 | 形态 | 特殊点 |
|---|---|---|
| F123V/F4 包（20261111） | Rocq+零编译 | 首铸·四族雏形·撞单闸 files.glob 形 |
| 曾栢源三单包（20261112） | Rocq·双道/四路并发 | P2 落岸闸内建·闭包子集随包·gate6 指缺补包判例 |
| 路线2 本机版（20261112） | Rocq·两波并行 | **基线复验 fail-loud 门判例**（陈旧基线）·共享纪律串五枚 |
| 路线2 王小雪版（20261112） | Rocq·Mac 适配·双机分相 | files.glob→world.run test·闭包子集 17 件 8.7MB·快照登记制·env 形 coqchk |
| C1 回填论文A（20261112） | papers 形·零 .v | 机械闸=核验器活跑·最小 diff·语域五族双防线·文件名含空格判例 |
| B2 K=ℚ桥（20261112） | **Lean 形** | 工具链零到一·四关 Lean 映射·双道开局·D4 早做保硬钟 |

**两把总判例**：①陈旧基线包工作流化必须内建基线复验 fail-loud 门·禁跳过；②派 census/注释类纪律必须随包带其机械闸工具。**第三把（20261112 补）**：`world.run("test")` 本机必炸（spawn ENOENT·shell 内建非可执行·node 不在 PATH）——撞单闸/探在类一律 files.glob 精确名（B2 中招判例·snippet 双态验证正形）。

## 七、memory 同步（铸毕义务）

包家族卡追加段（路径/相席数/形态/特殊点/判例）＋MEMORY.md 索引行（≤200 字符·卡超限只动族卡）。


## 跨线并集与回传复刻义务（20261115 增补·源自 cw-crossline-assets v1.0·曾栢源 B2 包三向并集建制）

- **三向并集纪律**：包→本地（bak→cp→md5 三面对表·纯超集判定用 diff --strip-trailing-cr〔行尾差放大假差异·仅本地行数=0 才是纯超集〕·dynamic-workflows 等宿主托管捆绑件跳过不覆）；本地→回传包（**本波更新/新建技能与经验卡复刻入回传包** exp/+skills/+UNION-登记.md＋MANIFEST 全量重算）；派发方→本区（勘误反向修订·卡内带日期勘误块禁静默弃用）。
- **五闸语言纪律映射**（六项口令→五闸）：剔AI味→ai_flavor 36 面+em-dash｜剔黑话/剔工程话→norm_lint 62 条｜国际化→CJK=0｜标准化→五字段英文头≤30 行+doc_lint 零新增｜英文化→运行时串英文+断言同步。豁免必登记（件:行·类·依据）。
- **跨线经验区**：exp\=跨线经验卡库正典（INDEX.md 症状表检索·同轮回填）——新包铸造前先查 exp/INDEX（四重去重：exp/INDEX／auto-memory／包内 exp／判例卷）。

## EN summary

This SOP turns a work order or effort into an outgoing package that CreateWorkflow runs directly: a `.dwf.ts` script, an order markdown, a README, and a data face. Survey first: nothing is minted without a survey. The four-family constraint base (comment normalization, internationalization, English-facing, step-zero passes, Prop-leak prevention, cache hit-rate modes) is the forced floor, with constraints derived from six precedent packages on top. Four mint self-checks and a memory-sync duty close the sequence before handoff.
