"""诺章集十部 第 1 部《风雨送单骑》· 都市行当 · 四卷十六章。

清单口径：只取《诺章集 v2.0.0》第 01 部书名与预估字数 80,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。

章稿体例：一章一文件（`b01cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 16
PLANNED_HAN = 80_000


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b01c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《风雨送单骑》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《风雨送单骑》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
            f"预估体量 {PLANNED_HAN:,} 汉字为目标下限；章稿未齐不得渲染（半成品不入库）。"
        )
    return chapters


BOOK = {
    "seq": 1,
    "id": "book20261202_57",
    "ordinal": 68,
    "title": "风雨送单骑",
    "subtitle_en": "Riding Alone Through Wind and Rain",
    "subtitle_cn": "风雨送单骑：一个骑手、一只铁皮盒、八点之前",
    "genre": "都市行当 · 长篇",
    "scale_ref": "题名刻度约 80,000 汉字 → 本书 4 卷 16 章",
    "position": "一场秋台风，一单急送，一只本不该由他送的盒子",
    "tagline": "风雨不改　送到为止",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "rain",
    "palette": {
        "paper": [14, 20, 26],
        "ink": [228, 236, 240],
        "mid": [92, 120, 136],
        "accent": [198, 168, 92],
        "seal": "骑",
        "bg1": [10, 14, 18],
        "bg2": [22, 34, 44],
        "primary": [198, 168, 92],
        "text": [236, 242, 246],
    },
    "volumes": [
        ["01-卷一_取单", "卷一 · 取单"],
        ["02-卷二_逆行", "卷二 · 逆行"],
        ["03-卷三_断桥", "卷三 · 断桥"],
        ["04-卷四_送到", "卷四 · 送到"],
    ],
    "front": {
        "opening": [
            "这本书写的是一个人在一场雨里把一件东西送到。事情只有这么一件，"
            "从接到单子到按下门铃，中间隔了七个小时零四十分钟。",
            "七个小时里他没做什么了不起的事：绕了三段积水，换了两块电池，"
            "借了一把伞，被人骂了两句，也被人塞过一个馒头。最后他把盒子递出去，"
            "收件人说了一声谢谢。就这样。",
            "可这七个小时是有分量的。一个人愿意为一件跟自己无关的东西在雨里跑七个小时，"
            "这件事本身值得写下来——不为歌颂，只为留个证据：这座城里还有人不肯半路放下。",
        ],
        "preface": [
            "同城急送这行，讲究一个字：快。快的意思是，你不问里面是什么，"
            "不问为什么要今天送到，不问对方是谁。你只问三件事：取件码、地址、几点前。",
            "郑野跑了十年，练出一套自己的规矩：不拆封、不打听、不上楼超过六层没电梯的、"
            "不在雨天接跨江单。前三条一直守得住，第四条在九月十七号那天破了。",
            "破得不算亏。那单的备注只有四个字：风雨不改。他盯着这四个字看了半分钟，"
            "然后点了接单。他自己也说不上为什么——大概是因为这四个字不像客户写的，"
            "像谁托人捎的一句话。",
            "九月十七号，台风「白鸥」过境。全市橙色预警，地铁三条线停运，"
            "跨江大桥限速四十，外卖平台把配送时长统一加了十五分钟。这些他都是后来才知道的，"
            "接单的时候他只知道天很黑，风把楼下的广告布吹得啪啪响，像有人一直在拍手。",
        ],
    },
    "chapters": _load_chapters(),
}
