# -*- coding: utf-8 -*-
"""把当前版本的安装包与模型包发布到 CNB（cnb.cool）与 AtomGit（atomgit.com）。

用法：
    python dev/publish_mirrors.py --tag v1.4.12.18
    python dev/publish_mirrors.py --model            # 只发模型预发布（或与 --tag 同跑）
    python dev/publish_mirrors.py --check --tag v1.4.12.18

凭据只从本机读取，不入库：~/.cnb_token、~/.atomgit_token。
流程：确保 Release 存在 → 逐个上传附件（带重试）→ 复查附件齐全并打印直链。
"""
import argparse
import hashlib
import io
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CNB_REPO = "neurotracee/pdf-privacy-masker"
ATOMGIT_REPO = "neurotracee/pdf-privacy-masker"
CNB_API = "https://api.cnb.cool/" + CNB_REPO
ATOMGIT_API = "https://api.atomgit.com/api/v5/repos/" + ATOMGIT_REPO
MODEL_TAG = "ocr-model-ppocrv6-small-20261221"
MODEL_FILE = "ppocrv6_small_handwrite.zip"
MODEL_NAME = "手写增强模型包 PP-OCRv6_small（实验）"
MODEL_BODY = """手写体增强（实验）模型包：PP-OCRv6_small 检测 + 识别（ONNX，PaddlePaddle 官方发布权重）。

- 内容：det.onnx + rec.onnx + dict.txt + 许可证与来源说明，压缩包约 24.9 MB
- 用途：桌面端 / 安卓端「手写体增强（实验）」按需下载后本机离线运行，不上传文档
- 许可：Apache-2.0；来源：PaddlePaddle 官方 Hugging Face 仓库的 ONNX 版本
- 压缩包 SHA256：f2a142be8d0cd23da22138f5d8f5a9c7806472943d1987dd347a066534a755a7

本 Release 仅存放模型附件，不是应用安装包版本。"""


def _read_token(name):
    p = os.path.join(os.path.expanduser("~"), name)
    with io.open(p, encoding="utf-8") as fh:
        tok = fh.read().strip()
    if not tok:
        raise RuntimeError("令牌文件为空：%s" % p)
    return tok


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _http(url, method="GET", data=None, headers=None, timeout=60, retries=3, no_proxy=True):
    handlers = []
    if no_proxy:
        handlers.append(urllib.request.ProxyHandler({}))
    opener = urllib.request.build_opener(*handlers)
    last = None
    for i in range(max(1, retries)):
        try:
            h = dict(headers or {})
            body = data
            if isinstance(data, (dict, list)):
                body = json.dumps(data, ensure_ascii=False).encode("utf-8")
                h.setdefault("Content-Type", "application/json")
            req = urllib.request.Request(url, data=body, method=method, headers=h)
            with opener.open(req, timeout=timeout) as r:
                return r.status, r.read(), dict(r.headers)
        except urllib.error.HTTPError as e:
            try:
                b = e.read()
            except Exception:
                b = b""
            if e.code in (400, 401, 403, 404, 405):
                return e.code, b, dict(e.headers or {})
            last = "HTTP %s %s" % (e.code, b[:160])
        except Exception as e:  # noqa: BLE001
            last = "%s: %s" % (type(e).__name__, e)
        if i + 1 < retries:
            time.sleep(2 + i)
    raise RuntimeError("%s %s 失败：%s" % (method, url, last))


# ---------------------------------------------------------------- CNB

def cnb_headers(tok):
    return {"Authorization": "Bearer " + tok, "Accept": "application/json",
            "Content-Type": "application/json"}


def cnb_get_release(tok, tag):
    url = CNB_API + "/-/releases/tags/" + urllib.parse.quote(tag)
    st, b, _ = _http(url, headers=cnb_headers(tok))
    if st == 200:
        return json.loads(b.decode("utf-8", "replace"))
    if st == 404:
        return None
    raise RuntimeError("CNB 查询 Release %s 失败：HTTP %s %s" % (tag, st, b[:160]))


def cnb_ensure_release(tok, tag, name, body, prerelease=False):
    rel = cnb_get_release(tok, tag)
    if rel:
        print("  CNB Release 已存在：%s（id=%s）" % (tag, rel.get("id")))
        return rel
    payload = {
        "tag_name": tag, "name": name, "body": body,
        "target_commitish": "main", "prerelease": bool(prerelease),
        "make_latest": "false" if prerelease else "true",
    }
    st, b, _ = _http(CNB_API + "/-/releases", "POST", payload, headers=cnb_headers(tok))
    if st not in (200, 201):
        raise RuntimeError("CNB 创建 Release %s 失败：HTTP %s %s" % (tag, st, b[:200]))
    rel = json.loads(b.decode("utf-8", "replace"))
    print("  CNB Release 已创建：%s（id=%s）" % (tag, rel.get("id")))
    return rel


def cnb_upload(tok, rel, tag, path, overwrite=True):
    rid = rel["id"]
    name = os.path.basename(path)
    size = os.path.getsize(path)
    url = "%s/-/releases/%s/asset-upload-url" % (CNB_API, rid)
    payload = {"asset_name": name, "size": size, "overwrite": bool(overwrite), "ttl": 0}
    st, b, _ = _http(url, "POST", payload, headers=cnb_headers(tok))
    if st not in (200, 201):
        raise RuntimeError("CNB 取上传地址失败（%s）：HTTP %s %s" % (name, st, b[:200]))
    obj = json.loads(b.decode("utf-8", "replace"))
    up = obj.get("upload_url")
    verify = obj.get("verify_url")
    if not up or not verify:
        raise RuntimeError("CNB 上传地址返回不完整：%s" % str(obj)[:200])
    with open(path, "rb") as fh:
        data = fh.read()
    st, b, _ = _http(up, "PUT", data, headers={"Content-Type": "application/octet-stream"},
                     timeout=600, retries=2)
    if st not in (200, 201, 204):
        raise RuntimeError("CNB 上传失败（%s）：HTTP %s %s" % (name, st, b[:160]))
    vurl = verify if verify.startswith("http") else "https://api.cnb.cool" + verify
    st, b, _ = _http(vurl, "POST", {}, headers=cnb_headers(tok), timeout=120)
    if st not in (200, 201, 204):
        raise RuntimeError("CNB 确认上传失败（%s）：HTTP %s %s" % (name, st, b[:160]))
    print("  CNB 已上传：%s（%d 字节）" % (name, size))


def cnb_verify(tok, tag, names):
    rel = cnb_get_release(tok, tag) or {}
    got = {a.get("name"): a.get("size") for a in (rel.get("assets") or [])}
    missing = [n for n in names if n not in got]
    if missing:
        raise RuntimeError("CNB %s 缺少附件：%s" % (tag, missing))
    print("  CNB %s 附件齐全：%s" % (tag, [(n, got[n]) for n in names]))
    return rel


# ---------------------------------------------------------------- AtomGit

def ag_headers(tok):
    return {"PRIVATE-TOKEN": tok, "Accept": "application/json"}


def ag_get_release(tok, tag):
    url = ATOMGIT_API + "/releases/tags/" + urllib.parse.quote(tag)
    st, b, _ = _http(url, headers=ag_headers(tok), retries=5)
    if st == 200:
        return json.loads(b.decode("utf-8", "replace"))
    if st == 404:
        return None
    raise RuntimeError("AtomGit 查询 Release %s 失败：HTTP %s %s" % (tag, st, b[:160]))


def ag_ensure_release(tok, tag, name, body, prerelease=False):
    rel = ag_get_release(tok, tag)
    if rel:
        print("  AtomGit Release 已存在：%s" % tag)
        return rel
    payload = {"tag_name": tag, "name": name, "body": body,
               "target_commitish": "main", "prerelease": bool(prerelease)}
    st, b, _ = _http(ATOMGIT_API + "/releases", "POST", payload,
                     headers=ag_headers(tok), retries=5)
    if st not in (200, 201):
        raise RuntimeError("AtomGit 创建 Release %s 失败：HTTP %s %s" % (tag, st, b[:200]))
    rel = json.loads(b.decode("utf-8", "replace"))
    print("  AtomGit Release 已创建：%s" % tag)
    return rel


def ag_upload(tok, tag, rel, path):
    name = os.path.basename(path)
    have = {a.get("name") for a in (rel.get("assets") or [])}
    if name in have:
        print("  AtomGit 已存在同名附件，跳过：%s" % name)
        return
    url = (ATOMGIT_API + "/releases/" + urllib.parse.quote(tag) +
           "/upload_url?file_name=" + urllib.parse.quote(name))
    st, b, _ = _http(url, headers=ag_headers(tok), retries=5)
    if st != 200:
        raise RuntimeError("AtomGit 取上传地址失败（%s）：HTTP %s %s" % (name, st, b[:200]))
    obj = json.loads(b.decode("utf-8", "replace"))
    up = obj.get("url")
    hdrs = obj.get("headers") or {}
    if not up:
        raise RuntimeError("AtomGit 上传地址返回不完整：%s" % str(obj)[:200])
    with open(path, "rb") as fh:
        data = fh.read()
    st, b, _ = _http(up, "PUT", data, headers=hdrs, timeout=600, retries=2)
    if st not in (200, 201, 204):
        raise RuntimeError("AtomGit 上传失败（%s）：HTTP %s %s" % (name, st, b[:160]))
    print("  AtomGit 已上传：%s（%d 字节）" % (name, len(data)))


def ag_verify(tok, tag, names):
    rel = ag_get_release(tok, tag) or {}
    got = {a.get("name") for a in (rel.get("assets") or [])}
    missing = [n for n in names if n not in got]
    if missing:
        raise RuntimeError("AtomGit %s 缺少附件：%s" % (tag, missing))
    print("  AtomGit %s 附件齐全：%s" % (tag, names))
    return rel


# ---------------------------------------------------------------- 主流程

def app_assets(tag):
    rel_dir = os.path.join(ROOT, "release", tag)
    names = sorted(n for n in os.listdir(rel_dir)
                   if n.lower().endswith((".exe", ".msix", ".appimage", ".apk", ".zip")))
    files = []
    for n in names:
        p = os.path.join(rel_dir, n)
        files.append(p)
        if n.lower().endswith(".appimage"):
            linux = os.path.join(rel_dir, "SHA256SUMS-linux.txt")
            if os.path.isfile(linux):
                files.append(linux)
    sums = os.path.join(rel_dir, "SHA256SUMS.txt")
    if os.path.isfile(sums):
        files.append(sums)
    return files


def model_zip(arg_path=None):
    cands = [arg_path] if arg_path else []
    cands += [
        os.path.join(ROOT, "release", MODEL_TAG, MODEL_FILE),
        r"D:\_zip_archive" + os.sep + MODEL_FILE,
    ]
    for p in cands:
        if p and os.path.isfile(p):
            return p
    raise RuntimeError("找不到模型包 %s，请用 --model-zip 指定" % MODEL_FILE)


def ag_publish_manifest(tok):
    """把仓库根目录 update-manifest.json 挂到 AtomGit 固定 tag 的 Release 附件上。"""
    manifest = os.path.join(ROOT, "update-manifest.json")
    if not os.path.isfile(manifest):
        raise RuntimeError("缺少 update-manifest.json")
    tag = "update-manifest"
    st, b, _ = _http(ATOMGIT_API + "/tags/" + tag, "DELETE",
                     headers=ag_headers(tok), retries=6)
    print("  AtomGit 清理旧清单 tag %s：HTTP %s" % (tag, st))
    rel = ag_ensure_release(
        tok, tag, "更新清单（自动维护）",
        "本 Release 仅存放客户端更新检查清单 update-manifest.json（自动维护，请勿手动修改）。",
        prerelease=True,
    )
    ag_upload(tok, tag, rel, manifest)
    # 匿名验证 CDN 可读
    url = ("https://atomgit.com/neurotracee/pdf-privacy-masker/releases/download/%s/"
           "update-manifest.json" % tag)
    last = ""
    for i in range(6):
        try:
            st, body, _ = _http(url, timeout=30, retries=1)
            if st == 200 and body.strip().startswith(b"["):
                print("  AtomGit 清单附件匿名可读（%d 字节）" % len(body))
                return
            last = "HTTP %s %s" % (st, body[:80])
        except Exception as e:  # noqa: BLE001
            last = str(e)
        time.sleep(2)
    raise RuntimeError("AtomGit 清单附件匿名校验失败：%s" % last)


def publish(tag, cnb_tok, ag_tok, do_cnb=True, do_ag=True, do_model=False, model_zip_path=None):
    if do_ag:
        print("== 刷新 AtomGit 更新清单附件 ==")
        ag_publish_manifest(ag_tok)
    if tag:
        notes = io.open(os.path.join(ROOT, "release", tag, "RELEASE-NOTES.md"),
                        encoding="utf-8").read()
        files = app_assets(tag)
        title = "%s 版本说明" % tag
        print("== 发布应用版本 %s（%d 个附件）==" % (tag, len(files)))
        if do_cnb:
            rel = cnb_ensure_release(cnb_tok, tag, title, notes, prerelease=False)
            for f in files:
                cnb_upload(cnb_tok, rel, tag, f)
            cnb_verify(cnb_tok, tag, [os.path.basename(f) for f in files])
        if do_ag:
            rel = ag_ensure_release(ag_tok, tag, title, notes, prerelease=False)
            for f in files:
                ag_upload(ag_tok, tag, rel, f)
            ag_verify(ag_tok, tag, [os.path.basename(f) for f in files])
    if do_model:
        path = model_zip(model_zip_path)
        names = [MODEL_FILE]
        print("== 发布模型预发布 %s（%s）==" % (MODEL_TAG, path))
        if do_cnb:
            rel = cnb_ensure_release(cnb_tok, MODEL_TAG, MODEL_NAME, MODEL_BODY, prerelease=True)
            cnb_upload(cnb_tok, rel, MODEL_TAG, path, overwrite=True)
            cnb_verify(cnb_tok, MODEL_TAG, names)
        if do_ag:
            rel = ag_ensure_release(ag_tok, MODEL_TAG, MODEL_NAME, MODEL_BODY, prerelease=True)
            ag_upload(ag_tok, MODEL_TAG, rel, path)
            for _ in range(5):
                try:
                    ag_verify(ag_tok, MODEL_TAG, names)
                    break
                except RuntimeError:
                    time.sleep(2)
            else:
                ag_verify(ag_tok, MODEL_TAG, names)


def check(tag, do_cnb, do_ag, do_model):
    ok = True
    if tag:
        files = [os.path.basename(f) for f in app_assets(tag)]
        for name, func, tok in (
            ("CNB", cnb_verify, _read_token(".cnb_token")),
            ("AtomGit", ag_verify, _read_token(".atomgit_token")),
        ):
            if (name == "CNB" and not do_cnb) or (name == "AtomGit" and not do_ag):
                continue
            try:
                func(tok, tag, files)
            except Exception as e:  # noqa: BLE001
                ok = False
                print("  [FAIL] %s %s：%s" % (name, tag, e))
    if do_model:
        for name, func, tok in (
            ("CNB", cnb_verify, _read_token(".cnb_token")),
            ("AtomGit", ag_verify, _read_token(".atomgit_token")),
        ):
            if (name == "CNB" and not do_cnb) or (name == "AtomGit" and not do_ag):
                continue
            try:
                func(tok, MODEL_TAG, [MODEL_FILE])
            except Exception as e:  # noqa: BLE001
                ok = False
                print("  [FAIL] %s %s：%s" % (name, MODEL_TAG, e))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description="发布到 CNB 与 AtomGit Release")
    ap.add_argument("--tag", default="", help="应用版本 tag，如 v1.4.12.18")
    ap.add_argument("--model", action="store_true", help="同时发布模型预发布 Release")
    ap.add_argument("--model-zip", default="", help="模型 zip 路径（默认按已知位置查找）")
    ap.add_argument("--skip-cnb", action="store_true")
    ap.add_argument("--skip-atomgit", action="store_true")
    ap.add_argument("--check", action="store_true", help="只校验附件齐全，不上传")
    args = ap.parse_args()
    do_cnb = not args.skip_cnb
    do_ag = not args.skip_atomgit
    if args.check:
        return check(args.tag, do_cnb, do_ag, args.model)
    cnb_tok = _read_token(".cnb_token") if do_cnb else ""
    ag_tok = _read_token(".atomgit_token") if do_ag else ""
    publish(args.tag, cnb_tok, ag_tok, do_cnb, do_ag, args.model, args.model_zip)
    return 0


if __name__ == "__main__":
    sys.exit(main())
