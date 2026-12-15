---
name: solution-design
description: Design the product solution, system architecture, data model, APIs, and implementation plan from validated requirements.
---

# solution-design

## Objective

形成能够回应业务问题、满足核心需求且适合项目规模的产品和技术方案，明确设计取舍与验证方式。

## Inputs

- Requirement Spec；
- Traceability Matrix；
- Research Pack；
- 技术和运行环境约束；
- 现有代码、接口或数据结构（如有）。

## Procedure

1. 回到问题定义，说明方案要解决的核心矛盾和成功标准。
2. 定义产品能力边界、信息架构、核心页面、用户路径和状态变化。
3. 设计系统组件、模块职责、数据流、接口和关键数据对象。
4. 对核心业务规则和异常处理给出明确逻辑，不只画高层方框。
5. 评估技术选型的适配性、维护成本、部署复杂度和环境约束。
6. 记录关键决策、备选方案、取舍理由和未解决风险。
7. 将需求映射到设计组件和实现任务，形成可执行 Build Plan。
8. 对高风险设计安排原型验证或技术 Spike。
9. 检查是否存在过度设计；优先选择能完成核心闭环的最小架构。

## Output Contract

- \`case/solution/product-solution.md\`；
- \`case/solution/technical-architecture.md\`；
- \`case/solution/data-model.md\`；
- \`case/solution/api-contract.md\`（适用时）；
- \`case/solution/implementation-plan.md\`；
- 决策记录和风险列表。

## Acceptance

- 每项核心需求都有设计响应；
- 模块职责和关键数据流清晰；
- 关键交互和业务规则可落地；
- 技术选型符合项目规模和环境；
- 取舍、假设和风险均有记录。

## Boundaries

不得为了技术展示而堆叠架构组件；不得把尚未验证的设计写成已实现事实；不得遗漏安全、数据真实性和运行复现要求。
