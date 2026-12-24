# 英文第二卷成书复核记录

独立出版编辑 /root/en2publish。首读记录 SHA-256 与封存值 b95c46f8553fd2581f7cef3d187b365f569c2381777698ff3b0c751faf41efc8 一致。此轮未读大纲。

## 阅读范围

通查 PDF 1–247 页的文字层和 EPUB 各章 XHTML，按章节核对正文、图示、命令、题目和答案，重点细读首个成功、试读三章与最后两章。PDF 视觉抽看 1、11、42、74、118、131、160、202、227、235、239、245 页。EPUB 使用 Chrome 临时拼接章身与原 CSS，360px 框内正文 331px，14 章容器均无整页横向溢出。代码行 .ln 保留 pre，长行需在局部滚动，如第 4 章 pre 实测宽达 615px。未测实体阅读器和纸样。图、题数量依 EPUB 节点计，含图 50 幅，每章 6 道自测、2 个练习，答案区 84 个编号。

|页码|章节与阅读依据|
|---|---|
|1–8|前言把同一问题交给两个助手，页 3 允许跳过卷一，页 6 分清 script、replay、live，页 7 预告 MCP 可能需要联网。|
|9–26|1.1–1.5 图 1.1 给全卷地图。改 Web 的 T5 后 API 同名 T8 不变。拒绝一次再改 search.py，单独验收测试。|
|27–40|2.1–2.4 从保存默认项目到项目只能缩小权限，末两练习把 API 默认值和只读冲突串起来。|
|41–58|3.1–3.5 图 3.1 和第 47–48 页把丢失 written 事件与磁盘已变分开，分叉和交班有实际理由。|
|59–76|4.1–4.5 图 4.5 提醒检查来源，页 74 刚忘记 Web 卡就要求两队都有有效卡。闭卷目标可以做到，跳读者要自行补回这一步。|
|77–91|5.1–5.4 页 89 的演示让 API:T8 意外完成，随后两张同名技能卡要求指明来源。89–90 页另拟的优先级平手规则按号码，与毕业项目按输入序不同，宜点明仅适用本练习。|
|92–107|6.1–6.4 写前拒绝目标和写后另行批准测试分开。页 105 用 project.toml 变动解释报告失效。|
|108–123|7.1–7.5 工具带来源，页 118 让返回的文本看似指令，仍作为数据验证，后接断连恢复。|
|124–138|8.1–8.4 图 8.2 追踪失败时的清理。页 128 空白字符串试验的文字提取顺序异常，EPUB 行内用不可断空格，阅读时应区分纯空白和空串。|
|139–154|9.1–9.5 有意让标题检查先过，再核对阻塞关系。页 151 讨论清理目录前后保留的证据。|
|155–171|10.1–10.4 页 160 的宽度切换连到输入保留，图 10.3 区分结果先后和发起先后，后面同路径新目录问题有铺垫。|
|172–189|11.1–11.7 父进程负责审批，限额与失败任务分开讲。图 11.3 先查文件再决定写或测试。|
|190–207|12.1–12.6 图 12.2 重现标题正确、票据错误。页 202 的冷启动、重叠与修订实验区分清楚。末节模拟规划分支，没有据此推算真实选择频率。|
|208–224|13.1–13.6 有编号的保存件、wheel、实际导入路径和交付收据逐步串起。页 3 的承诺落实到外部目录安装。|
|225–238|14.1–14.4 图 14.1 已提示三个项目各查什么，强项在图 14.2 的真实重启和页 236 的再次变更。练习 14.2 与页 236 重复度高。|
|239–247|答案逐题附理由。术语表主要指向首次引入的章名，试读者遇到卷外条目无法直接查义。|

## 临时副本离线实测

- 环境为 Python 3.12.12、已装 mcp 2.3.0、临时练习 Git 仓库。未重新联网安装 MCP。没有调用模型、使用凭据或访问线上仓库。
- 第 1 章新解压后 check-start 显示 Target: not prepared。demo 选 1.2，Web ready 是 T5，try --finish Web:T5 后 Web ready 变 T8，API 仍为 T8。未填函数时 test all 报 NotImplementedError: Implement select_target。填入参考函数后 prepare search、python -m edualc --learn，依次拒绝、重新提案、批准、请求测试、批准测试，得到 Rejected、Applied search.py (untested)、PASS T8。
- 第 1–12 章每章仅把 end 对应待填模块复制至 start，保留原有启动器，依次 test all、save-part。十二份均生成第 1 版。此为参考代码走 --mine 链路，不能视作读者独立编写十二章。
- 第 4 章在两个项目确认卡片，Web 执行 /memory forget login，切到 API 再切回 Web 后 /new、/memory find login、/context 得 bytes: 0。重新 /memory add 确认再查得 Use short login labels [Web.txt] 和 bytes: 32。可把是否需要重新确认 Web 卡作为闭卷前的问题。
- 第 12 章 compare.py replay 读到首份 board 返回两个空列表，修订轮 serial 4439 ms，parallel 5376 ms，交叠 1684 ms。model_lab.py history 报 New calls: 0，工具 read_line。tests/test_model_lab.py 使用模拟回复。未重测真实模型速度。
- 第 13 章 check-start 后依次 assemble、build、install-check、acceptance、select-build，均用 --mine。记录 Rejected W1 unchanged; resubmitted W3 old request blocked，批准 W6 写、W7 测。Accepted mine，构建 mine-n2580409，wheel SHA-256 为 20fb274f0feff7363a979a29ba18c38caeae9238afa24f4c330640a0fc2cd12a。init-repo --integrated 后 export 检查 Web、API、Docs 通过。四件交付物复制到新目录，verify-release、install 和 alternate 通过，API 与 Web 各 T8，Docs 空。
- 第 14 章 select-build --mine。probe stale-binding 输出 Wrong project registry; no proposal issued。init-repo --pair 起点 b0c83ba。在 drafts 独立编写两个 view，终端返回 ready(project)，看板返回 ready(project), waiting(project)。先试一次错误编号，恢复后批准 cli 写 W3，退出时 cli test W5、board write W4。git diff 仅 cli 有改动。第二次 /resume 发 W6 和 W7，旧 W5 返回 Rejected Stale approval or wrong phase。新 W6 测、W7 写、W8 测后双 done，两个 PASS content。
- 临时分支提交 b6ebe29 和 bc96818，合并后实跑 6 条用户命令，读取新生成的 HTML。Ops 终端 O3、O1，看板标题 Ops 却给 M1 和 M2 waits for M1，Archive 同样串线。export 报 Mismatch: Ops。将 main.py 中 board_view.view("Mobile") 改为传 project，六条复跑正确。单独提交 1859f43，工作区干净，导出成功。
- 仅复制 release、delivered、delivery.json、lab.py 到空目录，verify-release、install 指向新环境 edualc-installed-go0kh0_1/lib/python3.12/site-packages/edualc。handoff-check --target delivered 原始数据通过，Mobile M1、M2 等 M1，Ops O3、O1，Archive 空。--profile blind 通过，Mobile M2、M3 等 M2，Ops O2、O1、O3 等 O2，Archive 空。按页 236 在另一独立副本把 M2 改 done，终端及看板只剩 M3 可做，无等待。Archive 仍输出 EMPTY 和两空列。
- 未全量手做中间章节交互、所有习题或所有平台测试。读者和收件人均由同一审阅人模拟。
