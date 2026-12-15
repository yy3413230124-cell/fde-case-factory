# 旧 Harness 生产规范与操作手册

本目录保留旧 `fde-case-harness` 的真实性、执行、安全和历史制作规范，以及旧视觉/CLI 操作手册，供新 Factory 审计复用。

## 来源

- 仓库：`yy3413230124-cell/fde-case-harness`
- 分支：`main`
- 来源 Commit：`107f47ece694fbdfbf925c4898046b2bbb89bd43`

## 复用原则

- authenticity.md 的事实分类、合成数据不得冒充生产事实、真实浏览器证据、Claim→Evidence 追踪等原则高度可复用。
- security.md 的最小权限、不可信输入、凭证保护和副作用审查可作为安全参考。
- execution.md 的状态持久化、检查点、失败分类、幂等恢复原则可参考；旧 Task/Run 状态枚举和任务合同不自动成为新系统合同。
- fde-historical-standards.md 汇总历史制作要求；其规则需结合后续 ADR-009/010/011/013 及用户最新确认解释。
- ADR-008 是旧 Harness 的 Greenfield 继承决策，不自动决定新 Factory 的目录、流程和门禁。
- Codex runbook 与 Greenfield CLI quickstart 绑定旧仓库路径、20-task DAG、旧 CLI 和旧状态目录，只作历史操作记录，不可直接执行为新 Factory 手册。

## 已发现的历史漂移

- `codex-visual-skills-runbook.md` 写“20 个本地 Skills”，但同一来源 Commit 的 `skills/registry.yaml` 实际登记 21 个。
- `fde-historical-standards.md` 中 3:4 仅是展示建议；ADR-011 明确禁止将 3:4 设为产品界面和通用验收门槛。
- 旧执行政策的状态枚举、Task/Run 合同与旧 Harness CLI 绑定；新 Factory 需要以自己的 V1.0 设计原件为准。

所有文件按原文保存；来源和完整性记录见 `docs/audit/asset-manifest.json`。
