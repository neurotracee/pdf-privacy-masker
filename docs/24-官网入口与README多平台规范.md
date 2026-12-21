# 24 · 官网入口与 README 多平台规范（CNB / AtomGit）

> 记录时间：2026-12-21（北京时间）。适用仓库：`neurotracee/pdf-privacy-masker`（GitHub / Gitee / CNB / AtomGit 四平台同步）。
> 相关：`docs/23-CNB与AtomGit镜像与发布.md`（仓库地址、推送与 Release 接口）。

## 1. 平台正式名称（已确认）

| 平台 | 正式名称（项目内统一叫法） | 域名 | 本项目仓库地址 |
| --- | --- | --- | --- |
| GitHub | GitHub | github.com | `https://github.com/neurotracee/pdf-privacy-masker` |
| Gitee | Gitee | gitee.com | `https://gitee.com/bio234/pdf-privacy-masker` |
| CNB | **CNB** | cnb.cool | `https://cnb.cool/neurotracee/pdf-privacy-masker` |
| AtomGit | **AtomGit** | atomgit.com | `https://atomgit.com/neurotracee/pdf-privacy-masker` |

- 新增两个平台统一写作 `CNB` 与 `AtomGit`（不写 `shturl.c`，该域名当前不解析；也不写成 GitCode）。
- 项目内导航/仓库入口文案（中英）：
  - 中文：`CNB 仓库` / `AtomGit 仓库`
  - 英文：`CNB repository` / `AtomGit repository`

## 2. 官网 HTML 入口配置（2026-12-21 更新）

修改文件：`site/index.html`、`site/assets/site.js`，并运行 `python site/build_en.py` 重新生成 `site/en/index.html`。

1. **顶部「去仓库」横向菜单**（`header.nav` → `details.repo-menu` → `.repo-menu-panel`，`repo-opt` 条目）按既有顺序追加：
   - GitHub：`https://github.com/neurotracee/pdf-privacy-masker`（`data-i18n="repo.gh"`）
   - Gitee：`https://gitee.com/bio234/pdf-privacy-masker`（`data-i18n="repo.gitee"`）
   - **CNB**：`https://cnb.cool/neurotracee/pdf-privacy-masker`（`data-i18n="repo.cnb"`，小字 `cnb.cool/neurotracee/pdf-privacy-masker`）
   - **AtomGit**：`https://atomgit.com/neurotracee/pdf-privacy-masker`（`data-i18n="repo.atomgit"`，小字 `atomgit.com/neurotracee/pdf-privacy-masker`）
   - 均沿用 `class="repo-opt" target="_blank" rel="noopener"` 与 `<svg> + <span><b><small></span>` 结构，样式复用现有 CSS，不新增样式。
2. **「关于这个项目」页脚区域**（`footer.foot` 的 `h5[data-i18n="foot.about"]` 区块下 `urlrow`）补充 CNB、AtomGit 两个 `urlbtn`，与 GitHub / Gitee 同样式、同 `target="_blank" rel="noopener"`，显示完整域名路径。
3. **结构化数据**：`site/index.html` 的 JSON-LD `sameAs` 数组同步加入 CNB、AtomGit 仓库地址。
4. **中英文同步**：`site/assets/site.js` 的 `I18N.zh` 与 `I18N.en` 同时增加 `repo.cnb` / `repo.atomgit`；英文页由 `site/build_en.py` 生成，不手改 `site/en/index.html`。

## 3. README 置顶仓库创建时间规则

- README 置顶（中文块与英文块）需要记录各仓库首次创建时间，与 GitHub / Gitee 条目格式一致，新增平台一并列出并带仓库链接。
- **日期规则**：按执行时的**北京时间**填写当前年、月、日，严格写成 `YYYY年M月D日`（不补零，如 `2026年12月21日`）；**只追加新仓库条目，不改动已有历史日期与无关内容**。
- 本次填写：CNB 仓库 `首次创建：2026年12月21日`；AtomGit 仓库 `首次创建：2026年12月21日`。英文块原有 `GitHub 2026/11/1 · Gitee 2026/11/6` 行保持不动，另起两行补 CNB / AtomGit（日期同样用 `2026年12月21日`）。

## 4. README 图片在 CNB / AtomGit 无法显示的根因与修复

**现象**：README 在 GitHub / Gitee 图片正常，在 CNB、AtomGit 上部分（乃至全部仓库内）图片裂图。

**根因**：
1. README 内仓库图片（`docs/img/...`）原先全部是**相对路径**，依赖各平台 Markdown 渲染器重写。
2. **CNB**：只重写 `<img src>` 与 Markdown 图片，**不重写 `<picture><source srcset>`**；因此 10 组深色模式 `<source>` 图保持 `docs/img/...` 相对路径而裂图（浅色 `<img>` 正常）。
3. **AtomGit**：不解析仓库内相对图片路径；且 `raw.atomgit.com` 对部分文件（如部分 `-dark.webp`）会 302 到 `cdn-img.gitcode.com/template/cannot_preview.svg` 占位图，不能稳定直接作为图片源。

**修复**：
- 把 README 中全部 25 个仓库内图片（28 处引用，含 `<source srcset>`、`<img src>`、Markdown 图片与点击放大链接）统一改为 **CNB raw 绝对地址**：
  `https://cnb.cool/neurotracee/pdf-privacy-masker/-/git/raw/main/docs/img/...`
- 该地址各平台渲染器都视为普通外部图片，不再依赖相对路径重写；CNB 会按需转码但保持 `image/*` 响应。
- 验证：25 个 URL 全部 `200` 且 `Content-Type: image/*`（测试覆盖 `Referer: https://atomgit.com/` 与 GitHub camo UA）；README 不再残留 `docs/img/` 相对引用。

## 5. 用户补充说明（原文照录）

> 「该有的时候要独立，要提交的，以后只能这样了。我说的是，如果必要的话，一定要这样哦」

落实理解：必要的信息/入口要按平台**独立成条**（菜单项、页脚链接、README 仓库行各自列明，不合并含糊），**该提交的就提交**到四平台仓库；以后遇到同类必要项照此办理。
