# 旧 FDE Case Harness 设计参考

本目录保存旧 `fde-case-harness` 的 PRD、总体架构、治理提案和 Greenfield 试生产文档，作为历史架构比较材料。

## 来源

- 仓库：`yy3413230124-cell/fde-case-harness`
- 分支：`main`
- 来源 Commit：`107f47ece694fbdfbf925c4898046b2bbb89bd43`

## 重要身份边界

这些文件的产品名称是 **FDE Case Harness**，不是新项目指定的《FDE Case Factory 产品需求与系统总体设计 V1.0》。

旧 PRD / 架构有可复用的原则：本地优先、Agent 无关、主 Agent 统筹、Skills 按需调用、真实项目与浏览器证据、文章中心交付、质量门禁与恢复。但旧文件也定义了自己的阶段、状态目录、任务 DAG、门禁、Schema、Skills 注册和仓库治理。

其中 `multi-project-repository-governance-v1.md` 与 ADR-012 明确标记为 PROPOSED，不能当成已批准架构。

## 使用规则

- 只作为历史参考，不作为新 Factory V1.0 的活动规范。
- 不得把旧 S0–S11 压缩成六阶段后声称来自新设计。
- 不得把旧目录、Schema、CLI、G0–G10 和 21 个 Skills 直接复制到新系统。
- 与新设计共有的原则可以在找到正式 Factory 基线后逐项映射；实现合同必须重新以新基线为准。
- 源文件按原文迁移，来源、SHA-256 与迁移 Commit 见 `docs/audit/asset-manifest.json`。
