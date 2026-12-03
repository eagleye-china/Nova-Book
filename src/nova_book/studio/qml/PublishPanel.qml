// PublishPanel.qml
// ③ 出书工序面板：合订成书（NovaTable 行内三按钮 / 完成条）。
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


    // ── 本页报表与运行态（原 CommandPage 根属性，随面板下放）──
    property string publishMd: (
        "# ③ 出书 · 合订成书\n\n"
        + "> 对应 `scripts/build_book.py`，结果在本页右侧以 Markdown 呈现。\n\n"
        + "## 操作\n\n"
        + "1. 在书目表格选书，或直接点该行「合订本 / PDF / DOCX」三枚按钮。\n"
        + "2. 点按钮**立即执行**对应门禁，结果在本页右侧以 Markdown 呈现，顶部显示完成条。\n"
        + "3. 运行中报表顶部显示运行条（门禁名 / 书名 / 已用秒数），结束后自动换成完成条；\n"
        + "   运行期三枚按钮暂禁用，门禁一结束即自动恢复。\n\n"
        + "## 边界\n\n"
        + "- 只写本地生成物（零漂移即无变更）；合订本已存在则该按钮不可用，"
        + "PDF / DOCX 复用已有合订本、不重新合并。\n"
        + "- **零发布动作**：commit / push / tag / PyPI / 站点全部归 CSA。\n"
    )
    property string activeGate: ""
    property string buildBook: "book20261127_01"
    property string runBook: ""
    property var publishDone: null
    // 门禁运行态镜像：win.gateBusy 为全局单门禁闸（Main.qml 维护），
    // 宿主窗口未注入时按「未运行」处理，避免绑定异常。
    property bool gateRunning: win !== null && win.gateBusy !== ""
    // 12-03 18:0x 静默期进度（CSA：「PDF 静默期也加个提示，别一直禁用」）：
    // PDF 走 pandoc --pdf-engine=xelatex 逐页渲染，一本书常 1–5 分钟无任何输出；
    // 期间按钮必须禁用（防并发抢同一产物），但不能只剩「灰掉」——故在报表顶部
    // 与完成条同位置给运行条：门禁名 / 书号 / 实时秒数 / 预计耗时 / 自动恢复说明。
    property string runLabel: ""
    property double runStartedAt: 0
    property int runElapsed: 0
    readonly property bool runActive: root.gateRunning && root.runLabel !== ""
    // 运行条标题用书名而非书号：账本现读（找不到书名时回退书号，零编造）。
    readonly property string runBookTitle: {
        for (var i = 0; i < studio.books.length; ++i) {
            if (studio.books[i].id === root.runBook)
                return studio.books[i].title
        }
        return root.runBook
    }
    // 门禁结束（成功 / 失败 / 异常一律走 gateBusy 归零）立即收条，
    // 杜绝「一直禁用、不知在跑还是已死」的错觉；正常路径由 loadResult 先清。
    onGateRunningChanged: {
        if (!root.gateRunning) {
            root.runLabel = ""
            root.runElapsed = 0
        }
    }
    Timer {
        objectName: "commandPublishRunTimer"
        interval: 500
        repeat: true
        running: root.runActive
        // runStartedAt 未设（异常路径 / 预览）时按 0 秒显示，绝不输出时间戳量级的荒谬秒数。
        onTriggered: root.runElapsed = root.runStartedAt > 0
                                 ? Math.floor((Date.now() - root.runStartedAt) / 1000) : 0
    }
    property var publishColumns: []
    property real publishSplitPct: 46   // ③ 出书：选书+确认 | 构建报表
    property string bookFilter: ""
    property var filteredBooks: []
    onBookFilterChanged: root.rebuildBookList()

    // ③ 出书初始报表补七书合订本清单（T52 由 5→6、T60 由 6→7 校准，清单由账本动态派生；
    // 全部由 reports/wordcount.json 派生，零编造、零虚报）。
    Component.onCompleted: {
        // ③ 出书初始报表补七书合订本清单（T52 由 5→6、T60 由 6→7 校准，清单由账本动态派生；本轮美化：面板全高，初始信息不空；
        // 全部由 reports/wordcount.json 派生，零编造、零虚报）。
        var pub = [
            "\n## 合订本清单（账本现读）\n\n",
            "| 书号 | 书名 | 实测汉字 | 合订本 | 状态 |\n",
            "| --- | --- | ---: | ---: | :---: |\n"
        ]
        for (var j = 0; j < studio.books.length; ++j) {
            var bk = studio.books[j]
            pub.push("| `" + bk.id + "` | 《" + bk.title + "》 | "
                     + bk.han.toLocaleString() + " | "
                     + (bk.mergedHan === bk.han ? "一致" : "待校准") + " | "
                     + (bk.reached ? "达标" : "未达标") + " |\n")
        }
        root.publishMd = root.publishMd + pub.join("")
        // ③ 选书清单初值：与账本同源派生（CSA 12-03 12:4x），零硬编码书数。
        root.rebuildBookList()
        // ③ 书目表两列列宽初值（12-03 15:5x）：与清单同批初始化，后续随 onWidthChanged 重算。
        root.rebuildPublishColumns()
    }

    function setChip(chip, txt, c, isFilled) {
        chip.text = txt
        chip.tint = c
        chip.filled = isFilled
        chip.outlined = !isFilled
    }

    function rebuildPublishColumns() {
        // 操作列固定 176px 容纳三枚 sm 按钮；书名列吃满剩余宽度（Splitter 可拖动）。
        var w = Math.max(120, publishTable.width - 176)
        root.publishColumns = [
            { name: "book", label: "书名 / 书号 · 汉字 · 达标", field: "title",
              width: w, sortable: false },
            { name: "ops", label: "出书", field: "ops",
              width: 176, align: "center", sortable: false }
        ]
    }

    function runGateDirect(gateId, bookId) {
        var labels = ({ "buildbook": "合订本", "buildpdf": "PDF", "builddocx": "DOCX" })
        root.buildBook = bookId
        root.runBook = bookId
        root.publishDone = null
        // 运行条起点：门禁名 + 起始时间戳（报表顶部实时显示已用秒数）。
        root.runLabel = labels[gateId] || gateId
        root.runStartedAt = Date.now()
        root.runElapsed = 0
        root.setChip(publishChip, labels[gateId] + "·运行中", NovaTheme.warning, false)
        studio.runGate(gateId, bookId)
    }

    function parseDone(gateId, md, ok) {
        var labels = ({ "buildbook": "合订本", "buildpdf": "PDF", "builddocx": "DOCX" })
        var label = labels[gateId] || gateId
        var s = String(md || "")
        var seconds = ""
        var mSec = /总\s*耗\s*时\s*[:：]\s*([0-9.]+\s*秒)/.exec(s)
                || /耗\s*时\s*[:：]\s*([0-9.]+\s*秒)/.exec(s)
        if (mSec)
            seconds = mSec[1].replace(/\s+/g, "")
        var cmd = ""
        var mCmd = /命令：`([^`]+)`/.exec(s)
        if (mCmd)
            cmd = mCmd[1]
        var artifact = ""
        var mArt = /([A-Za-z0-9_]+\_v1\.0\.(?:pdf|docx))/.exec(s)
        if (mArt)
            artifact = mArt[1]
        else {
            var mAll = /([A-Za-z0-9_]+\_AllInOne\.md)/.exec(s)
            if (mAll)
                artifact = mAll[1]
        }
        // 产物 URL 由后端按合订本同目录实判给出（QML 不拼路径、不猜目录）；
        // 文件不存在则空串，标题退化为不可点。
        var url = artifact !== "" ? studio.artifactUrl(root.runBook, artifact) : ""
        return ({
            "ok": ok,
            "label": label,
            "book": root.runBook,
            "seconds": seconds,
            "cmd": cmd,
            "artifact": artifact,
            "url": url
        })
    }

    function rebuildBookList() {
        var f = String(root.bookFilter).toLowerCase()
        var out = []
        for (var i = 0; i < studio.books.length; ++i) {
            var b = studio.books[i]
            if (f === ""
                || String(b.title).toLowerCase().indexOf(f) !== -1
                || String(b.id).toLowerCase().indexOf(f) !== -1)
                out.push(b)
        }
        root.filteredBooks = out
    }

    function pickBook(b) {
        if (!b)
            return
        root.buildBook = b.id
    }

    function focusBookList() {
        publishTable.forceActiveFocus()
    }

    function clearBookFilter() {
        bookFilterInput.modelValue = ""
        root.bookFilter = ""
        root.rebuildBookList()
    }

    // 门禁结果入口（宿主 CommandPage.loadResult 按 gateId 转来）。
    function loadResult(gateId, md, ok) {
        root.activeGate = gateId
        root.publishMd = md
        // 结束即收运行条（完成条接位），三枚按钮随 gateBusy 归零自动恢复。
        root.runLabel = ""
        root.runElapsed = 0
        root.publishDone = root.parseDone(gateId, md, ok)
        root.setChip(publishChip, "出书·" + (ok ? "完成" : "失败"),
                     ok ? NovaTheme.positive : NovaTheme.negative, true)
    }

                    // ═══════════════ ③ 出书 ═══════════════
                    NovaCard {
                        id: row3
                        objectName: "commandRow3"
                        anchors.fill: parent
                        flat: false
                        elevated: true
                        elevation: 1
                        bordered: true

                        NovaCardSection {
                            width: row3.width
                            height: row3.height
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
                                        icon: iconPath("book")
                                        size: 22
                                        color: NovaTheme.primary
                                        monochrome: false
                                        a11yLabel: "出书工序图标"
                                    }
                                    Text {
                                        text: "③ 出书 · 合订成书"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontL
                                        font.weight: Font.DemiBold
                                        color: NovaTheme.textColor
                                    }
                                    Text {
                                        Layout.fillWidth: true
                                        Layout.leftMargin: NovaTheme.spacingM
                                        text: "build_book 合订成书，点按钮立即执行，只写本地生成物"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontXS
                                        color: NovaTheme.textMuted
                                        elide: Text.ElideRight
                                    }
                                    NovaChip {
                                        id: publishChip
                                        objectName: "commandPublishChip"
                                        text: "待构建"
                                        tint: NovaTheme.primary
                                        filled: false
                                        outlined: true
                                        a11yLabel: "出书状态"
                                    }
                                }
                                Rectangle {
                                    Layout.fillWidth: true
                                    Layout.preferredHeight: 1
                                    color: NovaTheme.outline
                                }

                                NovaSplitter {
                                    id: publishSplit
                                    objectName: "commandPublishSplit"
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                    horizontal: true                 // 竖直分隔条：左操作 | 右报表
                                    unit: "percent"
                                    modelValue: root.publishSplitPct
                                    limits: [280, 0]
                                    separatorAriaLabel: "出书选书区与构建报表分隔条"
                                    a11yLabel: "出书分栏"
                                    onUpdateModelValue: function(v) { root.publishSplitPct = v }

                                    before: Item {
                                        anchors.fill: parent
                                        ColumnLayout {
                                            anchors.fill: parent
                                            spacing: NovaTheme.spacingS

                                            // ③ 选书清单（CSA 12-03 12:4x）：过滤 + 可滚动双行列表，
                                            // 语义仍是「单选清单」而非树；键盘 Up/Down/Enter/Esc 全可达。
                                            NovaInput {
                                                id: bookFilterInput
                                                objectName: "commandBookFilter"
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 56
                                                a11yLabel: "书名或书号过滤"
                                                placeholder: "按书名 / 书号过滤全库书目"
                                                standout: true
                                                rounded: true
                                                stackLabel: false
                                                clearable: true
                                                modelValue: ""
                                                Keys.onDownPressed: root.focusBookList()
                                                Keys.onEscapePressed: root.clearBookFilter()
                                            }
                                            Binding {
                                                target: root
                                                property: "bookFilter"
                                                value: (bookFilterInput.modelValue === null
                                                        || bookFilterInput.modelValue === undefined)
                                                       ? "" : String(bookFilterInput.modelValue)
                                            }
                                            Text {
                                                objectName: "commandBookFilterCount"
                                                Layout.fillWidth: true
                                                text: "命中 " + root.filteredBooks.length + " / " + studio.books.length
                                                      + " 部 · 当前 " + root.buildBook
                                                font.family: NovaTheme.fontFamily
                                                font.pixelSize: NovaTheme.fontXS
                                                color: NovaTheme.textMuted
                                                elide: Text.ElideRight
                                            }
                                            // 12-03 15:5x 起：③ 出书选书区由 ListView 双行清单改 NovaTable。
                                            // 12-03 17:3x 校准：行内容由 cellDelegates 改 bodyDelegate 整行自绘。
                                            // 真因：NovaTr 的行级 MouseArea 声明在内容 Row 之后（z 更高、铺满
                                            // 整行），会吞掉 cellDelegates 内所有 NovaBtn 的点击 → 真机「点
                                            // PDF / DOCX 无反应」。bodyDelegate 的 Loader 在 NovaTr 之前且
                                            // 令其 visible=false，遮挡自然消失；行点击改由委托底层 MouseArea
                                            // 承担（先声明 → 在下层），按钮后声明 → 点击归按钮。
                                            // 过滤仍由 root.bookFilter → root.filteredBooks 派生（§31 口径零改动），
                                            // NovaTable 的 filter 留空，避免与宿主过滤双重作用。
                                            NovaTable {
                                                id: publishTable
                                                objectName: "commandPublishTable"
                                                Layout.fillWidth: true
                                                Layout.fillHeight: true
                                                columns: root.publishColumns
                                                rows: root.filteredBooks
                                                rowKey: "id"
                                                selectionMode: "none"
                                                rowsPerPage: 0
                                                virtualScroll: true
                                                virtualScrollItemSize: 44
                                                hideBottom: true
                                                flat: true
                                                bordered: false
                                                separator: "horizontal"
                                                a11yLabel: "出书书目与行内出书动作"
                                                onWidthChanged: root.rebuildPublishColumns()
                                                // bodyDelegate 下 NovaTr 整体隐藏，rowClicked 不再产生，
                                                // 行点击由 publishRow 底层 MouseArea 直接 pickBook。
                                                bodyDelegate: publishRow
                                            }
                                        }
                                    }
                                    after: Item {
                                        anchors.fill: parent
                                        NovaCard {
                                            id: report3
                                            objectName: "commandPublishReport"
                                            anchors.fill: parent
                                            flat: true
                                            elevated: false
                                            bordered: true

                                            NovaCardSection {
                                                width: report3.width
                                                height: report3.height
                                                padding: 8
                                                ColumnLayout {
                                                    width: parent.width
                                                    height: parent.height
                                                    spacing: 8

                                                    // 12-03 18:0x 运行条：静默期可见进度（PDF/DOCX 逐页渲染常 1–5 分钟无输出）。
                                                    // 与完成条同位置互斥：跑的时候看运行条，跑完立刻换完成条。
                                                    Rectangle {
                                                        id: publishRunBar
                                                        objectName: "commandPublishRunBar"
                                                        visible: root.runActive
                                                        Layout.fillWidth: true
                                                        Layout.preferredHeight: 58
                                                        radius: 8
                                                        color: Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.10)
                                                        border.width: 1
                                                        border.color: Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.45)
                                                        clip: true

                                                        RowLayout {
                                                            anchors.fill: parent
                                                            anchors.margins: 10
                                                            spacing: NovaTheme.spacingM

                                                            // 旋转指示：纯 QML 圆环缺口，不引外部资源。
                                                            Item {
                                                                id: runSpinner
                                                                Layout.alignment: Qt.AlignVCenter
                                                                width: 22
                                                                height: 22
                                                                Rectangle {
                                                                    anchors.fill: parent
                                                                    radius: width / 2
                                                                    color: "transparent"
                                                                    border.width: 2
                                                                    border.color: Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.22)
                                                                }
                                                                Rectangle {
                                                                    width: 7
                                                                    height: 7
                                                                    radius: 3.5
                                                                    color: NovaTheme.primary
                                                                    x: 7.5
                                                                    y: -0.5
                                                                }
                                                                RotationAnimator {
                                                                    target: runSpinner
                                                                    from: 0
                                                                    to: 360
                                                                    duration: 900
                                                                    loops: Animation.Infinite
                                                                    running: root.runActive
                                                                }
                                                            }

                                                            ColumnLayout {
                                                                Layout.fillWidth: true
                                                                spacing: 2
                                                                Text {
                                                                    objectName: "commandPublishRunTitle"
                                                                    Layout.fillWidth: true
                                                                    text: root.runActive
                                                                          ? (root.runLabel + " 构建中 · 《" + root.runBookTitle
                                                                             + "》 · 已 " + root.runElapsed + " 秒")
                                                                          : ""
                                                                    font.family: NovaTheme.fontFamily
                                                                    font.pixelSize: NovaTheme.fontM
                                                                    font.weight: Font.DemiBold
                                                                    color: NovaTheme.primary
                                                                    elide: Text.ElideRight
                                                                }
                                                                Text {
                                                                    objectName: "commandPublishRunHint"
                                                                    Layout.fillWidth: true
                                                                    text: "xelatex 逐页渲染，一本书通常 1–5 分钟；运行中三枚按钮暂禁用，结束即自动恢复"
                                                                          + (root.runElapsed >= 300 ? " · 已超 5 分钟，仍在渲染" : "")
                                                                    font.family: NovaTheme.fontFamily
                                                                    font.pixelSize: NovaTheme.fontXS
                                                                    color: NovaTheme.textMuted
                                                                    elide: Text.ElideRight
                                                                }
                                                            }
                                                        }

                                                        // 不确定进度条：底部细轨道 + 往复滑块（无真实百分比，绝不编造进度）。
                                                        Rectangle {
                                                            anchors.left: parent.left
                                                            anchors.right: parent.right
                                                            anchors.bottom: parent.bottom
                                                            height: 3
                                                            color: Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.16)
                                                        }
                                                        Rectangle {
                                                            id: runThumb
                                                            width: 72
                                                            height: 3
                                                            radius: 1.5
                                                            y: publishRunBar.height - 3
                                                            color: NovaTheme.primary
                                                            NumberAnimation on x {
                                                                from: -runThumb.width
                                                                to: publishRunBar.width
                                                                duration: 1600
                                                                loops: Animation.Infinite
                                                                running: root.runActive
                                                            }
                                                        }

                                                        Accessible.role: Accessible.StaticText
                                                        Accessible.name: root.runActive
                                                                        ? (root.runLabel + " 构建中，《" + root.runBookTitle
                                                                           + "》，已 " + root.runElapsed + " 秒")
                                                                        : "出书运行进度"
                                                    }

                                                    // 12-03 16:5x 完成条：数据全部取自门禁真实返回（parseDone），零编造。
                                                    // 未执行 / 执行中时 publishDone 为 null → 整条不占位。
                                                    // 12-03 17:3x：成功态改实心绿底 + 深绿标题（AA 校验过的 positiveText），
                                                    // 失败态同理用 negative；标题可点 → 系统默认程序打开产物。
                                                    Rectangle {
                                                        id: publishDoneBar
                                                        objectName: "commandPublishDone"
                                                        visible: root.publishDone !== null
                                                        Layout.fillWidth: true
                                                        Layout.preferredHeight: 64
                                                        radius: 8
                                                        readonly property bool doneOk: root.publishDone !== null
                                                                                       && root.publishDone.ok === true
                                                        readonly property bool linkable: root.publishDone !== null
                                                                                        && String(root.publishDone.url || "") !== ""
                                                        color: doneOk
                                                               ? Qt.rgba(NovaTheme.positive.r, NovaTheme.positive.g, NovaTheme.positive.b, 0.16)
                                                               : Qt.rgba(NovaTheme.negative.r, NovaTheme.negative.g, NovaTheme.negative.b, 0.14)
                                                        border.width: 1
                                                        border.color: doneOk ? NovaTheme.positive : NovaTheme.negative
                                                        RowLayout {
                                                            anchors.fill: parent
                                                            anchors.margins: 10
                                                            spacing: NovaTheme.spacingM
                                                            Rectangle {
                                                                Layout.alignment: Qt.AlignVCenter
                                                                width: 28
                                                                height: 28
                                                                radius: 14
                                                                color: publishDoneBar.doneOk ? NovaTheme.positive : NovaTheme.negative
                                                                Text {
                                                                    objectName: "commandPublishDoneIcon"
                                                                    anchors.centerIn: parent
                                                                    text: publishDoneBar.doneOk ? "✓" : "✕"
                                                                    font.pixelSize: 17
                                                                    font.weight: Font.Bold
                                                                    color: NovaTheme.textOnPrimary
                                                                }
                                                            }
                                                            ColumnLayout {
                                                                Layout.fillWidth: true
                                                                spacing: 2
                                                                Item {
                                                                    objectName: "commandPublishDoneTitleBox"
                                                                    Layout.fillWidth: true
                                                                    Layout.preferredHeight: doneTitle.implicitHeight
                                                                    Text {
                                                                        id: doneTitle
                                                                        objectName: "commandPublishDoneTitle"
                                                                        anchors.fill: parent
                                                                        text: root.publishDone
                                                                              ? (root.publishDone.label
                                                                                 + (root.publishDone.ok ? " 已输出" : " 构建失败"))
                                                                              : ""
                                                                        font.family: NovaTheme.fontFamily
                                                                        font.pixelSize: NovaTheme.fontM
                                                                        font.weight: Font.DemiBold
                                                                        color: publishDoneBar.doneOk ? NovaTheme.positiveText : NovaTheme.negative
                                                                        elide: Text.ElideRight
                                                                        font.underline: doneTitleMa.containsMouse && doneTitleMa.enabled
                                                                    }
                                                                    MouseArea {
                                                                        id: doneTitleMa
                                                                        objectName: "commandPublishDoneTitleHit"
                                                                        anchors.fill: parent
                                                                        enabled: publishDoneBar.linkable
                                                                        hoverEnabled: true
                                                                        cursorShape: enabled ? Qt.PointingHandCursor : Qt.ArrowCursor
                                                                        onClicked: Qt.openUrlExternally(root.publishDone.url)
                                                                    }
                                                                }
                                                                Text {
                                                                    objectName: "commandPublishDoneDetail"
                                                                    Layout.fillWidth: true
                                                                    text: root.publishDone
                                                                          ? ("书目 " + root.publishDone.book
                                                                             + (root.publishDone.artifact !== "" ? " · 产物 " + root.publishDone.artifact : "")
                                                                             + (root.publishDone.seconds !== "" ? " · 用时 " + root.publishDone.seconds : "")
                                                                             + (root.publishDone.ok
                                                                                ? (publishDoneBar.linkable ? " · 点标题打开" : "")
                                                                                : " · 详见右侧报表"))
                                                                          : ""
                                                                    font.family: NovaTheme.fontFamily
                                                                    font.pixelSize: NovaTheme.fontXS
                                                                    color: NovaTheme.textMuted
                                                                    elide: Text.ElideRight
                                                                }
                                                            }
                                                        }
                                                        Accessible.role: Accessible.Button
                                                        Accessible.name: "出书完成信息，点击标题打开产物"
                                                    }

                                                    Item {
                                                        Layout.fillWidth: true
                                                        Layout.fillHeight: true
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
                    }

    Component {
        id: publishRow
        Item {
            property var slotData: ({})
            readonly property var bk: slotData.rowData || ({})
            readonly property bool picked: root.buildBook === bk.id
            // 操作列宽与表头同源（publishColumns），左列自动吃掉剩余宽度。
            readonly property int opsW: {
                var cs = slotData.columns || []
                for (var i = 0; i < cs.length; ++i) {
                    if (cs[i].name === "ops")
                        return cs[i].width
                }
                return 176
            }

            Rectangle {
                anchors.fill: parent
                color: picked
                       ? Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g, NovaTheme.primary.b, 0.14)
                       : "transparent"
            }

            // 行点击（底层）：选中该书用于出书；点按钮不会落到这里。
            MouseArea {
                objectName: "commandRowHit_" + bk.id
                anchors.fill: parent
                onClicked: root.pickBook(bk)
            }

            Column {
                anchors.left: parent.left
                anchors.verticalCenter: parent.verticalCenter
                anchors.leftMargin: NovaTheme.spacingS
                width: Math.max(40, parent.width - opsW - NovaTheme.spacingS * 2)
                spacing: 1
                Text {
                    width: parent.width
                    text: "《" + (bk.title || "") + "》"
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontS
                    color: picked ? NovaTheme.primary : NovaTheme.textColor
                    elide: Text.ElideRight
                }
                Text {
                    width: parent.width
                    text: (bk.id || "") + " · " + Number(bk.han || 0).toLocaleString()
                          + " 字 · " + (bk.reached ? "达标" : "未达标")
                    font.family: NovaTheme.fontFamily
                    font.pixelSize: NovaTheme.fontXS
                    color: NovaTheme.textMuted
                    elide: Text.ElideRight
                }
            }

            Row {
                anchors.right: parent.right
                anchors.rightMargin: NovaTheme.spacingS
                anchors.verticalCenter: parent.verticalCenter
                spacing: 4
                NovaBtn {
                    objectName: "commandRowMerged_" + bk.id
                    text: "合订本"
                    size: "sm"
                    variant: "outlined"
                    disable: (bk.mergedExists === true) || root.gateRunning
                    onClicked: root.runGateDirect("buildbook", bk.id)
                }
                NovaBtn {
                    objectName: "commandRowPdf_" + bk.id
                    text: "PDF"
                    size: "sm"
                    variant: "outlined"
                    disable: root.gateRunning
                    onClicked: root.runGateDirect("buildpdf", bk.id)
                }
                NovaBtn {
                    objectName: "commandRowDocx_" + bk.id
                    text: "DOCX"
                    size: "sm"
                    variant: "outlined"
                    disable: root.gateRunning
                    onClicked: root.runGateDirect("builddocx", bk.id)
                }
            }

            Accessible.role: Accessible.Button
            Accessible.name: "《" + (bk.title || "") + "》 " + (bk.id || "") + "，含合订本 / PDF / DOCX 三枚按钮"
            Accessible.description: "点该行选中此书；点右侧按钮直接出对应格式"
        }
    }
}
