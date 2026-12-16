# M5 历史案例回归执行报告

- 执行日期：2026-12-16
- 状态：**PARTIAL — 三维CAD / QUOTELAB / PCB Atlas 三案例已完成真实浏览器验收与独立验收（见 §8）；城市规划选址与 Factory PDF/QA 回归仍待完成，M5 暂不签发整体 PASS**
- Factory 基线：M4 合并提交 `5cd8a452abdd9e85dcd537d5861d7f9e2401e2a6`
- M5 分支：`feat/m5-historical-case-regression-2026-12-16`
- 执行环境：Python 3.13.5；Node.js 22.16.0；系统 Chromium；当前宿主浏览器策略禁止所有 URL 导航。

## 1. 输入包完整性

四个原始 ZIP 均来自 Personal Library，只在隔离工作区解压和执行；没有把原始 ZIP、第三方图片或大体积原型复制进公开仓库。

| 案例 | ZIP 大小 | SHA-256 | ZIP 条目 | 解压大小 | CRC |
|---|---:|---|---:|---:|---|
| 三维 CAD 标准件库 | 6,626,015 B | `cc604759eda85c6f65f6d5cfb6b2a98c97c56b54857004ce6e47845da3a74f77` | 139 | 8,657,241 B | PASS |
| QUOTELAB | 3,514,617 B | `1e2d895c1d702862ca29b6a4c69fdb41f6a5f2c1801c693b78cd1fa3571bec1e` | 66 | 4,835,424 B | PASS |
| 城市规划选址 | 72,929,843 B | `bf2e23991233915e355a02999fb31fe30fa3f8bc8c7659facea082b154f2149a` | 121 | 83,796,029 B | PASS |
| PCB Atlas | 3,299,658 B | `8f82d4b1aede23d3bbc12ba56401da423204a2c09a427cae8d6f6b281fc4beaa` | 27 | 6,270,133 B | PASS |

四个 ZIP 均未发现符号链接或路径穿越成员。

## 2. Factory 工作区回归

使用当前 Factory CLI 为四个案例分别建立独立 Workspace，并将原始包作为只读来源资产纳入审计。

| 案例 | 审计文件数 | 审计字节数 | 合同 validate | 六阶段 context | 六阶段 task packet | HTML render |
|---|---:|---:|---|---|---|---|
| CAD | 139 | 8,657,241 | PASS | 6/6 | 6/6 | PASS |
| QUOTELAB | 66 | 4,835,424 | PASS | 6/6 | 6/6 | PASS |
| 城市规划 | 121 | 83,796,029 | PASS | 6/6 | 6/6 | PASS |
| PCB Atlas | 27 | 6,270,133 | PASS | 6/6 | 6/6 | PASS |

四个出版 HTML 的本地图片和链接目标均通过静态存在性复核；CAD 的 CSV 下载链接和 PCB 的离线 HTML 原型链接现已随出版目录一同复制，不再指向仅存在于 Workspace 的文件。

## 3. 案例专项结果

### 3.1 三维 CAD 标准件库

- `tests/test_model.py` 与 `tests/ai_counterexample.py`：PASS。
- 本地服务 API：18 项独立检查 PASS，覆盖规格边界、46/47 mm 冲突、冲突不生成快照、锁定、CSV 导出、草稿发布、角色可见性与 SQLite 重启持久化。
- SQLite 重启复核：PASS；H-001 快照与已发布目录状态在服务重启后保留。
- 已有文章 HTML / PDF 静态复核：PDF 6 页，无空白页。
- Factory HTML：6 个标题、7 张 Markdown 图片、1 个本地 CSV 链接；发布目录包含 CSV。
- 本轮 Chromium 产品浏览器 E2E：BLOCKED，见第 4 节。

### 3.1.1 CAD API 本轮新增 18 项检查

在独立 SQLite 临时库上重新启动本地服务并执行 18 项 API 断言，全部通过。可复跑脚本为 `scripts/m5/cad_api_smoke.py`，结果 JSON 可单独归档。覆盖健康检查、3 个发布规格、48/47/46/空值边界、46 mm 冲突拒绝且不生成快照、47 mm 锁定、H-001 读取与 CSV 快照、工程师禁止创建草稿、管理员创建/查看/发布草稿、工程师发布后可见，以及服务重启后的 SQLite 持久化。测试数据库 SHA-256：`f06c4c3a0894d2b3dc110018cc64492a384367c834a60cb0b55a54edd13ccbe9`。

### 3.2 QUOTELAB

- `tests/test_api.py` + `tests/test_review_boundaries.py`：9/9 PASS（在隔离副本补齐 README 入口后）。
- 原始算法 `test_solution.py`：6/6 PASS。
- 固定数据集：600 条合成询价；150 条训练/校准、450 条留出评测；数据文件 SHA-256：`5e62ff1cd8a7e8effb55bd4ef92ae360f7b4c26f3b79bf85630d883d7daccabd`。
- 实际复跑 MAPE：老师傅基线 58.4%；规则库 13.2%；飞轮 k=30 为 13.9%；k=80 为 9.9%；k=150 为 9.2%。
- 真实 Uvicorn + SQLite API：12 项检查 PASS，覆盖报价、低置信复核、派生询价、候选模型不自动启用、评测和 SVG/PNG 资源入口。
- 文章构建：使用包内历史浏览器 JSON 与截图重建阅读 HTML；新旧 HTML 字节完全一致，718,659 B，SHA-256 `37a07b0bf3e6e608efdd574b7b454b184fbe9a2793bf625a3200a942873c0be8`。随包 PDF 6 页。
- 复核发现原始 `test_solution.py` 明确构造 200 条合成样本、每条 1 个低置信字段；`human_review_ratio()` 以 6 个字段为分母，实际可复算为 16.7%（1/6）。这是字段送审比例，不是人工工时或总工作量下降。原始 `bench.py` 曾把 `<50%` 送审阈值直接外推为“工作量减少 50%+、响应从天级到秒级”，但本次算法没有测量工时或响应时延。已在第二补丁中修正 README、算法说明、测试注释与 benchmark 输出；修复后 200 条合成字段代理场景显示 16.7%，同时明确不等于工时节省。
- 发现并准备独立修复补丁：缺少根目录 `README.md` 导致 `/readme` 路由测试失败；浏览器验证脚本指向不存在的 `quote-v2/deps`；阅读器构建脚本未创建 `dist/`。补丁已在副本 dry-run、实际应用、编译和测试通过，未覆盖 Library 原件。第一补丁 `QUOTELAB-M5-packaging-fix.patch`：4,024 B，SHA-256 `387f59cfc805185d890212b15d7130d51c4d46341985035b7e83144d534484df`；第二补丁 `QUOTELAB-M5-claims-correction.patch`：4,090 B，SHA-256 `f3f30d51393177370f5b1f8887222c267501f596733e25eaf61d445aace613ea`。两补丁按顺序应用于原始 ZIP 后完成 dry-run 和实际应用；QUOTELAB API / review 测试 9/9、原始算法测试 6/6 均通过，benchmark 复算 MAPE 58.4% / 13.2% / 13.9% / 9.9% / 9.2%，字段送审代理比例 16.7%。

### 3.3 城市规划选址

- `audit/check.py`：PASS；100 个 artifacts、87 个 receipt files 均可解析，但发布门禁仍为 9/11，`release_authorized=false`。这是真实保留的 BLOCKED 状态，不被本轮静态检查覆盖。
- 独立几何核验：PASS；24 行、72 项 hard checks，最大距离差 0.000486598 m，最大面积差 0.000469031 m²。输入是包内已保存的 `evidence/v1/api.json`，不是本轮新 Node 运行。
- `case/build_article.py` 重建文章 HTML 后，`audit/check.py` 仍 PASS，说明重建输出与包内完整性清单一致。
- Node 6 个源文件语法检查、Python compileall：PASS。
- 当前容器只有 Node 22.16.0，没有 Node 24。再次执行 `npm ci --no-audit --no-fund` 超时；日志显示 `registry.npmjs.org` 多个 tarball 请求连续返回 `EAI_AGAIN`。不完整的 `node_modules` 已清理。随后 `node --check` 对全部 `.mjs` 源文件通过，但 `npm test` 因缺少 `polyclip-ts` 无法启动；本轮没有新跑 Node API / sensitivity / app runtime。
- 包内没有 PDF；Factory PDF 生成仍需可用 Chromium。

### 3.4 PCB Atlas

- `build_offline.py` 与 `build_case.py`：PASS。
- 离线原型静态复核：本地 Three.js 资源已内嵌为 data URL，无外部运行依赖。
- 已有阅读版：7 个章节、7 张配图、一个离线原型 iframe；随包 PDF 3 页，静态检查未发现空白页。
- Factory HTML：7 张 Markdown 图片和 1 个本地原型链接；出版目录包含离线原型文件。
- `verify_product.py` 浏览器交互复验：BLOCKED，见第 4 节。


### 本轮补充复核（2026-12-16）

- CAD：`tests/test_model.py` 4/4 PASS；`tests/ai_counterexample.py` 复核 48 / 47 / 46 / 空值四个边界，结果与预期一致。
- QUOTELAB：在应用两份补丁的隔离副本中，API / review 9/9、算法 6/6 PASS；`bench.py` 可重复输出五组 MAPE，并显示 16.7% 字段送审代理比例。没有将它解释为工时节省。
- PCB Atlas：`build_offline.py` 与 `build_case.py` 执行成功；`verify_article.py` 无法启动 Playwright Chromium（默认 headless shell 未安装）。使用宿主机系统 Chromium 仍受 `URLBlocklist=[\"*\"]` 阻断，故不签发新浏览器证据。
- 城市规划：`audit/check.py` 再次得到 100 artifacts、87 receipt files、9/11、`release_authorized=false`；所有 `.mjs` 源文件通过 `node --check`。当前环境仅 Node 22.16.0，无 Node 24；`npm ci` 因 registry DNS `EAI_AGAIN` 超时，产生的部分 `node_modules` 已清理。随后 `npm test` 不具备依赖条件，未宣称通过。
- Factory QA：四份真实 `qa-report.md` 均保留 FAIL；CAD / QUOTELAB / PCB 的旧 PDF 分别完成 6 / 6 / 3 页静态检查，城市规划 PDF 缺失。浏览器失败是宿主策略阻断，不是案例缺陷通过或被修复。

## 4. M4 QA 与浏览器执行阻断

四个 Factory Workspace 的 `fdecase qa` 均已运行。内容结构、Markdown 图片/链接、栅格图片、SVG 检查均完成；CAD / QUOTELAB / PCB 的现有 PDF 分别通过 6 / 6 / 3 页静态页面检查。城市规划没有 PDF，因此报告正确标记 PDF_MISSING。

浏览器检查没有通过，原因是当前执行容器的 Chromium 企业策略 `URLBlocklist: ["*"]`。通过 `FDE_CHROMIUM=/usr/bin/chromium` 指定系统浏览器后，导航 `file://` 和本机 HTTP 仍返回 `net::ERR_BLOCKED_BY_ADMINISTRATOR`。这是宿主机策略阻断，不是产品浏览器测试通过，也不能通过删除策略或更换隐蔽路径来绕过。

因此：本轮没有生成新的 Factory PDF，没有采集新的产品浏览器截图，也没有签发四案例的视觉 E2E PASS。旧 PDF 和历史截图仅用于静态结构/资源检查，未冒充本轮运行证据。

## 5. M5 发现并修复的 Factory 缺陷

**缺陷：**Markdown renderer 只复制图片，不复制本地普通链接。源 Workspace 中存在的 CSV 下载或离线 HTML 原型，在生成的 HTML 发布目录中缺失，造成链接失效。

**修复：**在 M5 分支增加本地链接资源打包，保留 `assets/` 相对路径，复制 CSV / HTML 等目标；拒绝缺失文件、路径穿越、符号链接和不支持的 URL scheme。另增加 `FDE_CHROMIUM` / `CHROMIUM_PATH` 可选可执行文件配置，便于本地使用已安装浏览器，不改变宿主机安全策略。

新增测试覆盖本地下载和产品原型复制、缺失链接拒绝、路径穿越拒绝、浏览器可执行文件选择。`tests/test_publishing.py -k 'not pdf'`：10 passed、2 deselected。排除 `tests/test_qa.py` 与需要 PDF Chromium 的测试后，Factory 本地回归：55 passed、2 deselected。本分支代码提交 `d10adb66bf380e297efe7771643207509b923680` 的 GitHub Hosted Runner 双平台 CI 已通过；后续仅更新 M5 报告/计划文档。Python tests [Run #111](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49700515451)：Windows / Ubuntu 各 72/72、Wheel runtime resources PASS、Ruff PASS。Validate assets and Python package [Run #138](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49700515296)：Windows / Ubuntu 各 72/72、153 条资产记录校验 PASS、Ruff PASS。该 CI 证明 Factory 代码在双平台通过，不替代四个历史案例的浏览器 E2E。

## 6. M5 当前结论与下一步

**M5 尚未完成。** 已完成四个源包的完整性审计、四个 Workspace 合同验证、24 个阶段上下文、24 个 Agent 任务包、四个 HTML 出版、专项算法/API/几何与静态资源检查，并修复了一个真实的出版链接缺陷。

本地复跑命令见 [M5 本地复跑手册](M5-LOCAL-REPLAY.md)。关闭 M5 前仍必须完成：

1. 在不受 `URLBlocklist: ["*"]` 限制的 Windows / WSL / Linux 环境中安装 Playwright Chromium，重跑四个案例的产品浏览器和 Factory QA；设置 `FDE_CHROMIUM` 可指向本机浏览器。
2. 为城市规划安装 Node 24 与锁定依赖，复跑 API、sensitivity 和基于本轮新输出的几何核验。
3. 由 Factory 实际生成至少两份 PDF，并对四案例完成浏览器、PDF 和交付质量门禁；城市规划补齐正式出版 PDF。
4. 独立检查本轮真实截图和文章图文关系；自动测试不替代人工视觉签收。

在以上项目完成前，M5 保持 PARTIAL / BLOCKED，不进入 M6。

## 7. 本轮独立本地复跑（2026-12-16）

本节记录从 Personal Library 原始 ZIP 重新解压后的第二轮隔离复跑结果；没有修改 Library 原件，也没有把历史截图或 PDF 冒充为本轮浏览器 / PDF 产物。

### 7.1 案例工程实际运行

- **CAD：**按仓库 `scripts/m5/cad_api_smoke.py` 的 18 项断言集复跑，18/18 PASS。覆盖健康检查、发布目录、48 / 47 / 46 / 空值边界、冲突锁定拒绝且不生成快照、47 mm 锁定、H-001 读取与 CSV 导出、工程师 / 管理员草稿权限、发布可见性和 SQLite 重启持久化。临时数据库 SHA-256：`f06c4c3a0894d2b3dc110018cc64492a384367c834a60cb0b55a54edd13ccbe9`。
- **QUOTELAB：**两份补丁在隔离副本按顺序应用后，API / review 测试 9/9、算法测试 6/6 PASS；600 条固定种子合成询价的 MAPE 复跑为 58.4% / 13.2% / 13.9% / 9.9% / 9.2%。真实 Uvicorn + SQLite HTTP API 另完成 12/12 检查（可复跑脚本：`scripts/m5/quotelab_http_smoke.py`）：新建询价、报价、低置信复核、缺少人工确认价时拒绝回流、保留待复核状态、修改规格但不覆盖原询价、沿用原报价规则快照、候选模型训练后不自动启用。候选 CAL-003 使用 81 条训练样本；当前规则下基线 MAPE 9.15%，候选 9.59%，差 +0.44 pp，因此候选保持 inactive。字段送审代理比例 16.7%（200 条合成样本 × 每条 1 个低置信字段 / 6 个字段）；它不是工时、总工作量或响应时延测量。
- **城市规划：**`audit/check.py` 再次通过，100 artifacts / 87 receipt files；发布门禁仍为 9/11，`release_authorized=false`。Shapely / PROJ 对包内已保存的 `evidence/v1/api.json` 做独立几何核验：24 行、72 项 hard checks，最大距离差 0.000486598 m、最大面积差 0.000469031 m²；该输入是历史保存的 Node 输出，不是本轮新 Node 服务结果。所有项目 `.mjs` 文件 `node --check` 通过，Python compileall 通过。当前只有 Node 22.16.0；在线 `npm ci` 因 registry 请求超时，`npm ci --offline` 因缺少 `wkt-parser` 缓存返回 `ENOTCACHED`，所以没有新跑 Node API / sensitivity / app runtime。
- **PCB Atlas：**`build_offline.py` 与 `build_case.py` PASS。重建阅读 HTML 静态检查为 7 个章节、7 张 data-URI 内嵌图片、1 个离线原型 iframe、0 个外部 URL。随包现有 PDF 为 3 页，逐页均有可提取文字和非空图像像素；它仍是原有 PDF，不是本轮新生成。`verify_article.py` 的浏览器部分未能执行，见 7.3。

### 7.2 Factory CLI 第二轮回归

使用本轮从 GitHub 分支导出的 Factory 源码，通过 `PYTHONPATH=src python -m fdecase.cli` 重建四个独立 Workspace。四份 `validate` 全部 PASS；六阶段 context 与 task packet 各 6 份，共 24 + 24；四份 HTML 均由 `article.md` 重新生成。

| Workspace | 审计文件 | 审计字节 | validate | context / task | HTML |
|---|---:|---:|---|---|---|
| CAD | 139 | 8,657,241 | PASS | 6 / 6 | PASS |
| QUOTELAB（两补丁后的副本） | 68 | 5,061,991 | PASS | 6 / 6 | PASS |
| 城市规划 | 121 | 83,796,029 | PASS | 6 / 6 | PASS |
| PCB Atlas | 27 | 6,270,133 | PASS | 6 / 6 | PASS |

四份 Factory QA 均完成非浏览器静态部分：

| Workspace | 标题 | 本地链接 | 图片 | Raster | SVG |
|---|---:|---:|---:|---:|---:|
| CAD | 6 | 1 | 7 | 5 | 2 |
| QUOTELAB | 7 | 0 | 1 | 1 | 0 |
| 城市规划 | 7 | 0 | 8 | 8 | 0 |
| PCB Atlas | 7 | 0 | 7 | 5 | 2 |


本轮机器可读结果已归档：

- `docs/qa/evidence/M5-CAD-API-2026-12-16.json`
- `docs/qa/evidence/M5-QUOTELAB-API-2026-12-16.json`
- `docs/qa/evidence/M5-FACTORY-QA-2026-12-16.json`

### 7.3 浏览器 / PDF 门禁结果

在 Factory CLI 中显式设置 `FDE_CHROMIUM=/usr/bin/chromium`，四个 QA 均真实启动系统 Chromium，并在导航阶段返回 `net::ERR_BLOCKED_BY_ADMINISTRATOR`；系统策略为 `URLBlocklist: ["*"]`。独立探针也分别对 `file://` 和 `http://127.0.0.1` 复现相同阻断。这不是缺少浏览器可执行文件，也不是案例页面通过。

四份 `qa-report.md` 均保留 FAIL，具体为 3 个 ERROR：`BROWSER_RUN_FAILED`、`PDF_MISSING`、`DELIVERY_FILE_MISSING`。另对 CAD 与 PCB 尝试 `fdecase render pdf`，同样在 `file://` 导航阶段被策略阻断。没有生成新的 Factory PDF，也没有生成新的浏览器截图；不能签发浏览器 / PDF PASS。

**M5 结论仍为 PARTIAL / BLOCKED。** 新增的真实服务 API、算法、静态资产和 Factory CLI 回归均有结果，但四案例浏览器 E2E、Factory PDF 出版、城市规划 Node 24 运行及人工视觉签收仍未完成。

## 8. 2026-12-16 真实 Windows Chromium 回归与独立验收（三维CAD / QUOTELAB / PCB Atlas）

本节记录在 Windows 11 本地开发环境中补齐的真实产品浏览器回归、问题整改与独立人工评审。**原始案例 ZIP 未修改**：三个原始 ZIP 从授权 ChatGPT Personal Library 下载到 `D:/下载/`，逐一核对 SHA-256 与 §1 表格一致且 ZIP CRC PASS 后，解压到 `D:/fde-case-harness/cases/{cad,quotelab,pcb}` 独立目录执行；原始 ZIP 与大体积资产不进入公开仓库。

### 8.1 环境与证据位置

- 环境：Windows 11 Home China 10.0.26300；Python 3.12.10；Node v22.16.0；npm 10.9.4；Playwright Python 1.66.0；Headless Chromium 160.0.8195.19（真实 Chromium，`playwright install chromium` 安装，非手工截图）。
- 分支：`feat/m5-historical-case-regression-2026-12-16`（PR #24）。基线 HEAD：`645bc25706b7f51f125de012f78b588ca1c484d7`。
- 每案例证据目录：`artifacts/m5/<cad|quotelab|pcb>/`，包含 `environment.json`、`test-results/`、`browser-screenshots/`、`console.log`、`network-errors.log`、`application.log`、`visual-review.md`、`business-review.md`、`article-review.md`、`fixes.md`、`final-acceptance.md`、`SHA256SUMS`。整改前独立评审（FAIL）保留在 `reviews-before-remediation/`。

### 8.2 三案例验收结果

| 案例 | 自动化/算法/API | 真实 Chromium 交互 | 持久化/离线 | 独立评审（视觉/业务/文章） | 结论 |
|---|---|---|---|---|---|
| 三维 CAD 标准件库 | `cad_api_smoke.py` 18/18 PASS；`test_model.py` 4/4；`ai_counterexample.py` PASS；`browser_replay.py` PASS | `cad_browser_regression.py` 23/23 PASS；覆盖目录、选型、20/47/14、48/47/46/空值、CSV、角色、重启；另有 390 视口/半剖/旋转/草稿发布 13 张 after-fix 截图 | SQLite 服务重启后 H-001 与 BRG-231 保留 | PASS / PASS / PASS | **PASS** |
| QUOTELAB | `pytest` API+review 9 passed；原始算法 6 passed；`bench.py` MAPE 58.4/13.2/13.9/9.9/9.2 与 16.7% 字段送审代理限定；`quotelab_http_smoke.py` 12/12；`quote_browser.py` PASS | `quotelab_browser_regression.py` 30/30 PASS；覆盖询价浏览/详情、材料工艺参数、规则成本、低置信、人工复核、档案、训练候选（81 条未启用）、评测（生效 CAL-BASE-001 9.16% vs 候选 9.91%）、重启持久化、离线阅读器 | SQLite 重启后报价/训练样本/评测记录保留；阅读器 4 视口离线 PASS | PASS / PASS / PASS | **PASS** |
| PCB Atlas | `build_offline.py`/`build_case.py` PASS；`verify_product.py` 13 项 PASS；`verify_article.py` 4 视口 + PDF 3 页非空白 | `pcb_browser_regression.py` 26/26 PASS（离线上下文）；覆盖 WebGL2、视图、TP3 定位、U3 详情、网络关系、测量、3.60 中文拦截、3.31 待复核、退回历史、3.29 关闭同步、学员边界、预置 AN-0002 批准、内嵌阅读工作台 | 刷新后 3.29 V 保持（localStorage）；离线文章/原型无外部请求 | PASS / PASS / PASS | **PASS** |

### 8.3 本轮发现并整改的问题

1. **CAD Windows 默认 GBK 编码**：`product/server.py` 与测试脚本读取 UTF-8 文件未显式指定编码，Windows 中文区域产品无法启动。已修复并复验，补丁 `docs/qa/patches/CAD-M5-windows-utf8-fix.patch`（5,972 B，SHA-256 `349b2612bc4da425ddc9c577b95f480f24e50f234735f908fb58c48734ab829b`）；before/after 日志见 `artifacts/m5/cad/fixes/`。
2. **QUOTELAB 仓库补丁与原始 ZIP 不一致**：旧 `QUOTELAB-M5-packaging-fix.patch` hunk 行数与上下文错误，在原始 ZIP 上报 `corrupt patch`；已按真实 ZIP 重新生成打包补丁（5,782 B，SHA-256 `a28cabc7c6c1dea06252355472113d2b61cfb5f4baae878911e94ee187875f78`，并纳入 `build_quote_reader.py` UTF-8 读取修复），claims 补丁规范为 LF（4,135 B，SHA-256 `f30d741449e2586aa59df0985fc813436d053b5315b4ba52ba21d95bc7fe87c9`）。三份补丁按顺序在全新解压副本 `--check` + `apply` 全部通过。
3. **QUOTELAB 独立评审阻断已整改**：B-01 前端总览/评测页在候选未启用时误展示候选 9.91% 为“当前生效模型”，已改为按 `active` 模型取指标并新增 4 项浏览器断言（`11-algorithm-evaluation.png` 显示生效 CAL-BASE-001=9.16%）；C-01/C-06 旧 docs 缺图/10.26%/内部环境说明与 docs 截图数据不一致，已更新文本并用 `scripts/m5/quotelab_docs_screenshots.py` 完整跑通报价→复核 188.80→80+1 训练→评测→归档后生成 8 张真实截图（06 显示 81 样本/9.91% vs 9.16%，08 显示 2 份报价）；C-02 `reader/case-study.md` 表格改为 3 张合法 GFM 表。整改补丁 `docs/qa/patches/QUOTELAB-M5-review-remediation.patch`（2,172,247 B，SHA-256 `5e12e4c0d8bde936b8464e82f553c7190dc260c83d7b01293294bfa0c5131e02`）。
4. **PCB Windows UTF-8 与独立评审阻断已整改**：`build_offline.py`/`build_case.py` 等补齐 UTF-8 编码，补丁 `docs/qa/patches/PCB-M5-windows-utf8-fix.patch`（4,507 B，SHA-256 `0a53a0bc6d41d23878467f7def8516465041cb837b1ca257b5b38b653d3294b6`）；修复预置 AN-0002 缺 `measurementRevision` 导致无法批准（新增独立用例与 `15-an0002-approved.png`）；统一学员角色过滤（列表/详情/BOM/弹窗，新增 `07b-learner-boundary.png`）；修复文章 3 张嵌入图裁剪错误、第 02 节 3.29/2.86 时序冲突并补充边界说明，重建 HTML/PDF 后 `verify_article.py` PASS。
5. **口径复核**：QUOTELAB 16.7% 仍仅表示 200 条合成样本、每条 1 个低置信字段、按 6 个字段计算的字段送审占比，不代表人工工时/工作量减少 50%，也不测量响应时延；benchmark 与文档保持该限定，无“工作量减少 50%+/响应天级到秒级”宣称。
6. **仓库补丁换行稳定性**：新增 `.gitattributes` 固定 `*.patch text eol=lf`，避免 Windows `core.autocrlf=true` 检出后补丁不可应用。

### 8.4 M5 仍未关闭的事项

- 城市规划选址：仍需在 Node 24 环境完成依赖安装、API / sensitivity / 新几何核验、Factory PDF 出版与门禁；当前 Windows Node 为 v22.16.0，WSL Node 为 v26.14.0，均非计划要求 Node 24，且本轮未重跑该案例。
- Factory CLI 的 `fdecase render pdf` / `fdecase qa` 四案例出版门禁尚未在真实 Chromium 环境重跑；本轮新增的是三案例产品自身的真实浏览器回归与独立验收证据，不替代 Factory 出版 QA。
- 因此三案例可分别签收，**但 M5 整体仍保持 PARTIAL，不进入 M6**。

## 9. 2026-12-16 城市规划选址独立静态复核补充

本节记录在独立容器中对 Personal Library 原始工程 ZIP 的再次核验。ZIP 解压到隔离工作副本执行，原始 Library 文件未修改。

- **输入完整性：**`城市规划选址-工程与验证.zip`，72,929,843 B；SHA-256 `bf2e23991233915e355a02999fb31fe30fa3f8bc8c7659facea082b154f2149a`；`unzip -t` 全部 CRC PASS。
- **发布审计：**`python audit/check.py` PASS；100 artifacts、87 receipt files；门禁仍为 9/11，`release_authorized=false`。
- **失败注入：**`python audit/replay_checks.py` PASS。临时恢复工作区 62 commits、worktree clean；错误门禁计数、非法 evidence reference、被修改的 receipt、缺失 PNG 均被拒绝；临时副本的计数刷新仍保持 9/11，没有改变源包。
- **几何独立复算：**`python tests/geometry.py evidence/v1/api.json` PASS；24 行、72 项 hard checks；最大距离差 0.000486598 m，最大面积差 0.000469031 m²。**输入仍是包内历史 `evidence/v1/api.json`，不是本轮新 Node API 输出。**
- **文章构建：**在第二个隔离副本执行 `python case/build_article.py`，`case/index.html` 构建前后 SHA-256 均为 `b8e26464c490ed3b9d2b5decaa8fc49bde47e580d3c3fd25a44a9f25f38e2121`；重建后 `audit/check.py` 仍 PASS。
- **静态语法：**Python compileall PASS；7 个 `.mjs` 文件在 Node 22.16.0 下 `node --check` PASS，仅证明语法可解析，不替代 Node 24 运行验收。

### 本轮仍无法关闭的运行阻断

- 当前容器没有 Node 24，只有 Node 22.16.0；案例 README 明确要求 Node 24。
- `npm ci --offline --no-audit --no-fund` 因 `ENOTCACHED` 失败，缺少 `wkt-parser@1.9.0`；在线探测 `registry.npmjs.org` 时 DNS 无法解析。
- Chromium 托管策略仍为 `URLBlocklist=["*"]`，不能通过删除策略或其他方式绕过；因此本轮不执行 Factory PDF / 浏览器 QA。
- 未生成新的 Node API 输出，故不把历史几何复算提升为本轮 API / sensitivity / 新几何验收。

机器可读结果：[M5-CITY-STATIC-AUDIT-2026-12-16.json](evidence/M5-CITY-STATIC-AUDIT-2026-12-16.json)。

**结论：**本轮补强了城市规划源包完整性、Python 审计、失败注入、历史输出几何复算和文章 HTML 可重复构建证据；Node 24 / npm / 新 API 与 sensitivity / 新几何 / Factory PDF 和浏览器 QA 仍未完成，M5 保持 PARTIAL。
