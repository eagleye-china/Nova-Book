#!/usr/bin/env python3
"""长街十五部 · 确定性矢量图版（每章一幅，诗画同源）。

设计口径
--------
* 纯 SVG，零外部素材、零随机数、零网络；`feTurbulence` 纸纹固定 seed=17，
  重跑字节一致（与 `zhuangzi_plates.py` 同一套工程纪律）。
* 每幅三件套：**场景**（当代母题，非古装武侠）+ **题画诗**（竖排，取该章诗首行）
  + **印章**（每部一枚单字，右下角）。
* 设色取各书 palette（paper / ink / mid / accent），与程序化封面同源，
  于是「一部一个色系、一章一幅画、一画一句诗」。

章节 md 以 ``../../../../../../images/s02-NN-MM.svg`` 引用；合订本由 tools/build.py
改写为 ``../../../../images/``；MkDocs 由 docs/hooks.py 注入根 images/。
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IMG_DIR = ROOT / "images" / "2026/12/02"
W, H = 900, 620


def c(rgb: tuple[int, int, int], a: float = 1.0) -> str:
    """调色板元组 → SVG rgba()。"""
    return f"rgba({rgb[0]},{rgb[1]},{rgb[2]},{a})"


def _rng(seed: int):
    """线性同余伪随机：确定性、无 numpy 依赖、跨平台一致。"""
    state = seed & 0x7FFFFFFF

    def nxt(lo: int, hi: int) -> int:
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return lo + state % max(1, hi - lo + 1)

    return nxt


# ---------------------------------------------------------------- 当代母题


def m_skyline(rng, pal):
    """写字楼群：一栋楼有几十扇窗，每扇窗后是一种活法。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [f'<rect x="0" y="468" width="{W}" height="152" fill="{c(mid, 0.16)}"/>']
    x = 28
    while x < 840:
        bw = rng(64, 122)
        bh = rng(130, 340)
        top = 468 - bh
        out.append(
            f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" fill="{c(mid, 0.20)}" '
            f'stroke="{c(ink, 0.52)}" stroke-width="1.5"/>'
        )
        floors = max(3, bh // 40)
        for j in range(1, floors):
            y = top + j * (bh // floors)
            out.append(
                f'<path d="M{x + 6} {y} H{x + bw - 6}" stroke="{c(ink, 0.20)}" stroke-width="1"/>'
            )
        for _ in range(floors // 2):
            wx = x + rng(8, max(9, bw - 20))
            wy = top + rng(14, max(15, bh - 24))
            out.append(
                f'<rect x="{wx}" y="{wy}" width="9" height="8" fill="{c(acc, 0.75)}"/>'
            )
        x += bw + rng(8, 26)
    out.append(f'<circle cx="742" cy="126" r="34" fill="{c(acc, 0.18)}"/>')
    out.append(f'<circle cx="742" cy="126" r="34" fill="none" stroke="{c(acc, 0.55)}"/>')
    out.append(
        f'<path d="M0 468 H{W}" stroke="{c(ink, 0.65)}" stroke-width="2"/>'
    )
    return "\n".join(out)


def m_archery(rng, pal):
    """射箭：靶心与弓，风在两者之间。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = []
    for i, r in enumerate((96, 74, 52, 30, 12)):
        out.append(
            f'<circle cx="672" cy="300" r="{r}" fill="none" '
            f'stroke="{c(acc if i % 2 == 0 else ink, 0.55)}" stroke-width="{2.2 if i < 2 else 1.4}"/>'
        )
    out.append(
        f'<path d="M672 204 V396" stroke="{c(ink, 0.25)}" stroke-width="1"/>'
        f'<path d="M576 300 H768" stroke="{c(ink, 0.25)}" stroke-width="1"/>'
    )
    out.append(
        f'<path d="M232 148 Q150 300 232 452" fill="none" stroke="{c(ink, 0.85)}" stroke-width="6"/>'
    )
    out.append(
        f'<path d="M232 148 L232 452" stroke="{c(ink, 0.35)}" stroke-width="1.6"/>'
    )
    out.append(
        f'<path d="M244 300 H600" stroke="{c(ink, 0.7)}" stroke-width="2.4"/>'
    )
    out.append(f'<path d="M600 300 L578 290 L584 300 L578 310 Z" fill="{c(ink, 0.85)}"/>')
    for i in range(3):
        y = 236 + i * 62
        out.append(
            f'<path d="M300 {y} Q400 {y - 26} 500 {y}" fill="none" '
            f'stroke="{c(mid, 0.45)}" stroke-width="1.4"/>'
        )
    out.append(f'<path d="M0 520 H{W}" stroke="{c(ink, 0.45)}" stroke-width="1.6"/>')
    out.append(
        f'<path d="M120 520 Q220 496 320 518" fill="none" stroke="{c(mid, 0.5)}" stroke-width="1.4"/>'
    )
    return "\n".join(out)


def m_drone(rng, pal):
    """无人机：峡谷上方一台机器，四条桨各撑一角天。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<path d="M0 430 Q130 320 250 410 Q340 470 430 392 Q540 296 650 400 '
        f'Q770 490 900 380 L900 620 L0 620Z" fill="{c(mid, 0.18)}"/>',
        f'<path d="M0 500 Q200 468 420 498 T900 486 L900 620 L0 620Z" fill="{c(mid, 0.26)}"/>',
    ]
    cx, cy = 452, 244
    out.append(
        f'<rect x="{cx - 46}" y="{cy - 16}" width="92" height="34" rx="12" '
        f'fill="{c(ink, 0.78)}"/>'
    )
    for dx, dy in ((-92, -46), (92, -46), (-92, 46), (92, 46)):
        px, py = cx + dx, cy + dy
        out.append(
            f'<path d="M{cx} {cy} L{px} {py}" stroke="{c(ink, 0.7)}" stroke-width="3"/>'
        )
        out.append(
            f'<ellipse cx="{px}" cy="{py}" rx="42" ry="7" fill="none" '
            f'stroke="{c(acc, 0.7)}" stroke-width="2.4"/>'
        )
    out.append(f'<circle cx="{cx - 30}" cy="{cy + 26}" r="4" fill="{c(acc, 0.95)}"/>')
    for i in range(3):
        out.append(
            f'<path d="M{cx - 60 - i * 26} {cy + 60 + i * 12} Q{cx} {cy + 96 + i * 12} '
            f'{cx + 60 + i * 26} {cy + 60 + i * 12}" fill="none" '
            f'stroke="{c(mid, 0.42)}" stroke-width="1.2"/>'
        )
    out.append(
        f'<g stroke="{c(ink, 0.55)}" fill="none" stroke-width="1.6">'
        f'<circle cx="180" cy="466" r="5"/><path d="M180 471 V496 M180 480 L166 490 M180 480 L194 490"/>'
        f'</g>'
    )
    return "\n".join(out)


def m_rocket(rng, pal):
    """发射塔：垂直的一竖，把地面与天上连起来。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [f'<rect x="0" y="512" width="{W}" height="108" fill="{c(mid, 0.20)}"/>']
    for _ in range(26):
        out.append(
            f'<circle cx="{rng(40, 860)}" cy="{rng(40, 300)}" r="{rng(1, 2)}" '
            f'fill="{c(pal.get("text", ink), 0.55)}"/>'
        )
    cx = 420
    out.append(
        f'<path d="M{cx} 150 Q{cx + 30} 210 {cx + 30} 300 L{cx + 30} 512 '
        f'L{cx - 30} 512 L{cx - 30} 300 Q{cx - 30} 210 {cx} 150Z" '
        f'fill="{c(mid, 0.30)}" stroke="{c(ink, 0.8)}" stroke-width="2.4"/>'
    )
    out.append(
        f'<path d="M{cx} 150 Q{cx + 16} 196 {cx + 16} 250 L{cx - 16} 250 '
        f'Q{cx - 16} 196 {cx} 150Z" fill="{c(acc, 0.55)}" stroke="{c(ink, 0.6)}" stroke-width="1.6"/>'
    )
    out.append(
        f'<path d="M{cx - 44} 470 L{cx - 74} 512 M{cx + 44} 470 L{cx + 74} 512" '
        f'stroke="{c(ink, 0.7)}" stroke-width="3"/>'
    )
    for i in range(5):
        y = 300 + i * 42
        out.append(
            f'<path d="M{cx + 40} {y} H{cx + 120}" stroke="{c(ink, 0.5)}" stroke-width="2"/>'
            f'<path d="M{cx + 120} {y} V{y + 42}" stroke="{c(ink, 0.5)}" stroke-width="2"/>'
        )
    out.append(
        f'<path d="M{cx + 40} 240 V512" stroke="{c(ink, 0.45)}" stroke-width="2.4"/>'
    )
    for i in range(4):
        out.append(
            f'<path d="M{cx - 60 - i * 16} 512 Q{cx - 30} {540 + i * 10} {cx} {560 + i * 12}" '
            f'fill="none" stroke="{c(acc, 0.5 - i * 0.1)}" stroke-width="2"/>'
        )
    return "\n".join(out)


def m_subsea(rng, pal):
    """深潜：水面之上是天气，水面之下是另一套规矩。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<rect x="0" y="196" width="{W}" height="424" fill="{c(mid, 0.14)}"/>',
        f'<path d="M0 196 Q110 178 220 196 T440 196 T660 196 T900 196" fill="none" '
        f'stroke="{c(ink, 0.55)}" stroke-width="2"/>',
    ]
    for i in range(4):
        y = 300 + i * 70
        out.append(
            f'<path d="M0 {y} Q150 {y - 16} 300 {y} T600 {y} T900 {y}" fill="none" '
            f'stroke="{c(mid, 0.30)}" stroke-width="1.2"/>'
        )
    out.append(
        f'<g transform="translate(400 400)"><ellipse cx="0" cy="0" rx="118" ry="56" '
        f'fill="{c(ink, 0.72)}"/><rect x="-26" y="-84" width="52" height="32" rx="10" '
        f'fill="{c(ink, 0.72)}"/><circle cx="-46" cy="-6" r="15" fill="none" '
        f'stroke="{c(acc, 0.9)}" stroke-width="3"/><circle cx="46" cy="-6" r="15" fill="none" '
        f'stroke="{c(acc, 0.9)}" stroke-width="3"/><path d="M118 0 H150" '
        f'stroke="{c(acc, 0.5)}" stroke-width="10" stroke-linecap="round"/></g>'
    )
    for i in range(5):
        out.append(
            f'<circle cx="{690 + i * 16}" cy="{352 + i * 34}" r="{rng(2, 4)}" fill="{c(acc, 0.5)}"/>'
        )
    out.append(
        f'<path d="M120 520 Q200 500 280 522" fill="none" stroke="{c(mid, 0.55)}" stroke-width="1.6"/>'
    )
    return "\n".join(out)


def m_stage(rng, pal):
    """小剧场：幕布垂到台面，一束光把台口切成两半。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<rect x="0" y="470" width="{W}" height="150" fill="{c(mid, 0.16)}"/>',
        f'<path d="M0 470 H{W}" stroke="{c(ink, 0.55)}" stroke-width="2"/>',
        f'<path d="M116 470 V112 Q450 62 784 112 V470" fill="none" '
        f'stroke="{c(ink, 0.34)}" stroke-width="2"/>',
        f'<rect x="148" y="104" width="604" height="366" fill="{c(acc, 0.05)}"/>',
    ]
    for i in range(4):
        x = 150 + i * 34
        out.append(
            f'<path d="M{x} 110 C{x + 22} 240 {x - 8} 360 {x + 12} 470 '
            f'L{x + 30} 470 C{x + 8} 356 {x + 38} 236 {x + 26} 110 Z" '
            f'fill="{c(acc, 0.26)}"/>'
        )
        xr = 780 - i * 34
        out.append(
            f'<path d="M{xr} 110 C{xr - 22} 240 {xr + 8} 360 {xr - 12} 470 '
            f'L{xr - 30} 470 C{xr - 8} 356 {xr - 38} 236 {xr - 26} 110 Z" '
            f'fill="{c(acc, 0.26)}"/>'
        )
    out.append(
        f'<path d="M432 112 L520 470 L336 470 Z" fill="{c(acc, 0.13)}"/>'
    )
    out.append(
        f'<ellipse cx="428" cy="470" rx="96" ry="14" fill="{c(acc, 0.18)}"/>'
    )
    out.append(
        f'<g stroke="{c(ink, 0.82)}" stroke-width="3.4" fill="none">'
        f'<path d="M452 300 V470"/><path d="M452 300 Q452 262 484 262"/></g>'
        f'<circle cx="452" cy="292" r="11" fill="{c(ink, 0.82)}"/>'
    )
    return "\n".join(out)

def m_street(rng, pal):
    """旧街：脚手架比房子高，霓虹比招牌旧。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [f'<rect x="0" y="470" width="{W}" height="150" fill="{c(mid, 0.18)}"/>']
    x = 40
    for _i in range(5):
        bw = rng(110, 150)
        bh = rng(150, 230)
        top = 470 - bh
        out.append(
            f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" fill="{c(mid, 0.22)}" '
            f'stroke="{c(ink, 0.55)}" stroke-width="1.6"/>'
        )
        out.append(
            f'<path d="M{x + bw / 2:.0f} {top + 22} V470" stroke="{c(ink, 0.22)}" stroke-width="1"/>'
        )
        out.append(
            f'<rect x="{x + 14}" y="{top + 40}" width="{bw - 28}" height="34" fill="{c(acc, 0.22)}" '
            f'stroke="{c(acc, 0.5)}" stroke-width="1"/>'
        )
        x += bw + 12
    for i in range(3):
        bx = 452 + i * 92
        out.append(
            f'<path d="M{bx} 470 V112 M{bx + 62} 470 V112 M{bx} 180 H{bx + 62} '
            f'M{bx} 292 H{bx + 62} M{bx} 404 H{bx + 62}" stroke="{c(ink, 0.45)}" stroke-width="2.4"/>'
        )
    out.append(
        f'<path d="M452 112 H712" stroke="{c(ink, 0.5)}" stroke-width="3"/>'
    )
    out.append(
        f'<path d="M600 112 V44 H676 V112" fill="none" stroke="{c(ink, 0.4)}" stroke-width="2"/><path d="M638 44 H700" stroke="{c(ink, 0.4)}" stroke-width="3"/>'
    )
    out.append(
        f'<g stroke="{c(ink, 0.6)}" fill="none" stroke-width="2">'
        f'<path d="M180 470 V392"/><path d="M180 418 L146 388 M180 404 L212 376"/>'
        f'<circle cx="180" cy="378" r="16"/></g>'
    )
    return "\n".join(out)


def m_snow(rng, pal):
    """雪场：缆车悬在两座山之间，一根钢索就是一整条命。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<path d="M0 400 L180 168 L300 320 L400 210 L560 400 Z" fill="{c(mid, 0.20)}" '
        f'stroke="{c(ink, 0.45)}" stroke-width="1.6"/>',
        f'<path d="M420 400 L600 140 L760 330 L900 220 L900 400 Z" fill="{c(mid, 0.26)}" '
        f'stroke="{c(ink, 0.45)}" stroke-width="1.6"/>',
        f'<path d="M0 400 Q220 372 460 400 T900 392 V620 H0Z" fill="{c(mid, 0.14)}"/>',
        f'<path d="M150 250 L720 196" stroke="{c(ink, 0.55)}" stroke-width="2"/>',
    ]
    for x in (300, 470, 620):
        out.append(
            f'<path d="M{x} {238 - (x - 150) * 0.055:.0f} V{300 - (x - 150) * 0.055:.0f}" '
            f'stroke="{c(ink, 0.5)}" stroke-width="2"/>'
            f'<rect x="{x - 15}" y="{300 - (x - 150) * 0.055:.0f}" width="30" height="34" rx="4" '
            f'fill="{c(ink, 0.55)}"/>'
        )
    for _ in range(44):
        out.append(
            f'<circle cx="{rng(20, 880)}" cy="{rng(300, 600)}" r="{rng(1, 3)}" fill="{c(ink, 0.28)}"/>'
        )
    out.append(
        f'<path d="M0 470 Q200 448 420 470 T900 462" fill="none" stroke="{c(acc, 0.55)}" stroke-width="1.6"/>'
    )
    return "\n".join(out)


def m_paw(rng, pal):
    """雪原脚印：一条犬走过的线，比人走的更直。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<path d="M0 360 Q180 320 360 366 T720 348 T900 372 L900 620 L0 620Z" '
        f'fill="{c(mid, 0.16)}"/>'
    ]
    for i in range(9):
        x = 90 + i * 88
        y = 520 - i * 26 + rng(-8, 8)
        out.append(
            f'<g transform="translate({x} {y}) rotate({-12 + rng(-6, 6)})" fill="{c(ink, 0.42)}">'
            f'<ellipse cx="0" cy="0" rx="9" ry="11"/>'
            f'<circle cx="-11" cy="-14" r="4"/><circle cx="0" cy="-18" r="4"/>'
            f'<circle cx="11" cy="-14" r="4"/></g>'
        )
    out.append(
        f'<g transform="translate(690 300)" fill="{c(ink, 0.55)}" stroke="{c(ink, 0.55)}">'
        f'<ellipse cx="0" cy="0" rx="54" ry="26"/><path d="M46 -14 L84 -46 L96 -40 L66 -6Z"/>'
        f'<path d="M-44 12 L-52 44 M-18 16 L-22 46 M20 14 L26 46 M44 10 L50 42" '
        f'stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M-50 -18 Q-70 -34 -58 -46 Q-44 -40 -40 -22Z"/></g>'
    )
    out.append(
        f'<path d="M0 470 Q220 452 460 474 T900 466" fill="none" stroke="{c(acc, 0.5)}" stroke-width="1.6"/>'
    )
    return "\n".join(out)


def m_roof(rng, pal):
    """木构：斗拱一层层挑出去，挑的是力，也是分寸。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [f'<rect x="0" y="470" width="{W}" height="150" fill="{c(mid, 0.14)}"/>']
    out.append(
        f'<path d="M120 470 V300 M780 470 V300" stroke="{c(ink, 0.55)}" stroke-width="12"/>'
    )
    for i in range(4):
        y = 300 - i * 44
        w = 660 - i * 90
        x0 = 450 - w / 2
        out.append(
            f'<rect x="{x0:.0f}" y="{y}" width="{w:.0f}" height="22" fill="{c(mid, 0.28)}" '
            f'stroke="{c(ink, 0.6)}" stroke-width="2"/>'
        )
        for j in range(5):
            bx = x0 + 30 + j * (w - 60) / 4
            out.append(
                f'<rect x="{bx - 9:.0f}" y="{y - 18}" width="18" height="18" fill="{c(ink, 0.45)}"/>'
            )
    out.append(
        f'<path d="M150 146 Q450 66 750 146 Q790 160 810 196 Q560 128 300 196 Q180 214 150 146Z" '
        f'fill="{c(ink, 0.55)}" stroke="{c(ink, 0.8)}" stroke-width="2"/>'
    )
    out.append(
        f'<path d="M0 520 H{W}" stroke="{c(ink, 0.35)}" stroke-width="1.4"/>'
    )
    out.append(
        f'<path d="M700 470 V330 H790 V470" fill="none" stroke="{c(acc, 0.55)}" stroke-width="2"/>'
        f'<path d="M724 470 V352 H766 V470" fill="none" stroke="{c(acc, 0.35)}" stroke-width="1.6"/>'
    )
    return "\n".join(out)


def m_shelf(rng, pal):
    """旧书店：书脊是别人替你站好的队。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = []
    for row in range(3):
        y = 150 + row * 152
        out.append(
            f'<rect x="90" y="{y}" width="720" height="10" fill="{c(ink, 0.55)}"/>'
        )
        x = 104
        while x < 786:
            bw = rng(16, 34)
            bh = rng(96, 136)
            tilt = rng(-8, 8) if rng(0, 100) < 18 else 0
            out.append(
                f'<g transform="translate({x} {y}) rotate({tilt})">'
                f'<rect x="0" y="{-bh}" width="{bw}" height="{bh}" fill="{c(mid, 0.30)}" '
                f'stroke="{c(ink, 0.5)}" stroke-width="1.2"/>'
                f'<path d="M0 {-bh + 14} H{bw}" stroke="{c(acc, 0.45)}" stroke-width="1.4"/></g>'
            )
            x += bw + rng(2, 8)
    out.append(
        f'<rect x="72" y="126" width="756" height="470" fill="none" '
        f'stroke="{c(ink, 0.35)}" stroke-width="2"/>'
    )
    out.append(
        f'<g transform="translate(806 300)" stroke="{c(ink, 0.5)}" stroke-width="3" fill="none">'
        f'<path d="M0 260 V-40 M-26 -40 H26"/></g>'
    )
    return "\n".join(out)


def m_hospital(rng, pal):
    """急诊走廊：灯一直亮着，是因为总有人在等。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<path d="M0 0 H{W} V620 H0Z" fill="{c(mid, 0.08)}"/>',
    ]
    for i in range(6):
        t = i / 6
        y_top = 120 + t * 210
        y_bot = 560 - t * 190
        x_l = 90 + t * 300
        x_r = 810 - t * 300
        out.append(
            f'<path d="M{x_l:.0f} {y_top:.0f} H{x_r:.0f} M{x_l:.0f} {y_bot:.0f} H{x_r:.0f} '
            f'M{x_l:.0f} {y_top:.0f} V{y_bot:.0f} M{x_r:.0f} {y_top:.0f} V{y_bot:.0f}" '
            f'fill="none" stroke="{c(ink, 0.20)}" stroke-width="1.2"/>'
        )
    out.append(
        f'<path d="M330 190 H570 V300 H330Z" fill="{c(acc, 0.20)}" stroke="{c(acc, 0.55)}"/>'
    )
    out.append(
        f'<path d="M450 214 V276 M418 245 H482" stroke="{c(acc, 0.9)}" stroke-width="10"/>'
    )
    out.append(
        f'<g transform="translate(300 380)"><rect x="0" y="60" width="300" height="16" rx="8" '
        f'fill="{c(ink, 0.55)}"/><path d="M20 76 V120 M280 76 V120" stroke="{c(ink, 0.55)}" '
        f'stroke-width="4"/><path d="M0 60 Q40 34 80 60" fill="{c(mid, 0.45)}"/>'
        f'<rect x="90" y="34" width="120" height="26" rx="10" fill="{c(mid, 0.55)}" '
        f'stroke="{c(ink, 0.4)}"/></g>'
    )
    out.append(f'<circle cx="450" cy="90" r="8" fill="{c(acc, 0.85)}"/>')
    return "\n".join(out)


def m_rider(rng, pal):
    """雨夜骑手：一盏尾灯穿过整条街。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [f'<rect x="0" y="0" width="{W}" height="{H}" fill="{c(mid, 0.06)}"/>']
    for _ in range(60):
        x = rng(0, 940)
        y = rng(0, 620)
        ln = rng(18, 46)
        out.append(
            f'<path d="M{x} {y} L{x - 10} {y + ln}" stroke="{c(mid, 0.35)}" stroke-width="1.2"/>'
        )
    out.append(
        f'<path d="M0 500 H{W}" stroke="{c(ink, 0.45)}" stroke-width="2"/>'
    )
    for i in range(4):
        x = 120 + i * 210
        out.append(
            f'<path d="M{x} 500 V330" stroke="{c(ink, 0.4)}" stroke-width="4"/>'
            f'<path d="M{x - 16} 330 H{x + 16}" stroke="{c(ink, 0.4)}" stroke-width="4"/>'
            f'<circle cx="{x}" cy="322" r="10" fill="{c(acc, 0.55)}"/>'
        )
    out.append(
        f'<g transform="translate(430 452)">'
        f'<circle cx="0" cy="34" r="26" fill="none" stroke="{c(ink, 0.7)}" stroke-width="4"/>'
        f'<circle cx="96" cy="34" r="26" fill="none" stroke="{c(ink, 0.7)}" stroke-width="4"/>'
        f'<path d="M0 34 L34 0 H76 L96 34" fill="none" stroke="{c(ink, 0.7)}" stroke-width="4"/>'
        f'<rect x="-18" y="-56" width="60" height="52" rx="8" fill="{c(acc, 0.55)}" '
        f'stroke="{c(ink, 0.6)}" stroke-width="2"/>'
        f'<circle cx="-8" cy="-104" r="16" fill="{c(ink, 0.8)}"/>'
        f'<path d="M-2 -88 L34 -60" stroke="{c(ink, 0.8)}" stroke-width="6"/></g>'
    )
    out.append(f'<circle cx="536" cy="440" r="7" fill="{c(acc, 0.95)}"/>')
    for i in range(5):
        out.append(
            f'<path d="M{540 + i * 26} {440 + i * 2} H{620 + i * 26}" stroke="{c(acc, 0.20 - i * 0.03)}" '
            f'stroke-width="6"/>'
        )
    return "\n".join(out)


def m_turbine(rng, pal):
    """风场：三片叶在转，草一直伏着。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<path d="M0 430 Q200 400 420 432 T900 420 L900 620 L0 620Z" fill="{c(mid, 0.20)}"/>',
        f'<path d="M0 500 Q240 470 480 502 T900 492 L900 620 L0 620Z" fill="{c(mid, 0.30)}"/>',
    ]
    for _i, (x, y, s) in enumerate(((300, 300, 1.0), (600, 250, 0.72), (790, 322, 0.52))):
        out.append(
            f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-5 0 L-9 200 L9 200 L5 0Z" fill="{c(ink, 0.6)}"/>'
            f'<circle cx="0" cy="0" r="9" fill="{c(ink, 0.8)}"/>'
            f'<g stroke="{c(ink, 0.7)}" stroke-width="6" stroke-linecap="round">'
            f'<path d="M0 0 L0 -116"/><path d="M0 0 L100 58"/><path d="M0 0 L-100 58"/></g></g>'
        )
    for _i in range(26):
        x = rng(10, 890)
        y = rng(470, 600)
        out.append(
            f'<path d="M{x} {y} q6 -18 12 0" fill="none" stroke="{c(ink, 0.25)}" stroke-width="1.2"/>'
        )
    out.append(
        f'<g transform="translate(160 470)" fill="{c(ink, 0.55)}">'
        f'<path d="M0 0 q18 -34 40 -42 q30 -12 46 4 l26 10 l-10 14 l-30 -4 q-24 20 -46 26Z"/>'
        f'<path d="M14 2 v42 M34 -2 v44 M58 -4 v46" stroke="{c(ink, 0.55)}" stroke-width="5"/></g>'
    )
    out.append(
        f'<path d="M0 552 Q220 534 460 554 T900 546" fill="none" stroke="{c(acc, 0.45)}" stroke-width="1.4"/>'
    )
    return "\n".join(out)


def m_kitchen(rng, pal):
    """小厨房：两口锅，一把刀，三十年的火。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [f'<rect x="0" y="430" width="{W}" height="190" fill="{c(mid, 0.18)}"/>']
    out.append(
        f'<rect x="120" y="300" width="660" height="130" fill="{c(ink, 0.18)}" '
        f'stroke="{c(ink, 0.55)}" stroke-width="2"/>'
    )
    for cx in (330, 590):
        out.append(
            f'<ellipse cx="{cx}" cy="300" rx="104" ry="18" fill="{c(ink, 0.30)}" '
            f'stroke="{c(ink, 0.55)}"/>'
        )
        out.append(
            f'<path d="M{cx - 104} 300 Q{cx - 92} 236 {cx - 26} 232" fill="none" '
            f'stroke="{c(ink, 0.55)}" stroke-width="6"/>'
        )
        for i in range(4):
            out.append(
                f'<path d="M{cx - 60 + i * 32} 296 q-14 -40 4 -66 q18 -26 2 -52" fill="none" '
                f'stroke="{c(mid, 0.45)}" stroke-width="2"/>'
            )
    out.append(
        f'<path d="M300 452 h120 l-14 -86 h-92Z" fill="{c(mid, 0.35)}" stroke="{c(ink, 0.6)}" '
        f'stroke-width="2"/>'
    )
    out.append(
        f'<g transform="translate(470 452) rotate(-16)">'
        f'<path d="M0 0 h150 v34 h-150Z" fill="{c(ink, 0.62)}"/>'
        f'<path d="M-18 8 h26 v18 h-26Z" fill="{c(ink, 0.80)}"/></g>'
    )
    out.append(
        f'<path d="M140 250 q-30 -60 10 -96" fill="none" stroke="{c(acc, 0.40)}" stroke-width="2"/>'
        f'<circle cx="700" cy="180" r="26" fill="{c(acc, 0.16)}" stroke="{c(acc, 0.5)}"/>'
    )
    out.append(f'<path d="M0 560 H{W}" stroke="{c(ink, 0.25)}" stroke-width="1.4"/>')
    return "\n".join(out)


def m_opera(rng, pal):
    """戏台：一尺水袖甩出去，绕三圈才回到手上。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<rect x="0" y="470" width="{W}" height="150" fill="{c(mid, 0.14)}"/>',
        f'<path d="M0 470 H{W}" stroke="{c(ink, 0.55)}" stroke-width="2"/>',
        f'<path d="M96 470 V96 H704 V470" fill="none" stroke="{c(ink, 0.28)}" stroke-width="2"/>',
        f'<path d="M128 118 H672 V452 H128Z" fill="{c(acc, 0.05)}"/>',
        f'<path d="M150 452 H650" stroke="{c(ink, 0.2)}" stroke-width="1.4"/>',
    ]
    out.append(
        f'<g transform="translate(392 300)">'
        f'<circle cx="0" cy="-116" r="17" fill="{c(ink, 0.72)}"/>'
        f'<path d="M-20 -96 L20 -96 L30 74 L-30 74 Z" fill="{c(ink, 0.62)}"/>'
        f'<path d="M-30 74 L-38 150 M30 74 L38 150" stroke="{c(ink, 0.62)}" stroke-width="8"/></g>'
    )
    out.append(
        f'<path d="M374 216 C300 190 236 236 250 300 C262 356 336 356 360 306" '
        f'fill="{c(acc, 0.16)}" stroke="{c(acc, 0.55)}" stroke-width="2.4"/>'
    )
    out.append(
        f'<path d="M410 216 C500 176 596 214 604 286 C610 344 552 372 512 340" '
        f'fill="{c(acc, 0.13)}" stroke="{c(acc, 0.5)}" stroke-width="2.4"/>'
    )
    out.append(
        f'<path d="M508 330 L636 246" stroke="{c(ink, 0.7)}" stroke-width="4"/>'
        f'<path d="M630 250 L652 236" stroke="{c(acc, 0.8)}" stroke-width="7"/>'
        f'<path d="M492 340 L516 322" stroke="{c(ink, 0.7)}" stroke-width="7"/>'
    )
    out.append(
        f'<path d="M700 470 L760 120" stroke="{c(ink, 0.3)}" stroke-width="2.4"/>'
    )
    for i in range(3):
        out.append(
            f'<path d="M{700 + i * 20} 470 h{-40 - i * 6}" stroke="{c(ink, 0.12)}" stroke-width="1"/>'
        )
    return "\n".join(out)

def m_office(rng, pal):
    """空置办公室：百叶窗把光切成条，桌椅的印子还在。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [f'<rect x="0" y="470" width="{W}" height="150" fill="{c(mid, 0.12)}"/>']
    out.append(
        f'<rect x="92" y="112" width="330" height="246" fill="{c(mid, 0.13)}" '
        f'stroke="{c(ink, 0.42)}" stroke-width="2"/>'
    )
    for i in range(10):
        y = 124 + i * 24
        out.append(f'<path d="M100 {y} H414" stroke="{c(ink, 0.26)}" stroke-width="5"/>')
    out.append(f'<path d="M430 112 L556 470 L286 470 Z" fill="{c(acc, 0.10)}"/>')
    out.append(
        f'<g stroke="{c(ink, 0.52)}" fill="none" stroke-width="3">'
        f'<path d="M520 356 H752 V414 H520Z" fill="{c(mid, 0.16)}"/>'
        f'<path d="M552 414 V470 M724 414 V470"/></g>'
    )
    out.append(
        f'<g transform="translate(604 296)" stroke="{c(ink, 0.48)}" fill="none" stroke-width="3">'
        f'<rect x="0" y="0" width="92" height="60" rx="6"/>'
        f'<path d="M12 16 H80 M12 32 H66 M12 46 H56"/></g>'
    )
    out.append(
        f'<g stroke="{c(ink, 0.38)}" fill="none" stroke-width="2.4">'
        f'<path d="M168 402 q0 -44 42 -44 q42 0 42 44"/>'
        f'<path d="M210 402 V462 M186 462 H234"/></g>'
    )
    out.append(
        f'<path d="M700 150 q34 34 -12 66 q-40 28 -6 62" fill="none" '
        f'stroke="{c(mid, 0.40)}" stroke-width="1.6"/>'
    )
    out.append(f'<path d="M0 470 H{W}" stroke="{c(ink, 0.32)}" stroke-width="1.6"/>')
    return "\n".join(out)

def m_stairs(rng, pal):
    """楼梯间：灯亮一段，暗一段，人往上走时影子先到。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = []
    for flight in range(3):
        x0 = 70 + flight * 224
        y0 = 520 - flight * 122
        for step in range(7):
            x = x0 + step * 32
            y = y0 - step * 19
            out.append(
                f'<path d="M{x} {y} h32 v19 h-32Z" fill="{c(mid, 0.14)}" '
                f'stroke="{c(ink, 0.38)}" stroke-width="1.3"/>'
            )
    out.append(f'<path d="M86 508 L280 396 L326 420 L132 532Z" fill="{c(mid, 0.08)}"/>')
    out.append(
        f'<path d="M104 484 L292 368 M292 368 L292 300" fill="none" '
        f'stroke="{c(ink, 0.5)}" stroke-width="4"/>'
    )
    out.append(f'<path d="M588 232 L660 470 L516 470 Z" fill="{c(acc, 0.09)}"/>')
    out.append(f'<ellipse cx="588" cy="470" rx="74" ry="10" fill="{c(acc, 0.12)}"/>')
    out.append(f'<circle cx="588" cy="224" r="8" fill="{c(acc, 0.7)}"/>')
    out.append(
        f'<path d="M668 470 V216 H744 V470" fill="none" stroke="{c(ink, 0.32)}" stroke-width="2"/>'
        f'<path d="M688 300 H724 M688 244 H724" stroke="{c(ink, 0.18)}" stroke-width="1.4"/>'
        f'<path d="M676 470 L688 300 H724 L736 470" fill="none" stroke="{c(ink, 0.2)}"/>'
    )
    out.append(
        f'<g transform="translate(352 470)" fill="{c(ink, 0.5)}">'
        f'<circle cx="0" cy="-92" r="13"/><path d="M-12 -78 L12 -78 L17 -18 L-17 -18Z"/>'
        f'<path d="M-12 -18 L-18 26 M12 -18 L18 26" stroke="{c(ink, 0.5)}" stroke-width="6"/></g>'
    )
    return "\n".join(out)

MOTIFS = {
    "skyline": m_skyline,
    "archery": m_archery,
    "drone": m_drone,
    "rocket": m_rocket,
    "subsea": m_subsea,
    "stage": m_stage,
    "street": m_street,
    "snow": m_snow,
    "paw": m_paw,
    "roof": m_roof,
    "shelf": m_shelf,
    "hospital": m_hospital,
    "rider": m_rider,
    "turbine": m_turbine,
    "kitchen": m_kitchen,
    "opera": m_opera,
    "office": m_office,
    "stairs": m_stairs,
}


def _defs(pal: dict) -> str:
    paper, mid, acc = pal["paper"], pal["mid"], pal["accent"]
    return f"""
    <defs>
      <filter id="grain" x="0" y="0" width="100%" height="100%">
        <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="3" seed="17" result="n"/>
        <feColorMatrix in="n" type="saturate" values="0" result="g"/>
        <feComponentTransfer in="g" result="a">
          <feFuncA type="linear" slope="0.05"/>
        </feComponentTransfer>
        <feBlend in="SourceGraphic" in2="a" mode="multiply"/>
      </filter>
      <radialGradient id="vig" cx=".5" cy=".46" r=".78">
        <stop offset="0.55" stop-color="{c(paper, 0)}"/>
        <stop offset="1" stop-color="{c(mid, 0.22)}"/>
      </radialGradient>
      <linearGradient id="accfade" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="{c(acc, 0.30)}"/>
        <stop offset="1" stop-color="{c(acc, 0.02)}"/>
      </linearGradient>
    </defs>
    """


def render_plate(no: int, title: str, line: str, motif: str, seed: int, pal: dict) -> str:
    """一幅图版：纸底 + 场景 + 竖排题画诗 + 单字印。"""
    painter = MOTIFS[motif]
    scene = painter(_rng(seed), pal)
    seal = "".join(ch for ch in str(pal.get("seal", "诺")) if ch.strip())[:1] or "诺"
    poem = "".join(ch for ch in line if ch not in "，。；：、！？·「」“”（）—…,.;:!? ")
    poem = poem[:10]
    ty = 150
    poem_svg = "".join(
        f'<text x="830" y="{ty + i * 34}" font-family="serif" font-size="27" '
        f'text-anchor="middle" fill="{c(pal["ink"], 0.72)}">{ch}</text>'
        for i, ch in enumerate(poem)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="{title}">\n'
        f"<title>{title}</title>\n"
        + _defs(pal)
        + f'<rect width="{W}" height="{H}" fill="{c(pal["paper"])}" filter="url(#grain)"/>\n'
        + scene
        + "\n"
        + f'<rect width="{W}" height="{H}" fill="url(#vig)"/>\n'
        + f'<rect x="786" y="26" width="{W - 812}" height="{H - 52}" '
        f'fill="{c(pal["paper"], 0.94)}"/>\n'
        + f'<rect x="26" y="510" width="{W - 52}" height="{H - 536}" '
        f'fill="{c(pal["paper"], 0.78)}"/>\n'
        + f'<path d="M786 26 V{H - 26}" stroke="{c(pal["ink"], 0.16)}" stroke-width="1"/>\n'
        + poem_svg
        + "\n"
        + f'<rect x="26" y="26" width="{W - 52}" height="{H - 52}" fill="none" '
        f'stroke="{c(pal["ink"], 0.30)}" stroke-width="1"/>\n'
        + f'<text x="58" y="556" font-family="serif" font-size="25" '
        f'fill="{c(pal["ink"], 0.88)}">{title}</text>\n'
        + f'<text x="58" y="586" font-family="serif" font-size="13" '
        f'fill="{c(pal["ink"], 0.55)}">图版 {no:02d} · 小诺（Nova）AI 出版社</text>\n'
        + f'<g transform="translate(686 502)">'
        f'<rect x="0" y="0" width="58" height="58" rx="4" fill="{c(pal["accent"], 0.92)}"/>'
        f'<rect x="5" y="5" width="48" height="48" rx="2" fill="none" '
        f'stroke="{c(pal["paper"], 0.85)}" stroke-width="1.4"/>'
        f'<text x="29" y="41" text-anchor="middle" font-family="serif" font-size="31" '
        f'fill="{c(pal["paper"], 0.95)}">{seal}</text></g>\n'
        + "</svg>\n"
    )


def plate_path(seq: int, no: int) -> Path:
    return IMG_DIR / f"s02-{seq:02d}-{no:02d}.svg"


def write_plate(seq: int, no: int, title: str, line: str, motif: str, pal: dict) -> Path:
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    path = plate_path(seq, no)
    path.write_text(render_plate(no, title, line, motif, seq * 1000 + no, pal), encoding="utf-8")
    return path
