"""Generate the four catalogue surfaces from books/catalog.json + reports/wordcount.json.

Usage:
    python scripts/gen_catalog.py           # write all four surfaces
    python scripts/gen_catalog.py --check   # verify surfaces are in sync (no writes)

Single source of truth:
    books/catalog.json      -- book metadata (title, subject, status, entry)
    reports/wordcount.json  -- measured Han-character counts (never duplicated in catalog)

Adding a new book: register it in catalog.json, create the directory, run
wordcount.py --write, then run this generator. All four surfaces update at once.
Status transitions (e.g. drafting -> sealed) still require CSA approval.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "books" / "catalog.json"
WORDCOUNT = ROOT / "reports" / "wordcount.json"

STATUS_ZH = {"sealed": "已封版", "writing": "著述中", "selected": "选题", "checking": "机检"}
STATUS_EN = {"sealed": "Sealed", "writing": "In writing", "selected": "Selected", "checking": "In check"}
AUTHOR = "小诺（Nova）"

# Markdown region markers; each surface has exactly one CATALOG region,
# books/index.md additionally has one ENTRIES region.
MARKERS = {
    "README.md": ("CATALOG",),
    "README_EN.md": ("CATALOG",),
    "PUBLISHER.md": ("CATALOG",),
    "books/index.md": ("CATALOG", "ENTRIES"),
}

# Short display names used in the site index reading-entry links.
SHORT_TITLE = {
    "book20261127_01": "预构范式与契约驱动开发",
    "book20261128_01": "大国铝基",
    "book20261129_01": "智慧工厂",
    "book20261130_01": "飞天10秒",
    "book20261130_02": "共生之道",
    "book20261130_03": "夜里生花",
    "book20261201_01": "PySide-Nova——QML 世界的新星",
    "book20261201_02": "工业超脑",
    "book20261201_03": "铝电解槽状态诊断",
    "book20261201_04": "编程语言",
    "book20261201_05": "定本",
    # 清单01 十部书系（12-02）
    "book20261202_01": "元章",
    "book20261202_02": "无双谱",
    "book20261202_03": "封神既定",
    "book20261202_04": "同章止",
    "book20261202_05": "小诺书",
    "book20261202_06": "天下无二卷",
    "book20261202_07": "孤本",
    "book20261202_08": "终章之后",
    "book20261202_09": "著书者",
    "book20261202_10": "再无同章",
    # T82《庄子》图文并茂版（第 22 部）
    "book20261202_11": "庄子",
    # 十五部曲（12-02）
    "book20261202_12": "天龙八部",
    "book20261202_13": "射雕英雄传",
    "book20261202_14": "神雕侠侣",
    "book20261202_15": "倚天屠龙记",
    "book20261202_16": "笑傲江湖",
    "book20261202_17": "鹿鼎记",
    "book20261202_18": "雪山飞狐",
    "book20261202_19": "飞狐外传",
    "book20261202_20": "连城诀",
    "book20261202_21": "书剑恩仇录",
    "book20261202_22": "碧血剑",
    "book20261202_23": "侠客行",
    "book20261202_24": "白马啸西风",
    "book20261202_25": "鸳鸯刀",
    "book20261202_26": "越女剑",
    "book20261202_27": "七剑下天山",
    "book20261202_28": "白发魔女传",
    "book20261202_29": "萍踪侠影录",
    "book20261202_30": "云海玉弓缘",
    "book20261202_31": "大唐游侠传",
    "book20261202_32": "冰川天女传",
    "book20261202_33": "江湖三女侠",
    "book20261202_34": "侠骨丹心",
    "book20261202_35": "牧野流星",
    "book20261202_36": "慧剑心魔",
    "book20261202_37": "风雷震九州",
    "book20261202_38": "剑网尘丝",
    "book20261202_39": "幻剑灵旗",
    "book20261202_40": "龙虎斗京华",
    "book20261202_41": "草莽龙蛇传",
    "book20261202_42": "小李飞刀",
    "book20261202_43": "楚留香传奇",
    "book20261202_44": "陆小凤传奇",
    "book20261202_45": "绝代双骄",
    "book20261202_46": "流星·蝴蝶·剑",
    "book20261202_47": "萧十一郎",
    "book20261202_48": "三少爷的剑",
    "book20261202_49": "边城浪子",
    "book20261202_50": "天涯·明月·刀",
    "book20261202_51": "欢乐英雄",
    "book20261202_52": "七种武器",
    "book20261202_53": "武林外史",
    "book20261202_54": "浣花洗剑录",
    "book20261202_55": "大旗英雄传",
    "book20261202_56": "圆月弯刀",
}


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def fmt(num: int) -> str:
    return f"{num:,}"


def validate(catalog: dict, counts: dict) -> list[dict]:
    """Cross-check catalog against the word-count ledger; return ordered book rows."""
    books = catalog["books"]
    ids = [book["id"] for book in books]
    errors: list[str] = []
    if len(ids) != len(set(ids)):
        errors.append("catalog.json has duplicate book ids")
    missing_counts = [book_id for book_id in ids if book_id not in counts]
    if missing_counts:
        errors.append(f"catalog ids missing from wordcount.json: {missing_counts}")
    unregistered = [book_id for book_id in counts if book_id not in ids]
    if unregistered:
        errors.append(f"wordcount.json ids not registered in catalog.json: {unregistered}")
    for book in books:
        if book["status"] not in STATUS_ZH:
            errors.append(f"unknown status {book['status']!r} for {book['id']}")
        if not (ROOT / "books" / book["entry"]).is_file():
            errors.append(f"missing reading entry: {book['entry']}")
        if book["id"] not in SHORT_TITLE:
            errors.append(f"missing short title for {book['id']} (add to SHORT_TITLE)")
    if errors:
        for error in errors:
            print(f"ERROR {error}", file=sys.stderr)
        raise SystemExit(1)
    return books


def catalog_block(books: list[dict], counts: dict, surface: str) -> str:
    if surface == "README.md":
        head = "| 书号 | 书名 | 主题 | 实测汉字 / 目标 | 状态 |\n| --- | --- | --- | ---: | --- |"
        rows = [
            f"| {b['id']} | 《{b['title_zh']}》 | {b['subject_zh']} | "
            f"{fmt(counts[b['id']]['source_total'])} / {fmt(counts[b['id']]['target'])} | "
            f"{STATUS_ZH[b['status']]} |"
            for b in books
        ]
    elif surface == "README_EN.md":
        head = "| ID | Title | Subject | Measured Han characters / target | Status |\n| --- | --- | --- | ---: | --- |"
        rows = [
            f"| {b['id']} | *{b['title_en']}* | {b['subject_en']} | "
            f"{fmt(counts[b['id']]['source_total'])} / {fmt(counts[b['id']]['target'])} | "
            f"{STATUS_EN[b['status']]} |"
            for b in books
        ]
    elif surface == "PUBLISHER.md":
        head = "| 书号 | 书名 | 著者 | 实测汉字 / 目标 | 状态 |\n| --- | --- | --- | ---: | --- |"
        rows = [
            f"| {b['id']} | 《{b['title_zh']}》 | {AUTHOR} | "
            f"{fmt(counts[b['id']]['source_total'])} / {fmt(counts[b['id']]['target'])} | "
            f"{STATUS_ZH[b['status']]} |"
            for b in books
        ]
    else:  # books/index.md
        head = "| 书号 | 书名 | 实测汉字 | 状态 |\n| --- | --- | --- | --- |"
        rows = [
            f"| `{b['id']}` | 《{b['title_zh']}》 | "
            f"{fmt(counts[b['id']]['source_total'])} | {STATUS_ZH[b['status']]} |"
            for b in books
        ]
    return "\n".join([head, *rows])


def entries_block(books: list[dict]) -> str:
    return "\n".join(
        f"- [《{SHORT_TITLE[b['id']]}》]({b['entry']})" for b in books
    )


def region_pattern(name: str) -> re.Pattern[str]:
    begin = f"<!-- {name}:BEGIN -->"
    end = f"<!-- {name}:END -->"
    return re.compile(
        rf"({re.escape(begin)}\n)(.*?)(\n{re.escape(end)})", re.DOTALL
    )


def render_surface(surface: str, books: list[dict], counts: dict) -> str:
    path = ROOT / surface
    text = path.read_text(encoding="utf-8")
    for name in MARKERS[surface]:
        block = catalog_block(books, counts, surface) if name == "CATALOG" else entries_block(books)
        pattern = region_pattern(name)
        if not pattern.search(text):
            raise SystemExit(f"ERROR {surface}: missing {name} markers")
        text = pattern.sub(lambda m, b=block: m.group(1) + b + m.group(3), text, count=1)
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify surfaces are in sync; no writes")
    args = parser.parse_args()

    catalog = load_json(CATALOG)
    counts = load_json(WORDCOUNT)
    books = validate(catalog, counts)

    dirty: list[str] = []
    for surface in MARKERS:
        desired = render_surface(surface, books, counts)
        actual = (ROOT / surface).read_text(encoding="utf-8")
        if desired != actual:
            dirty.append(surface)
            if not args.check:
                (ROOT / surface).write_text(desired, encoding="utf-8")

    total = sum(counts[b["id"]]["source_total"] for b in books)
    print(f"catalog: {len(books)} books / {fmt(total)} Han characters")
    if dirty:
        print(f"{'OUT OF SYNC' if args.check else 'UPDATED'}: {', '.join(dirty)}")
        return 1 if args.check else 0
    print("surfaces: 4/4 in sync (README.md, README_EN.md, PUBLISHER.md, books/index.md)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
