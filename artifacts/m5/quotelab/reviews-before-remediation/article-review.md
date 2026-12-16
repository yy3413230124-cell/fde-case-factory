# QUOTELAB 非标制造智能报价案例 — 独立教学文章评审

- 评审对象：`reader/case-study.html`、`reader/case-study.md`（本轮重建阅读版）；同时检查 `docs/FDE_非标制造智能报价引擎.md` 与 `docs/index.html`
- 评审日期：2026-12-16
- 评审角色：独立验收评审员（未参与产品、文章编写）

## 独立声明

本人与 QUOTELAB 产品、文章、测试、截图制作方无关，未参与任何设计、编码或写作。本次只读评审，未修改任何源码、测试、截图或文章。本文结论基于直接读取 `reader/case-study.html`（去 base64 后通读正文与脚本）、`reader/case-study.md` 原文、`docs/FDE_非标制造智能报价引擎.md` 与 `docs/index.html`、逐张查看 `13-offline-reader.png` 与 `scripted-run/quote-reader-desktop.png`、核对 `quote-browser.json`、`quote-reader.json`、benchmark/pytest 日志、同轮 SQLite 数据库，并用 TestClient 实测 `/article` 与旧截图路径。

## 一、文章叙事与结构（reader/case-study.html 为主，md 同源）

- **主线**：以真实交付项目为唯一叙事主线，围绕“同一笔 304 不锈钢零件询价，规则成本 ¥196.64、模型参考价 ¥202.62，但公差尚未确认”的具体场景展开，回答“哪个价能给客户、下一位同事怎么复算”。文章不是算法说明文，而是产品/工程决策复盘。
- **结构（6 节）**：
  1. `01 业务判断`：“我先追问：你算完以后，要把这个数交给谁？”——先允许算内部草稿，但保留复核任务、原始输入、规则版本；明确没有客户发布按钮、利润政策、权限认证。
  2. `02 技术选型`：“为什么不用大模型直接报一个数字？”——三种方案对照表（直接让模型报价 / 固定成本表 / 规则+残差校准），讲清各自解决的问题与代价，明确“训练、比较、启用是三件事”“低置信字段由人工标记，不假装有 OCR”。
  3. `03 核算机制`：“一个数怎么拆成四项成本？”——解释重量、材料费、工时×公差因子、批量折扣、表面处理、管理费、分项舍入差；用真实样本结果表（12.85/111.38/60.00/12.42/-0.01/196.64）与交互动手题（100→250 件，滑杆读取 Python 生成的规则核算对照表）。
  4. `04 快照与复核`：“不是改掉旧单，而是留下为什么改”——说明 409 重复复核、规格变更分叉新询价、新快照沿用原规则版本、旧默认值“回流默认勾选/价格预填模型输出”被改为空值+默认关。
  5. `05 AI 协作实测`：“AI 帮我把争议写成测试，但不能造标签”——以 AI 测试协作与三条反例为主线，给出候选模型 9.91% vs 在用 9.16%、+0.75pp、不自动启用的实测结论，并说明“基础样本量也变了，不能把差值归给那一条标签”。
  6. `06 验证边界`：“我怎样证明它能交接？”——算法/API/浏览器三层验证、能确认与不能确认清单、读者练习，边界清晰。
- **阅读版质量**：HTML 版版式完整（顶部条、H1、导语、三张摘要卡、6 项目录、3 张内嵌真实 Chromium 截图、3 张内联 SVG 图示、表格、交互滑杆）；`13-offline-reader.png`（1440×7611）与 `quote-reader-desktop.png` 实际渲染正常；`verify-reader.log` 四视口离线无外链、无页面错误、6 个资产全部加载。
- **md 版**：内容与 HTML 同源，但由构建脚本剥离 HTML 标签生成，表格结构塌陷（详见 C-02）。

## 二、事实/数据核对（以本轮 `quote-browser.json` 与同轮日志为准）

| 文中表述 | 来源与核对 | 结论 |
|---|---|---|
| 规则成本 / 件 ¥196.64 | `quote-browser.json` original.rule_cost=196.64；`04/05` 截图；同轮 DB QUOTE rule_cost=196.64376；拆解合计 12.85+111.38+60.00+12.42-0.01=196.64 | 一致 |
| 模型建议 / 件 ¥202.62（订单 ¥20,261.78） | `quote-browser.json` original.unit_price=202.62、total_price=20261.78；`04/05`、`quote-01-workbench.png`；DB QTE_05eac913c9 | 一致 |
| 材料 ¥12.85 / 加工 ¥111.38 / 表面 ¥60.00 / 管理 ¥12.42 / 分项舍入差 ¥-0.01 | `quote-browser.json` original.breakdown 逐项相同 | 一致 |
| 人工修正价 ¥188.80 / 件、原规则版本 | `quote-browser.json` revised.unit_price=188.8、rules_version=RULE-BASE-001；`09` 档案 QTE_b2ffb24f10；DB confirmed_price=188.8 | 一致 |
| 原询价保留精密公差、新询价普通公差并指向来源 | `quote-browser.json` original_rfq.tolerance=精密、revised_rfq.tolerance=普通、source_ref=RFQ_4b37b050a3；`test_review_boundaries` | 一致 |
| 候选 9.91% vs 在用 9.16%，差 +0.75 个百分点 | `quote-browser.json` candidate.metrics.candidate_comparison（9.91/9.16/+0.75）与 candidate.metrics.models calibrated=9.91；候选 CAL-002；同轮 DB model_versions（CAL-BASE-001 9.16 active、CAL-002 9.91 inactive） | 一致 |
| 80 条基础模拟样本 + 1 条手工教学确认价 = 81 条 | `quote-browser.json` candidate.sample_count=81；`10/quote-03` 截图；DB CAL-002 sample_count=81 | 一致 |
| 600 条样本 / 150 训练 / 450 留出 | `candidate.metrics.dataset`（600/150/450）；`benchmark.log`；`source_original/data/rfqs.json` 600 条 | 一致 |
| 原始 6 项算法 + 新版 9 项 API 测试通过 | `pytest-algorithm.log` 6 passed；`pytest-api-review.log` 9 passed（6+3）；源码函数计数一致 | 一致 |
| 移动端按 390px 视口检查 | `quote-browser.json` checks 含“移动 390px 无横向溢出”；`quote-04-mobile.png`（780×2746 对应 390px CSS） | 一致 |
| 动手题 250 件：¥179.10 / 件、订单规则成本 ¥44774.11、表面处理 ¥60.00 / 件 | `offline-cases.json` 的 250 条目（unit_cost 179.1、total_cost 44774.11、finish_cost 60.0）；`quote-reader.json` 四视口输出一致；`13-offline-reader.png` 实际显示 | 一致 |
| “已复核任务再次提交应返回 409”“找不到旧规则返回 409” | `backend/main.py` 299–339 行；`test_review_boundaries` 断言 409；本人临时库复跑 repeat→409；规则快照缺失分支存在 | 一致 |
| 旧默认值“复核框默认勾选回流、价格预填模型输出”已改为空值默认关 | `frontend/app.js` 弹窗 checkbox 无 checked、价格 input 无 value；`training_opt_in_default_off`、`confirmed_price_not_prefilled` 通过；`07` 截图回流未勾选 | 一致 |
| 16.7% 字段送审代理指标 | 阅读版未引用该指标（避免误读）；`benchmark.log` 与 `source_original` 文档/注释给出 16.7%（200×1/(200×6)），并明确“只表示字段级送审占比，不等于人工工时/总工作量节省，也不测量响应时延”；全仓检索未发现“工作量减少 50%+ / 响应从天级到秒级”类结论；旧 docs 第 193 行为否定式声明 | 口径正确，无失实宣称 |
| 16.7% 相关测试阈值 | `test_solution.py::test_human_review_below_half` 仅断言 <0.5（阈值），注释明确“不代表真实工时节省”；`bench.py` 打印限定说明 | 无误导 |

补充核对：阅读版内嵌 3 张 PNG 的 sha256 与 `qa/quote-01..03` 完全一致（真实 Chromium 截图，非生成图）；`case-study.md` 顶部图片引用 `../screenshots/quote-01-workbench.png` 存在（1872×1525，另一轮真实截图）；阅读器 HTML/dist/artifacts 三处文件字节一致（547351 字节）。

## 三、教学文章检查项逐项

| 检查项 | 结论 | 证据/说明 |
|---|---|---|
| 以真实做成的项目为叙事主线 | 通过 | 全文围绕真实报价 196.64/202.62、复核 188.80、候选 9.91 vs 9.16 展开，无虚构业务成果。 |
| 讲清业务问题与需求调研 | 通过（偏场景推演） | 以“算完交给谁”“公差未确认”切入，区分内部草稿与对外报价；诚实说明“角色为场景推演，没有客户访谈”，未虚构访谈原话。相对旧版少了显式的角色/断点清单，可酌情加强，但不失实。 |
| 体现 FDE 工作能力 | 通过 | 覆盖业务判断、方案取舍、算法保留与新增、FastAPI/SQLite、人工复核边界、AI 测试协作、三层验证与交付边界。 |
| 展示真实产品 | 通过 | 3 张真实 Chromium 截图（与 qa 截图 sha256 一致）+ 3 张内联 SVG 教学图；`13` 实拍阅读版完整渲染。 |
| 有真实浏览器截图 | 通过 | 截图来自 Chromium 真实运行，同轮 DB 编号（RFQ_4d770c36ce/QTE_05eac913e9/REV_93b55542f6）可对上（主运行）；阅读版内嵌图为另一同源真实运行（qa，RFQ_4b37b050a3）。 |
| 技术决策联系业务问题 | 通过 | 为什么不用大模型直接报价、为什么区分规则成本与模型参考价、为什么不覆盖旧单、为什么不默认回流/不预填价格、为什么候选不自动启用，均对应业务风险（误发价、标签污染、历史不可追溯）。 |
| 避免源码分析报告化 | 通过 | 无代码堆砌与函数级讲解；术语（Quote/RFQ）仅作少量说明。 |
| 避免内部制作过程暴露 | **部分不通过（P3）** | 第 05 节“下面是本轮 AI 测试协作的复跑提示与模型反例草案”“一次浏览器回放还暴露了表里合计差 0.01”带有内部制作过程口吻；虽作为教学点可理解，仍建议改为一般化方法叙述（见 C-03）。 |
| 避免过度免责声明 | 基本通过 | 免责声明集中且与事实挂钩（模拟数据、无 OCR/审批/发价、非生产上线），未堆叠空泛法律用语；阅读版可控。 |
| 正文与截图/数据一致（以本轮 quote-browser.json 为准） | 通过 | 见第二节，所有数值、百分比、样本量、测试数、视口一致。 |
| 阅读器离线打开（4 视口、无外链、无报错） | 通过 | `quote-reader.json` 320/390/768/1440 均 offline=true、assets=6、输出一致；`13` 截图与 `quote-reader-desktop.png` 正常。 |
| `docs/FDE_非标制造智能报价引擎.md` 缺图/失效引用/过度声明检查 | **不通过** | 9 处截图引用（8 个唯一文件）全部不存在；`/article` 实际返回该旧文章，8 个截图 URL 均 404；文中候选 MAPE 10.26% 与本轮 9.91% 冲突；引用 `reports/` 与“Codex 交接规范”在包内不存在（见 C-01）。无过度收益宣称（第 193 行为否定式声明）。 |
| `reader/case-study.md` 可读性 | **不通过（P2）** | 表格被剥离为无结构文本、含前导空格与空行（见 C-02）。 |

## 四、问题清单

| 编号 | 严重级别 | 位置 | 证据 | 影响 | 建议 |
|---|---|---|---|---|---|
| C-01 | **P1 阻断** | `docs/FDE_非标制造智能报价引擎.md`、`docs/index.html`（且被 `backend/main.py` 第 171–173 行 `/article` 路由直接提供） | (1) 图片引用 9 处失效（8 个唯一文件）：`../screenshots/01_经营总览_真实浏览器.png`、`02_报价计算结果_真实浏览器.png`、`03_询价管理_真实浏览器.png`、`04_人工复核队列_真实浏览器.png`（引用 2 次）、`05_成本规则版本_真实浏览器.png`、`06_数据飞轮训练_真实浏览器.png`、`07_模型评测中心_真实浏览器.png`、`08_报价档案_真实浏览器.png`；`screenshots/` 实际只有 `quote-01..04`。TestClient 实测 `GET /article` 返回 200 且为旧标题“我把一套非标制造报价算法…”，上述 8 个截图 URL 均返回 404，`GET /screenshots/quote-01-workbench.png` 为 200。(2) `docs` md 第 173 行写候选 MAPE“10.26%”，本轮 `quote-browser.json`/DB/重建阅读版均为 9.91%。(3) 第 234 行“以交付包 `reports/` 中的实际报告为准”，包内无 `reports/`；第 247 行“Codex 交接规范”在包内不存在。(4) 第 27 行“当前执行环境限制浏览器直接访问 localhost，因此 Playwright 使用路由桥接…”为内部制作环境暴露。 | 一次验收/阅读若经产品 `/article` 入口或旧文档入口，会看到 8 张缺图、与本轮冲突的 10.26% 和不存在目录/规范引用，与重建阅读版（9.91%）矛盾；属于交付物不自洽。 | 将 `/article` 指向重建后的阅读版（或同步重建 docs）；若保留 docs，把图片引用改为现有 `screenshots/quote-01..04`/`qa/*` 并更新 9.91% 数据、删除 `reports/` 与 Codex 规范引用及内部环境说明；补一条“文章页所有 `img` 返回 200”的测试。 |
| C-02 | P2 中等 | `reader/case-study.md` 第 19–31、38–50、85–91 行等 | 原始文件：表头与单元格被拆成独立行（如“方案 能解决的问题与代价”“把询价扔给模型 能帮助整理…”），无 `|` 表格语法；多行带前导空格、双空行 | 作为本轮重建阅读版之一，Markdown 渲染时表格不可读，内容结构丢失 | 修改 `verification/build_quote_reader.py` 的 md 导出逻辑（或单独维护 md）输出规范 GFM 表格、列表与小标题；用 Markdown 渲染检查一遍。 |
| C-03 | P3 轻微 | `reader/case-study.html` 第 05 节（及 md 对应段落） | “下面是本轮 AI 测试协作的复跑提示与模型反例草案”“一次浏览器回放还暴露了表里合计差 0.01” | 轻微内部制作过程暴露，弱化文章的项目复盘感 | 改为一般化表述（如“我把争议写成反例提示，并用真实 POST 验证”），保留教学价值，去掉“本轮/回放”等内部时态。 |
| C-04 | P3 轻微 | 证据日志 `test-results/build-reader.log`、`verification/quote-browser.json` | `build-reader.log` 记录 `reader bytes 547303`，当前 `reader/case-study.html` / `dist/…html` / artifacts 副本均为 547351 字节（差 48 字节）；`verification/quote-browser.json` 为 engine 141.0.7390.0 上一轮证据，本轮 `qa/quote-browser.json` 为 160.0.8195.19（关键数值一致） | 日志与最终产物非严格同源，影响证据链严谨性 | 以最终构建重跑并覆盖日志；刷新 `verification/` 证据，或明确标注其为历史参考。 |
| C-05 | P3 建议 | `reader/case-study.html` 第 06 节 | 阅读版未提及 16.7% 字段送审代理指标（benchmark/旧源有），虽不构成失实，读者可能好奇原案例“降工作量”说法 | 口径透明度可再提升 | 可用一句带限定的话说明“本案例只测字段送审占比，未测工时/响应时延”，与 benchmark 口径呼应。 |

## 五、结论

重建阅读版 `reader/case-study.html` 的叙事、结构、真实截图与数据均通过核对：196.64/202.62、188.80、9.91 vs 9.16（+0.75pp）、81=80+1、600/150/450、6/9 项测试、390px、250 件 179.10/44774.11/60.00 等全部与同轮 `quote-browser.json`、日志、DB、离线验证一致；16.7% 口径无失实宣称，全文未出现“工作量减少 50%+ / 响应从天级到秒级”类结论。但作为交付的文章集合仍存在阻断问题：**旧版 `docs/FDE_非标制造智能报价引擎.md` 与 `docs/index.html`（且由产品 `/article` 直接提供）引用的 8 张截图全部 404、候选 MAPE 仍为 10.26%（本轮为 9.91%）、并引用包内不存在的 `reports/` 与“Codex 交接规范”**；同时 `reader/case-study.md` 表格结构塌陷不可读。需按 C-01、C-02 整改并复验后方可放行。

**结论: FAIL**
