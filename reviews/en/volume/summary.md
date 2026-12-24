# Building a Coding Agent from Scratch, Volume I · 英文版

2026-12-22 · Eric W · Codex 编辑记录

[整书 PDF](../../../taskflow-en/delivery/edualc-volume-1-en.pdf) · [整书 EPUB](../../../taskflow-en/delivery/edualc-volume-1-en.epub) · [试读 PDF](../../../taskflow-en/delivery/edualc-volume-1-en-preview.pdf) · [试读 EPUB](../../../taskflow-en/delivery/edualc-volume-1-en-preview.epub) · [摘要](SHA256SUMS)

英文版沿用已审的 14 章 TaskFlow 大纲和英文代码，按英语读者的操作顺序重新讲解。中英文各自构建。中文版四个交付文件与原 SHA-256 一致。英文版共 276 页、50 张图、84 道单选题和 28 项练习。试读版 67 页，版权后先列全书目录，再收录第 4、8、14 章。中文版先成稿，本次未将英文倒作中文翻译的依据。另行核对章节代码块、命令、清单和录制引用、题号、答案、练习解路径。数字和术语在英文中的出现次数可随讲解变化。

## 读者与编辑

14 位独立 GPT-6.2-Astra 章节作者依据同一份代码进行改写。GPT-6.3-Astra 独立技术核实、教学评审、逐章双评、全书终校和新一轮整书双评分开进行。评分来自 AI 代理。章节作者先做各章脚本检查，读者评审使用合卷后的实际页码逐章打分。首次评审的 8.3、9.4 选项改写后，排版器改变选项次序，读者重新盲答并说明理由。

- [技术检查](technical.md) · [教学审稿](critic.md) · [逐页终校与修正](final-editor.md)
- [章节轮记录](chapter-round.json) · [初学者复查](beginner/recheck.md) · [中级复查](intermediate/recheck.md)
- 已修复第 3 至 4 章离线交接、各章 .env 工作位置、第 10 章练习副本与第 11 至 12 章输入变化。终校修正图 5.1 的调用编号、命令入口函数名排印和毕业项目票据跨页问题。

## 文件与代码

[公开英文代码](https://github.com/airplanecraft/books-edualc/tree/taskflow) 的 ZIP 注释为 f8063674105b02995433092089c9320b1276aa26，与本地源一致。HTTPS Git 克隆连接中断后，改走公开 ZIP 下载。预制安装包和本地离线构建结果一致。未改动远端。

- [独立读者包验收](acceptance.md) · [离线录制复跑](replay-final.log) · [前四章清单还原](pilot-test.log) · [安装与毕业项目](install.log)
- [出版检查](release.log) · [两格式命令比对](delivery.log) · [320、768、1200 像素检查](mobile-final.log) · [书线测试](tools-final.log) · [复现说明](../../../taskflow-en/lab/README.md)
- macOS arm64、Python 3.12.12 实跑。Windows、Linux 未上机，EPUB 在浏览器检查，未用实体阅读器。第 12 章第二提供商仅离线验证。沿用原书 DeepSeek 录制，未新发付费请求。第 13 章原联网尝试传输失败，用量未知。第 14 章单次现场首版通过，不代表成功率。命令逐行比对不代表每条交互命令均在所有平台运行。

## 整书验收结论

[最终评分](scores.json)以终版 PDF 的 SHA-256 绑定逐章双评与另外两位全新整书评审。整书初学者、中级读者各 98/100，均无阻塞项。[盲答核对](blind.log) 两份各 84 项，无差异。读者代理按页检查和重点细读，逐句工作由独立终校编辑承担。

- [初学者试读](beginner/book-sample.md) · [初学者盲卷](beginner/book-blind.md) · [练习](beginner/book-attempts.md) · [结论与引文补充](beginner/book-recheck.md)
- [中级试读](intermediate/book-sample.md) · [中级盲卷](intermediate/book-blind.md) · [练习](intermediate/book-attempts.md) · [复验](intermediate/book-recheck.md)
- 后续可改进第 13 章包内资源示例和图 14.2 的固定任务标注。现图用两行展示交换的同优先级任务，固定的 T5 在输出旁标明。
- [草稿箱记录](drafts.log)与交付文件摘要一致。未上架，未验证 Leanpub 商店页面。[本轮 Token 记录](英文用量.md)
