# 安装前须知

> 这份说明**不随版本变化**，所以不重复写进每次的更新日志。装之前花两分钟看完，后面就不用再纠结。
>
> English version: below, after the Chinese section.

---

## 中文

### ① 安卓提示「开发者身份未验证」——正常现象，不是病毒

从 2026 年 11 月起，OPPO / vivo / 小米 / 荣耀四家在大陆对**侧载安装**的 apk 做开发者实名校验（ADV，四家结果互认），核对三件事：开发者是否实名、包名是否登记、签名是否登记。

本项目从 Gitee、CNB、AtomGit、GitHub 四个开源平台直接分发、没有在国内应用商店上架，因此**必然是「未验证」**。

**怎么装：**

1. 勾选 **「已知悉应用风险」** → 点 **「仍然安装」**。
2. 部分 ColorOS / HyperOS 会让你再输一次锁屏密码或指纹，属正常二次确认。
3. 按钮是灰的、点不动，就是上面那个勾没打。
4. 点了没反应：设置 → 应用 → 特殊应用权限 → 安装未知应用，把打开这个 apk 的浏览器 / 文件管理允许掉。从微信直接点开的，先「用其他应用打开 → 保存到文件」再装。
5. 国产系统开着「纯净模式 / 安全防护」的（如鸿蒙纯净模式、OPPO 安装前安全检测），会多拦一次，按提示临时关掉即可。

这套机制**只提醒、不拦截**，也没有海外 Google 流程那个 24 小时等待。**每次装新版本都会再提示一次**，不是每次都要重新设置。

> 为什么本项目的开发者没做这项验证：这是个人开源项目，作者是未成年人。ADV 要求**本人手持身份证 + 本人实名银行卡（或对公账户）+ 人脸活体**三项同时具备，其中最关键的一项拿不到——没有本人实名的银行卡；为了注册一个「让手机能装自己写的软件」的账号去跟家长要身份证和银行卡，家长通常无法理解，也容易直接当成诈骗。所以认证无法完成，这个提示会一直存在，按上面的方式装即可。

### ② 安卓提示「信息将被第三方收集」——系统安装器的模板文案

这是手机自带安装器（安全中心）对所有**非应用商店来源**安装包都会显示的提示，与本程序无关，程序里也改不掉它。

本程序**没有任何第三方 SDK**：不统计、不埋点、不放广告、不做崩溃上报、不需要登录任何账号。

### ③ Windows 提示「已保护你的电脑」——没有买数字签名证书

点「更多信息 → 仍要运行」即可，不影响功能。个人项目没有购买（也不打算购买）代码签名证书，这个提示会一直存在。

### ④ 双击 exe 之后「什么都没发生」——界面在浏览器里

程序不是弹独立窗口，而是在默认浏览器里打开 `127.0.0.1:某端口` 的页面。看任务栏浏览器的标签页；如果浏览器没起来，手动把这个地址粘进浏览器。第一次启动要等 1–2 秒自解压，属正常。

### ⑤ 唯一的联网行为：检查更新，只连开源镜像站

只访问 **Gitee、CNB、AtomGit、GitHub** 四个开源仓库（按下载源顺序择一访问），且只读**公开发布的版本号与安装包本身**；**不上传任何文件、文档内容、设备信息或个人信息**。断网静默跳过，打码功能完全不依赖网络。

所有打码都在本机 CPU 上完成，PDF 内容不会离开你的电脑（或手机）。

### ⑥ 只支持 arm64 机型（安卓）

近几年的手机基本都是 arm64-v8a。旧 32 位机型装不上属正常。

### ⑦ 把安装包发给别人时，请连带两样东西

1. **下载链接**（发布页），不要只发 apk 文件——从聊天软件收到的文件没有来源信息，更容易被系统判为可疑。
2. **一句话**：「装的时候会弹『开发者身份未验证』，勾选『已知悉应用风险』再点『仍然安装』就行，这是国内手机厂商的新校验，不是病毒。」

对方还是不放心，把仓库地址给他，让他自己看源码、自己从发布页下载。

---

更多问题见 [04-常见问题.md](04-常见问题.md)。

---

## English

### 1. Android says "developer identity not verified" — expected, not malware

Since November 2026, OPPO / vivo / Xiaomi / HONOR in mainland China require real-identity verification (ADV) for **sideloaded** APKs — developer identity, package name and signing certificate must all be registered, and a pass from any one of the four is accepted by the others.

This project is distributed directly from four open-source platforms — Gitee, CNB, AtomGit and GitHub — and is not listed on any mainland app store, so it will **always** show as "unverified".

**How to install:**

1. Tick **"I understand the risk"** → tap **"Install anyway"**.
2. Some ColorOS / HyperOS builds then ask for your lock-screen password or fingerprint — normal second confirmation.
3. A greyed-out "Install anyway" button means the checkbox above it is still unticked.
4. Nothing happens on tap: Settings → Apps → Special app access → Install unknown apps, and allow the browser / file manager that opened the APK. If you opened it from WeChat, use "Open with another app → Save to file" first.
5. If the phone has "Pure Mode" / extra security scanning enabled (HarmonyOS Pure Mode, OPPO pre-install scan), it may block once more — disable it temporarily as prompted.

The mechanism **only warns, never blocks**, and there is no 24-hour waiting period like Google's flow outside China. **Every new version shows the prompt again** — you do not need to reconfigure anything.

> Why the developer has not completed this verification: this is a personal open-source project by a minor. ADV requires a government ID held in person, **a bank card registered to the same person** (or a corporate account), and a live face scan. The bank card is the blocker — asking parents for their ID and bank card just so a phone can install software you wrote yourself is hard to explain and easily mistaken for a scam. So verification cannot be completed, the prompt will persist, and the steps above are the way to install.

### 2. Android says "information may be collected by third parties" — stock installer wording

Every APK from **outside an app store** triggers this text on the built-in installer / security centre. It has nothing to do with this app, and it cannot be changed from inside the app.

This program contains **no third-party SDK**: no analytics, no telemetry, no ads, no crash reporting, no account login.

### 3. Windows says "Windows protected your PC" — no code-signing certificate

Click "More info → Run anyway". A personal project has no code-signing certificate (and does not plan to buy one), so this prompt will always appear.

### 4. Double-clicking the exe "does nothing" — the UI lives in your browser

There is no separate app window: it opens `127.0.0.1:<port>` in your default browser. Check the browser tabs; if the browser did not open, paste the address in manually. The first launch takes 1–2 seconds to self-extract — normal.

### 5. The only network activity is update checking, to the open-source mirrors

Only **Gitee, CNB, AtomGit and GitHub** are contacted (whichever comes first in the download-source order), and only to read **publicly released version numbers and the installer files themselves**. **No files, document contents, device information or personal data are ever uploaded.** Offline, the check is skipped silently, and masking works fully without any network.

All masking runs on the local CPU. Your PDF never leaves your computer (or phone).

### 6. arm64 devices only (Android)

Almost every phone from recent years is arm64-v8a. Failing to install on an old 32-bit device is expected.

### 7. Sharing the installer with someone else? Send two things

1. The **download link** (release page) — not the bare APK file. Files received through chat apps carry no origin information and are more likely to be flagged as suspicious.
2. **One line**: "It will say the developer is unverified — tick 'I understand the risk' and tap 'Install anyway'. That's a new mainland phone-maker check, not a virus."

If they are still unsure, give them the repository URL so they can read the source and download from the release page themselves.

---

More questions: [04-常见问题.md](04-常见问题.md).
