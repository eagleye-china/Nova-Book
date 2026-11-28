# scripts/build_book.py
import subprocess
import sys
from pathlib import Path

# ==========================================
# 🌟 配置当前要构建的书籍 ID
BOOK_ID = "book001"
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = PROJECT_ROOT / "books" / BOOK_ID
ARTICLES_DIR = PROJECT_ROOT / "articles"

# 终端颜色
C_GREEN = "\033[92m"
C_CYAN = "\033[96m"
C_YELLOW = "\033[93m"
C_RED = "\033[91m"
C_RESET = "\033[0m"


def merge_markdown():
    print(f"{C_CYAN}📦 正在合并 [{BOOK_ID}] 全书文档...{C_RESET}")

    if not BOOKS_DIR.exists():
        print(f"{C_RED}❌ 找不到书籍目录: {BOOKS_DIR}{C_RESET}")
        sys.exit(1)

    all_content = []

    # 遍历 book001 下的卷宗目录
    dirs = sorted([d for d in BOOKS_DIR.iterdir() if d.is_dir()])

    for path in dirs:
        md_files = sorted(path.glob("*.md"))
        if not md_files:
            continue

        for md_file in md_files:
            print(f"  + 纳入: {md_file.relative_to(PROJECT_ROOT)}")
            content = md_file.read_text(encoding="utf-8")
            all_content.append(content)
            all_content.append("\n\n---\n\n")

    ARTICLES_DIR.mkdir(parents=True, exist_ok=True)

    # 合并文件带上书名前缀，防止多本书冲突
    merged_file = ARTICLES_DIR / f"{BOOK_ID}_AllInOne.md"
    merged_file.write_text("".join(all_content), encoding="utf-8")

    print(f"{C_GREEN}✅ 合并完成，已生成临时文件: {merged_file.relative_to(PROJECT_ROOT)}{C_RESET}")
    return merged_file


def build_formats(merged_file):
    print(f"\n{C_CYAN}🔨 开始调用 Pandoc 编译...{C_RESET}")

    # 导出的文件名也带上 BOOK_ID
    docx_out = ARTICLES_DIR / f"{BOOK_ID}_v1.0.docx"
    pdf_out = ARTICLES_DIR / f"{BOOK_ID}_v1.0.pdf"

    # 1. 生成 Word (DOCX)
    try:
        print(f"{C_YELLOW}⏳ 正在生成 DOCX (无需额外依赖)...{C_RESET}")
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
        print(f"{C_RED}❌ 找不到 pandoc 命令，请确保已安装并配置了环境变量。{C_RESET}")
        return
    except subprocess.CalledProcessError:
        print(f"{C_RED}❌ DOCX 生成失败。{C_RESET}")

    # 2. 生成 PDF
    try:
        print(f"\n{C_YELLOW}⏳ 正在生成 PDF (需要系统已安装 LaTeX)...{C_RESET}")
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
                # 这里仍然使用微软雅黑，因为楷体在某些 LaTeX 环境下偏细，雅黑更清晰。
                "-V",
                "CJKmainfont=Microsoft YaHei",
                "-V",
                "geometry:margin=1in",
            ],
            check=True,
        )
        print(f"{C_GREEN}✅ PDF 生成成功: {pdf_out.relative_to(PROJECT_ROOT)}{C_RESET}")
    except subprocess.CalledProcessError:
        print(
            f"{C_RED}❌ PDF 生成失败！原因：你的电脑可能没有安装 LaTeX 环境 (如 MiKTeX/TinyTeX)。{C_RESET}"
        )
        print(f"{C_CYAN}💡 建议：先去查看 DOCX 文件，或者安装 LaTeX 后再试。{C_RESET}")


if __name__ == "__main__":
    print(f"{C_CYAN}🚀 开始构建书籍: {BOOK_ID} ...{C_RESET}\n")
    merged = merge_markdown()
    build_formats(merged)
    print(f"\n{C_GREEN}🎉 [{BOOK_ID}] 构建流程结束！所有文件已输出至 articles 目录。{C_RESET}")
