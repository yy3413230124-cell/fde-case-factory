# ADR-013：FDE 教学案例文章作为最终主要读者交付物

- Status: ACCEPTED
- Date: 2026-12-11
- Scope: FDE Case Harness 产品目标、默认 Workflow、质量门禁和案例交付
- Related: PRD V1.0、总体技术架构、ADR-003、ADR-005、ADR-006、ADR-009、ADR-011、ADR-012

## Context

此前 PRD 和架构将“完整 FDE 项目案例”作为顶层交付，并将文章、源码、原型、截图、测试和证据并列列出。这样的表述容易让执行 Agent 把项目本身或工程资产当作最终目标，导致生产过程关注代码、仓库和门禁，却没有把最终文章的阅读价值、叙事、专业深度、图文关系和发布质量放在中心。

产品负责人已明确最终目标：交付一篇高质量 FDE 教学案例文章。其他产物是完成这篇文章所必需的工作成果；只有这些支撑产物真实、完整、专业，最终文章才有可信度和表现力。

## Decision

1. **Primary reader-facing deliverable**：每次完整生产的主要读者交付物是一篇高质量、图文完整、可发布的 FDE 教学案例文章。
2. **Supporting assets**：真实项目源码、可交互原型、专业图示、数据图、真实浏览器截图、运行记录、测试报告和证据登记，都是文章的事实、论证、视觉和复现支撑资产，不与文章平级。
3. **Plan before build**：在项目开发前生成 Article Production Plan，明确目标读者、文章切入角度、读者收获、章节大纲，以及每个章节需要的内容、断言、项目产物、视觉素材和证据。
4. **Evidence before final prose**：最终正文必须在真实实现、运行、测试和证据形成后完成。策划稿可以提出问题和待验证假设，不得把预期结果写成事实。
5. **Article-centered gates**：G8 验收文章本身；G9 独立审查文章和全部支撑资产；G10 要求 Delivery Manifest 明确 primary article path。
6. **Delivery package**：交付包以主文章为入口，同时保存必要支撑资产，保证文章可核验、可复现和可持续编辑。

## Consequences

- PRD、总体架构、Agent Operating Contract、默认 Workflow、G8–G10、case-writing Skill、quality-review Skill、Delivery Manifest 校验和文章质量 Rubric 必须统一采用文章中心的目标层级。
- 现有 2+N 仓库架构、Harness/Portfolio/Case Repo 边界、真实原型、真实浏览器证据、视觉零附加标注、安全和负责人 GitHub 交付制度保持不变。
- 不以项目源码数量、功能数量、测试通过、ZIP 生成或 GitHub 提交成功代替文章验收。
- 文章不合格时，即使工程资产通过测试，也不能将完整生产标记为 COMPLETED。
- 不允许为了文章叙事而预设、修改或伪造项目事实。

## Rejected Alternatives

- **将文章与源码、原型、截图并列为多个最终产品**：无法明确生产优先级，容易让工程交付挤压文章质量。
- **只交文章、不要求真实支撑资产**：会退化为缺乏事实基础的文案生成，无法保证真实性、专业深度和视觉说服力。
- **先完成项目，再临时拼凑文章**：文章容易缺少明确读者、叙事主线和必要证据，导致返工成本高。

## Acceptance

- 新主题启动时能形成 Article Production Plan。
- Workflow 在项目开发前规划文章结构和内容—证据—资产关系。
- 最终正文基于实际项目、运行、测试和证据完成。
- G8/G9 独立审查文章质量和支撑资产质量。
- Delivery Manifest 明确 primary_article_path，且路径存在并列入 artifacts。