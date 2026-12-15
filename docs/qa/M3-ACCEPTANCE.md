# M3 数字出版引擎｜独立验收记录

- 验收日期：2026-12-15
- 设计依据：`docs/product/FDE_CASE_FACTORY_PRD_V1.0.md` 第八章、第十七章 M3
- 验收结论：PASS
- PR：#19
- 合并 Commit：`142ae265ffd1306fe4ed29a83f48f7d294cac20f`

## 交付范围

| 能力 | 验收结果 |
|---|---|
| Markdown 单一正文源 | PASS：HTML 和 PDF 均从 article.md 解析生成 |
| Markdown 解析 | PASS：Markdown-it-py，原始 HTML 默认关闭 |
| HTML 模板 | PASS：Jinja2 独立模板 |
| 阅读样式 | PASS：单栏文档式、桌面与移动响应式布局 |
| 目录锚点 | PASS：标题自动生成稳定锚点 |
| 图片路径 | PASS：本地路径校验、复制资产、外部 HTTP(S) 保留 |
| 图片安全 | PASS：拒绝路径穿越、缺失文件和符号链接 |
| 图片放大 | PASS：浏览器图片预览对话框 |
| 外部链接 | PASS：新窗口与 noopener/noreferrer |
| PDF 出版 | PASS：Playwright Chromium 实际渲染 |
| PDF 分页 | PASS：独立 A4 print CSS、封面、页码、避免不合理拆分 |
| CLI | PASS：render html、render pdf |
| 安装包资源 | PASS：HTML / CSS、Editorial Plan、Skill Registry、JSON Schema 和项目内置 Skills 包含在 Python wheel 中，并提供安装包资源路径回退 |

## 自动化验证

| 验证项 | Ubuntu | Windows |
|---|---|---|
| Python 3.12 依赖安装 | PASS | PASS |
| Playwright Chromium 安装 | PASS | PASS |
| pytest | 51/51 PASS | 51/51 PASS |
| Ruff | PASS | PASS |
| HTML 生成与图片复制 | PASS | PASS |
| Chromium PDF 导出 | PASS | PASS |
| 路径穿越和缺失图片负向测试 | PASS | PASS |
| HTML 注入防护 | PASS | PASS |

CI：
- Python 矩阵：[49574587315](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49574587315)
- 资产审计与全量测试：[49574587364](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49574587364)
- 文档更新后资产审计复验：[49574774626](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49574774626)

## 交付路径

每个案例工作区生成：

- `publication/html/index.html`
- `publication/html/style.css`
- `publication/html/print.css`
- `publication/html/assets/`
- `publication/pdf/article.pdf`

## M3 安装包资源复验（PR #22）

- 复验日期：2026-12-15
- 复验提交：`2ba186742c2f9bf5001b66684bbd40af4e11c2ea`
- 复验结论：PASS

本次补充验证不是仅检查 wheel 文件清单，而是在临时目录安装构建产物，并断言导入的 `fdecase`、HTML 模板和默认 Skill Registry 均来自安装目标目录。随后实际创建工作区、生成 Editorial 任务包并渲染 HTML。

| 验证项 | Ubuntu | Windows |
|---|---|---|
| Wheel 构建 | PASS | PASS |
| 临时目标目录安装 | PASS | PASS |
| 安装路径隔离断言 | PASS | PASS |
| 工作区初始化与 Editorial Plan 读取 | PASS | PASS |
| 默认 Skill Registry 与 Skill 读取 | PASS | PASS |
| HTML 模板读取与实际渲染 | PASS | PASS |

CI：
- 双平台 Python / wheel 资源复验：[49582361682](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49582361682)
- 资产审计与全量测试：[49582361660](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49582361660)

## M3 边界

M3 只负责从 Markdown 生成 HTML 与 PDF。以下能力属于 M4，不在本阶段提前宣称完成：

- 完整 Chromium 浏览器视觉验收报告。
- 多视口移动端自动截图与溢出检查。
- PDF 逐页图像检查和页面异常报告。
- 链接、图片、SVG 和交付包完整性质量门禁。

## 结论

M3 已完成。相同的 article.md 可稳定生成 HTML 和 Chromium PDF，Windows 与 Ubuntu 集成测试全部通过。下一阶段进入 M4：质量引擎。
