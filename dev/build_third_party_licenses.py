# -*- coding: utf-8 -*-
"""生成 THIRD-PARTY-LICENSES.txt（完整原文版，供桌面打包 datas 与安卓 assets 共用）。

用法（用打包同款 Python 运行，升级 PyMuPDF / onnxruntime 后重跑一次）：
    python dev/build_third_party_licenses.py

原则：
  - 直接读取各官方安装包自带的 LICENSE / COPYING / ThirdPartyNotices 原文，不改写、不删版权行；
  - 同一份规范文件同时放进仓库根目录、桌面安装包 datas 和安卓 assets，软件「关于」页可直接查看。
"""
import glob
import io
import os
import site
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SP = site.getsitepackages()[0] if site.getsitepackages() else os.path.join(
    os.path.dirname(sys.executable), "Lib", "site-packages")
if os.path.isdir(os.path.join(os.path.dirname(sys.executable), "Lib", "site-packages")):
    SP = os.path.join(os.path.dirname(sys.executable), "Lib", "site-packages")


def read_file(p):
    if not p or not os.path.isfile(p):
        return None
    return io.open(p, encoding="utf-8", errors="replace").read().replace("\r\n", "\n").strip()


def first_glob(patterns):
    for pat in patterns:
        hits = sorted(glob.glob(os.path.join(SP, pat)))
        for h in hits:
            t = read_file(h)
            if t:
                return h, t
    return None, None


def block(title, meta, body):
    bar = "=" * 78
    parts = [bar, title, bar]
    if meta:
        parts.append(meta.strip())
        parts.append("")
    parts.append(body.strip())
    return "\n".join(parts)


def main():
    sections = [
        "THIRD-PARTY OPEN-SOURCE NOTICES AND LICENSES\n"
        "第三方开源组件署名与许可声明\n\n"
        "本软件（PDF 隐私打码工具 / PDF Privacy Masker）整体以 GNU AGPL-3.0-or-later 开源发布。\n"
        "本文件完整列出本项目在桌面端（Windows / macOS / Linux）与安卓端分发时引用的第三方开源\n"
        "组件、模型及其版权行、许可证原文与第三方声明。所有版权与许可归各自作者所有。\n"
        "完整对应源代码公开于：https://github.com/neurotracee/pdf-privacy-masker\n"
        "镜像：https://gitee.com/bio234/pdf-privacy-masker\n"
        "说明：打包安装包时未使用/未装入的辅助组件（如 PyMuPDF 的版面分析 Layout 模型组件）\n"
        "已在打包时精简，不影响下列已使用组件的完整署名与许可声明。"
    ]

    # ---- 一、桌面端核心组件 ----
    pm_copy = read_file(os.path.join(SP, "pymupdf-2.3.dist-info", "COPYING")) or \
        (first_glob(["pymupdf-*.dist-info/COPYING"])[1] or "")
    _, agpl = first_glob(["pymupdf-*.dist-info/licenses/GNU_AFFERO_GPL_3.0.txt"])
    sections.append(block(
        "1. PyMuPDF / MuPDF（桌面端 PDF 引擎，打包进 exe / MSIX / AppImage / macOS 包）",
        "版本：以 requirements.txt 与程序 --about 输出为准\n"
        "版权：Copyright (C) Artifex Software, Inc. and contributors\n"
        "许可：GNU AFFERO GENERAL PUBLIC LICENSE Version 3 (AGPL-3.0) 或 Artifex 商业许可（本软件选 AGPL-3.0）\n"
        "来源：https://github.com/pymupdf/PyMuPDF ；MuPDF 内核 Copyright (C) Artifex Software, Inc.\n"
        "上游声明原文：" + pm_copy,
        agpl or "GNU AFFERO GENERAL PUBLIC LICENSE Version 3（全文见上游与 LICENSE）"))

    _, pil = first_glob(["pillow-*.dist-info/licenses/LICENSE", "PIL/Pillow.lic"])
    sections.append(block(
        "2. Pillow（桌面端图像处理，打包进桌面安装包）",
        "版权：Copyright (c) 2010 by Jeffrey A. Clark and contributors（含 HPND 及内嵌 zlib/libpng/libjpeg-turbo/freetype 等组件声明）\n"
        "许可：HPND (Historical Permission Notice and Disclaimer) 及其内嵌组件各自许可\n"
        "来源：https://github.com/python-pillow/Pillow",
        pil or ""))

    _, np_lic = first_glob(["numpy-*.dist-info/licenses/LICENSE.txt"])
    sections.append(block(
        "3. NumPy（桌面端数值计算与本地 OCR 后处理）",
        "版权：Copyright (c) 2005-2026, NumPy Developers（含内嵌组件各自声明）\n"
        "许可：BSD 3-Clause License 及内嵌组件各自许可\n"
        "来源：https://numpy.org/",
        np_lic or ""))

    ort_lic = read_file(os.path.join(SP, "onnxruntime", "LICENSE")) or ""
    ort_3p = read_file(os.path.join(SP, "onnxruntime", "ThirdPartyNotices.txt")) or ""
    sections.append(block(
        "4. ONNX Runtime（桌面端与安卓端本地 OCR 推理引擎）",
        "版权：Copyright (c) Microsoft Corporation\n"
        "许可：MIT License\n"
        "来源：https://github.com/microsoft/onnxruntime\n"
        "注意：下方随后完整附上官方 ThirdPartyNotices.txt（含 protobuf / abseil / Eigen / re2 等内嵌第三方库的版权与许可原文）。",
        ort_lic + "\n\n--- Official ThirdPartyNotices.txt (verbatim) ---\n\n" + ort_3p))

    _, pyi = first_glob(["pyinstaller-*.dist-info/licenses/COPYING.txt"])
    sections.append(block(
        "5. PyInstaller（桌面安装包打包工具，其引导器随 exe/AppImage/macOS 包分发）",
        "版权：Copyright (c) 2005-2026, PyInstaller Development Team\n"
        "许可：GPL-2.0-or-later，附带 PyInstaller Bootloader Exception（允许打包后的程序按任意许可分发）\n"
        "来源：https://pyinstaller.org/",
        pyi or ""))

    py_lic_path = os.path.join(sys.base_prefix, "LICENSE.txt")
    py_lic = read_file(py_lic_path)
    sections.append(block(
        "6. Python 运行时（桌面单文件安装包内嵌）",
        "版权：Copyright (c) 2001-2026 Python Software Foundation; All Rights Reserved\n"
        "许可：PSF License Agreement\n"
        "来源：https://www.python.org/",
        py_lic or "Python Software Foundation License（全文见 https://docs.python.org/3/license.html）"))

    for pkg, ver_name, lic_name, url in (
        ("networkx", "networkx", "BSD 3-Clause License", "https://networkx.org/"),
        ("psutil", "psutil", "BSD 3-Clause License", "https://github.com/giampaolo/psutil"),
        ("pyyaml", "PyYAML", "MIT License", "https://pyyaml.org/"),
    ):
        _, t = first_glob([ver_name.lower() + "-*.dist-info/licenses/LICENSE*",
                           ver_name.lower() + "-*.dist-info/LICENSE*"])
        sections.append(block(
            "7.%d %s（桌面运行环境随附组件）" % ({"networkx": 1, "psutil": 2, "pyyaml": 3}[pkg], url.rstrip("/").split("/")[-1]),
            "许可：" + lic_name + "\n来源：" + url,
            t or lic_name))

    _, certifi_lic = first_glob(["certifi-*.dist-info/licenses/LICENSE", "certifi-*.dist-info/LICENSE"])
    sections.append(block(
        "7.4 certifi（桌面端 HTTPS 根证书包，检查更新与手写模型下载用）",
        "版权：Copyright (c) 2015 Kenneth Reitz and contributors（Mozilla CA 证书集合）\n"
        "许可：Mozilla Public License 2.0 (MPL-2.0)\n"
        "来源：https://github.com/certifi/python-certifi",
        certifi_lic or "Mozilla Public License 2.0（全文见 https://mozilla.org/MPL/2.0/）"))

    # ---- OCR 模型 ----
    apache = read_file(os.path.join(ROOT, "assets", "ocr", "LICENSE-APACHE-2.0.txt")) or ""
    ocr_readme = read_file(os.path.join(ROOT, "assets", "ocr", "README.md")) or ""
    sections.append(block(
        "8. PP-OCRv4 文字检测与识别模型（桌面端与安卓端随包分发）",
        "版权：Copyright PaddlePaddle Authors / Baidu Inc.；RapidOCR（Apache-2.0）\n"
        "许可：Apache License, Version 2.0\n"
        "来源：https://github.com/PaddlePaddle/PaddleOCR 与 https://github.com/RapidAI/RapidOCR\n"
        "模型未修改权重，原样打包；模型来源与文件哈希详见下方 assets/ocr/README.md 内容。",
        "【assets/ocr/README.md 内容】\n" + ocr_readme + "\n\n【Apache License 2.0 原文】\n" + apache))

    # ---- 安卓端专有组件 ----
    sections.append(block(
        "9. 安卓端开源库汇总（随 APK 分发，均为开源许可）",
        "9.1 PDFBox-Android 2.0.27.0（安卓端 PDF 文字层读取与渲染，com.tom-roush:pdfbox-android）\n"
        "    来源：https://github.com/TomRoush/PdfBox-Android\n"
        "    许可：Apache License, Version 2.0（原文同第 8 节 Apache-2.0 全文）\n"
        "    版权：Copyright The Apache Software Foundation；PDFBox-Android by Tom Roush 及贡献者\n\n"
        "9.2 AndroidX（core-ktx / lifecycle / activity-compose / window / documentfile）与 Jetpack Compose（ui / foundation / material3 等）\n"
        "    来源：https://developer.android.com/jetpack ；https://cs.android.com/androidx\n"
        "    许可：Apache License, Version 2.0（原文同第 8 节 Apache-2.0 全文）\n"
        "    版权：Copyright The Android Open Source Project\n\n"
        "9.3 Kotlin 标准库与 Kotlin Coroutines（org.jetbrains.kotlin）\n"
        "    来源：https://github.com/JetBrains/kotlin ；https://github.com/Kotlin/kotlinx.coroutines\n"
        "    许可：Apache License, Version 2.0（原文同第 8 节 Apache-2.0 全文）\n"
        "    版权：Copyright 2010-2026 JetBrains s.r.o. and Kotlin Programming Language contributors\n\n"
        "9.4 ONNX Runtime Android 1.20.0（com.microsoft.onnxruntime:onnxruntime-android）\n"
        "    来源：https://github.com/microsoft/onnxruntime\n"
        "    许可：MIT License（版权行与许可原文见上方第 4 节 ONNX Runtime；ThirdPartyNotices 亦同第 4 节）",
        "Apache License 2.0 全文与 MIT License 全文均已完整包含于本文件第 4 节与第 8 节（内容完全相同，不重复粘贴）。"))

    text = "\n\n\n".join(sections) + "\n"
    for dst in (
        os.path.join(ROOT, "THIRD-PARTY-LICENSES.txt"),
        os.path.join(ROOT, "android", "app", "src", "main", "assets", "THIRD-PARTY-LICENSES.txt"),
    ):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with io.open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print("wrote", dst, len(text.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
