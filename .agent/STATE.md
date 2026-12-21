# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-21 13:30）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.16` |
| 安卓 `appVersionName` | `1.4.12.16` |
| `version_info.txt` FileVersion | `1.4.12.16` |
| `version_info.txt` filevers | `(1,4,12,16)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：5 个未提交改动
- 最新 tag：`v1.4.12.16`

## 最近 5 次提交

```
6b4f4e9  2026-12-21  fix: 手写增强模型下载优先 Gitee 并失败自动重试一次
269153b  2026-12-21  feat: 1.4.12.16 手写体增强（实验）五端上线
050ede3  2026-12-21  chore(site): 触发 Pages 重新部署（同步主站 SEO 变更）
c282285  2026-12-21  chore(ci): 移除临时 SEO 补丁脚本
0bc729a  2026-12-21  chore(ci): 移除临时 SEO 补丁工作流
```

## CI

- `.github/workflows/apply-main-seo-patch.yml`
- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 87 个（Windows + Linux 同一套代码）
- Kotlin 文件 74 个（安卓原生实现）
- `docs/` 文档 23 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
