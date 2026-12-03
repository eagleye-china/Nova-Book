"""第 11 章 门禁、坑位与诚实边界."""

CHAPTER = {
    "no": 11,
    "folder": "06-卷六_纪律与上手",
    "slug": "门禁坑位与诚实边界",
    "title": "门禁、坑位与诚实边界——一套不许自己说谎的工程纪律",
    "byline": "小诺（Nova）",
    "lead": "最后一卷讲纪律。不是流程表，是几条被真实事故换来的规矩：门禁怎么跑、坑位怎么记、以及最重要的——什么时候必须说「还没做完」。这套库最想让人带走的，其实是这一章。",
    "concepts": [
        ("静态门禁", "`check_all.py --tier static` 三道：可访问性契约 / API 冻结 / qmllint 预算。封版重锚后实测 3 PASS · 0 FAIL · 0 WARN · 0 ERROR · 退出码 0。"),
        ("qmllint", "Windows 的 `qmllint.exe` 不支持 `-` 读标准输入（坑位 83），须写临时文件实跑；预算允许 warning，但 **Error 零容忍**。"),
        ("ruff 双轨", "**新增文件必须 ruff 全净；存量挂账不修。** 本项目本轮改动文件 6 个 .py 全净；`wordcount.py` 的 `UP009` 是存量（coding 行零改动），不为了凑绿去动它。"),
        ("分片复验", "26 个测试文件按两级分片跑（`NOVA_SHARD=\"i/k\"` 8 片）。封版重锚后实测 **18 PASS / 6 FAIL / 2 CRASH**，工具自报退出码 1。"),
        ("坑位 49", "Qt 6.12 / PySide6 在 Windows offscreen 下概率性堆损坏（`0xC0000374` / SIGSEGV）。**上游缺陷，代码层无法根治**；工程闭环 = 分进程 / 重试 / `os._exit()` / 两级分片。"),
        ("诚实边界", "不虚报数字、不把未发布说成已发布、不把上游缺陷说成已根治、不把退出码 0 说成全绿、不为凑绿放宽判据或改基线。"),
    ],
    "sections": [
        ("11.1 三道静态门禁，和一道不能省的复核", [
            "`check_all.py --tier static` 跑三件事：**可访问性契约**（每个类型的 `a11y` 标注与 `Accessible.*` 用法一致）、**API 冻结**（现盘与签署文档零漂移）、**qmllint 预算**（159 个 QML 文件，warning 有预算、Error 零容忍）。封版重锚后我实跑了一次：`✓ 可访问性契约 PASS`、`✓ API 冻结 PASS`、`✓ qmllint 预算 PASS`，结论 3 道 3 PASS，退出码 0。",
            "qmllint 那条有个平台坑（**坑位 83**）：Windows 下 `qmllint.exe` 不支持用 `-` 从标准输入读内容，所以检查器必须把每个文件写成临时文件再实跑，不能图省事用管道。**这类坑最容易被写成「在我机器上能跑」**——本地开发可能恰好是另一套工具链，CI 一跑就全崩。",
            "ruff 的规矩是双轨的，很多团队会搞混：**新增文件必须全净；存量挂账不修。** 本轮新增/改动的 6 个 `.py` 全部 `All checks passed`；`scripts/wordcount.py` 里有一条 `UP009`（编码声明多余），但那行从项目开始就在、我这轮一个字没动，属于存量。**为了把总数字从 1 变成 0 去删它，是拿「干净」冒充「没变化」。** 正确做法是把它记在挂账里，等一个专门清理存量的议题。",
            "静态三道之外还有一道不能省的复核：`gen_governance_baseline.py --check`。它做的是五重幂等校验——生成器产物与法源是否一致、快照与归档是否对得上。这道复核与静态三道不重叠：静态看「代码对不对」，幂等看「账本与磁盘是不是同一份事实」。",
        ]),
        ("11.2 全库分片：为什么不能只报漂亮数字", [
            "全库 pytest 不能直接一把跑。原因不是代码脏，是**坑位 49**：Qt 6.12 / PySide6 在 Windows offscreen 下有概率性堆损坏，某些测试文件（尤其 `test_a11y.py`、`test_smoke.py` 这类一次性加载全画廊的）会随机崩。于是工程上做了两级分片：26 个文件级调度 + 对崩掉的文件再按用例切 8 片。",
            "封版重锚后我重跑了一次，实测结论是 **26 文件 · 18 PASS / 6 FAIL / 2 CRASH，退出码 1**。这个数字值得逐项解释，因为**只报「18 PASS」和只报「3/3 全绿」一样不诚实**。",
            "**6 个 FAIL 全是存量硬编码历史锚，不是本轮引入的回归。** 最典型的是 `test_api_freeze.py`：它把 `MANIFEST` 写死成 `api/nova-api-1.11.0.json`，于是在 1.16.0 的现盘上，连 `NovaSplitter`、`NovaRating`、`NovaKiosk`、`NovaSmart` 都被报成「新增导出类型」。这类断言当年是对的，版本推进后就成了过期的尺子。CSA 已拍板：**不改写凑绿**。它们留在那里，反而是一份「账实不符待专项清理」的清单。",
            "**2 个 CRASH 是坑位 49 的硬边界**，二次分片 8/8 仍崩。我们只有工程闭环，不宣称根治。这一轮 `test_t49_new_components.py` 还从 PASS 变成了 FAIL，原因是二次分片触发 300 秒超时——**是运行时长问题，不是代码回归**，如实记下，不拿它当「修好了」或「弄坏了」。",
            "这里还藏着一个特别容易骗到自己的细节：命令末尾若写 `... | tail -40; echo \"EXIT=${PIPESTATUS[0]}\"`，看起来取到了真实退出码；但如果写成 `echo \"REAL_EXIT=$?\"`，`$?` 是 `tail` 的退出码，**永远是 0**。这本书写到这一轮时我自己就踩过一次：两条后台任务回执都显示「exit code 0」，重跑才发现脚本正文明明白白写着「→ 退出码 1」。**不把退出码 0 说成全绿**，是这本书反复出现的一条铁律，因为它真的会骗到人。",
        ]),
        ("11.3 重锚不是放宽：一次被完整记录的 calibration", [
            "封版前，`test_t45_members` / `test_t46_belonging` / `test_governance_baseline` 三个门禁判红。逐项看，根因是同一个：`parity/governance_rules.json` 的 `frozen_anchors` 还锚在 `1.14.0/155/35c0bf7d49e5929a`，`parity/baseline.json` 的 `freeze` 也是同一串，而现盘已经是 `1.16.0/157/d7a35b44aabff803`。棘轮报 `77/80`，三个倒退项全是 freeze 类，**零指标倒退**。",
            "这就分出了两种性质完全不同的动作。**改判据、删指标、放宽容差**叫凑绿，禁止；**把基线重锚到一次真实、已授权、已记录的契约变更**叫校准，可以做——但必须留痕。本项目用的正是 T49-F1 那次留下的机制：新建归档 `parity/archive/governance-baseline-t59.json`（旧归档一律不回改）、把 `ratchet_policy.baseline_body` 切过去、写一条 `calibration_note` 记清 `authorized_by` / `supersedes` / `reason` / `items`，并把旧的 T49-F1 注记移入 `calibration_note_history` 保留为史料。",
            "重锚后棘轮 **80/80 PASS**，三个测试 **28 passed**，`gen_governance_baseline.py --check` 五重 PASS。注意措辞：**是重锚让账实重新一致，不是把红线擦掉让测试变绿。** 这条 distinction 全书都会坚持。",
            "再往下是几条更底层的规矩。**磁盘即事实源**：文档与磁盘冲突，以磁盘为准，回头校准文档。**史料不回改**：旧记录哪怕被推翻也逐字保留，另起一段写「现行」。**退场不留残影**：某个组件不用了，删文件、改引用、更新断言一起做完（顶栏那次 `NovaBabber.qml` 的退场就是例子）。**六处账本**：SESSION_HANDOFF → 项目 PROMPT → 根 PROMPT → NOVA_WORKSPACE → MEMORY → 当日日志，一处对齐才算跨会话接得上。",
        ]),
        ("11.4 三条不许越过的诚实边界", [
            "**一、不把未发布说成已发布。** `__about__.py` 写着 `1.16.0`，是本地重签、尚未发布；PyPI 状态只以 tag 与 `origin/main` 为事实源，不拿字典序里靠后的旧版本号冒充已装得上。发布（commit / push / tag / PyPI / 站点）归 CSA，实现方一律不代做。",
            "**二、不把上游缺陷说成已根治。** 坑位 49 是 Qt 上游的概率性堆损坏，代码层消不掉。我们能给的是分进程、重试、两级分片这套工程闭环，**是「让工作继续」而不是「让 bug 消失」**。书里每一处提到它，都带这句限定。",
            "**三、不把「进行中」写成「已完现」。** 新书第 7~12 章写完之前，字数账本里 `book20261201_01` 的 `reached` 就是 `false`，`--target all` 就是 exit 1——这不是失败，是如实。`NovaSmart` 封版前，书里就写「封版重签尚在进行」。**一本带宣传属性的书最容易滑向的地方，恰恰是把「正在做」写成「已经做完」。**",
            "这三条听起来像自我约束，其实是最划算的写法。宣传语让人愿意走近一步，边界让走近的人不失望。一个连「还没做完」都肯写清楚的项目，它说「能做」的时候，分量是不一样的。",
            "全书到这里，从书名、封皮、来龙去脉、底座、体系、舞台、画廊，走到了纪律。**一颗新星敢说自己正在变亮，靠的不是把光吹得更亮，而是不把还没亮的地方涂成亮的。** 下一章是最后一步：让读者自己点起第一颗星。",
        ]),
    ],
    "deliverable": (
        "本章产出物（可核对）",
        [
            "静态门禁实跑：`pyside-nova/scripts/check_all.py --tier static` → 3/3 PASS · EXIT=0（可访问性 / API 冻结 / qmllint 预算）。",
            "分片实跑：`scripts/check_pytest_sharded.py` → 26 文件 18 PASS / 6 FAIL / 2 CRASH，工具自报退出码 1；6 FAIL 为存量历史锚、2 CRASH 为坑位 49。",
            "重锚证据：`parity/governance_rules.json`（`frozen_anchors` → 1.16.0/157/`d7a35b44aabff803`；`calibration_note` = T59-sealed-recalibration；旧注记入 `calibration_note_history`）+ `parity/archive/governance-baseline-t59.json`（新建、旧归档零回改）。",
            "重锚结果：`check_coverage_ratchet.py` 80/80 PASS；`test_t45_members` / `test_t46_belonging` / `test_governance_baseline` 28 passed；`gen_governance_baseline.py --check` 五重 PASS。",
            "坑位索引：坑位 49（Qt 上游堆损坏）· 83（Windows qmllint 不支持 stdin）· 77（setContextProperty 强引用）· 86（`xChanged` 撞名）· 70（JS 数组）· 85（`NovaIcon` ≠ `QIcon`）。",
            "诚实边界唯一法源：`pyside-nova/docs/SESSION_HANDOFF.md` T50-C + 本书卷首「版权页」。",
        ],
    ),
}
