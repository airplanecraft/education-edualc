# 英文前言与第 1、2 章离线核实

执行者 Codex，2026-12-23。范围为英文源稿、配图源、录制、两章 start/end 与习题解答。未修改正文。以下为待修稿哈希。

```json
{
 "verifier": [
  {"sourceHash":"d1093ab3eda2fcaf","chapter":"01-first","issues":[
   {"id":"v1","severity":"must","where":"§1.5 Keep your entry function","claim":"both numbered copies","evidence":"原目录 save-part → 1，import-part → 2，再 save-part → 3。克隆目录的 1 另计。","fix":"改为 the first and latest revisions 或 all three revisions。"}
  ]},
  {"sourceHash":"49e53fd650052a0e","chapter":"02-config","issues":[
   {"id":"v2","severity":"must","where":"§2.2 Figure 2.1 前","claim":"cover the bottom row","evidence":"layers.en.yaml 和 layers.fig.ts 从上到下为命令行 API、项目 Web、用户 Docs。实跑退出后消失的是第一项。","fix":"cover the top row"},
   {"id":"v3","severity":"must","where":"§2.2 末","claim":"Each launch reads the settings once.","evidence":"project.py 的 resolve 先 read(project.toml)，无 override 且文件存在时又调用 choose_project 读取同一文件。","fix":"The assistant reads its settings at startup. Restart it to pick up later edits."},
   {"id":"v4","severity":"should","where":"§2.4 chapter end / exercises.yaml / solutions/ch02_ex2.py","claim":"章末先完成两道练习并恢复设置，随后又要求完成同一练习。","evidence":"ex2 只调用 resolve 并打印 effective=read，未测试 /propose、/approve、恢复。§2.3 末原位还有旧 note，不能据文件存在判断。","fix":"合并为一次作业，要求记录原有文件内容并看 Read only 和 No pending action，核实恢复后 Web 与 effective=read。若不改解答，说明解答仅展示权限计算。"},
   {"id":"v5","severity":"should","where":"§2.4 Follow one recorded tool request","claim":"The local tool returned the line defining a search function.","evidence":"model_lab.py history 与 tool-call.json 显示工具返回完整文件，包括模块说明和函数体。","fix":"说明工具返回整个文件，再让读者在其中找到 def search(tasks, query)。"}
  ]}
 ]
}
```

## 复现证据

- 在仓库根目录运行 `books/mcp/lab/.venv/bin/python .work/edualc/en2/checkpilot.py`，完整运行记录为同目录 verify.log。Python 3.12.12，OFFLINE=1，临时目录下复制 code，排除 .env，退出自动清理。比对 delivery/books-edualc-2.zip 的两章、习题、model_lab.py 和 tool-call.json 共 48 个文件，无差异。
- pytest tests/test_ch02_solutions.py tests/test_solutions.py tests/test_model_lab.py 共 3 passed。临时 start 用对应 end 的 entry.py 和 project.py 补完。第 1 章 test 1.4 通过 1 项，test all 通过 7 项，第 2 章 test all 通过 2 项，两章 save-part 成功。三份 trace 的入口源码和 stdout 吻合，仅归一化临时目录与随机后缀。
- 章节 1 实跑 demo、try、main.py、prepare、消息清单、修复与拒绝、另开会话、克隆与导入、独立修复。HTML 由等待 T5 转为 T8 就绪。Web、API 分别是 button、token，Docs 为 EMPTY，Doc 退出码 1。独立解答返回 PASS R4，外部改动触发 Expired write request，注释保留。
- 章节 2 实跑交互输入、错误名称、引号、缺键、三层来源、权限交集与缺省值、重复创建、回放匹配与失败、history、check。历史回复为 34 输入、42 输出，回放无新调用。check 输出 3 个候选请求并在无配置下以 1 退出。四个解答脚本均单独运行成功。
- 六图按源代码与英文标签核对。图 1.1 为概念示意，脚本直读文件，不存在真实模型对话，§1.4 已区分。选择题逐题核对，按 1 起算，第 1 章为 2、3、1、3、2、1，第 2 章为 1、2、1、2、1、2。无 predict 题。
- 参考 books/edualc/ORIGINALITY.md 及随书 README 的 mini-swe-agent v3.1.0 调研范围，核对 TaskFlow 卡片、Session 审批和失效分支、配置解析、命令与测试，未见与调研记录相冲突的特征。本轮限定离线，无外部源码逐行比对、安装器核验、Windows 实机、在线模型或远程仓库核验。前言安装和版本按本地书目、交付 ZIP 和 README 交叉核对。

## 修订复核

第 1 章 sourceHash `5b6e1afa14777670`，第 2 章 `a5b8af216e119819`。v1–v5 全部关闭，相邻操作无新增事实问题。v1 区分首版、末版与可选导入版。v2 遮第一行。v3 写明启动时读取和重启生效。v4 合并作业，限定参考答案范围，列出实际核验条件。另在临时副本离线实跑两种初态，API 均显示 `Read only`、`No pending action`，缺失的文件未创建，已有文件的 `Web\n` 字节未变。恢复并重启后为 `project=Web source=project.toml` 和 `effective=read`。v5 已说明返回整个文件，与历史记录中的模块说明、函数和循环吻合。
