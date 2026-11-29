# 小诺工作室 · Nova Studio

> 小诺（Nova）AI 出版社的桌面操作台。**著者唯一署名：小诺（Nova）**；编委 / 发布：CSA。
> 把散落在 CLI 里的能力聚合成「看得见、点得动、零编造」的 GUI。

## 1. 包布局（src layout）

```
nova-book/
  src/nova_book/
    __init__.py
    main.py
    studio/                     ← 工作室包（本目录）
      __init__.py
      main.py                   启动入口 / StudioFacade / 应用图标
      bridge.py                 纯 Python 数据桥（唯一事实源）
      verify_studio.py          离屏自检 + 五张截图
      make_icons.py             徽标 PNG / ICO 生成器
      make_covers.py            封皮缩略图派生器（images/ → resources/images/）
      resources_rc.py           pyside6-rcc 编译产物（qrc，禁手改）
      qml/
        qmldir                  StudioTheme 单例声明
        StudioTheme.qml         工作室专属暗色（唯一法源）
        Main.qml                主窗口（六区一桥）
        OverviewPage.qml  ShelfPage.qml  ToolbenchPage.qml
        LedgerPage.qml    AboutPage.qml  CommandPage.qml
    resources/
      icons/                    徽标矢量源 + 派生 PNG / ICO
      images/                   封皮轮播缩略图（make_covers.py 派生，ASCII 名）
      resources_rc.qrc          Qt 资源清单（含 4 张封皮）
  scripts/                      ← CLI 工具链，**保留在仓库根**（见下方目录边界）
```

迁移口径：`nova-book/studio/` → `nova-book/src/nova_book/studio/`。入口用 `__package__`
双模式导入（坑位 66：无 `__main__.py`、禁 `try/except` 吞导入错），包模式与脚本模式都能跑。

### 目录边界（约定 · 11-29 定）

**`scripts/` 不移入 `src/nova_book/`。** src 布局针对的是「可导入的运行时包」，
不是「工具脚本」：

| | 归属 | 理由 |
| --- | --- | --- |
| `studio/` | `src/nova_book/studio/` | 应用包：有 `__init__.py`、console script 入口、QML / qrc 随包分发 |
| `scripts/` | 仓库根 `scripts/` | CLI 工具链：以 `python scripts/xxx.py` 直接调用，不是可导入模块；setuptools `packages.find where=["src"]` 也不该把构建脚本打进发行包 |

硬证据（磁盘事实）：全仓 60+ 处引用 `scripts/`，含三语 `README*`、
`PUBLISHER.md`、`docs/PUBLISH.md`、`docs/AI_PUBLISHER_ROADMAP.md`、`bridge.py::SCRIPTS_DIR`
与 5 个门禁脚本路径，以及 **book002 正文、book003 附录 F、两部合订本里已封版的命令行**。
这些是已封版史料，铁律「史料不回改」——物理迁移必然造成账实不符。

结论：**studio 迁入 src、scripts 留根，两者不矛盾**。若将来确需统一，须另立专项
逐处校准史料与门禁，不在本次范围。

## 2. 运行

```bash
cd nova-book
set PYTHONPATH=src                      # Windows；POSIX 用 export PYTHONPATH=src
python -m nova_book.studio.main         # 启动工作室（默认暗色）
python -m nova_book.studio.main --verify      # 离屏自检 + 五张截图
python -m nova_book.studio.main --dump-data   # 只打印注入 QML 的数据快照
nova-studio                             # 安装后的 console script（见 pyproject.toml）
```

亦可直接 `python src/nova_book/studio/main.py`（脚本模式，自动探测 pyside-nova 的 src）。

## 3. 专属暗色（默认）

- `qml/StudioTheme.qml` 是**工作室专属暗色的唯一法源**：深墨蓝表面层级
  （`bg #0A0E16` / `sidebar #10151F` / `topbar #121826` / `footer #0E1320`）
  + 品牌青 `#4FC3F7`（品牌青 201° 的暗色态）+ 星芒靛紫。
- 分工：`NovaTheme` 管库组件与设计令牌（几何 / 字阶 / 语义色 / AA 兜底），
  `StudioTheme` 只管工作室框架层表面与品牌；**不复制、不劫持库组件色**。
- `Main.qml` 的 `Component.onCompleted` 里 `NovaTheme.setDark(true)` +
  `StudioTheme.setDark(true)`，启动即暗色；**右上角主题按钮** `toggleTheme()` 同步切换两者，
  亮色仅作对照。自检断言 `NovaTheme.isDark / StudioTheme.isDark` 默认均为 `true`。

### 跨窗口约定：亮/暗切换按钮常驻右上角（11-29 拍板）

**以后每个窗口都有此按钮，并且都放在右上角。** 这是工作室的布局约定，不是一次性改动：

- 位置：窗口顶栏 `RowLayout` 的**最右端**（当前在「三书…」「达标…」两个胶囊之后），
  与 `NovaIcon` 星芒图标成对出现；`objectName` 为 `themeToggle` / `themeToggleIcon`。
- 侧栏左下角**不再放**该按钮，只保留 `主题 · 右上角` 指针文字，避免两处重复入口。
- 自检机检：`themeToggle` 全局唯一实例、父级为顶栏（宽 > 600）、`x` 落在顶栏右半区，
  且点击后 `亮色 ↔ 暗色` 文案与 `NovaTheme.isDark` 同步翻转（随后复原默认暗色）。
- 主题切换统一走 `win.toggleTheme()` → `NovaTheme` + `StudioTheme` + `studio.setDark(bool)`
  三处同源，系统标题栏一并同步（坑位 86）。新开窗口复制这一组即可，不要再另立入口。
- **系统标题栏同步（坑位 86）**：QML 只能改客户区，Windows 原生标题栏由 DWM 绘制。
  `main.py::set_titlebar_dark()` 用 `DwmSetWindowAttribute(DWMWA_USE_IMMERSIVE_DARK_MODE)`
  在启动即置暗；`StudioFacade.setDark(bool)` 是 QML `toggleTheme()` 的统一同步入口，
  切亮色时还原。非 Windows / 离屏平台静默跳过，自检断言不抛异常。

### Dogfooding · 用自己的组件（11-29 CSA 定名）

**是的，业界就叫 Dogfooding（"吃自己的狗粮" / Eating your own dog food）**：自家做的东西
自家先用，在真实使用场景里验收、暴露问题、反哺打磨，而不是只在演示里摆着看。
这就是咱们此前「库组件优先 / 自己先用」那条约定的正式名字，`bridge.py::press_manifest()`
与「关于」页同源登记。工作室是这套约定的第一个用户。

工作室自己就是这套约定的第一个应用：基础控件零手搓，全部取 pyside-nova——
`NovaCard` / `NovaCardSection` / `NovaMarkdown` / `NovaChip` / `NovaBtn` /
`NovaScrollArea` / `NovaScreen` / `NovaTheme` / **`NovaIcon`** / **`NovaField`** /
**`NovaInput`** / **`NovaCheckbox`** / **`NovaCarousel` + `NovaCarouselSlide`**。
指挥中心的整张表单就是 `NovaField + NovaInput` 组合，没有手搓一个输入框；
三行报表全部走 `NovaMarkdown`；「封皮首创」勾选框走 `NovaCheckbox`、
封皮图片轮播走 `NovaCarousel`（CSA 16:12 新增，见 §5.1）。

### 组件品质阶梯 · CARF → C 天花板（11-29 CSA 定调）

> **每个组件都没有封版，常驻打磨期。** 品质一路爬到 **C 天花板**：

| 阶 | 读音 | 含义 | 检验 |
| --- | --- | --- | --- |
| ① 能用 | — | 功能成立、契约可解析 | 静态门禁 / API 冻结面零漂移 |
| ② 好用 | **hǎo**（三声） | 顺手、不别扭、布局不塌陷 | 真机截图 / 六维观感与友好度 |
| ③ 好用 / 喜欢用 | **hào**（四声） | 愿意用、乐于用、有质感 | CSA 真机「真漂亮」验收 |

- **CARF → C 天花板**：构想(C) · 实现(A) · 打磨(R) · 封版(F) 里，组件**不进 F**，
  打磨发现问题就回到 C 重新校准标准，一轮轮把 C（天花板）顶得更高 → 螺旋上升。
- **与「封版」不矛盾（账实校准）**：`v1.11.0` / `v0.6.0` 的 tag 与发布是**发行节奏**
  （版本快照，归 CSA）；这里的「不封版」说的是**组件品质永不宣布完工**。版本可发布、
  组件继续打磨 —— 近几轮回去打磨 `NovaCard` / `NovaCardSection` / `NovaField` 就是实证：
  纯内部实现改动，147 类型公共面零漂移。
- **本轮的阶梯实证**：① 能用＝三行各自跑通门禁；② 好(hǎo)用＝真机截图发现 ① 编书行
  228px 裁掉「要求描述」和按钮 → 按内容把行高提到 294px、去掉逐项 hint、示例并入指令单；
  ③ 好(hào)用＝三行各自就近出 Markdown 报表，开门见山、动线最短。

功能图标（顶栏当前工作区与主题切换、工具台 5 个门禁、指挥中心指令 / 设施 /
8 项设施清单）由 `NovaIcon` 的 **SVG path 通道**渲染：`Main.qml::iconPaths` 是唯一法源
（12 键），`|0 0 24 24` 直出，不经 `mdi:` / CDN、不依赖 `NovaTheme.iconLocalRoot`、
不新增图标文件，离线可用且绕开 `Image` / `MultiEffect` 渲染链（坑位 49）。
工作室徽标是专属品牌资产，仍按坑位 85 用 `Image` 承载 qrc 资源，两者分工不混。

### 回过头打磨库组件（11-29 · 不缘木求鱼）

真机总览四个统计卡片出现「白色圆角块遮住文字左半」的重叠后，先按铁律做运行时诊断，
结论是**组件自身契约问题，不是应用层布局写错**：

- 实测：`NovaCard` 内容槽是 `Column { anchors.fill: parent }`，定位器**不给 children
  传导宽度**；`implicitHeight: body.implicitHeight` 对 `anchors.fill` 的内容恒为 `0`
  （几何探针实测 `w=360 h=0`）。于是每个页面都被迫手写
  `Item { width: card.width; height: card.height }` 双层包装——这正是「缘木求鱼」的证据。
- `NovaCard` 还挂了 `MultiEffect { source: root; shadowEnabled }` 阴影层；Qt 6.12 下
  `MultiEffect` 不可用（坑位 49），且 `source: root` 会把内容层一并纳入离屏纹理，
  是真机偏移色块的最大嫌疑（**离屏无法复现**，属真机渲染路径差异，待真机复验）。
- 已回去打磨 `pyside-nova` 的 `NovaCard.qml`：移除 `MultiEffect` 阴影层，
  `elevation` 改由 1px 描边 + 边框色阶表达；头注释与实现一并校准（账实相符），
  并重跑生成器链 `gen_component_list.py` / `gen_apidocs.py`。
  **API 冻结面零漂移**：`check_api_freeze.py` 通过「147 类型零漂移 · 命名红线 0 违规
  · 清单指纹 `9966483dda5a53c4` 不变」。生成物 `docs/ai/api/Nova.Controls.NovaCard.json`
  等由生成器链同步写入（非手改），AI 包指纹 `e24ab7beaabed1a1 → fc36fcd02fc3fea2`
  属预期变化，史料 `SESSION_HANDOFF.md` 不回改。
- **不擅自改公共契约**：内容槽自动宽度传导若作为公共 API 变更，会动 147 面、需升 minor
  重签（归 CSA）。动态 `Qt.binding` 方案实测在隐藏页出现 `-48` / `0` 异常宽度，
  已回退，不引入未验证机制。
- **CardSection 账实相符（11-29 二轮）**：上一轮 README 声称「按库约定用
  `NovaCardSection` 组织内容」，但磁盘上 7 处卡片**全部**是手写
  `Item { width: card.width; height: card.height }` 双层包装，零处使用 —— 属账实不符。
  本轮探针实测：`NovaCardSection` 内部 `Column` 定位器只有隐式高度，子项
  `anchors.fill` 会拿到 `h=0`（`layA5 h=0`），所以无法直接承载撑满型内容 → **回去打磨
  `NovaCardSection.qml`**，给内部 `column` 补 `height: root.height - pad*2`（纯内部实现，
  不新增公共成员）。打磨后 `layA5 h=150` 撑满正常、静态分区（A3/A4）无回归，
  工作室 7 处手写包装全部替换为 `NovaCardSection`（`CommandPage` 3 +
  `OverviewPage` 2 + `ToolbenchPage` 2），自检机检「静态 7 处 / 手写包装 0 处 /
  运行时实例 ≥3」。
- **输入框打磨（11-29 二轮）**：亮色截图里输入框扁平、灰、三层文字。诊断分两层：
  ① 应用层把 `label` + `shadowText` + `hint` 三重文字叠在一个 `dense` 输入框上 →
  改为 `standout + rounded`、去 `dense`（28px→40px）、去冗余 `shadowText`，
  并排成 2 列网格；② 组件层 `NovaField._border` 错用装饰线 `outline`（亮色 `#E3E5EB`
  约 1.2:1，几乎隐形），改用专门的控件边界 `outlineStrong`（AA 3:1），并给浮动 label
  补 notched outline 缺口。两处均为纯内部实现 / 应用侧用法，**不动公共契约**。

### 卡片分区与输入框（11-29 二轮 · 回去打磨库组件）

| 打磨点 | 文件 | 性质 | 冻结面 |
| --- | --- | --- | --- |
| `column.height` 跟随 root，Section 可撑满 | `pyside-nova/NovaCardSection.qml` | 纯内部实现 | 零漂移 |
| `_border` 由 `outline` 改 `outlineStrong` | `pyside-nova/NovaField.qml` | 纯内部实现 | 零漂移 |
| 浮动 label 缺口（notched outline） | `pyside-nova/NovaField.qml` | 纯内部实现 | 零漂移 |
| 7 处手写包装 → `NovaCardSection` | 工作室 3 个 QML 页 | 应用侧 | — |
| 输入框 `standout + rounded` / 去 dense / 去 shadowText | `CommandPage.qml` | 应用侧 | — |

`check_api_freeze.py` 复跑通过：**147 类型零漂移 · 命名红线 0 违规 ·
清单指纹 `9966483dda5a53c4` 不变**；生成器链 `gen_component_list.py` /
`gen_apidocs.py` 同步重跑（生成物非手改）。

**芯片互斥（应用侧误用，非组件缺陷）**：亮色截图报表 chip 变空心框，实测是工作室把
`NovaChip` 的 `filled` 与 `outlined` 两个互斥开关同时打开 —— `color` 优先级
`outlined > filled`（透明底）而 `_fg` 只看 `filled`（白字），亮色下白字落白底即隐形。
按「不缘木求鱼」不动库，改为两页统一 `setChip(...)` 保证 `filled / outlined` 恒互斥
（垂直三行后 `CommandPage` 的 chip 有三个，`setChip` 泛化为传入 chip 对象），并加自检断言。

**15:04 账实校准**：`CommandPage` 的三个状态标签已改为右边缘**竖排状态条**
（不再是 `NovaChip` 实例，但同样遵守 `filled / outlined` 恒互斥、`setChip(...)` 统一切换）；
`NovaChip` 仍在 ② 行三书「达标 / 未达标」标签与顶栏徽章中使用。两页 `setChip(...)` 的
静态断言不变，新增「三竖条右侧对齐 / 竖长比 / y 递增 / 运行时互斥」四条运行时断言。

**本轮增量账实校准（11-29 垂直三行后）**：上述「静态 7 处 / 手写包装 0 处」是**上一轮
史实**，不回改。本轮垂直三行给三行各加了一张独立 `NovaCard` 报表卡，每张同样用
`NovaCardSection` 组织 → 现行磁盘为**静态 10 处**（`CommandPage` 6 + `OverviewPage` 2
+ `ToolbenchPage` 2）、手写 `Item` 包装仍 0 处、默认首页运行时实例 7 个。自检机检同步
改为「≥7 处 + 手写包装 0」，与账实一致。

## 4. 徽标与应用图标（qrc 资源系统）

**徽标「新星启卷」**：四芒新星（Nova）自翻开的书卷升起，青 → 靛紫渐变，
寓意以新星之光照亮书卷。应用位置：侧栏品牌区、顶栏、总览身份横幅、窗口 / 任务栏图标。

| 文件 | 角色 |
| --- | --- |
| `resources/icons/nova-studio.svg` | 完整徽标矢量源（唯一法源） |
| `resources/icons/nova-studio-mark.svg` | 简化星芒徽记矢量源（应用图标用） |
| `resources/icons/nova-studio.png` | 派生 PNG，QML 侧栏 / 横幅用 |
| `resources/icons/nova-studio-mark.png` | 派生 PNG，QML 顶栏小图用 |
| `resources/icons/nova-studio.ico` | 派生多尺寸 ICO，Windows 应用图标 |
| `resources/resources_rc.qrc` | Qt 资源清单，prefix `/nova_book/studio`（含 4 张封皮） |
| `resources/images/cover01~04.png` | 封皮缩略图，**禁手改**，由 `make_covers.py` 派生 |
| `studio/resources_rc.py` | `pyside6-rcc` 编译产物，**禁手改**，包内**唯一一份** |

引用形式：QML `qrc:/nova_book/studio/icons/...` 与
`qrc:/nova_book/studio/images/...`；Python `:/nova_book/studio/...`。

**`resources_rc.py` 确实用到了，而且就是「内存资源」**：它把 SVG / PNG / ICO 的字节
编进 Python 模块，`main.py` 顶层 `import resources_rc` 触发 `qInitResources()` 注册到
Qt 资源系统。运行时 `QIcon(":/...")`、QML `Image { source: "qrc:/..." }`、
自检 `QFile(":/...").readAll()` 全部从**进程内存的资源段**取字节，
**不再读磁盘 `resources/icons/`**；磁盘图标文件只在「改 SVG → 重派生 → 重编译」时使用。
自检新增「内存读取 9/9（5 图标 + 4 封皮）+ 图标引用均为 `:/` / `qrc:/`、无磁盘路径」两项断言。

**封皮也走 qrc（CSA 16:15 确认）**：封皮原图在 `<nova-book>/images/`，是
**CSA 文件** —— 被 `articles/book002|book003_AllInOne.md` 与
`books/book003/00-卷首/00_封面.md`、`01_扉页.md` 引用，史料明写「卷首、封面、
合订本、images … 一律未触碰」，**不能搬走、零回改**。故由 `make_covers.py`
按 `bridge.py::COVER_SOURCES`（唯一法源）派生 **480×640 缩略图副本**进
`resources/images/`（ASCII 名规避中文路径坑），qrc 登记后运行时只读
`qrc:/nova_book/studio/images/coverNN.png`。展示名取原图 stem，零臆造。

> **体积辨析（实测）**：4 张原图共 11.8MB（1536×2048），`pyside6-rcc` 把字节
> 编进 Python 膨胀 **3.11×** → `resources_rc.py` 会从 401KB 涨到约 **37MB**；
> 缩略图约 1.6MB → 产物 **5.3MB**，而轮播窗口仅约 104×150，零画质损失。
> 磁盘 `nova-book/images/` 只在派生期读一次，运行时零磁盘读取。

重派生（改了 SVG / 封皮原图之后）：

```bash
python -m nova_book.studio.make_icons                      # SVG → PNG / ICO
python -m nova_book.studio.make_covers                     # images/ 原图 → 封皮缩略图
cd src/nova_book/resources && \
  pyside6-rcc resources_rc.qrc -o ../studio/resources_rc.py && \
  rm -f resources_rc_rc.py      # rcc 不带 -o 时的默认命名副产物，清理，包内只留一份
cd ../../.. && python -m nova_book.studio.main --verify     # 验证资源注册
```

`resources/resources_rc_rc.py` 是 rcc 默认命名副产物，与 `studio/resources_rc.py`
哈希曾完全一致（410,208 B 重复），已清理；`pyproject.toml` 的 `package-data`
因此只把一份 rc 打进发行包。

`main.py` 导入 `resources_rc`（模块级 `qInitResources()` 自动注册），
`app.setWindowIcon(QIcon(...))` + Windows `SetCurrentProcessExplicitAppUserModelID`
（`NovaPress.NovaStudio.1`）+ load 后 `root.setIcon(...)`——规避坑位 84
（任务栏图标按 exe + AppUserModelID 缓存）。QML 徽标用 `Image`，应用图标用 `QIcon`，
两者分层不互换（坑位 85 口径）。

## 5. 六个工作区

**指挥中心是主要工作，登堂入室、开门见山 → 导航首位且为默认首页**（11-29 拍板）。
`navItems` 顺序与 `StackLayout` children 顺序严格一致（`currentIndex` 直接映射
`navIndex`，错序会串页），自检断言 `win.navIndex == 0`、`navItems[0].id == "command"`。

| 序 | 区 | 内容 |
| --- | --- | --- |
| **0** | **指挥中心（默认首页）** | 垂直三行三工序：① 编书 ② 校书台 ③ 出书，各行独立 md 报表（见 §5.1） |
| 1 | 总览 | 身份横幅（徽标）+ 指标四宫格 + 三书卡片 |
| 2 | 书架 | 书目表、卷次定位、口径声明 |
| 3 | 工具台 | 5 个真实只读门禁，点击运行、stdout 转 Markdown |
| 4 | 账本 | `wordcount.json` 事实表、字段契约、红线 |
| 5 | 关于 | 著者 / CSA 边界、CARF 六维、主题与徽标说明 |

**数据零编造**：全部来自 `reports/wordcount.json`；工具按钮对应磁盘真实脚本。
**零越权**：只跑 `--check` / `--target` / `--all` 等只读门禁，
commit / push / tag / PyPI / 站点一律不提供入口（归 CSA）。

### 5.1 编书指挥中心（默认首页 · 垂直三行三工序）

**CSA 11-29 14:32 拍板：还是按垂直三行布局。** 上一轮小诺评估三种分割后曾采纳
「上二下一」（C 方案），此处**如实记录被 CSA 改判、史料不回改**：

- 原评估（保留作史实）：A 水平三栏报表被压成 1/3 窄条；B 垂直三行「宽」换「矮」需三处
  滚动；C 上二下一让报表独占整行宽度、长命令不折行。**小诺据此选了 C**。
- **CSA 改判理由（语义优先于纯视觉）**：三行不该按「表单 / 设施 / 报表」这类 UI 部件切，
  而应按**出版工序**切 —— 编书 → 校书（巡书）→ 出书，每道工序各自**就近出 Markdown
  结果**，动线最短、开门见山。故回到垂直三行，并把报表下沉到各行。

三行语义（第 2 行名称由小诺拟定 **「校书台 · 巡架稽核」**，取"校雠 / 巡架"之意：
查书、巡书、稽核质量与进度）：

| 行 | 工序 | 左侧操作 | 右侧结果（各自独立 `NovaMarkdown`） |
| --- | --- | --- | --- |
| **① 编书** | 下达指令 | 5 字段 `NovaField + NovaInput` 表单 + 下达 / 重置 / **封皮首创勾选框** | `draftMd`：编书指令单（含封皮要素） |
| **② 校书台** | 巡架稽核 | 三书进度（**书名在上、三信息在下并收窄**）+ **封皮轮播** + `md_checker --all` 巡检 | `auditMd`：编书进度情况 / 巡检结果 |
| **③ 出书** | 合订成书 | 选书 + 预演 / 二次确认 + 边界说明 | `publishMd`：build_book 构建结果 |

三行各带独立报表与**右侧竖排状态条**，`loadResult` 按 `gateId` 分流
（`facility`→②、`buildbook`→③），**结果互不串页**（自检新增两条报表隔离断言）。

**CSA 11-29 15:04 逐处打磨（真机三处红框批注，如实登记、史料不回改）**：

- **状态条右边竖排、让出垂直空间**：「待下达 / 巡检·PASS / 待构建」原为三行卡片
  右上角的横躺 `NovaChip`，现改为**每行右边缘细长竖条**（宽 30、文字逐字竖排、
  顶部带 `NovaIcon` 工序图标），三条在右侧自然成一竖列。竖条在 root 层按
  `cmdCol + rowN` 坐标定位，**不进三行布局流、不占一行垂直高度**；据此把每行顶部
  26px 标题 RowLayout 整体删除，约 **100px 垂直空间全数还给表单 / 报表**。
  工序名由报表内既有的 Markdown 大标题承重（`# ① 编书` / `# ② 校书台` / `# ③ 出书`），
  图标移入竖条，**信息零丢失**。状态条仍由 `setChip(...)` 统一切换，
  `filled / outlined` 恒互斥（沿用芯片互斥教训，亮色下不隐形）。
- **md 表格对齐**：`md_checker.py --all` 输出是「空格填充 + 竖线 + `-----` 横线」的
  伪表格，旧 `run_gate` 逐行转 `- 列表项`，管道符在比例字体下散列、完全不对齐。
  `bridge.py::_console_to_md` 现识别连续含 `|` 的行块（≥2 行、列数一致、≥2 列）
  转成**规范 GFM 表格**（补 `| --- |` 分隔行、trim 各格、跳过横线行），并**表格优先**
  把进度日志置后，让矮行报表首屏就能看到表头 + 数据行；`NovaMarkdown` 的
  `tableGrid` 因此渲染出带边框、按列对齐的真网格。同时回库组件打磨
  `cellBody`（`anchors.top` → 铺满上下 + `Text.AlignVCenter`），单元格文字垂直居中。
- **输入框「垂直居中，字大些」**：红字批注指向书名框里用户输入的文字贴在框顶。
  根因是 `NovaInput.qml` 的 `TextInput` 只有 `anchors.fill`、未设 `verticalAlignment`
  （默认贴顶），字号仅 14px。回库组件补 `TextInput.AlignVCenter`、字号 `14→15`
  （dense `12→13`），`NovaField` 占位 label / prefix / suffix 同步、浮动 label `11→12`。
  纯内部实现，不新增公共成员，重跑生成器链后 **147 类型零漂移**。

**CSA 11-29 16:12 / 16:15 逐处打磨（真机红框批注 + 追加确认）**：

- **「封皮首创」勾选框**：真机批注在 ① 行按钮行下方画了勾选框 + 红字
  「封皮首创」，要求并入「下达编书指令 / 重置」同一行。用库组件
  `NovaCheckbox`（`modelValue` 绑定 `root.coverFirst`，`onValueChanged` 写回，
  `resetForm()` 一并复位）。勾选后指令单新增**封皮要素**（「首创封皮」/
  「沿用既有封皮」），并联动封皮轮播导航点着色。
- **三书信息移到书名下方并收窄**：② 行原为「书名 + 字数 + 进度条 + 达标」
  横排一行，红框圈住第一本、箭头指向书名列表。改为每本两行 —— 书名在上，
  下排「字数 + 固定 64px 进度条 + 达标 chip」紧凑左对齐（尾部 spacer 顶住、
  **不横铺整列**），三书列整体收窄，腾出横向空间。
- **封皮图片轮播（qrc 内存资源）**：腾出的空间放 `NovaCarousel` + 4 张
  `NovaCarouselSlide`，`autoplay: 4000` / `infinite` / `navigation` / 可滑动；
  窄高竖版容器（约 104×150）让 1536×2048 竖版封面 `PreserveAspectCrop` 裁切最小。
  CSA 16:15 追加确认「images 子目录放 resources/ 下就可以用 qrc」→ 因原目录是
  CSA 禁区（见 §4），改为 `make_covers.py` 派生缩略图进 `resources/images/`，
  运行时只读 `qrc:/`，**零磁盘读取、原图零回改**。

**行高按内容显式分配（1.5 : 1 : 1）**：`ColumnLayout` 用 `cmdCol.unit` /
`rowH` / `rowS` 显式给 `Layout.preferredHeight`，三行之和 + 2 处 spacing 正好等于页面高，
彻底绕开「定位器 / `RowLayout` 的 `implicitHeight` 恒为 0，按隐式高度比例分配时报表吃掉
全部高度、其余行塌成 0」的坑（上一轮实测复现过）。① 编书表单有三行浮动 label 输入框
+ 按钮，机械等分 228px 会裁掉「要求描述」与按钮（真机截图实测），故按 1.5 权重
给到 **294px**；②③ 内容少则 **196px**。三行仍整行等宽（1092px）、y 严格递增；
15:04 删除顶部标题行后，每行内容区又多出 26px + `spacingS`。

**好用层收紧**：逐项 `hint` 各占约 16px，3 行累计把按钮挤出 ① 行 → 去掉 hint，
示例信息并入右侧初始指令单说明；「要求描述」保留多行 `textarea` 但关掉 `autogrow`。
自检机检「5 个 `NovaInput` 零 `hint` / 零 `dense` / 零 `shadowText`」防回归。

三块能力，全部在工作室自己的窗口里完成：

1. **① 编书 / 下达编书指令**：书名（必填）、目标字数（汉字）、著者（默认
   `小诺（Nova）`，唯一署名）、卷 / 篇结构、要求描述 + **封皮首创勾选框**。
   点击生成 Markdown 指令单（含要素、建议命令、**封皮要素**、边界）在**本行右侧**
   呈现。**只发意图、零落盘**：不建书、不改账本、不发布。
2. **② 校书台 / 巡架稽核**：左侧三书进度（书名 + 下方三信息，收窄）+
   **封皮轮播 4 张（qrc 内存资源）** + `bridge.py::FACILITIES`
   8 项逐项 `is_file()` / `is_dir()` 实判，零臆造；初始报表就是**编书进度情况**
   （三书汉字 / 目标 / 达成 / 合订本 / 达标的 GFM 表 + 账本合计）。
   「设施巡检」跑 `md_checker.py --all`（CSA 口头的 `md_check.py`，磁盘实名
   `md_checker.py`），结果**就地替换本行报表**。
3. **③ 出书 / 合订成书**：选 `book001/002/003` → 「合订本构建 · 预演」→
   **二次确认**「确认执行（写生成物）」→ 后台线程跑
   `build_book.py --book <id> --fast --no-docx`，stdout 转 Markdown 在**本行右侧**呈现。
   只写本地合订本生成物，不触 PDF / DOCX，零发布动作；二次确认避免误触写盘。

门禁走 `StudioFacade.runGate(gateId, arg)` 双 Slot 重载，结果经
`QMetaObject.invokeMethod` 排回主线程再 emit。自检已覆盖：三行初始报表、指令单生成、
二次确认预演态、`facility` 门禁 UI 全链路、三行报表隔离（**不实跑 buildbook 写盘**）。

## 6. 门禁

```bash
python -m nova_book.studio.main --verify     # 数据注入 12 项（含 covers 4 张）/ 逐页 6/6 /
                                             # qrc 9 项 + 内存读取 9/9 + 引用静态断言 /
                                             # NovaIcon 法源 12 键 + 标题栏同步槽 /
                                             # 主题按钮右上角（唯一 + 可切换）/
                                             # NovaCardSection 10 处 / 手写包装 0 /
                                             # 输入框 5 个 standout+rounded（零 hint）/
                                             # 芯片互斥 / Dogfooding 品质阶梯口径五要素 /
                                             # 垂直三行布局（y 递增 / 等宽 / 各行 >150 /
                                             #   三报表齐备）/
                                             # 右侧三竖条（对齐 / 竖长比 / y 递增 / 互斥）/
                                             # 26px 标题行已删 / 伪表格→规范 GFM 表格优先 /
                                             # NovaMarkdown 单元格 + NovaInput 文字垂直居中 /
                                             # 封皮首创勾选框联动 / 三书收窄 / 封皮轮播
                                             #   （covers 4 张 qrc 可读 · count=4 · autoRunning）/
                                             # 指挥中心三行初始报表 / 指令单（含封皮要素）/
                                             # 二次确认 / ① ② 报表隔离 / 门禁 UI 全链路 /
                                             # Qt 坏消息 0
python -m nova_book.studio.main --dump-data  # 数据快照（含 covers / facilities / 品质信条）
qmllint -I <pyside-nova>/src/pyside_nova/qml  qml/*.qml   # 零 Error
```

自检产出**五张** 1360×860 截图：`studio_dark.png`（默认暗色 · 垂直三行首页）、
`studio_light.png`（亮色对照）、`studio_toolbench.png`（暗色工具台 + 真实门禁结果）、
`studio_command.png`（指挥中心 · 三行三报表 + 右侧竖排状态条 + 真 GFM 表格
+ 封皮首创勾选框 + 封皮轮播）、
`studio_command_light.png`（亮色指挥中心 · 对照输入框描边 / 竖条实心底 / 表格网格
/ 封皮图片与勾选框）。

## 7. 已知挂起项与待复验

- **工具台标题区重叠（真机红框）**：按 CSA 11-29 决定**挂起**，本次未触碰，
  保持原样。如需解冻，请 CSA 明示。
- **总览统计卡片真机白色遮挡**：11-29 13:19 用户再次反馈「依然有重叠」。
  本次按「不缘木求鱼」回到 pyside-nova 打磨了 `NovaCard`（移除 Qt 6.12 不可用的
  `MultiEffect` 阴影层，见 §3），**离屏截图四个卡片完整无遮挡、Qt 坏消息 0**，
  但离屏渲染路径无法复现真机现象，需**重启工作室真机复验**。
  若复验仍存在，再按真机渲染路径（DPI / 圆角裁剪 / GPU 纹理）另立专项，
  不在应用层继续加补丁。
- **`PUBLISHER.md` 书目表旧口径**（book002 `825,404`、book003「著述中」）
  与账本 `825,412` / `100,108` 已封版不符；章程第八条状态变更须 CSA 拍板，未动。
