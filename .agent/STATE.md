# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-19 13:18）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.7` |
| 安卓 `appVersionName` | `1.4.12.7` |
| `version_info.txt` FileVersion | `1.4.12.7` |
| `version_info.txt` filevers | `(1,4,12,7)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：3 个未提交改动
- 最新 tag：`v1.4.12.7`

## 最近 5 次提交

```
e3bb3e1  2026-12-19  release: 1.4.12.7 修复误判与跨行姓名，新增企业名称识别替换与安卓交互/姓氏三级范围
e4a020a  2026-12-19  feat(site): 商店入口统一为官方徽章并融合按钮上浮交互
ecb5d1a  2026-12-19  fix(site): 修正商店徽章链接与下载区文案冲突，同步资源指纹
8667f6a  2026-12-18  feat(site): 下载区加入官方 Microsoft Store 静态徽章（中英双语，浅色版）
ef8b9c2  2026-12-18  fix(icon): 2048 母版出图 + MSIX 磁贴全部由母版缩放，修正商店图标发虚
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 86 个（Windows + Linux 同一套代码）
- Kotlin 文件 72 个（安卓原生实现）
- `docs/` 文档 17 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
