# 第 12 章英文实验独立核实

在临时副本设独立 TMPDIR 和 OFFLINE=1，运行 python3.12 dispatch.py replay 及 python3.12 tests/test_dispatch.py，均退出 0。没有联网或调用模型。仅核对指定说明、驱动、测试与录制。未独立核实发布包、Git 标签或模型二进制指纹。

## 必改

1. DISPATCH.md “There was no separately reported cache count.” 与全部 21 份原始响应相冲突。以 auto-delegate.json 为例，response.prompt_eval_count 为 150，response.prompt_eval_cached_count 为 125。三次各 7 份记录分别求和得到 895、895、821。建议替换为 “Look under response.prompt_eval_cached_count in each recording. The seven counts sum to 895 for the planner’s run, 895 for forced serial and 821 for forced parallel. Keep these counts separate from the input total. Cache reuse also varied across runs.” 建议给 tests/test_dispatch.py 加逐组断言，现有 replay 只校验输入和输出。
2. Follow a request 第 4 步要求每个审批 ID 按前缀直接回查请求，读者无法完成。auto-retry 返回了最终表达式，审批标作 auto-route-write，auto-route-test 绑定修好的完整 main.py，测试决定没有同名模型调用。建议改为 “In result.json, find auto-board0 and auto-board1. Their SHA-256 digests match, yet only the second draft was approved. The last 12 characters of each decision ID repeat the first 12 characters of its digest. For the route, match auto-route-write to the stripped call in auto-retry.json. The separate auto-route-test decision covers the entire repaired main.py. Replay reconstructs the file and checks the digest for you.” 说明 decisions 按 ID 排序，不能用数组顺序判断先后。
3. Predict one failure 未指出六行工单来源，且 Follow a request 第 2 步容易让读者将 plan 中的 strategy 误认为选择结果。建议给出 “Open dispatch-runs/auto/auto-delegate.json and find request.messages[0].content. Each row gives the ticket ID, status, priority and prerequisite. Ticket IDs belong to a project, so the two T8 rows describe different tickets.” 再明确 “When the planner requests read_tasks, the driver takes the strategy from the subsequent delegate response.” 若第三列字段含义未核实，可省略名称，改为 “For this exercise, read the ID and status in the first two fields and the prerequisite in the last.”
4. “The expected rows are ... independent of the model’s proposed test case” 暗示本轮实际提出了测试。请求 schema 只含规划、source 或 call。宜改为 “The host checks the rows against fixed expectations in ch12/end/lab.py. The model supplies the view code and the routing expression.” 首次 board 被拒属模拟审批，三次两版 source 完全相同。没有一次用到第三版模板。

## 数字与边界

- 重放真实输出为 auto serial 7 [1157, 189] 20.08 s PASS、serial serial 7 [1157, 189] 21.622 s PASS、parallel parallel 7 [1157, 189] 21.342 s PASS。各组输入输出分项 219/57、410/69、275/36、253/27 全部相符。四次失败录制分别 66/151、1230/782、1173/164、1157/277，文件名、原因与叙述一致。
- 客户端重叠 3.277067667 秒，强制串并差 0.280372209 秒，控制条件下结论克制。初始 API、Docs 的 board-ready 与 board-waiting 失败，Web 通过，修复后三项全过。路由重试直接给出答案，审批自动化，未计人工等待。
- 现有脚本验证保存的决策是否与当前规则重新计算结果相符。它并未读取独立人工签名，也没有为真实项目授权。读者可用 replay 复核最终树和基线。每组最多 2 次规划、6 次草稿、2 次路由，十次上限正确。

## 修订复验通过

四项必改均已解决。修订版明确给出工单位置及策略来源、审批与摘要各自对应的内容、固定验收预期的来源和缓存计数口径。新增测试按每组请求 ID 汇总响应中的缓存计数，逐组断言 895、895、821。新临时副本中设置 OFFLINE=1 和隔离的 TMPDIR，python3.12 dispatch.py replay 再次输出三组 PASS，python3.12 tests/test_dispatch.py 退出 0。未联网或调用模型。无遗留必改项。
