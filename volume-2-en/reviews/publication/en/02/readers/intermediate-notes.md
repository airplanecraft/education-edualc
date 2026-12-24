封存后对照。试读18题、正稿84题与解析一致。11.1 实跑 x3kjarn4，首次恢复 cli test W4，board write W5，再恢复依次 W6 W7 W8 双 PASS。11.2 owdnq97n 先写 board，恢复 board test W4 cli write W5，套用反序编号报 Stale approval or wrong phase，重新恢复按角色 W6 W7 W8 双 PASS。参考解另跑1旧写过期保留注释、2 API 权限交集、5 T2 T9 T1、6 wrong failed/ready passed/单改规则 expired，8 同名旧工具断言通过。
1. p235 “In the recorded blind run Mobile had M2 ready and M3 waiting for M2.” 紧挨任务泄露结果，最优先移至解析，换样本盲测。
2. p189 “Read its event log” 两题同句且生成器放 solutions 中，合并操作并标明生成器，保留反向测试。
3. p209–210 追溯到 start 可以验证文件来源，不能证明独立实现。可让读者解释一处自己的替换及失败记录。
4. p159 “Cover the bottom row to hide the worktree status.” 图中 Right 位于底部，建议做真实左右布局。
5. p131 希望知道清理回调自身出错时后续清理是否继续，给一个故障演示。
6. p48 如果日志只有创建事件而尚无 proposed，逆向 next 会怎样？注明示例的前置条件。
7. p12 “The interpreter is the program that reads and runs Python code.” 中级会跳过，保留给初学者。
8. p142–143 熟悉 Git 者可以跳过暂存区演练，保留同提交不同工作树的证明。
9. p90 小票号优先是专用技能，若把它复用到毕业项目会破坏同优先级顺序，加一句限定。
10. 最有效的设计在 p193–197，两个 PASS 和一个错误的真实 HTML 迫使我独立写判据。第14章反向审批重做能验证迁移。
