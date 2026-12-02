// src/nova_book/studio/qml/CommandPage.qml
// 编书指挥中心（工作室默认首页）· 三道工序（CSA 11-29 14:32 拍板）：
//   ① 编书 —— 下达编书指令，指令单以 Markdown 呈现
//   ② 校书台 —— 巡架稽核：md_checker 设施巡检 + 编书进度情况，结果以 Markdown 呈现
//   ③ 出书 —— build_book 合订成书，结果以 Markdown 呈现
// 〔史料 11-29：每行 = 一张 NovaCard（整行宽），行内「左操作面板 + 右 NovaMarkdown
//   报表」，三行垂直堆叠、行间 spacingM。11-30 17:28 已改为三标签页（见下条），不回改。〕
// 三页各自独立报表（draftMd / auditMd / publishMd）与状态胶囊，loadResult 按 gateId 分流。
//
// CSA 11-29 15:04 打磨（本轮）：三个状态标签从「卡片右上角横条」改为
// 「右边缘细长竖排状态条」，并删掉每行顶部 26px 标题行，让出约 100px 垂直空间
// 全数还给表单 / 报表。工序名由报表内既有的 Markdown 大标题承重，图标移入竖条，
// 信息零丢失。竖条在 root 层按 cmdCol + rowN 坐标定位，不进任何一行的布局流，
// 故不占垂直高度；NovaCardSection 仍作唯一内容分区，零手写卡片包装。
//
// CSA 11-29 16:12 打磨：① 按钮行并入「封皮首创」NovaCheckbox（指令单新增封皮要素）；
// ② 校书台三书改「书名在上、字数 / 进度条 / 达标在下」并收窄，腾出横向空间加
// 封皮图片轮播（NovaCarousel）。CSA 16:15 确认封面走 qrc 内存资源：make_covers.py
// 从 CSA 原图派生缩略图进 resources/images/，运行时只读 qrc:/，零磁盘读取。
//
// CSA 11-29 16:46 改判：① 「封皮首创」默认勾选（每部书都由小诺创建主封皮）；
// ② 封皮收束为「一书一封皮」（T52 现行 6 张，随书数增长）（book2026XXXX_XX ↔ cover2026XXXX_XX 同名对应，见 COVER_SOURCES），
//    每张明确对应一部书籍，书名由 studio.covers[].bookTitle 标注；
// ③ **轮播根因修复**：NovaCarousel 受控（坑位 22）只 emit updateModelValue、
//    不自写 modelValue，宿主缺写回 → currentIndex 恒 0、strip 永不平移，
//    表现即「轮播没有实现轮播」。补 onUpdateModelValue 写回 + 上方《书名》标注
//    + 底部显式 ‹ 页码 › 按钮，切换才真正可见可控（库组件 34px 圆钮遮封面，已关）。
//
// CSA 11-29 19:22 改判（订书流水线）：「下达编书指令」不再直接改报表了事，
// 而是 ① 生成指令单 md → ② 弹 NovaDialog 以 NovaMarkdown 预览（二次确认）→
// ③ 点「确定并下单」才由 studio.placeOrder 原子写盘 directives/order<ts>.md；
// 取消 / ESC / 点遮罩一律零落盘 → ④ 小诺监视目录，登记 + 著书骨架 + 台账回报。
// 原「指令单只在内存呈现、不落盘」口径由本轮 CSA 授权覆盖（史料不回改，另立条目）。
//
// 库组件优先（Dogfooding）：NovaCard / NovaCardSection / NovaInput / NovaBtn /
// NovaCheckbox / NovaCarousel / NovaCarouselSlide / NovaChip / NovaIcon /
// NovaMarkdown / NovaRow / NovaCol / NovaDialog / NovaTheme / NovaTabs /
// NovaTab / NovaTabPanels / NovaTabPanel；
// 〔史料 11-29 15:04：竖条曾是工作室特定展示元素，用 NovaTheme 令牌绘制。
//   11-30 17:28 三标签页改造后已退场，见下条，史料不回改。〕
// 边界：订单产物只写 directives/，不写 books/、不计入三书汉字账本、零发布动作（归 CSA）。
//
// ══ CSA 11-30 17:28 授权覆盖（「把咱们的工作室美化一下，建议将这三部分
//    隔离为三个 NovaTab，或是更好的实现，任务交给你了」）════════════════
// 旧「垂直三行三工序」（11-29 14:32 拍板）与「右边缘细长竖排状态条」
// （11-29 15:04 拍板）由本轮 CSA 明示授权覆盖，**史料不回改、另立本条**：
//   ① 三道工序隔离为三个标签页 —— 库组件 NovaTabs（3 × NovaTab）+
//      NovaTabPanels（3 × NovaTabPanel 条带平移），同一受控键
//      root.activeStep 双向同步；任一时刻只呈现一道工序，面板全高
//      （旧三行各约 150~230px → 现约 560~640px，表单 / 报表不再互相挤）。
//   ② 三根右边缘竖条退场，状态改为每面板头部的横向 NovaChip 胶囊；
//      setChip 的 filled / outlined 恒互斥判据原样保留；三份独立报表
//      draftMd / auditMd / publishMd 与按 gateId 分流逻辑零改动。
//   ③ 顺带美化：表单行高 56→64、按钮行 32→40、封皮轮播 116→168、
//      进度条 64→96、出书选书由 5 钮挤一行改竖排列表、③ 初始报表补
//      七书合订本清单（T52 由 5→6、T60 由 6→7 校准）；每面板新增「工序标题 + 副题 + 状态胶囊」头部，
//      工序名不再只靠报表内 Markdown 大标题承重。
//   ④ 全部 objectName / 函数名 / 属性名保持兼容，自检口径按新结构真实
//      重写（verify_studio.py §22），禁以放宽断言圆场。
//   ⑤ 账实校准：所有「本行右侧 / 对应行」文案改「本页右侧 / 对应页」。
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

    // ── 三页各自独立的 Markdown 报表（结果就近以 md 显示）────────
    property string draftMd: (
        "# 编书指挥中心 · ① 编书\n\n"
        + "> 小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）\n\n"
        + "在左侧填写书名 / 目标字数 / 著者 / 卷篇结构 / 要求描述，点「下达编书指令」，\n"
        + "生成的**指令单**即在本页右侧以 Markdown 呈现。\n\n"
        + "## 填写示例\n\n"
        + "- 书名：`智慧工厂`　·　目标字数：`100000`\n"
        + "- 著者：`小诺（Nova）`（唯一署名）　·　卷 / 篇结构：`五卷 · 20 章`\n"
        + "- 要求描述：`准确 · 正确 · 极致`\n"
        + "- 「封皮首创」**默认勾选**：小诺为每部书创建主封皮（著书日期_序号）；\n"
        + "  不勾选则沿用既有封皮。\n\n"
        + "## 三道工序\n\n"
        + "- **① 编书**：下达编书指令（本页）。\n"
        + "- **② 校书台**：`md_checker.py --all` 巡架 + 编书进度情况，结果以 md 显示。\n"
        + "- **③ 出书**：`build_book.py` 合订成书，结果以 md 显示。\n\n"
        + "## 边界\n\n"
        + "- 指令单先在 NovaDialog 里以 Markdown 预览，**点「确定并下单」才落盘**为\n"
        + "  `directives/orderYYYYMMDDhhmmss.md`；取消 / ESC / 点遮罩一律**零落盘**。\n"
        + "- 小诺监视 `directives/`，发现新订单即登记、著书（工单骨架），台账 `registry.json`。\n"
        + "- 订单产物不写 `books/`、不计入正式书目汉字账本；commit / push / tag / PyPI / 站点全部归 CSA。\n"
    )
    property string auditMd: ""
    property string publishMd: (
        "# ③ 出书 · 合订成书\n\n"
        + "> 对应 `scripts/build_book.py`，结果在本页右侧以 Markdown 呈现。\n\n"
        + "## 操作\n\n"
        + "1. 左侧选书（book20261127_01 / book20261128_01 / book20261129_01 / book20261130_01 / book20261130_02 / book20261130_03 / book20261201_01）。\n"
        + "2. 点「合订本构建 · 预演」查看将执行的命令与边界。\n"
        + "3. **二次确认**「确认执行」后才会真正运行 `build_book.py --fast --no-docx`。\n\n"
        + "## 边界\n\n"
        + "- 只写本地合订本生成物（零漂移即无变更），不触 PDF / DOCX。\n"
        + "- **零发布动作**：commit / push / tag / PyPI / 站点全部归 CSA。\n"
    )
    property string activeGate: ""
    property bool buildArmed: false
    property string buildBook: "book20261127_01"
    property int directiveCount: 0
    property bool coverFirst: true    // 封皮首创（CSA 16:46 默认勾选）· 每部书都由小诺创建主封皮
    // 三标签页受控键（CSA 11-30 17:28）：NovaTabs 与 NovaTabPanels 共用，
    // 两库组件都只 emit updateModelValue（坑位 22），由宿主写回本属性。
    property string activeStep: "draft"   // "draft" | "audit" | "publish"
    // 五条 NovaSplitter 的受控尺寸（percent；组件只 emit updateModelValue，宿主写回）
    property real draftSplitPct: 46     // ① 编书：表单 | 指令单报表
    property real auditSplitPct: 64     // ② 校书台 L1：左两列区 | 右列(进度报表)
    property real auditInnerPct: 45     // ② 校书台 L2：左列(1+2 上下) | 中列(3 封皮)
    property real auditLeftPct: 58      // ② 校书台 L3：① 书列表(上) | ② 巡架稽核(下)
    property real publishSplitPct: 46   // ③ 出书：选书+确认 | 构建报表

    // 订书单二次确认（CSA 19:22）：打开对话框瞬间快照要素，确认时用快照，
    // 杜绝「对话框期间表单被改」造成的下单内容与预览不一致。
    property string pendingTitle: ""
    property string pendingWords: ""
    property string pendingAuthor: ""
    property string pendingShape: ""
    property string pendingDesc: ""
    property bool pendingCoverFirst: true
    property string lastOrderId: ""

    // 校书台初始报表 = 编书进度情况（账本 reports/wordcount.json 派生，零编造）。
    // Component.onCompleted 里拼 GFM 表格；点「设施巡检」后由 loadResult 换成巡检结果。
    Component.onCompleted: {
        var lines = [
            "# ② 校书台 · 编书进度情况\n\n",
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
        lines.push("\n合计 **" + studio.metrics.totalHan.toLocaleString() + "** 汉字 · 达标 "
                   + studio.metrics.reached + "/" + studio.metrics.bookCount
                   + " · 合订本一致 " + studio.metrics.mergedOk + "/" + studio.metrics.bookCount
                   + " · 账本缺口 **" + studio.metrics.gap + "**。\n\n")
        lines.push("## 巡架稽核\n\n")
        lines.push("- 点左侧「设施巡检」执行 `md_checker.py --all`：空壳 / 标题层级 / 表格合法性。\n")
        lines.push("- 巡检只读，不改账本、不发布；结果**就在本页**以 Markdown 呈现。\n")
        root.auditMd = lines.join("")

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
    }

    // 状态竖条：filled / outlined 两态恒互斥。竖条自绘同样遵守 NovaChip 的
    // 色彩优先级教训（outlined > filled、前景只看 filled），杜绝亮色下
    // 「透明底 + 白字」隐形（11-29 亮色截图实测）。统一由此函数切换。
    function setChip(chip, txt, c, isFilled) {
        chip.text = txt
        chip.tint = c
        chip.filled = isFilled
        chip.outlined = !isFilled
    }

    // 供 Main.qml 的 Connections 回调（与 toolbench 共用同一条 gateFinished 信号链）。
    // 按 gateId 分流到对应页的报表，避免三页结果互相污染、也避免工具台门禁串页。
    function loadResult(gateId, md, ok) {
        if (gateId === "facility") {
            root.activeGate = gateId
            root.auditMd = md
            root.setChip(auditChip, "巡检·" + (ok ? "PASS" : "FAIL"),
                         ok ? NovaTheme.positive : NovaTheme.negative, true)
        } else if (gateId === "buildbook") {
            root.activeGate = gateId
            root.publishMd = md
            root.setChip(publishChip, "出书·" + (ok ? "PASS" : "FAIL"),
                         ok ? NovaTheme.positive : NovaTheme.negative, true)
        }
    }

    // 用户输入安全嵌入 Markdown 列表（避免换行 / 管道符破坏结构）
    function esc(s) {
        return String(s === undefined || s === null ? "" : s)
            .replace(/\\/g, "\\\\")
            .replace(/\r/g, " ")
            .replace(/\n/g, " ")
            .replace(/\|/g, "\\|")
            .trim()
    }

    function resetForm() {
        fTitle.modelValue = ""
        fWords.modelValue = ""
        fAuthor.modelValue = "小诺（Nova）"
        fShape.modelValue = ""
        fDesc.modelValue = ""
        root.coverFirst = true       // 复位回默认态：封皮首创默认勾选
    }

    function buildDirective() {
        var title = root.esc(fTitle.modelValue)
        var words = root.esc(fWords.modelValue)
        var author = root.esc(fAuthor.modelValue)
        var shape = root.esc(fShape.modelValue)
        var desc = root.esc(fDesc.modelValue)
        if (title === "") {
            root.draftMd = "# 指令未下达\n\n> 书名为必填项，请先在 ① 编书页填写书名后再下达。"
            root.setChip(draftChip, "待填写", NovaTheme.warning, false)
            return
        }
        root.directiveCount += 1
        // 对话框打开瞬间快照要素：确认时用快照下单，杜绝预览与落盘内容不一致。
        root.pendingTitle = title
        root.pendingWords = words
        root.pendingAuthor = author
        root.pendingShape = shape
        root.pendingDesc = desc
        root.pendingCoverFirst = root.coverFirst
        var d = "# 编书指令单 · 第 " + root.directiveCount + " 号\n\n"
            + "> 出版社：小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）\n\n"
            + "## 一、指令要素\n\n"
            + "- **书名**：《" + title + "》\n"
            + "- **目标字数**：" + (words === "" ? "（未指定）" : words + " 汉字") + "\n"
            + "- **著者**：" + (author === "" ? "小诺（Nova）" : author) + "\n"
            + "- **卷 / 篇结构**：" + (shape === "" ? "（未指定）" : shape) + "\n"
            + "- **要求描述**：" + (desc === "" ? "（未指定）" : desc) + "\n"
            + "- **封皮**：" + (root.coverFirst
                ? "首创封皮（默认勾选 · 为本书创建主封皮）" : "沿用既有封皮（未勾选）") + "\n\n"
            + "## 二、二次确认（NovaDialog）\n\n"
            + "- 本指令单已在对话框以 Markdown 预览；**点「确定并下单」才写盘**。\n"
            + "- 取消 / ESC / 点遮罩 → **零落盘**，可继续修改表单。\n"
            + "- 落盘位置：`directives/orderYYYYMMDDhhmmss.md`（同秒自动加 `_2`，绝不覆盖）。\n\n"
            + "## 三、订书流水线\n\n"
            + "1. 小诺监视 `directives/`，发现新订单 → 登记 `registered`。\n"
            + "2. 著书骨架 → `directives/work/<order_id>/`（`drafted`）。\n"
            + "3. 台账 `directives/registry.json` 置 `done`，回执回本页报表。\n\n"
            + "## 四、边界\n\n"
            + "- 订单产物**不写 `books/`**：三书已封版，汉字计入 **0**，`wordcount.py` 账本零漂移。\n"
            + "- 著书产物是**著作工单骨架**（著作计划 / 章节规划 / 卷首规划），不是正文；\n"
            + "  正式正文著述须 CSA 授权（会动 `books/` 与合订本账本）。\n"
            + "- commit / push / tag / PyPI / 站点全部归 CSA。\n"
        root.draftMd = d
        root.setChip(draftChip, "待确认", NovaTheme.warning, false)
        root.openDirectiveDialog()
    }

    // 对话框正文用库组件 NovaMarkdown 渲染指令单 md（Dogfooding）。
    // 固定尺寸避免 Loader 在 Column 里隐式高度塌陷；完整指令单仍在本页右侧报表。
    Component {
        id: directivePreview
        NovaMarkdown {
            width: 470
            height: 300
            markdown: root.draftMd
            showToc: false
            outlined: false
            openLinksExternally: false
            a11yLabel: "编书指令单预览"
        }
    }

    function openDirectiveDialog() {
        NovaDialog.show({
            title: "编书指令单 · 二次确认",
            message: "确认后将写入 directives/order<时间戳>.md；取消 / ESC / 点遮罩均不落盘。",
            contentDelegate: directivePreview,
            ok: { label: "确定并下单", variant: "filled" },
            cancel: "返回修改",
            focus: "cancel",         // 默认焦点落「返回修改」，防误按 Enter 直接下单
            persistent: false,
            onDismiss: function(reason) {
                if (reason === "ok")
                    root.submitOrder()
                else if (reason === "cancel" || reason === "backdrop" || reason === "escape")
                    root.cancelOrder()
                // reason === "api"：程序化关闭（如自检 closePopups），不改报表、零落盘
            }
        })
    }

    function submitOrder() {
        var oid = studio.placeOrder(root.pendingTitle, root.pendingWords,
                                    root.pendingAuthor, root.pendingShape,
                                    root.pendingDesc, root.pendingCoverFirst)
        if (oid === "") {
            root.draftMd = "# 下单失败\n\n> 订书单未落盘，请检查 `directives/` 目录权限后重试。"
            root.setChip(draftChip, "下单失败", NovaTheme.negative, true)
            return
        }
        root.lastOrderId = oid
        root.draftMd = "# 订书单已下达 · " + oid + "\n\n"
            + "> 二次确认后落盘 `directives/" + oid + ".md`；取消 / ESC / 点遮罩均零落盘。\n\n"
            + "## 要素（快照）\n\n"
            + "- **书名**：《" + root.pendingTitle + "》\n"
            + "- **目标字数**：" + (root.pendingWords === "" ? "（未指定）" : root.pendingWords) + "\n"
            + "- **著者**：" + root.pendingAuthor + "\n"
            + "- **封皮**：" + (root.pendingCoverFirst ? "首创封皮" : "沿用既有封皮") + "\n\n"
            + "## 后续（小诺自动执行）\n\n"
            + "- 监视 `directives/` → 登记 `registered` → 著书骨架 `drafted` → 台账 `done`。\n"
            + "- 产物 `directives/work/" + oid + "/`，**不计入三书汉字账本**、不写 `books/`、零发布。\n\n"
            + studio.orders.table_md
        root.setChip(draftChip, "已下单 · 待受理", NovaTheme.warning, false)
    }

    function cancelOrder() {
        root.draftMd = "# 指令未下达 · 已取消\n\n"
            + "> 对话框选择「返回修改」/ ESC / 点遮罩：**零落盘**，未生成任何订书单。\n\n"
            + "可继续修改表单，再点「下达编书指令」重新预览。\n\n"
            + studio.orders.table_md
        root.setChip(draftChip, "已取消", NovaTheme.textMuted, false)
    }

    function loadOrderResult(oid, md, ok) {
        root.lastOrderId = oid
        root.draftMd = "# 订书回执 · " + oid + "\n\n" + md
        root.setChip(draftChip, ok ? "已受理 · 已著书" : "处理中",
                     ok ? NovaTheme.positive : NovaTheme.warning, true)
    }

    function armBuild() {
        if (root.buildArmed) {
            root.buildArmed = false
            studio.runGate("buildbook", root.buildBook)
            return
        }
        root.buildArmed = true
        root.publishMd = (
            "# ③ 出书 · 合订本构建 · 待确认\n\n"
            + "> 将执行 `build_book.py --book " + root.buildBook + " --fast --no-docx`。\n\n"
            + "- 重生成指定书的合订本（**本地生成物**，零漂移即无变更）\n"
            + "- 不触 PDF / DOCX；**零发布动作**（commit / push / tag / PyPI / 站点归 CSA）\n\n"
            + "再次点击「确认执行」后才会真正运行，结果在本页右侧以 Markdown 呈现。\n"
        )
        root.setChip(publishChip, "构建·待确认", NovaTheme.warning, false)
    }

    // ── 三标签页（CSA 11-30 17:28 授权覆盖）────────────────────
    // 旧「垂直三行 + 高度显式分配（unit / rowH / rowS）」与「右侧竖排状态条
    // 占位 railGap」见文件头史料条目，不回改。
    // 现结构：顶部 NovaTabs（3 × NovaTab）+ 下方 NovaTabPanels
    //（3 × NovaTabPanel，条带平移）。同一受控键 root.activeStep 双向同步；
    // 三个面板常驻不销毁，故三份报表 / 三个状态胶囊 / 全部 objectName 在
    // 离屏 findChild 中始终可寻址 —— 切页只改可见工序，零状态丢失。
    ColumnLayout {
        id: cmdCol
        anchors.fill: parent
        anchors.margins: NovaTheme.spacingL
        spacing: NovaTheme.spacingM

        // ── 工序标签条（NovaTabs 库组件；激活态由宿主写回 activeStep）──
        NovaCard {
            id: tabCard
            objectName: "commandTabCard"
            Layout.fillWidth: true
            Layout.preferredHeight: 62
            flat: true
            elevated: false
            bordered: true

            NovaCardSection {
                width: tabCard.width
                height: tabCard.height
                padding: 6

                RowLayout {
                    width: parent.width
                    height: parent.height
                    spacing: NovaTheme.spacingM

                    NovaTabs {
                        id: stepTabs
                        objectName: "commandStepTabs"
                        Layout.fillWidth: true
                        Layout.preferredHeight: 48
                        align: "justify"
                        narrowIndicator: true
                        activeColor: NovaTheme.primary
                        indicatorColor: NovaTheme.primary
                        activeBgColor: Qt.rgba(NovaTheme.primary.r, NovaTheme.primary.g,
                                               NovaTheme.primary.b, 0.10)
                        a11yLabel: "编书三道工序"
                        modelValue: root.activeStep
                        onUpdateModelValue: function(name) { root.activeStep = String(name) }

                        NovaTab {
                            name: "draft"
                            label: "① 编书 · 下达指令"
                            icon: win.iconPath("directive")
                            noCaps: true
                            a11yLabel: "编书工序"
                        }
                        NovaTab {
                            name: "audit"
                            label: "② 校书台 · 巡架稽核"
                            icon: win.iconPath("scan")
                            noCaps: true
                            a11yLabel: "校书台工序"
                        }
                        NovaTab {
                            name: "publish"
                            label: "③ 出书 · 合订成书"
                            icon: win.iconPath("book")
                            noCaps: true
                            a11yLabel: "出书工序"
                        }
                    }

                    // 工序推进指示：三段圆点，当前工序高亮（与标签同源，零编造）
                    Row {
                        spacing: 6
                        Layout.alignment: Qt.AlignVCenter
                        Repeater {
                            model: ["draft", "audit", "publish"]
                            delegate: Rectangle {
                                required property var modelData
                                width: 8
                                height: 8
                                radius: 4
                                color: root.activeStep === modelData
                                       ? NovaTheme.primary : NovaTheme.outline
                            }
                        }
                    }
                    Text {
                        Layout.alignment: Qt.AlignVCenter
                        text: "编 → 校 → 出 · 各自独立报表"
                        font.family: NovaTheme.fontFamily
                        font.pixelSize: NovaTheme.fontXS
                        color: NovaTheme.textMuted
                    }
                }
            }
        }

        // ── 三工序面板（条带平移；面板常驻，切页不销毁）──
        // 外层 clip 为双保险：NovaTabPanels 自身 clip 在 Qt 6.12 下对带
        // shader effect 的 NovaIcon 不生效，条带右侧会露出下一面板头部图标
        // 约 20px（真机截图实测）。实测外层 Item 的 clip 同样拦不住该
        // shader 子项 → 最终由各 NovaTabPanel 的 opacity 绑定（非激活面板
        // 不绘制，但仍参与布局、几何不塌成 0）彻底消除残影；库组件零改动，面板对象仍常驻不销毁。
        Item {
            id: panelsClip
            objectName: "commandPanelsClip"
            Layout.fillWidth: true
            Layout.fillHeight: true
            clip: true

            NovaTabPanels {
                id: stepPanels
                objectName: "commandStepPanels"
                anchors.fill: parent
                animated: false   // 条带不做平移：非激活面板 opacity=0，切换即呈现
                modelValue: root.activeStep
                onUpdateModelValue: function(name) { root.activeStep = String(name) }

                NovaTabPanel {
                    name: "draft"
                    opacity: root.activeStep === "draft" ? 1 : 0
                    objectName: "commandPanelDraft"

                    // ═══════════════ ① 编书 ═══════════════
                    NovaCard {
                        id: row1
                        objectName: "commandRow1"
                        anchors.fill: parent
                        flat: false
                        elevated: true
                        elevation: 1
                        bordered: true

                        NovaCardSection {
                            width: row1.width
                            height: row1.height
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
                                        icon: win.iconPath("directive")
                                        size: 22
                                        color: NovaTheme.primary
                                        monochrome: false
                                        a11yLabel: "编书工序图标"
                                    }
                                    Text {
                                        text: "① 编书 · 编书指挥中心"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontL
                                        font.weight: Font.DemiBold
                                        color: NovaTheme.textColor
                                    }
                                    Text {
                                        Layout.fillWidth: true
                                        Layout.leftMargin: NovaTheme.spacingM
                                        text: "填写书名 / 目标字数 / 著者 / 卷篇结构 / 要求描述，下达指令单"
                                        font.family: NovaTheme.fontFamily
                                        font.pixelSize: NovaTheme.fontXS
                                        color: NovaTheme.textMuted
                                        elide: Text.ElideRight
                                    }
                                    NovaChip {
                                        id: draftChip
                                        objectName: "commandDraftChip"
                                        text: "待下达"
                                        tint: NovaTheme.primary
                                        filled: false
                                        outlined: true
                                        a11yLabel: "编书状态"
                                    }
                                }
                                Rectangle {
                                    Layout.fillWidth: true
                                    Layout.preferredHeight: 1
                                    color: NovaTheme.outline
                                }

                                NovaSplitter {
                                    id: draftSplit
                                    objectName: "commandDraftSplit"
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                    horizontal: true                 // 竖直分隔条：左操作 | 右报表
                                    unit: "percent"
                                    modelValue: root.draftSplitPct
                                    limits: [280, 0]
                                    separatorAriaLabel: "编书表单与指令单报表分隔条"
                                    a11yLabel: "编书分栏"
                                    onUpdateModelValue: function(v) { root.draftSplitPct = v }

                                    before: Item {
                                        anchors.fill: parent
                                        ColumnLayout {
                                            anchors.fill: parent
                                            spacing: NovaTheme.spacingS

                                            // 表单网格（CSA 17:47）：改用库组件 NovaRow + NovaCol
                                            // 12 栅格（对标 Quasar Flex Grid 的 row / col / gutter），
                                            // 两列各 cols:6 + gutter:6 作列间距（gutter 是四周内边距，
                                            // 故行高 64 = 输入区 52 + 上下各 6，面板全高后放大一级）；第三行 cols:12 整行。
                                            // 5 个 NovaInput 统一 stackLabel:true（NovaField 已有属性，
                                            // label 恒浮起），消除「著者有值浮起 / 其余空值居中」的
                                            // 高低不平 —— 框高 implicitHeight 全部一致、基线对齐。
                                            NovaRow {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 64
                                                spacing: 0
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fTitle
                                                        objectName: "directiveTitle"
                                                        anchors.fill: parent
                                                        a11yLabel: "书名"
                                                        label: "书名（必填）"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        modelValue: ""
                                                    }
                                                }
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fWords
                                                        anchors.fill: parent
                                                        a11yLabel: "目标字数"
                                                        label: "目标字数（汉字）/页数"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        type: "int"
                                                        modelValue: ""
                                                    }
                                                }
                                            }
                                            NovaRow {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 64
                                                spacing: 0
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fAuthor
                                                        anchors.fill: parent
                                                        a11yLabel: "著者"
                                                        label: "著者"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        modelValue: "小诺（Nova）"
                                                    }
                                                }
                                                NovaCol {
                                                    cols: 6; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fShape
                                                        anchors.fill: parent
                                                        a11yLabel: "卷篇结构"
                                                        label: "卷 / 篇结构"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        modelValue: ""
                                                    }
                                                }
                                            }
                                            NovaRow {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 64
                                                spacing: 0
                                                NovaCol {
                                                    cols: 12; height: 64; gutter: 6
                                                    NovaInput {
                                                        id: fDesc
                                                        anchors.fill: parent
                                                        a11yLabel: "要求描述"
                                                        label: "要求描述（准确 · 正确 · 极致）"
                                                        standout: true
                                                        rounded: true
                                                        stackLabel: true
                                                        type: "textarea"
                                                        modelValue: ""
                                                    }
                                                }
                                            }
                                            // 面板全高后，表单与按钮之间的留白改「工序速览」卡
                                            //（与右侧 draftMd 同源，零编造），消除大片空白观感。
                                            NovaCard {
                                                id: hintCard
                                                objectName: "commandFormHint"
                                                Layout.fillWidth: true
                                                Layout.fillHeight: true
                                                flat: true
                                                elevated: false
                                                bordered: true

                                                NovaCardSection {
                                                    width: hintCard.width
                                                    height: hintCard.height
                                                    padding: NovaTheme.spacingM
                                                    ColumnLayout {
                                                        width: parent.width
                                                        height: parent.height
                                                        spacing: NovaTheme.spacingS
                                                        Text {
                                                            text: "工序速览"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontM
                                                            font.weight: Font.DemiBold
                                                            color: NovaTheme.textColor
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "① 编书 · 指令单经 NovaDialog 二次确认后落盘"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontS
                                                            color: NovaTheme.textColor
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "② 校书台 · md_checker 巡架 + 编书进度台账"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontS
                                                            color: NovaTheme.textColor
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "③ 出书 · 合订本二次确认，只写本地生成物"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontS
                                                            color: NovaTheme.textColor
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Rectangle {
                                                            Layout.fillWidth: true
                                                            Layout.preferredHeight: 1
                                                            color: NovaTheme.outline
                                                        }
                                                        Text {
                                                            Layout.fillWidth: true
                                                            text: "边界：订单不写 books/、不计入汉字账本；"
                                                                  + "commit / push / tag / PyPI / 站点全部归 CSA。"
                                                            font.family: NovaTheme.fontFamily
                                                            font.pixelSize: NovaTheme.fontXS
                                                            color: NovaTheme.textMuted
                                                            wrapMode: Text.Wrap
                                                        }
                                                        Item { Layout.fillHeight: true }
                                                    }
                                                }
                                            }

                                            // CSA 16:12：封皮首创勾选框并入「下达编书指令 / 重置」同一行。
                                            // NovaCheckbox 只发信号不自写（坑位 22），由宿主写回 root.coverFirst；
                                            // modelValue 绑定 root.coverFirst，resetForm 一并复位。
                                            RowLayout {
                                                Layout.fillWidth: true
                                                Layout.preferredHeight: 40
                                                spacing: NovaTheme.spacingS
                                                NovaBtn {
                                                    Layout.fillWidth: true
                                                    text: "下达编书指令"
                                                    variant: "filled"
                                                    size: "sm"
                                                    onClicked: root.buildDirective()
                                                }
                                                NovaBtn {
                                                    text: "重置"
                                                    variant: "outlined"
                                                    size: "sm"
                                                    onClicked: root.resetForm()
                                                }
                                                NovaCheckbox {
                                                    id: coverFirstBox
                                                    objectName: "commandCoverFirst"
                                                    Layout.alignment: Qt.AlignVCenter
                                                    label: "封皮首创"
                                                    a11yLabel: "封皮首创"
                                                    dense: true
                                                    tint: NovaTheme.primary
                                                    modelValue: root.coverFirst
                                                    onValueChanged: function(v) { root.coverFirst = Boolean(v) }
                                                }
                                            }
                                        }
                                    }
                                    after: Item {
                                        anchors.fill: parent
                                        NovaCard {
                                            id: report1
                                            objectName: "commandDraftReport"
                                            anchors.fill: parent
                                            flat: true
                                            elevated: false
                                            bordered: true

                                            NovaCardSection {
                                                width: report1.width
                                                height: report1.height
                                                padding: 8
                                                Item {
                                                    width: parent.width
                                                    height: parent.height
                                                    clip: true
                                                    NovaMarkdown {
                                                        anchors.fill: parent
                                                        anchors.margins: -8
                                                        markdown: root.draftMd
                                                        showToc: false
                                                        outlined: false
                                                        openLinksExternally: false
                                                        a11yLabel: "编书指令单报表"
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

                NovaTabPanel {
                    name: "audit"
                    opacity: root.activeStep === "audit" ? 1 : 0
                    objectName: "commandPanelAudit"

                    // ═══════════════ ② 校书台（巡架 · 稽核 · 编书进度）═══════════════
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
                                        icon: win.iconPath("scan")
                                        size: 22
                                        color: NovaTheme.primary
                                        monochrome: false
                                        a11yLabel: "校书台工序图标"
                                    }
                                    Text {
                                        text: "② 校书台 · 巡架稽核"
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
                                        a11yLabel: "校书台状态"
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
                                    horizontal: true                 // L1 竖直条：左两列区 | 右列(进度报表)
                                    unit: "percent"
                                    modelValue: root.auditSplitPct
                                    limits: [320, 0]
                                    separatorAriaLabel: "校书台左两列区与进度报表分隔条"
                                    a11yLabel: "校书台主分栏"
                                    onUpdateModelValue: function(v) { root.auditSplitPct = v }

                                    before: Item {
                                        anchors.fill: parent
                                        NovaSplitter {
                                            id: auditSplitInner
                                            objectName: "commandAuditSplitInner"
                                            anchors.fill: parent
                                            horizontal: true            // L2 竖直条：左列(1+2 上下) | 中列(3 封皮)
                                            unit: "percent"
                                            modelValue: root.auditInnerPct
                                            limits: [150, 0]
                                            separatorAriaLabel: "左列与封皮轮播分隔条"
                                            a11yLabel: "校书台三列内分栏"
                                            onUpdateModelValue: function(v) { root.auditInnerPct = v }

                                            before: Item {
                                                anchors.fill: parent
                                                NovaSplitter {
                                                    id: auditSplitLeft
                                                    objectName: "commandAuditSplitLeft"
                                                    anchors.fill: parent
                                                    horizontal: false    // L3 水平条：① 书列表(上) | ② 巡架稽核(下)
                                                    unit: "percent"
                                                    modelValue: root.auditLeftPct
                                                    limits: [170, 0]
                                                    separatorAriaLabel: "书列表与巡架稽核分隔条"
                                                    a11yLabel: "校书台左列上下分栏"
                                                    // CSA 12-01 21:19：L3 水平分离条视觉去掉（灰杠曾压住「巡架稽核」标题）。
                                                    // 厚度 1px + 全透明分离色，控件与五条 Splitter 契约零改动；
                                                    // 不用 disable —— 它会连带禁用整块 SplitView 内的巡检按钮。
                                                    separatorStyle: ({ "thickness": 1, "color": "transparent", "hoverColor": "transparent" })
                                                    onUpdateModelValue: function(v) { root.auditLeftPct = v }

                                                    before: Item {
                                                        anchors.fill: parent
                                                        // CSA 12-01 21:42：7 本书超出上槽高度时 ColumnLayout 不裁剪，
                                                        // 第 7 本会溢出到 after 槽与「巡架稽核」文字挤叠（存量问题）。
                                                        // 包 Flickable 裁剪 + 垂直滚动：书全保留、越界不叠字；
                                                        // 五条 Splitter 契约 / 控件 / 视觉去掉+1px 拍板 / 冻结面零改动。
                                                        Flickable {
                                                            anchors.fill: parent
                                                            clip: true
                                                            contentWidth: width
                                                            contentHeight: bookListCol.implicitHeight
                                                            ColumnLayout {
                                                                id: bookListCol
                                                                objectName: "commandBookList"
                                                                width: parent.width
                                                                spacing: 6

                                                            Repeater {
                                                                model: studio.books
                                                                delegate: ColumnLayout {
                                                                    required property var modelData
                                                                    Layout.fillWidth: true
                                                                    spacing: 6
                                                                    Text {
                                                                        objectName: "bookTitle" + modelData.id
                                                                        Layout.fillWidth: true
                                                                        text: "《" + modelData.title + "》"
                                                                        font.family: NovaTheme.fontFamily
                                                                        font.pixelSize: NovaTheme.fontM
                                                                        color: NovaTheme.textColor
                                                                        elide: Text.ElideRight
                                                                    }
                                                                    RowLayout {
                                                                        Layout.fillWidth: true
                                                                        spacing: NovaTheme.spacingS
                                                                        Text {
                                                                            objectName: "bookHan" + modelData.id
                                                                            text: modelData.han.toLocaleString() + " 字"
                                                                            font.family: NovaTheme.fontFamily
                                                                            font.pixelSize: NovaTheme.fontS
                                                                            color: NovaTheme.textMuted
                                                                        }
                                                                        // 三信息在书名下方「收窄」：进度条固定 64px、
                                                                        // 尾部 spacer 顶住，整组紧凑左对齐，不横铺整列。
                                                                        Rectangle {
                                                                            Layout.preferredWidth: 96
                                                                            Layout.preferredHeight: 7
                                                                            radius: 3.5
                                                                            color: NovaTheme.surfaceAlt
                                                                            border.width: 1
                                                                            border.color: NovaTheme.outline
                                                                            Rectangle {
                                                                                anchors.left: parent.left
                                                                                anchors.top: parent.top
                                                                                anchors.bottom: parent.bottom
                                                                                width: Math.min(parent.width, parent.width * modelData.ratio / 100)
                                                                                radius: 3.5
                                                                                color: modelData.accent
                                                                            }
                                                                        }
                                                                        NovaChip {
                                                                            objectName: "bookReached" + modelData.id
                                                                            text: modelData.reached ? "达标" : "未达标"
                                                                            dense: true
                                                                            filled: true
                                                                            tint: modelData.reached ? NovaTheme.positive : NovaTheme.negative
                                                                        }
                                                                        Item { Layout.fillWidth: true }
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
                                                            spacing: NovaTheme.spacingM
                                                            // CSA 12-01 21:51：撤销 21:48 的整组沉底——弹性空白回末尾，
                                                            // 书列表底边贴近巡检按钮（空白移到说明块下方，不在列表与按钮之间）。
                                                            NovaBtn {
                                                                Layout.fillWidth: true
                                                                text: "设施巡检 · md_checker --all"
                                                                variant: "filled"
                                                                size: "sm"
                                                                disable: win.gateBusy !== ""
                                                                onClicked: studio.runGate("facility")
                                                            }
                                                            Text {
                                                                Layout.fillWidth: true
                                                                text: "巡架稽核"
                                                                font.family: NovaTheme.fontFamily
                                                                font.pixelSize: NovaTheme.fontM
                                                                font.weight: Font.DemiBold
                                                                color: NovaTheme.textColor
                                                            }
                                                            Text {
                                                                Layout.fillWidth: true
                                                                text: "md_checker.py --all\n空壳 / 标题层级 / 表格合法性\n只读巡检，不改账本、不发布。"
                                                                font.family: NovaTheme.fontFamily
                                                                font.pixelSize: NovaTheme.fontS
                                                                color: NovaTheme.textMuted
                                                                wrapMode: Text.Wrap
                                                            }
                                                            Item { Layout.fillHeight: true }
                                                        }
                                                    }
                                                }
                                            }
                                            after: Item {
                                                anchors.fill: parent
                                                RowLayout {
                                                    anchors.fill: parent
                                                    spacing: NovaTheme.spacingM
                                                    Item {
                                                        objectName: "commandCoverBox"
                                                        Layout.fillWidth: true
                                                        Layout.fillHeight: true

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

                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 0 ? studio.covers[0].bookId : "cover20261127_01"
                                                                        imgSrc: studio.covers.length > 0 ? studio.covers[0].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 1 ? studio.covers[1].bookId : "cover20261128_01"
                                                                        imgSrc: studio.covers.length > 1 ? studio.covers[1].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 2 ? studio.covers[2].bookId : "cover20261129_01"
                                                                        imgSrc: studio.covers.length > 2 ? studio.covers[2].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 3 ? studio.covers[3].bookId : "cover20261130_01"
                                                                        imgSrc: studio.covers.length > 3 ? studio.covers[3].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 4 ? studio.covers[4].bookId : "cover20261130_02"
                                                                        imgSrc: studio.covers.length > 4 ? studio.covers[4].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 5 ? studio.covers[5].bookId : "cover20261130_03"
                                                                        imgSrc: studio.covers.length > 5 ? studio.covers[5].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 6 ? studio.covers[6].bookId : "cover20261201_01"
                                                                        imgSrc: studio.covers.length > 6 ? studio.covers[6].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 7 ? studio.covers[7].bookId : "coverbook20261201_02"
                                                                        imgSrc: studio.covers.length > 7 ? studio.covers[7].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 8 ? studio.covers[8].bookId : "coverbook20261201_03"
                                                                        imgSrc: studio.covers.length > 8 ? studio.covers[8].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 9 ? studio.covers[9].bookId : "coverbook20261201_04"
                                                                        imgSrc: studio.covers.length > 9 ? studio.covers[9].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 10 ? studio.covers[10].bookId : "coverbook20261201_05"
                                                                        imgSrc: studio.covers.length > 10 ? studio.covers[10].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 11 ? studio.covers[11].bookId : "coverbook20261202_01"
                                                                        imgSrc: studio.covers.length > 11 ? studio.covers[11].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 12 ? studio.covers[12].bookId : "coverbook20261202_02"
                                                                        imgSrc: studio.covers.length > 12 ? studio.covers[12].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 13 ? studio.covers[13].bookId : "coverbook20261202_03"
                                                                        imgSrc: studio.covers.length > 13 ? studio.covers[13].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 14 ? studio.covers[14].bookId : "coverbook20261202_04"
                                                                        imgSrc: studio.covers.length > 14 ? studio.covers[14].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 15 ? studio.covers[15].bookId : "coverbook20261202_05"
                                                                        imgSrc: studio.covers.length > 15 ? studio.covers[15].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 16 ? studio.covers[16].bookId : "coverbook20261202_06"
                                                                        imgSrc: studio.covers.length > 16 ? studio.covers[16].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 17 ? studio.covers[17].bookId : "coverbook20261202_07"
                                                                        imgSrc: studio.covers.length > 17 ? studio.covers[17].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 18 ? studio.covers[18].bookId : "coverbook20261202_08"
                                                                        imgSrc: studio.covers.length > 18 ? studio.covers[18].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 19 ? studio.covers[19].bookId : "coverbook20261202_09"
                                                                        imgSrc: studio.covers.length > 19 ? studio.covers[19].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 20 ? studio.covers[20].bookId : "coverbook20261202_10"
                                                                        imgSrc: studio.covers.length > 20 ? studio.covers[20].url : ""
                                                                    }
                                                                    NovaCarouselSlide {
                                                                        name: studio.covers.length > 21 ? studio.covers[21].bookId : "coverbook20261202_11"
                                                                        imgSrc: studio.covers.length > 21 ? studio.covers[21].url : ""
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
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                    after: Item {
                                        anchors.fill: parent
                                        NovaCard {
                                            id: report2
                                            objectName: "commandAuditReport"
                                            anchors.fill: parent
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
                                                        a11yLabel: "校书台巡检与进度报表"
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

                NovaTabPanel {
                    name: "publish"
                    opacity: root.activeStep === "publish" ? 1 : 0
                    objectName: "commandPanelPublish"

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
                                        icon: win.iconPath("book")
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
                                        text: "build_book 合订成书，二次确认后才写本地生成物"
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

                                            // 选书：面板全高后由「5 钮挤一行」改竖排列表，
                                            // 书名 + 书号完整可读，当前书高亮（filled）。
                                            ColumnLayout {
                                                Layout.fillWidth: true
                                                Layout.fillHeight: true
                                                spacing: NovaTheme.spacingS
                                                Repeater {
                                                    model: studio.books
                                                    delegate: NovaBtn {
                                                        required property var modelData
                                                        Layout.fillWidth: true
                                                        text: "《" + modelData.title + "》 · " + modelData.id
                                                        variant: root.buildBook === modelData.id ? "filled" : "outlined"
                                                        size: "sm"
                                                        onClicked: {
                                                            root.buildBook = modelData.id
                                                            root.buildArmed = false
                                                        }
                                                    }
                                                }
                                                // 出书须知：面板全高后填充留白，与 ① 工序速览呼应
                                                NovaCard {
                                                    id: publishHintCard
                                                    objectName: "commandPublishHint"
                                                    Layout.fillWidth: true
                                                    Layout.fillHeight: true
                                                    flat: true
                                                    elevated: false
                                                    bordered: true
                                                    NovaCardSection {
                                                        width: publishHintCard.width
                                                        height: publishHintCard.height
                                                        padding: NovaTheme.spacingM
                                                        ColumnLayout {
                                                            width: parent.width
                                                            height: parent.height
                                                            spacing: NovaTheme.spacingS
                                                            Text {
                                                                text: "出书须知"
                                                                font.family: NovaTheme.fontFamily
                                                                font.pixelSize: NovaTheme.fontM
                                                                font.weight: Font.DemiBold
                                                                color: NovaTheme.textColor
                                                            }
                                                            Text {
                                                                Layout.fillWidth: true
                                                                text: "① 选书 → ② 预演 → ③ 确认执行，三步都留痕。"
                                                                font.family: NovaTheme.fontFamily
                                                                font.pixelSize: NovaTheme.fontS
                                                                color: NovaTheme.textColor
                                                                wrapMode: Text.Wrap
                                                            }
                                                            Text {
                                                                Layout.fillWidth: true
                                                                text: "只写本地合订本生成物；零漂移即无变更。"
                                                                font.family: NovaTheme.fontFamily
                                                                font.pixelSize: NovaTheme.fontS
                                                                color: NovaTheme.textColor
                                                                wrapMode: Text.Wrap
                                                            }
                                                            Rectangle {
                                                                Layout.fillWidth: true
                                                                Layout.preferredHeight: 1
                                                                color: NovaTheme.outline
                                                            }
                                                            Repeater {
                                                                model: studio.books
                                                                delegate: Text {
                                                                    required property var modelData
                                                                    Layout.fillWidth: true
                                                                    text: "《" + modelData.title + "》 · " + modelData.han.toLocaleString() + " 字 · " + (modelData.reached ? "达标" : "未达标")
                                                                    font.family: NovaTheme.fontFamily
                                                                    font.pixelSize: NovaTheme.fontXS
                                                                    color: NovaTheme.textMuted
                                                                    elide: Text.ElideRight
                                                                }
                                                            }
                                                            Item { Layout.fillHeight: true }
                                                        }
                                                    }
                                                }
                                            }
                                            NovaBtn {
                                                Layout.fillWidth: true
                                                text: root.buildArmed ? "确认执行（写生成物）" : "合订本构建 · 预演"
                                                variant: root.buildArmed ? "filled" : "outlined"
                                                size: "sm"
                                                tint: root.buildArmed ? NovaTheme.warning : NovaTheme.primary
                                                disable: win.gateBusy !== ""
                                                onClicked: root.armBuild()
                                            }
                                            Text {
                                                Layout.fillWidth: true
                                                Layout.fillHeight: true
                                                text: "二次确认后才写本地合订本；不触 PDF / DOCX。\n"
                                                      + "commit / push / tag / PyPI / 站点全部归 CSA。"
                                                font.family: NovaTheme.fontFamily
                                                font.pixelSize: NovaTheme.fontS
                                                color: NovaTheme.textMuted
                                                wrapMode: Text.Wrap
                                                verticalAlignment: Qt.AlignTop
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
                                                Item {
                                                    width: parent.width
                                                    height: parent.height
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
            }
        }
    }
}
