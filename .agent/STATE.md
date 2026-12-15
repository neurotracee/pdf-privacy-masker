# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-15 22:02）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.3` |
| 安卓 `appVersionName` | `1.4.12.3` |
| `version_info.txt` FileVersion | `1.4.12.3` |
| `version_info.txt` filevers | `(1,4,12,3)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：4 个未提交改动
- 最新 tag：`v1.4.12.3`

## 最近 5 次提交

```
dff1884  2026-12-15  release: 1.4.12.3 版本号、CHANGELOG、站点与 WinGet 清单同步
48f9e6d  2026-12-15  fix: 逐条核实复核包 Rev2（v1.4.12.2）并修中文端识别问题
ccc08f5  2026-12-15  docs: 新增外部反馈ZIP包处理流程与收尾话术三句法
5325c14  2026-12-14  chore: 刷新交接状态快照到 1.4.12.2
9ac1768  2026-12-14  fix: 逐条核实复核包（v1.4.12.1）并修掉三处识别问题（1.4.12.2）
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
