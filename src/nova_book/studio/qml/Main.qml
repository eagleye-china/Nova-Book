// src/nova_book/studio/qml/Main.qml
// 小诺工作室（Nova Studio）—— 出版社桌面操作台主窗口。
// 六个工作区：指挥中心（默认首页）/ 总览 / 书架 / 工具台 / 账本 / 关于。
// navItems 顺序 = StackLayout children 顺序，错序会串页。
// studio（StudioFacade）由 main.py 经 setContextProperty 注入，qmllint 静态不可见。
// 单窗口 + StackLayout 逐页切换；不用重叠锚点、不绑自身 visible（规避真机叠加残影）。
// 主题：工作室专属暗色（StudioTheme，默认 isDark=true）+ NovaTheme 库组件暗色同步。
// 徽标 / 图标：qrc:/nova_book/studio/icons/*（resources_rc.py 注册）。
// qmllint disable unqualified
pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import Nova.Services
import Nova.Controls
import "."

ApplicationWindow {
    id: win
    width: 1360
    height: 860
    minimumWidth: 1080
    minimumHeight: 700
    visible: true
    title: "小诺工作室 · Nova Studio —— 小诺（Nova）AI 出版社"
    color: StudioTheme.bg

    // 默认暗色：NovaTheme 管库组件，StudioTheme 管工作室框架，两者同源同步。
    Component.onCompleted: {
        NovaTheme.setDark(true)
        StudioTheme.setDark(true)
        NovaScreen.source = win
    }

    // 指挥中心是工作室的主要工作，登堂入室、开门见山 → 导航首位且为默认页。
    // 注意：navItems 顺序必须与下方 StackLayout 的 children 顺序严格一致
    //（currentIndex 直接映射 navIndex，错序会串页）。
    readonly property var navItems: [
        { "id": "command", "name": "指挥中心", "icon": "command", "sub": "编 · 校 · 出" },
        { "id": "overview", "name": "总览", "icon": "dashboard", "sub": "出版社全貌" },
        { "id": "shelf", "name": "书架", "icon": "book", "sub": "三部巨著" },
        { "id": "toolbench", "name": "工具台", "icon": "build", "sub": "真实门禁" },
        { "id": "ledger", "name": "账本", "icon": "count", "sub": "唯一事实源" },
        { "id": "about", "name": "关于", "icon": "info", "sub": "身份与边界" }
    ]
    property int navIndex: 0
    property string gateBusy: ""

    // 图标唯一法源：全部走库组件 NovaIcon 的 SVG path 通道（零网络、零新增资源、
    // 不经 Image/MultiEffect，规避坑位 49）。语义名 → 24×24 path 数据。
    // 这是「咱们自己优先使用 pyside-nova 库组件」约定的落地：图标不自绘、不引 CDN。
    readonly property var iconPaths: ({
        "dashboard": "M3 3h8v8H3z&&M13 3h8v5h-8z&&M13 10h8v11h-8z&&M3 13h8v8H3z|0 0 24 24",
        "book":      "M4 4h7v16H4z&&M13 4h7v16h-7z|0 0 24 24",
        "build":     "M3 4h18v4H3z&&M6 8h12v12H6z&&M9 12h6v2H9z|0 0 24 24",
        "count":     "M5 3h14v18H5z&&M8 7h8v2H8z&&M8 11h8v2H8z&&M8 15h5v2H8z|0 0 24 24",
        "info":      "M4 3h16v18H4z&&M11 7h2v2h-2z&&M11 11h2v7h-2z|0 0 24 24",
        "target":    "M3 3h18v18H3z&&M7 7h10v10H7z&&M11 11h2v2h-2z|0 0 24 24",
        "scan":      "M3 3h7v2H5v5H3z&&M14 3h7v7h-2V5h-5z&&M3 14h2v5h5v2H3z&&M19 14h2v7h-7v-2h5z&&M3 11h18v2H3z|0 0 24 24",
        "formula":   "M5 4h14v3H5z&&M5 9h9v2H5z&&M5 13h9v2H5z&&M5 17h14v3H5z&&M16 9h3v6h-3z|0 0 24 24",
        "theme":     "M12 2h10v20H12z&&M2 7h8v10H2z|0 0 24 24",
        "command":   "M4 3h16v4H4z&&M4 9h7v12H4z&&M13 9h7v5h-7z&&M13 16h7v5h-7z|0 0 24 24",
        "directive": "M5 2h11l4 4v16H5z&&M8 8h8v2H8z&&M8 12h8v2H8z&&M8 16h5v2H8z|0 0 24 24",
        "facility":  "M3 20h18v2H3z&&M5 9h4v11H5z&&M10 4h4v16h-4z&&M15 12h4v8h-4z|0 0 24 24"
    })
    function iconPath(name) {
        return win.iconPaths[name] !== undefined ? win.iconPaths[name] : win.iconPaths["info"]
    }

    function toggleTheme() {
        var d = !NovaTheme.isDark
        NovaTheme.setDark(d)
        StudioTheme.setDark(d)
        studio.setDark(d)      // 系统标题栏同步（坑位 86，QML 改不到非客户区）
    }

    Connections {
        target: studio
        function onGateStarted(gateId) { win.gateBusy = gateId }
        function onGateFinished(gateId, md, ok) {
            win.gateBusy = ""
            toolbench.loadResult(gateId, md, ok)
            command.loadResult(gateId, md, ok)
        }
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        // ── 左侧导航 ──────────────────────────────────────────
        Rectangle {
            Layout.preferredWidth: 220
            Layout.fillHeight: true
            color: StudioTheme.sidebar
            border.width: 1
            border.color: StudioTheme.outline

            ColumnLayout {
                anchors.fill: parent
                anchors.topMargin: NovaTheme.spacingL
                anchors.bottomMargin: NovaTheme.spacingM
                anchors.leftMargin: NovaTheme.spacingM
                anchors.rightMargin: NovaTheme.spacingM
                spacing: NovaTheme.spacingS

                // 社徽区：专属渐变 + qrc 徽标（新星启卷）
                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 96
                    radius: NovaTheme.radiusM
                    gradient: Gradient {
                        orientation: Gradient.Horizontal
                        GradientStop { position: 0.0; color: StudioTheme.brandTop }
                        GradientStop { position: 1.0; color: StudioTheme.brandBottom }
                    }
                    RowLayout {
                        anchors.fill: parent
                        anchors.margins: NovaTheme.spacingM
                        spacing: NovaTheme.spacingS
                        Image {
                            Layout.preferredWidth: 56
                            Layout.preferredHeight: 56
                            Layout.alignment: Qt.AlignVCenter
                            source: StudioTheme.logo
                            sourceSize.width: 112
                            sourceSize.height: 112
                            fillMode: Image.PreserveAspectFit
                            smooth: true
                            mipmap: true
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 2
                            Text {
                                Layout.fillWidth: true
                                text: "NOVA STUDIO"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontS
                                font.bold: true
                                color: "#FFFFFF"
                                elide: Text.ElideRight
                            }
                            Text {
                                Layout.fillWidth: true
                                text: "AI 出版社 · 著书者小诺"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: "#FFFFFF"
                                opacity: 0.92
                                elide: Text.ElideRight
                            }
                            Text {
                                Layout.fillWidth: true
                                text: "专属暗色 · 默认"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: "#FFFFFF"
                                opacity: 0.76
                            }
                        }
                    }
                }

                Item { Layout.preferredHeight: NovaTheme.spacingS }

                Repeater {
                    model: win.navItems
                    delegate: NovaBtn {
                        required property var modelData
                        required property int index
                        Layout.fillWidth: true
                        Layout.preferredHeight: 46
                        text: modelData.name + "   ·   " + modelData.sub
                        variant: index === win.navIndex ? "filled" : "flat"
                        size: "sm"
                        onClicked: win.navIndex = index
                    }
                }

                Item { Layout.fillHeight: true }

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 1
                    color: StudioTheme.outline
                }
                RowLayout {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 34
                    spacing: NovaTheme.spacingS
                    Text {
                        Layout.fillWidth: true
                        text: "账本 " + (studio.ledgerReady ? "就绪" : "缺失")
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontXS
                        color: StudioTheme.textMuted
                    }
                    // 主题切换已迁入顶栏右上角（跨窗口约定）；此处只留指针提示。
                    Text {
                        text: "主题 · 右上角"
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontXS
                        color: StudioTheme.textMuted
                    }
                }
            }
        }

        // ── 右侧工作区 ────────────────────────────────────────
        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 0

            // 顶栏（专属暗色表面 + 星芒徽记）
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 68
                color: StudioTheme.topbar
                border.width: 1
                border.color: StudioTheme.outline
                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: NovaTheme.spacingL
                    anchors.rightMargin: NovaTheme.spacingL
                    spacing: NovaTheme.spacingM
                    Image {
                        Layout.preferredWidth: 34
                        Layout.preferredHeight: 34
                        Layout.alignment: Qt.AlignVCenter
                        source: StudioTheme.mark
                        sourceSize.width: 68
                        sourceSize.height: 68
                        fillMode: Image.PreserveAspectFit
                        smooth: true
                        mipmap: true
                    }
                    // 当前工作区图标：库组件 NovaIcon（path 通道，跟随主题色）
                    NovaIcon {
                        Layout.preferredWidth: 26
                        Layout.preferredHeight: 26
                        Layout.alignment: Qt.AlignVCenter
                        icon: win.iconPath(win.navItems[win.navIndex].icon)
                        size: 26
                        color: StudioTheme.brand
                        monochrome: false
                        a11yLabel: "当前工作区"
                    }
                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 2
                        Text {
                            Layout.fillWidth: true
                            text: win.navItems[win.navIndex].name + "  ·  " + win.navItems[win.navIndex].sub
                            font.family: NovaTheme.fontFamily
                            font.pixelSize: NovaTheme.fontL
                            font.bold: true
                            color: StudioTheme.textColor
                        }
                        Text {
                            Layout.fillWidth: true
                            text: "真实账本 · 真实门禁 · 零编造 · 零发布动作（发布归 CSA）"
                            font.family: NovaTheme.fontFamily
                            font.pixelSize: NovaTheme.fontXS
                            color: StudioTheme.textMuted
                        }
                    }
                    NovaChip {
                        text: "三书 " + studio.metrics.bookCount + " 部 · " + studio.metrics.totalHan.toLocaleString() + " 汉字"
                        outlined: true
                        dense: true
                        tint: StudioTheme.brand
                    }
                    NovaChip {
                        text: "达标 " + studio.metrics.reached + "/" + studio.metrics.bookCount
                        filled: true
                        dense: true
                        tint: NovaTheme.positive
                    }
                    // 主题切换：跨窗口约定 —— 每个窗口右上角常驻（11-29 拍板）。
                    // 从左下角迁入顶栏最右；objectName 供自检机检定位。
                    NovaIcon {
                        objectName: "themeToggleIcon"
                        Layout.preferredWidth: 18
                        Layout.preferredHeight: 18
                        Layout.alignment: Qt.AlignVCenter
                        icon: win.iconPath("theme")
                        size: 18
                        color: StudioTheme.brand
                        monochrome: false
                        a11yLabel: "主题切换"
                    }
                    NovaBtn {
                        objectName: "themeToggle"
                        text: NovaTheme.isDark ? "亮色" : "暗色"
                        variant: "outlined"
                        size: "sm"
                        tint: StudioTheme.brand
                        onClicked: win.toggleTheme()
                    }
                }
            }

            // 页面栈：单一 StackLayout，逐页切换，无重叠
            StackLayout {
                id: pages
                Layout.fillWidth: true
                Layout.fillHeight: true
                currentIndex: win.navIndex

                CommandPage { id: command }
                OverviewPage { id: overview }
                ShelfPage { id: shelf }
                ToolbenchPage { id: toolbench }
                LedgerPage { id: ledger }
                AboutPage { id: about }
            }

            // 底栏
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 34
                color: StudioTheme.footer
                border.width: 1
                border.color: StudioTheme.outline
                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: NovaTheme.spacingL
                    anchors.rightMargin: NovaTheme.spacingL
                    Text {
                        Layout.fillWidth: true
                        text: win.gateBusy !== ""
                              ? "正在运行门禁：" + win.gateBusy + " …"
                              : "Dogfooding · 用自己的组件 · 能用→好用(hǎo)→喜欢用(hào) · C 天花板 · 发布归 CSA"
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontXS
                        color: win.gateBusy !== "" ? NovaTheme.warningText : StudioTheme.textMuted
                    }
                    Text {
                        text: "小诺一出马，天下无敌"
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontXS
                        color: StudioTheme.brand
                    }
                }
            }
        }
    }
}
