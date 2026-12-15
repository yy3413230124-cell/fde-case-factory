# ADR-012：FDE 多项目仓库治理采用 2+N 拓扑

- 状态：PROPOSED（待用户审查与合并）
- 日期：2026-12-11
- 决策范围：GitHub 仓库边界、项目注册、生产运行记录与跨仓库追溯

## 背景

FDE Case Harness 面向持续生产多个彼此独立的 FDE 案例，而不是只服务单个案例。将全部案例源码放进一个产物大仓库，会逐渐引入依赖冲突、CI 耦合、权限混杂、仓库体积增长、版本历史交叉和 Agent 误修改风险。仅使用 Harness + N 个项目仓库虽能隔离源码，但缺少跨项目目录、统一状态视图和资产发现入口。

现有 PRD 已规定 Harness 与案例项目分离、每个案例拥有独立工作区；本 ADR 将这一原则补全为长期治理拓扑。

## 决策

采用 **2+N**：

1. **Harness 仓库（一个）**：生产能力与规范的唯一事实源。存放 Agent 指令、Skills、Workflows、Schemas、Validators、Evals、模板、版本发布记录和仓库初始化工具。不得存放具体案例业务源码、单个项目的运行状态或项目注册事实数据。
2. **Portfolio 仓库（一个）**：案例资产目录与跨项目索引的唯一事实源。存放项目注册记录、案例元数据、仓库链接、生命周期状态、Harness 版本/Commit pin、生产运行摘要、验收状态摘要和跨项目复用关系。不得存放完整业务源码、密集截图、原始运行日志或大体积交付物。
3. **Case 仓库（N 个）**：每个独立案例一个仓库，作为该案例源码、测试、运行记录、证据、教学文档和交付清单的唯一事实源。案例仓库应有独立 CI、权限、版本和发布节奏。

## 数据归属

| 数据 | 唯一权威位置 | Portfolio 中的形式 |
|---|---|---|
| Harness 规则/Skills/Schema/Validator | Harness | 版本和 Commit 引用 |
| 项目注册、项目名称、状态、仓库 URL | Portfolio | 完整记录 |
| 案例源码、测试、业务文档 | Case repo | 仅链接 |
| 原始截图、日志、测试报告 | Case repo / 受控制品存储 | 摘要、状态、链接、哈希 |
| WorkflowRun 详细状态与日志 | Case repo | Run ID、Commit、结果摘要 |
| 跨案例复用关系 | Portfolio | 关系记录 |
| Harness 版本升级决策 | Case repo 与 Portfolio | 版本 pin、升级状态 |

任何事实只能有一个权威写入位置。Portfolio 中的状态是由 Case repo 证据汇总的索引，不得覆盖案例仓库中的原始验收记录。

## 项目生产与版本策略

- 新案例创建时先创建 Case repo，再在 Portfolio 注册；注册失败必须进入可恢复状态，不得静默丢失。
- 每个案例必须记录 Harness release tag、精确 Harness commit SHA、workflow ID/version、初始化模板版本和 Case repo 初始 commit。
- 生产中不得跟随 Harness main 自动漂移。Harness 升级通过显式升级任务、变更影响分析和案例回归完成。
- Case repo 可以独立发布；Portfolio 只记录发布版本和交付链接。
- 归档项目不得删除其注册记录；使用 lifecycle 状态标记。
- 仓库默认 Private；公开发布必须单独授权和审查。
- 大体积二进制/截图采用有界归档策略；超大制品评估 Git LFS 或外部制品存储，Portfolio 只保留引用和 SHA-256。

## 跨仓库一致性

GitHub 不提供跨仓库原子事务。因此采用 Saga/可恢复步骤：
1. 创建 Case repo；
2. 初始化 Case repo 并推送首个 commit；
3. 写入 Portfolio 注册记录；
4. 校验双向链接与 commit；
5. 任一步失败，记录状态（CREATING / INITIALIZED / REGISTERED / BLOCKED）并可重试。

不得假定两个仓库的提交能原子成功。

## 为什么不是单一产物大仓库

单仓库便于初期发现，但随着项目数和异构产物增加，会扩大 CI blast radius、权限范围、依赖冲突、Git 历史耦合和大文件负担。只有在项目强耦合、必须原子版本发布、共享同一构建图时才考虑 monorepo；普通 FDE 案例不满足这些条件。

## 后果与代价

优点：
- 项目隔离、独立权限、独立 CI 与版本生命周期；
- Portfolio 提供全局可发现性；
- Harness 可独立演进和发布；
- Agent 能明确判断当前修改属于哪个事实源。

代价：
- 仓库数量增加；
- 需要维护项目注册与跨仓库同步；
- 创建/初始化/注册存在部分失败，需要幂等脚本和恢复状态；
- Harness 版本 pin 与升级治理增加流程。

## 迁移

- 不删除或覆盖现有案例仓库。
- Portfolio 建立前，Harness 中现存的项目注册数据仅作为迁移来源，不再作为长期权威。
- 建立 Portfolio 后，将现有项目记录迁入，并保留迁移来源、时间和原始状态。
- Harness 的 projects/ 目录只保留通用 Schema、模板和操作文档，不保留某个案例的注册记录。
- 本 ADR 合并后，更新 PRD、总体架构、AGENTS 和初始化工具；任何尚未实现部分标记为 TODO/BLOCKED，不宣称已打通。

## 验收

- [ ] Portfolio 私有仓库创建并初始化。
- [ ] 车辆审核案例注册记录迁入 Portfolio，原始状态保留。
- [ ] Harness 中不再存放项目级注册事实数据。
- [ ] 至少一个新案例能通过脚本创建、初始化、注册并完成恢复演练。
- [ ] Case repo 精确 pin Harness tag/commit。
- [ ] 跨仓库链接和状态一致性校验通过。
