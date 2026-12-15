# V1.0 设计基线来源缺口

## 结论

截至 2026-12-15，在当前可访问的 GitHub 仓库、Library 检索结果和 ChatGPT Space 页面中，没有找到与用户指定标题完全对应的原件：

FDE Case Factory 产品需求与系统总体设计 V1.0

因此，当前不能声称已将该文档正式入库，也不能用旧 Harness 的 PRD/架构文件冒充该设计基线。

## 已找到但不能替代的历史文档

旧仓库 fde-case-harness 中存在：

- docs/product/prd-v1.0.md
- docs/architecture/overall-architecture.md

它们属于 FDE Case Harness 旧设计，明确包含 Repository-Native 架构、S0–S11 共 12 阶段、20 个默认任务、G0–G10 门禁、12 个 Schema 和 21 个 Skills。它们与新项目已明确的“本地优先、文件驱动、CLI、六阶段生产流程”不完全一致，不能直接作为新 V1.0 的替代文件。

Library 中的 02_交付方法论.pdf 是 FDE 岗位交付方法论资料，包含 Discover → Design → Deploy → Review 及客户成果相关主题；它不是 Case Factory 产品设计文档，也没有定义新系统的六阶段生产流程。

## 2026-12-15 全范围来源复核

本轮按可访问账号与项目资源重新执行来源检索，结果如下：

### GitHub 仓库与分支

账号当前可访问 9 个仓库。逐项检查了与 Factory 设计最相关的三个历史仓库的全部分支，并检查了新仓库的全部分支：

- `fde-case-factory`：`main@a05dfa5166622b1485a914b6cfd527a589a975d6` 与 `audit/first-asset-migration-2026-12-15@0d0a5f134426fb63c3ae0942d8a447007b8016c3`。main 仅有 9 个文件，无 Factory PRD/总体设计原件；审计分支保存资产与审计资料，没有原始设计基线。
- `fde-case-harness`：23 个可访问分支全部检查。各分支中能定位到的产品 PRD 均为 `docs/product/prd-v1.0.md`，没有发现名为或内容指向新 Factory 产品设计的另一份原件。
- `fde-case-portfolio`：6 个可访问分支全部检查，没有产品需求或 Factory 总体设计原件。
- `fde-vehicle-review`：10 个可访问分支全部检查，没有 Factory 产品需求或总体设计原件。
- 其余 5 个仓库 `desktop-tutorial`、`123`、`agent_learning`、`liangguangnian-site`、`ai-pm-interview` 的默认分支均检查，没有发现匹配的设计文档路径。

### Project / Library / Space

- Library 当前可列出 177 条记录；对指定标题、PRD、总体设计、六阶段、Workspace/WorkflowRun Schema、CLI 等进行标题与内容检索，未发现 Factory V1.0 原件。
- 当前 Project conversation 文件索引未提供对应原件；对 conversation 与 Library 的语义检索也未命中。
- 当前账号可访问的 ChatGPT Space 列表为空，没有可继续检索的 Space 页面。

### 唯一命中的旧 PRD 与架构

在 `fde-case-harness main@107f47ece694fbdfbf925c4898046b2bbb89bd43` 中直接读取到：

- `docs/product/prd-v1.0.md`，Git blob SHA `ddfb77ac5755d2ebf39d0547fb0dda5f9a7c13c0`，标题《FDE Case Harness 产品需求文档（PRD）》，产品名称和仓库均指向旧 Harness。
- `docs/architecture/overall-architecture.md`，Git blob SHA `669ec20227505bab343a18639eb5cfa77ca018e4`，标题《FDE Case Harness 总体技术架构设计》，配套的是旧 Harness PRD。

这两份原件已在 Batch 004 迁移为 `references/legacy-design/fde-case-harness/` 历史参考。它们不是《FDE Case Factory 产品需求与系统总体设计 V1.0》，不能通过改名、抽取相似原则或压缩旧阶段来冒充新基线。

### 检索结论

在当前可访问的 9 个 GitHub 仓库、相关历史仓库全部分支、其余仓库默认分支、177 条 Library 记录、Project 文件索引和可访问 Space 范围内，**仍未找到用户已确认的 Factory V1.0 原始设计文档**。这是一项明确的来源缺口，不是允许我们自行补写的设计空白。

## 对工程的影响

在原件找回之前：

1. 可以继续做历史资产审计、哈希清单、只读参考迁移和仓库治理。
2. 不得自行定义六阶段名称、阶段边界、核心 Workspace Schema、WorkflowRun Schema 或 CLI 命令合同。
3. 不得把旧 12 阶段压缩成六阶段后声称这是已确认设计。
4. M1 的核心 CLI/状态/恢复实现必须等待设计基线核验，避免再次出现多套目录、状态和规则互相补丁。

## 待补来源

请将已确认的《FDE Case Factory 产品需求与系统总体设计 V1.0》原文件上传到本项目，或提供其 GitHub/Project 文件链接。收到后将按原件逐条核验、形成基线 Commit，并记录文档 SHA-256；不需要重新讨论已经确认的决策。


## 进一步核验：旧 Harness V1.0 文件的身份

已直接读取旧仓库 `fde-case-harness` 的 `main@107f47ece694fbdfbf925c4898046b2bbb89bd43` 中两份原件：

- `docs/product/prd-v1.0.md`：标题为《FDE Case Harness 产品需求文档》，产品名称和仓库均指向 FDE Case Harness，更新时间 2026-12-11。
- `docs/architecture/overall-architecture.md`：标题为《FDE Case Harness 总体技术架构设计》，文档状态为“架构基线 / 待实施评审”，关联旧 Harness PRD。

这两份文件与新 Factory 方向存在可复用的共同原则，例如本地优先、Agent 无关、主 Agent 负责、Skills 按需调用、真实项目和浏览器证据、文章中心交付。但它们仍是旧 Harness 的设计原件，包含旧任务 DAG、旧状态目录、旧阶段/门禁和旧 Harness 产品边界。

**裁决：它们是重要的历史设计参考，不是新《FDE Case Factory 产品需求与系统总体设计 V1.0》的等价原件。** 不得仅因名称相近或部分原则一致，就把它们重命名后作为新设计基线。

此外，旧 `docs/architecture/multi-project-repository-governance-v1.md` 和 ADR-012 明确标记为 PROPOSED，不得当作已批准的 Factory 事实。

## 基线恢复策略

- 保留当前缺口，不生成一份“推测版 V1.0”来填空。
- 可审计、可迁移历史资产继续推进。
- 新系统目录、六阶段、Workspace/Run 状态模型和 CLI 命令合同，在原件找到并形成基线 Commit 前保持 BLOCKED。
- 找到原件后，先做版本、来源、SHA-256 和决策一致性核验；只有原件确认为用户已批准版本，才允许冻结为新仓库的正式设计基线。


## 历史设计参考的迁移状态

旧 Harness 的 PRD、总体架构、Greenfield 试生产文档、2+N 治理提案和 ADR-012 已迁移至 `references/legacy-design/fde-case-harness/`，并登记在 `docs/audit/asset-manifest.json`。这只是为了保留可审计的历史设计依据，不改变它们的产品身份和批准状态。

尤其是旧 PRD/总体架构的部分原则与新方向相似，但不构成新 Factory 设计原件；旧 2+N 治理仍为 PROPOSED。新基线缺口继续保持 BLOCKED。


## Skills 与规范迁移状态

旧 Harness 的 21 个本地 Skills、注册表、外部 Skill 来源清单、真实性/执行/安全政策和历史制作规范已迁移到 `references/legacy-skills/` 与 `references/legacy-standards/`。能力审计见 `docs/audit/skills-inventory.md`。

这些资产已经保留，但**新 Factory 活动 Skill 注册表尚未建立**。在 V1.0 设计原件找到之前，不把旧 Skill 路径、Schema、依赖、P0/P1 优先级、G0–G10、20-task DAG 或旧 CLI 路径复制为新合同。


## 合并后的再次核验（2026-12-15）

- 新仓库 main 已更新至 597d322a0c36c2111027e578558a1f8e7bbbac9f；279 个 tree entries 中没有 Factory V1.0 产品需求/总体设计原件。新增文件均为审计、历史参考、负面案例摘要、候选 Skill 索引和审计工具。
- 当前 Project conversation 文件索引列出 11 个历史 ZIP 附件，没有对应的 Factory V1.0 设计文档。
- 对 Library 再次搜索精确名称 FDE_Case_Factory_V2.1_完整升级包、FDE Case Factory V2.1、FDE Case Factory V3 和 FDE_Case_Factory_V3，没有命中对应的 V2.1/V3 完整升级包；语义搜索返回的是旧 Harness 审计文本，不是 Factory V2.1/V3 产品设计。
- ChatGPT Space 列表返回 0 个可访问 Space；按 Factory V1.0、设计文档、六阶段/CLI 等关键词搜索 Pages，只命中两份跨境物流智能装车页面，没有 Factory 产品设计页。

**最终结论不变：** 不能把旧 Harness PRD、历史审计文本或跨境物流案例 Page 改名为 Factory V1.0 设计基线。原件找回前，M1 核心契约与实现保持 BLOCKED。


## 旧 Harness 文档计数与实际仓库树的差异

对旧仓库 main@107f47ece694fbdfbf925c4898046b2bbb89bd43 的 Git tree 与默认 Workflow 再次直接计数：

- workflows/definitions/default-fde-case.yaml 中有 20 个 task_id。
- schemas/ 目录有 11 个 JSON Schema 文件，另有 schemas/README.md，因此目录共有 12 个条目。
- Skills 目录有 21 个 SKILL.md。

部分历史审计文本/语义检索片段曾出现“19 个任务、9 个 Schema”或将目录条目数写成 Schema 数的情况；这些不是当前 main 文件树的实际数量。后续引用旧 Harness 能力时，以固定 Commit 的实际文件树为准，并区分“JSON Schema 文件数”与“目录条目数”。旧 Harness PRD/架构中的规格描述仍保留为历史文档，不等同于当前实现数量。
