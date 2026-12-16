# QUOTELAB 非标制造智能报价案例 — 独立教学文章评审（第三轮整改后复验）

- 评审对象：`reader/case-study.html`、`reader/case-study.md`、`docs/FDE_非标制造智能报价引擎.md`、`docs/index.html`（`/article` 由 `backend/main.py` 直接提供 `docs/index.html`）
- 评审日期：2026-12-16
- 评审角色：第三轮独立验收评审员（未参与前三轮产品、文章、测试、截图编写与整改）
- 历史评审：`reviews-before-remediation/`（第一轮）；本轮为对 C-02 / C-06 整改后的独立复验

## 独立声明

本人与 QUOTELAB 产品、文章、测试、截图制作方无任何关系，也未参与任何一轮整改。本次只读评审：未修改任何产品源码、测试、截图或文章，仅覆盖写入本评审 Markdown。

本次除直接读取上述 4 个文本产物与 `verification/build_quote_reader.py`、`scripts/m5/quotelab_docs_screenshots.py`、`scripts/m5/quotelab_browser_regression.py`、`frontend/app.js`、`backend/main.py` 外，还：
- 用 Read 工具真实读取 26 张 PNG（主截图 01–13、scripted-run 5、docs-article 01–08，详见 `visual-review.md`），重点核对 `docs-article/06`、`07`、`08` 与 `13-offline-reader.png`；
- 用 Python 按 GFM「表头行 + 紧邻分隔行 `|---|`」规则独立解析 `reader/case-study.md`（检测到 3 张表、表内无空行）；
- 在系统临时目录的副本中复跑 `verification/build_quote_reader.py`，确认 `reader/case-study.md` 与 `reader/case-study.html` 可逐字节复现；
- 用 TestClient 实测 `/article` 与 docs 全部 14 个 `<img>` 状态码，并核对 docs md 的 15 处图片引用；
- 核对 `quote-browser.json`、`quote-reader.json`、benchmark/pytest 日志、同轮 SQLite 数据库与截图哈希；
- 只读重跑 `bench.py`、临时库 TestClient 复跑主链路（结果见 `business-review.md`）。

## 一、reader 阅读版（case-study.html）质量评价

- **主线**：围绕同一笔 304 不锈钢零件询价（规则成本 ¥196.64 / 模型参考价 ¥202.62，公差未确认）展开，回答「哪个价能给客户、下一位同事怎么复算」，是产品/工程决策复盘而非算法说明书。
- **结构（6 节）**：01 业务判断、02 技术选型、03 核算机制、04 快照与复核、05 AI 协作实测、06 验证边界；含 3 张内嵌真实 Chromium 截图（与 `qa/quote-01..03` sha256 一致：`8299c808…` / `a7714364…` / `6f215e84…`）、3 张内联 SVG 图示（`01-两类金额.svg` 等）、3 个 HTML 表格、动手题滑杆（Python 生成的规则核算对照表）。
- **诚实边界**：明确场景推演、无 OCR、无客户发价/审批/认证、模拟数据、训练/比较/启用三件事、候选不自动启用；未过度免责。
- **离线可用性**：`quote-reader.json` / `verify-reader.log` 4 视口（320/390/768/1440）均 `offline=true`、`assets=6`、输出「250 件：¥179.10 / 件 · 订单规则成本 ¥44774.11 · 表面处理 ¥60.00 / 件」；`13-offline-reader.png` 完整渲染无破图、无横向滚动。
- **待改进**：仍保留「本轮 AI 测试协作的复跑提示与模型反例草案」「一次浏览器回放还暴露了表里合计差 0.01」等内部制作口吻（C-03，P3）。

## 二、事实/数据逐项核对（以本轮 `quote-browser.json`、DB、日志为准）

| 文中表述 | 来源与核对 | 结论 |
|---|---|---|
| 规则成本/件 ¥196.64 | quote-browser.json original.rule_cost=196.64；04 截图；DB QTE_efc18fc21d rule_cost=196.64376；拆解合计 12.85+111.38+60.00+12.42-0.01=196.64 | 一致 |
| 模型建议 ¥202.62（订单 ¥20,261.78） | quote-browser.json original.unit_price/total_price；04、quote-01；DB QTE_efc18fc21d | 一致 |
| 拆解 12.85/111.38/60.00/12.42/-0.01 | quote-browser.json original.breakdown 逐项相同 | 一致 |
| 人工修正 ¥188.80、沿用 RULE-BASE-001 | quote-browser.json revised；09 档案 QTE_6a5ac241b8；DB confirmed_price=188.8 | 一致 |
| 原询价保留精密、新询价普通并指向来源 | quote-browser.json original_rfq/revised_rfq；`test_review_boundaries`；临时库复跑 | 一致 |
| 候选 9.91% vs 在用 9.16%，+0.75pp，未启用 | quote-browser.json candidate；DB CAL-BASE-001 active=1/9.16、CAL-002 active=0/9.91；11 截图 | 一致 |
| 80 条基础 + 1 条手工 = 81 条 | quote-browser.json sample_count=81；10 截图「基础 80 + 人工回流 1」；DB CAL-002 sample_count=81 | 一致 |
| 600 样本 / 150 训练 / 450 留出 | `candidate.metrics.dataset`（600/150/450）；benchmark.log；data/rfqs.json 600 条 | 一致 |
| 原始 6 项算法 + 新版 9 项 API 测试 | pytest-algorithm.log 6 passed；pytest-api-review.log 9 passed；本人重跑 9+6 passed；源码函数计数一致 | 一致 |
| 移动端 390px | quote-browser.json checks；quote-04-mobile.png（780×2746）；verify 脚本视口 390 | 一致 |
| 动手题 250 件 179.10 / 44774.11 / 60.00 | `offline-cases.json` 250 条目（unit_cost 179.1、total_cost 44774.11、finish_cost 60.0）；quote-reader.json 四视口输出；13 截图 | 一致 |
| 复核框默认关、价格不预填、已复核 409 | app.js 复选框无 checked、价格无 value；07/quote-02 截图；测试断言 | 一致 |
| 16.7% 字段送审代理指标 | reader 未引用；benchmark.log 第 12–13 行与 source README 44–47 行均带「字段级送审占比，不等于人工工时/总工作量节省，也不测量响应时延」 | 口径正确，无失实 |

**失实表述专项核对**：全仓检索「工作量减少 50% / 50%+ / 响应天级到秒级 / 降到秒级」仅命中否定式表述：`docs/FDE_非标制造智能报价引擎.md` 第 193 行「不能证明人工工作量减少 50%」与 `source_original/source/README.md` 第 46 行「不能证明真实工作量减少 50%+」。`reader/case-study.html`、`reader/case-study.md`、`docs/index.html` 均无此类表述。**未发现失实宣称。**

## 三、`reader/case-study.md` GFM 表格结构核对（C-02 复验）

- 与 `cases/quotelab/reader/case-study.md`、`artifacts/.../reader/case-study.md` sha256 一致（`7cb870eb893ad370bf4052d56eb32533ebd67a103bc462af5f4b28e387c22add`）。
- 按 GFM 规则（表头行 + 紧邻的 `|---|` 分隔行）独立解析：**检测到 3 张有效 Markdown 表格**：

| 表 | 位置（行） | 表头 | 分隔行 | 数据行 |
|---|---|---|---|---|
| 表 1 | 19–23 | `| 方案 | 能解决的问题与代价 |` | `| --- | --- |` | 3 行（把询价扔给模型 / 固定成本表 / 规则 + 残差校准） |
| 表 2 | 34–41 | `| 规则项 | 真实样本结果 |` | `| --- | --- |` | 6 行（材料 / 加工 / 表面 / 管理 / 分项舍入差 / 规则成本 / 件） |
| 表 3 | 77–81 | `| 模型给出的复核点 | 落地检查与人工修正 |` | `| --- | --- |` | 3 行（不带确认价就不要回流 / 调整规格不覆盖旧报价 / 候选误差上升不能自动启用） |

- 三张表均连续成行，**表内无空行**（脚本检测 blank-inside-table = 0），表前后有空行分隔，符合 GFM 表格要求。
- 残余排版：仍存在 15 行带 1 个前导空格的段落与 18 处连续双空行（`reader/case-study.md` 96 行）。单空行前后文不影响表格渲染与可读性，属轻微格式痕迹，非阻断。
- 根因核对：`verification/build_quote_reader.py` 第 104–112 行 `md_table()` 现为每张 `<table>` 生成「表头行 + `| --- | ... |` 分隔行 + 数据行」并以空行包裹；在临时副本中复跑构建脚本，输出 `case-study.md` 与现行文件 sha256 完全一致（`7cb870eb…`），`case-study.html` 亦逐字节一致（`27e79fc6…`，547927 字节）。
- 自动化核对：`scripts/m5/quotelab_browser_regression.py` 第 340–343 行 `reader_markdown_has_gfm_tables` 已改为 `reader_md.count("| --- |") >= 3` 且含三处表头/行文本；与本人解析结果相符（仍为子串检查，属可接受的弱断言，但当前输出真实为 3 张合法表）。
- 结论：**C-02 已真正修复**，上一轮的「0 张有效表 / 三处缺分隔行 / 行间空行」均已消除。

## 四、docs 与 `/article` 核对（C-01 复验 + C-06 复验）

| 核对项 | 实测结果 | 结论 |
|---|---|---|
| `/article` 路由 | TestClient `GET /article` = 200，标题「我把一套非标制造报价算法…」，含 `9.91`、无 `10.26%`、无「路由桥接」、无 `reports/`、无「Codex」 | 通过 |
| docs `/article` 图片 HTTP | `docs/index.html` 共 14 个 `<img>`，TestClient 逐一请求均 200；docs md 15 处图片引用（含重复）解析后全部存在（missing=[]） | 通过 |
| docs md 数据 | 无 10.26%；9.91% / 9.16% / 188.80 / 80 条与同轮一致；无 `reports/`、无 Codex 交接 | 通过 |
| docs md 内部环境说明 | 无「路由桥接」等内部制作环境描述 | 通过 |
| docs-article 8 张真实性 | 与 `cases/quotelab/screenshots/`、`run/qu-final3/screenshots/` 01–08 逐字节一致（sha256 相同），Chromium 1440×1050 全页渲染 | 通过 |
| docs md 正文与 docs 截图数据一致性（C-06） | **已一致**：docs md 第 173 行写「手工录入 188.80 元/件…80 条基础模拟样本…MAPE 变为 9.91%，高于基础模型 9.16%」；`docs-article/06` 实拍：人工回流样本 1、训练完成 CAL-002 · 81 条训练样本（基础 80 + 人工回流 1）、候选 9.91% / 在用 CAL-BASE-001 9.16%、版本记录 CAL-002 81 未启用；`docs-article/08` 实拍：2 份报价（QTE_797502e037 188.80 人工复核修正；QTE_31b9fa7ab0 202.62 残差校准模型）。`docs/index.html` 正文亦写 9.91% 与 9.16%，无 9.94%。 | **通过（C-06 已修复）** |
| docs 截图脚本执行链 | `scripts/m5/quotelab_docs_screenshots.py`：报价 → 复核（`revise`、188.80、`{"tolerance":"普通"}`、`use_for_training` 勾选、保存）→ 规则页→校准实验（选 80 条、训练、期望「未切换当前模型」「81 条训练样本」）→ 评测→档案 8 张；8 张截图与 `screenshots/` 逐个字节一致 | 通过 |
| docs md 视口表述 | 第 224 行仍写「Chromium 1440×1000 视口」，实际 docs 截图脚本与主回归视口均为 1440×1050；docs md 称「七个模块」而 docs index 称「八个实际页面」 | 轻微不符（C-07，P3） |

## 五、教学文章检查项逐项

| 检查项 | 结论 | 证据/说明 |
|---|---|---|
| 以真实做成的项目为叙事主线 | 通过 | 全文围绕真实报价 196.64/202.62、复核 188.80、候选 9.91 vs 9.16 展开，无虚构业务成果。 |
| 讲清业务问题与需求调研 | 通过（偏场景推演） | 以「算完交给谁」「公差未确认」切入，区分内部草稿与对外报价；docs md 有「我如何理解需求」「角色分析（场景推演）」「五个关键断点」；诚实说明「场景推演，没有客户访谈」，未虚构访谈原话。 |
| 体现 FDE 工作能力 | 通过 | 业务判断、方案取舍、算法保留与新增、FastAPI/SQLite、人工复核边界、AI 测试协作、三层验证与交付边界；docs md 第 10 节有 FDE 能力表。 |
| 展示真实产品 / 真实浏览器截图 | 通过 | 3 张内嵌真实 Chromium 截图（与 `qa/quote-01..03` sha256 一致）+ 3 张内联 SVG；docs 8 张真实 Chromium 截图；`13-offline-reader.png` 实拍完整渲染。 |
| 技术决策联系业务问题 | 通过 | 为什么不用大模型直接报价、为什么区分规则成本与模型参考价、为什么不覆盖旧单、为什么不默认回流/不预填价格、为什么候选不自动启用，均对应业务风险（误发价、标签污染、历史不可追溯）。 |
| 避免源码分析报告化 | 通过 | 无代码堆砌与函数级讲解；术语仅作少量说明。 |
| 避免内部制作过程暴露 | **部分通过（P3，非阻断）** | reader 第 05 节仍有「下面是本轮 AI 测试协作的复跑提示与模型反例草案」「一次浏览器回放还暴露了表里合计差 0.01」；docs md 第 234 行有「本轮 `qa/quote-browser.json`…」。属轻微内部口吻（C-03/A-02），不影响事实与教学价值。 |
| 避免过度免责声明 | 通过 | 免责声明集中且与事实挂钩（模拟数据、无 OCR/审批/发价、非生产上线），未堆叠空泛法律用语。 |
| 正文与截图/数据一致（以本轮 quote-browser.json 为准） | 通过 | 见第二节与第四节，全部数值、百分比、样本量、测试数、视口一致。 |
| 阅读器离线打开（4 视口、无外链、无报错） | 通过 | `quote-reader.json` 320/390/768/1440 均 offline=true、assets=6、输出一致；13 截图与 `quote-reader-desktop.png` 正常。 |
| `docs/FDE_非标制造智能报价引擎.md` 缺图/失效引用/过度声明 | 通过 | docs md 15 处图片引用全部存在；docs index 14 张图 HTTP 200；无 10.26%、无 reports/、无 Codex、无路由桥接；仅第 193 行是否定式「不能证明…50%」，无失实宣称。 |
| `reader/case-study.md` 可读性 | 通过 | 3 张 GFM 表结构完整、表内无空行；正文可读；仅有少量前导空格与双空行格式痕迹。 |

## 六、问题清单

| 编号 | 级别 | 位置 | 证据 | 影响 | 建议 |
|---|---|---|---|---|---|
| C-03 | P3 轻微（仍未整改） | `reader/case-study.html` / `reader/case-study.md` 第 05 节（md 第 69、81 行） | 仍含「下面是本轮 AI 测试协作的复跑提示与模型反例草案」「一次浏览器回放还暴露了表里合计差 0.01」 | 轻微内部制作过程口吻，弱化项目复盘感 | 改为一般化方法表述，保留教学价值。 |
| C-04 | P3 轻微（部分已解释、证据仍非严格同源） | `test-results/build-reader.log`、`verification/quote-browser.json`、`verification/sha256.json` | `build-reader.log` 记 `reader bytes 547879`，磁盘 `case-study.html` 为 547927 字节——已由本人复跑证实为脚本 `len(doc.encode())`（LF，547879）与 Windows `write_text` 将 48 个 `\n` 写成 `\r\n`（+48 字节）的差异，**并非过期构建**；但 `verification/quote-browser.json` 仍为 engine 141.0.7390.0 / QTE_3839d3780d，`verification/sha256.json` 对应的是 `screenshots/quote-*.png`（198228 旧图）而非 12:23 的 `qa/quote-*.png` | 日志差异已澄清；证据同源性仍偏弱 | 刷新 `verification/` 证据并在归档说明标注历史参考。 |
| C-05 | P3 建议（未采纳） | `reader/case-study.html` 第 06 节 | 仍未提及 16.7% 字段送审代理指标；benchmark.log 与 source README 均带严格限定，无失实 | 口径透明度可再提升，不构成失实 | 可用一句带限定的话说明「本案例只测字段送审占比，未测工时/响应时延」。 |
| C-07 | P3 轻微（仍未整改） | `docs/FDE_非标制造智能报价引擎.md` 第 224 行、第 71 行 | 写「Chromium 1440×1000 视口」，实际 docs 截图脚本与主回归视口为 1440×1050；docs md 称「七个模块」而 docs index 称「八个实际页面」 | 细节事实不严谨 | 更正视口数值，统一「模块/页面」表述。 |
| A-01 | P3 观察（归档包） | `artifacts/m5/quotelab/reader/index.html` | 该文件为 `docs/index.html` 的副本（sha256 `ce34e4c1…` 与 `cases/quotelab/docs/index.html` 一致），其 14 个相对图片 `../screenshots/…`、`../assets/…` 在归档 `artifacts/m5/quotelab/` 下不存在（该目录只有 `browser-screenshots/`），直接打开会缺图；产品 `reader/`（`cases/quotelab/reader/`、`run/qu-final3/reader/`）并不含该 index.html；`/article` 由 docs/index.html 提供且 14 张图 200 | 仅为归档包内一份孤立副本，不影响产品与 /article 验收 | 从归档 `reader/` 移除该副本，或改为指向 docs 的说明。 |
| A-02 | P3 观察（文档引用） | `docs/FDE_非标制造智能报价引擎.md` 第 234 行 | 写「最终测试数字以本轮 `qa/quote-browser.json`、`qa/quote-reader.json`…为准」；`run/qu-final3` 交付包内无 `qa/` 目录（证据在 `verification/`；`cases/quotelab` 工作区才有 `qa/`） | 交付包内该引用路径悬空，仅影响追溯便利 | 统一为包内实际证据路径（`verification/`）或随包保留 `qa/`。 |

## 七、上一轮整改复验表（文章侧）

| 上一轮编号 | 上一轮级别 | 问题摘要 | 本轮独立核对 | 当前状态 |
|---|---|---|---|---|
| C-01 | P1 阻断（第一轮） | docs 8 张缺图、旧 10.26%、reports/ 与 Codex 规范引用、内部环境说明 | docs md 15 处图片引用全部存在；docs index 14 个 `<img>` TestClient 全 200；`/article` 200 且为修复后文章；无 10.26、无 reports/、无 Codex、无路由桥接；docs md 9.91/9.16 与同轮一致 | **已修复（复验通过）** |
| C-02 | P1 阻断（第二轮复验未通过） | `reader/case-study.md` 表格结构塌陷、缺 GFM 分隔行、行间空行 | 独立解析检测到 3 张 GFM 表（19–23 / 34–41 / 77–81），均有 `| --- |` 分隔行且表内无空行；临时副本复跑 `build_quote_reader.py` 产物与现行文件 sha256 一致；回归断言改为 `count("| --- |") >= 3` | **已修复（复验通过）** |
| C-03 | P3 轻微 | reader 内部制作口吻 | HTML/md 第 05 节仍含「本轮…」「一次浏览器回放…」 | 未整改（P3，非阻断） |
| C-04 | P3 轻微 | build-reader.log 与最终产物差 48 字节；verification 为上一轮证据 | 48 字节已由本人复跑证明为 LF/CRLF 差异（非过期构建）；`verification/quote-browser.json` 仍 engine 141、`sha256.json` 仍对应旧 `screenshots/quote-*` | 字节差异已解释；证据同源仍未整改（P3，非阻断） |
| C-05 | P3 建议 | 阅读版未提 16.7% 代理指标 | 仍未提及；benchmark/README 限定完整，无失实 | 未采纳（非阻断建议） |
| C-06 | P2 中等（第二轮阻断摘要） | docs 正文 188.80/80/9.91 与截图 0 回流/80/9.94 矛盾；08 仅 1 份报价 | `docs-article/06` 实拍人工回流 1、81 条（基础 80 + 人工回流 1）、候选 9.91% / 在用 9.16%；`docs-article/08` 实拍 2 份报价（188.80、202.62）；docs md/index 正文 9.91%；`quotelab_docs_screenshots.py` 执行完整复核回流链；8 张与产品 screenshots 逐字节一致 | **已修复（复验通过）** |
| C-07 | P3 轻微（第二轮新增） | docs 视口 1440×1000 vs 实际 1440×1050；七个模块 vs 八个页面 | docs md 第 224 行仍写 1440×1000；第 71 行「七个模块」vs docs index「八个实际页面」 | 仍未整改（P3，非阻断） |
| A-01 | P3 观察（第三轮新增） | 归档 `reader/index.html` 为 docs index 副本且相对图片路径缺失 | 见问题清单 | 新增观察（非阻断） |
| A-02 | P3 观察（第三轮新增） | docs md 第 234 行引用包内不存在的 `qa/` | 见问题清单 | 新增观察（非阻断） |

## 八、结论

`reader/case-study.html` 的叙事、结构、真实截图与数据均通过核对：196.64/202.62、188.80、9.91 vs 9.16（+0.75pp）、81=80+1、600/150/450、6/9 项测试、390px、250 件 179.10/44774.11/60.00 等与同轮 `quote-browser.json`、日志、DB、离线验证一致；16.7% 口径无失实宣称，全文未出现「工作量减少 50%+ / 响应天级到秒级」类结论；第一轮阻断 C-01 与第二轮两项阻断 C-02、C-06 均已通过独立复验：
1. **C-02 已真正修复**：`reader/case-study.md` 现在包含 3 张规范 GFM 表格（表头 + `| --- |` 分隔行 + 连续数据行，表内无空行），`build_quote_reader.py` 可逐字节复现该文件，回归断言已增强为计数分隔行。
2. **C-06 已修复**：docs 截图脚本改为先完成人工复核回流（188.80、普通公差、勾选回流）再训练；`docs-article/06` 实拍 81 条训练样本（基础 80 + 人工回流 1）、候选 9.91% / 在用 CAL-BASE-001 9.16%，`docs-article/08` 实拍 2 份报价（188.80 与 202.62），与 docs 正文、/article 一致。

仍存在 C-03、C-04（证据同源）、C-05（建议）、C-07、A-01、A-02 等 P3 轻微/观察项，均非阻断，建议后续整理。文章层在本轮达到验收条件。

结论: PASS
