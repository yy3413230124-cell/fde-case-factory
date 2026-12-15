# Greenfield Run CLI V0.1 — Codex 使用手册

> 状态：首个最小可执行纵向切片；需要经 GitHub Actions 和实际运行验证。
> 范围：新主题 → 结构化 ProjectBrief → 20 任务 DAG（含文章策划） → 文件化 WorkflowRun → 依赖控制 → 断点恢复。
> 不包含：调用 LLM 自动设计、自动执行所有 Skills、自动浏览器截图或自动通过视觉 QA。

## 1. 安装依赖

在 WSL Ubuntu 中先同步 Harness：

~~~bash
cd /mnt/d/fde-case-harness
git pull origin main
python -m pip install -r requirements-dev.txt
~~~

## 2. 从零初始化案例

示例以全新新能源车辆审核项目为主题（不恢复任何旧案例源码）。

~~~bash
python scripts/harness_cli.py init \
  --workspace /mnt/d/fde-workspaces/vehicle-review-new \
  --project-id vehicle-review-greenfield \
  --topic "高端新能源轿车材料审核工作台" \
  --goal "实现 VIN 异常定位、材料联动、审核退回补正的高保真可交互原型" \
  --agent-host codex-cli
~~~

该命令在工作区创建：
- \`AGENTS.md\` 等案例工作区指导文件；
- \`.harness/active-run.json\`；
- \`.harness/runs/<run-id>/project-brief.json\`；
- \`.harness/runs/<run-id>/workflow-run.json\`；
- \`.harness/runs/<run-id>/events.jsonl\`。

初始只有 \`intake\` 可执行，其他任务全部处于 PENDING。**创建运行计划不代表执行了任一 Skill，也不代表已通过质量门禁。**

## 3. 查看待执行任务

~~~bash
python scripts/harness_cli.py status \
  --workspace /mnt/d/fde-workspaces/vehicle-review-new
~~~

输出包含当前 READY 任务及应读取的 \`skills/<name>/SKILL.md\`。主 Agent 必须读取这个 Skill，执行具体工作并留存实际产物。

## 4. 进入任务

~~~bash
python scripts/harness_cli.py start \
  --workspace /mnt/d/fde-workspaces/vehicle-review-new \
  --task intake
~~~

不满足依赖时，CLI 会拒绝启动；V0.1 使用单主 Agent 串行写入，避免共享状态冲突。

## 5. 完成任务：必须有实际产物、证据和门禁

主 Agent 完成当前 Skill 后，需将产物和检查记录写入项目工作区。

例如 Intake 任务已生成项目简报，必须补足 G0 的真实验证记录：

~~~text
.harness/runs/<run-id>/project-brief.json
evidence/G0.json
~~~

\`evidence/G0.json\` 必须符合 \`schemas/gate-result.schema.json\`，包含 G0 的全部规定检查项，各项为 PASS 且有可定位的证据引用。比如将证据引用设为相对工作区路径 \`.harness/runs/<run-id>/project-brief.json\`。

然后记录完成：

~~~bash
python scripts/harness_cli.py finish \
  --workspace /mnt/d/fde-workspaces/vehicle-review-new \
  --task intake \
  --artifact ".harness/runs/<run-id>/project-brief.json" \
  --evidence ".harness/runs/<run-id>/project-brief.json" \
  --gate-report "evidence/G0.json" \
  --summary "已执行并核实 ProjectBrief 与阻塞检查"
~~~

CLI 核验文件真实存在、路径没有越界、GateReport Schema 正确、检查项完整、证据引用一致。**它无法凭文件本身证明业务判断和视觉审美成立；Agent 必须实际执行专业 Skill，后续仍要独立验收。**

## 6. 中断恢复

若 Codex 会话中途退出：

~~~bash
python scripts/harness_cli.py status \
  --workspace /mnt/d/fde-workspaces/vehicle-review-new
~~~

运行中的任务不会自动被标记完成。先检查进程、当前文件和可能的外部副作用；确认重试不会重复执行危险写入后：

~~~bash
python scripts/harness_cli.py resume \
  --workspace /mnt/d/fde-workspaces/vehicle-review-new \
  --confirm-no-side-effects
~~~

只有用户/Agent 实际检查过并确认安全，才能使用 \`--confirm-no-side-effects\`。历史结果不得复用为当前版本证据。

## 7. 自动化测试

~~~bash
python scripts/validate_contracts.py
python scripts/validate_harness_config.py
python -m unittest discover -s tests -p 'test_harness_cli.py' -v
~~~

这些测试证明文件契约、任务依赖和安全状态操作生效，**不代表已完成任何业务案例、视觉迭代或浏览器 E2E**。

## 8. 视觉工作流

生产计划自动包含：
- visual-art-direction；
- composition-layout；
- ui-ux-design；
- prototype-development；
- browser-validation（V0 初版）；
- icon-asset-curation；
- visual-iteration；
- high-resolution-render；
- visual-qa。

真实制作必须先完成 V0，再查看画面、找图标或创作 SVG、优化源代码、重新渲染 V1/V2，再做最终尺寸的视觉验收。

最终所有展示图**零附加标注**，业务 UI 自身的正常文字保留。

## 9. 版本边界与下一阶段

V0.1 仅负责生成可追踪的运行计划、保存状态、推进经过记录的任务和安全恢复。它不是完整自动调度器，任务和门禁不能自动推断已通过。

下一阶段将把 Skills 调用适配、更多确定性 Gate Validator、浏览器证据采集和 Visual QA 的实际结果接入运行状态，而不只接受 Agent 提供的门禁报告。
