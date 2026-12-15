---
name: research
description: Research the business, domain, technical context, and external references needed to ground an FDE case.
---

# research

## Objective

围绕 ProjectBrief 开展必要的业务与技术研究，形成可追溯的 Research Pack，为需求分析和方案设计提供依据。

## Inputs

- ProjectBrief；
- 用户提供的原始材料；
- 项目领域、目标用户和核心业务场景；
- 研究所需的公开资料和工具能力。

## Procedure

1. 根据项目风险和不确定性制定研究问题，不做无边界的信息搜集。
2. 优先研究与业务决策直接相关的资料：业务规则、角色职责、现有流程、行业标准、系统约束和用户痛点。
3. 对技术主题研究官方文档、论文、标准、维护中的项目文档和可信实践。
4. 对时效性强的事实检查发布时间和当前有效性；记录访问日期。
5. 每个重要结论记录来源、发布日期（可得时）、原文位置、结论摘要和可信度。
6. 对相互矛盾的来源并列记录，不静默合并；说明差异可能来自时间、口径或场景。
7. 明确区分来源事实、分析推断、待验证假设和方案建议。
8. 如果需要模拟用户角色反馈，明确标注为角色推演，不称为真实访谈。
9. 将研究发现映射到后续需求问题；与项目无关的资料不进入主报告。

## Output Contract

- \`case/research/research-pack.md\`：研究问题、发现、来源和局限；
- \`case/research/source-register.json\`：结构化来源登记；
- \`case/research/open-questions.md\`：仍需验证的问题；
- 每个重要结论的 evidence reference。

## Acceptance

- 关键外部事实有可定位来源；
- 重要结论有来源或显式标注为推断；
- 资料冲突和时效性得到处理；
- 没有虚构访谈、客户反馈或生产数据；
- 研究内容能支撑后续需求，而不是堆砌资料。

## Boundaries

不得将搜索摘要当作已核实的完整事实；不得把研究建议写成用户真实需求；不得在没有来源时补造行业数据或业务成效。
