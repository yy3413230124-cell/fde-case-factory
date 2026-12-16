# FDE Case Factory｜整体项目状态

- 状态快照：2026-12-16
- 正式仓库：`yy3413230124-cell/fde-case-factory`
- 唯一正式基线分支：`main`
- M4 系统实现基线 Commit：`5cd8a452abdd9e85dcd537d5861d7f9e2401e2a6`（已合并到 main；main 后续另有项目状态文档提交）
- 当前执行分支：`codex/fresh-m5-rebuild`
- 当前执行 Issue：[#25 Codex｜M5 四案例从零重制与 Factory 正式出版验收](https://github.com/yy3413230124-cell/fde-case-factory/issues/25)

> 本文件是跨 ChatGPT、Codex、Claude Code 的整体项目状态入口。若本文件与旧聊天总结、旧 PR 描述或历史报告冲突，以当前 GitHub 正式分支、最新提交、开放 Issue 和本文件的状态边界为准。每次里程碑变化后更新本文件。

## 1. 项目总目标

建设 FDE Case Factory V1.0：一套本地优先、文件驱动、由 CLI、外部 Agent 和专业 Skills 协作的 FDE 教学案例策划、视觉生产、数字出版与质量验收系统。

最终要证明的不只是系统代码能够运行，而是它能把不同领域的项目资料转化为高质量、技术可信、视觉专业、可编辑、可阅读、可出版的完整 FDE 教学案例，并且生产过程可恢复、可复现、可审计。

## 2. 整体里程碑状态

| 里程碑 | 范围 | 当前状态 | 说明 |
|---|---|---|---|
| M0 | 仓库初始化、历史资产审计、V1.0 设计基线 | COMPLETE | 正式仓库、PRD、资产审计和迁移记录已建立 |
| M1 | Workspace、CLI、资料审计、状态与恢复 | COMPLETE | 基础工作区与 CLI 能力已进入正式主分支 |
| M2 | 文章/视觉策划、Schema、Skills 路由、Context Packer、Agent Task Packet | COMPLETE | 基础策划和任务包能力已进入正式主分支 |
| M3 | Markdown → HTML / PDF 数字出版 | COMPLETE | PR #19 已合并；独立出版验收记录为 PASS |
| M4 | 自动化出版质量引擎 | COMPLETE | PR #21 已合并；Windows / Ubuntu 双平台 CI 与独立验收通过 |
| M5 | 四案例全新制作 + Factory 端到端生产验证 | IN PROGRESS / CODEX EXECUTION NOT YET VERIFIED | Issue #25 已建立，执行分支已建立；尚无可核验的四案例制作成果提交 |
| M6 | 新项目完整六阶段生产验证、V1.0 最终验收与发布 | NOT STARTED / BLOCKED BY M5 | 必须在 M5 四案例完成人类最终验收后进入 |

M0–M4 表示工厂基础系统里程碑已完成，不代表最终教学作品已通过人类验收。M5 不能用历史案例的旧 PASS、旧截图或旧出版物抵扣。

## 3. 系统建设现状

| 系统模块 | 当前状态 | 边界 |
|---|---|---|
| 产品定义与总体架构 | COMPLETE | 以 `docs/product/FDE_CASE_FACTORY_PRD_V1.0.md` 为基线 |
| GitHub 统一事实源 | COMPLETE | 本仓库为唯一正式开发与规则维护入口 |
| 历史资产审计 | COMPLETE（已审计范围） | 153 条迁移记录；历史资产仅按其审计分类作参考 |
| Workspace / CLI | COMPLETE（M1） | 本地文件驱动，不依赖聊天记忆保存运行状态 |
| 策划与任务管理 | COMPLETE（M2） | 结构化项目资料、文章/视觉策划、任务包 |
| Skills | AUDIT COMPLETE; HOST EXECUTION MUST BE VERIFIED | 历史 21 个 Skills 已审计为只读参考；不等于全部已在 Codex 环境安装或激活 |
| HTML / PDF 出版 | COMPLETE（M3） | Markdown 为唯一正文源；HTML 与 PDF 独立出版 |
| 自动化出版 QA | COMPLETE（M4） | 自动检查不能替代文章、业务、视觉的人类评审 |
| 跨 Agent 同步 | PARTIAL | GitHub 文件、Issue、分支和 PR 是同步接口；不声称聊天记忆自动互通 |
| 四案例全新生产 | NOT YET VERIFIED | 由 Codex 在 M5 执行 |
| M6 完整生产验证 | NOT STARTED | M5 人类验收后执行 |

## 4. M5 当前执行状态

### 4.1 四个案例

1. 三维 CAD 标准件库
2. QUOTELAB 非标制造智能报价
3. 城市规划选址
4. PCB Atlas 三维检修图谱

四个案例的当前新制作状态均为：**尚无可核验的新制作成果提交**。历史版本中曾经存在的自动化测试、浏览器回归、评审或 PDF 不计入本轮完成度。

### 4.2 执行入口

- Issue：[#25](https://github.com/yy3413230124-cell/fde-case-factory/issues/25)
- 执行分支：`codex/fresh-m5-rebuild`
- 执行分支起始基线：M4 正式合并 Commit `5cd8a452abdd9e85dcd537d5861d7f9e2401e2a6`
- Codex 任务书：[`docs/handoff/CODEX-FRESH-M5-REBUILD.md`](https://github.com/yy3413230124-cell/fde-case-factory/blob/codex/fresh-m5-rebuild/docs/handoff/CODEX-FRESH-M5-REBUILD.md)
- 旧 PR #24：已关闭且未合并；不作为本轮制作基线。

### 4.3 绝对禁止的复用方式

用户已经明确判定此前的历史文章、产品 UI、原型、图片、图示、浏览器截图、HTML、PDF 为不合格的待改造对象，而不是可继承的成品。

因此：

- 不得将任何历史文章、UI、原型、代码、CSS、图示、截图、HTML、PDF 复制或修改后作为本轮新作品。
- 不得以旧图换色、裁切、改字体、重新排版等方式冒充全新视觉设计。
- 不得把旧版本测试、旧评审、旧 PASS 作为本轮验收证据。
- 不得继续在 PR #24 或旧 M5 产物上修补来形成新作品。
- 四个原始输入包只读；仅用于重新提取和核验业务需求、约束、技术事实、原始数据口径。不得把其中的旧成品当作模板、源作品或交付内容。
- 本仓库 M4 正式基线中的 Factory 系统代码、CLI、Schema、出版和 QA 能力是当前系统本身，可以作为工厂运行基础；这与禁止复用历史案例成品不同。
- 所有新文章、产品实现、视觉源文件、浏览器截图、HTML、PDF 必须在本轮新工作区中重新制作、重新运行和重新验收。

### 4.4 每个案例应有的交付

按 V1.0 六阶段流程生产，交付至少包括：

- `case.yaml`、`evidence.yaml`、`source-index.json`
- `editorial-plan.md`、`visual-plan.yaml`
- 全新 `article.md`
- 按项目需要新建的可运行 `prototype/`
- 可编辑视觉源文件与最终导出图
- 从本轮正文生成的 HTML、PDF
- 本轮真实 Chromium 操作截图与日志
- 自动化测试结果和 PDF 逐页检查证据
- 视觉、业务、文章、工程/证据独立评审
- `qa-report.md`、`manifest.json`、`SHA256SUMS`
- 完整案例 ZIP

四案例完成后还需提交 M5 总报告和总交付 ZIP。

## 5. 生产流程基线

六阶段是固定生产主流程：

1. 资料审计与内容理解
2. 文章策划与内容架构
3. 视觉策划与艺术指导
4. 内容与视觉并行生产
5. HTML / PDF 数字出版
6. 独立验收与正式交付

不得擅自增加主阶段，不得为了自动化数量扩大产品范围。重要视觉任务遵循 Skill First；真实产品截图必须来自真实代码在真实浏览器中的运行。文章采用项目叙事与技术密集表达结合，正文不堆叠资料说明、来源声明或免责声明。

## 6. Codex 与 ChatGPT 的职责

- Codex：负责读取任务、执行 M5 工程与内容生产、运行测试、生成出版物、修复问题、提交代码和证据。
- ChatGPT：负责整体架构决策、项目状态审计、跨阶段协调、独立评审和最终人类验收前的质量审查。
- GitHub：保存双方都能读取的正式状态、任务、规则、证据和交付物。
- 不假设 Codex 能读取 ChatGPT 私有聊天记忆；未写入仓库的决定不得视为已同步。

## 7. 进入 M6 的门槛

以下条件全部满足之前，不进入 M6：

- 四个案例均完成全新生产和各自完整交付。
- 四个案例的自动化、真实浏览器、HTML/PDF 和独立评审证据齐全。
- M5 总报告和总交付 ZIP 完成。
- 用户本人完成人类最终验收。
- 任何未通过项已整改并重新验证；不得以旧成果替代。

M6 再选择一个新的代表性项目，验证 Factory 六阶段完整闭环、跨项目适配、Skills 路由、任务恢复、质量稳定性和生产成本，并据此决定 V1.0 是否正式发布。

## 8. Codex 每次接手必须执行

1. 先读取本文件、根目录 `AGENTS.md`、PRD V1.0、Issue #25 和 Codex 任务书。
2. 检查当前分支、HEAD、工作区状态和远端差异。
3. 不从聊天记录或旧 M5 产物猜测当前状态。
4. 只以新提交、真实执行日志、真实截图、可打开的 HTML/PDF 和哈希清单更新进度。
5. 每轮将完成项、未完成项、阻塞、证据路径和下一步写回 GitHub。
6. 任何里程碑状态变化都同步更新本文件和 README；禁止只在聊天中宣布完成。

## 9. Codex 本地同步命令

当前远端执行分支包含 Codex 任务书提交，而 main 后续增加了项目状态同步文档；两条分支存在分叉。先检查本地工作区干净，再把 main 合并进执行分支：

```bash
cd ~/projects/fde-case-factory
git fetch origin --prune
git switch codex/fresh-m5-rebuild 2>/dev/null || git switch --track -c codex/fresh-m5-rebuild origin/codex/fresh-m5-rebuild
git status --short --branch
git merge --no-edit origin/main
git status --short --branch
```

若工作区有未提交修改，先检查并妥善保存；若合并冲突，停止并逐项审查。禁止 `git reset --hard`、强制覆盖、强推或删除任务书提交。合并成功后，确认 `docs/PROJECT-STATUS.md`、`AGENTS.md`、README、PRD 和 M5 任务书均可读取。

---

**当前一句话状态：FDE Case Factory 的 M0–M4 基础系统已完成；M5 四案例全新制作已建立 Codex 任务入口但尚无可核验制作成果；M6 与 V1.0 正式发布等待 M5 和人类最终验收。**
