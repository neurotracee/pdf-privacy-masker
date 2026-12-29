#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用本机 WSL 构建 Linux AppImage（仅开发调试用，非正式发布渠道）。

定位（2026-12-29 统一规则）：Linux 正式包唯一权威来源是 GitHub Actions CI
（ubuntu-22.04 干净 tag 源码 + 固定 glibc + 冒烟后同步上传 AppImage 与 SHA256SUMS-linux.txt）。
本脚本方便在 GitHub 不可达时本地快速验证 Linux 构建；产出的包请勿放进 release/<tag>/
当作正式附件上传——publish_github_release.py 已默认拒绝上传本地 AppImage。
若确需把 WSL 产物发布出去，必须另行生成并核对 SHA256SUMS-linux.txt，不能依赖 CI 兜底。

为什么本地构建也快：Linux 包只能在 Linux 上打，WSL 的 Ubuntu 22.04 装了同样的 glibc 2.35 工具链，
出包不用等云端排队，也不走加速节点下载。

用法（本地调试）：
    python dev/build_appimage_local.py                # 按 pdfmask.py 的版本构建 + 冒烟
    python dev/build_appimage_local.py --no-smoke     # 只构建
    python dev/build_appimage_local.py --tag v1.4.10.7 --out release/v1.4.10.7

前提（一次性，见 dev/wsl-linux-build.md）：
  - WSL 发行版 Ubuntu-22.04 可用（`wsl -l -q` 里能看到）
  - /root/venv312 里有 requirements.txt 的依赖 + pyinstaller
  - /root/pdfmask-build 存在（构建目录，本脚本每次把源码同步进去）

本脚本**不碰仓库里的源码**，只是把文件复制到 WSL 的构建目录；产物回拷到
`--out` 指定的目录（默认仓库 dist/）。环境变量 WSL_DISTRO 可换发行版。
"""
import argparse
import glob
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISTRO = os.environ.get("WSL_DISTRO", "Ubuntu-22.04")
BUILD_DIR = os.environ.get("WSL_BUILD_DIR", "/root/pdfmask-build")
VENV = os.environ.get("WSL_PYTHON", "/root/venv312/bin/python")

# 与 build_linux_appimage.sh 里打包需要的文件一致；缺一个都会在 PyInstaller
# 阶段报错，所以宁可多同步几个小文件。
FILES = [
    "pdfmask.py", "pdfmask_ocr.py", "pdfmask_webui.py", "pdfengine.py",
    "pdfmask_log.py", "pdfmask_update.py", "thanks_asset.py",
    "requirements.txt", "app.ico", "pdfmask-linux.spec",
    "THIRD-PARTY-LICENSES.txt", "app.icns",
]
DIRS = ["assets", "dev"]


def wsl_path(win):
    """Windows 绝对路径 → WSL 里的 /mnt/<盘>/... 形式。"""
    p = os.path.abspath(win)
    return "/mnt/%s%s" % (p[0].lower(), p[2:].replace("\\", "/"))


def ver_of_repo():
    import io
    import re
    s = io.open(os.path.join(ROOT, "pdfmask.py"), encoding="utf-8").read()
    return re.search(r'VERSION\s*=\s*"([^"]+)"', s).group(1)


def wsl(*args, check=True):
    cmd = ["wsl", "-d", DISTRO, "-u", "root", "--"] + list(args)
    return subprocess.call(cmd, cwd=ROOT) if check else subprocess.call(cmd, cwd=ROOT)


def wsl_out(*args):
    cmd = ["wsl", "-d", DISTRO, "-u", "root", "--"] + list(args)
    try:
        p = subprocess.run(cmd, capture_output=True, timeout=120)
        return p.returncode, p.stdout.decode("utf-8", "replace")
    except Exception as e:
        return 1, str(e)


def have_wsl():
    rc, out = wsl_out("bash", "-lc", "true")
    if rc != 0:
        return False, "WSL 不可用（wsl -d %s 调用失败）" % DISTRO
    rc, out = wsl_out("bash", "-lc", "ls -d %s && test -x %s && echo OK" % (BUILD_DIR, VENV))
    if "OK" not in out:
        return False, "WSL 里缺少构建目录 %s 或解释器 %s" % (BUILD_DIR, VENV)
    return True, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default=None, help="tag 名，默认 v<版本号>")
    ap.add_argument("--out", default=None, help="产物目录，默认仓库 dist/")
    ap.add_argument("--no-smoke", action="store_true", help="跳过冒烟三关")
    a = ap.parse_args()

    ver = ver_of_repo()
    tag = a.tag or ("v" + ver)
    out_dir = os.path.abspath(a.out or os.path.join(ROOT, "dist"))
    os.makedirs(out_dir, exist_ok=True)

    ok, why = have_wsl()
    if not ok:
        print("!! %s" % why)
        print("   环境搭建步骤见 dev/wsl-linux-build.md")
        return 2

    print("== 同步源码到 WSL:%s ==" % BUILD_DIR)
    # 一次性拼成一段 shell 跑完，并在最后打印版本号。分多次调用 wsl.exe 时
    # 出现过「返回码 0、文件却没换」的情况（drvfs → ext4 的 cp 行为），
    # 单次调用 + 末尾自检最可靠：版本不对就直接停，绝不拿旧源码打新包。
    parts = ["set -e"]
    for f in FILES:
        parts.append("cp -f '%s' '%s'" % (wsl_path(os.path.join(ROOT, f)),
                                          os.path.join(BUILD_DIR, f)))
    for d in DIRS:
        parts.append("rm -rf '%s'" % os.path.join(BUILD_DIR, d))
        parts.append("cp -a '%s' '%s'" % (wsl_path(os.path.join(ROOT, d)),
                                          os.path.join(BUILD_DIR, d)))
    # 本机的打包工具（都在 .gitignore 的 build/ 下，存在才拷）：
    # appimagetool 与「runtime 前缀」二者之一就能出包，后者配合 mksquashfs
    # 完全离线——GitHub 不可达时走的就是这条。
    parts.append("mkdir -p '%s'" % os.path.join(BUILD_DIR, "build"))
    parts.append("mkdir -p '%s'" % os.path.join(BUILD_DIR, "dist"))
    for t in ("build/appimagetool-x86_64.AppImage", "build/runtime-prefix-x86_64"):
        p = os.path.join(ROOT, t)
        if os.path.exists(p):
            parts.append("cp -f '%s' '%s'" % (wsl_path(p),
                                              os.path.join(BUILD_DIR, t)))
    parts.append("grep -m1 VERSION '%s'" % os.path.join(BUILD_DIR, "pdfmask.py"))
    # /mnt/c 是 drvfs 挂载，刚写完的文件有时会读到旧内容（缓存没刷）：
    # cp 返回 0、目标却还是上一版。这里最多重试三次，每次前先 sync 一下。
    import time
    parts.insert(0, "sync")
    for attempt in range(3):
        rc, out = wsl_out("bash", "-lc", " ; ".join(parts))
        if ver in out:
            break
        print("   同步后版本不对（%s），2 秒后重试 %d/3"
              % (out.strip()[:60], attempt + 1))
        time.sleep(2)
    if ver not in out:
        print("!! 同步校验失败：WSL 里 pdfmask.py 版本不是 %s（%s）" % (ver, out.strip()))
        return 3
    # 拷完自查一次版本号，不一致就停下——省得拿旧源码构建出一个假新包
    rc, out = wsl_out("bash", "-lc", "grep -m1 'VERSION' %s/pdfmask.py" % BUILD_DIR)
    if ver not in out:
        print("!! 同步校验失败：WSL 里 pdfmask.py 版本不是 %s（%s）" % (ver, out.strip()))
        return 3

    mode = "--smoke" if not a.no_smoke else ""
    print("== 在 WSL 里构建（%s） ==" % ("构建 + 冒烟" if mode else "只构建"))
    rc = wsl("bash", "-lc",
             "cd %s && PYTHON=%s APPIMAGETOOL=build/appimagetool-x86_64.AppImage "
             "bash dev/build_linux_appimage.sh %s" % (BUILD_DIR, VENV, mode))
    if rc != 0:
        print("!! 构建失败（退出码 %d）" % rc)
        return rc

    # 回拷：只取本版本那一个，避免把历史产物一起拖回来
    name = "PDFPrivacyMasker-%s-x86_64.AppImage" % ver
    dst = os.path.join(out_dir, name)
    rc = wsl("bash", "-lc", "cp -f '%s/dist/%s' '%s'"
             % (BUILD_DIR, name, wsl_path(dst)))
    if rc != 0 or not os.path.exists(dst):
        print("!! 回拷失败：WSL 里没有 %s/dist/%s" % (BUILD_DIR, name))
        return 4

    size = os.path.getsize(dst)
    print("\n== 完成（本地调试产物，勿直接当正式发布包上传）==")
    print("  产物：%s" % dst)
    print("  大小：%.1f MB" % (size / 1048576.0))
    print("  版本：%s（tag %s）" % (ver, tag))
    return 0


if __name__ == "__main__":
    sys.exit(main())
