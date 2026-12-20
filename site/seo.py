#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""统一维护「主站 + 国内镜像」的 SEO 元信息，避免手改多处导致 canonical 不一致。

为什么要这个脚本：站点会同时部署在 GitHub Pages（海外可达）和国内镜像（爬虫可达）
两个地址上。两边内容完全一样，如果各自写自己的 canonical，就等于让搜索引擎在
两条同内容 URL 之间二选一，权重被拆散。约定是：

    只保留 **一个** 权威地址（canonical），所有部署、sitemap、robots 都指向它。

站点是 **六页**（中英首页各一、中英详情页各两），所以切地址时必须一起改——只改首页会
让其余页的 canonical 还指着旧域名，那比不改更糟。

用法：
    python seo.py                       # 查看当前权威地址与各处是否一致
    python seo.py --base https://x/     # 切换权威地址（三页 + sitemap + robots 全改）
    python seo.py --check               # 只检查，不一致返回码 1（可放进 CI）

覆盖范围（一次改全，不再逐处手改）：
    1. 六页 HTML 里所有「旧权威地址」字样（canonical / og:url / og:image /
       twitter:image / JSON-LD 的 url、@id、item）
    2. 六页 HTML 里的根相对导航链接（href="/pdf-privacy-masker/limits.html" 这类）
    3. sitemap.xml 每条 <loc>（各页保留自己的路径，不会三条写成同一个地址）
    4. robots.txt 末尾的 Sitemap 行
"""

from __future__ import annotations

import argparse
import datetime
import io
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(ROOT, "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
ROBOTS = os.path.join(ROOT, "robots.txt")

# 站点全部页面：(文件名, 相对权威地址的路径)。第一项必须是首页（canonical 基准从这里读）。
# en/index.html 是 build_en.py 生成的静态英文页，地址为 /en/。
PAGES = [("index.html", ""), ("en/index.html", "en/"),
         ("limits.html", "limits.html"), ("faq.html", "faq.html"),
         ("en/limits.html", "en/limits.html"), ("en/faq.html", "en/faq.html"),
         ("redact-text-layer.html", "redact-text-layer.html"),
         ("offline.html", "offline.html"), ("id-card.html", "id-card.html"),
         ("auto-redact.html", "auto-redact.html"),
         ("en/redact-text-layer.html", "en/redact-text-layer.html"),
         ("en/offline.html", "en/offline.html"),
         ("en/id-card.html", "en/id-card.html"),
         ("privacy.html", "privacy.html"),
         ("en/privacy.html", "en/privacy.html")]

DEFAULT_BASE = "https://neurotracee.github.io/pdf-privacy-masker/"


def read(path):
    return io.open(path, encoding="utf-8").read()


def write(path, text):
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)


def norm(base: str) -> str:
    """权威地址统一成 `https://host/path/` 形式：带协议、以 / 结尾。"""
    base = base.strip()
    if not base.startswith(("http://", "https://")):
        base = "https://" + base
    if not base.endswith("/"):
        base += "/"
    return base


def page_url(base: str, rel: str) -> str:
    """某页在权威地址下的完整 URL。首页（rel 为空）就是 base 本身。"""
    return base + rel


def same(a: str, b: str) -> bool:
    """比较两个 URL 是否等价。不能直接用 norm()：它会给 limits.html 也补尾斜杠。"""
    return a.strip().rstrip("/") == b.strip().rstrip("/")


def current_base(html: str) -> str:
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    return norm(m.group(1)) if m else DEFAULT_BASE


def apply_base(base: str, today: str) -> list:
    """把权威地址从「当前 canonical」整体切到 base，覆盖三页 + sitemap + robots。"""
    base = norm(base)
    old = current_base(read(INDEX))
    old_path = urllib.parse.urlparse(old).path
    new_path = urllib.parse.urlparse(base).path
    changed = []

    if old == base:
        # 地址没变，只滚动 sitemap 的 lastmod（内容改动也应让引擎知道）
        sm = read(SITEMAP)
        new = re.sub(r"<lastmod>[^<]+</lastmod>", "<lastmod>%s</lastmod>" % today, sm)
        if new != sm:
            write(SITEMAP, new)
            changed.append("sitemap.xml（仅 lastmod）")
        return changed

    for page, _rel in PAGES:
        path = os.path.join(ROOT, page)
        html = read(path)
        new = html.replace(old, base)
        # 根相对导航不含域名，得单独换路径前缀
        if old_path != new_path:
            new = new.replace('"%s' % old_path, '"%s' % new_path)
        if new != html:
            write(path, new)
            changed.append(page)

    sm = read(SITEMAP)
    # old 带尾斜杠，能正确覆盖 `old + 'limits.html'`，各页路径不会被抹平
    new = sm.replace(old, base)
    new = re.sub(r"<lastmod>[^<]+</lastmod>", "<lastmod>%s</lastmod>" % today, new)
    if new != sm:
        write(SITEMAP, new)
        changed.append("sitemap.xml")

    rb = read(ROBOTS)
    new = re.sub(r"(?m)^Sitemap: .*$", "Sitemap: %ssitemap.xml" % base, rb)
    if new != rb:
        write(ROBOTS, new)
        changed.append("robots.txt")

    return changed


def check() -> int:
    base = current_base(read(INDEX))
    problems = []

    for page, rel in PAGES:
        path = os.path.join(ROOT, page)
        if not os.path.exists(path):
            problems.append("缺少页面 %s（英文页请运行 python site/build_en.py 与 build_en_pages.py）" % page)
            continue
        html = read(path)
        want = page_url(base, rel)

        m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not m:
            problems.append("%s 没有 canonical" % page)
        elif not same(m.group(1), want):
            problems.append("%s 的 canonical（%s）应为 %s" % (page, m.group(1), want))

        m = re.search(r'<meta property="og:url" content="([^"]+)"', html)
        if m and not same(m.group(1), want):
            problems.append("%s 的 og:url 与 canonical 不一致" % page)

        for prop in ("og:image", "twitter:image"):
            m = re.search(r'<meta (?:property|name)="%s" content="([^"]+)"' % prop, html)
            if m and not m.group(1).startswith(base):
                problems.append("%s 的 %s 不在权威地址下" % (page, prop))

        # 页面里不该再出现指向本站的旧地址（换域名最容易漏的就是这里）
        for m in re.finditer(r'https?://[^"\'\s<>]+', html):
            url = m.group(0)
            if "neurotracee.github.io" in url and not url.startswith(base):
                problems.append("%s 残留站内旧地址 %s" % (page, url))
                break

    sm = read(SITEMAP)
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    if not locs:
        problems.append("sitemap.xml 没有 <loc>")
    for loc in locs:
        if not norm(loc).startswith(base):
            problems.append("sitemap.xml 的 <loc> 不在权威地址下：%s" % loc)
            break

    m = re.search(r"(?m)^Sitemap: (\S+)$", read(ROBOTS))
    if not m or not same(m.group(1), base + "sitemap.xml"):
        problems.append("robots.txt 的 Sitemap 与实际不一致")

    print("权威地址（canonical）：%s" % base)
    if problems:
        for p in problems:
            print("  ✗ " + p)
        print("修法：python seo.py --base %s" % base)
        return 1
    print("  ✓ %d 页 canonical / sitemap(%d 条) / robots 全部一致" % (len(PAGES), len(locs)))
    return 0


def refresh_lastmod(today: str) -> bool:
    """已废弃：lastmod 现在由 page_dates.py 按内容指纹统一维护。

    保留这个函数只是为了向后兼容旧的调用点，实际逻辑转交给 page_dates，
    避免「两套日期规则」互相打架。返回是否真的改了 sitemap。
    """
    import page_dates
    before = read(SITEMAP)
    page_dates.update()
    return read(SITEMAP) != before


def main() -> int:
    ap = argparse.ArgumentParser(description="统一站点 canonical / sitemap / robots")
    ap.add_argument("--base", help="新的权威地址，例如 https://pdf.example.com/")
    ap.add_argument("--check", action="store_true", help="只检查一致性")
    ap.add_argument("--touch-lastmod", action="store_true",
                    help="把 sitemap 全部 lastmod 滚到今天（构建时用，日期自动写入）")
    args = ap.parse_args()

    if args.touch_lastmod:
        today = datetime.date.today().isoformat()
        if refresh_lastmod(today):
            print("sitemap.xml lastmod 已刷新为 %s" % today)
        else:
            print("lastmod 已是 %s，未改动" % today)
        return 0

    if args.base:
        today = datetime.date.today().isoformat()
        changed = apply_base(args.base, today)
        print("权威地址：%s" % norm(args.base))
        print("改动：%s" % ("、".join(changed) if changed else "无（本来就是它）"))
        return 0

    return check()


if __name__ == "__main__":
    sys.exit(main())
