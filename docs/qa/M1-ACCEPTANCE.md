# M1 Workspace 与 CLI｜独立验收记录

- 验收日期：2026-12-15
- 设计依据：`docs/product/FDE_CASE_FACTORY_PRD_V1.0.md`
- 验收结论：PASS
- 最终合并 Commit：`ccb84b997d79c3f2e18fb0dc53d4fd7e36c45ef4`

## 交付范围

| 能力 | 验收结果 |
|---|---|
| `fdecase init` | PASS：创建工作区、六个核心文件、六阶段 run-state、source-index 和标准资产目录 |
| `fdecase audit` | PASS：只读扫描、SHA-256、外部资料根目录、扫描期间变更检测、source-index 持久化 |
| `fdecase status` | PASS：读取 YAML 状态并提供 JSON 输出 |
| `fdecase resume` | PASS：独立进程恢复当前阶段、检查点和 next_action，不擅自推进阶段 |
| 工作区锁 | PASS：单写者互斥、活进程锁保护、异常退出陈旧锁恢复 |
| 原子写入 | PASS：使用同目录临时文件和原子替换 |
| 状态校验 | PASS：版本、case_id、六阶段顺序、current_stage、next_action、blocked、checkpoint |
| 原始资料保护 | PASS：外部资料只读；符号链接不跟随；拒绝将包含工作区本身的目录作为资料根 |
| Windows CLI 编码 | PASS：UTF-8 输出与 JSON 跨进程读取 |

## 自动化验证

| 验证项 | Ubuntu | Windows |
|---|---|---|
| Python 3.12 依赖安装 | PASS | PASS |
| pytest | 23/23 PASS | 23/23 PASS |
| Ruff | PASS | PASS |
| CLI 独立进程端到端 | PASS | PASS |
| 真实进程终止与陈旧锁恢复 | PASS | PASS |

最终 CI：
- Python 矩阵工作流：[49567321979](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49567321979)
- 资产审计与全量测试：[49567321959](https://github.com/yy3413230124-cell/fde-case-factory/actions/runs/49567321959)

## 端到端路径

1. 新进程执行 `fdecase init` 创建工作区。
2. 将真实文件写入 `source/`。
3. 新进程执行 `fdecase audit`，生成 SHA-256 source-index 并写入 checkpoint revision。
4. 新进程执行 `fdecase status --json` 读取持久化状态。
5. 新进程执行 `fdecase resume --json` 恢复下一步动作。
6. 对比磁盘中的 source-index、checkpoint revision、case_id 和 next_action。

## 中断恢复路径

1. 子进程获取工作区锁并持有。
2. 测试强制终止该子进程，模拟异常中断。
3. 新进程检查锁文件的主机与 PID。
4. 确认原进程已经退出后清理陈旧锁。
5. 新进程成功获取锁并继续执行。

## 不在 M1 验收范围

- case/evidence/visual-plan 的完整 JSON Schema 与 Pydantic 模型。
- editorial-plan 模板和内容策划任务。
- Skill Registry、Context Packer、Agent Task Packet。
- HTML/PDF 出版、浏览器 QA、PDF QA。
- M5 历史案例回归与 M6 完整生产验证。

以上能力按 V1.0 计划分别进入 M2–M6，不因 M1 通过而提前宣称完成。

## 结论

M1 的 Workspace、资料审计、状态读取与恢复 CLI 已完成跨平台自动化验收。可以进入 M2：策划和视觉任务管理。
