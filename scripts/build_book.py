# scripts/build_book.py
import argparse
import atexit
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import book_paths as bp

if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = PROJECT_ROOT / "books"
ARTICLES_DIR = PROJECT_ROOT / "articles"

C_GREEN = "\033[92m"
C_CYAN = "\033[96m"
C_YELLOW = "\033[93m"
C_RED = "\033[91m"
C_MAGENTA = "\033[95m"
C_RESET = "\033[0m"

# merge_markdown 的实际耗时（秒），供报表打印；先前 time_merge 未定义致 NameError。
LAST_MERGE_SECONDS = 0.0
# 生成 PDF / DOCX 时若合订本已存在则跳过合并（CSA 12-01 20:01 定调），报表如实标注「跳过」。
LAST_MERGE_SKIPPED = False
# 格式专用临时副本（系统 temp 目录，非工作树）：见 format_source / cleanup_format_source。
_FORMAT_TMPDIR = None


def merge_markdown(book_id):
    global LAST_MERGE_SECONDS
    t_start = time.perf_counter()
    print(f"{C_CYAN}[合并] 正在合并 [{book_id}] ...{C_RESET}")
    target_dir = bp.book_dir(PROJECT_ROOT, book_id)

    if not target_dir.exists():
        print(f"{C_RED}[错误] 找不到书籍目录: {target_dir}{C_RESET}")
        return None, 0

    all_content = []
    total_words = 0
    # 目录口径与 scripts/wordcount.py::_in_scope 对齐：数字开头 / 含「附录」/ inbox。
    # 先前排除 inbox 导致合订本落后分卷源 550 汉字（book20261128_01 inbox/Inbox.md）。
    valid_dirs = [
        d for d in target_dir.iterdir()
        if d.is_dir() and (d.name[0].isdigit() or "附录" in d.name or d.name.lower() == "inbox")
    ]

    cover_tex_path = ARTICLES_DIR / "cover.tex"
    if cover_tex_path.exists():
        cover_tex_path.unlink()

    for path in sorted(valid_dirs):
        md_files = sorted(path.glob("*.md"))
        if not md_files:
            continue

        for md_file in md_files:
            content = md_file.read_text(encoding="utf-8")

            if "封面" in md_file.name or "cover" in md_file.name.lower():
                match = re.search(r"!\[.*?\]\((.*?)\)", content)
                if match:
                    img_path = match.group(1)
                    try:
                        abs_path = (md_file.parent / img_path).resolve()
                        rel_path = abs_path.relative_to(PROJECT_ROOT).as_posix()
                        tex_content = (
                            "\\begin{titlepage}\n"
                            "\\thispagestyle{empty}\n"
                            "\\centering\n"
                            f"\\includegraphics[width=\\textwidth,height=\\textheight,keepaspectratio]{{{rel_path}}}\n"
                            "\\end{titlepage}\n"
                            "\\newpage\n"
                        )
                        ARTICLES_DIR.mkdir(parents=True, exist_ok=True)
                        cover_tex_path.write_text(tex_content, encoding="utf-8")
                        print(f"  + [封面] 已生成 LaTeX 封面: {rel_path}")
                    except Exception as e:
                        print(f"{C_RED}  [警告] 封面提取失败: {e}{C_RESET}")
                # 与 wordcount.py 口径对齐：封面正文（含图片 alt 文字）也计入合订本，
                # 先前 continue 跳过使合订本落后分卷源 18 汉字。LaTeX 封面照常生成。

            total_words += len(content.replace(" ", "").replace("\n", "").replace("\t", ""))

            def fix_img_path(match):
                alt_text = match.group(1)
                img_path = match.group(2)
                if img_path.startswith(("http://", "https://", "data:")):
                    return match.group(0)
                try:
                    abs_path = (md_file.parent / img_path).resolve()
                    rel_path = abs_path.relative_to(PROJECT_ROOT).as_posix()
                    return f"![{alt_text}]({rel_path})"
                except ValueError:
                    return match.group(0)

            content = re.sub(r"!\[(.*?)\]\((.*?)\)", fix_img_path, content)
            all_content.append(content)
            all_content.append("\n\n---\n\n")

    ARTICLES_DIR.mkdir(parents=True, exist_ok=True)
    merged_file = bp.article_path(PROJECT_ROOT, book_id)
    merged_file.write_text("".join(all_content), encoding="utf-8")

    LAST_MERGE_SECONDS = time.perf_counter() - t_start
    print(f"{C_GREEN}[成功] 文本合并完毕 (包含 {total_words} 字)。{C_RESET}")
    return merged_file, total_words


def anthology_path(book_id):
    """合订本标准路径：``articles/<book_id>_AllInOne.md``。"""
    return bp.article_path(PROJECT_ROOT, book_id)


def refresh_cover_from_anthology(text):
    """跳过合并时，按当前书的合订本首图重建 ``articles/cover.tex``。

    ``cover.tex`` 是全局单例，正常由 ``merge_markdown`` 遍历分卷源封面 md 重建；
    跳过合并后若不重建，PDF 会误用上一本书留下的封面。合订本里的图片路径相对
    ``articles/YYYY/MM/DD/``（4 层 ``../``），归一化成相对 ``PROJECT_ROOT`` 的写法，与
    合并路径 ``fix_img_path`` 的口径一致，xelatex 的 ``--resource-path=.`` 才可解析。
    """
    cover_tex_path = ARTICLES_DIR / "cover.tex"
    match = re.search(r"!\[.*?\]\((.*?)\)", text)
    if not match or match.group(1).startswith(("http://", "https://", "data:")):
        if cover_tex_path.exists():
            cover_tex_path.unlink()
        return
    rel_path = match.group(1)
    if rel_path.startswith("../"):
        try:
            rel_path = re.sub(r"^(?:\.\./)+", "", rel_path)
        except (ValueError, OSError):
            return
    tex_content = (
        "\\begin{titlepage}\n"
        "\\thispagestyle{empty}\n"
        "\\centering\n"
        f"\\includegraphics[width=\\textwidth,height=\\textheight,keepaspectratio]{{{rel_path}}}\n"
        "\\end{titlepage}\n"
        "\\newpage\n"
    )
    ARTICLES_DIR.mkdir(parents=True, exist_ok=True)
    cover_tex_path.write_text(tex_content, encoding="utf-8")


def format_source(text):
    """为 pandoc / xelatex 准备格式专用副本：只归一化图片路径，正文零改动。

    合订本位于 ``articles/YYYY/MM/DD/``，各书渲染器写的图片相对它是 4 层 ``../images/``；而
    ``build_formats`` 的 pandoc 以 ``PROJECT_ROOT`` 为 cwd、``--resource-path=.``，
    会把 4 层 ``../images/`` 解析到仓库外层导致裂图。此处沿用 T62 ``build.py --pdf``
    同一实现：副本只把 4 层前缀改回 ``images/``，合订本本体永不写回。
    副本落在系统 temp 目录（非工作树），每次生成前清掉上一个、进程退出即清。
    """
    global _FORMAT_TMPDIR
    cleanup_format_source()
    _FORMAT_TMPDIR = tempfile.TemporaryDirectory(prefix="nova_fmt_")
    src = Path(_FORMAT_TMPDIR.name) / "AllInOne.md"
    src.write_text(text.replace(bp.IMG_PREFIX_ARTICLES + "images/", "images/"), encoding="utf-8")
    return src


def cleanup_format_source():
    """清除格式专用临时副本，工作树零残影。"""
    global _FORMAT_TMPDIR
    if _FORMAT_TMPDIR is not None:
        _FORMAT_TMPDIR.cleanup()
        _FORMAT_TMPDIR = None


atexit.register(cleanup_format_source)


def resolve_anthology(book_id, is_fast):
    """取合订本，返回 ``(merged_file, total_words)``。

    **出格式路径**（非 ``--fast``，即生成 PDF / DOCX）：若合订本已存在，跳过
    ``merge_markdown``，直接复用已有合订本生成 PDF / DOCX —— 两种格式共用这一处
    判定，无分叉实现，不二次合并、不覆盖。合订本的唯一权威源
    是各书渲染器（第七部为 ``books/2026/12/01/book20261201_01/tools/build.py --pdf``），
    T62 曾因两脚本共写合订本把字数账 35,532 冲成 35,267、双门禁判红。
    返回的是 ``format_source()`` 的格式专用副本（内容取自该合订本、仅归一化图片
    路径、正文零改动），合订本本体零改动、零覆盖。

    **合订本构建路径**（``--fast --no-docx``，工作室 COMMAND_GATES 门禁）：
    保持原功能不变，仍走 ``merge_markdown`` 重生成。CSA 12-01 19:49 明示。
    """
    global LAST_MERGE_SECONDS, LAST_MERGE_SKIPPED
    existing = anthology_path(book_id)
    if not is_fast and existing.is_file():
        text = existing.read_text(encoding="utf-8")
        print(f"{C_CYAN}[跳过] 合订本已存在，直接复用：{existing.name}{C_RESET}")
        print(f"{C_CYAN}        PDF / DOCX 共用此判定；不二次合并、不覆盖，字数账与图片口径保持原样。{C_RESET}")
        refresh_cover_from_anthology(text)
        source = format_source(text)
        LAST_MERGE_SECONDS = 0.0
        LAST_MERGE_SKIPPED = True
        # 报表用合订本实测字符数（含 --- 分隔符），仅用于显示与 est_pages；
        # 门禁事实源恒为 scripts/wordcount.py --check，不受此处口径影响。
        total_words = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
        return source, total_words
    LAST_MERGE_SKIPPED = False
    return merge_markdown(book_id)


def build_formats(merged_file, book_id, total_words, is_fast=False, no_docx=False, no_pdf=False):
    if not merged_file:
        return 0.0, 0.0, 0

    docx_out = bp.article_dir(PROJECT_ROOT, book_id) / f"{book_id}_v1.0.docx"
    pdf_out = bp.article_dir(PROJECT_ROOT, book_id) / f"{book_id}_v1.0.pdf"

    time_docx = 0.0
    time_pdf = 0.0
    est_pages = max(1, round(total_words / 650))

    if not no_docx:
        print(f"{C_YELLOW}[生成] 正在编译 DOCX...{C_RESET}")
        t_start = time.perf_counter()
        try:
            subprocess.run(
                [
                    "pandoc",
                    str(merged_file),
                    "-o",
                    str(docx_out),
                    "--toc",
                    "--toc-depth=2",
                    "--resource-path=.",
                    "--quiet",
                ],
                check=True,
            )
            time_docx = time.perf_counter() - t_start
            print(f"{C_GREEN}[成功] DOCX 已输出。{C_RESET}")
        except Exception as e:
            print(f"{C_RED}[错误] DOCX 生成失败: {e}{C_RESET}")
    else:
        print(f"{C_CYAN}[跳过] 已跳过 DOCX 生成。{C_RESET}")

    if is_fast:
        print(f"{C_CYAN}[跳过] 快速模式，已跳过 PDF 生成。{C_RESET}")
        return time_docx, time_pdf, est_pages
    if no_pdf:
        print(f"{C_CYAN}[跳过] --no-pdf，已跳过 PDF 生成（合订本仍复用不重合并）。{C_RESET}")
        return time_docx, time_pdf, est_pages

    print(f"{C_YELLOW}[生成] 正在调用 LaTeX 编译 PDF，请稍候...{C_RESET}")
    t_start = time.perf_counter()
    try:
        pdf_cmd = [
            "pandoc",
            str(merged_file),
            "-o",
            str(pdf_out),
            "--pdf-engine=xelatex",
            "--quiet",
            "--toc",
            "--toc-depth=2",
            "--syntax-highlighting=idiomatic",
            "-V",
            "CJKmainfont=Microsoft YaHei",
            "-V",
            "geometry:margin=1in",
            "-V",
            "header-includes=\\usepackage{graphicx}",
            "-V",
            "lang=zh-CN",
            "-V",
            "toc-title=目录",
        ]

        cover_tex_path = ARTICLES_DIR / "cover.tex"
        if cover_tex_path.exists():
            pdf_cmd.extend(["--include-before-body", str(cover_tex_path)])

        subprocess.run(pdf_cmd, check=True)
        time_pdf = time.perf_counter() - t_start
        print(f"{C_GREEN}[成功] PDF 已输出: {pdf_out.name}{C_RESET}")
    except subprocess.CalledProcessError:
        print(f"{C_RED}[错误] PDF 生成失败！请检查 LaTeX 环境。{C_RESET}")

    return time_docx, time_pdf, est_pages


def interactive_build(is_fast, no_docx, no_pdf=False):
    print(f"{C_CYAN}🔍 正在扫描 books 仓库...{C_RESET}\n")
    books = sorted(
        [d.name for d in bp.list_book_dirs(PROJECT_ROOT)]
    )

    if not books:
        print(f"{C_RED}未找到任何书籍。{C_RESET}")
        return

    for i, b in enumerate(books):
        print(f"  [{i + 1}] {C_MAGENTA}{b}{C_RESET}")

    print(f"\n{C_YELLOW}👉 请输入要构建的书籍序号 (输入 0 构建全部，回车退出): {C_RESET}", end="")
    try:
        choice = input().strip()
        if not choice:
            return

        idx = int(choice)
        targets = []
        if idx == 0:
            targets = books
        elif 1 <= idx <= len(books):
            targets = [books[idx - 1]]
        else:
            print(f"{C_RED}无效的序号。{C_RESET}")
            return

        for target in targets:
            print(f"\n{C_CYAN}========== 🚀 开始构建: {target} =========={C_RESET}")
            total_start = time.perf_counter()
            merged_file, total_words = resolve_anthology(target, is_fast)

            if merged_file:
                time_docx, time_pdf, est_pages = build_formats(
                    merged_file, target, total_words, is_fast, no_docx, no_pdf
                )
                total_time = time.perf_counter() - total_start

                print(f"\n{C_MAGENTA}========================================{C_RESET}")
                print(
                    f"  📚 总字数 : {C_YELLOW}{total_words / 10000:.1f} 万字{C_RESET} | 📖 约 {est_pages} 页"
                )
                merge_info = "跳过" if LAST_MERGE_SKIPPED else f"{LAST_MERGE_SECONDS:.2f}s"
                print(
                    f"  ⏱️  耗 时 : 合并 {merge_info} | DOCX {time_docx:.2f}s | PDF {time_pdf:.2f}s"
                )
                print(f"  🏆 总耗时 : {C_GREEN}{total_time:.2f} 秒{C_RESET}")
                print(f"{C_MAGENTA}========================================{C_RESET}")

    except ValueError:
        print(f"{C_RED}请输入数字。{C_RESET}")
    except KeyboardInterrupt:
        print()


def run_build(book_id, is_fast, no_docx, no_pdf=False):
    """执行一次构建；所有进度与报表走 print，stdout 可被上层重定向捕获。"""
    if not book_id:
        interactive_build(is_fast, no_docx, no_pdf)
        return
    book_id = Path(book_id).name
    print(f"\n{C_CYAN}========== 🚀 开始构建: {book_id} =========={C_RESET}")
    total_start = time.perf_counter()
    merged_file, total_words = resolve_anthology(book_id, is_fast)
    if merged_file:
        time_docx, time_pdf, est_pages = build_formats(
            merged_file, book_id, total_words, is_fast, no_docx, no_pdf
        )
        total_time = time.perf_counter() - total_start
        print(f"\n{C_MAGENTA}========================================{C_RESET}")
        print(f"{C_MAGENTA}📊 构建产物与耗时报表{C_RESET}")
        print(f"{C_CYAN}----------------------------------------{C_RESET}")
        print(f"  📚 全书总字数 : {C_YELLOW}{total_words / 10000:.1f} 万字{C_RESET}")
        print(f"  📖 预估页数   : {C_YELLOW}约 {est_pages} 页{C_RESET} (按650字/页计)")
        print(f"{C_CYAN}----------------------------------------{C_RESET}")
        if LAST_MERGE_SKIPPED:
            print("  📄 文本合并 :   跳过（复用已有合订本）")
        else:
            print(f"  📄 文本合并 : {LAST_MERGE_SECONDS:>6.2f} 秒")
        if no_docx:
            print(f"  📝 生成 DOCX: {C_YELLOW}  跳过{C_RESET}")
        else:
            print(f"  📝 生成 DOCX: {time_docx:>6.2f} 秒")
        if is_fast or no_pdf:
            print(f"  📕 生成 PDF : {C_YELLOW}  跳过{C_RESET}")
        else:
            print(f"  📕 生成 PDF : {time_pdf:>6.2f} 秒")
        print(f"{C_CYAN}----------------------------------------{C_RESET}")
        if total_time > 60:
            min_val = int(total_time // 60)
            sec_val = total_time % 60
            total_str = f"{min_val} 分 {sec_val:.2f} 秒"
        else:
            total_str = f"{total_time:.2f} 秒"
        print(f"{C_GREEN}  🏆 总 耗 时 : {total_str}{C_RESET}")
        print(f"{C_MAGENTA}========================================{C_RESET}\n")


def _launch_report_gui(raw_output, book_id, is_fast, no_docx, no_pdf=False, auto_quit_ms=0):
    """把捕获的构建输出转成 Markdown，弹出 NovaCard + NovaMarkdown 报表窗口。

    按需加载 build_book_viewer：CLI 路径不引入 PySide6 / pyside_nova 依赖。
    auto_quit_ms > 0 时窗口定时关闭，供 CI / 离屏自检无人值守使用。
    """
    import importlib.util

    viewer_main = Path(__file__).resolve().parent / "build_book_viewer" / "main.py"
    spec = importlib.util.spec_from_file_location("build_book_viewer_main", viewer_main)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    source = f"build_book.py --book {book_id}"
    if is_fast:
        source += " --fast"
    if no_docx:
        source += " --no-docx"
    if no_pdf:
        source += " --no-pdf"
    return mod.launch(mod.console_to_markdown(raw_output), source, auto_quit_ms=auto_quit_ms)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="合订本 / PDF / DOCX 构建：生成 PDF 或 DOCX 时若合订本已存在，"
                    "一律跳过合并、直接复用（两种格式同一实现）；--fast 合订本构建仍按原逻辑重生成。"
                    " --no-docx / --no-pdf 分别只出 PDF / DOCX（12-03 15:5x additive）。"
    )
    parser.add_argument("--book", type=str, default=None, help="书名目录")
    parser.add_argument("--fast", action="store_true", help="快速模式（跳过 PDF/DOCX；合订本仍按原逻辑重生成）")
    parser.add_argument("--no-docx", action="store_true", help="跳过 Word 生成")
    parser.add_argument("--no-pdf", action="store_true",
                        help="跳过 PDF 生成（只出 DOCX；出格式路径仍复用已有合订本、不重新合并）")
    parser.add_argument("--gui", action="store_true",
                        help="构建完成后以 NovaCard+NovaMarkdown 窗口显示 Markdown 报表")
    parser.add_argument("--gui-timeout", type=int, default=0, metavar="MS",
                        help="GUI 定时关闭毫秒数（0=常驻；CI/离屏自检用，需配合 --gui）")
    args = parser.parse_args()

    if args.gui:
        # 捕获构建期所有 print（零侵入现有逻辑），原样回显后再弹 GUI。
        import contextlib
        import io

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            run_build(args.book, args.fast, args.no_docx, args.no_pdf)
        raw = buf.getvalue()
        sys.stdout.write(raw)
        sys.exit(_launch_report_gui(raw, args.book, args.fast, args.no_docx, args.no_pdf,
                                    auto_quit_ms=args.gui_timeout))
    else:
        run_build(args.book, args.fast, args.no_docx, args.no_pdf)
