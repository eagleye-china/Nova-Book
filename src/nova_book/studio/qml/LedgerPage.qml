// studio/qml/LedgerPage.qml
// 账本：唯一事实源 reports/wordcount.json 的字段说明 + 各书实测表 + 口径红线。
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

    readonly property string ledgerMd: {
        var lines = [
            "# 账本 · 唯一事实源",
            "",
            "> `reports/wordcount.json` —— 零虚报、零注水、不以字符数冒充字数。",
            "",
            "## 各书实测",
            "",
            "| 书号 | source_total | target | gap | reached | 合订本 | 篇数 |",
            "| --- | --- | --- | --- | --- | --- | --- |"
        ]
        for (var i = 0; i < studio.books.length; ++i) {
            var b = studio.books[i]
            lines.push("| " + b.id + " | " + b.han.toLocaleString() + " | "
                       + b.target.toLocaleString() + " | " + b.gap + " | "
                       + (b.reached ? "true" : "false") + " | "
                       + b.mergedHan.toLocaleString() + " | " + b.files + " |")
        }
        lines.push("")
        lines.push("| 指标 | 数值 |")
        lines.push("| --- | --- |")
        lines.push("| 合计汉字 | " + studio.metrics.totalHan.toLocaleString() + " |")
        lines.push("| 合计目标 | " + studio.metrics.totalTarget.toLocaleString() + " |")
        lines.push("| 整体达成率 | " + studio.metrics.ratio + "% |")
        lines.push("| 达标书数 | " + studio.metrics.reached + "/" + studio.metrics.bookCount + " |")
        lines.push("| 合订本一致 | " + studio.metrics.mergedOk + "/" + studio.metrics.bookCount + " |")
        lines.push("| 账本缺口 | " + studio.metrics.gap + " |")
        lines.push("")
        lines.push("## 字段契约")
        lines.push("")
        lines.push("- `source_total`：分卷源逐文件汉字数之和（`[\\u4e00-\\u9fff]` 口径）。")
        lines.push("- `target`：该书目标汉字数；`reached` 由 `--target` 硬门禁判定。")
        lines.push("- `gap`：合订本与分卷源的汉字差；0 表示零漂移。")
        lines.push("- `merged.han`：合订本 `articles/<book>_AllInOne.md` 实测汉字数。")
        lines.push("")
        lines.push("## 红线")
        lines.push("")
        lines.push("1. 生成物禁手改：`docs/`、`api/*.json`、清单/矩阵 md、`pyside-nova/PROMPT.md`。")
        lines.push("2. 先 `gen_component_list.py` 后 `gen_apidocs.py`，先闸门后投影。")
        lines.push("3. 账实不符必校准：用 `wordcount.py --write` 重派生，不手改 JSON。")
        lines.push("4. 发布归 CSA：commit / push / tag / PyPI / 站点不在工作室能力内。")
        return lines.join("\n")
    }

    NovaCard {
        id: card
        anchors.fill: parent
        anchors.margins: NovaTheme.spacingL
        flat: false
        elevated: true
        elevation: 2
        bordered: true

        Item {
            id: cardBody
            width: card.width
            height: card.height
            clip: true
            NovaMarkdown {
                anchors.fill: parent
                anchors.margins: -12
                markdown: root.ledgerMd
                showToc: false
                outlined: false
                openLinksExternally: false
                a11yLabel: "账本事实表"
            }
        }
    }
}
