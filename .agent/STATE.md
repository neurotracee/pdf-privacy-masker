# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-13 21:34）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.1` |
| 安卓 `appVersionName` | `1.4.12.1` |
| `version_info.txt` FileVersion | `1.4.12.1` |
| `version_info.txt` filevers | `(1,4,12,1)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：干净
- 最新 tag：`v1.4.12.1`

## 最近 5 次提交

```
1ebfdd2  2026-12-13  fix: 补齐五个渠道的统一替换范围询问 + WinGet 每版同步（1.4.12.1）
42c7125  2026-12-13  fix(site): 版本号同步改成「成对重写 + 三道门禁」，同类 404 不再可能
fd95b56  2026-12-13  fix(site): 官网下载按钮的文件名跟着版本走
a57ab9d  2026-12-13  docs: README 补上统一替换/占位符/批量导入/不打码词/按类型询问说明
0603add  2026-12-13  release: 1.4.12.0（统一替换/占位符/批量导入/不打码词/按类型询问/更新链路）
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 85 个（Windows + Linux 同一套代码）
- Kotlin 文件 70 个（安卓原生实现）
- `docs/` 文档 12 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
