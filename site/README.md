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
| `index.html` | 首页（总览、能力边界、下载） | 不能 |
| `limits.html` | 识别规则与已知限制 | 不能 |
| `faq.html` | 常见问题（16 条，带 FAQPage 结构化数据） | 不能 |
| `og-cover.png` | 1200×630 分享封面 | 不能 |
| `sitemap.xml` | 站点地图（三条 loc） | 不能 |
| `robots.txt` | 放行各搜索引擎与 AI 爬虫 + Sitemap 声明 | 不能 |
| `llms.txt` | 给 AI 的摘要 | 不能 |
| `BingSiteAuth.xml` | 必应站点验证文件 | **不能删**，删了验证会掉 |
| `69cc488252…txt` | IndexNow 校验文件（文件名即 key） | **不能删**，删了这个 key 就失效 |
| `seo.py` | 一处改、多页同步地址 | 不能 |
| `indexnow.py` | 内容更新后通知必应/Yandex | 不能 |
| `SITE-SEO.md` | SEO 方案与各引擎提交记录 | 建议保留 |

## 常用操作

```bash
# 改完站点后，确认三页的 canonical、sitemap、robots 指向同一地址
python site/seo.py --check

# 万一要换域名（或绑自有域名），一条命令把三页 + sitemap + robots 全改掉
python site/seo.py --base https://新地址/

# 内容有实质更新后，通知必应系重新抓取
python site/indexnow.py
```

`seo.py --check` 已经接进 `pages.yml`，地址不一致会直接让部署失败，不会把错站点发出去。

## 注意

- 页面里的站内导航用的是根相对路径（`/pdf-privacy-masker/xxx.html`），因为站点挂在
  仓库子路径下。**不要**改成 `/xxx.html`，那会指到 `neurotracee.github.io` 的根，不是本站。
- 正文里的下载链接指向 GitHub Releases 与 Gitee 发布页，与站点地址无关，迁移时未改动。
- 历史沿革：本站原在独立仓库 `neurotracee/pdf-site`，2026-11-30 并入本仓库。
