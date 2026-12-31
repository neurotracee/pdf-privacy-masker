#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 index.html（中文主站）生成一份静态英文版 en/index.html。

为什么要这一步：
    原来语言切换是「同一个 URL 用 JS 换文字」，英文正文只存在于 <script> 里的字典中，
    爬虫（必应、百度、字节）拿到的是中文，英文页等于不存在。
    现在中英各占一个 URL：/（中文）与 /en/（英文），互为 hreflang alternate，
    英文正文直接写进 HTML，无脚本也能读。

做法：
    1. 从 assets/site.js 里取出 I18N 的 en 字典（唯一的内容来源，避免中英两套文案分叉；
       字典随脚本外链后已不在 index.html 里）；
    2. 把每个带 data-i18n 的元素的内部内容替换成对应英文；
    3. 头部标题 / description / og / twitter / canonical / hreflang 换成英文版；
    4. 相对资源路径 assets/ 改为 ../assets/（英文页在子目录里）；
       界面截图与示例文档换成 -en 版本（中文界面的图不能出现在英文页），alt 也换成英文。

用法：
    python build_en.py           # 重新生成 site/en/index.html
    python build_en.py --check   # 只检查是否已过期（可放进 CI，过期返回码 1）
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import hashlib
import sys
from html.parser import HTMLParser

from page_dates import app_version, date_for

ROOT = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(ROOT, "index.html")
SITE_JS = os.path.join(ROOT, "assets", "site.js")  # I18N 字典随脚本外链后的位置
OUT_DIR = os.path.join(ROOT, "en")
OUT = os.path.join(OUT_DIR, "index.html")

BASE = "https://neurotracee.github.io/pdf-privacy-masker/"

# 英文版头部文案（标题与描述同时用于 <title>、og、twitter）
EN_TITLE = "PDF Privacy Masker — offline PDF redaction, nothing uploaded"
EN_DESC = ("Redact PDFs offline: phone numbers, ID numbers, bank cards, emails, addresses and names "
           "detected, covered with irreversible mosaic, text layer erased. Windows, Android, Linux and "
           "macOS, open source AGPL-3.0.")
EN_OG_DESC = ("Drag a PDF in: sensitive fields are detected, covered with irreversible mosaic and the "
              "text layer erased. Everything runs on your own machine — the file never leaves it.")
EN_IMG_ALT = ("PDF Privacy Masker: detected sensitive items listed on the left, the redacted PDF preview "
              "on the right")

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}

# 页面里的界面截图与示例文档都带中文，英文页必须换成英文那一套
ASSET_EN = {
    "assets/hero-app.webp": "assets/hero-app-en.webp",
    "assets/platform-windows.webp": "assets/platform-windows-en.webp",
    "assets/platform-android.webp": "assets/platform-android-en.webp",
    "assets/feature-home.webp": "assets/feature-home-en.webp",
    "assets/feature-mask.webp": "assets/feature-mask-en.webp",
    "assets/feature-export.webp": "assets/feature-export-en.webp",
    "assets/feature-effect.webp": "assets/feature-effect-en.webp",
    "assets/wipe-before.jpg": "assets/wipe-before-en.jpg",
    "assets/wipe-after.jpg": "assets/wipe-after-en.jpg",
    "assets/demo-doc.png": "assets/demo-doc-en.png",
    "assets/og-cover.png": "assets/og-cover-en.png",
}

EN_FEATURES = [
    "Offline processing, no file upload",
    "Detects phone numbers, ID numbers, bank cards, emails, landlines, addresses, "
    "dates of birth, gender/age and names",
    "Irreversible mosaic with the text layer erased",
    "Local OCR for scanned and photographed pages",
    "Manual box redaction with per-item review",
]


def read(path):
    return io.open(path, encoding="utf-8").read()


def write(path, text):
    if not os.path.isdir(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)


def load_en_dict() -> dict:
    """从 assets/site.js 里的 I18N 对象取出 en 部分。

    字典随脚本外链（Bing 要求 HTML 瘦身），不再内嵌在 index.html。
    对象本身是 JS 字面量，补上键名引号即可当 JSON 读。
    """
    js = read(SITE_JS)
    m = re.search(r"const I18N = \{([\s\S]*?)\n\};", js)
    if not m:
        raise SystemExit("找不到 I18N 字典，assets/site.js 结构可能变了")
    body = m.group(1)
    body = re.sub(r"(?m)^  (zh|en): \{", r'"\1": {', body)  # zh:/en: 加引号
    body = re.sub(r",\s*$", "", body.strip())               # 去掉结尾多余逗号
    try:
        table = json.loads("{" + body + "}")
    except ValueError as exc:  # 字典里有语法错误时，报出位置方便排查
        raise SystemExit("I18N 字典不是合法 JSON：%s" % exc)
    return table["en"]


def rewrite_head(html: str) -> str:
    """头部：语言、标题、描述、og/twitter、canonical、hreflang。"""
    head_end = html.index("</head>")
    head, rest = html[:head_end], html[head_end:]

    head = head.replace('<html lang="zh-CN">', '<html lang="en">', 1)

    def sub(pattern, repl, text):
        new, n = re.subn(pattern, lambda _m: repl, text, count=1)
        return new if n else text

    head = sub(r"<title>[\s\S]*?</title>", "<title>%s</title>" % EN_TITLE, head)
    head = sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % EN_DESC, head)
    head = sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s">' % EN_TITLE, head)
    head = sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % EN_OG_DESC, head)
    head = sub(r'<meta property="og:url" content="[^"]*">',
               '<meta property="og:url" content="%sen/">' % BASE, head)
    head = sub(r'<meta property="og:locale" content="[^"]*">',
               '<meta property="og:locale" content="en_US">', head)
    head = sub(r'<meta property="og:locale:alternate" content="[^"]*">',
               '<meta property="og:locale:alternate" content="zh_CN">', head)
    head = sub(r'<meta property="og:image" content="[^"]*">',
               '<meta property="og:image" content="%sassets/og-cover-en.png">' % BASE, head)
    head = sub(r'<meta name="twitter:image" content="[^"]*">',
               '<meta name="twitter:image" content="%sassets/og-cover-en.png">' % BASE, head)
    head = sub(r'<meta property="og:image:alt" content="[^"]*">',
               '<meta property="og:image:alt" content="%s">' % EN_IMG_ALT, head)
    head = sub(r'<meta name="twitter:title" content="[^"]*">',
               '<meta name="twitter:title" content="%s">' % EN_TITLE, head)
    head = sub(r'<meta name="twitter:description" content="[^"]*">',
               '<meta name="twitter:description" content="%s">' % EN_OG_DESC, head)
    head = sub(r'<link rel="canonical" href="[^"]*">',
               '<link rel="canonical" href="%sen/">' % BASE, head)

    # hreflang 一组三条，中英页指向同一对地址
    alts = (
        '<link rel="alternate" hreflang="zh-CN" href="%(b)s">\n'
        '<link rel="alternate" hreflang="en" href="%(b)sen/">\n'
        '<link rel="alternate" hreflang="x-default" href="%(b)s">'
    ) % {"b": BASE}
    head = re.sub(r'<link rel="alternate" hreflang="zh-CN"[\s\S]*?hreflang="x-default"[^>]*>',
                  lambda _m: alts, head, count=1)
    return head + rest


def strip_tags(text: str) -> str:
    text = re.sub(r"<br\s*/?>", " ", text)
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", text).strip()


def english_jsonld(table: dict) -> list:
    """英文页结构化数据：从同一份 en 字典生成，保证与实际可见文案一致。"""
    app = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "PDF Privacy Masker",
        "alternateName": "PDF 隐私打码工具",
        "url": BASE + "en/",
        "description": strip_tags(EN_DESC),
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Windows, Android, Linux, macOS",
        "softwareVersion": app_version(),
        "dateModified": date_for("en/index.html"),
        "downloadUrl": "https://gitee.com/bio234/pdf-privacy-masker/releases/latest",
        "installUrl": "https://gitee.com/bio234/pdf-privacy-masker/releases/latest",
        "screenshot": BASE + "og-cover.png",
        "inLanguage": "en",
        "isAccessibleForFree": True,
        "license": "https://www.gnu.org/licenses/agpl-3.0.html",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CNY"},
        "author": {"@type": "Person", "name": "neurotracee", "url": "https://github.com/neurotracee"},
        "publisher": {"@type": "Person", "name": "neurotracee"},
        "featureList": EN_FEATURES,
        "sameAs": ["https://github.com/neurotracee/pdf-privacy-masker",
                   "https://gitee.com/bio234/pdf-privacy-masker"],
    }
    items = []
    for i in range(1, 12):
        q, a = table.get("faq.q%d" % i), table.get("faq.a%d" % i)
        if not q or not a:
            continue
        items.append({
            "@type": "Question",
            "name": strip_tags(q),
            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)},
        })
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}
    return [json.dumps(app, ensure_ascii=False, indent=2),
            json.dumps(faq, ensure_ascii=False, indent=2)]


def rewrite_jsonld(html: str, table: dict) -> str:
    blocks = ["<script type=\"application/ld+json\">\n%s\n</script>" % t
              for t in english_jsonld(table)]
    it = iter(blocks)
    return re.sub(r'<script type="application/ld\+json">[\s\S]*?</script>',
                  lambda _m: next(it), html)


class Translator(HTMLParser):
    """边解析边输出：data-i18n 元素换成英文，assets/ 换 ../assets/。"""

    def __init__(self, table: dict):
        HTMLParser.__init__(self, convert_charrefs=False)
        self.table = table
        self.out = []
        self.skip_tag = None   # 正在被替换内容的元素名
        self.depth = 0         # 同名标签的嵌套层数

    # ---- 输出小工具 ----
    def _fix(self, raw: str, attrs=None) -> str:
        for zh, en in ASSET_EN.items():
            # 兼容 src/data-light 尾部的 ?v=<内容哈希>，不能要求 .webp 后紧跟右引号；
            # 映射到 -en 文件时按目标文件本身算内容哈希（与 stamp_assets 的 sha1[:8] 一致）
            target = en.replace("assets/", "../assets/", 1)
            local_en = os.path.join(os.path.dirname(os.path.abspath(__file__)), en)
            ver = ("?v=" + hashlib.sha1(open(local_en, "rb").read()).hexdigest()[:8]
                   if os.path.isfile(local_en) else None)
            def _sub_en(m, _t=target, _v=ver):
                if _v is not None:
                    return m.group(1) + _t + _v + m.group(3)
                return m.group(1) + _t + (m.group(2) or "") + m.group(3)
            raw = re.sub(r'(["\'])' + re.escape(zh) + r'(\?[^"\']*)?(["\'])', _sub_en, raw)
        raw = re.sub(r'(src|href|data-light)="assets/', r'\1="../assets/', raw)
        # 详情页入口按语言分流：英文页只能链到英文详情页
        for page in ("limits.html", "faq.html", "redact-text-layer.html",
                     "offline.html", "id-card.html"):
            raw = raw.replace('"/pdf-privacy-masker/%s"' % page,
                              '"/pdf-privacy-masker/en/%s"' % page)
        # 图片 alt 跟着语言走
        key = dict(attrs or []).get("data-i18n-alt")
        if key and self.table.get(key) is not None:
            # 负向断言：别把 data-i18n-alt="..." 里的 alt 当成图片的 alt 属性
            raw = re.sub(r'(?<![-\w])alt="[^"]*"', 'alt="%s"' % self.table[key].replace('"', "&quot;"), raw, count=1)
        return raw

    def handle_starttag(self, tag, attrs):
        raw = self.get_starttag_text() or ""
        if self.skip_tag:
            if tag == self.skip_tag:
                self.depth += 1
            return
        self.out.append(self._fix(raw, attrs))
        if tag in VOID:
            return
        key = dict(attrs).get("data-i18n")
        if key and self.table.get(key) is not None:
            self.out.append(self.table[key])
            self.skip_tag, self.depth = tag, 0

    def handle_startendtag(self, tag, attrs):
        raw = self.get_starttag_text() or ""
        if not self.skip_tag:
            self.out.append(self._fix(raw, attrs))

    def handle_endtag(self, tag):
        if self.skip_tag:
            if tag == self.skip_tag:
                if self.depth == 0:
                    self.out.append("</%s>" % tag)
                    self.skip_tag = None
                else:
                    self.depth -= 1
            return
        if tag in VOID:
            return
        self.out.append("</%s>" % tag)

    def handle_data(self, data):
        if not self.skip_tag:
            self.out.append(data)

    def handle_entityref(self, name):
        if not self.skip_tag:
            self.out.append("&%s;" % name)

    def handle_charref(self, name):
        if not self.skip_tag:
            self.out.append("&#%s;" % name)

    def handle_comment(self, data):
        if not self.skip_tag:
            self.out.append("<!--%s-->" % data)

    def handle_decl(self, decl):
        if not self.skip_tag:
            self.out.append("<!%s>" % decl)


def build() -> str:
    html = read(INDEX)
    table = load_en_dict()
    html = rewrite_head(html)
    html = rewrite_jsonld(html, table)
    p = Translator(table)
    p.feed(html)
    p.close()
    return "".join(p.out)


def main() -> int:
    ap = argparse.ArgumentParser(description="生成静态英文页 site/en/index.html")
    ap.add_argument("--check", action="store_true", help="只检查英文页是否已过期")
    args = ap.parse_args()

    text = build()
    if args.check:
        old = read(OUT) if os.path.exists(OUT) else ""
        if old != text:
            print("site/en/index.html 已过期，请运行：python site/build_en.py")
            return 1
        print("site/en/index.html 与 index.html 同步（%d 字节）" % len(text))
        return 0

    write(OUT, text)
    print("已生成 %s（%d 字节）" % (os.path.relpath(OUT, ROOT), len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
