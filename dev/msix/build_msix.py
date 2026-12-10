# -*- coding: utf-8 -*-
"""把 PyInstaller 产出的单文件 exe 打成 MSIX，供微软应用商店（或本地旁加载）使用。

用法：
    python dev/msix/build_msix.py            # 只打包，产出 dist/msix/*.msix
    python dev/msix/build_msix.py --sign     # 打包 + 用自签名证书签（仅本机侧载测试用）
    python dev/msix/build_msix.py --cert     # 只生成/显示自签名证书信息

要点：
- 商店包版本第四段必须为 0、第一段不能为 0，所以产品版本 X.Y.Z.R 映射成 X.Y.(Z*100+R).0。
  例：1.4.11.5 -> 1.4.1105.0
- 上传商店不需要自己买证书：Partner Center 认证通过后由微软重签。
  自签名只用于本机侧载验证，不能用来上架。
- 单文件 exe 自带 Python 运行时与 OCR 模型，所以载荷就是这个 exe，不需要额外分发目录。
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DIST = os.path.join(ROOT, "dist")
OUT = os.path.join(DIST, "msix")

# makeappx 必须留在 SDK 原位（旁边依赖 DLL 不能拆）
SDK_BIN = r"D:\msix-tools\sdk\bin\10.0.26100.0\x64"
MAKEAPPX = os.path.join(SDK_BIN, "makeappx.exe")
SIGNTOOL = os.path.join(SDK_BIN, "signtool.exe")

EXE_SRC = os.path.join(DIST, "PDF隐私打码工具.exe")
EXE_IN_PKG = "PDF隐私打码工具.exe"
ICO = os.path.join(ROOT, "app.ico")

# 商店磁贴要求的一套尺寸（文件名 -> 像素）
TILE_ASSETS = {
    "StoreLogo.png": 50,
    "Square44x44Logo.png": 44,
    "Square71x71Logo.png": 71,
    "Square150x150Logo.png": 150,
    "Square310x310Logo.png": 310,
    "Wide310x150Logo.png": None,  # 310x150 单独处理
}


def read_version():
    src = os.path.join(ROOT, "pdfmask.py")
    with open(src, "r", encoding="utf-8") as fh:
        m = re.search(r'^VERSION\s*=\s*"([0-9.]+)"', fh.read(), re.M)
    if not m:
        raise SystemExit("pdfmask.py 里没找到 VERSION")
    return m.group(1)


def store_version(product_version):
    """产品版本 -> 商店包版本。末段归零，Z*100+R 保证单调递增。"""
    parts = [int(x) for x in product_version.split(".")]
    while len(parts) < 4:
        parts.append(0)
    major, minor, patch, rev = parts[:4]
    if not 1 <= major <= 65535:
        raise SystemExit("主版本必须在 1..65535，商店不接受 0 开头")
    build = patch * 100 + rev
    if build > 65535:
        raise SystemExit("Z*100+R 超过 65535，得手动调版本策略")
    return "%d.%d.%d.0" % (major, minor, build)


def make_assets(dst):
    os.makedirs(dst, exist_ok=True)
    src = Image.open(ICO).convert("RGBA")
    for name, size in TILE_ASSETS.items():
        if name == "Wide310x150Logo.png":
            # 宽磁贴：图标居中放右，左侧留白给文字，背景透明
            canvas = Image.new("RGBA", (310, 150), (0, 0, 0, 0))
            icon = src.resize((120, 120), Image.LANCZOS)
            canvas.paste(icon, (175, 15), icon)
            canvas.save(os.path.join(dst, name))
        else:
            src.resize((size, size), Image.LANCZOS).save(os.path.join(dst, name))
    # 列表小图标（任务栏/开始菜单）可选，一并给出 16/24/32 的缩放版本
    plogo = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    plogo.paste(src.resize((256, 256), Image.LANCZOS))
    plogo.save(os.path.join(dst, "Square44x44Logo.targetsize-256.png"))
    return sorted(os.listdir(dst))


def fill_manifest(ident, package_version, dst):
    tpl_path = os.path.join(HERE, "AppxManifest.template.xml")
    with open(tpl_path, "r", encoding="utf-8") as fh:
        tpl = fh.read()
    repl = {
        "{{IDENTITY_NAME}}": ident["name"],
        "{{PUBLISHER}}": ident["publisher"],
        "{{PACKAGE_VERSION}}": package_version,
        "{{DISPLAY_NAME}}": ident["displayName"],
        "{{PUBLISHER_DISPLAY_NAME}}": ident["publisherDisplayName"],
        "{{DESCRIPTION}}": ident["description"],
        "{{SHORT_NAME}}": ident["displayName"][:40],
        "{{MIN_VERSION}}": ident["targetMinVersion"],
        "{{MAX_VERSION_TESTED}}": ident["targetMaxVersionTested"],
        "{{LANGUAGE}}": ident["language"],
        "{{EXECUTABLE}}": EXE_IN_PKG,
    }
    for k, v in repl.items():
        tpl = tpl.replace(k, v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", tpl)
    if left:
        raise SystemExit("清单里还有未替换的占位符：%s" % left)
    out = os.path.join(dst, "AppxManifest.xml")
    with open(out, "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write(tpl)
    return out


def build(**kw):
    if not os.path.exists(EXE_SRC):
        raise SystemExit("找不到 %s，先跑打包.bat" % EXE_SRC)
    if not os.path.exists(MAKEAPPX):
        raise SystemExit("找不到 makeappx：%s" % MAKEAPPX)

    version = read_version()
    pkg_version = store_version(version)
    with open(os.path.join(HERE, "store-identity.json"), "r", encoding="utf-8") as fh:
        ident = json.load(fh)

    stage = kw.get("stage") or tempfile.mkdtemp(prefix="msix_stage_")
    if os.path.isdir(stage):
        shutil.rmtree(stage, ignore_errors=True)
    os.makedirs(stage, exist_ok=True)

    # 1) 载荷：exe 原样拷入（单文件自带运行时与模型）
    shutil.copy2(EXE_SRC, os.path.join(stage, EXE_IN_PKG))
    # 2) 说明文件（若存在）
    readme = os.path.join(ROOT, "使用说明.txt")
    if os.path.exists(readme):
        shutil.copy2(readme, os.path.join(stage, "使用说明.txt"))
    # 3) 图标资产
    assets = make_assets(os.path.join(stage, "Assets"))
    # 4) 清单
    fill_manifest(ident, pkg_version, stage)

    os.makedirs(OUT, exist_ok=True)
    pkg = os.path.join(OUT, "PDFPrivacyMasker_%s_x64.msix" % pkg_version)
    if os.path.exists(pkg):
        os.remove(pkg)

    cmd = [MAKEAPPX, "pack", "/d", stage, "/p", pkg, "/o"]
    print("== makeappx pack ==")
    print(" ".join('"%s"' % c if " " in c else c for c in cmd))
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout.strip())
    if r.returncode != 0:
        print(r.stderr.strip())
        raise SystemExit("makeappx 失败，退出码 %d" % r.returncode)

    size = os.path.getsize(pkg)
    print("\n== 产出 ==")
    print("  产品版本 : %s" % version)
    print("  商店版本 : %s" % pkg_version)
    print("  包       : %s" % pkg)
    print("  大小     : %.1f MB" % (size / 1024 / 1024))
    print("  资产     : %s" % ", ".join(assets))

    if kw.get("sign"):
        sign(pkg)
    return pkg, pkg_version


# ---------------------------------------------------------------- 自签名（仅侧载）
def ensure_cert():
    """生成/复用一个自签名代码签名证书，返回其指纹。仅用于本机侧载测试。"""
    ps = r"""
$ErrorActionPreference='Stop'
$d = Join-Path $env:LOCALAPPDATA 'PDFPrivacyMasker-msix'
New-Item -ItemType Directory -Force -Path $d | Out-Null
$pfx = Join-Path $d 'side.pfx'
if (-not (Test-Path $pfx)) {
  $c = New-SelfSignedCertificate -Type CodeSigningCert -Subject 'CN=PDFPrivacyMasker-Store' `
       -CertStoreLocation 'Cert:\CurrentUser\My' -NotAfter (Get-Date).AddYears(3)
  $pw = ConvertTo-SecureString -String 'msix' -Force -AsPlainText
  Export-PfxCertificate -Cert $c -FilePath $pfx -Password $pw | Out-Null
  Export-Certificate -Cert $c -FilePath (Join-Path $d 'side.cer') | Out-Null
  Write-Output $c.Thumbprint
} else {
  $c = Get-ChildItem Cert:\CurrentUser\My | Where-Object { $_.Subject -eq 'CN=PDFPrivacyMasker-Store' } | Select-Object -First 1
  if ($c) { Write-Output $c.Thumbprint } else { Write-Output 'MISSING' }
}
"""
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    tp = (r.stdout or "").strip().splitlines()
    return tp[-1].strip() if tp else ""


def sign(pkg):
    tp = ensure_cert()
    if not tp or tp == "MISSING":
        print("!! 自签名证书不可用，跳过签名")
        return None
    cmd = [SIGNTOOL, "sign", "/fd", "SHA256", "/f",
           os.path.join(os.environ.get("LOCALAPPDATA", ""), "PDFPrivacyMasker-msix", "side.pfx"),
           "/p", "msix", "/sha1", tp, pkg]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    ok = "Successfully signed" in (r.stdout or "")
    print("== 自签名 == %s" % ("成功" if ok else "失败"))
    if not ok:
        print((r.stdout or "").strip()[-800:])
        print((r.stderr or "").strip()[-800:])
    else:
        print("  证书指纹: %s" % tp)
        print("  信任提示: 侧载前需把 side.cer 装进「受信任的根证书颁发机构」，否则安装被拒。")
    return ok


if __name__ == "__main__":
    build(sign="--sign" in sys.argv)
