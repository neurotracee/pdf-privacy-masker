#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""页面「最后实质变更日」的唯一来源：sitemap 的 lastmod 与各页 JSON-LD 的
dateModified 都从这里读，任何时候都不手填日期。

为什么不能「每次构建都写今天」
    lastmod / dateModified 是给搜索引擎判断「这页到底改没改」用的。每天刷新一遍
    日期等于告诉引擎「天天都在改」，等真正改了反而不值钱，属于自损。所以这里的
    规则是：**算内容指纹，指纹变了才把日期滚到今天，没变就保持原值。**

指纹怎么算
    取整页 HTML，扣掉三类本来就该变的字段后算 sha1：
      - "dateModified": "..."   （本脚本自己会改它，不能算进去，否则自我循环）
      - <lastmod>...</lastmod>  （同上）
      - ?v=xxxxxxxx              （资源哈希查询参数，改 CSS 不代表正文变了）
    只要可见正文、schema、导航、文案有实质增删，指纹就会变。

改完之后同步三处，保证互相一致
    1. site/page-dates.json          记录每页的指纹与日期（唯一事实来源）
    2. site/sitemap.xml              每条 <loc> 的 lastmod
    3. 各页 JSON-LD 的 dateModified
    4. 页面文件 mtime                → 部署后 HTTP Last-Modified 取同一个日期

用法
    python site/page_dates.py --update    # 本地/发版前跑：重算指纹并按需滚动日期
    python site/page_dates.py --check     # CI 跑：不一致返回 1，防止有人手改日期
    python site/page_dates.py --touch     # CI 上传前跑：把 mtime 对齐到记录的日期
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(ROOT, "page-dates.json")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
BASE = "https://neurotracee.github.io/pdf-privacy-masker/"

# 站点全部页面（相对 site/ 的路径）。新增页面必须加在这里，否则日期不会维护。
PAGES = [
    "index.html",
    "en/index.html",
    "limits.html",
    "faq.html",
    "en/limits.html",
    "en/faq.html",
    "redact-text-layer.html",
    "offline.html",
    "id-card.html",
    "auto-redact.html",
    "en/redact-text-layer.html",
    "en/offline.html",
    "en/id-card.html",
    "privacy.html",
    "en/privacy.html",
]

LASTMOD_TAG = re.compile(r"<lastmod>[^<]*</lastmod>")
ASSET_HASH = re.compile(r"\?v=[0-9a-zA-Z]{6,}")
# 三组：前缀、日期本身、后缀。替换时只动第二组。
HTML_DATE = re.compile(r'("dateModified"\s*:\s*")([0-9]{4}-[0-9]{2}-[0-9]{2})(")')


def read(path):
    return io.open(path, encoding="utf-8").read()


def write(path, text):
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)


def fingerprint(html: str) -> str:
    """正文指纹：扣掉日期与资源哈希后算 sha1，只反映「实质内容」变化。"""
    body = HTML_DATE.sub(lambda m: m.group(1) + "DATE" + m.group(3), html)
    body = LASTMOD_TAG.sub("<lastmod></lastmod>", body)
    body = ASSET_HASH.sub("?v=", body)
    return hashlib.sha1(body.encode("utf-8")).hexdigest()[:16]


def load() -> dict:
    if os.path.exists(STORE):
        try:
            return json.loads(read(STORE))
        except Exception:
            pass
    return {}


def save(data: dict) -> None:
    ordered = {k: data[k] for k in PAGES if k in data}
    write(STORE, json.dumps(ordered, ensure_ascii=False, indent=2) + "\n")


def date_for(page: str) -> str:
    """给构建器用：读 page-dates.json 里记录的日期，缺失则退化为今天。"""
    return load().get(page, {}).get("date") or datetime.date.today().isoformat()


def app_version() -> str:
    """全站版本号的唯一来源：pdfmask.py 里的 VERSION。

    首页 hero.meta、JSON-LD softwareVersion、下载链接文件名、英文页对应位置
    全部由它推导，发版只改 pdfmask.py 一处。
    """
    src = read(os.path.join(os.path.dirname(ROOT), "pdfmask.py"))
    m = re.search(r'^VERSION\s*=\s*"([0-9.]+)"', src, re.M)
    if not m:
        raise SystemExit("pdfmask.py 里找不到 VERSION，无法确定站点版本号")
    return m.group(1)


def apply_html_dates(dates: dict) -> list:
    """把 dateModified 写进各页 JSON-LD；没有该字段的页面说明漏了 schema。"""
    touched, missing = [], []
    for page, day in dates.items():
        path = os.path.join(ROOT, page)
        if not os.path.exists(path):
            missing.append(page)
            continue
        html = read(path)
        if not HTML_DATE.search(html):
            missing.append(page)
            continue
        new = HTML_DATE.sub(lambda m: m.group(1) + day + m.group(3), html)
        if new != html:
            write(path, new)
            touched.append("html:" + page)
    return touched, missing


def loc_to_page(loc: str) -> str:
    p = loc[len(BASE):] if loc.startswith(BASE) else loc
    p = p.split("#")[0].split("?")[0]
    if p == "":
        return "index.html"
    if p.endswith("/"):
        return p + "index.html"
    return p


# 一个 <url> 块：<loc> 与 <lastmod> 之间可能夹着多行 <xhtml:link hreflang>，
# 所以整块捕获，替换时只改 lastmod 的值、原样保留中间的 alternate 行。
URL_BLOCK = re.compile(
    r"(<url>\s*<loc>([^<]+)</loc>)(.*?)(<lastmod>)([^<]*)(</lastmod>)",
    re.S,
)


def apply_sitemap_dates(dates: dict) -> list:
    """按 <loc> 把 lastmod 逐条写成记录的日期（不再统一成同一个值）。"""
    sm = read(SITEMAP)
    touched = []

    def repl(m):
        page = loc_to_page(m.group(2))
        day = dates.get(page)
        if not day:
            touched.append("sitemap:未登记 " + page)
            return m.group(0)
        if m.group(5) == day:
            return m.group(0)
        return m.group(1) + m.group(3) + m.group(4) + day + m.group(6)

    new = URL_BLOCK.sub(repl, sm)
    if new != sm:
        write(SITEMAP, new)
        touched.append("sitemap.xml")
    return touched


def apply_mtime(dates: dict) -> int:
    """把文件 mtime 对齐到记录日期，让部署后的 HTTP Last-Modified 取同一个值。"""
    n = 0
    for page, day in dates.items():
        path = os.path.join(ROOT, page)
        if not os.path.exists(path):
            continue
        ts = datetime.datetime.strptime(day, "%Y-%m-%d").replace(
            hour=12, tzinfo=datetime.timezone.utc).timestamp()
        os.utime(path, (ts, ts))
        n += 1
    return n


def update() -> int:
    today = datetime.date.today().isoformat()
    data = load()
    bumped, kept = [], []
    for page in PAGES:
        path = os.path.join(ROOT, page)
        if not os.path.exists(path):
            print("  ! 缺少页面 %s" % page)
            continue
        fp = fingerprint(read(path))
        old = data.get(page)
        if old and old.get("fingerprint") == fp and old.get("date"):
            kept.append(page)
            data[page] = {"fingerprint": fp, "date": old["date"]}
        else:
            bumped.append(page)
            # 指纹变了（或首次登记）才滚到今天；否则沿用原日期。
            data[page] = {"fingerprint": fp, "date": today}

    save(data)
    dates = {k: v["date"] for k, v in data.items()}

    touched, missing = apply_html_dates(dates)
    touched += apply_sitemap_dates(dates)
    apply_mtime(dates)

    print("页面日期（%s）" % today)
    for page in PAGES:
        if page in data:
            mark = "↑" if page in bumped else "="
            print("  %s %-26s %s" % (mark, page, data[page]["date"]))
    if missing:
        print("  ! 以下页面没有 dateModified 字段：%s" % ", ".join(missing))
    print("指纹变更 %d 页，沿用 %d 页；写入 %s" % (
        len(bumped), len(kept), ", ".join(touched) if touched else "无"))
    return 1 if missing else 0


def check() -> int:
    data = load()
    problems = []
    if not data:
        print("✗ 缺少 site/page-dates.json，先跑 python site/page_dates.py --update")
        return 1

    sm = read(SITEMAP)
    # 与 apply_sitemap_dates 用同一套块级匹配：<loc> 与 <lastmod> 之间夹着 hreflang 行。
    pairs = [(m.group(2), m.group(5)) for m in URL_BLOCK.finditer(sm)]
    for loc, day in pairs:
        page = loc_to_page(loc)
        want = data.get(page, {}).get("date")
        if not want:
            problems.append("sitemap 有 <loc>%s</loc>，但 page-dates.json 未登记" % loc)
        elif day != want:
            problems.append("sitemap lastmod(%s)=%s，记录值=%s" % (page, day, want))

    for page, meta in data.items():
        path = os.path.join(ROOT, page)
        if not os.path.exists(path):
            problems.append("缺少页面 %s" % page)
            continue
        html = read(path)
        m = HTML_DATE.search(html)
        if not m:
            problems.append("%s 的 JSON-LD 没有 dateModified" % page)
        elif m.group(2) != meta["date"]:
            problems.append("%s 的 dateModified=%s，记录值=%s" % (page, m.group(2), meta["date"]))
        if fingerprint(html) != meta["fingerprint"]:
            problems.append("%s 内容已变但未重算日期（跑 --update）" % page)

    if problems:
        for p in problems:
            print("  ✗ " + p)
        return 1
    print("  ✓ %d 页 sitemap lastmod / JSON-LD dateModified / 记录值 全部一致" % len(data))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="页面最后实质变更日的唯一来源")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--update", action="store_true", help="重算指纹，按需滚动日期")
    g.add_argument("--check", action="store_true", help="只检查三处是否一致")
    g.add_argument("--touch", action="store_true", help="只对齐文件 mtime（部署前用）")
    args = ap.parse_args()

    if args.touch:
        print("mtime 已对齐 %d 个页面" % apply_mtime({k: v["date"] for k, v in load().items()}))
        return 0
    if args.check:
        return check()
    return update()


if __name__ == "__main__":
    sys.exit(main())
