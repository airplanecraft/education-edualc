# 中文下册 v1 技术初审 · Codex

有两处主线交接需修，待复核。仅查大纲和可行性，未验下册成品。

1. 统一起点第 2、4 条、跳读 12、11.3、12.1。通则要求每章 start 有 edualc 源码且从该处运行 python -m edualc，毕业又要求在 ch12/start 验已装包。用 Python 3.12.12 临时环境放两份同名包复测，普通 python -c 导入 start/edualc，加 -I 后导入 demo-env/lib/python3.12/site-packages/edualc。若照通则会拒收或误用开发版。最小修法是把第 12 章列为例外，start 只含外层练习器和材料，指明 release/ 从仓库根复制到哪个空目录，安装、验收和启动统一用环境内绝对路径，绑定和 export 保留在同一 start。验收器以该解释器 -I 子进程核对安装位置。[Python 搜索路径](https://docs.python.org/3.12/library/sys_path_init.html)
2. 6.1、11.3、12.3。示范服务只约定 Web/API，未知项目拒绝，毕业更换 Mobile/Ops/Archive 及 App/Cloud/Lab 后仍须先查服务。未交代谁给固定服务新规则、从哪加载。随交付带两套可信规则档和项目表的对应关系，验收器按指定样本选取，缺项或选择错套先停。复验时两套分别跑，再刻意错配一次。

可行性已核：
- 上册 taskflow HEAD f8063674105b02995433092089c9320b1276aa26，final 要求 Python >=3.12，__main__ 在非 ask 路径查 exercise.txt。实调 ch09/end/fixed/taskflow/search.py 与 ch14/end/today/main.py，Web 输入得到 ['T8'] 与 ['T5', 'T8']。原工具路径固定，下册按计划另给目标适配器。
- macOS Git 2.50.1 临时库，双 worktree、两次单文件提交、切 integration 及两次 --no-ff --no-edit 合并成功，工作区干净。8.1 本地虚构身份需在基线提交前配置，预检 git switch。11.1 加 --no-edit 免进编辑器，分别验分支放到合并前。[Git merge](https://git-scm.com/docs/git-merge)
- Python 3.12.12、mcp 2.3.0 临时 stdio 服务实跑初始化、列举、调用得到 2025-11-25 rules Web。旧版 FastMCP 导入和 protocolVersion 属性在此组合均失败，改用 MCPServer 与 protocol_version 通过。6.2 锁定同一 SDK，示范同步入口怎样用 asyncio.run 进入异步上下文，子进程用 sys.executable。未测离线依赖分发及其他平台。[SDK 迁移说明](https://py.sdk.modelcontextprotocol.io/v2/migration/)
