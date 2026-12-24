# 卷二英文成书审读 · 第二批

首轮 first.md 校验通过，尚未读大纲。按页提取整书文字，对照章节、图题、实作入口、练习及 EPUB 正文，精读入门、实验和交付路径。未逐字校对代码或逐题重做练习。

## 阅读记录（整书 PDF）

- pp.1–8。p.3 “I opened it second” 质疑先怀疑看板的理由。pp.5–7 给出 Python 起点、脚本与回放区别、MCP 安装、Git 和模块保存，解答是否需要卷一。
- 1 pp.9–26。先观察同号工单再绑定目录。图 1.3 p.21 把批准写入和允许测试分开，现场能复现这段空档。
- 2 pp.27–40。图 2.1 的配置顺序和图 2.2 的权限收窄用两道不同问题验收。练习 2.2 单改项目配置后还要看原文件。
- 3 pp.41–58。图 3.2 对照实际文件和前后版本。3.4 分叉计划，3.5 只交日志，要求独自接手。
- 4 pp.59–76。4.2 的一字节边界、4.4 同关键词跨项目搜索、4.5 改源文件后撤销旧卡片，各有可观察结果。
- 5 pp.77–91。图 5.2 把发现用途和读取内容分开，5.4 用同名技能验来源。pp.89–91 按工单号打破平局，此局部要求到 12.3、14.1 改为输入顺序。
- 6 pp.92–107。图 6.2 区分退出码与等待截止时间。练习 6.2 只改规则版本，检验旧报告是否仍有效。
- 7 pp.108–123。图 7.1 追踪标准流，7.3 对同名工具选服务，练习 7.2 用结构有效的 Web 答复考 API 请求校验。安装依赖是离线门槛。
- 8 pp.124–138。p.130 从握手失败回推注册表，图 8.2 看回滚次序，练习 8.2 留一条旧注册模拟冲突。
- 9 pp.139–154。图 9.2 用路径分辨同名文件，9.4 区分标题检查与内容检查，9.5 用未暂存修改判断能否撤掉工作目录。
- 10 pp.155–171。图 10.3 区分查询发起和完成顺序。练习先换 72、96 列宽，再制造失败快照。
- 11 pp.172–189。清单 11.2 pp.179–180 涉及进程、连接、等待和回收，跳读难度最高。11.5 剩余额度和 11.7 中断恢复使并行任务超出性能比较。
- 12 pp.190–207。图 12.2 p.194 追踪标题与行。练习 12.1 让两边都漏 T9，检验独立预期。p.202 给出冷启动、重叠时间和费用边界。12.6 讨论 read_rules 和 delegate，配套 DISPATCH.md 另行计量完整交付。
- 13 pp.208–224。13.1 收集最新修订，13.2 查安装来源，13.3 跨进程刷新批准，13.4–13.6 用交接目录复装。练习 13.1 复制后改模块检查摘要覆盖面。
- 14 pp.225–238。图 14.1 p.227 用三个项目覆盖依赖、同优先级与空表。pp.228–230 自写草稿，图 14.2 p.231 核中断状态。14.4 换输入再验，练习 14.2 再改 M2。
- pp.239–244 共 84 条自测答案，pp.245–247 为术语表。EPUB 每章 6 题，答案 84 条，ZIP 内 28 份练习解答齐全。抽核第 5 章同名技能及第 14 章空项目答案。

去掉页脚、断词和非字母数字后，EPUB 14 章 1430 个 p 元素均可在对应 PDF 章找到，另计图题 50 条。抽看 pp.21、71、130、179、194、202、231 命令、代码和图表，未见切字。Chrome 以 360 CSS 像素 iframe 排入解包 XHTML 和原 CSS，14 章无整页横溢，60 个 pre 需块内横移。证据见 audit/browser、audit/screen.png、audit/spread.png、audit/mine.log。未测原生阅读器、纸张打样、Windows 或手动 curses 操作。

## 离线实跑与存档回放

- Python 3.12.12、Git、现成 MCP 环境，临时解包，禁用包索引，未调用模型。第 1–12 章把 modules.json 指定的 end 参考模块复制到 start，逐一执行 test all、save-part，均退出 0。用 --mine 验证保存和组装链，前十二章未自行编写全部模块。
- 第 1 章 demo 1.2 显示 Web ready T5，try --finish Web:T5 后是 T8 Login button，API 仍 T8 Login token。7 测试通过。跳过 /verify 直接 /approve-tests 得 No test request。重建练习，按 p.20 拒绝、重提再批准，得 Applied search.py (untested)，/verify 显示 python -I -B check.py，批准后 PASS T8。
- 第 12 章 ch12/end 的 demo 真实合并，分支检查都过，API 和 Docs 报 ['board-ready', 'board-waiting']，Web PASS，修复后三项目全过。compare.py first 与 replay 回放首轮空板及修订轮，修订串行 4439 ms、并行 5376 ms、重叠 1684 ms。test_model_lab、test_dispatch、test_ch12_evaluate、test_ch14_capstone 共 6 项通过，模型部分为替身或存档。
- 最终 ZIP 另解至 latest，SHA-256 78ff4ed8aebbd89309ccb160ec06b77884843f3595007733f4c2e9e36f2efc9f。比对前次实跑目录，差异限于替入参考实现的 12 个 start 文件、两份 README 和 dispatch.py、dispatch_requests.py。最终版重新执行 OFFLINE=1 python3.12 dispatch.py replay 与 python3.12 tests/test_dispatch.py，均退出 0。auto serial、serial serial、parallel parallel 各 7 请求、[1157,189]、三组 PASS。20.08、21.622、21.342 秒是存档时长。DISPATCH.md 明示首次拒绝按策略执行、路由重试提供确切表达式，不能推断自主完成率。
- 第 13 章 assemble、build、install-check、acceptance、select-build 均用 --mine，通过 mine-jyb2klow。另验 --reference。第 14 章 probe stale-binding 得 Wrong project registry; no proposal issued。自写草稿，新建并行任务，批准 CLI 写入退出时 cli test W3、board write W2，重启 /resume 后分别 W4、W5，批准 W4、W5 和新测试 W6，均 PASS content。两临时分支提交、合并后 export 首次拒绝 Ops，错行是 M1 和 M2 waits for M1。把固定 Mobile 改为 project 并提交，导出、verify-release、install、handoff-check 全过。--profile blind 返回 Archive [] []、Mobile ['M2'] ['M3 waits for M2']、Ops ['O2', 'O1'] ['O3 waits for O2']。兑现了首轮预期。

## 问题与复验（均可选，未发现出版阻断项）

1. P2。p.5 固定 book-v2-ch14.4，最终 ZIP 两份 README 指出扩展需 book-v2-ch14.6。按 p.5 检出者可能错过增补。在 p.203 加一句增补位置和 ZIP 选择。复验从 12.6 单独进入，确认能区分原练习与 DISPATCH.md。
2. P3。pp.89–91 局部排序规则可能带入后文。可在 12.3 追问沿用第五章的卡会在哪组数据露馅。复验用同优先级 T9 在 T2 前。
3. P3。p.194 图 12.2 四框近似串行，可从 API 分标题、行两路，在行一路标 Web。复验遮住正文指出错误调用方。
4. P3。第 6 章 16 个 pre 中 12 个在手机宽度需要横移。可在合法断点拆行，再测 360 像素并复跑粘贴代码。
