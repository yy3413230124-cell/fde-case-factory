# FDE Case Factory

FDE Case Factory 是 FDE 教学案例的本地优先、文件驱动生产系统。本仓库是系统的唯一正式开发入口和规则维护入口。

> 当前状态：M0–M3 已完成；M4 出版质量引擎已通过独立验收并随 PR #21 合并。M5 仍为 PARTIAL：三维 CAD 标准件库、QUOTELAB、PCB Atlas 已完成真实 Chromium 产品回归及独立视觉/业务/文章评审，可分别签收；城市规划选址的 Node 24 / npm / API / 几何 / PDF 回归，以及 Factory CLI 四案例出版 QA 尚未完成。PR #24 保持 Draft，不合并、不提前进入 M6。系统已具备六阶段工作区、资料审计、结构化合同、Skill 路由、阶段化上下文打包、Agent 任务包、Markdown → HTML / PDF 出版及自动化质量检查能力。正式设计基线见 [FDE Case Factory PRD V1.0](docs/product/FDE_CASE_FACTORY_PRD_V1.0.md)。旧 Harness 的阶段、Schema、CLI 和 Skills 注册合同不作为新系统合同。

## 已确认的项目边界

- 本仓库 `yy3413230124-cell/fde-case-factory` 是新的正式仓库。
- 历史仓库保持只读；只审计、引用和迁移经过批准的资产，不直接修改历史仓库。
- 系统采用本地优先、文件驱动、CLI、外部 Agent 和专业 Skills 的方向。
- GitHub 是跨 Agent 的统一事实源；本地 Workspace 是执行与恢复环境。
- 生产流程为六阶段；阶段定义必须以已确认的 V1.0 设计基线为准，不从旧 Harness 的 12 阶段流程推导。
- 历史资产必须记录来源、分支、Commit、路径、SHA-256、授权/许可和迁移状态。
- 候选资产、自动化测试通过、独立评审通过、人工正式签收是不同状态，不得混用。

## 审计入口

- [GitHub 历史仓库清单](docs/audit/repository-inventory.md)
- [历史资产分类清单](docs/audit/asset-inventory.md)
- [Library ZIP 包级完整性审计](docs/audit/library-package-audit.json)
- [Library ZIP 内部内容审计与逐包裁决](docs/audit/library-content-audit.md)
- [新旧规范冲突裁决](docs/audit/conflict-resolution.md)
- [迁移决策与状态](docs/audit/migration-decisions.md)
- [FDE Case Factory V1.0 正式产品基线](docs/product/FDE_CASE_FACTORY_PRD_V1.0.md)
- [M3 数字出版与安装包验收记录](docs/qa/M3-ACCEPTANCE.md)
- [M4 出版质量引擎独立验收记录](docs/qa/M4-ACCEPTANCE.md)
- [迁移资产来源与完整性清单](docs/audit/asset-manifest.json)
- [迁移资产 SHA-256 独立复核报告](docs/audit/asset-sha256-audit.json)
- [历史参考资产使用边界](references/README.md)
- [旧 Harness PRD 与架构历史参考](references/legacy-design/fde-case-harness/README.md)
- [跨境物流智能装车候选案例](references/case-benchmarks/cross-border-loading/README.md)
- [Work 教学样板与视觉基准](references/teaching-benchmarks/README.md)
- [教学样板来源哈希复核报告](docs/audit/provenance-integrity-report.json)
- [21 个历史 Skills 能力审计](docs/audit/skills-inventory.md)
- [动效 Skills 候选索引（全部 INACTIVE）](references/skill-candidates/motion/README.md)
- [Library 负面案例：消防缺图](references/negative-cases/library/fireplan-broken-hero.md)
- [Library 负面案例：报价模拟标记冲突](references/negative-cases/library/quote-simulation-flag.md)
- [Library 负面案例：P1-1B 只有任务书](references/negative-cases/library/p1-1b-task-brief-only.md)
- [资产审计 Validator](scripts/validate_asset_audit.py)
- [旧 Harness Skills 参考目录](references/legacy-skills/README.md)
- [旧 Harness 规范与操作手册](references/legacy-standards/README.md)
- [车辆材料审核 V5.1 / V5.2 版本化案例](references/case-benchmarks/vehicle-review/README.md)

## 开发原则

1. 先确认事实和来源，再迁移；不按文件名推断价值。
2. 不复制整个旧系统，不把历史流程、规则和 Skills 简单叠加。
3. 不用新增补丁掩盖架构冲突；架构变化必须有 ADR。
4. 原型必须由真实代码运行，并在真实浏览器中验证；图片生成不能替代产品界面。
5. 文章以项目故事和实际交付为主线，技术解释服务于读者理解，不写成源码盘点报告。
6. 视觉作品不叠加内部审计、授权、来源或免责声明文字；来源和许可记录进入内部 provenance。
7. 不采用固定 3:4 画布作为所有页面的默认布局；按内容与设备响应式设计。

## 当前开发状态

| 里程碑 | 状态 |
|---|---|
| M0 历史资产审计与 V1.0 设计基线 | 已完成 |
| M1 Workspace / CLI / 文件审计 / 状态与恢复 | 已完成 |
| M2 策划与视觉任务管理 | 已完成 |
| M3 Markdown → HTML / PDF 数字出版 | 已完成 |
| M4 出版质量引擎 | 独立验收 PASS；Windows / Ubuntu 双平台 CI 通过；PR #21 已合并 |
| M5 历史案例回归验证 | PARTIAL（三案例真实产品浏览器回归与独立评审 PASS；城市规划 Node 24 运行及 Factory CLI 四案例出版 QA 待完成） |
| M6 V1.0 完整生产验证 | 未开始 |




## M5 四案例历史回归

- [M5 回归计划](docs/qa/M5-REGRESSION-PLAN.md)
- [M5 四案例执行报告](docs/qa/M5-REGRESSION-REPORT.md)
- [M5 本地复跑手册（Windows / WSL / Linux）](docs/qa/M5-LOCAL-REPLAY.md)
- [QUOTELAB 打包修复补丁](docs/qa/patches/QUOTELAB-M5-packaging-fix.patch)
- [QUOTELAB 证据口径修正补丁](docs/qa/patches/QUOTELAB-M5-claims-correction.patch)
- [CAD 18 项实时 API 回归脚本](scripts/m5/cad_api_smoke.py)
- [QUOTELAB 12 项实时 HTTP 回归脚本](scripts/m5/quotelab_http_smoke.py)
- [CAD API 回归结果](docs/qa/evidence/M5-CAD-API-2026-12-16.json)
- [QUOTELAB API 回归结果](docs/qa/evidence/M5-QUOTELAB-API-2026-12-16.json)
- [四案例 Factory QA 结果](docs/qa/evidence/M5-FACTORY-QA-2026-12-16.json)

当前 M5 仍为 PARTIAL：CAD、QUOTELAB、PCB Atlas 三个案例已完成真实 Chromium 产品交互、整改复验、独立视觉/业务/文章评审及证据归档；城市规划选址仍需完成 Node 24 / npm 依赖安装、API / sensitivity / 新几何核验与 PDF 出版；Factory CLI 四案例的浏览器、PDF 和出版 QA 尚待完成。
## CLI（当前已实现）

```bash
fdecase init smart-logistics-loading --type technical
fdecase audit ./workspaces/smart-logistics-loading
fdecase status ./workspaces/smart-logistics-loading
fdecase resume ./workspaces/smart-logistics-loading
fdecase validate ./workspaces/smart-logistics-loading
fdecase context ./workspaces/smart-logistics-loading editorial
fdecase task ./workspaces/smart-logistics-loading editorial --host manual
```

M2 的 `validate`、`context` 和 `task` 已通过跨平台验收。


## 数字出版（M3 已完成）

安装开发依赖并准备 Chromium：

```bash
python -m pip install -e ".[dev]"
python -m playwright install chromium  # Linux 可使用 --with-deps
```

从唯一正文源生成两种出版物：

```bash
fdecase render html ./workspaces/my-case
fdecase render pdf ./workspaces/my-case
```

- HTML：`publication/html/index.html`
- PDF：`publication/pdf/article.pdf`

HTML 和 PDF 均由 `article.md` 生成；本地图片会复制到出版目录，缺失或越界引用会被拒绝。

## 出版质量检查（M4）

安装质量检查依赖并准备 Chromium：

```bash
python -m pip install -e ".[qa]"
python -m playwright install chromium
```

开发和测试环境如需同时安装 pytest / Ruff，请使用 `python -m pip install -e ".[dev,qa]"`。

执行出版质量检查：

```bash
fdecase qa ./workspaces/my-case
```

质量引擎会检查正文结构、本地链接与图片、SVG 和栅格图片、桌面端与移动端 Chromium 渲染、PDF 页面及交付文件，并生成 `qa-report.md` 和浏览器 / PDF 截图证据。
