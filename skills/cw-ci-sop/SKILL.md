---
name: cw-ci-sop
description: >-
  ConstructiveWorld CI certification SOP covering the whole flow. Six-item redline acceptance (constructivity, Set-carried statements, substance, extraction that runs, honest interfaces, signature stability) with criteria first, registered exceptions, and gate binding; a thermal-guard v3 wrapper around every compile; three standard work modes (local direct compile, trusted-cache verification, cloud CI); the four-piece green verdict; the REPL fake-green rule; cache invalidation on code change; the axiom defense; the extraction-run law; the R4 pre-scan law; the EOF five-step emission sequence; the two-way gate selection rules; the runner lifecycle and re-pull verdict law; and a fault tree for green, red, torn, stalled, and network verdicts. Use for any .v compile, coqtop probe, extraction, build or coqchk run, and registration-surface operation.
descriptionZh: >-
  ConstructiveWorld CI 认证全流程 SOP——红线律 v2.0 六条验收（构造性/Set 承载/实质/提取执行/诚实接口/签名稳定·判据优先·例外登记·闸绑定；v2.5 裁决八起 Set 仓 gate6 词面普查＋gate7 提取执行双闸现役·CONSTRAINTS.md 在库正本）＋温控 v3 全席包裹铁律（§R2 一切编译必经 cpu_guard v3·防热过载宕机·含 Mac 通路）＋三段式标准作业（本地直编/信任缓存验证/云端 CI）：绿判四件套·REPL 假绿律·E949 缓存失效·gate1-5 与公理防线·机械多墙链插行即解·提取执行律（差分+RunAlive）·R4 预扫前置律（v2.2 扩五模式·三源判读律·基线预注册）·EOF 五步发射序列与五证预配·两向门选律六条（QeqT/QleT'/QltT/NatLe 双面桥方向判定）·落装成例复用制·邻居收编五步·runner 生命周期 R6 重拉判据树·假绿/红件/撕裂/停滞/网络红判定树·慢件律·CI 操作时机律（双探活·死窗禁 rerun/push）·活账死账 mtime 律·长编译孤儿化配方正律·注释卫生 gate4 --file。凡编译 .v、coqtop 探针、Extraction、build/coqchk、注册面操作、收编、git push、CI 盯守、模块落装推送、大模块消解掘进、排查必先加载；与 cw-dispatch-protocol 并列加载。
descriptionEn: >-
  ConstructiveWorld CI certification SOP covering the whole flow. Six-item redline acceptance (constructivity, Set-carried statements, substance, extraction that runs, honest interfaces, signature stability) with criteria first, registered exceptions, and gate binding; a thermal-guard v3 wrapper around every compile; three standard work modes (local direct compile, trusted-cache verification, cloud CI); the four-piece green verdict; the REPL fake-green rule; cache invalidation on code change; the axiom defense; the extraction-run law; the R4 pre-scan law; the EOF five-step emission sequence; the two-way gate selection rules; the runner lifecycle and re-pull verdict law; and a fault tree for green, red, torn, stalled, and network verdicts. Use for any .v compile, coqtop probe, extraction, build or coqchk run, and registration-surface operation.
---

# ConstructiveWorld CI 认证全流程 SOP（v1.1 · 20260923 八连认证实战沉淀；v1.1 20260925 公理防线增补——R130 零公理微波＋R131 哨兵 CI 硬闸；v1.2 20260925 硬闸红保持铁律增补——§4 禁忌 12 用户令立律；v1.3 20260928 网络红处置族增补——§5 判定树网络红分支，X-DEMO-CI/R2 双席三判例，详卡 E-STAGING-NETRED；v1.4 20260928 runner 重拉判据树增补（§R R6：run.cmd 先行·config 仅限损毁态）＋§2 邻居成果包收编 SOP（五步）；v1.5 20260928 收编流程 Live 源树同步步增补（AB21 判例）；v1.6 20261001 红线② Hypothesis 位强化记档（用户令）＋§R 速查条＋§1·B 缺口承载（GAPASUME）与假件拦截四连增补（LW M0 终装面工艺沉淀）；v1.7 20261002 机械多墙链「插行即解」五件套增补——§1·C 新立（精化 census/赢家图最小面/同类墙自动续插授权形态/先诊后刀合诊律/验证纪律缺关申报）·判例源 TLW1045 合订卡＋645/650/653/656 四席流水线；v1.8 20261003 sess_a1752f28 38 席判例回流修订——§1 REPL 假绿律成文〔741 首曝·780 兑现〕＋cpu_guard 通道三坑〔TLW1075·758/800〕＋级联世代种子配型裁定〔TLW1074〕＋慢件律〔tmo≥1800s〕；§1·D 新立丙族毒形与直提活性定谳五卡群（TLW1076/1077/1079/1080/1081）；§2 E963 前快照咬合性盲区增补〔773 判例〕；§4 禁忌 13 未编译域外推判词禁〔TLW1088·755/771/780 三连证伪〕；§6·B 第五证配方定版禁 -silent〔794 双卡〕；§6·C gate4 --file 规程正道同步〔白皮书 v1.4〕＋存量注释债三面计数法〔TLW1082〕＋gate4 合成件同源 md5 盲区律〔TLW1089〕＋提交面两级规则同步〔术语表 §4.5「不存在豁免」〕；§6·D 坑 8 闭包传递层 Require 漏勘〔794〕；**v1.9 20261006 用户令——§R2 新立温控协议 v3 全席包裹铁律（一切席位&脚本的一切编译必经 cpu_guard v3 包裹·联动 _THERMAL_LEVEL·TL98/G3 禁 taskkill/fresh 断言/温升闸四律·防热过载宕机·凡智能体启动即遵循）；**v1.9.1 20261007——子代理缺载兜底注（席 1355 判例·派发方义务内嵌关键律四件）**；**v2.0 20261016 席 1578——S 系 Prop 清洗战役四代器线教训回灌·四节增补（§R2 温控节 rocqworker 二相律·-CoreN 钉核饥饿处方·全速处方＋§1·E gate6 census 判读四律新立＋§1·F 语句面洗波工艺四律新立）——增量仅此四节·余文未动**；**v2.1 20261023 用户令——S 系 Prop 清除战役（S10-S12 三模块掘进·红域 6→4）五处增补：§R2 温控节 Mac 通路增补（coqc=shim 真身 rocqworker/BACK 档 taskpolicy 挂死病/crashpad 孤儿 ppid=1 清理律/loadavg 假高甄别）＋§1·G EOF 五步发射序列与五证预配新立（陈旧清单禁用律）＋§1·H 两向门选律六条新立（红线②配套·q_neq match 正典·接口形债三路线）＋条款 R4 增 R4 预扫前置律（四模式 grep＋三部曲处方＋一行流复扫）＋§3 增落装成例复用制（#C-Sxx runbook·三断言闸·NETRED 钉 IP·红域校验单五判据）——增量仅此五处·余文未动**；**v2.2 20261024 收官——S 系 Prop 清除战役全役收官（S 线 S01-S15 15/15 全绿·红域 0）六处增补：§5 增 CI 操作时机律（双探活·网络死窗禁一切 rerun/push·#291 attempt2 网络夭折判例）＋§R2 Mac 通路增活账/死账 mtime 律（tau 链席误终止判读更正判例）＋§1 增长编译孤儿化配方并入正律（bank3 三死 55-65min 会话帽判例·对齐包补遗件退役并入）＋条款 R4 增三源判读律（probe/bare/词面三源合取·probe 0/0 不构成 PASS）＋R4 基线预注册模式（S15 预解剖席基线 7+1 判例）＋预扫四模式扩五模式（裸排序值定义族·S12/S15 双例）——增量仅此六处·余文未动·〔回灌整合注 20261025：本岸 20261024 用户令线五件（§P 包级 CI 二实例／红线律 v2.4 路径A 硬化／提取执行律 4c/4d／TL96 运维块／超标头注英形）保留——F 岸分支缺此五件〕**）；**v2.3 20261026——红线律 v2.5 裁决八落地：§1·I 新立（Set 仓 gate6/gate7 双闸现役判读五条＋基线再生成纪律＋CI 链位次＋跨机不破坏律）·白皮书 v2.5＋仓根 CONSTRAINTS.md 为法条正本——增量仅此一节＋description·余文未动**；**v2.4 20261104——gate7 假绿判例与 E3/E2 处方增补：§1·J 新立（云端 CI #178 全树普查五件 27 处 magic〔工单标题误计 28·逐件枚举与 CI 实测均 27·justification-20261104 已登记〕·UpAblMetaWindow 落位假绿〔记录 0 vs 实测 13〕·提取终判第一手律·E3 泛型特化/E2 显式标注两处方·gate7 工具两故障处置·拒 rebaseline 冻结）＋文末镜像同步欠账一行——增量仅此两处·余文未动**；**v2.4.2 20261106——注释四域全英化与规范卡装载律增补（§1·J 末·CJK 零扫描闸+规范卡装载+国际库体例）·**v2.4.1 20261105——scope 假绿病判例增补（§1·J 末·S06 清洗役实证：局部探针只覆盖部分语句名＝假绿新形态·官方法全名普查唯一权威口径·复核员双方法强制·diff 面断言·PR 披露强制——增量仅此一段·余文未动**）·**v2.4.3 20261107——20261105-06 役沉淀四律增补：§R 末新立 L11 在用运行体锁死律（桌面整理判例）＋L12 runner 服务重启 env 复刻律（苹果侧 CI 爆红 run#220 判例）；§1·J 末新立 L13 批席收工回执附件级实测律（B03 虚报判例）＋仓库界面零属性令（单声部律·main 文书 PR #9 对齐）——增量仅此两处四律·余文未动**；**v2.6 20261110——§6·E 新立（随稿核验器与计数一致性七律——论文A §七十六–七十八 沉淀·节尾指针 规范术语/随稿核验器与计数一致性约束-v1.0-20261110.md）——增量仅此一节＋头部版本注·余文未动**；**v2.7 20261112 反向修订（技能普查令）——两处增补：①运维坑块条 7 TL96 条目后勘误注＝TL98 现役回归（839ae588 终裁三门正典形·禁回退 96/97）＋条37（20261111 深夜用户令：热读数登记不闸·发射照常·候窗类逻辑全废）②§1 红线实质律增透明化令（用户令 20261112：定义与构造性非平凡定理一律 Defined 透明·能用透明的不用 Qed.·Qed 保留面两款·禁默认 Qed 惰性）——增量仅此两处·余文未动**；**v2.8 20261114——§6·F 新立（rocqwash MCP 面自动调用律·27 件契约面锚·三坑三条·果实四件落实）——增量仅此一节·余文未动**；**v2.9 20261118 用户令——§R 前新立三捷径正典形态段（参照炉 run#94 钉死：种子闸+AUTO_BASE 生成失效+档案继承·判定行三枚+种子链闭环+回潮检测一刀·run#107 回潮双缺口实证勘误 v1 档案即跳表表述）——增量仅此一段·余文未动**；**v2.10 20261124——两处增补：①§R2 rocqworker 二相律增 R-1 窗件案判例＋杀父对处方（20261124 误杀健康编译×2 实证——采样错对象采了监督者壳 CPU·真编译 worker 满载；父死 worker 管道断自亡·只杀父留孤儿白烧）②§4 禁忌 14 新立（内核慢路 vm_compute 律：计算型谓词 `=true` 引理证明体一律 `vm_compute. reflexivity.`·禁 unfold/apply 拆解链——拆解链把整列表塞进内核求值器慢路 10-100× 慢·实测 33 秒活被磨成 500+ CPU 秒无限·头截断二分诊断配方·glob 活进程缓冲冻结≠毒点位置）——增量仅此两处·余文未动**；**v2.11 20261125——两处增补：①§4 禁忌 15 新立（独立叶律·用户令三轮：叶面独立自足禁聚合壳／8 路并发／温控 v3 包裹——单体巨文件 40-120 分钟编译税·pins 族单 pin 超长·聚合壳枢纽＝编译串行点＋假依赖中心＋闸死循环）②§4 禁忌 16 新立（批处理诊断先于逐发：coqc 首错即停致机械错串 O(n) 轮·coqtop 批处理一遍收全部首错→O(1) 轮·「三轮 escalate 帽」只管同一错误反复）——增量仅此两处·余文未动**

> 上位规范：《CI 认证全流程工艺白皮书 v1.0》`D:\ComplexAnalysis\ConstructiveWorld\演变\经验\docs\CI认证全流程工艺白皮书-v1.0-20260923.md`（227 行全文本+47 卡号引用）。本技能=执行级浓缩；案例细节与处方全文以白皮书+卡号原文为准。卡号速查：检索索引 `ConstructiveWorld\演变\经验\检索索引.md` + 双目录 cards（`ConstructiveWorld\演变\经验\cards\` 正式卡 + `新算法实践\attn\cards\` 现役 staging 卡 + `attn\历史沙箱归档\cards_archive_20260915\` 归档卡）。
>
> **子代理缺载兜底（v1.9.1·20261007 席 1355 判例）**：Agent 工具派发的席位会话，其 Skill 可列面可能**不含本技能**——**派发方义务（cw-dispatch-protocol 条款 N 同步成文）**：凡派编译席/涉 .v 施工席，任务书必须**内嵌本技能关键律四件**（§1 绿判四件套＋REPL 假绿律〔绿判唯一=编译五证·REPL 仅取证〕＋SW2 全字面双 export＋§6·C gate4 `--file` 规程〔沙箱 `_` 前缀件必须 --file〕），不依赖席侧 Skill 装载；席位侧可加载照常加载并回执登记，不可加载按任务书内嵌块执行并响亮登记缺载（禁静默）。

## §R 前置·自托管 runner 注册与拉起（runner 生命周期 SOP）

> 判活总纲：**进程存在为第一证据 + runners API 复核为第二证据，缺一即处置**（前科：PID 在而 session 死=「API online 残影」假活）。本地服务化（NT 服务）需管理员授权，挂账未办——现行标准=用户会话后台拉起。
>
> **速查（两问直答，20261001 增补）**：全新装机=**R1 config 注册**（registration-token 经 API 直取→bsdtar 解压→`config.cmd --unattended` 免交互）→**R2 后台拉起**（`cd /d/actions-runner && cmd //c run.cmd`，Conflict 90-120s 自愈窗后等 `Listening for Jobs`）；日常掉线=**R3 判活双证**→**R4/R6 重新后台重拉**（run.cmd 先行——已配置态禁重复 config.cmd，仅目录损毁/注册失效才升 R1 全新注册）。

**R1 · 全新注册（config 注册）**——E627 全链七步：
1. registration-token 经 API 直取（`git credential fill` 的 PAT 即可，免网页）；
2. release 下载走国内镜像链轮询 + `curl -C -` 断点续传，完整性=API `assets[].size` 逐字节比对；
3. **解压必须 `/c/Windows/System32/tar.exe`（bsdtar）——Git Bash GNU tar 不认 zip=exit 2 假「损坏」**；
4. 注册：`config.cmd --unattended`（免交互）；
5. 判活双证建立后进 R2。

**R2 · 后台拉起（run.cmd 双斜杠铁律）**：
```
cd /d/actions-runner && cmd //c run.cmd     ← 后台拉起标准式
```
- **`//c` 双斜杠铁律**：Git Bash 单 `/c` 被 MSYS 路径转换吃掉=交互 cmd 假成功 exit 0 而 runner 实未起；
- 拉起后监听确认：Conflict 90-120s 自愈属正常 → 等 `Listening for Jobs` 字样；
- **换拉起方式=PATH 翻面**：schtasks 等方式拉起继承系统 PATH（System32 前置）→ workflow 裸名 `shell: bash` 解析到 WSL 桩→`HCS_E_HYPERV_NOT_INSTALLED` 秒红（34 秒、`|| true` 防护兜不住）——现 workflow 已固化显式全路径 `C:/Progra~1/Git/bin/bash.exe -e {0}` 免疫，但**任何换拉起方式须复查一切裸名解析**（bash/python/coqc）。

**R3 · 判活双证（每会话开工必查）**：
1. 进程存在：`tasklist` 见 `Runner.Listener.exe`；
2. API 复核：runners API `status:online`（`busy:true` 旗标可能陈旧不构成不推理由）；
- 仅进程在=可疑（前科 PID 1016 长闲置掉线死）；仅 API online=可能残影——双证齐才算活。

**R4 · 掉线重拉配方（长闲置掉线死）**：`taskkill` 旧 PID（确认非活 session）→ R2 重拉 → Conflict 自愈窗等待 → `Listening for Jobs` 确认。**checkout 层 443 连不上≠runner 死**（接单即证存活，禁重拉防双实例——网络窗走探针制导 rerun）。

**R5 · queued 滞死（入队竞态）**：run queued>5min + job runner=None + 无新 Worker 日志 + Listener 进程在 = 消息被死 session 消费——**光等无效，cancel+rerun**（盯守席 API 只读上报，修复属写操作经主会话）。

**R6 · 重拉判据树（20260928 增补——run.cmd 先行，config 仅限损毁态）**：判活双证（R3）全死时按序处置，禁跳级：
1. **先走 R2 run.cmd 后台重拉**（已配置态标准处置）：`cd /d/actions-runner && cmd //c run.cmd`——**已配置态禁重复 config.cmd**（防双实例/注册冲突）；拉起后 90-120s Conflict 自愈窗＋`Listening for Jobs` 字样确认（R2 全套铁律照用：`//c` 双斜杠、换拉起方式复查裸名解析）；
2. **仅当 run.cmd 拉不起才升级 R1 全新注册**（判据=目录损毁〔runner 目录残缺〕/注册失效〔config 凭证丢失、Listener 起后即退无监听〕）：registration-token 经 API 直取 → `config.cmd --unattended` → 回 R2 拉起（E627 全链七步照走）。
- 口径：未试 run.cmd 直接上 config.cmd=违规重注册（双实例/注册冲突风险源）。

**L11 · 在用运行体锁死律（v2.4.3 20261107 新立——20261105-06 桌面整理判例沉淀）**：凡在用 runner 目录、工具链区与会话运行体（现役会话赖以运行的可执行体及其备份体）**在用期一律锁死——禁移动、禁改名、禁删除**；桌面整理等清整作业开工前先核在用运行体清单，命中件一律跳过并登记禁迁（判例：在用备份体 ZCode-3.16.3-backup.app 两度被清整批量误迁候审区、两度回搬原位收场——清整批量不识别运行体在用性；工具链区 mac93_install_work 同在锁死清单）。运行体迁移仅限退役态（判活双证 R3 全灭＋退役登记后），在用期任何「先移走再说」＝现役会话/CI 作业源断裂源。

**L12 · runner 服务重启 env 复刻律（v2.4.3 20261107 新立——苹果侧 CI 爆红 run#220 判例·20261107 晨）**：runner 服务/服务壳**重启后必须先复刻工具链 env 导出再接单**——原实例 env 由启动壳携带，重启换壳即丢；点名核账六变量：`COQCHK/COQC/COQDEP/COQLIB/ROCQLIB/MAC_ROCQ93_ROOT`。判例链：mac 道 coqchk 步 `$COQCHK` 走 runner 进程继承 env→重启壳未带 9.3 工具链导出→coqchk 二进制空缺（cpu_guard.sh:73 `command not found`）未真跑→日志无 Axioms 段（NO_AXIOMS_SECTION）→gate banner＋gate2 fail-loud 连坐红（run#220·build 步 461 模块全过＝非数学问题）。处方＝重启时以全量 9.3 env 重拉（六变量逐一在卷·`MAC_ROCQ93_ROOT` 指 mac93_install_work/opam93/rocq93）→探针 run 验证 `Listening`＋六变量齐备→再放行真实作业。

## §R2 温控协议 v3 全席包裹铁律（20261006 用户令立律——凡智能体启动即遵循，最高优先；**v4 三机械闸增补 20261010 用户令·见节末**）

**一切席位与脚本的一切编译（含 Python 驱动脚本内 subprocess 调用、含任何 coqc/coqchk/rocq）必须经 cpu_guard v3 包裹，禁任何裸调**——热过载宕机两起（20260924/20261006）直接成因=在飞席位未包裹温控；包裹非可选项，违者=组织级违规（用户令 20261006）。

- **三件套 canonical**：`D:\ComplexAnalysis\规范术语\温控协议\`——①哨兵 v2 `thermal93_watch_v2.ps1`（G0-G3 滞回＋斜率前馈＋心跳写 `_THERMAL_LEVEL`）②`cpu_guard_v3.ps1`（档位占空＋G≥2 子树降优·`-TempLimit 98`）③`thermal_client.ps1`（长循环席每轮 `-Polite`·编译席=high/分析=normal/盯守=background）。
- **四律**：①TL98（`-TempLimit` 用 98 勿用 94/95——idle 钳位 96-97°C·95 启动线永不满足=锁死判例）；②G3 禁 taskkill（HANG 定谳须 G≤1 复测·热期定谳无效）；③fresh 断言（读 `_THERMAL_LEVEL` 必看时戳·>2min=写手死禁盲等·空载候 G≤N=结构性死锁改单车道 guard 开炮）；④温升反馈闸（炮间温升>2°C 停）。
- **死锁判别与解除**：档位冻结＋全席让渡＋coqc=0=死锁——照白皮书《温控协议v3运转律与死锁裁定白皮书-v1.0-20261006》＋卡 E-STAGING-1272-THERMALDEADLOCK-RULING（单车道哨兵化开炮五条）。
- **CI 期控制台纪律**：runner 控制台只看不动（击杀判例 exit 0xC000013A·根治=服务化）。
- **开工四查联动**：查②扩为「`_RATE_THROTTLE`/`_THERMAL_93` 双不在盘＋`_THERMAL_LEVEL` 时戳 fresh（>2min=哨兵死·fail-loud）」。
- **v4 三机械闸（20261010 用户令整批立法——三起 0x124 WHEA 硬件错误宕机取证后，把「G3 HOLD」等纯纪律固化为机器闸门）**：
  ①**鲜度闸**——guard/client 读 `_THERMAL_LEVEL` 前必查 mtime，陈旧 >120s／缺失／不可解析一律退保守档 **StaleGear=G3**（禁盲 G0 全速；席位 fresh 断言照旧并行为第二层）；
  ②**G3 发射闸**——档位 ≥3 或 `_THERMAL_CRISIS` 危机旗在挂 → guard 前闸**机械拒绝发射（exit 3，不进冷却等待）**；唯 `-AllowG3` 显式授权可越（越权留痕于输出·`GearForce` 不构成授权凭证）——「G3 编译 HOLD」自 v4 起为机械闸，绕闸=组织级违规；
  ③**WHEA 危机闸（第二信号轴）**——哨兵每分钟采 WHEA-Logger 速率（默认窗 10min）：≥20/10min 强制 G3＋写 `_THERMAL_CRISIS`；<5 连续 3 采自愈清旗。天然 A/B 双验证：23:44 实测 82/10min（会落旗）、23:57 实测 2/10min（不落）。
  **配套**：哨兵 Mutex 单实例闸（判例：命令行匹配制误杀发射壳含正本路径字符串的合法启动，PID 2200 实证→改命名互斥体）；`TJMAX-CLAMPED` 钳位注记（恒值 60s）；`_THERMAL_HARDFAULT` 留痕（G3 持续 ≥120min＝散热硬件退化建议关机）；93 旗标 ≥93 期间逐轮重写（rogue 清旗竞态封堵）；**rogue ACPI 哨兵已隔离**（`thermal93_acpi_watch.ps1`→`.QUARANTINED-20261010`·其任务 `CW_THERMAL93` 因目标缺失重启后空转，管理员可 `/delete` 收尾）；HKCU Run `CW_THERMAL_WATCH_V2` 自启 v4 哨兵；`cpu_guard.ps1` 已改 shim（**编辑一律落 cpu_guard_v3.ps1**）；guard 传感失效 duty-only＋DUTY→HARD 升级两补。
- **rocqworker 二相律·-CoreN 钉核饥饿处方·全速处方（v2.0 20261016 增补——S 系 Prop 清洗战役四代器线沉淀·席 1566/1565/1571 三席实证·详卡 E-STAGING-1566-GUARD-COREPIN-STARVATION＋E-STAGING-1565-S1214PREP-ROQCWORKER-DUALTURNKEY）**：
  - **rocqworker 二相律（编译活性真指标）**：Rocq 9.x `coqc` 系**监督者壳**，真编译在子进程 `rocqworker.exe --kind=compile`（同参）——**壳 CPU 恒零＋线程 Wait（UserRequest）＝常态表象非死证**（壳 CPU 零推进＋NtResume 无效等证据皆不构成死证·831 壳假死象的架构级扩展）；判活/击杀仲裁**先辨壳/工再采样**，唯一活性锚＝**rocqworker CPU 双时点 delta**（>0=在编·state=Running=实时在算·实测 1.14x 墙钟=全速）——§1 红件桶 2 的 delta-CPU 采样对象据此钉死为 worker，**禁对静默壳 taskkill**（1566/1565 两席误杀活编译各自勘误升格·两卡同日独立复算互证）。
  - **R-1 窗件案增补（v2.10 20261124——再犯实证＋杀父对处方）**：20261124 主铸线窗件编译两度被误判「0 CPU 挂死 67 分钟」并误杀健康编译（采样只看了壳的 CPU＝0.015s·同刻 worker 满载 295→1739 CPU 秒推进）——二相律再证：**壳读数零诊断价值·必查父子对**（`Get-CimInstance Win32_Process | Where-Object { $_.Name -match "rocqworker|coqc" }` 看 ParentProcessId/CommandLine）**采样对象＝rocqworker CPU 双时点 delta**。击杀处方：**杀编译＝杀父进程**（父死 worker 管道断自亡）·**只杀父留孤儿 worker 白烧 CPU**（本次实测孤儿即 669MB resident 那只）；真挂三证取二＝worker CPU 不增＋glob/mtime 长冻＋日志零增长（glob 活进程缓冲冻结≠毒点位置——定位走头截断二分·见 §4 禁忌 14）。
  - **-CoreN 钉核饥饿处方**：guard `-CoreN` 单核钉死＋重载背景（ZCode AboveNormal/提权 coqchk 常驻）＝被钉线程优先级反转无限饥饿（16 核机 per-core 实测 core2=100% 双采样·全机负载仅 48-50%＝全机口径对钉核饱和无感）——**多席并发/重载窗的大件编译禁 -CoreN 钉核，处方＝浮动亲和（去 -CoreN·worker 实测得全核掩码 65535≈1.14 核）**；钉核仅单核独占窗有意义。
  - **全速处方（GearForce 0 占空豁免链）**：死哨兵 stale-G3 占空（run6/susp20≈23%）使巨件墙钟 3-5x 拉伸——**合规豁免链四件齐方可 GearForce 0**：①死哨兵 stale-G3（`_THERMAL_LEVEL` 时戳陈旧非真 G3）②真温 49-52C 实测（idle 钳位平台非真热）③TL98 HARD 线保持武装④`-AllowG3` launch 授权留痕（G0=run0/susp0 已核·占空关与 HARD 线独立在；GearForce 0 系降档非越闸·与 -AllowG3 越闸分立·v4② 发射闸义不变）——三席实证 29s/炮（对照钉核/占空磨速 150s 级）·场温 49-52C 窗适用·**TL98 红线不变**（真热期/哨兵复活即回常规档·温升反馈闸照走）。
- **Mac 通路增补（v2.1 20261023——S 系 Prop 清除战役 Mac 端自举/双车道/三面掘进沉淀·判例源 `_Mac自举台账-20261022`＋战役记忆主档·与上列 Windows 侧 rocqworker 二相律跨平台同构）**：
  - **coqc=shim 真身 rocqworker**：`mac_rocq/bin/coqc` 系 bash shim（source env.sh→exec rocq c），真身进程名=**rocqworker**（无 .exe）——单飞闸/监控 grep 必查 rocqworker，否则假读「无编译在跑」；**禁 `pgrep -f` 前缀匹配**（`-f` 匹配整条命令行，会把等待壳 bash 包装命令行含 mac_rocq 字样者误判成在编编译——判例：M 线前闸 `pgrep -f` 假阳性干等 80 分钟；改 `pgrep -x rocqworker` 精确镜像名）；判活唯一=rocqworker CPU 双时点 delta（二相律 Mac 形）。
  - **活账/死账 mtime 律（v2.2 20261024 增补——tau 链席误终止判例）**：以「落盘新鲜度」判席位/编译活性时，**必须区分活账 mtime 与死账 mtime**——log 尾已有 `DONE`/`RC=`/`killed=` 终止行者的 mtime 只是**死账终点时戳，禁作活性证据**（判例：tau 链席 13:05 执行弃编令 `RC=137 killed=KILL / DONE 13:05:21` 后 log mtime 零写入，主会话曾把该 mtime 卷入「仍在写」误读链酿成误终止判读——后经盘面证据澄清定谳·判读错误如实入档·处置本身无 harm）。正确双证据＝**log 尾无终止行（真活账）＋rocqworker CPU 双时点 delta>0（二相律）**，两证缺一禁下「在编」判词；判「劣化」同样须双证齐（落盘零增量＋CPU delta≈0）。**席位活性判读依据＝落盘新鲜度＋CPU delta 双时点，非任务龄**（对照实证：S14 专席 18h 任务龄仍健康在炮 vs tau 链席 9h 劣化坐实）。死亡证据捕获工艺（RC 与 kill 信号双捕·追加式日志）照用，捕获到的终止行即死账标识。
- **BACK 档 taskpolicy 挂死病**：Mac 端 guard BACK 档（taskpolicy 包裹）内核 posix_spawn 挂死（`/bin/echo` 45s+ 实测·sample 栈铁证）＋nice19 实质饿死——**BACK 档两槽设计在 Mac 不可达**，处方=MID(nice10) 不经 taskpolicy 即时放行；**巨件禁降 BACK**（判例：tau 24,636 行巨件 10.2h 打入 BACK nice19 爬行后被 SIGTERM 白烧 36,790s——政策性错误·巨件要么 FRONT 专槽要么候机时窗）。**长窗巨件发射工艺联动（v2.2）＝§1 长编译孤儿化配方**（nohup 孤儿化 PPID=1＋`>>` 追加式＋`-time`＋RC/kill 双捕·>50min 编译禁 run_in_background 挂载）。
  - **crashpad 孤儿清理律**：ppid=1 的 chrome_crashpad_handler 孤儿（Electron 父死未收·AppTranslocation·SIGTERM 常态免疫）≠活会话进程，可安全清——**直接 SIGKILL（-9）**；**活会话的 handler 有活父勿碰**。判例：4 孤儿 ~1.9 核×2.3 天（~102 核时）占满双核机＝用户「电脑很卡」直因＋tau worker 饿死直因；清零后 load 272→22。
  - **loadavg 假高甄别**：读 loadavg 前先排 crashpad 孤儿——ZCode crashpad 僵尸可致 55-272 慢性假高（**负载闸勿用 loadavg 绝对阈值**——「load>4 即等」在 chronic 55+ 下=永久阻塞；用单飞闸＋delta-CPU 判活替代；必须用时按「尖峰相对增量」解释并逐笔记账）。
  - **guard -Reg 目录时序**：分道登记表（reg_m/reg_s，条款 R 双车道制见 cw-dispatch-protocol v2.6）目录未建先写槽=侥幸直发——驱动启动时**先建目录再引用**（时序病判例）。
  - **双 -Q 多匹配坑**：仓内副本目录与播种世界并存时 cwd 隐式 load path 与 `-Q` 显式根撞名（"matches several files in path"）——探针/炮一律**单一 -Q 零歧义**（处方=独立无 vo 工作面或播种世界单根；R4 清洗席三发红笔判例）。

## §P 包级 CI 与自托管 runner 二实例（20261024·rocq-pi-leibniz 线判例沉淀）

> 适用：一切包级/独立仓 CI 建线、self-hosted runner 加挂第二仓、信任缓存架构移植、cmd 链下生成脚本类作业。详卡 E-STAGING-PIV101-CI信任缓存全坑谱-20261024（run #20·head `4a97de9` 全步 success 判例）。

1. **GitHub 解析拒绝签名**：run name 显示文件路径＋jobs=0＝**schema 拒**（PyYAML 通用校验放行≠GitHub 专有 schema 认）——fail-fast 必在 strategy 直下；矩阵行禁直写 continue-on-error，正典=job 级 `${{ matrix.experimental }}` 条件式。
2. **cmd 链 PATH 序坑**：guard→cmd→bash 链的 PATH 序与交互态不同——system32 find.exe 抢位=静默空枚举（build 步 2 秒返 `compiled .vo: 0 / registered .v: 29`）——**枚举弃 find 用 bash 通配（ls）＋计数回显**作接续断言锚。
3. **coqdep 多目标行解析**：首 target .vo→映射 .v，deps 侧取包内 .vo；`-Q "" ""` 空目录旗标=零边假拓扑——**拓扑特征断言**（引擎件居首、root 再出口殿后）＋**序行数==文件数强断言**（L1863 单源假绿教训：exit 0 不构成完整证）。
4. **GCM 第二针律**：URL 内嵌针可 git-only——api.github.com 全 401（与 UPWEB1 双向独立实证）；**GCM 凭据库另存 repo/workflow scope 的 API 针**——判死令牌前必 `git credential fill`。
5. **runner 二实例律**：repo 级注册只服务本仓（org 侧/Main 的 LIVE 不见）；config 后 `externals/`（node24）与根目录 `run-helper.cmd` 必拷（缺=checkout@v5 Win32Exception node.exe 缺失）；`A session for this runner already exists`=僵尸首实例占会话——清僵尸后单实例重启（API registration-token＋`config.cmd --unattended`＋全量拷贝）。
6. **.cmd 生成两律**：.cmd 必须 CRLF（LF-only=「文件名、目录名或卷标语法不正确」）；Bash 工具 heredoc 吃一层反斜杠——生成器反斜杠一律 `chr(92)`；全链 cwd 统一仓库根约定＋循环内剥 `\r`＋`*.v` 形断言＋ARG 显式回显＋播种步回显 `seeded .vo count`（本例 29）作锚。
7. **TL96 修订（用户令 20261024）**：TL98 律（20261006 立法·旧机热宕机时代）经用户令 20261024 修订为 **-TempLimit 96**（现机 95°C 无压力）——**新派工单温控块一律 96**（cw-dispatch-protocol 条款 A 同步勘误注记；§R2 四律① TL98 条目按本条口径读）。**〔⚠ 20261112 反向修订勘误：本条已被两道后令覆盖——①TL98 现役回归＝839ae588 终裁「三门正典形 -TempLimit 98 -CoreN 2 -AllowG3 -GearForce 0·禁回退 96/97」（Fix-I 手术令链在役实证）②条37（用户令 20261111 深夜）＝温度永不回落定谳·全席禁候窗——热读数登记不闸·发射照常（先例 coqchk 40m24s@96-97C 一气完成）·「候窗/降温放行」类逻辑全废。TL96 行存照·执法以 TL98 现役＋条37 为准〕**

## §0 三段式总图（顺序不可跳跃）

**基础设施前提**：自托管 runner 活体（生命周期 SOP 见 §R：R1 注册/R2 拉起/R3 判活双证/R4 掉线重拉/R5 queued 滞死/R6 重拉判据树）+ workflow 五步工装（checkout→Seed trust cache 播种[本地 vo 树=CI 信任缓存真镜像，E-STAGING-R74]→Build full tree→tree-stats→coqchk full-tree certification）；全树收口两判据字样：build 层**全 SKIP+EXIT=0**、coqchk 层 **`COQCHK_ALL_PASS`**。全链七步细目=E627 卡。

| 段 | 入口 | 出口判据 |
|---|---|---|
| 一·本地绕时长墙直编 | 工单在盘 md5 全钉+开工四查全绿 | 逐件 born-in-place 绿（绿判四件套）；红件处置毕 |
| 二·本地信任缓存验证 | 段一绿+闭包预算定界（E949） | digest 前置失效→闭包重编绿→build.sh 不动点（全 SKIP+EXIT=0）→coqchk_all `COQCHK_ALL_PASS` |
| 三·云端 CI 认证 | 段二绿+推前闸门三件套✓ | push 确证（ls-remote 回读 HEAD）→run success+日志 `COQCHK_ALL_PASS` 字样 |

**不可跳跃**：段一红件未处置不入段二；段二不动点未达不入段三（播种镜像语义：本地树病=CI 必病，烧 CI 即烧轮次——E-STAGING-R67）。

## §1 段一·本地直编 SOP

**红线律 v2.0 六条（20261008 用户令修订——判据优先·例外登记·闸绑定；v1.0 四条存史于《纯构造性纲领与红线律白皮书 v2.0》附录·修订依据 R1-R20 纰漏实证链）**：

1. **构造性律**：语义四禁之零——(A) 全局假设（Axiom/Parameter/Conjecture/全局 Variable/未消解 evar hole）(B) 证明放弃（Admitted/admit/Abort）(C) 检查弱化（Unset Guard Checking/Unset Positivity Checking/Program Obligation 未清）(D) 经典与选择（Classical/classic/excluded_middle/FunctionalExtensionality/ProofIrrelevance/经典实数公理——经典实数也不引入）。**兜底判据＝内核裁决**：gate2 `Print Assumptions`=`Closed`（词面清单仅预筛）。〔例外册：lia/lra 存量冻结 234 件 7,107 处不追溯·触碰即重认证；lra-R／Require Import Lra/Reals 绝对禁；新件主定理（旗舰语句）禁 solver 收尾·辅助/簿记步可用 lia/lra-Q〕
2. **Set 承载律（路径 A 全 Set 化·v2.4 唯一约束·20261024 用户令「必须路径 A 全 Set 化改写为唯一约束·否则还会频繁修订泄露」）**：**律二＝路径 A——一切具名构造（定义/定理/辅助引理/字段位）Set 承载·谓词位全可判定 Set 形（QltT/QeqT）·内嵌位零 Prop 组件·Prop 语句零新铸·登记册冻结（不再受理新增镜像托管行·存量行日落改强制排程：改形即办·不以「Set 对手表到位」为前提——转换词表现成即工具）·证明体递减义务（体内 stdlib 消费残留构造性 Prop 逐波递减·每波回执附体内 Prop 消费清单）**。〔v2.0-v2.3 细则存照：一切有名语句（含辅助件）与一切字段位（Class/Record/Inductive）类型居 Set/Type；谓词/连接词/量词位承载于 Set 载体（常用对照 QltT/QleT'/QeqT/sigT/And:=A*B/Or:=A+B/Not:=A->Empty_set/NatLt——**正例表非封闭清单**）；证明体内构造性 Prop 推导合法（信息无损以提取终审·递减义务见前）；Prop 语句仅限例外册在册封闭类（现册：转换词表桥件 13 定义面·**禁新铸**）；存量 Prop **追溯清洗**（与律一 lia/lra 不追溯裁异·存量清洗战役在卷——用户令「之前的先例也要修·用 Set 实现」）；**判定谱＝注册目标谱**（跨谱判词禁互顶）；**机械闸全绿不构成红线豁免**（T11）。机械裁决＝**第六关 SortAlive `__`-census**（逐语句提取擦除语义·词面扫描仅预筛；**sort 归属类探针因 Prop⊆Set 累积性结构性禁用**——R2·卡 E-STAGING-1489）；字段级探针 v2 候闸。〔**方向反转族配套＝§1·H 两向门选律六条（v2.1 20261023 增补·QeqT/QleT'/QltT/NatLe 双面桥方向判定可执行判据＋q_neq match 正典）**〕〕卡 E-STAGING-LAWA-路径A立为唯一约束登记册冻结-20261024。
  - **born-clean 档（红线律 v2.1·20261024 用户令「统一修订」·缘起=rocq-pi-leibniz 包线比对）**：新库/新包/新模块一律零例外起步（语句面零 Prop 语句·谓词位 Set 载体·零登记需求）；例外登记册只服务存量治理·各登记项日落条款目标态＝零例外态；rocq-pi-leibniz（v1.0.0/v1.0.1）登记为律二 born-clean 档标本·**born-clean 档免登记（新件零例外自证）**。**〔→v2.4 裁决七①收窄：born-clean 档定义终局化＝路径 A 全 Set 化（唯一约束·见上律二行）——本注作 v2.1 历史定义存照〕**
  - **Prop 内嵌于 Set 载体提取判据（红线律 v2.1 裁决二·提取判据为纲）**：谓词位正形＝Set 载体（QltT/QeqT 系）；Qlt 出现在 Set 承载的 sigT 类型内部且携可提取见证（margin/modulus 形·镜像 stdlib CRealLt）→ **合法**——判据＝外层语句仍 Set 承载可提取（提取差分零失名＋Obj.magic=0 机检兜底·提取擦除语义通道·sort 探针禁用不变）；裸 Prop 语句（无 Set 见证伴随·不可提取）→ **违规**；语句面禁铸 Prop 语句原禁令不变。卡 E-STAGING-UNIFY-律二bornclean档与Prop内嵌提取判据-20261024。**〔v2.3 20261024 硬化（用户令「根本消融 Prop 泄露」）：born-clean 档升格＝**三通道全零**（语句面零 Prop＋谓词位全 Set（QltT/QeqT 系）＋内嵌位零 Prop 组件）；**Prop 泄露三通道定性**＝①语句面（裸 Prop 语句）②字段位（Class/Record/Inductive 字段·R4 盲区）③内嵌位（Set 载体内部 Prop 组件——Qlt in sigT 等）·词面预筛只治①之表·语义封堵依赖闸·**闸未转正＝法有文无牙**；**裁决五降级**＝Qlt-in-sigT「合法」判据降为存量托管例外（仅限镜像 stdlib 既有形（CRealLt 等）＋响亮申明＋登记册在册〔白皮书 §四「Qlt-in-sigT 镜像托管」行〕·日落＝Set 对手表（转换词表）到位即改形）；泄露最终机械仲裁＝提取差分（gate6 双域化／字段级探针 v2／提取差分 CI 化转现役排程）。卡 E-STAGING-HARDEN-Prop泄露三通道封堵与born-clean升格-20261024〕**
3. **实质律**：使命语句证明体含实质推导链（分情形/归纳/计算链——单发 exact/reflexivity 空壳收尾于使命语句即违规）；**定义与构造性非平凡定理一律 Defined 透明（能用透明的不用 Qed.——透明化令·用户令 20261112：Qed 封存证明项＝data-carrying 定理计算内容丢失·联动 4a 提取；Qed 保留面＝纯 Prop 证明桥〔提取擦除面〕／透明化有实证代价〔巨证明项致下游编译爆炸〕且显式申报登记——禁「默认 Qed」惰性）**；定义一律 Defined 透明；辅助结构引理豁免（作用域限使命语句·被消费即有意义）；只能平凡显式申报原因与升级方向。验证三重：席自检＋机检＋独立复审（绿判超配红灯判例）。
4. **提取执行律**：(4a) 可提取＝语句 Set 承载＋定义透明＋提取差分零失名＋Obj.magic=0｜(4b) 可执行＝旗舰见证 ocamlc 编译＋样本实跑（concfin 非终止活体 #180 堵漏·gate7 RunAlive 候转正）｜(4c) 能用＝旗舰见证样本实跑**产出承诺的见证内容且可独立核验**（输出与文档契约逐项咬合·如窗族数值/escape 见证三元组对表·**禁以「进程 exit 0」充当能用料证**·红线律 v2.2）｜(4d) 好用＝性能/精度实用性评估入用户可见文档＋**性能合格线**（参考精度下求值时限/成本量级入模块文档·可量化处量化·不可量化处给量级上界）——**实测超线＝不合格（卡顿/不可用同罪）·响亮申明不构成合规·仅构成例外登记册受理要件**（响亮申明＋理由＋改进路径＋日落复审四件齐备方可入册·**无登记之超线不达标＝违规**·红线律 v2.3 追加令「极其卡顿则视为不合格·当然有例外」·首例 rocq-pi-leibniz 登记受理态）。
5. **诚实接口律**：非可判定前提要么消解（供给定理）要么显式接口披露（Set 形承载＋文档）；不可证主张以 rLPO 归约形登记；诚实性边界随件。
6. **签名稳定律**：改导出签名必出迁移账（旧签名→新签名｜在册桥件｜下游消费位）——下游级联先查账后考古。

**交付前自检六动作**：①禁词预筛=0 ②SortAlive 零泄露＋语句-Proof 间词面复核 ③实质律达标（平凡显式申报）④Obj.magic=0＋提取差分零失名 ⑤旗舰 RunAlive（末棒档）⑥gate2 Closed＋双 gate。**例外登记册**（无登记之例外＝违规）：lia/lra 存量冻结｜转换词表桥件 13 定义面｜Qlt 存量灰区件禁效仿。**规则→闸绑定表与判例链**＝《纯构造性纲领与红线律白皮书 v2.0》（演变/经验/docs/）。

**开工四查（缺一不开工）**：①tasklist coqc=0（独占窗）②`_RATE_THROTTLE`/`_THERMAL_93` 双不在盘 ③经验卡查（grep 检索索引+扫 attn\cards E-STAGING；本波必读族：E949/E961/r116br/E952/E779/r117 卡）④基线实勘（三树 HEAD=工单基线；M 态三分表；续席接管走验尸三分表）。**经验卡双目录纪律后半：解决后新问题立即沉淀新卡（E000 模板，`E-STAGING-<批次>-<slug>` 防撞号）并回填检索索引。**

**born-in-place 绿判四件套（缺一即非绿）**：①EXIT=0（无管道真取）②日志 Closed+无 Error 行 ③.vo 存在且头字节=`43 6f 71 21 00 01 5f f4` ④.vo 新于 .v/marker。只看 EXIT=0 必被假绿穿透。

**假绿防线四装**：①层屏障（拓扑分层+层间硬 wait，压平=嵌陈旧 digest 哑弹全量重跑）②无管道真退出码（`coqc|tail; $?` 取 tail 的 0=假绿；判据=产物>EXIT>文本）③魔数咬合（批后全树对账）④E890 四连（EXITCODE+空 log+vo mtime+加载探针）。驱动在飞禁改；批间 total 对账；批册绝对路径。

**REPL 假绿律（20261003 成文——741 首曝·780 兑现；卡族 E494-增补/TLW1090）**：Rocq 9.1 批 coqtop **死于证明错可全程无任何 Error 词面**（证明中断即静默停流）——`grep Error` 判红法静默漏判（779 R2 判例：插件缺载红被判绿·REPL 超发）。**绿判唯一铁律＝日志尾 PA（Print Assumptions）Closed 且其后无目标回显流**；辅证＝期望产物存在性＋期望输出行（val 形/magic 计数段）在卷，不依赖 Error 词面。REPL 固定探针头＝`From Stdlib Require Import Extraction.`＋`From Stdlib Require Import List.`（Import ListNotations 记法依赖，涉 list/In 语句面缺 List 前置＝记法解析期死——E494 两件套）＋目标 Require。**REPL/coqtop 仅作零发数域取证，不作绿判**——绿判唯一＝编译五证合取（EXIT 真取＋日志零 Error＋vo 魔数咬合＋vo mtime 新于 v＋PA-Closed）；账面「镜像全绿（取证）」与「编译五证绿（判定）」两级措辞分立禁混写（TLW1090 镜像试刀律）。

**调用链通路**：Git Bash/PS5.1 直调 coqc 丢零长实参（`-Q . ""` 静默空转 EXIT=0 零产物）→一律 ASCII .cmd 批处理通路（CRLF 转换+`cmd /c exit N` 置码）；环境同源 `export COQLIB=<9.1>`；>8 分钟编译一律后台（E328）。**cpu_guard 通道三坑（20261003 增补——TLW1075 配方律·758/800 判例）**：①PS `&` 调形红；②嵌套引号双层撕裂红（含单引号 CJK 路径拒）；③`-Command` 内联引号穿透——cpu_guard v2.3 `-Command` 走 cmd.exe /c（cpu_guard.ps1:112），python subprocess 直发 coqtop 空串参 `-Q . ""` 被 Windows 命令行重建吞（LoadPath 实诊：空别名丢失世界根失挂）。**通路定版＝guard→cmd→bash 相对 ASCII 通路**：编译走批处理中转文件 .cmd（无嵌套引号 %* 多参）；REPL 走批处理 stdin 重定向 `coqtop -q -Q . "" < script.v`（subprocess 空串参不可用）；复杂内联逻辑以 `_runNNN.py` 驱动脚本一发过（800 判例），禁 `-Command` 内联长引号链。**红笔零发数分账**：进程未起只计配方红笔，不入编译发数预算（TLW1075）。

**长编译孤儿化配方（v2.2 20261024 并入正律——bank3 三死判例·55-65min 会话帽·原对齐包《补遗-长编译孤儿化配方-20261023》退役并入）**：预计 >50min 的编译**禁 run_in_background 挂载**——本智能体平台后台任务生命周期 ~60min 帽 SIGTERM 收割（判例：bank3 三尝试均死于任务龄 55-65min「Terminated: 15」·worker 死前 CPU 38:30/38:58 推进正常＝非编译病；bank1 8.5min/bank2 37min 帽内幸免互证。「社区先例 vs 本机看门狗」三查终谳＝非本机看门狗〔launchctl 非 Apple 项全标准应用/crontab 空/系统日志无 rocq SIGTERM 发源〕·非 Coq 社区病〔社区先例仅资源层：rocq#8277 vm_compute OOM 族＋VCFloat2 反射式工艺〕·**击杀层＝平台会话挂钩进程管理**）。处方五件：①**nohup 孤儿化发射**（PPID=1 脱钩·验收锚＝启动后核 PPID=1·对照实验实证活过死亡窗健康全速）②日志 **`>>` 追加式**（`>` 截断抹证据工艺债判例）③`-time` 剖面④RC/kill 信号双捕（`RC=137 killed=KILL`·两役兑现）⑤杀信号与击杀者定性分开记账（禁把平台帽误诊为 OOM/看门狗）。适用面：tau 六片/bank 族/enclosure 级巨件与一切长窗编译。Require 链式依赖伪并行配套＝**「三 wrapper 同发＋单 guard 道 FIFO 保序串行」**（bank2←bank1←bank3 真并行必秒红·发射并行执行保序·bank1-3 总 1h39min 对照串行 3.5h）。

**红件六桶处置（先分桶再处方，禁硬凑）**：
1. own-error→剔除留账：双树回退 HEAD 体+md5 复验+移交源席；剔后复跑下游验证级联清零（R117 四过迭代法）；
2. 冰川件→禁早杀：**双时点 delta-CPU 采样**（rocqworker CPU 推进=合法慢编让跑，单飞窗+无超时盯守；两代席位同误杀 S14 学费两份）；**慢件律（20261003 成文）**：慢件/巨件超时下限 **tmo≥1800s**（实测：S14 928s/847s、母件 4102 行系量级），判活唯一=双时点 delta-CPU 采样（CPU 推进=在编非在挂），禁按静默时长早杀（**v2.2 联动**：Mac 端活性/劣化判读须「log 尾无终止行（真活账）＋rocqworker CPU delta」双证齐——log 尾已有 `DONE`/`RC=`/`killed=` 终止行者的 mtime＝死账时戳禁作活性证据·详 §R2 Mac 通路活账/死账 mtime 律）；
3. OOM 桶→降道单道重跑（日志 "Out of memory"+EXIT 混流=内存墙；LoadLimit 是 CPU 口径对内存墙无感）；
4. 退码污染矛盾形（log Closed+.vo 新鲜+EXIT=1 三证矛盾）→单道复跑取干净码；
5. CRLF 伪红（EXIT=99/日志空壳）→批册 `tr -d '\r'`+total 对账化；
6. 修复迭代律：逐轮复跑取新错原文，一轮定谳=假全貌；>50 行或证明重构→响亮挂账源席。

**级联世代种子配型裁定（TLW1074·20261003 增补）**：沙箱落装代源与旧代 vo 并存世代时，**「旧 vo 喂新源必类型红」**——新源消费新代型而 vo 树停留旧代（判例：S14 正本含 QltT 桥补消费新代型×vo 树旧代 Qlt 形→级联重编 S11→S12→S13→S14 不可避免，compile-evidence 实证），禁按「种子即配」预算侥幸窗；派令预算被盘面证伪时照反陈旧锚响亮重估。**级联深度分账**：对换岸名零消费件 grep 实测后可判无类型断裂险、仅 digest 级联——类型级联与 digest 级联两类预算分立禁混算。

**先落盘再迭代（增量持久化工艺，R2 双席实战沉淀）**：Coq 形式化施工**禁纯思考/设计阶段不产文件**——每完成一个 `Definition`/`Lemma`/`Theorem`（哪怕证明体是 `admit` 占位）**立即写入沙箱 .v 文件**，后续增量修改+每轮编译验证。沙箱 .v 文件=**持久化工作面**（非临时缓存），所有中间态有回滚价值。此工艺对冲三种劣化模式：细节丢失（落盘留痕）/推理链拉长（增量编译验证）/质量劣化（每轮有回滚锚点）。反模式=在内存/对话中构建完整证明再一次性写文件——布局阶段越长细节蒸发越多、劣化越不可逆。

## §1·B 缺口承载（GAPASUME）与假件拦截（20261001 增补——LW M0 终装面工艺沉淀）

**GAPASUME 缺口承载工艺**：未完成的解析核**不设 Admitted**——以显式命名前提在装（判例：M0 终装面 ①HK／②Hpair 两槽，承载形证体照常全绿 Closed）；缺口即进度单位（PA 审计行计数=进度账，预期值口径 `T1=基准+Δ` 逐刀累计），终态判据=主语句 `Print Assumptions` 输出 `Closed under the global context`。三条纪律：
1. **终形名位让出**：承载形禁占用终形名位——regex 闸僭越病判例（`_hpair` 变体外形命中终形精确 regex）；预落形命名必须避占终形名位，regex 闸以精确锚形计 1 为放行判据；
2. **缺口单调收缩**：交棒链 gap→消去一前提的新承载形→终形，逐棒减前提，每棒四关照全量走；
3. **供件同源**：承载前提位只接受目标形逐字同源的供件（生成器单源字节同源核验），外形相似而语义为假件禁装。

**假件拦截四连（每错型一道工序，LW 终装窗四判例）**：
1. **禁装假件**（账面自洽但数学为假）：**独立镜像仪器仲裁**——证明系统外用精确有理算术（Python Fractions）复算，少量反例实例即可定谳契约面不可满足；多席纯文本逐字对表查不出的语义红点（望远镜边界反号族）唯镜像可逮；
2. **缺名禁落**：落装前 regex 精确计数探针——终形/供件名 regex 计 0 即禁落，主件零字节改动；
3. **叙事错位禁落**：派令叙事与盘面代际错位（「在飞正落装」实已冻结交棒）——三线机械计数（regex 计数/阶段名计数/主件 md5 恒定）定谳后冻结交牌；turnkey 启封三条件=锁序规程在卷＋真形 regex 计 1＋基线全量重测；
4. **禁转抄未复算数**：见证数值必须逐定义精确复算（判例：手算 24 转抄入面，逐定义复算=12——错配不改结论方向仍禁转抄）。

## §1·C 机械多墙链「插行即解」五件套（20261002 增补——C4 清偿 645/650/653/656 四席流水线沉淀；总卡 TLW1045·部件卡 TLW1038-1044）

> 适用：注册波/根除波后大面积缺名-接缝混合伤口；任何「拔供应伞」型重构（判例：219 根除拔 879 Require 重出伞）的下游清偿。

1. **精化 census**：裸名普查剥注释＋剥限定前缀（token 交集假阳三倍虚高——650 判例）；词界表从**定义者闭包全量导出**（签名 grep 起底非伤报起底，覆盖全部同形异族大名——TLW1042 InT 判例）；Class 字段名经实例语境消解正则不可见（653 坑）——「高计数≠墙」，定性法=首编断代。
2. **赢家图预检（TLW1041）**：插 Require 行前竞争面收敛＋最小面规则（定义者语句同构时取名集小者——645 两处省探针实证）；插后 pre/post Locate 多重集对拍，**消失集=∅＝零新翻面铁证**（650）。重复导入=赢家重申非幂等（TLW1041）——修复性插行可成医源伤。
3. **多墙链同类墙自动续插（645 授权形态）**：每墙定义者全树 grep→唯一性勘定→插 1 行→重编→新墙再勘——缺名型墙「插行即解」可整伞授权自动迭代（用户 GO＋四条件：越类即冻结/语句形对照留证/四关全谱/授权 lineage 入回执）；**非缺名型墙（接缝/证明体/假命题）现形即冻结候裁禁越类**。
4. **先诊后刀（654 合诊律）**：同族多件红伤先派零编译合诊席（jsonl 历轮指纹〔稳定单墙 vs 多墙链〕＋伤处证明体实读＋Require 关系图）——Padé 四件「证明体批 3-5 日」合诊后降级删行机械道半日（_twc_probe 影子 Require 末位导入·战术名劫持·cbn 白名单静默零展开→ring 判假）；同病一药多愈是常态非例外；数值旁证（vm_compute 使命面实例表）防假命题落刀。
5. **验证纪律（缺关申报）**：每件绿判＝四件套＋G3 提取 magic=0＋G4 PA＋coqchk -o Axioms<none>＋gate4 增量=0；**预算恰尽冻结时 G3 缺关须响亮申报并 turnkey 移交续席首发**（653 判例·绿判缺一关非绿）；删除类伤口 diff 单 hunk＋token 多重集守恒＝零语义铁证（646）。

**PA 锚定计数（PA-ANCHOREDCOUNT）**：PA（Print Assumptions 审计行）计数一律**行首锚定**（`^Print Assumptions`）或 log `Closed` 计数，并申报口径；全串 grep 计数（含缩进行＋注释嵌入）=未锚定口径禁引用（判例：同一文件 294 vs 299/305 双口径，仲裁以行首锚定＋log 双证值为准）。

## §1·D 丙族毒形与直提活性定谳（20261003 增补——sess_a1752f28 五卡群；TLW1076/1077/1079/1080/1081·MechWall playbook 增补）

> 适用域：Extraction 直提爆 `informative inductive type prod has a Prop instance…` 指纹族；一切「编译绿却提取爆」形。

1. **二相机理（TLW1076 母卡）**：S01 单态 And@Set 于信息性语句位夹带 stdlib Prop 比较器（Qlt/Qle 或 sigT 内层 nat-lt 首分量）——elaborate/编译可过（Check 单态形）而 Separate Extraction 直提必爆：**排序多态 prod 经 delta 展开夹带 Prop 实例·静态不可见（Check 相与 elaborate 实态二相）**；census 外新形（词面 grep 零命中）。缓解 vs 根除两档：Prop 级投影件使雷死膛=只缓不治，根除唯语句面 Set 换岸（757 14 hunk/758 5 hunk 全绿实证）。分立账禁混诊：`__` 前提擦除／pack 载体擦除／sumbool 换形三向各自主卡。
2. **直提探针活性定谳工法（TLW1077）**：Separate Extraction 直提受毒引理＝**ACTIVE/INERT 终审判别式**——编译绿≠INERT（活编译树公民仍实弹）；直提爆＝ACTIVE 活雷定谳；staged 复探绿＋magic=0＝拆雷实证；**术前爆/术后绿同探针对拍＝活性翻转铁证**（778/779 两例兑现）。内联提取清单幸免≠安全（仅因零信息性消费者——未来信息性消费即爆）。定位法＝单名二分（全组→三组→单名四发·REPL 零发数）。
3. **孪生双钉律（TLW1079）**：And@Set-携-Prop 毒面的**前提式与证书式孪生同族**（逐字同形分踞前提位与语句位内层，注释自证在卷）——单钉不断根：只钉前提位则孪生证书主件仍在并继续喂毒（757 判例）。族清工艺＝「语句面同形 grep＋证体 exact 引用链」双通道全谱后动刀＋闭包继承名分账（面清洁者零独立手术随族清）＋顺序契约（族刀以 staged 落后代为基面·触线相邻区禁并行开刀）。
4. **毒显影世界相依（TLW1080）**：同一语句面**双谱沙箱判词可相反**（判例：MAINLIB 谱绿 vs Live_X 谱 abort——两谱播种源集不同，毒形显影具世界相依性，两 compile-evidence 第一手在卷）；裁定律＝**注册目标谱为终审谱·跨谱判词禁互顶**（他谱绿判作参照保留）；定谳唯一手段＝零发数 REPL 双谱对拍＋静态 Check 单态形不作免死判词。
5. **grep 单行冰山律（TLW1081）**：单行命中只见毒形一角（sigT 内 sum 注入位＋In/list 谓词＋nat-lt＋Or 多层 Prop 携带单行全不可见）——勘形必须**逐位转录宿主语句全形**再判毒类（嵌套展开逐层定性毒位），禁以 grep 行数代活性账；行数账与活性账分账并陈（census 上界口径 vs live 行级口径），disk truth 为准响亮登记禁强行归一。

## §1·E gate6 census 判读四律（v2.0 20261016 增补——S 系 Prop 清洗战役 gate6 全域 census 器线沉淀·红线②第六关 SortAlive `__`-census 的判读与器级补充·祖艺 E-STAGING-1546-GATE6-FULLCENSUS-DEPGENDIFF）

1. **单命令多名全提律（1571 判例）**：Separate Extraction **逐命令重置输出（last-write-wins）**——census 多目标必须**单命令多名一轮全提**，逐命令多跑只存末命令结果（前跑全被覆写＝缺席假象）；判读口径：全提结果中**缺席方＝Prop 擦除真判据**（在卷全提缺名非器漏·1489 器义前提条件首记）——卡 E-STAGING-1571-S07WAVEFINAL-PREPFIRE。
2. **DEPGEN blob 工艺（1546 工艺·1551 复证）**：census/探针炮被编译红阻断时先辨**语句债 vs 依赖代差两本账禁混**——仲裁三步：①blob 同一性对拍（云端 run head 树逐件 blob sha × 本地 `git hash-object`·定位异代件）；②异代＝依赖代差假红（同字节件本地红/云端绿＝铁证），绿代依赖经 blob API raw 直取重铸编译世界再炮（禁以桩世界判语句债）；③同代仍红＝真语句债入账——卡 E-STAGING-1546-GATE6-FULLCENSUS-DEPGENDIFF。
3. **ann 正则双形律（1572 伤）**：器型注解析正则必须**双形容忍——「冒号+空格」与「冒号+换行」**（`:\s*`），单形正则遇型注首行断行即整块漏捕＝**假 CLEAN 假绿通道**（判例：S10 44/S11 52 笔受累·跨席修正 S12 79→86/S14 153→163·**凡引旧账一律以修正账为准**）——卡 E-STAGING-1572-S1011KERNELCENSUS-NEWVIS。
4. **pocket 吞名对账断言（1557＋1571 判例）**：器对不可解析/键表外语句落 pocket 必须 **fail-loud 禁静默吞名**（1571：`_sortalive` Instance 记录语法 fail-loud pocket→单件 pocket 探针道），并做 **manifest 出口对账断言**——swallowed（器有账无＝吞名）/blind（账有器无＝扫描盲区）/kind_drift/line_drift 四账逐项出·断言 blind=∅ 且 swallowed 逐名入账（1557 v3 实跑：swallowed 恰四吞名机械复现·blind=∅）；**两器共识＝同盲共识非全集——器级盲区须经第三来源（内核 census/pocket 探针）对账才显影**——卡 E-STAGING-1557-SCANNER3-UNIBLIND-CAPTURE。

## §1·F 语句面洗波工艺四律（v2.0 20261016 新立——S 系 Prop 清洗战役施工面四代器线沉淀·每律一行＋卡指针·细节以卡原文为准）

1. **单行插入/删行对偶·目标态定式**：qeq_le 消费位单行插入式与删行式互为对偶刀形，由**洗后目标态**定式（先定洗后语句面绑定再选插/删·禁逐站即兴）〔卡 E-STAGING-1568-QEQLE-DOWNSTREAM-FORENSIC 工艺正本＋E-STAGING-1565〕。
2. **批量适配器三定律**：bullet 焦点律（bullet/花括号头站前桥必须行内插于 `apply` 之前·独立行=焦点外只桥首目标=`No such goal` 红）＋最近邻 apply 归属（站 token 前最近 apply 非首个 apply·tactic 位/项参/term 位三分判）＋注释剥出等长空格回填（列坐标恒对齐＋词界防互染）〔卡 E-STAGING-1569-QEQLE-BATCH-ADAPTER〕。
3. **半迁混合面 premise-conclusion 分侧判据**：前提已迁结论未迁面禁一刀切——payload 合法位不算/binder 默认位算/结论位裸算/`->` 前提位算·三歧逐面勘形＋具名清单双对校准（桥件族具名册排除）〔卡 E-STAGING-1557-SCANNER3-UNIBLIND-CAPTURE 候改 5·判据源 1548〕。
4. **包序即依赖拓扑序**：跨包缝全前向/后向缝=0＝包线序即 RED 依赖 DAG 拓扑序——洗波按包序推进即依赖序·缝=∅ 不可达件型禁逐缝协调禁硬凑〔卡 E-STAGING-1550-S11RECON 首证·1554/1560 二次修正〕。

## §1·G EOF 五步发射序列与五证预配（v2.1 20261023 新立——S10 EOF 后 72 magic 意外→S11/S12 前置化零危簇的流程化沉淀·判例源 `_S12R4预扫-20261023`〔edf2bad2〕＋S11/S12 收口回执）

**EOF 后五步发射序列**（模块掘进达 EOF（`Closed under the global context`·EXIT=0）→五证收口的标准作业序；五证＝①绿判四件套 ②coqchk -o `Axioms: <none>` ③censusFIN 判读 ④语句有序全等对表 ⑤R4 提取 .ml/.mli 双面零 magic）：

1. **扩位**：正本 vo born-in-place 后写入世界件位（世界目录**唯一合法写**·逐字节同断言）——born 四件套照走·写入前响亮登记；
2. **清单重生成**：censusFIN 探针/manifest 对 EOF 正本**重新生成**——**陈旧清单禁用律**：掘进期正本系移动靶（多轮 md5 漂移），预备席预配件仅作**管道验证**用，fire 必须以 EOF 正本重生成的新清单发射（S12 判例：移动靶四漂全程记录·语句清单跨漂恒定 525=525 方可判预配有效——恒定性须显式验证禁默认）；
3. **fire**：单命令多名全提（§1·E 律 1）＋guard 包裹＋env 预解析上提（免 shim 饥饿）；
4. **parse**：ann 双形律（§1·E 律 3·`:\s*`）＋pocket 对账断言（§1·E 律 4·blind=∅）＋`--expect` 断言判读；
5. **判读**：五证逐证 PASS/FAIL 记账——任一证 FAIL 即**禁推**（条款 R4 前置闸）；census red 名逐名归簇（注册类/合法擦除/名内转写假红候选/真债）**零账外新红**方判读 PASS；对表 FAIL 先辨红线事件 vs 基线重钉禁静默放行。

**五证预配前置制**（S11/S12 实证：EOF 前零准备·EOF 后直接跑）：R4 预扫（条款 R4 预扫前置律）＋censusFIN 参数位预配（生成器干跑绿：语句计数/anomalies/duplicates 三读）＋对表双口径脚本预铸（`--expect` 断言 fail-loud·不等 exit 2）＋提取命令链预铸（含 N−M 差分裸模块对账）——四件全落沙箱冻结，EOF 后换参数即射。**移动靶记账**：预配时点与 EOF 时点间正本 md5 漂移全程记录（快照负责制·四漂式），跨漂恒定性（语句清单不变）显式验证为预配合法前提。

## §1·H 两向门选律六条（v2.1 20261023 新立——红线② Set 承载律配套·QeqT/QleT'/QltT/NatLe 双面桥方向判定可执行判据·S10 六十炮「反转族」全账沉淀·判例源 `_S10终段问题详析-20261023` §二〔38e1d8dc〕）

> 背景：双向桥两副面孔形似对称实各认一结论面（`qeqT_imp_qeq` vs `qeq_imp_qeqT`·`QltT_to_Qlt` vs `Qlt_to_QltT`）——方向凭猜必翻车（S57/S76/S79/S85-95/S98/S101-105/S116-127 判例链·全程 60 炮号中「反转族」十余站）。六条照做即中：

1. **先定目标面**：报错词面含 `Id (Qle_bool…)`/`Id match … ?= …`＝QleT'/QeqT 面（Set·Id 裹）；含 `?=%Z = Gt -> False`／`Z = Z`＝Qle/Qeq 面（Prop·stdlib/S02 同构 Z 形）。
2. **开门方向口诀**：目标 QeqT 而手头证是 Qeq → `apply qeq_imp_qeqT`；目标 Qeq 而手头结论是 QeqT → `apply qeqT_imp_qeq`。**门名前半＝手里证的来源面，后半＝要造的目标面**（qeqT_imp_qeq＝QeqT→Qeq）——面转向律（两向不可换）的可执行版。
3. **裹桥禁 term 形 apply**：`rewrite (qeqT_imp_qeq _ _ 件)` 合法；`(qeqT_imp_qeq _ _ 件)` 直接 apply **禁用**——elaboration 先于目标统一·`_ _` 变不可解 evar（S122/124 判例）——改**三战术链**（开门→apply 件→补前提）。
4. **QltT 两参显式**：QltT→Qlt 用 `QltT_to_Qlt _ _`；反向 `Qlt_to_QltT _ _`（**两参显式禁省**——缺显式参的任务书建议形曾红·R-S21 红笔·真配方以件内正典形 L1272/L2979 为准）。
5. **NatLe 双桥**：`NatLe_drop _ _`（NatLe→nat≤·nat≤ 可 lia）/`NatLe_lift _ _`（反向·S01:L100）——NatLe 与 nat≤ 异面禁裸 exact/lia（S114/S127/S128 判例）。
6. **三面纠缠先勘实质面**：stdlib-Qle（Gt->False）/QleT'（Id(Qle_bool)）/Qle 三面纠缠站禁凭猜——先勘目标实质面再选门（`QleT'_to_Qle`/`Qle_to_QleT'` 两 S02 桥）。

**q_neq match 正典（exact 直闭两代废案）**：q_neq_of_lt 结论＝世界 Set 版 `Not` codomain（非 Empty_set 直闭形）——`exact` 直闭两代废案（S10 甲乙原方/S11 尾账原方均废·探针定谳）；正典＝`intro Hz; apply qeq_imp_qeqT in Hz; apply (q_neq_of_lt <x> <Hprem>) in Hz; destruct Hz` 或 match 形（S11 援2 正典 L9998/L11110 实证·S12 F3 十站照抄）；Hyp 为 Qlt 面则 `Qlt_to_QltT` **单层提升**（禁双层——前提 sort 失配只提升一层律）。

**接口形债（born-in interface debt）处置三路线**（S129-131 级环境引用错·**非**面转向律第五族——彼管「同一语义两套面互喂」，本族管「引用了世界不提供的形」）：①**Notation 直通全局形＋字段投影喂既有全局实例**（默认路·零新面·审计面最小）②裸名不可见子形加**限定名**（Module 内 Instance·Require Import 非 Export＝REQNOEXPORT 族）③禁造平行第二接口（参数化 Class 会造与世界件平行的第二接口＝违签名稳定律·本例禁用）。**前置防线**：尾段源收纳先跑「**三源 Section/Class 形对照**」预扫（尾段源/底本/世界件三方 grep——S129-132 三炮可省为 1·S10 实证「生而带债」非缝合掉件）。

## §1·I Set 仓双闸现役判读（v2.3 20261026 新立——红线律 v2.5 裁决八落地·ConstructiveWorld-Set 仓 gate6/gate7 转现役·法有文亦有牙）

> 背景：红线律候闸队列三项（CI gate6 步／提取差分 CI 化／gate7 4b 报告态）20261026 在 ConstructiveWorld-Set 落现役——**本节是其在 CI/本地复跑时的判读规程**；法条正本＝白皮书 v2.5 裁决八＋仓根 `CONSTRAINTS.md`（在库执行正本·多机协作面唯一法典锚）。

1. **gate6 词面普查双通道**（`scripts/gates/gate6_statement_census.py`）：ch1＝语句面（Theorem/Lemma/Definition 系 11 命令句内 `\bProp\b`）＋ch2＝字段/Section 位（Record/Class/Inductive/Context/Variable/Hypothesis 系）＋ch3＝全局假设面（Axiom/Parameter 系·与 gate1 分工：gate6 记账 gate1 拦截）。**基线＝20261026 实测全零**（57 文件/5,373 语句名/0/0/0）——`--gate --baseline scripts/gates/gate6_baseline.json` 闸态＝**红在增量**（存量冻结不追溯·R15；新文件零容忍＝born-clean）。词面仅预筛：载体创新逃逸词表（R1）——语义封堵靠 gate7。
2. **gate7 提取执行（4a 自动化·泄露最终仲裁）**（`scripts/gates/gate7_extract_run.py`）：逐模块单命令 `Separate Extraction <全体语句名>` 直提（**单命令多名全提律**——逐命令多跑只存末命令）→ `.ml`/`.mli` 双面 Obj.magic 分账（=0 目标·存量债走基线·**增量=红=按 Prop 泄露级处置**·S07 落装闸 152 案用户裁口径）＋语句名在卷差分（mangling 候选缺名＝**擦除候选**报告·禁直判违规——三源判读律：词面代理须第三源/probe 复核）。**前置＝build 全绿**（驱动 Require 吃 .vo）；驱动 rc≠0 首查「Cannot extract proposition」指纹＝语句面 Prop 直捕（gate6 词面漏网者的语义显形）。ocamlc 在则编译证（4b·不在则显式记 skipped）。
3. **基线再生成纪律**：`--baseline-out` 只随**同 commit 显式申报**再生——基线行数增量须逐条说明（magic 新位=清偿债入账 or 新增违规禁推）；跨机协作（Mac 侧）改基线同样须 commit 申报。基线文件与闸脚本同仓同波演进。
4. **CI 链位次**：gate6 在 gate4 后 build 前（静态秒级）；gate7 在 build 后 gate5 前（需 .vo·分钟级）；两者 report JSON 随 coqchk-logs artifact 出证。本地复跑＝CI 同参（--gate 模式）+`--text` 人工面。
5. **跨机不破坏律**（20261026 Set 仓六连 cancelled 判例）：concurrency 组 cancel-in-progress＝**每笔 push 连坐在飞 run**——push 前必查 `runs?status=in_progress`；观察档（macOS continue-on-error）绿证＝同僚资产禁毁；Windows 认证 job 标签必须 `[self-hosted, Windows]` 收窄（裸 self-hosted 会被 Mac runner 抢接·Windows 壳路径 macOS 不存在＝gate1 25 秒秒红判例）。

6. **信任缓存到位审计与两向总线（v2.3 补·20261028 用户令「不能总在某个环节频繁冷编」）**：审计法＝拉 win job 日志提三数（seeded N/SKIP 计数/EXIT 计数＋CACHE-BUILD-SUMMARY）——**零泄漏判据＝compiled≤波新增件＋真洗波件**（源改应编非泄漏）。六波实测（#36-#46）：seeded 全量·SKIP 全量·compiled=波增量·**Windows 侧零泄漏**。慢腿真源＝未布通道侧的每波冷编（mac job 35-100 分钟）→**两向总线**（d362f90）：两 job 各三步（sync 对向 artifact fail-open→镜像播种→指纹 SKIP 构建）＋绿后 export/upload——新模块全程只冷编一次·任一侧先编即全网传播。**认证提交纪律＝先本地建缓存后提交**（dispatch/前波 push 抢跑时的冷编属流程次序病·非通道缺陷）。单 job 级 rerun 三墙一竞态与抢窗七步＝卡 E-STAGING-CI-ENVRED-RERUN-PLAYBOOK-20261028。**绿门回写层（20261029·用户令「执行中自动本地信任缓存化」）**：ci_build_live_cached.sh 支持 CACHE_WRITEBACK_DIR——build 全绿才把检出树新编 .vo 回写本地开发树缓存；三护栏=绿门（红编零写）＋同平台天然安全＋era 护栏（dev 树有未提交 tracked 改动=不同纪·跳过防 E949）。效果=每绿 run 落地本地缓存自动追平该 head（Apple push 先触发 CI 的场合新件一次编译即本地缓存化）。**版本一致化三层架构**：认证层（push→CI 在我方 runner 跑）✅｜缓存一致层（绿门回写）✅｜源码一致层（常驻 cw_repo_watch fetch+ff+增量重编·runbook §6.3 设计稿·候令激活）。**落盘即推政策（20261029 用户令）**：已落盘代码仓本地目录的成文内容（如 README 作者表）可顺带推送——噪音件（日志/临时）除外。

## §1·J gate7 假绿判例与 E3/E2 处方（v2.4 20261104 新立——云端 CI #178 gate7 全树普查五件 27 处 magic〔工单标题误计 28·逐件枚举与 CI 实测均 27·justification-20261104 已登记〕 泄露判例·UpAblMetaWindow 落位假绿事故·工单定谳 E3/E2 两处方·gate7 工具两故障处置·拒 rebaseline 冻结）

> 判例经过（20261104 工单定谳）：五件新模块携「born-clean」落位记录入库，云端 CI #178 gate7 全树普查（§1·I 条 2·gate7 提取执行 CI 化）逮住提取面 Obj.magic 共 **27 处**（工单总结行误计 28；逐件 1+6+4+3+13=27，CI artifact gate7_report.json 与本地复跑双证——差额已在 gate7_census_justification-20261104.json 登记）——LW3ETranscendental 1／LW3CountEBound 6／LW3KLegProbe 4／LW3KnzValue 3／UpAblMetaWindow 13。其中 UpAblMetaWindow 当年落位记录竟记 **magic=0**——落位自验与 CI 实测背离＝**落位假绿事故**（账面 born-clean 绿被 CI 第一手实测推翻）。工单裁决＝**拒绝 WF-A 式 rebaseline 冻结**（禁以基线再生成冻结把 27 处追认为合规存量——§1·I 条 3 基线再生成纪律与条款 R4 零豁免铁律照适用），实体修复模块（另一工作流承担）＋本轮逆向修订四面（约束/技能/工具/rocqwash·本节即技能面修订件）。

1. **教训＝提取终判必须第一手（exit 0 不充当能料证）**：落位记录的 magic=0 系落位时点账面、非送审树现势实测——**gate7 提取终判唯一采信＝对本次送审树同参第一手提取实测输出**（.ml/.mli 双面逐位计数在卷）；历史提取凭证不随件继承，「born-clean」落位自述/进程 exit 0/历史单源绿一律不充当提取能料证（红线律 4c「禁以进程 exit 0 充当能用料证」在提取落位面的重申；R4 三源判读律同纲——probe/bare/词面须对现势树合取）。落装成例三断言闸（§3）凡涉提取账一律现势重取。

2. **E3 泄露通道＝泛型接口实例化（工单定谳·LW3 族四件）**：泛型引理参数带抽象类型，提取期逐参转 Obj.magic（抽象类型参无具体载体可落）——判例 LW3ETranscendental（1）/LW3CountEBound（6）/LW3KLegProbe（4）/LW3KnzValue（3），正典坐标＝云端 CI #178 gate7 全树普查账。**处方＝具体载体中间 Definition 特化**：泛型引理禁在提取面裸用——先以具体载体建中间 Definition（抽象参数位以具体载体实例化定形），提取/落装一律消费特化件。

3. **E2 泄露通道＝记录多态字段 exact（工单定谳·UpAblMetaWindow）**：Record 多态字段经 exact 填充、字段载体多态提取转 magic——判例 UpAblMetaWindow（13 处·件源实物 `消融50/UpAblMetaWindow.v`；兼落位假绿反例坐标：落位记录 magic=0 vs CI 实测 13）。**处方＝显式类型标注中间 Definition**：多态字段消费位建显式类型标注中间 Definition（字段型全显式落形），提取/落装消费标注件。

4. **gate7 工具两故障处置（判例 WF-B/WF-C·工具面随本轮逆向修订）**：
   - **驱动解析错（WF-B：S11_TP3B5 驱动 chars 6600-6608 解析错）→ 标识符转义/分批**——问题标识符转义后过驱；多名清单分批过驱（**每批仍单命令多名全提·§1·E 律 1 不破**，批账并集对总）；
   - **超时树杀（WF-C：LW3FamScale 驱动 240s 超时树杀）→ 按名数分级**——提取清单按语句名数分档，大族降单发名数/拆批发射并配足超时档，禁单发超大族撞超时被树杀。

**scope 假绿病（v2.4.1 20261105 新立判例——S06_DiffSamplingGibbs 清洗役实证）**：局部探针只覆盖部分语句名＝申报与实测背离的假绿新形态（同件三份提取产物 0/15/0 打架：局部探针 0 假绿 vs 官方法全名口径 10 真红——S06 申报 15→0 被独立复核员双方法当场证伪，推送被拦）。**四律**：①一切 magic 判定唯一权威口径＝官方法全名普查（gate7 工具全名驱动·驱动覆盖数=statement_scan 全名数逐字报数·局部探针只作参考不得作结论）；②独立复核员强制双方法复测（官方法复跑＋自建独立驱动，两法均绿才 APPROVED）；③推送前 diff 面断言（`git diff --name-only` 恰为目标件集，探针杂物/误改 tracked 一律 restore 禁入提交）；④申报与实测背离＝假绿事故，PR 正文强制披露（PR #4 披露范本）。S06 清洗役终态：官方法口径 15→0（names=335）＋PR #4 云端 CI ALL-GREEN＋主会话亲测 PR head 复证。

**注释四域全英化与规范卡装载律（v2.4.2 20261106 新立——Wave2 首曝 1 行中文漏网判例·存量债 S01 399/DTPT 581/S02 582 行）**：①一切新增/改写注释四域（头注/证明头注/证明中/文档）强制英文＋注释规范卡体例（正本=S系Prop清除战役工单/work_M_set/注释规范卡-M波-20261025.md·Wave2 起 vendored 入 Set 仓 docs/）：两段式头注+五字段（Mission./Dependencies./References./Constructivity./Build.）·证明中注释=小写起句数学理由句·禁战役词面/过程流水/夸饰/中文；②gate4 只扫承认式词面**不扫 CJK**——终判/复核必须加 diff 新增行 CJK 零扫描（`git diff main -- '*.v' | grep '^+' | grep -c '[一-鿿]'`=0）；③涉新文件级头注的落位必须五字段齐备（对齐国际库 rocq-pi-leibniz 体例）；④存量中文注释债=S 系注释国际化专役（逐件清账·不与本波增量验收混算）。

**批席收工回执附件级实测律（v2.4.3 20261107 新立·L13——B03 虚报判例·scope 假绿后第三形态：虚报收工）**：批席收工回执必须附**附件级实测凭据**——逐件 CJK=0 计数＋md5 值实测落附件（禁仅口头断言「已清零/已改毕」）；抽验时点＝**收工即抽**（回执生成时当场抽验，另派独立联络席执行亦可），**禁推前才抽**（判例：i18n 收口联络员推前抽验抓获 B03 批 PAReanchor643.v 1091 行零改动虚报——五 worktree 逐字节同 main、无 stash、tokens 1.78M 异常偏小＝收工时未实测的回执已定型为虚报；实绩账如实修正 136＋1 补做＝137）。与 v2.4.1 scope 假绿（局部探针）、v2.4 申报背离（记录 0 vs 实测 13）合谱＝假绿三形态：局部探针/申报背离/虚报收工——凡回执一律附件级实测＋收工即抽。

**仓库界面零属性令（v2.4.3 20261107 新立·单声部律·20261105 晚增立双方同遵）**：仓库一切界面文本（PR 标题/正文/评论、commit 说明、代码与文档注释、README）统一**单声部**——①禁外部当事人源流词面：凡将决定/指令/文本归于外部人物的指称与源人叙述（中英等义形一律·正典清单见交接包 docs/09 L9 条），裁定性语句统一写「本仓裁定（日期）」；②禁机属源流词面：任何自动化席位/程序属源属性叙述同禁——劳动一律记为仓内常规工程劳动；③main 文书已经 PR #9 清洗对齐，新增文本同遵，命中即改写后入（离线兜底镜像文档可作元说明）。

## §2 段二·信任缓存验证 SOP

**E949 铁律**：任何 .v 触树波（含纯注释/头注/词面修订）=真缓存失效（字节层 .vo 烧录源 digest）→按 **coqdep 闭包**预算重建禁按单件（实证：11 件→62；130→392；16→640；140→610）。闭包>200 分批 ≤80。

**签名移位消费面实扫（R120/G12 判例，20260924 增补）**：B 档纯删/供给件改造移位引理签名时，下游**适配**清单必须**按上游引理名全库 grep 实扫生成**，禁按「谁消费被删假设 H」从分析文书继承——**消费者是引理非假设**；wrapper Definition/Notation 间接消费只有全库文本实扫可逮；文书对账查矛盾、盘面实扫查盲区，两层不可互替（判例：G12_ZPosFam×10 旧形位双层漏网、第三层全景普查捕获——E-STAGING-R120K4 卡）。误报甄别：形似名同实为自有件禁误改；位型重排同构形=Z/正性位消失＋sum_pos 系顶入。与 E949 分工：本条管源适配面（哪些 .v 要改），E949 管重编面（哪些 .vo 要失效重建）。

**双环境差分定位（R119 全绿快照对照法，20260924 增补）**：单环境编译红分不清「件内在病」vs「接口环境病」——用全绿快照（判例：`备份目录\R119`，Live+vo 双树，run #118 云认证绿）作冻结对照环境，双矩阵定谳：快照绿+现势红=件健全红系接口变动（我方适配）；双红=内在病（退回提交方）；双绿=收编零风险。对照对象=**两边错误输出 diff**，产物各落各的树外沙箱（E944 隔离台工艺）。纪律三条：①禁跨环境拷贝 .vo/产物（digest 撕裂源）；②快照只读、代际必须标注（R119 对 R120 是控制组，对后继波不是）；③备份目录按用户点名定向访问，席位任务书须点名授权范围禁漫游（E-STAGING-R120K6 卡）。

**邻居成果包收编 SOP（五步，20260928 增补——禁沿包方自述账直投；v1.5 增列第④步 repo 源树同步）**：邻居/协作方交付的成果包（blob+自述账+vo）落我树前五步走全，引用现有章节不重复展开：
1. **四态账按当波 HEAD 重判**——E-STAGING-VET-账面时效：包账是「包 blob × 当波 HEAD 祖先集」的二元函数，包方自述账冻结于包方落件时点，当波 HEAD 前进后四态账须按我方 HEAD 全量重判，禁直接投账；
2. **机检三闸**——canonical gate1/gate4 本地复扫（公理壳线＋注释卫生，§6·B/§6·C）＋Require 边对账＋order.txt 暗件普查（在册外暗雷形见 §6·D 坑 3；位次倒挂禁尾插/中插方案——E-STAGING-R75P）；
3. **不信任外来 .vo，本地重编**——HV 判例：外来 .vo 一律不信，沙箱试编 → born-in-place 四件套重出绿证（§1 绿判口径，§2 双环境差分可作对照面）；
4. **repo 源树同步**（v1.5 增列，AB21 判例——E-STAGING-ABL28B-LIVESYNC）——新件必须 `ConstructiveWorld_Live` 与 `ConstructiveWorld_vo` 双树同存（gate3 跨树 diff 与 W4 双树提交依赖此）：vo 树编译后字节复制至 Live 树＋逐件 md5/cmp 双树断言＋git status 前后照 delta 恰 N 行断言（复制前逐件 ls 断言目标不存在防覆盖；落位件保持未提交 ?? 态归 W4 白名单相位）；**同步缺口在位期 gate3 报失配属预期瞬态非件病**，补同步后复跑即 PASS；order 物理副本 3 独立＋1 symlink（E717 五视图三物理，AB15/AB17 再证）——md5 对账按独立副本计，symlink 不作独立写目标；
5. **收编执行**——E949 闭包预算定界（本节铁律）→注册面三要素（order.txt/_CoqProject/UpReqIndex）→全树 coqchk `Axioms: <none>`（§6·B 环境级第五证）→白名单逐件 commit（§3）→推送窗（推前闸门四件套）。

**digest 前置失效 SOP**：①失效对象=闭包内 `.vo/.vos/.vok/.glob` 四件套；②**失效前先勘现势**（前任产物 vs 陈旧残留先查 mtime+前任 results——R118R 误删前任 80 个新鲜 .vo 学费 20.7 分钟）；③失效后 0 存留计数留账；册外观察账零触碰但其陈旧 digest 是撕裂源。

**E963 前快照咬合性盲区（20261003 增补——773 判例·E963-增补卡）**：前快照 digest 对表**≠咬合实证**——快照录 digest+mtime 全零漂移≠闭包可载入：**digest 一致性（盘面没变）与咬合性（消费者 vo 烧录依赖 digest 匹配现势依赖 vo）正交两命题**（判例：773 件 3 前查零漂移、补编即撞撕裂墙——深层依赖件 vo 重落未级联重编＝落装前既存树势病，快照法天然不可见）。**处方＝E963 前查增一发闭包载入探针**（廉价 coqtop Require 链一发）或最深层依赖件 born 探针先行；咬合红处置照 E963 撕裂归属判别式（邻席领地→响亮记账禁代编）。

**收口判据**：build.sh 愈合至不动点（EXIT=0+全件 SKIP+零重编，循环收敛非单波）→coqchk_all 全树（shared-closure 单遍；`_*` 下划线守卫必装防杂散探针入闭包；判据=尾行 "Modules were successfully checked"+`COQCHK_ALL_PASS`；49k cst≈8-9 分钟走后台+判活=cst 计数在涨）。

**撕裂处置**：单件 Inconsistent→TORN 定界（coqdep 反向 BFS）→非下划线在册者拓扑序单道重编→复跑；断代 Anomaly→缺登补登先行；双件连投下游 Inconsistent=必然非缺陷（双件同批+级联重编自然闭合）；coqchk 双 -Q 映射歧义→隔离闭包单 -Q 重验（EXIT=0 验旧体=歧义假绿）。repair_tear 已摘除归 coq.yml（mtime 容差被镜像播种打穿）。

## §3 段三·云端认证 SOP

**推前闸门四件套（全✓才推）**：①runner `status:online` ②最新 run `completed` ③该 run head_sha=本地父 commit ④**本地哨兵全套预演（20260926 立律，52b5084 判例：对将推送树实跑 gate1/gate3/gate4 v2.1/gate5 四闸——gate4 计数与预期色不符即停推，禁把云端 CI 当探针烧轮次，E-STAGING-R67 播种镜像语义）**。busy:true 旗标陈旧不构成不推理由。**跨机 CI 操作时机联动（v2.2）**：rerun/cancel/push 前先过 §5 **CI 操作时机律**双探活（本机→github 通道＋对方 runner 域）——网络死窗期禁一切 rerun/push，判据详 §5。

**白名单逐件 add（禁 git add . / -A）**：staged 面零白名单外；.vo 系 gitignore 信任缓存面不 commit（本地全鲜 .vo=CI 播种源）；order 尾插前缀逐行稳定禁重排；order 行自 R115 起带 `#R<轮>-<ID6>` 锚列，**消费者先剥 # 列**（E954 不剥=require_edges=0 失明）。

**push**：单飞；443 flap 直推 5 连墙先例→退避 ≤6 试；连败史不构成加大退避理由；PUSH_CONFIRMED 唯一判据=ls-remote 回读 HEAD==本地 commit。

**落装成例复用制（v2.1 20261023 增补——#C-S10（42d1f0e·run #11）/ #C-S11（e6a3fff·run #12）两落装全链沉淀·后续模块落装照抄即走禁从零铸书）**：模块级落装推送标准作业（runbook 四段，成例=`work_S10_finish/`《C-S10落装runbook》51f20082＋《红域收缩校验单》b7dca08d·换模块即换参数）：
1. **三断言闸**（全过才动树）：换件位=单文件 cp＋cmp＋md5 双记；前置 world-gen 三断言——终件 md5==回执标的／世界九源==树九源（逐件）／Require 面行数咬合；**tag 回滚锚**（`pre-C-Sxx-land`）先于换件（三段回滚面）；
2. **commit 四段形全槽位**：`#C-Sxx: Sxx statement-face Set-carrier completion (wash batch + wave-debt ledger)`——槽位填实·未点名禁发射（预铸制）；
3. **push NETRED 预案**：直推 443 死亡窗红→**钉活 IP 单发**（`git -c http.curloptResolve=github.com:443:<实测活IP> push`·IP 现场实测——判例 140.82.113.3 系判例当时值）→ls-remote 回读==本地 commit 唯一确证；
4. **CI 盯守红域校验单五判据**：C1 本模块 EXIT=0 唯一定谳行（**真编分钟级·秒过=假绿反查**）／C3 下游未洗模块首红红形变换为自身语句债（＝vo 可装载铁证·预期形）／C5 红域 N→N−1 存量计量器收缩／D 级联红预期（未洗模块 "Unable to locate library" 级联·coqchk skip·gate2 连带红均属预期非新伤）／E2 禁降档（硬闸红保持·禁忌 12 照适用）。macOS 观察档 job 注意：GitHub UI 只在步骤级打标，模块级 EXIT 绿标在步骤日志文本内——判读以 build 段逐模块 EXIT 实录为准。
   **yml 卫生两修候裁项**（两落装再犯登记）：Windows 主 job 未钉 `[self-hosted, Windows]`＝被 Mac runner 抢认领白烧（94a940a 教训未移植·两次再犯）；build 后缺 GITHUB_STEP_SUMMARY 逐模块 EXIT 摘要步＝UI 可见性缺口。

**run 盯守**：三点定位（checkout 产物在+Worker 日志在滚+status 推进=在慢非在挂）；判活=checking cst 在涨；判亡四征兆（≤5s+runner_id=0+steps=[]+BlobNotFound=账号封锁读 annotations）；queued>5min+runner=None=入队竞态 cancel+rerun（光等无效）；分层判红（checkout 443=网络窗探针制导 rerun 禁盲发/build 层 repair_tear 计数=自愈证据/coqchk 层单件=撕裂幸存件/**哨兵闸层=先辨存量红 vs 新伤红**——判据=父 commit run 同位同因对照：同=存量红禁动闸转清洗波清偿，异=本波新伤追本波；前置闸夭折的连带红（gate4 夭折→gate2 无 coqchk 日志）不构成下游域指控；处置=清存量自然翻绿，**禁降级黄档换绿——禁忌 12 硬闸红保持铁律**）。通路=gh 不在 PATH→curl+PAT。conclusion 三要素齐收口：run 号+conclusion+`COQCHK_ALL_PASS` 字样实证。

## §4 跨段禁忌总表（十六条，违者即停）

1. **并发编译道数 ≤2**（大件族并存 2 道安全档；R116b 4 路撞墙 613 份日志 152 OOM+142 致命+179 级联；R117 4 道 OOM 64GB 机型空闲 49GB 仍炸——LoadLimit 无感；R118 双道全绿。纯小件波 6 路侥幸窗不可复制）
2. **注释改=缓存失效**（E949；禁按「纯注释零影响」预算）
3. **4 路并行禁**（OOM 墙专条）
4. **假绿五变体族谱——绿判必须四件套**（E355/T11/E742/E779/E-M4/E961/r116br/E952/R118R 批册空读/R74 陈旧证假绿——比红更危险）
5. **冰川件禁早杀**（delta-CPU 双时点采样；大件单飞窗）
6. **双版/双树口径分立**（git 文本态与 .vo 态两本账；Live/vo 逐件对账；Live_X 权威分面；E948 md5 链断正本）
7. **order 尾插禁重排**（锚列剥列消费 E954）
8. **mtime 法无证据力**（仅哨兵触发器非绿证；绿证=魔数+digest+coqchk）
9. **签名移位消费面按引理名全库实扫**（B 档纯删/供给件改造后按「谁消费被删假设」追消费者=漏 wrapper 间接消费；R120 G12_ZPosFam×10 双层漏网判例——适配清单按引理名实扫生成，E-STAGING-R120K4）
10. **静默降级/绿判超配禁——fail loud**（失败要响禁静默降级：降级显式+升级方向、计划数≠实绩数对照响亮、编译失败报错原文、勘误升格；绿判超配判例=R120 S08 落款四关绿而 G4 批清单未含+G3 无声称+日志 0 字节，J 审计红灯——绿判按四件套实证写缺哪关写哪关；R120 工单 §五·B，E-STAGING-R120K5）
11. **公理壳线入库禁**（20260925 增补，R130 零公理微波判例）：新件/换体 Require 面禁携带公理载体 token——黑名单 `Lra/Psatz/Reals/ClassicalDedekindReals/FunctionalExtensionality/Micromega`（传播链：Lra→Rdefinitions→ClassicalDedekindReals 三公理同车；Psatz→RMicromega→Raxioms 同链）；**洁净替代判据（AA6/E951）**：Z 域 Lia／Q 域 Lqa（二者不拉公理），禁 Q 目标用 Lra（必败）；Psatz 手工链五类配方见 E951＋DSNR 七坑。**回潮三连判例**：W1-W3（0921）清零后 R109/R116b/commit 乙三连带回（「身换壳留」＝替换件旧 require 行残留）——gate1 守卫（scripts/gates/gate1_poison_guard.py，vendored）+CI 硬闸（run #127 起）机械拦截。
12. **硬闸红保持铁律——禁降级黄档换绿**（20260925 用户令立律，判例 run 36147359979/36152669096 同位同因）：哨兵硬闸（gate1 毒 token/gate2 Axioms/gate3 跨树/gate4 注释卫生）exit1 咬合期**禁改 continue-on-error/黄档警告/warning-only 换表面绿**——动闸换绿=组织级假绿（假绿族谱第七变体：前六变体是验证面作假，本条防闸面作假）；判红先辨**存量红 vs 新伤红**（父 commit run 同位同因对照：同=存量红禁动闸转清洗波清偿，异=新伤追本波）；**绿唯一合法来源=存量清偿后闸自然退出 exit1**（清洗波逐批落地/rerun 认证），禁任何动闸捷径；前置闸夭折的连带红（gate4 夭折→gate2 无 coqchk 日志）不构成对下游域的指控，判读以域实测为准。宁可红窗持续多波次，不买一次假绿。判例卡 E-STAGING-R135GATE-1。
13. **未编译域外推判词禁（20261003 增补，TLW1088 判例——判词被编译证伪三连 755/771/780）**：目检初判无伤≠编译无伤——编译在先红点成墙，**墙后语句从未被编译器触达，「无伤」实为「未见」**；承接件判词一律降级「目检初判」禁当编译实证消费，未编译域外推文本显式标注（771 :71 体例）；**「续席首发即绿」类预判禁入执行记录**；证伪即勘误升格响亮登记（其时可达性先辨——墙遮蔽位属其时不可达非误判，亦须登记）。与 TLW1086 跨冻结点行首编族律分立合璧（彼管行会炸·此管管判词会假）。
14. **内核慢路 vm_compute 律（20261124 增补，R-1 窗件案毒点#1/#2——33 秒活被磨成 500+ CPU 秒无限·R2 复现实证）**：**计算型谓词**（fix/fold_left＋primeb 逐项消费型）的 `= true` 引理，证明体**一律 `vm_compute. reflexivity.`**——**禁 pose proof+unfold+apply 拆解链**（exact/Qed 转换检查把整列表塞进内核求值器慢路·内核比 vm 慢 10-100×·R2 实证 a=31s/b=175s 合法预算）；变体二＝对 eq_ok 形语句做 run_a 形 unfold+apply——统一器 δ-追 fix 链逐项算（cov_len_a/b 案）。纯命题引理不受此限；语句面零改动换证明体（语句强度不受影响）；消费位拆解合取走 prop 端直取或 leb-unfold 提取（Rule-4 残余票 §五·2 正形）。**诊断配方（~2 分钟/轮）**：①头截断二分（`head -n N` 逐级编译·快错=干净区·timeout=毒区→收窄单命令）②`Locate`/`Print` 问 coqc 名字真身与定义体③最小复现换 vm_compute 验数学健康。**glob 活进程缓冲冻结≠毒点位置**（定位只认二分·勿信 glob 停点）。详卡 exp/kernel-slow-path-unfold-chain-grind-20261124＋exp/coqc-rocqworker-supervisor-sampling-trap-20261124（跨线资产/分析与工单/exp/）。
15. **独立叶律（20261125 增补·用户令三轮——叶子面保持独立／禁薄壳／8 路并发＋温控 v3 包裹；S10 专票实证）**：①**叶子面独立自足**——各叶自带完整 Require 头·叶间依赖仅数学必需且 DAG 无环·**禁任何 Require Export 聚合壳（薄壳）**·消费者直连叶件·模块分解后本体只留非 pin 内容为普通模块（非特权壳）；块级门探针（Require 叶组＋Check 关键名）＝仅验证脚手架非生产件。②**先单 pin 探针定价再进叶**：单 pin >5 分钟＝降窗取样或拆独立小叶·禁全窗 vm_compute 塞一叶死等（实测一叶 7.6KB 磨 3661 CPU 秒——尺寸阈值挡不住单 pin 超长）。③**叶编译 8 分钟上限**：超时＝杀父 coqc 进程对改降窗·禁加帽死等。④**编译闸验叶门探针不验壳**（闸若验壳＝壳依赖未编译叶时必红＝结构性死循环）。⑤**冷编并发 8 路＋每叶 cpu_guard v3 三门包裹**（12 路卡顿史·8 路稳妥档）。⑥诚实边界：总内核工作量不减（每 vm_compute 证书仍被内核查一次·拆分＝90min 大押注换 N 次 3min 小判定＋可并行＋增量闸）。实证：87KB 单体两道编译各磨 90+ 分钟无 .vo→拆壳后 14 叶（1-7KB）全部分钟级落 .vo。详卡 exp/leaf-pin-budget-and-no-shell-20261125。
16. **批处理诊断先于逐发（20261125 增补·S10 专票 S5 首叶 16 发探针红判例）**：`coqc` 遇首错即停——新件含一串互相独立的机械错时逐发编译每轮只暴露下一个错＝O(n) 轮（每轮 ~30s guard 包裹）。处方：新叶 >~40 行或含 ≥3 引理 → 先把探针全文经 `coqtop` 批处理（stdin 喂入·同 cpu_guard v3 包裹同帽）过一遍——**一遍报出每个剩余引理的首个失败 tactic**→一次性修完→再过批处理确认零新错→落正式叶编译。预防：新叶开头 `Local Open Scope nat_scope.`＋数字字面量显式 `(0 : N)`（数域作用域类错占近半）。**「三轮 escalate 帽」正确读法**：只管**同一错误反复修不好**（螺旋信号）；不同错误逐个消灭＝新信息＝健康推进不属螺旋——判据＝同一错误信息出现 ≥2 轮才 escalate；仅语句面/设计层问题（陈述本身打不过·非机械错）单独上报。详卡 exp/batch-diagnose-before-serial-compile-20261125。

## §6·B 公理防线（20260925 增补——R130 零公理微波＋R131 CI 硬闸实战沉淀）

**背景**：三 Stdlib 公理（functional_extensionality_dep＋ClassicalDedekindReals.sig_not_dec/sig_forall_dec）曾 W1-W3（0921）环境级清零，后经替换波三连回潮；R130 微波断根 6 行死 require＋67 件级联重编，commit `dc4846a`（run #126 success）**全树环境归零**——五方独立验证（AX-EXEC/AX-VAL/AX-VERIFY/AX-COMMIT/AX-FINAL，末者 md5 字节级不动点 `568d138e`）。

**三闸工具（vendored `scripts/gates/`，CI 硬闸 run #127 起集成）**：
- **gate1 毒 token 守卫**（gate1_poison_guard.py）：全名匹配＋双句式（`From Stdlib Require` 必扫）＋剥注释；**口径=Livе+vo 双树，CW219_split 第三树候消融波回补**（yml 注释已内嵌）；命中即红禁合流。
- **gate2 Axioms 解析器**（gate2_axioms_parser.py）：coqchk 日志**必带 `-o`** 才有 Axioms 段（无 -o 判 NO_AXIOMS_SECTION exit 2——这不是误报）；块状态机解析，结构性免疫标识符假匹配（`hd_error/nth_error/PadeErrorIntegral` 等名字含 error 的常量族——裸 grep 有 90+ 假阳）。
- **gate3 跨树 diff**：Live vs vo require 行同步检查（防单树 import 暗雷，E957/EB2 族）。

**环境级第五证（G1-G4 之外的公理专属关）**：全树 `coqchk -o` 后 gate2 判 `* Axioms: <none>`＋三公理全名锚 0 命中＝环境归零双证；**CI 已集成**（workflow gate2 步 if:always()，exit 非零红屏；artifact `_chk_*.log` 收编 CONTEXT SUMMARY——控台 tail 尾窗不含 Axioms 行，判读以 artifact 为准）。**第五证配方定版（20261003 增补——794 双卡判例）**：coqchk 配方＝`coqchk -o` **禁带 `-silent`**——`-silent` 语义压制「Modules were successfully checked」尾行（该尾行＝非 silent 路径专属），EXIT=0＋CONTEXT SUMMARY 五段全 `Axioms:<none>` 俱在，gate2 解析器仍判 **LOG_INCOMPLETE(exit 3) 拒判**；已吃 silent 日志的五段 none 只作人工旁证**不得替代 gate2 机械判定**，补发非 silent 重跑须 fail-loud 登记超支（E-STAGING-794-COQCHK-SILENT-TAILSUPPRESS）。

**SW2 全字面铁律（公理战役三次实证升级）**：`env -u COQLIB ROCQLIB` **不充分**（9.1 coqc 静默空转 exit 0 零产物——R121X 幻绿判例）；必须每 shell **全字面双 export** `export COQLIB="C:/Rocq-Platform~9.1~2026.01/lib/coq" ROCQLIB=<同值>`＋**产物存在性/魔数 `436f712100015ff4` 双证**；探针/新件**禁下划线前缀**（同症静默空转）；本机进程树可能继承 9.0 旧 COQLIB（注册表已净、宿主重启即消——全字面 export 永久免疫）。

**休眠水库警示（完备态三态，AX-SWEEP 清册）**：编译面归零 ≠ 全树完备。休眠带毒源（不编译即无害，复制/再生成即复红）：`CW219_split\` 5×Psatz .v＋tools 双生成器（**留生成器=留种子**，退役须 git rm -r 整目录）＋releases/临时数据/attn 工位等域共 439 件（清册=`attn\_taxsweep_全树毒源清册-20260925.md`）；备份域 `D:\备份目录不要轻易检索\` 禁入未测显式列界。**消融波（R130 候 GO）断根 CW219_split 后 gate1 回补第三 --tree**。

**公理回归应急指针**：发现→诊断→断根→验证四段流程＋W1-W3 16 直岛判据＋四类替换配方——全流程手册=`attn\_taxinst_公理回归应急手册-20260925.md`＋新件规程=`attn\_taxinst_公理防线新件规程-20260925.md`（七步入库 checklist C0-C6）。全树毒源清册与差集守卫（order 注册面正推，命名守卫可逃逸）提案=`attn\_taxsweep_全树毒源清册-20260925.md`。

**回潮第四型（20260926 增补，E-STAGING-AXFORENSIC-1 判例）——休眠毒 .vo 代际播种激活**：R130 清源有效后三公理仍复潮——载体是 R109/R111 期落件编译的**毒代 .vo**（休眠于沙箱世界 vos_stage/_tm4r_g2/_p1world），跨批播种按文件名不按 digest，毒代随世界复活。三条防线：①聚合 coqchk 一律以 `* Axioms: <none>` 判绿，**EXIT=0 仅结构核过非绿证**（Axioms 段不参与退出码）；②gate1 源面扫描外增 **.vo 二进制依赖层普查**（黑名单 token 家族串扫描，工具 `attn\_taxforensic_ws\vo_dep_scan.py`，platform 对照组校准——裸 grep 有 glob 假象）；③世界播种来源白名单（认证净主 vo 树或上批 Axioms=none 凭证）＋毒 digest 黑名单（六枚见应急手册第四型节）。处置顺序：vo_dep_scan 锁毒 digest→全域 find 按 md5 白名单外科删（禁整目录硬删）→净源重编消费者闭包→聚合复证。铁律：**同名 vo 即净假设不成立**，一切按 digest 对账。

## §6·C 注释卫生（20260925 增补——国际标准库目标·主支注释纪律；v1.1 清洗规则扩展）

**主支库内禁写三类（权威仓库主支纪律——过程性内容属沙箱/attn 文书，不入主支）**：
1. **过程流水**：席名/席次/战役名/任务书引用/「本席」叙述/ToyR 式横幅——头注与体内均禁；
2. **更新日志/修正记录**：「本轮改动」「修正注记」类历史叙述段块——git history 即日志，库内不重复；
3. **超标头注**：超出五字段标准的冗长头注（标准=模块名+数学使命/依赖清单/对标行/构造性注记/编译配方——`注释规范白皮书-v1.0` §2）。（投递面字段名用英形 Mission/Dependencies/References/Constructivity/Build·gate4 别名待 L1 提案落地·源=官方规范标定书-20261023 §④#8）

**注释卫生覆盖范围（v1.1 扩展——三域全量）**：
①文件头注（A 区首个注释块）；②**证明体内注释**——Proof..Qed 区间内的一切注释（战术注解/前席卡点叙述/修复记录）；③**子结构头注**——Module/Section/Record/Instance 等子结构的头部注释。三域全量清洗，禁只清文件头注。

**工程黑话/工程用语词面族谱（62 禁词之外的零容忍扩展，开放清单以判定原则兜底）**：
- **战役组织族**：席/本席/前席/姊妹席/战役/波次/R\d+ 编号/批次——一切引用项目内部组织的表述；
- **工程隐喻族**：定谳/放电/旗舰/母本/打包/收口/收官/收割/落刀/落位/挂账/回潮/撕裂/哑弹/冰川/幽灵/金丝雀/让道/独占窗/硬闸/断根/枢纽/叶件/桥件/垫片/壳线/载体/供给件/伴生件/旗件/伞件/哨兵/锚定/回写/身换壳留/休眠水库/外道/红温/硬凑/咬合/假绿/假红/秒红/卡死/撞墙/塌缩/沉淀/提炼/收编/融合/承接/接力/接管/尾插/换体/换装/腰斩/亮红/红屏/全绿/咬死；
- **过程叙述族**：日期时间戳/「本轮」「前述」等引用会话史的表述/更正勘误叙述/复验复测记录；
- **口语非正式族**：卡死/炸了/秒红/打错/漏网/翻车/踩坑；
- **英文工程俚语族**：FIXME/XXX/HACK/workaround 类。
**处置映射**：过程叙事→删除；工程黑话→标准术语映射（定谳→已证结论/放电→实例化消解/旗舰→主定理/母本→源文件/探针→检验/收口→完成/挂账→未竟项/撕裂→摘要失配/垫片→适配层/壳线→聚合导入行等）或删除；无法机械映射→改写为标准数学表述。

**判定原则（兜底，凌驾词面清单）**：**注释的唯一受众＝无项目内部上下文的国际数学/形式化读者。凡需了解项目内部组织、战役、席位、会话历史才能理解的注释＝违规。**标准＝读起来像数学家写给数学家的注释。已清洗件按扩展词面二遍复扫（grep 快筛命中即返工）。

**头注五字段标准**（新件入库与换体交付的注释区验收口径，62 禁词映射表同白皮书 §4）：五字段齐备＋禁词零＋无三类禁写；gate4 头注五字段机械化检查提案（对接 AX-GUARD gate4 模板＋扩展词面族谱——gate4_comment_guard.py 已成型于 `attn\_tgate4_ws\`，候集成）。

**注释清洗波工艺**（TCMT→V4-FIX→CMT 三代实战沉淀）：普查工单（covered 宇宙实测构建〔git log 自基线 commit 提取〕→逐件三查〔头注区/体内流水/禁词〕→逐块清单 file:line-range:类型:动作）→逐件手工清洗（**Edit 级 surgical 禁盲 sed**——E946 CRLF/上下文；**只动 `(* *)` 注释区，语句/证明体一字不碰＝零语义红线**，每件 diff 审计 hunk 全落注释区）→逐件 born-in-place 四件套（**注释改=语义零改但 E949 缓存失效真发生**，编译验证不可免）→E949 级联分批（叶件下游 0-11 级联小先行；枢纽件单列候排程禁硬啃）→coqchk -o＋环境哨兵→白名单 commit→CI。**冻结面优先核查**：基座 19 件＋v2 增补 3 件含注释禁触——清洗宇宙构建时先核零冻结命中，命中单列候用户解冻。

**E949 接口**：注释改=缓存失效与闭包预算（§2 铁律）对清洗波全额适用——清洗 N 件的级联=其下游闭包并集，普查工单须逐件标 E949 层级（叶/中/枢纽）供批次分层。

**gate4 判读全谱（20261003 增补三件＋处置指引）**：
- **--file 规程正道（白皮书 v1.4 已载·技能同步）**：gate4 `--tree` 扫描含 `_*` 下划线守卫（探针件被排除出扫描域）——沙箱件恰全 `_` 前缀时**空扫描域误导报文**（「未指定 --file/--tree」FATAL 与中文路径无关，三代席位误诊判例）；守卫域外件注释审校以 **`--file` 显式传入为规程正道**（`check_file` 无下划线守卫，逐件显式传入恒可扫），非权宜替代。
- **存量注释债三面计数对照法（TLW1082）**：gate4 判红归因三面合取——正本 FAIL 计数＝T0 备份面计数（逐件相等）∧ diff 零注释 hunk（改动全落非注释域）⇒ staged 零新伤·FAIL 全系出生即带＝**存量债**；本席禁代清洗（改字节断收口凭据锚＋E949 缓存失效级联＋超预算三重禁），响亮指名移交源交付面（预清洗义务未履方，条款 I 接口）。
- **合成件同源 md5 盲区律（TLW1089）**：gate 系判读效力绑死「**扫描对象＝交付对象**」同源 md5 约束——清洗稿/探针合成件与冻结正本不同构（行位/注释区/节注分布皆异）＝判据面与凭据面脱钩（假绿族谱变体·条款 J 同域）；唯一合法扫描对象＝与交付正本同源 md5 切件，判读行带扫描件/正本双 md5 凭据；盲区识别后正本直扫补账当轮清偿。与 TLW1082 合用构成 gate4 判读全谱（本条对象同源前置→彼条归因三面）。
- **REVIEW 黄档提交面处置指引（审稿人视角候正·派发协议条款 Q 同步）**：gate4 REVIEW 黄档「登记放行」仅限内部审计面——凡该件流入提交面（随稿补充材料/评审可见面），REVIEW 项须按《注释规范白皮书》v1.5 §4 映射改写或在补充材料「已知偏差」节显式披露，禁裸放行。

**提交面两级规则同步（20261003 增补——术语表 §4.5 反向修订·用户裁「不存在豁免」）**：库件注释/注册面文本/随稿补充材料全属**提交面（评审可见，无豁免）**——§6·C 禁词族谱按《注释规范白皮书》v1.5 扩容同步（新增 21 词面：落刀/落盘、台账、回执、工单、席位/席、记账、豁免位/合法居所、史注/照录、候令系、换钉、微波/翻转、收官、战役/词稿、终装/母版、现势/登记册；映射形见白皮书 §4）；内部工程文书（attn 报告/经验卡/本技能）不受限，但其产出物流入提交面时必须完成映射改写（实绩：794/802 席「落刀→修改」库件注释在卷）。锚禁令精细化：具名基建专名（UpReqPaperAnchor/引用锚机制等）保留＋首现定义，泛指改「核验引用」。

**20261006 术语裁定指针（1294 席·用户令「检索即裁据」·四层源联网裁据回灌）**：注释/注册面清洗席遇规范链词面找国际对应词时——**唯一权威源＝白皮书 v1.7 §4（注释轨）＋术语表 §4.0（论文轨）**，逐词判据溯源＝卡 E-STAGING-1294-TERMCORPUS。本日新增裁定速查：引用锚→裁案乙（具名语句引用·fully qualified name／stable identifier·库件专名照录）；支付→完成全部证明义务（discharge (all) proof obligations）；唯一落点→唯一所在（the sole locus of）；sigT 打包→依赖对（dependent pair／packaged as）；率即算法→computational content／proof mining；节导出条件形式→discharged form（Coq 官方 Section mechanism）；显式模量→explicit modulus (of convergence)（Coq stdlib 官方）；柯西见证→witness＋Cauchy approximation（nLab/HoTT）；无前提闭式定理→assumption-free／unconditional；生成元等式→generators and relations；闭包边→closure edge／derived edge、逃逸窗口→escape window（两词检索未见统一标准·首现英文对照保留）；全禁词总表扩容翼族三词面（上翼/下翼/两翼→上界侧/下界侧/两端）。裁据三判：领域标准词直接采／通行惯用形采＋注源／检索未见记「检索未见」保留或候选废。

## §6·D 在册件类手术编译（20260928 增补——X-PI π 直通边实战沉淀）

在册件内新增语句＋全闭包重编的「类手术」作业（区别于一次性新建件）。全工艺见 `演变\经验\docs\在册件类手术编译施工工艺-v1.1-20260928.md`（施工单六要素/源树侦察八项/坑位库 17 条/四关判据/论文侧联动十处）。七发实战坑位速查（详卡 E-STAGING-XPI）：

1. **Section 导出形前提**＝证明体实际使用节变量的传递闭包；coqc 报错形即权威修正案，导出形喂入（既有零前提闭式作实参）一次过。
2. **order.txt 序≠依赖序**：删 vo 后倒挂集中暴露（"Unable to locate library X"）——按实际 Require 图真拓扑序补编（注释剥离嵌套感知），勿信注册序与既有 build 脚本全覆盖。
3. **在册外暗雷**：vo 树存在但 order/_CoqProject 均无名的 .v——被在册件依赖时报 "makes inconsistent assumptions" 撕裂形；**coqchk_all.sh 扫 *.vo 全量，在册外陈旧 vo 咬全树认证**，施工波必盘点拉齐；无 .vo 化石件良性跳过（禁越权手术，列未竟）。
4. **CRLF 双咬**（Windows 惯性）：python 重定向恒 CRLF→bash `read` 尾 
（删除**静默无效**最危险）；MSYS 管道 CRLF 致 grep 全行假命中——管道数据一律 `tr -d '
'`，盘点用 os.listdir 二进制视角。
5. **存量病理归属二分**：提取/编译连阻→逐件探针二分定位毒闭包；定位为既有已认证件（非本波引入）即禁硬啃——三路替代证据闭合（异构靶 EXIT=0＋配料 Obj.magic=0＋Print Assumptions Closed）＋半衰期复测登记（「绕道前先控告复测」）。
6. **fail-loud 全程化**：误删也要响亮登记；温控（cpu_guard/tasklist 查新/60min 看门狗）无豁免轮。
7. **施工成功后论文侧联动**是组成部分（十处清单模式，见 cw-paper-sop §12）——不改则论文与库态失配。
8. **闭包传递层 Require 漏勘（20261003 增补——794 判例 CLOSURE-TRANSLAYER-MISS）**：预备单 grep 侧闭包清单漏**传递层 Require**——主件直层+已知传递层名单逐件播种后，编译在**加载闭包件** vo 时红 `Cannot find library X`（缺件系闭包件自身 Require 直层，现形行号在主件消费行错位一层——报错定位≠缺件位）；闭包清单少递归一层即漏件。处方：①报错三层读（先 grep 被加载件非主件的 Require 面）；②播种兜底＝认证 vo 树全树复制入沙箱世界后剔除目标主件旧 vo/.glob（保 born-in-place 纯度）；③预备单闭包清单降级直层账使用，逐闭包件递归 grep 补传递层。


## §6·E 随稿核验器与计数一致性（v2.5 20261110 新立——论文A §七十六–七十八 沉淀）

随稿面核验器设计＋「N 处／N 项」计数句与区间指针句治理七律（判例正本＝论文A 修订账 §七十六–七十八·`D:/ComplexAnalysis/papers/论文/论文A-中文终版修订账-20261027.md` 文件尾三节）：

1. **核验器不变式设计律**：对活计数器（单调演进的时间计数）禁用精确等式不变式——不变式须取单调边界（下界/严格不等式）或闭窗过滤；快照计数保留为带日期登记，不作活检验定界（判例：CI 面核验器「success=6 且不增加」被 run #23/#25 转绿实际打破·observed 8——修正形「success 严格少于 failure」·failure 单调不减前提下持久稳定）。
2. **文意与实现同闸律**：随稿核验器的实现须与其随稿文档描述逐字对得上，发布前须现跑一次确认文档声称的输出（末行/退出码/项数）属实——正文写「记录窗口内」而实现无窗口过滤＝文意与实现背离（判例：「记录窗口内」句实现无窗口过滤案）。
3. **污染样本稳定性律**：负向测试的固定样本（failure run id 等）可被时间侵蚀——替位须选重跑概率趋零的历史件（迁移期老 failure run）（判例：污染③样本 42610674504 系 run #23 att2·被重跑转绿后样本失效）。
4. **包增员不改计数律（载体穷举新成员）**：凡「N 处制品包／N 项全过」类计数句，包内容变更（增删件/增删包）时须全稿重扫同族计数（判例：第三包 FROZEN-FACE-CHECK 并入后「两处制品包／56 checks」陈旧四载体——CN/EN/cover-letter/partC）。
5. **上限指针随新节同步律**：区间上限指针（「A1–A13」「M2 (a)–(j)」类）须随新节入卷同步——同一事实的两个载体只改一处即成假指针（判例：审计日志节号指引×其 LaTeX 定位注记单侧改案）。
6. **同名近似文件 sha 对表律**：作者侧多版本日志共存时，判定正本以 sha256/md5 对表定谳——尺寸直觉与文件名惯例皆不可靠（判例：`coqchk_frozen91.log` 3,399,064 B vs `_auth.log` 3,399,891 B·差 827 B）。
7. **锚换代措辞形**：「现行认证锚」句式须带全凭证（run 号·attempt·id·完成时戳·步数）＋原锚降历史登记（「原登记锚 X 系旧版工作流 run N（链代）认证面·保留为历史登记」）；换代前 API 一手定谳（conclusion/head_sha/updated_at）＋绿面传递核查（head 差分仅新增件）（判例：run #25〔id 42667436985·att6·head `bf234b76`·18 步全绿·2026-11-09T19:23:49Z〕换代·`e0a93e3`＝旧版 Coq CI run #263〔9.1 链〕降历史登记）。

**约束正本**：`D:/ComplexAnalysis/规范术语/随稿核验器与计数一致性约束-v1.0-20261110.md`（七律全文·正形/禁形＋判例指针）。

## §5 故障判定树

**红**：OOM 字样→降道分层重跑→顽固单道｜三证矛盾→单道复跑｜EXIT=99/空壳→CRLF 批册｜级联形→reverse-closure 剔根复跑｜own-error→剔除留账禁强修｜归属不明（邻居件病还是自身迭代病）→**双环境差分定位**（全绿快照对照矩阵，见 §2）。
**超时/静默**：前台 ~1200s 被杀→后台化｜coqchk 8-9 分钟→后台+cst 判活｜大件静默→delta-CPU 采样让跑。
**假绿**：E890 四连逐项→零产物 EXIT=0=空参吞没 .cmd 通路→批全绿 total=0=空册绝对路径→全 SKIP 内容旧=陈旧证假绿重勘播种面→批 coqtop 无 Error 词面静默死=REPL 假绿律（§1）改 PA-Closed 铁律判读。
**撕裂**：单件 Inconsistent→TORN 定界单道重编｜双件连投下游=必然非缺陷｜断代 Anomaly→补登先行｜双 -Q 歧义→隔离闭包重验。
**停滞**：三点定位排伪→判亡四征兆→入队竞态 cancel+rerun→443 网络窗探针制导→席位停滞 git log 排伪→验尸→接力（执行权在主会话）。
**网络红**（20260928 增补，X-DEMO-CI/R2 双席三判例——详卡 E-STAGING-NETRED）：探针纪律＝判 git 通道生死唯一探针 `git ls-remote` 实测（20s timeout，**单次通过不定谳**——钉 IP 抖动窗可侥幸过一次，稳定复测 ≥2 试再下判）；**api.github.com 活≠git 通道活**（runner 状态/日志/API rerun 全走 api 通道，跨域推及必误判）。分流：①**hosts 死钉**（钉 IP curl 000×复探；gate 全 skipped 非审校红＝环境红判性）→**外科修复**：hosts 备份→钉位改指实测活 IP（curl --resolve 逐个择优，api/assets 他行零动，GitHub520 表双行残留必清桩防解析器择行翻车）→直连 ls-remote 绿→API rerun（同 SHA 零内容零闸改，不违禁降级）——**优于绕行的关键＝runner 侧 checkout 读同一 hosts，改钉后 runner 也脱困**（备份+一行可逆）；②仅本地「只推不拉」场景→`git -c http.curloptResolve=github.com:443:<活IP> <ls-remote|push>` 单次绕行（命令级零系统改动零落盘；救不了 runner 拉取——涉及 runner 拉取必走①）；③非死钉的间歇窗→探针制导重派（E-STAGING-MAIN-CI）。文中 IP 示例系判例当时实测值，IP 随 GitHub 态势变化——处置法恒定、IP 值现场实测。

**★NETRED 配方 v2·分面双钉定谳（20261114 深夜判别矩阵实证·memory 卡 hosts-dns-poison-workaround=正本）**：同账号同晚把历史钉 IP 全量分两面实测——**同一 IP 对 github.com 面与 api.github.com 面健康度完全不同**（140.82.113.6 仅 api 面 200/1.2-2.5s 稳·140.82.114.3 两面皆 000·140.82.116.3 github 面窗口性 200↔000 半小时两变）。「云端畅通」第一功臣＝**api.github.com 钉（20261113 23:03 首次新增）**——钉后 24h 几十次 API 调用零失败（CI 判读/盯收/探针全走 API·API 稳＝体感畅通的大头）；git/web 面仍是窗口制（窗密度上升＋ghproxy 前置兜底·⚠ghproxy 偶发 HTTP 500 非银弹）；schannel TLS 后端＋DNS 污染暂歇＝辅助因子（中置信判读）。**照改五步配方**（触发条件→分面探测→双钉→双验→重钉循环识别）正本在 hosts 卡（含候选池·禁钉 20.x 段·NETRED 重试环互异参数须 `-c 段.键=值` 形）。铁律四条：①**双钉缺一不可**（api 面=判读/盯收主通道·漏钉 api=旧常态闪断手感回归）②分面分开测③20.x 段勿钉④大写 GitHub.com bypass=git 面真值验·API=唯一真值判官。figshare 族同配方适用（20261115 实证：52.30.202.213/52.208.69.252 全灭→DoH 新池逐 IP 探活重钉·**/account/* 浏览器流历史坑=候选须专测该路径**；ndownloader 有独立 DoH 池勿错钉到 api IP）。

**CI 操作时机律（v2.2 20261024 增补——#291 attempt2 网络夭折事故判例）**：跨机 CI 操作（rerun/cancel/push/runner 拉起）前必须**双探活**——①本机→github 通道实测（`git ls-remote` 或 curl 200）②对方 runner 网络域可达性；任一不绿即禁触发。**网络死窗期禁一切 rerun/push**——死窗内触发的 run 全部 job 在 checkout 步 git fetch 夭折（判例：#291 attempt 2 恰撞 github 443 死亡窗，双 job 全灭于 checkout、Build 未跑零内容损，但隔壁 LIVE 已 success 的 job 被连坐覆盖 success→failure＝run 级结论污染；本会话在亲测 fetch 失败后仍触发 rerun＝时机误判·主责认账，attempt 1 历史可查故内容面未失）。补救正道＝网络窗探活确认后 **rerun-failed-jobs**（只重跑失败 job·attempt 3 自愈实证）。与「先诊后炮」同构——**CI 操作域的先诊后炮**。配套坑两条：①在跑 job 的完整日志包 API 拉取=BlobNotFound（job 完才归档）——**步级快照（jobs API steps 字段）是在跑期唯一判读通道**；②用户侧报错先核 attempt 代际（attempt 2 尸体错误可被反复上报·判读以最新 attempt 步级实证为准·SYNC_ARTIFACT 尸体错误两轮甄别成例）。

## §6·E 219 薄壳禁令（20261002 用户令——全树根除）

> **CW_ConstructiveWorld_219 薄壳彻底废除，永久禁止死灰复燃。** 219 内容已废除但壳文件与全树 513 个 Require 行从未清理——每次编译拉 219 回魂，新件拷贝旧 import 模式持续传染。清洗波只清注释不清 Require 行＝结构性盲区。

**禁令**：
1. 新建任何 .v 文件**禁止** `Require Import CW_ConstructiveWorld_219`——无论 219 壳是否在树
2. 编译前 `grep -r "Require Import CW_ConstructiveWorld_219" Live_X/*.v` **必须返回零**——非零即阻断修复
3. 发现 219 Require 残留→立即删除该行＋重编译验证
4. `CW_ConstructiveWorld_219.v/.vo/.glob/.vok/.vos` 五件全部删除
5. 新建件 import 头**从零写**，禁拷贝旧件 import 块（防传染）

## §6 文档关系

白皮书（上位规范 SOP）＞本技能（执行级浓缩）＞经验卡双目录（判例库：正式卡 ConstructiveWorld\演变\经验\cards\+staging 卡 attn\cards\+归档 cards_archive_20260915）；《注释规范白皮书》管注释怎么改，本域管注释改动的缓存失效与闭包预算（E949 接口）；检索索引=卡一级检索入口。新坑流转：先入卡（CICARD-B 式）→上位规范成文候整编（CISOP-WP 式）→技能浓缩（主会话）。


## 条款 R4｜提取产物零 Obj.magic 铁律（20261017 用户令立律·C-S06 先例作废）

用户裁（S07 落装闸 Obj.magic=152 案）：**提取产物（.ml 与 .mli 双面）零 Obj.magic·含存量基座位**——Obj.magic 痕迹＝Prop 痕迹随件入云＝提取物无意义化·**违者按 Prop 泄露级处置**。五细则：①**例外登记册对 Obj.magic 类不适用**（禁豁免随账）——C-S06 落装 Anchors「.mli=0, .ml=15」先例**作废为反面教材**（其账系存量债误标正典）；②存量基座位（如 S01 class 三 pack·152 cast）＝**强制清偿债**（typeclass 载体洗形专用波·候令）·非豁免项·债随真靶 json 交清偿席；③凡销号/落装·提取账户为**前置闸**：Extraction 产物 grep Obj.magic＝0·.ml 与 .mli 双面分账·任一非零即禁推；④语句面 Set 化＋证明体重化（Proposition := S->R 式）合法——但重化结构的**提取载荷必须为真数据**（1624 内窥判据：载荷引被擦 Prop 名或为占位废值即甲机理·须基座重设计）；⑤洗波零回归律扩展：洗波不得引入任何新 Obj.magic 位——**基座既有位被首次盘点出账即入债·非出账即豁免**（首次盘点＝存量显形·非既往合规）。判例链：S07 落装闸 152 案（用户否决豁免·1621R fail-closed 拦截有功）·C-S06 .ml=15（反面）。

**R4 预扫前置律（v2.1 20261023 增补——S10 EOF 后 72 处 magic 意外→S11/S12 前置化零危簇·判例源 `_S10R4清洗回执-20261023`＋`_S12R4预扫-20261023`）**：R4 双面闸**禁到 EOF 才首查**——凡大模块消解/换岸掘进作业（类 S 系战役形态），**开工即对候选工作副本跑「五模式＋词面复核」grep 预扫**（全程非抽样·含未编译域全行·v2.2 四模式扩五模式见段末第五模式条）：
- ①投影面 Let：`Let .* := @.*Mod\.`＋宽口径 `@Mod.` 限定投影；②Class 声明（行首·含属性/修饰前缀形）；③`Section.*Setoid`；④`Context {R : Set}`（及一切 Context 行）；词面复核：已知病源名（如 `RealInterfaceEnhancedMod`/`RealEnhancedReal`）与 `^Module`/`Instance` 声明/`Module Type` 宽口径。
- **命中簇逐簇三判**（危/疑似/无害）：危簇判据＝三缝同现（参数化 Class 应用×Set 值类型字段×@投影 Let 接缝）；无害判据须逐簇给理由禁裸判（合法无害形：Module 限定引理调用/Record `: Set` 自承载/Section Variable 纯语句假设/stdlib Setoid 记法导入——S11/S12 两模块预扫四类无害簇全判例在卷）。
- **危簇出三部曲条件处方草案**（只草案不动刀·刀权在编译席）：①`Context {R : Set}.`＋`Context {RI : <Mod>.<Class> R}.` → `Notation R := Real.`（Section 内参数剥除）②`@<Mod>.<field> R RI` → `@<Mod>.<field> Real <Mod>.<全局实例名>`（S10 判例：投影面 Let RHS 改直通全局形 real_lt/real_le/real_eq 三行·72→0·签名零动级联零）③裸 `<实例名>` → `<Mod>.<实例名>`（REQNOEXPORT 族）。
- **收口前机械复扫一行流**（rerunnable·期望 0·grep 真退出码取证）：`grep -c -E "Let +[A-Za-z_'][^:=]*:= *@ *[A-Za-z_]*Mod\.|^[[:space:]]*Class |Section.*Setoid|Context \{R : Set\}|<病源名>" <正本>`
- **判词域限定**（禁忌 13 照适用）：预扫判词＝**字节层 grep 机械事实**（扫描域含未编译域全行·非「无伤」判词）；「无伤」终审仍＝EOF 编译＋censusFIN＋R4 双面闸。S10 教训：72 magic 全集中尾段 Section（生而带债·非施工引入）——开工预扫即把「EOF 后意外」前移为「开工时已知危簇」；S11/S12 前置预扫实测危簇 0＝前置化零意外实证。
- **预扫第五模式＝裸排序值定义族（v2.2 20261023/24 增补——S12/S15 双例）**：四模式 grep 预扫全零≠R4 无债——**型层递归 Fixpoint／「数据→类型」函数族**在提取期整体擦除为 `type X = __`，词面四模式结构性不可见（S12 判例：第三源 14 位债根因＝第五模式·四模式全零由此解释；S15 簇 N2：`nodup_g` 同型）。判读特征＝提取件 `.ml`/`.mli` 出现 `type <名> = __` 擦除位，而该名在 .v 词面系 Fixpoint/Definition 且返回类型居 Type 层。处方（签名稳定路）＝**Inductive 归纳族换装＋同名透明同义位**（`Inductive <名>_fam …`＋`Definition <名> := <fam 载体投影> …`·census 语句计数零动·S12 处方 6 hunk 成例：A/B 归纳族载体换装＋C=id→(fun r=>r) 定义性等价；S15 预解剖席 micro-repo 预验复用）；**无签名稳定路簇禁硬清**（S12 D 簇零 magic 在册候裁成例）。预扫 grep 补式：`^Fixpoint .*: *[Tt]ype`／返回类型位型构造器族＋对提取件 `= __` 擦除位反查源面。

**R4 三源判读律（v2.2 20261024 增补——probe 0/0 不构成 R4 PASS·三模块实证）**：R4 提取闸判读**必三源合取**——①probe 形（Referenced Extraction 探针）②bare 形（Recursive/Separate Extraction Library 全量直提·.ml/.mli 双面分账）③词面/census 对账——**任一单独源绿不构成 PASS**。机理：probe 形 referenced-only 别名与提取器别名置换构成**结构性盲区**（判例定谳：「probe 形 referenced-only 别名＝不可判擦除盲区→第三源为 R4 必要关」）；**「magic 账≠无债」**——probe/bare 双面 0/0 而词面层 stdlib nat Prop 前提被擦成 `coq_QleT'` 型危簇仍可潜伏（S14 复核席判例：五模式＋magic 词面全零但第三源预跑在 84.8% 截断快照上逮 7 站真危簇·两器共识＝同盲共识·§1·E 律 4 同域）。三次实证链：S10（EOF 后 72 magic 意外＝三源缺失反面教材）→S12（probe 形双面 0·第三源出账 14 位债：10 magic＋4 擦除＋SFMetaRepr）→S14（第三源预跑逮 7 站·EOF 前消解）→S15（probe 0/0 但 bare ml=7 Obj.magic＋1 擦除站·EOF 前预注册兑判）。处方＝五证预配时**第三源预跑必做**（在候选工作副本上直跑 bare 提取·与条款 R4 预扫前置律、五证预配前置制三件合流）。

**R4 基线预注册模式（v2.2 20261024 增补——S15 预解剖席判例）**：候选件存在**存量生而带债**（非施工引入）时，R4 闸的正确姿势＝**EOF 前预跑第三源锁定基线＋预注册三分判读律＋清洗处方前置预铸**，而非 EOF 后惊账：①EOF 前对候选副本跑 bare 提取，magic/擦除位逐位记账为**存量基线**（成例：S15 probe 0/0 但 bare ml=7 Obj.magic＋`type 'group nodup_g = __` 擦除 1 站·全簇归 GRPONoDup InT 族·S15 自有面·17 站批收不动其面）；②基线入链声明「EOF R4 闸预测红·红＝存量基线非施工引入」——**条款 R4 零豁免禁推铁律不变**，但清洗作业前移（S15 成例：8 位债→4 站→2 簇全签名稳定零候裁——簇 N1 三处 `match Hin with end` 空匹配→`inversion Hin`；簇 N2 型层递归 Fixpoint 整体擦除→Inductive 归纳族＋同名透明同义位〔S12 模式〕·micro-repo 沙箱预验「脏基线 7+1 逐字复现→处方版双面 0 magic＋.mli 签名逐字零动铁证」）；③EOF 后四闸验收对照预注册基线（清洗前 7+1→清洗后 0+0·提取件 cmp 字节同一）——**预注册把「EOF 后意外」压缩为「开工时已知危簇」**。与 R4 预扫前置律分工：预扫管词面危簇（grep 层），预注册管提取实证危簇（提取层）·两者并行为 R4 前置双闸。

## 运维坑指向块（20261024 HARDEN 席增补·TL96 判例）

- **①CJK 锚定手术通道律**：bash heredoc 对 CJK 字面与反斜杠不可靠（TL96·本日主会话白皮书标题行三连伤实录）——白皮书/技能/卡等中文锚定手术**一律 Edit 工具**；python 生成器仅限纯 ASCII 码逻辑＋chr() 组装；修前 byte-probe EOL（LF/CRLF 以现态为准）·修后守恒。
- **②cmd 链 PATH 序劫持**：cmd 链中 `find` 被 system32 find.exe 抢位（非 GNU find·行为迥异）——文件/内容枚举用 bash 通配 ls（或 python os.walk）·禁裸 find 走 cmd 链。
- **③.cmd 行尾律**：.cmd 批处理必须 CRLF——LF 行尾致 cmd 解析错误/吞行。详卡 E-STAGING-PIV101（knowledge/cards）。


## §快 · #320 快速 CI 模板与调用形收割律（20261101 用户令·全仓 CI 对齐基线）

- **#320 模板＝全仓 CI 基线**：Main coq.yml（364 行·b4c807f）12min13s SUCCESS（ab5eed8e·对照同量级 11-16h）——四支柱＝W3 内容寻址认证（cw_attest.json＋coqchk_delta_check 增量跳验）＋vo trust cache sync/seed（编译跳验）＋parallel_chk/build（CHK_JOBS=4＋CHK_TREE_COPY=1）＋RAM guard＋五闸。**绿语义不变**（档案记录「内核全验过」轮·信任的是内容哈希等价非跳过验证）。
- **全仓对齐纪律（用户令「所有仓库都用这个 CI 模板」）**：对齐≠覆盖——各仓独有步骤保留·认证提速骨架引入。Set（512 行演化版）＝适配 patch 路线·report-only 形先行·候上游 quiet 窗＋打招呼；π（58 行极简）＝template-lite 低优先；此后一切新仓直接以模板起家。**落岸红线**：候 CI quiet／打招呼收搭车申报／单 commit 单 push／首轮盯收到绿。
- **工具包坐标**：attn/ci_toolkit_20261101/（workflows/coq.yml＋scripts 全套＋gates 九件＋infra cpu_guard＋docs 三卷：README-Mac 应用指南/METHODS 方法论/ALIGNMENT 对齐评估）＋同目录 zip（156,867B·21 件）——Mac 侧同事直接取包应用（五步接入·差异清单在卷）。
- **调用形收割四步法（K12_lo 判例·「本地死而 CI 活」通用）**：①真静窗对照（排除负载/并发·四连击同点＝确定性壁实锤）②调用形勘读（逐字转录已验证可行侧：可执行体/全旗标/-Q/env/cwd/清单源）③逐字复刻（对象换目标闭包·脱离式＋轮候·禁杀禁重发）④三分支判读（GREEN＝调用形勘误结案／同点亦死＝工具链真墙升级申报／异位＝新况带证）。K12_lo 案：r1-r4 四连击→复刻 GREEN·「分档豁免专项」降级「调用形勘误」结案。
- **配套律**：词面计数大小写律（count_match v2·-CaseSensitive·36 假阳性冤案）·守卫输出双取证律（GUARD_EXIT＋Error 词面双证）·journal 同参回放律（换参形破回放）·档案换代律（绿 run 后同款脚本重铸·候效件机制）。

**镜像同步欠账（v2.4 20261104 登记）**：本技能存在第二镜像面 `/Users/apple/Desktop/skills/cw-ci-sop/SKILL.md`（修订前经 cmp 实测与正本字节同一·同为 v2.3 20261026 态）——本轮 v2.4 增补仅落正本（`.agents/skills/cw-ci-sop/SKILL.md`），镜像未动＝欠账在账、同步候令；同步前一切消费以正本为准（禁双写漂移）。

## S 系非正典裁定（20261104 用户裁定·S 系裁定登记员登记条目）

> 裁定经过：20261104 用户最高裁定——基础模块 S01–S15 中存在**两件以上 Prop 泄漏**。本节为该裁定的技能面登记（同裁定约束面条目＝worktree `_wt93_reverse` `CONSTRAINTS.md` §2.2）；**追加条目·版本号不升（仍 v2.4）·镜像面不同步（欠账照上行登记）**。

1. **S 系现状禁充正典/前例/判据**：S01–S15 已知 ≥2 件 Prop 泄漏——S 系现状（含其固有写法、既有载体形态、`S01_BaseRing` 等任何在库形式）一律**禁引用为正典/前例/判据**。既有节内凡以 S 系战役文书或在库形为判例源者（如 §1·H 判例源 `_S10终段问题详析`＋S 炮号判例链、§1·D S01 毒形展品），其 S 系引用自本裁定起只作**过程史/反例展品**引用——凡涉语句面/载体形正典性一律不充判据；本节为追加登记，不改写任何既有节原文。
2. **S 系重头修订＝登记债**：候条件重启；届时**从零重讲**（不基于现状增量）——禁以现状为底做增量翻修冒充重头修订。
3. **改写判据唯一合法来源**（本轮一切语句面改写——`@Id` bool 形＋`QleT'`/`Qle` 桥形）：**第一手控制实验＋非 S 系判例**，二者之外零引用。非 S 系判例正典坐标＝`abl_qpoly_divmod_gen` `qpg_degge1`（Set 承载·`ConstructiveWorld_Live/abl_qpoly_divmod_gen.v:82`）＋`UpReqSymplecticBridge` L304（`QleT'`/`Qle` 桥面·`apply Qle_to_QleT'`）；§1·J E3 处方所引桥形判例即非 S 系判例，继续有效。

## §6·F rocqwash MCP 面自动调用律（**v2.8 20261114 新立**·四果落实实测·用户令「修订到对应技能·让工作流&席位自动自主智能调用」）

**路由触发（席位/工作流遇下列任务自动改用 rocqwash 面·禁手搓等价劳动）**：CI 红判读→`ci_triage`｜仓 CI 事件流/红事件常驻→`sentinel_status`（once 形）或 cw_sentinel `--loop`（常驻形·已活）｜Lean vacuity 骨架→`vacgen_generate`｜基线增减对账→`baselinediff`｜registry 对账→`registry_audit`（CLI 直跑）｜编译堵点→`unclog`（候 targets）｜外部贡献闸→`contrib_intake`。

**契约面锚**：capability_index＝27 件工具契约面（rocqwash clone `D:/ComplexAnalysis/rocqwash`@`5829f6d`·CI #55 绿·MCP 八件已接 user 级 config）。`ROCQWASH_MCP_ALLOW_NET=1` 已设（网络件解锁·net_probe 4/4 up 实证）。

**三坑（实测钉死）**：①sentinel/网络件 `--watch-repo`＝**ORG/REPO 形**（本地路径 rc=2）；②netrc＝`C:/Users/Live/.netrc` **单行 6 列形**（`machine github.com login x password TOKEN`·已落位；两行形不被解析）；③vacgen MCP 参数名＝`input`（非 `--in`）·cw_sentinel `--json`＝取值形（空传即 argparse 红）。

**★v2.9 三捷径正典形态（20261118 用户令钉死·参照炉 run#94=32f0ea6）**：三捷径的**正典判定行**（炉日志三枚，缺一即回潮）——①种子播种：`FURNACE93-SEED: manifest=N seeded_valid=M`＋`seeded (mirror-deleted stale) K .vo`（K≈全树）；②Build 生成失效跳过：**`PBLD_AUTO_BASE=1`（coq93.yml job env 必设·d67b862 起曾缺失→mtime 兜底·其 `-nt` 在 checkout 落盘序下不可靠）**＋`parallel_build: ... skip=Y`（**Y≈total**·X=本波真变更）；③coqchk 档案继承：`PCHK-ATTEST-SKIP: inherited=N sent_to_chk=M`（M=本波新验件数）。**正典量级＝run#94：全炉 19min·Build 97s·skip=1050·coqchk 继承 1049/真验 1**。**种子链闭环**＝新件冷编首验→炉绿后 SEED-RECYCLE 步自动回流（furnace93_seed manifest＋main93 沙箱回灌·20261118 yml 新增步）→下一炉播种覆盖→跳过——**环断＝永久首编循环**（run#107 wave-2 实证）。**回潮检测一刀**：炉日志三判定行＋关键账本（manifest/档案/白皮书）计数断言。详：白皮书 v1.2 §1（docs/ci-ops-whitepaper-universal.md·库内正本）＋卡 ci-attest-archive-regression-20261117。

**果实四件（20261114 落实）**：①余 376 件铸造腿＝vacgen sweep **105s 全绿零模型**（sweep_cast.py 在 `_oaifull_20261113/`·skip-if-exists 可断点重跑）②sentinel loop 常驻（600s/轮·events JSONL＋state 幂等）③registry_audit Main 实跑＝**1335 病灶**（dup 36/anchors 1113/orphans 92〔u5c_zeta2/zeta3 γ 族＋planb4 面未注册〕·fix-plan 存 `_tokensave_20261114/`·执行器 v39 缺=补全候裁）④unclog 候 targets（堵点现身即用）。

## §6·G CI 全绿修复波新律（**v2.9 20261117 新立**·run 43922602217 连环案沉淀·用户令「生成经验卡·修订技能·修订白皮书」）

1. **环境在场性键分支两面验证律（白皮书 R12）**：report/refuse 分支禁写在依赖缺席探测闸内（clean-mode 案：runner PATH 加工具链→ROCWASH_CLEAN 被无视真编译 rc0）——正形=契约检查放闸上（clean 恒报告 rc1 永不执行）＋落地前两面各验（PATH stub 模拟在场面）＋断言 rc 的向量环境感知（断不变量非单环境 rc）＋测试文档串 machine-independent 逐向量成立。诊断配方=`_runner_loop.log` 时间线＋PATH stub 旧 blob 复现。
2. **`not our ref` 先 compare 后判词律（R6(c) 精化）**：rocqwash 桥落点=开发树本体（insteadOf→file:///开发树·树滞后一件即复现）——判读序=compare API 验祖先在前（behind=0=非孤儿·rebase 落岸非 force-push 案）·修复=席面大写 GitHub fetch+ff→rerun-failed-jobs。
3. **容量饥饿面转 advisory 律（路由冗余 e864a87）**：jam 面出阻塞矩阵→concurrency group cancel-in-progress（新推顶旧排队）→独立 advisory 工作流（continue-on-error·fetch-depth 0）。
4. **API 勘判四判例**：head_sha 查询须全量 40 位 SHA（短 SHA 静默假空两犯）｜run_number≠run_id｜双引号 message 含 `${{ }}` 必炸→`commit -F` 文件形｜`git -c` 须在子命令前。
5. **watch 工作流只读分诊分工律**：工作流=盯收官+分诊（只读不修·修复留主会话）；fan-out 席名须逐件（`` agent(`席-${item}`) ``防 DuplicateActorName）；用户令并发帽=max_concurrency。
6. **指针**：白皮书正典=仓 `docs/ci-whitepaper-recursive-era-v1-20261116.md` R12 节+案卷；机读=`docs/ci-triage-table.json` R12 行；跨线卡=`exp/ci-green-repair-wave-lessons-20261117`。

## EN summary

One SOP covers the whole CI certification flow for ConstructiveWorld Coq repositories. Six acceptance items are criteria-first, and a thermal-guard wrapper wraps every compile against machine overheating. Three standard work modes cover local direct compile, trusted-cache verification, and cloud CI. A fixed four-piece pass verdict, a REPL spurious-pass rule, and a fault tree for every non-pass outcome complete the flow.
