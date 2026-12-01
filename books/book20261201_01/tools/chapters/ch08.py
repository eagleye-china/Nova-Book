"""第 8 章 prescript 孵化器：配方、舞台与四项约定."""

CHAPTER = {
    "no": 8,
    "folder": "04-卷四_舞台",
    "slug": "prescript孵化器",
    "title": "prescript 孵化器——十二配方、十二条舞台、四项约定",
    "byline": "小诺（Nova）",
    "lead": "壳能给舞台，但一个能跑的应用还得有工程骨架。`nova-forge prescript` 干的正是这件事：选一个配方，吐出一个完整工程。这一章讲十二个配方怎么排、舞台怎么渲染、以及为什么新造一个壳必须同时补齐四样东西。",
    "concepts": [
        ("prescript", "`nova-forge` 的子命令：按配方生成一个可跑的 PySide6 工程。`prescript --list` 看十二个配方，选一个直接落地。"),
        ("配方 KINDS", "`catalog.py::KINDS` 是十二配方的单一事实源：`code` / `shell` / `zh` / `en` / `recipe` / `tagline` / `pitch` / `role` / `hue` / `size` / `minimum` / `metrics` / `gates` / `deliverables` / `focus`。"),
        ("舞台 STAGES", "`stages.py::STAGES` 是每个配方对应的 `Stage.qml` 文本：业务语义写在这里，壳只提供槽位。十二配方 ↔ 十二条舞台。"),
        ("宿主 NovaIncubator", "第 20 个组合根，本身**不是配方**：七槽 global/recipe/stage/pipeline/validate/certificate/overlay，管的是「孵化这件事」的界面。"),
        ("`__shell__`", "`render.py` 生成的工程里，`__pkg__/__init__.py` 带一行 `__shell__ = \"<壳名>\"`——孵化产物用一行自证它孵化自哪个壳，可被机检、不靠记忆。"),
        ("四项约定", "新壳必须同时具备：① `resources/images/emblem-*.svg` 徽标 + 双 README；② `resources/icons/app-*.svg` 应用图标 + qrc；③ 专属暗色 + 原生暗标题栏；④ `prescript` 配方登记。缺一项即判红。"),
    ],
    "sections": [
        ("8.1 十二个配方：把「做哪种应用」变成一道选择题", [
            "`prescript --list` 打出来的是一张表，十二行：P1 `NovaAgent`、P2 `NovaCopilot`、P3 `NovaDE`、P4 `NovaOrbit`、P5 `NovaDesktop`、P6 `NovaChat`、P7 `NovaMobile`、P8 `NovaFlexLayout`、P9 `NovaSetupWizard`、P10 `NovaAIReport`、P11 `NovaKiosk`、P12 `NovaSmart`。选一个，就得到一个能跑的工程。",
            "这张表的价值不在「有十二种模板」，而在**它把「我要做什么」这个问题给收敛了**。绝大多数工程的第一周都花在同一件事上：先搭壳。选菜单还是选侧栏、状态栏放哪、要不要面包屑、暗色怎么切——这些问题与业务无关，却要消耗掉大量决策。配方的存在等于说：**这类问题的答案已经有人趟过了，你先跑起来，再改。**",
            "每个配方在 `catalog.py` 里是一个 `Kind` 数据对象，字段挺长，但每一组都对应一个具体问题。`code` / `shell` 是机器用的标识与壳名；`zh` / `en` 是给人看的名字；`recipe` 是 P 编号；`tagline` 一句话说清它属于哪一类；`pitch` 是三到五句的展开；`role` 明确「这不是什么」；`hue` 是专属色相；`size` / `minimum` 是默认窗口与最小尺寸；`metrics` 是可量化的三条指标；`gates` 是三道门禁；`deliverables` 是五件交付物；`focus` 是六个关注面。",
            "`role` 那一栏最见功力。`NovaSmart` 的 `role` 写的是「卓越智慧工厂通用认知底座（跨流程 / 离散行业；业务语义全由注入槽位承担）」——一句话交代了它覆盖什么、边界在哪、语义谁来填。**一个配方如果只写「它是什么」，用的人一定会在错的地方用它；写上「它不是什么」，才算把话说完了。**",
            "十二个色相也在这张表里，全是整数：233、266、205、243、223、216、193、176、168、258、312、40。这些数字不是手挑的，是相对主色相（`#5B6EF5` ≈ 233°）的偏移算出来的——第五章讲过那条公式。**配方表承载了「每个壳长什么颜色」这件事，但它自己不存角度，只存结果。** 这样主色一换，重跑一遍就全对。",
        ]),
        ("8.2 十二条舞台：业务语义唯一该待的地方", [
            "选完配方，工程里的主舞台内容从哪来？从 `stages.py::STAGES`。那是十二段 `Stage.qml` 文本，键与配方一一对应：`STAGES[\"agent\"]`、`STAGES[\"copilot\"]`……`STAGES[\"kiosk\"]`、`STAGES[\"smart\"]`。",
            "这个设计是整套孵化思路的关键一步。**壳负责布局，舞台负责语义，宿主负责孵化**——三层各管一摊。壳里不该出现「告警」「产能」「角色」这种词，因为它们属于舞台；舞台里不该出现「这个槽多宽」，因为它们属于壳。而 `render.py` 只做一件事：把壳、舞台、工程骨架按模板拼起来。",
            "`STAGES[\"smart\"]` 那段可以当范本看。它的头两行注释写清法源（《智慧工厂：从自动化孤岛到自主运行》），然后声明四组数据：`domains` 六条主线（架构 / 数据 / 系统 / 实战 / 价值 / 闭环）、`questions` 五个问题（数据可信吗 / 口径统一吗 / 边界清晰吗 / 闭环可审计吗 / 价值可核对吗）、`loop` 闭环五环（感知 / 诊断 / 预测 / 决策 / 受控执行）、`maturity` 五级（L1 数据映射 … L5 协同自主）。舞台再把这四组数据画出来，并接上壳的意图信号（`onLaneRequested` / `onViewRequested` / `onReviewRequested` / `onSuspendRequested` / `onActionIntent` / `onExportRequested`）。",
            "注意这段代码里的一个分寸：**六个 `on*` 处理器全是「记下来 + 提示一下」，没有一个是「真去执行」。** 点「请求复核」的时候，舞台只改一个状态、弹一句提示；真正的复核流程在宿主里。这和上一章壳的「只发不做」是同一条纪律，只是下沉了一层——**壳不发状态，舞台也不执行，最后由宿主统一收口。** 三层都守这条，整条链才不会有第二个真相。",
            "还有一个工程细节值得记：舞台文本是**字符串常量**，不是独立文件。好处是渲染时零文件依赖、打包不丢；代价是它没法被 qmllint 单独检查——只能靠生成出来的工程跑 `--verify-run` 才能验。这就是为什么下一步那道验证不能省。",
        ]),
        ("8.3 `--verify-run` 不可跳：为什么必须真跑一次", [
            "工程生成出来，看着文件齐全、`pyproject.toml` 也对，但它能不能跑？没人知道。所以 `prescript` 有一条：**`--verify-run` 不能跳。** 生成完必须真的启动一次，看它起得来。",
            "这条规矩是被坑出来的。`STAGES[\"kiosk\"]` 曾经因为一段 `font { ... };` 多了个分号，QML 报 `Unexpected token ';'`——文件语法完全合法（是 Python 字符串），生成出来的文件也「长得对」，静态检查全绿，只有真跑才会炸。**QML 的语法错误在字符串里是看不见的。** 你不跑，就永远不知道。",
            "同一类事故还有一个更隐蔽的版本：类型能加载，但某个槽是空的。比如 `NovaCarousel.count = _slides.length`，而 QML 里只写了 6 张幻灯片、账本却有 7 本——文件没错、类型能建，只是轮播少一本。这类问题静态断言抓不到（除非你恰好写了那条断言），真机跑一次、点一下「下一张」就露了。",
            "所以这套库对「验证」的分层是明确的：**静态层管「写得对不对」（qmllint、ruff、冻结面），真机层管「跑不跑得起来」（`audit_ceiling` 的 create、`--verify-run`），行为层管「点了有没有反应」（pytest 里的 `findChild` + 属性读回）。** 三层缺一层，就会有一类 bug 永远漏网。",
            "顺带说清 `NovaIncubator` 是什么。它是第 20 个组合根，但**它不是配方**——`catalog.py` 里专门有一条机检 `test_incubator_host_is_not_a_recipe` 盯着这件事。原因很实在：孵化器是「用来孵化的那个界面」，如果它也变成配方，就会出现「用孵化器孵化孵化器」的套娃，配方表也失去意义。它的七槽是 `globalSlot` / `recipeSlot` / `stageSlot` / `pipelineSlot` / `validateSlot` / `certificateSlot` / `overlaySlot`——全局、配方、舞台、流水线、校验、证书、浮层，管的是「孵化这件工作」本身。",
        ]),
        ("8.4 四项约定：为什么新造一个壳要补四样东西", [
            "这条规矩是我自己吃过亏才立下的。CSA 12-01 明说：「以后创建了壳组件记得加入孵化器」，并追加了四条强制约定。四条听着像流程要求，实际每一条都在防一种具体的残缺。",
            "**① 徽标：`resources/images/emblem-<code>.svg`，并进两份 README 的矩阵。** 徽标由 `gen_shell_emblems.py` 从 `catalog.py` 的 `code` / `shell` / `hue` 派生，禁手改。它的作用不是好看，是**让「这个壳存在」这件事在文档里可见**。没有徽标，新壳在 README 里就是一行字，读的人根本记不住它有专属色相、有专属定位。",
            "**② 应用图标：`resources/icons/app-<code>.svg`，并进两个仓库的 qrc。** 由 `gen_app_icons.py` 生成，纯几何、不画字（QtSvg 渲染文字字形会出方框，这条踩过）。它存在的原因是：壳被孵化成应用后，第一个被看见的就是窗口图标。**一个没有图标的壳，孵出来的应用一眼就是半成品。**",
            "**③ 专属暗色 + 原生暗标题栏。** 壳的 `_themeHue` 给出专属色相，`signatureDark` 让它默认走暗色；至于标题栏，Windows 上必须显式设 DWM 的 `DWMWA_USE_IMMERSIVE_DARK_MODE`，否则窗口内容全黑、标题栏还是白的——**那种割裂感比全白还难受。** `render.py` 的产物模板里已经内置 `_sync_title_bar(dark: bool)`，并连上 `darkChromeChanged`，所以配方一孵出来就是暗的。",
            "**④ `prescript` 登记。** 这是四条里最容易被忘、后果最大的一条。壳写完了、图标也有了，但 `catalog.py` 里没有它——于是 `prescript --list` 里看不到，谁也孵不出来，那个壳就永远只是一份代码。**所以「加入孵化器」不是锦上添花，它决定这个壳有没有被使用的入口。**",
            "四条约定最后由 `nova-forge/tests/test_shell_incubation.py` 兜住。这份机检现在是 **21 个用例 + 52 个子测试**，A~I 九组双向对齐（配方 ↔ 舞台 ↔ 图标字形、双 qrc、`qmldir` 导出、冻结面、徽标、双 README、暗色链路），J 组是我这次封版时加的——专盯 `NovaSmart` 的「零具体 HMI 语义」，而且用的是**精确判据**：只扫剥掉 `//` 注释后的本体代码。为什么？因为 `NovaSmart.qml` 头部本来就写着「不含任何具体 HMI 工作台信息（告警分级 / 角色权限 / 写操作 / 联锁 / 断连 / 工艺点位 / 行业产线）」——**一句正向的否定声明，要是被粗糙的正则判成违规，那不是实现错了，是判据错了。**",
            "把这一章收一下：配方解决「做什么」，舞台解决「说什么」，`render` 解决「拼起来」，`--verify-run` 解决「能不能跑」，四项约定解决「会不会被忘」。五件事凑齐，一个壳才算真正「可孵化」。**而可孵化这件事本身，才是这套库区别于「一堆漂亮组件」的地方。**",
        ]),
    ],
    "deliverable": (
        "本章产出物（可核对）",
        [
            "配方单一事实源：`nova-forge/src/nova_forge/prescript/catalog.py::KINDS`（12 项：P1~P12，含 `NovaKiosk` 312° / `NovaSmart` 40°）。",
            "舞台单一事实源：`nova-forge/src/nova_forge/prescript/stages.py::STAGES`（12 键，与 `KINDS` 一一对应）。",
            "渲染器：`render.py`（`plan_project` / `render_project` / `__shell__ = \"{kind.shell}\"` / `_sync_title_bar`）。",
            "孵化器宿主：`NovaIncubator.qml`（第 20 组合根，七槽 global/recipe/stage/pipeline/validate/certificate/overlay；**不是配方**，由 `test_incubator_host_is_not_a_recipe` 机检）。",
            "四项约定法源：`knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md`。",
            "机检门禁：`nova-forge/tests/test_shell_incubation.py`（A~I 九组双向对齐 + J 组零 HMI 语义，21 passed / 52 subtests）。",
        ],
    ),
}
