# 整改记录（QUOTELAB 非标制造智能报价）

- 日期：2026-12-16
- 工作副本：`D:/fde-case-harness/cases/quotelab`（原始 ZIP 未修改）
- 原始包 SHA-256：`1e2d895c1d702862ca29b6a4c69fdb41f6a5f2c1801c693b78cd1fa3571bec1e`（与 M5 报告一致，ZIP CRC PASS）
- 按顺序应用：`QUOTELAB-M5-packaging-fix.patch` → `QUOTELAB-M5-claims-correction.patch` → `QUOTELAB-M5-review-remediation.patch`

## 1. 仓库补丁无法应用到原始 ZIP（已整改并复验）

- **发现**：对原始 ZIP 解压目录执行 `git apply --check docs/qa/patches/QUOTELAB-M5-packaging-fix.patch` 返回 `error: corrupt patch ...:53, exit=128`。原因是仓库中该补丁 README hunk 行数错误（写 22 行实际 26 行），且 quote_browser/build_quote_reader/verify_quote_reader 的上下文与原始 ZIP 中脚本不一致；claims 补丁也因 Windows checkout 转为 CRLF 影响 `git apply`。
- **修改前证据**：`artifacts/m5/quotelab/fixes/patch-before-check.log`。
- **修改**：按原始 ZIP 的真实文件重新生成 `docs/qa/patches/QUOTELAB-M5-packaging-fix.patch`（5,782 B，SHA-256 `a28cabc7c6c1dea06252355472113d2b61cfb5f4baae878911e94ee187875f78`）；将 claims 补丁规范为 LF（4,135 B，SHA-256 `f30d741449e2586aa59df0985fc813436d053b5315b4ba52ba21d95bc7fe87c9`）；新增 `.gitattributes` 强制 `*.patch text eol=lf`。在原始 ZIP 的全新解压副本上依次 `--check` 与 `apply` 全部成功。
- **修改后证据**：`artifacts/m5/quotelab/fixes/patch-after-check.log`（check1/apply1/check2/apply2 全 OK）；三补丁在全新解压副本 `D:/fde-case-harness/run/qu-final3` 同样全部应用成功。

## 2. Windows UTF-8 文本 I/O（已整改）

- **发现**：`verification/build_quote_reader.py` 读取 `qa/quote-browser.json` 使用 `.read_text()` 默认 GBK，抛出 `UnicodeDecodeError: 'gbk' codec can't decode byte 0xae in position 102`；`quote_browser.py`/`verify_quote_reader.py` 写/日志与浏览器路径也需 Windows 兼容。
- **修改**：在 packaging 补丁中统一补齐 `encoding='utf-8'`、Chromium 路径回退 `FDE_CHROMIUM`/`CHROMIUM_PATH`/Playwright 默认、`dist.mkdir`；修复后 `build_quote_reader.py` 输出 547,879 B，`verify_quote_reader.py` 4 个视口离线 PASS。
- **证据**：`artifacts/m5/quotelab/test-results/build-reader.log`、`verify-reader.log`、`reader/`。

## 3. 独立评审阻断 B-01：候选未启用却展示为“当前生效模型”（已整改并复验）

- **发现**：训练 80+1 候选 CAL-002（9.91%，`active=false`）后，前后端 `/api/models` 列表首项为候选；前端 `renderOverview()` 与 `renderEvaluationPage()` 取 `models.items[0]` 作为“当前生效模型版本”，评测页与总览基准对比显示 9.91%，与同轮 DB 活跃模型 CAL-BASE-001（9.16%）、评测记录 `CAL-BASE-001` 及 `/api/overview.best_mape=9.16` 矛盾。旧评审见 `reviews-before-remediation/business-review.md`。
- **定位源码**：`frontend/app.js` 总览与评测页取指标逻辑；`submitTrain` 重渲染后下拉重置为 150。
- **修改**：两处改为 `activeModel = items.find(m => m.active) || items[0]`；评测页胶囊显示 `生效 ${activeModel.version}`；训练完成后保留下拉所选值，结果条写明 `81 条训练样本（基础 80 + 人工回流 1）`。
- **修改后证据**：`artifacts/m5/quotelab/browser-screenshots/11-algorithm-evaluation.png`（生效 CAL-BASE-001，残差校准 9.16%，历史评测 CAL-BASE-001）；`quotelab-browser-results.json` 30/30 PASS，新增断言 `overview_shows_active_model_metrics`、`evaluation_shows_active_model_not_candidate`、`evaluation_pill_names_active_version`、`evaluation_record_uses_active_model`。

## 4. 独立评审阻断 C-01 / C-06：旧文档缺图、旧数据与截图不一致（已整改并复验）

- **发现**：`docs/FDE_非标制造智能报价引擎.md` 与 `docs/index.html`（`/article` 路由）引用 8 张不存在的截图、候选 MAPE 仍写 10.26%（本轮 9.91%）、引用不存在的 `reports/` 与“Codex 交接规范”、含内部执行环境/路由桥接说明；首次整改新增的 docs 截图未执行人工复核回流，06 显示 0 人工样本/9.94%，与正文 188.80/81 样本/9.91% 矛盾（C-06）。
- **修改**：
  - 文本：更新 docs md/index 为 9.91%，移除 `reports/`、Codex 交接规范、路由桥接/内部环境说明。
  - 截图：新增 `scripts/m5/quotelab_docs_screenshots.py`，在真实本地服务 + Chromium 中完整执行新建报价 → 人工复核（188.80、普通公差、勾选回流）→ 训练 80+1 → 评测 → 归档，再生成 `screenshots/01..08_*_真实浏览器.png`；06 显示 `81 条训练样本（基础 80 + 人工回流 1）`、候选 9.91% / 在用 CAL-BASE-001 9.16%，08 显示 2 份报价（188.80、202.62）。
- **证据**：`artifacts/m5/quotelab/browser-screenshots/docs-article/01..08_*.png`；`quotelab-browser-results.json` 中 `docs_markdown_images_exist`、`docs_claims_updated`、`docs_index_images_served`（14 图均 200）、`docs_index_claims_updated`、`article_route_serves_repaired_article`、`docs screenshots` 与正文一致。

## 5. 独立评审阻断 C-02：reader/case-study.md 表格塌陷（已整改并复验）

- **发现**：`build_quote_reader.py` 将 HTML 表格去标签后变成空行分隔的文字行，不是合法 GFM 表；首轮回归断言仅为子串检查造成假阳性。
- **修改**：新增 `md_table()` 将 `<table>` 转为标准 GFM（表头 + `| --- |` 分隔行 + 连续数据行）；重新运行 `build_quote_reader.py` / `verify_quote_reader.py`；回归断言改为 `count("| --- |") >= 3` 并校验表头/材料行。
- **证据**：`reader/case-study.md` 行 19–23 / 34–41 / 77–81 共 3 张合法 GFM 表；`quotelab-browser-results.json` 30/30 PASS（`reader_markdown_has_gfm_tables`）。

## 6. 其他已完成的非阻断整改与保留项

- 已完成：训练下拉保留与样本构成文案（B-02）；规则页文案与后端自动生成绑定模型行为一致（B-04）；`source_original/source/README.md` 方法论标签改为“置信分流送审占比（合成代理指标）”（B-07）。
- 新增补丁 `docs/qa/patches/QUOTELAB-M5-review-remediation.patch`（2,172,247 B，SHA-256 `5e12e4c0d8bde936b8464e82f553c7190dc260c83d7b01293294bfa0c5131e02`），在三份补丁顺序应用后覆盖所有整改文件与 8 张 docs 截图。
- 保留的非阻断建议：B-03 复核弹窗 JSON 字段输入可未来改为结构化控件；B-05 `verification/` 历史证据仍保留原样（本轮新证据在 `qa/` 与 `artifacts/`，未覆盖历史文件）；B-06 已完成复核列表可补充报价编号/确认价；C-03/C-04/C-07 等 P3 文案/文档细节。独立评审复验均为非阻断。
- **口径确认**：16.7% 为 200 条合成样本、每条 1 个低置信字段、按 6 个结构化字段计算的字段送审占比；不代表人工工时/总工作量减少 50%，也不测量响应时延。benchmark 新输出保留该限定；全仓无“工作量减少 50%+/响应天级到秒级”失实宣称。
