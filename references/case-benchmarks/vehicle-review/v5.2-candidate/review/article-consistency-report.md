# V5.2 FDE 教学文章事实与证据核对

**主文章：** case/case-study.md  
**HTML 阅读版：** case/index.html  
**产品源码提交：** d8263164d82a19a9fe48beab7ca566731dc615f1  
**产品源码指纹：** fe708788630d9b3bb2da33764f880a6dea8f6ab24f278580dd6a8fec8c410fd0  
**产品运行证据：** evidence/v5.2-photo-candidate/run-48837118890/  
**G10 持久化证据：** evidence/v5.2-photo-candidate/g10-run-48837118890/run-report.json

## 1. 关键主张核验

| 文章主张 | 实现或证据 | 核验边界 |
|---|---|---|
| 示例办件的两个 VIN 分别为 LVRH6P9Y6R0008421 和 LVRH6P9Y6R0008427 | app/main.py 初始办件初始化 | 合成教学数据，不是真实车辆资料 |
| 系统展示四类材料并计算 VIN 异常 | case_json() | 材料清单在响应中组装，没有独立材料元数据表 |
| 登记证书由当前办件数据动态生成 | app/materials.py::build_material_pdf() | 合成教学 PDF，不是官方证件或用户上传原件 |
| PDF 下载与页面预览是两个不同接口 | app/main.py 的 PDF 下载和 preview 路由 | 下载接口返回 PDF；预览接口返回同一 PDF 渲染得到的 PNG 与定位边界，不是原生 PDF.js 阅读器 |
| VIN 定位来自 PDF 文本层搜索 | app/materials.py::render_pdf_page() 使用 PyMuPDF search_for() | 当前输入是结构化文本；没有 OCR 或模型抽取 |
| 前端按页面图和阅读容器实际尺寸定位 | app/static/app.js::focusPdfVin() | 手机端放大到 200%；定位的是 PNG 页面预览图 |
| 业务流程包含退回、补正、复核和批准 | app/main.py 对应业务路由 | 单办件演示状态机，不是完整政务审批系统 |
| 只有 ready 且两个 VIN 相等才能批准 | approve() 条件 UPDATE 与 rowcount 检查 | 保护业务状态和字段一致性；不等同于账号权限控制 |
| 状态更新和审计事件在同一事务中提交或回滚 | session()、record() 和各业务路由 | 当前 SQLite 单机事务范围 |
| 审计事件包含动作、演示角色标签、说明和时间 | audit_events 表结构 | 不保存完整前后数据快照；actor 不是经身份认证的真实用户身份 |
| 并发批准最多成功一次 | tests/test_g9_regressions.py::test_concurrent_approval_commits_exactly_one_audit_event | 当前 SQLite / 测试线程场景，不推断多主机并发能力 |
| 自动化回归测试 24 项通过 | V5.2 Run 48837118890 的 pytest.log | 有 1 条 Starlette TestClient / httpx 依赖弃用警告 |
| 原型 Chromium 采集 18 张原始截图 | V5.2 Run 48837118890/manifest.json | 覆盖 1600、1280、900、390 CSS px，不代表所有设备 |
| Windows 启动和关键资源可用 | windows-smoke-report.json | Python 3.12.10；首页、健康检查和车辆图片资源 HTTP 200；不是完整 Windows E2E |
| G10 跨进程持久化 13 项检查通过 | g10-run-48837118890/run-report.json | 同一 SQLite 文件在两个 Uvicorn 进程间持久化；不代表多主机高可用或灾备 |

## 2. 文章明确披露的实现边界

1. 办件、车辆、人员和材料均为合成教学数据；场景分析是结构化推演，没有真实用户访谈或现场观察。
2. 没有官方车管所/公安车辆登记系统集成，也没有真实申请人门户。
3. 没有真实登录、身份认证或组织级 RBAC；审计 actor 是演示角色标签。
4. 审计事件没有保存完整的前后数据快照。
5. 没有 OCR、视觉模型、LLM 或 Agent 文档抽取和自动审批。
6. 没有生产部署、真实用户采用、量化效率收益或成本收益证据。
7. Windows 证据是启动和静态资源 smoke；G10 证据只覆盖测试 Linux 环境下的同文件跨进程持久化。

## 3. 读者配图核验

- 正文使用 11 个真实图片元素，其中 8 个为 V5.2 Chromium 产品截图/局部图，3 个为基于实际实现绘制的可编辑 SVG 机制图。
- 产品截图来自 V5.2 Run 48837118890，没有使用生图模型伪造产品界面。
- VIN 局部放大图由原始 07-vin-located.png 按坐标裁切；源图哈希、裁切坐标和派生图哈希登记在 case/assets/screenshots/crop-manifest.json。
- SVG 仅用于解释状态机、PDF 原文定位和系统结构，不冒充运行截图。
- 读者正文不放图号、图注、图片来源或版权说明；素材授权与来源保留在内部资产登记。

## 4. 本轮编辑修正

- 移除读者正文中的 C1–C10 对照表，改为沿项目故事呈现 FDE 的任务建模、产品判断、全栈实现、验证和交付边界；逐项能力定义仍由 fde-capability-evidence-matrix.md 维护。
- 修正“审计事件保存前后数据快照”的错误说法；实际表结构不包含快照字段。
- 明确 actor 是演示角色标签，不是认证用户身份。
- 将“拒绝越权状态迁移”改为准确描述：服务端条件更新阻止不满足状态与 VIN 一致性条件的批准请求；当前没有 RBAC。
- 将材料预览准确描述为从实际 PDF 渲染的 PNG 页面，并与 PDF 下载接口区分。

## 5. 本轮验证状态

当前文章正文与 HTML 已完成第二轮叙事重构。静态结构检查确认：一个 H1、九个 H2、11 张图片、11 个 figure、3 张 SVG、两张表格；Markdown 与 HTML 图片数量一致，所有本地图片和链接均存在，图片均有 alt，正文不再展示 C1–C10 能力矩阵。

Run 48955174929 对修订后的 Markdown 主文章与 HTML 阅读版完成最终 Chromium 检查，25/25 检查通过。源文提交为 4e523654c7e669a01aa65e40001df70b15209e80；桌面 1440px / DPR 2、手机 390px / DPR 3；11 张图片加载、11 个 figure、3 张 SVG 解析，Markdown/HTML 图片数量一致，行内代码标记有效，本地资源和裁切来源通过，桌面/手机均无横向溢出，H1 可见且无浏览器控制台错误。桌面截图 SHA-256 为 c3f64f11a5f206170f8841958e07af814771830cd4917a55e8834f6a1c8774a1；手机截图 SHA-256 为 62c082c64d0798aeff487d2f8a49f941f78f8fae0eaec8991aad3ae010f6460c。完整桌面与手机长截图已直接检查。该证据支持 G8 主文章门禁，不替代独立人类 G9。

本报告是事实一致性检查，不是独立人类文章评审，也不替代 Harness G9/G10。
