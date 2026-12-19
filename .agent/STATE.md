# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-19 16:54）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.8` |
| 安卓 `appVersionName` | `1.4.12.8` |
| `version_info.txt` FileVersion | `1.4.12.8` |
| `version_info.txt` filevers | `(1,4,12,8)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：21 个未提交改动
- 最新 tag：`v1.4.12.7`

## 最近 5 次提交

```
73c82b2  2026-12-19  test: 补充 1.4.12.7 普通法律词误判回归用例
03f43e8  2026-12-19  chore: 记录 1.4.12.7 交接与事实快照
e3bb3e1  2026-12-19  release: 1.4.12.7 修复误判与跨行姓名，新增企业名称识别替换与安卓交互/姓氏三级范围
e4a020a  2026-12-19  feat(site): 商店入口统一为官方徽章并融合按钮上浮交互
ecb5d1a  2026-12-19  fix(site): 修正商店徽章链接与下载区文案冲突，同步资源指纹
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 86 个（Windows + Linux 同一套代码）
- Kotlin 文件 72 个（安卓原生实现）
- `docs/` 文档 18 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
