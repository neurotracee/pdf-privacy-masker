# 官网 SEO / GEO 方案（合法 · 零成本）

面向国内传统搜索引擎为主、AI 引用为辅。站点文件在本仓库的 `site/` 目录，改完推 main 由 `pages.yml` 自动发布。

> **2026-11-30 迁移记录**：官网原在独立仓库 `neurotracee/pdf-site`（地址 `…github.io/pdf-site/`），
> 现已并入本主仓库的 `site/` 目录，对外地址改为 <https://neurotracee.github.io/pdf-privacy-masker/>。
> 文中所有地址均已按新地址更新；旧地址由 pdf-site 仓库保留一个跳转页兜底。
> 因为地址变了，各站长平台的站点验证与 sitemap 提交需要重新做一遍（见第四、十三节）。

- 站点：<https://neurotracee.github.io/pdf-privacy-masker/>（中英首页各一，中英详情页 limits / faq 各一，
  中英长尾问答页 redact-text-layer / offline / id-card 各一，中英隐私政策页各一，共十四页）
  - 中英各占一个 URL：`/` 中文、`/en/` 英文，两页互相声明 hreflang，sitemap 用 `xhtml:link` 互标。
    英文正文由 `build_en.py` 生成为静态 HTML —— 之前靠 JS 换文字，英文内容对爬虫等于不存在。
- 目标引擎（按优先级）：百度 → 搜狗 → 360 → 头条搜索（头条/抖音站内，豆包背后的真人可见索引）
- 目标 AI（按优先级）：豆包 → DeepSeek → 文心一言 → 腾讯元宝 → 通义/夸克
- 顺带覆盖、不投入额外成本：Google、Bing、Claude、Perplexity

---

## 一、先说硬约束（决定了方案长什么样）

> **2026-11-28 实测更正**：在本机用各引擎的 User-Agent 直接请求 `https://neurotracee.github.io/pdf-privacy-masker/`，返回码依次是 Baiduspider 200、Sogou web spider 200、360Spider 200、Bytespider 200、DeepSeekBot 200。也就是说「GitHub Pages 屏蔽百度」是 2015–2022 年的旧状况，现在不成立——**百度可以直接抓主站，镜像从第一优先降为可选备份**。仍然成立的是头条搜索站长平台的 ICP 备案要求（平台规则，与抓取无关）。


| 约束 | 后果 | 方案里的应对 |
| --- | --- | --- |
| **GitHub Pages 曾被说成对百度蜘蛛返回 403**（旧资料，未复现） | 若真如此，主站再好在百度也看不到 | **2026-11-28 实测已不成立**：Baiduspider / Sogou / 360Spider / Bytespider / DeepSeekBot 拿到的都是 200，镜像不再是前置条件 |
| **Gitee Pages 已下线** | 原来的「国内白嫖 Pages」路子没了 | 改用 EdgeOne Pages / Cloudflare Pages / 备案域名 + 国内对象存储 |
| **头条站长平台自 2026-10 起要求 ICP 备案** | 无备案域名无法提交 sitemap | 头条/字节这条线**先靠内容与其他入口被动收录**，备案后再补提交 |
| 项目是个人业余维护、零预算 | 不能买外链、不能投广告、不能长期租服务器 | 静态托管免费额度 + 自有仓库；只做白帽 |

**结论**：这件事的瓶颈不是页面写得好不好，而是**百度蜘蛛能不能拿到页面**。所以第一优先级是镜像，第二才是页面本身。

---

## 二、镜像方案（三选一，按推荐顺序）

### 方案 A：腾讯云 EdgeOne Pages（推荐，零成本、国内可达性最好）

1. 用腾讯云账号登录 EdgeOne Pages 控制台；
2. 新建项目 → 关联 GitHub 仓库 `neurotracee/pdf-privacy-masker` → 框架选「无 / 静态」；
3. 构建命令留空，输出目录填 `/site`（站点文件都放在主仓库的 `site/` 目录下，仓库根目录不是纯静态站）；
4. 部署完成后会得到一个 `*.edgeone.app` 的默认域名，这个域名**不需要备案**，国内可直接访问；
5. 打开这个域名，确认页面、`robots.txt`、`sitemap.xml` 都能正常返回 200。

> 默认域名适合先跑起来；绑定自有域名走中国大陆加速时才需要备案。免费额度对三页站点绰绰有余，具体以控制台为准。

### 方案 B：Cloudflare Pages（零成本，作为备份）

关联同一个仓库即可部署，得到 `*.pages.dev`。国内可达性**不稳定**（部分省份会断），百度蜘蛛抓取成功率也不保证，所以只当备份，不当主入口。

### 方案 C：备案域名 + 国内对象存储静态托管（长期最优，非零成本）

买一个短域名（几十元/年）→ 完成 ICP 备案 → 用阿里云 OSS / 腾讯云 COS 的静态网站托管，或继续用 EdgeOne 绑域名。这是唯一能提交**头条站长平台**的路径，也是国内收录最稳的路径。等这个项目确定要长期做再上。

### 镜像上线后必须做的一件事

主站和镜像内容完全一样，如果各自声明自己是权威地址，等于让搜索引擎在两条同内容 URL 之间二选一。约定是**只保留一个 canonical**，用脚本统一改：

```bash
python seo.py --base https://你的镜像域名/   # 改 canonical / og:url / sitemap / robots
python seo.py --check                       # 确认三处一致
```

改完推送到 GitHub，EdgeOne / Cloudflare 会自动重新部署。**不要手动改 `index.html` 里的 canonical**，否则下次切域名一定会漏。

---

## 三、已经落地的产物（本仓库）

| 文件 | 作用 | 对应要求 |
| --- | --- | --- |
| `index.html` | 首页正文 + 全部元信息 | canonical / title / description / OG / JSON-LD / 内容改写 |
| `limits.html` | 识别规则与八条已知限制（独立 URL） | 长尾词：扫描件漏认、姓名只遮名留姓、为什么不可还原 |
| `faq.html` | 16 条问答（独立 URL，带 FAQPage 结构化数据） | 长尾词：已保护你的电脑、开发者身份未验证、要不要联网、存哪里 |
| `redact-text-layer.html` | 打码后原文能否复制：文字层删除原理 | 长尾词：打码后能不能复制、白块打码为什么不算打码、能否去马赛克还原 |
| `offline.html` | 会联网吗、会上传吗、能断网用吗 | 长尾词：PDF 打码要不要联网、文件会不会上传、断网能不能用 |
| `id-card.html` | 身份证号怎么打码、要遮哪几位 | 长尾词：身份证号打码、身份证复印件怎么脱敏、要不要遮住后四位 |
| `en/redact-text-layer.html`、`en/offline.html`、`en/id-card.html` | 三个长尾页的英文版 | 英文站不再出现中文按钮；与中文页 hreflang 双向互指 |
| `page_dates.py` | 每页最后实质变更日的唯一来源（内容指纹判定，十二页） | 让 sitemap `lastmod` 与各页 `dateModified` 同步，且**不为了显得新而改** |
| `sitemap.xml` | 标准 sitemaps.org 0.9 | 百度、360、搜狗、头条都能直接解析同一份，无需分别做格式 |
| `robots.txt` | 显式放行 9 个爬虫 + Sitemap 声明 | Baiduspider、Sogou web spider、360Spider、Bytespider、DeepSeekBot 等 |
| `og-cover.png` | 1200×630 分享封面 | OG / Twitter 卡片、AI 摘要配图 |
| `llms.txt` | 给 AI 的摘要（**低优先级**） | 标注了「优先级低于正文与结构化数据」，不作为主要手段 |
| `seo.py` | 一处改、三页同步 | 避免 canonical 漂移（`--check` 已接进部署流程） |

`index.html` 里的结构化数据是**两块**：

- `SoftwareApplication`：名称、简介、平台、版本、下载地址、免费、许可证、功能清单、仓库 `sameAs`；
- `FAQPage`：与页面上可见的 10 条问答**逐字对应**（不是另写一套），这样引擎摘录时不会与正文打架。

页面内容按「被检索到、被摘录、被引用」重写过，顺序是：

1. 一句话说清是什么（首屏 lead）；
2. 三步上手；
3. 能认出哪 9 类；
4. 打码前后对比；
5. 隐私为什么可信（架构级）；
6. **兼容性与系统要求表**（平台 / 系统版本 / 安装包 / 体积 / 注意事项）；
7. **能做什么、不能做什么**（能力边界，两栏对照）；
8. FAQ（问句作标题，含「要不要联网」「会上传吗」「低配能跑吗」「和涂黑有什么区别」「会漏吗」）；
9. 下载。

边界写得比能力还具体：加密 PDF 要先解密码、扫描件可能漏认、打码不可还原、安卓版输出图片型 PDF、外文材料准确率未验证——这些都是为了让 AI 摘要时**不会替我们吹牛**。

---

## 四、各引擎提交路径与验证方法

> 所有平台都先要**验证站点归属**，再谈提交。验证只有两种可靠方式：上传一个指定文件，或在 `<head>` 加一个 meta 标签。站点是静态的，两种都能做；下面的步骤都是「一次性的」，以后不用重复。

### 1. 百度搜索资源平台（ziyuan.baidu.com）— 优先级最高

- 验证：添加站点 → 选「文件验证」（下载 `baidu_verify_xxx.html` 放进仓库根目录）或「HTML 标签验证」（把 meta 贴进 `<head>`）。
- 提交：数据引入 → 链接提交 → **sitemap**，填 `https://镜像域名/sitemap.xml`；三个页面 URL 也可以顺手用「手动提交」各贴一次。
- 抓取诊断：数据监控 → 抓取诊断，输入首页 URL，看返回码与抓取时间。**这是判断「镜像到底能不能被百度拿到」的唯一硬指标**，403/超时就是镜像选错了。
- 验证收录：百度搜 `site:镜像域名`；或用「索引量」看曲线。
- 说明：普通收录不需要 API，也不需要付费；提交后通常几天到几周开始有反馈。

### 2. 搜狗站长平台（zhanzhang.sogou.com）

- 验证：同样支持文件 / HTML 标签。
- 提交：sitemap 提交 + **单条 URL 提交**（三页各贴一次即可）。
- 验证收录：搜狗搜 `site:镜像域名`。
- 备注：腾讯元宝的检索侧与搜狗体系相关，所以这一项对「元宝能不能引用」有间接作用。

### 3. 360 站长平台（zhanzhang.so.com）

- 验证 + sitemap 提交，流程与上面一致。
- 验证收录：360 搜索 `site:镜像域名`。

### 4. 头条搜索站长平台（zhanzhang.toutiao.com）

- **前置条件：ICP 备案域名**（2026-10 起强制）。默认域名、`*.edgeone.app` 这类都不行。
- 有备案域名后：验证 → sitemap 提交（Bytespider 遵循 sitemaps.org 协议，直接用同一份文件）。
- 没有备案时的替代：靠其他平台的外链自然被抓（GitHub 仓库主页、Gitee 仓库主页、README 里的官网链接），**不刷、不买**；等备案到位再补提交。

### 5. 顺带覆盖（零成本，几分钟）

- **Bing Webmaster Tools**：可直接导入 GitHub Pages 站点，验证简单，对 Copilot / Bing 侧引用有帮助。
- **Google Search Console**：URL 前缀验证即可，用不上也不影响。
- 两家都只需要提交同一个 sitemap。

### 6. AI 侧怎么自查

AI 的引用是非确定性的，不能靠单次问答下结论。做法是固定问题、多次观察：

| 问法 | 观察点 |
| --- | --- |
| 「有没有不用联网、不上传文件的 PDF 打码工具？」 | 是否出现项目名 / 官网域名 / 仓库地址 |
| 「PDF 离线打码 工具 推荐」 | 是否被列进候选，描述是否准确（有没有被说成在线工具） |
| 「PDF 打码后能恢复吗」 | 是否引用了页面里的「不可还原」表述 |

- 豆包：站内搜 + 直接问，看是否引用头条/抖音索引内容；
- DeepSeek：直接问，看是否给出来源链接（它更依赖可抓取网页）；
- 文心一言：与百度收录强相关，先看 `site:` 有没有收录；
- 元宝：与搜狗/公众号体系相关；
- 通义/夸克：看夸克搜索是否收录。

**验收口径**：不追求「被推荐」，先追求「被正确描述」。被说成「在线打码网站」是负面结果，比不被提到更糟。

---

## 五、节奏与预期（避免自我欺骗）

- 第 1 周：镜像上线 → canonical 切过去 → 百度/搜狗/360 验证 + 提交 sitemap；抓取诊断确认 200。
- 第 2–4 周：观察 `site:` 是否出现首页；看百度「抓取频次」与「索引量」。
- 第 1–3 个月：长尾词开始有展示（如「PDF 身份证号 打码 离线」「扫描件 PDF 打码 不上传」）。
- 长期：内容层面唯一还能持续做的，是**把「已知限制」写得更细**（哪些场景会漏、怎么补），这类页面最容易被 AI 摘要引用。

现实预期：一个三页、零外链、零预算的新站，百度通常要几周才收录，排名更慢。**收录是可控的，排名不完全可控**，不要为了排名做下面这些事。

---

## 六、明确禁止（黑帽清单）

- 不刷 star、不刷下载量、不刷访问量、不做点击器；
- 不堆关键词（标题、描述、正文都不堆，正文里每个词都是人话）；
- 不做隐藏文字、白底白字、`display:none` 塞词；
- 不买外链、不交换链接、不做站群、不做目录站群；
- 不做自动生成的大量垃圾页面（本站只有三页，也不打算为了收录拆成一堆薄页）；
- 不伪造 FAQ、不虚构用户评价、不写没有验证过的能力（比如「识别率 99%」这种数字我们没有，就不写）。

---

## 七、每次改站点后的自查清单

```bash
python seo.py --check             # 各页 canonical / sitemap / robots 一致
python build_en.py --check        # 英文首页是否与 index.html 的 en 字典同步
python build_en_pages.py --check  # 英文详情页是否同步、有无未译中文
python page_dates.py --check      # sitemap lastmod / 各页 dateModified / 记录值 三者一致
```

### 日期怎么维护（不要手填）

`sitemap.xml` 的 `lastmod` 与各页 JSON-LD 的 `dateModified` **都不手填**，由 `site/page_dates.py` 统一管：

```bash
python page_dates.py --update   # 内容改完后跑：重算每页内容指纹，变了才滚到今天
python page_dates.py --check    # CI 用：三处不一致就拦下部署
python page_dates.py --touch    # 打包前用：把文件 mtime 对齐到记录的日期
```

规则是**按内容指纹判定**，不是按构建时间：

- 指纹取整页 HTML，先扣掉 `dateModified`、`<lastmod>`、`?v=<哈希>` 三类本来就会变的字段；
- 指纹没变 → 日期保持原样，哪怕今天重新部署也不会动（避免「天天都像刚改过」）；
- 指纹变了（正文 / schema / 导航 / 文案有实质增删）→ 滚到当天，同时写 `sitemap.xml` 与该页 JSON-LD；
- 记录落在 `site/page-dates.json`，是唯一事实来源，其余两处由脚本写入。

关于 **HTTP `Last-Modified`**：站点托管在 GitHub Pages，响应头里的 `Last-Modified` 由 CDN 按部署时间给出，静态站点无法逐页控制。所以口径定为——**`--touch` 把产物 mtime 对齐到记录日期**，这样本地打包、其他静态托管看到的 `Last-Modified` 与 `lastmod` 同一天；GitHub Pages 上则以「部署当日」为准。不需要为了对齐它去改日期。

- [ ] `<title>` 与 `<meta name="description">` 是否仍然一句话说清「是什么 + 给谁 + 关键差异」；
- [ ] `FAQPage` 结构化数据是否与页面可见问答**逐条一致**（改了页面没改 JSON 会被判不一致）；
- [ ] 首页新增内容是否写进了 `I18N.zh` 与 `I18N.en` 两本词典，并跑过 `build_en.py` 重建英文首页；
- [ ] 详情页新增内容是否写进了 `site/en_texts.py` 并跑过 `build_en_pages.py`；
- [ ] 中文页里有没有漏网的英文句子（`data-i18n` 漏加、或文案直接塞了英文原句）；
- [ ] 英文详情页有没有漏译的中文（`build_en_pages.py --check` 会列出）；
- [ ] `robots.txt` 是否还在放行状态（不要为了「防抄袭」把爬虫挡在门外）；
- [ ] 内容有实质改动后是否跑过 `python page_dates.py --update`，且 `--check` 通过（`lastmod` / `dateModified` 不自洽会被 CI 拦下）；
- [ ] 部署后手动访问一次镜像域名的 `/robots.txt` 与 `/sitemap.xml`，确认返回 200 且不是 GitHub 的 404 页。

## 十一、收录现状与待办（2026-11-28 实测）

### 实测：三家都是 0

用 `site:neurotracee.github.io` 分别查三家，结果一致为「没有结果」：

| 引擎 | 查询方式 | 结果 |
| --- | --- | --- |
| 百度 | `m.baidu.com/s?word=site:neurotracee.github.io`（桌面版会弹安全验证，移动端可读到结果页） | 「抱歉，未找到相关结果」 |
| 搜狗 | `wap.sogou.com` 结果页 | 无结果条目 |
| 360 | `www.so.com/s?q=site:neurotracee.github.io` | 只有「相关搜索」空壳，无结果条目 |

结论：**站点尚未进入任何一家索引**。在收录之前，页面数量、结构化数据、关键词布局都不产生收益——它们只在「已经被收进去」之后才起作用。

### 顺序（必须按这个顺序，跳步是白干）

1. **站长平台验证站点**（三家各一次，需要你的账号）
2. **提交 sitemap**，并保持 robots.txt 里的 Sitemap 行指向它
3. **等抓取与收录**：通常几天到几周，没有任何加急的合法手段
4. 收录之后，才谈「一个词一个落点」这类页面级优化

### 需要你在后台做的三步（我这边只能到「留好 meta 占位」）

| 平台 | 入口 | 具体动作 | 我需要你给的 |
| --- | --- | --- | --- |
| 百度搜索资源平台 | ziyuan.baidu.com | 用户中心 → 站点管理 → 添加站点 `https://neurotracee.github.io/pdf-privacy-masker/` → 选「HTML 标签验证」 | `baidu-site-verification` 的 content 值（形如 `codeva-XXXX`） |
| 搜狗站长平台 | zhanzhang.sogou.com | 添加站点 → 验证方式选「HTML 标签」 | `sogou_site_verification` 的 content 值 |
| 360 站长平台 | zhanzhang.so.com | 添加站点 → 验证方式选「HTML 标签」 | `360-site-verification` 的 content 值 |

拿到三个串之后：我把三页 head 里那段注释占位改成真实 `<meta>`，推一次，你再回各自后台点「验证通过」，然后提交 sitemap 地址 `https://neurotracee.github.io/pdf-privacy-masker/sitemap.xml`（三家都吃同一份 sitemaps.org 0.9 文件，不用各做一份）。

**头条/抖音（字节系）**：`zhanzhang.toutiao.com` 自 2026-10 起要求站点有 ICP 备案，`neurotracee.github.io` 是境外托管域名，过不了这一关。这条线目前只能靠被动收录，没有提交入口。

### 现阶段页面体检结果（2026-11-28）

| 项目 | 首页 | limits.html | faq.html |
| --- | --- | --- | --- |
| title 长度 | 21 字 | 28 字 | 28 字（原 32 字，已压到 30 以内，避免在结果页被截断） |
| description | 103 字 | 106 字 | 108 字 |
| canonical | 有 | 有 | 有 |
| h1 数量 | 1 | 1 | 1 |
| OG / Twitter 卡 | 12 / 4 | 7 / 4 | 7 / 4 |
| 结构化数据 | SoftwareApplication + FAQPage(10) | Article + BreadcrumbList | FAQPage(12) + BreadcrumbList |
| 图片缺 alt | 0 | — | — |
| 内链 | 指向两页 | 底部「回到首页 / 下载」 | 底部「回到首页 / 下载」 |

## 十二、必应这条线：可访问，且不需要账号（2026-11-28 实测）

### 现状

- `cn.bing.com` 从国内网络可正常访问（`www.bing.com` 会连接重置，务必用 `cn.bing.com`）。
- `site:neurotracee.github.io` 在必应也是 0 条 —— 页面原文「没有与此相关的结果」。
- `www.bing.com/webmasters` 用 curl 能拿到 200（浏览器里先前那次连接重置像是偶发），
  也就是说控制台本身可能进得去，只是要一个微软账号。

### 已做的事：IndexNow（免账号、免备案、免 www）

IndexNow 是必应 / Yandex / Seznam 共用的一套「我改了，快来抓」的通知协议：

1. 在站点根目录放一个 `<32 位十六进制 key>.txt`，**文件内容就是 key 本身**；
2. POST 一个 JSON 到端点，声明 host、key、keyLocation 和要抓的 URL；
3. 返回 200 或 202 表示「已接受」，不代表「已收录」。

本次结果：

| 端点 | 返回 |
| --- | --- |
| `https://api.indexnow.org/indexnow` | 202 Accepted |
| `https://www.bing.com/indexnow` | 200 |

key 文件名：`69cc48825238462b8242efc3eafa4b5f.txt`（在仓库根目录，内容即该串）。
以后内容更新，跑一次 `python indexnow.py` 即可重新通知。

### 注意

- 百度、搜狗、360 **都不支持** IndexNow，各自必须登录后台提交，没有免账号路径。
- IndexNow 只能加速「必应系」的发现；它不影响百度。
- 必应的索引还会被 Copilot 的搜索引用，所以这条线对 AI 侧也有意义。

## 十三、必应：已验证 + 已提交网站地图（2026-11-28）

### 已经做完的

1. 在必应网站管理员工具里添加了站点 `https://neurotracee.github.io/pdf-privacy-masker/`（按路径级站点添加，
   不是整域，因为 `neurotracee.github.io` 的根目录不归这个仓库管）。
2. 用 **XML 文件验证**通过：把 `BingSiteAuth.xml` 放进了站点根目录，验证状态已变为通过，
   控制台左侧菜单可用。**这个文件不能删**，删了验证会掉。
3. 网站地图已提交：`https://neurotracee.github.io/pdf-privacy-masker/sitemap.xml`，返回
   「已成功提交以进行处理」，列表里一条，状态「正在处理」。

### 记录：GitHub 推送中断时怎么提交

2026-11-28 当天 `github.com:443` 从本机连不上（curl 21 秒后返回 000、`git push` 报
`Connection timed out` 或 `Authentication failed`），但 `api.github.com` 正常（200）。

绕过方式：用 Contents API 直接写文件——

```powershell
$tok = <内嵌在 origin URL 里的令牌>
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json" }
$body = @{ message = "提交说明"; content = <base64>; branch = "main" } | ConvertTo-Json
Invoke-RestMethod -Method Put `
  -Uri "https://api.github.com/repos/neurotracee/pdf-privacy-masker/contents/<文件名>" `
  -Headers $h -Body ([Text.Encoding]::UTF8.GetBytes($body)) -ContentType "application/json"
```

注意两点：`Authorization` 只要令牌本身，不要带 `用户名:`；更新已有文件要先 `GET` 拿 `sha` 再带上。

### 还没做的

- 必应的「URL 提交」入口在控制台里没找到独立页面（`/webmasters/urlsubmission` 会返回「未找到任何页面」）。
  实际上 IndexNow 已经把三条 URL 推过去了，作用重叠，可以不再走这个入口。
- 收录要在 1–3 天后用 `cn.bing.com/search?q=site:neurotracee.github.io` 复查；
  控制台的「搜索性能」也要等 48 小时才出数据。

### 别忘的坑

- 必应必须用 `cn.bing.com`；`www.bing.com` 在本网络会 `ERR_CONNECTION_RESET`。
- 但 `www.bing.com/webmasters` 的控制台本身能进，登录用的是本机已登录的微软账号。
