# Personal Library 历史 ZIP 内容审计

**审计日期：** 2026-12-15  
**审计范围：** Personal Library 中 11 个 FDE 历史 ZIP。原始文件只读 materialize 到临时目录，未修改 Library 原件。

## 审计结果

11 个 ZIP 全部完成内容层检查，不再停留在文件名或包级哈希判断：

- 原始 ZIP SHA-256：11/11 与 library-package-audit.json 一致。
- ZIP CRC：11/11 通过。
- 归档成员：613 个，解压后 57,569,134 字节。
- 绝对路径、目录穿越、符号链接、重复成员路径：均为 0。
- 检查内容包括 README、案例正文、复现说明、测试日志、浏览器证据、视觉审查、许可文件、Skills 与本地资源引用。
- 本次没有执行这些历史包的应用，也没有把包内旧测试记录冒充本次重新执行结果。

逐包 File ID、ZIP SHA-256、成员数、许可、质量类别和选择决策见 docs/audit/library-package-audit.json。

## 逐包裁决

| 历史包 | 成员 | 裁决 | 可复用内容 | 必须保留的边界 |
|---|---:|---|---|---|
| 三维 CAD 标准件库 | 139 | candidate | 三维几何、尺寸约束、交接快照、异步请求过期保护、真实浏览器证据 | 91/100 是候选视觉记录；文章一致性报告为作者自审；G9 未签收；仅 3 个教学规格，不是 STEP/可制造实体 |
| TikTok 达人建联与履约提醒 | 114 | candidate | 确定性匹配、两窗口冲突、幂等推进、移动端原生分支、项目叙事 | 500 位合成候选；G8 为执行自检；独立试读只支持提交人类 G9；无 G9/G10 签收或平台接入 |
| 制造经验传承知识库 | 63 | candidate | React/FastAPI/SQLite、BM25/TF-IDF、知识卡审核、词表治理、反馈闭环 | 30/30 后端测试、12 张 Chromium 截图和 240 条合成问句均为历史记录；无独立编辑/工艺专家签收或生产接入 |
| 城市规划选址动效包 | 105 | visual/skill reference | 7 个本地动效 Skill、11 项 Skills 发现记录、固定上游版本、分镜与动效表达 | OSM/ODbL 署名；iart Skill 文本 MIT；Remotion 官方 Skill 未随包再分发；GSAP 3.15 有独立 Standard License；不作为选址业务产品 |
| 外贸单证智能审查 | 26 | candidate | 稳定行号匹配、单位归一、差异定位、确定性规则与导出 | 9 项规则测试为历史记录；输入是结构化合成单据；无 OCR、通关系统、真实合规结论或独立签收 |
| 建筑消防施工图复核 | 14 | negative case | 缺资料阻断、几何抽样边界反例、禁用施工发布 | 案例首图引用包内不存在的 screenshots/telecom-01-impact.png；旧稿“100% 合规”仅为合成测试结果，不可作为工程结论 |
| 电信网络分析 Agent | 24 | candidate | 只读查询计划、拒绝未知/多站点歧义、Python/Chromium parity | 8,400 条固定种子虚构记录；9 组 parity 与四种视口是历史证据；无生产网络、真实用户影响或根因证明 |
| 诉讼案件时间线重建 | 28 | candidate | 相对日期区间、原文锚点、来源行号、撤销备注与事件追溯 | 20 份合成卷宗、557 条事件；8 项测试为历史记录；不提供真实法律判断、时效建议、OCR 或 LLM |
| 非标制造智能报价 | 66 | candidate with evidence warning | 规则成本、报价版本、人工复核、候选模型隔离 | 教学说明称数据为合成/教学录入，但 quote-browser.json 的 RFQ/Quote 均标记 is_simulated:false；在字段语义统一前不得作为真实报价证据 |
| PCB 三维检修图谱 | 27 | candidate visual reference | Three.js 三维板卡、测试点定位、复测待复核/退回/批准闭环 | 13 项 Chromium 检查为历史记录；CTRL-24 为教学仿真板卡，不接真实仪表或生产数据库；浏览器角色切换不是身份鉴权 |
| P1-1B 专业科研对象 Renderer 任务包 | 7 | blocked task brief | 专业对象 Renderer 与 Figure Family 的问题定义、视觉失败参考 | 只有任务书和 6 张图片，没有 Renderer/Planner 源码或可执行引擎；原任务明确禁止进入正式生产或晋升 Gold |

## 关键负面经验

### 1. 消防案例的图片路径不能通过“看起来有截图”验收

source/reader/case-study.md 引用 ../../screenshots/telecom-01-impact.png。该路径解析到 ZIP 根目录的 screenshots/telecom-01-impact.png，但文件不存在。包内实际文件为 fire-01-edge.png、fire-02-handoff.png、fire-03-classification.png 和 fire-04-mobile.png。

因此，必须验证文章引用的具体文件路径，而不是只确认压缩包里存在若干 PNG。

### 2. 非标报价的模拟数据字段语义不一致

本次交付说明.md 声明包内数据为合成或教学录入；verification/quote-browser.json 中 original、revised、original_rfq、revised_rfq 的 is_simulated 都为 false。其中 RFQ 的 source 分别为 user_input 与 revised_from。这说明“由操作者手工录入”与“数据是否真实”被压缩成一个布尔字段，字段语义不足以支撑文章声明。

此外，补充文档 docs/FDE_非标制造智能报价引擎.md 引用了包内不存在的多张经营截图；主读者稿使用的 screenshots/quote-01 至 quote-04 则存在。不能把旧补充文档的引用状态误判为主文章证据状态。

### 3. 任务书不是已交付的专业能力

P1-1B ZIP 只有一份约 40 KB 的整改任务书和六张图片，没有 Renderer 源码、Figure Family Planner、布局引擎、可执行 CLI、测试或真实渲染输出。任务书自身明确要求只允许评审区候选，不得进入正式生产或晋升 Gold。

## Skills 与许可边界

城市规划动效包包含 7 个本地 Skill：

- 60fps-animation
- accessible-animation
- animated-infographic
- explainer-video
- gsap-web
- motion-art-direction
- svg-animation

包内记录了 3 个上游仓库的固定 Commit；全新 Codex app-server 的历史发现记录为 11 项注册、0 错误。7 个本地 Skill 文本由包内许可说明归入 iart.ai MIT Skill；Remotion 官方 Skills 只记录上游来源，不随包分发；GSAP 3.15.0 适用独立 Standard License；OSM 数据及派生物按 ODbL 1.0 保留署名。

**裁决：** 7 个 Skill 仅登记为候选能力，不自动激活；不复制 Remotion 官方 Skill 文档；不把 GSAP 的 Skill 文本许可等同于 GSAP 运行时许可。

## 迁移决定

1. 不将 11 个 ZIP 整包复制到新仓库。原件保留在 Personal Library，包级哈希和内容裁决进入新仓库。
2. GitHub 迁移分支已有 153 条经过审计的参考资产；Library 包中没有任何一个可被直接认定为 Gold 的完整案例。
3. CAD、TikTok、制造知识库、外贸、Telecom、诉讼时间线和 PCB 均保留为 candidate；不能继承历史自审分数或测试记录为当前签收。
4. 消防缺图、报价模拟字段、P1-1B 任务书未交付实现，分别沉淀为负面案例。
5. 动效 Skills 作为候选索引保留；正式 Skill Registry 和激活策略等待 Factory V1.0 设计基线。
6. 未经逐文件许可、来源、内容和目标路径核验，不从 ZIP 中继续抽取代码、图片或第三方资料。

**本次完成的是 11 个 Library 包的内容审计与迁移裁决，不声称 11 个 ZIP 的全部内部文件已经物理迁移。**
