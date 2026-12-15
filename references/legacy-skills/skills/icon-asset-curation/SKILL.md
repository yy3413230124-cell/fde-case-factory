---
name: icon-asset-curation
description: Search trusted SVG icon libraries first, craft matching original vector assets as needed, and refine icons through repeated visual evaluation.
---

# icon-asset-curation

## Objective
解决初版界面/图版因图标缺失、风格不统一、素材质量不足而显得粗糙的问题。优先在可信图标库检索，缺少合适图标时制作可编辑的原创 SVG，再循环预览优化。

## Inputs
Visual Direction、Composition Spec、实际页面布局、业务对象关键词、技术栈、可访问的图标库。

## Procedure
1. 先渲染一版实际界面，识别真正需要图标的功能和区域；不得无目的地堆图标。
2. 根据语义检索 Lucide、Tabler、Phosphor 等已核验图库，比较造型、笔画、填充、圆角和视觉密度。
3. 先选一套主图标系统，最多针对确有特殊需求的业务对象补充少量同风格图标；避免随意混用线性和面性图标。
4. 如果现成图标不准确或不协调，基于统一 viewBox、笔画、端点、圆角、留白制作原创 SVG；优先可编辑矢量与代码生成。
5. 对图标在 16/20/24/32px 等真实显示尺寸下检查清晰度、辨识性、光学居中、负空间和与字体的配合。
6. 把图标放回真实 UI 初版中浏览器渲染，观察是否改善视觉中心；不够好就替换图标、调整尺寸/线宽/构图，重新渲染。
7. 保存采用/拒绝原因、源码、库名、版本、许可证和资产路径到**内部**清单。不得把来源或生成方式加到最终图片。
8. 只有当用户明确希望制作图片素材且工具可用时才使用图像生成；禁止把生成图标或示意图冒充真实产品运行截图。

## Output Contract
`case/solution/icon-asset-plan.md`、`app/assets/icons/` 下的实际 SVG 或组件、`case/review/icon-audit.md`（内部）、组件引用与许可登记。

## Acceptance
- 每个图标具有业务语义；同一画面风格、描边和尺寸协调。
- 最终尺寸下锐利、辨认、无拉伸失真。
- 已渲染进真实界面并检查，不只是下载了素材。
- 最终展示画面无来源角标、水印、编号引线或额外标签。

## Boundaries
图标库不是 Agent Skill；应当作为可调用的素材工具/依赖，不是把第三方资源随意复制进 Harness。保留内部 license/attribution 文件，公开展示不加角标；遵守具体许可条款。
