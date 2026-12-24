代理盲答。按新版页码。未访问解析、参考实现、网络或付费服务。
1.1 B p9 “The local program still opens the file”
1.2 B p9 “a request written in advance”
1.3 A p15 “T2 done Login button”
1.4 C p17 “Title lacks login”
1.5 B p18 “a closed task”
1.6 C p14 “comes from the file”
实测 export 改 T3 open→done，前后都 Matches: T3，后者应空；推演两卡同名全关仍全出。
2.1 A p27 “the sample first reply and your follow-up”
2.2 B p26 “Who spoke”
2.3 B p29 “checks the local settings”
2.4 C p30 “position zero selects the first choice”
2.5 B p36 “the request lists match”
2.6 C p30 “change T2 to T3”
推演把两个 ID 换成 X6 X9，those 仅能回指第一问；改首问首轮失配，改次问次轮失配，拒绝回复不入历史。
3.1 C p45 “The first tells the model what to request”
3.2 A p52 “tool_call_id”
3.3 C p52 “Once all IDs pass”
3.4 A p48 “non-whitespace character”
3.5 C p51 “an error result with the same ID”
3.6 A p52 “an empty or duplicate ID”
推演 rules 登记后按 A/B 索引重排 B/A，空对象保留原 ID 且无读取。
4.1 B p66 “Count one turn per request”
4.2 B p63 “Full history”
4.3 B p78 “Budget caps turns”
4.4 A p78 “withheld, one read”
4.5 B p70 “even the first call to the model disappears”
4.6 B p64 “gain three messages”
实测 end 两组 PASS、marker 为 amber-kite-47；推演 AA 重复，AB 预算尽，各两读，换 ID 找不到回执。
5.1 A p84 “both receipts”
5.2 A p84 “return read-1-2 receipt”
5.3 B p93 “reads=1 requests=1 history=0”
5.4 B p83 “attempts to call the model”
5.5 B p96 “clears history”
5.6 B p94 “cancellation gets its own event number”
推演在 read-1-2 请求后停只读一次；invalid 第二回执无读取。
6.1 B p111 “the count has no filenames”
6.2 B p104 “current package”
6.3 B p108 “Stop at the first linked component”
6.4 A p109 “inspect the root itself”
6.5 B p111 “one address to visit”
6.6 B p104 “__file__”
推演 sample 的 py 和 txt 各一命中，缺入口；倒序仍按 __file__ 取实际模块。
7.1 B p121 “Plan mode, update”
7.2 B p128 “Changed text”
7.3 B p132 “Both attempts leave the list empty”
7.4 B p122 “proposal.target not in self.targets”
7.5 A p127 “records writes inside an updater”
7.6 B p130 “before assigning the replacement”
推演漏审批 ask 且空列表，四字段逐一改动均不继承批准。
8.1 A p141 “plus: new”
8.2 B p141 “Zero or several: stop”
8.3 B p143 “Stop and keep C”
8.4 A p145 “No update in this session”
8.5 B p150 “Review this diff”
8.6 A p142 “compares every character”
实测预览后追加 # foo，Stopped: File changed; edit stopped，标题条件与注释并存；推演重修后 T90 T40。
9.1 B p158 “T2 open”
9.2 A p159 “assertEqual”
9.3 A p164 “records the interruption”
9.4 B p169 “set(required)”
9.5 A p170 “distinct run ID”
9.6 A p169 “run ID and file version”
推演用同标题一开一闭，旧报告替换后 run ID 失配；零发现恢复测试、跳过补跑、超时查等待。
10.1 A p178 “One user each”
10.2 C p186 “The last valid assignment wins”
10.3 A p187 “none of the required consent”
10.4 A p184 “name not in allowed”
10.5 B p181 “including repetitions”
10.6 B p191 “Compare IDs”
推演 archive 分行，reports 给 2，交付仍缺 TASK-104 TASK-217。
11.1 A p197 “at each level”
11.2 B p200 “Exceeding it raises an error”
11.3 B p205 “Reread”
11.4 A p209 “submitted body”
11.5 B p200 “Pinning moves a group”
11.6 C p205 “Compare the version marker”
推演压缩保留 case-17 给约定腾位，正好装下 read-7，减一全停。
12.1 C p218 “return "user"”
12.2 C p219 “reject the entire group”
12.3 C p225 “one successful file open during that task”
12.4 B p50 “Argument validation checks the actual values”
12.5 C p222 “still rates as unverified”
12.6 A p229 “a swapped credential could pass”
推演 A/B 逆序按 ID 配对不读盘，双协议各读一次。两个假值互换才暴露路由错。
13.1 A p243 “generate it where the package lands”
13.2 B p241 “package resources needed by the exercise”
13.3 A p242 “compare the entire hexadecimal digest”
13.4 B p243 “imported file path”
13.5 A p246 “Keep first-task behavior and handle zero arguments”
13.6 B p248 “No proposal or usage receipt”
实测离线安装、比对发布摘要及导出记录。推演只更名仍相同，改一字节失配，交换首 ID 揭穿常量。
14.1 A p254 “Keep input order”
14.2 A p253 “returned list”
14.3 B p255 “File under test”
14.4 B p256 “Record your decision”
14.5 A p258 “Compare every ID”
14.6 C p254 “within each priority”
实测先缺文件，脚本首版 HOLD，去排序后 PASS 5/5。独立加 T1:done:1 和 T4:open:1 得 T4 T99 T14，交换后得 T4 T14 T99。详见 test/ch14/session。
