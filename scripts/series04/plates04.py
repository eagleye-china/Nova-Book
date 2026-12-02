"""古龙十五部图版层：复用 series03 的 24 种当代母题，零改写。

`series03.plates03` 已把「渲染新母题时临时换表、事后复原」做在函数内部，
此处只做一次转出，保证两套书系共用同一套确定性渲染实现（字节一致）。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from series03.plates03 import MOTIFS, render_plate  # noqa: E402,F401

__all__ = ["MOTIFS", "render_plate"]
