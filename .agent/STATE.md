# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-17 15:23）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.6` |
| 安卓 `appVersionName` | `1.4.12.6` |
| `version_info.txt` FileVersion | `1.4.12.6` |
| `version_info.txt` filevers | `(1,4,12,6)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：2 个未提交改动
- 最新 tag：`v1.4.12.6`

## 最近 5 次提交

```
e62a29d  2026-12-17  release: 1.4.12.6 修复替换按钮无反馈、替换文字被压缩与普通词误判，补齐姓氏开关与五渠道
2e9441e  2026-12-17  chore: ZIP 归档改自动（发版当次归档，不再等确认）并记全量归档完成
819629b  2026-12-17  chore: 补记 1.4.12.5 本地常用端漏更与发版必做提醒
2b39d44  2026-12-17  chore: 记录 1.4.12.5 交接与事实快照
43aa6eb  2026-12-17  release: 1.4.12.5 新增四种打码效果、英文识别与更新说明图片，修复按月误遮并补版权与反馈说明
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 86 个（Windows + Linux 同一套代码）
- Kotlin 文件 72 个（安卓原生实现）
- `docs/` 文档 16 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
