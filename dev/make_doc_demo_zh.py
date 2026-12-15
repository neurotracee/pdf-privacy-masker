# -*- coding: utf-8 -*-
"""重出中文版「打码前后」宣传素材：真实字体 + 扫描件效果。

背景（2026-12-15）：
1. 原中文对比图用 PyMuPDF 内置 china-s 字体，ASCII 数字/字母被按全角渲染，
   手机号、身份证号看起来「每个字符都带空格」，容易被误认为拉开间隔作弊；
2. 底稿参考复核包里的《P1_劳务合同.pdf》——同样是一页劳务用工合同，
   把原文中的「大同市 / 山西省」等真实地名替换成虚构的「江临省 / 汀州市」，
   其余版式（标题、甲乙方、条款、落款）保持一致。

整页仍渲染成 200dpi 扫描件（轻微倾斜 + 噪点 + 光照不均 + JPEG 压缩），
PDF 里没有文字层，再交给 pdfmask.detect(use_ocr=True) + pdfmask.redact 真跑一遍。

产物（与英文版对称）：
    docs/img/对比_打码前.png     1012×1432 页面图
    docs/img/对比_打码后.png
    docs/img/comparison.png      左右对比图
    docs/img/demo-wipe.gif       推开动图
    site/assets/demo-doc.png     = comparison.png
    site/assets/wipe-before.jpg
    site/assets/wipe-after.jpg

用法：
    python dev/make_doc_demo_zh.py
"""
import io
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)

import pdfengine  # noqa: E402
import pdfmask    # noqa: E402

FIX = os.path.join(ROOT, "dev", "fixtures")
IMG = os.path.join(ROOT, "docs", "img")
SITE = os.path.join(ROOT, "site", "assets")

SAMPLE = os.path.join(FIX, "zh_scan_sample.pdf")
MASKED = os.path.join(FIX, "zh_scan_sample_masked.pdf")
BEFORE = os.path.join(IMG, "对比_打码前.png")
AFTER = os.path.join(IMG, "对比_打码后.png")
COMPARE = os.path.join(IMG, "comparison.png")

DPI = 200
ZOOM = 1.7
GAP = 40
BG = (255, 255, 255)

FONT_REG = "C:/Windows/Fonts/msyh.ttc"
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"


def id_check(body17):
    w = (7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
    mp = "10X98765432"
    return body17 + mp[sum(int(body17[i]) * w[i] for i in range(17)) % 11]


def bank_check(body18):
    tot, alt = 0, True
    for ch in reversed(body18):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        tot += d
        alt = not alt
    return body18 + str((10 - tot % 10) % 10)


ID_NO = id_check("33010619930815001")
CARD_NO = bank_check("621700112003447789")
CARD_SPACED = " ".join([CARD_NO[:4], CARD_NO[4:8], CARD_NO[8:12], CARD_NO[12:16], CARD_NO[16:]])

TITLE = "劳务用工合同书"
META = "合同编号：LW-2026-0917"
BLOCKS = [
    "甲方（用工单位）：汀州市恒远物流有限公司",
    "统一社会信用代码：91330300MA0K7X8L3B",
    "住所：江临省汀州市青石区东湖新区永和路88号3层",
    "法定代表人：郭建军",
    "联系电话：0599-5388126",
    "乙方（劳务人员）：范晓东",
    "身份证号码：%s" % ID_NO,
    "户籍地址：江临省汀州市南溪区青石街道泉武街12排7号",
    "现居住地址：江临省汀州市青石区南环路215号金水湾小区6号楼2单元402",
    "手机号码：15535218804",
    "电子邮箱：fanxd1993@example.com",
    "开户银行：中国建设银行汀州青石支行",
    "收款卡号：%s" % CARD_SPACED,
    "第一条　本合同为固定期限劳务合同，期限自2026年3月1日起至2028年2月28日止。",
    "第二条　乙方在甲方仓储配送部从事货物分拣与装卸工作，工作地点为甲方东湖仓储中心。",
    "第三条　甲方按月向乙方支付劳务报酬，月报酬为人民币6800元，于次月15日前通过银行转账"
    "方式支付至乙方上述账户。",
    "第四条　乙方应遵守甲方依法制定的各项规章制度，服从甲方的作业安排与安全管理。",
    "第五条　本合同履行过程中发生争议，双方应协商解决；协商不成的，可向合同履行地人民法院"
    "提起诉讼。",
]
SIGN = [
    "甲方（盖章）：　　　　　　　　　　乙方（签字）：范晓东",
    "法定代表人或委托代理人：郭建军",
    "签订日期：2026年2月24日",
]
FOOT = "第 1 页　共 1 页"


def wrap_text(draw, text, font, max_w):
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur + ch, font=font) > max_w and cur:
            if ch in "，。；：、！？）」』":
                cur += ch
                lines.append(cur)
                cur = ""
                continue
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def make_scan_image():
    """按劳务合同版式排版 -> 200dpi 灰度图 -> 倾斜/噪点/光照/JPEG，模拟扫描件。"""
    W, H = round(8.27 * DPI), round(11.69 * DPI)
    img = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(img)
    f_title = ImageFont.truetype(FONT_BOLD, 44)
    f_meta = ImageFont.truetype(FONT_REG, 24)
    f_body = ImageFont.truetype(FONT_REG, 28)
    f_foot = ImageFont.truetype(FONT_REG, 22)
    margin = 118
    max_w = W - margin * 2
    y = 104
    tw = d.textlength(TITLE, font=f_title)
    d.text(((W - tw) / 2, y), TITLE, font=f_title, fill=20)
    y += 66
    d.text((margin, y), META, font=f_meta, fill=80)
    y += 46
    d.line([(margin, y), (W - margin, y)], fill=140, width=2)
    y += 34
    line_h = 45
    for text in BLOCKS:
        lines = wrap_text(d, text, f_body, max_w)
        for ln in lines:
            d.text((margin, y), ln, font=f_body, fill=28)
            y += line_h
        y += 8
    y += 30
    d.line([(margin, y), (W - margin, y)], fill=170, width=2)
    y += 36
    for text in SIGN:
        d.text((margin, y), text, font=f_body, fill=28)
        y += line_h + 10
    d.text((W / 2 - 60, H - 96), FOOT, font=f_foot, fill=110)

    # 轻微倾斜 + 噪点 + 光照不均 + JPEG 压缩
    img = img.rotate(0.35, resample=Image.BICUBIC, expand=False, fillcolor=255)
    a = np.asarray(img, dtype=np.float32)
    h, w = a.shape
    grad = 1.0 - 0.05 * np.abs(np.arange(h)[:, None] - h / 2.0) / h
    a = a * grad
    rnd = np.random.default_rng(20261215)
    a = a + rnd.normal(0, 3.0, size=a.shape)
    a = np.clip(a, 0, 255).astype(np.uint8)
    img = Image.fromarray(a, "L")
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=86)
    return buf.getvalue()


def build_sample():
    jpg = make_scan_image()
    doc = pdfengine.new_doc()
    page = doc.new_page(width=595, height=842)
    page.insert_image(page.rect, stream=jpg)
    os.makedirs(FIX, exist_ok=True)
    doc.save(SAMPLE)
    return SAMPLE


def page_png(path, out):
    doc = pdfengine.open_doc(path)
    pix = pdfengine.render_page(doc[0], zoom=ZOOM)
    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    img.save(out, "PNG", optimize=True)
    return img


def make_pair():
    build_sample()
    doc = pdfengine.open_doc(SAMPLE)
    findings = pdfmask.detect(doc, use_ocr=True)
    names = sorted({f["type"] for f in findings})
    print("  识别到 %d 处：%s" % (len(findings), ", ".join(names)))
    if not findings:
        raise SystemExit("中文样例没识别出任何内容，拒绝出图")

    doc = pdfengine.open_doc(SAMPLE)
    pdfmask.redact(doc, findings)
    doc.save(MASKED)

    before = page_png(SAMPLE, BEFORE)
    after = page_png(MASKED, AFTER)
    print("  -> docs/img/%s / %s" % (os.path.basename(BEFORE), os.path.basename(AFTER)))
    return before, after


def make_compare(before, after):
    h = min(before.height, after.height)
    cv = Image.new("RGB", (before.width + after.width + GAP, h), BG)
    cv.paste(before.crop((0, 0, before.width, h)), (0, 0))
    cv.paste(after.crop((0, 0, after.width, h)), (before.width + GAP, 0))
    cv.save(COMPARE, "PNG", optimize=True)
    print("  -> docs/img/comparison.png (%dx%d, %.0f KB)"
          % (cv.width, cv.height, os.path.getsize(COMPARE) / 1024.0))


def sync_site(before, after):
    os.makedirs(SITE, exist_ok=True)
    before.save(os.path.join(SITE, "wipe-before.jpg"), "JPEG", quality=90, optimize=True)
    after.save(os.path.join(SITE, "wipe-after.jpg"), "JPEG", quality=90, optimize=True)
    cv = Image.open(COMPARE).convert("RGB")
    cv.save(os.path.join(SITE, "demo-doc.png"), "PNG", optimize=True)
    print("  -> site/assets/wipe-before.jpg / wipe-after.jpg / demo-doc.png")


def make_gif():
    sys.path.insert(0, HERE)
    import make_demo_gif as G
    G.SRC_BEFORE, G.SRC_AFTER = BEFORE, AFTER
    G.OUT = os.path.join(IMG, "demo-wipe.gif")
    return G.main()


def main():
    before, after = make_pair()
    make_compare(before, after)
    sync_site(before, after)
    make_gif()
    return 0


if __name__ == "__main__":
    sys.exit(main())
