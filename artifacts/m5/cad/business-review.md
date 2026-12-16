# 三维 CAD 标准件库 — 独立业务/交互评审

评审日期：2026-12-16
评审对象：`D:\fde-case-harness\cases\cad\product`（server.py / model.py / seed.json / web\*）
证据目录：`D:\fde-case-harness\fde-case-factory\artifacts\m5\cad\`（JSON、日志、截图、`fixes\`）

## 独立声明

本人以独立验收评审员身份完成本评审，未参与该案例的产品、测试或文章编写。除阅读自动化结果与源码外，本人另起临时 SQLite 数据库、用本机 Python 独立启动 `product\server.py` 做了一轮端到端 API 复核（未改动任何产品文件，未修改现有测试或截图），并逐张读取核心截图（01–14 与 `replay-after-fix\` 13 张）核对界面呈现与后端判定的对应关系。仅新写本评审 Markdown 文件。

## 一、自动化结果核对（实际数字）

| 证据文件 | 声称/实际数字 | 独立核对结果 |
|---|---|---|
| `test-results\cad-api-smoke.json`（与 `fixes\windows-encoding-after.log` 一致） | 18/18 项 PASS，DB SHA-256 `d52e3536…69ee` | 清单逐项计数为 18 项全部存在；本人另用临时库独立重跑等价 API 场景，18 类行为均复现通过（见下表与第二节）。 |
| `test-results\test_model.log` | `Ran 4 tests … OK`（`tests\test_model.py`） | 源码含 4 个用例：48/47/46/空白、精度与非法值（46.99/-1/0/nan/Infinity/None/True/1E2000）、换规格三项失败、CSV 快照与公式注入中和；日志 4 点 + OK，一致。 |
| `test-results\ai_counterexample.log` | 4 行受控对照 | 48 fit/fit、47 fit vs 错写 conflict（唯一分叉）、46 conflict/conflict、空白 pending/pending；与 `tests\ai_counterexample.py` 逻辑一致。 |
| `cad-browser-results.json` | `checks_passed: 23`, `checks_total: 23`, Chromium `160.0.8195.19`, 4 条 console warning, 0 network error | 逐项计数 23 项且全部 `passed:true`；4 条均为 WebGL `GPU stall due to ReadPixels` warning，无 pageerror/error；`network-errors.log` 为 `[]`。 |
| `test-results\browser-m5-2026-12-16-after-fix.json`（`replay-after-fix`） | 13 张截图，9 组结果断言，接口约定 `9e481ea…-m5-windows-utf8` | 13 张截图均在目录中且 SHA-256 与清单逐张一致；断言包含 baseline/section/switched_variant/refusal 422/no snapshot/CSV row/48-47-46-empty/published BRG-231/403/草稿隐藏/发布可见/无页面错误/无外网请求。 |
| `fixes\windows-encoding-before.log` → `after.log` | 修复前：`server.py` `seed.json` 读取报 `UnicodeDecodeError: 'gbk' codec can't decode byte 0xbf`；修复后：18/18 PASS | 对比 `server.py:28` 已为 `read_text(encoding='utf-8')`；此为该 M5 真实缺陷修复路径，非伪造通过。 |
| 本人独立重跑（临时库） | 全部符合预期 | 48 fit、47 fit、46 conflict（仅 D fail，difference=-1）、空/0/-1/20.05/abc → pending；轴径 19 → d fail(-1)；BRG-201 + 20/47/14 → 三项 fail；46 锁定 422 且交接列表空；47 锁定 201 → H-001；件数 2.5 → 422；用途过短 → 422；工程师建草稿 403；管理员建草稿 201；工程师目录 3 条、查草稿 404；管理员目录见 draft；工程师发布 403、管理员发布 200；发布后工程师目录 4 条；D-d<3mm 草稿 422；CSV 行与快照一致；重启后 H-001（含 20/47/14、2 件、用途）与 BRG-231 仍存在。 |

## 二、实际业务交互核对表（10 项要求）

| # | 要求 | 实际结果 | 证据 |
|---|---|---|---|
| 1 | 标准件目录浏览 | **通过**。种子 3 个已发布规格 BRG-200/201/202；目录显示编号 + ⌀孔径；搜索按编号/名称过滤；无匹配显示「没有符合搜索的已发布规格。」；切件后模型标题、角标、规格同步更新。 | 截图 `01`、`02`、`03`、`09`、`12`、`replay-after-fix\published-1440.png`；`GET /api/parts`（本人独立请求返回 3 条 + 发布后 4 条）；`app.js` `renderCatalog/activate/search`。 |
| 2 | 型号规格选择 | **通过**。点选 BRG-201 后几何真实改变（孔径 25、外径 52、宽 15，13 个网格对象），保留现场条件后 d/D/B 三项全部 fail 并显示冲突；切回 BRG-200 恢复。 | 截图 `03`；`cad-browser-results.json` `switch_part_model_geometry`；`viewer.js` `bearingGeometry/put/report` 顶点测量；本人独立 `/api/check` BRG-201。 |
| 3 | 20/47/14 标准规格 | **通过**。seed 存十分之一毫米整数 200/470/140；界面规格列显示 20/47/14，CSV 与交接快照同为 20/47/14；3D 顶点实测 bore=20、外径 47、宽 14（包络 37.01–47）。 | `seed.json`；截图 `01`、`04`、`07`、`replay-after-fix\handoff-390.png`；`browser-m5…after-fix.json` `baseline/envelope`；`H-001.csv`。 |
| 4 | 48 合格边界 | **通过**。默认现场条件 20/48/14 判定 fit，界面绿色「可交复核」，锁定按钮可用；API 返回 fit。 | 截图 `01`；`cad-browser-results.json` `default_spec_20_48_14`、`homepage_fit_status`；本人 `/api/check 48 → fit`。 |
| 5 | 47 临界边界 | **通过**。47 等于外径上限 → 名义上不超限，判定 fit，按钮可用并可锁定生成 H-001；错误策略仅在 47 处分叉（`ai_counterexample.log`）。产品与文章均明确“相等只表示不超名义上限，不表示制造间隙”。 | 截图 `04`、`replay-after-fix\fit-boundary-1440.png`；`cad-browser-results.json` `47_mm_boundary_fit`；本人 `check 47 → fit`、`lock 47 → 201 H-001`。 |
| 6 | 46 冲突阻断 | **通过**。46 仅 D 项 fail，界面 D 行高亮并给出「外径空间少 1 mm（46 < 47）。」，结果「不能锁定」，按钮禁用；直接 POST `/api/lock` 返回 422「名义拦截：未锁定、未生成交接记录。」，交接列表仍为空，无快照写入。 | 截图 `05`、`replay-after-fix\fit-blocked-1440.png`、`fit-blocked-390.png`；`cad-browser-results.json` `46_mm_conflict_blocks_lock`、`46_mm_api_lock_rejected_422`、`conflict_creates_no_snapshot`；本人独立复测。 |
| 7 | 空值/异常输入 | **通过**。空字符串、0、负数、超过 0.1 mm 精度、非数字均按 missing → `pending`（UI「条件待补齐」，按钮禁用，不报错崩溃）；件数非 1–1000 整数 → 422「件数须为 1 到 1000 的整数。」；用途长度/换行校验 → 422；草稿 D-d<3 mm、编号格式、重复编号分别 422/409。 | 截图 `06`；`cad-browser-results.json` `empty/zero/negative_input_pending`；本人复测 0/-1/20.05/abc、2.5 件数、短用途、D-d<3mm 草稿；`model.py tenth()`、`server.py` `/api/lock`、`/api/draft`。 |
| 8 | CSV 快照导出 | **通过**。下载 `H-001.csv` 含 UTF-8 BOM、14 列、一行 H-001（已锁定、BRG-200、R1、20/47/14、轴径20/外径上限47/宽度上限14、2 件、用途、可交复核），与 H-001 快照字段一致；导出读取 `handoffs` 表内 JSON 快照，不回查 `parts` 当前目录；对以 `= + - @` 开头的文本做前导单引号中和。 | `H-001.csv`（`browser-screenshots` 与 `replay-after-fix` 同名文件内容相同）；截图 `07`、`08`；`cad-browser-results.json` `csv_snapshot_export`；`model.py csv_snapshot()`；`test_model.py` 第 4 用例。 |
| 9 | 角色权限验证 | **通过（限定为本地演练角色）**。`/admin` 以 admin 角色请求；工程师 `POST /api/draft` → 403「在本地演练中，只有目录管理员能发布规格。」；管理员建草稿 201、发布 200；工程师 `GET /api/parts` 不含草稿、对草稿 `/api/check` 返回 404；发布后工程师可见并检索到 BRG-231。界面/文章均明确标注“本地演练角色入口，不是账户鉴权”。 | 截图 `09`、`10`、`11`、`12`、`replay-after-fix\draft-1440.png`、`published-1440.png`；`cad-browser-results.json` `engineer_cannot_draft_403` 等 4 项；本人独立复测 403/201/200/404。 |
| 10 | SQLite 重启持久化 | **通过**。API smoke 停服后同库重启读取 H-001（第 18 项）；Chromium 回归停服重启后 H-001 卡片与 BRG-231 仍在目录并可选中（BRG-231 网格 44/12）；本人独立重启后 H-001（20/47/14、2 件、用途）与 4 个已发布规格均保留。 | `cad-api-smoke.json` `SQLite restart persistence`；`cad-browser-results.json` `handoff_persists_after_restart`、`published_part_persists_after_restart`；截图 `13`（与 07 同哈希）、`14`（含 BRG-231 但为核对中瞬态）；`server.py init()` `INSERT OR IGNORE` 与独立 sqlite 文件。 |

## 三、数据一致性、持久化与权限核对

1. **前后端计算一致性**：前端不在本地复算判定，每次输入变更调用 `/api/check`，结果标题、行状态（`data-state`）、错误文案均由服务端 `assess()` 的 `fields/status/difference` 渲染；行内「当前规格」数字直接来自 `GET /api/parts`；`viewer.js` 用同一 `part.d/D/B`（十分之一毫米）生成几何。抽查 46 时前后端与截图文案「外径空间少 1 mm（46 < 47）」三者吻合；BRG-201/BRG-231 的界面数值与网格测量、JSON 记录一致。
2. **防竞态**：`app.js` 以 `sequence` 只接受最新 `check` 响应，换件时先清空行状态并显示「正在核对」、禁用锁定；`tests/reordered_response.py` 将真实 46 响应延后到 48 之后，界面最终仍按 48 显示 fit（`evidence\reordered-v1.json`），与文章叙述一致。锁定提交期间 `locking` 互斥，防重复提交。
3. **事务与快照**：`/api/lock` 使用 `BEGIN IMMEDIATE`，同事务内读指定 `id+revision`（仅 published）、重算、校验件数/用途、写入 JSON 快照并提交；冲突时抛 422 回滚，无 `handoffs` 行。导出 `csv_snapshot` 只读该快照，不重查目录，满足“交接的是当时结论而非当前目录”的业务语义。
4. **输入规范**：`tenth()` 以 `Decimal` 拒绝 NaN/Infinity/布尔/非正/超过 1000 mm/超过 0.1 mm 精度，存储统一为十分之一毫米整数，避免浮点比较误差；47 与 47 在整数域比较相等。
5. **CSV 安全**：UTF-8 BOM 防 Excel 乱码；文本单元格若以 `= + - @` 开头加单引号，降低公式注入风险（`test_model.py` 覆盖 `=1+1`）。
6. **权限边界（真实限制）**：角色由 URL 查询参数 `?role=admin` 决定，无会话/口令；`/admin` 页面自身固定以 admin 角色请求，因此任何能打开本机页面的人都可进入管理页；`/api/handoffs` 不对角色做过滤。此设计在页面右上角（桌面）、README、文章与需求 `CAD04` 中均明确声明为“本地演练、不是鉴权”，与对外表述一致，不构成虚假宣称；但**不可**将本产品直接暴露到不可信网络或当作真实权限系统。
7. **持久化**：SQLite 文件为唯一状态源；`init()` 幂等建表并以 `INSERT OR IGNORE` 写入 seed，重启不会重置草稿/发布状态或交接记录；已由 18/18 API、23/23 浏览器回归及本人临时库复测三重确认。
8. **应用日志异常**：`application.log` 末尾有一次 `ConnectionAbortedError: [WinError 10053]`（浏览器关闭/切换页面中止 `/api/check` 请求时，`server.py send()` 往已断开的套接字写入）。该异常发生在只读 check 请求，不影响数据或后续请求，但服务端打印了完整 traceback，属健壮性瑕疵。

## 四、业务问题清单

| 编号 | 级别 | 位置/证据 | 问题 | 整改建议 |
|---|---|---|---|---|
| B-01 | 轻微（非阻断） | `application.log` 第 90–117 行 | 客户端中止连接时服务端抛未捕获 `ConnectionAbortedError` traceback（WinError 10053）。 | 在 `App.send()` 写入处捕获 `ConnectionError/BrokenPipeError`，或覆写 `handle_error` 忽略客户端断开；不影响判定正确性。 |
| B-02 | 轻微（非阻断） | `cases\cad\README.md` 第 10 行 | 仍写「Linux 云端已跑，Windows 未验证」，与 M5 的 Windows UTF-8 修复及 18/18、23/23 通过记录不一致（文档过期）。 | 更新为“Linux 与 Windows 均已回放通过（Windows 需 UTF-8 读取 seed）”，并附 `fixes\windows-encoding-after.log` 指引。 |
| B-03 | 轻微（证据） | `browser-screenshots\14-persistence-catalog-restart.png` | 截图落在 `#fit-result` 的「正在核对」瞬态，未展示重启后 BRG-231 的稳定「可交复核」状态；虽不影响持久化事实（API 与 JSON 断言已覆盖），证据可读性弱。 | 脚本在截图前 `expect(#fit-result).to_have_attribute('data-status','fit')`；或补一张稳定态截图。 |
| B-04 | 提示（设计边界） | `server.py` 角色逻辑 | 角色仅由 `?role=` 参数区分，`/admin` 页面自动带 admin；`/api/handoffs` 不区分角色；锁定后按钮会重新可用，可继续生成 H-002 等重复快照。 | 保持“本地演练”用途时无需改；如需扩展，应加会话口令、交接列表按角色过滤，并在锁成功后给出“已生成 H-001，如需再次锁定将生成新交接单”的提示。 |
| B-05 | 提示（性能） | `console.log`、`viewer.js` | `preserveDrawingBuffer:true` 引起 4 条 WebGL `GPU stall due to ReadPixels` warning（非错误）。 | 若无固定帧缓冲读取需求，关闭该选项或按需开启。 |
| B-06 | 提示（错误语义） | `model.py assess()` | 输入非法（0/负数/超精度/非数字）统一映射为 `missing → pending`，界面显示「请输入完整正数，精确到 0.1 mm。」，不会指明是哪一条格式错误；对教学场景足够，但严格业务系统可能希望区分“格式非法”和“未填写”。 | 可保留现状；如需更精确，后端在 `fields` 增加 `invalid` 标记并在文案区分。 |

未发现阻断性业务缺陷：无假按钮（目录、搜索、三种视图模式、重置视角、锁定、打开交接、导出 CSV、发布草稿、保存草稿、导航均经代码与回归/本人复测确认有效）；无静默失败；错误提示与后端判定一致；页面数据与后端计算一致。

## 结论

结论: PASS
