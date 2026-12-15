---
name: prototype-development
description: Implement the approved solution as a real runnable application with functional business logic and high-fidelity interactive UI.
---

# prototype-development

## Objective

依据需求和方案实现真实项目工程。交付可启动、可操作、由实际逻辑驱动的产品原型，而不是静态展示稿。

## Inputs

- Requirement Spec 和 Traceability Matrix；
- Product / Technical Solution；
- UI Spec；
- 项目材料、技术约束和运行环境；
- 当前仓库与工作区状态。

## Procedure

1. 检查现有代码、数据、依赖和运行方式；优先理解并复用有效资产。
2. 确认工作区、技术栈、目录结构和启动入口。
3. 将核心用户流程拆解为前端、后端、数据和接口任务。
4. 先实现最小端到端业务闭环，再补齐异常状态和视觉细节。
5. 每个核心控件必须连接真实动作；每个状态反馈必须由实际逻辑触发。
6. 使用明确的数据模型和业务规则；演示数据必须标记为合成或示例数据。
7. 实现输入校验、错误处理、空状态、加载状态和权限边界。
8. 保持代码结构可理解，避免无必要的复杂依赖。
9. 运行格式、静态检查、构建和单元测试；记录实际命令与结果。
10. 启动应用并做健康检查；把无法运行的问题作为 Finding，不得宣称完成。
11. 提供环境变量模板、安装命令、启动命令和测试命令。
12. 将核心需求映射到实现文件和验证用例。

## Output Contract

- 完整项目源代码；
- \`README.md\` 和运行说明；
- 必要配置与锁文件；
- 核心业务逻辑；
- 自动化测试；
- 实际构建和运行记录；
- 需求—实现映射表。

## Acceptance

- 项目能在声明环境中真实启动；
- 核心业务流程可操作；
- 关键按钮和控件具有真实行为；
- 正常与关键异常路径有状态反馈；
- 测试实际执行并记录结果；
- 无凭证泄露和明显安全问题；
- 未实现能力被如实标注。

## Boundaries

禁止用静态 HTML 截图、占位组件或生图模型冒充产品；禁止只生成前端外壳却没有核心业务逻辑；禁止把“代码已写”表述成“项目已运行”。
