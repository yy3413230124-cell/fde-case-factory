---
name: delivery-packaging
description: Package the primary FDE teaching-case article together with its verified supporting project assets, evidence, and delivery manifest.
---

# delivery-packaging

## Objective

将已通过文章与支撑资产质量门禁的成果整理为可定位、可复现的交付包。主文章是主要读者交付物，项目源码、原型、图示、截图、测试和证据作为文章支撑资产归档。生成并验证 DeliveryManifest。

## Inputs

- 主文章源文件及 HTML/PDF 阅读版本（如适用）；
- Article Production Plan；
- 项目源代码和 Git 版本；
- README / Runbook；
- 测试报告和原始日志；
- 浏览器截图、专业图示与 Evidence Register；
- GateResult、QualityFinding 和文章质量审查报告；
- 用户指定的交付格式。

## Procedure

1. 确认主要文章文件完整，选择并记录唯一 primary_article_path；优先使用可编辑的 Markdown 或 HTML 主稿。
2. 将 primary_article_path 同时登记在 DeliveryManifest.artifacts 中，并确认路径存在、格式受支持、验证状态为 VERIFIED。
3. 检查文章与 Article Production Plan、实际项目版本、运行、测试和证据一致。
4. 对每个支撑资产记录类型、版本、验证状态、描述和 evidence_refs；区分主文章与支撑资产。
5. 检查 README 是否说明依赖、环境变量名称、安装、启动、测试和复现步骤。
6. 检查文章所用截图、专业图示和数据图是否均已登记，且与文章对应章节关联。
7. 检查文章质量 Rubric、视觉门禁、强制门禁状态、未解决 P0/P1 和未验证事项。
8. 对不适用的支撑资产写明原因，不静默省略。
9. 生成符合 DeliveryManifest Schema 的清单，必须包含 primary_article_path。
10. 对清单执行 Schema 和语义验证；正式交付验证必须检查主文章路径存在且已列入 artifacts。
11. 若用户要求压缩包，在不泄露秘密、不遗漏必要文件的前提下打包；保留源目录。
12. 未经明确授权，不执行外部发布、部署或公开分享。

## Output Contract

- delivery/manifest.json（含 primary_article_path）；
- 主文章源稿及按发布目标生成的 HTML/PDF 阅读版本；
- Supporting Artifact Pack：项目源码、原型、图示、截图、测试、运行和证据；
- delivery/README.md 或根目录交付说明；
- 最终文章质量、视觉和工程门禁摘要及已知限制；
- 可选归档包。

## Acceptance

- 主文章路径明确、文件存在、已列入 artifacts 且状态为 VERIFIED；
- 文章是交付包的主要读者入口，支撑资产与文章关系清楚；
- 清单与实际文件逐项一致；
- 所有强制交付项存在或明确标记 NOT_APPLICABLE；
- P0 为 0，强制门禁全部 PASS；
- 文章质量与视觉质量分别通过各自审查；
- 复现说明已验证或如实标记未验证；
- 无凭证、临时文件或无关私密数据；
- 交付包可被第三方按说明定位和复现。

## Boundaries

不得把 BLOCKED 当成 PASS；不得以源码、截图或 ZIP 替代主文章；不得删除原始证据来缩小交付包；不得未经授权发布、部署或公开仓库。