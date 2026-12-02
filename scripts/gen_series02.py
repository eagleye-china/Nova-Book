#!/usr/bin/env python3
"""十五部曲著书工厂（清单02）· 15 部当代长篇/中篇/短篇。

法源链::

    scripts/series02/bNN.py        每部书：元数据 + 章节（诗、图、正文）
    scripts/series02/plates02.py   16 种当代场景母题 → 68 幅确定性 SVG 图版
    scripts/series02/build.py      章节渲染器（复制进每部 tools/）
    scripts/series02/make_cover.py 程序化封皮（复制进每部 tools/）
    → books/book20261202_NN/       卷首六篇 + 章节 md + README
    → articles/<id>_AllInOne.md    合订本
    → images/s02-NN-MM.svg         每章一图
    → images/cover<id>.png         每部一封面

清单口径：只取 `book-list002-金庸.md` 的**书名**与**体量刻度**（原书字数量级），
人物、情节、场景、语言全部当代原创，不取材、不改编、不影射任何既有作品。

运行::

    python scripts/gen_series02.py            # 生成全部已就位的书（幂等）
    python scripts/gen_series02.py --check    # 只读幂等校验，零写盘
    python scripts/gen_series02.py --only 3   # 只生成第 3 部（调试用）
"""

from __future__ import annotations

import argparse
import importlib
import json
import pprint
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from series02.plates02 import MOTIFS, render_plate  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = ROOT / "books"
IMG_DIR = ROOT / "images"
LIST_PATH = ROOT / "list-of-books-authored" / "book-list002-金庸.md"
TPL_DIR = Path(__file__).resolve().parent / "series02"

MOTTO = [
    "小诺著书，天下无双。",
    "封神既定，再无同章。",
    "With Nuo's authorship, an unparalleled masterpiece is forged.",
    "Once sealed, no identical chapter shall ever exist.",
]


def load_books() -> list[dict]:
    books = []
    for path in sorted(TPL_DIR.glob("b[0-9][0-9].py")):
        mod = importlib.import_module(f"series02.{path.stem}")
        books.append(mod.BOOK)
    books.sort(key=lambda b: b["seq"])
    for i, book in enumerate(books, start=1):
        if book["seq"] != i:
            raise SystemExit(f"[FAIL] 部次不连续：{book['title']} seq={book['seq']} 期望 {i}")
    return books


def front_matter(book: dict, chapters: list[dict]) -> dict[str, str]:
    bid = book["id"]
    title = book["title"]
    cover = f"![《{title}》· 十五部曲](../../../images/cover{bid}.png)"
    motto = "\n".join(["> " + MOTTO[0], "> " + MOTTO[1], ">", "> " + MOTTO[2], "> " + MOTTO[3]])
    vol_rows = "\n".join(
        f"| {label} | 第 {first:02d}–{last:02d} 章 |"
        for label, first, last in volume_rows(book, chapters)
    )
    ch_rows = "\n".join(
        f"| {i:02d} | {ch['title']} | {ch['plate']} | [图版 {i:02d}](../../../images/"
        f"s02-{book['seq']:02d}-{i:02d}.svg) |"
        for i, ch in enumerate(chapters, start=1)
    )
    front = book.get("front", {})
    opening = "\n\n".join(front.get("opening", []))
    preface = "\n\n".join(front.get("preface", []))
    return {
        "00-卷首/00_封面.md": f"{cover}\n\n**{book['subtitle_cn']}**\n\n—— 小诺（Nova）AI 出版社\n",
        "00-卷首/01_扉页.md": (
            f"{cover}\n\n---\n\n**著书寄语**\n\n{motto}\n\n—— 小诺（Nova）AI 出版社\n"
        ),
        "00-卷首/02_版权页.md": (
            f"# 版权与版本\n\n"
            f"- 书名：《{title}》\n"
            f"- 副题：{book['subtitle_cn']}\n"
            f"- 英文题名：{book['subtitle_en']}\n"
            f"- 书号：`{bid}`（本社第 {book['ordinal']} 部·十五部曲第 {book['seq']} 部）\n"
            f"- 体裁：{book['genre']}\n"
            f"- 体量刻度：{book['scale_ref']}\n"
            f"- 版次：{book['edition']}\n"
            "- 著者：小诺（Nova） · 唯一署名\n"
            "- 出版：小诺（Nova）AI 出版社\n"
            f"- 结构：{len(book['volumes'])} 卷 · {len(chapters)} 章 · 卷首六篇 · "
            f"{len(chapters)} 幅图版\n\n"
            "**原创声明**：本书仅取清单所给书名与体量刻度，人物、情节、场景、语言"
            "全部为当代背景下的原创虚构，不取材、不改编、不影射任何既有作品，"
            "与同名旧作无人物、情节、设定上的承袭关系。\n\n"
            "**图版声明**：插图由 `scripts/series02/plates02.py` 确定性生成，"
            "纯 SVG 矢量、零外部素材、零随机数，重跑字节一致；每章一图，图侧竖排"
            "该章题诗首句，右下单字印为本书印记。\n\n"
            "**状态**：著述中（`catalog.status=writing`）。封版须 CSA 拍板，本页不作状态声明。\n"
        ),
        "00-卷首/开篇寄语.md": (
            f"# 开篇寄语 · 为什么写《{title}》\n\n"
            + (opening + "\n\n" if opening else "")
            + "十五部书共用一条纪律：只取书名与体量刻度，其余一概重写。"
            "于是同名不是改编，而是一次同题作文——题目一样，人事全非。\n\n"
            "每章先给一幅图，再给一首诗，然后才是正文。图不定调，诗不解释，"
            "它们只是把这一章要说的话，先放在一个可以回看的位置上。\n"
        ),
        "00-卷首/卷首语.md": (
            f"# 卷首语 · {book.get('preface_title', '一部一个活法')}\n\n"
            + (preface + "\n\n" if preface else "")
            + f"全书 {len(book['volumes'])} 卷 {len(chapters)} 章，"
            "每章一诗一图；诗取当代口语，图取当代场景，不作古装。"
            "章末不设说教，只留一个可核对的细节——某句话是谁说的、几点、在哪儿。\n"
        ),
        "00-卷首/全书纲领.md": (
            f"# 全书纲领\n\n"
            f"**一句话**：{book['tagline']}\n\n"
            f"**体量刻度**：{book['scale_ref']}。本书按此量级取 {len(book['volumes'])} 卷 "
            f"{len(chapters)} 章，实际汉字数由 `scripts/wordcount.py` 实测，不预编造。\n\n"
            "## 一、卷目\n\n"
            "| 卷 | 章次 |\n| --- | --- |\n" + vol_rows + "\n\n"
            "## 二、章目与图版\n\n"
            "| 章 | 题名 | 图版母题 | 图版 |\n| --- | --- | --- | --- |\n" + ch_rows + "\n\n"
            "## 三、体例\n\n"
            "- 每章四段式：**题图**（一幅确定性 SVG）→ **题诗**（一至二节短诗）→ "
            "**正文**（三至五节）→ 收束一句。\n"
            "- 诗为当代口语短句，押大致韵，不仿古；图取当代场景母题（写字楼、射箭场、"
            "风机、戏台、急诊走廊……），不作古装武侠。\n"
            "- 人物、地名、机构全部虚构；若与现实中同名，属巧合，不指涉任何真实个人。\n\n"
            "## 四、法源链\n\n"
            "```\n"
            "scripts/series02/bNN.py        →  tools/chapters/chNN.py  →  章节 md\n"
            "scripts/series02/plates02.py   →  images/s02-NN-MM.svg    →  章首图版\n"
            "tools/book.json                →  make_cover.py           →  封面 png\n"
            "build.py                       →  README.md + 合订本\n"
            "```\n\n"
            "生成物禁手改。修订流程：改数据法源 → 重跑 `gen_series02.py` → "
            "跑 `wordcount.py --check`；连跑两次产物字节一致（幂等）。\n\n"
            "## 五、边界\n\n"
            "未升版、未重打 tag、未 PyPI、未对外宣称封版；`status=writing` 待 CSA 拍板。\n"
        ),
    }


def volume_rows(book: dict, chapters: list[dict]) -> list[tuple[str, int, int]]:
    rows = []
    for idx, (_folder, label) in enumerate(book["volumes"], start=1):
        nos = [i for i, ch in enumerate(chapters, start=1) if ch.get("vol", 1) == idx]
        if nos:
            rows.append((label, nos[0], nos[-1]))
    return rows


def chapter_dict(book: dict, ch: dict, no: int) -> dict:
    folder = book["volumes"][ch.get("vol", 1) - 1][0]
    img = f"../../../images/s02-{book['seq']:02d}-{no:02d}.svg"
    poem = "\n".join("> " + line + "  " for line in ch["poem"])
    sections = [
        (
            "题图",
            [
                f"![图 {no:02d}：{ch['plate']}]({img})",
                f"*{ch.get('caption', ch['plate'])}*",
            ],
        ),
        ("题诗", [poem]),
    ]
    sections.extend(ch["sections"])
    return {
        "no": no,
        "folder": folder,
        "slug": ch["slug"],
        "title": ch["title"],
        "byline": "小诺（Nova）",
        "lead": ch["lead"],
        "sections": sections,
    }


def book_meta(book: dict, chapters: list[dict]) -> dict:
    return {
        "id": book["id"],
        "title": book["title"],
        "subtitle_en": book["subtitle_en"],
        "subtitle_cn": book["subtitle_cn"],
        "position": book["position"],
        "genre": book["genre"],
        "scale_ref": book["scale_ref"],
        "edition": book["edition"],
        "ordinal": book["ordinal"],
        "volumes": [[folder, label] for folder, label in book["volumes"]],
        "symbol": "glyph",
        "font_cn": "C:/Windows/Fonts/msyhbd.ttc",
        "palette": {k: list(v) if isinstance(v, tuple) else v for k, v in book["palette"].items()},
        "tagline": book["tagline"],
    }


def emit(path: Path, text: str, check_only: bool, dirty: list[str]) -> None:
    old = path.read_text(encoding="utf-8") if path.is_file() else None
    if old == text:
        return
    if check_only:
        dirty.append(path.relative_to(ROOT).as_posix())
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run(script: Path, *args: str) -> int:
    proc = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.returncode != 0:
        print((proc.stdout or "")[-2000:])
        print((proc.stderr or "")[-2000:], file=sys.stderr)
    return proc.returncode


def build_book(book: dict, check_only: bool) -> int:
    chapters = [chapter_dict(book, ch, i) for i, ch in enumerate(book["chapters"], start=1)]
    book_dir = BOOKS_DIR / book["id"]
    tools = book_dir / "tools"
    dirty: list[str] = []

    meta_text = json.dumps(book_meta(book, chapters), ensure_ascii=False, indent=2) + "\n"
    emit(tools / "book.json", meta_text, check_only, dirty)
    for name in ("build.py", "make_cover.py"):
        emit(tools / name, (TPL_DIR / name).read_text(encoding="utf-8"), check_only, dirty)
    emit(tools / "chapters" / "__init__.py", "", check_only, dirty)
    for ch in chapters:
        doc = f'"""第 {ch["no"]} 章 {ch["title"]}。十五部曲法源，勿手改生成物。"""\n\n'
        emit(
            tools / "chapters" / f"ch{ch['no']:02d}.py",
            doc + "CHAPTER = " + pprint.pformat(ch, width=100, sort_dicts=False) + "\n",
            check_only,
            dirty,
        )
    for rel, text in front_matter(book, book["chapters"]).items():
        emit(book_dir / rel, text, check_only, dirty)

    for no, ch in enumerate(book["chapters"], start=1):
        motif = ch.get("motif", book["motif"])
        if motif not in MOTIFS:
            raise SystemExit(f"[FAIL] 未知图版母题 {motif}（{book['title']} 第 {no} 章）")
        svg = render_plate(
            no, ch["plate"], ch["poem"][0], motif, book["seq"] * 1000 + no, book["palette"]
        )
        emit(IMG_DIR / f"s02-{book['seq']:02d}-{no:02d}.svg", svg, check_only, dirty)

    if check_only:
        rc = run(tools / "build.py", "--check")
        if rc != 0:
            return 1
        cover = IMG_DIR / f"cover{book['id']}.png"
        if not cover.is_file():
            dirty.append(f"images/{cover.name}")
        if dirty:
            print(f"[FAIL] {book['id']} {len(dirty)} 份生成物与法源不一致：")
            for item in dirty[:10]:
                print(f"  - {item}")
            return 1
        print(f"[OK] {book['id']} 《{book['title']}》 {len(chapters)} 章幂等一致")
        return 0

    rc = run(tools / "build.py")
    if rc != 0:
        return 1
    rc = run(tools / "make_cover.py")
    if rc != 0:
        return 1
    print(f"[OK] {book['id']} 《{book['title']}》 · {book['genre']} · {len(chapters)} 章")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="十五部曲著书工厂")
    parser.add_argument("--check", action="store_true", help="只读幂等校验，零写盘")
    parser.add_argument("--only", type=int, default=0, help="只处理第 N 部（1 起）")
    args = parser.parse_args()

    books = load_books()
    if not books:
        print("[FAIL] 未找到任何书稿法源（scripts/series02/bNN.py）")
        return 1
    if LIST_PATH.is_file():
        listing = LIST_PATH.read_text(encoding="utf-8")
        for book in books:
            if f"《{book['title']}》" not in listing:
                print(f"[FAIL] 清单02 未收录《{book['title']}》")
                return 1
    targets = [b for b in books if args.only in (0, b["seq"])]
    for book in targets:
        if build_book(book, args.check) != 0:
            return 1
    total_ch = sum(len(b["chapters"]) for b in targets)
    if args.check:
        print(f"[OK] 十五部曲 --check：{len(targets)} 部 / {total_ch} 章 / 图版 {total_ch} 幅全部一致")
    else:
        print(f"✅ 十五部曲：{len(targets)} 部 / {total_ch} 章 / 图版 {total_ch} 幅 / 封面 {len(targets)} 张")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
