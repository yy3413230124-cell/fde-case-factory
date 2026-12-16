# M4 出版质量引擎｜独立验收记录

- PR：[#21](https://github.com/yy3413230124-cell/fde-case-factory/pull/21)
- 验收基线：FDE Case Factory PRD V1.0 §14.3、§14.4、§17 M4
- 最新代码提交：`a96e15903e59c5bf0c49fd20d95f86ac03a28e02`
- 本轮双平台复验 PR HEAD：`6b099d3413da3df7a5f7b104e37b16083e148444`
- 当前验收结论：**PASS — 最新代码已通过 Windows / Ubuntu 双平台全量 CI，独立验收完成**
- 验收范围：M4 自动化质量引擎；不包含 M5 历史案例回归。

## 1. 独立验收结论

已独立对照 PRD V1.0 §17 M4 的七类任务检查实现、CLI、回归测试和双平台执行证据。复核覆盖内容结构、Markdown 本地资源与锚点、SVG / 栅格图片、桌面及移动 Chromium、图片预览交互、PDF 逐页检查、交付文件完整性与失败退出码。对最新实现和 15 项 QA 专项测试完成代码级复核，未发现阻断验收的问题。最新代码提交 `a96e159` 所在 PR HEAD `6b099d3` 已在 Windows / Ubuntu 的两组工作流中实际执行并通过；M4 独立验收结论为 PASS。

## 2. 自动化质量门禁

| 检查范围 | 验收行为 |
|---|---|
| 内容结构 | 正文存在性、唯一 H1、标题层级及占位文本检查 |
| Markdown 资源 | 本地链接、图片、路径越界和内部锚点检查；缺失锚点为 ERROR |
| Markdown 语法边界 | 忽略 fenced code 中的示例链接和图片 |
| 标题锚点 | 重复标题按 Renderer 的 `-2`、`-3` 规则生成锚点 |
| 图片 URL | 拒绝 Renderer 不支持的 `data:` 图片地址 |
| SVG | 根元素必须为 `svg`；拒绝 script、foreignObject 和事件处理属性 |
| Raster 图片 | 使用 Pillow 验证图片文件完整性 |
| HTML 浏览器 | Chromium 桌面 1440px、移动 390px；检测页面异常、`console.error`、真实图片加载失败和横向溢出 |
| 图片预览 | 实际点击图片，验证预览打开、图片源匹配及关闭行为 |
| PDF | PyMuPDF 检查页面尺寸、逐页渲染 PNG；正文空白页为 ERROR，单独的页码页脚不视为正文 |
| 交付完整性 | 检查核心合同、正文、HTML、PDF 等交付文件 |
| CLI | `fdecase qa <workspace>`；写入 `qa-report.md`，存在 ERROR 时返回非零退出码 |

## 3. 专项回归测试

`tests/test_qa.py` 当前共 15 项，覆盖：

1. 正常工作区通过并生成视觉证据。
2. 缺失本地资源失败。
3. 不安全 SVG 内容失败。
4. 标题层级与缺失锚点失败。
5. CLI 成功 / 失败退出码。
6. fenced code 示例不触发资源误报。
7. 重复标题锚点与 Renderer 一致。
8. 不支持的 data URL 图片失败。
9. 注入 `console.error` 后失败。
10. 只有页码页脚的异常空白 PDF 页仍失败。
11. 非 SVG 根元素失败。
12. 图片预览交互损坏时失败。
13. 标点连续组合标题的锚点与 Renderer 归一化规则一致。
14. 引用式 Markdown 链接和图片能够检查到缺失资源。
15. Setext 标题能够参与 H1 / 标题层级与锚点检查。

## 4. 双平台 CI 证据

本轮在仓库公开后，重新执行此前因 Runner 未分配而失败的 Run #106 / #133。重跑后四个 Job 均实际分配 Hosted Runner，执行步骤完整结束，结论全部 SUCCESS。

| 工作流 | Run | Windows | Ubuntu | 结果 |
|---|---|---|---|---|
| Python tests | [#106](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49608242086) | 66/66 pytest；Wheel smoke；Ruff PASS | 66/66 pytest；Wheel smoke；Ruff PASS | PASS |
| Validate assets and Python package | [#133](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49608242050) | 资产记录核验；66/66 pytest；Ruff PASS | 资产记录核验；66/66 pytest；Ruff PASS | PASS |

本轮证据细节：

- Python 版本：3.12.16。
- `tests/test_qa.py`：15/15 通过；包含在全量 66 项测试中。
- Wheel：两平台均构建成功，并在隔离目标目录完成安装资源验证；确认包代码、HTML 模板、Skill Registry、Editorial Plan / Task Packet 和 HTML 渲染均从安装目录正常工作。
- 浏览器：Chromium 在 Windows / Ubuntu 分别安装并运行；桌面、移动端、图片预览及 PDF 页面 QA 测试通过。
- Ruff：两平台均通过。
- 迁移资产记录：153 条记录一致；34/34 条嵌入来源声明匹配。该项仍是已提交审计记录的一致性验证，不等同于重新下载全部历史源文件并重新计算原始哈希。

此前 Runner 启动前失败的运行不作为测试失败，也不作为通过证据。本轮成功结果以 Run #106 和 #133 的实际 Job、步骤与日志为准。

## 5. 人工验收边界


M4 负责自动发现常见出版问题并生成证据，不替代最终人工内容与视觉签收。实际案例的文字溢出、图注关系、复杂表格排版、字体观感、视觉表达和教学叙事仍需人工评审。

## 6. 阶段状态

- M4：**独立验收 PASS**；Windows / Ubuntu 两组工作流、四个 Job 全部 SUCCESS。
- PR #21：验收门禁满足，等待合并。
- M5：尚未启动；PR #21 合并后按 PRD V1.0 §17 进入历史案例回归验证。
