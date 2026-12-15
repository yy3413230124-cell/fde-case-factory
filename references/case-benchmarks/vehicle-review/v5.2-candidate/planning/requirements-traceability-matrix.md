# V5.2 需求—实现—测试追溯矩阵

## 范围与来源

本矩阵把车辆材料审核教学场景中的业务任务转成可测试要求，并追踪到 V5.2 实际实现、测试和浏览器证据。

**重要边界：** 这些要求来自合成教学场景与项目方案推演，不代表真实车管所客户访谈、正式政务业务规则或监管部门确认。当前没有真实用户研究或官方系统接入。

**产品版本：** V5.2  
**源码提交：** d8263164d82a19a9fe48beab7ca566731dc615f1  
**源码指纹：** fe708788630d9b3bb2da33764f880a6dea8f6ab24f278580dd6a8fec8c410fd0

## 需求追溯

| ID | 场景需求 | 可测试验收标准 | 实现位置 | 测试 / 运行证据 | 状态 |
|---|---|---|---|---|---|
| RQ-01 | 审核员需要同时比较车辆档案 VIN 与登记证书 VIN，并识别差异 | 打开初始办件后，两份 VIN 并列展示；不一致时显示冲突；服务端不得将冲突办件置为可批准 | versions/v5.2-photo-candidate/app/main.py：case_json()、办件详情与状态判断 | tests/test_review_workflow.py：test_initial_pending_and_vin_conflict、test_approval_blocked_during_vin_conflict | PASS |
| RQ-02 | 审核员需要查看实际材料，而不是只看字段值或静态附件图 | 登记证书由当前办件数据生成真实可搜索 PDF；下载接口返回 PDF；预览接口返回同一 PDF 的页面 PNG | app/materials.py：build_material_pdf()；app/main.py：材料预览与下载接口 | tests/test_pdf_materials.py：test_pdf_is_real_searchable_two_page_document、test_preview_is_png_from_same_pdf_and_page_navigation、test_other_materials_are_real_one_page_pdf | PASS |
| RQ-03 | 审核员需要从异常 VIN 回到登记证书原文位置 | 点击异常字段后，后端返回 PDF 文本搜索得到的定位坐标；前端按页面图和阅读容器尺寸定位原文 | app/materials.py：render_pdf_page()；app/materials.py；app/static/app.js：focusPdfVin() | tests/test_g9_regressions.py：test_registration_vin_anchor_matches_downloaded_pdf；Run 48837118890：07-vin-located.png、browser-events.jsonl | PASS |
| RQ-04 | 材料不一致时必须退回补正，并记录原因 | 退回请求必须提供有效原因；成功后状态变为 returned；短原因被拒绝 | app/main.py：return_for_correction() | tests/test_review_workflow.py：test_short_return_reason_rejected、test_return_correction_recheck_approval_and_audit | PASS |
| RQ-05 | 补正后必须重新核验，不能沿用旧判断 | 补正 VIN 格式必须合法；提交后进入 resubmitted；复核重新比较两个来源；仍不一致时不能进入 ready | app/main.py：submit_correction()、recheck() | tests/test_review_workflow.py：test_invalid_vin_rejected、test_recheck_mismatch_returns_to_correction、test_return_correction_recheck_approval_and_audit | PASS |
| RQ-06 | 只有满足审批条件的办件才能通过 | approve 仅允许 status=ready 且两个 VIN 相等；并发审批最多一个请求成功 | app/main.py：approve()；条件 UPDATE 与受影响行数检查 | tests/test_review_workflow.py：test_approval_blocked_during_vin_conflict；tests/test_g9_regressions.py：test_concurrent_approval_commits_exactly_one_audit_event | PASS |
| RQ-07 | 每次退回、补正、复核和审批都必须可追溯 | 状态更新与 audit_events 写入在同一事务内提交或回滚；审计记录可查询 | app/main.py：session()、record()、审计查询接口 | tests/test_review_workflow.py：test_audit_entries_are_isolated_and_persistent；G10 Run 48837118890：13 项检查通过 | PASS |
| RQ-08 | 窄屏审核时仍需查看材料并定位 VIN | 手机端材料预览支持 200% 放大与双轴平移；定位后 VIN 原文进入可视区域 | app/static/app.js：setDocumentZoom()、focusPdfVin()；app/static/styles.css | Run 48837118890：04-mobile-pdf-200-panned.png、05b-mobile-vin-located.png；文章 Chromium Run 48946897969：390px 渲染通过 | PASS |

## 验收边界

- RQ-01 至 RQ-08 均是可测试的教学场景要求，已关联 V5.2 实现与证据。
- 这些要求不证明真实用户已经采用，也不证明真实政务流程已经确认。
- 不包含真实身份认证、组织级权限、官方车辆登记系统 API、OCR、LLM 或 Agent 自动审批。
- 当前原型是单办件审核工作台，不应被描述为生产级政务系统。

**G2 结论：** 对当前合成教学场景，核心角色任务、异常路径、可测试要求及实现/测试追溯关系已建立；真实客户需求验证仍不适用且未发生。
