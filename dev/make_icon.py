# -*- coding: utf-8 -*-
"""生成应用图标：盾牌 + 对勾，下方压一枚 PDF 字样。

输出三份：
  app_icon_master.png  2048x2048 母版（MSIX 打包时所有磁贴/缩放变体都由它统一缩放，
                       保证 scale-400 的 600/1240px 大图也锐利，不再从 256px 的 ICO 放大）
  app.ico              多尺寸 Windows 图标（最大 256，ICO 格式上限）
  app.icns             macOS .app 图标（多尺寸 ICNS）
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "app.ico")
MASTER = os.path.join(ROOT, "app_icon_master.png")
ICNS = os.path.join(ROOT, "app.icns")

# 以 512 为设计基准坐标，按 S/512 等比放大到 S 绘制，所有尺寸参数都跟着缩放。
S = 2048
K = S / 512.0

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\seguisb.ttf",
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\impact.ttf",
]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def load_font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def _pt(pts):
    return [(x * K, y * K) for x, y in pts]


def render_master():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c1, c2 = (47, 107, 255), (108, 74, 255)

    # 渐变圆角底
    base = Image.new("RGBA", (S, S))
    bd = ImageDraw.Draw(base)
    for y in range(S):
        bd.line([(0, y), (S, y)], fill=lerp(c1, c2, y / float(S)) + (255,))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
    img.paste(base, (0, 0), mask)

    # 白色盾牌（整体上移，给下方 PDF 字样留位置）
    shield = _pt([(256, 42), (384, 92), (384, 206), (256, 336), (128, 206), (128, 92)])
    d.polygon(shield, fill=(255, 255, 255, 255))
    inner = _pt([(256, 86), (344, 118), (344, 208), (256, 292), (168, 208), (168, 118)])
    d.polygon(inner, fill=c1 + (255,))
    # 勾
    d.line(_pt([(202, 196), (240, 234), (314, 150)]), fill=(255, 255, 255, 255),
           width=int(round(28 * K)), joint="curve")

    # 下方 PDF 字样（手动字距，三个字母更紧凑）
    txt = "PDF"
    font = load_font(int(round(142 * K)))
    gap = 4 * K
    widths = []
    for ch in txt:
        bb = d.textbbox((0, 0), ch, font=font)
        widths.append(bb[2] - bb[0])
    total = sum(widths) + gap * (len(txt) - 1)
    x = (S - total) / 2.0
    bb = d.textbbox((0, 0), txt, font=font)
    asc, _desc = bb[1], bb[3]
    target_top = 356 * K
    y = target_top - asc
    for ch, w in zip(txt, widths):
        d.text((x, y), ch, font=font, fill=(255, 255, 255, 255))
        x += w + gap

    return img


def main():
    master_img = render_master()
    master_img.save(MASTER)
    print("master:", os.path.abspath(MASTER), master_img.size)

    # ICO 最大只支持 256，逐档从 2048 母版 LANCZOS 下采样，比先缩到 256 再存各档更锐利
    sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    # Pillow 保存多尺寸 ICO 时可传 append_images 让每一档独立缩放
    frames = [master_img.resize(sz, Image.LANCZOS) for sz in sizes]
    frames[-1].save(OUT, format="ICO", sizes=sizes, append_images=frames[:-1])
    print("icon:", os.path.abspath(OUT))

    # macOS .app 图标（多尺寸 ICNS；Pillow 直接写 PNG 压缩的 ic07~ic14 块）
    master_img.save(ICNS, format="ICNS")
    print("icns:", os.path.abspath(ICNS))


if __name__ == "__main__":
    main()