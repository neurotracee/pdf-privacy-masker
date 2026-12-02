# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-03 00:19）。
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

- 分支：`main`　工作区：9 个未提交改动
- 最新 tag：`v1.4.6`

## 最近 5 次提交

```
307a13a  2026-12-02  docs(readme): 首屏写清官网启用与两平台建仓日期
dfea938  2026-12-02  docs(readme): 官网链接置顶到中英文首屏
b02124c  2026-12-01  docs(readme): 中英各加一条 AutoSwipe Pages 站链接
3870359  2026-12-01  perf: 内联 base64 图片抽取为独立文件，index.html 1.43MB -> 134KB，改善爬虫抓取效率
87ecd3f  2026-11-30  fix(publish): 传新包之前先清理 Gitee 旧附件腾配额
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 68 个（Windows + Linux 同一套代码）
- Kotlin 文件 59 个（安卓原生实现）
- `docs/` 文档 6 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
