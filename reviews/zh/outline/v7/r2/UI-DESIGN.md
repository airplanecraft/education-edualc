# Edualc 文本终端 · 14 章版

同一终端从上到下显示来源、当前问题、工具结果和下一个选择。普通文字交给助手，斜杠命令只在本地处理。来源统一为 script、replay、live。颜色只作辅助，所有决定用文字标明。

|章|入口与动作|反馈|
|---|---|---|
|1|python lab.py demo|标 script 和工作目录。|
|2|python lab.py check-config，python -m edualc.chat --live 或 --replay|本地检查不联网。现场显示厂商、模型 ID、预算及将要发送的消息，每次确认才发送。只显示缺项名称。|
|3–4|python -m edualc probe --live，python -m edualc ask --live 加问题|区分已读未回传、已回传、直接回答和拒绝。|
|5–6|python -m edualc --learn，加 --live 进入现场|/help、/status、/trace、/inspect 3 查本轮。/step、/next、/stop 控制进度。/exit 退出。事件号和文件路径保留在正文。|
|5、12|/model、/model script、/model replay 或现场 /model deepseek、/model alt、/model other|alt 需可用的同协议第二型号，other 在第 12 章才登记。切换只在轮次结束时生效，换档后空对话。失败维持原选择。|
|7–8|/permissions、/diff、/undo|显示上限、当前可提请项、原文和新文。单独批准一次，默认拒绝。退出后撤销材料失效。|
|9|/verify、/evidence|显示本次版本、结果和遗漏，旧报告标过期。|
|10–11|/clear、/context inspect、/context pin、/context remove、/context compact、/context diff|标清不可删的材料，分别展示前后快照。|
|13–14|edualc、edualc --live、edualc --version、edualc --help|使用安装环境的命令全路径。启动时显示目标目录与允许的文件名，请本人确认。|

## P04 的两问对照

在 --learn 中输入 /clear，只在轮次结束且没有待处理动作时清空对话，不发模型请求。保留系统规则、权限边界、预算与本次去敏事件。每次发出前从最终消息列表依次复制全部允许展示的用户正文到新的字符串列表，不能只记当前输入。两组都用同一脚本，各从空会话开始。第一组保留历史，第二组只在两问之间加入 /clear。两组第一份请求都应保留独有短语，第二份只有第一组还带它。每组恰好两次请求。将清空换成空操作或让每问自动丢失历史，两种故障都必须被发现。原提示符返回后用 /trace 和 /inspect 加事件号核对前后两问。

## 中止与继续

每个问题先用独立的临时消息列表，完整答完才把这一问和全部成对结果并入历史。中途停止或缺号时丢弃未完成的这一问，不撤销实际动作，不退回已用预算。保留去敏事件并提示已发生的操作。下一问只带此前完整问答。
