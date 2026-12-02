"""梁羽生十五部 · 图版母题扩展（新增六种当代场景，复用清单02 的确定性引擎）。

只 **新增** 母题键，不改写 `series02/plates02.py` 任何既有母题的绘制逻辑；
因此清单02 十五部曲的 68 幅图版重跑字节一致（可用 `gen_series02.py --check` 复核）。

新增：`trail`（山路救援）· `forge`（焊接车间）· `rail`（高铁轨道）·
      `quay`（码头吊装）· `camp`（草原营地）· `rain`（台风夜雨）。

约束：主体一律止于 x ≤ 752，让出右侧 88px 题跋栏；底边让出 510 起的标题带。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import series02.plates02 as p2  # noqa: E402
from series02.plates02 import W, c  # noqa: E402


def m_trail(rng, pal):
    """山路：一条之字小径，五个人背着包往上走，最上面那个已经小成一个点。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<path d="M0 420 L150 250 L280 360 L420 196 L560 340 L720 230 L900 380 V620 H0Z" '
        f'fill="{c(mid, 0.20)}" stroke="{c(ink, 0.42)}" stroke-width="1.6"/>',
        f'<path d="M0 470 Q200 430 420 466 T900 452 V620 H0Z" fill="{c(mid, 0.12)}"/>',
        f'<path d="M40 500 L150 470 L226 400 L300 414 L378 330 L452 344 L520 268 L588 280 '
        f'L648 226 L700 236" fill="none" stroke="{c(acc, 0.62)}" stroke-width="2.4" '
        f'stroke-dasharray="1 0"/>',
    ]
    pts = [(120, 474), (238, 404), (356, 340), (474, 300), (588, 258)]
    for i, (x, y) in enumerate(pts):
        s = 1.0 - i * 0.11
        out.append(
            f'<g transform="translate({x} {y}) scale({s:.2f})" fill="{c(ink, 0.6)}">'
            f'<circle cx="0" cy="-26" r="7"/>'
            f'<path d="M0 -19 L0 6" stroke="{c(ink, 0.6)}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M0 0 L-9 22 M0 0 L9 20" stroke="{c(ink, 0.6)}" stroke-width="4" '
            f'stroke-linecap="round"/>'
            f'<rect x="-11" y="-20" width="9" height="13" rx="2" fill="{c(acc, 0.7)}"/>'
            f'<path d="M-8 -14 L-24 6" stroke="{c(ink, 0.45)}" stroke-width="2"/></g>'
        )
    for _ in range(26):
        out.append(
            f'<circle cx="{rng(24, 860)}" cy="{rng(60, 210)}" r="{rng(1, 2)}" fill="{c(ink, 0.22)}"/>'
        )
    return "\n".join(out)


def m_forge(rng, pal):
    """焊接车间：工作台上一段钢梁，焊工俯身持枪，焊点亮着，火花朝下掉。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<rect x="0" y="452" width="{W}" height="168" fill="{c(mid, 0.13)}"/>',
        f'<path d="M84 452 V150 H700 V452" fill="none" stroke="{c(ink, 0.42)}" stroke-width="9"/>',
        f'<path d="M84 218 H700" stroke="{c(ink, 0.30)}" stroke-width="4"/>',
        f'<path d="M300 218 V246 M470 218 V246" stroke="{c(ink, 0.35)}" stroke-width="3"/>',
        f'<rect x="180" y="352" width="470" height="34" rx="3" fill="{c(ink, 0.55)}"/>',
        f'<path d="M214 386 V452 M600 386 V452" stroke="{c(ink, 0.5)}" stroke-width="7"/>',
        # 工件：一段横放的钢梁
        f'<rect x="206" y="322" width="336" height="30" rx="2" fill="{c(mid, 0.55)}" '
        f'stroke="{c(ink, 0.58)}" stroke-width="2"/>',
        f'<path d="M296 322 V352 M386 322 V352" stroke="{c(ink, 0.26)}" stroke-width="3"/>',
        # 焊工：站在台侧地面，俯身，右手持枪指向焊缝
        f'<path d="M646 452 V396 M646 396 L634 356" fill="none" stroke="{c(ink, 0.62)}" '
        f'stroke-width="9" stroke-linecap="round"/>',
        f'<circle cx="631" cy="343" r="13" fill="{c(ink, 0.62)}"/>',
        f'<path d="M634 360 L592 342" stroke="{c(ink, 0.6)}" stroke-width="7" stroke-linecap="round"/>',
        f'<path d="M592 342 L556 338" stroke="{c(ink, 0.46)}" stroke-width="5" stroke-linecap="round"/>',
        # 电弧与焊点
        f'<ellipse cx="550" cy="338" rx="30" ry="16" fill="{c(acc, 0.16)}"/>',
        f'<path d="M550 338 L541 348" stroke="{c(acc, 0.92)}" stroke-width="2.6"/>',
    ]
    for i in range(15):
        dx = rng(-30, 30)
        out.append(
            f'<path d="M{541 + i % 3 * 4} 352 L{548 + dx} {386 + rng(0, 58)}" '
            f'stroke="{c(acc, 0.6)}" stroke-width="{rng(1, 2)}"/>'
        )
    for _ in range(22):
        out.append(
            f'<circle cx="{rng(430, 650)}" cy="{rng(392, 496)}" r="{rng(1, 3)}" '
            f'fill="{c(acc, 0.46)}"/>'
        )
    return "\n".join(out)


def m_rail(rng, pal):
    """高铁轨道：两条钢轨收进远处的桥洞，接触网一根根退过去。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<rect x="0" y="0" width="{W}" height="360" fill="{c(mid, 0.10)}"/>',
        f'<path d="M0 372 H500 V300 H760 V372 H900 V620 H0Z" fill="{c(mid, 0.16)}"/>',
        f'<path d="M150 500 L330 330" stroke="{c(ink, 0.55)}" stroke-width="5"/>',
        f'<path d="M330 500 L430 330" stroke="{c(ink, 0.55)}" stroke-width="5"/>',
        f'<path d="M600 500 L520 330" stroke="{c(ink, 0.40)}" stroke-width="4"/>',
        f'<path d="M690 500 L560 330" stroke="{c(ink, 0.40)}" stroke-width="4"/>',
    ]
    for i in range(9):
        t = i / 8
        y = 500 - t * 168
        x1 = 150 + (330 - 150) * t
        x2 = 330 + (430 - 330) * t
        out.append(
            f'<path d="M{x1 - 12:.0f} {y:.0f} H{x2 + 12:.0f}" stroke="{c(ink, 0.30)}" '
            f'stroke-width="{max(1, 5 - i // 2)}"/>'
        )
    for _i, (x, h) in enumerate([(250, 96), (330, 78), (400, 62)]):
        out.append(
            f'<path d="M{x} {500 - h} V{500 - h - 64}" stroke="{c(ink, 0.45)}" stroke-width="4"/>'
            f'<path d="M{x - 26} {500 - h - 64} H{x + 26}" stroke="{c(ink, 0.45)}" stroke-width="3"/>'
        )
    out.append(
        f'<path d="M330 300 L430 300 M520 316 L560 316" stroke="{c(acc, 0.6)}" stroke-width="2"/>'
    )
    out.append(
        f'<rect x="612" y="404" width="150" height="52" rx="12" fill="{c(ink, 0.5)}"/>'
        f'<circle cx="640" cy="460" r="7" fill="{c(ink, 0.6)}"/>'
        f'<circle cx="736" cy="460" r="7" fill="{c(ink, 0.6)}"/>'
    )
    for _ in range(18):
        out.append(
            f'<circle cx="{rng(30, 860)}" cy="{rng(30, 150)}" r="{rng(1, 2)}" fill="{c(ink, 0.2)}"/>'
        )
    return "\n".join(out)


def m_quay(rng, pal):
    """码头：一台岸桥，三层集装箱，水面被压出一道长影。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<rect x="0" y="392" width="{W}" height="66" fill="{c(mid, 0.20)}"/>',
        f'<rect x="0" y="458" width="{W}" height="162" fill="{c(ink, 0.10)}"/>',
        f'<path d="M110 392 V150 H640" fill="none" stroke="{c(ink, 0.50)}" stroke-width="8"/>',
        f'<path d="M110 214 H560" stroke="{c(ink, 0.34)}" stroke-width="3"/>',
        f'<path d="M356 150 V196" stroke="{c(ink, 0.45)}" stroke-width="5"/>',
        f'<rect x="330" y="196" width="54" height="26" rx="3" fill="{c(acc, 0.72)}"/>',
        f'<path d="M110 392 L74 458 M200 392 L236 458" stroke="{c(ink, 0.45)}" stroke-width="6"/>',
    ]
    for row in range(3):
        for col in range(4):
            w, h = 92, 34
            x = 300 + col * 100 - row * 14
            y = 392 - (row + 1) * h - 4
            if x + w > 752:
                continue
            out.append(
                f'<rect x="{x}" y="{y}" width="{w}" height="{h - 3}" rx="2" '
                f'fill="{c(ink, 0.22 + row * 0.06)}"/>'
            )
    for i in range(5):
        out.append(
            f'<path d="M{40 + i * 168} {500 + rng(-4, 4)} H{168 + i * 168}" '
            f'stroke="{c(mid, 0.35)}" stroke-width="2"/>'
        )
    out.append(
        f'<path d="M420 508 L470 540 L520 508 Z" fill="{c(ink, 0.34)}"/>'
        f'<path d="M468 508 V474" stroke="{c(ink, 0.4)}" stroke-width="3"/>'
    )
    out.append(
        f'<path d="M0 498 Q210 490 430 500 T900 494" fill="none" stroke="{c(acc, 0.42)}" '
        f'stroke-width="1.6"/>'
    )
    return "\n".join(out)


def m_camp(rng, pal):
    """草原营地：两顶帐篷，一处火堆，炊烟斜上去，天上星多得像撒出来的。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<path d="M0 430 Q260 414 520 432 T900 422 V620 H0Z" fill="{c(mid, 0.14)}"/>',
        f'<path d="M0 486 Q300 476 620 490 T900 482" fill="none" stroke="{c(mid, 0.30)}" '
        f'stroke-width="2"/>',
    ]
    for _ in range(40):
        out.append(
            f'<circle cx="{rng(24, 740)}" cy="{rng(40, 300)}" r="{rng(1, 2)}" '
            f'fill="{c(ink, 0.45)}"/>'
        )
    out.append(
        f'<g transform="translate(250 430)">'
        f'<path d="M-70 0 L0 -96 L70 0 Z" fill="{c(ink, 0.50)}"/>'
        f'<path d="M0 -96 V0" stroke="{c(pal["paper"], 0.35)}" stroke-width="2"/>'
        f'<path d="M-70 0 L0 -96 L70 0" fill="none" stroke="{c(ink, 0.62)}" stroke-width="3"/></g>'
    )
    out.append(
        f'<g transform="translate(430 448)">'
        f'<path d="M-58 0 L0 -78 L58 0 Z" fill="{c(ink, 0.38)}"/>'
        f'<path d="M-58 0 L0 -78 L58 0" fill="none" stroke="{c(ink, 0.5)}" stroke-width="2.6"/></g>'
    )
    # 火堆：交叉柴 + 两层火焰 + 地面暖光 + 一道炊烟
    out.append(
        f'<ellipse cx="612" cy="478" rx="40" ry="13" fill="{c(acc, 0.16)}"/>'
        f'<path d="M584 470 L640 456 M584 456 L640 470" stroke="{c(ink, 0.52)}" '
        f'stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M612 466 L594 428 L612 402 L630 428 Z" fill="{c(acc, 0.46)}"/>'
        f'<path d="M612 460 L603 434 L612 418 L621 434 Z" fill="{c(acc, 0.82)}"/>'
        f'<path d="M612 400 C600 372 620 352 608 324" fill="none" '
        f'stroke="{c(mid, 0.42)}" stroke-width="2"/>'
    )
    for _ in range(18):
        out.append(
            f'<path d="M{rng(20, 740)} {rng(496, 540)} L{rng(20, 740) - 6} {rng(496, 540) - 18}" '
            f'stroke="{c(mid, 0.32)}" stroke-width="1.4"/>'
        )
    return "\n".join(out)


def m_rain(rng, pal):
    """台风夜：雨是斜的，路灯是一团化开的黄，树被压得朝一边低头。"""
    ink, mid, acc = pal["ink"], pal["mid"], pal["accent"]
    out = [
        f'<rect x="0" y="0" width="{W}" height="480" fill="{c(mid, 0.14)}"/>',
        f'<rect x="0" y="480" width="{W}" height="140" fill="{c(ink, 0.12)}"/>',
        f'<path d="M96 480 V214" stroke="{c(ink, 0.55)}" stroke-width="7"/>',
        f'<path d="M96 214 H150" stroke="{c(ink, 0.55)}" stroke-width="6"/>',
        f'<ellipse cx="152" cy="222" rx="26" ry="12" fill="{c(acc, 0.62)}"/>',
        f'<path d="M126 240 L60 320 L216 322 Z" fill="{c(acc, 0.10)}"/>',
        f'<g transform="translate(470 480)" stroke="{c(ink, 0.5)}" stroke-width="7" fill="none">'
        f'<path d="M0 0 V-134"/><path d="M0 -118 Q-40 -150 -78 -138"/>'
        f'<path d="M0 -104 Q44 -142 86 -122"/><path d="M-70 -140 Q-92 -160 -96 -186"/>'
        f'<path d="M78 -126 Q104 -142 108 -170"/></g>',
        f'<path d="M600 480 V300 H700 V480" fill="none" stroke="{c(ink, 0.34)}" stroke-width="5"/>',
        f'<ellipse cx="150" cy="486" rx="70" ry="10" fill="{c(acc, 0.18)}"/>',
        f'<ellipse cx="470" cy="492" rx="120" ry="12" fill="{c(ink, 0.14)}"/>',
    ]
    for _ in range(58):
        x = rng(-20, 760)
        y = rng(-30, 470)
        ln = rng(28, 62)
        out.append(
            f'<path d="M{x} {y} L{x - ln * 0.28:.0f} {y + ln}" stroke="{c(mid, 0.40)}" '
            f'stroke-width="{rng(1, 2)}"/>'
        )
    return "\n".join(out)


NEW_MOTIFS = {
    "trail": m_trail,
    "forge": m_forge,
    "rail": m_rail,
    "quay": m_quay,
    "camp": m_camp,
    "rain": m_rain,
}

MOTIFS = {**p2.MOTIFS, **NEW_MOTIFS}


def render_plate(no: int, title: str, line: str, motif: str, seed: int, pal: dict) -> str:
    """转发清单02 引擎；只在渲染新母题时临时换表，事后复原，零污染共享表。"""
    if motif in p2.MOTIFS:
        return p2.render_plate(no, title, line, motif, seed, pal)
    base = p2.MOTIFS
    p2.MOTIFS = MOTIFS
    try:
        return p2.render_plate(no, title, line, motif, seed, pal)
    finally:
        p2.MOTIFS = base
