# Edualc 中文上册第 1–4 章试读记录

2026-12-22 · Codex

[中文校样](../../../taskflow/delivery/edualc-taskflow-zh-01-04.pdf)共 78 页，含前言、15 幅图、21 题自测和 8 道练习。读者复现 TaskFlow 错把已完成任务列入待办的问题，给 Edualc 接入模型、验证工具请求，再让模型读到本机返回的文件。第 4 章仍为只读。后续章节负责修改与测试。

## 运行与复核

- [英文配套仓库](https://github.com/airplanecraft/books-edualc/tree/taskflow)使用 taskflow 分支，四个章节标签依次为 book-v1-taskflow-ch01 至 book-v1-taskflow-ch04。新克隆的 HEAD 为 `40ccc9249680e7c689d1cce321beee743d0649b9`。正文、图片和内部审读记录未推送。对示例未检出汉字。
- macOS、Python 3.12.12。从四次提交的归档中分别执行 `OFFLINE=1 python3.12 -B -m unittest discover -s tests`，测试数分别为 2、4、6、8，均通过。重新克隆后运行 `OFFLINE=1 python3.12 -B books/edualc/taskflow/lab/check_pilot.py <clone>`，从各章起点插入 17 段清单，逐章通过。网关异常、预算、拒绝与隐私遮盖另用模拟请求验证。
- 经统一网关调用 deepseek-flash 共 7 次，输入 1,866、输出 211 token，按峰值费率估算共 0.0008130 美元。保留首次回答中对标签的猜测，让读者对照源码辨别。第 4 章用两个不同的文件标记录制，对应回放均读一次并返回各自的标记。回放不能代表模型在新输入下的决策。[编写与审核用量](试写用量.md)另计。
- [技术复核](verify.md)与[编辑复核](edit.md)后补全练习的第二次运行，修正 Windows 命令换行、试验顺序和预算说明。试读发现第 48 页旧编号与新实录冲突，改为核对完整调用编号。对照前后 PDF，只有第 48 页文本变动。技术复核中的答案字母按源文件排列，PDF 中选项重新排序，盲答以书末答案为准。
- 四章中文检查通过。通用检查提示缺少英文 cover.png，本次使用 cover.zh.png。封面为整页图，构建器提示超出版心。qpdf 结构检查通过，正文 30 行 shell 和 PowerShell 命令均在 PDF 提取文本中原样找到。核对了版权页与各章 GitHub 链接。Windows 未实机测试。

## 独立读者检查

两名 GPT-6.3-Astra 模拟读者分别封存[初学者盲答](r2/beginner.md)与[中级盲答](r2/intermediate.md)，各答对 21 题。第 48 页修正后均已复核。codex-reader.ts 对同一文件逐章验收通过，SHA-256 为 1055bf680d570e47f1f22d8c85a92eb592f176ddbe57fca9626402d70ff00a85。

| 章 | 初学者 | 中级 |
|---|---:|---:|
| 1 | 98 | 99 |
| 2 | 97 | 99 |
| 3 | 98 | 99 |
| 4 | 97 | 99 |

评分仅反映模型在所提供材料上的离线试读体验。两位读者未从全新操作系统开始安装，也未实测付费调用。中级读者对练习 4.1 用成品注入两组读值验证。实际读者反馈与全书验收仍待后续。
