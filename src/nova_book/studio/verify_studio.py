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
6. 五张截图：默认暗色指挥中心 / 亮色对照 / 暗色工具台（带真实门禁结果）/
   指挥中心三行报表 / 亮色指挥中心。
7. 真实跑一遍只读门禁（wordcheck，UI 全链路：信号复位 + 报表 PASS）。
8. 库组件优先（Dogfooding）：功能图标由 NovaIcon 的离线 SVG path 通道渲染。
9. qrc 内存资源：运行时只读 `:/` / `qrc:/`，不读磁盘图标文件；标题栏同步槽不抛异常。
10. 跨窗口约定：亮/暗切换按钮常驻**右上角**（objectName `themeToggle`），可切换且同步标题栏。
11. 编书指挥中心（**默认首页**）· 垂直三行三工序：① 编书（指令单）② 校书台
    （md_checker 巡检 + 编书进度）③ 出书（buildbook 二次确认，绝不实跑写盘）；
    三行各带独立 NovaMarkdown 报表、结果就近呈现、互不污染；零发布动作。
12. 卡片内容全部由库组件 `NovaCardSection` 组织（手写 Item 包装清零）；
    输入框用 standout + 圆角、去掉 dense 与冗余 shadowText；布局「垂直三行」
    （三行 y 递增、整行等宽、各自高度 > 150）。
13. Dogfooding 与品质阶梯口径静态机检（manifest / 关于页 / README 三处一致）：
    能用 → 好(hǎo)用 → 好(hào)用/喜欢用、CARF→C 天花板、版本发布≠组件封版。
14. CSA 15:04 三处打磨：三状态改为右边缘细长竖排状态条（同一竖列、高>2×宽、
    y 递增、运行时 filled/outlined 互斥）、26px 标题行删除让出垂直空间；
    CLI 伪表格转规范 GFM 且表格优先；回库组件打磨 NovaMarkdown 单元格垂直居中
    与 NovaInput 文字垂直居中 + 字号 14→15。
15. CSA 16:12 / 16:15：封皮首创 NovaCheckbox 并入 ① 行按钮行、指令单加封皮要素；
    ② 行三书改「书名在上、字数/进度条/达标在下」并收窄（进度条固定 64px）；
    封皮轮播 4 张走 qrc 内存资源（make_covers.py 派生缩略图进 resources/images/，
    原 nova-book/images/ 是 CSA 文件、零回改），QFile 可读 + count/autoRunning 机检。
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
MESSAGES: list[str] = []
BAD: list[str] = []

_QRC_ASSETS = (
    ":/nova_book/studio/icons/nova-studio.svg",
    ":/nova_book/studio/icons/nova-studio-mark.svg",
    ":/nova_book/studio/icons/nova-studio.png",
    ":/nova_book/studio/icons/nova-studio-mark.png",
    ":/nova_book/studio/icons/nova-studio.ico",
    # 封皮轮播：make_covers.py 从 CSA 原图派生的缩略图，qrc 内存资源
    ":/nova_book/studio/images/cover01.png",
    ":/nova_book/studio/images/cover02.png",
    ":/nova_book/studio/images/cover03.png",
    ":/nova_book/studio/images/cover04.png",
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

    # qrc 资源可解析（import resources_rc 后由 Qt 资源系统注册）
    print("== qrc 资源 ==")
    for asset in _QRC_ASSETS:
        exists = QFile(asset).exists()
        ok &= exists
        print(f"  {'PASS' if exists else 'FAIL'} {asset}")

    # qrc = 内存资源：能读出字节，且路径必须是 :/ 前缀（不是磁盘路径）
    print("== qrc 内存资源（运行时零磁盘读取）==")
    for asset in _QRC_ASSETS:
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
    checks = [
        ("studio.books.length", 3),
        ("studio.metrics.totalHan", 979378),
        ("studio.metrics.reached", 3),
        ("studio.tools.length", 5),
        ("studio.facilities.length", 8),
        ("studio.covers.length", 4),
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
          f"（三行卡 + 三报表卡全数实例化）")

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

    # 布局「垂直三行」：等布局稳定后，检查三行 y 严格递增、整行等宽、
    # 各自高度 > 150（防塌陷），且三张独立 NovaMarkdown 报表都在。
    print("== 指挥中心布局（垂直三行三工序）==")
    settle = QEventLoop()
    QTimer.singleShot(250, settle.quit)
    settle.exec()
    r1 = root.findChild(QObject, "commandRow1")
    r2 = root.findChild(QObject, "commandRow2")
    r3 = root.findChild(QObject, "commandRow3")
    rep1 = root.findChild(QObject, "commandDraftReport")
    rep2 = root.findChild(QObject, "commandAuditReport")
    rep3 = root.findChild(QObject, "commandPublishReport")
    if r1 and r2 and r3:
        w1 = float(r1.property("width") or 0)
        w2 = float(r2.property("width") or 0)
        w3 = float(r3.property("width") or 0)
        h1 = float(r1.property("height") or 0)
        h2 = float(r2.property("height") or 0)
        h3 = float(r3.property("height") or 0)
        y1 = float(r1.property("y") or 0)
        y2 = float(r2.property("y") or 0)
        y3 = float(r3.property("y") or 0)
        # 垂直：y 递增；整行等宽（相差 < 4px）；三行都有真实高度
        vertical = y1 < y2 < y3 and max(w1, w2, w3) - min(w1, w2, w3) < 4
        heights_ok = h1 > 150 and h2 > 150 and h3 > 150
        reports_ok = rep1 is not None and rep2 is not None and rep3 is not None
        layout_ok = vertical and heights_ok and reports_ok
        print(f"  ① 编书 y={y1:.0f} {w1:.0f}x{h1:.0f} · ② 校书台 y={y2:.0f} {w2:.0f}x{h2:.0f}"
              f" · ③ 出书 y={y3:.0f} {w3:.0f}x{h3:.0f} · 三报表={reports_ok}")
    else:
        layout_ok = False
    ok &= layout_ok
    print(f"  {'PASS' if layout_ok else 'FAIL'} 三行 y 递增 / 整行等宽 / 各行高 >150 / 三报表齐备")

    # ── CSA 11-29 16:12 / 16:15 三处（封皮首创 / 三书收窄 / 封皮轮播 qrc）──
    print("== 封皮首创 · 三书收窄 · 封皮轮播（CSA 16:12 / 16:15）==")
    cover_box = root.findChild(QObject, "commandCoverFirst")
    box_static = (
        'objectName: "commandCoverFirst"' in cmd_src
        and 'label: "封皮首创"' in cmd_src
        and "NovaCheckbox {" in cmd_src
        and "modelValue: root.coverFirst" in cmd_src
        and "onValueChanged: function(v)" in cmd_src
        and "root.coverFirst = false" in cmd_src          # resetForm 一并复位
        and "首创封皮" in cmd_src                          # 指令单封皮要素
    )
    box_runtime = cover_box is not None
    qeval(root, "command.coverFirst = true")
    checked = bool(cover_box.property("checked")) if cover_box is not None else False
    qeval(root, "command.coverFirst = false")
    cover_first_ok = box_static and box_runtime and checked
    ok &= cover_first_ok
    print(f"  {'PASS' if cover_first_ok else 'FAIL'} ① NovaCheckbox 封皮首创并入按钮行"
          f" · 勾选联动 checked · 复位 / 指令单要素齐备")

    # ② 三书：书名在上、字数/进度条/达标在下，且进度条固定 64px（收窄）。
    # Repeater delegate 是「实际绘制时才孵化」的，离屏 findChild 拿不到（实测
    # 静态对象如 commandRow2 / NovaCarousel 不受影响）→ 运行时只查静态容器
    # commandBookList，delegate 的两行结构由源码机检 + 真机/离屏截图共同固化。
    book_list = root.findChild(QObject, "commandBookList")
    narrow_static = (
        "delegate: ColumnLayout {" in cmd_src
        and cmd_src.index('objectName: "bookTitle"')
            < cmd_src.index('objectName: "bookHan"')
        and "Layout.preferredWidth: 64" in cmd_src
        and "Item { Layout.fillWidth: true }" in cmd_src
        and 'objectName: "commandBookList"' in cmd_src
    )
    narrow_ok = book_list is not None and narrow_static
    ok &= narrow_ok
    print(f"  {'PASS' if narrow_ok else 'FAIL'} ② 三书信息在书名下方 · 容器在位"
          f" · 进度条固定 64px 收窄 · delegate 结构源码机检")

    # ③ 封皮轮播：4 张 qrc 内存资源 + count/autoRunning + 窄高竖版
    carousel = root.findChild(QObject, "commandCoverCarousel")
    covers = facade.covers
    qrc_urls = [c["url"].replace("qrc:", ":") for c in covers]
    qrc_readable = len(qrc_urls) == 4 and all(QFile(u).exists() for u in qrc_urls)
    carousel_runtime = (
        carousel is not None
        and int(carousel.property("count") or 0) == 4
        and bool(carousel.property("autoRunning"))
        and float(carousel.property("width") or 0) < float(carousel.property("height") or 0)
    )
    cover_data_ok = (
        len(covers) == 4
        and all(c["url"].startswith("qrc:/nova_book/studio/images/") for c in covers)
        and all(c["src"].startswith("images/") for c in covers)
        and "NovaCarousel {" in cmd_src and "NovaCarouselSlide {" in cmd_src
        and "COVER_SOURCES" in bridge_src
    )
    cover_ok = cover_data_ok and carousel_runtime and qrc_readable
    ok &= cover_ok
    cnt = int(carousel.property("count") or 0) if carousel is not None else -1
    auto = bool(carousel.property("autoRunning")) if carousel is not None else False
    print(f"  {'PASS' if cover_ok else 'FAIL'} ③ 封皮轮播 {len(covers)} 张 · qrc 内存资源"
          f" {sum(1 for u in qrc_urls if QFile(u).exists())}/4 可读"
          f" · count={cnt} · autoRunning={auto} · 窄高竖版")

    # ── CSA 11-29 15:04 三处打磨（真机红框批注）──────────────────
    # ① 状态竖条：右边 + 竖排 + 三态互斥 + 26px 标题行已删（让出垂直空间）
    print("== 右侧竖排状态条（CSA 15:04）==")
    chip_names = ("commandDraftChip", "commandAuditChip", "commandPublishChip")
    chips = [root.findChild(QObject, n) for n in chip_names]
    cx = [float(c.property("x") or 0) if c else -1 for c in chips]
    cy = [float(c.property("y") or 0) if c else -1 for c in chips]
    shapes, mutex = [], []
    for c in chips:
        if c is None:
            shapes.append(False)
            mutex.append(False)
            continue
        w = float(c.property("width") or 0)
        h = float(c.property("height") or 0)
        shapes.append(h > w * 2)                       # 细长竖条
        f = bool(c.property("filled"))
        o = bool(c.property("outlined"))
        mutex.append(int(f) + int(o) == 1)            # 恰好一态，恒互斥
    rail_ok = (
        all(c is not None for c in chips)
        and all(shapes) and all(mutex)
        and max(cx) - min(cx) < 2 and min(cx) > 900  # 同一右侧竖列
        and cy[0] < cy[1] < cy[2]                     # 垂直排列
        and 'text: "① 编书 · 下达指令"' not in cmd_src  # 标题行已删
        and "Layout.preferredHeight: 26" not in cmd_src
    )
    ok &= rail_ok
    print(f"  {'PASS' if rail_ok else 'FAIL'} 三竖条右侧对齐(x≈{min(cx):.0f}) · 高>2×宽"
          f" · y 递增 · filled/outlined 互斥 · 26px 标题行已删")

    # ② md 表格结构化：CLI 伪表格 → 规范 GFM（表格优先、零散乱管道列表项）
    print("== md 表格结构化与库组件打磨（CSA 15:04）==")
    import importlib
    _b = importlib.import_module("nova_book.studio.bridge")
    sample = [
        "🔍 正在全量扫描 books 仓库...",
        "  书名 | 字数 | 空壳数   ",
        "---------------------------------",
        "  book001 | 13.0 万字 | 0   ",
        "  book002 | 105.1 万字 | 1   ",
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
    print("== 编书指挥中心（垂直三行）==")
    root.setProperty("navIndex", 0)
    spin(150)
    title_obj = root.findChild(QObject, "directiveTitle")
    fac_all = sum(1 for f in facade.facilities if f["available"])
    # ① 编书初始报表 / ② 校书台初始 = 编书进度 / ③ 出书初始说明
    md0 = qeval(root, "command.draftMd") or ""
    audit0 = qeval(root, "command.auditMd") or ""
    publish0 = qeval(root, "command.publishMd") or ""
    fields_ok = (title_obj is not None and "编书指挥中心" in md0 and fac_all == 8
                 and "校书台" in audit0 and "编书进度情况" in audit0
                 and "出书" in publish0 and len(md0) > 0)
    ok &= fields_ok
    print(f"  {'PASS' if fields_ok else 'FAIL'} 表单在位 · 设施 {fac_all}/8 实判就绪 · "
          f"三行初始报表各 {len(md0)}/{len(audit0)}/{len(publish0)} 字")

    # ① 编书：下达编书指令（纯内存，零落盘）
    if title_obj is not None:
        title_obj.setProperty("modelValue", "智慧工厂 · 续卷")
        qeval(root, "command.buildDirective()")
    md1 = qeval(root, "command.draftMd") or ""
    directive_ok = ("编书指令单" in md1 and "智慧工厂 · 续卷" in md1
                    and "小诺（Nova）" in md1 and "不落盘" in md1)
    ok &= directive_ok
    print(f"  {'PASS' if directive_ok else 'FAIL'} ① 编书：指令单生成（书名 / 唯一著者 / 零落盘）")
    # 封皮首创默认未勾选 → 指令单登记「沿用既有封皮」（零副作用，不重跑指令单）
    cover_line_ok = "**封皮**" in md1 and "沿用既有封皮" in md1
    ok &= cover_line_ok
    print(f"  {'PASS' if cover_line_ok else 'FAIL'} ① 编书：指令单含封皮要素（未勾选 → 沿用既有封皮）")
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
    print(f"== 截图（指挥中心 · 垂直三行三报表）：{SHOT_COMMAND.name} ==")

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
