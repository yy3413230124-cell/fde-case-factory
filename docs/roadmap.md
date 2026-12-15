# 开发路线与验收门禁

## M0｜仓库、历史资产与 V1.0 设计基线

| 项目 | 状态 |
|---|---|
| 新建 Private 仓库 | PASS |
| README / AGENTS 跨 Agent 入口 | PASS |
| GitHub 历史仓库与分支审计 | PASS |
| Library 11 个历史 ZIP 内容审计 | PASS：11/11 SHA-256 与 CRC；613 个成员、0 危险路径；逐包检查案例、测试、视觉、Skills、许可与引用；裁决见 library-content-audit.md |
| 新旧规范冲突清单 | PASS（基于当前可见来源） |
| V1.0 设计基线来源全范围复核 | PASS：原始文件已由项目负责人于 2026-12-15 提供 |
| V1.0 产品需求与总体设计原件入库 | PASS：PR #4 已合并；正式文件见 docs/product/FDE_CASE_FACTORY_PRD_V1.0.md |
| 设计基线完整性复核 | PASS：20 章、六阶段、12 项 ADR、M0–M6 计划；SHA-256 见 PR #4 |
| 正式目录结构与核心 Schema | M1 实现项：严格按 V1.0 基线定义，不继承旧 Harness 合同 |
| Skills 活动注册表 | M2 实现项：以 V1.0 的 Skill 路由要求为依据；历史 Skills 仅作参考候选 |
| 历史参考资产完整性复验 | PASS：153/153 Git blob SHA、原始字节 SHA-256 与字节数一致；79 项错误 SHA-256 元数据已修正 |
| GitHub 历史参考资产物理迁移 | PASS：八批共 153 条记录、141 个唯一源文件版本；12 条为明确登记的分类镜像。Library ZIP 完成内容审计；不整包导入，3 个负面案例摘要与 7 个动效 Skill 候选索引已进入 references |
| 车辆审核版本化参考 | PASS：Batch 007 共 52 条记录；V5.1 R2 与 V5.2 候选分开归档，不继承签收状态 |
| 历史 Skills 能力审计 | PASS：21/21 原始 Skill 归档；新系统活动注册表待 M2 按基线实现 |
| 旧规范与运行手册归档 | PASS：7 项政策/标准/手册迁移为历史参考；旧状态和路径不作为新合同 |
| V5.2 负面案例索引 | PASS：Batch 008 六条同源镜像已登记，候选状态与负面案例索引分开 |
| 旧 Harness PRD / 总体架构归档 | PASS：5 项历史设计文件迁移为只读参考；未替代 Factory V1.0 基线 |
| Work 样板原始 provenance 清单 | PASS：34/34 历史 SHA-256 声明与当前文件匹配；153/153 迁移记录完整性复验通过 |

M0 的产品设计基线已经冻结。后续 Schema、CLI、目录与状态合同必须逐项从该基线落地；不得临时造合同，也不得把旧 Harness 的 12 阶段、旧 Schema 或旧 CLI 搬入新系统。

## M1｜Workspace 与 CLI

<badge>COMPLETE</badge>

**状态：PASS（2026-12-15）**

实现与验收依据：PR #6、#7、#8、#9；最终合并 Commit：`ccb84b997d79c3f2e18fb0dc53d4fd7e36c45ef4`。

已交付：
- `fdecase init`：创建案例工作区，初始化六个核心资产、run-state 和 source-index。
- `fdecase audit`：只读资料扫描、SHA-256、来源索引；检测扫描期间资料变化；拒绝包含工作区本身的上级目录。
- `fdecase status`：读取六阶段持久化状态。
- `fdecase resume`：跨进程读取检查点和下一步任务，不擅自推进阶段。
- 原子文件写入、单写者锁、异常退出后的陈旧锁恢复。
- Windows 进程状态使用原生 API 检查，避免 `os.kill(pid, 0)` 在 Windows 上的行为差异。
- Windows CLI 输出统一使用 UTF-8。
- run-state 的 schema_version、case_id、六阶段顺序、current_stage、next_action、blocked 和 checkpoint 结构校验。

自动化验收：
- Python 3.12 / Ubuntu：PASS。
- Python 3.12 / Windows：PASS。
- pytest：23/23 通过（两个平台）。
- Ruff：通过（两个平台）。
- 历史资产审计验证工作流：通过。
- 真实子进程强制终止后，下一进程成功回收陈旧锁并继续工作。
- 独立进程端到端执行 init → audit → status → resume，磁盘状态、checkpoint revision 和 source-index 均核对通过。

CI 证据：
- [Windows / Ubuntu Python CI](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49567321979)
- [资产审计与全量测试 CI](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49567321959)

M1 的范围仅为 Workspace 与四个核心 CLI 命令；Skills Registry、Context Packer、Agent Task Packet 属于 M2，不提前混入本阶段。

## M2｜策划和视觉任务管理

<badge>COMPLETE</badge>

**状态：PASS（2026-12-15）**

实现与验收依据：PR #11、#12、#13、#14；最终合并 Commit：`2f0186b1ac8b560dd328b40d067204db1c724e52`。

已交付：
- Pydantic v2 契约：case、evidence、visual-plan、run-state、Skill Registry。
- JSON Schema：case、evidence、visual-plan、run-state；Draft 2020-12 实例校验。
- 跨文件校验：case_id、evidence source IDs、source-index 路径与 SHA-256、visual claim IDs、Skill IDs。
- Editorial Plan 模板，并由 `fdecase init` 初始化到每个新工作区。
- Skill Registry：内置 FDE Skills、Figma / Canva 专业能力，区分项目内置与外部 Skill。
- 宿主状态：当前 ChatGPT 中已确认安装且工具已连接的 Figma / Canva 能力标记为 installed/connected；Codex、Claude Code 未核验状态保持 unknown。
- Skill Router：按任务类型、宿主安装/连接状态和前置 Skill 依赖进行路由；未知能力不标为 ready。
- Context Packer：六阶段上下文裁剪；外部源文件必须先审计、显式选择并复核 SHA-256；单源 32 KiB、总包 512 KiB 限制。
- Manual Agent Adapter：生成持久化任务包，嵌入项目内置编辑/视觉 Skill 和对应执行边界。
- CLI：`fdecase validate`、`fdecase context`、`fdecase task`。

自动化验收：
- Python 3.12 / Ubuntu：PASS。
- Python 3.12 / Windows：PASS。
- pytest：45/45 通过（两个平台）。
- Ruff：通过（两个平台）。
- JSON Schema Draft 2020-12：四份 Schema 自身与工作区 YAML 样本校验通过。
- 外部 Skill 未安装、未连接、前置 Skill 不可用等情况均不会被标记为 ready。
- 上下文源文件被修改后，Context Packer 会拒绝使用旧哈希继续打包。
- 六种 case type、六阶段 Context Packer 和六阶段 Agent Task Packet 矩阵均通过。
- 畸形 YAML / source-index 被 fail-closed 拒绝；无效工作区无法生成 Task Packet。

CI 证据：
- [Windows / Ubuntu Python CI](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49571854817)
- [资产审计与全量测试 CI](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49571854823)

M2 只完成策划、视觉规划、Skill 路由和 Agent 文件接口；没有建设自主 Agent 调度平台，也没有提前进入 HTML/PDF 出版实现。

## M3｜出版引擎

<badge>COMPLETE</badge>

**状态：PASS（2026-12-15）**

实现与验收依据：PR #19；合并 Commit：`142ae265ffd1306fe4ed29a83f48f7d294cac20f`。

已交付：
- Markdown-it-py 解析唯一正文源 `article.md`，默认禁用原始 HTML。
- Jinja2 独立 HTML 出版模板与桌面/移动阅读 CSS。
- 独立 print CSS：A4、封面、分页和页码。
- 标题锚点、表格、代码块、图片放大、外部链接安全属性。
- 本地图片路径校验；拒绝路径穿越、缺失文件和符号链接；复制图片到出版目录。
- 外部 HTTP(S) 图片引用保留。
- Playwright Chromium 实际渲染 HTML 并导出 PDF。
- PDF 采用临时文件生成后替换正式产物，避免失败时留下半成品。
- 出版模板随 Python wheel 打包，避免只在源码仓库可用。
- CLI：`fdecase render html`、`fdecase render pdf`。

自动化验收：
- Windows / Ubuntu Python 3.12：PASS。
- pytest：51/51 通过（两个平台）。
- Ruff：通过（两个平台）。
- Chromium HTML / PDF 集成测试：通过。
- 图片复制、路径穿越、缺失图片、HTML 注入防护：通过。
- 资产审计与全量测试工作流：通过。

CI 证据：
- [Windows / Ubuntu Python CI](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49574587315)
- [资产审计与全量测试 CI](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49574587364)
- [文档更新后的资产审计复验](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49574774626)

M3 完成同一 Markdown 正文生成独立 HTML 与 PDF。浏览器视觉回归、移动端截图验收、PDF 逐页质量报告和交付包完整性门禁留在 M4。

## M4｜质量引擎

**状态：IN PROGRESS**

当前实现：
- Markdown 内容检查：正文非空、唯一 H1、标题层级。
- 图片与本地链接检查：缺失文件、路径穿越和符号链接。
- SVG XML 可解析性检查。
- Chromium 桌面端（1440px）与移动端（390px）实际渲染、截图、横向溢出和浏览器错误检查。
- PDF 使用 PyMuPDF 逐页渲染为 PNG，检查页数、空白页和可提取文本。
- 生成 qa-report.md，并保存浏览器截图和 PDF 页面证据。
- CLI：fdecase qa。

待完成：
- 对照真实复杂案例验证误报/漏报。
- 增加交付文件完整性与 manifest 校验。
- 独立复核 PDF 页码、图注/表格分页和字体嵌入边界。
- Windows / Ubuntu CI 验收。

## M5｜历史案例回归验证

**状态：PLANNED**

使用三维 CAD 标准件库、QUOTELAB、城市规划选址和 PCB Atlas 验证不同文章与视觉类型，不要求重新制作全部历史案例。

## M6｜V1.0 完整生产验证

**状态：PLANNED**

选择新的代表性项目，完整走完六阶段；验证闭环、Skill 路由、内容质量、视觉质量、HTML/PDF、资源投入和中断恢复。全部最终验收条件满足并人工签收后发布 V1.0。

## 验收门禁

1. 每个代码能力必须有可运行测试，不接受只写设计文档。
2. 每个状态必须能追溯到文件、Commit、运行或人工签收证据。
3. 恢复测试必须覆盖进程中断、重复执行、输入变化和并发写入边界。
4. 所有历史资产迁移必须经过 SHA-256 对照。
5. 候选案例不得标成正式成功案例；未签收版本不得发布。
6. 所有架构变更必须记录 ADR，不能通过追加零散规则绕过原设计。
7. 固定六阶段主流程；项目差异通过配置、文章类型和专业 Skills 扩展。
