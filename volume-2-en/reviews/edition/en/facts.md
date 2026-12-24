# Edualc 下册英文独立技术核实

执行 Codex。离线工作目录 fact-run，交付 ZIP 副本 pytest 33 passed in 28.65s。录制脚本仅在副本运行，19 份中 13 份 stdout 完全一致，其余仅临时路径、提交或构建标识、进程号和计时差异，代码步骤一致。配合 lastfull.log、lasttests.log、answers.log 及 fact-run/recovery.log。未发模型请求，未在 Windows 实机试装。核对代码命令分支、清单、图中文字、逐题干扰项、解析与练习验收，未逐一交互重演所有按键。

来源按 ../ORIGINALITY.md 和配套 README 核查，mini-swe-agent v3.1.0 仅登记循环与职责拆分理念。TaskFlow 样例、W 编号审批、卡片与分支恢复、打包及盲测均能追到本项目实现。本轮未独立拉取外部仓库做逐行比对。

答案按 A 起算。每行顺序为章、sourceHash、清单数、六题答案与两道练习证据。

- 01 `a6a44ee419766da6` 2 BCACBA。cards、repair 实录及 workshop.Session。Web 完成 T5 解锁 T8，API 同号卡原已可做。拒绝后重提并批准，独立题仅 R4 通过，R7 已完成、X2 不匹配。中途改文件使原请求过期，保留编辑。
- 02 `13844a447a37c816` 1 ABABAB。project.resolve、console 与 replay。启动参数高于项目和用户，带引号 Wbe 解析后仍须验名。两次练习均由 project.toml 选 API，user=read 限制写入，连同未决请求和磁盘另查。历史结果无法证明新调用。
- 03 `569a5546c133ebe9` 3 ABCBCA。restart、workshop.exercise、session.resume。W1 由原文、目标、第三种版本分别导向重提、测试、停止，不能复用批准。两条增量 reviewed、rejected 从一项待决变成零，单独偏移缺少原状态。
- 04 `b6d31e15b4f8a58a` 4 BBACBB。window、compact、scope、stale、card 和两个解。17+21+18+2=58 字节，57 暂停。Web 的 W7/A2 请求含来源共 58 字节，排除 API 及 A3，旧卡存在仍可因源变化跳过。
- 05 `4139085bfc0a8b86` 3 ABCABC。isolation、skills.discover/select/load。T8 需限定项目，启动读头、调用重读正文。按数字破同优先级平局得到 T2、T9、T1，交换前两条输入结果不变。同名选 project:isolation，独立题新增空项目条件。
- 06 `9d07125058df3624` 4 BACBAC。hooks 实录。空项目拒绝，原卡 waiting，正确写入后独立授权测试 wrong 失败、ready 通过。仅改 project.toml 使旧报告 expired。超时、同字节不同根目录、测试未准分开。
- 07 `261222e1778901de` 5 ABCABC。rules、bridge、test_client。team:rules 与 archive:rules 显式区分。注册空列表与未知项目、超时不同。练习增加 Mobile 后取回 Check the screen，Web 回复给 API 导致 project mismatch。消息只作数据。
- 08 `cb3dc3fe29702d73` 2 ABCBAC。install、plugin.enable 与 lab.run。安装复制、启动登记、禁用清理、移除删除目录。Docs 返回空元组，移除后保留 keep。重复 tool:rules 拒绝，原 callable 仍返回 old。
- 09 `be46409db9aae8a7` 1 BCABCA。trees、factory.init、fixture/check.py。共享提交下各有独立状态，标题测试不保证列内容。两次 commit 各只改一文件，main 仍在初始提交。另例 cli 干净而 board 有 ?? notes.txt，保留未提交改动。
- 10 `5d5d19b915501b22` 3 ABCABC。frames、sidebar.State、screen.chat。72 和 96 列分别余 72 与 62，窄窗 /worktrees。失败保留 14:00 与已有历史，晚帧丢弃。仅观察到消失再出现才更换实例。
- 11 `6c7b3b2b17480dcf` 2 AAAAAA。pair、engine.run、budget.show_usage。角色匹配消息，共享额度预留。cli 或 board 先写的两组分别实跑，重启以新 ID 授权一测、一写一测，两组均 PASS content cli/board。失败版本写入后才能修订。
- 12 `fd115bb754f8ba37` 3 ABCBAC。merge、crosscheck、compare、模型记录。API 需要 T8/T9 及 T10 waits for T9。双漏 T9 报 cli、board-ready。拒绝 A、同文批准 B 可分辨。351+69+362+71=853，5.376−4.439=0.937 秒，重叠 1.684 秒不等于提速。
- 13 `d7bed4a2c94c5b66` 2 BCBACB。alternate、assembly.collect、install.verify 与 lastfull.log 135、139。W1 拒绝、W3 重提、W6 写入、W7 测试。API、Docs 两列暴露固定 Web。核验 listed files 与实装路径分开，旧 wheel 与源改动独立。
- 14 `811b05eadf3eea42` 0 ABABAB。binding、factory.tasks、handoff、lastfull.log 263–298。Ops 修复后 O3、O1，盲测 O2、O1 及 O3 等 O2。借两组真实 workers.json 验证一测一写。盲测 M2 完成后 M3 就绪，Archive 两空列。

## 发现及复核

- V05 must 05-skills/figures/source.en.yaml。图 5.3 的项目版要求检查项目是否缺失，见 ch05/start/skills/isolation/SKILL.md 最后一句。空项目是章末另一道题。原问题文字已更新。
- V08 should 08-plugins/en/chapter.md。移除后 .installed/team-kit 应消失，读者此时只能检查空缺。原问题文字已更新。
- V10 should 10-sidebar/en/chapter.md。跳读时须在首个命令前提醒 Windows 用户使用 WSL，避免初始化后换环境，绝对路径失效。前言已有建议。原问题文字已更新。
- V11 must 11-workers/en/quiz.yaml。q5 正确选项说写入失败，engine.py 先写入再运行测试，失败的是内容检查。原问题文字已更新。

复验完成。图 5.3 已改为 missing project，第 8 章改查安装副本已消失，第 10 章在初始化前说明 WSL 同一环境，第 11 章 q5 已指明内容测试失败。上述两项必修和两项建议均已核销。
