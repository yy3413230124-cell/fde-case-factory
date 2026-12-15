---
name: asset-provenance
description: Track asset source, versions, license obligations, and use boundaries internally without placing labels on final visuals.
---

# asset-provenance

## Objective
在允许引用图标库、设计素材、合成演示数据和原创 SVG 的同时，保持最小必要的工程级素材管理。最终视觉作品绝不因这些记录出现角标或图上文字。

## Inputs
选中的图标、第三方素材 URL、SVG / PNG / WebP、原生 UI 截图、代码版本与许可信息。

## Procedure
1. 为每个进入生产的资产记录类型、来源仓库或作者、版本/commit、license、授权义务及本地路径。
2. 优先使用许可明确的官方仓库，禁止因为素材漂亮就默认具有复制再分发许可。
3. 对 Iconify 这样的聚合库，检查具体图标集合的许可证，不把聚合库视为统一许可。
4. 在内部生成 `assets/ATTRIBUTIONS.md` 或等价许可证登记；如许可证要求分发时保留 NOTICE，在合法的分发包中保留相应文本记录。
5. 不把许可证或来源角标添加到用户的最终展示画面；如具体许可强制图面标注且与交付规则冲突，则换一个允许画面纯净的素材。
6. 对自制 SVG 记录源文件和视图尺寸，对截图记录对应运行版本与原始文件。
7. 替换素材时更新登记；无需再使用的资产和依赖从项目中清理。

## Output Contract
`case/assets/asset-manifest.json`、依赖及许可证清单、有效素材源文件与审查结果。

## Acceptance
- 所有第三方视觉资产的来源和许可义务清晰。
- 不会误把第三方库与 Agent Skill 混淆。
- 最终展示视觉产物无外部标注。
- 分发时履行源代码/NOTICE 等许可义务，或换用其他素材。

## Boundaries
本 Skill 管理内部来源和许可，不要求在图片上贴来源标签。许可不清楚则不用；不得移除法定必须保留的权利声明而违反许可。
