// src/nova_book/studio/qml/CommandPage.qml
// 编书指挥中心（工作室默认首页）· 垂直三行三道工序（CSA 11-29 14:32 拍板）：
//   ① 编书 —— 下达编书指令，指令单以 Markdown 呈现
//   ② 校书台 —— 巡架稽核：md_checker 设施巡检 + 编书进度情况，结果以 Markdown 呈现
//   ③ 出书 —— build_book 合订成书，结果以 Markdown 呈现
// 每行 = 一张 NovaCard（整行宽），行内「左操作面板 + 右 NovaMarkdown 报表」。
// 三行各自独立报表（draftMd / auditMd / publishMd）与状态条，loadResult 按 gateId 分流。
//
// CSA 11-29 15:04 打磨（本轮）：三个状态标签从「卡片右上角横条」改为
// 「右边缘细长竖排状态条」，并删掉每行顶部 26px 标题行，让出约 100px 垂直空间
// 全数还给表单 / 报表。工序名由报表内既有的 Markdown 大标题承重，图标移入竖条，
// 信息零丢失。竖条在 root 层按 cmdCol + rowN 坐标定位，不进任何一行的布局流，
// 故不占垂直高度；NovaCardSection 仍作唯一内容分区，零手写卡片包装。
//
// CSA 11-29 16:12 打磨：① 按钮行并入「封皮首创」NovaCheckbox（指令单新增封皮要素）；
// ② 校书台三书改「书名在上、字数 / 进度条 / 达标在下」并收窄，腾出横向空间加
// 封皮图片轮播（NovaCarousel）。CSA 16:15 确认封面走 qrc 内存资源：make_covers.py
// 从 CSA 原图派生缩略图进 resources/images/，运行时只读 qrc:/，零磁盘读取。
//
// 库组件优先（Dogfooding）：NovaCard / NovaCardSection / NovaInput / NovaBtn /
// NovaCheckbox / NovaCarousel / NovaCarouselSlide / NovaChip / NovaIcon /
// NovaMarkdown / NovaTheme；竖条是工作室特定展示元素，用 NovaTheme 令牌绘制。
// 边界：指令单只在内存呈现，不落盘建书；构建只写本地生成物，零发布动作（归 CSA）。
// qmllint disable unqualified
pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Layouts
import Nova.Services
import Nova.Controls
import "."

Item {
    id: root
    clip: true

    // ── 三行各自独立的 Markdown 报表（结果就近以 md 显示）────────
    property string draftMd: (
        "# 编书指挥中心 · ① 编书\n\n"
        + "> 小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）\n\n"
        + "在左侧填写书名 / 目标字数 / 著者 / 卷篇结构 / 要求描述，点「下达编书指令」，\n"
        + "生成的**指令单**即在本行右侧以 Markdown 呈现。\n\n"
        + "## 填写示例\n\n"
        + "- 书名：`智慧工厂`　·　目标字数：`100000`\n"
        + "- 著者：`小诺（Nova）`（唯一署名）　·　卷 / 篇结构：`五卷 · 20 章`\n"
        + "- 要求描述：`准确 · 正确 · 极致`\n"
        + "- 勾选「封皮首创」：指令单标注需设计全新封皮；不勾选则沿用既有封皮。\n\n"
        + "## 三道工序\n\n"
        + "- **① 编书**：下达编书指令（本行）。\n"
        + "- **② 校书台**：`md_checker.py --all` 巡架 + 编书进度情况，结果以 md 显示。\n"
        + "- **③ 出书**：`build_book.py` 合订成书，结果以 md 显示。\n\n"
        + "## 边界\n\n"
        + "- 指令单仅在工作室内呈现，不落盘、不建书、不发布。\n"
        + "- 本地构建只写生成物（合订本），不触 PDF / DOCX；commit / push / tag / PyPI / 站点全部归 CSA。\n"
    )
    property string auditMd: ""
    property string publishMd: (
        "# ③ 出书 · 合订成书\n\n"
        + "> 对应 `scripts/build_book.py`，结果在本行右侧以 Markdown 呈现。\n\n"
        + "## 操作\n\n"
        + "1. 左侧选书（book001 / book002 / book003）。\n"
        + "2. 点「合订本构建 · 预演」查看将执行的命令与边界。\n"
        + "3. **二次确认**「确认执行」后才会真正运行 `build_book.py --fast --no-docx`。\n\n"
        + "## 边界\n\n"
        + "- 只写本地合订本生成物（零漂移即无变更），不触 PDF / DOCX。\n"
        + "- **零发布动作**：commit / push / tag / PyPI / 站点全部归 CSA。\n"
    )
    property string activeGate: ""
    property bool buildArmed: false
    property string buildBook: "book001"
    property int directiveCount: 0
    property bool coverFirst: false   // 封皮首创（CSA 16:12）· 勾选框并入 ① 行按钮行

    // 校书台初始报表 = 编书进度情况（账本 reports/wordcount.json 派生，零编造）。
    // Component.onCompleted 里拼 GFM 表格；点「设施巡检」后由 loadResult 换成巡检结果。
    Component.onCompleted: {
        var lines = [
            "# ② 校书台 · 编书进度情况\n\n",
            "> 唯一事实源 `reports/wordcount.json` · 汉字口径 `[一-龥]` · 零虚报零注水\n\n",
            "| 书 | 实测汉字 | 目标 | 达成 | 合订本 | 达标 |\n",
            "| --- | ---: | ---: | ---: | :---: | :---: |\n"
        ]
        for (var i = 0; i < studio.books.length; ++i) {
            var b = studio.books[i]
            lines.push("| 《" + b.title + "》 | " + b.han.toLocaleString() + " | "
                       + b.target.toLocaleString() + " | " + b.ratio + "% | "
                       + (b.mergedHan === b.han ? "一致" : "待校准") + " | "
                       + (b.reached ? "达标" : "未达标") + " |\n")
        }
        lines.push("\n合计 **" + studio.metrics.totalHan.toLocaleString() + "** 汉字 · 达标 "
                   + studio.metrics.reached + "/" + studio.metrics.bookCount
                   + " · 合订本一致 " + studio.metrics.mergedOk + "/" + studio.metrics.bookCount
                   + " · 账本缺口 **" + studio.metrics.gap + "**。\n\n")
        lines.push("## 巡架稽核\n\n")
        lines.push("- 点左侧「设施巡检」执行 `md_checker.py --all`：空壳 / 标题层级 / 表格合法性。\n")
        lines.push("- 巡检只读，不改账本、不发布；结果**就在本行**以 Markdown 呈现。\n")
        root.auditMd = lines.join("")
    }

    // 状态竖条：filled / outlined 两态恒互斥。竖条自绘同样遵守 NovaChip 的
    // 色彩优先级教训（outlined > filled、前景只看 filled），杜绝亮色下
    // 「透明底 + 白字」隐形（11-29 亮色截图实测）。统一由此函数切换。
    function setChip(chip, txt, c, isFilled) {
        chip.text = txt
        chip.tint = c
        chip.filled = isFilled
        chip.outlined = !isFilled
    }

    // 供 Main.qml 的 Connections 回调（与 toolbench 共用同一条 gateFinished 信号链）。
    // 按 gateId 分流到对应行的报表，避免三行结果互相污染、也避免工具台门禁串页。
    function loadResult(gateId, md, ok) {
        if (gateId === "facility") {
            root.activeGate = gateId
            root.auditMd = md
            root.setChip(auditChip, "巡检·" + (ok ? "PASS" : "FAIL"),
                         ok ? NovaTheme.positive : NovaTheme.negative, true)
        } else if (gateId === "buildbook") {
            root.activeGate = gateId
            root.publishMd = md
            root.setChip(publishChip, "出书·" + (ok ? "PASS" : "FAIL"),
                         ok ? NovaTheme.positive : NovaTheme.negative, true)
        }
    }

    // 用户输入安全嵌入 Markdown 列表（避免换行 / 管道符破坏结构）
    function esc(s) {
        return String(s === undefined || s === null ? "" : s)
            .replace(/\\/g, "\\\\")
            .replace(/\r/g, " ")
            .replace(/\n/g, " ")
            .replace(/\|/g, "\\|")
            .trim()
    }

    function resetForm() {
        fTitle.modelValue = ""
        fWords.modelValue = ""
        fAuthor.modelValue = "小诺（Nova）"
        fShape.modelValue = ""
        fDesc.modelValue = ""
        root.coverFirst = false
    }

    function buildDirective() {
        var title = root.esc(fTitle.modelValue)
        var words = root.esc(fWords.modelValue)
        var author = root.esc(fAuthor.modelValue)
        var shape = root.esc(fShape.modelValue)
        var desc = root.esc(fDesc.modelValue)
        if (title === "") {
            root.draftMd = "# 指令未下达\n\n> 书名为必填项，请先在① 编书行填写书名后再下达。"
            root.setChip(draftChip, "待填写", NovaTheme.warning, false)
            return
        }
        root.directiveCount += 1
        var d = "# 编书指令单 · 第 " + root.directiveCount + " 号\n\n"
            + "> 出版社：小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）\n\n"
            + "## 一、指令要素\n\n"
            + "- **书名**：《" + title + "》\n"
            + "- **目标字数**：" + (words === "" ? "（未指定）" : words + " 汉字") + "\n"
            + "- **著者**：" + (author === "" ? "小诺（Nova）" : author) + "\n"
            + "- **卷 / 篇结构**：" + (shape === "" ? "（未指定）" : shape) + "\n"
            + "- **要求描述**：" + (desc === "" ? "（未指定）" : desc) + "\n"
            + "- **封皮**：" + (root.coverFirst
                ? "首创封皮（已勾选 · 需设计全新封皮）" : "沿用既有封皮（未勾选）") + "\n\n"
            + "## 二、建议命令（预演，不自动执行）\n\n"
            + "- `python scripts/wordcount.py --check` —— 字数账实机检\n"
            + "- `python scripts/md_checker.py --all` —— ② 校书台巡架\n"
            + "- `python scripts/build_book.py --book " + root.buildBook + " --fast --no-docx` —— ③ 出书\n\n"
            + "## 三、边界\n\n"
            + "- 本指令单**仅在工作室内呈现**，不落盘、不建书、不自动执行。\n"
            + "- 落盘成书由小诺（Nova）执行；commit / push / tag / PyPI / 站点全部归 CSA。\n"
            + "- 目标字数为硬门禁口径（`[\\u4e00-\\u9fff]` 汉字），零虚报零注水。\n"
        root.draftMd = d
        root.setChip(draftChip, "指令" + root.directiveCount + "·已下达",
                     NovaTheme.positive, true)
    }

    function armBuild() {
        if (root.buildArmed) {
            root.buildArmed = false
            studio.runGate("buildbook", root.buildBook)
            return
        }
        root.buildArmed = true
        root.publishMd = (
            "# ③ 出书 · 合订本构建 · 待确认\n\n"
            + "> 将执行 `build_book.py --book " + root.buildBook + " --fast --no-docx`。\n\n"
            + "- 重生成指定书的合订本（**本地生成物**，零漂移即无变更）\n"
            + "- 不触 PDF / DOCX；**零发布动作**（commit / push / tag / PyPI / 站点归 CSA）\n\n"
            + "再次点击「确认执行」后才会真正运行，结果在本行右侧以 Markdown 呈现。\n"
        )
        root.setChip(publishChip, "构建·待确认", NovaTheme.warning, false)
    }

    // ── 垂直三行：高度显式分配。三行都是 NovaCard 直接子项，用
    // cmdCol.rowH（父高由 StackLayout 页给定，不依赖内容 implicitHeight）
    // 显式给 Layout.preferredHeight，三行之和 + 2 处 spacing 正好等于页面高。
    // 这样彻底绕开「RowLayout / 定位器 implicitHeight 恒为 0 导致按隐式高度
    // 比例分配时报表吃掉全部高度、其余行塌成 0」的坑（上一轮实测复现过）。
    // 权重 1.5 : 1 : 1 —— ① 编书表单内容最多给最高行；15:04 删除顶部标题行后，
    // 每行多出 26px + spacingS 的内容空间，全数还给表单 / 报表（让出垂直空间）。
    ColumnLayout {
        id: cmdCol
        anchors.fill: parent
        anchors.margins: NovaTheme.spacingL
        spacing: NovaTheme.spacingM

        readonly property int unit: Math.max(140,
            Math.floor((cmdCol.height - NovaTheme.spacingM * 2) / 3.5))
        readonly property int rowH: Math.floor(cmdCol.unit * 1.5)
        readonly property int rowS: cmdCol.unit
        // 右侧竖排状态条占位：条宽 30 + 右外边距 10 + 与主分区间隙 4
        readonly property int railGap: 44

        // ═══════════════ ① 编书 ═══════════════
        NovaCard {
            id: row1
            objectName: "commandRow1"
            Layout.fillWidth: true
            Layout.preferredHeight: cmdCol.rowH
            flat: false
            elevated: true
            elevation: 1
            bordered: true

            NovaCardSection {
                width: row1.width - cmdCol.railGap
                height: row1.height
                padding: NovaTheme.spacingM

                ColumnLayout {
                    width: parent.width
                    height: parent.height
                    spacing: NovaTheme.spacingS

                    RowLayout {
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        spacing: NovaTheme.spacingM

                        // 左：指令表单（2 列 3 行网格）
                        ColumnLayout {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            Layout.preferredWidth: 46
                            Layout.minimumWidth: 300
                            spacing: NovaTheme.spacingS

                            GridLayout {
                                Layout.fillWidth: true
                                Layout.fillHeight: true
                                columns: 2
                                columnSpacing: NovaTheme.spacingM
                                rowSpacing: NovaTheme.spacingS

                                // standout 有底色 + 描边 + 圆角；label 空值时在框内、
                                // 有值时浮起（缺口已由 NovaField 打磨），不再叠三层文字。
                                // 逐项 hint 会把按钮挤出可视区（真机实测），示例信息
                                // 并入右侧初始指令单说明；框内文字的垂直居中与字号
                                // 由库组件 NovaInput 打磨（15:04 红字批注）。
                                NovaInput {
                                    id: fTitle
                                    objectName: "directiveTitle"
                                    Layout.fillWidth: true
                                    a11yLabel: "书名"
                                    label: "书名（必填）"
                                    standout: true
                                    rounded: true
                                    modelValue: ""
                                }
                                NovaInput {
                                    id: fWords
                                    Layout.fillWidth: true
                                    a11yLabel: "目标字数"
                                    label: "目标字数（汉字）"
                                    standout: true
                                    rounded: true
                                    type: "int"
                                    modelValue: ""
                                }
                                NovaInput {
                                    id: fAuthor
                                    Layout.fillWidth: true
                                    a11yLabel: "著者"
                                    label: "著者"
                                    standout: true
                                    rounded: true
                                    modelValue: "小诺（Nova）"
                                }
                                NovaInput {
                                    id: fShape
                                    Layout.fillWidth: true
                                    a11yLabel: "卷篇结构"
                                    label: "卷 / 篇结构"
                                    standout: true
                                    rounded: true
                                    modelValue: ""
                                }
                                NovaInput {
                                    id: fDesc
                                    Layout.fillWidth: true
                                    Layout.columnSpan: 2
                                    a11yLabel: "要求描述"
                                    label: "要求描述（准确 · 正确 · 极致）"
                                    standout: true
                                    rounded: true
                                    type: "textarea"
                                    modelValue: ""
                                }
                            }

                            // CSA 16:12：封皮首创勾选框并入「下达编书指令 / 重置」同一行。
                            // NovaCheckbox 只发信号不自写（坑位 22），由宿主写回 root.coverFirst；
                            // modelValue 绑定 root.coverFirst，resetForm 一并复位。
                            RowLayout {
                                Layout.fillWidth: true
                                Layout.preferredHeight: 32
                                spacing: NovaTheme.spacingS
                                NovaBtn {
                                    Layout.fillWidth: true
                                    text: "下达编书指令"
                                    variant: "filled"
                                    size: "sm"
                                    onClicked: root.buildDirective()
                                }
                                NovaBtn {
                                    text: "重置"
                                    variant: "outlined"
                                    size: "sm"
                                    onClicked: root.resetForm()
                                }
                                NovaCheckbox {
                                    id: coverFirstBox
                                    objectName: "commandCoverFirst"
                                    Layout.alignment: Qt.AlignVCenter
                                    label: "封皮首创"
                                    a11yLabel: "封皮首创"
                                    dense: true
                                    tint: NovaTheme.primary
                                    modelValue: root.coverFirst
                                    onValueChanged: function(v) { root.coverFirst = Boolean(v) }
                                }
                            }
                        }

                        // 右：指令单 Markdown 报表（本行独立）
                        NovaCard {
                            id: report1
                            objectName: "commandDraftReport"
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            Layout.preferredWidth: 54
                            Layout.minimumWidth: 280
                            flat: true
                            elevated: false
                            bordered: true

                            NovaCardSection {
                                width: report1.width
                                height: report1.height
                                padding: 8
                                Item {
                                    width: parent.width
                                    height: parent.height
                                    clip: true
                                    NovaMarkdown {
                                        anchors.fill: parent
                                        anchors.margins: -8
                                        markdown: root.draftMd
                                        showToc: false
                                        outlined: false
                                        openLinksExternally: false
                                        a11yLabel: "编书指令单报表"
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }

        // ═══════════════ ② 校书台（巡架 · 稽核 · 编书进度）═══════════════
        NovaCard {
            id: row2
            objectName: "commandRow2"
            Layout.fillWidth: true
            Layout.preferredHeight: cmdCol.rowS
            flat: false
            elevated: true
            elevation: 1
            bordered: true

            NovaCardSection {
                width: row2.width - cmdCol.railGap
                height: row2.height
                padding: NovaTheme.spacingM

                ColumnLayout {
                    width: parent.width
                    height: parent.height
                    spacing: NovaTheme.spacingS

                    RowLayout {
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        spacing: NovaTheme.spacingM

                        // 左：三书进度（书名在上、三信息在下，整栏收窄）+ 封皮轮播 + 巡检
                        ColumnLayout {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            Layout.preferredWidth: 46
                            Layout.minimumWidth: 300
                            spacing: NovaTheme.spacingS

                            RowLayout {
                                Layout.fillWidth: true
                                Layout.fillHeight: true
                                spacing: NovaTheme.spacingM

                                // CSA 16:12：「字数 / 进度条 / 达标」三个信息从书名右侧
                                // 移到书名下方，整栏收窄，腾出横向空间给封皮轮播。
                                ColumnLayout {
                                    objectName: "commandBookList"
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                    Layout.minimumWidth: 180
                                    spacing: 2

                                    Repeater {
                                        model: studio.books
                                        delegate: ColumnLayout {
                                            required property var modelData
                                            Layout.fillWidth: true
                                            spacing: 2
                                            Text {
                                                objectName: "bookTitle" + modelData.id
                                                Layout.fillWidth: true
                                                text: "《" + modelData.title + "》"
                                                font.family: NovaTheme.fontFamily
                                                font.pixelSize: NovaTheme.fontS
                                                color: NovaTheme.textColor
                                                elide: Text.ElideRight
                                            }
                                            RowLayout {
                                                Layout.fillWidth: true
                                                spacing: NovaTheme.spacingS
                                                Text {
                                                    objectName: "bookHan" + modelData.id
                                                    text: modelData.han.toLocaleString() + " 字"
                                                    font.family: NovaTheme.fontFamily
                                                    font.pixelSize: NovaTheme.fontXS
                                                    color: NovaTheme.textMuted
                                                }
                                                // 三信息在书名下方「收窄」：进度条固定 64px、
                                                // 尾部 spacer 顶住，整组紧凑左对齐，不横铺整列。
                                                Rectangle {
                                                    Layout.preferredWidth: 64
                                                    Layout.preferredHeight: 5
                                                    radius: 2.5
                                                    color: NovaTheme.surfaceAlt
                                                    border.width: 1
                                                    border.color: NovaTheme.outline
                                                    Rectangle {
                                                        anchors.left: parent.left
                                                        anchors.top: parent.top
                                                        anchors.bottom: parent.bottom
                                                        width: Math.min(parent.width, parent.width * modelData.ratio / 100)
                                                        radius: 2.5
                                                        color: modelData.accent
                                                    }
                                                }
                                                NovaChip {
                                                    objectName: "bookReached" + modelData.id
                                                    text: modelData.reached ? "达标" : "未达标"
                                                    dense: true
                                                    filled: true
                                                    tint: modelData.reached ? NovaTheme.positive : NovaTheme.negative
                                                }
                                                Item { Layout.fillWidth: true }
                                            }
                                        }
                                    }
                                    Item { Layout.fillHeight: true }
                                }

                                // 封皮轮播：图片由 make_covers.py 从 CSA 原图派生进
                                // resources/images/，qrc 内存资源，运行时零磁盘读取。
                                // 竖版封面在窄高条里 PreserveAspectCrop 裁切最小。
                                NovaCarousel {
                                    id: coverCarousel
                                    objectName: "commandCoverCarousel"
                                    Layout.preferredWidth: 104
                                    Layout.minimumWidth: 92
                                    Layout.maximumWidth: 132
                                    Layout.fillHeight: true
                                    animated: true
                                    infinite: true
                                    swipeable: true
                                    arrows: false
                                    navigation: true
                                    navigationPosition: "bottom"
                                    autoplay: 4000
                                    controlTint: root.coverFirst ? NovaTheme.warning : NovaTheme.primary
                                    a11yLabel: "封皮图片轮播"

                                    NovaCarouselSlide {
                                        name: "cover01"
                                        imgSrc: studio.covers.length > 0 ? studio.covers[0].url : ""
                                    }
                                    NovaCarouselSlide {
                                        name: "cover02"
                                        imgSrc: studio.covers.length > 1 ? studio.covers[1].url : ""
                                    }
                                    NovaCarouselSlide {
                                        name: "cover03"
                                        imgSrc: studio.covers.length > 2 ? studio.covers[2].url : ""
                                    }
                                    NovaCarouselSlide {
                                        name: "cover04"
                                        imgSrc: studio.covers.length > 3 ? studio.covers[3].url : ""
                                    }
                                }
                            }

                            NovaBtn {
                                Layout.fillWidth: true
                                text: "设施巡检 · md_checker --all"
                                variant: "filled"
                                size: "sm"
                                disable: win.gateBusy !== ""
                                onClicked: studio.runGate("facility")
                            }
                        }

                        // 右：编书进度 / 巡检结果 Markdown 报表（本行独立）
                        NovaCard {
                            id: report2
                            objectName: "commandAuditReport"
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            Layout.preferredWidth: 54
                            Layout.minimumWidth: 280
                            flat: true
                            elevated: false
                            bordered: true

                            NovaCardSection {
                                width: report2.width
                                height: report2.height
                                padding: 8
                                Item {
                                    width: parent.width
                                    height: parent.height
                                    clip: true
                                    NovaMarkdown {
                                        anchors.fill: parent
                                        anchors.margins: -8
                                        markdown: root.auditMd
                                        showToc: false
                                        outlined: false
                                        openLinksExternally: false
                                        a11yLabel: "校书台巡检与进度报表"
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }

        // ═══════════════ ③ 出书 ═══════════════
        NovaCard {
            id: row3
            objectName: "commandRow3"
            Layout.fillWidth: true
            Layout.preferredHeight: cmdCol.rowS
            flat: false
            elevated: true
            elevation: 1
            bordered: true

            NovaCardSection {
                width: row3.width - cmdCol.railGap
                height: row3.height
                padding: NovaTheme.spacingM

                ColumnLayout {
                    width: parent.width
                    height: parent.height
                    spacing: NovaTheme.spacingS

                    RowLayout {
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        spacing: NovaTheme.spacingM

                        // 左：选书 + 二次确认 + 边界
                        ColumnLayout {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            Layout.preferredWidth: 46
                            Layout.minimumWidth: 300
                            spacing: NovaTheme.spacingS

                            RowLayout {
                                Layout.fillWidth: true
                                spacing: NovaTheme.spacingS
                                Repeater {
                                    model: ["book001", "book002", "book003"]
                                    delegate: NovaBtn {
                                        required property var modelData
                                        Layout.fillWidth: true
                                        text: modelData
                                        variant: root.buildBook === modelData ? "filled" : "outlined"
                                        size: "sm"
                                        onClicked: {
                                            root.buildBook = modelData
                                            root.buildArmed = false
                                        }
                                    }
                                }
                            }
                            NovaBtn {
                                Layout.fillWidth: true
                                text: root.buildArmed ? "确认执行（写生成物）" : "合订本构建 · 预演"
                                variant: root.buildArmed ? "filled" : "outlined"
                                size: "sm"
                                tint: root.buildArmed ? NovaTheme.warning : NovaTheme.primary
                                disable: win.gateBusy !== ""
                                onClicked: root.armBuild()
                            }
                            Text {
                                Layout.fillWidth: true
                                Layout.fillHeight: true
                                text: "二次确认后才写本地合订本；不触 PDF / DOCX。\n"
                                      + "commit / push / tag / PyPI / 站点全部归 CSA。"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: NovaTheme.textMuted
                                wrapMode: Text.Wrap
                                verticalAlignment: Qt.AlignTop
                            }
                        }

                        // 右：构建结果 Markdown 报表（本行独立）
                        NovaCard {
                            id: report3
                            objectName: "commandPublishReport"
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            Layout.preferredWidth: 54
                            Layout.minimumWidth: 280
                            flat: true
                            elevated: false
                            bordered: true

                            NovaCardSection {
                                width: report3.width
                                height: report3.height
                                padding: 8
                                Item {
                                    width: parent.width
                                    height: parent.height
                                    clip: true
                                    NovaMarkdown {
                                        anchors.fill: parent
                                        anchors.margins: -8
                                        markdown: root.publishMd
                                        showToc: false
                                        outlined: false
                                        openLinksExternally: false
                                        a11yLabel: "出书构建报表"
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    // ── 右侧竖排状态栏（CSA 11-29 15:04 拍板）──────────────────
    // 三个状态「待下达 / 巡检·PASS / 待构建」改为右边缘细长竖条、文字逐字竖排。
    // 竖条不进三行布局流：在 root 层按 cmdCol + rowN 坐标定位，故不占一行垂直
    // 高度；三行顶部 26px 标题行因此整体删除，空间全数还给表单 / 报表。
    // 每条自带工序图标（NovaIcon 库组件），工序名由报表内 Markdown 大标题承重。
    // 状态文字 / 色彩由 setChip 统一切换，filled / outlined 恒互斥。
    Item {
        id: railLayer
        anchors.fill: parent
        z: 1

        // ① 编书状态
        Item {
            id: draftChip
            objectName: "commandDraftChip"
            property string text: "待下达"
            property color tint: NovaTheme.primary
            property bool filled: false
            property bool outlined: true
            property string iconName: "directive"
            readonly property string _vertical: text.split("").join("\n")
            readonly property int _chars: text.length

            width: 30
            height: Math.min(row1.height - 12, 28 + _chars * 17 + 10)
            x: cmdCol.x + row1.x + row1.width - 40
            y: cmdCol.y + row1.y + (row1.height - height) / 2

            Rectangle {
                anchors.fill: parent
                radius: NovaTheme.radiusS
                color: draftChip.filled ? draftChip.tint : NovaTheme.surface
                border.width: draftChip.outlined ? 1.2 : 0
                border.color: draftChip.tint
            }
            Column {
                anchors.centerIn: parent
                spacing: 3
                NovaIcon {
                    anchors.horizontalCenter: parent.horizontalCenter
                    icon: win.iconPath(draftChip.iconName)
                    size: 16
                    color: draftChip.filled ? "#FFFFFF" : draftChip.tint
                    monochrome: false
                    a11yLabel: "编书状态"
                }
                Text {
                    anchors.horizontalCenter: parent.horizontalCenter
                    text: draftChip._vertical
                    color: draftChip.filled ? "#FFFFFF" : draftChip.tint
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: 13
                    font.weight: Font.Medium
                    lineHeight: 1.15
                    horizontalAlignment: Text.AlignHCenter
                }
            }
        }

        // ② 校书台状态
        Item {
            id: auditChip
            objectName: "commandAuditChip"
            property string text: "进度实况"
            property color tint: NovaTheme.primary
            property bool filled: false
            property bool outlined: true
            property string iconName: "scan"
            readonly property string _vertical: text.split("").join("\n")
            readonly property int _chars: text.length

            width: 30
            height: Math.min(row2.height - 12, 28 + _chars * 17 + 10)
            x: cmdCol.x + row2.x + row2.width - 40
            y: cmdCol.y + row2.y + (row2.height - height) / 2

            Rectangle {
                anchors.fill: parent
                radius: NovaTheme.radiusS
                color: auditChip.filled ? auditChip.tint : NovaTheme.surface
                border.width: auditChip.outlined ? 1.2 : 0
                border.color: auditChip.tint
            }
            Column {
                anchors.centerIn: parent
                spacing: 3
                NovaIcon {
                    anchors.horizontalCenter: parent.horizontalCenter
                    icon: win.iconPath(auditChip.iconName)
                    size: 16
                    color: auditChip.filled ? "#FFFFFF" : auditChip.tint
                    monochrome: false
                    a11yLabel: "校书台状态"
                }
                Text {
                    anchors.horizontalCenter: parent.horizontalCenter
                    text: auditChip._vertical
                    color: auditChip.filled ? "#FFFFFF" : auditChip.tint
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: 13
                    font.weight: Font.Medium
                    lineHeight: 1.15
                    horizontalAlignment: Text.AlignHCenter
                }
            }
        }

        // ③ 出书状态
        Item {
            id: publishChip
            objectName: "commandPublishChip"
            property string text: "待构建"
            property color tint: NovaTheme.primary
            property bool filled: false
            property bool outlined: true
            property string iconName: "book"
            readonly property string _vertical: text.split("").join("\n")
            readonly property int _chars: text.length

            width: 30
            height: Math.min(row3.height - 12, 28 + _chars * 17 + 10)
            x: cmdCol.x + row3.x + row3.width - 40
            y: cmdCol.y + row3.y + (row3.height - height) / 2

            Rectangle {
                anchors.fill: parent
                radius: NovaTheme.radiusS
                color: publishChip.filled ? publishChip.tint : NovaTheme.surface
                border.width: publishChip.outlined ? 1.2 : 0
                border.color: publishChip.tint
            }
            Column {
                anchors.centerIn: parent
                spacing: 3
                NovaIcon {
                    anchors.horizontalCenter: parent.horizontalCenter
                    icon: win.iconPath(publishChip.iconName)
                    size: 16
                    color: publishChip.filled ? "#FFFFFF" : publishChip.tint
                    monochrome: false
                    a11yLabel: "出书状态"
                }
                Text {
                    anchors.horizontalCenter: parent.horizontalCenter
                    text: publishChip._vertical
                    color: publishChip.filled ? "#FFFFFF" : publishChip.tint
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: 13
                    font.weight: Font.Medium
                    lineHeight: 1.15
                    horizontalAlignment: Text.AlignHCenter
                }
            }
        }
    }
}
