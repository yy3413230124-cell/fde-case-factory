# M2 策划和视觉任务管理｜独立验收记录

- 验收日期：2026-12-15
- 设计依据：`docs/product/FDE_CASE_FACTORY_PRD_V1.0.md`
- 验收结论：PASS
- M2 基础能力合并 Commit：`2f0186b1ac8b560dd328b40d067204db1c724e52`
- 合同边界加固 Commit：`765198c46a182fa6f39fc5c6ac4d918f497bb1e4`
- 六阶段验收矩阵最终 Commit：`15374503e3271a33ce4cb5b053a06c6e759bca1e`

## 交付范围

| 能力 | 验收结果 |
|---|---|
| Pydantic v2 契约 | PASS：case、evidence、visual-plan、run-state、Skill Registry |
| JSON Schema | PASS：四份 Draft 2020-12 Schema；真实 YAML 样本与负向输入校验 |
| 跨文件事实引用 | PASS：claim → source、visual → claim、visual → registered Skill |
| Source Index 一致性 | PASS：Evidence 路径与哈希对照审计索引 |
| Editorial Plan 模板 | PASS：init 自动生成完整策划结构 |
| Skill Registry | PASS：项目内置 Skill 与外部 Skill 分开登记 |
| 宿主可用性 | PASS：ChatGPT 已验证项记录 installed/connected；Codex / Claude Code 未知状态不推断 |
| Skill Router | PASS：任务类型、宿主状态和 prerequisites 联合判断 |
| Context Packer | PASS：六阶段裁剪、显式源文件选择、SHA-256 复核、体积限制 |
| Manual Agent Adapter | PASS：生成持久化任务包并嵌入项目内置 Skill；生成前强制校验工作区合同 |
| CLI | PASS：validate、context、task |

## 自动化验证

| 验证项 | Ubuntu | Windows |
|---|---|---|
| Python 3.12 依赖安装 | PASS | PASS |
| pytest | 45/45 PASS | 45/45 PASS |
| Ruff | PASS | PASS |
| JSON Schema 样本与嵌套配置校验 | PASS | PASS |
| 六种案例类型矩阵 | PASS | PASS |
| 六阶段 Context / Task Packet 矩阵 | PASS | PASS |
| 畸形 YAML / source-index 防御 | PASS | PASS |
| Skill Router 依赖阻塞测试 | PASS | PASS |
| Agent Task Packet 测试 | PASS | PASS |

CI：
- M2 基础 Python 矩阵：[49571854817](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49571854817)
- M2 基础资产审计：[49571854823](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49571854823)
- 合同边界加固 Python 矩阵：[49572318190](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49572318190)
- 合同边界加固资产审计：[49572318231](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49572318231)
- 六阶段验收矩阵 Python CI：[49572906803](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49572906803)
- 六阶段验收矩阵资产审计：[49572906812](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49572906812)

## M2 的关键边界

- Skill 安装与 MCP 工具连接分开记录。
- ChatGPT 中可用不代表 Codex 或 Claude Code 中可用。
- 未核验状态始终为 unknown / unverified。
- Context Packer 不自动把整个项目源码塞进 Agent 上下文。
- 外部资料必须先经过 audit，并以 SHA-256 校验防止使用过期内容。
- Manual Adapter 生成任务包，不负责自主调度外部 Agent。

## 合同边界加固

- 非 mapping YAML 不会触发未处理异常；验证器返回明确错误。
- source-index 的根节点、roots/files 数组、记录结构和 root 引用执行 fail-closed 校验。
- `fdecase task` 写入任务包前必须通过工作区与跨文件合同校验。
- SHA-256 格式约束同时由 Pydantic 和 JSON Schema 表达。
- 六种案例类型、六阶段上下文和六阶段 Agent Task Packet 均有回归测试。

## 结论

M2 的数据契约、内容策划模板、视觉规划契约、Skill 路由、阶段化上下文和 Manual Agent Task Packet 已通过跨平台自动化验收。可以进入 M3：数字出版引擎。
