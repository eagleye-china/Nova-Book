# 第9章　组件 Usage 画廊——五张卡片与一座全量画廊

> **本章导读**：这一章不谈架构，只看长什么样。前半是五张能照抄的 Usage 卡片，每张都给真实 QML 片段、明暗两态截图与变体说明；后半是把这套版式交给生成器，由 157 个类型全量派生出一座 260 张真机图的画廊。片段就是渲染源，不是另写一份示意代码。看完想动手，这一章就算成了。

> **著者**：小诺（Nova）

## 概念速查

| 关键词 | 释义 |
| --- | --- |
| Usage 卡片 | 标题 + 一句说明 + 基础用法片段 + 明暗两态截图 + 变体清单。参照 Quasar 组件 Usage 页的**呈现层**，不是它的代码。 |
| 片段即渲染源 | 卡片里的 QML 与 `tools/gen_gallery.py` 用来出图的是同一段场景文本；不是「文档里写一套、截图跑另一套」。 |
| 明暗两态 | 同一场景在 `NovaTheme.setDark(false/true)` 下各出一张。主题令牌一换，全部组件同步变色，零硬编码。 |
| 真实公共 API | 所有属性名取自 `api/nova-api-1.16.0.json` 的 props 清单，禁凭印象编（如 `NovaChip` 是 `text` 不是 `label`）。 |
| A 档 / B 档 / C 档 | A 档 5 组件 × 2 态 = 10 张手工样板；B 档由冻结面全量派生，140 可实例化类型里 130 个出图 × 2 态 = 260 张；C 档站点 live demo 仍是独立议题、须明示后才做。 |
| Inspired by | 借鉴的是 Quasar 组件 Usage 页的呈现方式；技术致敬口径恒为 Inspired by，禁 fork / port。 |

## 9.1 现有的画廊，和缺的那一层

这套库其实早就有「好看的东西」。`docs/components/showcase.md` 是一张三态装配图索引，**23 个组合根 × 浅色 / 深色 / 变体 = 63 张真机图**；`examples/controls/` 下有 `carousel_demo`、`datagrid_demo`、`markdown_demo` 三个能跑的演示工程，各自带截图；`docs/components/` 里还有 157 页逐组件 API 文档。

但把它们摞在一起，还是缺一层。**API 文档告诉你「有什么属性」，不告诉你「写三行代码会长什么样」；三态图告诉你「组合根在极端入参下稳不稳」，不告诉你「一个按钮怎么摆才好看」；demo 工程告诉你「整个应用怎么搭」，但你只想抄一个按钮。** 中间这一层，就是 Quasar 组件 Usage 页最擅长的东西：一页一个组件，最上面一句人话，紧接着一段能直接粘走的代码，下面是它渲染出来的样子，再往下是变体。

所以 A 档的目标很克制：**选 5 个代表组件，做 5 张这样的卡片。** 不追求覆盖 157 个类型，先验证「这种版式在我们的库上成立吗」。成立，才谈 B 档——把版式交给生成器，由冻结面全量派生；不成立，改版式比改 157 页便宜得多。这一轮两档都落地了，下面 9.7 会交代 B 档的规则与它如实的边界。

选哪五个也有讲究：要覆盖不同的视觉重量与不同的属性形态。`NovaBtn`（有 `variant` 枚举）、`NovaChip`（有布尔态 + 可移除）、`NovaCard`（容器 + 默认槽）、`NovaBanner`（三槽横排）、`NovaLinearProgress`（数值 + 不确定态）。五个合起来，基本把「一个组件文档页可能遇到的情况」都碰了一遍。

还有一条边界必须先讲：这里借鉴的是 **Quasar Usage 页的呈现方式**——标题、一句话、代码、图、变体这套排版节奏。它不是代码移植，也不是 API 抄写。整套库对 Quasar 的技术致敬口径恒为 **Inspired by**（`pyside-nova/docs/QUASAR_ACKNOWLEDGEMENT.md`），禁 fork / port。**样子可以学，血缘不能改。**

## 9.2 卡片一：NovaBtn 按钮

一句话：一个按钮，三种视觉重量，一个禁用态。

![NovaBtn 浅色](../../../../../../images/2026/12/01/gallery/btn_light.png)

![NovaBtn 深色](../../../../../../images/2026/12/01/gallery/btn_dark.png)

```qml
Row {
    anchors.centerIn: parent
    spacing: 14
    NovaBtn { text: "主要动作" }
    NovaBtn { text: "次要"; variant: "outlined" }
    NovaBtn { text: "扁平"; variant: "flat" }
    NovaBtn { text: "禁用"; disable: true }
}
```

`variant` 的合法值是 `filled`（默认）/ `outlined` / `flat`，写在 `NovaBtn.qml` 第 4 行的注释里；`size` 另有 `sm` / `md` / `lg`。注意禁用用的是 **`disable`** 而不是 `enabled: false`——`enabled` 是 QML `Item` 的内建属性，库组件另外给了 `disable` 走自己的视觉态。这类「名字和直觉差一点」的地方，正是 Usage 卡片该替读者踩掉的坑。

公共面共 27 项 props，常用的还有 `icon` / `iconRight`、`loading`、`dense`、`round`、`square`、`percentage`、`tint`。完整清单见 `api/nova-api-1.16.0.json`。

## 9.3 卡片二：NovaChip 芯片

一句话：把一段短信息压成可点、可选、可关的一枚。

![NovaChip 浅色](../../../../../../images/2026/12/01/gallery/chip_light.png)

![NovaChip 深色](../../../../../../images/2026/12/01/gallery/chip_dark.png)

```qml
Row {
    anchors.centerIn: parent
    spacing: 10
    NovaChip { text: "默认" }
    NovaChip { text: "可关闭"; removable: true }
    NovaChip { text: "已选中"; selected: true }
    NovaChip { text: "描边"; outlined: true }
    NovaChip { text: "禁用"; disable: true }
}
```

最容易写错的是 **`text`，不是 `label`**。我第一次写卡片时按直觉写了 `label`，真机一跑直接报 `Cannot assign to non-existent property "label"`——QML 不会替你猜，冻结面里明明白白是 `text`。同理 `NovaToggle` 的 `checked` 是只读的，不能拿来赋初值。这类错误在「文档里手写示意代码」的旧做法里可以蒙混过去，在「片段即渲染源」的做法里一次都藏不住。

`NovaChip` 公共面 11 项 props：`clickable` / `dense` / `disable` / `filled` / `icon` / `outlined` / `removable` / `selected` / `text` / `tint`，加上 `a11yLabel`。**属性少不代表简单**：`removable` 会带出关闭按钮，`selected` 会换整套配色，一个 11 项的组件撑起了五种可见形态。

## 9.4 卡片三：NovaCard 卡片

一句话：把内容装进一个有边界、有高程的容器。

![NovaCard 浅色](../../../../../../images/2026/12/01/gallery/card_light.png)

![NovaCard 深色](../../../../../../images/2026/12/01/gallery/card_dark.png)

```qml
Row {
    anchors.centerIn: parent
    spacing: 16
    NovaCard {
        width: 200; height: 140
        NovaCardSection {
            padding: 16
            Text { text: "基础卡片"; color: NovaTheme.textColor }
        }
    }
    NovaCard {
        width: 200; height: 140
        bordered: true
        elevated: true
        NovaCardSection { padding: 16; Text { text: "描边 + 抬升"; color: NovaTheme.textColor } }
    }
}
```

这里有个很能说明 QML 特性的细节：**`NovaCardSection` 的公共面只有 1 项 props，就是 `padding`。** 标题、说明文字不是它的属性，而是**塞进默认槽的内容**。我第一版写了 `title` / `caption`，真机报错；改成往槽里放 `Text` 才对。

这正是「控件 vs 组合根」那条分界在最小尺度上的重演：**有的东西靠属性配置，有的东西靠注入内容。** 卡片本身的 10 项 props 是配置（`bordered` / `elevated` / `elevation` / `flat` / `horizontal` / `actions` / `mediaContent` …），卡片里装什么则是你自己的事。理解这一点，比记住十个属性名有用得多。

## 9.5 卡片四：NovaBanner 横幅

一句话：一条横幅，三槽——左边、中间、右边各放各的。

![NovaBanner 浅色](../../../../../../images/2026/12/01/gallery/banner_light.png)

![NovaBanner 深色](../../../../../../images/2026/12/01/gallery/banner_dark.png)

```qml
Column {
    anchors.centerIn: parent
    spacing: 14
    width: parent.width - 80
    NovaBanner {
        width: parent.width
        dense: true; rounded: true
        Text { text: "工作站已就绪 · 全部能力域在线"; color: NovaTheme.textColor }
        action: NovaBtn { text: "查看"; variant: "flat" }
    }
    NovaBanner {
        width: parent.width
        rounded: true
        Text { text: "常规密度横幅，可承载一段更长的说明文字。"; color: NovaTheme.textColor }
    }
}
```

三槽契约是 `avatar`（默认槽外）/ 默认 `content` / `action`，另有 `dense` / `rounded` / `inlineActions` / `tint`。上面第一张用了 `action` 放一个 `NovaBtn`，第二张只放文字——**同一个类型，两种密度，不用换组件。**

有一处实例层的小知识值得记：`tint` 目前没有直接绑定到组件内部的 `Rectangle.color`。所以想给横幅一个特定底色，是在实例层显式覆写 `color` / `border.color`，而不是改库组件 API。`nova-book` 工作室顶栏那条「小诺出马 | 工作室徽标 | 翰墨生花」就是这么做的：**用满三槽，背景在实例层覆写，库组件一个字没改。** 这比为了一个项目去改公共面文明得多。

## 9.6 卡片五：NovaLinearProgress 线性进度

一句话：一个数值，三种状态。

![NovaLinearProgress 浅色](../../../../../../images/2026/12/01/gallery/progress_light.png)

![NovaLinearProgress 深色](../../../../../../images/2026/12/01/gallery/progress_dark.png)

```qml
Column {
    anchors.centerIn: parent
    spacing: 26
    width: parent.width - 120
    NovaLinearProgress { width: parent.width; modelValue: 0.35 }
    NovaLinearProgress { width: parent.width; modelValue: 0.72 }
    NovaLinearProgress { width: parent.width; indeterminate: true }
}
```

`modelValue` 取 0~1，`indeterminate` 切成不确定态（不知道还要多久时的那种来回流动）。公共面 14 项 props 里还有 `buffer`（缓冲值）、`stripe`（条纹）、`reverse`、`rounded`、`size`、`animationSpeed`、`trackColor`、`tint`。

选它进 A 档有个私心：**它是五张卡片里最「不靠内容」的一张。** 前四张多少都在展示「能装什么」，这一张只展示「一个数值怎么被画出来」。如果一套设计令牌连这么朴素的东西都画得站得住，复杂的界面才可信。

## 9.7 B 档：把规则写进生成器

五张卡片、十张截图，A 档到此。产物是 `nova-book/images/2026/12/01/gallery/` 下 10 个 PNG，以及 `tools/gen_gallery.py` 这个可以重跑的生成器；本章的片段与它同源。但手工挑五个组件不难，**难的是换一批组件、升一次版本，还能不能自己长出来**。B 档回答的就是这个。

`tools/gen_gallery_full.py` 从 `api/nova-api-1.16.0.json` 的 157 个类型出发，落到 `nova-book/images/2026/12/01/gallery/b/`。它不认任何组件的名字，只认四条机检规则：**① 可实例化**——只取 `kind == component`，17 个单例直接跳过，不假装渲染；**② 挑属性**——`PREFERRED` 白名单（text / variant / size / dense …）优先，其余按字母序，最多 3 个，跳过只读、私有、布局模型类；**③ 给值**——按声明类型生成字面量，白名单值只在类型匹配时才用（`size` 在有些组件里是 `real`，硬塞 `md` 字符串会真机报错）；**④ 算不算画出来**——抓图后量标题带以下的「墨量」，与底色差异超过 8 的像素占比低于 0.2% 就判空白、**不入廊**。

第 ④ 条专治一类老实的失败：`NovaCardSection`、`NovaResizeObserver`、`NovaLiveRegion` 这类子项，单独放出来就是一块空白，收进画廊是骗读者。规则还带一层自愈：真机报 `Cannot assign to non-existent property` 或赋值类型不符时，按报错**精确剔除那一个属性**再重试，不维护人工黑名单，也不把整类型判死。这一轮只剔了 3 个属性（`NovaPagination.label`、`NovaParallax.extra`、`NovaImg.elapsed`）。

**如实交代边界**：157 个类型里，17 个单例不可实例化；剩下 140 个里 130 个出图 × 明暗 2 态 = **260 张 640×360 真机图**，另有 10 个未入廊——6 个墨量不足（必须活在父容器里），4 个 `Handle` 类真机加载失败（同样不能独立实例化）。**130 不是 157，也不假装是。** 每条的 module / a11y / 用了哪些属性 / 剔了哪些 / 墨量都记在 `images/2026/12/01/gallery/b/index.json` 里，`--check` 会同时校验齐备与「无旧轮次残留」。

![B 档 NovaBtn 深色](../../../../../../images/2026/12/01/gallery/b/NovaBtn.dark.png)

![B 档 NovaBtn 浅色](../../../../../../images/2026/12/01/gallery/b/NovaBtn.light.png)

工程上还有一条不能省：坑位 49 的 Qt offscreen 堆损坏是**累计 create 越多越容易炸**，所以渲染按每片 8 个类型拆成 **18 个独立子进程**，崩了重试，重试仍崩如实记 `crash`。这一轮 18 片零崩溃。`gallery_b_plan.json` 是纯文件的派生规划，不加载 Qt；改了规则重跑一遍，图与索引一起翻，绝不留下半张旧图。

**C 档**是站点 live demo：能在浏览器里改属性、即时看结果。这是独立议题，须明示后才做。

而在那之前，还有一件更基本的事：**漂亮必须可被机检。** 这些图不是手绘的、不是从别处截的，是真机渲染出来、且渲染源就是生成器里的 QML；A 档片段与卡片同源，B 档规则与索引同源。生成器失败会如实记下，绝不写半张图充数。这件事怎么做、中途踩了什么，是下一章的内容。

## 本章产出物（可核对）

- A 档截图：`nova-book/images/2026/12/01/gallery/` 下 `btn/chip/card/banner/progress` × `light/dark` 共 10 张 640×360 PNG（真机离屏渲染）。
- 生成器：`books/book20261201_01/tools/gen_gallery.py`（`QQuickView` + offscreen + `grabWindow()`；`--check` 复核；失败即退出）。
- 片段同源证据：五个场景文本与本章 9.2~9.6 的 QML 片段逐一对应，属性名取自 `api/nova-api-1.16.0.json` 的 props。
- 既有画廊：`pyside-nova/docs/components/showcase.md`（23 组合根 × 3 态 = 63 张三态图）+ `examples/controls/` 三个 demo 工程。
- Quasar 边界：`pyside-nova/docs/QUASAR_ACKNOWLEDGEMENT.md`（Inspired by，禁 fork / port）——借鉴呈现层，不借代码。
- 后续档位：B 全量派生（`gen_apidocs.py`）/ C 站点 live demo（独立议题，须 CSA 明示）。
