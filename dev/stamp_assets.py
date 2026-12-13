#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把「随版本走」的东西一次性同步到站点与分发文件，并给 assets 加内容哈希。

为什么需要：
  1. GitHub Pages 对静态资源有缓存（max-age ≈ 10 分钟），改了 CSS 却没换
     URL，用户浏览器会一直吃旧样式。加 ?v=<内容哈希> 后内容一变 URL 就变。
  2. 全站版本号必须只有 `pdfmask.py` 的 VERSION 一个来源。以前靠正则去猜
     「哪个数字是版本号」，结果只改到了链接路径、没改到资产文件名：
     1.4.11.6 ~ 1.4.12.0 官网三个下载按钮全是「新目录 + 旧文件名」，点下去 404。

现在的规则（结构上不允许只改一半）：
  **路径版本与资产文件名版本成对重写**——一条正则同时吃住
  `/releases/download/v<A>/<资产>-<B>`，把 A 和 B 一起写成 VERSION。
  这样就不存在「改了路径忘改文件名」的中间态。

用法：
    python dev/stamp_assets.py            # 同步 + 打哈希戳
    python dev/stamp_assets.py --check    # 只校验，不写盘（CI / 自检用）
    python dev/stamp_assets.py --report   # 同步并打印每个文件改了几处

发版顺序：stamp_assets.py → site/build_en.py → site/build_en_pages.py
          → site/page_dates.py --update
（`dev/release_gate.py` 已把这一串串好，发版直接跑它）
"""
import glob
import hashlib
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
INDEX = os.path.join(SITE, "index.html")
SCOOP = os.path.join(ROOT, "dev", "distribution", "scoop", "pdf-privacy-masker.json")
WINGET = sorted(glob.glob(os.path.join(ROOT, "dev", "distribution", "winget", "*.yaml")))

ASSETS = [
    ("assets/site.css", "site/assets/site.css"),
    ("assets/site.js", "site/assets/site.js"),
]

# 版本号至少要两段点分数字；`?v=<哈希>` 这种纯十六进制不会误伤。
_VER = r"[0-9]+\.[0-9]+(?:\.[0-9]+)*"

# 下载链接：路径版本与文件名版本必须成对出现，一起改。
_LINK = re.compile(
    r"(releases/download/v)" + _VER + r"(/[A-Za-z0-9_.\-]*?)" + _VER
    # 只吃紧跟在「资产名-」后面的那段版本，避免把 -arm64 / -x86_64 当成版本
    + r"(?=[.\-][A-Za-z])")

# 判据用：逮住 `<任意资产名>-<版本>.<ext>` 的版本段，和前面的目录版本一起比对。
_LINK_VER = re.compile(
    r"releases/download/v([0-9.]+)/[A-Za-z0-9_.\-]*?-([0-9]+(?:\.[0-9]+)+)(?=[.\-])")

_MSIX = re.compile(r"(Masker_)" + _VER + r"(_x64\.msix)")
_PAGE_VER = re.compile(r"(页面版本：)" + _VER)
_SOFT_VER = re.compile(r'("softwareVersion"\s*:\s*")' + _VER + r'(")')
_PLAIN_VER = re.compile(r'("version"\s*:\s*")' + _VER + r'(")')
_YAML_VER = re.compile(r"(?m)^(\s*PackageVersion:\s*)" + _VER)
_YA_HASH = re.compile(r"(?m)^(\s*InstallerSha256:\s*)[0-9A-Fa-f]{64}")
_V_TEXT = re.compile(r"(?<![A-Za-z0-9])v" + _VER)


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


def store_version(version):
    """产品版本 → 微软商店包版本（1.4.12.0 → 1.4.1200.0，第三段 = 修订*100+小版本）。"""
    p = [int(x) for x in version.split(".")]
    while len(p) < 4:
        p.append(0)
    return "%d.%d.%d.%d" % (p[0], p[1], p[2] * 100 + p[3], 0)


def _sub_count(pattern, text, repl):
    """按正则替换，并只统计**真的变了**的处数（幂等时返回 0）。"""
    cnt = [0]

    def _f(m):
        new = repl(m) if callable(repl) else m.expand(repl)
        if new != m.group(0):
            cnt[0] += 1
        return new

    return pattern.sub(_f, text), cnt[0]


def apply_version(text, version):
    """把一段文本里所有「随版本走」的位置写成 version。返回 (新文本, 实际改动处数)。"""
    out, n = text, 0

    # 1) 下载链接：路径版本 + 资产文件名版本，成对重写（本次事故的根治点）
    def _pair(m):
        return m.group(1) + version + m.group(2) + version
    out, k = _sub_count(_LINK, out, _pair)
    n += k

    # 2) 微软商店包名里的版本是另一种形态（1.4.1200.0），单独一遍
    sv = store_version(version)
    out, k = _sub_count(_MSIX, out, lambda m: m.group(1) + sv + m.group(2))
    n += k

    # 3) 结构化字段：页面注释、JSON-LD、scoop 清单的 version
    for pat, tmpl in ((_PAGE_VER, r"\g<1>" + version),
                      (_SOFT_VER, r"\g<1>" + version + r"\g<2>"),
                      (_PLAIN_VER, r"\g<1>" + version + r"\g<2>"),
                      (_YAML_VER, r"\g<1>" + version)):
        out, k = _sub_count(pat, out, tmpl)
        n += k

    # 4) 文案里的 v1.4.x.y（hero.meta / download.ver / compat.cap / 英文词条）
    out, k = _sub_count(_V_TEXT, out, "v" + version)
    n += k
    return out, n


def _targets():
    """需要同步版本号的文件：站点主页面 + site.js + scoop / winget 分发清单。"""
    files = [INDEX, os.path.join(SITE, "assets", "site.js")]
    for name in sorted(os.listdir(SITE)):
        p = os.path.join(SITE, name)
        if name.endswith(".html") and os.path.isfile(p) and p not in files:
            files.append(p)
    if os.path.isfile(SCOOP):
        files.append(SCOOP)
    files += WINGET
    return files


def sync_version(version, check=False, report=False):
    """把所有目标文件里的版本号统一成 version；check=True 时只比对不写盘。"""
    changed, total = [], 0
    for path in _targets():
        src = io.open(path, encoding="utf-8").read()
        new, n = apply_version(src, version)
        if new == src:
            continue
        changed.append(os.path.relpath(path, ROOT))
        total += n
        if not check:
            io.open(path, "w", encoding="utf-8", newline="\n").write(new)
    if report and changed:
        for rel in changed:
            print("  版本已同步：%s" % rel)
    return changed, total


def link_version_mismatches(root, version):
    """扫全站，找出「目录版本 / 文件名版本 / VERSION 三者不相等」的下载链接。

    这是 2026-12-13 那次 404 的直接判据，抽出来给自检与回归测试共用：
    只要某处链接写成 `/download/v1.4.12.0/PDFPrivacyMasker-1.4.11.5.exe`，
    参数里就会多一条。返回空列表表示全部一致。
    """
    import glob
    scan = []
    for pat in ("site/**/*.html", "site/**/*.js", "README.md", "llms.txt",
                "docs/before-install.md",
                "dev/distribution/scoop/pdf-privacy-masker.json",
                "dev/distribution/winget/*.yaml"):
        scan += glob.glob(os.path.join(root, pat), recursive=True)
    bad = []
    for path in scan:
        try:
            txt = io.open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        for d, fn in _LINK_VER.findall(txt):
            if d != version or fn != version:
                bad.append("%s 目录 %s / 文件名 %s" % (rel, d, fn))
    return bad


def scoop_hash(version):
    """scoop 清单的 sha256：本机有对应 exe 时才算得出，算不出就返回 None。"""
    exe = os.path.join(ROOT, "release", "v" + version, "PDFPrivacyMasker-%s.exe" % version)
    if not os.path.isfile(exe):
        return None
    h = hashlib.sha256()
    with open(exe, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sync_scoop_hash(version, check=False):
    """scoop 清单里的 hash 必须对应这一版的 exe，否则安装校验必失败。"""
    if not os.path.isfile(SCOOP):
        return []
    hv = scoop_hash(version)
    if not hv:
        return []
    src = io.open(SCOOP, encoding="utf-8").read()
    new, k = re.subn(r'("hash"\s*:\s*")[0-9a-fA-F]{64}(")', r"\g<1>" + hv + r"\g<2>", src)
    if not k or new == src:
        return []
    if not check:
        io.open(SCOOP, "w", encoding="utf-8", newline="\n").write(new)
    return ["dev/distribution/scoop/pdf-privacy-masker.json（hash）"]


def sync_winget_hashes(version, check=False):
    """WinGet 清单的 InstallerSha256 必须对应这一版的 exe，否则校验必失败。

    以前只同步 scoop，WinGet 四个清单一直停在旧版本；现在一版一更，五个渠道同源。
    """
    hv = scoop_hash(version)
    if not hv or not WINGET:
        return []
    changed = []
    for path in WINGET:
        src = io.open(path, encoding="utf-8").read()
        new, k = _YA_HASH.subn(r"\g<1>" + hv.upper(), src)
        if not k or new == src:
            continue
        changed.append(os.path.relpath(path, ROOT).replace(os.sep, "/") + "（hash）")
        if not check:
            io.open(path, "w", encoding="utf-8", newline="\n").write(new)
    return changed


def main():
    argv = sys.argv[1:]
    check = "--check" in argv
    report = "--report" in argv
    version = app_version()
    if not version:
        print("读不到 pdfmask.py 的 VERSION，停止")
        return 2

    changed, total = sync_version(version, check=check, report=report)
    changed += sync_scoop_hash(version, check=check)
    changed += sync_winget_hashes(version, check=check)

    # assets 内容哈希（只在真正写盘时更新）
    stamped = []
    if not check:
        src = io.open(INDEX, encoding="utf-8").read()
        out = src
        for ref, rel in ASSETS:
            hv = digest(os.path.join(ROOT, rel))
            new = ref + "?v=" + hv
            out = re.compile(re.escape(ref) + r"(\?v=[0-9a-zA-Z]+)?").sub(new, out)
            if new not in src:
                stamped.append(ref)
        if out != src:
            io.open(INDEX, "w", encoding="utf-8", newline="\n").write(out)

    if check:
        if changed:
            print("版本号未同步（%d 个文件需要更新）：" % len(changed))
            for rel in changed:
                print("  ✗ " + rel)
            print("跑 python dev/stamp_assets.py 修好再提交")
            return 1
        print("版本号已全部同步（%s）" % version)
        return 0

    print("stamped: " + (", ".join(stamped) if stamped else "assets 已是最新")
          + " (version %s)" % version)
    if changed:
        print("版本同步：%d 个文件、%d 处" % (len(changed), total))
        for rel in changed:
            print("  = " + rel)
    else:
        print("版本同步：没有需要改的文件")
    return 0


if __name__ == "__main__":
    sys.exit(main())
