"""诺章集十部 第 5 部《一碗江湖》· 市井饮食 · 四卷十二章。

清单口径：只取《诺章集 v2.0.0》第 05 部书名与预估字数 55,000（目标下限）；
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射。
「江湖」只取「街坊往来、人情往来」的公共语汇，不涉任何既有作品的门派、人物与情节。

章稿体例：一章一文件（`b05cMM.py`，各导出 `CHAPTER`），按文件序自动装配。
`PLANNED_CHAPTERS` 是硬闸：章稿不齐一律拒绝渲染——**半成品不入库**。

协叙六声部（依《书体·协叙文》多声部契约）：
  - `b05x1..x3.py`   EXTRA「灶」：写灶台边上的旧物与旧人，与主章不同时空
  - `b05n01..n12.py` EXTRA「账」：一天的水电气、进货单、赊账页，一章一文件
  - `b05m01..m03.py` EXTRA「补」：搬迁以后那些东西的下落与余音
  - `b05k01..k04.py` EXTRA「续」：第二年、第三年与后来人接手后的下落
  - `b05z1.py`       APPEND「余绪」：续到章末最后一个插叙节末尾，不新增节数
  - `b05front..4.py` PREFACE_EXTRA：卷首十八篇附录，并入 front.preface
十二章主稿逐字不动；插叙一律插在末节之前，保持章节页五段顺序。
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path

PLANNED_CHAPTERS = 12
PLANNED_HAN = 55_000

_EXTRA_MODULES: tuple[str, ...] = (
    "b05x1", "b05x2", "b05x3",
    "b05n01", "b05n02", "b05n03", "b05n04", "b05n05", "b05n06",
    "b05n07", "b05n08", "b05n09", "b05n10", "b05n11", "b05n12",
    "b05m01", "b05m02", "b05m03",
    "b05k01", "b05k02", "b05k03", "b05k04",
)
_APPEND_MODULES: tuple[str, ...] = ("b05z1",)
_FRONT_MODULES: tuple[str, ...] = (
    "b05front", "b05front2", "b05front3", "b05front4",
)


def _load_chapters() -> list[dict]:
    pkg = __package__
    files = sorted(Path(__file__).resolve().parent.glob("b05c[0-9][0-9].py"))
    chapters = [import_module(f"{pkg}.{p.stem}").CHAPTER for p in files]
    chapters.sort(key=lambda ch: ch["no"])
    if [ch["no"] for ch in chapters] != list(range(1, len(chapters) + 1)):
        raise SystemExit("[FAIL] 《一碗江湖》章号不连续（法源链悬空）")
    if len(chapters) < PLANNED_CHAPTERS:
        raise SystemExit(
            f"[FAIL] 《一碗江湖》章稿 {len(chapters)}/{PLANNED_CHAPTERS} 章，"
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
                if secs[j][0].startswith(("间 · ", "灶 · ", "账 · ", "补 · ", "续 · ", "余 · ")):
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
    "seq": 5,
    "id": "book20261202_61",
    "ordinal": 72,
    "title": "一碗江湖",
    "subtitle_en": "A Bowl of the World",
    "subtitle_cn": "一碗江湖：一条老街，一口老汤，腊月里最后一碗面",
    "genre": "市井饮食 · 长篇",
    "scale_ref": "题名刻度约 55,000 汉字 → 本书 4 卷 12 章",
    "position": "老街拆迁前的最后一个腊月，一家面馆把一口老汤和一群街坊送到年关",
    "tagline": "汤开了二十年　人散了又聚拢",
    "edition": "诺章集十部版 v1.0.0",
    "motif": "kitchen",
    "palette": {
        "paper": [28, 22, 18],
        "ink": [244, 236, 220],
        "mid": [150, 118, 84],
        "accent": [206, 122, 72],
        "seal": "汤",
        "bg1": [20, 16, 14],
        "bg2": [44, 32, 24],
        "primary": [206, 122, 72],
        "text": [246, 240, 228],
    },
    "volumes": [
        ["01-卷一_汤", "卷一 · 汤"],
        ["02-卷二_客", "卷二 · 客"],
        ["03-卷三_账", "卷三 · 账"],
        ["04-卷四_散", "卷四 · 散"],
    ],
    "front": {
        "opening": [
            "这本书写的是一口汤。老街要拆，最后剩一个腊月，面馆的汤每天照旧凌晨三点起锅，晚上九点收火。街坊来吃面，吃的是面上那点东西，也是汤里那点年头。",
            "掌勺的姓陆，街上都叫他陆汤。他不爱说话，一天说不满五十句，多数是对着锅说的。他记性极好，谁能吃辣、谁不能吃葱、谁的胃不好要面软一点，不用吩咐，碗端到面前就是对的。",
            "腊月初八那天，墙上贴了拆迁公告。来吃面的人照旧来，只是话多了些，问的都是同一句：拆了以后，这碗面去哪儿吃。陆汤没答，把汤舀进碗里，像前面二十年里的每一天。",
            "这是街坊往来的江湖：没有刀光，只有一勺热汤；没有门派，只有一碗面的规矩。谁欠了账，谁替谁垫过，谁家孩子考上了学多添一勺辣油，都记在汤里，不记在纸上。",
        ],
        "preface": [
            "面馆这行，讲究一个字：守。汤要守着火候，面要守着筋道，老主顾的口味要守着不改。守字的另一头不是不变，是知道哪一样不能动、哪一样可以随人走。",
            "老街拆迁不是一天的事。头一年传说，半年后丈量，腊月里贴公告，开春动工。中间这段日子，人来吃面的次数多了，说话的声音大了，碗放下的动作慢了。陆汤都看在眼里，一样也没问。",
            "这本书不写宏大的东西，写账本上一笔一笔的赊欠，写灶台边一只豁口的砂锅，写凌晨三点那第一勺撇开的浮沫。写一条街散掉之前，人和人怎么把最后这点热乎劲分完。",
            "四卷十二章，从腊月初八的公告写起，写到年三十最后一碗面，写到开春面馆搬去城东。汤没变，盛汤的碗换了新的，端碗的人还是那几个。江湖不大，一碗那么大。",
        ] + _front_extra(),
    },
    "chapters": _load_chapters(),
}
