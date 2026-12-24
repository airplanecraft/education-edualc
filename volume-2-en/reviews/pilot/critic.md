# Codex 独立编辑评审 · 下册英文第 1–2 章

内校本 edualc-volume-2-en-ch01-02，PDF 物理页 1–42，EPUB 对应段落。对照下册章表、大纲、配套源码与录制。未改书稿。

## 需修订

1. 第 22–23 页，§1.5 纸上对照。查询词为小写 login，B 是 Login button，D 是 LOGIN token。普通区分大小写的包含判断一个也找不到，无法解释表中 B alone。用 Python 3.12 对四张卡实算，区分大小写时 login 得 []，Login 得 ['B']。建议只把纸上实验的查询词明确换为 Login，说明正常搜索忽略大小写，随后将 D 的标题改成 B 的标题就能验证两种解释。实机 check.py 仍用原来的 login。
2. 第 28 页，§2.1 第二次运行 demo 2.1 后，读者仍停在 Project 提示符。紧接着建文件再运行很容易把命令交给提示符。已用 ch02/end 实测，第二次仍等输入。补一句再次输入 Web 并回车，等返回系统终端后再创建文件。同时把 “Change just the value to Wbe” 后省略的保存和再次运行写清。
3. 第 35–36 页，§2.4 先后要求成功回放和故意失配，紧接着却只给成功结果。写明第 36 页录制来自第一条，第二条应看到 Replay mismatch: no matching input，避免把正确的失败误判为操作错误。依据 ch02/start/lab.py。
4. 第 37–38 页，§2.4 从 ch02/start 回根目录，下一段普通交接步骤紧随 Advanced 同级小标题。明确可跳过的范围，指回 “Hand the exercise to the next shift”，并说明此时仍在根目录。第 37 页 “Restore Web ... and replay again. Which observation changed” 只重跑 replay 看不到项目变化。补一次重启助手、核对项目来源并退出，再用相同输入回放。

## 图和小屏

PDF 整本缩略图检查，EPUB 解包后用 Chrome 在 320 px 视口实排两章、前言、使用说明、答案和术语表，页面宽度均为 320 px。代码块内部可横向滚动。六幅 SVG 另做 320 px 灰阶核读，见 critic-view/gs.png。未在实体阅读器测试。

- 第 11 页图 1.1，Write tool 框写入，右侧虚线将读到的内容送回请求框。左侧虚线是测试结果。能回答大纲题。
- 第 14 页图 1.2，上框 today 有 T8，ready 仅 T5。关闭 T5 后两行都有 T8。与第 15 页实录相符。
- 第 21 页图 1.3，/approve 行标明 Written, untested，/verify 仍在看命令，/approve-tests 才准许运行。与第 22 页实录相符。
- 第 31 页图 2.1，首行 API 胜出，去掉启动参数则轮到 Web。第 33 页图 2.2，前两行各有一侧 read 时都收紧，末行双方 write 才可提议写，与 resolve 和 console.session 一致。第 36 页图 2.3，Live 一行标明 online，另两行为 offline。

## 返修复验 · Codex

PDF SHA-256 前缀 d74a0f98，EPUB f7495783。四项通过，未发现相邻内容回归。复阅 PDF 第 22–26、28、35–38 页渲染及相邻段落，核对 EPUB 两章改文，Chrome 320 px 下五个重点段落均为 294 px 可用宽度、294 px 内容宽度。

1. 第 22–23 页限定纸面用 Login。区分大小写只得到 B，忽略大小写得到 B 和 D。第 25 页实机独做仍用 login。
2. 第 28 页补齐再次输入 Web、等系统提示符、保存 Wbe 和重跑。用 volume-2-en/code/ch02/end 临时副本及 Python 3.12 实测，两次手选都出现 T5 Export report，Wbe 得到 Unknown project。
3. 第 35–36 页指明录制对应第一条，第二条失配文字与实际错误一致。
4. 第 37–38 页已增加重启查询和退出，并说明跳读后仍在根目录。实测 API 与 Web 的 /config show 均指向 project.toml，名单从 T8 Login token 切换为 T5 Export report。两轮 ready Web 都回放 T5，ready API 都报告 Replay mismatch: no matching input。
