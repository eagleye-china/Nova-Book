# scripts/md_checker.py
import sys
from pathlib import Path

# ==========================================
# 🌟 配置当前要操作的书籍 ID
BOOK_ID = "book001"
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = PROJECT_ROOT / "books" / BOOK_ID

# 终端颜色
C_GREEN = "\033[92m"
C_RED = "\033[91m"
C_YELLOW = "\033[93m"
C_CYAN = "\033[96m"
C_RESET = "\033[0m"


def format_words(count):
    if count >= 10000:
        return f"{count / 10000:.1f} 万字"
    elif count >= 1000:
        return f"{count / 1000:.1f} 千字"
    return f"{count} 字"


def check_markdown_files():
    if not BOOKS_DIR.exists():
        print(f"{C_RED}❌ 找不到书籍目录: {BOOKS_DIR}{C_RESET}")
        print(f"{C_CYAN}💡 请检查 BOOK_ID 是否正确，或者 books 目录下是否有该书籍。{C_RESET}")
        sys.exit(1)

    print(f"{C_CYAN}🔍 开始扫描 [{BOOK_ID}] 文档... (路径: {BOOKS_DIR.name}){C_RESET}\n")

    total_files = 0
    empty_files = []
    total_words = 0

    # 遍历该本书的所有 md 文件
    for md_file in BOOKS_DIR.rglob("*.md"):
        total_files += 1
        content = md_file.read_text(encoding="utf-8")

        word_count = len(content.replace(" ", "").replace("\n", "").replace("\t", ""))
        total_words += word_count

        if word_count < 50 or "<!-- 正文内容从这里开始 -->" in content:
            empty_files.append((md_file, word_count))
            status = f"{C_RED}[空壳]{C_RESET}"
        else:
            status = f"{C_GREEN}[完成]{C_RESET}"

        rel_path = md_file.relative_to(BOOKS_DIR)
        print(f"{status} {rel_path} ({format_words(word_count)})")

    print(f"\n{C_CYAN}📊 扫描总结:{C_RESET}")
    print(f"  - 总文件数: {total_files}")
    print(f"  - 全书总字数: {C_YELLOW}{format_words(total_words)}{C_RESET}")

    if empty_files:
        print(f"\n{C_YELLOW}⚠️ 发现 {len(empty_files)} 个空壳或未填写的文件：{C_RESET}")
        for f, _ in empty_files:
            print(f"  - {f.relative_to(BOOKS_DIR)}")
    else:
        print(f"\n{C_GREEN}🎉 完美！所有文档均已填充正文！{C_RESET}")


if __name__ == "__main__":
    check_markdown_files()