1.1 B p9 “opens the file”
1.2 B p9 “request written in advance”
1.3 A p15 “T2 done Login button”
1.4 C p17 “Title lacks login”
1.5 B p17 “mark the matching task done”
1.6 C p9 “text it returns can change”
2.1 A p36 “first answer and follow-up”
2.2 B p26 “Who spoke?”
2.3 B p29 “checks the local settings”
2.4 C p29 “choices[0]["message"].get("content")”
2.5 B p36 “paths and directory names out”
2.6 C p38 “Match each input”
3.1 C p58 “tools lists available actions”
3.2 A p58 “id pairs with tool_call_id”
3.3 C p52 “Once all IDs pass”
3.4 A p48 “Empty assistant message”
3.5 C p44 “Return error”
3.6 A p52 “before dispatch reads even the first file”
4.1 B p78 “Spend one turn”
4.2 B p62 “Supply the tool declarations separately”
4.3 B p78 “Budget caps turns”
4.4 A p78 “withheld, one read”
4.5 B p69 “return ("budget", None, reads)”
4.6 B p64 “You should gain three messages”
5.1 A p83 “prepared a receipt”
5.2 A p83 “original call ID”
5.3 B p91 “Keep events and counts”
5.4 B p83 “attempts to call”
5.5 B p97 “fresh system instruction”
5.6 B p94 “its own event number”
6.1 B p104 “The last step requires a run”
6.2 B p104 “Dot means current package”
6.3 B p108 “Stop at the first linked component”
6.4 A p109 “one level below the root”
6.5 B p110 “The unit here is a line”
6.6 B p104 “Record the loaded path”
7.1 B p121 “Plan mode, update”
7.2 B p128 “Changed text: ask again”
7.3 B p133 “Wait at ask”
7.4 B p120 “local set of rules”
7.5 A p129 “assert writes == [first]”
7.6 B p130 “Old text changed”
8.1 A p141 “Minus: old, plus: new”
8.2 B p141 “Zero or several: stop”
8.3 B p143 “Stop and keep C”
8.4 A p144 “this session has no update”
8.5 B p150 “Review this diff”
8.6 A p142 “base version is the complete content”
9.1 B p158 “status check should”
9.2 A p159 “both expected lists”
9.3 A p164 “records the interruption”
9.4 B p168 “Read passed and missing”
9.5 A p169 “r.get("run_id") == token”
9.6 A p171 “Approve a fresh run”
10.1 A p178 “One user each”
10.2 C p183 “Last valid value”
10.3 A p187 “policy mode”
10.4 A p183 “Allowed files”
10.5 B p181 “complete ordered lists”
10.6 B p189 “entire ordered list”
11.1 A p197 “return [snapshot(item) for item in value]”
11.2 B p203 “narrow the question”
11.3 B p205 “Record new marker”
11.4 A p209 “Find submission”
11.5 B p200 “front of the optional candidates”
11.6 C p205 “version marker”
12.1 C p219 “single user message”
12.2 C p219 “entire group”
12.3 C p224 “same loop”
12.4 B p50 “empty object decodes successfully”
12.5 C p222 “rates as unverified”
12.6 A p229 “swapped credential”
13.1 A p244 “launches that command”
13.2 B p241 “package resources”
13.3 A p244 “SHA-256 digest”
13.4 B p243 “imported file path”
13.5 A p246 “failing input”
13.6 B p248 “No proposal or usage receipt”
14.1 A p252 “keep the order”
14.2 A p253 “expects a list”
14.3 B p255 “File under test”
14.4 B p256 “Before your first approval”
14.5 A p258 “Compare every ID”
14.6 C p252 “digits in an ID”

## 练习与证据
代理离线抽跑及推演，非真人。未看答案和 solutions，未调模型。首次成功 p10 Ready；首次犹豫 p28 离线跳转。p3 “who opens it?” 使我继续。
01-first|p15 修改 T2 后两张都 done，预期空、实测 T1 T2。export 的 T3 改 done 仍命中，已恢复。
02-chat|p27 实测 T10 T11 留在首问，those 未重复它们，改首问后 replay 拒绝。仅改追问应在第二轮拒绝。远端 error 单独报错。
03-tools|p53 回放看见空 content。推演增加 rules 注册和校验，{} 原 ID 报错、读取 0；按 ID 建索引再按 A、B 输出。
04-loop|p63–78 实测 end 测试与 marker 一读成功。推演两轮 AA 读两次停重复，AB 耗尽；错 ID 不再读。
05-cli|p84、93 实测第二次请求停下时 reads=1 history=0。invalid 两回执，仅 read-1-1 读成功。
06-search|p102 实测 called 指向 taskflow/search.py。推演两份样本第 1 行均命中；交换同内容候选仍以调用后的 __file__ 判定。
07-policy|p132 运行两个策略测试通过。推演无审核则 ask 且 writes=[]；按原四元组相等才批准，四种单改均拒。
08-edit|p145 实测提交、撤销、再提交三条 Applied。推演 T90 T40 保序；预览后添注释应冲突，注释和旧条件都留存。
09-tests|p168 实测 skip 退出 0 仍 HOLD。推演 T1 done 与 T2 open 应只留 T2，旧 run_id 不可替用。空发现恢复测试、跳过恢复必测、超时排查等待。
10-rules|p190 三个规则测试通过。推演 archive 用 lines 输出 TASK-104 和 TASK-217，reports 给 2，不能交付完整列表。
11-context|p197 嵌套复制测试通过。推演压缩保留 case-17 腾出 convention，恰好容纳时配对完整，少一字符整轮停。
12-adapters|p225 实测两个协议各读 1，四项测试通过。推演反序按 ID 归位本身读 0；other 和 deepseek 用不同假值分别捕获。
13-install|p243 实测 release 离线安装和记录导出，p254 校验成功。推演改名不改摘要，改一字节失配；T8 T3 与反序首项不同。
14-project|p254–266 实测缺文件、HOLD 到 5/5 PASS，版本 e48fb071。干净目录 T9:open:2 T4:done:1 T3:open:2 T6:open:1 得 T6 T9 T3，交换得 T6 T3 T9。全关闭函数返回 []。
