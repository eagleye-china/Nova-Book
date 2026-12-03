# src/nova_book/studio/make_covers.py
"""派生「一书一封皮」两层资产（生成物禁手改，唯一法源 ``bridge.py``）。

CSA 11-29 17:20 定调：**书籍资产** 与 **UI 轮播缩略图** 用途不同，禁止混用。

    ① 书籍资产 = ``<nova-book>/images/`` 全尺寸原图（1536×2048，未降采样）
       —— 供 ``books/*/00-卷首/00_封面.md``、``articles/*_AllInOne.md``
       与出书（PDF / LaTeX）使用，必须保持封皮级分辨率。
    ② UI 轮播 = ``src/nova_book/resources/images/`` 下 4 张
       （cover20261127_01 / cover20261128_01 / cover20261129_01 /
        cover20261130_01.png）
       （480×640 qrc 缩略副本）—— 仅供 NovaStudio 轮播（窗口约 116×150），
       由 ``pyside6-rcc`` 编进进程内存，运行时零磁盘读取。

唯一法源 = ``bridge.py::COVER_SOURCES``（封皮文件名, 书号）。11-30 04:xx T40
再归一：书目录 ``book<YYYYMMDD>_<NN>`` 与封皮 ``cover<YYYYMMDD>_<NN>`` **同名对应**
（日期制取代 3 位流水号，命名空间按日无限）。两列仍显式登记以防臆造、但可互推；
**images/ 与 resources/images/ 两层资产同名**。CSA 16:46「一书一封皮」：

    cover20261127_01.png → book20261127_01《预构范式与契约驱动开发》
    cover20261128_01.png → book20261128_01《大国铝基》
    cover20261129_01.png → book20261129_01《智慧工厂》
    cover20261130_01.png → book20261130_01《飞天10秒》

源 = ``<nova-book>/images/<文件名>`` —— **4 张 CSA 原图已按 17:37 口径归一
改名**（cover20261128_01 / cover20261129_01 主用、cover20261128_02 /
cover20261129_02 备用），字节零改动；脚本只读，
绝不改写 / 删除。book20261127_01 在 CSA 资产里**没有封皮原图**，故由本脚本依
``COVER_GENERATED_FULL`` 程序化绘制一张 **1536×2048 全尺寸母版**落到
``images/cover20261127_01.png``（属本次新增资产，非回改史料）：
文案全部取自 ``bridge.py::BOOK_META``（书名 / 副标题 / 卷篇）+ 出版社实名，
几何图形为固定坐标可复现，零臆造、零外部素材；风格对齐既有 CSA 封面
（深色科技底 · 银灰金属书名 · 节点网络光带 · 底部题注）。母版再由本脚本
派生 480×640 qrc 缩略图，**两份同源**。

> 体积辨析：4 张原图共 11.8MB（1536×2048），若直接编进 qrc 实测膨胀
> 3.11× → 约 37MB；缩略后产物约 3.1MB，轮播窗口仅约 116×150，零画质损失。
> **书籍封面不走 qrc**，故不受该约束；只在改了封皮原图后才需重派生。

运行::

    python -m nova_book.studio.make_covers
    python src/nova_book/studio/make_covers.py

> T52（11-30 深夜）现行：``COVER_SOURCES`` 已扩至 **6 张**（新增
> ``cover20261130_03.png`` = ``book20261130_03``《夜里生花》首创书皮）。
> 本段上方「4 张 / 4 张 CSA 原图」等为 11-29 及 11-30 04:xx 时点史料，逐字不回改；
> 脚本逻辑始终以 ``bridge.py::COVER_SOURCES`` 为唯一法源，派生张数随书数增长。
"""
# ══ 12-03 13:4x 现行（CSA「轮播改读项目根 images/」拍板）══
# 缩略层 src/nova_book/resources/images/ 已物理删除，本脚本不再派生 480×640 qrc
# 缩略副本；职责收束为「程序化补绘唯一全尺寸母版 + 磁盘实判 77 张原图齐备」。
# 上方 11-29 17:20「两层分工 / qrc 缩略 / 体积辨析」与 T52 段落为史料，逐字不回改。
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

STUDIO_DIR = Path(__file__).resolve().parent
if __package__:
    from .bridge import (
        BOOK_META,
        COVER_ASSET_REL,
        COVER_GENERATED_FULL,
        COVER_SOURCES,
        NOVABOOK_ROOT,
    )
else:
    if str(STUDIO_DIR) not in sys.path:
        sys.path.insert(0, str(STUDIO_DIR))
    from bridge import (
        BOOK_META,
        COVER_ASSET_REL,
        COVER_GENERATED_FULL,
        COVER_SOURCES,
        NOVABOOK_ROOT,
    )

SRC_DIR = NOVABOOK_ROOT / COVER_ASSET_REL


def _cover_rel(name: str) -> str:
    """与 bridge.cover_image_rel 同口径（派生脚本自包含）。"""
    d = name[5:13]
    return f"{d[:4]}/{d[4:6]}/{d[6:8]}/{name}"
FULL_SIZE = (1536, 2048)      # 书籍资产母版：与 CSA 原图同级分辨率（缩略派生已退场）

# Windows 系统字体（离屏截图同样走 C:/Windows/Fonts，坑位 76 同源）
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msyh.ttc"


def _font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def _gradient_strip(width: int, h: int, top, mid, bottom, y0: int, y1: int) -> Image.Image:
    """生成 width×h 的三段竖向渐变条，供金属字蒙版 paste。"""
    strip = Image.new("RGB", (1, h))
    px = strip.load()

    def lerp(a, b, t):
        return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

    span = max(1, y1 - y0)
    half = span / 2
    for y in range(h):
        if y <= y0:
            px[0, y] = top
        elif y >= y1:
            px[0, y] = bottom
        elif y <= y0 + half:
            px[0, y] = lerp(top, mid, (y - y0) / half)
        else:
            px[0, y] = lerp(mid, bottom, (y - y0 - half) / half)
    return strip.resize((width, h))


def _metal_text(img: Image.Image, text: str, font, cx: int, cy: int) -> None:
    """银灰金属渐变字 + 轻投影，对齐 CSA 封面「大国铝基 / 智慧工厂」质感。"""
    w, h = img.size
    # 投影
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.text((cx + 2, cy + 3), text, font=font, fill=(0, 0, 0, 170), anchor="mm")
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"), (0, 0))

    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.text((cx, cy), text, font=font, fill=255, anchor="mm")
    bbox = mask.getbbox()
    if bbox is None:
        return
    grad = _gradient_strip(
        w, h, (242, 247, 255), (126, 143, 173), (206, 217, 236),
        bbox[1], bbox[3],
    )
    img.paste(grad, (0, 0), mask)


def _draw_generated(book_id: str, dst: Path, size: tuple[int, int]) -> tuple[int, int]:
    """为无 CSA 原图的 book20261127_01 程序化绘制一张品牌封皮（可复现，零臆造）。

    ``size`` 可为全尺寸母版 1536×2048（书籍资产）或基准 480×640；
    所有坐标 / 字号 / 线宽按 ``k = w / 480`` 等比缩放，两种尺寸视觉一致。
    """
    w, h = size
    k = w / 480.0

    def sc(v: float) -> int:
        return max(1, int(round(v * k)))

    meta = BOOK_META[book_id]

    # ① 深色竖向渐变底
    bg = Image.new("RGB", (1, h))
    bp = bg.load()
    for y in range(h):
        t = y / (h - 1)
        bp[0, y] = (int(9 + 8 * t), int(15 + 17 * t), int(31 + 30 * t))
    img = bg.resize((w, h))

    # ② 中心冷光晕（ImageChops 相加，免 numpy 依赖）
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    cx, cy = w // 2, int(h * 0.625)
    rmax = sc(230)
    for rad in range(rmax, 0, -sc(5)):
        a = max(0, int(24 * (1 - rad / rmax)))
        gd.ellipse([cx - rad, cy - rad // 2, cx + rad, cy + rad // 2],
                   fill=(a // 3, a, min(255, int(a * 1.7))))
    img = ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(sc(34))))

    # ③ 预构 / 契约意象：固定坐标节点网络 + 青蓝光带（零随机，可复现）
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    nodes = [
        (cx, cy - sc(78)), (cx - sc(118), cy - sc(18)), (cx + sc(122), cy - sc(26)),
        (cx - sc(74), cy + sc(72)), (cx + sc(78), cy + sc(66)), (cx - sc(152), cy + sc(104)),
        (cx + sc(156), cy + sc(98)), (cx, cy + sc(126)), (cx - sc(38), cy - sc(104)),
        (cx + sc(44), cy - sc(98)),
    ]
    edges = [
        (0, 1), (0, 2), (0, 8), (0, 9), (1, 3), (2, 4), (1, 5),
        (2, 6), (3, 7), (4, 7), (3, 5), (4, 6), (1, 8), (2, 9),
        (5, 7), (6, 7), (3, 4),
    ]
    for i, j in edges:                       # 外层柔光
        ld.line([nodes[i], nodes[j]], fill=(54, 150, 240, 46), width=sc(7))
    for i, j in edges:                       # 内层亮线
        ld.line([nodes[i], nodes[j]], fill=(132, 208, 255, 168), width=sc(1))
    for x, y in nodes:
        ld.ellipse([x - sc(11), y - sc(11), x + sc(11), y + sc(11)],
                   fill=(70, 180, 255, 34))
        ld.ellipse([x - sc(3), y - sc(3), x + sc(3), y + sc(3)],
                   fill=(224, 246, 255, 255))
    # 三条弧光带（预构 → 契约 → 落地）
    for inset, alpha, col in ((96, 90, (96, 200, 255)),
                              (128, 120, (226, 176, 96)),
                              (160, 70, (96, 200, 255))):
        si = sc(inset)
        oy = cy + sc(40)
        box = [cx - si * 2, oy - si // 2, cx + si * 2, oy + si // 2]
        ld.arc(box, 196, 344, fill=(*col, alpha), width=sc(2))
    img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")

    d = ImageDraw.Draw(img)
    # ④ 顶部社名 + 分隔线
    d.text((w // 2, sc(44)), "小诺（Nova）AI 出版社",
           font=_font(FONT_REG, sc(15)), fill=(158, 180, 212), anchor="mm")
    d.line([(w // 2 - sc(96), sc(64)), (w // 2 + sc(96), sc(64))],
           fill=(86, 140, 194), width=sc(1))

    # ⑤ 银灰金属书名（两行连读即完整书名，取自 BOOK_META）
    title = meta["title"]                      # 预构范式与契约驱动开发
    _metal_text(img, title[:4], _font(FONT_BOLD, sc(62)), w // 2, sc(132))
    _metal_text(img, title[4:], _font(FONT_BOLD, sc(50)), w // 2, sc(200))

    # ⑥ 副标题
    d.text((w // 2, sc(254)), meta["subtitle"],
           font=_font(FONT_REG, sc(17)), fill=(196, 212, 232), anchor="mm")

    # ⑦ 底部题注（全部来自磁盘事实）
    d.line([(w // 2 - sc(120), h - sc(74)), (w // 2 + sc(120), h - sc(74))],
           fill=(86, 140, 194), width=sc(1))
    d.text((w // 2, h - sc(52)), "构想 · 实现 · 打磨 · 封版  |  " + meta["volumes"],
           font=_font(FONT_REG, sc(14)), fill=(214, 178, 108), anchor="mm")
    d.text((w // 2, h - sc(28)), "著者 小诺（Nova）  ·  唯一署名",
           font=_font(FONT_REG, sc(13)), fill=(140, 162, 194), anchor="mm")

    img.save(dst, "PNG", optimize=True)
    return img.size


def main() -> int:
    """12-03 现行：校验全库主封皮原图齐备；唯一程序化母版缺失时补绘。

    缩略派生已退场：轮播直读 <nova-book>/images/ 全尺寸原图（file:/// URL，
    NovaCarouselSlide 自动等比裁剪铺满），零 qrc 缩略、零副产物。
    """
    drawn = []
    missing = []
    for name, book_id in COVER_SOURCES:
        src = SRC_DIR / _cover_rel(name)
        if name == COVER_GENERATED_FULL and not src.is_file():
            size = _draw_generated(book_id, src, FULL_SIZE)
            drawn.append(f"{name} {size[0]}x{size[1]}")
        if not src.is_file():
            missing.append(str(src))
            continue
        with Image.open(src) as raw:
            w, h = raw.size
        if w < FULL_SIZE[0] or h < FULL_SIZE[1]:
            missing.append(f"{name} 分辨率不足 {w}x{h}")
    print(f"全库主封皮原图 {len(COVER_SOURCES)} 张校验："
          f"齐备 {len(COVER_SOURCES) - len(missing)} / 补绘母版 {len(drawn)}")
    for d in drawn:
        print("  补绘", d)
    if missing:
        for m in missing:
            print("  缺失", m)
        print("❌ 校验未通过")
        return 1
    print(f"✅ {len(COVER_SOURCES)} 张全尺寸原图齐备（{FULL_SIZE[0]}x{FULL_SIZE[1]}），"
          f"轮播由 bridge._build_covers() 派生 file:/// URL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
