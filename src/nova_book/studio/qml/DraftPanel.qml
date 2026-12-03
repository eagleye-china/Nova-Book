// DraftPanel.qml
// ① 编书工序面板：编书指挥中心（指令单 / 二次确认 / 订书回执）。
// CommandPage.qml 于 12-03 18:0x 拆分为三面板文件（CSA：「这三个 tab 的 qml 都在一个
// QML 文件中吗？一个切割开吧」）。本文件是纯搬移，语义 / 文案 / objectName 逐字保留：
// 原文件同段落代码整段下放，仅把宿主 root 改为本面板 root（id 同名，引用零改动）。
// 契约：本文件根即 NovaTabPanel；name / opacity / objectName 由宿主实例化时写入，
// 面板常驻不销毁（切页只改 opacity，三份报表与状态零丢失）。
// 依赖：win（宿主窗口，取 iconPath）、studio（rootContext 数据桥，全局可见）。
pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Layouts
import Nova.Services
import Nova.Controls
import "."

NovaTabPanel {
    id: root
    property var win: null
    // win 由宿主 CommandPage 实例化时注入；未注入（预览 / 单测）时取空串，
    // 杜绝初始化瞬间对 null 取方法报 TypeError。
    function iconPath(name) {
        return root.win ? root.win.iconPath(name) : ""
    }


    // ── 本页报表与表单快照（原 CommandPage 根属性，随面板下放）──
    property string draftMd: (
        "# 编书指挥中心 · ① 编书\n\n"
        + "> 小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）\n\n"
        + "在左侧填写书名 / 目标字数 / 著者 / 卷篇结构 / 要求描述，点「下达编书指令」，\n"
        + "生成的**指令单**即在本页右侧以 Markdown 呈现。\n\n"
        + "## 填写示例\n\n"
        + "- 书名：`智慧工厂`　·　目标字数：`100000`\n"
        + "- 著者：`小诺（Nova）`（唯一署名）　·　卷 / 篇结构：`五卷 · 20 章`\n"
        + "- 要求描述：`准确 · 正确 · 极致`\n"
        + "- 「封皮首创」**默认勾选**：小诺为每部书创建主封皮（著书日期_序号）；\n"
        + "  不勾选则沿用既有封皮。\n\n"
        + "## 三道工序\n\n"
        + "- **① 编书**：下达编书指令（本页）。\n"
        + "- **② 校书**：`md_checker.py --all` 巡架 + 编书进度情况，结果以 md 显示。\n"
        + "- **③ 出书**：`build_book.py` 合订成书，结果以 md 显示。\n\n"
        + "## 边界\n\n"
        + "- 指令单先在 NovaDialog 里以 Markdown 预览，**点「确定并下单」才落盘**为\n"
        + "  `directives/orderYYYYMMDDhhmmss.md`；取消 / ESC / 点遮罩一律**零落盘**。\n"
        + "- 小诺监视 `directives/`，发现新订单即登记、著书（工单骨架），台账 `registry.json`。\n"
        + "- 订单产物不写 `books/`、不计入正式书目汉字账本；commit / push / tag / PyPI / 站点全部归 CSA。\n"
    )
    property int directiveCount: 0
    property bool coverFirst: true    // 封皮首创（CSA 16:46 默认勾选）· 每部书都由小诺创建主封皮
    property real draftSplitPct: 46     // ① 编书：表单 | 指令单报表
    property string pendingTitle: ""
    property string pendingWords: ""
    property string pendingAuthor: ""
    property string pendingShape: ""
    property string pendingDesc: ""
    property bool pendingCoverFirst: true
    property string lastOrderId: ""

    function setChip(chip, txt, c, isFilled) {
        chip.text = txt
        chip.tint = c
        chip.filled = isFilled
        chip.outlined = !isFilled
    }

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
        root.coverFirst = true       // 复位回默认态：封皮首创默认勾选
    }

    function buildDirective() {
        var title = root.esc(fTitle.modelValue)
        var words = root.esc(fWords.modelValue)
        var author = root.esc(fAuthor.modelValue)
        var shape = root.esc(fShape.modelValue)
        var desc = root.esc(fDesc.modelValue)
        if (title === "") {
            root.draftMd = "# 指令未下达\n\n> 书名为必填项，请先在 ① 编书页填写书名后再下达。"
            root.setChip(draftChip, "待填写", NovaTheme.warning, false)
            return
        }
        root.directiveCount += 1
        // 对话框打开瞬间快照要素：确认时用快照下单，杜绝预览与落盘内容不一致。
        root.pendingTitle = title
        root.pendingWords = words
        root.pendingAuthor = author
        root.pendingShape = shape
        root.pendingDesc = desc
        root.pendingCoverFirst = root.coverFirst
        var d = "# 编书指令单 · 第 " + root.directiveCount + " 号\n\n"
            + "> 出版社：小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）\n\n"
            + "## 一、指令要素\n\n"
            + "- **书名**：《" + title + "》\n"
            + "- **目标字数**：" + (words === "" ? "（未指定）" : words + " 汉字") + "\n"
            + "- **著者**：" + (author === "" ? "小诺（Nova）" : author) + "\n"
            + "- **卷 / 篇结构**：" + (shape === "" ? "（未指定）" : shape) + "\n"
            + "- **要求描述**：" + (desc === "" ? "（未指定）" : desc) + "\n"
            + "- **封皮**：" + (root.coverFirst
                ? "首创封皮（默认勾选 · 为本书创建主封皮）" : "沿用既有封皮（未勾选）") + "\n\n"
            + "## 二、二次确认（NovaDialog）\n\n"
            + "- 本指令单已在对话框以 Markdown 预览；**点「确定并下单」才写盘**。\n"
            + "- 取消 / ESC / 点遮罩 → **零落盘**，可继续修改表单。\n"
            + "- 落盘位置：`directives/orderYYYYMMDDhhmmss.md`（同秒自动加 `_2`，绝不覆盖）。\n\n"
            + "## 三、订书流水线\n\n"
            + "1. 小诺监视 `directives/`，发现新订单 → 登记 `registered`。\n"
            + "2. 著书骨架 → `directives/work/<order_id>/`（`drafted`）。\n"
            + "3. 台账 `directives/registry.json` 置 `done`，回执回本页报表。\n\n"
            + "## 四、边界\n\n"
            + "- 订单产物**不写 `books/`**：三书已封版，汉字计入 **0**，`wordcount.py` 账本零漂移。\n"
            + "- 著书产物是**著作工单骨架**（著作计划 / 章节规划 / 卷首规划），不是正文；\n"
            + "  正式正文著述须 CSA 授权（会动 `books/` 与合订本账本）。\n"
            + "- commit / push / tag / PyPI / 站点全部归 CSA。\n"
        root.draftMd = d
        root.setChip(draftChip, "待确认", NovaTheme.warning, false)
        root.openDirectiveDialog()
    }

    Component {
        id: directivePreview
        NovaMarkdown {
            width: 470
            height: 300
            markdown: root.draftMd
            showToc: false
            outlined: false
            openLinksExternally: false
            a11yLabel: "编书指令单预览"
        }
    }

    function openDirectiveDialog() {
        NovaDialog.show({
            title: "编书指令单 · 二次确认",
            message: "确认后将写入 directives/order<时间戳>.md；取消 / ESC / 点遮罩均不落盘。",
            contentDelegate: directivePreview,
            ok: { label: "确定并下单", variant: "filled" },
            cancel: "返回修改",
            focus: "cancel",         // 默认焦点落「返回修改」，防误按 Enter 直接下单
            persistent: false,
            onDismiss: function(reason) {
                if (reason === "ok")
                    root.submitOrder()
                else if (reason === "cancel" || reason === "backdrop" || reason === "escape")
                    root.cancelOrder()
                // reason === "api"：程序化关闭（如自检 closePopups），不改报表、零落盘
            }
        })
    }

    function submitOrder() {
        var oid = studio.placeOrder(root.pendingTitle, root.pendingWords,
                                    root.pendingAuthor, root.pendingShape,
                                    root.pendingDesc, root.pendingCoverFirst)
        if (oid === "") {
            root.draftMd = "# 下单失败\n\n> 订书单未落盘，请检查 `directives/` 目录权限后重试。"
            root.setChip(draftChip, "下单失败", NovaTheme.negative, true)
            return
        }
        root.lastOrderId = oid
        root.draftMd = "# 订书单已下达 · " + oid + "\n\n"
            + "> 二次确认后落盘 `directives/" + oid + ".md`；取消 / ESC / 点遮罩均零落盘。\n\n"
            + "## 要素（快照）\n\n"
            + "- **书名**：《" + root.pendingTitle + "》\n"
            + "- **目标字数**：" + (root.pendingWords === "" ? "（未指定）" : root.pendingWords) + "\n"
            + "- **著者**：" + root.pendingAuthor + "\n"
            + "- **封皮**：" + (root.pendingCoverFirst ? "首创封皮" : "沿用既有封皮") + "\n\n"
            + "## 后续（小诺自动执行）\n\n"
            + "- 监视 `directives/` → 登记 `registered` → 著书骨架 `drafted` → 台账 `done`。\n"
            + "- 产物 `directives/work/" + oid + "/`，**不计入三书汉字账本**、不写 `books/`、零发布。\n\n"
            + studio.orders.table_md
        root.setChip(draftChip, "已下单 · 待受理", NovaTheme.warning, false)
    }

    function cancelOrder() {
        root.draftMd = "# 指令未下达 · 已取消\n\n"
            + "> 对话框选择「返回修改」/ ESC / 点遮罩：**零落盘**，未生成任何订书单。\n\n"
            + "可继续修改表单，再点「下达编书指令」重新预览。\n\n"
            + studio.orders.table_md
        root.setChip(draftChip, "已取消", NovaTheme.textMuted, false)
    }

    function loadOrderResult(oid, md, ok) {
        root.lastOrderId = oid
        root.draftMd = "# 订书回执 · " + oid + "\n\n" + md
        root.setChip(draftChip, ok ? "已受理 · 已著书" : "处理中",
                     ok ? NovaTheme.positive : NovaTheme.warning, true)
    }

                    // ═══════════════ ① 编书 ═══════════════
                    NovaCard {
                        id: row1
                        objectName: "commandRow1"
                        anchors.fill: parent
                        flat: false
                        elevated: true
                        elevation: 1
                        bordered: true

                        NovaCardSection {
                            width: row1.width
                            height: row1.height
                            padding: NovaTheme.spacingM

                            ColumnLayout {
                                width: parent.width
                                height: parent.height
                                spacing: NovaTheme.spacingM

                                // 工序头部：标题 + 副题 + 状态胶囊（原右侧竖排状态条退场）
                                RowLayout {
                                    Layout.fillWidth: true
                                    Layout.preferredHeight: 38
                                    spacing: NovaTheme.spacingS
                                    NovaIcon {
                                        icon: iconPath("directive")
                                        size: 22
                                        color: NovaTheme.primary
                                        monochrome: false
                                        a11yLabel: "编书工序图标"
                                    }
                                    Text {
                                        text: "① 编书 · 编书指挥中心"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontL
                                        font.weight: Font.DemiBold
                                        color: NovaTheme.textColor
                                    }
                                    Text {
                                        Layout.fillWidth: true
                                        Layout.leftMargin: NovaTheme.spacingM
                                        text: "填写书名 / 目标字数 / 著者 / 卷篇结构 / 要求描述，下达指令单"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontXS
                                        color: NovaTheme.textMuted
                                        elide: Text.ElideRight
                                    }
                                    NovaChip {
                                        id: draftChip
                                        objectName: "commandDraftChip"
                                        text: "待下达"
                                        tint: NovaTheme.primary
                                        filled: false
                                        outlined: true
                                        a11yLabel: "编书状态"
                                    }
                                }
                                Rectangle {
                                    Layout.fillWidth: true
                                    Layout.preferredHeight: 1
                                    color: NovaTheme.outline
                                }

                                NovaSplitter {
                                    id: draftSplit
                                    objectName: "commandDraftSplit"
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                    horizontal: true                 // 竖直分隔条：左操作 | 右报表
                                    unit: "percent"
                                    modelValue: root.draftSplitPct
                                    limits: [280, 0]
                                    separatorAriaLabel: "编书表单与指令单报表分隔条"
                                    a11yLabel: "编书分栏"
                                    onUpdateModelValue: function(v) { root.draftSplitPct = v }

                                    before: Item {
                                        anchors.fill: parent
                                        ColumnLayout {
                                            anchors.fill: parent
                                            spacing: NovaTheme.spacingS

                                            // 表单网格（CSA 17:47）：改用库组件 NovaRow + NovaCol
                                            // 12 栅格（对标 Quasar Flex Grid 的 row / col / gutter），
                                            // 两列各 cols:6 + gutter:6 作列间距（gutter 是四周内边距，
                                            // 故行高 64 = 输入区 52 + 上下各 6，面板全高后放大一级）；第三行 cols:12 整行。
                                            // 5 个 NovaInput 统一 stackLabel:true（NovaField 已有属性，
                                            // label 恒浮起），消除「著者有值浮起 / 其余空值居中」的
                                            // 高低不平 —— 框高 implicitHeight 全部一致、基线对齐。
                                            NovaRow {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 64
                                                spacing: 0
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fTitle
                                                        objectName: "directiveTitle"
                                                        anchors.fill: parent
                                                        a11yLabel: "书名"
                                                        label: "书名（必填）"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        modelValue: ""
                                                    }
                                                }
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fWords
                                                        anchors.fill: parent
                                                        a11yLabel: "目标字数"
                                                        label: "目标字数（汉字）/页数"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        type: "int"
                                                        modelValue: ""
                                                    }
                                                }
                                            }
                                            NovaRow {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 64
                                                spacing: 0
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fAuthor
                                                        anchors.fill: parent
                                                        a11yLabel: "著者"
                                                        label: "著者"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        modelValue: "小诺（Nova）"
                                                    }
                                                }
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fShape
                                                        anchors.fill: parent
                                                        a11yLabel: "卷篇结构"
                                                        label: "卷 / 篇结构"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        modelValue: ""
                                                    }
                                                }
                                            }
                                            NovaRow {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 64
                                                spacing: 0
                                                NovaCol {
                                                    cols: 12; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fDesc
                                                        anchors.fill: parent
                                                        a11yLabel: "要求描述"
                                                        label: "要求描述（准确 · 正确 · 极致）"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        type: "textarea"
                                                        modelValue: ""
                                                    }
                                                }
                                            }
                                            // 面板全高后，表单与按钮之间的留白改「工序速览」卡
                                            //（与右侧 draftMd 同源，零编造），消除大片空白观感。
                                            NovaCard {
                                                id: hintCard
                                                objectName: "commandFormHint"
                                                Layout.fillWidth: true
                                                Layout.fillHeight: true
                                                flat: true
                                                elevated: false
                                                bordered: true

                                                NovaCardSection {
                                                    width: hintCard.width
                                                    height: hintCard.height
                                                    padding: NovaTheme.spacingM
                                                    ColumnLayout {
                                                        width: parent.width
                                                        height: parent.height
                                                        spacing: NovaTheme.spacingS
                                                        Text {
                                                            text: "工序速览"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontM
                                                            font.weight: Font.DemiBold
                                                            color: NovaTheme.textColor
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "① 编书 · 指令单经 NovaDialog 二次确认后落盘"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontS
                                                            color: NovaTheme.textColor
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "② 校书 · md_checker 巡架 + 编书进度台账"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontS
                                                            color: NovaTheme.textColor
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "③ 出书 · 合订本二次确认，只写本地生成物"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontS
                                                            color: NovaTheme.textColor
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Rectangle {
                                                            Layout.fillWidth: true
                                                            Layout.preferredHeight: 1
                                                            color: NovaTheme.outline
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "边界：订单不写 books/、不计入汉字账本；"
                                                                  + "commit / push / tag / PyPI / 站点全部归 CSA。"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontXS
                                                            color: NovaTheme.textMuted
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Item { Layout.fillHeight: true }
                                                    }
                                                }
                                            }

                                            // CSA 16:12：封皮首创勾选框并入「下达编书指令 / 重置」同一行。
                                            // NovaCheckbox 只发信号不自写（坑位 22），由宿主写回 root.coverFirst；
                                            // modelValue 绑定 root.coverFirst，resetForm 一并复位。
                                            RowLayout {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 40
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
                                    }
                                    after: Item {
                                        anchors.fill: parent
                                        NovaCard {
                                            id: report1
                                            objectName: "commandDraftReport"
                                            anchors.fill: parent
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
                    }
}
