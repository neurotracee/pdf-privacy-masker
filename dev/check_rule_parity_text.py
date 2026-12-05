# -*- coding: utf-8 -*-
"""两端规则文本级一致性校验（不依赖 Android 单测环境）。

本地 Windows 上 `gradle test` 会因 AGP/Kotlin 的测试类路径问题起不来
（build/classes 为空，ClassNotFoundException），CI 也不跑 Android 单测。
为了不让「改了一端忘了另一端」静默发生，这里直接从源码里抽出两端的
关键词表与正则做比对：词表要求逐词相同，正则要求「归一化后同形」。

用法：
    python dev/check_rule_parity_text.py
"""

import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

PY = os.path.join(ROOT, "pdfmask.py")
KT = os.path.join(ROOT, "android", "app", "src", "main", "java",
                  "com", "neurotracee", "pdfmask", "core", "Tables.kt")


def read(p):
    return io.open(p, encoding="utf-8").read()


def py_name_false(src):
    m = re.search(r"NAME_FALSE = set\(\"\"\"(.*?)\"\"\"\.split\(\)\)", src, re.S)
    if not m:
        raise SystemExit("没找到 pdfmask.NAME_FALSE")
    words = set(m.group(1).split())
    # 1.4.10.5 起有「NAME_FALSE |= set(...)」增量段，必须一并算进来
    for mm in re.finditer(r"NAME_FALSE \|= set\(\"\"\"(.*?)\"\"\"\.split\(\)\)", src, re.S):
        words |= set(mm.group(1).split())
    return words


def py_charset(src, name):
    m = re.search(r"%s = set\(\"([^\"]*)\"\)" % name, src)
    return set(m.group(1)) if m else None


def kt_charset(src, name):
    m = re.search(r"val %s: Set<Char> = \"([^\"]*)\"\.toSet\(\)" % name, src)
    return set(m.group(1)) if m else None


def kt_name_false(src):
    m = re.search(r"val NAME_FALSE: Set<String> = setOf\((.*?)\n\)", src, re.S)
    if not m:
        raise SystemExit("没找到 Tables.NAME_FALSE")
    return set(re.findall(r'"([^"]+)"', m.group(1)))


def norm(rx):
    """把两端的正则写法归一：去空白、把 \u4e00-\u9fa5 与 \u4e00-\u9fa5 统一。"""
    rx = rx.replace(r"\s*", "").replace(" ", "")
    rx = rx.replace("（", "(").replace("）", ")").replace(r"\z", "$")
    return rx


def py_blocks(src):
    out = {}
    for name in ("RE_NAME_LABEL", "RE_NAME_LABEL_CUT", "RE_NAME_ROLE"):
        m = re.search(r"%s = re\.compile\(\s*(.*?)\n\)" % name, src, re.S)
        if not m:
            out[name] = None
            continue
        body = m.group(1)
        parts = re.findall(r'r"((?:[^"\\]|\\.)*)"', body)
        out[name] = norm("".join(parts))
    return out


def kt_blocks(src):
    out = {}
    for name in ("RE_NAME_LABEL", "RE_NAME_LABEL_CUT", "RE_NAME_ROLE"):
        m = re.search(r"val %s = Regex\(\s*\"\"\"(.*?)\"\"\"\s*\)" % name, src, re.S)
        out[name] = norm(m.group(1)) if m else None
    return out


def main():
    py, kt = read(PY), read(KT)
    bad = 0

    a, b = py_name_false(py), kt_name_false(kt)
    only_py, only_kt = sorted(a - b), sorted(b - a)
    if only_py or only_kt:
        bad += 1
        print("FAIL NAME_FALSE 不一致")
        if only_py:
            print("  仅 Python 有：", " ".join(only_py))
        if only_kt:
            print("  仅安卓有：", " ".join(only_kt))
    else:
        print("OK   NAME_FALSE 共 %d 词，两端一致" % len(a))

    # 1.4.10.5 新增的姓名形状表：任一端改了另一边没跟上，这里立刻红
    for name in ("NAME_TAIL_BAD", "NAME_TAIL_HARD", "NAME_TAIL_ROLE",
                 "SURNAME_OCR_FIX", "NAME_SINGLE_OK"):
        ca, cb = py_charset(py, name), kt_charset(kt, name)
        if ca is None or cb is None:
            bad += 1
            print("FAIL %s 有一端没找到（py=%s kt=%s）" % (name, ca is not None, cb is not None))
            continue
        only_a, only_b = sorted(ca - cb), sorted(cb - ca)
        if only_a or only_b:
            bad += 1
            print("FAIL %s 不一致：仅 Python=%s，仅安卓=%s"
                  % (name, "".join(only_a), "".join(only_b)))
        else:
            print("OK   %s 共 %d 字，两端一致" % (name, len(ca)))

    pb, kb = py_blocks(py), kt_blocks(kt)
    for name in pb:
        if pb[name] is None or kb.get(name) is None:
            bad += 1
            print("FAIL %s 有一端没找到" % name)
            continue
        if pb[name] != kb[name]:
            bad += 1
            print("FAIL %s 两端正则不同形" % name)
            print("  Python:", pb[name][:160])
            print("  安卓  :", kb[name][:160])
        else:
            print("OK   %s 两端同形" % name)

    if bad:
        print("\n结论：%d 项不一致" % bad)
        return 1
    print("\n结论：两端规则文本一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
