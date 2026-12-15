---
name: ui-ux-design
description: Create a coherent high-fidelity interface specification and interaction model for the real project prototype.
---

# ui-ux-design

## Objective

把需求和产品方案转化为可实现的高保真 UI/UX 规范，确保页面层级、视觉中心、交互状态和业务信息表达一致。

## Inputs

- Requirement Spec；
- Product Solution；
- 项目品牌、风格偏好和参考界面；
- 目标设备、主要视口和可访问性要求。

## Procedure

1. 定义用户任务、页面清单、信息架构和关键导航关系。
2. 为每个核心页面明确视觉中心、信息优先级和主操作。
3. 定义布局栅格、间距、字体层级、颜色、边框、圆角和状态 token。
4. 设计正常、加载、空、成功、失败、禁用和异常状态。
5. 明确每个交互控件的触发条件、输入、结果、反馈和错误处理。
6. 让页面结构服务业务任务；避免装饰性卡片、无意义图标和无动作控件。
7. 优先使用真实业务对象和真实字段设计界面，不用泛化占位内容掩盖信息缺失。
8. 对窄屏、常见桌面视口和必要的响应式状态做布局说明。
9. 将视觉规范交给 Prototype Development 实现，并在真实浏览器截图后复核。
10. 视觉审查时检查主题准确性、视觉中心、对齐、密度、可读性和一致性。

## Output Contract

- \`case/solution/ui-spec.md\`；
- 页面清单和交互状态表；
- Design Tokens；
- 关键页面布局说明；
- UI 验收清单。

## Zero-annotation Visual Requirements

- 完整继承 \`knowledge/global/fde-historical-standards.md\` 与 ADR-009。
- 最终视觉产物严禁添加外部标注：编号引线、说明气泡、角标、标签、水印、来源文字、制作方式、演示性质说明等均不得出现。
- 可以保留产品真实信息架构和业务必需的标题、字段、按钮及状态。
- 视觉优先，保障专业质感、视觉中心、真实对象表现、统一设计语言和最终尺寸的清晰度。
- 如果页面模糊或图形效果差，应从原生素材与真实渲染提升质量，而不是后期添加标注说明。

## Acceptance

- 每个核心页面对应明确用户任务；
- 视觉中心和主操作清晰；
- 核心交互都有状态和反馈定义；
- 组件、颜色、间距和排版保持一致；
- 规范可直接指导代码实现和浏览器验收。

## Boundaries

UI 设计稿不是已运行产品；不得用生成图片伪造产品截图；不得为了视觉效果牺牲业务信息真实性或关键操作可用性。
