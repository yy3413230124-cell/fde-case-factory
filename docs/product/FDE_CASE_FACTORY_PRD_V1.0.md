# FDE Case Factory 产品需求与系统总体设计 V1.0

> 项目定位：专业技术内容策划、视觉生产与数字出版系统  
> 文档类型：PRD + 系统总体设计 + 开发实施规范  
> 产品版本：V1.0  
> 设计状态：V1.0 开发基线  
> 主要语言：中文  
> 核心用户：FDE 案例制作人员、内容编辑、视觉设计人员  
> 主要执行环境：Windows / WSL / Linux 本地工作区  
> AI 执行方式：外部 Agent + 专业 Skills + 工具  
> 核心交付：Markdown、HTML、PDF、视觉资产及可编辑源文件

---

## 第一章｜产品定义

### 1.1 产品背景

FDE 教学案例制作已经积累了大量项目、规范、文章、视觉参考和工程实践经验。

但过去的制作方式存在明显问题：

1. 文章质量不稳定，不同项目的叙事风格差异较大。
2. 视觉生产缺少统一的专业策划，容易出现随意选图、简单示意图和视觉质量不足。
3. 专业 Skills 没有形成统一的选择和调用机制。
4. 产品原型、文章、视觉资产和出版物之间缺少统一组织。
5. Markdown、HTML、PDF 容易各自独立修改，造成内容和版本不一致。
6. AI 容易反复读取大量资料，重复规划和返工，消耗大量算力。
7. 历史经验分散在不同文档和对话中，容易形成重复规则和相互冲突的规范。
8. 没有明确的扩展机制，新增需求容易演变成不断打补丁。

因此，需要建设一套统一的生产系统。

### 1.2 产品定位

FDE Case Factory 是一套面向 FDE 教学案例的专业内容生产工作台。

它不是简单的文章生成器，也不是软件项目自动开发平台。

它负责将项目资料转化为完整的数字出版作品。

核心工作：

- 理解项目。
- 提炼文章主题和核心卖点。
- 规划项目故事和技术内容。
- 规划视觉资产。
- 匹配专业 Skills。
- 协同生产文章和视觉。
- 制作 HTML 和 PDF。
- 执行质量验收。
- 沉淀可复用的生产资产。

### 1.3 最终产品目标

每个案例至少形成以下核心交付：

1. 一篇具有吸引力、技术深度和教学价值的 Markdown 文章。
2. 一套专业产品视觉和技术图示。
3. 一个独立设计的 HTML 阅读版本。
4. 一份独立排版的 PDF 出版版本。
5. 完整的可编辑视觉资产和必要的项目源文件。
6. 一份质量验收记录。

产品原型和完整软件工程属于按项目需求选择的交付内容，不是每篇文章的强制要求。

### 1.4 产品设计原则

**原则 A：作品质量优先**

所有生产决策最终服务于文章吸引力、技术深度、视觉表现和出版质量。

**原则 B：专业能力优先**

重要视觉任务使用专业 Skills 和对应工具，不依靠裸提示词临时发挥。

**原则 C：固定内核，灵活扩展**

生产流程固定，项目差异通过配置、内容类型和专业能力扩展。

**原则 D：内容与视觉协同**

不能先写完文章再随意补图，也不能先制作一批图片再寻找插入位置。

**原则 E：减少无效工程投入**

不为了展示而默认开发完整软件，不要求所有项目达到生产级。

**原则 F：成果和状态持久化**

所有生产状态、计划和成果必须写入本地工作区，不依赖聊天记忆维持项目进度。

**原则 G：事实核验与编辑表达分离**

内部维护事实依据，文章采用自然、直接、有吸引力的表达，不在开篇堆砌资料来源说明和防御性免责声明。

---

## 第二章｜产品范围与非目标

### 2.1 V1.0 必须实现的能力

| 模块 | 必须实现 |
|---|---|
| 项目资料管理 | 文件清单、来源索引、哈希和资料定位 |
| 项目理解 | 项目类型、核心价值、关键事实 |
| 内容策划 | 受众、卖点、文章主线、章节规划 |
| 编辑生产 | 结构化技术文章、标题和段落组织 |
| 视觉规划 | 图示分类、内容来源、视觉任务管理 |
| Skills 路由 | 专业任务与 Skills 的匹配 |
| 资产管理 | 源文件、导出文件、图片引用 |
| 出版 | Markdown、HTML、PDF |
| 质量控制 | 内容、视觉、浏览器、PDF 和交付检查 |
| 任务恢复 | 阶段状态、检查点、下一步任务 |
| 经验沉淀 | 优秀案例、负面案例、可复用资产 |

### 2.2 V1.0 不建设的能力

以下内容明确不属于首期范围：

- 不建设大型 SaaS 平台。
- 不建设独立的多租户数据库。
- 不建设复杂的多 Agent 自主调度系统。
- 不建设自己的图像生成模型。
- 不重复开发已有 Figma 能力。
- 不开发完整的软件产品自动生成器。
- 不强制所有案例开发真实后端。
- 不自动向外部平台发布文章。
- 不建设复杂的在线团队审批系统。
- 不建立独立的图片管理数据库。

这些能力只有在后续出现明确、重复的实际需求时才考虑。

---

## 第三章｜历史经验与规则统一

### 3.1 历史资产处理

历史资料不直接全部并入新系统。

采用三种处理方式：

| 类型 | 处理 |
|---|---|
| 通用且经过验证的规则 | 纳入正式规范 |
| 只适用于某类项目的方法 | 纳入项目配置或专业 Skill |
| 已被后续实践修正的旧规则 | 归档，不再执行 |

历史资产的具体审计清单和来源记录见本项目的审计记录。

### 3.2 写作规范统一

正式采用：

**项目驱动 + 技术密集 + 模块化表达 + 扫读友好。**

宏观层面采用项目叙事：

项目成果 → 业务问题 → 产品设计 → 技术方案 → 关键难题 → 最终成果。

微观层面采用结构化技术表达：

核心问题 → 技术方案 → 实现机制 → 关键决策 → 项目价值。

不再采用纯开发日记式写作。

不刻意增加大量“我开始思考”“我决定尝试”“经过不断尝试”等过程性句子。

**标题规则**

- H1：明确项目和核心价值。
- H2：表达章节主题和关键问题。
- H3：表达具体技术对象、机制或结论。
- H4：只用于必要的细节拆分。

标题单独提取后，应能够让读者理解文章的主要逻辑和技术重点。

**信息组织规则**

根据内容选择：

- 简短段落。
- 技术列表。
- 编号步骤。
- 对比表格。
- 重点结论。
- 架构图。
- 流程图。
- 原理图。
- 数据图表。

不强制每个章节采用相同模板。

**事实表达规则**

内部建立事实证据记录。

正文不出现无意义的开篇资料说明、创作过程说明或防御性免责声明。

必要的业务边界放在对应功能、实现或验证内容中自然表达。

不编造不存在的客户访谈、真实运行、技术实现和业务指标。

---

## 第四章｜核心生产流程

整个系统固定为六个阶段。

不允许因为某个项目特殊，就随意增加新的主阶段。

### 阶段 01：项目资料审计与内容理解

**目标：** 理解项目，提炼有价值的内容。

**输入：**

- 项目源代码。
- README。
- PRD。
- 业务资料。
- 原型。
- 测试记录。
- 图片和历史成果。

**工作：**

1. 建立资料清单。
2. 识别项目类型。
3. 提取业务场景。
4. 提取技术栈和核心机制。
5. 提取关键成果。
6. 建立重要事实的证据索引。
7. 识别资料之间的冲突。
8. 评估项目适合的文章方向。

**输出：**

- `case.yaml`
- `evidence.yaml`
- 自动生成的 `source-index.json`

**完成条件：**

- 项目核心价值明确。
- 关键事实有来源。
- 主要技术内容已识别。
- 重要冲突已处理或记录。
- 不需要对所有源码进行无差别深度审计。

### 阶段 02：文章策划与内容架构

**目标：** 先设计好文章，再进行正文生产。

**工作：**

1. 确定目标读者。
2. 确定文章核心主题。
3. 提炼三个左右的核心看点。
4. 明确文章的教学价值。
5. 确定项目主线。
6. 设计文章章节。
7. 规划 H1、H2、H3。
8. 规划各章节的信息密度。
9. 标记重要技术名词。
10. 映射 FDE 能力和项目成果。

**输出：** `editorial-plan.md`

**完成条件：**

- 标题具有吸引力。
- 文章主线明确。
- 章节之间逻辑连贯。
- 小标题具有信息量。
- 能通过目录理解文章主要内容。
- 技术重点没有被冗长叙事掩盖。

### 阶段 03：视觉策划与艺术指导

**目标：** 确定文章需要什么图、为什么画、如何画。

**工作：**

1. 读取文章结构。
2. 提取需要视觉解释的内容。
3. 识别视觉资产类型。
4. 确定每张图的表达目的。
5. 确定图示内容来源。
6. 确定布局和信息结构。
7. 匹配专业 Skill。
8. 选择设计工具。
9. 选择视觉参考案例。
10. 确定输出格式和验收标准。

**输出：** `visual-plan.yaml`

**完成条件：**

每张重要图片都明确：

- 放在哪一章。
- 让读者理解什么。
- 内容从哪里来。
- 采用什么图示类型。
- 使用哪个 Skill。
- 使用什么工具。
- 采用什么视觉风格。
- 最终需要什么源文件和导出文件。

视觉规划未通过，不进入高成本视觉生产。

### 阶段 04：内容与视觉并行生产

**目标：** 形成完整文章和视觉资产。

两个主要工作流并行：

**内容生产**

- 正文撰写。
- 技术内容拆解。
- 标题和段落编辑。
- 图文位置调整。
- 文章结构检查。

**视觉生产**

- 产品界面设计。
- 产品交互原型。
- 业务流程图。
- 系统架构图。
- 技术原理图。
- 数据可视化。
- 章节视觉和封面。

产品工程按实际需求选择实现深度。

**输出：**

- `article.md`
- `assets/`
- `prototype/`（按需）

**完成条件：**

- 正文内容完整。
- 核心视觉资产完成。
- 图示与文章内容一致。
- 图片在实际阅读尺寸下清晰。
- 核心视觉通过独立检查。

### 阶段 05：数字出版

**目标：** 将内容制作成正式出版物。

**Markdown**

作为唯一的文章内容源。

**HTML**

采用独立的网页出版模板。

**PDF**

采用独立的分页和印刷排版样式。

**输出：**

- `publication/html/index.html`
- `publication/pdf/article.pdf`

**完成条件：** HTML 和 PDF 均经过实际渲染检查。

### 阶段 06：独立验收与正式交付

**目标：** 确认所有交付物达到质量标准。

**检查：**

- 内容质量。
- 技术深度。
- FDE 能力体现。
- 视觉质量。
- HTML 阅读体验。
- PDF 出版质量。
- 文件完整性。
- 资产可编辑性。

**输出：**

- `qa-report.md`
- `manifest.json`
- 完整交付 ZIP。

最终发布需要通过人工签收。

---

## 第五章｜文章编辑系统

### 5.1 文章类型

支持以下主要类型：

| 类型 | 核心重点 |
|---|---|
| 产品构建型 | 产品成果、业务闭环、产品设计 |
| 技术攻坚型 | 技术难题、算法、架构、实现机制 |
| 业务改造型 | 业务流程、需求抽象、产品转化 |
| 系统设计型 | 系统结构、技术选型、数据流 |
| AI Agent 型 | Agent、Skills、工具、Harness、评测 |
| 综合型 | 多种类型组合 |

每篇文章只需要指定一个主方向和若干辅助方向。

不建立多套互相独立的文章生产流程。

### 5.2 开篇设计

默认采用：

1. 有吸引力的标题。
2. 简短副标题。
3. 产品或核心成果主视觉。
4. 一段简洁的内容介绍。
5. 文章最值得关注的技术看点。

开篇不放冗长项目资料说明。

### 5.3 章节类型

编辑器支持以下章节表达类型：

| 类型 | 表达方式 |
|---|---|
| 项目背景 | 场景、问题、目标 |
| 业务分析 | 角色、任务、业务规则 |
| 产品设计 | 功能组织、交互、设计决策 |
| 技术架构 | 技术栈、模块、数据流 |
| 核心原理 | 机制、步骤、公式、示例 |
| 工程实现 | 技术方案、接口、代码 |
| 难题优化 | 问题、原因、修复 |
| 实验结果 | 指标、对比、分析 |
| 经验总结 | 方法、判断、可迁移能力 |

每个章节可以独立选择表达方式。

### 5.4 扫读机制

文章必须支持三种阅读方式：

- 快速浏览：标题、图片、重点句。
- 重点阅读：章节首段、列表、表格、技术图。
- 深度阅读：算法、代码、实现细节和技术分析。

**验收：**

- 只读标题可以理解文章主线。
- 快速浏览可以获得主要技术信息。
- 深度阅读有足够的专业内容。

### 5.5 FDE 能力映射

内部建立能力与证据映射：

| FDE 能力 | 项目证据 |
|---|---|
| 业务理解 | 场景、角色、任务、约束 |
| 产品设计 | 产品方案、交互、原型 |
| 技术架构 | 模块、接口、数据模型 |
| 工程实现 | 算法、前后端、集成 |
| AI 应用 | 模型、Skills、工具链 |
| 评测优化 | 测试、指标、迭代 |
| 交付能力 | 运行、复现、文档、资产 |

只展示有实际项目内容支撑的能力，不强行填满所有维度。

---

## 第六章｜视觉生产系统

这是 FDE Case Factory 的重点模块。

### 6.1 视觉资产分类

系统支持六类视觉资产。

| 类型 | 主要内容 |
|---|---|
| 产品视觉 | 工作台、功能页面、产品交互 |
| 业务视觉 | 业务流程、泳道图、角色关系 |
| 架构视觉 | 功能架构、技术架构、数据流 |
| 技术视觉 | 算法原理、状态机、空间关系 |
| 数据视觉 | 指标、实验结果、性能对比 |
| 编辑视觉 | 封面、章节视觉、传播素材 |

不要求每篇文章必须包含六种类型。

根据文章内容决定实际需要。

### 6.2 视觉策划规则

任何重要视觉任务都必须先回答：

1. 这张图要解决读者的什么问题？
2. 为什么需要这张图？
3. 图中的内容来自哪里？
4. 应该采用哪种图示类型？
5. 图中有哪些核心对象？
6. 对象之间是什么关系？
7. 哪些信息需要突出？
8. 需要什么视觉参考？
9. 使用哪个专业 Skill？
10. 最终需要什么格式？

不能先随便生成一张图，再寻找理由将它放入文章。

### 6.3 图示类型路由

| 需要表达的内容 | 图示类型 |
|---|---|
| 业务先后步骤 | 流程图 |
| 多岗位协作 | 泳道图 |
| 服务和数据库连接 | 技术架构图 |
| 模块功能组成 | 功能架构图 |
| API 调用时序 | 时序图 |
| 对象状态变化 | 状态机 |
| 数据表和关系 | ERD |
| 算法计算过程 | 技术原理图 |
| 三维空间关系 | 三维场景图 |
| 统计数据 | 数据图表 |
| 产品功能效果 | 产品界面 |

注意：图示类型必须根据表达目标选择。算法原理图不能简单退化成几个方框和箭头。

### 6.4 Skill First 规则

重要视觉资产禁止仅使用裸 Prompt 直接生成。

执行顺序：

**专业 Skill → 内容 Brief → 视觉参考 → 工具执行要求 → 生成 → 独立验收。**

Prompt 是执行要求，不是专业设计方法的替代品。

不同任务的 Prompt 形式不同：

- Figma 产品设计：设计 Brief + 设计系统 + 页面结构。
- Figma 图示：内容模型 + Mermaid 或结构化图示要求。
- 数据图表：数据源 + 指标口径 + 图表编码要求。
- 产品截图：运行环境 + 操作步骤 + 截图规格。
- 三维图：模型结构 + 视角 + 场景参数。

不要求每张图都编写冗长的自然语言 Prompt。

### 6.5 已有专业 Skills 路由

以下是当前已检索到的专业能力。

| Skill | 用途 |
|---|---|
| figma-generate-design | 产品页面和复杂 UI 设计 |
| figma-use | Figma 文件操作 |
| figma-generate-diagram | 流程图、架构图、时序图等 |
| figma-use-figjam | FigJam 图示编辑 |
| figma-generate-library | 设计系统和组件库 |
| figma-3d-transforms | 等距、透视、平面元素三维变换 |
| figma-add-prototyping | 原型交互 |
| figma-design-to-code | Figma 设计转代码 |
| figma-create-new-file | 新建 Figma 文件 |

Canva 相关 Skills 作为可选传播设计能力：

- canva-apply-brand
- canva-instagram-post
- canva-social-media-campaign
- canva-thumbnail-maker

不把 Canva 当作复杂技术架构图的默认工具。

**Skill 使用约束**

1. Figma 写操作前必须加载 figma-use。
2. 复杂产品 UI 设计使用 figma-generate-design。
3. 图示生成前加载 figma-generate-diagram。
4. FigJam 写操作加载 figma-use-figjam。
5. 设计系统建设才使用 figma-generate-library。
6. 3D 透视效果使用 figma-3d-transforms，但它不等于真实三维建模。
7. 设计转代码必须加载 figma-design-to-code。

figma-generate-diagram 的生成能力支持：

- Flowchart
- Sequence Diagram
- State Diagram
- Gantt
- ER Diagram

不支持的图表类型不得强行套用该工具，应使用 Figma 手工编辑或其他适合的工具。

架构图、泳道图和复杂算法图应根据实际结构选择生成或手工设计方式。

**工具可用性**

Skill 安装不等于工具已经连接。

Skill 注册表必须记录：

- 运行宿主。
- Skill 是否安装。
- MCP 工具是否连接。
- 前置条件。
- 支持的输出类型。
- 不可用时的替代方法。

ChatGPT 中的 Skills 不自动代表 Codex 或 Claude Code 已经拥有相同能力。

各宿主需要独立配置适配。

### 6.6 图片生成限制

沿用项目已有明确偏好：

默认不使用 AI 生图模型制作产品界面、产品截图和教学插图。

优先采用：

- Figma 可编辑设计。
- Figma/FigJam 专业图示。
- SVG。
- HTML/CSS。
- Python 数据绘图。
- Three.js 或其他真实三维渲染。
- 真实浏览器产品截图。
- 已有授权素材。

如果未来要改变该限制，必须由项目负责人明确授权。

### 6.7 视觉艺术指导

每篇文章建立一份轻量 Visual Direction。

包括：

- 整体视觉主题。
- 主色和辅助色。
- 字体层级。
- 图示颜色。
- 产品界面风格。
- 图片比例。
- 图表视觉风格。
- 参考作品。

采用：

**系列统一规范 + 项目独立艺术指导。**

不要求所有案例使用完全相同的科技蓝模板。

### 6.8 视觉交付格式

| 类型 | 源文件 | 展示文件 |
|---|---|---|
| 架构图 | Figma / SVG | SVG / PNG |
| 流程图 | FigJam / SVG | SVG / PNG |
| 产品 UI | Figma | PNG / WebP |
| 真实产品截图 | 浏览器截图及操作记录 | PNG / WebP |
| 数据图 | 数据文件和绘图脚本 | SVG / PNG |
| 三维视觉 | 场景源码 | PNG / WebP |

核心视觉保留可编辑源文件。

普通辅助视觉不必每张都单独建立复杂设计项目。

---

## 第七章｜产品实现深度控制

### 7.1 A-E 实现等级

保留原有定义：

| 等级 | 定义 |
|---|---|
| A | 高保真视觉原型 |
| B | 可交互原型 |
| C | 可运行 MVP |
| D | 完整实战项目 |
| E | 接近企业生产级 |

### 7.2 新的使用原则

A-E 不再作为整个项目的统一等级。

必须按子系统和功能分别选择。

例如：

```yaml
implementation_scope:
  product_ui: A
  business_interaction: B
  core_algorithm: C
  database: none
  enterprise_auth: none
  deployment: none
```

### 7.3 实现深度决策

| 项目核心目标 | 推荐实现深度 |
|---|---|
| 展示产品设计 | A |
| 展示业务操作 | B |
| 展示核心算法 | 算法部分 C |
| 展示真实数据处理 | 相关模块 C |
| 展示完整系统交付 | D |
| 展示生产运维体系 | 按需 E |

默认不建设与文章核心价值无关的后台、权限、监控和运维模块。

---

## 第八章｜数字出版系统

### 8.1 Markdown

Markdown 是唯一的文章内容源。

负责：

- 文章文字。
- 标题结构。
- 列表。
- 表格。
- 代码。
- 图片引用。
- 章节组织。

不允许 HTML 和 PDF 分别维护两份独立正文。

### 8.2 HTML 出版

采用独立的专业技术文章模板。

设计要求：

- 单栏文档式阅读。
- 不设置固定左侧文章侧边栏。
- 文章标题和封面设计。
- 合理的正文宽度。
- 清晰的 H1-H4。
- 图片和图表自适应。
- 图片支持放大查看。
- 代码高亮。
- 表格横向滚动。
- 章节锚点。
- 移动端适配。
- 无横向溢出。
- 无图片 404。

建议基线：

- 正文宽度约 760–860px。
- 宽幅图示允许扩展到更大展示区域。
- 正文字号 16–18px。
- 正文行高约 1.65–1.8。
- 标题、重点句、表格和图片形成合理视觉节奏。

不强制所有段落使用卡片，也不滥用加粗。

### 8.3 PDF 出版

PDF 必须独立设计。

主要内容：

- 封面。
- 目录（根据篇幅决定）。
- 章节分页。
- 正文排版。
- 图片和图注。
- 表格。
- 代码块。
- 页眉页脚。
- 页码。

分页规则：

1. 章节标题不能孤立在页尾。
2. 图片和图注尽量保持在同一页面。
3. 表格不能出现不合理截断。
4. 代码块按逻辑分割。
5. 宽幅架构图允许使用独立横向页面或跨页方案。
6. 避免孤行、寡行和异常空白页。
7. 检查字体嵌入和中文显示。

### 8.4 出版技术方案

V1.0 采用：

- Markdown-it-py：Markdown 解析。
- Jinja2：HTML 模板。
- HTML/CSS：网页和印刷样式。
- Playwright Chromium：浏览器渲染、截图、PDF 导出。
- PyMuPDF：PDF 页面信息、页面渲染和检查。
- Pillow：图片尺寸与基础资产检查。

默认通过 Chromium 和专门的 print CSS 生成 PDF。

当分页设计无法满足要求时，才增加 Paged.js 等专业分页工具，不提前引入不必要的依赖。

---

## 第九章｜系统总体架构

### 9.1 架构原则

采用：

**本地优先 + 文件驱动 + CLI 工作流 + 外部 Agent 执行 + 专业工具扩展。**

不直接把大模型 API、Figma、Canva、出版工具和业务数据全部耦合到一个程序中。

### 9.2 系统组成

```mermaid
flowchart TB
    U["用户 / 内容编辑"]
    W["本地案例工作区"]
    C["FDE Case CLI"]
    A["外部 Agent 宿主"]
    S1["fde-case-editor"]
    S2["fde-visual-director"]
    S3["fde-publication"]
    F["Figma / FigJam Skills"]
    P["Playwright / Python / HTML CSS"]
    Q["质量检查与交付"]
    U --> W
    W <--> C
    C --> A
    A --> S1
    A --> S2
    A --> S3
    S2 --> F
    S2 --> P
    S3 --> P
    P --> W
    W --> Q
    Q --> C
    C --> U
```

### 9.3 模块职责

**A. Workspace Manager**

负责：

- 创建案例目录。
- 管理文件。
- 保存阶段状态。
- 保存资料索引。
- 记录资产路径。
- 支持中断恢复。

**B. Intake & Evidence**

负责：

- 资料清单。
- 文件哈希。
- 文件类型识别。
- 资料定位。
- 事实记录。
- 证据来源。

不负责自动判断所有业务事实是否正确。

**C. Editorial Engine**

负责：

- 项目类型。
- 受众。
- 文章定位。
- 标题。
- 内容结构。
- 叙事和技术表达。
- FDE 能力映射。

由专业 Skill 和外部 Agent 完成内容判断。

**D. Visual Director**

负责：

- 视觉分类。
- 视觉策划。
- 内容来源。
- Skill 路由。
- 工具路由。
- 设计参考。
- 视觉验收。

**E. Production Manager**

负责：

- 生产任务。
- 任务输入。
- 任务输出。
- 阶段状态。
- 检查点。
- 任务恢复。

**F. Publication Engine**

负责：

- Markdown 解析。
- HTML 渲染。
- CSS 模板。
- PDF 导出。
- 图片引用。
- 文件完整性。

**G. Quality Engine**

负责：

- 结构检查。
- 内容基础检查。
- 图片检查。
- HTML 浏览器检查。
- PDF 页面检查。
- 打包检查。

### 9.4 AI 执行机制

V1.0 不开发独立的大模型 API 调度平台。

采用 Agent Adapter：

- Manual Agent Adapter：生成可直接交给 ChatGPT、Codex 或 Claude Code 的任务包。
- Codex Adapter：在确认本地 CLI 可用后接入。
- Claude Code Adapter：在确认本地 CLI 可用后接入。
- 其他 Agent：通过统一任务文件接口扩展。

首期优先完成 Manual Adapter。

不能假设不同宿主拥有相同 Skills、MCP 工具和账号权限。

---

## 第十章｜数据结构与文件契约

这是系统稳定性的核心。

各模块不能只依靠对话上下文交换信息。

必须通过统一文件结构和数据契约协作。

### 10.1 核心文件

每个案例保留六个核心资产：

| 文件 | 作用 |
|---|---|
| case.yaml | 项目配置 |
| evidence.yaml | 事实和证据 |
| editorial-plan.md | 文章策划 |
| visual-plan.yaml | 视觉规划 |
| article.md | 文章正文 |
| qa-report.md | 验收结果 |

另外：

- run-state.yaml：系统自动维护的阶段状态。
- source-index.json：自动生成的资料索引。
- manifest.json：自动生成的交付清单。

不要求用户手动维护大量重复文档。

### 10.2 case.yaml 示例

```yaml
schema_version: 1
case:
  id: smart-logistics-loading
  title: 智能装载规划系统
  type: technical
  language: zh-CN
  primary_angle: product-and-technology
  audience:
    - FDE学习者
    - AI工程师
    - 产品技术人员
  reader_promise: >
    了解如何将物流装载业务转化为产品和计算问题。
  key_points:
    - 三维装载工作台
    - 空间约束建模
    - 装载规划算法
  learning_outcomes:
    - 业务抽象
    - 产品设计
    - 算法实现
writing:
  profile: project-driven-structured-technical
  technical_density: high
  scan_friendly: true
visual:
  art_direction: industrial-technical
  image_generation: disabled
implementation:
  scopes:
    - name: product-ui
      level: A
    - name: core-algorithm
      level: C
    - name: enterprise-deployment
      level: none
publishing:
  markdown: required
  html: required
  pdf: required
  social_assets: optional
```

### 10.3 evidence.yaml 示例

```yaml
schema_version: 1
sources:
  - id: SRC-001
    path: source/README.md
    type: project-document
    hash: generated-sha256
  - id: SRC-002
    path: source/algorithm.py
    type: source-code
    hash: generated-sha256
claims:
  - id: CLM-001
    statement: 系统使用 Python 实现核心算法
    sources:
      - SRC-002
    status: verified
  - id: CLM-002
    statement: 系统已经支持企业生产部署
    sources: []
    status: unverified
```

事实状态：

- verified
- partially_verified
- inferred
- unverified
- contradicted

重要技术结论和数据指标必须能够追溯来源。

不要求给每一句普通描述都建立一条记录。

### 10.4 editorial-plan.md 结构

必须包括：

1. 文章定位。
2. 目标读者。
3. 核心卖点。
4. 阅读价值。
5. 标题方案。
6. 文章主线。
7. 完整章节结构。
8. 每章内容目的。
9. 技术重点。
10. 视觉关联。
11. FDE 能力映射。

每章至少明确：

- 读者要理解什么。
- 主要信息是什么。
- 采用什么表达方式。
- 需要哪些视觉资产。

### 10.5 visual-plan.yaml 示例

```yaml
schema_version: 1
visuals:
  - id: V01
    name: 产品主视觉
    section: product-intro
    type: product-ui
    purpose: 展示三维装载工作台
    source_claims:
      - CLM-001
    skill_route:
      - figma-generate-design
      - figma-use
    tool: figma
    outputs:
      - assets/product/V01_source
      - assets/product/V01.png
    acceptance:
      - 信息层级清楚
      - 视觉精致
      - 核心区域突出
      - 可编辑
  - id: V02
    name: 系统架构图
    section: architecture
    type: architecture
    purpose: 展示系统模块和数据流
    source_claims:
      - CLM-001
    skill_route:
      - figma-generate-diagram
      - figma-use
      - figma-use-figjam
    tool: figjam
    outputs:
      - assets/diagrams/V02_source
      - assets/diagrams/V02.svg
      - assets/diagrams/V02.png
    acceptance:
      - 模块准确
      - 关系完整
      - 无虚构连接
      - 实际尺寸可读
```

### 10.6 run-state.yaml

系统自动维护：

```yaml
schema_version: 1
case_id: smart-logistics-loading
current_stage: visual_planning
stages:
  intake: passed
  editorial: passed
  visual_planning: in_progress
  production: not_started
  publishing: not_started
  quality: not_started
last_checkpoint:
  artifact: editorial-plan.md
  revision: 1
next_action:
  - 完成视觉规划
  - 等待规划审核
blocked: false
```

系统中断后，可以直接从本地状态恢复。

聊天记忆不是状态源。

---

## 第十一章｜目录结构

建议使用以下仓库结构：

```text
fde-case-factory/
├── README.md
├── pyproject.toml
├── CHANGELOG.md
├── docs/
│   ├── PRODUCT_DESIGN.md
│   ├── ARCHITECTURE.md
│   └── DEVELOPER_GUIDE.md
├── configs/
│   ├── workflow.yaml
│   ├── skill-registry.yaml
│   ├── visual-types.yaml
│   └── quality-gates.yaml
├── schemas/
│   ├── case.schema.json
│   ├── evidence.schema.json
│   ├── visual-plan.schema.json
│   └── run-state.schema.json
├── skills/
│   ├── fde-case-editor/
│   │   └── SKILL.md
│   ├── fde-visual-director/
│   │   └── SKILL.md
│   └── fde-publication/
│       └── SKILL.md
├── templates/
│   ├── case/
│   ├── article/
│   ├── html/
│   └── pdf/
├── reference-library/
│   ├── writing/
│   ├── visual/
│   │   ├── product-ui/
│   │   ├── architecture/
│   │   ├── workflow/
│   │   ├── technical/
│   │   └── publication/
│   ├── positive-cases/
│   ├── negative-cases/
│   └── manifest.yaml
├── src/
│   └── fdecase/
│       ├── cli.py
│       ├── models.py
│       ├── workspace.py
│       ├── intake.py
│       ├── evidence.py
│       ├── task_packets.py
│       ├── skill_router.py
│       ├── validators/
│       ├── publishing/
│       ├── browser_qa/
│       └── packaging/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│       ├── product-case/
│       ├── technical-case/
│       └── business-case/
└── workspaces/
    └── example-case/
        ├── case.yaml
        ├── evidence.yaml
        ├── editorial-plan.md
        ├── visual-plan.yaml
        ├── article.md
        ├── run-state.yaml
        ├── source-index.json
        ├── assets/
        │   ├── cover/
        │   ├── product/
        │   ├── diagrams/
        │   ├── charts/
        │   └── illustrations/
        ├── prototype/
        ├── publication/
        │   ├── html/
        │   └── pdf/
        ├── qa/
        │   └── qa-report.md
        └── manifest.json
```

prototype/ 为可选目录。

原始工程不应被复制、修改或覆盖，除非项目任务明确要求。

大体积原始资料优先保留在原项目位置，通过索引和哈希引用。

---

## 第十二章｜CLI 命令设计

V1.0 采用 Python CLI。

### 12.1 核心命令

| 命令 | 功能 |
|---|---|
| fdecase init | 创建案例工作区 |
| fdecase audit | 资料清单与哈希审计 |
| fdecase status | 查看当前生产状态 |
| fdecase context | 生成指定阶段的精简上下文包 |
| fdecase task | 生成 Agent 执行任务包 |
| fdecase validate | 校验配置和阶段产物 |
| fdecase resume | 恢复中断任务 |
| fdecase render html | 生成 HTML |
| fdecase render pdf | 生成 PDF |
| fdecase qa | 执行质量检查 |
| fdecase package | 生成最终交付包 |

### 12.2 使用示例

创建案例：

```bash
fdecase init smart-logistics-loading --type technical
```

审计资料：

```bash
fdecase audit ./workspaces/smart-logistics-loading
```

查看进度：

```bash
fdecase status ./workspaces/smart-logistics-loading
```

生成策划任务：

```bash
fdecase task ./workspaces/smart-logistics-loading editorial
```

生成视觉任务：

```bash
fdecase task ./workspaces/smart-logistics-loading visual
```

验证规划：

```bash
fdecase validate ./workspaces/smart-logistics-loading
```

生成出版物：

```bash
fdecase render html ./workspaces/smart-logistics-loading
fdecase render pdf ./workspaces/smart-logistics-loading
```

执行验收：

```bash
fdecase qa ./workspaces/smart-logistics-loading --all
```

打包：

```bash
fdecase package ./workspaces/smart-logistics-loading
```

### 12.3 Context Packer

这是一个重要功能。

不同阶段只向 Agent 提供相关资料：

- 写作任务：文章策划、证据和相关项目资料。
- 视觉任务：视觉规划、对应证据、参考资产。
- 出版任务：Markdown、图片清单和出版模板。
- 验收任务：最终交付物和验收标准。

不允许每次任务都重新读取全部历史文件。

---

## 第十三章｜技术实现方案

### 13.1 技术栈

| 层 | 技术 |
|---|---|
| 主语言 | Python 3.12+ |
| CLI | Typer |
| 数据校验 | Pydantic v2 |
| 配置 | YAML |
| 模板 | Jinja2 |
| Markdown | markdown-it-py |
| HTML/CSS | 原生 HTML/CSS |
| 浏览器测试 | Playwright |
| PDF 检查 | PyMuPDF |
| 图片检查 | Pillow |
| 单元测试 | pytest |
| 代码质量 | Ruff |
| 版本管理 | Git |

### 13.2 存储设计

V1.0 不使用数据库。

采用：

- 本地文件系统。
- YAML/JSON 配置。
- Markdown 内容。
- Git 版本记录。
- 文件哈希。

原因：

1. 当前主要生产对象是文件。
2. 数据关系简单。
3. 本地工作区更容易恢复。
4. 多 Agent 可以共享相同文件。
5. 不需要增加数据库部署和维护成本。

### 13.3 状态管理

每个阶段结束后：

1. 写入产物。
2. 更新状态。
3. 更新文件清单。
4. 保存检查点。
5. 可选执行 Git commit。

即使模型额度耗尽或对话中断，也可以通过 fdecase resume 恢复。

### 13.4 安全与数据管理

- 原始工程默认只读。
- 不将完整工程自动上传到外部服务。
- 不在配置文件中保存 API 密钥。
- 只向 Agent 提供当前任务必要资料。
- 外部工具调用前检查可用权限。
- 所有重要产物保留本地版本。

---

## 第十四章｜质量验收系统

质量验收采用：

**硬门禁 + 独立专业评审。**

不允许单纯依靠一个总分宣布通过。

### 14.1 内容硬门禁

- 文章主线明确。
- 标题信息量足够。
- 技术内容完整。
- 没有明显的长篇堆叠。
- 核心结论有事实依据。
- FDE 能力通过项目内容体现。

### 14.2 视觉硬门禁

- 重要视觉资产有对应规划。
- 内容来源明确。
- 图示类型正确。
- 使用适合的专业 Skill。
- 没有简单占位图充数。
- 没有明显布局、错字和信息错误。
- 实际阅读尺寸清晰。
- 重要视觉有可编辑源文件。

### 14.3 HTML 硬门禁

- 正文正常显示。
- 图片无 404。
- 桌面端布局通过。
- 移动端布局通过。
- 无横向溢出。
- 无严重 Console 错误。
- 目录锚点可用。
- 图片放大正常。

### 14.4 PDF 硬门禁

- 所有页面正常渲染。
- 无空白异常页。
- 无文字溢出。
- 无图注分离。
- 无表格严重错位。
- 字体正常。
- 页码正确。
- 图片清晰。

### 14.5 独立评审

评审角色：

| 角色 | 检查重点 |
|---|---|
| 编辑 | 吸引力、叙事、技术表达 |
| 技术评审 | 专业性、实现机制、技术深度 |
| FDE 评审 | 能力体现和项目完整性 |
| 艺术指导 | 视觉质量和风格统一 |
| 出版评审 | HTML/PDF 实际效果 |

评审应在独立上下文中执行，不能简单复用作者的自我判断。

### 14.6 阅读体验测试

测试 A：30 秒快速浏览。

测试 B：3 分钟重点阅读。

测试 C：选择技术章节进行深度阅读。

三个测试均应达到预期阅读效果。

---

## 第十五章｜成本和复杂度控制

这是系统的核心治理能力。

### 15.1 控制生产文档数量

固定六个核心文件：

- case.yaml
- evidence.yaml
- editorial-plan.md
- visual-plan.yaml
- article.md
- qa-report.md

其他文件由系统自动生成或按需保存。

不允许每次新增一种需求，就创建一份独立规范文档。

### 15.2 视觉迭代控制

重要视觉资产：

- 第一版确定设计方向。
- 第二版修复主要问题。
- 如果仍然不合格，优先更换方法、Skill 或工具。

不要在错误方向上无限优化。

### 15.3 工程投入控制

- 不默认开发完整软件。
- 不默认开发数据库。
- 不默认实现企业权限。
- 不默认实现生产部署。
- 不做与文章核心价值无关的功能。

### 15.4 任务中断恢复

每个阶段都需要持久化：

- 当前状态。
- 已完成产物。
- 未完成任务。
- 下一步动作。
- 相关文件路径。
- 文件版本。

不依赖长对话维持进度。

### 15.5 资源投入记录

在验收记录中保留：

- 主要任务轮次。
- 视觉返工次数。
- 出版返工次数。
- 人工修正次数。
- 主要时间投入。
- 可获得的模型用量数据。

不虚构无法获取的 Token 消耗。

---

## 第十六章｜版本治理与防补丁机制

这是系统长期稳定的必要设计。

### 16.1 问题分类

发现问题后，必须先归类：

| 问题 | 处理位置 |
|---|---|
| 通用流程错误 | 核心生产内核 |
| 项目差异 | case.yaml |
| 内容表达问题 | 编辑 Skill |
| 视觉方法问题 | 视觉 Skill |
| 专业工具问题 | 工具适配器 |
| HTML/PDF 问题 | 出版模板 |
| 偶发特殊情况 | 单次任务配置 |

### 16.2 新规则进入核心系统的条件

满足以下任意条件：

1. 出现严重的通用质量缺陷。
2. 在至少两个不同项目中重复出现同一问题。
3. 证明现有模块无法通过配置解决。
4. 经过验证，确实能够提高多个案例的质量或效率。

单个案例的特殊需求不得直接升级为全局规则。

### 16.3 不允许随意增加生产阶段

新增主阶段必须同时满足：

- 有独立输入。
- 有独立输出。
- 有不可替代的处理职责。
- 有独立质量门禁。
- 不能合理合并到现有阶段。
- 已经通过多个案例验证。

否则使用配置或扩展能力解决。

### 16.4 版本规则

采用语义化版本：

- Major：核心数据契约或流程不兼容变更。
- Minor：新增通用能力。
- Patch：缺陷修复和不影响契约的优化。

每次升级记录：

- 修改了什么。
- 为什么修改。
- 哪些案例证明修改有效。
- 删除了什么旧规则。
- 是否引入兼容性问题。

不允许只增加规则而不清理旧规则。

---

## 第十七章｜V1.0 开发计划

开发必须按照以下顺序执行。

### M0：设计基线与项目初始化

任务：

1. 建立仓库。
2. 建立本设计文档。
3. 建立配置目录。
4. 建立文件契约。
5. 建立版本管理。
6. 整理历史参考资产。

**验收：** 目录、配置和数据契约明确。

### M1：Workspace 与 CLI

任务：

1. fdecase init
2. fdecase audit
3. fdecase status
4. fdecase resume
5. 文件索引和哈希。
6. 阶段状态管理。

**验收：** 创建案例后，能够保存和恢复生产状态。

### M2：策划和视觉任务管理

任务：

1. case.yaml 校验。
2. evidence.yaml 校验。
3. editorial-plan.md 模板。
4. visual-plan.yaml 校验。
5. Skill Registry。
6. Context Packer。
7. Agent Task Packet。

**验收：** 可以根据不同阶段生成明确、可执行的 Agent 任务包。

### M3：出版引擎

任务：

1. Markdown 解析。
2. HTML 模板。
3. CSS 阅读设计。
4. 图片路径处理。
5. 响应式布局。
6. Chromium PDF 导出。
7. PDF 分页样式。

**验收：** 能够从同一 Markdown 生成独立 HTML 和 PDF。

### M4：质量引擎

任务：

1. 内容结构检查。
2. 图片和链接检查。
3. SVG 文件检查。
4. HTML 浏览器测试。
5. 移动端测试。
6. PDF 页面渲染。
7. 交付文件完整性检查。

**验收：** 能够自动发现常见出版问题，并生成质量报告。

使用与依赖：

- QA 运行环境：`python -m pip install -e ".[qa]"`。
- 开发 / CI 环境：`python -m pip install -e ".[dev,qa]"`。
- Chromium：Windows 执行 `python -m playwright install chromium`；Linux 执行 `python -m playwright install --with-deps chromium`。
- 执行：`fdecase qa ./workspaces/<case-id>`。
- `qa` extra 提供 PyMuPDF 和 Pillow；Playwright 随基础依赖安装，Chromium 浏览器需单独安装。

### M5：案例回归验证

使用历史案例：

| 测试案例 | 主要验证 |
|---|---|
| 三维 CAD 标准件库 | 产品展示和交互原型 |
| QUOTELAB | 技术密度和技术图示 |
| 城市规划选址 | 业务分析、结构化表达及旧版负面经验 |
| PCB Atlas | 图文协同和出版交付 |

这些案例主要用于回归验证，不要求重新制作全部历史项目。

### M6：V1.0 完整生产验证

选择一个新的代表性项目，完整走完六阶段。

验证：

- 生产流程能否闭环。
- 不同内容类型是否能适配。
- Skills 是否能够正确路由。
- 文章质量是否稳定。
- 视觉质量是否达标。
- HTML/PDF 是否合格。
- 资源投入是否可控。
- 中断后能否恢复。

通过后发布 V1.0。

---

## 第十八章｜V1.0 最终验收标准

以下条件全部满足，才可以宣布 V1.0 完成。

**产品能力**

- [ ] 可以创建案例工作区。
- [ ] 可以审计项目资料。
- [ ] 可以维护事实证据。
- [ ] 可以规划文章。
- [ ] 可以规划视觉资产。
- [ ] 可以匹配专业 Skills。
- [ ] 可以生成 Agent 任务包。
- [ ] 可以恢复中断任务。
- [ ] 可以生成 HTML。
- [ ] 可以生成 PDF。
- [ ] 可以执行质量检查。
- [ ] 可以生成完整交付包。

**内容质量**

- [ ] 支持项目叙事与技术报告式表达融合。
- [ ] 支持多种文章类型。
- [ ] 支持标题信息化。
- [ ] 支持模块化表达。
- [ ] 支持扫读和深度阅读。

**视觉质量**

- [ ] 有视觉任务分类。
- [ ] 有 Skill 路由。
- [ ] 有视觉规划数据结构。
- [ ] 有优秀和负面参考库。
- [ ] 有图片源文件管理。
- [ ] 有独立视觉验收。

**出版质量**

- [ ] Markdown 内容源正常。
- [ ] HTML 桌面端正常。
- [ ] HTML 移动端正常。
- [ ] PDF 分页正常。
- [ ] PDF 页面逐页检查通过。
- [ ] 所有图片引用有效。

**系统质量**

- [ ] 无需依赖聊天记忆恢复项目。
- [ ] 无需数据库即可运行 V1.0。
- [ ] 原始资料不会被覆盖。
- [ ] 所有核心配置有 Schema。
- [ ] 主要模块有自动化测试。
- [ ] 历史测试案例通过。
- [ ] 无未解决的 P0 缺陷。

---

## 第十九章｜最终架构决策记录

| 决策编号 | 最终决策 |
|---|---|
| ADR-001 | 使用本地优先的文件驱动架构 |
| ADR-002 | V1.0 不建设大型自主 Agent 调度平台 |
| ADR-003 | Markdown 为唯一正文源 |
| ADR-004 | HTML 和 PDF 独立出版 |
| ADR-005 | 重要视觉任务 Skill First |
| ADR-006 | 默认不使用 AI 生图模型 |
| ADR-007 | A-E 按子系统配置 |
| ADR-008 | 六阶段生产流程固定 |
| ADR-009 | 不使用数据库管理案例状态 |
| ADR-010 | 使用外部 Agent 和专业工具执行创作 |
| ADR-011 | 通过证据索引管理重要事实 |
| ADR-012 | 通过版本治理防止规则堆积 |

---

## 第二十章｜交给开发人员的执行要求

当前设计基线已经确定。

开发人员不得自行扩大产品范围，不得把本系统改造成通用 Agent 平台，也不得在开发过程中不断增加生产阶段。

执行要求：

1. 先按本设计建立仓库和基础架构。
2. 严格执行统一数据契约。
3. 先实现本地文件工作流和 CLI。
4. 再实现 Skills 路由、任务包和出版引擎。
5. 最后完成质量门禁和案例回归。
6. 所有模块必须有明确输入、输出和验收条件。
7. 所有新增能力必须经过变更治理。
8. 不能用文档声明代替实际测试。
9. 不能用模拟的工具调用冒充真实工具连接。
10. 不能在未验证情况下宣布 V1.0 完成。

开发期间，优先保证完整生产闭环，而不是追求自动化功能数量。

### 最终产品定义

FDE Case Factory 不是一个不断增加功能的 AI 工具集合。

它是一套稳定的内容生产内核：

- 用项目研究找到值得讲的内容。
- 用编辑策划建立清晰的信息结构。
- 用专业 Skills 完成视觉设计。
- 用内容与视觉协同生产形成文章。
- 用出版引擎完成 HTML 和 PDF。
- 用独立验收保证作品质量。
- 用历史资产和版本治理持续提升生产能力。

最终目标：让不同类型的 FDE 项目，都能够通过同一套专业生产体系，稳定产出高质量、具有吸引力、技术深度和优秀出版体验的教学案例。
