# src/nova_book/studio/make_covers.py
"""从 ``nova-book/images/`` 的封皮原图派生轮播缩略图（生成物禁手改）。

唯一法源 = ``bridge.py::COVER_SOURCES``（原图名 → 目标 ASCII 名）。
源   = ``<nova-book>/images/<原图名>`` —— **CSA 文件，只读，绝不移动 / 改写**：
       被 articles/book002|book003_AllInOne.md、books/book003/00-卷首/00_封面.md、
       01_扉页.md 引用，史料明写「卷首、封面、合订本、images … 一律未触碰」。
产物 = ``src/nova_book/resources/images/<目标名>``（480×640 PNG，ASCII 名规避中文路径坑）。
产物登记在 ``resources/resources_rc.qrc``，由 ``pyside6-rcc`` 编进 Qt 内存资源系统；
运行时 QML 只读 ``qrc:/nova_book/studio/images/...``，磁盘原图仅派生期使用。

为何缩略：4 张原图共 11.8MB（1536×2048），实测 rcc 编进 Python 膨胀 3.11×
→ ``resources_rc.py`` 会从 401KB 涨到约 37MB；而轮播窗口仅约 100×150，
480×640 已远超显示所需，4 张缩略图约 1.4MB → 产物约 4.4MB，零画质损失。

运行::

    python -m nova_book.studio.make_covers
    python src/nova_book/studio/make_covers.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

STUDIO_DIR = Path(__file__).resolve().parent
if __package__:
    from .bridge import COVER_SOURCES, NOVABOOK_ROOT
else:
    if str(STUDIO_DIR) not in sys.path:
        sys.path.insert(0, str(STUDIO_DIR))
    from bridge import COVER_SOURCES, NOVABOOK_ROOT

SRC_DIR = NOVABOOK_ROOT / "images"
DST_DIR = STUDIO_DIR.parent / "resources" / "images"
MAX_SIZE = (480, 640)


def main() -> int:
    DST_DIR.mkdir(parents=True, exist_ok=True)
    for dst_name, src_name in COVER_SOURCES:
        src = SRC_DIR / src_name
        if not src.is_file():
            raise FileNotFoundError(f"封皮原图缺失（CSA 资产，不代建）：{src}")
        with Image.open(src) as raw:
            original = raw.size
            im = raw.convert("RGB")
        im.thumbnail(MAX_SIZE, Image.LANCZOS)
        dst = DST_DIR / dst_name
        im.save(dst, "PNG", optimize=True)
        print(f"  {src_name} {original[0]}x{original[1]} → {dst_name} "
              f"{im.size[0]}x{im.size[1]} ({dst.stat().st_size:,} B)")
    print(f"✅ 派生 {len(COVER_SOURCES)} 张 → {DST_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
