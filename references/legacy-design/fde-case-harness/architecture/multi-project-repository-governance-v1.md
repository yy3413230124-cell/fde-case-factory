# FDE 多项目仓库治理架构 V1.0

> 状态：PROPOSED；与 ADR-012 配套。本文定义目标架构，不代表全部自动化已经实现。

## 1. 目标

让同一套 FDE 生产方法持续服务多个不同领域的案例。生产规则可复用，案例工程相互隔离，所有案例可统一发现、追溯和管理。

## 2. 仓库拓扑：2+N

| 仓库类型 | 数量 | 主要职责 | 不应存放 |
|---|---:|---|---|
| FDE Case Harness | 1 | Agent 规则、Skills、Workflow、Schema、Validator、Eval、模板、初始化工具 | 案例业务源码、项目级运行状态、项目注册事实 |
| FDE Case Portfolio | 1 | 案例目录、注册表、跨项目元数据、状态摘要、版本引用、复用关系 | 完整案例源码、大量原始证据 |
| Case Repository | N | 单案例源码、测试、运行记录、原始证据、案例文档、交付物 | Harness 的可复用核心规则 |

## 3. 组件交互

```mermaid
flowchart TD
  U[用户提出案例主题] --> H[FDE Case Harness]
  H --> O[主 Agent / Orchestrator]
  O --> C[创建并初始化 Case Repository]
  C --> P[FDE Case Portfolio 注册]
  O --> W[执行研究、设计、实现、测试、取证]
  W --> R[Case Repository 保存源码与证据]
  R --> P
  H --> V[Harness Release / Commit]
  V --> R
  V --> P
```

## 4. 单一事实源

- Harness：规则与生产能力的事实源。
- Portfolio：项目身份、仓库位置、生命周期、Harness pin 和跨项目索引的事实源。
- Case repo：案例实现、运行证据、测试与交付内容的事实源。

Portfolio 的 gate 状态是索引摘要，必须指向 Case repo 中的 GateResult / Evidence；不允许 Portfolio 的人工摘要覆盖原始记录。

## 5. Case repo 推荐结构

```text
case-repository/
  AGENTS.md
  README.md
  .fde/
    project.yaml
    harness-lock.yaml
    runs/
      <run-id>/
        plan.yaml
        state.yaml
        evidence-manifest.yaml
        gate-results.yaml
  app/
  tests/
  case/
    case-study.md
    research/
    requirements/
    solution/
    review/
  evidence/
    screenshots/
    runtime/
    test-reports/
  docs/
    architecture/
    runbook/
  .github/workflows/
```

实际项目允许按技术栈调整；大体积文件使用 Git LFS 或制品存储，不要将 Portfolio 当成文件仓库。

## 6. Portfolio 推荐结构

```text
fde-case-portfolio/
  README.md
  schema/
    project-record.schema.json
  projects/
    <project-id>.yaml
  indexes/
    projects.yaml
    tags.yaml
  policies/
    lifecycle.md
    repository-governance.md
  scripts/
    validate_portfolio.py
```

每个项目一份记录，避免多人同时改同一个大 YAML 注册表造成冲突。

## 7. 项目记录契约

必需字段：
- project_id：永久稳定标识，不随仓库改名变化；
- name、description、domain、tags；
- repository.url、visibility、default_branch；
- lifecycle.status、created_at、updated_at；
- harness.repository、release、commit_sha；
- workflow.id、version；
- current_run_id；
- acceptance_summary；
- provenance：记录创建来源和迁移来源。

禁止在 Portfolio 中存放令牌、密钥、生产个人数据或大段运行日志。

## 8. Harness 锁定契约

Case repo 的 `.fde/harness-lock.yaml` 记录：
- harness_repository；
- release_tag；
- commit_sha；
- workflow_id / workflow_version；
- template_version；
- initialized_at。

若 Harness 尚无正式 release tag，必须记录精确 commit SHA，并将 release 标记为 UNRELEASED；不得猜测版本。

## 9. 创建流程与失败恢复

状态机：
```
REQUESTED -> REPO_CREATED -> INITIALIZED -> REGISTERED -> READY
     |             |              |             |
     +-------------+--------------+-------------+--> BLOCKED (带原因，可重试)
```

创建是跨仓库非原子操作。初始化脚本必须幂等：
- 仓库已存在时检查归属与可见性，不自动改权限；
- 本地目标目录非空时拒绝覆盖；
- Portfolio 已有同 project_id 时校验 repo URL，不重复创建；
- 创建成功但注册失败时保留 case repo，输出可重试的注册命令；
- 所有阶段输出 machine-readable receipt。

## 10. Harness 与 Case 版本升级

- 新项目默认选取最新稳定 release。
- 已有项目保持 lock 文件 pin，不自动跟随 main。
- 升级必须记录 from/to commit、变更摘要、受影响 Skills/Workflow/Schema、迁移步骤、回归结果。
- 生产证据必须绑定 Case commit 与 Harness commit 双重版本。

## 11. 规模与拆分原则

默认一个完整、可独立展示和交付的案例一个仓库。以下情况才考虑拆分为多个仓库：
- 独立权限或合规边界；
- 组件有独立生命周期并被多个案例复用；
- 资产体积或构建方式显著不同。

以下情况才考虑 monorepo：
- 多模块必须原子发布；
- 共享构建/测试图且跨模块变更必须一起审查；
- 目录级权限与 CI 隔离足以控制风险。

## 12. 迁移顺序

1. 审查 Harness 现有目录与规则，不直接删除历史数据。
2. 创建 Portfolio 仓库并初始化 Schema、索引和校验器。
3. 将 Harness 中项目级 registry 迁移为 Portfolio 项目记录。
4. 将 Harness 的 projects/ 收敛为通用模板、Schema 和工具。
5. 给现有 Case repo 增加 `.fde/project.yaml` 与 Harness lock。
6. 执行创建/注册/恢复演练。
7. 更新 PRD、总体架构、AGENTS 与 README。
8. 迁移通过后才移除旧 registry 文件。

## 13. 当前状态与限制

- Harness 与 Case repo 已存在。
- Portfolio repo 尚未创建。
- 现有 Harness 中的 `projects/registry.yaml` 当前包含车辆审核单项目记录，尚未迁移。
- Case repo 目前有初始 README/AGENTS 等基础文件，但尚无原始 V4 工程源码。
- 当前 GitHub 连接器支持仓库文件读写、分支和 PR，但未提供创建新 Repository 的管理操作；Portfolio 创建需在已授权的 WSL GitHub CLI 中执行。
- 任何未执行的脚本、校验和验收均不得报告为 PASS。
