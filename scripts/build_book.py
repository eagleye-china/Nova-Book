# scripts/build_book.py
import argparse
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = PROJECT_ROOT / "books"
ARTICLES_DIR = PROJECT_ROOT / "articles"

C_GREEN = "\033[92m"
C_CYAN = "\033[96m"
C_YELLOW = "\033[93m"
C_RED = "\033[91m"
C_RESET = "\033[0m"


def merge_markdown(book_id):
    print(f"{C_CYAN}📦 正在合并 [{book_id}] 全书文档...{C_RESET}")
    target_dir = BOOKS_DIR / book_id

    if not target_dir.exists():
        print(f"{C_RED}❌ 找不到书籍目录: {target_dir}{C_RESET}")
        sys.exit(1)

    all_content = []

    # 智能过滤：只抓取数字开头（如 00_、01_）或包含"附录"的目录，自动忽略 code、inbox 等
    valid_dirs = [
        d for d in target_dir.iterdir() if d.is_dir() and (d.name[0].isdigit() or "附录" in d.name)
    ]

    for path in sorted(valid_dirs):
        md_files = sorted(path.glob("*.md"))
        if not md_files:
            continue

        for md_file in md_files:
            print(f"  + 纳入: {md_file.relative_to(PROJECT_ROOT)}")
            content = md_file.read_text(encoding="utf-8")
            all_content.append(content)
            all_content.append("\n\n---\n\n")

    ARTICLES_DIR.mkdir(parents=True, exist_ok=True)
    merged_file = ARTICLES_DIR / f"{book_id}_AllInOne.md"
    merged_file.write_text("".join(all_content), encoding="utf-8")

    print(f"{C_GREEN}✅ 合并完成，已生成临时文件: {merged_file.relative_to(PROJECT_ROOT)}{C_RESET}")
    return merged_file


def build_formats(merged_file, book_id):
    print(f"\n{C_CYAN}🔨 开始调用 Pandoc 编译...{C_RESET}")

    docx_out = ARTICLES_DIR / f"{book_id}_v1.0.docx"
    pdf_out = ARTICLES_DIR / f"{book_id}_v1.0.pdf"

    # 1. 生成 Word
    try:
        print(f"{C_YELLOW}⏳ 正在生成 DOCX...{C_RESET}")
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
        print(f"{C_GREEN}✅ DOCX 生成成功: {docx_out.relative_to(PROJECT_ROOT)}{C_RESET}")
    except FileNotFoundError:
        print(f"{C_RED}❌ 找不到 pandoc 命令。{C_RESET}")
        return
    except subprocess.CalledProcessError:
        print(f"{C_RED}❌ DOCX 生成失败。{C_RESET}")

    # 2. 生成 PDF (加入代码高亮参数)
    try:
        print(f"\n{C_YELLOW}⏳ 正在生成 PDF...{C_RESET}")
        subprocess.run(
            [
                "pandoc",
                str(merged_file),
                "-o",
                str(pdf_out),
                "--pdf-engine=xelatex",
                "--quiet",
                "--toc",
                "--toc-depth=2",
                "--syntax-highlighting=idiomatic",  # 使用更现代的语法高亮引擎
                "-V",
                "CJKmainfont=Microsoft YaHei",
                "-V",
                "geometry:margin=1in",
            ],
            check=True,
        )
        print(f"{C_GREEN}✅ PDF 生成成功: {pdf_out.relative_to(PROJECT_ROOT)}{C_RESET}")
    except subprocess.CalledProcessError:
        print(f"{C_RED}❌ PDF 生成失败！请检查 LaTeX 环境。{C_RESET}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="构建书籍 PDF 与 DOCX")
    parser.add_argument(
        "--book", type=str, default="book001", help="指定要构建的书名目录 (如 book001, book002)"
    )
    args = parser.parse_args()

    print(f"{C_CYAN}🚀 开始构建书籍: {args.book} ...{C_RESET}\n")
    merged = merge_markdown(args.book)
    build_formats(merged, args.book)
    print(f"\n{C_GREEN}🎉 [{args.book}] 构建流程结束！所有文件已输出至 articles 目录。{C_RESET}")
