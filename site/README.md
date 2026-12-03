# site/ — 官网静态站

PDF 隐私打码工具的官方网站源文件。**这是站点的唯一源码位置**，改这里、推 main，就自动上线。

- 线上地址：<https://neurotracee.github.io/pdf-privacy-masker/>
- 发布方式：`.github/workflows/pages.yml`（推 main 且改动落在 `site/**` 时触发）
- 为什么用 Actions 而不是「Deploy from a branch」：后者的源目录只能是仓库根 `/` 或 `/docs`，
  而 `docs/` 已被中文使用说明占用，站点只能放 `site/`；用 Actions 指定子目录后，
  对外地址仍是 `…github.io/pdf-privacy-masker/`，目录名不会出现在 URL 里。

## 文件说明

| 文件 | 作用 | 能不能删 |
| --- | --- | --- |
| `index.html` | 首页（总览、能力边界、下载），中文版，地址 `/` | 不能 |
| `en/index.html` | 英文首页，地址 `/en/`。**由 `build_en.py` 生成，不要手改** | 不能 |
| `en/limits.html` / `en/faq.html` | 英文详情页。**由 `build_en_pages.py` 生成，不要手改** | 不能 |
| `en_texts.py` | 两篇英文详情页的译文（唯一文案来源） | 不能 |
| `build_en.py` / `build_en_pages.py` | 从中文源生成三张英文页 | 不能 |
| `assets/*-en.*` | 英文版界面截图与示例文档（英文页专用） | 不能 |
| `assets/og-cover-en.png` | 英文分享封面（`dev/make_og_cover.py` 生成） | 不能 |
| `limits.html` | 识别规则与已知限制 | 不能 |
| `faq.html` | 常见问题（16 条，带 FAQPage 结构化数据） | 不能 |
| `og-cover.png` | 1200×630 分享封面 | 不能 |
| `sitemap.xml` | 站点地图（六条 loc，含中英 hreflang 互标注） | 不能 |
| `robots.txt` | 放行各搜索引擎与 AI 爬虫 + Sitemap 声明 | 不能 |
| `llms.txt` | 给 AI 的摘要 | 不能 |
| `BingSiteAuth.xml` | 必应站点验证文件 | **不能删**，删了验证会掉 |
| `69cc488252…txt` | IndexNow 校验文件（文件名即 key） | **不能删**，删了这个 key 就失效 |
| `seo.py` | 一处改、多页同步地址 | 不能 |
| `indexnow.py` | 内容更新后通知必应/Yandex | 不能 |
| `SITE-SEO.md` | SEO 方案与各引擎提交记录 | 建议保留 |

## 常用操作

```bash
# 改了中文页文案后，重建英文页（英文正文写死在 HTML 里，爬虫才抓得到）
python site/build_en.py
python site/build_en_pages.py

# 改完站点后，确认各页的 canonical、sitemap、robots 指向同一地址
python site/seo.py --check

# 万一要换域名（或绑自有域名），一条命令把三页 + sitemap + robots 全改掉
python site/seo.py --base https://新地址/

# 内容有实质更新后，通知必应系重新抓取
python site/indexnow.py
```

`seo.py --check`、两个 `build_en*.py --check` 都已接进 `pages.yml`：地址不一致、改了中文页忘了
重建英文页、或新增内容忘了写译文（英文页会露出中文），都会直接让部署失败。

## 中英详情页

- `limits.html` / `faq.html` 的中文页是唯一结构来源；译文集中在 `en_texts.py`。
  中文页改了内容，跑 `python site/build_en_pages.py` 重新生成；漏译会在 `--check` 里报出来。
- 每页头部都有语言按钮：中文页去 `/en/limits.html`、`/en/faq.html`，英文页点「中文」回来。
- 两页的 JSON-LD（Article / FAQPage / BreadcrumbList）也由生成器按英文文案重建，
  不会出现「正文英文、结构化数据中文」的错位。

## 中英双语

- 一个 URL 一种语言：`/` 是中文，`/en/` 是英文，两页头部互相声明 `hreflang`，
  sitemap 里也用 `xhtml:link` 互标，避免被当成重复内容。
- 英文文案的唯一来源是 `index.html` 里 `I18N.en` 那份字典；`build_en.py` 把它填进页面骨架。
  **改文案只改字典，不要直接编辑 `en/index.html`**（会被覆盖）。
- 页头的语言按钮不再是原地换字，而是跳转另一个 URL —— 原地换字会让英文正文只活在
  JS 里，搜索引擎抓不到。
- 图片也是分语言的：界面截图、打码前后示例、分享封面都有 `-en` 版本，生成器自动替换
  `src` 与 `alt`。**新增带文字的截图时，中英各出一套**，否则英文页会露出中文界面。
  分享封面的版式在 `dev/make_og_cover.py` 里，改域名或文案重跑一次即可。

## 注意

- 页面里的站内导航用的是根相对路径（`/pdf-privacy-masker/xxx.html`），因为站点挂在
  仓库子路径下。**不要**改成 `/xxx.html`，那会指到 `neurotracee.github.io` 的根，不是本站。
- 正文里的下载链接指向 GitHub Releases 与 Gitee 发布页，与站点地址无关，迁移时未改动。
- 历史沿革：本站原在独立仓库 `neurotracee/pdf-site`，2026-11-30 并入本仓库。
