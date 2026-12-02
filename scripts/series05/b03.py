"""诺章集十部 第 3 部《霓虹照夜行》· 城市夜行 · 四卷十二章。

清单口径：只取《诺章集 v2.0.0》第 03 部书名与预估字数 65,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。

章稿体例：一章一文件（`b03cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙四声部（依《书体·协叙文》多声部契约）：
  - `b03x1..x3.py`   EXTRA「灯下」：写夜里还亮着灯的那些铺子与人
  - `b03n01..n12.py` EXTRA「班」「档」：白班调度一侧 / 台账编号来路，一章一文件
  - `b03m01..m07.py` EXTRA「补」：换灯以后那些东西的下落与余音
  - `b03z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b03front..6.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十二章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 12
PLANNED_HAN = 65_000

_EXTRA_MODULES = (
    "b03x1", "b03x2", "b03x3",
    "b03n01", "b03n02", "b03n03", "b03n04", "b03n05", "b03n06",
    "b03n07", "b03n08", "b03n09", "b03n10", "b03n11", "b03n12",
    "b03m01", "b03m02", "b03m03", "b03m04", "b03m05", "b03m06", "b03m07",
)
_APPEND_MODULES = ("b03z1",)
_FRONT_MODULES = (
    "b03front", "b03front2", "b03front3", "b03front4", "b03front5", "b03front6",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b03c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《霓虹照夜行》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《霓虹照夜行》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
                if secs[j][0].startswith(("间 · ", "灯下 · ", "班 · ", "档 · ", "补 · ")):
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
    "seq": 3,
    "id": "book20261202_59",
    "ordinal": 70,
    "title": "霓虹照夜行",
    "subtitle_en": "Neon Lights the Night Walk",
    "subtitle_cn": "霓虹照夜行：一条老街，一百零八盏灯，最后一班夜巡",
    "genre": "城市夜行 · 长篇",
    "scale_ref": "题名刻度约 65,000 汉字 → 本书 4 卷 12 章",
    "position": "一条老街要整体换灯，一个做了三十年的巡灯工交出最后一班",
    "tagline": "灯不是照路的　是照着夜里还在走的人",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "street",
    "palette": {
        "paper": [14, 18, 26],
        "ink": [232, 238, 244],
        "mid": [96, 112, 140],
        "accent": [214, 120, 150],
        "seal": "霓",
        "bg1": [10, 12, 20],
        "bg2": [26, 20, 40],
        "primary": [214, 120, 150],
        "text": [238, 240, 248],
    },
    "volumes": [
        ["01-卷一_亮着", "卷一 · 亮着"],
        ["02-卷二_暗处", "卷二 · 暗处"],
        ["03-卷三_照见", "卷三 · 照见"],
        ["04-卷四_天亮", "卷四 · 天亮"],
    ],
    "front": {
        "opening": [
            "这本书写的是一条街的灯。灯市街，从东头牌坊到西头桥口，"
            "一共一百零八盏：路灯四十六、招牌五十二、剩下十盏是屋檐下"
            "没人报修、也没人拆的旧灯。秋末要整体换一遍，换完这一条街"
            "就亮成一个样了。",
            "闻樾是夜班巡检工，开一辆带升降斗的小货车。"
            "傅长明做了三十年巡灯，这是他最后一班。两个人从十九点"
            "走到天亮，修了七处不亮，爬了两次升降斗，"
            "在一块不肯换的旧招牌底下站了很久。",
            "事情只有这么一件。可这本书不写灯怎么亮，"
            "写灯底下那些还没回家的人：糖水铺的冼姨、修表的老阚、"
            "便利店夜班的小郗、代驾的麦师傅、烤红薯的老蔺，"
            "还有一只每天准时从桥口走过、留下一串爪印的猫。",
            "傅长明说，灯不是照路的，是照着夜里还在走的人。"
            "这句话他没写进任何交接单。闻樾后来也没写，"
            "只在最后一夜把那块旧霓虹修好，没换。",
        ],
        "preface": [
            "城市夜景照明这行，讲究一个字：等。等天黑透了才看得清哪盏不亮，"
            "等铺子打烊了才敢升斗，等雨停了才知道是哪一段线进了水。"
            "白班的人管装，夜班的人管认——认哪盏是坏的，"
            "认哪盏只是被树挡了，认哪盏其实好着、只是没人抬头看。",
            "闻樾三十四岁，干这行第六年。他学的是把一条街拆成一盏一盏，"
            "编号、测电压、记台账。到了灯市街他才发现，"
            "有人先用一整套说不出口的东西把这条街筛了一遍："
            "哪盏底下有人歇脚，哪盏底下有人等人，哪盏坏了会有人打电话来催，"
            "哪盏坏了三天也没人提。筛剩下的才交给编号。",
            "傅长明教他的头一句话不是怎么查线，是怎么记："
            "「你今晚看见的，得让明年冬天接你班的人敢照着去修。"
            "写不准不要紧，写不清要命。」这话跟九四年一本蓝皮册子"
            "第一页上的话是一个道理，可两个人隔着两百公里，谁也不认识谁。",
            "四卷十二章，从十九点交班、几栋楼上一排横招牌写起，"
            "写到天亮时一只猫走过去，地上一串爪印。"
            "中间有一场雨、一次断电、一块不肯换的旧霓虹，"
            "和一盏到今天也没报修、也没拆的屋檐灯。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
