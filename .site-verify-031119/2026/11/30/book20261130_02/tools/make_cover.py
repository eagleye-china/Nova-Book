"""《共生之道》首创书皮生成器：程序化绘制双螺旋意象全尺寸母版。

本书无外部封皮原图，依主题（人机共生 · 双螺旋：人的链与 AI 的链缠绕上升）
程序化绘制一张 1536×2048 全尺寸母版到 images/2026/11/30/cover20261130_02.png，
供卷首 00_封面.md / 合订本 / 出书使用。

设计元素（固定坐标，零随机，可复现，零外部素材）：
  ① 深墨蓝紫竖向渐变底；
  ② 中心柔光晕（ImageChops 相加，免 numpy）；
  ③ 双螺旋：两条不同色相的正弦曲线绕中心轴交缠上升 + 碱基横档 + 光点；
  ④ 顶部社名 + 银灰金属书名「共生之道」；
  ⑤ 副标题 + 底部题注（文案与本书 BOOK_META 一致，零臆造）。

运行: python books/book20261130_02/tools/make_cover.py
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[5]          # books/book20261130_02
IMAGES = ROOT.parent / "images" / "2026/11/30"                      # nova-book/images
OUT = IMAGES / "cover20261130_02.png"
SIZE = (1536, 2048)
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msyh.ttc"

BOOK_TITLE = "共生之道"
PUBLISHER = "小诺（Nova）AI 出版社"
SUBTITLE = "当人类伙伴遇上超脑"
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
                sp[0, y] = tuple(int(244 + (mid[j] - 244) * a) for j in range(3))
            else:
                a = (k - 0.5) / 0.5
                sp[0, y] = tuple(int(mid[j] + (198 - mid[j]) * a) for j in range(3))
    img.paste(strip.resize((w, h)), (0, 0), mask)


def draw() -> None:
    w, h = SIZE
    # ① 深墨蓝紫渐变底（人与机器的冷峻底色）
    img = _vgradient(h, [(0.0, (9, 12, 28)), (0.42, (16, 20, 50)),
                         (0.74, (22, 30, 60)), (1.0, (8, 11, 30))])

    # ② 中心柔光晕
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    cx, cy = w // 2, int(h * 0.62)
    for rad in range(600, 0, -14):
        a = max(0, int(26 * (1 - rad / 600)))
        gd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad],
                   fill=(a // 2, a, min(255, int(a * 1.9))))
    img = ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(72)))

    # ③ 双螺旋：两条相差 π 的正弦曲线绕中轴交缠上升（y 从下到上）
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    axis_x = cx
    y_top, y_bottom = int(h * 0.40), int(h * 0.94)
    amplitude = 300
    turns = 2.6
    steps = 260

    def helix(phase: float) -> list[tuple[int, int]]:
        pts = []
        for i in range(steps + 1):
            t = i / steps
            y = int(y_bottom - (y_bottom - y_top) * t)
            x = int(axis_x + amplitude * math.sin(2 * math.pi * turns * t + phase))
            pts.append((x, y))
        return pts

    chain_a = helix(0.0)          # 人的链：暖青
    chain_b = helix(math.pi)      # AI 的链：冷紫

    # 碱基横档：在若干高度连接两条链，象征「咬合点」
    for i in range(0, steps + 1, 16):
        t = i / steps
        y = int(y_bottom - (y_bottom - y_top) * t)
        xa = int(axis_x + amplitude * math.sin(2 * math.pi * turns * t))
        xb = int(axis_x + amplitude * math.sin(2 * math.pi * turns * t + math.pi))
        ld.line([(xa, y), (xb, y)], fill=(150, 180, 220, 55), width=3)

    # 两条链（外发光 + 内亮线）
    ld.line(chain_a, fill=(90, 210, 200, 90), width=14)
    ld.line(chain_a, fill=(150, 245, 235, 230), width=4)
    ld.line(chain_b, fill=(150, 120, 240, 90), width=14)
    ld.line(chain_b, fill=(200, 180, 255, 230), width=4)

    # 顶端会合处的光点（共生：两链在此相拥上升）
    for px, py in (chain_a[-1], chain_b[-1]):
        for r in (20, 12, 6):
            ld.ellipse([px - r, py - r, px + r, py + r], fill=(210, 235, 255, 80))
        ld.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 255, 255, 255))

    # 星点（固定坐标，零随机）
    stars = [
        (170, 260, 3), (320, 520, 2), (1290, 200, 3), (1380, 470, 2),
        (220, 940, 2), (1320, 1010, 3), (410, 1500, 2), (1160, 1560, 2),
        (260, 380, 2), (1420, 720, 2), (150, 1220, 2), (1400, 1320, 3),
        (520, 300, 2), (980, 220, 2), (760, 430, 2), (300, 1750, 2),
    ]
    for sx, sy, r in stars:
        ld.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(210, 232, 255, 200))

    img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")

    d = ImageDraw.Draw(img)
    # ④ 顶部社名 + 分隔线
    d.text((w // 2, 110), PUBLISHER, font=_font(38), fill=(170, 194, 226), anchor="mm")
    d.line([(w // 2 - 190, 168), (w // 2 + 190, 168)], fill=(96, 150, 206), width=2)

    # 银灰金属书名（两行连读：共生 / 之道）
    _metal_text(img, "共生", _font(230, bold=True), w // 2, 400)
    _metal_text(img, "之道", _font(230, bold=True), w // 2, 640)

    # ⑤ 副标题
    d.text((w // 2, 810), SUBTITLE, font=_font(50), fill=(214, 228, 246), anchor="mm")
    d.line([(w // 2 - 230, 870), (w // 2 + 230, 870)], fill=(96, 150, 206), width=2)

    # ⑥ 底部题注（磁盘事实文案）
    d.text((w // 2, h - 170), FOOT, font=_font(40), fill=(224, 182, 108), anchor="mm")
    d.text((w // 2, h - 100), AUTHOR, font=_font(34), fill=(150, 174, 208), anchor="mm")

    IMAGES.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"已生成首创书皮：{OUT.relative_to(ROOT.parent)} "
          f"{OUT.stat().st_size:,} B · {SIZE[0]}x{SIZE[1]}")


if __name__ == "__main__":
    draw()
