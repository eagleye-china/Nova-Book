# books/book20261201_01/tools/make_cover.py
"""《PySide-Nova——QML 世界的新星》封皮生成器（程序化、可复现、零外部素材）。

两层资产（与 ``make_covers.py`` 同一范式，禁混用）：

    ① 书籍资产 = ``<nova-book>/images/2026/12/01/cover20261201_01.png``
       1536×2048 全尺寸母版，供卷首 ``00_封面.md`` / 合订本 / 出书使用；
       **本脚本只产这一层**。
    ② UI 轮播 = ``<nova-book>/src/nova_book/resources/images/2026/12/01/cover20261201_01.png``
       480×640 qrc 缩略副本，由 ``pyside6-rcc`` 编进进程内存、运行时零磁盘读取；
       **由 ``src/nova_book/studio/make_covers.py`` 从①统一派生**（七本同规格、
       单一权威源），本脚本不写，避免双源重采样导致字节不一致。

意象（与品牌同源，非臆造）：

    - 「新星启卷」—— ``StudioTheme`` 注释里既有的工作室品牌意象（品牌青 → 靛紫）；
    - 深空底 + 确定性星点 + 斜向银河光带，喻「QML 世界的夜空」；
    - 中心八芒新星 + 三道轨道环，喻「新星」上升，也喻组件围绕核心运转；
    - 极淡的 40 格网格 + 抽象卡片轮廓，喻 QML 组件体系与画廊；
    - 配色取本库身份色：品牌青 ``#4FC3F7``（primary 201° 暗色态）、
      星芒紫 ``#A78BFA``、暖光 ``#F5C56B``（点缀，给「新星」一点温度）。

可复现性：所有几何为固定坐标 / 确定性公式，零随机、零外部图片，重跑字节一致。

运行::

    python books/book20261201_01/tools/make_cover.py
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BOOK_DIR = Path(__file__).resolve().parent.parent          # books/book20261201_01
NOVABOOK_ROOT = BOOK_DIR.parents[4]                        # nova-book
SRC_FULL = NOVABOOK_ROOT / "images" / "cover20261201_01.png"
DST_THUMB = (NOVABOOK_ROOT / "src" / "nova_book" / "resources"
             / "images" / "cover20261201_01.png")

FULL_SIZE = (1536, 2048)
THUMB_SIZE = (480, 640)

FONT_CN_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_CN = "C:/Windows/Fonts/msyh.ttc"
FONT_EN_BOLD = "C:/Windows/Fonts/arialbd.ttf"

TITLE_EN = "PySide-Nova"
TITLE_CN = "QML 世界的新星"
SUB_EN = "PySide-Nova is the Quasar of the QML world."
SUB_CN = "PySide-Nova，QML 世界的 Quasar。"
PRESS = "小诺（Nova）AI 出版社"
AUTHOR = "著者 小诺（Nova） · 唯一署名"
TAGLINE = "Qt 的性能   ×   Python 的 AI 生态"

CYAN = (79, 195, 247)      # 品牌青 201°
VIOLET = (167, 139, 250)   # 星芒紫
GOLD = (245, 197, 107)     # 暖光点缀


def _lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _vgrad(w: int, h: int, stops: list[tuple[float, tuple[int, int, int]]]) -> Image.Image:
    """竖向多段渐变（确定性、零随机）。"""
    col = Image.new("RGB", (1, h))
    px = col.load()
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]
            p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                px[0, y] = _lerp(c0, c1, (t - p0) / max(1e-6, p1 - p0))
                break
        else:
            px[0, y] = stops[-1][1]
    return col.resize((w, h))


def _metal_text(img: Image.Image, text: str, font, cx: int, cy: int, k: float) -> None:
    """银灰金属渐变字 + 轻投影（沿用既有封面质感，投影半径随 k 缩放）。"""
    w, h = img.size
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.text((cx + max(1, int(2 * k)), cy + max(1, int(3 * k))), text,
            font=font, fill=(0, 0, 0, 175), anchor="mm")
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"), (0, 0))

    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.text((cx, cy), text, font=font, fill=255, anchor="mm")
    bbox = mask.getbbox()
    if bbox is None:
        return
    grad = Image.new("RGB", (1, h))
    gp = grad.load()
    y0, y1 = bbox[1], bbox[3]
    for y in range(h):
        if y <= y0:
            gp[0, y] = (246, 250, 255)
        elif y >= y1:
            gp[0, y] = (198, 212, 236)
        else:
            gp[0, y] = _lerp((246, 250, 255), (128, 146, 178), (y - y0) / max(1, y1 - y0))
    img.paste(grad.resize((w, h)), (0, 0), mask)


def _stars(img: Image.Image, k: float) -> Image.Image:
    """确定性星场（公式生成，零随机、可复现）。"""
    w, h = img.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(260):
        gx = (i * 97) % 480
        gy = (i * 151 + (i % 7) * 13) % 640
        r = 1 + (i % 3)
        a = 40 + (i * 37) % 150
        x, y = int(gx * k), int(gy * k)
        rr = max(1, int(r * k * 0.8))
        tint = CYAN if i % 5 else VIOLET
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(*tint, a))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _galaxy(img: Image.Image, k: float) -> Image.Image:
    """斜向银河光带（三条平行细带 + 高斯模糊）。"""
    w, h = img.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for off, alpha, width in ((-40, 26, 26), (0, 34, 16), (44, 20, 30)):
        y0 = int((150 + off) * k)
        y1 = int((520 + off) * k)
        d.line([(-int(40 * k), y0), (w + int(40 * k), y1)],
               fill=(120, 170, 240, alpha), width=max(1, int(width * k)))
    layer = layer.filter(ImageFilter.GaussianBlur(max(1, int(26 * k))))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _grid_and_cards(img: Image.Image, k: float) -> Image.Image:
    """极淡组件网格 + 抽象卡片轮廓（喻 QML 组件体系与画廊）。"""
    w, h = img.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    step = int(40 * k)
    for gx in range(0, w + step, step):
        d.line([(gx, 0), (gx, h)], fill=(96, 148, 205, 15), width=max(1, int(1 * k)))
    for gy in range(0, h + step, step):
        d.line([(0, gy), (w, gy)], fill=(96, 148, 205, 15), width=max(1, int(1 * k)))
    cards = [
        (52, 372, 128, 84, CYAN), (300, 350, 128, 84, VIOLET),
        (150, 470, 180, 104, CYAN), (356, 470, 76, 104, GOLD),
    ]   # 底部两张卡片已收：避免轮廓蹭到 TAGLINE / 著者署名行
    for x, y, cw, ch, col in cards:
        box = [int(x * k), int(y * k), int((x + cw) * k), int((y + ch) * k)]
        d.rounded_rectangle(box, radius=max(2, int(8 * k)),
                            outline=(*col, 62), width=max(1, int(1 * k)))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _nova(img: Image.Image, cx: int, cy: int, k: float) -> Image.Image:
    """中心八芒新星 + 三道轨道环 + 辉光核。"""
    w, h = img.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    rmax = max(1, int(230 * k))
    step = max(1, int(7 * k))
    for r in range(rmax, 0, -step):
        a = max(0, int(34 * (1 - r / rmax)))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(86, 186, 255, a))

    for i in range(8):
        # 22.5° 起旋：八芒全部斜向，消除正上 / 正下 / 正左 / 正右的贯穿光柱，
        # 避免纵向亮线穿破标题、副标题与底部署名（首版实拍发现的缺陷）。
        ang = math.pi / 8 + math.pi / 4 * i
        long_ray = i % 2 == 0
        length = (140 if long_ray else 96) * k
        x2 = cx + int(math.cos(ang) * length)
        y2 = cy + int(math.sin(ang) * length)
        base_w = max(1, int((7 if long_ray else 4) * k))
        d.line([(cx, cy), (x2, y2)], fill=(190, 232, 255, 105), width=base_w * 3)
        d.line([(cx, cy), (x2, y2)], fill=(246, 252, 255, 225), width=base_w)

    for rr, alpha, width in ((122, 165, 2), (176, 96, 2), (232, 58, 1)):
        r = int(rr * k)
        d.ellipse([cx - r, cy - int(r * 0.34), cx + r, cy + int(r * 0.34)],
                  outline=(152, 212, 255, alpha), width=max(1, int(width * k)))

    core = int(17 * k)
    d.ellipse([cx - core, cy - core, cx + core, cy + core], fill=(255, 255, 255, 238))
    layer = layer.filter(ImageFilter.GaussianBlur(max(1, int(1.3 * k))))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def draw(size: tuple[int, int]) -> Image.Image:
    w, h = size
    k = w / 480.0

    def sc(v: float) -> int:
        return max(1, int(round(v * k)))

    img = _vgrad(w, h, [
        (0.00, (4, 6, 14)),
        (0.34, (8, 12, 26)),
        (0.62, (12, 20, 42)),
        (0.86, (7, 11, 24)),
        (1.00, (3, 5, 11)),
    ])
    img = _stars(img, k)
    img = _galaxy(img, k)
    img = _grid_and_cards(img, k)
    img = _nova(img, w // 2, int(h * 0.605), k)

    d = ImageDraw.Draw(img)

    d.text((w // 2, sc(46)), PRESS, font=ImageFont.truetype(FONT_CN, sc(15)),
           fill=(158, 180, 212), anchor="mm")
    d.line([(w // 2 - sc(104), sc(66)), (w // 2 + sc(104), sc(66))],
           fill=(86, 140, 194), width=sc(1))

    _metal_text(img, TITLE_EN, ImageFont.truetype(FONT_EN_BOLD, sc(58)), w // 2, sc(136), k)
    _metal_text(img, TITLE_CN, ImageFont.truetype(FONT_CN_BOLD, sc(44)), w // 2, sc(212), k)

    d.text((w // 2, sc(268)), SUB_EN, font=ImageFont.truetype(FONT_EN_BOLD, sc(15)),
           fill=(206, 224, 246), anchor="mm")
    d.text((w // 2, sc(298)), SUB_CN, font=ImageFont.truetype(FONT_CN, sc(17)),
           fill=(178, 200, 230), anchor="mm")

    d.line([(w // 2 - sc(96), h - sc(126)), (w // 2 + sc(96), h - sc(126))],
           fill=(86, 140, 194), width=sc(1))
    d.text((w // 2, h - sc(104)), TAGLINE, font=ImageFont.truetype(FONT_CN_BOLD, sc(14)),
           fill=(*GOLD, 255), anchor="mm")
    d.text((w // 2, h - sc(42)), AUTHOR, font=ImageFont.truetype(FONT_CN, sc(13)),
           fill=(140, 162, 194), anchor="mm")
    return img


def main() -> int:
    SRC_FULL.parent.mkdir(parents=True, exist_ok=True)
    full = draw(FULL_SIZE)
    full.save(SRC_FULL, "PNG", optimize=True)
    print(f"  {SRC_FULL.relative_to(NOVABOOK_ROOT).as_posix()} "
          f"{full.size[0]}x{full.size[1]} ({SRC_FULL.stat().st_size:,} B)")
    # 单一权威源：qrc 缩略副本统一由 <nova-book>/src/nova_book/studio/make_covers.py
    # 从全尺寸母版派生（七本同规格）。本脚本不再写缩略图，避免双源产出同一文件、
    # 造成字节不一致（重采样路径不同 → 187,218 B vs 188,489 B）。
    print("✅ 封皮全尺寸母版已生成；qrc 缩略请跑 studio/make_covers.py 派生")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
