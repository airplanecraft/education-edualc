# 英文内测中级读者 en2mid

代理盲读前言至印刷页 40，另见术语页 42。六图逐页以长边 600 px 查看。先独答，未读答案、解法、其他评审。印刷页 41 在隔离稿中省去，不据此推断成书。Python 3.12.12，两个 start 临时副本，未联网。以下是程序实测与纸面推演，非真人试读。

## 第 1 章

自测 C A C C A A。请求只能建议，工具读取后回填文本，写完只证明落盘。Web T5 完成释放 Web T8，拒绝后复读目标文件。图 1.1 的右虚线把读取结果送回请求，左虚线回送测试结果。
实测 demo 1.2 与 try --finish Web:T5。Web ready 从 T5 变为 T8 Login button，API 保持 T8 Login token。纸面换例预判 B、D，对调后 D、B，若只取首个标题会拿到已完成的 A。额外试 --finish API:T8 得到笼统的 Choose check-start, demo, try, prepare or test。
练习 1.1 读取 tasks 后预判仅 R4，R7 已完成，X2 标题不匹配。目标 edualc-independent-3uyk8vdc 拒绝后仍只查标题，重新提议并批准后新增 open 条件。此时 untested，/verify 检查 python -I -B check.py，再批准测试得 PASS R4。练习 1.2 预判修改使旧请求过期，目标 edualc-independent-j0aw4a54 加 # latest 后确得 Expired write request，注释保留且旧条件还在，已另备新目标。test 1.4 和 test all 分别通过 1、7 项，save-part 得 ch01/1。未实际浏览 HTML、克隆或导入。

## 第 2 章

从 2.1 新副本切入，无需上章目标；按 p.38 跳过选读。自测 A A B B A B。项目覆盖用户默认，参数随进程消失，引号内的错名在注册校验失败，权限取交集，创建前要批准待办，样本无法预言新决策。
先用双 write 创建内容为 Web 的旧便签并备份。练习 2.1 预判项目 API 胜用户 Docs，用户 read 限制项目 write。两次无参数启动均为 API T8 Login token，source=project.toml，effective=read。练习 2.2 两次均 Read only、No pending action，cmp 证实旧文件未变。恢复 Web 后 T5 与 effective=read。test all 通过 2 项。save-part 需仓库根部 parts，本次仅复制两处 start，故 ModuleNotFoundError，不能判成书故障。根目录 model_lab.py history 只按文意推演工具返回代码，未实跑；未检查选读或现场请求。
反例预测参数 API 会绕过带引号的错名，但不能绕过损坏的 TOML。实测前者 source=--project，后者 Check project and permission in project.toml。单次 Docs 得 EMPTY，参数 Wbe 得 Unknown project。API 配置下重放 Web 得 T5，重放 API 不匹配，history 显示 34+42、new_model_calls=0，历史价格未知。

## 中级读者意见（按优先级）

1. 最值得先改 p.32 “It can't extract settings from a file it can't parse.” 再问低优先级文件能解析却含有错名时怎么办。用同一个 API 参数对比 Wbe 与缺引号，分开解析全文件和校验获选名称。
2. p.26 “Predict what will happen to the file” 能查到过期，但难解释为何注释也使审批失效。加一道追问，让读者指出自己审阅的版本与当前文件的差异，重做注释实验。
3. p.15 “run the completed example with one change to its input” 容易以为可任换项目卡号。注明本实验支持的值，复试 API:T8 能解释为何拒绝。
4. p.40 两选题 “You enter the project name again” 可直接排除。改成已批准却因同名文件未写入的诊断，要求提供前后文件证据。
5. p.17 “A function takes input” 和 p.19 “A Python dictionary lets you look up a value” 属于前言先修，可跳过或压缩，保留 binding 与目标的区分。
6. 最有帮助的是 p.23 让 D 与 B 同名来区分两个故障，以及 p.34–35 先移走旧便签再验证是否写入。两处都把单次成功变成可以推翻的预测。
