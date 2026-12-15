# 负面案例：文章引用了包内不存在的首图

**来源包：** 建筑消防施工图复核-工程与验证.zip  
**Library File ID：** file_000000009a3481f5aca920c99f043cff  
**包 SHA-256：** 737745d3edb2d89a9a7b35ea9bf54bf22fc9f87d3f5d5e42e2abe8745ffe39f5  
**原文件：** source/reader/case-study.md

## 发现

案例正文首图使用的路径为 ../../screenshots/telecom-01-impact.png。按 ZIP 内路径解析后，目标是 screenshots/telecom-01-impact.png，但该文件不存在。包内只有 fire-01-edge.png、fire-02-handoff.png、fire-03-classification.png 和 fire-04-mobile.png。

文件名中带有 “telecom” 的截图存在于另一个电信网络分析 ZIP，不能跨包假定图片可用。

## 裁决

- 原包保留，不修改历史原件。
- 不将这篇文章作为无缺陷正向样板。
- 如果后续修复，必须选择与正文场景一致的消防截图，重建 HTML/PDF，并检查所有相对图片链接。
- 该案例的无量纲几何反例可以作为教学思路参考，但不构成真实消防合规证明。

**失败模式：** 文章构建/视觉验收只检查“有截图”，没有检查每一条引用是否指向本包内正确的图像。
