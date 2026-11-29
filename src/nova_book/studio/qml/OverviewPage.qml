// src/nova_book/studio/qml/OverviewPage.qml
// 总览：出版社身份横幅（专属渐变 + qrc 徽标）+ 全局指标 + 三部巨著卡片。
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

    NovaScrollArea {
        anchors.fill: parent

        ColumnLayout {
            id: inner
            width: root.width - NovaTheme.spacingL * 2
            x: NovaTheme.spacingL
            y: NovaTheme.spacingL
            spacing: NovaTheme.spacingM

            // 身份横幅：工作室专属渐变 + 新星启卷徽标
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 116
                radius: NovaTheme.radiusL
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: StudioTheme.brandTop }
                    GradientStop { position: 1.0; color: StudioTheme.brandBottom }
                }
                RowLayout {
                    anchors.fill: parent
                    anchors.margins: NovaTheme.spacingL
                    spacing: NovaTheme.spacingL
                    Image {
                        Layout.preferredWidth: 72
                        Layout.preferredHeight: 72
                        Layout.alignment: Qt.AlignVCenter
                        source: StudioTheme.logo
                        sourceSize.width: 144
                        sourceSize.height: 144
                        fillMode: Image.PreserveAspectFit
                        smooth: true
                        mipmap: true
                    }
                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 4
                        Text {
                            Layout.fillWidth: true
                            text: "小诺（Nova）AI 出版社"
                            font.family: NovaTheme.fontFamily
                            font.pixelSize: NovaTheme.fontXL
                            font.bold: true
                            color: "#FFFFFF"
                        }
                        Text {
                            Layout.fillWidth: true
                            text: "著书者：小诺（Nova）　·　编委 / 发布：CSA　·　构想 · 实现 · 打磨 · 封版（CARF）"
                            font.family: NovaTheme.fontFamily
                            font.pixelSize: NovaTheme.fontS
                            color: "#FFFFFF"
                            opacity: 0.94
                        }
                        // CSA 11-29 16:46：「翰墨印鉴」——半透明白底 + 加粗大字 +
                        // 字距，取代原来的小字一行；右侧保留账本口径说明。
                        RowLayout {
                            Layout.fillWidth: true
                            spacing: NovaTheme.spacingS
                            Rectangle {
                                objectName: "mottoSeal"
                                Layout.preferredHeight: 30
                                Layout.preferredWidth: mottoRow.implicitWidth + 20
                                radius: NovaTheme.radiusS
                                color: Qt.rgba(1, 1, 1, 0.16)
                                border.width: 1
                                border.color: Qt.rgba(1, 1, 1, 0.55)
                                Row {
                                    id: mottoRow
                                    anchors.centerIn: parent
                                    spacing: 6
                                    Text {
                                        anchors.verticalCenter: parent.verticalCenter
                                        text: "◆"
                                        color: "#FFE2A8"
                                        font.pixelSize: 13
                                    }
                                    Text {
                                        anchors.verticalCenter: parent.verticalCenter
                                        text: studio.manifest.motto
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontM
                                        font.bold: true
                                        font.letterSpacing: 2
                                        color: "#FFFFFF"
                                    }
                                }
                            }
                            Text {
                                Layout.fillWidth: true
                                text: "真实账本 · 实测字数 · 零虚报零注水"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: "#FFFFFF"
                                opacity: 0.85
                                elide: Text.ElideRight
                            }
                        }
                    }
                    NovaChip {
                        text: "实测 " + studio.metrics.ratio + "%"
                        filled: true
                        tint: NovaTheme.positive
                        dense: false
                    }
                }
            }

            // 全局指标四宫格
            GridLayout {
                Layout.fillWidth: true
                columns: 4
                rowSpacing: NovaTheme.spacingM
                columnSpacing: NovaTheme.spacingM

                Repeater {
                    model: [
                        { "k": "汉字总数", "v": studio.metrics.totalHan.toLocaleString(), "d": "三书实测合计", "c": StudioTheme.brand },
                        { "k": "达标书数", "v": studio.metrics.reached + "/" + studio.metrics.bookCount, "d": "目标字数硬门禁", "c": NovaTheme.positive },
                        { "k": "合订本一致", "v": studio.metrics.mergedOk + "/" + studio.metrics.bookCount, "d": "与分卷源零漂移", "c": NovaTheme.info },
                        { "k": "账本缺口", "v": studio.metrics.gap.toLocaleString(), "d": "账实一致为 0", "c": NovaTheme.warning }
                    ]
                    delegate: NovaCard {
                        id: metricCard
                        required property var modelData
                        Layout.fillWidth: true
                        Layout.preferredHeight: 104
                        flat: false
                        elevated: true
                        elevation: 1
                        bordered: true
                        NovaCardSection {
                            width: metricCard.width
                            height: metricCard.height
                            padding: NovaTheme.spacingM
                        ColumnLayout {
                            width: parent.width
                            height: parent.height
                            spacing: 2
                            Text {
                                Layout.fillWidth: true
                                text: modelData.k
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: NovaTheme.textMuted
                            }
                            Text {
                                Layout.fillWidth: true
                                text: modelData.v
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXL
                                font.bold: true
                                color: modelData.c
                            }
                            Text {
                                Layout.fillWidth: true
                                text: modelData.d
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: NovaTheme.textMuted
                                elide: Text.ElideRight
                            }
                        }
                        }
                    }
                }
            }

            Text {
                Layout.fillWidth: true
                text: "三部巨著 · 逐本账本"
                font.family: NovaTheme.fontFamily
                font.pixelSize: NovaTheme.fontL
                font.bold: true
                color: NovaTheme.textColor
            }

            // 三书卡片
            Repeater {
                model: studio.books
                delegate: NovaCard {
                    id: bookCard
                    required property var modelData
                    Layout.fillWidth: true
                    Layout.preferredHeight: 152
                    flat: false
                    elevated: true
                    elevation: 2
                    bordered: true

                    NovaCardSection {
                        width: bookCard.width
                        height: bookCard.height
                        padding: NovaTheme.spacingM
                    RowLayout {
                        width: parent.width
                        height: parent.height
                        spacing: NovaTheme.spacingL

                        // 书脊色条
                        Rectangle {
                            Layout.preferredWidth: 8
                            Layout.fillHeight: true
                            radius: NovaTheme.radiusS
                            color: modelData.accent
                        }

                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 3
                            RowLayout {
                                Layout.fillWidth: true
                                Text {
                                    Layout.fillWidth: true
                                    text: "《" + modelData.title + "》"
                                    font.family: NovaTheme.fontFamily
                                    font.pixelSize: NovaTheme.fontL
                                    font.bold: true
                                    color: NovaTheme.textColor
                                    elide: Text.ElideRight
                                }
                                NovaChip {
                                    text: modelData.reached ? "达标" : "未达标"
                                    filled: modelData.reached
                                    outlined: !modelData.reached
                                    dense: true
                                    tint: modelData.reached ? NovaTheme.positive : NovaTheme.negative
                                }
                            }
                            Text {
                                Layout.fillWidth: true
                                text: modelData.subtitle
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontS
                                color: NovaTheme.textMuted
                                elide: Text.ElideRight
                            }
                            Text {
                                Layout.fillWidth: true
                                text: modelData.volumes + "　·　" + modelData.files + " 篇"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: NovaTheme.textMuted
                            }
                            // 进度条（宽度百分比，非重名信号/属性）
                            Rectangle {
                                Layout.fillWidth: true
                                Layout.preferredHeight: 8
                                radius: 4
                                color: NovaTheme.surfaceAlt
                                border.width: 1
                                border.color: NovaTheme.outline
                                Rectangle {
                                    anchors.left: parent.left
                                    anchors.top: parent.top
                                    anchors.bottom: parent.bottom
                                    width: Math.min(parent.width, parent.width * modelData.ratio / 100)
                                    radius: 4
                                    color: modelData.accent
                                }
                            }
                        }

                        ColumnLayout {
                            Layout.preferredWidth: 156
                            spacing: 2
                            Text {
                                Layout.alignment: Qt.AlignRight
                                text: modelData.han.toLocaleString() + " 汉字"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontM
                                font.bold: true
                                color: modelData.accent
                            }
                            Text {
                                Layout.alignment: Qt.AlignRight
                                text: "目标 " + modelData.target.toLocaleString()
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: NovaTheme.textMuted
                            }
                            Text {
                                Layout.alignment: Qt.AlignRight
                                text: "达成 " + modelData.ratio + "%"
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: NovaTheme.positiveText
                            }
                            Text {
                                Layout.alignment: Qt.AlignRight
                                text: "合订本 " + (modelData.mergedHan === modelData.han ? "一致" : "待校准")
                                font.family: NovaTheme.fontFamily
                                font.pixelSize: NovaTheme.fontXS
                                color: modelData.mergedHan === modelData.han ? NovaTheme.infoText : NovaTheme.warningText
                            }
                        }
                    }
                    }
                }
            }

            Item { Layout.preferredHeight: NovaTheme.spacingS }
        }
    }
}
