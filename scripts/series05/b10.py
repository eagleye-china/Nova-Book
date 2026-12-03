"""诺章集十部 第 10 部《银针渡厄》· 中医急诊 · 四卷十二章。

清单口径：只取《诺章集 v2.0.0》第 10 部书名与预估字数 45,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
「银针」只取「一枚细针」的公共意象；「渡厄」取「陪人渡过最险那一夜」，
不涉任何既有作品的人物、机构、病例与情节；书中不写具体治法、穴位、剂量与处方，
只写夜间急诊的分诊、守候、复核与交接。

章稿体例：一章一文件（`b10cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙六声部：
  - `b10x1..x3.py`   EXTRA「针」：针之外的针——针盒、灯、脉案册上的线
  - `b10n01..n12.py` EXTRA「档」：一夜一张值守卡，一章一文件
  - `b10m01..m03.py` EXTRA「防」：落针前的三次较真
  - `b10k01..k04.py` EXTRA「续」：一年以后，人与灯的后续
  - `b10z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b10front..4.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十二章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 12
PLANNED_HAN = 45_000

_EXTRA_MODULES: tuple[str, ...] = (
    "b10x1", "b10x2", "b10x3",
    *(f"b10n{n:02d}" for n in range(1, 13)),
    "b10m01", "b10m02", "b10m03",
    "b10k01", "b10k02", "b10k03", "b10k04",
)
_APPEND_MODULES: tuple[str, ...] = ("b10z1",)
_FRONT_MODULES: tuple[str, ...] = (
    "b10front", "b10front2", "b10front3", "b10front4",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b10c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《银针渡厄》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《银针渡厄》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
                if secs[j][0].startswith(("针 · ", "档 · ", "防 · ", "续 · ", "余 · ")):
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
    "seq": 10,
    "id": "book20261202_66",
    "ordinal": 77,
    "title": "银针渡厄",
    "subtitle_en": "The Silver Needle",
    "subtitle_cn": "银针渡厄：一枚针很细，一夜很长",
    "genre": "中医急诊 · 长篇",
    "scale_ref": "题名刻度约 45,000 汉字 → 本书 4 卷 12 章",
    "position": "一间夜里不熄灯的急诊诊室，四个人陪人把最险的几个钟头渡过去",
    "tagline": "针很细　夜很长",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "hospital",
    "palette": {
        "paper": [26, 28, 26],
        "ink": [238, 244, 236],
        "mid": [96, 132, 112],
        "accent": [176, 208, 160],
        "seal": "针",
        "bg1": [14, 20, 18],
        "bg2": [30, 52, 42],
        "primary": [176, 208, 160],
        "text": [240, 248, 238],
    },
    "volumes": [
        ["01-卷一_针", "卷一 · 针"],
        ["02-卷二_辨", "卷二 · 辨"],
        ["03-卷三_厄", "卷三 · 厄"],
        ["04-卷四_渡", "卷四 · 渡"],
    ],
    "front": {
        "opening": [
            "这本书写的是夜里不熄灯的那一间诊室。白天有白天的规矩，夜里是另一套：人来得急，话常常说不全，陪来的人比病人还慌。分诊台第一件事不是治，是把人安顿下来，把该问的问清、该记的记下。",
            "值班的是四个人：程渡，四十四岁，夜间急诊医师，话少，先看人再看症；沈微，三十三岁，针灸师，手上有一只传下来的铜针盒；姜伯，六十一岁，管药柜，认得每一味药材的来处；阿枣，二十二岁，分诊记录员，头一年上夜班。",
            "银针很细，细到放在掌心里几乎看不见。可这一行的人都知道，细不等于轻——一枚针背后，是分诊、是复核、是守候、是交接，是一整夜有人不肯合眼。书名里的「渡」，渡的不是病，是人最险的那几个钟头。",
            "四卷十二章，从一次普通的夜班写起，写到一场暴雨夜里连着来的许多人，写到天亮交班、把针收进盒。灯灭了，人还在，这就够了。",
        ],
        "preface": [
            "中医急诊这行当，写出来最容易走偏成传奇。这本书偏不写传奇，写的是分诊牌怎么翻、脉案册怎么记、一句话为什么要复述一遍、药柜的抽屉为什么必须归位。写的是一群人怎么在慌里把顺序守住。",
            "书里不写具体治法、穴位、剂量与处方，只写夜间诊室的判断与照护：先看人、不凭一症、拿不准就请第二双眼、交接念三样。这些不是医理，是这一行守夜的规矩。",
            "四卷十二章：针、辨、厄、渡。起于一枚针盒，终于天亮收针。中间隔着一场雨、一次几乎误判、一本被划过一行的脉案册，和一盏从不关的灯。",
            "书中人物、地名、机构、病例全为虚构；若与现实中某人某物同名，纯属巧合。书中文字不构成任何医疗建议，也不取材、不改编、不影射任何现实事件。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
