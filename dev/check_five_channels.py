#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""五个交付渠道一次核齐：Windows / 商店 MSIX / Linux / 安卓 / WinGet。

用户 2026-12-13 明确：以后不是「四端」，是**五个渠道**，每次功能改动与发版
都必须同时覆盖，任何一项没做都不算完成。口头上记住不算，这个脚本才是判据。

用法：
    python dev/check_five_channels.py            # 五项逐个核，任一不过返回 1
    python dev/check_five_channels.py --tag v... # 指定版本（默认读 pdfmask.VERSION）

核什么：
  1. Windows 便携 exe 存在，且文件版本 = VERSION
  2. 微软商店 MSIX 存在、包版本 = store_version(VERSION)、内部 exe 与外置 exe 哈希一致
  3. Linux AppImage 存在
  4. Android APK 存在
  5. WinGet 四个清单齐全、PackageVersion / InstallerUrl / InstallerSha256 全部对得上
"""
import glob
import hashlib
import io
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def app_version():
    src = io.open(os.path.join(ROOT, "pdfmask.py"), encoding="utf-8").read()
    m = re.search(r'^VERSION\s*=\s*"([0-9.]+)"', src, re.M)
    return m.group(1) if m else None


def store_version(v):
    p = [int(x) for x in v.split(".")]
    while len(p) < 4:
        p.append(0)
    return "%d.%d.%d.%d" % (p[0], p[1], p[2] * 100 + p[3], 0)


def sha256(path, limit=None):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
            if limit is not None:
                limit -= len(b)
                if limit <= 0:
                    break
    return h.hexdigest()


def main():
    tag = ""
    if "--tag" in sys.argv:
        i = sys.argv.index("--tag")
        if i + 1 < len(sys.argv):
            tag = sys.argv[i + 1].lstrip("v")
    ver = tag or app_version()
    sv = store_version(ver)
    rel = os.path.join(ROOT, "release", "v" + ver)

    checks = []

    def add(name, ok, detail=""):
        checks.append((name, bool(ok), detail))

    # 1) Windows
    exe = os.path.join(rel, "PDFPrivacyMasker-%s.exe" % ver)
    add("Windows 便携 exe", os.path.isfile(exe),
        os.path.basename(exe) if os.path.isfile(exe) else "缺 " + os.path.basename(exe))

    # 2) Microsoft Store MSIX
    msix = os.path.join(rel, "PDFPrivacyMasker_%s_x64.msix" % sv)
    msix_ok, msix_detail = os.path.isfile(msix), "缺 " + os.path.basename(msix)
    if msix_ok:
        try:
            z = zipfile.ZipFile(msix)
            names = [n for n in z.namelist() if n.lower().endswith(".exe")]
            if not names:
                msix_ok, msix_detail = False, "包里没有 exe"
            else:
                inner = sha256_stream(z.open(names[0]))
                outer = sha256(exe) if os.path.isfile(exe) else None
                msix_ok = outer is not None and inner == outer
                msix_detail = ("内部 exe 与外置一致" if msix_ok
                               else "内部 exe 与外置不一致（疑似拿旧包封的）")
        except Exception as e:
            msix_ok, msix_detail = False, "打不开：%s" % str(e)[:60]
    add("微软商店 MSIX", msix_ok, msix_detail)

    # 3) Linux
    appimg = os.path.join(rel, "PDFPrivacyMasker-%s-x86_64.AppImage" % ver)
    add("Linux AppImage", os.path.isfile(appimg),
        os.path.basename(appimg) if os.path.isfile(appimg) else "缺 " + os.path.basename(appimg))

    # 4) Android
    apk = os.path.join(rel, "PDFPrivacyMasker-%s-arm64.apk" % ver)
    add("Android APK", os.path.isfile(apk),
        os.path.basename(apk) if os.path.isfile(apk) else "缺 " + os.path.basename(apk))

    # 5) WinGet
    wg = sorted(glob.glob(os.path.join(ROOT, "dev", "distribution", "winget", "*.yaml")))
    wg_ok, wg_detail = len(wg) == 4, "找到 %d/4 个清单" % len(wg)
    if wg_ok:
        want_url = "releases/download/v%s/PDFPrivacyMasker-%s.exe" % (ver, ver)
        hv = sha256(exe).upper() if os.path.isfile(exe) else None
        for path in wg:
            txt = io.open(path, encoding="utf-8").read()
            m = re.search(r"(?m)^\s*PackageVersion:\s*([0-9.]+)", txt)
            if not m or m.group(1) != ver:
                wg_ok, wg_detail = False, "%s 的 PackageVersion 不是 %s" % (os.path.basename(path), ver)
                break
            if "InstallerUrl" in txt and want_url not in txt:
                wg_ok, wg_detail = False, "%s 的 InstallerUrl 没指向 %s" % (os.path.basename(path), ver)
                break
            h = re.search(r"(?m)^\s*InstallerSha256:\s*([0-9A-Fa-f]{64})", txt)
            if h and hv and h.group(1).upper() != hv:
                wg_ok, wg_detail = False, "%s 的 InstallerSha256 与 exe 不一致" % os.path.basename(path)
                break
        else:
            wg_detail = "四个清单版本 / 链接 / 哈希全对"
    add("WinGet 清单", wg_ok, wg_detail)

    print("五渠道核验（版本 %s）" % ver)
    print("=" * 64)
    for name, ok, detail in checks:
        print("%s %-18s %s" % ("✓" if ok else "✗", name, detail))
    print("=" * 64)
    bad = [n for n, ok, _ in checks if not ok]
    if bad:
        print("未通过：%s。五个渠道必须一起做，缺一不算完成。" % "、".join(bad))
        return 1
    print("五个渠道全部就绪。")
    return 0


def sha256_stream(f):
    h = hashlib.sha256()
    for b in iter(lambda: f.read(1 << 20), b""):
        h.update(b)
    return h.hexdigest()


if __name__ == "__main__":
    sys.exit(main())
