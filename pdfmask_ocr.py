# -*- coding: utf-8 -*-
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 项目创作时为初中生
#
# This file is part of PDF 隐私打码工具 (PDF Privacy Masker).
#
# PDF 隐私打码工具 is free software: you can redistribute it and/or modify it
# under the terms of the GNU Affero General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the GNU Affero General Public License for more
# details. You should have received a copy of the license along with this
# program.  If not, see <https://www.gnu.org/licenses/>.

"""
本地离线 OCR —— 给「没有文字层」的 PDF（扫描件、拍照件、纯图片页）提供文字与坐标。

设计要点
--------
1. **只补坐标，不改规则。** 对外只暴露 `page_lines(page)`，返回结构与
   `pdfmask._visual_lines()` 完全一致：[(行文本, [(字, Rect) 或 (" ", None)])]。
   上层的名字/号码识别规则一行都不用动，因为打码本身只吃矩形。

2. **每字矩形来自识别模型的时间步。** 通用 OCR 只给「整行」一个框，拿不到
   「这行里的手机号是第几个字到第几个字」，规则引擎就无法定位。
   PP-OCR 的识别网络是 CTC 结构，输出 T 个时间步 × 6625 类；把相邻且同类的
   时间步合并，就能反推每个字在行内的横向区间（纵向统一取行框）。
   这样「一行里只有号码要打码」也能精确到字。

3. **零网络、零外部服务。** 模型文件随程序分发（assets/ocr/），只在本机 CPU
   上推理，不联网、不上传。

4. **不依赖 OpenCV。** 只用到 numpy + Pillow + onnxruntime：连通域用 numpy 的
   行游程 + 并查集自己算，发布包能少 40 MB，也不容易被 PyInstaller 卡住。

依赖说明
--------
onnxruntime 与 numpy 是**软依赖**：装不上或模型缺失时 `available()` 返回 False，
调用方应退回「仅手动框选」模式，程序其余功能不受影响。
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import ssl
import sys
import threading
import time
import urllib.request
import zipfile
import numpy as np

import pdfmask_update

from pdfengine import Rect, CS_RGB, render_page  # 几何 / 色彩空间 / 渲染
# ---------------------------------------------------------------------------
# 参数：都是「准确率 / 速度」的权衡点，集中放在这里便于调
# ---------------------------------------------------------------------------

DET_MODEL = "ch_PP-OCRv4_det_infer.onnx"
REC_MODEL = "ch_PP-OCRv4_rec_infer.onnx"
REC_DICT = "ppocr_keys_v1.txt"

# ---- 可选下载的手写体增强模型包（实验）--------------------------------------
# 权重放两平台仓库的独立（预发布）Release，主安装包不携带；用户点击按钮后
# 明示体积/来源/许可再下载，校验 SHA256 后存到「用户数据目录」，
# 升级/覆盖安装 App 不会丢失。模型为 PP-OCRv6_small det+rec（Apache-2.0）。
HW_MODEL_ID = "ppocrv6_small"
HW_MODEL_LABEL = "PP-OCRv6_small 手写增强模型"
HW_MODEL_SIZE = 26062447
HW_MODEL_SHA256 = "f2a142be8d0cd23da22138f5d8f5a9c7806472943d1987dd347a066534a755a7"
HW_MODEL_LICENSE = "Apache-2.0"
HW_MODEL_GITEE_URL = (
    "https://gitee.com/bio234/pdf-privacy-masker/releases/download/"
    "ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
)
HW_MODEL_CNB_URL = (
    "https://cnb.cool/neurotracee/pdf-privacy-masker/-/releases/download/"
    "ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
)
HW_MODEL_ATOMGIT_URL = (
    "https://atomgit.com/neurotracee/pdf-privacy-masker/releases/download/"
    "ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
)
HW_MODEL_GITHUB_URL = (
    "https://github.com/neurotracee/pdf-privacy-masker/releases/download/"
    "ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
)
# 四个镜像的模型地址；默认顺序按 pdfmask_update.source_order：
# 国内 Gitee→CNB→AtomGit→GitHub；海外/显式 GitHub 时 GitHub 第一、其余依次回退。
HW_MODEL_URL_BY_SOURCE = {
    "gitee": HW_MODEL_GITEE_URL,
    "cnb": HW_MODEL_CNB_URL,
    "atomgit": HW_MODEL_ATOMGIT_URL,
    "github": HW_MODEL_GITHUB_URL,
}
HW_MODEL_URLS = (HW_MODEL_GITEE_URL, HW_MODEL_CNB_URL, HW_MODEL_ATOMGIT_URL, HW_MODEL_GITHUB_URL)
HW_MODEL_FILES = ("det.onnx", "rec.onnx", "dict.txt")

RENDER_ZOOM = 2.5        # 页面渲染倍率下限（2.5 ≈ 180 dpi）；扫描件会按原图分辨率自动提高
RENDER_ZOOM_MAX = 4.2    # 上限（4.2 ≈ 300 dpi）：再高只是把已经模糊的像素放大，白花时间
DET_LIMIT = 1280         # 检测输入的长边上限，越大越准也越慢
DET_THRESH = 0.30        # 概率图二值化阈值
BOX_THRESH = 0.50        # 连通域平均分低于此值丢弃（滤掉噪点）
UNCLIP_RATIO = 1.6       # 外扩比例，把文字笔画框撑到「整行高度」
UNCLIP_MAX_RATIO_Y = 0.12   # 纵向外扩上限（按行高算）：大了会吞邻行
MIN_BOX_SIDE = 3         # 最小边长（检测图坐标系），小于此值当噪点

REC_HEIGHT = 48          # 识别输入高（PP-OCR 固定 48）
REC_MAX_W = 2560         # 单行裁剪的最大宽度；超过才压缩，别把正常行长压变形
REC_BATCH = 8            # 每批送进识别模型的行数
PAD_RATIO = 0.85         # 检测框外扩比例（按行高算）：0.45 时细笔画末位数字会被切掉
# 行尾定向扩边：检测头在行末长串数字上会提前收边（实测「邮编:037008」只框到
# 「0370」），固定按比例补边补不出全部尾巴（0.85 字高不够，要 2.6 才够，那会
# 吃进邻列）。所以改成看几何：裁到边界后，若**最右一列仍有墨迹**，说明字被
# 切断了，向右一直扩到墨迹断开处为止。这样「框右边界凭什么停」的答案是
# 「停在墨迹空白处」，而不是「停在识别结果结束处」——后者换个字段就会重演。
EXTEND_MAX_RATIO = 3.2   # 单侧最多扩这么多倍行高，防止把邻列整段吃进来
EXTEND_GAP_RATIO = 0.30  # 连续这么多倍行高没有墨迹，就认为这一串到头了
EXTEND_EDGE_INK = 0.03   # 边界那一列的墨迹占比超过此值，才认为「字被切断了」
SKEW_MAX = 3.0           # 倾斜校正的搜索范围（度）
SKEW_MIN = 0.20
_ROW_SPLIT = True       # 跨行框切开后分别识别（切点只用于识别裁剪，报告行带用整框）          # 小于这个角度不动，免得白转一次、掉精度
# 检测框是整行外接框（含行距 / padding / 倾斜余量），实测约为真实字高的 2 倍。
# 单个字的打码矩形按这个比例从行框中心收窄，避免打码块侵入上下行。

# 低对比度页面的对比度归一化（见 normalize_contrast）
CONTRAST_MIN_RANGE = 120  # 灰度 p99-p1 低于此值才动手；正常扫描件远大于它
CONTRAST_LO_P = 5         # 黑场分位
CONTRAST_HI_P = 90        # 白场分位
CONTRAST_PAPER_MIN = 150  # 中位灰度低于此值当「照片」处理，不动它

_MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
_STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def normalize_contrast(rgb, wide_gate=False):
    """低对比度纸面页的对比度归一化。

    现实里被「故意刁难」的扫描件常常长这样：泛黄的纸底本身就是浅灰
    （中位灰度 225 左右），字又不是纯黑，最暗只到 154，整页灰度动态范围
    只有 60~80。PP-OCR 的检测头输出的是概率图，再过 DET_THRESH 二值化——
    对比度不足时整行根本激活不起来，于是出现「一页 15 行只认出 8 行」
    「整页 0 检出」这种断崖式漏检，而规则层再准也救不回来。

    做法是按页自适应做一次线性拉伸：取灰度 5% / 90% 分位当黑白端点，
    把 [lo, hi] 铺满 [0, 255]。三个保护条件：
      · 动态范围本来就够（>= CONTRAST_MIN_RANGE）→ 原样返回，正常文档一个
        像素都不动，不给现有样本引入副作用；
      · 中位灰度偏暗 → 当照片处理，原样返回，避免把暗背景拉爆；
      · hi-lo 几乎为 0（空白页）→ 原样返回。

    只影响检测与识别的输入，打码坐标仍然按原图算，所以不会错位。
    """
    # ⓪ 带色底纹（淡蓝身份证底、黄底翻拍纸、彩色聊天气泡、防伪网格/水印）：
    #    把这些底纹里的亮色（≥190）直接漂白成白，暗字原样保留，检测头不再被
    #    底纹/水印干扰。第三轮 R04 淡蓝身份证、R11 黄底低清翻拍、R06 彩色聊天
    #    截图、R20 内嵌浅蓝证件图在原始图上都被底纹干扰（R04 三行并成一块、
    #    R11 18 位号码只认出 10 位、R20 内嵌图整页 0 框），漂白后整行干净。
    #    只在「带色像素（亮 150~250 且 RGB 差值 ≥10）占全图 ≥6%」时触发，
    #    纯白/灰白的普通扫描件不触发，仍走下面的对比度拉伸。
    _sub4 = rgb[::4, ::4].astype(np.float32)
    _g4 = _sub4.mean(axis=2)
    _mx4 = _sub4.max(axis=2)
    _mn4 = _sub4.min(axis=2)
    _tint = ((_g4 >= 150) & (_g4 <= 250) & ((_mx4 - _mn4) >= 10))
    if float(_tint.mean()) >= 0.06:
        gg = rgb.astype(np.float32).mean(axis=2)
        out = np.where(gg >= 190.0, 255.0, gg).astype(np.uint8)
        return np.repeat(out[:, :, None], 3, axis=2)
    g = rgb.astype(np.float32).mean(axis=2)
    sub = g[::4, ::4]
    lo, hi = np.percentile(sub, [CONTRAST_LO_P, CONTRAST_HI_P])
    med = float(np.percentile(sub, 50))
    # 「白纸 + 少量浅灰噪点/抗锯齿」不是低对比度文档：噪声页的 5% 分位
    # 仍在 240 以上、与纸底只差几个灰阶，硬拉伸会把整页噪点放大成满屏
    # 假笔画，检测头反而全面失效（倾斜扫描件 S1/S3 即因此错位）。
    # 只有纸底确有较暗墨迹（lo 明显低于白场、且与纸底拉开距离）才拉伸。
    # 有光照渐变/阴影的拍照件（先 flatten 再进来）改用宽分位 p1~p99 判动态
    # 范围：阴影页 flatten 后纸底极亮（p5≈240、p90≈255），仍用 p5~p90 会把
    # 整页暗字一起拉爆（第三轮 R08 斜拍简历因此读成乱码）；它本来字够黑
    # （p1≈46），p99-p1 远超阈值，宽分位能正确判为「无需拉伸」。
    if wide_gate:
        p1, p99 = np.percentile(sub, [1, 99])
        span = p99 - p1
    else:
        span = hi - lo
    if med < CONTRAST_PAPER_MIN or span >= CONTRAST_MIN_RANGE or span < 2:
        return rgb
    # 近纯白纸面（>92% 像素在 246 以上）才是「白纸 + 噪点」：此时拉伸只会
    # 放大噪点。带浅灰纸底/浅色纹理的正常扫描件（P5 那种纸底 240~246 占
    # 一成多）仍需拉伸，否则识别率会掉（王→主）。
    if lo > 235.0 and float((sub >= 246).mean()) > 0.92:
        return rgb
    out = np.clip((g - lo) * (255.0 / float(hi - lo)), 0, 255).astype(np.uint8)
    return np.repeat(out[:, :, None], 3, axis=2)


_GRAD_CELL = 64           # 光照估计的网格边长（像素）
_GRAD_TRIGGER = 14.0      # 网格间纸底亮度差超过这个值，就当「有明显光照渐变」


def _paper_field(gray, cell=_GRAD_CELL):
    """按网格取 90% 分位，估计这一页的「纸底亮度分布」。

    用分位数而不是均值/高斯模糊：一格 64×64 里文字占比通常不到 10%，
    90% 分位基本落在纸底上，不会被笔画拉低；而均值会被文字污染，除完
    把笔画漂白、笔画断裂（试过，反而更差）。
    """
    h, w = gray.shape
    ny = max(1, h // cell)
    nx = max(1, w // cell)
    gh, gw = h // ny, w // nx
    blk = gray[:ny * gh, :nx * gw].reshape(ny, gh, nx, gw).transpose(0, 2, 1, 3)
    field = np.percentile(blk.reshape(ny, nx, gh * gw), 90, axis=2)
    from PIL import Image
    small = Image.fromarray(np.clip(field, 0, 255).astype(np.uint8))
    return np.asarray(small.resize((w, h), Image.BILINEAR), dtype=np.float32)


def has_gradient(rgb):
    """这一页是不是「一边亮一边暗」（拍照 / 扫描时台灯偏一侧）。

    第 8 页这类样本：中心亮、四角暗，全局拉伸会把暗区直接压成黑，
    行与行粘成一片，识别出来就是乱码。这种页面必须先除掉光照再谈对比度。
    """
    g = rgb.astype(np.float32).mean(axis=2)
    field = _paper_field(g)
    tiny = field[::32, ::32]
    return (float(tiny.max()) - float(tiny.min())) >= _GRAD_TRIGGER


def flatten_illumination(rgb):
    """用纸底亮度把页面「压平」：每个像素除以所在位置的纸底亮度。

    纸底变成均匀的 255，字还是相对更暗——渐变消失，后面再统一拉伸黑白场
    就稳定了。返回仍是 HxWx3 uint8，坐标不变。
    """
    g = rgb.astype(np.float32).mean(axis=2)
    field = _paper_field(g)
    out = np.clip(g / np.maximum(field, 1.0) * 255.0, 0, 255).astype(np.uint8)
    return np.repeat(out[:, :, None], 3, axis=2)


def fold_width(c):
    """把一个全角字符折成半角（1 换 1，不改变字数，矩形不会错位）

    中文文档里「１２３」「ｈｔｔｐ」「：」这类全角写法非常常见，
    而识别规则里的正则用的是半角字符类，不折就完全匹配不到。
    与 pdfmask.py 里的同名函数保持一致。
    """
    o = ord(c)
    if 0xFF01 <= o <= 0xFF5E:
        return chr(o - 0xFEE0)
    if o == 0x3000:
        return " "
    return c


# ---------------------------------------------------------------------------
# 模型定位
# ---------------------------------------------------------------------------

def model_dir() -> str:
    """找模型目录：环境变量 > PyInstaller 解包目录 > 源码同级 assets/ocr"""
    env = os.environ.get("PDFMASK_OCR_DIR")
    if env and os.path.isfile(os.path.join(env, DET_MODEL)):
        return env
    cands = []
    base = getattr(sys, "_MEIASS", None) or getattr(sys, "_MEIPASS", None)
    if base:
        cands.append(os.path.join(base, "assets", "ocr"))
    here = os.path.dirname(os.path.abspath(__file__))
    cands.append(os.path.join(here, "assets", "ocr"))
    cands.append(os.path.join(os.getcwd(), "assets", "ocr"))
    for c in cands:
        if os.path.isfile(os.path.join(c, DET_MODEL)):
            return c
    return ""


def user_data_dir() -> str:
    """可跨 App 升级保留的用户数据目录（模型放这里，不随安装包覆盖丢失）。"""
    env = os.environ.get("PDFMASK_DATA_DIR")
    if env:
        return env
    if sys.platform.startswith("win"):
        base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
        return os.path.join(base, "PDFPrivacyMasker")
    if sys.platform == "darwin":
        return os.path.join(os.path.expanduser("~"), "Library", "Application Support",
                            "PDFPrivacyMasker")
    base = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "PDFPrivacyMasker")


def handwrite_model_dir() -> str:
    env = os.environ.get("PDFMASK_HW_MODEL_DIR")
    if env:
        return env
    return os.path.join(user_data_dir(), "models", HW_MODEL_ID)


def handwrite_model_ready() -> bool:
    d = handwrite_model_dir()
    try:
        return all(os.path.isfile(os.path.join(d, n)) and os.path.getsize(os.path.join(d, n)) > 1024
                   for n in HW_MODEL_FILES)
    except Exception:
        return False


_HW_DL_LOCK = threading.Lock()
_HW_DL = {"running": False, "done": 0, "total": HW_MODEL_SIZE,
          "error": "", "source": "", "started": 0.0}
_HW_SOURCE_PREF = "auto"


def handwrite_status() -> dict:
    with _HW_DL_LOCK:
        dl = dict(_HW_DL)
    return {
        "ready": handwrite_model_ready(),
        "running": bool(dl["running"]),
        "done": int(dl["done"]),
        "total": int(dl["total"]),
        "error": dl["error"],
        "source": dl["source"],
        "id": HW_MODEL_ID,
        "name": HW_MODEL_LABEL,
        "size": HW_MODEL_SIZE,
        "license": HW_MODEL_LICENSE,
        "dir": handwrite_model_dir(),
        "urls": list(HW_MODEL_URLS),
    }


def _download_one(url, dst, cb, ctx=None):
    req = urllib.request.Request(url, headers={
        "User-Agent": "PDFPrivacyMasker/1.4", "Accept": "*/*"})
    if ctx is None:
        ctx = pdfmask_update.make_ssl_context()
    with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
        total = int(r.headers.get("Content-Length") or HW_MODEL_SIZE)
        cb(0, total, "connecting")
        done = 0
        with open(dst, "wb") as fh:
            while True:
                chunk = r.read(65536)
                if not chunk:
                    break
                fh.write(chunk)
                done += len(chunk)
                cb(done, max(total, done), "downloading")
    if os.path.getsize(dst) != HW_MODEL_SIZE:
        raise IOError("下载大小不符（%d / %d 字节）" % (os.path.getsize(dst), HW_MODEL_SIZE))


def start_handwrite_download(prefer="auto") -> bool:
    """后台线程下载模型包；返回是否成功启动（已在跑或已就绪返回 False）。

    ``prefer`` 是设置里的更新源（auto / gitee / github）；下载顺序与更新器一致。
    """
    global _HW_SOURCE_PREF
    if handwrite_model_ready():
        return False
    with _HW_DL_LOCK:
        if _HW_DL["running"]:
            return False
        _HW_SOURCE_PREF = (prefer or "auto").strip().lower()
        _HW_DL.update({"running": True, "done": 0, "total": HW_MODEL_SIZE,
                       "error": "", "source": "", "started": time.time()})
    threading.Thread(target=_handwrite_download_worker, daemon=True).start()
    return True


def _handwrite_download_worker():
    root = handwrite_model_dir()
    parent = os.path.dirname(root)
    tmpzip = os.path.join(parent, ".hw_download.part")
    tmpx = os.path.join(parent, ".hw_extract.tmp")
    err = ""
    src = ""
    try:
        os.makedirs(parent, exist_ok=True)
        def cb(done, total, phase):
            with _HW_DL_LOCK:
                _HW_DL["done"] = int(done)
                _HW_DL["total"] = int(total)
                _HW_DL["source"] = src
        ok = False
        urls = list(HW_MODEL_URLS)
        try:
            # 多维判定给出四源顺序：国内 Gitee→CNB→AtomGit→GitHub；海外 GitHub 优先
            order = pdfmask_update.source_order(_HW_SOURCE_PREF, probe=True)
            picked = [HW_MODEL_URL_BY_SOURCE[n] for n in order if n in HW_MODEL_URL_BY_SOURCE]
            if picked:
                urls = picked
        except Exception:
            pass
        for url in urls:
            src = url
            for attempt in range(2):
                try:
                    if os.path.exists(tmpzip):
                        os.remove(tmpzip)
                    try:
                        _download_one(url, tmpzip, cb)
                    except Exception as e1:
                        # 个别环境（未带 CA 包）证书校验失败：模型包随后会做硬编码
                        # SHA256 校验，篡改的包过不了校验，这里退回不校验证书重试一次
                        if pdfmask_update.is_cert_error(e1):
                            if os.path.exists(tmpzip):
                                os.remove(tmpzip)
                            _download_one(url, tmpzip, cb, ctx=ssl._create_unverified_context())
                        else:
                            raise
                    ok = True
                    break
                except Exception as e:
                    err = str(e)[:200]
                    if attempt == 0:
                        time.sleep(1.5)
            if ok:
                break
        if not ok:
            raise IOError("模型下载失败：%s" % err)
        h = hashlib.sha256()
        with open(tmpzip, "rb") as fh:
            for blk in iter(lambda: fh.read(1 << 20), b""):
                h.update(blk)
        if h.hexdigest() != HW_MODEL_SHA256:
            raise IOError("模型文件校验失败（SHA256 不匹配）")
        if os.path.exists(tmpx):
            shutil.rmtree(tmpx, ignore_errors=True)
        os.makedirs(tmpx, exist_ok=True)
        with zipfile.ZipFile(tmpzip) as z:
            names = set(z.namelist())
            for n in HW_MODEL_FILES:
                if n not in names:
                    raise IOError("模型包缺少文件：%s" % n)
            for n in names:
                if n in HW_MODEL_FILES or n in ("LICENSE-APACHE-2.0.txt", "NOTICE.txt"):
                    with z.open(n) as si, open(os.path.join(tmpx, n), "wb") as so:
                        shutil.copyfileobj(si, so)
        for n in HW_MODEL_FILES:
            if os.path.getsize(os.path.join(tmpx, n)) < 1024:
                raise IOError("模型文件损坏：%s" % n)
        if os.path.exists(root):
            shutil.rmtree(root, ignore_errors=True)
        os.replace(tmpx, root)
        try:
            os.remove(tmpzip)
        except Exception:
            pass
        with _HW_DL_LOCK:
            _HW_DL.update({"done": HW_MODEL_SIZE, "total": HW_MODEL_SIZE, "error": ""})
        _reset_handwrite_engine()
    except Exception as e:
        with _HW_DL_LOCK:
            _HW_DL["error"] = str(e)[:240]
    finally:
        with _HW_DL_LOCK:
            _HW_DL["running"] = False
        try:
            if os.path.exists(tmpzip) and _HW_DL.get("error"):
                os.remove(tmpzip)
        except Exception:
            pass


_HW_ENG = None
_HW_ENG_LOCK = threading.Lock()


def _reset_handwrite_engine():
    global _HW_ENG
    with _HW_ENG_LOCK:
        _HW_ENG = None


def handwrite_engine():
    global _HW_ENG
    with _HW_ENG_LOCK:
        if _HW_ENG is None:
            d = handwrite_model_dir()
            if not handwrite_model_ready():
                return None
            _HW_ENG = OcrEngine(models=d, det_model="det.onnx",
                                rec_model="rec.onnx", dict_name="dict.txt")
        return _HW_ENG


def available() -> bool:
    """OCR 能不能用：模型在、onnxruntime 与 numpy 都装得上"""
    if not model_dir():
        return False
    try:
        import onnxruntime  # noqa: F401
    except Exception:
        return False
    return True


def why_unavailable() -> str:
    if not model_dir():
        return "缺少 OCR 模型文件（assets/ocr/）"
    try:
        import onnxruntime  # noqa: F401
    except Exception:
        return "未安装 onnxruntime"
    return ""


# ---------------------------------------------------------------------------
# 图像小工具（不依赖 OpenCV）
# ---------------------------------------------------------------------------

def _resize_rgb(arr, w, h):
    """把 HxWx3 uint8 缩放到 (w, h)，用 Pillow（已经是项目依赖）"""
    from PIL import Image
    if arr.shape[1] == w and arr.shape[0] == h:
        return arr
    return np.asarray(Image.fromarray(arr).resize((max(1, w), max(1, h)), Image.BILINEAR))


def _otsu_thr(gray):
    """小区域里的 Otsu 阈值：自动找「纸」和「墨」的分界。

    固定阈值（原来用 165）在泛黄纸、偏灰扫描件上会把笔画判成纸，
    「墨迹边界」于是量到字身中间，打码块又变成只盖一半。
    """
    v = gray.reshape(-1)
    if v.size == 0:
        return 128.0
    hist, _ = np.histogram(v, bins=256, range=(0, 256))
    total = float(v.size)
    sum_all = float(np.dot(np.arange(256), hist))
    w0 = 0.0
    sum0 = 0.0
    best = -1.0
    thr = 128.0
    for i in range(256):
        w0 += float(hist[i])
        if w0 <= 0.0:
            continue
        w1 = total - w0
        if w1 <= 0.0:
            break
        sum0 += i * float(hist[i])
        m0 = sum0 / w0
        m1 = (sum_all - sum0) / w1
        var = w0 * w1 * (m0 - m1) ** 2
        if var > best:
            best = var
            thr = float(i)
    return thr


def _ink_bounds(gray, x0, x1, y0, y1, pad_h, anchor=None):
    """在渲染图上量这一段文字**真正的**上下墨迹边界（像素）。

    识别用的检测框只圈得住字身：汉字的上下横（「大」的上横、「同」的下框）
    常露在框外，打码块就会出现「下半截还认得出是什么字」。
    这里直接对灰度条带做水平投影，量墨迹从哪一行开始、到哪一行结束。

    投影会切成若干「墨迹段」，取和检测框（anchor）重叠最多的那一段——
    不能直接取整条带的 min/max：窗口向上扩出去以后，上一行的底部也在带里，
    直接取 min 会把打码块整体上移（实测第 5 页身份证号就是这么压到上一行的）。
    拿不到可信投影就返回 None，上层退回原框。
    """
    H, W = gray.shape[:2]
    X0 = max(0, int(x0))
    X1 = min(W, int(x1))
    Y0 = max(0, int(y0 - pad_h))
    Y1 = min(H, int(y1 + pad_h))
    if X1 - X0 < 4 or Y1 - Y0 < 4:
        return None
    a0 = y0 if anchor is None else anchor[0]
    a1 = y1 if anchor is None else anchor[1]
    sub = gray[Y0:Y1, X0:X1]
    thr = _otsu_thr(sub)
    # Otsu 落在「纸」和「墨」中间偏纸一侧，笔画边缘的抗锯齿浅灰会被判成背景，
    # 量出来的墨迹比人眼看到的字小一圈（实测差 8%~12%）。往白侧再推 35%，
    # 把「眼睛能看见的轮廓」也算进墨迹。
    thr = thr + (255.0 - thr) * 0.35
    dark = sub < max(60.0, thr)
    rows = dark.sum(axis=1)
    # 判定「这一行有墨」的门槛：按宽度算，但比例不能大。早期用 1.5%，
    # 一行 600 pt 宽时门槛是 25 像素——单个字顶部那横（十几像素）根本不达标，
    # 于是字顶被切掉，「利」「栋」的上半截就露在打码块外面。降到 0.6%，
    # 孤立的纸面噪点由下面的「连续段」过滤兜住。
    need = max(2, int((X1 - X0) * 0.006))
    idx = np.flatnonzero(rows >= need)
    if idx.size < 3:
        return None
    # 按纵向空隙切段，一行文字（含上下伸的笔画）通常连成一段
    segs = []
    start = prev = int(idx[0])
    gap_min = max(2, int((Y1 - Y0) * 0.04))
    for v in idx[1:]:
        v = int(v)
        if v - prev > gap_min:
            segs.append((start, prev))
            start = v
        prev = v
    segs.append((start, prev))
    best = None
    # 取「所有和检测框相交的墨迹段」的并集，而不是只取重叠最多的那一段：
    # 汉字的顶部横画、底部横与字身之间常有空隙，投影会把它切成独立的小段，
    # 只选一段就会把字顶切掉（实测「利」的上半截整条露在打码块外面）。
    # 相交判据要「重叠占这一段的一半以上」，不能只要压到一点点就算。
    # 窗口向上扩了 0.32 字高，上一行的底部常常正好探进来一两像素；按「有重叠
    # 就并入」的话，整段的起点被拉到上一行，打码块整体上移大半行（实测第 1 页
    # 「某姓名」的框压在「记录员」那一行上，姓名整条露在外面）。
    # 汉字的上横/草字头与字身之间那道白缝会把它切成独立小段，那些小段与紧框的
    # 重叠往往过半，仍然会被并进来。
    sel = []
    for sg in segs:
        s0_, s1_ = Y0 + sg[0], Y0 + sg[1] + 1
        ov = min(s1_, a1) - max(s0_, a0)
        if ov > 0 and ov >= (s1_ - s0_) * 0.5:
            sel.append(sg)
    if sel:
        best = (min(Y0 + sg[0] for sg in sel), max(Y0 + sg[1] for sg in sel) + 1)
    if best is None:
        # 一段都不和检测框重叠：取离框中心最近的那段，别把整条带都算进来
        c = (a0 + a1) / 2.0
        best = min(((Y0 + a, Y0 + b + 1) for a, b in segs),
                   key=lambda s: abs((s[0] + s[1]) / 2.0 - c))
    # 收口钳位：量出来的墨迹最多比紧框往外各 0.22 字高。检测框向上扩出来的
    # 窗口里常躺着上一行的底部残墨（一段十几像素的小段），它与紧框能有一半
    # 以上的重叠，被并进来以后整条行带就上移到上一行，打码块「悬浮在字上方」
    # （实测第 1 页姓名框压在「记录员」那一行）。0.22 字高够覆盖字顶那一横和
    # 草字头的两点，又不会把邻行拉进来。
    if best is not None:
        lim = max(2.0, (a1 - a0) * 0.22)
        best = (max(best[0], int(round(a0 - lim))),
                min(best[1], int(round(a1 + lim))))
    # 顶端屑墨：草字头那两点、汉字最上面那一横只有两三像素宽，够不到 need
    # 门槛，投影里根本不算「有墨」，行带就从字身起算，两点露在打码块外面。
    # 从量到的上边继续往上蹭：那一行只要还有 >=2 像素墨迹就收进来，
    # 最多蹭 0.45 个框高（再往上就是上一行的地盘）。
    # 最多蹭 0.18 个框高：草字头那两点、字顶那一横就在字身上方几像素处；
    # 蹭到 0.45 会一路走到上一行的底部（紧排扫描件行间只有十来个像素），
    # 行带整体上移，打码块就落在两行之间、字露在灰块外面。
    top_lim = max(Y0, int(a0 - (a1 - a0) * 0.18))
    t = best[0]
    while t > top_lim and rows[t - 1 - Y0] >= 2:
        t -= 1
    best = (t, best[1])
    # 墨迹再怎么长，也不能超出检测框上下各半个框高——超出就说明把邻行吃进来了，
    # 那会让「同一行」的聚类把两行并成一行（实测第 5 页就是这么把身份证号
    # 和上一行合并、打码块整体上移的）。
    lim = (a1 - a0) * 0.25
    return max(int(a0 - lim), best[0]), min(int(a1 + lim), best[1])


def _extend_to_ink_edge(gray, x0, x1, y0, y1, bh, side):
    """行尾/行首「定向扩边」：把裁剪框往一侧推到墨迹真正断开的地方。

    为什么不用固定比例补边：检测头在行末长串数字上会提前收边
    （实测「邮编:037008」只框到「0370」）。补边按字高比例算，0.85 倍不够、
    2.6 倍才够——而 2.6 倍会把邻列文字整段吃进来。比例法注定是猜。

    这里改看几何：边界那一列**还有墨迹**，就说明字被切成两半了，
    于是沿这一侧一直扩，直到连续一段空白（EXTEND_GAP_RATIO 倍行高）为止。
    左边界同理（行首被装订边切掉时）。没把握就原样返回，绝不做无根据的外扩。

    side: -1 = 向左扩，+1 = 向右扩。返回新的 (x0, x1)，单位像素。
    """
    H, W = gray.shape[:2]
    X0 = max(0, int(x0))
    X1 = min(W, int(x1))
    Y0 = max(0, int(y0))
    Y1 = min(H, int(y1))
    if X1 - X0 < 4 or Y1 - Y0 < 4:
        return X0, X1
    bh = max(4.0, float(bh))
    max_ext = int(round(bh * EXTEND_MAX_RATIO))
    gap_need = max(3, int(round(bh * EXTEND_GAP_RATIO)))
    if max_ext <= 0:
        return X0, X1

    # 扩边的搜索窗口：沿这一侧多取 max_ext 像素，纵向只取本行。
    # 纵向已经收在本行内，横向必须带上原框宽度——Otsu 阈值与「一列算不算有墨」
    # 都要靠框内文字本身来定；只截边界附近一小条时，纸面空白多的行会把阈值
    # 抬得过高、判不出墨，扩边直接失效（实测刁难文档 4 的张页就是这种）。
    if side > 0:
        sx0, sx1 = X0, min(W, X1 + max_ext)
    else:
        sx0, sx1 = max(0, X0 - max_ext), X1
    sub = gray[Y0:Y1, sx0:sx1]
    if sub.size == 0:
        return X0, X1
    thr = _otsu_thr(sub)
    thr = thr + (255.0 - thr) * 0.35
    dark = sub < max(60.0, thr)
    col_ink = dark.mean(axis=0)          # 每一列的墨迹占比
    n = col_ink.shape[0]
    need = max(1, int((Y1 - Y0) * 0.02))  # 一列里至少这么多像素才算有墨

    if side > 0:
        edge = n - (sx1 - X1)            # 「原框右边界」在 col_ink 里的下标
        if edge < 1 or edge >= n:
            return X0, X1
        # 边界列（原框内最后一列）得真有墨，否则说明本来就没切断，别乱扩
        if float(np.count_nonzero(dark[:, max(0, edge - 1):edge].sum(axis=0) >= need)) == 0:
            return X0, X1
        if col_ink[edge - 1] < EXTEND_EDGE_INK and col_ink[min(edge, n - 1)] < EXTEND_EDGE_INK:
            return X0, X1
        end = edge
        gap = 0
        found = False
        for i in range(edge, n):
            if np.count_nonzero(dark[:, i]) >= need:
                end = i
                gap = 0
            else:
                gap += 1
                if gap >= gap_need:
                    found = True
                    break
        # 找不到真正的断开处就一个字都不扩。扫描件纸面带噪、底纹没去干净时，
        # 整片都会被判成墨（实测刁难文档 4 的剖面全是 '#'），一路扩到上限
        # 就等于把左右邻栏整段吞进来。扩边的前提是「有几何边界可依」，
        # 没有边界时宁可按原框走——这也正是 I-01 判据的同一句话。
        if not found:
            return X0, X1
        # 把最后一列墨迹本身也算进来，再留一点抗锯齿余量
        new_x1 = min(W, sx0 + end + 1 + max(2, int(round(bh * 0.06))))
        return X0, max(X1, new_x1)
    else:
        edge = X0 - sx0
        if edge <= 0 or edge > n:
            return X0, X1
        if col_ink[edge] < EXTEND_EDGE_INK and col_ink[max(0, edge - 1)] < EXTEND_EDGE_INK:
            return X0, X1
        start = edge
        gap = 0
        found = False
        for i in range(edge, -1, -1):
            if np.count_nonzero(dark[:, i]) >= need:
                start = i
                gap = 0
            else:
                gap += 1
                if gap >= gap_need:
                    found = True
                    break
        if not found:
            return X0, X1
        new_x0 = max(0, sx0 + start - max(2, int(round(bh * 0.06))))
        return min(X0, new_x0), X1


def _rows_flat(gray, x0, x1, y0, y1, unit_h):
    """框里的字是不是「横平」的：左右各段墨迹顶边的高度差不超过 0.35 字高。

    手机拍的透视页面上，同一行字左右能差出十几像素；这种框横着一刀切，
    切点一头压上一头压下，按段报行带会让灰块浮到上一行（宁可整框采信）。
    横平的框切点就在真实行间缝上，可以放心按段报行带——灰块不再竖跨两行。
    """
    if unit_h is None or unit_h <= 1:
        return False
    H, W = gray.shape[:2]
    cx0 = max(0, int(x0))
    cx1 = min(W, int(x1))
    cy0 = max(0, int(y0))
    cy1 = min(H, int(y1))
    if cx1 - cx0 < 8 or cy1 - cy0 < 4:
        return False
    sub = gray[cy0:cy1, cx0:cx1]
    hist = np.bincount(sub.reshape(-1), minlength=256)
    csum = np.cumsum(hist)
    paper = max(0, min(255, int(np.searchsorted(csum, sub.size * 0.85))))
    dark = min(232.0, max(48.0, paper * 0.60))
    dm = sub < dark
    nchunk = 4
    cw = dm.shape[1] // nchunk
    if cw < 2:
        return False
    tops = []
    for k in range(nchunk):
        part = dm[:, k * cw:(k + 1) * cw]
        need_c = max(1, int(part.shape[1] * 0.03))
        rows = np.flatnonzero(part.sum(axis=1) >= need_c)
        if rows.size == 0:
            continue
        tops.append(float(rows[0]))
    if len(tops) < 2:
        return False
    return (max(tops) - min(tops)) <= unit_h * 0.35


def _split_rows(gray, x0, x1, y0, y1, unit_h, hint_top, hint_bottom):
    """一个检测框里压着两行字时，把它切成一段一行（与安卓端 splitRows 同构）。

    相机拍的公文行距紧、又带透视，PP-OCR 的检测头会把相邻几行连成一个连通域。
    整块送进识别网络，横向按 w*48/h 被压扁，18 位身份证只剩每字十来像素，
    只认得出中间一段；姓名也会被揉进乱码——第 1 页「某姓名」就是这么丢的。
    更隐蔽的是：识别出来的文字是几行拼的，框却是整块的，规则层按框取几何，
    打码块就浮到上一行去（用户看到的就是「灰块悬在字上方」）。

    判据全部相对、不针对任何一份文档调参：
      · 框高不到 1.25 个字高，不切（单行框本来就有一倍半到两倍字高）；
      · 在框内找「整行都白」的空白段：纸面亮度取 85% 分位，墨迹门槛取纸面的
        0.60——Otsu 在「大片白纸 + 少量灰字」的拍照件上会把纸纹判成墨，
        行间空白永远找不到（这是老实现从不切行的直接原因）；
      · 空白段上下都要有「至少 0.30 个字高」的墨迹（框边留白不算行间缝），
        空白段本身不窄于 0.06 个字高（实测这份材料真实行间只有 7 像素）。
      · **所有**合格空白段都用来切，不限制「一刀」：一个框压着三行时只切一刀，
        总有一段仍是两行，行带照样跨行、打码块照样浮上去。老实现要求切完
        两段都不高于 1.7 字高，三行框因此一个合格切点都没有，退化成不切。
        现在改成「先按所有缝切，再逐个检查切出来的段」：段高仍超过 1.7 字高的，
        在那一段自己的中段补一刀（挑墨迹最少的一行）。

    返回 [(abs_y0, abs_y1), ...]；空列表表示不切（整框只有一行）。
    """
    if unit_h is None or unit_h <= 1:
        return []
    H, W = gray.shape[:2]
    cx0 = max(0, int(x0))
    cx1 = min(W, int(x1))
    cy0 = max(0, int(y0))
    cy1 = min(H, int(y1))
    if cx1 - cx0 < 4 or cy1 - cy0 < 4:
        return []
    hT = max(0, int(round(hint_top)) - cy0)
    hB = min(cy1 - cy0, int(round(hint_bottom)) - cy0)
    if hB - hT < unit_h * 1.35:
        return []
    # 开关：切行在「行与行横平竖直」的扫描件上是对的，但这份材料是手机拍的
    # 申请表——整页带透视，同一行左右的纵坐标差出十几像素，相邻两行在检测层
    # 连成一个 L 形连通域。这种框用横着一刀切，切出来的「段」必然一头压上、
    # 一头压下：切出来的行带比真实行整体高出一行，打码块就浮到上一行去，
    # 露出来的偏偏是姓名和住址。整框采信虽然块偏大，但盖得住字——隐私工具
    # 宁可多盖，不可漏盖。
    if not _ROW_SPLIT:
        return []

    sub = gray[cy0:cy1, cx0:cx1]
    band = sub[max(0, hT):hB]
    if band.size < 16:
        return []
    hist = np.bincount(band.reshape(-1), minlength=256)
    csum = np.cumsum(hist)
    paper = int(np.searchsorted(csum, band.size * 0.85))
    paper = max(0, min(255, paper))
    dark = min(232.0, max(48.0, paper * 0.60))
    dm = sub < dark
    # 先剔掉「几乎整列都是墨」的列：页边装订线的黑影、竖排批注、表格竖线都属于
    # 这一类。它们从头到尾都是深色，横投影里每一行都被它们垫高，行间缝永远
    # 降不到门槛以下——一个压着三行的框因此一个切点都找不到，行带整体跨行，
    # 打码块就浮到上一行（实测第 1 页申请人这一块的病根）。
    colfrac = dm.mean(axis=0)
    keep = colfrac < 0.5
    if keep.sum() >= max(16, (cx1 - cx0) // 8):
        dm = dm[:, keep]
    width_eff = max(1, int(dm.shape[1]))
    need = max(2, int(width_eff * 0.006))
    rows = dm.sum(axis=1)

    def mid_cut(a, b):
        """在 [a,b) 里挑墨迹最少的一行切开；不像行间缝就放弃。

        单行框被误判成两行时，中段全是笔画，硬切会把一个字劈成两半，
        识别两段都成乱码，所以要用「相对本段墨迹量」的判据把这种情况挡掉。
        """
        if b - a < unit_h * 1.45:
            return None
        seg = rows[a:b]
        ink = seg[seg >= need]
        if ink.size < 4:
            return None
        med = float(np.median(ink))
        lo = max(a + 1, int((a + b) / 2.0 - unit_h * 0.35))
        hi = min(b - 1, int((a + b) / 2.0 + unit_h * 0.35))
        if hi <= lo + 1:
            return None
        k = min(range(lo, hi), key=lambda yy: int(rows[yy]))
        # 门限放得比较松（0.75 倍中位墨迹）：紧排扫描件的行间缝常常还压着纸纹、
        # 上一行的下伸笔画，投影永远回不到 0。真正的「这是一行」由上面的
        # 1.45 字高门槛挡着——单行框根本进不到这里。
        if int(rows[k]) > med * 0.75:
            return None
        return k + 1

    # 1) 所有「整行都白」且两侧都有墨的缝
    cuts = []
    # 2) 分块法失效时退回「整行都白」的缝
    if not cuts:
        gap_min = max(2.0, unit_h * 0.06)
        y = hT
        while y < hB:
            if rows[y] >= need:
                y += 1
                continue
            j = y
            while j + 1 < hB and rows[j + 1] < need:
                j += 1
            b = j + 1
            up = int((rows[hT:y] >= need).sum())
            dn = int((rows[b:hB] >= need).sum())
            if (b - y >= gap_min and up >= unit_h * 0.30 and dn >= unit_h * 0.30):
                c = (y + b) // 2
                # 相邻两条缝离得太近（不到 0.7 字高）只留一条，避免同一处切两刀
                if all(abs(c - q) >= unit_h * 0.7 for q in cuts):
                    cuts.append(c)
            y = b

    if not cuts:
        # 找不到整行白：紧排扫描件行间只有几像素，还常压着页边竖排字/装订线的墨，
        # 整行投影永远不会真正变白。框高已经明显是两行，就在中段挑墨最少的一行切。
        c = mid_cut(hT, hB)
        if c is None:
            return []
        cuts = [c]

    cuts.sort()
    segs, prev = [], 0
    for c in cuts:
        segs.append((prev, c))
        prev = c
    segs.append((prev, cy1 - cy0))

    # 每段收紧到自己的墨迹范围再各留一点边：切点落在行间缝中间，段的两端是空白，
    # 直接按切点裁剪看着没问题，但框会带上半行空白——竖直方向上算法再量一次墨迹
    # 就能收回来；不收紧的话，压在段边界上的碎屑（上一行的下伸笔画）会被识别成
    # 半截字，凭空多出一个假命中。
    pad = max(1, int(round(unit_h * 0.12)))
    trimmed = []
    for a, b in segs:
        idx = np.flatnonzero(rows[a:b] >= need)
        if idx.size < 2:
            continue
        # 收紧时不许越过切点：越过去就把邻行的下半截带进来，同一段文字会被
        # 识别两遍，凭空多出一个假命中（实测多出过「藏人杯利坊」这种乱码人名）。
        t0 = max(a, a + int(idx[0]) - pad)
        t1 = min(b, a + int(idx[-1]) + 1 + pad)
        if t1 - t0 >= max(6, int(unit_h * 0.45)):
            trimmed.append((t0, t1))
    if len(trimmed) >= 2:
        segs = trimmed
    elif trimmed:
        segs = trimmed

    # 2) 切完仍高于 1.7 字高的段：这是「三行只找到一条缝」之类的情况，再补一刀
    out = []
    for a, b in segs:
        if (b - a) > unit_h * 1.7:
            c = mid_cut(a, b)
            if c is not None and (c - a) >= unit_h * 0.55 and (b - c) >= unit_h * 0.55:
                out.append((cy0 + a, cy0 + c))
                out.append((cy0 + c, cy0 + b))
                continue
        out.append((cy0 + a, cy0 + b))
    return out


def _skew_score(gray, angle):
    """把灰度图按 angle 转一下，看「行与行之间」的投影跳变有多锋利

    文字排得越正，水平投影的行间空隙越干净，相邻两行投影差的方差就越大。
    这就是最经典也最省算力的倾斜估计，不需要 OpenCV、不需要霍夫变换。
    """
    from PIL import Image
    b = np.asarray(Image.fromarray(gray).rotate(angle, resample=Image.BILINEAR,
                                               fillcolor=255)) < 165
    prof = b.sum(1).astype(np.float32)
    d = np.diff(prof)
    # 极端小的页面（几像素高）取不到相邻行，方差无意义，直接当 0 分：
    # 否则 numpy 会打一串 "Degrees of freedom <= 0 / invalid value" 警告，
    # 用户看到日志里刷红字会以为是出错。
    if d.size < 2:
        return 0.0
    return float(np.var(d))


def estimate_skew(gray, limit=SKEW_MAX):
    """估计页面倾斜角（度）。返回值直接拿去 `Image.rotate()` 就能摆正。

    先 0.25 度粗扫，再在最优值附近 0.05 度细扫——实测误差在 0.1 度以内，
    够用且总耗时只有十几毫秒（在缩到 600 px 的灰度图上算）。
    手机拍照、平板扫描仪的页面几乎都带 0.3~2 度的歪，歪着检测会整行整行地丢，
    所以这一步不是可选的优化，是准不准的前提。
    """
    from PIL import Image
    im = Image.fromarray(gray)
    w, h = im.size
    s = 600.0 / max(w, h)
    if s < 1.0:
        im = im.resize((max(1, int(w * s)), max(1, int(h * s))), Image.BILINEAR)
        w, h = im.size
    a = np.asarray(im)
    best, best_v = 0.0, _skew_score(a, 0.0)
    t = -limit
    while t <= limit + 1e-9:
        v = _skew_score(a, t)
        if v > best_v:
            best, best_v = float(t), v
        t += 0.25
    t = best - 0.35
    while t <= best + 0.35 + 1e-9:
        v = _skew_score(a, t)
        if v > best_v:
            best, best_v = float(t), v
        t += 0.05
    return best


def _unrotate_box(x0, y0, x1, y1, cx, cy, deg):
    """把「摆正后图像」里的框，换算回「原图」坐标（四角取外接矩形）"""
    if not deg:
        return x0, y0, x1, y1
    import math
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    xs, ys = [], []
    for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        dx, dy = x - cx, y - cy
        xs.append(ca * dx - sa * dy + cx)
        ys.append(sa * dx + ca * dy + cy)
    return min(xs), min(ys), max(xs), max(ys)



def _pick_zoom(page, base=None):
    """按页面里图片的原始分辨率挑渲染倍率

    300 dpi 扫进来的扫描件，如果还按 180 dpi 渲染，等于先把扫描的分辨率扔掉一半，
    再做识别——首当其冲的就是「一长串相同数字」和号码末尾几位（实测 15900002222
    会被读成 1590002222）。所以这里按原图的实际像素密度往上抬，抬到 300 dpi 为止；
    本来就模糊的 150 dpi 图不会被无意义地放大，速度和以前一样。
    """
    lo = float(base or RENDER_ZOOM)
    dpi = 0.0
    try:
        for info in page.get_image_info():
            bbox = info.get("bbox")
            iw = float(info.get("width") or 0)
            ih = float(info.get("height") or 0)
            if not bbox or iw < 1 or ih < 1:
                continue
            w_pt = max(1e-6, bbox[2] - bbox[0])
            h_pt = max(1e-6, bbox[3] - bbox[1])
            dpi = max(dpi, iw * 72.0 / w_pt, ih * 72.0 / h_pt)
    except Exception:
        dpi = 0.0
    if dpi <= 0:
        return lo
    return max(lo, min(RENDER_ZOOM_MAX, round(dpi / 72.0, 2)))


def _components(mask):
    """二值图的 8 连通域标注，返回 [(x0, y0, x1, y1)]

    用「行游程 + 并查集」实现，避免引入 OpenCV：
    逐行取出连续为 True 的区间，和上一行有重叠（含斜接）的区间合并。
    """
    h, w = mask.shape
    parent = []

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    rows = []
    prev_runs = ()
    for y in range(h):
        row = mask[y]
        if not row.any():
            rows.append(())
            prev_runs = ()
            continue
        d = np.diff(np.concatenate(([0], row.view(np.int8), [0])))
        starts = np.flatnonzero(d == 1).tolist()
        ends = np.flatnonzero(d == -1).tolist()
        cur = []
        for s, e in zip(starts, ends):
            rid = len(parent)
            parent.append(rid)
            for ps, pe, pid in prev_runs:
                if ps <= e and s <= pe:
                    union(rid, pid)
            cur.append((s, e, rid))
        rows.append(tuple(cur))
        prev_runs = cur

    agg = {}
    for y, runs in enumerate(rows):
        for s, e, rid in runs:
            r = find(rid)
            box = agg.get(r)
            if box is None:
                agg[r] = [s, y, e, y + 1]
            else:
                if s < box[0]:
                    box[0] = s
                if e > box[2]:
                    box[2] = e
                box[3] = y + 1
    return [(v[0], v[1], v[2], v[3]) for v in agg.values()]


# ---------------------------------------------------------------------------
# 识别标签表
# ---------------------------------------------------------------------------

def _load_chars(path):
    """PP-OCR 的解码表：下标 0 是 blank，1..N 是字典字，最后一个是空格"""
    chars = [""]
    with open(path, encoding="utf-8") as f:
        for line in f:
            chars.append(line.rstrip("\n").rstrip("\r"))
    chars.append(" ")
    return chars


# ---------------------------------------------------------------------------
# 引擎
# ---------------------------------------------------------------------------

class OcrEngine(object):
    """一个进程内共用一个引擎（模型加载约 0.2–0.6 秒，别反复建）"""

    _singleton = None
    _lock = threading.Lock()

    def __init__(self, models: str = "", threads: int = 0,
                 det_model: str = "", rec_model: str = "", dict_name: str = ""):
        import onnxruntime as ort

        d = models or model_dir()
        if not d:
            raise RuntimeError(why_unavailable() or "OCR 模型不存在")
        _det_name = det_model or DET_MODEL
        _rec_name = rec_model or REC_MODEL
        _dict_name = dict_name or REC_DICT

        so = ort.SessionOptions()
        so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        if threads > 0:
            so.intra_op_num_threads = threads
        else:
            # 低配机器上别把核占满：留一个给界面线程
            cpu = os.cpu_count() or 2
            so.intra_op_num_threads = max(1, min(4, cpu - 1))
        so.log_severity_level = 3

        self.det = ort.InferenceSession(os.path.join(d, _det_name),
                                        sess_options=so,
                                        providers=["CPUExecutionProvider"])
        self.rec = ort.InferenceSession(os.path.join(d, _rec_name),
                                        sess_options=so,
                                        providers=["CPUExecutionProvider"])
        self._det_in = self.det.get_inputs()[0].name
        self._rec_in = self.rec.get_inputs()[0].name
        self.chars = _load_chars(os.path.join(d, _dict_name))

    @classmethod
    def get(cls):
        with cls._lock:
            if cls._singleton is None:
                cls._singleton = OcrEngine()
            return cls._singleton

    # -- 检测 ---------------------------------------------------------------
    def _detect(self, img):
        """img: HxWx3 uint8（已经缩到 DET_LIMIT 以内，未补齐）

        返回检测图坐标系下的 [(x0, y0, x1, y1, score)]
        """
        h, w = img.shape[:2]
        ph = (32 - h % 32) % 32
        pw = (32 - w % 32) % 32
        if ph or pw:
            img = np.pad(img, ((0, ph), (0, pw), (0, 0)), mode="constant", constant_values=255)

        x = img.astype(np.float32) / 255.0
        x = (x - _MEAN) / _STD
        x = np.ascontiguousarray(x.transpose(2, 0, 1)[None], dtype=np.float32)

        prob = self.det.run(None, {self._det_in: x})[0][0, 0]
        # 概率图尺寸 = 补齐后的输入尺寸（PP-OCR det 输出与输入同尺寸）
        sx = w / float(prob.shape[1])
        sy = h / float(prob.shape[0])

        mask = prob > DET_THRESH
        if not mask.any():
            return []

        out = []
        for x0, y0, x1, y1 in _components(mask):
            bw = x1 - x0
            bh = y1 - y0
            if bw < MIN_BOX_SIDE or bh < MIN_BOX_SIDE:
                continue
            # 置信度只统计「框内真正被判为文字的那些像素」。
            # 以前算的是外接矩形内的平均概率，而一整行长句的矩形里大部分是
            # 字间空隙与行间空白，平均值被稀释到 0.25 上下，低于 BOX_THRESH
            # 0.50 就被整条丢掉了——表现就是「短片段能检出、整行长句全漏」。
            # 这也是长文本判决书大量漏检的主因（同一页可以从 8 个框变成 18 个）。
            sub_m = mask[y0:y1, x0:x1]
            if not sub_m.any():
                continue
            score = float(prob[y0:y1, x0:x1][sub_m].mean())
            if score < BOX_THRESH:
                continue
            # unclip：按「面积 / 周长」外扩，把笔画框撑成整行框。
            # 但外扩是各向同性的，而这两个方向的需求正好相反：
            #   · 水平：必须留够余量，否则行首行尾的字会被切掉半个
            #     （实测「出生日期」被读成「出生期」、「1994年3月8日」丢「日」）；
            #   · 垂直：绝不能大，长行按公式会扩到 0.8 倍行高，直接把上下
            #     相邻行吞进裁剪框，识别出来是「楼2单元…楼2执行人…」这种半截串。
            # 所以横向照公式扩，纵向压到 0.12 倍行高。
            d = bw * bh * UNCLIP_RATIO / (2.0 * (bw + bh) + 1e-6)
            dx = d
            # 纵向只对「细长行」收紧；短框（姓名、日期这类）仍然各向同性地扩，
            # 收紧它们会把字的上下沿切掉，OCR 会把「出生日期」读成「出生期」。
            dy = min(d, bh * UNCLIP_MAX_RATIO_Y) if bw >= 6 * bh else d
            # 第 6/7 个值：外扩**之前**的原始上下边。外扩是给识别留余量的，
            # 里面已经含了相邻行；字形高度只能取原始紧框，否则打码块会盖到上下行。
            out.append(((x0 - dx) * sx, (y0 - dy) * sy,
                        (x1 + dx) * sx, (y1 + dy) * sy, score,
                        y0 * sy, (y1 + 1) * sy,
                        x0 * sx, (x1 + 1) * sx))
        return out

    # -- 识别 ---------------------------------------------------------------
    def _rec_batch(self, crops):
        """crops: [HxWx3 uint8] → [(text, [(char, x0_frac, x1_frac, conf)])]"""
        if not crops:
            return []
        tensors, meta = [], []
        for crop in crops:
            h, w = crop.shape[:2]
            if h < 2 or w < 2:
                tensors.append(None)
                meta.append((0, 0))
                continue
            nw = max(8, int(round(w * REC_HEIGHT / float(h))))
            nw = min(nw, REC_MAX_W)
            nw += (4 - nw % 4) % 4
            img = _resize_rgb(crop, nw, REC_HEIGHT)
            t = img.astype(np.float32) / 255.0
            t = (t - 0.5) / 0.5
            tensors.append(np.ascontiguousarray(t.transpose(2, 0, 1), dtype=np.float32))
            meta.append((nw, w))

        idxs = [i for i, t in enumerate(tensors) if t is not None]
        if not idxs:
            return [("", [])] * len(crops)
        # 同一批里各行宽度不同，按批内最大宽度在归一化后补 0（与 PaddleOCR 一致）
        wide = max(tensors[i].shape[2] for i in idxs)
        padded = []
        for i in idxs:
            t = tensors[i]
            if t.shape[2] < wide:
                t = np.pad(t, ((0, 0), (0, 0), (0, wide - t.shape[2])), mode="constant")
            padded.append(t)
        batch = np.stack(padded, axis=0)
        preds = self.rec.run(None, {self._rec_in: batch})[0]

        results = [("", [])] * len(crops)
        for k, i in enumerate(idxs):
            pred = preds[k]                       # (T, 6625)
            idx = pred.argmax(1)
            conf = pred.max(1)
            nw, orig_w = meta[i]
            t_count = float(pred.shape[0])
            # 时间步铺满的是「补零后的宽度」，换算回本行实际宽度
            k_w = (wide / float(nw)) if nw else 1.0

            # CTC 去重：相邻同类合并成一个字，同时记下它的时间步区间
            groups = []
            prev = -1
            for t in range(pred.shape[0]):
                c = int(idx[t])
                if c == prev:
                    if groups and c != 0:
                        groups[-1][2] = t + 1
                        groups[-1][3].append(float(conf[t]))
                    continue
                prev = c
                if c != 0:
                    groups.append([c, t, t + 1, [float(conf[t])]])

            txt, chars = [], []
            for c, t0, t1, cs in groups:
                ch = self.chars[c] if c < len(self.chars) else ""
                if not ch:
                    continue
                ch = fold_width(ch)
                # 时间步区间 → 行内横向比例（缩放保持宽高比，可直接换算）
                f0 = min(1.0, (t0 / t_count) * k_w)
                f1 = min(1.0, (t1 / t_count) * k_w)
                if ch.strip() and f1 > f0:
                    chars.append((ch, f0, f1, sum(cs) / len(cs)))
                txt.append(ch)
            results[i] = ("".join(txt), chars)
        return results

    # -- 对外接口 -----------------------------------------------------------
    def page_lines(self, page, zoom: float = None, min_conf: float = 0.0, on_stage=None, clip=None,
                   quarter: int = 0):
        """把一页渲染出来做 OCR，返回 [(text, entries)]

        entries 与 `pdfmask._visual_lines()` 同构：(字, Rect) 或 (" ", None)，
        Rect 用**页面显示坐标**（与 redact 用的坐标系一致）。

        on_stage(frac)：本页内部的粗略进度（0~1），只给界面的「当前页」进度条用。
        """
        def stage(f):
            if on_stage is not None:
                try:
                    on_stage(f)
                except Exception:
                    pass

        stage(0.05)
        z = float(zoom) if zoom else _pick_zoom(page)
        ox = float(clip.x0) if clip is not None else 0.0
        oy = float(clip.y0) if clip is not None else 0.0
        pix = render_page(page, z, clip=clip, alpha=False, colorspace=CS_RGB)
        W0, H0 = pix.width, pix.height
        full = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
        quarter = int(quarter or 0) % 4
        if quarter:
            # 横拍/倒置扫描页：先把渲染图转正再送检测识别（坐标最后再旋回原页）
            full = np.ascontiguousarray(np.rot90(full, quarter))
        stage(0.15)

        # 先摆正再检测：扫描件 / 拍照件几乎都带零点几度的歪，
        # 歪着送进检测网络，整行会被漏掉（实测 0.9 度就能让 15 行只剩 5 行）。
        gray_small = full[::4, ::4].mean(axis=2).astype(np.uint8)
        rot = estimate_skew(gray_small)
        if abs(rot) >= SKEW_MIN:
            from PIL import Image
            full = np.ascontiguousarray(np.asarray(Image.fromarray(full).rotate(
                rot, resample=Image.BICUBIC, fillcolor=(255, 255, 255))))
        else:
            rot = 0.0
        rc_x, rc_y = full.shape[1] / 2.0, full.shape[0] / 2.0

        # 极低对比度的纸面页先拉一次黑白场再送进网络（灰字 + 泛黄底是
        # 扫描件漏检的头号原因）；有明显光照渐变的，先把光照除掉再拉伸，
        # 否则暗区会被压死、行与行粘成一片。正常页面这两步都不生效。
        if has_gradient(full):
            work = normalize_contrast(flatten_illumination(full), wide_gate=True)
            # 检测另用一张「只拉对比度、不去光照」的图：去光照会把纸面和行间
            # 空隙一起压灰，检测头在行间也能输出概率，相邻两行于是连成一个
            # 连通域（实测同一页：去光照后 49 个框里只有 33 个是单行，不去光照
            # 有 38 个）。识别仍然用去光照那张——灰度字必须先把光照除掉才认得出。
            # 两张图尺寸完全一致，坐标通用。
            det_img = normalize_contrast(full, wide_gate=True)
        else:
            work = normalize_contrast(full)
            det_img = work

        h, w = full.shape[:2]
        scale = min(1.0, DET_LIMIT / float(max(h, w)))
        small = (_resize_rgb(det_img, int(round(w * scale)), int(round(h * scale)))
                 if scale < 1.0 else det_img)
        boxes = self._detect(small)
        stage(0.45)
        if not boxes:
            stage(1.0)
            return []

        # 裁到全分辨率图上做识别：检测只要位置，识别要好像素
        inv = 1.0 / scale
        gray_full = work[:, :, 0]      # 量墨迹用，零拷贝，扫描件灰度足够
        # 单行字高：判断「一个框里压了几行」全靠它。用紧框中位数——
        # 跨行框的紧框本身是两行高，落在分布上端，不会把基准抬高（同安卓端）。
        unit_h = 0.0
        if boxes:
            hs = sorted((b[6] - b[5]) * inv for b in boxes)
            unit_h = hs[len(hs) // 2]
            # 检测碎成小块时（低质量拍照件会把一行拆成十来个碎片），按这个
            # 「字高」去切只会把字劈成两半。判据：连框高的一半都够不上，
            # 说明这些框不是完整的字/行，直接放弃切分——宁可漏切，不能切错。
            boxes_h = sorted((b[3] - b[1]) * inv for b in boxes)
            if boxes_h and unit_h < boxes_h[len(boxes_h) // 2] * 0.5:
                unit_h = 0.0

        plans = []      # (裁剪上, 裁剪下, 裁剪左, 裁剪右, 紧框上, 紧框下, 是否切过段)
        for bx in boxes:
            x0, y0, x1, y1, sc, raw_y0, raw_y1, raw_x0, raw_x1 = bx
            X0 = max(0, int(x0 * inv))
            Y0 = max(0, int(y0 * inv))
            X1 = min(w, int(x1 * inv) + 1)
            Y1 = min(h, int(y1 * inv) + 1)
            if X1 - X0 < 4 or Y1 - Y0 < 4:
                continue
            # 检测框常常比实际字形窄一点点（笔画细的末位数字尤其容易掉），
            # 按字高比例补边：既让识别看到完整字形，也让打码块盖住边缘不留白
            bh = Y1 - Y0
            pad_x = max(2, int(round(bh * PAD_RATIO)))
            pad_y = max(2, int(round(bh * 0.20)))
            cx0 = max(0, X0 - pad_x)
            cx1 = min(w, X1 + pad_x)
            cy0 = max(0, Y0 - pad_y)
            cy1 = min(h, Y1 + pad_y)
            # 固定比例补边之外，再按墨迹做一次定向扩边：检测头在行末长串
            # 数字上会提前收边（邮编 037008 只框到 0370、电话少末位），
            # 补边比例猜不准，改由「边界列是否还有墨」决定要不要往两侧推。
            # 判据必须用**检测头的原始紧框边**：pad 出来的那几十像素本身就是
            # 空白，拿 pad 后的边界去问「这一列有墨吗」，无异于问相邻列有没有字
            # （表格里同一水平线上左右两栏会把对方认成「我没写完」）——
            # 实测刁难文档 4 因此把整行推到邻栏，姓名被读成「季秀英」。
            ry0_ = max(0, int(round(raw_y0 * inv)))
            ry1_ = min(h, int(round(raw_y1 * inv)) + 1)
            bh_ = max(4, ry1_ - ry0_)
            rx0_ = max(0, int(round(raw_x0 * inv)))
            rx1_ = min(w, int(round(raw_x1 * inv)))
            nx0, nx1 = _extend_to_ink_edge(gray_full, rx0_, rx1_, ry0_, ry1_, bh_, -1)
            cx0 = min(cx0, nx0)
            nx0, nx1 = _extend_to_ink_edge(gray_full, nx0, nx1, ry0_, ry1_, bh_, +1)
            cx1 = max(cx1, nx1)
            # 原始紧框的上下边（页面像素）：识别用外扩后的裁剪，定字高用这个
            ry0 = max(0, int(round(raw_y0 * inv)))
            ry1 = min(h, int(round(raw_y1 * inv)) + 1)
            # 一个框里压着两行字时必须切开分别识别：整条一起送进去，
            # 横向被按 w*48/h 压扁（h 变两行高），18 位号码只剩十来位；
            # 同时字框也成了两行高，打码块会压到邻行。与安卓端 splitRows 同构。
            segs = _split_rows(gray_full, cx0, cx1, cy0, cy1, unit_h, ry0, ry1)
            if segs:
                # 横平的框：切点就在真实行间缝上，按段报行带（灰块只盖这一行，
                # 不再竖跨两行）；整框识别只在透视/歪斜的框上保留，用来补跨段文字。
                flat = _rows_flat(gray_full, cx0, cx1, cy0, cy1, unit_h)
                for sy0, sy1 in segs:
                    if sy1 - sy0 >= 6:
                        # 透视/歪斜的框：识别用切出来的段（整条一起送进去会被压扁、漏字），
                        # 报告出去的行带却用整个检测框——按段报出去行带会比真实行整体
                        # 高出一行，打码块浮到上一行，露出来的偏偏是姓名和住址。
                        # 宁可整框采信（块偏大），也不能报半行。
                        if flat:
                            plans.append((sy0, sy1, cx0, cx1, sy0, sy1, True))
                        else:
                            plans.append((sy0, sy1, cx0, cx1, ry0, ry1, True))
                if not flat:
                    # 再把整框送进去识别一遍，两次结果互补：切段后每段文字清楚，
                    # 姓名、号码能认准；但这份材料整页带透视，切点常常落在行中间，
                    # 一句话会被拦腰截断（「某省某市住址」的尾巴掉进下一段）。整框
                    # 识别认得准跨段的住址、省市，认不准姓名——两条都报，矩形都是
                    # 同一个整框，重叠打码不碍事，漏盖才是事故。
                    plans.append((cy0, cy1, cx0, cx1, ry0, ry1, False))
            else:
                plans.append((cy0, cy1, cx0, cx1, ry0, ry1, False))

        if not plans:
            stage(1.0)
            return []

        patches = [work[a[0]:a[1], a[2]:a[3]] for a in plans]
        recs = []
        n_batches = max(1, (len(patches) + REC_BATCH - 1) // REC_BATCH)
        for bi, i in enumerate(range(0, len(patches), REC_BATCH)):
            recs.extend(self._rec_batch(patches[i:i + REC_BATCH]))
            stage(0.45 + 0.45 * (bi + 1) / n_batches)

        items = []
        for (py0, py1, px0, px1, ry0, ry1, was_split), (text, chars) in zip(plans, recs):
            if not text.strip():
                continue
            if min_conf > 0 and chars and (sum(c[3] for c in chars) / len(chars)) < min_conf:
                continue
            bh = py1 - py0
            pad_x = bh * PAD_RATIO
            # 外扩框只用来算「同一行」的聚类容差
            pbx0, pby0, pbx1, pby1 = _unrotate_box(px0, py0, px1, py1, rc_x, rc_y, rot)
            # 字形的上下边：检测概率图的紧框只圈得住字身，「大」的上横、「同」
            # 的下框常留在框外，打码块于是只盖住半个字。这里改用量真实墨迹。
            # 切过段的框，紧框对单段已经没有意义（它是两行高），直接把段本身
            # 当搜索带——段是按墨迹投影切出来的，边界就是这一行的墨迹上界。
            # 切过段的框，段边界本身就是按墨迹投影切出来的行间缝，再去「量紧
            # 墨迹」只会把它收成其中一行的一部分：识别用的裁剪是全段，报告出去
            # 的矩形却只盖住半段，打码块于是只压住字的上半截（用户看到的就是
            # 「框偏上、字的下半截露在灰块下面」）。切过的段一律整段采信。
            if not was_split and (ry1 - ry0) <= (unit_h or bh) * 1.35:
                # 只有「单行框」才去量紧墨迹：一个框里压着两行而没切开时，
                # 量出来的墨迹只是其中一行的（多数是上面那行），把这个窄带当
                # 行带报出去，打码块就落在上一行、下面那行整行露着。
                # 这种框宁可整框采信（块偏大，但盖得住），也不能报半行。
                ink = _ink_bounds(gray_full, px0, px1, ry0, ry1, bh * 0.18, (ry0, ry1))
                if ink:
                    # 只许往外扩，绝不往里收：检测框本来就「贴着字顶、掐着字底」，
                    # 量出来的紧墨迹常常只是字身中段那一横（实测「某姓名」量出
                    # 11.7pt，字高 37pt），按它收窄就把字的上半截和下半截一起
                    # 露在灰块外面。宁可多盖一行白纸，不可漏半个字。
                    ry0 = min(ry0, ink[0])
                    ry1 = max(ry1, ink[1])
            # 抗锯齿、JPEG 压缩后的浅灰边缘肉眼仍能看出字形轮廓，上下再留 10%
            ih = ry1 - ry0
            m = max(2, int(round(ih * 0.10)))
            ry0 = max(0, ry0 - m)
            ry1 = min(h, ry1 + m)
            bx0, by0, bx1, by1 = _unrotate_box(px0, ry0, px1, ry1, rc_x, rc_y, rot)
            if os.environ.get("PDFMASK_DEBUG_ITEMS"):
                print("DBG plan py%d..%d px%d..%d ry%d..%d split=%s -> y%.1f..%.1f x%.1f..%.1f 「%s」" % (
                    py0, py1, px0, px1, ry0, ry1, was_split,
                    by0 / z, by1 / z, bx0 / z, bx1 / z, text))
            items.append({
                "text": text,
                "chars": chars,
                "x0": bx0 / z + ox, "y0": by0 / z + oy,
                "x1": bx1 / z + ox, "y1": by1 / z + oy,
                "tight": True,
                "tol": max(1.0, (pby1 - pby0) / z),
            })

        # 检测概率图的紧框仍会含一点出血（低对比度拍照件能到 1 个行距），
        # 直接用会把打码块蹭到上一行。按本页行距封顶。
        # 0.68 这个上限是旧的「检测框≈字身 2/3」时代的经验值，会把刚量准的
        # 墨迹高度又压回 2/3（实测某页字高 38 被压成 30，正是
        # 「地名下半截还能认出来」的直接原因）。改成 0.92：中文本就排得紧，
        # 字高约等于行距的 0.85，0.92 既不会盖到邻行，也不再把字裁掉一块。
        if items:
            cys = sorted((it["y0"] + it["y1"]) / 2.0 for it in items)
            gaps = [b - a for a, b in zip(cys, cys[1:]) if b - a > 1.0]
            if gaps:
                gaps.sort()
                # 取 75 分位而不是中位数：同一行被检测头切成几个框时，相邻框的
                # 中心差只有几 pt（行内碎片），中位数会被它们拉低，算出来的「行
                # 距」偏小，兜底高度和封顶高度就都跟着缩水——实测第 4 页因此
                # 没能把「某姓名」的框补够高。行间间距在分布的高端。
                pitch = gaps[min(len(gaps) - 1, len(gaps) * 3 // 4)]
                cap = pitch * 0.92
                # 反过来也兜一次底：DBNet 对小字给的框常常只有字高的一半
                # （实测「某姓名」框高 11.7pt，字高约 26pt），打码块只盖住字的
                # 上半截，下半截露在外面照样认得出。按行距给最小高度，只向下补。
                # 但最小高度不能直接取 0.80×行距：正常行距约为字高的 2 倍时，
                # 这个值会把本来贴合的检测框撑高近一倍，灰块上下各压到邻行
                # （图片版 I1 的框高 20.8pt vs 字高 12.6pt，连盖三行）。
                # 用「本页框中位高度 × 1.25」封顶，只补真正偏矮的框。
                _hs = sorted(max(0.0, it["y1"] - it["y0"]) for it in items)
                _medh = _hs[len(_hs) // 2] if _hs else 0.0
                minh = min(pitch * 0.80, max(pitch * 0.30, _medh * 1.25))
                for it in items:
                    h = it["y1"] - it["y0"]
                    if h > cap:
                        # 上边保住，只从下面收：上面可能刚为草字头的两个小点
                        # 补过边，按中心对称压回去等于把补的那一截又切掉
                        # （安卓端就是这么丢的草字头）。
                        it["y1"] = it["y0"] + cap
                    elif h < minh:
                        # 双向补：检测框可能贴着字顶掐着字底，也可能整体偏下
                        # （实测刁难文档「某派件员」框顶落在字身中间，只向下补会
                        # 把字的上半截露在外面）。宁可上下都多盖一点。
                        add = (minh - h) / 2.0
                        it["y0"] = max(0, it["y0"] - add)
                        it["y1"] = it["y1"] + add

        stage(0.95)
        out = _group_lines(items)
        out = [_latin_respace(t, e) for (t, e) in out]
        if quarter:
            # 把旋转后图上的坐标映射回原页（顺时针/逆时针 90°、180° 均按像素角点反算）
            def _map_rect(r):
                rx0, ry0 = (r.x0 - ox) * z, (r.y0 - oy) * z
                rx1, ry1 = (r.x1 - ox) * z, (r.y1 - oy) * z
                if quarter == 1:      # np.rot90(...,1) 逆时针 90°
                    xo0, xo1 = W0 - ry1, W0 - ry0
                    yo0, yo1 = rx0, rx1
                elif quarter == 2:
                    xo0, xo1 = W0 - rx1, W0 - rx0
                    yo0, yo1 = H0 - ry1, H0 - ry0
                else:                 # quarter == 3 逆时针 270°（顺时针 90°）
                    xo0, xo1 = ry0, ry1
                    yo0, yo1 = H0 - rx1, H0 - rx0
                return Rect(xo0 / z + ox, yo0 / z + oy, xo1 / z + ox, yo1 / z + oy)
            out = [(t, [(c, _map_rect(r) if r is not None else None) for c, r in e])
                   for t, e in out]
        stage(1.0)
        return out


# 英文/拉丁词表：中文识别模型对英文不输出空格（JohnSmith / 742EvergreenTerrace），
# 靠字符形状/驼峰/词表把词边界补回来，英文姓名、地址、分组卡号规则才有机会命中。
_OCR_LEX = set("""
the and of to in on at for with from by as is are was were be been this that will shall has have
not but or if an a than then when where which who whom whose what how its their there here
signed sign signs agree agrees agreed attend attended call called contact contacted confirm confirmed
indicate indicated state stated provide provided reside resides live lives work works say said
dated date execute executed including include entered executed
landlord tenant applicant employee employer witness guarantor buyer seller borrower lender owner
signer contact name address residence mailing current home office phone tel fax email birth social
security passport number driver license licence surname given names first last middle
lease agreement contract deed rent payment term terms notice report policy procedure
suite apartment unit floor building street road avenue drive lane court place terrace boulevard
highway parkway circle box city state zip country bank account statement invoice card
days day month year page exhibit schedule appendix addendum amendment
whereas hereby witnesseth between party parties residential commercial property management
emergency direct line support customer service services department manager director engineer
designer analyst coordinator consultant specialist assistant administrator resources human quality
assurance success product software data vendor technical general legal counsel attorney
representative authorized signature title company corporation limited incorporated
shipping label delivery ship shipped destination recipient
today tomorrow yesterday monday tuesday wednesday thursday friday saturday sunday
january february march april may june july august september october november december
skilled skilledin experience years java script typescript react cloud infrastructure web
application development programming computer science curriculum vitae resume references
given names surname nationality passport dateof issue expiry mrz sex authority
housing postal code zip country state province city street avenue road drive lane court
plaza terrace suite apt apartment unit floor building room box fax tel phone email
""".split())


def _latin_respace(text, entries):
    """OCR 行文本补回英文词间空格（entries 同步插入 (" ", None)，索引与文字对齐）。

    中文识别模型把 English words 连写且不输出空格；这里按
    · 标点/冒号/称谓句点后；
    · digit→Upper+lower（742Evergreen）、Upper2→digit（IL62704）、
      小写地址词→digit（Suite3400）；
    · 驼峰（JohnSmith，跳过 Mc/Mac）；
    · 词表切分（Smithsigned→Smith signed、Thelandlord→The landlord）
    补空格。只在确有拉丁字母/数字边界处动手，纯中文行不变。
    """
    if not entries or len(entries) != len(text) or len(text) < 2:
        return text, entries

    def is_lat(c):
        return c.isalpha() and not ("\u4e00" <= c <= "\u9fff")

    text = re.sub(r"(?i)(?<=\.)c0m\b", "com", text)
    text = re.sub(r"(?i)(?<=\.)0rg\b", "org", text)
    n = len(text)
    ins = set()
    prot = [False] * (n + 1)
    for m in re.finditer(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}|https?://\S+", text):
        for k in range(m.start() + 1, m.end()):
            prot[k] = True

    for i in range(1, n):
        if prot[i]:
            continue
        a, b = text[i - 1], text[i]
        # 逗号/冒号后接拉丁字母
        if a in ",:：;；" and is_lat(b):
            ins.add(i)
        # 粘连的下一字段标签：614-555-0188EMAIL → 0188 EMAIL
        if a.isdigit() or a.islower():
            _tail = text[i:i + 12].upper()
            if any(_tail.startswith(w) for w in (
                    "EMAIL", "PHONE", "FAX", "ADDRESS", "SSN", "TEL:", "TEL.",
                    "MOBILE", "CONTACT", "SUPERVISOR", "NAME:", "NAME.", "DOB")):
                ins.add(i)
        # 数字 → 大写词（ALL CAPS）：221BBAKER / 0188EMAIL / 742Evergreen
        if a.isdigit() and b.isupper() and (
                (i + 1 < n and text[i + 1].islower())
                or (i + 1 < n and text[i + 1].isupper())):
            ins.add(i)
        # 称谓缩写 Mr./Dr. 后：Mr.johnSmith → Mr. john Smith
        if a == "." and is_lat(b) and re.search(
                r"(?i)\b(?:mr|mrs|ms|miss|mx|dr|prof|hon|sen|gov|rev|sgt|capt|lt|col)\.$",
                text[max(0, i - 8):i]):
            ins.add(i)
        # 驼峰：JohnSmith 的 n→S（McDonald / MacLeod 不拆）
        if b.isupper() and a.islower() and i + 1 < n and text[i + 1].islower():
            if text[max(0, i - 2):i] != "Mc" and text[max(0, i - 3):i] != "Mac":
                ins.add(i)
        # 数字 → 大写+小写：742Evergreen / 0188Email / 1234Main
        if a.isdigit() and b.isupper() and i + 1 < n and text[i + 1].islower():
            ins.add(i)
        # 小写 + 两位大写州码 + 数字：YorkNY10118 → York NY 10118
        if b.isupper() and a.islower() and i + 2 < n and text[i + 1].isupper() and text[i + 2].isdigit():
            ins.add(i)
        # 句点后紧接 州码+数字（York.NY10118）
        if a == "." and b.isupper() and i + 2 < n and text[i + 1].isupper() and text[i + 2].isdigit():
            ins.add(i)
        # 两位大写州码 → 数字：IL62704
        if a.isupper() and b.isdigit():
            k = i - 1
            while k >= 0 and text[k].isupper():
                k -= 1
            if i - 1 - k == 2 and (k < 0 or not is_lat(text[k])):
                ins.add(i)
        # 地址关键词 → 数字：Suite3400 / Apt4B（大小写照常）
        if a.isalpha() and b.isdigit():
            k = i
            while k > 0 and text[k - 1].isalpha():
                k -= 1
            if text[k:i].lower() in (
                    "suite", "ste", "apt", "apartment", "unit", "floor", "fl",
                    "room", "rm", "building", "bldg", "box", "no"):
                ins.add(i)

    # 词表切分：对连续拉丁字母段找词表匹配并补边界
    def add_lex(s, e):
        seg = text[s:e]
        if len(seg) <= 4 or not all(is_lat(c) or c in "'’" for c in seg):
            return
        if any(prot[k] for k in range(s, e)):
            return
        low = seg.lower()
        matches, pos = [], 0
        while pos <= len(seg) - 3:
            found = None
            for L in range(min(12, len(seg) - pos), 2, -1):
                if low[pos:pos + L] in _OCR_LEX:
                    found = (pos, pos + L)
                    break
            if found:
                matches.append(found)
                pos = found[1]
            else:
                pos += 1
        if not matches:
            return
        if matches[0][0] >= 2:
            ins.add(s + matches[0][0])
        for (_, e1), (s2, _e2) in zip(matches, matches[1:]):
            if s2 >= e1:
                ins.add(s + s2)

    k = 0
    while k < n:
        if is_lat(text[k]):
            j = k + 1
            while j < n and (is_lat(text[j]) or text[j] in "'’"):
                j += 1
            add_lex(k, j)
            k = j
        else:
            k += 1

    if not ins:
        return text, entries
    out_t, out_e = [], []
    for i, ch in enumerate(text):
        if i in ins:
            out_t.append(" ")
            out_e.append((" ", None))
        out_t.append(ch)
        out_e.append(entries[i])
    return "".join(out_t), out_e


def _group_lines(items):
    """把检测框拼成「视觉行」，与 pdfmask._visual_lines 的分行口径保持一致

    返回的每个字都带 pdfengine.Rect —— 上层规则直接拿去做几何运算。
    """
    if not items:
        return []
    items.sort(key=lambda it: ((it["y0"] + it["y1"]) / 2.0, it["x0"]))

    # 容差用的是「框高」，而检测头偶尔会把两三行（标题+副标题、正文+手写批注）
    # 框成一个大块，那个块的框高是单行的两三倍。一旦它被并进组，组的容差跟着涨，
    # 于是继续往下吞邻行（正反馈），最后整组行带变成两三行高、起点被抬到上一行，
    # 打码块就「悬浮在字上方、盖不住字」。这里把单个框的容差夹到本页单行框高的
    # 1.35 倍以内：跨行框仍然算它自己那一行，但再也带不动邻行。
    # 取 25% 分位而不是中位数——跨行框都在分布上端，占不到四分之一。
    _ts = sorted((it.get("tol") or (it["y1"] - it["y0"])) for it in items)
    _cap = (_ts[len(_ts) // 4] * 1.35) if _ts else 0.0

    groups = []
    for it in items:
        cy = (it["y0"] + it["y1"]) / 2.0
        # 用原检测框高度做聚类容差；字框收紧不影响「同一行」的判断
        hh = min(it.get("tol") or (it["y1"] - it["y0"]), _cap)
        hit = None
        for g in groups:
            if abs(g["cy"] - cy) <= max(2.0, max(g["h"], hh) * 0.42):
                hit = g
                break
        if hit is None:
            groups.append({"cy": cy, "h": hh, "items": [it]})
        else:
            hit["items"].append(it)
            hit["h"] = max(hit["h"], hh)

    out = []
    for g in groups:
        seq = sorted(g["items"], key=lambda it: it["x0"])
        parts, entries = [], []
        prev_x1 = None
        prev_h = g["h"]
        for it in seq:
            if prev_x1 is not None and it["x0"] - prev_x1 > max(0.9, min(prev_h, it["y1"] - it["y0"]) * 0.42):
                parts.append(" ")
                entries.append((" ", None))
            hgt = it["y1"] - it["y0"]
            chars = it["chars"]
            # 同一个检测框内的字矩形首尾相接：CTC 反推的区间只是估计值，
            # 留缝会既切不准字、又让打码块之间露白（漏字就是漏隐私）
            spans = []
            for k in range(len(chars)):
                ch, f0, f1 = chars[k][0], chars[k][1], chars[k][2]
                b0 = ((chars[k - 1][2] + f0) / 2.0) if k else f0
                b1 = ((f1 + chars[k + 1][1]) / 2.0) if k + 1 < len(chars) else f1
                if b1 <= b0:
                    b0, b1 = f0, f1
                spans.append((ch, b0, b1))
            width = it["x1"] - it["x0"]
            box_h = it["y1"] - it["y0"]
            # 检测框是「整行外接框」，里面还含行距、检测器 padding 和轻微倾斜的余量，
            # 实测高度约为真实字高的 2 倍。以前直接拿它当每个字的矩形，
            # 打码块就向上/下各多盖半行：相邻两行的灰条连成一片，
            # 还会把上一行打码框下面那几个字一起糊掉。
            # 这里按行高估一个真实字高，居中收窄；宁可留一点点笔画边缘，
            # 也不能再牺牲正常文字——缩得不够就还是「连成一片」。
            # 纵向已经是「检测紧框 + 行距封顶」，不再二次收窄
            gy0, gy1 = it["y0"], it["y1"]
            glyph_h = gy1 - gy0
            # 单个字的 CTC 区间容易偏窄（模型把字挤在中间几步里），框会小得盖不住字形。
            # 给一个按字高算的下限：汉字宽约等于字高，宁可多盖一点，也不能露半个字。
            # 用「框宽 / 字数」估字宽，而不是用框高：检测框高含行距与 padding，
            # 实测字高 27pt 的窄体字真实宽只有 9pt，按 0.9 字高强行扩到 24pt
            # 会让相邻字符框互相压盖，姓/名边界整体右移，名字首字露在灰块外。
            min_w = min(width / max(1, len(chars)) * 1.05, glyph_h * 0.9, width * 0.6)
            for ch, b0, b1 in spans:
                cx0 = it["x0"] + width * b0
                cx1 = it["x0"] + width * b1
                if cx1 - cx0 < min_w:
                    mid = (cx0 + cx1) / 2.0
                    cx0 = max(it["x0"], mid - min_w / 2.0)
                    cx1 = min(it["x1"], mid + min_w / 2.0)
                    if cx1 - cx0 < min_w:      # 贴到框边时允许向外溢出
                        cx0 = mid - min_w / 2.0
                        cx1 = mid + min_w / 2.0
                parts.append(ch)
                entries.append((ch, Rect(cx0, gy0, cx1, gy1)))
            prev_h = hgt
            prev_x1 = it["x1"]
        out.append(("".join(parts), entries))
    return out


# ---------------------------------------------------------------------------
# 页面路由：判断哪些页需要 OCR
# ---------------------------------------------------------------------------

def page_text_units(page):
    """统计这页可用文字：返回 (字符数, 图片数, 面积占比)"""
    chars = 0
    try:
        d = page.get_text("rawdict")
        for blk in d.get("blocks", []):
            if blk.get("type", 0) != 0:
                continue
            for line in blk.get("lines", []):
                for span in line.get("spans", []):
                    for ch in span.get("chars", []):
                        if ch.get("c", "").strip():
                            chars += 1
    except Exception:
        pass
    imgs = 0
    cover = 0.0
    try:
        prect = page.rect
        parea = max(1.0, prect.width * prect.height)
        infos = page.get_image_info()
        imgs = len(infos)
        for it in infos:
            r = it.get("bbox")
            if not r:
                continue
            x0, y0, x1, y1 = r
            w = max(0.0, min(x1, prect.x1) - max(x0, prect.x0))
            h = max(0.0, min(y1, prect.y1) - max(y0, prect.y0))
            cover += w * h
        cover = min(1.0, cover / parea)
    except Exception:
        pass
    return chars, imgs, cover


def needs_ocr(page, min_chars: int = 24) -> bool:
    """这页要不要走 OCR

    判据：
    - 几乎没字（扫描件、拍照件、纯图片页）→ 要
    - 有字但字很少、同时整页被图片盖住（截图型 PDF）→ 要
    """
    chars, imgs, cover = page_text_units(page)
    if chars < min_chars:
        return True
    if imgs and cover >= 0.55 and chars < min_chars * 6:
        return True
    return False


def warmup():
    """提前把模型读进内存，避免第一次点「识别」时卡两秒"""
    try:
        if available():
            OcrEngine.get()
            return True
    except Exception:
        pass
    return False
