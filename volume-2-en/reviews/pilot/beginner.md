# 英文内部样稿 · 初学者 en2beginner

按印刷页顺序读 pp.1–40，跳过 p.38 Advanced，核对 p.42 术语表。PDF 缩到高 650 像素查看 pp.11、14、21、31、33、36 全部教学图，另看 p.18 代码缩进。独立代理纸面作答，未读答案、仓库或其他报告，无真人试读、运行或计费证据。

## 1 自测与练习

- 1.1 C，p.10 “It can suggest a file to read.”
- 1.2 A，p.10 “The tool opens it and returns the text.”
- 1.3 C，p.10 “That text can travel with the next request, so the model has something new to work with.”
- 1.4 C，p.20 “At this point you can report that the edit reached the file.”
- 1.5 A，p.15 “after Web ready: T8 Login button”
- 1.6 A，p.20 “Open search.py from the target you checked and reread the condition.”
- 2.1 A，p.31 “2 Project file: Web”及“3 User file: Docs”，图注“Read down to the first available project name.”
- 2.2 A，p.31 “A command-line argument belongs to one launch.”
- 2.3 B，p.28 “This time the program reads the string and stops when it checks the registered names.”
- 2.4 B，p.33 “User read + project write = read”
- 2.5 A，p.33 “With both set to write, the assistant can propose a specific change and wait for your decision.” p.34 “Now approve and open the note.”
- 2.6 B，p.36 “Its historical model usage is marked unknown and its output contains no model response.”

12 题均有文内依据，未对照解析。

**第 1 章**　p.9 先写 Web today=T5、T8，只圈 T5。第一次技术成功信号是 p.13 的 3.12、路径尾为 ch01/start 和 Target: not prepared，第一次业务成功是 demo 圈对 T5。预测完成 T5 后 Web 只剩 T8 可接，API 仍是 T8 Login token，图 1.2 和 p.15 与预测一致。p.16 第二个目录读到 Web T8，第一个读到 T5，先统一目录才比结果。p.18 先把 binding 内容去空白，再拒绝相对地址或缺少 search.py 的路径。图 1.1 右虚线把文件内容带回下一次请求。p.23 预测 B、D；若只回 B，令 D 与 B 同名再试。换成两个同名 open 加一个同名 done 时应保留两个 open 的 ID，单取首项会漏报。

- 1.1 从 start 准备 independent，启动后对照 /status。先读目标 case.json，逐条保留 open 且标题忽略大小写含 login 的一项，排除另两项。/diff、/reject 后重读原件，再 /propose、/diff、/approve，重载核对。图 1.3 橙字处还缺 /verify 查看命令，接着 /approve-tests，对照预写 ID。材料未含 independent 数据，不能把演示的 T8 移作答案。
- 1.2 /exit 后重新准备，启动查看 /diff，末尾加注释并保存。预测旧提案不生效、注释保留。须对照回复、注释和旧条件三者，若条件已变，即使注释仍在也不能算拒绝旧提案。退出再准备。预测未实测。

**第 2 章**　p.27 切回根目录再进 ch02/start，T5 重新 open。首次成功信号为 p.28 输入 Web 后再启动仍询问，写入带引号的 Web 后不再询问且仍是 T5。先预测用户文件单独选 Docs 为空，项目文件恢复后选 Web T5，命令行临时选 API T8，再启动回 Web。图 2.1 依次遮行可还原。若项目文件破了引号，即使指定 API 也要先修文件。图 2.2 两边都写才可提议，先移走旧文件才能验证首次创建。图 2.3 只有 live 可作新决定。p.37 改 API 不影响 Web 回放，API 回放仍不匹配。p.38 用 tool_call_id 对 id 把选择 read_line 与实际文件分栏，不能推出修复完成。跳过选读仍从根目录回 ch02/start。

- 2.1 记下原便笺或缺失状态、用户 Docs/read 和项目 Web/write。仅把项目名改成 API，无参数启动两次，中间 /exit。预计 /config show 来源为项目文件，/permissions 有效 read。
- 2.2 保留项目 API/write，用户 read，重启后 /propose 预计 Read only，/approve 预计 No pending action，核对原便笺内容或仍缺失。退出恢复原值，重启核对 Web/read，退出再 test all、save-part。换成用户 write 且项目省略权限行时会继承 write，要求只读须显式写 read。

## 2 术语复述

- TaskFlow 管卡片，Edualc 帮我改它。today 收未完卡，ready 还要求前置任务已完成，Waiting 表示仍受阻。项目与 ID 合起来定位卡片。
- 模型根据消息提出下一步。工具实际执行操作。代理循环把操作结果送回下一次请求。消息 role 指谁说，content 是内容，请求参数指定操作对象。
- 终端是输入命令看结果的窗口，解释器执行 Python。工作目录决定相对路径从哪算，绝对路径从根开始。binding 指向保存地址的文件，target 才是操作目录。JSON 用文本保存结构化数据，null 在卡片末尾表示无依赖。
- diff 对照旧行和拟改行，patch 是拟应用的修改。approval 放行指定动作，写入与测试分开。revision 是编号副本，manifest 记来源、接口和测试等，digest 标识文件内容。
- 进程是这一次运行。TOML 保存设置键值。解析先读懂格式，校验再检查名称是否合法。配置优先级决定多个来源谁生效，source 指出实际取值处，命令行参数只跟随一次启动。
- 用户上限约束项目能申请的操作。权限交集只保留双方都允许的动作，effective 表示实际范围。待批准提案是尚未执行的具体操作，独占创建遇到同名文件就失败。
- script 按固定安排操作本地材料，replay 对照已存输入重放，live 发新请求。token 是模型处理文本的单位，model_calls 统计调用次数。工具调用 ID 把一次请求和对应结果配对。

## 3 卡点

无 BLOCKING。已假定拿到配套 ZIP，未验证下载。以下均为 MINOR。

- p.5 “Unpack books-edualc-2.zip into a folder where you can edit files.” 第一处要猜的是只有仓库链接时从哪取得这个文件。建议注明对应版本的下载入口，复验能否仅从版权页找到含 README.md 与 ch01 的目录。
- p.16 “Open both containing directories.” p.17 “Leave the second board open in the browser.” 前面关了浏览器，只重开目录。补一句打开第二份 HTML，再试能否做出冲突。
- p.31 “Repeat the temporary API lookup.” 前面刚无参数重启检查 Web，还在助手里。补 /exit，再从 Web 提示符完整走到 API。
- p.37 “The local player can tell you whether it contacted a gateway this time.” gateway 首次出现要靠前后文猜。加一句它转交模型请求，复验能否解释本次离线与历史费用未知可以同时成立。

## 4 阅读感受

p.13 “Could it catch a program that puts the button ticket alone on ready?” 让我愿意继续，数对也能派错人。p.33 “Should a project file somebody handed you also be able to give itself permission to write to your disk?” 让我主动试反向组合。未见明显广告或机器式套话。p.17 “A function takes input, does a piece of work and can return a value to its caller.” 对前言要求会读函数的人略重复，可直接讲 binding。
