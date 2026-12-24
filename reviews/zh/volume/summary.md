# 《从零构建编程智能体（上册）》中文交付记录

2026-12-22 · Codex · 本地中文验收完成。四份文件已进入发件箱，状态均为 draft，未发布到 Leanpub。

[中文 PDF](../../../taskflow/delivery/edualc-volume-1-zh.pdf) · [EPUB](../../../taskflow/delivery/edualc-volume-1-zh.epub) · [试读 PDF](../../../taskflow/delivery/edualc-volume-1-zh-preview.pdf) · [试读 EPUB](../../../taskflow/delivery/edualc-volume-1-zh-preview.epub) · [校验值](SHA256SUMS)

全书 14 章、288 页、50 张图、84 道自测、28 道练习。试读 PDF 72 页，含全书目录和第 4、8、14 章全文。试读通过 taskflow/lab/preview.py 生成。

## 读者与编辑

两位独立 AI 读者按初学者和中级读者视角分别给出 97 和 98 分。评分用于定位教学问题，未经真人读者抽样。根据反馈精简安装命令，把安装记录的路径集中列表，修正工作目录说明和编辑分支图。独立编辑通读 287 页校样后对改版复验。

[终校](final-editor.md) · [技术复核](technical.md) · [逐章与整书评分](scores.json) · [初学者复查](novice/recheck.md) · [中级复查](intermediate/recheck.md)

## 可复现性

- [英文仓库](https://github.com/airplanecraft/books-edualc/tree/taskflow) 的 taskflow 分支为 f806367，保留原 main。标签 book-v1-taskflow-ch01 至 ch14。匿名读取分支 README 返回 HTTP 200。[前四章](../taskflow/summary.md) · [第 5–14 章归档测试](chapters.log)
- 从远端重新克隆，校验 releases 下的发行包。在两个干净环境离线安装，第 13 章由 HOLD 到 PASS（2/2），第 14 章由 HOLD 到 PASS（5/5）。参考解测试 24 项通过。
- 中文 release 检查 14 章零警告。两份 PDF 通过 qpdf 检查。按版面提取文本，完整版 154 行、试读 29 行命令均能原样找到。两份 EPUB 通过 EPUBCheck。
- 实机为 macOS、Python 3.12.12。未在 Windows 或 Linux 复测。第 12 章第二提供商仅离线验证。第 13 章联网请求传输失败，用量未知。第 14 章 DeepSeek 单次实录首版 5/5，不代表成功率。离线演示另有首版排序失败再修正的过程。

[前四章用量](../taskflow/试写用量.md) · [续写用量](续写用量.md)
