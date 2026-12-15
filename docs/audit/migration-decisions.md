# 历史资产迁移决策

**当前物理迁移状态：** 八批共 153 条迁移记录已进入 `references/`，对应 141 个唯一源文件版本、139 个唯一字节内容；12 条为同源分类镜像。153/153 源与目标 Git blob SHA、字节数及修正后的原始字节 SHA-256 全部一致。79 项错误 SHA-256 元数据已修正，历史来源仓库未修改。Work 样板的 34 条原始 provenance SHA 声明全部匹配。

## 1. 已批准进入迁移候选队列

| 资产 | 目标位置（暂定） | 迁移方式 | 限制 |
|---|---|---|---|
| Portfolio PR #4 城市规划/工厂三维基准 | references/visual-benchmarks/ | 选择文章策划、provenance、proof、代表性 SVG 与 PDF 页面预览 | 保留 PR 分支 Commit；标记为 candidate，不标为 Gold |
| Vehicle V5.1 R2 G9 报告与真实 Chromium 截图 | references/ui-benchmarks/vehicle-review-v5.1-r2/ | 选择报告、桌面/移动截图、版本锁定记录 | 仅作为产品/UI 与验收参考；文章图注写法不作为模板 |
| Vehicle V5.2 候选门禁与文章策划 | references/case-benchmarks/vehicle-review/v5.2-candidate/ | 30 项候选文章、需求矩阵、评审、交付与视觉证据；另有 6 项选定文档镜像到 negative-cases/ | 必须标记 G9/G10 BLOCKED；候选目录与负面案例索引分开，不重复计入唯一源资产 |
| 跨境物流智能装车 | references/case-benchmarks/cross-border-loading/ | 11 项文章、复现、来源元数据、HTML 与 Node 源码已迁移并复验 | candidate；保留非便携 visualize: 引用、合成数据和未现场验证边界 |
| Work 城市选址 / 工厂三维样板 | references/teaching-benchmarks/ | 41 项文章、写作方法、逐图策划、SVG、PDF 页面预览、实验与证据资产已迁移 | candidate；源 PR #4 仍为 Draft；34/34 来源哈希声明匹配当前文件，文章引用的部分图片仍未随源 PR 同步 |
| 旧 Harness Skills | references/legacy-skills/ | 21 个本地 Skills + 4 项注册/外部来源说明已迁移 | 历史参考；旧路径/Schema/门禁需映射，新系统未激活 |
| 旧 Harness 规范与操作手册 | references/legacy-standards/ | 7 项真实性/执行/安全/历史规范/操作手册已迁移 | 历史参考；原则可复用，旧运行合同不继承 |
| 车辆材料审核 V5.1 / V5.2 | references/case-benchmarks/vehicle-review/、references/negative-cases/vehicle-review-v5.2/ | 58 条迁移记录、46 个唯一源文件版本；12 条为明确登记的同源分类镜像 | V5.1 R2 G9 为历史签收；V5.2 仍 9/11、G9/G10 BLOCKED；不拼接状态 |
| 旧 Harness 视觉决策与负面 RCA | references/legacy-decisions/、references/negative-cases/ | 第一批 6 项已完成物理迁移；清单记录源/目标 SHA-256 与迁移 Commit | 已迁移文件仅作历史参考，不直接成为 V1.0 活动规范 |
| 旧 Harness PRD / 总体架构 / 治理提案 | references/legacy-design/fde-case-harness/ | 第四批 5 项历史设计文件已迁移并复验 | 产品身份和实现合同属于旧 Harness；PROPOSED 文档不升格为批准决策 |
| Library 案例 ZIP | docs/audit/library-package-audit.json、docs/audit/library-content-audit.md | 11/11 ZIP SHA-256 与 CRC 通过；613 个成员、无危险路径；已逐包审查案例、测试、视觉、Skills、许可与本地引用 | 原件仍在 Library；不整包导入；3 个负面案例摘要与 7 个动效 Skill 候选索引已迁移，其他候选保留原件 |
| 外部动画 Skills | skills/external/ | 注册 upstream、commit、license 和用途，不默认复制代码 | 11 项 Skills 来自外部锁定包，按 MIT 许可与依赖边界逐项处理 |

## 2. 明确不整体迁移

- 整个 fde-case-harness 仓库：包含旧 12 阶段、20 任务、12 Schema、21 Skills 与多层治理，不是新系统的可直接模板。
- 整个 Vehicle V5.2 PR #5 分支：486 个变更文件、约 214 MB 仓库体量，且 G9/G10 未签收。
- 整个 Infographic Design Harness 大型 ZIP：该工程 P0-2 正式渲染阻断，不能作为生产运行时。
- 所有 Library ZIP 一次性批量导入：会把候选、未验收和范围不清的项目混入正式规则库。
- 旧 G0–G10 与 S0–S11 工作流：与新六阶段要求冲突。
- 未经逐项审查的全部 21 个内部 Skills：先做注册表映射，不默认启用。

## 3. 迁移前置检查

每个实际复制的资产必须在 docs/audit/asset-manifest.json 中具备：

- 唯一 asset_id
- 来源类型（GitHub / Library）
- 原仓库、分支、Commit、路径，或 Library file_id/version_id
- Git blob SHA（如适用）
- SHA-256（完整 64 位，不允许省略号）
- 文件大小与 MIME/格式
- 许可/来源记录
- 质量类别：positive-reference / candidate / negative-case / deprecated / blocked
- 迁移状态、目标路径、迁移 Commit
- 不迁移原因（如适用）

## 4. 本轮迁移状态

- [x] 新仓库建立。
- [x] 相关 GitHub 仓库、分支、开放 PR 审计。
- [x] 11 个 Library ZIP 包级 SHA-256、CRC、路径安全与重复成员核验。
- [x] Library ZIP 内部内容逐包审计与迁移裁决；不允许整包导入。
- [x] 消防缺图、报价模拟字段冲突、P1-1B 仅任务书三项负面案例摘要已迁移。
- [x] 7 个动效 Skill 候选已登记为 INACTIVE；Remotion 官方 Skill 不复制，OSM/GSAP 许可边界已记录。
- [ ] 其他 Library 候选案例正文、代码和图片的选择性物理迁移；当前均无独立 Gold 签收，原件留在 Library，不冒充正式样板。
- [x] 新旧规范冲突清单（基于当前可见来源）。
- [x] 设计基线来源全范围复核完成；仅找到旧 Harness PRD/架构，已确认不能替代 Factory 基线。
- [ ] 设计基线原件找回与冻结。
- [x] 第一批 6 项历史视觉决策与负面 RCA 已逐项迁移并复验。
- [x] 第二批 11 项跨境物流智能装车候选资产已迁移并复验。
- [x] 第三批 41 项 Work 教学样板、SVG 与 PDF 页面预览已迁移；重新核验 34 条旧 provenance 哈希声明全部匹配。
- [x] 第四批 5 项旧 Harness PRD / 架构 / 治理参考已迁移，不作为新基线。
- [x] 第五批 25 项旧 Skills 与外部来源元数据已迁移，21 个 Skill 完成能力审计。
- [x] 第六批 7 项旧规范与操作手册已迁移并标注合同边界。
- [x] 第七批 52 条车辆 V5.1 R2 / V5.2 候选参考已迁移，历史签收与候选状态分开记录。
- [x] 第八批 6 条 V5.2 负面案例索引镜像已迁移，并标记为 Batch 007 同源副本。
- [x] 153 条记录完成独立完整性复验；79 项 SHA-256 元数据修正、12 组同源镜像和 13 组重复内容 blob 已登记；资产 ID 唯一。

- [ ] 其他视觉基准和代码原语继续逐项审批与迁移。
- [ ] Schema、Skills 活动注册表和目录结构按基线初始化。
