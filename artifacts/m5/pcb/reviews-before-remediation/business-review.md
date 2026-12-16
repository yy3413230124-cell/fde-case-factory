# PCB Atlas 三维检修图谱 · 独立业务评审

## 独立声明

- 本评审由未参与该案例产品、文章与测试编写的独立验收评审员完成。
- 评审对象：`D:\fde-case-harness\cases\pcb\` 的 `source-standalone.html`、`prototype-offline.html`、构建/验证脚本、`evidence/`；`D:\fde-case-harness\fde-case-factory\artifacts\m5\pcb\` 下的 JSON、日志与截图；以及文章 HTML/PDF。
- 除阅读现有 JSON/日志/截图外，已用真实 Chromium（Playwright，`offline=True`，无文件写入）独立打开 `prototype-offline.html` 进行只读复验，核对数据计数、3.60 拦截、3.31 待复核、2.86 不变、3.29 同步、学员视角与预置工单复核路径；未修改任何产品源码、测试或截图。
- 评审结论不基于 JSON 摘要单独得出；JSON 未覆盖的路径（AN-0002 预置工单复核、学员跨页可见性、无效输入提示）均已实测。

## 一、自动化结果核对

| 来源 | 声明结果 | 独立核对 |
|---|---|---|
| `artifacts\m5\pcb\verification.json`（与 `cases\pcb\evidence\verification.json` SHA-256 一致，文件逐字节相同） | 13 项检查全部记录：断网 WebGL 2、3V3 与 TP3 定位一致、复测值不自动填充、3.60 不能提交、3.31 只进待复核、待复核时公开读数仍 2.86、退回保留 3.31 历史、学员只读已关闭、关闭后同步 3.29、刷新后保存、本地助手使用已复核读数并标明教学数据、桌面无错误无联网、390px 无溢出 | 13 项名称齐备；`test_environment` 为 Chromium 160.0.8195.19 / SwiftShader / offline / 1512、390 视口；6 张 `01-workbench.png`…`06-mobile.png` 的 SHA-256 与 `evidence\`、`scripted-run\` 实际文件逐项一致（前缀 `92a685cd`、`f30b1fcb`、`8620996a`、`2e0890fb`、`a8692d47`、`822f1520`）。独立复验确认了其中核心数据断言（见下文）。 |
| `artifacts\m5\pcb\pcb-browser-results.json` | status PASS，Chromium 160.0.8195.19，checks_passed 21 / checks_total 21，external_requests 0，console_entries 4 | 21 项均 `passed: true`，名称覆盖网络选项与数据集、离线 WebGL2 画布、56/14 等计数、TP3/U3 详情、U3 网络芯片、网络成员、三行测量、初始案例、越界拦截、待复核不改公开读数、退回保留历史、批准后同步、刷新持久化、文章 7 节、文章图片与布局、内嵌工作台离线、无外部请求、无控制台/页面错误。`console.log` 仅 4 条 SwiftShader `ReadPixels` 性能警告，无 error；`network-errors.log` 为 `{"external_requests": []}`。 |
| `artifacts\m5\pcb\reader.json`（与 `evidence\reader.json` 一致） | 4 个视口：320/390/768/1440 均 `no_horizontal_overflow: true`、`all_images_loaded: true`，390/1440 `interactive_exercise: true`；PDF 3 页，chars 505/667/632，vertical_span 0.656/0.721/0.629；HTML/PDF 哈希记录在案 | 实际 HTML/PDF 文件哈希与 `reader.json` 记录一致（HTML `4ff8409d90bebc27…`、PDF `b5300811a144c35e…`），`artifacts\m5\pcb\reader\` 三个文件与 `cases\pcb\` 同名文件逐字节相同；`verify-article.log` 输出与 `reader.json` 一致；PDF 实际 3 页（PyMuPDF 复核 chars 505/667/632）。 |
| `artifacts\m5\pcb\test-results\verify-product.log` | 内容 | 与 `verification.json` 一致（13 项 + 哈希）。 |
| `artifacts\m5\pcb\test-results\verify-article.log` | 内容 | 含 4 视口结果与 3 页占用；另有 `fitz` 弃用 FutureWarning，不影响结果。 |
| `build-offline.log`、`build-case.log` | 0 字节 | 成功构建时脚本无输出；产物（`prototype-offline.html`、文章 HTML/PDF）均存在且哈希与记录一致。证据价值偏低，但不影响产物核对。 |
| `fixes\pcb-build-offline-before.log`、`fixes\pcb-build-case-before.log` | 先前失败记录 | 均为 Windows 默认 GBK 读取 UTF-8 文件导致的 `UnicodeDecodeError`；现 `build_offline.py`、`build_case.py` 已显式 `encoding='utf-8'`，构建成功。修复真实有效。 |

### 独立只读复验（Playwright，offline=True，1512×1080，未写入任何文件）

- `#partCount` = 56，元件列表行 = 56；网络下拉选项 = 15（全部 + 14）；分区按钮 = 6（全部 + 5）；初始案例 3 行，KPI = 可见记录 03 / 待分析 01 / 待复核 01 / 已关闭 01。
- TP3 详情含 `2.86 V`、`参考 3.14–3.47 V`、`来源 模拟读数`；U3 详情含 `SOT-223`、`引脚 4`、`连接网络 3 条`、`2.86 V`。
- 工程师打开 AN-0001 时复测输入框初值为空（`""`）。
- 填 `3.60` 点击提交：弹窗保持打开（原生校验拦截），`validationMessage` = `Value must be less than or equal to 3.47.`；toast 仍为上一次“已切换为维修工程师”（应用自身中文提示未触发）；AN-0001 仍为“待分析”。
- 改填 `3.31` 提交：弹窗关闭；AN-0001 行显示“待复核”；localStorage（键 `pcb-atlas-ctrl24-v2`）中 AN-0001 `reading: 3.31`、`status: 待复核`、`measurementRevision: 1`，`3v3` 测量值仍为 `2.86`、`revision: 1`。
- 主管对预置 **AN-0002（待复核）** 选择“通过复核”并填写意见后提交：弹窗保持打开，toast 为“关联测试点已更新，请退回并重新复测”，AN-0002 仍为“待复核”（详见 B-01）。
- 学员视角：检修记录表仅 1 行（AN-0003 已关闭），KPI 可见记录 01 / 待分析 00 / 待复核 00 / 已关闭 01，`newCaseBtn` 禁用、状态筛选禁用；但通过 U3 详情“检修”页签可读到 AN-0001（待分析）内容并打开只读详情弹窗，BOM 中 U3/C1 两行仍显示“待分析/待复核”（详见 B-02）。
- 全程 `pageerror` = []，外部请求 = []，未联网。

## 二、8 项业务交互逐项核对

| # | 交互项 | 结论 | 证据与说明 |
|---|---|---|---|
| 1 | PCB 项目加载 | 通过 | DATA 解析：components 56、nets 14、measurements 3、cases 3、zones 5；DOM 实测 56 行/15 个网络选项/6 个分区按钮；页面标注 120 × 80 MM / 4 LAYERS、功能分区 05、连接网络 14；`01-product-homepage.png` 首屏即加载完成并渲染三维板卡。 |
| 2 | 电路板视图浏览 | 通过 | `createBoard` 使用 `THREE.WebGLRenderer`、`OrbitControls`、透视相机、灯光、四层堆叠、56 个依 DATA 生成的 3D 元件、丝印 Canvas 贴图、按网络生成的走线；提供立体/俯视/背面、暂停/恢复旋转、分层展开滑块、元件/丝印/网络走线/内层/背面/显示全部位号图层开关、拖拽旋转/滚轮缩放/点击拾取。`01`（等轴测）、`02`–`05`/`12`（俯视 3V3 高亮态）、`06-mobile`（390px）均可见真实变化；无 WebGL 时明确报错而非静态替代（源码 `initBoard`）。 |
| 3 | 元件定位 | 通过 | 搜索 `TP3`/`U3` 过滤列表，选中后 `BoxHelper` 橙色选择框套住目标（`03`/`04` 放大后清晰可见），详情联动更新为同一对象；3D 画布支持射线拾取元件（源码 `pointerup` → `selectPart`）。`03-component-locate-tp3.png`、`04-component-detail-u3.png`。 |
| 4 | 元件信息查看 | 通过 | 右侧详情含位号、名称、值/封装、状态徽标、概览规格、测量卡（值/参考/来源）、网络页签、检修页签、问助手页签；TP3 与 U3 显示同一 3v3 测量值 2.86 V（共用键），但 AN-0001 仍归 U3；`03`/`04`/`05`/`12` 与独立复验一致。 |
| 5 | 网络关系查看 | 基本通过（有低优先改进） | 网络下拉 14 条；选择 3V3 后三维场景高亮该网络元件与走线、其余降透明（`03`/`05` 可见 J1、Y1 等明显变淡）；U3 网络页签三枚芯片 5V/3V3/GND 及成员列表与 DATA 前 10 个成员逐项一致（核对详情见下）；点击芯片更新 `state.net` 与 3D。不足：成员列表仅展示前 10 个 + “…”（3V3 共 21、GND 共 42），无完整展开（V-06）。 |
| 6 | 测量和检修交互 | **部分通过（存在阻断缺陷）** | 主流程 AN-0001 全部通过：`07` 初始待分析、`08` 3.60 被拦、`09` 工程提交 3.31 进入待复核且读数仍 2.86（`06`/`scripted-run/05-measure` 对比）、`10` 主管退回保留 3.31 历史并回待分析、`11` 复核 3.29 关闭、`12` 读数同步 3.29 且刷新保留（`verify_product` + 独立复验）。但：① 预置待复核工单 AN-0002 点“复核”→“通过复核”被错误拦截，提示“关联测试点已更新，请退回并重新复测”，无法通过（B-01）；② 越界 3.60 仅靠浏览器原生校验、无中文内联错误（B-05）。 |
| 7 | 状态变化 | 通过（AN-0001 主线）；AN-0002 受阻 | AN-0001：待分析 →（3.31）待复核 →（退回）待分析 →（3.29）待复核 →（通过）已关闭；KPI `01/01/01` → `00/02/01`（`09`）→ `01/01/01`（`10`）→ `00/01/02`（`11`）；测量值 2.86 → 3.29，来源“模拟读数” → “人工复核记录”；状态徽标 待分析→待复核→正常；处理历史逐步追加（登记标注/提交检修/退回补充/复核关闭），刷新后 localStorage 恢复。 |
| 8 | 离线运行验证 | 通过 | `prototype-offline.html` 将 Three.js 0.180.0（module + core + OrbitControls）以 data URL 内嵌 importmap，无 CDN；独立离线复验无外部请求、无页面错误；`verify_article` 在 offline 上下文验证 4 视口与 390/1440 展开工作台后 `data-board-ready=true` 且 TP3 为 2.86；`14-offline-article-workbench.png`、`reader-390/1440.png` 可见内嵌真实工作台。 |

### 补充：角色边界核对

- 通过：学员在“检修记录”页只见已关闭案例（表格 1 行）、登记按钮禁用、筛选禁用（`verify_product` 与独立复验）；主管/工程师按钮文案随状态与角色变化（待分析+工程师→填写检修与复测；待复核+主管→复核；其余→查看详情）；非主管不能进复核提交（`openReviewModal` 内再次校验角色与状态）。
- **未通过**：学员可通过“板卡图谱 → U3 → 检修页签”看到 AN-0001（待分析）的标题/状态/描述并点“打开记录详情”打开只读弹窗；BOM 页对学员仍显示 U3“待分析”、C1“待复核”。与“培训学员只读浏览已关闭示例”“学员只读已关闭记录”相矛盾（B-02）。角色切换为页面内下拉，非真实身份鉴权；页脚与 README 已说明“岗位切换用于教学”，未宣称真实鉴权，这一点表述合规。

## 三、数据一致性与离线核对

### 数据集（从 `source-standalone.html` 的 `DATA` 解析并与 UI/截图对照）

- 元件 56、网络 14、功能分区 5、测量项 3、案例 3、板卡 120×80 mm、4 层。
- 测量项：
  - `24v` 输入电源 24.08 V，参考 22.8–25.2，点位 J1·C1，revision 1，来源“模拟读数”；
  - `5v` 5V输出 5.02 V，参考 4.75–5.25，点位 TP2·U2·C2；
  - `3v3` 3.3V输出 2.86 V，参考 3.14–3.47，点位 TP3·U3·C3。
- 网络成员数：VIN24 7、5V 14、3V3 21、GND 42、UART_TX 3、UART_RX 2、RS485_A 5、RS485_B 5、ADC_SPI 2、AIN1 8、SWDIO 2、SWCLK 2、CLK 4、RESET 3（合计 14 条）。
  - `05-network-relationships.png` 三项前 10 成员与 DATA 顺序一致：5V `U2·L1·C2·U3·TP2·U4·R3·R1·R2·C9`；3V3 `U3·C3·TP3·U1·C6·C7·C8·U5·U6·J2`；GND `J1·C1·C2·U2·U3·TP1·U1·U4·U5·J2`；`pcb-browser-results.json` 的 `network_members_match_dataset` 与之一致。
  - 元件→网络反向核对：TP3 仅 3V3（1 条），U3 为 5V/3V3/GND（3 条），C3 为 3V3/GND 且与 TP3、U3 共用 `3v3` 测量项（`measurement:"3v3"`），AN-0001 `componentId:"U3"`、`measurementKey:"3v3"`。
- 初始案例：AN-0001 U3 待分析 阻断；AN-0002 C1 待复核 关注（reading 24.08，measurementKey 24v）；AN-0003 R7 已关闭 关注。与 `07-repair-records-initial.png` 一致。
- 流程后数据：3.31 提交后 AN-0001 `status: 待复核`、`reading: 3.31`，`3v3.value` 仍 2.86；退回后 `status: 待分析`、历史新增“退回补充”、`reading` 保留 3.31；3.29 通过后 `3v3.value = 3.29`、`revision: 2`、`source: 人工复核记录`，AN-0001 已关闭；与 `09`/`10`/`11`/`12`/`scripted-run/05-measure` 及独立复验一致。
- 持久化：键 `pcb-atlas-ctrl24-v2`，仅保存 `cases` 与 `measurements`；刷新后恢复（`verify_product` 第 10 项 + 源码 `persistPractice`）。无 `fetch`/`XMLHttpRequest`、无生产数据库调用。
- 角色：页面下拉切换 `manager/engineer/learner`，客户端状态；无登录/鉴权/服务端；页脚写明“岗位切换用于教学，不写入生产数据库”。
- 助手：`sendAi` 为本地规则分支（作用/网络/读数/检修/默认），读数分支明确输出“是教学模拟数据，不是仪器实测”，不修改状态；无 LLM 网络调用。
- 离线：`prototype-offline.html` 内嵌 vendor 三文件；`build_offline.py` 替换 importmap 与部分文案；文章 HTML 以 base64 内嵌整个离线原型，点击 CTA 时才注入 iframe（`srcdoc`），离线可用。
- 产物一致性：`cases\pcb\` 与 `artifacts\m5\pcb\reader\` 的 HTML/PDF/`prototype-offline.html` 逐字节一致；`evidence` 与 `artifacts` 的 `verification.json`/`reader.json` 一致；6 张脚本截图哈希与 `verification.json` 一致。

### 事实边界逐条核对

| 事实边界 | 核对结果 |
|---|---|
| CTRL-24 为教学仿真板卡（120×80 mm、56 元件、14 网络） | 一致（数据、UI、截图、文章） |
| 初始 TP3 模拟读数 2.86 V（参考 3.14–3.47 V） | 一致 |
| AN-0001 归 U3，共享测量键 3v3 | 一致（U3/TP3/C3 同一 `3v3`） |
| 工程师提交 3.31 仅进入待复核，公开读数仍 2.86 | 一致（代码 + 独立复验 + 截图） |
| 主管退回保留 3.31 历史 | 一致（`10`、localStorage、验证项） |
| 复测 3.29 经主管批准后关闭并同步读数 3.29 | 一致（`11`/`12`、验证项） |
| 本地浏览器存储而非生产数据库 | 实现一致（localStorage，无数据库）；但业务联动页 UI 文案声称“当前应用使用自身数据库保存数据”（B-03，产品内自相矛盾） |
| 角色切换不是真实身份鉴权 | 实现为客户端下拉，未宣称鉴权；页脚/README 已说明教学岗位切换。但学员可见未关闭记录（B-02） |
| 不接真实仪表/生产数据库/LLM | 一致（无网络请求、无 fetch/XHR、AI 为本地规则） |
| 离线可运行 | 一致（离线 Chromium 验证、文章内嵌工作台离线加载） |

## 四、业务问题清单

| 编号 | 级别 | 位置 | 证据 | 建议 |
|---|---|---|---|---|
| B-01 | **阻断（高）** | 检修记录 → 预置工单 AN-0002（C1，初始“待复核”）→ 主管“复核”→“通过复核” | `DATA.cases` 中 AN-0002 无 `measurementRevision` 字段，而 `openReviewModal` 批准分支要求 `c.measurementRevision === m.revision`（初始 24v revision=1）。独立复验：提交后弹窗不关闭，toast “关联测试点已更新，请退回并重新复测”，AN-0002 仍“待复核”，无法自然通过；`07-repair-records-initial.png` 明确展示该“复核”按钮。 | 在种子数据 AN-0002 增加 `measurementRevision: 1`，或评审时回退为 `c.measurementRevision ?? m.revision`；为“预置待复核工单可通过复核”增加浏览器用例。 |
| B-02 | **阻断（高）** | 角色边界：学员（learner）跨页可见未关闭记录 | 独立复验：学员在“板卡图谱 → U3 → 检修”页签可读到 `AN-0001 · 3.3V输出偏低… 当前状态：待分析` 并可点“打开记录详情 ↗”打开 AN-0001 只读弹窗（含问题描述与处理历史）；BOM 页仍显示 U3“待分析”、C1“待复核”。与 `renderCases`/帮助/README 的“只读查看已关闭案例”不符；`verify_product` 仅检查检修记录表 `[data-case="AN-0001"]` 数量为 0，未覆盖该路径。 | 对 learner 统一过滤：`caseFor`、`renderDetail` 检修页签、`renderBom` 状态列、`openCaseModal` 均按“仅已关闭”处理或对未关闭显示“无权限/未关闭”；补充跨页角色边界用例。 |
| B-03 | 中 | “业务联动”页“外部系统边界”卡（`06-measurement-overview.png`、`scripted-run/05-measure.png`、`prototype-offline.html`） | 卡片文案“当前应用使用自身数据库保存数据。”与离线单文件实际 localStorage、页脚“当前浏览器本地保存…不写入生产数据库”及案例事实边界矛盾。 | 改为“当前教学原型在浏览器本地保存记录；未连接生产数据库。”并同步重新构建离线包与文章证据图。 |
| B-04 | 中 | “使用帮助”页“岗位边界”卡 | 文案称“检修主管负责复核与**恢复演示数据**”，但全站与 JS 无任何重置/恢复入口（`reset`/`重置`/`清空` 检索均为 0）。用户一旦操作后无法在 UI 内恢复初始演示状态。 | 实现“恢复演示数据”按钮（清空/重置 `pcb-atlas-ctrl24-v2` 并重渲染），或删除该表述。 |
| B-05 | 低–中 | 提交检修弹窗的越界复测值（`08-repair-invalid-reading.png`） | 输入 `type=number min/max required` 触发浏览器原生校验，绕过 `onsubmit`，应用内中文提示 `复测值须在 3.14–3.47 V 范围内` 永不显示；默认 Chromium 原生消息为英文；截图中仅红边无文字。 | 表单加 `novalidate` 并由应用处理 `onsubmit` 校验，或在输入框下方显示内联中文错误并用 `setCustomValidity` 本地化。 |
| B-06 | 低 | U3 网络页签关联元件列表（`05-network-relationships.png`） | 仅展示前 10 个 + “…”（3V3 共 21、GND 共 42），无展开/完整列表，影响“网络成员”完整核对。 | 增加展开/滚动完整列表或“查看全部 N 个元件”。 |
| B-07 | 低 | “问助手”页签免责声明（源码 `renderDetail` AI 页） | 文案“本独立原型使用本地示例回答；**原项目通过文本生成插件流式调用**。”将内部/原项目实现细节暴露给教学用户。 | 删除“原项目…”句，保留“本地规则回答、只读、不修改记录”。 |
| B-08 | 低 | 构建证据 | `test-results\build-offline.log`、`build-case.log` 为 0 字节，无法从日志证明构建执行过程。 | 构建脚本输出被替换的 importmap 键、产物大小/哈希，便于追溯。 |

## 结论: FAIL

理由：核心 AN-0001 教学闭环（定位 → 3.60 拦截 → 3.31 待复核且公开读数仍 2.86 → 退回保留 3.31 → 3.29 复核关闭并同步 → 刷新持久化 → 离线运行）真实可用，13 项 `verify_product`、21/21 Chromium 检查、4 视口与 PDF 3 页结果与产物一致，数据与事实边界绝大部分吻合。但独立复验发现两处阻断级缺陷，且自动化用例未覆盖：

1. **B-01**：界面上可见的预置“待复核”工单 AN-0002 无法通过复核，给出错误原因提示“关联测试点已更新”，复核路径死路（种子缺 `measurementRevision`）。
2. **B-02**：产品明确承诺“学员只读已关闭记录”，但学员可通过板卡图谱检修页签/弹窗与 BOM 看到未关闭的 AN-0001 详情与状态，角色边界被突破（只读但越界可见）。

另有 B-03（“自身数据库”失实文案）、B-04（“恢复演示数据”无入口）、B-05（越界提示仅原生英文校验）等中低问题。建议修复 B-01、B-02、B-03 并补齐对应浏览器用例后重新构建离线包、文章与证据，再复验。
