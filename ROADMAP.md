# Edualc 逐章交付 · 14 章版

[大纲](outline.md) · [产品](PRD.md) · [技术](ARCHITECTURE.md) · [命令](UI-DESIGN.md)

|章|标签|需求|里程碑|文件|必验|页|
|---|---|---|---|---|---|---|
|01|book-v1-taskflow-ch01|P01|成品诊断与修复预告|ch01/edualc/demo.py|自拟两条同关键词、不同状态的任务。先写期望编号，再改状态复跑，指出错误出现的条件。|16|
|02|book-v1-taskflow-ch02|P01|用本地网关发出两次请求，解析真实回复|ch02/edualc/chat.py、gateway.py|读者写 chat.py，随包提供 gateway.py。第二次请求含首问与真实首答，偷换成固定答复须失败。离线验组装及回放失配。|22|
|03|book-v1-taskflow-ch03|P01|接收真实工具请求，校验后只读|ch03/edualc/tools.py、chat.py|有无工具声明和无正文的调用，坏参数零读取。|20|
|04|book-v1-taskflow-ch04|P01|独立重建有界循环，核对读取依据|ch04/edualc/loop.py|从空模块重建，再用陌生短语、拒读与两类停止验收。|22|
|05|book-v1-taskflow-ch05|P02|学习模式、轨迹与 /model|ch05/edualc/inspector.py、__main__.py|停在第二次读取前，查 /model 不增加请求数。|16|
|06|book-v1-taskflow-ch06|P02|只读搜索与定位|ch06/edualc/search.py|在新增目录里分辨运行文件与说明文档。|16|
|07|book-v1-taskflow-ch07|P03|只读、计划与一次批准|ch07/edualc/policy.py|在无人回答时证明没有写入。|16|
|08|book-v1-taskflow-ch08|P03|可预览、可撤销的单文件改动|ch08/edualc/edit.py|撤销后再次修复，保留完整任务编号。|21|
|09|book-v1-taskflow-ch09|P03|独立定位、审批、返修与复测|ch09/edualc/runner.py|独立从未修副本修到通过，换入旧报告应拒绝。|24|
|10|book-v1-taskflow-ch10|P04|每次开工都能读到项目约定|ch10/edualc/rules.py|给另一个练习目录指定不同输出格式，核对两次请求。|14|
|11|book-v1-taskflow-ch11|P04|能解释取舍的请求装配器|ch11/edualc/context.py|压缩一份重复日志并保住最后失败的用例。|16|
|12|book-v1-taskflow-ch12|P05|为同一次读文件请求写两个协议适配器|ch12/edualc/providers.py|两组协议与凭据隔离|18|
|13|book-v1-taskflow-ch13|P06|构建并安装 Edualc 命令|ch13/pyproject.toml、edualc/__main__.py|源码外启动并修复空输入|16|
|14|book-v1-taskflow-ch14|P06|交付一个通过外部验收的 main.py|ch14/start/lab.py、ch14/start/handoff.py|lab.py 调用外部验收器 handoff.py，换输入验收|23|

每章一份英文提交、一个产品标签和独立教学快照。记录源提交、依赖、命令、录制与文件散列。第 1 章演示只传问题给第 2 章。3–13 章先复测上章契约，再解锁本章改动。用 python lab.py check-start、demo、test 核对起终点。第 13 章冻结产品包，先验离线及现场模式。第 14 章提交外部验收材料，沿用同一安装包，禁止将产品源码混入目标。最终项目与逐章代码共用实现。按[来源约定](ORIGINALITY.md)独立开发。

每章核实命令、真实输出、图题和上手练习。第 4、9、14 章核对实排。整书目标 300 页，含所有材料不超过 320 页。章表页数包含速查卡和练习。试读先给完整目录，再放第 4、8、14 章。

## P04 的两问对照

在 --learn 中输入 /clear，只在轮次结束且没有待处理动作时清空对话，不发模型请求。保留系统规则、权限边界、预算与本次去敏事件。每次发出前从最终消息列表依次复制全部允许展示的用户正文到新的字符串列表，不能只记当前输入。两组都用同一脚本，各从空会话开始。第一组保留历史，第二组只在两问之间加入 /clear。两组第一份请求都应保留独有短语，第二份只有第一组还带它。每组恰好两次请求。将清空换成空操作或让每问自动丢失历史，两种故障都必须被发现。先在 10.1 用第 5 章命令表完成两问对照，再于 10.2 加入规则文件。

## TaskFlow 迁移顺序

先在新分支冻结旧试写 main 的 005ca15。保留已经发布的 book-v1-ch01 到 ch04，不改写标签。新版上册按章使用 book-v1-taskflow-chNN，仍从仓库根的 chNN/start 与 chNN/end 练习，第 1–13 章文件栏 chNN/ 后的路径在 start 和 end 各有一份，lab.py 在当前练习根 chNN/start 或 chNN/end。第 14 章文件栏直接列读者起点路径。上册完成后冻结 Edualc 安装包和 TaskFlow 独立示例，包括 search、today、驱动、测试及各自提交。下册另用独立仓库 books-edualc-2，直接放 chNN/start、chNN/end 和 final/，标签 book-v2-chNN。每章先验旧行为再提交新行为。现阶段只规划，不移动代码。

先改第 1–4 章的输入数据、工具路径、预设问答、录制、练习、配图和章节测试。第 2 章起旧版模型录制不得改名复用。正文和仓库同时通过后才能切换读者链接。正式封面在成品终端录制后重绘。
