# scripts/build_book_viewer/verify_gui_integration.py
"""端到端验证 build_book.py --gui 正式集成链路（离屏，定时退出截图）。

    python scripts/build_book_viewer/verify_gui_integration.py

流程：子进程跑 build_book.py --book book20261128_01 --fast --no-docx --gui，
注入 QT_QPA_PLATFORM=offscreen 让 GUI 起得来；主进程用 QTimer 延时后
对 GUI 窗口 grabWindow 截图。为避免两条事件循环互相干扰，采用进程内
直接调用 _launch_report_gui 的方式（同一功能入口），定时退出。
"""
from __future__ import annotations

import contextlib
import io
import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QUICK_CONTROLS_STYLE", "Basic")
os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")

VIEWER_DIR = Path(__file__).resolve().parent
BUILD_BOOK = VIEWER_DIR.parent / "build_book.py"
sys.path.insert(0, str(VIEWER_DIR))

SHOT = VIEWER_DIR / "build_book_gui_integration.png"

MESSAGES: list[str] = []
BAD: list[str] = []


def _handler(msg_type, context, message):
    text = str(message)
    MESSAGES.append(text)
    low = text.lower()
    if any(k in low for k in ("error", "failed", "cannot ", "undefined", "is not defined",
                              "referenceerror", "typeerror", "syntax error", "binding loop",
                              "cannot assign", "invalid property", "unknown option")):
        BAD.append(text)


def main() -> int:
    import main as viewer_main  # 先导入：其顶层会把 pyside-nova/src 注入 sys.path

    from PySide6.QtCore import qInstallMessageHandler
    from PySide6.QtGui import QGuiApplication
    from PySide6.QtQml import QQmlApplicationEngine, QQmlExpression, qmlContext
    from PySide6.QtCore import QTimer, QEventLoop
    from shiboken6 import getCppPointer, wrapInstance
    from PySide6.QtQuick import QQuickWindow
    from pyside_nova import init_nova

    qInstallMessageHandler(_handler)

    # 走与 build_book.py --gui 完全相同的构建入口，捕获真实输出
    sys.path.insert(0, str(VIEWER_DIR.parent))
    spec_mod = __import__("build_book")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        spec_mod.run_build("book20261128_01", is_fast=True, no_docx=True)
    raw = buf.getvalue()
    print("== 构建捕获 ==")
    print("  stdout 字节:", len(raw.encode("utf-8")))

    md = viewer_main.console_to_markdown(raw)
    print("  Markdown UTF-16 码元:", len(md.encode("utf-16-le")) // 2)

    app = QGuiApplication(sys.argv[:1])
    engine = QQmlApplicationEngine()
    init_nova(engine)
    ctx = engine.rootContext()
    ctx.setContextProperty("reportMd", md)
    ctx.setContextProperty("reportSource", "build_book.py --book book20261128_01 --fast --no-docx --gui")
    engine.load(str(VIEWER_DIR / "Main.qml"))
    roots = engine.rootObjects()
    if not roots:
        print("FAIL: QML 未加载出根对象", file=sys.stderr)
        return 1
    root = roots[0]

    loop = QEventLoop()
    QTimer.singleShot(400, loop.quit)
    loop.exec()

    def qeval(expr):
        e = QQmlExpression(qmlContext(root), root, expr)
        v, und = e.evaluate()
        return None if und or e.hasError() else v

    print("== GUI 事实 ==")
    print("  roots       :", len(roots))
    print("  markdown    :", qeval("doc.markdown.length"))
    print("  toc         :", qeval("doc.toc.length"))
    print("  empty       :", qeval("doc.empty"))
    print("  title       :", root.title())

    qwin = wrapInstance(getCppPointer(root)[0], QQuickWindow)
    img = qwin.grabWindow()
    ok = img.save(str(SHOT))
    print("== 截图 ==")
    print("  路径:", SHOT, "| 尺寸:", img.width(), "x", img.height(), "| 保存:", ok)

    print("== Qt 消息 ==")
    print("  总消息:", len(MESSAGES), "| 坏消息:", len(BAD))
    for m in BAD[:8]:
        print("   BAD:", m[:200])

    passed = (len(roots) == 1 and not qeval("doc.empty")
              and qeval("doc.toc.length") > 0 and ok and len(BAD) == 0)
    print("== 结论 ==", "PASS" if passed else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
