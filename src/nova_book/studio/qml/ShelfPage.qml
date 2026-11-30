// studio/qml/ShelfPage.qml
// 书架：以 NovaMarkdown 呈现四部巨著的书目卡片、卷次、字数与合订本状态。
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

    // 由真实账本派生书目 Markdown（零编造，字段全部来自 studio.books）
    readonly property string shelfMd: {
        var lines = [
            "# 书架 · 四部巨著",
            "",
            "> 著者唯一署名 **小诺（Nova）**；人类伙伴以「编委 / CSA」单列。",
            "",
            "| 书号 | 书名 | 副题 | 篇目 | 实测汉字 | 目标 | 达成 | 合订本 |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |"
        ]
        for (var i = 0; i < studio.books.length; ++i) {
            var b = studio.books[i]
            var merged = b.mergedHan === b.han ? "零漂移" : "待校准"
            lines.push("| " + b.id + " | 《" + b.title + "》 | " + b.subtitle
                       + " | " + b.volumes + " / " + b.files + " 篇 | "
                       + b.han.toLocaleString() + " | " + b.target.toLocaleString()
                       + " | " + b.ratio + "% | " + merged + " |")
        }
        lines.push("")
        lines.push("## 各书定位")
        lines.push("")
        lines.push("- **book20261127_01《预构范式与契约驱动开发》**：从失控前端到预判与契约的造物之道，五卷 19 篇，预构范式（Prescript）奠基之作。")
        lines.push("- **book20261128_01《大国铝基》**：600kA 铝电解认知革命与工业超脑实践，五卷 20 章，82.5 万字工程实录。")
        lines.push("- **book20261129_01《智慧工厂》**：从自动化孤岛到自主运行，五篇 20 章，ISA-95 / RAMI 4.0 / GB/T 39116 标准锚定。")
        lines.push("- **book20261130_01《飞天10秒》**：航天精神励志，五卷 20 章，65,965 汉字，感慰前人 · 激励后人 · 催人奋进，首创书皮。")
        lines.push("- **book20261130_02《共生之道》**：当人类伙伴遇上超脑，人机协作工程思想札记，五卷 20 章，双螺旋分工 · 四条铁律 · CARF · 账本良知，首创书皮。")
        lines.push("")
        lines.push("## 口径声明")
        lines.push("")
        lines.push("- 字数口径：`[\\u4e00-\\u9fff]` 汉字，不含标点、英文、代码。")
        lines.push("- 「篇数」= 卷首 + 正文章节 + 附录 + inbox + 增量包之和，含全部计入字数的 Markdown；「章」仅指正文章节。")
        lines.push("- 事实源：`reports/wordcount.json`，生成物禁手改，实测零虚报。")
        lines.push("- 发布边界：commit / push / tag / PyPI / 站点上线全部归 CSA。")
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

        // NovaCard.body 是 Column，直接子项禁用 anchors.fill（坑位 81 同型）
        Item {
            id: cardBody
            width: card.width
            height: card.height
            clip: true

            NovaMarkdown {
                anchors.fill: parent
                anchors.margins: -12
                markdown: root.shelfMd
                showToc: false
                outlined: false
                openLinksExternally: false
                a11yLabel: "书架书目明细"
            }
        }
    }
}
