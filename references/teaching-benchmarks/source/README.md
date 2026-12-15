# FDE 教学案例｜Work 样板与制作手册

用途：另一个获授权的账号、Work 或 Dot 能仅凭私有 GitHub 开工，不依赖旧聊天、个人记忆或 Library。此目录不改 Harness 的代码、门禁或签收。

| 样板 | 学读顺序 | 干净目录复验 |
|---|---|---|
| 城市规划选址 | [首页](city/pdf-page-01.jpg) → [一个路名四块地](city/pdf-page-04.jpg) → [技术拆分](city/pdf-page-05.jpg) → [原稿](city/article.md) → [逐图策划](city/guide/figure-plan.md) | [权重实验](city/lab/cost-scan.mjs)。只改成本权重。地图注明 OSM 来源，限制、成本与任务是教学假设。 |
| 工厂三维产线 | [首页](factory/pdf-page-01.jpg) → [第二次为何通过](factory/pdf-page-17.jpg) → [AI 组合实验](factory/pdf-page-22.jpg) → [原稿](factory/article.md) → [逐图策划](factory/guide/figure-plan.md) | [岗位实验](factory/lab/shift-check.mjs)。45 对 21 是同一样本的规则对照，非真实产线绩效。 |

使用 Node.js 24 与 Python 3 运行 verify-reference.py 复验两案。两份原稿保留原章节和相对素材路径。GitHub 同步的是可独立使用的样板摘录（逐图策划、原稿、代表性 PDF 页、关键 SVG 与可复跑实验），不是原版 PDF/HTML 全套镜像。未同步插图不影响这个开工包；每个样板目录的 provenance.json 记录源文件哈希。实验不联网，不操作外部服务。

新执行者先读 [制作手册](METHOD.md)，看两套样板首页并各复跑一项，再读 [陌生案例简报](pilot/BRIEF.md)。不打开旧对话、Library 或过往新案草稿。先写 Article Production Plan；真实浏览器检查 V0/V1；做一次独立试读。使用现有 Harness 记录实际阶段，不回填门禁或用样稿替代完整案例。
