#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""临时脚本：把 PDF 官网 SEO 重心收回主站首页。

1. 删除之前新增的 auto-redact.html 及其 sitemap / 内链 / IndexNow 入口；
2. 在首页源代码里补充不面向人眼的机器可读信息（meta keywords、SoftwareApplication 的
   alternateName / keywords），并把标题与描述自然扩展为包含语义变体；
3. 重建英文首页与页面日期，并运行仓库全部站点校验。
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
INDEX = SITE / "index.html"
SITE_JS = SITE / "assets" / "site.js"
OFFLINE = SITE / "offline.html"
SITEMAP = SITE / "sitemap.xml"
PAGE_DATES = SITE / "page-dates.json"
LLMS = SITE / "llms.txt"
SEARCH_PY = SITE / "seo.py"
DATES_PY = SITE / "page_dates.py"
INDEXNOW_PY = SITE / "indexnow.py"
AUTO_PAGE = SITE / "auto-redact.html"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        if new in text:
            return text
        raise SystemExit("找不到待替换片段：%s" % label)
    return text.replace(old, new, 1)


# ---------- 1. 删除独立长尾页与所有入口 ----------
if AUTO_PAGE.exists():
    AUTO_PAGE.unlink()

off = read(OFFLINE)
off = replace_once(
    off,
    "；如果你是在找「PDF 自动打码工具」或「PDF 敏感信息打码」，见<a href=\"/pdf-privacy-masker/auto-redact.html\">自动打码与敏感信息打码</a>",
    "",
    "offline 页面内链",
)
write(OFFLINE, off)

sm = read(SITEMAP)
sm = replace_once(
    sm,
    "  <url>\n    <loc>https://neurotracee.github.io/pdf-privacy-masker/auto-redact.html</loc>\n"
    "    <lastmod>2026-12-21</lastmod>\n    <changefreq>monthly</changefreq>\n"
    "    <priority>0.8</priority>\n  </url>\n",
    "",
    "sitemap 长尾页条目",
)
write(SITEMAP, sm)

llms = read(LLMS)
llms = replace_once(
    llms,
    "- PDF 自动打码与 PDF 敏感信息打码（也叫离线 PDF 打码、本地 PDF 打码、PDF 打码工具、PDF 打马赛克工具）："
    "https://neurotracee.github.io/pdf-privacy-masker/auto-redact.html\n",
    "",
    "llms.txt 长尾页入口",
)
write(LLMS, llms)

search_py = read(SEARCH_PY)
search_py = replace_once(search_py, '         ("auto-redact.html", "auto-redact.html"),\n', "", "seo.py 页面清单")
write(SEARCH_PY, search_py)

dates_py = read(DATES_PY)
dates_py = replace_once(dates_py, '    "auto-redact.html",\n', "", "page_dates.py 页面清单")
write(DATES_PY, dates_py)

indexnow_py = read(INDEXNOW_PY)
indexnow_py = replace_once(indexnow_py, "         BASE + 'auto-redact.html',\n", "", "indexnow.py URL 清单")
indexnow_py = indexnow_py.replace("（共 15 条）", "（共 14 条）")
write(INDEXNOW_PY, indexnow_py)

data = json.loads(read(PAGE_DATES))
data.pop("auto-redact.html", None)
write(PAGE_DATES, json.dumps(data, ensure_ascii=False, indent=2) + "\n")

# ---------- 2. 主站首页：只加机器可读信息，不改正文 ----------
idx = read(INDEX)

new_title = "PDF 隐私打码工具 — 本地离线 PDF 自动打码，不上传"
new_desc = (
    "本地离线运行的 PDF 隐私信息打码工具，也常用作 PDF 自动打码、PDF 敏感信息打码与离线 PDF 打码。"
    "手机号、身份证号、银行卡号、姓名、地址自动识别，不可还原的马赛克覆盖并抹除文字层。"
    "Windows / Android / Linux 三端，开源 AGPL-3.0。"
)
new_og_desc = (
    "把 PDF 拖进去，敏感信息用不可还原的马赛克盖掉，文字层一并抹除；"
    "本地离线的 PDF 自动打码与敏感信息打码工具，全程本机运行。"
)
new_tw_desc = (
    "手机号、身份证号、银行卡号、姓名、地址自动识别并打码（PDF 自动打码 / PDF 敏感信息打码），"
    "文字层一并抹除。Windows / Android / Linux，全程不联网。"
)
keywords = "PDF隐私打码工具,PDF自动打码工具,PDF敏感信息打码,PDF打码工具,离线PDF打码,本地PDF打码,PDF打马赛克"

idx = replace_once(idx, "<title>PDF 隐私打码工具 — 本地离线，不上传</title>",
                   "<title>%s</title>" % new_title, "首页 title")
idx = replace_once(
    idx,
    '<meta name="description" content="本地离线运行的 PDF 隐私信息打码工具。手机号、身份证号、银行卡号、姓名、地址自动识别，不可还原的马赛克覆盖并抹除文字层。Windows / Android / Linux 三端，开源 AGPL-3.0。">',
    '<meta name="description" content="%s">\n<meta name="keywords" content="%s">' % (new_desc, keywords),
    "首页 description",
)
idx = replace_once(
    idx,
    '<meta property="og:title" content="PDF 隐私打码工具 — 本地离线，不上传">',
    '<meta property="og:title" content="%s">' % new_title,
    "首页 og:title",
)
idx = replace_once(
    idx,
    '<meta property="og:description" content="把 PDF 拖进去，隐私信息用不可还原的马赛克盖掉，文字层一并抹除。全程本机运行。">',
    '<meta property="og:description" content="%s">' % new_og_desc,
    "首页 og:description",
)
idx = replace_once(
    idx,
    '<meta name="twitter:title" content="PDF 隐私打码工具 — 本地离线，不上传">',
    '<meta name="twitter:title" content="%s">' % new_title,
    "首页 twitter:title",
)
idx = replace_once(
    idx,
    '<meta name="twitter:description" content="手机号、身份证号、银行卡号、姓名、地址自动识别并打码，文字层一并抹除。Windows / Android / Linux，全程不联网。">',
    '<meta name="twitter:description" content="%s">' % new_tw_desc,
    "首页 twitter:description",
)
idx = replace_once(
    idx,
    '  "name": "PDF 隐私打码工具",\n  "alternateName": "PDF Privacy Masker",\n',
    '  "name": "PDF 隐私打码工具",\n'
    '  "alternateName": ["PDF Privacy Masker", "PDF自动打码工具", "PDF敏感信息打码", "PDF打码工具", '
    '"离线PDF打码", "本地PDF打码", "PDF打马赛克"],\n'
    '  "keywords": "%s",\n' % keywords,
    "首页 SoftwareApplication 结构化数据",
)
write(INDEX, idx)

# 语言切换脚本会把 title / description 覆写回字典值，这里同步中文与英文
js = read(SITE_JS)
zh_old_title = '"meta.title":"PDF 隐私打码工具 — 本地离线，不上传",'
zh_old_desc = (
    '"meta.desc":"本地离线运行的 PDF 隐私信息打码工具。手机号、身份证号、银行卡号、姓名、地址自动识别，'
    '不可还原的马赛克覆盖并抹除文字层。Windows / Android / Linux 三端，开源 AGPL-3.0。"'
)
js = replace_once(js, zh_old_title, '"meta.title":"%s",' % new_title, "site.js 中文 meta.title")
js = replace_once(js, zh_old_desc, '"meta.desc":"%s"' % new_desc, "site.js 中文 meta.desc")
en_old_title = '"meta.title":"PDF Privacy Masker — offline, nothing uploaded",'
en_old_desc = (
    '"meta.desc":"Offline PDF redaction: phone numbers, ID numbers, bank cards, names and addresses detected, '
    'covered with irreversible mosaic, text layer erased. Windows, Android and Linux, AGPL-3.0."'
)
en_new_title = '"meta.title":"PDF Privacy Masker — offline PDF redaction, nothing uploaded",'
en_new_desc = (
    '"meta.desc":"Redact PDFs offline: phone numbers, ID numbers, bank cards, emails, addresses and names detected, '
    'covered with irreversible mosaic, text layer erased. Windows, Android and Linux, open source AGPL-3.0."'
)
js = replace_once(js, en_old_title, en_new_title, "site.js 英文 meta.title")
js = replace_once(js, en_old_desc, en_new_desc, "site.js 英文 meta.desc")
write(SITE_JS, js)

# 资源哈希：改了 site.js 就换查询串，避免旧缓存
new_hash = hashlib.sha1(SITE_JS.read_bytes()).hexdigest()[:8]
idx = read(INDEX)
idx = re.sub(r"(assets/site\.js\?v=)[0-9a-f]{8}", r"\g<1>" + new_hash, idx)
write(INDEX, idx)

# ---------- 3. 重建英文首页、页面日期并自检 ----------
def run(*args: str) -> None:
    print("+", " ".join(args))
    subprocess.run([sys.executable, *args], cwd=str(ROOT), check=True)


run("site/build_en.py")
run("site/page_dates.py", "--update")
for check in (
    ("site/seo.py", "--check"),
    ("site/build_en.py", "--check"),
    ("site/build_en_pages.py", "--check"),
    ("site/page_dates.py", "--check"),
    ("dev/stamp_assets.py", "--check"),
    ("dev/test_site_version.py",),
):
    run(*check)

print("PATCH_OK")
