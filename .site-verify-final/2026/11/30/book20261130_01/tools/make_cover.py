# -*- coding: utf-8 -*-
"""《飞天10秒》首创书皮生成器：程序化绘制航天主题全尺寸母版。

CSA 11-29 授权第四部书著述，指定「首创书皮」。本书无外部封皮原图，
依本书主题（航天精神励志 · 火箭点火最初十秒）程序化绘制一张 1536×2048
全尺寸母版到 ``images/2026/11/30/cover20261130_01.png``，供卷首 00_封面.md / 合订本 / 出书使用。

设计元素（固定坐标，零随机，可复现，零外部素材）：
  ① 深空蓝紫竖向渐变底；
  ② 中心冷光晕（ImageChops 相加，免 numpy）；
  ③ 地球弧线 + 上升火箭轨迹 + 星点（航天意象）；
  ④ 顶部社名 + 银灰金属书名「飞天10秒」；
  ⑤ 副标题 + 底部题注（文案取自本书 BOOK_META，零臆造）。

〔T36 史料：当时只作书籍资产、不派生 qrc 缩略、不接入三书轮播（守 length==3）〕
# 11-30 04:xx T40 现行：已派生 480×640 qrc 缩略并接入**四书轮播**（length==4）；
# 书籍资产仍保持 1536×2048 全尺寸，两层同名、由 make_covers.py 统一派生。
运行: python books/book20261130_01/tools/make_cover.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[5]          # books/book20261130_01
IMAGES = ROOT.parent / "images" / "2026/11/30"                      # nova-book/images
OUT = IMAGES / "cover20261130_01.png"
SIZE = (1536, 2048)
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msyh.ttc"

BOOK_TITLE = "飞天10秒"
PUBLISHER = "小诺（Nova）AI 出版社"
SUBTITLE = "感慰前人 · 激励后人 · 催人奋进"
FOOT = "构想 · 实现 · 打磨 · 封版  |  五卷 · 20 章"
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
            sp[0, y] = (244, 249, 255)
        elif y > bbox[3]:
            sp[0, y] = (198, 212, 234)
        else:
            k = (y - bbox[1]) / max(1, bbox[3] - bbox[1])
            mid = (150, 170, 205)
            if k < 0.5:
                a = k / 0.5
                sp[0, y] = tuple(int((244 + (mid[j] - 244) * a)) for j in range(3))
            else:
                a = (k - 0.5) / 0.5
                sp[0, y] = tuple(int((mid[j] + (198 - mid[j]) * a)) for j in range(3))
    img.paste(strip.resize((w, h)), (0, 0), mask)


def draw() -> None:
    w, h = SIZE
    # ① 深空渐变底
    img = _vgradient(h, [(0.0, (8, 10, 30)), (0.45, (14, 20, 52)),
                         (0.75, (24, 28, 66)), (1.0, (8, 12, 34))])

    # ② 中心冷光晕
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    cx, cy = w // 2, int(h * 0.60)
    for rad in range(620, 0, -14):
        a = max(0, int(30 * (1 - rad / 620)))
        gd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad],
                   fill=(a // 2, a, min(255, int(a * 1.8))))
    img = ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(70)))

    # ③ 星点（固定坐标，零随机）
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    stars = [
        (170, 260, 3), (320, 520, 2), (1290, 200, 3), (1380, 470, 2),
        (220, 940, 2), (1320, 1010, 3), (410, 1500, 2), (1160, 1560, 2),
        (260, 380, 2), (1420, 720, 2), (150, 1220, 2), (1400, 1320, 3),
        (520, 300, 2), (980, 220, 2), (760, 430, 2), (300, 1750, 2),
    ]
    for sx, sy, r in stars:
        ld.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(210, 232, 255, 220))

    # 地球弧线（底部大圆弧，冷蓝）
    ld.arc([-520, cy + 380, w + 520, cy + 1900], 200, 340,
           fill=(90, 170, 255, 150), width=8)
    ld.arc([-480, cy + 400, w + 480, cy + 1880], 200, 340,
           fill=(140, 205, 255, 90), width=3)

    # 上升轨迹（点火十秒意象：一条自下而上的抛物线 + 箭头光点）
    traj = [(w // 2 + int(260 * (i / 40) ** 2), int(h * 0.86) - i * 26) for i in range(41)]
    ld.line(traj, fill=(120, 210, 255, 120), width=10)
    ld.line(traj, fill=(225, 245, 255, 230), width=3)
    ex, ey = traj[-1]
    for r in (18, 12, 6):
        ld.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(180, 230, 255, 90))
    ld.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=(255, 255, 255, 255))
    img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")

    d = ImageDraw.Draw(img)
    # ④ 顶部社名 + 分隔线
    d.text((w // 2, 110), PUBLISHER, font=_font(38), fill=(170, 194, 226), anchor="mm")
    d.line([(w // 2 - 190, 168), (w // 2 + 190, 168)], fill=(96, 150, 206), width=2)

    # 银灰金属书名（两行连读：飞天 / 10秒）
    _metal_text(img, "飞天", _font(230, bold=True), w // 2, 400)
    _metal_text(img, "10 秒", _font(180, bold=True), w // 2, 610)

    # ⑤ 副标题
    d.text((w // 2, 760), SUBTITLE, font=_font(48), fill=(214, 228, 246), anchor="mm")
    d.line([(w // 2 - 230, 820), (w // 2 + 230, 820)], fill=(96, 150, 206), width=2)

    # ⑥ 底部题注（磁盘事实文案）
    d.text((w // 2, h - 170), FOOT, font=_font(40), fill=(224, 182, 108), anchor="mm")
    d.text((w // 2, h - 100), AUTHOR, font=_font(34), fill=(150, 174, 208), anchor="mm")

    IMAGES.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"已生成首创书皮：{OUT.relative_to(ROOT.parent)} "
          f"{OUT.stat().st_size:,} B · {SIZE[0]}x{SIZE[1]}")


if __name__ == "__main__":
    draw()
