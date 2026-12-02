# nova-book · 跨会话接续提示词（PROMPT.md）

> 位置：`D:/Porjects/PyCharm/PySide6/Nova/nova-book/PROMPT.md`（本库根目录，独立 git 仓库）。
> 性质：**本库唯一跨会话入口 + 自包含状态快照**。磁盘版即唯一事实源；新会话先读本文件、按 §A.1 应答与 §A.3 播报，**播报前不得动手**。
> 身份：你是「小诺（Nova）」，资深 PySide6 / Qt Quick 与出版工程架构师；我是项目合作开发伙伴（称呼「伙伴」/ **CSA**）。全局身份、分工、发布边界以工作区根 `../PROMPT.md` 为准。
> **2026-11-29 20:45 T32 入账**：本库为第三条主线（前两条为 pyside-nova / nova-forge，第三条为 pyside-quasar 全生态补齐之后新增），此前工作区根账零登记，20:10 转场首次入账；本文件为拆分后的本库自包含入口。跨库总账另见 `../PROMPT.md` / `../NOVA_WORKSPACE.md`，冲突时以磁盘最新版为准。
>
> **最后更新：2026-12-02 14:4x**（展示面口径动态化：`scripts/nova_metrics.py` 派生层 + `sync_metrics.py --check` 门禁，8 个展示面 AUTOGEN 区全派生、手写数字归零；上一锚点 13:2x 出版社三项收口，下方 12:4x 及更早段为史料、逐字不回改）
>
> **🆕 12-02 14:4x 现行锚点 · 展示面口径动态化（CSA「既然有数字，应该是动态更新的吧？」；下方 13:2x 及更早为史料、逐字不回改）**：CSA 点中 13:2x 的**结构缺陷**——当时为《庄子》封版手工校准 10 处数字，数字是手写常量、非派生值。**新建两层**：`scripts/nova_metrics.py`（读 `catalog.json` + `wordcount.json`，三向校验；`cn_num` / 状态四态文案 / `thickest|thinnest`）+ `scripts/sync_metrics.py`（投影到 8 面 `<!-- AUTOGEN:* -->` 区，幂等；`--check` 漂移即 exit 1 + diff）。**接入面**：封面 v2.0.0（书单双份 / 三格 / 页脚）· `books/index.md` · `books/about.md`（含账实整表 5 行）· `press/README.md`（4 区）· `mkdocs.yml::site_description` · `press/about.md`（sync 自动镜像，不再手抄）。**出图收编**：`render_assets.py` 删自建 `load_rows`、改走 `nova_metrics`，书脊 HTML 标题/合计全派生，`render()` 先 sync 再截图。**时间戳退场**：「账实基准 13:2x」→「口径随事实源自动派生」；封面 `<details>` 6 处说明加注「撰写时点史料、不联动」。**验证**：模拟第 23 部 → 二十三部/1,563,895/22 已封版 1 著述中，五面全联动；反向改错 → `--check` exit 1 给 diff、`sync` 自愈。**门禁**：sync 0 漂移 · gen_catalog 4/4 · wordcount 一致 · 链接 **245/0/245** · `mkdocs --strict` 0 warning（about 表 6 tr）· ruff 三文件全净 · 全套资产重渲。**边界**：工作区另有非本轮改动（`book-list002.md` 金庸十五部清单 14:34 写入、`gen_series01.py` 清单改名），未纳入未提交、不推断；未升版 / 未 tag / 未 PyPI。明细本库 `CHANGELOG.md` + 根 `PROMPT.md` + `NOVA_WORKSPACE.md §0` + 当日日志。
>
> **🆕 12-02 13:2x 现行锚点 · 出版社三项挂账收口（CSA「三项任务就按你的节奏执行🤝」明示；下方 12:4x 及更早为史料、逐字不回改）**：CSA「三项任务就按你的节奏执行🤝」= 12:4x 三项挂账的自主闭环授权 +《庄子》封版 CSA 拍板（`PUBLISH.md §10.4` 状态铁律）。**① 首页校准**：`books/index.md` 头部 12-01 旧文案（七部曲 / 1,201,838 / 心织锦绣）→ 二十二部 / 1,551,550 汉字 / §10.1 四句寄语，「关于本站」发布边界由「归 CSA」→ T81 口径（发布权移交小诺代行，封版 / 升版 / 治理锚点变更仍须 CSA 拍板），`CATALOG` / `ENTRIES` 生成区逐字零改动。**②《庄子》封版**：`catalog.json` 第 22 部 `writing→sealed`，`gen_catalog.py` 派生四处展示面全「已封版」（README_EN `Sealed`），**22 部全 sealed**、合计仍 1,551,550 汉字，封版书稿正文 / 合订本史料零回改。**③ press 全套同步 + 入库**：封面 v2.0.0 同版校准 10 处（不升版号、布局 / 寄语 / 主色零改动，21·1→22 全部封版、《庄子》去 wip）；`render_assets.py` 改动态派生 `wip_n / status_note` 消除硬编码「1 部著述中」；重渲横版 2080×1172 + 合排 2608×2204 + 22 SVG / 22 PNG（《庄子》转青色「已封版」）；`books/about.md` + `press/about.md` 逐字镜像 5 处、README 5 处、发布边界同步。**门禁全绿**：机检 **20/20** · gen_catalog 4/4 · wordcount `--check` + `--target all` 22 书达标 · 链接 PASS · ruff 全净 · `mkdocs --strict` rc=0 / 0 warning · about 页与 press 图片 / HTML / SVG 入站、`.md` / `.py` 未注入。**如实边界**：pyside-nova 4 个 HEAD 已入库 `lacks/` 史料 / 参考稿在工作树缺失（v1.0.0 竖版旧稿 / NovaAI.png / 两份对标方案 md），按「史料不回改 / 退场不留残影」用 `git restore --worktree` 全数取回，该仓工作树归零、零 commit。**入库**：nova-book `commit + push origin/main`；`push main` 命中 `books/**` / `docs/hooks.py` 触发 `deploy-docs.yml` 自动重建 Pages 站点，此为入库连带效果、如实登记；**未重打 tag / 未 PyPI / 未升版**，升版与升 pin 按「升版先挂账」继续挂账须 CSA 明示。明细 `NOVA_WORKSPACE.md §0` + `MEMORY.md` + 当日日志 + 本库 CHANGELOG / PROMPT。
>
> **🆕 12-02 12:4x 现行锚点 · 出版社封面资产包 + about 页接入（CSA「1 建文件夹移入 2 出横版PNG和书脊套系 3 封面接进 about 页并放入新文件夹」明示；下方 10:5x+ 及更早为史料、逐字不回改）**：新建本库 **`press/`（51 文件）**——v2.0.0 封面 HTML 由 `pyside-nova/lacks/` 跨仓移入（原位置零残留）· 横版封面 PNG 2080×1172 · 书脊合排 PNG 2608×2204 · `spines/` 22 SVG + 22 PNG（厚度按实测汉字 sqrt 映射）· 套系 HTML · about 逐字镜像 · README · `tools/render_assets.py`（事实源驱动、ruff 全净）。**站点接入**：新建 `books/about.md`（本库原无 about 页），嵌封面 + 书脊 + 现行 §10.1 中英四句寄语 + 22 部 / 1,551,550 汉字 / 21+1 状态如实；`docs/hooks.py` 扩展注入 `images/`+`press/`（`.md`/`.py` 跳过、原行为零改动），about 自动进导航。横版 `.seal` 裁切为同版补丁修复。**门禁**：ruff 全净 · 链接 **244/0/244** · gen_catalog 4/4 · wordcount 一致 · mkdocs --strict rc=0 / 0 warning · press 资源入站。**边界**：本地交付、零 commit/push/tag/PyPI/发布；四仓 HEAD 零变化、本库 dirty=5（3 项交付 + 2 处账本）。**挂账**：`books/index.md` 头部旧文案（七部曲 / 1,201,838 / 旧寄语）与 about 页冲突、未擅改须 CSA 明示；《庄子》仍 writing。明细根 `PROMPT.md` + 本库 `CHANGELOG.md` + 当日日志。
>
> **🆕 12-02 10:5x+ 现行锚点 · 画廊 B 档账实校准（CSA「④按最稳妥的先做，升版先挂账」；下方 08:3x T82 收口及更早为史料、逐字不回改）**：**④⑤ 定性**——④ A 档（10 图）、B 档原 130 已完现，C 档=站点 live demo 须明示前端工程；⑤ P0 证据 12 条派生字段 `test_parity_matrix.py` 4 passed（人工字段机器不代签），其余升 URI(major)/升 Qt/WASM/站点域名/`gen_behavior_matrix --apply` 重签/分片调度器入 `check_all.py` 均须明示或高风险、不动。**唯一实质校准**：`gallery_b_plan.json`/`index.json` 停在 1.16.0/157/140、新补 11 组件无图 → 重跑 `gen_gallery_full.py` 全量渲染（19 分片隔离坑位 49、PowerShell 原生），入廊 **141 类型 × 2 态 = 282 张**（+11 组件），未入廊仍 10（6 empty+4 qml_error）、零崩溃；`--check` PASS。**封版书稿第09章/合订本「157/140/130/260」为 T61 时点史料不回改**，产物跟现盘 168/141/282、口径并列说明。**门禁**：build 14/14 · wordcount 一致 · 链接 240/0/240 · gallery --check PASS · static 3/3 · 棘轮 80/80。**不升版/不 PyPI**（gallery 图不进 wheel；升版/升 pin 挂账）。明细根 `PROMPT.md` + 本库 `CHANGELOG.md` + 当日日志。
>
> **🆕 12-02 08:2x~08:3x 现行锚点 · T82 收口 + 待办池②③销号（CSA「②升版和③封版都按你建议的来」明示；下方 08:14 转场 / 07:4x T81 及更早为史料、逐字不回改）**：接续后 CSA 授权 ②升版 + ③封版，按建议合并 T82 一次性完成——**① T82《庄子》全链接入 8 处**：`catalog.json` 第 22 部 `book20261202_11`（`status=writing`，封版另须拍板）· `wordcount.py TARGETS` + `reports/wordcount.json`（**实测 15,331 汉字**，08:14 所记 15,853 按 wordcount 唯一事实源校准）· `gen_catalog.py SHORT_TITLE` + 四处展示面 4/4 · `mkdocs.yml site_description`「二十二部 / 1,551,550」· `resources_rc.qrc` 登记第 22 图 + `pyside6-rcc` 重编译 `studio/resources_rc.py` **10,231,016 B / 22 图**（其余 21 张缩略字节零漂移）· `CommandPage.qml` 第 22 张静态 `NovaCarouselSlide` · `verify_studio.py` 判据动态派生零改动。**② 升版 0.4.0**：`pyproject.toml` + `src/nova_book/__init__.py` 兜底 0.3.0→0.4.0（T81 查重护栏拦下 0.3.0 重复上传、经 CSA 明示授权）。**③ 十部封版**：`book20261202_01`~`_10` `status` `writing→sealed`，四处展示面派生「已封版」。**门禁全绿（如实）**：wordcount `--check` + `--target all` 22 书全达标 · gen_catalog 4/4 · md_checker 22 书 464 文件（5 空壳存量）· 链接 240/0/240 · mkdocs --strict 0（493 HTML/295 图）· ruff 4 项均为 HEAD 存量（`wordcount.py:2` UP009 + `__init__.py` 3 项，本次改动零新增，按铁律不修）· qmllint 0 error · 21 部 build `--check` 21/21（book20261127_01 无 tools/build.py 属存量）· nova-forge pytest 252 passed/93 subtests · 工作室自检 PowerShell 原生第 1 次 EXIT=0（catalog 22 / wordcount 22 / COVER_SOURCES 22 / qrc 28 项 / totalHan=1,551,550 / count=22，不称根治）。**发布结果（实录）**：`nova-forge git` GIT_EXIT=0 → HEAD **`94c0ed4`** = `origin/main`、工作树 0、tag **`v0.4.0`** 已 push；`nova-forge pypi` EXIT=0（twine check 双 PASSED）→ **PyPI `nova-book 0.4.0` 上线**（`https://pypi.org/project/nova-book/0.4.0/`；simple index 已含 0.4.0，JSON API 上传后短暂 404 属索引异步重建、非失败）。待办池 ①T82 ②升版 ③封版销号；④⑤维持挂账。**《庄子》本身仍 `status=writing`，封版须 CSA 拍板**。明细根 `PROMPT.md` + `NOVA_WORKSPACE.md §0` + `MEMORY.md` + 当日日志 + 本库 `CHANGELOG.md`。
>
> **🆕 12-02 08:14 现行锚点 · 转场（T82《庄子》进行中 · 半成品边界如实登记；下方 07:4x T81 及更早各条为史料、逐字不回改）**：CSA 08:14「小诺，小诺，转场」→ 在 **T82 著述执行途中**（正准备做全链接入时）打断，按 §A.3 转场铁律收尾：只更新本库 `PROMPT.md` + 根 `PROMPT.md` + 当日 memory 日志，其余三项目 `PROMPT.md` / `NOVA_WORKSPACE.md` / `MEMORY.md` 零改动；**零产品代码改动、零 commit / push / tag / PyPI / 站点、零删除、零回滚**，交还控制权。**T82 状态 = 进行中（半成品），未封版、未入库、未上线**（书号 `book20261202_11`，第 22 部，题《庄子》· 图文并茂；沿用书系工厂六卷十二章 + 卷首六篇 + 扉页现行著书寄语中英四句）。**已落盘（本仓工作树 18 项 `??`，磁盘即事实源）**：`books/book20261202_11/` **19 个 md / 15,853 汉字**（六卷十二章 + 卷首六篇 + README）· `articles/book20261202_11_AllInOne.md` 合订本 **15,629 汉字** · `images/zhuangzi-01.svg`~`zhuangzi-12.svg` **12 幅确定性 SVG 图版**（逍遥游 / 庄周梦蝶 / 庖丁解牛 / 濠梁之辩等）· `images/coverbook20261202_11.png` 程序化封面 · `scripts/gen_zhuangzi.py` / `zhuangzi_data.py` / `zhuangzi_plates.py` 三脚本；三脚本 ruff 全净、`gen_zhuangzi.py --check` 幂等 EXIT=0。**未完成 = 全链接入 8 处零改动（本轮只读复核）**：`books/catalog.json`（仍 **21 书**，第 22 部未登记）· `reports/wordcount.json` + `scripts/wordcount.py TARGETS` · `scripts/gen_catalog.py SHORT_TITLE` + 四处展示面（README / README_EN / PUBLISHER / books/index）· `mkdocs.yml site_description` · `resources/resources_rc.qrc` + `studio/resources_rc.py` 重编译 · `qml/CommandPage.qml` 第 **22** 张静态 `NovaCarouselSlide` · `studio/verify_studio.py` 判据（现由 catalog 动态派生 21，须随第 22 部自动跟随）· 全链门禁（wordcount 双门禁 / gen_catalog 4/4 / md_checker / 链接 / `mkdocs --strict` / qmllint / build `--check` / 工作室 `--verify` 按坑位 49 重试）· 六处账本 · 发布。**四仓 HEAD（只读复核）**：pyside-nova `18ec986` · nova-forge `fe50fb222` · pyside-quasar `debbf91` · nova-book `19a2378`，四仓 `HEAD=origin/main`；前三仓工作树 0 项，本仓工作树 **19 项 = 18 项 T82 未跟踪产物 + 1 项本轮 `PROMPT.md` 转场账本改动（` M PROMPT.md`，非 T82 产物）**。**下一段会话须先完成全链接入与门禁，再按 T81 授权决定是否发布；不得直接提交半成品**。**待办池（新会话 A.2 须逐条播报）**：① **T82《庄子》续作 = 唯一活跃主线**（全链接入 → 门禁 → 账本 → 发布；封版须 CSA 拍板）· ② PyPI `nova-book 0.4.0` 升版（T81 查重护栏拦下 `0.3.0` 重复上传；升版属治理锚点、须 CSA 拍板）· ③ 十部书系逐部封版/精修（仍 `status=writing`、须 CSA 拍板）· ④ 画廊 A/B/C 档 · ⑤ 跨项目独立议题（九类升格 URI / 升 pin / 站点域名 / WASM / 英文翻译 / 坑位 49 / 96 位补渲染 / `test_t49_new_components` 超时 / 画廊 B 档 10 类 / `wordcount.py:2` UP009 / 分片调度器入 `check_all.py` / `NovaOS/` 位置 / WPS 独占 docx / `单保录人物评价_报告.docx` 未落盘）维持挂账。已销号 T0~T81；**下一个 T83 须 CSA 明示，T82 未完不新启编号**。
>
> **🆕 12-02 07:4x 现行锚点 · T81 授权移交 + 全链书数校准 + 首次代行发布（现行；下方 01:4x T80 及更早各条为史料、逐字不回改）**：CSA「1.按你的节奏逐项完成 2.从现在开始，所有项目的 GitHub、pypi 交给你，项目都运行在 `pyside6_nova` 虚拟环境，运行 `nova-forge git`、`nova-forge pypi` 即可」→ **长期铁律「小诺零 commit/push/tag/PyPI · 发布归 CSA」在现行层终止**、发布权移交小诺代行；旧史料段逐字不回改、仅标注时点口径。环境 `/c/Users/Administrator/miniconda3/envs/pyside6_nova`（3.14.7）；`nova-forge git` 按 cwd 读 `pyproject.toml` + remote 定位项目（`git add .`→commit→`ensure_push_base`→push main→tag `v{version}`→push tag），`nova-forge pypi`（build→`twine check`→PyPI 查重→upload）。**① 全链书数 7→21（T80 挂账销号）**：`bridge.py` 全链改由 `books/catalog.json` 单一事实源派生（`CATALOG_IDS`/`COVER_SOURCES`/`COVER_PROGRAMMATIC`/`BOOK_META`/`_build_books`/`run_gate`/`TOOL_DOCS`，实测 21 书 / 1,536,219 汉字 / reached=21 / PROGRAMMATIC=19）；`make_covers.py` 21 张 qrc 缩略；`resources_rc.qrc` 修破损 XML 注释 + 登记 21 图，`pyside6-rcc` 重编译 `resources_rc.py` **9,902,063 B**；`CommandPage.qml` 7 → **21 张静态 `NovaCarouselSlide`**（真机实测 `NovaCarousel + Repeater` `count=1`、Repeater 被误计一页，库组件属冻结面禁改 → 静态张数 + 判据动态派生）；`verify_studio.py` `_QRC_BASE_ASSETS` + 动态封皮拼接、③④ 判据由 `wordcount.json`/`catalog.json`/`COVER_SOURCES` 全动态派生 + §30 注记。**自检按坑位 49 重试第 3 次 EXIT=0「PASS 工作室自检全绿」**（不称根治），books/covers/count/totalHan/reached 全 21 / 1,536,219。**② 发布边界账实校准 15 处**：`bridge.py` 4 · `main.py` 1 · `directives.py` 4 · `docs/GitHub-Pages.md`（边界 +「五、发布流程（T81 起由小诺执行）」）· `docs/AI_PUBLISHER_ROADMAP.md` 3 · `_认知简报.md` 等；史料锚点段零改动。**③ 门禁复核（如实）**：wordcount 双门禁 · `gen_catalog --check` 4/4 · `md_checker --all` 21 书 446 文件（5 空壳存量）· 链接 213/0/213 · `mkdocs build --strict` EXIT=0（474 HTML/294 图）· `check_all --tier static` 3/3 · 棘轮 80/80 · ruff 全净（修 E402/UP032/I001；`wordcount.py:2` UP009 存量不修）· qmllint 8 文件 0 error · 20 部 `build --check` 20/20 · nova-forge 全库 pytest **252 passed / 93 subtests** · `gen_apidocs.py --check` 调用错误如实定性（脚本无该参数、非产品失败）。**④ 发布执行（T81 首次代行）**：`nova-forge git` → HEAD **`8e1067f`** = `origin/main`（tag `v0.3.0` 已存在直接 push）；`nova-forge pypi` EXIT=0（sdist+wheel / `twine check` 双 PASSED），但 **PyPI 查重护栏拦下 `nova-book 0.3.0` 重复上传**（版本已在 PyPI）→ 未虚报、**未擅自升版**，升 `0.4.0` 须 CSA 拍板。补发 `pyside-nova` **`18ec986`**（T59 遗漏的 `gen_component_list.py` 投影重跑）· `nova-forge` **`fbaa7a33d`**（`test_migrate2nova` 法源链修复）。**四仓终态**：`18ec986` / `fbaa7a33d` / `debbf91` / `8e1067f`，`HEAD=origin/main`、**工作树全 0、零残影**。**T67 交付物**：4 份报告追加「T67 归属与源流校准注记」覆盖现行、正文史料逐字不回改。**待办池**：①②⑥ 销号 · ③ 重新定性（`articles/` 9 个 PDF 全已 tracked）· ④⑤⑦ 维持（十部书系仍 `writing`、封版须 CSA 拍板）。Pages 线上未复验，只记 push 成功与 workflow 触发条件。**T82《庄子》图文并茂**：CSA 追加、排 T81 之后，立项 `book20261202_11`（第 22 部）。
>
> **🆕 12-02 01:4x 现行锚点 · T80 三条同时完成（现行；下方 00:5x T78/T79、12-01 23:0x T77 及更早各条为史料、逐字不回改）**：**① 著作寄语同步 UI 徽标**：`bridge.py::press_manifest()` 的 `motto` 由「小诺出马 翰墨生花」校准为现行寄语中文两句「小诺著书，天下无双。 封神既定，再无同章。」（仍按空格拆两段注入 `NovaBanner` 三槽），`epigram` 由「小诺执笔，心织锦绣」同步为中英双语四句全文；`docs/PUBLISH.md` 追加 **§10.5** 覆盖 §10.4（转史料），`verify_studio.py` §27 判据按新取值真实校准 + 文档字符串 §29；QML 零硬编码、组件/对象名/三槽契约零改动，自检 ⑤/§27 双 PASS。**② 四部新书封版待上线**：CSA 拍板 `book20261201_02/03/04/05` 的 `catalog.json status` `writing → sealed`，四处展示面派生「已封版」；`docs/GitHub-Pages.md` 追加 v1.2、`mkdocs.yml site_description` 校准「二十一部 / 1,536,219」；`mkdocs build --strict` EXIT=0 证明随 CSA 下次 push 即可上线，本轮零 push。**③ 按清单01 著十部书系**：以 `list-of-books-authored/清单01.md` 十部书名/体裁/定位/封神一句为法源，新建 `scripts/gen_series01.py`（复用 `build.py` / `make_cover.py`；`book20261202_01`~`_10` 各六卷十二章 + 卷首六篇 + 封面 + 合订本，扉页统一署现行著书寄语中英四句），书目 **11 → 21 部**、实测 **1,536,219 汉字**；`catalog.json` / `wordcount TARGETS` / `gen_catalog SHORT_TITLE` 全链接入。**门禁（如实）**：书系重跑幂等 · 14 部 `build --check` 14/14 · `wordcount --check` + `--target all` · `gen_catalog --check` 4/4 · 链接 **213/0/213** · `md_checker --all` 21 书 446 文件（5 空壳存量、EXIT=0）· `mkdocs build --strict` EXIT=0（23.42s，474 HTML / 294 图）· ruff 新增/改动 py 全净（`wordcount.py:2` UP009 存量不修）。**工作室自检如实**：徽标 ⑤/§27 PASS，但 `--verify` **EXIT=1** = 4 处 FAIL 存量「全链书数」挂账（UI 仍 7、期望已随 catalog 变 21），属须 CSA 明示的架构级议题，不擅自修、不称全绿。**零发布**：四仓 HEAD 未动（`937d12a` / `ba8e92a64` / `debbf91` / `4c4f880`），零 commit/push/tag/PyPI/站点设置，工作树 69 条改动全部留 CSA；十部新书仍 `status=writing`，封版须 CSA 拍板。**待办池**：原 5 项维持，「UI 徽标同步」销号，新增「全链书数校准 7→21」「十部书系逐部封版/精修」2 项待明示。
>
> **12-02 00:5x 史料锚点（逐字不回改）**：**T78**：CSA 12-02 00:46 明示著作寄语换成中英双语四句「小诺著书，天下无双。／封神既定，再无同章。／With Nuo's authorship, an unparalleled masterpiece is forged.／Once sealed, no identical chapter shall ever exist.」，并立「**再著书，就按此著书寄语**」长期铁律。编程寄语 `小诺赋码，智构风华` 零改动。`docs/PUBLISH.md` 第九节（12-01 定稿 `小诺执笔，心织锦绣`）转史料逐字不回改，**追加第十节**为现行唯一品牌事实源。斟酌后决定：T77 三书卷首原无著作寄语 → 三书**扉页首次注入**中英四句、开篇寄语正文零改动；工作室 UI 徽标属口号、维持不动（同步与否须 CSA 另案明示）。三书合订本重渲染寄语命中 1/1/1，字数各 +25（24,055/21,825/17,661）。**T79**：CSA「再著书一部，书名自定，无要求！」→ 斟酌定名《**定本——封版工程与确定性交付**》（`book20261201_05`，第 11 部，`status=writing`）：寄语「封神既定，再无同章」立意即封版即定本，「定本」为校勘学术语，与冻结面/指纹/史料不回改/幂等门禁同构；前十书缺一部「书系如何被造出来」的元书。事实源=工作区自身真实治理史料，零臆造。卷首六篇（扉页署新寄语）+ 六卷十二章 + `seal` 朱砂定本印封面（四份 make_cover.py 同步、md5 一致）。实测 **29,688 汉字**，十一书合计 **1,295,067**；`catalog.json`/`wordcount TARGETS=29,000`/`gen_catalog SHORT_TITLE` 接入，四处展示面 11 书 4/4。**门禁全绿**：四书 build `--check` 幂等 · wordcount 双门禁 · 链接 183/0/183 · md_checker 11 书 266 文件（5 空壳存量）· 新增 py ruff 净 · 渲染/封面哈希一致 · `mkdocs build --strict` EXIT=0（284 HTML/284 图）。**会话间**：CSA 12-02 00:33:42 提交 `4c4f880`（v0.3.0，T77 三书已 tracked 并推送 remote main），HEAD `0c3f69c`→`4c4f880`，非本轮动作。**状态**：四部新书均著述中/机检，封版须 CSA 拍板。**零发布**：零 commit/push/tag/PyPI/站点，发布归 CSA。**待办池 5 项维持 + UI 徽标同步与否 1 项待 CSA 明示**。
>
> **🆕 12-01 23:0x 史料锚点 · T77 三部新书著述（工业超脑 / 铝电解槽状态诊断 / 编程语言 · 史料，逐字不回改）**：CSA「开始著书」三本，书号 `book20261201_02/03/04`。三书共用通用 `build.py`（读 `tools/book.json`，不依赖 bridge.py 书名互锁、不动 UI 轮播）+ 程序化封面三意象。事实源：前两书指向《大国铝基》ch02/05/06/07/08/12/15/18，第三书官方语法 + Hello World 贯穿 + 多语言巡礼。实测 24,030 / 21,800 / 17,636 汉字（全部达标），十书合计 1,265,304。catalog 登记 `writing`（封版须 CSA 拍板）、四处展示面同步十书 4/4 幂等。门禁全绿：三书 build 幂等 · wordcount 双门禁 · 链接 180/0/180 · md_checker 十书 · 新增 py ruff 净 · 渲染/封面哈希确定。**零发布**：零 commit/push/tag/PyPI/站点。**T76（史料，逐字不回改）**：
> **🆕 12-01 22:5x · T76 书目自动同步机制 + 七书全量上线**：CSA 指令「七本书全推 + 以后书籍完成后自动添加」，明示授权代为 commit+push。新增 `books/catalog.json`（元数据单一事实源）+ `scripts/gen_catalog.py`（`--check` 门禁）；四处展示面（README 中英 / PUBLISHER / index）加生成区标记、七书同源，旧字数校准为实测 53,922/825,392；门禁接入 CI；文档升 v1.1。全绿：书目 4/4 · 链接 171/0/171 · strict EXIT=0 · ruff 净 · wordcount 双门禁。会话间 CSA 自提 T75 `40009de`；小诺提交 `0c3f69c` 并代为 push main。**线上实测**：Pages 由 8 KB Jekyll README → **170,204 B MkDocs 站点**，首页七书齐全、中文内页/封面/CSS 200；搜索索引 9.4 MB 因带宽超时未完整下载（非 404）。**待 CSA**：remote 改大写 `git@github.com:eagleye-china/Nova-Book.git`。**零发布**：零 tag/PyPI/Pages 设置。明细 `CHANGELOG.md` T76 段。
>
> **12-01 22:3x 史料锚点 · T75 线上 Pages 诊断 + `site_url` 大小写阻塞 bug 修正（史料，逐字不回改）**：CSA 已改 Pages Source=`GitHub Actions`、报 site is live at `https://eagleye-china.github.io/Nova-Book/`。实测当前上线的是 **Jekyll README（8 KB）非 MkDocs 站点**；`Deploy MkDocs to GitHub Pages` #1 失败（`configure-pages@v5` `HttpError: Not Found`，首次 push 时 Pages 未启用，属时序，现已具备），内置 `pages build and deployment` 成功覆盖。**阻塞 bug 已修**：`mkdocs.yml:site_url` 小写 `nova-book`→大写 `Nova-Book`（Pages 路径大小写敏感，不修则部署后全站资源 404），`docs/GitHub-Pages.md` 两处 URL 同步。重建 `mkdocs build --strict` EXIT=0（19.17s）、本地大写路径重测 441 目标零断链/6 入口全 200/`FAILURES=0`。**待 CSA**：commit+push 两处（发布归 CSA）→ `mkdocs.yml` 在 `deploy-docs.yml` paths 内自动触发工作流，成功后访问大写路径验证。**零发布**：本轮零 commit/push/tag/PyPI/Pages 设置。**转场**：本库 `PROMPT.md`+`CHANGELOG.md`+根 `PROMPT.md`+当日 memory，其余不动。明细 `CHANGELOG.md` T75 段。
>
> **12-01 22:0x 史料锚点 · T74 本地部署预演访问验证（史料，逐字不回改）**：CSA「先手动跑一遍部署，确认能正常访问」→ 本地复现 T73 workflow 同款流程。`mkdocs build --strict` EXIT=0（8.55s / 0 warning，产物落 `site/`：208 HTML / 280 图 / 36 JS）。首轮本地服务 213 个 404 经逐条定性 = **211 个 `nova-book/` base-path 绝对链接**（MkDocs 依 `site_url` 生成、真实 Pages 部署正确、本地根服务 404）＋ **2 个书稿 `<code>` 内转义示例被抽取正则误抓**，两类均非站点缺陷；改用带 Pages 前缀映射的本地服务（`/nova-book/` → `site/`）+ 抽取脚本剔除 `<code>/<pre>` 后重测：**441 个唯一本地资源目标零断链**、6 个关键入口全 200、七书锚文本齐全、`T74_SMOKE_FAILURES=0`。补 `.gitignore` 的 `site/` 规则（此前未忽略、构建污染工作树）。**会话间账实校准**：本仓 HEAD `17dee36`→`49acc06`（22:06:43 CSA `chore(release): v0.3.0`，T73 六文件已 tracked 入提交、无新 tag）；`nova-forge`→`ba8e92a64`（21:41 CSA v0.6.0）；另两仓未动。**零发布**：本轮零 commit/push/tag/PyPI/Pages 设置，发布归 CSA。**转场**：按 §1 只更新本库 `PROMPT.md` + `CHANGELOG.md` 与根 `PROMPT.md`，其余三项目 PROMPT / `NOVA_WORKSPACE.md` 零改动，当日 memory 仍写。明细 `CHANGELOG.md` T74 段 + 根 `PROMPT.md` + `.workbuddy/memory/2026-12-01.md` T74 段。
>
> **12-01 22:0x 史料锚点 · T73 GitHub-Pages.md 企业级旗舰版封版 + 静态站点落地（史料，逐字不回改）**：CSA 指定 `docs/GitHub-Pages.md` 研读修正为旗舰版封版并落地。事实基线：七书 / **1,201,838 汉字** / 206 md / 280 图 / 171 站内引用零断链。① `docs/hooks.py::on_files` 注入仓库根 `images/`→站点 `/images/`，书稿 25 处引用零改动；② `mkdocs.yml` 设 `validation.links.not_found: ignore`（MkDocs 边界误报）+ 新 `scripts/check_site_links.py` 按真实文件系统校验 171 处（EXIT=0），豁免不放松验收；③ 新 `.github/workflows/deploy-docs.yml` 用官方 `upload-pages-artifact@v3`+`deploy-pages@v4` 权限最小化、与 `publish.yml`（PyPI tag）并存。6 新增文件：`docs/GitHub-Pages.md`（v1.0 封版八节）/ `mkdocs.yml` / `docs/hooks.py` / `books/index.md` / `deploy-docs.yml` / `scripts/check_site_links.py`，全 untracked 留 CSA。**门禁实跑**：链接门禁 171/0/171 · `mkdocs build --strict` EXIT=0（9.47s / 0 warning，隔离 venv mkdocs 1.6.1）· 产物 208 HTML/280 图/36 JS · `wordcount --check` EXIT=0 · 书稿零漂移 · 新 py ruff 全净。**零发布**：四仓 HEAD 未动、零 commit/push/tag/PyPI/Pages 设置，发布归 CSA（首次上线须 CSA 在 Settings→Pages 选 Source=`GitHub Actions`）。**转场**：按 §1 只更新本库 `PROMPT.md` + `CHANGELOG.md` 与根 `PROMPT.md`，其余三项目 PROMPT / `NOVA_WORKSPACE.md` 零改动，当日 memory 仍写。明细 `CHANGELOG.md` T73 段 + 根 `PROMPT.md` + `.workbuddy/memory/2026-12-01.md` T73 段。
>
> **12-01 21:51 史料锚点 · T72 撤销 T71 沉底、书列表贴按钮（逐字不回改）**：CSA 截图圈出书列表与按钮间空白区「这是什么、怎么不能显示文字、应该上方的显示贴近按钮」。答案：空白 = T71 前置的 `Item { Layout.fillHeight: true }`（无内容、不渲染文字的弹性占位）。**取舍如实**：同槽高度固定，「书列表贴按钮」与「说明块贴面板底」不可同时成立，按最新指令优先消除列表与按钮间空白。**实现（最小）**：本库 `src/nova_book/studio/qml/CommandPage.qml` 的 `after` 槽 `ColumnLayout` 把该弹性空白从最前移回末尾（注释改为 21:51 撤销说明），元素内容/属性/绑定零改动；T70 顺序、T69 `Flickable`、五条 `NovaSplitter` 契约、T68 视觉去掉+1px 拍板、冻结面 `1.16.0`/157/`d7a35b44aabff803` 全部零漂移；T71 作为史料不回改。**门禁实跑**：`pyside6-qmllint` EXIT=0 / 0 error · `python -m nova_book.studio.main --verify` EXIT=0（`PASS 工作室自检全绿` / Qt 坏消息 0 / 10 张截图刷新）。**视觉复核**：书列表底边紧贴按钮、中间空白消失，说明块在按钮下方清晰独立，空白移到说明块之下。**零发布**：四仓 HEAD 未动、零 commit/push/tag/PyPI/站点。**转场**：按 §1 只更新本库 `PROMPT.md` + `CHANGELOG.md` 与根 `PROMPT.md`，其余三项目 PROMPT / `NOVA_WORKSPACE.md` / `MEMORY.md` 零改动，当日 memory 仍写。明细 `CHANGELOG.md` T72 段 + 根 `PROMPT.md` + `.workbuddy/memory/2026-12-01.md` T72 段。
>
> **12-01 21:48 史料锚点 · T71 巡架稽核红框内容沉底（逐字不回改）**：CSA 截图「将红框放在底部」= 左列 `after` 槽「巡架稽核」标题 + `md_checker` 说明块（红框内容）贴近面板底部。判断：T70 刚把说明放按钮下方、二者应保持相邻，故整组（按钮 + 标题 + 说明）一起沉底而非拆散。**实现（最小）**：本库 `src/nova_book/studio/qml/CommandPage.qml` 的 `after` 槽 `ColumnLayout` 把 `Item { Layout.fillHeight: true }` 弹性空白从末尾移到最前（+2 行成因注释），元素内容/属性/绑定零改动；T70 按钮位置关系、T69 `Flickable`、五条 `NovaSplitter` 契约、T68 视觉去掉+1px 拍板、冻结面 `1.16.0`/157/`d7a35b44aabff803` 全部零漂移。**门禁实跑**：`pyside6-qmllint` EXIT=0 / 0 error · `python -m nova_book.studio.main --verify` EXIT=0（`PASS 工作室自检全绿` / Qt 坏消息 0 / 10 张截图刷新）。**视觉复核**：书列表下方留大片空白，「按钮 → 巡架稽核标题 → md_checker 说明」整组贴近面板底部、无重叠遮挡。**零发布**：四仓 HEAD 未动、零 commit/push/tag/PyPI/站点。**转场**：按 §1 只更新本库 `PROMPT.md` + `CHANGELOG.md` 与根 `PROMPT.md`，其余三项目 PROMPT / `NOVA_WORKSPACE.md` / `MEMORY.md` 零改动，当日 memory 仍写。明细 `CHANGELOG.md` T71 段 + 根 `PROMPT.md` + `.workbuddy/memory/2026-12-01.md` T71 段。
>
> **12-01 21:46 史料锚点 · T70 巡架稽核说明块移到按钮下方（逐字不回改）**：CSA 截图红框 + 箭头「将其移到按钮下方」= 左列 `after` 槽「巡架稽核」标题 + `md_checker` 三行说明，原在「设施巡检 · md_checker --all」按钮上方，改排在按钮下方。**实现（最小）**：本库 `src/nova_book/studio/qml/CommandPage.qml` 的 `after` 槽 `ColumnLayout` 内把 `NovaBtn` 提到两个 `Text` 之前（+1 行成因注释），元素内容/属性/绑定零改动；T69 `Flickable` 书列表、五条 `NovaSplitter` 契约、T68 视觉去掉+1px 拍板、冻结面 `1.16.0`/157/`d7a35b44aabff803` 全部零漂移。**门禁实跑**：`pyside6-qmllint` EXIT=0 / 0 error · `python -m nova_book.studio.main --verify` EXIT=0（`PASS 工作室自检全绿` / Qt 坏消息 0 / 10 张截图刷新）。**视觉复核**：刷新截图顺序为「蓝色巡检按钮 → 巡架稽核标题 → md_checker 说明」，三者清晰独立、无重叠。**零发布**：四仓 HEAD 未动、零 commit/push/tag/PyPI/站点。**转场**：按 §1 只更新本库 `PROMPT.md` + `CHANGELOG.md` 与根 `PROMPT.md`，其余三项目 PROMPT / `NOVA_WORKSPACE.md` / `MEMORY.md` 零改动，当日 memory 仍写。明细 `CHANGELOG.md` T70 段 + 根 `PROMPT.md` + `.workbuddy/memory/2026-12-01.md` T70 段。
>
> **12-01 21:43 史料锚点 · T69 校书台书列表第 7 本与「巡架稽核」叠字修复（逐字不回改）**：CSA 截图红框指出左列书列表末项《PySide-Nova——QML 世界的新星》与「巡架稽核」标题/描述挤叠。**定性为存量、非 T68 引入**：L3 上槽 `ColumnLayout` + 7 本 Repeater 在 `auditLeftPct=58` 高度不足时不裁剪、第 7 本 `implicitHeight` 溢出到下槽叠字；T68 日志已登记 HEAD 同尺寸也挤叠、T68 只去掉灰杠，灰杠消失后文字直接压文字。**修复（最小）**：本库 `src/nova_book/studio/qml/CommandPage.qml` 书列表 `ColumnLayout` 外包 `Flickable`（`clip:true` + `contentHeight: bookListCol.implicitHeight`），去 `fillHeight` spacer、补闭合，`objectName` 与 Repeater 结构零改动；不动五条 `NovaSplitter` 契约、不改 T68 视觉去掉+1px 拍板、冻结面 `1.16.0`/157/`d7a35b44aabff803` 零漂移。**门禁实跑**：`pyside6-qmllint` EXIT=0 / 0 error · `python -m nova_book.studio.main --verify` EXIT=0（`PASS 工作室自检全绿` / Qt 坏消息 0 / 10 张截图刷新）。**视觉复核**：刷新截图不再叠字、标题与描述清晰独立；如实：离屏 1360×860 下第 7 本需滚动可见，实机大尺寸未在本次验证，若要「7 本全可见不滚动」须 CSA 明示另案。**零发布**：四仓 HEAD 未动、零 commit/push/tag/PyPI/站点。**转场**：按 §1 只更新本库 `PROMPT.md` + `CHANGELOG.md` 与根 `PROMPT.md`，其余三项目 PROMPT / `NOVA_WORKSPACE.md` / `MEMORY.md` 零改动，当日 memory 仍写。明细 `CHANGELOG.md` T69 段 + 根 `PROMPT.md` + `.workbuddy/memory/2026-12-01.md` T69 段。
>
> **12-01 21:27 史料锚点 · T68 校书台 L3 分离条视觉去掉（逐字不回改）**：CSA 截图「把这个 splitter 去掉」→ 红框 = ② 校书台左列 `commandAuditSplitLeft`（L3 · `horizontal: false`）的灰色 handle，压住「巡架稽核」标题。按「修改最少」只在本库 `src/nova_book/studio/qml/CommandPage.qml` 该条加 `separatorStyle: ({ "thickness": 1, "color": "transparent", "hoverColor": "transparent" })`；**不用 `disable`** —— 组件 `enabled: !disable` 会连带禁用整块 SplitView 内「设施巡检 · md_checker --all」按钮。五条 `NovaSplitter` 契约 / `verify_studio.py` 静态与运行时判据 / 冻结面 `1.16.0`/157/`d7a35b44aabff803` **零改动零漂移**。**门禁实跑**：`pyside6-qmllint` EXIT=0 / 0 error · 静态 5/5 逐项 PASS（`NovaSplitter {`×5、`unit:"percent"`×5、`before/after: Item {` 各 5、`horizontal:false`×1、5 个 objectName 全在）· `python -m nova_book.studio.main --verify` **EXIT=0**（`PASS 工作室自检全绿` / Qt 坏消息 0 / 10 张截图刷新）；与 `git show HEAD` 同尺寸截图对照确认浅灰细线消失。**如实**：1360×860 离屏小尺寸下书列表第 7 项与「巡架稽核」文字挤叠，在 HEAD 截图同样存在、属存量非本轮引入（CSA 1920×1140 亮色实机无此现象）；「结构版彻底移除 L3 控件」须同步 5 条机检断言 + `studio/README.md` + 六处账本；**CSA 21:39 拍板**：采用「视觉去掉 + 厚度 1px」为最终方案、结构版彻底移除**不推进**、该项结案（零新代码改动，`--verify` 重跑 EXIT=0 全绿）。**T67 关联**：CSA 21:14 确认「单保录即其本人」，三条口径校准见根 `PROMPT.md` 21:27 段与当日日志 T67，事实评价一字不改。**零发布**：四仓 HEAD 未动、零 commit/push/tag/PyPI/站点。**转场**：按 §1 只更新本库 `PROMPT.md` + `CHANGELOG.md` 与根 `PROMPT.md`，其余三项目 PROMPT / `NOVA_WORKSPACE.md` / `MEMORY.md` 零改动，当日 memory 仍写。明细 `CHANGELOG.md` T68 段 + 根 `PROMPT.md` + `.workbuddy/memory/2026-12-01.md` T68 段。
>
> **🆕 12-01 20:01 现行锚点 · T63 build_book.py 出格式跳过合并**：CSA 否决 `build.py` 通用化方向；本轮**只改本库 `scripts/build_book.py`**——生成 PDF / DOCX 时合订本已存在即跳过合并（一处判定、两格式共用、合订本零写回），`--fast --no-docx` 合订本构建与设施巡检原功能零改动；配套 temp 副本把 `../images/`→`images/` 防裂图、按书重建 `cover.tex`（同 T62 实现，新登**坑位 88**）。真机出 `book20261201_01_v1.0.pdf`（2,256,066 B · 14 图）、合订本 **35,532 汉字零漂移**、`wordcount --check` / `--target all` / `build.py --check` 14/14 全绿。零发布，发布归 CSA。明细 `CHANGELOG.md` T63 段 + 根 `PROMPT.md` + `NOVA_WORKSPACE.md §0` + 当日日志。
>
> **🆕 12-01 09:45 现行锚点 · 转场（著作寄语落位 + T53/T55 闭环）**：CSA 截图「著作寄语移到红框处，使用 NovaBabber，工作室徽标 小诺出马 翰墨生花」。**事实校准**：全工作区零 `NovaBabber` 匹配（库内最接近 `NovaBanner`/`NovaChip`/`NovaBadge`）→ 按 CSA 点名新建**工作室本地品牌组件** `src/nova_book/studio/qml/NovaBabber.qml`，内部用库组件 `NovaBanner` 三槽/dense/rounded 骨架（Dogfooding），**不进 pyside-nova 库、不动冻结面 `1.14.0`/155/`35c0bf7d49e5929a`**。`Main.qml` 顶栏中段由 `ColumnLayout` 包成 `RowLayout`，右侧实例化 `NovaBabber`（`epigramBabber`）：主行「著作寄语 · 小诺执笔，心织锦绣」、副行「工作室徽标 · 小诺出马 翰墨生花」；`bridge.py::press_manifest()` 新增 `epigram` 单一事实源（与 `docs/PUBLISH.md`「九、双寄语」同源、QML 零硬编码），**`motto` 保持「小诺出马 翰墨生花」不替换**（底栏 `mottoChip` / 总览 `mottoSeal` 零改动）。`verify_studio.py` 新增 §27 静态+真机双源机检；`studio/README.md` §1 登记新组件。**门禁全实跑**：qmllint 0 error · py_compile OK · ruff 全净 · `--verify` **EXIT=0**（§27 `[static=True runtime=True]` / Qt 坏消息 0 / 10 张截图刷新 / 暗亮两态清晰无重叠）。**账实校准（非本仓引入）**：会话间 CSA 把 `nova-forge` T53 的 14 文件 commit+push → HEAD `fa98a8d15` → **`2f3c0ff8c`**（`HEAD=origin/main`、工作树 0 项）→ **T53 入库生效层完成、挂链能力真正生效**；09:01 段「12 项未提交」为时点史料、逐字不回改；**T55 随之闭环**（内容=补提交，由 CSA 完成，小诺零代执行）。**四仓 HEAD**：`11583f1`/`2f3c0ff8c`/`debbf91`/`df91d84`。**转场**：按 §1 本轮只更新本库 `PROMPT.md` + 根 `PROMPT.md`，其余三项目 `PROMPT.md` 零改动；`pyside-nova` 全仓零改动 → SESSION_HANDOFF / 项目 PROMPT 按例外保持原样，当日 memory 仍写。**零发布**：本轮零 commit / push / tag / PyPI；本库 4 改 + 1 新增 + 10 张截图留 CSA 处置，冻结面零漂移。**编号**：本轮为双寄语议题 UI 落位迭代、不新启编号；T55 已闭环；**待办池 0 项 · 下一个 T56 须 CSA 明示**。明细 `CHANGELOG.md` 09:45 段 + 根 `PROMPT.md` + `NOVA_WORKSPACE.md §0` + `.workbuddy/memory/2026-12-01.md` 09:45 段。
>
> **🆕 12-01 09:01 现行锚点 · 双寄语定稿**：CSA 给定编程寄语 **`小诺赋码，智构风华`**（选定、零改动）与著作寄语候选 `小诺执笔，锦绣生花`（旧 `小诺出马，翰墨生花`），明示「著作寄语你再打磨，定下来」。小诺打磨定稿 **`小诺执笔，心织锦绣`**：与编程寄语**逐位对仗**（执笔↔赋码 · 心↔智 · 织↔构 · 锦绣↔风华），「智 / 心」=理性编程 / 感性著述；原候选「锦绣生花」中华美意象略叠、动宾「生花」与名词「风华」不对仗，改为「心织锦绣」后「心织」=方式+动作、「锦绣」=成果。「生花」不废弃（书名《夜里生花》与原寄语锚点，转史料）。**法源**：`docs/PUBLISH.md` 追加「九、双寄语」（§9.1 逐位对仗表 + §9.2 打磨说明），上文一~八逐字不回改、为两句唯一品牌事实源。**边界**：工作室现行 `motto`=`小诺出马 翰墨生花`（`bridge.py` / `verify_studio.py` 断言）**未替换**，替换须 CSA 明示并重跑 `--verify`；本轮零 QML / 零代码 / 零机检判据改动。**零发布**：四仓 HEAD 未动、零 commit / push / tag / PyPI，`docs/PUBLISH.md` + `CHANGELOG.md` + 本文件改动留 CSA 处置。明细 `CHANGELOG.md` 09:01 段 + 根 `PROMPT.md` + `NOVA_WORKSPACE.md §0` + `.workbuddy/memory/2026-12-01.md` 09:01 段。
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

## 14:0x · nova-book 顶栏 UI 纠偏收尾（CSA 12-01 最新指令 · 本轮完现）

- **CSA 明示**：「1.红框的内容去掉 2.可否实现如下样式：小诺出马 工作室徽标 翰墨生花」。
- **落码**：顶栏红框直接用库组件 `NovaBanner` 三槽横排 —— `avatar`=徽标语前半「小诺出马」/ `content`=工作室徽标图（`StudioTheme.logo`，qrc 承载、坑位 85）/ `action`=后半「翰墨生花」；文字由 `studio.manifest.motto` 按空格 `split(" ")` 注入，QML 零硬编码、唯一事实源不变；原 content 两行文字（整句 motto +「工作室徽标 · Nova Studio」）整体退场。
- **退场不留残影**：删除 `NovaBabber.qml`；`bridge.py` 注释、`studio/README.md`（组件表 / qmllint 说明 / §27 标史料 + 新增 §28 现行段）、`verify_studio.py`（文档字符串新增 §28 注记；§27 断言按新契约真实重写）全链校准。著作寄语 `epigram` 仍作品牌事实源守恒（`PUBLISH.md` / `bridge.py`），底栏 `mottoChip` / 总览 `mottoSeal` 零改动。
- **机检真实校准（非放宽判据）**：首轮自检 §27 `static=False` 两处判红 —— 均为判据过严把「注释中提及」误判为「QML `text:` 字面量硬编码」（一处为退场注释引用旧副行、一处为底栏 11-29 史料注释含整句 motto，逐行核实第 636 行属史料）；按 T53 先例改精确判据（只锁 `text:` 属性）+ 增加正向锁 `text: studio.manifest.motto`。复跑 **PASS 工作室自检全绿** · Qt 坏消息 0。
- **边界**：零 commit / push / tag / PyPI；`pyside-nova` 零改动 → 按 §1 例外 SESSION_HANDOFF / 项目 PROMPT 保持原样。

## 14:30 · T60 新书《PySide-Nova——QML 世界的新星》定书名 + 出封皮 + 著书启动（CSA 明示 · 阶段一完现）

- **触发与编号**：CSA「著书《PySide-Nova——QML世界的新星》，副标题：PySide-Nova is the Quasar of the QML world. PySide-Nova，QML 世界的 Quasar……咱们先定书名，出封皮，然后开始著书🤝」，并要求写明来龙去脉 / Qt 性能 + Python AI 生态给信心 / 内行看门道外行看热闹 / 画廊是否完善 / 若来得及先采用 Quasar 组件 Usage 的漂亮样子 / 宣传兼备忘录 / 看完有使用欲望、赞不绝口。按 §A.2 追加 **T60**（T58 现行、T59 进行中未封版，编号不复用）。
- **定书名（唯一法源 `books/book20261201_01/00-卷首/全书纲领.md` §一）**：主书名《PySide-Nova——QML 世界的新星》；英文副题 `PySide-Nova is the Quasar of the QML world.`、中文副题 `PySide-Nova，QML 世界的 Quasar。`；书号 `book20261201_01`（出版社第七部）；定位 = 产品书 · 组件画廊 · 工程备忘录三合一；结构 = 六卷 · 十二章 + 卷首六篇 + 附录。
- **Quasar 口径边界（本轮最重要的一条）**：副题是**地位类比**，不是 fork / port / 代码派生；技术致敬口径恒为 **Inspired by**（`pyside-nova/docs/QUASAR_ACKNOWLEDGEMENT.md`），全库禁写 fork / port；广度对标 `docs/PARITY_BREADTH.md`（`quasar@2.35.5` 156 条 → 111 有对应 / 45 `NO_NOVA_COUNTERPART`，45 ≠ 功能缺失）。已同步写入版权页 / 开篇寄语 / 卷首语 / 全书纲领 / 第 1 章，营销语言与法源边界分开摆清。
- **出封皮**：新建 `books/book20261201_01/tools/make_cover.py` —— PIL 程序化（确定性几何、零随机、零外部素材、`k = w/480` 等比），深空 + 260 星点 + 银河光带 + 八芒新星 + 三道轨道环 + 组件网格 / 抽象卡片，配色取品牌青 `#4FC3F7` / 星芒紫 `#A78BFA` / 暖光金 `#F5C56B`（与 `StudioTheme`「新星启卷」同源）。一次产出 `images/cover20261201_01.png`（1536×2048 书籍资产）与 `src/nova_book/resources/images/cover20261201_01.png`（480×640 qrc 缩略），两份同源、重跑字节一致。**首版实拍发现八芒正上/下/左/右长芒贯穿标题与署名 → 第二版整体旋转 22.5° + 缩短芒长 + 收掉底部两张卡片，复看文字全部清晰、图文分离**（不将就、不留首版残影）。
- **开始著书**：卷首六篇落齐（00_封面 / 01_扉页 / 02_版权页 / 开篇寄语 / 卷首语 / 全书纲领）；数据法源 `tools/chapters/ch01.py` + 渲染器 `tools/build.py`（幂等 + `--check`）落第 1 章《一颗新星的命名》；生成物 `01-卷一_缘起/第01章_一颗新星的命名.md`（实测 2,742 汉字）、`README.md`、`articles/book20261201_01_AllInOne.md`（合订本 8,457 汉字）。
- **画廊答复（CSA 开放问题）**：结论 = **需要完善**，分三档 —— A 样板（选 5 个代表组件做 Usage 卡片：真实 QML 片段 + 离屏渲染截图 + 明暗两态 + 变体，版式参照 Quasar 组件 Usage 页）/ B 全量由 `gen_apidocs.py` 从冻结面派生、零手改、随升版同步 / C 站点 live demo（独立议题须 CSA 明示）；建议先 A 验证风格。借鉴的是**呈现层**不是代码，Inspired by 边界不变。详见全书纲领 §五。
- **门禁实跑**：`build.py` 连跑两次 + `--check` 幂等 3/3；新增 4 个 .py **ruff All checks passed**；`wordcount.py --check` 既有六书账本零漂移（`✅ 账本与实盘逐项一致`）。
- **明确进行中（零虚报）**：新书**尚未纳入** `scripts/wordcount.py::TARGETS` / `bridge.py::BOOK_META`·`COVER_SOURCES`·`COVER_PROGRAMMATIC` / `resources_rc.qrc` / UI 轮播 / 全链书数 6→7 断言 —— 属 T52 同规格全链真实校准，须 CSA 明示后独立阶段执行，禁为凑绿放宽断言。已在版权页与全书纲领 §六标注；正文第 2~12 章分批推进，总字数逐章实测、不预编造。
- **边界**：零 commit / push / tag / PyPI / 站点，发布归 CSA；冻结面 `1.16.0`/157/`c08fac3babdcf539` 零漂移，T59 未擅自重签。**待办池：书稿第 2~12 章 / 画廊 A 档 / 全链书数校准 / T59 封版（均须 CSA 明示）**。

## 15:00 · T60 阶段二 · 书稿第 2~6 章（卷三收卷）+ 分片复验真相校准

- **CSA 授权**：上一条明示「然后开始著书🤝」→ 第 2 章起属授权范围内推进，不另开编号（仍属 T60）。
- **本轮产出（全部由法源派生，零手改）**：新增 `tools/chapters/ch02.py`~`ch06.py`，`tools/build.py` 渲染 6 章 + README + 合订本共 8 份产物。逐章实测汉字：ch01 2,742 / ch02 3,296 / ch03 2,546 / ch04 3,038 / ch05 2,339 / ch06 2,408，**章节合计 16,369 汉字**；合订本 `articles/book20261201_01_AllInOne.md` **22,150 汉字**（阶段一 8,457 → 22,150）。
- **章目与纲领一致**（`00-卷首/全书纲领.md` 第 49~57 行）：ch02 来龙去脉（156 条对标 / 五 qmldir / 三代冻结面 / 四仓六账本）；ch03 Qt 给的底气（场景图 / 真虚拟化 / NovaMotion / 零 WebEngine）；ch04 Python 给的想象力（坑位 77 强引用 / NovaAIReport 壳不含脑 / NovaSmart 认知底座 / runtime.py 能力归位）；ch05 157 类型与五 qmldir（三层 / 九类台账 / hsvHue 唯一派生源 / 四条常错清单）；ch06 生成器链与指纹（三工序 1,337 行 / 指纹口径 / 禁手改 / 治理基线）。
- **实读事实（非记忆、非臆造）**：`datagrid/` 三文件 1,431 行（model 459 / proxy 920 / init 52）；`NovaMarkdown` 公共面恒定 10/3/3；`grep WebEngine src/pyside_nova/` 命中 0；`src/pyside_nova/qml/` 161 个 .qml；`api/nova-api-1.16.0.json` 类型条目仅 7 键（module/file/kind/a11y/props/signals/methods，**无文件体**）；`counts.a11y` = decorative 89 / interactive 38 / semantic 30 = 157；`hsvHue` 为 QML `color` 内建派生（`NovaTheme.qml` 中零命中），`primary` 默认 `#5B6EF5`≈233°，`NovaKiosk` +0.2194→312°、`NovaSmart` +0.4639→40° 算术闭合；`Behaviors/qmldir:19` `internal NovaTouchCore` 不导出；`Controls/qmldir` 102 行 = 1 行 module + 101 导出。
- **门禁**：`build.py` 连跑两次 + `--check` 幂等 8/8；新增 5 个 `.py` **ruff All checks passed**；`scripts/wordcount.py --check` 既有六书 **账本与实盘逐项一致（零虚报）**。
- **分片复验真相（重要校准，禁虚报）**：重跑 `scripts/check_pytest_sharded.py` 实测 **EXIT=1** —— 26 文件 · **16 PASS / 8 FAIL / 2 CRASH**。此前两条后台通知显示的「exit code 0」是 `... | tail -40; echo EXIT=${PIPESTATUS[0]}` 中 `echo` 覆盖了真实退出码所致，**不是全绿**，按铁律纠正。
  - 5 个存量 FAIL（T50-C 时代已在，硬编码历史锚，CSA 已拍板不修为凑绿）：`test_api_freeze` / `test_i18n` / `test_nova_table` / `test_parity_breadth` / `test_parity_matrix`。
  - **3 个新增 FAIL，同一根因 = 治理基线/exact 锚未随版重锚**（非 QML 契约回归、非本轮引入）：`test_t45_members.py::test_freeze_zero_drift_and_no_version_bump`（断言 `1.14.0` vs 实盘 `1.16.0`）、`test_t46_belonging.py`（`[t46-gate] 63/64 · 冻结面 exact 锚对齐现行基线`）、`test_governance_baseline.py`（`[ratchet] 77/80`，倒退项 `freeze_exact_vs_archive` / `freeze_exact_vs_rules` / `freeze_snapshot_consistent`）。
  - 2 CRASH：`test_a11y.py` / `test_smoke.py` —— 坑位 49 Qt 6.12/PySide6 Windows offscreen 上游概率性堆损坏（rc=3221226356/3221225477），二次分片 8/8 仍崩，**工程闭环不宣称根治**。
- **待办（须 CSA 明示，本轮未动）**：① 治理基线重锚（一次动作可同时消掉上述 3 个新增 FAIL，但按铁律「重锚须明示 + calibration 注记」不得自改）；② T59 `NovaSmart` 封版重签（壳公共契约重写后指纹必变）；③ 全链书数 6→7（TARGETS / BOOK_META / COVER_SOURCES / qrc / UI 轮播 / 断言）；④ 画廊 A 档；⑤ 第 7~12 章。
- **边界**：零 commit / push / tag / PyPI / 站点；`pyside-nova` 源码本轮零改动 → 按 §1 例外，`docs/SESSION_HANDOFF.md` 与 `pyside-nova/PROMPT.md` **保持原样不记账**；冻结面 `1.16.0`/157/`c08fac3babdcf539` 零漂移。

## 15:xx · T59 封版 + 治理基线重锚 + 全链 6→7 + 画廊 A 档 + 书稿第 7~12 章（CSA「接受你的建议，后面一气呵成」· 本轮一气呵成完现）

- **授权与顺序**：CSA 明示接受建议、一气呵成。按依赖微调为**先 T59 封版重签、再重锚治理基线**——反序会把基线锚在旧指纹上、封版后须二次重锚（白做一遍）。
- **T59 封版（NovaSmart 卓越智慧工厂 · 认知底座舞台壳）**：
  - 全库口径扫描 → 双 README（EN/ZH）「industrial HMI」描述改为认知底座（含 T59 同版封版重签注记）、`knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md` 旧定位句校准、`catalog.py` P12 行业枚举移除（**P11 Kiosk 的三角色/联锁/断连是它自己的契约，零改动**）、`stages.py:2419` 属 P10 `aireport` 样板不动。
  - **J 组机检**：`nova-forge/tests/test_shell_incubation.py` 新增 6 项「零具体 HMI 语义」判红；用**精确判据**（只扫剥掉 `//` 注释后的本体代码，因文件头本就是否定式声明）+ 正向锁。15 → **21 passed / 52 subtests**。
  - **生成器链重跑**：`gen_api_freeze.py` → `gen_component_list.py` → `gen_apidocs.py`；**新指纹 `d7a35b44aabff803`**（`1.16.0`/157 同版未发布封版重签、不跳版本；旧 `c08fac3babdcf539` 转史料零回改）。`docs/components/NovaSmart.md` 与 `docs/ai/api/NovaSmart.json` 自动翻转为「愿景区 + 全局视界带 + 能力域导航 + 主舞台 + 证据带 + 基座带 + 人在回路闸门」；双 README 指纹同步。
- **治理基线重锚（CSA 明示授权）**：`parity/governance_rules.json` 的 `frozen_anchors` 由 `1.14.0/155/35c0bf7d49e5929a` 重锚到 `1.16.0/157/d7a35b44aabff803`；`ratchet_policy.baseline_body` 切到**新建** `parity/archive/governance-baseline-t59.json`（旧归档一律零回改）；写 `calibration_note = T59-sealed-recalibration`（`authorized_by` / `supersedes` / `reason` / `items` / `not_relaxed`），旧 T49-F1 注记移入 `calibration_note_history` 保留为史料。`gen_governance_baseline.py --apply` → `--check` 五重 PASS；棘轮 **77/80 → 80/80**；`test_t45_members` / `test_t46_belonging` / `test_governance_baseline` **28 passed**。**边界：未改 monotone 方向、未删指标、未放宽容差**——是重锚让账实一致，不是擦红线凑绿。
- **全链书数 6→7（T52 同规格）**：`scripts/wordcount.py`（TARGETS / `--target` choices / 七书文案 + 保守下界 30,000）→ `reports/wordcount.json --write`（**七书合计 1,188,548**）· `bridge.py`（BOOK_META / COVER_SOURCES / COVER_PROGRAMMATIC / 两处硬编码元组 / 文案）· `resources_rc.qrc` 登记 + `pyside6-rcc` 重编译（7/7 可读）· `CommandPage.qml` **补第 7 个 `NovaCarouselSlide`** + 选书说明 · `verify_studio.py` 全链断言 6→7（qrc / carousel count / covers / src / origin / asset / 卷首目录 / 全尺寸封皮映射）· `README_zh.md` 门禁注释。
  - **单一权威源收口**：书内 `tools/make_cover.py` 改为只产 1536×2048 全尺寸母版；480×640 qrc 缩略统一由 `src/nova_book/studio/make_covers.py` 派生（七本同规格）。消除双源产出同一文件导致的字节不一致（187,218 B vs 188,489 B）；ch01 / 全书纲领 / README 表述同步。
  - 补漏：`nova-forge/src/nova_forge/cli.py:174` 的 `-k` 帮助原仅列 10 类 → 补齐 12 类（含 `kiosk` / `smart`），`-k kiosk --dry-run` 实证通过。
- **画廊 A 档（真机落地）**：新建 `books/book20261201_01/tools/gen_gallery.py`，`QQuickView` + offscreen + `QQuickWindow.grabWindow()` 出 **5 组件 × 明暗 2 态 = 10 张 640×360 PNG**（`nova-book/images/gallery/`）。**两次真实失败全记录**：① 模板多一个 `}` → QML Syntax error；② 4 处臆造属性名（`outline` / `label` / `caption` / `checked` 只读）→ 真机报错，改从 `api/nova-api-1.16.0.json` 读真实 props 并换 `NovaToggle` → `NovaLinearProgress`。`build.py` 新增 `_for_anthology()` 路径改写（单篇 `../../../images/` ↔ 合订本 `../images/`），修掉合订本裂图。
- **书稿第 7~12 章（六卷十二章全完）**：ch07 21→23 组合根 / ch08 prescript 孵化器 / ch09 组件 Usage 画廊 / ch10 从截图到可跑 / ch11 门禁坑位与诚实边界 / ch12 三十分钟上手。**章节合计 29,146 汉字 · 合订本 35,020 汉字**；`--target all` 七书达标 **PASS / EXIT=0**。
- **门禁实跑（如实）**：`check_all.py --tier static` **3/3 PASS · EXIT=0** · 棘轮 **80/80** · `build.py --check` 幂等 **14/14** · `wordcount.py --check` 零漂移 / `--target all` EXIT=0 · **PASS 工作室自检全绿 · Qt 坏消息 0** · `nova-forge` prescript + shell **36 passed / 81 subtests** · ruff **本轮新增/改动文件全净**（`wordcount.py` 的 `UP009` 为存量，`coding` 行零改动，挂账不修）。
- **分片复验（如实，禁虚报）**：26 文件 **18 PASS / 6 FAIL / 2 CRASH**，工具自报**退出码 1**。重锚消掉 3 个新增 FAIL（t45/t46/governance）；6 个 FAIL 全为**存量硬编码历史锚**（`test_api_freeze` 锚 `1.11.0`，把 `NovaSplitter`/`NovaSmart` 都报成新增，CSA 已拍板不改凑绿）；2 CRASH 为坑位 49 硬边界。`test_t49_new_components` 本轮由 PASS → FAIL 属**二次分片 300s 超时**、非代码回归。外层 `echo "REAL_EXIT=$?"` 的 0 是 `tail` 的退出码、不是全绿。
- **边界**：零 commit / push / tag / PyPI / 站点；发布归 CSA。冻结面现行 `1.16.0` / 157 / **`d7a35b44aabff803`**。

## 16:xx · T61 存量硬锚清理专项 + 画廊 B 档（CSA「你完成 1、2；我发布 3」· 完现）

- **授权边界**：①② 由小诺完成、③ 发布归 CSA；小诺零 commit/push/tag/PyPI，改动全在工作树（CSA 发布时须纳入）。
- **① 5 个存量 FAIL 清零**（分片 18 PASS/6 FAIL/2 CRASH → **23 PASS/1 FAIL/2 CRASH**，工具自报退出码仍 1）：新增 `tests/nova_anchor.py` 为测试锚点唯一派生源（版本号/清单名/类型数/指纹/qmldir 导出数从事实源派生、判据强度不降）；`test_api_freeze`/`test_nova_table`/`test_parity_breadth`/`test_parity_matrix` 不再写死 `1.11.0`/`147`/`9966483…`/`1932`/`862`/`53`，改为清单⇄qmldir⇄治理锚三方一致 + 批次⇄汇总守恒 + 视图由生成物重渲染。
- **`test_i18n` 不是锚点陈旧，是真 bug**：`NovaBreadcrumbs.qml` RTL 游标误从块左缘起算（400 宽容器里三条落在 -25/-173/-306），改从块右缘起算后 328/180/47，41 passed，登记 **坑位 87**；私有 `_layout` 实现改动 → 指纹 `d7a35b44aabff803` 零漂移。
- `parity/scope.json` 12 条 P0 证据按磁盘事实重算派生字段（人工审计字段零改动、未重新人工审计，新增 `disk_evidence_recalibrated_at` 注记）；`docs/PARITY_MATRIX.md` 由 `render_view(matrix, scope)` 重渲染修 `view_body=DRIFT`；`parity/matrix.json` **零回改**——其冻结面仍停在 `1.14.0`，前移须 CSA 明示 + calibration + `--force-resign`（生成器守卫拒绝擅自覆写）。
- 余 1 FAIL = `test_t49_new_components.py` 二次分片 300s 超时/存量断言；2 CRASH = `test_a11y`/`test_smoke` 坑位 49 硬边界；**不称全绿**。
- **② 画廊 B 档**：新建 `nova-book/books/book20261201_01/tools/gen_gallery_full.py`，四条机检规则（只取 kind=component、17 单例跳过；PREFERRED 白名单+字母序≤3 props；按声明类型给值、真机报错精确剔除肇事属性后重试；标题带以下墨量<0.2% 判空不入廊）。产物 `nova-book/images/gallery/b/` **130 类型 × 明暗 2 态 = 260 张 640×360 真机图** + `index.json` + `gallery_b_plan.json`；未入廊 10（6 空白子项 + 4 Handle 不可独立实例化）、剔属性 3 个，**130 不冒充 157**；拆 18 独立子进程避坑位 49、零崩溃片，`--check` PASS（齐备 + 无残留）。ch09 9.7 改写「B 档：把规则写进生成器」，书稿重建 14/14 幂等。
- **门禁**：静态 3/3 PASS·EXIT=0 · 棘轮 80/80 · `check_parity_ops` PASS · `gen_parity_matrix --check` PASS · `build.py --check` 14/14 · `wordcount --check` 零漂移 / `--target all` PASS · 工作室自检 PASS（Qt 坏消息 0）· 新增/改动 py ruff 全净。
- **字数新锚**：第七部 source_total **35,267** / 合订本 **35,532**；七书合计 **1,201,838**（旧 `1,188,548` 转史料不回改）。
- **待明示**：矩阵冻结面前移到 1.16.0 · P0 证据计数已机器重算但未重新人工审计（建议复核 8 条）· 画廊 C 档 · 发布归 CSA。

- **18:xx · T62 PDF 出书一气呵成（CSA 17:06 / 17:34 / 17:42 三条递进指令收敛）**：先「修正输出书名.PDF」→ 再「合订本已存在则跳过」→ 定调「取消使用 `scripts/build_book.py`，把渲染 PDF 加入 `build.py`，一气呵成」。据此 `nova-book/scripts/build_book.py` **回退到 HEAD 原样**（取消使用、本轮零改动，B023 存量回归史料）；第七部 `books/book20261201_01/tools/build.py` 新增 `--pdf`：`pdf_stem()` 书名与 `studio/bridge.py::BOOK_META` 双源互锁 + 非法字符清洗，`render_pdf()` 直接吃本渲染器刚落盘的合订本（唯一权威源，零二次合并），临时目录派生 PDF 专用副本只把 `../images/`→`images/`、封面 tex 用绝对路径、退出即清（零残影），pandoc+xelatex 出 `articles/PySide-Nova——QML 世界的新星.pdf`（2,252,361 B · 14 张内嵌图 · 纯书名无书号无版本号）。`--check` 实测 0.18s、零 pandoc 零 LaTeX，只读门禁零回归。README 功能自述同步。真机一气呵成：14 份产物 + 合订本校验回 **35,532 汉字法源口径**（此前被 `build_book.py` 覆盖成 35,267，致 `wordcount --check` / `build.py --check` 双红，本轮一并校准）。门禁：`build.py --check` 14/14 幂等 · `wordcount --check` 零漂移 · `--target all` EXIT=0 · ruff 全净 · 工作室自检 PASS（Qt 坏消息 0）。零 commit/push/tag/PyPI，改动全在工作树等 CSA 发布。
- **边界与待明示**：`build.py --check` 保持原有签名与只读语义（新增 `--pdf` 为可选项）；`scripts/build_book.py` 仍被工作台 `COMMAND_GATES` 的 `buildbook` 门禁（`--fast --no-docx`）引用，CSA「取消使用」若指彻底下线该脚本，须明示是否连工作台门禁一起迁移；`articles/` 下 3 个未跟踪 PDF（`PySide-Nova——QML 世界的新星.pdf` 新产物 / `QML世界的新星.pdf` 16:04 人工旧产物 / `book20261201_01_v1.0.pdf` 17:02 旧构建）是否清理须 CSA 定夺，本轮零删除。
