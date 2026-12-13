#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""发版后抓一次线上页面，逐个试下载链接——这才是「用户点下去能不能下」的判据。

为什么不只靠仓库里的自检：自检查的是「文件里写的版本号对不对」，可线上还有
部署延迟、Pages 缓存、Gitee 附件被清理等情况。2026-12-13 的 404 事故就是
仓库自检没覆盖到、线上也没人点过，直到用户发现。

用法：
    python dev/verify_site_links.py                 # 查 VERSION 对应的链接
    python dev/verify_site_links.py --tag v1.4.12.0 # 查指定版本
    python dev/verify_site_links.py --no-live       # 只比对页面里的版本号，不联网

判据：
  1. 线上中英两页里出现的下载链接，目录版本与文件名版本必须都等于目标版本；
  2. 每个链接实际请求一次（HEAD，跟随跳转；不支持 HEAD 时退化为取 1 字节），
     必须拿到 2xx。
"""
import os
import re
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = "https://neurotracee.github.io/pdf-privacy-masker/"
PAGES = [BASE, BASE + "en/"]

LINK = re.compile(r"https://[^\s\"'<>()]+/releases/download/v([0-9.]+)/"
                  r"([A-Za-z0-9_.\-]+?)-([0-9]+(?:\.[0-9]+)+)(?=[.\-])[^\s\"'<>()]*")


class _HeadRedirect(urllib.request.HTTPRedirectHandler):
    """跳转后仍然用 HEAD，别把 76 MB 的安装包拉下来。"""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return urllib.request.Request(newurl, method="HEAD", headers=dict(req.headers))


def _opener(method, bypass_proxy):
    handlers = []
    if method == "HEAD":
        handlers.append(_HeadRedirect)
    if bypass_proxy:
        # 本机常年挂着本地反代加速器，走它会干扰大文件跳转（实测被对端直接断开）；
        # 直连更能代表「普通用户能不能下」。
        handlers.append(urllib.request.ProxyHandler({}))
    return urllib.request.build_opener(*handlers)


def _try(method, url, timeout, bypass_proxy, headers=None):
    """返回 (status, body, headers)；失败返回 (None, None, ("http"|"err", 详情))。"""
    hdrs = {"User-Agent": "pdfmask-linkcheck"}
    hdrs.update(headers or {})
    req = urllib.request.Request(url, method=method, headers=hdrs)
    try:
        with _opener(method, bypass_proxy).open(req, timeout=timeout) as r:
            body = r.read() if method != "HEAD" else b""
            return r.status, body, dict(r.headers)
    except urllib.error.HTTPError as e:
        return None, None, ("http", e.code)
    except Exception as e:
        return None, None, ("err", str(e)[:70])


def fetch(url, timeout=25):
    """取页面正文：先按环境代理（GitHub Pages 常需加速），再试直连。"""
    err = None
    for bypass in (False, True):
        code, body, info = _try("GET", url, timeout, bypass)
        if code is not None:
            return body.decode("utf-8", "replace")
        err = info
    raise RuntimeError("取不到页面：%s" % (err,))


def _head(url, timeout):
    last = None
    for bypass in (True, False):
        code, _body, info = _try("HEAD", url, timeout, bypass)
        if code is not None:
            return code, "%s bytes" % ((info or {}).get("Content-Length") or "?")
        last = info
    return (last[1] if last and last[0] == "http" else 0), (str(last[1]) if last else "")[:70]


def _range(url, timeout):
    """HEAD 不被支持（或被对端直接断开）时，取 1 个字节验证真实可下载。"""
    last = None
    for bypass in (True, False):
        code, _body, info = _try("GET", url, timeout, bypass, {"Range": "bytes=0-0"})
        if code is not None:
            return code, "ranged GET"
        last = info
    return (last[1] if last and last[0] == "http" else 0), (str(last[1]) if last else "")[:70]


def probe(url, timeout=30):
    """返回 (状态码, 说明)：先 HEAD，不成就退化为取 1 字节。"""
    code, note = _head(url, timeout)
    if 200 <= code < 300:
        return code, note
    code2, note2 = _range(url, timeout)
    if 200 <= code2 < 300:
        return code2, note2
    return code or code2, note if code else note2


def main():
    argv = sys.argv[1:]
    live = "--no-live" not in argv
    tag = None
    if "--tag" in argv:
        tag = argv[argv.index("--tag") + 1]
    if not tag:
        src = open(os.path.join(ROOT, "pdfmask.py"), encoding="utf-8").read()
        m = re.search(r'^VERSION\s*=\s*"([0-9.]+)"', src, re.M)
        tag = "v" + (m.group(1) if m else "")
    ver = tag.lstrip("v")
    print("目标版本：%s" % ver)

    bad, links = [], []
    for page in PAGES:
        try:
            html = fetch(page)
        except Exception as e:
            bad.append("%s 取不到（%s）" % (page, str(e)[:60]))
            continue
        found = LINK.finditer(html)
        seen_any = False
        for m in found:
            seen_any = True
            d, name, fn = m.group(1), m.group(2), m.group(3)
            if d != ver or fn != ver:
                bad.append("%s 版本不一致：目录 %s / 文件名 %s（%s）" % (page, d, fn, name))
            links.append((page, m.group(0)))
        if not seen_any:
            bad.append("%s 里没有找到任何下载链接" % page)

    uniq, seen = [], set()
    for page, url in links:
        if url not in seen:
            seen.add(url)
            uniq.append((page, url))

    print("\n页面里共 %d 个不同下载链接" % len(uniq))
    if live:
        for page, url in uniq:
            code, note = probe(url)
            mark = "✓" if 200 <= code < 300 else "✗"
            print("  %s %s  [%s] %s" % (mark, url, code, note))
            if not (200 <= code < 300):
                bad.append("%s 不可下载（HTTP %s）" % (url, code))
    else:
        for _page, url in uniq:
            print("  · %s" % url)

    print("\n" + "=" * 60)
    if bad:
        print("线上终检未通过（%d 项）：" % len(bad))
        for x in bad:
            print("  ✗ " + x)
        return 1
    print("线上终检：全部通过")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
