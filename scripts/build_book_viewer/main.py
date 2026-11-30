# scripts/build_book_viewer/main.py
"""把 build_book.py 的控制台输出以 Markdown 格式渲染到 NovaCard + NovaMarkdown。

链路（与 pyside-nova examples/controls/markdown_demo 同源）：

    build_book.py 子进程 stdout（ANSI 色码 + emoji + 分隔线）
        -> console_to_markdown() 转译为结构化 Markdown
        -> ctx.setContextProperty("reportMd", ...)
        -> Main.qml 中 NovaCard { NovaMarkdown { markdown: reportMd } }

运行::

    python scripts/build_book_viewer/main.py --book book20261128_01 --fast --no-docx
    python scripts/build_book_viewer/main.py --raw-file path/to/captured.txt   # 用已捕获文本，免重跑构建

设计要点：
* 零第三方依赖：仅 PySide6 + pyside_nova；ANSI 剥离用标准库 re。
* 忠实转译：控制台出现的信息逐条保留，只补 Markdown 结构，不增删改语义。
* 自动探测 pyside-nova 仓库根并把 src 注入 sys.path，免手工设 PYTHONPATH。
* 已作为正式能力接入 build_book.py --gui：本模块的 console_to_markdown()/launch()
  被主脚本复用，构建完的 stdout 直接喂进同一渲染链路。
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

VIEWER_DIR = Path(__file__).resolve().parent
NOVABOOK_ROOT = VIEWER_DIR.parent.parent


def find_nova_src() -> Path:
    """向上探测 pyside-nova 的 src 目录。

    支持两种布局：pyside-nova 本体（src/pyside_nova）与平级工作区
    （Nova/pyside-nova/src，nova-book 与 pyside-nova 同级）。
    """
    for candidate in (VIEWER_DIR, *VIEWER_DIR.parents):
        for rel in (("src", "pyside_nova"), ("pyside-nova", "src", "pyside_nova")):
            probe = candidate.joinpath(*rel, "__init__.py")
            if probe.is_file():
                return probe.parent.parent
    return VIEWER_DIR.parents[-1] / "pyside-nova" / "src"


NOVA_SRC = find_nova_src()
if str(NOVA_SRC) not in sys.path:
    sys.path.insert(0, str(NOVA_SRC))

# ── ANSI / 换行归一化 ────────────────────────────────────────────
ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
BANNER_RE = re.compile(r"^=+\s*(.*?)\s*=+$")
TAG_RE = re.compile(r"^\s*\+?\s*\[([^\]]+)\]\s*(.*)$")
LABEL_VALUE_RE = re.compile(r"^(\S+)\s+(.+?)\s*:\s*(.*?)\s*$")

TAG_EMOJI = {
    "合并": "🔄", "成功": "✅", "跳过": "⏭️", "封面": "🖼️",
    "警告": "⚠️", "错误": "❌", "生成": "⚙️",
    # md_checker.py 的状态标签
    "扫描": "🔍", "完成": "✅", "空壳": "⚠️", "总结": "📋",
}


def strip_ansi(text: str) -> str:
    return ANSI_RE.sub("", text)


def _normalize_pipe_tables(text: str) -> str:
    """把控制台里空格填充的手写管道表转成规范 GFM 表格（如 md_checker --all 的汇总表）。

    连续 ≥2 行、每行含 ≥2 个 `|` 的块视为表格；块间夹的纯 `---/===` 装饰线一并吞掉。
    已是 GFM 分隔行 `| --- |` 的跳过。build_book 输出无管道行，不受影响。
    """
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        is_pipe = s.count("|") >= 2 and not re.fullmatch(r"\|[\s\-:|]+\|", s)
        if is_pipe:
            block = [s]
            j = i + 1
            while j < len(lines):
                nxt = lines[j].strip()
                if not nxt:
                    break
                if re.fullmatch(r"=+|-{3,}", nxt):
                    j += 1
                    continue
                if nxt.count("|") >= 2:
                    block.append(nxt)
                    j += 1
                else:
                    break
            if len(block) >= 2:
                rows = [[c.strip() for c in b.strip("|").split("|")] for b in block]
                ncol = max(len(r) for r in rows)
                rows = [r + [""] * (ncol - len(r)) for r in rows]
                out.append("| " + " | ".join(rows[0]) + " |")
                out.append("| " + " | ".join(["---"] * ncol) + " |")
                out.extend("| " + " | ".join(r) + " |" for r in rows[1:])
                i = j
                continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def console_to_markdown(raw: str, source_hint: str = "scripts/build_book.py") -> str:
    """把构建/扫描类脚本的控制台输出转译为结构化 Markdown（忠实保留每条信息）。

    source_hint: 注入首行引用块的来源标注，缺省为 build_book.py；
    md_checker.py 等同类脚本复用时传入自己的路径，保证来源如实。
    """
    text = strip_ansi(raw).replace("\r\n", "\n").replace("\r", "\n")
    text = _normalize_pipe_tables(text)
    out: list[str] = []
    report_rows: list[tuple[str, str]] = []
    report_at: int | None = None

    for line in text.split("\n"):
        s = line.strip()
        if not s:
            continue

        # 纯装饰分隔线（====/----）：报表段由 GFM 表格自身承载，跳过
        if re.fullmatch(r"=+|-{3,}", s):
            continue

        # 横幅 "========== 🚀 开始构建: book20261128_01 ==========" -> H1
        m = BANNER_RE.match(s)
        if m and m.group(1):
            out.append(f"# {m.group(1)}")
            continue

        # 报表标题 "📊 构建产物与耗时报表" -> H2 + 表格占位
        if s.startswith("📊"):
            report_at = len(out)
            out.append("")
            continue

        # 状态日志 "[合并] ..." "+ [封面] ..." -> 列表项
        m = TAG_RE.match(s)
        if m:
            tag, body = m.group(1), m.group(2)
            emoji = TAG_EMOJI.get(tag, "•")
            out.append(f"- {emoji} **[{tag}]** {body}".rstrip())
            continue

        # 报表行 "📚 全书总字数 : 105.2 万字" -> (指标, 数值)
        if report_at is not None:
            m = LABEL_VALUE_RE.match(s)
            if m:
                label = f"{m.group(1)} {m.group(2)}".strip()
                value = m.group(3).strip()
                report_rows.append((label, value))
                continue

        out.append(s)

    # 报表段填充 GFM 表格
    if report_at is not None and report_rows:
        table = ["| 指标 | 数值 |", "| --- | --- |"]
        table += [f"| {k} | {v} |" for k, v in report_rows]
        out[report_at] = "\n".join(table)

    # 段落拼接：列表项之间、GFM 表格行之间不插空行（否则表格被拆成散行），
    # 其余块之间保留一个空行。
    def block_kind(item: str) -> str:
        if item.startswith("- "):
            return "list"
        if item.startswith("|"):
            return "table"
        return "block"

    lines: list[str] = []
    prev_kind: str | None = None
    for item in out:
        kind = block_kind(item)
        contiguous = kind in ("list", "table") and kind == prev_kind
        if lines and not contiguous:
            lines.append("")
        lines.append(item)
        prev_kind = kind

    # 不再插入与窗口顶栏重复的 H2 标题：库组件 NovaMarkdown 的
    # onMarkdownChanged + Component.onCompleted 双重 rebuild 在真机上会让
    # 首块 H2 出现压扁残影（离屏 grabWindow 路径不复现）。改用引用行承接来源，
    # 首块为 H1「开始构建」，规避该竞态且信息不丢。
    header = f"> 源：`{source_hint}` 的 stdout · ANSI 色码已剥离 · 信息逐条保留\n\n"
    return header + "\n".join(lines).strip() + "\n"


def capture_output(book: str | None, fast: bool, no_docx: bool) -> str:
    """运行 build_book.py 并捕获 stdout（utf-8）。"""
    cmd = [sys.executable, str(NOVABOOK_ROOT / "scripts" / "build_book.py")]
    if book:
        cmd += ["--book", book]
    if fast:
        cmd += ["--fast"]
    if no_docx:
        cmd += ["--no-docx"]
    proc = subprocess.run(cmd, capture_output=True, cwd=NOVABOOK_ROOT)
    raw = proc.stdout.decode("utf-8", errors="replace")
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace")
        raw += f"\n[错误] 构建进程退出码 {proc.returncode}\n{err}"
    return raw


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="build_book 控制台输出 → NovaCard+NovaMarkdown 渲染")
    p.add_argument("--book", default="book20261128_01", help="书名目录（默认 book20261128_01）")
    p.add_argument("--fast", action="store_true", help="快速模式（跳过 PDF）")
    p.add_argument("--no-docx", action="store_true", help="跳过 DOCX")
    p.add_argument("--raw-file", type=Path, default=None, help="从文件读取已捕获的控制台文本，免重跑构建")
    p.add_argument("--from-stdin", action="store_true", help="从 stdin 读取控制台文本（供 build_book.py --gui 管道接入）")
    p.add_argument("--dump-md", type=Path, default=None, help="把转译后的 Markdown 另存一份（便于核对）")
    p.add_argument("--print-only", action="store_true", help="只打印转译后的 Markdown，不启动窗口")
    return p


# 单实例键：用 QLocalServer 做进程间单例。多次跑 --gui 时，后启动的实例
# 把新报表内容发给已有实例并退出，绝不新开第二个窗口——根治真机上
# 「两个窗口完全重合 → 内容叠成两层（两行引用/两个火箭/两套错位的表格）」。
_SINGLE_INSTANCE_KEY = "nova_build_book_viewer_single_instance"


def launch(md: str, source: str, auto_quit_ms: int = 0) -> int:
    """启动报表窗口（供本模块 main() 与 build_book.py --gui 共用）。

    auto_quit_ms: >0 时定时退出事件循环，供离屏自检用（正常交互为 0）。
    该模式下跳过单实例检测，避免自检实例被误判为「已有窗口」。
    """
    import json

    from PySide6.QtCore import QTimer
    from PySide6.QtGui import QGuiApplication
    from PySide6.QtNetwork import QLocalServer, QLocalSocket
    from PySide6.QtQml import QQmlApplicationEngine
    from pyside_nova import init_nova

    # 只把程序名交给 Qt：build_book.py --book/--gui 等是自定义参数，避免 Qt 未知参数告警。
    app = QGuiApplication(sys.argv[:1])
    app.setApplicationName("build_book 控制台报表")

    server = None
    if auto_quit_ms <= 0:
        probe = QLocalSocket()
        probe.connectToServer(_SINGLE_INSTANCE_KEY)
        if probe.waitForConnected(400):
            # 已有窗口在跑：把新内容交给它，本进程立即退出，绝不新开窗口。
            payload = json.dumps({"md": md, "source": source}, ensure_ascii=False)
            probe.write(payload.encode("utf-8"))
            probe.flush()
            probe.waitForBytesWritten(1000)
            probe.disconnectFromServer()
            print("报表窗口已在运行，已更新内容并置前（未新开窗口）。", file=sys.stderr)
            return 0
        # 首个实例：清理可能的僵死 server 后监听。
        QLocalServer.removeServer(_SINGLE_INSTANCE_KEY)
        server = QLocalServer()
        server.listen(_SINGLE_INSTANCE_KEY)

    engine = QQmlApplicationEngine()
    init_nova(engine)  # 注册 Nova.* QML 模块（单引擎，坑位 42）

    ctx = engine.rootContext()
    # 只注入字符串（坑位 70：QVariantList 的 Array.isArray() 为 False，这里不涉及）
    ctx.setContextProperty("reportMd", md)
    ctx.setContextProperty("reportSource", source)

    engine.load(str(VIEWER_DIR / "Main.qml"))
    if not engine.rootObjects():
        print("QML 加载失败", file=sys.stderr)
        return 1
    root = engine.rootObjects()[0]

    if server is not None:
        def on_new_connection():
            sock = server.nextPendingConnection()
            if sock is None:
                return
            sock.waitForReadyRead(1000)
            data = bytes(sock.readAll()).decode("utf-8", errors="replace")
            sock.disconnectFromServer()
            try:
                info = json.loads(data)
                # setContextProperty 同名更新会触发 QML binding → NovaMarkdown 重建一次。
                ctx.setContextProperty("reportMd", info.get("md", ""))
                ctx.setContextProperty("reportSource", info.get("source", ""))
                root.show()
                root.raise_()
                root.requestActivate()
            except Exception as exc:  # noqa: BLE001 - 跨进程消息容错，不让坏消息崩掉窗口
                print(f"[警告] 更新已有报表窗口失败：{exc}", file=sys.stderr)

        server.newConnection.connect(on_new_connection)

    if auto_quit_ms > 0:
        QTimer.singleShot(auto_quit_ms, app.quit)
    return app.exec()


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.raw_file:
        if not args.raw_file.is_file():
            print(f"文件不存在：{args.raw_file}", file=sys.stderr)
            return 2
        raw = args.raw_file.read_text(encoding="utf-8", errors="replace")
        source = args.raw_file.name
    elif args.from_stdin:
        raw = sys.stdin.read()
        source = "stdin（build_book.py --gui 管道）"
    else:
        raw = capture_output(args.book, args.fast, args.no_docx)
        source = f"build_book.py --book {args.book}"

    md = console_to_markdown(raw)

    if args.dump_md:
        args.dump_md.parent.mkdir(parents=True, exist_ok=True)
        args.dump_md.write_text(md, encoding="utf-8")

    if args.print_only:
        print(md)
        return 0

    return launch(md, source)


if __name__ == "__main__":
    sys.exit(main())
