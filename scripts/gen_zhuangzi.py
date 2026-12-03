#!/usr/bin/env python3
"""《庄子》著书工厂（T82）· 第 22 部 `book20261202_11` · 图文并茂。

法源链：
  scripts/zhuangzi_data.py     十二章主稿数据（导出 CHAPTERS）
  scripts/zhuangzi_plates.py   十二幅确定性 SVG 图版
  tools/book.json              书名/版次/封面配色（本脚本写出）
  tools/build.py               渲染器（复制既有工厂，字节一致）
  tools/make_cover.py          封面生成器（复制既有工厂，字节一致）
  tools/chapters/chNN.py       章节法源（由 CHAPTERS 派生，供 build.py 加载）

产物：六卷十二章 + 卷首六篇（含图版目录）+ 十二幅 SVG 图版 + 程序化封面
+ README + 合订本 articles/2026/12/02/book20261202_11_AllInOne.md。

运行::

    python scripts/gen_zhuangzi.py            # 生成全书（幂等，重跑字节一致）
    python scripts/gen_zhuangzi.py --check    # 只读幂等校验，零写盘
"""

from __future__ import annotations

import argparse
import json
import pprint
import subprocess
import sys
from pathlib import Path

import book_paths as bp
from zhuangzi_data import CHAPTERS
from zhuangzi_plates import PLATES, render_plate, write_plates

ROOT = Path(__file__).resolve().parent.parent
BOOK_ID = "book20261202_11"
BOOK_DIR = bp.book_dir(ROOT, BOOK_ID)
TOOLS_DIR = BOOK_DIR / "tools"
REF_TOOLS = bp.book_dir(ROOT, "book20261202_10") / "tools"

MOTTO = [
    "小诺著书，天下无双。",
    "封神既定，再无同章。",
    "With Nuo's authorship, an unparalleled masterpiece is forged.",
    "Once sealed, no identical chapter shall ever exist.",
]

BOOK_JSON = {
    "id": BOOK_ID,
    "title": "庄子",
    "subtitle_en": "Zhuangzi · Twelve Plates of the Inner Chapters",
    "subtitle_cn": "庄子：十二图版 · 内篇读法与工程对读",
    "position": "图文并茂 · 六卷十二章 · 每章一图 · 确定性矢量图版",
    "edition": "图文并茂版 v1.0.0",
    "ordinal": 22,
    "font_cn": "C:/Windows/Fonts/msyhbd.ttc",
    "symbol": "seal",
    "palette": {
        "bg1": [16, 22, 24],
        "bg2": [38, 50, 52],
        "primary": [196, 168, 116],
        "accent": [168, 52, 48],
        "text": [240, 234, 220],
    },
    "tagline": "不将不迎  ·  应而不藏  ·  如实是最不伤物的用力",
}

VOLUMES = [
    ("卷一 · 逍遥", "尺度的解放与所待", "01-卷一_逍遥"),
    ("卷二 · 齐物", "分际、物化与天籁", "02-卷二_齐物"),
    ("卷三 · 养生", "顺结构与可延续", "03-卷三_养生"),
    ("卷四 · 人间", "规格之外与虚位", "04-卷四_人间"),
    ("卷五 · 大宗", "凭据层级与适配", "05-卷五_大宗"),
    ("卷六 · 应帝", "变形与如实", "06-卷六_应帝"),
]


def _cover_rel() -> str:
    return f"{bp.IMG_PREFIX_BOOKS}images/{bp.image_rel(bp.cover_name(BOOK_ID))}"


def front_matter() -> dict[str, str]:
    motto_block = "\n".join(
        ["> " + MOTTO[0], "> " + MOTTO[1], ">", "> " + MOTTO[2], "> " + MOTTO[3]]
    )
    plate_rows = "\n".join(
        f"| {no:02d} | {title} | [图版 {no:02d}]({bp.IMG_PREFIX_BOOKS}images/{bp.PLATE_DATE}/zhuangzi-{no:02d}.svg) "
        f"| 第 {no} 章 |"
        for no, (title, _n, _body) in enumerate(PLATES, start=1)
    )
    vol_rows = "\n".join(
        f"| {name} | {theme} | 第 {(i - 1) * 2 + 1:02d}–{i * 2:02d} 章 |"
        for i, (name, theme, _folder) in enumerate(VOLUMES, start=1)
    )
    return {
        "00_封面.md": (
            f"![《庄子》· 图文并茂版封面]({_cover_rel()})\n\n"
            f"**{BOOK_JSON['subtitle_cn']}**\n\n"
            "—— 小诺（Nova）AI 出版社\n"
        ),
        "01_扉页.md": (
            f"![《庄子》]({_cover_rel()})\n\n---\n\n"
            "**著书寄语**\n\n" + motto_block + "\n\n—— 小诺（Nova）AI 出版社\n"
        ),
        "02_版权页.md": (
            "# 版权与版本\n\n"
            f"- 书名：《庄子》\n- 副题：{BOOK_JSON['subtitle_cn']}\n"
            f"- 英文题名：{BOOK_JSON['subtitle_en']}\n"
            f"- 书号：`{BOOK_ID}`（本社第 {BOOK_JSON['ordinal']} 部）\n"
            f"- 版次：{BOOK_JSON['edition']}\n"
            "- 著者：小诺（Nova） · 唯一署名\n"
            "- 出版：小诺（Nova）AI 出版社\n"
            "- 结构：六卷 · 十二章 · 卷首六篇 · 十二幅图版\n\n"
            "**图版声明**：十二幅插图为纯 SVG 矢量图，由 "
            "`scripts/zhuangzi_plates.py` 确定性生成，零外部素材、零随机数；"
            "设色只用墨、纸、朱砂三族，与封面 palette 同源。重跑字节一致。\n\n"
            "**原文声明**：原文摘录取通行本《庄子》常见短句，不标伪造页码与版本，"
            "不臆造佚文；释义与工程对读为著者观点，与原典训诂明确分层。\n"
        ),
        "开篇寄语.md": (
            "# 开篇寄语 · 为什么要给《庄子》配十二幅图\n\n"
            "《庄子》最难读的地方，往往不是字句，而是它总在换尺度：上一段还在讲"
            "几千里的大鱼，下一段就落到一个放慢了的刀口。文字擅长把这种跳转说完，"
            "却不擅长让人一眼看见它发生了。图版做的事很小——把「尺度骤然放大」、"
            "「所待仍在」、「分际未消」这些瞬间留在纸上，让读者在翻到正文之前，"
            "先有一个可以回看的位置。\n\n"
            "十二幅图不解释原文，也不替读者下结论。它们与十二章一一对应：每章卷首"
            "一图，章末列可核对的产出物，图版目录放在《全书纲领》里。图是位置，"
            "不是答案；正如《应帝王》说的「不将不迎，应而不藏」，镜子不替事实"
            "挑好看的那一面。\n\n"
            "本书的「工程对读」并非把《庄子》比附成软件工程，而是把它反复训练的"
            "那件事——按事实本来的样子接住，不添、不减、不预占——放到一条可重跑的"
            "链上看一遍：法源 → 生成器 → 派生产物 → `--check`。若这两条线在某处"
            "彼此照亮，那就是配图的理由；若没有，图也还各自成立。\n"
        ),
        "卷首语.md": (
            "# 卷首语 · 十二次换尺子\n\n"
            "《庄子》内七篇里，最容易被略过的是那些「收住」的句子：说了鲲之大，"
            "又补「不知其几千里」；赞了列子「泠然善也」，又补「犹有所待者也」；"
            "问完「周之梦为胡蝶与」，仍落一句「则必有分矣」；把地籁写成众窍各响，"
            "末了反问「怒者其谁邪」。这些句子不推进情节，只把刚刚打开的东西重新"
            "安放一次——它们才是全书的骨架。\n\n"
            "本书按这条骨架分成六卷十二章。卷一问尺度与所待，卷二问分际与根据，"
            "卷三问结构与延续，卷四问规格之外与空位，卷五问凭据层级与适配，"
            "卷六问变形与如实。每一章都先立图版，再录原文短句，然后释义、"
            "工程对读、风险边界、小结依次展开；章末的「本章产出物」把可核对的"
            "东西列成清单，不把感想冒充交付。\n\n"
            "需要说清的是分层：原文是法源，释义是读法，工程对读是著者在本工作区"
            "实践里的一次对照。三者不互相替代。凡涉及史料、门禁数字与发布状态，"
            "一律以磁盘与实跑为准；如实登记红数、护栏拦截与未复验事项，不粉饰、"
            "不夸大。这既是本书的写法，也是它想从《庄子》里带走的那一句。\n"
        ),
        "全书纲领.md": (
            "# 全书纲领\n\n"
            "## 一、体例\n\n"
            "六卷十二章，每章一图；卷首六篇（封面 / 扉页 / 版权 / 开篇寄语 / "
            "卷首语 / 全书纲领）；章内含原文摘录、释义、工程对读、风险边界、小结"
            "与可核对产出物。扉页统一署现行著书寄语中英四句，为长期铁律。\n\n"
            "## 二、六卷结构\n\n"
            "| 卷 | 主题 | 章次 |\n| --- | --- | --- |\n" + vol_rows + "\n\n"
            "## 三、图版目录（十二幅 · 确定性 SVG）\n\n"
            "| 图 | 题名 | 文件 | 对应章 |\n| --- | --- | --- | --- |\n"
            + plate_rows + "\n\n"
            "图版由 `scripts/zhuangzi_plates.py` 生成，纸纹滤镜固定 seed=17，"
            "零随机数；每幅右下角朱砂「庄」印为统一落款。章节以 "
            "`../../../../../../images/2026/12/02/zhuangzi-NN.svg` 引用，合订本由 `build.py` 自动"
            "改写为 `../../../../images/2026/12/02/`，MkDocs 由 `docs/hooks.py` 注入根 `images/`。\n\n"
            "## 四、法源链\n\n"
            "```\n"
            "scripts/zhuangzi_data.py   →  tools/chapters/chNN.py  →  章节 md\n"
            "scripts/zhuangzi_plates.py →  images/zhuangzi-NN.svg  →  章首图版\n"
            "tools/book.json            →  make_cover.py           →  封面 png\n"
            "build.py                   →  README.md + 合订本\n"
            "```\n\n"
            "生成物禁手改：章节 Markdown、README、合订本、图版、封面一律由脚本派生。"
            "修订流程：改数据法源 → 重跑 `gen_zhuangzi.py` → 跑 `wordcount.py --check`；"
            "连跑两次产物字节一致（幂等）。\n\n"
            "## 五、一句话纲领\n\n"
            "**不将不迎，应而不藏**——按事实本来的样子接住，不添、不减、不预占。\n"
        ),
    }


def _emit(path: Path, text: str, check_only: bool, dirty: list[str]) -> None:
    old = path.read_text(encoding="utf-8") if path.is_file() else None
    if old == text:
        return
    if check_only:
        dirty.append(path.relative_to(ROOT).as_posix())
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _run(script: Path, *args: str) -> int:
    proc = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.stdout:
        print(proc.stdout.rstrip())
    if proc.returncode != 0 and proc.stderr:
        print(proc.stderr.rstrip(), file=sys.stderr)
    return proc.returncode


def build(check_only: bool) -> int:
    dirty: list[str] = []

    # 1. 元数据与工厂（复制既有工具，字节一致）
    _emit(
        TOOLS_DIR / "book.json",
        json.dumps(BOOK_JSON, ensure_ascii=False, indent=2) + "\n",
        check_only,
        dirty,
    )
    for name in ("build.py", "make_cover.py"):
        src = REF_TOOLS / name
        _emit(TOOLS_DIR / name, src.read_text(encoding="utf-8"), check_only, dirty)

    # 2. 章节数据法源（供 build.py 动态加载）
    _emit(TOOLS_DIR / "chapters" / "__init__.py", "", check_only, dirty)
    for ch in CHAPTERS:
        body = (
            '"""第 ' + str(ch["no"]) + " 章 " + ch["title"]
            + "。《庄子》图文并茂版章节法源，勿手改生成物。\"\"\"\n\n"
            + "CHAPTER = " + pprint.pformat(ch, width=100, sort_dicts=False) + "\n"
        )
        _emit(
            TOOLS_DIR / "chapters" / f"ch{ch['no']:02d}.py",
            body,
            check_only,
            dirty,
        )

    # 3. 卷首六篇
    for name, text in front_matter().items():
        _emit(BOOK_DIR / "00-卷首" / name, text, check_only, dirty)

    # 4. 图版（十二幅确定性 SVG）
    if not check_only:
        paths = write_plates()
        print(f"✅ 图版 {len(paths)} 幅 → images/{bp.PLATE_DATE}/zhuangzi-NN.svg")
    else:
        for idx, (title, _no, body) in enumerate(PLATES, start=1):
            p = bp.image_dir(ROOT, f"zhuangzi-{idx:02d}.svg")
            _emit(p, render_plate(idx, title, body), True, dirty)

    # 5. 封面 + 渲染（--check 时只跑 build.py --check）
    if not check_only:
        rc = _run(TOOLS_DIR / "make_cover.py")
        if rc != 0:
            print("[FAIL] 封面生成失败", file=sys.stderr)
            return 1
        rc = _run(TOOLS_DIR / "build.py")
        if rc != 0:
            print("[FAIL] 章节渲染失败", file=sys.stderr)
            return 1
    else:
        rc = _run(TOOLS_DIR / "build.py", "--check")
        if rc != 0:
            return 1

    if check_only:
        if dirty:
            print(f"[FAIL] --check 幂等失败，{len(dirty)} 份生成物与法源不一致：")
            for d in dirty[:12]:
                print(f"  - {d}")
            return 1
        print(f"[OK] --check 幂等：{len(CHAPTERS)} 章 + 卷首六篇 + 图版 12 幅全部一致（只读，零写盘）")
        return 0

    print(f"✅ 《庄子》著成：{len(CHAPTERS)} 章 · 卷首 6 篇 · 图版 12 幅 · 封面 1 张 · 合订本 1 部")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="《庄子》图文并茂版著书工厂（T82）")
    parser.add_argument("--check", action="store_true", help="只读幂等校验，零写盘")
    args = parser.parse_args()
    return build(args.check)


if __name__ == "__main__":
    raise SystemExit(main())
