# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-13 13:28）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.11.10` |
| 安卓 `appVersionName` | `1.4.11.10` |
| `version_info.txt` FileVersion | `1.4.11.10` |
| `version_info.txt` filevers | `(1,4,11,10)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.11.10`

## 最近 5 次提交

```
eb0c3a2  2026-12-13  dev: 统一替换账本原型通过（跨文档上下文一致 + 天干编号 + 幂等）
e5784b4  2026-12-13  dev: 占位符文字写入原型验证通过（内置 CJK 字体，导出可抽取）
191bd8e  2026-12-13  docs: 更新 1.4.12.0 施工图进度（三项功能端到端实测记录 + 18:00 接续顺序）
9e6686a  2026-12-13  fix: 设置载荷补上 whiteGlobal，设置面板可读到全局不打码词
6c63d02  2026-12-13  feat(android): 可选询问项（所有类别可设「先问我」，年龄/性别置顶）
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 81 个（Windows + Linux 同一套代码）
- Kotlin 文件 67 个（安卓原生实现）
- `docs/` 文档 11 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
