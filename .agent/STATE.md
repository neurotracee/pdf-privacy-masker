# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-14 14:36）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.2` |
| 安卓 `appVersionName` | `1.4.12.2` |
| `version_info.txt` FileVersion | `1.4.12.2` |
| `version_info.txt` filevers | `(1,4,12,2)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：干净
- 最新 tag：`v1.4.12.2`

## 最近 5 次提交

```
9ac1768  2026-12-14  fix: 逐条核实复核包（v1.4.12.1）并修掉三处识别问题（1.4.12.2）
8104c80  2026-12-13  docs: 发版流程与配额说明统一改为五渠道
6125cd1  2026-12-13  chore: 刷新交接状态快照到 1.4.12.1
1ebfdd2  2026-12-13  fix: 补齐五个渠道的统一替换范围询问 + WinGet 每版同步（1.4.12.1）
42c7125  2026-12-13  fix(site): 版本号同步改成「成对重写 + 三道门禁」，同类 404 不再可能
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 85 个（Windows + Linux 同一套代码）
- Kotlin 文件 70 个（安卓原生实现）
- `docs/` 文档 13 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
