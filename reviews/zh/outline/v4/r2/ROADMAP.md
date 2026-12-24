# Edualc 逐章交付路线

[大纲](outline.md) · [产品要求](PRD.md) · [架构](ARCHITECTURE.md) · [交互](UI-DESIGN.md)

以下均为计划标签。仓库和发行版待创建，实际提交号在逐章验收后登记。每章在产品库形成独立提交，在教学库导出同号起点、终点、独立测试与去敏录制。产品线保留完整可安装项目。

|章|计划标签|需求|主要交付|关键文件|本章必须能区分的结果|
|---|---|---|---|---|---|
|01|book-v1-ch01|P01|成品诊断与修复预告|edualc/demo.py|成品定位与修复预告分开|
|02|book-v1-ch02|P01|识别来源、构造消息并读出回答|edualc/chat.py|同进程第二问与旧样本，--live 不静默降级|
|03|book-v1-ch03|P01|接收文字或工具请求，校验后只读|edualc/tools.py、chat.py|只有工具调用而无正文，坏参数零执行|
|04|book-v1-ch04|P01|独立重建有界循环，核对读取依据|edualc/loop.py|合书重建，脚本和现场分别查证两轮消息|
|05|book-v1-ch05|P01|学习模式、轨迹与 /model|edualc/inspector.py、__main__.py|第二次读之前停，/model 查询零调用|
|06|book-v1-ch06|P02|只读搜索与定位|edualc/search.py|运行文件与同名旧样例|
|07|book-v1-ch07|P02|只读、计划与一次批准|edualc/policy.py|一次批准与变更后重批|
|08|book-v1-ch08|P02|可预览、可撤销的单文件改动|edualc/edit.py|当前版本撤销与冲突拒绝|
|09|book-v1-ch09|P03|独立定位、审批、返修与复测|edualc/runner.py|独立返修，拒绝旧报告、跳过或缺项|
|10|book-v1-ch10|P04|每次开工都能读到项目约定|edualc/rules.py|格式偏好与不可覆盖的限制|
|11|book-v1-ch11|P04|能解释取舍的请求装配器|edualc/context.py|两轮出站快照互不覆盖|
|12|book-v1-ch12|P04|保存、恢复和分叉的本地会话|edualc/sessions.py|分叉核对各自路径与同版检查包|
|13|book-v1-ch13|P05|从计划到中断续做|edualc/plan.py|创建许可不能更新，先开范围再批差异|
|14|book-v1-ch14|P05|会复用步骤，也能拦住一次修改|edualc/extensions.py、usage.py|副本 /usage 与原助手不变|
|15|book-v1-ch15|P05|接入一个只读的 MCP 规则查询工具|edualc/mcp_bridge.py|主线模拟发现与授权，另验 SDK 实连|
|16|book-v1-ch16|P06、P08|只读子任务与主会话的合并判断|edualc/reviewers.py、worktrees.py（选读）|独立反例与重复意见。选读增加 /worktrees 单次查询|
|17|book-v1-ch17|P06|两个适配器与可解释的停止原因|edualc/providers.py|复用 /model 接不同协议，17.5 拒绝错序文件|
|18|book-v1-ch18|P06|同条件、分副本的对照报告|edualc/arena.py|同一基线与受污染副本|
|19|book-v1-ch19|P07、P08|离线面板、模拟键序列与可选实时右栏|edualc/panels.py、tui.py（选读）|八页文本和模拟键序列。选读验真实焦点、刷新与历史|
|20|book-v1-ch20|P09|制作安装包并在干净环境评测|edualc/release.py|安装版恢复后独立转换更新权限|
|21|book-v1-ch21|P09|可移交的候补 CLI 与验收报告|handoff.py|同一包，首次测试前退出，恢复只创建一次|

## 每章如何提交

1. 拟建产品库 airplanecraft/edualc。每章先将读者可观察的成功与失败写成独立检查，按书中顺序小步提交。提交题目使用英文，例如 `ch19: keep the draft when a review finishes`。本地完成后按实际提交号冻结，禁止移动已公开标签。
2. 拟建教学库 airplanecraft/books-edualc。每个 chNN/start/ 含前章终点与本章空接口，chNN/end/ 导出同章产品标签的源码。另带 lab.py、checks 和练习输入。第 1 章是成品演示，第 2 章清空重建。第 14 章只合入通过人工检查的副本改动。第 21 章练习根不放同名源码。
3. 交接清单记录标签、产品提交号、导出文件散列、测试入口、依赖锁与真实录制索引。正文只引用已冻结的命名代码区段。逐章运行 `python lab.py check-start`、`python lab.py demo` 和 `python lab.py test`，在终点与下章起点复测相同契约。英文测试和代码按独立实现约定审查。
4. 每章按书线执行技术、教学、双读者、命令复制、练习与配图检查，修正后重验。完成全书再从干净下载包顺读、跳读与独立交付。推送、许可证和对外发布另行确认。

## 里程碑的边界

- **ch16 → ch19**　先用两份普通副本练并行。选读再用 Git 查一次列表。ch19 主线通过 /sidebar 和 python lab.py keys 验证纯文本面板与焦点。19.4–6 单独验真实终端和 Git，只有这套实测通过才声明支持完整版。
- **ch19 → ch20**　无组件环境验证回退。含可选依赖的环境再验证 --tui。用 python lab.py evaluate 启动安装环境的绝对路径，隔离源码目录。保留实际 wheel 散列与测试报告。
- **ch20 → ch21**　复用完全相同的 wheel。产品仓第 21 章提交外部验收材料，包内源码不变。教学目录提供独立 handoff.py、工单、封存测试与只读外部应答。目标 waitlist/ 起初为空，最终只允许 main.py。安装版离线恢复只补未完成动作。现场自动完成与人工接管分开报告。

ch09 起固定检查进程使用独立空缓存。ch20 和 ch21 恢复现场任务时新开模型对话。ch21 交付者只在本地核验过程记录，接收者用独立测试复核产物。
