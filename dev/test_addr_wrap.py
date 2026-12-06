# -*- coding: utf-8 -*-
"""住址 / 出生日期的「折行」与「门牌写法」回归。

背景（1.4.10.6）：2026-11-22 仲裁笔录第 1 页里

    申请人：张伟志，男，1983年8月10日生，住示例省示例
    市示例区示例北路429-2-4-11，公民身份证号码：……

住址被换行切成两段：前半截只有「省 + 市名」，没有区县和门牌；
后半截从行政区中段（市/区）开始。两端旧规则都要求「省+市+区+路+号」
在同一行，于是整条住址一位都没打。出生日期本身能识别，但日期被折行
拆开（「…1983年8月」+「10日生」）时同样会漏。

这里锁住三类通用行为：
  1. 前半截 + 后半截配对，两段各自按本行坐标打码；
  2. 普通正文不能因为「以行政区字开头」被当成地址续行；
  3. 日期被折行拆开时，两段都要打码。

用法：
    python dev/test_addr_wrap.py
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))

import pdfmask as m  # noqa: E402


def ent(text, y=0.0, w=12.0):
    """把一行文字假装成 OCR 的字符框序列（每个字 12pt 宽）。"""
    return [(ch, m.Rect(i * w, y, i * w + w - 1, y + 14)) for i, ch in enumerate(text)]


# (场景, 上一行, 下一行, 必须打码的片段)
WRAP_CASES = [
    # 仲裁笔录：前半截只有省市，后半截从「区」开始
    ("笔录", "城区新,男,1983年8月10日生,住示例省示例请",
     "城区示例北路429-2-4-11,公民身份证号码.",
     ["示例省示例", "城区示例北路429-2-4-11"]),
    # 合同：省 + 市名 + 道路，折行接小区
    ("合同", "甲方住河北省石家庄市长安区建设北大街",
     "88号2栋3单元502室，联系电话", ["建设北大街", "88号2栋3单元502室"]),
    # 表格：地址列窄，前半截走到路名
    ("表格", "现住址：广东省深圳市南山区科技园南路",
     "18号腾讯大厦A座", ["科技园南路", "18号腾讯大厦A座"]),
]

# 不该被当成地址的普通正文
NEG_CASES = [
    ("居住环境良好，请勿打扰", "市场监督管理局负责"),
    ("他住在北京市", "公司总部大楼三层"),
    ("本次会议纪要如下", "一、当事人权利义务"),
    ("记住这一点很重要", "第二条规定继续有效"),
]


def check_wrap():
    bad = 0
    total = 0
    for scene, a, b, must in WRAP_CASES:
        total += 1
        got = [f["text"] for f in m._addr_wrap_findings(a, ent(a), b, ent(b, 30), 0)]
        for want in must:
            if not any(want in g for g in got):
                print("FAIL [%s] 折行住址漏了「%s」：%r + %r -> %s" % (scene, want, a, b, got))
                bad += 1
        # 前半截的矩形不能把整行都框进去（OCR 行尾残字）
        for f in m._addr_wrap_findings(a, ent(a), b, ent(b, 30), 0):
            if f["text"].startswith("示例省") and f["rect"].width > 200:
                print("FAIL [%s] 地址矩形过宽（会盖住出生日期/性别）：%s" % (scene, f["rect"]))
                bad += 1
    for a, b in NEG_CASES:
        total += 1
        got = m._addr_wrap_findings(a, ent(a), b, ent(b, 30), 0)
        if got:
            print("FAIL [负例] 普通正文被当成折行住址：%r + %r -> %s"
                  % (a, b, [f["text"] for f in got]))
            bad += 1
    return bad, total


def check_birth_split():
    bad = 0
    total = 0
    lines = [
        ("申请人：张伟志，男，1983年8月", ent("申请人：张伟志，男，1983年8月")),
        ("10日生，住示例省示例", ent("10日生，住示例省示例", 30)),
    ]
    total += 1
    got = [f["text"] for f in m._scan_birth_across_lines(lines, 0)]
    for want in ("1983年8月", "10日生"):
        if want not in got:
            print("FAIL [出生折行] 漏了「%s」 -> %s" % (want, got))
            bad += 1

    # 会议时间「2026年1月」+「19日上午」不是出生日期
    total += 1
    lines2 = [
        ("会议时间：2026年1月", ent("会议时间：2026年1月")),
        ("19日上午9:00开始", ent("19日上午9:00开始", 30)),
    ]
    got2 = m._scan_birth_across_lines(lines2, 0)
    if got2:
        print("FAIL [负例] 会议日期被当成出生日期：%s" % [f["text"] for f in got2])
        bad += 1
    return bad, total


def check_single_line_addr():
    """完整的单行地址要连「429-2-4-11」这种连字符门牌一起打掉。"""
    bad = 0
    total = 0
    cases = [
        ("住示例省示例市示例区示例北路429-2-4-11", "429-2-4-11"),
        ("地址：河北省石家庄市长安区建设北大街88号", "88号"),
        ("现住址：广东省深圳市南山区科技园南路18号腾讯大厦A座", "腾讯大厦"),
    ]
    for text, want in cases:
        total += 1
        got = [f["text"] for f in m._scan_line(text, None, 0) if f["type"] == "address"]
        if not any(want in g for g in got):
            print("FAIL [单行地址] %r 漏了「%s」 -> %s" % (text, want, got))
            bad += 1
    return bad, total


def main():
    b1, t1 = check_wrap()
    b2, t2 = check_birth_split()
    b3, t3 = check_single_line_addr()
    bad, total = b1 + b2 + b3, t1 + t2 + t3
    if bad:
        print("\n结论：%d/%d 项未通过" % (bad, total))
        return 1
    print("结论：%d/%d 项全部通过" % (total, total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
