#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""发版前的站点一票通过：同步版本号 → 重建英文页 → 刷页面日期 → 全套校验。

为什么要有这个脚本：以前发版只跑 `dev/publish_all.py` 出 Release，站点同步
（stamp_assets / build_en / page_dates）全靠人记得。2026-12-13 就是这样出的事——
路径版本升到 v1.4.12.0、资产文件名还停在 1.4.11.5，官网三个下载按钮全 404，
而且自检当时也没这项检查。现在把这一串固定下来，**发版只跑这一个入口**。

用法：
    python dev/release_gate.py            # 同步 + 校验（发版前跑）
    python dev/release_gate.py --check    # 只校验，不改任何文件（CI 用）

任何一步失败就非 0 退出，不会带着半同步的站点继续发版。
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def step(title, argv, allow_fail=False):
    print("\n== %s ==" % title)
    r = subprocess.run([sys.executable] + argv, cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = ((r.stdout or "") + (r.stderr or "")).strip()
    if out:
        print(out[-1500:])
    ok = r.returncode == 0
    if not ok and not allow_fail:
        print("✗ 失败：%s" % title)
    return ok


def main():
    check_only = "--check" in sys.argv[1:]

    if check_only:
        steps = [
            ("版本号是否已同步", ["dev/stamp_assets.py", "--check"]),
            ("英文首页是否与中文页同步", ["site/build_en.py", "--check"]),
            ("英文补充页是否已生成", ["site/build_en_pages.py", "--check"]),
            ("页面日期与 sitemap 是否一致", ["site/page_dates.py", "--check"]),
            ("SEO 基线", ["site/seo.py", "--check"]),
            ("站点版本同步回归", ["dev/test_site_version.py"]),
            ("更新清单与 VERSION 一致", ["dev/update_manifest.py", "--check"]),
        ]
    else:
        # 顺序有依赖：先改版本号，再拿改完的中文页生成英文页，最后才刷日期。
        steps = [
            ("同步站点与分发清单的版本号", ["dev/stamp_assets.py", "--report"]),
            ("重建英文首页", ["site/build_en.py"]),
            ("重建英文补充页", ["site/build_en_pages.py"]),
            ("刷新页面日期（内容变了才滚日期）", ["site/page_dates.py", "--update"]),
            ("版本号是否已同步", ["dev/stamp_assets.py", "--check"]),
            ("英文首页是否与中文页同步", ["site/build_en.py", "--check"]),
            ("英文补充页是否已生成", ["site/build_en_pages.py", "--check"]),
            ("页面日期与 sitemap 是否一致", ["site/page_dates.py", "--check"]),
            ("SEO 基线", ["site/seo.py", "--check"]),
            ("站点版本同步回归", ["dev/test_site_version.py"]),
            ("更新清单与 VERSION 一致", ["dev/update_manifest.py", "--check"]),
        ]

    bad = [title for title, argv in steps if not step(title, argv)]
    print("\n" + "=" * 60)
    if bad:
        print("站点门禁未通过（%d 项）：" % len(bad))
        for t in bad:
            print("  ✗ " + t)
        return 1
    print("站点门禁：全部通过")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
