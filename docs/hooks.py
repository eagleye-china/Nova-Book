"""MkDocs 构建钩子：把仓库根 images/ 注入为站点静态资源。

背景：书稿 md 统一用 ``../../../images/...`` 引用封面与画廊图（从
``books/<书>/<卷>/`` 解析到仓库根 ``images/``）。站点 ``docs_dir`` 设为
``books`` 后，该路径落在文档根之外，MkDocs 默认不复制 → 站点裂图。

按「书稿零漂移」铁律不改 25 处引用，改由本钩子在构建期把仓库根
``images/`` 全量注入 ``files`` 列表；站点侧路径为 ``/images/...``，
与浏览器对 ``../../../images/...`` 的解析结果一致。

新文件须 ruff 全净（Nova 工作区铁律）。
"""

from pathlib import Path

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import File, Files


def on_files(files: Files, config: MkDocsConfig) -> Files:
    """向站点注入仓库根 images/ 下的全部静态文件。"""
    repo_root = Path(config.docs_dir).parent
    images_root = repo_root / "images"
    if not images_root.is_dir():
        return files

    for src in sorted(images_root.rglob("*")):
        if not src.is_file():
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
