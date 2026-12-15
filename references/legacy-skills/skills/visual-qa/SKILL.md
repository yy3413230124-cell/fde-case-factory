---
name: visual-qa
description: Inspect full-size rendered output and enforce nonnegotiable visual, clarity, professional-subject, consistency, and no-annotation gates.
---

# visual-qa

## Objective
作为视觉质量签收 Skill，对最终 UI 截图、局部图、专业可视化与图文成品进行独立视觉审查；只要核心画面模糊、主题不准确或有外部标注就拒绝交付。

## Inputs
Visual Direction、Composition Spec、UI Spec、最新版浏览器截图、最终嵌入成品、Visual Iteration Report、证据路径。

## Procedure
1. 对全图和主要局部在实际交付尺寸检查，不仅在文件 100% 放大时判断。
2. 检查主题准确性与视觉中心，确认画面第一眼表达的是业务核心，而不是无意义装饰。
3. 检查对齐、分区、节奏、留白、字号、字体一致性、色彩和明暗层级。
4. 检查图标语义、线宽、尺寸、光学居中、风格一致性和是否抢主视觉。
5. 检查专业对象真实感/合理性、GIS/CAD/工业/AI 领域图形与业务映射。
6. 检查字体、线条、图像边缘、渲染噪点、截图分辨率与最终尺寸可读性。
7. 逐张检查是否存在**任何**外加角标、水印、注释、编号引线、来源、生成/模拟属性贴纸；有则不合格。
8. 对未达标内容输出具体返工建议：应改源代码/重排结构/更换 SVG/重新高清渲染，避免“再优化一下”这种模糊建议。
9. 检查返工后新旧截图是否对应当前 commit，且若代码变化，测试和浏览器取证已复跑。
10. 只对有证据的维度给出通过；检查器或视觉评审未执行时为 BLOCKED。

## Output Contract
`case/review/visual-qa.md`、逐项问题与等级、复验所需动作、最终视觉 PASS / FAIL / BLOCKED。

## Visual Quality Rubric

执行最终质量审查时使用 \`evals/rubrics/visual-quality-v1.yaml\`。这是辅助定位问题的评分标准；必须先查看真实渲染图。按各维度给出依据与修复方案，任何 hard_fail 都强制 FAIL，不允许平均分抵消。整体 88/100 是当前试生产建议基线，应通过真实案例评审验证后再定稿。

## Acceptance
- 核心画面在交付尺寸专业、协调、清晰，且主题表达正确。
- 零外部标注硬门禁通过。
- 图标素材与整体视觉语言一致。
- 不存在未经修复的视觉 P0 和交付前必修 P1。
- 最终截图、成品和运行版本关联正确。

## Boundaries
AI 视觉评分和自动像素检测均不能完全取代人类审美判断。不得因为自动脚本返回 0 就强行判定视觉高质量。
