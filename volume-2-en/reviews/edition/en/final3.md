# 下册英文终校返修复核 · Codex gpt-6.3-astra

原稿为 reviews/publication/en/02/snapshot，四份摘要与此前逐句终校 final.md 相同。对比当前 delivery 的 Poppler 逐页文本、EPUB XHTML 段落及 CSS，重读变更及衔接，检查分页和目录。正文未修改。完整差异与渲染证据保存在 f3/。

整书 247 页差异为 2、5、74、179–182、185–188、194–198、205–207、226。试读 66 页差异为 2、5、22、33–41、48–52、59–61。整书目录第 8 页、试读目录第 6 页与实际起页一致。版权页、整书第 5 页和试读第 4 页标签链接与本地 book-v2-ch14.6 相符，提交 d0de97601b721b68cfa4152a72e5d67bcbef6eee。试读说明区分两个终端，14 章指向有 MCP 的开发解释器。

在解压版、macOS、Python 3.12.12 实跑。第 4 章删除 Web 卡后 API 卡仍在，重新确认 Web 源并查 W7/A2，短标签样例 58 bytes。第 11 章队列本次 board 先返回，随后 cli，PASS。Listing 11.2 的两端交接、recv 后 join 与代码相符。第 14 章 check-start 和 probe stale-binding 通过。未重新执行安装、成套验收或模型推理，不访问公开链接。

第 12 章图 12.2 核对整书 194 页、试读 48 页和两份 EPUB 320px 截图。左路保留 API 标题，右路固定 Web 得 T5。并列顺序对照符合第 5 章与本章不同约定。新版第 205 页和试读第 59 页均在仓库根目录运行 python dispatch.py replay。三组 PASS，复核 21 个原始响应，各 7 次、1157 输入、189 输出。规划器选择串行、强制串行、强制并行按 end_ns 与 start_ns 复算 20.080、21.622、21.342 秒，缓存计数 895、895、821。两稿同摘要不同批准，首轮路由只换引号，重试给定表达式，修前 API 与 Docs 两栏失败，修后三项目均通过。

Poppler / PDFKit / EPUB 命令块整书 141 块 355 行、试读 32 块 94 行，均零差异。Chrome 320×740 覆盖整书 191 个 pre 和试读 45 个 pre，选区文本保留缩进，代码及页面无横向溢出。提示：Listing 11.2 部分长行折回左边缘，读缩进时固定版更清晰。图见 f3/fig.png、figp.png、new/fig.png、new-preview/fig.png，代码见 new/code.png 和 p179.png、p180.png。结论为本轮复核通过，未见必修项。

## 新交付件 SHA-256

ce34c9cd006cfa48645ab61987e958550de0a147b86b91f3d8afef0c0fdc61c3  edualc-volume-2-en.pdf
b1e9b46abda9255261151e750addc765804c2ff61a86f30276a07983fa178156  edualc-volume-2-en.epub
88588297a557d847d9d893767a5af9d5cba3cf1f5f05cb96a9d9a355f2887fd7  edualc-volume-2-en-preview.pdf
7234acb102192e7ac843396bf2da9ca97f34922b613f843b94f431d55150a02b  edualc-volume-2-en-preview.epub
78ff4ed8aebbd89309ccb160ec06b77884843f3595007733f4c2e9e36f2efc9f  books-edualc-2.zip
