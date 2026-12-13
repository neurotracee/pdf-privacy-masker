# -*- coding: utf-8 -*-
"""站点版本号同步的回归。

钉的是 2026-12-13 那次事故：`stamp_assets` 只换了链接目录里的 `/v1.4.12.0/`，
资产文件名 `PDFPrivacyMasker-1.4.11.5.exe` 一直没动，成了「新目录 + 旧文件名」，
1.4.11.6 ~ 1.4.12.0 官网三个下载按钮点下去全是 404。

所以这里守三件事：
  1. 路径版本与文件名版本必须**成对**改写，一次调用就两半都变（不留中间态）；
  2. `-arm64` / `-x86_64` 这类后缀不能被当成版本号吃掉；
  3. 判据 `link_version_mismatches` 对坏样例必须报出、对好样例必须为空。
"""
import io
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stamp_assets as S  # noqa: E402

ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(("[PASS] " if cond else "[FAIL] ") + name + (("  -> " + detail) if detail else ""))


V = "1.4.12.0"

# --- 1. 成对改写 ---------------------------------------------------------
BAD = "https://gitee.com/x/y/releases/download/v1.4.12.0/PDFPrivacyMasker-1.4.11.5.exe"
new, n = S.apply_version(BAD, V)
check("坏链接一次调用就同时改掉目录与文件名",
      "v%s/PDFPrivacyMasker-%s.exe" % (V, V) in new and "1.4.11.5" not in new, new)
check("一条链接算一处改动（目录与文件名成对重写）", n == 1, str(n))

# 整页里三个资产一起改，且后缀不动
PAGE = """<a href="https://g/releases/download/v1.4.11.5/PDFPrivacyMasker-1.4.11.5.exe">w</a>
<a href="https://g/releases/download/v1.4.11.5/PDFPrivacyMasker-1.4.11.5-arm64.apk">a</a>
<a href="https://g/releases/download/v1.4.11.5/PDFPrivacyMasker-1.4.11.5-x86_64.AppImage">l</a>"""
out, _ = S.apply_version(PAGE, V)
check("三个资产的目录版本都换成 VERSION",
      out.count("/download/v%s/" % V) == 3, str(out.count("/download/v%s/" % V)))
check("文件名版本都换成 VERSION",
      out.count("PDFPrivacyMasker-%s" % V) == 3, str(out.count("PDFPrivacyMasker-%s" % V)))
check("后缀 -arm64.apk 没被吃掉", "/PDFPrivacyMasker-%s-arm64.apk" % V in out)
check("后缀 -x86_64.AppImage 没被吃掉", "/PDFPrivacyMasker-%s-x86_64.AppImage" % V in out)

# --- 2. 幂等 -------------------------------------------------------------
again, n2 = S.apply_version(out, V)
check("同步是幂等的（再跑一次不出改动）", again == out and n2 == 0, str(n2))

# --- 3. 不误伤 ?v= 内容哈希 ----------------------------------------------
HTML = '<script src="assets/site.js?v=944c992b"></script>'
same, _ = S.apply_version(HTML, V)
check("?v=<哈希> 不被当成版本号改写", same == HTML, same)

# --- 4. 结构化字段 -------------------------------------------------------
DOC = ('<!-- 页面版本：1.4.11.5 -->\n'
       '"softwareVersion": "1.4.11.5",\n'
       '"version": "1.4.10.3",\n')
out2, _ = S.apply_version(DOC, V)
check("页面注释 / softwareVersion / version 三个字段都跟上",
      "页面版本：%s" % V in out2 and '"softwareVersion": "%s"' % V in out2
      and '"version": "%s"' % V in out2, out2.replace("\n", " | "))

# --- 5. WinGet 清单（第 5 个渠道） ---------------------------------------
YML = ("PackageVersion: 1.4.11.10\n"
       "    InstallerUrl: https://github.com/x/y/releases/download/v1.4.11.10/"
       "PDFPrivacyMasker-1.4.11.10.exe\n")
yout, _ = S.apply_version(YML, V)
check("WinGet 的 PackageVersion 跟上 VERSION", ("PackageVersion: %s" % V) in yout, yout.replace("\n", " | "))
check("WinGet 的 InstallerUrl 目录与文件名成对跟上",
      "/download/v%s/PDFPrivacyMasker-%s.exe" % (V, V) in yout, yout.replace("\n", " | "))
yagain, yn = S.apply_version(yout, V)
check("WinGet 清单同步幂等", yagain == yout and yn == 0, str(yn))

# --- 6. 商店包形态 -------------------------------------------------------
check("商店包版本 1.4.12.0 → 1.4.1200.0", S.store_version("1.4.12.0") == "1.4.1200.0")
check("商店包版本 1.4.11.5 → 1.4.1105.0", S.store_version("1.4.11.5") == "1.4.1105.0")
check("商店包版本 1.4.9.2 → 1.4.902.0", S.store_version("1.4.9.2") == "1.4.902.0")
ms, _ = S.apply_version(
    "https://g/releases/download/v1.4.12.0/PDFPrivacyMasker_1.4.1105.0_x64.msix", V)
check("msix 包名按商店形态改写", "PDFPrivacyMasker_1.4.1200.0_x64.msix" in ms, ms)

# --- 7. 判据本身 ---------------------------------------------------------
with tempfile.TemporaryDirectory() as tmp:
    site = os.path.join(tmp, "site")
    os.makedirs(site)
    io.open(os.path.join(site, "index.html"), "w", encoding="utf-8").write(BAD)
    got = S.link_version_mismatches(tmp, V)
    check("判据能抓出「新目录 + 旧文件名」", len(got) == 1, str(got))

    io.open(os.path.join(site, "index.html"), "w", encoding="utf-8").write(out)
    got = S.link_version_mismatches(tmp, V)
    check("判据对修好的页面返回空", got == [], str(got))

    io.open(os.path.join(site, "index.html"), "w", encoding="utf-8").write(
        "https://g/releases/download/v1.4.11.5/PDFPrivacyMasker-1.4.12.0.exe")
    got = S.link_version_mismatches(tmp, V)
    check("判据也能抓出「旧目录 + 新文件名」", len(got) == 1, str(got))

    io.open(os.path.join(site, "index.html"), "w", encoding="utf-8").write(
        "https://g/releases/download/v1.4.11.5/PDFPrivacyMasker-1.4.11.5-arm64.apk")
    got = S.link_version_mismatches(tmp, V)
    check("判据不把 -arm64 当版本号", len(got) == 1 and "1.4.11.5" in got[0], str(got))

print("-" * 60)
print("站点版本同步自检: " + ("全部通过" if ok_all else "存在未通过项"))
sys.exit(0 if ok_all else 1)
