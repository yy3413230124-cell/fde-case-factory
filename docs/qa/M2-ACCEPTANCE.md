# M2 策划和视觉任务管理｜独立验收记录

- 验收日期：2026-12-15
- 设计依据：`docs/product/FDE_CASE_FACTORY_PRD_V1.0.md`
- 验收结论：PASS
- 最终合并 Commit：`2f0186b1ac8b560dd328b40d067204db1c724e52`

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
| Manual Agent Adapter | PASS：生成持久化任务包并嵌入项目内置 Skill |
| CLI | PASS：validate、context、task |

## 自动化验证

| 验证项 | Ubuntu | Windows |
|---|---|---|
| Python 3.12 依赖安装 | PASS | PASS |
| pytest | 39/39 PASS | 39/39 PASS |
| Ruff | PASS | PASS |
| JSON Schema 样本校验 | PASS | PASS |
| Skill Router 依赖阻塞测试 | PASS | PASS |
| Agent Task Packet 测试 | PASS | PASS |

CI：
- Python 矩阵：[49571854817](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49571854817)
- 资产审计与全量测试：[49571854823](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49571854823)

## M2 的关键边界

- Skill 安装与 MCP 工具连接分开记录。
- ChatGPT 中可用不代表 Codex 或 Claude Code 中可用。
- 未核验状态始终为 unknown / unverified。
- Context Packer 不自动把整个项目源码塞进 Agent 上下文。
- 外部资料必须先经过 audit，并以 SHA-256 校验防止使用过期内容。
- Manual Adapter 生成任务包，不负责自主调度外部 Agent。

## 结论

M2 的数据契约、内容策划模板、视觉规划契约、Skill 路由、阶段化上下文和 Manual Agent Task Packet 已通过跨平台自动化验收。可以进入 M3：数字出版引擎。
