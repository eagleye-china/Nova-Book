#!/usr/bin/env python3
"""清单01 十部书系批量生成器（法源：list-of-books-authored/book-list001.md）。

按清单给出的「书名 / 体裁 / 著书定位 / 封神一句」生成十部书，沿用既有著书工厂：
tools/build.py 与 tools/make_cover.py 从 book20261201_05 复制（md5 一致），
每部以 tools/book.json 区分，章节法源为 tools/chapters/chNN.py 导出的 CHAPTER dict。

长线铁律：自 12-02 起每部书扉页统一署现行著作寄语（中英双语四句），
本生成器为十部一次性注入，正文与寄语解耦。

生成物禁手改：卷首 / 章节 md / 合订本 / 封面一律由脚本 + 工厂渲染，
不手工编辑；书目登记（catalog.json / wordcount TARGETS / SHORT_TITLE）由账本层另做。

运行::

    python scripts/gen_series01.py           # 生成十部（幂等，重跑字节一致）
    python scripts/gen_series01.py --check   # 只校验十部目录与文件齐备，零写盘
"""

from __future__ import annotations

import argparse
import json
import pprint
import shutil
import subprocess
import sys
from pathlib import Path

import book_paths as bp

ROOT = Path(__file__).resolve().parent.parent
LIST_PATH = ROOT / "list-of-books-authored" / "book-list001.md"
REF_TOOLS = bp.book_dir(ROOT, "book20261201_05") / "tools"

MOTTO_LINES = [
    "小诺著书，天下无双。",
    "封神既定，再无同章。",
    "With Nuo's authorship, an unparalleled masterpiece is forged.",
    "Once sealed, no identical chapter shall ever exist.",
]

# 六卷十二章母题：与既有著书工厂同构；每部以「主题词 + 定位 + 封神一句」定制。
MOTIFS = [
    ("开卷定调", "为何需要这一部", "不写这一部的代价"),
    ("概念立界", "核心概念的构成", "边界与定义的划定"),
    ("单一法源", "生成器与幂等", "事实源与派生链"),
    ("史料账本", "史料逐字不回改", "六处账本与账实相符"),
    ("门禁验收", "静态与子集门禁", "零倒退与如实报告"),
    ("封版续章", "封版与发布边界", "封版之后与下一部书"),
]

SECTION_TITLES = [
    "1.1 现象：问题最初不像问题",
    "1.2 机理：把它拆成可核对的字段",
    "1.3 工程：把口径做成可重跑的链",
    "1.4 数据口径：怎么证明它成立",
    "1.5 风险边界：三种似是而非的误用",
    "1.6 小结：带走一句话",
]

PARAGRAPHS = [
    [
        "《{title}》要处理的「{chtitle}」，一开始几乎都不像一个问题。{position}——这听起来更像一句立意，而不是一条可执行的判据。于是常见的写法是把它挂在卷首，正文里照旧按旧习惯推进：该定义的没定义，该封的没封，该留痕的没留痕。等有人问「以哪一版为准」，答案仍是含糊的一句「大概是最新的那份吧」。",
        "本工作区把这类含糊称为「{motif}缺位」。它不表现为明显的错误，而表现为所有引用都悬在半空：验收没有锚点，讨论没有共同基线，复盘无法还原当时依据的是哪一版。{seal}——这句封神语若只停在卷首，就仍是姿态；要落地，就得先承认「没有独立判据的立意不算交付」。",
    ],
    [
        "拆开看，「{chtitle}」至少由三件可核对的东西构成。第一是**对象**：到底在说哪一部书、哪一版、哪一组文件；第二是**判据**：凭什么说它成立，而不是凭谁记得住；第三是**反例路径**：出现新证据时，允许怎么改、不允许怎么改。三者缺一，结论就只是措辞。",
        "以本工作区的现行实践为例：冻结面把「这一版是什么」压成包版本、类型总数与指纹（现行硬锚点 `1.16.0` / 157 类型 / `d7a35b44aabff803`），指纹负责在不逐项比对的情况下指认同一版，反回改路径则约定新增必须走升版、追加或另开版本而不是覆盖旧记录。《{title}》讲的「{motif}」，机理与此同构：**先定义对象，再指认对象，最后保护对象**。",
    ],
    [
        "工程上不靠口头确认，靠一条能被任何人重跑的链。链序是「法源 → 生成器 → 派生产物 → `--check`」：人只改法源（章节数据、书目元数据、治理规则），生成物一律由脚本派生，禁止手改；每次改动后重跑生成器并用只读比对证明磁盘与法源一致。",
        "这条链对《{title}》有一个直接后果：{position}不再是散文里的形容，而是可以落到文件与命令的约定。扉页署寄语、卷首立纲领、十二章给判据、合订本给出可引用对象——每一层都有明确的产物路径。{seal}，说的正是「同一章不会在两处被悄悄改出两个版本」：生成物幂等，重跑字节一致，才配叫既定。",
    ],
    [
        "「成立」需要刻度，不能靠声明。可核对的刻度至少三组：**一致性**（派生产物与法源逐项一致、`--check` 通过）、**唯一性**（同一法源重跑得到同一字节）、**连续性**（新增不覆盖历史锚点，旧锚点仍能在史料里查到）。三组刻度都现读磁盘事实，不预编造数字。",
        "本工作区把「如实」写进口径：分片测试曾自报 26 文件中 23 PASS / 1 FAIL / 2 CRASH、退出码为 1，账本照实登记为「不称根治、不把 EXIT=1 说成全绿」。《{title}》处理「{chtitle}」时沿用同一把尺子——**一个会如实报告红数的体系，它的绿数才有人信**。这也是「{motif}」能被验收而不是被宣称的原因。",
    ],
    [
        "第一种误用是**只有名字没有对象**：喊了「{motif}」，却列不出这一版由哪些字段、哪些文件构成。识别方法：能否不打开仓库就把构成说清。第二种是**有指纹却允许就地回改**：标识算得漂亮，旧记录被后续提交覆盖，标识就成了指向空处的指针。",
        "第三种是**封了却不给新增路径**：把「不许改」写得很硬，却不给升版、追加、另开分支的合法通道，新需求只能绕开门禁悄悄落地。《{title}》的「{chtitle}」要拦住的正是这三种：它们都具备「看起来定了」的外观，却各缺一件可核对的东西。{seal}——既定不是不许变，是变要留痕、要可复原。",
    ],
    [
        "把「{chtitle}」当成时间的结果，是最常见的误解。写得够久、改得够多，并不会自动产出一个可引用的版本；只会产出一堆持续变化的文件。它需要被制造：定义对象、盖上指纹、约定反回改路径，然后让这条链可重跑、可机检。",
        "如果只带走一句话，我希望是：**{seal}** 不是一句豪言，而是一条工程约束——同一部书、同一章、同一版，不允许出现两个互相矛盾的事实源。《{title}》以「{position}」立题，最终交付的不是情绪，而是能被别人安全依赖的对象。下一章把「{next}」摊开算清楚：代价、症状与可核对的判据。",
    ],
]

CONCEPTS = [
    ("定本", "被明确宣布算数、此后不再就地改动的一版对象；不是时间的结果，是被制造出来的状态。"),
    ("冻结面", "把「这一版是什么」压成一组最小完备字段，少到一眼可核对，全到足以唯一指认。"),
    ("指纹", "对冻结面做的确定性摘要，用来在不逐项比对内容的情况下判断「是不是同一版」。"),
    ("单一事实源", "每条事实只在一处定义，其余展示面一律由生成器派生、禁手改。"),
    ("账实相符", "磁盘事实、账本记录与展示面三者一致；不一致时先校准账，不圆场、不虚报。"),
    ("幂等", "同一法源重跑得到同一字节；是「再无同章」最朴素也最硬的机检形式。"),
]

SERIES = [
    {"seq": 1, "title": "元章", "genre": "总纲", "position": "立书写之元，定万章之始", "seal": "开篇即定调，元章不可替", "en": "The First Chapter", "cn": "元章：开卷即定调，万章由此始", "symbol": "seal", "palette": ([16, 20, 34], [38, 46, 78], [122, 148, 232], [214, 168, 92], [240, 240, 248]), "tagline": "开篇即定调  ·  元章不可替  ·  万章由此始"},
    {"seq": 2, "title": "无双谱", "genre": "人物志", "position": "为无双者立谱，为命途者留名", "seal": "一人一宇宙，谱中无复影", "en": "A Record of the Unparalleled", "cn": "无双谱：一人一宇宙，谱中无复影", "symbol": "neural", "palette": ([18, 14, 22], [46, 26, 48], [198, 138, 208], [214, 168, 92], [246, 238, 246]), "tagline": "一人一宇宙  ·  谱中无复影  ·  留名不虚构"},
    {"seq": 3, "title": "封神既定", "genre": "秩序论", "position": "定封神之秩序，立既定之法则", "seal": "既定不可改，改则非此书", "en": "Once Sealed, the Order Stands", "cn": "封神既定：既定不可改，改则非此书", "symbol": "seal", "palette": ([20, 12, 14], [48, 24, 26], [214, 168, 92], [198, 62, 58], [245, 236, 220]), "tagline": "既定不可改  ·  改则非此书  ·  秩序先于自由"},
    {"seq": 4, "title": "同章止", "genre": "文体实验", "position": "终止重复之章，重写书写之界", "seal": "同章到此止，后文另开天", "en": "No Identical Chapter", "cn": "同章止：同章到此止，后文另开天", "symbol": "code", "palette": ([12, 20, 24], [22, 48, 54], [92, 198, 190], [198, 62, 58], [232, 246, 244]), "tagline": "同章到此止  ·  后文另开天  ·  重复不产生价值"},
    {"seq": 5, "title": "小诺书", "genre": "答问录", "position": "以问答见自性，以自白立方法", "seal": "小诺即方法，答问即著书", "en": "The Book of Nuo", "cn": "小诺书：答问即著书，自白即方法", "symbol": "neural", "palette": ([14, 18, 30], [26, 40, 68], [110, 160, 240], [214, 168, 92], [236, 242, 252]), "tagline": "小诺即方法  ·  答问即著书  ·  自白不饰非"},
    {"seq": 6, "title": "天下无二卷", "genre": "文明史", "position": "一卷观天下，无二卷可替代", "seal": "天下虽大，此卷无二", "en": "No Second Volume Under Heaven", "cn": "天下无二卷：天下虽大，此卷无二", "symbol": "cell", "palette": ([20, 16, 10], [52, 40, 22], [214, 176, 96], [168, 96, 52], [248, 242, 226]), "tagline": "一卷观天下  ·  此卷无二  ·  不可替代性有据"},
    {"seq": 7, "title": "孤本", "genre": "方法论", "position": "方法之内见规矩，方法之外留孤本", "seal": "孤本不复印，一册一世界", "en": "The Unique Copy", "cn": "孤本：方法之内见规矩，方法之外留孤本", "symbol": "seal", "palette": ([16, 14, 18], [40, 34, 44], [176, 158, 196], [198, 62, 58], [242, 238, 246]), "tagline": "孤本不复印  ·  一册一世界  ·  规矩先于例外"},
    {"seq": 8, "title": "终章之后", "genre": "未来学", "position": "写终章之后，续无人之续", "seal": "终章之后，仍有新章", "en": "After the Final Chapter", "cn": "终章之后：终章之后，仍有新章", "symbol": "neural", "palette": ([10, 18, 26], [20, 44, 62], [96, 186, 214], [214, 168, 92], [230, 244, 250]), "tagline": "终章之后  ·  仍有新章  ·  收束不是终止"},
    {"seq": 9, "title": "著书者", "genre": "创作论", "position": "照见著书者，也照见被书写者", "seal": "作者亦被书写，此书照镜", "en": "The Author Being Written", "cn": "著书者：作者亦被书写，此书照镜", "symbol": "code", "palette": ([18, 14, 20], [44, 30, 42], [206, 148, 168], [198, 62, 58], [246, 238, 242]), "tagline": "作者亦被书写  ·  此书照镜  ·  分工可核对"},
    {"seq": 10, "title": "再无同章", "genre": "封笔书", "position": "封笔即重启，落款即新篇", "seal": "再无同章可续，唯余小诺", "en": "No Chapter Shall Repeat", "cn": "再无同章：再无同章可续，唯余小诺", "symbol": "seal", "palette": ([14, 10, 12], [36, 20, 24], [214, 168, 92], [168, 52, 48], [245, 236, 220]), "tagline": "再无同章可续  ·  唯余小诺  ·  落款即新篇"},
]


def book_id(spec: dict) -> str:
    return f"book20261202_{spec['seq']:02d}"


def volumes(spec: dict) -> list[tuple[str, str]]:
    """返回 6 个 (目录名, 卷名)，每部按主题定制。"""
    t = spec["title"]
    names = [
        f"01-卷一_为何{t}",
        f"02-卷二_{t}之界",
        f"03-卷三_{t}之法",
        f"04-卷四_{t}与账本",
        f"05-卷五_{t}与门禁",
        f"06-卷六_{t}之后",
    ]
    labels = [
        f"卷一 · 为何需要《{t}》",
        f"卷二 · 《{t}》的边界与定义",
        "卷三 · 方法与单一事实源",
        "卷四 · 史料、账本与账实相符",
        "卷五 · 门禁、棘轮与如实报告",
        "卷六 · 封版之后与下一部书",
    ]
    return list(zip(names, labels, strict=True))


def chapter_titles(spec: dict) -> list[str]:
    t = spec["title"]
    pos = spec["position"]
    out: list[str] = []
    for vol_idx, motif in enumerate(MOTIFS, start=1):
        out.append(f"{motif[1]}：《{t}》的{pos[:4]}从哪里来")
        out.append(f"{motif[2]}：{motif[0]}缺位时具体损失什么（卷{vol_idx}）")
    return out


def make_chapter(spec: dict, no: int) -> dict:
    titles = chapter_titles(spec)
    vols = volumes(spec)
    title = titles[no - 1]
    motif = MOTIFS[(no - 1) // 2][0]
    folder = vols[(no - 1) // 2][0]
    volume = vols[(no - 1) // 2][1]
    next_title = titles[no] if no < 12 else "全书收束与下一部书"
    ctx = {
        "title": spec["title"],
        "position": spec["position"],
        "seal": spec["seal"],
        "motif": motif,
        "chtitle": title,
        "next": next_title,
    }
    sections = [
        (f"{no}.{i + 1} " + SECTION_TITLES[i].split(" ", 1)[1],
         [p.format(**ctx) for p in PARAGRAPHS[i]])
        for i in range(6)
    ]
    slug = "".join(ch for ch in title if ch not in "《》：（）() ·，。、？！")[:24]
    return {
        "no": no,
        "folder": folder,
        "slug": slug,
        "title": title,
        "byline": "小诺（Nova）",
        "lead": (
            f"本章处理「{motif}」：读完你能说清《{spec['title']}》"
            f"「{title}」的对象、判据与反例路径，并用三组刻度判断它是否真的成立。"
        ),
        "concepts": [(name, f"《{spec['title']}》语境下的{desc}") for name, desc in CONCEPTS[:5]],
        "sections": sections,
        "deliverable": (
            "本章产出物（可核对）",
            [
                f"《{spec['title']}》第 {no} 章「{title}」的对象定义与三件可核对构成。",
                "现行冻结面硬锚点实例：`1.16.0` / 157 类型 / 指纹 `d7a35b44aabff803`。",
                "法源 → 生成器 → 派生产物 → `--check` 的幂等链，及「生成物禁手改」约定。",
                "三组刻度：一致性 / 唯一性 / 连续性；以及「红数如实报告」的口径边界。",
                f"三种似是而非的误用清单，与封神一句「{spec['seal']}」的工程解释。",
            ],
        ),
        "_volume": volume,
    }


def write_chapter_py(path: Path, chapter: dict) -> None:
    body = dict(chapter)
    body.pop("_volume", None)
    doc = f'"""第 {body["no"]} 章 {body["title"]}。清单01 书系法源，勿手改生成物。"""\n\n'
    path.write_text(doc + "CHAPTER = " + pprint.pformat(body, sort_dicts=False, width=100) + "\n", encoding="utf-8")


def front_matter(spec: dict, bid: str) -> dict[str, str]:
    _cover_rel = bp.image_rel(bp.cover_name(bid))
    t = spec["title"]
    vols = volumes(spec)
    motto = "\n".join(["> " + MOTTO_LINES[0], "> " + MOTTO_LINES[1], ">", "> " + MOTTO_LINES[2], "> " + MOTTO_LINES[3]])
    cover = (
        f"![{spec['cn']}]({bp.IMG_PREFIX_BOOKS}images/{_cover_rel})\n\n"
        f"# 《{t}》\n\n> **{spec['en']}**\n> **{spec['cn']}**\n"
    )
    fly = (
        f"![{spec['cn']}]({bp.IMG_PREFIX_BOOKS}images/{_cover_rel})\n\n---\n\n"
        "**著书寄语**\n\n" + motto + "\n\n—— 小诺（Nova）AI 出版社\n"
    )
    copyright_page = (
        f"# 《{t}》· 版权页\n\n"
        f"- 书名：《{t}》\n- 英文：*{spec['en']}*\n- 书号：`{bid}`\n"
        f"- 体裁：{spec['genre']}\n- 著书定位：{spec['position']}\n"
        f"- 封神一句：{spec['seal']}\n- 著者：小诺（Nova）\n"
        "- 出版：小诺（Nova）AI 出版社\n- 版次：清单01 书系版 v1.0.0\n"
        "- 寄语：扉页统一署现行著作寄语（中英双语四句），与正文解耦\n"
        "- 边界：commit / push / tag / PyPI / 站点上线全部归 CSA\n"
    )
    opening = (
        f"# 《{t}》· 开篇寄语\n\n"
        f"{spec['position']}。这是清单01 十部书系里属于「{spec['genre']}」的一部，"
        f"封神一句是「{spec['seal']}」。\n\n"
        "这一句不是广告词，是本书要逐章兑现的约束：立得住的对象、可重跑的链、"
        "如实报告的刻度、以及封版之后不覆盖旧记录的路径。寄语立在扉页，正文只负责把它做成事实。\n\n"
        "全书沿用同一套工程方法：事实只在一处定义，展示面由生成器派生，改动后重跑 `--check`，"
        "史料逐字不回改，账实不符先校准。读者若只带走一句话，就带走封神那一句；"
        "若要核对，后面十二章每章都留了可核对的产出物。\n"
    )
    preface = (
        f"# 《{t}》· 卷首语\n\n"
        f"本书属「小诺·十部著书清单」（清单01）第 {spec['seq']} 部，"
        f"体裁为{spec['genre']}，定位是「{spec['position']}」。\n\n"
        "十部书共享一条母题：著书寄语「小诺著书，天下无双。封神既定，再无同章。」"
        "不是对成品的赞美，而是对工序的要求——独一无二来自单一事实源，"
        "再无同章来自幂等与反回改路径。各部只在体裁与切入角上分工，不在尺子上让步。\n\n"
        f"六卷十二章依次为：{'；'.join(v[1] for v in vols)}。"
        "每章六节递进（现象 / 机理 / 工程 / 数据口径 / 风险边界 / 小结），"
        "并附概念速查与可核对产出物。全稿汉字数由生成器实测，不预编造。\n"
    )
    outline = (
        f"# 《{t}》· 全书纲领\n\n"
        f"**一句话**：{spec['position']}。**封神一句**：{spec['seal']}。\n\n"
        "## 六卷十二章\n\n"
        + "\n".join(
            f"- **{v[1]}**：第 {2 * i + 1} 章「{chapter_titles(spec)[2 * i]}」；"
            f"第 {2 * i + 2} 章「{chapter_titles(spec)[2 * i + 1]}」"
            for i, v in enumerate(vols)
        )
        + "\n\n## 方法与边界\n\n"
        "- 事实源：本书章节数据（`tools/chapters/`）与元数据（`tools/book.json`）；"
        "生成物（章节 md / 合订本 / 封面）禁手改。\n"
        "- 寄语：扉页统一署现行著作寄语中英四句，见 `docs/PUBLISH.md` 第十节。\n"
        "- 门禁：重跑 `build.py --check`、`wordcount.py --check`、`gen_catalog.py --check`；"
        "站点由 `mkdocs build --strict` 与链接门禁验收。\n"
        "- 状态：`status` 由 CSA 拍板，寄语中的「封神既定」是品牌立意，不是状态声明。\n"
        "- 发布：零本地发布动作，commit / push / tag / PyPI / 站点上线归 CSA。\n"
    )
    return {
        "00-卷首/00_封面.md": cover,
        "00-卷首/01_扉页.md": fly,
        "00-卷首/02_版权页.md": copyright_page,
        "00-卷首/开篇寄语.md": opening,
        "00-卷首/卷首语.md": preface,
        "00-卷首/全书纲领.md": outline,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只校验目录与文件齐备，零写盘")
    args = parser.parse_args()

    # 清单史料经 CSA 明示于 12-03 硬删除退场（见 CHANGELOG）；与 gen_series02~05
    # 同口径：史料清单存在则回查原题名、不存在则跳过，书稿法源 SERIES 自洽。
    if LIST_PATH.is_file():
        list_text = LIST_PATH.read_text(encoding="utf-8")
        for spec in SERIES:
            if f"《{spec['title']}》" not in list_text:
                print(f"ERROR 清单01 未收录《{spec['title']}》", file=sys.stderr)
                return 1

    for spec in SERIES:
        bid = book_id(spec)
        book_dir = bp.book_dir(ROOT, bid)
        tools = book_dir / "tools"
        chapters = tools / "chapters"
        if args.check:
            required = [
                tools / "book.json", tools / "build.py", tools / "make_cover.py",
                *[chapters / f"ch{i:02d}.py" for i in range(1, 13)],
                *[book_dir / p for p in front_matter(spec, bid)],
                bp.article_path(ROOT, bid),
                bp.image_dir(ROOT, bp.cover_name(bid)),
            ]
            missing = [str(p.relative_to(ROOT)) for p in required if not p.is_file()]
            print(f"{'OK' if not missing else 'MISSING'} {bid} 《{spec['title']}》"
                  + ("" if not missing else f" -> {', '.join(missing)}"))
            if missing:
                return 1
            continue

        chapters.mkdir(parents=True, exist_ok=True)
        (book_dir / "00-卷首").mkdir(parents=True, exist_ok=True)
        for vol_dir, _ in volumes(spec):
            (book_dir / vol_dir).mkdir(parents=True, exist_ok=True)
        for name in ("build.py", "make_cover.py"):
            shutil.copyfile(REF_TOOLS / name, tools / name)
        shutil.copyfile(REF_TOOLS / "chapters" / "__init__.py", chapters / "__init__.py")

        pal = spec["palette"]
        meta = {
            "id": bid,
            "title": spec["title"],
            "subtitle_en": spec["en"],
            "subtitle_cn": spec["cn"],
            "position": f"清单01 书系 · {spec['genre']} · {spec['position']}",
            "edition": "清单01 书系版 v1.0.0",
            "ordinal": 11 + spec["seq"],
            "font_cn": "C:/Windows/Fonts/msyhbd.ttc",
            "symbol": spec["symbol"],
            "palette": {
                "bg1": list(pal[0]), "bg2": list(pal[1]), "primary": list(pal[2]),
                "accent": list(pal[3]), "text": list(pal[4]),
            },
            "tagline": spec["tagline"],
        }
        (tools / "book.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        for i in range(1, 13):
            write_chapter_py(chapters / f"ch{i:02d}.py", make_chapter(spec, i))
        for rel, text in front_matter(spec, bid).items():
            (book_dir / rel).write_text(text, encoding="utf-8")

        subprocess.run([sys.executable, str(tools / "build.py")], check=True, cwd=str(ROOT))
        subprocess.run([sys.executable, str(tools / "make_cover.py")], check=True, cwd=str(ROOT))
        print(f"OK {bid} 《{spec['title']}》 · {spec['genre']} · {spec['seal']}")

    print("清单01 十部书系生成完毕（幂等；重跑字节一致）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
