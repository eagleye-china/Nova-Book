# src/nova_book/studio/directives.py
"""订书单流水线 · 纯 Python 核心（零 Qt 依赖，唯一法源）。

CSA 19:22 交付：下达编书指令 → NovaDialog 二次确认 → 订书单落盘
``directives/orderYYYYMMDDhhmmss.md`` → 监视器发现 → 登记 → 著书 → 台账回报。

职责（全部接受 root 参数，便于自检在临时目录做真实往返，不污染仓库）：
  * 订单命名 / 原子落盘 / ``json`` 机器契约块解析 / 完整性校验
  * ``registry.json`` 单一法源状态机：pending → registered → drafted → done（幂等）
  * 著书骨架产物：``directives/work/<order_id>/``
  * 台账 GFM 报表与 ① 行回执 md

边界（铁律，零编造）：
  * **只写 ``<nova-book>/directives/``，绝不写 ``books/``** —— 三书已封版，
    ``wordcount.py`` 只统计 ``TARGETS`` 三本，订单产物汉字计入 **0**，账本零漂移。
  * 著书产物是**著作工单骨架**（著作计划 / 章节规划 / 卷首规划），不是正文；
    正式正文著述须 CSA 授权（会动 ``books/`` 与合订本账本），届时重算账本。
  * 零发布动作：T81 起发布权移交小诺（nova-forge git / pypi），本工单不产生发布动作。

11-30 补记（间歇 PermissionError 根治）：Qt 6.12 的 QFileSystemWatcher 会把订单
文件纳入 fileChanged 监视，Windows 下句柄 / 去抖重排会让 ``registry.json`` 的
``os.replace`` 偶发瞬时占用失败。现由 ``_REGISTRY_LOCK`` 串行化台账写、临时名带
pid/tid 防互相覆盖、``_atomic_replace`` 对瞬时 OSError 做 6 次退避重试；
仍是一次原子换名，状态机 / 幂等 / 零污染口径零改动。
"""
from __future__ import annotations

import json
import os
import re
import threading
import time
from datetime import datetime
from pathlib import Path

STUDIO_DIR = Path(__file__).resolve().parent

ORDER_PREFIX = "order"
ORDER_RE = re.compile(r"^order(\d{14})(?:_(\d+))?\.md$")
END_MARK = "<!-- end of order -->"
BLOCK_RE = re.compile(r"```json\s*(.*?)\s*```", re.S)
REGISTRY_NAME = "registry.json"
WORK_DIRNAME = "work"
STATUSES = ("pending", "registered", "drafted", "done", "failed")
DONE_STATUSES = ("registered", "drafted", "done")

# registry.json 单一法源：同一进程内多线程（watcher 去抖 / placeOrder 同步排队 /
# deliverOrder 失败重排）可能同时写同一份台账，锁 + 唯一临时名杜绝互相覆盖。
_REGISTRY_LOCK = threading.Lock()


def _atomic_replace(tmp: Path, target: Path) -> None:
    """原子换名 + Windows 瞬时占用退避重试。

    Qt 6.12 的 QFileSystemWatcher 会把订单文件纳入 fileChanged 监视，Windows
    下句柄与杀软/索引器会短暂锁住目标文件，``os.replace`` 偶发
    ``PermissionError``（自检实测：约 1/3 概率冒「订单处理异常」失败信号）。
    这里对瞬时 OSError 做有限退避，**仍是一次原子换名**，语义与判据零改动。
    """
    last: OSError | None = None
    for attempt in range(6):
        try:
            os.replace(tmp, target)
            return
        except OSError as exc:            # PermissionError 是 OSError 子类
            last = exc
            time.sleep(0.02 * (attempt + 1))
    raise OSError(f"原子换名重试 6 次仍失败：{tmp} → {target}: {last}") from last

REQUIRED_FIELDS = (
    "order_id", "created_at", "stamp", "title", "words",
    "author", "shape", "desc", "cover_first", "status",
)
_VOL_RE = re.compile(r"([0-9一二两三四五六七八九十]+)\s*卷")
_CHAP_RE = re.compile(r"([0-9一二两三四五六七八九十]+)\s*章")
_NUM_RE = re.compile(r"\d[\d,]*")
_CN_DIGITS = {
    "零": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4,
    "五": 5, "六": 6, "七": 7, "八": 8, "九": 9,
}


def _to_int(token: str) -> int:
    """「20」/「五」/「二十」→ int；未识别返回 0（不臆造）。"""
    if token.isdigit():
        return int(token)
    if "十" in token:
        left, _, right = token.partition("十")
        tens = _CN_DIGITS.get(left, 1) if left else 1
        ones = _CN_DIGITS.get(right, 0) if right else 0
        return tens * 10 + ones
    return _CN_DIGITS.get(token, 0)


def find_root() -> Path:
    """向上探测 nova-book 根（锚：pyproject.toml + reports/wordcount.json）。"""
    for p in (STUDIO_DIR, *STUDIO_DIR.parents):
        if (p / "pyproject.toml").is_file() and (p / "reports" / "wordcount.json").is_file():
            return p
    return STUDIO_DIR.parents[2]  # src/nova_book/studio → nova-book


NOVABOOK_ROOT = find_root()


def directives_dir(root: Path | None = None) -> Path:
    return (root or NOVABOOK_ROOT) / "directives"


def _now_stamp() -> str:
    return datetime.now().strftime("%Y%m%d%H%M%S")


def _now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


def _human(stamp: str) -> str:
    """20261129192530 → 2026-11-29 19:25:30（纯格式化，不做时间戳运算）。"""
    try:
        return datetime.strptime(stamp, "%Y%m%d%H%M%S").strftime("%Y-%m-%d %H:%M:%S")
    except ValueError:
        return stamp


def esc_md(value: object) -> str:
    """用户输入安全嵌入 Markdown 表格 / 列表（防换行 / 管道符破坏结构）。"""
    return (
        str(value if value is not None else "")
        .replace("\\", "\\\\")
        .replace("\r", " ")
        .replace("\n", " ")
        .replace("|", "\\|")
        .strip()
    )


def next_order_path(root: Path | None = None, stamp: str | None = None) -> Path:
    """秒级时间戳命名；同秒冲突追加 ``_2`` / ``_3``，绝不覆盖既有订单。"""
    stamp = stamp or _now_stamp()
    d = directives_dir(root)
    d.mkdir(parents=True, exist_ok=True)
    base = f"{ORDER_PREFIX}{stamp}"
    candidate = d / f"{base}.md"
    seq = 2
    while candidate.exists():
        candidate = d / f"{base}_{seq}.md"
        seq += 1
    return candidate


def build_order_md(o: dict) -> str:
    """订书单正文：人可读要素 + ``json`` 机器契约块 + 结束标记。"""
    block = json.dumps(o, ensure_ascii=False, indent=2, sort_keys=True)
    cover = "首创封皮（为本书创建主封皮）" if o["cover_first"] else "沿用既有封皮"
    lines = [
        f"# 订书单 · {o['order_id']}",
        "",
        "> 小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）",
        f"> 下单时间：{o['created_at']} · 状态 `{o['status']}` · 法源 `directives/registry.json`",
        "",
        "## 一、指令要素",
        "",
        f"- **书名**：《{esc_md(o['title'])}》",
        f"- **目标字数**：{esc_md(o['words']) or '（未指定）'}",
        f"- **著者**：{esc_md(o['author']) or '小诺（Nova）'}",
        f"- **卷 / 篇结构**：{esc_md(o['shape']) or '（未指定）'}",
        f"- **要求描述**：{esc_md(o['desc']) or '（未指定）'}",
        f"- **封皮**：{cover}",
        "",
        "## 二、机器契约（监视器据此解析，勿手改）",
        "",
        "```json",
        block,
        "```",
        "",
        "## 三、流水线",
        "",
        "1. 本订书单由「下达编书指令 → 对话框二次确认」落盘，状态 `pending`。",
        "2. 小诺监视 `directives/`，发现新订单后登记（`registered`）。",
        "3. 著书骨架产物写到 `directives/work/<order_id>/`（`drafted`）。",
        "4. 台账回写 `registry.json`，状态置 `done`，结果回工作室 ① 行报表。",
        "",
        "## 四、边界（铁律）",
        "",
        "- **不写 `books/`**：三书已封版，订单产物只在 `directives/` 内。",
        "- **不计入字数账本**：`wordcount.py` 只统计 `TARGETS` 三本，本单汉字计入 **0**，零虚报零注水。",
        "- **正式正文著述需 CSA 授权**（会动 `books/` 与合订本账本），本单只产出著作计划与骨架。",
        "- **零发布动作**：T81 起发布权移交小诺（nova-forge git / pypi），本工单不产生发布动作。",
        "",
        END_MARK,
        "",
    ]
    return "\n".join(lines)


def write_order(
    root: Path | None = None,
    fields: dict | None = None,
    stamp: str | None = None,
) -> tuple[Path, str, dict]:
    """原子落盘订书单：先写 ``.tmp`` 再 ``os.replace``，防监视器抓到半截文件。

    返回 ``(path, order_id, payload)``；``payload`` 同时供 UI 回执与自检机检。
    """
    src = dict(fields or {})
    stamp = stamp or _now_stamp()
    path = next_order_path(root, stamp)
    order_id = path.stem
    payload = {
        "order_id": order_id,
        "created_at": _human(stamp),
        "stamp": stamp,
        "title": str(src.get("title", "")),
        "words": str(src.get("words", "")),
        "author": str(src.get("author") or "小诺（Nova）"),
        "shape": str(src.get("shape", "")),
        "desc": str(src.get("desc", "")),
        "cover_first": bool(src.get("cover_first", True)),
        "status": "pending",
    }
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(build_order_md(payload), encoding="utf-8")
    _atomic_replace(tmp, path)  # 原子换名：watcher 只会看到完整文件
    return path, order_id, payload


def parse_order(path: Path) -> dict | None:
    """解析订书单；文件未完成 / 契约缺失 / 编号不符一律返回 None（去抖后重试）。"""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return None
    if END_MARK not in text:
        return None
    m = BLOCK_RE.search(text)
    if not m:
        return None
    try:
        data = json.loads(m.group(1))
    except (ValueError, TypeError):
        return None
    if not isinstance(data, dict) or any(k not in data for k in REQUIRED_FIELDS):
        return None
    if data["order_id"] != path.stem:
        return None
    return data


def load_registry(root: Path | None = None) -> dict:
    p = directives_dir(root) / REGISTRY_NAME
    if not p.is_file():
        return {"version": 1, "updated_at": "", "orders": {}}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("orders"), dict):
            return data
    except (OSError, ValueError):
        pass
    return {"version": 1, "updated_at": "", "orders": {}}


def save_registry(root: Path | None, reg: dict) -> None:
    d = directives_dir(root)
    d.mkdir(parents=True, exist_ok=True)
    reg["version"] = 1
    reg["updated_at"] = _now_iso()
    p = d / REGISTRY_NAME
    with _REGISTRY_LOCK:
        tmp = p.with_name(f"{p.name}.{os.getpid()}.{threading.get_ident()}.tmp")
        tmp.write_text(json.dumps(reg, ensure_ascii=False, indent=2, sort_keys=True),
                       encoding="utf-8")
        _atomic_replace(tmp, p)


def _new_entry(order_id: str, fields: dict) -> dict:
    return {
        "order_id": order_id,
        "title": str(fields.get("title", "")),
        "created_at": str(fields.get("created_at", "")),
        "status": "pending",
        "han_counted": 0,
        "note": "著作工单骨架，不计入 wordcount.py 三书账本",
    }


def register_order(root: Path | None, order_id: str, fields: dict) -> dict:
    """登记：pending → registered（幂等，已登记及之后状态直接返回）。"""
    reg = load_registry(root)
    orders = reg.setdefault("orders", {})
    entry = orders.get(order_id)
    if isinstance(entry, dict) and entry.get("status") in DONE_STATUSES:
        return entry
    if not isinstance(entry, dict):
        entry = _new_entry(order_id, fields)
    entry["status"] = "registered"
    entry["registered_at"] = _now_iso()
    orders[order_id] = entry
    save_registry(root, reg)
    return entry


def plan_chapters(shape: str, words: str) -> dict:
    """由订单「卷 / 篇结构」正则派生章节规划；未指定则不臆造章节。"""
    vol = _VOL_RE.search(shape or "")
    chap = _CHAP_RE.search(shape or "")
    n_vol = _to_int(vol.group(1)) if vol else 0
    n_chap = _to_int(chap.group(1)) if chap else 0
    num = _NUM_RE.search(str(words or ""))
    target = int(num.group(0).replace(",", "")) if num else 0
    per = target // n_chap if n_chap > 0 and target > 0 else 0
    return {
        "volumes": n_vol,
        "chapters": n_chap,
        "target_han": target,
        "han_per_chapter": per,
        "note": "由订单结构派生；规划值非实测，不计入三书账本" if n_chap > 0 else "订单未指定章节数，不臆造章节",
    }


def _render_plan(o: dict, plan: dict) -> str:
    cover = "首创封皮（为本书创建主封皮）" if o["cover_first"] else "沿用既有封皮"
    lines = [
        f"# 著作计划 · {esc_md(o['title'])}",
        "",
        f"> 订单 `{o['order_id']}` · 小诺（Nova）AI 出版社 · 著者唯一署名小诺（Nova）",
        "> 本文件是**著作工单骨架**，不是正文；汉字计入 0，不计入三书账本。",
        "",
        "## 一、订单要素（回执，零编造）",
        "",
        "| 项 | 值 |",
        "| --- | --- |",
        f"| 书名 | 《{esc_md(o['title'])}》 |",
        f"| 目标字数（汉字） | {esc_md(o['words']) or '（未指定）'} |",
        f"| 著者 | {esc_md(o['author']) or '小诺（Nova）'} |",
        f"| 卷 / 篇结构 | {esc_md(o['shape']) or '（未指定）'} |",
        f"| 要求描述 | {esc_md(o['desc']) or '（未指定）'} |",
        f"| 封皮 | {cover} |",
        "",
        "## 二、章节规划",
        "",
        f"> 口径：{plan['note']}。卷数 {plan['volumes']} · 章数 {plan['chapters']}"
        f" · 目标 {plan['target_han']:,} 汉字。",
        "",
    ]
    if plan["chapters"] > 0:
        lines += [
            "| 章次 | 规划汉字 | 状态 |",
            "| --- | ---: | :---: |",
        ]
        for i in range(1, plan["chapters"] + 1):
            lines.append(f"| 第 {i} 章 | {plan['han_per_chapter']:,} | 待著述 |")
    else:
        lines.append("_订单未给出章节数，章节表待 CSA 补要素后派生，本步不臆造。_")
    lines += [
        "",
        "## 三、验收口径（正式著述时）",
        "",
        "- `wordcount.py --check` / `--target all`：汉字 `[\\u4e00-\\u9fff]`，零虚报零注水。",
        "- `md_checker.py --all`：空壳 / 标题层级 / 表格合法性。",
        "- `build_book.py --book <id> --fast --no-docx`：合订本零漂移。",
        "",
        "## 四、边界（铁律）",
        "",
        "- 不写 `books/`：三书已封版；正式正文著述须 CSA 授权，届时重算账本与合订本。",
        "- 零发布动作：T81 起发布权移交小诺（nova-forge git / pypi），本工单不产生发布动作。",
        "",
        "<!-- artifact: 00_著作计划 -->",
        "",
    ]
    return "\n".join(lines)


def _render_volume(o: dict) -> str:
    cover = "首创主封皮（需 `make_covers.py` 派生 qrc 缩略 + 全尺寸母版）" \
        if o["cover_first"] else "沿用既有封皮，不新建资产"
    lines = [
        f"# 卷首骨架 · {esc_md(o['title'])}",
        "",
        f"> 订单 `{o['order_id']}` · **规划说明，尚未创建实物**",
        "",
        "## 三件套（规划）",
        "",
        "| 文件 | 用途 | 状态 |",
        "| --- | --- | :---: |",
        "| `00_封面.md` | 引用全尺寸主封皮 | 待 CSA 授权后创建 |",
        "| `01_扉页.md` | 书名 / 副标题 / 著者 / 出版社实名 | 待 CSA 授权后创建 |",
        "| `02_版权页.md` | 版权与边界声明 | 待 CSA 授权后创建 |",
        "",
        "## 封皮策略",
        "",
        f"- {cover}。",
        "- 书籍资产用 `images/` 全尺寸原图；UI 轮播才用 `resources/images/` qrc 缩略（两层分工，禁混用）。",
        "",
        "## 边界（铁律）",
        "",
        "- 卷首 md 一旦创建即计入 `wordcount.py` 汉字账本 → 须同步 `--write` 重算 + 重生成合订本，",
        "  `gap=0`、`merged==source` 零漂移后方可入仓。",
        "- 本骨架文件本身在 `directives/` 下，**不计入账本**。",
        "",
        "<!-- artifact: 01_卷首骨架 -->",
        "",
    ]
    return "\n".join(lines)


def draft_book(root: Path | None, order_id: str, fields: dict) -> dict:
    """著书：registered → drafted，生成著作工单骨架（幂等，已生成直接返回）。"""
    reg = load_registry(root)
    orders = reg.setdefault("orders", {})
    entry = orders.get(order_id)
    if isinstance(entry, dict) and entry.get("status") in ("drafted", "done"):
        return entry
    wd = directives_dir(root) / WORK_DIRNAME / order_id
    wd.mkdir(parents=True, exist_ok=True)
    plan = plan_chapters(str(fields.get("shape", "")), str(fields.get("words", "")))
    (wd / "00_著作计划.md").write_text(_render_plan(fields, plan), encoding="utf-8")
    (wd / "01_卷首骨架.md").write_text(_render_volume(fields), encoding="utf-8")
    files = ["00_著作计划.md", "01_卷首骨架.md"]
    if not isinstance(entry, dict):
        entry = _new_entry(order_id, fields)
    entry["status"] = "drafted"
    entry["drafted_at"] = _now_iso()
    entry["artifact_dir"] = f"directives/{WORK_DIRNAME}/{order_id}"
    entry["artifact_files"] = files
    entry["chapter_plan"] = plan
    orders[order_id] = entry
    save_registry(root, reg)
    return entry


def finish_order(root: Path | None, order_id: str, fields: dict | None = None) -> dict:
    """drafted → done（幂等）。"""
    reg = load_registry(root)
    orders = reg.setdefault("orders", {})
    entry = orders.get(order_id)
    if not isinstance(entry, dict):
        entry = _new_entry(order_id, fields or {})
    if entry.get("status") != "done":
        entry["status"] = "done"
        entry["done_at"] = _now_iso()
    orders[order_id] = entry
    save_registry(root, reg)
    return entry


def process_order(root: Path | None, order_id: str, fields: dict) -> dict:
    """登记 → 著书 → 完成，一次串联；全程幂等（重启 / 重复触发不重复著书）。"""
    register_order(root, order_id, fields)
    draft_book(root, order_id, fields)
    return finish_order(root, order_id, fields)


def scan_pending(root: Path | None = None) -> list[tuple[str, dict]]:
    """扫描未处理订单（重启补齐用）：完整且非 done 的订单。"""
    d = directives_dir(root)
    if not d.is_dir():
        return []
    reg = load_registry(root)
    out: list[tuple[str, dict]] = []
    for p in sorted(d.glob("order*.md")):
        if not ORDER_RE.match(p.name):
            continue
        data = parse_order(p)
        if data is None:
            continue
        entry = reg.get("orders", {}).get(data["order_id"])
        if isinstance(entry, dict) and entry.get("status") == "done":
            continue
        out.append((data["order_id"], data))
    return out


def registry_table_md(root: Path | None = None) -> str:
    """订书台台账（规范 GFM），供 ① 行报表与 --dump-data 共用。"""
    reg = load_registry(root)
    orders = reg.get("orders", {})
    lines = [
        "## 订书台 · 订单台账",
        "",
        "> 单一法源 `directives/registry.json` · 状态机"
        " `pending → registered → drafted → done` · 幂等（重启不重复著书）",
        "",
    ]
    if not orders:
        lines += [
            "_暂无订单。在 ① 编书行填写要素、经对话框二次确认后，订书单落盘即出现在此。_",
            "",
        ]
    else:
        lines += [
            "| 订单号 | 书名 | 状态 | 章节规划 | 产物 | 计入账本 |",
            "| --- | --- | :---: | --- | --- | :---: |",
        ]
        for oid in sorted(orders):
            e = orders[oid]
            plan = e.get("chapter_plan", {})
            chapters = f"{plan.get('chapters', 0)} 章" if plan else "—"
            art = e.get("artifact_dir", "—")
            lines.append(
                f"| `{oid}` | 《{esc_md(e.get('title', ''))}》 | `{e.get('status', '')}`"
                f" | {chapters} | `{art}` | {e.get('han_counted', 0)} |"
            )
        lines.append("")
    lines += [
        "**边界**：订单产物只在 `directives/` 内，不写 `books/`、不计入三书汉字账本、",
        "零发布动作（T81 起发布权移交小诺：nova-forge git / pypi）。",
        "",
    ]
    return "\n".join(lines)


def receipt_md(order_id: str, entry: dict | None = None,
               root: Path | None = None) -> str:
    """① 行报表回执：下单 / 处理完成后追加在指令单下方。"""
    state = entry.get("status", "pending") if isinstance(entry, dict) else "pending"
    art = entry.get("artifact_dir", "—") if isinstance(entry, dict) else "—"
    lines = [
        "## 订书回执",
        "",
        f"- **订单号**：`{order_id}` · 文件 `directives/{order_id}.md`",
        f"- **状态**：`{state}` · 台账 `directives/registry.json`",
        f"- **著书产物**：`{art}`（著作计划 + 卷首骨架，**不计入三书账本**）",
        "- 小诺已登记并著书（工单骨架）；正式正文著述须 CSA 授权。",
        "",
    ]
    return "\n".join(lines) + registry_table_md(root)


def orders_summary(root: Path | None = None) -> dict:
    """供 StudioFacade.orders Property / --dump-data 的数据快照。"""
    reg = load_registry(root)
    orders = reg.get("orders", {})
    return {
        "count": len(orders),
        "done": sum(1 for e in orders.values() if e.get("status") == "done"),
        "table_md": registry_table_md(root),
        "registry_path": "directives/registry.json",
        "watch_dir": "directives",
    }
