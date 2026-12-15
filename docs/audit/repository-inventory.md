# GitHub 仓库与分支审计

**审计日期：** 2026-12-15  
**审计范围：** 当前 GitHub 连接可访问的 9 个仓库；检查相关仓库的默认分支、重要分支、开放 PR 和代表性资产。历史仓库未被修改。

## 1. 直接相关仓库

| 仓库 | 分支 / Commit | 已核验内容 | 处理结论 |
|---|---|---|---|
| [fde-case-factory](https://github.com/yy3413230124-cell/fde-case-factory) | M0 merge commit 597d322a0c36c2111027e578558a1f8e7bbbac9f | Private；PR #1 已 squash 合并；153 条 GitHub 资产、11 个 Library ZIP 内容审计、3 个负面案例摘要、7 个 INACTIVE 动效 Skill 候选索引；M1 blocker Issue #2 | 唯一正式开发入口；设计基线、核心 Schema 和 M1 仍 BLOCKED |
| [fde-case-harness](https://github.com/yy3413230124-cell/fde-case-harness) | main @ 107f47ece694fbdfbf925c4898046b2bbb89bd43 | 189 个 tree entries、130 个 blob、11 个 JSON Schema（schemas/ 下另有 README）、21 个 Skills、20 个默认任务、S0–S11 共 12 个阶段；版本文件为 0.1.0 | 核心历史 Harness。只读审计，不整体复制 |
| [fde-case-portfolio](https://github.com/yy3413230124-cell/fde-case-portfolio) | main @ a62c5ea7dbd2dd5f... | 组合项目索引与车辆审核项目记录 | 历史 Portfolio。保留为来源，不作为新 Factory 的必需运行组件 |
| [fde-case-portfolio](https://github.com/yy3413230124-cell/fde-case-portfolio) | backup/export-20261215 @ c6b34d98e9794c17460aeb7cc82db11dbcee8666 | 另含跨境物流智能装车外部资产，12 个文件 | 可追溯的案例来源分支 |
| [fde-case-portfolio PR #4](https://github.com/yy3413230124-cell/fde-case-portfolio/pull/4) | work-teaching-benchmarks @ b53310434ca0d75461b51c1b79a12b9ff3ce1e66 | 41 个变更文件、8,150 行新增；城市规划与工厂三维产线教学基准包 | Draft/Open；内容可作候选参考，不能标为正式发布 |
| [fde-vehicle-review](https://github.com/yy3413230124-cell/fde-vehicle-review) | main @ e16a433a8210befb0ae7bc21fa039868fd72fde3 | 主分支仅 15 个 tree entries；保留旧交接元数据 | 主分支状态不完整，不能单独代表最新候选 |
| [fde-vehicle-review PR #5](https://github.com/yy3413230124-cell/fde-vehicle-review/pull/5) | work/v5.2-fde-article-20261212 @ d55b0faa96ae16e5c3e13cf35d55db7fdbfbca80 | 486 个变更文件、182 个提交；候选分支含 591 个 tree entries | G0–G8 有通过记录；G9/G10 BLOCKED；不得作为正式发布案例 |

## 2. fde-case-harness 的重要未合并分支

| PR | 分支 | Commit | 审计结论 |
|---|---|---|---|
| [#19 AgentTeams integration](https://github.com/yy3413230124-cell/fde-case-harness/pull/19) | integration/agentteams-live | 68601456211d057968dac892610265a8b844a043 | Draft。Manager/Workspace 合同有进展；Worker 执行、独立评审、恢复等能力未完整验收 |
| [#20 recoverable execution](https://github.com/yy3413230124-cell/fde-case-harness/pull/20) | feat/recoverable-case-execution | cf0a3fad0ccc8790e22a5615fed1dfbbb5c01cb0 | Open。包含恢复、幂等和任务请求机制；可复用候选，不是 V1.0 设计基线 |
| [#21 recovery CI acceptance](https://github.com/yy3413230124-cell/fde-case-harness/pull/21) | fix/recovery-ci-acceptance | 386d11bca96cf1cce128238e658ee24209552dba | Draft。Ubuntu 80 项通过；Windows 18 项通过、1 项跳过 |
| [#22 G8 candidate path](https://github.com/yy3413230124-cell/fde-case-harness/pull/22) | fix/g8-review-candidate | ec1e541fa841c29203bb84d4070ee77ad065cc1d | Draft。Ubuntu 81 项通过；Windows 19 项通过、1 项跳过；浏览器合同测试仍有平台限制 |

PR #21 的 Actions Run：49236866012。PR #22 的 Actions Run：49239834433。以上是历史分支测试证据，不是新仓库测试结果。

## 3. 车辆审核版本边界

- [V5.1 R2 acceptance 分支](https://github.com/yy3413230124-cell/fde-vehicle-review/tree/acceptance/v5.1-r2)，Commit a29726a8a17dd3bf337d2a5c7cd4afd6224e501c：存在 G9 92/100 的历史签收报告及真实 Chromium 截图。报告中的评审身份信息较弱，且文章的图注/免责声明写法不符合当前读者文章偏好；因此仅作为工程证据和产品界面参考，不直接作为文章模板。
- V5.2 候选分支把 Harness pin 更新到 107f47e...；车辆仓库当前 main 的 .fde/harness-lock.yaml 仍指向旧 f08d5ba...。这是一项主分支交接同步缺口。
- V5.2 的 G9/G10 仍未签收，不能继承 V5.1 的 92 分。

## 4. 其他可访问仓库筛查

当前连接可访问的其他仓库包括 123、agent_learning、ai-pm-interview、liangguangnian-site、desktop-tutorial。对这些仓库执行 FDE 关键词代码检索，未发现与 Case Factory 直接相关的代码或规则资产；desktop-tutorial 为空。

## 5. 版本命名核验

在当前可访问 GitHub 仓库、分支和 Project/Library 检索范围内，未找到明确命名为 FDE_Case_Factory_V2.1 或 FDE Case Factory V3 的独立仓库/完整升级包。当前最接近的历史系统是名为 fde-case-harness 的 0.1.0 Harness，不应擅自把它重命名为 V2.1 或 V3。


## 6. 新仓库 M0 合并后的状态（2026-12-15）

- 新仓库 main 当前 Commit：597d322a0c36c2111027e578558a1f8e7bbbac9f。
- PR #1（audit/first-asset-migration-2026-12-15）已通过 GitHub squash merge 合入 main；迁移分支保留为审计来源。
- main 已包含 153 条 GitHub 历史资产记录、Library 11 ZIP 内容审计、3 个 Library 负面案例摘要、7 个动效 Skill INACTIVE 候选索引，以及资产清单 Validator/CI。
- 新仓库的 GitHub Actions Run 49551779683 成功；Validator 报告 153 条迁移记录与 34/34 provenance 声明匹配，8 项单元测试通过。
- Factory V1.0 原始设计文档仍未找到；M0 的设计基线、核心 Schema、活动 Skill Registry 和 M1 继续 BLOCKED。
