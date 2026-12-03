#!/usr/bin/env python3
"""《庄子》图版生成器（T82）· 十二幅确定性矢量插画。

产物：<nova-book>/images/zhuangzi-NN.svg（NN=01..12），每章一图。
设计口径：纯 SVG、零外部素材、零随机数、零网络依赖；纸纹用 feTurbulence
固定 seed，重跑字节一致。水墨设色只有墨（#1b1b1b 系）、纸（#f3ede1 系）、
朱砂（#a83430）三族，与封面 palette 同源。

章节 md 以 ``../../../images/zhuangzi-NN.svg`` 引用；合订本由 build.py
自动改写为 ``../images/``；MkDocs 由 docs/hooks.py 把根 images/ 注入站点。
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "images" / "2026/12/02"

W, H = 900, 620

# 每幅：(题名, 章号, 主体 SVG 片段)。主体坐标系 900x620。
PLATES: list[tuple[str, int, str]] = [
    (
        "北冥有鱼 · 鲲化为鹏",
        1,
        """
        <path d="M0 430 Q160 390 320 425 T640 420 T900 435 L900 620 L0 620Z" fill="url(#sea)" opacity=".55"/>
        <path d="M0 452 Q220 420 430 450 T900 448" stroke="#2b2b2b" stroke-width="2" fill="none" opacity=".5"/>
        <g opacity=".9">
          <path d="M120 330 Q260 240 430 300 Q520 330 610 300 Q700 268 790 312
                   Q690 322 640 352 Q520 392 420 352 Q300 318 120 330Z"
                fill="url(#ink)" stroke="#1b1b1b" stroke-width="2.5"/>
          <path d="M430 300 Q470 210 560 168 Q540 250 610 300Z" fill="url(#ink2)"/>
          <path d="M610 300 Q700 232 790 190 Q742 276 790 312Z" fill="url(#ink2)"/>
          <circle cx="742" cy="278" r="4" fill="#a83430"/>
        </g>
        <path d="M60 470 Q200 448 330 476 Q420 492 500 470" stroke="#2b2b2b" stroke-width="1.6" fill="none" opacity=".55"/>
        <path d="M520 500 Q650 478 820 504" stroke="#2b2b2b" stroke-width="1.6" fill="none" opacity=".45"/>
        <ellipse cx="300" cy="420" rx="120" ry="10" fill="#1b1b1b" opacity=".14"/>
        """,
    ),
    (
        "列子御风 · 犹有所待",
        2,
        """
        <path d="M0 380 Q180 300 360 360 T720 340 T900 372 L900 620 L0 620Z" fill="url(#hill)" opacity=".7"/>
        <path d="M0 470 Q220 430 460 466 T900 458 L900 620 L0 620Z" fill="url(#sea)" opacity=".4"/>
        <g stroke="#2b2b2b" fill="none" opacity=".62">
          <path d="M60 250 Q180 214 300 246 T520 238" stroke-width="2.2"/>
          <path d="M120 292 Q260 258 400 288 T660 278" stroke-width="1.8"/>
          <path d="M40 330 Q200 300 380 328 T700 316" stroke-width="1.4"/>
          <path d="M600 190 Q700 160 810 186" stroke-width="1.6"/>
        </g>
        <g transform="translate(430 250)">
          <ellipse cx="0" cy="0" rx="46" ry="16" fill="url(#ink)" opacity=".85"/>
          <path d="M-40 0 Q-10 -46 26 -30 Q46 -22 40 0Z" fill="url(#ink2)"/>
          <circle cx="-16" cy="-26" r="12" fill="#f3ede1" stroke="#1b1b1b" stroke-width="2"/>
          <path d="M14 -18 Q70 -54 120 -30" stroke="#1b1b1b" stroke-width="2.5" fill="none"/>
          <path d="M-46 6 Q-90 30 -140 22" stroke="#1b1b1b" stroke-width="2" fill="none" opacity=".7"/>
        </g>
        <path d="M250 540 Q450 510 650 542" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        """,
    ),
    (
        "庄周梦蝶 · 物化",
        3,
        """
        <circle cx="450" cy="300" r="196" fill="url(#halo)" opacity=".8"/>
        <g transform="translate(450 296)">
          <path d="M0 -22 C-70 -132 -168 -110 -150 -42 C-138 6 -58 8 0 -22Z" fill="url(#wing)" stroke="#1b1b1b" stroke-width="2"/>
          <path d="M0 -22 C70 -132 168 -110 150 -42 C138 6 58 8 0 -22Z" fill="url(#wing2)" stroke="#1b1b1b" stroke-width="2"/>
          <path d="M0 -18 C-56 -78 -120 -66 -112 -20 C-106 12 -46 8 0 -18Z" fill="url(#ink2)" opacity=".55"/>
          <path d="M0 -18 C56 -78 120 -66 112 -20 C106 12 46 8 0 -18Z" fill="url(#ink2)" opacity=".55"/>
          <ellipse cx="0" cy="6" rx="7" ry="64" fill="#1b1b1b"/>
          <path d="M-4 -52 Q-30 -96 -52 -104 M4 -52 Q30 -96 52 -104" stroke="#1b1b1b" stroke-width="2" fill="none"/>
          <circle cx="-52" cy="-104" r="4" fill="#a83430"/><circle cx="52" cy="-104" r="4" fill="#a83430"/>
        </g>
        <path d="M120 470 Q260 440 380 470 M540 470 Q680 440 800 468" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        <g opacity=".35" stroke="#2b2b2b" fill="none">
          <path d="M180 180 Q220 150 260 176" stroke-width="1.2"/>
          <path d="M640 190 Q690 160 730 186" stroke-width="1.2"/>
        </g>
        """,
    ),
    (
        "天籁 · 吹万不同",
        4,
        """
        <path d="M0 420 Q140 300 260 400 Q340 460 430 380 Q540 280 640 392 Q760 480 900 370 L900 620 L0 620Z" fill="url(#hill)" opacity=".85"/>
        <g stroke="#1b1b1b" fill="none" opacity=".75">
          <path d="M90 400 Q120 300 150 400" stroke-width="2"/>
          <path d="M150 400 Q186 268 224 400" stroke-width="2.4"/>
          <path d="M224 400 Q260 320 296 400" stroke-width="2"/>
          <path d="M520 380 Q560 260 600 380" stroke-width="2.4"/>
          <path d="M600 380 Q644 300 686 380" stroke-width="2"/>
          <path d="M686 380 Q724 320 760 380" stroke-width="1.8"/>
        </g>
        <g stroke="#2b2b2b" fill="none" opacity=".5" stroke-width="1.6">
          <path d="M300 200 Q380 172 460 196 T620 190"/>
          <path d="M260 244 Q350 214 440 240 T660 232"/>
          <path d="M340 288 Q420 262 500 284 T700 276"/>
          <path d="M180 150 Q240 126 300 148"/>
        </g>
        <circle cx="742" cy="140" r="42" fill="url(#halo)" opacity=".9"/>
        <path d="M0 520 Q220 492 450 518 T900 510" stroke="#2b2b2b" stroke-width="1.6" fill="none" opacity=".45"/>
        """,
    ),
    (
        "庖丁解牛 · 依乎天理",
        5,
        """
        <path d="M0 470 Q220 440 450 468 T900 460 L900 620 L0 620Z" fill="url(#hill)" opacity=".45"/>
        <g transform="translate(430 320)">
          <path d="M-190 -40 Q-160 -110 -70 -112 L110 -112 Q176 -108 186 -46
                   Q192 22 150 62 L-150 62 Q-198 24 -190 -40Z"
                fill="url(#ink)" stroke="#1b1b1b" stroke-width="2.5"/>
          <path d="M-150 62 L-158 130 M-70 62 L-74 130 M70 62 L76 130 M150 62 L158 130"
                stroke="#1b1b1b" stroke-width="10" stroke-linecap="round" opacity=".85"/>
          <path d="M-190 -40 L-236 -86 M-236 -86 L-258 -70" stroke="#1b1b1b" stroke-width="8" fill="none" stroke-linecap="round"/>
          <path d="M-120 -112 L-138 -156 Q-120 -172 -108 -156Z M-96 -112 L-118 -166 Q-100 -180 -88 -164Z" fill="#1b1b1b"/>
          <circle cx="-120" cy="-56" r="6" fill="#f3ede1"/>
          <g stroke="#a83430" stroke-width="1.6" fill="none" opacity=".9">
            <path d="M-160 -30 Q-40 -46 90 -26"/>
            <path d="M-150 8 Q-20 -8 130 12"/>
            <path d="M-120 40 Q20 28 120 42"/>
          </g>
        </g>
        <g transform="translate(706 300)" stroke="#1b1b1b" stroke-width="2.4" fill="none">
          <circle cx="0" cy="-46" r="20" fill="#f3ede1"/>
          <path d="M-14 4 L14 4 L22 76 L-22 76Z" fill="url(#ink2)"/>
          <path d="M14 18 L74 -6" stroke-width="3"/>
          <path d="M74 -6 L124 -34" stroke="#a83430" stroke-width="3.4"/>
        </g>
        """,
    ),
    (
        "薪尽火传 · 不知其尽",
        6,
        """
        <path d="M0 500 Q220 470 450 496 T900 486 L900 620 L0 620Z" fill="url(#hill)" opacity=".5"/>
        <g transform="translate(360 400)">
          <path d="M-150 60 L-120 -30 L-40 60Z M-60 60 L-20 -54 L60 60Z M30 60 L86 -24 L150 60Z"
                fill="url(#wood)" stroke="#1b1b1b" stroke-width="2"/>
          <path d="M-120 -30 Q-100 -120 -60 -160 Q-84 -100 -40 -60 Q-30 -128 10 -176
                   Q-8 -96 44 -52 Q64 -110 96 -140 Q80 -70 120 -30
                   Q60 10 -10 6 Q-90 12 -120 -30Z"
                fill="url(#flame)" opacity=".95"/>
          <path d="M-60 -20 Q-46 -84 -18 -108 Q-30 -62 -6 -36 Q6 -76 30 -96 Q22 -50 48 -24
                   Q14 4 -22 -2 Q-50 0 -60 -20Z" fill="#f6d9a0" opacity=".9"/>
        </g>
        <g transform="translate(660 396)">
          <path d="M-90 64 L-66 -18 L0 64Z M-20 64 L14 -38 L78 64Z" fill="url(#wood)" stroke="#1b1b1b" stroke-width="2"/>
          <path d="M-66 -18 Q-52 -84 -20 -116 Q-34 -70 -4 -46 Q12 -88 36 -110 Q26 -62 54 -28
                   Q18 2 -20 -2 Q-52 0 -66 -18Z" fill="url(#flame)" opacity=".9"/>
        </g>
        <path d="M120 540 Q300 516 480 542 T820 534" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        """,
    ),
    (
        "无用之树 · 不材之材",
        7,
        """
        <path d="M0 480 Q220 452 450 478 T900 468 L900 620 L0 620Z" fill="url(#hill)" opacity=".5"/>
        <g transform="translate(450 300)">
          <path d="M-28 200 Q-16 60 -34 -20 Q-10 -6 0 -34 Q18 -4 34 -22 Q18 62 30 200Z"
                fill="url(#wood)" stroke="#1b1b1b" stroke-width="2.6"/>
          <g stroke="#1b1b1b" stroke-width="3" fill="none" stroke-linecap="round">
            <path d="M-12 40 Q-90 6 -150 -52"/>
            <path d="M-16 4 Q-96 -50 -126 -120"/>
            <path d="M14 26 Q96 -16 158 -66"/>
            <path d="M18 -8 Q92 -66 112 -140"/>
            <path d="M0 -30 Q-24 -110 -70 -160"/>
            <path d="M2 -34 Q40 -116 92 -158"/>
          </g>
          <g fill="url(#leaf)" opacity=".9">
            <ellipse cx="-160" cy="-60" rx="46" ry="26" transform="rotate(-24 -160 -60)"/>
            <ellipse cx="-132" cy="-128" rx="42" ry="24" transform="rotate(18 -132 -128)"/>
            <ellipse cx="164" cy="-72" rx="48" ry="26" transform="rotate(20 164 -72)"/>
            <ellipse cx="118" cy="-146" rx="42" ry="24" transform="rotate(-16 118 -146)"/>
            <ellipse cx="-72" cy="-166" rx="44" ry="24" transform="rotate(-30 -72 -166)"/>
            <ellipse cx="96" cy="-162" rx="46" ry="25" transform="rotate(28 96 -162)"/>
            <ellipse cx="0" cy="-196" rx="54" ry="28"/>
          </g>
        </g>
        <g transform="translate(160 470)" stroke="#1b1b1b" stroke-width="2" fill="none" opacity=".8">
          <path d="M0 0 L60 0 L60 -40 L0 -40Z"/>
          <path d="M12 -40 L12 -66 L48 -66 L48 -40" stroke-dasharray="6 5"/>
        </g>
        """,
    ),
    (
        "心斋 · 虚室生白",
        8,
        """
        <rect x="220" y="130" width="460" height="360" rx="6" fill="url(#halo)" stroke="#1b1b1b" stroke-width="2.5" opacity=".9"/>
        <rect x="256" y="166" width="388" height="288" rx="3" fill="none" stroke="#2b2b2b" stroke-width="1.4" opacity=".6"/>
        <path d="M256 166 L644 454 M644 166 L256 454" stroke="#2b2b2b" stroke-width="1" opacity=".18"/>
        <circle cx="450" cy="310" r="96" fill="#f8f3e8" stroke="#a83430" stroke-width="2.4"/>
        <circle cx="450" cy="310" r="72" fill="none" stroke="#2b2b2b" stroke-width="1" opacity=".35"/>
        <path d="M450 246 Q472 286 450 310 Q428 286 450 246Z" fill="url(#ink2)" opacity=".7"/>
        <g stroke="#2b2b2b" fill="none" opacity=".45">
          <path d="M100 220 Q170 190 220 210" stroke-width="1.4"/>
          <path d="M80 300 Q160 274 220 296" stroke-width="1.4"/>
          <path d="M680 400 Q760 376 820 396" stroke-width="1.4"/>
          <path d="M690 460 Q770 438 828 456" stroke-width="1.4"/>
        </g>
        <path d="M220 520 Q450 494 680 520" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        """,
    ),
    (
        "濠梁之辩 · 鱼之乐",
        9,
        """
        <path d="M0 340 Q220 320 450 342 T900 334 L900 620 L0 620Z" fill="url(#sea)" opacity=".6"/>
        <g stroke="#1b1b1b" stroke-width="3" fill="none">
          <path d="M60 300 Q450 250 840 300"/>
          <path d="M60 312 Q450 262 840 312" opacity=".5"/>
          <path d="M180 300 L180 380 M420 268 L420 372 M680 282 L680 380" stroke-width="2.4" opacity=".7"/>
        </g>
        <g fill="url(#ink)" stroke="#1b1b1b" stroke-width="2">
          <g transform="translate(300 430)">
            <path d="M-46 0 Q0 -30 46 0 Q0 30 -46 0Z"/>
            <path d="M46 0 L74 -20 L74 20Z"/>
            <circle cx="-28" cy="-4" r="3" fill="#f3ede1"/>
          </g>
          <g transform="translate(560 480) scale(.8)">
            <path d="M-46 0 Q0 -30 46 0 Q0 30 -46 0Z"/>
            <path d="M46 0 L74 -20 L74 20Z"/>
            <circle cx="-28" cy="-4" r="3" fill="#f3ede1"/>
          </g>
          <g transform="translate(700 400) scale(.6)">
            <path d="M-46 0 Q0 -30 46 0 Q0 30 -46 0Z"/>
            <path d="M46 0 L74 -20 L74 20Z"/>
          </g>
        </g>
        <g transform="translate(150 250)" stroke="#1b1b1b" stroke-width="2.4" fill="#f3ede1">
          <circle cx="0" cy="-30" r="16"/>
          <path d="M-14 0 L14 0 L20 70 L-20 70Z" fill="url(#ink2)"/>
          <path d="M14 16 L60 40" fill="none"/>
        </g>
        <g transform="translate(760 244)" stroke="#1b1b1b" stroke-width="2.4" fill="#f3ede1">
          <circle cx="0" cy="-30" r="16"/>
          <path d="M-14 0 L14 0 L20 70 L-20 70Z" fill="url(#ink2)"/>
          <path d="M-14 16 L-60 40" fill="none"/>
        </g>
        <path d="M0 560 Q220 536 450 558 T900 552" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        """,
    ),
    (
        "混沌开窍 · 七日而死",
        10,
        """
        <circle cx="450" cy="310" r="180" fill="url(#halo)" stroke="#1b1b1b" stroke-width="2.6"/>
        <circle cx="450" cy="310" r="146" fill="none" stroke="#2b2b2b" stroke-width="1" opacity=".3"/>
        <g stroke="#a83430" stroke-width="3" fill="none" opacity=".85">
          <path d="M450 130 L450 168 M450 452 L450 490 M270 310 L308 310 M592 310 L630 310"/>
          <circle cx="450" cy="150" r="10" fill="#f3ede1"/>
          <circle cx="450" cy="470" r="10" fill="#f3ede1"/>
        </g>
        <g fill="#1b1b1b" opacity=".82">
          <ellipse cx="380" cy="270" rx="18" ry="10"/>
          <ellipse cx="520" cy="270" rx="18" ry="10"/>
          <path d="M392 356 Q450 392 508 356 Q450 372 392 356Z"/>
        </g>
        <g stroke="#2b2b2b" fill="none" opacity=".4" stroke-width="1.5">
          <path d="M120 180 Q200 140 270 168"/>
          <path d="M630 168 Q710 140 790 182"/>
          <path d="M100 450 Q190 486 270 458"/>
          <path d="M630 458 Q720 488 800 448"/>
        </g>
        <path d="M0 540 Q220 514 450 538 T900 530" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        """,
    ),
    (
        "鼓盆之戚 · 齐生死",
        11,
        """
        <path d="M0 470 Q220 442 450 468 T900 458 L900 620 L0 620Z" fill="url(#hill)" opacity=".5"/>
        <g transform="translate(450 370)">
          <ellipse cx="0" cy="30" rx="132" ry="42" fill="url(#wood)" stroke="#1b1b1b" stroke-width="2.6"/>
          <path d="M-132 30 Q-120 96 0 104 Q120 96 132 30" fill="url(#ink2)" stroke="#1b1b1b" stroke-width="2.4"/>
          <ellipse cx="0" cy="30" rx="104" ry="26" fill="#f3ede1" opacity=".85"/>
          <path d="M-80 22 Q0 8 80 22" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".5"/>
        </g>
        <g transform="translate(240 300)" stroke="#1b1b1b" stroke-width="2.4" fill="#f3ede1">
          <circle cx="0" cy="-36" r="20"/>
          <path d="M-18 0 L18 0 L26 84 L-26 84Z" fill="url(#ink2)"/>
          <path d="M-18 18 L-82 -10 M18 18 L86 -8" fill="none"/>
          <path d="M-82 -10 L-104 -26 M86 -8 L108 -26" fill="none"/>
        </g>
        <g stroke="#a83430" stroke-width="2" fill="none" opacity=".75">
          <path d="M600 210 Q640 176 680 206"/>
          <path d="M620 246 Q660 214 700 242"/>
          <path d="M640 282 Q680 252 720 278"/>
        </g>
        <path d="M0 556 Q220 530 450 554 T900 546" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        """,
    ),
    (
        "用心若镜 · 应而不藏",
        12,
        """
        <circle cx="450" cy="300" r="200" fill="url(#halo)" opacity=".85"/>
        <circle cx="450" cy="300" r="164" fill="none" stroke="#1b1b1b" stroke-width="3"/>
        <circle cx="450" cy="300" r="150" fill="url(#mirror)" stroke="#2b2b2b" stroke-width="1.4"/>
        <path d="M330 200 Q400 160 470 186" stroke="#f8f3e8" stroke-width="8" fill="none" opacity=".55" stroke-linecap="round"/>
        <path d="M336 226 Q396 192 452 212" stroke="#f8f3e8" stroke-width="3" fill="none" opacity=".4" stroke-linecap="round"/>
        <g stroke="#2b2b2b" fill="none" opacity=".7" stroke-width="2">
          <path d="M450 464 L450 520 M410 520 L490 520"/>
          <path d="M386 468 Q450 500 514 468"/>
        </g>
        <g stroke="#2b2b2b" fill="none" opacity=".45" stroke-width="1.5">
          <path d="M100 200 Q170 168 230 194"/>
          <path d="M670 194 Q740 166 810 200"/>
          <path d="M90 420 Q160 450 230 424"/>
          <path d="M670 424 Q742 452 812 418"/>
        </g>
        <path d="M0 560 Q220 534 450 558 T900 550" stroke="#2b2b2b" stroke-width="1.4" fill="none" opacity=".4"/>
        """,
    ),
]


def _defs() -> str:
    return """
    <defs>
      <linearGradient id="paper" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#f7f2e7"/>
        <stop offset="1" stop-color="#e9dfcb"/>
      </linearGradient>
      <radialGradient id="halo">
        <stop offset="0" stop-color="#fbf7ee"/>
        <stop offset="1" stop-color="#e5d9c1"/>
      </radialGradient>
      <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#9aa7a3" stop-opacity=".55"/>
        <stop offset="1" stop-color="#5c6b6b" stop-opacity=".2"/>
      </linearGradient>
      <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#6e7a74" stop-opacity=".55"/>
        <stop offset="1" stop-color="#39423f" stop-opacity=".18"/>
      </linearGradient>
      <linearGradient id="ink" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#3b3b3b"/>
        <stop offset="1" stop-color="#141414"/>
      </linearGradient>
      <linearGradient id="ink2" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#4a4a4a"/>
        <stop offset="1" stop-color="#1e1e1e"/>
      </linearGradient>
      <linearGradient id="wing" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#c9b98f"/>
        <stop offset="1" stop-color="#6d6250"/>
      </linearGradient>
      <linearGradient id="wing2" x1="1" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#c9b98f"/>
        <stop offset="1" stop-color="#6d6250"/>
      </linearGradient>
      <linearGradient id="wood" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stop-color="#8a7355"/>
        <stop offset="1" stop-color="#4a3b2c"/>
      </linearGradient>
      <linearGradient id="flame" x1="0" y1="1" x2="0" y2="0">
        <stop offset="0" stop-color="#a83430"/>
        <stop offset=".6" stop-color="#d98a3c"/>
        <stop offset="1" stop-color="#f2d49a"/>
      </linearGradient>
      <linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#7d8b6a"/>
        <stop offset="1" stop-color="#3d4a38"/>
      </linearGradient>
      <linearGradient id="mirror" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#cdd3cf"/>
        <stop offset=".5" stop-color="#eef0e9"/>
        <stop offset="1" stop-color="#a8b2ad"/>
      </linearGradient>
      <filter id="grain" x="0" y="0" width="100%" height="100%">
        <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" seed="17" result="n"/>
        <feColorMatrix in="n" type="saturate" values="0" result="g"/>
        <feComponentTransfer in="g" result="a"><feFuncA type="linear" slope="0.06"/></feComponentTransfer>
        <feBlend in="SourceGraphic" in2="a" mode="multiply"/>
      </filter>
    </defs>
    """


def render_plate(no: int, title: str, body: str) -> str:
    seal = f"""
    <g transform="translate(792 506)">
      <rect x="0" y="0" width="62" height="62" rx="4" fill="#a83430"/>
      <rect x="5" y="5" width="52" height="52" rx="2" fill="none" stroke="#f7f2e7" stroke-width="1.6"/>
      <text x="31" y="43" text-anchor="middle" font-family="serif" font-size="34" fill="#f7f2e7">庄</text>
    </g>
    <text x="66" y="66" font-family="serif" font-size="22" fill="#2b2b2b" opacity=".8">{title}</text>
    <text x="66" y="94" font-family="serif" font-size="13" fill="#6b6255" opacity=".8">图版 {no:02d} / 十二 · 小诺（Nova）AI 出版社</text>
    <rect x="28" y="28" width="{W - 56}" height="{H - 56}" fill="none" stroke="#2b2b2b" stroke-width="1" opacity=".35"/>
    """
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="{title}">\n'
        '<title>' + title + '</title>\n'
        + _defs()
        + f'<rect width="{W}" height="{H}" fill="url(#paper)" filter="url(#grain)"/>\n'
        + body.strip() + "\n"
        + seal
        + "</svg>\n"
    )


def write_plates() -> list[Path]:
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    out: list[Path] = []
    for idx, (title, no, body) in enumerate(PLATES, start=1):
        if no != idx:
            raise RuntimeError(f"图版编号不连续：{no} != {idx}")
        path = IMG_DIR / f"zhuangzi-{idx:02d}.svg"
        path.write_text(render_plate(idx, title, body), encoding="utf-8")
        out.append(path)
    return out


if __name__ == "__main__":
    paths = write_plates()
    print(f"✅ 生成 {len(paths)} 幅《庄子》图版 → {IMG_DIR}")
