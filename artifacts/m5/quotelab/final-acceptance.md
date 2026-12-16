# 最终验收结论（QUOTELAB 非标制造智能报价）

- 验收日期：2026-12-16
- 源码提交：`645bc25706b7f51f125de012f78b588ca1c484d7`（feat/m5-historical-case-regression-2026-12-16）+ 本轮整改提交
- 环境：Windows 11 10.0.26300；Python 3.12.10；Node v22.16.0；Playwright Python 1.66.0；Headless Chromium 160.0.8195.19（真实 Chromium）
- 输入：`非标制造智能报价-工程与验证.zip`，SHA-256 `1e2d895c1d702862ca29b6a4c69fdb41f6a5f2c1801c693b78cd1fa3571bec1e`（ZIP CRC PASS，66 条目 / 4,835,424 B）
- 补丁顺序：`QUOTELAB-M5-packaging-fix.patch` → `QUOTELAB-M5-claims-correction.patch` → `QUOTELAB-M5-review-remediation.patch`，在原始 ZIP 全新解压副本逐份 `--check` + `apply` 通过
- 独立评审：两轮独立评审（整改前 FAIL 记录保留于 `reviews-before-remediation/`；整改后最终 `visual-review.md` / `business-review.md` / `article-review.md` 均为 PASS）

## 门禁结果

| 门禁 | 结果 | 证据 |
|---|---|---|
| 原始算法测试 | PASS | `test-results/pytest-algorithm.log`（6 passed）；`test-results/benchmark.log`：MAPE 58.4% / 13.2% / 13.9% / 9.9% / 9.2%，字段送审代理指标 16.7%（明确限定非工时/工作量/时延） |
| API 测试 | PASS | `test-results/pytest-api-review.log`（9 passed）；`test-results/quotelab-http.json`（12/12 PASS：报价、复核、派生询价、规则快照、候选不自动启用、资源入口） |
| 产品启动 | PASS | `application.log`；`quotelab-browser-results.json` 30/30 PASS；`verification/quote_browser.py` 复跑 PASS（11 项，浏览器 160.0.8195.19） |
| Chromium 真实交互 | PASS | `quotelab-browser-results.json` 30/30 PASS：询价浏览/载入、报价计算、低置信字段、人工复核（回流默认关、人工价不预填）、档案、训练候选 81 条且未启用、评测 active 9.16 vs 候选 9.91、重启持久化、离线阅读器 |
| 数据持久化 | PASS | `database/quotelab-m5-browser.db`；服务重启后 2 份报价、1 条训练样本、候选/评测记录保留；`12-persistence-after-restart.png` |
| 浏览器错误检查 | PASS | `console.log` 为空；`network-errors.log` 为空；桌面/移动/离线阅读器无 pageerror、无外部请求 |
| 截图证据 | 完整 | `browser-screenshots/01-13_*.png`（首页、询价列表/详情、成本计算、报价结果、低置信复核队列、复核弹窗/完成、档案、校准实验、评测、重启持久化、离线阅读器）；`scripted-run/`（quote-01..04 + reader）；`docs-article/01..08_*.png` |
| 视觉评审 | PASS | 最终 `visual-review.md`：商业软件质感，布局/字体/间距/颜色统一，无伪造界面；历史/候选指标显示已修正为生效 CAL-BASE-001 |
| 业务评审 | PASS | 最终 `business-review.md`：11 项交互与口径核对通过；阻断 B-01（候选误标为当前生效）已根因修复并新增 4 项断言；无失实收益表述 |
| 教学文章评审 | PASS | 最终 `article-review.md`：重建阅读版与 docs 文章一致，docs 14 图 HTTP 200、无 10.26%/reports//Codex/路由桥接；reader/case-study.md 3 张 GFM 表可读；docs 截图与正文数据一致（81=80+1、9.91 vs 9.16） |
| 整改复验 | PASS | `fixes.md`：补丁可应用性、Windows UTF-8、B-01、C-01/C-06、C-02 全部整改并复验；`reviews-before-remediation/` 保留整改前 FAIL 评审 |

## 最终结论

**PASS（可签收）**

边界说明：所有询价、材料、工艺、价格、复核记录均为合成或教学数据；模型 MAPE 是固定种子合成留出集相对指标，不代表真实客户报价准确率；16.7% 仅为字段级送审占比代理，不是人工工时或响应时延收益；无真实图纸 OCR、ERP/CRM/生产审批或身份认证接入；A-03 手写 JSON 复核字段等 P3 建议已记录为非阻断后续优化。
