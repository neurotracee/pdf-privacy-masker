#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给 site/index.html 的 assets/site.css、assets/site.js 加上内容哈希查询参数，
并把页面版本号统一成 pdfmask.py 里的 VERSION（单一来源，不再多处手改）。

为什么需要：GitHub Pages 对静态资源有缓存（max-age ≈ 10 分钟），
改了 CSS 但浏览器仍拿旧文件时，页面结构会看起来「没改好」。
加上 ?v=<文件内容哈希> 后，内容一变 URL 就变，浏览器必然重新下载。

版本号单一来源：html 里的 v1.4.x.y（hero.meta、JSON-LD softwareVersion、
下载链接文件名）与 site.js 里的 I18N 词条、en/index.html 的对应位置，
全部从 pdfmask.py 的 VERSION 推导。发版只改 pdfmask.py，然后跑：
    python dev/stamp_assets.py && python site/build_en.py && python site/build_en_pages.py

用法：改完 site/assets/site.css 或 site/assets/site.js 后运行一次，
再跑 python site/build_en.py 重建英文页。（selfcheck 会校验是否已同步）
"""
import hashlib
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
INDEX = os.path.join(SITE, "index.html")

ASSETS = [
    ("assets/site.css", "site/assets/site.css"),
    ("assets/site.js", "site/assets/site.js"),
]


def digest(path):
    # 按 LF 归一化后再算：仓库里存 LF，Windows 检出为 CRLF、Linux 为 LF，
    # 直接算字节哈希会让两端结果不同，CI 上的自检就会误报「哈希不一致」。
    with open(path, "rb") as f:
        return hashlib.sha1(f.read().replace(b"\r\n", b"\n")).hexdigest()[:8]


def app_version():
    """从 pdfmask.py 读 VERSION —— 全站版本号的唯一来源。"""
    src = open(os.path.join(ROOT, "pdfmask.py"), encoding="utf-8").read()
    m = re.search(r'^VERSION\s*=\s*"([0-9.]+)"', src, re.M)
    return m.group(1) if m else None


def sync_version(version):
    """把 index.html 与 site.js 里所有旧版本号统一成 version。"""
    changed = []
    # html：页面注释、JSON-LD softwareVersion、hero.meta、下载链接
    html = open(INDEX, encoding="utf-8").read()
    new = re.sub(r"页面版本：[0-9.]+", "页面版本：%s" % version, html)
    new = re.sub(r'"softwareVersion": "[0-9.]+"', '"softwareVersion": "%s"' % version, new)
    new = re.sub(r"v[0-9]+\.[0-9]+\.[0-9]+(\.[0-9]+)?", "v%s" % version, new)
    # 下载链接里的资产文件名不带 v 前缀（PDFPrivacyMasker-1.4.12.0.exe），上面的规则
    # 匹配不到，只会把路径里的 /v1.4.11.10/ 换掉，结果成了「新目录 + 旧文件名」的 404。
    # 1.4.11.6 ~ 1.4.12.0 的下载按钮就是这样断的，所以这里单独钉一遍文件名。
    new = re.sub(r"(PDFPrivacyMasker-)[0-9]+(?:\.[0-9]+)+", r"\g<1>" + version, new)
    if new != html:
        open(INDEX, "w", encoding="utf-8").write(new)
        changed.append("index.html")
    # site.js：I18N 中英词条里的 v1.4.x.y
    js_path = os.path.join(SITE, "assets", "site.js")
    js = open(js_path, encoding="utf-8").read()
    new = re.sub(r"v[0-9]+\.[0-9]+\.[0-9]+(\.[0-9]+)?", "v%s" % version, js)
    if new != js:
        open(js_path, "w", encoding="utf-8").write(new)
        changed.append("assets/site.js")
    return changed


def main():
    version = app_version()
    stamped = []
    if version:
        stamped += sync_version(version)
    src = open(INDEX, encoding="utf-8").read()
    out = src
    for ref, rel in ASSETS:
        hv = digest(os.path.join(ROOT, rel))
        new = ref + "?v=" + hv
        pattern = re.compile(re.escape(ref) + r"(\?v=[0-9a-zA-Z]+)?")
        out = pattern.sub(new, out)
        if new not in src:
            stamped.append(ref)
    if out != src:
        open(INDEX, "w", encoding="utf-8").write(out)
    print("stamped: " + (", ".join(stamped) if stamped else "already up to date")
          + (" (version %s)" % version if version else ""))


if __name__ == "__main__":
    main()
