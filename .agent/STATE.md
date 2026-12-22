# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-22 15:31）。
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

- 分支：`main`　工作区：3 个未提交改动
- 最新 tag：`v1.4.12.19`

## 最近 5 次提交

```
7cae808  2026-12-22  docs(mirror): README 与历史说明同时指向 CNB 与 AtomGit 全量镜像
d40ca9c  2026-12-22  docs(agent): 记录 Gitee 三版策略与镜像备份进展
42b2ea1  2026-12-22  feat(mirror): Gitee 附件保留改为最近三版；历史说明与 README 引导 GitHub/CNB 镜像
9c891b8  2026-12-22  docs: 固化长期规则——Release 正文只写应用更新，不写官网/文档/CI 等仓库杂项
22a21ea  2026-12-22  feat(about): 关于窗补 CNB/AtomGit 镜像（折叠展示）；命令行 about 同步补两行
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
