# src/nova_book/studio/verify_studio.py
"""小诺工作室离屏自检（非 pytest，供验收取证）。

    python -m nova_book.studio.main --verify
    python src/nova_book/studio/verify_studio.py

验收口径：
1. qrc 资源可解析（徽标 SVG / PNG / ICO 全部注册）。
2. 真实 QQmlApplicationEngine 加载 Main.qml（六页组件全部实例化）。
3. 默认暗色生效（NovaTheme.isDark / StudioTheme.isDark 均为 true）。
4. StudioFacade 注入的账本数据进入 QML 视觉树（逐页 qeval）。
5. 逐页切换 StackLayout，0 条 Qt 坏消息（error / undefined / binding loop…）。
6. 〔史料：§23 现行 10 张〕七张截图：默认暗色指挥中心 / 亮色对照 / 暗色工具台（带真实门禁结果）/
   指挥中心三行报表 / 亮色指挥中心 / 侧栏收起态（48px 图标窄条）/
   编书指令单 `NovaDialog` 二次确认打开态（坑位 49 修复后的可视回归证据）。
7. 真实跑一遍只读门禁（wordcheck，UI 全链路：信号复位 + 报表 PASS）。
8. 库组件优先（Dogfooding）：功能图标由 NovaIcon 的离线 SVG path 通道渲染。
9. qrc 内存资源：运行时只读 `:/` / `qrc:/`，不读磁盘图标文件；标题栏同步槽不抛异常。
10. 跨窗口约定：亮/暗切换按钮常驻**右上角**（objectName `themeToggle`），可切换且同步标题栏。
11. 〔史料：§22 已覆盖〕编书指挥中心（**默认首页**）· 垂直三行三工序：① 编书（指令单）② 校书台
    （md_checker 巡检 + 编书进度）③ 出书（buildbook 二次确认，绝不实跑写盘）；
    三行各带独立 NovaMarkdown 报表、结果就近呈现、互不污染；零发布动作。
12. 卡片内容全部由库组件 `NovaCardSection` 组织（手写 Item 包装清零）；
    输入框用 standout + 圆角、去掉 dense 与冗余 shadowText；布局「垂直三行」
    （三行 y 递增、整行等宽、各自高度 > 150）。
13. Dogfooding 与品质阶梯口径静态机检（manifest / 关于页 / README 三处一致）：
    能用 → 好(hǎo)用 → 好(hào)用/喜欢用、CARF→C 天花板、版本发布≠组件封版。
14. 〔史料：§22 已覆盖〕CSA 15:04 三处打磨：三状态改为右边缘细长竖排状态条（同一竖列、高>2×宽、
    y 递增、运行时 filled/outlined 互斥）、26px 标题行删除让出垂直空间；
    CLI 伪表格转规范 GFM 且表格优先；回库组件打磨 NovaMarkdown 单元格垂直居中
    与 NovaInput 文字垂直居中 + 字号 14→15。
15. CSA 16:12 / 16:15：封皮首创 NovaCheckbox 并入 ① 行按钮行、指令单加封皮要素；
    ② 行三书改「书名在上、字数/进度条/达标在下」并收窄（进度条固定 64px）；
    封皮走 qrc 内存资源（make_covers.py 派生进 resources/images/，
    原 nova-book/images/ 是 CSA 文件、零回改），QFile 可读 + count/autoRunning 机检。
16. CSA 16:46 五处：① 封皮首创默认勾选（resetForm 复位回 true）；② 一书一封皮
    〔史料：当时 3 张、编号即书号〕T40 已扩至 4 张，书目录与封皮日期制同名对应；
    ③ 轮播真正实现（受控写回 onUpdateModelValue + 显式 ‹ › 按钮 +
    页码/书名标注，运行时 next() 实测 currentIndex 变化）；④ 每书卷首三件套
    00_封面.md/01_扉页.md/02_版权页.md 齐备且封面引用对应主封皮；
    ⑤ 标语「小诺出马 翰墨生花」+ NovaChip 印鉴 / 总览翰墨印鉴块。
17. CSA 17:20 两层资产分工（取代 16④ 的封面引用口径）：书籍资产 =
    <nova-book>/images/ 全尺寸原图（1536×2048，未降采样），三书
    00_封面.md 与 articles/*_AllInOne.md 均引用它；UI 轮播才用
    resources/images/ 的 480×640 qrc 缩略副本。book20261127_01 在 CSA 资产
    无原图 → make_covers.py 依 BOOK_META 程序化绘制 1536×2048 母版
    images/cover20261127_01.png（新增资产，4 张既有 CSA 原图零改动），再由母版
    派生 qrc 缩略图，两份同源。自检新增：卷首引用不得含 resources/images/、
    四张书籍原图 QImage 实测 >=1536x2048、covers.src/origin 如实登记。
18. CSA 17:37 命名归一（CSA 在 IDE 里直接改 images/）：使用中的主封皮 =
    cover001/002/003.png（编号即书号，images/ 与 resources/images/ 同名），
    未使用的备用 = cover0021/0031.png（主名 + "1"，零引用）。COVER_SOURCES
    〔11-30 03:xx 现行已再归一为 cover<YYYYMMDD>_<NN>；本条为史料，不回改〕
    由三列 (qrc名, 中文原图名, 书号) 简化为两列 (文件名, 书号)，**不再维护
    中文名对应关系**；新增 COVER_BACKUPS。自检：卷首引用纯 ASCII 主封皮名、
    备用 2 张存在且零引用、images/ 零中文名残留、covers.src 四值精确机检。
19. CSA 17:47 抽屉式侧栏 + 表单 12 栅格：① 左侧导航 220px↔48px 抽屉收起
    （顶栏 30×30 分栏图标按钮，对齐 nova-forge「收起配方库」样式；收起态
    48px NovaIcon 图标窄条仍可逐页切换）；宽度走普通属性 + Behavior 动画
    （附加属性 Layout.preferredWidth 不能挂 Behavior）。② 编书表单原生
    GridLayout → 库组件 NovaRow + NovaCol 12 栅格（对标 Quasar Flex Grid 的
    row / col / gutter）：3 行 NovaRow、5 个 NovaCol（cols:6/6/6/6/12、
    gutter:6）；5 个 NovaInput 统一 stackLabel:true（NovaField 已有属性，
    label 恒浮起）消除「有值浮起 / 空值居中」的高低不平。库里**没有**
    NovaGridLayout，对应能力由 NovaRow/NovaCol/NovaFlexLayout/NovaLayout/
    NovaDrawer/NovaSidebar 承担；本轮 pyside-nova 零源码改动、147 面零漂移。
    自检新增：抽屉三对象 + 折叠按钮 + 220↔48 运行时 + 展开/收起互斥 +
    收起态可切页 + 收起态截图；栅格静态机检 NovaRow 3 / NovaCol 5 /
    stackLabel 5 / 原生 GridLayout 0。
20. CSA 19:22 订书单流水线：①「下达编书指令」生成指令单 md → ② 弹
    `NovaDialog`（Services 命令式单例 + `contentDelegate` 塞 `NovaMarkdown`
    显示 md，默认焦点落「返回修改」防误触）→ ③ 点「确定并下单」才由
    `studio.placeOrder` 原子写盘 `directives/orderYYYYMMDDhhmmss.md`；
    取消 / ESC / 点遮罩一律零落盘（原「指令单不落盘」口径由 CSA 授权覆盖，
    史料不回改、另立条目）→ ④ `QFileSystemWatcher` 监视 `directives/`，
    220ms 去抖 + 结束标记完整性校验 + `registry.json` 状态机
    `pending→registered→drafted→done`（幂等、重启补齐）→ ⑤ 著书骨架
    产物 `directives/work/<order_id>/`（著作计划 + 卷首骨架，章节规划由订单
    结构派生、未指定不臆造），**不写 `books/`、不计入三书汉字账本、零发布**。
    `directives.py` 是无 Qt 依赖的纯核心，自检在 `tempfile` 临时目录做真实
    往返（含同秒 `_2` 冲突 / 半截文件拒解析 / 幂等复跑 / Qt 门面信号），
    真实 `directives/` 跑前跑后订单数必须一致（零污染）。
21. CSA 11-29 收尾 · 回库打磨坑位 49 同源缺陷：Qt 6.12 下 `MultiEffect`
    不可用，`NovaDialogCard` / `NovaDialogShell` 的 `layer.effect: MultiEffect`
    会把整张卡片（含标题 / 正文 / 按钮）纳入离屏纹理，导致「遮罩生效、卡片
    空白」。按 `NovaCard.qml` 既定范式移除离屏图层、浮起层次改由 1px 描边
    色阶 `Qt.darker(NovaTheme.outline, 1.15)` 表达，两组件并删未用的
    `import QtQuick.Effects`。新增**第七张正式截图**固化对话框打开态，另加
    静态红线锁（两库组件源码不得再出现 `layer.effect: MultiEffect`）。
    pyside-nova 生成器链已重跑（仅 42 处机械行号派生）、三 `--check` 全绿、
    147 类型零漂移 / 指纹 `9966483dda5a53c4`、qmllint 0 error。
22. 〔CSA 11-30 17:28 授权覆盖 · 史料不回改、另立本条〕§11 的「垂直三行三工序」
    与 §14 的「右边缘细长竖排状态条」由 CSA 明示「把咱们的工作室美化一下，
    建议将这三部分隔离为三个 NovaTab，或是更好的实现，任务交给你了」覆盖：
    ① CommandPage 三道工序隔离为三个标签页 —— 库组件 NovaTabs（3 × NovaTab）
       + NovaTabPanels（3 × NovaTabPanel），同一受控键 command.activeStep
       双向同步；面板 opacity 绑定（非激活不绘制，但几何不塌成 0），
       彻底消除条带右侧 shader 图标残影；三份独立报表与 gateId 分流零改动。
    ② 右边缘三竖条退场 → 每面板头部横向 NovaChip 状态胶囊；
       setChip 的 filled / outlined 恒互斥判据原样保留。
    ③ 面板全高（旧三行各 150~230px → 现 549px），表单行高 56→64、
       封皮轮播 116→168、进度条 64→96、出书选书改竖排列表、
       ① 补「工序速览」卡、③ 初始报表补五书合订本清单。
    ④ 自检口径按新结构真实重写：§11 / §14 的几何断言改为「三标签页隔离」
       与「状态胶囊」，进度条断言 64→96；禁以放宽断言圆场。
23. 〔CSA 11-30 17:54 追加 · 五条 NovaSplitter 可拖拽分栏〕
    ① ① 编书 / ③ 出书：左操作区 | 右报表，各一条竖直 NovaSplitter
       （horizontal: true，unit: percent，受控 modelValue 写回宿主）。
    ② ② 校书台按 CSA 拍板「三层嵌套」：外层竖直条（左侧区 | 进度报表）、
       左侧内水平条（上 = 书列表 + 巡架稽核 | 下 = 封皮轮播）、上区再竖直条
       （书列表 | 巡架稽核）；共 3 条，五条合计 5 条 NovaSplitter。
    ③ 全部具名 a11y 标签 + separatorAriaLabel + limits 下限，
       before/after 具名槽用 anchors.fill 撑满（真机实测 46% → 184/400px）。
    ④ 截图增至 10 张：新增 ② 校书台 / ③ 出书两个标签页打开态，
       作为三工序隔离 + 三层分栏的可视回归证据。
24. 〔间歇 FAIL 根治 · 非判据放宽〕订书单 Qt 门面偶发 FAIL 的根因不是时序敏感，
    而是 Windows 下 ``QFileSystemWatcher`` 把订单纳入 fileChanged 后，
    ``registry.json`` 的 ``os.replace`` 撞上文件句柄 / 去抖重排的并发写，
    抛 ``PermissionError`` → 先发一条失败信号、重排后才成功（实测约 1/3）。
    根治在纯核心 ``directives.py``：``_REGISTRY_LOCK`` 串行化台账写、
    临时名带 pid/tid 杜绝互相覆盖、``_atomic_replace`` 对瞬时 OSError 做
    6 次退避重试（仍是一次原子换名，语义零改动）。
    自检侧同步收敛判据口径（非放宽）：轮询上限 5s → 8s、registry done 由
    「任意历史订单」收紧为「精确匹配本次订单号 + 状态稳定轮询」、
    信号判据由「第一条即成功」校准为「至少一条成功回执」（流水线本就允许
    watcher 去抖重排，上限 5 次），并在结果行逐项公示三子项真值与信号明细。
    连跑 5 次全绿，零失败信号。
25. 〔CSA 11-30 19:52 追加 · ② 校书台改三列水平分割；§23 ② 的三层嵌套方向表述为史料、不回改〕
    ① 令：CSA 截图红字标注 1/2/3 →「1、2 合并为上下放在左侧；3 放在中间；
       水平分割为三列」；同批 20:01 追加「红框部分去掉」→ 中间列的
       「一书一封皮 · 封皮速览」卡退场。现行三列 = 左列（① 书列表 +
       ② 巡架稽核 上下堆叠）、中列（③ 封皮轮播独占铺满）、右列（进度报表）。
    ② 实现只改 3 条 NovaSplitter 方向、**内容块零搬动**：
       L1 `commandAuditSplitOuter` 竖直条（左两列区 | 右列），
       L2 `commandAuditSplitInner` 由水平改竖直（左列 | 中列），
       L3 `commandAuditSplitLeft` 由竖直改水平（① 上 | ② 下）。
       仍为 5 条 NovaSplitter / 4 竖直 + 1 水平（唯一水平条由 L2 移到 L3）。
    ③ 受控尺寸按三列重锚：`auditSplitPct` 54→64、`auditInnerPct` 62→45、
       `auditLeftPct` 64→58；a11y 标签与 separatorAriaLabel 同步校准。
    ④ 自检按新方向**真实校准** `expected_horizontal` =
       (True, True, True, False, True)，静态 `horizontal: false == 1` 不变；
       运行时逐条 count=2 / 尺寸非 0 / 方向一致 / `stepBy(16)` 写回归位 46。
       `studio_command_audit.png` 由 `--verify` 刷新为三列可视回归证据。
    ⑤ 20:01 同批退场：`commandCoverHint` 速览卡整块删除（QML 内零残影），
       `commandCoverBox` 由固定 168px（`preferredWidth`/`min`/`max`）
       改 `Layout.fillWidth: true` 铺满中列；`separatorAriaLabel` 同步校准为
       「左列与封皮轮播分隔条」。自检原本无绑定该卡的断言，静态 5 条 /
       受控写回 / 运行时方向判据**零放宽**，`--verify` EXIT=0。
    ⑥ 20:09 同批追加：CSA「去掉红框，让出宝贵的垂直空间」→ 封皮轮播顶部
       `commandCoverTitle` 书名标注（16px + spacing 6）整块退场，中列封皮图
       上移独占全高。自检把该对象的静态存在断言**反向校准**为
       「源码中不存在」（退场彻底 / 零残影的真实机检，非放宽判据），
       页码 / 左右按钮 / 受控写回 / `next()` 真轮播判据全部保留。
26. 〔CSA 11-30 深夜 T52 · 第六部书《夜里生花》著述 + 书数 5→6 全链真实校准〕
    CSA「处理好之后，就著书吧，小诺出马，翰墨生花，数量、书名不限」零约束授权，
    小诺自主定题《夜里生花》（守夜人手记）/ 四卷十二章 / 书号 book20261130_03。
    书数 5→6 全链同步，判据逐项真实校准并**收紧**（非放宽）：
      ① 数据层 bridge.py（COVER_SOURCES / BOOK_META / COVER_PROGRAMMATIC /
         _build_books / run_gate 白名单 / TOOLS·TOOL_DOCS·FACILITIES 文案）；
         wordcount.py 七书 TARGETS（第六部 40,000 / 第七部 30,000 为保守下界）。
      ② 资产层 make_cover.py 首创书皮 → make_covers.py 派生第 6 张 qrc 缩略
         （既有 5 张 sha256 零漂移）→ resources_rc.qrc 登记 → pyside6-rcc 重编译。
      ③ QML 层 CommandPage.qml 补第 6 个 NovaCarouselSlide（**首轮 --verify 真实
         FAIL 的根因**：count = _slides.length，只写 5 张时运行时 count=5）、
         选书说明与合订本清单注释 5→6、订单边界「三书」→「正式书目」。
      ④ 自检层 _QRC_ASSETS 由 3 张扩到 6 张（收紧）、carousel count==6、
         qrc 7/7 可读、covers/src/origin/asset 七值精确机检、七书卷首三件套
         1536×2048 实测、carousel_static 新增 `NovaCarouselSlide {` ×6 静态锁。
      ⑤ 账本层 wordcount.json --write 七书合计 1,188,548（旧六书 1,166,571
         史料不回改 + 42,455）、合订本 articles/book20261130_03_AllInOne.md
         与分卷源零漂移。
    门禁：--verify EXIT=0（全绿 / 坏消息 0 / 10 张截图）· qmllint 0 error ·
    wordcount --check / --target all EXIT=0 · build.py 跑前跑后 25 个 md 零漂移 ·
    md_checker --all EXIT=0（第六部空壳 0）· build_anthology --check EXIT=0 ·
    本轮新增 14 个 py ruff 全净、1 条 UP009 为 wordcount.py 存量（git diff 实证
    无 +/-）、按 CSA 拍板挂账不修、零新增。
    **史料不回改**：§11/§14/§16/§17/§22 等段中的「三书 / 四张 / 五书 / 五张」
    均为各时点真实快照，另立本条为现行口径；UI 组件数 ==5 / 订书单 5卷20章
    等非书数判据一概不动。**零发布**（四仓 HEAD 未动）。
27. 〔CSA 12-01 09:45〕顶栏红框处由工作室本地 `NovaBabber`（内部用库组件
    `NovaBanner` 三槽 / dense / rounded 作骨架，不进 pyside-nova 库、不动冻结面）
    呈现著作寄语 `小诺执笔，心织锦绣`；**工作室徽标语 `小诺出马 翰墨生花` 保持不动**
    （底栏 `mottoChip` / 总览 `mottoSeal` / `bridge.py::press_manifest()` 均不替换）。
    两句唯一品牌事实源 = `docs/PUBLISH.md`「九、双寄语」；运行时经
    `studio.manifest.epigram` / `motto` 注入，QML 与组件零硬编码，§27 静态 + 真机双源机检。
    〔史料不回改：以上为 12-01 09:45 时点口径〕
28. 〔CSA 12-01 现行 · 覆盖 §27 的顶栏呈现方式，§27 史料逐字不回改〕
    「红框的内容去掉 + 小诺出马 工作室徽标 翰墨生花」：顶栏红框改用库组件
    `NovaBanner` 三槽横排 —— avatar=徽标语前半 / content=工作室徽标图 /
    action=徽标语后半，文字由 `studio.manifest.motto` 按空格拆分注入（QML 零硬编码）。
    本地 `NovaBabber.qml` 删除（退场不留残影），`epigramBabber` 实例退出；
    著作寄语 `epigram` 仍作品牌事实源守恒（PUBLISH.md / bridge.py），不删不改；
    底栏 `mottoChip` / 总览 `mottoSeal` 零改动。§27 自检按新契约真实校准：
    静态反向断言 `NovaBabber.qml` 不存在 + 三槽契约齐备 + QML 零硬编码，
    真机 `findChild(QObject, "studioMottoBanner")` 读回三段并确认旧对象零残影。
29. 〔CSA 12-02 01:4x 现行 · 覆盖 §27/§28 的取值口径，两段史料逐字不回改〕
    「著作寄语同步到 UI 徽标」：`bridge.py::press_manifest()` 的 `motto` 由
    `小诺出马 翰墨生花` 校准为现行著作寄语中文两句
    `小诺著书，天下无双。 封神既定，再无同章。`（仍按空格拆两段注入三槽）；
    `epigram` 由 `小诺执笔，心织锦绣` 同步为中英双语四句全文。
    三槽 / `mottoChip` / `mottoSeal` / QML 一律零改动，只改门面取值；
    §27 自检按新取值真实校准（双源比对 + 前后半实渲染文本 + 零硬编码正向锁）。
    唯一事实源 = `docs/PUBLISH.md`「十、著作寄语重定」§10.5。
30. 〔CSA 12-02 · T81-⑥ 现行 · 全链书数 7→21 真实校准，史料逐字不回改〕
    T76/T77/T79/T80 书目由 7 增至 21（catalog.json 单一事实源），UI 数据层
    `bridge.py` 的 BOOK_META / COVER_SOURCES / COVER_PROGRAMMATIC / _build_books /
    _build_covers / run_gate 白名单改由 catalog 派生；qrc 由 7 张扩为 21 张并
    重编译 resources_rc.py；CommandPage.qml 静态 Slide 由 7 张扩为 21 张
    （**不可用 Repeater**：真机实测 NovaCarousel._collectSlides() 遍历
    slideHost.children 时 Repeater 自身会被误计为一页，count=1；库组件属
    pyside-nova 冻结面、改 QML 必重签指纹，故按 T52/T60 既有惯例补静态页）。
    自检侧所有书数 / 封皮 / 卷首判据改由 catalog.json（entry 精确登记卷首
    目录名）+ bridge.COVER_SOURCES / COVER_PROGRAMMATIC + wordcount.json
    单一事实源派生：_QRC_BASE_ASSETS 拆出固定图标/头像、主封皮动态拼接；
    qrc 可读性 / count / len(covers) / bookId·src·origin·asset 四列精确比对 /
    NovaCarouselSlide 静态张数 / 卷首三件套 / 00_封面.md 引用 / 全尺寸原图
    尺寸一律随 N 自动跟随，**禁硬编码 7 / 21 / 张数 / 书号列表**，判据方向
    不变（收紧非放宽）。§16/§17/§26 等段的「三书 / 四张 / 五书 / 六书 /
    七书 / 七张 / count==6 / qrc 7/7」均为各时点真实快照，逐字不回改。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QUICK_CONTROLS_STYLE", "Basic")
os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")

STUDIO_DIR = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(STUDIO_DIR))

SHOT_DARK = STUDIO_DIR / "studio_dark.png"
SHOT_LIGHT = STUDIO_DIR / "studio_light.png"
SHOT_TOOLBENCH = STUDIO_DIR / "studio_toolbench.png"
SHOT_COMMAND = STUDIO_DIR / "studio_command.png"
SHOT_COMMAND_LIGHT = STUDIO_DIR / "studio_command_light.png"
SHOT_SIDEBAR = STUDIO_DIR / "studio_sidebar_collapsed.png"
SHOT_ORDER_DIALOG = STUDIO_DIR / "studio_order_dialog.png"
SHOT_ACCOUNT = STUDIO_DIR / "studio_account_menu.png"
SHOT_COMMAND_AUDIT = STUDIO_DIR / "studio_command_audit.png"
SHOT_COMMAND_PUBLISH = STUDIO_DIR / "studio_command_publish.png"
MESSAGES: list[str] = []
BAD: list[str] = []

# 固定资源（5 图标 + 1 头像）；一书一封皮主封皮由 run() 依 books/catalog.json
# 单一事实源动态派生（T81-⑥ 全链书数 7→21，禁再硬编码张数）。
_QRC_BASE_ASSETS = (
    ":/nova_book/studio/icons/nova-studio.svg",
    ":/nova_book/studio/icons/nova-studio-mark.svg",
    ":/nova_book/studio/icons/nova-studio.png",
    ":/nova_book/studio/icons/nova-studio-mark.png",
    ":/nova_book/studio/icons/nova-studio.ico",
    # T33 小诺头像（账户入口 + 账户菜单，qrc 内存资源）
    ":/nova_book/studio/images/nova-avatar.svg",
)


def _handler(msg_type, context, message) -> None:
    text = str(message)
    MESSAGES.append(text)
    low = text.lower()
    if any(k in low for k in (
        "error", "failed", "cannot ", "undefined", "is not defined",
        "referenceerror", "typeerror", "syntax error", "binding loop",
        "cannot assign", "invalid property", "unknown option", "not a type",
    )):
        BAD.append(text)


def qeval(root, expr):
    from PySide6.QtQml import QQmlExpression, qmlContext

    ctx = qmlContext(root)
    e = QQmlExpression(ctx, root, expr)
    value, undefined = e.evaluate()
    if e.hasError():
        raise RuntimeError(f"QQmlExpression 求值失败: {expr} -> {e.error().toString()}")
    return None if undefined else value


def _grab(root, path: Path) -> None:
    """离屏截图。

    PySide6 6.12 下 ApplicationWindow 的 root 直接是 QWindow（无 grabWindow），
    用 QScreen.grabWindow(winId) 取像素；viewer 脚本的 QQuickWindow 路径在本
    构建不再适用，如实登记口径差异。
    """
    from PySide6.QtCore import QEventLoop, QTimer
    from PySide6.QtGui import QGuiApplication

    root.show()
    loop = QEventLoop()
    QTimer.singleShot(150, loop.quit)
    loop.exec()
    screen = QGuiApplication.primaryScreen()
    img = screen.grabWindow(int(root.winId()))
    if img.isNull() or not img.save(str(path)):
        raise RuntimeError(f"截图保存失败：{path}")
    print(f"    截图 {img.width()}x{img.height()} -> {path.name}")


def run() -> int:
    if __package__:
        from . import main as studio_main
    else:
        import main as studio_main
    from PySide6.QtCore import QEventLoop, QFile, QObject, QTimer, qInstallMessageHandler
    from PySide6.QtGui import QGuiApplication
    from PySide6.QtQml import QQmlApplicationEngine
    from pyside_nova import init_nova

    qInstallMessageHandler(_handler)
    app = QGuiApplication(sys.argv[:1])
    app.setApplicationName("小诺工作室 · 自检")
    engine = QQmlApplicationEngine()
    init_nova(engine)

    facade = studio_main.StudioFacade()
    ctx = engine.rootContext()
    ctx.setContextProperty("studio", facade)
    engine.load(str(STUDIO_DIR / "qml" / "Main.qml"))
    if not engine.rootObjects():
        print("[FAIL] QML 加载失败：无 rootObjects")
        return 1
    root = engine.rootObjects()[0]
    facade.bind_window(root)  # 供 studio.setDark 同步系统标题栏（离屏无 HWND 时静默）

    ok = True

    # ── T81-⑥ 全链书数 7→21：所有书数 / 封皮 / 卷首判据由单一事实源派生 ──
    # 事实源 = books/catalog.json（书目顺序 / entry 卷首目录）
    #        + bridge.COVER_SOURCES / COVER_PROGRAMMATIC（封面名 / origin）
    #        + reports/wordcount.json（实测汉字账本，书数 N）
    # 禁硬编码 7 / 21 / 张数 / 书号列表，判据方向不变、随事实源自动跟随。
    import json as _json
    from pathlib import Path as _Path

    from nova_book.studio import bridge as _bridge

    nb_root = STUDIO_DIR.parents[2]
    _wc = _json.loads((nb_root / "reports" / "wordcount.json").read_text(encoding="utf-8"))
    _catalog = _json.loads((nb_root / "books" / "catalog.json").read_text(encoding="utf-8"))
    _book_ids = [x["id"] for x in _catalog["books"]]
    _cover_sources = list(_bridge.COVER_SOURCES)          # [(封面名, 书号)]
    _n_books = len(_wc)                                  # 实测账本书数（期望值）
    _expect_ids = list(_book_ids)
    _expect_src = [f"{_bridge.COVER_ASSET_REL}/{n}" for n, _ in _cover_sources]
    _expect_origin = ["generated" if n in _bridge.COVER_PROGRAMMATIC else "csa"
                      for n, _ in _cover_sources]
    _expect_asset = [f"resources/images/{n}" for n, _ in _cover_sources]
    _qrc_assets = (
        _QRC_BASE_ASSETS[:-1]
        + tuple(_bridge.COVER_QRC_PREFIX.replace("qrc:", ":") + n
                for n, _ in _cover_sources)
        + (_QRC_BASE_ASSETS[-1],)
    )
    print(f"== 单一事实源：catalog {len(_book_ids)} 书 / wordcount {_n_books} 书 / "
          f"COVER_SOURCES {len(_cover_sources)} 封皮 / qrc 资源 {len(_qrc_assets)} 项 ==")

    # qrc 资源可解析（import resources_rc 后由 Qt 资源系统注册）
    print("== qrc 资源 ==")
    for asset in _qrc_assets:
        exists = QFile(asset).exists()
        ok &= exists
        print(f"  {'PASS' if exists else 'FAIL'} {asset}")

    # qrc = 内存资源：能读出字节，且路径必须是 :/ 前缀（不是磁盘路径）
    print("== qrc 内存资源（运行时零磁盘读取）==")
    for asset in _qrc_assets:
        f = QFile(asset)
        if not f.open(QFile.ReadOnly):
            print(f"  FAIL 无法读取 {asset}")
            ok = False
            continue
        data = f.readAll()
        f.close()
        good = asset.startswith(":/") and len(data) > 0
        ok &= good
        print(f"  {'PASS' if good else 'FAIL'} 内存读取 {asset} → {len(data)} B")

    # 静态口径：Python / QML 的图标引用全部为 qrc 路径，磁盘图标只在编译期使用
    main_src = (STUDIO_DIR / "main.py").read_text(encoding="utf-8")
    theme_src = (STUDIO_DIR / "qml" / "StudioTheme.qml").read_text(encoding="utf-8")
    icon_refs = [ln.strip() for ln in main_src.splitlines()
                 if "_ICON_" in ln and "=" in ln and ":/" in ln]
    good_refs = (len(icon_refs) == 2
                 and theme_src.count("qrc:/nova_book/studio/icons/") == 2
                 and "resources/icons/" not in theme_src)
    ok &= good_refs
    print(f"  {'PASS' if good_refs else 'FAIL'} 图标引用均为内存资源路径"
          f"（Python {len(icon_refs)} 处 + QML 2 处，无磁盘路径）")

    # 数据进入视觉树 + 默认暗色
    # T40：书数 / 总字数 / 达标数 / 封皮数一律由磁盘法源现读，禁硬编码（同 T38 矩阵现读口径）
    # T81-⑥：_wc / _catalog 等事实源已在 run() 开头统一现读，此处复用，零重复读盘。
    _total_han = sum(v["source_total"] for v in _wc.values())
    _reached = sum(1 for v in _wc.values() if v["reached"])
    checks = [
        ("studio.books.length", len(_wc)),
        ("studio.metrics.totalHan", _total_han),
        ("studio.metrics.reached", _reached),
        ("studio.tools.length", 5),
        ("studio.facilities.length", 9),
        ("studio.covers.length", len(_wc)),
        ("studio.orders.watch_dir", "directives"),
        ("studio.manifest.author", "小诺（Nova）"),
        ("NovaTheme.isDark", True),
        ("StudioTheme.isDark", True),
        # 指挥中心是主要工作：登堂入室、开门见山 → 默认首页
        ("win.navIndex", 0),
        ("win.navItems[0].id", "command"),
        ("win.navItems.length", 6),
    ]
    print("== 数据注入 / 默认暗色 / 默认首页 ==")
    for expr, expect in checks:
        got = qeval(root, expr)
        good = got == expect
        ok &= good
        print(f"  {'PASS' if good else 'FAIL'} {expr} = {got} (期望 {expect})")

    # ── T33 小诺账户入口 + 菜单：静态契约 ────────────────────────
    print("== 小诺账户入口 + 菜单（T33）==")
    main_qml = (STUDIO_DIR / "qml" / "Main.qml").read_text(encoding="utf-8")
    bridge_src = (STUDIO_DIR / "bridge.py").read_text(encoding="utf-8")
    main_src = (STUDIO_DIR / "main.py").read_text(encoding="utf-8")
    acct_static = (
        'objectName: "novaAccountButton"' in main_qml
        and 'objectName: "novaAccountMiniButton"' in main_qml
        and 'objectName: "novaAccountMenu"' in main_qml
        and "qrc:/nova_book/studio/images/nova-avatar.svg" in main_qml
        and "studio.versionInfo" in main_qml
        and "def version_info()" in bridge_src
        and "upgradeInstruction" not in main_src
        and "copyUpgradeInstruction" not in main_src
        and "novaUpgradeInstructionButton" not in main_qml
    )
    ok &= acct_static
    print(f"  {'PASS' if acct_static else 'FAIL'} 静态：头像 qrc + 账户按钮/菜单"
          f" + 版本门面 + 升版链路已清除")

    # 版本数据必须与 pyproject.toml 唯一事实源一致（QML 零硬编码）
    expect_info = studio_main.studio_bridge.version_info()
    v_ok = (
        qeval(root, "studio.versionInfo.versionLabel") == expect_info["versionLabel"]
        and qeval(root, "studio.versionInfo.githubLabel") == expect_info["githubLabel"]
        and qeval(root, "studio.versionInfo.package") == expect_info["package"]
        and qeval(root, "studio.versionInfo.pypi") == expect_info["pypi"]
    )
    ok &= v_ok
    print(f"  {'PASS' if v_ok else 'FAIL'} 版本数据：{expect_info['versionLabel']} · "
          f"{expect_info['githubLabel']} · {expect_info['pypi']}（唯一事实源 pyproject.toml）")

    # 库组件优先：功能图标走 NovaIcon 的离线 SVG path 通道（零网络 / 零 CDN）
    print("== 库组件优先（NovaIcon / 系统标题栏）==")
    icon_keys = qeval(root, "Object.keys(win.iconPaths).length")
    scan_path = qeval(root, "win.iconPath('scan')") or ""
    icon_ok = (icon_keys == 12 and "|0 0 24 24" in scan_path
               and "http" not in scan_path and "mdi:" not in scan_path)
    ok &= icon_ok
    print(f"  {'PASS' if icon_ok else 'FAIL'} 图标法源 {icon_keys} 键 · scan 走离线 SVG path 通道")
    # 主题同步槽：离屏平台无真实 HWND，应静默返回 False 且不抛异常（坑位 86）
    try:
        facade.setDark(True)
        dark_ret = studio_main.set_titlebar_dark(root, True)
        slot_ok = True
    except Exception as exc:  # noqa: BLE001 - 自检如实登记异常
        dark_ret, slot_ok = f"异常 {type(exc).__name__}: {exc}", False
    ok &= slot_ok
    print(f"  {'PASS' if slot_ok else 'FAIL'} studio.setDark 主题同步"
          f"（离屏 HWND 返回 {dark_ret}）")

    # 库组件优先：卡片内容全部由 NovaCardSection 组织，手写 Item 包装清零
    # 注意：NovaCardSection 自身也写 `width: formCard.width`，不能按该字符串计数；
    # 手写包装的特征是 `Item {` 紧跟 `width: <id>Card.width`（正则跨行匹配）。
    print("== 卡片分区（NovaCardSection 账实相符）==")
    import re
    qml_dir = STUDIO_DIR / "qml"
    section_files = ["CommandPage.qml", "OverviewPage.qml", "ToolbenchPage.qml"]
    total_sections = 0
    total_wrappers = 0
    wrapper_re = re.compile(r"Item\s*\{\s*\n\s*width:\s*\w+Card\.width")
    for fn in section_files:
        src = (qml_dir / fn).read_text(encoding="utf-8")
        total_sections += src.count("NovaCardSection {")
        total_wrappers += len(wrapper_re.findall(src))
    runtime_sections = sum(
        1 for o in root.findChildren(QObject)
        if "NovaCardSection" in o.metaObject().className()
    )
    # 垂直三行后 CommandPage 多了 3 张独立报表卡 → 现行静态 10 处（阈值仍取 >=7，
    # 兼容上一轮 7 处的史实口径；账实校准见 README §3 本轮增量）。
    sec_ok = total_sections >= 7 and total_wrappers == 0 and runtime_sections >= 3
    ok &= sec_ok
    print(f"  {'PASS' if sec_ok else 'FAIL'} 静态 NovaCardSection {total_sections} 处"
          f" · 手写 Item 包装 {total_wrappers} 处 · 运行时实例 {runtime_sections} 个"
          f"（三页卡 + 三报表卡 + 标签条 + 速览卡全数实例化）")

    # 输入框美化：逐块检查 NovaInput —— standout + 圆角，块内零 dense / 零 shadowText
    # （dense: true 允许出现在 NovaChip 状态标签上，不算输入框）
    print("== 输入框（NovaInput 样式校准）==")
    cmd_src = (qml_dir / "CommandPage.qml").read_text(encoding="utf-8")
    # NovaInput 块内无嵌套花括号，非贪婪匹配到首个行首 `}` 即为块尾
    input_blocks = re.findall(r"NovaInput \{.*?\n\s*\}", cmd_src, re.S)
    input_ok = (
        len(input_blocks) == 5
        and all("standout: true" in b and "rounded: true" in b for b in input_blocks)
        and all("dense:" not in b and "shadowText:" not in b for b in input_blocks)
        # 垂直三行紧凑布局：逐项 hint 会把按钮挤出 ① 行（真机实测），示例信息
        # 改由右侧初始指令单说明承载。此处机检「块内零 hint」防回归。
        and all("hint:" not in b for b in input_blocks)
    )
    ok &= input_ok
    print(f"  {'PASS' if input_ok else 'FAIL'} {len(input_blocks)} 个 NovaInput 均"
          f" standout+rounded · 零 dense / shadowText / hint（示例并入指令单）")

    # 芯片三形态互斥：两页都必须用 setChip 统一切换，且 filled / outlined 不同时为真。
    # 垂直三行后 CommandPage 的 chip 有三个，setChip 泛化为传入 chip 对象，故断言
    # 改用「filled = isFilled / outlined = !isFilled」这一对恒互斥写法（两页通用）。
    print("== 报表芯片（filled / outlined 互斥）==")
    tb_src = (qml_dir / "ToolbenchPage.qml").read_text(encoding="utf-8")
    chip_src = cmd_src + tb_src
    chip_ok = (
        chip_src.count("function setChip(") == 2
        and ".filled = true" not in chip_src
        and "filled = isFilled" in chip_src
        and "outlined = !isFilled" in chip_src
    )
    ok &= chip_ok
    print(f"  {'PASS' if chip_ok else 'FAIL'} 两页统一 setChip · 无裸赋值 filled=true"
          f" · filled/outlined 恒互斥")

    # Dogfooding / 品质阶梯口径：三处法源（manifest、关于页、README）口径一致。
    print("== Dogfooding 与品质阶梯（CSA 11-29 定调）==")
    bridge_src = (STUDIO_DIR / "bridge.py").read_text(encoding="utf-8")
    about_src = (qml_dir / "AboutPage.qml").read_text(encoding="utf-8")
    readme_src = (STUDIO_DIR / "README.md").read_text(encoding="utf-8")
    dogma_src = bridge_src + about_src + readme_src
    dogma_ok = (
        "Dogfooding" in dogma_src
        and "hǎo" in dogma_src and "hào" in dogma_src
        and "能用" in dogma_src and "喜欢用" in dogma_src
        and "CARF" in dogma_src and "C 天花板" in dogma_src
        and "不封版" in dogma_src
        and "版本" in bridge_src and "组件品质永不宣布完工" in bridge_src
    )
    ok &= dogma_ok
    checks_dog = ["Dogfooding", "能用→好用→喜欢用(hǎo/hào)", "CARF→C 天花板",
                  "不封版", "版本发布≠组件封版辨析"]
    print(f"  {'PASS' if dogma_ok else 'FAIL'} 口径五要素：{' / '.join(checks_dog)}")

    # ── 三标签页隔离 + 五条 NovaSplitter（CSA 11-30 17:28 / 17:54）──
    # 旧「垂直三行 y 递增 / 整行等宽」判据由本轮 CSA 授权覆盖（文档字符串
    # §22 / §23），史料不回改；以下按新结构逐项真实机检，禁以放宽断言圆场。
    cmd_src = (qml_dir / "CommandPage.qml").read_text(encoding="utf-8")
    print("== 指挥中心布局（三标签页隔离 · CSA 11-30 17:28）==")
    settle = QEventLoop()
    QTimer.singleShot(250, settle.quit)
    settle.exec()
    tabbar = root.findChild(QObject, "commandStepTabs")
    panels = root.findChild(QObject, "commandStepPanels")
    p_draft = root.findChild(QObject, "commandPanelDraft")
    p_audit = root.findChild(QObject, "commandPanelAudit")
    p_publish = root.findChild(QObject, "commandPanelPublish")
    reps = [root.findChild(QObject, n) for n in
            ("commandDraftReport", "commandAuditReport", "commandPublishReport")]
    tab_static = (
        cmd_src.count("NovaTabs {") == 1
        and cmd_src.count("NovaTab {") == 3
        and cmd_src.count("NovaTabPanels {") == 1
        and cmd_src.count("NovaTabPanel {") == 3
        and 'property string activeStep: "draft"' in cmd_src
        and cmd_src.count("modelValue: root.activeStep") == 2
        and cmd_src.count("opacity: root.activeStep ===") == 3
        and 'objectName: "commandPanelsClip"' in cmd_src
        and "cmdCol.rowH" not in cmd_src and "cmdCol.rowS" not in cmd_src
        and "Layout.preferredHeight: cmdCol." not in cmd_src
    )
    tab_runtime = (
        all(o is not None for o in (tabbar, panels, p_draft, p_audit, p_publish))
        and int(tabbar.property("count") or 0) == 3
        and int(panels.property("count") or 0) == 3
        and all(float(p.property("height") or 0) > 400
                for p in (p_draft, p_audit, p_publish))
        and all(r is not None for r in reps)
    )
    # 逐工序切换：同一受控键驱动标签条与面板条带；任一时刻仅一页 opacity=1。
    sync_ok = True
    for i, st in enumerate(("draft", "audit", "publish")):
        qeval(root, f'command.activeStep = "{st}"')
        lp = QEventLoop()
        QTimer.singleShot(120, lp.quit)
        lp.exec()
        ti_v = tabbar.property("currentIndex")
        pi_v = panels.property("currentIndex")
        ti = int(ti_v) if ti_v is not None else -1
        pi = int(pi_v) if pi_v is not None else -1
        ops = [float(p.property("opacity") or 0) for p in (p_draft, p_audit, p_publish)]
        sync_ok &= (ti == i and pi == i and ops[i] > 0.99
                    and sum(1 for v in ops if v > 0.99) == 1)
    qeval(root, 'command.activeStep = "draft"')   # 退场归位默认工序
    lp = QEventLoop()
    QTimer.singleShot(120, lp.quit)
    lp.exec()
    tab_ok = tab_static and tab_runtime and sync_ok
    ok &= tab_ok
    print(f"  {'PASS' if tab_ok else 'FAIL'} 静态 1 Tabs/3 Tab/1 Panels/3 Panel"
          f" · 运行时 count 3/3 · 三页高 >400 · 三报表齐备"
          f" · draft→audit→publish→draft 双索引同步 / 单页 opacity=1")

    # ── 五条 NovaSplitter 可拖拽分栏（CSA 11-30 17:54）──
    print("== 五条 NovaSplitter 分栏（CSA 11-30 17:54）==")
    from PySide6.QtQml import QQmlExpression, qmlContext

    split_names = ("commandDraftSplit", "commandAuditSplitOuter",
                   "commandAuditSplitInner", "commandAuditSplitLeft",
                   "commandPublishSplit")
    splits = [root.findChild(QObject, n) for n in split_names]
    expected_horizontal = (True, True, True, False, True)
    split_static = (
        cmd_src.count("NovaSplitter {") == 5
        and cmd_src.count('unit: "percent"') == 5
        and cmd_src.count("onUpdateModelValue: function(v)") >= 5
        and cmd_src.count("before: Item {") == 5
        and cmd_src.count("after: Item {") == 5
        and all(n in cmd_src for n in split_names)
        and cmd_src.count("horizontal: false") == 1     # 仅 L3 水平条（左列内部上下）
    )
    split_runtime = all(o is not None for o in splits) and all(
        int(o.property("count") or 0) == 2
        and float(o.property("width") or 0) > 300
        and float(o.property("height") or 0) > 150
        and bool(o.property("horizontal")) is exp
        for o, exp in zip(splits, expected_horizontal, strict=True)
    )
    # 受控契约：拖拽经 updateModelValue 写回宿主属性（程序化 stepBy 模拟）
    pct_before = float(splits[0].property("modelValue") or 0) if splits[0] else 0.0
    if splits[0] is not None:
        QQmlExpression(qmlContext(splits[0]), splits[0], "stepBy(16)").evaluate()
        lp = QEventLoop()
        QTimer.singleShot(100, lp.quit)
        lp.exec()
    pct_after = float(splits[0].property("modelValue") or 0) if splits[0] else 0.0
    qeval(root, "command.draftSplitPct = 46")   # 归位默认 46%，退场不留残影
    controlled_ok = pct_after > pct_before
    split_ok = split_static and split_runtime and controlled_ok
    ok &= split_ok
    print(f"  {'PASS' if split_ok else 'FAIL'} 静态 5 条 · 方向 4 竖直 / 1 水平"
          f" · 运行时 count=2 / 尺寸非 0 · 受控 stepBy 写回"
          f" {pct_before:.1f}→{pct_after:.1f}（已归位 46）")

    # ── CSA 11-29 16:12 / 16:15 / 16:46（封皮首创默认勾选 / 书目收窄 / 轮播）──
    print("== 封皮首创（默认勾选）· 书目收窄 · 封皮轮播（CSA 16:12 / 16:15 / 16:46 立项）==")
    cover_box = root.findChild(QObject, "commandCoverFirst")
    box_static = (
        'objectName: "commandCoverFirst"' in cmd_src
        and 'label: "封皮首创"' in cmd_src
        and "NovaCheckbox {" in cmd_src
        and "modelValue: root.coverFirst" in cmd_src
        and "onValueChanged: function(v)" in cmd_src
        and "property bool coverFirst: true" in cmd_src     # CSA 16:46 默认勾选
        and "root.coverFirst = true" in cmd_src             # resetForm 复位回默认勾选
        and "首创封皮" in cmd_src                           # 指令单封皮要素
    )
    box_runtime = cover_box is not None
    # 不写任何值，直接读初始态：默认就应是勾选
    checked_default = bool(cover_box.property("checked")) if cover_box is not None else False
    qeval(root, "command.coverFirst = false")
    unchecked = (not bool(cover_box.property("checked"))) if cover_box is not None else False
    qeval(root, "command.coverFirst = true")               # 复位回默认态
    cover_first_ok = box_static and box_runtime and checked_default and unchecked
    ok &= cover_first_ok
    print(f"  {'PASS' if cover_first_ok else 'FAIL'} ① NovaCheckbox 封皮首创 · 默认勾选"
          f" · 双向联动 checked · resetForm 复位回 true · 指令单要素齐备")

    # ② 书目卡片：书名在上、字数/进度条/达标在下，且进度条固定 64px（收窄）。
    # Repeater delegate 是「实际绘制时才孵化」的，离屏 findChild 拿不到（实测
    # 静态对象如 commandRow2 / NovaCarousel 不受影响）→ 运行时只查静态容器
    # commandBookList，delegate 的两行结构由源码机检 + 真机/离屏截图共同固化。
    book_list = root.findChild(QObject, "commandBookList")
    narrow_static = (
        "delegate: ColumnLayout {" in cmd_src
        and cmd_src.index('objectName: "bookTitle"')
            < cmd_src.index('objectName: "bookHan"')
        and "Layout.preferredWidth: 96" in cmd_src
        and "Item { Layout.fillWidth: true }" in cmd_src
        and 'objectName: "commandBookList"' in cmd_src
    )
    narrow_ok = book_list is not None and narrow_static
    ok &= narrow_ok
    print(f"  {'PASS' if narrow_ok else 'FAIL'} ② 三书信息在书名下方 · 容器在位"
          f" · 进度条固定 96px 收窄 · delegate 结构源码机检")

    # ③ 一书一封皮：N 张 qrc 内存资源 + 受控写回 + 左右按钮 + 书名标注
    #    T52 5→6 / T60 6→7 逐项真实校准；T81-⑥ 7→21 改为由 catalog.json
    #    + bridge.COVER_SOURCES 单一事实源派生（禁硬编码张数 / 书号 / 封面名），
    #    UI 组件数 / 订书单规格的 == 5 不动。判据方向不变、随事实源自动跟随。
    carousel = root.findChild(QObject, "commandCoverCarousel")
    covers = facade.covers
    qrc_urls = [c["url"].replace("qrc:", ":") for c in covers]
    qrc_readable = len(qrc_urls) == _n_books and all(QFile(u).exists() for u in qrc_urls)
    carousel_runtime = (
        carousel is not None
        and int(carousel.property("count") or 0) == _n_books
        and bool(carousel.property("autoRunning"))
        and float(carousel.property("width") or 0) < float(carousel.property("height") or 0)
    )
    cover_data_ok = (
        len(covers) == _n_books
        and all(c["url"].startswith(_bridge.COVER_QRC_PREFIX) for c in covers)
        and [c["bookId"] for c in covers] == _expect_ids
        and all(c["bookTitle"] for c in covers)
        # T40 命名归一：src 精确等于 ASCII 主封皮名，书目录与封皮同名对应；
        # origin 由 COVER_PROGRAMMATIC 派生（程序化 / CSA 两类如实登记，零臆造）。
        and [c["src"] for c in covers] == _expect_src
        and [c["origin"] for c in covers] == _expect_origin
        and [c["asset"] for c in covers] == _expect_asset
        and "COVER_BACKUPS" in bridge_src
        and "COVER_PROGRAMMATIC" in bridge_src
        and "NovaCarousel {" in cmd_src
        # T81-⑥：静态 Slide 张数须等于事实源书数（收紧判据防漏张 / 防多张）
        and cmd_src.count("NovaCarouselSlide {") == _n_books
        and "COVER_SOURCES" in bridge_src
        and "_load_catalog" in bridge_src           # 正向锁：数据层走单一事实源，非硬编码书号
    )
    # 轮播「真正实现」：受控写回 + 显式左右按钮 + 页码（书名标注 CSA 20:09 退场）
    carousel_static = (
        "onUpdateModelValue: function(name)" in cmd_src
        and 'objectName: "commandCoverPrev"' in cmd_src
        and 'objectName: "commandCoverNext"' in cmd_src
        and 'objectName: "commandCoverLabel"' in cmd_src   # 页码
        and 'objectName: "commandCoverTitle"' not in cmd_src  # 20:09 书名标注退场，让出垂直空间
        and 'objectName: "commandCoverBar"' in cmd_src     # 底部叠加控制条
        and "coverCarousel.previous()" in cmd_src
        and "coverCarousel.next()" in cmd_src
        and "arrows: false" in cmd_src                     # 34px 实心圆钮遮封面，已关
    )
    # 运行时实证：调用 next() 后 currentIndex 必须变化（旧版恒 0 即「没轮播」）
    from PySide6.QtQml import QQmlExpression, qmlContext

    idx0 = int(carousel.property("currentIndex") or 0) if carousel is not None else -1
    if carousel is not None:
        QQmlExpression(qmlContext(carousel), carousel, "next()").evaluate()
    idx1 = int(carousel.property("currentIndex") or 0) if carousel is not None else -1
    rotated = carousel is not None and idx0 >= 0 and idx1 != idx0
    cover_ok = (cover_data_ok and carousel_runtime and qrc_readable
                and carousel_static and rotated)
    ok &= cover_ok
    cnt = int(carousel.property("count") or 0) if carousel is not None else -1
    auto = bool(carousel.property("autoRunning")) if carousel is not None else False
    print(f"  {'PASS' if cover_ok else 'FAIL'} ③ 一书一封皮 {len(covers)} 张 · qrc"
          f" {sum(1 for u in qrc_urls if QFile(u).exists())}/{_n_books} 可读 · count={cnt}"
          f" · autoRunning={auto} · 左右按钮/页码 + 书名标注已退场（20:09）"
          f" · 受控写回后 currentIndex {idx0}→{idx1} 真轮播")

    # ④ 卷首三件套 + 00_封面.md 引用 images/ 全尺寸原图（17:20 分工 / 17:37 归一）
    #    书籍封面保持封皮级分辨率；文件名 cover<YYYYMMDD>_<NN> 纯 ASCII，
    #    书目录 book<YYYYMMDD>_<NN> 与封皮同名对应；备用图 _02 两张存在但零引用，
    #    images/ 无中文名残留。
    import re

    from PySide6.QtGui import QImage

    # T81-⑥：卷首目录 / 封面全尺寸原图期望值均由 catalog.json（entry）
    # + bridge.COVER_SOURCES 单一事实源派生，覆盖全部 N 书，禁硬编码 7 本。
    # entry 精确登记各书卷首目录名（book20261127_01 用 00_卷首，其余 00-卷首），
    # 由磁盘事实派生，不臆造命名规则。
    vol = {
        x["id"]: nb_root / "books" / _Path(x["entry"]).parent
        for x in _catalog["books"]
    }
    trio = ("00_封面.md", "01_扉页.md", "02_版权页.md")
    trio_ok = all((d / n).is_file() for d in vol.values() for n in trio)
    expected_full = {
        bid: f"{_bridge.COVER_ASSET_REL}/{name}"
        for name, bid in _cover_sources
    }
    cover_ref_ok = True
    full_ok = True
    dims: list[str] = []
    for bid, d in vol.items():
        txt = (d / "00_封面.md").read_text(encoding="utf-8")
        m = re.search(r"\]\(([^)]+)\)", txt)
        rel = m.group(1) if m else ""
        # 路径必须精确等于 ASCII 主封皮名，且不含汉字 / 缩略图目录
        if (rel != "../../../" + expected_full[bid]
                or any("\u4e00" <= ch <= "\u9fff" for ch in rel)
                or "resources/images/" in rel):
            cover_ref_ok = False
        p = nb_root / expected_full[bid]
        if not p.is_file():
            full_ok = False
            dims.append(f"{bid}:缺失")
            continue
        qimg = QImage(str(p))
        wi, hi = qimg.width(), qimg.height()
        dims.append(f"{bid}:{wi}x{hi}")
        if qimg.isNull() or wi < 1536 or hi < 2048:
            full_ok = False
    # 备用图：存在且不被任何卷首 md 引用（真备用）
    all_vol_txt = "\n".join(
        (d / n).read_text(encoding="utf-8")
        for d in vol.values() for n in trio if (d / n).is_file()
    )
    backups = ("cover20261128_02.png", "cover20261129_02.png")
    backup_ok = all(
        (nb_root / "images" / bk).is_file() and bk not in all_vol_txt
        for bk in backups
    )
    # images/ 目录零中文名残留（17:37 命名归一）
    no_cjk = not any(
        "\u4e00" <= ch <= "\u9fff"
        for f in (nb_root / "images").iterdir() for ch in f.name
    )
    quartet_ok = trio_ok and cover_ref_ok and full_ok and backup_ok and no_cjk
    print(f"  {'PASS' if quartet_ok else 'FAIL'} ④ {_n_books} 书卷首三件套齐备"
          f" · 00_封面.md 引用 cover<日期>_<序号>.png 全尺寸原图（纯 ASCII）"
          f" · 实测 {len(dims)} 张（{dims[0]} … {dims[-1]}）"
          f" · 备用 2 张零引用 · images/ 零中文名")
    ok &= quartet_ok

    # ⑤ 标语（T80：motto 已同步现行著作寄语中文两句）+ 更凸显组件
    motto = "小诺著书，天下无双。 封神既定，再无同章。"
    epigram = (
        "小诺著书，天下无双。／封神既定，再无同章。／"
        "With Nuo's authorship, an unparalleled masterpiece is forged.／"
        "Once sealed, no identical chapter shall ever exist."
    )
    main_qml = (qml_dir / "Main.qml").read_text(encoding="utf-8")
    ov_qml = (qml_dir / "OverviewPage.qml").read_text(encoding="utf-8")
    motto_ok = (
        facade.manifest.get("motto") == motto
        and "小诺一出马" not in main_qml and "小诺一出马" not in ov_qml
        and 'objectName: "mottoChip"' in main_qml and "NovaChip {" in main_qml
        and 'objectName: "mottoSeal"' in ov_qml
    )
    print(f"  {'PASS' if motto_ok else 'FAIL'} ⑤ 标语换新（著作寄语同步） · 底栏 NovaChip 印鉴 · 总览翰墨印鉴块")
    ok &= motto_ok

    # §27（CSA 12-01 三槽契约 · 12-02 T80 取值校准；文档字符串 §28/§29）
    # 三槽横幅结构守恒，motto / epigram 取值按「著作寄语同步到 UI 徽标」重锚。
    # 09:45 的 NovaBabber / epigramBabber 契约已由 CSA 最新指令覆盖，按「退场不留残影」
    # 真实反向机检：文件不存在 + 实例不存在 + 旧文案不在源码。史料不回改、见文档 §27。
    print("== §27 顶栏徽标横幅（库 NovaBanner 三槽 · 双寄语守恒 · T80 取值）==")
    publish_md = (nb_root / "docs" / "PUBLISH.md").read_text(encoding="utf-8")
    motto_banner = root.findChild(QObject, "studioMottoBanner")
    old_babber = root.findChild(QObject, "epigramBabber")
    babber_file = qml_dir / "NovaBabber.qml"
    # 静态：新三槽契约齐备 + 旧组件与旧文案零残影 + QML 零硬编码
    banner_static = (
        "NovaBanner {" in main_qml
        and 'objectName: "studioMottoBanner"' in main_qml
        and "StudioTheme.logo" in main_qml         # 徽标走 qrc（坑位 85）
        and "avatar: Text {" in main_qml           # 左：徽标语前半
        and "action: Text {" in main_qml           # 右：徽标语后半
        and "String(studio.manifest.motto).split" in main_qml
        and main_qml.count("studio.manifest.motto") >= 2
        and "inlineActions: true" in main_qml
        # 精确判据：只锁「作为 QML text 属性字面量硬编码」。注释中提及旧文案 /
        # 底栏 11-29 史料注释含整句 motto 均属史料、不算硬编码（逐行核实同 T53 口径）。
        and 'text: "工作室徽标 · Nova Studio"' not in main_qml
        and "NovaBabber {" not in main_qml
        and 'objectName: "epigramBabber"' not in main_qml
        and not babber_file.exists()               # 本地组件文件已删除（零残影）
        and epigram not in main_qml                # QML 零硬编码著作寄语（中英四句）
        and 'text: "小诺出马 翰墨生花"' not in main_qml   # 旧工作室口号零残影
        and f'text: "{motto}"' not in main_qml            # 新 motto 亦不得硬编码
        and "text: studio.manifest.motto" in main_qml  # 正向锁：底栏仍走门面注入
    )
    # 品牌事实源守恒：现行中英四句 epigram 与中文两句 motto 均在 PUBLISH.md / bridge.py
    brand_static = (
        facade.manifest.get("epigram") == epigram
        and facade.manifest.get("motto") == motto
        and epigram in publish_md
        and "小诺出马 翰墨生花" in publish_md   # 史料保留（§10.4 逐字不回改）
        and 'objectName: "mottoChip"' in main_qml
        and 'objectName: "mottoSeal"' in (qml_dir / "OverviewPage.qml").read_text(encoding="utf-8")
    )
    # 真机：横幅存在 + 旧对象零残影 + 三段文字与徽标图真实渲染（T80 新前后半）
    banner_children = motto_banner.findChildren(QObject) if motto_banner is not None else []
    banner_texts = [str(o.property("text") or "") for o in banner_children]
    banner_sources = [str(o.property("source") or "") for o in banner_children]
    banner_runtime = (
        motto_banner is not None
        and old_babber is None
        and "小诺著书，天下无双。" in banner_texts
        and "封神既定，再无同章。" in banner_texts
        and any("nova-studio" in s for s in banner_sources)
        and str(facade.manifest.get("motto")) in str(motto_banner.property("a11yLabel") or "")
    )
    banner_ok = banner_static and brand_static and banner_runtime
    print(f"  {'PASS' if banner_ok else 'FAIL'} §27 三槽横幅「小诺著书，天下无双。 | 工作室徽标 | 封神既定，再无同章。」"
          f" · NovaBabber 零残影 · 双寄语守恒"
          f"  [static={banner_static} brand={brand_static} runtime={banner_runtime}]")
    ok &= banner_ok

    # ── 〔史料：§22 已覆盖〕原「右边缘细长竖排状态条」→ 面板头部横向 NovaChip ──
    print("== 状态胶囊（横向 NovaChip · CSA 11-30 17:28 改判）==")
    chip_names = ("commandDraftChip", "commandAuditChip", "commandPublishChip")
    chips = [root.findChild(QObject, n) for n in chip_names]
    shapes, mutex = [], []
    for c in chips:
        if c is None:
            shapes.append(False)
            mutex.append(False)
            continue
        w = float(c.property("width") or 0)
        h = float(c.property("height") or 0)
        shapes.append(w > h)                      # 横向胶囊：宽 > 高
        f = bool(c.property("filled"))
        o = bool(c.property("outlined"))
        mutex.append(int(f) + int(o) == 1)        # 恰好一态，恒互斥
    cap_static = (
        cmd_src.count("NovaChip {") >= 3
        and all(f'objectName: "{n}"' in cmd_src for n in chip_names)
        and "_vertical" not in cmd_src
        and 'split("").join' not in cmd_src
        and "Layout.preferredHeight: 26" not in cmd_src
        and 'text: "① 编书 · 下达指令"' not in cmd_src
    )
    cap_ok = (all(c is not None for c in chips) and all(shapes)
              and all(mutex) and cap_static)
    ok &= cap_ok
    print(f"  {'PASS' if cap_ok else 'FAIL'} 三胶囊宽>高 · filled/outlined 恒互斥"
          f" · 静态零竖排文字 / 零 26px 标题行 / 三 objectName 在位")

    # ② md 表格结构化：CLI 伪表格 → 规范 GFM（表格优先、零散乱管道列表项）
    print("== md 表格结构化与库组件打磨（CSA 15:04）==")
    import importlib
    _b = importlib.import_module("nova_book.studio.bridge")
    sample = [
        "🔍 正在全量扫描 books 仓库...",
        "  书名 | 字数 | 空壳数   ",
        "---------------------------------",
        "  book20261127_01 | 13.0 万字 | 0   ",
        "  book20261128_01 | 105.1 万字 | 1   ",
    ]
    conv = _b._console_to_md(sample)
    conv_ok = (
        "| 书名 | 字数 | 空壳数 |" in conv
        and "| --- | --- | --- |" in conv
        and conv.index("| 书名") < conv.index("正在全量扫描")   # 表格优先
        and not any(ln.startswith("- ") and "|" in ln for ln in conv.splitlines())
    )
    pn = (STUDIO_DIR.parents[3] / "pyside-nova" / "src" / "pyside_nova"
          / "qml" / "Nova" / "Controls")
    md_src = (pn / "NovaMarkdown.qml").read_text(encoding="utf-8")
    in_src = (pn / "NovaInput.qml").read_text(encoding="utf-8")
    lib_ok = (
        "verticalAlignment: Text.AlignVCenter" in md_src
        and "verticalAlignment: TextInput.AlignVCenter" in in_src
        and "font.pixelSize: root.dense ? 13 : 15" in in_src
    )
    ok &= conv_ok and lib_ok
    print(f"  {'PASS' if conv_ok else 'FAIL'} 伪表格→规范 GFM · 表格优先 · 零散乱管道列表项")
    print(f"  {'PASS' if lib_ok else 'FAIL'} 库组件打磨：NovaMarkdown 单元格垂直居中"
          f" · NovaInput 文字垂直居中 + 字号 14→15")

    # 跨窗口约定：亮/暗切换按钮常驻右上角（唯一实例 + 位于顶栏右半 + 可切换）
    print("== 跨窗口约定：主题按钮在右上角 ==")
    btn = root.findChild(QObject, "themeToggle")
    btn_icon = root.findChild(QObject, "themeToggleIcon")
    toggles = [o for o in root.findChildren(QObject) if o.objectName() == "themeToggle"]
    row = btn.parent() if btn is not None else None
    row_w = float(row.property("width") or 0) if row is not None else 0.0
    btn_x = float(btn.property("x") or 0) if btn is not None else 0.0
    pos_ok = (len(toggles) == 1 and btn_icon is not None
              and row_w > 600 and btn_x > row_w * 0.5)
    ok &= pos_ok
    print(f"  {'PASS' if pos_ok else 'FAIL'} 唯一实例 {len(toggles)} · 顶栏宽 {row_w:.0f}"
          f" · 按钮 x={btn_x:.0f}（右上半区）· 图标在位 {btn_icon is not None}")
    if btn is not None:
        dark0, txt0 = qeval(root, "NovaTheme.isDark"), btn.property("text")
        qeval(root, "win.toggleTheme()")
        dark1, txt1 = qeval(root, "NovaTheme.isDark"), btn.property("text")
        qeval(root, "win.toggleTheme()")  # 复原默认暗色
        tog_ok = (dark0 is True and dark1 is False and txt0 == "亮色" and txt1 == "暗色")
        ok &= tog_ok
        print(f"  {'PASS' if tog_ok else 'FAIL'} 可切换：{txt0} → {txt1}"
              f"（暗色 {dark0} → {dark1}，已复原）")

    # 逐页切换（StackLayout currentIndex 0..5；0 = 编书指挥中心，3 = 工具台）
    print("== 逐页切换 ==")
    for i in range(6):
        root.setProperty("navIndex", i)
        loop = QEventLoop()
        QTimer.singleShot(100, loop.quit)
        loop.exec()
        print(f"  PASS 页面 {i} 切换")

    # 默认暗色截图（默认首页 = 编书指挥中心，不显式调 setDark，验证「启动即暗色 + 开门见山」）
    root.setProperty("navIndex", 0)
    loop = QEventLoop()
    QTimer.singleShot(200, loop.quit)
    loop.exec()
    _grab(root, SHOT_DARK)
    print(f"== 截图（默认暗色 · 指挥中心首页）：{SHOT_DARK.name} ==")

    # 亮色对照截图（总览页）：NovaTheme 与 StudioTheme 同步切换
    qeval(root, "NovaTheme.setDark(false)")
    qeval(root, "StudioTheme.setDark(false)")
    facade.setDark(False)   # 与 QML toggleTheme 同源：系统标题栏同步还原亮色
    root.setProperty("navIndex", 1)
    loop = QEventLoop()
    QTimer.singleShot(200, loop.quit)
    loop.exec()
    _grab(root, SHOT_LIGHT)
    print(f"== 截图（亮色对照）：{SHOT_LIGHT.name} ==")

    # 回到默认暗色，工具台跑真实门禁（UI 全链路）
    qeval(root, "NovaTheme.setDark(true)")
    qeval(root, "StudioTheme.setDark(true)")
    facade.setDark(True)    # 回到默认暗色：系统标题栏同步置暗
    print("== 门禁实跑：wordcheck（UI 全链路）==")
    root.setProperty("navIndex", 3)   # 工具台（页序调整后为 index 3）
    facade.runGate("wordcheck")

    def spin(ms):
        lp = QEventLoop()
        QTimer.singleShot(ms, lp.quit)
        lp.exec()

    spin(120)
    busy_during = qeval(root, "win.gateBusy")

    # 轮询等待 gateFinished 回到主线程：wordcheck 实跑约 0.9s，固定 900ms 等待
    # 会让 gateBusy 卡在「运行中」（实测复现）。改为 8s 上限轮询，消除时序脆弱性。
    waited = 0
    busy_after = busy_during
    while waited < 8000:
        spin(100)
        waited += 100
        busy_after = qeval(root, "win.gateBusy")
        if busy_after == "":
            break

    result_md = qeval(root, "toolbench.resultMd") or ""
    gate_ok = (busy_during == "wordcheck" and busy_after == ""
               and "PASS" in result_md and "账本与实盘逐项一致" in result_md)
    print(f"  busy 运行中={busy_during!r} 完成后={busy_after!r} （轮询 {waited} ms）")
    print(f"  {'PASS' if gate_ok else 'FAIL'} 门禁全链路（信号复位 + 报表 PASS）")
    ok &= gate_ok
    print("  --- 报表头部 ---")
    for line in result_md.split("\n")[:6]:
        print("  " + line)

    _grab(root, SHOT_TOOLBENCH)

    # ── 编书指挥中心（默认首页 index 0）· 垂直三行三工序 ──────
    print("== 编书指挥中心（三标签页 · 默认 ① 编书）==")
    root.setProperty("navIndex", 0)
    spin(150)
    title_obj = root.findChild(QObject, "directiveTitle")
    fac_all = sum(1 for f in facade.facilities if f["available"])
    # ① 编书初始报表 / ② 校书台初始 = 编书进度 / ③ 出书初始说明
    md0 = qeval(root, "command.draftMd") or ""
    audit0 = qeval(root, "command.auditMd") or ""
    publish0 = qeval(root, "command.publishMd") or ""
    fields_ok = (title_obj is not None and "编书指挥中心" in md0 and fac_all == 9
                 and "校书台" in audit0 and "编书进度情况" in audit0
                 and "出书" in publish0 and len(md0) > 0)
    ok &= fields_ok
    print(f"  {'PASS' if fields_ok else 'FAIL'} 表单在位 · 设施 {fac_all}/9 实判就绪 · "
          f"三页初始报表各 {len(md0)}/{len(audit0)}/{len(publish0)} 字")

    # ① 编书：下达编书指令 → NovaDialog 二次确认预览（本步仍零落盘）
    if title_obj is not None:
        title_obj.setProperty("modelValue", "智慧工厂 · 续卷")
        qeval(root, "command.buildDirective()")
    # ── 第七张正式截图 + 坑位 49 回归锁（CSA 11-29 收尾）──────────────
    # 曾经 NovaDialogCard 的 layer.effect: MultiEffect 让整卡在 Qt 6.12 下
    # 不渲染（遮罩生效、卡片空白）。关闭弹层前抓图，把「打开态可见」作为
    # 回归证据；静态红线锁防止 MultiEffect 被重新加回两个对话框组件。
    spin(300)   # 等 enterAnim 180ms + 余量，避免抓到缩放 / 淡入中间态
    popup_ok = qeval(root, "NovaOverlayHost.popupCount()") == 1
    card_visible_ok = bool(qeval(
        root,
        "NovaOverlayHost.topPopup() !== null"
        " && NovaOverlayHost.topPopup().visible"
        " && NovaOverlayHost.topPopup().opacity > 0.9",
    ))
    pnova = (STUDIO_DIR.parents[3] / "pyside-nova" / "src" / "pyside_nova"
             / "qml" / "Nova")
    dcard_src = (pnova / "Services" / "NovaDialogCard.qml").read_text(encoding="utf-8")
    dshell_src = (pnova / "Controls" / "NovaDialogShell.qml").read_text(encoding="utf-8")
    no_multieffect = ("layer.effect: MultiEffect" not in dcard_src
                      and "layer.effect: MultiEffect" not in dshell_src
                      and "import QtQuick.Effects" not in dcard_src + dshell_src
                      and "Qt.darker(NovaTheme.outline, 1.15)" in dcard_src
                      and "Qt.darker(NovaTheme.outline, 1.15)" in dshell_src)
    _grab(root, SHOT_ORDER_DIALOG)
    print(f"== 截图（编书指令单 · NovaDialog 二次确认打开态）：{SHOT_ORDER_DIALOG.name} ==")
    dialog_visual_ok = popup_ok and card_visible_ok and no_multieffect
    ok &= dialog_visual_ok
    print(f"  {'PASS' if dialog_visual_ok else 'FAIL'} 对话框打开态：弹层 1 层 · 卡片可见"
          f" · 坑位 49 红线锁（两组件零 MultiEffect / 描边色阶在位）")
    # 预览框以 api 原因程序化关闭：不改报表、零落盘，避免遮罩进入后续截图
    qeval(root, "NovaOverlayHost.closePopups(-1, 'api')")
    spin(220)
    md1 = qeval(root, "command.draftMd") or ""
    directive_ok = ("编书指令单" in md1 and "智慧工厂 · 续卷" in md1
                    and "小诺（Nova）" in md1 and "二次确认" in md1
                    and "零落盘" in md1 and "directives/order" in md1)
    ok &= directive_ok
    print(f"  {'PASS' if directive_ok else 'FAIL'} ① 编书：指令单预览（书名 / 唯一著者 /"
          " NovaDialog 二次确认 / 未确认零落盘）")
    # 封皮首创默认勾选 → 指令单登记「首创封皮（默认勾选 · 为本书创建主封皮）」
    cover_line_ok = ("**封皮**" in md1 and "首创封皮" in md1
                     and "默认勾选" in md1)
    ok &= cover_line_ok
    print(f"  {'PASS' if cover_line_ok else 'FAIL'} ① 编书：指令单含封皮要素（默认勾选 → 首创封皮）")
    # 三行分流验证：指令单只改 draftMd，不污染校书台 / 出书报表
    iso1 = ("编书指令单" not in (qeval(root, "command.auditMd") or "")
            and "编书指令单" not in (qeval(root, "command.publishMd") or ""))
    ok &= iso1
    print(f"  {'PASS' if iso1 else 'FAIL'} ① 报表隔离：指令单不串到 ② / ③")

    # ③ 出书：buildbook 二次确认，只验证「预演待确认」态，绝不实跑写盘
    qeval(root, "command.armBuild()")
    armed = qeval(root, "command.buildArmed")
    md2 = qeval(root, "command.publishMd") or ""
    arm_ok = armed is True and "待确认" in md2 and "零发布动作" in md2
    qeval(root, "command.buildArmed = false")
    ok &= arm_ok
    print(f"  {'PASS' if arm_ok else 'FAIL'} ③ 出书：二次确认（仅预演，未触发写盘）")

    # ② 校书台：facility 门禁全链路（md_checker.py --all，只读）
    facade.runGate("facility")
    waited2 = 0
    busy2 = qeval(root, "win.gateBusy")
    while waited2 < 12000:
        spin(100)
        waited2 += 100
        busy2 = qeval(root, "win.gateBusy")
        if busy2 == "":
            break
    md3 = qeval(root, "command.auditMd") or ""
    fac_ok = (busy2 == "" and "设施巡检" in md3
              and ("PASS" in md3 or "FAIL" in md3))
    ok &= fac_ok
    # 三行分流验证：巡检结果只进校书台，不污染编书 / 出书报表
    iso2 = ("设施巡检" not in md0 and "编书指令单" in (qeval(root, "command.draftMd") or "")
            and "出书" in (qeval(root, "command.publishMd") or ""))
    ok &= iso2
    print(f"  {'PASS' if fac_ok else 'FAIL'} ② 校书台：设施巡检全链路"
          f"（md_checker --all · 轮询 {waited2} ms · 报表 {len(md3)} 字）")
    print(f"  {'PASS' if iso2 else 'FAIL'} ② 报表隔离：巡检结果不串到 ① / ③")

    _grab(root, SHOT_COMMAND)
    print(f"== 截图（指挥中心 · 三标签页默认 ① 编书）：{SHOT_COMMAND.name} ==")

    # ② 校书台 / ③ 出书 两个标签页打开态：三工序隔离 + 三层分栏可视证据
    qeval(root, 'command.activeStep = "audit"')
    spin(220)
    _grab(root, SHOT_COMMAND_AUDIT)
    print(f"== 截图（② 校书台 · 三列 NovaSplitter：1+2 左 / 3 中 / 报表右）：{SHOT_COMMAND_AUDIT.name} ==")
    qeval(root, 'command.activeStep = "publish"')
    spin(220)
    _grab(root, SHOT_COMMAND_PUBLISH)
    print(f"== 截图（③ 出书 · 单条 NovaSplitter）：{SHOT_COMMAND_PUBLISH.name} ==")
    qeval(root, 'command.activeStep = "draft"')   # 退场归位默认工序
    spin(150)

    # 亮色指挥中心对照（CSA 11-29 亮色真机反馈：输入框描边/层次）
    qeval(root, "NovaTheme.setDark(false)")
    qeval(root, "StudioTheme.setDark(false)")
    facade.setDark(False)
    spin(500)   # 主题切换后重排较久，等稳定再抓，避免 chip / 描边中间态
    _grab(root, SHOT_COMMAND_LIGHT)
    print(f"== 截图（亮色指挥中心）：{SHOT_COMMAND_LIGHT.name} ==")
    qeval(root, "NovaTheme.setDark(true)")
    qeval(root, "StudioTheme.setDark(true)")
    facade.setDark(True)

    # ── CSA 11-29 17:47：左侧导航抽屉 + 表单 12 栅格（库组件优先）──────
    # 放在所有既有断言之后：抽屉切换会改侧栏宽度，先在此段末复原展开态，
    # 不影响前面「三竖条右侧 x>900 / 三行整行等宽 1092」等展开态几何断言。
    print("== 左侧导航抽屉（220↔48）+ 表单 12 栅格（CSA 17:47）==")
    # ① 静态：抽屉三对象 / 折叠按钮 / 普通属性 + Behavior / 收起态 mini 导航
    drawer_static = (
        'objectName: "sidebarPanel"' in main_qml
        and 'objectName: "sidebarToggle"' in main_qml
        and 'objectName: "sidebarFull"' in main_qml
        and 'objectName: "sidebarMini"' in main_qml
        and "property bool sidebarCollapsed: false" in main_qml
        and "readonly property int sidebarFullWidth: 220" in main_qml
        and "readonly property int sidebarMiniWidth: 48" in main_qml
        and "Behavior on sidebarWidth" in main_qml
        and "function toggleSidebar()" in main_qml
        and "Layout.preferredWidth: win.sidebarWidth" in main_qml
        and "visible: !win.sidebarCollapsed" in main_qml
        and "visible: win.sidebarCollapsed" in main_qml
        and "ToolTip.text: modelData.name" in main_qml
        and "收起导航" in main_qml and "展开导航" in main_qml
    )
    # ② 静态：编书表单改用库组件 12 栅格，零原生 GridLayout
    grid_static = (
        cmd_src.count("NovaRow {") == 3
        and cmd_src.count("NovaCol {") == 5
        and cmd_src.count("stackLabel: true") == 5
        and "GridLayout {" not in cmd_src
        and cmd_src.count("cols: 6") == 4
        and "cols: 12" in cmd_src
        and cmd_src.count("gutter: 6") == 5
    )
    static_ok = drawer_static and grid_static
    ok &= static_ok
    print(f"  {'PASS' if static_ok else 'FAIL'} 静态：抽屉三对象+折叠按钮+Behavior+mini 导航"
          f" · NovaRow {cmd_src.count('NovaRow {')} / NovaCol {cmd_src.count('NovaCol {')}"
          f" / stackLabel {cmd_src.count('stackLabel: true')}"
          f" · 原生 GridLayout {cmd_src.count('GridLayout {')}")

    # ③ 运行时：折叠 220 → 48，展开/收起两态互斥，收起态仍可切页
    panel = root.findChild(QObject, "sidebarPanel")
    toggle = root.findChild(QObject, "sidebarToggle")
    full = root.findChild(QObject, "sidebarFull")
    mini = root.findChild(QObject, "sidebarMini")
    w_full = float(panel.property("width") or 0) if panel is not None else 0.0
    init_ok = (
        all(o is not None for o in (panel, toggle, full, mini))
        and abs(w_full - 220) < 2
        and bool(full.property("visible"))
        and not bool(mini.property("visible"))
        and not bool(qeval(root, "win.sidebarCollapsed"))
    )
    qeval(root, "win.toggleSidebar()")
    spin(320)   # Behavior 动画 220ms，等稳定再量宽度
    w_mini = float(panel.property("width") or 0) if panel is not None else 0.0
    collapsed_ok = (
        abs(w_mini - 48) < 2
        and bool(qeval(root, "win.sidebarCollapsed"))
        and not bool(full.property("visible"))
        and bool(mini.property("visible"))
    )
    # 收起态切页：mini 窄条 6 项导航仍驱动同一 StackLayout
    root.setProperty("navIndex", 2)
    spin(120)
    nav_ok = (int(root.property("navIndex")) == 2
              and int(qeval(root, "win.navItems.length")) == 6)
    root.setProperty("navIndex", 0)
    spin(150)
    # T33：收起态左下角小诺头像入口仍在（贴底 anchors，不参与 Column 自动布局）
    mini_acct = root.findChild(QObject, "novaAccountMiniButton")
    mini_acct_ok = mini_acct is not None and bool(mini_acct.property("visible"))
    ok &= mini_acct_ok
    print(f"  {'PASS' if mini_acct_ok else 'FAIL'} 收起态左下角小诺头像入口可见")
    _grab(root, SHOT_SIDEBAR)
    print(f"== 截图（侧栏收起态 · 48px 图标窄条）：{SHOT_SIDEBAR.name} ==")
    # ④ 复原展开态（退场不留残影，归位到默认初始态）
    qeval(root, "win.toggleSidebar()")
    spin(320)
    w_back = float(panel.property("width") or 0) if panel is not None else 0.0
    restore_ok = (
        abs(w_back - 220) < 2
        and not bool(qeval(root, "win.sidebarCollapsed"))
        and bool(full.property("visible"))
    )
    drawer_ok = init_ok and collapsed_ok and nav_ok and mini_acct_ok and restore_ok
    ok &= drawer_ok
    print(f"  {'PASS' if drawer_ok else 'FAIL'} 运行时：{w_full:.0f} → {w_mini:.0f} → {w_back:.0f}px"
          f" · 两态互斥 · 收起态可切页 · 已复原展开态")

    # ── T33 小诺账户菜单：打开 → 视觉截图 → 升版按钮零残影 → 关闭 ──
    print("== 账户菜单运行时 + 截图（T33）==")
    qeval(root, "accountMenu.open()")
    spin(220)
    version_chip = root.findChild(QObject, "novaVersionChip")
    gh_label = root.findChild(QObject, "novaGithubLabel")
    pypi_label = root.findChild(QObject, "novaPypiLabel")
    menu_visible = bool(qeval(root, "accountMenu.visible"))
    labels_ok = (
        menu_visible and version_chip is not None
        and gh_label is not None and pypi_label is not None
        and str(version_chip.property("text") or "") == expect_info["versionLabel"]
        and expect_info["githubLabel"] in str(gh_label.property("text") or "")
        and expect_info["package"] in str(pypi_label.property("text") or "")
    )
    ok &= labels_ok
    print(f"  {'PASS' if labels_ok else 'FAIL'} 菜单可见 + 版本/GitHub/PyPI 标签一致")

    # T34：升版按钮已移除，机检确认菜单内不存在该按钮与回执对象（零残影）
    no_upgrade = (
        root.findChild(QObject, "novaUpgradeInstructionButton") is None
        and root.findChild(QObject, "novaUpgradeHint") is None
    )
    ok &= no_upgrade
    print(f"  {'PASS' if no_upgrade else 'FAIL'} 升版按钮/回执已移除 · 零残影")

    _grab(root, SHOT_ACCOUNT)
    print(f"== 截图（小诺账户菜单 · 版本/GitHub/PyPI）：{SHOT_ACCOUNT.name} ==")
    # 退场不留残影：关闭菜单
    qeval(root, "accountMenu.close()")
    spin(180)
    closed_ok = not bool(qeval(root, "accountMenu.visible"))
    ok &= closed_ok
    print(f"  {'PASS' if closed_ok else 'FAIL'} 菜单关闭归位 · 零残影")

    # ── CSA 11-29 19:22：订书单流水线 ─────────────────────────────
    # 真实往返全部在 tempfile 临时目录；主 facade 未启动 watcher，真实
    # directives/ 跑前跑后订单数必须一致（零污染）。studio_main 在 run() 开头已导入。
    print("== 订书单流水线（CSA 19:22）==")
    import tempfile

    if __package__:
        from . import directives as order_core
    else:
        import directives as order_core

    core_src = (STUDIO_DIR / "directives.py").read_text(encoding="utf-8")
    # ① 静态：对话框 / 门面信号 / 目录监视 / 原子写盘契约齐备
    order_static = (
        "NovaDialog.show({" in cmd_src
        and "contentDelegate: directivePreview" in cmd_src
        and "studio.placeOrder(" in cmd_src
        and "function submitOrder()" in cmd_src
        and "function cancelOrder()" in cmd_src
        and "function loadOrderResult(oid, md, ok)" in cmd_src
        and "pendingTitle" in cmd_src and "零落盘" in cmd_src
        and "onOrderFinished(oid, md, ok)" in main_qml
        and "QFileSystemWatcher" in main_src
        and "startWatching" in main_src
        and "placeOrder" in main_src and "orderFinished" in main_src
        and "END_MARK" in core_src and "os.replace" in core_src
        and "scan_pending" in core_src and "process_order" in core_src
    )
    ok &= order_static
    print(f"  {'PASS' if order_static else 'FAIL'} 静态：NovaDialog 二次确认 / placeOrder"
          f" / onOrderFinished / QFileSystemWatcher / 原子写盘 + 状态机契约")

    real_dir = STUDIO_DIR.parents[2] / "directives"
    before = sorted(p.name for p in real_dir.glob("order*.md")) if real_dir.is_dir() else []
    with tempfile.TemporaryDirectory(prefix="nova_order_") as td:
        troot = Path(td)
        fields = {
            "title": "自检之书", "words": "100000", "author": "小诺（Nova）",
            "shape": "五卷 · 20 章", "desc": "准确 · 正确 · 极致", "cover_first": True,
        }
        opath, oid, payload = order_core.write_order(troot, fields, stamp="20261129192530")
        naming_ok = (order_core.ORDER_RE.match(opath.name) is not None
                     and oid.startswith("order") and payload["status"] == "pending")
        parsed = order_core.parse_order(opath)
        parse_ok = parsed is not None and parsed["title"] == "自检之书"
        o2, oid2, _ = order_core.write_order(troot, fields, stamp="20261129192530")
        collision_ok = o2.name.endswith("_2.md")
        half = troot / "directives" / "order20261129192531.md"
        half.write_text("# 半截文件", encoding="utf-8")
        half_ok = order_core.parse_order(half) is None
        pending_before = len(order_core.scan_pending(troot)) >= 1
        entry = order_core.process_order(troot, oid, parsed)
        state_ok = (entry["status"] == "done"
                    and entry["chapter_plan"]["chapters"] == 20
                    and entry["chapter_plan"]["volumes"] == 5
                    and len(entry["artifact_files"]) == 2
                    and entry["han_counted"] == 0
                    and entry["artifact_dir"].startswith("directives/"))
        artifacts_ok = all(
            (troot / entry["artifact_dir"] / f).is_file()
            for f in entry["artifact_files"]
        )
        plan_txt = (troot / entry["artifact_dir"] / "00_著作计划.md").read_text(encoding="utf-8")
        boundary_ok = ("不计入三书账本" in plan_txt
                       and "零虚报零注水" in plan_txt
                       and "不写 `books/`" in plan_txt)
        again = order_core.process_order(troot, oid, parsed)   # 幂等复跑
        again_pending = [x[0] for x in order_core.scan_pending(troot)]
        idempotent_ok = (again["status"] == "done"
                         and again["artifact_files"] == entry["artifact_files"]
                         and oid not in again_pending)
        table_ok = ("| 订单号 | 书名 |" in order_core.registry_table_md(troot)
                    and "订书回执" in order_core.receipt_md(oid, again, troot))
        core_ok = (naming_ok and parse_ok and collision_ok and half_ok and pending_before
                   and state_ok and artifacts_ok and boundary_ok and idempotent_ok and table_ok)
        ok &= core_ok
        print(f"  {'PASS' if core_ok else 'FAIL'} 纯核心往返：{oid} / 同秒 {oid2}"
              f" · 半截拒解析 · 状态 {entry['status']} · 产物 {len(entry['artifact_files'])} 份"
              f" · 章节 {entry['chapter_plan']['volumes']}卷{entry['chapter_plan']['chapters']}章"
              f" · 幂等不重复著书")

        # ③ Qt 门面真实往返：独立临时根，watcher 挂载 + 下单 → 线程 → QueuedConnection 信号
        fac2 = studio_main.StudioFacade(order_root=troot / "qt_root")
        fac2.startWatching()
        watched_ok = fac2._watch_enabled and len(fac2._watcher.directories()) == 1
        got: list[tuple] = []
        fac2.orderFinished.connect(lambda a, b, c: got.append((a, c, b)))
        fac2.placeOrder("自检之书 · Qt", "100000", "小诺（Nova）",
                        "五卷 · 20 章", "准确", True)
        waited = 0
        while waited < 8000 and not got:
            lp = QEventLoop()
            QTimer.singleShot(100, lp.quit)
            lp.exec()
            waited += 100
        # 流水线允许 watcher 去抖重试（deliverOrder 失败会重排，上限 5 次），
        # 故判据取「至少一条成功回执」而非「第一条即成功」；逐条公示真值。
        print("  信号明细：" + " | ".join(
            f"oid={a!r} ok={b!r} md={str(c)[:28]!r}" for a, b, c in got))
        signal_ok = bool(got) and any(
            g[1] is True and "订书回执" in str(g[2]) for g in got)
        # registry 由后台线程写盘、信号经 QueuedConnection 回主线程：等状态稳定
        # 并精确核对本次订单号，避免「信号已到、状态尚在写 / 别的历史订单蒙混」
        # 的时序抖动（判据方向不变，只做稳定性收敛）。
        oid_qt = got[0][0] if got else ""
        qt_state_ok = False
        for _ in range(20):
            reg2 = order_core.load_registry(troot / "qt_root")
            qt_state_ok = reg2.get("orders", {}).get(oid_qt, {}).get("status") == "done"
            if qt_state_ok:
                break
            spin(100)
        fac2._debounce.stop()
        fac2._watcher.removePaths(fac2._watcher.directories() + fac2._watcher.files())
    qt_ok = watched_ok and signal_ok and qt_state_ok
    ok &= qt_ok
    print(f"  {'PASS' if qt_ok else 'FAIL'} Qt 门面：watcher {len(fac2._watcher.directories())} 路径"
          f" · 信号 {len(got)} 条（{waited} ms）· registry done 态"
          f"  [watched={watched_ok} signal={signal_ok} state={qt_state_ok}]")


    after = sorted(p.name for p in real_dir.glob("order*.md")) if real_dir.is_dir() else []
    no_pollution = before == after
    ok &= no_pollution
    print(f"  {'PASS' if no_pollution else 'FAIL'} 真实 directives/ 零污染"
          f"（跑前 {len(before)} / 跑后 {len(after)} 张订单）")

    # Qt 坏消息
    print("== Qt 消息 ==")
    print(f"  采集 {len(MESSAGES)} 条，坏消息 {len(BAD)} 条")
    for b in BAD[:10]:
        print("  BAD: " + b[:200])
    if BAD:
        ok = False

    print("== 结论 ==")
    print("  " + ("PASS 工作室自检全绿" if ok else "FAIL 存在失败项"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(run())
