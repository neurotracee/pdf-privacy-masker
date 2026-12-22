# 23 · CNB 与 AtomGit 镜像仓库及发布接口

> 记录时间：2026-12-21；2026-12-21 晚实测补充：CNB 可用域名为 `cnb.cool`（用户提供的 `shturl.c` 当前 DNS 不解析，同一令牌在 `cnb.cool` 上推送与 API 均通过）。
> **代码同步规则（2026-12-21 起，用户明确）**：以后每次更新代码推送四个平台：**GitHub、Gitee、CNB、AtomGit**；安装包与模型包发布附件同步上传四平台 Release（Gitee 维持只保留最近三版附件，2026-12-22 由两版调整为三版）。
> 官网入口、README 置顶日期与 README 图片多平台规范见 `docs/24-官网入口与README多平台规范.md`。

## 仓库

| 平台 | 仓库 |
| --- | --- |
| GitHub | `neurotracee/pdf-privacy-masker`、`neurotracee/auto-swipe` |
| Gitee | `bio234/pdf-privacy-masker` |
| CNB | `neurotracee/pdf-privacy-masker`、`neurotracee/auto-swipe` |
| AtomGit | `neurotracee/pdf-privacy-masker`、`neurotracee/auto-swipe` |

## CNB（实际域名 cnb.cool；别名 shturl.c 不解析）

- 推送：`git push https://cnb:<令牌>@cnb.cool/neurotracee/<仓库名>.git <分支或 tag>`
- 令牌：`~/.cnb_token`；请求头 `Authorization: Bearer <令牌>`，并且 `Accept: application/json`（POST 另带 `Content-Type: application/json`）。
- 创建 Release：`POST https://api.cnb.cool/neurotracee/<仓库名>/-/releases`，JSON 字段 `tag_name`、`name`、`body`（可选 `target_commitish`、`prerelease`、`make_latest`）。
- 上传附件（预签名两步法）：先 `POST /{repo}/-/releases/{release_id}/asset-upload-url`（JSON：`asset_name`、`size`、`overwrite`、`ttl`）→ `PUT` 文件到返回的 `upload_url` → `POST` 返回的 `verify_url` 确认。
- 公开下载：`https://cnb.cool/neurotracee/<仓库名>/-/releases/download/<tag>/<文件名>`（302 到 asset CDN，匿名可用）。
- 更新检查清单（匿名）：`https://cnb.cool/neurotracee/<仓库名>/-/git/raw/main/update-manifest.json`。
- 删除 Release：`DELETE https://api.cnb.cool/neurotracee/<仓库名>/-/releases/{release_id}`（返回 204）。

## AtomGit（atomgit.com）

- 推送：`git push https://oauth2:<令牌>@atomgit.com/neurotracee/<仓库名>.git <分支或 tag>`
- 令牌：`~/.atomgit_token`；请求头 `PRIVATE-TOKEN: <令牌>`。
- 创建 Release：`POST https://api.atomgit.com/api/v5/repos/neurotracee/<仓库名>/releases`，JSON 字段 `tag_name`、`name`、`body`（可选 `target_commitish`、`prerelease`）。
- Release 响应没有数字 id；上传附件走签名两步法：先 `GET /releases/<tag>/upload_url?file_name=<文件名>` 取 `url` 与 `headers`（必须原样带回全部 `x-obs-*` 头），再 `PUT` 文件到 `url`；同名文件不支持覆盖（重传前先删）。
- 公开下载：`https://atomgit.com/neurotracee/<仓库名>/releases/download/<tag>/<文件名>`（302 到 file-cdn，匿名可用）。
- 更新检查清单（匿名）：raw 预览有白名单限制（仅 README/LICENSE 等），不使用 raw；改挂固定 tag `update-manifest` 的 Release 附件：
  `https://atomgit.com/neurotracee/<仓库名>/releases/download/update-manifest/update-manifest.json`。
  每次发版由 `dev/publish_mirrors.py` 删除旧 `update-manifest` tag（连带旧 Release），再以 main 重建并上传仓库根目录的 `update-manifest.json`。
- 删除 tag：`DELETE /api/v5/repos/neurotracee/<仓库名>/tags/<tag>`（会一并移除对应 Release）；删除接口偶尔连接重置，重试即可。
- **「最新版」判定与补传顺序（2026-12-22 实测）**：AtomGit 的 `/releases/latest` 取的是**最近一次被修改**的非预发布 Release（不是创建时间最晚的那个）。向旧版本补传附件会把 latest 顶到那个旧版本（实测补传 v1.4.12.8 后 latest 变成 v1.4.12.8）；因此历史补传或补缺完成后，必须 `PATCH /releases/<最新 tag>`（带原 `name`、`body`、`prerelease`、`target_commitish`）刷新一次最新版，再确认 `/releases/latest` 回到最新版。CNB 的 latest 由 `make_latest` 控制（`/-/releases/latest` 与列表 `is_latest` 字段），列表按创建时间倒序。

## 约定

- 推送与发版成功与否以接口返回 + 远端 SHA / Release 查询 / 匿名下载探活为准；不要把明文令牌写进提交、Issue、Release 正文或公开文档。
- 家目录令牌文件与 `dev/.local_remotes.md` 只存在本机；换机器时按需重新写入（不要走 Git）。
- 全文默认忽略测试/探针 Release；正式发版必须四平台附件齐全。
