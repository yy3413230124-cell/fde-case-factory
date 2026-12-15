# 开发路线与验收门禁

## M0｜仓库、历史资产与 V1.0 设计基线

| 项目 | 状态 |
|---|---|
| 新建 Private 仓库 | PASS |
| README / AGENTS 跨 Agent 入口 | PASS |
| GitHub 历史仓库与分支审计 | PASS |
| Library 11 个历史 ZIP 内容审计 | PASS：11/11 SHA-256 与 CRC；613 个成员、0 危险路径；逐包检查案例、测试、视觉、Skills、许可与引用；裁决见 library-content-audit.md |
| 新旧规范冲突清单 | PASS（基于当前可见来源） |
| V1.0 设计基线来源全范围复核 | PASS：原始文件已由项目负责人于 2026-12-15 提供 |
| V1.0 产品需求与总体设计原件入库 | PASS：PR #4 已合并；正式文件见 docs/product/FDE_CASE_FACTORY_PRD_V1.0.md |
| 设计基线完整性复核 | PASS：20 章、六阶段、12 项 ADR、M0–M6 计划；SHA-256 见 PR #4 |
| 正式目录结构与核心 Schema | M1 实现项：严格按 V1.0 基线定义，不继承旧 Harness 合同 |
| Skills 活动注册表 | M2 实现项：以 V1.0 的 Skill 路由要求为依据；历史 Skills 仅作参考候选 |
| 历史参考资产完整性复验 | PASS：153/153 Git blob SHA、原始字节 SHA-256 与字节数一致；79 项错误 SHA-256 元数据已修正 |
| GitHub 历史参考资产物理迁移 | PASS：八批共 153 条记录、141 个唯一源文件版本；12 条为明确登记的分类镜像。Library ZIP 完成内容审计；不整包导入，3 个负面案例摘要与 7 个动效 Skill 候选索引已进入 references |
| 车辆审核版本化参考 | PASS：Batch 007 共 52 条记录；V5.1 R2 与 V5.2 候选分开归档，不继承签收状态 |
| 历史 Skills 能力审计 | PASS：21/21 原始 Skill 归档；新系统活动注册表待 M2 按基线实现 |
| 旧规范与运行手册归档 | PASS：7 项政策/标准/手册迁移为历史参考；旧状态和路径不作为新合同 |
| V5.2 负面案例索引 | PASS：Batch 008 六条同源镜像已登记，候选状态与负面案例索引分开 |
| 旧 Harness PRD / 总体架构归档 | PASS：5 项历史设计文件迁移为只读参考；未替代 Factory V1.0 基线 |
| Work 样板原始 provenance 清单 | PASS：34/34 历史 SHA-256 声明与当前文件匹配；153/153 迁移记录完整性复验通过 |

M0 的产品设计基线已经冻结。后续 Schema、CLI、目录与状态合同必须逐项从该基线落地；不得临时造合同，也不得把旧 Harness 的 12 阶段、旧 Schema 或旧 CLI 搬入新系统。

## M1｜Workspace 与 CLI

**状态：IN PROGRESS**

依据：docs/product/FDE_CASE_FACTORY_PRD_V1.0.md 第九至第十三章及第十七章 M1。

已交付的首批能力：
- `fdecase init`：创建案例工作区。
- `fdecase audit`：文件清单、来源索引和 SHA-256 审计。
- `fdecase status`：查看六阶段生产状态。
- `fdecase resume`：从持久化状态和检查点恢复。
- 生成 `source-index.json`。
- 按 V1.0 文件契约初始化核心资产和状态文件。
- 原始工程默认只读；外部资料通过路径与哈希引用。
- 原子文件写入、工作区单写者锁。
- Windows 与 Ubuntu Python 3.12 CI 已通过（PR #7）。

当前补强：
- 进程异常退出后的本机陈旧锁自动恢复。
- 阻止把包含工作区本身的上级目录误作为资料源。
- 校验六阶段状态字段结构。
- 重复审计、检查点递增、真实进程中断恢复和输入变化测试。

剩余验收：
- Windows / Ubuntu 对最新恢复测试的 CI 全部通过。
- 完成端到端 CLI 冒烟和 M1 独立验收记录。
- 确认中断后可恢复，且重复执行不会破坏既有产物。

## M2｜策划和视觉任务管理

**状态：PLANNED**

按 V1.0 实现 case/evidence/visual-plan 数据校验、editorial-plan 模板、Skill Registry、Context Packer 和 Agent Task Packet。首期优先 Manual Agent Adapter，不建设大型自主 Agent 调度平台。

## M3｜出版引擎

**状态：PLANNED**

按 V1.0 实现 Markdown → 独立 HTML / PDF 出版；HTML 使用 Jinja2 与原生 CSS，PDF 默认使用 Playwright Chromium 和 print CSS。

## M4｜质量引擎

**状态：PLANNED**

按 V1.0 实现内容结构、图片与链接、SVG、浏览器桌面/移动端、PDF 页面和交付完整性检查。

## M5｜历史案例回归验证

**状态：PLANNED**

使用三维 CAD 标准件库、QUOTELAB、城市规划选址和 PCB Atlas 验证不同文章与视觉类型，不要求重新制作全部历史案例。

## M6｜V1.0 完整生产验证

**状态：PLANNED**

选择新的代表性项目，完整走完六阶段；验证闭环、Skill 路由、内容质量、视觉质量、HTML/PDF、资源投入和中断恢复。全部最终验收条件满足并人工签收后发布 V1.0。

## 验收门禁

1. 每个代码能力必须有可运行测试，不接受只写设计文档。
2. 每个状态必须能追溯到文件、Commit、运行或人工签收证据。
3. 恢复测试必须覆盖进程中断、重复执行、输入变化和并发写入边界。
4. 所有历史资产迁移必须经过 SHA-256 对照。
5. 候选案例不得标成正式成功案例；未签收版本不得发布。
6. 所有架构变更必须记录 ADR，不能通过追加零散规则绕过原设计。
7. 固定六阶段主流程；项目差异通过配置、文章类型和专业 Skills 扩展。
