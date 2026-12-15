# Codex 实战：用 Skills 迭代制作高保真视觉作品

> 适用环境：Windows + WSL2 + Codex CLI  
> 状态：操作手册（须在具体项目中验证视觉效果）  
> 关联：[ADR-010](../decisions/ADR-010-iterative-visual-creation.md)

## 1. 同步 Harness 与读取 Skills

在用户已有的 Ubuntu 终端中：

\`\`\`bash
cd /mnt/d/fde-case-harness
git status
git pull origin main
\`\`\`

如果存在未提交改动，先查看并保护，不要盲目 pull 覆盖。

在 Codex CLI 中从 Harness 根目录运行，并按顺序读取：
- \`AGENTS.md\`
- \`skills/registry.yaml\`
- \`skills/EXTERNAL-SKILL-DISCOVERY.md\`
- \`skills/visual-art-direction/SKILL.md\`
- \`skills/composition-layout/SKILL.md\`
- \`skills/icon-asset-curation/SKILL.md\`
- \`skills/visual-iteration/SKILL.md\`
- \`skills/high-resolution-render/SKILL.md\`
- \`skills/visual-qa/SKILL.md\`
- 当前案例实际需要的工程/领域 Skills。

**当前已在仓库中的 20 个本地 Skills 可按路径读取；外部 15 个 Skill 是来源清单，尚未说明已安装。**

## 2. 视觉 Skills 调用顺序

### V0：先做出可以真实查看的初版

\`\`\`text
读取项目要求 + visual-art-direction + composition-layout
→ 定义主题主视觉、布局、字阶、配色、专业对象
→ 使用 ui-ux-design + prototype-development 实现初版
→ 启动实际应用
→ browser-validation 截取 V0
\`\`\`

初版必须让人看得出主题和主要结构，即使图标或细节还未完美。

### 视觉诊断

打开 V0 画面，记录：
- 什么区域应该是主视觉，目前是否成立？
- 哪些内容拥挤、过小、过浅或布局不协调？
- 哪些图标缺少、失真、不符合业务或风格不一致？
- 哪个专业图形需要重新渲染或替换？
- 中文字段、图形边缘是否足够清晰？

可以保留一张**内部审查表**，但最终图片严禁出现任何审查贴纸、箭头、编号或角标。

### 图标或素材补强

\`\`\`text
icon-asset-curation
→ 先查 Lucide / Tabler / Phosphor
→ 选择统一主图标库
→ 找不到合适的：创作一致风格的原创 SVG
→ 记录内部来源和许可
→ 集成回实际 UI / SVG 源文件
\`\`\`

SVG 推荐检查：
- 统一 viewBox / icon box；
- 一致笔画粗细、端点、拐角；
- 真实尺寸下视觉重量协调；
- 光学居中与合理留白；
- 图标与专业业务语义一致。

库链接在 \`skills/external-sources.yaml\`；不是所有项目都需要引入新的 NPM 图标包。优先复用现有技术栈，避免为几枚图标引入多余依赖。

### V1/V2：重新渲染，不修补旧位图

\`\`\`text
visual-iteration
→ 修复确切问题（主视觉/版式/字体/图标/专业素材）
→ 修改源码/可编辑矢量源
→ 重新构建
→ 重新启动或刷新浏览器
→ 重新截图 V1
→ visual-qa 检查
→ 不达标：精确返工 V2
\`\`\`

如果改动影响业务代码或状态，重新执行相应测试和浏览器验证，不能把 V0 的测试证据当作 V1 的结果。

### 最终高清展示

使用 \`high-resolution-render\`：
- 根据项目内容设置合适浏览器 CSS 视口；
- 确保字体和资源加载完成；
- 根据环境设置适当 deviceScaleFactor，必要时高 DPR / SVG 原生重新渲染；
- 重要局部直接从真实组件单独截取或从矢量源高清渲染；
- 3:4 展示图使用重新布局，不把桌面宽图压缩变形；
- 最终画面**零外加标注**，保留产品自身业务 UI 字段；
- 内部存储原始证据、导出参数、截图哈希和素材来源。

## 3. 推荐的 Codex 任务说明（可直接发送）

> 在当前全新项目中，严格读取 FDE Case Harness 的 AGENTS.md、历史规范、外部 Skill 来源清单和视觉专项 Skills。先确定适合本主题的视觉方向与构图，开发并运行 V0 初版；实际打开浏览器截图查看。不要在第一版粗糙时直接交付。对发现的问题逐项修复，尤其允许先查 Lucide、Tabler、Phosphor 等图标库；不合适则制作原创可编辑 SVG，集成回源码并重新渲染 V1，必要时 V2/V3。按 visual-quality-v1 评分与硬门禁检查构图、专业对象、文字可读性、图标一致性和最终尺寸。最终所有展示图严格零附加标注；保留正常产品 UI 字段。必须给出本轮实际修改的文件、运行/测试结果和新截图，未运行/未验证部分如实说明。

## 4. 质量验收

由 \`visual-qa\` 使用 \`evals/rubrics/visual-quality-v1.yaml\` 记录内部评分。当前建议分数线 88/100，仍需真实案例校准；**任何硬失败直接拒收**：
- 核心画面模糊；
- 主题或专业对象错误；
- 最终成品含任何外加标注；
- 未查看真实成品就宣称视觉通过；
- 把经过重绘的展示图冒充未处理的运行证据。

## 5. 外部 Skill 安装状态

- 通过浏览器或 GitHub 找到原始 SKILL.md ≠ 安装到 Codex。
- 本仓库已记录 15 个核验来源，但没有远程修改用户的 WSL Codex 主机。
- 是否安装第三方 Skill，应先检查其许可、脚本副作用、Host 兼容性，再在本地测试。
- 如果某个外部 Skill 暂不可用，优先通过本仓库可读取的 Skill 指令实现同等任务，而不是暂停全部设计工作。

**目标：不是生成更多图，而是 V0 → V1/V2 一步步把视觉效果做漂亮。**
