# 整改记录（三维 CAD 标准件库）

- 日期：2026-12-16
- 工作副本：`D:/fde-case-harness/cases/cad`（原始 ZIP 未修改）
- 原始包 SHA-256：`cc604759eda85c6f65f6d5cfb6b2a98c97c56b54857004ce6e47845da3a74f77`（与 M5 报告一致，ZIP CRC PASS）

## 1. Windows 默认 GBK 编码导致产品/测试无法启动（已整改并复验）

- **发现**：在 Windows 中文区域直接执行 `python scripts/m5/cad_api_smoke.py`、`python tests/test_model.py` 时，`product/server.py` 读取 `seed.json` 使用默认 locale 编码，抛出 `UnicodeDecodeError: 'gbk' codec can't decode byte 0xbf in position 54`，产品无法启动。
- **修改前证据**：`artifacts/m5/cad/fixes/windows-encoding-before.log`（`cad_api_smoke.py` exit=1，服务尚未监听即退出）；对应测试文件同因 `read_text()` 未指定编码在默认 locale 下失败。
- **定位源码**：`product/server.py:28`、`tests/test_model.py:6`、`tests/version_receipt.py:8`、`tests/browser_replay.py:119`、`tests/native_fit_mobile.py:18`、`tests/reordered_response.py:42`。
- **修改**：为上述文本 I/O 显式设置 `encoding='utf-8'`；同步更新 `workflow/product-version.json` 中 `product/server.py` 哈希，并将 `product_revision` 标记为 `9e481ea320751bd7712968522659667e4f9c5f31-m5-windows-utf8`。补丁：`docs/qa/patches/CAD-M5-windows-utf8-fix.patch`（5,972 B，SHA-256 `349b2612bc4da425ddc9c577b95f480f24e50f234735f908fb58c48734ab829b`）。
- **修改后证据**：`artifacts/m5/cad/fixes/windows-encoding-after.log`（无需 `PYTHONUTF8` 环境变量，18/18 PASS）；`test-results/cad-api-smoke.json` 18/18 PASS；`test-results/test_model.log` 4/4 OK；`test-results/ai_counterexample.log` exit 0；`test-results/browser-replay-after-fix.log` 与 `browser-m5-2026-12-16-after-fix.json` 通过；`cad-browser-results.json` 23/23 PASS。

## 2. 持久化截图时序（已整改）

- **发现**：独立评审 V-05/B-03 指出 `14-persistence-catalog-restart.png` 曾在页面仍显示「正在核对」的瞬态截图。
- **修改**：`scripts/m5/cad_browser_regression.py` 在切换 BRG-231 后先等待 `#fit-result[data-status=fit]` 再截图；重新运行 `cad-browser-results.json` 23/23 PASS，`14-persistence-catalog-restart.png` 显示完整匹配结果。

## 3. 独立评审非阻断建议

三维 CAD 案例独立评审（`visual-review.md` / `business-review.md` / `article-review.md`）结论均为 PASS，剩余 V-01～V-06、B-01～B-06、A-01～A-08 为轻微/非阻断建议（如预筛面板留白、半剖视角、移动端演练标签、application.log 客户端断开 traceback、README 中「Windows 未验证」历史表述、文章插图仍为 v1 历史截图等）。本轮保持历史文章素材不被改写，列为后续优化项，不影响签收。
