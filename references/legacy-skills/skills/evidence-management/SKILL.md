---
name: evidence-management
description: Register sources and runtime evidence, classify claims, and maintain traceable claim-to-evidence links.
---

# evidence-management

## Objective

维护项目的 Claim-Evidence 关系，确保重要事实、需求判断、运行结果、测试结论和截图均有来源、版本和可信度记录。

## Inputs

- 用户材料和外部来源；
- Research Pack；
- 项目运行日志、测试报告和浏览器截图；
- 当前代码版本、需求 ID 和质量 Finding。

## Procedure

1. 为每条重要证据分配唯一 evidence_id。
2. 按真实性政策分类：USER_PROVIDED、EXTERNAL_SOURCE、OBSERVED_RUNTIME、TEST_RESULT、SCREENSHOT、SYNTHETIC、SIMULATED、INFERENCE、PROPOSED 或 UNVERIFIED。
3. 记录来源类型、定位信息、采集时间、项目版本、关联断言或需求、信任等级和备注。
4. 对文件证据记录相对路径；可用时计算 SHA-256。
5. 对截图证据要求记录浏览器、页面、采集方式、操作步骤、视口和代码 commit。
6. 检查证据是否真正支持对应断言；允许标记支持、部分支持、反驳或无法判断。
7. 对合成数据、模拟反馈和推断设置醒目标记，防止进入事实性表述。
8. 当实现或数据版本变化导致证据失效时，将证据标记为过期并安排重新采集。
9. 通过 EvidenceRecord Schema 校验所有结构化记录。

## Output Contract

- \`evidence/register.jsonl\` 或等效结构化 Evidence Register；
- Claim-Evidence 对照表；
- 失效、冲突或缺失证据列表；
- EvidenceRecord Schema 校验结果。

## Acceptance

- 重要断言都可追溯或明确标记为未验证；
- 截图、测试和运行证据关联项目版本；
- 合成、模拟和真实资料不会混淆；
- 证据内容实际支持关联断言；
- 结构化记录通过 Schema 校验。

## Boundaries

不能仅凭文件存在判定证据有效；不能伪造采集时间、哈希或浏览器环境；不能把证据的存在等同于证据支持。
