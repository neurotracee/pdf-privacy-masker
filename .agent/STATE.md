# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-03 16:31）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.10.3` |
| 安卓 `appVersionName` | `1.4.10.3` |
| `version_info.txt` FileVersion | `1.4.10.3` |
| `version_info.txt` filevers | `(1,4,10,3)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：4 个未提交改动
- 最新 tag：`v1.4.6`

## 最近 5 次提交

```
fc281d7  2026-12-03  docs(marketing): 强化离线/轻量/低配置三卖点，离线作为核心特色
5d2ae5d  2026-12-03  docs(agent): 交接记录补首页外链与 Bing 125KB 修复
1d4e827  2026-12-03  perf(site): 首页 CSS/JS 外链，HTML 从 158KB 降到 92KB
691edc8  2026-12-03  ci(mirror): Gitee 偶发连接重置时自动重试三次
b50c2fc  2026-12-03  docs(agent): 记录镜像推送并发踩坑，触发 mirror 重跑
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 72 个（Windows + Linux 同一套代码）
- Kotlin 文件 59 个（安卓原生实现）
- `docs/` 文档 6 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
