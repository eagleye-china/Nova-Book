# books/<book>/tools/make_cover.py
"""通用封皮生成器（程序化、可复现、零外部素材），供 book20261201_02/03/04/05 共用。

元数据取同目录 ``book.json``：symbol 决定中心意象（neural / cell / code / seal），
palette 决定配色，title/subtitle/tagline 决定文字。四书共用同一份绘制逻辑，
仅以 book.json 区分——确定性几何、零随机、零外部图片，重跑字节一致。

产物：``<nova-book>/images/cover<id>.png``（1536×2048 全尺寸母版）。
qrc 缩略副本属 CSA 并行维护，本脚本不写（单一权威源，避免双源字节漂移）。

运行::

    python books/<book>/tools/make_cover.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BOOK_DIR = Path(__file__).resolve().parent.parent
TOOLS_DIR = BOOK_DIR / "tools"
NOVABOOK_ROOT = BOOK_DIR.parents[4]
META = json.loads((TOOLS_DIR / "book.json").read_text(encoding="utf-8"))

SRC_FULL = NOVABOOK_ROOT / "images" / f"cover{META['id'][4:]}.png"
FULL_SIZE = (1536, 2048)

TITLE_MAIN = META["title"].split("——")[0]
TITLE_SUB = META["title"].split("——")[1] if "——" in META["title"] else ""
SUB_EN = META["subtitle_en"]
SUB_CN = META["subtitle_cn"]
PRESS = "小诺（Nova）AI 出版社"
AUTHOR = "著者 小诺（Nova） · 唯一署名"
TAGLINE = META["tagline"]
SYMBOL = META["symbol"]
PAL = META["palette"]
PRIMARY = tuple(PAL["primary"])
ACCENT = tuple(PAL["accent"])
TEXT = tuple(PAL["text"])
BG1 = tuple(PAL["bg1"])
BG2 = tuple(PAL["bg2"])

FONT_CN_BOLD = META["font_cn"]
FONT_CN = "C:/Windows/Fonts/msyh.ttc"
FONT_EN_BOLD = "C:/Windows/Fonts/arialbd.ttf"


def _lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _vgrad(w, h, stops):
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


def _metal_text(img, text, font, cx, cy, k):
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
            gp[0, y] = _lerp(TEXT, (128, 146, 178), 1.0)
        else:
            gp[0, y] = _lerp((246, 250, 255), (128, 146, 178), (y - y0) / max(1, y1 - y0))
    img.paste(grad.resize((w, h)), (0, 0), mask)


def _ambient(img, k):
    """确定性氛围点阵（公式生成，零随机），配色随 palette。"""
    w, h = img.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(220):
        gx = (i * 97 + 13) % 480
        gy = (i * 151 + (i % 7) * 13) % 640
        r = 1 + (i % 3)
        a = 30 + (i * 37) % 120
        x, y = int(gx * k), int(gy * k)
        rr = max(1, int(r * k * 0.8))
        tint = PRIMARY if i % 4 else ACCENT
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(*tint, a))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _grid(img, k):
    w, h = img.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    step = int(40 * k)
    for gx in range(0, w + step, step):
        d.line([(gx, 0), (gx, h)], fill=(*PRIMARY, 13), width=max(1, int(1 * k)))
    for gy in range(0, h + step, step):
        d.line([(0, gy), (w, gy)], fill=(*PRIMARY, 13), width=max(1, int(1 * k)))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _symbol_neural(img, cx, cy, k):
    """工业超脑：中心辉光核 + 环形神经网络节点与连线（准确·正确·极致）。"""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for r in range(max(1, int(210 * k)), 0, -max(1, int(7 * k))):
        a = max(0, int(30 * (1 - r / (210 * k))))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*PRIMARY, a))
    nodes = []
    n = 14
    for i in range(n):
        ang = 2 * math.pi * i / n + math.pi / 14
        rad = (120 + (i % 3) * 42) * k
        nodes.append((cx + int(math.cos(ang) * rad), cy + int(math.sin(ang) * rad)))
    for i in range(n):
        for j in range(i + 1, n):
            if (j - i) % 3 == 0 or (j - i) == n - 1:
                d.line([nodes[i], nodes[j]], fill=(*PRIMARY, 44), width=max(1, int(1 * k)))
    for i, (x, y) in enumerate(nodes):
        rr = max(2, int((7 if i % 4 == 0 else 4) * k))
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(*ACCENT, 210))
    for rr, alpha, wd in ((118, 150, 2), (172, 90, 2), (228, 52, 1)):
        r = int(rr * k)
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  outline=(*PRIMARY, alpha), width=max(1, int(wd * k)))
    core = int(19 * k)
    d.ellipse([cx - core, cy - core, cx + core, cy + core], fill=(255, 255, 255, 240))
    layer = layer.filter(ImageFilter.GaussianBlur(max(1, int(1.1 * k))))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _symbol_cell(img, cx, cy, k):
    """电解槽状态诊断：槽体剖面 + 上升铝液层 + 阳极块阵列。"""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    bw, bh = int(300 * k), int(200 * k)
    box = [cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2]
    d.rounded_rectangle(box, radius=max(2, int(10 * k)), outline=(*PRIMARY, 150),
                        width=max(1, int(2 * k)))
    for i in range(6):
        ax = cx - bw // 2 + int((i + 1) * bw / 7)
        d.rectangle([ax - int(12 * k), cy - bh // 2 + int(16 * k),
                     ax + int(12 * k), cy - int(10 * k)],
                    fill=(*ACCENT, 70), outline=(*ACCENT, 150), width=max(1, int(1 * k)))
    for i in range(5):
        y = cy + int(6 * k) + i * int(9 * k)
        d.line([(cx - bw // 2 + int(14 * k), y), (cx + bw // 2 - int(14 * k), y)],
               fill=(*PRIMARY, 120 - i * 18), width=max(1, int(2 * k)))
    d.line([(cx - bw // 2 - int(30 * k), cy + bh // 2 + int(10 * k)),
            (cx + bw // 2 + int(30 * k), cy + bh // 2 + int(10 * k))],
           fill=(*ACCENT, 90), width=max(1, int(2 * k)))
    layer = layer.filter(ImageFilter.GaussianBlur(max(1, int(0.8 * k))))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _symbol_code(img, cx, cy, k):
    """编程语言：终端窗口 + > 提示符 + 逐行代码高亮条。"""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    bw, bh = int(320 * k), int(210 * k)
    x0, y0 = cx - bw // 2, cy - bh // 2
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=max(2, int(10 * k)),
                        fill=(*BG2, 210), outline=(*PRIMARY, 160), width=max(1, int(2 * k)))
    d.line([(x0, y0 + int(28 * k)), (x0 + bw, y0 + int(28 * k))],
           fill=(*PRIMARY, 90), width=max(1, int(1 * k)))
    for i in range(3):
        d.ellipse([x0 + int((14 + i * 18) * k), y0 + int(10 * k),
                   x0 + int((22 + i * 18) * k), y0 + int(18 * k)], fill=(*ACCENT, 180))
    d.text((x0 + int(18 * k), y0 + int(48 * k)), "> _",
           font=ImageFont.truetype(FONT_EN_BOLD, sc(k, 20)), fill=(*ACCENT, 230))
    d.text((x0 + int(18 * k), y0 + int(86 * k)), "print(\"Hello, World!\")",
           font=ImageFont.truetype(FONT_EN_BOLD, sc(k, 17)), fill=(*PRIMARY, 210))
    for i, ln in enumerate((230, 150, 190, 110)):
        y = y0 + int((126 + i * 20) * k)
        d.rectangle([x0 + int(18 * k), y, x0 + int((18 + ln) * k), y + int(8 * k)],
                    fill=(*PRIMARY, 70))
    layer = layer.filter(ImageFilter.GaussianBlur(max(1, int(0.6 * k))))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def _symbol_seal(img, cx, cy, k):
    """定本：指纹同心弧环 + 朱砂方印（印文「定本」）+ 对角封缄点。"""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, (r, a, wd) in enumerate(
        ((96, 150, 3), (132, 110, 2), (168, 80, 2), (204, 52, 1), (240, 30, 1))
    ):
        rr = int(r * k)
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr],
              start=18 + i * 7, end=342 - i * 5,
              fill=(*PRIMARY, a), width=max(1, int(wd * k)))
    side = int(172 * k)
    d.rounded_rectangle(
        [cx - side // 2, cy - side // 2, cx + side // 2, cy + side // 2],
        radius=max(2, int(9 * k)), fill=(*ACCENT, 218),
        outline=(*PRIMARY, 235), width=max(1, int(3 * k)),
    )
    inner = int(side * 0.80)
    d.rectangle([cx - inner // 2, cy - inner // 2, cx + inner // 2, cy + inner // 2],
                outline=(*TEXT, 205), width=max(1, int(2 * k)))
    d.text((cx, cy), "定本", font=ImageFont.truetype(FONT_CN_BOLD, sc(k, 74)),
           fill=(*TEXT, 245), anchor="mm")
    for ang in (42, 138, 222, 318):
        rad = int(152 * k)
        x = cx + int(math.cos(math.radians(ang)) * rad)
        y = cy + int(math.sin(math.radians(ang)) * rad)
        rr = int(7 * k)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(*ACCENT, 235))
    layer = layer.filter(ImageFilter.GaussianBlur(max(1, int(0.7 * k))))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def sc(k, v):
    return max(1, int(round(v * k)))


def draw(size):
    w, h = size
    k = w / 480.0

    img = _vgrad(w, h, [
        (0.00, BG1),
        (0.34, _lerp(BG1, BG2, 0.5)),
        (0.62, BG2),
        (0.86, _lerp(BG2, BG1, 0.4)),
        (1.00, BG1),
    ])
    img = _ambient(img, k)
    img = _grid(img, k)
    sym = {
        "neural": _symbol_neural,
        "cell": _symbol_cell,
        "code": _symbol_code,
        "seal": _symbol_seal,
    }[SYMBOL]
    img = sym(img, w // 2, int(h * 0.605), k)

    d = ImageDraw.Draw(img)
    d.text((w // 2, sc(k, 46)), PRESS, font=ImageFont.truetype(FONT_CN, sc(k, 15)),
           fill=(*TEXT, 170), anchor="mm")
    d.line([(w // 2 - sc(k, 104), sc(k, 66)), (w // 2 + sc(k, 104), sc(k, 66))],
           fill=(*PRIMARY, 160), width=sc(k, 1))

    _metal_text(img, TITLE_MAIN, ImageFont.truetype(FONT_CN_BOLD, sc(k, 52)),
                w // 2, sc(k, 128), k)
    if TITLE_SUB:
        _metal_text(img, TITLE_SUB, ImageFont.truetype(FONT_CN_BOLD, sc(k, 30)),
                    w // 2, sc(k, 196), k)
    d.text((w // 2, sc(k, 250)), SUB_EN, font=ImageFont.truetype(FONT_EN_BOLD, sc(k, 13)),
           fill=(*TEXT, 200), anchor="mm")
    d.text((w // 2, sc(k, 282)), SUB_CN, font=ImageFont.truetype(FONT_CN, sc(k, 14)),
           fill=(*TEXT, 170), anchor="mm")

    d.line([(w // 2 - sc(k, 96), h - sc(k, 126)), (w // 2 + sc(k, 96), h - sc(k, 126))],
           fill=(*PRIMARY, 160), width=sc(k, 1))
    d.text((w // 2, h - sc(k, 104)), TAGLINE, font=ImageFont.truetype(FONT_CN_BOLD, sc(k, 14)),
           fill=(*ACCENT, 255), anchor="mm")
    d.text((w // 2, h - sc(k, 42)), AUTHOR, font=ImageFont.truetype(FONT_CN, sc(k, 13)),
           fill=(*TEXT, 150), anchor="mm")
    return img


def main() -> int:
    SRC_FULL.parent.mkdir(parents=True, exist_ok=True)
    full = draw(FULL_SIZE)
    full.save(SRC_FULL, "PNG", optimize=True)
    print(f"  {SRC_FULL.relative_to(NOVABOOK_ROOT).as_posix()} "
          f"{full.size[0]}x{full.size[1]} ({SRC_FULL.stat().st_size:,} B)")
    print("✅ 封皮全尺寸母版已生成；qrc 缩略由 studio/make_covers.py 派生（CSA 并行维护）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
