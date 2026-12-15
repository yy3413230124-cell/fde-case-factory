---
name: quality-review
description: Independently review the primary FDE teaching-case article and all supporting project assets across authenticity, editorial quality, visuals, engineering, and evidence.
---

# quality-review

## Objective

以独立验收视角检查主要读者交付物——FDE 教学案例文章——是否达到发布质量，并核验支撑文章的项目、原型、图示、截图、测试和证据。分级记录 Finding；P0 问题必须阻断交付。

## Inputs

- ProjectBrief、Article Production Plan 和 Requirement Spec；
- 主文章源文件及 HTML/PDF 阅读版本（如适用）；
- 源代码、运行环境和测试结果；
- 浏览器截图、专业图示和 Evidence Register；
- Delivery Manifest；
- PRD、架构、article-quality-v1.yaml、visual-quality-v1.yaml 和质量政策。

## Procedure

1. 明确审查范围、项目版本、文章版本和使用的验收基线。
2. 检查文章是否为主要读者交付物，而非工程附件、源码分析或内部工作报告。
3. 按 article-quality-v1.yaml 检查读者价值、叙事结构、业务分析、产品判断、技术深度、图文表达、中文编辑和发布完成度。
4. 检查真实性：数据、来源、访谈、运行、测试和截图是否准确。
5. 检查业务完整度：角色、流程、异常和业务规则是否成立，文章是否解释关键判断。
6. 检查产品完整度：核心页面、交互、状态和反馈是否完整。
7. 检查工程质量：启动、依赖、配置、测试和复现是否可行。
8. 检查 UI 与专业图示视觉：主题准确、视觉中心、布局、对齐、信息密度、可读性和一致性。
9. 检查图文关系：每张图是否服务于对应论述，是否与真实运行和数据证据匹配。
10. 检查文章关键断言是否有来源或运行/测试证据；记录证据缺口和矛盾。
11. 检查交付：主文章路径是否登记，支撑资产、启动说明、测试报告和已知限制是否齐全。
12. 每个问题记录严重级别、影响章节/需求、证据、修复建议和复验标准。
13. 对修复结果重新审查；不得只依据执行 Agent 的自我声明关闭 Finding。

## Output Contract

- case/review/review-report.md；
- Article Quality Rubric 评分与 hard-fail 结果；
- 结构化 QualityFinding；
- GateResult；
- 返工任务建议；
- 最终 PASS / FAIL / BLOCKED 结论。

## Mandatory Article and Visual Review

- 在最终阅读尺寸打开完整文章，检查标题层级、章节结构、段落节奏、中文可读性、图文布局和阅读连续性。
- 逐张查看文章中的原型、专业图示、数据图和截图，确认其主题准确、清晰、与正文相符并具有解释价值。
- 逐图检查零附加标注：只要存在任何外部水印、角标、编号引线、批注气泡、来源/生成说明、免责声明覆盖文字，就必须返工。
- 对核心模糊图、严重粗糙界面、关键字段不可读或专业图形失效定为视觉 P0；其他视觉问题按影响程度列为 P1。
- 核实原始证据与展示图在内部存储中隔离，不能把后期设计图声明为原始浏览器运行截图。
- Article Quality 与 Visual Quality 是不同审查维度：文章总分不能抵消视觉硬失败，视觉通过也不能代替文章质量通过。

## Acceptance

- 主文章存在且被标记为 primary article；
- 文章质量评分达到 article-quality-v1.yaml 通过线且无 hard fail；
- P0/P1/P2 有明确标准，每个 Finding 有证据或明确说明证据缺口；
- P0 未清零时结论不能 PASS；
- 强制门禁未执行时不能判 PASS；
- 复验结果与原 Finding 关联；
- 视觉和真实性检查不被平均分掩盖。

## Boundaries

不得只做文字润色就宣布整体合格；不得接受未经核验的“已完成”；若审查者与实现者为同一 Agent，必须标注非独立审查。