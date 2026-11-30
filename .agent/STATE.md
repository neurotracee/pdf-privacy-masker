# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-11-30 18:55）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.10.2` |
| 安卓 `appVersionName` | `1.4.10.2` |
| `version_info.txt` FileVersion | `1.4.10.2` |
| `version_info.txt` filevers | `(1,4,10,2)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.10.0`

## 最近 5 次提交

```
f1c8b0c  2026-11-30  chore(site): 官网地址统一为 neurotracee.github.io/pdf-privacy-masker
e8d6ec4  2026-11-30  修复 Gitee 同步：tag 推送要带 --force
a75d2ed  2026-11-30  新增 Gitee 镜像自动同步工作流
73f4475  2026-11-30  官网并入主仓库：新增 site/ 与 Pages 自动部署，官方地址迁到 /pdf-privacy-masker/
b7a52c8  2026-11-29  chore(agent): 记录 v1.4.10.2 发版与两端升级验证
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 65 个（Windows + Linux 同一套代码）
- Kotlin 文件 59 个（安卓原生实现）
- `docs/` 文档 6 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
