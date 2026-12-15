---
name: requirement-analysis
description: Translate research and project context into roles, workflows, functional requirements, non-functional requirements, and traceable acceptance criteria.
---

# requirement-analysis

## Objective

把研究结果转化为可设计、可实现、可测试的业务需求规格，建立需求到页面、逻辑、测试和证据的追踪关系。

## Inputs

- ProjectBrief；
- Research Pack 和 Evidence Register；
- 用户明确约束；
- 现有系统或代码材料（如有）。

## Procedure

1. 识别主要用户角色、职责、权限、目标和使用环境。
2. 描述端到端业务流程：触发条件、输入、关键步骤、决策点、输出和异常路径。
3. 定义问题陈述，区分用户痛点、业务风险和技术限制。
4. 将问题转化为功能需求，并为每条需求分配稳定 ID（例如 FR-001）。
5. 补充非功能需求：安全、性能、可靠性、可访问性、可维护性和可复现性。
6. 定义正常路径、异常路径、边界条件、空状态和权限限制。
7. 为每条核心需求编写可观察、可测试的验收标准。
8. 建立需求追踪矩阵：问题 → 需求 → 页面/组件 → 业务逻辑 → 测试 → 证据。
9. 对模拟角色、推断需求和未经验证的假设进行显式标注。
10. 与 ProjectBrief 对照，检查是否扩大范围或遗漏用户明确要求。

## Output Contract

- \`case/requirements/requirement-spec.md\`；
- \`case/requirements/functional-requirements.json\`；
- \`case/requirements/traceability-matrix.md\`；
- 核心业务流程图或流程说明；
- 开放问题和需求风险。

## Acceptance

- 每条核心需求都有唯一 ID 和验收标准；
- 正常、异常和边界流程得到覆盖；
- 需求与研究证据或显式假设关联；
- 核心需求可追踪到实现和测试；
- 需求范围与 ProjectBrief 一致。

## Boundaries

不得把功能清单当成需求分析；不得把角色推演包装成真实用户调研；不得写出无法观察或无法测试的验收标准。
