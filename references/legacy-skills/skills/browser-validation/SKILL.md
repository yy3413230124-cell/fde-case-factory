---
name: browser-validation
description: Operate the running application in a real browser, verify key user journeys, and capture traceable browser screenshots.
---

# browser-validation

## Objective

在真实浏览器中打开正在运行的项目，执行关键用户路径，采集能证明产品状态和交互结果的截图证据。

## Inputs

- 已启动并通过健康检查的项目；
- 核心用户流程和测试用例；
- 页面清单和 UI Spec；
- 当前 Git commit / 项目版本；
- 可用的浏览器自动化工具。

## Procedure

1. 检查浏览器能力和目标服务状态；不可用时标记 BLOCKED，不得伪造截图。
2. 记录项目 URL、代码 commit、浏览器及版本、视口和采集环境。
3. 逐项执行核心用户路径，包含关键输入、点击、状态变化和结果核对。
4. 检查页面是否存在控制台错误、网络错误、遮挡、布局溢出和不可操作控件。
5. 为每个核心页面采集完整截图；对关键细节补充局部截图。
6. 截图文件保存原始结果，不得通过生图、手工重绘或拼接改变界面事实。
7. 记录每张截图的 evidence_id、页面、操作步骤、采集时间、commit 和文件哈希。
8. 若页面或代码变化影响截图，重新采集受影响证据。
9. 将发现的问题提交给 Prototype Development 或 Quality Review 处理。

## Output Contract

- \`evidence/screenshots/\`：真实浏览器截图；
- \`evidence/browser-session.md\`：浏览器环境和操作步骤；
- \`evidence/register.jsonl\`：截图 EvidenceRecord；
- 浏览器验证报告和 Finding。

## Zero-annotation Capture and Presentation

- 原始浏览器截图直接保存，用于内部取证；最终展示版与原始证据分别管理。
- 所有最终展示截图零附加标注：无编号、引线、批注气泡、角标、水印、来源说明或生成方式标签。
- 先提升浏览器设备像素密度、字体资源与专业图形渲染清晰度；针对关键区域重渲染或单独高分辨率采集。
- 模糊截图不允许直接拉伸成高清；必须在文档实际展示尺寸检查文字清晰度和图形质量。
- 自然产品 UI 字段、按钮与必要图例保留；禁止遮挡或伪造真实交互状态。

## Acceptance

- 截图来自真实运行页面；
- 核心操作路径实际执行；
- 页面与代码版本关联；
- 截图清晰、无关键遮挡；
- 关键截图可追溯且可复现；
- 无法验证的页面明确标记 BLOCKED 或 UNVERIFIED。

## Boundaries

不得使用设计稿、静态拼装图或生图模型冒充浏览器截图；不得在浏览器工具不可用时声称完成；不得隐藏关键错误状态。
