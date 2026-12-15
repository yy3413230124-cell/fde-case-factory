---
name: topic-intake
description: Turn a user's FDE project topic and available materials into a structured Project Brief, explicit assumptions, and a first-pass scope.
---

# topic-intake

## Objective

将用户给出的主题、目标、材料和约束转化为符合 \`schemas/project-brief.schema.json\` 的 ProjectBrief，并判断是否存在真正阻塞生产的缺失信息。

## Inputs

- 用户项目主题和原始要求；
- 可访问的附件、代码、数据、图片和链接；
- 当前 Harness PRD、架构和全局规则；
- 已存在的项目状态（如恢复任务）。

## Procedure

1. 先复述目标的业务含义，不要把主题直接改写成技术实现任务。
2. 读取用户明确提供的约束、禁止项、目标读者和交付偏好。
3. 检查附件是否真实可读；只记录已确认可访问的材料，不凭文件名推断内容。
4. 区分用户事实、待研究问题、Agent 假设和必须由用户决策的事项。
5. 形成最小可交付范围：核心用户、核心场景、关键业务流程、主要交付物和验收条件。
6. 判断缺失信息是否阻塞：
   - 非关键：建立明确假设并继续；
   - 可通过公开资料确认：交给 Research；
   - 影响互斥业务目标或授权边界：标记阻塞并只提出最关键的问题。
7. 生成 ProjectBrief，并通过 ProjectBrief Schema 验证。
8. 输出首轮任务建议和风险，不要在 Intake 阶段假装已完成调研。

## Output Contract

- \`.harness/project-brief.json\`：符合 ProjectBrief Schema；
- \`case/project-brief.md\`：人类可读摘要；
- 开放问题、显式假设和阻塞项；
- 建议的首轮任务图。

## Acceptance

- 用户目标、约束、材料和交付物可追溯；
- 用户事实与 Agent 假设分开；
- 不因非关键缺失反复询问；
- 所有阻塞都有原因和恢复条件；
- JSON Schema 校验通过。

## Boundaries

不得自行改变用户的项目目标；不得编造附件内容、客户事实或业务背景；不得在尚未研究时将假设写成已确认需求。
