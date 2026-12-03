"""MkDocs 构建钩子：把仓库根 images/ 与 press/ 注入为站点静态资源。

背景：书稿 md 统一用 ``../../../../../../images/YYYY/MM/DD/...`` 引用封面与画廊图（从
``books/YYYY/MM/DD/<书>/<卷>/`` 解析到仓库根 ``images/``）。站点 ``docs_dir`` 设为
``books`` 后，该路径落在文档根之外，MkDocs 默认不复制 → 站点裂图。

按「书稿零漂移」铁律不改 25 处引用，改由本钩子在构建期把仓库根
``images/`` 全量注入 ``files`` 列表；站点侧路径为 ``/images/...``，
与浏览器对 ``../../../../../../images/...`` 的解析结果一致。

12-02 追加：``press/`` 为出版社品牌资产包（封面 HTML/PNG、书脊套系），
``books/about.md`` 以 ``../press/...`` 相对路径引用。同一注入逻辑扩展到
``press/``，站点侧路径为 ``/press/...``；``.md`` 交付镜像与 ``.py`` 工具
源码不注入站点，避免与文档页混淆。原 ``images/`` 行为零改动。

新文件须 ruff 全净（Nova 工作区铁律）。
"""

from pathlib import Path

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import File, Files

STATIC_DIRS = ("images", "press")
SKIP_SUFFIXES = frozenset({".md", ".py", ".pyc"})


def on_files(files: Files, config: MkDocsConfig) -> Files:
    """向站点注入仓库根 images/ 与 press/ 下的静态文件。"""
    repo_root = Path(config.docs_dir).parent
    for dirname in STATIC_DIRS:
        root = repo_root / dirname
        if not root.is_dir():
            continue
        for src in sorted(root.rglob("*")):
            if not src.is_file() or src.suffix.lower() in SKIP_SUFFIXES:
                continue
            files.append(
                File(
                    path=src.relative_to(repo_root).as_posix(),
                    src_dir=str(repo_root),
                    dest_dir=config.site_dir,
                    use_directory_urls=config.use_directory_urls,
                )
            )
    return files
