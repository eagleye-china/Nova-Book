# scripts/md_checker.py
import sys
import argparse
from pathlib import Path
import time

if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = PROJECT_ROOT / "books"

C_GREEN = "\033[92m"
C_RED = "\033[91m"
C_YELLOW = "\033[93m"
C_CYAN = "\033[96m"
C_MAGENTA = "\033[95m"
C_RESET = "\033[0m"


def format_words(count):
    if count >= 10000:
        return f"{count / 10000:.1f} 万字"
    elif count >= 1000:
        return f"{count / 1000:.1f} 千字"
    return f"{count} 字"


def scan_single_book(book_id, verbose=True):
    target_dir = BOOKS_DIR / book_id
    if not target_dir.exists():
        return None

    total_files = 0
    empty_files = 0
    total_words = 0

    valid_dirs = [
        d for d in target_dir.iterdir() if d.is_dir() and (d.name[0].isdigit() or "附录" in d.name)
    ]

    for path in sorted(valid_dirs):
        for md_file in path.glob("*.md"):
            total_files += 1
            content = md_file.read_text(encoding="utf-8")
            word_count = len(content.replace(" ", "").replace("\n", "").replace("\t", ""))
            total_words += word_count

            if word_count < 50 or "<!-- 正文内容从这里开始 -->" in content:
                empty_files += 1
                if verbose:
                    status = f"{C_RED}[空壳]{C_RESET}"
                    print(f"  {status} {md_file.relative_to(target_dir)}")
            else:
                if verbose:
                    status = f"{C_GREEN}[完成]{C_RESET}"
                    print(
                        f"  {status} {md_file.relative_to(target_dir)} ({format_words(word_count)})"
                    )

    est_pages = max(1, round(total_words / 650))
    return {
        "id": book_id,
        "files": total_files,
        "empty": empty_files,
        "words": total_words,
        "pages": est_pages,
    }


def scan_all_books():
    print(f"{C_CYAN}🔍 正在全量扫描 books 仓库...{C_RESET}\n")
    books = sorted(
        [d.name for d in BOOKS_DIR.iterdir() if d.is_dir() and d.name.startswith("book")]
    )

    if not books:
        print(f"{C_RED}未找到任何书籍。{C_RESET}")
        return

    total_words_all = 0
    total_pages_all = 0
    total_files_all = 0
    total_empty_all = 0

    # 打印漂亮的表头
    print(f"  {'书名':<15} | {'字数':<10} | {'预估页数':<8} | {'文件数':<6} | {'空壳数':<6}")
    print(f"{C_CYAN}{'-' * 65}{C_RESET}")

    for b in books:
        s = scan_single_book(b, verbose=False)
        if s:
            total_words_all += s["words"]
            total_pages_all += s["pages"]
            total_files_all += s["files"]
            total_empty_all += s["empty"]

            empty_color = C_RED if s["empty"] > 0 else C_GREEN
            print(
                f"  {C_MAGENTA}{s['id']:<15}{C_RESET} | {C_YELLOW}{format_words(s['words']):<10}{C_RESET} | {str(s['pages']).rjust(4):<8} | {str(s['files']).rjust(4):<6} | {empty_color}{str(s['empty']):<6}{C_RESET}"
            )

    print(f"{C_CYAN}{'-' * 65}{C_RESET}")
    print(
        f"  {C_GREEN}【总计】{C_RESET} {len(books)} 本书 | {C_YELLOW}{format_words(total_words_all)}{C_RESET} | 约 {total_pages_all} 页 | {total_files_all} 个文件 | {C_RED}{total_empty_all} 个空壳{C_RESET}\n"
    )


def interactive_scan():
    print(f"{C_CYAN}🔍 正在扫描 books 仓库...{C_RESET}\n")
    books = sorted(
        [d.name for d in BOOKS_DIR.iterdir() if d.is_dir() and d.name.startswith("book")]
    )

    if not books:
        print(f"{C_RED}未找到任何书籍。{C_RESET}")
        return

    for i, b in enumerate(books):
        print(f"  [{i + 1}] {C_MAGENTA}{b}{C_RESET}")

    print(f"\n{C_YELLOW}👉 请输入序号查看详细扫描结果 (直接回车退出): {C_RESET}", end="")
    try:
        choice = input().strip()
        if not choice:
            return
        idx = int(choice) - 1
        if 0 <= idx < len(books):
            target = books[idx]
            print(f"\n{C_CYAN}[详细扫描] {target}...{C_RESET}")
            scan_single_book(target, verbose=True)
        else:
            print(f"{C_RED}无效的序号。{C_RESET}")
    except ValueError:
        print(f"{C_RED}请输入数字。{C_RESET}")
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--book", type=str, default=None, help="指定书籍")
    parser.add_argument("--all", action="store_true", help="扫描所有书籍并汇总")
    args = parser.parse_args()

    if args.all:
        scan_all_books()
    elif args.book:
        clean_book_id = Path(args.book).name
        print(f"{C_CYAN}[扫描] 开始扫描 [{clean_book_id}] 文档...{C_RESET}\n")
        t_start = time.perf_counter()
        res = scan_single_book(clean_book_id)
        scan_time = time.perf_counter() - t_start

        if res:
            print(f"\n{C_CYAN}[总结] 扫描完毕:{C_RESET}")
            print(f"  - 文件总数: {res['files']}")
            print(f"  - 全书总字数: {C_YELLOW}{format_words(res['words'])}{C_RESET}")
            print(f"  - 预估页数: {C_YELLOW}约 {res['pages']} 页{C_RESET}")
            print(f"  - 扫描耗时: {scan_time:.3f} 秒\n")
    else:
        interactive_scan()