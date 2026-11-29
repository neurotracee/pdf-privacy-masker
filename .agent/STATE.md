# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-11-29 22:06）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.10.1` |
| 安卓 `appVersionName` | `1.4.10.1` |
| `version_info.txt` FileVersion | `1.4.10.1` |
| `version_info.txt` filevers | `(1,4,10,1)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.10.0`

## 最近 5 次提交

```
6491158  2026-11-29  fix(crash): 正常退出/被系统杀掉不再误报崩溃
74f97e0  2026-11-29  chore(agent): 记录日常排查（更新检查翻页）与状态快照
f96d31e  2026-11-29  fix(update): releases 列表要翻页，否则发满 20 版后查不到最新版
004b6f8  2026-11-28  chore(agent): 记录 llms.txt 与快照
40a924c  2026-11-28  docs(llms): 新增 llms.txt，给 AI 编程助手一份可直接引用的项目说明
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`

## 规模

- Python 文件 63 个（Windows + Linux 同一套代码）
- Kotlin 文件 59 个（安卓原生实现）
- `docs/` 文档 6 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
