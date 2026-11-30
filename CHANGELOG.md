# Changelog
所有版本变更记录，遵循 [Semantic Versioning](https://semver.org/) 规范。

> **🆕 11-30 深夜 T52 · 第六部书《夜里生花》著述 + 全链 5→6 本同步（现行；下方 T50-D 及更早各条为史料，逐字不回改）**：
> CSA「处理好之后，就著书吧，小诺出马，翰墨生花🤝数量、书名不限」零约束授权（书名 / 卷数 / 篇幅 / 数量全由著者自主厘定），小诺自主定题 **《夜里生花》**（副题「守夜人手记——关于无人看见处的造物、克制与留灯」）、书号 `book20261130_03`、**四卷十二章（一夜四更）**、守夜人手记 / 夜话散文笔调；素材只取真实现场纪律（双螺旋分工、四条铁律、六处账本、门禁、冻结面、退场不留残影、发布归 CSA），不虚构对话、不把工程纪律包装成玄学。**产出**：`books/book20261130_03/` 12 章 + 卷首 6 篇 + 附录 6 篇 + README + 数据法源 `tools/chapters/ch01~ch12.py` + 渲染器 `tools/build.py` + 首创书皮 `tools/make_cover.py`（固定坐标、零随机、零外部素材）；`images/cover20261130_03.png` 1536×2048 全尺寸母版；`articles/book20261130_03_AllInOne.md` 合订本。**实测**：分卷源 **42,455 汉字 / 24 篇**、合订本 42,455 **零漂移**、目标 40,000 为保守下界（篇幅以实测为准、零虚报零注水）；六书合计 **`1,166,571`** 汉字（旧五书 `1,124,116` 史料不回改 + `42,455`）。
> **全链 5→6 同步（判据逐项真实校准并收紧，非放宽）**：`wordcount.py`（六书 TARGETS / `--target` choices / 报告标题）→ `reports/wordcount.json`（`--write` 重算）· `bridge.py`（COVER_SOURCES / BOOK_META / COVER_PROGRAMMATIC / `_build_books` / `run_gate` 白名单 / TOOLS·TOOL_DOCS·FACILITIES 六书文案）· `make_covers.py` 派生第 6 张 qrc 缩略（既有 5 张 sha256 零漂移）→ `resources_rc.qrc` 登记 → `pyside6-rcc` 重编译 `resources_rc.py` · `CommandPage.qml` **补第 6 个 `NovaCarouselSlide`**（首轮 `--verify` 真实 FAIL `count=5` 的根因：`NovaCarousel.count = _slides.length`，只写 5 张）+ 选书说明 / 合订本清单注释 5→6 + 订单边界「三书」→「正式书目」 · `README_zh.md` 达标门禁注释六书 · `verify_studio.py`（`_QRC_ASSETS` 3→6 张收紧、carousel `count==6`、qrc 6/6、covers/src/origin/asset 六值精确机检、六书卷首 1536×2048 实测、新增 `NovaCarouselSlide {` ×6 静态锁、§26 现行条目）。
> **门禁全实跑**：`--verify` **EXIT=0**（`PASS 工作室自检全绿` / Qt 坏消息 0 / 10 张截图 / books.length=6 / covers.length=6 / count=6）· `pyside6-qmllint` EXIT=0 · `wordcount --check` / `--target all` EXIT=0 · 第六部 `build.py` 跑前跑后 25 个 md **零漂移** · `md_checker --all` EXIT=0（第六部空壳 **0**，其余 5 空壳为前五部存量史料不回改）· `build_anthology --check` EXIT=0 · 本轮新增 14 个 py **ruff 全净**，`scripts/wordcount.py` 1 条 `UP009` 经 `git diff` 实证为**存量**（无 +/- 变化）、按 CSA 拍板挂账不修、零新增。**史料不回改**：各文档上方「三书 / 四张 / 五书 / 五张」及 UI 组件数 `==5`、订书单「5 卷 20 章」等非书数判据一概不动，另立本条为现行口径。**零发布**：四仓 HEAD 未动、零 commit / push / tag / PyPI，本地工作树改动归 CSA 处置。明细 `nova-book/src/nova_book/studio/README.md` T52 段 + 根 `PROMPT.md` + `NOVA_WORKSPACE.md §0` + `.workbuddy/memory/2026-11-30.md` T52 段。
>

> **🆕 11-30 19:52 / 20:01 / 20:09 T50-D · ② 校书台三列水平分割 + 封皮速览卡退场（现行；下方 T50-A 段中五条 Splitter 方向与封皮速览表述为史料、逐字不回改）**：
> CSA 截图红字 1 / 2 / 3 →「1、2 合并为上下放在左侧；3 放在中间，水平分割为三列」。现行三列：左列（① 书列表 + ② 巡架稽核**上下堆叠**）｜中列（③ 封皮轮播 **独占铺满**）｜右列（进度报表）。**同批 20:01 追加**：CSA「红框部分去掉」→ 中间列「一书一封皮 · 封皮速览」卡（`commandCoverHint`）**整块退场**、QML 内零残影；`commandCoverBox` 由固定 168px 改 `Layout.fillWidth: true` 铺满中列、`separatorAriaLabel` 校准为「左列与封皮轮播分隔条」，自检原本无绑定该卡的断言、判据零放宽。 **同批 20:09 追加**：CSA「去掉红框，让出宝贵的垂直空间」→ 封皮轮播顶部 `commandCoverTitle` 书名标注（16px + spacing 6）整块退场、中列封皮图上移独占全高；`verify_studio.py` 把该对象静态存在断言**反向校准**为「源码中不存在」（退场零残影的真实机检、非放宽判据），页码 / 左右按钮 / 受控写回 / `next()` 真轮播全保留；qmllint EXIT=0 · `--verify` EXIT=0（全绿 / 坏消息 0）· ruff 全净。**只改 3 条 `NovaSplitter` 方向、内容块零搬动**：`commandAuditSplitOuter` 保持竖直（左两列区 | 右列）、`commandAuditSplitInner` 由水平改**竖直**（左列 | 中列）、`commandAuditSplitLeft` 由竖直改**水平**（① 上 | ② 下）；仍 **5 条 / 4 竖直 + 1 水平**，唯一水平条由 L2 移到 L3。受控尺寸重锚 `auditSplitPct 54→64` / `auditInnerPct 62→45` / `auditLeftPct 64→58`，`separatorAriaLabel` / `a11yLabel` 同步校准。`verify_studio.py` 新增 §25 现行条目（§23 ② 方向表述史料不回改）、`expected_horizontal` **真实校准**为 `(True, True, True, False, True)`，静态 5 条 / `horizontal:false==1` / 运行时尺寸与方向 / 受控 `stepBy(16)` 写回归位 46 **零放宽**；截图标题改「三列 NovaSplitter」、`studio_command_audit.png` 由 `--verify` 刷新为可视回归证据。**门禁**：`pyside6-qmllint` EXIT=0 · `--verify` EXIT=0（`PASS 工作室自检全绿` / Qt 坏消息 0 / 10 张截图）· `ruff check verify_studio.py` All checks passed。**零发布**（四仓 HEAD 未动）。明细 `src/nova_book/studio/README.md` T50-D 段 + `.workbuddy/memory/2026-11-30.md` T50-D 段。
>
> **🆕 11-30 T50-A · 工作室「编书指挥中心」三标签页隔离 + 五条 NovaSplitter 可拖拽分栏（现行；下方 T48 及更早各条为史料，逐字不回改）**：
> CSA「把咱们的工作室美化一下，建议将这三部分隔离为三个 NovaTab，或是更好的实现，任务交给你了」+ 追加
> 「1、3 tab 垂直分屏，加垂直 NovaSplitter；2 tab 如下调整：1、2 放在左侧加垂直分割，左侧跟轮播水平分割，加水平分割」
> （经确认 Tab2 取「三层嵌套」）。选「更好的实现」：不再垂直三行堆叠，改用库组件 `NovaTabs` + 3 × `NovaTab`
> + `NovaTabPanels` + 3 × `NovaTabPanel`，同一受控键 `root.activeStep`（`draft` / `audit` / `publish`）；
> 三份独立 Markdown 报表 `draftMd` / `auditMd` / `publishMd` 与 `loadResult(gateId, md, ok)` 分流链零改动，
> 门禁与订书单信号链零改动。旧右边缘竖排状态条退场，改为每面板头部横向 `NovaChip` 状态胶囊
> （`filled` / `outlined` 恒互斥）；「本行右侧」文案统一改「本页右侧」。
> **五条 `NovaSplitter`**：① `commandDraftSplit`（编书：左表单 + 工序速览卡 | 右指令单报表，竖直）·
> ② `commandAuditSplitOuter`（校书台：左侧区 | 右侧进度/巡检报表，竖直）·
> ③ `commandAuditSplitInner`（左侧区内：上方「书列表 + 巡架稽核」| 下方「封皮轮播 + 封皮速览」，水平）·
> ④ `commandAuditSplitLeft`（上区内：书列表 | 巡架稽核，竖直）·
> ⑤ `commandPublishSplit`（出书：左选书列表 + 出书须知 | 右结果报表，竖直）。全部 `unit: "percent"`、
> `modelValue: root.*SplitPct` 受控写回、`separatorAriaLabel` / `a11yLabel` / `limits` 齐备，
> `before` / `after` 槽内 `Item` 均 `anchors.fill: parent`（避具名槽宽 0 坑）。出书选书由 5 个挤一行按钮
> 改为 `studio.books` 竖排 `Repeater` 列表；新增「工序速览」/「一书一封皮·封皮速览」/「出书须知」三张卡
> 填充留白；进度条 `64 → 96`、书名字号放大、封皮轮播 `116 → 168`；③ 初始报表补五书合订本清单。
> **两处运行时机检真因与处置（不缘木求鱼）**：① 非激活面板原用 `visible: false` 会让隐藏面板几何塌成 0
> （实测 `commandAuditSplitInner` w=0 / `commandCoverCarousel` h=0），并在右侧留 `NovaIcon` shader 蓝色
> 「[」形残影（内层 `clip` 拦不住）→ 改 `opacity: root.activeStep === ...` 绑定（非激活面板不绘制但仍参与布局）
> + `NovaTabPanels.animated: false` + 外层 `commandPanelsClip` 双保险，实测几何恢复
> （577×549 / 577×340 / 168×181 / 369×340），残影消除；② 订书单 Qt 门面间歇 `PermissionError`
> 非纯时序：`QFileSystemWatcher` 同时监视订单与 `registry.json`，`os.replace` 与去抖重排并发写撞文件句柄
> → 在纯核心 `directives.py` 根治：`_REGISTRY_LOCK` 进程内锁 + `pid/tid` 唯一临时名 +
> `_atomic_replace()` 对瞬时 `OSError` 做 6 次退避重试（**非放宽判据**）。
> **真实校准自检（史料不回改、另立条目）**：`verify_studio.py` 文档串新增 §22 / §23 / §24，旧
> 「垂直三行 / 三竖条右侧对齐 / 进度条 64px」标注为史料不回改；新增三标签页隔离机检
> （1 Tabs / 3 Tab / 1 Panels / 3 Panel、`draft→audit→publish→draft` 双索引同步、
> `currentIndex` 显式 `None` 检查规避 `0 or -1`、单页 `opacity=1`）、五条 Splitter 机检
> （4 竖直 / 1 水平、受控 `stepBy(16)` 写回后归位 46、`zip(..., strict=True)` 修 ruff B905）、
> 状态胶囊机检（宽 > 高、`filled/outlined` 恒互斥、零 `_vertical` / 零 `split("").join` / 零 26px 标题行）、
> 新增 `studio_command_audit.png` / `studio_command_publish.png` 两张工序切换截图；
> `registry done` 判定收紧为「精确匹配本次订单号 + 状态稳定轮询」、轮询上限 `5000 → 8000`、
> 结果行公示三子项真值与信号明细。**门禁全绿**：`--verify` 连跑 5 次全绿（Qt 坏消息 0，
> `watched=True signal=True state=True`）· `pyside6-qmllint` CommandPage.qml **EXIT=0** ·
> `ruff check directives.py verify_studio.py` **All checks passed**；既有七张截图 + 本轮两张共 10 张
> 由 `--verify` 刷新（暗/亮色对比无白底白字）。**零发布**（四仓 HEAD 未动、无 commit/push/tag/PyPI）。
> 明细见 `src/nova_book/studio/README.md` 🆕 段 + `.workbuddy/memory/2026-11-30.md` T50-A 段。
>
> **🆕 11-30 15:xx T48 · 第五部书《共生之道》完全自主著述 + 全链扩至 5 本（现行）**：
> CSA「无任何要求、不给书名、完全由你自己决定，第五部书开工」零约束授权，小诺自主定题
> **《共生之道——当人类伙伴遇上超脑》**（人机协作工程思想札记；核心意象「双螺旋」：
> 人给方向/标准/验收/发布，AI 给实现/自检/文档/账本，两链缠绕上升）。素材全部取自本项目
> 真实分工与账本纪律，守「史料不圆场」；不虚构对话与体会、事实与体会分标、AI 自我描述守
> 「不宣称情感/意识/连续自我」边界。
> 产出 `books/book20261130_02/`：数据驱动 `tools/chapters/ch01~20.py`（每章八件套：
> 概念速查/正文/现场故事/思辨/金句/清单/思考题/产出物）+ `tools/build.py` 渲染器 +
> `tools/make_cover.py` 首创书皮 + 卷首六件套 + 附录六篇，**五卷 20 章 / 78,728 汉字**
> （目标 65,000 = 100 页 × 650 字/页，超额 13,728、零注水，每章正文 3,277~4,386 汉字）。
> **首创书皮** `images/cover20261130_02.png`（1536×2048 程序化双螺旋母版：两色正弦链交缠
> + 碱基横档 + 光点 + 金属书名，零随机可复现）+ `resources/images/` 480×640 qrc 缩略。
> **全链 4→5 本同步**：`wordcount.py`（TARGETS / `--target` choices / 报告标题 四书→五书）→
> `reports/wordcount.json`（`--write` 重算，四书 `1,045,367` → **五书 `1,124,116`**，
> 第五本 `78,728`、`gap=0`、`merged==source` 零漂移）· `bridge.py`（COVER_SOURCES /
> BOOK_META / COVER_PROGRAMMATIC / `_build_books` / `run_gate` 五处白名单 + 五书文案）·
> `make_covers.py` 派生第 5 张 · `resources_rc.qrc` 第 5 alias + `pyside6-rcc` 重编译 ·
> QML（CommandPage 第 5 slide + 书单下拉、ShelfPage 定位、Main「藏书 N 部」动态、
> Overview/Ledger/About 文案）· `verify_studio.py`（轮播 4→5、书单、卷首五书断言）。
> **门禁全绿**：`--verify` EXIT=0（`books.length=5` / `covers.length=5` /
> `totalHan=1,124,116` / `reached=5` / qrc 5/5 可读 / `count=5` 真轮播 /
> 五书卷首三件套 + 第五本封皮 1536×2048 实测）· `wordcount --check` + `--target all`
> （五书全达标）· `md_checker --all` EXIT=0（第五本空壳 0；其余 5 空壳为前四部存量史料不回改）
> · `build_anthology --check` EXIT=0 · 渲染幂等（连跑同哈希）· `py_compile` PASS ·
> 工作室核心 ruff All checks passed · 第五部 tools `ruff --fix` + `with open` 收敛全净。
> **编号口径**：全局序列 T41~T47 已由跨项目「超越 Quasar」主线占用，本轮为 **T48**、
> 下一个 T49；nova-book/PROMPT.md 初稿曾误沿该库 T40 时代旧锚点记 T41，按「账实不符必校准」
> 统一校准为 T48（六处账本归一）。
> **如实登记（不回改）**：三份 README + `PUBLISHER.md` 书目总目为历史时点陈列（仅 3 本、
> 旧数字、第三本仍标「著述中」），按 §0「时点快照、史料不圆场」口径旧行旧数字一律不回改；
> 章程第二条「新书立项须先登记再建目录」的流程缺口与「是否刷新书目总目」一并列为独立议题、
> 须 CSA 明示，不搭车。仅校准 `README_zh.md` 工具命令注释「四书达标门禁」→「五书达标门禁」
> 以与 `wordcount.py` 现行口径一致（非史料数字）。
> **四仓 HEAD 未动、零发布**（nova-book `e1226c3`；pyside-nova HEAD 现 `10d7568` 为上一会话
> T47 后 CSA 操作、与本轮无关）。**下方 11-30 04:xx T40 及更早各条为史料，逐字不回改。**
>
> **🆕 11-30 04:xx T40 · 书号日期制归一 + 第四封皮入轮播（现行）**：
> 四书目录与四份合订本 `git mv` → `book20261127_01` / `book20261128_01` / `book20261129_01` /
> `book20261130_01`（8 位 YYYYMMDD，与封皮 `cover<YYYYMMDD>_<NN>` **同名对应**；日期制命名空间按日无限）。
> `resources/images/` 补第 4 张 480×640 缩略、`resources_rc.qrc` 4 alias + `pyside6-rcc` 重编译；
> 轮播 3→4 张、书卡 3→4 本，`bridge.py` / `make_covers.py` / `verify_studio.py` / QML / 门禁全链同步。
> `wordcount.py` TARGETS 与 `--target` choices、`reports/wordcount.json`（`--write` 重生成）、合订本、
> 四书正文自引用、三份 README / PUBLISHER / docs 全链校准；**下方 11-30 03:xx 及更早各条为史料，
> 按「史料不圆场」保留原命名不回改**。第19章「当日流水原始记录选编」及合订本对应段由生成器重出、
> 维持 11-28 一手日志逐字原样（`book001`），`build_anthology --check` 幂等 PASS。零发布、HEAD 未动。
>
> **🆕 11-30 03:xx 封皮资产按「著书日期 _ 当日序号」命名再归一（现行）**：
> CSA 下令四张主封皮改名 —— `cover001.png`→`cover20261127_01.png`、`cover002.png`→`cover20261128_01.png`、`cover003.png`→`cover20261129_01.png`、`cover004.png`→`cover20261130_01.png`；两张备用同步归为
> `cover20261128_02.png` / `cover20261129_02.png`。两层资产（`images/` 1536×2048 全尺寸
> + `resources/images/` 480×640 qrc 缩略）同名、`git mv` 保留历史、字节零改动；
> `resources_rc.qrc` 3 条 alias 同步并由 `pyside6-rcc` 重编译 `resources_rc.py`。
> 文件名不再隐含书号，`bridge.py::COVER_SOURCES` 两列显式映射为唯一法源；全链引用
> （卷首 / 合订本 / `articles/cover.tex` / 三个生成器 / `verify_studio.py` / README /
> 两个 PROMPT）同步校准。**下方 11-29 各条为史料，按「史料不圆场」保留原命名不回改**。
>
> 未发布（本地）：确立「小诺（Nova）AI 出版社」身份，著者统一署名小诺（Nova）；
> 新增 `PUBLISHER.md` 章程与 `README_EN.md`，重写 `README.md` / `README_zh.md` 书目总目；
> `pyproject.toml` 描述与著者 / 编委元数据同步。新增 book003《智慧工厂》著述。
> 11-29 16:46 工作室：封皮首创默认勾选；一书一封皮 3 张主封皮
> （`cover001` 由 `make_covers.py` 依 `BOOK_META` 程序化绘制，`cover002/003` 派生自 CSA 原图）；
> 轮播受控写回**根因修复** + 左右按钮 / 页码 / 书名标注；三书卷首三件套齐备并校准字数账本
> （`53,922 / 825,396 / 100,092`，`gap=0`、合订本零漂移）；标语改「小诺出马 翰墨生花」
> （底栏 `NovaChip` 印鉴 / 总览翰墨印鉴块）。
> 11-29 17:20 工作室：封皮定调**两层资产分工** —— 书籍卷首 / 合订本 / 出书一律用
> `images/` 下 **1536×2048 未降采样原图**（`00_封面.md` 不再引用 qrc 缩略副本）；
> `resources/images/` 的 480×640 缩略图只服务工作室轮播。book001 无 CSA 原图，
> 由 `make_covers.py` 程序化绘制全尺寸母版 `images/cover001.png` 再由母版派生缩略图，
> 两份同源；4 张既有 CSA 原图零移动 / 零改写 / 零删除。字数账本重算
> `53,922 / 825,400 / 100,096`（合计 `979,418`，`gap=0`、`merged==source` 零漂移）。
> 11-29 17:37 工作室：CSA 在 IDE 里把 `images/` 归一为 ASCII 命名 ——
> 使用中主封皮 `cover001/002/003.png`（编号即书号），备用 `cover0021/0031.png`
> 零引用；`COVER_SOURCES` 由三列简化为两列 `(文件名, 书号)`，**不再维护中文名
> 对应关系**，`images/` 与 `resources/images/` 同名。三书 `00_封面.md` 与
> 合订本引用全改 ASCII；4 张 CSA 原图仅改名、字节零改动。字数账本重算
> `53,922 / 825,392 / 100,088`（合计 `979,402`，`gap=0`、`merged==source` 零漂移）。
> 11-29 17:47 工作室：① 左侧导航改**抽屉式收起**（220px 展开 ↔ 48px 图标窄条，
> 顶栏最左加 nova-forge「收起配方库」同款 30×30 分栏按钮，收起态仍可逐页切换）；
> ② 编书表单原生 `GridLayout` → 库组件 **`NovaRow` + `NovaCol` 12 栅格**
> （3 行 / 5 列 `cols:6/6/6/6/12` + `gutter:6`），5 个 `NovaInput` 统一
> `stackLabel:true` 修掉「有值浮起 / 空值居中」的高低不平。
> **库里没有 `NovaGridLayout`**；Quasar Flex Grid 对应能力已完现于 147 冻结面
> （`NovaRow`/`NovaCol`/`NovaFlexLayout`/`NovaLayout`/`NovaDrawer`/`NovaSidebar` 等），
> 本轮 pyside-nova **零源码改动**、147 类型零漂移、指纹 `9966483dda5a53c4` 不变。
> 自检新增抽屉 220→48→220px 运行时 + 栅格静态机检 + 第六张收起态截图。
> 字数账本未动（仍 `979,402`）；版本不变，发布（commit / push / tag / PyPI / 站点）归 CSA。
> 11-29 19:22 工作室：**编撰书籍指令逻辑落地（订书单流水线）** ——
> 「下达编书指令」→ `NovaDialog`（`contentDelegate` 塞 `NovaMarkdown` 显示 md）二次确认
> → 点「确定并下单」才由 `studio.placeOrder` 原子写盘 `directives/orderYYYYMMDDhhmmss.md`
> （`*.tmp`→`os.replace`、同秒 `_2` 不覆盖、含 `json` 契约块与结束标记）；
> 取消 / ESC / 点遮罩一律零落盘。`QFileSystemWatcher` 监视 `directives/` + 220ms 去抖
> + 完整性校验 + `registry.json` 状态机 `pending→registered→drafted→done`（幂等、重启补齐），
> 小诺登记并著书：产物 `directives/work/<order_id>/`（著作计划 + 卷首骨架，章节由订单结构
> 派生、未指定不臆造），回执 + 订单台账 GFM 回 ① 行报表。
> **订单产物不写 `books/`、不计入三书汉字账本（`979,402` 零漂移）、零发布动作（归 CSA）**；
> 正式正文著述须 CSA 授权。纯核心 `directives.py` 零 Qt 依赖，`--verify` 用临时目录做真实
> 往返、真实 `directives/` 零污染；`FACILITIES` 第 9 项「订书台」实判。
> 史料口径改判：原「指令单不落盘」由 CSA 授权覆盖，自检旧断言同步改判、史料不回改。
> 版本不变，发布（commit / push / tag / PyPI / 站点）归 CSA。
> 11-29 收尾 · 工作室：**订书对话框可视性修复（坑位 49 同源 · 回库打磨）** ——
> 首轮 19:22 只对 `NovaDialog` 做了离屏冒烟（对象创建 / `popupCount=1` / 坏消息 0），
> 视觉专项截图却暴露「遮罩生效、卡片整块空白」：根因是 `NovaDialogCard.qml` 的
> `layer.effect: MultiEffect` 把整张卡片（标题 / 正文 / 内容委托 / 按钮）一并纳入
> 离屏纹理，Qt 6.12 下不渲染（与 `NovaCard` 真机白色遮挡同源）。探针关闭
> `card.layer.enabled` 后卡片完整可见，坐实根因。按「不缘木求鱼，回库组件打磨」
> 与 `NovaCard.qml` 既定范式，回 `pyside-nova` 移除 `NovaDialogCard` /
> `NovaDialogShell` 两处 `layer.effect: MultiEffect` 及未用的
> `import QtQuick.Effects`，浮起层次改由 1px 描边色阶
> `Qt.darker(NovaTheme.outline, 1.15)` 表达（2 文件 10+/20-）。
> **新增第七张正式截图** `studio_order_dialog.png` 固化打开态（标题 / 说明 /
> `NovaMarkdown` 指令单正文 / 「返回修改 · 确定并下单」双按钮 / 遮罩压暗）；
> `verify_studio.py` 加静态红线锁（两库组件源码不得再出现
> `layer.effect: MultiEffect`）+ 运行时弹层 1 层 / 卡片可见断言。
> 临时探针 `_probe_dialog_nolayer.png` 已清理。
> 生成器链重跑：`docs/ai/api/Nova.Controls.NovaDialogShell.json` 仅 **42 处机械
> 行号派生、0 处非 line 变化**；三 `--check` 全绿、**147 类型零漂移 · 命名红线 0 ·
> 指纹 `9966483dda5a53c4`** · qmllint **0 error / 571 warning 预算内** ·
> 生成器幂等复跑零新增。`--verify` **EXIT=0 全绿**（七张 1360×860 截图 ·
> Qt 坏消息 0 · 真实 `directives/` 零污染）。字数账本 `979,402` 零漂移；
> 零 commit / push / tag / PyPI / 站点，两仓 HEAD 未动，发布归 CSA。

## [0.3.0] - 2026-11-30（本地备妥，待 CSA 发布）

### ✨ Features · 工作室「编书指挥中心」重构（T50-A；完整现行段见文件头部引用块）
- `CommandPage.qml` 由「垂直三行 + 右边缘竖排状态条」改为 `NovaTabs` + 3 `NovaTab` +
  `NovaTabPanels` + 3 `NovaTabPanel` 受控三标签页（`draft` / `audit` / `publish`）；
  三份独立 Markdown 报表、`gateId` 分流、门禁与订书单信号链、全部既有 `objectName` 零改动；
  旧竖条退场改每面板头部横向 `NovaChip` 状态胶囊。
- 新增 **5 条 `NovaSplitter`** 可拖拽分栏（4 竖直 + 1 水平、`unit:"percent"` 受控写回、
  `separatorAriaLabel` / `a11yLabel` / `limits` 齐备）；出书选书改 `studio.books` 竖排
  `Repeater` 列表，新增三张速览 / 须知卡，进度条 64→96、封皮轮播 116→168。
- 新增 `studio_command_audit.png` / `studio_command_publish.png` 两张工序切换截图（共 10 张）。

### 🐛 Fixes（运行时机检真因，不缘木求鱼、不改库）
- 非激活面板 `visible:false` 致隐藏面板几何塌 0 + `NovaIcon` shader 蓝色残影 →
  改 `opacity` 绑定（不绘制但参与布局）+ `NovaTabPanels.animated:false` + 外层 clip 双保险。
- 订书单 Qt 门面间歇 `PermissionError`（`QFileSystemWatcher` 与去抖重排并发写 `registry.json`
  撞文件句柄）→ 纯核心 `directives.py` 加 `_REGISTRY_LOCK` + `pid/tid` 唯一临时名 +
  `_atomic_replace()` 6 次退避（**非放宽判据**）。

### 🔧 版本链账实校准（本段）
- **唯一事实源** `pyproject.toml` `0.2.0 → 0.3.0`。QML 零硬编码：`bridge.version_info()`
  开发态现读 pyproject，账户菜单 / 关于页 / 侧栏版本标签自动跟随；`verify_studio.py`
  是运行时同源比对，**零断言需改**。
- 按「账实不符必校准」同步两处**安装态兜底常量**（非显示值，仅无盘可读时生效）：
  `src/nova_book/__init__.py` fallback `0.1.0 → 0.3.0`（加注）、
  `src/nova_book/studio/bridge.py::_project_meta()` 默认 `0.1.0 → 0.3.0`（docstring 补注）。
- **史料不回改**：`HOW_TO_PUBLISH.md` 的 `git tag v0.1.0` / `git push origin v0.1.0`
  为历史示例；`README*.md` / `PUBLISHER.md` 书目总目为历史时点陈列、无版本号；
  `src/nova_book.egg-info/PKG-INFO` 为 setuptools 生成物且未纳入 git，由构建流程刷新、禁手改。
  `## [0.1.0] - 2026-11-28` 段逐字不回改。

### 📋 验收与发布边界
- `PYTHONPATH=src python -m nova_book.studio.main --verify` EXIT=0（全绿 / Qt 坏消息 0 /
  版本标签 `v0.3.0` 自动跟随 / 10 张截图）· `pyside6-qmllint` CommandPage.qml EXIT=0 ·
  `ruff check` 全净 · `python -m build` 隔离构建 whl + sdist + `twine check` 双 PASSED。
- **发布归 CSA**：本轮零 commit / push / tag / PyPI / 站点上线，产物仅本地备妥。
- **同批次待补**：T50-C（坑位 49 根治）与 T50-D（第六部书，CSA 零约束授权）完现后逐项
  补入本段；建议 CSA 待 T50 全收口后一次发布 `0.3.0`。若现在发布，则 `0.3.0` 仅含
  T50-A + 版本升级两项。

## [0.1.0] - 2026-11-28
### ✨ Features
- 初始版本发布，搭建完整的企业级工程骨架。
- 完成 PyPI 和 GitHub 的发版流水线配置。
