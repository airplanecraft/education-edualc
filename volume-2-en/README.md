# Building a Coding Agent from Scratch, Volume II

英文版共 14 章。沿用经独立审计的原始大纲与英文代码仓库，独立维护英文正文、图、题目和录制。交付目录为 delivery。读者包以 edualc-volume-2-en-reader.zip 命名，含两种格式、英语命令速查、代码 ZIP 与离线 Git 历史。START-HERE.md 为读者入口。文件名含 ch01-02 或 pilot 的是试写历史，不能用于销售预览。

## 重建

在工作区根目录使用书线已安装的工具。Python 环境使用 3.12.12、MCP SDK 2.3.0。生成校样前检查全部章节的标题、正文和题目是否齐备。窄屏样式仅加在本书 EPUB，不改其他书。验收依赖 macOS PDFKit、Poppler、qpdf、EPUBCheck 和 Chrome。

```sh
a=books/edualc/volume-2-en
bash "$a/lab/build.sh"
bash "$a/lab/accept.sh"
python3 "$a/lab/check_artifacts.py"
python3 "$a/lab/audit_code.py"
swiftc "$a/lab/extract.swift" -o .work/edualc/en2/readpdf
python3 "$a/lab/inventory.py" .work/edualc/en2/readpdf "$a/reviews/edition/en/inventory.json"
bash "$a/lab/package.sh"
```

重建会改变文件摘要。每次以当前校样重做受影响检查。试写独立出版审计保留当时的代码 ZIP，成书审计使用本版代码。书稿和审稿记录留在教育项目，英文代码仓库只含示例、测试、解答、实录及相关说明。

## 试读选章

试读 PDF 和 EPUB 均先列出全书目录。第 4 章用 90 字节的练习让读者试出哪些信息该留在请求里。第 11 章可从独立工作树和审批队列看见两个任务各自停在哪里。第 12 章让两份通过测试的改动在合并后暴露问题，比较本地实测的串并行成本。三章分别检验记忆、协作和整体验收。

## 复核记录

技术核实、逐章编辑、终校、读者证据见 reviews/edition/en。对应试写、成书审计见 reviews/publication/en。回放时无需模型账号。实测范围与调用成本均以随书记录为准。

## 第 12 章实验版本

book-v2-ch14.4 为旧版章节基线。修订后的书内入口、读者包和 main 统一为 book-v2-ch14.6。原有示例文件保持不变，两个 README 增加导航。代码位于 dispatch.py 和 dispatch_requests.py，英文说明见 DISPATCH.md，原始请求、反馈与计量见 dispatch-runs。离线验证从配套代码根目录执行。

```sh
python dispatch.py replay
python tests/test_dispatch.py
```

实验与正文的两轮视图草稿计时口径不同。增补实验包含测试、合并和修复。使用 delivery/START-HERE.md 或第 12 章链接进入。打包时用 book-v2-ch14.6 的 Git archive 和 main 全部章节标签生成 ZIP 与 bundle，再运行 lab/package.sh。
