"""诺章集十部 第 4 部《山河一日还》· 高铁行当 · 四卷十二章。

清单口径：只取《诺章集 v2.0.0》第 04 部书名与预估字数 70,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
「一日还」为公共语汇，仅取「当天往返」之意，不涉任何原著题名、人物与情节。

章稿体例：一章一文件（`b04cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙六声部（依《书体·协叙文》多声部契约）：
  - `b04x1..x3.py`   EXTRA「窗」：写沿线窗外那些不在名册上的人与物
  - `b04n01..n12.py` EXTRA「档」「线」：站名档 / 工务记录，一章一文件
  - `b04m01..m06.py` EXTRA「补」：开通以后那些东西的下落与余音
  - `b04k01..k08.py` EXTRA「续」：第二年、第三年与后来人接手后的下落
  - `b04z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b04front..6.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十二章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 12
PLANNED_HAN = 70_000

_EXTRA_MODULES: tuple[str, ...] = (
    "b04x1", "b04x2", "b04x3",
    "b04n01", "b04n02", "b04n03", "b04n04", "b04n05", "b04n06",
    "b04n07", "b04n08", "b04n09", "b04n10", "b04n11", "b04n12",
    "b04m01", "b04m02", "b04m03", "b04m04", "b04m05", "b04m06",
    "b04k01", "b04k02", "b04k03", "b04k04", "b04k05", "b04k06", "b04k07",
    "b04k08",
)
_APPEND_MODULES: tuple[str, ...] = ("b04z1",)
_FRONT_MODULES: tuple[str, ...] = (
    "b04front", "b04front2", "b04front3", "b04front4", "b04front5", "b04front6",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b04c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《山河一日还》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《山河一日还》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
                if secs[j][0].startswith(("间 · ", "窗 · ", "档 · ", "线 · ", "补 · ", "续 · ")):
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
    "seq": 4,
    "id": "book20261202_60",
    "ordinal": 71,
    "title": "山河一日还",
    "subtitle_en": "One Day, There and Back Across the Hills",
    "subtitle_cn": "山河一日还：沅岭线满图试运行末日，一对当天往返的确认车",
    "genre": "高铁行当 · 长篇",
    "scale_ref": "题名刻度约 70,000 汉字 → 本书 4 卷 12 章",
    "position": "一条新线开通前最后一次满图试运行，一对当天往返的确认车，把沿线的人与一个撤掉的站名接住",
    "tagline": "山河没动　是人在一天里走了一个来回",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "skyline",
    "palette": {
        "paper": [16, 26, 30],
        "ink": [236, 242, 238],
        "mid": [104, 138, 132],
        "accent": [214, 158, 92],
        "seal": "还",
        "bg1": [10, 18, 22],
        "bg2": [24, 40, 38],
        "primary": [214, 158, 92],
        "text": [238, 244, 240],
    },
    "volumes": [
        ["01-卷一_发", "卷一 · 发"],
        ["02-卷二_过", "卷二 · 过"],
        ["03-卷三_到", "卷三 · 到"],
        ["04-卷四_还", "卷四 · 还"],
    ],
    "front": {
        "opening": [
            "这本书写的是一趟不卖票的车。沅岭线满图试运行最后一天，Q-01 早上六点十二从滨海东发出，中午十一点四十八到沅岭南，下午两点二十原车折回，晚上八点零六回到滨海东。六百一十二公里，四十七座隧道，十九座谷桥，一天走一个来回。",
            "车上有四十一个人：工务、信号、供电、客运、沿线九站的人，还有一位带了二十三个孩子的乡村教师。名册十栏，四十一个序号，一个不多。可第五十行底下压着一页没编号的空白，页脚有一个铅笔点，极轻。",
            "旧站「半坡」并进了沅岭南，运行图上撤了名。最后一任邵站长抄了两年值班日志，当天带一册蓝布封的手抄本和一面一米二长、四十宽的木站牌上车，说要送到新站的陈列墙。玻璃罩都订好了，就等这面牌。",
            "乔砚秋做了二十九年桥隧工，进过三十九座洞，这是他头一回坐自己修的线。俞阿婆七十九，家在第四十一号隧道上方的垭口，征地时没搬，因为老屋那块地不在红线里。她不在名册上，可站台隔离带外头，有人看见她站到车开。",
        ],
        "preface": [
            "高铁这行讲究一个字：准。准到时分，准到里程，准到一分不差。可这本书不写准，写准底下那些数不清的东西：站名撤了以后谁还叫着旧名，一面木牌该写「一面」还是写一米二乘四十，坡上两个巡道的人影要不要记进页脚。",
            "满图试运行是按正式运行图跑，一站不跳，车上没有旅客。规程里没有「送站」这一项，可末日这天站台上总会多站几个人，拎保温桶的、拿一叠没交出去的表的，站在隔离带外头，不越线，也不散。带子一米，一米外的事不进任何单子。",
            "名册十栏有四条硬填法：序号不跳号，单位不写简称，随行物要能数清，事由无人说明时空着。四条之外全是软的，软的地方靠页脚半行字兜着。郦声入行四年，换过三版册子，每版多两栏，多的那两栏都是给说不清的事留的。",
            "四卷十二章，从六点十二滨海东十一道写起，写到二十点零六回到原处，中间下过一阵雨、临时停过三分钟、过了一座没编号的旧站。山河没动，是人在一天里走了一个来回；走完了，名册补记页上那个铅笔点也没擦。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
