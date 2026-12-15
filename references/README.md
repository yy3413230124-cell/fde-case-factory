# 历史参考资产

本目录保存经过来源核验后，从历史仓库选择性迁移的参考材料。

## 使用边界

- 本目录中的历史 ADR 是历史决策记录，不自动成为 FDE Case Factory V1.0 的活动规范。
- V1.0 的流程、Schema、CLI、Skills 注册和活动规则，以冻结后的《FDE Case Factory 产品需求与系统总体设计 V1.0》及其正式 ADR 为准。
- 历史正向参考用于理解已验证的设计原则；负面案例用于保留失败事实、根因和教训，不得改写为成功案例。
- 迁移文件按原文复制，不在本批次中重写或合并规则。
- 每项资产的原仓库、分支、Commit、原路径、Git blob SHA、SHA-256、许可状态、分类、目标路径和迁移 Commit，统一登记在 `docs/audit/asset-manifest.json`。
- 历史仓库保持只读；本仓库中的副本是可审计参考，不改变原件。

## 本批次

- `legacy-decisions/`：ADR-009、ADR-010、ADR-011、ADR-013。
- `negative-cases/`：视觉验收绕过问题 RCA、车辆审核 V0 严格视觉失败记录。
- `legacy-design/`：旧 FDE Case Harness PRD、总体架构和历史治理提案；不作为 Factory V1.0 活动规范。
- `legacy-skills/`：21 个旧 Harness Skills 与注册表/外部来源；仅作能力参考，不自动激活。
- `legacy-standards/`：旧真实性、执行、安全、历史制作规范与操作手册；需与新 V1.0 基线映射。
- `case-benchmarks/vehicle-review/`：V5.1 R2 G9 历史签收和 V5.2 教学文章候选，必须严格区分。

- `ui-benchmarks/vehicle-review-v5.1-r2/`：V5.1 R2 的 UI 基准、报告和选定 Chromium 截图；历史签收身份与截图数量差异见审计清单。
- `case-benchmarks/vehicle-review/`：V5.1 R2 案例证据与 V5.2 候选文章/工程/视觉材料；V5.2 的 G9/G10 仍 BLOCKED。
- `negative-cases/vehicle-review-v5.2/`：六份 V5.2 规划/评审材料的负面案例索引镜像，与 case-benchmarks 中的同源文件字节一致。

## 完整性账目

当前共有 153 条迁移记录、141 个唯一源文件版本和 139 个唯一字节内容。12 组同源镜像、13 组重复 Git blob 内容均在 `docs/audit/asset-sha256-audit.json` 中列明。每项资产的来源、目标、Git blob SHA、SHA-256、字节数和许可边界以 `docs/audit/asset-manifest.json` 为准。
