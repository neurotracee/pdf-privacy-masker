# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-03 14:17）。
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

- 分支：`main`　工作区：4 个未提交改动
- 最新 tag：`v1.4.6`

## 最近 5 次提交

```
785f270  2026-12-03  feat(site): 中英各占一个 URL，英文页静态生成；清掉中文页里的英文残留
cca2c03  2026-12-03  feat(site): 首页底部新增 Star 引导与微信赞赏码（全静态、图片外链）
28c0e5a  2026-12-03  docs(dist): 更新 winget PR 与 scoop bucket 实际状态
b959808  2026-12-03  chore(dist): 新增 winget / scoop 清单与各平台上架材料
35f415c  2026-12-03  docs(release): 统一发布时间标注与双语补全规则
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 69 个（Windows + Linux 同一套代码）
- Kotlin 文件 59 个（安卓原生实现）
- `docs/` 文档 6 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
