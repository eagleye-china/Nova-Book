#!/usr/bin/env python3
"""夜行十五部著书工厂（清单04）· 15 部当代长篇/中篇/短篇。

法源链（实现见 `scripts/series_common.py`）::

    scripts/series04/bNN.py        每部书：元数据 + 章节（诗、图、正文）
    scripts/series04/plates04.py   复用 series03 的 24 种当代母题（零改写）
    scripts/series04/build.py      章节渲染器（复制进每部 tools/）
    scripts/series04/make_cover.py 程序化封皮（复制进每部 tools/）
    → books/YYYY/MM/DD/book20261202_42..56/   卷首六篇 + 章节 md + README
    → articles/YYYY/MM/DD/<id>_AllInOne.md    合订本
    → images/s04-NN-MM.svg         每章一图
    → images/cover<id>.png         每部一封面

清单口径：只取清单所给**题名刻度**与**体量刻度**（字数数量级）；成书一律改用原创新题名，
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射任何既有作品。

运行::

    python scripts/gen_series04.py            # 生成全部已就位的书（幂等）
    python scripts/gen_series04.py --check    # 只读幂等校验，零写盘
    python scripts/gen_series04.py --only 3   # 只生成第 3 部（调试用）
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from series04.plates04 import MOTIFS, render_plate  # noqa: E402
from series_common import SeriesConfig, series_main  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

CFG = SeriesConfig(
    module="series04",
    label="夜行十五部",
    series_noun="十五部书",
    list_name="清单04",
    list_path=ROOT / "list-of-books-authored" / "book-list004-古龙.md",
    tpl_dir=Path(__file__).resolve().parent / "series04",
    img_prefix="s04",
    script="gen_series04.py",
    plates_script="scripts/series04/plates04.py",
    chain_block=(
        "scripts/series04/bNN.py        →  tools/chapters/chNN.py  →  章节 md\n"
        "scripts/series04/plates04.py   →  images/s04-NN-MM.svg    →  章首图版\n"
        "tools/book.json                →  make_cover.py           →  封面 png\n"
        "build.py                       →  README.md + 合订本"
    ),
)


if __name__ == "__main__":
    raise SystemExit(series_main(CFG, MOTIFS, render_plate))
