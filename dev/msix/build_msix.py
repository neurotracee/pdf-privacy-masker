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
# 官方文档要求「确保所有文件名都使用 ANSI」，包内一律用 ASCII 文件名。
# 程序不依赖自身文件名（商店版没有下载/自替换路径），改名安全。
EXE_IN_PKG = "PDFPrivacyMasker.exe"
ICO = os.path.join(ROOT, "app.ico")
# 高分辨率图标母版（dev/make_icon.py 产出）：所有磁贴 / scale / targetsize 变体都从它缩放，
# 避免从 256px 的 ICO 放大到 600/1240px 导致商店大图标发虚。缺失时才回退到 ICO。
ICON_MASTER = os.path.join(ROOT, "app_icon_master.png")

# 商店特供版标记：pdfmask.py 启动时认这个文件，才走「只提示、不下载」的更新口径。
# 文件第一行走商店产品页地址：拿到真实 ProductId 后改 store-identity.json 的
# storeUrl 再重打包即可，不用改代码。没有就用微软商店搜索页兜底。
STORE_FLAG = "store-build.flag"
STORE_FALLBACK_URL = ("https://apps.microsoft.com/search?"
                      "query=PDF%E9%9A%90%E7%A7%81%E6%89%93%E7%A0%81%E5%B7%A5%E5%85%B7")

# 商店磁贴要求的一套尺寸（文件名 -> 像素）；None 表示宽磁贴单独处理
TILE_ASSETS = {
    "StoreLogo.png": 50,
    "Square44x44Logo.png": 44,
    "Square71x71Logo.png": 71,
    "Square150x150Logo.png": 150,
    "Square310x310Logo.png": 310,
    "Wide310x150Logo.png": None,
}

# 缩放变体：微软建议至少 100% / 200% / 400%
SCALE_FACTORS = (100, 200, 400)
# 应用图标的目标尺寸（任务栏/开始菜单），官方要求至少 16/24/32/48/256
TARGET_SIZES = (16, 24, 32, 48, 256)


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


def _base_image(name, size, src):
    """按清单里的基名生成一张图；宽磁贴保留左侧留白。"""
    if name == "Wide310x150Logo.png":
        canvas = Image.new("RGBA", (310, 150), (0, 0, 0, 0))
        icon = src.resize((120, 120), Image.LANCZOS)
        canvas.paste(icon, (175, 15), icon)
        return canvas
    return src.resize((size, size), Image.LANCZOS)


def make_assets(dst):
    """生成完整图标族：基名 + scale 变体 + targetsize/unplated 变体。"""
    os.makedirs(dst, exist_ok=True)
    if os.path.exists(ICON_MASTER):
        src = Image.open(ICON_MASTER).convert("RGBA")
        print("icon source:", os.path.basename(ICON_MASTER), src.size)
    else:
        src = Image.open(ICO).convert("RGBA")
        print("!! 未找到 %s，回退用 app.ico（%sx%s，大尺寸磁贴会发虚）；"
              "先运行 dev/make_icon.py 生成母版" % (
                  os.path.basename(ICON_MASTER), src.width, src.height))

    # 1) 基名（清单引用的是不带 scale 的文件名）
    for name, size in TILE_ASSETS.items():
        _base_image(name, size, src).save(os.path.join(dst, name))

    # 2) scale 100/200/400 变体（资源限定符命名，供高 DPI 屏使用）
    for name, size in TILE_ASSETS.items():
        base = os.path.splitext(name)[0]
        for pct in SCALE_FACTORS:
            scale = pct // 100
            if name == "Wide310x150Logo.png":
                img = _base_image(name, size, src).resize(
                    (310 * scale, 150 * scale), Image.LANCZOS)
            else:
                img = src.resize((size * scale, size * scale), Image.LANCZOS)
            img.save(os.path.join(dst, "%s.scale-%d.png" % (base, pct)))

    # 3) 应用图标 targetsize + unplated（避免任务栏出现灰色底板）
    for px in TARGET_SIZES:
        icon = src.resize((px, px), Image.LANCZOS)
        icon.save(os.path.join(dst, "Square44x44Logo.targetsize-%d.png" % px))
        icon.save(os.path.join(dst,
                               "Square44x44Logo.targetsize-%d_altform-unplated.png" % px))

    return sorted(os.listdir(dst))


def make_pri(stage, assets_dir, package_name):
    """用 makepri 索引 Assets 下的限定符资源，产出 resources.pri。
    索引根目录必须只含 Assets，否则 exe 会被当资源扫进去。
    索引名（/in）必须等于包名：WACK「应用资源」测试要求 resources.pri 内含
    与包 Identity.Name 匹配的资源映射；不指定时 makepri 默认写 'Application'，
    会导致该项 FAIL（hr=0x80073B1F）。"""
    cfg = os.path.join(stage, "priconfig.xml")
    subprocess.run([os.path.join(SDK_BIN, "makepri.exe"), "createconfig",
                    "/cf", cfg, "/dq", "zh-CN", "/pv", "10.0.0", "/o"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
    r = subprocess.run([os.path.join(SDK_BIN, "makepri.exe"), "new",
                        "/pr", assets_dir, "/cf", cfg,
                        "/in", package_name,
                        "/of", os.path.join(stage, "resources.pri"), "/o"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print("!! makepri 失败，包内限定符图标可能不被选用")
        print((r.stdout or "")[-500:], (r.stderr or "")[-500:])
    return r.returncode == 0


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
    # 1b) 商店版标记文件：让 exe 识别出自己是商店特供版，禁用自动下载路径。
    #     这是商店包与普通 exe 的唯一行为开关，必须进包。
    store_url = (ident.get("storeUrl") or "").strip() or STORE_FALLBACK_URL
    with open(os.path.join(stage, STORE_FLAG), "w", encoding="utf-8") as fh:
        fh.write(store_url + "\n")
    # 2) 说明文件（若存在）；包内文件名必须 ANSI
    readme = os.path.join(ROOT, "使用说明.txt")
    if os.path.exists(readme):
        shutil.copy2(readme, os.path.join(stage, "ReadMe.txt"))
    # 3) 图标资产
    assets_dir = os.path.join(stage, "Assets")
    assets = make_assets(assets_dir)
    # 4) 资源索引（scale/targetsize 限定符图标必须编入 PRI 才会被选用）
    make_pri(stage, assets_dir, ident["name"])
    # 5) 清单
    fill_manifest(ident, pkg_version, stage)
    # priconfig.xml 只是中间产物，不能进包
    cfg = os.path.join(stage, "priconfig.xml")
    if os.path.exists(cfg):
        os.remove(cfg)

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
