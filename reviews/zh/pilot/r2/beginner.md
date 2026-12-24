初学者代理盲答，先读 blind.pdf，未看解析。Python 3.12，OFFLINE=1，临时副本。
1 B A A C B。A8/A30 应 A8 实 A30，3 小于 8。A6/A9 对，A9/A23 错，实跑一致。
2 A B A C A B。B4/B21 后追问这两张，inspect 应保留首问。换首问回放在第一轮停，只换追问在第二轮停。mismatch 对录制，error 查服务拒绝。
3 B A A B A。声明和本机表都加 rules 定位固定路径，空参数原号拒绝、零读取。按 tool_call_id 建表，再按请求 id 顺序查。
4 A B A A B。每轮先扣一次预算，整组查编号后执行，按动作及结果比较，AA 两读 no-progress，AB 两读 budget。错号应停止，不得再次请求。
