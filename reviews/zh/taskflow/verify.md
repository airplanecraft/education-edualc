# TaskFlow 中文试写技术复核

2026-12-22，Codex 独立核实。只读 taskflow 新稿及所链代码。本地 macOS、CPython 3.12.12、OFFLINE=1，以 python3.12 -B 在临时副本运行。未请求模型、使用凭据或访问远端。

## 结果

- 四个原始 start 均通过 lab.py check-start，按正文在副本逐段取清单重建，四章 lab.py test 通过。仓库使用 unittest，discover -s tests 实跑 8 项 OK。检查图例中的筛选条件、消息顺序、分派、配对和预算与代码及实录一致。
- 第 1 章三块输出逐字命中。T2 改 done 后仍列 T1 T2。首答引语与第 2 章同源，34 + 42 = 76。原题解缺二次实验、用错查询词，已由主编修正，复跑 print 仍得 T8 T4，export 在 T3 改 done 后仍得 T3，原始数据保持不变。
- 第 2 章先固定答复，再 inspect，按 2.3 替换 ask 的实参后单问回放成功，再用 2.6 跑两问。两张录制卡均逐字命中，追问 89 + 29 = 118。换首问及只换追问都出现 Recording mismatch。网关源码预留 0.0105 美元、上限 512，按本地系数计算 32768 输入与 512 输出为 0.0104448 美元。未核实时价。
- 第 3 章继承第 2 章聊天实现后检查成功。工具版聊天仍能回放两问。probe.json 所示助手请求和本机回单逐字匹配。拒绝错误参数或整组编号失败时零读取，缺件有错误回单。新增 rules 与逆序按编号显示均通过。
- 第 4 章保留起点的 setup，补入 scripted 和 bounded 后，search、marker 和 check 三份 stdout 命中。将两份现场记录分别作为离线输入，逐轮断言 messages 与 tools，结果分别为 amber-kite-47 和 copper-pine-83，各读一次。单轮双工具得 ('budget', None, 2)。重复与变化分别停在 no-progress 与 budget，错号立即报 Missing matching receipt.
- 自测 21 题逐项核对均有唯一答案。按选项从 A 开始，第 1–4 章依次为 ABBAB、BACBBC、BCBAA、ABBBB。8 个题解均实跑，第二章第一题提供新首问和追问。配套仓库未检出汉字。第 1 章 1.2 的 cd 占位原为中文，已请主编统一。
- book.yaml 的 repoBranch、本地分支、前置页与修正后的 README 均指向 taskflow。核实时尚无对应本地章节标签。发布前另核标签与远端 ZIP。离线未验证外部文档、第三方源码相似度、在线调用、安装器与 Windows/Linux；README 仅声明循环与环境分离借鉴 mini-swe-agent，本地检查覆盖 TaskFlow 样例、分派、配对与停止逻辑，未见外部实现直接引入。

## 审核快照

按各章 chapter.md、quiz.yaml、exercises.yaml 顺序拼接，SHA-256 如下。

- 01-first ef776aa0bb3cb22b323b65d1d3cd409535bcb095855e4e48d69841b328f4522b
- 02-chat ba7b13f603799ccbd6f27e0885c00c7c72f10f72b4c3faf4365281e0e28fe901
- 03-tools 3c137fea9f37d24f4e30d68ed6eb0a2d3b79cf8b449e03f336ef46e0d66f46b5
- 04-loop 0bcc053996d8055d0afd1e4e0a45e52cc5fb32a5db95a61b1bc42e9a27733b0d
