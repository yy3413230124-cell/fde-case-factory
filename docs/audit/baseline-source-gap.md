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

## 本轮已检查的来源范围

- GitHub 账号当前可访问的 9 个仓库及相关分支。
- fde-case-harness 的 main、重要功能分支、备份分支和开放 PR。
- fde-case-portfolio 的 main、backup/export 分支及 PR #4。
- fde-vehicle-review 的 main、V5.1 R2 acceptance 分支及 V5.2 候选分支。
- 当前 Project/Library 对产品需求、总体架构、六阶段流程、V2.1、V3 的检索。
- 当前 ChatGPT Space 可列出的页面；未发现对应设计原件。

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
