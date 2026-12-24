# 英文卷二整书阅读记录

独立出版编辑 /root/en2pub3。此时未看大纲。按 PDF 1–247 页文本、EPUB 同章节结构和正文交叉检查，逐章核对节次、图题、实操和题目，重点精读入门、选章与交付路径。PDF 图像抽看 110、178、202、234 页。没有逐字校对每行代码，也没有用硬件阅读器或纸样。

|PDF 页|逐章依据|
|---|---|
|1–8|第 3 页说明卷一提供模型工具循环，本卷自带起点。第 5 页界定 Python 函数、字典、失败测试的基础。|
|9–26|图 1.2 对照 today 与 ready，图 1.3 让读者定位已写未测。1.5 的拒绝与单独批准为最终恢复做铺垫。|
|27–40|图 2.1 的来源优先级与图 2.2 的权限约束分开。练习 2.2 用磁盘上的便笺判定只读。|
|41–58|图 3.2 要比较现场文件和前后版本。3.4 分出计划后仍共用文件，避免误以为 fork 已有隔离。|
|59–76|4.2 以字节预算决定保留内容。图 4.4、4.5 用项目和来源版本排除同名或失效偏好。|
|77–91|5.1 故意关错 T8，图 5.3 检查同名技能来源。练习 5.1 明订同优先级按编号，需和后续按输入顺序的产品需求分开。|
|92–107|6.3 只有写权限时是未测。图 6.3 和练习 6.2 利用检查条件改变让旧报告失效。|
|108–123|图 7.1 标出本地服务输入输出，7.4 用调用方保留的项目核对回包。7.5 补连接中断。|
|124–138|图 8.2 从握手失败逆查撤回范围。练习 8.2 用已注册同名工具验证原有状态。|
|139–154|图 9.2 说明三个同名文件位置，9.4 的标题检查证明有限，9.5 回到提交与目录的区别。|
|155–171|图 10.3 用乱序结果检验状态更新。10.4 同目录名再出现要查目录实例。练习 10.1 给出 72、96 列边界。|
|172–189|图 11.2 的两项审批在实跑中确实可能交换顺序。图 11.3 用文件与日志决定恢复动作，练习 11.1 和 11.2 对调角色。|
|190–207|图 12.2 分离标题与行的参数。12.3 双方都漏 T9 仍可相同。第 202 页辨别冷启动，第 205 页给出修复提示的力度及完整计时。|
|208–224|图 13.1 追溯模块，图 13.3 查安装来源，图 13.5 核交付物。练习 13.1 用篡改副本检查摘要。|
|225–238|图 14.1 检查依赖、平局、空集。第 229 页要求改两个标题。图 14.2 对照停机前后，14.4 要在接收端换输入。|
|239–247|答案 239–244，术语 245–247。两格式 84 组自测题号与答案选项顺序一致。每章 6 题、2 练习，28 个解答路径均在 ZIP 内。|

## 实跑与回放

在本目录新解压 ZIP，Python 3.12.12，OFFLINE=1。没有向模型发请求。

- ch01/start 的 check-start、demo 1.2、try --finish Web:T5 实跑。Web ready 从 T5 Export report 变 T8 Login button，API 保持 T8 Login token。用 end 的 entry.py 补齐起点，test all 共 7 项 OK。prepare search 后检查 /diff，/approve 得 Applied search.py (untested)，/verify 后 /approve-tests 得 PASS T8，save-part 得 Saved ch01 revision 1。
- 12.6 的 tests/test_model_lab.py 在替身上验证 delegate 和 read_rules。dispatch.py replay 实际重建 Git 样例，三组均 PASS。原记录 auto serial 20.08、serial 21.622、parallel 21.342 秒，各 7 次、1157/189 tokens。没有重新计量推理速度。第 205 页明确给了正确表达式，不能据此推论自主修复能力。
- 先用 --reference 排练。probe stale-binding 输出 Wrong project registry; no proposal issued。曾在草稿仍为 Draft 时排队，改好磁盘草稿并未改变待批差异，遵第 230 页另开新项目。新的 board W1 先到，选 cli 给 W1 被拒 Rejected Stale approval or wrong phase。重新读取编号后成功。合并前两分支各 PASS，合并后 Ops 标题下竟有 M1 和 M2 waits for M1，Archive 同错。把 main.py 中固定 Mobile 改成 project 后复验正常。
- 再用 2–12 章 end 中 modules.json 所列参考模块填入各自 start 并执行 save-part。于是实测的是保存和装配机制，未独立重写全部模块。ch13/start 依次 assemble、build、install-check、acceptance 加 --mine，ch14/start 的 select-build --mine 通过，构建 mine-qtcdmqk0。全新 init-repo --pair 基线 ffbc9cb。自写两个视图草稿，CLI 用 ready(project)，Board 返回 ready(project), waiting(project)。并行派发，cli 写 W1 后退出，cli test W3、board write W2 恢复成 W4、W5，board test W6。两支各 PASS content。提交 6e0b6d1、ab21f9e，合并后修路由 a7e4276，export 通过。
- 将 lab.py、release、delivered、delivery.json 四件复制到空目录，verify-release、install 成功安装 edualc-2.0.0。在新安装上 handoff-check --target delivered 得 Mobile M1 / M2 waits for M1、Ops O3 O1、Archive 空。追加 --profile blind 后 Archive 空、Mobile M2 / M3 waits for M2、Ops O2 O1 / O3 waits for O2，均 PASS。未做跨操作系统验证。

## 排版抽验与可选改进

用 EPUB 英文章节和内嵌样式在本机 Chrome headless 将正文限制为 350 CSS px，检查段落、图、预格式块、表格和节的实际宽度。第 12.5 节计时表容器 350、内容 409，支持横滚，最后一列初看不可见。可缩短列名，把秒数单位放到表前，复验重排后 350 宽能直接比较时长与重叠。PDF 202 页整表可读。图 7.1、11.2、14.3 的纵向方框风格相近，11.2 容易让初读者按先后顺序读两项并列审批。可改为并排两条审批记录，用两种返回顺序问读者下一次应授权哪项。均不妨碍完成主线。
