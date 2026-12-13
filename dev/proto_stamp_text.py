# -*- coding: utf-8 -*-
"""需求 3 原型：能不能在 PDF 框里写上可抽取的中文占位符？

背景：占位符模式（〔人01〕〔企01〕）要求导出 PDF 后**文字可选中、可复制**，
不能用截图贴图糊过去。中文排版要解决三件事：
  1) 字体从哪来（不能依赖用户机器上装了中文 Unicode 字体）
  2) 字号/居中怎么算（要量出字宽，不能硬编码）
  3) 导出后再抽文字能不能读回来（不然「可抽取」就是空话）

本脚本只回答这三个问题，不碰业务代码。跑法：
    python dev/proto_stamp_text.py

输出四组对照实验各自的结果 + 最终判定（走 CJK 内嵌字体 / 退回 PNG 贴图）。
"""
from __future__ import annotations

import io
import os
import sys

import pymupdf


PLACEHOLDERS = ["〔人01〕", "〔企01〕", "〔证01〕", "〔址01〕"]
BOX_W = 92.0     # 框宽（pt）
BOX_H = 22.0     # 框高（pt）
FS = 10.0        # 字号


def _mk_page():
    doc = pymupdf.open()
    page = doc.new_page(width=400, height=200)
    # 中文必须指定 CJK 字体，否则 Helvetica 写不出来、search_for 也定位不到
    page.insert_text((40, 60), "Name: 刘培强 / Unit: 某某公司",
                     fontname="china-s", fontsize=11)
    return doc, page


def exp1_builtin_cjk():
    """实验 1：内置 CJK 字体（china-s / china-ss），无需外部字体文件。"""
    doc, page = _mk_page()
    x0, y0 = 60.0, 90.0
    try:
        page.insert_text(
            (x0, y0 + BOX_H * 0.72), PLACEHOLDERS[0],
            fontname="china-s", fontsize=FS, color=(0, 0, 0),
        )
    except Exception as e:
        return False, "insert_text china-s 抛错: %r" % (e,)
    txt = page.get_text()
    ok = PLACEHOLDERS[0] in txt
    return ok, ("抽取到占位符" if ok else "抽取不到（文本层没写进去）")


def exp2_cid_stsong():
    """实验 2：Adobe 标准 CID 字体 STSong-Light（不嵌字体，靠阅读器内置）。"""
    doc, page = _mk_page()
    try:
        page.insert_text(
            (60, 90 + BOX_H * 0.72), PLACEHOLDERS[1],
            fontname="china-ss", fontsize=FS,
        )
    except Exception as e:
        return False, "insert_text china-ss 抛错: %r" % (e,)
    txt = page.get_text()
    ok = PLACEHOLDERS[1] in txt
    return ok, ("抽取到" if ok else "抽取不到")


def exp3_measure_and_center():
    """实验 3：能量出字宽并居中（框内居中排版的前提）。"""
    doc, page = _mk_page()
    try:
        w = pymupdf.get_text_length(PLACEHOLDERS[0], fontname="china-s", fontsize=FS)
    except Exception:
        try:
            w = pymupdf.get_text_length(PLACEHOLDERS[0], fontsize=FS)
        except Exception as e:
            return False, "get_text_length 失败: %r" % (e,)
    fits = w <= BOX_W
    return fits, "字宽 %.2fpt / 框宽 %.1fpt → %s" % (w, BOX_W, "放得下" if fits else "放不下")


def exp4_roundtrip_bytes():
    """实验 4：存成字节再打开，文字是否还在（真实导出走的就是这条路）。"""
    doc, page = _mk_page()
    page.insert_text((60, 100), PLACEHOLDERS[2], fontname="china-s", fontsize=FS)
    data = doc.tobytes()
    doc2 = pymupdf.open("pdf", data)
    txt = doc2[0].get_text()
    ok = PLACEHOLDERS[2] in txt
    return ok, ("序列化后仍可抽取（%d 字节）" % len(data) if ok else "序列化后丢失")


def exp5_redact_then_stamp():
    """实验 5：真实流程——先抹掉原文，再在同一位置写占位符。"""
    doc, page = _mk_page()
    # 找到「刘培强」的位置
    hits = page.search_for("刘培强")
    if not hits:
        return False, "定位不到原文"
    r = hits[0]
    page.add_redact_annot(r, fill=(1, 1, 1))
    page.apply_redactions()
    txt_after = page.get_text()
    if "刘培强" in txt_after:
        return False, "抹除失败，原文还在"
    # 在原位置写占位符（框内居中）
    try:
        w = pymupdf.get_text_length(PLACEHOLDERS[3], fontname="china-s", fontsize=FS)
    except Exception:
        w = r.width
    cx = r.x0 + (r.width - w) / 2.0
    baseline = r.y0 + (r.height + FS * 0.72) / 2.0
    try:
        page.insert_text((cx, baseline), PLACEHOLDERS[3], fontname="china-s", fontsize=FS)
    except Exception as e:
        return False, "抹除后写占位符抛错: %r" % (e,)
    txt2 = page.get_text()
    ok = PLACEHOLDERS[3] in txt2 and "刘培强" not in txt2
    return ok, ("原文已抹除 + 占位符可抽取" if ok else "结果不对: %r" % txt2[:120])


def main():
    print("PyMuPDF %s" % pymupdf.__doc__.split(":")[0])
    print("=" * 62)
    exps = [
        ("1 内置 CJK 字体 china-s", exp1_builtin_cjk),
        ("2 标准 CID 字体 china-ss", exp2_cid_stsong),
        ("3 字宽测量与居中", exp3_measure_and_center),
        ("4 序列化往返", exp4_roundtrip_bytes),
        ("5 先抹除再写占位符", exp5_redact_then_stamp),
    ]
    results = []
    for name, fn in exps:
        try:
            ok, msg = fn()
        except Exception as e:
            ok, msg = False, "未捕获异常: %r" % (e,)
        print("[%s] %-26s %s" % ("OK " if ok else "FAIL", name, msg))
        results.append((name, ok))
    print("=" * 62)
    core_ok = all(ok for n, ok in results)
    if core_ok:
        print("判定：可以走「内嵌 CJK 字体直接写占位符」路线，不需要 PNG 贴图。")
        print("下一步：把 exp5 的逻辑接进 _build_output，占位符按类型分组自增编号。")
    else:
        bad = [n for n, ok in results if not ok]
        print("判定：失败项 %s" % bad)
        print("退回方案：占位符渲染为小 PNG 贴进框内（清晰度靠 DPI），导出后不可抽取但能看到。")
    return 0 if core_ok else 1


if __name__ == "__main__":
    sys.exit(main())
