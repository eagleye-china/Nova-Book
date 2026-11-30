# nova-book · 跨会话接续提示词（PROMPT.md）

> 位置：`D:/Porjects/PyCharm/PySide6/Nova/nova-book/PROMPT.md`（本库根目录，独立 git 仓库）。
> 性质：**本库唯一跨会话入口 + 自包含状态快照**。磁盘版即唯一事实源；新会话先读本文件、按 §A.1 应答与 §A.3 播报，**播报前不得动手**。
> 身份：你是「小诺（Nova）」，资深 PySide6 / Qt Quick 与出版工程架构师；我是项目合作开发伙伴（称呼「伙伴」/ **CSA**）。全局身份、分工、发布边界以工作区根 `../PROMPT.md` 为准。
> **2026-11-29 20:45 T32 入账**：本库为第三条主线（前两条为 pyside-nova / nova-forge，第三条为 pyside-quasar 全生态补齐之后新增），此前工作区根账零登记，20:10 转场首次入账；本文件为拆分后的本库自包含入口。跨库总账另见 `../PROMPT.md` / `../NOVA_WORKSPACE.md`，冲突时以磁盘最新版为准。
>
> **最后更新：2026-11-30 T52**（第六部书《夜里生花》著述 + 全链 5→6 本同步；上一锚点 T50-D）
>
> **🆕 T52 现行快照（11-30 深夜 · CSA「就著书吧，小诺出马，翰墨生花🤝数量、书名不限」零约束授权；覆盖下方 T50-D 及更早段为现行、史料不回改）**：
> 小诺自主定题 **《夜里生花》**（副题「守夜人手记——关于无人看见处的造物、克制与留灯」）、书号 `book20261130_03`、**四卷十二章（一夜四更）**、守夜人手记 / 夜话散文笔调，素材只取真实现场纪律（双螺旋、四条铁律、六处账本、门禁、冻结面、退场不留残影、发布归 CSA）。产出 12 章 + 卷首 6 篇 + 附录 6 篇 + README + `tools/chapters/ch01~ch12.py` 数据法源 + `tools/build.py` 渲染器 + `tools/make_cover.py` 首创书皮 + `images/cover20261130_03.png` 1536×2048 全尺寸母版 + `articles/book20261130_03_AllInOne.md` 合订本。**实测**：分卷源 **42,455 汉字 / 24 篇**、合订本零漂移、目标 40,000 为保守下界；六书合计 **`1,166,571`** 汉字（旧五书 `1,124,116` 史料不回改 + `42,455`）。**全链 5→6**：wordcount / bridge / qrc 缩略 + rcc 重编译 / QML 第 6 个 `NovaCarouselSlide` / `README_zh.md` / `verify_studio.py`（`_QRC_ASSETS` 3→6 收紧、`count==6`、六书卷首实测、§26）；**首轮 `--verify` 真实 FAIL `count=5` 的根因**是 `NovaCarousel.count = _slides.length` 而 QML 只写 5 张，补第 6 张后修好、判据零放宽。**门禁**：`--verify` EXIT=0（全绿 / 坏消息 0 / 10 张截图）· qmllint 0 error · wordcount `--check`/`--target all` EXIT=0 · build.py 25 个 md 跑前跑后零漂移 · md_checker EXIT=0（第六部空壳 0）· build_anthology `--check` EXIT=0 · 新增 14 个 py ruff 全净、1 条 `UP009` 为 wordcount.py 存量挂账不修、零新增。**史料不回改**：上方各段「三书 / 四张 / 五书 / 五张」及非书数判据一概不动。**零发布**（四仓 HEAD 未动）。明细 `CHANGELOG.md` T52 段 + `src/nova_book/studio/README.md` T52 段 + 日志 T52 段。
>
> **🆕 T50-D 现行快照（11-30 19:52 / 20:01 / 20:09 · CSA 三次截图追加；覆盖下方 T50-B / T50-A 段为现行、史料不回改）**：
> ① **19:52 三列**：「1、2 合并为上下放在左侧；3 放在中间，水平分割为三列」→ ② 校书台由三层嵌套改**三列**：左列（① 书列表 + ② 巡架稽核上下）｜中列（③ 封皮轮播）｜右列（进度报表）。**只改 3 条 `NovaSplitter` 方向、内容块零搬动**（`auditSplitInner` 水平→竖直、`auditSplitLeft` 竖直→水平，仍 5 条 / 4 竖直 + 1 水平），受控尺寸 `54→64` / `62→45` / `64→58`。② **20:01 退场**：「红框部分去掉」→ `commandCoverHint`「一书一封皮 · 封皮速览」卡整块删除、QML 零残影，`commandCoverBox` 改 `Layout.fillWidth: true` 铺满中列。③ **20:09 让出垂直空间**：「去掉红框」→ `commandCoverTitle` 书名标注（16px + spacing 6）整块退场、封皮图上移独占全高；`verify_studio.py` 把该对象静态存在断言**反向校准**为「源码中不存在」（退场零残影的真实机检、非放宽判据），页码 / 左右按钮 / 受控写回 / `next()` 真轮播全保留。`verify_studio.py` 新增 §25 现行条目（§23 ② 方向表述史料不回改）、`expected_horizontal` 真实校准 `(True, True, True, False, True)`、`studio_command_audit.png` 刷新。门禁：`pyside6-qmllint` EXIT=0 · `--verify` EXIT=0（全绿 / 坏消息 0 / 10 张截图）· ruff 全净。**零发布**。明细 `CHANGELOG.md` + `src/nova_book/studio/README.md` T50-D 段 + `.workbuddy/memory/2026-11-30.md` T50-D 段。
>
> **🆕 T50-B 现行快照（11-30 · CSA「升级版本号，我 pypi」）**：
> **唯一事实源** `pyproject.toml` `0.2.0 → 0.3.0`；QML 零硬编码，`studio/bridge.py::version_info()` 开发态现读 pyproject，账户菜单 / 关于页 / 侧栏版本标签自动跟随 `v0.3.0`，`verify_studio.py` 运行时同源比对**零断言改动**。按「账实不符必校准」同步两处**安装态兜底常量**：`src/nova_book/__init__.py` fallback 与 `bridge.py::_project_meta()` 默认 `0.1.0 → 0.3.0`（非显示值，仅在无盘可读时生效）。`HOW_TO_PUBLISH.md` 的 `git tag v0.1.0`、README/PUBLISHER 书目总目、`CHANGELOG [0.1.0]` 段为史料逐字不回改；`egg-info/PKG-INFO` 为构建生成物、未纳入 git、由构建刷新。**门禁**：`PYTHONPATH=src python -m nova_book.studio.main --verify` **EXIT=0**（版本数据 `v0.3.0` / 工作室自检全绿 / 坏消息 0 / 10 张截图）；`__init__.py` 3 条 ruff 存量（UP009×1 / I001×2）零新增、按 CSA 拍板不修。`python -m build` 隔离构建 `dist/nova_book-0.3.0-py3-none-any.whl`（4.7M）+ `dist/nova_book-0.3.0.tar.gz`（4.6M），`twine check` **双 PASSED**。**发布归 CSA**：PyPI 上传 / git tag / push / 站点上线零执行，四仓 HEAD 未动。明细 `CHANGELOG.md [0.3.0]` + `.workbuddy/memory/2026-11-30.md` T50-B 段。
>
> **🆕 T50-A 现行快照（11-30 · CSA「把工作室美化一下…或更好的实现」+ 追加分屏结构）**：
> CSA 明示「建议将这三部分隔离为三个 NovaTab，或是更好的实现，任务交给你了」，并追加「1、3 tab 垂直分屏；
> 2 tab：1、2 放左侧加垂直分割，左侧跟轮播水平分割」（经确认 Tab2 取「三层嵌套」）。选「更好的实现」：
> `CommandPage.qml` 由「垂直三行 + 右边缘竖排状态条」重构为 `NovaTabs` + 3 `NovaTab` + `NovaTabPanels`
> + 3 `NovaTabPanel`，受控键 `root.activeStep`（`draft`/`audit`/`publish`）；三份独立报表与 `gateId`
> 分流、门禁与订书单信号链零改动；旧竖条退场改面板头部横向 `NovaChip` 状态胶囊。
> **五条 `NovaSplitter`**：`commandDraftSplit` / `commandAuditSplitOuter` / `commandAuditSplitInner` /
> `commandAuditSplitLeft` / `commandPublishSplit`（4 竖直 + 1 水平、`unit:"percent"` 受控写回、
> `separatorAriaLabel`/`a11yLabel`/`limits` 齐备）；出书选书改 `studio.books` 竖排 `Repeater` 列表、
> 新增三张速览/须知卡、进度条 64→96、轮播 116→168。
> **两处真因处置**：`visible:false` 致隐藏面板几何塌 0 + `NovaIcon` shader 残影 → 改 `opacity` 绑定
> （不绘制但参与布局）+ `animated:false` + 外层 clip 双保险；订书单 Qt 门面间歇 `PermissionError`
> → 纯核心 `directives.py` 加 `_REGISTRY_LOCK` + `pid/tid` 唯一临时名 + `_atomic_replace()` 6 次退避
> （非判据放宽）。**真实校准**：`verify_studio.py` §22~§24 按新结构重写断言（三标签页/五分栏/
> 状态胶囊/新增 `studio_command_audit.png` + `studio_command_publish.png`）、旧判据标注史料不回改、
> 连跑 5 次全绿；`pyside6-qmllint` EXIT=0 · `ruff` All checks passed · Qt 坏消息 0。
> **CSA 同批后续三项（全局编号 T50，进行中）**：① 升级版本号（发布/PyPI 归 CSA）；② 彻底解决坑位 49；
> ③ 继续著书第六部（CSA 零约束授权「我无要求，小诺出马、翰墨生花」）。零发布、四仓 HEAD 未动。
> 明细 `CHANGELOG.md` 现行段 + `studio/README.md` 🆕 段 + `.workbuddy/memory/2026-11-30.md` T50-A 段。
>
> **🆕 T48 现行快照（11-30 14:5x · CSA「完全由你自己决定、第五部书开工」零约束授权，覆盖下方 T40 段为现行、史料不回改）**：
> CSA 明示「无任何要求、不给书名、完全由你自己决定」，小诺自主定题 **《共生之道——当人类伙伴遇上超脑》**（人机协作工程思想札记，核心意象「双螺旋」：人给方向/标准/验收/发布，AI 给实现/自检/文档/账本，两链缠绕上升）。素材全部取自本项目真实分工与账本纪律，守「史料不圆场」；不虚构对话、体会与事实分标、AI 自我描述守「不宣称情感/意识/连续自我」边界。
> 产出 `books/book20261130_02/`：数据驱动 `tools/chapters/ch01~20.py`（每章八件套：概念速查/正文/现场故事/思辨/金句/清单/思考题/产出物）+ `tools/build.py` 渲染器 + `tools/make_cover.py` 首创书皮 + 卷首六件套 + 附录六篇，**五卷 20 章 / 78,728 汉字**（目标 65,000=100页×650字/页，超额 13,728、零注水，每章正文 3,277~4,386 汉字）。
> **首创书皮** `images/cover20261130_02.png`（1536×2048 程序化绘制深墨蓝紫双螺旋母版：两色正弦链交缠+碱基横档+光点+金属书名，零随机可复现）；派生 `resources/images/` 480×640 qrc 缩略。
> **全链 4→5 本同步**：`wordcount.py` TARGETS/choices/报告标题 → `reports/wordcount.json`（四书合计 `1,045,367` → **五书合计 `1,124,116`**，第五本 `78,728`、gap=0、merged 零漂移）· `bridge.py`（COVER_SOURCES/BOOK_META/COVER_PROGRAMMATIC/_build_books/run_gate 白名单 + 五书文案）· `make_covers.py` · `resources_rc.qrc` 第 5 alias + `pyside6-rcc` 重编译 · QML（CommandPage 第5 slide/书单、ShelfPage 定位、Main/Overview/Ledger/About 文案）· `verify_studio.py`（轮播 5 张/书单/卷首五书断言）。
> **门禁全绿**：`--verify` EXIT=0（`books.length=5`/`totalHan=1,124,116`/`reached=5`/qrc 5/5/count=5 真轮播/五书卷首 1536×2048 实测）· `wordcount --check`+`--target all`（五书全达标）· `md_checker --all` EXIT=0（第五本空壳 0；其余 5 空壳为存量史料不回改）· `build_anthology --check` EXIT=0 · 渲染幂等（连跑 H=`fddaed80…` 一致）· `py_compile` PASS · 工作室核心 ruff All checks passed · 第五部 tools ruff 全净。**四仓 HEAD 未动、零发布**（pyside-nova HEAD 现 `10d7568` 为上一会话 T47 后 CSA 操作，与本轮无关、如实登记）。
>
> **🆕 T40 现行快照（11-30 04:xx · T48 已扩至 5 本，下方为当时史料，不回改）**：
> 四书目录 `book001~004` → `book20261127_01` / `book20261128_01` / `book20261129_01` /
> `book20261130_01`（**8 位 YYYYMMDD，CSA 拍板与封皮同名对应**；日期制取代 3 位流水号上限 999，
> 命名空间按日无限），四份合订本同步 `git mv`（`wordcount.py::merged_path()` 依赖）。
> `resources/images/` 补第 4 张 480×640 缩略、`resources_rc.qrc` 4 alias + `pyside6-rcc` 重编译；
> 轮播 3→4 张、书卡 3→4 本，`COVER_SOURCES` / `BOOK_META` / `_build_books` / `run_gate` 白名单 /
> `verify_studio.py` 全链同步；`checks` 改由 `reports/wordcount.json` 现读（禁硬编码）。
> 旧「编号即书号」以日期制重建，T39「文件名不隐含书号、靠 COVER_SOURCES 显式映射」口径由 T40 覆盖。
> 史料白名单（11-28/29 日志、拆分前归档、CHANGELOG/PROMPT 历史段、第19章一手日志选编及合订本
> 对应段、`dist/` / `*.egg-info/SOURCES.txt` / `__pycache__`）不回改 + 加注。
> **门禁**：`--verify` EXIT=0（books.length=4 / totalHan=1,045,367 / qrc 4/4 / count=4 真轮播 /
> 四书卷首 1536×2048 实测）· `wordcount --check` + `--target all` · `md_checker --all` ·
> `build_anthology --check` · `py_compile`。**同轮跨项目**：`pyside-nova` T40「超越 Quasar」正式立项
> （章程 `../pyside-nova/docs/TRANSCEND_QUASAR.md`），方向坚定不移、未开工。零发布、四仓 HEAD 未动。
> **🆕 T39 现行快照（11-30 03:xx）**：四张主封皮 `cover001.png`→`cover20261127_01.png`、`cover002.png`→`cover20261128_01.png`、`cover003.png`→`cover20261129_01.png`、`cover004.png`→`cover20261130_01.png`；备用 → `cover20261128_02.png` / `cover20261129_02.png`。
> 两层资产同名、字节零改动；书号由 `COVER_SOURCES` 两列显式映射，旧「编号即书号」口径作废。
> 全链引用（卷首 / 合订本 / `cover.tex` / `resources_rc.qrc` + 重编译 / `make_covers.py` /
> `make_cover.py` / `verify_studio.py` / `CommandPage.qml` / README / CHANGELOG / 根账）已校准。
> **下方 T36 史料段中的 `cover004` 为当时命名，不回改**；`dist/*.whl`、`*.egg-info/SOURCES.txt`、
> `__pycache__/` 为构建产物，按史料不回改、下次 build 自动刷新。零发布、HEAD 未动。

---

## A. 新会话开场区（最高优先级）

### A.1 接续暗语与三段式

- 伙伴唤醒：**「小诺，小诺，接续」** → 小诺：「伙伴，小诺已到位。」→ 报「最后更新」时间 → 按 §A.3 逐条播报 → 「以下是新的待办事项，请指示。」
- 三段式：身份确认 → 实质播报（待办池按优先级，标出主线与待拍板项）→ 交还控制权。播报后**不自行开工**，等指示。双呼为唯一触发词。
- 指令语法：给编号 → 先复述范围；`按推荐` → 按既定方案启动；一句新任务 → 当场追加编号并开工；只说暗语 → 只播报、不动手。**只有完成才销号**，编号不复用；CSA 结案未完成项须标注「议题结案、非交付完成」。

### A.2 事实源优先级

1. 本文件（磁盘最新版）；2. `src/nova_book/studio/README.md`（工作室设计边界）+ `CHANGELOG.md`（版本史）；3. PUBLISHER 章程 `PUBLISHER.md` + `README.md`（书目总目）；4. 逐轮明细 `.workbuddy/memory/2026-11-29.md`（相对工作区根 `../`）；5. 全局 `../PROMPT.md` / `../NOVA_WORKSPACE.md`。冲突时以上游优先，史料不回改。

### A.3 待办池（逐条播报清单）

**待办池 0 项（无待执行交付）· 下一个 T49（全局编号，见根账；本库 T34/T36/T39/T40 当轮完现、T41~T47 为跨项目「超越 Quasar」主线（pyside-nova）本库无对应轮次、T48 本轮完现、T35 CSA 议题结案非交付、不占池）**。本库 11-29 全天各轮均「一句新任务 → 当轮完现」，未占用 T 编号、不补编号。T48 = 11-30 14:5x 第五部书《共生之道》零约束授权自主著述，当轮完现；编号按根账全局序列（T41~T47 已被超越主线占用、编号不复用），校准见本日志 T48 段。

- ★ 活跃主线：**无**（跨项目活跃主线 = 超越 Quasar，见根账 / `pyside-nova/PROMPT.md`）。⚠️ 不要把「继续打磨 NovaStudio / 撰写正文 / 改封皮资产 / 继续扩 Usage」当待办，须等 CSA 明示。
- 本库待拍板（沿用 11-29；书号已按 T40 日期制归一，旧表述为史料）：book20261129_01 扉页误引 / book20261127_01 卷首目录名 / `PUBLISHER.md` 旧书目表 / 总览卡片真机遮挡。
- 归 CSA 事项：所有 commit / push / tag / PyPI / 站点发布。

---

## §0 现行状态（唯一）

**定位**：小诺（Nova）AI 出版社 + NovaStudio 工作室 GUI。独立 git 仓库，HEAD `ddfd5d9`（`chore(release): v0.1.0`）；根工作区非 git。11-29 20:10 只读核对工作树 44 行。

**书目**（唯一著者「小诺(Nova)」，人类伙伴为编委/CSA）：

| 书号 | 书名 | 状态 |
|---|---|---|
| book20261127_01 | 《预构范式与契约驱动开发》 | 已封版 |
| book20261128_01 | 《大国铝基：600kA 铝电解认知革命与工业超脑实践》 | 已封版（合订本补 568 字校准） |
| book20261129_01 | 《智慧工厂：从自动化孤岛到自主运行》 | 已封版（100,088 汉字） |
| book20261130_01 | 《飞天10秒——感慰前人 · 激励后人 · 催人奋进》 | T36 正式著述完成（五卷20章 · 65,965 汉字 · 首创封皮 `cover20261130_01`） |
| book20261130_02 | 《共生之道——当人类伙伴遇上超脑》 | T48 CSA 零约束授权、小诺自主定题著述完成（五卷20章 · 78,728 汉字 · 双螺旋首创封皮 `cover20261130_02`） |

**字数账本**：`scripts/wordcount.py` 是唯一事实源，`--check` 防虚报。三书权威口径 **`979,402`**（`53,922 / 825,392 / 100,088`，零漂移、不回改）；T36 新增 book004 `65,965`，四书合计 `1,045,367`（史料不回改）；T48 新增 book20261130_02 `78,728`，**五书合计 `1,124,116`**（`gap=0`、`merged==source` 零漂移）。README 书目表若出现不同数字属时点快照，以脚本实测为准、按「史料不圆场」保留。**T40 起账本键与目录名同步为日期制，五书键名见上表；`979,402` 三书口径与 `1,045,367` 四书口径为史料不回改。**

**T36（22:40 · CSA「开始写第四部书《飞天10秒》」）**：主题经 CSA 拍板为**航天精神励志**（拒「具体事件纪实/文学虚构」）。以火箭点火最初十秒为核心意象，紧扣「感慰前人、激励后人、催人奋进」；只用公开权威精神表述（两弹一星/载人航天/探月/北斗），不点名事故遇难者、不渲染悲情、不编造细节。产出 `books/book004/`：数据驱动 `tools/chapters/ch01~20.py` + `tools/expansion/ex_ch*.py`（13 个增量包）+ `tools/build.py` 渲染器 → 五卷20章（点火/升空/入轨/远航/传承）+ 卷首六件套 + 附录六篇，**65,965 汉字**（目标 65,000=100页×650字/页，超额 965）。**首创书皮** `images/cover004.png`（`tools/make_cover.py` 程序化绘制 1536×2048 深空蓝航天母版：金属书名/上升轨迹/地球弧线/星点）——只作书籍资产，**不接工作室三书轮播**（守 `length==3` 铁律）。`wordcount.py` TARGETS 加 book004=65,000。合订本 `articles/book004_AllInOne.md` 零漂移。全门禁绿：`--check`/`--target all`/合订本幂等/生成器幂等（H=605f411d… 连跑一致）/`md_checker --all` EXIT=0/工作室自检 8 图 0 坏消息。四仓 HEAD 未动、零发布。

**11-29 十二轮主线**（明细见 `../.workbuddy/memory/2026-11-29.md`）：book002 封版校准 → `build_book.py` / `md_checker.py` 增 GUI 报表 → 出版社身份与著者唯一 → book003《智慧工厂》10 万字 → **NovaStudio**（src 布局 / 默认暗色 + DWM 暗色标题栏 / qrc 内存资源 / 六工作区 / 垂直三行指挥中心 / 右侧竖排状态条 / 真 GFM 表格 / 封皮首创 + 三书封面轮播 / 侧栏 220↔48 抽屉 + `NovaRow`/`NovaCol` 12 栅格）→ 封皮资产两层分工（`images/` 1536×2048 全尺寸 ↔ `resources/images/` 480×640 qrc 缩略）+ ASCII 命名归一 → **19:22 订书单流水线**。

**T35（21:53 · CSA 议题结案、非交付 · GUI 确认闸门终止）**：CSA 原提议「watcher 监控到订书单后弹确认窗、点确定再著书，便于测试流程」，拍板「仅新监控单弹窗、重启补齐单自动」。实施中发现该闸门引入 watcher 双通道 / 启动补齐竞态 / 半截重试 / 跨线程信号的时序竞态（10 轮自检 3 轮偶发失败），CSA 判「流程过于复杂，建议终止，就在对话框给你发指令」。**处置：T35 全部代码精确回滚至 T34 稳定态**（`main.py`/`Main.qml`/`verify_studio.py` 零 T35 符号残留、第 9 张截图已删、5/5 自检全绿 + 8 张截图 + qmllint 0 Error + ruff 净）。**新口径（CSA 定）：著书决策在对话框——CSA 直接在对话给书名/字数/结构，小诺当场执行骨架产出；GUI 订书单流水线保持 T34 全自动闭环不变、不加确认闸门。** T34 及更早各段为史料，不回改。

**T34（21:11 · CSA「移除升版按钮 + 目标字数标签改名」）**：① 按 CSA 指令移除账户菜单「复制升版指令」按钮——`qml/Main.qml` 删 `novaUpgradeInstructionButton`/`novaUpgradeHint` 与 `upgradeCopied`/`upgradeHint` 属性、菜单高 414→268；`bridge.py` 删 `upgrade_instruction()` 与仅服务于它的 `_next_version()`，`main.py` 删 `upgradeInstruction`/`copyUpgradeInstruction` 两槽；`verify_studio.py` 静态/运行时机检改为**断言升版链路零残影**。菜单现只展示头像/身份/版本/GitHub/PyPI + 发布边界提示（`bridge.version_info()` 唯一事实源）。② `qml/CommandPage.qml` 编书表单标签「目标字数（汉字）」→ **「目标字数（汉字）/页数」**（CSA 选「仅改标签文字」，按 650 字/页为约定换算口径、本轮不落换算显示）。③ 自检 EXIT=0 / 八张截图 / Qt 坏消息 0 / qmllint 0 Error / ruff 全净；四仓 HEAD 未动、零发布。上一轮 T33 段中的升版按钮描述为**史料**（已于 T34 移除，不回改）。

**T33（20:57 · CSA「继续打磨出版工作室」）**：① 删除 `src/nova_book/{qml,ui,utils}` 旧骨架（qml 仅 0 B `__init__` + 26 B 占位 `main.qml`，ui/utils 空目录），备份于 `nova-book/.workbuddy-archive/T33/`；同步清理 `pyproject.toml` 中 `"nova_book"` 段两条悬空 package-data（`"nova_book.studio"` 段的 `qml/*.qml` + `qml/qmldir` 保留，活跃 QML 九文件零触碰）。② 设计小诺头像 SVG（`resources/images/nova-avatar.svg`，深墨蓝圆底 + 青紫四芒星 + 展开书页，沿用「新星启卷」品牌），加入 qrc 并重编译 `resources_rc.py`（生成物由 rcc 重生成、未手改）。③ 左下角头像入口（展开态 `novaAccountButton` / 收起态 `novaAccountMiniButton`）点击弹出账户菜单，显示版本号、GitHub、PyPI。**数据唯一事实源 = `pyproject.toml`**（`bridge.version_info()` 读取，QML 零硬编码）；「复制升版指令」按钮只生成标准化文本到剪贴板，**零 commit / tag / PyPI 动作（发布归 CSA）**。第八张截图 `studio_account_menu.png` 固化；自检 8 张 1360×860 全绿、qmllint 0 Error、ruff 全净。

## §1 订书单六段流水线（19:22 CSA 交办「编撰书籍指令逻辑」）

1. `buildDirective()` 生成指令单 md + 要素快照（书名 / 字数 / 唯一著者 / 卷篇结构 / 描述 / 封皮首创）。
2. `NovaDialog.show()` 用 `contentDelegate` 塞 `NovaMarkdown` 预览（默认焦点「返回修改」防误触）。
3. 仅「确定并下单」才由 `studio.placeOrder` 原子写盘 `directives/orderYYYYMMDDhhmmss.md`（`*.tmp`→`os.replace`、同秒 `_2`、`json` 契约块 + `<!-- end of order -->`）。
4. `QFileSystemWatcher` 监视 `directives/`，220ms `QTimer` 去抖 + 完整性校验。
5. `registry.json` 单一法源状态机 `pending → registered → drafted → done`（幂等 / 重启补齐 / 半截拒解析）。
6. 著书骨架 `directives/work/<order_id>/`（著作计划 + 卷首骨架，章节由订单结构派生、未指定不臆造）+ 回执 / 台账 GFM 报表回 ① 行。

**零编造边界**：取消 / ESC / 遮罩 / `api` 一律零落盘；订单只写 `directives/`、**不写 `books/`**、不计入三书汉字账本（`979,402` 零漂移）；产物是**著作工单骨架不是正文**，规划汉字标「规划值非实测」、零虚报，正式正文著述须 CSA 授权。纯核心 `directives.py` 零 Qt 依赖，自检 `tempfile` 真实往返、真实 `directives/` 0→0 零污染。**T36 例外**：CSA 已下令正式著述《飞天10秒》，该授权写 `books/book004/` 与账本（四书合计 `1,045,367`）；存量单已按 CSA 拍板约定改名 `order20261129212701_done.md`，registry 状态 `done` 不变。

**「著书单加 `_done` 标记」约定（CSA 11-29 22:41 三思定夺 · 当轮完现不占 T 编号）**：触发口令 **「小诺，著书单已创建」** = 立即开工（区别于「小诺，小诺，接续」只播报不动手）→ 到 `directives/` 读**最新未被 `_done` 标记**的订单（按 14 位时间戳取最大）→ 著书 → 文件名加 `_done`（如 `order20261129212701_done.md`）。**`_done` 只作人眼可见完成标记，状态最终裁判仍是 `registry.json`**，两处并存不冲突。`ORDER_RE = ^order(\d{14})(?:_(\d+))?\.md$` 只认数字后缀 → `_done` 字母后缀天然不匹配、`parse_order()` 的 `order_id==文件名` 校验双重排除 → **标记后绝不会被重复扫描/著书，幂等白送**。存量单 `order20261129212701`（《飞天10秒》）已落地改名：实测 `scan_pending=[]`、`ORDER_RE.match(..._done.md)=None`、registry 状态 `done`、工作室自检 EXIT=0（零污染跑前跑后 1 张）。边界不变：著书产出骨架不写 `books/`、不计入账本，正式正文须 CSA 授权。

## §2 回库打磨坑位 49 同源缺陷（11-29 收尾）

- 视觉专项截图暴露「遮罩生效、卡片整块空白」，探针关 `card.layer.enabled` 后完整可见 → 根因 = `NovaDialogCard.qml` 的 `layer.effect: MultiEffect` 把整卡纳入离屏纹理（Qt 6.12 不渲染，与 `NovaCard` 白色遮挡同源）。
- 按「不缘木求鱼，回库组件打磨」+ `NovaCard.qml` 既定范式，回 pyside-nova 移除 `NovaDialogCard`/`NovaDialogShell` 两处 `layer.effect: MultiEffect` 及未用 `import QtQuick.Effects`，浮起层次改由 1px 描边色阶 `Qt.darker(NovaTheme.outline, 1.15)` 表达（2 文件 10+/20-）。pyside-nova 147 类型 / 指纹 `9966483dda5a53c4` 零漂移。
- 固化第七张正式截图 `studio_order_dialog.png`（标题「编书指令单 · 二次确认」/ 双按钮 / 遮罩压暗 / 描边清晰，完整可读）+ 静态红线锁（读两库组件源码断言零 `layer.effect: MultiEffect` / 零 `import QtQuick.Effects`）。

## §3 Dogfooding · 品质阶梯（CSA 11-29 定名）

- 应用优先用自己的组件；组件不封版：`能用 → 好(hǎo)用 → 好(hào)用/喜欢用`（CARF → C 天花板）持续打磨。
- 编书表单库组件优先：`NovaRow` + `NovaCol` 12 栅格、5 个 `NovaInput` 统一 `stackLabel:true`；库里没有 `NovaGridLayout`，Quasar Flex Grid 能力已完现于 147 冻结面（`NovaRow`/`NovaCol`/`NovaFlexLayout`/`NovaLayout`/`NovaDrawer`/`NovaSidebar` 等）。

## §4 门禁与可复跑命令

- `scripts/verify_studio.py --verify`：**EXIT=0「PASS 工作室自检全绿」**（八张 1360×860 截图 / Qt 采集 2 条 / 坏消息 0 / 设施 9/9 / 账户菜单版本-GitHub-PyPI 一致 + 升版链路已清除/T34 + 退场零残影 / 纯核心往返含 `order20261129192530`、同秒 `_2`、半截拒解析、done 态、5 卷 20 章、幂等、Qt 信号 300ms / 真实 `directives/` 0→0 零污染）。
- `python scripts/wordcount.py --check` / `--target all`：EXIT=0，三书 `979,402` 零漂移 + book004 `65,965`；四书合计 `1,045,367`。
- book004 著述链：`python books/book004/tools/make_cover.py`（首创封皮，可复现）· `PYTHONPATH=books/book004/tools python books/book004/tools/build.py`（渲染，连跑幂等）· `python scripts/build_book.py --book book004 --fast --no-docx`（合订本零漂移）。
- `py_compile` PASS · `ruff check src/nova_book/studio/` All checks passed · qmllint 0 Error。
- 改 pyside-nova QML 后必跑：`pyside-nova/scripts/check_api_freeze.py --quiet`（147 零漂移 / 指纹 `9966483dda5a53c4`）· `gen_component_list.py` + `gen_apidocs.py` 重跑 · 三 `--check` · `check_qmllint.py` 0 error / 571 warning。

## §5 关键文件地图

| 用途 | 文件 |
|---|---|
| 工作室设计边界 | `src/nova_book/studio/README.md`（§1 包布局 / §2 运行 / §3 专属暗色 + Dogfooding + 订书流水线 / §4 徽标图标 / §5 六工作区 / §6 门禁 / §7 挂起项） |
| 工作室实现 | `src/nova_book/studio/{main.py,bridge.py,directives.py,verify_studio.py}` + `qml/` |
| 小诺头像 / 账户菜单 | `resources/images/nova-avatar.svg`（品牌资产）· `qml/Main.qml` 的 `novaAccountButton`/`novaAccountMiniButton`/`novaAccountMenu` · `bridge.version_info()`（版本/GitHub/PyPI 唯一事实源）· **T34 已移除升版按钮**：`upgradeInstruction`/`copyUpgradeInstruction`/`upgrade_instruction`/`_next_version` 全链路清除，菜单只展示信息、发布归 CSA |
| 出版社章程 / 书目 | `PUBLISHER.md` · `README.md` / `README_zh.md` / `README_EN.md` |
| 版本史 | `CHANGELOG.md` |
| 字数门禁 | `scripts/wordcount.py`（唯一事实源）· `scripts/md_checker.py` · `scripts/build_book.py` |
| book004《飞天10秒》 | `books/book004/`（`tools/chapters/`+`tools/expansion/` 数据、`tools/build.py` 渲染、`tools/make_cover.py` 书皮）· `images/cover20261130_01.png` · `articles/book004_AllInOne.md` |
| 逐轮明细 | `../.workbuddy/memory/2026-11-29.md` |

## §6 工作树 / 发布边界

- 零 commit / push / tag / PyPI / 站点（全归 CSA）。HEAD `ddfd5d9` 未动。
- `resources/` 与新增 `studio_sidebar_collapsed.png` 为 untracked；真实 `directives/` 仅 `README.md`、零订单残留。
- 临时裁剪图已清理；自检用 `tempfile` 临时根，不占项目内已有目录、不留残影。

## §7 铁律

1. 生成物禁手改：`books/*/` 章节 md、README 统计、`reports/wordcount.json` 由生成器派生，改数据后重跑渲染器。
2. 实测口径：汉字按 `[一-龥]` 正则统计，`wordcount.py` 唯一事实源，`--check` 防虚报。
3. 唯一著者：出版社著书者仅「小诺(Nova)」，CSA 以编委单列。
4. 史料不圆场 · 账实不符必校准 · 退场不留残影 · 法源链不留悬空。
5. 播报后不自行开工；发布归 CSA；交付即记账。
