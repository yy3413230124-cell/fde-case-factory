# 跨境物流智能装车｜历史案例候选包

## 资产定位

这是从 Portfolio 备份分支迁入的历史 FDE 案例候选，保留原文章、原始文章 Markdown、复现说明、交互式 HTML 和 Node.js 单文件工程。它不是 FDE Case Factory V1.0 的生产模板，也不是已完成独立签收的 Gold 案例。

## 来源

- 来源仓库：`yy3413230124-cell/fde-case-portfolio`
- 来源分支：`backup/export-20261215`
- 来源 Commit：`c6b34d98e9794c17460aeb7cc82db11dbcee8666`
- 原始项目页面及附件 SHA-256：见 `metadata/source-pages.json`。

## 可复用内容

- 三维装箱与空间约束的确定性算法。
- 20 批合成订单的策略对比与尾车修复实验。
- 自然语言装车口令的结构化提取、原句引用、未知项拦截和人工确认。
- 浏览器交互工作台、离线 HTML 导出、本地 Node 服务。
- 35 项源项目自检的复现说明。

## 已知限制

1. 文章中的 `visualize:` 页面附件引用属于原 ChatGPT Space 资产标识，不是普通相对路径；当前 GitHub 导出未包含这些附件的可直接浏览版本，因此文章图表引用尚未全部便携化。
2. 复现说明记录的 35 项检查、20 批回测和模型协议模拟来自源项目记录；本次迁移只做文件完整性复验，没有在新仓库重新运行 Node 工程。
3. 订单与测试数据为教学合成数据；没有真实车队现场试验、真实模型端点准确率/时延/成本测量或生产部署证据。
4. 几何装箱可行不等于实际装车许可；重量、轴荷、包装承压、固定方式、门洞和装卸设备净空仍需现场核验。
5. 不得把本包中的候选方案或文章数字写成真实业务收益。

## 运行入口

在 `prototype/` 目录中使用 Node.js 22+：

```sh
node loading.cjs --test
node loading.cjs --export
node loading.cjs
```

运行时模型接入需要显式配置环境变量；不要将密钥写入仓库。源项目记录了 Chat Completions 兼容接口与本机服务边界，详见 `article/reproduction.md`。

## 迁移原则

原始文件保持不改写，来源、Git blob SHA、SHA-256、文件大小、迁移 Commit 和许可状态统一登记在仓库根目录的 `docs/audit/asset-manifest.json`。本目录只作为候选案例与算法实现参考。
