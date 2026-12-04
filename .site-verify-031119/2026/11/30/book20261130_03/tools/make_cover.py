#!/usr/bin/env python3
"""《夜里生花》首创书皮生成器：程序化绘制「夜 · 灯 · 花」意象全尺寸母版。

本书无外部封皮原图，依主题（守夜人手记：无人看见处的造物、克制与留灯）
程序化绘制一张 1536×2048 全尺寸母版到 images/2026/11/30/cover20261130_03.png，
供卷首 00_封面.md / 合订本 / 出书使用。

设计元素（固定坐标，零随机，可复现，零外部素材，文案与 BOOK_META 一致）：
  ① 深墨蓝夜色竖向渐变底（夜）；
  ② 中心偏下暖光晕 + 竖直上浮的一盏灯火（灯）；
  ③ 由灯火舒展出的八瓣几何花 + 花心（花，呼应「翰墨生花」）；
  ④ 顶部社名 + 银灰金属书名「夜里生花」；
  ⑤ 副题「守夜人手记」+ 底部题注（卷数 / 著者，取自元数据口径）。

运行: python books/book20261130_03/tools/make_cover.py
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[5]          # books/book20261130_03
IMAGES = ROOT.parent / "images" / "2026/11/30"                      # nova-book/images
OUT = IMAGES / "cover20261130_03.png"
SIZE = (1536, 2048)
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msyh.ttc"

BOOK_TITLE = "夜里生花"
PUBLISHER = "小诺（Nova）AI 出版社"
SUBTITLE = "守夜人手记 · 关于无人看见处的造物、克制与留灯"
FOOT = "构想 · 实现 · 打磨 · 封版  |  四卷 · 12 章"
AUTHOR = "著者 小诺（Nova） · 唯一署名"


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def _vgradient(h: int, stops: list[tuple[float, tuple[int, int, int]]]) -> Image.Image:
    img = Image.new("RGB", (1, h))
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]
            p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                k = (t - p0) / max(1e-6, (p1 - p0))
                px[0, y] = tuple(int(c0[j] + (c1[j] - c0[j]) * k) for j in range(3))
                break
        else:
            px[0, y] = stops[-1][1]
    return img.resize((1536, h))


def _metal_text(img: Image.Image, text: str, font, cx: int, cy: int) -> None:
    w, h = img.size
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).text((cx + 4, cy + 5), text, font=font,
                                fill=(0, 0, 0, 180), anchor="mm")
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"), (0, 0))

    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.text((cx, cy), text, font=font, fill=255, anchor="mm")
    bbox = mask.getbbox()
    if not bbox:
        return
    strip = Image.new("RGB", (1, h))
    sp = strip.load()
    for y in range(h):
        if y < bbox[1]:
            sp[0, y] = (246, 240, 224)
        elif y > bbox[3]:
            sp[0, y] = (206, 190, 150)
        else:
            k = (y - bbox[1]) / max(1, bbox[3] - bbox[1])
            mid = (226, 198, 132)
            if k < 0.5:
                a = k / 0.5
                sp[0, y] = tuple(int(246 + (mid[j] - 246) * a) for j in range(3))
            else:
                a = (k - 0.5) / 0.5
                sp[0, y] = tuple(int(mid[j] + (206 - mid[j]) * a) for j in range(3))
    img.paste(strip.resize((w, h)), (0, 0), mask)


def _flower(layer: Image.Image, cx: int, cy: int, radius: float, petals: int,
            fill: tuple, edge: tuple, phase: float = 0.0) -> None:
    """在透明层上画一朵确定性的几何花：每瓣由两条对称正弦弧围成，零随机。"""
    ld = ImageDraw.Draw(layer)
    for k in range(petals):
        ang = 2 * math.pi * k / petals + phase
        ux, uy = math.cos(ang), math.sin(ang)
        nx, ny = -uy, ux
        tip = (cx + radius * ux, cy + radius * uy)
        left, right = [], []
        steps = 26
        for i in range(steps + 1):
            t = i / steps
            dist = radius * t
            width = radius * 0.30 * math.sin(math.pi * t)
            mx, my = cx + dist * ux, cy + dist * uy
            left.append((mx + width * nx, my + width * ny))
            right.append((mx - width * nx, my - width * ny))
        poly = left + right[::-1] + [left[0]]
        ld.polygon(poly, fill=fill)
        ld.line(poly + [poly[0]], fill=edge, width=3)
        # 瓣尖一点微光
        r = 5
        ld.ellipse([tip[0] - r, tip[1] - r, tip[0] + r, tip[1] + r],
                   fill=(255, 240, 205, 200))


def draw() -> None:
    w, h = SIZE
    # ① 深墨蓝夜色渐变底
    img = _vgradient(h, [(0.0, (8, 11, 26)), (0.40, (14, 18, 42)),
                         (0.72, (20, 26, 52)), (1.0, (7, 9, 24))])

    # ② 灯火：中心偏下的暖光晕
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    cx, cy = w // 2, int(h * 0.63)
    for rad in range(520, 0, -14):
        a = max(0, int(30 * (1 - rad / 520)))
        gd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad],
                   fill=(a, int(a * 0.72), int(a * 0.28)))
    img = ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(64)))

    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)

    # 花心下移到副题分隔线之下，避免横线穿过瓣尖（观感校准）
    flower_y = 1180

    # 竖直上浮的一盏灯火（灯芯 → 花心）：光自下方的灯向上托起花
    ld.line([(cx, cy + 40), (cx, flower_y - 20)], fill=(255, 196, 96, 40), width=26)
    ld.line([(cx, cy + 40), (cx, flower_y - 20)], fill=(255, 214, 140, 120), width=6)

    # ③ 八瓣花：内暖金、外银蓝，两层错相，呼应「夜里生花」
    _flower(layer, cx, flower_y, 235, 8, (255, 198, 96, 46), (255, 214, 140, 150))
    _flower(layer, cx, flower_y, 158, 8, (150, 190, 240, 60), (186, 216, 255, 170),
            phase=math.pi / 8)
    # 花心
    for r, a in ((34, 70), (20, 140), (9, 235)):
        ld.ellipse([cx - r, flower_y - r, cx + r, flower_y + r],
                   fill=(255, 236, 190, a))
    ld.ellipse([cx - 4, flower_y - 4, cx + 4, flower_y + 4], fill=(255, 255, 255, 255))

    # 星点（固定坐标，零随机）
    stars = [
        (180, 250, 3), (330, 500, 2), (1290, 210, 3), (1370, 460, 2),
        (240, 900, 2), (1310, 1020, 3), (420, 1480, 2), (1150, 1540, 2),
        (270, 360, 2), (1410, 700, 2), (160, 1200, 2), (1390, 1300, 3),
        (540, 290, 2), (980, 230, 2), (760, 430, 2), (320, 1730, 2),
        (1180, 360, 2), (400, 1120, 2),
    ]
    for sx, sy, r in stars:
        ld.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(214, 228, 255, 190))

    img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")

    d = ImageDraw.Draw(img)
    # ④ 顶部社名 + 分隔线
    d.text((w // 2, 112), PUBLISHER, font=_font(38), fill=(176, 190, 214), anchor="mm")
    d.line([(w // 2 - 190, 168), (w // 2 + 190, 168)], fill=(120, 138, 176), width=2)

    # 银灰暖金金属书名（两行连读：夜里 / 生花）
    _metal_text(img, "夜里", _font(220, bold=True), w // 2, 400)
    _metal_text(img, "生花", _font(220, bold=True), w // 2, 640)

    # ⑤ 副题
    d.text((w // 2, 812), SUBTITLE, font=_font(40), fill=(214, 224, 240), anchor="mm")
    d.line([(w // 2 - 300, 872), (w // 2 + 300, 872)], fill=(120, 138, 176), width=2)

    # ⑥ 底部题注（元数据口径文案）
    d.text((w // 2, h - 170), FOOT, font=_font(38), fill=(230, 190, 118), anchor="mm")
    d.text((w // 2, h - 100), AUTHOR, font=_font(34), fill=(154, 174, 206), anchor="mm")

    IMAGES.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"已生成首创书皮：{OUT.relative_to(ROOT.parent)} "
          f"{OUT.stat().st_size:,} B · {SIZE[0]}x{SIZE[1]}")


if __name__ == "__main__":
    draw()
