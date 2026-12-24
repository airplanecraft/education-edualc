# TaskFlow 中文第 05–12 章独立技术核实

2026-12-22 · Codex · 首轮。以下按核实时的文件定位，后续修改需另记复验。结论为离线示例可跑，正文有两处需要更正，暂不作为发布验收。

## 问题

1. **必须修正 · 06 §6.2**。按交互环境只导入 Path 和定义 root 后，运行以 `for name in FILES:` 开头的练习，得到 `NameError: name 'FILES' is not defined`。若直接贴入 search.py 顶层又缺 root。请注明在补齐 read 后重启 Python，并导入 Path、从 edualc.search 导入 FILES 和 read，设置 `root = Path("taskflow")`。名单检查应与参考代码一样先排除 root 本身是符号链接的情况。
2. **必须修正 · 12 §12.3**。正文把 EDUALC_ANTHROPIC_MODEL 列作现有配置。ch12/end 未读取此键。providers.py 仅把 ANTHROPIC_API_KEY 作为假字典索引，training.py 对 /model other 固定返回离线说明。实输 /model、/model other、/model，前后保持 script。请明确未接入第二家现场网关，删去尚无实现的配置名。
3. **应修正 · 09 §9.3**。approved.txt 位于书稿 traces，不在 ch09 配套代码里。approved.json 未存 stdin。请提供读者可见的记录或删除文件承诺，并记录三组文本输入及 practice 工作目录。直接在 end 运行会令版本指纹与录制不一致。
4. **应修正 · 05、07、10**。正文演示主要用 end，README 要求完成 start。建议清单 5.1、7.2、10.1 后各补一句回到 start 替换对应占位、运行 python lab.py test。06 的 read 也应提示验证。
5. **应修正 · 06 起的符号链接测试**。在 ch06/end 用 unittest.mock.patch 模拟 Path.symlink_to 抛 OSError，lab.main(["test"]) 输出 OK (skipped=1) 但返回 1。严格检查跳过项有理由，应明示返回原因，避免读者以为纸上练习能使测试通过。未在 Windows 实机测试。

## 运行记录

macOS，Python 3.12.12，OFFLINE=1。只从配套代码复制本次 8 章、solutions、tests 到临时目录。所有 start 的 python lab.py check-start 均正常。下表的测试数为逐章累计套件，各章存在重复用例。哈希为首次运行时 zh/chapter.md 的 SHA-256 前 12 位。

|章|正文摘要|未改 start 的 lab.py test|补后与 end 通过数|参考解测试数|自测题号与答案，首项为 A|
|---|---|---|---:|---:|---|
|05|87fe2e0fb3fc|event 占位，3 错|3|1|22–26 BBBBA|
|06|2938d770176d|read 占位，3 错|6|2|27–29 BAB|
|07|ed2a41b4021e|decide 占位，2 错|8|2|30–34 BBACB|
|08|117ba2c775b0|通过|11|1|35–39 ABABA|
|09|8900617a35bc|少两条断言，2 失败|17|2|40–44 ABBBB|
|10|7a2792a3e63b|snapshot 占位，2 错|19|1|45–47 BBB|
|11|7a7435d968be|通过|22|1|48–52 AAAAA|
|12|1bc87f199a13|通过|26|2|53–58 BABABB|

核对 05–12 共 37 道自测题，未见答案冲突。另核第 21 题，零预算返回 budget，选 B。05、06、07、10 仅以 end 对应函数补起点，09 按正文两段代码给 old、fixed 各补两项。8 份成品和补后起点各通过 112 项。16 个参考解均已执行，09 第一题按提示批准三次。用 unittest discover 按章跑 test_chNN_solutions.py，12 项通过。22 段编号清单均可定位，最长 35 行。

24 份 JSON 录制比对通过，合并测试输出流，忽略计时、首尾空白、临时路径及 run 的随机值。09 approved 按正文创建 practice 并从正文取输入，其余按录制命令执行。额外核对如下。

- 05 的两份回单仅一次读取。06 搜 lower 有三处命中，显示限制为一时隐藏两处，入口仍选 search.py。07 的计划写入零次，重复权限演练未放行 tasks.json。
- 08 分 hand、once、session 三份。手改后 LOGIN 和 export 分别得到 T2、T3。拒绝后 T1、T2，批准后只剩 T2，新进程不能撤销。单会话反向预览后另行批准，再登记 report.py 并更新，最终打印 T3。
- 09 旧版从 2 项通过到 3 项中 1 败、4 项中 2 败，修正版 4 项通过。practice 从 HOLD 到 PASS，随后运行正文的旧报告和源码修改实验。空集合、跳过、超时、输出界限和相同时间戳测试均已运行。
- 10 清空前后回答均可为完整编号，历史以 users 为准。11 固定 convention 后失败证据消失，移除后重新出现 case-17。12 两种离线样本各读取一次，max_tokens 按预期触发 Incomplete response。

## 边界

只核实本地实现与书中离线行为。遵照离线约束，未请求服务商、查在线文档、比对外部项目源码或运行现场模型。已读 ORIGINALITY.md，登记参考为 mini-swe-agent v3.1.0。当前检查不能替代外部来源独立比对、最终仓库标签核验、版面校对与读者评审。
