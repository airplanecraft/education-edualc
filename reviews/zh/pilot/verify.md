# 中文试写 1–4 技术核实 · 首轮待修

2026-12-22，Codex 独立核实者（运行端未显示模型子版本）。配套库尚无 HEAD。临时复制 code，排除 .env、.git、缓存，env -i 仅传 PATH、OFFLINE=1、PYTHONDONTWRITEBYTECODE=1。Python 3.12.12 实跑，另以系统 pytest 跑 tests 得 2 passed（当时仅第 2 章）。各章目录及对应 code/chNN 内文件按相对路径排序依次拼接原始字节，SHA-256 如下。

1. 8f63ae24a6ce71a0774e3d19e596b58a54214d04bb6f3657a954e4929cf079f7
2. c8b448b97fb64386f10f05fe31748f887e6dbfb3e0572659c7b3bee312cc9934
3. c9392b63eeea7e90468347e3dffb8be21e723b5979d014530d1c36e2b88ff450
4. 0103a690558186dc1e2d52b8d89ab76a2c6c9d9d16feadf95d255821ba62e948

## 第 1 章

无离线主线阻塞。start 的 check-start、demo、test、调查通过。A11/A3 交换仍叫 A11，小写 a4 被拒。两份解运行成功，另实际换票 A4/A21、A3/A5、A3/A20 分别叫 A21、A3、A20。自测依次 A、B，依据 1.1 固定请求和 1.3 工具读盘。首句与录制逐字一致。

- V1 建议。两份解只测 min，换错工作目录也能通过。改调用 next_ticket 并打印两项预测和实得。图 1.1 许可分支、原文送回模型仅属设计图，investigate 直接打印固定解释，宜明确本次无回传与授权判断。

## 第 2 章

依次替换清单 2.1–2.6，固定回复、inspect、单问与双问回放通过，换 A3 被拒，写死示例首答触发 AssertionError。迁入第 3 章、故意改名 read_reply 后 NameError，恢复通过。两份参考解可运行。自测 B、A、C、B、待改、C，分别据 2.4、2.2、2.3、2.3、2.5、2.3。

- V2 必修。q5 的相同输入可以都含 tickets.txt。两次 inspect 都输入该名字即可反证，选项无必然成立项。题干补上 2.5 的实际两问与列表不含路径的观察。
- V3 建议。e1 解只组装，未演示题中要求的 mismatch。e2 解只断言非零，其他故障也能通过。核对具体报错及 error 分支，漏抛异常应失败。
- V4 必修。两张卡的 28+133=161、177+131=308 及正文与 recording 和用量账逐项一致，但 console.py 回放只打印 Recorded request 和正文，不能按 2.4 在终端找 Input。traces 把整理卡写作 stdout。明确标注卡片是从 usage 整理，或让命令实际打印该卡并重录。lab/record.py 保存的是网关加工前 payload，各章 request 均缺实发 max_tokens=512，应标明这一边界。

## 第 3 章

按清单拼 tools.py，按说明借完成版 chat 和入口，双问、test 和 probe 均通，probe stdout 逐字等于 trace，编号末尾 2427，账为 288/37。自测 B、C、B，依据声明、配对、整组预检。两份解在 ch03/end 运行均过，逆序 A 仍为源码、B 为规则。

- V5 必修。3.1 说票用数字，1 和 4 章均按字符串。应沿用 A2/A10。3.2 在一个字典里找两处 read_line 也不可行，另一处位于函数定义。修改 chat 后旧解释器已缓存旧模块，需重开并重建 text、request、action，修改 tools 后同理。
- V6 必修。3.4 完成 e1 再跑 lab.py test，check_tools 把 rules 当坏键。实测在同进程 ch03_ex1.install() 后以 runpy 执行 test 触发读盘断言。改用永远未登记的键或隔离扩展练习。两解按文件头从仓库根启动均报 ModuleNotFoundError，改为自行定位 ch03/end。
- V7 建议。3.2 的 read_reply 接受纯空白正文，退化于 2.3，保留非空字符串校验。图 3.2 需与分支相符。

## 第 4 章

start 的 probe 可行。换用完整 loop.py 后 ticket、marker、check 三条 stdout 全等 trace。换 test-123 同步变更，空标记和双标记均返回依据不足。删 messages.extend 后测试以 Missing matching receipt 失败。两组 ask 录制均验证历史、编号、原文、变体短语、答案及用量对应（300/37 后接 397/176 或 397/51）。首问不含短语，但含 system 说明，4.4 应补述。自测 A、B、B，依据 4.1–4.3，q2 的 B 宜明确保留 system。

- V8 必修。4.2 在 start 直接 ask 得 NotImplementedError。仅按清单填入 scripted 和 while 得 NameError: messages，尚缺 imports、seen、reads、count_read。补全初始化清单和写入时机，或在 start 给骨架。4.4 换入第 3 章 dispatch 后 test 报两个参数传给单参函数。解释 on_read 从 dispatch 经 execute、read_line 到成功读取处的传递，补出完整接口。
- V9 必修。ch04/start 和 end 缺 .env.example，不能按 2.3 重做配置。ask 现场代码的 feature 为 probe，录制为 ask，需统一。无密钥仅核对配置失败路径。
- V10 必修。e1 解调用 check_loop.check，A/A 用默认四轮，题目要求两轮，改为显式 limit=2。e2 虽打印缺号，但没有真实第一轮助手请求，且未抛异常也返回成功。保留完整历史只换回单号，断言指定异常。补测图 4.3 缺号、拒绝发送、零预算和 Error 开头成功读取。

## 证据边界

本地对照 ORIGINALITY 指定的 mini-swe-agent 调研副本 3da1817，检查默认调度类和本书叫号、网关、固定键、签名循环。参考 src 与 tests 共 125 个 Python 文件，去空行、行首 import 和首尾空白后各章快照连续三行相同组合数均为零，未见特异重合。此筛查不能独立证明原创。图核到源文和程序语义。未联网核价、安装器、外部文档、公开包或现场 API，未验排版。录制核到本地文件和用量账，未独立证明远端来源。以上问题均待修后复验。

## 复验一 · V1–V10 关闭，新增 V11

2026-12-22，同一核实者，沿用首轮隔离环境与摘要算法。每章起点 check-start、完成版 test、根目录八份参考解均成功。Python 3.12.12 在独立副本运行 python -m unittest discover -s tests，Ran 8 tests，OK。以下是未写入项目的临时副本复现结果。

1. d72d636f92fdacd2893647f21cea340c2ef13be9586330b2183348e6cd31f009
2. 4506b7a892de29d673e851fcd1a66decd5bac215dbf37a25f5b0150e62067f20
3. aba59178f64a0fcfc5be7f9904e8714e8b334ce04625f29dba4a76f65ad5cc14
4. aee50078e214738e4af90d223235bcba3490e2be5a3bccb855e1ece989460c0a

- V1 通过。实际调用 next_ticket，三组解与叫号台同时得到 A21、A3、A20。换 A7/A34 叫 A34。1.3 已限定设计图与脚本实际执行范围。自测 ABBCA。
- V2–4 通过。q5 补入完整列表不含文件名，复跑 inspect 两次一致。两解都匹配具体错因，第二解另检查错误消息。依次拼入 2.1–2.6，固定回复、单问、两问、test 成功，两个 trace 均逐字出现在回放 stdout，正文已区分网关补入的 512。自测 BACBBC。
- V5–7 通过。3.1 用字符串，3.2 区分声明与函数，重启后重建变量已有指示。第 2 章完成的聊天代码迁入后检查通过。按 3.1–3.8 构造两模块，保留起始入口，聊天回放、本地测试及 probe 逐字核对成功。两空格正文遭拒，图 3.2 同步。安装 rules 扩展再跑同进程 test 通过，反序回单配对正确。自测 BCBBA。
- V8–10 通过。4.2 初始化与起点相符，仅替换 scripted 和循环占位，ticket、marker、check 三项逐字匹配。沿正文给第 3 章工具链传 on_read 后测试通过，删 extend 则报 Missing matching receipt。两处模板复制后无密钥检查如期失败，拦截 gateway.send 核对 ask 标签，无网络。两轮预算、缺号、零预算、以 Error 开头的成功读取及拒发均受测。e2 已用真实本地历史改号验错。自测 q1–3 为 ABB，q5 为 B。
- V11 必修。新增第 4 章 q4 未限定本次读取次数。ch04/end 运行 run("?", scripted, confirm=lambda _:False) 得 withheld、1。让同一 scripted 首答的 tool_calls 追加首项副本并把 id 改为 local-2，其余不变，实得 withheld、2，选项只给零和一。题干补明这是首轮仅请求读取 line 一次且成功，之后拒绝发送，才唯一选 B。

## 主编复核 V11

最终第 4 章第 4 题限定首轮单次读取成功。用远端 main 的干净副本执行 lab/check_pilot.py，脚本核对拒绝发送时结果为 ('withheld', None, 1)，与解析一致。题库选项在出书时会重新排列，复核使用选项内容。第 2 章参考解在 005ca15 加入第二次回放，测试核对两次失配及第二次进入 Follow-up。
