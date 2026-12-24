# 初学者盲答（代理实跑，未查解析）
1.1 B。p8「模型（model）根据收到的消息回答，也可以建议下一步去读哪个文件。」
1.2 A。p14「接下来工具按 request 给的名字在选好的目录里读取文件，把实际内容放进返回消息。」
1.3 C。p14「下一轮把这条返回消息也送进去。」结合上题，带回文件内容。
1.4 C。p15「此刻写入工具已经交工，测试工具还没动。」
1.5 C。p12「T8 从等待列消失则是因为它现在能开工。」p7 表 Web T8「Login button」。
1.6 C。p15「用文本编辑器从刚才核过的目标目录打开 search.py，再读一次筛选行。」

## 术语
模型依消息回答或建议操作。工具在本机实际干活。审批是人检查具体提议后准许或拒绝这次操作。智能体循环是任务消息→建议读文件→工具读出原文→返回消息供下一轮再提建议。差异对照旧行和拟写行。绝对路径从根出发。脚本预定建议，回放查看过去建议，现场调用把获准内容发给模型。today 列未完，ready 还要求依赖已完成。

## 记录
p10–18 Python 3.12.12，check-start 显示 Target: not prepared。首次成功是 demo 1.2 Web today T5 T8，ready T5。try --finish Web:T5 后 Web 两列 T8，API 仍是 Login token，核对 HTML 源码 Ready 有 Login button。按清单换入口，test 1.4 OK。目标 edualc-search-_u_etfxz，按 login 预期留 T8。拒绝后仍只有标题条件，再批准写入增加 open，另批测试 PASS T8。重启进程 /status 同目标，test all 7 项 OK，save-part revision 1。
p19–21 练习 1.1 目标 <temp>/edualc-independent-yr9v9v_a。沿用 login，R4 未完成且匹配，R7 已完成，X2 标题不匹配。先读 tasks，运行前也核对了 expected。/reject 前后都只有标题条件，/propose /diff /approve 后磁盘增加 open，untested，/verify 只给命令，/approve-tests 后 PASS R4。
练习 1.2 新目标 edualc-independent-urremhe2。预测旧请求失效（test all 的测试名有提示）。/diff 后追加 # review，/approve 返回 Expired write request，重读仍只有标题条件，注释保留。

## 卡点
BLOCKING 无。MINOR p19「给同事一份仍待办的搜索结果」第一次需要推断本次仍搜 login，case.json 无 query，沿用 p15 能完成。p15「若把所有结果清空，第一条会过，第二条会立刻揭穿它。」让我想试试反例。无明显广告或凑字数句。
