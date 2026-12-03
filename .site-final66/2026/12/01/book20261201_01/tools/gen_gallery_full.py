# books/book20261201_01/tools/gen_gallery_full.py
"""《PySide-Nova——QML 世界的新星》卷五画廊生成器（B 档：157 类型全量派生）。

A 档（``gen_gallery.py``）是手挑的 5 张 Usage 样板卡；B 档要回答另一个问题：
**「157 个类型，各自长什么样？」**——手挑不可扩展，所以 B 档的核心不是图，是
一套**可解释的派生规则**（挑哪些属性、给什么值、什么算「画出来了」）。

派生规则（全部机检、零人工挑选）
---------------------------------
1. **可实例化**：``kind == "component"`` 才入廊。单例（``singleton``）不可实例化，
   记 ``reason="singleton"`` 不入图——不假装渲染。
2. **挑属性**：只从冻结面 ``props`` 里挑，顺序为
   ① ``PREFERRED`` 白名单（有区分度且视觉可见的名字，如 text / variant / size / …）
   ② 其余按字母序；
   跳过 ``ro `` 只读、``_`` 私有、``DENY``（布局/模型/委托类，赋值会炸或不可见）、
   以及类型不在 ``SAFE_TYPES`` 的属性。**最多 3 个**——超过 3 个属性堆在一张
   360px 高的图里，读者只会看到一团糊。
3. **给值**：按声明类型生成字面量（string→双引号串、bool→true、int/real→数字、
   color→令牌），名字在 ``VALUES`` 里有专属值（如 ``modelValue: 0.6``）。
   值必须与声明类型同类——跨类型赋值会整类型加载失败（坑位 86 的邻居问题）。
4. **算不算画出来**：抓图后量「墨量」——标题带（顶部 34px）以外的区域内，
   与背景色差异 >8 的像素占比 <0.2% 判 ``empty``，**不入廊**。这一条专治
   ``NovaTr`` / ``NovaCardSection`` / ``NovaBreadcrumbsEl`` 这类「必须在父容器里
   才有意义」的子项——它们单独渲染就是一块空白，收进画廊是骗读者。

工程约束（坑位 49）
-------------------
Qt 6.12 / PySide6 在 Windows offscreen 下**累计 create 越多越容易堆损坏**
（探针：117 次 5/5 绿、234 次必崩）。因此本脚本**必须分片**：主进程只做规划与
汇总，渲染一律交给 ``--shard i/k`` 子进程（每片 8 个类型 × 2 态），崩了就重试，
重试仍崩如实记 ``crash``——不掩盖、不冒充全绿。

用法::

    python books/book20261201_01/tools/gen_gallery_full.py            # 全量（自动分片）
    python books/book20261201_01/tools/gen_gallery_full.py --limit 12  # 小样本试跑
    python books/book20261201_01/tools/gen_gallery_full.py --check     # 只校验产物齐备
    python books/book20261201_01/tools/gen_gallery_full.py --shard 0/6  # 内部用
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

BOOK_DIR = Path(__file__).resolve().parent.parent
NOVABOOK_ROOT = BOOK_DIR.parents[4]
NOVA_ROOT = NOVABOOK_ROOT.parent / "pyside-nova"
OUT_DIR = NOVABOOK_ROOT / "images" / "2026/12/01" / "gallery" / "b"
PLAN_PATH = Path(__file__).resolve().parent / "gallery_b_plan.json"

W, H = 640, 360
TITLE_BAND = 34          # 顶部标题带高度（量墨时排除）
SHARD_TYPES = 8          # 每片类型数（×2 态 = 16 次 create，远低于坑位 49 阈值）
MAX_PROPS = 3

SAFE_TYPES = {"string", "bool", "int", "real", "color"}

# 布局 / 模型 / 委托 / 内建几何：赋值要么会炸，要么不可见，要么改掉根布局
DENY = {
    "model", "delegate", "contentData", "sourceComponent", "anchors", "parent",
    "data", "resources", "states", "transitions", "layer", "palette", "font",
    "width", "height", "x", "y", "z", "opacity", "visible", "rotation",
    "contentItem", "background", "indicator", "contentWidth", "contentHeight",
    "implicitWidth", "implicitHeight", "focusPolicy", "activeFocusOnTab",
    "component", "keyNavigationWraps", "wheelEnabled", "spacing",
}

# 有区分度、视觉上看得见的属性名（顺序即优先级）
PREFERRED = [
    "text", "label", "title", "placeholder", "variant", "size", "dense", "rounded",
    "outlined", "bordered", "elevated", "disable", "loading", "selected", "icon",
    "modelValue", "value", "color", "tint", "accent", "type", "level", "severity",
    "progress", "count", "max", "min", "step", "checked", "readonly", "clearable",
]

# 专属值带类型标签：只有「字面量类型 == 声明类型」才采用，否则回落按类型生成
VALUES = {
    "text": ("string", '"示例文本"'),
    "label": ("string", '"标签"'),
    "title": ("string", '"标题"'),
    "placeholder": ("string", '"请输入…"'),
    "variant": ("string", '"outlined"'),
    "size": ("string", '"md"'),
    "icon": ("string", '"star"'),
    "type": ("string", '"info"'),
    "level": ("string", '"info"'),
    "severity": ("string", '"info"'),
    "modelValue": ("real", "0.62"),
    "progress": ("real", "0.62"),
    "value": ("real", "0.62"),
    "count": ("int", "3"),
    "max": ("int", "100"),
    "min": ("int", "0"),
    "step": ("int", "1"),
    "color": ("color", "NovaTheme.primary"),
    "tint": ("color", "NovaTheme.primary"),
    "accent": ("color", "NovaTheme.primary"),
    "dense": ("bool", "true"),
    "rounded": ("bool", "true"),
    "outlined": ("bool", "true"),
    "bordered": ("bool", "true"),
    "elevated": ("bool", "true"),
    "disable": ("bool", "true"),
    "clearable": ("bool", "true"),
    "selected": ("bool", "true"),
    "readonly": ("bool", "true"),
}

_FALLBACK = {"string": '"示例"', "bool": "true", "int": "1",
             "real": "0.5", "color": "NovaTheme.primary"}


# ── 规划（纯文件，不加载 Qt） ──────────────────────────────────────
def _manifest() -> dict:
    ver = (NOVA_ROOT / "src" / "pyside_nova" / "__about__.py").read_text(encoding="utf-8")
    version = next(ln.split("=", 1)[1].strip().strip("\"'")
                   for ln in ver.splitlines() if ln.startswith("__version__"))
    return json.loads((NOVA_ROOT / "api" / f"nova-api-{version}.json").read_text(encoding="utf-8"))


def _split_sig(sig: str) -> tuple[str, str]:
    """``name:type`` → (name, type)；只读成员的 ``ro `` 前缀单独剥掉。"""
    body = sig[3:] if sig.startswith("ro ") else sig
    name, _, typ = body.partition(":")
    return name.strip(), typ.strip()


def _literal(name: str, typ: str) -> str | None:
    if typ not in SAFE_TYPES:
        return None
    if name in VALUES:
        want, lit = VALUES[name]
        if want == typ:
            return lit
    return _FALLBACK[typ]


def pick_props(type_info: dict) -> list[tuple[str, str]]:
    """按规则挑 ≤3 个可安全赋值的属性 → [(name, literal)]。"""
    cands: dict[str, str] = {}
    for sig in type_info.get("props", []):
        if sig.startswith("ro "):          # 只读：赋不进
            continue
        name, typ = _split_sig(sig)
        if not name or name.startswith("_") or name in DENY:
            continue
        if typ not in SAFE_TYPES:
            continue
        lit = _literal(name, typ)
        if lit is not None:
            cands[name] = lit
    ordered = [n for n in PREFERRED if n in cands]
    rest = sorted(n for n in cands if n not in ordered)
    return [(n, cands[n]) for n in (ordered + rest)[:MAX_PROPS]]


def build_plan() -> dict:
    man = _manifest()
    entries = []
    for full, info in man["types"].items():
        name = full.rsplit(".", 1)[1]
        if info["kind"] != "component":
            entries.append({"type": full, "name": name, "module": info["module"],
                            "a11y": info["a11y"], "status": "skip", "reason": "singleton",
                            "props": []})
            continue
        props = pick_props(info)
        entries.append({"type": full, "name": name, "module": info["module"],
                        "a11y": info["a11y"], "status": "planned",
                        "props": [{"name": n, "value": v} for n, v in props]})
    planned = sum(1 for e in entries if e["status"] == "planned")
    return {"schema": "nova-gallery-b-plan/1", "source": f"nova-api-{man['apiVersion']}.json",
            "fingerprint": man["fingerprint"], "size": [W, H],
            "total_types": len(entries), "planned": planned,
            "skipped_singleton": len(entries) - planned, "entries": entries}


# ── 渲染（子进程内，加载 Qt） ──────────────────────────────────────
def _qml_for(entry: dict, dark: bool) -> str:
    name = entry["name"]
    assigns = "".join(f"\n            {p['name']}: {p['value']}" for p in entry["props"])
    used = " · ".join(
        f"{p['name']}: {p['value'].strip(chr(34)).replace(chr(34), chr(39))}"
        for p in entry["props"]) or "（无公共可视属性）"
    return f"""import QtQuick
import QtQuick.Controls
import Nova.Controls
import Nova.Behaviors
import Nova.Services
import Nova.Design
import Nova.Composite.LayoutShell

Rectangle {{
    width: {W}
    height: {H}
    color: NovaTheme.surface
    Component.onCompleted: NovaTheme.setDark({"true" if dark else "false"})

    Text {{
        id: title
        x: 16
        y: 10
        text: "{name}"
        color: NovaTheme.textColor
        font.pixelSize: 15
        font.bold: true
        font.family: NovaTheme.fontFamily
    }}

    Item {{
        anchors.top: parent.top
        anchors.topMargin: {TITLE_BAND}
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        anchors.margins: 16
        {name} {{
            anchors.centerIn: parent{assigns}
        }}
    }}

    Text {{
        x: 16
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 8
        text: "{used}"
        color: NovaTheme.textMuted
        font.pixelSize: 11
        font.family: NovaTheme.fontFamily
    }}
}}
"""


def _blame(errs: str, qml: str) -> str | None:
    """从真机报错里精确找出肇事属性名（供规则自动降级，不靠人工黑名单）。"""
    m = re.search(r'non-existent property "(\w+)"', errs)
    if m:
        return m.group(1)
    m = re.search(r'scene\.qml:(\d+):', errs)
    if m:
        line = int(m.group(1))
        lines = qml.splitlines()
        if 0 < line <= len(lines):
            hit = re.match(r"\s*(\w+):", lines[line - 1])
            if hit:
                return hit.group(1)
    return None


def _ink_ratio(img) -> float:
    """标题带以下区域的「墨量」：与左上角背景差异 >8 的像素占比。"""
    from PySide6.QtGui import QImage

    img = img.convertToFormat(QImage.Format.Format_ARGB32)
    bg = img.pixelColor(4, 4)
    step = 2
    ink = 0
    total = 0
    for y in range(TITLE_BAND + 4, H, step):
        for x in range(0, W, step):
            c = img.pixelColor(x, y)
            if (abs(c.red() - bg.red()) > 8 or abs(c.green() - bg.green()) > 8
                    or abs(c.blue() - bg.blue()) > 8):
                ink += 1
            total += 1
    return ink / total if total else 0.0


def render_shard(index: int, count: int) -> int:
    """渲染第 index/count 片。写 PNG + 返回本片结果 JSON 到 stdout（末行）。"""
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    os.environ.setdefault("QT_QUICK_CONTROLS_STYLE", "Basic")

    from PySide6.QtCore import QUrl
    from PySide6.QtGui import QColor, QFontDatabase, QGuiApplication
    from PySide6.QtQuick import QQuickView, QQuickWindow
    from pyside_nova import init_nova

    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    todo = [e for e in plan["entries"] if e["status"] == "planned"]
    limit = int(os.environ.get("GALLERY_B_LIMIT", "0") or 0)
    if limit:
        todo = todo[:limit]
    chunk = [e for i, e in enumerate(todo) if i % count == index]

    QGuiApplication.instance() or QGuiApplication([])
    for cand in ("C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/msyh.ttf"):
        if Path(cand).exists():
            QFontDatabase.addApplicationFont(cand)
            break
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    results = []
    with tempfile.TemporaryDirectory() as td:
        tmpdir = Path(td)
        for entry in chunk:
            row = {"type": entry["type"], "name": entry["name"],
                   "module": entry["module"], "a11y": entry["a11y"],
                   "props": [p["name"] for p in entry["props"]],
                   "dropped": [], "files": {}, "status": "ok"}
            local = {"props": list(entry["props"])}
            for dark, tag in ((True, "dark"), (False, "light")):
                qml = ""
                for _attempt in range(5):
                    case = dict(entry, props=local["props"])
                    qml = _qml_for(case, dark)
                    f = tmpdir / "scene.qml"
                    f.write_text(qml, encoding="utf-8")
                    probe = QQuickView()
                    init_nova(probe.engine())
                    probe.setResizeMode(QQuickView.SizeRootObjectToView)
                    probe.resize(W, H)
                    probe.setSource(QUrl.fromLocalFile(str(f)))
                    if probe.status() != QQuickView.Error:
                        probe.close()
                        probe.deleteLater()
                        break
                    errs = "; ".join(e.toString() for e in probe.errors())
                    probe.deleteLater()
                    bad = _blame(errs, qml)
                    if bad is None or bad not in [p["name"] for p in local["props"]]:
                        row["status"] = "qml_error"
                        row["detail"] = errs[:200]
                        break
                    local["props"] = [p for p in local["props"] if p["name"] != bad]
                    if bad not in row["dropped"]:
                        row["dropped"].append(bad)
                if row["status"] != "ok":
                    break
                if row["status"] != "ok":
                    continue
                out = OUT_DIR / f"{entry['name']}.{tag}.png"
                view = QQuickView()
                init_nova(view.engine())
                view.setResizeMode(QQuickView.SizeRootObjectToView)
                view.resize(W, H)
                view.setColor(QColor("#0b0d12") if dark else QColor("#f7f8fa"))
                view.setSource(QUrl.fromLocalFile(str(f)))
                if view.status() == QQuickView.Error:
                    errs = "; ".join(e.toString() for e in view.errors())[:160]
                    row["status"] = "qml_error"
                    row["detail"] = errs
                    view.deleteLater()
                    continue
                view.show()
                end = time.perf_counter() + 0.30
                while time.perf_counter() < end:
                    QGuiApplication.processEvents()
                    time.sleep(0.01)
                img = QQuickWindow.grabWindow(view)
                view.close()
                view.deleteLater()
                if img is None or img.isNull():
                    row["status"] = "grab_empty"
                    row["detail"] = "grabWindow 返回空图"
                    continue
                ratio = _ink_ratio(img)
                # 墨量只量暗态一次，省一半时间
                if dark and ratio < 0.002:
                    row["status"] = "empty"
                    row["detail"] = f"墨量 {ratio:.4%}（子项需父容器，单独渲染是空白）"
                    continue
                if not img.save(str(out), "PNG"):
                    row["status"] = "save_failed"
                    row["detail"] = str(out)
                    continue
                row["files"][tag] = f"{entry['name']}.{tag}.png"
                row.setdefault("ink", round(ratio, 5))
            if row["status"] != "ok":          # 半张图不留残影
                for name in row["files"].values():
                    (OUT_DIR / name).unlink(missing_ok=True)
                row["files"] = {}
            results.append(row)

    print("SHARD_RESULT " + json.dumps(results, ensure_ascii=False))
    return 0


# ── 主进程编排 ────────────────────────────────────────────────────
def _run_shard(index: int, count: int, plan: dict) -> list[dict] | None:
    for attempt in range(3):
        env = dict(os.environ)
        if os.environ.get("GALLERY_B_LIMIT"):
            env["GALLERY_B_LIMIT"] = os.environ["GALLERY_B_LIMIT"]
        proc = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--shard",
                               f"{index}/{count}"], check=False, capture_output=True,
                              text=True, env=env)
        for line in proc.stdout.splitlines():
            if line.startswith("SHARD_RESULT "):
                return json.loads(line[len("SHARD_RESULT "):])
        print(f"    [重试 {attempt + 1}/3] 片 {index}/{count} rc={proc.returncode}（坑位 49）")
    return None


def main(argv: list[str] | None = None) -> int:
    args = (argv if argv is not None else sys.argv[1:])
    if "--shard" in args:
        spec = args[args.index("--shard") + 1]
        index, count = (int(x) for x in spec.split("/"))
        return render_shard(index, count)

    plan = build_plan()
    PLAN_PATH.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[plan] {plan['total_types']} 类型 → 可派生 {plan['planned']} · "
          f"单例跳过 {plan['skipped_singleton']} · 法源 {plan['source']}")

    if "--check" in args:
        index_file = OUT_DIR / "index.json"
        if not index_file.exists():
            print("[check] FAIL · 缺 index.json（先跑生成器）")
            return 1
        data = json.loads(index_file.read_text(encoding="utf-8"))
        missing = [f"{t['name']}.{tag}.png" for t in data["types"]
                   for tag in ("dark", "light") if tag not in t["files"]]
        gone = [f for t in data["types"] for f in t["files"].values()
                if not (OUT_DIR / f).exists()]
        keep = {f for t in data["types"] for f in t["files"].values()}
        stale = sorted(p.name for p in OUT_DIR.glob("*.png") if p.name not in keep)
        if missing or gone or stale:
            print(f"[check] FAIL · 缺图 {missing[:5]} · 文件丢失 {gone[:5]} · 残留 {stale[:5]}")
            return 1
        print(f"[check] PASS · {len(data['types'])} 类型 × 2 态齐备 · "
              f"{len(data['not_rendered'])} 类未入廊（原因见 index.json）")
        return 0

    limit = None
    if "--limit" in args:
        limit = int(args[args.index("--limit") + 1])

    todo = [e for e in plan["entries"] if e["status"] == "planned"]
    if limit:
        todo = todo[:limit]
        os.environ["GALLERY_B_LIMIT"] = str(limit)
    count = max(1, (len(todo) + SHARD_TYPES - 1) // SHARD_TYPES)
    print(f"[render] {len(todo)} 类型 × 2 态 = {len(todo) * 2} 张 · 分 {count} 片（坑位 49 隔离）")

    rendered: list[dict] = []
    crashed: list[str] = []
    for i in range(count):
        part = _run_shard(i, count, plan)
        if part is None:
            crashed.append(f"片 {i}/{count}")
            continue
        rendered.extend(part)
        ok = sum(1 for r in part if r["status"] == "ok")
        print(f"  片 {i + 1}/{count}：{ok}/{len(part)} 出图")

    good = [r for r in rendered if r["status"] == "ok"]
    bad = [r for r in rendered if r["status"] != "ok"]
    index = {
        "schema": "nova-gallery-b-index/1",
        "source": plan["source"], "fingerprint": plan["fingerprint"],
        "size": plan["size"], "generated_by": "tools/gen_gallery_full.py",
        "rules": {
            "instanceable": "kind == component（单例不可实例化，不入图）",
            "props": f"PREFERRED 白名单优先 + 其余字母序，最多 {MAX_PROPS} 个，跳过只读/私有/布局模型类",
            "values": "按声明类型生成字面量；VALUES 只在类型匹配时采用；真机报错精确剔除肇事属性后重试",
            "ink": "标题带以下区域墨量 <0.2% 判 empty，不入廊",
        },
        "counts": {"planned": len(todo), "rendered": len(good),
                   "not_rendered": len(bad) + len(crashed) * 0,
                   "crashed_shards": len(crashed)},
        "types": good,
        "not_rendered": [{"type": r["type"], "status": r["status"],
                          "detail": r.get("detail", "")} for r in bad]
                       + [{"type": c, "status": "crash", "detail": "片级崩溃（坑位 49）"}
                          for c in crashed],
    }
    outline = OUT_DIR / "index.json"
    outline.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # 退场不留残影：旧轮次留下的、不在现行 index 里的 PNG 一律清除
    keep = {f for t in good for f in t["files"].values()}
    stale = sorted(p.name for p in OUT_DIR.glob("*.png") if p.name not in keep)
    for name in stale:
        (OUT_DIR / name).unlink()
    if stale:
        print(f"[清理] 退出旧轮次残留 PNG {len(stale)} 张：{stale[:5]}")

    print(f"\n✅ 入廊 {len(good)} 类型 × 2 态 = {len(good) * 2} 张 → {OUT_DIR}")
    if bad:
        by = {}
        for r in bad:
            by[r["status"]] = by.get(r["status"], 0) + 1
        print(f"[如实] 未入廊 {len(bad)} 类：{by}")
        for r in bad[:8]:
            print(f"   - {r['type']} · {r['status']} · {r.get('detail', '')[:70]}")
    if crashed:
        print(f"[如实] 崩溃分片 {len(crashed)}：{crashed}（坑位 49，不称全绿）")
    return 0 if not crashed else 1


if __name__ == "__main__":
    raise SystemExit(main())
