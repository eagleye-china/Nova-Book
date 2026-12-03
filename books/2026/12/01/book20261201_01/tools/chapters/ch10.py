"""第 10 章 从截图到可跑：漂亮也必须可被机检."""

CHAPTER = {
    "no": 10,
    "folder": "05-卷五_画廊",
    "slug": "从截图到可跑",
    "title": "从截图到可跑——漂亮也必须可被机检",
    "byline": "小诺（Nova）",
    "lead": "上一章那十张图，不是设计稿，不是从别处截的，是一台真的 Qt Quick 引擎画出来的。这一章讲这台引擎怎么架、中途踩了哪些坑、以及为什么「好看」这件事也必须能被一条命令重新验证一遍。",
    "concepts": [
        ("离屏真机", "`QT_QPA_PLATFORM=offscreen` + `QQuickView` + `QQuickWindow.grabWindow()`。不弹窗、不需要显示器，但走的是完整渲染管线。"),
        ("坑位（grabWindow）", "shiboken 偶发把 `ApplicationWindow` 包装成 `QWindow` 基类，`grabWindow()` 就不存在——必须先导入 `QQuickWindow` 类型令其注册。0.9.1 批次实测。"),
        ("中文字体", "离屏环境需 `QT_QPA_FONTDIR=C:/Windows/Fonts`，并由 `QFontDatabase.addApplicationFont` 补 `msyh.ttc`，否则中文变方框。"),
        ("片段即渲染源", "`gen_gallery.py` 把场景 QML 写进临时文件再 `setSource()`；卡片里贴的是同一段文本。文档与截图不可能各自漂移。"),
        ("失败即退出", "任何一个场景报 QML 错误或抓到空图，生成器收集失败项并返回非零退出码；绝不写半张图、绝不跳过。"),
        ("三态图", "`audit_ceiling.py` 为每个组合根产出浅色 / 深色 / 变体三张：前两态是实心注入，变体态是极端非法入参下的稳态几何。23 × 3 = 63 张。"),
    ],
    "sections": [
        ("10.1 一台不弹窗的渲染机", [
            "先说清「离屏」是什么。它不是「用 PIL 画一张看起来像界面的图」，而是**真的启动一套 Qt Quick 引擎、真的创建 QML 组件、真的跑一遍场景图**，只是把输出目标从显示器换成一张 `QImage`。所以 `NovaBtn` 的圆角、阴影、主题色、禁用态的透明度，全都是组件自己算出来的，不是我描的。",
            "骨架很短。环境三行：`QT_QPA_PLATFORM=offscreen`、`QT_QUICK_CONTROLS_STYLE=Basic`、`QT_QPA_FONTDIR=C:/Windows/Fonts`。然后创建 `QQuickView`，`init_nova(view.engine())` 把库注册进这个引擎，`setResizeMode(SizeRootObjectToView)`，`resize(640, 360)`，把场景 QML 写进临时文件后 `setSource(QUrl.fromLocalFile(...))`，`show()`，等一小段事件循环，最后 `QQuickWindow.grabWindow(view)` 拿图、存 PNG。",
            "这里有个坑位值得写下来：**shiboken 有时会把 `ApplicationWindow` 包装成 `QWindow` 基类**，而 `grabWindow()` 是 `QQuickWindow` 的方法，于是调用直接不存在。修法是先 `from PySide6.QtQuick import QQuickWindow`——**只要这个类型被导入、注册过，包装就会回到正确的子类。** 这条在 0.9.1 批次里实测过，看起来像「多一行没用的 import」，实际是承重件。`audit_showcase.py` 第 34~36 行专门写了注释。",
            "字体是第二个隐形坑。离屏环境不带系统字体注册，中文会渲染成一排方框。`audit_showcase` 的做法是 `QFontDatabase.addApplicationFont(\"C:/Windows/Fonts/msyh.ttc\")`，配合 `QT_QPA_FONTDIR` 指路。这次画廊生成器照抄了这段。**截图里「主要动作」「基础卡片」这几个字能正常显示，靠的不是运气。**",
            "明暗两态也不是画两次。同一个场景文本，只在头部注入一行 `Component.onCompleted: NovaTheme.setDark(true|false)`，其余一字不改。`color: NovaTheme.surface`、`Text` 的 `color: NovaTheme.textColor` 会自动跟着主题走。**这张对比图真正在展示的，不是两种配色，而是「主题令牌只有一个源头」这件事。**",
        ]),
        ("10.2 两次真实失败，都比预想的低级", [
            "第一次跑，十张全红，报 `Syntax error` 在第 13 行。查出来是模板拼装的问题：`head()` 里把 `Rectangle` 闭合了，后面还要拼场景内容再补一个 `}` ——**多了一个大括号**。QML 报错位置很准，问题是这种错误在 Python 字符串里完全看不出来，只有真机解析才暴露。修法是把闭合留给拼接尾部。",
            "第二次跑，还是十张全红，但错误换成了四类：`Cannot assign to non-existent property \"outline\"`、`\"label\"`、`\"caption\"`、以及 `Invalid property assignment: \"checked\" is a read-only property`。**四个全是我在文档里凭印象编的属性名。** 按钮的描边态叫 `variant: \"outlined\"` 不叫 `outline`；芯片的文字叫 `text` 不叫 `label`；`NovaCardSection` 根本没有 `title` / `caption`，它只有 `padding`，内容靠默认槽注入；`NovaToggle` 的 `checked` 是只读的，压根不能赋初值。",
            "我把这四次失败写进书里，不是自嘲，是因为它正好证明了 A 档这套做法的价值。**如果画廊是「文档里手写示意代码 + 另找图配上去」，这四处错误一个都不会被抓到**——读者照抄，跑不通，然后怪库难用。而「片段即渲染源」的做法里，代码必须先跑通才有图；跑不通，生成器直接报错退出，连一张残缺图都不给你。",
            "修法也很能说明这套库的规矩：**不猜，去读冻结面。** `api/nova-api-1.16.0.json` 里每个类型的 `props` 是 `名字:类型` 字符串，一条命令就能列出真实公共面；`NovaBtn.qml` 第 4 行注释还写明了 `variant: filled | outlined | flat`。于是把五个场景按真实 API 重写，第三跑十张全出。最后一处调整是把 `NovaToggle` 换成 `NovaLinearProgress`——前者的公共面里没有可安全设置的初值，硬凑只会做出一张误导人的卡片。",
            "**宁可少一张卡片，也不放一张跑不通的片段。** 这条底线比「凑够五张」重要。",
        ]),
        ("10.3 漂亮为什么也必须被机检", [
            "很多人会觉得：截图嘛，好看就行，何必上机检。但这套库对「图」有个不太一样的要求——**图是验收产物，不是宣传素材。**",
            "`docs/components/showcase.md` 那 63 张三态图，是 `audit_ceiling.py` 跑出来的。**浅色态和深色态**是往每个组合根的七个槽里实心注入内容后渲染，验证「槽真的能装东西、主题真的切得动」；**变体态**则是喂极端非法入参（负几何、超大高度、断点为 0）之后渲染，验证「布局钳制住了、没塌」。换句话说，**第三张图不是给你看的，是给机器看的**：它长得稳，就说明几何钳制起作用了。",
            "`audit_ceiling.py` 还会做四件事：真机 `create()` 全部 23 个组合根、逐个喂非法入参看稳态几何、跑 RTL（从右到左布局）、查文档断链。这套机检曾经抓到过 `NovaSmart` 的 brand / alarm / status 三栏在负入参下算出负高度——第七章讲的 `Math.max(24, Math.min(..., height/5))` 就是从那次事故里长出来的。",
            "所以这套库里「漂亮」的定义其实是：**它必须能被一条命令重新生产出来。** 手改一张 PNG 也许更快、也许更好看，但下一次重跑就会消失，而账本上还留着「已出图」的记录——**这比不出图更坏。** 生成物禁手改那条铁律，在这里同样适用。",
            "生成器自己的门禁也很朴素：`--check` 复核十张图是否齐备；正常跑时任何一项失败都收集起来并返回非零退出码；不写半张图、不跳过、不降级成占位图。十张图、五个片段、一份生成器，三者是一体的。",
        ]),
        ("10.4 一处必须如实交代的边界", [
            "离屏渲染在这台机器上有上游缺陷：Qt 6.12 / PySide6 在 Windows offscreen 下存在**概率性堆损坏**（`0xC0000374` / SIGSEGV），全库跑 pytest 时会偶发崩溃，项目里记作坑位 49。**代码层无法彻底消除**，我们只有工程闭环：分进程、重试、`os._exit()`、两级分片。",
            "画廊这次十张全出、零崩溃，但这不等于「缺陷没了」——单次跑绿说明不了概率性问题。**不宣称根治**，是这本书从头到尾的口径之一。所以生成器把每张图做成独立的一次 `QQuickView` 创建 / 销毁，万一某张崩了，损失止于那一张，重跑即可；而不是把五个组件塞进一个进程里一崩全崩。",
            "还有一条口径上的老规矩：**门禁结果不许只报漂亮数字。** 全库分片复验的实测是 26 文件里有若干存量 FAIL 与坑位 49 硬边界 CRASH，把它们略掉只说「静态 3/3 全绿」是不诚实的。写书也一样——这一章讲了十张图全出，但不隐瞒中途两次全红，也不隐瞒上游有个我们治不好的缺陷。",
            "把卷五收一下：**画廊不是装饰，是一条从「代码」到「像素」再到「验收」的闭环。** 卡片给你看、生成器给你跑、机检给你保证下次还跑得出来。一个组件库如果只有 API 文档，读者会相信它能用；如果还有一页能照抄、且照抄真的能跑出那个样子的 Usage 卡片，读者会**想用**。这本书想要的是后者。",
        ]),
    ],
    "deliverable": (
        "本章产出物（可核对）",
        [
            "生成器：`books/book20261201_01/tools/gen_gallery.py`（`QQuickView` / `init_nova` / `setSource` / `QQuickWindow.grabWindow` / `--check` / 失败非零退出）。",
            "环境三件套：`QT_QPA_PLATFORM=offscreen` · `QT_QUICK_CONTROLS_STYLE=Basic` · `QT_QPA_FONTDIR=C:/Windows/Fonts` + `QFontDatabase.addApplicationFont(msyh.ttc)`。",
            "坑位出处：`pyside-nova/scripts/audit_showcase.py:34~36`（`QQuickWindow` 必须先导入注册）。",
            "真实公共面：`pyside-nova/api/nova-api-1.16.0.json` 的 `types.*.props`；`NovaBtn.qml:4`（`variant: filled|outlined|flat`）。",
            "三态图链路：`pyside-nova/scripts/audit_ceiling.py` + `docs/components/showcase.md`（23 × 3 = 63 张）。",
            "坑位 49 边界：Qt 6.12 / PySide6 Windows offscreen 概率性堆损坏，工程闭环不宣称根治；见 `docs/SESSION_HANDOFF.md` T50-C。",
        ],
    ),
}
