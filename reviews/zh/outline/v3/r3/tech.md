# v3 r3 技术复核

Codex 独立技术审阅。**大纲通过，无阻塞项。** 五份材料的 P01–P09、21 章交接与主线可离线完成的承诺相符。实际产品与录制尚待验收。

|位置|依据与复核办法|
|---|---|
|1–5，P01|本机 Python 3.12.12 的两次 min 分别得 A10、2。[DeepSeek 工具协议](https://api-docs.deepseek.com/guides/tool_calls/)要求每项调用紧跟配对结果。复测双调用乱序、重复号整组停、/stop 后读取零次。|
|6–9，P02–03|单写者、独占创建与版本复核可实现。本机空目录运行 python3.12 -m unittest discover 返回 5。再用跳过唯一必测项和修改源码后重用旧报告复验，两次均须拦截。|
|10–15，P04–05|规则不提升许可，意图与完成分开提交。按旧、新、部分创建三态恢复，验证分叉副本独立。14.4 在副本实现命令。15.1–2 可用录制，[MCP 规范](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)的发现与调用在 15.3 实连另验。|
|16–18，P06|普通副本可做只读并行。用只剩一轮预算、迟到报告、污染起点、错序应答复验。17.4 的离线恢复已先于安装出现。|
|16.5、19，P07–08|临时库 Git 2.50.1 带空格路径实测，[列表](https://git-scm.com/docs/git-worktree)字段以 NUL 结尾，记录间双 NUL。即使隐藏未跟踪项，指定 normal 后仍得 ?? main.py。界面八页与架构一致。19.1–3 用文本和模拟键序列，19.4–6 另验 100/99 列、24/23 行、审批抢焦点、3 秒轮询、清除历史后拒收在途结果。本机基线未装 Prompt Toolkit，未验证实机键盘。|
|20–21，P09|§4a 已列离线构建依赖、双环境、[命令入口](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)与包外测试。本机默认导入 main 会产生缓存，按约定加 [-B](https://docs.python.org/3.12/using/cmdline.html#cmdoption-B) 后只余 main.py。用同一 wheel 散列、源码外绝对路径和外部应答复验错序零推进、恢复仅创建一次、更新重批、完整列表和首位输出。|

非阻塞细节。ROADMAP 第 15 章的「接入」按 15.1–3 区分模拟与实连。UI-DESIGN 的 Live 定时刷新按 ARCHITECTURE 限于可选实时界面。编写时把这两个范围就地标明，避免把文本模式计入实机验收。未调用在线模型，未运行尚未交付的 Edualc、SDK 或安装包，其他平台待验。
