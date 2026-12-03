"""诺章集十部 第 8 部《千灯引》· 无人机 · 四卷十二章。

清单口径：只取《诺章集 v2.0.0》第 08 部书名与预估字数 50,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
「千灯」只取「夜空中许多灯光」的公共意象；「引」取「牵引、引导」，
不涉任何既有作品的人物、品牌、机型与情节。

章稿体例：一章一文件（`b08cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙六声部：
  - `b08x1..x3.py`   EXTRA「灯」：灯之外的灯——灯塔、窗灯、航灯
  - `b08n01..n12.py` EXTRA「档」：一次飞行一张记录卡，一章一文件
  - `b08m01..m03.py` EXTRA「防」：飞行前的三次较真
  - `b08k01..k04.py` EXTRA「续」：一年以后，人与灯的后续
  - `b08z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b08front..4.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十二章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 12
PLANNED_HAN = 50_000

_EXTRA_MODULES: tuple[str, ...] = (
    "b08x1", "b08x2", "b08x3",
    *(f"b08n{n:02d}" for n in range(1, 13)),
    "b08m01", "b08m02", "b08m03",
    "b08k01", "b08k02", "b08k03", "b08k04",
)
_APPEND_MODULES: tuple[str, ...] = ("b08z1",)
_FRONT_MODULES: tuple[str, ...] = (
    "b08front", "b08front2", "b08front3", "b08front4",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b08c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《千灯引》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《千灯引》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
                if secs[j][0].startswith(("灯 · ", "档 · ", "防 · ", "续 · ", "余 · ")):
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
    "seq": 8,
    "id": "book20261202_64",
    "ordinal": 75,
    "title": "千灯引",
    "subtitle_en": "A Thousand Lights",
    "subtitle_cn": "千灯引：一盏灯在天上，一群人在地上",
    "genre": "无人机 · 长篇",
    "scale_ref": "题名刻度约 50,000 汉字 → 本书 4 卷 12 章",
    "position": "一座沿海城的汛期，一支无人机救援队把一千盏灯引到该去的地方",
    "tagline": "天上一盏灯　地上一双手",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "drone",
    "palette": {
        "paper": [16, 26, 28],
        "ink": [232, 246, 244],
        "mid": [72, 132, 132],
        "accent": [96, 208, 184],
        "seal": "灯",
        "bg1": [10, 18, 20],
        "bg2": [20, 44, 46],
        "primary": [96, 208, 184],
        "text": [236, 250, 246],
    },
    "volumes": [
        ["01-卷一_灯", "卷一 · 灯"],
        ["02-卷二_飞", "卷二 · 飞"],
        ["03-卷三_雨", "卷三 · 雨"],
        ["04-卷四_引", "卷四 · 引"],
    ],
    "front": {
        "opening": [
            "这本书写的是天上的灯。澜城靠海，每年汛期都有台风。风来了，电会断，路会淹，人会被困在水里。这时候，天上的灯最管用——无人机飞过去，把灯光照到屋顶，把镜头传回地面，把物资送到手边。",
            "带队的是秦引，三十四岁，无人机救援队队长。他不爱说话，起飞前会绕着飞机走一圈，看螺旋桨、看电池、看云图。他说：「天上的灯，靠地上的手。」",
            "队里还有叶澜，二十六岁，飞手，手稳；老周，四十八岁，机修，能把坏掉的飞机修好；小柯，二十二岁，通信员，能把一个求救信号从杂音里挑出来。四个人，一双手在天上，三双手在地上。",
            "汛期来的那天，气象台说有台风。秦引看着云图，说：「今晚会有人被困。」他要的不是新闻，是一个个具体的人——住在哪儿、几口人、屋顶能不能站。他说：灯要引到该去的地方。",
        ],
        "preface": [
            "无人机这东西，看着轻，飞起来沉。它身上带着摄像头、探照灯、喊话器、救生绳，还有一整条地面上的链——飞手、机修、通信、指挥。天上的一盏灯，连着地上很多双手。",
            "这本书不写宏大的救灾场面，写的是起飞前的检查、雨里的信号、电池的温度、一次没有飞成的任务。写的是一群人怎么在台风夜里，把灯一盏一盏引到该去的地方。",
            "四卷十二章，从一次普通的夜巡写起，写到台风登陆的那一夜，写到最后一盏灯灭掉、天亮。灯灭了，人还在，这就够了。",
            "澜城是虚构的城，这支救援队是虚构的队。书里的人若与现实中某人同名，纯属巧合。他们做的每一件事，都只为把光送到黑的地方。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
