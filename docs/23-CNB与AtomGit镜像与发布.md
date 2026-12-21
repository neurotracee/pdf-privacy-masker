# 23 · CNB 与 AtomGit 镜像仓库及发布接口

> 记录时间：2026-12-21。面向本仓库的镜像推送与 Release 发布；**明文令牌不入库**，只放本机。
> 完整明文（含带令牌的推送地址）在本机 `dev/.local_remotes.md`（已被 `.gitignore` 忽略）；
> 也可从家目录令牌文件读取：`~/.cnb_token`、`~/.atomgit_token`。

## 仓库

| 平台 | 仓库 |
| --- | --- |
| CNB | `neurotracee/pdf-privacy-masker`、`neurotracee/auto-swipe` |
| AtomGit | `neurotracee/pdf-privacy-masker`、`neurotracee/auto-swipe` |

## CNB（shturl.c）

- 推送：`git push https://cnb:<令牌>@shturl.c/neurotracee/<仓库名>.git <分支或 tag>`
- 令牌：`~/.cnb_token`（请求头 `Authorization: Bearer <令牌>`）
- 创建 Release：

```bash
curl -X POST "https://api.shturl.c/neurotracee/<仓库名>/-/releases" \
  -H "Authorization: Bearer $(cat ~/.cnb_token)" \
  -H "Content-Type: application/json" \
  -d '{"tag_name":"vX.Y.Z","name":"vX.Y.Z 版本说明","body":"<发布正文>"}'
```

## AtomGit（atomgit.com）

- 推送：`git push https://oauth2:<令牌>@atomgit.com/neurotracee/<仓库名>.git <分支或 tag>`
- 令牌：`~/.atomgit_token`（请求头 `PRIVATE-TOKEN: <令牌>`）
- 创建 Release：

```bash
curl -X POST "https://api.atomgit.com/api/v5/repos/neurotracee/<仓库名>/releases" \
  -H "PRIVATE-TOKEN: $(cat ~/.atomgit_token)" \
  -H "Content-Type: application/json" \
  -d '{"tag_name":"vX.Y.Z","name":"vX.Y.Z 版本说明","body":"<发布正文>"}'
```

## 约定

- 推送与发版成功与否以接口返回 + 远端 SHA / Release 查询为准；不要把明文令牌写进提交、Issue、Release 正文或公开文档。
- 家目录令牌文件与 `dev/.local_remotes.md` 只存在本机；换机器时按需重新写入这两个文件（不要走 Git）。
- 推送地址含令牌，命令行/日志里不要回显完整地址；`docs/07-推送与发版排障清单.md` 的主流程（GitHub / Gitee）仍适用，本文件只是额外镜像入口。
