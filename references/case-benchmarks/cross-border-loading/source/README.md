# 跨境物流智能装车｜恢复包

本目录从 ChatGPT 项目空间中两份可访问页面及其五个 HTML 附件导出。

## 入口
- `article/case-study.md`：项目教学文章的离线阅读版，主原型链接已替换为相对路径。
- `article/case-study-source.md`：页面原始 Markdown。
- `article/reproduction.md`：完整复现实验说明与原始单文件代码块。
- `prototype/01-main-workbench.html`：主交互式装车工作台。
- `prototype/loading.cjs`：Node.js 单文件工程源码。
- `prototype/assets/`：四个独立 HTML 可视化组件。
- `metadata/source-pages.json`：原始页面 ID、附件引用、文件大小与 SHA-256。

## 运行
使用 Node.js 22 或更高版本，在 `prototype/` 目录运行：
```sh
node loading.cjs --test
node loading.cjs --export
node loading.cjs
```
最后一条命令启动本地服务，浏览器访问 http://127.0.0.1:8796。

## 来源
- [FDE实战项目-跨境物流智能装车](https://chatgpt.com/space/page_8b6d1bc94f748191b9b1f310acba0781)
- [跨境物流智能装车｜单文件工程、模型接入与复现实验](https://chatgpt.com/space/page_97a2f9a1ea68819193e06165236893bf)

原始页面中的引用和导出附件的 SHA-256 均保存在 metadata/source-pages.json。
