# 动效与动画 Skills 候选索引

**来源包：** 城市规划选址-FDE动效源码与验收.zip  
**Library File ID：** file_00000000c7a081f5a4f4f01cbc483006  
**包 SHA-256：** 7a631087648cbf19bdf1e9d70345c977bbb09c23073a293665bde7976791ca07

本包包含 7 个本地 Skill 文本，历史 app-server 发现记录包含 11 项注册、0 错误。上游版本锁定于 docs/SKILLS-LOCK.json，来源包括：

- iart-ai/motion-skills@eaa73411fc299ef205c89ada88f0d74f018378d1
- remotion-dev/skills@95b307d6c8b2de01548b5c8f8a1e396c18c83bbd
- iart-ai/web-animation-skills@4aeef54b92e68befcc13c78474921daffb879e81

## 候选 Skill

| Skill | 能力范围 | 当前状态 |
|---|---|---|
| 60fps-animation | 浏览器动画性能、合成层与避免布局抖动 | INACTIVE |
| accessible-animation | prefers-reduced-motion 与分级动效降级 | INACTIVE |
| animated-infographic | 信息图构图、视觉层级与序列化动效 | INACTIVE |
| explainer-video | 脚本、分镜、配音/字幕与解释视频生产 | INACTIVE |
| gsap-web | GSAP、ScrollTrigger、Flip 与滚动动效 | INACTIVE |
| motion-art-direction | 动效语言、节奏、强度与跨镜头一致性 | INACTIVE |
| svg-animation | SVG 描边、路径、形变与图标动效 | INACTIVE |

## 许可与使用边界

- 包内说明将 iart.ai Skill 文本标注为 MIT；原包的许可和来源文件必须与 Skill 一起保留。
- Remotion 官方 Skills 仅保留上游引用，不复制没有明确再授权的官方文档。
- GSAP 3.15.0 适用独立 Standard License；Skill 文档许可不能替代运行时依赖许可。
- 城市规划案例的 OSM 数据与派生数据按 ODbL 1.0，需保留署名与数据库许可边界。
- 历史 11 项发现结果不是当前 Agent 环境的可用性证明；安装、热加载、权限和工具访问必须在目标环境重新验证。

**状态：候选，不活动。** 在 Factory V1.0 设计基线、Skill Schema、路由策略和许可门禁冻结之前，不加入默认加载列表。
