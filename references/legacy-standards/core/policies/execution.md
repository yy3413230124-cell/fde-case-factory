# 工作流执行与恢复政策

> 版本：V1.0  
> 适用：所有 Harness Workflow、Skill 调用和 Agent 委派

## 1. 执行原则

- 一个运行由一个主 Agent 统筹并对结果负责。
- 任务计划动态生成，标准阶段是骨架，不是僵化流水线。
- Skill 是能力包，不是固定 Agent 岗位。
- 子 Agent 可选；没有子 Agent 仍必须能完成基本闭环。
- 任务状态必须持久化，不能只存在于聊天记录。
- 所有完成状态都必须有输出和验收依据。

## 2. 任务契约

每个实质性任务至少记录：

\`\`\`yaml
task_id: unique-task-id
title: task title
objective: measurable objective
inputs: []
dependencies: []
selected_skill: skill-id
execution_mode: SEQUENTIAL
expected_outputs: []
acceptance_criteria: []
risk_level: LOW
retry_policy:
  max_attempts: 2
status: PENDING
evidence_refs: []
\`\`\`

允许的 execution_mode：
- \`SEQUENTIAL\`：按依赖顺序执行；
- \`PARALLEL\`：无依赖且无共享写冲突；
- \`DELEGATED\`：委派给子 Agent；
- \`HUMAN_REQUIRED\`：等待用户输入或授权。

## 3. 状态定义

任务状态：
- \`PENDING\`：等待依赖；
- \`READY\`：依赖满足，可执行；
- \`RUNNING\`：正在执行；
- \`WAITING_FOR_HUMAN\`：等待用户决策或授权；
- \`BLOCKED\`：环境、权限或外部依赖阻塞；
- \`SUCCEEDED\`：输出和验收均满足；
- \`FAILED\`：执行失败；
- \`SKIPPED\`：经说明确认不适用；
- \`CANCELLED\`：已取消。

运行状态：
- \`CREATED\`；
- \`RUNNING\`；
- \`BLOCKED\`；
- \`REVIEW\`；
- \`DELIVERED\`；
- \`COMPLETED\`；
- \`CANCELLED\`。

不得把任务状态与项目阶段混为一谈。

## 4. 任务计划

主 Agent 生成计划时：
1. 先定义用户目标和完成条件；
2. 识别必要阶段与项目特有任务；
3. 为任务定义输入、输出、依赖和验收；
4. 标记风险与不可逆副作用；
5. 判断哪些任务可并行；
6. 为失败定义恢复策略；
7. 检查是否覆盖真实运行、核心测试、浏览器证据、案例文档和最终交付。

只有依赖满足的任务才可进入 READY。任务计划发生变化时，记录变更原因和受影响任务。

## 5. 并行和写入隔离

- 同一文件同一时间只能有一个写入负责人。
- 并行任务必须有独立输入、输出和修改范围。
- 优先使用独立分支、Worktree 或隔离目录。
- 共享配置、核心协议和主文档由主 Agent 串行整合。
- 合并前检查 diff、冲突、测试和证据。
- 子 Agent 不得自行改变全局目标或质量门禁。

若 Agent Host 不支持隔离执行或子 Agent，回退为主 Agent 顺序执行。

## 6. 检查点

至少在以下时点写入检查点：
- Project Brief 创建完成；
- 任务计划确认完成；
- 每个主要阶段完成；
- 代码结构或关键接口发生重大变化；
- 运行或测试失败；
- 质量门禁执行完成；
- 交付前。

检查点应记录：
- run_id；
- 时间；
- 当前阶段；
- 已完成任务；
- 正在执行任务；
- 未完成任务；
- 当前分支和 commit；
- 关键产物路径；
- 证据和门禁结果；
- 阻塞、风险和下一步。

## 7. 失败分类与重试

错误类型至少区分：
- \`INPUT_ERROR\`；
- \`CONTEXT_ERROR\`；
- \`TOOL_UNAVAILABLE\`；
- \`ENVIRONMENT_ERROR\`；
- \`EXECUTION_ERROR\`；
- \`VALIDATION_FAILED\`；
- \`PERMISSION_DENIED\`；
- \`EXTERNAL_SERVICE_ERROR\`；
- \`HUMAN_BLOCKED\`。

重试规则：
- 网络瞬时错误：有限次数退避重试；
- 构建或测试失败：先分析原因和日志，再修复；
- 权限错误：停止，不通过重复尝试规避权限；
- 质量失败：创建针对性返工任务；
- 数据冲突：保留冲突并重新核验；
- 达到最大尝试次数：标记 BLOCKED 或请求人工处理。

每次重试都要记录原因、已产生的副作用和验证结果。

## 8. 中断恢复

恢复时必须先核对实际状态，不得只依赖对话摘要。

恢复顺序：
1. 读取最新 WorkflowRun 和检查点；
2. 检查 Git 分支、未提交修改和最近提交；
3. 检查文件、运行进程、服务状态和外部副作用；
4. 对照验收证据核验已标记 SUCCEEDED 的任务；
5. 将没有证据支持的完成状态降级为待核验；
6. 从真实未完成任务继续；
7. 恢复后写入新检查点。

对发布、部署、支付、删除、远程写入等可能重复产生副作用的操作，必须先确认上一次是否已经执行成功，再决定是否重试。

## 9. 完成与交付

任务只有在输出存在、验证完成、证据可定位且验收条件满足时才能标记 SUCCEEDED。

运行只有在所有强制门禁通过、P0 清零、交付清单与实际文件一致时才能标记 COMPLETED。

\`BLOCKED\`、\`FAILED\`、未执行和证据缺失均不能解释为成功。

最终必须输出：
- 完成项；
- 未完成项；
- 交付路径；
- 测试命令和实际结果；
- 证据路径；
- 门禁状态；
- 已知限制；
- 下一步。

**执行记录必须反映真实发生的事情，而不是计划发生的事情。**
