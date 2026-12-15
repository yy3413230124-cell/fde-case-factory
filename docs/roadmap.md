# 开发路线与验收门禁

## M0｜仓库与事实源基础建设

| 项目 | 状态 |
|---|---|
| 新建 Private 仓库 | PASS |
| README / AGENTS 跨 Agent 入口 | PASS |
| GitHub 历史仓库与分支审计 | PASS |
| Library 11 个历史 ZIP 内容审计 | PASS：11/11 SHA-256 与 CRC；613 个成员、0 危险路径；逐包检查案例、测试、视觉、Skills、许可与引用；裁决见 library-content-audit.md |
| 新旧规范冲突清单 | PASS（基于当前可见来源） |
| V1.0 设计基线来源全范围复核 | PASS：相关 GitHub 仓库与分支、Library、Project/Space 已复核；原件仍 BLOCKED |
| V1.0 产品需求与总体设计原件入库 | BLOCKED：9 个 GitHub 仓库、相关分支、177 条 Library 记录及 Project/Space 索引复核后仍未找到 Factory 原件；仅找到旧 Harness PRD |
| 正式目录结构与核心 Schema | BLOCKED：等待设计基线 |
| Skills 活动注册表 | BLOCKED：21 个旧 Harness Skills 与 7 个动效 Skill 均仅作候选；等待 V1.0 Skill Schema/路由基线 |
| 历史参考资产完整性复验 | PASS：153/153 Git blob SHA、原始字节 SHA-256 与字节数一致；79 项错误 SHA-256 元数据已修正 |
| GitHub 历史参考资产物理迁移 | PASS：八批共 153 条记录、141 个唯一源文件版本；12 条为明确登记的分类镜像。Library ZIP 完成内容审计；不整包导入，3 个负面案例摘要与 7 个动效 Skill 候选索引已进入 references |
| 车辆审核版本化参考 | PASS：Batch 007 共 52 条记录；V5.1 R2 与 V5.2 候选分开归档，不继承签收状态 |
| 历史 Skills 能力审计 | PASS：21/21 原始 Skill 归档；新系统激活仍 BLOCKED，等待 V1.0 基线映射 |
| 旧规范与运行手册归档 | PASS：7 项政策/标准/手册迁移为历史参考；旧状态和路径不作为新合同 |
| V5.2 负面案例索引 | PASS：Batch 008 六条同源镜像已登记，候选状态与负面案例索引分开 |
| 旧 Harness PRD / 总体架构归档 | PASS：5 项历史设计文件迁移为只读参考；未替代 Factory V1.0 基线 |
| Work 样板原始 provenance 清单 | PASS：34/34 历史 SHA-256 声明与当前文件匹配；153/153 迁移记录完整性复验通过 |

M0 不得在设计基线缺失时通过“先写一个临时 Schema”来宣告完成。

## M1｜Workspace / CLI / 文件审计 / 状态与恢复

M1 目标来自已确认的系统方向，但具体命令、文件结构和状态契约必须以 V1.0 设计基线为准。当前阻塞 Issue：[ #2 找回并冻结 Factory V1.0 原件](https://github.com/yy3413230124-cell/fde-case-factory/issues/2)。

待实现能力：
- Workspace 创建、发现与只读审计。
- 文件清单、SHA-256、来源与变更审计。
- 运行状态持久化、事件记录和原子写入。
- 中断后恢复与下一步任务定位。
- 外部 Agent 通过稳定文件/CLI 合同读取任务并写回结果。

## 验收门禁

1. 每个代码能力必须有可运行测试，不接受只写设计文档。
2. 每个状态必须能追溯到文件、Commit、运行或人工签收证据。
3. 恢复测试必须覆盖进程中断、重复执行、输入变化和并发写入边界。
4. 所有历史资产迁移必须经过 SHA-256 对照。
5. 候选案例不得标成正式成功案例；未签收版本不得发布。
6. M0/M1 的任何架构变更必须记录 ADR，不能通过追加零散规则绕过原设计。
