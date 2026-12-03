#!/usr/bin/env python3
"""《PySide-Nova——QML 世界的新星》书稿渲染器 + PDF 出书（一气呵成）。

数据法源：``tools/chapters/chNN.py``（每章导出 ``CHAPTER`` dict）。
产物：各章 Markdown、``README.md`` 统计、``articles/book20261201_01_AllInOne.md`` 合订本，
以及（``--pdf`` 时）``articles/《书名》.pdf`` 最终交付物。

**生成物禁手改**：一律改数据文件后重跑本渲染器；连跑两次产物字节一致（幂等），
``--check`` 只比对不写盘，供门禁使用。字数按 ``[一-龥]`` 正则实测、不预编造。

**一气呵成**（CSA 12-01 17:xx 定调）：合订本的唯一权威源就是本渲染器，PDF 直接吃
刚落盘的 ``ARTICLE_PATH``，不再走 ``scripts/build_book.py`` 二次合并覆盖它——
先前两个脚本共写合订本，把 ``_for_anthology()`` 的图片路径口径冲掉，字数账
35,532 → 35,267，``wordcount.py --check`` / ``--check`` 双双判红。

运行::

    python books/book20261201_01/tools/build.py            # 只渲染 md（幂等）
    python books/book20261201_01/tools/build.py --pdf      # md + 合订本 +《书名》.pdf
    python books/book20261201_01/tools/build.py --check    # 只读门禁，零 LaTeX
"""
from __future__ import annotations

import ast
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BOOK_DIR = Path(__file__).resolve().parent.parent
TOOLS_DIR = BOOK_DIR / "tools"
CHAPTERS_DIR = TOOLS_DIR / "chapters"
NOVABOOK_ROOT = BOOK_DIR.parents[4]
_ART_DATE = BOOK_ID[4:12]
ARTICLE_PATH = (
    NOVABOOK_ROOT / "articles" / _ART_DATE[:4] / _ART_DATE[4:6] / _ART_DATE[6:8]
    / f"{BOOK_ID}_AllInOne.md"
)

BOOK_TITLE = "《PySide-Nova——QML 世界的新星》"
BOOK_ID = "book20261201_01"

# 书名唯一事实源：studio/bridge.py::BOOK_META（与 build.py 的 BOOK_TITLE 双源互锁）。
BRIDGE_META = NOVABOOK_ROOT / "src" / "nova_book" / "studio" / "bridge.py"
_ILLEGAL_FS = re.compile(r'[\\/:*?"<>|\x00-\x1f]')
# 合订本里图片路径是 ``../../../../images/``（articles/ 视角）；pandoc 的 cwd 必须是
# NOVABOOK_ROOT 才能解析，故 PDF 专用副本把路径改回 ``images/``（正文零改动）。
COVER_PNG = NOVABOOK_ROOT / "images" / "cover20261201_01.png"

HAN_RE = re.compile(r"[\u4e00-\u9fff]")

FRONT_MATTER = [
    ("封面", "00-卷首/00_封面.md"),
    ("扉页", "00-卷首/01_扉页.md"),
    ("版权页", "00-卷首/02_版权页.md"),
    ("开篇寄语", "00-卷首/开篇寄语.md"),
    ("卷首语", "00-卷首/卷首语.md"),
    ("全书纲领", "00-卷首/全书纲领.md"),
]


def count_han(text: str) -> int:
    return len(HAN_RE.findall(text))


def load_chapters() -> list[dict]:
    out: list[dict] = []
    for path in sorted(CHAPTERS_DIR.glob("ch[0-9][0-9].py")):
        spec = importlib.util.spec_from_file_location(f"_ch_{path.stem}", path)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"无法加载章节法源：{path}")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        chapter = getattr(mod, "CHAPTER", None)
        if not isinstance(chapter, dict):
            raise RuntimeError(f"章节未导出 CHAPTER dict：{path}")
        if chapter["no"] != int(path.stem[2:]):
            raise RuntimeError(f"章号与文件名不一致：{path}")
        out.append(chapter)
    out.sort(key=lambda c: c["no"])
    if [c["no"] for c in out] != list(range(1, len(out) + 1)):
        raise RuntimeError("章号不连续，法源链有悬空")
    return out


def render_chapter(ch: dict) -> str:
    parts = [f"# 第{ch['no']}章　{ch['title']}\n"]
    parts.append(f"> **本章导读**：{ch['lead']}\n")
    if ch.get("byline"):
        parts.append(f"> **著者**：{ch['byline']}\n")

    if ch.get("concepts"):
        parts.append("## 概念速查\n")
        parts.append("| 关键词 | 释义 |")
        parts.append("| --- | --- |")
        for term, desc in ch["concepts"]:
            parts.append(f"| {term} | {desc} |")
        parts.append("")

    for heading, paragraphs in ch["sections"]:
        parts.append(f"## {heading}\n")
        for para in paragraphs:
            parts.append(para + "\n")

    if ch.get("deliverable"):
        title, lines = ch["deliverable"]
        parts.append(f"## {title}\n")
        for line in lines:
            parts.append(f"- {line}")
        parts.append("")

    return "\n".join(parts).rstrip() + "\n"


def chapter_rel(ch: dict) -> str:
    return f"{ch['folder']}/第{ch['no']:02d}章_{ch['slug']}.md"


def render_readme(chapters: list[dict]) -> str:
    lines = [
        f"# {BOOK_TITLE}",
        "",
        "> **PySide-Nova is the Quasar of the QML world.**",
        "> **PySide-Nova，QML 世界的 Quasar。**",
        "",
        f"- 书号：`{BOOK_ID}`（出版社第七部）",
        "- 著者：小诺（Nova） · 小诺（Nova）AI 出版社",
        "- 定位：产品书 · 组件画廊 · 工程备忘录（三合一）",
        "- 结构：六卷 · 十二章（逐章推进中）+ 卷首六篇 + 附录",
        "- 封皮：`images/2026/12/01/cover20261201_01.png`（1536×2048 · `tools/make_cover.py` 程序化绘制）/ `src/nova_book/resources/images/2026/12/01/cover20261201_01.png`（480×640 · 由 `src/nova_book/studio/make_covers.py` 从母版统一派生，单一权威源）",
        "",
        "> Quasar 口径边界：副题为**地位类比**；技术致敬恒为 **Inspired by**（`pyside-nova/docs/QUASAR_ACKNOWLEDGEMENT.md`），禁 fork / port。",
        "",
        "## 章节与实测汉字",
        "",
        "| 章 | 标题 | 汉字数 | 产物 |",
        "| --- | --- | ---: | --- |",
    ]
    total = 0
    for ch in chapters:
        rel = chapter_rel(ch)
        p = BOOK_DIR / rel
        han = count_han(p.read_text(encoding="utf-8")) if p.is_file() else 0
        total += han
        lines.append(f"| {ch['no']:02d} | {ch['title']} | {han:,} | `{rel}` |")
    lines += [
        "",
        f"**章节合计（实测）：{total:,} 汉字**。另有卷首六篇与附录，未计入此表；",
        "全书总字数以 `scripts/wordcount.py --check` 为唯一事实源，不预编造、不注水。",
        "",
        "## 法源与生成物",
        "",
        "- 章节主稿数据法源：`tools/chapters/chNN.py`（导出 `CHAPTER` dict）。",
        "- 渲染器：`tools/build.py`；封皮生成器：`tools/make_cover.py`。",
        "- **一气呵成出书**：`python books/book20261201_01/tools/build.py --pdf` —— 一条命令渲染 12 章 + README + 合订本，再直接编译 `articles/《书名》.pdf`（纯书名、无书号无版本号）；`--check` 为只读幂等门禁，零 LaTeX。",
        "- **生成物禁手改**：章节 Markdown、本 README、合订本 `articles/book20261201_01_AllInOne.md` 均由渲染器派生。",
        "- 修订流程：改 `.py` → 重跑 `build.py`（要 PDF 加 `--pdf`）→ 跑 `wordcount.py --check`；连跑两次产物字节一致（幂等）。",
        "",
        "—— 小诺（Nova）AI 出版社 · 构想 · 实现 · 打磨 · 封版",
        "",
    ]
    return "\n".join(lines)


def _for_anthology(text: str) -> str:
    """合订本在 articles/ 下，比单篇少一层：重写图片相对路径，避免裂图。

    单篇位于 ``books/<book>/<卷>/``，用 ``../../../../../../images/`` 指向仓库根 ``images/``；
    合订本位于 ``articles/``，只需 ``../../../../images/``。此处只做路径改写，正文零改动。
    """
    return text.replace("../../../../../../images/", "../../../../images/")


def render_anthology(chapters: list[dict]) -> str:
    parts = [
        f"# {BOOK_TITLE}",
        "",
        "> PySide-Nova is the Quasar of the QML world.",
        "> PySide-Nova，QML 世界的 Quasar。",
        "",
        "> 小诺（Nova）著 · 小诺（Nova）AI 出版社 · 新星版 v1.0.0",
        "",
        "---",
        "",
    ]
    for label, rel in FRONT_MATTER:
        p = BOOK_DIR / rel
        if not p.is_file():
            raise FileNotFoundError(f"卷首缺篇（法源链悬空）：{rel}")
        parts.append(f"<!-- 卷首 · {label} · {rel} -->\n")
        parts.append(_for_anthology(p.read_text(encoding="utf-8")).rstrip() + "\n")
        parts.append("\n---\n")
    for ch in chapters:
        rel = chapter_rel(ch)
        p = BOOK_DIR / rel
        parts.append(f"<!-- 第{ch['no']}章 · {rel} -->\n")
        parts.append(_for_anthology(p.read_text(encoding="utf-8")).rstrip() + "\n")
        parts.append("\n---\n")
    parts.append("—— 小诺（Nova）AI 出版社 · 构想 · 实现 · 打磨 · 封版\n")
    return "\n".join(parts)


def write_if_changed(path: Path, text: str, check_only: bool) -> tuple[bool, bool]:
    """返回 (是否需要写, check 模式下是否一致)。"""
    old = path.read_text(encoding="utf-8") if path.is_file() else None
    if old == text:
        return False, True
    if check_only:
        return True, False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True, True


def _book_meta_title() -> str:
    """从 BOOK_META 静态取书名（AST 字面量，零 import / 零 PySide6 依赖）。"""
    tree = ast.parse(BRIDGE_META.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "BOOK_META" for t in node.targets
        ):
            return ast.literal_eval(node.value)[BOOK_ID]["title"]
    raise RuntimeError("bridge.py 中未找到 BOOK_META 字面量（书名事实源链悬空）")


def pdf_stem() -> str:
    """交付物文件名主干 = 书名；本地 BOOK_TITLE 与 BOOK_META 双源互锁，零臆造。"""
    local = BOOK_TITLE.strip("《》")
    meta = _book_meta_title()
    if local != meta:
        raise RuntimeError(f"书名双源不一致：build.py={local!r} / BOOK_META={meta!r}")
    stem = _ILLEGAL_FS.sub("-", meta).strip().strip(".")
    return stem or BOOK_ID


def render_pdf() -> int:
    """把刚落盘的合订本编译成《书名》.pdf（一气呵成的最后一环）。

    * 输入恒为本渲染器刚写好的 ``ARTICLE_PATH``，不重新合并、不覆盖，
      合订本归本渲染器唯一权威源，图片口径 ``../../../../images/`` 保持不变。
    * pandoc 的 cwd 是 ``NOVABOOK_ROOT``，故临时副本把 ``../../../../images/`` 改回
      ``images/``（**只改路径、正文零改动**）；副本与封面 tex 都在临时目录，
      退出即清，工作树零残影。
    * 与 articles/ 既有《智慧工厂》等人工命名口径一致：纯书名、无书号无版本号。
    """
    try:
        stem = pdf_stem()
    except (OSError, RuntimeError, KeyError, ValueError, SyntaxError) as e:
        print(f"[PDF][FAIL] 书名事实源不可用：{e}")
        return 1
    if shutil.which("pandoc") is None:
        print("[PDF][FAIL] 未找到 pandoc（PDF 引擎 xelatex 亦需可用）")
        return 1

    pdf_out = ARTICLE_PATH.parent / f"{stem}.pdf"
    # 合订本图片相对 articles/ 是 ../../../../images/；pandoc 以 NOVABOOK_ROOT 为 cwd，
    # 用 --resource-path 指回仓库根，同时把副本路径改成 images/ 便于解析。
    anthology = ARTICLE_PATH.read_text(encoding="utf-8").replace("../../../../images/", "images/")

    with tempfile.TemporaryDirectory(prefix="nova_pdf_") as td:
        tmp = Path(td)
        src = tmp / "AllInOne.md"
        src.write_text(anthology, encoding="utf-8")

        cover = tmp / "cover.tex"
        cover_lines = [
            "\\begin{titlepage}",
            "\\thispagestyle{empty}",
            "\\centering",
        ]
        if COVER_PNG.is_file():
            # 绝对路径（仓库路径全 ASCII），规避 xelatex 临时工作目录的相对基准漂移。
            cover_lines.append(
                "\\includegraphics[width=\\textwidth,height=\\textheight,keepaspectratio]"
                f"{{{COVER_PNG.as_posix()}}}"
            )
        cover_lines += ["\\end{titlepage}", "\\newpage", ""]
        cover.write_text("\n".join(cover_lines), encoding="utf-8")

        cmd = [
            "pandoc", str(src),
            "-o", str(pdf_out),
            "--pdf-engine=xelatex",
            "--quiet",
            "--toc",
            "--toc-depth=2",
            "--syntax-highlighting=idiomatic",
            "-V", "CJKmainfont=Microsoft YaHei",
            "-V", "geometry:margin=1in",
            "-V", "header-includes=\\usepackage{graphicx}",
            "-V", "lang=zh-CN",
            "-V", "toc-title=目录",
            "--resource-path", str(NOVABOOK_ROOT),
            "--include-before-body", str(cover),
        ]
        print(f"[PDF] 正在编译《{stem}》.pdf（xelatex，约 40 秒）...")
        proc = subprocess.run(cmd, cwd=NOVABOOK_ROOT, check=False)
        if proc.returncode != 0:
            print(f"[PDF][FAIL] pandoc 退出码 {proc.returncode}（未写半张图）")
            return 1

    if not pdf_out.is_file():
        print("[PDF][FAIL] pandoc 返回 0 但 PDF 未落盘")
        return 1
    print(f"[PDF] ✅ 已输出 articles/{pdf_out.name}（{pdf_out.stat().st_size:,} B）")
    return 0


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    want_pdf = "--pdf" in sys.argv[1:]
    chapters = load_chapters()
    if not chapters:
        print("[FAIL] 未找到章节法源")
        return 1

    targets: list[tuple[Path, str]] = []
    for ch in chapters:
        targets.append((BOOK_DIR / chapter_rel(ch), render_chapter(ch)))
    # README / 合订本依赖章节产物落盘后的实测字数，故两阶段渲染
    if not check_only:
        for path, text in targets:
            write_if_changed(path, text, False)
    targets.append((BOOK_DIR / "README.md", render_readme(chapters)))
    ARTICLE_PATH.parent.mkdir(parents=True, exist_ok=True)
    targets.append((ARTICLE_PATH, render_anthology(chapters)))

    dirty: list[str] = []
    for path, text in targets:
        changed, consistent = write_if_changed(path, text, check_only)
        if changed and check_only:
            dirty.append(path.relative_to(NOVABOOK_ROOT).as_posix())
        elif changed:
            print(f"  写入 {path.relative_to(NOVABOOK_ROOT).as_posix()} "
                  f"({count_han(text):,} 汉字)")
    if check_only:
        if dirty:
            print("[FAIL] 生成物与数据法源不一致：")
            for d in dirty:
                print(f"  - {d}")
            return 1
        print(f"[OK] --check 幂等：{len(targets)} 份生成物与法源一致（只读，零 LaTeX）")
        return 0
    print(f"✅ 渲染 {len(chapters)} 章 + README + 合订本共 {len(targets)} 份产物")
    if want_pdf:
        # 合订本刚由本渲染器落盘，直接吃它出 PDF —— 一条命令一气呵成。
        return render_pdf()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
