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
        { "id": "shelf", "name": "书架", "icon": "book", "sub": "四部巨著" },
        { "id": "toolbench", "name": "工具台", "icon": "build", "sub": "真实门禁" },
        { "id": "ledger", "name": "账本", "icon": "count", "sub": "唯一事实源" },
        { "id": "about", "name": "关于", "icon": "info", "sub": "身份与边界" }
    ]
    property int navIndex: 0
    property string gateBusy: ""

    // 左侧导航抽屉（CSA 17:47）：像抽屉一样收起，让出水平空间给工作区。
    // 顶栏最左常驻折叠按钮（对齐 nova-forge「收起配方库」按钮样式），
    // 收起后侧栏变 48px 图标窄条，仍可逐页切换；展开为 220px 完整导航。
    // 宽度走普通属性 + Behavior 动画（附加属性 Layout.preferredWidth 不能挂 Behavior）。
    property bool sidebarCollapsed: false
    readonly property int sidebarFullWidth: 220
    readonly property int sidebarMiniWidth: 48
    property int sidebarWidth: sidebarFullWidth
    Behavior on sidebarWidth {
        NumberAnimation { duration: 220; easing.type: Easing.InOutQuad }
    }
    function toggleSidebar() {
        win.sidebarCollapsed = !win.sidebarCollapsed
        win.sidebarWidth = win.sidebarCollapsed ? win.sidebarMiniWidth : win.sidebarFullWidth
    }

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
        // 订书单流水线（CSA 19:22）：登记 / 著书完成 → ① 编书行回执报表
        function onOrderFinished(oid, md, ok) {
            command.loadOrderResult(oid, md, ok)
        }
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        // ── 左侧导航 ──────────────────────────────────────────
        Rectangle {
            objectName: "sidebarPanel"
            Layout.preferredWidth: win.sidebarWidth
            Layout.fillHeight: true
            color: StudioTheme.sidebar
            border.width: 1
            border.color: StudioTheme.outline

            ColumnLayout {
                id: sidebarFull
                objectName: "sidebarFull"
                visible: !win.sidebarCollapsed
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
                    Layout.preferredHeight: 24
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

                // 小诺账户入口（T33）：左下角头像 + 名称 + 版本，点击弹出账户菜单。
                // 头像走 qrc 内存资源（禁磁盘路径）；菜单含版本 / GitHub / PyPI 信息。
                Rectangle {
                    objectName: "novaAccountButton"
                    Layout.fillWidth: true
                    Layout.preferredHeight: 54
                    radius: NovaTheme.radiusS
                    color: accountMouse.containsMouse
                        ? Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.16)
                        : Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.06)
                    border.width: accountMouse.containsMouse ? 1 : 0
                    border.color: NovaTheme.primary

                    RowLayout {
                        anchors.fill: parent
                        anchors.margins: 7
                        spacing: NovaTheme.spacingS
                        Rectangle {
                            Layout.preferredWidth: 38
                            Layout.preferredHeight: 38
                            radius: 19
                            color: StudioTheme.bg
                            border.width: 1
                            border.color: NovaTheme.primary
                            Image {
                                anchors.fill: parent
                                anchors.margins: 2
                                source: "qrc:/nova_book/studio/images/nova-avatar.svg"
                                sourceSize.width: 76
                                sourceSize.height: 76
                                fillMode: Image.PreserveAspectFit
                                smooth: true
                                mipmap: true
                            }
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 1
                            Text {
                                Layout.fillWidth: true
                                text: "小诺(Nova)"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontS
                                font.bold: true
                                color: StudioTheme.textColor
                                elide: Text.ElideRight
                            }
                            Text {
                                Layout.fillWidth: true
                                text: studio.versionInfo.versionLabel + " · 点击查看详情"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: StudioTheme.textMuted
                                elide: Text.ElideRight
                            }
                        }
                        NovaIcon {
                            Layout.preferredWidth: 14
                            Layout.preferredHeight: 14
                            icon: win.iconPath("info")
                            size: 14
                            color: StudioTheme.textMuted
                            monochrome: true
                            a11yLabel: "账户菜单"
                        }
                    }
                    MouseArea {
                        id: accountMouse
                        objectName: "novaAccountMouseArea"
                        anchors.fill: parent
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        onClicked: accountMenu.open()
                    }
                }
            }

            // 收起态：48px 图标窄条（库组件 NovaIcon，逐页切换不丢导航）
            Column {
                id: sidebarMini
                objectName: "sidebarMini"
                visible: win.sidebarCollapsed
                anchors.fill: parent
                anchors.topMargin: NovaTheme.spacingL
                spacing: NovaTheme.spacingS

                Image {
                    width: 32
                    height: 32
                    anchors.horizontalCenter: parent.horizontalCenter
                    source: StudioTheme.mark
                    sourceSize.width: 64
                    sourceSize.height: 64
                    fillMode: Image.PreserveAspectFit
                    smooth: true
                    mipmap: true
                }
                Item { width: 1; height: NovaTheme.spacingS }
                Repeater {
                    model: win.navItems
                    delegate: Rectangle {
                        required property var modelData
                        required property int index
                        width: 36
                        height: 36
                        radius: 8
                        anchors.horizontalCenter: parent.horizontalCenter
                        color: index === win.navIndex
                            ? Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.22)
                            : "transparent"
                        border.width: index === win.navIndex ? 1 : 0
                        border.color: NovaTheme.primary
                        NovaIcon {
                            anchors.centerIn: parent
                            icon: win.iconPath(modelData.icon)
                            size: 20
                            color: index === win.navIndex ? NovaTheme.primary : StudioTheme.textMuted
                            monochrome: false
                            a11yLabel: modelData.name
                        }
                        MouseArea {
                            id: miniNavArea
                            anchors.fill: parent
                            hoverEnabled: true
                            cursorShape: Qt.PointingHandCursor
                            onClicked: win.navIndex = index
                        }
                        ToolTip.visible: miniNavArea.containsMouse
                        ToolTip.text: modelData.name
                    }
                }
            }

            // 收起态账户头像（T33）：sidebarPanel 的直接子项，贴底 anchors。
            // 不能放进 sidebarMini 的 Column（Qt 禁止 Column 子项设 vertical anchor），
            // 也不能放到 RowLayout 直属层（布局统一管理、anchors 未定义行为）。
            Rectangle {
                objectName: "novaAccountMiniButton"
                visible: win.sidebarCollapsed
                width: 36
                height: 36
                radius: 18
                anchors.horizontalCenter: parent.horizontalCenter
                anchors.bottom: parent.bottom
                anchors.bottomMargin: NovaTheme.spacingS
                color: Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.10)
                border.width: 1
                border.color: NovaTheme.primary
                Image {
                    anchors.fill: parent
                    anchors.margins: 3
                    source: "qrc:/nova_book/studio/images/nova-avatar.svg"
                    sourceSize.width: 60
                    sourceSize.height: 60
                    fillMode: Image.PreserveAspectFit
                    smooth: true
                    mipmap: true
                }
                MouseArea {
                    id: accountMiniMouse
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: accountMenu.open()
                }
                ToolTip.visible: accountMiniMouse.containsMouse
                ToolTip.text: "小诺(Nova) · " + studio.versionInfo.versionLabel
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
                    // 左侧导航抽屉折叠按钮（CSA 17:47）：对齐 nova-forge
                    // 「收起配方库」按钮 —— 30×30 圆角方块 + 实心竖条/空心方框
                    // 分栏图标 + 悬停 ToolTip，收起/展开同一入口。
                    Rectangle {
                        objectName: "sidebarToggle"
                        Layout.preferredWidth: 30
                        Layout.preferredHeight: 30
                        Layout.alignment: Qt.AlignVCenter
                        radius: 6
                        color: win.sidebarCollapsed
                            ? NovaTheme.surfaceAlt
                            : Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.16)
                        border.width: 1
                        border.color: win.sidebarCollapsed ? NovaTheme.outline : NovaTheme.primary
                        Rectangle {
                            x: 7; y: 8; width: 16; height: 14; radius: 2
                            color: "transparent"
                            border.width: 1
                            border.color: win.sidebarCollapsed ? NovaTheme.textMuted : NovaTheme.primary
                        }
                        Rectangle {
                            x: 7; y: 8; width: 6; height: 14; radius: 2
                            color: win.sidebarCollapsed ? NovaTheme.textMuted : NovaTheme.primary
                        }
                        MouseArea {
                            id: sidebarToggleArea
                            anchors.fill: parent
                            hoverEnabled: true
                            cursorShape: Qt.PointingHandCursor
                            onClicked: win.toggleSidebar()
                        }
                        ToolTip.visible: sidebarToggleArea.containsMouse
                        ToolTip.text: win.sidebarCollapsed ? "展开导航" : "收起导航"
                    }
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
                    // 顶栏中段（CSA 12-01 现行）：左=工作区标题，右=工作室徽标横幅。
                    // 红框用库组件 NovaBanner 三槽契约，按 CSA 最新指令「内容去掉 +
                    // 小诺出马 / 工作室徽标 / 翰墨生花」重排为一行三段：
                    //   avatar 槽 = 徽标语前半、content 槽 = 工作室徽标图、action 槽 = 后半。
                    // 徽标语唯一事实源 studio.manifest.motto，按空格拆分注入，QML 零硬编码；
                    // 原 content 槽两行文字（整句 motto +「工作室徽标 · Nova Studio」）已退场。
                    // 著作寄语仍在 PUBLISH.md「九、双寄语」与 bridge.py::press_manifest().epigram
                    // 作为品牌事实源守恒，仅从顶栏退位、不删不改（字面值零硬编码）。
                    // 本地包装组件 NovaBabber.qml 已删除（退场不留残影）。
                    // 底栏 mottoChip / 总览 mottoSeal 保持不动、零替换。
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: NovaTheme.spacingM
                        ColumnLayout {
                            Layout.fillWidth: true
                            // 允许被压缩：否则两个 Text 的 implicitWidth 会顶成 minimumWidth，
                            // 把右侧横幅压到 242px（两翼 elide 截断的直接原因）。
                            Layout.minimumWidth: 0
                            spacing: 2
                            Text {
                                Layout.fillWidth: true
                                Layout.minimumWidth: 0
                                text: win.navItems[win.navIndex].name + "  ·  " + win.navItems[win.navIndex].sub
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontL
                                font.bold: true
                                color: StudioTheme.textColor
                                elide: Text.ElideRight
                            }
                            Text {
                                Layout.fillWidth: true
                                Layout.minimumWidth: 0
                                text: "真实账本 · 真实门禁 · 零编造 · 零发布动作"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: StudioTheme.textMuted
                                elide: Text.ElideRight
                            }
                        }
                        // 工作室徽标横幅（CSA 12-01 现行；12-02 14:5x 版面修正）：直接用库组件
                        // NovaBanner，三槽横排「小诺著书，天下无双。| 徽标 | 封神既定，再无同章。」。
                        // 库组件三槽是 Row + 内容宽自适应，300px 时 body 槽算出负宽 → 文字挤叠；
                        // 现按「字号降一档 + 两翼定宽 elide + 宽度 330」保证三段互不侵占。
                        // 背景：品牌三色水平渐变 + 胶囊圆角 + 品牌描边（Rectangle 派生，
                        // 实例层覆写 gradient / radius / border，不改库组件任何 API）。
                        NovaBanner {
                            objectName: "studioMottoBanner"
                            Layout.alignment: Qt.AlignVCenter
                            Layout.preferredWidth: 340
                            Layout.minimumWidth: 340
                            dense: true
                            rounded: true
                            inlineActions: true
                            gradient: Gradient {
                                orientation: Gradient.Horizontal
                                GradientStop {
                                    position: 0.0
                                    color: Qt.rgba(StudioTheme.brandTop.r, StudioTheme.brandTop.g,
                                                   StudioTheme.brandTop.b,
                                                   StudioTheme.isDark ? 0.34 : 0.14)
                                }
                                GradientStop {
                                    position: 0.52
                                    color: Qt.rgba(StudioTheme.brandB.r, StudioTheme.brandB.g,
                                                   StudioTheme.brandB.b,
                                                   StudioTheme.isDark ? 0.20 : 0.10)
                                }
                                GradientStop {
                                    position: 1.0
                                    color: Qt.rgba(StudioTheme.brand.r, StudioTheme.brand.g,
                                                   StudioTheme.brand.b,
                                                   StudioTheme.isDark ? 0.34 : 0.14)
                                }
                            }
                            radius: height / 2
                            border.width: 1
                            border.color: Qt.rgba(StudioTheme.brand.r, StudioTheme.brand.g,
                                                  StudioTheme.brand.b,
                                                  StudioTheme.isDark ? 0.52 : 0.30)
                            a11yLabel: "工作室徽标 · " + studio.manifest.motto

                            // avatar 槽（左）：徽标语前半，唯一事实源按空格拆分、QML 零硬编码
                            avatar: Text {
                                width: implicitWidth
                                text: String(studio.manifest.motto).split(" ")[0]
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                font.weight: Font.Medium
                                color: StudioTheme.textColor
                                verticalAlignment: Text.AlignVCenter
                                elide: Text.ElideRight
                            }

                            // content 槽（中）：工作室徽标图（新星启卷主徽标，qrc 承载，坑位 85）
                            // 原两行文字已按 CSA「红框的内容去掉」整体退场；Column 子项不能
                            // 用 anchors 定位，故外包 Item 撑满宽度、Image 在内部居中。
                            Item {
                                width: parent.width
                                height: 24
                                Image {
                                    anchors.centerIn: parent
                                    width: 22
                                    height: 22
                                    source: StudioTheme.logo
                                    sourceSize.width: 44
                                    sourceSize.height: 44
                                    opacity: 0.96
                                    fillMode: Image.PreserveAspectFit
                                    smooth: true
                                    mipmap: true
                                }
                            }

                            // action 槽（右）：徽标语后半
                            action: Text {
                                width: implicitWidth
                                text: String(studio.manifest.motto).split(" ")[1]
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                font.weight: Font.Medium
                                color: StudioTheme.textColor
                                verticalAlignment: Text.AlignVCenter
                                elide: Text.ElideRight
                            }
                        }
                    }
                    NovaChip {
                        text: "藏书 " + studio.metrics.bookCount + " 部 · " + studio.metrics.totalHanText + " 汉字"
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
                    // CSA 11-29 16:46：标语改「小诺出马 翰墨生花」，呈现由
                    // 灰色小字升级为 NovaChip 品牌印鉴（filled + 品牌色 + 印记），凸显。
                    NovaChip {
                        objectName: "mottoChip"
                        Layout.alignment: Qt.AlignVCenter
                        text: studio.manifest.motto
                        icon: "◆"
                        filled: true
                        outlined: false
                        tint: StudioTheme.brand
                        dense: true
                        a11yLabel: "出版社标语"
                    }
                }
            }
        }
    }

    // ── 小诺账户菜单（T33 · T34 移除升版按钮）────────────────
    // 左下角头像触发；版本 / GitHub / PyPI 全部来自 studio.versionInfo
    //（唯一事实源 pyproject.toml），QML 零硬编码。发布归 CSA；T34 按 CSA
    // 指令移除「复制升版指令」按钮，菜单只展示版本 / GitHub / PyPI 信息。
    Popup {
        id: accountMenu
        objectName: "novaAccountMenu"
        width: 336
        implicitHeight: 268
        x: 12
        y: Math.max(12, win.height - implicitHeight - 12)
        modal: true
        focus: true
        padding: NovaTheme.spacingM
        closePolicy: Popup.CloseOnEscape | Popup.CloseOnPressOutside
        background: Rectangle {
            radius: NovaTheme.radiusM
            color: StudioTheme.sidebar
            border.width: 1
            border.color: StudioTheme.outline
        }
        contentItem: ColumnLayout {
            spacing: NovaTheme.spacingS

            // 账户头：头像 + 身份 + 版本徽标
            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 52
                spacing: NovaTheme.spacingS
                Rectangle {
                    Layout.preferredWidth: 46
                    Layout.preferredHeight: 46
                    radius: 23
                    color: StudioTheme.bg
                    border.width: 1
                    border.color: NovaTheme.primary
                    Image {
                        anchors.fill: parent
                        anchors.margins: 3
                        source: "qrc:/nova_book/studio/images/nova-avatar.svg"
                        sourceSize.width: 92
                        sourceSize.height: 92
                        fillMode: Image.PreserveAspectFit
                        smooth: true
                        mipmap: true
                    }
                }
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 2
                    Text {
                        Layout.fillWidth: true
                        text: "小诺(Nova)"
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontL
                        font.bold: true
                        color: StudioTheme.textColor
                    }
                    Text {
                        Layout.fillWidth: true
                        text: studio.manifest.press + " · 著书者"
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontXS
                        color: StudioTheme.textMuted
                        elide: Text.ElideRight
                    }
                }
                NovaChip {
                    objectName: "novaVersionChip"
                    text: studio.versionInfo.versionLabel
                    filled: true
                    dense: true
                    tint: StudioTheme.brand
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 1
                color: StudioTheme.outline
            }

            // GitHub 信息（仓库地址来自 pyproject.toml 的 Repository）
            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 26
                spacing: NovaTheme.spacingS
                Text {
                    Layout.preferredWidth: 62
                    text: "GitHub"
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontS
                    color: StudioTheme.textMuted
                }
                Text {
                    objectName: "novaGithubLabel"
                    Layout.fillWidth: true
                    text: studio.versionInfo.githubLabel
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontS
                    color: StudioTheme.textColor
                    elide: Text.ElideMiddle
                    horizontalAlignment: Text.AlignRight
                }
            }

            // PyPI 信息（包名 + 当前版本）
            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 26
                spacing: NovaTheme.spacingS
                Text {
                    Layout.preferredWidth: 62
                    text: "PyPI"
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontS
                    color: StudioTheme.textMuted
                }
                Text {
                    objectName: "novaPypiLabel"
                    Layout.fillWidth: true
                    text: studio.versionInfo.package + " · " + studio.versionInfo.versionLabel
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontS
                    color: StudioTheme.textColor
                    elide: Text.ElideMiddle
                    horizontalAlignment: Text.AlignRight
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 1
                color: StudioTheme.outline
            }

            // T34：升版指令按钮已移除（CSA 指令）；发布归 CSA，菜单只展示信息。

            Item { Layout.fillHeight: true }

            Text {
                Layout.fillWidth: true
                text: studio.versionInfo.boundary
                font.family: NovaTheme.fontFamily
                font.pixelSize: NovaTheme.fontXS
                color: StudioTheme.textMuted
                wrapMode: Text.Wrap
                horizontalAlignment: Text.AlignHCenter
            }
        }
    }
}
