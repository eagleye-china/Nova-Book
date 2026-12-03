# books/book20261201_01/tools/gen_gallery.py
"""《PySide-Nova——QML 世界的新星》卷五画廊生成器（A 档样板）。

为 5 个代表组件生成「Usage 卡片」所需的离屏真机截图（明 / 暗两态），
落到 ``<nova-book>/images/2026/12/01/gallery/``；卡片正文由 ``ch09.py`` 引用这些图。

判据口径：
  - 真机渲染（``QQuickView`` + offscreen + ``grabWindow()``），不是手绘示意图；
  - 每组场景**真实实例化**库组件，QML 片段即渲染源（片段与截图同源）；
  - 确定性：固定尺寸、固定文案、零随机；
  - 失败即报错退出，绝不写半张图充数。

用法::

    python books/book20261201_01/tools/gen_gallery.py
    python books/book20261201_01/tools/gen_gallery.py --check
"""
from __future__ import annotations

import os
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QUICK_CONTROLS_STYLE", "Basic")

from PySide6.QtCore import QUrl  # noqa: E402
from PySide6.QtGui import QColor, QFontDatabase, QGuiApplication  # noqa: E402
from PySide6.QtQuick import QQuickView, QQuickWindow  # noqa: E402,F401
from pyside_nova import init_nova  # noqa: E402

BOOK_DIR = Path(__file__).resolve().parent.parent
NOVABOOK_ROOT = BOOK_DIR.parents[4]
SHOT_DIR = NOVABOOK_ROOT / "images" / "2026/12/01" / "gallery"

W, H = 640, 360

SCENES: list[tuple[str, str, str]] = [
    (
        "btn",
        "NovaBtn 按钮",
        """
    Row {
        anchors.centerIn: parent
        spacing: 14
        NovaBtn { text: "主要动作" }
        NovaBtn { text: "次要"; variant: "outlined" }
        NovaBtn { text: "扁平"; variant: "flat" }
        NovaBtn { text: "禁用"; disable: true }
    }
""",
    ),
    (
        "chip",
        "NovaChip 芯片",
        """
    Row {
        anchors.centerIn: parent
        spacing: 10
        NovaChip { text: "默认" }
        NovaChip { text: "可关闭"; removable: true }
        NovaChip { text: "已选中"; selected: true }
        NovaChip { text: "描边"; outlined: true }
        NovaChip { text: "禁用"; disable: true }
    }
""",
    ),
    (
        "card",
        "NovaCard 卡片",
        """
    Row {
        anchors.centerIn: parent
        spacing: 16
        NovaCard {
            width: 200; height: 140
            NovaCardSection {
                padding: 16
                Text {
                    text: "基础卡片"
                    color: NovaTheme.textColor
                    font.pixelSize: NovaTheme.fontM
                    font.family: NovaTheme.fontFamily
                }
            }
        }
        NovaCard {
            width: 200; height: 140
            bordered: true
            elevated: true
            NovaCardSection {
                padding: 16
                Text {
                    text: "描边 + 抬升"
                    color: NovaTheme.textColor
                    font.pixelSize: NovaTheme.fontM
                    font.family: NovaTheme.fontFamily
                }
            }
        }
    }
""",
    ),
    (
        "banner",
        "NovaBanner 横幅",
        """
    Column {
        anchors.centerIn: parent
        spacing: 14
        width: parent.width - 80
        NovaBanner {
            width: parent.width
            dense: true
            rounded: true
            Text {
                text: "工作站已就绪 · 全部能力域在线"
                color: NovaTheme.textColor
                font.pixelSize: NovaTheme.fontS
                font.family: NovaTheme.fontFamily
            }
            action: NovaBtn { text: "查看"; variant: "flat" }
        }
        NovaBanner {
            width: parent.width
            rounded: true
            Text {
                text: "常规密度横幅，可承载一段更长的说明文字。"
                color: NovaTheme.textColor
                font.pixelSize: NovaTheme.fontM
                font.family: NovaTheme.fontFamily
            }
        }
    }
""",
    ),
    (
        "progress",
        "NovaLinearProgress 线性进度",
        """
    Column {
        anchors.centerIn: parent
        spacing: 26
        width: parent.width - 120
        NovaLinearProgress { width: parent.width; modelValue: 0.35 }
        NovaLinearProgress { width: parent.width; modelValue: 0.72 }
        NovaLinearProgress { width: parent.width; indeterminate: true }
    }
""",
    ),
]

HEAD_TMPL = """import QtQuick
import QtQuick.Controls
import Nova.Controls
import Nova.Services

Rectangle {{
    width: {w}
    height: {h}
    color: NovaTheme.surface
    Component.onCompleted: NovaTheme.setDark({dark})
"""


def head(dark: bool) -> str:
    return HEAD_TMPL.format(w=W, h=H, dark="true" if dark else "false")


def _font() -> None:
    for candidate in ("C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/msyh.ttf"):
        if Path(candidate).exists():
            QFontDatabase.addApplicationFont(candidate)
            break


def _pump(seconds: float = 0.35) -> None:
    end = time.perf_counter() + seconds
    while time.perf_counter() < end:
        QGuiApplication.processEvents()
        time.sleep(0.01)


def _shoot(body: str, dark: bool, out: Path, tmpdir: Path) -> tuple[bool, str]:
    """真机渲染一张。QQuickView 走真实窗口，grabWindow 才有内容。"""
    qml = head(dark) + body + "}\n"
    f = tmpdir / "scene.qml"
    f.write_text(qml, encoding="utf-8")

    view = QQuickView()
    init_nova(view.engine())
    view.setResizeMode(QQuickView.SizeRootObjectToView)
    view.resize(W, H)
    view.setColor(QColor("#0b0d12") if dark else QColor("#f7f8fa"))
    view.setSource(QUrl.fromLocalFile(str(f)))
    if view.status() == QQuickView.Error:
        errs = "; ".join(e.toString() for e in view.errors())
        return False, f"QML 错误：{errs}"
    view.show()
    _pump(0.45)
    img = QQuickWindow.grabWindow(view)
    view.close()
    view.deleteLater()
    if img is None or img.isNull():
        return False, "grabWindow 返回空图"
    if not img.save(str(out), "PNG"):
        return False, "PNG 保存失败"
    return True, f"{img.width()}x{img.height()} ({out.stat().st_size:,} B)"


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    QGuiApplication.instance() or QGuiApplication([])
    _font()
    SHOT_DIR.mkdir(parents=True, exist_ok=True)

    failed: list[str] = []
    with tempfile.TemporaryDirectory() as td:
        tmpdir = Path(td)
        for code, label, body in SCENES:
            for dark, tag in ((False, "light"), (True, "dark")):
                path = SHOT_DIR / f"{code}_{tag}.png"
                if check_only and path.exists():
                    print(f"  [OK] {path.name} 已存在（{path.stat().st_size:,} B）")
                    continue
                ok, info = _shoot(body, dark, path, tmpdir)
                if ok:
                    print(f"  [OK] {path.name} {info} · {label} {'暗' if dark else '明'}")
                else:
                    print(f"  [FAIL] {path.name} · {info}")
                    failed.append(path.name)

    if failed:
        print(f"[FAIL] 失败 {len(failed)} 张：{failed}")
        return 1
    print(f"✅ 画廊截图齐备：{len(SCENES)} 组件 × 2 态 → {SHOT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
