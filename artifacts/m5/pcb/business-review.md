# PCB Atlas 三维检修图谱 · 整改后独立业务评审

## 评审对象与独立声明

- 本评审由未参与该案例产品、文章、测试编写及上一轮评审的全新独立验收评审员完成；不基于 JSON 摘要单独放行，所有上一轮阻断问题均经个人亲自实测复核。
- 评审对象：`D:\fde-case-harness\cases\pcb\` 的 `source-standalone.html`、`prototype-offline.html`、`build_offline.py`、`build_case.py`、`verify_product.py`、`verify_article.py`、`evidence/`；`D:\fde-case-harness\fde-case-factory\artifacts\m5\pcb\` 下的 JSON、日志、fixes、截图；以及文章 HTML/PDF。
- 已用真实 Chromium（Playwright，`offline=True`，1512×1080）独立打开 `prototype-offline.html` 与构建后文章 HTML，运行两段个人编写的只读复测脚本（结果保存于系统临时目录），覆盖：预置 AN-0002 批准关闭、学员在详情页签/列表/BOM/弹窗的角色边界、越界 3.60 中文提示、必填中文提示、3.31 待复核与 2.86 不变、学员可见已关闭记录、56 个 BOM 标注按钮禁用、文章内嵌 iframe 离线运行等。未修改任何产品源码、测试或截图；临时脚本与裁剪图仅位于系统临时目录。
- 已核对构建日志中的字节数与 SHA-256 与实际产物逐项一致；核对 `cases\pcb\evidence\` 与 `artifacts\m5\pcb\` 的 JSON/截图/HTML/PDF 一致性。上一轮评审原文保留在 `reviews-before-remediation/`。

## 一、查看过的证据与实测列表

| 证据 | 核对结果 |
|---|---|
| `artifacts\m5\pcb\pcb-browser-results.json` | `status PASS`，`checks_passed 26 / checks_total 26`，Chromium 160.0.8195.19，`external_requests 0`，`console_entries 4`。26 项含新增：`network_members_match_dataset`、`connections_copy_matches_local_storage_boundary`、`learner_cannot_read_open_case_in_detail_tab`、`learner_bom_hides_open_case_status`、`help_removes_fake_reset_claim`、`out_of_range_reading_blocked_with_chinese_message`、`preseeded_pending_case_an0002_can_be_approved`、`no_external_requests`、`no_console_or_page_errors` 等，逐项 `passed: true`。 |
| `artifacts\m5\pcb\verification.json`（与 `cases\pcb\evidence\verification.json` diff 一致） | 13 项检查齐备；`test_environment` Chromium 160.0.8195.19 / SwiftShader / offline / [1512,390]；`artifact_sha256` 含新增 `00-measure-initial.png`（`63ad8bcf…`）及 01–06；逐项重算 `cases\pcb\evidence\*.png` 哈希全部一致。 |
| `artifacts\m5\pcb\reader.json`（与 `cases\pcb\evidence\reader.json` diff 一致） | 4 视口 320/390/768/1440 均 `no_horizontal_overflow: true`、`all_images_loaded: true`，390/1440 `interactive_exercise: true`；PDF 3 页 chars 599/762/701，vertical_span 0.700/0.846/0.665；HTML/PDF 哈希 `a5832103…` / `a8e53764…` 与重算一致。 |
| `test-results\build-offline.log` | `prototype-offline bytes 1101134 sha256 3a1a9128415f71e5…`，与 `cases\pcb\prototype-offline.html` 及 `artifacts\...\reader\prototype-offline.html` 重算一致（上一轮 0 字节问题已修）。 |
| `test-results\build-case.log` | `article-html bytes 1797612 sha256 a5832103… sections 7 embedded-images 8`，与实际 HTML 字节/哈希一致。 |
| `test-results\verify-product.log` / `verify-article.log` | 内容与 `verification.json` / `reader.json` 逐项一致；`verify-article.log` 仅有 `fitz` 弃用 FutureWarning，不影响结果。 |
| `console.log` / `network-errors.log` | console 仅 4 条 SwiftShader `ReadPixels` 性能警告，无 error；网络错误 `{"external_requests": []}`。 |
| `fixes\pcb-build-offline-before.log` / `pcb-build-case-before.log` | 保留的 GBK 解码失败记录；当前脚本均显式 `encoding='utf-8'` 并输出字节数与哈希，修复真实有效。 |
| `cases\pcb\` 与 `artifacts\...\reader\` | `prototype-offline.html`、文章 HTML、PDF 三文件逐字节一致。 |
| 截图 `07`、`08`、`09`、`10`、`11`、`12`、`15`、`07b`、`scripted-run\00-measure-initial`、`06-mobile` | 个人 Read 真实查看；与独立复测和日志相互印证（详见视觉评审）。 |
| 独立复测 A（`indep_check.py`，离线 Chromium） | 结果见下文“独立实测结果”。 |
| 独立复测 B（`indep_check2.py`，离线 Chromium） | 结果见下文“独立实测结果”。 |

### 独立实测结果（Playwright，offline=True，个人运行的只读脚本）

| 测试路径 | 实测结果 |
|---|---|
| 离线加载与 WebGL | `html[data-board-ready=true]`；`pageerror=[]`；外部请求 `[]`。 |
| 初始状态 | 检修记录 KPI `03/01/01/01`；AN-0001 待分析、AN-0002 待复核、AN-0003 已关闭。 |
| **预置 AN-0002 批准** | 主管点击 AN-0002“复核” → 弹窗“主管复核” → 填意见提交：**弹窗关闭**；toast“复核通过，测量读数已同步（本地演示）”；AN-0002 行“已关闭”；KPI `03/01/00/02`；localStorage 中 AN-0002 `status:已关闭`、`history` 追加“复核关闭”；`24v` 测量值保持 `24.08`、`revision` 升为 2、`source:人工复核记录`。不再出现“关联测试点已更新，请退回并重新复测”。 |
| **学员-检修记录列表** | 初始状态仅 1 行（AN-0003 已关闭）；AN-0001（待分析）不出现；`newCaseBtn` 禁用；学员可点击已关闭 AN-0003 打开只读详情弹窗（含“已关闭”）。 |
| **学员-U3 检修页签** | 显示“该元件当前没有未关闭的检修标注。”；无“打开记录详情”入口；`detailCaseBtn` 禁用；徽标为“存在异常”，不显示“待分析”。 |
| **学员-C1 检修页签** | 同样显示无未关闭检修标注；不泄露 AN-0002 内容。 |
| **学员-直接调用 openCaseModal('AN-0001')** | 模态未打开（`modalBackdrop` 无 `open`），toast“培训学员仅可查看已关闭记录”。 |
| **学员-BOM** | 56 行均无“待分析/待复核”；U3、C1、R7 状态列均为“—”；56 个“标注”按钮全部 `disabled`。 |
| **学员-元件概览按钮** | R7/U3 `detailCaseBtn` 禁用。 |
| **AI 免责声明** | “本独立原型使用本地规则示例回答，只读，不修改检修数据。”——不再含“原项目通过文本生成插件”。 |
| **越界 3.60** | 空表单提交 → toast“请填写完整信息：原因分析”，弹窗保持打开；填 3.60 提交 → toast“复测值须在 3.14–3.47 V 范围内”，弹窗保持打开，AN-0001 仍“待分析”；输入框初值 `""`（无自动填充）。 |
| **3.31 提交** | 弹窗关闭；AN-0001 行“待复核”；localStorage `3v3.value=2.86`、`revision=1` 不变；AN-0001 `reading=3.31`、`status=待复核`、`measurementRevision=1`。 |
| **文章内嵌工作台** | 点击 CTA 后 iframe `data-board-ready=true`，TP3 详情含 2.86 V；8 张内嵌图 `complete && naturalWidth>0`；无错误、无外部请求。 |

## 二、自动化结果核对

- `pcb-browser-results.json` 26/26 PASS，覆盖项与本轮整改点一一对应；个人实测复核了其中关键的新增路径（AN-0002 批准、学员详情/弹窗/BOM/列表、中文越界提示、网络成员完整、本地保存文案、帮助无“恢复演示数据”）。
- `verification.json` 13 项、`reader.json` 4 视口 + PDF 3 页与日志/产物一致；构建日志已有字节数与 SHA-256，可追溯。
- 未发现 JSON 摘要有“名不副实”之处。

## 三、8 项业务交互逐项核对

| # | 交互项 | 结论 | 证据与说明 |
|---|---|---|---|
| 1 | PCB 项目加载 | 通过 | DATA：components 56、nets 14、measurements 3、cases 3、zones 5；DOM 56 行/15 网络选项/6 分区；`01` 首屏渲染完成。 |
| 2 | 电路板视图浏览 | 通过 | 真实 `WebGLRenderer` + `OrbitControls`，56 个 3D 元件、四层、丝印、走线、视角/旋转/图层/分层展开；`01`–`05`、`12`、`06-mobile` 可见真实变化，失败不伪装静态图。 |
| 3 | 元件定位 | 通过 | 搜索 TP3/U3、选择框、详情联动、射线拾取；`03`/`04`。 |
| 4 | 元件信息查看 | 通过 | 概览/网络/检修/问助手页签；TP3 与 U3 共用 `3v3` 2.86 V；`03`/`04`/`05`/`12` 与独立复测一致。 |
| 5 | 网络关系查看 | 通过 | 14 条网络、3D 高亮、U3 网络页签三芯片与**完整成员列表**（5V 14、3V3 21、GND 42，无省略）；`05` 放大与独立核对一致。 |
| 6 | 测量和检修交互 | 通过 | AN-0001 全流程：3.60 被中文提示拦截 → 3.31 待复核且公开读数仍 2.86 → 退回保留 3.31 历史 → 3.29 复核关闭并同步 3.29 → 刷新保留；**预置 AN-0002 待复核工单可由主管通过并关闭**（`15` 与独立复测）；`08`/`09`/`10`/`11`/`12`/`15`。 |
| 7 | 状态变化 | 通过 | AN-0001：待分析→待复核→待分析→待复核→已关闭，KPI `01/01/01`→`00/02/01`→`01/01/01`→`00/01/02`，测量 2.86→3.29（来源人工复核记录），历史逐条追加；AN-0002：待复核→已关闭，KPI 待复核 00/已关闭 02，24v 保持 24.08 且 revision+1；刷新后 localStorage 恢复。 |
| 8 | 离线运行验证 | 通过 | 无 CDN、无外部请求、无页面错误；独立离线 Playwright 复测通过；文章内嵌工作台离线可运行（iframes/board-ready/TP3 2.86）。 |

## 四、角色边界与数据一致性核对

### 角色边界（重点复验）

| 路径 | 学员（learner）实测 | 结论 |
|---|---|---|
| 检修记录列表 | 仅已关闭记录（初始 1 行 AN-0003；AN-0002 关闭后可见 2 行）；未关闭记录不可见 | 通过 |
| 元件详情徽标/列表状态 | `caseFor` 对 learner 返回 null；U3 不显示“待分析”；列表不显示状态文字 | 通过 |
| 详情“检修”页签 | “该元件当前没有未关闭的检修标注。”，无记录详情入口，登记按钮禁用 | 通过 |
| 只读弹窗入口 | 列表仅已关闭可开；直接调用 `openCaseModal('AN-0001')` 被拦截并提示“培训学员仅可查看已关闭记录” | 通过 |
| BOM 状态列与标注按钮 | 全部“—”，56 个“标注”按钮全部禁用 | 通过 |
| AI 问答 | 使用 `caseFor`（learner 为 null），不泄露未关闭记录 | 通过 |
| 新建标注 | `newCaseBtn` 禁用，`openCreateModal` 二次拦截 | 通过 |

结论：学员“只读已关闭记录”边界在列表、详情、页签、弹窗、BOM、新建入口、AI 路径一致成立。角色切换仍为页面内下拉、非真实身份鉴权；页脚、README 与文章结尾均已明示“岗位切换用于教学演练，不是真实身份鉴权”，表述合规。

### 数据集与事实边界

- 元件 56、网络 14、分区 5、测量 3、案例 3、120×80 mm、4 层；测量 `24v=24.08`（22.8–25.2）、`5v=5.02`（4.75–5.25）、`3v3=2.86`（3.14–3.47），均与 UI/截图/文章一致。
- AN-0001 `componentId:U3`、`measurementKey:3v3`；种子新增 `AN-0002.measurementRevision:1`（源码 `measurementRevision` 出现 3 次：种子、提交写入、批准校验）。
- 批准校验兼容缺省：`(c.measurementRevision??m.revision)!==m.revision`；版本不一致时仍提示“关联测试点已更新，请退回并重新复测”，练习场景语义保留。
- 存储：`localStorage` 键 `pcb-atlas-ctrl24-v2`，无 fetch/XHR、无生产数据库；业务联动“外部系统边界”卡文案与页脚已改为浏览器本地保存，源码检索“自身数据库”为 0。
- “使用帮助”页“岗位边界”已删除“恢复演示数据”表述（源码检索“恢复演示”为 0），不再承诺不存在的重置入口。
- 助手：`sendAi` 本地规则、只读、注明“教学模拟数据，不是仪器实测”；免责声明删除“原项目通过文本生成插件流式调用”内部实现信息。
- 表单：`<form id="modalForm" novalidate>`；必填缺失中文 toast；越界复测值中文 toast；弹窗保持打开，数据不落库。

## 五、问题清单（无阻断，仅非阻断建议）

| 编号 | 级别 | 位置 | 证据 | 建议 |
|---|---|---|---|---|
| B-09 | 低 | 学员在元件“检修”页签查看已关闭记录 | 学员对 R7（AN-0003 已关闭）的“检修”页签同样显示“该元件当前没有未关闭的检修标注。”，未在详情页复用已关闭记录 | 可选对已关闭记录显示只读摘要链接（仍只读）；当前列表可查看已关闭记录，边界成立，非阻断。 |
| B-10 | 低 | 越界提示为 toast 而非内联 | 3.60 提交后中文 toast 正确出现并拦截，但 2.5 秒后消失，输入框无内联文案 | 可选增加内联错误文本（与视觉 V-09 同项）。非阻断。 |
| B-11 | 低 | `verify_product.py` 覆盖范围 | 现有 13 项未包含预置 AN-0002 批准与学员 BOM/弹窗用例（26 项浏览器检查另行覆盖，本轮个人复测也已验证） | 可选将关键整改路径纳入 `verify_product.py` 防回归。非阻断。 |

## 六、上一轮问题整改复验

| 上一轮编号 | 问题摘要 | 当前核实依据（独立实测/源码/产物） | 结论 |
|---|---|---|---|
| B-01 | 预置 AN-0002 缺 `measurementRevision`，主管批准被误拦 | 种子 `AN-0002.measurementRevision:1`；批准逻辑 `(c.measurementRevision??m.revision)!==m.revision`；个人离线 Playwright 实测批准成功，弹窗关闭、AN-0002 已关闭、KPI 03/01/00/02、24v 保持 24.08 且 revision=2；截图 `15-an0002-approved.png`。 | **已修复** |
| B-02 | 学员可见未关闭 AN-0001/AN-0002（详情页签、只读弹窗、BOM） | `caseFor` 对 learner 返回 null；`openCaseModal` 学员保护；`renderDetail` 检修页签与 `renderBom` 走 `caseFor`；个人实测：列表仅已关闭、U3/C1 检修页签无未关闭记录、直接调用弹窗被拦截并中文提示、BOM 56 行无待分析/待复核且 56 个标注按钮禁用；截图 `07b-learner-boundary.png`。 | **已修复** |
| B-03 | 业务联动“自身数据库”文案失实 | 截图 `06`、`00-measure-initial`、`05-measure` 与文章内嵌图显示“当前教学原型仅在浏览器本地保存记录，未连接生产数据库。”；源码检索“自身数据库”为 0；`connections_copy_matches_local_storage_boundary` PASS。 | **已修复** |
| B-04 | 帮助称“恢复演示数据”但无入口 | 源码与 `prototype-offline.html` 检索“恢复演示”为 0；“岗位边界”改为“培训学员只读查看已关闭示例”；`help_removes_fake_reset_claim` PASS。 | **已修复** |
| B-05 | 越界 3.60 仅浏览器原生英文提示 | 表单 `novalidate` + 应用内中文校验；个人实测 toast“复测值须在 3.14–3.47 V 范围内”、弹窗保持打开、AN-0001 仍待分析；`08` 截图可见中文提示。 | **已修复** |
| B-06 | 网络成员仅前 10 个 + “…” | `renderDetail` 网络页签输出完整 `net.components`；`05` 放大确认 5V 14/3V3 21/GND 42 全量；`network_members_match_dataset` PASS。 | **已修复** |
| B-07 | 助手免责声明暴露“原项目文本生成插件” | 免责声明改为“本独立原型使用本地规则示例回答，只读，不修改检修数据。”；源码检索“文本生成插件”为 0；个人实测确认。 | **已修复** |
| B-08 | 构建日志 0 字节 | `build-offline.log`、`build-case.log` 均输出字节数与 SHA-256，且与实际产物重算一致。 | **已修复** |
| A-01（业务侧） | 文章嵌入图裁剪错误 | 文章 HTML/PDF 与 `cases\pcb\evidence` 已重新构建；哈希与日志一致；见文章评审。 | **已修复** |
| A-02（业务侧） | 第 02 节提前嵌入 3.29 V 最终图 | 第 02 节改用 `00-measure-initial.png`（2.86 V），`05-measure` 移至第 04 节；见文章评审。 | **已修复** |

## 七、总体结论

- 上一轮两处阻断（B-01 预置工单复核死路、B-02 学员越界可见）均已真实修复并经个人离线 Playwright 复测确认；B-03 至 B-08 等中低问题也全部落实。
- 核心教学闭环（定位 TP3 2.86 V → 3.60 中文拦截 → 3.31 待复核且公开读数不变 → 退回保留 3.31 → 3.29 复核关闭并同步 → 刷新持久化 → 离线运行）与预置工单 AN-0002 的关闭路径均可自然完成；角色边界与事实边界表述一致；产物、日志、哈希、截图互相印证。
- 剩余问题均为低优先级建议（详情页已关闭记录复用、内联错误文案、验证脚本覆盖扩展），不构成业务阻断。

结论: PASS
