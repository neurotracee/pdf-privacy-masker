#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一键发布：本地 exe/apk + GitHub CI 构建的 AppImage → GitHub 与 Gitee。

一条命令搞定两个平台，和发 Windows / 安卓端时的流程一样：

    python dev/publish_all.py v1.4.9.1

流程：
  1. 把 release/<tag>/ 里的 exe、MSIX、apk 传到 GitHub Release（版本号先对账）；
  2. 等 GitHub Actions 把 AppImage 挂到该 Release，再用 dev/fetch_appimage_accel.py
     从加速站（github.akams.cn 的公益节点）自动测速、多节点分段取回本机，
     并用 Release 的 SHA256SUMS-linux.txt 校验；
  3. 先清理 Gitee 上第 4 个及更早版本的附件（1 GB 总额度是所有版本累计的，
     不先腾地方，配额满时新包传不上去）；
  4. 四件安装包一起传到 Gitee Release（校验字节数、清旧版附件）；
  5. 结束时核对 Gitee 上四件安装包是否齐全；WinGet 清单不走附件，随仓库提交并提 PR。

为什么 AppImage 要经本机一次：Linux 包只能在 Linux 上构建，而实测
GitHub Actions（美国）直传 Gitee 的 88 MB 附件会 30 分钟超时、收到 0 字节。
下载走加速节点后 88 MB 约 40 秒，比手动点网页选节点再等浏览器下载更快。

凭据：~/.github_token、~/.gitee_token（或同名环境变量）。
"""
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEV = os.path.join(ROOT, "dev")
GE_API = "https://gitee.com/api/v5/repos/bio234/pdf-privacy-masker"


def run(script, *args):
    cmd = [sys.executable, os.path.join(DEV, script), *args]
    print("\n== %s %s ==" % (script, " ".join(args)), flush=True)
    rc = subprocess.call(cmd, cwd=ROOT)
    if rc:
        print("!! %s 失败（退出码 %d），停止后续步骤" % (script, rc), flush=True)
        sys.exit(rc)


def check_gitee(tag):
    tok = (os.environ.get("GITEE_TOKEN") or "").strip()
    if not tok:
        p = os.path.join(os.path.expanduser("~"), ".gitee_token")
        if os.path.exists(p):
            tok = open(p, encoding="utf-8").read().strip()
    url = "%s/releases/tags/%s%s" % (
        GE_API, urllib.parse.quote(tag), ("?access_token=" + tok if tok else ""))
    with urllib.request.urlopen(url, timeout=60) as r:
        rel = json.loads(r.read().decode("utf-8", "replace"))
    names = [a.get("name") or "" for a in (rel.get("assets") or [])]
    need = {
        "Windows": any(n.lower().endswith(".exe") for n in names),
        "Android": any(n.lower().endswith(".apk") for n in names),
        "Store": any(n.lower().endswith(".msix") for n in names),
    }
    # 正常发版时 AppImage 由第 2 步自动取回并上传；这里缺失说明自动步骤没成，
    # 照日志补一次即可（也可以自己从 GitHub 下载后手动传，或把文件交给 AI）。
    linux_ok = any(n.lower().endswith(".appimage") for n in names)
    print("\n== Gitee 五渠道附件核对 ==")
    for k, v in need.items():
        print("  %-8s %s" % (k, "✅" if v else "❌ 缺失"))
    print("  %-8s %s" % ("Linux", "✅" if linux_ok else "❌ 缺失（自动取回没成，看上面的日志补一次）"))
    print("  第 5 渠道 WinGet 不走附件，清单随仓库提交并单独提 PR。")
    print("  Gitee 发布页：https://gitee.com/bio234/pdf-privacy-masker/releases/tag/%s" % tag)
    return 0 if all(need.values()) and linux_ok else 2


def main():
    if len(sys.argv) != 2 or not sys.argv[1].startswith("v"):
        print("用法: python dev/publish_all.py v1.4.9.1")
        return 2
    tag = sys.argv[1]
    rel_dir = os.path.join(ROOT, "release", tag)

    # 发版前先过站点门禁（只校验，不改文件）：版本号没同步、英文页没重建、
    # 链接目录与文件名不一致，都在这里停住。2026-12-13 的官网 404 就是没这道关卡。
    # 要修就先跑 python dev/release_gate.py 再提交推送，然后重新发版。
    run("release_gate.py", "--check")
    # 五渠道一票通过：Windows / 商店 MSIX / Linux / 安卓 / WinGet，缺一就停。
    run("check_five_channels.py", "--tag", tag)

    run("publish_github_release.py", "--tag", tag)
    # 等 CI 出包 → 走加速节点取回（约 40 秒）→ 落到 release/<tag>/，
    # 这样后面的同步脚本直接从本地传，不必再从 GitHub 拉一遍。
    run("fetch_appimage_accel.py", "--tag", tag, "--wait-ci", "30", "--out", rel_dir)
    # 先腾配额再上传：Gitee 附件总额度只有 1 GB，是**所有历史版本累计**的。
    # 清理（只留最近三版）如果放在上传之后，配额已满时新包根本传不上去，
    # 清理那一步也就轮不到执行——2026-11-30 的 v1.4.10.3 就是这么卡住的
    # （exe 76 MB 传不上去，报「文件大小已超出仓库附件配额」）。
    # 这一步幂等：已清理过的版本只会被重写同样的「去 GitHub / CNB 下载」说明。
    run("sync_gitee_releases.py", "--prune-old-assets")
    run("sync_gitee_releases.py", "--tag", tag, "--no-prune", "--with-appimage")
    rc = check_gitee(tag)

    # 最后一步：抓线上页面、逐个试下载。仓库里的自检只能证明「文件写对了」，
    # 证明不了「用户点下去能下」——部署延迟、附件被清理都只有这一步看得见。
    print("\n== 线上下载链接终检 ==", flush=True)
    vrc = subprocess.call([sys.executable, os.path.join(DEV, "verify_site_links.py"),
                           "--tag", tag], cwd=ROOT)
    if vrc:
        print("!! 官网下载链接不可用，发版未完成：修好站点后重跑 verify_site_links.py",
              flush=True)
        return vrc
    return rc


if __name__ == "__main__":
    sys.exit(main())
