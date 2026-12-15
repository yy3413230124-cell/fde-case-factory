# Skills 注册与使用

Skills 是可复用的专业能力包，不是固定 Agent 角色。主 Agent 根据任务目标、输入、依赖、工具能力和风险，动态选择并加载对应的 `SKILL.md`。

## 使用规则

1. 主 Agent 先读取 `registry.yaml`，筛选候选 Skill。
2. 检查依赖任务是否完成、输入是否满足、工具是否可用。
3. 只加载当前任务需要的 Skill，不把所有 Skill 无差别放入上下文。
4. 按 Skill 的 Procedure 执行，并提交其 Output Contract。
5. 按 Acceptance 验收输出；Skill 自述完成不等于任务通过。
6. 将输出、证据和状态写回 WorkflowRun。

## 核心 Skills

| Skill | 主要职责 |
|---|---|
| topic-intake | 主题理解和 ProjectBrief |
| research | 业务与技术研究 |
| evidence-management | 证据登记和断言追踪 |
| requirement-analysis | 需求分析和追踪矩阵 |
| solution-design | 产品与技术方案 |
| ui-ux-design | 高保真 UI/UX 规范 |
| prototype-development | 真实项目开发 |
| functional-testing | 核心功能测试 |
| browser-validation | 真实浏览器验证与截图 |
| case-writing | FDE 项目案例写作 |
| quality-review | 独立质量审查 |
| delivery-packaging | 最终交付整理 |

## 视觉与专业图形 Skills

- `visual-art-direction`：主题视觉方向、主视觉构图目标。
- `composition-layout`：分区、排版、视觉中心、连线和信息密度。
- `diagram-production`：系统架构图、业务流程图、技术路线图、数据流、算法机制图等专业图示的半自动化生产；先语义建模，再构图草案，转为可编辑矢量源，独立注入图标，人工精修并真实渲染验收。
- `icon-asset-curation`：先搜图标库，再按需制作原创 SVG，重新整合回页面。
- `domain-visualization`：GIS / 3D / CAD / 工业 / 数据等专业图形，按项目类型触发。
- `visual-iteration`：先做初版 V0，审查问题，找图标或重做素材，再更新源代码并渲染 V1/V2。
- `high-resolution-render`：原生高 DPI 导出、局部单独渲染和清晰度检查。
- `visual-qa`：最终尺寸的严格视觉验收、零附加标注和返工。
- `asset-provenance`：图标和素材来源、许可与内部版本登记，不在图上显示来源。

### 专业图示的默认工作方式

**材料与事实 → 语义结构 → 构图家族 → 结构草图 → 可编辑矢量源 → 独立图标/素材层 → 人工精修 → 重新渲染 → 独立视觉验收。**

这是一项按需触发的能力，不意味着每个 FDE 案例都必须额外制作架构图。draw.io 是可选编辑环境，不是唯一格式；按实际环境和交付要求选择 draw.io XML、SVG、Figma 原生图层或其他可编辑源。不得使用生图模型制作需要精确语义和可编辑结构的专业图示。

## 兼容性

每个 Skill 使用 `SKILL.md` 和标准 YAML frontmatter（`name`、`description`）。注册表中的额外元数据用于 Harness 规划和审计，不要求 Agent Host 自动理解所有扩展字段。

若 Agent Host 不支持自动 Skill 发现，主 Agent 可依据注册表直接读取对应文件并执行。不得假设不同 Agent Host 的 Skill 自动发现机制完全相同。

完整的外部官方 Skill 来源、图标库和工具区别：[EXTERNAL-SKILL-DISCOVERY.md](EXTERNAL-SKILL-DISCOVERY.md)。
