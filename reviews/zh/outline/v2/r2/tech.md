# 技术独审 · v2 r2

Codex 独立审阅本目录 outline.md。**通过，主线无阻塞。** 本次核对设计和基础命令。尚未实测 Edualc、正式 wheel、现场模型、终端布局或跨平台交付。

|位置|阻塞与否、证据|复验方法|
|---|---|---|
|1–5，17|不阻塞。脚本按实际工具返回继续，录制按请求匹配。标识回填与[工具调用指南](https://api-docs.deepseek.com/guides/tool_calls)相符。|断网换文件内容、缺号、重号和耗尽轮次。核对每轮结果及真实读取数。现场另录。|
|6–10|不阻塞。单写者、独占新建、受审代码与外部必测清单边界明确。macOS Python 3.12.12 实跑空目录 unittest discover 返回 5。|同名创建须保留原文。让唯一必测项跳过，即使退出 0 也要拒绝。|
|11–15|不阻塞。本机可导入 sqlite3。意图和完成分两次提交，恢复可判别第三态。默认 MCP 只回放，[实连协议](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)另验。|分别在写前、落盘后、部分创建时中断。分叉后检查原件。断网关闭 SDK 和插件复测权限。|
|16.1–7|选读瑕疵，不阻塞。Apple Git 2.50.1 在临时仓库实测[工作树列表](https://git-scm.com/docs/git-worktree)保留 review A，字段单 NUL，记录双 NUL。[状态命令](https://git-scm.com/docs/git-status)受用户配置影响，16.5 应显式加 `--untracked-files=normal`。附录 B 应从 ZIP 另建已有首次提交的本地练习库。|新树放非忽略文件 x，运行 `git -c status.showUntrackedFiles=no status --porcelain=v1 -z` 得空，追加上述选项得 `?? x` 加 NUL。再验半行输入、查询失败保留旧状态、完整列表移除后历史仍可查。|
|18–19，§4a|不阻塞。本机临时 venv 自带 pip 26.0。[离线安装](https://pip.pypa.io/en/stable/cli/pip_install/)与[非隔离构建](https://build.pypa.io/en/stable/)可行，前提是轮子目录包含构建前后端及完整依赖。|断网空缓存建双环境，在源码外用绝对路径运行，核对导入地址和散列。漏资源的包必须失败。Windows 和 Linux 待录。|
|20，§4a|不阻塞。沿用 19 的同一 wheel，工单、响应、独立检查置于目标外。创建和更新分批授权，函数与 CLI 分开验收。|干净目录验空队、逆序、重复和退出。对 A10 A2 A10 且 A2 退出，函数预期仅余一项 A10。再查拒改、错序恢复和仅交付 main.py。现场生成结果另验。|
