# STATE.md — 当前事实快照

> **自动生成，勿手改**：`python dev/agent_state.py`（2026-12-19 21:13）。
> 想要长期有效的信息写 `.agent/CONTEXT.md`，一次性的经过写 `.agent/HANDOVER.md`。

## 版本

| 位置 | 值 |
| --- | --- |
| `pdfmask.py` VERSION | `1.4.12.12` |
| 安卓 `appVersionName` | `1.4.12.12` |
| `version_info.txt` FileVersion | `1.4.12.12` |
| `version_info.txt` filevers | `(1,4,12,12)` |

**三处是否对齐**：✅ 一致

## 仓库

- 分支：`main`　工作区：干净
- 最新 tag：`v1.4.12.12`

## 最近 5 次提交

```
56ddc35  2026-12-19  release: 1.4.12.12 修第三轮遗留 OCR 项（底纹漂白/内嵌图/聊天截图/斜拍）与规则降噪，安卓补三项折行拆号
1907f18  2026-12-19  release: 1.4.12.10 修Rev8与第三轮规则项，桌面批量汇总可点击切换，版本号规则自1.4.12.10起
6a06f8a  2026-12-19  chore: 记录 1.4.12.9 交接与事实快照
b817635  2026-12-19  release: 1.4.12.9 安卓批量导入新增「本批 N 份」列表与逐份切换，点哪份切哪份并停在该份可逐份导出
a31520f  2026-12-19  release: 1.4.12.8 姓名框右边界只取姓名自身字符框，修占位姓名/到庭与跨行、就医编号、车牌、并列姓名
```

## CI

- `.github/workflows/ci.yml`
- `.github/workflows/linux-appimage.yml`
- `.github/workflows/mirror-gitee.yml`
- `.github/workflows/pages.yml`

## 规模

- Python 文件 86 个（Windows + Linux 同一套代码）
- Kotlin 文件 72 个（安卓原生实现）
- `docs/` 文档 21 篇

---

下一步该看什么：`.agent/HANDOVER.md` 最近 3 条 → `.agent/CONTEXT.md` → 命中文件。
