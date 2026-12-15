# 历史资产分类清单

本清单区分“资产存在”“来源已核验”“质量已评审”“允许迁移”四种状态。文件名或 PR 描述不构成质量结论。

## 1. 旧 Harness 核心资产

来源：[fde-case-harness main](https://github.com/yy3413230124-cell/fde-case-harness/tree/main)，Commit 107f47ece694fbdfbf925c4898046b2bbb89bd43。

| 资产类别 | 数量 / 内容 | 审计判断 |
|---|---|---|
| 产品需求与架构 | docs/product/prd-v1.0.md、docs/architecture/overall-architecture.md | 旧 Harness 设计，不是当前声明的 Case Factory V1.0 基线 |
| 数据 Schema | 12 个 | 可作历史数据模型参考；不可直接继承 |
| Skills | 21 个 | 具备统一格式；需逐项映射到新六阶段后才能成为活动 Skill |
| 默认 Workflow | 20 个任务、S0–S11 共 12 个阶段 | 与新系统六阶段要求冲突，不迁移为默认生产流程 |
| 质量门禁 | G0–G10 | 有价值的历史门禁经验；不可直接照搬编号与全套流程 |
| 视觉决策 | ADR-009、010、011 | 视觉无叠加注释、先做再迭代、响应式而非固定 3:4，原则继续有效 |
| 文章决策 | ADR-013 | 文章作为主要交付物，原则继续有效 |
| 失败复盘 | visual-acceptance-bypass-rca.md、vehicle-review-v0-strict-visual-audit.md | 负面案例，必须保留其根因与失败证据 |

## 2. 可复用但未合并的工程候选

来源：[fde-case-harness PR #20–#22](https://github.com/yy3413230124-cell/fde-case-harness/pulls)。

- scripts/continuity.py：SHA-256、原子写入、Writer 锁、状态校验、恢复卡片。
- scripts/case_inspect.py：只读检查、GitHub PR/Commit 对照、交付包比较。
- scripts/case_jobs.py：输入摘要、请求幂等、分支移动保护、检查点发布。
- scripts/harness_cli.py：init/status/start/finish/resume/rework/refresh/inspect/next 等命令。

这些代码有真实 CI 记录，但仍绑定旧 Harness 的目录、Schema 和 12 阶段流程。当前 CLI 没有完整的 Finding 新增/解决命令。应提取经过验证的原语，不整体复制 700+ 行 CLI 或整套工作流。

## 3. 教学案例与视觉基准

| 来源 | 资产 | 可复用价值 | 当前状态 |
|---|---|---|---|
| [Portfolio PR #4](https://github.com/yy3413230124-cell/fde-case-portfolio/pull/4) | 城市规划选址文章、逐图策划、SVG、PDF 页面预览、provenance、reader-check | 地图表达、逐图策划、编辑型图文布局 | 候选基准；PR 未合并 |
| [Portfolio PR #4](https://github.com/yy3413230124-cell/fde-case-portfolio/pull/4) | 工厂三维产线文章、逐图策划、SVG、PDF 页面预览、proof | 工业三维表达、交班流程、状态与证据呈现 | 候选基准；PR 未合并 |
| [Portfolio backup/export](https://github.com/yy3413230124-cell/fde-case-portfolio/tree/backup/export-20261215) | 跨境物流智能装车文章、复现说明、HTML 工作台、Node 规则引擎、来源页记录 | 业务故事、确定性算法、可复现原型 | 候选；文章含非便携 visualize: 引用 |
| [Vehicle V5.1 R2](https://github.com/yy3413230124-cell/fde-vehicle-review/tree/acceptance/v5.1-r2) | G9 报告、G10 运行报告、真实 Chromium 桌面/移动截图 | 真实产品界面、版本级验收、跨设备验证 | 工程与 UI 正向参考；文章写法不直接采纳 |
| [Vehicle V5.2](https://github.com/yy3413230124-cell/fde-vehicle-review/tree/work/v5.2-fde-article-20261212) | 文章策划、FDE 能力证据矩阵、G9/G10 门禁矩阵、独立视觉预审、文章一致性报告 | 文章策划、能力证据映射、候选与签收分离 | 未发布候选；G9/G10 BLOCKED |

## 4. Library 案例包 SHA-256 清单

以下 SHA-256 是对原始 ZIP 字节计算的包级哈希；ZIP 完整性检查均可正常读取。原件仍保留在用户 Library，本轮未把整包复制到新仓库。

| Library 资产 | File ID | 大小 | SHA-256 | 审计定位 |
|---|---|---:|---|---|
| 三维 CAD 标准件库 FDE 工程与验证候选 | file_000000006e6081fb9ee078a374c126cc | 6,626,015 B | cc604759eda85c6f65f6d5cfb6b2a98c97c56b54857004ce6e47845da3a74f77 | 三维交互与工程证据候选；无正式 G9/G10 |
| TikTok 达人建联匹配与履约提醒 | file_00000000eccc81f5914eb1db16a167b4 | 6,243,262 B | 38558263b5b34dfcac075edd493767179febe6ce4334b76255cbad3a4c2a1a51 | 叙事与迭代参考；合成数据、无运行时 LLM |
| 制造经验传承知识库 | file_0000000048ec81f588405c4a556c729c | 3,715,764 B | 37fb9fbcf1efecf57b30335b6a07d9f9dc441913ddf06a8adb0ba151e8ae0991 | 文章与检索工程参考；30 项后端测试、合成数据 |
| 城市规划选址 FDE 动效源码与验收 | file_00000000c7a081f5a4f4f01cbc483006 | 10,063,402 B | 7a631087648cbf19bdf1e9d70345c977bbb09c23073a293665bde7976791ca07 | 动效/动画 Skills 参考；11 项外部 Skills 有锁定与许可记录 |
| 外贸单证智能审查 | file_000000000df881fbaa3fc4dfb78bea8a | 1,181,934 B | fd521ce46989a01f6eb035edeeac53222567296c0e40e6e38bd66b1d265c0d15 | 确定性规则引擎参考；9 项规则测试 |
| 建筑消防施工图复核 | file_000000009a3481f5aca920c99f043cff | 2,040,781 B | 737745d3edb2d89a9a7b35ea9bf54bf22fc9f87d3f5d5e42e2abe8745ffe39f5 | 证据不足的候选；不提升为正向样板 |
| 电信网络分析 Agent | file_0000000053c081f59baf8b0daca28c56 | 2,093,026 B | 0c70d0e9e6d0a096d6a2ad273f8c98975dce92def4b39891fc78aba8d6341acb | 需要补足独立评审和证据链 |
| 诉讼案件时间线重建 | file_00000000292c81f5820bec9a440f9f51 | 1,284,656 B | 0604d268fcc09a92e379b5637d016abaf3634f22d304a34fce8d6be134cf3faf | 时间线/事件模型参考；合成数据、8 项测试 |
| 非标制造智能报价 | file_00000000bb4081f59a03b3b4cf6f58a7 | 3,514,617 B | 1e2d895c1d702862ca29b6a4c69fdb41f6a5f2c1801c693b78cd1fa3571bec1e | 原始资料与新工程混合，需逐文件核验 |
| PCB 三维检修图谱 | file_00000000480881f5ae4837b560f7ab9b | 3,299,658 B | 8f82d4b1aede23d3bbc12ba56401da423204a2c09a427cae8d6f6b281fc4beaa | 3D 专业对象参考；模拟板卡、13 项检查 |
| P1-1B 专业科研对象 Renderer 任务包 | file_00000000dff881f8b184c1ff3faa0065 | 384,304 B | 50a698a86d102315522995a5477d5cc94585b6de9d7206a69653e858a7d8e8de | 视觉引擎候选任务包，不是已通过的生产能力 |

## 5. 独立视觉引擎资料

Library 中的 Infographic Design Harness / Style Harness 属于独立科研绘图工程，不是 Case Factory 本体。

- P0-2 任务状态为 FORMAL_RENDER_BLOCKED。
- P1-1B-R2 仅有隔离评审，不代表正式生产通过。
- V2.5 多张图被拒；V2.4 feedforward-network 图被记录为该工程的 Gold，但该 Gold 只适用于科研网络结构图，不是通用案例配图模板。
- 不迁移整个大型 Harness ZIP，不把被拒图作为正向视觉参考。


## 6. 首批实际迁移（2026-12-15）

从 `fde-case-harness` 固定来源 Commit `107f47ece694fbdfbf925c4898046b2bbb89bd43` 选择性复制 6 项纯文本资产。迁移目标位于新仓库 `references/`，没有复制旧 Harness 的活动规则或执行代码。

| 资产 | 类别 | 迁移位置 | 使用边界 |
|---|---|---|---|
| ADR-009 视觉优先与零附加标注 | positive-reference | `references/legacy-decisions/` | 历史决策参考；待 V1.0 基线正式吸收，不直接成为活动规范 |
| ADR-010 视觉迭代闭环 | positive-reference | `references/legacy-decisions/` | 先 V0 实际查看，再迭代重渲染；历史记录原文保留 |
| ADR-011 响应式布局 | positive-reference | `references/legacy-decisions/` | 产品界面不强制 3:4；宣传图比例另行处理 |
| ADR-013 文章为主要读者交付物 | positive-reference | `references/legacy-decisions/` | 文章中心原则参考；不替代新系统完整 PRD |
| 视觉验收绕过 RCA | negative-case | `references/negative-cases/` | 工程 PASS 不等于产品/视觉 PASS |
| 车辆审核 V0 严格视觉失败记录 | negative-case | `references/negative-cases/` | 保留 55/100 失败、P0 问题与 G7 阻塞的原始记录 |

每个文件的来源 Commit、原路径、Git blob SHA、SHA-256、字节数、目标路径、许可状态与迁移 Commit 见 `docs/audit/asset-manifest.json`。6/6 文件的源/目标 Git blob SHA、SHA-256、字节数和解码内容均已复验一致。


## 7. 跨境物流智能装车候选案例（2026-12-15）

来源：[fde-case-portfolio backup/export-20261215](https://github.com/yy3413230124-cell/fde-case-portfolio/tree/backup/export-20261215)，Commit `c6b34d98e9794c17460aeb7cc82db11dbcee8666`。

本次迁移 11 项资产：原始恢复包说明、文章离线版、原始 Markdown、复现说明、原始 Space 来源与附件清单、主工作台 HTML、4 个子可视化 HTML、Node.js 单文件工程。完整来源与目标哈希见 `docs/audit/asset-manifest.json`，批次为 `2026-12-15-002`。

**保留为 candidate，不升级为 Gold。** 该案例有可复用的确定性装箱算法、三维交互、自然语言约束提取、原句回溯、未知条件拦截和复现实验说明；但当前迁移证据仍有边界：

- 文章内含原 ChatGPT Space 的 `visualize:` 附件引用，当前 GitHub 导出尚未把这些引用全部转换成可移植资源。
- 源复现说明记录 35 项检查和 20 批合成订单回测；本次迁移只完成文件哈希复验，没有重新运行工程。
- 无真实车队现场试验、真实模型端点准确率/时延/成本测量或生产部署证据。
- 几何装箱通过不代表实际装车许可；重量、轴荷、包装承压、固定方式、门洞和装卸设备净空仍需现场核验。
- 来源导出没有明确的再分发许可，本次仅在仓库所有者授权下作内部迁移，不代表可对外分发。

该候选可用于算法、交互、工程复现和文章叙事研究，不得把合成数据结果写成真实业务收益。


## 8. Work 教学样板与视觉基准（2026-12-15）

来源：Portfolio PR #4 的 Draft 分支 `work-teaching-benchmarks`，Commit `b53310434ca0d75461b51c1b79a12b9ff3ce1e66`。迁移 41 项资产，包含两篇案例文章、写作方法、编辑标准、逐图策划、实验脚本、证据 JSON、原始来源记录、5 张 SVG 专业解释图、13 张 PDF 页面预览和冷启动试验记录。

**样板状态：candidate，不是 Gold。** 原文章仍引用未迁移的 `shots/`、`rendered/` 图片；JPEG 是 PDF 页面预览而非浏览器原始截图；源 PR 仍为 Draft，源证明文件没有在本次迁移中重新执行。

### 来源完整性复核

`city/provenance.json` 与 `factory/provenance.json` 中共 34 条 `fileSha256` 声明，经按当前 Git blob 原始字节重新计算后：

- 声明匹配：34/34。
- 声明不匹配：0/34。
- 源文件和迁移目标的 Git blob SHA、重算 SHA-256、字节数仍全部一致。

因此，**源 provenance 声明与当前文件一致，迁移完整性也通过独立复验**。原始 provenance 文件按原文保留；实际 SHA-256 同时登记在 `docs/audit/asset-manifest.json` 和 `docs/audit/provenance-integrity-report.json`。不回写旧文件，避免改变历史来源。

### 复用边界

- `METHOD.md`、`guide/editorial.md` 和 `guide/figure-plan.md` 可作为文章叙事、读者问题和图文策划的参考，不直接升格为 V1.0 活动规范。
- 城市案例含 OSM/ODbL 数据，许可和署名边界见 `city/kit/data/LICENSE.md`。
- 城市样板的 P-13 生态/文保标签不一致已在图文策划中记录，不能作为无缺陷 Gold。
- 工厂样板的 180 种组合、12 个边界案例和 45/21 结果属于源项目记录；本次迁移未重新执行。
- `pilot/COLD-START-RESULT.md` 明确记录冷启动样板未通过 G7、G8–G10；作为负面案例保留，不得写成成功交付。


## 9. 旧 FDE Case Harness 产品与架构设计（2026-12-15）

从 `fde-case-harness main@107f47ece694fbdfbf925c4898046b2bbb89bd43` 迁移 5 项历史设计文件：旧 Harness PRD、总体架构、2+N 仓库治理提案、Greenfield 试生产基线和 ADR-012。

这些文件与新 Factory 设计存在可复用原则（本地优先、Agent 无关、主 Agent、按需 Skills、文章中心、证据驱动），但它们的产品身份是 FDE Case Harness，阶段、状态目录、任务 DAG、门禁、Schema 和仓库治理合同属于旧产品。

- PRD 与总体架构作为历史参考保留。
- 多项目治理文档和 ADR-012 明确为 PROPOSED，不作为已批准决策。
- 这些文件不构成新《FDE Case Factory 产品需求与系统总体设计 V1.0》的原件。
- 迁移 SHA-256 与源/目标 Git blob SHA 记录在资产清单中；源仓库保持不变。


## 10. 旧 Harness Skills（2026-12-15）

从旧 Harness 固定 Commit `107f47ece694fbdfbf925c4898046b2bbb89bd43` 迁移 25 项资产：21 个本地 `SKILL.md`、注册表、Skill 使用说明、外部 Skill 来源说明和来源清单。

审计结论见 `docs/audit/skills-inventory.md`：

- 21 个本地 Skills：19 个旧注册表 P0、2 个 P1。
- 15 个外部 Skill 来源：已记录来源，不代表已安装；Figma 类来源依赖 Host 和工具连接。
- `codex-visual-skills-runbook.md` 记录 20 个本地 Skills，与同一来源 Commit 的 registry 21 个不一致。
- 高价值能力包括文章双阶段生产、真实浏览器证据、V0→视觉诊断→源文件修改→重渲染、专业图示半自动化、素材许可管理和独立质量审查。
- 所有旧 Skill 路径、Schema、G0–G10、旧 Rubric、优先级和依赖图均不自动成为新 Factory 合同。

**状态：** 21/21 已物理迁移并哈希复验；新 Factory 活动 Skills 注册表仍未建立。不得直接把旧 Skills 全部激活或默认加载。

## 11. 旧 Harness 规范与操作手册（2026-12-15）

从旧 Harness 固定 Commit 迁移 7 项资产：真实性政策、执行政策、安全政策、全局历史制作规范、ADR-008、视觉 Skills 操作手册和 Greenfield Runner quickstart。

可复用原则包括：最小权限、不可信输入、真实执行记录、失败可恢复、真实性/合成数据区分、Claim→Evidence、文章叙事和视觉零附加标注。旧 Task/Run 状态、20-task DAG、旧 CLI 路径、G0–G10 和旧 Rubric 仅保留为历史参考。

迁移后发现并登记的历史漂移：旧视觉 runbook 声称 20 个本地 Skills，而 registry 实际为 21 个。相关文件未被静默修订。


## 12. 车辆材料审核 V5.1 / V5.2 版本化参考（2026-12-15）

来源仓库：`fde-vehicle-review`。本批迁移 41 项资产，严格分成两套版本：

### V5.1 R2 G9

- 来源分支 `acceptance/v5.1-r2`，Commit `a29726a8a17dd3bf337d2a5c7cd4afd6224e501c`。
- 源 signoff JSON 记录 `SIGNED`、92/100；reviewer 字段为角色级 `Independent reviewer`，没有在本次迁移中重新识别真实评审人身份。
- 产品指纹 `2c655b98209055d5d2c026f326ef4068c98f4ae279e9d47f92a4d49f06ca3ce9`。
- 迁移 G9 报告、签收 JSON、视觉 QA JSON、原始证据 manifest/SHA256SUMS 和 5 张代表性 Chromium 截图；完整 18 张证据仍留在原仓库。

### V5.2 教学文章候选

- 来源分支 `work/v5.2-fde-article-20261212`，Commit `d55b0faa96ae16e5c3e13cf35d55db7fdbfbca80`。
- 产品源码指纹 `fe708788630d9b3bb2da33764f880a6dea8f6ab24f278580dd6a8fec8c410fd0`。
- 9/11 门禁通过，G9/G10 BLOCKED，PR #5 Draft；产品视觉 93 和文章预审 90.5 均为 AI 评审，不是人类签收。
- 迁移主文章、Article Plan、FDE 能力证据矩阵、需求追踪矩阵、编辑/视觉审查、交付清单、原始证据记录、3 张 SVG、2 张细节裁切 PNG 和 4 张代表性 Chromium 截图。
- 大尺寸桌面主截图和完整文章渲染长图保留在原仓库。Git tree 中部分 `case/assets/screenshots/*.png` 只有 70–83 字节，是 LFS 指针，不是真实图片；未作为截图迁移。

### 重要写作与证据边界

- V5.2 文章具有项目叙事、业务流程和 FDE 能力证据的参考价值，但开头仍有一段合成数据/非真实访谈的说明性文字，不是写作 Gold。
- V5.1 的 92 分签收只适用于 V5.1 R2 对应指纹，不能继承给 V5.2。
- 车型图片来源与许可见迁移的 `THIRD_PARTY_NOTICES.md`；最终展示图不叠加来源标签，许可保留内部记录。
