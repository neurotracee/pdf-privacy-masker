# -*- coding: utf-8 -*-
"""维护根目录 update-manifest.json（CNB / AtomGit 匿名更新清单）。

为什么需要它：CNB API 需要登录、AtomGit 匿名 API 有限流，客户端不能也不该带
维护者令牌。因此把最新几个版本的版本号、更新说明与附件文件名写进公开仓库的
update-manifest.json，由 CNB/AtomGit 的公开 raw 地址读取；附件仍从各自 Release 下载。

用法：
    python dev/update_manifest.py v1.4.12.18   # 发版前生成/更新（请在提交与打 tag 前跑）
    python dev/update_manifest.py --rebuild    # 用 release/*/RELEASE-NOTES.md 重建全部历史版本
    python dev/update_manifest.py --check      # 校验清单里的最新版本与 pdfmask.VERSION 一致
"""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MANIFEST = os.path.join(ROOT, "update-manifest.json")
# 2026-12-23：由 5 改为 200 —— 更新检查要按「实际存在的版本列表」统计落后几个版本，
# 清单只留 5 个会让 CNB/AtomGit 通道把「落后 7 个版本」错算成 5 个。历史版本全部保留。
KEEP = 200
SUFFIXES = (".exe", ".msix", ".appimage", ".apk")


def _ver(tag):
    m = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?(?:\.(\d+))?", tag or "")
    if not m:
        return (0, 0, 0, 0)
    return tuple(int(x or 0) for x in m.groups())


def _version():
    s = io.open(os.path.join(ROOT, "pdfmask.py"), encoding="utf-8").read()
    m = re.search(r'^VERSION\s*=\s*"([^"]+)"', s, re.M)
    return m.group(1) if m else ""


def build(tag):
    tag = tag.strip()
    if not tag.startswith("v"):
        tag = "v" + tag
    rel_dir = os.path.join(ROOT, "release", tag)
    notes_p = os.path.join(rel_dir, "RELEASE-NOTES.md")
    if not os.path.isfile(notes_p):
        raise SystemExit("缺少发布说明：%s" % notes_p)
    body = io.open(notes_p, encoding="utf-8").read()
    assets = sorted(
        n for n in os.listdir(rel_dir)
        if n.lower().endswith(SUFFIXES)
    )
    if not assets:
        raise SystemExit("发布目录里没有安装包：%s" % rel_dir)
    entry = {
        "tag_name": tag,
        "name": "%s 版本说明" % tag,
        "body": body,
        "draft": False,
        "prerelease": False,
        "assets": [{"name": n} for n in assets],
    }
    old = []
    if os.path.isfile(MANIFEST):
        try:
            old = json.load(io.open(MANIFEST, encoding="utf-8"))
            if not isinstance(old, list):
                old = []
        except Exception:
            old = []
    items = [r for r in old if isinstance(r, dict) and r.get("tag_name") != tag]
    items.append(entry)
    items.sort(key=lambda r: _ver(r.get("tag_name", "")), reverse=True)
    items = items[:KEEP]
    with io.open(MANIFEST, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(items, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("update-manifest.json 已更新：%s（共 %d 个版本，%d 个附件）" % (tag, len(items), len(assets)))


def rebuild():
    """用 release/* 下的 RELEASE-NOTES.md 重建全部历史版本（版本列表以实际存在的为准）。"""
    rel = os.path.join(ROOT, "release")
    items = []
    for tag in os.listdir(rel):
        d = os.path.join(rel, tag)
        if not tag.startswith("v") or not os.path.isdir(d):
            continue
        assets = sorted(n for n in os.listdir(d) if n.lower().endswith(SUFFIXES))
        if not assets:
            continue
        notes_p = os.path.join(d, "RELEASE-NOTES.md")
        body = io.open(notes_p, encoding="utf-8").read() if os.path.isfile(notes_p) else ""
        items.append({
            "tag_name": tag,
            "name": "%s 版本说明" % tag,
            "body": body,
            "draft": False,
            "prerelease": False,
            "assets": [{"name": n} for n in assets],
        })
    items.sort(key=lambda r: _ver(r.get("tag_name", "")), reverse=True)
    items = items[:KEEP]
    with io.open(MANIFEST, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(items, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("update-manifest.json 已重建：共 %d 个版本（最新 %s）" % (
        len(items), items[0]["tag_name"] if items else "(空)"))


def check():
    v = _version()
    if not os.path.isfile(MANIFEST):
        print("缺少 update-manifest.json；请先运行 python dev/update_manifest.py v%s" % v)
        return 1
    try:
        items = json.load(io.open(MANIFEST, encoding="utf-8"))
    except Exception as e:
        print("update-manifest.json 解析失败：%s" % e)
        return 1
    if not isinstance(items, list) or not items:
        print("update-manifest.json 为空")
        return 1
    latest = max(items, key=lambda r: _ver(r.get("tag_name", "")))
    tag = latest.get("tag_name", "")
    if _ver(tag) != _ver(v) or tag != "v" + v:
        print("update-manifest.json 最新版本 %s 与 VERSION %s 不一致；先跑 python dev/update_manifest.py v%s" % (tag, v, v))
        return 1
    if not (latest.get("body") or "").strip():
        print("update-manifest.json 最新版本缺少发布说明 body")
        return 1
    names = [a.get("name", "") for a in (latest.get("assets") or []) if isinstance(a, dict)]
    have = {os.path.splitext(n)[1].lower() for n in names}
    if not all(s in have for s in SUFFIXES):
        print("update-manifest.json 最新版本附件不全：%s" % names)
        return 1
    print("update-manifest.json 校验通过：%s（%d 个附件）" % (tag, len(names)))
    return 0


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if args[0] == "--check":
        return check()
    if args[0] == "--rebuild":
        rebuild()
        return 0
    build(args[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
