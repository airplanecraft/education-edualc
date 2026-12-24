# 中级代理盲读记录
读印刷页 1–21、23。无明示跳读段，从 p5 本地入口到 p10 启动，再回看 p7–9 理解 Web 工单与消息。pdftoppm 长边 540 看 p9、11、16。Python 3.12.12 私人副本实跑，管道模拟终端输入，未试 Windows、全新安装或真人试读。看板核对 HTML 源码，未开浏览器。
## 六题封存
1.1 B。p8 “也可以建议下一步去读哪个文件”。还没有文件原文。
1.2 A。p14 “工具按 request 给的名字在选好的目录里读取文件”。字典描述请求。
1.3 C。p14 “把实际内容放进返回消息”。下一轮携带工具结果。
1.4 C。p15 “文件改了”，p16 “已写入，未测试”。只能验磁盘。
1.5 C。p7 “要根据报表里最常见的错误修改登录按钮的提示语”，p12 “after Web ready: T8 Login button”。API 的卡原本可开工。
1.6 C。p15 “从刚才核过的目标目录打开 search.py，再读一次筛选行”。与原条件比。
## 实操
p10–12 check-start 为 Target: not prepared。demo 1.2 Web today T5 T8，ready T5。try --finish Web:T5 后两列 T8，Web-board.html 的 Ready 有 Login button，Waiting 空，API Login token 不变。
p13–18 prepare search 后补 entry.py，test 1.4 通过。/status 为 script，目标 edualc-search-n1j54ci4。示范 case 一次读到 expected，非盲测。拒绝后仍只匹配标题，另启进程重拒再提议，批准后 untested，再申请及批准测试 PASS T8。重开进程 /status 仍同目标。test all 7/7，save-part 修订 1，clone-lab 另备目标全测通过并保存，原目录 import-part 得修订 2。
p19、21 练习 1.1。目标 <temp>/edualc-independent-829b0bmp。遮住 expected 预测 R4 保留，R7 已完成，X2 标题不匹配。/status /diff /reject 前后 cksum 2827656494 128，重读只比标题。重启 /diff /reject /propose /diff /approve 增加 open 与原条件取交集，untested，/verify 只请求 python -I -B check.py，/approve-tests 后 PASS R4。回路为任务→脚本请求→目标目录读取→工具内容回到下轮，实际脚本没调用模型。
练习 1.2。另备 edualc-independent-7_jly6sg，预测旧请求失效。/diff 后追加 # retained 再批准，Expired write request，原条件和注释都在。此前 test all 的测试名已暗示结果。
迁移。另备 edualc-independent-i7wmni4c，预测测试命令相同但脚本有变也不应执行。/verify 后给 check.py 加注释，/approve-tests 得 Expired test request，注释仍在。另用练习 1.1 改后函数试 A open LoGin、B done login、C open LOGIN again、D open Logout，预测 login 需同时返回 A C，实得 ['A', 'C']，排除只取第一条也可过原测试的做法。
