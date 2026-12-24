# 英文卷一交付验收

2026-12-22 · Codex 独立验收 · PASS（macOS arm64，Python 3.12.12）

- 仅使用英文交付目录和新解压的 repo.zip。逐一查看两份 PDF 首页和两份 EPUB 封面图，标题、署名和图示一致，无裁切。全本 PDF 276 页，样章 67 页。全本按第 1–14 章、样章按第 4、8、14 章排列，两种格式的答案均在正文后按对应章序排列，随后为术语表。
- 两份 EPUB 压缩包及内部链接、锚点检查通过。PDF 与对应 EPUB 的外链目标集合一致（全本 23、样章 4），配套仓库指向 https://github.com/airplanecraft/books-edualc/tree/taskflow 和对应章节子目录。仅核对链接目标，未验证远端是否已发布。
- 仓库根目录 unittest 通过 24 项。第 13 章 digest 与 SHA256SUMS 一致，新 venv 用 --no-index 安装 edualc 1.0.0，export-install 记录通过第 14 章 check-start。
- 运行安装记录中的命令。首次批准后 5 项中 1 项失败，T3 排到 T8 前，证据为 HOLD。按书中 /permissions update 和修订提示重新批准，/trace 显示 HOLD → PASS。退出后 lab.py test 通过 5 项，handoff.py 输出 T5 T8 T3。无参数输出 EMPTY，交换同优先级输入后两次分别得到 T2 T19 T12 T7 和 T2 T19 T7 T12。
- 全程离线，无付费调用或发布。未测试其他操作系统及实体阅读器。
