---
name: functional-testing
description: Derive and execute requirement-based functional tests for core flows, exceptions, boundaries, and regressions.
---

# functional-testing

## Objective

以需求和验收标准为依据，实际执行核心业务流程、异常路径和边界测试，提供可复核的测试报告。

## Inputs

- Requirement Spec 和 Traceability Matrix；
- 可运行项目；
- 测试环境和数据；
- 已知缺陷与历史回归用例。

## Procedure

1. 将每条核心需求映射到至少一个测试用例。
2. 为每个核心流程设计前置条件、操作步骤、输入、预期结果和清理方式。
3. 覆盖正常路径、异常路径、边界值、空状态、重复操作和权限限制。
4. 区分单元、集成、API 和端到端测试；按风险选择必要层级。
5. 对合成数据使用可重复的固定样例或种子。
6. 实际运行测试命令，记录环境、版本、开始时间、结束时间和退出码。
7. 保存失败日志、截图或响应样本，并创建关联 Finding。
8. 修复后只重跑不足以证明安全的范围是不够的；必须重跑受影响测试和必要回归。
9. 生成覆盖矩阵，列出未测试需求和原因。

## Output Contract

- \`tests/\` 下可执行测试；
- \`evidence/test-reports/test-report.md\`；
- 原始测试日志；
- Requirement-to-Test 覆盖矩阵；
- Finding 和复验记录。

## Acceptance

- 所有核心流程均有已执行测试；
- 测试结果来自真实执行，不是推测；
- 失败用例有定位信息和复验结果；
- 未覆盖需求被明确披露；
- 测试报告与当前代码版本关联。

## Boundaries

不得以测试文件存在代替测试通过；不得只测试页面能打开就认定业务流程通过；不得隐去失败或只报告通过的子集。
