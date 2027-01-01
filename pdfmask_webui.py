# -*- coding: utf-8 -*-
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 项目创作时为初中生
#
# This file is part of PDF 隐私打码工具 (PDF Privacy Masker) and is distributed
# under the GNU Affero General Public License v3.0 or later. See LICENSE.

"""首页 UI：一整页 HTML（含 CSS 与前端 JS），与后端逻辑分开维护。

这个字符串里出现的 __TOKEN__ / __VERSION__ / __URL__ / __URLGITEE__ /
__URLCNB__ / __URLATOMGIT__ / __SITE__ / __CREDIT__ / __URLSHORT__ / __URLSHORT_GITEE__ /
__SITE_SHORT__ / __THANKS__ 占位符，由 pdfmask.Handler 在返回页面时替换。
"""

HTML_UI = r"""<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>PDF 隐私打码工具</title>
<style>
:root{
  --bg:#f4f5f7; --panel:#fff; --ink:#15181d; --ink2:#5b6472; --ink3:#8b94a3;
  --line:#e4e7ec; --line2:#eef0f3; --accent:#2f6bff; --accent-d:#1f4fd8;
  --danger:#e5484d; --ok:#12a150; --radius:14px;
}
*{box-sizing:border-box}
[hidden]{display:none !important}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);
  font:14px/1.5 -apple-system,"Segoe UI","Microsoft YaHei",system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;overflow:hidden}
button{font-family:inherit}
.app{height:100%;display:flex;flex-direction:column}
header{height:66px;flex:0 0 66px;display:flex;align-items:center;justify-content:space-between;
  padding:0 22px;background:#fff;border-bottom:1px solid var(--line);position:relative;z-index:5}
.brand{display:flex;align-items:center;gap:12px}
.logo{width:34px;height:34px;border-radius:10px;background:linear-gradient(135deg,#2f6bff,#6a4cff);
  display:grid;place-items:center;color:#fff;box-shadow:0 4px 12px rgba(47,107,255,.28)}
.brand h1{font-size:15.5px;margin:0;line-height:1.3;letter-spacing:.2px}
.brand p{margin:2px 0 0;font-size:11.5px;color:var(--ink3);line-height:1.2}
.top-right{display:flex;align-items:center;gap:12px}
.quit{font-size:12px;color:var(--ink3);cursor:pointer;padding:5px 9px;border-radius:8px;border:1px solid transparent}
.quit:hover{background:#f5f6f8;color:var(--danger);border-color:var(--line)}
.about-link{font-size:12px;color:var(--ink3);cursor:pointer;padding:5px 9px;border-radius:8px;border:1px solid transparent}
.about-link:hover{background:#f5f6f8;color:var(--ink);border-color:var(--line)}
/* ---------- 关于 ---------- */
.about-mask{position:fixed;inset:0;background:rgba(20,24,32,.42);backdrop-filter:blur(2px);
  display:grid;place-items:center;z-index:400;padding:24px}
.about-box{width:min(520px,100%);max-height:88vh;overflow:auto;background:#fff;border-radius:16px;
  padding:26px 28px 22px;box-shadow:0 30px 70px -30px rgba(15,24,40,.5)}
.about-box h3{margin:0 0 3px;font-size:17px;letter-spacing:.2px}
.about-box .ver{font-family:ui-monospace,Consolas,monospace;font-size:11.5px;color:var(--ink3)}
.about-box dl{margin:16px 0 0;display:grid;grid-template-columns:88px 1fr;gap:9px 12px;font-size:12.5px}
.about-box dt{color:var(--ink3)}
.about-box dd{margin:0;color:var(--ink);word-break:break-word}
.lic-box{max-height:56vh;overflow:auto;white-space:pre-wrap;word-break:break-word;
  font:11px/1.65 ui-monospace,Consolas,monospace;background:#f7f8fa;border:1px solid var(--line);
  border-radius:10px;padding:12px 14px;color:#2b3340;margin:0}
.about-box details.about-model{margin-top:7px;font-size:11.5px;color:var(--ink3);line-height:1.7}
.about-box details.about-model summary{cursor:pointer;display:inline-block;color:var(--ink3);
  border-bottom:1px dashed var(--line);list-style:none;user-select:none}
.about-box details.about-model summary::-webkit-details-marker{display:none}
.about-box details.about-model summary::after{content:" ＋";font-size:10.5px;color:var(--ink3)}
.about-box details.about-model[open] summary::after{content:" －"}
.about-box details.about-model div{margin-top:5px;color:var(--ink3)}
.about-box details.about-model b{color:var(--ink2)}
.about-note{margin:16px 0 0;padding:12px 14px;background:#f7f9fc;border-left:2px solid var(--accent);
  font-size:12px;line-height:1.75;color:var(--ink2);border-radius:0 8px 8px 0}
.about-feedback{margin:12px 0 0;padding:12px 14px;background:#f7f9fc;border-left:2px solid var(--accent);
  font-size:11.5px;line-height:1.7;color:var(--ink3);border-radius:0 8px 8px 0}
.about-feedback b{color:var(--ink);font-size:12.5px;display:block;margin-bottom:4px}
.about-feedback p{margin:0}
.about-note b{color:var(--ink)}
.about-box dd.url{cursor:pointer;color:var(--accent);border-bottom:1px dashed rgba(47,107,255,.4);
  display:inline-block;max-width:100%}
.about-box dd.url:hover{color:#1a4fd6}
.about-box details.about-mirrors summary{cursor:pointer;display:inline-block;color:var(--accent);
  border-bottom:1px dashed rgba(47,107,255,.4);list-style:none;user-select:none}
.about-box details.about-mirrors summary::-webkit-details-marker{display:none}
.about-box details.about-mirrors summary::after{content:" ▾";font-size:10.5px;color:var(--ink3)}
.about-box details.about-mirrors[open] summary::after{content:" ▴"}
.about-box details.about-mirrors[open] summary{border-bottom-color:transparent}
.about-box details.about-mirrors .mirror-row{display:flex;gap:8px;margin-top:6px;font-size:12px;line-height:1.55}
.about-box details.about-mirrors .mirror-name{flex:none;min-width:52px;color:var(--ink3)}
.about-box details.about-mirrors .mirror-url{cursor:pointer;color:var(--accent);
  border-bottom:1px dashed rgba(47,107,255,.4);word-break:break-all}
.about-box details.about-mirrors .mirror-url:hover{color:#1a4fd6}
.about-thanks{margin:14px 0 0;padding:14px;border:1px solid var(--line);border-radius:12px}
.about-thanks b{display:block;font-size:12.5px;color:var(--ink);margin-bottom:6px}
.about-thanks p{margin:0 0 10px;font-size:11.5px;line-height:1.65;color:var(--ink3)}
.about-thanks img{display:block;width:236px;max-width:100%;height:auto;margin:0 auto;border-radius:8px}
.about-star{display:flex;align-items:center;gap:10px;margin:10px 0 14px;padding:10px 12px;
  background:#f7f9fc;border:1px solid var(--line2);border-radius:10px}
.about-star-txt{flex:1;font-size:11.5px;color:var(--ink3);line-height:1.6}
.about-star-txt b{display:block;color:var(--ink);font-size:12.5px;margin-bottom:2px}
.about-star .btn{flex:none;padding:6px 14px;font-size:12px}
.thanks-cap{margin-top:8px;font-size:10.5px;color:var(--ink3);text-align:center}
.thanks-save-row{display:flex;justify-content:center;margin-top:9px}
.thanks-save-row .btn{padding:5px 16px;font-size:11.5px}
.about-rule{margin:14px 0 0;padding:12px 14px 10px;background:#fff8f0;border:1px solid #f3dfc4;
  border-radius:10px;font-size:12px;line-height:1.7;color:#7a5320}
.about-rule b{color:#8a4f00;font-size:12.5px}
.about-rule ol{margin:7px 0 0;padding-left:18px}
.about-rule li{margin:3px 0}
.about-rule em{font-style:normal;color:#8a4f00;font-weight:600;word-break:break-all}
.about-rule .rule-foot{margin:8px 0 0;color:#96703c;font-size:11.5px}
.about-rule code{font-family:ui-monospace,Consolas,monospace;font-size:11px;
  background:#fdf3e5;padding:1px 4px;border-radius:4px}
.about-actions{margin-top:18px;display:flex;justify-content:flex-end;gap:8px}
.badge-local{display:flex;align-items:center;gap:7px;font-size:12px;color:#0f7b45;
  background:#e9f8f0;border:1px solid #c9eddb;padding:6px 12px;border-radius:99px}
.dot{width:6px;height:6px;border-radius:50%;background:#12a150;box-shadow:0 0 0 3px rgba(18,161,80,.15)}

main{flex:1;min-height:0;display:flex;overflow:hidden}
/* ---------- 上传态 ---------- */
.drop-view{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:30px}
.drop-card{width:min(620px,92%);background:#fff;border:2px dashed #d6dbe4;border-radius:22px;
  padding:48px 32px;text-align:center;transition:.18s;cursor:pointer}
.drop-card:hover,.drop-card.over{border-color:var(--accent);background:#f7faff;
  box-shadow:0 18px 40px -22px rgba(47,107,255,.45)}
.drop-card h2{font-size:19px;margin:16px 0 6px}
.drop-card p{color:var(--ink2);margin:0 0 20px;font-size:13px}
.ico{width:64px;height:64px;margin:0 auto;border-radius:18px;background:#eef3ff;display:grid;place-items:center}
.btn{display:inline-flex;align-items:center;gap:7px;padding:9px 16px;border-radius:10px;border:1px solid var(--line);
  background:#fff;color:var(--ink);font-size:13px;cursor:pointer;transition:.15s;white-space:nowrap}
.btn:hover{background:#f7f8fa;border-color:#d3d8e0}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff;box-shadow:0 6px 16px -6px rgba(47,107,255,.6)}
.btn.primary:hover{background:var(--accent-d)}
.btn.ghost{background:transparent}
.btn:disabled{opacity:.5;cursor:not-allowed}
.tips{display:flex;gap:26px;color:var(--ink3);font-size:12px;flex-wrap:wrap;justify-content:center}
.tips span{display:flex;align-items:center;gap:6px}
.credit{font-size:11.5px;color:#a2aab8;text-align:center;line-height:1.7;max-width:620px}
.credit span{display:block}
.credit .credit-url{color:#8b93a3;font-size:11px;margin-top:2px;cursor:pointer;
  word-break:break-all;transition:color .15s}
.credit .credit-url:hover{color:#2f6bff}
/* ---------- 工作态 ---------- */
.work-view{flex:1;min-height:0;display:flex}
.side{width:352px;flex:0 0 352px;background:#fff;border-right:1px solid var(--line);
  display:flex;flex-direction:column;min-height:0}
.file-card{padding:14px 16px;border-bottom:1px solid var(--line2);display:flex;gap:11px;align-items:flex-start}
.file-ico{width:36px;height:36px;border-radius:9px;background:#fff1f1;color:var(--danger);
  display:grid;place-items:center;font-size:10px;font-weight:700;flex:0 0 36px}
.file-meta{min-width:0;flex:1}
.file-name{font-size:13px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.file-sub{font-size:11.5px;color:var(--ink3);margin-top:2px}
.stats{padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;border-bottom:1px solid var(--line2)}
.chip{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;padding:3px 9px;border-radius:99px;
  background:#f4f6f9;color:#3d4655;border:1px solid var(--line)}
.chip b{font-weight:700}
.chip i{width:6px;height:6px;border-radius:50%;display:inline-block}
.list-head{display:flex;align-items:center;justify-content:space-between;padding:10px 16px 8px;
  font-size:12px;color:var(--ink2)}
.link{color:var(--accent);cursor:pointer;font-size:12px;background:none;border:0;padding:2px 4px}
.link:hover{text-decoration:underline}
.list{flex:1;overflow:auto;padding:0 8px 14px}
.grp{font-size:11px;color:var(--ink3);padding:10px 8px 4px;letter-spacing:.3px}
.row{display:flex;align-items:center;gap:9px;padding:8px 9px;border-radius:9px;cursor:pointer;
  border:1px solid transparent}
.row:hover{background:#f7f9fc}
.row.on{background:#f2f6ff;border-color:#dbe6ff}
.row input{accent-color:var(--accent);width:15px;height:15px;margin:0;cursor:pointer;flex:0 0 15px}
.badge{font-size:11px;padding:2px 7px;border-radius:6px;background:#f1f3f7;color:#4a5361;
  flex:0 0 auto;font-weight:500}
.mono{font-family:ui-monospace,Consolas,monospace;font-size:12px;color:#3d4655;
  flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sus{flex:0 0 auto;font-size:10px;padding:1px 6px;border-radius:5px;color:#a15c00;
  background:#fff3d6;border:1px solid #ffe0a3}
.pg{font-size:10.5px;color:var(--ink3);flex:0 0 auto}
.empty{padding:40px 18px;text-align:center;color:var(--ink3);font-size:12.5px}
/* ---------- 类别开关：每一类一个可点的小开关 ---------- */
.catbar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:0 16px 9px}
/* 待确认：类型被设为「要问我」时，先不勾选，等用户决定 */
.askbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 16px 8px;
  padding:8px 10px;border:1px solid #f0d9a8;background:#fffaf0;border-radius:9px;font-size:12px;color:#7a5a1e}
.askbar .ask-btns{display:flex;gap:5px;align-items:center;margin-left:auto}
.askbar .tb-btn{height:26px;padding:0 9px;font-size:11.5px}
.askchips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.askchip{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;padding:3px 9px;
  border-radius:99px;border:1px solid var(--line);background:#f4f6f9;color:#3d4655;cursor:pointer;user-select:none}
.askchip.on{background:#e8f1ff;border-color:#9cc4f7;color:#1f4e8c}
/* 不打码关键词：一行输入 + 一行词条，尽量不占地方 */
.white-bar{padding:0 16px 9px}
.white-head{display:flex;align-items:center;justify-content:space-between;
  font-size:11.5px;color:var(--muted);margin-bottom:5px}
.white-add{display:flex;gap:6px;align-items:center}
.white-add input{flex:1 1 auto;min-width:0;height:28px;padding:0 9px;font-size:12px;
  border:1px solid var(--line);border-radius:7px;background:#fff;color:var(--ink)}
.white-add select{height:28px;font-size:12px;border:1px solid var(--line);
  border-radius:7px;background:#fff;color:var(--ink);padding:0 4px}
.white-add .tb-btn{height:28px;padding:0 10px;font-size:12px}
.white-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.white-chip{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;padding:2px 4px 2px 9px;
  border-radius:99px;border:1px solid #e2e6ec;background:#f7f8fa;color:#47505f}
.white-chip button{border:0;background:none;color:#8a93a1;cursor:pointer;font-size:13px;line-height:1;padding:0 2px}
.white-chip button:hover{color:#d14343}
.white-empty{font-size:11.5px;color:var(--muted)}
/* 统一替换：模式三选一 + 自定义映射一行 */
.rep-bar{padding:0 16px 9px}
.rep-head{display:flex;align-items:center;gap:8px;font-size:11.5px;color:var(--muted);margin-bottom:5px}
.rep-modes{display:flex;gap:5px;margin-left:auto}
.rep-mode{font-size:11.5px;padding:3px 10px;border-radius:99px;border:1px solid var(--line);
  background:#f4f6f9;color:#3d4655;cursor:pointer;user-select:none}
.rep-mode.on{background:#e8f1ff;border-color:#9cc4f7;color:#1f4e8c}
.rep-add{display:flex;gap:6px;align-items:center}
.rep-add input{flex:1 1 auto;min-width:0;height:28px;padding:0 9px;font-size:12px;
  border:1px solid var(--line);border-radius:7px;background:#fff;color:var(--ink)}
.rep-add .tb-btn{height:28px;padding:0 10px;font-size:12px}
.rep-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.rep-chip{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;padding:2px 4px 2px 9px;
  border-radius:99px;border:1px solid #d8e6da;background:#f4faf5;color:#2f6b3d}
.rep-chip b{font-weight:600}
.rep-chip button{border:0;background:none;color:#8a93a1;cursor:pointer;font-size:13px;line-height:1;padding:0 2px}
.rep-chip button:hover{color:#d14343}
/* 首次替换询问：全部 / 仅本页 / 只这一个 */
.repask{padding:8px 10px;border:1px solid #cfe0f5;background:#f4f9ff;border-radius:9px;
  font-size:12px;color:#2b4d75;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.repask .ask-btns{display:flex;gap:5px;align-items:center;margin-left:auto}
.repask .tb-btn{height:26px;padding:0 9px;font-size:11.5px}
/* 批量导入汇总：一份一行，成功/失败一眼可见 */
.batch-box{margin:0 16px 10px;border:1px solid #dbe4ee;border-radius:10px;background:#fbfcfe;overflow:hidden}
.batch-head{display:flex;align-items:center;gap:8px;padding:8px 10px;font-size:12px;color:#3d4655;
  background:#f2f6fb;border-bottom:1px solid #e5ecf5}
.batch-head b{font-weight:600;color:#1f4e8c}
.batch-head .link{margin-left:auto;border:0;background:none;color:#4a6fa5;cursor:pointer;font-size:11.5px}
.batch-list{max-height:172px;overflow:auto}
.batch-row{display:flex;align-items:center;gap:8px;padding:5px 10px;font-size:11.5px;border-top:1px solid #f0f3f7}
.batch-row:first-child{border-top:0}
.batch-row .ok{color:#2f7d4f;font-weight:700}
.batch-row .bad{color:#c0392b;font-weight:700}
.batch-row .nm{flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#3d4655}
.batch-row .ct{color:#6b7482;white-space:nowrap}
.batch-row.clickable{cursor:pointer}
.batch-row.clickable:hover{background:#f3f7fc}
.batch-row.active{background:#e8f0fd;box-shadow:inset 3px 0 0 #2f6fd0}
.cat-chip{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;padding:3px 9px;
  border-radius:99px;border:1px solid var(--line);background:#f4f6f9;color:#3d4655;
  cursor:pointer;user-select:none;transition:border-color .15s,opacity .15s}
.cat-chip:hover{border-color:#c6d2e6}
.cat-chip.off{opacity:.5;text-decoration:line-through}
.cat-chip.part{opacity:.8}
.cat-chip i{width:7px;height:7px;border-radius:50%;display:inline-block;flex:0 0 7px}
.cat-chip b{font-weight:700}
.cat-scope{margin-left:auto;display:inline-flex;align-items:center;gap:2px;font-size:11.5px;
  color:var(--ink3);background:#f4f6f9;border:1px solid var(--line);border-radius:8px;padding:1px}
.cat-scope button{border:0;background:transparent;color:#5b6675;font-size:11.5px;
  padding:3px 7px;border-radius:6px;cursor:pointer}
.cat-scope button.on{background:#fff;color:var(--accent);box-shadow:0 1px 3px rgba(0,0,0,.08)}
/* ---------- 全屏查看 ---------- */
.canvas-wrap.fs{position:fixed;inset:0;z-index:60;background:#0f1420;padding:0;
  align-items:center;justify-content:center}
.canvas-wrap.fs img{max-width:100vw;max-height:100vh;width:auto;height:auto;
  box-shadow:none;border-radius:0;object-fit:contain}
.fs-exit{position:fixed;right:16px;top:16px;z-index:61;display:none;align-items:center;gap:6px;
  border:1px solid rgba(255,255,255,.28);background:rgba(20,26,38,.8);color:#fff;
  font-size:12.5px;padding:7px 12px;border-radius:9px;cursor:pointer;backdrop-filter:blur(6px)}
.canvas-wrap.fs + .fs-exit{display:inline-flex}
/* ---------- 重置按钮：实体描边 + 投影，文字把后果说清 ---------- */
.btn.solid{background:linear-gradient(#fff,#f1f4fa);border-color:#c7d0e0;color:#22303f;
  font-weight:600;box-shadow:0 2px 0 #dbe2ee,0 7px 16px -12px rgba(15,24,40,.55)}
.btn.solid:hover{background:linear-gradient(#fff,#e8eef8);border-color:#b9c6da}
.btn.solid:active{transform:translateY(1px);box-shadow:0 1px 0 #dbe2ee}
/* viewer */
.viewer{flex:1;min-width:0;display:flex;flex-direction:column;background:#eceef2;position:relative}
/* 翻页：左右边缘大按钮 + 右下角操作区上方的上一页/下一页 */
.page-side{position:absolute;top:50%;transform:translateY(-50%);z-index:8;width:46px;height:46px;
  border-radius:50%;border:1px solid var(--line);background:rgba(255,255,255,.93);color:#3d4655;
  display:grid;place-items:center;cursor:pointer;box-shadow:0 10px 26px -16px rgba(15,24,40,.65);
  transition:transform .18s,box-shadow .18s,background .18s}
.page-side:hover{background:#fff;box-shadow:0 14px 30px -18px rgba(15,24,40,.7);transform:translateY(-50%) scale(1.04)}
.page-side:active{transform:translateY(-50%) scale(.96)}
.page-side:disabled{opacity:.25;cursor:default;box-shadow:none;transform:translateY(-50%)}
.page-side svg{width:20px;height:20px}
.page-side.left{left:14px}
.page-side.right{right:14px}
.page-float{position:absolute;right:18px;bottom:14px;z-index:9;display:flex;align-items:center;gap:2px;
  padding:4px;background:rgba(255,255,255,.95);border:1px solid var(--line);border-radius:12px;
  box-shadow:0 12px 28px -18px rgba(15,24,40,.6);backdrop-filter:blur(8px)}
.page-float button{border:0;background:transparent;color:#3d4655;font-size:11.5px;font-weight:600;
  padding:6px 9px;border-radius:8px;cursor:pointer}
.page-float button:hover{background:#f4f6f9}
.page-float button:disabled{opacity:.32;cursor:default;background:transparent}
.page-float .pgnum{font-size:11.5px;color:var(--ink2);min-width:46px;text-align:center}
.toolbar{height:48px;flex:0 0 48px;background:#fff;border-bottom:1px solid var(--line);
  display:flex;align-items:center;gap:8px;padding:0 16px;
  overflow-x:auto;overflow-y:hidden;white-space:nowrap;scrollbar-width:none}
.toolbar::-webkit-scrollbar{display:none}
.toolbar > *{flex:0 0 auto}
.tb-group{display:flex;align-items:center;gap:4px;background:#f4f6f9;border:1px solid var(--line);
  border-radius:9px;padding:2px}
.tb-btn{border:0;background:transparent;color:#3d4655;padding:5px 9px;border-radius:7px;cursor:pointer;font-size:12.5px;
  white-space:nowrap;flex:0 0 auto}
.tb-btn:hover{background:#fff;color:var(--ink)}
.tb-btn:disabled{opacity:.35;cursor:default;background:transparent}
.tb-btn.active{background:#fff;color:var(--accent);box-shadow:0 1px 3px rgba(0,0,0,.08)}
.pgnum{font-size:12.5px;color:var(--ink2);min-width:64px;text-align:center}
.spacer{flex:1}
.switch{display:inline-flex;align-items:center;gap:7px;font-size:12.5px;color:var(--ink2);cursor:pointer;
  user-select:none;white-space:nowrap;flex:0 0 auto}
.switch input{display:none}
.track{width:34px;height:19px;border-radius:99px;background:#d5d9e0;position:relative;transition:.18s}
.track::after{content:"";position:absolute;top:2px;left:2px;width:15px;height:15px;border-radius:50%;
  background:#fff;transition:.18s;box-shadow:0 1px 3px rgba(0,0,0,.25)}
.switch input:checked + .track{background:var(--accent)}
.switch input:checked + .track::after{transform:translateX(15px)}
.canvas-wrap{flex:1;overflow:auto;padding:22px;display:flex;justify-content:center;align-items:flex-start;
  position:relative}
.canvas-wrap.draw{cursor:crosshair}
/* 顶部功能提示：能拖框、能双击取消 */
.hint-chip{display:flex;align-items:center;gap:5px;font-size:11.5px;color:#5b6675;
  background:#f4f6f9;border:1px solid var(--line);border-radius:8px;padding:4px 10px;
  white-space:nowrap;user-select:none}
.hint-chip svg{flex:0 0 12px;opacity:.75}
@media (max-width: 1040px){ .hint-chip{display:none} }
.canvas-wrap img{display:block;background:#fff;box-shadow:0 8px 30px -12px rgba(15,24,40,.28);
  border-radius:2px;user-select:none;-webkit-user-drag:none}
.band{position:fixed;border:1.5px dashed #ff2d55;background:rgba(255,45,85,.12);pointer-events:none;z-index:99}
.band.erase{border-color:#2f6bff;background:rgba(47,107,255,.15)}
/* 手动框选 / 橡皮擦共用：指针旁边的放大镜，便于只擦掉前缀和冒号 */
.loupe{position:fixed;width:120px;height:120px;border-radius:50%;border:2px solid #fff;
  box-shadow:0 4px 18px rgba(0,0,0,.35),0 0 0 1px rgba(0,0,0,.15);
  background-repeat:no-repeat;background-color:#fff;pointer-events:none;z-index:120;
  overflow:hidden}
/* 镜里的虚线框：和手指上那条是同一条线放大后的样子。
   手动=红、橡皮擦=蓝，与 .band 的配色一一对应，看一眼就知道现在是什么模式。 */
.loupe .lbox{position:absolute;left:0;top:0;width:0;height:0;display:none;
  border:1.5px dashed #ff2d55;background:rgba(255,45,85,.12);pointer-events:none}
.loupe .lbox.erase{border-color:#2f6bff;background:rgba(47,107,255,.15)}
/* action bar */
.actionbar{flex:0 0 66px;height:66px;background:#fff;border-top:1px solid var(--line);
  display:flex;align-items:center;gap:14px;padding:0 22px}
.sum{font-size:13px;color:var(--ink2)}
.sum b{color:var(--ink);font-size:15px}
/* overlay / toast / result */
.overlay{position:fixed;inset:0;background:rgba(244,245,247,.62);backdrop-filter:blur(3px);
  display:flex;align-items:flex-end;justify-content:center;z-index:200;padding:22px}
/* ---- 处理中的进度面板（窗口正中）----
   以前这里只有一个转圈加一行字：看不出进度、也停不下来。
   现在是「当前页 + 整个文件」两条进度，配暂停 / 停止 / 继续。
   overlay 本身是靠底对齐的，面板单独用 align-self:center 抬到正中，
   其它用同一个 overlay 的弹层不受影响。 */
.jobp{width:min(560px,100%);background:#fff;border-radius:20px;padding:18px 20px 16px;
  box-shadow:0 26px 70px -28px rgba(15,24,40,.5);
  align-self:center}
.jobhead{display:flex;align-items:center;gap:12px}
.jobtitle{flex:1;font-size:15px;font-weight:600;color:var(--ink);line-height:1.35}
.jobpct{font-size:22px;font-weight:700;color:var(--accent);font-variant-numeric:tabular-nums}
.jobpage{font-size:12px;color:var(--ink2);margin-top:4px}
.barrow{display:grid;grid-template-columns:60px 1fr 44px;gap:10px;align-items:center;margin-top:10px}
.barrow > span{font-size:11.5px;color:var(--ink2)}
.bar{height:8px;border-radius:99px;background:#e8ecf3;overflow:hidden}
.barrow.strong .bar{height:12px}
.bar > i{display:block;height:100%;width:0;border-radius:99px;
  background:linear-gradient(90deg,rgba(79,124,247,.5),rgba(79,124,247,.85));
  transition:width .28s ease}
.barrow.strong .bar > i{background:linear-gradient(90deg,#4f7cf7,#7c5cf0)}
.barrow > b{font-size:11.5px;color:var(--ink2);text-align:right;font-variant-numeric:tabular-nums}
.barrow.strong > b{color:var(--accent);font-weight:600}
.jobp.paused .bar > i{filter:grayscale(.45);opacity:.55}
.jobbtns{display:flex;justify-content:center;gap:12px;margin-top:16px}
.jbtn{border:0;border-radius:99px;padding:10px 26px;font-size:13.5px;font-weight:600;cursor:pointer;
  background:#eef2ff;color:var(--accent);font-family:inherit;transition:filter .15s}
.jbtn:hover{filter:brightness(.97)}
.jbtn.primary{background:var(--accent);color:#fff}
.jbtn.stop{background:#fdecea;color:#b42318}
.spin{width:32px;height:32px;border:3px solid #e3e8f0;border-top-color:var(--accent);border-radius:50%;
  margin:0 auto 14px;animation:sp .8s linear infinite}
@keyframes sp{to{transform:rotate(360deg)}}
.ov-text{font-size:13.5px;color:var(--ink2)}
.toast{position:fixed;left:50%;bottom:84px;transform:translate(-50%,14px);background:#15181d;color:#fff;
  padding:10px 18px;border-radius:10px;font-size:13px;opacity:0;transition:.22s;z-index:300;pointer-events:none;
  max-width:80vw}
.toast.show{opacity:1;transform:translate(-50%,0)}
.toast.err{background:#b42318}
.result{position:fixed;inset:0;background:rgba(15,24,40,.42);display:grid;place-items:center;z-index:250}
.result .card{background:#fff;border-radius:18px;padding:30px 34px;width:min(520px,92%);
  box-shadow:0 30px 70px -30px rgba(0,0,0,.5);text-align:center}
.result h3{margin:14px 0 6px;font-size:18px}
.result .path{font-size:12px;color:var(--ink2);background:#f4f6f9;border:1px solid var(--line);
  border-radius:9px;padding:10px;word-break:break-all;margin:12px 0 18px;text-align:left;
  font-family:ui-monospace,Consolas,monospace}
.filelist{max-height:180px;overflow:auto;text-align:left;margin:10px 0 4px;
  border:1px solid var(--line2);border-radius:9px;background:#fafbfd;padding:6px 10px}
.fileline{font-size:12px;color:var(--ink2);line-height:1.85;word-break:break-all;
  font-family:ui-monospace,Consolas,monospace}
.fileline + .fileline{border-top:1px solid var(--line2)}
.ok-ico{width:56px;height:56px;border-radius:50%;background:#e7f8ef;color:var(--ok);
  display:grid;place-items:center;margin:0 auto}
.res-actions{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.warn{background:#fff8e8;border:1px solid #f6e2b3;color:#8a5a00;font-size:12px;padding:8px 12px;
  border-radius:9px;margin:10px 16px 0;line-height:1.5}
/* ---------- 能力徽章（顶部小字） ---------- */
.nocap{display:inline-block;margin-left:9px;font-size:10.5px;font-weight:700;line-height:1.5;
  color:#0f7a3d;background:#e9f8ef;border:1px solid #bce7cd;border-radius:5px;padding:0 6px;
  vertical-align:1.5px;letter-spacing:.3px;white-space:nowrap;cursor:default}
.brand .hint-draw{color:#b4423f}
/* ---------- 通用弹窗 ---------- */
.modal-mask{position:fixed;inset:0;background:rgba(20,24,32,.42);backdrop-filter:blur(2px);
  display:grid;place-items:center;z-index:420;padding:24px}
.modal{width:min(520px,100%);max-height:88vh;overflow:auto;background:#fff;border-radius:16px;
  padding:22px 24px 18px;box-shadow:0 30px 70px -30px rgba(15,24,40,.5)}
.modal h3{margin:0 0 4px;font-size:16.5px;letter-spacing:.2px}
.modal .sub{color:var(--ink3);font-size:12px;margin:0 0 16px;line-height:1.6}
.field-label{display:block;font-size:12px;color:var(--ink2);margin-bottom:7px}
.path-row{display:flex;gap:8px}
.path-input{flex:1;min-width:0;border:1px solid var(--line);border-radius:10px;padding:9px 11px;
  font:12.5px/1.4 ui-monospace,Consolas,monospace;color:var(--ink);background:#fbfcfd}
.path-input:focus{outline:none;border-color:var(--accent);background:#fff;
  box-shadow:0 0 0 3px rgba(47,107,255,.12)}
.path-input::placeholder{color:#aab2be}
.chk{display:flex;align-items:flex-start;gap:9px;font-size:12.5px;color:var(--ink2);
  margin-top:13px;cursor:pointer;line-height:1.55;user-select:none}
.chk input{appearance:none;-webkit-appearance:none;width:16px;height:16px;flex:0 0 16px;
  margin:1px 0 0;border:1.5px solid #c9d0da;border-radius:5px;cursor:pointer;position:relative;
  background:#fff;transition:.15s}
.chk:hover input{border-color:#a9b4c4}
.chk input:checked{background:var(--accent);border-color:var(--accent)}
.chk input:checked::after{content:"";position:absolute;left:4.6px;top:1.6px;width:4px;height:8px;
  border:solid #fff;border-width:0 2px 2px 0;transform:rotate(42deg)}
.chk b{color:var(--ink);font-weight:600}
/* 工具栏里的小号勾选：和按钮同高，margin 必须清掉，否则会把整行撑高 */
.chk.xs{align-items:center;gap:5px;margin-top:0;font-size:12px;color:var(--ink2);
  padding:0 8px;height:30px;border:1px solid var(--line);border-radius:8px;background:#fff}
.chk.xs:hover{border-color:#b9c3d2;background:#f8fafd}
.chk.xs input{width:14px;height:14px;flex:0 0 14px;margin:0;border-radius:4px}
.chk.xs input:checked{background:var(--accent);border-color:var(--accent)}
.chk.xs input:checked::after{left:4px;top:1px;width:3.5px;height:7px;border-width:0 1.8px 1.8px 0}
.modal-actions{margin-top:20px;display:flex;justify-content:flex-end;gap:9px}
.modal-note{margin-top:15px;padding:9px 12px;background:#f7f9fc;border-radius:9px;
  font-size:11.5px;color:var(--ink3);line-height:1.7}
.modal-note em{font-style:normal;color:var(--ink2)}
/* ---------- 按页导出：两列大缩略图 ---------- */
.modal.page-exp{width:min(760px,100%);max-height:92vh}
.px-bar{display:flex;align-items:center;gap:8px;margin-bottom:10px}
.px-count{font-size:12.5px;color:var(--ink2)}
.px-count b{color:var(--ink);font-size:13.5px;font-variant-numeric:tabular-nums}
.btn.tiny{padding:5px 11px;font-size:12px;border-radius:8px}
.px-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;
  max-height:46vh;overflow-y:auto;padding:3px;margin-bottom:14px}
.px-card{position:relative;border:1.5px solid var(--line);border-radius:11px;background:#fafbfd;
  overflow:hidden;cursor:pointer;transition:border-color .15s,box-shadow .15s}
.px-card:hover{border-color:#c3cee3}
.px-card.on{border-color:var(--accent);box-shadow:0 0 0 3px rgba(47,107,255,.13)}
.px-card img,.px-card .px-ph{width:100%;aspect-ratio:210/297;display:block;background:#fff;
  object-fit:contain}
.px-card .px-ph{display:flex;align-items:center;justify-content:center;
  color:var(--ink3);font-size:12px}
.px-card .px-tag{position:absolute;left:7px;top:7px;background:rgba(0,0,0,.72);color:#fff;
  font-size:11px;font-weight:700;padding:2px 7px;border-radius:5px;letter-spacing:.2px}
.px-card.on .px-tag{background:var(--accent)}
.px-card .px-ord{position:absolute;right:7px;top:7px;width:21px;height:21px;border-radius:50%;
  background:var(--accent);color:#fff;font-size:11.5px;font-weight:700;display:none;
  align-items:center;justify-content:center;box-shadow:0 1px 3px rgba(15,24,40,.35)}
.px-card.on .px-ord{display:flex}
.px-card .px-hit{position:absolute;left:7px;bottom:7px;background:rgba(255,255,255,.92);
  color:var(--ink2);font-size:10.5px;padding:1px 6px;border-radius:5px;
  border:1px solid var(--line2)}
.px-grid::-webkit-scrollbar{width:9px}
.px-grid::-webkit-scrollbar-thumb{background:#d7dde7;border-radius:5px}
/* ---------- 设置：语言 / 检查更新 ---------- */
.set-sec{margin-top:16px;padding-top:14px;border-top:1px solid var(--line2)}
.seg{display:flex;gap:3px;background:#f1f3f7;border-radius:10px;padding:3px}
.seg-btn{flex:1;border:0;background:transparent;padding:8px 0;border-radius:8px;
  font-size:12.5px;color:var(--ink2);cursor:pointer}
.seg-btn.on{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 1px 2px rgba(16,24,40,.08)}
#updSrcSeg .seg-btn{font-size:12px;line-height:1.25;padding:7px 4px}
.ver-row{display:flex;align-items:center;gap:10px;justify-content:space-between}
.ver-cur{font-size:12.5px;color:var(--ink2)}
.ver-cur b{color:var(--ink)}
.upd-box{margin-top:10px;padding:11px 12px;border-radius:10px;background:#f7f9fc;
  border:1px solid var(--line2);font-size:12px;line-height:1.7;color:var(--ink2)}
.upd-box.ok{background:#f2fbf5;border-color:#cdeed9}
.upd-box.new{background:#f2f6ff;border-color:#d5e2ff}
.upd-box.fail{background:#fff6f6;border-color:#f7d4d4}
.upd-url{margin-top:7px;font-family:ui-monospace,Consolas,monospace;font-size:11.5px;color:var(--ink);
  word-break:break-all;background:#fff;border:1px solid var(--line);border-radius:7px;
  padding:6px 8px;user-select:all;cursor:text}
.upd-actions{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.upd-help{margin-top:9px;font-size:11.5px;color:var(--ink3);line-height:1.8}
.upd-detail{margin-top:5px;font-size:11px;color:var(--ink3);word-break:break-all;line-height:1.6}
.upd-help b{color:var(--ink2)}
.upd-help ol{margin:6px 0 0;padding-left:18px}

/* ---------- 打码效果（像素 / 模糊 / 擦色 / 圆点） ---------- */
.style-panel{width:min(430px,100%)}
.style-row{display:flex;justify-content:center;gap:16px;margin:18px 0 6px;flex-wrap:wrap}
.style-opt{display:flex;flex-direction:column;align-items:center;gap:7px;padding:4px 2px;
  border:0;background:none;cursor:pointer;color:var(--ink2);font-size:12px;border-radius:12px}
.style-opt .ico{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;
  background:#f4f6fa;border:2px solid transparent;transition:.15s}
.style-opt .ico svg{width:30px;height:30px;display:block}
.style-opt:hover .ico{background:#eef3ff}
.style-opt.on{color:var(--ink);font-weight:600}
.style-opt.on .ico{border-color:var(--accent);background:#eef3ff;
  box-shadow:0 0 0 4px rgba(47,107,255,.13)}
/* ---------- 运行日志（v1.4.9.2） ---------- */
.log-modal{width:min(680px,100%)}
.log-tabs{margin:2px 0 10px}
.log-ctrl{display:flex;gap:8px;align-items:center;margin-bottom:10px;flex-wrap:wrap}
.log-ctrl select,.log-ctrl input{border:1px solid var(--line);border-radius:9px;padding:7px 10px;
  font:12.5px/1.4 ui-monospace,Consolas,monospace;color:var(--ink);background:#fbfcfd}
.log-ctrl select:focus,.log-ctrl input:focus{outline:none;border-color:var(--accent);background:#fff}
.log-ctrl label{font-size:12px;color:var(--ink3)}
.log-box{margin:0;padding:12px;border:1px solid var(--line2);border-radius:10px;background:#fbfcfe;
  font:11.5px/1.55 ui-monospace,Consolas,monospace;color:var(--ink);white-space:pre-wrap;
  word-break:break-all;max-height:300px;min-height:150px;overflow:auto;scrollbar-width:thin}
.log-box:empty::before{content:attr(data-empty);color:#aab2be}
.log-actions{display:flex;gap:8px;margin-top:11px;flex-wrap:wrap}
.log-actions .btn{font-size:12px;padding:7px 13px}
.btn.danger{color:#c0392b;border-color:#f0c8c2}
.btn.danger:hover{background:#fff5f4;border-color:#e6a79e}
.log-fb{margin-top:15px;padding-top:13px;border-top:1px solid var(--line2)}
.log-fb h4{margin:0 0 7px;font-size:13px}
.log-fb p{margin:0 0 8px;font-size:12px;color:var(--ink2);line-height:1.7}
.log-fb ol{margin:0 0 9px;padding-left:20px;font-size:12px;color:var(--ink2);line-height:1.85}
.log-fb code{background:#f1f3f7;border-radius:5px;padding:1px 5px;font-size:11.5px;
  font-family:ui-monospace,Consolas,monospace;color:var(--ink);user-select:all;cursor:text}
.log-fb-links{display:flex;gap:8px;flex-wrap:wrap;margin-top:9px}
.log-fb-links .btn{font-size:12px;padding:7px 13px}
.log-tpl{margin-top:9px;padding:10px 12px;background:#f7f9fc;border-radius:9px;
  font:11.5px/1.7 ui-monospace,Consolas,monospace;color:var(--ink2);white-space:pre-wrap;
  user-select:text;border:1px solid var(--line2)}

/* ---------- 更新弹窗里的「一句话摘要 + 分平台详细」（v1.4.4） ----------
   摘要来自发布正文里那句「一句话」，控制在 100 字内；下面按 Windows / 安卓
   列出各条目，超出高度先滚动；末尾一条「具体详见 Release 页面」给全文。 */
.brief{margin-top:8px;padding:8px 10px;border-radius:9px;background:#fff;
  border:1px solid var(--line);font-size:12.5px;line-height:1.65;color:var(--ink);
  white-space:pre-line}
.au-brief{background:#f7f9fc}
.notes{margin-top:9px;max-height:220px;overflow:auto;padding:1px 10px;
  border:1px solid var(--line2);border-radius:9px;background:#fbfcfe;scrollbar-width:thin}
.upd-notes,.au-notes{max-height:220px}
.notes::-webkit-scrollbar{width:8px}
.notes::-webkit-scrollbar-thumb{background:#d7dde7;border-radius:4px}
.notes::-webkit-scrollbar-track{background:transparent}
.note{padding:7px 0;border-bottom:1px dashed var(--line2)}
.note:last-child{border-bottom:0}
.note-h{display:flex;gap:6px;align-items:baseline;flex-wrap:wrap;font-size:12px;
  line-height:1.5;color:var(--ink)}
.note-tag{flex:0 0 auto;font-size:10.5px;padding:1px 6px;border-radius:999px;
  background:#eef1f6;color:var(--ink2);white-space:nowrap}
.note-tag.win{background:#eef4ff;color:#2b5bd0}
.note-tag.android{background:#eaf7ee;color:#1a7f45}
.note-tag.both{background:#f3eefe;color:#6b3fc4}
.note-tag.desktop{background:#eef4ff;color:#2b5bd0}
.note-tag.mac{background:#eef4ff;color:#2b5bd0}
.note-tag.linux{background:#eef4ff;color:#2b5bd0}
.note-b{margin-top:2px;font-size:11.5px;line-height:1.7;color:var(--ink3);white-space:pre-line}
/* 更新说明里的图片 / 动图（v1.4.12.5）：居中显示、带说明；加载失败给占位，不吐源码 */
.note-imgs{margin-top:7px;display:flex;flex-direction:column;align-items:center;gap:8px}
.note-imgs figure{margin:0;max-width:100%;display:flex;flex-direction:column;align-items:center}
.note-imgs img{display:block;max-width:100%;max-height:200px;height:auto;border-radius:8px;
  border:1px solid var(--line2);background:#fff}
.note-imgs figcaption{margin-top:4px;font-size:10.5px;color:var(--ink3);text-align:center;line-height:1.5}
.note-imgs .nimg-ph{display:none;padding:10px 12px;border:1px dashed var(--line);border-radius:8px;
  font-size:11px;color:var(--ink3);text-align:center;background:#fff}
.note-imgs figure.bad img{display:none}
.note-imgs figure.bad .nimg-ph{display:block}
.more{margin-top:7px;font-size:11.5px;color:var(--ink3)}
.more a{color:var(--accent);text-decoration:none;cursor:pointer}
.more a:hover{text-decoration:underline}

/* ---------- 启动自动检查更新（v1.4.2） ---------- */
#autoUpdMask{z-index:900}
/* 弹窗固定尺寸：标题区与底部按钮固定，只有中间说明区内部滚动，长说明也不会把「立即更新」顶出屏幕 */
.auto-upd{position:relative;width:min(560px,100%);display:flex;flex-direction:column;
  max-height:min(90vh,680px);overflow:hidden;padding:20px 22px 18px}
.au-head{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:6px;flex:0 0 auto}
.au-head h3{margin:0;font-size:19px;font-weight:700;color:var(--accent);letter-spacing:.2px}
.au-later{border:0;background:transparent;color:var(--ink3);font-size:13px;cursor:pointer;
  padding:4px 2px;white-space:nowrap;font-family:inherit}
.au-later:hover{color:var(--ink)}
.au-topline{display:flex;align-items:center;gap:8px;margin:0 0 8px;flex-wrap:wrap}
.au-src{font-size:11.5px;color:var(--ink3)}
.au-diff{background:#eef4ff;border:1px solid #d9e6ff;border-radius:12px;padding:9px 12px;margin:9px 0 0}
.au-diff-l1{font-size:12.5px;font-weight:600;color:#1f3f8f;line-height:1.5}
.au-diff-l2{font-size:11.5px;color:#4a6494;margin-top:3px;line-height:1.55}
.au-frame{position:relative;border:1.5px solid #d7dde8;border-radius:14px;background:#fff;
  padding:20px 38px 12px;margin:14px 16px 0}
.au-ver-badge{position:absolute;top:-11px;left:50%;transform:translateX(-50%);background:#fff;
  border:1.5px solid #c9d6f5;color:#2b5bd0;border-radius:8px;padding:2px 10px;font-size:11.5px;
  font-weight:600;white-space:nowrap;box-shadow:0 2px 6px rgba(20,40,90,.08);line-height:1.5}
.au-frame-body{max-height:min(40vh,280px);overflow-y:auto;overscroll-behavior:contain;
  scrollbar-width:thin;touch-action:pan-y;cursor:grab;min-height:72px}
.au-frame-body.dragging{cursor:grabbing}
.au-arrow{position:absolute;top:50%;transform:translateY(-50%);width:30px;height:30px;border-radius:50%;
  border:1.5px solid #b9c6dc;background:#fff;color:#2b5bd0;font-size:19px;line-height:1;
  display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;font-family:inherit;
  box-shadow:0 2px 6px rgba(20,40,90,.08)}
.au-arrow.left{left:-15px}
.au-arrow.right{right:-15px}
.au-arrow:hover:not(:disabled){border-color:var(--accent);background:#f4f8ff}
.au-arrow:disabled{opacity:.32;cursor:default}
.au-goal{margin-top:8px;font-size:11.5px;line-height:1.55;color:#1f5b2e;background:#f2fbf4;
  border:1px dashed #cfe8d6;border-radius:8px;padding:6px 10px}
.au-mini{display:flex;align-items:center;gap:14px;margin-top:8px;font-size:11.5px;color:var(--ink3)}
.au-mini a{color:var(--accent);text-decoration:none;cursor:pointer}
.au-mini a:hover{text-decoration:underline}
.au-body{flex:1 1 auto;min-height:0;overflow-y:auto;overscroll-behavior:contain;
  scrollbar-width:thin;margin-right:-6px;padding-right:6px}
.au-body::-webkit-scrollbar{width:8px}
.au-body::-webkit-scrollbar-thumb{background:#d7dde7;border-radius:4px}
.au-body::-webkit-scrollbar-track{background:transparent}
.au-body .notes,.au-body .vp-body{max-height:none;overflow:visible}
.au-acts{flex:0 0 auto}
.au-badge{display:inline-block;font-size:11px;padding:2px 9px;border-radius:999px;margin-bottom:7px}
.au-badge.sug{background:#eef4ff;color:#2b5bd0}
.au-badge.strong{background:#fff0ea;color:#b3401a}
#autoUpdText{white-space:pre-line}
.au-spin{display:flex;align-items:center;gap:9px;margin-top:2px;font-size:12px;color:var(--ink3)}
.au-spin i{width:13px;height:13px;border:2px solid #e0e5ee;border-top-color:var(--accent);
  border-radius:50%;display:inline-block;animation:au-rot .9s linear infinite}
@keyframes au-rot{to{transform:rotate(360deg)}}
.au-acts{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px;flex:0 0 auto}
.au-acts .btn{width:100%;padding:11px 12px;font-size:14px;font-weight:600;border-radius:12px;justify-content:center;text-align:center}
.au-acts .btn.primary{box-shadow:0 6px 16px -8px rgba(47,107,255,.6)}
/* ---------- 跨版本说明翻页（v1.4.6.5） ----------
   当前版本落后好几个版本时，弹窗里能逐页翻看每一版的说明；
   但翻页只改说明，下载目标永远是最后一页（最新版）。 */
.vp{margin:10px 0 0;border:1px solid var(--line);border-radius:10px;background:#fbfcfe;overflow:hidden}
.vp-h{display:flex;flex-wrap:wrap;gap:4px 10px;justify-content:space-between;align-items:baseline;
  padding:7px 11px;font-size:11.5px;color:var(--ink3);background:#f4f7fd;border-bottom:1px solid var(--line)}
.vp-h b{color:var(--ink);font-weight:600}
.vp-body{padding:11px 13px 3px;touch-action:pan-y;cursor:grab;min-height:64px;
  max-height:260px;overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin}
.vp-body.dragging{cursor:grabbing}
.vp-body .brief{margin:0 0 8px}
.vp-body .note{margin-top:8px}
.vp-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;
  padding:7px 10px;border-top:1px solid var(--line);background:#f7f9fc}
.vp-nav button{border:1px solid var(--line);background:#fff;border-radius:7px;padding:4px 10px;
  font-size:12px;color:var(--ink2);cursor:pointer}
.vp-nav button:hover:not(:disabled){border-color:var(--accent);color:var(--accent)}
.vp-nav button:disabled{opacity:.38;cursor:default}
.vp-pos{font-size:11.5px;color:var(--ink3)}
.vp-goal{padding:6px 11px 8px;font-size:11.5px;color:#1f5b2e;background:#f2fbf4;
  border-top:1px dashed #cfe8d6}
.vp-goal b{color:#14501f}

.au-url{margin-top:10px;font-family:ui-monospace,Consolas,monospace;font-size:11px;color:var(--ink3);
  word-break:break-all;background:#f7f9fc;border:1px solid var(--line);border-radius:8px;padding:7px 9px}

/* ===== 基础与变量 ===== */
:root {
  --accent: #2563EB;
  --accent-soft: #EFF6FF;
  --accent-strong: #1D4ED8;
  --bg: #F3F5F9;
  --canvas: #E8ECF3;
  --surface: #FFFFFF;
  --ink: #1E293B;
  --ink2: #475569;
  --muted: #64748B;
  --line: #E2E8F0;
  --green: #166534;
  --green-soft: #F0FDF4;
  --amber: #B45309;
  --amber-soft: #FFFBEB;
  --purple: #7C3AED;
  --purple-soft: #F5F3FF;
  --red: #DC2626;
  --shadow-float: 0 8px 28px rgba(15, 23, 42, .14), 0 2px 6px rgba(15, 23, 42, .06);
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; height: 100%; overflow: hidden; font-size: 16px; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
  color: var(--ink); background: var(--bg); font-size: 13px; line-height: 1.45;
  -webkit-font-smoothing: antialiased;
}
button, input, select { font-family: inherit; font-size: inherit; color: inherit; }
button { cursor: pointer; }
button:disabled { opacity: .4; cursor: not-allowed; }
svg { display: inline-block; vertical-align: middle; flex-shrink: 0; }
::-webkit-scrollbar { width: 7px; height: 7px; }
::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 4px; }

/* ===== 整体框架 ===== */
.app { height: 100dvh; display: flex; flex-direction: column; min-height: 0; }
.app-top {
  height: 50px; flex: 0 0 auto; background: var(--surface); border-bottom: 1px solid var(--line);
  display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 0 14px; z-index: 40;
}
.brand { display: flex; align-items: center; gap: 9px; min-width: 0; }
.brand-mark { width: 30px; height: 30px; border-radius: 8px; background: var(--accent); color: #fff; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.brand-title { font-size: 14.5px; font-weight: 700; white-space: nowrap; overflow:hidden; text-overflow:ellipsis; } .brand { overflow:hidden; } .proto-btn { flex-shrink:0; }
.badge-tag { font-size: 11px; font-weight: 600; padding: 2px 6px; border-radius: 6px; background: var(--green-soft); color: var(--green); white-space: nowrap; }
.local-note { display: flex; align-items: center; gap: 5px; color: var(--green); font-size: 12px; margin-left: 10px; white-space: nowrap; }
.local-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--green); box-shadow: 0 0 0 3px rgba(22,163,74,.12); }
.top-right { display: flex; align-items: center; gap: 4px; flex-shrink: 0; }
.top-btn { height: 32px; padding: 0 10px; border: 0; border-radius: 8px; background: transparent; color: var(--ink2); font-weight: 500; white-space: nowrap; }
.top-btn:hover { background: #F1F5F9; color: var(--ink); }
.proto-btn { height: 30px; padding: 0 10px; border-radius: 8px; border: 1px solid #DDD6FE; background: var(--purple-soft); color: var(--purple); font-size: 12px; font-weight: 600; margin-right: 8px; white-space: nowrap; }
.proto-btn:hover { background: #EDE9FE; }

.workspace { flex: 1 1 auto; min-height: 0; display: flex; position: relative; }

/* ===== 左侧栏 ===== */
.side { width: 318px; flex: 0 0 auto; background: var(--surface); border-right: 1px solid var(--line); display: flex; flex-direction: column; min-height: 0; z-index: 25; }
.file-card { display: flex; align-items: center; gap: 9px; padding: 11px 12px 10px; border-bottom: 1px solid #F1F5F9; }
.file-ico { width: 34px; height: 38px; border-radius: 8px; background: #FEF2F2; color: #DC2626; font-size: 10px; font-weight: 800; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.file-meta { flex: 1 1 auto; min-width: 0; }
.file-name { font-weight: 650; font-size: 13px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.file-sub { font-size: 11px; color: var(--muted); margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.btn-change { flex-shrink: 0; height: 28px; padding: 0 9px; border-radius: 7px; border: 1px solid var(--line); background: #fff; color: var(--ink2); font-size: 12px; }
.btn-change:hover { border-color: #BFDBFE; color: var(--accent); background: var(--accent-soft); }

.side-alert { margin: 9px 12px 0; padding: 8px 10px; border-radius: 9px; background: var(--amber-soft); border: 1px solid #FDE68A; display: flex; align-items: center; justify-content: space-between; gap: 8px; font-size: 12px; color: var(--amber); }
.side-alert button { border: 0; background: #FEF3C7; color: var(--amber); font-weight: 600; border-radius: 6px; padding: 3px 8px; font-size: 11.5px; }

.side-tabs { display: flex; gap: 4px; padding: 10px 12px 8px; border-bottom: 1px solid var(--line); }
.side-tab { flex: 1 1 0; height: 32px; border: 0; border-radius: 8px; background: #F1F5F9; color: var(--ink2); font-weight: 600; font-size: 12.5px; display: flex; align-items: center; justify-content: center; gap: 5px; white-space: nowrap; }
.side-tab.active { background: var(--accent-soft); color: var(--accent); }
.cnt-pill { font-size: 10.5px; padding: 0 5px; border-radius: 8px; background: rgba(100,116,139,.12); font-variant-numeric: tabular-nums; }
.side-tab.active .cnt-pill { background: #DBEAFE; }

.side-pane { flex: 1 1 auto; min-height: 0; display: flex; flex-direction: column; }
.pane-scroll { flex: 1 1 auto; overflow-y: auto; min-height: 0; padding: 8px 12px 14px; }
.pane-top { padding: 9px 12px 0; }
.list-toolbar { display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 7px; }
.list-toolbar .t { font-weight: 650; font-size: 12.5px; }
.link-btn { border: 0; background: none; color: var(--accent); font-size: 12px; padding: 2px 3px; font-weight: 500; }
.link-btn:hover { text-decoration: underline; }
.search-box { position: relative; margin-bottom: 8px; }
.search-box input { width: 100%; height: 30px; border: 1px solid var(--line); border-radius: 8px; padding: 0 28px 0 28px; font-size: 12px; background: #F8FAFC; outline: none; }
.search-box input:focus { border-color: #93C5FD; background: #fff; box-shadow: 0 0 0 3px rgba(37,99,235,.08); }
.search-box .s-ico { position: absolute; left: 8px; top: 7px; color: var(--muted); pointer-events: none; }
.search-box .s-clear { position: absolute; right: 5px; top: 4px; border: 0; background: none; color: var(--muted); font-size: 14px; padding: 2px 5px; }
.cat-chips { display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 8px; }
.cat-chip { height: 24px; padding: 0 7px; border-radius: 7px; border: 1px solid var(--line); background: #fff; color: var(--ink2); font-size: 11px; display: inline-flex; align-items: center; gap: 4px; font-variant-numeric: tabular-nums; }
.cat-chip:hover { border-color: #BFDBFE; }
.cat-chip.active { background: var(--accent-soft); border-color: #93C5FD; color: var(--accent); font-weight: 600; }
.cat-dot { width: 6px; height: 6px; border-radius: 50%; }

.finding-row { display: flex; align-items: center; gap: 8px; padding: 7px 9px; border-radius: 9px; border: 1px solid transparent; cursor: pointer; margin-bottom: 2px; background: #fff; }
.finding-row:hover { background: #F8FAFC; border-color: #F1F5F9; }
.finding-row.hi { background: var(--accent-soft); border-color: #BFDBFE; }
.finding-row input[type="checkbox"] { width: 15px; height: 15px; accent-color: var(--accent); margin: 0; flex-shrink: 0; cursor: pointer; }
.f-text { flex: 1 1 auto; min-width: 0; }
.f-val { font-size: 12.5px; font-weight: 550; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; color: var(--ink); }
.finding-row.unsel .f-val { color: var(--muted); text-decoration: line-through; font-weight: 400; }
.f-meta { font-size: 10.5px; color: var(--muted); display: flex; align-items: center; gap: 5px; margin-top: 1px; }
.f-cat { font-weight: 600; }
.f-pg { margin-left: auto; font-size: 10px; color: var(--muted); background: #F1F5F9; padding: 1px 5px; border-radius: 4px; flex-shrink: 0; }
.tag-mini { font-size: 9.5px; padding: 0 4px; border-radius: 4px; font-weight: 600; }
.tag-manual { background: #FEF3C7; color: #92400E; }
.tag-hw { background: var(--purple-soft); color: var(--purple); }
.tag-wl { background: #E2E8F0; color: #475569; }

.mini-form { background: #F8FAFC; border: 1px solid #EEF2F7; border-radius: 10px; padding: 10px; margin-bottom: 10px; }
.mini-form input[type="text"], .mini-form input:not([type]), .mini-form select {
  height: 32px; border: 1px solid var(--line); border-radius: 7px; background: #fff; padding: 0 8px; font-size: 12px; outline: none; min-width: 0;
}
.mini-form input:focus { border-color: #93C5FD; }
.form-row { display: flex; gap: 6px; align-items: center; margin-bottom: 7px; }
.form-row:last-child { margin-bottom: 0; }
.form-row input { flex: 1 1 auto; width: 60px; }
.form-row select { flex: 0 0 auto; max-width: 92px; }
.btn-sm { height: 32px; padding: 0 11px; border-radius: 7px; border: 1px solid var(--line); background: #fff; font-weight: 600; font-size: 12px; white-space: nowrap; flex-shrink: 0; }
.btn-sm:hover { border-color: #93C5FD; color: var(--accent); }
.btn-sm.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
.btn-sm.primary:hover { background: var(--accent-strong); }
.hint-1line { font-size: 11.5px; color: var(--muted); line-height: 1.5; margin: 0 0 8px; display: flex; align-items: center; justify-content: space-between; gap: 6px; }
.mode-seg { display: flex; background: #F1F5F9; padding: 3px; border-radius: 9px; gap: 3px; margin-bottom: 8px; }
.mode-seg button { flex: 1 1 0; height: 28px; border: 0; border-radius: 7px; background: transparent; color: var(--ink2); font-weight: 600; font-size: 12px; }
.mode-seg button.on { background: #fff; color: var(--accent); box-shadow: 0 1px 3px rgba(15,23,42,.1); }
.token-chip { display: inline-flex; align-items: center; gap: 5px; background: var(--accent-soft); color: #1E40AF; border-radius: 7px; padding: 4px 8px; font-size: 11.5px; margin: 0 5px 5px 0; max-width: 100%; }
.token-chip span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.token-chip button { border: 0; background: none; color: #3B82F6; padding: 0 2px; font-size: 14px; line-height: 1; }
.empty-tip { text-align: center; color: var(--muted); font-size: 12px; padding: 22px 8px; border: 1px dashed var(--line); border-radius: 10px; }

/* ===== 画布与工具 ===== */
.viewer { flex: 1 1 auto; position: relative; overflow: hidden; min-width: 0; background-color: var(--canvas); background-image: radial-gradient(#CBD5E1 1px, transparent 1px); background-size: 18px 18px; }
.stage-canvas { position: absolute; inset: 0; overflow: hidden; }
.paper-wrap { position: absolute; left: 0; top: 0; width: 620px; height: 877px; transform-origin: 0 0; background: #fff; box-shadow: 0 6px 30px rgba(15,23,42,.12), 0 1px 3px rgba(15,23,42,.08); user-select: none; }
.paper { position: relative; width: 620px; height: 877px; background: #fff; overflow: hidden; color: #1E293B; }
.paper-inner { padding: 44px 44px 36px; }
.paper-h { text-align: center; font-size: 23px; font-weight: 700; letter-spacing: 3px; margin: 0 0 8px; color: #111827; }
.paper-sub { display: flex; justify-content: space-between; font-size: 11.5px; color: #475569; margin-bottom: 14px; }
table.form-table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 12.5px; }
table.form-table col.c-lab { width: 16.8%; }
table.form-table col.c-val { width: 33.2%; }
table.form-table td { border: 1px solid #94A3B8; height: 49px; padding: 6px 7px; vertical-align: middle; position: relative; overflow: hidden; }
table.form-table td.lab { white-space: nowrap; background: #F8FAFC; color: #334155; font-weight: 600; }
table.form-table td.lab2 { background: #F8FAFC; }
.cell-val.fx-blur-text .v-raw { filter: blur(2.4px); } .cell-val { position: relative; display: inline-block; max-width: 100%; padding: 3px 5px; margin: -3px -5px; color: #0F172A; }
.mask-cover { position: absolute; left: -2px; right: -2px; top: -1px; bottom: -1px; border-radius: 3px; pointer-events: auto; cursor: pointer; display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 700; letter-spacing: 1px; transition: box-shadow .12s; }
.mask-cover:hover { box-shadow: 0 0 0 2px rgba(37,99,235,.55); }
.mask-cover.hi-ring { box-shadow: 0 0 0 3px #2563EB, 0 0 0 6px rgba(37,99,235,.2) !important; }
.mask-cover.unsel { background: rgba(255,255,255,.88) !important; border: 1.5px dashed #94A3B8 !important; box-shadow: none; }
.mask-cover.outline-only { background: rgba(255,255,255,.35) !important; border: 1.5px solid var(--cat-c, #2563EB) !important; box-shadow: none; }
.rep-cover { position: absolute; left: -2px; top: -1px; bottom: -1px; padding: 0 8px; border-radius: 4px; background: #FFFBEB; border: 1px solid #F59E0B; color: #92400E; font-size: 11.5px; font-weight: 700; display: flex; align-items: center; cursor: pointer; white-space: nowrap; }
.rep-cover.hi-ring { box-shadow: 0 0 0 2px #2563EB; }
.paper-note { margin-top: 16px; font-size: 12.5px; line-height: 1.9; color: #1F2937; }
.paper-sign { display: flex; justify-content: space-between; margin-top: 26px; font-size: 13px; color: #1F2937; }
.eraser-layer, .manual-layer, .draw-live-layer { position: absolute; inset: 0; pointer-events: none; }
.eraser-rect { position: absolute; background: #fff; border: 1px dashed #E2E8F0; }
.manual-box { position: absolute; border-radius: 3px; display: flex; align-items: center; justify-content: center; color: #fff; font-size: 10px; font-weight: 700; cursor: pointer; pointer-events: auto; }
.manual-box.unsel { background: rgba(255,255,255,.85) !important; border: 1.5px dashed #B45309 !important; color: #92400E; }
.draw-live { position: absolute; border: 1.5px dashed var(--accent); background: rgba(37,99,235,.12); }
.stage-canvas.cur-draw { cursor: crosshair; }
.stage-canvas.cur-erase { cursor: cell; }
.stage-canvas.cur-pan { cursor: grab; }
.stage-canvas.dragging { cursor: grabbing; }

.zoom-pill {
  position: absolute; top: 12px; left: 50%; transform: translateX(-50%); z-index: 12;
  height: 36px; background: #fff; border-radius: 18px; box-shadow: var(--shadow-float);
  display: flex; align-items: center; padding: 0 4px; border: 1px solid rgba(226,232,240,.9);
}
.zoom-btn { width: 34px; height: 28px; border: 0; border-radius: 14px; background: transparent; color: var(--ink2); font-size: 18px; display: flex; align-items: center; justify-content: center; }
.zoom-btn:hover { background: #F1F5F9; color: var(--ink); }
.zoom-val { min-width: 50px; height: 28px; border: 0; background: transparent; font-size: 12.5px; font-weight: 650; color: var(--ink); border-radius: 12px; font-variant-numeric: tabular-nums; }
.zoom-val:hover { background: #F1F5F9; color: var(--accent); }

.v-top-left { position: absolute; top: 12px; left: 12px; z-index: 12; display: flex; gap: 6px; }
.v-top-right { position: absolute; top: 12px; right: 12px; z-index: 12; display: flex; gap: 6px; }
.pill-icon-btn { height: 34px; min-width: 34px; padding: 0 9px; border-radius: 10px; border: 1px solid var(--line); background: rgba(255,255,255,.96); color: var(--ink2); display: inline-flex; align-items: center; justify-content: center; gap: 5px; font-size: 12px; font-weight: 600; box-shadow: 0 2px 8px rgba(15,23,42,.06); }
.pill-icon-btn:hover { color: var(--accent); border-color: #BFDBFE; }
.pill-icon-btn.mobile-only { display: none; }

.float-bar {
  position: absolute; bottom: 14px; left: 50%; transform: translateX(-50%); z-index: 12;
  background: rgba(255,255,255,.98); border: 1px solid rgba(226,232,240,.95); border-radius: 16px;
  box-shadow: var(--shadow-float); padding: 6px 10px; display: flex; align-items: center; justify-content: center;
  flex-wrap: wrap; gap: 5px; max-width: calc(100% - 20px); width: max-content;
}
.fb-group { display: flex; align-items: center; gap: 2px; }
.fb-sep { width: 1px; height: 22px; background: var(--line); margin: 0 5px; flex-shrink: 0; }
.pg-btn { width: 30px; height: 32px; border: 0; border-radius: 8px; background: transparent; color: var(--ink2); display: flex; align-items: center; justify-content: center; }
.pg-btn:hover { background: #F1F5F9; color: var(--ink); }
.pg-label { height: 30px; padding: 0 8px; border: 0; background: transparent; border-radius: 7px; font-size: 12px; font-weight: 600; white-space: nowrap; font-variant-numeric: tabular-nums; }
.pg-label:hover { background: #F1F5F9; color: var(--accent); }
.tool-b { height: 34px; padding: 0 10px; border: 0; border-radius: 9px; background: transparent; color: var(--ink2); font-size: 12.5px; font-weight: 600; display: inline-flex; align-items: center; gap: 5px; white-space: nowrap; }
.tool-b:hover { background: #F1F5F9; color: var(--ink); }
.tool-b.active { background: var(--accent-soft); color: var(--accent); }
.tool-b.icon-only { width: 34px; padding: 0; justify-content: center; }
.preview-sw { display: inline-flex; align-items: center; gap: 6px; padding: 0 6px 0 4px; font-size: 12px; color: var(--ink2); cursor: pointer; user-select: none; white-space: nowrap; font-weight: 500; }
.preview-sw input { display: none; }
.sw-track { width: 28px; height: 16px; border-radius: 9px; background: #CBD5E1; position: relative; transition: background .15s; flex-shrink: 0; }
.sw-track::after { content: ""; position: absolute; left: 2px; top: 2px; width: 12px; height: 12px; border-radius: 50%; background: #fff; transition: transform .15s; }
.preview-sw input:checked + .sw-track { background: var(--accent); }
.preview-sw input:checked + .sw-track::after { transform: translateX(12px); }

.page-pop { position: absolute; bottom: 66px; left: 50%; transform: translateX(-50%); z-index: 20; background: #fff; border-radius: 14px; box-shadow: var(--shadow-float); border: 1px solid var(--line); padding: 12px; width: min(360px, calc(100% - 24px)); }
.page-pop h4 { margin: 0 0 8px; font-size: 12.5px; }
.thumb-strip { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; }
.thumb-card { flex: 0 0 92px; border: 2px solid var(--line); border-radius: 8px; background: #F8FAFC; padding: 5px; cursor: pointer; text-align: center; font-size: 11px; }
.thumb-card.cur { border-color: var(--accent); background: var(--accent-soft); }
.thumb-pic { height: 92px; background: #fff; border: 1px solid #E2E8F0; border-radius: 4px; margin-bottom: 4px; position: relative; overflow: hidden; padding: 6px; }
.thumb-line { height: 4px; background: #E2E8F0; border-radius: 2px; margin-bottom: 5px; }
.thumb-line.w60 { width: 60%; } .thumb-line.w80 { width: 80%; }

.hint-pop { position: absolute; top: 52px; right: 12px; z-index: 22; width: min(300px, calc(100% - 24px)); background: #fff; border-radius: 12px; border: 1px solid var(--line); box-shadow: var(--shadow-float); padding: 12px 14px; }
.hint-pop h4 { margin: 0 0 8px; font-size: 13px; display: flex; justify-content: space-between; align-items: center; }
.hint-pop ul { margin: 0; padding-left: 16px; color: var(--ink2); font-size: 12px; line-height: 1.85; }

.toast-wrap { position: fixed; top: 60px; left: 50%; transform: translateX(-50%); z-index: 400; pointer-events: none; display: flex; flex-direction: column; align-items: center; }
.toast { background: #1E293B; color: #fff; padding: 9px 16px; border-radius: 10px; font-size: 12.5px; box-shadow: 0 8px 24px rgba(15,23,42,.24); max-width: min(560px, calc(100vw - 32px)); text-align: center; }

/* ===== 底栏 ===== */
.actionbar {
  min-height: 60px; flex: 0 0 auto; background: var(--surface); border-top: 1px solid var(--line);
  display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 8px 16px; z-index: 35;
}
.sum-box { min-width: 0; }
.sum-main { font-size: 13px; color: var(--ink); font-weight: 500; white-space: nowrap; }
.sum-main b { color: var(--accent); font-size: 15px; font-variant-numeric: tabular-nums; margin: 0 2px; }
.sum-sub { font-size: 11px; color: var(--muted); margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 380px; }
.act-right { display: flex; align-items: center; gap: 8px; flex-shrink: 0; position: relative; }
.btn { height: 38px; padding: 0 14px; border-radius: 9px; border: 1px solid var(--line); background: #fff; color: var(--ink); font-weight: 600; font-size: 13px; display: inline-flex; align-items: center; justify-content: center; gap: 6px; white-space: nowrap; }
.btn:hover { border-color: #CBD5E1; background: #F8FAFC; }
.btn.primary { background: var(--accent); border-color: var(--accent); color: #fff; box-shadow: 0 4px 12px rgba(37,99,235,.2); }
.btn.primary:hover { background: var(--accent-strong); border-color: var(--accent-strong); }
.btn.danger { color: var(--red); border-color: #FECACA; }
.btn.danger:hover { background: #FEF2F2; }
.btn.ghost { border-color: transparent; background: transparent; color: var(--ink2); box-shadow: none; }
.btn.sm { height: 31px; padding: 0 10px; font-size: 12px; border-radius: 7px; }
.more-pop { position: absolute; right: 96px; bottom: 48px; width: 248px; background: #fff; border: 1px solid var(--line); border-radius: 12px; box-shadow: var(--shadow-float); padding: 6px; z-index: 60; }
.menu-item { width: 100%; display: flex; align-items: center; gap: 10px; padding: 9px 10px; border: 0; border-radius: 8px; background: transparent; text-align: left; }
.menu-item:hover { background: #F8FAFC; }
.menu-item-ic { color: var(--muted); width: 20px; text-align: center; flex-shrink: 0; }
.menu-item-txt { font-size: 12.5px; font-weight: 600; }
.menu-item-sub { font-size: 11px; color: var(--muted); font-weight: 400; margin-top: 2px; }

/* ===== 全屏模式 ===== */
body.fs-mode .app-top, body.fs-mode .side, body.fs-mode .actionbar { display: none !important; }
body.fs-mode .v-top-left { top: 62px; }
body.fs-mode .viewer { position: fixed; inset: 0; z-index: 120; background-color: #2E3A4D; background-image: none; }
.fs-topbar { display: none; position: absolute; top: 0; left: 0; right: 0; height: 52px; z-index: 15; background: rgba(35,45,61,.95); color: #E2E8F0; align-items: center; justify-content: space-between; padding: 0 16px; border-bottom: 1px solid rgba(255,255,255,.08); }
body.fs-mode .fs-topbar { display: flex; }
body.fs-mode .zoom-pill { top: 62px; }
.style-entry-chip { color: var(--ink); }
body.fs-mode .v-top-right { top: 62px; }

/* ===== 拖入首页 ===== */
.drop-screen { position: fixed; inset: 50px 0 0; background: var(--bg); z-index: 50; overflow-y: auto; display: flex; flex-direction: column; align-items: center; padding: 44px 16px 32px; }
.drop-card { width: min(560px, 100%); background: #fff; border: 2px dashed #BFDBFE; border-radius: 20px; padding: 38px 26px; text-align: center; box-shadow: 0 8px 30px rgba(15,23,42,.04); }
.drop-ico { width: 60px; height: 60px; border-radius: 16px; background: var(--accent-soft); color: var(--accent); display: flex; align-items: center; justify-content: center; margin: 0 auto 16px; }
.drop-card h2 { margin: 0 0 10px; font-size: 22px; }
.drop-card p { color: var(--muted); font-size: 13px; line-height: 1.7; margin: 0 auto 22px; max-width: 420px; }
.drop-tips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin: 18px 0 22px; max-width: 640px; }
.drop-tips span { background: #fff; border: 1px solid var(--line); color: var(--ink2); border-radius: 20px; padding: 4px 11px; font-size: 12px; }
.batch-box { width: min(640px, 100%); background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 14px 16px; margin-bottom: 22px; }
.batch-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 8px 0; border-bottom: 1px solid #F1F5F9; font-size: 12.5px; }
.batch-row:last-child { border-bottom: 0; }
.credit-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; font-size: 12px; color: var(--muted); margin-top: auto; padding-top: 20px; }
.credit-row button { border: 0; background: none; color: var(--accent); font-size: 12px; }

/* ===== 弹窗 ===== */
.modal-mask { position: fixed; inset: 0; background: rgba(15,23,42,.42); z-index: 250; display: flex; align-items: center; justify-content: center; padding: 16px; backdrop-filter: blur(2px); }
.modal { width: min(560px, 100%); max-height: calc(100dvh - 32px); background: #fff; border-radius: 16px; box-shadow: 0 24px 60px rgba(15,23,42,.25); display: flex; flex-direction: column; overflow: hidden; }
.modal.lg { width: min(720px, 100%); }
.modal.sm { width: min(430px, 100%); }
.modal-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; padding: 18px 20px 12px; border-bottom: 1px solid #F1F5F9; flex-shrink: 0; }
.modal-head h3 { margin: 0; font-size: 16.5px; font-weight: 700; }
.modal-sub { font-size: 12px; color: var(--muted); margin: 4px 0 0; line-height: 1.55; }
.x-btn { width: 30px; height: 30px; border: 0; border-radius: 8px; background: #F1F5F9; color: var(--muted); display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.x-btn:hover { background: #E2E8F0; color: var(--ink); }
.modal-body { padding: 16px 20px; overflow-y: auto; min-height: 0; font-size: 13px; }
.modal-foot { display: flex; justify-content: flex-end; align-items: center; gap: 8px; padding: 12px 20px 16px; border-top: 1px solid #F1F5F9; flex-shrink: 0; flex-wrap: wrap; }
.modal-foot .left-spacer { margin-right: auto; }
.field-label { display: block; font-size: 12px; font-weight: 650; color: var(--ink2); margin: 12px 0 6px; }
.field-label:first-child { margin-top: 0; }
.path-row { display: flex; gap: 8px; }
.path-row input { flex: 1 1 auto; min-width: 0; height: 36px; border: 1px solid var(--line); border-radius: 8px; padding: 0 10px; font-size: 12.5px; }
.chk-row { display: flex; align-items: flex-start; gap: 8px; margin-top: 10px; cursor: pointer; font-size: 12.5px; color: var(--ink); }
.chk-row input { margin-top: 2px; accent-color: var(--accent); width: 15px; height: 15px; flex-shrink: 0; }
.chk-row small { display: block; color: var(--muted); font-size: 11px; margin-top: 1px; }
.note-box { background: #F8FAFC; border: 1px solid #EEF2F7; border-radius: 9px; padding: 9px 11px; font-size: 11.5px; color: var(--muted); line-height: 1.6; margin-top: 10px; }
.set-sec { border-top: 1px solid #F1F5F9; padding-top: 12px; margin-top: 14px; }
.set-sec:first-of-type { border-top: 0; padding-top: 0; margin-top: 0; }
.set-sec h4 { margin: 0 0 6px; font-size: 12.5px; }
.two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }

.style-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; } .demo-canvas { width:100%; height:auto; display:block; border-radius:8px; }
.style-card { border: 2px solid var(--line); border-radius: 11px; padding: 8px; background: #fff; text-align: center; }
.style-card.on { border-color: var(--accent); background: var(--accent-soft); }
.style-demo { height: 58px; border-radius: 7px; background: #F8FAFC; display: flex; align-items: center; justify-content: center; position: relative; overflow: hidden; font-size: 14px; font-weight: 700; margin-bottom: 7px; color: #1E293B; }
.style-card b { font-size: 12px; display: block; }
.style-card small { font-size: 10px; color: var(--muted); }

.px-bar { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 10px; flex-wrap: wrap; }
.px-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(108px, 1fr)); gap: 10px; margin-bottom: 6px; }
.px-item { position: relative; border: 2px solid var(--line); border-radius: 10px; background: #F8FAFC; padding: 6px; cursor: pointer; text-align: center; }
.px-item.sel { border-color: var(--accent); background: var(--accent-soft); }
.px-order { position: absolute; top: 10px; right: 10px; width: 21px; height: 21px; border-radius: 50%; background: var(--accent); color: #fff; font-size: 11px; font-weight: 700; display: none; align-items: center; justify-content: center; z-index: 2; }
.px-item.sel .px-order { display: flex; }

.bar-row { display: flex; align-items: center; gap: 10px; margin: 10px 0; font-size: 12.5px; }
.bar-row > span { width: 66px; flex-shrink: 0; color: var(--ink2); }
.pbar { flex: 1 1 auto; height: 8px; border-radius: 4px; background: #E2E8F0; overflow: hidden; }
.pbar > i { display: block; height: 100%; background: var(--accent); border-radius: 4px; transition: width .1s linear; }

.log-tabs { display: flex; background: #F1F5F9; padding: 3px; border-radius: 9px; gap: 4px; width: fit-content; margin-bottom: 10px; }
.log-tabs button { border: 0; background: transparent; padding: 5px 12px; border-radius: 7px; font-weight: 600; font-size: 12px; color: var(--ink2); }
.log-tabs button.on { background: #fff; color: var(--accent); }
.log-box { background: #0F172A; color: #CBD5E1; font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 11.5px; padding: 12px; border-radius: 10px; height: 180px; overflow: auto; margin: 10px 0; white-space: pre-wrap; line-height: 1.6; }

.about-dl { display: grid; grid-template-columns: 82px 1fr; gap: 8px 10px; font-size: 12px; margin: 0 0 12px; }
.about-dl dt { color: var(--muted); font-weight: 600; }
.about-dl dd { margin: 0; color: var(--ink); line-height: 1.6; word-break: break-word; }
.url-line { color: var(--accent); cursor: pointer; }
.about-block { background: #F8FAFC; border-radius: 10px; padding: 10px 12px; font-size: 12px; color: var(--ink2); line-height: 1.65; margin-bottom: 10px; }
.lic-pre { background: #F8FAFC; border: 1px solid var(--line); border-radius: 8px; padding: 10px; font-size: 11px; max-height: 160px; overflow: auto; white-space: pre-wrap; }
.qr-fake { width: 110px; height: 110px; margin: 8px auto; border-radius: 10px; border: 1px dashed #CBD5E1; background: radial-gradient(#CBD5E1 2px, transparent 2.4px) 0 0 / 12px 12px; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 10px; color: var(--muted); padding: 8px; }

/* ===== 设计诊断抽屉（原型工具） ===== */
.drawer-backdrop { position: fixed; inset: 0; background: rgba(15,23,42,.22); z-index: 180; }
.review-drawer { position: fixed; top: 0; right: 0; bottom: 0; width: min(600px, 100vw); background: #F8FAFC; z-index: 190; box-shadow: -16px 0 48px rgba(15,23,42,.18); display: flex; flex-direction: column; transform: translateX(104%); transition: transform .22s ease-out; }
.review-drawer.open { transform: translateX(0); }
.rd-head { padding: 16px 20px 14px; background: #fff; border-bottom: 1px solid var(--line); display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; flex-shrink: 0; }
.rd-head h2 { margin: 0; font-size: 17px; }
.rd-head p { margin: 4px 0 0; font-size: 12px; color: var(--muted); }
.rd-body { flex: 1 1 auto; overflow-y: auto; padding: 16px 18px 32px; }
.metric-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 14px; }
.metric-card { background: #fff; border: 1px solid var(--line); border-radius: 11px; padding: 10px 8px; text-align: center; }
.metric-num { font-size: 18px; font-weight: 800; color: var(--accent); font-variant-numeric: tabular-nums; white-space: nowrap; }
.metric-num span { color: #94A3B8; font-weight: 600; font-size: 14px; margin: 0 1px; }
.metric-lab { font-size: 10.5px; color: var(--muted); margin-top: 3px; }
.diag-card { background: #fff; border: 1px solid var(--line); border-radius: 13px; padding: 12px 14px; margin-bottom: 10px; }
.diag-top { display: flex; align-items: center; gap: 7px; margin-bottom: 7px; font-weight: 700; font-size: 13px; }
.tag-pill { font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 6px; }
.tag-pill.bad { background: #FEF2F2; color: #DC2626; }
.tag-pill.good { background: #F0FDF4; color: #16A34A; }
.tag-pill.info { background: var(--accent-soft); color: var(--accent); }
.flow-row { display: flex; align-items: stretch; gap: 8px; font-size: 12px; }
.flow-box { flex: 1 1 0; border-radius: 9px; padding: 8px 10px; line-height: 1.55; }
.flow-box.from { background: #FEF2F2; color: #7F1D1D; }
.flow-box.to { background: #F0FDF4; color: #14532D; }
.flow-arrow { display: flex; align-items: center; color: #64748B; font-weight: 700; flex-shrink: 0; }
.rd-sec-title { font-size: 13.5px; font-weight: 700; margin: 18px 0 9px; display: flex; align-items: center; justify-content: space-between; }
.feat-row { width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 10px; background: #fff; border: 1px solid var(--line); border-radius: 9px; padding: 9px 11px; margin-bottom: 5px; text-align: left; }
.feat-row:hover { border-color: #93C5FD; background: var(--accent-soft); }
.feat-row b { font-size: 12.5px; display: block; }
.feat-row small { font-size: 11px; color: var(--muted); }

body.side-open::after { content: ""; position: absolute; inset: 0; background: rgba(15,23,42,.2); z-index: 24; }

@media (max-width: 1180px) {
  .side { width: 284px; }
  .local-note { display: none; }
}
@media (max-width: 820px) {
  .side { position: absolute; left: 0; top: 0; bottom: 0; width: min(318px, 88vw); transform: translateX(-105%); transition: transform .2s ease; box-shadow: 12px 0 32px rgba(15,23,42,.18); }
  body.side-open .side { transform: translateX(0); }
  .pill-icon-btn.mobile-only { display: inline-flex; }
  .brand-sub-t { display: none; }
  .actionbar { padding: 8px 10px; gap: 8px; flex-wrap: wrap; }
  .sum-sub { max-width: 170px; }
  .btn { padding: 0 10px; font-size: 12.5px; }
}
@media (max-width: 560px) {
  .v-top-left { top: 56px; }
  .app-top { padding: 0 9px; }
  .brand-title { font-size: 12.5px; }
  .badge-tag, .brand-sub-t { display: none; }
  .proto-btn { margin-right: 2px; padding: 0 7px; font-size: 11px; }
  .top-btn { padding: 0 6px; font-size: 12px; }
  .sum-sub { display: none; }
  .sum-main { font-size: 12px; }
  .metric-grid { grid-template-columns: repeat(2, 1fr); }
  .flow-row { flex-direction: column; }
  .flow-arrow { justify-content: center; transform: rotate(90deg); height: 14px; }
  .style-grid { grid-template-columns: repeat(2, 1fr); }
  .two-col { grid-template-columns: 1fr; }
}

/* OPPO 相册式内嵌马赛克圆标条（不弹独立弹窗，底部悬浮于工具坞上方） */
.oppo-bar { position:absolute; bottom:62px; left:50%; transform:translateX(-50%); z-index:28; width:min(336px, calc(100% - 20px)); background:rgba(23,27,35,.96); color:#fff; border-radius:20px; padding:12px 12px 8px; box-shadow:0 14px 34px rgba(0,0,0,.32); backdrop-filter:blur(8px); }
.oppo-circles { display:grid; grid-template-columns:repeat(4, 1fr); gap:4px; }
.oppo-item { border:0; background:transparent; color:#9CA3AF; display:flex; flex-direction:column; align-items:center; padding:2px 0 0; font-size:11px; }
.oppo-circle { width:50px; height:50px; border-radius:50%; background:#2E3440; display:flex; align-items:center; justify-content:center; transition:box-shadow .12s, background .12s; }
.oppo-item.active { color:#FFFFFF; font-weight:650; }
.oppo-item.active .oppo-circle { box-shadow:0 0 0 2.5px #171B23, 0 0 0 5px #FFFFFF; background:#262C37; }
.oppo-lab { margin-top:10px; font-size:11px; line-height:1.2; }
.blur-orb { width:24px; height:24px; border-radius:50%; background:radial-gradient(circle, #fff 0%, rgba(255,255,255,.8) 34%, rgba(255,255,255,0) 76%); }
.oppo-foot { display:flex; align-items:center; justify-content:space-between; margin-top:11px; padding:0 2px; }
.oppo-act { border:0; background:transparent; color:#E5E7EB; font-size:13px; font-weight:600; padding:4px 6px; border-radius:6px; }
.oppo-act:hover { background:rgba(255,255,255,.08); }
.oppo-act.done { color:#FB923C; }
.oppo-title { font-size:12px; color:#CBD5E1; font-weight:600; }

.full-op-wrap { position:absolute; inset:0; pointer-events:none; } .oppo-wrap-d { position:relative; }
.oppo-d-wrap .oppo-bar { position:relative; bottom:auto; left:auto; transform:none; pointer-events:auto; margin:0; }


/* ===== 1:1 桌面端控制台重设计覆盖层（由定稿草稿迁移） ===== */
:root{--bg:#F3F5F9;--canvas:#E8ECF3;--surface:#FFFFFF;--ink:#1E293B;--ink2:#475569;--muted:#64748B;--line:#E2E8F0;--accent:#2563EB;--accent-soft:#EFF6FF;--accent-strong:#1D4ED8;--green:#166534;--green-soft:#F0FDF4;--amber:#B45309;--amber-soft:#FFFBEB;--red:#DC2626;--purple:#6D28D9;--purple-soft:#F5F3FF;--shadow-float:0 8px 28px rgba(15,23,42,.12),0 1px 3px rgba(15,23,42,.06)}
html,body{background:var(--bg);color:var(--ink);font-family:"Noto Sans SC","PingFang SC","HarmonyOS Sans SC","Microsoft YaHei",system-ui,-apple-system,sans-serif;font-size:14px}
.app{height:100dvh;display:flex;flex-direction:column;min-height:0}
header.app-top{height:50px;flex:0 0 auto;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:0 14px;background:var(--surface);border-bottom:1px solid var(--line);position:relative;z-index:40}
header .brand{display:flex;align-items:center;gap:9px;min-width:0}
header .logo{width:30px;height:30px;border-radius:8px;background:var(--accent);display:grid;place-items:center;color:#fff;box-shadow:none;flex-shrink:0}
header .brand h1{font-size:14.5px;font-weight:700;margin:0;display:flex;align-items:center;gap:7px;white-space:nowrap}
header .brand h1 .nocap{font-size:11px;font-weight:600;padding:2px 6px;border-radius:6px;background:var(--green-soft);color:var(--green)}
header .brand p{display:none}
header .top-right{display:flex;align-items:center;gap:4px;flex-shrink:0}
header .badge-local{display:flex;align-items:center;gap:5px;color:var(--green);font-size:12px;margin-right:10px;white-space:nowrap}
header .badge-local .dot{width:7px;height:7px;border-radius:50%;background:var(--green);box-shadow:0 0 0 3px rgba(22,163,74,.12)}
header .about-link,header .quit{height:32px;padding:0 10px;display:inline-flex;align-items:center;border-radius:8px;color:var(--ink2);font-weight:500;font-size:13px;cursor:pointer;white-space:nowrap}
header .about-link:hover,header .quit:hover{background:#F1F5F9;color:var(--ink)}
main{flex:1 1 auto;min-height:0;display:flex;position:relative;overflow:hidden}
.work-view{flex:1 1 auto;min-width:0;display:flex;position:relative;overflow:hidden}
.work-view .side{width:318px;flex:0 0 auto;background:var(--surface);border-right:1px solid var(--line);display:flex;flex-direction:column;min-height:0;z-index:25;padding:0;overflow:hidden}
.side .file-card{display:flex;align-items:center;gap:9px;padding:11px 12px 10px;border-bottom:1px solid #F1F5F9;margin:0;background:#fff;border-radius:0}
.side .file-ico{width:34px;height:38px;border-radius:8px;background:#FEF2F2;color:#DC2626;font-size:10px;font-weight:800;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.side .file-meta{flex:1 1 auto;min-width:0}
.side .file-name{font-weight:650;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.side .file-sub{font-size:11px;color:var(--muted);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.side #reupload{height:28px;padding:0 9px!important;border-radius:7px;border:1px solid var(--line);background:#fff;color:var(--ink2);font-size:12px;flex-shrink:0}
.side .stats{display:none}
.side .warn{margin:9px 12px 0;padding:8px 10px;border-radius:9px;background:var(--amber-soft);border:1px solid #FDE68A;color:var(--amber);font-size:11.5px;line-height:1.5}
.side-tabs{display:flex;gap:4px;padding:10px 12px 8px;border-bottom:1px solid var(--line);flex-shrink:0}
.side-tab{flex:1 1 0;height:32px;border:0;border-radius:8px;background:#F1F5F9;color:var(--ink2);font-weight:600;font-size:12.5px;display:flex;align-items:center;justify-content:center;gap:5px;cursor:pointer}
.side-tab.active{background:var(--accent-soft);color:var(--accent)}
.side-tab .cnt-pill{font-size:10.5px;padding:0 5px;border-radius:8px;background:rgba(100,116,139,.12);font-variant-numeric:tabular-nums}
.side-tab.active .cnt-pill{background:#DBEAFE}
.side-pane{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
.side-pane[hidden]{display:none!important}
.side-pane .list-head{padding:9px 12px 0;margin:0;border:0;display:flex;align-items:center;justify-content:space-between;gap:6px;font-weight:650;font-size:12.5px}
.side-pane .list-head .link{border:0;background:none;color:var(--accent);font-size:12px;padding:2px 3px;font-weight:500;cursor:pointer}
.side .search-wrap{padding:8px 12px 0;position:relative}
.side .search-wrap input{width:100%;height:30px;border:1px solid var(--line);border-radius:8px;padding:0 28px 0 28px;font-size:12px;background:#F8FAFC;outline:none}
.side .search-wrap input:focus{border-color:#93C5FD;background:#fff;box-shadow:0 0 0 3px rgba(37,99,235,.08)}
.side .search-wrap .s-ico{position:absolute;left:20px;top:15px;color:var(--muted);pointer-events:none}
.side .catbar{padding:8px 12px 0;display:flex;flex-wrap:wrap;gap:5px;margin:0;background:transparent;border:0}
.side .catbar .cat-chip{height:24px;padding:0 7px;border-radius:7px;border:1px solid var(--line);background:#fff;color:var(--ink2);font-size:11px;display:inline-flex;align-items:center;gap:4px;cursor:pointer;line-height:1}
.side .catbar .cat-chip i{width:6px;height:6px;border-radius:50%;display:inline-block}
.side .catbar .cat-chip b{font-weight:600}
.side .catbar .cat-chip.off{opacity:.45}
.side .catbar .cat-scope{display:inline-flex;background:#F1F5F9;border-radius:7px;padding:2px;gap:2px;margin-left:auto}
.side .catbar .cat-scope button{border:0;background:transparent;font-size:10.5px;border-radius:5px;padding:2px 5px;color:var(--ink2);cursor:pointer}
.side .catbar .cat-scope button.on{background:#fff;color:var(--accent);font-weight:600}
.side .list{flex:1 1 auto;overflow-y:auto;min-height:0;padding:8px 12px 14px;display:block;background:transparent}
.side .list .grp{font-size:11px;color:var(--muted);padding:7px 2px 4px;font-weight:600}
.side .list .row{display:flex;align-items:center;gap:8px;padding:7px 9px;border-radius:9px;border:1px solid transparent;cursor:pointer;margin-bottom:2px;background:#fff}
.side .list .row:hover{background:#F8FAFC;border-color:#F1F5F9}
.side .list .row.on{background:#fff}
.side .list .row input[type=checkbox]{width:15px;height:15px;accent-color:var(--accent);margin:0;flex-shrink:0;cursor:pointer}
.side .list .row .f-text{flex:1 1 auto;min-width:0}
.side .list .row .f-val{font-size:12.5px;font-weight:550;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--ink)}
.side .list .row:not(.on) .f-val{color:var(--muted);text-decoration:line-through;font-weight:400}
.side .list .row .f-meta{font-size:10.5px;color:var(--muted);display:flex;align-items:center;gap:5px;margin-top:1px}
.side .list .row .f-cat{font-weight:600}
.side .list .row .f-pg{margin-left:auto;font-size:10px;color:var(--muted);background:#F1F5F9;padding:1px 5px;border-radius:4px;flex-shrink:0}
.side .list .empty,.side .list .white-empty{text-align:center;color:var(--muted);font-size:12px;padding:22px 8px;border:1px dashed var(--line);border-radius:10px;line-height:1.7}
/* 白名单 / 替换两个侧栏面板 */
.side .white-bar,.side .rep-bar{flex:1 1 auto;min-height:0;overflow-y:auto;padding:12px;margin:0;border:0;background:transparent;display:block}
.side .white-head,.side .rep-head{display:flex;align-items:center;justify-content:space-between;font-weight:650;font-size:12.5px;margin-bottom:8px}
.side .white-head .link{font-size:12px;color:var(--accent)}
.side .white-add,.side .rep-add{display:flex;gap:6px;align-items:center;margin-bottom:7px;flex-wrap:wrap;background:#F8FAFC;border:1px solid #EEF2F7;border-radius:10px;padding:10px}
.side .white-add input,.side .rep-add input{flex:1 1 100%;height:32px;border:1px solid var(--line);border-radius:7px;padding:0 9px;font-size:12px;background:#fff;min-width:0}
.side .white-add select,.side .rep-add select{height:32px;border:1px solid var(--line);border-radius:7px;padding:0 6px;font-size:12px;background:#fff;color:var(--ink)}
.side .white-add .tb-btn,.side .rep-add .tb-btn{height:32px;padding:0 11px;border-radius:7px;border:1px solid var(--accent);background:var(--accent);color:#fff;font-weight:600;font-size:12px;white-space:nowrap;cursor:pointer}
.side .white-chips,.side .rep-chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.side .white-chips .wchip,.side .rep-chips .rep-chip{display:inline-flex;align-items:center;gap:5px;background:var(--accent-soft);color:#1E40AF;border-radius:7px;padding:4px 8px;font-size:11.5px}
.side .rep-modes{display:flex;background:#F1F5F9;padding:3px;border-radius:9px;gap:3px}
.side .rep-mode{height:26px;padding:0 9px;border-radius:7px;display:inline-flex;align-items:center;font-size:11.5px;font-weight:600;color:var(--ink2);cursor:pointer}
.side .rep-mode.on{background:#fff;color:var(--accent);box-shadow:0 1px 3px rgba(15,23,42,.1)}
.side .rep-hint{font-size:11px!important;line-height:1.65!important;color:var(--muted)!important;margin-top:10px!important}
.side .repask,.side .askbar{margin:9px 12px 0;padding:9px 10px;border-radius:10px;background:var(--amber-soft);border:1px solid #FDE68A;font-size:11.5px;color:var(--amber);line-height:1.6;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.side .ask-btns{display:flex;flex-wrap:wrap;gap:5px;align-items:center}
.side .askbar .tb-btn,.side .repask .tb-btn{height:26px;border:1px solid #FDE68A;border-radius:6px;background:#FEF3C7;color:var(--amber);font-weight:600;font-size:11.5px;padding:0 8px;cursor:pointer}
/* 预览区 */
.work-view .viewer{flex:1 1 auto;position:relative;overflow:hidden;min-width:0;background-color:var(--canvas);background-image:radial-gradient(#CBD5E1 1px,transparent 1px);background-size:18px 18px;display:block;padding:0}
.work-view .viewer>.toolbar{display:none}
.work-view .canvas-wrap{position:absolute;inset:0;overflow:auto;display:flex;align-items:center;justify-content:center;padding:58px 24px 86px;box-sizing:border-box}
.work-view .canvas-wrap img{border-radius:0;box-shadow:0 6px 30px rgba(15,23,42,.12),0 1px 3px rgba(15,23,42,.08);cursor:grab;background:#fff;user-select:none}
.work-view .page-side,.work-view .page-float,.work-view .fs-exit{display:none!important}
.v-top-left,.v-top-right{position:absolute;top:12px;z-index:12;display:flex;gap:6px}
.v-top-left{left:12px}.v-top-right{right:12px}
.v-zoom{position:absolute;top:12px;left:50%;transform:translateX(-50%);z-index:12;height:36px;background:#fff;border-radius:18px;box-shadow:var(--shadow-float);display:flex;align-items:center;padding:0 4px;border:1px solid rgba(226,232,240,.9)}
.v-zoom button{width:34px;height:28px;border:0;border-radius:14px;background:transparent;color:var(--ink2);font-size:18px;display:flex;align-items:center;justify-content:center;cursor:pointer}
.v-zoom button:hover{background:#F1F5F9;color:var(--ink)}
.v-zoom .zoom-val{width:auto;min-width:54px;font-size:12.5px;font-weight:650;color:var(--ink);border-radius:12px;padding:0 6px}
.style-chip{height:34px;padding:0 10px;border-radius:10px;border:1px solid var(--line);background:rgba(255,255,255,.96);color:var(--ink);display:inline-flex;align-items:center;gap:5px;font-size:12px;font-weight:600;box-shadow:0 2px 8px rgba(15,23,42,.06);cursor:pointer}
.style-chip:hover{color:var(--accent);border-color:#BFDBFE}
.pill-icon-btn{height:34px;min-width:34px;padding:0 9px;border-radius:10px;border:1px solid var(--line);background:rgba(255,255,255,.96);color:var(--ink2);display:inline-flex;align-items:center;justify-content:center;gap:5px;font-size:12px;font-weight:600;box-shadow:0 2px 8px rgba(15,23,42,.06);cursor:pointer}
.pill-icon-btn:hover{color:var(--accent);border-color:#BFDBFE}
.v-float{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);z-index:14;background:rgba(255,255,255,.98);border:1px solid rgba(226,232,240,.95);border-radius:16px;box-shadow:var(--shadow-float);padding:6px 10px;display:flex;align-items:center;justify-content:center;gap:5px;max-width:calc(100% - 20px);width:max-content}
.v-float .fb-group{display:flex;align-items:center;gap:2px}
.v-float .fb-sep{width:1px;height:22px;background:var(--line);margin:0 5px;flex-shrink:0}
.v-float button.pg-btn{width:30px;height:32px;border:0;border-radius:8px;background:transparent;color:var(--ink2);display:flex;align-items:center;justify-content:center;font-size:17px;cursor:pointer}
.v-float button.pg-btn:hover{background:#F1F5F9;color:var(--ink)}
.v-float #pgNum2{height:30px;padding:0 9px;display:inline-flex;align-items:center;border-radius:7px;font-size:12px;font-weight:600;color:var(--ink);white-space:nowrap;font-variant-numeric:tabular-nums}
.v-float .tool-b{height:34px;padding:0 10px;border:0;border-radius:9px;background:transparent;color:var(--ink2);font-size:12.5px;font-weight:600;display:inline-flex;align-items:center;gap:5px;cursor:pointer}
.v-float .tool-b:hover{background:#F1F5F9;color:var(--ink)}
.v-float .tool-b.active{background:var(--accent-soft);color:var(--accent)}
.v-float .tool-b:disabled{opacity:.35;cursor:default}
.v-float .tool-b.icon-only{width:34px;padding:0;justify-content:center}
.v-float .switch{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--ink2);cursor:pointer;white-space:nowrap;margin:0}
.v-float .switch input{display:none}
.v-float .switch .track{width:28px;height:16px;border-radius:9px;background:#CBD5E1;position:relative;transition:background .15s;flex-shrink:0}
.v-float .switch .track::after{content:"";position:absolute;left:2px;top:2px;width:12px;height:12px;border-radius:50%;background:#fff;transition:transform .15s}
.v-float .switch input:checked+.track{background:var(--accent)}
.v-float .switch input:checked+.track::after{transform:translateX(12px)}
.v-hint-pop{position:absolute;top:52px;right:12px;z-index:22;width:min(300px,calc(100% - 24px));background:#fff;border-radius:12px;border:1px solid var(--line);box-shadow:var(--shadow-float);padding:12px 14px;font-size:12px}
.v-hint-pop h4{margin:0 0 8px;font-size:13px;display:flex;justify-content:space-between;align-items:center}
.v-hint-pop ul{margin:0;padding-left:16px;color:var(--ink2);line-height:1.85}
/* 底部操作栏 */
.actionbar{min-height:60px;flex:0 0 auto;background:var(--surface);border-top:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;gap:12px;padding:8px 16px;z-index:35;position:relative}
.actionbar .sum{min-width:0;font-size:13px;color:var(--ink);font-weight:500;white-space:nowrap;line-height:1.45}
.actionbar .sum b{color:var(--accent);font-size:15px;font-variant-numeric:tabular-nums;margin:0 2px}
.actionbar .sum .sum-sub{display:block;font-size:11px;color:var(--muted);font-weight:400;margin-top:2px}
.side .catbar label{display:none!important}
.side .list-head b,#totalCnt,#totalCnt2{font-variant-numeric:tabular-nums}
.actionbar .spacer{display:none}
.actionbar .act-right-like{display:flex;align-items:center;gap:8px;margin-left:auto;position:relative}
.actionbar .btn{height:38px;padding:0 14px;border-radius:9px;border:1px solid var(--line);background:#fff;color:var(--ink);font-weight:600;font-size:13px;display:inline-flex;align-items:center;justify-content:center;gap:6px;white-space:nowrap;cursor:pointer;box-shadow:none}
.actionbar .btn:hover{border-color:#CBD5E1;background:#F8FAFC;transform:none}
.actionbar .btn.primary{background:var(--accent);border-color:var(--accent);color:#fff;box-shadow:0 4px 12px rgba(37,99,235,.2)}
.actionbar .btn.primary:hover{background:var(--accent-strong)}
.actionbar #resetBtn,.actionbar #backBtn,.actionbar #hwBtn{display:none}
.more-pop{position:absolute;right:96px;bottom:48px;width:248px;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:var(--shadow-float);padding:6px;z-index:60}
.more-pop[hidden]{display:none!important}
.menu-item{width:100%;display:flex;align-items:center;gap:10px;padding:9px 10px;border:0;border-radius:8px;background:transparent;text-align:left;cursor:pointer;color:var(--ink)}
.menu-item:hover{background:#F8FAFC}
.menu-item-ic{width:20px;text-align:center;color:var(--muted);flex-shrink:0;font-size:15px}
.menu-item-txt{font-size:12.5px;font-weight:600}
.menu-item-sub{font-size:11px;color:var(--muted);font-weight:400;margin-top:2px}
/* 拖入首页沿用原型样式 */
.drop-view{position:fixed;inset:50px 0 0;background:var(--bg);z-index:50;overflow-y:auto;display:flex;flex-direction:column;align-items:center;padding:44px 16px 32px}
.drop-view .drop-card{width:min(560px,100%);background:#fff;border:2px dashed #BFDBFE;border-radius:20px;padding:38px 26px;text-align:center;box-shadow:0 8px 30px rgba(15,23,42,.04);cursor:pointer}
.drop-view .drop-card .ico{width:60px;height:60px;border-radius:16px;background:var(--accent-soft);display:flex;align-items:center;justify-content:center;margin:0 auto 14px}
.drop-view .drop-card h2{margin:0 0 10px;font-size:22px}
.drop-view .drop-card p{color:var(--muted);font-size:13px;line-height:1.7;margin:0 auto 22px;max-width:420px}
.drop-view .drop-card .btn{height:42px;padding:0 22px;font-size:13.5px;border-radius:10px}
.drop-view .tips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:18px 0 22px;max-width:640px}
.drop-view .tips span{background:#fff;border:1px solid var(--line);color:var(--ink2);border-radius:20px;padding:4px 11px;font-size:12px}
.drop-view .credit{display:flex;flex-wrap:wrap;justify-content:center;gap:14px;font-size:12px;color:var(--muted);margin-top:auto;padding-top:20px}
.drop-view .credit .credit-url{color:var(--accent);cursor:pointer}
.drop-view .batch-box{width:min(640px,100%);background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin-bottom:22px}
/* 弹窗统一成原型观感 */
.modal-mask{position:fixed!important;inset:0;background:rgba(15,23,42,.42);z-index:250;display:flex!important;align-items:center;justify-content:center;padding:16px;backdrop-filter:blur(2px)}
.modal-mask[hidden]{display:none!important}
.modal,.modal-mask .modal{width:min(560px,100%);max-height:calc(100dvh - 32px);background:#fff;border-radius:16px;box-shadow:0 24px 60px rgba(15,23,42,.25);display:flex;flex-direction:column;overflow:hidden;border:0;padding:0}
.modal>h3{margin:0;padding:18px 20px 12px;font-size:16.5px;font-weight:700;border-bottom:1px solid #F1F5F9}
.modal>.sub,.modal>.modal-note{padding-left:20px;padding-right:20px}
.modal-actions{padding:12px 20px 16px;border-top:1px solid #F1F5F9;display:flex;justify-content:flex-end;gap:8px}
.about-mask{backdrop-filter:blur(2px)}
@media(max-width:1180px){.work-view .side{width:284px}header .badge-local{display:none}}
@media(max-width:820px){.work-view .side{position:absolute;left:0;top:0;bottom:0;width:min(318px,88vw);transform:translateX(-105%);transition:transform .2s ease;box-shadow:12px 0 32px rgba(15,23,42,.18)}body.side-open .work-view .side{transform:translateX(0)}.v-top-left .mobile-only{display:inline-flex}}

/* ===== 定稿 1:1：更新弹窗四边完整边框 + 紧凑比例（仅说明框内滚动） ===== */
.modal.auto-upd{border:1.5px solid #CBD5E1!important;padding:14px 18px 12px!important;
  max-height:min(86dvh,600px);box-shadow:0 18px 48px rgba(15,23,42,.22);background:#fff}
.auto-upd .au-head{margin-bottom:4px;flex:0 0 auto}
.auto-upd .au-head h3{font-size:16.5px}
.auto-upd .au-later{padding:4px 8px;font-size:12px;border-radius:7px}
.auto-upd .au-later:hover{background:#F1F5F9;color:var(--ink)}
.auto-upd .au-body{flex:0 1 auto;min-height:0;overflow:visible!important;margin:0;padding:0;
  display:flex;flex-direction:column}
#autoUpdText{margin:2px 0 6px;font-size:12px;line-height:17px;max-height:34px;overflow:hidden;color:var(--ink2)}
.auto-upd .au-topline{margin:0 0 4px;flex-wrap:nowrap}
.auto-upd .au-badge{margin-bottom:0;font-size:10.5px;padding:2px 8px}
.auto-upd .au-src{font-size:11px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.auto-upd .au-diff{display:flex;align-items:center;background:transparent;border:0;padding:0;margin:2px 0 5px}
.auto-upd .au-diff-l1{font-size:11.5px;font-weight:600;color:#1F3F8F;line-height:1.4}
.auto-upd .au-diff-l2{display:none}
.auto-upd .au-frame{border:1.5px solid #D7DDE8;border-radius:12px;padding:8px 34px;margin:0;
  background:#fff;flex:0 0 auto}
.auto-upd .au-ver-badge{display:none!important}
.auto-upd .au-frame-body{max-height:152px;min-height:92px;font-size:12px;line-height:17px;cursor:default}
.auto-upd .au-frame-body .brief{margin:0 0 6px;font-size:12.5px;line-height:18px}
.auto-upd .au-frame-body .notes .note{margin-top:5px;padding-top:5px}
.auto-upd .au-arrow{width:26px;height:26px;font-size:17px;box-shadow:none}
.auto-upd .au-arrow.left{left:4px}
.auto-upd .au-arrow.right{right:4px}
.auto-upd .au-goal{display:none!important}
.auto-upd .au-mini{display:flex;width:100%;align-items:center;justify-content:space-between;gap:8px;margin:5px 0 0;font-size:11px}
.auto-upd .au-goal-inline{color:#1F6E3C;font-size:11px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.auto-upd .au-mini a{font-size:11px;white-space:nowrap;flex:0 0 auto}
.auto-upd .au-acts{margin-top:6px;gap:8px}
.auto-upd .au-acts .btn{height:38px;min-height:38px;padding:0 10px;font-size:13px;border-radius:10px;white-space:nowrap}

/* ===== 定稿 1:1：顶部胶囊、缩放胶囊、全屏、底部工具条 ===== */
#surnameChip{display:none!important}
.v-top-left .pill-icon-btn,.v-top-right .pill-icon-btn{height:32px;min-width:32px;border-radius:10px;padding:0 9px}
#fullBtn{width:32px;padding:0}
.style-chip{height:32px;border-radius:10px;padding:0 10px;font-weight:500;gap:5px}
.v-zoom{height:36px;border-radius:18px}
.v-zoom .zoom-btn{width:34px;height:28px}
.v-zoom .zoom-val{min-width:50px;height:28px}
.v-float .pg-label{height:30px;padding:0 8px;border:0;background:transparent;border-radius:7px;font-size:12px;font-weight:600;color:var(--ink);white-space:nowrap;font-variant-numeric:tabular-nums}
.v-float .pg-label:hover{background:#F1F5F9;color:var(--accent)}
.v-float #pgNum2{display:none}
body.fs-mode .canvas-wrap{padding:110px 32px 86px;background:#2E3A4D}
body.fs-mode .canvas-wrap img{box-shadow:0 12px 36px rgba(0,0,0,.45)}
/* 全屏折中配色：画布 #2E3A4D、控制台/缩放/顶部胶囊统一 #42516A 深灰蓝，避免纯黑配纯白刺眼反差 */
body.fs-mode .v-float{background:#42516A;border-color:#5A6B88;box-shadow:0 10px 26px rgba(0,0,0,.28)}
body.fs-mode .v-float .tool-b{color:#E2E8F0}
body.fs-mode .v-float .tool-b:hover{background:#4D5E7A;color:#FFFFFF}
body.fs-mode .v-float .tool-b.active{background:#2563EB;color:#FFFFFF}
body.fs-mode .v-float .pg-label,body.fs-mode .v-float .pg-num,body.fs-mode .v-float #pgNum{color:#E2E8F0}
body.fs-mode .v-float .pg-label:hover{background:#4D5E7A;color:#FFFFFF}
body.fs-mode .v-float .pg-btn{color:#E2E8F0}
body.fs-mode .v-float .pg-btn:hover{background:#4D5E7A;color:#FFFFFF}
body.fs-mode .v-float .fb-sep{background:#5A6B88}
body.fs-mode .v-float .switch{color:#E2E8F0}
body.fs-mode .v-zoom{background:#42516A;border-color:#5A6B88;color:#E2E8F0;box-shadow:0 8px 22px rgba(0,0,0,.25)}
body.fs-mode .v-zoom .zoom-btn,body.fs-mode .v-zoom .zoom-val{color:#E2E8F0}
body.fs-mode .v-zoom .zoom-btn:hover{background:#4D5E7A}
body.fs-mode .v-top-left .pill-icon-btn,body.fs-mode .v-top-right .pill-icon-btn{background:#42516A;border-color:#5A6B88;color:#E2E8F0}
/* 更多菜单（图5样式）：图标色块 + 标题/副标题 + 右箭头 */
#morePop{width:300px;padding:8px}
#morePop .menu-item{display:flex;align-items:center;gap:11px;padding:10px 9px;border-radius:11px}
#morePop .menu-item:hover{background:#F1F5F9}
#morePop .m-ic{width:40px;height:40px;border-radius:12px;background:#EBF2FF;color:#2563EB;display:inline-flex;align-items:center;justify-content:center;flex:0 0 auto}
#morePop .m-ic.danger{background:#FEF2F2;color:#DC2626}
#morePop .m-body{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:3px}
#morePop .m-ttl{font-size:13.5px;font-weight:700;color:var(--ink);display:flex;align-items:center;gap:7px}
#morePop .m-ttl.danger{color:#DC2626}
#morePop .m-sub{font-size:11.5px;color:var(--muted);line-height:1.35}
#morePop .m-chev{color:#94A3B8;font-size:16px;font-weight:600;flex:0 0 auto}
#morePop .m-tag{font-size:10.5px;font-weight:500;color:#64748B;background:#F1F5F9;border-radius:6px;padding:1px 6px}
.menu-divider{height:1px;background:var(--line);margin:5px 6px}

/* ===== 定稿 OPPO 圆标效果条（与桌面定稿 HTML 类名/参数一致） ===== */
.oppo-bar{position:absolute;bottom:62px;left:50%;transform:translateX(-50%);z-index:28;width:min(336px,calc(100% - 20px));background:rgba(23,27,35,.96);color:#fff;border-radius:20px;padding:12px 12px 8px;box-shadow:0 14px 34px rgba(0,0,0,.32);backdrop-filter:blur(8px)}
.oppo-circles{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
.oppo-item{border:0;background:transparent;color:#9CA3AF;display:flex;flex-direction:column;align-items:center;padding:2px 0 0;font-size:11px;cursor:pointer;font-family:inherit}
.oppo-circle{width:50px;height:50px;border-radius:50%;background:#2E3440;display:flex;align-items:center;justify-content:center;transition:box-shadow .12s,background .12s}
.oppo-item.active{color:#FFFFFF;font-weight:650}
.oppo-item.active .oppo-circle{box-shadow:0 0 0 2.5px #171B23,0 0 0 5px #FFFFFF;background:#262C37}
.oppo-lab{margin-top:10px;font-size:11px;line-height:1.2}
.blur-orb{width:24px;height:24px;border-radius:50%;background:radial-gradient(circle,#fff 0%,rgba(255,255,255,.8) 34%,rgba(255,255,255,0) 76%);display:block}
.oppo-foot{display:flex;align-items:center;justify-content:space-between;margin-top:11px;padding:0 2px}
.oppo-act{border:0;background:transparent;color:#E5E7EB;font-size:13px;font-weight:600;padding:4px 6px;border-radius:6px;cursor:pointer;font-family:inherit}
.oppo-act:hover{background:rgba(255,255,255,.08)}
.oppo-act.done{color:#FB923C}
.oppo-title{font-size:12px;color:#CBD5E1;font-weight:600}
.oppo-d-wrap .oppo-bar{position:relative;bottom:auto;left:auto;transform:none;pointer-events:auto;margin:0}
.toast{bottom:118px}

/* ---------- 新手手势引导（非模态浮层，不挡真实预览操作） ---------- */
#tutRoot { position: fixed; inset: 0; pointer-events: none; z-index: 90; }
#tutCard {
  position: fixed; left: 50%; bottom: 16px; transform: translateX(-50%);
  width: min(450px, calc(100vw - 20px)); max-height: min(600px, calc(100vh - 120px));
  overflow-y: auto; pointer-events: auto; background: var(--panel, #fff);
  color: var(--ink, #1f2937); border: 1px solid #cbd8ee; border-radius: 16px;
  box-shadow: 0 18px 48px rgba(15, 23, 42, .22), 0 0 0 3px rgba(47,107,255,.08);
  padding: 12px 14px; box-sizing: border-box;
}
body.fs-mode #tutCard { bottom: 70px; }
.tut-top { display: flex; align-items: center; gap: 8px; }
.tut-pill { background: #eaf1ff; color: #2563eb; font-size: 11px; font-weight: 700; border-radius: 999px; padding: 3px 9px; white-space: nowrap; }
.tut-title { font-size: 14px; font-weight: 700; flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.tut-skip { border: 0; background: transparent; color: var(--ink2, #64748b); font-size: 12px; cursor: pointer; padding: 4px 6px; border-radius: 6px; }
.tut-skip:hover { background: rgba(100,116,139,.12); color: #dc2626; }
.tut-bar { height: 3px; background: #e8eef8; border-radius: 4px; margin: 8px 0; overflow: hidden; }
.tut-bar > i { display: block; height: 100%; background: linear-gradient(90deg, #2f6bff, #22c55e); transition: width .25s; }
#tutStage {
  position: relative; height: 118px; border: 1px dashed #b9c9e8; border-radius: 10px;
  background: #f5f8fd; overflow: hidden; touch-action: none; user-select: none;
  display: flex; align-items: center; justify-content: center;
}
#tutStage.compact { height: 76px; }
.tut-box { display: inline-block; padding: 4px 10px; border: 1.5px solid #ef4444; background: #fff1f2; border-radius: 5px; font-size: 12px; color: #991b1b; cursor: pointer; transition: all .15s; user-select: none; }
.tut-box.picked { background: #334155; color: #fff; border-color: #2563eb; box-shadow: 0 0 0 2px rgba(37,99,235,.25); }
.tut-mini-btn { background: #2f6bff; color: #fff; border: 0; border-radius: 8px; padding: 8px 16px; font-size: 13px; font-weight: 600; cursor: pointer; }
.tut-mini-btn.ok { background: #16a34a; }
.tut-zoom-doc { background: #fff; border: 1px solid #d7dfee; border-radius: 6px; padding: 8px 14px; font-size: 11px; color: #475569; width: 150px; line-height: 1.7; box-shadow: 0 2px 6px rgba(15,23,42,.06); transition: transform .08s; }
.tut-zoom-btns { position: absolute; right: 6px; bottom: 6px; display: flex; gap: 4px; }
.tut-zoom-btns button { width: 26px; height: 24px; border-radius: 6px; border: 1px solid #cbd5e1; background: #fff; font-size: 14px; cursor: pointer; line-height: 1; }
.tut-hand { position: absolute; width: 38px; height: 38px; left: 0; top: 0; pointer-events: none; z-index: 5; filter: drop-shadow(0 3px 4px rgba(15,23,42,.25)); }
.tut-hand.h1 { animation: tutMoveTap 2.2s ease-in-out infinite; }
.tut-hand.hdrag { animation: tutMoveDrag 2.4s ease-in-out infinite; }
.tut-hand.hpinch-l { animation: tutPinchL 2.2s ease-in-out infinite; }
.tut-hand.hpinch-r { animation: tutPinchR 2.2s ease-in-out infinite; }
.tut-hand.hdbl { animation: tutDblTap 2s ease-in-out infinite; }
.tut-ring { position: absolute; width: 26px; height: 26px; border: 2px solid #2f6bff; border-radius: 50%; pointer-events: none; z-index: 4; animation: tutRing 2.2s ease-out infinite; opacity: 0; }
@keyframes tutMoveTap { 0%,100%{ transform: translate(210px, 68px) scale(1);} 35%{ transform: translate(196px, 52px) scale(.88);} 55%{ transform: translate(196px, 52px) scale(1);} }
@keyframes tutRing { 0%,30%{ opacity:0; transform: translate(200px,56px) scale(.4);} 45%{ opacity:.8;} 75%,100%{ opacity:0; transform: translate(200px,56px) scale(1.9);} }
@keyframes tutMoveDrag { 0%,15%{ transform: translate(90px, 26px);} 65%,80%{ transform: translate(210px, 76px);} 100%{ transform: translate(90px, 26px);} }
@keyframes tutPinchL { 0%,100%{ transform: translate(135px, 38px);} 50%{ transform: translate(85px, 38px);} }
@keyframes tutPinchR { 0%,100%{ transform: translate(240px, 72px);} 50%{ transform: translate(295px, 72px);} }
@keyframes tutDblTap { 0%,100%{ transform: translate(195px, 56px) scale(1);} 20%{ transform: translate(195px, 56px) scale(.85);} 30%{ transform: translate(195px, 56px) scale(1);} 42%{ transform: translate(195px, 56px) scale(.85);} 55%{ transform: translate(195px, 56px) scale(1);} }
.tut-live-rect { position: absolute; border: 1.5px dashed #2563eb; background: rgba(47,107,255,.12); pointer-events: none; }
.tut-desc { font-size: 12.5px; line-height: 1.55; margin: 8px 0 4px; color: var(--ink, #1f2937); }
.tut-hint { font-size: 11.5px; min-height: 18px; color: #64748b; margin-bottom: 8px; }
.tut-hint.ok { color: #16a34a; font-weight: 700; }
.tut-foot { display: flex; align-items: center; gap: 8px; }
.tut-foot .grow { flex: 1; }
.tut-prev { border: 0; background: transparent; color: #64748b; font-size: 12px; cursor: pointer; padding: 6px 8px; }
#tutRealTag { position: fixed; top: 108px; left: 50%; transform: translateX(-50%); background: #1d4ed8; color: #fff; font-size: 12px; font-weight: 600; padding: 6px 14px; border-radius: 999px; box-shadow: 0 6px 18px rgba(29,78,216,.3); z-index: 89; pointer-events: none; }
/* 第 5–8 步：直接圈出要点的真实控件（蓝框 + 手形 + 提示气泡），不挡鼠标，用户照样能点 */
#tutSpot, #tutSpotTag, #tutGuideHand { position: fixed; pointer-events: none; transition: left .12s ease, top .12s ease, width .12s ease, height .12s ease; }
#tutSpot { border: 2.5px solid #3b82f6; border-radius: 11px; box-shadow: 0 0 0 2px rgba(255,255,255,.95), 0 0 0 5px rgba(59,130,246,.55); animation: tutSpotPulse 1.1s ease-in-out infinite; }
@keyframes tutSpotPulse { 0%,100%{ box-shadow: 0 0 0 2px rgba(255,255,255,.95), 0 0 0 5px rgba(59,130,246,.60); } 50%{ box-shadow: 0 0 0 2px rgba(255,255,255,.95), 0 0 0 11px rgba(59,130,246,.16); } }
#tutSpotTag { transform: translateX(-50%); background: #2f6bff; color: #fff; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 999px; white-space: nowrap; box-shadow: 0 4px 12px rgba(47,107,255,.4); }
#tutGuideHand { width: 40px; height: 40px; filter: drop-shadow(0 3px 4px rgba(15,23,42,.3)); animation: tutGuideBob .9s ease-in-out infinite; }
@keyframes tutGuideBob { 0%,100%{ transform: translate(0,0); } 50%{ transform: translate(2px,-5px); } }
#tutSpot[hidden], #tutSpotTag[hidden], #tutGuideHand[hidden] { display: none !important; }
#tutCard.tut-strip { top: 118px; right: 14px; left: auto; bottom: auto; transform: none; width: 282px; padding: 10px 12px; }
#tutCard.tut-strip #tutStage { display: none !important; }
#tutCard.tut-strip .tut-bar { margin: 5px 0; }
#tutCard.tut-strip .tut-desc { font-size: 12px; margin: 4px 0 2px; }
#tutCard.tut-strip .tut-hint { margin-bottom: 4px; min-height: 15px; }
@media (max-width: 760px) {
  #tutCard.tut-strip { top: 58px; left: 8px; right: 8px; width: auto; padding: 8px 10px; }
  #tutCard.tut-strip .tut-prev { display: none; }
}
  #tutCard { bottom: 8px; padding: 10px 12px; max-height: 52vh; }
  #tutStage { height: 92px; }
  #tutStage.compact { height: 58px; }
  .tut-desc { font-size: 12px; margin: 6px 0 3px; }
}
</style>
</head>
<body>
<div class="app">
  <header class="app-top">
    <div class="brand">
      <div class="logo">
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v6c0 4.5-3 7.7-7 9-4-1.3-7-4.5-7-9V6l7-3z"/><path d="M9 12l2 2 4-4"/></svg>
      </div>
      <div>
        <h1>PDF 隐私打码工具<span class="nocap" title="扫描件是纯图片、没有文字层，会自动用本地 OCR 识别（离线运行、不联网）；识别不到时可手工框选">支持扫描件</span></h1>
        <p>真马赛克 · 全程本地零上传 · <span class="hint-draw">扫描件自动识别 · 也可手动框选</span></p>
      </div>
    </div>
    <div class="top-right">
      <div class="badge-local"><span class="dot"></span>本机运行 127.0.0.1，文件不出电脑</div>
      <div class="about-link" id="setBtn">设置</div>
      <div class="about-link" id="aboutBtn">关于</div>
      <div class="quit" id="quitBtn" title="关闭程序">退出</div>
    </div>
  </header>

  <main>
    <section class="drop-view" id="dropView">
      <div class="drop-card" id="dropCard">
        <div class="ico">
          <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#2f6bff" stroke-width="1.7"
               stroke-linecap="round" stroke-linejoin="round">
            <path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5z"/>
            <path d="M14 3v5h5"/><path d="M9 13h6"/><path d="M9 17h4"/>
          </svg>
        </div>
        <h2>把 PDF 拖到这里</h2>
        <p>自动识别手机号、身份证号、银行卡号、邮箱、姓名、座机、地址、出生日期、性别年龄</p>
        <button class="btn primary" id="pickBtn">选择 PDF 文件</button>
        <div style="margin-top:10px;display:flex;gap:8px;justify-content:center;flex-wrap:wrap">
          <button class="btn" id="tutDropBtn" type="button">新手引导（手形演示）</button>
          <button class="btn ghost" id="sampleDropBtn" type="button">打开两页示例 PDF</button>
        </div>
        <input type="file" id="fileInput" accept=".pdf,application/pdf" multiple hidden>
      </div>
      <div class="tips">
        <span>· 不上传服务器</span><span>· 原文不可还原</span><span>· 版面保持一致</span>
        <span>· 原文件不改动</span><span>· 保存位置可自定义</span><span>· 可一次选多份批量处理</span>
      </div>
      <div class="batch-box" id="batchBox" hidden></div>
      <div class="credit">
        <span>__CREDIT__</span>
        <span class="credit-url" id="footUrl" data-url="__URL__" title="点击复制原项目地址">原项目地址：__URLSHORT__</span>
        <span class="credit-url" id="footUrlGitee" data-url="__URLGITEE__" title="点击复制 Gitee 镜像地址">Gitee: __URLSHORT_GITEE__</span>
        <span class="credit-url" id="footSite" data-url="__SITE__" title="点击打开官网">官网: __SITE_SHORT__</span>
      </div>
    </section>

    <section class="work-view" id="workView" hidden>
      <aside class="side" id="sidePanel">
        <div class="file-card">
          <div class="file-ico">PDF</div>
          <div class="file-meta">
            <div class="file-name" id="fName">-</div>
            <div class="file-sub" id="fSub">-</div>
          </div>
          <button class="btn ghost btn-change" id="reupload" title="重新选择文件">换文件</button>
        </div>
        <div class="stats" id="stats" hidden></div>
        <div class="warn" id="scanWarn" hidden></div>
        <div class="side-tabs">
          <button class="side-tab active" data-tab="res"><span>结果</span><span class="cnt-pill" id="totalCnt">0</span></button>
          <button class="side-tab" data-tab="white"><span>白名单</span><span class="cnt-pill" id="whiteCnt">0</span></button>
          <button class="side-tab" data-tab="rep"><span>替换</span></button>
        </div>
        <div class="side-pane" id="paneRes">
          <div class="askbar" id="askBar" hidden></div>
          <div class="list-head">
            <span>识别结果 <b id="totalCnt2">0</b> 处</span>
            <span><button class="link" id="selAll">全选</button> / <button class="link" id="selNone">全不选</button></span>
          </div>
          <div class="search-wrap">
            <svg class="s-ico" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
            <input id="listSearch" placeholder="搜索已识别内容…" autocomplete="off">
          </div>
          <div class="catbar" id="catBar"></div>
          <div class="list" id="list"></div>
        </div>
        <div class="side-pane" id="paneWhite" hidden>
          <div class="white-bar" id="whiteBar">
            <div class="white-head">
              <span>不打码关键词</span>
              <button class="link" id="whiteClear">全部清空</button>
            </div>
            <div class="white-add">
              <input id="whiteInput" maxlength="64" placeholder="输入不想打码的词，如：某公司">
              <select id="whiteScope">
                <option value="doc">本文档</option>
                <option value="page">仅当页</option>
                <option value="global">全局</option>
              </select>
              <button class="tb-btn" id="whiteAddBtn">添加</button>
            </div>
            <div class="white-chips" id="whiteChips"></div>
          </div>
        </div>
        <div class="side-pane" id="paneRep" hidden>
          <div class="rep-bar" id="repBar">
            <div class="rep-head">
              <span>统一替换</span>
              <span class="rep-modes">
                <span class="rep-mode" data-m="off">打码</span>
                <span class="rep-mode" data-m="neutral">替换</span>
                <span class="rep-mode" data-m="placeholder">占位符</span>
              </span>
            </div>
            <div class="rep-add">
              <input id="repFrom" maxlength="64" placeholder="替换：原文，如：某姓名">
              <input id="repTo" maxlength="64" placeholder="改成为，如：张某某">
              <select id="repScopeSel">
                <option value="doc">仅本文档</option>
                <option value="global">全局</option>
              </select>
              <button class="tb-btn" id="repAddBtn">添加</button>
            </div>
            <div class="rep-chips" id="repChips"></div>
            <div class="rep-hint" data-en="Mask = mosaic/blur the text (default). Replace = neutral aliases: names become 甲某/乙某…, companies become A公司/A集团; other types stay masked. Placeholder = 〔人01〕/〔企01〕 codes for cross-reference without revealing meaning. Only names and company names are replaced.">打码：涂马赛克/模糊，原文不可读（默认）。替换：中性假名——姓名→甲某/乙某…，企业→A公司/A集团（其余类型继续打码）。占位符：〔人01〕/〔企01〕编号，便于对照不露原意。仅姓名与企业名称按所选模式替换。</div>
          </div>
        </div>
        <div class="repask" id="repAsk" hidden></div>
      </aside>

      <div class="viewer" id="viewer">
        <div class="toolbar" hidden></div>
        <div class="fs-topbar">
          <div id="fsTitle" style="font-size:13px;font-weight:650;">全屏查看与编辑 · 第 1 / 1 页 · Esc 退出</div>
          <button class="btn sm" id="fsExitBtn" style="background:#1E293B;border-color:#334155;color:#E2E8F0;">退出全屏 · Esc</button>
        </div>
        <div class="v-top-left">
          <button class="pill-icon-btn mobile-only" id="sideToggle" title="文件与识别结果">☰</button>
          <button class="pill-icon-btn style-chip style-entry-chip" id="styleTopBtn" title="打码效果（像素 / 模糊 / 擦色 / 圆点）">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.2"/><circle cx="10" cy="10" r="1.1" fill="currentColor"/><circle cx="14" cy="10" r="1.1" fill="currentColor"/><circle cx="10" cy="14" r="1.1" fill="currentColor"/><circle cx="14" cy="14" r="1.1" fill="currentColor"/></svg>
            <span id="styleTopLabel">像素</span><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>
          </button>
          <button class="pill-icon-btn" id="surnameChip" title="点击切换：默认只遮名字、保留姓氏">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.5-7 8-7s8 3 8 7"/></svg>
            <span id="surnameChipLabel">姓氏已遮</span>
          </button>
        </div>
        <div class="v-zoom zoom-pill" title="点百分比恢复整页适配">
          <button class="zoom-btn" id="zoomOut" title="缩小">−</button>
          <button class="zoom-val" id="zoomTxt" title="恢复整页适配">100%</button>
          <button class="zoom-btn" id="zoomIn" title="放大">+</button>
        </div>
        <div class="v-top-right">
          <button class="pill-icon-btn" id="hintTopBtn" title="鼠标与键盘操作提示">?</button>
          <button class="pill-icon-btn" id="fullBtn" title="全屏查看与编辑（Esc 退出）">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>
          </button>
        </div>
        <div class="v-hint-pop" id="hintTopPop" hidden>
          <h4><span>鼠标与快捷键</span><button class="link" id="hintClose" style="border:0;background:none;color:var(--accent);cursor:pointer">知道了</button></h4>
          <ul>
            <li>框选模式：左键按住拖出打码区域</li>
            <li>双击纸面方框：取消或恢复该处打码</li>
            <li>Ctrl + 滚轮（或触控板捏合）：缩放</li>
            <li>右键按住拖动（或选择模式左键拖动）：平移纸面</li>
          </ul>
        </div>
        <div class="canvas-wrap" id="canvasWrap">
          <img id="pageImg" alt="页面预览">
        </div>
        <button class="fs-exit" id="fsExit" title="退出全屏（Esc）">退出全屏 · Esc</button>
        <button class="page-side left" id="prevPageSide" hidden></button>
        <button class="page-side right" id="nextPageSide" hidden></button>
        <div class="page-float" id="pageFloat" hidden>
          <button id="prevPageBar">上一页</button><span class="pgnum" id="pgNum2">1 / 1</span><button id="nextPageBar">下一页</button>
        </div>
        <div class="oppo-d-wrap" id="oppoDSlot" style="position:absolute;left:0;right:0;bottom:70px;z-index:18;display:flex;justify-content:center;pointer-events:none;"></div>
        <div class="v-float" id="floatBar">
          <div class="fb-group">
            <button class="pg-btn" id="prevPage" title="上一页"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>
            <span class="pg-label" id="pgNum" title="本页页码与处数">1 / 1 · 本页 0</span>
            <button class="pg-btn" id="nextPage" title="下一页"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>
          </div>
          <span class="fb-sep"></span>
          <div class="fb-group">
            <button class="tool-b active" id="panBtn" title="查看：左键拖动平移纸面，双击方框取消或恢复打码">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V12m0 -1.5v-6a1.5 1.5 0 0 1 3 0V12m0 -1.5a1.5 1.5 0 0 1 3 0V13m0 -1a1.5 1.5 0 0 1 3 0v4.5c0 3.5-2.5 5.5-6 5.5h-1.5c-2 0-3.2-.8-4.5-2.5L5.5 15a1.6 1.6 0 0 1 2.5-2L10 15"/></svg><span>查看</span>
            </button>
            <button class="tool-b" id="drawBtn" title="按住鼠标拖出一个要打码的区域">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2" stroke-dasharray="4 3"/></svg><span>框选</span>
            </button>
            <button class="tool-b" id="eraseBtn" title="按住鼠标擦掉误框的一小块">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 20l-4-4a2 2 0 0 1 0-2.8L12.2 4a2 2 0 0 1 2.8 0l5 5a2 2 0 0 1 0 2.8L13 18.8H8.5M7 20h14M8.5 8.5l7 7"/></svg><span>橡皮</span>
            </button>
          </div>
          <span class="fb-sep"></span>
          <div class="fb-group">
            <button class="tool-b icon-only" id="undoBtn" title="撤销（Ctrl+Z）" disabled>
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3L4 8l5 5M4 8h10a6 6 0 0 1 0 12"/></svg>
            </button>
            <button class="tool-b icon-only" id="redoBtn" title="恢复（Ctrl+Y）" disabled>
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3l5 5-5 5M20 8H10a6 6 0 0 0 0 12"/></svg>
            </button>
          </div>
          <span class="fb-sep"></span>
          <label class="switch" title="查看效果（预览打码/替换后）；关闭可核对原始文字">
            <input type="checkbox" id="maskPreview" checked><span class="track"></span><span>效果预览</span>
          </label>
        </div>
      </div>
      </section>
  <div hidden style="display:none">
    <input type="checkbox" id="surnameChk"><select id="surnameScope"><option value="page">本页</option><option value="doc" selected>本文档</option><option value="global">全局设置</option></select><button id="styleBtn"></button>
  </div>
  </main>

  <div class="actionbar" id="actionBar" hidden>
    <div class="sum"><span class="sum-main">已选 <b id="selCount">0</b> 处 · 生成后原文将被永久打散</span><span class="sum-sub">共 <span id="sumTotal">0</span> 处 · 原 PDF 不改动</span></div>
    <div class="spacer"></div>
    <div class="act-right-like">
      <button class="btn" id="pageExportBtn">按页导出</button>
      <button class="btn" id="moreBtn">更多 ▾</button>
      <div class="more-pop" id="morePop" hidden>
        <button class="menu-item" id="mEffect"><span class="m-ic"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/></svg></span><span class="m-body"><span class="m-ttl">查看效果</span><span class="m-sub">渲染打码后的真实成品效果</span></span><span class="m-chev">›</span></button>
        <button class="menu-item" id="mHw"><span class="m-ic"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3l4 4L7 21H3v-4L17 3zM15 5l4 4"/></svg></span><span class="m-body"><span class="m-ttl">手写体增强<span class="m-tag">实验</span></span><span class="m-sub">下载小模型补扫手写内容</span></span><span class="m-chev">›</span></button>
        <button class="menu-item" id="mTut"><span class="m-ic"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V12m0 -1.5v-6a1.5 1.5 0 0 1 3 0V12m0 -1.5a1.5 1.5 0 0 1 3 0V13m0 -1a1.5 1.5 0 0 1 3 0v4.5c0 3.5-2.5 5.5-6 5.5h-1.5c-2 0-3.2-.8-4.5-2.5L5.5 15a1.6 1.6 0 0 1 2.5-2L10 15"/></svg></span><span class="m-body"><span class="m-ttl">新手教程与手势</span><span class="m-sub">带手形演示的分步跟做，可单步跳过</span></span><span class="m-chev">›</span></button>
        <div class="menu-divider"></div>
        <button class="menu-item" id="mReset"><span class="m-ic danger"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3L4 8l5 5M4 8h10a6 6 0 0 1 0 12"/></svg></span><span class="m-body"><span class="m-ttl danger">重置到初始状态</span><span class="m-sub">清除手动框与擦除，恢复全选</span></span><span class="m-chev">›</span></button>
      </div>
      <button class="btn primary" id="goBtn">生成打码 PDF</button>
    </div>
  </div>
</div>

<div id="tutRoot" hidden>
  <div id="tutRealTag" hidden></div>
  <div id="tutSpot" hidden></div>
  <div id="tutSpotTag" hidden></div>
  <div id="tutGuideHand" hidden></div>
  <div id="tutCard" role="region" aria-label="新手教程">
    <div class="tut-top">
      <span class="tut-pill" id="tutPill">第 1 / 8 步</span>
      <div class="tut-title" id="tutTitle">新手引导</div>
      <button class="tut-skip" id="tutSkip" type="button">跳过</button>
    </div>
    <div class="tut-bar"><i id="tutBarFill" style="width:12%"></i></div>
    <div id="tutStage"></div>
    <div class="tut-desc" id="tutDesc"></div>
    <div class="tut-hint" id="tutHint"></div>
    <div class="tut-foot">
      <button class="tut-prev" id="tutPrev" type="button">上一步</button>
      <span class="grow"></span>
      <button class="btn primary" id="tutNext" type="button" disabled>下一步</button>
    </div>
  </div>
</div>
<button id="resetBtn" hidden></button><button id="backBtn" hidden></button><button id="hwBtn" hidden></button>
<div class="overlay" id="overlay" hidden>
  <div class="jobp" id="jobPanel">
    <div class="jobhead">
      <div class="jobtitle" id="jobTitle">处理中…</div>
      <div class="jobpct" id="jobPct">0%</div>
    </div>
    <div class="jobpage" id="jobPage">正在准备…</div>
    <div class="barrow"><span id="jobPageLabel">本页进度</span>
      <div class="bar"><i id="jobBarPage"></i></div><b id="jobPagePct">0%</b></div>
    <div class="barrow strong"><span id="jobAllLabel">总进度</span>
      <div class="bar"><i id="jobBarAll"></i></div><b id="jobAllPct">0%</b></div>
    <div class="jobbtns">
      <button class="jbtn primary" id="jobPause">暂停</button>
      <button class="jbtn stop" id="jobStop">停止</button>
    </div>
  </div>
</div>
<div class="toast" id="toast"></div>

<div class="about-mask" id="aboutMask" hidden>
  <div class="about-box">
    <h3>PDF 隐私打码工具</h3>
    <div class="ver">版本 __VERSION__ · <span id="verNote">本地处理 · 不上传文件</span></div>
    <dl>
      <dt>指导作者</dt><dd>__AUTHOR__。<br>需求、识别规则的设计、验收测试全部由本人完成。</dd>
      <dt>开发</dt><dd>__DEVELOPER__<br><span data-en-html='Note: All code of this application is written by AI using Tencent WorkBuddy; model usage and change history are documented in AI-MODELS.md.'>说明：本应用代码全程由 AI 编写，具体使用腾讯 WorkBuddy；模型使用与变更记录见 AI-MODELS.md。</span><br>
        <button class="btn" id="aboutModelLink" style="margin-top:6px" type="button">查看模型使用与变更记录</button></dd>
      <dt>开源协议</dt><dd>__LICENSE__</dd>
      <dt data-en-html='Copyright &amp; contributions'>版权与贡献</dt><dd data-en-html='Copyright is held solely by the project owner. Default license AGPL-3.0-or-later. External contributions are accepted only as small patches that do not involve copyright assignment (submitting grants a license, not co-authorship). See COPYRIGHT.md / CONTRIBUTING.md in the repository.'>版权归项目所有者单独所有；默认 AGPL-3.0-or-later；外部贡献只接受不涉及版权转让的小补丁（提交即授权、不成为共同版权人），详见仓库 COPYRIGHT.md / CONTRIBUTING.md。</dd>
      <dt>原项目地址</dt><dd class="url" id="aboutUrl" data-url="__URL__" title="点击复制">__URL__</dd>
      <dt>Gitee 镜像</dt><dd class="url" id="aboutUrlGitee" data-url="__URLGITEE__" title="点击复制">__URLGITEE__</dd>
      <dt data-en-html='More mirrors'>更多镜像</dt><dd>
        <details class="about-mirrors">
          <summary data-en-html='CNB / AtomGit mirrors'>CNB / AtomGit 镜像仓库</summary>
          <div class="mirror-row"><span class="mirror-name">CNB</span><span class="mirror-url" id="aboutUrlCnb" data-url="__URLCNB__" title="点击复制">__URLCNB__</span></div>
          <div class="mirror-row"><span class="mirror-name">AtomGit</span><span class="mirror-url" id="aboutUrlAtomgit" data-url="__URLATOMGIT__" title="点击复制">__URLATOMGIT__</span></div>
        </details>
      </dd>
      <dt>官方网站</dt><dd class="url site" id="aboutSite" data-url="__SITE__" title="点击打开官网">__SITE_SHORT__</dd>
    </dl>
    <p class="about-note" data-en-html='<b>Maintenance:</b> Updates are currently frequent and will slow down once the project stabilises. Replies may be slow — please don’t expect instant answers. All the code is public: if something doesn’t work for you, feel free to fix it or keep building on it. Commercial use is fine too — no fee, no need to ask me, just follow the three points below.'>
      <b>关于维护：</b>近期更新较频繁，待功能稳定后会放缓；回复可能不及时，别指望秒回。
      代码全部公开，修不动的地方欢迎你自己改、自己接着用；
      商用也行，不用付钱也不用问我，照下面三条做就可以。
    </p>
    <div class="about-rule" data-en-html='<b>Forks / commercial use: three requirements</b><ol><li>Keep the credit <em>Advisor: __AUTHOR__</em> and the developer line, unmodified.</li><li>Show the <em>upstream URL</em> where users can see it — the line just above in this window counts.</li><li>Modified builds must state: “Based on that project, not released by the original author.”</li></ol><p class="rule-foot">The above is the additional term under AGPL-3.0 section 7(b); the full text is in <code>ADDITIONAL-TERMS.md</code>. The license itself also requires you to publish the modified source and, for network services, offer that source to users. The program name and icon are not licensed — rename before republishing.</p>'>
      <b>二次开发 / 商用：三条硬要求</b>
      <ol>
        <li>保留署名 <em>指导作者：__AUTHOR__</em> 与开发者信息，不得删改。</li>
        <li>在程序里标注<em>原项目地址</em>，让使用者看得见——本窗口上方那行就是。</li>
        <li>改动过的版本必须注明「本程序基于该地址修改，非原作者发布」。</li>
      </ol>
      <p class="rule-foot">
        以上依据 AGPL-3.0 第 7 条(b) 附加条款，全文见开源包 <code>ADDITIONAL-TERMS.md</code>。
        另外协议本身要求：修改后的源码也要一并开放，网络服务须向使用者提供源码。
        程序名称与图标不在授权范围内，二次发布请改名。
      </p>
    </div>
    <div class="about-feedback" data-en-html='<b>Detection off? Feedback is welcome</b><p>Real samples are worth far more than test sets or AI-made examples — a plain description (document type + what went wrong) already helps. Before/after screenshots are fine; if you can, add a redacted single page or crop (mosaic or black boxes over names, ID numbers, addresses). Never upload an unredacted original or a whole file; use “Mr./Ms. X” or placeholders instead of real names. GitHub and Gitee Issues are both open — pick the “recognition feedback” template and fill the three lines. Scope note: personal names, phone numbers, ID / bank card numbers, emails, dates of birth and addresses are detected automatically; organisation names are not — draw a box manually if you need them masked. There is no form or upload button in the app; it never sends any file.</p>'>
      <b>识别不准？欢迎反馈</b>
      <p>真实样本比测试集 / AI 生成样例更有价值，只描述问题也有用（文档类型 + 出错现象）。可附处理前后对比截图；愿意时再附脱敏后的单页 / 局部页面（马赛克或纯黑块遮住姓名、证件号、地址）。不要传未脱敏原件或整份文件；所有反馈不出现真实姓名，统一用「某先生 / 某女士」或占位符。GitHub / Gitee 的 Issues 都开着，选「识别不准反馈」模板按三行填写即可。识别范围：个人姓名、电话、证件号 / 银行卡号、邮箱、出生日期、地址会自动识别；机构名不自动识别，需要时请手动框选。程序内没有反馈表单、没有上传按钮，不会发送任何文件。</p>
    </div>
    <div class="about-thanks">
      <b>如果这个工具帮到了你</b>
      <p data-en-html='It started as a small side project, and I am glad it is useful. Buying me a milk tea would make my day — completely optional. The app stays free and fully featured either way.'>本来就是顺手做的小工具，能派上用场就挺好。
      完全自愿，不打赏也一样免费、功能不缺。</p>
      <div class="about-star">
        <div class="about-star-txt">
          <b>星标仓库 = 最好的支持</b>
          <span data-en-html='No money needed — starring the repo helps others find it and keeps me motivated.'>不想花钱也没关系，点一颗 Star 就是最好的支持：别人搜得到，我才更有动力维护。</span>
        </div>
        <button class="btn" id="aboutStar">去点 Star</button>
      </div>
      <div class="thanks-cap">国内用户：微信扫码，请我喝杯奶茶（金额随意）</div>
      <img id="thanksQr" src="data:image/png;base64,__THANKS__" alt="赞赏码">
      <div class="thanks-cap">点下面的按钮保存这张码</div>
      <div class="thanks-save-row"><button class="btn" id="thanksSave">保存赞赏码</button></div>
    </div>
    <div class="about-actions" style="flex-wrap:wrap">
      <button class="btn" id="aboutTutBtn">新手教程与手势</button>
      <button class="btn" id="aboutSampleBtn">示例 PDF</button>
      <button class="btn" id="aboutLicBtn">第三方开源组件与许可</button>
      <button class="btn" id="aboutLogBtn">查看运行日志</button>
      <button class="btn primary" id="aboutOk">知道了</button>
    </div>
  </div>
</div>

<!-- 第三方开源组件与许可全文（随包携带 THIRD-PARTY-LICENSES.txt） -->
<div class="modal-mask" id="licMask" hidden>
  <div class="modal" style="width:min(760px,100%)">
    <h3>第三方开源组件与许可</h3>
    <p class="sub">本软件使用了下列开源组件，以下为随安装包一并分发的完整许可与版权声明（THIRD-PARTY-LICENSES.txt）。</p>
    <pre class="lic-box" id="licText">读取中…</pre>
    <div class="modal-actions">
      <button class="btn primary" id="licOk">关闭</button>
    </div>
  </div>
</div>

<!-- ---------- 运行日志 ---------- -->
<!-- 首次运行：快捷方式询问（只问一次，之后更新不再问） -->
<div class="modal-mask" id="scMask" hidden>
  <div class="modal sc-modal">
    <h3 id="scTitle">要创建快捷方式吗？</h3>
    <p class="sub" id="scSub">以后从桌面或开始菜单就能直接打开，不用再翻到下载目录找这个 exe。只问这一次，之后更新不会再问。</p>
    <label class="chk"><input type="checkbox" id="scDesktop" checked><span><b>桌面快捷方式</b><br>放在桌面上，双击就能用（默认勾选）</span></label>
    <label class="chk"><input type="checkbox" id="scMenu" checked><span><b>开始菜单快捷方式</b><br>在开始菜单里能搜到，也可以固定到任务栏</span></label>
    <div class="modal-note">两个都不勾也可以，程序照常能用。以后想补，删掉设置文件再启动一次就会重新问。</div>
    <div class="modal-actions">
      <button class="btn" id="scSkip">都不用</button>
      <button class="btn primary" id="scOk">创建快捷方式</button>
    </div>
  </div>
</div>

<div class="modal-mask" id="logMask" hidden>  <div class="modal log-modal">
    <h3>运行日志</h3>
    <p class="sub">记录应用的运行过程，崩溃时能留下现场。日志只记事件，不记录 PDF 内容、文件名、证件号等隐私。</p>
    <div class="seg log-tabs" id="logTabs">
      <button class="seg-btn on" data-logtab="session">本次打开</button>
      <button class="seg-btn" data-logtab="day">按日期</button>
      <button class="seg-btn" data-logtab="time">精确定位</button>
    </div>
    <div class="log-ctrl" id="logDayRow" hidden>
      <label>选择日期</label>
      <select id="logDaySel"></select>
    </div>
    <div class="log-ctrl" id="logTimeRow" hidden>
      <label>从那刻起</label>
      <input type="date" id="logDate">
      <input type="time" id="logTime" value="00:00">
    </div>
    <pre class="log-box" id="logBox" data-empty="（这一段没有日志）"></pre>
    <div class="log-actions">
      <button class="btn" id="logRefresh">刷新</button>
      <button class="btn" id="logCopy">一键复制</button>
      <button class="btn" id="logSave">保存为 TXT</button>
      <button class="btn danger" id="logClear">清除日志…</button>
    </div>

    <div class="log-fb">
      <h4>遇到问题？去开源平台反馈</h4>
      <p>贴日志前，请把下面这些说清楚，作者才定位得到：</p>
      <ol>
        <li>版本号：<code id="fbVer">—</code>；机型与系统：<code id="fbOs">—</code></li>
        <li>发生了什么，一句话说清。</li>
        <li>复现步骤：① 打开 <code>…</code> ② 点开 <code>…</code> ③ 结果是 <code>…</code></li>
        <li>实际看到的 <code>…</code> / 你预期的 <code>…</code></li>
        <li>把上面的日志粘贴进 issue，或把导出的 TXT 传上去。</li>
      </ol>
      <div class="log-tpl" id="fbTpl"></div>
      <div class="log-fb-links">
        <button class="btn" id="logCopyTpl">复制反馈模板</button>
        <button class="btn" id="fbGithub">去 GitHub 提 issue</button>
        <button class="btn" id="fbGitee">去 Gitee 提 issue</button>
      </div>
    </div>

    <div class="modal-actions"><button class="btn primary" id="logOk">关闭</button></div>
  </div>
</div>

<!-- 清除日志：第一步，选日期范围 -->
<div class="modal-mask" id="logClearMask" hidden>
  <div class="modal">
    <h3>清除日志</h3>
    <p class="sub">选定要删除的日期范围。只删这个区间内的日志文件，区间外的不动。</p>
    <div class="log-ctrl">
      <label>从</label><input type="date" id="clearStart">
      <label>到</label><input type="date" id="clearEnd">
    </div>
    <div class="modal-note" id="clearPreview">—</div>
    <div class="modal-actions">
      <button class="btn" id="clearCancel">取消</button>
      <button class="btn danger" id="clearNext">下一步</button>
    </div>
  </div>
</div>

<!-- 清除日志：第二步，最终确认 -->
<div class="modal-mask" id="logConfirmMask" hidden>
  <div class="modal">
    <h3>再确认一次</h3>
    <p class="sub" id="confirmText">—</p>
    <div class="modal-note">删除后无法恢复。</div>
    <div class="modal-actions">
      <button class="btn" id="confirmNo">再想想</button>
      <button class="btn danger" id="confirmYes">确认删除</button>
    </div>
  </div>
</div>

<div class="modal-mask" id="autoUpdMask" hidden>
  <div class="modal auto-upd">
    <div class="au-head">
      <h3 id="autoUpdTitle">正在检查更新</h3>
      <button class="au-later" id="autoUpdClose" type="button">以后再说</button>
    </div>
    <div class="au-body" id="autoUpdBody">
    <div class="au-topline" id="autoUpdTopline" hidden>
      <span class="au-badge" id="autoUpdBadge" hidden></span>
      <span class="au-src" id="autoUpdSrc"></span>
    </div>
    <p class="sub" id="autoUpdText"></p>
    <div class="au-diff" id="autoUpdVp" hidden>
      <div class="au-diff-l1" id="autoUpdVpMeta"></div>
      <div class="au-diff-l2" id="autoUpdVpTip"></div>
    </div>
    <div class="au-frame" id="autoUpdVpBox" hidden>
      <div class="au-ver-badge" id="autoUpdVpBadge"></div>
      <button type="button" class="au-arrow left" id="autoUpdVpPrev" aria-label="更早版本">‹</button>
      <div class="au-frame-body" id="autoUpdVpBody"></div>
      <button type="button" class="au-arrow right" id="autoUpdVpNext" aria-label="更新版本">›</button>
    </div>
    <div class="au-goal" id="autoUpdVpGoal" hidden></div>
    <div class="au-mini" id="autoUpdMini" hidden>
      <span class="au-goal-inline" id="autoUpdGoalInline"></span>
      <a href="javascript:void(0)" id="autoUpdCopy">复制链接</a>
    </div>
    <div class="au-spin" id="autoUpdSpin" hidden><i></i><span id="autoUpdSpinText"></span></div>
    <div class="au-url" id="autoUpdUrl" hidden></div>
    </div>
    <div class="au-acts" id="autoUpdActs" hidden></div>
  </div>
</div>

<div class="modal-mask" id="styleMask" hidden>
  <div class="modal style-panel">
    <h3>打码效果</h3>
    <p class="sub">导出和预览都会用这种效果。四种都是把原像素直接改写，保存后不可还原。</p>
    <div class="style-row" id="styleRow"></div>
    <div class="modal-note">默认是像素（传统马赛克）。换效果只影响打码区域的样子，不会移动位置、也不会改动其他内容。</div>
    <div class="modal-actions">
      <button class="btn ghost" id="styleCancel">取消</button>
      <button class="btn primary" id="styleOk">确定</button>
    </div>
  </div>
</div>

<div class="modal-mask" id="saveMask" hidden>
  <div class="modal">
    <h3>选择保存位置</h3>
    <p class="sub" id="saveSub">打码后的 PDF 会存到这个文件夹，原文件不会被改动。</p>
    <label class="field-label">保存到</label>
    <div class="path-row">
      <input class="path-input" id="savePath" spellcheck="false" placeholder="点右侧「浏览」选一个文件夹">
      <button class="btn" id="saveBrowse">浏览…</button>
    </div>
    <label class="chk"><input type="checkbox" id="optRemember"><span><b>下次默认使用这个路径</b>　以后打开就停在这个文件夹</span></label>
    <label class="chk"><input type="checkbox" id="optNoAsk"><span><b>不再询问</b>　以后直接存到这里，不再弹这个窗口</span></label>
    <div class="modal-note">两个勾选随时能在右上角<em>「设置」</em>里改。都不勾也没关系，下次还会再问一次。</div>
    <div class="modal-actions">
      <button class="btn ghost" id="saveCancel">取消</button>
      <button class="btn primary" id="saveOk">确定</button>
    </div>
  </div>
</div>

<div class="modal-mask" id="pageExpMask" hidden>
  <div class="modal page-exp">
    <h3>按页导出</h3>
    <p class="sub">点缩略图选页，右上角的小数字就是导出顺序（先点 3 再点 1，就是 3、1）。只导一两页、或整份重排都可以。</p>
    <div class="px-bar">
      <span class="px-count" id="pxCount">共 0 页 · 已选 0 页</span>
      <div class="spacer"></div>
      <button class="btn tiny" id="pxAll">全选</button>
      <button class="btn tiny" id="pxRev">倒序</button>
      <button class="btn tiny" id="pxNone">清空</button>
    </div>
    <div class="px-grid" id="pxGrid"></div>
    <label class="field-label">导出方式</label>
    <div class="seg" id="pxModeSeg">
      <button class="seg-btn on" data-pxmode="0">合并成一个 PDF</button>
      <button class="seg-btn" data-pxmode="1">每页一个 PDF</button>
      <button class="seg-btn" data-pxmode="2">每页一张图片</button>
    </div>
    <div id="pxFmtWrap" hidden>
      <label class="field-label">图片格式</label>
      <div class="seg" id="pxFmtSeg">
        <button class="seg-btn on" data-pxfmt="0">PNG 无损</button>
        <button class="seg-btn" data-pxfmt="1">JPG 小体积</button>
      </div>
    </div>
    <div class="modal-note" id="pxNote">还没有选择页面，先点上面的缩略图。</div>
    <div class="modal-actions">
      <button class="btn ghost" id="pxCancel">取消</button>
      <button class="btn primary" id="pxOk" disabled>导出</button>
    </div>
  </div>
</div>

<div class="modal-mask" id="hwMask" hidden>
  <div class="modal page-exp" style="width:min(660px,100%)">
    <h3>手写体增强（实验）</h3>
    <p class="sub" id="hwIntro">首次使用需下载手写增强模型包；实验功能，准确率有限，认不出的手写仍可手动框选。</p>
    <div class="modal-note" id="hwInfo"></div>
    <div id="hwDlWrap" hidden style="margin-top:12px">
      <div class="barrow"><span>模型下载</span>
        <div class="bar"><i id="hwBar"></i></div><b id="hwPct">0%</b></div>
      <div class="modal-note" id="hwDlNote"></div>
    </div>
    <div id="hwChoose" hidden style="margin-top:12px">
      <label class="field-label">扫描范围</label>
      <div class="seg" id="hwScopeSeg">
        <button class="seg-btn on" data-hwscope="all">全部页面</button>
        <button class="seg-btn" data-hwscope="pick">自选页面</button>
      </div>
      <div id="hwPickWrap" hidden style="margin-top:10px">
        <div class="px-bar">
          <span class="px-count" id="hwCount">已选 0 页</span>
          <div class="spacer"></div>
          <button class="btn tiny" id="hwAll">全选</button>
          <button class="btn tiny" id="hwNone">清空</button>
        </div>
        <div class="px-grid" id="hwGrid" style="max-height:44vh"></div>
      </div>
      <div class="modal-note" style="margin-top:12px">只追加新命中（清单标注「手写」），不会删除或重复已有结果；撤销可整批撤回，橡皮擦、双击取消、手动框选照常可用。</div>
    </div>
    <div class="modal-actions">
      <button class="btn ghost" id="hwCancel">取消</button>
      <button class="btn primary" id="hwDownload" hidden>下载并继续</button>
      <button class="btn primary" id="hwStart" hidden>开始扫描</button>
    </div>
  </div>
</div>

<div class="modal-mask" id="setMask" hidden>
  <div class="modal">
    <h3>设置</h3>
    <p class="sub">默认保存位置就是打码文件存放的地方。留空则自动跟随原 PDF 所在的文件夹。</p>
    <label class="field-label">默认保存位置</label>
    <div class="path-row">
      <input class="path-input" id="setPath" spellcheck="false" placeholder="留空 = 跟随原 PDF 所在文件夹">
      <button class="btn" id="setBrowse">浏览…</button>
    </div>
    <label class="chk"><input type="checkbox" id="setAsk"><span><b>每次生成前，先问我保存到哪里</b>　最稳妥，不会存到想不到的地方</span></label>
    <div class="modal-note">
      取消上面那个勾选，程序就会一路静默保存到这里的文件夹，不再弹窗。<br>
      无论怎么设置，原 PDF 都只会被读取，不会被改动或删除。
    </div>

    <div class="set-sec">
      <label class="field-label">姓名打码范围</label>
      <label class="chk"><input type="checkbox" id="setSurname"><span><b>姓氏也一起打码</b>　默认只遮名字、保留姓氏；勾上后连姓氏一起遮，下次打开新文件仍按这个来</span></label>
      <div class="modal-note" style="margin-top:6px">工作区工具栏上也有同一个开关，改哪边都会同步到当前文档和以后打开的文件。</div>
    </div>

    <div class="set-sec">
      <label class="field-label">界面语言</label>
      <div class="seg" id="langSeg">
        <button class="seg-btn" data-lang="zh">中文</button>
        <button class="seg-btn" data-lang="en">English</button>
      </div>
    </div>

    <div class="set-sec">
      <label class="field-label">哪些类型要先问我</label>
      <div class="modal-note" style="margin-top:0">勾上的类型，识别后默认<b>不打码</b>，由你在结果里确认后再打码。年龄、性别排在最前。</div>
      <div class="askchips" id="askTypeChips"></div>
    </div>

    <div class="set-sec">
      <label class="field-label">更新检查方式</label>
      <div class="seg" id="updModeSeg">
        <button class="seg-btn" data-updmode="auto">自动检查（启动时）</button>
        <button class="seg-btn" data-updmode="manual">手动检查</button>
      </div>
      <div class="modal-note" style="margin-top:8px">自动：每次启动在后台静默查一次，没有网络就不响。手动：只有你点下面的「检查更新」才联网。</div>

      <label class="field-label" style="margin-top:14px">更新源</label>
      <div class="seg" id="updSrcSeg">
        <button class="seg-btn" data-updsrc="auto">自动（按规则）</button>
        <button class="seg-btn" data-updsrc="gitee">Gitee</button>
        <button class="seg-btn" data-updsrc="cnb">CNB</button>
        <button class="seg-btn" data-updsrc="atomgit">AtomGit</button>
        <button class="seg-btn" data-updsrc="github">GitHub</button>
      </div>
      <div class="modal-note" style="margin-top:8px">默认「自动」：按系统语言、地区、时区、IP 归属四项综合评分（国内优先 Gitee，明显在海外才优先 GitHub），更新检查与下载按 Gitee → CNB → AtomGit → GitHub（海外自动为 GitHub → Gitee → CNB → AtomGit）依次回退。也可以点上面按钮强制先用某个源；该源连不上时仍按顺序再试其它源，并在结果里写明实际用的是哪个源。点一下立即生效。</div>
    </div>

    <div class="set-sec">
      <label class="field-label">版本与更新</label>
      <div class="ver-row">
        <span class="ver-cur"><span id="verLabel1">当前版本</span> v<b id="curVer">__VERSION__</b> ·
          <span id="verLabel2">仓库最新</span> <b id="latestVer">—</b></span>
        <button class="btn" id="checkBtn">检查更新</button>
      </div>
      <div class="modal-note" style="margin-top:8px">开着「自动检查」时启动会静默查一次；关掉后只有点这里才会联网。查到的更新来自上面选定的源。</div>
      <div class="upd-box" id="updBox" hidden>
        <div id="updText"></div>
        <div class="vp" id="updVp" hidden>
          <div class="vp-h"><span id="updVpMeta"></span><span id="updVpTip"></span></div>
          <div class="vp-body" id="updVpBody"></div>
          <div class="vp-nav">
            <button type="button" id="updVpPrev"></button>
            <span class="vp-pos" id="updVpPos"></span>
            <button type="button" id="updVpNext"></button>
          </div>
          <div class="vp-goal" id="updVpGoal"></div>
        </div>
        <div class="brief" id="updBrief" hidden></div>
        <div class="notes" id="updNotes" hidden></div>
        <div class="more" id="updMore" hidden><a id="updMoreLink"></a></div>
        <div class="upd-detail" id="updDetail" hidden></div>
        <div class="upd-url" id="updUrl" hidden></div>
        <div class="upd-actions" id="updActions" hidden>
          <button class="btn primary" id="updOpen">用浏览器打开下载</button>
          <button class="btn" id="updCopy">复制链接</button>
          <button class="btn" id="updLocal" hidden>用已下载的新版替换并重启</button>
          <button class="btn" id="updSkip" hidden>这个版本先不提示</button>
        </div>
        <div class="upd-help" id="updHelp" hidden></div>
      </div>
    </div>

    <div class="set-sec">
      <label class="field-label">运行日志</label>
      <div class="ver-row">
        <span class="ver-cur">保留最近 <b>365</b> 天 · 当前占用 <b id="logSize">—</b></span>
        <button class="btn" id="setLogBtn">查看日志</button>
      </div>
      <div class="modal-note" style="margin-top:8px">打开应用即在后台记录运行过程，崩溃时会留下现场。日志只记事件，不含 PDF 内容、文件名或证件号。遇到问题时导出给作者看，定位会快很多。</div>
    </div>

    <div class="set-sec">
      <label class="field-label">文档与帮助（从「更多」菜单收纳至此）</label>
      <div class="ver-row" style="gap:8px;flex-wrap:wrap">
        <button type="button" class="btn" id="setSampleBtn">打开示例 PDF</button>
        <button type="button" class="btn" id="setBackBtn">重新选择文件</button>
        <button type="button" class="btn" id="setTutBtn">新手教程与手势</button>
      </div>
      <div class="modal-note" style="margin-top:8px">示例为两页虚构数据，不触碰真实资料；教程也保留在「更多」菜单里，单步可点「跳过本步」。</div>
    </div>

    <div class="modal-actions">
      <button class="btn ghost" id="setReset">恢复默认</button>
      <button class="btn primary" id="setOk">保存</button>
    </div>
  </div>
</div>

<script>
const TOKEN = "__TOKEN__";
const BOOT = __BOOT__;
const S = {docId:null, doc:null, name:'', pages:[], findings:[], sel:new Set(), page:0, zoom:1.2,
           mask:true, maskStyle:'pixel', drawing:false, mode:'pan', erasers:{}, hi:null,
           scanned:[], ocrPages:[], ocrReady:false, outDir:'', stats:null, size:0,
           /* 编辑历史：撤销 / 恢复 / 重置
              快照只存「这次任务里用户改了什么」——勾选集合、擦除区、手动框。
              自动识别的结果本身不动，所以「重置」回到的就是自动打码完成那一刻。 */
           hist:[], fut:[], scope:'all', catsOff:new Set(), manualOff:new Set(), fsZoom:0,
           pending:[], docWhite:[], whiteGlobal:[], search:''};

/* 工作区里还开着文件时，关标签页 / 刷新前先让浏览器问一句。
   浏览器只允许这一种拦截方式，文案由浏览器决定（改不了），但足以避免
   「手一滑关掉，刚框好的选区全没了」——安卓端有对应的离开确认窗口。 */
window.addEventListener('beforeunload', e => {
  if (!S.docId) return;
  e.preventDefault();
  e.returnValue = '';
});

const $ = id => document.getElementById(id);

/* ---------- 中英双语 ----------
   静态文字按「原文」查表替换（含 title / placeholder / alt），
   动态提示走 T(中文, English)。切换立即生效，不用重启。 */
let LANG = 'zh';
const DICT = {
  '设置':'Settings', '关于':'About', '退出':'Quit',
  '手动框选':'Manual box', '橡皮擦':'Eraser',
  '打码效果':'Mask style', '像素':'Pixel', '模糊':'Blur', '擦色':'Smear', '圆点':'Dots',
  '选择打码效果：像素 / 模糊 / 擦色 / 圆点':'Choose a mask style: pixel / blur / smear / dots',
  '导出和预览都会用这种效果。四种都是把原像素直接改写，保存后不可还原。':
    'Both preview and export use this style. All four rewrite the original pixels; once saved it cannot be undone.',
  '默认是像素（传统马赛克）。换效果只影响打码区域的样子，不会移动位置、也不会改动其他内容。':
    'Pixel (classic mosaic) is the default. Switching only changes how masked areas look — positions and everything else stay the same.',
  '打码效果已切换：':'Mask style set to ',
  '姓氏也打码':'Mask surname too',
  '姓氏也一起打码了':'Surnames are masked too',
  '已恢复：只遮名字、保留姓氏':'Reverted: given name only, surname kept',
  '设置没能保存':'Setting was not saved',
  '切换失败':'Switch failed',
  '按住鼠标拖出一个要打码的区域':'Hold and drag to mark an area to mask',
  '按住鼠标擦掉误框的一小块，旁边该打码的内容不受影响':
    'Hold and drag to erase a small mis-boxed patch; nearby masks stay',
  'PDF 隐私打码工具':'PDF Privacy Masker',
  '支持扫描件':'Scans supported',  '真马赛克 · 全程本地零上传 · ':'Real mosaic · 100% local · ',
  '扫描件自动识别 · 也可手动框选':'scans read automatically · manual box too',
  '本机运行 127.0.0.1，文件不出电脑':'Local 127.0.0.1 — files never leave your PC',
  '把 PDF 拖到这里':'Drop a PDF here',
  '自动识别手机号、身份证号、银行卡号、邮箱、姓名、座机、地址、出生日期、性别年龄':
    'Detects phone numbers, ID numbers, bank cards, emails, names, landlines, addresses, birth dates, gender and age',
  '选择 PDF 文件':'Choose a PDF',
  '· 不上传服务器':'· No uploads', '· 原文不可还原':'· Text unrecoverable',
  '· 版面保持一致':'· Layout kept', '· 原文件不改动':'· Original untouched',
  '· 保存位置可自定义':'· Choose where to save',
  '换':'Swap', '识别结果 ':'Detected ', ' 处':' items',
  '全选':'All', '全不选':'None',
  '按页导出':'Export pages',
  '点缩略图选页，右上角的小数字就是导出顺序（先点 3 再点 1，就是 3、1）。只导一两页、或整份重排都可以。':
    'Click previews to pick pages; the small number at the top right is the export order (tap 3 then 1 → 3, 1). Export one page, two, or reorder the whole file.',
  '倒序':'Reverse', '清空':'Clear',
  '导出方式':'Export as',
  '合并成一个 PDF':'Merge into one PDF', '每页一个 PDF':'One PDF per page', '每页一张图片':'One image per page',
  '图片格式':'Image format', 'PNG 无损':'PNG (lossless)', 'JPG 小体积':'JPG (smaller)',
  '还没有选择页面，先点上面的缩略图。':'No page picked yet — click a preview above.',
  '导出':'Export',
  '框选手动打码':'Draw a box',
  '拖动框选 · 双击取消 · Ctrl+滚轮缩放 · 右键平移':'Drag to box · double-click to mute · Ctrl+wheel zoom · right-drag to pan',
  '预览打码效果':'Preview mosaic',
  '已选 ':'Selected ', ' 处 · 生成后原文将被永久打散':' items · text will be destroyed for good',
  '重新选择文件':'Choose another file', '生成打码 PDF':'Generate masked PDF',
  '处理中…':'Working…',
  '指导作者':'Advisor', '开发':'Built by', '开源协议':'License', '原项目地址':'Upstream',
  '模型版本说明':'Model version note',
  '查看模型使用与变更记录':'Model usage & change log',
  '第三方开源组件与许可':'Third-party open-source licenses',
  '本软件使用了下列开源组件，以下为随安装包一并分发的完整许可与版权声明（THIRD-PARTY-LICENSES.txt）。':
    'This software uses the open-source components below. The complete license and copyright notices distributed with the installer (THIRD-PARTY-LICENSES.txt) follow.',
  '关闭':'Close','读取中…':'Loading…','许可文件读取失败：':'Failed to read license file: ',
  'Gitee 镜像':'Gitee mirror',
  '本地处理 · 不上传文件':'runs locally · no file uploads',
  '腾讯 WorkBuddy':'Tencent WorkBuddy',
  '需求、识别规则的设计、验收测试全部由本人完成。':
    'Requirements, detection rule design and acceptance testing were all done by the author.',
  '如果这个工具帮到了你':'If this tool helped you',
  '本来就是顺手做的小工具，能派上用场就挺好。要是你愿意请我喝杯奶茶，我会挺开心——':
    'It started as a small side project, and I am glad it is useful. If you feel like buying me a milk tea, that would make my day —',
  '完全自愿，不打赏也一样免费、功能不缺。':
    'completely optional. The app stays free and fully featured either way.',
  '微信扫码 · 金额随意 · 点下面的按钮保存图片':'Scan in WeChat · any amount · use the button below to save',
  '保存赞赏码':'Save the tip QR',
  '去点 Star':'Star it',
  '星标仓库 = 最好的支持':'A star is the best support',
  '国内用户：微信扫码，请我喝杯奶茶（金额随意）':'In China? Scan in WeChat to buy me a milk tea (any amount)',
  '点下面的按钮保存这张码':'Use the button below to save this code',
  '赞赏码':'Tip QR code', '知道了':'Got it', '点击复制':'Click to copy',
  '点击复制原项目地址':'Click to copy the upstream URL',
  '选择保存位置':'Choose a folder', '打码后的 PDF 会存到这个文件夹，原文件不会被改动。':
    'The masked PDF goes into this folder; the original is never modified.',
  '保存到':'Save to', '点右侧「浏览」选一个文件夹':'Pick a folder with “Browse”',
  '浏览…':'Browse…', '下次默认使用这个路径':'Remember this folder',
  '不再询问':'Don\'t ask again',
  '以后打开就停在这个文件夹':'next time we start here',
  '以后直接存到这里，不再弹这个窗口':'save straight here from now on',
  '最稳妥，不会存到想不到的地方':'safest — never lands somewhere unexpected',
  '两个勾选随时能在右上角':'Both toggles can be changed anytime under ',
  '「设置」':'“Settings”',
  '里改。都不勾也没关系，下次还会再问一次。':' at the top right. Leaving them unticked is fine — we will ask again next time.',
  '取消':'Cancel', '确定':'OK',
  '默认保存位置就是打码文件存放的地方。留空则自动跟随原 PDF 所在的文件夹。':
    'The default folder is where masked PDFs go. Leave it empty to follow the original PDF.',
  '默认保存位置':'Default save folder', '留空 = 跟随原 PDF 所在文件夹':'Empty = follow the original PDF',
  '每次生成前，先问我保存到哪里':'Ask me where to save before each run',
  '取消上面那个勾选，程序就会一路静默保存到这里的文件夹，不再弹窗。':
    'Untick the box above and the app saves here silently, with no dialog.',
  '无论怎么设置，原 PDF 都只会被读取，不会被改动或删除。':
    'Whatever you choose, the original PDF is only ever read — never modified or deleted.',
  '恢复默认':'Reset', '保存':'Save',
  '版本与更新':'Version & updates', '当前版本':'Current', '仓库最新':'latest',
  '检查更新':'Check for updates',
  '更新检查方式':'Update checking',
  '姓名打码范围':'Name masking', '界面语言':'Language', '哪些类型要先问我':'Ask before masking', '运行日志':'Logs',
  '自动检查（启动时）':'Automatic (at launch)', '手动检查':'Manual only',
  '自动：每次启动在后台静默查一次，没有网络就不响。手动：只有你点下面的「检查更新」才联网。':
    'Automatic: one silent check at every launch, skipped when offline. Manual: only connects when you tap “Check for updates” below.',
  '更新源':'Update source',
  '自动（按规则）':'Auto',
  '默认「自动」：按系统语言、地区、时区、IP 归属四项综合评分（国内优先 Gitee，明显在海外才优先 GitHub），更新检查与下载按 Gitee → CNB → AtomGit → GitHub（海外自动为 GitHub → Gitee → CNB → AtomGit）依次回退。也可以点上面按钮强制先用某个源；该源连不上时仍按顺序再试其它源，并在结果里写明实际用的是哪个源。点一下立即生效。':
    'Default “Auto”: four signals — system language, region, time zone and IP country — are scored together (Gitee first in mainland China, GitHub only when clearly abroad). Updates and downloads fall back in the order Gitee → CNB → AtomGit → GitHub (or GitHub → Gitee → CNB → AtomGit when Auto picks GitHub abroad). You can also force one source first with the buttons above; if it is unreachable the remaining sources are tried in order and the result says which source was actually used. Click to apply immediately.',
  '开着「自动检查」时启动会静默查一次；关掉后只有点这里才会联网。查到的更新来自上面选定的源。':
    'With automatic checking on, one silent check runs at launch; with it off, only this button goes online. Updates come from the source picked above.',
  '开着「自动检查」时启动会静默查一次；关掉后只有点这里才会联网。查到的更新来自上面选定的源。':'Updates are checked once at launch; offline, the check is skipped silently. You can also check again here at any time.', '用浏览器打开下载':'Open download in browser',
  '复制链接':'Copy link',
  '扫描件是纯图片、没有文字层，会自动用本地 OCR 识别（离线运行、不联网）；识别不到时可手工框选':
    'A scan has no text layer, so it is read with local OCR (offline, nothing uploaded); fall back to the manual box tool if needed',
  '按住鼠标拖动可以框出要打码的区域；Ctrl+滚轮或笔记本双指捏合可以缩放；放大后按住右键拖动能看前后左右；双击页面上的方框，可以取消或恢复该处打码':
    'Hold and drag to draw a box; Ctrl+wheel or a two-finger pinch zooms; right-drag pans once zoomed in; double-click a box to mute or unmute it',
  '重新选择文件':'Choose another file',
  '关闭程序':'Quit'
};
// 文本节点会被 trim 过再查表，所以键也统一去空白，省得结尾多个空格就漏译
const TK = {};
Object.keys(DICT).forEach(k=>{ TK[k.trim()] = DICT[k]; });

const PREFIX = [
  ['版本 ', 'Version '],
  ['项目创作时为初中生', 'Was a junior high school student when this project was created'],
  ['原项目地址：', 'Upstream: ']
];
const TYPE_EN = {phone:'Phone', idcard:'ID number', bankcard:'Bank card', email:'Email',
  name:'Name', company:'Company', tel:'Landline', address:'Address', postcode:'Postcode', birth:'Birth date',
  gender:'Gender', age:'Age', manual:'Manual box', plate:'Plate number',
  outpatient:'Outpatient No.', inpatient:'Admission No.', bed:'Bed No.'};
const STAT_EN = {'身份证号':'ID number','银行卡号':'Bank card','手机号':'Phone','座机号':'Landline',
  '邮箱':'Email','姓名':'Name','地址':'Address','邮编':'Postcode','出生日期':'Birth date',
  '性别':'Gender','年龄':'Age','手动框选':'Manual','橡皮擦':'Eraser','车牌号':'Plate number',
  '企业名称':'Company','门诊号':'Outpatient No.','住院号':'Admission No.','床号':'Bed No.'};

function T(zh, en){ return LANG === 'en' ? en : zh; }
function labelOf(f){
  if (LANG !== 'en') return f.label;
  return TYPE_EN[f.type] || f.label;
}
const ORIG_TEXT = new WeakMap();
function trNode(node){
  if(!ORIG_TEXT.has(node)) ORIG_TEXT.set(node, node.nodeValue);
  const raw = ORIG_TEXT.get(node);
  const s = raw.trim();
  if(!s) return;
  let out = TK[s];
  if(out === undefined){
    for(const [zh, en] of PREFIX){
      if(s.indexOf(zh) === 0){ out = en + s.slice(zh.length); break; }
    }
  }
  if(out === undefined){ node.nodeValue = raw; return; }
  const lead = raw.match(/^\s*/)[0], tail = raw.match(/\s*$/)[0];
  node.nodeValue = LANG === 'en' ? (lead + out + tail) : raw;
}
function applyLang(){
  // 含行内标签的整段文字，直接整块换成另一种语言（原文存进 dataset，切回来能还原）
  document.querySelectorAll('[data-en-html]').forEach(el=>{
    if(el.dataset.zhHtml === undefined) el.dataset.zhHtml = el.innerHTML;
    el.innerHTML = LANG === 'en' ? el.dataset.enHtml : el.dataset.zhHtml;
  });
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(n){
      const p = n.parentNode;
      if(!p) return NodeFilter.FILTER_REJECT;
      if(p.nodeName === 'SCRIPT' || p.nodeName === 'STYLE') return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  let n; while((n = tw.nextNode())) trNode(n);
  document.querySelectorAll('[title],[placeholder],[alt]').forEach(el=>{
    ['title','placeholder','alt'].forEach(a=>{
      if(!el.hasAttribute(a)) return;
      const key = 'i18n' + a;
      if(el.dataset[key] === undefined) el.dataset[key] = el.getAttribute(a);
      const zh = el.dataset[key];
      el.setAttribute(a, LANG === 'en' ? (DICT[zh] || zh) : zh);
    });
  });
  document.documentElement.lang = LANG === 'en' ? 'en' : 'zh-CN';
  document.title = T('PDF 隐私打码工具', 'PDF Privacy Masker');
  document.querySelectorAll('.seg-btn').forEach(b=>b.classList.toggle('on', b.dataset.lang === LANG));
  renderMeta(); renderList(); renderStats(S.stats); syncBar(); renderUpdate();
  syncUpdSeg();
}

const TYPE_COLOR = {phone:'#f59e0b', idcard:'#e5484d', bankcard:'#7c5cff', email:'#12a150',
  name:'#2f6bff', company:'#8b5cf6', tel:'#ea580c', address:'#0aa2c0', postcode:'#0d9488', birth:'#d6409f',
  gender:'#78808c', age:'#78808c', manual:'#111827', plate:'#5b6b8c',
  outpatient:'#0e8f86', inpatient:'#8a5a2b', bed:'#6b7280'};
/* 类型 id → 中文名。类别开关条要用它，别再从别处反查。 */
const TYPE_LABEL_ZH = {phone:'手机号', idcard:'身份证号', bankcard:'银行卡号', email:'邮箱',
  name:'姓名', company:'企业名称', tel:'座机号', address:'地址', postcode:'邮编', birth:'出生日期',
  gender:'性别', age:'年龄', manual:'手动框选', plate:'车牌号',
  outpatient:'门诊号', inpatient:'住院号', bed:'床号'};

function esc(s){return (s+'').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function toast(msg, err){
  const t = $('toast'); t.textContent = msg; t.className = 'toast show' + (err?' err':'');
  clearTimeout(t._h); t._h = setTimeout(()=>{t.className='toast';}, 2600);
}
/* 复制原项目地址（附加条款要求它必须可见、可留存） */
function copyText(text, okMsg){
  const done = ()=> toast(okMsg + text);
  const fallback = ()=>{
    try{
      const ta = document.createElement('textarea');
      ta.value = text; ta.style.position='fixed'; ta.style.opacity='0';
      document.body.appendChild(ta); ta.select();
      document.execCommand('copy'); document.body.removeChild(ta); done();
    }catch(e){ toast(T('复制失败，请手动记下：', 'Copy failed — write this down: ') + text, true); }
  };
  if (navigator.clipboard && navigator.clipboard.writeText){
    navigator.clipboard.writeText(text).then(done).catch(fallback);
  } else fallback();
}
function copyProjectUrl(el){
  copyText(el.dataset.url || el.textContent, T('已复制项目地址：', 'Link copied: '));
}
/* ---------- 处理进度面板 ---------- */
/* 服务端每跑一页就会更新 /api/job，这里 250ms 拉一次画两条进度条。
   暂停 / 停止是「请求服务端」，本地不自己编状态——否则界面说停了、后台还在跑。 */
let JOB_TIMER = 0, JOB_PAUSED = false;

function jobShow(title){
  $('overlay').hidden = false;
  const el = $('jobTitle');
  el.textContent = title || T('正在处理…', 'Working…');
  $('jobPageLabel').textContent = T('本页进度', 'Current page');
  $('jobAllLabel').textContent = T('总进度', 'Overall');
  $('jobPause').textContent = T('暂停', 'Pause');
  $('jobStop').textContent = T('停止', 'Stop');
  $('jobPanel').classList.remove('paused');
  $('jobPage').textContent = T('正在准备…', 'Getting ready…');
  $('jobPct').textContent = '0%';
  $('jobPagePct').textContent = '0%';
  $('jobAllPct').textContent = '0%';
  $('jobBarPage').style.width = '0%';
  $('jobBarAll').style.width = '0%';
  JOB_PAUSED = false;
  clearTimeout(JOB_TIMER);
  jobPoll();
}
function jobHide(){
  clearTimeout(JOB_TIMER); JOB_TIMER = 0;
  $('overlay').hidden = true;
}
async function jobPoll(){
  try{
    const r = await fetch('/api/job', {headers:{'X-Token':TOKEN}, cache:'no-store'});
    if(r.ok){ const d = await r.json(); if(d && d.active) paintJob(d); }
  }catch(e){}
  JOB_TIMER = setTimeout(jobPoll, 250);
}
function paintJob(d){
  const pc = Math.round((d.overall || 0) * 100);
  const pf = Math.round((d.pageFrac || 0) * 100);
  JOB_PAUSED = !!d.paused;
  $('jobTitle').textContent = d.paused ? T('已暂停', 'Paused')
    : (LANG === 'en' ? (d.titleEn || d.title) : d.title);
  $('jobPct').textContent = pc + '%';
  $('jobPagePct').textContent = pf + '%';
  $('jobAllPct').textContent = pc + '%';
  $('jobPageLabel').textContent = d.pages > 0
    ? T('本页进度（第 ' + (d.page || 1) + ' 页）', 'Page ' + (d.page || 1) + ' progress')
    : T('本页进度', 'Current page');
  $('jobAllLabel').textContent = T('总进度', 'Overall');
  $('jobBarPage').style.width = pf + '%';
  $('jobBarAll').style.width = pc + '%';
  $('jobPage').textContent = d.pages > 0
    ? (LANG === 'en' ? ('Page ' + (d.page || 1) + ' of ' + d.pages)
                     : ('第 ' + (d.page || 1) + ' / ' + d.pages + ' 页'))
      + (d.note ? (' · ' + d.note) : '')
    : T('正在准备…', 'Getting ready…');
  $('jobPanel').classList.toggle('paused', JOB_PAUSED);
  $('jobPause').textContent = JOB_PAUSED ? T('继续', 'Resume') : T('暂停', 'Pause');
}
async function jobCtrl(what){
  try{
    const r = await fetch('/api/job/' + what, {method:'POST', headers:{'X-Token':TOKEN}});
    if(r.ok){ const d = await r.json(); if(d && d.active) paintJob(d); }
  }catch(e){}
}
$('jobPause').onclick = () => jobCtrl(JOB_PAUSED ? 'resume' : 'pause');
$('jobStop').onclick = () => jobCtrl('stop');
async function api(path, opts){
  opts = opts || {};
  opts.headers = Object.assign({'X-Token':TOKEN}, opts.headers||{});
  const r = await fetch(path, opts);
  const ct = r.headers.get('content-type')||'';
  if (!r.ok){
    let m = T('请求失败', 'Request failed') + ' (' + r.status + ')';
    try{ const j = await r.json(); m = j.error||m; }catch(e){}
    throw new Error(m);
  }
  return ct.indexOf('json')>=0 ? r.json() : r;
}

/* ---------- 上传 / 打开 ---------- */
async function uploadFile(file){
  if(!file) return;
  if(!/\.pdf$/i.test(file.name)) return toast(T('只支持 PDF 文件', 'PDF files only'), true);
  jobShow(T('正在识别敏感信息…', 'Scanning for sensitive data…'));
  try{
    const r = await fetch('/api/upload', {method:'POST',
      headers:{'X-Token':TOKEN,'X-File-Name':encodeURIComponent(file.name)}, body:file});
    if(!r.ok){ let m=T('识别失败', 'Scan failed'); try{const j=await r.json(); m=j.error||m;}catch(e){} throw new Error(m); }
    applyDoc(await r.json());
  }catch(e){ toast(e.message, true); }
  finally{ jobHide(); }
}

/* ---------- 批量导入：多份 PDF 一次处理 ----------
 * 需求点：
 *  1) 一次选多份，逐份识别、逐份打码/替换、逐份导出
 *  2) **跨文件上下文一致**：共用同一个替换账本，同一个名字在所有文件里
 *     都是同一个假名（账本是服务端进程级单例，前端不用管）
 *  3) 勾选规则统一：非疑似、非白名单的全部打码，与单个文件的默认一致
 *  4) 最后给一份汇总：成功几份、失败几份、共处理多少处
 */
let BATCH = null;   // {total, done, active, items:[{name, ok, count, path, err, docId}]}
const BATCH_CACHE = {};   // docId -> 勾选/页码/模式/历史/橡皮/手动隐藏等会话缓存，切回绝不重扫

function snapshotCurrentDoc(){
  if(!S.docId || !S.findings) return;
  BATCH_CACHE[S.docId] = {
    sel:[...S.sel], page:S.page || 0, mode:S.mode || 'pan',
    hist:S.hist.slice(), fut:S.fut.slice(),
    manualOff:[...S.manualOff], catsOff:[...S.catsOff],
    erasers:JSON.parse(JSON.stringify(S.erasers || {}))
  };
}

function batchUi(show){
  const box = $('batchBox');
  if(box) box.hidden = !show;
}
function renderBatch(){
  const box = $('batchBox');
  if(!box || !BATCH) return;
  const okN = BATCH.items.filter(x=>x.ok).length;
  const badN = BATCH.items.length - okN;
  const total = BATCH.items.reduce((a,x)=>a+(x.count||0), 0);
  box.innerHTML = '<div class="batch-head">'
    + '<b>' + T('批量导入 ', 'Batch ') + BATCH.done + '/' + BATCH.total + '</b>'
    + '<span>' + T('成功 ' + okN + ' 份', okN + ' done')
    + (badN ? T('，失败 ' + badN + ' 份', ', ' + badN + ' failed') : '')
    + T('，共 ' + total + ' 处', ', ' + total + ' items') + '</span>'
    + '<button class="link" id="batchClose">' + T('收起', 'Hide') + '</button>'
    + '</div>'
    + '<div class="batch-list">' + BATCH.items.map((x, i)=>
        '<div class="batch-row' + (x.docId ? ' clickable' : '') + (BATCH.active === i ? ' active' : '') + '"'
        + (x.docId ? ' data-bi="' + i + '" title="' + T('点击切换到这一份', 'Click to switch to this file') + '"' : '') + '>'
        + '<span class="' + (x.ok?'ok':'bad') + '">'
        + (x.ok ? '✓' : '✕') + '</span><span class="nm">' + esc(x.name) + '</span>'
        + '<span class="ct">' + (x.ok ? (x.count || 0) + T(' 处', '') : esc(x.err || '')) + '</span></div>'
      ).join('') + '</div>';
  const c = $('batchClose');
  if(c) c.onclick = ()=>{ batchUi(false); };
  box.querySelectorAll('[data-bi]').forEach(el=>{
    el.onclick = ()=>{ switchBatchDoc(parseInt(el.getAttribute('data-bi'), 10)); };
  });
}
async function switchBatchDoc(idx){
  if(!BATCH || !BATCH.items[idx]) return;
  const it = BATCH.items[idx];
  if(!it.docId) return;
  if(S.docId === it.docId && BATCH.active === idx) return;
  snapshotCurrentDoc();
  const targetId = it.docId;
  try{
    // 已扫描完成的文档只从后端会话取回结果，不再弹进度条、不触发重新识别
    const d = await api('/api/doc', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({doc:targetId})});
    applyDoc(d);
    const c = BATCH_CACHE[targetId];
    if(c){
      const ids = new Set((d.findings || []).map(f=>f.id));
      S.sel = new Set(c.sel.filter(id=>ids.has(id)));
      S.page = Math.max(0, Math.min(c.page || 0, (S.pages || []).length - 1));
      S.mode = c.mode || 'pan'; S.drawing = (S.mode !== 'pan');
      S.hist.length = 0; (c.hist || []).forEach(x=>S.hist.push(x));
      S.fut.length = 0; (c.fut || []).forEach(x=>S.fut.push(x));
      S.manualOff = new Set(c.manualOff || []);
      S.catsOff = new Set(c.catsOff || []);
      S.erasers = c.erasers || {};
      S.hi = null;
    }
    BATCH.active = idx; renderBatch();
    syncSurnameChk(); renderList(); renderCatBar(); renderWhite(); renderRep();
    setMode(S.mode); syncHistBtns(); refreshPreview();
  }catch(e){ toast(e.message, true); }
}
async function uploadBatch(files){
  const list = Array.from(files).filter(f=>/\.pdf$/i.test(f.name));
  if(!list.length) return toast(T('只支持 PDF 文件', 'PDF files only'), true);
  if(list.length === 1) return uploadFile(list[0]);
  BATCH = {total:list.length, done:0, items:[]};
  Object.keys(BATCH_CACHE).forEach(k=>{ delete BATCH_CACHE[k]; });
  batchUi(true); renderBatch();
  const dir = (CFG && CFG.effectiveDir) || '';
  for(const file of list){
    jobShow(T('批量识别：', 'Batch: ') + file.name);
    let item = {name:file.name, ok:false, count:0, path:'', err:'', docId:''};
    try{
      const r = await fetch('/api/upload', {method:'POST',
        headers:{'X-Token':TOKEN,'X-File-Name':encodeURIComponent(file.name)}, body:file});
      if(!r.ok){
        let m = T('识别失败', 'Scan failed');
        try{ const j = await r.json(); m = j.error || m; }catch(e){}
        throw new Error(m);
      }
      const d = await r.json();
      item.docId = d.docId || '';
      BATCH.active = BATCH.items.length;
      // 统一勾选规则：非疑似、非白名单命中，与单份导入的默认一致
      const ids = (d.findings || []).filter(f=>!f.suspect && !f.white).map(f=>f.id);
      item.count = ids.length;
      if(ids.length){
        jobShow(T('批量导出：', 'Exporting: ') + file.name);
        const res = await api('/api/render', {method:'POST',
          headers:{'Content-Type':'application/json'},
          body:JSON.stringify({doc:d.docId, ids:ids, dir:dir,
                               style:(CFG && CFG.maskStyle) || S.maskStyle || 'pixel'})});
        item.path = res.path || res.dir || '';
      }
      item.ok = true;
    }catch(e){
      item.err = e.message || 'failed';
    }
    BATCH.items.push(item); BATCH.done++;
    renderBatch();
    jobHide();
  }
  const okN = BATCH.items.filter(x=>x.ok).length;
  toast(T('批量完成：' + okN + '/' + BATCH.total + ' 份',
          'Batch done: ' + okN + '/' + BATCH.total));
  // 批量结束后把最后一份载入工作区（用 docId 取回可编辑的识别结果），
  // 之后的每一份都能点汇总条切回、逐份复核与重新导出
  const lastIdx = BATCH.items.map((x, i)=>x.docId ? i : -1).filter(i=>i >= 0).pop();
  if(lastIdx !== undefined && lastIdx >= 0){
    await switchBatchDoc(lastIdx);
  }
}
async function openPath(path){
  jobShow(T('正在识别敏感信息…', 'Scanning for sensitive data…'));
  try{
    const d = await api('/api/open', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({path:path})});
    applyDoc(d);
  }catch(e){ toast(e.message, true); }
  finally{ jobHide(); }
}

function applyDoc(d, opts){
  opts = opts || {};
  const keepSel = !!opts.keepSel;
  if(!d) return;
  S.doc = d;                       // 统一替换/占位符状态（模式、映射、是否问过）都在这里
  S.docId = d.docId; S.name = d.name; S.pages = d.pages; S.findings = d.findings;
  S.scanned = d.scanned || []; S.outDir = d.outDir || '';
  S.ocrPages = d.ocrPages || []; S.ocrReady = !!d.ocrReady;
  S.stats = d.stats || {}; S.size = d.size || 0;
  // 不打码关键词：本文档条目 + 全局条目；命中项默认不勾选
  S.docWhite = d.white || []; S.whiteGlobal = d.whiteGlobal || [];
  if(keepSel){
    // 只是切换替换模式 / 增删映射：保留当前勾选、页码、手动框和撤销历史，
    // 只把已不存在的 id 清掉。以前一律走「换新文件」分支，点一下按钮就跳回第 1 页。
    const ids = new Set((d.findings || []).map(f=>f.id));
    S.sel = new Set([...S.sel].filter(id=>ids.has(id)));
    if(S.page >= (S.pages || []).length) S.page = Math.max(0, (S.pages || []).length - 1);
    if(S.hi && !ids.has(S.hi)) S.hi = null;
  }else{
    S.sel = new Set(d.findings.filter(f=>!f.suspect && !f.white).map(f=>f.id)); S.page = 0; S.hi = null;
    computeAskPending();
    // 换了一份文件：历史、手动框隐藏表、擦除区都从零开始
    S.hist.length = 0; S.fut.length = 0; S.manualOff = new Set();
    S.erasers = {}; S.catsOff = new Set();
    // 上次勾了「记住」就把关掉的类别一并带过来（只影响这次任务，随时能点开）
    if(CFG && CFG.catsRemember && Array.isArray(CFG.catsOff)){
      CFG.catsOff.forEach(t=>{
        const hit = S.findings.filter(f=>f.type===t);
        if(!hit.length) return;
        hit.forEach(f=>S.sel.delete(f.id));
        S.catsOff.add(t);
      });
    }
  }
  $('dropView').hidden = true; $('workView').hidden = false; $('actionBar').hidden = false;
  $('fName').textContent = d.name;
  {
    const p = S.page || 0;
    const pm = d.namePageFull || {};
    const eff = (p in pm) ? !!pm[p] : !!d.nameFull;
    const sc = $('surnameChk');
    if(sc) sc.checked = eff;
    const ss = $('setSurname');
    if(ss) ss.checked = !!d.nameFull;
  }
  renderMeta();
  renderStats(S.stats);
  renderList(); renderCatBar(); renderWhite(); renderAskBar(); renderRep(); syncHistBtns(); refreshPreview(); syncBar();
}

/* 文件摘要 + 扫描件提醒：切换语言时要重算，所以单独抽出来 */
function renderMeta(){
  if(!S.docId) return;
  const kb = (S.size||0)/1024;
  const sz = kb > 1024 ? (kb/1024).toFixed(1)+' MB' : Math.max(1, Math.round(kb))+' KB';
  const hitPages = new Set(S.findings.filter(f=>!f.suspect).map(f=>f.page)).size;
  const nHit = S.findings.filter(f=>!f.suspect).length;
  const nSus = S.findings.filter(f=>f.suspect).length;
  let sub;
  if(LANG === 'en'){
    sub = S.pages.length + ' pages · ' + sz + ' · ' + nHit + ' items (' +
      hitPages + '/' + S.pages.length + ' pages with hits)';
    if(nSus) sub += ', plus ' + nSus + ' possible names to confirm';
  } else {
    sub = S.pages.length + ' 页 · ' + sz + ' · 识别到 ' + nHit + ' 处（' +
      hitPages + '/' + S.pages.length + ' 页有内容）';
    if(nSus) sub += '，另有 ' + nSus + ' 处疑似人名待确认';
  }
  $('fSub').textContent = sub;
  if(S.scanned && S.scanned.length){
    const fmt = arr => arr.map(i=>i+1).join(T('、', ', '));
    const done = (S.scanned||[]).filter(i=>(S.ocrPages||[]).indexOf(i)>=0);
    const miss = (S.scanned||[]).filter(i=>(S.ocrPages||[]).indexOf(i)<0);
    let msg;
    if(!S.ocrReady){
      msg = T(
        '第 ' + fmt(S.scanned) + ' 页没有文字层（可能是扫描件），当前安装包不含 OCR 组件，无法自动识别，请用「框选手动打码」补齐。',
        'Page ' + fmt(S.scanned) + ' has no text layer. This build has no OCR component, so those pages cannot be detected — use the manual box tool.');
    } else if(!miss.length){
      msg = T(
        '第 ' + fmt(done) + ' 页没有文字层（扫描件），已用本地 OCR 自动识别，全程离线、不上传任何内容。请顺手核对一遍结果。',
        'Page ' + fmt(done) + ' has no text layer (a scan). It was read with local OCR — fully offline, nothing uploaded. Please double-check the result.');
    } else if(done.length){
      msg = T(
        '第 ' + fmt(done) + ' 页已用本地 OCR 自动识别；第 ' + fmt(miss) + ' 页没能识别出文字，请用「框选手动打码」补齐。',
        'Page ' + fmt(done) + ' was read with local OCR; page ' + fmt(miss) + ' could not be read — use the manual box tool there.');
    } else {
      msg = T(
        '第 ' + fmt(miss) + ' 页没有文字层，本地 OCR 也没能识别出文字，请用「框选手动打码」补齐。',
        'Page ' + fmt(miss) + ' has no text layer and local OCR could not read it — use the manual box tool.');
    }
    $('scanWarn').hidden = false;
    $('scanWarn').textContent = msg;
  } else {
    $('scanWarn').hidden = true;
  }
}

/* 中文标签 → 类型 id 的唯一映射。顺序表与配色都从这里派生，
   以后新增类别只改这一处 + STAT_ORDER，不会再出现「统计条少一行、
   总数少计、只有新类别命中时误显未识别到敏感信息」的老问题。 */
const STAT_MAP = {'身份证号':'idcard','银行卡号':'bankcard','手机号':'phone','座机号':'tel',
  '邮箱':'email','姓名':'name','企业名称':'company','地址':'address','邮编':'postcode','出生日期':'birth',
  '性别':'gender','年龄':'age','车牌号':'plate','门诊号':'outpatient','住院号':'inpatient',
  '床号':'bed','手动框选':'manual'};
const STAT_ORDER = ['身份证号','银行卡号','手机号','座机号','邮箱','企业名称','姓名','地址','邮编',
  '车牌号','门诊号','住院号','床号','出生日期','性别','年龄','手动框选'];

function renderStats(stats){
  const box = $('stats'); box.innerHTML = '';
  stats = stats || S.stats || {};
  let n = 0;
  Object.keys(stats).forEach(k=>{ n += (+stats[k] || 0); });
  const keys = STAT_ORDER.filter(k=>stats[k]);
  // 不在顺序表里的类别也照常显示，宁可多一行也不要让命中被藏起来
  Object.keys(stats).forEach(k=>{ if(stats[k] && keys.indexOf(k) < 0) keys.push(k); });
  keys.forEach(k=>{
    const c = TYPE_COLOR[STAT_MAP[k]] || '#888';
    const el = document.createElement('span');
    el.className = 'chip';
    el.innerHTML = '<i style="background:'+c+'"></i>'+esc(T(k, STAT_EN[k] || k))+' <b>'+stats[k]+'</b>';
    box.appendChild(el);
  });
  if(!n) box.innerHTML = '<span class="chip">' + T('未识别到敏感信息', 'Nothing detected') + '</span>';
  $('totalCnt').textContent = n;
}

/* 把「被撤销掉的手动框」排除掉：它们还在服务端，但已经不算这次任务的一部分 */
function visFindings(){
  return S.findings.filter(f=>!(f.type==='manual' && S.manualOff.has(f.id)));
}

/* 可选询问项：把某些类别设为「先问我」后，识别完先不勾选，等用户点确认 */
function askTypes(){ return (CFG && Array.isArray(CFG.askTypes)) ? CFG.askTypes : []; }
function askChoiceOf(t){ const c = (CFG && CFG.askChoices) || {}; return c[t] || ''; }
function typeLabel(t){
  if(LANG === 'en' && TYPE_EN[t]) return TYPE_EN[t];
  return (CFG && CFG.typeLabels && CFG.typeLabels[t]) || t;
}
/* 按设置把「要问我」的类别标为待确认：默认不勾，但没被记住「总是打码」的才需要问 */
function computeAskPending(){
  S.pending = [];
  const at = askTypes();
  if(!at.length) return;
  (S.findings || []).forEach(f=>{
    if(f.type === 'manual' || f.suspect || f.white) return;
    if(!at.includes(f.type)) return;
    if(askChoiceOf(f.type) === 'all') return;   // 记住过「总是打码」，照常勾上
    S.sel.delete(f.id);
    S.pending.push(f.id);
  });
}
function renderAskBar(){
  const bar = $('askBar'); if(!bar) return;
  const ids = S.pending || [];
  if(!ids.length){ bar.hidden = true; bar.innerHTML = ''; return; }
  const types = [...new Set(ids.map(id=>{
    const f = (S.findings||[]).find(x=>x.id===id); return f ? f.type : '';
  }).filter(Boolean))];
  bar.hidden = false;
  bar.innerHTML = '<span>' + T('待确认 ', 'To confirm ') + ids.length + T(' 处（', ' (')
    + esc(types.map(typeLabel).join('、')) + T('）：这些默认暂不打码（建议打码）。', ') — left unmasked for now (recommended: mask).')
    + '</span><span class="ask-btns">'
    + '<button class="tb-btn" id="askAll">' + T('全部打码', 'Mask all') + '</button>'
    + '<button class="tb-btn" id="askPage">' + T('仅本页打码', 'Mask this page') + '</button>'
    + '<button class="tb-btn" id="askLater">' + T('先不打码', 'Keep them') + '</button>'
    + '<label class="chk xs" style="margin-left:4px"><input type="checkbox" id="askRemember"><span>'
    + T('记住', 'Remember') + '</span></label></span>';
  $('askAll').onclick = ()=>askResolve('all');
  $('askPage').onclick = ()=>askResolve('page');
  $('askLater').onclick = ()=>askResolve('skip');
}
/* mode: all=全部打码 / page=仅本页打码 / skip=先不打码 */
async function askResolve(mode){
  const ids = (S.pending || []).slice();
  if(!ids.length) return;
  const before = snapshot();
  if(mode === 'all'){
    ids.forEach(id=>S.sel.add(id));
    S.pending = [];
  }else if(mode === 'page'){
    (S.findings||[]).forEach(f=>{ if(ids.includes(f.id) && f.page === S.page) S.sel.add(f.id); });
    S.pending = ids.filter(id=>{
      const f = (S.findings||[]).find(x=>x.id===id);
      return f && f.page !== S.page;
    });
  }else{
    S.pending = [];
  }
  // 「记住」只对「全部打码 / 先不打码」有意义：仅本页是逐页决定，不写长期偏好
  const rem = $('askRemember');
  if(rem && rem.checked && (mode === 'all' || mode === 'skip')){
    const types = [...new Set(ids.map(id=>{
      const f = (S.findings||[]).find(x=>x.id===id); return f ? f.type : '';
    }).filter(Boolean))];
    const ch = Object.assign({}, (CFG && CFG.askChoices) || {});
    types.forEach(t=>{ ch[t] = (mode === 'all') ? 'all' : 'skip'; });
    if(CFG) CFG.askChoices = ch;
    try{
      await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({askChoices: ch})});
      toast(T('已记住这个选择', 'Choice remembered'));
    }catch(e){ toast(e.message, true); }
  }
  finishEdit(before, 'ask');
  renderAskBar(); renderList(); syncBar();
}
/* 设置里「哪些类型要先问我」的勾选条：年龄、性别排在最前 */
function renderAskTypeChips(){
  const box = $('askTypeChips'); if(!box) return;
  let types = (CFG && CFG.allTypes) ? CFG.allTypes.slice() : [];
  const front = ['age', 'gender'].filter(t=>types.includes(t));
  types = front.concat(types.filter(t=>!front.includes(t)));
  const at = askTypes();
  box.innerHTML = types.map(t=>'<span class="askchip' + (at.includes(t)?' on':'')
    + '" data-t="' + t + '">' + esc(typeLabel(t)) + '</span>').join('');
  box.querySelectorAll('.askchip').forEach(el=>{
    el.onclick = async ()=>{
      const t = el.dataset.t;
      const cur = askTypes().slice();
      const next = cur.includes(t) ? cur.filter(x=>x!==t) : cur.concat([t]);
      if(CFG) CFG.askTypes = next;
      el.classList.toggle('on');
      try{
        await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
          body:JSON.stringify({askTypes: next})});
      }catch(e){ toast(e.message, true); }
      if(S.findings && S.findings.length){ computeAskPending(); renderAskBar(); renderList(); }
    };
  });
}

/* 统一替换：模式 + 自定义映射 + 首次询问 */
function repMode(){
  return (S.doc && S.doc.replaceMode) || (CFG && CFG.replacePreset) || 'off';
}
function repMapObj(){
  return (S.doc && S.doc.replaceMap) || {};
}
function renderRep(){
  const bar = $('repBar'); if(!bar) return;
  const m = repMode();
  bar.querySelectorAll('.rep-mode').forEach(el=>{
    el.classList.toggle('on', el.dataset.m === m);
  });
  const map = repMapObj();
  const n = Object.keys(map).length;
  if($('repCnt')) $('repCnt').textContent = n;
  const chips = $('repChips');
  if(chips){
    chips.innerHTML = n ? Object.keys(map).map(k=>
      '<span class="rep-chip"><b>' + esc(k) + '</b> → ' + esc(map[k])
      + '<button data-k="' + esc(k) + '" title="' + T('移除', 'Remove') + '">×</button></span>'
    ).join('') : '';
    chips.querySelectorAll('button').forEach(btn=>{
      btn.onclick = ()=>repApi({action:'del', k:btn.dataset.k, scope:'doc'});
    });
  }
}
async function repApi(payload){
  const body = Object.assign({doc: S.docId || ''}, payload);
  try{
    const r = await api('/api/replace', {method:'POST',
      headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)});
    if(r && r.doc) applyDoc(r.doc, {keepSel:true});
    else if(r){
      if(!S.doc) S.doc = {};
      if(r.mode !== undefined) S.doc.replaceMode = r.mode;
      if(r.custom !== undefined) S.doc.replaceCustom = r.custom;
    }
    renderRep(); renderList(); refreshPreview();
    return r;
  }catch(e){ toast(e.message, true); renderRep(); return null; }
}
/* 首次切换到「替换/占位符」时问一次：全部 / 仅本页 / 只当前这一个
   并让用户自己决定「是否记住本次选择」。没点确认之前不切模式，取消就保持原样。 */
let REP_PENDING = '';
function repAskMaybe(mode, fromId){
  if(!S.doc || mode === 'off') return false;
  if(S.doc.replaceAsked) return false;
  const bar = $('repAsk'); if(!bar) return false;
  REP_PENDING = mode;
  bar.hidden = false;
  bar.innerHTML = '<span>' + T('这次替换的范围？', 'Apply replacement to?')
    + '</span><span class="ask-btns">'
    + '<button class="tb-btn" id="repAll">' + T('全部替换', 'All') + '</button>'
    + '<button class="tb-btn" id="repPage">' + T('仅本页替换', 'This page') + '</button>'
    + '<button class="tb-btn" id="repOne">' + T('只替换这一个', 'Just this one') + '</button>'
    + '<button class="link" id="repAskClose">' + T('取消', 'Cancel') + '</button></span>'
    + '<label class="chk xs" style="margin-left:2px"><input type="checkbox" id="repRemember" checked>'
    + '<span>' + T('记住本次选择（以后不再问）', 'Remember this choice (do not ask again)') + '</span></label>';
  $('repAll').onclick = ()=>repResolve('all', fromId);
  $('repPage').onclick = ()=>repResolve('page', fromId);
  $('repOne').onclick  = ()=>repResolve('one', fromId);
  $('repAskClose').onclick = ()=>{ bar.hidden = true; bar.innerHTML = ''; REP_PENDING = ''; };
  return true;
}
async function repResolve(scope, fromId){
  const bar = $('repAsk');
  const remember = !$('repRemember') || $('repRemember').checked;
  const mode = REP_PENDING;
  REP_PENDING = '';
  if(bar){ bar.hidden = true; bar.innerHTML = ''; }
  if(mode) await repApi({action:'mode', mode, scope:'doc'});
  const r = await repApi({action:'scope', repScope: scope, page: S.page, id: fromId || '',
                remember: remember});
  if(r) toast(T('统一替换已应用', 'Replacement applied'));
}
document.addEventListener('DOMContentLoaded', ()=>{});
(function bindRep(){
  const bar = $('repBar');
  if(!bar) return;
  bar.querySelectorAll('.rep-mode').forEach(el=>{
    el.onclick = async ()=>{
      const m = el.dataset.m;
      if(repAskMaybe(m, (S.findings||[]).length ? (S.hi || '') : '')){
        // 先只记下待定模式；范围与「是否记住」由用户确认后再一起提交。
        // 取消就什么都不改，避免「点了取消但模式已经被切走」。
        return;
      }
      const r = await repApi({action:'mode', mode: m, scope:'doc'});
      if(r) toast(T('已切换到：' + el.textContent, 'Mode: ' + el.textContent));
    };
  });
  const add = $('repAddBtn');
  if(add) add.onclick = async ()=>{
    const from = ($('repFrom').value || '').trim();
    const to = ($('repTo').value || '').trim();
    if(!from){ toast(T('请填写要替换的原文', 'Enter the text to replace'), true); return; }
    if(!to){ toast(T('请填写替换成什么', 'Enter the replacement'), true); return; }
    const scope = $('repScopeSel') ? $('repScopeSel').value : 'doc';
    const r = await repApi({action:'set', k:from, v:to, scope});
    if(r){
      $('repFrom').value = ''; $('repTo').value = '';
      toast(T('已添加替换规则：' + from + ' → ' + to,
              'Added: ' + from + ' → ' + to));
    }
  };
})();
/* 不打码关键词：本文档 / 仅当页 / 全局 三个范围 */function whiteChipHtml(k, scope, page){
  const tag = scope === 'global' ? T('全局', 'global')
            : (page ? T('第 ' + page + ' 页', 'page ' + page) : T('本文档', 'this doc'));
  return '<span class="white-chip">' + esc(k)
    + '<i style="font-style:normal;color:#98a0ad">' + esc(tag) + '</i>'
    + '<button data-rm="1" data-k="' + esc(k) + '" data-scope="' + scope
    + '" data-page="' + (page || 0) + '" title="' + T('移除', 'Remove') + '">×</button></span>';
}
function renderWhite(){
  if(!$('whiteChips')) return;
  let html = '';
  (S.docWhite||[]).forEach(e=>{ html += whiteChipHtml(e.k, 'doc', e.page || 0); });
  (S.whiteGlobal||[]).forEach(k=>{ html += whiteChipHtml(k, 'global', 0); });
  $('whiteChips').innerHTML = html || '<span class="white-empty">'
    + T('没有设置。命中的内容默认都会打码。', 'Nothing set — everything detected gets masked.') + '</span>';
  $('whiteCnt').textContent = (S.docWhite||[]).length + (S.whiteGlobal||[]).length;
  $('whiteChips').querySelectorAll('[data-rm]').forEach(b=>{
    b.onclick = ()=> whiteApi('remove', b.dataset.k, b.dataset.scope, +b.dataset.page);
  });
}
async function whiteApi(action, k, scope, page){
  if(!S.docId) return;
  try{
    const r = await api('/api/white', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({doc:S.docId, action:action, k:k, scope:scope || 'doc', page:page || 0})});
    if(r && r.doc){
      // 只更新命中清单与选择，不清掉手动框、擦除和撤销历史
      S.findings = r.doc.findings;
      S.stats = r.doc.stats || S.stats;
      S.docWhite = r.doc.white || []; S.whiteGlobal = r.doc.whiteGlobal || [];
      const ids = new Set(S.findings.map(f=>f.id));
      [...S.sel].forEach(id=>{ if(!ids.has(id)) S.sel.delete(id); });
      S.findings.forEach(f=>{ if(f.white) S.sel.delete(f.id); });
      renderList(); renderStats(S.stats); renderWhite(); refreshPreview(); syncBar();
    }
  }catch(e){ toast(e.message, true); }
}
function renderList(){
  const list = $('list'); list.innerHTML = '';
  const q = (S.search || '').trim().toLowerCase();
  const vis = visFindings().filter(f => !q || String(f.mask || '').toLowerCase().includes(q) || String(labelOf(f) || '').toLowerCase().includes(q));
  const t2 = $('totalCnt2'); if(t2) t2.textContent = visFindings().length;
  if(!vis.length){
    list.innerHTML = '<div class="empty">' + (q ? T('没有匹配的识别结果', 'No matching findings') : T(
      '没有自动识别到敏感信息。<br>可以点下方「框选」在页面上手动画框。',
      'Nothing detected automatically.<br>Use “Box” below to mark areas by hand.')) + '</div>';
    return;
  }
  const groups = {};
  vis.forEach(f=>{ (groups[f.page] = groups[f.page]||[]).push(f); });
  Object.keys(groups).sort((a,b)=>a-b).forEach(pg=>{
    const g = document.createElement('div');
    g.className = 'grp'; g.textContent = T('第 ' + (+pg+1) + ' 页', 'Page ' + (+pg+1));
    list.appendChild(g);
    groups[pg].forEach(f=>{
      const row = document.createElement('div');
      row.className = 'row' + (S.sel.has(f.id)?' on':'');
      row.dataset.id = f.id;
      const color = TYPE_COLOR[f.type] || '#64748B';
      const cat = esc(T(TYPE_LABEL_ZH[f.type] || labelOf(f), TYPE_EN[f.type] || labelOf(f)));
      let tags = '';
      if((S.pending||[]).includes(f.id)) tags += '<span class="tag-mini tag-manual">'+T('待确认','confirm')+'</span>';
      if(f.white) tags += '<span class="tag-mini tag-wl">'+T('不打码','kept')+'</span>';
      if(S.doc && S.doc.replaceMap && S.doc.replaceMap[f.text]) tags += '<span class="tag-mini tag-hw">'+esc(S.doc.replaceMap[f.text])+'</span>';
      if(f.note && f.note.indexOf('手写增强') >= 0) tags += '<span class="tag-mini tag-hw">'+T('手写','handwritten')+'</span>';
      if(f.suspect) tags += '<span class="tag-mini tag-manual">'+T('疑似','maybe')+'</span>';
      row.innerHTML = '<input type="checkbox" '+(S.sel.has(f.id)?'checked':'')+'>'
        + '<span class="f-text"><div class="f-val">'+esc(f.mask)+'</div>'
        + '<div class="f-meta"><span class="f-cat" style="color:'+color+'">'+cat+'</span>'+tags+'</div></span>'
        + '<span class="f-pg">P'+(+f.page+1)+'</span>';
      row.querySelector('input').addEventListener('click', ev=>{
        ev.stopPropagation(); toggle(f.id, ev.target.checked);
      });
      row.addEventListener('click', ()=>{ focusFinding(f); });
      list.appendChild(row);
    });
  });
}

function focusFinding(f){
  S.page = f.page; S.hi = f.id;
  if(!S.sel.has(f.id)){ S.sel.add(f.id); renderList(); syncBar(); }
  refreshPreview();
}
function toggle(id, on){
  const before = snapshot();
  if(on) S.sel.add(id); else S.sel.delete(id);
  const row = document.querySelector('.row[data-id="'+id+'"]');
  if(row) row.classList.toggle('on', on);
  finishEdit(before, 'row');
}

/* ==================== 编辑历史：撤销 / 恢复 / 重置 ====================
   只在「这次任务」里生效：自动识别的结果本身不改，所以重置回到的就是
   软件自动打码完成的那一刻（全部识别结果重新勾上、手动框和擦除全清掉）。
   快照只存用户改出来的东西，体积很小，120 步完全够用。 */
function snapshot(){
  const manual = {};
  S.findings.forEach(f=>{ if(f.type==='manual') manual[f.id] = 1; });
  const er = {};
  Object.keys(S.erasers).forEach(k=>{ er[k] = S.erasers[k].map(r=>r.slice()); });
  return {sel:[...S.sel], er:er, moff:[...S.manualOff], cats:[...S.catsOff],
          f:S.findings.slice()};
}
function snapKey(s){
  return [s.sel.slice().sort().join(','), s.moff.slice().sort().join(','),
          s.cats.slice().sort().join(','), JSON.stringify(s.er)].join('|');
}
function finishEdit(before, what){
  const after = snapshot();
  if(snapKey(before) !== snapKey(after)){
    S.hist.push(before);
    if(S.hist.length > 120) S.hist.shift();
    S.fut.length = 0;
  }
  syncHistBtns(); renderCatBar(); syncBar(); refreshPreview();
  if(what !== 'row') renderList();
}
function syncHistBtns(){
  const u = $('undoBtn'), r = $('redoBtn');
  if(u){ u.disabled = !S.hist.length; u.title = S.hist.length
    ? T('撤销上一步（Ctrl+Z，还剩 ' + S.hist.length + ' 步）',
        'Undo (Ctrl+Z, ' + S.hist.length + ' left)')
    : T('没有可撤销的操作', 'Nothing to undo'); }
  if(r){ r.disabled = !S.fut.length; r.title = S.fut.length
    ? T('恢复下一步（Ctrl+Y，还能恢复 ' + S.fut.length + ' 步）',
        'Redo (Ctrl+Y, ' + S.fut.length + ' left)')
    : T('没有可恢复的操作', 'Nothing to redo'); }
}
function applySnap(s){
  if(Array.isArray(s.f)) S.findings = s.f.slice();
  S.sel = new Set(s.sel);
  S.erasers = {};
  Object.keys(s.er||{}).forEach(k=>{ S.erasers[k] = (s.er[k]||[]).map(r=>r.slice()); });
  S.manualOff = new Set(s.moff||[]);
  S.catsOff = new Set(s.cats||[]);
}
async function undo(){
  if(!S.hist.length) return;
  const cur = snapshot();
  const prev = S.hist.pop();
  S.fut.push(cur);
  if(S.fut.length > 120) S.fut.shift();
  applySnap(prev);
  renderList(); renderCatBar(); syncHistBtns(); syncBar(); refreshPreview();
  toast(T('已撤销上一步', 'Step undone'));
}
async function redo(){
  if(!S.fut.length) return;
  const cur = snapshot();
  const next = S.fut.pop();
  S.hist.push(cur);
  if(S.hist.length > 120) S.hist.shift();
  applySnap(next);
  renderList(); renderCatBar(); syncHistBtns(); syncBar(); refreshPreview();
  toast(T('已恢复下一步', 'Step restored'));
}
/* 重置：先问一句，问清了再做，且不可撤销（历史也一起清空） */
async function resetAll(){
  if(!S.docId) return;
  const ok = confirm(T(
    '确定要重置到初始状态吗？\n\n' +
    '这会做三件事：\n' +
    '1. 重新勾选全部自动识别结果（含你刚才取消的那些）；\n' +
    '2. 清掉所有手动框选和橡皮擦；\n' +
    '3. 把类别开关全部打开。\n\n' +
    '重置后无法再撤销回来。',
    'Reset to the initial state?\n\nThis will:\n' +
    '1. Re-select every detected item (including the ones you unchecked);\n' +
    '2. Remove all manual boxes and eraser strokes;\n' +
    '3. Turn every category switch back on.\n\n' +
    'This cannot be undone.'));
  if(!ok) return;
  try{
    await api('/api/unmanual', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({doc:S.docId, all:true})});
  }catch(_e){}
  S.findings = S.findings.filter(f=>f.type!=='manual');
  S.erasers = {}; S.manualOff = new Set(); S.catsOff = new Set();
  S.sel = new Set(); S.hi = null;
  S.findings.forEach(f=>{ if(!f.suspect) S.sel.add(f.id); });
  S.hist.length = 0; S.fut.length = 0;
  renderList(); renderCatBar(); syncHistBtns(); syncBar(); refreshPreview();
  toast(T('已回到初始状态（自动打码完成时的结果）', 'Back to the initial auto-masked state'));
}

/* ==================== 类别开关 ==================== */
function catTypes(){
  const seen = [];
  visFindings().forEach(f=>{ if(f.type!=='manual' && seen.indexOf(f.type)<0) seen.push(f.type); });
  return seen;
}
function scopedOf(t){
  return visFindings().filter(f=>f.type===t && (S.scope==='all' || f.page===S.page));
}
function catState(t){
  const list = scopedOf(t);
  if(!list.length) return 'none';
  const on = list.filter(f=>S.sel.has(f.id)).length;
  if(on === 0) return 'off';
  if(on === list.length) return 'on';
  return 'part';
}
function renderCatBar(){
  const bar = $('catBar'); if(!bar) return;
  bar.innerHTML = '';
  const types = catTypes();
  if(!types.length){ bar.hidden = true; return; }
  bar.hidden = false;
  types.forEach(t=>{
    if(t==='manual') return;
    const st = catState(t);
    const list = scopedOf(t);
    const el = document.createElement('span');
    el.className = 'cat-chip' + (st==='off'?' off':(st==='part'?' part':''));
    const color = TYPE_COLOR[t] || '#555';
    const onN = list.filter(f=>S.sel.has(f.id)).length;
    el.title = T('点击关闭/打开这一类（当前范围：' + (S.scope==='all'?'全文':'仅第 ' + (S.page+1) + ' 页') + '）',
                 'Toggle this category (scope: ' + (S.scope==='all'?'whole document':'page ' + (S.page+1)) + ')');
    el.innerHTML = '<i style="background:'+color+'"></i>'+
      esc(T(TYPE_LABEL_ZH[t] || t, TYPE_EN[t] || t))+
      ' <b>'+(st==='part' ? onN+'/'+list.length : list.length)+'</b>';
    el.addEventListener('click', ()=>{
      const before = snapshot();
      if(catState(t) === 'on'){ scopedOf(t).forEach(f=>S.sel.delete(f.id)); }
      else { scopedOf(t).forEach(f=>{ if(!f.suspect || S.sel.has(f.id)) S.sel.add(f.id); }); }
      if(catState(t) === 'off') S.catsOff.add(t); else S.catsOff.delete(t);
      finishEdit(before, 'all');
      saveCatsIfRemember();
    });
    bar.appendChild(el);
  });
  // 范围切换：全文 / 仅本页
  const sc = document.createElement('span');
  sc.className = 'cat-scope';
  sc.innerHTML = '<button data-s="all" class="'+(S.scope==='all'?'on':'')+'">'+T('全文','All')+'</button>'+
                 '<button data-s="page" class="'+(S.scope==='page'?'on':'')+'">'+T('仅本页','This page')+'</button>';
  sc.querySelectorAll('button').forEach(b=>{
    b.addEventListener('click', ()=>{ S.scope = b.dataset.s; renderCatBar(); });
  });
  bar.appendChild(sc);
  // 长期记忆：勾上才把「关闭了哪些类」带到下一次任务
  const rm = document.createElement('label');
  rm.className = 'switch';
  rm.style.fontSize = '11.5px';
  rm.title = T('勾上后，这次关掉的类别会在下次打开别的文件时也保持关闭',
               'Keep the categories you turned off for future documents too');
  rm.innerHTML = '<input type="checkbox" '+(CFG && CFG.catsRemember ? 'checked' : '')+
    '><span class="track"></span><span>'+T('记住','Remember')+'</span>';
  rm.querySelector('input').addEventListener('change', async ev=>{
    const on = ev.target.checked;
    CFG.catsRemember = on;
    await saveCatsIfRemember(true);
  });
  bar.appendChild(rm);
}
let CATS_SAVE_T = 0;
async function saveCatsIfRemember(force){
  if(!(CFG && CFG.catsRemember)) return;
  clearTimeout(CATS_SAVE_T);
  CATS_SAVE_T = setTimeout(async ()=>{
    try{
      await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({catsOff:[...S.catsOff], catsRemember:true})});
    }catch(_e){}
  }, force ? 0 : 400);
}
function syncBar(){
  $('selCount').textContent = S.sel.size;
  $('goBtn').disabled = S.sel.size === 0;
  const cnt = {};
  S.findings.forEach(f=>{ cnt[f.page] = (cnt[f.page]||0) + 1; });
  let info = (S.page+1) + ' / ' + S.pages.length;
  if (S.scanned.indexOf(S.page) >= 0) info += (S.ocrPages||[]).indexOf(S.page)>=0 ? T(' · OCR 已识别', ' · OCR read') : T(' · 无文字层', ' · no text layer');
  else info += T(' · 本页 ' + (cnt[S.page]||0) + ' 处', ' · ' + (cnt[S.page]||0) + ' here');
  $('pgNum').textContent = info;
  const atFirst = S.page <= 0, atLast = S.page >= S.pages.length-1;
  ['prevPage','prevPageSide','prevPageBar'].forEach(id=>{ const el=$(id); if(el) el.disabled = atFirst; });
  ['nextPage','nextPageSide','nextPageBar'].forEach(id=>{ const el=$(id); if(el) el.disabled = atLast; });
  const pg2 = $('pgNum2'); if(pg2) pg2.textContent = (S.page+1) + ' / ' + S.pages.length;
  $('zoomTxt').textContent = Math.round(S.zoom*100) + '%';
  const pb = $('panBtn'); if(pb) pb.classList.toggle('active', S.mode === 'pan');
  const db = $('drawBtn'); if(db) db.classList.toggle('active', S.mode === 'draw');
  const eb = $('eraseBtn'); if(eb) eb.classList.toggle('active', S.mode === 'erase');
  if(document.body.classList.contains('fs-mode')){
    const ft = $('fsTitle');
    if(ft) ft.textContent = T('全屏查看与编辑 · 第 ' + (S.page+1) + ' / ' + S.pages.length + ' 页 · Esc 退出',
                              'Fullscreen editing · page ' + (S.page+1) + ' / ' + S.pages.length + ' · Esc to exit');
  }
}

function fitPageZoom(){
  const wrap = $('canvasWrap');
  const r = wrap ? wrap.getBoundingClientRect() : {width:800, height:800};
  const z = Math.min((r.height - (document.body.classList.contains('fs-mode') ? 210 : 170)) / 877,
                     (r.width - 90) / 620);
  return Math.max(0.35, Math.min(1.6, Math.round(z * 100) / 100));
}

function refreshPreview(){
  const img = $('pageImg');
  const q = new URLSearchParams({doc:S.docId, page:S.page, zoom:S.zoom,
    sel:[...S.sel].join(','), mask:S.mask?'1':'0', hi:S.hi||'',
    style:S.maskStyle||'pixel', t:Date.now()});
  const er = (S.erasers[S.page] || []).map(r=>r.join(',')).join(';');
  if(er) q.set('er', er);
  img.src = '/api/preview?' + q.toString();
  syncBar();
}

/* ---------- 事件 ---------- */
$('pickBtn').addEventListener('click', ()=>$('fileInput').click());
$('dropCard').addEventListener('click', e=>{ if(e.target.id!=='pickBtn') $('fileInput').click(); });
$('fileInput').addEventListener('change', e=>{ uploadBatch(e.target.files); e.target.value=''; });
['dragenter','dragover'].forEach(ev=>document.addEventListener(ev, e=>{
  e.preventDefault(); $('dropCard').classList.add('over');
}));
['dragleave','drop'].forEach(ev=>document.addEventListener(ev, e=>{
  e.preventDefault();
  if(ev==='dragleave' && e.relatedTarget) return;
  $('dropCard').classList.remove('over');
}));
document.addEventListener('drop', e=>{
  e.preventDefault();
  const fs = e.dataTransfer.files;
  if(fs && fs.length) uploadBatch(fs);
});
$('reupload').addEventListener('click', ()=>{ resetToDrop(); });
$('backBtn').addEventListener('click', ()=>{ resetToDrop(); });
function resetToDrop(){
  $('workView').hidden = true; $('actionBar').hidden = true; $('dropView').hidden = false;
  $('pageImg').src = ''; $('fileInput').click();
}
$('selAll').addEventListener('click', ()=>{
  const before = snapshot();
  // 「全选」不把不打码关键词命中的条目重新勾上，否则用户设的白名单形同虚设
  visFindings().filter(f=>!f.white).forEach(f=>S.sel.add(f.id));
  S.catsOff = new Set();
  finishEdit(before, 'all');
});
$('selNone').addEventListener('click', ()=>{
  const before = snapshot();
  S.sel.clear();
  catTypes().forEach(t=>S.catsOff.add(t));
  finishEdit(before, 'all');
});
/* 不打码关键词：添加 / 回车 / 清空 */
async function addWhite(){
  const k = ($('whiteInput').value || '').trim();
  if(!k) return;
  const scope = $('whiteScope').value || 'doc';
  await whiteApi('add', k, scope, scope === 'page' ? (S.page + 1) : 0);
  $('whiteInput').value = '';
}
$('whiteAddBtn').addEventListener('click', addWhite);
$('whiteInput').addEventListener('keydown', e=>{
  if(e.key === 'Enter'){ e.preventDefault(); addWhite(); }
});
$('whiteClear').addEventListener('click', ()=>{
  if(!(S.docWhite||[]).length && !(S.whiteGlobal||[]).length) return;
  if(!confirm(T('要清空所有不打码关键词吗？（本文档与全局都清）',
                 'Clear all keep-as-is keywords? (This document and global)'))) return;
  whiteApi('clear', '', 'doc', 0);
  (S.whiteGlobal||[]).forEach(k=> whiteApi('remove', k, 'global', 0));
});
$('undoBtn').addEventListener('click', undo);
$('redoBtn').addEventListener('click', redo);
$('resetBtn').addEventListener('click', resetAll);
/* 全屏查看：不再靠「凭运气点页面」，按钮点一下就把当前页铺满屏幕 */
$('fullBtn').addEventListener('click', ()=>setFullscreen(!document.body.classList.contains('fs-mode')));
$('fsExit').addEventListener('click', ()=>setFullscreen(false));
if($('fsExitBtn')) $('fsExitBtn').addEventListener('click', ()=>setFullscreen(false));
const FS_ICONS = {
  expand: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
  x: '<path d="M6 6l12 12M18 6L6 18"/>'
};
function fsIconSvg(name){
  return '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + (FS_ICONS[name] || FS_ICONS.expand) + '</svg>';
}
function setFullscreen(on){
  const wrap = $('canvasWrap');
  if(!wrap) return;
  const had = document.body.classList.contains('fs-mode');
  if(on === had) return;
  if(on){
    S.fsZoom = S.zoom;
    wrap.classList.remove('fs');
    document.body.classList.add('fs-mode');
    document.body.style.overflow = 'hidden';
    S.zoom = fitPageZoom();
  }else{
    wrap.classList.remove('fs');
    document.body.classList.remove('fs-mode');
    document.body.style.overflow = '';
    if(S.fsZoom) S.zoom = S.fsZoom;
  }
  $('fullBtn').innerHTML = fsIconSvg(on ? 'x' : 'expand');
  syncBar();
  refreshPreview();
}
document.addEventListener('keydown', e=>{
  if(e.key === 'Escape' && document.body.classList.contains('fs-mode')){ setFullscreen(false); return; }
  const tag = (e.target && e.target.tagName) || '';
  if(/^(INPUT|TEXTAREA|SELECT)$/.test(tag)) return;
  const mod = e.ctrlKey || e.metaKey;
  if(mod && !e.shiftKey && (e.key === 'z' || e.key === 'Z')){ e.preventDefault(); undo(); return; }
  if(mod && (e.key === 'y' || e.key === 'Y' || (e.shiftKey && (e.key === 'z' || e.key === 'Z')))){
    e.preventDefault(); redo(); return;
  }
});
function goPage(delta){
  if(!S.pages || !S.pages.length) return;
  const next = S.page + delta;
  if(next < 0 || next >= S.pages.length) return;
  S.page = next; S.hi = null; syncSurnameChk(); refreshPreview();
}
['prevPage','prevPageSide','prevPageBar'].forEach(id=>{
  const el = $(id); if(el) el.addEventListener('click', ()=>goPage(-1));
});
['nextPage','nextPageSide','nextPageBar'].forEach(id=>{
  const el = $(id); if(el) el.addEventListener('click', ()=>goPage(1));
});
$('zoomIn').addEventListener('click', ()=>{ S.zoom = Math.min(3, +(S.zoom+0.2).toFixed(2)); refreshPreview(); });
$('zoomOut').addEventListener('click', ()=>{ S.zoom = Math.max(0.6, +(S.zoom-0.2).toFixed(2)); refreshPreview(); });
$('zoomTxt').addEventListener('click', ()=>{ S.zoom = fitPageZoom(); refreshPreview(); });

/* 缩放：Ctrl+滚轮，或笔记本触摸板双指捏合（浏览器会把它报成 ctrl+wheel）。
   普通滚轮不拦，仍然让页面正常滚动。 */
$('canvasWrap').addEventListener('wheel', e=>{
  if(!e.ctrlKey) return;
  e.preventDefault();
  const step = e.deltaY < 0 ? 0.1 : -0.1;
  const next = Math.min(3, Math.max(0.6, +(S.zoom + step).toFixed(2)));
  if(next === S.zoom) return;
  S.zoom = next;
  refreshPreview();
}, {passive:false});

/* 平移：放大后按住右键（或中键）拖动。左键始终留给画框，不抢主功能。 */
let panning = null;
$('canvasWrap').addEventListener('mousedown', e=>{
  const isPanBtn = (e.button === 0 && S.mode === 'pan');
  if(e.button !== 2 && e.button !== 1 && !isPanBtn) return;
  const w = $('canvasWrap');
  if(!$('pageImg').src) return;
  e.preventDefault();
  panning = {x:e.clientX, y:e.clientY, l:w.scrollLeft, t:w.scrollTop};
  w.style.cursor = 'grabbing';
});
$('canvasWrap').addEventListener('contextmenu', e=>{ if(panning || S.zoom > 1.01) e.preventDefault(); });
window.addEventListener('mousemove', e=>{
  if(!panning) return;
  const w = $('canvasWrap');
  w.scrollLeft = panning.l - (e.clientX - panning.x);
  w.scrollTop  = panning.t - (e.clientY - panning.y);
});
window.addEventListener('mouseup', e=>{
  if(e.button !== 2 && e.button !== 1 && e.button !== 0) return;
  if(panning){ panning = null; $('canvasWrap').style.cursor = ''; }
});
$('maskPreview').addEventListener('change', e=>{ S.mask = e.target.checked; refreshPreview(); });

/* ===== 定稿 OPPO 圆标效果条：点「像素」胶囊直接在内嵌圆标条里换效果 ===== */
let OPPO_OPEN = false, OPPO_BACKUP = null;
const OPPO_ITEMS = [['pixel','pixel','像素'],['blur','blur','模糊'],['smear','erase','擦色'],['dots','dots','圆点']];
function oppoGlyph(k){
  if(k === 'pixel') return '<svg width="24" height="24" viewBox="0 0 24 24"><rect x="4" y="4" width="7.4" height="7.4" rx="1" fill="#fff"/><rect x="12.6" y="12.6" width="7.4" height="7.4" rx="1" fill="#fff"/><rect x="12.6" y="4" width="7.4" height="7.4" rx="1" fill="none" stroke="#CBD5E1" stroke-width="1.6"/><rect x="4" y="12.6" width="7.4" height="7.4" rx="1" fill="none" stroke="#CBD5E1" stroke-width="1.6"/></svg>';
  if(k === 'blur') return '<span class="blur-orb"></span>';
  if(k === 'erase') return '<svg width="26" height="24" viewBox="0 0 26 24"><path d="M4 6.5c4-2 8 2 16-0.5M3 12c4-2.2 9 2.2 19-0.8M4 17.5c4-2 8 2 15-0.8" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg>';
  return '<svg width="25" height="25" viewBox="0 0 25 25"><circle cx="8.5" cy="8.5" r="3" fill="#fff"/><circle cx="16.5" cy="8.5" r="3" fill="none" stroke="#fff" stroke-width="1.7"/><circle cx="8.5" cy="16.5" r="3" fill="none" stroke="#fff" stroke-width="1.7"/><circle cx="16.5" cy="16.5" r="3" fill="#fff"/></svg>';
}
function renderOppoBar(){
  const slot = $('oppoDSlot'); if(!slot) return;
  if(!OPPO_OPEN){ slot.innerHTML = ''; return; }
  const cur = S.maskStyle || 'pixel';
  slot.innerHTML = '<div class="oppo-bar" role="toolbar" aria-label="打码效果"><div class="oppo-circles">' +
    OPPO_ITEMS.map(([key, gk, label]) => '<button type="button" class="oppo-item' + (key === cur ? ' active' : '') + '" data-opstyle="' + key + '"><span class="oppo-circle">' + oppoGlyph(gk) + '</span><span class="oppo-lab">' + T(label, key==='pixel'?'Pixel':key==='blur'?'Blur':key==='smear'?'Smear':'Dots') + '</span></button>').join('') +
    '</div><div class="oppo-foot"><button type="button" class="oppo-act" id="oppoCancel">' + T('取消','Cancel') + '</button><span class="oppo-title">' + T('打码效果','Mask effect') + '</span><button type="button" class="oppo-act done" id="oppoDone">' + T('完成','Done') + '</button></div></div>';
  slot.querySelectorAll('[data-opstyle]').forEach(btn=>{
    btn.addEventListener('click', ()=>{
      S.maskStyle = btn.getAttribute('data-opstyle');
      const lab = $('styleTopLabel'); if(lab) lab.textContent = (STYLE_OPTS.find(x=>x.id===S.maskStyle)||STYLE_OPTS[0])[LANG==='en'?'en':'zh'];
      refreshPreview();
      renderOppoBar();
    });
  });
  $('oppoCancel').addEventListener('click', ()=>closeOppoBar(false));
  $('oppoDone').addEventListener('click', ()=>closeOppoBar(true));
}
function toggleOppoBar(){
  if(OPPO_OPEN){ closeOppoBar(false); return; }
  OPPO_BACKUP = S.maskStyle || 'pixel';
  OPPO_OPEN = true;
  renderOppoBar();
}
async function closeOppoBar(commit){
  OPPO_OPEN = false;
  if(!commit && OPPO_BACKUP){
    S.maskStyle = OPPO_BACKUP;
    refreshPreview();
  }
  const changed = (OPPO_BACKUP && OPPO_BACKUP !== S.maskStyle) || !!commit;
  OPPO_BACKUP = null;
  renderOppoBar();
  if(S.maskStyle){
    try{
      await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({maskStyle:S.maskStyle})});
      await loadCfg();
    }catch(e){}
  }
}
function setMode(m){
  S.mode = m || 'pan';
  S.drawing = (S.mode !== 'pan');
  $('panBtn').classList.toggle('active', S.mode === 'pan');
  $('drawBtn').classList.toggle('active', S.mode === 'draw');
  $('eraseBtn').classList.toggle('active', S.mode === 'erase');
  $('canvasWrap').classList.toggle('draw', S.mode === 'draw');
  if(S.mode === 'draw') toast(T('手动框选：拖动框出要打码的区域，放大镜帮你对准', 'Box: drag to mark an area; the loupe helps you aim'));
  if(S.mode === 'erase') toast(T('橡皮擦：拖动只擦掉误框的一小块，旁边该打的内容不动', 'Eraser: drag to restore just one small spot; nearby masks stay'));
}
$('drawBtn').addEventListener('click', ()=>setMode('draw'));
$('eraseBtn').addEventListener('click', ()=>setMode('erase'));

/* 姓氏也打码：只换矩形，不重新识别。
   后端在识别期就把两个矩形都算好了（rect / rectFull），这里本地对调一份，
   再让服务端也换成同一套，预览和清单立刻跟着变。 */
function syncSurnameChk(){
  if(!S.doc) return;
  const el = $('surnameChk'); if(!el) return;
  const p = S.page || 0;
  const pm = S.doc.namePageFull || {};
  el.checked = (p in pm) ? !!pm[p] : !!S.doc.nameFull;
}
$('surnameChk').addEventListener('change', async e=>{
  const on = !!e.target.checked;
  const scope = ($('surnameScope') && $('surnameScope').value) || 'doc';
  try{
    const res = await api('/api/namescope', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({doc:S.docId, includeSurname:on, scope:scope, page:S.page})});
    if(!res || res.ok === false) throw new Error(T('设置没能保存', 'Setting not saved'));
    if(res.doc) applyDoc(res.doc, {keepSel:true});
    else {
      S.findings.forEach(f=>{
        if(f.type!=='name' || !f.rectFull) return;
        const cur = f.rect; f.rect = f.rectFull; f.rectFull = cur;
        const nm = f.fullName || f.text || '';
        const kk = f.nameKeep || 1;
        f.mask = on ? '*'.repeat(Math.max(2, nm.length))
                    : (nm.slice(0, kk) + '*'.repeat(Math.max(1, nm.length - kk)));
      });
      renderList(); refreshPreview();
    }
    if(CFG && scope === 'global') CFG.maskSurname = on;
    if(scope === 'global'){ const ss = $('setSurname'); if(ss) ss.checked = on; }
    syncSurnameChk();
    renderList(); refreshPreview();
    toast(on ? T('姓氏也一起打码了', 'Surnames are masked too')
             : T('已恢复：只遮名字、保留姓氏', 'Back to given name only'));
  }catch(err){
    e.target.checked = !on;
    toast(err.message || T('切换失败', 'Switch failed'), true);
  }
});

/* 双击方框：取消 / 恢复这一处打码（自动识别的框和手动框都支持） */
$('canvasWrap').addEventListener('dblclick', async e=>{
  const img = $('pageImg');
  if(!img || !img.src) return;
  if(S.mode==='erase'){
    const es = S.erasers[S.page] || [];
    if(!es.length) return;
    const before = snapshot();
    es.pop(); finishEdit(before, 'all');
    try{ await api('/api/erase/undo', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({doc:S.docId, page:S.page})}); }catch(_err){}
    toast(T('已撤销最后一笔擦除', 'Last erase undone'));
    return;
  }
  if(!S.findings.length) return;
  const r = img.getBoundingClientRect();
  if(e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom) return;
  const x = (e.clientX - r.left) / S.zoom;
  const y = (e.clientY - r.top) / S.zoom;
  const pad = 6 / S.zoom;               // 小框也点得中
  let hit = null;
  for(let i = S.findings.length - 1; i >= 0; i--){   // 从上往下找，后画的优先
    const f = S.findings[i];
    if(f.page !== S.page) continue;
    const b = f.rect;
    if(x >= b[0]-pad && x <= b[2]+pad && y >= b[1]-pad && y <= b[3]+pad){ hit = f; break; }
  }
  if(!hit) return;
  // 双击落在已经被橡皮擦恢复的区域上：这里本来就没有马赛克，不能再当成
  // 「取消这处打码」——否则界面显示已取消，导出却仍是擦除结果，状态对不上。
  const hitSeq = hit.seq == null ? 0 : hit.seq;
  const erasedHere = (S.erasers[S.page] || []).some(en=>{
    const eseq = en[4] == null ? 1e9 : en[4];
    return eseq > hitSeq && x >= en[0]-pad && x <= en[2]+pad && y >= en[1]-pad && y <= en[3]+pad;
  });
  if(erasedHere){
    toast(T('这里已经擦除，导出时保持原样', 'This spot is already erased'));
    return;
  }
  e.preventDefault();
  const before = snapshot();
  const wasOn = S.sel.has(hit.id);
  if(wasOn) S.sel.delete(hit.id); else S.sel.add(hit.id);
  S.hi = wasOn ? null : hit.id;
  finishEdit(before, 'all');
  toast((wasOn ? T('已取消这处打码：', 'Mask removed: ') : T('已恢复这处打码：', 'Mask restored: ')) + labelOf(hit));
});

/* 手动框选 / 橡皮擦：共用拖动与放大镜 */
let band=null, startPt=null, loupe=null;
function updateLoupe(e){
  const img = $('pageImg'); if(!img.src) return;
  if(!loupe){ loupe=document.createElement('div'); loupe.className='loupe'; document.body.appendChild(loupe); }
  const r = img.getBoundingClientRect();
  const z = 3, size = 120;
  loupe.style.backgroundImage = 'url("' + img.src + '")';
  loupe.style.backgroundSize = Math.round(r.width*z)+'px '+Math.round(r.height*z)+'px';
  loupe.style.backgroundPosition = (-Math.round((e.clientX-r.left)*z-size/2))+'px '+
                                   (-Math.round((e.clientY-r.top)*z-size/2))+'px';
  loupe.style.left = Math.min(window.innerWidth-130, e.clientX+16)+'px';
  loupe.style.top  = Math.max(4, e.clientY-140)+'px';
  // 镜里同步画出正在拉的那条虚线框。坐标换算和 backgroundPosition 同一套：
  // 内容点相对 img 的偏移 × z，再减去「镜心对准的指下点」，最后挪到圆心。
  let box = loupe.querySelector('.lbox');
  if(!box){ box = document.createElement('div'); box.className = 'lbox'; loupe.appendChild(box); }
  if(band){
    const br = band.getBoundingClientRect();
    const bw = br.width * z, bh = br.height * z;
    box.className = 'lbox' + (S.mode === 'erase' ? ' erase' : '');
    box.style.display = (bw < 1 || bh < 1) ? 'none' : 'block';
    box.style.left = ((br.left - e.clientX) * z + size/2) + 'px';
    box.style.top  = ((br.top  - e.clientY) * z + size/2) + 'px';
    box.style.width = bw + 'px';
    box.style.height = bh + 'px';
  } else {
    box.style.display = 'none';
  }
}
function hideLoupe(){ if(loupe){ loupe.remove(); loupe=null; } }
$('canvasWrap').addEventListener('mousedown', e=>{
  if(!S.drawing || e.button!==0) return;
  const img = $('pageImg'); if(!img.src) return;
  const r = img.getBoundingClientRect();
  if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom) return;
  e.preventDefault();
  startPt = {x:e.clientX, y:e.clientY};
  band = document.createElement('div');
  band.className = 'band' + (S.mode==='erase' ? ' erase' : '');
  document.body.appendChild(band);
  drawBand(startPt, startPt); updateLoupe(e);
});
$('canvasWrap').addEventListener('mousemove', e=>{
  if(band && startPt){ drawBand(startPt, {x:e.clientX, y:e.clientY}); updateLoupe(e); }
});
window.addEventListener('mouseup', async e=>{
  hideLoupe();
  if(!band || !startPt) return;
  const end = {x:e.clientX, y:e.clientY};
  band.remove(); band=null;
  const p0 = startPt; startPt=null;
  const img = $('pageImg'); const r = img.getBoundingClientRect();
  const x0 = Math.min(p0.x,end.x), y0 = Math.min(p0.y,end.y);
  const x1 = Math.max(p0.x,end.x), y1 = Math.max(p0.y,end.y);
  if(x1-x0 < 4 || y1-y0 < 4) return;
  const rect = [ (x0-r.left)/S.zoom, (y0-r.top)/S.zoom, (x1-r.left)/S.zoom, (y1-r.top)/S.zoom ];
  const before = snapshot();
  try{
    if(S.mode==='erase'){
      const res = await api('/api/erase', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({doc:S.docId, page:S.page, rect:rect})});
      // 第 5 位是「画这一笔时的序号」：擦除只影响它之前就存在的打码块，
      // 之后补画的框还能正常打码（后端按 seq 比较，见 redact）。
      (S.erasers[S.page] = S.erasers[S.page] || []).push(rect.concat([res.seq]));
      finishEdit(before, 'all');
      toast(T('已擦掉这一小块，旁边的打码还在', 'Spot restored; nearby masks kept'));
    }else{
      const res = await api('/api/manual', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({doc:S.docId, page:S.page, rect:rect})});
      S.findings.push({id:res.id, type:'manual', label:T('手动框选', 'Manual box'),
        mask:T('手动框选区域', 'Manual area'), page:S.page, rect:rect, note:'manual',
        seq:res.seq});
      S.sel.add(res.id); S.hi = res.id; S.manualOff.delete(res.id);
      finishEdit(before, 'all'); toast(T('已添加手动打码区域', 'Manual mask added'));
    }
  }catch(err){ toast(err.message, true); }
});
function drawBand(a,b){
  const x=Math.min(a.x,b.x), y=Math.min(a.y,b.y), w=Math.abs(a.x-b.x), h=Math.abs(a.y-b.y);
  band.style.left=x+'px'; band.style.top=y+'px'; band.style.width=w+'px'; band.style.height=h+'px';
}

/* ---------- 设置 / 保存位置 ---------- */
let CFG = {saveDir:'', rememberDir:true, noAsk:false, defaultDir:'', effectiveDir:'',
           lang:'zh', autoCheck:true, updateSource:'auto', resolvedSource:'gitee',
           storeBuild:false, storeUrl:'', storeVersion:'',
           catsOff:[], catsRemember:false};

async function loadCfg(){
  try{
    const q = S.docId ? ('?doc=' + encodeURIComponent(S.docId)) : '';
    CFG = await api('/api/settings' + q);
    if(CFG && CFG.maskStyle) S.maskStyle = CFG.maskStyle;
  }catch(e){}
  applyStoreUI();
  return CFG;
}

/* 商店特供版：把版本行标成「商店版」并显示商店映射版本号。
   普通版什么都不改，保持 __VERSION__ 原样。 */
function applyStoreUI(){
  if (!CFG || !CFG.storeBuild) return;
  const label = $('verLabel1');
  if (label) label.textContent = T('当前商店版', 'Store build');
  const cur = $('curVer');
  if (cur && CFG.storeVersion) cur.textContent = CFG.storeVersion;
  const note = $('verNote');
  if (note) note.textContent = T('微软商店版 · 更新由商店托管 · 本地处理不上传文件',
    'Microsoft Store edition · updates managed by Store · files stay local');
}

/* 更新方式 / 更新源：点一下立刻存盘，不用按「保存」
   商店特供版：更新由 Microsoft Store 托管，这两段控件选了也不生效，直接隐藏。 */
function syncUpdSeg(){
  const store = !!(CFG && CFG.storeBuild);
  const oldSec = $('updModeSeg') && $('updModeSeg').closest('.set-sec');
  if (oldSec) oldSec.hidden = store;
  if (store) return;
  const mode = (CFG.autoCheck === false) ? 'manual' : 'auto';
  document.querySelectorAll('#updModeSeg .seg-btn').forEach(b=>{
    b.classList.toggle('on', b.dataset.updmode === mode);
  });
  let src = (CFG.updateSource || 'auto').toLowerCase();
  if (!['gitee', 'cnb', 'atomgit', 'github'].includes(src)) src = 'auto';
  document.querySelectorAll('#updSrcSeg .seg-btn').forEach(b=>{
    b.classList.toggle('on', b.dataset.updsrc === src);
  });
}
async function saveUpdSeg(patch){
  syncUpdSeg();
  try{
    await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify(patch)});
    await loadCfg();
    toast(T('设置已保存', 'Settings saved'));
  }catch(e){ toast(e.message, true); }
  syncUpdSeg();
  renderAskTypeChips();
  if (UPD) renderUpdate();
}
$('updModeSeg').addEventListener('click', e=>{
  const b = e.target.closest('.seg-btn');
  if(!b) return;
  const auto = b.dataset.updmode !== 'manual';
  if (auto === (CFG.autoCheck !== false)) return;
  CFG.autoCheck = auto;
  saveUpdSeg({autoCheck: auto});
});
$('updSrcSeg').addEventListener('click', e=>{
  const b = e.target.closest('.seg-btn');
  if(!b) return;
  const cur = ['gitee', 'cnb', 'atomgit', 'github'].includes((CFG.updateSource || '').toLowerCase())
    ? CFG.updateSource.toLowerCase() : 'auto';
  if (b.dataset.updsrc === cur) return;
  CFG.updateSource = b.dataset.updsrc;
  saveUpdSeg({updateSource: b.dataset.updsrc});
});

async function pickDir(inputId){
  const cur = ($(inputId).value || '').trim();
  try{
    const r = await api('/api/pickdir', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({initial:cur})});
    if(r.path){ $(inputId).value = r.path; }
    else if(r.status === 'error'){
      toast(T('打不开系统的选择框，可以直接把文件夹路径粘贴到输入框里', 'Could not open the folder picker — paste the path into the box instead'), true);
    }
  }catch(e){ toast(e.message, true); }
}

async function saveCopyAs(token, initial){
  try{
    const r = await api('/api/pickdir', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({initial:initial || ''})});
    if(r.status === 'cancel') return;
    if(!r.path) return toast(T('打不开系统的选择框', 'Could not open the folder picker'), true);
    const res = await api('/api/copyout', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({token:token, dir:r.path})});
    toast(T('已另存到 ', 'Saved a copy to ') + res.path);
  }catch(e){ toast(e.message, true); }
}

async function doRender(opt){
  if(!S.sel.size && !PENDING) return;
  jobShow(PENDING ? T('正在按页导出…', 'Exporting selected pages…')
                  : T('正在生成打码 PDF…', 'Generating masked PDF…'));
  try{
    const body = {doc:S.docId, ids:[...S.sel], erasers:S.erasers,
                  style:S.maskStyle || 'pixel'};
    if(PENDING){
      // 按页导出：pages 是点选顺序（0 基），后端去重、保序、剔越界
      body.pages = PENDING.pages;
      body.mode = PENDING.mode;
      body.format = PENDING.format;
    }
    if(opt){ body.dir = opt.dir || ''; body.remember = !!opt.remember; body.noAsk = !!opt.noAsk; }
    const d = await api('/api/render', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify(body)});
    jobHide();
    PENDING = null;
    if(opt) await loadCfg();
    showResult(d);
  }catch(e){ jobHide(); PENDING = null; toast(e.message, true); }
}

/* ---------- 按页导出 ----------
   与安卓端 core/PageExport.kt 同一套规则：点选顺序就是输出顺序、重复点=取消、
   越界页剔除；三种方式（合并 PDF / 每页 PDF / 每页图片）、PNG 或 JPG。
   缩略图走 /api/preview 同一条渲染路径，看到的就是打码后的样子。 */
let PENDING = null;             // 待执行的按页导出 {pages, mode, format}
const PX = {pages:[], mode:0, fmt:0};
const PX_MERGED = 0, PX_PDFS = 1, PX_IMAGES = 2;

function pxExt(){ return PX.mode === PX_IMAGES ? (PX.fmt === 1 ? 'jpg' : 'png') : 'pdf'; }
function pxCountFiles(){ return PX.mode === PX_MERGED ? 1 : PX.pages.length; }

function pxFill(){
  const n = PX.pages.length, files = pxCountFiles();
  $('pxCount').textContent = T('共 ' + S.pages.length + ' 页 · 已选 ' + n + ' 页',
                               S.pages.length + ' pages · ' + n + ' picked');
  let note;
  if(!n) note = T('还没有选择页面，先点上面的缩略图。', 'No page picked yet — tap a preview above.');
  else if(n === 1 && PX.mode === PX_IMAGES)
    note = T('将导出 1 张 ' + pxExt().toUpperCase() + ' 图片。', '1 ' + pxExt().toUpperCase() + ' image will be created.');
  else if(n === 1 && PX.mode === PX_MERGED)
    note = T('将导出 1 个单页 PDF。', '1 single-page PDF will be created.');
  else if(files === 1)
    note = T('将导出 1 个 PDF（共 ' + n + ' 页）。', '1 PDF with ' + n + ' pages.');
  else
    note = T('将导出 ' + n + ' 个文件，保存时选一个文件夹。',
             n + ' files will be created in one folder you choose.');
  $('pxNote').textContent = note;
  $('pxNote').style.color = n ? '' : 'var(--danger)';
  $('pxOk').disabled = !n;
  $('pxOk').textContent = files > 1 ? T('导出 ' + files + ' 个文件', 'Export ' + files + ' files')
                                    : T('导出', 'Export');
  $('pxFmtWrap').hidden = PX.mode !== PX_IMAGES;
}

function pxPaint(){
  document.querySelectorAll('#pxGrid .px-card').forEach(card=>{
    const k = PX.pages.indexOf(+card.dataset.page);
    card.classList.toggle('on', k >= 0);
    const ord = card.querySelector('.px-ord');
    if(ord) ord.textContent = k >= 0 ? String(k + 1) : '';
  });
}

function pxBuildGrid(){
  const g = $('pxGrid'); g.innerHTML = '';
  const selIds = [...S.sel].join(',');
  const hits = {};
  S.findings.forEach(f=>{ hits[f.page] = (hits[f.page] || 0) + 1; });
  for(let i = 0; i < S.pages.length; i++){
    const card = document.createElement('div');
    card.className = 'px-card'; card.dataset.page = i;
    const img = document.createElement('img');
    img.alt = ''; img.loading = 'lazy'; img.decoding = 'async';
    // boxes=0：缩略图里不画彩色标记框，只显示打码后的页面本身
    img.src = '/api/preview?' + new URLSearchParams({doc:S.docId, page:i, zoom:0.5,
      sel:selIds, mask:'1', boxes:'0', style:S.maskStyle||'pixel',
      t:Date.now()}).toString();
    img.onerror = ()=>{ img.replaceWith(pxPlaceholder(i)); };
    card.appendChild(img);
    const tag = document.createElement('span');
    tag.className = 'px-tag'; tag.textContent = T('第 ' + (i + 1) + ' 页', 'P' + (i + 1));
    card.appendChild(tag);
    const ord = document.createElement('span');
    ord.className = 'px-ord'; card.appendChild(ord);
    if(hits[i]){
      const h = document.createElement('span');
      h.className = 'px-hit';
      h.textContent = T(hits[i] + ' 处打码', hits[i] + ' masked');
      card.appendChild(h);
    }
    card.addEventListener('click', ()=>pxToggle(i));
    g.appendChild(card);
  }
}

function pxPlaceholder(i){
  const d = document.createElement('div');
  d.className = 'px-ph'; d.textContent = T('第 ' + (i + 1) + ' 页', 'P' + (i + 1));
  return d;
}

function pxToggle(i){
  const k = PX.pages.indexOf(i);
  if(k >= 0) PX.pages.splice(k, 1); else PX.pages.push(i);   // 点选顺序 = 输出顺序
  pxPaint(); pxFill();
}

/* ---------- 手写体增强（实验，可选模型，增量追加） ---------- */
const HW = {pages:new Set(), scope:'all', timer:0, status:null, busy:false};
function hwClose(){
  clearTimeout(HW.timer); HW.timer = 0;
  $('hwMask').hidden = true;
}
function hwRenderGrid(){
  const g = $('hwGrid'); g.innerHTML = '';
  for(let i=0;i<S.pages.length;i++){
    const card = document.createElement('div');
    card.className = 'px-card' + (HW.pages.has(i)?' on':'');
    card.dataset.page = i;
    const img = document.createElement('img');
    img.alt=''; img.loading='lazy';
    img.src = '/api/preview?' + new URLSearchParams({doc:S.docId, page:i, zoom:0.5,
      sel:[...S.sel].join(','), mask:'1', boxes:'0', style:S.maskStyle||'pixel', t:Date.now()}).toString();
    card.appendChild(img);
    const tag = document.createElement('span'); tag.className='px-tag';
    tag.textContent = T('第 '+(i+1)+' 页', 'P'+(i+1)); card.appendChild(tag);
    const ord = document.createElement('span'); ord.className='px-ord';
    const k = [...HW.pages].indexOf(i);
    ord.textContent = k>=0 ? String(k+1) : ''; card.appendChild(ord);
    card.addEventListener('click', ()=>{
      if(HW.pages.has(i)) HW.pages.delete(i); else HW.pages.add(i);
      card.classList.toggle('on', HW.pages.has(i));
      const o = card.querySelector('.px-ord');
      const idx = [...HW.pages].indexOf(i);
      if(o) o.textContent = idx>=0 ? String(idx+1) : '';
      $('hwCount').textContent = T('已选 '+HW.pages.size+' 页', HW.pages.size+' pages selected');
    });
    g.appendChild(card);
  }
  $('hwCount').textContent = T('已选 '+HW.pages.size+' 页', HW.pages.size+' pages selected');
}
function hwPaint(){
  const st = HW.status || {};
  const mb = ((st.size||0)/1048576).toFixed(1);
  $('hwInfo').innerHTML = esc(T('模型：', 'Model: ')) + esc(st.name||'') +
    ' · ' + T('体积约 ', 'about ') + mb + ' MB · ' + esc(st.license||'Apache-2.0') +
    '<br>' + T('来源：GitHub、Gitee、CNB、AtomGit 公开 Release（只下载模型，不上传文档）；存放在用户数据目录，应用升级不会丢失。',
                'Source: public GitHub / Gitee / CNB / AtomGit releases (downloads the model only, never uploads your document); kept in the user data folder so app updates do not lose it.') +
    '<br>' + T('当前存放位置：', 'Storage: ') + esc(st.dir||'');
  const dl = $('hwDlWrap');
  if(st.ready){
    dl.hidden = true;
    $('hwChoose').hidden = false; $('hwStart').hidden = false; $('hwDownload').hidden = true;
    $('hwIntro').textContent = T('模型已就绪。选择范围后再扫一遍：只追加新命中，不删除或重复已有结果。',
      'Model ready. Pick pages and scan again: only new items are added, nothing is removed or duplicated.');
    $('hwPickWrap').hidden = HW.scope !== 'pick';
    if(HW.scope === 'pick') hwRenderGrid();
  } else if(st.running || HW.busy){
    dl.hidden = false; $('hwChoose').hidden = true; $('hwStart').hidden = true;
    $('hwDownload').hidden = true;
    const done = st.done||0, total = st.total||st.size||1;
    const pc = Math.min(100, Math.round(done*100/total));
    $('hwBar').style.width = pc+'%';
    $('hwPct').textContent = pc + '%  (' + (done/1048576).toFixed(1) + ' / ' + (total/1048576).toFixed(1) + ' MB)';
    $('hwDlNote').textContent = T('正在从公开仓库下载模型并校验 SHA256…下载完成前可以取消，文档不会上传。',
      'Downloading from the public release and verifying SHA256… you can cancel; your document is never uploaded.');
    clearTimeout(HW.timer); HW.timer = setTimeout(()=>hwPoll(), 500);
  } else {
    dl.hidden = !(st.error);
    if(st.error){ $('hwBar').style.width='0%'; $('hwPct').textContent='0%';
      $('hwDlNote').textContent = T('上次下载失败：', 'Last download failed: ') + st.error; }
    $('hwChoose').hidden = true; $('hwStart').hidden = true;
    $('hwDownload').hidden = false;
    $('hwIntro').textContent = T('首次使用需下载手写增强模型包（实验功能，准确率有限，认不出的手写仍可手动框选）。',
      'First use downloads the handwritten-enhance model (experimental; accuracy is limited and manual boxes still work).');
  }
}
async function hwPoll(){
  try{ HW.status = await api('/api/handwrite/status'); }catch(e){}
  if($('hwMask').hidden) return;
  HW.busy = false;
  hwPaint();
}
async function hwOpen(){
  if(!S.docId) return;
  HW.pages = new Set(); HW.scope = 'all'; HW.busy = false;
  document.querySelectorAll('#hwScopeSeg .seg-btn').forEach(b=>
    b.classList.toggle('on', b.dataset.hwscope === 'all'));
  $('hwMask').hidden = false;
  $('hwChoose').hidden = true; $('hwStart').hidden = true; $('hwDownload').hidden = true;
  $('hwDlWrap').hidden = true;
  try{ HW.status = await api('/api/handwrite/status'); }catch(e){ toast(e.message, true); hwClose(); return; }
  if($('hwMask').hidden) return;
  hwPaint();
}
async function hwStart(){
  if(!S.docId) return;
  let pages = null;
  if(HW.scope === 'pick'){
    pages = [...HW.pages].sort((a,b)=>a-b);
    if(!pages.length){ toast(T('请至少选择一页', 'Pick at least one page'), true); return; }
  }
  const before = snapshot();
  hwClose();
  $('hwBtn').disabled = true;
  jobShow(T('正在手写增强…', 'Enhancing handwriting…'));
  try{
    const r = await api('/api/handwrite/scan', {method:'POST',
      headers:{'Content-Type':'application/json'},
      body:JSON.stringify({doc:S.docId, pages:pages})});
    jobHide();
    const added = r.newIds || [];
    if(!added.length){
      toast(T('没有发现新的手写内容（已与现有结果去重）', 'No new handwritten items (deduplicated)'));
      return;
    }
    applyDoc(r.payload, {keepSel:true});
    added.forEach(id=>{
      const f = S.findings.find(x=>x.id===id);
      if(f && !f.suspect && !f.white) S.sel.add(f.id);
    });
    S.hist.push(before);
    if(S.hist.length > 120) S.hist.shift();
    S.fut.length = 0;
    renderList(); renderCatBar(); renderStats(S.stats); renderAskBar(); syncHistBtns(); syncBar(); refreshPreview();
    toast(T('手写增强新增 ' + added.length + ' 处', 'Handwritten enhance added ' + added.length));
  }catch(e){ jobHide(); toast(e.message, true); }
  finally{ $('hwBtn').disabled = false; }
}
$('hwBtn').addEventListener('click', hwOpen);
$('hwCancel').addEventListener('click', hwClose);
$('hwMask').addEventListener('click', e=>{ if(e.target === $('hwMask')) hwClose(); });
$('hwDownload').addEventListener('click', async ()=>{
  try{
    HW.busy = true;
    HW.status = await api('/api/handwrite/download', {method:'POST',
      headers:{'Content-Type':'application/json'}, body:'{}'});
    hwPaint();
  }catch(e){ HW.busy = false; toast(e.message, true); }
});
$('hwStart').addEventListener('click', hwStart);
$('hwScopeSeg').addEventListener('click', e=>{
  const b = e.target.closest('.seg-btn'); if(!b) return;
  HW.scope = b.dataset.hwscope;
  document.querySelectorAll('#hwScopeSeg .seg-btn').forEach(x=>x.classList.toggle('on', x === b));
  $('hwPickWrap').hidden = HW.scope !== 'pick';
  if(HW.scope === 'pick') hwRenderGrid();
});
$('hwAll').addEventListener('click', ()=>{
  HW.pages = new Set(S.pages.map((_,i)=>i)); hwRenderGrid();
});
$('hwNone').addEventListener('click', ()=>{
  HW.pages = new Set(); hwRenderGrid();
});

function pxOpen(){
  if(!S.docId) return;
  PX.pages = []; PX.mode = PX_MERGED; PX.fmt = 0;
  document.querySelectorAll('#pxModeSeg .seg-btn').forEach(b=>
    b.classList.toggle('on', +b.dataset.pxmode === PX.mode));
  document.querySelectorAll('#pxFmtSeg .seg-btn').forEach(b=>
    b.classList.toggle('on', +b.dataset.pxfmt === PX.fmt));
  pxBuildGrid(); pxFill();
  $('pageExpMask').hidden = false;
}

$('pageExportBtn').addEventListener('click', pxOpen);
$('pxCancel').addEventListener('click', ()=>{ $('pageExpMask').hidden = true; });
$('pageExpMask').addEventListener('click', e=>{
  if(e.target === $('pageExpMask')) $('pageExpMask').hidden = true;
});
$('pxAll').addEventListener('click', ()=>{
  PX.pages = S.pages.map((_, i)=>i); pxPaint(); pxFill();
});
$('pxNone').addEventListener('click', ()=>{ PX.pages = []; pxPaint(); pxFill(); });
$('pxRev').addEventListener('click', ()=>{
  PX.pages.reverse(); pxPaint(); pxFill();
});
$('pxModeSeg').addEventListener('click', e=>{
  const b = e.target.closest('.seg-btn'); if(!b) return;
  PX.mode = +b.dataset.pxmode;
  document.querySelectorAll('#pxModeSeg .seg-btn').forEach(x=>
    x.classList.toggle('on', x === b));
  pxFill();
});
$('pxFmtSeg').addEventListener('click', e=>{
  const b = e.target.closest('.seg-btn'); if(!b) return;
  PX.fmt = +b.dataset.pxfmt;
  document.querySelectorAll('#pxFmtSeg .seg-btn').forEach(x=>
    x.classList.toggle('on', x === b));
  pxFill();
});
$('pxOk').addEventListener('click', async ()=>{
  if(!PX.pages.length) return;
  // 确认前再洗一次：越界页、重复页在这时候可能已经变了（同安卓端）
  const pages = PX.pages.filter((p, i)=>p >= 0 && p < S.pages.length && PX.pages.indexOf(p) === i);
  $('pageExpMask').hidden = true;
  PENDING = {pages:pages, mode:PX.mode, format:PX.fmt};
  await loadCfg();
  if(CFG.noAsk && CFG.effectiveDir){
    doRender({dir:CFG.effectiveDir, remember:true, noAsk:true});
    return;
  }
  const def = CFG.saveDir || S.outDir || CFG.defaultDir || '';
  $('savePath').value = def;
  $('optRemember').checked = CFG.rememberDir !== false;
  $('optNoAsk').checked = !!CFG.noAsk;
  $('saveSub').textContent = T('导出的文件会存到这个文件夹，原文件不会被改动。',
                               'Exported files go into this folder; the original is never modified.');
  $('saveMask').hidden = false;
  $('savePath').focus();
});

/* 生成：先决定要不要问保存位置 */
$('goBtn').addEventListener('click', async ()=>{
  if(!S.sel.size) return;
  PENDING = null;                     // 普通「生成打码 PDF」永远整份导出
  await loadCfg();
  $('saveSub').textContent = T('打码后的 PDF 会存到这个文件夹，原文件不会被改动。',
                               'The masked PDF goes into this folder; the original is never modified.');
  if(CFG.noAsk && CFG.effectiveDir){
    doRender({dir:CFG.effectiveDir, remember:true, noAsk:true});
    return;
  }
  const def = CFG.saveDir || S.outDir || CFG.defaultDir || '';
  $('savePath').value = def;
  $('optRemember').checked = CFG.rememberDir !== false;
  $('optNoAsk').checked = !!CFG.noAsk;
  $('saveMask').hidden = false;
  $('savePath').focus();
});

$('saveBrowse').addEventListener('click', ()=>pickDir('savePath'));
$('saveCancel').addEventListener('click', ()=>{
  $('saveMask').hidden = true;
  PENDING = null;                 // 取消保存 = 这次按页导出也取消，别留给下一次
});
$('saveMask').addEventListener('click', e=>{
  if(e.target === $('saveMask')){ $('saveMask').hidden = true; PENDING = null; }
});
$('saveOk').addEventListener('click', async ()=>{
  const dir = ($('savePath').value || '').trim();
  if(!dir) return toast(T('请先选一个保存文件夹', 'Pick a folder first'), true);
  const remember = $('optRemember').checked, noAsk = $('optNoAsk').checked;
  $('saveMask').hidden = true;
  doRender({dir:dir, remember:remember, noAsk:noAsk});
});

/* ---------- 打码效果：四个自绘圆形图标横排（像素 / 模糊 / 擦色 / 圆点） ----------
   第 1 个固定像素（默认、老习惯不变），其余三个顺序与参考截图不同；
   图标全部用几何图形自绘，不复刻任何第三方图标的形状与线条。 */
const STYLE_OPTS = [
  {id:'pixel', zh:'像素', en:'Pixel',
   svg:'<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><rect x="4" y="4" width="10" height="10" rx="2"/><rect x="17" y="6" width="10" height="8" rx="2" opacity=".55"/><rect x="5" y="17" width="9" height="10" rx="2" opacity=".55"/><rect x="17" y="18" width="10" height="10" rx="2"/></svg>'},
  {id:'blur', zh:'模糊', en:'Blur',
   svg:'<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><circle cx="15" cy="16" r="11" opacity=".2"/><circle cx="15" cy="16" r="8" opacity=".3"/><circle cx="15" cy="16" r="5" opacity=".55"/><circle cx="24" cy="9" r="2.4" opacity=".35"/></svg>'},
  {id:'smear', zh:'擦色', en:'Smear',
   svg:'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" aria-hidden="true"><path d="M5 23 L13 9"/><path d="M12 24 L23 12" opacity=".72"/><path d="M18 25 L27 17" opacity=".48"/></svg>'},
  {id:'dots', zh:'圆点', en:'Dots',
   svg:'<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><circle cx="8" cy="9" r="3.4"/><circle cx="17" cy="7" r="2.2" opacity=".7"/><circle cx="25" cy="10" r="1.5" opacity=".5"/><circle cx="12" cy="17" r="2.2" opacity=".7"/><circle cx="21" cy="16" r="3.4"/><circle cx="7" cy="25" r="1.5" opacity=".5"/><circle cx="16" cy="24" r="3.4"/><circle cx="25" cy="23" r="2.2" opacity=".7"/></svg>'}
];
let STYLE_PENDING = null;
function styleName(o){ return o ? (LANG === 'en' ? o.en : o.zh) : ''; }
function renderStyleRow(){
  const row = $('styleRow'); if(!row) return;
  const cur = STYLE_PENDING || S.maskStyle || 'pixel';
  row.innerHTML = '';
  STYLE_OPTS.forEach(o=>{
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'style-opt' + (cur === o.id ? ' on' : '');
    b.dataset.style = o.id;
    b.innerHTML = '<span class="ico">' + o.svg + '</span><span class="style-nm">'
                + esc(styleName(o)) + '</span>';
    b.addEventListener('click', ()=>{ STYLE_PENDING = o.id; renderStyleRow(); });
    row.appendChild(b);
  });
}
$('styleBtn').addEventListener('click', ()=>{
  STYLE_PENDING = S.maskStyle || 'pixel';
  renderStyleRow();
  $('styleMask').hidden = false;
});
$('styleCancel').addEventListener('click', ()=>{ $('styleMask').hidden = true; STYLE_PENDING = null; });
$('styleMask').addEventListener('click', e=>{
  if(e.target === $('styleMask')){ $('styleMask').hidden = true; STYLE_PENDING = null; }
});
$('styleOk').addEventListener('click', async ()=>{
  const m = STYLE_PENDING || S.maskStyle || 'pixel';
  $('styleMask').hidden = true; STYLE_PENDING = null;
  if(m === S.maskStyle) return;
  S.maskStyle = m;
  refreshPreview();
  const o = STYLE_OPTS.find(x=>x.id === m) || STYLE_OPTS[0];
  try{
    await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({maskStyle:m})});
    await loadCfg();
    toast(T('打码效果已切换：', 'Mask style set to ') + styleName(o));
  }catch(e){ toast(e.message, true); }
});

/* 设置面板 */
$('setBtn').addEventListener('click', async ()=>{
  await loadCfg();
  $('setPath').value = CFG.saveDir || '';
  $('setAsk').checked = !CFG.noAsk;
  const ss = $('setSurname');
  if(ss) ss.checked = !!CFG.maskSurname;
  $('setMask').hidden = false;
  applyLang();                 // 顺带把语言按钮的选中态同步一下
  syncUpdSeg();
  if (UPD) renderUpdate();
});
$('setBrowse').addEventListener('click', ()=>pickDir('setPath'));
$('setMask').addEventListener('click', e=>{ if(e.target === $('setMask')) $('setMask').hidden = true; });
if($('setSampleBtn')) $('setSampleBtn').addEventListener('click', ()=>{
  $('setMask').hidden = true;
  const b = $('sampleDropBtn'); if(b) b.click();
});
if($('setBackBtn')) $('setBackBtn').addEventListener('click', ()=>{
  $('setMask').hidden = true;
  const b = $('backBtn'); if(b) b.click();
});
if($('setTutBtn')) $('setTutBtn').addEventListener('click', ()=>{
  $('setMask').hidden = true;
  const b = $('mTut'); if(b) b.click();
});
if($('mEffect')) $('mEffect').addEventListener('click', ()=>{
  const mp = $('morePop'); if(mp) mp.hidden = true;
  const chk = $('maskPreview'); if(chk) chk.checked = true;
  S.mask = true;
  refreshPreview();
  toast(T('已开启效果预览：正在查看打码后的真实成品效果（取消勾选「效果预览」可核对原文）', 'Result preview enabled (uncheck Preview to compare original text)'), false);
});
$('setOk').addEventListener('click', async ()=>{
  const v = ($('setPath').value || '').trim();
  const ask = $('setAsk').checked;
  const sur = $('setSurname') ? $('setSurname').checked : !!(CFG && CFG.maskSurname);
  try{
    if(S.docId){
      await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({saveDir:v, noAsk:!ask})});
      // 当前打开的文档也要立刻跟着换框，不只是把偏好留到下次打开
      const res = await api('/api/namescope', {method:'POST',
        headers:{'Content-Type':'application/json'},
        body:JSON.stringify({doc:S.docId, includeSurname:!!sur, scope:'global', page:S.page})});
      if(res && res.ok !== false){
        if(res.doc) applyDoc(res.doc, {keepSel:true});
        else {
          const sc0 = $('surnameChk'); if(sc0) sc0.checked = !!sur;
          renderList(); refreshPreview();
        }
      }
    }else{
      await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({saveDir:v, noAsk:!ask, maskSurname:!!sur})});
    }
    await loadCfg();
    syncUpdSeg();
    $('setMask').hidden = true;
    toast(T('设置已保存', 'Settings saved'));
  }catch(e){ toast(e.message, true); }
});
$('setReset').addEventListener('click', async ()=>{
  $('setPath').value = ''; $('setAsk').checked = true;
  const ss = $('setSurname'); if(ss) ss.checked = false;
  try{
    const rsBody = {saveDir:'', noAsk:false, autoCheck:true, updateSource:'auto'};
    if(!S.docId) rsBody.maskSurname = false;
    await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify(rsBody)});
    if(S.docId){
      try{
        const res = await api('/api/namescope', {method:'POST',
          headers:{'Content-Type':'application/json'},
          body:JSON.stringify({doc:S.docId, includeSurname:false, scope:'global', page:S.page})});
        if(res && res.doc) applyDoc(res.doc, {keepSel:true});
        else {
          const sc = $('surnameChk'); if(sc) sc.checked = false;
          renderList(); refreshPreview();
        }
      }catch(_e){}
    }
    await loadCfg(); syncUpdSeg();
    toast(T('已恢复默认设置', 'Defaults restored'));
  }catch(e){ toast(e.message, true); }
});

/* ---------- 界面语言 / 检查更新 ---------- */
$('langSeg').addEventListener('click', async e=>{
  const b = e.target.closest('.seg-btn');
  if(!b) return;
  LANG = b.dataset.lang === 'en' ? 'en' : 'zh';
  applyLang();
  try{
    await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({lang:LANG})});
  }catch(err){}
});

let UPD = null;      // {r: 后端返回, opened: 浏览器是否被成功唤起}
let LOCALNEW = null; // 下载/桌面里已下载的新版（后端 /api/selfupdate/scan 的结果）

/* 查一下本机是不是已经有下载好的新版。只读，不动任何文件。 */
async function scanLocalNew(){
  try{
    const s = await api('/api/selfupdate/scan');
    LOCALNEW = (s && s.candidates && s.candidates.length) ? s : null;
  }catch(e){ LOCALNEW = null; }
  return LOCALNEW;
}

/* 用已下载的新版替换当前程序并重启：确认 → 备份旧版 → 替换 → 程序自己重启 */
async function replaceWithLocal(c){
  if(!c || !c.path) return;
  const go = confirm(T(
    '要把当前程序换成已下载的 v' + c.version + ' 吗？\n\n' +
    '旧版会自动备份到程序目录的 _old 文件夹，替换完成程序会自己重启。\n' +
    '如果程序正被占用或没有写入权限，替换会失败并保留原样。',
    'Replace the current app with the downloaded v' + c.version + '?\n\n' +
    'The old build is backed up into the _old folder next to the app, then the app restarts itself.\n' +
    'If the file is locked or not writable, the replacement fails and nothing is changed.'));
  if(!go) return;
  try{
    const r = await api('/api/selfupdate/apply', {method:'POST',
      headers:{'Content-Type':'application/json'}, body:JSON.stringify({path:c.path})});
    if(r && r.ok){
      toast(T('已替换为 v' + (r.to || c.version) + '，正在重启…', 'Replaced with v' + (r.to || c.version) + ', restarting…'));
    }else{
      toast((r && r.error) || T('替换失败', 'Replacement failed'), true);
    }
  }catch(e){ toast(e.message, true); }
}

/* ---------- 发布正文 → 弹窗里的两段文字 ----------
   后端已经把发布页正文拆好：一句 100 字以内的摘要 + 按 Windows / 安卓
   归类的条目。两个窗口（启动自动检查、设置里手动检查）共用这一套渲染，
   保证用户看到的东西完全一样：
     摘要（顶部一行，极简）
     详细（可滚动，每条前面标 Windows / 安卓 / 两端）
     具体详见 Release 页面 → */
function digestPick(obj){
  const d = obj && obj.digest;
  if(!d) return null;
  // 先按当前界面语言取，那份是空的就退回另一种语言（发布页只有中文时也能显示）
  const pick = o => {
    if(!o) return null;
    const first = o[LANG];
    if(first && (!Array.isArray(first) ? first : first.length)) return first;
    if(o.zh && (!Array.isArray(o.zh) ? o.zh : o.zh.length)) return o.zh;
    if(o.en && (!Array.isArray(o.en) ? o.en : o.en.length)) return o.en;
    return null;
  };
  return {brief:(pick(d.brief) || '').trim(), items: pick(d.notes) || [],
          images: pick(d.images) || []};
}

/* 更新说明图片：只放行 http/https；'单引号' 用 \' 转义成内联加载失败占位。
   GIF 由 <img> 原生播放动画，不需要额外脚本。 */
function digestImgsHtml(imgs){
  let html = '';
  for(const im of (imgs || [])){
    const raw = (im && (im.u || im.url)) || '';
    if(!/^https?:\/\//i.test(raw)) continue;
    const alt = (im && (im.a || im.alt)) || '';
    html += '<figure class="nimg"><img loading="lazy" decoding="async" src="' + esc(raw) +
            '" alt="' + esc(alt) + '" onerror="this.parentNode.classList.add(\'bad\')">' +
            (alt ? '<figcaption>' + esc(alt) + '</figcaption>' : '') +
            '<div class="nimg-ph">' + esc(T('图片加载失败，可到 Release 页面查看',
              'Image failed to load — see the release page')) + '</div></figure>';
  }
  return html ? '<div class="note-imgs">' + html + '</div>' : '';
}

function digestNotesHtml(items){
  let html = '';
  for(const it of (items || [])){
    const known = ['win', 'android', 'mac', 'linux', 'desktop', 'both'];
    const p = known.indexOf(it.p) >= 0 ? it.p : 'both';
    const tag = p === 'win' ? 'Windows'
              : (p === 'android' ? T('安卓', 'Android')
              : (p === 'mac' ? 'macOS'
              : (p === 'linux' ? 'Linux'
              : (p === 'desktop' ? T('桌面端', 'Desktop') : T('两端', 'Both')))));
    html += '<div class="note"><div class="note-h"><span class="note-tag ' + p + '">' + tag +
            '</span><b>' + esc(it.t) + '</b></div>';
    if(it.b && it.b.length){
      html += '<div class="note-b">' + esc(it.b.join('\n')) + '</div>';
    }
    html += digestImgsHtml(it.im);
    html += '</div>';
  }
  return html;
}

function digestOf(obj){
  const p = digestPick(obj);
  if(!p) return null;
  return {brief:p.brief, notes:digestImgsHtml(p.images) + digestNotesHtml(p.items)};
}

/* prefix = 'upd' 或 'autoUpd'，对应 HTML 里的 Brief / Notes / More / MoreLink 四个 id */
function fillDigest(prefix, r){
  const briefEl = $(prefix + 'Brief'), notesEl = $(prefix + 'Notes');
  const moreEl = $(prefix + 'More'), link = $(prefix + 'MoreLink');
  if(!briefEl || !notesEl || !moreEl) return;
  const dig = digestOf(r);
  briefEl.hidden = !(dig && dig.brief);
  briefEl.textContent = (dig && dig.brief) || '';
  notesEl.hidden = !(dig && dig.notes);
  notesEl.innerHTML = (dig && dig.notes) || '';
  moreEl.hidden = !(dig && (dig.brief || dig.notes));
  if(link){
    link.textContent = T('具体详见 Release 页面 →', 'Full notes on the release page →');
    link.onclick = ()=> openUpdateUrl((r && (r.releasesUrl || r.url)) || '');
  }
}

function clearDigest(prefix){
  ['Brief', 'Notes', 'More'].forEach(k=>{
    const el = $(prefix + k);
    if(el){ el.hidden = true; }
  });
}

/* ---------- 跨版本说明的翻页（v1.4.6.5） ----------
   当前版本落后好几个版本时（例如 1.4.6.2 对着 1.4.6.3、1.4.6.4），弹窗里可以
   逐页翻看每一版的说明。页面顺序是「旧 → 新」，默认停在最后一页（最新版）。

   手势方向刻意做成「相反逻辑」：
     向右滑（手指往右）→ 上一页，也就是**更早**的未更新版本；
     向左滑（手指往左）→ 下一页，也就是**更新**的版本。
   左右两个按钮的方向与手势一致，不会出现「箭头和滑动反着来」。

   翻页只改变「看哪一版的说明」：下载按钮、复制链接、底部那行地址全部取
   r.url（最新版的包），底部固定写明「下载目标：最新版 vX」，翻到旧页时
   按钮文案也不变——避免用户以为自己在下载翻到的那一版。 */
const VP = {};

function vpPages(r){
  let list = ((r && r.pending) || []).slice();
  // 只有一个未更新版本时后端也可能返回空列表：仍合成一页，保证弹窗里同样有版本卡片与说明框
  if(!list.length && r && r.hasUpdate){
    list = [{ver: r.latest, digest: r.digest || null, strong: !!r.strong,
             page: r.releasesUrl || r.url || ''}];
  }
  return list.map(p => ({
    ver: p.ver,
    digest: p.digest || null,
    strong: !!p.strong,
    page: p.page || (r && (r.releasesUrl || r.url)) || '',
  }));
}

function vpHide(prefix){
  const box = $(prefix + 'Vp');
  if(box) box.hidden = true;
  const frame = $(prefix + 'VpBox');
  if(frame) frame.hidden = true;
  const goal = $(prefix + 'VpGoal');
  if(goal) goal.hidden = true;
  delete VP[prefix];
}

function vpRender(prefix){
  const st = VP[prefix];
  if(!st) return;
  const it = st.pages[st.idx];
  const body = $(prefix + 'VpBody');
  if(!body) return;
  const dig = digestOf(it);
  let html = '';
  if(dig && dig.brief) html += '<div class="brief">' + esc(dig.brief) + '</div>';
  if(dig && dig.notes) html += '<div class="notes">' + dig.notes + '</div>';
  if(!html){
    html = '<div class="brief">' + T('这一版没有写更新说明。', 'No notes were written for this version.') + '</div>';
  }
  body.innerHTML = html;

  const n = st.pages.length, i = st.idx;
  const meta = $(prefix + 'VpMeta'), tip = $(prefix + 'VpTip');
  if(meta){
    meta.innerHTML = T('共 <b>' + n + '</b> 个版本未更新（当前 v' + st.curVer + ' → 最新 v' + st.latestVer + '）',
                       n + ' version' + (n > 1 ? 's' : '') + ' behind (v' + st.curVer + ' → v' + st.latestVer + ')');
  }
  if(tip){
    tip.innerHTML = T('正在看 <b>v' + it.ver + '</b>（第 ' + (i + 1) + ' / ' + n + ' 页）· 向右滑看更早，向左滑看更新',
                      'Viewing <b>v' + it.ver + '</b> (' + (i + 1) + ' / ' + n + ') · swipe right for older, left for newer');
  }
  const vbadge = $(prefix + 'VpBadge');
  if(vbadge){
    vbadge.textContent = T('正在看 v' + it.ver, 'Viewing v' + it.ver);
  }
  const pos = $(prefix + 'VpPos');
  if(pos) pos.textContent = (i + 1) + ' / ' + n;
  const prev = $(prefix + 'VpPrev'), next = $(prefix + 'VpNext');
  if(prev){
    prev.textContent = prev.classList.contains('au-arrow') ? '‹' : T('‹ 更早版本', '‹ Older');
    prev.disabled = (i <= 0);
    prev.title = T('更早版本', 'Older version');
  }
  if(next){
    next.textContent = next.classList.contains('au-arrow') ? '›' : T('更新版本 ›', 'Newer ›');
    next.disabled = (i >= n - 1);
    next.title = T('更新版本', 'Newer version');
  }
  const goalInline = $(prefix + 'GoalInline');
  if(goalInline && st.latestVer){
    goalInline.textContent = T('下载目标：最新版 v' + st.latestVer, 'Target: latest v' + st.latestVer);
  }
  const goal = $(prefix + 'VpGoal');
  if(goal){
    goal.hidden = false;
    goal.innerHTML = T('下载目标固定为 <b>最新版 v' + st.latestVer + '</b> —— 翻页只换说明，点更新装的仍是最新版。',
                       'Download target is always <b>v' + st.latestVer + '</b> — paging only changes the notes.');
  }
}

function vpStep(prefix, d){
  const st = VP[prefix];
  if(!st) return;
  const nx = Math.max(0, Math.min(st.pages.length - 1, st.idx + d));
  if(nx === st.idx) return;
  st.idx = nx;
  vpRender(prefix);
}

function vpWire(prefix){
  const body = $(prefix + 'VpBody');
  if(!body || body.dataset.wired) return;
  body.dataset.wired = '1';
  let x0 = 0, dx = 0, dragging = false;
  body.addEventListener('pointerdown', e => {
    if(e.button !== undefined && e.button !== 0) return;
    dragging = true; dx = 0; x0 = e.clientX;
    body.classList.add('dragging');
    try{ body.setPointerCapture(e.pointerId); }catch(_){ }
  });
  body.addEventListener('pointermove', e => {
    if(!dragging) return;
    dx = e.clientX - x0;
    body.style.transform = 'translateX(' + Math.max(-70, Math.min(70, dx)) + 'px)';
  });
  const finish = () => {
    if(!dragging) return;
    dragging = false;
    body.classList.remove('dragging');
    body.style.transform = '';
    if(dx >= 60) vpStep(prefix, -1);        // 向右滑 → 上一页（更早）
    else if(dx <= -60) vpStep(prefix, 1);   // 向左滑 → 下一页（更新）
    dx = 0;
  };
  body.addEventListener('pointerup', finish);
  body.addEventListener('pointercancel', finish);
  body.addEventListener('pointerleave', finish);
  const prev = $(prefix + 'VpPrev'), next = $(prefix + 'VpNext');
  if(prev) prev.onclick = ()=> vpStep(prefix, -1);
  if(next) next.onclick = ()=> vpStep(prefix, 1);
}

/* 有多个未更新版本（或 forcePager）就用翻页说明框；设置页只有一个版本时保持原来的单页渲染 */
function fillUpdateNotes(prefix, r, forcePager){
  const pages = vpPages(r);
  if(pages.length <= 1 && !forcePager){
    vpHide(prefix);
    fillDigest(prefix, r);
    return false;
  }
  ['Brief', 'Notes', 'More'].forEach(k=>{
    const el = $(prefix + k);
    if(el) el.hidden = true;
  });
  const box = $(prefix + 'Vp');
  if(!box || !pages.length){ fillDigest(prefix, r); return false; }
  box.hidden = false;
  const frame = $(prefix + 'VpBox');
  if(frame) frame.hidden = false;
  VP[prefix] = {pages: pages, idx: pages.length - 1,
                latestVer: r.latest, curVer: r.current};
  vpWire(prefix);
  vpRender(prefix);
  return true;
}

function setHelp(){
  $('updHelp').innerHTML = T(
    '还是打不开？按顺序试：<ol>' +
    '<li><b>查权限</b>：安全软件 / 家长控制有没有拦浏览器；系统「设置 → 网络和 Internet → 代理」是不是还开着；防火墙有没有拦本程序联网。</li>' +
    '<li><b>复制链接</b>，自己粘到浏览器地址栏里打开。</li>' +
    '<li>都不行就<b>截屏这一屏</b>，用微信「提取文字」或相册的文字识别把链接抠出来，手动输入。</li></ol>',
    'Still blocked? Try in order:<ol>' +
    '<li><b>Check permissions</b>: is a security suite or parental control blocking your browser? Is a proxy still on under Settings → Network & Internet → Proxy? Is the firewall blocking this app?</li>' +
    '<li><b>Copy the link</b> and paste it into your browser yourself.</li>' +
    '<li>If that fails, <b>screenshot this window</b> and use text recognition (WeChat “Extract text”, or your photo app) to pull the link out by hand.</li></ol>'
  );
}

/* ---------- 商店特供版：更新卡片只做「说明 + 引导去商店」，不下载 ----------
   口径：这是微软商店版，更新由商店托管；下方三个版本号只是参考，
   程序不会自动下载、不会覆盖安装、也不会跳转任何 exe 直链。
   用户可自行点「去 Release 页面看看」阅读说明，但是否更换由用户自己决定。 */
function renderStoreUpdate(r){
  const box = $('updBox'), txt = $('updText');
  const urlBox = $('updUrl'), acts = $('updActions'), help = $('updHelp');
  box.hidden = false;
  urlBox.hidden = true; acts.hidden = true; help.hidden = true;
  $('updLocal').hidden = true; $('updSkip').hidden = true;
  clearDigest('upd'); vpHide('upd');
  const detail = $('updDetail');
  detail.hidden = true; detail.textContent = '';
  $('updDetail').hidden = true;
  if(!r || !r.ok){
    box.className = 'upd-box fail';
    txt.textContent = T('这次没能取到参考版本号，不影响使用。',
      'Could not get reference versions this time — no effect on using the app.');
    if(r && r.detail){ detail.hidden = false; detail.textContent = r.detail; }
    return;
  }
  box.className = 'upd-box new';
  const sv = (CFG.storeVersion || '') ? ('v' + CFG.storeVersion) : '—';
  const gv = r.giteeVersion ? ('v' + r.giteeVersion) : '—';
  const cv = r.cnbVersion ? ('v' + r.cnbVersion) : '—';
  const av = r.atomgitVersion ? ('v' + r.atomgitVersion) : '—';
  const hv = r.githubVersion ? ('v' + r.githubVersion) : '—';
  txt.textContent =
    T('你安装的是微软商店特供版，更新由 Microsoft Store 托管。下面的版本号只作参考，'
      + '本程序不会自动下载安装包，也不会自动覆盖或替换当前版本。\n',
      'You are using the Microsoft Store edition; updates are managed by Microsoft Store. '
      + 'The version numbers below are for reference only — this app never downloads a package '
      + 'or replaces the installed version automatically.\n')
    + T('当前商店版：' + sv + '　·　Gitee 最新：' + gv + '　·　CNB 最新：' + cv + '　·　AtomGit 最新：' + av + '　·　GitHub 最新：' + hv + '\n',
        'Current Store build: ' + sv + '  ·  Gitee latest: ' + gv + '  ·  CNB latest: ' + cv + '  ·  AtomGit latest: ' + av + '  ·  GitHub latest: ' + hv + '\n')
    + T('这里只是把云端仓库的版本号和你的商店版做了比对，不代表 Microsoft Store 已经上架了新版。'
        + '商店版更新由微软商店审核分发，可能比 Release 页面晚一些，具体以 Microsoft Store 页面显示为准。\n',
        'This only compares the version number in the cloud repository with your Store build; it does not '
        + 'mean the new version is already live on Microsoft Store. Store updates are reviewed and '
        + 'distributed by Microsoft, so they can lag behind the release page — what Microsoft Store '
        + 'shows is what counts.\n')
    + T('· 商店页面显示有更新：点下面的「前往 Microsoft Store 更新」直接更新即可。\n'
        + '· 商店页面暂时没有更新：请等待 1～3 天，大概率会完成更新（微软需要审核）；'
        + '商店版有时会积累多个版本后统一上传。\n',
        '· Store page shows an update: tap “Open Microsoft Store to update” below to update.\n'
        + '· Store page has no update yet: please wait 1–3 days — it will most likely be available by then '
        + '(Microsoft has to review it); the Store build sometimes batches several versions into one upload.\n')
    + T('建议优先到 Microsoft Store 更新：商店版经过微软签名认证，更新由商店托管。'
        + '如果改从开源平台的 Release 页面自行下载安装，安装的是未经商店签名的普通版，'
        + '可能出现：不再接收商店托管更新、需自行手动更新、两类版本的保存目录不互通等风险。'
        + '是否更换由你决定，本程序不会替你下载或安装。',
        'Prefer updating through Microsoft Store: the Store build is signed and certified by '
        + 'Microsoft, with updates managed by the Store. If you install the regular build from '
        + 'a Release page yourself, it is not Store-signed; you may stop receiving Store-managed '
        + 'updates, have to update manually, and find that the two editions keep separate folders. '
        + 'The choice is yours — this app will not download or install anything for you.');
  $('latestVer').textContent = r.latest ? ('v' + r.latest) : '—';
  // 复用现有两个按钮：主按钮引导商店，次按钮去 Release 页面看说明（都是跳转，不是下载）
  $('updOpen').textContent = T('前往 Microsoft Store 更新（推荐）',
                               'Open Microsoft Store to update (recommended)');
  $('updOpen').onclick = ()=>{
    const go = confirm(T('要打开 Microsoft Store 吗？\n\n更新由商店托管，程序不会自己下载或安装。',
                         'Open Microsoft Store?\n\nUpdates are handled by the Store — nothing is downloaded or installed by this app.'));
    if(go) openUpdateUrl(CFG.storeUrl || r.storeUrl || '');
  };
  $('updCopy').textContent = T('去 Release 页面看看（不下载）',
                               'View the Release page (no download)');
  $('updCopy').onclick = ()=>{
    const go = confirm(T('要在浏览器里打开 Release 页面吗？（只查看，不下载）',
                         'Open the release page in your browser? (view only, no download)'));
    if(go) openUpdateUrl(r.giteePage || r.cnbPage || r.atomgitPage || r.githubPage || '');
  };
  acts.hidden = false;
}

function renderUpdate(){
  if(!UPD) return;
  const r = UPD.r;
  if (CFG && CFG.storeBuild){ renderStoreUpdate(r); return; }
  const box = $('updBox'), txt = $('updText');
  const urlBox = $('updUrl'), acts = $('updActions'), help = $('updHelp');
  box.hidden = false;
  urlBox.hidden = true; acts.hidden = true; help.hidden = true;
  $('updLocal').hidden = true; $('updSkip').hidden = true;
  clearDigest('upd');
  vpHide('upd');
  const detail = $('updDetail');
  detail.hidden = true; detail.textContent = '';
  if(!r || !r.ok){
    box.className = 'upd-box fail';
    txt.textContent = T('检查失败：', 'Check failed: ') +
      ((r && r.error) || T('网络不通。', 'network error.')) +
      T(' 可以直接去发布页手动看看，也可以按下面的步骤排查。',
        ' You can also open the releases page yourself, or work through the steps below.');
    if(r && r.detail){ detail.hidden = false; detail.textContent = r.detail; }
    urlBox.textContent = (r && (r.url || r.releasesUrl)) || '';
    urlBox.hidden = !urlBox.textContent;
    acts.hidden = false; help.hidden = false;
    setHelp();
    return;
  }
  $('latestVer').textContent = 'v' + r.latest;
  // 从哪个源读到的：自动换源时按原因说清楚，免得用户以为「默认 Gitee 怎么跑去 GitHub」
  const srcLine = !r.channel ? ''
    : (r.fallbackFrom
        ? (r.fallbackWhy === 'limited'
            ? T('（' + r.fallbackFrom + ' 的接口次数用完了，这次改用 ' + r.channel + ' 查询；下载优先源不变）',
                ' (' + r.fallbackFrom + ' hit its API rate limit, so ' + r.channel + ' was used to check; the download preference is unchanged)')
            : T('（' + r.fallbackFrom + ' 这次没连上，已经自动改用 ' + r.channel + '）',
                ' (' + r.fallbackFrom + ' could not be reached, so ' + r.channel + ' was used)'))
        : T('（本次从 ' + r.channel + ' 读取）', ' (read from ' + r.channel + ')'));
  if(!r.hasUpdate){
    box.className = 'upd-box ok';
    txt.textContent = T('已是最新版本（v' + r.current + '）。',
                        'You are on the latest version (v' + r.current + ').') + srcLine;
    return;
  }
  box.className = 'upd-box new';
  txt.textContent = UPD.opened
    ? T('发现新版本 v' + r.latest + '（当前 v' + r.current + '），已打开下载页。',
        'New version v' + r.latest + ' is out (you have v' + r.current + '). The download page is open.')
    : T('发现新版本 v' + r.latest + '（当前 v' + r.current + '）。点下面「用浏览器下载最新版」才会跳转，程序自己不会下载。',
        'New version v' + r.latest + ' is out (you have v' + r.current + '). Nothing downloads until you click the button below.');
  txt.textContent += srcLine;
  // 跨版本：比当前新的版本不止一个时，明确告诉用户「还有几版没更新」
  const pend = r.pending || [];
  if(pend.length > 1){
    txt.textContent += T(
      ' 你还有 ' + pend.length + ' 个版本没更新（v' + pend[0].ver + ' 等），可以在下面左右滑动逐页看说明。',
      ' You are ' + pend.length + ' versions behind (v' + pend[0].ver + ' and others) — swipe below to read each one.');
  }
  // 有发布正文就给摘要和详细，没有就保持原来的样子（不影响任何老版本）
  fillUpdateNotes('upd', r);
  // 按钮写明「装的是哪一版」，翻页不影响它
  $('updOpen').textContent = T('用浏览器下载最新版 v' + r.latest,
                               'Download v' + r.latest + ' in browser');
  // 下载目录里已经有新版：多给一个「替换并重启」，省掉手动找文件、手动覆盖
  if (LOCALNEW && LOCALNEW.canApply && LOCALNEW.candidates && LOCALNEW.candidates.length){
    const c = LOCALNEW.candidates[0];
    $('updLocal').textContent = T('用已下载的 v' + c.version + ' 替换并重启',
                                  'Replace with downloaded v' + c.version + ' and restart');
    $('updLocal').hidden = false;
    txt.textContent += T('\n另外，下载文件夹里已经有一个更新版（v' + c.version + '），可以直接替换，不用再下一次。',
                         '\nA newer build (v' + c.version + ') is already in your Downloads folder — you can just replace, no need to download again.');
  }
  // 「这个版本先不提示」：写进设置，同一版本不再打扰；换版本会重新问
  if (CFG && CFG.updDismissed === r.latest){
    txt.textContent += T('\n（你之前选择过先不提示这个版本；换到更新的版本时会再提醒。）',
                         '\n(You chose to skip prompts for this version — a newer one will be announced again.)');
  }else{
    $('updSkip').hidden = false;
  }
  urlBox.textContent = r.url || '';
  urlBox.hidden = !urlBox.textContent;
  acts.hidden = false; help.hidden = false;
  setHelp();
}

async function openUpdateUrl(url){
  if(!url) return false;
  try{
    await api('/api/openurl', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({url:url})});
    return true;
  }catch(err){
    toast(T('打不开默认浏览器：', 'Could not launch a browser: ') + err.message, true);
    return false;
  }
}

$('checkBtn').addEventListener('click', async ()=>{
  const btn = $('checkBtn');
  btn.disabled = true;
  btn.textContent = T('检查中…', 'Checking…');
  $('updBox').hidden = false;
  $('updBox').className = 'upd-box';
  // 这里必须写实际要连的那个源：以前写死「正在连接 GitHub」，而默认源是
  // Gitee，于是出现「先说 GitHub，最后又说本次从 Gitee 读取」的自相矛盾。
  const _srcName = ({gitee:'Gitee', cnb:'CNB', atomgit:'AtomGit', github:'GitHub'})[CFG && CFG.resolvedSource] || 'Gitee';
  $('updText').textContent = T('正在连接 ' + _srcName + ' 查询最新版本…',
                               'Contacting ' + _srcName + ' for the latest release…');
  $('updUrl').hidden = true; $('updActions').hidden = true; $('updHelp').hidden = true;

  let r;
  try{ r = await api('/api/check_update'); }
  catch(e){ r = {ok:false, error:e.message}; }
  await scanLocalNew();
  let opened = false;
  // 只查版本，不主动跳浏览器：查版本是只读动作，下载会占流量、写磁盘，
  // 两者不该绑在一起。用户没点任何按钮就自动下一个 exe，计量网络用户吃亏，
  // 也容易让人以为"程序在自己装东西"，与"本地离线"的对外表述冲突。
  // 跳转与下载一律等用户点「用浏览器下载最新版」。
  UPD = {r:r, opened:opened};
  btn.disabled = false;
  btn.textContent = T('检查更新', 'Check for updates');
  renderUpdate();
});

$('updOpen').addEventListener('click', async ()=>{
  if (CFG && CFG.storeBuild) return;   // 商店版走 renderStoreUpdate 里绑定的 .onclick
  const url = (UPD && UPD.r && (UPD.r.url || UPD.r.releasesUrl)) || '';
  if(!url) return;
  // 先问再开：自动检查只能提示，真正打开浏览器得用户点头
  const go = confirm(T('要用浏览器打开下载页吗？\n\n程序不会自己下载，也不会自动安装；下载完还需要你自己替换。',
                       'Open the download page in your browser?\n\nNothing is downloaded or installed automatically — you still replace the app yourself.'));
  if(!go) return;
  const ok = await openUpdateUrl(url);
  if(ok && UPD){ UPD.opened = true; renderUpdate(); }
});
$('updLocal').addEventListener('click', ()=>{
  const c = LOCALNEW && LOCALNEW.candidates && LOCALNEW.candidates[0];
  if(c) replaceWithLocal(c);
});
$('updSkip').addEventListener('click', async ()=>{
  const latest = UPD && UPD.r && UPD.r.latest;
  if(!latest) return;
  try{
    await api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({updDismissed: latest})});
    if(CFG) CFG.updDismissed = latest;
    toast(T('这个版本不再提示（换版本还会再提醒）', 'No more prompts for this version (a newer one will still be announced)'));
    renderUpdate();
  }catch(e){ toast(e.message, true); }
});
$('updCopy').addEventListener('click', ()=>{
  if (CFG && CFG.storeBuild) return;   // 商店版走 renderStoreUpdate 里绑定的 .onclick
  const url = (UPD && UPD.r && (UPD.r.url || UPD.r.releasesUrl)) || '';
  if(!url) return;
  copyText(url, T('已复制下载链接：', 'Download link copied: '));
});

function showResult(d){
  const stats = Object.keys(d.stats || {}).map(k=>T(k, STAT_EN[k]||k)+' '+d.stats[k]).join(' · ');
  const files = d.files || [];
  const multi = files.length > 1;
  const isExport = d.mode !== undefined;      // 按页导出与整份打码用同一张结果卡
  let html = '<div class="card">'
    + '<div class="ok-ico"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    + 'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg></div>'
    + '<h3>' + (isExport ? T('导出完成', 'Export done') : T('打码完成', 'Masking done')) + '</h3>';
  if(multi){
    html += '<div style="color:var(--ink2);font-size:13px">'
      + T('共导出 ' + files.length + ' 个文件，按你选的顺序排列：',
          files.length + ' files exported, in the order you picked:') + '</div>'
      + '<div class="filelist">'
      + files.map(f=>'<div class="fileline">' + esc(f.name) + '</div>').join('')
      + '</div>';
  }else{
    html += '<div style="color:var(--ink2);font-size:13px">'
      + T('共处理 ' + (d.count||0) + ' 处：', 'Masked ' + (d.count||0) + ' items: ') + esc(stats) + '</div>';
  }
  html += '<div style="color:var(--ink3);font-size:12px;margin-top:2px">'
    + (isExport
        ? T('本次导出 ' + (d.pageCount||0) + ' 页，原文件没有被改动，其余页面不在这个文件里',
            (d.pageCount||0) + ' pages exported; the original file is untouched')
        : T('全文 ' + (d.pages||'-') + ' 页，其中 ' + (d.hitPages||'-') + ' 页有打码，其余页面原样保留',
            (d.pages||'-') + ' pages in total, ' + (d.hitPages||'-') + ' of them masked, the rest untouched'))
    + '</div>'
    + '<div class="path">' + esc(multi ? d.dir : d.path) + '</div>'
    + '<div class="res-actions">'
    + (multi ? '' : '<button class="btn primary" id="rOpen">'
        + T(d.mode === 2 ? '打开图片' : '打开 PDF', d.mode === 2 ? 'Open image' : 'Open PDF') + '</button>')
    + '<button class="btn' + (multi ? ' primary' : '') + '" id="rFolder">'
    + T('打开所在文件夹', 'Open containing folder') + '</button>'
    + (multi ? '' : '<button class="btn" id="rDl">' + T('另存到别处…', 'Save a copy…') + '</button>')
    + '<button class="btn ghost" id="rClose">' + T('关闭', 'Close') + '</button>'
    + '</div></div>';
  const wrap = document.createElement('div');
  wrap.className = 'result';
  wrap.innerHTML = html;
  document.body.appendChild(wrap);
  wrap.querySelector('#rClose').onclick = ()=>wrap.remove();
  const rOpen = wrap.querySelector('#rOpen');
  if(rOpen) rOpen.onclick = ()=>post('/api/openfile', {token:d.token});
  wrap.querySelector('#rFolder').onclick = ()=>post('/api/showfolder', {token:d.token});
  const rDl = wrap.querySelector('#rDl');
  if(rDl) rDl.onclick = ()=>saveCopyAs(d.token, d.dir);
  async function post(p, body){
    try{ await api(p, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)}); }
    catch(e){ toast(e.message, true); }
  }
}

/* ---------- 启动自动检查更新（v1.4.2） ----------
   和「设置 → 检查更新」共用同一个 /api/check_update，只是把结果做成一个可以先关掉的窗口：
   · 断网 / 超时 / 已是最新 —— 一律不弹，直接进主程序；
   · 1.2 秒还没结果 —— 弹「正在检查」，右上角能关，随时跳过；
   · 超过 12 秒 —— 当作卡住，给一个「进入主程序」的兜底；
   · 发现新版本 —— 自动用默认浏览器打开发布页，同时给「用浏览器下载 / 复制链接」两条路；
   · 更新级别只有两档：建议更新 / 强烈建议更新 —— 都只是建议，永远留着关闭；
     用户真要点「暂不更新」，先劝一次挽留，点第二次就放行，不再纠缠。 */
const AUTO = {strong:false, skipped:false, shown:false, state:'', pled:false, opened:false, r:null};

function autoUpdHide(){
  const m = $('autoUpdMask');
  if (m) m.hidden = true;
  AUTO.state = '';
}

function autoUpdOpen(){
  const m = $('autoUpdMask');
  if (!m) return false;
  m.hidden = false;
  AUTO.shown = true;
  $('autoUpdBadge').hidden = true;
  $('autoUpdBadge').className = 'au-badge';
  $('autoUpdTopline').hidden = true;
  $('autoUpdSrc').textContent = '';
  $('autoUpdMini').hidden = true;
  $('autoUpdSpin').hidden = true;
  vpHide('autoUpd');
  $('autoUpdUrl').hidden = true;
  $('autoUpdUrl').textContent = '';
  $('autoUpdActs').innerHTML = '';
  $('autoUpdActs').hidden = true;
  $('autoUpdClose').hidden = false;
  $('autoUpdClose').textContent = T('以后再说', 'Later');
  clearDigest('autoUpd');
  return true;
}

function autoUpdBtn(label, primary, fn){
  const b = document.createElement('button');
  b.className = 'btn' + (primary ? ' primary' : '');
  b.textContent = label;
  b.onclick = fn;
  $('autoUpdActs').appendChild(b);
  $('autoUpdActs').hidden = false;
  return b;
}

/* 检查中：慢的时候才出现，给一个「跳过」 */
function autoUpdChecking(){
  if (!autoUpdOpen()) return;
  AUTO.state = 'check';
  // 同上：说实际要连的那个源，别把 GitHub / Gitee 写死
  const src = ({gitee:'Gitee', cnb:'CNB', atomgit:'AtomGit', github:'GitHub'})[CFG && CFG.resolvedSource] || 'Gitee';
  $('autoUpdClose').textContent = T('关闭', 'Close');
  $('autoUpdTitle').textContent = T('正在检查更新', 'Checking for updates');
  $('autoUpdText').textContent = T(
    '正在向 ' + src + ' 读一次版本号，不传任何文件。网络慢的话可以直接关掉，不影响使用。',
    'Reading the latest version number from ' + src + '. No files are sent. If the network is slow, just close this.');
  $('autoUpdSpinText').textContent = T('连接 ' + src + '…', 'Contacting ' + src + '…');
  $('autoUpdSpin').hidden = false;
  autoUpdBtn(T('跳过，先进入', 'Skip and continue'), false, ()=>{
    AUTO.skipped = true;
    autoUpdHide();
  });
}

/* 卡住：超时兜底，必须能一键进主程序 */
function autoUpdStuck(){
  if (!autoUpdOpen()) return;
  AUTO.state = 'stuck';
  AUTO.skipped = true;
  $('autoUpdClose').textContent = T('关闭', 'Close');
  $('autoUpdTitle').textContent = T('检查更新没有回应', 'Update check timed out');
  $('autoUpdText').textContent = T(
    '网络似乎不通，这次检查已经跳过，可以直接使用。想再试一次：设置 → 版本与更新 → 检查更新。',
    'The network looks unreachable, so this check was skipped — you can go ahead. To retry later: Settings → Version & updates → Check.');
  autoUpdBtn(T('重新检查', 'Try again'), false, ()=>{ autoUpdHide(); autoCheckUpdates(); });
  autoUpdBtn(T('进入主程序', 'Continue'), true, autoUpdHide);
}

/* 商店特供版启动检查：只弹「参考版本说明」，不跳浏览器、不下载、不挽留。
   三个版本号并列展示，主按钮引导去 Microsoft Store，次按钮去 Release 看说明。 */
function autoUpdStoreNew(r){
  AUTO.r = r;
  if (!autoUpdOpen()) return;
  AUTO.state = 'new';
  const badge = $('autoUpdBadge');
  $('autoUpdTopline').hidden = false;
  $('autoUpdSrc').textContent = '';
  badge.hidden = false;
  badge.className = 'au-badge sug';
  badge.textContent = T('商店特供版', 'Store edition');
  $('autoUpdTitle').textContent = T('有更新可用 · 请到 Microsoft Store',
                                    'Update available · use Microsoft Store');
  const sv = (CFG.storeVersion || '') ? ('v' + CFG.storeVersion) : '—';
  const gv = r.giteeVersion ? ('v' + r.giteeVersion) : '—';
  const cv = r.cnbVersion ? ('v' + r.cnbVersion) : '—';
  const av = r.atomgitVersion ? ('v' + r.atomgitVersion) : '—';
  const hv = r.githubVersion ? ('v' + r.githubVersion) : '—';
  $('autoUpdText').textContent =
    T('你安装的是微软商店特供版，更新由 Microsoft Store 托管。'
      + '本程序不会自动下载安装包，也不会覆盖或替换当前版本。\n',
      'You are using the Microsoft Store edition; updates are managed by Microsoft Store. '
      + 'This app never downloads a package or replaces the installed version.\n')
    + T('当前商店版：' + sv + '　·　Gitee 最新：' + gv + '　·　CNB 最新：' + cv + '　·　AtomGit 最新：' + av + '　·　GitHub 最新：' + hv + '\n',
        'Current Store build: ' + sv + '  ·  Gitee latest: ' + gv + '  ·  CNB latest: ' + cv + '  ·  AtomGit latest: ' + av + '  ·  GitHub latest: ' + hv + '\n')
    + T('这里只是把云端仓库的版本号和你的商店版做了比对，不代表 Microsoft Store 已经上架了新版。'
        + '商店版更新由微软商店审核分发，可能比 Release 页面晚一些，具体以 Microsoft Store 页面显示为准。\n',
        'This only compares the version number in the cloud repository with your Store build; it does not '
        + 'mean the new version is already live on Microsoft Store. Store updates are reviewed and '
        + 'distributed by Microsoft, so they can lag behind the release page — what Microsoft Store '
        + 'shows is what counts.\n')
    + T('· 商店页面显示有更新：点下面的「前往 Microsoft Store」直接更新即可。\n'
        + '· 商店页面暂时没有更新：请等待 1～3 天，大概率会完成更新（微软需要审核）；'
        + '商店版有时会积累多个版本后统一上传。\n',
        '· Store page shows an update: tap “Open Microsoft Store” below to update.\n'
        + '· Store page has no update yet: please wait 1–3 days — it will most likely be available by then '
        + '(Microsoft has to review it); the Store build sometimes batches several versions into one upload.\n')
    + T('建议优先在 Microsoft Store 更新：商店版经微软签名认证、由商店托管更新。'
        + '若改从开源平台 Release 自行安装普通版，安装包装未经商店签名，可能不再收到商店更新、'
        + '要手动更新、且两版保存目录不互通——是否更换由你决定，本程序不会替你下载。',
        'Prefer updating in Microsoft Store: the Store build is signed and managed by Microsoft. '
        + 'Installing the regular build from a Release page yourself means it is not Store-signed; '
        + 'you may stop receiving Store updates, need manual updates, and the two editions keep '
        + 'separate folders. The choice is yours — this app will not download for you.');
  $('autoUpdUrl').hidden = true;
  $('autoUpdUrl').textContent = '';
  autoUpdBtn(T('前往 Microsoft Store（推荐）', 'Open Microsoft Store (recommended)'), true, ()=>{
    openUpdateUrl(CFG.storeUrl || r.storeUrl || '');
  });
  autoUpdBtn(T('去 Release 页面看看（不下载）', 'View the Release page (no download)'), false, ()=>{
    openUpdateUrl(r.giteePage || r.githubPage || '');
  });
  autoUpdBtn(T('知道了', 'Got it'), false, autoUpdHide);
}

/* 有新版：两档都只是建议，右上角「以后再说」永远在 */
function autoUpdNew(r, opened){
  AUTO.r = r;
  AUTO.strong = !!r.strong;
  if (typeof opened === 'boolean') AUTO.opened = opened;
  if (!autoUpdOpen()) return;
  AUTO.state = 'new';
  const strong = AUTO.strong;
  const badge = $('autoUpdBadge');
  badge.hidden = false;
  badge.className = 'au-badge ' + (strong ? 'strong' : 'sug');
  badge.textContent = strong
    ? T('强烈建议更新', 'Strongly suggested')
    : T('建议更新', 'Suggested');
  $('autoUpdTopline').hidden = false;
  const srcEl = $('autoUpdSrc');
  if(srcEl){
    if(r.channel){
      srcEl.textContent = r.fallbackFrom
        ? T('本次从 ' + r.channel + ' 读取（' + r.fallbackFrom + ' 没连上，已自动切换）',
            'Read from ' + r.channel + ' (' + r.fallbackFrom + ' unreachable, switched automatically)')
        : T('本次从 ' + r.channel + ' 读取', 'Read from ' + r.channel);
    }else{
      srcEl.textContent = '';
    }
  }
  $('autoUpdTitle').textContent = T('发现新版本 v' + r.latest, 'New version v' + r.latest);
  const dig = digestOf(r);
  const hasDigest = !!(dig && (dig.brief || dig.notes));
  $('autoUpdText').textContent = hasDigest
    ? T('当前 v' + r.current + ' · 关键改动如下（下载仍为最新版）', 'On v' + r.current + ' · key changes below')
    : T('当前 v' + r.current + '，最新版 v' + r.latest + ' 已发布', 'On v' + r.current + ' · v' + r.latest + ' is out');
  fillUpdateNotes('autoUpd', r, true);
  $('autoUpdMini').hidden = false;
  $('autoUpdCopy').onclick = ()=>{
    const url = r.url || r.releasesUrl || '';
    if (url) copyText(url, T('已复制下载链接：', 'Download link copied: '));
  };
  $('autoUpdUrl').hidden = true;
  $('autoUpdUrl').textContent = '';
  // 底部并排两个大按钮：左「立即更新」，右「或去浏览器下载」
  autoUpdBtn(T('立即更新', 'Update now'), true, async ()=>{
    if (LOCALNEW && LOCALNEW.canApply && LOCALNEW.candidates && LOCALNEW.candidates.length){
      replaceWithLocal(LOCALNEW.candidates[0]);
      return;
    }
    const ok = await openUpdateUrl(r.url || r.releasesUrl);
    if (!ok){
      toast(T('打不开默认浏览器，可以复制链接自己粘到浏览器里。',
              'Could not launch a browser — copy the link and paste it yourself.'), true);
    }
  });
  autoUpdBtn(T('或去浏览器下载', 'Or download in browser'), false, async ()=>{
    const ok = await openUpdateUrl(r.releasesUrl || r.url);
    if (!ok){
      toast(T('打不开默认浏览器，可以复制链接自己粘到浏览器里。',
              'Could not launch a browser — copy the link and paste it yourself.'), true);
    }
  });
}

/* 点「暂不更新」或右上角 ×：先劝一次挽留；已经劝过就真的放行，不再纠缠 */
function autoUpdAskLater(){
  const r = AUTO.r;
  // 商店版不挽留（挽留里的「好，现在更新」会引导下载），直接关
  if (CFG && CFG.storeBuild){ autoUpdHide(); return; }
  if (!r){ autoUpdHide(); return; }
  if (AUTO.pled){ AUTO.skipped = true; autoUpdHide(); return; }
  AUTO.pled = true;
  if (!autoUpdOpen()) return;
  AUTO.state = 'plea';
  const strong = AUTO.strong;
  clearDigest('autoUpd');
  $('autoUpdTopline').hidden = true;
  $('autoUpdMini').hidden = true;
  $('autoUpdTitle').textContent = strong
    ? T('再看一眼，好吗？', 'One more look?')
    : T('确定先不更新吗？', 'Skip this update?');
  $('autoUpdText').textContent = strong
    ? T('这一版修的是一上手就会碰到的问题——旧版里那些反复出错、只能一遍遍重来的地方，新版已经处理好了。花一分钟换上，往后能省下不少时间。\n\n当然，换不换还是你说了算：点「我还是要用旧版」就能继续用，下次打开只会再提醒你一次而已。',
        'This release fixes the things you run into as soon as you start — the repeated failures and retries are gone. One minute now saves a lot of hassle later.\n\nIt is still your call: click “Keep the old version” to carry on. You will just be reminded once next time.')
    : T('不更新也能照常用，只是新版顺手修了几个小毛病，用起来更稳。\n\n下次打开还会再提醒一次，到时候想换也来得及。',
        'The app works fine without it — the new build just tidies up a few rough edges and is steadier.\n\nYou will be reminded once more next time, so you can always switch later.');
  autoUpdBtn(strong
      ? T('我还是要用旧版', "I'll stay on the old version")
      : T('先这样，下次再说', 'Skip for now'),
    false, ()=>{ AUTO.skipped = true; autoUpdHide(); });
  autoUpdBtn(T('好，现在更新', 'Okay, update now'), true, async ()=>{
    const ok = await openUpdateUrl(r.url || r.releasesUrl);
    autoUpdNew(r, ok);
  });
}

async function autoCheckUpdates(){
  if (!$('autoUpdMask')) return;
  if (CFG && CFG.autoCheck === false) return;   // 用户选了手动检查，就不联网
  AUTO.skipped = false;
  AUTO.pled = false;
  let settled = false;
  const slow = setTimeout(()=>{ if (!settled) autoUpdChecking(); }, 1200);
  let r = null;
  try{
    r = await Promise.race([
      api('/api/check_update'),
      new Promise(res => setTimeout(()=> res({__timeout:true}), 12000))
    ]);
  }catch(e){ r = null; }
  settled = true;
  clearTimeout(slow);
  if (r && r.__timeout){ autoUpdStuck(); return; }
  // 断网 / 没有包 / 已是最新：静默，什么都不提示
  if (!r || !r.ok || !r.hasUpdate){ autoUpdHide(); return; }
  if (AUTO.skipped){ autoUpdHide(); return; }
  // 用户说过「这个版本先不提示」：同一版本不再打扰，换版本才重新问
  if (CFG && CFG.updDismissed && CFG.updDismissed === r.latest){ autoUpdHide(); return; }
  // 商店特供版：只弹参考版本说明，绝不自动跳浏览器下载
  if (CFG && CFG.storeBuild){ autoUpdStoreNew(r); return; }
  // 只提示，不跳浏览器：查版本是只读动作，下载要占流量、写磁盘，得由用户自己点。
  // 以前这里直接 openUpdateUrl，用户什么都没点就弹出浏览器下载，既吓人又费流量。
  await scanLocalNew();
  autoUpdNew(r, false);
}

/* 启动：先按上次保存的语言刷新整页文案，再决定要不要打开命令行带来的文件 */
(async ()=>{
  try{
    await loadCfg();
    if(CFG && CFG.lang === 'en') LANG = 'en';
  }catch(e){}
  applyLang();
  applyStoreUI();   // 语言定下来后再刷一次商店版标识（英文界面也要对）
  askShortcutsOnce();
  if (BOOT) openPath(BOOT);
  autoCheckUpdates();
})();

/* 首次运行问一次「要不要创建桌面 / 开始菜单快捷方式」。
   只在 Windows 打包版问；问过就把 shortcutAsked 写进设置，以后更新不再打扰。 */
function askShortcutsOnce(){
  if(!CFG || CFG.shortcutAsked) return;
  if(CFG.storeBuild) return;            // 商店版由商店自己放开始菜单项
  const mask = $('scMask'); if(!mask) return;
  // 只有真的能创建时才问：开发模式 / Linux 直接标成问过，别留一个点了没反应的弹窗
  const desktop = $('scDesktop'), menu = $('scMenu');
  mask.hidden = false;
  const done = async (desktopOn, menuOn)=>{
    mask.hidden = true;
    try{
      const r = await api('/api/shortcut', {method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({desktop:desktopOn, menu:menuOn})});
      if(desktopOn || menuOn){
        if(r && r.made && r.made.length) toast(T('已创建快捷方式', 'Shortcut created'));
        else if(r && r.note) toast(r.note, true);
      }
    }catch(e){ /* 创建失败不影响使用 */ }
    try{ await loadCfg(); }catch(e){}
  };
  $('scOk').onclick = ()=> done(!!(desktop && desktop.checked), !!(menu && menu.checked));
  $('scSkip').onclick = ()=> done(false, false);
}

setInterval(()=>{ fetch('/api/ping').catch(()=>{}); }, 60000);

const aboutMask = $('aboutMask');
if (aboutMask) {
  $('aboutBtn').onclick = ()=> aboutMask.hidden = false;
  $('aboutOk').onclick = ()=> aboutMask.hidden = true;
  // 保存赞赏码：浏览器里直接用 a[download] 落盘，不需要后端
  const thanksSave = $('thanksSave');
  if (thanksSave) thanksSave.onclick = ()=>{
    const qr = $('thanksQr');
    if (!qr) return;
    const a = document.createElement('a');
    a.href = qr.src;
    a.download = 'PDFPrivacyMasker-' + (CFG.lang === 'en' ? 'thanks-qr' : '赞赏码') + '.png';
    document.body.appendChild(a);
    a.click();
    a.remove();
  };
  aboutMask.addEventListener('click', e=>{ if (e.target === aboutMask) aboutMask.hidden = true; });
}

const autoCloseBtn = $('autoUpdClose');
if (autoCloseBtn) autoCloseBtn.onclick = ()=>{
  // 正在展示新版时，× 等同于「暂不更新」——先劝一次；检查中/超时/挽留界面直接关
  if (AUTO.state === 'new') autoUpdAskLater();
  else autoUpdHide();
};

/* 关于窗里的「去点 Star」：直接开仓库页，打不开就复制地址 */
const aboutStarBtn = $('aboutStar');
if (aboutStarBtn) aboutStarBtn.onclick = async ()=>{
  const url = ($('aboutUrl') && $('aboutUrl').dataset.url) || '';
  if (!url) return;
  if (!await openUpdateUrl(url)) copyText(url, T('已复制仓库地址：', 'Repository URL copied: '));
};

const aboutModelBtn = $('aboutModelLink');
if (aboutModelBtn) aboutModelBtn.onclick = async ()=>{
  const u = 'https://neurotracee.github.io/pdf-privacy-masker/models.html';
  if (!await openUpdateUrl(u)) copyText(u, T('已复制模型记录链接：', 'Model record link copied: '));
};

const aboutLicBtn = $('aboutLicBtn');
if (aboutLicBtn) aboutLicBtn.onclick = async ()=>{
  $('aboutMask').hidden = true;
  $('licMask').hidden = false;
  $('licText').textContent = T('读取中…', 'Loading…');
  try{
    const r = await api('/api/licenses');
    $('licText').textContent = r.text || '';
  }catch(e){ $('licText').textContent = T('许可文件读取失败：', 'Failed to read license file: ') + e.message; }
};
if ($('licOk')) $('licOk').onclick = ()=> $('licMask').hidden = true;
if ($('licMask')) $('licMask').addEventListener('click', e=>{ if(e.target === $('licMask')) $('licMask').hidden = true; });
/* 项目地址：点一下就复制，方便二次开发者把来源留在自己版本里 */
/* 官网：点击直接开浏览器；开不了就退回复制 */
['aboutSite', 'footSite'].forEach(id=>{
  const el = $(id);
  if (!el) return;
  el.style.cursor = 'pointer';
  el.addEventListener('click', async ()=>{
    const url = el.dataset.url;
    if (!await openUpdateUrl(url)) copyText(url, T('已复制官网地址：', 'Site URL copied: '));
  });
});
/* 项目地址：点一下就复制，方便二次开发者把来源留在自己版本里 */
['aboutUrl', 'aboutUrlGitee', 'aboutUrlCnb', 'aboutUrlAtomgit', 'footUrl', 'footUrlGitee'].forEach(id=>{
  const el = $(id);
  if (el) el.addEventListener('click', ()=>{ copyProjectUrl(el); });
});

$('quitBtn').addEventListener('click', async ()=>{
  try{ await api('/api/quit', {method:'POST'}); }catch(e){}
  document.body.innerHTML = '<div style="height:100vh;display:grid;place-items:center;'
    + 'font:14px system-ui;color:#5b6472">' +
    T('已退出，可直接关闭此页面。', 'Closed. You can shut this tab now.') + '</div>';
});

/* ================= 运行日志 ================= */
const LOG = {tab:'session', text:'', meta:null, clearRange:null};

function logOpen(){
  $('logMask').hidden = false;
  logLoadMeta();
  logSwitchTab('session');
}
async function logLoadMeta(){
  try{
    LOG.meta = await api('/api/logs/meta');
    const days = LOG.meta.days || [];
    const sel = $('logDaySel');
    sel.innerHTML = '';
    days.forEach(d=>{
      const o = document.createElement('option');
      o.value = d; o.textContent = d;
      sel.appendChild(o);
    });
    if(!days.length){
      const o = document.createElement('option');
      o.value = ''; o.textContent = T('（还没有历史日志）', '(no history yet)');
      sel.appendChild(o);
    }
    $('clearStart').value = days.length ? days[days.length-1] : '';
    $('clearEnd').value = days.length ? days[0] : '';
    if($('logSize')) $('logSize').textContent = (LOG.meta.sizeKB||0) + ' KB';
    if($('fbVer')) $('fbVer').textContent = 'v' + (LOG.meta.version || '—');
    if($('fbOs')) $('fbOs').textContent = navigator.userAgent;
    renderFbTpl();
  }catch(e){ toast(e.message, true); }
}
function logSwitchTab(tab){
  LOG.tab = tab;
  document.querySelectorAll('#logTabs .seg-btn').forEach(b=>{
    b.classList.toggle('on', b.dataset.logtab === tab);
  });
  $('logDayRow').hidden = tab !== 'day';
  $('logTimeRow').hidden = tab !== 'time';
  logLoad();
}
async function logLoad(){
  try{
    let r;
    if(LOG.tab === 'session'){
      r = await api('/api/logs/session');
      LOG.text = r.text || '';
    }else if(LOG.tab === 'day'){
      const d = $('logDaySel').value;
      if(!d){ LOG.text = ''; }
      else { r = await api('/api/logs/day?date=' + encodeURIComponent(d)); LOG.text = r.text || ''; }
    }else{
      const d = $('logDate').value || '';
      const t = $('logTime').value || '00:00';
      if(!d){ LOG.text = ''; }
      else{
        const p = d.split('-'), hm = t.split(':');
        const q = '/api/logs/since?y=' + (+p[0]) + '&m=' + (+p[1]) + '&d=' + (+p[2])
                + '&h=' + (+hm[0]) + '&mi=' + (+(hm[1]||0));
        r = await api(q);
        LOG.text = r.text || '';
      }
    }
    $('logBox').textContent = LOG.text;
  }catch(e){ toast(e.message, true); }
}
/* 初始化日期选择器默认值 */
(function(){
  const now = new Date();
  const pad = n=> (n<10?'0':'')+n;
  const today = now.getFullYear() + '-' + pad(now.getMonth()+1) + '-' + pad(now.getDate());
  const dEl = $('logDate');
  if(dEl && !dEl.value) dEl.value = today;
  const tEl = $('logTime');
  if(tEl && !tEl.value) tEl.value = pad(now.getHours()) + ':' + pad(now.getMinutes());
})();

$('logTabs').addEventListener('click', e=>{
  const b = e.target.closest('.seg-btn');
  if(b) logSwitchTab(b.dataset.logtab);
});
if($('logDaySel')) $('logDaySel').addEventListener('change', logLoad);
if($('logDate')) $('logDate').addEventListener('change', logLoad);
if($('logTime')) $('logTime').addEventListener('change', logLoad);
if($('logRefresh')) $('logRefresh').addEventListener('click', logLoad);
if($('logOk')) $('logOk').addEventListener('click', ()=> $('logMask').hidden = true);
if($('logMask')) $('logMask').addEventListener('click', e=>{ if(e.target === $('logMask')) $('logMask').hidden = true; });

if($('logCopy')) $('logCopy').addEventListener('click', ()=>{
  if(!LOG.text) return toast(T('这一段没有日志', 'Nothing to copy'), true);
  copyText(LOG.text, T('日志已复制，共 ', 'Log copied: ') + '');
});
/* 保存为 TXT：先选目录，再写文件 */
if($('logSave')) $('logSave').addEventListener('click', async ()=>{
  if(!LOG.text) return toast(T('这一段没有日志', 'Nothing to save'), true);
  try{
    const r = await api('/api/pickdir', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({initial:(LOG.meta && LOG.meta.dir) || ''})});
    if(!r || r.status !== 'ok' || !r.path) {
      if(r && r.status === 'cancel') return;
      return toast(T('没有选择目录', 'No folder chosen'), true);
    }
    const name = 'pdfmask-log-' + (LOG.tab === 'session' ? (LOG.meta.session||'session')
      : (LOG.tab === 'day' ? $('logDaySel').value : ($('logDate').value||'log')));
    const out = await api('/api/logs/export', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({dir:r.path, name:name, text:LOG.text})});
    toast(T('已保存：', 'Saved: ') + out.path);
  }catch(e){ toast(e.message, true); }
});

/* ---- 清除日志：两步确认 ---- */
if($('logClear')) $('logClear').addEventListener('click', ()=>{
  $('logClearMask').hidden = false;
  updateClearPreview();
});
function updateClearPreview(){
  const s = $('clearStart').value, e = $('clearEnd').value;
  const days = (LOG.meta && LOG.meta.days) || [];
  if(!s || !e){ $('clearPreview').textContent = T('请选择起止日期', 'Pick a date range'); return; }
  const hi = s > e ? s : e, lo = s > e ? e : s;
  const hit = days.filter(d=> d >= lo && d <= hi);
  $('clearPreview').textContent = hit.length
    ? T('将删除 ' + hit.length + ' 天的日志：' + hit.join('、'), 'Will delete ' + hit.length + ' day(s): ' + hit.join(', '))
    : T('这个区间内没有日志', 'No logs in this range');
}
if($('clearStart')) $('clearStart').addEventListener('change', updateClearPreview);
if($('clearEnd')) $('clearEnd').addEventListener('change', updateClearPreview);
if($('clearCancel')) $('clearCancel').addEventListener('click', ()=> $('logClearMask').hidden = true);
if($('clearNext')) $('clearNext').addEventListener('click', ()=>{
  const s = $('clearStart').value, e = $('clearEnd').value;
  if(!s || !e) return toast(T('请选择起止日期', 'Pick a date range'), true);
  const hi = s > e ? s : e, lo = s > e ? e : s;
  const days = (LOG.meta && LOG.meta.days) || [];
  const hit = days.filter(d=> d >= lo && d <= hi);
  if(!hit.length) return toast(T('这个区间没有日志', 'No logs in range'), true);
  LOG.clearRange = {start:lo, end:hi, n:hit.length};
  $('logClearMask').hidden = true;
  $('logConfirmMask').hidden = false;
  $('confirmText').textContent = T('将永久删除 ' + hit.length + ' 天的日志（' + lo + ' 至 ' + hi + '），删掉就找不回来了。确定吗？',
    'Permanently delete ' + hit.length + ' day(s) of logs (' + lo + ' – ' + hi + '). This cannot be undone.');
});
if($('confirmNo')) $('confirmNo').addEventListener('click', ()=> $('logConfirmMask').hidden = true);
if($('confirmYes')) $('confirmYes').addEventListener('click', async ()=>{
  const r = LOG.clearRange;
  if(!r) return;
  try{
    const out = await api('/api/logs/delete', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({start:r.start, end:r.end})});
    $('logConfirmMask').hidden = true;
    toast(T('已删除 ' + (out.removed||0) + ' 个日志文件', 'Deleted ' + (out.removed||0) + ' log file(s)'));
    await logLoadMeta();
    logLoad();
  }catch(e){ toast(e.message, true); }
});
if($('logConfirmMask')) $('logConfirmMask').addEventListener('click', e=>{ if(e.target === $('logConfirmMask')) $('logConfirmMask').hidden = true; });

/* ---- 反馈引导 ---- */
function renderFbTpl(){
  const ver = 'v' + ((LOG.meta && LOG.meta.version) || '?');
  const os = navigator.userAgent;
  const tpl = T(
    '【版本】' + ver + '\n【机型/系统】' + os + '\n\n【问题】一句话说清。\n\n【复现步骤】\n1. 打开 …\n2. 点开 …\n3. 结果 …\n\n【实际看到】…\n【预期】…\n\n【日志】见下方粘贴，或附带导出的 TXT。',
    '[Version] ' + ver + '\n[Device/OS] ' + os + '\n\n[Problem] One sentence.\n\n[Steps]\n1. Open …\n2. Tap …\n3. Result …\n\n[Actual] …\n[Expected] …\n\n[Logs] Paste below or attach the exported TXT.');
  $('fbTpl').textContent = tpl;
}
if($('logCopyTpl')) $('logCopyTpl').addEventListener('click', ()=>{
  copyText($('fbTpl').textContent, T('反馈模板已复制', 'Template copied'));
});
if($('fbGithub')) $('fbGithub').addEventListener('click', ()=>{
  openUpdateUrl('https://github.com/neurotracee/pdf-privacy-masker/issues/new');
});
if($('fbGitee')) $('fbGitee').addEventListener('click', ()=>{
  openUpdateUrl('https://gitee.com/bio234/pdf-privacy-masker/issues/new');
});

/* 入口按钮 */
if($('setLogBtn')) $('setLogBtn').addEventListener('click', logOpen);
if($('aboutLogBtn')) $('aboutLogBtn').addEventListener('click', ()=>{
  $('aboutMask').hidden = true; logOpen();
});

/* 上次异常结束：首次加载时提示去关于页看日志
   只认「日志里真的写了未捕获异常」那种崩溃；关窗口、被系统杀掉不算，
   同一个崩溃也只提示一次（看完/关掉都记一笔，刷新页面不再弹）。 */
(async function checkPrevCrash(){
  try{
    const m = await api('/api/logs/meta');
    if(m && m.prevCrashed){
      setTimeout(()=>{
        const go = confirm(T('上次运行似乎崩溃了（日志里有未捕获的异常）。\n要去「关于 → 查看运行日志」看看吗？',
                             'The last session crashed (an uncaught error was logged).\nOpen About → View logs?'));
        if(m.prevSession){
          api('/api/logs/crash_seen', {method:'POST', headers:{'Content-Type':'application/json'},
            body: JSON.stringify({session: m.prevSession})}).catch(()=>{});
        }
        if(go){
          $('aboutMask').hidden = false; logOpen();
        }
      }, 800);
    }
  }catch(e){}
})();

/* ===== 定稿控制台交互接线：侧栏三页签 / 搜索 / 更多菜单 / 浮层 ===== */
(function(){
  const $$ = s => document.querySelector(s);
  const sideTab = tab => {
    document.querySelectorAll('.side-tab').forEach(b=>b.classList.toggle('active', b.dataset.tab===tab));
    const map={res:'paneRes',white:'paneWhite',rep:'paneRep'};
    Object.keys(map).forEach(k=>{ const el=$(map[k]); if(el) el.hidden = (k!==tab); });
    document.body.classList.remove('side-open');
  };
  document.querySelectorAll('.side-tab').forEach(b=> b.addEventListener('click', ()=>sideTab(b.dataset.tab)));
  const search = $('listSearch');
  if(search) search.addEventListener('input', ()=>{ S.search = search.value || ''; renderList(); });
  if($('sideToggle')) $('sideToggle').addEventListener('click', ()=> document.body.classList.toggle('side-open'));
  if($('viewer')) $('viewer').addEventListener('click', e=>{ if(e.target.id==='viewer') document.body.classList.remove('side-open'); });
  if($('styleTopBtn')) $('styleTopBtn').addEventListener('click', e=>{
    e.stopPropagation();
    toggleOppoBar();
  });
  if($('hintTopBtn')) $('hintTopBtn').addEventListener('click', ()=>{ const p=$('hintTopPop'); p.hidden=!p.hidden; });
  if($('hintClose')) $('hintClose').addEventListener('click', ()=>{ $('hintTopPop').hidden=true; });
  if($('panBtn')) $('panBtn').addEventListener('click', ()=>setMode('pan'));
  if($('surnameChip')) $('surnameChip').addEventListener('click', ()=>{
    const chk=$('surnameChk'); if(!chk) return;
    chk.checked = !chk.checked; chk.dispatchEvent(new Event('change'));
  });
  const more=$('moreBtn'), pop=$('morePop');
  if(more && pop){
    more.addEventListener('click', e=>{ e.stopPropagation(); pop.hidden=!pop.hidden; });
    document.addEventListener('click', e=>{ if(!pop.hidden && !pop.contains(e.target) && e.target!==more) pop.hidden=true; });
    const link=(a,b)=>$(a)&&$(a).addEventListener('click',()=>{ pop.hidden=true; $(b).click(); });
    link('mReset','resetBtn'); link('mBack','backBtn'); link('mHw','hwBtn');
  }
  const styleNames={pixel:T('像素','Pixel'),blur:T('模糊','Blur'),smear:T('擦色','Smear'),dots:T('圆点','Dots')};
  let lastStyle='', lastSur=null;
  setInterval(()=>{
    const cur=S.maskStyle||'pixel';
    if(cur!==lastStyle){ lastStyle=cur; const el=$('styleTopLabel'); if(el) el.textContent=styleNames[cur]||cur; }
    const chk=$('surnameChk'); if(chk && chk.checked!==lastSur){
      lastSur=chk.checked; const lab=$('surnameChipLabel'); if(lab) lab.textContent = chk.checked ? '姓氏已遮' : '保留姓氏';
      const chip=$('surnameChip'); if(chip) chip.style.color = chk.checked ? 'var(--accent)' : 'var(--ink2)';
    }
  },300);
  // 拖入模式时隐藏工作台内浮层
  const fitOnce = () => {
    const w=$('workView'), c=$('canvasWrap');
    if(!w || w.hidden || !c || !S.pages || !S.pages.length) return;
    if(fitOnce.done) return;
    const r=c.getBoundingClientRect();
    const z=Math.max(0.35, Math.min(1.2, Math.min((r.height-160)/877, (r.width-80)/620)));
    fitOnce.done=true; S.zoom=Math.round(z*100)/100; refreshPreview();
  };
  const obs=new MutationObserver(()=>{ const w=$('workView'); if(w && !w.hidden){ document.body.classList.remove('side-open'); setTimeout(fitOnce,60); } });
  if($('workView')) obs.observe($('workView'),{attributes:true,attributeFilter:['hidden']});
  window.addEventListener('resize', ()=>{ if(!document.body.classList.contains('fs-mode')) { /* 保持用户缩放 */ } });
  setInterval(()=>{ const st=$('sumTotal'); if(st && S && S.findings) st.textContent=S.findings.length; },300);
})();

/* ===== 新手手势教程（手形动画 + 亲手跟做 + 只首次自动弹一次） ===== */
(function(){
  const HAND_SVG = '<svg viewBox="0 0 24 24" width="38" height="38" fill="none"><path d="M9 11.5V4.6a1.5 1.5 0 0 1 3 0v5.4m0-1.6a1.5 1.5 0 0 1 3 0V11m0-1.2a1.5 1.5 0 0 1 3 0v4.7c0 3.4-2.4 6-6 6h-1.4c-2.3 0-3.8-1-5-2.8l-2.4-3.6a1.55 1.55 0 0 1 2.5-1.85L9 14.2" fill="#ffffff" stroke="#1e293b" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const STEPS = [
    {key:'start', zh:'欢迎使用新手引导', en:'Welcome to the guide'},
    {key:'tap', zh:'手势 1：双击取消 / 恢复', en:'Gesture 1: double-click'},
    {key:'pinch', zh:'手势 2：缩放查看', en:'Gesture 2: zoom'},
    {key:'box', zh:'手势 3：拖动框选', en:'Gesture 3: drag to box'},
    {key:'realTap', zh:'上手 1：双击圈出的方框', en:'Practice 1: double-click the box'},
    {key:'realStyle', zh:'上手 2：换打码效果', en:'Practice 2: mask style'},
    {key:'realPage', zh:'上手 3：翻到第 2 页', en:'Practice 3: page 2'},
    {key:'finish', zh:'最后两个小技巧与导出', en:'Last tips & export'}
  ];
  const TUT = {open:false, step:0, done:false, poller:null, timer:null, guideTimer:null, guideFn:null, baseZ:1, z:1, pts:{}, lastDist:0, loadedSample:false, baseline:null, autoStarted:false};
  const root = $('tutRoot'), stage = $('tutStage'), desc = $('tutDesc'), hint = $('tutHint'),
        nextBtn = $('tutNext'), prevBtn = $('tutPrev'), realTag = $('tutRealTag'), tutCard = $('tutCard');
  const spotEl = $('tutSpot'), spotTag = $('tutSpotTag'), guideHand = $('tutGuideHand');
  if(guideHand) guideHand.innerHTML = HAND_SVG;

  // 第 5–8 步：把蓝框 + 手形 + 小气泡直接套在真实控件上（pointer-events:none，不挡用户点击）
  function hideGuide(){
    if(TUT.guideTimer){ clearInterval(TUT.guideTimer); TUT.guideTimer = null; }
    TUT.guideFn = null;
    if(spotEl) spotEl.hidden = true;
    if(spotTag) spotTag.hidden = true;
    if(guideHand) guideHand.hidden = true;
  }
  function paintGuide(){
    const fn = TUT.guideFn; if(!fn) return;
    let r = null;
    try{ r = fn(); }catch(e){}
    if(!r || !(r.width > 0) || !(r.height > 0)){
      if(spotEl) spotEl.hidden = true; if(guideHand) guideHand.hidden = true; if(spotTag) spotTag.hidden = true;
      return;
    }
    const pad = 5;
    const x = r.left - pad, y = r.top - pad, w = r.width + pad * 2, h = r.height + pad * 2;
    spotEl.style.left = x + 'px'; spotEl.style.top = y + 'px';
    spotEl.style.width = Math.max(18, w) + 'px'; spotEl.style.height = Math.max(18, h) + 'px';
    spotEl.hidden = false;
    guideHand.style.left = Math.min(window.innerWidth - 46, x + w - 12) + 'px';
    guideHand.style.top = Math.min(window.innerHeight - 46, y + h + 2) + 'px';
    guideHand.hidden = false;
    spotTag.style.left = Math.max(60, Math.min(window.innerWidth - 60, x + w / 2)) + 'px';
    spotTag.style.top = Math.max(6, y - 34) + 'px';
    spotTag.hidden = false;
  }
  function guideTo(rectFn, label){
    hideGuide();
    TUT.guideFn = rectFn;
    if(spotTag) spotTag.textContent = label || '';
    paintGuide();
    TUT.guideTimer = setInterval(paintGuide, 120);
  }
  function waitFor(fn, ms){
    const t0 = Date.now();
    return new Promise(resolve=>{
      const tick = ()=>{
        let v = null;
        try{ v = fn(); }catch(e){}
        if(v) return resolve(v);
        if(Date.now() - t0 > (ms || 6000)) return resolve(null);
        setTimeout(tick, 120);
      };
      tick();
    });
  }
  function clearTimers(){
    if(TUT.poller){ clearInterval(TUT.poller); TUT.poller = null; }
    if(TUT.timer){ clearTimeout(TUT.timer); TUT.timer = null; }
    hideGuide();
  }
  function markDone(){
    CFG.tutorialDone = true;
    try{ localStorage.setItem('pdfmask_tutorial_done', '1'); }catch(e){}
    api('/api/settings', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({tutorialDone:true})}).catch(()=>{});
  }
  function closeTut(skipped){
    clearTimers();
    TUT.open = false;
    root.hidden = true;
    realTag.hidden = true;
    markDone();
    toast(skipped
      ? T('已跳过最后一步，新手教程已结束，以后升级也不会自动弹出；想重看可在「更多」里点开', 'Finished on the last step. Tutorial will not auto-pop; replay anytime from More.')
      : T('引导完成！示例 PDF 可以继续随便练习，看完或跳过都不会再自动弹', 'Tutorial done! You can keep practicing on the sample PDF.'), false);
  }
  // 「跳过本步」只跳过当前这一步进入下一步，不关闭整个教程、不写入 tutorialDone；最后一步跳过即结束教程
  function skipOneStep(){
    clearTimers();
    if(TUT.step < STEPS.length - 1){
      const cur = TUT.step;
      enterStep(cur + 1);
      toast(T('已跳过第 ' + (cur + 1) + ' 步，进入第 ' + (cur + 2) + ' 步（新手教程继续，不会结束）',
        'Skipped step ' + (cur + 1) + ' only; moving to step ' + (cur + 2)), false);
    }else{
      closeTut(true);
    }
  }
  function completeStep(){
    if(TUT.done) return;
    TUT.done = true;
    if(TUT.poller){ clearInterval(TUT.poller); TUT.poller = null; }
    hideGuide();
    hint.className = 'tut-hint ok';
    hint.textContent = T('✓ 跟做完成！即将进入下一步…（也可直接点「下一步」）', '✓ Done! Moving to next step…');
    nextBtn.disabled = false;
    TUT.timer = setTimeout(()=>{
      TUT.timer = null;
      if(TUT.open && TUT.step < STEPS.length - 1) enterStep(TUT.step + 1);
    }, 1000);
  }
  async function loadSampleDoc(force){
    if(TUT.loadingSample) return false;
    if(!force && TUT.loadedSample && S.docId) return true;
    TUT.loadingSample = true;
    hint.className = 'tut-hint';
    hint.textContent = T('正在载入两页虚构示例 PDF 并本地识别…', 'Loading 2-page sample PDF…');
    try{
      const d = await api('/api/sample', {method:'POST', headers:{'Content-Type':'application/json'}, body:'{}'});
      applyDoc(d);
      TUT.loadedSample = true;
      return true;
    }catch(e){
      toast(T('载入示例失败：', 'Failed to load sample: ') + (e.message || e), true);
      return false;
    }finally{ TUT.loadingSample = false; }
  }
  function selSig(){
    return Array.from(S.sel || new Set()).slice().sort().join(',');
  }

  function bindStartStage(){
    stage.innerHTML = '<button class="tut-mini-btn" id="tutMiniBtn" type="button">点我试一下</button>'
      + '<div class="tut-ring"></div><div class="tut-hand h1">' + HAND_SVG + '</div>';
    $('tutMiniBtn').addEventListener('click', function(){
      this.classList.add('ok'); this.textContent = '✓ 很好！';
      completeStep();
    });
    desc.textContent = T('接下来我用手形演示教你 3 个手势，并在两页示例 PDF（全是虚构信息）上带你亲手练一遍。每一步亲手跟做后才会进入下一步；不想学随时点右上角「跳过」。',
      'A hand icon will demo 3 gestures, then we practice on a 2-page fictional sample PDF. Do each step yourself to advance; tap Skip anytime.');
  }
  function bindTapStage(){
    stage.innerHTML = '<div style="display:flex;gap:14px;flex-wrap:wrap;justify-content:center;padding:0 12px">'
      + '<span class="tut-box" data-p="0">138****1234</span><span class="tut-box" data-p="1">张*</span><span class="tut-box" data-p="2">1101********0011</span></div>'
      + '<div class="tut-ring"></div><div class="tut-hand hdbl"></div>';
    stage.querySelector('.tut-hand').innerHTML = HAND_SVG;
    stage.querySelectorAll('.tut-box').forEach(b=>b.addEventListener('dblclick', e=>{
      e.preventDefault();
      b.classList.toggle('picked');
      completeStep();
    }));
    desc.textContent = T('照着手的样子，在上面练习区里「双击」（快速点两下）任意一个红色方框：双击一次 = 取消这处打码，再双击 = 恢复。正式文档的纸面方框也是这样双击取消/恢复；左侧列表里的复选框才是单击勾选/取消。',
      'Follow the hand: double-click (two quick clicks) a red box in the practice area to unmask it, double-click again to re-mask. In real documents, double-click a box on the page; list checkboxes are single-click.');
  }
  function bindPinchStage(){
    TUT.z = 1; TUT.pts = {}; TUT.lastDist = 0;
    stage.style.display = 'block';
    stage.innerHTML = '<div class="tut-zoom-doc" id="tutZoomDoc" style="margin:18px auto 0">'
      + '<b>练习页</b><br>138 1234 5678<br>双指捏合或滚轮缩放<br><br>看这里变大变小</div>'
      + '<div class="tut-hand hpinch-l">' + HAND_SVG + '</div><div class="tut-hand hpinch-r">' + HAND_SVG + '</div>'
      + '<div class="tut-zoom-btns"><button id="tutZmOut" type="button">−</button><button id="tutZmIn" type="button">+</button></div>';
    const doc = $('tutZoomDoc');
    const applyZ = nz => {
      TUT.z = Math.max(0.55, Math.min(2.2, nz));
      doc.style.transform = 'scale(' + TUT.z.toFixed(2) + ')';
      if(Math.abs(TUT.z - 1) >= 0.15) completeStep();
    };
    stage.onwheel = e => { e.preventDefault(); applyZ(TUT.z * (e.deltaY < 0 ? 1.2 : 0.82)); };
    $('tutZmIn').addEventListener('click', ()=>applyZ(TUT.z + 0.25));
    $('tutZmOut').addEventListener('click', ()=>applyZ(TUT.z - 0.25));
    stage.addEventListener('pointerdown', e=>{ TUT.pts[e.pointerId] = {x:e.clientX, y:e.clientY}; });
    stage.addEventListener('pointermove', e=>{
      if(!TUT.pts[e.pointerId]) return;
      TUT.pts[e.pointerId] = {x:e.clientX, y:e.clientY};
      const ids = Object.keys(TUT.pts);
      if(ids.length >= 2){
        const a = TUT.pts[ids[0]], b = TUT.pts[ids[1]];
        const d = Math.hypot(a.x-b.x, a.y-b.y);
        if(TUT.lastDist > 0) applyZ(TUT.z * (d / TUT.lastDist));
        TUT.lastDist = d;
      }
    });
    const up = e=>{ delete TUT.pts[e.pointerId]; if(Object.keys(TUT.pts).length < 2) TUT.lastDist = 0; };
    stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
    desc.textContent = T('双指捏合可放大/缩小，两指一起移动可看四周。电脑上用触摸板双指（或 Ctrl+滚轮）；也可以直接把鼠标放练习区滚轮缩放，或点右下角 −/+。',
      'Pinch with two fingers to zoom, or two-finger pan. On desktop use trackpad pinch / Ctrl+wheel / mouse wheel over this area, or −/+ buttons.');
  }
  function bindBoxStage(){
    stage.style.display = 'block';
    stage.innerHTML = '<div style="position:absolute;left:26px;top:24px;color:#475569;font-size:12px;line-height:1.9">收货人：王小明<br>电话：13900001111</div>'
      + '<div class="tut-hand hdrag">' + HAND_SVG + '</div>';
    let stPt = null, live = null;
    stage.addEventListener('pointerdown', e=>{
      const r = stage.getBoundingClientRect();
      stPt = {x:e.clientX - r.left, y:e.clientY - r.top};
      live = document.createElement('div'); live.className = 'tut-live-rect';
      stage.appendChild(live);
      try{ stage.setPointerCapture(e.pointerId); }catch(err){}
    });
    stage.addEventListener('pointermove', e=>{
      if(!stPt || !live) return;
      const r = stage.getBoundingClientRect();
      const x = e.clientX - r.left, y = e.clientY - r.top;
      live.style.left = Math.min(stPt.x, x) + 'px'; live.style.top = Math.min(stPt.y, y) + 'px';
      live.style.width = Math.abs(x - stPt.x) + 'px'; live.style.height = Math.abs(y - stPt.y) + 'px';
    });
    const endDrag = e=>{
      if(!stPt) return;
      const r = stage.getBoundingClientRect();
      const x = e.clientX - r.left, y = e.clientY - r.top;
      const w = Math.abs(x - stPt.x), h = Math.abs(y - stPt.y);
      if(live){ live.remove(); live = null; }
      if(w >= 36 && h >= 14){
        const b = document.createElement('div'); b.className = 'tut-box picked';
        b.style.position = 'absolute'; b.style.left = Math.min(stPt.x, x) + 'px'; b.style.top = Math.min(stPt.y, y) + 'px';
        b.style.width = w + 'px'; b.style.height = h + 'px'; b.style.padding = '0';
        stage.appendChild(b);
        completeStep();
      }
      stPt = null;
    };
    stage.addEventListener('pointerup', endDrag); stage.addEventListener('pointercancel', ()=>{ if(live){live.remove(); live=null;} stPt=null; });
    desc.textContent = T('识别漏掉的内容时，照着手的样子在练习区按住拖出一个方框（约一截文字大小）。正式文档里底部「框选」模式下拖画；长按再拖也可以。',
      'Drag across the practice area to draw a box like the hand. In real documents use Box mode (or long-press drag).');
  }

  // 第 5 步（上手 1）：锁定左侧列表第一行 + 它在纸面上的方框，要求用户双击/勾选「这一处」
  function guideFinding(){
    const row = document.querySelector('#list .row');
    if(!row) return null;
    const id = row.getAttribute('data-id');
    return (S.findings || []).find(f => String(f.id) === String(id)) || null;
  }
  function previewBoxRect(f){
    const img = $('pageImg');
    if(!img || !img.src || img.naturalWidth <= 0 || !f || !f.rect) return null;
    const r = img.getBoundingClientRect();
    const z = S.zoom || 1;
    const b = f.rect;
    return {left: r.left + b[0] * z, top: r.top + b[1] * z, width: Math.max(8, (b[2] - b[0]) * z), height: Math.max(8, (b[3] - b[1]) * z)};
  }

  async function enterStep(i){
    clearTimers();
    TUT.step = i; TUT.done = false;
    const st = STEPS[i];
    $('tutPill').textContent = T('第 ' + (i+1) + ' / ' + STEPS.length + ' 步', 'Step ' + (i+1) + ' of ' + STEPS.length);
    $('tutTitle').textContent = T(st.zh, st.en);
    const skBtn = $('tutSkip');
    if(skBtn) skBtn.textContent = (i === STEPS.length - 1) ? T('结束教程', 'Finish tutorial') : T('跳过本步', 'Skip step');
    $('tutBarFill').style.width = Math.round(((i+1)/STEPS.length)*100) + '%';
    prevBtn.style.visibility = i === 0 ? 'hidden' : 'visible';
    nextBtn.disabled = false;
    nextBtn.textContent = (i === STEPS.length - 1) ? T('完成引导', 'Finish') : T('下一步', 'Next');
    stage.className = ''; stage.style.display = 'flex'; stage.onwheel = null;
    hint.className = 'tut-hint'; hint.textContent = T('完成本步动作后自动进入下一步；点右上「跳过本步」只跳过当前这一步，不会结束全部教学。', 'Finish the action to advance; "Skip step" only skips this step and keeps the tutorial open.');
    realTag.hidden = true;
    tutCard.classList.toggle('tut-strip', i === 4 || i === 5 || i === 6);

    if(i === 0){ nextBtn.disabled = true; bindStartStage(); }
    else if(i === 1){ nextBtn.disabled = true; bindTapStage(); }
    else if(i === 2){ nextBtn.disabled = true; bindPinchStage(); }
    else if(i === 3){ nextBtn.disabled = true; bindBoxStage(); }
    else if(i === 4){
      stage.classList.add('compact');
      stage.innerHTML = '<span class="tut-box picked" style="text-decoration:line-through">双击取消</span><div class="tut-hand hdbl">' + HAND_SVG + '</div>';
      desc.textContent = T('已为你打开两页虚构示例 PDF。看蓝框和手的位置：在纸面上「双击」圈出的这个方框（快速点两下）= 取消这处打码，再双击 = 恢复。也可以点左侧列表里蓝框圈出的那个复选框（它的效果和双击方框一样）。',
        'Loaded the 2-page fictional sample. Follow the blue ring & hand: double-click the circled box on the page (two quick clicks) to unmask it, double-click again to re-mask. The circled checkbox in the list works too.');
      nextBtn.disabled = true;
      const ok = await loadSampleDoc(false);
      if(!ok){ hint.textContent = T('示例载入未成功，可点下方「下一步」重试或点跳过。', 'Sample failed to load. Click Next to retry or Skip.'); nextBtn.disabled = false; return; }
      if((S.page || 0) !== 0) goPage(-(S.page || 0));
      const tf = await waitFor(()=>guideFinding(), 8000);
      await waitFor(()=>{ const im = $('pageImg'); return im && im.complete && im.naturalWidth > 0; }, 8000);
      if(!tf){
        hint.textContent = T('请动手试一下（未完成前「下一步」锁定）', 'Try it to unlock Next');
        TUT.baseline = selSig();
        TUT.poller = setInterval(()=>{ if(selSig() !== TUT.baseline) completeStep(); }, 300);
        return;
      }
      const wasOn = S.sel.has(tf.id);
      TUT.baseline = selSig();
      hint.className = 'tut-hint';
      hint.textContent = T('在蓝框圈出的方框上双击两下（或点左侧蓝框那行的复选框）', 'Double-click the circled box (or tick the circled list row)');
      guideTo(()=>previewBoxRect(tf), T('双击这个方框', 'Double-click this box'));
      TUT.poller = setInterval(()=>{
        if(S.sel.has(tf.id) !== wasOn) completeStep();
      }, 250);
    }
    else if(i === 5){
      // 目标圆标按「当前效果」动态选：默认点「模糊」，如果本来就是模糊就改成点「圆点」，
      // 否则点同一个已选中的圆标状态不会变，会卡在这一步。
      const baseStyle = S.maskStyle || 'pixel';
      const stMap = {
        pixel: ['blur', '模糊', 'Blur'],
        blur: ['dots', '圆点', 'Dots'],
        smear: ['blur', '模糊', 'Blur'],
        dots: ['smear', '擦色', 'Smear']
      };
      const stPick = stMap[baseStyle] || stMap.pixel;
      const tKey = stPick[0];
      const tZh = stPick[1], tEn = stPick[2];
      stage.classList.add('compact');
      stage.innerHTML = '<span style="background:#2f6bff;color:#fff;border-radius:99px;padding:4px 12px;font-size:12px">像素 ▾</span><div class="tut-hand h1">' + HAND_SVG + '</div>';
      desc.textContent = T('照蓝框分两下点：① 先点左上角圈出的「像素 ▾」按钮，打开打码效果条；② 再点效果条里圈出的「' + tZh + '」圆标，把打码效果换成' + tZh + '（也可以点别的圆标试试）。',
        'Two clicks, follow the rings: ① click the circled “Pixel ▾” pill at top-left to open the effect bar; ② click the circled “' + tEn + '” circle in it to switch the mask style.');
      nextBtn.disabled = true;
      let phase = 0;
      const chip = $('styleTopBtn');
      if(chip) guideTo(()=>chip.getBoundingClientRect(), T('① 先点这里', '① Click here first'));
      hint.className = 'tut-hint';
      hint.textContent = T('先点左上角蓝框里的「像素 ▾」按钮（未完成前「下一步」锁定）', 'First click the circled style pill');
      TUT.poller = setInterval(()=>{
        if(phase === 0 && OPPO_OPEN){
          phase = 1;
          hint.textContent = T('现在点效果条里蓝框圈出的「' + tZh + '」圆标', 'Now click the circled “' + tEn + '” circle');
          guideTo(()=>{
            const el = document.querySelector('#oppoDSlot [data-opstyle="' + tKey + '"]');
            return el ? el.getBoundingClientRect() : null;
          }, T('② 再点这里', '② Then click here'));
        }
        if((S.maskStyle || 'pixel') !== baseStyle) completeStep();
      }, 250);
    }
    else if(i === 6){
      stage.classList.add('compact');
      stage.innerHTML = '<span style="font-size:13px;color:#334155;font-weight:600">‹ 1 / 2 ›</span><div class="tut-hand h1">' + HAND_SVG + '</div>';
      desc.textContent = T('示例共 2 页：点底部翻页条里蓝框圈出的「›」右箭头（或按键盘右方向键）翻到第 2 页。',
        'Sample has 2 pages: click the circled › arrow in the bottom page bar (or press the Right arrow key).');
      nextBtn.disabled = true;
      if(OPPO_OPEN) closeOppoBar(true);
      const basePage = S.page || 0;
      const nb = $('nextPage');
      if(nb) guideTo(()=>nb.getBoundingClientRect(), T('点这里翻到第 2 页', 'Click here: go to page 2'));
      hint.className = 'tut-hint';
      hint.textContent = T('点底部蓝框里的「›」右箭头翻页（未完成前「下一步」锁定）', 'Click the circled › arrow (unlocks Next)');
      TUT.poller = setInterval(()=>{ if((S.page || 0) !== basePage) completeStep(); }, 250);
    }
    else {
      stage.classList.add('compact');
      stage.innerHTML = '<span class="tut-box picked" style="text-decoration:line-through">双击取消</span><div class="tut-hand hdbl">' + HAND_SVG + '</div>';
      hint.textContent = T('看完点「完成引导」，以后不会再自动弹出；入口保留在「更多」「关于」和首页。', 'Click Finish — never auto-pops again.');
      desc.textContent = T('1) 双击方框：取消/恢复该处打码（橡皮模式下双击撤销最后一笔）。\n2) 右上角方框放大按钮：进全屏核对，Esc 退出。\n3) 底部「效果预览」：看打码后真实效果；右下角「生成打码 PDF」正式导出（原文件永不改动）。',
        '1) Double-click a box to unmask/re-mask it. 2) Fullscreen button top-right (Esc to exit). 3) Preview toggle shows real masked result; "Mask PDF" bottom-right exports without modifying the original.');
      desc.style.whiteSpace = 'pre-line';
    }
    if(i !== STEPS.length - 1) desc.style.whiteSpace = '';
  }

  function openTutorial(){
    $('aboutMask').hidden = true;
    $('hintTopPop') && ($('hintTopPop').hidden = true);
    TUT.open = true;
    root.hidden = false;
    enterStep(0);
  }

  nextBtn.addEventListener('click', ()=>{
    if(!TUT.done && (TUT.step === 4 || TUT.step === 5 || TUT.step === 6)){
      enterStep(TUT.step);
      return;
    }
    clearTimers();
    if(TUT.step >= STEPS.length - 1){ closeTut(false); return; }
    enterStep(TUT.step + 1);
  });
  prevBtn.addEventListener('click', ()=>{
    clearTimers();
    enterStep(Math.max(0, TUT.step - 1));
  });
  $('tutSkip').addEventListener('click', skipOneStep);

  if($('tutDropBtn')) $('tutDropBtn').addEventListener('click', openTutorial);
  if($('aboutTutBtn')) $('aboutTutBtn').addEventListener('click', openTutorial);
  if($('mTut')) $('mTut').addEventListener('click', ()=>{ $('morePop').hidden = true; openTutorial(); });
  const openSampleOnly = async ()=>{
    if(await loadSampleDoc(true)) toast(T('已打开两页示例 PDF（全部为虚构数据），随便练！', 'Opened 2-page sample PDF (all fictional). Have fun!'));
  };
  if($('sampleDropBtn')) $('sampleDropBtn').addEventListener('click', openSampleOnly);
  if($('aboutSampleBtn')) $('aboutSampleBtn').addEventListener('click', ()=>{ $('aboutMask').hidden = true; openSampleOnly(); });
  if($('mSample')) $('mSample').addEventListener('click', ()=>{ $('morePop').hidden = true; openSampleOnly(); });

  // 首次安装只自动弹这一次：看完或点跳过都会把 tutorialDone=true 写进设置文件（localStorage 兜底）。
  // 以后升级更新版本号变化也不会再弹；若启动时有其他弹窗（快捷方式/更新）先等它们关掉再弹。
  function maybeAutoTut(){
    let lsDone = false;
    try{ lsDone = localStorage.getItem('pdfmask_tutorial_done') === '1'; }catch(e){}
    if((CFG && CFG.tutorialDone) || lsDone || TUT.autoStarted) return;
    let tries = 0;
    const iv = setInterval(()=>{
      tries++;
      if(TUT.autoStarted || (CFG && CFG.tutorialDone)){ clearInterval(iv); return; }
      const busy = ['scMask','autoUpdMask','aboutMask','saveMask','setMask','styleMask'].some(id=>{ const el=$(id); return el && !el.hidden; });
      if(!busy && document.visibilityState !== 'hidden'){
        clearInterval(iv);
        TUT.autoStarted = true;
        openTutorial();
      }else if(tries > 40){ clearInterval(iv); }
    }, 1500);
  }
  setTimeout(maybeAutoTut, 1800);
})();
</script>
</body>
</html>
"""
