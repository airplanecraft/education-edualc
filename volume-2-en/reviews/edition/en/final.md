# Edualc 下册英文终校 · Codex
页码取自 PDF 物理页。初稿 SHA-256 如下。
53e8654d9d851846b2263edc264b4afe65995ee7d0848d57c2e4b5cba9812f7b  edualc-volume-2-en.epub
b99e68920e5d16a9a08e6134f0631ff681f7e370038f9f0616b096f07f26ccd2  edualc-volume-2-en.pdf
a704141652e2bb829d39fa4d036537a7497438f7dd597854ccfc63d96e4b5b6d  edualc-volume-2-en-preview.epub
073922a3b11d3dca6cf8e89544bf508abf9c6fd5dd532a1b3c3af0cb2d41c7e0  edualc-volume-2-en-preview.pdf
1–8 封面至目录、9–26 搜索、27–40 权限、41–58 事件日志、59–76 记忆已按页逐句读。保留 W1 跨会话的不同恢复判断和 57/58 字节边界。脚本回放失败再成功符合描述。

77–91 第 5 章核对同名技能来源，保留空项目与缺项目的不同练习。92–107 第 6 章 p94 引语断段、p98 无对应实录，已合并引语并改以实机路径为准。108–123 第 7 章、124–138 第 8 章核对服务选取、失败清理，p109/135 将 SDK 号从解释器版本改为 requirements 固定的 2.3.0，p124 补先修章节。139–154 第 9 章实际覆盖缺失等待关系的断言。155–171 第 10 章 p167 保持聊天直到第二次拒绝对照结束。172–189 第 11 章 p181 说明示例先批 cli 的顺序。190–207 第 12 章复核 853 token 与 0.937 秒和回放范围。208–224 第 13 章 p208 补模块先修，p222 修复 Markdown 吞掉 __init__.py 及 edualc.__file__ 双下划线。225–238 第 14 章 p225 补验收先修，p232 去掉矛盾的“恢复未中断成功”，p236 指定 Mobile 依赖，确保变式操作与要求运行的命令匹配。239–244 对照 14 章共 84 项自测及解释，245–247 术语与首讲章已读。选读 §2 的请求预览不影响作答，§12 提供独立入口。

独立执行模型 gpt-6.3-astra，主编确认 fork_turns=none。最终版整书 247 页，试读 66 页。重建后逐段比对差异及上下文。第 13 章结尾从 222 页移至 223 页，自测 13.6 整题移至 224 页，章节起页和目录不变。试读第 1–6 页另读，7–25、26–43、44–61 对应 4/11/12 章，XHTML 逐章正文与整书仅 Read first 有入口差异，62–63 答案和 64–66 术语核对。PDF 封面及 50 张图实际查看（fimg*.jpg），图 1.1 灰阶虚线返回模型，图 11.3 对照写与测试，图 14.2 对照文件和新请求。部分图用竖排标签表达顺序。
 
整书和试读 EPUBCheck 均 0 错误 0 警告。Poppler、PDFKit、EPUB spine 比对分别 140 块 354 行与 31 块 93 行，均 0 差异。Chrome 320×740 全部章节检测到 50 / 11 张图，零缺图、零页面溢出，另看两份第 11 章截图。PDF 注释和 EPUB 版权页链接均指向 books-edualc-2/tree/main，下载入口为 book-v2-ch14.4。离线核对，不访问公开目标或商店。

实跑 macOS Python 3.12.12、Git 2.50.1，解压 ZIP 独立目录，代码仓库 HEAD 99636f1d84edc3fcccd6a6173604554540aa90e2。第 1 章 check-start 和完成 T5，第 2 章直接提取整书回放 API 命令退出 1，Web 恢复退出 0；试读 compare-plan、记忆 57 暂停/58 成功，第 6 章错误根目录和 6.3 解释器，第 9 章 preflight、preview 及错误覆盖断言，第 11 章队列，第 12 章 demo（API、Docs 错再通过），第 14 章 stale-binding。历史 Qwen 仅回放，model_lab.py check 离线，test_model_lab.py 模拟。Windows、WSL、Linux、真实新模型、公开仓库和商店均未测。未将复制核对计作对全部命令实跑。

最终 SHA-256
d933e85f4251d12f96b0d0c95b6f8d2ae297024b2b42e7120e2cdcbb09092751  edualc-volume-2-en.epub
ef7898d3602bcffccb734455a7e2282cefddee5eb1e4cff37d1e1e0d25664c2c  edualc-volume-2-en.pdf
7d5fd39fcb6446facba2f195d753686154565885933616a21e4d3b2392249e13  edualc-volume-2-en-preview.epub
e727d8b82b4320d895ff0ef9baea2664cb8f5ff261350615840dac637227bdcc  edualc-volume-2-en-preview.pdf
0718f808724edff0ff20b897e4ad6aab8adebf7c0bca7ab6ae0944827c172cf0  books-edualc-2.zip
补验 320 px 视口 50 张 EPUB 插图渲染后灰阶复看（fmobile.jpg）。Chrome Selection 选取整书 190 个 pre 内容比对无差异，宽代码支持内部横向滚动（fselect.log）。以上哈希版本逐句终校完成。
