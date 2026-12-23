# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-23 19:27）。
> 想要长期有效的信息写 `AGENTS.md`（总记忆）与 `.agent/memory/`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.20` |
| 安卓 `appVersionName` | `1.4.12.20` |
| `version_info.txt` FileVersion | `1.4.12.20` |
| `version_info.txt` filevers | `(1,4,12,20)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：7 个未提交改动
- 最新 tag：`v1.4.12.20`

## 最近 5 次提交

```
705795d  2026-12-23  docs: macOS 便携包纳入第六端（README 中英下载与打包说明、CHANGELOG、AGENTS、docs/05）+ Release 说明与校验文件补 macOS + 镜像脚本识别 .zip
b972b6a  2026-12-23  fix(ci): 用 plan 任务生成矩阵，替代 job 级 if（不能引用 matrix）
2136ad6  2026-12-23  ci(macos): 支持 only_arch 只重跑单个架构（arm64 排队超 15 分钟会被平台取消，需单独重试）
ca5f346  2026-12-23  ci(macos): 支持手动指定 release_tag，从分支构建也能直接挂到指定 Release
84446ae  2026-12-23  fix(ci): macOS x64 依赖降级 onnxruntime 1.23.2（1.24 起无 macOS x86_64 轮子）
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

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `AGENTS.md` 第 3 节索引 → 命中的 `.agent/memory/` 文件。
