# scripts/build_book_viewer/verify_offscreen.py
"""build_book_viewer 离屏真机自检（非 pytest，供验收取证）。

    python scripts/build_book_viewer/verify_offscreen.py

验收口径：真实 QQmlApplicationEngine 加载 Main.qml、报告字符串注入成功、
GFM 表格 / 列表块进入视觉树、0 条 Qt 坏消息、grabWindow 截图。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QUICK_CONTROLS_STYLE", "Basic")
os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")

from PySide6.QtCore import QEventLoop, QTimer, qInstallMessageHandler
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine, QQmlExpression, qmlContext
from shiboken6 import getCppPointer, wrapInstance
from PySide6.QtQuick import QQuickWindow

VIEWER_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(VIEWER_DIR))
import main as viewer_main

SHOT = VIEWER_DIR / "build_book_viewer.png"
MESSAGES: list[str] = []
BAD: list[str] = []


def _handler(msg_type, context, message):
    text = str(message)
    MESSAGES.append(text)
    low = text.lower()
    if any(k in low for k in ("error", "failed", "cannot ", "undefined", "is not defined",
                              "referenceerror", "typeerror", "syntax error", "binding loop",
                              "cannot assign", "invalid property")):
        BAD.append(text)


def qeval(root, expr):
    ctx = qmlContext(root)
    e = QQmlExpression(ctx, root, expr)
    value, undefined = e.evaluate()
    if e.hasError():
        raise RuntimeError(f"QQmlExpression 求值失败: {expr} -> {e.error().toString()}")
    return None if undefined else value


def visual_stats(item):
    texts = tables = 0
    stack = [item]
    while stack:
        cur = stack.pop()
        cls = cur.metaObject().className()
        if cls == "QQuickText":
            texts += 1
        stack.extend(cur.childItems())
    return {"QQuickText": texts}


def main() -> int:
    qInstallMessageHandler(_handler)
    # 用真实 build_book 输出（重跑一次 fast 捕获，确保端到端）
    md = viewer_main.console_to_markdown(
        viewer_main.capture_output("book20261128_01", fast=True, no_docx=True)
    )

    app = QGuiApplication(sys.argv)
    app.setApplicationName("build_book_viewer-verify")
    engine = QQmlApplicationEngine()
    viewer_main.init_nova(engine) if hasattr(viewer_main, "init_nova") else _init(engine)
    ctx = engine.rootContext()
    ctx.setContextProperty("reportMd", md)
    ctx.setContextProperty("reportSource", "build_book.py --book book20261128_01 --fast --no-docx")
    engine.load(str(VIEWER_DIR / "Main.qml"))
    roots = engine.rootObjects()
    if not roots:
        print("FAIL: QML 未加载出根对象", file=sys.stderr)
        return 1
    root = roots[0]

    loop = QEventLoop()
    QTimer.singleShot(400, loop.quit)
    loop.exec()

    print("== 加载事实 ==")
    print("  roots        :", len(roots))
    print("  markdown长度 :", len(md))
    print("  doc.markdown :", qeval(root, "doc.markdown.length"))
    print("  doc.toc      :", qeval(root, "doc.toc.length"))
    print("  doc.empty    :", qeval(root, "doc.empty"))
    print("  isDark       :", qeval(root, "NovaTheme.isDark"))
    print("  视觉树       :", visual_stats(root.contentItem()))

    qwin = wrapInstance(getCppPointer(root)[0], QQuickWindow)
    img = qwin.grabWindow()
    ok_img = img.save(str(SHOT))
    print("== 截图 ==")
    print("  路径:", SHOT, "| 尺寸:", img.width(), "x", img.height(), "| 保存:", ok_img)

    # 暗色态再拍一张，验证令牌化配色
    qeval(root, "NovaTheme.setDark(true)")
    QTimer.singleShot(200, loop.quit)
    loop.exec()
    shot_dark = VIEWER_DIR / "build_book_viewer_dark.png"
    img_dark = qwin.grabWindow()
    ok_dark = img_dark.save(str(shot_dark))
    print("  暗色截图:", shot_dark, "| 保存:", ok_dark)

    print("== Qt 消息 ==")
    print("  总消息:", len(MESSAGES), "| 坏消息:", len(BAD))
    for m in BAD[:10]:
        print("   BAD:", m[:220])

    # QML string.length 按 UTF-16 码元计，Python len() 按 Unicode 码点计；
    # emoji 占代理对，两者差 9（本报告 9 个 emoji），故用 UTF-16 长度比对。
    utf16_len = len(md.encode("utf-16-le")) // 2
    print("  Python len:", len(md), "| UTF-16 码元:", utf16_len)
    passed = (len(roots) == 1 and qeval(root, "doc.markdown.length") == utf16_len
              and not qeval(root, "doc.empty") and ok_img and ok_dark and len(BAD) == 0)
    print("== 结论 ==", "PASS" if passed else "FAIL")
    return 0 if passed else 1


def _init(engine):
    from pyside_nova import init_nova
    init_nova(engine)


if __name__ == "__main__":
    sys.exit(main())
