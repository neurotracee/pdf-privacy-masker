# -*- coding: utf-8 -*-
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 项目创作时为初中生
#
# This file is part of PDF 隐私打码工具 (PDF Privacy Masker) and is distributed
# under the GNU Affero General Public License v3.0 or later. See LICENSE.

"""检查更新：四源通道（Gitee / CNB / AtomGit / GitHub）。

安全约定（v1.4.3 起）
----------------------
1. **不再放宽证书校验。** 早期版本在直连失败时会用 ``ssl.CERT_NONE`` 再试一次，
   那等于放弃证书验证：一旦链路上有人做中间人，返回的 JSON 就能把「下载地址」
   换成任意站点。现在只有严格校验一条路，失败就如实报错。
2. **下载地址必须落在白名单域名内。** 即使 API 返回被污染（镜像站、DNS 污染、
   上游被接管），也不会把用户送到陌生域名去下载安装包。
3. 全程只读公开的版本号，不上传任何本地内容。

通道选择（v1.4.12.17 起：多维综合判定，默认国内优先）
----------------------------------------------------
用户在设置里可以自己指定更新源（gitee / cnb / atomgit / github），也可以留在「自动」：
默认国内优先（Gitee），再按四个维度加权评分——系统语言、系统地区、
时区（UTC+8 为主）、公网 IP 归属（只查国家/地区，12 小时缓存），
任一维度取不到记 0 分，全部取不到仍默认 Gitee。只有多维信号综合指向海外
（总分 < 1）才把 GitHub 放第一顺位。指定的（或自动选中的）通道连不上时，
会自动换另一个再试——不会因为选错源就彻底查不了更新。
下载地址同样按这个优先级排序：国内环境 Gitee 在前，海外环境 GitHub 在前。

容错（v1.4.9 起）
------------------
同一个通道要试满几轮才认定「挂了」：首选通道 3 轮、备用 2 轮，每轮都先走系统
代理再直连，轮间稍等。只试一两次就跳 GitHub 是不对的——国内 GitHub 通常更差。
**接口限流（403/429）不算连不上**，不重试，直接换通道，但下载地址仍然优先给
Gitee：限流的是 API，附件不在这条接口上。

下载地址
--------
Gitee 的 `/releases/download/<tag>/<文件名>` 和 GitHub 写法一致（会 302 到
attach_files）。所以即使这一版是从 GitHub 查到的，只要 Gitee 上同名附件还在，
下载就指回 Gitee——国内 GitHub 的资产 CDN 基本下不动，「查得到、下不了」就出在这。

系统语言问不出来时（ctypes 被拦、locale 异常等）一律按中文用户处理，
默认走 Gitee：宁可让海外用户多等一下，也不让国内用户卡在连不上的 GitHub 上。
"""

import json
import os
import re
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

def make_ssl_context():
    """严格校验证书的 SSLContext；优先用 certifi 的 CA 包。

    macOS 上 PyInstaller 冻结环境里的 Python 默认不读系统钥匙串，
    ``ssl.create_default_context()`` 会因为没有根证书直接报
    CERTIFICATE_VERIFY_FAILED（用户实测）。这里优先加载随包携带的 certifi，
    再退回系统默认证书库；都不行时仍返回默认 context（保持严格校验）。
    """
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        pass
    ctx = make_ssl_context()
    try:
        if ctx.cert_store_stats().get("x509_ca", 0) > 0:
            return ctx
    except Exception:
        pass
    for _p in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt",
               "/usr/local/etc/openssl/cert.pem"):
        if os.path.isfile(_p):
            try:
                return ssl.create_default_context(cafile=_p)
            except Exception:
                continue
    return ctx


def is_cert_error(exc):
    """判断异常是不是证书校验失败（用于下载模型时退回 SHA256 兜底）。"""
    txt = str(exc)
    if "CERTIFICATE_VERIFY_FAILED" in txt or "certificate verify failed" in txt:
        return True
    cur = exc
    for _ in range(5):
        if isinstance(cur, ssl.SSLCertVerificationError):
            return True
        cur = getattr(cur, "reason", None) or getattr(cur, "__cause__", None)
        if cur is None:
            break
    return False


GITHUB_REPO = "neurotracee/pdf-privacy-masker"
GITEE_REPO = "bio234/pdf-privacy-masker"

GITHUB_API = "https://api.github.com/repos/%s/releases?per_page=20" % GITHUB_REPO
GITEE_API = "https://gitee.com/api/v5/repos/%s/releases?per_page=20" % GITEE_REPO
GITHUB_PAGE = "https://github.com/%s/releases/latest" % GITHUB_REPO
GITEE_PAGE = "https://gitee.com/%s/releases/latest" % GITEE_REPO

# Gitee 的固定下载地址格式，和 GitHub 一个样：/releases/download/<tag>/<文件名>
# （会 302 到 attach_files/<id>）。有了它，即使这一版是从 GitHub 查到的，
# 也能把下载指回 Gitee——国内 GitHub 的 CDN 基本下不动，Gitee 反而快。
GITEE_DL = "https://gitee.com/%s/releases/download/%%s/%%s" % GITEE_REPO
GITHUB_DL = "https://github.com/%s/releases/download/%%s/%%s" % GITHUB_REPO

# 国内镜像补充：CNB 与 AtomGit（v1.4.12.18 起）。更新检查读两份仓库里的
# update-manifest.json（匿名可读，不依赖需登录的 API），附件直接从各自 Release 下载。
CNB_REPO = "neurotracee/pdf-privacy-masker"
ATOMGIT_REPO = "neurotracee/pdf-privacy-masker"
CNB_REPO_PAGE = "https://cnb.cool/%s/-/releases" % CNB_REPO
ATOMGIT_REPO_PAGE = "https://atomgit.com/%s/releases" % ATOMGIT_REPO
CNB_MANIFEST_URL = "https://cnb.cool/%s/-/git/raw/main/update-manifest.json" % CNB_REPO
# AtomGit 的 raw 预览只开放 README/LICENSE 等白名单文件，不能用 raw 读清单；
# 改挂在一个固定 tag（update-manifest）的 Release 附件上，地址稳定、匿名可下载。
ATOMGIT_MANIFEST_TAG = "update-manifest"
ATOMGIT_MANIFEST_URL = ("https://atomgit.com/%s/releases/download/%s/update-manifest.json"
                        % (ATOMGIT_REPO, ATOMGIT_MANIFEST_TAG))
CNB_DL = "https://cnb.cool/%s/-/releases/download/%%s/%%s" % CNB_REPO
ATOMGIT_DL = "https://atomgit.com/%s/releases/download/%%s/%%s" % ATOMGIT_REPO
# 四个下载源的附件地址模板（按 key 排序，不依赖 order 的字典顺序）
MIRROR_DL = {
    "gitee": GITEE_DL,
    "cnb": CNB_DL,
    "atomgit": ATOMGIT_DL,
    "github": GITHUB_DL,
}

UPDATE_TIMEOUT = 10      # 秒；单次请求上限。
                         # 原来是 8 秒，移动网络/首次解析常常刚过线就被判死，
                         # 于是「默认 Gitee」悄悄变成了 GitHub。

# 容错：同一个通道要多试几轮再换人。
# 早先一个通道只试两次（代理一次、直连一次）就下结论，结果 Gitee 偶尔一次
# 抖动就被判死、直接跳到 GitHub——而 GitHub 在国内往往更连不上。
# 现在首选通道给 3 轮，备用通道 2 轮；每轮都不超过 CHANNEL_BUDGET 的剩余时间。
CHANNEL_TRIES = 3           # 首选通道最多试几轮
CHANNEL_TRIES_FALLBACK = 2  # 备用通道：够了，别让用户干等
RETRY_PAUSE = (0.5, 1.2)    # 轮与轮之间歇多久（秒）；用完就取最后一个
CHANNEL_BUDGET = 24.0       # 单个通道累计最多花多久（秒）

# 翻页：一次只取一页会漏掉最新版。Gitee 的 releases 列表是**旧→新**排的，
# 发满 20 个版本以后，per_page=20 的第一页末尾只到第 20 个版本——用户看到的
# 「最新版」会停在几个月前，永远等不到更新提示（2026-11 实际踩到：有 26 个
# 版本，却只查到 1.4.8.0）。GitHub 是新的在前，第一页就够，但多翻一页也无妨。
API_PER_PAGE = 20           # 与上面 API 地址里的 per_page 保持一致
API_MAX_PAGES = 5           # 最多翻 5 页（100 个版本）；再往上不会更慢了

# 允许的下载域名：GitHub 的发布资产走 objects./release-assets. 两个 CDN，
# Gitee 的附件走 gitee.com 自身。其余域名一律不接受。
ALLOWED_HOSTS = (
    "github.com",
    "objects.githubusercontent.com",
    "release-assets.githubusercontent.com",
    "codeload.github.com",
    "gitee.com",
    # Gitee 的附件会 302 到自己的 CDN，不放行的话国内下载反而会被白名单挡住
    "giteeusercontent.com",
    # CNB 与 AtomGit 的公开镜像（下载会 302 到各自 CDN；清单走各自 raw 域名）
    "cnb.cool",
    "atomgit.com",
    "raw.atomgit.com",
)


def allowed_download(url):
    """下载地址是否可信：协议必须是 https，域名必须在白名单里（含其子域）。"""
    try:
        u = urllib.parse.urlparse(url or "")
        host = (u.hostname or "").lower()
    except Exception:
        return False
    if u.scheme not in ("https", ""):
        return False
    if not host:
        return False
    return any(host == h or host.endswith("." + h) for h in ALLOWED_HOSTS)


# ---------------------------------------------------------------- 版本号工具

# 版本号统一四段：主.次.修订.小版本（例：1.4.6.1）。老的三段版本号（1.4.6）
# 在这里补 0 变成 (1,4,6,0)，与 1.4.6.0 视为同一版，历史 Release 照旧能比。
VER_SEG = 4

# 两个平台各自的安装包后缀。用来判断「这一版到底给谁发了包」：只发了一端时，
# 另一端不该看到更新提示（Windows 与安卓的版本号是各自独立的，允许不同步）。
PLATFORM_SUFFIXES = (".exe", ".apk", ".appimage", ".zip")


def ver_tuple(text):
    """把 v1.4.6.1 / 1.4.7 / 1.4.6.1-beta 之类统一成 (1,4,7,0)，取不出数字返回 None。"""
    nums = re.findall(r"\d+", text or "")
    if not nums:
        return None
    t = [int(x) for x in nums[:VER_SEG]]
    while len(t) < VER_SEG:
        t.append(0)
    return tuple(t)


def ver_text(t):
    """(1,4,7,0) → "1.4.6.1"。界面和弹窗显示版本号都走这里，避免手写格式。"""
    return ".".join(str(x) for x in t)


def asset_ver(name):
    """从文件名里抠版本：PDFPrivacyMasker-1.4.6.1.exe → (1,4,7,0)。"""
    m = re.search(r"(\d+\.\d+(?:\.\d+){0,2})", name or "")
    return ver_tuple(m.group(1)) if m else None


STRONG_RE = re.compile(
    r"^[ \t]*(?:更新级别\s*[：:]\s*强烈建议|<!--\s*update\s*:\s*force\s*-->)",
    re.I | re.M)


def update_strong(body):
    """发布正文里的更新级别：True 表示「强烈建议」更新。

    只有两档，都只是建议，用户永远能关掉：
      1. 正文里有一行「更新级别：强烈建议」（普通建议写「更新级别：建议」或不写）
      2. 早期版本用过的隐藏注释 <!-- update:force -->，现在降级成「强烈建议」
    正文里单独出现「强烈建议」几个字不算，避免说明文字被误判。
    """
    return bool(STRONG_RE.search(body or ""))


# ------------------------------------------------------- 发布正文 → 弹窗文案
#
# 发布页正文是我们自己写的 Markdown，格式约定（v1.4.4 起）：
#
#   更新级别：建议
#   > **一句话**：不超过 100 字，只说最关键的那几条
#   ## 1. 修复：xxx（Windows）
#   ## 2. 修复：xxx（安卓）
#
# 弹窗里先给那句摘要，再把各条目按 Windows / 安卓 归类列出来，
# 末尾写「具体详见 Release 页面」。解析只做保守的兜底：
# 找不到摘要标记就取正文第一段，找不到小标题就不给详细——
# 宁可少显示，也不要显示一堆 Markdown 记号。

_MD_HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
_MD_FENCE_LINE = re.compile(r"^\s*(`{3,}|~{3,})")
_BRIEF_MARK = re.compile(
    r"(?:一句话(?:结论|概括)?|一行概括|摘要|要点|"
    r"in\s+one\s+line|at\s+a\s+glance|tl;?dr|summary|highlight)",
    re.I)
_PLAT_TAIL = re.compile(r"[（(]\s*([^）)]{0,60}?)\s*[）)]\s*$")
_NAV_RE = re.compile(r"^\**[^\n]{0,12}\**\s*\|\s*\[", re.I)
# 「更新级别：建议」这类配置行不是摘要，别把它顶到弹窗顶上
_CONFIG_RE = re.compile(r"^(?:更新级别|更新说明|版本(?:说明)?|update\s*level|version)\s*[：:]", re.I)
# 只跳过「标题就是下载/校验/目录」这类章节。以前是「标题里出现 download 就跳过」，
# 结果「Fixed: Android downloads arrived as .apk.zip」这种正经修复条目被整条丢掉。
_SKIP_TITLE = re.compile(
    r"^(?:下载|校验|目录|附件|安装包(?:与|及|和)?(?:校验|下载|列表|清单)?[：:]?$|"
    r"packages?\s*(?:and|&)\s*checksums?\b|(?:downloads?|checksums?|contents)\b)", re.I)
# 升级提示类章节：讲的是「怎么升级 / 要不要手动下载」，不是这一版改了什么。
# 不能只看「标题里有下载」——那会把「修复：下载回来的包是 .zip」这种正经条目吞掉，
# 所以再要求「不含变更动词」才跳过。
# 注意别用光秃秃的「升级」：那会把「桌面端 PDF 内核升级至 PyMuPDF 2.3」这种真变更吞掉，
# 只认「如何升级 / 升级方法 / 升级提示」这类教人怎么装的章节标题。
_HINT_TITLE = re.compile(
    r"(?:手动下载|manual\s+download|如何升级|怎么升级|升级方法|升级步骤|升级说明|升级提示|升级指引|升级须知|"
    r"how\s+to\s+upgrad|upgrad(?:e|ing)\s+(?:guide|instructions?|steps?|notes?))", re.I)
_CHANGE_VERB = re.compile(
    r"(?:修复|新增|调整|优化|改进|移除|删除|变更|重写|fix|add|chang|improv|remov)", re.I)


def _is_hint_title(title):
    """升级/下载提示章节：含提示词、又不含任何变更动词。"""
    return bool(_HINT_TITLE.search(title)) and not _CHANGE_VERB.search(title)

MAX_BRIEF_ZH = 100        # 用户要求：一行摘要控制在 100 字以内
MAX_BRIEF_EN = 150        # 英文同样长度会更长，给 150 字符，读起来才不至于半句
MAX_ITEMS = 8             # 弹窗只列最关键的前几条，其余去发布页看
MAX_ITEM_CHARS = 360      # 单条正文上限，避免弹窗里一大坨字


_MD_IMG = re.compile(r"!\[([^\]]*)\]\(\s*([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\s*\)")
_HTML_IMG = re.compile(r"<img\b[^>]*>", re.I)
_ATTR_SRC = re.compile(r"""src\s*=\s*(?:"([^"]+)"|'([^']+)'|([^\s>]+))""", re.I)
_ATTR_ALT = re.compile(r"""alt\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)
MAX_IMAGES = 6


def _safe_img_url(u):
    u = (u or "").strip()
    if not u or len(u) > 600:
        return ""
    if not re.match(r"^https?://", u, re.I):
        return ""
    return u


def _images(text):
    """从一段 Markdown / HTML 里挑出可显示的图片（只收 http/https 外链）。

    支持 ``![alt](url)`` 与 ``<img src=... alt=...>``；去重保序、最多 6 张。
    加载失败由客户端给占位提示，这里只负责给出安全 URL，绝不把源码当文字显示。
    """
    out, seen = [], set()

    def add(url, alt):
        u = _safe_img_url(url)
        if not u or u in seen:
            return
        seen.add(u)
        out.append({"u": u, "a": (alt or "").strip()[:80]})

    for m in _MD_IMG.finditer(text or ""):
        add(m.group(2), m.group(1))
    for m in _HTML_IMG.finditer(text or ""):
        tag = m.group(0)
        sm = _ATTR_SRC.search(tag)
        if not sm:
            continue
        url = next((g for g in sm.groups() if g), "")
        am = _ATTR_ALT.search(tag)
        alt = next((g for g in am.groups() if g), "") if am else ""
        add(url, alt)
    return out[:MAX_IMAGES]


def _preamble_images(section):
    """第一个 ``## `` 条目标题之前的图片（摘要区的配图）。"""
    lines = (section or "").split("\n")
    chunk = []
    for ln in lines:
        if _MD_HEAD.match(ln.strip()) and ln.strip().startswith("## "):
            break
        chunk.append(ln)
    return _images("\n".join(chunk))


def _plain(text):
    """去掉 Markdown 记号，只留能直接显示的文字。

    反引号里的内容原样保留（`` `0512****1234` `` 这种打码示例不能被吃掉星号），
    加粗只按成对的 ``**…**`` 剥，孤零零的 ``****`` 不当记号处理。
    """
    s = text or ""
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    s = re.sub(r"`([^`]*)`", keep, s)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)          # 图片
    s = re.sub(r"<img\b[^>]*>", "", s, flags=re.I)        # HTML 图片（不把源码吐给用户）
    s = re.sub(r"</?(?:p|div|span|center|figure|figcaption|a|br|picture|source)\b[^>]*>",
               " ", s, flags=re.I)                       # 常见排版标签
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)      # 链接留文字
    s = re.sub(r"^\s*(?:>\s*)+", "", s)                 # 引用
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)              # 成对加粗
    s = re.sub(r"__(.+?)__", r"\1", s)
    s = re.sub(r"^\s*[-*+]\s+", "", s)                  # 列表符号
    s = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)
    return s.strip()


def _clip(text, limit):
    """截到 limit 以内，尽量在句号处断开，实在不行截断加省略号。"""
    s = (text or "").strip()
    if len(s) <= limit:
        return s
    head = s[:limit]
    cut = max(head.rfind(c) for c in "。！？；.!?;")
    if cut >= limit * 0.5:
        return head[:cut + 1]
    return head[:limit - 1].rstrip("，,、 ") + "…"


def split_lang(body):
    """把中英双语正文切成 (中文段, 英文段)。

    英文段的起点是第一个「完全不含汉字、且带 Release Notes / Release」的一级标题。
    没有这种标题时整篇按中文处理（英文段为空），弹窗就只用中文那份。
    """
    lines = (body or "").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    for i, ln in enumerate(lines):
        if not _MD_HEAD.match(ln) or not ln.startswith("# "):
            continue
        if re.search(r"[\u4e00-\u9fff]", ln):
            continue
        if re.search(r"release\s*notes?|what'?s\s*new", ln, re.I):
            return "\n".join(lines[:i]), "\n".join(lines[i:])
    return "\n".join(lines), ""


def _brief(section, limit):
    """那一行摘要。

    先找带标记的行（一句话 / TL;DR / Summary …），标记后面的文字就是摘要；
    没有标记时退回正文第一段话——作者偷懒也不会让弹窗空着。
    """
    lines = section.split("\n")
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if s.startswith("#"):
            if s.startswith("## "):
                break          # 已经进到条目正文，摘要区结束了
            continue           # 一级标题（# v1.4.4 版本说明）跳过
        if _NAV_RE.match(s) or _CONFIG_RE.match(_plain(s)):
            continue
        m = _BRIEF_MARK.search(s[:24])
        if m:
            # 标记后面常跟着「**：」，这些记号先剥掉，剩下的才是摘要正文
            cand = re.sub(r"^[\s*_]*[：:\-—.。]*[\s*_]*", "", s[m.end():])
            cand = _plain(cand)
            cand = re.sub(r"^[\s:：\-—.。*]+", "", cand)
            if len(cand) >= 8:
                return _clip(cand, limit)
    # 兜底：第一段正文（跳过标题、列表、导航、分隔线、代码块）
    para = []
    in_code = False
    for ln in lines:
        s = ln.strip()
        if _MD_FENCE_LINE.match(s):
            in_code = not in_code
            continue
        if in_code:
            continue
        if not s or s.startswith("#") or s.startswith("---") or s.startswith("|"):
            if para:
                break
            continue
        if s[0] in "-*>" or _NAV_RE.match(s) or _CONFIG_RE.match(_plain(s)):
            if para:
                break
            continue
        para.append(_plain(s))
        if s.endswith(("。", ".", "！", "!", "？", "?")) and sum(len(x) for x in para) > 30:
            break
    cand = " ".join(x for x in para if x)
    return _clip(cand, limit) if len(cand) >= 10 else ""


_RE_MAC = re.compile(r"\bmac\s*os\b|\bmacos\b|\bos\s*x\b|\bmac(?:book)?\b(?!\s*(?:地址|address))", re.I)
_RE_LINUX = re.compile(r"\blinux\b", re.I)
_RE_WIN = re.compile(r"\bwindows?\b|\bwin\s*(?:7|8|10|11)\b", re.I)


def _platform(title):
    """标题尾巴上的平台标注：``both`` / ``win`` / ``mac`` / ``linux`` / ``desktop`` / ``android`` / ``""``（未标注）。

    注意：「桌面端 / desktop」只表示桌面程序，不等于 Windows；具体是哪套桌面系统
    优先看尾巴里写明的平台，没写明再回看整条标题（如「macOS 实测问题修复（桌面端）」）。
    """
    m = _PLAT_TAIL.search(title)
    if not m:
        return ""
    tag = m.group(1).lower()
    has_and = ("安卓" in tag or "android" in tag or "手机" in tag)
    has_desk = ("桌面" in tag or "desktop" in tag or "pc" in tag)
    if has_and:
        # 「Windows + 安卓」这类同时覆盖桌面和手机的条目归「两端」
        if has_desk or any(r.search(tag) for r in (_RE_MAC, _RE_LINUX, _RE_WIN)):
            return "both"
        return "android"
    if "两端" in tag or "both" in tag:
        return "both"
    scan = tag
    has_mac = bool(_RE_MAC.search(scan))
    has_lin = bool(_RE_LINUX.search(scan))
    has_win = bool(_RE_WIN.search(scan))
    if not (has_mac or has_lin or has_win) and has_desk:
        # 只写了宽泛的「桌面端」：回看整条标题找具体系统，避免一股脑算成 Windows
        scan = title.lower()
        has_mac = bool(_RE_MAC.search(scan))
        has_lin = bool(_RE_LINUX.search(scan))
        has_win = bool(_RE_WIN.search(scan))
    desk = [x for x, f in (("win", has_win), ("mac", has_mac), ("linux", has_lin)) if f]
    if len(desk) == 1:
        return desk[0]
    if len(desk) > 1:
        return "desktop"
    if has_desk:
        return "desktop"
    return ""


def _items(section, limit_items=MAX_ITEMS):
    """把 ``## …`` 小标题拆成弹窗条目：[{t: 标题, p: 平台, b: [正文行]}]。"""
    items = []
    cur = None
    buf = []
    in_code = False

    def flush():
        if not cur:
            return
        body, used = [], 0
        for ln in buf:
            if not ln:
                continue
            left = MAX_ITEM_CHARS - used
            if left <= 20:
                break
            # 单段特别长（英文常见）时截断这一段，而不是把整条丢掉
            body.append(ln if len(ln) <= left else _clip(ln, left))
            used += min(len(ln), left)
        if body:
            cur["b"] = body
            items.append(cur)

    for raw in section.split("\n"):
        s = raw.rstrip()
        if _MD_FENCE_LINE.match(s):
            in_code = not in_code
            continue
        m = _MD_HEAD.match(s)
        if m and len(m.group(1)) <= 3 and not in_code:
            if len(m.group(1)) == 1:
                continue
            flush()
            title = _plain(m.group(2))
            plat = _platform(title)
            if plat:
                title = _PLAT_TAIL.sub("", title).strip()
            title = re.sub(r"^\d+\s*[.、)]\s*", "", title).strip()
            if not title or _SKIP_TITLE.match(title) or _is_hint_title(title):
                cur = None
                buf = []
                continue
            cur = {"t": title, "p": plat or "both"}
            buf = []
            continue
        if cur is None:
            continue
        if not s or s.startswith("---") or s.startswith("|"):
            continue
        if _NAV_RE.match(s.strip()) or _BRIEF_MARK.search(_plain(s)[:24]) and "：" in s[:28]:
            continue
        for im in _images(s):
            if len(cur.setdefault("im", [])) < MAX_IMAGES and all(
                    x["u"] != im["u"] for x in cur["im"]):
                cur["im"].append(im)
        line = _plain(s)
        if line:
            buf.append(line)
        if len(items) >= limit_items and not buf:
            break
    flush()
    return items[:limit_items]


def parse_digest(body, items=True):
    """发布正文 → 弹窗用的 ``{"brief": {zh,en}, "notes": {zh,en}}``。"""
    zh, en = split_lang(body)
    out = {"brief": {"zh": _brief(zh, MAX_BRIEF_ZH),
                     "en": _brief(en, MAX_BRIEF_EN) if en else ""},
           "notes": {"zh": [], "en": []}}
    if items:
        out["notes"]["zh"] = _items(zh)
        out["notes"]["en"] = _items(en) if en else []
    # 摘要区配图（仅在有图时出现，老正文结构不变）
    imgs_zh = _preamble_images(zh)
    imgs_en = _preamble_images(en) if en else []
    if imgs_zh or imgs_en:
        out["images"] = {"zh": imgs_zh, "en": imgs_en}
    return out


# ---------------------------------------------------------------- 通道定义

DOWNLOAD_SOURCES = ("gitee", "cnb", "atomgit", "github")


def _channels(prefer_gitee):
    """按优先顺序返回通道定义。

    ``prefer_gitee`` 可以是布尔值（True=国内四源顺序，False=海外四源顺序），
    也可以是源名列表（例如 ``source_order()`` 的结果，支持强制某个源排第一）。
    """
    defs = {
        "gitee": {"name": "gitee", "label": "Gitee", "api": GITEE_API, "page": GITEE_PAGE},
        "cnb": {"name": "cnb", "label": "CNB", "api": CNB_MANIFEST_URL, "page": CNB_REPO_PAGE,
                "manifest": True},
        "atomgit": {"name": "atomgit", "label": "AtomGit", "api": ATOMGIT_MANIFEST_URL,
                    "page": ATOMGIT_REPO_PAGE, "manifest": True},
        "github": {"name": "github", "label": "GitHub", "api": GITHUB_API, "page": GITHUB_PAGE},
    }
    if isinstance(prefer_gitee, (list, tuple)):
        return [defs[n] for n in prefer_gitee if n in defs]
    order = DOWNLOAD_SOURCES if prefer_gitee else ("github", "gitee", "cnb", "atomgit")
    return [defs[n] for n in order]


def system_lang_state():
    """系统界面语言：``"zh"`` / ``"other"`` / ``None``（问不出来）。

    做成三态是因为「判断失败」和「明确是外语系统」要区别对待：
    前者按中文用户兜底（默认 Gitee），后者才让 GitHub 优先。
    """
    if os.name == "nt":
        try:
            import ctypes
            langid = ctypes.windll.kernel32.GetUserDefaultUILanguage()
            # 0x0804 = zh-CN，0x0404 / 0x0C04 / 0x1404 = zh-TW / zh-HK / zh-MO
            return "zh" if (langid & 0x3FF) == 0x04 else "other"
        except Exception:
            return None
    for key in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        v = os.environ.get(key) or ""
        if v:
            return "zh" if v.lower().replace("-", "_").startswith("zh") else "other"
    try:
        import locale
        code = (locale.getdefaultlocale() or ("", ""))[0] or ""
        if not code:
            return None
        return "zh" if code.lower().startswith("zh") else "other"
    except Exception:
        return None


def system_is_chinese():
    """系统语言是不是中文。判断不出来按「是」处理（同一套兜底逻辑）。"""
    return system_lang_state() != "other"


def utc_offset_hours():
    """本机当前时区相对 UTC 的小时数；问不出来返回 None。"""
    try:
        import datetime
        off = datetime.datetime.now().astimezone().utcoffset()
        if off is None:
            return None
        return off.total_seconds() / 3600.0
    except Exception:
        return None


DOMESTIC_REGIONS = ("CN", "HK", "MO", "TW")
GEO_CACHE_TTL = 12 * 3600          # IP 归属缓存 12 小时：同一次上网环境不反复查
GEO_CACHE_FILE = "ip_geo.json"
_GEO_CACHE = {"state": None, "at": 0.0}
_GEO_LOCK = threading.Lock()


def _locale_region(v):
    """从 LANG / 系统语言写法里取国家或地区代码：zh_CN.UTF-8 → CN。"""
    v = (v or "").strip()
    if not v:
        return ""
    base = v.split(".")[0].split("@")[0]
    m = re.search(r"[_-]([A-Za-z]{2})$", base)
    return m.group(1).upper() if m else ""


def system_region_code():
    """用户系统地区（ISO 3166 两位大写）；问不出来返回空串。"""
    if os.name == "nt":
        try:
            import ctypes
            k32 = ctypes.windll.kernel32
            k32.GetUserGeoID.restype = ctypes.c_long
            k32.GetUserGeoID.argtypes = [ctypes.c_int]
            geoid = int(k32.GetUserGeoID(16))          # GEOCLASS_NATION
            if geoid and geoid != 0xFFFFFFFF and geoid != -1:
                buf = ctypes.create_unicode_buffer(16)
                n = k32.GetGeoInfoW(geoid, 4, buf, 16, 0)  # GEO_ISO2 = 4
                code = (buf.value or "").strip().upper() if n else ""
                if len(code) == 2 and code.isalpha():
                    return code
        except Exception:
            pass
    for key in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        code = _locale_region(os.environ.get(key))
        if code:
            return code
    try:
        import locale
        code = _locale_region(locale.getlocale()[0] or "")
        if code:
            return code
    except Exception:
        pass
    return ""


def _parse_ipip_text(text):
    """myip.ipip.net：『当前 IP：… 来自于：中国 山西 大同 移动』。"""
    if not text or "来自于" not in text:
        return None
    loc = text.split("来自于", 1)[1].lstrip("：: ").strip()
    if not loc:
        return None
    if "中国" in loc or any(k in loc for k in ("香港", "澳门", "台湾")):
        return "domestic"
    if any(k in loc for k in ("局域网", "保留", "未知", "内网")):
        return None
    return "foreign"


_DOMESTIC_MARKERS = (
    "中国", "北京", "天津", "上海", "重庆", "河北", "山西", "辽宁", "吉林",
    "黑龙江", "江苏", "浙江", "安徽", "福建", "江西", "山东", "河南", "湖北",
    "湖南", "广东", "海南", "四川", "贵州", "云南", "陕西", "甘肃", "青海",
    "台湾", "内蒙古", "广西", "西藏", "宁夏", "新疆", "香港", "澳门",
)


def _parse_pconline_text(text):
    """whois.pconline.com.cn/ipJson.jsp?json=true：{ip,pro,city,addr}。"""
    if not text:
        return None
    i = text.find("{")
    if i < 0:
        return None
    try:
        obj = json.loads(text[i:])
    except Exception:
        return None
    if not isinstance(obj, dict):
        return None
    loc = " ".join(str(obj.get(k) or "") for k in ("pro", "city", "addr")).strip()
    if not loc:
        return None
    if any(m in loc for m in _DOMESTIC_MARKERS):
        return "domestic"
    return "foreign"


def _geo_cache_path():
    d = (os.environ.get("PDFMASK_DATA_DIR") or "").strip()
    if not d:
        if os.name == "nt":
            base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
        elif sys.platform == "darwin":
            base = os.path.join(os.path.expanduser("~"), "Library", "Application Support")
        else:
            base = os.environ.get("XDG_DATA_HOME") or os.path.expanduser("~/.local/share")
        d = os.path.join(base, "PDFPrivacyMasker")
    return os.path.join(d, GEO_CACHE_FILE)


def _read_geo_cache():
    now = time.time()
    with _GEO_LOCK:
        if (_GEO_CACHE["state"] in ("domestic", "foreign")
                and now - float(_GEO_CACHE["at"] or 0) < GEO_CACHE_TTL):
            return _GEO_CACHE["state"]
    try:
        p = _geo_cache_path()
        with open(p, "r", encoding="utf-8") as fh:
            obj = json.load(fh)
        st = obj.get("state")
        at = float(obj.get("at") or 0)
        if st in ("domestic", "foreign") and 0 <= now - at < GEO_CACHE_TTL:
            with _GEO_LOCK:
                _GEO_CACHE.update({"state": st, "at": at})
            return st
    except Exception:
        pass
    return None


def _write_geo_cache(state):
    at = time.time()
    with _GEO_LOCK:
        _GEO_CACHE.update({"state": state, "at": at})
    try:
        p = _geo_cache_path()
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = p + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump({"state": state, "at": at}, fh)
        os.replace(tmp, p)
    except Exception:
        pass


def fetch_ip_country_state(timeout=1.6):
    """查公网 IP 归属地（只看国家/地区，不保存 IP）：'domestic'/'foreign'/None。

    只请求公开的国内归属查询服务，仅发送 IP 本身（任何联网请求都必然携带），
    不发送文档、文件名或任何本地数据；任一服务失败或判断不了都返回 None（记为 0 分），
    最终判定继续由其它维度决定，整体仍默认国内优先。
    """
    ctx = make_ssl_context()
    hdr = {"User-Agent": "PDFPrivacyMasker/geo"}
    try:
        req = urllib.request.Request("https://myip.ipip.net", headers=hdr)
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            st = _parse_ipip_text(r.read(4096).decode("utf-8", "replace"))
            if st:
                return st
    except Exception:
        pass
    try:
        req = urllib.request.Request(
            "https://whois.pconline.com.cn/ipJson.jsp?json=true",
            headers={"User-Agent": "Mozilla/5.0 (PDFPrivacyMasker/geo)",
                     "Referer": "https://www.pconline.com.cn/"})
        with urllib.request.urlopen(req, timeout=max(1.2, timeout * 0.8), context=ctx) as r:
            raw = r.read(8192)
        for enc in ("utf-8", "gbk"):
            try:
                st = _parse_pconline_text(raw.decode(enc))
                if st:
                    return st
            except Exception:
                continue
    except Exception:
        pass
    return None


def ip_country_state(probe=False):
    """IP 归属地判定：'domestic' / 'foreign' / None。

    缓存 12 小时；``probe=False`` 只读缓存（界面/同步路径绝不因等网络卡住），
    ``probe=True`` 才在缓存过期时联网查询一次。
    """
    st = _read_geo_cache()
    if st or not probe:
        return st
    st = fetch_ip_country_state()
    if st:
        _write_geo_cache(st)
    return st


def source_signals(probe=False):
    """收集下载源判定所需的四个维度：语言、地区、时区、IP 归属。"""
    return {
        "lang": system_lang_state(),
        "region": system_region_code(),
        "utc_offset": utc_offset_hours(),
        "ip": ip_country_state(probe=probe),
    }


def score_source_signals(lang=None, region=None, utc_offset=None, ip=None):
    """多维打分：分数 >= 1 判为国内网络环境（Gitee / 国内资源优先）。

    各维度独立加权，不把任何单一条件当铁证（避免「界面是英文」「时区设错」
    这类偶然因素把人带去连不上的下载源）：
      - 底分 +2：没有证据时默认国内优先，单一外语信号不足以翻到 GitHub；
      - 语言 zh +1 / 明确外语 -1；
      - 系统地区 CN/HK/MO/TW +2 / 明确其它地区 -1；
      - 时区 UTC+8 +2（UTC+7/+9 +1）/ 其它已知时区 -2；
      - IP 归属国内 +4 / 明确海外 -3；查询失败记 0（不影响其它维度）。
    典型结果：全海外信号 → GitHub；中文/东八区/国内 IP 任一强组合 → Gitee；
    海外时区 + 中文/中国地区 + 国内 IP → 仍 Gitee（中国用户在海外连 VPN 等）。
    """
    score = 2
    if lang == "zh":
        score += 1
    elif lang == "other":
        score -= 1
    r = (region or "").strip().upper()
    if r in DOMESTIC_REGIONS:
        score += 2
    elif r:
        score -= 1
    if utc_offset is not None:
        try:
            off = float(utc_offset)
        except Exception:
            off = None
        if off is not None:
            if abs(off - 8.0) < 0.01:
                score += 2
            elif abs(off - 7.0) < 0.01 or abs(off - 9.0) < 0.01:
                score += 1
            else:
                score -= 2
    if ip == "domestic":
        score += 4
    elif ip == "foreign":
        score -= 3
    return score


def prefer_gitee(ui_lang=None, probe=False):
    """默认是否优先国内资源（Gitee）。

    只看系统环境（语言 / 地区 / 时区 / IP 归属）的多维综合评分，不看界面语言。
    ``probe=True`` 时允许在缓存过期后查询一次 IP 归属；默认只读本地信号与缓存。
    """
    sig = source_signals(probe=probe)
    return score_source_signals(sig.get("lang"), sig.get("region"),
                                sig.get("utc_offset"), sig.get("ip")) >= 1


def forced_source(pref=None):
    """用户强制指定的源（gitee / cnb / atomgit / github）；auto/空/非法值返回 None。"""
    p = (pref or "auto").strip().lower()
    return p if p in DOWNLOAD_SOURCES else None


def resolve_source(pref=None, ui_lang=None, probe=False):
    """把设置里的 updateSource 解析成首选通道。

    ``pref`` 为 "auto" / 空 / 非法值时走四维环境判定（默认国内优先，返回 "gitee"/"github"）；
    显式指定 gitee / cnb / atomgit / github 时直接尊重用户选择。
    """
    p = forced_source(pref)
    if p:
        return p
    return "gitee" if prefer_gitee(ui_lang, probe=probe) else "github"


def source_order(pref=None, ui_lang=None, probe=False):
    """下载源优先级（四源）：

    - 国内环境（默认 auto）：Gitee → CNB → AtomGit → GitHub；
    - 综合判定海外（auto）：GitHub → Gitee → CNB → AtomGit；
    - 用户强制指定某个源：该源排第一，其余按 Gitee → CNB → AtomGit → GitHub 补位。
    """
    p = forced_source(pref)
    if p:
        return [p] + [x for x in DOWNLOAD_SOURCES if x != p]
    if prefer_gitee(ui_lang, probe=probe):
        return ["gitee", "cnb", "atomgit", "github"]
    return ["github", "gitee", "cnb", "atomgit"]


# ---------------------------------------------------------------- 网络

class RateLimited(Exception):
    """接口限流（Gitee / GitHub 匿名调用都有次数上限）。

    **它不是「连不上」。** 早先这里被当成普通网络错误：Gitee 明明通了、只是返回
    403（Rate Limit Exceeded），我们照样重试三轮、然后判它「挂了」跳到 GitHub。
    国内用移动网络的用户走的是运营商大内网，一个出口 IP 可能被很多设备共用，
    碰上这种情况并不稀奇——于是「默认 Gitee」看起来总在往 GitHub 跑。

    现在遇到限流：不重试（重试只会让限流更久），如实记一笔，直接换下一个通道；
    但**下载地址照样优先用 Gitee**——限流的是 API，附件不在那个接口上。
    """

    def __init__(self, label, code):
        super().__init__("%s HTTP %s" % (label, code))
        self.label = label
        self.code = code


def _fetch(api, user_agent, bypass_proxy=False, timeout=None):
    """严格证书校验的一次 GET。

    ``bypass_proxy`` 只影响「走不走系统代理」，不放松任何证书校验：
    有些机器的系统代理是残留的坏配置（指向一个已经不存在的端口），
    这时直连反而通——所以每一轮失败后都会再直连试一次。
    """
    ctx = make_ssl_context()
    req = urllib.request.Request(api, headers={
        "User-Agent": user_agent,
        "Accept": "application/vnd.github+json",
    })
    t = timeout if timeout and timeout > 0 else UPDATE_TIMEOUT
    try:
        if bypass_proxy:
            opener = urllib.request.build_opener(
                urllib.request.ProxyHandler({}),
                urllib.request.HTTPSHandler(context=ctx),
            )
            with opener.open(req, timeout=t) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        with urllib.request.urlopen(req, timeout=t, context=ctx) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        # 403 / 429 是限流，不是网络不通：换个代理重试也没有意义
        if e.code in (403, 429):
            raise RateLimited("", e.code)
        raise


def _fetch_with_retry(ch, user_agent, tries):
    """同一个通道多试几轮，每轮先按系统代理、再直连。

    为什么要多试：国内网络对 Gitee 也会有偶发抖动（一次 DNS 慢、一次 TLS 握手
    超时），只试一两次就换到 GitHub，等于把用户扔进更差的那条路。宁可多等一两秒。
    但也不能无限等：整个通道有 ``CHANNEL_BUDGET`` 秒的预算，超了就交给下一个通道。
    限流（403/429）不重试——越试锁得越久。
    """
    deadline = time.monotonic() + CHANNEL_BUDGET
    last = None
    for i in range(max(1, tries)):
        left = deadline - time.monotonic()
        if left <= 1.0:
            break
        t = min(UPDATE_TIMEOUT, max(3.0, left))
        for bypass in (False, True):
            try:
                return _fetch(ch["api"], user_agent, bypass_proxy=bypass, timeout=t)
            except RateLimited as e:
                raise RateLimited(ch["label"], e.code)
            except Exception as e:      # noqa: BLE001 —— 网络错误种类太多，留最后一个说
                last = e
        if i + 1 < tries:
            pause = RETRY_PAUSE[min(i, len(RETRY_PAUSE) - 1)]
            if time.monotonic() + pause >= deadline:
                break
            time.sleep(pause)
    raise last or RuntimeError("unreachable")


def _page_url(api, page):
    """给带查询串的 API 地址追加 ``&page=N``（第 1 页就是原地址）。"""
    if page <= 1:
        return api
    return "%s%spage=%d" % (api, "&" if "?" in api else "?", page)


def _fetch_releases(ch, user_agent, tries):
    """把一个通道的 releases 列表取全（必要时翻页）。

    第一页仍走 ``_fetch_with_retry``：它失败就等于这个通道失败，交回上层换人。
    第 2 页往后是**尽力而为**——能翻就翻，翻不动就用已经拿到的那些数据；
    绝不能让「翻页失败」把本来查得好好的通道判成连不上（那会把用户送去
    GitHub，而国内 GitHub 往往更连不上）。遇到限流也立刻收手，但保留结果。
    """
    data = _fetch_with_retry(ch, user_agent, tries)
    if ch.get("manifest"):
        # 清单镜像（CNB / AtomGit）：仓库里的 update-manifest.json 是一个 releases 数组，
        # 里面只记附件文件名；这里按当前镜像补上可下载地址，再交给 parse_releases。
        rels = data.get("releases") if isinstance(data, dict) else data
        if not isinstance(rels, list):
            raise ValueError("manifest is not a list")
        tpl = MIRROR_DL.get(ch.get("name"), "")
        out = []
        for rel in rels:
            if not isinstance(rel, dict):
                continue
            r = dict(rel)
            r.setdefault("draft", False)
            r.setdefault("prerelease", False)
            tag = str(r.get("tag_name") or "")
            assets = []
            for a in r.get("assets") or []:
                nm = a.get("name") if isinstance(a, dict) else a
                if not nm:
                    continue
                assets.append({"name": str(nm),
                               "browser_download_url": (tpl % (tag, str(nm))) if tpl else ""})
            r["assets"] = assets
            out.append(r)
        return out
    if not isinstance(data, list) or len(data) < API_PER_PAGE:
        return data
    out = list(data)
    for page in range(2, API_MAX_PAGES + 1):
        more = None
        for bypass in (False, True):
            try:
                more = _fetch(_page_url(ch["api"], page), user_agent,
                              bypass_proxy=bypass, timeout=UPDATE_TIMEOUT)
                break
            except RateLimited:
                # 限流了就别再要了：手上这页已经够判断，后面下次再说
                return out
            except Exception:                    # noqa: BLE001
                continue
        if not isinstance(more, list) or not more:
            break
        out.extend(more)
        if len(more) < API_PER_PAGE:
            break
    return out


def gitee_asset_url(tag, asset_name):
    """按版本 tag + 文件名拼 Gitee 的下载地址；参数不全时返回空串。"""
    if not tag or not asset_name:
        return ""
    return GITEE_DL % (tag, asset_name)


def mirror_asset_url(source, tag, asset_name):
    """按镜像名（gitee / cnb / atomgit / github）拼附件下载地址。"""
    if not tag or not asset_name:
        return ""
    tpl = MIRROR_DL.get((source or "").strip().lower())
    return (tpl % (tag, asset_name)) if tpl else ""


def _probe(url, timeout=4.0):
    """轻量 HEAD 探一下 Gitee 上这个附件在不在（302 到 attach_files 也算在）。"""
    if not url:
        return False
    try:
        req = urllib.request.Request(url, method="HEAD",
                                     headers={"User-Agent": "PDFPrivacyMasker/check"})
        with urllib.request.urlopen(req, timeout=timeout,
                                    context=make_ssl_context()) as r:
            return 200 <= int(getattr(r, "status", 200) or 200) < 400
    except urllib.error.HTTPError as e:
        return 300 <= int(e.code) < 400
    except Exception:                          # noqa: BLE001
        return False


def parse_releases(data, suffix, page_fallback):
    """从 releases 里挑出本平台能用的最新版本。

    优先用资产文件名里的版本（每个平台各自一个文件，最准）；
    资产名里没有版本号时退回 tag_name（例如 v1.4.0）。
    资产下载地址不在白名单里 → 退回发布页，绝不把用户送到陌生域名。
    """
    if isinstance(data, dict):
        data = [data]
    if not isinstance(data, list):
        return None
    best = None      # (ver, url, asset, strong, body)
    tag_only = None  # (ver, page, tag, strong, body)
    # 本平台所有可用版本（按版本号升序）。用户可能跨了好几个版本没更新，
    # 更新弹窗要能逐页翻看每一版的说明，但下载目标只能是最后一页（最新）。
    seen = {}
    for rel in data:
        if not isinstance(rel, dict) or rel.get("draft") or rel.get("prerelease"):
            continue
        page = rel.get("html_url") or page_fallback
        if not allowed_download(page):
            page = page_fallback
        tag = (rel.get("tag_name") or "").strip()
        body = rel.get("body") or ""
        strong = update_strong(body)
        names = [str(a.get("name") or "").lower()
                 for a in (rel.get("assets") or []) if isinstance(a, dict)]
        mine = [n for n in names if n.endswith(suffix)]
        # 这个版本只给「另一个平台」发了包（例如只发 Windows 的 exe）时，本平台
        # 其实没有更新。此时不能再拿 tag 版本兜底，否则安卓会看到一条指向 exe
        # 发布页、却下不到 apk 的假更新。一个包都没有的老版本才允许 tag 兜底。
        other_only = bool([n for n in names if n.endswith(PLATFORM_SUFFIXES)]) and not mine
        # tag 必须带点分版本号（v1.4.12.16）才当版本；模型包之类的附件 Release
        # （ocr-model-ppocrv6-small-20261221）不能把里面的数字误读成版本号。
        tm = re.search(r"(\d+\.\d+(?:\.\d+){0,2})", tag)
        tv = ver_tuple(tm.group(1)) if tm else None
        if tv and not other_only and (tag_only is None or tv > tag_only[0]):
            tag_only = (tv, page, tag, strong, body)
        for a in rel.get("assets") or []:
            name = a.get("name") or ""
            if not name.lower().endswith(suffix):
                continue
            v = asset_ver(name)
            if not v:
                continue
            url = a.get("browser_download_url") or ""
            if not allowed_download(url):
                url = page          # 白名单外 → 只给发布页
            if best is None or v > best[0]:
                best = (v, url, name, strong, body)
            if v not in seen:
                seen[v] = {"ver": v, "url": url, "asset": name, "strong": strong,
                           "body": body, "page": page, "tag": tag}
    # all：本平台每个可下载版本的说明，升序（旧 → 新）。
    # 只收「本平台确实有安装包」的版本——另一个平台单独发的版本不该出现在这里。
    allv = [seen[k] for k in sorted(seen)]
    if best:
        tag = (seen.get(best[0]) or {}).get("tag") or ("v" + ver_text(best[0]))
        return {"ver": best[0], "url": best[1], "asset": best[2], "source": "asset",
                "strong": best[3], "body": best[4], "all": allv, "tag": tag}
    if tag_only:
        return {"ver": tag_only[0], "url": tag_only[1], "asset": "", "source": "tag",
                "strong": tag_only[3], "body": tag_only[4], "all": allv}
    return None


def reference_versions(current, suffix, t, ui_lang=None, order=None):
    """商店特供版专用：只查四个通道的最新版本号，不返回任何下载链接。

    与 check_update 的区别（商店版必须走这里，不能走 check_update）：
    - 只取 ``ver_text``（版本号字符串），不构造 asset / url / urls；
    - 不判断、不暴露「可下载」这件事，界面只拿它当「参考版本」说明；
    - 下载与覆盖安装全部交给 Microsoft Store，本函数不提供替代路径。

    返回结构与 check_update 部分兼容（ok/current/latest/pendingCount 等），
    但刻意不出现 url / urls / asset 三个键，前端拿到后无从拼出下载地址。
    """
    cur = ver_tuple(current) or (0,) * VER_SEG
    src = resolve_source(None, ui_lang, probe=False)  # 商店版忽略用户设置，按环境选展示顺序（不联网探测）
    chans = order or _channels(src == "gitee")
    ua = "PDFPrivacyMasker/store-ref/" + current
    versions = {}        # label -> 版本号字符串
    pages = {}           # label -> 发布页地址
    errors = []
    for ch in chans:
        label = ch["label"]
        try:
            data = _fetch_releases(ch, ua, CHANNEL_TRIES_FALLBACK)
            got = parse_releases(data, suffix, ch["page"])
            if got:
                versions[label] = ver_text(got["ver"])
                pages[label] = got.get("page") or ch["page"]
            else:
                errors.append("%s: %s" % (label, t(
                    "没有适用于本平台的版本", "no build for this platform")))
        except Exception as e:      # noqa: BLE001
            errors.append("%s: %s: %s" % (label, e.__class__.__name__, str(e)[:80]))
    known = [ver_tuple(v) for v in versions.values() if ver_tuple(v)]
    latest = ver_text(max(known)) if known else ""
    gitee = versions.get("Gitee", "")
    cnb = versions.get("CNB", "")
    atomgit = versions.get("AtomGit", "")
    github = versions.get("GitHub", "")
    return {
        "ok": bool(known),
        "current": current,
        "latest": latest,
        "hasUpdate": bool(known and max(known) > cur),
        "giteeVersion": gitee,
        "cnbVersion": cnb,
        "atomgitVersion": atomgit,
        "githubVersion": github,
        "giteePage": pages.get("Gitee", GITEE_PAGE),
        "cnbPage": pages.get("CNB", CNB_REPO_PAGE),
        "atomgitPage": pages.get("AtomGit", ATOMGIT_REPO_PAGE),
        "githubPage": pages.get("GitHub", GITHUB_PAGE),
        "strong": False,             # 商店版不做「强烈建议」，只中性提示
        "errors": errors,
    }


# ---------------------------------------------------------------- 对外入口

def check_update(current, suffix, t, ui_lang=None, source=None, order=None):
    """返回给界面的字典。任何失败都转成 ok=False + 兜底链接，绝不让界面卡住。

    current : 当前版本号（四段，例如 1.4.6.1；老的三段写法会自动补 0）
    suffix  : 本平台安装包后缀（.exe / .apk）
    t       : 中英双语翻译函数 t(zh, en)
    source  : 设置里的更新源："auto" / "gitee" / "cnb" / "atomgit" / "github"
    """
    cur = ver_tuple(current) or (0,) * VER_SEG
    # 真实发起的检查允许探测一次 IP 归属（12 小时缓存）；测试传入固定 order 时不联网
    if order is None:
        order_names = source_order(source, ui_lang, probe=True)
        src = order_names[0]
        chans = _channels(order_names)
    else:
        order_names = None
        src = resolve_source(source, ui_lang, probe=False)
        chans = order
    # 指定源/强制源优先；它连不上时按剩余四源顺序回退，保证「有网就能查到更新」
    wanted_label = chans[0]["label"] if chans else ""
    errors = []
    seen_no_asset = None
    last_why = ""       # 上一个通道为什么没成："limited" 表示只是被限流
    for ch in chans:
        label = ch["label"]
        ua = "PDFPrivacyMasker/" + current
        # 首选通道多给几轮机会；备用通道少一点，别让用户干等
        tries = CHANNEL_TRIES if label == wanted_label else CHANNEL_TRIES_FALLBACK
        try:
            data = _fetch_releases(ch, ua, tries)
        except RateLimited as e:
            # 限流 ≠ 连不上：如实说清是「接口次数用完了」，别让人以为是网络坏了
            errors.append("%s: %s" % (label, t(
                "接口限流（HTTP %s），本次查询没拿到" % e.code,
                "rate limited (HTTP %s)" % e.code)))
            last_why = "limited"
            continue
        except Exception as e:      # noqa: BLE001
            errors.append("%s: %s: %s" % (label, e.__class__.__name__, str(e)[:100]))
            continue
        got = parse_releases(data, suffix, ch["page"])
        if not got:
            errors.append("%s: %s" % (label, t(
                "仓库里还没有适用于本平台的安装包", "no build for this platform")))
            seen_no_asset = ch
            continue
        latest = ver_text(got["ver"])
        # 跨版本未更新：把「比当前新」的每一版都列出来（升序），供弹窗逐页翻看。
        # 下载/安装目标永远是 latest，pending 只用于展示说明。
        pending = []
        for it in (got.get("all") or []):
            if it["ver"] <= cur:
                continue
            pending.append({
                "ver": ver_text(it["ver"]),
                "strong": bool(it.get("strong")),
                "digest": parse_digest(it.get("body") or ""),
                "page": it.get("page") or ch["page"],
            })
        # 下载地址：按多维判定的源优先级排（国内：Gitee → CNB → AtomGit → GitHub；
        # 海外/显式 GitHub：GitHub → Gitee → CNB → AtomGit）。
        # 真实运行（order is None）时，对排在当前通道之前的镜像做个 HEAD 探活，
        # 确认附件确实在就把它放前面（例如这一版从 GitHub 查到、但 Gitee 附件还在）。
        # 测试/固定通道（order 不为空）不联网，保持原通道给出的地址。
        dl = got["url"]
        urls = []
        if order is not None:
            urls = [dl] if dl else []
        elif got.get("asset"):
            tag = got.get("tag")
            asset = got["asset"]
            names = order_names or [c["name"] for c in _channels(src == "gitee")]
            ordered = []
            for nm in names:
                u = mirror_asset_url(nm, tag, asset)
                if u and allowed_download(u) and u not in ordered:
                    ordered.append(u)
            first = ""
            for u in ordered:
                if u == dl:
                    break
                if _probe(u, timeout=2.5):
                    first = u
                    break
            if first:
                urls = [first] + [u for u in ordered if u != first]
                if dl and dl not in urls:
                    urls.append(dl)
            else:
                urls = [dl] + [u for u in ordered if u != dl] if dl else ordered
        else:
            urls = [dl] if dl else []
        urls = list(dict.fromkeys([u for u in urls if u]))
        dl = urls[0] if urls else dl
        return {
            "ok": True,
            "current": current,
            "latest": latest,
            "pending": pending,
            "pendingCount": len(pending),
            "hasUpdate": got["ver"] > cur,
            "strong": bool(got.get("strong")),
            "url": dl,
            # 候选下载地址，按优先级排好；界面上只展示第一个，扩展/脚本可以挨个试
            "urls": urls,
            "asset": got["asset"],
            "source": got["source"],
            "channel": label,
            # 首选通道连不上、自动换了一个时据实说明，免得用户以为「默认 Gitee 怎么用了 GitHub」
            "fallbackFrom": "" if label == wanted_label else wanted_label,
            # 换通道的原因：""=没换，"limited"=只是接口限流（下载仍走 Gitee）
            "fallbackWhy": "" if label == wanted_label else last_why,
            "preferred": src,
            # 弹窗要显示的两段东西：一行摘要 + 按平台归类的详细条目
            "digest": parse_digest(got.get("body") or ""),
            "releasesUrl": ch["page"],
        }
    if seen_no_asset is not None:
        return {
            "ok": False,
            "current": current,
            "error": t("仓库里还没有适用于本平台的安装包，可以去发布页手动看看。",
                       "No build for this platform in the releases yet — "
                       "have a look at the releases page."),
            "detail": " | ".join(errors),
            "url": seen_no_asset["page"],
            "releasesUrl": seen_no_asset["page"],
        }
    return {
        "ok": False,
        "current": current,
        "error": t("连不上任何下载源（Gitee / CNB / AtomGit / GitHub），可能是网络、代理或安全软件拦住了。",
                   "Cannot reach any download source (Gitee / CNB / AtomGit / GitHub) — network, proxy "
                   "or security software may be blocking it."),
        "detail": " | ".join(errors),
        "url": GITHUB_PAGE,
        "releasesUrl": GITHUB_PAGE,
    }
