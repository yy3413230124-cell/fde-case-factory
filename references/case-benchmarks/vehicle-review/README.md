# 车辆材料审核｜V5.1 与 V5.2 版本化案例参考

本目录把 V5.1 R2 已签收视觉结果与 V5.2 教学文章候选严格分开。两者不能合并成一个虚假的“全部通过”案例。

## V5.1 R2 · 历史签收参考

来源仓库：`yy3413230124-cell/fde-vehicle-review`  
来源分支：`acceptance/v5.1-r2`  
来源 Commit：`a29726a8a17dd3bf337d2a5c7cd4afd6224e501c`

源记录包含：
- G9 signoff JSON：`SIGNED`，92/100，reviewer 字段为角色级 `Independent reviewer`。
- 产品源码指纹：`2c655b98209055d5d2c026f326ef4068c98f4ae279e9d47f92a4d49f06ca3ce9`。
- 原始 Chromium 证据清单和 SHA256SUMS。
- 本包已迁移 5 张代表性 Chromium 截图；完整 18 张截图及其证据仍保留在原仓库，不能把本目录误认为完整复验包。
- V5.1 的 92 分只属于该指纹，不继承给 V5.2。

## V5.2 · FDE 教学文章候选

来源仓库：`yy3413230124-cell/fde-vehicle-review`  
来源分支：`work/v5.2-fde-article-20261212`  
来源 Commit：`d55b0faa96ae16e5c3e13cf35d55db7fdbfbca80`

源记录包含：
- 产品源码 Commit：`d8263164d82a19a9fe48beab7ca566731dc615f1`。
- 产品源码指纹：`fe708788630d9b3bb2da33764f880a6dea8f6ab24f278580dd6a8fec8c410fd0`。
- 产品视觉 AI 复核 93/100；文章 AI 编辑预审 90.5/100。
- 最终门禁矩阵 9/11 PASS；G9 和 G10 BLOCKED；PR #5 仍为 Draft。
- 18 张真实 Chromium 产品截图来自 Run 48837118890。本包迁移了 4 张代表性截图（手机工作台、VIN 定位、批准结果、审计日志），另有 2 张细节裁切 PNG 和 3 张 SVG；原始 manifest / SHA256SUMS 已保留，完整截图仍在原仓库。
- 文章的 Markdown、HTML、Article Plan、能力证据矩阵、需求追踪矩阵、编辑审查和交付清单已迁移；本次没有重新运行产品或文章测试。

## 文章与视觉审计发现

1. V5.2 文章采用项目叙事主线，展示工作台、VIN 原文定位、状态流转和审核约束，具有较高参考价值。
2. 文章开头仍有一段“合成数据、非真实访谈、非官方接入”等边界声明，和项目已明确的叙事偏好不完全一致；它是候选稿，不是写作 Gold。
3. V5.2 的 93 分是 AI 产品视觉复核，不是人类签收；90.5 分是 AI 文章预审，不是 G9。
4. V5.1 R2 的 92 分签收不可继承给 V5.2。
5. V5.2 的 `case/assets/screenshots/*.png` 在 Git tree 中是 70–83 字节的符号链接/LFS 指针文件，不是真实 PNG。本迁移不复制这些指针，改用 `evidence/v5.2-photo-candidate/run-48837118890/` 下真实 PNG；大尺寸桌面主图和完整文章渲染长图仍保留在原仓库。
6. 车型主视觉使用 Genesis Electrified G80 图片，来源和 CC BY-SA 4.0 许可记录见 `THIRD_PARTY_NOTICES.md`。该许可记录仅作为内部资产来源管理，不应覆盖到最终图片上。

## 目录

- `v5.1-r2-g9/`：V5.1 R2 G9 报告、签收 JSON、原始证据清单和 5 张代表性截图。
- `v5.2-candidate/`：V5.2 主文章、计划、能力矩阵、需求追踪、审查记录、交付清单、SVG 图示、原始证据清单和 5 张代表性截图。

完整来源、Commit、SHA-256、Git blob SHA、大小、许可和迁移 Commit 见 `docs/audit/asset-manifest.json`。
