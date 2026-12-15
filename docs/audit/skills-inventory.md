# 历史 Skills 能力审计

- 审计来源：`fde-case-harness main@107f47ece694fbdfbf925c4898046b2bbb89bd43`
- 本地 Skills：21 个（旧注册表 19 个 P0、2 个 P1）
- 外部 Skill 来源：15 个（来源已登记，不等于已安装）
- 迁移位置：`references/legacy-skills/`
- 当前结论：**21/21 原始 Skill 已迁移为只读参考；0 个自动激活为 Factory V1.0 活动 Skill。**

## 一、能力清单

| Skill | 能力定位 | 审计结论 | 新系统处理要求 |
|---|---|---|---|
| topic-intake | 将主题、材料、约束整理为 Project Brief | 可复用 | 输入/输出路径和 Brief Schema 需映射新 Workspace |
| research | 业务、领域和技术研究；来源与冲突管理 | 可复用 | 保留来源时效、证据定位和假设边界 |
| evidence-management | Claim→Evidence、证据分类、版本和哈希 | 高价值横切能力 | 新 Evidence 模型需定义；不能只凭文件存在判有效 |
| requirement-analysis | 角色、流程、功能/非功能需求和追踪矩阵 | 可复用 | 新需求 ID、验收和追踪合同需映射 |
| solution-design | 产品方案、架构、数据、接口和实现计划 | 可复用 | 防止照搬旧技术栈和旧目录 |
| ui-ux-design | 高保真 UI、信息层级、交互状态、响应式 | 高价值 | 继承真实业务对象、无假控件和零外加标注原则 |
| prototype-development | 真实可运行产品、业务逻辑和启动/测试 | 高价值 | 作为能力参考；新运行目录、技术约束由 V1.0 决定 |
| functional-testing | 需求驱动的正常/异常/边界测试 | 可复用 | 统一测试结果、日志和证据格式 |
| browser-validation | 真实浏览器操作和原始截图证据 | 高价值 | 与展示图重渲染分开；真实 E2E 不可用则 BLOCKED |
| case-writing | 开发前策划 + 证据形成后的最终文章 | 核心候选能力 | 保留两遍式文章生产和项目叙事；新文章合同需映射 |
| quality-review | 独立审查文章、工程、视觉和证据 | 核心候选能力 | 新质量 Rubric 与门禁需重新确认；旧 88 分不自动继承 |
| delivery-packaging | 主文章入口、支撑资产和交付清单 | 可复用 | 新 Delivery Manifest 和发布权限需映射 |
| visual-art-direction | 视觉命题、主题主视觉和方向比较 | 高价值 | 不默认卡片 Dashboard；按主题建立方向 |
| composition-layout | 视觉中心、信息分区、字阶、留白和连线 | 高价值 | 与 UI 组件规范明确边界，按最终尺寸检查 |
| diagram-production | 语义建模、构图、可编辑矢量、图标层、人工精修和渲染 QA | 高价值专业能力 | 作为按需 Skill；不得用位图替代可编辑源 |
| icon-asset-curation | 检索图标库、原创 SVG、整合后真实渲染 | 高价值专业能力 | 图标库是工具/依赖，不是 Skill；许可留在内部登记 |
| domain-visualization | GIS、3D、CAD、工业与技术图形 | 按需专业能力 | 只在真实领域图形需求触发，不默认加载 |
| visual-iteration | V0 查看、问题诊断、源文件修改、重渲染 | 核心视觉闭环 | 继承针对性迭代；次数上限不能放行 P0 |
| high-resolution-render | 原生高 DPI、矢量和局部高清渲染 | 高价值 | 采集参数需按设备选择；不能固定 3:4 |
| visual-qa | 最终尺寸视觉审查、清晰度、专业性和零标注 | 核心视觉门禁候选 | 保留人类实际看图；旧评分阈值不自动激活 |
| asset-provenance | 素材来源、版本、许可和内部登记 | 高价值横切能力 | 与 Claim-Evidence 分开：资产许可不是事实证据 |

## 二、职责边界与重复审查

1. **Research vs Evidence Management**：Research 形成研究结论和来源；Evidence Management 维护断言与证据的支持关系、版本和失效状态。两者互补，不应合并为“搜集资料”。
2. **Requirement Analysis vs Solution Design**：前者定义业务需求和可测验收；后者定义产品/技术如何回应需求。不能在设计阶段偷偷改变需求。
3. **UI/UX vs Visual Art Direction vs Composition Layout**：视觉方向决定主题与视觉命题；构图决定空间关系和信息层级；UI/UX 把需求转为可实现页面和交互状态。新注册表需避免三者相互覆盖。
4. **Functional Testing vs Browser Validation**：功能测试覆盖业务逻辑与边界；浏览器验证检查真实运行界面和用户旅程。浏览器截图不能替代业务测试。
5. **Browser Validation vs High-resolution Render**：前者产生未加工的运行证据；后者为最终展示从当前源重新高清渲染。必须分别保存，不能把排版图冒充原始证据。
6. **Visual QA vs Quality Review**：Visual QA 是视觉专项签收；Quality Review 是文章、真实性、工程、视觉和证据的整体独立审查。两者不能互相代签。
7. **Evidence Management vs Asset Provenance**：前者证明断言；后者证明素材来源和许可。一个图像的来源合法不代表它证明了文章中的事实。

## 三、必须保留的高价值能力

- 开发前完成 Article Production Plan，先定义读者、叙事主线、章节和内容—证据—视觉资产关系。
- 最终文章以“做了一个什么项目”为主线；原型展示靠前；不写成源码目录说明。
- 真实产品必须运行真实源码并保留交互；真实浏览器截图必须绑定版本和操作。
- 先制作 V0，再看实际画面、诊断、搜索/制作图标或素材、修改源文件、重新渲染和复审。
- 专业图示先做语义结构和构图，再转为可编辑源；图标是独立素材层，最后重新渲染。
- 最终展示图零外加标注；来源、许可、原始证据和生成参数只保留在内部记录。
- 真实性、视觉质量、文章质量和工程测试分别验收；任一硬失败不能被其他分数抵消。
- 外部 Skill 必须检查来源、许可、Host 兼容和脚本安全；“找到链接”不等于“安装完成”。

## 四、不能直接迁移为活动规则的旧合同

- 所有 `case/`、`.harness/`、`evidence/`、`delivery/` 路径。
- ProjectBrief、RequirementSpec、EvidenceRecord、DeliveryManifest 等旧 Schema 的具体字段和路径。
- 旧 20-task DAG、旧 S0–S11 阶段、G0–G10 门禁及其状态推进逻辑。
- 旧 visual-quality-v1 的 88/100 阈值和旧 P0/P1/P2 门禁实现。
- 旧注册表中的 P0/P1 优先级，不能与质量 Finding 严重等级混用。
- 外部来源中的 15 个 Skill 均不是“已安装”状态；Figma 等还依赖 Host 和连接能力。

## 五、注册表重建前置条件

找到并冻结《FDE Case Factory 产品需求与系统总体设计 V1.0》后，再对每个候选 Skill 执行：

1. 与六阶段职责做一对一映射；无明确归属的作为横切 Skill 或不激活。
2. 去重并明确与其他 Skill 的输入、输出和责任边界。
3. 将旧文件路径替换为新 Workspace 合同。
4. 绑定正式 Schema、版本、工具能力、Host 兼容、权限/副作用和风险。
5. 定义何时触发、何时不触发、失败和 BLOCKED 行为。
6. 建立可执行 Evals 和独立验收；不能只以 Skill 文件存在判定完成。
7. 只加载当前任务所需的 Skill；外部 Skill 按需、锁版本、检查许可，不默认安装。

**当前决策：历史 Skill 原件已归档；新 Factory 活动 Skill 注册表暂不建立，等待 V1.0 设计基线。**
