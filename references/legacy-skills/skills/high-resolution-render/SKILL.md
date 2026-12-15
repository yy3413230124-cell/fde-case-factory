---
name: high-resolution-render
description: Render sharp browser and vector output, create clean standalone detail crops, and inspect final-size legibility without overlays.
---

# high-resolution-render

## Objective
在真实界面或原生矢量图已经具备的基础上，从源头输出可用于案例与高清展示的画面，杜绝旧案例中常见的模糊截图和拉伸放大。

## Inputs
最新通过功能验证的前端/图形源文件、原始浏览器运行地址、视觉版式、目标画布尺寸和设备约束。

## Procedure
1. 确认本轮源代码提交、浏览器版本、字体和远程资源均已稳定加载。
2. 桌面 UI 优先在合适的 CSS 视口检查（常见 1440–1920px 宽），按画面内容设置 deviceScaleFactor ≥2 进行高像素密度采集，具体根据设备/内存调整。
3. Canvas / WebGL 必须检查内部像素尺寸与 CSS 尺寸、DPR、抗锯齿和材质纹理分辨率，不依赖浏览器拉伸。
4. 优先输出原生 SVG 或矢量可编辑版本；位图展示从矢量源高分辨率渲染，避免把 1x PNG 放大。
5. 局部视图优先选择真实组件单独截图、专业图形单独渲染或原图足量像素裁切；不得通过锐化虚构线条。
6. 3:4 展示画布与 UI 截图比例不同时，以重新排版和多图组合解决，不把完整桌面页强行压扁。
7. 最终可见图不加外部编号、箭头引线、角标、水印、来源或生成方式；保存原始截图与设计展示图为不同文件。
8. 在最终使用尺寸打开成品，检查中文笔画、线宽、边缘、对比度、对象完整性和局部阅读体验。
9. 将原始截图的采集参数与文件哈希保存在工程内部，而不是画面上。

## Output Contract
最新 `evidence/screenshots/` 原始截图、`case/assets/visuals/` 纯净高清图版和局部图、内部 render manifest 与清晰度检查记录。

## Acceptance
- 截图/导出是真实高分辨率或原生矢量重渲染，不是模糊位图拉伸。
- 关键字段、线条与专业对象在最终展示尺寸下可辨认。
- 3:4 等目标比例无明显变形或挤压。
- 画面零外加标注，内部原始证据可定位。

## Boundaries
不修改原始运行截图后再冒充原始证据；不通过生成图片覆盖已有运行错误；不得把演示图说成已通过功能测试。
