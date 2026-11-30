// =============================================================================
// Nova-AIReport（显示名） / NovaAIReport（代码标识符）
// 铝电解 AI 报表表格组件骨架 — 本书第 11 章配套示例
//
// 命名约定：品牌显示名可含连字符 “Nova-AIReport”；代码标识符去连字符、
// 大驼峰为 NovaAIReport；Python 包名小写下划线 nova_ai_report。
//
// 依赖：QtQuick 6.x；Qt.labs.qmlmodels（TableModel）；Controls 2。
// Controls 2 无现成 Table 控件，表格由 TableView + delegate 自绘。
// =============================================================================

import QtQuick
import Qt.labs.qmlmodels
import QtQuick.Controls

Rectangle {
    id: root
    width: 960
    height: 480
    color: "#FFFFFF"

    // ---- 组件对外契约（API 冻结，破坏性变更走版本升级）----
    property var columns: []          // [{key, title, width}]
    property var rows: []             // 行数据，键与 columns.key 对齐
    property string title: "AI 报表"
    property var rowHighlight: null  // 可选：按行键高亮当前行
    signal rowActivated(var row)

    // 语义层单一事实来源：列口径来自 code/semantics/parameters.yaml
    TableModel {
        id: model
        property var cols: root.columns
        property var dataRows: root.rows
        keys: model.cols.map(function (c) { return c.key })

        function sync() {
            clear()
            for (var i = 0; i < dataRows.length; i++) {
                var rec = {}
                for (var j = 0; j < cols.length; j++)
                    rec[cols[j].key] = dataRows[i][cols[j].key]
                append(rec)
            }
        }
        onDataRowsChanged: sync()
    }

    // ---- 表头 ----
    HorizontalHeaderView {
        id: header
        syncView: table
        width: parent.width
        height: 36
        delegate: Label {
            text: model.title
            font.bold: true
            padding: 8
        }
    }

    // ---- 表体 ----
    TableView {
        id: table
        anchors.top: header.bottom
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        clip: true
        model: model
        columnWidthProvider: function (col) {
            return root.columns.length > col ? root.columns[col].width : 160
        }

        delegate: Rectangle {
            required property var model
            required property int row
            required property int column
            required property string key
            height: 40
            width: table.columnWidthProvider(column)
            color: root.rowHighlight && root.rowHighlight(row)
                   ? "#FFF3E0" : (row % 2 === 0 ? "#FAFAFA" : "#FFFFFF")

            Label {
                anchors.left: parent.left
                anchors.verticalCenter: parent.verticalCenter
                anchors.leftMargin: 8
                text: parent.model[parent.key]
                elide: Text.ElideRight
            }

            MouseArea {
                anchors.fill: parent
                onClicked: root.rowActivated(root.rows[parent.row])
            }
        }
    }
}
