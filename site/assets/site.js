const I18N = {
  zh: {
    "brand.name":"PDF 隐私打码工具",
    "ai.note":"网页为 AI 生成，仅供创意参考，具体以实际为准。",
    "nav.detect":"能认出什么","nav.privacy":"隐私","nav.platforms":"界面","nav.effect":"效果","nav.faq":"常见问题","nav.repo":"去仓库","nav.download":"下载",
    "repo.choose":"选择要前往的仓库","repo.gh":"GitHub 仓库","repo.gitee":"Gitee 仓库","repo.cnb":"CNB 仓库","repo.atomgit":"AtomGit 仓库",
    "hero.badge":"本地离线的 PDF 隐私打码工具：自动识别手机号、身份证号、银行卡号、姓名、地址，用不可还原的马赛克盖掉并抹除文字层。",
    "hero.h1":"<span class=\"h1-k\">PDF 隐私打码工具：</span><span class=\"h1-k\">识别并遮住敏感信息，</span><br><span class=\"grad\">全程不上传。</span>",
    "hero.lead":"把 PDF 拖进去，手机号、身份证号、银行卡号、姓名、地址自动认出，用<b>不可还原的马赛克</b>盖掉，并把底层文字层一并抹除。全程在你自己的电脑上跑，原文件一个字节都不动。",
    "hero.ctaGitee":"Gitee 免费下载","hero.ctaGiteeNote":"国内推荐 · 更快更稳","hero.ctaGithub":"GitHub 下载",
    "hero.meta":"Windows · Android · Linux · macOS 四平台 · 免安装 · v1.4.12.20",
    "hero.before":"原始 PDF","hero.after":"打码后","hero.wipeHint":"拖动中间的分割线",
    "hero.note":"真机截图：电脑、文档与手机界面均为程序真实运行画面；手机外壳、渐变与投影为 AI 辅助合成的展示效果。",
    "effect.kicker":"RESULT","effect.h2":"打码前后，拖一拖看",
    "effect.lead":"左边拖动分割线，对比同一页打码前后；右边是完整对照。普通日期、金额、车牌（无归属语境时）原样保留，只抹敏感信息。",
    "effect.note":"示例为虚构演练文档，不含任何真实个人信息。",

    "feat.kicker":"FEATURES","feat.h2":"主要功能一览",
    "feat.lead":"挑三处最常用的界面给你看：打开应用、自动打码、按页导出。截图取自安卓真机，只有外层手机壳与边框是 AI 辅助合成的。",
    "feat.f1t":"打开就能用","feat.f1d":"选好 PDF 即可开始，原件只读、不会被改动；扫描件、拍照件也直接丢进来。",
    "feat.f2t":"自动打码，逐条核对","feat.f2d":"左边列出识别结果，右边预览马赛克；不想涂的取消勾选，漏掉的手动框选。",
    "feat.f3t":"按页导出 / 自定义导出页面","feat.f3d":"两列大缩略图选页，点选顺序即输出顺序；可合并 PDF、每页 PDF 或每页图片，只导出你要的几页。",
    "feat.f1img":"安卓端主界面：选择 PDF 文件",
    "feat.f2img":"工作区：自动识别敏感信息并打码",
    "feat.f3img":"按页导出：勾选指定页面并导出",
    "feat.note":"这三屏来自安卓真机实截：屏幕里的界面都是程序真实运行画面；外面那层手机外壳、圆角边框与投影才是 AI 辅助合成的，只是展示用的外壳，不是真实机器外观。Windows、Linux 与 macOS 的按页导出界面一致，四平台规则与版本号相同。",
    "steps.kicker":"HOW IT WORKS","steps.h2":"三步，从打开到拿到新文件",
    "steps.s1t":"拖进去","steps.s1d":"拖入或双击打开 PDF，全程离线处理。扫描件、拍照件也直接丢进来，不用先转成文字版。",
    "steps.s2t":"核对","steps.s2d":"每条结果都能取消勾选；认不出的地方，框选一下手动打码。",
    "steps.s3t":"生成","steps.s3d":"保护新文件：问你要存到哪，另存为新文件，原文件只读、同名自动加序号；也支持按页导出或自定义导出页面。",
    "hero.ctaWin":"Windows 下载","hero.ctaWinNote":".exe / 商店 ▾",
    "hero.ctaAndroid":"Android 下载","hero.ctaAndroidNote":".apk · 手机 ▾",
    "hero.ctaLinux":"Linux 下载","hero.ctaLinuxNote":".AppImage · x86_64 ▾",
    "hero.ctaMac":"macOS 下载","hero.ctaMacNote":".zip · 双芯片 ▾",
    "hero.ctaHint":"不确定？点「Windows 下载」可选 .exe（Gitee / CNB / AtomGit / GitHub）或微软商店；手机选 .apk，Linux 选 .AppImage，macOS 选 .zip（Apple Silicon / Intel）",
    "why.kicker":"WHY","why.h2":"为什么做这个",
    "why.p1":"父亲处理劳动纠纷时，手里那几份判决书上写着手机号、身份证号和家庭住址。材料要给别人看，却不敢直接上传——在线打码网站要传文件，发给 AI 助手也一样，文件先离开了自己的电脑。",
    "why.p2":"所以做了这个工具：离线是第一原则——识别和打码全程在本机完成，不联网、不上传，只把遮好的新文件拿出去用，原件一直留在自己手里。",
    "why.sign":"—— 开发者 neurotracee",

    "ob.title":"<b>全程离线</b>，文件不离开你的电脑",
    "ob.desc":"打开、识别、打码、保存都在本机完成。断网照常使用，敏感材料不必上传到任何在线网站或 AI 服务。",
    "ob.t1":"不联网 · 不上传","ob.t2":"轻量免安装","ob.t3":"低配置可跑",
    "edge.kicker":"THREE STRENGTHS","edge.h2":"离线优先，轻量不挑配置",
    "edge.lead":"给重视隐私、需要离线处理、又不想折腾环境的人：下载即用，普通电脑就能跑。",
    "edge.t1":"核心特色",
    "edge.c1t":"完全离线","edge.c1d":"识别、打码、生成文件都在你自己电脑上完成，文件不联网、不上传、不经过在线服务。断网也能正常工作。适合合同、判决书、病历、身份证件等敏感材料，以及内网、涉密或飞行途中等无网环境。",
    "edge.c2t":"轻量部署","edge.c2d":"Windows 单文件 exe、Linux AppImage、安卓 apk、macOS 便携 zip，下载即用。免安装、不装 Python、不配环境、不部署服务端；临时在别人电脑上用、U 盘随身携带都方便。",
    "edge.c3t":"低配置可跑","edge.c3d":"本地 CPU 即可运行，无需独立显卡、无需在线大模型。Windows 10/11 64 位、Ubuntu 22.04 及以上、安卓 arm64、macOS 11 及以上（Apple Silicon / Intel）；老旧办公机、无显卡轻薄本、手机端都能用。",
    "edge.note":"说明：这里说的「轻量」指部署与使用方式——下载即用、不装环境；安装包已把识别与本地 OCR 能力一并打包。",

    "lg.kicker":"LANGUAGE SUPPORT","lg.h2":"English 能用，但还不算好",
    "lg.lead":"支持英语，不代表英语做得好。这里先把「能切换」和「做得好」分开说清楚。",
    "lg.key_t":"重点：支持英语 ≠ 英语做得好",
    "lg.key_d":"「支持英语」只指界面、软件、官网能切成英文、能正常操作；<b>识别准确率、识别效果、功能完整度并不跟着一起支持</b>，这三项在英文上都还明显弱于中文。",
    "lg.yes_t":"已经支持的（语言层面）",
    "lg.yes1":"程序界面、官网、文档都有英文版",
    "lg.yes2":"设置里一键切换，不用重启",
    "lg.yes3":"英文界面下可以完整走完打码流程",
    "lg.no_t":"还不算支持的（效果层面）",
    "lg.no1":"英文文档的识别准确率仍偏低",
    "lg.no2":"英文场景下容易漏认、认错，效果不稳定",
    "lg.no3":"部分功能与中文版不对等，尚未补齐",
    "lg.s1t":"英文界面与英文文档","lg.s1d":"已可用 · 已上线",
    "lg.s2t":"英语版功能补齐","lg.s2d":"开发中 · 预计 2027/01/10 前上线",
    "lg.s3t":"英语识别准确率提升","lg.s3d":"计划中 · 预计 2027 年 3 月前",
    "lg.s4t":"其他语言（先界面、后功能）","lg.s4d":"仅为计划，是否做未定 · 若开工，2027/06/03 – 2027/12/03",
    "lg.foot":"以上时间是 2026/12/03 做出的预估。其他语言目前只在计划层面，做不做、做哪些要看当时的实际情况和作者本人的决定；如果决定开发，会在未来半年到一年内支持全球使用人数前五的语言中占比更高的其他语言，形式可能与英语相同——先让软件能切换到那个语言，不代表功能与效果也已支持，之后逐步补齐。开工日期暂未确定。",

    "detect.kicker":"DETECTION","detect.h2":"自动认出这 12 类",
    "detect.lead":"号码类都带校验（身份证校验位、银行卡 Luhn）。拿不准的一律放过，宁可少打，也不乱打正文。",
    "detect.n1":"手机号","detect.d1":"138****、+86 138 等写法",
    "detect.n2":"身份证号","detect.d2":"18 位与 15 位，含校验位",
    "detect.n3":"银行卡号","detect.d3":"16–19 位，Luhn 校验防误判",
    "detect.n4":"邮箱","detect.d4":"常见邮箱格式，整段覆盖",
    "detect.n5":"座机号","detect.d5":"区号-号码、区号 号码",
    "detect.n6":"地址","detect.d6":"省市区 + 街道门牌，含「XX 路 XX 号 XX 室」",
    "detect.n7":"邮编","detect.d7":"只认「邮编 / 邮政编码」后的 6 位数字",
    "detect.n8":"出生日期","detect.d8":"只在「出生 / 生日 / 生于」语境下打码",
    "detect.n9":"性别","detect.d9":"性别：女、李四，男，1990 年…",
    "detect.n10":"年龄","detect.d10":"年龄：30 岁、今年 30 岁、30 周岁",
    "detect.n11":"车牌号","detect.d11":"附近有「车辆 / 行驶证 / 车主」时才打",
    "detect.n12":"姓名","detect.d12":"默认保留姓氏、只遮名字：张某某 → 张██；勾选后连姓氏一起遮",
    "detect.n13":"门诊号","detect.d13":"门诊号 / 就诊号 / 挂号号，位数不限",
    "detect.n14":"住院号","detect.d14":"住院号 / 病案号 / 病历号",
    "detect.n15":"床号","detect.d15":"床号 12、12-3、A12 都认",
    "detect.negTitle":"这些不会被误打","detect.neg1":"普通日期","detect.neg2":"金额","detect.neg3":"车牌（无归属语境时）",
    "detect.neg4":"快递单号","detect.neg5":"工号","detect.neg6":"型号",
    "detect.ocrTitle":"扫描件、拍照件也能认",
    "detect.ocr":"没有文字层的页面，先用随程序分发的 PP-OCRv4 在本机 CPU 上认出文字与坐标，再套完全同一套规则——不是降级逻辑，运行时不联网、不上传。",

    "manual.kicker":"BEYOND AUTO","manual.h2":"自动之外，还有手动",
    "manual.lead":"自动识别不是万能的。所以每一条结果都能被你改写，而不是只能全信或全不信。",
    "manual.c1t":"框选就打","manual.c1d":"按住鼠标拉一个框，松手即成。安卓端手指右上方会浮出 2.8 倍放大镜，虚线框一起放大。",
    "manual.c2t":"双击取消","manual.c2d":"双击任意一个方框，这一处立刻取消、框变灰；再双击恢复。自动的、手画的都算。",
    "manual.c3t":"逐条确认","manual.c3d":"每条结果都有勾选框，点一条会跳到对应页面并高亮，改完再生成。",

    "privacy.kicker":"PRIVACY","privacy.h2":"隐私不靠承诺，靠架构",
    "privacy.lead":"你不需要相信任何一句话，只需要看它跑在哪里。",
    "privacy.i1t":"只监听 127.0.0.1","privacy.i1d":"界面开在本机回环地址的随机端口，不对外暴露，同一局域网的其他设备碰不到。",
    "privacy.i2t":"处理过程零上传","privacy.i2d":"打码在本机内存与临时目录完成，退出即清理。唯一联网的是「检查更新」，只读一个公开版本号，断网静默跳过。",
    "privacy.i3t":"输出清空元数据","privacy.i3d":"新 PDF 不写工具名、不写时间戳；命中处的文字层一并抹除，不只是盖一层色块。",
    "privacy.i4t":"OCR 也在本地","privacy.i4d":"PP-OCRv4 模型约 15 MB，随程序分发，CPU 推理，不调用任何在线服务，也不上传图片。",
    "privacy.note":"偏好文件只记「默认保存路径、两个勾选、界面语言、更新设置」五项，不含任何文档内容，删掉即恢复默认。<a href=\"/pdf-privacy-masker/privacy.html\">完整隐私政策 →</a>",

    "platforms.kicker":"SCREENS","platforms.h2":"界面长这样",
    "platforms.lead":"四平台共用同一套识别规则、同一个版本号。截图均为程序真实运行画面；手机已去掉状态栏与底部手势横条，外壳与投影为合成效果。",
    "platforms.tagWin":"推荐","platforms.tagAnd":"移动端",
    "platforms.wd":"左边逐条列出识别结果，右边预览马赛克效果，底部还能只导出选中的几页。单文件 exe 免安装，打码后仍可搜索、复制。Windows 用户也可以直接到 <a href='https://apps.microsoft.com/detail/9MZ3NMPZW0WB' target='_blank' rel='noopener'>微软商店</a> 安装。",
    "platforms.ad":"打开应用的主界面、打码实际效果与按页导出，三屏一次看全。输出为图片型 PDF，文字层彻底不可恢复。",
    "platforms.linux":"Linux：AppImage 单文件（Ubuntu 22.04 及以上，x86_64），点上方「Linux 下载」即可，识别规则与另外三个平台完全一致。",
    "platforms.mac":"macOS：便携 zip（macOS 11 及以上；Apple Silicon 与 Intel 各一份，各约 75 MB），解压后把「PDF隐私打码工具.app」拖进「应用程序」。未做 Apple 开发者签名与公证，首次打开请右键（或 Control 点按）→「打开」→ 再点「打开」，之后正常双击即可；更新走程序内「检查更新」，下载新 zip 替换旧 .app。",

    "shots.c1":"左：原始文档。右：打码后。普通日期、金额、车牌（无归属语境时）原样保留。",
    "shots.c2":"保存位置、更新源、界面语言都在设置里，勾选即可。",

    "oss.kicker":"OPEN SOURCE","oss.h2":"开源，所以可核验",
    "oss.lead":"代码全公开，两个平台指向同一提交。选 AGPL-3.0 不是口号——核心库 PyMuPDF 就是 AGPL，打包分发就必须开源整个应用。",
    "oss.s1l":"附加条款要求保留署名与原地址","oss.s2l":"项端到端自检，每次推送都跑",
    "oss.s3l":"个仓库：GitHub 主仓 + Gitee 镜像","oss.s4l":"次处理过程的外部请求",

    "faq.kicker":"FAQ","faq.h2":"常见问题",
    "faq.q1":"Windows 提示「已保护你的电脑」怎么办？",
    "faq.a1":"点「更多信息 → 仍要运行」。程序没有购买数字签名证书，这不影响任何功能。",
    "faq.q2":"扫描件打得准吗？",
    "faq.a2":"取决于拍摄质量。文字层 PDF 的坐标是精确的；扫描件靠 OCR 反推，模糊、倾斜、字太小都可能漏认。程序会标出哪几页用了 OCR，重要文件请核对，漏掉的地方用框选补上。",
    "faq.q3":"加密 PDF 能用吗？","faq.a3":"需要先解除密码再处理。",
    "faq.q4":"打码后还能搜索、复制文字吗？",
    "faq.a4":"Windows、Linux 与 macOS 版可以，只抹掉命中处的文字层，其余文字仍可搜索、复制；安卓版输出整页图片，不能搜索——这是为了彻底抹除文字层有意做的取舍。",
    "faq.q5":"可以商用或二次开发吗？",
    "faq.a5":"可以，不用付钱，也不用申请。但必须在程序里保留作者署名和原项目地址，改过的版本要说明改过——这是 AGPL-3.0 附加条款的硬要求。",
    "faq.q6":"安卓安装时提示风险、「信息将被第三方收集」？",
    "faq.a6":"2026 年 11 月起部分品牌商店要求开发者实名校验，作者未成年暂无法完成，安装时勾「已知悉应用风险」→「仍然安装」即可，只是提醒、不是拦截。「信息将被第三方收集」是系统模板文案：本程序没有任何第三方 SDK，不收集任何信息。",

    "download.kicker":"GET IT","download.h2":"拿去用",
    "download.lead":"Windows exe、安卓 apk、Linux AppImage、macOS zip（arm64 / x64）都在发布页，文件名带版本号。Gitee、CNB、AtomGit 与 GitHub 是同一份文件，任选其一；Windows 也可以从微软商店或 WinGet 安装。",
    "download.gitee":"Gitee 发布页","download.giteeNote":"国内首选 · 与其它平台同一份文件",
    "download.cnb":"CNB 发布页","download.cnbNote":"国内镜像 · 与 Gitee 同一份文件",
    "download.atomgit":"AtomGit 发布页","download.atomgitNote":"国内镜像 · 与 Gitee 同一份文件",
    "download.github":"GitHub Releases","download.githubNote":"海外源 · 国内较慢，不推荐","download.src":"源码与 Issues",
    "download.store":"微软商店","download.storeNote":"Microsoft Store · 商店托管更新",
    "winDl.exeTitle":"发布页下载 .exe（免安装）","winDl.storeTitle":"或从微软商店安装","winDl.storeNote":"商店托管更新 · 上架版本可能稍晚",
    "winDl.macArmTitle":"Apple Silicon（M 系列） · arm64","winDl.macIntelTitle":"Intel 芯片 · x64",
    "winDl.gitee":"Gitee 下载","winDl.cnb":"CNB 下载","winDl.atomgit":"AtomGit 下载","winDl.github":"GitHub 下载","winDl.macFileNote":"解压得到 .app · 约 75 MB","winDl.macGithubNote":"解压得到 .app · 国内较慢，不推荐",
    "winDl.macFoot":"未做 Apple 签名与公证：首次打开请右键（或 Control 点按）→「打开」→ 再点「打开」",
    "winDl.andTitle":"直接下载 Android 安装包（arm64 · .apk）","winDl.linTitle":"直接下载 Linux 版（x86_64 · .AppImage）",
    "winDl.giteeDl":"Gitee 直接下载","winDl.cnbDl":"CNB 直接下载","winDl.atomgitDl":"AtomGit 直接下载","winDl.githubDl":"GitHub 直接下载",
    "winDl.giteeDirect":"直链下载 · 国内推荐","winDl.cnbDirect":"直链下载 · 国内镜像","winDl.atomgitDirect":"直链下载 · 国内镜像","winDl.githubDirect":"直链下载 · 国内较慢，不推荐",
    "winDl.andFoot":"Android 8.0 及以上 · arm64 · 约 47 MB · 四个源是同一份文件","winDl.linFoot":"Ubuntu 22.04 及以上 · x86_64 · 约 88 MB · 四个源是同一份文件",
    "download.winget":"WinGet 安装","download.wingetNote":"清单审核中 · 合并后可用",
    "download.note":"更新检查与下载默认按 Gitee → CNB → AtomGit → GitHub 依次回退（中国大陆优先走 Gitee）。",
    "download.channels":"<a href='https://apps.microsoft.com/detail/9MZ3NMPZW0WB' target='_blank' rel='noopener'>微软商店</a>版由商店托管更新，上架版本可能比发布页稍晚；WinGet 清单正在 <a href='https://github.com/microsoft/winget-pkgs/pull/495843' target='_blank' rel='noopener'>winget-pkgs 审核</a>，合并后可用 winget install Neurotracee.PDFPrivacyMasker。",
    "download.macNote":"macOS 为未签名便携 zip：Apple Silicon（M 系列）选 arm64、Intel 选 x64；解压后把「PDF隐私打码工具.app」拖进「应用程序」，首次打开请右键（或 Control 点按）→「打开」→ 再点「打开」，之后正常双击即可；更新走程序内「检查更新」。",
    "download.ver":"发布页版本 v1.4.12.20｜Windows · Android · Linux · macOS 四平台同版本（微软商店版由商店推送，可能稍晚）",

    "foot.about":"关于这个项目","foot.links":"原项目地址","foot.license":"许可",
    "foot.credit1":"<b>指导作者：</b>项目创作时为初中生。需求、识别规则、验收测试全部由本人完成。",
    "foot.credit2":"<b>软件本体：</b>腾讯 WorkBuddy × DeepSeek V4.1 Flash，个别环节辅以 Hy4 Flash、GLM-5.3 Flash 等模型。",
    "foot.credit3":"<b>本页面：</b>豆包工作 × Qwen 4 Max 完成，少量细节由 DeepSeek V4.1 Flash 补充。",
    "foot.model.sum":"模型版本说明",
    "foot.model.detail":"<b>2026 年 12 月 14 日以前：</b>可较明确确认使用 DeepSeek V4.1 Flash 1017 版。<br><b>2026 年 12 月 15 日起：</b>随官方更新，已切换为 DeepSeek V4.1 Flash 1214 版。",
    "foot.lic2":"个人业余时间维护，代码全部公开，欢迎 fork 自行改进。",
    "foot.lic":"GNU AGPL-3.0-or-later。附加条款见仓库中的 ADDITIONAL-TERMS.md：二次开发或商用须保留作者署名与原项目地址，修改版须注明已修改。",
    "foot.bottom1":"本页是项目主页，下载与源码都在上面的仓库里。",
    "foot.bottom2":"本地离线处理 · 不收集任何数据",
    "toast":"已复制",
    "img.hero":"PDF 隐私打码工具主界面：Windows 工作区自动标出敏感信息，安卓端主界面与打码效果",
    "img.win":"Windows 工作区：左侧识别结果列表，右侧文档预览与马赛克，底部可按页导出",
    "img.android":"安卓端打开应用主界面、打码实际效果与按页导出三屏示意",
    "img.wipeBefore":"原始 PDF：姓名、手机号、身份证号、银行卡号清晰可见",
    "img.wipeAfter":"打码后的 PDF：号码与姓名被马赛克覆盖",
    "img.demoDoc":"打码前后完整对照：左侧原始文档，右侧打码结果",
    "img.wechat":"微信赞赏码：用微信扫一扫可自愿赞赏作者，金额随意，不影响任何功能",
    "deep.h2":"要更细的说明，看这几页",
    "deep.lead":"常见问题按安装、识别、保存、更新、许可的顺序排；识别规则页讲 12 类信息怎么认、姓名为什么只遮名留姓、扫描件为什么会漏，以及八条已知限制；另外三页单独回答打码后能否复制、会不会联网、身份证号怎么打。",
    "deep.limits":"识别规则与已知限制","deep.faq":"常见问题（21 条）","deep.tl":"打码后原文能否复制","deep.off":"会联网吗、能断网用吗","deep.id":"身份证号怎么打码",
    "sup.h2":"觉得有用，就给个项目点个 Star",
    "sup.lead":"Star 是开源项目最直接的曝光方式——关注的人越多，搜这个工具的人越容易看见它。两个平台是同一份代码，点哪个都算。",
    "sup.gh":"在 GitHub 点 Star","sup.gitee":"在 Gitee 点 Star",
    "sup.qr":"微信扫一扫<br>自愿赞赏",
    "sup.note":"如果你觉得这个工具帮着省了点事，在 GitHub 或 Gitee 点个 Star，就是让更多人找到它最简单的办法。上方的微信赞赏码完全自愿、金额随意，不会解锁或影响任何功能。",
    "compat.kicker":"COMPATIBILITY","compat.h2":"兼容性与系统要求",
    "compat.lead":"四个平台都是下载即用：Windows 是单文件 exe，安卓是 apk，Linux 是 AppImage，macOS 是便携 zip，都不需要先装运行环境。",
    "compat.cap":"体积为 v1.4.12.20 的实际大小，随版本略有增减。",
    "compat.th1":"平台","compat.th2":"系统要求","compat.th3":"安装包","compat.th4":"大小","compat.th5":"注意事项",
    "compat.portable":"免安装",
    "compat.win1":"Windows 10 及以上（64 位）；需有默认浏览器（界面在浏览器中打开）","compat.win2":"约 76 MB",
    "compat.win3":"首次启动要把内置环境解压到临时目录（约 200 MB），会慢十几秒，之后正常；若提示「Windows 已保护你的电脑」，点「更多信息 → 仍要运行」。",
    "compat.and1":"Android 8.0 及以上，arm64","compat.and2":"约 47 MB",
    "compat.and3":"未上架应用商店；部分品牌会提示「开发者身份未验证」或「信息将被第三方收集」，均为系统模板提示，不影响使用。",
    "compat.lin1":"x86_64，glibc 2.35 及以上（Ubuntu 22.04+、Debian 12+ 等）","compat.lin2":"约 88 MB",
    "compat.lin3":"下载后 <code>chmod +x</code> 直接运行，程序依赖已打包在内。若提示找不到 <code>libfuse.so.2</code>（Ubuntu 22.04 及以上常见），装一次 <code>libfuse2</code>，或加 <code>--appimage-extract-and-run</code> 参数启动。",
    "compat.mac1":"macOS 11 及以上；Apple Silicon（M 系列）与 Intel 对应芯片各下载一份","compat.mac2":"各约 75 MB",
    "compat.mac3":"未做 Apple 开发者签名与公证：解压后把「PDF隐私打码工具.app」拖进「应用程序」，首次打开请右键（或 Control 点按）→「打开」→ 再点「打开」，之后正常双击即可；更新走程序内「检查更新」，下载新 zip 并替换旧 .app。",
    "compat.note":"文字版 PDF 对硬件要求很低，几年前的老笔记本、老手机都能跑；只有扫描件会启用 OCR，CPU 推理，比文字版慢几倍，不需要显卡。",
    "bounds.kicker":"SCOPE","bounds.h2":"能做什么，不能做什么",
    "bounds.lead":"自动识别不是万能的：它会漏，也可能认错。写清楚边界，比承诺「一键搞定」更有用。",
    "bounds.okT":"能做的事","bounds.noT":"做不到的事",
    "bounds.ok1":"文字版 PDF：按坐标精确识别并打码，手机号、身份证号、银行卡号、邮箱、座机、地址、出生日期、性别年龄、姓名（默认保留姓氏，可勾选连姓氏一起遮）。",
    "bounds.ok2":"扫描件、拍照件、整页图片的 PDF：先用本机 PP-OCRv4 识别文字，再走同一套打码规则。",
    "bounds.ok3":"手动框选补打，逐条勾选或取消，打之前可以先看效果。",
    "bounds.ok4":"输出为新文件，原文件只读；命中处的文字层与文档元数据一并清除。",
    "bounds.ok5":"断网可用，全程不上传；唯一联网的是「检查更新」，只读一个公开版本号。",
    "bounds.no1":"加密 PDF：需要先用密码打开、解除加密后再处理。",
    "bounds.no2":"手写体、模糊、严重倾斜、字号过小的扫描内容，OCR 可能漏认——重要文件请逐页核对，漏的地方用框选补。",
    "bounds.no3":"打码不可还原：马赛克是像素覆盖且文字层已抹除，处理后无法恢复，请保留原件。",
    "bounds.no4":"安卓版输出图片型 PDF，打码后不能再搜索、复制文字（这是为彻底抹除文字层做的取舍）。",
    "bounds.no5":"识别规则以中文语境为主，纯外文材料的准确率没有专门验证过；也没有在线版、不做云端处理。",
    "fb.kicker":"FEEDBACK","fb.h2":"识别不准？一份真实样本比测试集更有用",
    "fb.lead":"自动识别一定有漏网的时候。你自己手头那份真实文档，比任何精心造的测试集、任何 AI 生成的样例都更有价值——它带着真实排版、真实印章、真实扫描噪声，正是规则最需要见过的情况。花一分钟告诉我们，下一版就可能少漏一类；你的一次反馈，帮的是所有拿到同类文件的人。",
    "fb.c1t":"只描述问题，也很有用",
    "fb.c1d":"不必附文件。一句话说清是哪类文档、哪里错了即可，比如「双栏排版下数字被漏打码」「印章盖住文字的扫描件没有识别到」。写清文档类型和出错现象，我们就能照着补。",
    "fb.c2t":"能附对比截图更好",
    "fb.c2d":"处理前 / 处理后的对比截图最直观。截图里的姓名、证件号、地址请先遮住——图片也一样，不能带真实信息。",
    "fb.c3t":"愿意的话，提交脱敏样例",
    "fb.c3d":"可只提交脱敏后的单页或局部页面，用马赛克或纯黑块遮住姓名、证件号、地址等信息。不要提交未脱敏原件，也不要上传整份文件——我们只要出问题的那一页。",
    "fb.rule":"所有反馈里都不要出现真实姓名，统一写「某先生 / 某女士」或用占位符。这一步不分平台：<b>GitHub Issues 与 Gitee Issues 都开着</b>，选「识别不准反馈」模板按三行提示填写即可，两边内容我都会看，不必重复提。",
    "fb.gh":"到 GitHub 反馈","fb.gitee":"到 Gitee 反馈",
    "fb.offline":"放心：这只是「反馈说明 + 跳转到开源平台的链接」，程序里没有表单、没有上传按钮、不会发送你的文件。识别与打码始终在本机完成，全程不上传的口径不变。",
    "faq.q7":"要不要联网？会上传我的 PDF 吗？",
    "faq.a7":"不需要联网，也不会上传。识别与打码全部在本机完成，程序没有上传接口，文件不会离开你的电脑。唯一的联网行为是启动时静默查一次新版本号，断网就直接跳过，打码功能完全不受影响。",
    "faq.q8":"低配电脑或旧手机能用吗？",
    "faq.a8":"文字版 PDF 处理很轻，几年前的笔记本、1 GB 内存级别的老机器都能跑。扫描件要额外做 OCR，CPU 推理，速度会慢几倍，但不需要独立显卡。安卓端建议 Android 8.0 以上、arm64 机型。",
    "faq.q9":"和「黑块遮盖」「加水印」有什么区别？",
    "faq.a9":"不少在线工具只是盖一层色块或加个水印，底下的文字层还在，复制粘贴或提取文本就能读到原内容。这里是把命中处的像素覆盖、文字层一并抹除，另存为新文件，属于不可还原的处理。",
    "faq.q11":"macOS 提示「无法验证开发者」或打不开？",
    "faq.a11":"macOS 版是未做 Apple 签名与公证的便携 zip，需要 macOS 11 及以上。解压后把「PDF隐私打码工具.app」拖进「应用程序」；首次打开请右键（或 Control 点按）→「打开」→ 再点「打开」，之后正常双击即可。Apple Silicon（M 系列）选 arm64，Intel 选 x64；更新走程序内「检查更新」，下载新 zip 替换旧 .app。",
    "faq.q10":"识别会漏吗？漏了怎么办？",
    "faq.a10":"会。任何自动识别都有漏报，扫描件因为要先做 OCR，漏报概率更高（模糊、倾斜、字小都可能导致）。处理完请翻一遍结果，漏掉的地方直接框选补打；程序也会标出哪几页用了 OCR，提醒你重点看。",
    "meta.title":"PDF 隐私打码工具 — 本地离线 PDF 自动打码，不上传",
    "meta.desc":"本地离线运行的 PDF 隐私信息打码工具，也常用作 PDF 自动打码、PDF 敏感信息打码与离线 PDF 打码。手机号、身份证号、银行卡号、姓名、地址自动识别，不可还原的马赛克覆盖并抹除文字层。Windows / Android / Linux / macOS 四平台，开源 AGPL-3.0。"
  },
  en: {
    "brand.name":"PDF Privacy Masker",
    "ai.note":"This page is AI-generated, for creative reference only; the actual product prevails.",
    "nav.detect":"Detection","nav.privacy":"Privacy","nav.platforms":"Screens","nav.effect":"Result","nav.faq":"FAQ","nav.repo":"Repositories","nav.download":"Download",
    "repo.choose":"Choose a repository","repo.gh":"GitHub repository","repo.gitee":"Gitee repository","repo.cnb":"CNB repository","repo.atomgit":"AtomGit repository",
    "hero.badge":"An offline PDF redaction tool: it detects phone numbers, ID numbers, bank cards, names and addresses, covers them with irreversible mosaic and erases the text layer.",
    "hero.h1":"PDF Privacy Masker: detect and redact sensitive data,<br><span class=\"grad\">nothing ever uploaded.</span>",
    "hero.lead":"Drop a PDF in. Phone numbers, ID numbers, bank cards, names and addresses are detected automatically, covered with <b>irreversible mosaic</b>, and the text layer underneath is erased. Everything runs on your own machine — the original file is never touched.",
    "hero.ctaGitee":"Download on Gitee","hero.ctaGiteeNote":"Faster in mainland China","hero.ctaGithub":"Download on GitHub",
    "hero.meta":"Windows · Android · Linux · macOS · portable · v1.4.12.20",
    "hero.before":"Original","hero.after":"Redacted","hero.wipeHint":"Drag the divider",
    "hero.note":"Real on-device captures: desktop, documents and phones are actual app screens. Phone shells, gradients and shadows are AI-assisted display composites.",
    "effect.kicker":"RESULT","effect.h2":"Before & after — drag to compare",
    "effect.lead":"Drag the divider on the left to compare the same page before and after; the right is a full side-by-side. Ordinary dates, amounts and plates without owner context stay — only sensitive data is erased.",
    "effect.note":"Sample uses a fictional drill document — no real personal data.",

    "feat.kicker":"FEATURES","feat.h2":"Main features at a glance",
    "feat.lead":"Three screens you use most: open the app, auto-redact, export selected pages. Captured on a real Android phone — only the phone shell and bezel framing them are AI-composited.",
    "feat.f1t":"Open and go","feat.f1d":"Pick a PDF to start — the original stays read-only and untouched. Scans and photos work too.",
    "feat.f2t":"Auto-redact, review each hit","feat.f2d":"Hits listed on the left, mosaic preview on the right. Uncheck anything to keep, or draw a box over what was missed.",
    "feat.f3t":"Page-by-page / custom page export","feat.f3d":"Pick pages in a two-column thumbnail grid; click order defines output order. Merge into one PDF, one PDF per page, or one image per page — only the pages you choose.",
    "feat.f1img":"Android home screen: choose a PDF file",
    "feat.f2img":"Work screen: sensitive items detected and masked",
    "feat.f3img":"Page-by-page export: pick the pages to export",
    "feat.note":"All three are real captures from an Android phone: everything inside the screen is the app actually running. Only the phone shell, rounded bezel and shadow around them are AI-composited display framing — not a photograph of real hardware. The page-export screen is the same on Windows, Linux and macOS, with identical rules and version numbers across all four platforms.",
    "steps.kicker":"HOW IT WORKS","steps.h2":"Three steps, open to output",
    "steps.s1t":"Drop it in","steps.s1d":"Drag in or double-click a PDF — processed fully offline. Scans and photos work too — no need to convert them to text first.",
    "steps.s2t":"Review","steps.s2d":"Uncheck anything you want to keep. Missed something? Draw a box over it.",
    "steps.s3t":"Export","steps.s3d":"Protect the new file: pick a folder and save a copy — the original stays read-only and same-name files get numbered. You can also export selected pages or custom page ranges.",
    "hero.ctaWin":"Windows download","hero.ctaWinNote":".exe / Store ▾",
    "hero.ctaAndroid":"Android download","hero.ctaAndroidNote":".apk · phone ▾",
    "hero.ctaLinux":"Linux download","hero.ctaLinuxNote":".AppImage · x86_64 ▾",
    "hero.ctaMac":"macOS download","hero.ctaMacNote":".zip · Apple Silicon / Intel ▾",
    "hero.ctaHint":"Not sure? Click \"Windows download\" for .exe (Gitee / CNB / AtomGit / GitHub) or Microsoft Store; .apk on a phone, .AppImage on Linux, .zip on macOS (Apple Silicon / Intel).",
    "why.kicker":"WHY","why.h2":"Why this exists",
    "why.p1":"While my father was dealing with a labour dispute, the court documents in his hands carried phone numbers, ID numbers and our home address. They had to be shown to other people, but uploading them felt wrong — online redaction sites take your file, and sending it to an AI assistant means the file leaves your computer first.",
    "why.p2":"So I built this, with offline as the first principle: detection and redaction run entirely on your own machine, with nothing uploaded. Only the masked copy goes out; the original stays with you.",
    "why.sign":"— neurotracee, developer",

    "ob.title":"<b>Fully offline</b> — your file never leaves your computer",
    "ob.desc":"Open, detect, redact and save all happen locally. Works with the internet unplugged — sensitive documents never need to be uploaded to an online site or an AI service.",
    "ob.t1":"No network · no upload","ob.t2":"Lightweight, no install","ob.t3":"Runs on low specs",
    "edge.kicker":"THREE STRENGTHS","edge.h2":"Offline first, light and undemanding",
    "edge.lead":"For people who care about privacy, need offline processing and don't want to fuss with setup: download and run, even on an ordinary PC.",
    "edge.t1":"Core feature",
    "edge.c1t":"Fully offline","edge.c1d":"Detection, redaction and file generation all run on your own machine — no network, no upload, no online service. Works with the internet unplugged. Ideal for contracts, court rulings, medical records and ID documents, or air-gapped settings such as corporate intranets and flights.",
    "edge.c2t":"Lightweight deployment","edge.c2d":"Single-file Windows exe, Linux AppImage, Android apk and macOS portable zip — download and run. No installation, no Python, no environment setup, no server. Handy for occasional use on someone else's PC or carrying on a USB stick.",
    "edge.c3t":"Runs on low specs","edge.c3d":"Local CPU is enough — no discrete GPU, no online AI model. Windows 10/11 64-bit, Ubuntu 22.04+, Android arm64 and macOS 11+ (Apple Silicon / Intel); older office machines, thin laptops without a GPU and phones all work.",
    "edge.note":"Note: \"lightweight\" refers to deployment and daily use — download and run, no environment setup. The installer bundles detection and local OCR together.",

    "lg.kicker":"LANGUAGE SUPPORT","lg.h2":"English works, but it is not good yet",
    "lg.lead":"Supporting English does not mean doing English well. Let us separate \"it switches\" from \"it works well\".",
    "lg.key_t":"The key point: supporting English is not the same as doing English well",
    "lg.key_d":"\"Supporting English\" means only that the interface, the app and this site switch to English and work normally. <b>Detection accuracy, detection results and feature completeness do not come with it</b> — all three are still behind Chinese.",
    "lg.yes_t":"Supported (language level)",
    "lg.yes1":"English UI, site and docs exist",
    "lg.yes2":"One-click switch in Settings, no restart",
    "lg.yes3":"The whole redaction flow works in English",
    "lg.no_t":"Not really supported (result level)",
    "lg.no1":"Detection accuracy on English documents is still low",
    "lg.no2":"English material is missed or misread, results are inconsistent",
    "lg.no3":"Some features are not on par with the Chinese build yet",
    "lg.s1t":"English UI and English docs","lg.s1d":"available · shipped",
    "lg.s2t":"English feature gaps closed","lg.s2d":"in development · expected by 2027/01/10",
    "lg.s3t":"English detection accuracy improved","lg.s3d":"planned · expected by March 2027",
    "lg.s4t":"Other languages (UI first, features later)","lg.s4d":"planning only, not decided · if started, 2027/06/03 – 2027/12/03",
    "lg.foot":"All dates above are estimates made on 2026/12/03. Other languages are at the planning stage only; whether we do it, and which ones, depends on how things stand at the time and on the author's own decision. If we do go ahead, within the next six months to a year we would support the higher-share languages among the world's top five by number of speakers, likely in the same shape as English — the app can switch to that language, which does not mean features and results are supported yet; those would be filled in step by step. No start date has been set.",

    "detect.kicker":"DETECTION","detect.h2":"12 categories, found for you",
    "detect.lead":"Every number is checksum-validated (ID check digit, bank-card Luhn). Anything uncertain is skipped — better to miss than to redact the body text.",
    "detect.n1":"Mobile numbers","detect.d1":"138**** and +86 forms",
    "detect.n2":"ID numbers","detect.d2":"18- and 15-digit, check digit verified",
    "detect.n3":"Bank cards","detect.d3":"16–19 digits, Luhn validated",
    "detect.n4":"Email","detect.d4":"Common formats, whole string covered",
    "detect.n5":"Landline","detect.d5":"Area code + number",
    "detect.n6":"Addresses","detect.d6":"Province/city/district, street, house and room number",
    "detect.n7":"Postcodes","detect.d7":"6 digits after a \"postcode\" label only",
    "detect.n8":"Date of birth","detect.d8":"Only in \"born / birthday\" context",
    "detect.n9":"Gender","detect.d9":"Gender: female; Li Si, male, born 1990…",
    "detect.n10":"Age","detect.d10":"Age: 30; 30 years old; 30th birthday",
    "detect.n11":"Plate numbers","detect.d11":"Only near \"vehicle / licence / owner\" context",
    "detect.n12":"Names","detect.d12":"Given name only by default: 张某某 → 张██; tick the box to mask the surname too",
    "detect.n13":"Outpatient numbers","detect.d13":"Outpatient / visit / registration IDs, any length",
    "detect.n14":"Admission numbers","detect.d14":"Admission / medical record numbers",
    "detect.n15":"Bed numbers","detect.d15":"Bed 12, 12-3 and A12 all match",
    "detect.negTitle":"What stays untouched","detect.neg1":"Ordinary dates","detect.neg2":"Amounts","detect.neg3":"Plates (no owner context)",
    "detect.neg4":"Tracking numbers","detect.neg5":"Employee IDs","detect.neg6":"Model numbers",
    "detect.ocrTitle":"Scans and photos work too",
    "detect.ocr":"Pages without a text layer are read by PP-OCRv4 shipped with the app, on the local CPU, then run through exactly the same rules — not a degraded fallback, and never online.",

    "manual.kicker":"BEYOND AUTO","manual.h2":"Beyond auto-detection",
    "manual.lead":"Detection isn't magic. That's why every result can be overridden — instead of all-or-nothing trust.",
    "manual.c1t":"Box it","manual.c1d":"Hold and drag a box; release and it's done. On Android a 2.8× loupe appears above your finger, box included.",
    "manual.c2t":"Double-click to undo","manual.c2d":"Double-click any box to cancel that one (it turns grey); double-click again to restore. Auto or hand-drawn alike.",
    "manual.c3t":"Review one by one","manual.c3d":"Each hit has a checkbox; clicking one jumps to its page and highlights it. Then export.",

    "privacy.kicker":"PRIVACY","privacy.h2":"Privacy by architecture",
    "privacy.lead":"You don't have to trust a sentence — just look at where it runs.",
    "privacy.i1t":"Binds to 127.0.0.1 only","privacy.i1d":"The UI opens on a random loopback port; nothing is exposed, and other devices on your LAN can't reach it.",
    "privacy.i2t":"Nothing is uploaded","privacy.i2d":"Redaction happens in local memory and temp dirs, cleaned on exit. The only network call is \"check for updates\", reading one public version number; offline it silently skips.",
    "privacy.i3t":"Output metadata wiped","privacy.i3d":"No tool name, no timestamp in the new PDF; the matched text layer is erased, not just painted over.",
    "privacy.i4t":"OCR runs locally too","privacy.i4d":"PP-OCRv4 (~15 MB) ships with the app and runs on CPU — no online service, no image upload.",
    "privacy.note":"The preferences file stores five items only — default save path, two checkboxes, UI language, update settings. No document content; delete it to reset. <a href=\"/pdf-privacy-masker/en/privacy.html\">Full privacy policy →</a>",

    "platforms.kicker":"SCREENS","platforms.h2":"What it looks like",
    "platforms.lead":"Same detection rules and version number on all four platforms. All screenshots are real app screens; status and gesture bars removed, frames and shadows composited.",
    "platforms.tagWin":"Recommended","platforms.tagAnd":"Mobile",
    "platforms.wd":"Hits listed on the left, mosaic preview on the right, page-by-page export at the bottom — uncheck anything you want to keep. Single-file exe, no install; the output stays searchable. Windows users can also install from the <a href='https://apps.microsoft.com/detail/9MZ3NMPZW0WB' target='_blank' rel='noopener'>Microsoft Store</a>.",
    "platforms.ad":"Home screen, actual masking result, and page-by-page export — all three screens at a glance. Output is image-based PDF, so the text layer cannot be recovered.",
    "platforms.linux":"Linux: single-file AppImage (Ubuntu 22.04+, x86_64), download it from the Linux button above; exactly the same detection rules as the other three platforms.",
    "platforms.mac":"macOS: portable zip (macOS 11+; separate Apple Silicon and Intel builds, ~75 MB each). Unzip and drag \"PDF隐私打码工具.app\" into Applications. It is not signed or notarized with an Apple Developer ID: on first launch, right-click (or Control-click) → Open → Open again; after that it launches with a normal double-click. Updates go through Check for updates in the app, which downloads a new zip and replaces the old .app.",

    "shots.c1":"Left: original. Right: redacted. Ordinary dates, amounts and plates without owner context stay as they are.",
    "shots.c2":"Save path, update source and language live in Settings — just check a box.",

    "oss.kicker":"OPEN SOURCE","oss.h2":"Open source, so checkable",
    "oss.lead":"All code public; both platforms point at the same commit. AGPL-3.0 isn't a slogan — the core library PyMuPDF is AGPL, so bundling it means the whole app must be open.",
    "oss.s1l":"additional terms keep author credit and URLs","oss.s2l":"end-to-end checks on every push",
    "oss.s3l":"repos: GitHub primary + Gitee mirror","oss.s4l":"outbound requests while processing",

    "faq.kicker":"FAQ","faq.h2":"Frequently asked",
    "faq.q1":"Windows says \"Windows protected your PC\"?",
    "faq.a1":"Click More info → Run anyway. There's no code-signing certificate; functionality is unaffected.",
    "faq.q2":"Are scans redacted accurately?",
    "faq.a2":"It depends on the capture. Text-layer PDFs give exact coordinates; scans rely on OCR, so blur, skew and small type can be missed. Pages that used OCR are marked — check important files and box anything left.",
    "faq.q3":"Encrypted PDFs?","faq.a3":"Remove the password first.",
    "faq.q4":"Can the output still be searched?",
    "faq.a4":"Yes on Windows, Linux and macOS — only the matched text layer is erased, so the rest stays searchable and copyable. On Android the output is page images, so no text search; a deliberate trade-off for erasing the text layer completely.",
    "faq.q5":"Commercial use or forks?",
    "faq.a5":"Allowed — no fee, no permission needed. But keep the author credit and the original project URLs inside the program, and state clearly that your build is modified.",
    "faq.q6":"Android shows a risk warning or \"data collected by third parties\"?",
    "faq.a6":"Since Nov 2026 some brand stores require developer real-name verification, which the underage author cannot complete yet. Tick \"I understand the risks\" → \"Install anyway\" — it is a reminder, not a block. The \"third-party collection\" line is a system template: this app contains no third-party SDK and collects nothing.",

    "download.kicker":"GET IT","download.h2":"Get it",
    "download.lead":"Windows exe, Android apk, Linux AppImage and macOS zip (arm64 / x64) are all on the release page, version in the file name. Gitee, CNB, AtomGit and GitHub serve the same package — pick any; on Windows you can also install from Microsoft Store or WinGet.",
    "download.gitee":"Gitee Releases","download.giteeNote":"Domestic first choice · same file as other mirrors",
    "download.cnb":"CNB Releases","download.cnbNote":"Domestic mirror · same file as Gitee",
    "download.atomgit":"AtomGit Releases","download.atomgitNote":"Domestic mirror · same file as Gitee",
    "download.github":"GitHub Releases","download.githubNote":"Overseas source · slow in China","download.src":"Source & Issues",
    "download.store":"Microsoft Store","download.storeNote":"Store-managed updates",
    "winDl.exeTitle":"Download .exe from the release page (no install)","winDl.storeTitle":"Or install from Microsoft Store","winDl.storeNote":"Updated by the Store · may lag behind releases",
    "winDl.macArmTitle":"Apple Silicon (M series) · arm64","winDl.macIntelTitle":"Intel chip · x64",
    "winDl.gitee":"Download on Gitee","winDl.cnb":"Download on CNB","winDl.atomgit":"Download on AtomGit","winDl.github":"Download on GitHub","winDl.macFileNote":"Unzips to a .app · ~75 MB","winDl.macGithubNote":"Unzips to a .app · slow in China",
    "winDl.macFoot":"Not signed or notarized by Apple: on first launch, right-click (or Control-click) → Open → Open",
    "winDl.andTitle":"Download the Android build directly (arm64 · .apk)","winDl.linTitle":"Download the Linux build directly (x86_64 · .AppImage)",
    "winDl.giteeDl":"Download from Gitee","winDl.cnbDl":"Download from CNB","winDl.atomgitDl":"Download from AtomGit","winDl.githubDl":"Download from GitHub",
    "winDl.giteeDirect":"Direct link · recommended in China","winDl.cnbDirect":"Direct link · China mirror","winDl.atomgitDirect":"Direct link · China mirror","winDl.githubDirect":"Direct link · slow in China",
    "winDl.andFoot":"Android 8.0+ · arm64 · ~47 MB · all four links serve the same file","winDl.linFoot":"Ubuntu 22.04+ · x86_64 · ~88 MB · all four links serve the same file",
    "download.winget":"Install via WinGet","download.wingetNote":"Manifest in review",
    "download.note":"Update checks and downloads try Gitee, then CNB, AtomGit and GitHub in order (Gitee first in mainland China).",
    "download.channels":"The <a href='https://apps.microsoft.com/detail/9MZ3NMPZW0WB' target='_blank' rel='noopener'>Microsoft Store</a> build is updated by the Store, so the listed version may lag behind the release page. The WinGet manifest is under review in <a href='https://github.com/microsoft/winget-pkgs/pull/495843' target='_blank' rel='noopener'>winget-pkgs</a>; once merged, install with winget install Neurotracee.PDFPrivacyMasker.",
    "download.macNote":"macOS ships as an unsigned portable zip: choose arm64 for Apple Silicon (M series) and x64 for Intel; unzip, drag \"PDF隐私打码工具.app\" into Applications, then right-click (or Control-click) → Open → Open on first launch. After that a normal double-click works; updates go through Check for updates in the app.",
    "download.ver":"Release page version v1.4.12.20 — same build for Windows, Android, Linux and macOS (the Store build may lag)",

    "foot.about":"About","foot.links":"Original project","foot.license":"License",
    "foot.credit1":"<b>Guiding author:</b> a middle-school student at the time of creation. Requirements, detection rules and acceptance tests were all their work.",
    "foot.credit2":"<b>Software:</b> Tencent WorkBuddy × DeepSeek V4.1 Flash, with Hy4 Flash, GLM-5.3 Flash and similar models used for a few steps.",
    "foot.credit3":"<b>This page:</b> made with Doubao Work × Qwen 4 Max, a few details added by DeepSeek V4.1 Flash.",
    "foot.model.sum":"Model version note",
    "foot.model.detail":"<b>Before 14 December 2026:</b> confirmed as DeepSeek V4.1 Flash build 1017.<br><b>From 15 December 2026:</b> switched to DeepSeek V4.1 Flash build 1214 following the official update.",
    "foot.lic2":"Maintained in personal spare time; all code public — fork it freely.",
    "foot.lic":"GNU AGPL-3.0-or-later. Additional terms in ADDITIONAL-TERMS.md: forks and commercial builds must keep the author credit and original URLs, and state that they are modified.",
    "foot.bottom1":"This page is the project home; downloads and source live in the repos above.",
    "foot.bottom2":"Local processing · nothing collected",
    "toast":"Copied",
    "img.hero":"PDF Privacy Masker main window: the Windows work screen flags sensitive items automatically; on Android the home screen and masked work area",
    "img.win":"Windows work screen: detected items listed on the left, document preview with mosaic on the right, page-by-page export at the bottom",
    "img.android":"Android: home screen, masked work area, and page-by-page export",
    "img.wipeBefore":"Original PDF: name, phone number, ID number and bank card fully readable",
    "img.wipeAfter":"Redacted PDF: numbers and names covered with mosaic",
    "img.demoDoc":"Full before and after comparison: original document on the left, redacted result on the right",
    "img.wechat":"WeChat tip code: scan in WeChat to leave an optional tip; the amount is up to you and no feature is affected",
    "deep.h2":"More detail on these pages",
    "deep.lead":"The FAQ runs through install, detection, saving, updating and licensing in that order. The detection-rules page explains how the 12 categories are recognised, why a name keeps its surname, why scans get missed, and lists the eight known limits. Three further pages answer whether the text can still be copied, whether anything is uploaded, and how ID numbers are redacted.",
    "deep.limits":"Detection rules and known limits","deep.faq":"FAQ, 21 questions",
    "deep.tl":"Can the text still be copied","deep.off":"Online or offline","deep.id":"How ID numbers are redacted",
    "sup.h2":"Found it useful? Give the project a star",
    "sup.lead":"Stars are the most direct way an open-source project gets seen — the more people follow it, the easier it is for anyone searching for this tool to find it. Both platforms host the same code, so either one counts.",
    "sup.gh":"Star on GitHub","sup.gitee":"Star on Gitee",
    "sup.qr":"Scan with WeChat<br>voluntary tip",
    "sup.note":"If this tool saved you some trouble, a star on GitHub or Gitee is the simplest way to help others find it. The WeChat code above is for optional tips only — it never unlocks or affects any feature.",
    "compat.kicker":"COMPATIBILITY","compat.h2":"Compatibility and requirements",
    "compat.lead":"All four platforms are download-and-run: a single-file exe for Windows, an apk for Android, an AppImage for Linux and a portable zip for macOS — no runtime to install first.",
    "compat.cap":"Sizes are actual v1.4.12.20 build sizes and vary slightly between releases.",
    "compat.th1":"Platform","compat.th2":"Requirement","compat.th3":"Package","compat.th4":"Size","compat.th5":"Notes",
    "compat.portable":"portable",
    "compat.win1":"Windows 10 or later (64-bit); a default browser is required (the UI opens in it)","compat.win2":"~76 MB",
    "compat.win3":"On first launch the bundled runtime is unpacked to a temp folder (~200 MB), so it takes a few extra seconds; afterwards startup is normal. If SmartScreen shows a warning, click \"More info → Run anyway\".",
    "compat.and1":"Android 8.0 or later, arm64","compat.and2":"~47 MB",
    "compat.and3":"Not distributed through app stores; some brands show \"developer identity not verified\" or \"information may be collected by third parties\" — both are system template warnings and do not affect use.",
    "compat.lin1":"x86_64 with glibc 2.35+ (Ubuntu 22.04+, Debian 12+, …)","compat.lin2":"~88 MB",
    "compat.lin3":"<code>chmod +x</code> and run; all runtime libraries are bundled. If it reports a missing <code>libfuse.so.2</code> (common on Ubuntu 22.04+), install <code>libfuse2</code> once, or launch with <code>--appimage-extract-and-run</code>.",
    "compat.mac1":"macOS 11 or later; one build each for Apple Silicon (M series) and Intel","compat.mac2":"~75 MB each",
    "compat.mac3":"Not signed or notarized with an Apple Developer ID: unzip, drag \"PDF隐私打码工具.app\" into Applications, then right-click (or Control-click) → Open → Open on first launch; after that a normal double-click works. Updates go through Check for updates in the app: download the new zip and replace the old .app.",
    "compat.note":"Text-based PDFs are light: an old laptop or phone from a few years ago is enough. Only scanned pages run OCR, which is CPU-only, needs no GPU, and takes a few times longer.",
    "bounds.kicker":"SCOPE","bounds.h2":"What it does, and what it does not",
    "bounds.lead":"Automatic detection is not omnipotent: it misses things and can misread. Stating the limits honestly is more useful than promising one-click magic.",
    "bounds.okT":"What it does","bounds.noT":"What it does not do",
    "bounds.ok1":"Text-based PDFs: coordinate-accurate detection and redaction for phone numbers, national ID numbers, bank cards, emails, landlines, addresses, dates of birth, gender/age and names (surname kept by default, with an option to mask it too).",
    "bounds.ok2":"Scanned, photographed or image-only PDFs: local PP-OCRv4 reads the text first, then the same redaction rules apply.",
    "bounds.ok3":"Manual box selection to cover anything missed, per-item checkboxes, preview before you commit.",
    "bounds.ok4":"Writes a new file and leaves the original untouched; the text layer under each hit and the document metadata are removed.",
    "bounds.ok5":"Works offline with nothing uploaded; the only network call is a silent update check that reads one public version number.",
    "bounds.no1":"Encrypted PDFs: remove the password first, then process.",
    "bounds.no2":"Handwriting, blurry or heavily skewed scans and very small type can defeat OCR — check important files page by page and box anything missed.",
    "bounds.no3":"Redaction is irreversible: pixels are overwritten and the text layer erased, so keep the original.",
    "bounds.no4":"The Android build outputs image-based PDFs, so redacted files can no longer be searched or copied (a deliberate trade-off for removing the text layer).",
    "bounds.no5":"Rules are tuned for Chinese-language material; accuracy on purely foreign documents has not been verified. There is no online version and no cloud processing.",
    "fb.kicker":"FEEDBACK","fb.h2":"Detection off? A real sample beats any test set",
    "fb.lead":"Automatic detection will always miss something. A real document from your own hands is more valuable than any carefully built test set or AI-generated sample — it carries real layouts, real stamps, real scan noise, exactly what the rules need to see. One minute telling us helps the next release miss one fewer case; your feedback helps everyone working with the same kind of file.",
    "fb.c1t":"Describing the problem is already useful",
    "fb.c1d":"No file needed. One line saying what kind of document it was and what went wrong is enough, e.g. \"numbers missed in a two-column layout\" or \"a scan with text under a stamp was not detected\". The document type and the symptom are what we need to fix it.",
    "fb.c2t":"A before / after screenshot helps more",
    "fb.c2d":"A before / after screenshot is the clearest. Please mask names, ID numbers and addresses in the screenshot first — images must not carry real personal information either.",
    "fb.c3t":"If you're willing, send a de-identified sample",
    "fb.c3d":"You can send just one de-identified page or an excerpt, with names, ID numbers and addresses covered by mosaic or a solid black block. Do not send unredacted originals or whole files — we only need the page with the problem.",
    "fb.rule":"Never use real names in feedback — write \"Mr. Somebody / Ms. Somebody\" or a placeholder. Same on both hosts: <b>GitHub Issues and Gitee Issues are both open</b>; pick the \"Detection feedback\" template and fill in the three lines. I read both, so there's no need to post twice.",
    "fb.gh":"Feedback on GitHub","fb.gitee":"Feedback on Gitee",
    "fb.offline":"Rest assured: this is only a feedback note plus links to the open-source hosts. There is no form, no upload button, and your files are never sent. Detection and redaction always run locally — the \"nothing uploaded\" promise is unchanged.",
    "faq.q7":"Does it need the internet? Will my PDF be uploaded?",
    "faq.a7":"No and no. Detection and redaction run entirely on your machine; there is no upload endpoint, so the file never leaves your computer. The only network activity is a silent update check at startup, and if you are offline it is skipped — redaction is unaffected.",
    "faq.q8":"Will it run on an old or low-end machine?",
    "faq.a8":"Text-based PDFs are light work — a laptop from a few years ago, even with 1 GB of RAM, is enough. Scanned pages additionally run OCR on the CPU, which is several times slower but needs no discrete GPU. On Android we suggest 8.0+ on an arm64 device.",
    "faq.q9":"How is this different from a black box or a watermark?",
    "faq.a9":"Many online tools only paint a block over the text or stamp a watermark, leaving the underlying text layer intact — copy, paste or text extraction still reveals it. Here the pixels are overwritten, the text layer is erased, and a new file is written: this is irreversible redaction.",
    "faq.q11":"macOS says the developer cannot be verified or the app will not open?",
    "faq.a11":"The macOS build is an unsigned, unnotarized portable zip and requires macOS 11 or later. Unzip it, drag \"PDF隐私打码工具.app\" into Applications, then right-click (or Control-click) → Open → Open the first time; after that a normal double-click works. Choose arm64 for Apple Silicon (M series) and x64 for Intel. Updates go through Check for updates in the app: download the new zip and replace the old .app.",
    "faq.q10":"Can detection miss something? What then?",
    "faq.a10":"Yes. No automatic detector is perfect, and scanned pages are more prone to misses (blur, skew, small type) because OCR comes first. Review the result list, box anything missed, and note that the app marks which pages used OCR so you know where to look closely.",
    "meta.title":"PDF Privacy Masker — offline PDF redaction, nothing uploaded",
    "meta.desc":"Redact PDFs offline: phone numbers, ID numbers, bank cards, emails, addresses and names detected, covered with irreversible mosaic, text layer erased. Windows, Android, Linux and macOS, open source AGPL-3.0."
  }
};

const IS_EN=document.documentElement.lang.toLowerCase().indexOf('en')===0;
let lang=IS_EN?'en':'zh';

function applyLang(l){
  lang=l;
  const dict=I18N[l];
  const langBtn=document.getElementById('langBtn');
  document.documentElement.lang = l==='zh'?'zh-CN':'en';
  document.querySelectorAll('[data-i18n]').forEach(el=>{
    const k=el.dataset.i18n, v=dict[k];
    if(v==null) return;
    el.innerHTML=v;
  });
  /* 图片说明也要跟着语言走：英文页的 alt 若是中文，等于给搜索引擎喂错语言 */
  document.querySelectorAll('[data-i18n-alt]').forEach(el=>{
    const v=dict[el.dataset.i18nAlt];
    if(v!=null) el.setAttribute('alt',v);
  });
  document.title=dict['meta.title'];
  const md=document.querySelector('meta[name="description"]');
  if(md) md.setAttribute('content',dict['meta.desc']);
  if(!langBtn) return;
  langBtn.textContent = l==='zh'?'EN':'中文';
  langBtn.setAttribute('aria-label', l==='zh'?'Switch to English':'切换到中文');
}
applyLang(lang);
/* 中文页在 /，英文页在 /en/，切换即换地址：一个 URL 只对应一种语言，canonical 才成立 */
{const b=document.getElementById('langBtn'); if(b) b.addEventListener('click',()=>{ location.href = IS_EN ? '../' : 'en/'; });}

/* ---- before/after slider ---- */
const wipe=document.getElementById('wipe');
const handle=document.getElementById('wipeHandle');
let dragging=false;
function setPos(clientX){
  const r=wipe.getBoundingClientRect();
  let p=(clientX-r.left)/r.width*100;
  p=Math.max(3,Math.min(97,p));
  wipe.style.setProperty('--pos',p+'%');
  handle.style.left=p+'%';
}
wipe.addEventListener('pointerdown',e=>{
  dragging=true;
  try{wipe.setPointerCapture(e.pointerId);}catch(_){}
  setPos(e.clientX);
});
wipe.addEventListener('pointermove',e=>{ if(dragging) setPos(e.clientX); });
wipe.addEventListener('pointerup',()=>{dragging=false;});
wipe.addEventListener('pointercancel',()=>{dragging=false;});
handle.addEventListener('keydown',e=>{
  const cur=parseFloat(wipe.style.getPropertyValue('--pos'))||52;
  if(e.key==='ArrowLeft'){ setPos(wipe.getBoundingClientRect().left+wipe.offsetWidth*Math.max(3,cur-4)/100); e.preventDefault(); }
  if(e.key==='ArrowRight'){ setPos(wipe.getBoundingClientRect().left+wipe.offsetWidth*Math.min(97,cur+4)/100); e.preventDefault(); }
});

/* ---- Windows download menu: close other open menus / outside click / Esc ---- */
document.querySelectorAll('details.win-dl, details.repo-menu').forEach(d=>{
  d.addEventListener('toggle',()=>{
    if(d.open) document.querySelectorAll('details.win-dl[open], details.repo-menu[open]').forEach(o=>{ if(o!==d) o.open=false; });
  });
});
document.addEventListener('click',e=>{
  document.querySelectorAll('details.win-dl[open], details.repo-menu[open]').forEach(d=>{ if(!d.contains(e.target)) d.open=false; });
});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape') document.querySelectorAll('details.win-dl[open], details.repo-menu[open]').forEach(d=>d.open=false);
});

/* ---- reveal on scroll ---- */
const rvs=[...document.querySelectorAll('.rv')];
if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
  const io=new IntersectionObserver(es=>{
    es.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  },{rootMargin:'0px 0px -8% 0px',threshold:.12});
  rvs.forEach(el=>io.observe(el));
}else{
  rvs.forEach(el=>el.classList.add('in'));
}
