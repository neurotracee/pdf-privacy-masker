# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-11-30 19:27）。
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

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.10.3`

## 最近 5 次提交

```
9ac72c7  2026-11-30  site: 版本号与下载链接指向 1.4.10.3
a439502  2026-11-30  release: v1.4.10.3（官网地址统一 + 更新弹窗去噪）
e4e8e9e  2026-11-30  fix(update): 升级提示章节不再被当成更新条目
02c5946  2026-11-30  chore(agent): 记录官网地址统一与待办（程序内地址未出包）
f1c8b0c  2026-11-30  chore(site): 官网地址统一为 neurotracee.github.io/pdf-privacy-masker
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
