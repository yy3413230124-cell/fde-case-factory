# 复现 V5.1 R2 第二阶段验收

## 源码与证据

原 ZIP 的 checksum、115 项文件清单和版本身份核验结果在 [provenance](provenance/) 中。代码提交中的 `versions/v5.1/` 含经核验的 54 项源码、测试、脚本和案例文档。从 Git 根目录执行 `sha256sum -c evidence/v5.1-r2/provenance/selected-source.sha256` 可检查其字节一致性。完整原 ZIP 和历史截图随原始归档留存。Git 中的候选清单保留归档原文，引用的历史截图可在原 ZIP 中核验。

## 运行环境

- 本轮环境使用 WSL2、Ubuntu 24.04 x86-64、Python 3.12.3、Node v26.14.0、Playwright 1.66.0 和 Chromium Headless Shell 160.0.8195.19。
- [复验依赖](tests/requirements-acceptance.lock.txt)记录完整 Python 包版本。原 WSL 依赖快照和下载的 wheel SHA-256 分开保留。Pillow 12.1.1 补足测试导入的 `PIL`，本轮应用字节与 R2 清单一致。
- 浏览器运行需要能使用本地回环网络的环境。WSL 的中文字体和 Chromium 动态库见 [系统包清单](tests/browser-runtime-debs.sha256)。可在隔离环境安装这些包，也可将 Ubuntu 包解压至测试目录，经 `LD_LIBRARY_PATH` 和 `FONTCONFIG_FILE` 传给浏览器。原始证据使用 Noto Sans CJK SC。

## 命令

在交付分支的 Git 根目录执行。使用新的输出路径保留每次执行的记录。

```bash
fde_run_dir=$(mktemp -d)
python3 -m venv "$fde_run_dir/venv"
"$fde_run_dir/venv/bin/python" -m pip install -r evidence/v5.1-r2/tests/requirements-acceptance.lock.txt
"$fde_run_dir/venv/bin/python" -m pip check
export PLAYWRIGHT_BROWSERS_PATH="$fde_run_dir/chromium"
"$fde_run_dir/venv/bin/python" -m playwright install --only-shell chromium
sha256sum -c evidence/v5.1-r2/provenance/selected-source.sha256

(
  cd versions/v5.1
  PYTHONDONTWRITEBYTECODE=1 "$fde_run_dir/venv/bin/python" -m pytest -q -p no:cacheprovider tests --junitxml="$fde_run_dir/pytest.xml"
  node --check app/static/app.js
  PYTHONPYCACHEPREFIX="$fde_run_dir/pycache" "$fde_run_dir/venv/bin/python" -m compileall -q app scripts tests
  bash -n scripts/publish_private_repo.sh
)
"$fde_run_dir/venv/bin/python" -B evidence/v5.1-r2/tools/verify_browser.py \
  --source versions/v5.1 --out "$fde_run_dir/direct-browser"
```

浏览器脚本在回环地址启动真实 FastAPI 和新建 SQLite，使用 Playwright 的页面操作、HTTP 响应和下载事件核对产品行为。运行结束会关闭服务，并保存原始 PNG、浏览器与应用日志、两份合成 PDF、SQLite/API 核对结果和 Manifest。Manifest 的相对路径以该次运行目录为根。每次运行的时间、端口和 PDF 文件哈希可能变化，应校验对应运行自己的清单。

应用发布门禁在 G9 独立签收后评估。原门禁代码读取 `versions/v5.1/evidence/browser/v5-1/manifest.json` 和 `versions/v5.1/case/review/g9-signoff.json`。它将截图路径按应用根目录解析。完成签收后，在新的隔离副本将本次的直连证据复制到门禁目录，并从原清单生成路径适配后的门禁输入。签收需要绑定同一源码指纹和独立视觉 QA 文件的 SHA-256。保留本轮原始 Manifest 供核验。
