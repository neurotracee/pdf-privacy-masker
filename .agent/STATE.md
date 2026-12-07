# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-07 22:50）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.11.0` |
| 安卓 `appVersionName` | `1.4.11.0` |
| `version_info.txt` FileVersion | `1.4.11.0` |
| `version_info.txt` filevers | `(1,4,11,0)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：30 个未提交改动
- 最新 tag：`v1.4.10.8`

## 最近 5 次提交

```
38f2a86  2026-12-06  chore(release): 1.4.10.8 收尾——交接记录、CI 兜底守卫、发布脚本补 AppImage
0c3d96d  2026-12-06  chore(release): 1.4.10.8 修正 exe 数值版号，四处版本号对齐
f4a8436  2026-12-06  chore: 临时回填历史附件（完成后删除）
54ac481  2026-12-06  chore(privacy): 公开仓库示例数据全部中性化，官网主标题改为「留在本地」
68b3e8b  2026-12-06  chore(privacy): 对外文案脱敏，官网补 Linux 下载入口
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 76 个（Windows + Linux 同一套代码）
- Kotlin 文件 66 个（安卓原生实现）
- `docs/` 文档 6 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
