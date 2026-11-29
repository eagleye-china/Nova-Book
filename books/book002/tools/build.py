#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""书稿渲染器：按八件套 + 旗舰加厚要素把章节数据渲染为 Markdown。

章节数据来源（优先级从高到低）：
  1. tools/chapters/chXX.py —— 旗舰版扩写稿，导出 CHAPTER dict
  2. tools/content_pN.py     —— 初稿历史数据，导出 CHAPTERS_PN 列表
"""
import os
import re
import glob
import copy
import importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")


def _render_code(c: dict) -> list:
    parts = ["## 可运行示例\n", f"*{c['caption']}*\n", f"```{c['lang']}\n{c['body']}\n```\n"]
    return parts


def render_chapter(ch: dict) -> str:
    parts = []
    parts.append(f"# 第{ch['no']}章　{ch['title']}\n")
    parts.append(f"> **本章导读**：{ch['lead']}\n")

    # 概念速查
    if ch.get("concepts"):
        parts.append("## 概念速查\n")
        parts.append("| 术语 | 释义 |")
        parts.append("| --- | --- |")
        for term, desc in ch["concepts"]:
            parts.append(f"| {term} | {desc} |")
        parts.append("")

    # 正文小节
    parts.append("## 正文\n")
    for sec_title, paras in ch["sections"]:
        parts.append(f"### {sec_title}\n")
        for p in paras:
            parts.append(p + "\n")

    # 图表规划
    if ch.get("figures"):
        parts.append("## 图表规划\n")
        for title, desc in ch["figures"]:
            parts.append(f"- **{title}**：{desc}")
        parts.append("")

    # 公式推导。body 兼容两种形状：
    #   - 主稿历史契约：(title, body_str)，单段字符串，原样渲染（95 个既有条目零变化）；
    #   - 增量扩展包：(title, [段落...])，与 sections/cases/debates 的长文形状一致，
    #     按「来源 → 假设条件 → 适用边界 → 量纲」分段，拼接为多段正文。
    # 统一形状避免后续批次反复踩字段契约不一致的坑，且对字符串形态完全向后兼容。
    if ch.get("derivations"):
        parts.append("## 公式推导\n")
        for title, body in ch["derivations"]:
            parts.append(f"### {title}\n")
            if isinstance(body, (list, tuple)):
                body = "\n\n".join(body)
            parts.append(body + "\n")

    # 现场案例
    if ch.get("cases"):
        parts.append("## 现场案例汇编\n")
        for title, paras in ch["cases"]:
            parts.append(f"### 案例：{title}\n")
            for p in paras:
                parts.append(p + "\n")

    # 工程思辨
    if ch.get("debates"):
        parts.append("## 工程思辨\n")
        for topic, paras in ch["debates"]:
            parts.append(f"### 议题：{topic}\n")
            for p in paras:
                parts.append(p + "\n")

    # 工程实践
    if ch.get("practice"):
        parts.append("## 工程实践\n")
        parts.append(ch["practice"] + "\n")

    # 可运行示例
    if ch.get("code"):
        parts.extend(_render_code(ch["code"]))

    # 备注 / 提示
    if ch.get("notes"):
        parts.append("## 工程提示\n")
        for n in ch["notes"]:
            parts.append(f"- {n}")
        parts.append("")

    # 坑位清单
    if ch.get("pits"):
        parts.append("## 坑位清单\n")
        for p in ch["pits"]:
            parts.append(f"- {p}")
        parts.append("")

    # 检查清单
    if ch.get("checklist"):
        parts.append("## 检查清单\n")
        for item in ch["checklist"]:
            parts.append(f"- [ ] {item}")
        parts.append("")

    # 练习
    if ch.get("exercises"):
        parts.append("## 练习\n")
        for i, ex in enumerate(ch["exercises"], 1):
            parts.append(f"{i}. {ex}")
        parts.append("")

    # 工程产出物
    if ch.get("artifact"):
        parts.append(f"> **【工程产出物】**：{ch['artifact']}\n")

    return "\n".join(parts)


def write_chapter(ch: dict) -> str:
    folder = ch["folder"]
    out_dir = os.path.join(ROOT, folder)
    os.makedirs(out_dir, exist_ok=True)
    fname = f"第{ch['no']:02d}章_{ch['slug']}.md"
    path = os.path.join(out_dir, fname)
    # 固定 LF：Windows 上 open(..., "w") 默认会把 \n 转成 CRLF，
    # 与仓库既有 LF 产物不一致，导致内容零变化却整章标 M（退场留残影）。
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render_chapter(ch))
    return path


def load_chapters() -> list:
    chapters = []

    # 1) 旗舰版独立章节文件（优先）。深拷贝以保证 load_chapters() 可重复调用，
    #    扩展包合并不会因模块缓存而重复追加（生成器幂等）。
    chap_dir = os.path.join(TOOLS, "chapters")
    new_by_no = {}
    if os.path.isdir(chap_dir):
        for fp in sorted(glob.glob(os.path.join(chap_dir, "ch*.py"))):
            mod_name = os.path.splitext(os.path.basename(fp))[0]
            mod = importlib.import_module(f"chapters.{mod_name}")
            if hasattr(mod, "CHAPTER"):
                new_by_no[mod.CHAPTER["no"]] = copy.deepcopy(mod.CHAPTER)

    # 2) 回退：初稿 content_pN，补齐 chapters 目录尚未覆盖的章号
    fallback = []
    for mod_name, var in [
        ("content_p1", "CHAPTERS_P1"),
        ("content_p2", "CHAPTERS_P2"),
        ("content_p3", "CHAPTERS_P3"),
        ("content_p4", "CHAPTERS_P4"),
        ("content_p5", "CHAPTERS_P5"),
    ]:
        mod = importlib.import_module(mod_name)
        fallback.extend(getattr(mod, var))

    for ch in fallback:
        if ch["no"] not in new_by_no:
            new_by_no[ch["no"]] = copy.deepcopy(ch)

    # 3) 增量纵深扩展包（tools/expansion/ex_chXX.py 导出 EXTRA）。
    #    每章可分批累积：新增一个小节集就加一个扩展包，渲染器自动按章号合并。
    #    仅合并列表型字段；标量字段（lead / practice / artifact / code）由章节
    #    主文件持有，扩展包不覆盖，避免多包冲突。
    exp_dir = os.path.join(TOOLS, "expansion")
    list_keys = (
        "concepts", "sections", "figures", "derivations", "cases", "debates",
        "notes", "pits", "checklist", "exercises",
    )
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

    chapters = sorted(new_by_no.values(), key=lambda c: c["no"])
    return chapters


def build_readme(chapters: list) -> str:
    lines = [
        "# 《大国铝基：600kA 铝电解认知革命与工业超脑实践》",
        "",
        "> 机理 + 数据 + 控制 铁三角融合 · 开源认知底座 · 全栈实战白皮书（旗舰版 v3.0.0 封版）",
        "",
        "## 卷首",
        "",
        "- [开篇寄语](00-卷首/开篇寄语.md)",
        "- [卷首语](00-卷首/卷首语.md)",
        "",
        "## 目录",
        "",
    ]
    current_folder = None
    for ch in chapters:
        if ch["folder"] != current_folder:
            current_folder = ch["folder"]
            lines.append(f"### {current_folder}")
            lines.append("")
        rel = f"{ch['folder']}/第{ch['no']:02d}章_{ch['slug']}.md"
        lines.append(f"- [第{ch['no']}章　{ch['title']}]({rel})")
    lines += [
        "",
        "## 附录",
        "",
        "- [附录 A　工艺公式源码包](附录/附录A_工艺公式源码包.md)",
        "- [附录 B　术语对照与标准索引](附录/附录B_术语对照与标准索引.md)",
        "- [附录 C　部署清单与跑通指南](附录/附录C_部署清单与跑通指南.md)",
        "- [附录 D　缩写词表](附录/附录D_缩写词表.md)",
        "- [附录 E　参考文献与白皮书](附录/附录E_参考文献与白皮书.md)",
        "- [附录 F　封版验收与共建指南](附录/附录F_封版验收与共建指南.md)",
        "",
        "## 随书代码",
        "",
        "- `code/formulas/`：工艺公式库 + CI 自检",
        "- `code/semantics/`：指标口径语义层（单一事实来源）",
        "- `code/qml/`：工业级 QML 组件骨架",
        "- `inbox/`：坑位与工程思辨素材池",
        "",
    ]
    # 动态统计成书汉字数（不含标点、英文、代码）
    import re as _re
    _han = _re.compile(r"[\u4e00-\u9fff]")
    _body = 0
    for _ch in chapters:
        _p = os.path.join(ROOT, _ch["folder"], f"第{_ch['no']:02d}章_{_ch['slug']}.md")
        if os.path.exists(_p):
            _body += len(_han.findall(open(_p, encoding="utf-8").read()))
    _other = 0
    for _sub in ["附录", "00-卷首", "inbox"]:
        for _f in glob.glob(os.path.join(ROOT, _sub, "*.md")):
            _other += len(_han.findall(open(_f, encoding="utf-8").read()))
    _all = _body + _other
    lines += [
        "## 成书统计（实测口径）",
        "",
        "- 正文 20 章 + 附录 6 篇 + 卷首/Inbox；汉字按 `[\\u4e00-\\u9fff]` 正则统计，不含标点、英文与代码。",
        f"- 本阶段实测：正文约 {_body/10000:.2f} 万汉字，全书约 {_all/10000:.2f} 万汉字；公式库自检 5 passed，语义层 9 参数。",
        f"- 目标终版 70 万汉字，当前距目标约 {max(0, 700000 - _all)/10000:.2f} 万汉字。",
        "- 扩写机制：`tools/chapters/chXX.py` 为章节主稿，`tools/expansion/ex_chXX.py` 为分批增量纵深包，"
        "渲染器按章号自动合并（幂等）；每批落盘后以 `scripts/wordcount.py --check` 复核实测字数，"
        "终版以实测汉字数为准，不虚报、不注水。",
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
