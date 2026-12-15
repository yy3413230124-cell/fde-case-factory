# 旧 Harness Skills 与外部来源目录

本目录保留旧 `fde-case-harness` 的 21 个本地 Skills、注册表、外部 Skill 来源清单和使用说明，供新 Factory 进行能力复用审计。

## 来源

- 仓库：`yy3413230124-cell/fde-case-harness`
- 分支：`main`
- 来源 Commit：`107f47ece694fbdfbf925c4898046b2bbb89bd43`

## 重要边界

- 这 21 个 Skill 是旧 Harness 的历史能力资产，不是新 Factory 的活动 Skill 注册表。
- 原文件中的 `case/`、`.harness/`、`evidence/`、`delivery/` 等路径属于旧工作区合同；不能直接复制为新 Workspace 路径。
- 注册表依赖关系和 P0/P1 是旧 Harness 的规划元数据；不得在新系统中直接等同于六阶段或质量严重等级。
- 部分 Skill 引用旧 ProjectBrief、EvidenceRecord、DeliveryManifest、G0–G10 和旧 Rubric；需逐项映射新 V1.0 合同。
- 外部 Skill 目录记录的是已核验来源，不代表安装到了 Codex 或其他 Agent Host。
- 本目录按原文保存；新系统需要的 Skill 必须经过职责去重、输入输出合同映射、Host 能力检查、版本和许可核验及独立测试后再激活。

## 能力分组（不是六阶段映射）

1. 主题、研究与需求：topic-intake、research、requirement-analysis。
2. 方案与产品实现：solution-design、ui-ux-design、prototype-development。
3. 测试与运行证据：functional-testing、browser-validation、evidence-management。
4. 视觉与专业图形：visual-art-direction、composition-layout、diagram-production、icon-asset-curation、domain-visualization、visual-iteration、high-resolution-render、visual-qa。
5. 文章、审查与交付：case-writing、quality-review、delivery-packaging。
6. 横切资产管理：asset-provenance。

## 审计要点

- `registry.yaml` 登记 21 个本地 Skill，其中 19 个 P0、2 个 P1（旧注册表优先级）。
- `external-sources.yaml` 登记 15 个外部 Skill 来源；状态主要是 VERIFIED_SOURCE_NOT_INSTALLED 或 HOST_DEPENDENT。
- `codex-visual-skills-runbook.md` 声称 20 个本地 Skill，和注册表 21 个不一致，属于历史文档计数漂移。
- 本目录不包含任何自动安装、自动加载或自动执行授权。

所有文件来源和 SHA-256 见 `docs/audit/asset-manifest.json`。
