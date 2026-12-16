# 最终验收结论（三维 CAD 标准件库）

- 验收日期：2026-12-16
- 源码提交：`645bc25706b7f51f125de012f78b588ca1c484d7`（feat/m5-historical-case-regression-2026-12-16）+ 本轮整改提交
- 环境：Windows 11 10.0.26300；Python 3.12.10；Node v22.16.0；Playwright Python 1.66.0；Headless Chromium 160.0.8195.19（真实 Chromium）
- 输入：`三维CAD标准件库-FDE工程与验证候选.zip`，SHA-256 `cc604759eda85c6f65f6d5cfb6b2a98c97c56b54857004ce6e47845da3a74f77`（ZIP CRC PASS，139 条目 / 8,657,241 B）
- 独立评审：与原型/文章作者无关的独立评审员，实际读取全部真实 Chromium 截图与源码/日志，结论见 `visual-review.md`、`business-review.md`、`article-review.md`

## 门禁结果

| 门禁 | 结果 | 证据 |
|---|---|---|
| 原始算法测试 | PASS | `test-results/test_model.log`（4/4 OK）；`test-results/ai_counterexample.log`（48/47/46/空值边界，exit 0） |
| API 测试 | PASS | `test-results/cad-api-smoke.json` 18/18 PASS（含 46 冲突 422 不写快照、47 锁定、CSV、角色 403、管理员草稿/发布、SQLite 重启持久化） |
| 产品启动 | PASS | `application.log`；`cad-browser-results.json` base_url 健康检查；Windows 默认编码修复后无需 PYTHONUTF8 即可启动 |
| Chromium 真实交互 | PASS | `cad-browser-results.json` 23/23 PASS；case `browser_replay.py` 复跑 PASS（13 截图、390 视口、半剖/旋转/发布流程） |
| 数据持久化 | PASS | 服务重启后 H-001 交接快照与 BRG-231 发布目录保留：`13-persistence-handoff-restart.png`、`14-persistence-catalog-restart.png` |
| 浏览器错误检查 | PASS | `console.log` 仅 4 条 SwiftShader GL 性能 warning；`network-errors.log` 为空数组；无 pageerror/console error/外部请求 |
| 截图证据 | 完整 | `browser-screenshots/01-14_*.png`（首页、目录、规格选择、47 边界、46 冲突、空值、CSV、权限、持久化）与 `browser-screenshots/replay-after-fix/`（含 390 移动视口、半剖、草稿/发布） |
| 视觉评审 | PASS | `visual-review.md`：真实 Three.js WebGL 参数化渲染（BRG-200 20/47/14、BRG-201 25/52/15、BRG-231 20/44/12），布局/配色/层级专业统一，无伪造界面 |
| 业务评审 | PASS | `business-review.md`：10 项交互逐项核对通过，页面显示与后端/DB 一致，无假按钮，边界与权限符合业务规则 |
| 教学文章评审 | PASS | `article-review.md`：以真实项目为主线，业务问题/需求调研/FDE 能力/技术决策完整，图文与数据一致，无内部制作过程暴露或虚构制造能力 |
| 整改复验 | PASS | `fixes.md`：Windows GBK 启动缺陷已修复并复验（before/after 日志、CAD-M5-windows-utf8-fix.patch）；持久化截图时序已修正 |

## 最终结论

**PASS（可签收）**

边界说明：教学规格仅 3 个历史规格（加本轮演练发布 BRG-231），三维网格为参数化教学网格，不是 STEP 或可制造实体；角色为本地演练切换，不是真实身份鉴权；不连接生产数据库、采购系统或真实制造数据。
