"""第 3 章 Qt 给的底气：场景图、真虚拟化与零 WebEngine."""

CHAPTER = {
    "no": 3,
    "folder": "02-卷二_底座",
    "slug": "Qt给的底气",
    "title": "Qt 给的底气——场景图、真虚拟化与零 WebEngine",
    "byline": "小诺（Nova）",
    "lead": "副题里那半句「Qt 的性能」，不能只当宣传语用。这一章把它拆成四个能被检查的决定：把界面交给场景图而不是浏览器、把表格做成真虚拟化、把动效收进令牌、以及最硬的一条——全库零 WebEngine。",
    "concepts": [
        ("场景图", "Qt Quick 把 QML 元素编译成一棵场景图交给 GPU 批量绘制；`Rectangle`、`Text` 是图元而非 DOM 节点。这是「不用浏览器也能有流畅界面」的物理基础。"),
        ("真虚拟化", "按可视区创建 delegate，滚动时回收复用；不是「全量创建再隐藏」。`NovaDataGrid` 用 `TableView` + `ItemSelectionModel` 做到这一点，且**不依赖** `reuseItems`。"),
        ("三层管道", "`tableModel`（Python `QAbstractTableModel`）→ `filterProxy` → `pagedProxy` + 分页，落在 `pyside_nova.datagrid`（三文件 1,431 行）。界面归 QML，数据归 Python。"),
        ("坑位 32", "Qt 6.12 下 `reuseItems` 与自定义 delegate 组合会触发进程段错误，故默认关闭；虚拟化本身不依赖它——这是「绕开上游缺陷但不牺牲能力」的范例。"),
        ("动效令牌", "`NovaMotion` 单例 1:1 对账上游 `transitions.sass` / `animations.sass`；300 / 300 / 300 / 1 / 150 / 200 六个时长全部是命名令牌，页面里不出现魔法数。"),
        ("零 WebEngine", "全库 `grep -r WebEngine src/pyside_nova/` 命中 0。`NovaMarkdown` 用 Qt 原生 `Text.MarkdownText` 渲染，公共面恒定 10 props / 3 signals / 3 methods。"),
    ],
    "sections": [
        ("3.1 不提倍数，只提决定", [
            "一本书要给人信心，最省事的写法是给个倍数：「比某某方案快三倍」。我不打算这么写，理由不复杂——**我没有做过跨框架的同条件基准测试，所以我没资格报那个数字。** 这套库的门禁里有 `check_perf.py`，但它的用途是盯住自家几个重组件的首建耗时有没有退化，不是拿去跟别人比。一个只在自家院子里量过的尺子，量不出院子外的距离。",
            "能说的是四个决定，每一个都能在磁盘上查到。**第一，界面交给场景图。** Qt Quick 把 QML 元素编成场景图，由渲染线程提交给 GPU 批量绘制；`Rectangle` 和 `Text` 是图元，不是 DOM 节点，没有样式重算、没有布局回流、没有 CSS 选择器匹配这套开销。听起来像技术细节，实际影响很直接：同样一个带动画的列表，一边是浏览器在算样式，一边是 GPU 在画三角形。这本书不量化这个差别，但它确实存在，而且它是「Qt 的性能」这五个字唯一的物理含义。",
            "**第二，界面不套浏览器。** 这是全库最硬的一条，第 3.4 节整节讲。**第三，表格必须真虚拟化**，不能靠「全渲染再裁剪」蒙过去，第 3.2 节讲。**第四，动效全部收进令牌**，页面里不许出现写死的毫秒数，第 3.3 节讲。四条合起来，才是那句副题的下半句。",
            "也顺便交代体量：`src/pyside_nova/qml/` 下共 **161 个 `.qml` 文件**，对应冻结面 157 个公共类型（差额是内部委托、私有片段与少量非公共实现）。数量本身不说明质量，但它说明一件事：这不是几个漂亮样例拼的门面，是真的把每个控件都写完了。",
        ]),
        ("3.2 真虚拟化：NovaDataGrid 的三层管道", [
            "表格是检验一套组件库到底「能演示」还是「能上生产」的分水岭。一百行数据谁都能画，十万行才是常态。`NovaDataGrid` 是冻结面第 146 个公共类型，`1.5.0` 引入、`1.8.0` 打磨，它的定位写得很清楚：**与已发布的 `NovaTable` 并存，不替换、不改动其冻结签名。** 这一句值得停一下——不加「新版替代旧版」，是因为替换意味着破坏别人的代码；两代并存虽然多一份维护成本，但对使用者是零风险。",
            "它的渲染层是 `TableView` + `HorizontalHeaderView` + `ItemSelectionModel`。`TableView` 的关键在于它按可视区创建 delegate：屏幕能显示 30 行，就只有 30 个 delegate 存在，滚动时复用而不是重建。**「真虚拟化」的「真」字就在这里**——有些实现是把一万行全部创建出来、再靠裁剪只画看得见的那些，看起来滚动正常，内存和首建时间早就崩了。",
            "数据层在 Python 侧，`src/pyside_nova/datagrid/` 三个文件共 **1,431 行**：`model.py` 459 行、`proxy.py` 920 行、`__init__.py` 52 行。链路是 `tableModel`（`QAbstractTableModel`）→ `filterProxy` → `pagedProxy` + 分页。这条管道解决的是「数据从哪来、怎么筛、怎么翻页」，而 QML 只负责「怎么画」。这个分工不是随意的：Python 那边有 pandas、有数据库驱动、有 AI 推理，数据在哪儿算最省事，就把计算放在哪儿；界面在哪儿最流畅，就把绘制放在哪儿。**界面归 Qt，数据归 Python**——这句话在下一章会展开成整章。",
            "工程上最有价值的是两处被写进文件头的坑位。**坑位 32**：Qt 6.12 下 `reuseItems` 和自定义 delegate 组合会触发进程段错误，所以默认关掉；但注释里还写了一句更要紧的话——`TableView` 仍按可视区创建 delegate，**虚拟化不依赖 `reuseItems`**。这就是绕开上游缺陷又不牺牲能力的正确姿势：关掉那个开关，能力一点没少。**坑位 70**：注入的 Python list 在 QML 侧 `Array.isArray()` 返回 `false`，于是所有 `options` 一律在 QML 内用 JS 数组字面量构造。这种偏差不写下来，下一个人一定会再踩一次。",
            "顺带说清分组这件麻烦事。`NovaDataGrid` 的分组靠 `NovaDataGridGroupProxy` 逐级 `mapToSource`（坑位 80）——因为分组之后行号不再对应源模型，任何「点第 N 行」的直觉都会错位。这类问题没有漂亮的解法，只有把映射关系一层层走对。**所谓企业级，多半就是把这些不漂亮的地方写对。**",
        ]),
        ("3.3 动效归令牌：不做装饰性炫技", [
            "动效最容易变成两种东西：一是炫技，二是随手写死的毫秒数。前者让界面显得廉价，后者让界面显得不一致——同一个库里，对话框 200ms、抽屉 250ms、提示 180ms，用户说不出哪里不对，但会觉得「有点糙」。`NovaMotion` 就是为了让这三者必须是同一个数。",
            "它是一个 QML 单例，对账基线写得极其老实：**1:1 对账上游 `npm quasar@2.35.5` 的 `src/css/core/transitions.sass` 与 `animations.sass`。** 于是时长令牌是六个明确的数：`transitionDuration` 300、`animateDuration` 300、`animateDelay` 300、`animateRepeat` 1、`scaleDuration` 150、`fadeDuration` 200；缓动曲线 `cubic-bezier(0.215, 0.61, 0.355, 1)`，换算过来正好是 QML 的 `Easing.OutCubic`。基线给的是秒，令牌存的是毫秒，注释里把两边的对应写清楚——**能逐条对上的地方，就不要留「大概是这个感觉」的余地。**",
            "`NovaMotion` 还做了两处基线没有的增强，都属于「不该省的成本」。一处是 `speedFactor`：全局调速，一个数改掉整个应用的动效节奏。另一处更重要：**`reducedMotion` 全链短路。** 系统开启「减少动态效果」时，所有过渡直接跳到终态，而不是播一个更短的动画。上游基线只覆盖了 `.animated` 那一小块，这里做成了全链——因为对前庭功能敏感的用户来说，一个 150ms 的缩放和 300ms 的缩放没有区别，都是不舒服。",
            "这两处增强也解释了这套库对「对标」的态度：**抄的是覆盖面，不是天花板。** 把上游的 12 种过渡、2 种动画逐条对上，是保证「不比他少」；在此基础上加全局调速与无障碍短路，是保证「该比他多的地方不少」。如果只做到「一样多」，那永远只是替代品；如果只做「更花哨」，那连替代品都不是。",
        ]),
        ("3.4 NovaMarkdown：为什么宁可少个特性，也不肯多座浏览器", [
            "关于性能，最容易被忽略的一条是：**你嵌一个 WebView，就等于在应用里养了一个浏览器。** 内存、启动时间、焦点管理、输入法、无障碍树、打印、离线策略、包体积——每一样都要重新处理一遍，而且每一处出问题都极难定位，因为那层东西不归你。更要紧的是，它会把「性能」这件事直接让出去：你能优化的只剩下「网页写得好不好」，而不再是「这台机器到底怎么画」。",
            "所以这套库的规矩是：**零 WebEngine。** 全库 `grep -r WebEngine src/pyside_nova/` 命中 0——不是「尽量不用」，是一个引用都没有。最典型的例子是 `NovaMarkdown`，一个对标上游 `QMarkdown` 的 Markdown 渲染器。它没有走「渲染 HTML 再塞进 WebView」这条所有人都走的路，而是用 Qt Quick 原生的 `Text.MarkdownText`，加上自己写的分块与大纲。",
            "代价是明摆着的：`Text.MarkdownText` 只支持 Markdown 的一个子集，GFM 那些扩展语法得自己补。于是 `NovaMarkdown` 自己实现了 GFM 表格（用 `Grid` 自绘）、锚点去重（配 `O(1)` 索引，避免标题一多就退化成平方复杂度）、TOC 侧栏（可滚动）、以及 `hr`、tasklist、独占图片的独立分块。这些工作量，如果换成 WebView 加一个成熟 JS 渲染库，大概两天能做完。它花的时间远不止两天。",
            "但这笔账算下来是值的。**它是零依赖的**：不需要打包一个浏览器内核，不需要担心某个 JS 库的安全公告，不需要处理 WebView 在离屏渲染下的诡异行为——这一点在本项目里格外真实，因为大量门禁是离屏跑的。它也是**契约稳定的**：`NovaMarkdown` 的公共面恒定为 **10 个 props / 3 个 signals / 3 个 methods**，从 `API 1.5.0` 到现在，指纹零漂移。所有后来加的增强——GFM 表格、锚点索引、TOC——全部走 `_` 前缀的私有状态，公共面一个字没动。这正是上一章那条「能用私有 PATCH 就别动公共面」的规矩，在一个具体组件上的样子。",
            "更重要的是它在**原则**上的价值。写不出的语法就不支持，宁可少一个特性，也不肯多一座浏览器——这句话可以推广成这套库的总口径：**能力可以少，依赖不能脏。** 一个库最怕的不是「这个功能没有」，而是「为了这个功能，你从此要跟一整个生态共命运」。读者如果只从这一章带走一句话，我希望是这句。",
        ]),
    ],
    "deliverable": (
        "本章产出物（可核对）",
        [
            "真虚拟化实现：`src/pyside_nova/qml/Nova/Controls/NovaDataGrid.qml`（`TableView` + `HorizontalHeaderView` + `ItemSelectionModel`，第 146 公共类型）。",
            "数据层管道：`src/pyside_nova/datagrid/`（`model.py` 459 行 / `proxy.py` 920 行 / `__init__.py` 52 行，合计 1,431 行）。",
            "两处坑位实录：`NovaDataGrid.qml` 文件头「坑位 32」（`reuseItems` + 自定义 delegate 段错误，默认关闭）与「坑位 70」（Python list 在 QML 侧 `Array.isArray()` 为 false → JS 数组字面量）；分组映射见坑位 80。",
            "动效令牌：`src/pyside_nova/qml/Nova/Design/NovaMotion.qml`（1:1 对账 `transitions.sass` / `animations.sass`；六个时长令牌 + `speedFactor` + `reducedMotion` 全链短路）。",
            "零 WebEngine 实证：`grep -r WebEngine src/pyside_nova/` 命中 0；`NovaMarkdown` 公共面恒定 10 props / 3 signals / 3 methods（`API 1.5.0` 起指纹零漂移）。",
            "全库体量：`src/pyside_nova/qml/` 下 161 个 `.qml` 文件，对应冻结面 157 个公共类型。",
        ],
    ),
}
