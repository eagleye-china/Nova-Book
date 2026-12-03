"""诺章集十部 第 9 部《伏线千里》· 追踪侦查 · 五卷十五章。

清单口径：只取《诺章集 v2.0.0》第 09 部书名与预估字数 75,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
「伏线」只取「埋在暗处的一条线索」的公共意象；「千里」取「路途之远」，
不涉任何既有作品的人物、单位、案件与情节；书中行当为民间寻迹，非公权侦查。

章稿体例：一章一文件（`b09cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙六声部：
  - `b09x1..x3.py`   EXTRA「线」：线之外的线——棉线、车线、册上的线
  - `b09n01..n15.py` EXTRA「档」：一条线索一张卡，一章一文件
  - `b09m01..m03.py` EXTRA「防」：落笔前的三次较真
  - `b09k01..k04.py` EXTRA「续」：一年以后，线索与人的后续
  - `b09z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b09front..4.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十五章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 15
PLANNED_HAN = 75_000

_EXTRA_MODULES: tuple[str, ...] = (
    "b09x1", "b09x2", "b09x3",
    *(f"b09n{n:02d}" for n in range(1, 16)),
    "b09m01", "b09m02", "b09m03",
    "b09k01", "b09k02", "b09k03", "b09k04",
)
_APPEND_MODULES: tuple[str, ...] = ("b09z1",)
_FRONT_MODULES: tuple[str, ...] = (
    "b09front", "b09front2", "b09front3", "b09front4",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b09c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《伏线千里》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《伏线千里》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
        insert_at = max(0, len(secs) - 1)
        for head, paras in extra.get(ch["no"], []):
            secs.insert(insert_at, (head, list(paras)))
            insert_at += 1
        if ch["no"] in append:
            for j in range(len(secs) - 1, -1, -1):
                if secs[j][0].startswith(("线 · ", "档 · ", "防 · ", "续 · ", "余 · ")):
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
    "seq": 9,
    "id": "book20261202_65",
    "ordinal": 76,
    "title": "伏线千里",
    "subtitle_en": "A Thread Across a Thousand Li",
    "subtitle_cn": "伏线千里：一条线埋在暗处，走了一千里才露头",
    "genre": "追踪侦查 · 长篇",
    "scale_ref": "题名刻度约 75,000 汉字 → 本书 5 卷 15 章",
    "position": "一张三十年前的班车票根，一个改过三次的门牌，一群替人把断线接上的寻迹人",
    "tagline": "线不断　人可寻",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "street",
    "palette": {
        "paper": [28, 24, 22],
        "ink": [244, 238, 228],
        "mid": [140, 112, 78],
        "accent": [214, 168, 96],
        "seal": "线",
        "bg1": [18, 16, 14],
        "bg2": [46, 38, 28],
        "primary": [214, 168, 96],
        "text": [246, 240, 230],
    },
    "volumes": [
        ["01-卷一_线", "卷一 · 线"],
        ["02-卷二_索", "卷二 · 索"],
        ["03-卷三_歧", "卷三 · 歧"],
        ["04-卷四_千", "卷四 · 千"],
        ["05-卷五_归", "卷五 · 归"],
    ],
    "front": {
        "opening": [
            "这本书写的是一条线。不是绳，不是路，是埋在旧票据、旧门牌、旧时刻表里的一点点来由：某年某月某人坐过哪班车，在哪一站下，门牌后来改过几回，谁替谁签收过一封没送到的信。线埋得很深，露头的那一截往往只有一寸。",
            "做这一行的人自称寻迹，不称侦查。他们不办案、不裁决，只替人把断掉的来由接上：走失的亲人、错送的货、隔了三十年没对上的一句话。接上了，人就有个下落；接不上，也得把「接不上」三个字写清楚，不许含糊过去。",
            "接下这桩事的是寻迹社四个人：陆行舟，四十岁，走过很多路，随身带一本手绘街区册；苏晚，二十九岁，专做时间轴，能从一张票根里看出矛盾；老纪，五十六岁，认识每条巷子的老门牌；阿禾，二十三岁，新来的，负责录入与画图。",
            "委托人姓贺，七十二岁，要找失联三十一年的弟弟。手里只有一张褪色的班车票根，和一个改过三次的门牌。陆行舟把票根摊在桌上，看了很久，说：线还在，只是埋得深。走吧，从这一寸往下挖。",
        ],
        "preface": [
            "寻迹这行当，靠的不是灵光一现，是把每一寸能看见的东西都记下来：票面、时间、门牌、口述、天气、谁在什么场。记全了，再一条条对；对不上的地方，往往就是线埋着的那一处。",
            "这本书不写惊心的追捕，写的是翻册子、对时刻表、走同一条巷子三遍、把一张写错的记录当众划掉。写的是一群人怎么在几乎要断的时候，肯回头再核一遍。",
            "五卷十五章，从一张票根写起，写到跨过一条江、写到千里之外的一张回执，写到最后一卷把线收进册子。线收起来了，人还在，这就够了。",
            "书中人物、地名、机构、票据全为虚构；若与现实中某人某物同名，纯属巧合。他们做的每一件事，都只为把断掉的来由接上，不为别的。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
