# 版权归属与贡献规则 · Copyright & Contribution Terms

> 本文件是本项目**版权归属、外部贡献许可与未来商业双授权空间**的权威说明。
> 它与仓库中的 `LICENSE`（GNU AGPL-3.0-or-later）、`ADDITIONAL-TERMS.md`（第 7 条 (b) 项附加条款）、
> `NOTICE.md`（第三方组件）、`CONTRIBUTING.md` 与 `.github/PULL_REQUEST_TEMPLATE.md` 共同构成完整口径。
> 英文摘要见文末。

---

## 1. 版权归谁

- 本项目的全部原创内容——源代码、构建与测试脚本、测试用例、文档、界面文案、图标与配图、
  仓库配置——其著作权自创作完成之日起**由项目所有者单独享有**。
- 「项目所有者」指本仓库的所有者，即 GitHub `neurotracee` / Gitee `bio234`
  两个账号所代表的同一主体（下称「版权所有人」）。项目所有者以后补充法定姓名或主体信息，
  只是把同一主体写清楚，**不改变已经发生的版权归属，也不影响此前任何授权**。
- 项目创作时由初中生提出需求、设计识别规则并负责验收；相关署名按 `ADDITIONAL-TERMS.md`
  原样保留。该署名是**作者署名 / 致谢**，不是把版权分给署名者，也不是共同版权声明。
- 按本项目立场，AI 助手与模型（包括腾讯 WorkBuddy、DeepSeek 等）不列为版权人、不主张著作权；
  项目内容由版权所有人选择、编排并对外发布。
- 第三方组件的版权归各自权利人，见 `NOTICE.md`；本项目不主张其版权，也不把它们的许可算作自己的授权。

## 2. 默认许可，以及为双授权保留的空间

- 本项目的默认开源许可是 **GNU AGPL-3.0-or-later**，外加 `ADDITIONAL-TERMS.md` 的附加条款。
  任何人都可按该许可使用、修改、分发，无需事先申请。
- **版权所有人保留**就本项目的**原创部分**，以其他条款另行授权任何第三方的权利，
  包括但不限于商业许可、双授权（dual licensing）、单独许可与豁免。
  该权利不延伸到第三方组件：例如 PyMuPDF / MuPDF 仍受 Artifex 的 AGPL 或商业许可约束，
  闭源商用须另行向 Artifex 取得许可（见 `NOTICE.md`）。
  默认选择 AGPL-3.0 不构成对未来商业许可的承诺或限制。
- 接受任何外部贡献，都**不会**使贡献者取得：本项目整体或其衍生作品的共同版权、
  共同授权权、商业授权收益分配权，或对将来另行授权（含双授权）的否决权。
- 本节是版权所有人对自身权利的保留，**不增加下游被许可人在 AGPL-3.0 下的义务**，
  也不削弱 AGPL-3.0 第 0、2、5、6、13 条已授予的权利。

## 3. 外部 PR：只接受「不涉及版权转让的小补丁」

本项目**不要求签署 CLA，也不要求版权转让**。默认只接受不会产生共同版权的小补丁：

- 错别字、链接失效、文案与注释修订；
- 文档补充、翻译、测试用例与测试夹具；
- 配置 / 构建脚本的一两处小修正；
- 一两行即可完成的明显缺陷修复。

以下改动**不作为 PR 合并**（可以在自己的 fork 中自行发布；如需本项目吸收，先在 Issue 里讨论）：

- 新增或重写识别规则 / 核心算法；
- 架构、接口、数据格式的改动；
- 大段新代码、新模块、新依赖，或批量重构；
- 整体功能设计、产品方向调整；
- 任何足以被独立主张为合作作品或独立作品的贡献。

确有必要吸收的较大改动，由版权所有人单独在 PR 中确认授权范围；即便如此，
合并后的代码版权仍归项目所有者，贡献者按第 4 节授予许可。

## 4. 提交 PR 即视为授权（无需另签 CLA）

向本项目提交 Pull Request / 合并请求，并在 PR 模板中勾选版权确认，即视为贡献者作出以下声明与授权：

1. 我有权提交该贡献；若属于职务作品，我已取得相应授权。
2. 我保留该小补丁本身的著作权，但自愿授予版权所有人及其继受者一项**全球范围、永久、
   不可撤销、免版税、可转授权、可再许可**的许可——包括以商业或双授权条款再许可——
   以使用、复制、修改、合并、分发、公开演示该贡献，并将其作为本项目或其衍生作品的一部分。
3. 我不因该贡献成为本项目整体代码的共同版权人；不主张对商业授权的共同决定权、收益权或否决权。
4. 贡献内容不含第三方受版权保护的材料（除非在 PR 中写明来源与许可并获同意），
   不含真实姓名、证件号、手机号、住址、私人邮箱等个人信息；示例一律用占位符。
5. 该授权对本项目后续版本、改名、fork 与再授权持续有效；不因 PR 未被合并而否定已作出的声明。

**未在 PR 模板勾选上述确认的提交不合并**；仅在 Issue、聊天或邮件里贴出的代码片段、建议与思路，
不视为向本项目作出的贡献或授权，版权所有人不会据此吸收。确需吸收时，须先由贡献者在 PR 中按本节确认。

## 5. 版权声明的统一写法

- 第一方源码文件统一带 SPDX 标识与版权行：
  `SPDX-License-Identifier: AGPL-3.0-or-later` /
  `Copyright (C) 2026 PDF Privacy Masker Project Owner. See COPYRIGHT.md.`
- 程序「关于」窗口保留 `ADDITIONAL-TERMS.md` 规定的两句署名和原项目地址；
  那是署名要求，不是把版权分给署名者。
- 五端应用（Windows exe、商店 MSIX、Linux AppImage、安卓 APK、WinGet）内的版权声明、
  贡献说明与 Issue 链接，按 `docs/13-识别不准反馈-五端补齐待办.md` 清单在后续发版时统一补齐。
- 本轮**不修改任何程序代码、打包配置与版本号**，不重打包、不发版。

## 6. 生效与持续性

本文件自首次纳入仓库起适用。版权所有人此后补充法定姓名或主体信息，仅是对同一主体的明确，
不改变已经发生的版权归属，也不使此前作出的授权失效；本文件的效力不因时间推移或所有者身份信息更新而中断。

## 7. 一致性

`LICENSE`、`ADDITIONAL-TERMS.md`、`NOTICE.md`、`CONTRIBUTING.md`、
`.github/PULL_REQUEST_TEMPLATE.md`、`.github/ISSUE_TEMPLATE/config.yml` 与 `README.md`
与本文件保持一致。涉及许可条款以 `LICENSE` 与 `ADDITIONAL-TERMS.md` 为准；
涉及版权归属与贡献授权以本文件为准。

---

## English Summary

- **Ownership.** All original material in this project — source code, scripts, tests, docs, UI text,
  icons and artwork — is copyrighted **solely by the Project Owner**, the same entity behind the
  GitHub (`neurotracee`) and Gitee (`bio234`) accounts. The author credit required by `ADDITIONAL-TERMS.md` is an attribution, not a grant of co-ownership. AI tools are not copyright holders. Third-party components keep their own copyrights (`NOTICE.md`).
- **Default licence and dual licensing.** The default licence is AGPL-3.0-or-later plus the additional terms. The Project Owner expressly reserves the right to license the **original portions** of the project under other terms, including commercial and dual-licensing offers. This does not extend to third-party components: PyMuPDF/MuPDF, for example, still requires a separate commercial licence from Artifex for closed-source use (`NOTICE.md`). Contributors never obtain joint ownership, a share of commercial licensing, or a veto over future licensing. This reservation adds no obligations on downstream AGPL licensees.
- **External PRs.** No CLA and no copyright assignment are required. PRs that do not tick the confirmation are not merged; code snippets posted only in Issues, chat or email are not contributions and are not incorporated. Only small patches that cannot create joint ownership are accepted as PRs: typo/link/doc fixes, translations, tests and fixtures, one- or two-line obvious bug fixes, and minor build/config fixes. New detection rules, core algorithm rewrites, architecture/interface changes, large new modules, bulk refactors and dependency changes are not merged as PRs — fork them, or discuss in an Issue first.
- **Grant by submitting.** By ticking the copyright confirmation in the PR template, the contributor grants the Project Owner and its successors a worldwide, perpetual, irrevocable, royalty-free, sublicensable and re-licensable licence — including commercial re-licensing — to use and distribute the contribution as part of this project, and confirms they do not become a co-copyright owner of the project.
- **No change to the software.** This round changes repository-level notices, rules, templates and docs only. App-side notices are tracked in `docs/13-识别不准反馈-五端补齐待办.md` for a later release.

Canonical project URLs: <https://github.com/neurotracee/pdf-privacy-masker> · <https://gitee.com/bio234/pdf-privacy-masker>

---

*本文件为项目治理文件，不是对第三方权利的法律意见；如某条表述与适用法律冲突，以适用法律为准，其余条款继续有效。*
