# V5.2 案例素材与证据来源

本目录包含三张可编辑 SVG 技术图、九个指向 V5.2 原始 Chromium PNG 的 Git 符号链接，以及两张由 V5.2 原图裁切得到的局部放大图。完整截图不复制、不重编码、不手工重绘；符号链接指向同一份原始证据，避免第二份截图和哈希漂移。

## 原始浏览器截图

| 案例内路径 | 原始证据路径 | SHA-256 | 用途 |
|---|---|---|---|
| screenshots/01-desktop-1600-case.png | evidence/v5.2-photo-candidate/run-48837118890/01-desktop-1600-case.png | 3210453ee17f8497ba9af095af9ec5c8a9eec469424decc7b773c6d8028e2742 | 主工作台 |
| screenshots/03-mobile-390-case.png | evidence/v5.2-photo-candidate/run-48837118890/03-mobile-390-case.png | 74e91e644d7e595e768ea14b99778139ccf021b0bcf4da286470be8d40a8486b | 手机布局 |
| screenshots/04-mobile-pdf-200-panned.png | evidence/v5.2-photo-candidate/run-48837118890/04-mobile-pdf-200-panned.png | 0fb3711216ac4f55042a34143071851f609a508b13321d1592b612891a209eb3 | 手机 PDF 放大和平移 |
| screenshots/07-vin-located.png | evidence/v5.2-photo-candidate/run-48837118890/07-vin-located.png | 6f0491a2f006ff83f1bd264f148d8215b325f81879ba5253de9fe257d8bf16c7 | VIN 来源定位 |
| screenshots/09-returned.png | evidence/v5.2-photo-candidate/run-48837118890/09-returned.png | 80d874291ae7100def46e51e7418ea9af4a427a93e4666eaefd5ff6a3fda9dbf | 退回补正 |
| screenshots/11-resubmitted.png | evidence/v5.2-photo-candidate/run-48837118890/11-resubmitted.png | a0f8df97f5da85ffd72563341ec911c636eeb7e55527ec727e64567fed6a0c9e | 补正提交 |
| screenshots/12-rechecked.png | evidence/v5.2-photo-candidate/run-48837118890/12-rechecked.png | 202822c14f73b224ed52311cca76f0f2bc5d33973499da80c3d9fa862c08f52a | 一致性复核 |
| screenshots/13-approved.png | evidence/v5.2-photo-candidate/run-48837118890/13-approved.png | dbc75dd455dd93e138bc8507f244f47f2bd19d071cc66c5032be21bd7a3ea320 | 审核通过 |
| screenshots/14-audit-log-newest.png | evidence/v5.2-photo-candidate/run-48837118890/14-audit-log-newest.png | 93765efab3a210b784e2241520a7d337efc22f97a1524dda680f0b9d5ce388a9 | 操作记录 |

手机原文定位图直接引用 `evidence/v5.2-photo-candidate/run-48837118890/05b-mobile-vin-located.png`。本稿的 11 个图片引用及哈希均登记在 `delivery/article-evidence.json`。车型照片的许可记录见根目录 `THIRD_PARTY_NOTICES.md`。

## SVG 技术图

- 01-review-workflow.svg：依据 V5.2 app/main.py 的实际状态转换与审批条件绘制。
- 02-vin-source-location.svg：依据 V5.2 app/materials.py、app/main.py 和 app/static/app.js 的 PDF 生成、文本定位与前端聚焦实现绘制。
- 03-system-architecture.svg：依据 V5.2 FastAPI、PyMuPDF 和 SQLite 代码结构绘制。

三张 SVG 均为可编辑矢量源文件，用于解释系统机制，不冒充真实产品截图或运行证据。相关核心业务文件在 V5.1 G9 与 V5.2 候选之间经过 Git blob 比对，app/main.py、app/materials.py、app/static/app.js 的 blob SHA 完全一致；当前案例的来源登记统一使用 V5.2 路径。

## 唯一产品版本绑定

- 产品源码目录：versions/v5.2-photo-candidate/
- 产品源码提交：d8263164d82a19a9fe48beab7ca566731dc615f1
- 产品源码指纹：fe708788630d9b3bb2da33764f880a6dea8f6ab24f278580dd6a8fec8c410fd0
- 浏览器证据：evidence/v5.2-photo-candidate/run-48837118890/
- 浏览器清单：evidence/v5.2-photo-candidate/run-48837118890/manifest.json
- 独立 AI 视觉复核：case/review/v5.2-independent-visual-review.md（93/100 PASS）

## 局部放大图溯源

两张局部图来自 V5.2 原始截图 07-vin-located.png。当前 crop-manifest.json 已登记 V5.2 路径和原图 SHA-256；原图 SHA-256 为 6f0491a2f006ff83f1bd264f148d8215b325f81879ba5253de9fe257d8bf16c7，DPR 为 3。生成脚本 tools/generate_article_detail_crops.py 已锁定同一 V5.2 原图；文章渲染工作流会重新生成裁切图，并验证原图与派生图哈希。

| 派生文件 | 原始证据 | CSS 裁切框 | 像素裁切框 | SHA-256 |
|---|---|---|---|---|
| screenshots/detail-vin-compare.png | 07-vin-located.png | [250, 590, 900, 810] | [750, 1770, 2700, 2430] | 9a1c63c768b2a271b1872c9138250fe044afc6b2931d2112b2edbd06ee9bb853 |
| screenshots/detail-registration-vin.png | 07-vin-located.png | [920, 450, 1580, 690] | [2760, 1350, 4740, 2070] | 53e68c2b53b3e8f4baa6472b9f57d7dcbfdd132c53bd0265ce4f15e655c325d0 |

精确裁切清单为 screenshots/crop-manifest.json。原始 Chromium PNG 保持不变，文章同时保留完整截图和局部放大。

## 阅读版渲染证据

历史阅读版渲染 Run 48830174810 仅代表此前文章草稿的自动化完整性检查，不是本次 FDE 角色版文章的最终验收。修订后的文章已在 Run 48955174929 完成桌面和手机 Chromium 检查，25/25 通过。自动渲染 PASS 只代表资源加载和布局完整，不等于独立视觉或编辑质量签收。

## Windows 阅读与便携交付

九张完整原始截图在 Git 中以符号链接指向 evidence/v5.2-photo-candidate/run-48837118890/，避免仓库中出现第二份原始证据。部分 Windows Git 配置不会在工作树中还原符号链接。Windows 用户应下载本分支最新 GitHub Actions 生成的 vehicle-review-case-package 交付 ZIP；打包流程会将符号链接解引用为普通 PNG，并在上传前检查包内不再包含符号链接。不要把 GitHub 自动生成的 Source code ZIP 当作已验证的便携阅读包。
