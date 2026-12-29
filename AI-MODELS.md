# AI 模型使用与变更记录 / AI Model Usage & Change Log

> **统一对外口径**：本应用代码**全程由 AI 编写**，具体使用 **腾讯 WorkBuddy**，自 2026-12-29 起 **豆包工作任务（Doubao Work）** 也参与官网与相关文档维护（两者常用的是 **Kimi K3.2 Flash** 与 **DeepSeek V4.1 Flash 1214** 这两个模型）。
> README 与软件「关于」页不再逐一列出具体模型名称；开发过程中具体使用、新增与淘汰的模型统一记录在本文件。
>
> **软件运行与模型无关**：PDF 隐私打码工具本体是**本地离线规则识别 + 本机 PP-OCRv4 文字识别**，运行时**不联网、不调用任何在线大模型**。下表记录的模型仅用于**编写和维护本项目的代码、官网与文档**，不影响任何已发布版本的功能与行为。

---

## 一、当前主力模型（截至 2026-12-29）

| 模型 | 版本 / 规格 | 当前角色 | 说明 |
| --- | --- | --- | --- |
| **DeepSeek V4.1 Flash 1214** | 1214 版（2026-12-15 起随官方更新切换） | **主力模型（核心骨架）** | 承担大多数场景与功能维护升级的核心代码实现 |
| **Kimi K3.2 Flash** | 官方现行版本（不标注内部构建号） | **主力模型（2026-12-25 新增）** | 2026-12-25 起加入主力模型阵容，与 DeepSeek V4.1 Flash 1214 并列使用 |

- 具体工具：**腾讯 WorkBuddy**（AI 编程助手环境，应用代码主力）；**豆包工作任务（Doubao Work）**（2026-12-29 起参与官网与相关文档维护，任务中常用 **Kimi K3.2 Flash** 与 **DeepSeek V4.1 Flash 1214** 这两个模型）。
- 人的角色：指导作者负责需求把关、识别规则设计、验收测试与发布决策。

---

## 二、此前已淘汰 / 停用的模型与变更记录

以下模型曾参与本项目不同阶段的工作，后续已不再作为主力或常用模型使用（「淘汰/停用」仅指退出本项目后续代码编写流程，不代表该模型本身产品下架）：

| 模型（版本） | 历史使用阶段与用途 | 变更 / 淘汰原因与时间 |
| --- | --- | --- |
| **DeepSeek V4.1 Flash 1017 版** | 2026-12-14 及以前的主力核心模型版本 | **官方版本更替淘汰**：2026-12-15 随官方更新切换为 1214 版，1017 版不再使用 |
| **GLM 5.3 Flash** | 早期至 2026 年 12 月中下旬的偶用辅助模型（非主力骨架） | **退出常用辅助名单**：后续迭代中不再作为常用偶用模型使用（2026-12-25 整理确认停用） |
| **Hy4 Flash** | 早期偶用辅助 / 临时替补模型（高峰期积分消耗过快时曾临时换用完成部分修复） | **退出偶用与替补名单**：不再用于本项目后续修复与迭代（2026-12-25 整理确认停用） |
| **Qwen 4 Max** | 早期官网部分静态网页制作阶段使用（非应用代码主力模型） | **历史使用已停用**：后续未再用于本项目代码与网页主力迭代 |

> 历史依据：以上使用与变更事实可在本仓库 `CHANGELOG.md`（如 v1.4.7.2 的「关于开发模型」段明确记录了 DeepSeek 主力 + GLM 5.3 Flash / Hy4 Flash 偶用，以及高峰期临时换用 Hy4 Flash 的经过）与历史署名说明中查证。

---

## 三、变更日志（按时间顺序）

- **2026-11-16 ～ 2026-11-19（v1.4.7.2 ～ v1.4.9.0 期间）**：在「关于」页与随包文档中明确开发模型说明——以 DeepSeek-V4.1-Flash 为核心骨架主力，偶尔使用 GLM 5.3 Flash、Hy4 Flash；其中高峰期积分消耗过快时曾临时换用 Hy4 Flash 完成部分修复。
- **2026-12-14 及以前**：DeepSeek V4.1 Flash 可较明确确认使用 **1017 版**。
- **2026-12-15**：DeepSeek V4.1 Flash 随官方更新由 **1017 版切换为 1214 版**（1017 版淘汰）。
- **2026-12-25**：
  1. **主力模型新增 Kimi K3.2 Flash**，与 **DeepSeek V4.1 Flash 1214** 并列为当前两大主力模型；
  2. 确认 **DeepSeek V4.1 Flash 1017**、**GLM 5.3 Flash**、**Hy4 Flash** 及早期辅助的 **Qwen 4 Max / 豆包系列** 均已退出当时的使用名单（淘汰/停用；其中豆包工作任务后于 2026-12-29 重新加入，见下条）；
  3. **统一对外说法**：应用代码**全程由 AI 编写，具体使用腾讯 WorkBuddy**；README 与软件「关于」区域不再直接写明具体模型名称，统一提供本文件链接，读者点击后由跳转页根据其**所在地区/语言时区与四个平台的网络探测结果**，自动挑一个**连接较顺的平台**跳转查看本文件（**Gitee → CNB → AtomGit → GitHub**，国内优先；**GitHub → Gitee → CNB → AtomGit**，海外优先；探测结果仅供参考，其他平台可能只是不稳定）。
- **2026-12-29**：
  1. **豆包工作任务（Doubao Work）重新加入协作流程**，参与官网展示与文档维护（辅助协作，不替代腾讯 WorkBuddy 的代码主力地位）；
  2. 说明其常用的是 **Kimi K3.2 Flash** 与 **DeepSeek V4.1 Flash 1214** 这两个模型，因此当前主力模型名单不变；
  3. 模型记录跳转页不再写「当前网络不可达」「可访问」等绝对说法，统一改为「连接较顺」「可能不稳定」等不确定表述。

---

## English Version

### Unified public statement

**All code of this application is written by AI, using Tencent WorkBuddy; since 29 December 2026, Doubao Work has also helped maintain the official website and related docs (both commonly use Kimi K3.2 Flash and DeepSeek V4.1 Flash 1214).** The README and the in-app About panel intentionally do not list individual model names; the full model list and its history are maintained here.

The software itself runs **fully offline** (local rule-based detection + local on-device PP-OCRv4). It **never calls any cloud AI model at runtime**. The models below were used only to **write and maintain the source code, website and docs**.

### Current primary models (as of 2026-12-29)

- **DeepSeek V4.1 Flash 1214** — primary backbone model (on build 1214 since 15 December 2026).
- **Kimi K3.2 Flash** — primary model, **added on 25 December 2026** alongside DeepSeek V4.1 Flash 1214.

Tooling: **Tencent WorkBuddy** (main app-code environment); **Doubao Work** (joined on 29 December 2026 for website and docs maintenance; its tasks commonly use **Kimi K3.2 Flash** and **DeepSeek V4.1 Flash 1214**). The human lead author owns requirements, rule design, acceptance testing and release decisions.

### Retired / discontinued models and change history

| Model | Past role | Change / retirement note |
| --- | --- | --- |
| **DeepSeek V4.1 Flash 1017** | Main backbone build up to 14 Dec 2026 | Replaced by official build **1214** on **15 Dec 2026** (build 1017 retired) |
| **GLM 5.3 Flash** | Occasional auxiliary model (not the core backbone) | Removed from the regular auxiliary lineup (confirmed 25 Dec 2026) |
| **Hy4 Flash** | Occasional auxiliary / temporary fallback (used for some fixes during peak quota usage) | Removed from the fallback/auxiliary lineup (confirmed 25 Dec 2026) |
| **Qwen 4 Max** | Used in an early stage for parts of the static website (not a core code model) | No longer used for subsequent project iterations |

### Timeline

- **16–19 Nov 2026 (v1.4.7.2–v1.4.9.0 era)**: DeepSeek-V4.1-Flash documented as the core backbone, with occasional GLM 5.3 Flash / Hy4 Flash; Hy4 Flash temporarily covered some fixes during peak quota usage.
- **Up to 14 Dec 2026**: DeepSeek V4.1 Flash build **1017** in use.
- **15 Dec 2026**: Switched from build 1017 to **1214** following the official update.
- **25 Dec 2026**: **Kimi K3.2 Flash added as a co-primary model** alongside **DeepSeek V4.1 Flash 1214**; legacy auxiliary models retired from active use; public attribution unified to "All code written by AI using Tencent WorkBuddy" with model details kept in this file.
- **29 Dec 2026**: **Doubao Work rejoined the workflow** for website and documentation maintenance (auxiliary, not replacing Tencent WorkBuddy as the main code environment). Its common models are **Kimi K3.2 Flash** and **DeepSeek V4.1 Flash 1214**, so the primary model list is unchanged. The model-record redirect page now uses non-absolute wording ("faster/looks fine" and "may be unstable") instead of claiming a host is unreachable.
