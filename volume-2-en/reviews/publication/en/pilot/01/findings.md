# 英文试写出版审计

可沿用本轮写法。盲读原文见 first.md，封存摘要未变。判断限于两章内部样张。愿意购买的理由是能用同一组故障练习分清数据来源、审批和测试。免费 API 参考能解释单个调用，很难替我安排两边测试都过却各自指向不同项目的交接练习。如果后续每次实验都要照抄成品再回答一串指令式提问，我会逐渐失去购买兴趣。以上为模拟判断。

## 逐页阅读依据

- 第 1–8 页封面把依赖画成 T5 到 T8 的箭头，前言 “Both passed.” 引出项目识别。第 5 页明确区分系统和助手提示符。第 6–7 页环境与保存路径可以跳读。完整 PDF 前 11 页提取文本同原样张一致。
- 第 9–14 页两张 T8 防止只看 ID。图 1.1 的虚线回答了文件内容如何返回，实线却从读取直接到审核。第 12 页问题表补足了证据区别。第 13 页第一次运行与图 1.2 一致。
- 第 15–19 页同一张卡换列但自身内容不变，换目录又能复现两个视图冲突。清单 1.1 和 1.2 分开讲路径选择和消息示意，后者明确只是纸面模型。到第 19 页才明说搜索混入已完成任务。
- 第 20–24 页图 1.3 把 “Written, untested” 单独列出。第 22–23 页把 D 改成和 B 同名，可区分大小写和提前返回。第 24 页能比较不同版本。第 25–26 页换目标和改动已审核文件的两道练习回应前言。
- 第 27–32 页明说演示目录重置，先观察进程结束后输入消失，再写 TOML。图 2.1 的优先级还配有低优先级文件缺引号的反例。第 33–35 页图 2.2、重名文件和空审批把权限与具体提案分开。
- 第 36–38 页图 2.3 和两类回放让读者辨认来源。第 39–40 页交接练习要求恢复 Web，第 41 页两组答案均有解释。第 42 页仅列首次引入的章节。
- 解包 EPUB 后以 Chrome 320 CSS 像素读取七个正文 XHTML。两章各三图六题，核对了切换提示符、清单、答案与术语。未测实体阅读器。未调用在线模型。

## 实跑

Python 3.12.12，解压随书 ZIP，两个待填函数采用 end 参考实现。第 13 页 check-start 返回 Target: not prepared，demo 输入 1.2 得 before Web ready: T5 Export report。完成 Web:T5 后是 after Web ready: T8 Login button，API 仍是 T8 Login token。第 18–23 页 prepare search 后依次见 Rejected、Proposed search.py repair、Applied search.py (untested)、Requested test: python -I -B check.py、PASS T8。7 项测试通过，保存 my-build/ch01/1/entry.py。

保留该目录转入 ch02/start，demo 2.1 输入 Web 得 Web ready: T5 Export report。配置写 Wbe 得 Unknown project: choose Web, API or Docs，改回 Web 恢复原卡。临时 API 得 project=API source=--project，重启恢复 project=Web source=project.toml。第 36–38 页实见 Replay mismatch: no matching input、Input: 34  Output: 42  Total: 76，另一条记录为 New calls: 0。第 2 章测试 2 项通过，保存 my-build/ch02/1/project.py，两章均有 manifest.json。另验第 40 页 API 持久配置，Read only 后 No pending action，文件仍不存在，恢复 Web 后 effective=read。未逐项运行所有支线。

## 建议

无必修项。以下按优先级列为可选改进。

|位置|影响|建议|复验|
|---|---|---|---|
|第 31–32 页 “Repeat the temporary API lookup.”|刚检查 Web 的读者可能还在助手里，命令与后两行又跨页|把 START-HERE 的退出提示并入正文，分明两种输入位置|从 Web 提示符开始只读正文重走|
|EPUB 清单 1.1、2.1 和两次带参数启动|9 个 pre 局部横滚，清单 1.1 内容宽 561，可见 270。可能漏掉命令末尾|输出和命令用可折行样式，保持复制文本，Python 保留缩进|320 像素看清末尾 API 并复制执行|
|第 10–11 页图 1.1|实线跳过补丁来源|在审批前补明脚本或模型提出修改|请读者指出谁提出、谁批准、谁写入|
|第 13–14、19 页|多次遮挡、指读和预测让中级读者等得久|提前一句点明搜索故障，保留第 23 页最有区分力的实验|第 13 页能说出将修哪一种误报|
|第 42 页 Glossary|只有章节名，查词仍需翻章|给六个词各加一句定义或改作带节号的索引|从 Approval 能直接定位第 10 页|
