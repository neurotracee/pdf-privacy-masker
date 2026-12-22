# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-22 14:18）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.19` |
| 安卓 `appVersionName` | `1.4.12.19` |
| `version_info.txt` FileVersion | `1.4.12.19` |
| `version_info.txt` filevers | `(1,4,12,19)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.12.19`

## 最近 5 次提交

```
42b2ea1  2026-12-22  feat(mirror): Gitee 附件保留改为最近三版；历史说明与 README 引导 GitHub/CNB 镜像
9c891b8  2026-12-22  docs: 固化长期规则——Release 正文只写应用更新，不写官网/文档/CI 等仓库杂项
22a21ea  2026-12-22  feat(about): 关于窗补 CNB/AtomGit 镜像（折叠展示）；命令行 about 同步补两行
6006fb1  2026-12-22  docs: 国际版会话正式接手（AGENTS 第0节主对话换人；补下载文件夹最新ZIP简称口径）
4c7dac7  2026-12-22  fix(dev): Gitee Release 列表请求带令牌；补 1.4.12.19 发布交接记录
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 88 个（Windows + Linux 同一套代码）
- Kotlin 文件 76 个（安卓原生实现）
- `docs/` 文档 26 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
