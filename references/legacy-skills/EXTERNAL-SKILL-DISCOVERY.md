# FDE Case Harness｜外部 Skills 调研与能力映射（2026-12-10）

## 结论

**Skills 应服务视觉设计闭环，而不是把一堆链接当作自动提高画质的保证。** 本目录将工具与 Skill 分开，并标明来源、使用场景、当前接入状态。

已核对的资源记录在 [external-sources.yaml](external-sources.yaml)。本次调研发现：
- Harness 自研通用 Skills：原有 12 个。
- 本轮新增视觉/素材/迭代专项 Skills：8 个。
- 外部官方/原作者 Skills 来源：15 个（多种 Host，**未安装进用户的 WSL Codex**）。
- 当前 ChatGPT 环境列出的 Figma/Canva 专业 Skills：4 个代表性入口（不等于 Codex 已安装）。
- 视觉工具及图标库：Lucide、Tabler、Phosphor、Iconify、MapLibre、Three.js、D3（**库不是 Agent Skill**）。

## 1. 核心能力地图

| 流程 | 主 Skill | 可参考外部能力 | 优先级 |
|---|---|---|---|
| 主题与资料理解 | topic-intake、research、requirement-analysis | 原有 Harness 内部 Skills | P0 |
| 视觉方向与差异化 | visual-art-direction | Anthropic frontend-design、theme-factory | P0 |
| 构图与信息分区 | composition-layout | Anthropic canvas-design、theme-factory | P0 |
| 高保真 UI 代码 | ui-ux-design、prototype-development | frontend-design、Vercel web-design-guidelines | P0 |
| 领域专业图形 | domain-visualization | MapLibre、Three.js、D3（库，非 Skills） | 按需 P0 |
| 图标搜索与自制 | icon-asset-curation | Lucide、Tabler、Phosphor、Iconify（库，非 Skills） | P0 |
| 原型初版的视觉评审 | visual-iteration | Anthropic frontend-design、OpenAI playwright-interactive | P0 |
| 浏览器验证 | browser-validation | OpenAI playwright、Anthropic webapp-testing | P0 |
| 高清重渲染/局部 | high-resolution-render | OpenAI screenshot、playwright、原生 SVG | P0 |
| 视觉审查与返工 | visual-qa、quality-review | Vercel web-design-guidelines | P0 |
| 文字/案例交付 | case-writing、delivery-packaging | Harness 自研 Skills | P0 |
| 来源和许可内控 | asset-provenance、evidence-management | 各资产原作者的许可信息 | P0 |
| Skill 自身迭代 | Skill Registry、Evals | Anthropic skill-creator | P1 |

## 2. 哪些是真正找到的外部 Skill

查阅 [external-sources.yaml](external-sources.yaml) 的 \`external_skills\` 项，可以找到其上游原始 \`SKILL.md\` 链接：

**视觉设计**
- [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)
- [Anthropic canvas-design](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md)
- [Anthropic theme-factory](https://github.com/anthropics/skills/blob/main/skills/theme-factory/SKILL.md)
- [Anthropic algorithmic-art](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md)
- [Anthropic web-artifacts-builder](https://github.com/anthropics/skills/blob/main/skills/web-artifacts-builder/SKILL.md)

**自动化与质量审查**
- [OpenAI playwright](https://github.com/openai/skills/blob/main/skills/.curated/playwright/SKILL.md)
- [OpenAI playwright-interactive](https://github.com/openai/skills/blob/main/skills/.curated/playwright-interactive/SKILL.md)
- [OpenAI screenshot](https://github.com/openai/skills/blob/main/skills/.curated/screenshot/SKILL.md)
- [Anthropic webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md)
- [Vercel web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md)
- [Vercel react-best-practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md)

**能力建造与设计协作**
- [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
- [Figma figma-use](https://github.com/openai/skills/blob/main/skills/.curated/figma-use/SKILL.md)
- [Figma figma-generate-design](https://github.com/openai/skills/blob/main/skills/.curated/figma-generate-design/SKILL.md)
- [Figma figma-generate-library](https://github.com/openai/skills/blob/main/skills/.curated/figma-generate-library/SKILL.md)

这些是**已核验来源**，不是全网所有 Skill，也不是已经安装进本机。

## 3. 图标资源选择规则

默认优先 **Lucide**：轻量、统一线性风格；不合适再考虑 **Tabler**（大量专业业务图标）、**Phosphor**（丰富权重）、**Iconify**（多套索引，按具体集合许可证使用）。

流程必须是：先有 V0 真实页面 → 找出图标问题 → 搜索并选择图标 → 将 SVG / 组件集成到源代码 → 真实渲染 → 评审；不满足要求，再自制具有统一描边、端点、光学居中和 viewBox 的原创 SVG。

不得仅把图库引入依赖却不实际使用；不得随意混用线宽、造型和填充；不得在展示图中贴来源文字或水印。许可需要署名/保留 NOTICE 时，在软件分发包的许可文件内满足，不能违反许可证；若具体图标要求图面署名且与用户的零标注规范冲突，则换用其他允许的素材。

## 4. 外部 Skill 的使用条件

1. Skill 来源必须可核验、内容可读、无未经审查的脚本与越权要求。
2. 对应工具必须在当前 Agent Host 实际可用；当前 ChatGPT 环境列出的插件技能不代表 WSL Codex 能调用。
3. 先检查当前技术栈：React 才按需使用 react-best-practices，Figma 工具可用才加载 Figma Skills，地图或三维项目才加载对应领域技能。
4. 将外部 Skill 用作参考或受控依赖，不允许覆盖本仓库的用户规范、视觉优先级和零附加标注规则。
5. 如需要安装，可在本地隔离分支通过官方支持的方式试装；完成前不得在状态文档标记 \`INSTALLED\`。
6. 不要直接把几十个远端 Skill 的原始文件复制到本仓库；先验证兼容性、许可和重复职责。

## 5. 核心视觉生产机制

明确执行用户最新决策：

**先做初版 V0 → 浏览器查看 → 发现问题 → 搜索图标/重做图标/换专业素材 → 改代码或矢量源 → 重新渲染 → 视觉 QA → 不合格继续迭代。**

视觉 QA 必须区分：
- 构图错误：重排真实布局，不用贴标注解释；
- 图标不合适：搜库、替换或自制 SVG；
- 专业图形不成立：改领域对象或渲染器，不用装饰图替代；
- 文字/图像模糊：提高原生渲染分辨率，重新截图；
- 风格不统一：统一设计 token、图标线宽和元素比例；
- 最终展示有来源角标、水印、编号引线等：全部去除。

每次迭代有目标、源文件改动和新截图；最终画面不得出现外加标注。原始浏览器证据与改造后的展示图分别存储，内部记录来源而不污染视觉作品。

## 6. 验收限制

- 现在的文档和新增 Skill 说明可以指导 Codex，**不等于**已自动安装所有外部 Skill，也不等于视觉迭代已有端到端测试。
- 项目必须进行至少一次初版视觉评审；不合格时进行针对性真实重渲染。
- 用户要求的最终零附加标注原则不变。
- 只有在本地 Codex 完成能力探测、实际生成 V0/V1 图、运行测试并通过视觉质量门禁后，才能报告新的完整技能化生产闭环已通过。
