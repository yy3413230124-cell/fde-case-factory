# 2026-12-15 第二轮远端状态复核与 M0 收口记录

## 审计基准

- 审计对象：GitHub 账号 yy3413230124-cell 当前可访问的 FDE 相关仓库、分支、PR、提交和 Library / Project 可检索资产。
- 新仓库当前 main：ff04f3f6be7327f4bd32a66fa7cadd53428c44eb。
- M0 资产迁移合并提交：597d322a0c36c2111027e578558a1f8e7bbbac9f。
- 审计时间：2026-12-15。
- 历史仓库只读；本轮未向历史仓库写入任何文件。

## 1. 仓库与分支范围

账号可访问 9 个仓库：

- fde-case-factory
- fde-case-harness
- fde-case-portfolio
- fde-vehicle-review
- agent_learning
- ai-pm-interview
- liangguangnian-site
- 123
- desktop-tutorial

直接相关仓库的分支数量：

| 仓库 | 分支数 | main Commit | 审计判断 |
|---|---:|---|---|
| fde-case-factory | 4（含本轮审计工作分支） | ff04f3f6be7327f4bd32a66fa7cadd53428c44eb | 唯一正式开发入口；M0 迁移已合并 |
| fde-case-harness | 23 | 107f47ece694fbdfbf925c4898046b2bbb89bd43 | 历史 Harness；只读参考 |
| fde-case-portfolio | 6 | a62c5ea0ac286c10daed75fae5ff367a0926faa5 | 历史项目索引与候选案例来源 |
| fde-vehicle-review | 10 | e16a433a8210befb0ae7bc21fa039868fd72fde3 | 车辆审核案例来源；不同版本状态必须分开 |

新仓库 main 当前有 279 个 Git tree 条目，其中 184 个文件对象。当前正式主分支已包含审计材料、历史参考资产、负面案例摘要、资产审计 Validator 和 CI；不包含 Factory 产品运行时、Workspace CLI、活动业务 Schema 或活动 Skill Registry。

## 2. M0 合并与自动化验证

- PR #1：M0 历史资产审计与选择性迁移，已于 2026-12-15 合并。
- 合并 Commit：597d322a0c36c2111027e578558a1f8e7bbbac9f。
- 当前 main 后续审计文档 Commit：ff04f3f6be7327f4bd32a66fa7cadd53428c44eb。
- GitHub Actions Run 49551779683：结论 SUCCESS。
- Run 中资产审计 Validator 与单元测试步骤均成功；迁移报告记录 8 项 Validator 单元测试通过。
- 153 条 GitHub 迁移记录的源/目标 Git Blob SHA、字节数和复算 SHA-256 全部匹配。
- 79 条错误 SHA-256 元数据已按原始字节修正；12 组同源镜像与 13 组重复内容 blob 已登记。
- 11 个 Personal Library ZIP 完成包级及内容层审计：11/11 SHA-256 与 CRC 通过，613 个归档成员，57,569,134 字节解压内容，未发现危险路径、符号链接或重复成员路径。
- 历史来源仓库未被修改；Library 原始 ZIP 保留在 Library，没有整包复制进仓库。

PR #1 的范围仅为历史资产审计、参考迁移、审计工具和 CI。不能据此声称 Factory 的 Workspace、CLI、核心 Schema 或生产 Workflow 已实现。

## 3. 历史 Harness 的真实实现盘点

来源：fde-case-harness main，Commit 107f47ece694fbdfbf925c4898046b2bbb89bd43。

直接按 Git tree、Workflow 和 Skill 文件计数：

| 项目 | 实际数量 | 说明 |
|---|---:|---|
| Git tree entries | 189 | 包含目录与文件对象 |
| Blob 文件 | 130 | 固定 Commit 的实际文件对象 |
| JSON Schema | 11 | schemas/ 另有 README.md，因此目录共有 12 个条目 |
| 本地 Skills | 21 | 21 个 SKILL.md |
| 默认 Workflow tasks | 20 | 20 个 task_id |
| Workflow stage labels | 12 | INTAKE、RESEARCH、DISCOVERY、DESIGN、BUILD、RUNTIME、VERIFY、CAPTURE、REWORK、REVIEW、WRITE、DELIVER |
| VERSION | 0.1.0 | 不得将其重命名为 Factory V2.1 或 V3 |

历史材料中出现过 19 个任务、9 个 Schema、20 个 Skill 等不同数字。对当前固定 Commit 的实际文件树复核后，统一以 20 个 task_id、11 个 JSON Schema、21 个 SKILL.md 为实现数量；schemas/ 目录的 12 个条目包含 README.md。

旧 Harness 的 12 阶段、20 任务、G0–G10、旧 Schema 字段、旧 CLI 路径和 21 个 Skill 注册合同均属于旧产品，不自动成为 Factory V1.0 的运行合同。

## 4. 未合并的历史工程候选

### fde-case-harness

| PR | 状态 | 主要内容 | Factory 处理 |
|---|---|---|---|
| #11 | Open | 车辆 V5.1 状态记录 | 历史状态参考 |
| #19 | Draft / Open | AgentTeams 集成 | 不作为 Factory 强依赖 |
| #20 | Open，未合并 | 可恢复执行、状态检查、请求幂等、检查点与任务作业机制 | 只提取经审计的工程原语，不复制旧合同 |
| #21 | Draft / Open | 恢复与交付 CI、Windows 原生回归 | 候选测试思想；不是 Factory 测试 |
| #22 | Draft / Open | G8 后生成 G9 评审候选包 | 候选交付路径；不改变人工签收边界 |

PR #20–#22 的分支存在成功的历史 GitHub Actions 记录，但它们尚未合并到旧 Harness main，也未被 Factory 采用。历史 CI 不能记为 Factory 的测试结果。

### fde-case-portfolio

- 共 6 个分支。
- PR #4（work-teaching-benchmarks）仍为 Draft/Open。
- 城市规划与工厂三维产线样板可用于叙事、逐图策划、专业 SVG 和证据关系研究。
- 样板文章仍存在未随源 PR 同步的图片引用；PDF 页面预览不是浏览器原始截图；样板仍为 candidate，不是 Gold。

### fde-vehicle-review

- 共 10 个分支。
- PR #4（V5.1 R2）与 PR #5（V5.2）均为 Draft/Open。
- V5.1 R2 的历史 G9 92/100 和真实 Chromium 截图只作为版本化工程与 UI 参考；评审身份可追溯性不足，截图计数资料存在历史差异。
- V5.2 的 G9/G10 仍 BLOCKED，不能继承 V5.1 的分数或签收。
- V5.2 VIN 截图与 V5.1 对应截图为相同字节，不是独立的新拍摄证据。

## 5. Library 与历史版本包核验

Personal Library 中已审计 11 个 FDE ZIP。它们分别是 CAD 标准件库、TikTok 达人建联、制造经验知识库、城市规划动效、外贸单证审查、建筑消防复核、电信网络分析、诉讼时间线、非标制造报价、PCB 三维检修图谱和 P1-1B Renderer 任务书。

裁决如下：

- 没有任何一个 ZIP 可以直接作为完整 Gold 案例。
- 消防案例缺图、非标报价模拟字段冲突、P1-1B 只有任务书等问题已沉淀为负面案例。
- 7 个动效 Skill 只进入 INACTIVE 候选索引。
- Remotion 官方 Skill 文档不随包复制；GSAP、OSM 等许可边界分别保留。
- 未经逐文件许可、来源、内容和目标路径审查，不继续从 ZIP 批量提取资产。
- 当前可访问的 GitHub、Library 和 Project 资源中，未找到名为 FDE_Case_Factory_V2.1 或 FDE Case Factory V3 的完整升级包。

## 6. Skills 与规范冲突裁决

### 可保留为方法原则

- 本地优先、文件驱动、CLI、Agent Host 可替换。
- 一个主 Agent 对全局状态和最终交付负责；Skills 按需调用，不等同于固定 Agent 角色。
- 教学文章是面向读者的主要交付物，文章围绕真实项目问题、决策、实现、失败、验证和复盘展开。
- 产品界面必须来自真实代码运行与真实浏览器采集。
- V0 真实渲染后再诊断、迭代、重渲染和复审。
- 专业图示先做语义结构，再形成可编辑源文件，图标与素材独立管理。
- 最终展示图不叠加内部来源、许可、审计或免责声明文字；这些信息保存在内部 provenance。
- 不把自动化测试、视觉预审、独立评审和人工正式签收混为一谈。
- 不把固定 3:4 比例设为所有产品界面的约束。

### 不直接继承为 Factory 合同

- 旧 S0–S11 阶段和 20-task DAG。
- 旧 G0–G10 编号及其状态推进逻辑。
- 旧 Harness 的 11 个 JSON Schema 和目录路径。
- 旧 Harness 的 21 个 Skill 路径、P0/P1 优先级、依赖和注册字段。
- 旧 Harness 的 2+N / Portfolio 仓库拓扑。
- AgentTeams 的 Manager/Worker 运行时作为必需依赖。
- 旧视觉评分阈值、旧状态文件和旧 CLI 命令合同。

21 个旧 Harness Skills 已归档为只读参考，0 个自动激活为 Factory 活动 Skill。另有 15 条外部 Skill 来源记录；7 个动效 Skills 作为 INACTIVE 候选。活动注册表必须等待 Factory V1.0 的正式 Skill Schema 和路由合同。

## 7. Factory V1.0 设计基线缺口

在当前可访问的 9 个 GitHub 仓库、相关历史分支、177 条 Library 记录、Project conversation 文件索引和可访问 Space 检索范围内，仍未找到已确认的《FDE Case Factory 产品需求与系统总体设计 V1.0》原件。

唯一找到的完整 PRD/总体架构属于 fde-case-harness，产品身份、阶段、Schema、Workflow、目录和运行合同均指向旧 Harness。它们不能通过改名、摘取部分原则或把 12 阶段压缩成六阶段来代替 Factory 基线。

该阻塞已登记为 GitHub Issue #2：
https://github.com/yy3413230124-cell/fde-case-factory/issues/2

解阻只需要找回已确认的原始文件并核验版本、来源、完整性和 SHA-256；不需要重新讨论已经确定的产品方向。

## 8. 当前里程碑状态

| 里程碑 | 状态 | 事实 |
|---|---|---|
| M0-A 仓库初始化、历史仓库审计、选择性参考迁移 | PASS | PR #1 已合并；153 条 GitHub 资产与 11 个 Library ZIP 已审计 |
| M0-B Factory V1.0 设计基线冻结 | BLOCKED | 原始设计文件尚未找到；Issue #2 跟踪 |
| 正式 Workspace / WorkflowRun 等 Schema | BLOCKED | 不用旧 Harness Schema 冒充 |
| Factory 活动 Skill Registry | BLOCKED | 21 个历史 Skills 与 7 个动效候选均未激活 |
| M1 Workspace / CLI / 文件审计 / 状态与恢复 | BLOCKED | 核心文件结构、状态和命令合同必须从批准基线推导 |

当前 main 分支的保护状态为 protected=false。自动化资产审计 CI 已运行成功，但 GitHub 分支保护尚未强制要求 PR 和状态检查；这是仓库治理观察项，不代表本轮已配置分支保护。

## 9. 下一步执行条件

1. 找回并提供已批准的 Factory V1.0 原始设计文件。
2. 对原件核验版本、来源、完整性和 SHA-256，原样入库。
3. 形成设计基线 Commit，并确认六阶段、Workspace/Run、CLI、Schema、Skills 路由和质量门禁合同。
4. 按基线开始 M1；从历史 PR #20–#22 中仅提取经核验且不冲突的恢复、原子写入、幂等和测试原语。
5. 每项实现提交代码、自动化测试和恢复验证证据；不以历史分支测试替代新系统测试。

**本轮结论：M0-A 已完成；M0-B 与 M1 因正式设计基线原件缺失而保持 BLOCKED。没有通过虚构设计文档或复制旧 Harness 合同来制造进度。**
