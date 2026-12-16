# 整改记录（PCB Atlas 三维检修图谱）

- 日期：2026-12-16
- 工作副本：`D:/fde-case-harness/cases/pcb`（原始 ZIP 未修改）
- 原始包 SHA-256：`8f82d4b1aede23d3bbc12ba56401da423204a2c09a427cae8d6f6b281fc4beaa`（与 M5 报告一致，ZIP CRC PASS）
- 环境补丁：`docs/qa/patches/PCB-M5-windows-utf8-fix.patch`（4,507 B，SHA-256 `0a53a0bc6d41d23878467f7def8516465041cb837b1ca257b5b38b653d3294b6`）

## 1. Windows UTF-8 文本 I/O（已整改）

- **发现**：`build_offline.py`、`build_case.py` 在 Windows 默认 GBK 下读取 UTF-8 源文件失败（`UnicodeDecodeError`），构建无法执行。
- **修改前证据**：`artifacts/m5/pcb/fixes/pcb-build-offline-before.log`、`pcb-build-case-before.log`。
- **修改**：为 `build_offline.py`、`build_case.py`、`verify_product.py`、`verify_article.py` 的文本读写显式设置 `encoding='utf-8'`；构建脚本输出产物大小/SHA-256（B-08）。补丁见上。
- **修改后证据**：`test-results/build-offline.log`（prototype-offline 1,101,134 B，SHA-256 记录）、`build-case.log`（article-html 1,797,612 B，SHA-256、7 sections、8 embedded-images）、`verify-product.log`（13 项 PASS）、`verify-article.log`（4 viewport 离线 PASS，PDF 3 页 chars 599/762/701 非空白）。

## 2. 独立评审阻断 B-01：预置 AN-0002 无法通过复核（已整改并复验）

- **发现**：种子数据 AN-0002 初始状态“待复核”但缺 `measurementRevision`，批准分支 `c.measurementRevision !== m.revision` 恒真，主管选择“通过复核”被错误拦截提示“关联测试点已更新，请退回并重新复测”，无法关闭。
- **修改**：`source-standalone.html` 中 AN-0002 增加 `"measurementRevision":1`，批准逻辑兼容缺失（`(c.measurementRevision ?? m.revision)`）；重新构建离线原型与文章。
- **复验证据**：`scripts/m5/pcb_browser_regression.py` 新增独立上下文用例；`pcb-browser-results.json` 26/26 PASS 含 `preseeded_pending_case_an0002_can_be_approved`；新截图 `browser-screenshots/15-an0002-approved.png`（AN-0002 已关闭，24v 保持 24.08 V）。

## 3. 独立评审阻断 B-02：学员角色越界可见未关闭记录（已整改并复验）

- **发现**：学员在检修记录表仅可见 AN-0003，但通过 U3 详情“检修”页签可读 AN-0001 并打开只读弹窗，BOM 仍显示 U3“待分析”/C1“待复核”。
- **修改**：`caseFor` 对 `state.role==='learner'` 返回 null；`openCaseModal` 对学员拦截非已关闭记录；详情页签/BOM/组件列表统一按过滤结果渲染，学员不再看到未关闭状态与详情。
- **复验证据**：`pcb-browser-results.json` 含 `learner_cannot_read_open_case_in_detail_tab`、`learner_bom_hides_open_case_status`；新截图 `07b-learner-boundary.png`；独立复验覆盖列表/详情/BOM/直接调用 openCaseModal 均成立。

## 4. 独立评审阻断 A-01 / A-02：文章嵌入图裁剪错误与叙事时序（已整改并复验）

- **修改**：
  - `build_case.py` 裁剪框修正：`02-pending`、`04-closed` 放宽到 y≤850，可完整显示 AN-0001 行；`03-returned` 改为 (420,150,1080,1010)，完整弹窗（660×860）。
  - `verify_product.py` 在初始 TP3 2.86 V 状态新增真实截图 `evidence/00-measure-initial.png`；`case-study.md` 第 02 节改用该初始图，第 04 节在“3.29 写回共享测量键”后放置 `05-measure.png`（3.29 V），消除 3.29→2.86 的时序冲突；补充需求调研过程句、明确 localStorage 与角色切换非真实鉴权（A-03/A-05），并修正 A-04 语句。
  - 重新运行 `build_case.py` 与 `verify_article.py`（4 viewport、PDF 3 页）。
- **复验证据**：`artifacts/m5/pcb/reader/PCB三维检修图谱-FDE图解实战.html` 与 `.pdf`；解码嵌入图确认 02-pending/04-closed 含 AN-0001 待复核/已关闭行，03-returned 弹窗完整；新截图 `13-offline-article-reader.png`、`14-offline-article-workbench.png`；独立评审复验 PASS。

## 5. 其他已整改项（来自独立评审）

- B-03 业务联动页“自身数据库”失实文案 → “当前教学原型仅在浏览器本地保存记录，未连接生产数据库。”
- B-04 帮助页“恢复演示数据”无入口承诺 → 改为“检修主管负责复核并关闭记录”。
- B-05 越界复测 3.60 仅原生英文校验 → `modalForm` 增加 `novalidate`，统一中文必填/范围提示（“复测值须在 3.14–3.47 V 范围内”）；回归断言验证。
- B-06 网络成员仅展示前 10 个 → 显示完整成员列表。
- B-07 AI 页免责声明暴露“原项目通过文本生成插件流式调用” → 删除内部实现句，保留本地规则只读说明。
- B-08 构建日志 0 字节 → 构建脚本输出产物路径/大小/SHA-256。
- 保留的非阻断建议：弹窗/历史字号偏小（V-04）、默认等轴测视角偏小（V-05）、`evidence-lanes.svg` 仍含条件标注的 3.29 V（A-08）、越界提示为 toast 而非内联（V-09）、`verify_product.py` 可进一步扩展覆盖（B-11）。独立评审均标记为非阻断。
