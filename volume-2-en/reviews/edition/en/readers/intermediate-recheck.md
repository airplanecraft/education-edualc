# en2wholemid 局部复核

代理中级读者。新摘要 ce34c9cd006cfa48645ab61987e958550de0a147b86b91f3d8afef0c0fdc61c3。逐页比较两套盲稿全文，再按词序去换行检查跨页差异。正稿241页、试读64页，答案页另存。两份 key 与原盲答、试读记录经 cmp 均未改变。下列为本轮复核，未变化的评分沿用原实测，不把它们计作又运行了一次。

- 正稿 p2、5 与试读 p2 标记 book-v2-ch14.6，正稿检出命令、英文 README 的版本和 DISPATCH 入口一致。只查本地副本，未查远端标签。试读 p5 清楚说明第一窗派工、第二窗到打印目录用 Git 核文件，试读 p4 的三个跳读入口仍适用。
- 正稿 p74、试读 p22 忘记 Web 后现在要求从来源重新确认。临时副本 tmp.ag6HxHBfO0/code，ch04/end 实际双卡后删除 Web，API 仍显示 Return login codes。回 Web 清空再确认，/trace W7/A2 与请求均为 missing title，含 Web.txt 共53字节，未带 A3。
- p179–182、185–188 与试读 p33–41，新叙述给 board 先到的例子。先读对应管道，再等该进程退出，角色决定草稿归属。漏最后 finish 将取不到并行结果。按本版参考 workers.py 补临时 start，test all 实报 PASS queue，cli 34441、board 34442。中断标记和 .binding 排查回到 p185，能在翻到恢复图前核实目录。
- p194–198、205–207 与试读 p48–52、59–61，pdftoppm 以800及600像素长边复看图12.2。左右箭头清楚，左侧传项目保留 API 标题，右侧强制 Web 得到 T5。p195 并列 T9、T2 必须维持输入顺序，有效解决第5章技能外推。p205 在根目录运行，p206 再进入 start，工作目录连贯。拆分后 dispatch.py 和 dispatch_requests.py 均在副本，python dispatch.py replay 三组 PASS，auto serial 20.080、serial 21.622、parallel 21.342 秒均为录制时间。各7次、1157/189，独立重加 response 缓存量 895/895/821，无新增模型请求。改引号仍使 Docs 误显 Web，删掉重试中的准确表达式才适合考查自行纠正。局部修订没有改变上一轮固定 API 变式的判据。
- p226 明确选择带 MCP 的开发环境。实际 ch14/start check-start 指向 books/mcp/lab/.venv/bin/python，probe stale-binding 报 Wrong project registry; no proposal issued。本次未重复全套安装和毕业交付。
- 第5章跨章衔接和第11章进阶各加1分。第12章新图消除了标题和行的歧义，原图12.1 串列提交仍可优化。第4章边界数可抄、第14章盲测旁给结果、图10.2位置等原扣分仍适用。全书97，无新增阻断。
