# F-Droid RFP 提交正文（复制粘贴用）

提交地址：<https://gitlab.com/fdroid/rfp/-/issues/new>
标题填：`com.neurotracee.pdfmask — Fully offline PDF redaction tool`

---

### 应用信息

* **应用名称**：PDF 隐私打码工具（PDF Privacy Masker）
* **包名**：`com.neurotracee.pdfmask`
* **源码仓库**：https://github.com/neurotracee/pdf-privacy-masker
* **许可证**：AGPL-3.0-or-later
* **官方网站**：https://neurotracee.github.io/pdf-privacy-masker/
* **当前版本**：1.4.10.3（versionCode 见 `android/app/build.gradle.kts`）
* **分类**：Security / 工具
* **当前分发方式**：GitHub Releases 提供 arm64 APK（无 Google Play）

### 功能说明

完全离线运行的 PDF 隐私打码工具。自动识别 PDF 中的手机号、身份证号、银行卡、姓名、住址等敏感信息，用不可还原的马赛克覆盖，并清除底层文字层，防止文字被复制还原。支持扫描件手动框选打码。

应用**不请求网络权限**（`INTERNET` 权限仅用于用户主动点击「检查更新」时访问 GitHub Releases，识别与打码全程在本机完成），不含广告、不含分析 SDK、不含账号体系。

### 合规情况

* 全部源码公开，AGPL-3.0-or-later，允许再分发与修改。
* 未使用 Google Play Services、Firebase、Google ML Kit 等专有组件。
* 依赖均为自由软件：
  * `com.tom-roush:pdfbox-android`（Apache-2.0）
  * `com.microsoft.onnxruntime:onnxruntime-android`（MIT）
  * AndroidX / Jetpack Compose（Apache-2.0）
* 无闭源资源、无预编译专有库。

### 需要 F-Droid 团队评估的一点

`onnxruntime-android` 通过 Maven 以**预编译 `.so`** 形式分发，F-Droid 的构建政策通常要求所有二进制从源码构建。ONNX Runtime 本身是 MIT 许可的自由软件，源码可从 <https://github.com/microsoft/onnxruntime> 获取，但其官方 Maven 产物为预编译。

因此本应用可能需要在 metadata 中申请 `prebuilds`（预编译二进制白名单），或由维护者协助确认 ONNX Runtime 的构建方式是否可接受。我们愿意配合提供构建所需的一切信息，也愿意在必要时提供不含 ONNX 的降级构建变体（识别能力会下降）。

### 其他说明

* 应用无需 root，minSdk 26。
* 无动态代码加载、无自更新执行（更新检查只打开浏览器，不下载并安装 APK）。
* 我们已准备好配合 F-Droid 的构建验证，可提供签名与构建脚本细节。

---

## 提交后可能被问到的补充信息（提前准备）

| 问题 | 回答 |
|---|---|
| 为什么要 INTERNET 权限 | 仅「检查更新」时访问 GitHub Releases API；可在系统设置中禁止联网，核心功能不受影响 |
| 是否可去掉 ONNX | 可以，但识别会退回正则规则，准确率下降；如需可另出一个 flavor |
| 构建命令 | `cd android && ./gradlew assembleRelease` |
| 是否用了 NDK | 否，`onnxruntime-android` 自带预编译原生库 |
