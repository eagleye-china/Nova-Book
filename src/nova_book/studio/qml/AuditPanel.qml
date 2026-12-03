// AuditPanel.qml
// ② 校书工序面板：巡架稽核 + 编书进度情况（结果以 Markdown 呈现）。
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
    // 门禁运行态（设施巡检运行中禁用按钮，防重复触发）。
    property bool gateRunning: win !== null && win.gateBusy !== ""
    // win 由宿主 CommandPage 实例化时注入；未注入（预览 / 单测）时取空串，
    // 杜绝初始化瞬间对 null 取方法报 TypeError。
    function iconPath(name) {
        return root.win ? root.win.iconPath(name) : ""
    }

    property string activeGate: ""

    // ── 本页报表与受控尺寸（原 CommandPage 根属性，随面板下放）──
    property string auditMd: ""
    property real auditSplitPct: 42     // ② 校书 12-03 15:0x：左书皮 | 右进度报表（原 64 三列口径退场）

    // 校书初始报表 = 编书进度情况（账本 reports/wordcount.json 派生，零编造）。
    // 点「设施巡检」后由 loadResult 换成巡检结果。
    Component.onCompleted: {
        var lines = [
            "# ② 校书 · 编书进度情况\n\n",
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
        lines.push("\n合计 **" + studio.metrics.totalHanText + "** 汉字 · 达标 "
                   + studio.metrics.reached + "/" + studio.metrics.bookCount
                   + " · 合订本一致 " + studio.metrics.mergedOk + "/" + studio.metrics.bookCount
                   + " · 账本缺口 **" + studio.metrics.gap + "**。\n\n")
        lines.push("## 巡架稽核\n\n")
        lines.push("- 点表格下方「设施巡检」执行 `md_checker.py --all`：空壳 / 标题层级 / 表格合法性。\n")
        lines.push("- 巡检只读，不改账本、不发布；结果**就在本页**以 Markdown 呈现。\n")
        root.auditMd = lines.join("")
    }

    function setChip(chip, txt, c, isFilled) {
        chip.text = txt
        chip.tint = c
        chip.filled = isFilled
        chip.outlined = !isFilled
    }

    // 门禁结果入口（宿主 CommandPage.loadResult 按 gateId 转来）。
    function loadResult(gateId, md, ok) {
        root.activeGate = gateId
        root.auditMd = md
        root.setChip(auditChip, "巡检·" + (ok ? "PASS" : "FAIL"),
                     ok ? NovaTheme.positive : NovaTheme.negative, true)
    }

                    // ═══════════════ ② 校书（巡架 · 稽核 · 编书进度）═══════════════
                    NovaCard {
                        id: row2
                        objectName: "commandRow2"
                        anchors.fill: parent
                        flat: false
                        elevated: true
                        elevation: 1
                        bordered: true

                        NovaCardSection {
                            width: row2.width
                            height: row2.height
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
                                        icon: iconPath("scan")
                                        size: 22
                                        color: NovaTheme.primary
                                        monochrome: false
                                        a11yLabel: "校书工序图标"
                                    }
                                    Text {
                                        text: "② 校书 · 巡架稽核"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontL
                                        font.weight: Font.DemiBold
                                        color: NovaTheme.textColor
                                    }
                                    Text {
                                        Layout.fillWidth: true
                                        Layout.leftMargin: NovaTheme.spacingM
                                        text: "md_checker 设施巡检 + 编书进度，结果就近呈现"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontXS
                                        color: NovaTheme.textMuted
                                        elide: Text.ElideRight
                                    }
                                    NovaChip {
                                        id: auditChip
                                        objectName: "commandAuditChip"
                                        text: "进度实况"
                                        tint: NovaTheme.primary
                                        filled: false
                                        outlined: true
                                        a11yLabel: "校书状态"
                                    }
                                }
                                Rectangle {
                                    Layout.fillWidth: true
                                    Layout.preferredHeight: 1
                                    color: NovaTheme.outline
                                }

                                NovaSplitter {
                                    id: auditSplitOuter
                                    objectName: "commandAuditSplitOuter"
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                    horizontal: true                 // 12-03 15:0x 唯一一条：左书皮 | 右进度报表
                                    unit: "percent"
                                    modelValue: root.auditSplitPct
                                    limits: [320, 0]
                                    separatorAriaLabel: "校书书皮与进度报表分隔条"
                                    a11yLabel: "校书两栏"
                                    onUpdateModelValue: function(v) { root.auditSplitPct = v }

                                    before: Item {
                                        anchors.fill: parent
                                        RowLayout {
                                            anchors.fill: parent
                                            spacing: NovaTheme.spacingM
                                            Item {
                                                objectName: "commandCoverBox"
                                                Layout.fillWidth: true
                                                Layout.fillHeight: true
                                                id: coverBox
                                                // 12-03 14:2x：当前书由轮播下标索引（covers 与 books 同序、77/77 对齐）。
                                                property var curBook: (coverCarousel.currentIndex >= 0
                                                                       && studio.books.length > coverCarousel.currentIndex)
                                                                      ? studio.books[coverCarousel.currentIndex] : null

                                                ColumnLayout {
                                                    anchors.fill: parent
                                                    spacing: 6

                                                    Item {
                                                        Layout.fillWidth: true
                                                        Layout.fillHeight: true

                                                        NovaCarousel {
                                                            id: coverCarousel
                                                            objectName: "commandCoverCarousel"
                                                            anchors.fill: parent
                                                            animated: true
                                                            infinite: true
                                                            swipeable: true
                                                            arrows: false
                                                            navigation: false
                                                            autoplay: 4000
                                                            controlTint: NovaTheme.primary
                                                            a11yLabel: "封皮图片轮播"

                                                            // 受控写回（坑位 22）：组件只发信号，
                                                            // 宿主写回才能让 currentIndex 变化、strip 平移。
                                                            onUpdateModelValue: function(name) { coverCarousel.modelValue = name }

                                                            // 12-03 20:1x：77 张静态 Slide → 模型驱动循环（CSA「为什么不用循环呢」）。
                                                            // NovaCarousel._collectSlides() 会把 Repeater 自身也计入页集合（T81 实测、
                                                            // 本轮 20:1x 探针复证：无标记时 5 张模型得到 count=6，多出的一页即 Repeater）。
                                                            // 组件会跳过 isNovaCarouselControl === true 的项，故在此把 Repeater 标为「非页」，
                                                            // delegate 才是真正的页。模型取 studio.covers.length，书库扩到 770 部零改代码；
                                                            // 封面名与 URL 全部现读账本，旧版 77 处硬编码兜底书号一并退场。
                                                            Repeater {
                                                                objectName: "commandCoverRepeater"
                                                                readonly property bool isNovaCarouselControl: true
                                                                model: studio.covers.length
                                                                NovaCarouselSlide {
                                                                    required property int index
                                                                    name: studio.covers[index].bookId
                                                                    imgSrc: studio.covers[index].url
                                                                }
                                                            }
                                                        }

                                                        // 底部叠加控制条：‹ 页码 ›（叠加不占封面高度）
                                                        Rectangle {
                                                            objectName: "commandCoverBar"
                                                            anchors.left: parent.left
                                                            anchors.right: parent.right
                                                            anchors.bottom: parent.bottom
                                                            height: 28
                                                            z: 2
                                                            radius: NovaTheme.radiusS
                                                            color: Qt.rgba(0, 0, 0, 0.66)

                                                            RowLayout {
                                                                anchors.fill: parent
                                                                anchors.leftMargin: 2
                                                                anchors.rightMargin: 2
                                                                spacing: 0
                                                                NovaBtn {
                                                                    objectName: "commandCoverPrev"
                                                                    Layout.preferredWidth: 30
                                                                    Layout.preferredHeight: 24
                                                                    text: "‹"
                                                                    variant: "outlined"
                                                                    size: "sm"
                                                                    tint: "#FFFFFF"
                                                                    a11yLabel: "上一张封皮"
                                                                    onClicked: coverCarousel.previous()
                                                                }
                                                                Text {
                                                                    objectName: "commandCoverLabel"
                                                                    Layout.fillWidth: true
                                                                    text: (coverCarousel.currentIndex + 1) + "/" + coverCarousel.count
                                                                    font.family: NovaTheme.fontFamily
                                                                    font.pixelSize: NovaTheme.fontXS
                                                                    color: "#FFFFFF"
                                                                    horizontalAlignment: Text.AlignHCenter
                                                                }
                                                                NovaBtn {
                                                                    objectName: "commandCoverNext"
                                                                    Layout.preferredWidth: 30
                                                                    Layout.preferredHeight: 24
                                                                    text: "›"
                                                                    variant: "outlined"
                                                                    size: "sm"
                                                                    tint: "#FFFFFF"
                                                                    a11yLabel: "下一张封皮"
                                                                    onClicked: coverCarousel.next()
                                                                }
                                                            }
                                                        }
                                                    }
                                                    // 12-03 14:2x 下半区：当前书数字 / 达标信息（随 currentIndex 联动）
                                                    Rectangle {
                                                        objectName: "commandCoverInfo"
                                                        Layout.fillWidth: true
                                                        Layout.preferredHeight: 92
                                                        radius: NovaTheme.radiusS
                                                        color: NovaTheme.surfaceAlt
                                                        border.width: 1
                                                        border.color: NovaTheme.outline
                                                        clip: true
                                                        ColumnLayout {
                                                            anchors.fill: parent
                                                            anchors.margins: NovaTheme.spacingS
                                                            spacing: 4
                                                            RowLayout {
                                                                Layout.fillWidth: true
                                                                spacing: NovaTheme.spacingS
                                                                Text {
                                                                    objectName: "commandCoverInfoTitle"
                                                                    Layout.fillWidth: true
                                                                    text: coverBox.curBook ? "《" + coverBox.curBook.title + "》" : "—"
                                                                    font.family: NovaTheme.fontFamily
                                                                    font.pixelSize: NovaTheme.fontM
                                                                    font.weight: Font.DemiBold
                                                                    color: NovaTheme.textColor
                                                                    elide: Text.ElideRight
                                                                }
                                                                NovaChip {
                                                                    objectName: "commandCoverInfoReached"
                                                                    text: coverBox.curBook ? (coverBox.curBook.reached ? "达标" : "未达标") : "—"
                                                                    dense: true
                                                                    filled: true
                                                                    tint: coverBox.curBook && coverBox.curBook.reached
                                                                          ? NovaTheme.positive : NovaTheme.negative
                                                                }
                                                            }
                                                            Text {
                                                                objectName: "commandCoverInfoNumbers"
                                                                Layout.fillWidth: true
                                                                text: coverBox.curBook
                                                                      ? coverBox.curBook.han.toLocaleString() + " 字 · 目标 "
                                                                        + coverBox.curBook.target.toLocaleString() + " 字 · 达成 "
                                                                        + coverBox.curBook.ratio + "% · 合订本 "
                                                                        + (coverBox.curBook.mergedHan === coverBox.curBook.han ? "一致" : "未齐")
                                                                      : "—"
                                                                font.family: NovaTheme.fontFamily
                                                                font.pixelSize: NovaTheme.fontXS
                                                                color: NovaTheme.textMuted
                                                                elide: Text.ElideRight
                                                            }
                                                            Rectangle {
                                                                objectName: "commandCoverInfoProgress"
                                                                Layout.fillWidth: true
                                                                Layout.preferredHeight: 8
                                                                radius: 4
                                                                color: NovaTheme.surface
                                                                border.width: 1
                                                                border.color: NovaTheme.outline
                                                                Rectangle {
                                                                    anchors.left: parent.left
                                                                    anchors.top: parent.top
                                                                    anchors.bottom: parent.bottom
                                                                    width: Math.min(parent.width, parent.width
                                                                                   * (coverBox.curBook ? coverBox.curBook.ratio : 0) / 100)
                                                                    radius: 4
                                                                    color: coverBox.curBook ? coverBox.curBook.accent : NovaTheme.primary
                                                                }
                                                            }
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                    after: Item {
                                        anchors.fill: parent
                                        ColumnLayout {
                                            anchors.fill: parent
                                            spacing: NovaTheme.spacingS
                                            NovaCard {
                                                id: report2
                                                objectName: "commandAuditReport"
                                                Layout.fillWidth: true
                                                Layout.fillHeight: true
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
                                                            a11yLabel: "校书巡检与进度报表"
                                                        }
                                                    }
                                                }
                                            }
                                            // 12-03 15:0x：巡检按钮由退场的左栏移到右栏表格下方（CSA 拍板）
                                            NovaBtn {
                                                objectName: "commandAuditGateBtn"
                                                Layout.fillWidth: true
                                                text: "设施巡检 · md_checker --all"
                                                variant: "filled"
                                                size: "sm"
                                                disable: root.gateRunning
                                                onClicked: studio.runGate("facility")
                                            }
                                        }
                                    }
                                }

                            }
                        }
                    }
}
