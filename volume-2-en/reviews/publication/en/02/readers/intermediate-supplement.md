# en2wholemid 新增英文实验复验

仅复验 DISPATCH.md 和配套记录。代理中级读者，未重评书稿和试读。Python 3.12.12，临时副本 tmp.o6fDlZewh2/c 和 final，均实跑 python dispatch.py replay，未执行 record，零新增模型请求。

## 初审

三组均 PASS。独立按目录和 usage.feature 去重逐请求合计。每组 7 次，规划与派发、首轮双稿、看板重提、路由与修正分别为 219/57、410/69、275/36、253/27，共 1157/189。三组 board0 和 board1 内容相同，第二次请求含前次答复，审批分别为拒与准。每组重提另计 275/36。无第三稿模板调用。路由重试给定目标表达式，只能证明引导修复成功。

原始 end_ns 减 start_ns 后用时 20.079733417、21.621961917、21.341589708 秒。并行首轮两稿交集 3.277067667 秒。强制串行与并行差 0.280372209 秒，小于两次串行之差 1.542228500 秒。不能据此推断稳定提速或 GPU 同时执行。

四次失败尝试按文中顺序为 1、6、6、7 次请求，66/151、1230/782、1173/164、1157/277。含失败共 41 请求，7097 输入、1941 输出。API 费用总计 USD 0，电力和硬件未知。初审第50行称无单列缓存量，与 21 份 response 的 prompt_eval_cached_count 矛盾，已通知主编。

## 变式

预测固定 Web 掩盖 Web 本身问题，固定 API 则仅 API 通过。新建 integrated/dispatch 项目 taskflow-w4b6b2tc，改 main.py 固定 API，实跑 ch12/end/lab.py 的 assess，API PASS，Web 和 Docs 各报 board-ready、board-waiting。恢复传 project 后三项 PASS。

## 修订复验

第二副本三组再次 PASS，实比 dispatch-runs 无变化。第50行缓存量 895、895、821 与独立复算一致，说明不再重复计入输入。第15行定位 auto-delegate 的 request.messages[0].content 确见六票与空 Docs。第28、30行明确 delegate 决定策略，board0/1 同摘要 ee32d8365d99 而决定相反。route 拒绝、route-write 对应 retry 表达式、route-test 对应完整文件，分别可定位到 4a39761a410d、81ba422370a1、1c0f748eadba。此前问题已解决，无阻断。
