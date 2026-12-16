# QUOTELAB 非标制造智能报价案例 — 独立业务/交互验收评审（第三轮整改后复验）

- 评审对象：FDE Case Factory M5「QUOTELAB 非标制造智能报价」
- 评审日期：2026-12-16
- 评审角色：第三轮独立验收评审员（未参与前三轮产品、文章、测试、截图编写与整改）
- 历史评审：`reviews-before-remediation/`（第一轮）；本轮为对 C-02 / C-06 整改后的独立复验
- 被评审快照：产品源码 `run/qu-final3/`，证据 `artifacts/m5/quotelab/`

## 独立声明

本人与 QUOTELAB 原型、文章、测试、截图制作方无任何关系，也未参与任何一轮整改。本次只读评审：未修改任何产品源码、测试、截图或证据文件，仅覆盖写入本评审 Markdown。

除读取提供的日志/JSON/源码/截图（真实读取 26 张 PNG，详见 `visual-review.md`）外，本人独立执行了：
1. 只读重跑 `python -m pytest -q tests/test_api.py tests/test_review_boundaries.py` 与 `source_original/source/test_solution.py`；
2. 只读重跑 `source_original/source/bench.py`；
3. 使用系统临时目录中的独立 SQLite（`QUOTELAB_DB_PATH` 指向临时文件，不触碰交付包数据库，`PYTHONDONTWRITEBYTECODE=1`）通过 FastAPI TestClient 复跑「报价 → 复核 → 回流 → 训练候选 → 评测 → 总览」主链路；
4. 用 TestClient 实测 `/article`、docs 全部 14 个 `<img>` 与 docs md 的 15 处图片引用；
5. 只读查询同轮浏览器运行数据库 `artifacts/m5/quotelab/database/quotelab-m5-browser.db`；
6. 在临时副本中复跑 `verification/build_quote_reader.py` 验证 reader 产物可复现；
7. 直接检查 `frontend/app.js`、`backend/main.py`、`verification/build_quote_reader.py`、`scripts/m5/quotelab_docs_screenshots.py`、`scripts/m5/quotelab_browser_regression.py`。

## 一、自动化结果与日志核对

| 证据 | 文件/日志实际内容 | 核对结论 |
|---|---|---|
| 30/30 Chromium 检查 | `quotelab-browser-results.json`：`status PASS`，`checks_passed 30 / checks_total 30`，Chromium 160.0.8195.19，`console_entries 0`、`network_errors 0`；含 `overview_shows_active_model_metrics`（active 9.16 / candidate 9.91）、`evaluation_shows_active_model_not_candidate`、`evaluation_pill_names_active_version`、`evaluation_record_uses_active_model`（CAL-BASE-001）、`article_route_serves_repaired_article`、`docs_markdown_images_exist`（[]）、`docs_claims_updated`、`docs_index_images_served`（14 项全 200）、`docs_index_claims_updated`、**`reader_markdown_has_gfm_tables`**（断言 `reader_md.count("| --- |") >= 3` 且含三处表头/行文本）。 | 一致，30/30 通过。`reader_markdown_has_gfm_tables` 断言较上一轮明显增强，且与本人独立解析出的 3 张 GFM 表事实相符（见 `article-review.md`）。 |
| 9/9 API 测试 | `test-results/pytest-api-review.log`：`9 passed, 1 warning in 1.49s`。本人重跑：`9 passed, 1 warning`。源码 `tests/test_api.py` 6 项 + `tests/test_review_boundaries.py` 3 项 = 9 项。 | 一致，9/9 通过（仅 Starlette/httpx 弃用告警）。 |
| 6/6 算法测试 | `test-results/pytest-algorithm.log`：`6 passed in 0.51s`。本人重跑：`6 passed`。`source_original/source/test_solution.py` 6 项。 | 一致，6/6 通过。 |
| benchmark 5 组 MAPE | `test-results/benchmark.log`：58.4 / 13.2 / 13.9 / 9.9 / 9.2；结论「13.2% 降到 9.2%（-30%）」。本人只读重跑 `bench.py`，数值完全一致。 | 一致，5 组均核对通过。 |
| 16.7% 代理指标与限定 | `benchmark.log` 第 12–13 行「200 条样本 × 每条 1 个低置信字段，送审字段占比 16.7%」「只表示字段级送审占比，不等于人工工时/总工作量节省，也不测量响应时延」。`source_original/source/README.md` 44–47 行同口径，并明确「不能证明真实工作量减少 50%+」；`test_solution.py` 的 50% 仅为测试阈值。 | 口径正确，无失实换算。 |
| 12 项 HTTP 检查 | `test-results/quotelab-http.json`：`status PASS` 12/12；候选 CAL-003，baseline CAL-002 9.15 vs candidate 9.59（+0.44pp）。 | 一致。 |
| 11 项浏览器脚本复跑 | `quote-browser.json`：engine 160.0.8195.19，11 项 checks 全过；original QTE_88e6d42208 / RFQ_0f32c33154（202.62 / 196.64 / CAL-BASE-001 / RULE-BASE-001）；revised QTE_4f046e38fc / RFQ_2b90977694（188.80、rule_cost 164.88、MANUAL-REVIEW、沿用 RULE-BASE-001）；原 RFQ tolerance=精密，新 RFQ tolerance=普通、source_ref=RFQ_0f32c33154；active CAL-BASE-001；candidate CAL-002 81 样本 active=false，9.91 vs 9.16（+0.75pp）。 | 与同轮 DB、截图、阅读版一致。 |
| 4 视口阅读器 | `quote-reader.json` / `verify-reader.log`：320/390/768/1440，`assets=6`、`offline=true`、输出均为「250 件：¥179.10 / 件 · 订单规则成本 ¥44774.11 · 表面处理 ¥60.00 / 件」。`reader/offline-cases.json` 的 250 条目 unit_cost 179.1 / total_cost 44774.11 / finish_cost 60.0 一致。 | 4/4 通过。 |
| 运行期日志 | `console.log` 仅 CRLF（0 条）；`network-errors.log` 为 `[]`；`application.log` 两个服务进程（44660 端口 58987 → 重启后 2132 端口 55600），无 4xx/5xx 行；重启后读取 `/api/overview`、`/api/quotes?limit=200` 正常；POST 仅 `/api/quotes`、`/api/reviews/REV_b9a0ea58e6/resolve`、`/api/models/train`、`/api/models/evaluate`，均 200。 | 无异常。 |
| fixes 日志 | `fixes/patch-before-check.log` 仍为仓库外旧补丁路径 `D:/fde-case-harness/run/old-quotelab-packaging-fix.patch` 失败记录；`patch-after-check.log` 为 check1/apply1/check2/apply2 全 OK。 | 与本案产品无直接关系，仅归档说明（B-05）。 |

## 二、本人独立复测（临时库，不改交付文件）

TestClient + 临时 SQLite 结果（用后即删）：

| 步骤 | 实测结果 |
|---|---|
| `GET /api/overview`（初始） | rfq_count=600，model_version=CAL-BASE-001，best_mape=9.16 |
| `POST /api/quotes`（304/铣削/镀锌/精密/120/100，calibrated，low_conf=[tolerance]） | 200；unit_price=202.62，rule_cost=196.64，model_version=CAL-BASE-001，生成复核任务 |
| `POST /api/reviews/{id}/resolve`（revise，188.80，corrected_fields={"tolerance":"普通"}，use_for_training=true） | 200 |
| `POST /api/models/train`（base_sample_count=80） | 200；CAL-002，sample_count=81，active=false；comparison baseline CAL-BASE-001 9.16 / candidate 9.91 / delta_pp 0.75 |
| `GET /api/overview`（候选后） | model_version=CAL-BASE-001，best_mape=9.16，quote_count=2，training_samples=1 |
| `POST /api/models/evaluate` | 200，model_version=CAL-BASE-001，calibrated mape=9.16 |
| `GET /article` | 200，含 9.91、不含 10.26；14 个 `<img>` 全部 200；docs md 15 处图片引用 missing=[] |
| `bench.py` | 58.4 / 13.2 / 13.9 / 9.9 / 9.2；16.7% 带限定声明 |
| `pytest`（API/复核边界 + 原算法） | 9 passed + 6 passed |

同轮浏览器运行 DB（只读）核对：rfqs=602；quotes=2（QTE_efc18fc21d 202.6178 / 196.64376 / CAL-BASE-001 / RULE-BASE-001；QTE_6a5ac241b8 188.80 / 164.88126 / MANUAL-REVIEW / RULE-BASE-001）；reviews=1（REV_b9a0ea58e6 已修正 used_for_training=1 confirmed_price=188.8 corrected_fields `{"tolerance": "普通"}`）；training_samples=1（SMP_cc5433dc0d 188.8）；model_versions（CAL-BASE-001 active=1 150 样本 calibrated 9.16；CAL-002 active=0 81 样本 calibrated 9.91，candidate_comparison 9.16/9.91/+0.75）；evaluations=1（EVAL_65da96ea3f CAL-BASE-001）；audit_logs=4（calculate / resolve / train_candidate / run）。全部与日志、JSON、截图一致。

## 三、源码核对

| 位置 | 实际代码 | 结论 |
|---|---|---|
| `frontend/app.js` `renderOverview()` | `const activeModel=metrics.items.find(m=>m.active)||metrics.items[0];`，`modelRows` 取自 `activeModel.metrics.models` | 经营总览取 active 模型（不再取 `items[0]` 候选）——B-01 已修复。 |
| `frontend/app.js` `renderEvaluationPage()` | `const activeModel=models.items.find(m=>m.active)||models.items[0];`；pill「MAPE 指标 · 生效 ${activeModel.version}」；KPI/柱状取 active 模型 metrics | 评测页取 active 模型——B-01 已修复。 |
| `frontend/app.js` `submitTrain()` | 训练后 `renderFlywheelPage()`，随后 `baseSel.value=String(baseCount)`；结果条「基础 ${baseCount} + 人工回流 ${result.sample_count-baseCount}」 | 下拉保留用户选择（80 条），B-02/V-04 已修复。 |
| `frontend/app.js` `renderRulesPage()` | 「保存规则不会覆盖历史报价。保存规则会自动生成绑定新规则的校准模型；可继续训练候选并用独立留出集评测。」 | 与 `PUT /api/rules` 自动生成新模型行为一致，B-04 已修复。 |
| `frontend/app.js` `openReviewModal()` | 确认单价 input 无 `value`（仅 placeholder）；`use_for_training` 复选框无 `checked`；仍有 `textarea[name=corrected_fields]`「确认后的字段（JSON 格式，可选）」 | 人工价不预填、回流默认关；B-03 仍存在（P2 可用性，非阻断）。 |
| `backend/main.py` `/article` | `return FileResponse(ROOT / "docs" / "index.html")` | docs 文章由产品路由直接提供，图片经 `/screenshots`、`/assets` 挂载 200。 |
| `backend/main.py` `overview` / `evaluate` / `train_model` / `update_rules` | overview/evaluate 使用当前 active 模型；train 生成 active=False 候选；update_rules 自动生成新 active 校准模型 | 后端逻辑与页面一致，候选不自动启用。 |
| `source_original/source/README.md` 第 4 行 | 方法论标签「置信分流送审占比（合成代理指标）」 | B-07 已修复。 |
| `scripts/m5/quotelab_docs_screenshots.py` | 报价→复核（修正 188.80、`{"tolerance":"普通"}`、勾选回流、保存）→规则→训练（80 条，期望「81 条训练样本」「未切换当前模型」）→评测→档案 8 张截图 | 与 C-06 整改声明一致；8 张 docs 截图同位哈希一致。 |

## 四、11 项业务交互逐项核对

| # | 交互项 | 结论 | 证据 |
|---|---|---|---|
| 1 | 询价浏览 | 通过 | 02 / docs-article/03 截图：600 / 601 条、10 行/页、分页 60/61 页；DB rfqs=602；`application.log` `/api/rfqs?limit=10&offset=0` 200。 |
| 2 | 订单报价创建 | 通过 | 01/03/04 截图；`POST /api/quotes` 200；DB quotes=2；临时库复跑 200（202.62 / 196.64）。 |
| 3 | 材料与工艺参数选择 | 通过 | 表单覆盖材料/工艺/表面处理/公差/体积/数量；03 回填 RFQ0000（304/钻镗/无/普通/562/200）；`validate_spec` 越界 422。 |
| 4 | 规则成本计算 | 通过 | 04 拆解 12.85+111.38+60.00+12.42-0.01=196.64；`breakdown_sums_to_rule_cost` 通过；临时库复跑 196.64。 |
| 5 | AI/算法评估 | 通过 | 11 / docs-article/07 显示 58.41/13.15/9.16、pill「生效 CAL-BASE-001」、历史 CAL-BASE-001；经营总览 9.16；`overview_shows_active_model_metrics`；临时库 `POST /api/models/evaluate` = CAL-BASE-001 9.16。B-01 已修复。 |
| 6 | 低置信字段识别 | 通过（设计为人工标记） | 无 OCR/自动置信度，由操作人勾选；01 默认勾选公差；`POST /api/quotes` 生成 Review；06/07 显示公差待确认；RFQ0000 无种子低置信字段时不误报。 |
| 7 | 人工复核 | 通过（含 B-03 备注） | 07 弹窗；无确认价回流 422（`test_model_price_is_not_a_label_without_human_confirmation`）；重复提交 409（`test_review_keeps_original_specs_and_rule_version`）；非法输入 422；错误以 toast/detail 呈现。业务复核人仍需手写 JSON（B-03）。 |
| 8 | 报价结果确认 | 通过 | 复核「修正报价」生成 QTE_6a5ac241b8（188.80 / 18,880.00 / MANUAL-REVIEW）；原 QTE_efc18fc21d（202.62 / 20,261.78）不变；09 档案并列；DB reviews status=已修正。 |
| 9 | 记录保存 | 通过 | 同轮 DB：quotes=2、reviews=1、training_samples=1、evaluations=1、model_versions=2、audit_logs=4。 |
| 10 | 刷新和数据库持久化 | 通过 | 12 与 09 一致；`application.log` 第二进程（2132/55600）重启后 `/api/overview`、`/api/quotes?limit=200` 200；`persisted_after_restart` 通过。 |
| 11 | 阅读器离线打开 | 通过 | 13 真实渲染；`quote-reader.json` / `verify-reader.log` 4 视口 offline=true、assets=6、无外链/异常；内嵌 PNG 与 qa（12:23）sha256 一致；250 件输出与 `offline-cases.json` 精确匹配。 |

## 五、关键业务口径与一致性核对

| 项目 | 结果 | 证据 |
|---|---|---|
| 202.62 vs 196.64 | 一致 | quote-browser.json / 04 / DB QTE_efc18fc21d；`ui_matches_backend_quote_price`；临时库复跑。 |
| 拆解合计 | 一致 | 12.85 + 111.38 + 60.00 + 12.42 - 0.01 = 196.64；`breakdown_sums_to_rule_cost` 重算 196.64。 |
| 人工修正快照 | 一致 | 188.80、18,880.00、MANUAL-REVIEW、rule_cost 164.88、RULE-BASE-001；原询价「精密」保留，新询价「普通」且 source_ref 指向原询价。 |
| 复核默认不勾选回流 | 通过 | 07 / quote-02 未勾选；`training_opt_in_default_off`；后端 `use_for_training=False` 默认。 |
| 人工价不预填 | 通过 | 07 中 188.80 为脚本键入；`confirmed_price_not_prefilled`。 |
| 候选不自动启用 | 通过 | 10 / quote-03 显示 CAL-002 未启用、CAL-BASE-001 当前在用；DB active 1/0；临时库复跑一致。 |
| 规则版本沿用 | 通过 | 修正报价沿用 RULE-BASE-001；`test_review_keeps_original_specs_and_rule_version`。 |
| 16.7% 口径 | 通过（无失实） | 仅 `benchmark.log` 与 `source_original/source/README.md` 出现，均带「字段级送审占比、非工时/总工作量、不测响应时延」限定；全仓检索无「工作量减少 50%+ / 响应从天级到秒级」宣称（docs md 第 193 行为否定式「不能证明人工工作量减少 50%」）。 |
| 合成数据标注 | 通过 | 列表/总览/评测/飞轮/规则页均有「模拟样本/模拟留出集/不代表生产业务表现」提示；`/api/overview` 返回 simulation_notice；前端不展示 true_cost。 |
| 重启后数据 | 通过 | 12 截图 + DB + `application.log` 第二进程。 |
| docs 跨产物一致性（上一轮 B-09） | **已修复** | docs-article/06 显示人工回流 1、81 条（基础 80 + 人工回流 1）、候选 9.91% / 在用 9.16%；docs-article/08 显示 2 份报价（188.80、202.62）；与 `docs/index.html`、docs md 正文 9.91% 一致。 |

## 六、业务问题清单

| 编号 | 级别 | 位置 | 证据 | 影响 | 建议 |
|---|---|---|---|---|---|
| B-03 | P2 中等（未整改，非阻断） | `frontend/app.js` 复核弹窗；07、quote-02 | 「确认后的字段（JSON 格式，可选）」仍为手写 JSON；非法 JSON 仅 toast | 业务复核人易输错，可用性偏弱；后端白名单/422 校验正常，不阻断主流程 | 改为按字段的结构化修正控件，保留后端校验。 |
| B-05 | P3 轻微（未整改，非阻断） | `verification/`、`fixes/patch-before-check.log` | `verification/quote-browser.json` 仍为 engine 141.0.7390.0 / QTE_3839d3780d（上一轮证据）；`verification/sha256.json` 对应的是 `screenshots/quote-*.png`（198228 字节旧图）而非 12:23 的 `qa/quote-*.png`；before 日志仍为仓库外旧补丁失败 | 证据包与最终产物非严格同源，归档追溯易混淆 | 用最终运行刷新 `verification/` JSON/sha256，或归档说明标明为历史参考。 |
| B-06 | P3 轻微（未整改，非阻断） | `frontend/app.js` 完成复核列表；08 | 仅显示 RFQ 编号、复核人、状态/回流，未显示报价编号、确认价、规则版本 | 完成态追溯信息偏少（后端 `/api/reviews` 已返回这些字段） | 完成列表补充报价编号/确认价/规则版本。 |
| B-08 | P3 观察 | `app.js` active 回退逻辑 | `find(m=>m.active)||items[0]` 在无 active 模型时会回退候选 | 正常流程不可触发（始终有 CAL-BASE-001） | 可改为无 active 时显式提示或仅取基线。 |

## 七、上一轮整改复验表（业务侧）

| 上一轮编号 | 上一轮级别 | 问题摘要 | 本轮独立核对 | 当前状态 |
|---|---|---|---|---|
| B-01 | **P1 阻断（第一轮）** | 评测中心/经营总览把未启用候选 9.91% 标为当前生效模型 | `app.js` 两处 `find(m=>m.active)`；11 / docs-article/07 显示 9.16%、生效 CAL-BASE-001；30/30 断言通过；临时库 overview/evaluate 均 CAL-BASE-001 9.16；DB active=1 为 CAL-BASE-001 | **已修复（复验通过）** |
| B-02 | P2 中等（第一轮） | 训练后下拉重置 150 条 | 10 / quote-03 / docs-article/06 下拉保留 80 条；结果条「基础 80 + 人工回流 1」；`submitTrain` 回填 | **已修复** |
| B-03 | P2 中等 | 复核弹窗要求手写 JSON | 07 / quote-02 仍 JSON 文本框 | 未整改（非阻断） |
| B-04 | P3 轻微 | 规则页文案与 PUT /api/rules 自动生成新模型不一致 | `renderRulesPage` 文案已更新；docs-article/05 同步 | **已修复** |
| B-05 | P3 轻微 | verification 证据为上一轮、sha256 过期、旧补丁日志 | `verification/quote-browser.json` 仍 engine 141；`sha256.json` 仍对应旧 `screenshots/quote-*`（198228）；before 日志为旧补丁 | 未整改（非阻断） |
| B-06 | P3 轻微 | 完成复核列表信息少 | 08 仍仅 RFQ/复核人/状态 | 未整改（非阻断） |
| B-07 | P3 轻微 | source README 标签「置信分流降工作量」偏宽 | 已改为「置信分流送审占比（合成代理指标）」 | **已修复** |
| B-08 | P3 观察 | active 回退逻辑 | 代码仍 `find(active)||items[0]` | 观察（非阻断） |
| B-09 | P3 跨产物（第二轮新增） | docs 截图轮未回流，06 显示 0 回流/80/9.94%，08 仅 1 份报价 | docs-article/06 现 1 回流/81/9.91%；08 现 2 份报价；`quotelab_docs_screenshots.py` 执行完整复核回流链 | **已修复（C-06）** |

## 八、结论

上一轮两项阻断均为文章侧（C-02 / C-06），已被本轮独立验证修复：docs 截图脚本执行完整复核回流（188.80、普通公差、勾选回流）后重拍 8 张，`docs-article/06` 显示人工回流 1、81 条训练样本（基础 80 + 人工回流 1）、候选 9.91% / 在用 CAL-BASE-001 9.16%，`docs-article/08` 显示 2 份报价（188.80 与 202.62），docs 正文同步一致。

自动化结果（9/9 API、6/6 算法、benchmark 5 组与 16.7% 限定、12/12 HTTP、30/30 Chromium、11 项脚本复跑、4/4 阅读器视口）全部与日志一致；本人临时库 TestClient 复跑与同轮 DB 交叉核对通过；询价浏览、报价创建、参数选择、规则成本、低置信标记、人工复核、结果确认、档案保存、重启持久化、离线阅读器均通过；202.62 / 196.64 / 188.80 / 9.91 vs 9.16 等关键数字与 DB/JSON/截图一致；16.7% 口径无失实宣称。

仍存在的 B-03（P2 可用性）、B-05（P3 证据同源）、B-06（P3 列表信息）、B-08（P3 观察）均为非阻断级问题，建议后续迭代处理。业务与交互层在本轮达到验收条件。

结论: PASS
