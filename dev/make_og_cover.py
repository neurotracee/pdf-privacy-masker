# -*- coding: utf-8 -*-
"""生成 1200×630 分享封面（og:image），中英各一张。

为什么用脚本而不是手画：封面上的域名换过一次（pdf-site → pdf-privacy-masker），
手改 PNG 既改不干净也留不下记录。这里把版式写成 HTML，用无头 Edge 截图，
改文案或改域名只要重跑一次。

用法：
    python dev/make_og_cover.py           # 生成 site/og-cover.png 与 site/assets/og-cover-en.png
    python dev/make_og_cover.py --keep    # 保留临时 HTML 便于调版式

依赖：本机 Edge（Windows 默认路径）。非 Windows 可自己换 CHROME 变量。
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

SITE = "neurotracee.github.io/pdf-privacy-masker"

COPY = {
    "zh": dict(
        badge="本地离线 · 不上传 · 开源 AGPL-3.0",
        h1="PDF 隐私打码工具",
        h1_size=62,
        sub="把 PDF 里的隐私，留在本地",
        desc="手机号、身份证号、银行卡号、姓名、地址自动识别，<br>用不可还原的马赛克盖掉，文字层一并抹除。",
        meta="Windows · Android · Linux",
        stamp="已打码 · 不可还原",
        out=os.path.join(ROOT, "site", "og-cover.png"),
    ),
    "en": dict(
        badge="OFFLINE · NOTHING UPLOADED · AGPL-3.0",
        h1="PDF Privacy Masker",
        h1_size=66,
        sub="Your PDF's secrets,<br>stay on your device.",
        desc="Phone numbers, IDs, bank cards, names and addresses are detected,<br>"
             "covered with irreversible mosaic and the text layer erased.",
        meta="Windows · Android · Linux",
        stamp="Redacted · irreversible",
        out=os.path.join(ROOT, "site", "assets", "og-cover-en.png"),
    ),
}

HTML = """<!doctype html>
<html><head><meta charset="utf-8">
<style>
  *{{box-sizing:border-box;margin:0}}
  html,body{{width:1200px;height:630px;overflow:hidden}}
  body{{background:#f3f5f8;font-family:"Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;
        -webkit-font-smoothing:antialiased}}
  .bg{{position:absolute;inset:0;
       background:
         radial-gradient(760px 460px at 4% -14%, rgba(47,107,255,.20), transparent 62%),
         radial-gradient(700px 520px at 100% 108%, rgba(106,76,255,.17), transparent 64%),
         #f3f5f8;}}
  .main{{position:absolute;left:56px;top:46px;width:700px}}
  .badge{{display:inline-block;background:#2f6bff;color:#fff;border-radius:999px;
          padding:10px 20px;font-size:19px;font-weight:700;letter-spacing:.3px}}
  h1{{margin-top:26px;font-size:{h1_size}px;font-weight:900;color:#15181d;letter-spacing:-1.5px;line-height:1.1}}
  .sub{{margin-top:14px;font-size:34px;font-weight:800;color:#2f6bff;letter-spacing:-.5px;line-height:1.3}}
  .desc{{margin-top:18px;font-size:21px;line-height:1.66;color:#4c5665}}
  .meta{{margin-top:26px;font-size:19px;color:#8a93a2;letter-spacing:.4px}}
  .url{{margin-top:8px;font-size:20px;font-weight:700;color:#2f6bff}}
  .card{{position:absolute;right:44px;top:112px;width:330px;height:404px;background:#fff;
         border:1px solid #e6eaf2;border-radius:22px;padding:34px 30px;
         box-shadow:0 30px 60px -34px rgba(20,28,45,.45)}}
  .bar{{height:14px;border-radius:7px;background:#e9edf4;margin-bottom:18px}}
  .bar.d{{background:#242b38}}
  .stamp{{margin-top:34px;font-size:18px;font-weight:700;color:#0f9d63}}
</style></head>
<body>
  <div class="bg"></div>
  <div class="main">
    <span class="badge">{badge}</span>
    <h1>{h1}</h1>
    <div class="sub">{sub}</div>
    <div class="desc">{desc}</div>
    <div class="meta">{meta}</div>
    <div class="url">{site}</div>
  </div>
  <div class="card">
    <div class="bar" style="width:100%"></div>
    <div class="bar" style="width:82%"></div>
    <div class="bar d" style="width:56%"></div>
    <div class="bar" style="width:100%"></div>
    <div class="bar d" style="width:44%"></div>
    <div class="bar" style="width:74%"></div>
    <div class="bar d" style="width:38%"></div>
    <div class="bar" style="width:90%;margin-bottom:0"></div>
    <div class="stamp">{stamp}</div>
  </div>
</body></html>"""


def render(lang: str, keep: bool) -> str:
    c = COPY[lang]
    html = HTML.format(h1_size=c["h1_size"], badge=c["badge"], h1=c["h1"], sub=c["sub"],
                       desc=c["desc"], meta=c["meta"], site=SITE, stamp=c["stamp"])
    tmp = os.path.join(tempfile.gettempdir(), "og-cover-%s.html" % lang)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    out = c["out"]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
           "--force-device-scale-factor=1", "--user-data-dir=" + os.path.join(tempfile.gettempdir(), "edgeprof-og"),
           "--window-size=1200,630", "--virtual-time-budget=4000",
           "--screenshot=" + out, "file:///" + tmp.replace("\\", "/")]
    subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not keep:
        os.remove(tmp)
    return out


def main() -> int:
    keep = "--keep" in sys.argv
    for lang in ("zh", "en"):
        out = render(lang, keep)
        print("%s -> %s (%d KB)" % (lang, os.path.relpath(out, ROOT), os.path.getsize(out) // 1024))
    return 0


if __name__ == "__main__":
    sys.exit(main())
