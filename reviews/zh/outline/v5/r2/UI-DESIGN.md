# Edualc 终端界面设计

[需求](PRD.md) · [数据与权限](ARCHITECTURE.md) · [第 19 章及交接](ROADMAP.md)

## 在双栏出现之前

第 2 章在章根用 python lab.py check-config 本地核对配置，只显示缺项名称。第 2 章 `python -m edualc.chat --replay` 显示 replay，标明仅匹配已录内容。现场用 `python -m edualc.chat --live`，显示 live、服务商、模型 ID、预算和待发材料，每次确认后才提交，第二问可核对前一答。第 3 章 probe --live 显示工具请求、本地结果与未回传状态。第 4 章 `python -m edualc ask --live "Read the marker in line"` 沿用这行。离线脚本标 script。失败时保留原来源，并指出哪一项配置或材料缺失。

第 5 章在 --learn 输入 /model 查看当前选择，/model script 与 /model replay 在离线模式选择来源。--learn --live 仅可选择获准的现场配置，用 /model deepseek 或 /model alt 选不同 ID，17.4 用 /model other 选另一厂商。成功换档后开启空对话，缺配置保留原选择。切换只在轮次完成后生效，确认后才可把消息送往选定模型。查询和选择都不计模型调用。第 17 章再显示后端的能力和缺失字段。

第 19 章底栏沿用同一来源标记。第 21 章离线分别用 `edualc run task.json --fixture responses.json` 和 `edualc resume task-21 --fixture responses.json`。现场在独立目录使用 `edualc run task.json --live` 与 `edualc resume task-live --live`，两个示例编号分别换成本次启动实际打印的编号。

## 启动与退出

第 19 章在章根用 `python -m edualc --learn` 练文本命令，选装组件后用 `python -m edualc --tui` 打开双栏。第 20 章安装后用 `edualc --tui`。Worktrees 的 Live 页可见时每 3 秒发起一次查询，上次尚未完成就跳过。切离 Live 页或关闭侧栏后停止查询。切回时先标记旧数据，首次成功后更新。退出请求遇到未发送的草稿时先询问是否丢弃，退出后恢复终端。

## 布局

目标是让使用者输入下一条消息时能看到另外两项任务的状态。下面是静态示意，样例名和数字均为虚构。左侧始终是当前会话，底栏标出真正的执行目标。右侧高亮只代表浏览选择。

```text
Edualc  /  desk                             │ [Worktrees]  Agents  Tasks  +5
                                            │ Live     History     Updated 2s ago
Find the queue bug.                         │
                                            │ ● main             current
The patch keeps the A prefix.               │   ./desk           clean
One review is still running.                │
                                            │ > review           changes
                                            │   ../review A      agent 2
                                            │   testing          1 file
                                            │
> Also check the empty queue_               │ Enter details  Esc back
────────────────────────────────────────────┴─────────────────────────────────
desk  main     script    2 reviewers     usage unknown    Ctrl+X S  sidebar
```

宽度至少 100 列且高度至少 24 行才分栏。右栏目标占三分之一，最窄 34 列，最宽 58 列。主区留出至少 60 列。标签条保留当前页，放不下的标签随焦点滚动，+N 表示折叠数量。工作树页内另有 Live 与 History 两个视图。标签不为每次任务重复创建。

低于任一阈值用单栏，侧栏内容按需在当前区显示，Esc 返回草稿。恢复宽屏沿用原来的显隐、页签和选择。标准输入非交互时禁用全屏控制符、快捷键与后台轮询，沿用普通任务入口。缺依赖时给出降级原因和文字命令。

## 八个面板

|页签|文字入口|列表与详情|空态或故障|
|---|---|---|---|
|Worktrees|/sidebar worktrees|当前根目录标记、分支或短提交号、路径、改动、锁、关联任务。详情展示最后观察时间和可用检查。|无 Git、目录失联、无权查询和已移出列表分别标注。|
|Agents|/sidebar agents|代理编号、任务、最后公开动作、状态。详情按关联查看差异、测试与用量。|未登记的负责人显示 unknown。|
|Tasks|/sidebar tasks|工单、步骤、负责人和待验条件。详情列阻塞原因与缺失项。|没有工单时提示 /plan。|
|Files|/sidebar files|已授权的项目树和受限文本预览。|链接、二进制、过大或无权读取时给原因，不自动加载。|
|Diff|/sidebar diff|当前候选的基线、目标、增删行和版本。|源文件变动后标 stale，回主区重新检查。|
|Context|/sidebar context|本轮实际送出的允许展示片段、来源与省略标记。|尚无请求显示空态。字符估算带单位。|
|Usage|/sidebar usage|模型、任务、请求数、输入输出令牌与费用。|无回报显示 unknown，区分 script、replay、live。|
|History|/sidebar history|当前项目的会话、任务与检查点，详情只读。|没有记录时说明记录范围，不自动恢复。|

/sidebar 单独使用打开上次页，首次为 Worktrees。/sidebar worktrees 总是回到 Live。/sidebar close 收起。/worktrees 显示一次当前列表，/worktrees toggle 在工作树页开关右栏，/worktrees history 进入工作树观察历史。文字模式下 toggle 切换列表显隐偏好并提示当前模式。工作树历史停用时保留 Live，历史页说明如何把 .edualc/local.json 的 worktree_history 设为 true 并在主区确认，或在主区运行 /worktrees history clear 清除。清除须在主区明确确认，面板没有破坏性操作。

## 输入、焦点与颜色

|按键|作用范围|结果|
|---|---|---|
|Ctrl+B|无审批时|收放整个右栏，收起时焦点回到原草稿。|
|Ctrl+X 后按 S|无审批时|在主输入与右栏切换，关闭时先打开。前缀等待 1 秒，超时取消并给提示。|
|Tab / Shift+Tab|右栏|向后或向前循环八页，保留各页选中编号。|
|↑ / ↓|右栏列表|选择上一条、下一条，禁止越界。|
|Enter|右栏|仅展开详情。详情按 Esc 返回列表，再按一次回主输入。|
|Esc|右栏列表或前缀等待|返回输入或取消前缀。审批中只取消本次待批动作。|

主区普通 Enter 只按当前输入模式处理。待批动作到达时冻结原草稿并把焦点给独立审批框，显示目录、操作、当前差异和一次许可范围。默认不批准，丢弃进入弹窗前已排队的确认键。用户须主动选择批准并再次确认，文件变化使此次确认失效。结束后返回原位置。终端截获快捷键时用文字入口，使用帮助可查映射。

深色默认底 #20242B，正文 #F4F1E8，焦点 #FFD166，完成 #81D5AE，异常 #FFA094。当前目录用 ●，选中行用 >，错误和过期必须附文字。支持无颜色模式、ASCII 替代和高对比主题。按显示列裁切中英文路径，完整路径在详情换行。过滤控制序列，避免文件内容改写屏幕。刷新只改变化的行，禁止抢走输入和滚动位置。

## 验收脚本

1. 在 120×32 终端输入半句，用 Ctrl+X、S 看 Agents，切到 Tasks。模拟任务完成后到达旧的运行事件。核对任务仍为完成，草稿一致，模型请求增量为零。
2. 宽度 100→99→100，另测高度 24→23→24。选中行消失时保留列表焦点并显示记录已离开，不能把 Enter 转给下一条。检查中文路径、无颜色和键盘全流程。
3. 在右栏查看差异时注入审批并发送旧 Enter。变更基线再试，写入计数保持零。手动拒绝后草稿仍在。
4. 在临时仓库添加未跟踪文件，观察下一次成功刷新。模拟超时，保留旧值并标记时间。移除干净练习树，回 Live 等完整刷新，再确认只在工作树历史看见原路径，普通 History 不新增会话。
5. 关闭 Git 或卸载可选组件的独立测试环境仍可用 /sidebar tasks。退出界面后原终端回显与光标恢复。录制实际终端和版本，不能以布局草图验收。

**来源提示**　模型来源值统一为 script、replay、live。--fixture 是离线 script 的外部数据。Worktrees 页的 Live 只表示本机状态刷新，旁边标 local Git。恢复现场工单时显示原任务号和新对话提示，先展示待授权信息，再允许下一次发送。

## P05 与 P09 的单文件更新

交互式 run 和 resume 由人确认工单允许的文件和操作上限，默认关闭更新。策略拒绝更新时，在同一进程暂停。仅可经本地菜单在上限内开放该文件的更新提请，核对当前基线和差异，再逐次批准。另开学习会话无效，重启不继承授权。暂停不推进应答位置。取消或无交互输入时拒绝退出，保留原文和已确认进度。主区显示任务号与拒绝原因。输入 /permissions，选「仅本文件 → 文件名 → update」，再显示差异和单独批准选项。

## P04 的两问对照

在 --learn 中输入 /clear，只在轮次结束且没有待处理动作时清空对话，不发模型请求。保留系统规则、权限边界、预算与本次去敏事件。每次发出前从最终消息列表依次复制全部允许展示的用户正文到新的字符串列表，不能只记当前输入。两组都用同一脚本，各从空会话开始。第一组保留历史，第二组只在两问之间加入 /clear。两组第一份请求都应保留独有短语，第二份只有第一组还带它。每组恰好两次请求。将清空换成空操作或让每问自动丢失历史，两种故障都必须被发现。原提示符返回后用 /trace 和 /inspect 加事件号核对前后两问。
