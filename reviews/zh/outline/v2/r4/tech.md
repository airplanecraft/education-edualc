# 技术复核 r4

Codex 独立审阅指定大纲。**通过，未发现阻塞大纲定稿的问题。** 以下均为非阻塞的实现复验项。探针限 macOS，本轮没有运行尚未交付的 Edualc、模型或完整安装包。

|位置|证据与边界|复验方法|
|---|---|---|
|1–5、17.1|[Python 3.12.12 发布页](https://www.python.org/downloads/release/python-31212/)支持源码版说明。本机 3.12.12 可建 venv，环境内 pip 26.0。[DeepSeek 工具调用](https://api-docs.deepseek.com/guides/tool_calls)要求保留工具消息关联。|预备解释器与 ZIP 后断网，换文件、错配 ID、连续重复、读取前停止，核对读取数和轮次。Windows、Linux 另验。|
|6–10|本机 3.12.12 在空 checks 运行 python -m unittest discover -s checks 得 0 项、退出 5。9.3 同查成功 ID 和退出状态可行。|链接、旧版已变、同名创建、无人批准各验零写入。跳过必测、零项、超时及改后复用旧报告都应拒绝。|
|11–15|SQLite 两次提交与文件核对可覆盖进程中断。15.1–2 只需录制交换，[MCP 工具规范](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)支持分别发现与调用。|在写前、完成记账前、部分创建时中断，分别验重批、补记和停止。关掉外部服务后核对工具建议不能越权。|
|16.1–7|本机 Apple Git 2.50.1 在临时库创建 review A。[工作树列表](https://git-scm.com/docs/git-worktree)实测字段以 NUL 分隔，记录以双 NUL 结束。[状态](https://git-scm.com/docs/git-status)实测新文件返回 ?? a 加 NUL。历史库若落在工作树内可能让侧栏自身产生未跟踪文件。|历史库放在练习库外或预先排除。双树先验干净，再输入半行、改另一树，检查焦点与刷新。查询失败不记消失，成功移除后才记。并行任务共享最后一轮时只准一个领用。|
|17.2–19.3|[build](https://build.pypa.io/en/stable/cli.html) 的无隔离构建须预装依赖，[pip](https://pip.pypa.io/en/stable/cli/pip_install/) 支持本地轮子。§4a 已安排两环境。|在无缓存、断网、无密钥条件下从 wheelhouse 构建并安装，在源码外核对导入路径、资源和包散列。换错序应答时禁止写入，修复后计数仍为一次。|
|20.1–5、§4a|外置应答、独立检查和目标目录分开。函数返回全列表可以验证去重，单行 CLI 可验证首位。|另一人只拿前言四件交付物，在新环境核对同一 wheel，检查空队、交换顺序、重复与退队。副本用 -B，交付目录仅 main.py。拒改、错误恢复、重批编辑分别留证。现场任务未完成时按 §5a 收窄结论。|

离线前提是已经取得解释器、章节包、录制及构建依赖。脚本演练、实录回放和现场自主完成三类证据须分列。
