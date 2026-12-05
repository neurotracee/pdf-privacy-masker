# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-05 14:44）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.10.5` |
| 安卓 `appVersionName` | `1.4.10.5` |
| `version_info.txt` FileVersion | `1.4.10.5` |
| `version_info.txt` filevers | `(1,4,10,5)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.10.5`

## 最近 5 次提交

```
dab077e  2026-12-05  fix(name): 姓名判据改为三层结构，两端同构（1.4.10.5）
a81da29  2026-12-05  docs(agent): 记录 1.4.10.4 规则修复与像素级脱敏
d7b46cf  2026-12-05  fix(rules): 修姓名误遮与漏遮，扫描件改按像素脱敏（1.4.10.4）
ddf3bce  2026-12-05  docs(agent): 记录 USB 安装 1.4.10.3 与历代安装包全量归档
1238ae3  2026-12-04  docs(agent): 交接记录补 Release 正文 README 收口
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 73 个（Windows + Linux 同一套代码）
- Kotlin 文件 59 个（安卓原生实现）
- `docs/` 文档 6 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
