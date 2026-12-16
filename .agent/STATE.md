# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-16 14:06）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.4` |
| 安卓 `appVersionName` | `1.4.12.4` |
| `version_info.txt` FileVersion | `1.4.12.4` |
| `version_info.txt` filevers | `(1,4,12,4)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.12.4`

## 最近 5 次提交

```
a8b7c1f  2026-12-16  release: 1.4.12.4 版本号、CHANGELOG、站点与 WinGet 清单同步
a43213b  2026-12-16  fix: 修正图片/扫描件遮罩错位、生僻繁体与黏连姓名等多处识别问题
744e9bc  2026-12-16  site: 优化首页标题断行与字号，避免把「敏感信息」拆开
7286fc4  2026-12-16  docs: Windows 下载改为展开式渠道面板（发布页 Gitee/GitHub + 微软商店），README 合并 Windows 安装方式
b332998  2026-12-15  docs: 官网下载区静态说明补齐微软商店/WinGet 可点击链接
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 86 个（Windows + Linux 同一套代码）
- Kotlin 文件 70 个（安卓原生实现）
- `docs/` 文档 14 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
