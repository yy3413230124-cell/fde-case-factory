# Work 教学样板｜候选写作与视觉基准

## 来源与状态

- 来源仓库：`yy3413230124-cell/fde-case-portfolio`
- 来源分支：`work-teaching-benchmarks`
- 来源 Commit：`b53310434ca0d75461b51c1b79a12b9ff3ce1e66`
- 对应 Portfolio PR #4 为 Draft/Open；本包因此标记为 candidate，不是 Gold，也不是正式出版物。

## 两个样板

- `city/`：城市规划选址。可研究首屏产品呈现、业务冲突、逐图策划、几何反例、权重敏感性和读者练习。
- `factory/`：工厂三维产线。可研究同一设备/工单跨入口一致性、三维定位、状态交接、AI 辅助测试、权限矩阵和重试语义。
- `METHOD.md`：把可操作工程做成教学文章的方法。
- `pilot/`：陌生案例冷启动试验记录；明确保留未通过 G7、G8–G10 的限制。

## 重要限制

1. 两篇文章仍引用 `shots/` 与 `rendered/` 等未随该 GitHub 样板包同步的图片文件。因此它们是文本和结构参考，不是可直接阅读的完整图文出版物。
2. `pdf-page-*.jpg` 是从 PDF 原生渲染得到的压缩页面预览，不是浏览器原始截图，也不能替代原始证据。
3. `plates/*.svg` 是独立解释图；不能冒充真实产品截图。
4. 城市选址样板的策划文件记录了 P-13 生态/文保标签不一致的修订事项；使用前需同时阅读 `city/guide/figure-plan.md` 与 `city/proof/`。
5. 工厂样板记录 180 种组合、12 个边界样本以及 45 对 21 的简化规则对照；这是源项目记录，本次迁移没有重新执行 Node/Python/Chromium 验证。
6. 两篇文章包含明确的角色推演与合成教学数据，不代表真实客户访谈、生产部署或企业绩效。
7. 城市地图数据的 OSM/ODbL 许可说明位于 `city/kit/data/LICENSE.md`。其他源文件未提供统一的再分发许可；本次仅作仓库所有者授权的内部参考迁移。

## 使用建议

先读 `METHOD.md`，再分别读两份 `guide/editorial.md` 和 `guide/figure-plan.md`。从文章中学习项目叙事、读者问题与图文关系；从 proof 与 provenance 学习证据如何关联。不要直接复制其阶段流程或门禁为 Factory V1.0 规范，也不要将候选样板标为正式 Gold。

本包的全部文件来源、Git blob SHA、SHA-256、字节数、目标路径、迁移 Commit 与许可状态，统一记录在 `docs/audit/asset-manifest.json`。


## 来源完整性复核（已修正）

`city/provenance.json` 与 `factory/provenance.json` 中 34 条 `fileSha256` 声明，经完整 SHA-256 算法按原始字节复算后，34/34 与当前来源文件匹配。此前记录的 0/34 结论来自 SHA-256 实现缺少 round constants，属于审计工具错误，不是源文件损坏；修正后的实现已通过 `abc` 与 `The quick brown fox jumps over the lazy dog` 标准测试向量。原始 provenance 文件未修改。

全部 153 条迁移记录的源/目标 Git Blob SHA 与字节数一致，修正后的 SHA-256 均一致；79 条旧 Manifest 中的 SHA-256 元数据错误已更正。逐项证据见 `docs/audit/provenance-integrity-report.json`、`docs/audit/asset-sha256-audit.json` 和 `docs/audit/asset-manifest.json`。
