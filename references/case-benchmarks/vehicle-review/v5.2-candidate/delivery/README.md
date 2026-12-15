# 一笔 VIN 冲突办件如何走完补正和复核

**V5.2 · FDE 教学案例 · 独立评审版**

解压整个 ZIP 后，直接用浏览器打开根目录下的 case/index.html。阅读版使用本地图片，单独移动这个 HTML 会导致图片丢失。编辑源稿位于 case/case-study.md。

## 从哪里开始看

| 目的 | 从解压目录打开 |
|---|---|
| 看工作台、退回补正和审批流程 | case/index.html |
| 查业务要求如何落实为测试 | case/planning/requirements-traceability-matrix.md |
| 查 FDE 工作与工程证据的关系 | case/planning/fde-capability-evidence-matrix.md |
| 核对正文、图片与技术事实 | case/review/article-consistency-report.md |
| 查看桌面和手机长图 | evidence/article-render/run-48955174929/ |
| 开展独立评审 | case/review/INDEPENDENT_HUMAN_ARTICLE_REVIEW_TEMPLATE.md |
| 核对交付状态 | case/review/v5.2-final-gate-matrix.md 和 delivery/manifest.json |

本次示例使用合成办件数据。车辆照片用作车型参考，授权记录保留在 THIRD_PARTY_NOTICES.md。产品通过 PDF 文本层定位 VIN，无真实政务系统接入、客户访谈、身份认证、生产部署或业务收益数据。

## 本稿通过了哪些检查

G0 至 G8 已通过，共 **9/11**。修正 Markdown 后，[Run 48955174929](https://github.com/yy3413230124-cell/fde-vehicle-review/actions/runs/48955174929) 完成 25/25 项检查。桌面与手机阅读版的正文和 11 个图片文件均有哈希记录，其中 3 个为 SVG 机制图。该运行的旧 ZIP 存在门禁摘要滞后，仅作为问题追溯依据。

冻结稿的内容指纹在 delivery/article-evidence.json 中。reference 是通过 G8 的原始渲染，replay 是同一稿件的最新打包复跑。两次运行允许使用不同的浏览器版本，须分别通过截图哈希校验。清单只索引当前稿件，早期版本保留在 Git 历史。

**G9、G10 尚未签收，PR #5 保持草稿。** 请独立评审人在实际桌面和手机尺寸阅读完整文章，填写评审表并在 [PR #5](https://github.com/yy3413230124-cell/fde-vehicle-review/pull/5) 提交 Review。90.5 分是文章 AI 预审结果，93 分是产品 AI 视觉复核结果。两者均不能代签。正式交付仍需 G9 和已锁定的 Harness 正式校验，私有仓库 CI 读取权限待配置。项目管理员可为案例仓库配置 FDE_HARNESS_READ_TOKEN，将权限限定为对 fde-case-harness 的 Contents 只读访问。

## 构建记录

Run 48962637893 完成状态同步与产品复现。Run 48963229099 修正了视觉报告的文件类型，并把本次渲染与清单绑定。此前复核的哈希、测试结果及历史 SQLite 运行库位置见 case/review/v5.2-package-reproduction-report.md。下载时以 delivery/manifest.json 中的运行编号为准。

## 在本机核对候选包

从解压根目录使用 Python 3.12 执行以下命令。这项检查无需联网或安装第三方库。

~~~powershell
python -B tools/verify_article_delivery.py
~~~

独立复查产品和持久化的环境、范围及结果见 case/review/v5.2-package-reproduction-report.md。

## 在 Windows 本机启动原型

使用 Python 3.12，在解压根目录打开 PowerShell。首次安装依赖需要网络。若端口已占用，请改用空闲端口。

~~~powershell
Set-Location versions/v5.2-photo-candidate
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:FDE_DB_PATH = "$PWD\data\article-demo.sqlite3"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
~~~

打开 [本机工作台](http://127.0.0.1:8000/)，核对 VIN 末位 1 和 7 的差异，点击异常字段，查看登记证书原文。退回后提交补正，再复核并批准。再次练习时可停服后更换数据库文件名，保留之前的操作记录。

停止服务后，在同一目录运行回归测试和静态检查。JavaScript 语法检查需要 Node.js。

~~~powershell
.\.venv\Scripts\python.exe -m pip install "pytest>=8,<10" "httpx>=0.27,<1"
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider tests
node --check app/static/app.js
.\.venv\Scripts\python.exe -m compileall -q app scripts tests
~~~

本轮完整复跑使用 Linux。已有的 Windows 证据覆盖启动、健康接口、首页和车辆照片。
