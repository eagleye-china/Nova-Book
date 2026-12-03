// src/nova_book/studio/qml/CommandPage.qml
// 编书指挥中心（工作室默认首页）· 三道工序（CSA 11-29 14:32 拍板）：
//   ① 编书 —— 下达编书指令，指令单以 Markdown 呈现
//   ② 校书 —— 巡架稽核：md_checker 设施巡检 + 编书进度情况，结果以 Markdown 呈现
//   ③ 出书 —— build_book 合订成书，结果以 Markdown 呈现
// ══ CSA 12-03 16:5x 现行（「红框不要了 / PDF·DOCX 完成后给完成信息提示」）══
// ① 删除红框整块：左栏底部「出书须知」卡（commandPublishHint / 126px）、
//    「合订本构建·预演 / 确认执行」按钮、两行边界说明；NovaTable 吃满左栏高度。
// ② 二次确认链退场：pendingGate / pendingGateLabel / buildArmed / armGate /
//    armBuild 全部删除；行内三按钮改「点即执行」studio.runGate(gateId, bookId)，
//    buildBook 保留作选中高亮 + 命中计数「当前」口径。
// ③ 完成条：右栏报表卡顶部新增 commandPublishDone，数据全部取自门禁真实返回
//    （ok + md 里的耗时 / 命令 / 产物）+ 点击时记录的 bookId，零编造；
//    publishChip 同步「出书·完成 / 出书·失败」。后端 bridge/main/build_book 全冻结。
// ④ 活文案同步：初始 publishMd 操作说明改「点按钮即执行」，禁留「预演 / 二次确认」。
// §31/§35 自检按新结构真实重写；下方各时段为史料，逐字不回改。
// ══ CSA 12-03 15:5x 现行（「③ 出书选书区改 NovaTable / 每行三按钮」）══
// 红框内的 ③ 出书双行 ListView 书单换成 NovaTable（两列：书目双行 delegate /
// 出书操作列），每行三个 NovaBtn「合订本 / PDF / DOCX」：
//   ① 合订本 —— gate buildbook（--fast --no-docx），若 studio.books[i].mergedExists
//      为 true（磁盘实判 articles/YYYY/MM/DD/<id>_AllInOne.md）则 disable（CSA 拍板）；
//   ② PDF —— gate buildpdf（--no-docx），出格式路径非 --fast，合订本已存在则跳过合并
//      直接复用，**跳过生成合订本**；
//   ③ DOCX —— gate builddocx（--no-pdf，12-03 additive），同样跳过生成合订本。
//   三个行内按钮均走「点行内 → 预演（报表 + 芯片待确认）→ 底部「确认执行」写生成物」
//   二次确认链，保留出书须知「三步都留痕」纪律；pendingGate 记录待执行门禁。
//   过滤仍由 root.bookFilter → root.filteredBooks 派生（§31 口径零改动），
//   NovaTable 的 filter 留空，避免与宿主过滤双重作用；rowsPerPage:0 + virtualScroll
//   承载 77 行全量滚动。cellDelegates 的 cellData.rowData 由库组件 Binding 注入。
// §31 及更早为史料，逐字不回改；自检按新结构真实重写（verify_studio.py §35）。
// ══ CSA 12-03 15:0x 现行（「删除红框左栏 / 巡检按钮移到表格下方 / 界面两栏化」）══
// ② 校书由三层 NovaSplitter（L1 左两列|右报表 + L2 左列|中封皮 + L3 书单|稽核）
// 收束为唯一一条水平分割的左右两栏：
//   ① 左栏 = commandCoverBox（77 张封皮轮播 + 下半数字/达标信息区 + ‹ 页码 › 控制条），
//      受控写回 / autoplay 4000 / file:/// 全尺寸原图 / PreserveAspectCrop 契约零改动。
//   ② 右栏 = commandAuditReport 进度表格 + 表格下方「设施巡检 · md_checker --all」按钮
//      （objectName: commandAuditGateBtn，onClicked studio.runGate("facility")）。
//   ③ 退场：左栏 commandBookList 书单 Repeater、bookTitle/bookHan/bookReached 三套
//      objectName、「巡架稽核」标题与 md_checker.py --all 说明文字全删（信息已由轮播
//      下半区 + 右侧进度报表承载，CSA「现在已经没啥用了吧」）；L2/L3 两条 Splitter 与
//      auditInnerPct / auditLeftPct 两个属性一并退场，不留残影。
//   ④ auditSplitPct 默认 64→42（竖版书皮不宜过宽、右表 6 列需空间），Splitter 仍可拖拽。
//   ⑤ auditMd 的巡检入口指引由「左侧」校准为「表格下方」，文案与 UI 对齐。
// 史料不回改；自检口径按新结构真实重写（verify_studio.py §34）。
// ══ CSA 12-03 14:2x 现行（「轮播分两部分：上方书皮，下方数字/达标等信息」）══
// commandCoverBox 的 ColumnLayout 拆为上下两块：上 = 既有 NovaCarousel 书皮
// （autoplay 4000 / 受控写回 / ‹ 页码 › 控制条零改动），下 = 新增联动信息区
// （书名 / 实测汉字·目标·达成率·合订本 / 进度条 / 达标 chip），随 currentIndex
// 与 covers[].bookId ↔ books[].id 对齐自动切换；零新增数据口径、零改库组件。
// ══ CSA 12-03 13:4x 现行（「轮播改读项目根 images/ 全尺寸原图」）══
// 旧「resources/images/ 480×640 qrc 缩略两层分工」自本轮起合一：
//  ① 数据层 bridge._build_covers() 磁盘实判 <nova-book>/images/YYYY/MM/DD/<name>，
//     url 为 file:/// 本地 URL；原扁平判断致 covers 恒空（轮播空白）一并修复。
//  ② 缩放：库组件 NovaCarouselSlide 内部 Image(anchors.fill + PreserveAspectCrop +
//     asynchronous) 自动等比裁剪铺满，CSA 拍板保持默认、零改 pyside-nova 冻结面。
//  ③ 一书一封皮：静态 Slide 由 22 张补到 77 张（catalog 单一事实源派生，
//     与全库 77 部封版一致）；缩略层物理删除，qrc images 前缀归零。
//  ④ 24px 底部 ‹ 页码 › 控制条、受控写回、autoplay 4000 契约零改动。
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
// ② 校书三书改「书名在上、字数 / 进度条 / 达标在下」并收窄，腾出横向空间加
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
// ══ CSA 12-03 12:4x 打磨（③ 出书选书区 · CSA 拍板「列表+滚动/过滤」）══
// 旧「77 个 NovaBtn 竖排」随全库 77 部封版后溢出 ColumnLayout 被容器裁断
// （截图中第 17 行被拦腰截断，其后书目不可点），且单行挤「书名 · 书号」、
// 无过滤、无键盘路径。CSA 问「该为 NovaTree？」→ 小诺判：studio.books 扁平、
// 单选、无父子层级，直接换 NovaTree 会把单选清单错标成 Accessible.Tree，且
// 66/77 部同属 20261202、日期分组几无收益（要真分组须另补书系事实源）。
// 故按 CSA 拍板走「列表 + 滚动 / 过滤」，不动语义、不新增口径：
//   ① NovaInput 过滤框（书名 / 书号；受控 modelValue 经 Binding 单向写回 bookFilter）
//   ② ListView 可滚动清单 + 命中计数；delegate 双行（书名 / 书号·实测汉字·达标）
//   ③ 强选中态 + 键盘游标淡态；Up/Down 导航、Enter/Space 选中、Esc 清空、过滤框 Down 进列表
//   ④ 出书须知卡去掉与右报表重复的 77 项 Repeater，改固定高度 + 一句账本现读指引
//   ⑤ buildBook / buildArmed / armBuild 语义零改动，五条 NovaSplitter 契约零改动
// 自检口径按新结构真实重写（verify_studio.py §30），禁以放宽断言圆场。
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

    // ── 三标签受控键（NovaTabs / NovaTabPanels 共用）──────────────
    // 两个库组件都只 emit updateModelValue（坑位 22），由宿主写回本属性。
    property string activeStep: "draft"   // "draft" | "audit" | "publish"

    // ── 门禁结果分派（Main.qml Connections 回调入口）──────────────
    // 三工序面板各自持有报表与状态胶囊，宿主只按 gateId 路由，
    // 保持「三页结果互不污染、工具台门禁不串页」的既有语义。
    function loadResult(gateId, md, ok) {
        if (gateId === "facility") {
            auditPanel.loadResult(gateId, md, ok)
        } else if (gateId === "buildbook" || gateId === "buildpdf" || gateId === "builddocx") {
            publishPanel.loadResult(gateId, md, ok)
        }
    }
    function loadOrderResult(oid, md, ok) {
        draftPanel.loadOrderResult(oid, md, ok)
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
                            label: "② 校书 · 巡架稽核"
                            icon: win.iconPath("scan")
                            noCaps: true
                            a11yLabel: "校书工序"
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

                DraftPanel {
                    id: draftPanel
                    name: "draft"
                    opacity: root.activeStep === "draft" ? 1 : 0
                    objectName: "commandPanelDraft"
                    win: win
                }

                AuditPanel {
                    id: auditPanel
                    name: "audit"
                    opacity: root.activeStep === "audit" ? 1 : 0
                    objectName: "commandPanelAudit"
                    win: win
                }

                PublishPanel {
                    id: publishPanel
                    name: "publish"
                    opacity: root.activeStep === "publish" ? 1 : 0
                    objectName: "commandPanelPublish"
                    win: win
                }
            }
        }
    }
}
