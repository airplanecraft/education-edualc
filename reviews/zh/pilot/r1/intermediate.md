中级代理读者离线预答，尚未打开完整版和参考解。读过 end，非无提示首写。
1 B A A C B。A8/A72 数字选8，字符7先于8选72。A32/A39 都选32，A99/A101 文字选101。三组临时副本 demo 相符。
2 A B A C A B。A8 A72? / 这两张？预测 inspect 有首问与示例首答，回放首问即错，实测一致。先逐字查录制输入，人工 error 则查服务返回的 request denied 并抛错。
3 B A A B A。预计 C 空参数零读，反序后 A 仍为源码，B 为规则。临时内存扩 enum 并以 rules 路由到规则文件，mock Path.read_text 次数0，按 tool_call_id 索引验证 B 为 Serve the smallest ticket number first，A 含 min。
4 A B A A B。预计 AA 第二读后 no-progress，AB 第二读后 budget。解释器独写单请求双轮分支和分派，复用 execute 与 scripted，mock 读取验证均2次。改错编号应停，实见 Missing matching receipt. 未完整闭卷复刻通用循环。
