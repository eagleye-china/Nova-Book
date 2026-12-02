"""诺章集十部 第 2 部《指尖有山河》· 编程行当 · 四卷十二章。

清单口径：只取《诺章集 v2.0.0》第 02 部书名与预估字数 90,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。

章稿体例：一章一文件（`b02cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙三声部（依《书体·协叙文》多声部契约）：
  - `b02x1..x4.py`  EXTRA「器物来路」：往事的声部
  - `b02y1..y2.py`  EXTRA「后来」：上线之后被谁用上的声部
  - `b02z1.py`      APPEND「余绪」：续到每章最后一个「间 ·」节末尾，不新增节数
十二章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 12
PLANNED_HAN = 90_000

_EXTRA_MODULES = (
    "b02x1", "b02x2", "b02x3", "b02x4", "b02y1", "b02y2",
    "b02n01", "b02n02", "b02n03", "b02n04", "b02n05", "b02n06",
    "b02n07", "b02n08", "b02n09", "b02n10", "b02n11", "b02n12",
    "b02n13", "b02n14",
)
_APPEND_MODULES = ("b02z1",)
_FRONT_MODULES = (
    "b02front", "b02front2", "b02front3", "b02front4", "b02front5", "b02front6", "b02front7", "b02front8",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b02c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《指尖有山河》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《指尖有山河》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
            f"预估体量 {PLANNED_HAN:,} 汉字为目标下限；章稿未齐不得渲染（半成品不入库）。"
        )

    extra: dict[int, list[tuple[str, list[str]]]] = {}
    for name in _EXTRA_MODULES:
        mod = import_module(f"{pkg}.{name}")
        for no, items in mod.EXTRA.items():
            extra.setdefault(no, []).extend(items)
    append: dict[int, list[str]] = {}
    for name in _APPEND_MODULES:
        for no, paras in import_module(f"{pkg}.{name}").APPEND.items():
            append.setdefault(no, []).extend(paras)

    merged: list[dict] = []
    for ch in chapters:
        secs = list(ch["sections"])
        insert_at = max(0, len(secs) - 1)  # 主章末节之前
        for head, paras in extra.get(ch["no"], []):
            secs.insert(insert_at, (head, list(paras)))
            insert_at += 1
        if ch["no"] in append:
            for j in range(len(secs) - 1, -1, -1):
                if secs[j][0].startswith(("间 · ", "册 · ", "述 · ", "砚 · ", "用 · ")):
                    h, ps = secs[j]
                    secs[j] = (h, list(ps) + list(append[ch["no"]]))
                    break
        new_ch = dict(ch)
        new_ch["sections"] = secs
        merged.append(new_ch)
    return merged


def _front_extra() -> list[str]:
    out: list[str] = []
    for name in _FRONT_MODULES:
        out.extend(import_module(f"series05.{name}").PREFACE_EXTRA)
    return out


BOOK = {
    "seq": 2,
    "id": "book20261202_58",
    "ordinal": 69,
    "title": "指尖有山河",
    "subtitle_en": "A Landscape at the Fingertips",
    "subtitle_cn": "指尖有山河：一个程序员、二十七本册子、四百一十六处",
    "genre": "编程行当 · 长篇",
    "scale_ref": "题名刻度约 90,000 汉字 → 本书 4 卷 12 章",
    "position": "一条县道，二十七本手写册子，一个要把它们接住的系统",
    "tagline": "一寸一寸　记到有人在",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "skyline",
    "palette": {
        "paper": [14, 20, 26],
        "ink": [228, 236, 240],
        "mid": [92, 120, 136],
        "accent": [168, 190, 196],
        "seal": "山",
        "bg1": [10, 14, 18],
        "bg2": [22, 34, 44],
        "primary": [168, 190, 196],
        "text": [236, 242, 246],
    },
    "volumes": [
        ["01-卷一_回来", "卷一 · 回来"],
        ["02-卷二_录本", "卷二 · 录本"],
        ["03-卷三_起汛", "卷三 · 起汛"],
        ["04-卷四_过汛", "卷四 · 过汛"],
    ],
    "front": {
        "opening": [
            "这本书写的是把二十七本手写册子接进一台电脑里。"
            "事情只有这么一件，从一个人背着电脑包进县，到他把全线视图拉到最宽，"
            "中间隔了六周，后来又隔了三年。",
            "六周里他没写什么了不起的代码：建了十栏表，对了四百一十六处地名，"
            "扫了三百一十六张照片，给说不清的话留了一栏，给没做的事留了一行「空」。"
            "最后系统验收，导出格式也过了。就这样。",
            "可这六周是有分量的。一个人愿意把另一个人三十年敲下来的东西"
            "一条一条接住，连听不懂的、对不上的、说不清的都不删——"
            "这件事本身值得写下来：不为歌颂，只为留个证据，"
            "这条路上有人蹲下来过，而且有人记得是谁蹲的。",
        ],
        "preface": [
            "县域巡检台账这行，讲究一个字：认。认的意思是，你不写听来的，"
            "只写自己敲过的、量过的、看见的；谁写谁认，后头有人照着去修，"
            "修错了能找着人。这套规矩不是文件里定的，是九四年一本蓝皮册子"
            "第一页上，一个叫何文砚的人写给一个二十七岁的徒弟看的。",
            "陆知行是三十三岁那年回县的。他学的是把世界拆成字段，"
            "字段要能填、能排、能算。到了段部他才发现，"
            "有人先用一整套说不出口的东西把世界筛了一遍，筛剩下的才交给字段。"
            "他花了六周学会的不是怎么教那个人用电脑，"
            "是怎么给那套说不出口的东西留位置。",
            "书里的系统有个代号，叫「寸目」——一寸一寸地看。"
            "名字是交付那晚随手起的，没写进任何需求单。"
            "段里的人后来也不怎么叫，他们还是管它叫「那套系统」。",
            "四卷十二章，从回县那天夜里几栋楼上一轮月写起，"
            "写到入冬后两座山之间一盏接一盏的灯。"
            "中间有一场汛、一次封桥、一道说不清的缝，"
            "和一栏到今天还空着的「存疑」。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
