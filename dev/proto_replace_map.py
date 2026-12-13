# -*- coding: utf-8 -*-
"""需求 2 原型：统一替换的「映射账本」——同一原文永远同一个替换值。

需求原文的关键约束（这三条最容易做错）：
  1) 同一份文档内，同一个原文 → 同一个替换值
  2) **跨文档一致**：批量导入 5 份 PDF，`张某某` 在每份里都必须映射到同一个「甲某」
  3) 自定义优先于预设；预设按**首次出现顺序**分配甲某/乙某/丙某…

第 2 条决定了账本必须是「跨文档共享的对象」，不能每份文档各建一个——
否则第 2 份文档里 `张某某` 会重新从「甲某」开始编号，看起来一样，
但只要两份文档出现顺序不同（A 文档先甲某后乙某，B 文档只有后者），编号就会错位。

本脚本只验证算法，不碰业务代码。跑法：
    python dev/proto_replace_map.py

全绿后，18:00 把 ReplaceBook 直接搬进 pdfmask.py（改名 DocState 的协作对象），
再让 /api/replace 与批量导入共用同一个实例即可。
"""
from __future__ import annotations

import sys

# 天干 10 个，用完再从「甲某2」循环；与需求里「甲某/乙某/丙某」的写法一致
_STEMS = "甲乙丙丁戊己庚辛壬癸"
# 会被替换的类型（其余类型维持打码，需求明确「其他类型默认不替换」）
NAME_TYPES = {"name", "person"}
ORG_TYPES = {"org", "company", "unit"}


class ReplaceBook:
    """跨文档共享的替换账本。

    - ``custom``：用户自定义映射（全局），优先级最高
    - ``_book``：本账本已分配过的映射 ``{原文: 替换值}``
    - ``_per_type``：每个类型已用了几个编号 ``{类型: n}``，用于取下一个天干
    """

    def __init__(self, custom=None, preset="neutral"):
        self.custom = dict(custom or {})
        self.preset = preset
        self._book = {}
        self._per_type = {}

    # -- 查询 ---------------------------------------------------------------
    def get(self, raw, typ):
        """取替换值；返回 None 表示「这个类型不替换，继续打码」。"""
        if raw in self._book:
            return self._book[raw]
        if self.preset == "custom" and raw not in self.custom:
            return None
        if raw in self.custom:
            val = self.custom[raw]
            self._book[raw] = val
            return val
        if typ in NAME_TYPES:
            return self._assign(raw, typ, "某")
        if typ in ORG_TYPES:
            return self._assign(raw, typ, "某公司")
        return None

    def _assign(self, raw, typ, tail):
        n = self._per_type.get(typ, 0)
        self._per_type[typ] = n + 1
        if typ in ORG_TYPES:
            # 某公司、某公司2、某公司3…
            val = tail if n == 0 else "%s%d" % (tail, n + 1)
        else:
            # 甲某、乙某…癸某，第 11 个起 甲某2、乙某2…
            stem = _STEMS[n % len(_STEMS)]
            round_no = n // len(_STEMS)
            val = "%s%s" % (stem, tail) if round_no == 0 else "%s%s%d" % (stem, tail, round_no + 1)
        self._book[raw] = val
        return val

    # -- 诊断 ---------------------------------------------------------------
    def snapshot(self):
        return dict(self._book)


def _hits(*items):
    """把 (类型, 原文) 序列变成识别结果的形状。"""
    return [{"type": t, "text": x} for t, x in items]


def case1_same_doc_consistent():
    book = ReplaceBook()
    hits = _hits(*([("name", "张某某")] * 5))
    vals = [book.get(h["text"], h["type"]) for h in hits]
    ok = set(vals) == {"甲某"} and len(vals) == 5
    return ok, "5 次同名 → %s" % (sorted(set(vals)),)


def case2_cross_doc_consistent():
    """关键用例：第 2 份文档里先出现「李某某」再出现「张某某」。"""
    book = ReplaceBook()
    doc1 = _hits(("name", "张某某"))
    for h in doc1:
        book.get(h["text"], h["type"])
    doc2 = _hits(("name", "李某某"), ("name", "张某某"))
    got = {h["text"]: book.get(h["text"], h["type"]) for h in doc2}
    ok = got["张某某"] == "甲某" and got["李某某"] == "乙某"
    return ok, "第2份文档 → %s（张某某仍是甲某）" % got


def case3_first_seen_order():
    book = ReplaceBook()
    order = ["李某某", "张某某", "王某某"]
    got = [book.get(x, "name") for x in order]
    ok = got == ["甲某", "乙某", "丙某"]
    return ok, "首次出现顺序 → %s" % got


def case4_custom_wins():
    book = ReplaceBook(custom={"张某某": "赵某某"})
    v = book.get("张某某", "name")
    v2 = book.get("李某某", "name")
    ok = v == "赵某某" and v2 == "甲某"
    return ok, "自定义=%s / 预设=%s" % (v, v2)


def case5_org_and_other():
    book = ReplaceBook()
    org = book.get("某某科技有限公司", "org")
    phone = book.get("某手机号", "phone")
    ok = org == "某公司" and phone is None
    return ok, "机构=%s / 手机号=%s（None 表示继续打码）" % (org, phone)


def case6_stem_overflow():
    book = ReplaceBook()
    vals = [book.get("人%02d" % i, "name") for i in range(12)]
    ok = vals[0] == "甲某" and vals[9] == "癸某" and vals[10] == "甲某2" and len(set(vals)) == 12
    return ok, "第1/10/11个 → %s / %s / %s，共 %d 个互不重复" % (vals[0], vals[9], vals[10], len(set(vals)))


def case7_concurrent_read_idempotent():
    """同一原文反复问，返回值不能变（不能每问一次就发一个新编号）。"""
    book = ReplaceBook()
    first = book.get("张某某", "name")
    again = [book.get("张某某", "name") for _ in range(20)]
    ok = all(x == first for x in again) and len(book.snapshot()) == 1
    return ok, "重复查询 20 次仍为 %s，账本只 1 条" % first


def main():
    print("统一替换账本原型 — 7 个用例")
    print("=" * 64)
    cases = [
        ("1 同文档同名同值", case1_same_doc_consistent),
        ("2 跨文档上下文一致", case2_cross_doc_consistent),
        ("3 按首次出现顺序编号", case3_first_seen_order),
        ("4 自定义优先于预设", case4_custom_wins),
        ("5 机构替换 / 其他类型不替换", case5_org_and_other),
        ("6 天干用完循环", case6_stem_overflow),
        ("7 重复查询幂等", case7_concurrent_read_idempotent),
    ]
    results = []
    for name, fn in cases:
        try:
            ok, msg = fn()
        except Exception as e:
            ok, msg = False, "未捕获异常: %r" % (e,)
        print("[%s] %-24s %s" % ("OK " if ok else "FAIL", name, msg))
        results.append((name, ok))
    print("=" * 64)
    core_ok = all(ok for _, ok in results)
    if core_ok:
        print("判定：账本算法可搬进业务代码。")
        print("落点：pdfmask.py 顶层建一个 book 实例，DocState 持有引用；")
        print("      /api/replace 改 custom 或 preset 后**不要重建 book**（否则已分配编号丢失）。")
        print("      批量导入的每个任务共用同一个 book，即天然满足「跨文件上下文一致」。")
    else:
        print("判定：失败项 %s" % [n for n, ok in results if not ok])
    return 0 if core_ok else 1


if __name__ == "__main__":
    sys.exit(main())
