# WSL 本地构建 Linux AppImage（一次性环境交接）

> 本文只记三件事：怎么构建、环境装在哪、踩过的坑。安装包已回拷到 Windows 仓库 `dist/`。
> 以后每次出包/发版仍由主对话负责，本文不授权改代码、发版或上传。

## 1. 以后构建的确切命令（一条，可照抄）

```bash
wsl -d Ubuntu-22.04 -u root -- bash -c "cd /mnt/c/Users/YB/pdf-privacy-masker-temp && cp -a pdfmask.py pdfmask_ocr.py pdfmask_webui.py pdfengine.py pdfmask_log.py pdfmask_update.py thanks_asset.py requirements.txt app.ico pdfmask-linux.spec /root/pdfmask-build/ && cp -a assets/. /root/pdfmask-build/assets/ && cp -a dev/. /root/pdfmask-build/dev/ && cd /root/pdfmask-build && PYTHON=/root/venv312/bin/python APPIMAGETOOL=build/appimagetool-x86_64.AppImage bash dev/build_linux_appimage.sh --smoke && cp dist/*.AppImage /mnt/c/Users/YB/pdf-privacy-masker-temp/dist/"
```

要点：前半段把 Windows 仓库里的最新源码同步进 WSL（**不改仓库任何文件**，只是复制到 `/root/pdfmask-build`），后半段才是构建 + 冒烟 + 回拷产物。
只重新冒烟已有产物用：

```bash
wsl -d Ubuntu-22.04 -u root -- bash -c "cd /root/pdfmask-build && PYTHON=/root/venv312/bin/python bash dev/build_linux_appimage.sh --smoke-only"
```

## 2. 环境装在哪、版本是什么

| 项目 | 实际值 |
| --- | --- |
| WSL 运行时 | 2.7.14（x64 MSI 离线安装） |
| 发行版 | Ubuntu 22.04.5 LTS jammy，glibc **2.35** |
| 发行版位置 | `D:\WSL\Ubuntu-22.04`（WSL2 VHDX 在 D 盘） |
| 构建源码副本 | `D:\WSL\Ubuntu-22.04` 内 `/root/pdfmask-build`（不是 `/mnt/c`，PyInstaller 更快） |
| Python | 3.12.16，独立环境 `/root/venv312`（pip 25.0.1） |
| 系统依赖 | `fonts-noto-cjk`、`libfuse2`、`libgomp1`、`libpython3.12`、`python3-pip` |
| Python 依赖 | PyMuPDF 1.28.2 / Pillow 13.0.0 / numpy 2.5.4 / onnxruntime 1.31.1 / PyInstaller 6.22.3 |
| apt / pip 源 | 均为清华 TUNA 镜像 |
| appimagetool | `/root/pdfmask-build/build/appimagetool-x86_64.AppImage`，经 `gh.chjina.com` 下载，SHA256 `e8c1169c4af66c3184d7ee110713d4be04befe671fa358e2c1591ee840553b03` |
| 原始镜像留档 | `D:\WSL\ubuntu-22.04-rootfs.tar.gz`（341,130,963 字节，SHA256 与 Ubuntu 官方一致） |
| 用户原有发行版 | `cam-worker-server-0.0.1` 未改动，也未设为默认 |

## 3. 踩过的坑与绕过办法

1. **`wsl --install -d Ubuntu-22.04` 从商店 CDN 下载，一小时只有 2%。** 改为：Ubuntu 官方 jammy rootfs 从清华 TUNA 镜像下载（16 秒），再用 `wsl --import` 导入；WSL 运行时用 GitHub Release 的 x64 MSI，经 `gh.chjina.com` 加速下载后离线安装。公益节点不稳定，GitHub 下载优先用 `gh.chjina.com`。
2. **装完必须重启两次生效**：第一次让 `dism` 启用的功能生效；若仍报 `HCS_E_HYPERV_NOT_INSTALLED`，管理员执行 `bcdedit /set hypervisorlaunchtype auto` 再重启一次。判据：`(Get-CimInstance Win32_ComputerSystem).HypervisorPresent` 为 `True`。
3. **Python 3.12 的坑**：deadsnakes PPA 在 22.04 上提供了 3.12，但 `python3.12-distutils` 不存在，系统 pip 在 3.12 上因缺 `distutils` 直接崩；改用 `python3.12 -m venv /root/venv312`，一切依赖装在这个 venv 里。
4. **PyInstaller 报 `libpython3.12.so.1.0` 找不到**：deadsnakes 把它拆成单独包，需额外 `apt install libpython3.12`。
5. **构建脚本硬编码 github.com 下载 appimagetool**：不改脚本，用环境变量 `APPIMAGETOOL` 指向已下载好的文件即可跳过下载。appimagetool 打包时仍会自行取 `type2-runtime`（944,632 字节，走 GitHub 直连），体积极小、实测成功；这是工具内部行为，不改脚本无法绕开。
6. **拷贝源码必须包含 `thanks_asset.py`**，否则打包出的程序一启动就 `ModuleNotFoundError`。
7. **不需要 FUSE**：构建与冒烟统一走 `--appimage-extract-and-run`。冒烟输出不要接 `| head`（SIGPIPE 会被 `set -e` 判成失败），脚本里已有正确写法。
8. **apt 源默认 `archive.ubuntu.com` 很慢**：构建前已换成 `https://mirrors.tuna.tsinghua.edu.cn/ubuntu/`，`apt update` 5 秒完成。
