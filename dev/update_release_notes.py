#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""只更新已发布 Release 的正文（不改附件、不改 tag），GitHub 与 Gitee 同时生效。

发版后如果只是文案要改（错字、措辞、脱敏），重跑 publish_all.py 会连带
重新上传几百 MB 的安装包，既慢又可能撞配额。这里只 PATCH 正文：

    python dev/update_release_notes.py v1.4.10.7

正文仍取自 release/<tag>/RELEASE-NOTES.md，两端同一份，不会分叉。
发布时间沿用线上已有前缀（release_stamp 保证幂等），不会因为改文案把
版本发布时间刷成今天。
"""
import io
import json
import os
import subprocess
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEV = os.path.join(ROOT, "dev")
sys.path.insert(0, DEV)

GH_API = "https://api.github.com/repos/neurotracee/pdf-privacy-masker"
GE_API = "https://gitee.com/api/v5/repos/bio234/pdf-privacy-masker"


def token(name):
    v = (os.environ.get(name.upper().replace(".", "_")) or "").strip()
    if v:
        return v
    p = os.path.join(os.path.expanduser("~"), name)
    if os.path.exists(p):
        return io.open(p, encoding="utf-8").read().strip()
    return ""


def http(url, method="GET", data=None, tok="", retries=4, gitee=False):
    """用标准库发请求（本机 curl 走 shell 会被安全策略拦，不要在脚本里依赖它）。"""
    import time
    import urllib.error
    import urllib.request

    payload = None
    if data is not None:
        payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if tok and not gitee:
        headers["Authorization"] = "Bearer " + tok
        headers["Accept"] = "application/vnd.github+json"
    last = (0, "")
    for i in range(retries):
        req = urllib.request.Request(url, data=payload, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.getcode(), json.loads(r.read().decode("utf-8", "replace") or "{}")
        except urllib.error.HTTPError as e:
            try:
                js = json.loads(e.read().decode("utf-8", "replace") or "{}")
            except Exception:
                js = {}
            last = (e.code, js)
            if e.code < 500:
                return last
        except Exception as e:
            last = (0, {"error": str(e)})
        time.sleep(1.5 * (i + 1))
    return last


def main():
    if len(sys.argv) != 2 or not sys.argv[1].startswith("v"):
        print("用法: python dev/update_release_notes.py v1.4.10.7")
        return 2
    tag = sys.argv[1]
    notes = os.path.join(ROOT, "release", tag, "RELEASE-NOTES.md")
    if not os.path.isfile(notes):
        print("找不到", notes)
        return 2
    raw = io.open(notes, encoding="utf-8").read()

    from release_stamp import stamp_body          # noqa: E402
    from sync_gitee_releases import ge_body       # noqa: E402

    # ---- GitHub：拉一次 releases 列表（盖章需要它来推断发布时间）----
    gtok = token(".github_token")
    code, rels = http(GH_API + "/releases?per_page=40", tok=gtok)
    rel = None
    if isinstance(rels, list):
        rel = next((r for r in rels if r.get("tag_name") == tag), None)
    if not rel:
        print("GitHub 上找不到 %s（HTTP %s），跳过 GitHub" % (tag, code))
    else:
        body = stamp_body(raw, tag, rels, existing_body=rel.get("body"))
        c, js = http(GH_API + "/releases/%d" % rel["id"], "PATCH",
                     {"name": rel.get("name") or tag, "body": body}, gtok)
        print("GitHub PATCH -> HTTP %s  (%d 字符)" % (c, len(body)))
        if c not in (200, 201):
            print("  返回：%s" % str(js)[:300])

    # ---- Gitee：按 tag 取单个 Release ----
    etok = token(".gitee_token")
    q = "?" + urllib.parse.urlencode({"access_token": etok}) if etok else ""
    c, ge = http("%s/releases/tags/%s%s" % (GE_API, urllib.parse.quote(tag), q), gitee=True)
    if not isinstance(ge, dict) or not ge.get("id"):
        print("Gitee 上找不到 %s（HTTP %s），跳过 Gitee" % (tag, c))
        return 0
    body = ge_body(stamp_body(raw, tag, [ge], existing_body=ge.get("body")))
    c, js = http("%s/releases/%d%s" % (GE_API, ge["id"], q), "PATCH",
                 {"tag_name": tag, "name": ge.get("name") or tag, "body": body,
                  "prerelease": bool(ge.get("prerelease"))}, gitee=True)
    out = str(c)
    print("Gitee PATCH -> HTTP %s  (%d 字符)" % (out, len(body)))
    if c not in (200, 201):
        print("  返回：%s" % str(js)[:300])
    return 0


if __name__ == "__main__":
    sys.exit(main())
