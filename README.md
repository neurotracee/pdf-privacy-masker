<a id="top-zh"></a>

<p align="center">
  <b>简体中文</b> · <a href="#pdf-privacy-masker">English</a>
</p>

<p align="center">
  <b>官方网站：<a href="https://neurotracee.github.io/pdf-privacy-masker/">neurotracee.github.io/pdf-privacy-masker</a></b><br>
  <sub>托管网站于 2026/11/28 正式启用</sub>
</p>

<p align="center">
  <sub>仓库创建：GitHub 2026/11/1 · Gitee 2026/11/6</sub>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/hero-zh-dark.webp">
    <img src="docs/img/shot/hero-zh-light.webp" width="100%" alt="PDF 隐私打码工具：把 PDF 拖进去，自动打上马赛克；安卓端主界面与打码效果">
  </picture>
</p>

<h3 align="center">全程离线 · 不联网 · 不上传</h3>

<p align="center">
  <b>核心特色：完全离线运行。</b> 从打开 PDF 到生成打码文件，每一步都在你自己的电脑上完成——文件不联网、不上传、不经过任何在线服务，断网也能正常工作。<br>
  <b>轻量、不挑配置。</b> Windows 单文件 exe、Linux AppImage、安卓 apk，下载即用，免安装、不装 Python、不用显卡；普通办公电脑就能跑。
</p>

<p align="center">
  把 PDF 拖进去，自动认出手机号、身份证号、银行卡、姓名等敏感信息，用不可还原的马赛克盖掉；三端用同一套识别规则，全程不联网、不上传。
</p>

<p align="center">
  <a href="https://neurotracee.github.io/pdf-privacy-masker/" title="官网，2026/11/28 正式启用"><img alt="官方网站" src="https://img.shields.io/badge/%E5%AE%98%E6%96%B9%E7%BD%91%E7%AB%99-pdf--privacy--masker-2563EB?style=flat-square&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/blob/main/LICENSE"><img alt="许可证 AGPL-3.0" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-AGPL--3.0-2563EB?style=flat-square\&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/releases/latest"><img alt="最新版本" src="https://img.shields.io/github/v/release/neurotracee/pdf-privacy-masker?label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC\&color=2563EB\&labelColor=1E293B\&style=flat-square"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/releases"><img alt="总下载量" src="https://img.shields.io/github/downloads/neurotracee/pdf-privacy-masker/total?label=%E4%B8%8B%E8%BD%BD\&color=2563EB\&labelColor=1E293B\&style=flat-square"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/blob/main/requirements.txt"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-2563EB?style=flat-square\&logo=python\&logoColor=white\&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/releases"><img alt="平台 Windows / Android / Linux" src="https://img.shields.io/badge/%E5%B9%B3%E5%8F%B0-Windows%20%7C%20Android%20%7C%20Linux-2563EB?style=flat-square\&labelColor=1E293B"></a>
  <a href="https://gitee.com/bio234/pdf-privacy-masker/releases/latest"><img alt="Gitee 发布页" src="https://img.shields.io/badge/Gitee-%E5%8F%91%E5%B8%83%E9%A1%B5-C71D23?style=flat-square\&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/actions/workflows/ci.yml"><img alt="selfcheck" src="https://github.com/neurotracee/pdf-privacy-masker/actions/workflows/ci.yml/badge.svg"></a>
</p>




> **本项目先在 GitHub 发布，后于 2026/11/7 首次同步至国内开源平台 Gitee（<https://gitee.com/bio234/pdf-privacy-masker>）。**
>
> 注：两个仓库由同一名开发者维护，GitHub 建得更早。写这句是为了避免有人误以为其中一个是抄来的副本。

---

本地离线运行的 PDF 隐私信息自动打码工具，不联网也能用，无需 AI 大模型。把 PDF 拖进去，自动认出手机号、身份证号、银行卡号、邮箱、姓名、座机、地址、邮编、车牌号、门诊号、住院号、床号、出生日期、性别、年龄，用**不可还原的马赛克**盖掉，同时把底层的文字层一并抹除，另存为一个新文件。

自动认不出来的部分可以**框选手动打码**，一样是像素级不可还原。

**扫描件、拍照件、整页图片的 PDF 也能自动识别**（v1.4.6 起）：没有文字层的页面会先用本机运行的 PP-OCRv4 模型做一遍文字检测与识别，再走完全相同的打码规则。模型随程序分发，**运行时依旧不联网、不上传**。

全程在你自己的电脑上跑，不上传任何内容，原文件不动。打码后的文件存到哪个文件夹由你决定，不硬塞进某个固定位置。

目前有 **Windows 版**（单文件 exe）、**安卓版**（arm64 apk）和 **Linux 版**（x86_64 AppImage），三端用同一套识别规则：Windows 与 Linux 是同一份代码，安卓端按同一套规则原生重写，并有跨端一致性测试守着两边不许跑偏。**版本号各自独立**。Windows 版另有**微软商店**与 **WinGet** 两种安装方式，见下方「[怎么用](#怎么用)」。

---

<h3 align="center">拖进去，自动标出每一处</h3>

<p align="center">打开 PDF 就地分析：左边逐条列出识别到的敏感信息，右边预览里已经盖好马赛克，不想涂的取消勾选就行；底部还能只导出选中的几页。</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/win-work-zh-dark.webp">
    <img src="docs/img/shot/win-work-zh-light.webp" width="100%" alt="Windows 工作区：左侧识别结果列表，右侧文档预览与马赛克，底部可按页导出">
  </picture>
</p>




<h3 align="center">安卓端，该有的都有</h3>

<p align="center">首页选文件、工作区手动框选与橡皮擦、设置里切换语言与主题；识别规则与电脑端逐条对齐——同一份测试文档在两端跑，452 条识别结果全部一致。</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/phone-feature-zh-dark.webp">
    <img src="docs/img/shot/phone-feature-zh-light.webp" width="100%" alt="安卓端：打开应用主界面、打码实际效果与按页导出">
  </picture>
</p>




<h3 align="center">设置是勾选框，不是配置文件</h3>

<p align="center">保存位置、更新检查方式、界面语言都在同一个面板里，勾完立即生效，不用记命令、不用改 JSON。</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/win-settings-zh-dark.webp">
    <img src="docs/img/shot/win-settings-zh-light.webp" width="100%" alt="设置面板：保存位置、界面语言、更新检查方式，版本号 1.4.11.5">
  </picture>
</p>




<h3 align="center">中文，也说 English</h3>

<p align="center">全部界面支持英文，设置里一键切换，立即生效不用重启，下次打开还是你选的那个。</p>

<p align="center"><sub>说明：英文的识别准确率与功能完整度目前仍弱于中文，进度和时间表见下方「<a href="#语言支持english-能用但还不算好">语言支持</a>」。</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/lang-zh-dark.webp">
    <img src="docs/img/shot/lang-zh-light.webp" width="100%" alt="同一份文件的中文界面与英文界面，底部均有按页导出按钮">
  </picture>
</p>




<p align="center">
  <sub>截图取自程序真实渲染，非示意图。桌面端外面那层是<strong>浏览器窗口</strong>：程序在本机起一个服务，再用系统默认浏览器（Edge / Chrome 等）打开 <code>127.0.0.1</code> 的本地页面，不是独立安装的桌面窗口程序。安卓端的放大镜、扫描件识别、应用内更新实拍图见 <a href="docs/02-使用说明-安卓.md">使用说明 · 安卓</a>。</sub>
</p>

<p align="center">
  <sub>顶部横幅与安卓三屏：屏幕内的界面都是程序真实运行画面（真机 / 真程序实截）；外层手机外壳、圆角边框、渐变底与投影为 AI 辅助合成，只是展示用的外壳，不是真实机器外观。</sub>
</p>

---

<h3 align="center">处理效果，打码前后</h3>

<p align="center">同一条竖线从左推到右，推过的地方就是打完码的样子；下面那张静态对比图可以放大看细节。</p>

![打码效果演示：一条竖线推过去，推过的地方就是打码后的样子](docs/img/demo-wipe.gif)

> 这段动图不是画的界面，是把同一份文档打码前后的两页真实结果叠在一起，竖线推过去的地方就是打码后的样子。姓氏保留，名字与所有号码被马赛克盖住；会议日期、金额、快递单号等普通信息原样保留。

![打码前后对比](docs/img/comparison.png)

> 左侧是原始文档，右侧是打码后的结果。原图 2100×1182，网页里会被缩小显示——**[点这里打开原图放大看细节](docs/img/comparison.png)**（Gitee / GitHub 页面里也可以直接点上面的图放大）。



---

## 这个项目是谁做的

- **指导作者：项目创作时为初中生。** 需求、识别规则的设计、验收测试全部由本人完成。
- **开发：腾讯 WorkBuddy × DeepSeek-V4.1-Flash。** 在指导作者的指令与反复验收下实现代码。说明：常用、惯用、主要是 DeepSeek-V4.1-Flash——大多数场景和功能维护升级都由它作核心骨架；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。
- **开源协议：GNU AGPL-3.0-or-later。** 详见 [LICENSE](LICENSE)，另附 [ADDITIONAL-TERMS.md](ADDITIONAL-TERMS.md)。
- **维护方式**：个人业余时间维护，代码全部公开，欢迎任何人 fork 自行改进，不必询问。具体节奏与反馈渠道见文末「[维护节奏与反馈](#维护节奏与反馈)」。

<details>
<summary>模型版本说明</summary>

2026 年 12 月 14 日以前可较明确确认使用 DeepSeek V4.1 Flash 1017 版；随官方更新，自 2026 年 12 月 15 日起切换为 1214 版。

</details>

## 能识别什么

| 类型      | 说明                            | 打码后  |
| ------- | ----------------------------- | ---- |
| 手机号     | 支持 `138****`、`+86 138` 等写法    | 整段覆盖 |
| 身份证号    | 18 位与 15 位，含校验位与国家/地区码校验      | 整段覆盖 |
| 银行卡号    | 16–19 位，做过 Luhn 校验，避免把普通编号当卡号 | 整段覆盖 |
| 邮箱      | 常见邮箱格式                        | 整段覆盖 |
| 座机号     | `区号-号码`、`区号 号码`               | 整段覆盖 |
| 地址      | 省市区 + 街道门牌，含「XX路XX号XX室」       | 整段覆盖 |
| 邮编      | 只认「邮编 / 邮政编码」标签后的 6 位数字      | 整段覆盖 |
| 出生日期    | 只有带「出生 / 生日 / 生于」语义的日期才打码     | 整段覆盖 |
| 性别      | `性别：女`、`，女，`、`李四，男，1990 年…`      | 覆盖   |
| 年龄      | `年龄：30 岁`、`今年 30 岁`、`30 周岁`         | 覆盖   |
| 车牌号     | 需附近有「车辆 / 行驶证 / 车主 / 名下」语境才打码 | 整段覆盖 |
| 门诊号     | 门诊号 / 就诊号 / 挂号号，整段数字，不写死位数         | 整段覆盖 |
| 住院号     | 住院号 / 病案号 / 病历号，整段数字               | 整段覆盖 |
| 床号      | 「床号 / 床位号」后面那一段（1～6 位，可带区号或字母）    | 整段覆盖 |
| 姓名      | 默认保留姓氏，只遮名字：`张某某` → `张██`；勾「姓氏也打码」后 `张某某` → `██` | 姓氏默认保留，可勾选一起遮 |

**处理过程看得见、随时能停。** 打开文件后，窗口底部会出现一块进度面板：上面是**当前页**的进度、下面是**整个文件**的进度（第 3 / 12 页 + 百分比），旁边是**暂停 / 停止**两颗按钮，暂停后第一颗变成**继续**。暂停在页与页之间生效，停下不会留下半页的坏状态；停止会直接把这次处理中止，原文件始终不动。

**扫描件 / 拍照件 / 整页图片的 PDF 也支持。** 没有文字层的页面会先用本机 OCR 认出文字与每个字的坐标，再套用上面同一套规则——不是另做一套降级逻辑。识别受拍摄清晰度、倾斜、光照影响，重要文件建议核对一遍结果。

**正文之外，这些地方也一起处理。** 同一个隐私往往在别处还留了一份，只盖住页面上的字是不够的：

| 位置 | 怎么处理 |
| --- | --- |
| 页面正文与文字层 | 命中处盖马赛克，同时删除该处文字层；复制、搜索、提取文字都拿不到原文 |
| 同名在别处再次出现 | 姓名一旦确认为人名，它在全文其它位置单独出现时同样打码，不会「表格里打好了、正文里还裸着」 |
| 表单域（可填写的字段） | 字段里填的值按同一套规则识别，命中后字段值从文件里清除 |
| 注释 / 批注 | 批注、便签、FreeText 的文字不在正文流里，单独读出来判断；Windows 端命中后整条删除该注释（作者名、回复一并没了），安卓端把该注释的矩形整块盖成马赛克 |
| 书签 / 目录标题 | Windows 端把书签标题里的隐私换成掩码，层级与跳转页码不变；安卓端书签保持原样 |
| 文档属性（元数据） | 输出的新文件清空文档属性，不写工具名，也不留原文件的作者、时间戳 |

**表格只有表头、单元格里没有关键字时**（表头写「姓名」「性别」，下面只填了名字或「男 / 女」），会按列对齐来判断；**号码、地址被折行拆成两截时**，会先把两截拼起来再校验——银行卡号、手机号、地址、出生日期各有一套拼接规则，确认是同一串才打码，不会把两行无关数字连起来。

**普通日期（会议、合同、签署）、金额、快递单号、工号、型号等不会被误打。** 号码类都做了校验，干扰信息会原样保留。车牌号是例外：单独出现时当作编号原样保留，只有附近有「车辆 / 机动车 / 行驶证 / 车主 / 名下」这类归属语境时才打码——因为那种场合下它能定位到具体个人。以上识别、OCR 与打码**全程离线**完成，不需要把文档发到任何服务器。

## 三大特色：离线优先 · 轻量部署 · 低配置可跑

> **离线是本项目的第一原则。** 程序默认不联网：识别、打码、生成文件都在本机内存与临时目录里完成，退出即清理。唯一的网络访问是**可选的更新检查**（启动时静默读一次公开版本号，可在设置里改成只手动查），断网就静默跳过，**不影响任何打码功能**。没有第三方 SDK，不统计、不埋点、不上传文档内容。

| 特色 | 对你的意义 | 适用场景 |
| --- | --- | --- |
| **完全离线** | 文件从头到尾留在自己电脑里，不经过在线网站或 AI 服务；断网可用 | 处理合同、判决书、病历、身份证件等敏感材料；单位内网、涉密或飞行途中等无网环境 |
| **轻量部署** | 单文件 exe / AppImage / apk，下载即用；免安装、不装 Python、不配环境、不部署服务 | 不想折腾环境、临时在别人电脑上用、U 盘随身携带 |
| **低配置可跑** | 本地 CPU 即可运行，无需独立显卡、无需在线大模型；Windows 10/11 64 位、Ubuntu 22.04+、安卓 arm64 | 老旧办公机、无显卡的轻薄本、国产系统与手机端 |

> 一句话：**把敏感文件交给自己电脑，而不是上传到别人的服务器。** 重视隐私、需要离线处理、希望开箱即用的人，就是这个工具的目标用户。

## 除了涂黑，还能换成中性文字

涂黑是最彻底的做法，但有些场合——对外发的证明、要给别人看的材料——黑块会影响阅读。这一版加入了两种替代方式，都由你手动选择，默认仍是涂黑。

| 方式 | 效果 | 适合 |
| --- | --- | --- |
| **打码**（默认） | 原位涂成马赛克，原文在文件里被抹掉 | 材料只给自己或少数人看 |
| **统一替换** | 换成中性假名（甲某、乙某、丙某…），同一份文件里同一个名字永远是同一个假名 | 需要文字读得通，又不想露出真名 |
| **占位符** | 换成 `〔人01〕`、`〔人02〕` 这类编号，导出后文字可选中、可复制 | 需要逐条对照、又不露任何原意 |

- 自定义映射：可以指定「某原文 → 改成什么」，优先级高于预设。
- 范围可选 **仅本文档** 或 **全局**；选全局后，以后打开的每份文件都按同一张表替换。
- 首次切换时会问一次「全部替换 / 仅本页替换 / 只替换这一个」，避免一次性改动太多。
- 替换与占位符只作用于**姓名**；证件号、电话、地址等仍按原规则打码。

## 一次处理多份：批量导入

- 选择文件时可多选，也可以把多份 PDF 一起拖进来。
- 逐份识别、逐份处理，结束后给出汇总：成功几份、失败几份、共处理多少处。
- 多份文件共用同一套替换映射，**同一个人在不同文件里得到同一个假名**，不会一份叫甲某、另一份又叫乙某。

## 两个省事的开关

- **不打码关键词**：单位名、公开机构名这类不需要遮的内容，填进去就不打码；范围可选本文档 / 仅当页 / 全局。
- **按类型询问**：把某一类（比如姓名、住址）设成「先问我」，识别后先不勾选，等你确认；年龄、性别在设置里排最前。

## 自动之外，还能手动作

| 功能      | 说明                                                                                                                    |
| ------- | --------------------------------------------------------------------------------------------------------------------- |
| 框选手动打码  | 点工具栏「框选手动打码」，在页面上按住鼠标拉一个框，松手即成。适合 OCR 没认出的扫描件、文字层 PDF 里嵌的图片、程序保守放过的地方。安卓端用手指拖，手指右上方会自动浮出 **2.8 倍放大镜**，你正在拉的虚线框也一起放大显示 |
| 双击取消打码  | 在页面上**双击任意一个方框**（自动认的红框、手画的蓝虚线框都算），这一处打码立刻取消、框变灰；再双击恢复。顶部有一条提示条写明这个操作                                                 |
| 逐条确认    | 每条识别结果都有勾选框，不想打的取消勾选即可；点一条会跳到对应页面并高亮                                                                                  |
| 自定义保存位置 | 点「生成」时先弹窗问你存到哪个文件夹，可勾「下次默认此路径」「不再询问」                                                                                  |
| 设置里随时改  | 右上角「设置」用勾选的方式改：默认保存位置、是否每次都问。不用改配置文件，也没有命令行参数                                                                         |
| 原文件零改动  | 只读取原 PDF，另存为新文件；同名自动加序号，不覆盖                                                                                           |

## 怎么用

### 安装包下载与版本保留规则（先看这一段）

| 情况                            | Gitee（国内，推荐）                                                                                                                                                      | GitHub                                                                                                                                            |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **最新版**（Windows + 安卓 + Linux） | [releases/latest](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) 附件区：`PDFPrivacyMasker-<版本号>.exe`、`.apk`、`-x86_64.AppImage`、`SHA256SUMS.txt` **都在** | 同一版本，附件齐全                                                                                                                                         |
| **上一版**（三端）                   | 同样保留三端安装包，从 [releases](https://gitee.com/bio234/pdf-privacy-masker/releases) 进入对应 tag                                                                             | 同一版本，附件齐全                                                                                                                                         |
| **更早的版本**                     | 只留更新说明，**没有安装包**——只能到 GitHub 查看和下载                                                                                                                                | [全部历史版本](https://github.com/neurotracee/pdf-privacy-masker/releases)；指定版本：`https://github.com/neurotracee/pdf-privacy-masker/releases/tag/v<版本号>` |

> **为什么要这样分**：Gitee 仓库的 Release 附件总额度只有 **1 GB（按所有历史版本累计）**，装不下十几个版本的三端安装包。所以 Gitee **只保留最新版和上一版的三端安装包**（exe + apk + AppImage，**额度没满就一起传，不做平台取舍**），更早版本的附件才统一清理——清理时**每一版的更新说明一个字都不动**，只是安装包去 GitHub 取。**最新版三端都没有被挪到 GitHub**，exe、apk 和 AppImage 一样都在 Gitee 附件区。
>
> - 最新版：<https://gitee.com/bio234/pdf-privacy-masker/releases/latest>
> - 全部历史版本（GitHub）：<https://github.com/neurotracee/pdf-privacy-masker/releases>
> - 指定旧版本：<https://github.com/neurotracee/pdf-privacy-masker/releases/tag/v\`><版本号>`（把 `<版本号>`换成具体版本，例如`v1.4.2\`）

### 方式一：直接用打包好的 exe（Windows，推荐）

1. 到发布页下载 `PDFPrivacyMasker-<版本号>.exe`（文件名里的版本号就是当前最新版）：[Gitee 发布页](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) · [GitHub 发布页](https://github.com/neurotracee/pdf-privacy-masker/releases/latest)。**两个平台的安装包都在 Gitee 最新版附件区**，GitHub 是同一份文件，就近选一个下即可。
2. 双击运行。**不需要安装 Python，也不需要联网。**
3. 第一次启动会慢 1–2 秒（单文件程序要先自解压到临时目录），属正常现象。
4. 如果 Windows 弹「已保护你的电脑」，点「更多信息 → 仍要运行」——程序没有购买数字签名证书，不影响功能。

界面会自己打开在浏览器里，地址是 `127.0.0.1` 的一个随机端口。关闭程序点右上角「退出」。

> 安装包文件名带版本号，文档里不再写死某个具体版本 —— 永远去发布页拿最新的那一份，就不会下到旧包。

### 方式一之二：安装 apk（安卓）

1. 到发布页下载 `PDFPrivacyMasker-<版本号>-arm64.apk`（Android 8.0 及以上，arm64 机型）：[Gitee 发布页](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) · [GitHub 发布页](https://github.com/neurotracee/pdf-privacy-masker/releases/latest)。最新版和上一版的 apk 都留在 Gitee。
2. 点开安装；系统提示「未知来源」时，允许当前文件管理器安装即可。
3. 打开后在首页点一下选 PDF，确认勾选，点「生成打码 PDF」再选保存目录。

> **装的时候弹「开发者身份未验证」「信息将被第三方收集」都是正常的，不是包坏了。** 两者的原因、装法（勾选「已知悉应用风险」→「仍然安装」）和本程序唯一的联网行为，都写在 👉 [安装前须知](docs/before-install.md)，不必在这里重复。

权限两个，都只服务于更新：`INTERNET` 用来读公开的版本号、下载安装包；`REQUEST_INSTALL_PACKAGES`（「安装应用」）只把安装包交给系统安装器，系统还会再问你一次。没有存储权限，选文件走系统文件选择器，打码全程本地完成。

### 方式一之三：Linux（AppImage，免安装）

1. 下载 `PDFPrivacyMasker-<版本号>-x86_64.AppImage`（约 88 MB）：[Gitee 发布页](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) · [GitHub 发布页](https://github.com/neurotracee/pdf-privacy-masker/releases/latest)。**最新版和上一版的 AppImage 两边都有**，就近选一个下。
2. 给它执行权限再运行，或者直接在文件管理器里双击：
   ```bash
   chmod +x PDFPrivacyMasker-<版本号>-x86_64.AppImage
   ./PDFPrivacyMasker-<版本号>-x86_64.AppImage
   ```
3. 程序会在 `127.0.0.1` 起一个本地服务并打开默认浏览器，用完后关掉页面或按 `Ctrl+C` 即可。
4. 选保存文件夹时，装了 `zenity` 或 `kdialog` 会弹系统对话框；两个都没有就在页面上直接输入路径，一样能用。
5. 首次启动会慢一点（AppImage 要先把自身解包到临时目录），之后会快。基线是 Ubuntu 22.04（glibc 2.35），更新的发行版都没问题；更老的（如 Ubuntu 20.04）可能跑不起来。

> 不想用 AppImage 也可以直接从源码跑：`python3 -m pip install -r requirements.txt && python3 pdfmask.py`。

### 方式一之四：微软商店（Windows）

1. 打开商店页安装：[PDF 隐私打码工具 · Microsoft Store](https://apps.microsoft.com/detail/9MZ3NMPZW0WB)。
2. 商店版以 MSIX 包分发（x64），**更新由微软商店托管**，后续升级不用手动下载。
3. 商店上架版本可能比发布页稍晚；想第一时间用上最新版，请选方式一。

### 方式一之五：WinGet（Windows，命令行）

```bash
winget install --id Neurotracee.PDFPrivacyMasker
```

WinGet 清单正在 winget-pkgs 仓库审核中（[PR #495843](https://github.com/microsoft/winget-pkgs/pull/495843)），**合并后上面的命令才可用**；审核期间请先用方式一或微软商店。

### 打码后的文件存在哪

第一次点「生成打码 PDF」，程序会弹一个窗问你存到哪个文件夹，选好点「确定」。窗口里有两个勾选：

- **下次默认使用这个路径**：以后打开就停在这个文件夹
- **不再询问**：以后直接存到这里，不再弹这个窗口

这两项随时能在右上角「设置」里用勾选的方式改回来。什么都不设置时，拖入的文件存到系统「下载」文件夹，双击打开的 PDF 存到原文件旁边。

选择界面用的是 Windows 原生文件夹选择框，路径也可以直接粘贴。指定的文件夹不存在时程序会自动创建。原 PDF 始终只读，不会被改动或覆盖。

### 设置面板里的几个开关

- **检查更新**：打开时静默查一次，有新版本才提示；设置里也可以改成只手动查。断网就跳过，不影响打码。安卓端在应用内下载安装包并交给系统安装器。更新内容的详细说明都写在发布页：[Gitee](https://gitee.com/bio234/pdf-privacy-masker/releases) · [GitHub](https://github.com/neurotracee/pdf-privacy-masker/releases)。
- **界面语言**：中英文一键切换，立即生效不用重启，选择存在 `settings.json` 里，下次打开还是这个语言。
- **按返回 / 左右滑手势（v1.4.5 起，安卓）**：工作区里还开着文件时，返回键和全面屏手势会先问一句——**继续编辑** / **保存后离开** / **直接离开**。直接离开是回主页，不是关应用；在主页再按返回才是退出。

### 方式二：从源码运行

```bash
pip install -r requirements.txt
python pdfmask.py
```

需要 Python 3.11 以上。

### 方式三：命令行批量处理

```bash
python pdfmask.py --cli 输入.pdf 输出.pdf
```

会打印一份 JSON，列出每处识别结果所在的页与坐标。

---

## 关于署名（二次开发或商用前请先看这一段）

本项目**允许商用，也允许二次开发**，不需要付钱、不需要申请、不需要等作者批准
（作者大约一两个月查看一次项目，回复可能很慢）。

但下面**三条是硬要求**，属于 [ADDITIONAL-TERMS.md](ADDITIONAL-TERMS.md) 中
依据 AGPL-3.0 第 7 条 (b) 项声明的附加条款，删掉任何一条都不合规：

### ① 保留作者署名

继续注明这两句，原文保留，不要替换成别人的名字：

```
指导作者：项目创作时为初中生
由 腾讯 WorkBuddy × DeepSeek-V4.1-Flash 开发

说明：常用、惯用、主要是 DeepSeek-V4.1-Flash——大多数场景和功能维护升级都由它作核心骨架；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。

Note: DeepSeek-V4.1-Flash is the model we usually and mainly rely on - the core backbone for most scenarios and maintenance; other models such as GLM 5.3 Flash and Hy4 Flash are used occasionally.
```

依据 AGPL-3.0 第 5 条（保留版权声明）；第 7 条 (b) 项明确允许版权方要求保留作者署名。

### ② 在程序里标注原项目地址

```
https://github.com/neurotracee/pdf-privacy-masker
https://gitee.com/bio234/pdf-privacy-masker      # mirror / 镜像（国内访问更快）
```

**必须让使用者看得见**——「关于」窗口、首页页脚、帮助菜单、`--about` 输出，
任选一处即可。只写在 `LICENSE` 文件或几百行开外的源码注释里**不算数**，
因为使用者正常操作时看不到。

本项目的做法（可以直接照搬）：

| 位置 | 内容 |
| --- | --- |
| 首页页脚 | `原项目地址：https://github.com/neurotracee/pdf-privacy-masker` + `Gitee: gitee.com/bio234/pdf-privacy-masker`（两行都可点，点了复制） |
| 「关于」窗口 | `原项目地址` 与 `镜像地址（Gitee）` 两行，蓝色虚线可点 |
| 命令行 | `python pdfmask.py --about` 会打印署名与地址 |

### ③ 改过的版本必须说明改过

只要你不是拿原版原样分发，就在程序里显著注明：

> 本程序基于 https://github.com/neurotracee/pdf-privacy-masker
> （镜像：https://gitee.com/bio234/pdf-privacy-masker）修改，非原作者发布。

这一条是为了不让人误以为改动后的版本出自原作者——尤其是你的版本有 bug、
有隐私风险、或者开始收费的时候。

### 除此之外，AGPL-3.0 本身还要求

- **一并开放源代码**：分发 exe（或 apk）时提供可构建出该产物的完整源码（第 4–6 条）。
- **网络服务也要给源码**：把修改版做成网站让别人用，必须向这些使用者提供源码获取方式（第 13 条）。
- **不要加更严的限制**：不能改成「禁止商用」「禁止修改」，那与 AGPL-3.0 冲突，写了也不生效。
- **换个名字**：程序名「PDF 隐私打码工具」与图标不在授权范围内（第 7 条 (e) 项），
  fork 请改名换图标，避免别人误认。

需要闭源商用？那必须**同时**取得本项目作者的豁免（回复可能需要等几周，请不要指望快速回应）
**和** PyMuPDF 版权方 Artifex 的商业许可（见 [NOTICE.md](NOTICE.md)）。两条缺一不可。

## 赞赏

如果这个项目帮你省了时间，可以请我喝杯奶茶 🧋

![微信赞赏码](docs/img/wechat-donate.png)

> **点 Star 比打赏更有用。**不想花钱完全没问题：到仓库点一颗 Star 就是最好的支持，别人搜得到，我才更有动力维护。两端「关于」窗口里都有「去点 Star」按钮（v1.4.2 新增）。
>
> 国内用户也可以扫码请我喝杯奶茶——完全自愿，不打赏一样免费、功能不缺。
>
> 想把二维码存下来：Windows 端点「保存赞赏码」，安卓端长按二维码或点「保存赞赏码」。这是 v1.4.1 补上的（更早的版本写了「长按图片可保存」，其实没生效）。

---

## 自己打包

Windows exe：

```bash
pip install -r requirements.txt
pip install pyinstaller
pyinstaller pdfmask.spec --noconfirm --clean
```

产物在 `dist/PDF隐私打码工具.exe`，约 73 MB，单文件、免安装（其中约 30 MB 是本地 OCR 的模型与推理库）。
`version_info.txt` 里是 exe 的文件属性（版权、产品名），可以按需修改。

安卓 apk：JDK 17 + Android SDK 34 + Gradle 8.7，用 Android Studio 打开 `android/` 目录即可；发布附件按 `PDFPrivacyMasker-<版本>-arm64.apk` 命名。完整步骤见 [docs/05-构建与发布.md](docs/05-构建与发布.md)。

## 语言支持：English 能用，但还不算好

> **重点：支持英语，不等于英语做得好。**
> 这里说的「支持英语」，只指**界面、软件、官网**都能切成英文、能正常打开和操作。
> **识别准确率、识别效果、功能完整度，并不跟着一起支持**——这三项在英文上目前都明显弱于中文。

| 已经支持的（语言层面） | 还不算支持的（效果层面） |
| --- | --- |
| 程序界面、官网、文档都有英文版 | 英文文档的识别准确率仍偏低 |
| 设置里一键切换，不用重启 | 英文场景下容易漏认、认错，效果不稳定 |
| 英文界面下可以完整走完打码流程 | 部分功能与中文版不对等，尚未补齐 |

不少识别规则是按中文文档写的，直接套到英文材料上就会失手；这也是为什么我们把「能用」和「做得好」分开讲。

**以下时间是 2026/12/03 做出的预估。** 英语部分的承诺相对明确；其他语言的不确定性大得多。

| 项目 | 现状 | 预估时间 |
| --- | --- | --- |
| 英文界面与英文文档 | 已可用 | 已上线 |
| 英语版功能补齐 | 开发中 | 2027/01/10 前上线 |
| 英语识别准确率提升 | 计划中 | 2027 年 3 月前 |
| 其他语言（先界面、后功能） | 仅为计划，是否做未定 | 若开工，2027/06/03 – 2027/12/03 |

**其他语言目前只在计划层面。** 做不做、做哪些，要看当时的实际情况和作者本人的决定，现在无法保证。如果决定开发，会在未来半年到一年内，为全球使用人数前五的语言中占比更高的其他语言提供支持；形式可能和英语一样：**先让软件能切换到那个语言，但这不等于功能与效果也支持**，之后在官网和程序里逐步补齐功能。开工日期暂未确定。

## 已知限制

- **扫描件 PDF 的识别质量取决于扫描/拍摄条件。** 文字层 PDF 的坐标是精确的；扫描件靠 OCR 反推，模糊、严重倾斜、光线不均或字太小都可能认错或漏认。程序会在界面上标出哪几页用了 OCR，重要文件请核对结果，漏掉的地方用「框选手动打码」补——**自动识别为空不等于这页没有隐私信息**。
- **加密 PDF 需要先解除密码。**
- **中文数字写的号码**（如「一三八零零」）不识别。
- **以「镇、苑、道、路、村、庄」结尾的姓名**会跳过，因为与地名无法区分，宁可放过。
- **被换行拆成两半的姓名**（姓在行尾、名在行首）可能漏掉。
- **拿不准的姓名**会列为橙色「疑似」条目，默认不打勾，需要你手动点一下。这样不会误打正文里的普通名词。
- **安卓端输出的是整页图片。** 打码时每页重绘为 JPEG 再组装成新 PDF，所以打码后的文件**不能搜索、不能复制文字**，体积通常也比原先大；Windows 版保留矢量版面，只抹掉命中处的文字层。这是为了「彻底抹除文字层」有意做的取舍（v1.4.4 起写进说明）。
- **注释是整块处理的。** Windows 端会删掉含敏感内容的整条注释，安卓端会把该注释的矩形整块盖成马赛克；若一条注释里既有敏感内容又有要保留的说明，整条都会没，需要的话请另写一条干净的注释。

## 装之前看一眼

> 安卓可能提示「开发者身份未验证」或「信息将被第三方收集」，Windows 可能提示「已保护你的电脑」——**都是正常的，不是病毒**，装法、原因和本程序唯一的联网行为都写在 **👉 [安装前须知](docs/before-install.md)** 里，两分钟看完，后面每个版本都通用。

## 依赖与许可

| 依赖                                                 | 版本     | 许可                          |
| -------------------------------------------------- | ------ | --------------------------- |
| [PyMuPDF](https://pymupdf.readthedocs.io/) / MuPDF | 1.28.x | **AGPL-3.0** 或 Artifex 商业许可 |
| [Pillow](https://python-pillow.org/)               | 13.x   | HPND（类似 MIT）                |
| [PyInstaller](https://pyinstaller.org/)            | 6.x    | GPL-2.0-or-later，含打包例外条款    |
| [ONNX Runtime](https://onnxruntime.ai/)（仅本地 OCR 用） | 1.31.x | MIT                        |
| [NumPy](https://numpy.org/)（仅本地 OCR 用）         | 2.5.x（Python 3.11 上为 2.4.x） | BSD-3-Clause                |
| PP-OCRv4 检测 / 识别模型（仅本地 OCR 用）              | mobile | Apache-2.0                  |
| [PDFBox-Android](https://github.com/TomRoush/PdfBox-Android)（仅安卓端） | 2.0.27.0 | Apache-2.0 |
| [ONNX Runtime Android](https://onnxruntime.ai/)（仅安卓端 OCR 用） | 1.20.0 | MIT                     |

本项目选择 AGPL-3.0，正是因为核心 PDF 处理库 PyMuPDF 采用 AGPL-3.0 双授权：**分发打包后的程序，就必须以 AGPL-3.0 开源整个应用**。详见 [NOTICE.md](NOTICE.md)。

## 隐私说明

- 程序只监听 `127.0.0.1`，不对外暴露端口。
- **没有任何第三方 SDK**：不统计、不埋点、不投放广告、不做崩溃上报、不需要登录账号。
- **联网只发生在检查更新时**：向 Gitee 或 GitHub 读一次公开发布的版本号（下载安装包时才有文件传输），不上传任何文件或个人信息。默认启动时查一次，也可改成只手动查。
- 处理全程在本机内存与临时目录完成，退出时清理临时文件。
- 输出的 PDF 会清空元数据，不写入工具名、不写时间戳。
- 文档方面，唯一会写文件的地方：你指定的输出路径。
- 扫描件识别用的 OCR 模型（PP-OCRv4，约 15 MB）随程序一起分发，推理在本机 CPU 上完成，**不联网、不调用任何在线服务**。模型来源与许可见 [assets/ocr/README.md](assets/ocr/README.md)。
- 程序会在 `%APPDATA%\PDF隐私打码工具\settings.json` 里存一个偏好文件，内容只有「默认保存路径」「两个保存选项」「界面语言」「是否自动检查更新」「更新源」这五项，不含任何文档内容、不含任何个人信息。删掉它即恢复默认。
- 安卓端有两个权限，都只在更新流程里用到：`INTERNET`（读版本号、下载安装包）和 `REQUEST_INSTALL_PACKAGES`（把安装包交给系统安装器）。不做任何统计埋点，不上传文件。

## 许可

GNU Affero General Public License v3.0 or later，见 [LICENSE](LICENSE)。
另附依据该协议第 7 条 (b) 项制定的附加条款，见 [ADDITIONAL-TERMS.md](ADDITIONAL-TERMS.md)
——核心是一句话：**二次开发或商用，必须在程序里留着作者署名和原项目地址**。

```
Copyright (C) 2026 项目创作时为初中生

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published
by the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.
```

## 文档

| 想看什么 | 去哪 |
| --- | --- |
| 这一版更新了什么、修了什么 | [CHANGELOG.md](CHANGELOG.md) |
| 文档地图：哪个文件在哪、怎么找 | [DOCS.md](DOCS.md) |
| Windows / 安卓 完整操作说明 | [docs/01](docs/01-使用说明-Windows.md) · [docs/02](docs/02-使用说明-安卓.md) |
| 识别规则与已知限制 | [docs/03](docs/03-识别规则与已知限制.md) |
| 常见问题 | [docs/04](docs/04-常见问题.md) |
| 打包、测试、发版 | [docs/05](docs/05-构建与发布.md) |
| 怎么发 Release（网页一步步点） | [docs/06](docs/06-发布Release操作指南.md) |
| 想参与改进、提缺陷、加规则 | [CONTRIBUTING.md](CONTRIBUTING.md) |

安卓端没有单独的 README：两端的能力、许可、署名共用一套说法，写两份必然一头改了一头忘。

> 另一个项目：[AutoSwipe · 自动滑屏器](https://neurotracee.github.io/auto-swipe/)——安卓无障碍自动上滑，同样免 root、本地运行、不上传。

## 维护节奏与反馈

这个项目由个人在业余时间维护，取舍很直白：**识别准不准、文件会不会坏、隐私有没有漏**这类问题优先处理；界面润色、锦上添花的功能可以慢慢来。代码全部公开，任何人不经询问就可以 fork 自行改进，不必等作者回复。

- **报缺陷**：到 Issues 按模板填，写清版本号、系统、怎么复现。两端 Issues 都开着：[Gitee Issues](https://gitee.com/bio234/pdf-privacy-masker/issues) · [GitHub Issues](https://github.com/neurotracee/pdf-privacy-masker/issues/new/choose)。
- **提改进 / 提代码**：先看 [CONTRIBUTING.md](CONTRIBUTING.md)，里面有目录结构、怎么跑自检、以及提交时会被要求做什么。
- **回复可能不快**：看到了会处理，没回不代表没看见，也不代表被否掉。

---
---

<a id="pdf-privacy-masker"></a>

<p align="center">
  <a href="#top-zh">简体中文</a> · <b>English</b>
</p>

<p align="center">
  <b>Official site: <a href="https://neurotracee.github.io/pdf-privacy-masker/">neurotracee.github.io/pdf-privacy-masker</a></b><br>
  <sub>Hosted site officially launched on 2026/11/28</sub>
</p>

<p align="center">
  <sub>Repositories created: GitHub 2026/11/1 · Gitee 2026/11/6</sub>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/hero-en-dark.webp">
    <img src="docs/img/shot/hero-en-light.webp" width="100%" alt="PDF Privacy Masker: drop a PDF in and it masks itself">
  </picture>
</p>

<h3 align="center">Fully offline · no network · no upload</h3>

<p align="center">
  <b>Core feature: it runs completely offline.</b> From opening the PDF to saving the redacted file, every step happens on your own computer — no network, no upload, no online service, and it works with the internet unplugged.<br>
  <b>Lightweight and undemanding.</b> A single-file Windows exe, a Linux AppImage, and an Android apk — download and run, with no installation, no Python setup and no GPU required. An ordinary office PC is enough.
</p>

<p align="center">
  Drop a PDF in and it detects phone numbers, ID numbers, bank cards, names and more, covering them with irreversible mosaic. All three platforms apply the same detection rules — nothing is uploaded, ever.
</p>

<p align="center">
  <a href="https://neurotracee.github.io/pdf-privacy-masker/" title="Official site, launched 2026/11/28"><img alt="Official site" src="https://img.shields.io/badge/Official%20site-pdf--privacy--masker-2563EB?style=flat-square&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/blob/main/LICENSE"><img alt="License AGPL-3.0" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-AGPL--3.0-2563EB?style=flat-square&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/neurotracee/pdf-privacy-masker?label=latest&color=2563EB&labelColor=1E293B&style=flat-square"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/neurotracee/pdf-privacy-masker/total?label=downloads&color=2563EB&labelColor=1E293B&style=flat-square"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/blob/main/requirements.txt"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-2563EB?style=flat-square&logo=python&logoColor=white&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/releases"><img alt="Platform Windows / Android / Linux" src="https://img.shields.io/badge/platform-Windows%20%7C%20Android%20%7C%20Linux-2563EB?style=flat-square&labelColor=1E293B"></a>
  <a href="https://gitee.com/bio234/pdf-privacy-masker/releases/latest"><img alt="Gitee releases" src="https://img.shields.io/badge/Gitee-releases-C71D23?style=flat-square&labelColor=1E293B"></a>
  <a href="https://github.com/neurotracee/pdf-privacy-masker/actions/workflows/ci.yml"><img alt="selfcheck" src="https://github.com/neurotracee/pdf-privacy-masker/actions/workflows/ci.yml/badge.svg"></a>
</p>

<br>

> **This project was first published on GitHub, then mirrored to Gitee (https://gitee.com/bio234/pdf-privacy-masker), the domestic open-source platform, on 2026/11/7.**
>
> Note: both repositories are owned by the same developer, and GitHub was created first — stated here so nobody mistakes one for a copy of the other.

---

Offline PDF privacy redaction tool — needs no network and no large AI model. Drag a PDF in, it automatically detects phone numbers, ID card numbers, bank card numbers, emails, names, addresses, dates of birth and gender/age, then covers them with **irreversible pixel mosaic** while stripping the underlying text layer, and saves as a new file.

Parts it can't auto-detect can be manually boxed and redacted, also pixel-level irreversible.

**Scanned, photographed and image-only PDFs are supported too** (since v1.4.6): pages without a text layer are first run through PP-OCRv4 on your own machine to recover the text and each character's position, then the exact same redaction rules apply. The models ship with the app — **still no network, nothing uploaded.**

Runs entirely on your own machine. No network, no upload, original file untouched. You choose where the redacted file is saved.

Available for **Windows** (single-file exe), **Android** (arm64 apk) and **Linux** (x86_64 AppImage). All three apply the same detection rules: Windows and Linux run the same code, while Android is a native rewrite of those rules, kept in step by a cross-platform parity test. **Each platform still has its own version number.** On Windows you can also install from **Microsoft Store** or **WinGet** — see [How to use](#how-to-use) below.

---

<h3 align="center">Drop it in, every match is marked</h3>

<p align="center">The PDF is analyzed in place: detected items are listed one by one on the left, the preview on the right already shows the mosaic, and anything you'd rather keep is one checkbox away. You can also export only the pages you pick.</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/win-work-en-dark.webp">
    <img src="docs/img/shot/win-work-en-light.webp" width="100%" alt="Windows work screen: detection list on the left, document preview with mosaic on the right, page-by-page export at the bottom">
  </picture>
</p>

<br>

<h3 align="center">On Android, everything is there</h3>

<p align="center">Pick a file on the home screen, draw boxes or erase them in the work screen, switch language and theme in Settings — the detection rules line up with the desktop build: the same test document, run on both sides, yields the same 452 results.</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/phone-feature-en-dark.webp">
    <img src="docs/img/shot/phone-feature-en-light.webp" width="100%" alt="Android: home screen, masked work area, and page-by-page export">
  </picture>
</p>

<br>

<h3 align="center">Settings are checkboxes, not config files</h3>

<p align="center">Save folder, update checking and UI language all live in one panel. Tick it and it takes effect — no commands, no JSON editing.</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/win-settings-en-dark.webp">
    <img src="docs/img/shot/win-settings-en-light.webp" width="100%" alt="Settings panel: save folder, language, update checking, version 1.4.11.5">
  </picture>
</p>

<br>

<h3 align="center">Chinese, and English too</h3>

<p align="center">The entire interface has an English version, switched from Settings, applied instantly, remembered next time.</p>

<p align="center"><sub>Note: English detection accuracy and feature completeness are still behind Chinese. See <a href="#language-support-english-works-but-it-is-not-good-yet">language support</a> below for the timetable.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/shot/lang-en-dark.webp">
    <img src="docs/img/shot/lang-en-light.webp" width="100%" alt="The same file in Chinese and English, both with page-by-page export">
  </picture>
</p>

<br>

<p align="center">
  <sub>The browser frames and documents are real captures; the added buttons are UI illustrations for the current version. On desktop, the frame around it is a <strong>browser window</strong>: the program serves the page locally and opens <code>127.0.0.1</code> in your default browser (Edge / Chrome …) — it is not a standalone desktop window app. More Android shots (loupe, scanned-PDF recognition, in-app update) are in <a href="docs/02-使用说明-安卓.md">the Android guide</a>.</sub>
</p>

---

<h3 align="center">The result: before and after</h3>

<p align="center">The same divider sweeping left to right — wherever it has passed, you are looking at the redacted page. The static comparison below is the one to zoom into.</p>

![Redaction demo: a divider sweeps across, and the area it passes is the redacted result](docs/img/demo-wipe-en.gif)

> This is not a mock-up: it is the same English form, before and after, stacked on top of each other. Where the divider has passed, you are looking at the redacted page. Phone numbers, emails and bank cards are covered by mosaic; ordinary info such as dates, job titles and addresses is preserved.

![Before / After comparison](docs/img/comparison-en.png)

> Left is the original form, right is the redacted result. Full size is 2064x1432; pages shrink it to fit — **[open the full-size image](docs/img/comparison-en.png)** to zoom into details (on Gitee/GitHub you can also click the image above). Phone numbers, emails and bank cards are masked; dates, job titles, addresses and other ordinary info stay readable.

---

## Who made this

- **Lead author: was a junior high school student when this project was created.** Requirements, detection rule design, and acceptance testing were all completed by the author.
- **Development: Tencent WorkBuddy × DeepSeek-V4.1-Flash.** Code was written under the author's direction and repeated acceptance reviews. Note: DeepSeek-V4.1-Flash is the model we usually and mainly rely on - the core backbone for most scenarios and maintenance; other models such as GLM 5.3 Flash and Hy4 Flash are used occasionally.
- **License: GNU AGPL-3.0-or-later.** See [LICENSE](LICENSE), and [ADDITIONAL-TERMS.md](ADDITIONAL-TERMS.md) for extra terms.
- **Maintained** in spare time by one person. The code is fully open — fork and improve it whenever you like, no need to ask. See [Maintenance & feedback](#maintenance--feedback) at the end for details.

<details>
<summary>Model version note</summary>

Before 14 December 2026, build 1017 can be fairly confidently confirmed as the DeepSeek V4.1 Flash version in use; from 15 December 2026 it was switched to build 1214 following the official update.

</details>

## What it can detect

| Type | Description | Redaction |
| --- | --- | --- |
| Phone numbers | Supports `138****`, `+86 138` formats | Full coverage |
| ID card numbers | 18-digit and 15-digit, with checksum and country/region code validation | Full coverage |
| Bank card numbers | 16–19 digits, Luhn check to avoid redacting ordinary numbers | Full coverage |
| Emails | Common email formats | Full coverage |
| Landline numbers | `area-code-number`, `area-code number` | Full coverage |
| Addresses | Province/city/district + street, including "XX Road XX No. XX Room" | Full coverage |
| Postcodes | 6-digit code after a "postcode / postal code" label | Full coverage |
| Birth dates | Only dates with "born / birthday / born on" context | Full coverage |
| Gender / age | `Gender: female`, `, female,`, `30 years old` patterns | Covered |
| Names | Keep surname, redact given name: `张某某` → `张██` | Surname kept |

**Ordinary dates (meetings, contracts, signing), amounts, license plates, tracking numbers, employee IDs, model numbers are NOT redacted.** Number types are validated, so noise info is preserved. Detection, OCR and redaction all run **fully offline** — your document is never sent to any server.

## Three strengths: offline first · lightweight · low-spec

> **Offline is the first principle of this project.** The app is offline by default: detection, redaction and file generation all happen in local memory and a temporary folder, cleaned up on exit. The only network access is an **optional update check** (one silent read of a public version number at launch, switchable to manual-only in Settings); with no connection it is silently skipped and **redaction never depends on the network**. No third-party SDKs — no analytics, no tracking, no document uploads.

| Strength | What it means for you | Best for |
| --- | --- | --- |
| **Fully offline** | Your file stays on your machine from start to finish, never passing through an online site or AI service; works without internet | Contracts, court rulings, medical records, ID documents; corporate intranets, air-gapped or offline environments such as flights |
| **Lightweight deployment** | Single-file exe / AppImage / apk, ready to run; no installation, no Python, no environment setup, no server | People who don't want to fuss with setup, occasional use on someone else's PC, carrying it on a USB stick |
| **Runs on low specs** | Local CPU is enough — no discrete GPU, no online AI model; Windows 10/11 64-bit, Ubuntu 22.04+, Android arm64 | Older office machines, thin laptops without a GPU, domestic OS and mobile users |

> In short: **hand your sensitive files to your own computer, not to someone else's server.** If you care about privacy, need offline processing, and want something that just works out of the box, this tool is for you.

## Beyond auto-detection, manual tools

| Feature | Description |
| --- | --- |
| Manual box redaction | Click "Box redaction" in the toolbar, drag a box on the page, release to finish. For scans the OCR could not read, images embedded in a text-layer PDF, or conservative misses. On Android you drag with a finger and a **2.8× loupe** follows your fingertip, magnifying the dashed box you are drawing too |
| Double-click to mute | Double-click (double-tap on Android) any box — auto-detected or hand-drawn — to cancel that redaction; the box turns grey. Double-click again to restore. A hint bar at the top says so |
| Per-item confirmation | Each detection result has a checkbox; uncheck what you don't want redacted. Click an item to jump to the page and highlight it |
| Custom save location | Click "Generate" and it pops up a folder picker first; optionally check "default to this path" and "don't ask again" |
| Change anytime in Settings | Top-right "Settings" panel with checkboxes: default save path, whether to ask each time. No config file, no CLI arguments |
| Zero changes to original | Only reads the original PDF, saves as a new file; auto-numbers to avoid overwriting |

## How to use

### Where to download, and what is kept where (read this first)

| Case | Gitee (China, recommended) | GitHub |
| --- | --- | --- |
| **Latest release** (Windows + Android + Linux) | [releases/latest](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) — `PDFPrivacyMasker-<version>.exe`, `.apk`, `-x86_64.AppImage` and `SHA256SUMS.txt` are **all there** | Same release, all assets |
| **Previous release** (all three) | All three installers are kept too; open [releases](https://gitee.com/bio234/pdf-privacy-masker/releases) and pick its tag | Same release, all assets |
| **Older releases** | Release notes only, **no installers** — you have to check GitHub for them | [All releases](https://github.com/neurotracee/pdf-privacy-masker/releases); a specific one: `https://github.com/neurotracee/pdf-privacy-masker/releases/tag/v<version>` |

> **Why**: Gitee allows only **1 GB of release attachments per repository** (across all versions), which cannot hold a dozen installers across three platforms. So Gitee keeps installers for **the latest and the previous release only** — exe, apk and AppImage together, **as long as the quota allows, with no platform left behind**; only older attachments are removed in one batch, and **their release notes are left untouched**. Older versions are therefore unavoidable GitHub-only — sorry about that.
> **No platform of the latest release is GitHub-only**: the exe, the apk and the AppImage all sit in the Gitee assets area.
>
> - Latest: https://gitee.com/bio234/pdf-privacy-masker/releases/latest
> - All history (GitHub): https://github.com/neurotracee/pdf-privacy-masker/releases
> - Specific older version: https://github.com/neurotracee/pdf-privacy-masker/releases/tag/v`<version>`

### Option 1: Use the packaged exe (recommended, Windows)

1. Download `PDFPrivacyMasker-<version>.exe` from a release page — the version in the file name is whatever is current: [Gitee releases](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) · [GitHub releases](https://github.com/neurotracee/pdf-privacy-masker/releases/latest). Both repos publish the same build; use whichever is faster for you.
2. Double-click to run. **No Python install needed, no network needed.**
3. First launch takes 1–2 seconds (single-file app self-extracts to temp dir), that's normal.
4. If Windows shows "Windows protected your PC", click "More info → Run anyway" — the app has no code signing certificate, but it works fine.

The UI opens automatically in your browser at a random `127.0.0.1` port. Close the app by clicking "Exit" in the top-right corner.

> Installer names carry the version now, and these docs no longer pin one — always take the newest from the releases page and you cannot end up with a stale build.

### Option 1b: Install the apk (Android)

1. Download `PDFPrivacyMasker-<version>-arm64.apk` (Android 8.0+, arm64 devices) from a release page: [Gitee releases](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) · [GitHub releases](https://github.com/neurotracee/pdf-privacy-masker/releases/latest). Both repos publish the same build.
2. Tap to install; allow "unknown sources" for your file manager if the system asks.
3. Tap a PDF on the home screen, confirm the detections, then tap "Mask PDF" and pick a folder.

> **An "unverified developer" or "information may be collected by third parties" warning is expected — your download is not broken.** What each one means, how to install (tick "I understand the risk", then "Install anyway"), and the only network access this app performs are all covered in 👉 [Before You Install](docs/before-install.md), so they are not repeated here.

Two permissions, both only for updates: `INTERNET` reads the public version number and downloads the installer; `REQUEST_INSTALL_PACKAGES` hands the installer to the system installer, which asks you once more. No storage permission — files are picked through the system file picker, and all masking happens on device.

### Option 1c: Linux (AppImage, no installation)

1. Download `PDFPrivacyMasker-<version>-x86_64.AppImage` (about 88 MB): [Gitee releases](https://gitee.com/bio234/pdf-privacy-masker/releases/latest) · [GitHub releases](https://github.com/neurotracee/pdf-privacy-masker/releases/latest). **The AppImage for the latest and the previous release is available on both**, so pick the closer one.
2. Make it executable and run it, or just double-click it in your file manager:

   ```bash
   chmod +x PDFPrivacyMasker-<version>-x86_64.AppImage
   ./PDFPrivacyMasker-<version>-x86_64.AppImage
   ```

3. It starts a local server on `127.0.0.1` and opens your default browser. Close the page or press `Ctrl+C` when you are done.
4. When choosing an output folder, a native dialog appears if `zenity` or `kdialog` is installed; otherwise type the path into the page — either works.
5. First launch is slower (the AppImage unpacks itself into a temp directory), later launches are faster. The baseline is Ubuntu 22.04 (glibc 2.35); newer distros are fine, older ones (e.g. Ubuntu 20.04) may not run.

> Prefer not to use the AppImage? Run from source: `python3 -m pip install -r requirements.txt && python3 pdfmask.py`.

### Option 1d: Microsoft Store (Windows)

1. Open the store page and install: [PDF Privacy Masker · Microsoft Store](https://apps.microsoft.com/detail/9MZ3NMPZW0WB).
2. The store build ships as an MSIX package (x64) and **is updated by Microsoft Store**, so later upgrades need no manual download.
3. The store listing may lag slightly behind the release page; pick Option 1 if you want the newest build right away.

### Option 1e: WinGet (Windows, command line)

```bash
winget install --id Neurotracee.PDFPrivacyMasker
```

The manifest is under review in the winget-pkgs repository ([PR #495843](https://github.com/microsoft/winget-pkgs/pull/495843)); **the command works once it is merged**. Until then use Option 1 or Microsoft Store.

### Where are the redacted files saved

First time you click "Generate Redacted PDF", it pops up a folder picker. Pick a folder and click "OK". Two checkboxes in the window:

- **Default to this path next time**: future launches stay in this folder
- **Don't ask again**: save directly here without popping up

You can change these anytime in the top-right "Settings". If nothing is set, dragged-in files go to the system "Downloads" folder, and double-clicked PDFs go next to the original file.

The picker is the native Windows folder dialog; you can also paste a path directly. If the folder doesn't exist, the app creates it. The original PDF is always read-only, never modified or overwritten.

### The switches in Settings

- **Check for updates**: one silent check at launch, offering an update only when a newer build exists; Settings can switch it to manual only. Offline, it is skipped silently and the app stays fully usable. On Android the installer is downloaded inside the app and handed to the system installer. Detailed notes for each version live on the release pages: [Gitee](https://gitee.com/bio234/pdf-privacy-masker/releases) · [GitHub](https://github.com/neurotracee/pdf-privacy-masker/releases).
- **Language** switches the whole interface between Chinese and English instantly, no restart. The choice is remembered in `settings.json`.
- **Back button / edge swipe (Android, since v1.4.5)**: while a file is open, both the back button and the full-screen gestures are caught and a small dialog offers **Keep editing** / **Save, then leave** (only once a result exists) / **Leave anyway**. Leaving returns to the app's home screen, not out of the app. Back from the home screen is what exits.

### Option 2: Run from source

```bash
pip install -r requirements.txt
python pdfmask.py
```

Requires Python 3.11+.

### Option 3: CLI batch mode

```bash
python pdfmask.py --cli input.pdf output.pdf
```

Prints a JSON listing every detection result's page and coordinates.

---

## About attribution (read this before forking or commercial use)

This project **allows commercial use and forks**, no payment, no application, no approval needed (the author checks the project roughly once every 1–2 months, so responses may be slow).

But the **three hard requirements below** are part of [ADDITIONAL-TERMS.md](ADDITIONAL-TERMS.md) declared under AGPL-3.0 Section 7(b). Removing any of them is non-compliant:

### ① Keep the author attribution

Keep these two lines verbatim, don't replace with someone else's name:

```
Lead author: was a junior high school student when this project was created
Developed by Tencent WorkBuddy × DeepSeek-V4.1-Flash

Note: DeepSeek-V4.1-Flash is the model we usually and mainly rely on - the core backbone for most scenarios and maintenance; other models such as GLM 5.3 Flash and Hy4 Flash are used occasionally.
```

This is based on AGPL-3.0 Section 5 (preserve copyright notices); Section 7(b) explicitly allows the copyright holder to require attribution.

### ② Show the original project URL in the program

```
https://github.com/neurotracee/pdf-privacy-masker
https://gitee.com/bio234/pdf-privacy-masker      # mirror / 镜像（国内访问更快）
```

**Must be visible to users** — in the About window, footer, help menu, or `--about` output, pick any one. Writing it only in `LICENSE` or a source comment hundreds of lines away **doesn't count**, because users won't see it during normal operation.

How this project does it (you can copy it directly):

| Location | Content |
| --- | --- |
| Footer | `Original project: https://github.com/neurotracee/pdf-privacy-masker` + `Gitee: gitee.com/bio234/pdf-privacy-masker` (both click to copy) |
| About window | `Original project` and `Mirror (Gitee)` lines, blue dashed clickable |
| CLI | `python pdfmask.py --about` prints attribution and URL |

### ③ State clearly if your version is modified

Unless you're distributing the original unmodified, add a prominent notice in the program:

> This program is based on https://github.com/neurotracee/pdf-privacy-masker
> (mirror: https://gitee.com/bio234/pdf-privacy-masker), modified, not released by the original author.

This prevents people from mistaking a modified version as the original author's — especially when your version has bugs, privacy risks, or starts charging.

### Beyond AGPL-3.0 itself

- **Open source alongside distribution**: when distributing the exe (or apk), provide the complete source code that builds it (Sections 4–6).
- **Network services also need source**: if you make a modified version into a website for others, you must give those users a way to get the source (Section 13).
- **Don't add stricter restrictions**: you can't change it to "no commercial use" or "no modification" — that conflicts with AGPL-3.0 and won't take effect.
- **Rename it**: the program name "PDF Privacy Masker" and icon are not covered by the license (Section 7(e)). Forks must rename and rebrand to avoid confusion.

Need closed-source commercial use? You must **both** get an exemption from the project author (response may take weeks, so don't count on it) **and** a commercial license from Artifex, the PyMuPDF copyright holder (see [NOTICE.md](NOTICE.md)). Both are required.

---

## Support

If this project saved you some time, you can buy me a bubble tea 🧋

![WeChat Donate](docs/img/wechat-donate.png)

> The caption inside that image is Chinese because it is WeChat's own donation poster, not something the app draws.

> **A star beats a tip.** If you don't feel like paying anything, starring the repo is the best support — it helps others find the project. Both apps have a **Star it** button in the About window (v1.4.2).
>
> Domestic users can also scan the QR code to buy me a milk tea — entirely optional; the app stays free and fully functional either way.
>
> Want to keep the QR? In the app, use **About → Save the tip QR** (Windows) or **long-press the QR code / tap Save the QR** (Android). Added in v1.4.1.

---

## Build your own

Windows exe:

```bash
pip install -r requirements.txt
pip install pyinstaller
pyinstaller pdfmask.spec --noconfirm --clean
```

Output is `dist/PDF隐私打码工具.exe`, about 73 MB, single-file, no install needed (roughly 30 MB of that is the local OCR models and runtime).
`version_info.txt` contains the exe's file properties (copyright, product name), adjust as needed.

Android apk: JDK 17 + Android SDK 34 + Gradle 8.7, open the `android/` directory. Name release assets `PDFPrivacyMasker-<version>-arm64.apk` — the updater reads the version from the file name. Full steps in [docs/05-构建与发布.md](docs/05-构建与发布.md).

## Language support: English works, but it is not good yet

> **The key point: supporting English does not mean doing English well.**
> "Supporting English" here means only that the **interface, the app and this site** can be switched to English and used normally.
> **Detection accuracy, detection results and feature completeness do not come with it** — all three are still clearly behind Chinese.

| Supported (language level) | Not really supported (result level) |
| --- | --- |
| English UI, site and docs exist | Detection accuracy on English documents is still low |
| One-click switch in Settings, no restart | English material is missed or misread, results are inconsistent |
| The whole redaction flow works in English | Some features are not on par with the Chinese build yet |

Many detection rules were written against Chinese documents and simply fail when applied to English material — which is why we separate "it runs" from "it works well".

**The dates below are estimates made on 2026/12/03.** The English commitments are fairly firm; anything about other languages is much less certain.

| Item | Status | Estimate |
| --- | --- | --- |
| English UI and English docs | available | shipped |
| English feature gaps closed | in development | expected by 2027/01/10 |
| English detection accuracy improved | planned | expected by March 2027 |
| Other languages (UI first, features later) | planning only, not decided | if started, 2027/06/03 – 2027/12/03 |

**Other languages are at the planning stage only.** Whether we do it, and which languages, depends on how things stand at the time and on the author's own decision — no guarantee can be given now. If we do go ahead, within the next six months to a year we would support the higher-share languages among the world's top five by number of speakers, likely in the same shape as English: **the app can switch to that language, which does not mean features and results are supported yet** — those would be filled in on the site and in the app step by step. No start date has been set.

## Known limitations

- **Detection quality on scanned PDFs depends on the scan.** Text-layer PDFs give exact coordinates; scans rely on OCR inference, so blur, heavy skew, uneven lighting or very small text can cause misses or misreads. The UI marks which pages went through OCR. Please verify the result on important documents and box anything missed by hand — **an empty detection result does not mean the page has no private data.**
- **Encrypted PDFs need password removed first.**
- **Chinese numeral numbers** (like "一三八零零") are not detected.
- **Names ending in 镇/苑/道/路/村/庄** are skipped because they're indistinguishable from place names — better to miss than to mis-redact.
- **Names split across line breaks** (surname at end of line, given name at start of next) may be missed.
- **Uncertain names** are listed as orange "suspected" items, unchecked by default, requiring you to manually check. This avoids mis-redacting ordinary nouns in the text.
- **On Android the output is full-page images.** Each page is re-rendered as JPEG and assembled into a new PDF, so the redacted file **cannot be searched and its text cannot be copied**; it is usually larger too. The Windows build keeps the vector layout and only removes the text layer at the hits. This is a deliberate trade for wiping the text layer (spelled out since v1.4.4).
- **Annotations are handled as a whole.** On Windows an annotation containing sensitive content is deleted entirely; on Android its whole rectangle is mosaicked. If one annotation holds both sensitive content and text worth keeping, all of it goes — write a separate clean note instead.

## Before you install

> Android may say "unverified developer" or warn that information may be collected by third parties; Windows may say "Windows protected your PC". **All three are normal and none of them means malware.** How to get past them, why they appear, and the only network access this app performs are in 👉 **[Before You Install](docs/before-install.md)** — two minutes, and it applies to every future version.


## Dependencies & License

| Dependency | Version | License |
| --- | --- | --- |
| [PyMuPDF](https://pymupdf.readthedocs.io/) / MuPDF | 1.28.x | **AGPL-3.0** or Artifex commercial license |
| [Pillow](https://python-pillow.org/) | 13.x | HPND (similar to MIT) |
| [PyInstaller](https://pyinstaller.org/) | 6.x | GPL-2.0-or-later with packaging exception |
| [ONNX Runtime](https://onnxruntime.ai/) (local OCR only) | 1.31.x | MIT |
| [NumPy](https://numpy.org/) (local OCR only) | 2.5.x (2.4.x on Python 3.11) | BSD-3-Clause |
| PP-OCRv4 detection / recognition models (local OCR only) | mobile | Apache-2.0 |
| [PDFBox-Android](https://github.com/TomRoush/PdfBox-Android) (Android only) | 2.0.27.0 | Apache-2.0 |
| [ONNX Runtime Android](https://onnxruntime.ai/) (Android OCR only) | 1.20.0 | MIT |

This project chooses AGPL-3.0 precisely because the core PDF library PyMuPDF is dual-licensed under AGPL-3.0: **distributing the packaged app means the whole application must be AGPL-3.0 open source.** See [NOTICE.md](NOTICE.md).

## Privacy notes

- The app only listens on `127.0.0.1`, no external ports.
- **No third-party SDKs at all**: no analytics, no tracking, no ads, no crash reporting, no account login.
- **Network use is limited to update checks**: one public version number is read from Gitee or GitHub (plus the installer itself if you choose to update); nothing is uploaded. One check at launch by default, or manual-only if you switch it in Settings; offline it is skipped silently.
- Processing happens entirely in local memory and temp files; temp files are cleaned on exit.
- Output PDF metadata is stripped — no tool name, no timestamp written.
- As for your documents, the only file written is your specified output path (plus the small preference file below).
- The app stores a preference file at `%APPDATA%\PDF隐私打码工具\settings.json` — only the default save path, the two save toggles, the UI language, whether to auto-check for updates, and the update source. No document content, no personal info. Delete it to reset.
- On Android there are two permissions, both used only in the update flow: `INTERNET` (version number and installer download) and `REQUEST_INSTALL_PACKAGES` (handing the installer to the system). No analytics, no uploads.

## License

GNU Affero General Public License v3.0 or later, see [LICENSE](LICENSE).
Extra terms under Section 7(b), see [ADDITIONAL-TERMS.md](ADDITIONAL-TERMS.md) — the core is one sentence: **fork or commercial use must keep the author attribution and original project URL in the program.**

```
Copyright (C) 2026 a junior high school student at the time of project creation

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published
by the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.
```

## Docs

| What | Where |
| --- | --- |
| What changed in this version, what got fixed | [CHANGELOG.md](CHANGELOG.md) |
| Doc map — where every file is, how to find things | [DOCS.md](DOCS.md) |
| Windows / Android user guides | [docs/01](docs/01-使用说明-Windows.md) · [docs/02](docs/02-使用说明-安卓.md) |
| Detection rules & limitations | [docs/03](docs/03-识别规则与已知限制.md) |
| FAQ | [docs/04](docs/04-常见问题.md) |
| Build, test, release | [docs/05](docs/05-构建与发布.md) |
| How to publish a release (web UI, step by step) | [docs/06](docs/06-发布Release操作指南.md) |
| Contribute, report bugs, add rules | [CONTRIBUTING.md](CONTRIBUTING.md) |

The Android app has no separate README on purpose: both platforms share one set of capabilities, licence and attribution, and two copies always drift apart.

> Another project by the same author: [AutoSwipe](https://neurotracee.github.io/auto-swipe/en/) — Android auto-scroll over accessibility, local-only, nothing uploaded.

## Maintenance & feedback

This project is maintained by one person in their spare time, and the priorities are plain: **does it detect correctly, does it ever break a file, can anything private slip through** — those come first; cosmetic polish and nice-to-haves can wait. The code is fully open — fork and improve it whenever you like, no need to wait for a reply.

- **Report a bug**: use the issue templates and include the version, your OS, and the steps to reproduce. Issues are open on both hosts: [Gitee Issues](https://gitee.com/bio234/pdf-privacy-masker/issues) · [GitHub Issues](https://github.com/neurotracee/pdf-privacy-masker/issues/new/choose).
- **Suggest a change or send code**: read [CONTRIBUTING.md](CONTRIBUTING.md) first — it covers the layout, how to run the self-check, and what a patch is expected to include.
- **Replies may be slow**: if it is seen it gets handled. No reply does not mean it was ignored or rejected.

