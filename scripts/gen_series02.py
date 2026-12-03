#!/usr/bin/env python3
"""长街十五部著书工厂（清单02）· 15 部当代长篇/中篇/短篇。

法源链（实现见 `scripts/series_common.py`）::

    scripts/series02/bNN.py        每部书：元数据 + 章节（诗、图、正文）
    scripts/series02/plates02.py   十八种当代场景母题 → 每章一幅确定性 SVG 图版
    scripts/series02/build.py      章节渲染器（复制进每部 tools/）
    scripts/series02/make_cover.py 程序化封皮（复制进每部 tools/）
    → books/YYYY/MM/DD/book20261202_12..26/   卷首六篇 + 章节 md + README
    → articles/YYYY/MM/DD/<id>_AllInOne.md    合订本
    → images/s02-NN-MM.svg         每章一图
    → images/cover<id>.png         每部一封面

清单口径：只取清单所给**题名刻度**与**体量刻度**（字数数量级）；成书一律改用原创新题名，
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射任何既有作品。

运行::

    python scripts/gen_series02.py            # 生成全部已就位的书（幂等）
    python scripts/gen_series02.py --check    # 只读幂等校验，零写盘
    python scripts/gen_series02.py --only 3   # 只生成第 3 部（调试用）
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from series02.plates02 import MOTIFS, render_plate  # noqa: E402
from series_common import SeriesConfig, series_main  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

CFG = SeriesConfig(
    module="series02",
    label="长街十五部",
    series_noun="十五部书",
    list_name="清单02",
    list_path=ROOT / "list-of-books-authored" / "book-list002-金庸.md",
    tpl_dir=Path(__file__).resolve().parent / "series02",
    img_prefix="s02",
    script="gen_series02.py",
    plates_script="scripts/series02/plates02.py",
    chain_block=(
        "scripts/series02/bNN.py        →  tools/chapters/chNN.py  →  章节 md\n"
        "scripts/series02/plates02.py   →  images/s02-NN-MM.svg    →  章首图版\n"
        "tools/book.json                →  make_cover.py           →  封面 png\n"
        "build.py                       →  README.md + 合订本"
    ),
)


if __name__ == "__main__":
    raise SystemExit(series_main(CFG, MOTIFS, render_plate))
