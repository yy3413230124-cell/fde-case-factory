# M5 本地复跑手册

本手册用于在不受当前 ChatGPT 执行容器浏览器策略限制的 Windows / WSL / Linux 环境中补齐 M5。当前 M5 状态仍为 PARTIAL / BLOCKED；GitHub 双平台 CI 通过不等于案例浏览器 E2E 通过。

## Windows PowerShell 环境准备

在已获准运行本地开发浏览器的 Windows 环境中，从仓库根目录执行：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m playwright install chromium
$env:FDE_CHROMIUM = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$env:CHROMIUM_PATH = $env:FDE_CHROMIUM
node --version  # 城市规划案例要求 Node 24.x
```

如果使用 Playwright 自带 Chromium，可不设置两个浏览器路径变量。若单位策略禁止访问本地 HTTP / file URL，应在获准的开发环境完成验证；不要删除或绕过浏览器策略。

四个原始 ZIP 解压到独立目录，例如 `cases\cad`、`cases\quotelab`、`cases\city`、`cases\pcb`。所有修复只在工作副本上进行，不覆盖原始压缩包。

QUOTELAB 在 PowerShell 中可从仓库 Git Bash 执行 Git 补丁：

```powershell
$repo = (Get-Location).Path
$case = (Resolve-Path .\cases\quotelab).Path
git -C $case init
git -C $case apply --check "$repo\docs\qa\patches\QUOTELAB-M5-packaging-fix.patch"
git -C $case apply "$repo\docs\qa\patches\QUOTELAB-M5-packaging-fix.patch"
git -C $case apply --check "$repo\docs\qa\patches\QUOTELAB-M5-claims-correction.patch"
git -C $case apply "$repo\docs\qa\patches\QUOTELAB-M5-claims-correction.patch"
```

补丁路径请按仓库实际克隆目录调整。先执行 `--check`，只有检查通过才执行应用。

## 1. 环境

- Python：3.12.x（按各案例包的锁定依赖执行）。
- Node.js：24.x（城市规划案例）。
- 安装 Factory：在仓库根目录执行 `python -m pip install -e ".[dev]"`。
- 安装 Playwright Chromium：`python -m playwright install chromium`。
- 如使用系统 Chromium，可设置 `FDE_CHROMIUM`；兼容案例脚本也可使用 `CHROMIUM_PATH`。不要通过删除企业浏览器策略来绕过访问限制。

## 2. 三维 CAD 标准件库

从 Factory 仓库根目录运行无浏览器 API 回归（18 项，使用临时 SQLite 并自动启动 / 关闭本地服务）：

```bash
python scripts/m5/cad_api_smoke.py --case-root cases/cad --output artifacts/cad-api-smoke.json
```

然后在案例包根目录执行：

```bash
python tests/test_model.py
python tests/ai_counterexample.py
python product/server.py --db scratch/m5-replay.sqlite --port 8141
```

另开终端执行真实浏览器回放：

```bash
CHROMIUM_PATH=/path/to/chromium CAD_URL=http://127.0.0.1:8141 CAD_ITERATION=m5 python tests/browser_replay.py
```

验收时核对：20/47/14 mm 名义规格、46 mm 阻断、47 mm 边界、CSV 快照、目录权限和 SQLite 重启持久化。不要复用旧数据库覆盖原始证据。

## 3. QUOTELAB

先将仓库中的两份补丁按顺序应用到解压后的案例包根目录。以下示例中的路径替换为你的实际绝对路径：

```bash
git -C /path/to/cases/quotelab init
git -C /path/to/cases/quotelab apply --check /path/to/fde-case-factory/docs/qa/patches/QUOTELAB-M5-packaging-fix.patch
git -C /path/to/cases/quotelab apply /path/to/fde-case-factory/docs/qa/patches/QUOTELAB-M5-packaging-fix.patch
git -C /path/to/cases/quotelab apply --check /path/to/fde-case-factory/docs/qa/patches/QUOTELAB-M5-claims-correction.patch
git -C /path/to/cases/quotelab apply /path/to/fde-case-factory/docs/qa/patches/QUOTELAB-M5-claims-correction.patch
FACTORY=/path/to/fde-case-factory
CASE=/path/to/cases/quotelab
python -m pip install -r "$CASE/requirements.txt"
python -m pytest -q "$CASE/tests/test_api.py" "$CASE/tests/test_review_boundaries.py"
python "$FACTORY/scripts/m5/quotelab_http_smoke.py" --case-root "$CASE" --output "$CASE/qa-local/quotelab-http.json"
(cd "$CASE/source_original/source" && python -m pytest -q test_solution.py && python bench.py)
(cd "$CASE" && python verification/quote_browser.py)
(cd "$CASE" && python verification/build_quote_reader.py)
(cd "$CASE" && python verification/verify_quote_reader.py)
```

第一补丁修复 README 入口、验证脚本工作目录和阅读器输出目录；第二补丁修正字段送审比例的证据口径，复跑时 benchmark 应输出 16.7% 字段送审代理比例，并明确这不是工时节省。两补丁均不覆盖原始 Library 包。新一轮浏览器回放应生成独立数据库和截图。

## 4. 城市规划选址

在案例包根目录使用 Node 24：

```bash
npm ci
node tests/api.mjs > qa-local/api.json
node tests/sensitivity.mjs
python tests/geometry.py qa-local/api.json
python tests/browser.py
python tests/reader.py
python case/build_article.py
python audit/check.py
```

几何核验必须使用本轮新生成的 `qa-local/api.json`，不能把包内 `evidence/v1/api.json` 的历史结果当成本轮运行。`audit/check.py` 的 9/11 BLOCKED 状态必须原样保留，除非缺失门禁真的完成并有新证据。

## 5. PCB Atlas

在案例包根目录执行：

```bash
python build_offline.py
python build_case.py
python verify_product.py
python verify_article.py
```

先检查离线原型能否在断网状态下运行，再核对元件定位、网络/测量信息和检修状态。文章 PDF 必须由本轮构建生成；不能用随包旧 PDF 代替新渲染证据。

## 6. Factory 出版与质量门禁

对四个已建立的 M5 Workspace 分别执行：

```bash
fdecase validate <workspace>
fdecase render html <workspace>
fdecase render pdf <workspace>
fdecase qa <workspace>
```

签收前检查 HTML 所有本地图片、下载文件和产品原型链接；PDF 页面、字体、图文顺序、页面溢出和资源缺失；最后进行独立人工视觉检查。任一浏览器 / PDF 步骤失败，都不能把 M5 标记为 PASS。

## 7. 证据归档

- 每轮使用独立数据库和输出目录。
- 保存实际运行命令、环境版本、stdout/stderr、截图、HTML/PDF、SHA-256 和 Manifest。
- 区分历史证据、本轮自动化结果、独立人工评审和正式签收。
- 不将合成教学数据描述为真实客户、真实业务收益或生产部署。

## 8. Windows 本地真实回归补充（2026-12-16）

- 三个案例原始 ZIP 校验后解压到独立目录；执行前无需额外设置 `PYTHONUTF8`（三个案例的 Windows GBK 文本 I/O 缺陷已由补丁修复；如使用未打补丁的原始包，请先应用对应补丁）。
- QUOTELAB 补丁顺序更新为三份：先 `QUOTELAB-M5-packaging-fix.patch`、再 `QUOTELAB-M5-claims-correction.patch`、最后 `QUOTELAB-M5-review-remediation.patch`；每份均先 `git apply --check` 再 `git apply`。
- 新增可复跑真实 Chromium 回归脚本（headless Chromium，不依赖桌面焦点）：
  - `python scripts/m5/cad_browser_regression.py --case-root <cad> --output-dir artifacts/m5/cad`
  - `python scripts/m5/quotelab_browser_regression.py --case-root <quotelab> --output-dir artifacts/m5/quotelab`
  - `python scripts/m5/quotelab_docs_screenshots.py --case-root <quotelab>`
  - `python scripts/m5/pcb_browser_regression.py --case-root <pcb> --output-dir artifacts/m5/pcb`
- PCB 文章构建顺序：`python build_offline.py` → `python verify_product.py`（生成包含 `00-measure-initial.png` 的证据截图）→ `python build_case.py` → `python verify_article.py`。
- 证据目录规范与验收结论见 `docs/qa/M5-REGRESSION-REPORT.md` §8 与 `artifacts/m5/<case>/`。
