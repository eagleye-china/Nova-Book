import os
import zipfile


def create_book_zip():
    book_name = "Nova_Book_v1.0"
    os.makedirs(book_name, exist_ok=True)

    # 定义全书结构（对应 CARF 四卷）
    structure = {
        "00_卷首": ["版权页.md", "著书宣言.md", "全书纲领.md"],
        "01_卷一_构想_预构之道": [
            "第01章_失控的前端.md",
            "第02章_CARF宣言.md",
            "第03章_预判与契约.md",
        ],
        "02_卷二_实现_旗舰基石": [
            "第04章_PySide6架构.md",
            "第05章_QML高级工程.md",
            "第06章_四性标准.md",
        ],
        "03_卷三_打磨_应用孵化": [
            "第07章_配方与七槽.md",
            "第08章_P1至P10实战.md",
            "第09章_业务注入.md",
        ],
        "04_卷四_封版_终极门禁": [
            "第10章_CARF机检.md",
            "第11章_API冻结与指纹.md",
            "第12章_CI_CD集成.md",
        ],
    }

    print(f"🚀 开始孵化《{book_name}》工程...")

    # 1. 生成目录和 Markdown 骨架
    for folder, files in structure.items():
        folder_path = os.path.join(book_name, folder)
        os.makedirs(folder_path, exist_ok=True)

        for file in files:
            file_path = os.path.join(folder_path, file)
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(
                    f"# {file.replace('.md', '')}\n\n> 由小诺与伙伴共同撰写。\n\n<!-- 正文内容从这里开始 -->\n"
                )

    # 2. 打包成 ZIP
    zip_filename = f"{book_name}.zip"
    with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(book_name):
            for file in files:
                file_path = os.path.join(root, file)
                # 在 ZIP 中保留相对目录结构
                arcname = os.path.relpath(file_path, book_name)
                zipf.write(file_path, arcname)

    print(f"✅ 孵化完成！已生成：{zip_filename}")
    print("👉 你可以直接解压这个 ZIP，用 Typora 或 VS Code 开始写作了。")


if __name__ == "__main__":
    create_book_zip()
