盲读预测和独立答案（离线代理）
1 BAACB。A8/A42 按号码 A8，按首个不同字符 4<8 选 A42。A6/A9 同选 A6，A5/A13 再错叫 A13，单看同序例不能排除文字排序。
2 ABACAB。A8 和 A42 谁先？→这两张按号码呢？应见 system user assistant user，首问仍在，新问不匹配。先校对本机录制请求；远端 error.message 应报告 request denied，不能拿作首答。
3 BAABA。enum 和固定路径表都加 rules，空对象同号错误且读取零次。A=line B=rules，将 B,A 回单按 tool_call_id 建索引再遍历 A,B，仍先源码后规则。
4 ABAAB。每轮扣一，整组先验编号再调用，读成功才计数，动作和内容成组判重。AA 两次读取 no-progress，AB 两次读取 budget。改 local-1 为 X 后第二次 scripted 应报 Missing matching receipt.，不重读。
