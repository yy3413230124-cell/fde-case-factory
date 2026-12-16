# QUOTELAB 非标制造智能报价案例 — 独立业务/交互验收评审

- 评审对象：FDE Case Factory M5「QUOTELAB 非标制造智能报价」
- 评审日期：2026-12-16
- 评审角色：独立验收评审员（未参与产品、文章编写）

## 独立声明

本人与 QUOTELAB 原型、文章、测试与截图制作方无关，未参与任何设计、施工或文档编写。本次只读评审，未修改任何产品源码、测试或截图。除阅读提供的日志/JSON/源码/截图外，为独立验证还执行了：(1) 只读重跑 `source_original/source/bench.py`；(2) 使用系统临时目录中的独立 SQLite（`QUOTELAB_DB_PATH` 指向临时文件，不触碰交付包数据库）通过 FastAPI TestClient 复跑报价→复核→回流→训练→评测→规则发布主链路；(3) 用 TestClient 实测 `/article` 与旧截图路径状态码；(4) 直接查询同轮浏览器运行数据库 `artifacts\m5\quotelab\database\quotelab-m5-browser.db`。

## 一、自动化结果核对

| 证据 | 文件/日志实际内容 | 核对结论 |
|---|---|---|
| 9/9 API 测试 | `test-results\pytest-api-review.log`：`9 passed, 1 warning in 1.71s`。源码统计：`tests/test_api.py` 6 项 + `tests/test_review_boundaries.py` 3 项 = 9 项（健康检查/600 样本、非法输入 422、版本保留、衍生询价不覆盖、文章路由、分页、不带价回流 422、复核保留原规格与规则版本、候选不自动启用）。 | 一致，9/9 通过（仅 Starlette/httpx 弃用告警）。 |
| 6/6 算法测试 | `test-results\pytest-algorithm.log`：`6 passed in 0.38s`。`source_original/source/test_solution.py` 6 项（优于常数基线、飞轮收益、样本量收益、阶梯单调、送审比例 <50%、确定性）。 | 一致，6/6 通过。 |
| benchmark 5 组 MAPE | `test-results\benchmark.log`：老师傅基线 58.4%、规则库 13.2%、飞轮 k=30 13.9%、k=80 9.9%、k=150 9.2%；结论“13.2% 降到 9.2%（-30%）”。本人只读重跑 `bench.py`，输出数值完全一致。 | 一致，5 组均核对通过。 |
| 16.7% 代理指标与声明 | `benchmark.log` 第 12–13 行：“200 条样本 × 每条 1 个低置信字段，送审字段占比 16.7%”“只表示字段级送审占比，不等于人工工时/总工作量节省，也不测量响应时延”。算式：200×1 /（200×6）= 1/6 = 16.67%。`source_original/source/README.md` 44–47 行、`solution.py` 第 15 行、`test_solution.py` 第 56 行均有同口径声明；`test_human_review_below_half` 中的 50% 仅为测试阈值。 | 口径正确，无失实换算。 |
| 12 项 HTTP 检查 | `test-results\quotelab-http.json`：`status PASS`，12 项全部通过（health/600、合成数据提示、创建询价、复核任务、发布规则版本、无确认价拒绝回流、失败复核仍待处理、修正使用显式人工标签、原询价不覆盖、修正沿用原规则快照、候选保持不启用、候选不自动启用）；候选 CAL-003，baseline CAL-002 9.15% vs candidate 9.59%（+0.44pp）。 | 一致，12/12 通过。 |
| 20/20 Chromium 检查 | `quotelab-browser-results.json`：`status PASS`，20/20，Chromium 160.0.8195.19；涵盖 600 种子、详情匹配后端、拆解合计=规则成本（196.64）、低置信字段 tolerance、UI 价格=后端 202.62/20,261.78、回流默认关闭、人工价不预填、原报价不变、复核报价保存、修正溯源、训练样本记录、档案双报价、候选 81 样本 CAL-002、候选不自动启用（9.16 vs 9.91，+0.75pp）、重启后持久化、阅读器存在、离线无外链/无错误、无页面/控制台/网络错误。`console_entries: 0`、`network_errors: 0`。 | 一致，20/20 通过。 |
| 11 项浏览器复跑（scripted-run） | `quote-browser.json`：engine 160.0.8195.19，11 项 checks 全过；original QTE_11b669ac30 / RFQ_4b37b050a3，unit 202.62、rule_cost 196.64、CAL-BASE-001、RULE-BASE-001；revised QTE_f8f236f175 / RFQ_a9334aac72，manual_review 188.80、rule_cost 164.88、MANUAL-REVIEW、沿用 RULE-BASE-001；原 RFQ tolerance 仍为“精密”，新 RFQ 为“普通”且 source_ref 指向原询价；active 仍为 CAL-BASE-001；candidate CAL-002，81 样本，active=false，9.91 vs 9.16（+0.75pp）。 | 与同轮 DB、截图、阅读版数字一致。 |
| 4 viewport 阅读器 | `quote-reader.json` / `verify-reader.log`：320/390/768/1440 四个视口，`assets=6`，`offline=true`，输出均为“250 件：¥179.10 / 件 · 订单规则成本 ¥44774.11 · 表面处理 ¥60.00 / 件”。与 `offline-cases.json` 的 250 件条目一致。 | 一致，4/4 通过。 |
| 运行期日志 | `console.log` 为空（0 条）；`network-errors.log` 为 `[]`；`application.log` 显示两个服务进程（含重启后第二进程 64120 端口）与全部 200 响应，重启后能读 `/api/overview`、`/api/quotes?limit=200`。 | 无异常。 |
| fixes 日志 | `fixes\patch-before-check.log` 记录 `error: corrupt patch at D:/fde-case-harness/run/old-quotelab-packaging-fix.patch:53, exit=128`；`patch-after-check.log` 为 check1/apply1/check2/apply2 全 OK。 | 该 before 日志是仓库外的旧补丁路径失败记录，与本案产品无直接关系；仅作归档说明（见 B-05）。 |

## 二、11 项业务交互逐项核对

| # | 交互项 | 核对结论 | 证据 |
|---|---|---|---|
| 1 | 询价浏览 | 通过 | `02-rfq-list.png` 显示 600 条、10 条/页、60 页；`GET /api/rfqs?limit=10&offset=0` 在 `application.log` 200；代码支持编号/材料/工艺搜索与上/下一页；同轮 DB `rfqs=602`（600 种子 + 2 条人工产生的修订询价）。 |
| 2 | 订单报价创建 | 通过 | `01/03/04` 截图；`submitQuote` POST `/api/quotes`；同轮 DB `quotes=2`；独立临时库复跑得到 200 并生成报价 QTE_* 与复核 REV_*。 |
| 3 | 材料与工艺参数选择 | 通过 | 表单控件覆盖材料（Q235/304/316L/6061/H13）、工艺（车削/铣削/钻镗/磨削）、表面处理（无/发黑/镀锌/阳极氧化）、公差（普通/精密/高精）、体积、数量；`03` 正确回填 RFQ0000（304/钻镗/无/普通/562/200）；后端 `validate_spec` 对越界值返回 422。 |
| 4 | 规则成本计算 | 通过 | `04` 显示 12.85+111.38+60.00+12.42-0.01=196.64，`breakdown_sums_to_rule_cost` 断言通过；本人临时库复跑 `unit_price 202.62 / rule_cost 196.64`；DB QUOTE rule_cost=196.64376。 |
| 5 | AI/算法评估 | **不通过（展示层）** | 模型推理、训练候选、评测接口本身正确（临时库复跑：候选 CAL-002 81 样本、active=false、9.91 vs 9.16；`POST /api/models/evaluate` 返回 CAL-BASE-001 = 9.16）；但“模型评测中心”KPI/图表与“经营总览·模型基准对比”在候选生成后显示的是最新模型（候选 CAL-002，9.91%），却被页面标注为“当前生效模型版本”，与后台活跃模型 CAL-BASE-001（9.16%）及同页历史评测记录 EVAL_228ae24c6d 不一致。见 B-01。 |
| 6 | 低置信字段识别 | 通过（等义：人工标记） | 无 OCR/自动置信度，按设计由操作人在表单勾选待确认字段（`01` 默认勾选“公差待确认”）；`POST /api/quotes` 生成 Review；`06` 复核队列显示“公差待确认”；`low_confidence_field_detected` 通过；RFQ0000 无种子低置信字段时列表不误报（`03` 全不勾选）。 |
| 7 | 人工复核 | 通过 | `07` 弹窗；无确认价回流返回 422（临时库复跑 + `test_review_boundaries`）；已处理任务再提交 409（临时库复跑）；确认通过时携带规格修改被 422 拒绝；非法体积/数量 422；复核人/理由为空 422；错误均以 toast/HTTP detail 呈现，无静默失败。 |
| 8 | 报价结果确认 | 通过 | 复核“修正报价”生成独立人工报价 QTE_b2ffb24f10（188.80，18,880.00，MANUAL-REVIEW），原 QTE_05eac913e9（202.62，20,261.78，CAL-BASE-001）不变；`09` 档案并列两行；同轮 DB `reviews.status=已修正, used_for_training=1`；`08` 完成态“已修正·已回流”。 |
| 9 | 记录保存 | 通过 | 同轮 DB：quotes=2、reviews=1、training_samples=1（SMP_ab1086309e，label_price=188.8）、evaluations=1（EVAL_228ae24c6d，CAL-BASE-001，9.16）、model_versions=2、audit_logs=4（quote.calculate/review.resolve/model.train_candidate/evaluation.run）。 |
| 10 | 刷新和数据库持久化 | 通过 | `12-persistence-after-restart.png` 与 `09` 一致（2 份报价仍在）；`application.log` 第二个服务进程（14428，端口 64120）启动后 `/api/health`、`/api/overview`、`/api/quotes?limit=200` 200；`persisted_after_restart` 通过。 |
| 11 | 阅读器离线打开 | 通过 | `13-offline-reader.png` 真实渲染（含 3 内嵌截图 + 3 内联 SVG + 交互滑杆）；`verify-reader.log`：4 视口 offline=true、assets=6、无外部请求、无页面异常；内嵌 PNG 与 `qa/quote-01..03` sha256 一致；`250 件` 输出与 `offline-cases.json` 精确匹配。 |

## 三、关键业务口径与一致性核对

| 项目 | 核对结果 | 证据 |
|---|---|---|
| 202.62 vs 196.64 | 一致 | `quote-browser.json` original：unit 202.62、rule_cost 196.64；`04/05` 截图；DB QTE_05eac913c9 unit_price=202.6178…、rule_cost=196.64376…；`quotelab-browser-results.json` ui_matches_backend_quote_price。 |
| 拆解合计 | 一致 | `12.85 + 111.38 + 60.00 + 12.42 - 0.01 = 196.64`；`breakdown_sums_to_rule_cost` 重算 196.64 = rule_cost 196.64。 |
| 人工修正快照 | 一致 | `188.80 / 件`，订单 18,880.00，MANUAL-REVIEW，rule_cost 164.88（临时库复跑同样 164.88）；原询价“精密”保留，新询价“普通”且 `source_ref` 指向原询价；`original_quote_unchanged`、`revision_traceability` 通过。 |
| 复核默认不勾选回流 | 通过 | `app.js` 弹窗 checkbox 无 `checked`；`07`、`quote-02-review.png` 均未勾选；`training_opt_in_default_off` 通过；后端 `ReviewResolveInput.use_for_training=False`。 |
| 人工价不预填 | 通过 | `app.js` 确认单价 input 无 `value`，仅 `placeholder="独立核对后填写"`；`confirmed_price_not_prefilled` 通过；`07` 中 188.80 为脚本键入后的截图态。 |
| 候选模型不自动启用 | 通过 | `10/quote-03` 显示 CAL-002“未启用”、CAL-BASE-001“当前在用”；DB active 位 1/0；`candidate_not_auto_activated`、`test_training_is_candidate_only…` 通过；`overview.model_version` 仍 CAL-BASE-001。 |
| 规则版本沿用 | 通过 | 修正报价 rules_version=RULE-BASE-001（同原报价）；`test_review_keeps_original_specs_and_rule_version` 在发布新费率（hourly_rate+1）后仍沿用原快照；临时库新发布 RULE-002 后新报价使用 RULE-002，旧报价不变；找不到规则快照时返回 409。 |
| 16.7% 口径 | 通过（无失实宣称） | 仅出现在 `benchmark.log` 与 `source_original` 文档/注释，均带“字段级送审占比、非工时/工作量、不测响应时延”限定；重建阅读版、README、交付说明未引用 16.7% 推导收益；全仓 grep 未发现“工作量减少 50%+ / 响应从天级到秒级”类结论；`docs\FDE_非标制造智能报价引擎.md` 第 193 行“不能证明人工工作量减少 50%”是否定式声明而非宣称；`source_original/README.md` 顶部标签“置信分流降工作量”字面略宽，但正文已明确限定（见 B-07）。 |
| 合成数据标注 | 通过 | 列表/总览/评测/飞轮页均有“模拟样本/模拟留出集/不代表生产业务表现”提示；`/api/overview` 返回 simulation_notice；前端不展示 true_cost。 |
| 重启后数据 | 通过 | 见交互 10；DB 文件位于 `artifacts\...\database\quotelab-m5-browser.db`，重启后计数不变。 |

## 四、业务问题清单

| 编号 | 严重级别 | 位置 | 证据 | 影响 | 建议 |
|---|---|---|---|---|---|
| B-01 | **P1 阻断** | 前端 `frontend/app.js`：`renderEvaluationPage()` 第 45 行 `const metrics=models.items[0]?.metrics?.models||[]` 与副标题“当前生效模型版本的留出集评测数据”；`renderOverview()` 第 22–23 行同样取 `metrics.items[0]` 作为“模型基准对比”。页面：`11-algorithm-evaluation.png`；“经营总览”模型基准对比卡片。 | 同轮 DB：`model_versions` 中 CAL-BASE-001 active=1、calibrated mape=9.16；CAL-002 active=0、mape=9.91；`evaluations` 中 EVAL_228ae24c6d（CAL-BASE-001）= 9.16；`/api/overview` best_mape=9.16。`11` 截图却显示“残差校准模型 9.91%”，历史评测记录同屏写着 CAL-BASE-001。本人临时库复跑：训练候选后 `/api/models` 顺序为 [CAL-002(未启用,9.91), CAL-BASE-001(在用,9.16)]，`POST /api/models/evaluate` 保存并返回 CAL-BASE-001=9.16，`/api/overview` 仍 CAL-BASE-001=9.16。 | 页面把未启用候选 9.91% 当作“当前生效模型版本”的评测结果，与后台计算结果及评测快照相反；同页/跨页（总览 KPI 9.16% vs 基准对比 9.91%）自相矛盾。直接削弱本案例核心卖点“候选不自动启用、同集诚实对比”，可能误导读者/验收人认为在用模型是 9.91%。20/20 与 11 项浏览器检查未覆盖该展示一致性。 | 评测页与总览基准对比改为取 `active===true` 的模型指标（或由后端提供 active metrics 字段）；候选指标仅在“校准实验”候选卡片中以“候选（未启用）”标签单独展示；评测历史表增加 MAPE 列；新增浏览器断言：候选生成后评测页“当前生效模型”=9.16%、总览 KPI 与基准对比一致。 |
| B-02 | P2 中等 | 前端 `renderFlywheelPage()` / `10`、`quote-03` | 训练完成后页面重渲染，基础样本下拉恢复“150 条”，而同屏结果条写“81 条训练样本”，版本记录 CAL-002 写 81 条 | 用户可能误以为 150 条参与训练，与“80+1”叙述冲突 | 训练后保留下拉选择（如 80 条）或在结果中明确“基础样本 80 + 人工回流 1 = 81”。 |
| B-03 | P2 中等 | `frontend/app.js` 复核弹窗“确认后的字段（JSON 格式，可选）”；`07`、`quote-02` | 业务复核人需手写 JSON；非法 JSON 仅 toast；后端对未知字段/非法体积数量返回 422 | 业务可用性偏弱，容易输错 | 改用按字段的结构化编辑控件（材料/工艺/公差/数量等），前端同步校验，保留后端白名单校验。 |
| B-04 | P3 轻微 | 成本规则页说明文案 vs `PUT /api/rules` | 页面写“建议规则变更后重新训练校准模型”，后端实际会自动用新规则生成并启用 CAL-003（临时库复跑：RULE-002 → CAL-003） | 文案与行为不完全一致 | 改为“已自动生成绑定新规则的校准模型；可继续训练候选并用留出集评测”。 |
| B-05 | P3 轻微 | 证据包 `verification/`、`fixes/` | `verification\quote-browser.json` 为上一轮证据（engine 141.0.7390.0，QTE_3839d3780d），本轮 `qa/quote-browser.json` 与 `artifacts\...\quote-browser.json` 为 engine 160.0.8195.19（QTE_11b669ac30）；关键数值一致（202.62/196.64/188.8/9.91/9.16/+0.75）；`fixes\patch-before-check.log` 为仓库外旧补丁路径失败记录 | 归档追溯易混淆；README 指向 `verification/` 作为证据 | 重跑刷新 `verification/` 下的 JSON/日志并在归档说明注明旧补丁日志与本案无关。 |
| B-06 | P3 轻微 | `08-manual-review-completed.png` 完成复核列表 | 仅显示“RFQ_4d770c36ce · 报价复核员 / 已修正 · 已回流”，未展示报价编号、确认单价、规则版本 | 复核结果追溯信息偏少 | 完成列表补充报价编号/确认价/规则版本（后端 `/api/reviews` 已返回 quote 与 confirmed_price，可直接展示）。 |
| B-07 | P3 轻微 | `source_original/source/README.md` 第 4 行 | 方法论标签“置信分流降工作量”字面略宽 | 虽正文 44–47 行与 bench/solution/test 均有严格限定，但标签可能被脱离上下文引用 | 改为“置信分流送审占比（合成代理指标）”。 |

## 五、结论

自动化结果（9/9 API、6/6 算法、benchmark 5 组与 16.7% 限定、12/12 HTTP、20/20 Chromium、11 项脚本复跑、4/4 阅读器视口）全部与日志一致；询价浏览、报价创建、参数选择、规则成本、低置信标记、人工复核、结果确认、档案保存、重启持久化、离线阅读器均通过；202.62 / 196.64 / 188.80 / 9.91 vs 9.16 等关键数字与同轮 DB、JSON、截图一致；16.7% 口径无失实宣称。

但存在 1 项阻断级数据一致性问题：**模型评测中心与经营总览的“当前生效模型”指标在生成候选后取自未启用的候选模型（9.91%），与后台活跃模型 CAL-BASE-001（9.16%）及评测记录 EVAL_228ae24c6d 相反**，直接违背“页面显示与后台计算结果一致”和“候选不自动启用”的可观测性要求。需按 B-01 整改并补浏览器断言后复验。

**结论: FAIL**
