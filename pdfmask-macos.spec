# -*- mode: python ; coding: utf-8 -*-
"""macOS 便携包（.app）的 PyInstaller 配置。

产物：dist/PDF隐私打码工具.app（下载解压即用，不做安装器）。
由 .github/workflows/macos-build.yml 在 macOS runner 上调用：
    pyinstaller pdfmask-macos.spec --noconfirm --clean
"""
import os
import certifi
import re

ROOT = os.path.abspath(os.path.dirname(SPEC))  # noqa: F821  (PyInstaller 注入 SPEC)
_ver = "0.0.0"
with open(os.path.join(ROOT, "pdfmask.py"), encoding="utf-8") as _fh:
    _m = re.search(r'^VERSION\s*=\s*"([^"]+)"', _fh.read(), re.M)
    if _m:
        _ver = _m.group(1)

a = Analysis(
    [os.path.join(ROOT, "pdfmask.py")],
    pathex=[ROOT],
    binaries=[],
    datas=[
        (os.path.join(ROOT, "THIRD-PARTY-LICENSES.txt"), "."),
        (certifi.where(), "certifi"),
        (os.path.join(ROOT, "assets/ocr/ch_PP-OCRv4_det_infer.onnx"), "assets/ocr"),
        (os.path.join(ROOT, "assets/ocr/ch_PP-OCRv4_rec_infer.onnx"), "assets/ocr"),
        (os.path.join(ROOT, "assets/ocr/ppocr_keys_v1.txt"), "assets/ocr"),
        (os.path.join(ROOT, "assets/ocr/LICENSE-APACHE-2.0.txt"), "assets/ocr"),
        (os.path.join(ROOT, "assets/ocr/README.md"), "assets/ocr"),
        (os.path.join(ROOT, "assets/tutorial_sample.pdf"), "assets"),
    ],
    hiddenimports=["onnxruntime.capi._pybind_state", "certifi"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["pymupdf4llm", "pymupdf.layout", "pymupdf_layout", "tabulate", "pandas", "PyQt5", "PySide6", "matplotlib"],
    noarchive=False,
    optimize=0,
)

# 与 Windows 端一致：剔除 PyMuPDF 自带的版面/表格模型（用不到，省 ~35 MB）
_DROP = ("pymupdf/layout/", "pymupdf/table/")
a.datas = [d for d in a.datas
           if not d[0].replace("\\", "/").lower().startswith(_DROP)]

pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="PDFPrivacyMasker",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="PDFPrivacyMasker",
)
app = BUNDLE(
    coll,
    name="PDF隐私打码工具.app",
    icon=os.path.join(ROOT, "app.icns"),
    bundle_identifier="com.neurotracee.pdfmask",
    version=_ver,
    info_plist={
        "CFBundleDisplayName": "PDF隐私打码工具",
        "CFBundleShortVersionString": _ver,
        "CFBundleVersion": _ver,
        "LSMinimumSystemVersion": "11.0",
        "NSHighResolutionCapable": True,
        "NSRequiresAquaSystemAppearance": False,
    },
)
