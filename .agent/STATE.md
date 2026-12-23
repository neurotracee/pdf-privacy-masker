# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-23 14:49）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.20` |
| 安卓 `appVersionName` | `1.4.12.20` |
| `version_info.txt` FileVersion | `1.4.12.20` |
| `version_info.txt` filevers | `(1,4,12,20)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：1 个未提交改动
- 最新 tag：`v1.4.12.20`

## 最近 5 次提交

```
ca517b5  2026-12-23  fix(config): APPDATA 优先于平台判断，修复 Linux CI 崩溃检测用例
524f468  2026-12-23  feat(macos): 适配 macOS（路径/打开/文件夹选择/自更新替换 .app）+ 便携包 spec 与构建工作流
8439b80  2026-12-23  docs(agent): 1.4.12.20 发版交接记录
c9f1ed7  2026-12-23  release: 1.4.12.20 更新清单补全 AppImage 附件
cd4a940  2026-12-23  release: 1.4.12.20 更新弹窗限高滚动/版本差异按实际列表/商店版延迟提示/跨行打码修复/关于窗镜像
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/macos-build.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 88 个（Windows + Linux 同一套代码）
- Kotlin 文件 76 个（安卓原生实现）
- `docs/` 文档 26 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
