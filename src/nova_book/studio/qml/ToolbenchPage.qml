// studio/qml/ToolbenchPage.qml
// 工具台：真实运行只读门禁（wordcount / md_checker / build_anthology / 公式库），
// 结果以 NovaCard + NovaMarkdown 呈现（复用 build_book_viewer 的实证链路）。
// qmllint disable unqualified
pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import Nova.Services
import Nova.Controls

Item {
    id: root
    clip: true

    property string resultMd: "# 工具台\n\n> 选择左侧门禁，工作室将真实运行对应脚本并把 stdout 转译为 Markdown。\n\n## 可用门禁\n\n"
    property string activeGate: ""

    Component.onCompleted: {
        var lines = []
        for (var i = 0; i < studio.tools.length; ++i) {
            var t = studio.tools[i]
            lines.push("- **" + t.name + "**：`" + t.cmd + "`" + (t.available ? "" : "（脚本缺失）"))
        }
        root.resultMd += lines.join("\n") + "\n\n> 所有门禁只读 / 幂等；零 commit / push / tag / PyPI / 站点动作。\n"
    }

    // 芯片三形态互斥：filled 与 outlined 同时为 true 会在亮色下变成
    // 「透明底 + 白字」而隐形（NovaChip color 优先级 outlined > filled）。
    function setChip(txt, c, isFilled) {
        resultChip.text = txt
        resultChip.tint = c
        resultChip.filled = isFilled
        resultChip.outlined = !isFilled
    }

    // 供 Main.qml 的 Connections 回调
    function loadResult(gateId, md, ok) {
        root.activeGate = gateId
        root.resultMd = md
        root.setChip(gateId + (ok ? " · PASS" : " · FAIL"),
                     ok ? NovaTheme.positive : NovaTheme.negative, true)
    }

    RowLayout {
        anchors.fill: parent
        anchors.margins: NovaTheme.spacingL
        spacing: NovaTheme.spacingM

        // 左：门禁清单
        Rectangle {
            Layout.preferredWidth: 300
            Layout.fillHeight: true
            radius: NovaTheme.radiusM
            color: NovaTheme.surface
            border.width: 1
            border.color: NovaTheme.outline

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: NovaTheme.spacingM
                spacing: NovaTheme.spacingS

                Text {
                    Layout.fillWidth: true
                    text: "只读门禁清单"
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontM
                    font.bold: true
                    color: NovaTheme.textColor
                }
                Text {
                    Layout.fillWidth: true
                    text: "点击即真实运行；发布动作不在此列"
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontXS
                    color: NovaTheme.textMuted
                    wrapMode: Text.Wrap
                }

                NovaScrollArea {
                    Layout.fillWidth: true
                    Layout.fillHeight: true

                    ColumnLayout {
                        id: gateList
                        // 左栏固定 300 - ColumnLayout 左右各 spacingM - 滚动条宽度余量
                        width: 300 - NovaTheme.spacingM * 2 - 14
                        spacing: NovaTheme.spacingS

                        Repeater {
                            model: studio.tools
                            delegate: NovaCard {
                                id: gateCard
                                required property var modelData
                                Layout.fillWidth: true
                                Layout.preferredHeight: 196
                                flat: true
                                elevated: false
                                bordered: true

                                NovaCardSection {
                                    width: gateCard.width
                                    height: gateCard.height
                                    padding: NovaTheme.spacingM
                                ColumnLayout {
                                    width: parent.width
                                    height: parent.height
                                    spacing: 4
                                    RowLayout {
                                        Layout.fillWidth: true
                                        // 门禁图标：库组件 NovaIcon（path 通道，离线零依赖）
                                        NovaIcon {
                                            Layout.preferredWidth: 20
                                            Layout.preferredHeight: 20
                                            Layout.alignment: Qt.AlignVCenter
                                            icon: win.iconPath(modelData.icon)
                                            size: 20
                                            color: NovaTheme.primaryText
                                            monochrome: false
                                            a11yLabel: modelData.name
                                        }
                                        Text {
                                            Layout.fillWidth: true
                                            text: modelData.name
                                            font.family: NovaTheme.fontFamily
                                            font.pixelSize: NovaTheme.fontS
                                            font.bold: true
                                            color: NovaTheme.textColor
                                        }
                                        NovaChip {
                                            text: modelData.available ? "就绪" : "缺失"
                                            dense: true
                                            outlined: true
                                            tint: modelData.available ? NovaTheme.positive : NovaTheme.negative
                                        }
                                    }
                                    Text {
                                        Layout.fillWidth: true
                                        text: modelData.desc
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontXS
                                        color: NovaTheme.textMuted
                                        wrapMode: Text.Wrap
                                    }
                                    Text {
                                        Layout.fillWidth: true
                                        text: "$ " + modelData.cmd
                                        font.family: "Consolas"
                                        font.pixelSize: NovaTheme.fontXS
                                        color: NovaTheme.primaryText
                                        elide: Text.ElideRight
                                    }
                                    NovaBtn {
                                        Layout.fillWidth: true
                                        text: "运行门禁"
                                        variant: "filled"
                                        size: "sm"
                                        disable: !modelData.available || win.gateBusy !== ""
                                        onClicked: {
                                            root.activeGate = modelData.id
                                            root.setChip(modelData.id + " · 运行中",
                                                         NovaTheme.warning, true)
                                            studio.runGate(modelData.id)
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

        // 右：结果报表
        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: NovaTheme.spacingS

            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 32
                Text {
                    Layout.fillWidth: true
                    text: "运行输出 · Markdown 报表"
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontM
                    font.bold: true
                    color: NovaTheme.textColor
                }
                NovaChip {
                    id: resultChip
                    text: "待运行"
                    dense: true
                    outlined: true
                    tint: NovaTheme.primary
                }
            }

            NovaCard {
                id: resultCard
                Layout.fillWidth: true
                Layout.fillHeight: true
                flat: false
                elevated: true
                elevation: 2
                bordered: true

                NovaCardSection {
                    width: resultCard.width
                    height: resultCard.height
                    padding: 0

                    Item {
                        width: parent.width
                        height: parent.height
                        clip: true

                        NovaMarkdown {
                            anchors.fill: parent
                            anchors.margins: -12
                            markdown: root.resultMd
                            showToc: false
                            outlined: false
                            openLinksExternally: false
                            a11yLabel: "门禁运行报表"
                        }
                    }
                }
            }
        }
    }
}
