#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《智慧工厂》书稿渲染器：按八件套 + 旗舰要素把章节数据渲染为 Markdown。

数据来源（优先级从高到低）：
  1. tools/chapters/chXX.py    —— 章节主稿，导出 CHAPTER dict
  2. tools/expansion/ex_chXX.py / ex_chXX_bNN.py —— 增量纵深包，导出 EXTRA dict

生成物禁手改：改内容一律改数据文件后重跑本渲染器；连跑两次产物哈希须一致（幂等）。
"""
import os
import glob
import copy
import importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")

BOOK_TITLE = "《智慧工厂：从自动化孤岛到自主运行》"
BOOK_SUBTITLE = "著者：小诺（Nova） · 智能制造架构 · 数据底座 · 自主闭环 · 旗舰版 v1.0.0"


def _render_code(c: dict) -> list:
    return [
        "## 可运行示例\n",
        f"*{c['caption']}*\n",
        f"```{c['lang']}\n{c['body']}\n```\n",
    ]


def render_chapter(ch: dict) -> str:
    parts = []
    parts.append(f"# 第{ch['no']}章　{ch['title']}\n")
    parts.append(f"> **本章导读**：{ch['lead']}\n")

    if ch.get("byline"):
        parts.append(f"> **著者**：{ch['byline']}\n")

    if ch.get("concepts"):
        parts.append("## 概念速查\n")
        parts.append("| 术语 | 释义 |")
        parts.append("| --- | --- |")
        for term, desc in ch["concepts"]:
            parts.append(f"| {term} | {desc} |")
        parts.append("")

    parts.append("## 正文\n")
    for sec_title, paras in ch["sections"]:
        parts.append(f"### {sec_title}\n")
        for p in paras:
            parts.append(p + "\n")

    if ch.get("figures"):
        parts.append("## 图表规划\n")
        for title, desc in ch["figures"]:
            parts.append(f"- **{title}**：{desc}")
        parts.append("")

    if ch.get("derivations"):
        parts.append("## 公式推导\n")
        for title, body in ch["derivations"]:
            parts.append(f"### {title}\n")
            if isinstance(body, (list, tuple)):
                body = "\n\n".join(body)
            parts.append(body + "\n")

    if ch.get("cases"):
        parts.append("## 现场案例汇编\n")
        for title, paras in ch["cases"]:
            parts.append(f"### 案例：{title}\n")
            for p in paras:
                parts.append(p + "\n")

    if ch.get("debates"):
        parts.append("## 工程思辨\n")
        for topic, paras in ch["debates"]:
            parts.append(f"### 议题：{topic}\n")
            for p in paras:
                parts.append(p + "\n")

    if ch.get("practice"):
        parts.append("## 工程实践\n")
        parts.append(ch["practice"] + "\n")

    if ch.get("code"):
        parts.extend(_render_code(ch["code"]))

    if ch.get("notes"):
        parts.append("## 工程提示\n")
        for n in ch["notes"]:
            parts.append(f"- {n}")
        parts.append("")

    if ch.get("pits"):
        parts.append("## 坑位清单\n")
        for p in ch["pits"]:
            parts.append(f"- {p}")
        parts.append("")

    if ch.get("checklist"):
        parts.append("## 检查清单\n")
        for item in ch["checklist"]:
            parts.append(f"- [ ] {item}")
        parts.append("")

    if ch.get("exercises"):
        parts.append("## 练习\n")
        for i, ex in enumerate(ch["exercises"], 1):
            parts.append(f"{i}. {ex}")
        parts.append("")

    if ch.get("artifact"):
        parts.append(f"> **【工程产出物】**：{ch['artifact']}\n")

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
    ("附录 A　核心公式与算法源码包", "附录/附录A_核心公式与算法源码包.md"),
    ("附录 B　术语对照与标准索引", "附录/附录B_术语对照与标准索引.md"),
    ("附录 C　部署清单与跑通指南", "附录/附录C_部署清单与跑通指南.md"),
    ("附录 D　缩写词表", "附录/附录D_缩写词表.md"),
    ("附录 E　参考文献与标准清单", "附录/附录E_参考文献与标准清单.md"),
    ("附录 F　封版验收与共建指南", "附录/附录F_封版验收与共建指南.md"),
]

FRONT_TOC = [
    ("开篇寄语", "00-卷首/开篇寄语.md"),
    ("卷首语", "00-卷首/卷首语.md"),
    ("版权页", "00-卷首/版权页.md"),
]


def load_chapters() -> list:
    new_by_no = {}
    chap_dir = os.path.join(TOOLS, "chapters")
    if os.path.isdir(chap_dir):
        for fp in sorted(glob.glob(os.path.join(chap_dir, "ch*.py"))):
            mod_name = os.path.splitext(os.path.basename(fp))[0]
            mod = importlib.import_module(f"chapters.{mod_name}")
            if hasattr(mod, "CHAPTER"):
                new_by_no[mod.CHAPTER["no"]] = copy.deepcopy(mod.CHAPTER)

    list_keys = (
        "concepts", "sections", "figures", "derivations", "cases",
        "debates", "notes", "pits", "checklist", "exercises",
    )
    exp_dir = os.path.join(TOOLS, "expansion")
    if os.path.isdir(exp_dir):
        for fp in sorted(glob.glob(os.path.join(exp_dir, "ex_ch*.py"))):
            mod_name = os.path.splitext(os.path.basename(fp))[0]
            mod = importlib.import_module(f"expansion.{mod_name}")
            extra = getattr(mod, "EXTRA", None)
            if not extra or extra.get("no") not in new_by_no:
                continue
            ch = new_by_no[extra["no"]]
            for key in list_keys:
                if extra.get(key):
                    ch[key] = list(ch.get(key) or []) + list(extra[key])

    return sorted(new_by_no.values(), key=lambda c: c["no"])


def build_readme(chapters: list) -> str:
    import re as _re

    lines = [
        f"# {BOOK_TITLE}",
        "",
        f"> {BOOK_SUBTITLE}",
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
    lines += [
        "",
        "## 随书代码",
        "",
        "- `code/formulas/`：核心公式库 + CI 自检",
        "- `code/semantics/`：指标口径语义层（单一事实来源）",
        "- `code/qml/`：PySide6/QML 上位机组件骨架",
        "- `inbox/`：坑位与工程思辨素材池",
        "",
    ]

    han = _re.compile(r"[\u4e00-\u9fff]")
    body = 0
    for ch in chapters:
        p = os.path.join(ROOT, ch["folder"], f"第{ch['no']:02d}章_{ch['slug']}.md")
        if os.path.exists(p):
            body += len(han.findall(open(p, encoding="utf-8").read()))
    other = 0
    for sub in ["附录", "00-卷首", "inbox"]:
        for f in glob.glob(os.path.join(ROOT, sub, "*.md")):
            other += len(han.findall(open(f, encoding="utf-8").read()))
    lines += [
        "## 成书统计（实测口径）",
        "",
        "- 正文 20 章 + 附录 6 篇 + 卷首 / Inbox；汉字按 `[一-龥]` 正则统计，不含标点、英文与代码。",
        f"- 本阶段实测：正文 {body:,} 汉字，全书 {body + other:,} 汉字；目标 100,000 汉字。",
        "- 字数唯一事实源为 `scripts/wordcount.py`，`--check` 校验零虚报；生成物禁手改。",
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
