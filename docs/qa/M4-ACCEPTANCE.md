# M4 出版质量引擎｜独立验收记录

- PR：[#21](https://github.com/yy3413230124-cell/fde-case-factory/pull/21)
- 验收基线：FDE Case Factory PRD V1.0 §14.3、§14.4、§17 M4
- 验收提交：`6b55d0244ccdcf527c1b2d35bfcc61b8b6deb611`
- 验收结论：**PASS**
- 验收范围：M4 自动化质量引擎；不包含 M5 历史案例回归。

## 1. 独立验收结论

对照 PRD 检查实现、测试和双平台 CI 日志后，M4 自动化质量引擎达到本阶段验收要求。质量门禁能够识别错误并使 CLI 返回非零退出码；通过时生成质量报告和浏览器 / PDF 视觉证据。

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
| CLI | `fdecase qa <workspace>`；写入 `qa-report.md)，存在 ERROR 时返回非零退出码 |

## 3. 专项回归测试

`tests/test_qa.py` 共 12 项，覆盖：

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

## 4. 双平台 CI 证据

验收提交 `6b55d02` 的两个工作流均完成，Windows 与 Ubuntu 所有 Job 均为 SUCCESS。

| 工作流 | Windows | Ubuntu | 结果 |
|---|---|---|---|
| [Python tests · Run #94](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49585769285) | 63/63 pytest；Wheel smoke；Ruff PASS | 63/63 pytest；Wheel smoke；Ruff PASS | PASS |
| [Validate assets and Python package · Run #121](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49585769211) | 资产记录核验；63/63 pytest；Ruff PASS | 资产记录核验；63/63 pytest；Ruff PASS | PASS |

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

- M4：**验收通过**。
- PR #21：待合并。
- M5：尚未启动；须在 PR #21 合并后进入历史案例回归验证。
