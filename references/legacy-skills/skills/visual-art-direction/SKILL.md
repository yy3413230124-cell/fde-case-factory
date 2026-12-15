---
name: visual-art-direction
description: Define professional visual direction, theme-specific hero composition, and concrete design criteria before implementation.
---

# visual-art-direction

## Objective
在业务需求和技术方案确定后，先明确视觉方向而不是默认套 SaaS 卡片模板。把主题理解转化为主视觉、构图、素材风格、排版系统与可验证的视觉目标。

## Inputs
ProjectBrief、RequirementSpec、ProductSolution、用户历史确认的视觉规范、项目领域与已有可信参考。

## Procedure
1. 识别项目展示的核心业务对象，给出一条明确的视觉命题（例如车辆材料对照、三维车间设备、GIS 地块空间关系）。
2. 提出 2–3 个明显不同但都可实现的视觉方向；比较构图、专业对象表达、复杂度和可读性。不要默认选择同一种卡片 Dashboard。
3. 选择视觉方向，输出视觉中心、色彩、字阶、栅格、空间分区、关键图形和真实 UI 功能文字的设计依据。
4. 列出主图和细节视图的预期表现，以及应来自图库/矢量图/代码渲染/真实浏览器的素材类型。
5. 明确最终展示零外加标注；业务 UI 自带的标题、字段和图例保留。
6. 输出视觉验收清单；必要时做初版布局原型用于下一阶段检验。

## Output Contract
`case/solution/visual-direction.md`，含视觉目标、方向选择、分区草图（可文本/矢量）、设计 token 提案、素材计划与验收清单。

## Acceptance
- 视觉中心与项目主题直接对应，而非装饰性概念。
- 视觉方向包含排版、配色、信息密度和素材选择，足以落实到代码。
- 与真实业务角色和交互目标一致。
- 没有计划外加注释或水印。

## Boundaries
不得直接复制旧废弃案例 UI；不得把未经运行的设计概念描述为完成的产品。允许原创视觉资产，但需要内部来源/授权记录。
