#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把本地 release/<tag>/ 里的安装包发布成 GitHub Release。

用法：
    python dev/publish_github_release.py --tag v1.4.3 --dry-run
    python dev/publish_github_release.py --tag v1.4.3

凭据：
    在 https://github.com/settings/tokens 生成 classic token（只需 repo 权限），
    写到 ~/.github_token 或环境变量 GITHUB_TOKEN。

行为：
    - Release 不存在就创建，已存在就更新标题/正文（幂等）
    - 附件按名字判断，已上传的跳过，不会重复传
    - 正文取 release/<tag>/RELEASE-NOTES.md
"""
import argparse
import io
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from release_stamp import stamp_body

GH_OWNER, GH_REPO = "neurotracee", "pdf-privacy-masker"
API = "https://api.github.com/repos/%s/%s" % (GH_OWNER, GH_REPO)
UPLOADS = "https://uploads.github.com/repos/%s/%s" % (GH_OWNER, GH_REPO)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser("~")


def token():
    p = os.path.join(HOME, ".github_token")
    if os.path.exists(p):
        t = io.open(p, encoding="utf-8").read().strip()
        if t:
            return t
    return (os.environ.get("GITHUB_TOKEN") or "").strip()


def api(url, method="GET", data=None, tok="", retries=6):
    """走系统 curl（本机 GitHub 需要 -k，其余情况正常校验）。"""
    cmd = ["curl", "-s", "-k", "--noproxy", "127.0.0.1", "--max-time", "90",
           "-X", method, "-H", "Accept: application/vnd.github+json",
           "-H", "X-GitHub-Api-Version: 2022-11-28",
           "-H", "User-Agent: pdfmask-publish"]
    if tok:
        cmd += ["-H", "Authorization: Bearer " + tok]
    body = None
    if data is not None:
        cmd += ["-H", "Content-Type: application/json"]
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
    cmd += ["-w", "\n%{http_code}", url]
    for i in range(retries):
        args = cmd[:] + (["--data-binary", "@-"] if body is not None else [])
        r = subprocess.run(args, input=body, capture_output=True)
        out = r.stdout.decode("utf-8", "replace") if r.stdout else ""
        code = 0
        if "\n" in out:
            out, _, tail = out.rpartition("\n")
            try:
                code = int(tail.strip())
            except Exception:
                code = 0
        # 5xx 多半是本机加速通道临时抖了一下（502 常见），退避后重试；
        # 4xx 是真正的业务错误，立刻返回。
        if code and code < 500:
            try:
                return code, (json.loads(out) if out.strip() else {})
            except Exception:
                return code, {"raw": out[:300]}
        if code:
            last = (code, {"raw": out[:300]})
        else:
            last = (0, {"err": "curl 失败"})
        time.sleep(2.0 * (i + 1))
    return last


def upload_asset(rid, path, tok):
    name = os.path.basename(path)
    cmd = ["curl", "-s", "-k", "--noproxy", "127.0.0.1", "--max-time", "900",
           "-X", "POST", "-H", "Content-Type: application/octet-stream",
           "-H", "Authorization: Bearer " + tok,
           "-H", "User-Agent: pdfmask-publish",
           "-T", path,
           "-w", "\n%{http_code}",
           "%s/releases/%s/assets?name=%s" % (UPLOADS, rid, name)]
    r = subprocess.run(cmd, capture_output=True)
    out = r.stdout.decode("utf-8", "replace") if r.stdout else ""
    code = 0
    if "\n" in out:
        out, _, tail = out.rpartition("\n")
        try:
            code = int(tail.strip())
        except Exception:
            code = 0
    return code in (200, 201), out[:160]


def read_version(path, pattern):
    p = os.path.join(ROOT, path)
    if not os.path.exists(p):
        return ""
    txt = io.open(p, encoding="utf-8", errors="replace").read()
    m = re.search(pattern, txt)
    return m.group(1) if m else ""


def check_version(tag, files):
    """发版前对账：tag、三处源码版本号、安装包文件名必须指向同一个版本。

    这一关专门防「发布页上版本号是最新的，里面的东西其实不是」——最常见的是
    代码改了、版本号没动，于是新包的 tag 还是旧版本号；或者包是老早打的，只是
    换了个名字。任何一处对不上就直接退出，不让人自己发现。
    """
    ver = tag[1:] if tag[:1] in ("v", "V") else tag
    want = [
        ("pdfmask.py", r'VERSION\s*=\s*"([^"]+)"'),
        ("version_info.txt", r"'FileVersion',\s*'([^']+)'"),
        ("android/app/build.gradle.kts", r'appVersionName\s*=\s*"([^"]+)"'),
    ]
    bad = []
    for path, pat in want:
        got = read_version(path, pat)
        if got != ver:
            bad.append("%s 里是 %s" % (path, got or "(读不到)"))
    for f in files:
        name = os.path.basename(f)
        if name.lower().endswith((".exe", ".apk")) and ver not in name:
            bad.append("附件 %s 的文件名里没有版本号 %s" % (name, ver))
    if bad:
        print("版本号对不上，先别发：")
        for b in bad:
            print("  - " + b)
        print("改完版本号并重新打包（旧包不能只改名），再推代码、再发 Release。")
        return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--only", choices=["exe", "apk", "both"], default="both",
                    help="只传某一端的安装包（只改一端时用，避免另一个平台的同名包/旧包被误传）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="跳过版本号对账（不推荐）")
    a = ap.parse_args()

    d = os.path.join(ROOT, "release", a.tag)
    notes = os.path.join(d, "RELEASE-NOTES.md")
    if not os.path.isdir(d) or not os.path.exists(notes):
        print("找不到 %s 或 RELEASE-NOTES.md" % d)
        return 1
    body = io.open(notes, encoding="utf-8").read()
    title = a.title or a.tag
    # 正文统一带发布时间标注（日/时/分按同日、同小时发版数决定）；
    # 更新已有 Release 时沿用线上旧标注，不会把发布时间刷成今天。
    code0, releases = api(API + "/releases?per_page=100", tok=token())
    body = stamp_body(body, a.tag, releases if code0 == 200 else [])
    # 校验和文件也一起挂上去：用户能自己核对下载到的包有没有被替换
    files = sorted(os.path.join(d, f) for f in os.listdir(d)
                   # .AppImage 以前漏了：本机 WSL 打好包、这里却不挂，只能等 CI 兜底
                   if f.lower().endswith((".exe", ".apk", ".appimage", ".msix", ".txt"))
                   and f != "RELEASE-NOTES.md")
    if a.only != "both":
        # 只发一端时，目录里不该出现另一端的包；出现了要报错，不默默跳过
        # （默默跳过容易让人以为传上去了）
        other = ".apk" if a.only == "exe" else ".exe"
        stray = [os.path.basename(f) for f in files if f.lower().endswith(other)]
        if stray:
            print("release/%s/ 里混进了另一端的包：%s" % (a.tag, ", ".join(stray)))
            print("确认是误放就删掉；确实要两端都发，请用 --only both")
            return 1
        files = [f for f in files if not f.lower().endswith(other)]
        print("只发 %s：跳过 %s 包" % (a.only, other))
    if not a.force and not check_version(a.tag, files):
        return 1
    print("标题: %s | 正文 %d 字符 | 附件 %d 个" % (title, len(body), len(files)))

    tok = token()
    if not tok and not a.dry_run:
        print("缺少 GitHub 令牌：写入 %s 或设置 GITHUB_TOKEN" % os.path.join(HOME, ".github_token"))
        return 1

    code, rel = api(API + "/releases/tags/" + a.tag, tok=tok)
    if code == 200:
        print("已存在 release id=%s，更新标题与正文" % rel.get("id"))
        if not a.dry_run:
            body = stamp_body(body, a.tag, releases if code0 == 200 else [],
                              existing_body=rel.get("body"))
            c, rel = api(API + "/releases/%s" % rel["id"], "PATCH",
                         {"name": title, "body": body}, tok)
            print("  PATCH -> HTTP %s" % c)
    elif code == 404:
        print("不存在，创建 %s" % a.tag)
        if a.dry_run:
            for f in files:
                print("  [dry-run] 将上传 %s（%.2f MB）" % (os.path.basename(f),
                                                            os.path.getsize(f) / 1048576))
            return 0
        c, rel = api(API + "/releases", "POST",
                     {"tag_name": a.tag, "name": title, "body": body,
                      "draft": False, "prerelease": False}, tok)
        print("  POST -> HTTP %s" % c)
        if c not in (200, 201):
            print("  失败: %s" % str(rel)[:300])
            return 1
    else:
        print("查询失败 HTTP %s: %s" % (code, str(rel)[:200]))
        return 1

    rid = rel.get("id")
    have = {x.get("name") for x in (rel.get("assets") or [])}
    for f in files:
        n = os.path.basename(f)
        if n in have:
            print("  附件 %s 已存在，跳过" % n)
            continue
        if a.dry_run:
            print("  [dry-run] 将上传 %s" % n)
            continue
        ok = False
        for i in range(3):
            ok, info = upload_asset(rid, f, tok)
            print("  上传 %s 第 %d 次 -> %s" % (n, i + 1, "成功" if ok else "失败 %s" % info))
            if ok:
                break
            time.sleep(3 * (i + 1))

    print("\n完成：https://github.com/%s/%s/releases/tag/%s" % (GH_OWNER, GH_REPO, a.tag))
    return 0


if __name__ == "__main__":
    sys.exit(main())
