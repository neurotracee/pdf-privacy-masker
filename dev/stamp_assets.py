#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给 site/index.html 的 assets/site.css、assets/site.js 加上内容哈希查询参数。

为什么需要：GitHub Pages 对静态资源有缓存（max-age ≈ 10 分钟），
改了 CSS 但浏览器仍拿旧文件时，页面结构会看起来「没改好」。
加上 ?v=<文件内容哈希> 后，内容一变 URL 就变，浏览器必然重新下载。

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


def main():
    src = open(INDEX, encoding="utf-8").read()
    out = src
    stamped = []
    for ref, rel in ASSETS:
        hv = digest(os.path.join(ROOT, rel))
        new = ref + "?v=" + hv
        pattern = re.compile(re.escape(ref) + r"(\?v=[0-9a-zA-Z]+)?")
        out = pattern.sub(new, out)
        if new not in src:
            stamped.append(ref)
    if out != src:
        open(INDEX, "w", encoding="utf-8").write(out)
    print("stamped: " + (", ".join(stamped) if stamped else "already up to date"))


if __name__ == "__main__":
    main()
