#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成/修正官网展示图与真实应用图标派生文件（幂等，可重复运行）。

为什么单独留这个脚本：
  以前官网首屏横幅、Windows 浏览器壳标签图标是用临时脚本拼的，临时脚本里手画过
  「橙红色 PDF 方块」当标签图标、「蓝底 PDF 方块」当品牌标，都不是软件真实图标。
  本脚本规定：凡是要放应用图标的位置，一律读取 app_icon_master.png；
  手机抠图只保留机身圆角轮廓（含侧键），外部 Alpha=0，不再垫浅色/深色矩形底。

用法：
    python dev/make_site_shots.py
"""
import os
import re

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
ASSETS = os.path.join(SITE, "assets")

REG_FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD_FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def font(size, bold=False):
    path = BOLD_FONT if bold and os.path.exists(BOLD_FONT) else REG_FONT
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def app_version():
    src = open(os.path.join(ROOT, "pdfmask.py"), encoding="utf-8").read()
    m = re.search(r'^VERSION\s*=\s*"([0-9.]+)"', src, re.M)
    return m.group(1) if m else ""


def master_icon(px):
    im = Image.open(os.path.join(ROOT, "app_icon_master.png")).convert("RGBA")
    return im.resize((px, px), Image.LANCZOS)


def make_icons():
    """网页 favicon、导航品牌标统一用软件真实母版图标。"""
    icon256 = master_icon(256)
    icon256.save(os.path.join(ASSETS, "app-icon.png"), "PNG", optimize=True)
    # 苹果触控图标不支持透明底，用图标自身底色填满圆角外侧
    apple = Image.new("RGBA", (180, 180), (47, 107, 255, 255))
    big = master_icon(180)
    apple.alpha_composite(big)
    apple.convert("RGB").save(os.path.join(ASSETS, "apple-touch-icon.png"), "PNG", optimize=True)
    icon256.save(os.path.join(ASSETS, "favicon.ico"), "ICO",
                 sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    # 同时放一份在项目根，兜住浏览器直接请求 /favicon.ico 的行为
    icon256.save(os.path.join(SITE, "favicon.ico"), "ICO",
                 sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])


def row_span_mask_light(im):
    """亮色单手机图：背景为浅灰渐变，逐行取左右黑边框外缘并填满中间。

    相比手算圆角半径，这能同时保留真实侧键与圆角抗锯齿外沿，且不会带进背景矩形。
    """
    w, h = im.size
    px = im.load()
    m = Image.new("L", (w, h), 0)
    mp = m.load()
    for y in range(h):
        xs = []
        for x in range(w):
            r, g, b = px[x, y][:3]
            if r < 115 and g < 118 and b < 128:
                xs.append(x)
        if len(xs) >= 4 and xs[-1] - xs[0] > 120:
            for x in range(xs[0], xs[-1] + 1):
                mp[x, y] = 255
    # 轻微平滑边缘，去掉逐行扫描的阶梯感
    return m.filter(ImageFilter.GaussianBlur(0.6))


def silhouette_from_alpha(im, threshold=128):
    a = im.getchannel("A").point(lambda v: 255 if v >= threshold else 0)
    return a.filter(ImageFilter.GaussianBlur(0.6))


def tight_cutout(rgba, mask, pad=4):
    bbox = mask.getbbox()
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(rgba.width, x1 + pad)
    y1 = min(rgba.height, y1 + pad)
    out = rgba.crop((x0, y0, x1, y1)).copy()
    out.putalpha(mask.crop((x0, y0, x1, y1)))
    return out


def make_feature_cutouts():
    """把亮色带渐变底、暗色带半透明雾底的功能图统一变成纯手机轮廓 RGBA 图。"""
    # 幂等注意：本函数只应在「原始带底版本」上跑一次；若输入已是 RGBA 透明底且
    # 尺寸与上一轮输出一致，则按已有 Alpha 轮廓收敛，不会重复叠加或失真。
    for name in ("home", "mask", "export"):
        light_path = os.path.join(ASSETS, "feature-%s.webp" % name)
        dark_path = os.path.join(ASSETS, "feature-%s-dark.webp" % name)
        li = Image.open(light_path)
        if li.mode != "RGBA":
            mask_l = row_span_mask_light(li.convert("RGB"))
            lc = tight_cutout(li.convert("RGBA"), mask_l)
            lc.save(light_path, "WEBP", quality=94, method=6)
        di = Image.open(dark_path).convert("RGBA")
        mask_d = silhouette_from_alpha(di, 128)
        dc = tight_cutout(di, mask_d)
        dc.save(dark_path, "WEBP", quality=94, method=6)


def drop_shadow_alpha(canvas, rgba, x, y, blur=24, dy=18, alpha=90):
    """按手机真实 Alpha 轮廓画投影（绝不用矩形框投影）。"""
    a = rgba.getchannel("A")
    sh_a = a.point(lambda v: int(v * alpha / 255)).filter(ImageFilter.GaussianBlur(blur))
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    dark = Image.new("RGBA", rgba.size, (8, 14, 30, 255))
    dark.putalpha(sh_a)
    layer.alpha_composite(dark, (x, y + dy))
    canvas.alpha_composite(layer)


def patch_windows_tab_icon():
    """把 platform-windows*.webp 模拟浏览器标签里手画的橙红方块换成真实应用图标。"""
    # 外层画布坐标：窗口 (96,100)，标签 (114,112)，原假图标方块 (126,122)-(154,150)
    for en in (False, True):
        for dark in (False, True):
            name = "platform-windows%s%s.webp" % ("-en" if en else "", "-dark" if dark else "")
            path = os.path.join(ASSETS, name)
            im = Image.open(path).convert("RGBA")
            d = ImageDraw.Draw(im)
            tab_bg = (37, 44, 62, 255) if dark else (252, 253, 255, 255)
            # 先铺平整个旧图标区域（含圆角外侧 2px），再贴真实图标，彻底盖掉橙红残边
            d.rectangle((122, 118, 158, 154), fill=tab_bg)
            ic = master_icon(30)
            im.alpha_composite(ic, (125, 121))
            im.convert("RGB").save(path, "WEBP", quality=92, method=6)


def grad(w, h, a, b):
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        t = y / (h - 1)
        c = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return im


def rounded_paste_window(canvas, img, box, radius):
    x, y, w, h = box
    img = img.resize((w, h), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    op = 90 if canvas.getpixel((10, 10))[0] < 80 else 60
    sd.rounded_rectangle((x - 2, y + 16, x + w + 2, y + h + 22), radius=radius + 6, fill=(6, 12, 28, op))
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    canvas.alpha_composite(sh)
    canvas.paste(img, (x, y), mask)


def make_hero():
    W, H = 2400, 1395
    ver = app_version()
    for lang in ("zh", "en"):
        for mode in ("light", "dark"):
            dark = mode == "dark"
            top = (13, 18, 31) if dark else (245, 247, 252)
            bot = (22, 29, 48) if dark else (232, 237, 247)
            canvas = grad(W, H, top, bot).convert("RGBA")
            wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            wd = ImageDraw.Draw(wash)
            wd.ellipse((W * 0.30, H * 0.02, W * 0.98, H * 0.85), fill=(60, 95, 200, 42 if not dark else 34))
            wash = wash.filter(ImageFilter.GaussianBlur(200))
            canvas.alpha_composite(wash)

            d = ImageDraw.Draw(canvas)
            ink = (243, 246, 252, 255) if dark else (24, 32, 48, 255)
            sub = (214, 222, 238, 255) if dark else (76, 88, 108, 255)
            mut = (170, 182, 204, 255) if dark else (120, 132, 150, 255)
            # 真实应用图标（不再画蓝底 PDF 假方块）
            canvas.alpha_composite(master_icon(78), (112, 136))
            d.text((212, 147), "pdf-privacy-masker", font=font(40), fill=mut)

            if lang == "zh":
                t1, t2 = "PDF 隐私打码", "拖进去就好"
                sublines = ["自动认出手机号、身份证、银行卡、",
                            "姓名等敏感信息，用不可还原的马赛克盖掉，",
                            "全程在本机完成。"]
                pill = "Windows · Android · 不联网也能用"
                cap = ["界面为当前版本 v%s 的真实运行截图；" % ver,
                       "浏览器外壳、渐变底与投影为合成展示效果。"]
            else:
                t1, t2 = "PDF Privacy", "Masker"
                sublines = ["Detects phone numbers, ID numbers, bank cards,",
                            "names and more — then covers them all with",
                            "irreversible mosaic. Nothing leaves your device."]
                pill = "Windows · Android · Works offline"
                cap = ["Real current-version v%s app capture;" % ver,
                       "browser chrome, gradient and shadow are composited display framing."]
            d.text((112, 270), t1, font=font(104, True), fill=ink)
            d.text((112, 396), t2, font=font(104, True), fill=ink)
            yy = 540 if lang == "zh" else 536
            for i, ln in enumerate(sublines):
                d.text((112, yy + i * (50 if lang == "zh" else 50)), ln,
                       font=font(35 if lang == "zh" else 34), fill=sub)
            py = 736 if lang == "zh" else 716
            pw = int(d.textlength(pill, font=font(34))) + 74
            d.rounded_rectangle((112, py, 112 + pw, py + 70), radius=35,
                                fill=(255, 255, 255, 255) if not dark else (32, 40, 58, 255),
                                outline=(220, 226, 238, 255) if not dark else (61, 72, 96, 255), width=2)
            d.text((112 + 37, py + 14), pill, font=font(34),
                   fill=(42, 52, 72, 255) if not dark else (224, 232, 247, 255))
            cy = 1260
            for i, ln in enumerate(cap):
                d.text((112, cy + i * 36), ln, font=font(22), fill=mut)

            # 电脑窗口（标签图标已是真实应用图标）
            plat = Image.open(os.path.join(
                ASSETS, "platform-windows%s%s.webp" % ("-en" if lang == "en" else "",
                                                       "-dark" if dark else ""))).convert("RGB")
            crop = plat.crop((96, 100, 96 + 1960, 100 + 1354))
            rounded_paste_window(canvas, crop, (900, 150, 1390, 960), radius=26)

            # 两台手机：直接用带 Alpha 的纯机身图 alpha_composite，不再垫矩形卡
            f1 = Image.open(os.path.join(ASSETS, "feature-home%s.webp" % ("-dark" if dark else ""))).convert("RGBA")
            f2 = Image.open(os.path.join(ASSETS, "feature-mask%s.webp" % ("-dark" if dark else ""))).convert("RGBA")
            ph_h = 700
            f1 = f1.resize((int(round(ph_h * f1.width / f1.height)), ph_h), Image.LANCZOS)
            f2 = f2.resize((int(round(ph_h * f2.width / f2.height)), ph_h), Image.LANCZOS)
            # 两台等高、底边对齐，顶边低于说明文字第一行，避免机身或投影压字
            py0 = 1345 - ph_h
            for im, px_x in ((f1, 1060), (f2, 1885)):
                drop_shadow_alpha(canvas, im, px_x, py0, blur=22, dy=20, alpha=85 if dark else 65)
                canvas.alpha_composite(im, (px_x, py0))

            out = os.path.join(ASSETS, "hero-app%s%s.webp" % ("-en" if lang == "en" else "",
                                                              "-dark" if dark else ""))
            canvas.convert("RGB").save(out, "WEBP", quality=90, method=6)
            print("saved", os.path.basename(out))


def main():
    make_icons()
    make_feature_cutouts()
    patch_windows_tab_icon()
    make_hero()


if __name__ == "__main__":
    main()
