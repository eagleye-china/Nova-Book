// scripts/build_book_viewer/Main.qml
// build_book 控制台报表窗口：NovaCard 作容器 + NovaMarkdown 渲染转译后的 Markdown。
// 控件全部取自 Nova.Controls（库组件优先、零手搓）；颜色取自 NovaTheme 令牌。
// reportMd / reportSource 由 main.py 经 setContextProperty 注入，qmllint 静态不可见。
// qmllint disable unqualified
pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import Nova.Services
import Nova.Controls

ApplicationWindow {
    id: win
    width: 1120
    height: 780
    minimumWidth: 880
    minimumHeight: 600
    visible: true
    title: "build_book 控制台报表 · NovaCard + NovaMarkdown"
    color: NovaTheme.page

    Component.onCompleted: {
        NovaScreen.source = win
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: NovaTheme.spacingL
        spacing: NovaTheme.spacingM

        // ── 顶栏 ──────────────────────────────────────────────
        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 64
            radius: NovaTheme.radiusM
            color: NovaTheme.surface
            border.width: 1
            border.color: NovaTheme.outline

            RowLayout {
                anchors.fill: parent
                anchors.margins: NovaTheme.spacingM
                spacing: NovaTheme.spacingM

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 2
                    Text {
                        Layout.fillWidth: true
                        text: "build_book 控制台输出 · Markdown 报表"
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontL
                        font.bold: true
                        color: NovaTheme.textColor
                    }
                    Text {
                        Layout.fillWidth: true
                        text: "ANSI 色码已转译 · GFM 表格 / 列表 / 标题 · 源：" + reportSource
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontXS
                        color: NovaTheme.textMuted
                        elide: Text.ElideRight
                    }
                }

                NovaChip {
                    text: "Markdown " + reportMd.length + " 字符"
                    outlined: true
                    dense: true
                    tint: NovaTheme.primary
                }
                NovaBtn {
                    text: NovaTheme.isDark ? "切到亮色" : "切到暗色"
                    variant: "flat"
                    size: "sm"
                    onClicked: NovaTheme.toggleDark()
                }
            }
        }

        // ── 主体：NovaCard 容器 + NovaMarkdown 渲染 ───────────
        NovaCard {
            id: card
            Layout.fillWidth: true
            Layout.fillHeight: true
            flat: false
            elevated: true
            elevation: 2
            bordered: true

            // NovaCard.body 是 Column，直接子项禁用 anchors.fill（坑位 81 同型）。
            // 用一个显式尺寸的 Item 作为 Column 子项，再让 NovaMarkdown 锚到它。
            Item {
                id: cardBody
                width: card.width
                height: card.height
                clip: true        // 负 margins 外扩的内容裁在卡片内容区，不越边框

                NovaMarkdown {
                    id: doc
                    // NovaMarkdown 内部表格固定 x:14 / width:parent.width-28（库组件冻结面），
                    // 用负 margins 外扩 14px 抵消，使表格贴齐卡片内容区、左右不留白（真机反馈）。
                    anchors.fill: parent
                    anchors.margins: -12
                    // 一次性注入：reportMd 经 setContextProperty 在建窗前已就位，
                    // 组件 Component.onCompleted 的 _rebuild() 即唯一一次构建。
                    // 严禁 markdown:"" + Qt.callLater 二次赋值——真机 Repeater
                    // 双重 rebuild 会在顶栏与卡片之间留下被压扁的文字残影（已实测）。
                    markdown: reportMd
                    showToc: false
                    outlined: false       // 外层 NovaCard 已提供边框，避免双层
                    openLinksExternally: false
                    a11yLabel: "build_book 构建报表"
                }
            }
        }

        // ── 底栏 ──────────────────────────────────────────────
        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 32
            radius: NovaTheme.radiusS
            color: NovaTheme.surfaceAlt
            border.width: 1
            border.color: NovaTheme.outline
            RowLayout {
                anchors.fill: parent
                anchors.leftMargin: NovaTheme.spacingM
                anchors.rightMargin: NovaTheme.spacingM
                Text {
                    Layout.fillWidth: true
                    text: "卡片 NovaCard · 渲染 NovaMarkdown · 零第三方依赖 · 信息逐条保留"
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontXS
                    color: NovaTheme.textMuted
                    elide: Text.ElideRight
                }
                Text {
                    text: "大纲 " + doc.toc.length + " 条 · 空态 " + (doc.empty ? "是" : "否")
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontXS
                    color: NovaTheme.textMuted
                }
            }
        }
    }
}
