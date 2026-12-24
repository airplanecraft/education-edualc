# 第一章技术复验 · Codex · 2026-12-22

通过，无阻断。PDF SHA-256 为 1f7e7f8d02a58c490da32bdaef8f45068aa176c6bfa8226c69902de2f0711b15。sourceHash 为 85995c7018c004bacf97c0c79a1bad398e5b83a63fdff3de5fc827d316fa9b5b，算法同 verify.md。核对 PDF 提取文本并查看第 17、18 页渲染。

macOS 临时副本 OFFLINE=1，Python 3.12.12。check-start、demo 1.2、try、prepare search、填清单后 test 1.4、交互和 test all 均通过。仅替换随机临时目录，cards.json、repair.json 与 stdout 全文相符。

|项|复验证据|
|---|---|
|V1|两端生成文件固定写 LF 字节，新增字节断言，章内 7/7 通过。未实测 Windows、Linux。|
|V2|第 18 页注明副本沿用当前代码、重新 prepare、带引号的修订路径。实跑 clone-lab、在副本 save-part、原目录 import-part 成功生成第 2 版。|
|V3|实查 manifest.json 含 test 为 python lab.py test all、result 为 passed。导入复验成功。|
|V4|系统 pytest 9.1.1、Python 3.11.9，pytest code/tests -k ch01 收集 2，2 passed。|
|V5|demo 1.2 仅出看板和清单，无自动审批。消息示意已说明脚本直接读文件比对。|
|V6|第二次 /diff、批准写入、python -I -B check.py、PASS T8 均与实录及第 17 页吻合。|
|V7|第 18 页有 /exit 和可信代码提醒。练习 1.1 解答断言拒绝后文件字节未变，说明排除 R7、X2，实跑 PASS R4。1.2 实跑 Expired write request、Local edit preserved。|

逐题按内容核对，源稿正确项 B/C/A/C/B/A，成品重排后第 19–20 页为 B/A/C/C/C/C，第 22 页答案与解析全部对应，均唯一。无 predict 题。
