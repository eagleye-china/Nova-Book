"""诺章集十部 第 6 部《执焰者》· 消防救援 · 四卷十二章。

清单口径：只取《诺章集 v2.0.0》第 06 部书名与预估字数 60,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
「执焰」只取「与火打交道、把人从火里带出来」的公共语汇，不涉任何既有作品的
人物、门派、口号与情节。

章稿体例：一章一文件（`b06cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙六声部（依《书体·协叙文》多声部契约）：
  - `b06x1..x3.py`   EXTRA「焰」：火场之外的火——焊枪、灶火、灯芯
  - `b06n01..n12.py` EXTRA「档」：一次出警一张记录卡，一章一文件
  - `b06m01..m03.py` EXTRA「防」：防火检查中的三桩小事
  - `b06k01..k04.py` EXTRA「续」：一年以后，人与火的后续
  - `b06z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b06front..4.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十二章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 12
PLANNED_HAN = 60_000

_EXTRA_MODULES: tuple[str, ...] = (
    "b06x1", "b06x2", "b06x3",
    "b06n01", "b06n02", "b06n03", "b06n04", "b06n05", "b06n06",
    "b06n07", "b06n08", "b06n09", "b06n10", "b06n11", "b06n12",
    "b06m01", "b06m02", "b06m03",
    "b06k01", "b06k02", "b06k03", "b06k04",
)
_APPEND_MODULES: tuple[str, ...] = ("b06z1",)
_FRONT_MODULES: tuple[str, ...] = (
    "b06front", "b06front2", "b06front3", "b06front4",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b06c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《执焰者》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《执焰者》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
                if secs[j][0].startswith(("焰 · ", "档 · ", "防 · ", "续 · ", "余 · ")):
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
    "seq": 6,
    "id": "book20261202_62",
    "ordinal": 73,
    "title": "执焰者",
    "subtitle_en": "The Flame Bearer",
    "subtitle_cn": "执焰者：一座城的火，一群守火的人",
    "genre": "消防救援 · 长篇",
    "scale_ref": "题名刻度约 60,000 汉字 → 本书 4 卷 12 章",
    "position": "老城区庆云里改造前的最后一个雨季，一座特勤站把一场火与一桩旧账送到天亮",
    "tagline": "火不认人　人认得火",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "forge",
    "palette": {
        "paper": [30, 24, 22],
        "ink": [246, 238, 224],
        "mid": [160, 96, 68],
        "accent": [222, 112, 56],
        "seal": "焰",
        "bg1": [22, 16, 14],
        "bg2": [50, 28, 22],
        "primary": [222, 112, 56],
        "text": [248, 240, 228],
    },
    "volumes": [
        ["01-卷一_起", "卷一 · 起"],
        ["02-卷二_燃", "卷二 · 燃"],
        ["03-卷三_灼", "卷三 · 灼"],
        ["04-卷四_烬", "卷四 · 烬"],
    ],
    "front": {
        "opening": [
            "这本书写的是一座城里的火。澜城的雨季从三月开始，老城区的电线在潮气里发软，墙皮一片片往下掉。临江特勤站的警铃一天响三四次，多数是小的：一只猫卡在雨棚上，一户人家的插座冒了烟，一车货物的味道不对。",
            "带队的是沈砚，三十六岁，副站长，现场指挥。他进火场前会先看风向、看烟色、看楼道的宽度，看完了才抬手。他左手腕上有一道旧疤，是十年前留下的，天阴的时候会发紧。他不用这只手扣水枪。",
            "站长罗岐四十九岁，还有八个月退休。他有一个旧水壶，搪瓷的，掉了漆，每天出警回来先擦壶，再写记录。新兵孟小满下队三个月，怕火，但更怕别人看出他怕火。通信员曲直接警时能把一个报警人的话逐字复述下来，一个字不改。",
            "庆云里要拆。公告贴出来那天，没人想到这会牵出一桩十年前的旧账。一个叫周予的少年，在每一次火场外面举着手机拍——他父亲死在十年前的那场夜里，他一直觉得，消防员来晚了。",
        ],
        "preface": [
            "火这东西，不讲道理，但讲脾气。干柴烈，湿柴慢，密闭的屋子会突然回头，开一扇窗有时比泼一车水更有用。老消防员说，你不是在灭火，你是在跟火谈一件事：把人先放出来。",
            "这本书不写英雄的姿势，写的是手套里的汗、水带上的泥、记录卡上那一行时间和地点。写的是一群人怎么在一次次出警里把彼此记住，怎么在退休前的最后八个月里，把手上的东西交出去。",
            "四卷十二章，从一场半夜的车棚火写起，写到雨季尽头的一场大火，写到老站长把那只旧水壶交给接棒的人。火灭了，人还在，这就够了。执焰不是不怕火，是知道火什么时候会让路。",
            "澜城是虚构的城，庆云里是虚构的巷子，临江特勤站也是虚构的站。书里的人若与现实中某人同名，纯属巧合。他们做的每一件事，都只为把一条命从烟里带出来。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
