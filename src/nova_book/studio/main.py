# src/nova_book/studio/main.py
"""小诺工作室（Nova Studio）启动入口 —— 小诺（Nova）AI 出版社的桌面操作台。

运行::

    python -m nova_book.studio.main                 # 包模式（PYTHONPATH=src）
    python src/nova_book/studio/main.py             # 脚本模式
    nova-studio                                     # 安装后的 console script
    python -m nova_book.studio.main --verify        # 离屏自检 + 三张截图
    python -m nova_book.studio.main --dump-data     # 只打印注入 QML 的数据快照

架构：纯 Python 数据桥（bridge.py）+ QML 视图（qml/Main.qml）+ qrc 资源
（resources_rc.py，由 pyside6-rcc 从 resources/resources_rc.qrc 编译，禁手改）。
数据零编造：书目 / 字数 / 达标来自 reports/wordcount.json；门禁运行真实 CLI。
零发布动作：commit / push / tag / PyPI / 站点全部不在本应用能力范围内（归 CSA）。

坑位规避：
* 42：单引擎 init_nova(engine)。
* 66：__package__ 双模式导入，无 __main__.py，禁 try/except 吞导入错。
* 70：QVariantList 用 QVariantMap 元素，QML 不依赖 Array.isArray()。
* 71/81：QML 页内 clip + 显式尺寸 Item，不绑自身 visible。
* 77：setContextProperty 须留 Python 强引用。
* 84：Windows 任务栏图标按 exe+AppUserModelID 缓存 → 设 AppID + load 后 setIcon。
* 85：QML 徽标用 Image，应用图标用 QIcon，两者分层不互换。
* 86：暗色主题下 Windows 原生标题栏仍是浅色，须 DWM immersive dark mode
      随主题同步（QML 只能改客户区，改不到系统非客户区）。
"""
from __future__ import annotations

import argparse
import json
import sys
import threading
from pathlib import Path

STUDIO_DIR = Path(__file__).resolve().parent
QML_DIR = STUDIO_DIR / "qml"


def find_root() -> Path:
    """向上探测 nova-book 根（锚：pyproject.toml + reports/wordcount.json）。"""
    for p in (STUDIO_DIR, *STUDIO_DIR.parents):
        if (p / "pyproject.toml").is_file() and (p / "reports" / "wordcount.json").is_file():
            return p
    return STUDIO_DIR.parents[2]  # src/nova_book/studio → nova-book


NOVABOOK_ROOT = find_root()


def find_nova_src() -> Path:
    """向上探测 pyside-nova 的 src 目录（init_nova 需要）。"""
    for candidate in (STUDIO_DIR, *STUDIO_DIR.parents):
        for rel in (("src", "pyside_nova"), ("pyside-nova", "src", "pyside_nova")):
            probe = candidate.joinpath(*rel, "__init__.py")
            if probe.is_file():
                return probe.parent.parent
    return NOVABOOK_ROOT.parent / "pyside-nova" / "src"


NOVA_SRC = find_nova_src()
if str(NOVA_SRC) not in sys.path:
    sys.path.insert(0, str(NOVA_SRC))
if not __package__ and str(STUDIO_DIR) not in sys.path:
    sys.path.insert(0, str(STUDIO_DIR))

# qrc 资源编译产物：模块级 qInitResources()，import 即注册（禁手改）。
if __package__:
    from . import bridge as studio_bridge
    from . import resources_rc  # noqa: F401
else:
    import bridge as studio_bridge
    import resources_rc  # noqa: F401

from PySide6.QtCore import (  # noqa: E402
    Q_ARG,
    Property,
    QMetaObject,
    QObject,
    Qt,
    Signal,
    Slot,
)
from PySide6.QtGui import QGuiApplication, QIcon  # noqa: E402
from PySide6.QtQml import QQmlApplicationEngine  # noqa: E402
from pyside_nova import init_nova  # noqa: E402

_SINGLE_KEY = "nova_studio_single_instance"
_APP_ID = "NovaPress.NovaStudio.1"
_ICON_ICO = ":/nova_book/studio/icons/nova-studio.ico"
_ICON_PNG = ":/nova_book/studio/icons/nova-studio.png"

# Windows DWMWA_USE_IMMERSIVE_DARK_MODE：20（1903+）/ 19（早期 1809 预览）。
_DWM_DARK_MODE_ATTRS = (20, 19)


def set_titlebar_dark(root, is_dark: bool) -> bool:
    """系统标题栏跟随主题（坑位 86）。

    QML 只能改客户区；Windows 原生非客户区标题栏由 DWM 绘制，需用
    DwmSetWindowAttribute 显式切换 immersive dark mode。非 Windows / 离屏
    平台（无真实 HWND）静默返回 False，不影响门禁。
    """
    if sys.platform != "win32":
        return False
    try:
        import ctypes

        hwnd = ctypes.c_void_p(int(root.winId()))
        value = ctypes.c_int(1 if is_dark else 0)
        dwmapi = ctypes.windll.dwmapi
        for attr in _DWM_DARK_MODE_ATTRS:
            hr = dwmapi.DwmSetWindowAttribute(
                hwnd, ctypes.c_uint(attr), ctypes.byref(value), ctypes.sizeof(value)
            )
            if hr == 0:
                return True
    except (AttributeError, OSError, TypeError, ValueError):
        pass
    return False


class StudioFacade(QObject):
    """QML 门面：只读属性 + 异步门禁执行信号 + 系统标题栏同步。"""

    # 信号名是 QML Connections 的 onGateStarted / onGateFinished 契约，禁改 snake_case。
    gateStarted = Signal(str)  # noqa: N815
    gateFinished = Signal(str, str, bool)  # noqa: N815

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._data = studio_bridge.StudioBridge()
        self._manifest = studio_bridge.press_manifest()
        self._running: set[str] = set()
        self._window = None

    def bind_window(self, root) -> None:
        """load 后绑定顶层窗口，供 setDark 同步系统标题栏（Python 强引用，坑位 77）。"""
        self._window = root

    @Slot(bool)
    def setDark(self, is_dark: bool) -> None:
        """QML 主题切换统一入口：客户区由 QML 改，系统标题栏由 DWM 改。"""
        if self._window is not None:
            set_titlebar_dark(self._window, is_dark)

    # ── 只读属性 ──────────────────────────────────────────────
    @Property("QVariantList", constant=True)
    def books(self) -> list[dict]:
        return self._data.books

    @Property("QVariantMap", constant=True)
    def metrics(self) -> dict:
        return self._data.metrics

    @Property("QVariantList", constant=True)
    def tools(self) -> list[dict]:
        return self._data.tools

    @Property("QVariantList", constant=True)
    def facilities(self) -> list[dict]:
        return self._data.facilities

    @Property("QVariantList", constant=True)
    def history(self) -> list[dict]:
        return self._data.history

    @Property("QVariantList", constant=True)
    def covers(self) -> list[dict]:
        """封皮轮播：qrc 内存资源 URL（由 resources/images/ 缩略图派生，零编造）。"""
        return self._data.covers

    @Property("QVariantMap", constant=True)
    def manifest(self) -> dict:
        return self._manifest

    @Property(bool, constant=True)
    def ledgerReady(self) -> bool:
        return bool(self._data.books)

    # ── 槽 ────────────────────────────────────────────────────
    @Slot(str, result=str)
    def toolDoc(self, gate_id: str) -> str:
        return self._data.tool_doc(gate_id)

    @Slot(str, str, bool)
    def deliverResult(self, gate_id: str, md: str, ok: bool) -> None:
        """主线程槽：后台线程算出的门禁结果排回主线程后再 emit。

        Python 后台线程直接 emit 给 QML Connections 不可靠（实测 gateBusy
        卡在「运行中」），必须经 QueuedConnection 回主线程。
        """
        self.gateFinished.emit(gate_id, md, ok)
        self._running.discard(gate_id)

    @Slot(str)
    @Slot(str, str)
    def runGate(self, gate_id: str, arg: str = "") -> None:
        """启动门禁；arg 为指挥中心 buildbook 的选书参数（其余门禁忽略）。

        两个 Slot 重载让 QML 既能 `runGate(id)` 也能 `runGate(id, book)`。
        """
        if gate_id in self._running:
            return
        self._running.add(gate_id)
        self.gateStarted.emit(gate_id)

        def worker() -> None:
            try:
                md, ok = self._data.run_gate(gate_id, arg)
            except Exception as exc:  # noqa: BLE001 - 门禁线程不让异常崩 UI
                md, ok = f"> 门禁执行异常：{type(exc).__name__}: {exc}\n", False
            QMetaObject.invokeMethod(
                self, "deliverResult", Qt.QueuedConnection,
                Q_ARG(str, gate_id), Q_ARG(str, md), Q_ARG(bool, ok),
            )

        threading.Thread(target=worker, name=f"gate-{gate_id}", daemon=True).start()


def snapshot() -> dict:
    data = studio_bridge.StudioBridge()
    return {
        "books": data.books,
        "metrics": data.metrics,
        "tools": data.tools,
        "facilities": data.facilities,
        "covers": data.covers,
        "history": data.history,
        "manifest": studio_bridge.press_manifest(),
    }


def _app_icon() -> QIcon:
    icon = QIcon(_ICON_ICO)
    return icon if not icon.isNull() else QIcon(_ICON_PNG)


def _apply_app_icon(app: QGuiApplication, root) -> None:
    """应用图标：Qt 资源系统取图；Windows 需 AppUserModelID + load 后 setIcon（坑位 84）。"""
    icon = _app_icon()
    app.setWindowIcon(icon)
    if sys.platform == "win32":
        try:
            import ctypes

            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(_APP_ID)
        except (AttributeError, OSError):
            pass
    try:  # noqa: SIM105 - root 未必是 QQuickWindow（离屏 / 版本差异），防御性吞异常
        root.setIcon(icon)
    except (AttributeError, TypeError):
        pass


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="小诺工作室 · Nova Studio（AI 出版社桌面操作台）")
    p.add_argument("--verify", action="store_true", help="离屏自检模式（定时退出 + 截图）")
    p.add_argument("--dump-data", action="store_true", help="打印注入 QML 的数据快照后退出")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.dump_data:
        print(json.dumps(snapshot(), ensure_ascii=False, indent=2))
        return 0

    if args.verify:
        if __package__:
            from . import verify_studio
        else:
            import verify_studio
        return verify_studio.run()

    app = QGuiApplication(sys.argv[:1])
    app.setApplicationName("小诺工作室 · Nova Studio")
    app.setOrganizationName("小诺（Nova）AI 出版社")
    if sys.platform == "win32":
        try:
            import ctypes

            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(_APP_ID)
        except (AttributeError, OSError):
            pass

    from PySide6.QtNetwork import QLocalServer, QLocalSocket

    probe = QLocalSocket()
    probe.connectToServer(_SINGLE_KEY)
    if probe.waitForConnected(300):
        print("工作室已在运行，已置前（未新开窗口）。", file=sys.stderr)
        return 0
    QLocalServer.removeServer(_SINGLE_KEY)
    server = QLocalServer()
    server.listen(_SINGLE_KEY)

    facade = StudioFacade()  # 强引用（坑位 77）
    engine = QQmlApplicationEngine()
    init_nova(engine)
    ctx = engine.rootContext()
    ctx.setContextProperty("studio", facade)
    engine.load(str(QML_DIR / "Main.qml"))
    if not engine.rootObjects():
        print("QML 加载失败", file=sys.stderr)
        return 1

    root = engine.rootObjects()[0]
    _apply_app_icon(app, root)
    facade.bind_window(root)
    set_titlebar_dark(root, True)  # 启动即暗色：系统标题栏同步（坑位 86）
    server.newConnection.connect(lambda: (
        root.show(), root.raise_(), root.requestActivate()
    ))
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
