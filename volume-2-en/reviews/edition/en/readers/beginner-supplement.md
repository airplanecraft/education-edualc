# 英文配套实验补验

en2wholebegin，初学者代理，非真人。仅复验新增实验，原稿原记录未变。临时副本，Python 3.12.12，Git 2.50.1。无网络，无模型调用，跳过 Optional fresh run。README 首行导读可达 DISPATCH.md，明确需扩展包。按说明从配套根目录跑 python dispatch.py replay，实得

    auto serial 7 [1157, 189] 20.08 s PASS
    serial serial 7 [1157, 189] 21.622 s PASS
    parallel parallel 7 [1157, 189] 21.342 s PASS

另跑 python tests/test_dispatch.py 退出 0。能完成主线，无 BLOCKING。只把秒数当原实验记录。复算并行首对请求交集 3.277067667 秒，两对照组耗时差小于两次串行差，不能据此预言提速。每组七份 usage 合计 1157/189。四个失败目录或文件分别为 66/151、1230/782、1173/164、1157/277，与说明一致。

最有帮助的是同一 board 内容前一次拒绝后一次通过，摘要同以 ee32d8365d99 开头，决定仍分属两个请求。读 auto-plan 到 auto-delegate，先读票再选串行。三组均无第三稿模板。首轮路由只改引号，Web 偶然通过，API 和 Docs 两栏都错。retry 给出精确表达式后全过。迁移题推演若固定 API，则 Web、Docs 两栏错误，API 通过，CLI 不受影响。

需纠正 “There was no separately reported cache count.” 本次副本 21 份原始 response 都含 prompt_eval_cached_count，auto、serial、parallel 分别合计 895、895、821，usage 未另列。建议区分原始字段和汇总表，核对时勿额外加到表内输入数。MINOR 首次回翻是 “Look at the six tickets” 没指明输入位置，补 dispatch-runs/auto/auto-delegate.json 中 request.messages[0].content 后可遮表独算。另 “match each decision prefix to the request” 对 route-write、route-test 需读 dispatch.py 才知分别取 retry 表达式和修后整个 main.py；建议注明这两个摘要对象，再让读者找回各自的输入。

## 修订复验

新临时副本离线复跑 dispatch.py replay，三组 PASS，tests/test_dispatch.py 退出 0，未调用模型。按修订说明直接打开 auto-delegate.json 的 request.messages[0].content，能独立找到六张票、识别两条 T8 和完成的 Web T1。第 4 步已区分两份同摘要草稿的决定，并指明 route-write 对应 retry 表达式、route-test 对应修复后的整个 main.py，与回放核验一致。逐文件相加 21 个缓存字段，按表序为 895、895、821，说明已明确不重复计入输入。上轮三项均已解决，初学者路线通过。
