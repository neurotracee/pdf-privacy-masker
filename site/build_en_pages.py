#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从 limits.html / faq.html 生成静态英文详情页 en/limits.html、en/faq.html。

设计：中文页保持唯一结构来源；译文集中在 en_texts.py。生成器只换文本/属性/链接，
不重写 HTML 结构，所以以后中文页加一段问答，英文页会跟着多出一段（未译的会在
--check 里报出来），不会像以前那样悄悄漏掉。

用法：
    python build_en_pages.py           # 生成两页
    python build_en_pages.py --check   # 检查英文页是否过期 + 是否有中文残留
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from html.parser import HTMLParser

from page_dates import date_for
from en_texts import META, FAQ_LD, LIMITS_FAQ, TEXTS

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://neurotracee.github.io/pdf-privacy-masker/"
PAGES = ("limits.html", "faq.html")

# 这些中文是数据示例（姓名打码演示），不是界面语言，按既定约定保留
KEEP = {"张伟", "张██", "欧阳志强", "欧阳██", "张伟 → 张██",
        "冀C·7D362", "苏A·D2F83"}
TEXTS = dict(TEXTS)
TEXTS["EN"] = "中文"

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
TRANS_ATTRS = {"data-label", "alt", "title", "placeholder", "aria-label"}


def read(p):
    return io.open(p, encoding="utf-8").read()


def write(p, s):
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def en_jsonld(page: str) -> str:
    """按中文页的结构生成英文结构化数据，与可见正文一致。"""
    title = META[page]["title"]
    desc = META[page]["desc"]
    if page == "limits.html":
        graph = [{
            "@type": "Article",
            "headline": title,
            "description": desc,
            "inLanguage": "en",
            "datePublished": "2026-11-28",
            "dateModified": date_for("en/limits.html"),
            "author": {"@type": "Person", "name": "neurotracee", "url": "https://github.com/neurotracee"},
            "publisher": {"@type": "Organization", "name": "PDF Privacy Masker", "url": BASE + "en/"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + "en/limits.html"},
            "about": {"@type": "SoftwareApplication", "name": "PDF Privacy Masker", "url": BASE + "en/"},
        }, {
            "@type": "FAQPage",
            "inLanguage": "en",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in LIMITS_FAQ
            ],
        }]
    else:
        graph = [{
            "@type": "FAQPage",
            "inLanguage": "en",
            "dateModified": date_for("en/faq.html"),
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in FAQ_LD
            ],
        }]
    label = "Detection rules and known limits" if page == "limits.html" else "FAQ"
    graph.append({
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "PDF Privacy Masker", "item": BASE + "en/"},
            {"@type": "ListItem", "position": 2, "name": label, "item": BASE + "en/" + page},
        ],
    })
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=2)


def rewrite_head(head: str, page: str) -> str:
    meta = META[page]
    title, desc, og = meta["title"], meta["desc"], meta["og_desc"]
    zh_url, en_url = BASE + page, BASE + "en/" + page

    def sub(pattern, repl, text):
        new, n = re.subn(pattern, lambda _m: repl, text, count=1)
        return new if n else text

    head = head.replace('<html lang="zh-CN">', '<html lang="en">', 1)
    head = sub(r"<title>[\s\S]*?</title>", "<title>%s</title>" % title, head)
    head = sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % esc(desc), head)
    head = sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s">' % esc(title), head)
    head = sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % esc(og), head)
    head = sub(r'<meta name="twitter:title" content="[^"]*">',
               '<meta name="twitter:title" content="%s">' % esc(title), head)
    head = sub(r'<meta name="twitter:description" content="[^"]*">',
               '<meta name="twitter:description" content="%s">' % esc(og), head)
    head = sub(r'<meta property="og:site_name" content="[^"]*">',
               '<meta property="og:site_name" content="PDF Privacy Masker">', head)
    head = sub(r'<link rel="canonical" href="[^"]*">',
               '<link rel="canonical" href="%s">' % en_url, head)
    head = sub(r'<meta property="og:url" content="[^"]*">',
               '<meta property="og:url" content="%s">' % en_url, head)
    head = sub(r'<meta property="og:locale" content="[^"]*">',
               '<meta property="og:locale" content="en_US">', head)
    head = sub(r'<meta property="og:locale:alternate" content="[^"]*">',
               '<meta property="og:locale:alternate" content="zh_CN">', head)
    head = sub(r'<meta property="og:image" content="[^"]*">',
               '<meta property="og:image" content="%sassets/og-cover-en.png">' % BASE, head)
    head = sub(r'<meta name="twitter:image" content="[^"]*">',
               '<meta name="twitter:image" content="%sassets/og-cover-en.png">' % BASE, head)

    alts = (
        '<link rel="alternate" hreflang="zh-CN" href="%s">\n'
        '<link rel="alternate" hreflang="en" href="%s">\n'
        '<link rel="alternate" hreflang="x-default" href="%s">'
    ) % (zh_url, en_url, zh_url)
    head = re.sub(r'<link rel="alternate" hreflang="zh-CN"[\s\S]*?hreflang="x-default"[^>]*>',
                  lambda _m: alts, head, count=1)

    # 结构化数据整体替换（中文页可能有一块或两块）
    head = re.sub(r'\n?<script type="application/ld\+json">[\s\S]*?</script>\n?', '\n', head)
    block = '<script type="application/ld+json">\n%s\n</script>\n' % en_jsonld(page)
    head = head.replace('</head>', block + '</head>', 1)
    return head


class Translator(HTMLParser):
    """逐元素输出：文本查词典；属性与站内链接换英文/英文页地址。"""

    def __init__(self, missing):
        HTMLParser.__init__(self, convert_charrefs=False)
        self.out = []
        self.missing = missing

    def _text(self, s):
        t = s.strip()
        if not t:
            return s
        if t in TEXTS:
            return s.replace(t, TEXTS[t])
        if not re.search(r"[\u4e00-\u9fff]", t) or t in KEEP:
            return s
        self.missing.add(t)
        return s

    def _attrs(self, raw, attrs):
        d = dict(attrs)
        for key in TRANS_ATTRS:
            val = d.get(key)
            if not val:
                continue
            new = self._text(val)
            if new != val:
                raw = raw.replace('"%s"' % val, '"%s"' % esc(new.strip()), 1)
        # 站内链接指向对应的英文页；首页跳英文首页；语言按钮跳回中文页
        # 通用规则：/pdf-privacy-masker/xxx 一律加 en/ 前缀，但已带 en/ 的和 assets/ 资源除外。
        # 这样以后中文页里新增任何站内链接（如三个长尾问答页），英文页都会自动指向对应英文版，
        # 不会出现「英文页链到纯中文页」的情况。
        raw = re.sub(r'href="/pdf-privacy-masker/(?!en/|assets/)',
                     'href="/pdf-privacy-masker/en/', raw)
        return raw

    def handle_starttag(self, tag, attrs):
        self.out.append(self._attrs(self.get_starttag_text() or "", attrs))

    def handle_startendtag(self, tag, attrs):
        self.out.append(self._attrs(self.get_starttag_text() or "", attrs))

    def handle_endtag(self, tag):
        self.out.append("</%s>" % tag)

    def handle_data(self, data):
        self.out.append(self._text(data))

    def handle_entityref(self, name):
        self.out.append("&%s;" % name)

    def handle_charref(self, name):
        self.out.append("&#%s;" % name)

    def handle_comment(self, data):
        self.out.append("<!--%s-->" % data)

    def handle_decl(self, decl):
        self.out.append("<!%s>" % decl)


def build_page(page: str, missing: set) -> str:
    html = read(os.path.join(ROOT, page))
    i = html.index("</head>") + len("</head>")
    head, body = html[:i], html[i:]
    head = rewrite_head(head, page)
    p = Translator(missing)
    p.feed(body)
    p.close()
    out = head + "".join(p.out)
    # 语言按钮：英文页上指回中文原页，文字显示“中文”
    out = re.sub(r'<a class="lang" data-lang-switch[^>]*>中文</a>',
                 '<a class="lang" data-lang-switch href="%s" title="Chinese version">中文</a>' % (BASE + page),
                 out)
    # 页脚的绝对地址也指向英文首页
    out = out.replace('href="%s"' % BASE, 'href="%sen/"' % BASE)
    out = out.replace('href="%s#download"' % BASE, 'href="%sen/#download"' % BASE)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="生成英文详情页 en/limits.html 与 en/faq.html")
    ap.add_argument("--check", action="store_true", help="检查英文页是否过期、是否有未译中文")
    args = ap.parse_args()
    missing = set()
    bad = False
    for page in PAGES:
        text = build_page(page, missing)
        out = os.path.join(ROOT, "en", page)
        if args.check:
            old = read(out) if os.path.exists(out) else ""
            if old != text:
                print("site/en/%s 已过期，请运行：python site/build_en_pages.py" % page)
                bad = True
        else:
            write(out, text)
            print("已生成 site/en/%s（%d 字节）" % (page, len(text)))
    if missing:
        for s in sorted(missing):
            print("未译中文：%s" % s[:90])
        bad = True
    if bad:
        return 1
    if args.check:
        print("site/en/limits.html 与 site/en/faq.html 均与中文源同步，无中文残留")
    return 0


if __name__ == "__main__":
    sys.exit(main())
