"""诺章集十部 第 7 部《芯剑》· 芯片工程 · 五卷十六章。

清单口径：只取《诺章集 v2.0.0》第 07 部书名与预估字数 85,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
「芯剑」只取「芯片如剑、千锤百炼出鞘」的公共意象，
不涉任何既有作品的人物、品牌、产品型号与情节。

章稿体例：一章一文件（`b07cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙六声部：
  - `b07x1..x4.py`   EXTRA「芯」：芯片之外的芯——父亲的手表、母亲的针脚、旧收音机
  - `b07n01..n16.py` EXTRA「档」：一次验证一张卡，一章一文件
  - `b07m01..m03.py` EXTRA「防」：设计评审中的三次较真
  - `b07k01..k04.py` EXTRA「续」：流片一年以后，人与芯的后续
  - `b07z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b07front..4.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十六章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 16
PLANNED_HAN = 85_000

_EXTRA_MODULES: tuple[str, ...] = (
    "b07x1", "b07x2", "b07x3", "b07x4",
    *(f"b07n{n:02d}" for n in range(1, 17)),
    "b07m01", "b07m02", "b07m03",
    "b07k01", "b07k02", "b07k03", "b07k04",
)
_APPEND_MODULES: tuple[str, ...] = ("b07z1",)
_FRONT_MODULES: tuple[str, ...] = (
    "b07front", "b07front2", "b07front3", "b07front4",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b07c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《芯剑》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《芯剑》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
                if secs[j][0].startswith(("芯 · ", "档 · ", "防 · ", "续 · ", "余 · ")):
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
    "seq": 7,
    "id": "book20261202_63",
    "ordinal": 74,
    "title": "芯剑",
    "subtitle_en": "The Silicon Blade",
    "subtitle_cn": "芯剑：一粒砂子走完的路，一群人守到天亮",
    "genre": "芯片工程 · 长篇",
    "scale_ref": "题名刻度约 85,000 汉字 → 本书 5 卷 16 章",
    "position": "一颗车规级控制芯片从立项到点亮的十九个月，一群工程师把一粒砂子磨成剑",
    "tagline": "砂不说话　人替它说",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "subsea",
    "palette": {
        "paper": [18, 24, 34],
        "ink": [230, 240, 250],
        "mid": [86, 124, 164],
        "accent": [92, 176, 208],
        "seal": "砂",
        "bg1": [10, 15, 24],
        "bg2": [24, 38, 56],
        "primary": [92, 176, 208],
        "text": [234, 244, 252],
    },
    "volumes": [
        ["01-卷一_立项", "卷一 · 立项"],
        ["02-卷二_落笔", "卷二 · 落笔"],
        ["03-卷三_较真", "卷三 · 较真"],
        ["04-卷四_流片", "卷四 · 流片"],
        ["05-卷五_点亮", "卷五 · 点亮"],
    ],
    "front": {
        "opening": [
            "这本书写的是一颗芯片。它从一粒砂子开始，走十九个月，最后装进一辆车里。走完这段路，它没有名字，只有一个编号；可为了这个编号，一群人把十九个月熬成了几百个日夜。",
            "领队的是顾衡，四十二岁，首席验证工程师。他的工作是在芯片流片之前，把所有的错找出来——找一个错，省一次流片；省一次流片，省几百万元和三个月。他说：「验证不是证明它对，是证明它不会错。」",
            "设计负责人叫陆霁，三十二岁，写代码很快，改代码更快。老总工贺铮六十岁，快退休了，随身带一只旧计算器。新人方屿二十四岁，入职第一天把会议室的门牌看成了寄存器地址。",
            "他们做的是一颗车规级的控制芯片——一颗管着刹车、转向和灯的芯片。车规的意思不是「高级」，是「不能错」。一颗芯片错了，可能是一辆车出了问题。所以他们较真，较到连一个时钟周期都不放过。",
        ],
        "preface": [
            "芯片是看不见的东西。它小到看不见，错也看不见。工程师每天面对的，是一堆波形、一张时序报告、一段断言。这些纸上的东西，最后变成一辆车里那个会思考的黑块。中间隔着十九个月，隔着几百次失败。",
            "这本书不写宏大的产业叙事，写的是一次评审上的争吵、一段测了两周才复现的错误、一只用了二十年的计算器、一个新人犯的错和老总工的一句「再看看」。写的是一群人怎么把看不见的东西，做到看得见的可靠。",
            "五卷十六章，从立项写起，写到第一次流片失败，写到第二次点亮成功，写到芯片装上车、车开出厂门。砂子走过的路，和人走过的路，在这一本书里是同一条。",
            "澜城是虚构的城，溯源微电子是虚构的公司，这颗芯片没有型号、没有流片厂的名字、没有客户的名字。书里的人若与现实中某人同名，纯属巧合。他们做的每一件事，都只为把一粒砂子，磨成一把不出鞘的剑。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
