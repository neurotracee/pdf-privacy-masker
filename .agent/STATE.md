# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-20 13:07）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.15` |
| 安卓 `appVersionName` | `1.4.12.15` |
| `version_info.txt` FileVersion | `1.4.12.15` |
| `version_info.txt` filevers | `(1,4,12,15)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：干净
- 最新 tag：`v1.4.12.15`

## 最近 5 次提交

```
8e8b740  2026-12-20  release: 1.4.12.15 修英文 OCR 分词/姓名/测试卡/地址与安卓同步（Rev9+第四轮合并）
17aa916  2026-12-19  release: 1.4.12.13 安卓补齐医疗落款/对话称呼/票据降噪三项文字层规则
38d1e58  2026-12-19  chore: 刷新 1.4.12.12 事实快照
2ceed72  2026-12-19  fix(dev): Gitee Release 列表分页抓取，修超过 50 个 Release 后顺序校验误报最新版缺失
dd26ca4  2026-12-19  chore: 记录 1.4.12.12 交接与事实快照
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 86 个（Windows + Linux 同一套代码）
- Kotlin 文件 72 个（安卓原生实现）
- `docs/` 文档 22 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
