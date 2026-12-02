"""诺章集十部图版层：复用 series04 → series03 的 24 种当代母题，零改写。

渲染实现只有一份（`series03.plates03.render_plate`），此处仅做一次转出，
保证四套书系共用同一套确定性渲染（同母题字节一致）。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from series03.plates03 import MOTIFS, render_plate  # noqa: E402,F401

__all__ = ["MOTIFS", "render_plate"]
