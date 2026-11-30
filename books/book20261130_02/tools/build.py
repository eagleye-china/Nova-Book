#!/usr/bin/env python3
"""《共生之道》书稿渲染器：把章节数据渲染为 Markdown。

数据法源：
  tools/chapters/chXX.py    —— 章节主稿，导出 CHAPTER dict
  tools/expansion/ex_chXX.py —— 增量纵深包（可选），导出 EXTRA dict

生成物禁手改：改内容一律改数据文件后重跑本渲染器；连跑两次产物哈希须一致（幂等）。
主题：人机共生造物——双螺旋（人给方向/标准/验收/发布，AI 给实现/自检/文档/账本，
两链缠绕上升）。素材取自本项目真实发生的分工与账本纪律，守「史料不圆场」。
"""
import copy
import glob
import importlib
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")

BOOK_TITLE = "《共生之道》"
BOOK_SUBTITLE = "当人类伙伴遇上超脑——一部关于人机协作、CARF 造物法与账本良知的思想札记"


def render_chapter(ch: dict) -> str:
    parts = []
    parts.append(f"# 第{ch['no']}章　{ch['title']}\n")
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

    parts.append("## 正文\n")
    for sec_title, paras in ch["sections"]:
        parts.append(f"### {sec_title}\n")
        for p in paras:
            parts.append(p + "\n")

    if ch.get("cases"):
        parts.append("## 现场与故事\n")
        for title, paras in ch["cases"]:
            parts.append(f"### {title}\n")
            for p in paras:
                parts.append(p + "\n")

    if ch.get("debates"):
        parts.append("## 思辨\n")
        for topic, paras in ch["debates"]:
            parts.append(f"### 议题：{topic}\n")
            for p in paras:
                parts.append(p + "\n")

    if ch.get("notes"):
        parts.append("## 金句提要\n")
        for n in ch["notes"]:
            parts.append(f"- {n}")
        parts.append("")

    if ch.get("checklist"):
        parts.append("## 行动清单\n")
        for item in ch["checklist"]:
            parts.append(f"- [ ] {item}")
        parts.append("")

    if ch.get("exercises"):
        parts.append("## 思考题\n")
        for i, ex in enumerate(ch["exercises"], 1):
            parts.append(f"{i}. {ex}")
        parts.append("")

    if ch.get("artifact"):
        parts.append(f"> **【本章产出物】**：{ch['artifact']}\n")

    return "\n".join(parts)


def write_chapter(ch: dict) -> str:
    out_dir = os.path.join(ROOT, ch["folder"])
    os.makedirs(out_dir, exist_ok=True)
    fname = f"第{ch['no']:02d}章_{ch['slug']}.md"
    path = os.path.join(out_dir, fname)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render_chapter(ch))
    return path


APPENDIX_TOC = [
    ("附录 A　共生术语速查", "附录/附录A_共生术语速查.md"),
    ("附录 B　双螺旋分工对照表", "附录/附录B_双螺旋分工对照表.md"),
    ("附录 C　四条铁律与六处账本地图", "附录/附录C_四条铁律与六处账本地图.md"),
    ("附录 D　引用边界与史料说明", "附录/附录D_引用边界与史料说明.md"),
    ("附录 E　共读与共创指南", "附录/附录E_共读与共创指南.md"),
    ("附录 F　封版验收与共建指南", "附录/附录F_封版验收与共建指南.md"),
]

FRONT_TOC = [
    ("开篇寄语", "00-卷首/开篇寄语.md"),
    ("卷首语", "00-卷首/卷首语.md"),
    ("全书纲领", "00-卷首/全书纲领.md"),
    ("版权页", "00-卷首/02_版权页.md"),
]


def load_chapters() -> list:
    by_no = {}
    chap_dir = os.path.join(TOOLS, "chapters")
    if os.path.isdir(chap_dir):
        for fp in sorted(glob.glob(os.path.join(chap_dir, "ch*.py"))):
            mod_name = os.path.splitext(os.path.basename(fp))[0]
            mod = importlib.import_module(f"chapters.{mod_name}")
            if hasattr(mod, "CHAPTER"):
                by_no[mod.CHAPTER["no"]] = copy.deepcopy(mod.CHAPTER)

    list_keys = ("concepts", "cases", "debates", "notes", "checklist", "exercises")
    exp_dir = os.path.join(TOOLS, "expansion")
    if os.path.isdir(exp_dir):
        for fp in sorted(glob.glob(os.path.join(exp_dir, "ex_ch*.py"))):
            mod_name = os.path.splitext(os.path.basename(fp))[0]
            mod = importlib.import_module(f"expansion.{mod_name}")
            extra = getattr(mod, "EXTRA", None)
            if not extra or extra.get("no") not in by_no:
                continue
            ch = by_no[extra["no"]]
            for key in list_keys:
                if extra.get(key):
                    ch[key] = list(ch.get(key) or []) + list(extra[key])
            if extra.get("sections"):
                ch["sections"] = list(ch.get("sections") or []) + list(extra["sections"])

    return sorted(by_no.values(), key=lambda c: c["no"])


def build_readme(chapters: list) -> str:
    han = re.compile(r"[\u4e00-\u9fff]")
    lines = [
        f"# {BOOK_TITLE}",
        "",
        f"> {BOOK_SUBTITLE}",
        "",
        "著者：小诺（Nova） · 小诺（Nova）AI 出版社 · 唯一署名",
        "",
        "## 卷首",
        "",
    ]
    for title, rel in FRONT_TOC:
        lines.append(f"- [{title}]({rel})")
    lines += ["", "## 目录", ""]
    current_folder = None
    for ch in chapters:
        if ch["folder"] != current_folder:
            current_folder = ch["folder"]
            lines.append(f"### {current_folder}")
            lines.append("")
        rel = f"{ch['folder']}/第{ch['no']:02d}章_{ch['slug']}.md"
        lines.append(f"- [第{ch['no']}章　{ch['title']}]({rel})")
    lines += ["", "## 附录", ""]
    for title, rel in APPENDIX_TOC:
        lines.append(f"- [{title}]({rel})")
    lines += ["", "## 成书统计（实测口径）", ""]

    body = 0
    for ch in chapters:
        p = os.path.join(ROOT, ch["folder"], f"第{ch['no']:02d}章_{ch['slug']}.md")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as fh:
                body += len(han.findall(fh.read()))
    other = 0
    for sub in ("附录", "00-卷首", "inbox"):
        for f in glob.glob(os.path.join(ROOT, sub, "*.md")):
            with open(f, encoding="utf-8") as fh:
                other += len(han.findall(fh.read()))
    lines += [
        "- 正文 20 章 + 附录 6 篇 + 卷首 / Inbox；汉字按 `[一-龥]` 正则统计，不含标点、英文与代码。",
        f"- 目标 100 页 × 650 字/页 = 65,000 汉字；本阶段实测：正文 {body:,} 汉字，全书 {body + other:,} 汉字。",
        "- 字数唯一事实源为 `scripts/wordcount.py`，`--check` 校验零虚报；生成物禁手改。",
        "- 主题：人机共生造物——双螺旋分工、四条铁律、CARF 循环、账本良知；素材取自真实工程实践。",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    chapters = load_chapters()
    written = [write_chapter(ch) for ch in chapters]
    readme = os.path.join(ROOT, "README.md")
    with open(readme, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_readme(chapters))
    print(f"已生成 {len(written)} 章 + README.md")
    for p in written:
        print(" -", os.path.relpath(p, ROOT))


if __name__ == "__main__":
    main()
