# 第一章技术核实 · Codex · 2026-12-22

暂缓通过。sourceHash 为 cffeb5e96800bc05d7419c040693cb6577249a4b3c0b158f4d7ba48c9c393af5（volume-2 下 chapters/01-first、code/{ch01,tests,solutions} 排除 __pycache__，路径排序后逐文件 shasum -a 256 再对清单取 SHA-256，未提交快照）。

macOS，Python 3.12.12，OFFLINE=1，独立临时目录。check-start、demo 1.2、try、prepare search、填清单 1.1、test 1.4、交互实录、test all 六项通过。仅替换临时根路径，cards.json 和 repair.json 全文匹配。HTML 的 Web Ready 仅 T8 Login button，Waiting 空。两份测试脚本单独执行通过，独做 PASS R4。图 1.2 和 1.3 与实录相符。q1–q6 均唯一选首项，依据依次为 §1.1、§1.4、§1.4、repair、cards、§1.5。无 predict。未在 Windows、Linux 安装实测，未核验远端仓库。

对照 ORIGINALITY.md 所列 mini-swe-agent v3.1.0 与本地 ref 3da1817（本地未见版本标签）。审读 ch01 的 Session 文件快照、写入与测试分批审批、失效分支、Web/API 同号工单、两个测试脚本与解答。与参照项目 DefaultAgent 消息、模型和执行环境分工不同，未见特有实现移植。另比对全部 Python 连续三个非空去首尾空白行，无相同片段。此项不能单独证明原创。README 尚缺设计启发说明。

|id|severity|where|claim|evidence|fix|
|---|---|---|---|---|---|
|V1|must|workshop.py prepare、/propose|Windows 可照做|write_text 默认系统换行，字节匹配要求 LF。临时副本将 search.py 改为 CRLF 后 /diff 得 No request，/propose 得 No matching repair|生成时固定 LF，覆盖 CRLF 回归，双目录同步|
|V2|must|§1.5 留下自己的入口|裸 import-part 可选择目录|实测退出 1，提示 import-part PATH|给出 python lab.py import-part "副本保存命令打印的修订目录"。clone-lab 复制现有代码，须在副本重新 prepare，恢复原始代码另解压|
|V3|must|§1.5、training.py|保存测试记录|实测仅 entry.py 和 manifest.json，后者只有章节、接口、来源、文件名和摘要|按大纲第 42 行记录测试范围和结果，并核查导入|
|V4|must|code/tests|规定测试命令能验收|系统 pytest 9.1.1，Python 3.11.9，pytest code/tests -k ch01 收集 0，退出 5。断言写在模块顶层|封装 test_ch01_* 函数并保留脚本入口|
|V5|should|§1.2、图 1.1、§1.4|脚本会把返回消息送入下一轮|Session 直接读取字节并匹配，无消息队列；demo 先自动审批、PASS T8，后换目录出看板|标明总图是架构示意，说明脚本模拟范围、两个目标与自动演示|
|V6|should|§1.5、workshop.py|/verify 展示实际命令|提示 python check.py，实际当前解释器 -I -B check.py|展示真实参数，再录 repair|
|V7|should|§1.5、解答 e2|重新进入助手之后直接运行系统命令；解答呈现排除依据|需 /exit。解答只显示 PASS R4，未给 R7 已完成、X2 不匹配或拒绝后重读证据|补退出动作与解答证据，提示仅导入本人可信代码|
