# M4 出版质量引擎｜独立验收记录

- PR：[#21](https://github.com/yy3413230124-cell/fde-case-factory/pull/21)
- 验收基线：FDE Case Factory PRD V1.0 §14.3、§14.4、§17 M4
- 最新代码提交：`a96e15903e59c5bf0c49fd20d95f86ac03a28e02`
- 最近一次完整双平台 CI 通过提交：`9df6f7ab6341b37579878664cd932a60d3832a72`
- 当前验收结论：**PENDING — 最新提交尚未取得可执行的双平台 CI 证据**
- 验收范围：M4 自动化质量引擎；不包含 M5 历史案例回归。

## 1. 独立验收结论

已独立对照 PRD 检查实现与测试。提交 `9df6f7a` 的完整双平台 CI 通过；之后的独立复核又发现并修复了标题 slug 归一化差异，并将 Markdown 检查统一改为与 Renderer 一致的解析器，补充引用式链接 / 图片、Setext 标题及行内代码测试。最新代码提交 `a96e159` 尚未取得可执行的双平台 CI 结果，因此本记录暂不签发最终 PASS。质量门禁的实现范围与行为已完成静态复核。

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

提交 `9df6f7a` 的两个工作流均完成，Windows 与 Ubuntu 所有 Job 均为 SUCCESS：

| 工作流 | Windows | Ubuntu | 结果 |
|---|---|---|---|
| [Python tests · Run #97](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49586729087) | pytest；Wheel smoke；Ruff PASS | pytest；Wheel smoke；Ruff PASS | PASS |
| [Validate assets and Python package · Run #124](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49586729036) | 资产记录核验；pytest；Ruff PASS | 资产记录核验；pytest；Ruff PASS | PASS |

最新代码提交为 `a96e159`（仅模块级空行格式修复）；当前 PR 分支 HEAD 为 `9f4c991`，该提交仅更新本验收记录。对当前 HEAD 触发的复验仍未启动 Runner：

| 工作流 | Run | Windows / Ubuntu | 观察结果 |
|---|---:|---|---|
| Python tests | [#101](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49588212520)、[#102](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49588874738)、[#103](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49588909582)、[#104](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49589091334) | 两个平台 Job 均未启动步骤 | `runner_id=0`、steps 为空、无 job logs |
| Validate assets and Python package | [#128](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49588212522)、[#129](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49588874725)、[#130](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49588909600)、[#131](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49589091183) | 两个平台 Job 均未启动步骤 | `runner_id=0`、steps 为空、无 job logs |

上述最新失败发生在 Runner 分配 / Job 启动阶段，pytest、Ruff、wheel smoke 和资产审计均未执行。因此不能将其解释为代码测试失败，也不能将其记作 CI 通过；必须在最新提交上重新获得 Windows / Ubuntu 的实际执行结果。

当前 PR HEAD `9f4c991` 的 Python tests [Run #105](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49589400352) 与 Validate assets [Run #132](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49589400290) 仍出现相同的启动前失败：两个工作流的 Windows / Ubuntu Job 均为 `runner_id=0`、`runner_name` 为空、`steps=[]`，且 job logs 返回 BlobNotFound。该 HEAD 仅比最新代码提交 `a96e159` 多一笔验收文档更新，代码本身没有变化。 检查时 [GitHub Status](https://www.githubstatus.com/) 显示 All Systems Operational；目前无法从可用的 Actions 结果区分仓库 / 账户 runner 配额、策略或短暂调度问题，不将其臆断为全站故障。

Wheel smoke 在两个平台均确认：

- Wheel 构建成功。
- 临时目标目录安装成功。
- 导入的 `fdecase`、HTML 模板和默认 Skill Registry 均来自安装目录。
- 实际完成工作区初始化、Editorial Plan / Task Packet 读取和 HTML 渲染。

资产审计在两个平台均报告：153 条迁移记录的唯一 ID、目标路径、源 / 目标 SHA-256、Git blob SHA 和文件大小记录一致；34/34 条内嵌来源声明匹配。

**审计边界：** 该脚本验证仓库中已提交的迁移审计记录，不会重新下载历史源文件或重新计算原始文件哈希；因此本结论是记录一致性验证，不等同于重新执行全部历史源文件取证。

## 5. 人工验收边界

M4 负责自动发现常见出版问题并生成证据，不替代最终人工内容与视觉签收。实际案例的文字溢出、图注关系、复杂表格排版、字体观感、视觉表达和教学叙事仍需人工评审。

## 6. 阶段状态

- M4：实现与静态复核完成；最新代码提交的双平台 CI **待重新执行**，最终 PASS 暂不签发。
- PR #21：保持 OPEN，尚未批准 / 合并。
- M5：尚未启动；必须在最新提交双平台 CI 通过、独立验收签收且 PR #21 合并后再启动。
