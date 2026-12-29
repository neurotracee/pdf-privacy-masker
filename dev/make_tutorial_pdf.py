# -*- coding: utf-8 -*-
"""生成内置的两页新手教程示例 PDF（全部为程序虚构的数据，不含任何真实个人信息）。

输出：assets/tutorial_sample.pdf
桌面三平台（exe / AppImage / macOS）通过 PyInstaller spec 打进 assets/，
安卓端通过 app build.gradle 的 assets.srcDir(../assets) 自动打进 APK。
"""
import os
import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "tutorial_sample.pdf")

F = "china-s"
FB = "china-ss"


def id18(body17):
    w = (7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
    m = "10X98765432"
    return body17 + m[sum(int(body17[i]) * w[i] for i in range(17)) % 11]


def luhn(body):
    tot, alt = 0, True
    for ch in reversed(body):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        tot += d
        alt = not alt
    return body + str((10 - tot % 10) % 10)


ID_A = id18("11010519950312421")
ID_B = id18("31010419891208665")
BANK_A = luhn("622848040256489001")
BANK_B = luhn("621226100102398765")
PHONE_A = "13911223344"
PHONE_B = "13744556677"
TEL_A = "010-87654321"
MAIL_A = "zhangwei.tut@example.com"
MAIL_B = "lifang.tut@example.com"
ADDR_A = "北京市朝阳区望京示例街道88号示例家园2号楼301室"
ADDR_B = "上海市浦东新区世纪大道示例路199号星河大厦8层"


def fit(text, maxw, size=10.5, font=F):
    while size > 7:
        if pymupdf.get_text_length(text, fontname=font, fontsize=size) <= maxw:
            return size
        size -= 0.5
    return size


def header(page, title, sub):
    page.draw_rect(pymupdf.Rect(36, 30, 559, 108), color=(0.78, 0.84, 0.95), fill=(0.95, 0.97, 1.0), width=1)
    page.insert_text((52, 60), title, fontname=FB, fontsize=18, color=(0.1, 0.25, 0.55))
    page.insert_text((52, 84), "【虚构数据】本页所有姓名、号码、地址均由程序随机生成，仅用于新手教程练习。", fontname=F, fontsize=9.5, color=(0.75, 0.2, 0.15))
    page.insert_text((52, 100), sub, fontname=F, fontsize=9, color=(0.35, 0.4, 0.48))


def table(page, rows, top):
    rh = 34
    x0, x1, x2 = 40, 135, 330
    RIGHT = 555
    for i, (k1, v1, k2, v2) in enumerate(rows):
        yy = top + i * rh
        page.draw_rect(pymupdf.Rect(x0, yy, RIGHT, yy + rh), color=(0.7, 0.72, 0.76), width=0.7)
        page.draw_line(pymupdf.Point(x1, yy), pymupdf.Point(x1, yy + rh), color=(0.7, 0.72, 0.76), width=0.7)
        page.insert_text((x0 + 8, yy + 22), k1, fontname=F, fontsize=10, color=(0.25, 0.25, 0.25))
        if k2:
            page.draw_line(pymupdf.Point(x2, yy), pymupdf.Point(x2, yy + rh), color=(0.7, 0.72, 0.76), width=0.7)
            page.insert_text((x1 + 8, yy + 22), v1, fontname=F, fontsize=fit(v1, x2 - x1 - 14))
            page.insert_text((x2 + 8, yy + 22), k2, fontname=F, fontsize=10, color=(0.25, 0.25, 0.25))
            page.insert_text((x2 + 8, yy + 30 + 0), "", fontname=F, fontsize=6)
            page.insert_text((x2 + 84, yy + 22), v2, fontname=F, fontsize=fit(v2, RIGHT - (x2 + 84) - 8))
        else:
            page.insert_text((x1 + 8, yy + 22), v1, fontname=F, fontsize=fit(v1, RIGHT - x1 - 14))


def main():
    doc = pymupdf.open()
    p1 = doc.new_page(width=595, height=842)
    header(p1, "第 1 页 · 入职信息登记表（教程示例）", "北京星河示例科技有限公司  ·  练习：轻点方框勾选/取消，双击方框取消打码")
    table(p1, [
        ("姓名", "张伟", "性别", "男"),
        ("出生日期", "1995年03月12日", "年龄", "31岁"),
        ("身份证号", ID_A, "手机号", PHONE_A),
        ("座机号", TEL_A, "紧急联系人", "李静"),
        ("电子邮箱", MAIL_A, "紧急电话", PHONE_B),
        ("家庭住址", ADDR_A, "", ""),
        ("银行卡号", BANK_A, "开户行", "中国工商银行"),
        ("备用邮箱", MAIL_B, "性别", "女"),
    ], 134)
    p1.insert_text((44, 446), "备注：本表为虚构表单。试着用底部「框选」在任意文字上拖一个框，再用「橡皮」擦掉一角。", fontname=F, fontsize=10, color=(0.2, 0.3, 0.45))
    p1.insert_text((44, 472), "提示：顶部「像素」胶囊可以换打码效果；底部右侧「圆点」胶囊可打开四种圆标效果条。", fontname=F, fontsize=10, color=(0.2, 0.3, 0.45))
    p1.insert_text((44, 798), "PDF 隐私打码工具 · 内置教程示例（第 1 / 2 页）", fontname=F, fontsize=9, color=(0.5, 0.5, 0.55))

    p2 = doc.new_page(width=595, height=842)
    header(p2, "第 2 页 · 服务协议片段（教程示例）", "练习：翻页、滚轮/双指缩放平移、换打码效果与全屏核对")
    lines = [
        "甲方（委托方）：王芳    联系电话：%s    备用座机：%s" % (PHONE_B, TEL_A),
        "身份证件号码：%s" % ID_B,
        "常用联系邮箱：%s    紧急联系人：张伟（%s）" % (MAIL_B, PHONE_A),
        "通讯地址：%s" % ADDR_B,
        "原居住地址：%s" % ADDR_A,
        "结算收款账户：%s（中国建设银行），开户名：李静。" % BANK_B,
        "协议签署人签名：王芳        日期：2026年06月18日",
        "复核人签名：李静            日期：2026年06月19日",
        "",
        "以下普通日期与编号不需要打码（用来对比哪些不会被自动框住）：",
        "合同签订日期：2026年06月01日，生效日期：2026年07月01日。",
        "普通通知发布于2026年05月20日上午10点，会议室位于总部3层。",
    ]
    yy = 150
    for ln in lines:
        if ln:
            p2.insert_text((42, yy), ln, fontname=F, fontsize=fit(ln, 510, 10.5))
        yy += 26 if ln else 12
    p2.insert_text((42, 798), "PDF 隐私打码工具 · 内置教程示例（第 2 / 2 页）", fontname=F, fontsize=9, color=(0.5, 0.5, 0.55))

    doc.set_metadata({"title": "新手教程示例（虚构隐私数据）", "author": "neurotracee", "subject": "tutorial sample"})
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc.save(OUT, deflate=True, garbage=4)
    doc.close()
    print("saved:", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
