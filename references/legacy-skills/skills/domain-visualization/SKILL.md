---
name: domain-visualization
description: Select correct GIS, 3D, CAD, industrial, or technical rendering toolchains and replace generic placeholders with domain-specific visual objects.
---

# domain-visualization

## Objective
针对 GIS、车辆、工业、三维、CAD、算法与数据领域，制作真正能表达专业业务结构的视觉对象，避免套用无意义的通用卡片和几何占位。

## Inputs
ProjectBrief、技术方案、专业对象、Visual Direction、可访问的地图/三维/图形工具。

## Procedure
1. 从业务需求识别必须真实表达的专业视觉对象、几何关系、操作与数据字段。
2. GIS 地图选择 MapLibre GL JS、OpenLayers、Leaflet、deck.gl 等适合的运行渲染工具；记录底图和图层数据的许可与来源。
3. 工业/三维/CAD 优先采用 Three.js、Babylon.js、真实可运行的 CAD 或可视化组件；几何体和交互不得用泛化盒子冒充专业对象。
4. 技术机制与图版优先用 SVG、Canvas、D3 或确定性布局实现可编辑和可重复渲染；连接线由语义和空间决定。
5. 可用合成教学数据、原创示意形状和概念素材帮助呈现专业结构；对外不要声称为官方规划现状、真实用户数据或已部署成果。
6. 先做最小专业对象渲染，查看截图并审查细节，必要时替换资产、调整数据映射、材质、镜头和图层。
7. 在真实设备像素密度下测试文字、线宽、几何轮廓、遮挡、交互和图面清晰度。
8. 专业说明需要通过产品自身正常 UI 字段和正文表达，不为图像添加外部注释覆盖层。

## Output Contract
`case/solution/domain-visual-spec.md`、真实运行的专业图形组件、技术渲染说明、测试与清晰度审查记录。

## Acceptance
- 专业图形与主题及业务数据一致。
- 不是占位几何形状或装饰示意。
- 有可运行的图形渲染实现或明确的概念视觉交付边界。
- 高分辨率下元素和文字可读，无外加标注。

## Boundaries
工具库不等于 Skill，选用前应检查当前版本的文档和许可证；避免把生成插画声明成真实 GIS / CAD 的运行证据。
