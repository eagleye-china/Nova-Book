#!/usr/bin/env python3
"""诺章集十部著书工厂（清单 02 · 当代新武侠 · 企业级旗舰版 v2.0.0）。

法源链（实现见 `scripts/series_common.py`）::

    scripts/series05/bNN.py        每部书：元数据 + 章节目录（章节体拆在 bNNcMM.py）
    scripts/series05/bNNcMM.py     每章：题名 / 母题 / 图注 / 导读 / 题诗 / 正文各节
    scripts/series05/plates05.py   复用 series03 的 24 种当代母题（零改写）
    scripts/series05/build.py      章节渲染器（复制进每部 tools/）
    scripts/series05/make_cover.py 程序化封皮（复制进每部 tools/）
    → books/YYYY/MM/DD/book20261202_57..66/   卷首六篇 + 章节 md + README
    → articles/YYYY/MM/DD/<id>_AllInOne.md    合订本
    → images/s05-NN-MM.svg         每章一图
    → images/cover<id>.png         每部一封面

清单口径（《著书宪法》§4 + 诺章集 v2.0.0 §六）：只取清单所给**书名**与**体量刻度**
（预估字数为目标下限）；人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
每章一诗一图，诗图编号即指纹，一册之内零同图。

运行::

    python scripts/gen_series05.py            # 生成全部已就位的书（幂等）
    python scripts/gen_series05.py --check    # 只读幂等校验，零写盘
    python scripts/gen_series05.py --only 3   # 只生成第 3 部（调试用）
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from series05.plates05 import MOTIFS, render_plate  # noqa: E402
from series_common import SeriesConfig, series_main  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

CFG = SeriesConfig(
    module="series05",
    label="诺章集十部",
    series_noun="十部书",
    list_name="清单 02 当代新武侠",
    list_path=ROOT
    / "list-of-books-authored"
    / "02当代新武侠-诺章集-企业级旗舰版封版-v2.0.0.md",
    tpl_dir=Path(__file__).resolve().parent / "series05",
    img_prefix="s05",
    script="gen_series05.py",
    plates_script="scripts/series05/plates05.py",
    chain_block=(
        "scripts/series05/bNNcMM.py     →  tools/chapters/chNN.py  →  章节 md\n"
        "scripts/series05/plates05.py   →  images/s05-NN-MM.svg    →  章首图版\n"
        "tools/book.json                →  make_cover.py           →  封面 png\n"
        "build.py                       →  README.md + 合订本"
    ),
)


if __name__ == "__main__":
    raise SystemExit(series_main(CFG, MOTIFS, render_plate))
