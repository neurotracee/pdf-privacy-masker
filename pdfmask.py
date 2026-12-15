# -*- coding: utf-8 -*-
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 项目创作时为初中生
#
# This file is part of PDF 隐私打码工具 (PDF Privacy Masker).
#
# PDF 隐私打码工具 is free software: you can redistribute it and/or modify it
# under the terms of the GNU Affero General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the GNU Affero General Public License for more
# details.  You should have received a copy of the license along with this
# program.  If not, see <https://www.gnu.org/licenses/>.
#
# ---------------------------------------------------------------------------
# 附加条款（AGPL-3.0 第 7 条 b 项）· Additional terms
#
# 二次开发或商用必须保留下列内容，详见 ADDITIONAL-TERMS.md：
#   1. 作者署名：指导作者「项目创作时为初中生」 / 由 腾讯 WorkBuddy × DeepSeek-V4.1-Flash 开发
#      补充：多数场景与功能维护升级以 DeepSeek-V4.1-Flash 为核心骨架；偶尔也用 GLM 5.3 Flash、Hy4 Flash。
#   2. 原项目地址，且必须让使用者看得见（「关于」窗口 / 页脚 / --about 输出）
#   3. 修改过的版本必须注明「本程序基于 <原项目地址> 修改，非原作者发布」
# 程序名称「PDF 隐私打码工具」与图标不在授权范围内（AGPL-3.0 第 7 条 e 项）。
# ---------------------------------------------------------------------------
"""
PDF 隐私打码工具  (本地离线 · 单文件运行)

- 自动识别：手机号 / 身份证号 / 银行卡号 / 邮箱 / 姓名 / 座机号 / 地址 / 出生日期 / 性别 / 年龄
- 姓名保留姓氏，仅打码名字
- 带「出生 / 生日」语义的日期打码，普通会议、合同日期不打码
- 真马赛克：像素级重采样，字形不可还原，同时抹除底层文本层
- 全程本机处理，不上传任何内容；只有「检查更新」会读一个公开的版本号（断网自动跳过）
- 输出新文件，原文件只读不改

作者 / Authors
-------------
指导作者  : 项目创作时为初中生 —— 需求、识别规则的设计、验收测试全部由本人完成
            维护频率很低（作者时间精力有限，约一两个月看一次），欢迎任何人 fork 改进
开发      : 腾讯 WorkBuddy × DeepSeek-V4.1-Flash（在指导作者的指令与验收下实现）
说明：常用、惯用、主要是 DeepSeek-V4.1-Flash——大多数场景和功能维护升级都由它作核心骨架；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。

许可 / License
--------------
GNU Affero General Public License v3.0 or later（AGPL-3.0-or-later）
可自由使用、修改、再分发，也可商用；但分发（含打包后的 exe）或把修改版
作为网络服务提供时，必须同时公开完整源代码，并保留原作者署名。
详见 LICENSE 文件。
"""

import io
import json
import os
import random
import re
import subprocess
import sys
import threading
import time
import uuid
import zlib

from pdfengine import (
    Rect, Matrix, Pixmap, open_doc, new_doc, as_doc, text_length,
    PDF_REDACT_IMAGE_NONE, PDF_REDACT_IMAGE_PIXELS, PDF_REDACT_LINE_ART_NONE, PDF_REDACT_TEXT_REMOVE,
    CS_RGB,
)
from PIL import Image
import numpy as np

import pdfmask_update as _upd       # 检查更新：Gitee / GitHub 双通道
import pdfmask_log as _log          # 运行日志：启动即记、崩溃留痕、按天存档 365 天
from pdfmask_webui import HTML_UI   # 首页 HTML（含 CSS/JS），与逻辑代码分开放
from thanks_asset import QR_PNG_B64  # 赞赏码图片（base64 内嵌，单文件打包不丢）

APP_NAME = "PDF 隐私打码工具"
# 版本号统一四段：主.次.修订.小版本（见 CONTRIBUTING.md「版本号规则」）。
# 越靠右越细：日常修缺陷、改文案就动第四位；第三位留给成体系的新能力（大版本）。
VERSION = "1.4.12.2"

# ---- 署名信息（开源后请勿删除，AGPL-3.0 第 5 条要求保留版权声明） ----
AUTHOR = "项目创作时为初中生"
AUTHOR_ROLE = "项目指导作者"
DEVELOPER = "腾讯 WorkBuddy × DeepSeek-V4.1-Flash"
DEVELOPER_NOTE = "说明：常用、惯用、主要是 DeepSeek-V4.1-Flash——大多数场景和功能维护升级都由它作核心骨架；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。"
LICENSE_NAME = "AGPL-3.0-or-later"
PROJECT_URL = "https://github.com/neurotracee/pdf-privacy-masker"
# 官网（GitHub Pages，纯静态介绍页）：界面「关于」与页脚都给这个地址
SITE_URL = "https://neurotracee.github.io/pdf-privacy-masker"

# ---- 检查更新（只读一个版本号，不上传任何本地内容） ----
# 通道顺序与证书校验在 pdfmask_update.py：简体中文环境优先 Gitee、其次 GitHub。
GITEE_URL = "https://gitee.com/bio234/pdf-privacy-masker"
RELEASES_URL = PROJECT_URL + "/releases/latest"   # 兜底：GitHub 发布页
UPDATE_ASSET_SUFFIX = ".exe" if os.name == "nt" else ".AppImage"   # 这个平台看哪种资产

# ---- 微软商店特供版（MSIX）----
# 识别只认打包时写进载荷的 store-build.flag 标记文件，不靠运行时猜路径。
# 普通版没有这个文件，下面所有商店分支都不会进入，行为与原来完全一致。
# 标记文件第一行可写商店产品页地址：拿到真实 ProductId 后只改 store-identity.json
# 重新打包即可，不必改这里的代码；没有就用商店搜索页兜底。
STORE_BUILD_FLAG = "store-build.flag"
STORE_FALLBACK_URL = ("https://apps.microsoft.com/search?"
                      "query=PDF%E9%9A%90%E7%A7%81%E6%89%93%E7%A0%81%E5%B7%A5%E5%85%B7")


def _detect_store_build():
    """返回 (是否商店特供版, 商店产品页地址)。

    单文件 exe 的标记文件与 exe 同目录；开发态直接读项目根目录，便于自检。
    """
    dirs = []
    try:
        dirs.append(os.path.dirname(os.path.abspath(sys.executable)))
    except Exception:
        pass
    meipass = getattr(sys, "_MEIPASS", "")
    if meipass:
        dirs.append(meipass)
    dirs.append(os.path.dirname(os.path.abspath(__file__)))
    for d in dirs:
        p = os.path.join(d, STORE_BUILD_FLAG)
        if os.path.isfile(p):
            try:
                with open(p, encoding="utf-8") as fh:
                    url = fh.read().strip().splitlines()[0].strip()
            except Exception:
                url = ""
            return True, url or STORE_FALLBACK_URL
    return False, ""


IS_STORE_BUILD, STORE_URL = _detect_store_build()


def store_version_text(product_version):
    """产品版本 X.Y.Z.R -> 商店包版本 X.Y.(Z*100+R).0（末段必须为 0）。

    例：1.4.11.5 -> 1.4.1105.0，与 build_msix.store_version 同一口径。
    """
    p = [int(x) for x in product_version.split(".")]
    while len(p) < 4:
        p.append(0)
    return "%d.%d.%d.0" % (p[0], p[1], p[2] * 100 + p[3])

CREDIT_LINE = "指导作者：%s · 由 %s 开发 · %s 开源" % (
    AUTHOR, DEVELOPER, LICENSE_NAME)

# ---- 附加条款（AGPL-3.0 第 7 条 b 项）：二次开发 / 商用必须标注原项目地址 ----
# 这几行会出现在首页页脚、「关于」窗口和 --about 输出里，删掉即违反附加条款。
URL_SHORT = PROJECT_URL.replace("https://", "").replace("http://", "")
# Gitee 镜像：国内访问更稳，和 GitHub 地址并列展示（声明里两个都给，任一个都能追溯来源）
URL_SHORT_GITEE = GITEE_URL.replace("https://", "").replace("http://", "")
URL_SHORT_SITE = SITE_URL.replace("https://", "").replace("http://", "")
ATTRIB_NOTICE = ("二次开发或商用必须保留作者署名，并在程序中标注原项目地址：%s"
                 % PROJECT_URL)
FORK_NOTICE = ("本程序基于 %s 修改（镜像：%s），非原作者发布。"
               % (PROJECT_URL, GITEE_URL))

# ---- 用户设置（保存位置等）存到 %APPDATA%\PDF隐私打码工具\settings.json ----
SETTINGS_DIR = os.path.join(
    os.environ.get("APPDATA") or os.path.expanduser("~"), "PDF隐私打码工具")
SETTINGS_PATH = os.path.join(SETTINGS_DIR, "settings.json")

# saveDir    : 默认保存目录（空 = 跟随原 PDF 所在目录，临时文件则为「下载」）
# rememberDir: 记住上一次选择的目录，下次作为默认值
# noAsk      : 不再每次都问，直接存到 saveDir
# lang       : 界面语言 zh / en
DEFAULT_SETTINGS = {
    "saveDir": "",
    "rememberDir": True,
    "noAsk": False,
    "lang": "zh",
    # 启动时自动查一次更新？关掉就是纯手动（设置里仍可随时点「检查更新」）
    "autoCheck": True,
    # 更新源："auto" 跟随环境（简中 → Gitee，其他 → GitHub，判断不出来 → Gitee）
    "updateSource": "auto",
    # 已经提示过的崩溃会话 id：同一个崩溃只提醒一次，刷新页面 / 重开程序都不再弹
    "crashSeen": "",
    # 长期关闭的敏感信息类别（只有勾了「记住这个选择」才会写进来）
    "catsOff": [],
    "catsRemember": False,
    # 姓名打码范围：False=只遮名字（保留姓氏），True=连姓氏一起遮
    "maskSurname": False,
    # 用户说过「这个版本先不更新」：记下被忽略的版本号，同一版本不再反复提示
    "updDismissed": "",
    # 全局「不打码关键词」：命中文案的条目在任何文档里都不打码（设置里可改）
    "whiteGlobal": [],
    # 设为「要问我」的类别：这些类别默认不勾选，等用户确认
    "askTypes": [],
    # 记忆下来的询问结果：{类型: "all"（总是打码）/ "skip"（总不打码）}
    "askChoices": {},
    # 首次运行的快捷方式询问是否已经问过（问过一次以后更新就不再问）
    "shortcutAsked": False,
    "desktopShortcut": True,
    # 统一替换：off=全部打码 / neutral=中性虚构值（甲某、某公司）/ placeholder=〔人01〕〔企01〕
    "replacePreset": "off",
    # 自定义替换映射：{原文: 替换值}，优先于预设
    "replaceMap": {},
    # 自定义映射的作用范围："doc"=仅当前文档 / "global"=以后所有文档
    "replaceScope": "doc",
}
UPDATE_SOURCES = ("auto", "gitee", "github")


def _L(zh, en):
    """后端要回给界面的提示，按当前语言选一条"""
    try:
        return en if _get_settings().get("lang") == "en" else zh
    except Exception:
        return zh


# 马赛克渲染倍率：4 倍 ≈ 288 DPI，放大后仍是清晰方块
MOSAIC_ZOOM = 4.0
# 马赛克块 ≈ 字高的这个比例：0.42（每字约 3×3 块）时人眼仍能拼出笔画走向，
# 0.75 后每个汉字只剩 1~2 块，字形结构不复存在。预览与导出共用这个值。
MASK_BLOCK_RATIO = 0.75

# ---------------------------------------------------------------------------
# 词表
# ---------------------------------------------------------------------------

SURNAME_1 = (
    "王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许韩冯邓曹彭曾肖田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤"
    "和常温康施文牛樊葛邢安齐易乔伍庞颜倪庄聂章鲁岳翟殷詹申欧耿关兰焦俞左柳甘祝包宁尚符舒阮柯纪梅童凌毕单季裴霍涂成苗谷盛曲翁冉骆蓝路游辛靳管柴蒙鲍华喻祁蒲房滕屈饶解牟艾尤阳时穆农司卓古吉缪简车项连芦麦褚娄窦戚岑景"
)
COMPOUND_SURNAME = [
    "欧阳", "司马", "上官", "诸葛", "东方", "皇甫", "尉迟", "公孙", "慕容", "长孙",
    "宇文", "司徒", "夏侯", "令狐", "独孤", "南宫", "西门", "百里", "钟离", "轩辕",
]

# 非姓名的常见词，避免「地址」「性别」等被当成人名
NAME_STOP = set("""
姓名 名字 性别 年龄 民族 籍贯 住址 地址 电话 手机 邮箱 邮箱 单位 部门 职务 职位 学历 本科 硕士 博士 专科
高中 初中 已婚 未婚 离异 丧偶 男 女 先生 女士 同志 客户 本人 本人 签字 签名 盖章 日期 备注 编号 序号
中国 北京 上海 天津 重庆 广东 江苏 浙江 山东 河南 河北 湖南 湖北 四川 福建 安徽 江西 陕西 山西 云南
贵州 广西 海南 辽宁 吉林 黑龙 内蒙 甘肃 青海 宁夏 新疆 西藏 香港 澳门 台湾 省市 区县 街道 社区 小区
开户 银行 支行 分行 公司 集团 有限 责任 股份 中心 学校 大学 学院 医院 机构 机关 事业 企业 工厂 商店
身份 证件 号码 联系 紧急 关系 父亲 母亲 配偶 子女 兄弟 姐妹 以上 以下 如下 签字 确认 承诺 本人 声明
合计 总计 小计 金额 人民币 元整 现金 转账 支付 票据 合同 协议 附件 页码 共页 第页 内容 项目 名称 型号
程序 办法 方式 期间 部门 单位 情况 标准 规范 要求 说明 系统 记录 数据 信息 文件 材料 流程 规定 制度 格式
办法 事项 工作 业务 服务 产品 技术 管理 安全 质量 效率 成本 费用 时间 地点 原因 结果 问题 方案 计划 报告
单元 楼栋 楼层 门牌 房间 车库 车位 栋号 室号 广场 大厦 花园 公寓 别墅 中心 广场
申请人 被保险人 投保人 受益人 委托人 受托人 代理人 监护人 经办人 审核人 核验人 收件人
签收人 寄件人 派件人 快递员 联系人 见证人 证明人 负责人 承租人 出租人 借款人 出借人
""".split())

# 公文 / 法律文书里的高频虚词与角色词，形状像「姓氏 + 名字」，实际不是姓名。
# 这批词以前只靠叙述扫描的上下文碰运气，实测会把「申请人陈述未缴纳」里的
# 「陈述」当成姓名遮掉、把「申请回避」的「回避」遮掉（回、时都是姓氏表里的字）。
# 精确整词匹配，不影响「陈述一」这类真姓名。
NAME_FALSE = set("""
陈述 回避 申请 请人 被申 申诉 请求 答复 抗辩 主张 事实 理由 证据 时候 当时 上述 下述
如下 其他 其中 本人 双方 各方 对方 我方 单位 公司 工作 责任 义务 权利 程序 期间 期限
内容 事项 经过 情况 问题 意见 建议 决定 裁定 裁决 调解 庭审 开庭 笔录 记录 签名 签字
盖章 日期 时间 身份 证件 号码 地址 电话 联系 材料 文件 说明 确认 同意 收到 提交 提供
办理 操作 核对 审核 审批 通知 告知 要求 规定 标准 流程 方法 方式 方面 地方 位置 地点
现在 目前 以前 以后 当天 现场 结果 原因 方案 计划 报告 数据 信息 成本 费用 金额 合计
时长 时辰
总计 备注 项目 名称 型号 合同 协议 附件 页码 当事 争议 仲裁 法院 本院 本案 该案 依法
依据 根据 按照 由于 因为 所以 但是 如果 或者 并且 以及 关于 对于 由此 因此 然后 接着
""".split())
# 1.4.10.5 追加：上表按「公文/笔录」语境收词，这里补「首字恰好是姓氏」的
# 高频普通词与角色词。测试用例见 dev/test_name_rules.py 的「虚词/角色词」段。
NAME_FALSE |= set("""
付款 付款人 付费 付清 付给 付诸 付印 付账 付息 付汇
申报 申辩 申述 申领 申明 申办 申报人 申辩人 申述人
向往 向来 向前 向上 向下 向东 向西 向南 向北 向左 向右 向导 向量
常委 常规 常用 常住 常务 常态 常数
于是 于今 于外 于内
任何 任务 任免 任职 任期 任选 任意 任课
史上 史前 史书 史学
何时 何必 何处 何人 何事 何地 何以 何其
万一 万分 万全 万能 万岁 万物
时代 时尚 时期 时段 时机 时任 时空 时效
""".split())
NAME_STOP |= NAME_FALSE

# 全局标签词表：用于截断「值」的边界
LABEL_WORDS = [
    "姓名", "名字", "曾用名", "性别", "年龄", "民族", "籍贯", "出生日期", "出生年月日", "出生年月",
    "生日", "出生地", "身份证号码", "身份证号", "身份证件号", "证件号码", "证件号", "证件类型",
    "手机号码", "手机号", "手机", "联系电话", "电话", "座机", "固话", "办公电话", "传真",
    "电子邮箱", "邮箱", "Email", "E-mail", "地址", "住址", "现住址", "家庭住址", "通讯地址",
    "联系地址", "单位地址", "邮寄地址", "收货地址", "户籍地址", "注册地址", "办公地址", "居住地址",
    "邮编", "邮政编码", "银行卡号", "卡号", "账号", "开户行", "开户银行", "开户名称", "户名",
    "工作单位", "单位", "职务", "职位", "部门", "岗位", "学历", "学位", "婚姻状况", "婚否",
    "紧急联系人", "联系人", "关系", "与本人关系", "备注", "签名", "签字", "日期", "填表日期",
    "入职日期", "合同编号", "编号", "序号", "金额", "大写", "小写",
    "收件人", "签收人", "核验人", "审核人", "经办人", "授权人", "委托人", "代理人", "证明人",
    "见证人", "收款人", "付款人", "开户名", "配偶", "父亲", "母亲", "子女", "家属",
]
LABEL_ALT = "|".join(sorted((re.escape(w) for w in LABEL_WORDS), key=len, reverse=True))
RE_ANY_LABEL = re.compile("(?:%s)" % LABEL_ALT, re.I)

# 日期
DATE_BODY = r"[0-9]{4}\s*[年\-/\.]\s*[0-9]{1,2}\s*[月\-/\.]\s*[0-9]{1,2}\s*日?"
RE_ANY_DATE = re.compile(DATE_BODY)
# 出生语境的宽松版：扫描件常把年份认少一位（1983 → 193），严格 4 位会让整条
# 出生日期漏打——而出生日期是身份证号之外最好用的重识别线索，宁宽勿漏。
# 只在「出生/生日/…日生」这种明确语境里用，普通文书日期仍走 DATE_BODY。
DATE_BODY_LOOSE = (r"(?:[0-9]{1,2}\s*[/\-]\s*[0-9]{1,2}\s*[/\-]\s*[0-9]{4}"
                    r"|[0-9]{2,4}\s*[年\-/\.]\s*[0-9]{1,2}\s*[月\-/\.]\s*[0-9]{1,2}\s*日?)")
RE_BIRTH_LABEL = re.compile(
    # 「出生日期」里的「日」在扫描件里常被认成「口/目」，标签整条就匹配不上了
    # （实测「出生日期：1994年3月8日」被读成「出生口期:1994年3月8」，生日整条漏掉）
    r"(?:出生[日口目〇囗]?\s*期|出生年月日|出生年月|出生地|生\s*日|出\s*生|生于|DOB|Date\s*of\s*Birth)\s*"
    r"(?:是|为|于)?\s*[:：,，、]?\s*"
    r"(%s|[0-9]{8})" % DATE_BODY_LOOSE,
    re.I,
)
# 明确属于「出生」语境的关键词（仅用于判断日期是否打码）
BIRTH_CTX = re.compile(r"(出生|生日|生于|诞辰|DOB|birth)", re.I)

RE_MOBILE = re.compile(r"(?<![0-9])1[3-9][0-9]{9}(?![0-9])")
RE_MOBILE_SEP = re.compile(r"(?<![0-9])1[3-9][0-9][\s\-][0-9]{4}[\s\-][0-9]{4}(?![0-9])")
RE_TEL = re.compile(r"(?<![0-9\-])\(?0[0-9]{2,3}\)?[\-\s]?[0-9]{3,4}[\-\s]?[0-9]{4}(?:[\-\s]?[转][0-9]{1,6})?(?![0-9])")
RE_TEL_LABEL = re.compile(r"(?:座机|固话|办公电话|联系电话|电话|传真|Tel|TEL)\s*[:：]?\s*([0-9][0-9\-\s\(\)]{6,20})")
# 扫描件里域名可能被认丢一个点（example.cn → example.n），此时 TLD 校验会整条丢掉；
# 有「邮箱」标签就按整段打，别让一个点的识别误差决定隐私去留。
RE_EMAIL_LABEL = re.compile(
    r"(?:电子邮箱|邮箱地址|邮箱|E-?mail|邮\s*件)\s*(?:是|为)?\s*[:：]?\s*"
    r"([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+)"
)
# 号码前的标签：OCR 把末位读丢时，靠它兜底（见 _scan_line 第 3.1 步）
RE_MOBILE_LABEL = re.compile(
    r"(?:手机号码|手机号|手机|移动电话|联系方式|联系电话|联系号码)\s*(?:是|为)?\s*[:：]?\s*"
    r"([0-9][0-9\-\s]{7,17}[0-9])"
)
EMAIL_TLD_OK = set("""
com cn net org edu gov mil int info biz name pro mobi asia aero coop museum travel
xyz top vip shop site online tech store cloud link work wang email group club live
fun icu art design space website host press ltd inc
""".split())
RE_EMAIL = re.compile(
    r"(?<![A-Za-z0-9._%+\-])(?![.\-])[A-Za-z0-9._%+\-]{1,64}@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9\-]{0,61}[A-Za-z0-9])?\.)+"
    r"(?:" + "|".join(sorted(EMAIL_TLD_OK, key=len, reverse=True)) + r"|[A-Za-z]{2})"
    r"(?![A-Za-z0-9\-])", re.I)

# 门诊号 / 就诊号 / 挂号号 / 病案号：医院单据上唯一标识一次就诊，
# 配合姓名、科室、日期足以定位到具体某个人。
# 各医院编码规则完全不同（示例形态 2612100011 只是其中一种），
# 因此不写死位数：关键词之后取 3~20 位数字，允许短横/空格分隔，
# 冒号可有可无——扫描件最常丢的就是那个冒号。
RE_OUTPATIENT_LABEL = re.compile(
    r"(?:门诊号|门诊号码|门诊编号|门诊序号|就诊号|就诊号码|就诊编号|"
    r"挂号号|挂号号码|挂号编号)\s*(?:是|为)?\s*[:：]?\s*"
    r"(?<![0-9])([0-9][0-9\-\s]{1,18}[0-9]|[0-9]{3,20})(?![0-9])"
)
# 住院号 / 病案号 / 病历号：与门诊号一样是「一个人在医院里的唯一编号」，
# 但归到单独一类，结果清单里不会把住院号说成门诊号。
RE_INPATIENT_LABEL = re.compile(
    r"(?:住院号|住院号码|住院编号|病案号|病历号|病历编号)\s*(?:是|为)?\s*[:：]?\s*"
    r"(?<![0-9])([0-9][0-9\-\s]{1,18}[0-9]|[0-9]{3,20})(?![0-9])"
)
# 床号：住院单、护理记录、检验申请单上都带着。位数很短（常见 1~4 位，
# 也有「12-3」「A12」这类带区/带字母的写法），只认紧跟在「床号/床位号」
# 后面的那一段，避免把正文里的普通数字一起糊掉。
RE_BED_LABEL = re.compile(
    r"(?:床\s*号|床位号|病床号)\s*(?:是|为)?\s*[:：]?\s*"
    r"(?<![0-9A-Za-z])((?:[A-Za-z]{1,2})?[0-9]{1,6}(?:[\-－][0-9]{1,4})?)(?![0-9A-Za-z])"
)
# 邮箱骨架修复：小字号、表格线、JPEG 压缩下，`@` 常被判成 `o`/`0`、`l` 被判成 `1`，
# 整条邮箱于是不再含 `@`，上面两条规则一条都不命中，邮箱原样留在页面上（实测 2/2 全漏）。
# 只在「邮箱」标签后面、且该段确实没有 `@` 时，才按「本地部分 + 域名 + 顶级域」骨架
# 重切一次。顶级域走白名单或两字母国家码，避免把 photo.jpg 这类普通文件名当邮箱。
EMAIL_SEP_CHARS = "@oO0◎"


def _split_email_skeleton(tok):
    """把「@ 被认成 o/0」的邮箱骨架切回 (本地部分, 域名)。不像邮箱就返回 None。"""
    for i, ch in enumerate(tok):
        if ch not in EMAIL_SEP_CHARS:
            continue
        local, host = tok[:i], tok[i + 1:]
        if len(local) < 2 or len(host) < 4:
            continue
        if not re.fullmatch(r"[A-Za-z0-9._%+\-]+", local):
            continue
        if not re.search(r"[A-Za-z]", local):
            continue
        if not re.fullmatch(r"[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)+", host):
            continue
        tld = host.rsplit(".", 1)[1].lower()
        if tld not in EMAIL_TLD_OK and not (len(tld) == 2 and tld.isalpha()):
            continue
        return local, host
    return None


# 宽松标签：不像 RE_EMAIL_LABEL 那样要求值里必须带 `@`，交给 _split_email_skeleton 判
RE_EMAIL_LABEL_LOOSE = re.compile(
    r"(?:电子邮箱|邮箱地址|邮箱|E-?mail|邮\s*件)\s*(?:是|为)?\s*[:：]?\s*"
    r"([A-Za-z0-9._%+\-]{2,64})"
)
RE_ID18 = re.compile(r"(?<![0-9A-Za-z])[0-9]{17}[0-9Xx](?![0-9A-Za-z])")
RE_ID15 = re.compile(r"(?<![0-9A-Za-z])[0-9]{15}(?![0-9A-Za-z])")
RE_BANK = re.compile(r"(?<![0-9])[0-9]{16,19}(?![0-9])")
# 卡面印法：4 位一组、空格或短横分隔。真实卡片和银行回单几乎都是这种写法，
# 直接按 16~19 位连续数字找会整串漏掉。
RE_BANK_GROUPED = re.compile(
    r"(?<![0-9])[0-9]{4}(?:[ \-][0-9]{4}){2,3}(?:[ \-][0-9]{1,4})?(?![0-9])"
)

# 校验位/校验和不过时的兜底：字段名明确就照打（应对 OCR 错一位）
# 长度放宽到 15~22 位：真实材料里出现过 18 位以外的写法（生成式文档、把户号
# 拼在后面的扫描件），旧规则只认 17+1 或 15 位，遇到 19~20 位的整串会**一位
# 都不匹配**（前后边界断言卡死），等于整条身份证号原样留在页面上。
RE_ID_LABEL_FB = re.compile(
    r"(?:身份证|公民身份号码|身份证号码|证件号|证件号码|证号|ID\s*No)\s*[:：]?\s*"
    r"([0-9][0-9 \t]{13,30}[0-9Xx])"
)
RE_BANK_LABEL_FB = re.compile(
    r"(?:银行卡号|银行卡|储蓄卡|信用卡|卡\s*号|账\s*号|账号|账户号)\s*[:：]?\s*"
    r"([0-9][0-9 \-]{14,24})"
)
# 车牌：省份简称 + 发牌机关字母 + 序号（普通 5 位 / 新能源 6 位）。
# 扫描件里常带间隔点「冀C·7D362」，也有写成「冀C 7D362」的。
RE_PLATE = re.compile(
    r"(?:[京津沪渝冀豫云辽黑湘皖鲁新苏浙赣鄂桂甘晋蒙陕吉闽贵粤青藏川宁琼]"
    r"[A-Z][·•\. \-]?[A-Z0-9]{5,6})(?![A-Z0-9])"
)
# 跨行断号：扫描件里 19 位卡号被折成两行（「…62170038 / 12045691285…」），
# 每段都不到 16 位，单行永远匹配不上。用「本行顶到行尾 + 下行以数字开头」
# 把两段接起来再校验。
_NUM_RUN = re.compile(r"[0-9][0-9 ]{4,}[0-9]")
RE_PLATE_CTX = re.compile(r"(?:车辆|机动车|行驶证|行车本|车主|名下)")
_BANK_CONTEXT = re.compile(r"(?:账户|账号|帐号|卡号|银行卡|储蓄|信用|尾号|余额|转账|汇款|转入|冻结|银行)")
_PHONE_CONTEXT = re.compile(r"(?:手机|电话|联系方式|绑定|号码|来电)")

_NAME_CUT = ("工号", "手机", "电话", "身份", "性别", "年龄", "邮箱", "地址", "联系",
             "关系", "职务", "部门", "签字", "日期", "单位", "公司", "学号", "班级")

# 以这些字收尾的一定不是姓名：都是虚词、动词、方位词。
# 例：「陈志远与」「马春梅上」「陈述」——名字本身没错，是尾巴多咬了一个字。
_NAME_TAIL_STOP = set("与和及向到在系为是已未将应称说表示签的上买卖按依等以均也就还不述了着过把被让给从对")

RE_NAME_LABEL = re.compile(
    r"(?:姓\s*名|名\s*字|申请人|联系人|客户姓名|被保险人|投保人|持卡人|户\s*名|开户名|收件人|签收人|"
    r"员工姓名|本人姓名|签字人|经办人|授权人|委托人|代理人|核验人|审核人|证明人|见证人|收款人|"
    r"配偶|父亲|母亲|寄件人|派件人|派件员|快递员|投递员|接收人|材料接收人|受益人|监护人|接送人|"
    r"学生姓名|学员姓名|家属|紧急联系人|证人|仲裁员|审判员|书记员|记录员|记录人|法定代表人|"
    r"委托代理人|法定代理人|旁听人|翻译人|出席人)\s*[:：,，、]?\s*"
    r"([\u4e00-\u9fa5·]{2,8})"
)
# 「张伟先生」「李静女士」：称谓本身不属于姓名。
# 首字排除「生/士/先/女/与/和/及/跟」——否则「张伟先生与李静女士」里
# 第二次匹配会从「生」开始，把「生与李静」整段当成姓名。
RE_NAME_HONOR = re.compile(
    r"(?!生|士|先|女|与|和|及|跟)([\u4e00-\u9fa5·]{2,4})(?=先生|女士|同学|老师|经理|总监)")
# 结构锚点：标签被 OCR 认烂时，用右侧固定结构反推姓名位置（配合 _name_left_of）
# 「，男，1983年」「，女，90年」——简历/仲裁/报案笔录里最稳的三连
RE_ANCHOR_GENDER = re.compile(r"[，,、]\s*[男女]\s*[，,、]\s*[0-9]{2,4}\s*[年\-/\.]")
# 「，公民身份证号码：」——姓名后面紧跟证件号是表单类文书的固定句式
RE_ANCHOR_ID = re.compile(r"[，,、]\s*(?:公民)?身份[证正]证?(?:号码|号|件号码|件号)?")
# 「…员：陈志远」这种行尾「角色残片 + 冒号 + 姓名」：OCR 常把长标签吃成
# 单个「员」字，完整标签正则（请人|裁 员|证 人…）就匹配不上了
RE_NAME_TAIL_COLON = re.compile(r"[:：]\s*([\u4e00-\u9fa5·]{2,4})\s*$")
# 扫描件装订边会把行首标签切掉一两个字：「申请人：」只剩「请人：」，
# 「仲裁员：」只剩「裁 员：」，「记录员：」只剩「记录 员：」。
# 残缺标签后面跟的往往正是要打码的真名，不放行就整条漏掉。
# 只认「行首/空白/标点 + 残缺词 + 冒号」这种强形状，正文里的
# 「请人吃饭」「裁员方案」没有冒号，不会被波及。
RE_NAME_LABEL_CUT = re.compile(
    r"(?:^|[\s，,。；;、])"
    r"(?:请\s*人|裁\s*员|记\s*录\s*员|证\s*人|审\s*判员|书\s*记员|申请\s*人|被申请\s*人)"
    r"\s*[:：]\s*([\u4e00-\u9fa5·]{2,8})"
)
# 扫描件会把长标签的尾巴重复一次（「被保险人:险人:某姓名」）。识别这种
# 「标签残余 + 冒号 + 真值」的形状，第一组是疑似标签尾巴，第二组才是值。
_RE_LABEL_ECHO = re.compile(r"([\u4e00-\u9fa5·]{2,4})\s*[:：]\s*([\u4e00-\u9fa5·]{2,8})")
# 法律文书 / 合同里的「角色 + 姓名」：原告：陈志远、被告王建国、甲方（签字）：赵国安、
# 审判员 张凤岐、执行员李振华……
# 这类文书通常**不写「姓名：」**，只用角色指代当事人，靠上面那套标签一个都抓不到。
# 这里允许「（甲方）」这类括注插在中间，冒号可有可无——但姓名最后仍要过
# _looks_name（姓氏表 + 停用词），所以「甲方应于」「原告向本院」不会被误判。
RE_NAME_ROLE = re.compile(
    r"(?:原告|被告|第三人|上诉人|被上诉人|申请执行人|被执行人|申请人|被申请人|"
    r"借款人|出借人|担保人|保证人|出租人|承租人|出租方|承租方|出售方|购买方|"
    r"委托方|受托方|出卖人|买受人|收货人|发货人|"
    r"投保人|被保险人|受益人|监护人|委托人|受托人|代理人|见证人|经办人|"
    r"举报人|被举报人|投诉人|被投诉人|报案人|报警人|控告人|举报者|举报人员|"
    r"受害人|被害人|申诉人|信访人|来访人|当事人|相对人|行政相对人|"
    r"甲方|乙方|丙方|丁方|审判员|执行员|书记员|法官|仲裁员|检察员|公证员|"
    # 「承办律师：周雅琴」「主办律师 李振华」——律师函、委托书、合同落款都是这种写法，
    # 只有「律师」二字、前面带承办/主办/委托/代理的也一并认。
    r"承办律师|主办律师|委托律师|代理律师|律师|鉴定人|检验人|勘验人|记录人|记录员|翻译人|"
    r"证人|旁听人|出席人|法定代表人|法定代理人|委托代理人|"
    r"工作人员|负责人|承办人|主办人|协办人|人员|受让人|转让人|受让方|转让方|出让方)\s*"
    r"(?:[（(][^）)]{0,12}[）)])?\s*[:：,，、]?\s*(?:为|是)?\s*"
    # 右边界：标点、空白、行尾，或者常见虚词/动词。光标点会漏掉正文里
    # 「原告陈志远与被告王建国买卖合同纠纷」这种写法——名字后面直接跟
    # 「与/买/到/向」，光看标点一个都抓不到。虚词表只影响「名字后面紧接
    # 什么」，名字本身仍要过姓氏表，所以「向本院提」这类不会被当成姓名。
    r"([\u4e00-\u9fa5·]{2,4}?)"
    r"(?=[，,。、；;：:）)】\s]|$|（|\(|与|和|及|向|到|在|系|为|是|已|未|将|应|于|"
    r"称|说|表示|签|的|上|买|卖|按|依|等|以|均|也|就|还|不|至|负|各|二|三|四|五|六|七|八|九|十)"
)
# 「被告某某为某公司法定代表人」：角色词 + 两字姓名 + 为/系/担任，
# 即便姓名恰好撞了普通词也按姓名处理——「X为/系+机构职务」是强人物槽位，
# 普通动词/名词进不来（「被告陈述未」后面不是为/系）。
RE_NAME_ROLE_AS = re.compile(
    r"(?:原告|被告|第三人|上诉人|被上诉人|申请人|被申请人|承租人|借款人|担保人|"
    r"法定代表人|负责人|当事人)\s*([\u4e00-\u9fa5]{2,3})\s*(?=为|系|担任)"
)
# 个体工商户字号常写成「姓名+行业词」：王强石材经营部、李静建材。
# 只在后接行业词时认，字号仍要过姓名判定；纯行业词（「宏达建材」）不会命中。
RE_NAME_BIZ = re.compile(
    r"(?:^|(?<=[\s，,。、；;：:（()与和跟及由给向对为把的]))"
    r"([\u4e00-\u9fa5]{2,3})"
    r"(?=(?:建材|石材|五金|餐饮|商贸|超市|商行|经营部|门市|批发部|加工厂|工作室|诊所))"
)

# 「指派本所 某姓名 律师」「本所某姓名律师」——名字写在角色词**前面**，
# 上面那套「角色词 + 姓名」的正则天生抓不到，律所公文里这种句式很常见。
# 姓名仍要过姓氏表，所以「本所全体律师」「本所代理律师」不会被误判成人名。
RE_NAME_BEFORE_LAWYER = re.compile(
    r"(?:指派|委派|指定)?\s*(?:本所|我所|所内|律所|本事务所)\s*(?:的)?\s*"
    r"(?!全体|全部|所有|代理|委托|其他|每位|各位|相关|本所|我所|该所|以上|下列)"
    r"([\u4e00-\u9fa5·]{2,4})\s*(?=\s*律师)"
)
# 落款那种裸写法：「王振华 律师」前面没有「本所」，上行写的是「XX 律师事务所」。
# 实测复核包的律师函第 2 页就是这一种，且 OCR 把「王」认成「年」——旧规则要求
# 「本所」前缀，整条姓名一个都没命中，页尾签名区最后靠旁边的证号/电话框顺带盖住
# （复核包 R-12.1-03）。这里只认「2~3 字 + 紧跟律师」，且仍要过姓名判定。
RE_NAME_LAWYER_BARE = re.compile(
    r"(?:^|(?<=[，,。、；;：:（()\s的是和与由对及所]))([\u4e00-\u9fa5]{2,3})\s*(?=律师)"
)
# 「本人某某，」「我叫某某。」这类无标签自指姓名
RE_NAME_SELF = re.compile(
    r"(?:本人|我\s*叫|申请人|甲方|乙方|丙方|借款人|出借人|出租人|承租人)\s*([\u4e00-\u9fa5·]{2,4})"
    r"(?=[，,。、；;：:\s（）()]|$)"
)
RE_NAME_SIGN = re.compile(r"(?:签名|签字|盖章)\s*[:：]?\s*([\u4e00-\u9fa5·]{2,4})")
# 无标签、无表头、无称谓的人名：姓名 + 后接人做的事（言说/动作/时间状语）。
# 刻意只认「后接动词或时间词」，不认标点，避免把「徐家汇。」「王府井，」当地名吃掉。
RE_NAME_BARE = re.compile(
    r"(?:^|(?<=[，,。、；;：:（()！？\s的是了和与跟由对把被让给从]))([\u4e00-\u9fa5]{2,3})"
    r"(?=今天|今年|昨天|明年|说|表示|称|告诉|提到|认为|觉得|问|答|"
    r"拎|带|拿|提|走|来|去|打|找|笑|坐|站|给|让|向|把|被|在|"
    r"整理|核对|负责|提交|填写|签字|确认|主持|汇报|参加|出示|介绍|审核|审批|"
    r"办理|操作|到场|陪同|记录|统计|经手|承办|接收|递交|"
    r"已经|正在|刚|也|还|就|又|都)"
)

# 出生词在日期「之后」的写法：1992年7月18日出生 / 本人生于… / 1992年07月18日生
# 年份用宽松版：扫描件把 1983 认成 193 时，严格 4 位会让整条出生日期漏掉
RE_BIRTH_SUFFIX = re.compile(
    r"(%s)\s*(?:出\s*生|诞\s*辰|生(?!\s*效|产|育|成|还|活))" % DATE_BODY_LOOSE
)

# 人名枚举：「张三、李四、王五三个人」「张三和王五」
RE_NAME_LIST = re.compile(
    r"(?<![\u4e00-\u9fa5、])([\u4e00-\u9fa5]{2,3}(?:、[\u4e00-\u9fa5]{2,3}){1,8})"
)
RE_NAME_CONJ = re.compile(
    r"([\u4e00-\u9fa5]{2,3})(?:和|与|跟)([\u4e00-\u9fa5]{2,3})"
)
# 「同行的某某」「随行的某某」「另一位某某」这类带引入语的人名
RE_NAME_CTX = re.compile(
    r"(?:同行|随行|同组|同事|另一位|另外一位|名叫|名为|叫做|分别是|包括|带着|由)\s*的?\s*"
    r"([\u4e00-\u9fa5·]{2,3})"
)

# ---------------------------------------------------------------------------
# 名字常用字表：纯叙述文本里没有「姓名：」这种标签，也没法靠后面的词穷举，
# 就把「姓氏之后的字必须是人名常用字」当成主要判据。
# 刻意剔除了「于/在/的/和/中/国/家/庄/村/山/河/海/城/市/路/街…」这类
# 既是人名用字、又极容易构成地名词尾的字，宁可漏掉个别人名，不误伤正文。
# ---------------------------------------------------------------------------
GIVEN_CHARS = set("""
伟 强 磊 军 勇 杰 涛 明 超 刚 峰 辉 鹏 宇 浩 鑫 斌 波 健 凯 亮 龙 飞 俊 帅 帆 豪 阳 旭
恒 毅 楠 睿 泽 洋 川 康 宁 安 邦 才 昌 畅 朝 辰 晨 成 诚 承 冲 崇 楚 传 春 聪 达 岱 道 德
登 迪 典 鼎 冬 栋 敦 铎 发 凡 芳 菲 斐 丰 锋 逢 凤 福 甫 富 钢 戈 庚 耿 功 冠 光 广 贵 桂
国 晗 涵 寒 翰 航 昊 皓 禾 赫 衡 宏 洪 鸿 厚 桦 怀 欢 焕 晖 徽 惠 慧 吉 纪 佳 嘉 坚 建 洁
捷 金 津 锦 晋 京 晶 敬 静 炯 巨 炬 涓 君 骏 坤 昆 来 岚 朗 雷 蕾 莉 立 丽 利 力 良 琳 玲
凌 铃 灵 璐 露 律 仑 曼 茂 梅 美 萌 蒙 孟 米 苗 妙 民 敏 铭 慕 牧 娜 男 妮 培 佩 平 萍 珀 璞
奇 琪 棋 齐 启 千 茜 倩 乔 巧 钦 勤 青 清 卿 庆 琼 秋 泉 群 然 冉 仁 荣 容 蓉 锐 瑞 若 森 沙
珊 善 尚 绍 申 深 升 胜 晟 诗 石 仕 守 帅 双 顺 硕 思 斯 松 颂 素 穗 泰 桃 陶 天
铁 婷 庭 挺 彤 薇 为 纬 卫 文 雯 稳 希 熙 曦 喜 仙 贤 显 献 祥 翔 肖 笑 心 新 欣 信 星 幸 雄
修 秀 旭 轩 宣 煊 雪 勋 迅 雅 亚 延 研 艳 燕 扬 尧 耀 业 叶 烨 伊 依 仪 怡 宜 义 艺 忆 逸 银
引 英 瑛 颖 影 映 咏 优 悠 友 幼 娱 羽 雨 玉 育 钰 元 源 远 苑 月 玥 岳 悦 越 云 芸 允 运 韵
载 赞 增 展 章 昭 钊 哲 振 镇 正 政 芝 知 志 智 忠 钟 洲 舟 竹 柱 祝 壮 卓 子 紫 宗 祖 佐 愉
恺 锐 祁 楚 楷 楷 曦 瀚 淼 焱 垚 犇 骞 麒 麟 泓 沛 沐 洛 淇 添 湘 湛 灏 炎 煜 炜 炫 煜 珺 琦
瑜 瑾 璟 璇 瑶 玺 玟 玥 珩 睿 祺 禧 筱 笃 箫 缤 绮 维 绵 翔 翀 翼 耘 肜 舒 航 芊 芮 芯 芷 芸
苑 若 茉 茗 荔 莞 菡 萌 萱 葵 蓉 蕊 蕾 藜 虹 蝶 诗 语 诺 谨 谷 丰 豫 贝 贺 超 跃 轶 辰 迎
邦 郁 钰 铮 锋 锡 锦 长 阔 阳 雁 青 靓 韬 顺 颖 风 香 驰 骏 高 鸿 鹏 鹤 黎 默 龄 龙
晓 兰 晴 红 翠 娟 英 华 国 民 志 凤 娥 菊 荷 莲 柳 柏 鹤 鸿 雁 玲 珑 琴 书 墨 韵 律 声 歌
珍 海 江 林
舞 姿 妍 姝 媛 婉 娴 淑 慈 恩 情 意 忠 孝 仁 义 礼 智 信 温 良 恭 俭 谦 逊 敬 慎 勤 朴 诚 实
真 善 妙 优 秀 卓 越 灿 烂 辉 煌 昌 盛 兴 旺 富 贵 寿 喜 庆 吉 祥 瑞 康 泰 稳 久 伟 雄 壮 猛
毅 坚 韧 奋 努 拼 搏 进 取 开 拓 创 新 发 展 腾 翔 跃 奔 驰 骋 航 攀 登 岩 溪 涧 潭 泊 波 涛
潮 汐 霜 雾 霞 霓 雷 电 夏 秋 冬 竹 槐 榕 樟 杉 桐 樱 杏 桃 梨 菱 藕 稻 麦 芽 果 藤 草 苔 笋
珠 银 铜 铁 钢 宝 晶 陶 瓷 绸 缎 绣 纱 丝 绳 结 织 染 绘 雕 塑 铸 锻 磨 镀 涂 装 饰 筑 东
""".split())

# 姓名后面紧跟的字——一句话里人名的下一字，几乎总落在这些「谓语/介词/副词」上
RIGHT_PRED = set("""
于 在 到 向 把 被 让 给 从 和 与 跟 对 为 将 已 才 便 却 就 也 还 都 又 再 先 后 曾 正 刚 仍
未 会 要 想 可 能 需 应 该 不 没 得 是 的 有 去 来 回 进 出 上 下 起 过 打 找 叫 问 答 说 讲
称 谈 提 拿 带 拎 抬 搬 送 接 收 交 发 填 写 签 盖 按 领 取 放 挂 开 关 推 拉 站 坐 走 跑 赶
陪 帮 替 代 介 通 告 联 排 组 负 主 参 办 处 核 审 复 确 同 拒 表 认 觉 反 汇 记 统 整 准 完
递 示 阅 看 查 登 预 等 离 返 前 请 入 调 转 派 落 执 馈 沟 协 配 承 经 受 立 申 顺 另 当 今
昨 明 次 每 此 遂 即 则 惟 愿 肯 敢 愿 会 亦 皆 均 尚 且 或 若 如 由 自 至 往 朝 沿 随 依 靠
牵 率 担 监 督 促 迎 待 候 托 委 命 令 邀 约 拜 访 探 寻 求 供 属 归 涉 抵 达 赴 承 蒙
借 作 列 损 至 负 二 三 四 五 六 七 八 九 十
""".split())

# 人名左侧允许出现的「软边界」：单个字
LEFT_SOFT_CHARS = set("由让给和与跟向对请派邀叫找是的了在都也还就又再才便却已将被从同陪带替帮交送到见知说问据经系为把及")
# 人名左侧允许出现的「软边界」：词
LEFT_SOFT_WORDS = (
    "安排", "委托", "交给", "联系", "通知", "见到", "认识", "包括", "其中", "还有", "后来",
    "随后", "目前", "现在", "另外", "同时", "以及", "分别", "比如", "例如", "一位", "两位",
    "三名", "这名", "那位", "名叫", "叫做", "名为", "夫妻", "同事", "同行", "随行", "朋友",
    "客户", "对方", "双方", "介绍", "推荐", "指派", "派遣", "透过", "关于", "对于", "至于",
    # 真实公文/报告里高频的「动作 + 人」组合
    "代表", "发现", "确认", "任命", "聘请", "邀请", "拜托", "致电", "告知", "转告", "请示",
    "汇报", "呈报", "呈送", "抄送", "送达", "送交", "转交", "交付", "经办", "承办", "主办",
    "协办", "负责", "监督", "检查", "审查", "审批", "核准", "批准", "同意", "支持", "帮助",
    "协助", "配合", "陪同", "跟随", "带领", "转给", "移交", "接手", "跟踪", "跟进", "落实",
    "指派给", "授权", "委派", "代管", "接替", "顶替", "代理", "合作", "对接", "洽商", "沟通",
)

# 「看起来像人名、其实是普通词」的黑名单。词的第二个字往往正好是名字常用字，
# 只靠字表挡不住（白天/高尚/文明/简单/成功…），必须点名排除。
COMMON_WORD_STOP = set("""
高尚 高明 高贵 高级 高效 高原 高温 高压 高手 高大 高深 高强 高层 高档
白天 白色 白菜 白酒 白发 白银 白纸 白杨 白桦 白水
文明 文字 文件 文章 文化 文学 文艺 文雅 文书
安全 安排 安静 安心 安慰 安装 安然 安详
方法 方面 方向 方式 方案 方便 方圆 方才
马上 马虎 马路 马匹 马车
牛奶 牛肉 牛年
江面 江水 江河 江边
林木 林区 林场 林带
石头 石桥 石阶 石壁 石油
黄金 黄河 黄色 黄土 黄昏 黄沙
李子 梨子 桃子 杏子 橘子 柚子 柿子 栗子 瓜子 筷子 杯子 盘子 瓶子 盖子 架子 柜子 椅子
桌子 凳子 箱子 袋子 瓶子 绳子 轮子 珠子 镜子
孙子 孙女 妻子 儿子 女子 男子 孩子
柱子 竹子 叶子 树枝 树根 树干
王子 王国 王室 王府 王宫 王朝 王牌 王后 王冠
包子 毛巾 毛病 毛线 毛衣
田里 田间 田地 田野 田园 田埂
谷子 谷物 谷底
夏天 夏日 夏季
雷达 雷同 雷雨
孔子 孔雀
祝福
关心 关于 关注 关系 关键 关闭 关联 关照
纪律 纪念 纪录 纪要
梅雨 梅花 梅子
凌晨
成功 成本 成分 成员 成品
蓝天 蓝色 蓝图
管道 管理 管辖
蒙古
华丽 华夏 华人 华侨 华语
房子 房间 房屋
阳光 阳台 阳面
农业 农村 农户 农历
卓越
古代 古典 古老 古人
吉祥
简单 简称 简洁 简历 简易
麦子
群众 群体
任何 任务 任何
何时 何况 何必 时段 时区 时间 时长 时辰 时刻 时效 时机 时分 时差

许多 许可 许久
陆续 陆续
路程 路线
费用 费力 费心
重要 重复 重来
金属 金秋 金鱼
玉石 玉米 玉兰
石榴 石柱
花园 花木
苹果 苗圃 苗木
幸福 幸运 幸好
胜利 胜任
江湖 江山
沙漠 沙子
田地
王牌
石油
礼服 礼貌
贵重 贵宾 贵阳
丰收 丰富
冬季 冬装
秋季 春风 春秋
夏季
常规 常识 常见 常年
温暖 温度 温柔
康复 康乐
齐全 齐心
容易
孔子
毛遂
享受 享用
纪律
商量 商品 商务
商业 商标
周年 周末 周期 周围 周边
周末
账户 账目
订阅 郑重 郑州
谷草 谷丙 谷氨 白细 白蛋 总蛋 前白 球蛋 单核 红细 血红 高密 低密 极低
总胆 间胆 直胆 尿胆 胆固 甘油 葡萄 甲胎 癌胚 促甲 游离 孕酮 睾酮 皮质
胰岛 尿素 肌酐 尿酸 中性 淋巴 嗜酸 嗜碱 凝血 纤维 平板 培养 药敏 标本
""".split())

# 表格表头里的「姓名类」列名：出现在表头上时，该列下方所有短中文名都按姓名处理
NAME_COL_HEADERS = [
    "姓名", "名字", "人员", "人员姓名", "客户", "客户姓名", "员工", "员工姓名", "职工",
    "当事人", "持有人", "户名", "开户名", "联系人", "申请人", "被保险人", "投保人",
    "持卡人", "收件人", "签收人", "患者", "病人", "学生", "成员", "参会人", "经办人",
    "核验人", "审核人", "证明人", "见证人", "收款人", "付款人", "原告", "被告", "签字人",
]

RE_GENDER = re.compile(r"(?:性\s*别|性\s*别)\s*[:：]?\s*([男女])")
RE_GENDER_2 = re.compile(r"^\s*([男女])\s*$")
# 不带「性别」字样的写法：夹在两个逗号之间，后面紧跟年龄或出生年份。
# 「…出生，女，今年30岁」「李四，男，1990年…」都是简历/通报里的常见句式。
RE_GENDER_BARE_1 = re.compile(r"[，,]\s*([男女])\s*[，,]\s*(?:今年)?\s*[0-9]{1,3}\s*(?:岁|周岁)")
RE_GENDER_BARE_2 = re.compile(r"[，,]\s*([男女])\s*[，,]\s*[0-9]{4}\s*[年\-/\.]")
RE_GENDER_BARE_3 = re.compile(r"(?:出生|生\s*于|诞\s*辰)[^。；;，,]{0,30}[，,]\s*([男女])\s*[，,]")
RE_AGE = re.compile(r"(?:年\s*龄)\s*[:：]?\s*([0-9]{1,3})\s*(?:岁|周岁)?")
RE_AGE_2 = re.compile(r"(?<![0-9])([0-9]{1,3})\s*周岁(?![0-9])")
RE_AGE_3 = re.compile(r"(?<![0-9])([0-9]{1,3})\s*岁(?![数])")

RE_ADDR_LABEL = re.compile(
    r"(?:家庭住址|现住址|通讯地址|联系地址|单位地址|邮寄地址|收货地址|户籍地址|注册地址|办公地址|"
    r"居住地址|住\s*址|地\s*址|居住地)\s*[:：]?\s*([^\s]{4,80})"
)
# 邮编：只认字段名后面的 6 位数字。单独一个 6 位数字可能是金额、编号、
# 日期片段，不能满页乱打；有「邮编/邮政编码」标签才动手。
RE_POSTCODE_LABEL = re.compile(
    r"(?:邮政编码|邮\s*政?\s*编\s*码?|邮\s*编)\s*[:：]?\s*([0-9]{6})(?![0-9])"
)
# 地址里的「街道段」有两种写法：
#   · 城市道路：「某道路」「某大街」+ 门牌；
#   · 乡村地址：「某乡村住址」——乡镇村组后面直接跟门牌，没有「路」。
# 只认路名时，合同里「甲方将坐落于示例省示例市云冈区某乡村住址的房屋
# 出租给乙方」这种整句地址一位都匹配不上，正文里的住址就原样留在页面上。
_ADDR_STREET = (
    r"(?:[\u4e00-\u9fa5A-Za-z0-9]{1,20}(?:路|街|道|巷|胡同|大道|大街)"
    r"[\u4e00-\u9fa5A-Za-z0-9]{0,12}"
    r"|[\u4e00-\u9fa5]{1,10}(?:乡|镇|村|屯|组|嘎查|苏木)[\u4e00-\u9fa5A-Za-z0-9]{0,10})"
)
RE_ADDR_FREE = re.compile(
    r"(?:[\u4e00-\u9fa5]{2,8}(?:省|自治区|特别行政区))?[\u4e00-\u9fa5]{2,8}(?:市|自治州|地区)"
    r"[\u4e00-\u9fa5]{1,8}(?:区|县|市|旗)"
    + _ADDR_STREET +
    r"[0-9]{1,5}\s*(?:号|弄)"
    # 尾段原来只吃 30 字，「朱雀大街南段56号紫郡长安小区9号楼2单元1301室」
    # 正好在 30 字处被切断，最后「1室」原样留在页面上。放到 60 字，
    # 再由 _clip_value 式的标签截断收口。
    r"(?:[\u4e00-\u9fa5A-Za-z0-9\-]{0,60})?"
)
# 走到行尾还没出现门牌号（「…某道路前半段」「…河北大街西段98」）：扫描件折行
# 极常见，号码在下一行开头。这种没有号的前半截单靠 RE_ADDR_FREE 匹配不上，
# 于是整条地址既不打码、也不会触发「跨行承接」——实测两处住址就是这样漏的。
# 只在「省 + 市 + 区县 + 路名」四段俱全时认，误伤概率很低（正文里这么完整
# 的组合基本就是地址本身）。
RE_ADDR_HEAD = re.compile(
    r"(?:[\u4e00-\u9fa5]{2,8}(?:省|自治区|特别行政区))"
    r"[\u4e00-\u9fa5]{2,8}(?:市|自治州|地区)"
    r"[\u4e00-\u9fa5]{1,8}(?:区|县|市|旗)"
    + _ADDR_STREET +
    r"[\u4e00-\u9fa50-9A-Za-z\-]{0,16}"
)
# 「联系地址与联系方式均真实有效」这类句子：标签后面的值根本不是地址。
# 值里必须至少有一个行政区划 / 道路 / 门牌特征，且不能以虚词开头。
_ADDR_VALUE_HINT = re.compile(
    r"(?:省|市|区|县|旗|镇|乡|村|路|街|道|巷|弄|号|室|楼|座|栋|幢|院|苑|园|"
    r"小区|广场|大厦|公寓|单元|组|屯|胡同)"
)
_ADDR_VALUE_BAD_START = "即为与和均是的了在有对按理"

# 「某省某市住址」这类只有「省 + 市」两级的住址。与安卓 RE_ADDR_PROV_CITY 同构。
RE_ADDR_PROV_CITY = re.compile(
    r"[\u4e00-\u9fa5]{2,6}(?:省|自治区)[\u4e00-\u9fa5]{1,6}(?:市|自治州|地区|盟)"
)
# 省市兜底必须伴着的住址语境词（避免糊掉正文里的机构名）
_ADDR_LIVE_HINT = re.compile(r"住|地址|现住|户籍|籍贯|迁往|居住")

TYPE_NAME = {
    "phone": "手机号",
    "idcard": "身份证号",
    "bankcard": "银行卡号",
    "plate": "车牌号",
    "email": "邮箱",
    "name": "姓名",
    "tel": "座机号",
    "address": "地址",
    "postcode": "邮编",
    "birth": "出生日期",
    "gender": "性别",
    "age": "年龄",
    "manual": "手动框选",
    "outpatient": "门诊号",
    "inpatient": "住院号",
    "bed": "床号",
}
TYPE_ORDER = ["idcard", "bankcard", "phone", "tel", "email", "address", "postcode",
              "plate", "name", "birth", "gender", "age",
              "outpatient", "inpatient", "bed", "manual"]


# ---------------------------------------------------------------------------
# 基础校验
# ---------------------------------------------------------------------------

def _id18_ok(s):
    if len(s) != 18:
        return False
    w = (7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
    m = "10X98765432"
    try:
        tot = sum(int(s[i]) * w[i] for i in range(17))
    except ValueError:
        return False
    return m[tot % 11] == s[17].upper()


def _max_year():
    """身份证上的出生年份上限 = 今年。

    早先写死 2026，跨年之后当年出生的号码就会被判成「不合法」而漏打；
    这里改成跟着系统时钟走，与安卓端 Detector.maxYear() 保持一致。
    """
    return time.localtime().tm_year


def _id_plausible(s):
    """结构合理性：省份码 + 出生年月日都在真实范围内

    长数字串里滑动取 18 位时，单靠校验位仍有约 1/11 的误命中，
    加上省份码和日期范围可以把误命中压到极低。
    """
    if len(s) != 18 or not s[:17].isdigit():
        return False
    if s[:2] not in ("11", "12", "13", "14", "15", "21", "22", "23", "31", "32", "33",
                     "34", "35", "36", "37", "41", "42", "43", "44", "45", "46",
                     "50", "51", "52", "53", "54", "61", "62", "63", "64", "65",
                     "71", "81", "82", "91"):
        return False
    y, m, d = int(s[6:10]), int(s[10:12]), int(s[12:14])
    return 1900 <= y <= _max_year() and 1 <= m <= 12 and 1 <= d <= 31


def _luhn_ok(s):
    if not s.isdigit():
        return False
    tot, alt = 0, False
    for ch in reversed(s):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        tot += d
        alt = not alt
    return tot % 10 == 0


def _id15_ok(s):
    if len(s) != 15 or not s.isdigit():
        return False
    mm, dd = int(s[8:10]), int(s[10:12])
    return 1 <= mm <= 12 and 1 <= dd <= 31 and s[:2] in ("11", "12", "13", "14", "15", "21", "22", "23", "31",
                                                       "32", "33", "34", "35", "36", "37", "41", "42", "43",
                                                       "44", "45", "46", "50", "51", "52", "53", "54", "61",
                                                       "62", "63", "64", "65", "71", "81", "82", "91")


def _looks_name(word):
    """旧名保留：等价于「弱上下文」下的姓名判定（见 _name_ok）。"""
    return _name_ok(word, "weak")


# ---------------------------------------------------------------------------
# 纯叙述文本里的姓名（无标签、无表头）
# ---------------------------------------------------------------------------

_HAN = "\u4e00"
_HAN_END = "\u9fa5"

# 姓名末字里「极可能是地名/机构尾字」的，一律不当姓名
# 注意：栋/城/江/海 这类既是地名尾字又是常见名用字的，不列入，否则「王栋」会被漏
NAME_TAIL_BAD = set("省市区县镇乡村街道路号楼层室幢园湖山河桥站厂店铺堂馆院校系部处科室庄屯苑府坊里沟湾岛")

# ---------------------------------------------------------------------------
# 姓名形状判据（1.4.10.5 起统一入口，三层短路）
#
#   L1 词级硬排除：NAME_STOP（含 NAME_FALSE）/ COMMON_WORD_STOP，命中即拒，
#      不受上下文强弱影响。
#   L2 末字约束：
#      NAME_TAIL_HARD —— 任何长度都不可能出现在姓名末位（人/员/者/量词/虚词）；
#      NAME_TAIL_ROLE —— 三字及以上才排除（方/长/会/局/所…），因为「李方」
#                        「王中」这类单名/双名是真实存在的；
#      NAME_TAIL_BAD  —— 地名/机构尾字，任何长度都排除。
#   L3 首字与名用字：
#      首字必须是常见姓氏（复姓按两字）；只有强上下文才允许 OCR 混淆首字
#      （王→主/玉/壬），且限 2~3 字；弱上下文还要求至少一个字是名字常用字。
#
# Windows 与安卓（Detector.nameOk）必须同构，改一边就跑 dev/check_rule_parity_text.py。
# ---------------------------------------------------------------------------

NAME_TAIL_HARD = set("人员者比共计其此该各个位份项条款页次之们等么呢吧吗啊呀")
NAME_TAIL_ROLE = set("方长会局所行委办厅署团社组队界性率度值量费价额类批期中前后内外上下左右多余")
SURNAME_OCR_FIX = set("主住壬玉涨阵季扬年")
# weak 上下文兜底：这两个字是常见单名但不在 GIVEN_CHARS 里
NAME_SINGLE_OK = set("方圆")


def _name_ok(word, ctx="weak"):
    """统一姓名判定。ctx: "strong"=字段名/角色词+分隔符；"weak"=叙述、枚举等。"""
    w = (word or "").strip(" ·\t")
    if not w or len(w) < 2 or len(w) > 4:
        return False
    if not all(_is_han(c) or c == "·" for c in w):
        return False
    if w in NAME_STOP or w in COMMON_WORD_STOP:
        return False
    if w[-1] in NAME_TAIL_HARD or w[-1] in NAME_TAIL_BAD:
        return False
    if len(w) >= 3 and w[-1] in NAME_TAIL_ROLE:
        return False
    keep = 2 if (len(w) >= 3 and w[:2] in COMPOUND_SURNAME) else 1
    if keep == 1:
        if w[0] in SURNAME_1:
            pass
        elif ctx == "strong" and w[0] in SURNAME_OCR_FIX:
            # 只救 2~3 字短名，且后面必须是名用字；四字串一律不救
            return len(w) <= 3 and any(c in GIVEN_CHARS for c in w[1:])
        else:
            return False
    if len(w) == 2 and ctx == "strong":
        return True
    given = w[keep:]
    if given and (any(c in GIVEN_CHARS for c in given) or (len(w) == 2 and given in NAME_SINGLE_OK)):
        return True
    return False

# 左侧硬边界：句读、引号括号、空白、数字之后都算「新的一截」
LEFT_HARD = set("，,。、；;：:！？!?（）()【】《》〈〉「」『』“”‘’\"'·—…%& 　\t")

# 右侧一眼否决：这些符号后面跟的是「并列项/单位/路径」，不是人名
# 检验报告单的「谷草/谷丙」「总胆/间胆」，化验单的「WBC/CRP」都属此类。
_NAME_RIGHT_BAD = set("/／|｜\\～~")


def _name_left_of(text, cut, maxlen=4):
    """从 cut 位置向左取一个姓名（首字必须是姓氏）。

    扫描件会把整段标签认烂：实测「申请人：张伟志，男，1983年…」被读成
    「城区新张伟志,男,193年…」——「申请人：杨利」四个字全错，任何标签正则
    都匹配不上，姓名整条漏打。但右边「，男，1983年」「，公民身份证号码」
    这类结构极少认错。用结构当锚点、向左按姓氏表取人，字读错了照样打得中。
    """
    for k in range(maxlen, 1, -1):
        s = cut - k
        if s < 0:
            # 4 字窗口越界不等于「没有姓名」：名字就在行首时，短窗口仍然成立
            # （实测「由张伟先生签字」因 s<0 直接 break，张伟整条漏掉）。
            # 这里只跳过这个长度，继续试更短的窗口。
            continue
        cand = text[s:cut]
        if not all(_is_han(c) or c == "·" for c in cand):
            continue
        # 首字也允许走形近字修复表：扫描件把「杨」认成「扬」时，只认标准
        # 姓氏表就会把整条姓名漏掉。右侧锚点已经足够强，放宽首字不会把
        # 普通词组认成人名（_name_ok 的长度/末字/黑名单一条不放）。
        if (cand[0] in SURNAME_1 or cand[0] in SURNAME_OCR_FIX
                or cand[:2] in COMPOUND_SURNAME) \
                and _name_ok(cand, "strong"):
            return s, cut, cand
    return None


def _is_han(c):
    return _HAN <= c <= _HAN_END


def _scan_names_prose(text):
    """无标签叙述文本里的人名。

    判据组合（三个同时满足才算）：
      1) 左侧是硬边界（标点/空白/数字）或「由、让、安排、通知…」这类引导字词；
      2) 首字是常见姓氏（或复姓），其后 1~2 字全部是名字常用字；
      3) 右边界是人名后常见的谓语字、或标点/数字/结尾。

    与老的 RE_NAME_BARE 相比，不再要求「后面必须出现白名单里的某个词」，
    因此「某某于……」「某某负责……」「某某称……」这类写法不会再漏。
    """
    out = []
    n = len(text)
    if n < 2:
        return out

    def left_ok(p):
        if p <= 0:
            return True
        c = text[p - 1]
        if not _is_han(c):
            return True
        if c in LEFT_HARD or c in LEFT_SOFT_CHARS:
            return True
        if p >= 2 and text[p - 2:p] in LEFT_SOFT_WORDS:
            return True
        return False

    def right_ok(q):
        if q >= n:
            return True
        c = text[q]
        # 斜杠两侧是「两项并列」，不是人名。检验报告单里「谷草/谷丙」
        # 「总胆/间胆」「高密/低密」这类比值项，首字恰好是姓氏（谷、总、高），
        # 第二字又落在名用字表里（草），叙述式规则会把「谷草」当成人名、
        # 把「草」糊掉——纯正常上下文被误伤。人名后面几乎不会紧跟斜杠。
        if c in _NAME_RIGHT_BAD:
            return False
        if not _is_han(c):
            return True
        return c in RIGHT_PRED

    p = 0
    while p < n - 1:
        ch = text[p]
        if not _is_han(ch) or ch in NAME_STOP:
            p += 1
            continue
        # 先猜姓氏长度：复姓 2 字，单姓 1 字
        sur = []
        if p + 1 < n and text[p:p + 2] in COMPOUND_SURNAME:
            sur.append(2)
        if ch in SURNAME_1:
            sur.append(1)
        if not sur or not left_ok(p):
            p += 1
            continue
        hit = None
        for k in sur:
            for g in (2, 1):
                q = p + k + g
                if q > n:
                    continue
                given = text[p + k:q]
                if not given or any((ch2 not in GIVEN_CHARS) for ch2 in given):
                    continue
                if not right_ok(q):
                    continue
                cand = text[p:q]
                # 叙述文本走严格口径：首字姓氏 + 名用字 + 末字/黑名单三层全过
                if not _name_ok(cand, "weak"):
                    continue
                hit = (p, q, cand)
                break
            if hit:
                break
        if hit:
            out.append(hit)
            p = hit[1]
        else:
            p += 1
    return out


# ---------------------------------------------------------------------------
# 版面还原：把字符拼成「视觉行」
# ---------------------------------------------------------------------------

def _fold_width(c):
    """全角 → 半角（1 换 1，不改变字数，矩形不会错位）

    中文文档里「１２３」「ｈｔｔｐ」「：」这类全角写法很常见，
    而识别规则用的是半角字符类，不折就完全匹配不到。
    与 pdfmask_ocr.fold_width 保持一致。
    """
    o = ord(c)
    if 0xFF01 <= o <= 0xFF5E:
        return chr(o - 0xFEE0)
    if o == 0x3000:
        return " "
    return c


def _visual_lines(page):
    """返回 [(line_text, entries)]，entries[i] = (char, Rect) 或 (" ", None)

    以 span（字体片段）为单位拼装视觉行：同一 span 内字符顺序天然正确，
    span 之间按 x 排序用空格分隔，避免文字横向重叠时串字。
    """
    data = page.get_text("rawdict")
    spans = []
    for blk in data.get("blocks", []):
        if blk.get("type", 0) != 0:
            continue
        for line in blk.get("lines", []):
            for span in line.get("spans", []):
                chars = []
                for ch in span.get("chars", []):
                    c = ch.get("c", "")
                    if not c or c in "\r\n\t\u3000" or c.strip() == "":
                        continue
                    x0, y0, x1, y1 = ch["bbox"]
                    if x1 - x0 < 0.2 or y1 - y0 < 0.2:
                        continue
                    if (x1 - x0) > (y1 - y0) * 1.8:  # 竖排 / 旋转字符
                        continue
                    chars.append((_fold_width(c), Rect(x0, y0, x1, y1)))
                if not chars:
                    continue
                xs0 = min(c[1].x0 for c in chars)
                ys0 = min(c[1].y0 for c in chars)
                xs1 = max(c[1].x1 for c in chars)
                ys1 = max(c[1].y1 for c in chars)
                spans.append({"rect": Rect(xs0, ys0, xs1, ys1), "chars": chars})
    if not spans:
        return []

    spans.sort(key=lambda s: (s["rect"].y0, s["rect"].x0))
    groups = []
    for sp in spans:
        cy = (sp["rect"].y0 + sp["rect"].y1) / 2.0
        hh = sp["rect"].height
        hit = None
        for g in groups:
            if abs(g["cy"] - cy) <= max(2.0, max(g["h"], hh) * 0.42):
                hit = g
                break
        if hit is None:
            groups.append({"cy": cy, "h": hh, "spans": [sp]})
        else:
            hit["spans"].append(sp)
            hit["h"] = max(hit["h"], hh)

    out = []
    for g in groups:
        seq = sorted(g["spans"], key=lambda s: s["rect"].x0)
        text_parts, entries = [], []
        prev_x1 = None
        prev_h = g["h"]
        for sp in seq:
            if prev_x1 is not None and sp["rect"].x0 - prev_x1 > max(0.9, min(prev_h, sp["rect"].height) * 0.42):
                text_parts.append(" ")
                entries.append((" ", None))
            prev_x1 = None
            for c, r in sp["chars"]:
                if prev_x1 is not None and r.x0 - prev_x1 > max(1.2, r.height * 0.62):
                    text_parts.append(" ")
                    entries.append((" ", None))
                text_parts.append(c)
                entries.append((c, r))
                prev_x1 = r.x1 if prev_x1 is None else max(prev_x1, r.x1)
            prev_h = sp["rect"].height
        out.append(("".join(text_parts), entries))
    return out


def _span_rect(entries, start, end):
    rs = [entries[i][1] for i in range(start, min(end, len(entries)))
          if i < len(entries) and entries[i][1] is not None]
    if not rs:
        return None
    r = rs[0]
    for x in rs[1:]:
        r = r | x
    return r


_PUNCT = " :：,，、;；。.|·-—_"


def _clip_value(text, value_start):
    """从 value_start 起截断到下一个标签词之前，并去掉首尾标点"""
    s = value_start
    while s < len(text) and text[s] in " :：·":
        s += 1
    seg = text[s:]
    m = RE_ANY_LABEL.search(seg)
    end = s + (m.start() if m else len(seg))
    for stop in "。；;":
        i = text.find(stop, s, end)
        if i > s:
            end = i
            break
    i = text.find("，", s, end)
    while i > s:
        tail = text[i + 1:end].lstrip()
        if tail and RE_ANY_LABEL.match(tail):
            end = i
            break
        i = text.find("，", i + 1, end)
    while end > s and text[end - 1] in _PUNCT:
        end -= 1
    while s < end and text[s] in " :：·":
        s += 1
    return s, end


def _trim_addr_prefix(text, s, e):
    """去掉「现居住于 / 家里住在 / 位于」这类引导词"""
    # 可能叠了两层前缀：「地址为」+「其户籍地」……循环剥到剥不动为止
    changed = True
    while changed:
        changed = False
        for pre in ("其户籍地", "现居住于", "现居住在", "现居于", "现居住", "居住于", "居住地", "住所在",
                    "户籍所在地", "户籍地", "住所地", "家住", "住在", "居所", "位于", "地址为", "住所",
                    "现住址", "住址", "为", "在", "住"):
            if text[s:e].startswith(pre) and (e - s) - len(pre) >= 4:
                s += len(pre)
                changed = True
                break
    # 兜底：前几个字里出现「在 / 于」，说明地址从它后面开始。
    # 范围放到 12 字：合同里常写「甲方将坐落于示例省…」，那个「于」在第 6 位。
    for k in range(min(12, e - s)):
        if text[s + k] in "在于" and (e - (s + k + 1)) >= 4:
            return s + k + 1
    return s


# ---------------------------------------------------------------------------
# 单行扫描
# ---------------------------------------------------------------------------

_ADDR_CONT_STOP = "，,。；;：:！？!?"
# 承接行必须含「门牌号」特征才算地址续行：
# 数字+号/室/楼/座/栋，或者小区/广场/花园/大厦/公寓/单元这类楼盘词。
# 早先只要求出现「层/路/区」等字，结果「2层多功能厅」也被当成地址续行，
# 把会场楼层糊掉了——这类业务数据不能动。
_ADDR_CONT_HINT = re.compile(
    r"(?:[0-9０-９]{1,5}\s*[号室楼座栋幢院]|小区|广场|花园|大厦|公寓|写字楼|单元|"
    r"胡同|大道|商厦|新村|花园|苑)")


def _addr_continuation(next_text, next_entries, max_chars=40):
    """地址被折行切断时，把下一行承接的那一截也圈进来。

    扫描件的地址几乎都是「…某道路前半段 / 某住址后半段」这样
    折成两行的，逐行识别天然只能看到前半截。只在前一行的地址正好顶到
    行尾、且下一行开头确实是门牌/楼盘字样时才接上，避免误伤普通正文。
    """
    if not next_text or not next_entries:
        return None
    end = 0
    while end < len(next_text) and end < max_chars and next_text[end] not in _ADDR_CONT_STOP:
        end += 1
    if end < 2:
        return None
    seg = next_text[:end]
    # 承接段必须是地址形态（路名+门牌、小区/单元，或行政层级链）。
    # 旧判据「出现层/路/区三字之一」把「2层多功能厅」也当地址，
    # 新判据统一走 _addr_wrap_head：既接受「市示例区示例北路429」，
    # 也拒绝「市场监督管理局」这类只是以行政区字开头的普通词。
    if _addr_wrap_head(next_text) is None:
        return None
    r = _span_rect(next_entries, 0, end)
    if r is None or r.width < 2:
        return None
    return seg


# 地址前半截的锚点：住址类标签，或「住在 / 居住于」这类动词。
# 扫描件的地址常常写成「…，住示例省示例」然后折到下一行「市示例区示例北路…」，
# 前半截既没有门牌号、也不够「省+市+区+路」四段，单行规则完全不认，
# 于是整条住址原样留在页面上（实测 2026-11-22 仲裁笔录第 1 页）。
_ADDR_TAIL_ANCHOR = re.compile(
    r"(?:家庭住址|现住址|通讯地址|联系地址|单位地址|邮寄地址|收货地址|户籍地址|注册地址|办公地址|"
    r"居住地址|居住于|居住地|住址|地址|家住|住在|现住|居住在|位于|住)")
# 续行（下一行开头）必须是「地址形态」，不能只是恰好以行政区字开头的普通词：
#   · 路/街/道/巷 后面带门牌数字（示例北路429）
#   · 数字 + 号/室/楼/座/栋（62号、1803室）
#   · 小区/广场/花园/大厦/公寓/单元/新村/苑
_ADDR_HEAD_STREET = re.compile(
    r"(?:路|街|道|巷|胡同|大道|大街)[\u4e00-\u9fa5A-Za-z0-9]{0,12}[0-9]"
    r"|[0-9]{1,5}\s*[号室楼座栋幢院]"
    r"|小区|广场|花园|大厦|公寓|单元|新村|苑")
# 续行里出现这些词，说明是单位/机构，不是住址
_ADDR_HEAD_BAD = re.compile(
    r"(?:公司|委员会|酒店|宾馆|银行|事务所|法院|检察院|管理局|学校|医院|政府|中心|有限)")


def _addr_wrap_tail(text):
    """本行末尾是否是一截「被折行截断的地址」，返回 (起点, 终点)。

    只认「住址类标签/动词 + 至少一级行政区划或道路」的组合，
    「居住环境良好」「记住这一点」这类没有行政区划特征的文本一律不认。
    """
    t = (text or "").rstrip()
    if len(t) < 4:
        return None
    m = None
    for mm in _ADDR_TAIL_ANCHOR.finditer(t):
        m = mm
    if m is None:
        return None
    s = m.end()
    while s < len(t) and t[s] in " :：·，,、":
        s += 1
    if s <= m.start():          # 只有标签、没有值
        return None
    seg = t[s:]
    if not (4 <= len(seg) <= 40):
        return None
    if seg[0] in _ADDR_VALUE_BAD_START:
        return None
    if not _ADDR_VALUE_HINT.search(seg):
        return None
    # 必须有行政区划或道路特征：否则「住在这里」「居住条件」也会被当成地址前半截
    if not re.search(r"省|市|区|县|旗|路|街|道|巷|镇|乡|村", seg):
        return None
    return s, len(t)


def _addr_wrap_head(next_text):
    """下一行开头是否是地址的承接段；是则返回该段文字（不含行尾标点）。"""
    t = (next_text or "").lstrip()
    if len(t) < 3:
        return None
    end = 0
    while end < len(t) and end < 40 and t[end] not in _ADDR_CONT_STOP:
        end += 1
    seg = t[:end].strip()
    if len(seg) < 3 or _ADDR_HEAD_BAD.search(seg):
        return None
    # 行首是行政层级字：后面必须还跟着区/县/路/街/号等，
    # 否则「市场监督管理局」「市委组织部」这类正常正文会被当成地址。
    if seg[0] in "市区县镇乡村街路巷号":
        if not re.search(r"[区县旗镇乡村路街道巷号室楼]", seg[1:]):
            return None
        return seg
    if _ADDR_HEAD_STREET.search(seg):
        return seg
    return None


def _span_rect_contig(entries, start, end):
    """取 [start,end) 内**连续相邻**字符的包围盒。

    OCR 偶尔把装订边上的残字挂到行尾（实测「…示例省示例」末尾多出一个
    实际位于页面最左侧的「请」），直接 union 会把整行圈进去，后续去重时
    还会把同一行的出生日期、性别当成重复项吃掉。遇到明显断开的字符就停。
    """
    rs = []
    prev = None
    used = 0
    for i in range(start, min(end, len(entries))):
        r = entries[i][1]
        if r is None:
            used = i - start + 1
            continue
        if prev is not None:
            h = max(prev.height, r.height, 1.0)
            gap = max(r.x0, prev.x0) - min(r.x1, prev.x1)
            if gap > max(24.0, h * 2.5):
                break
        rs.append(r)
        prev = r
        used = i - start + 1
    if not rs:
        return None
    out = rs[0]
    for r in rs[1:]:
        out = out | r
    return out, used


def _addr_wrap_findings(text, entries, nxt_text, nxt_entries, pno):
    """把「本行末尾的半截地址 + 下一行开头的承接段」配成一对，各出一处命中。

    两段分别用各自行的字符坐标算矩形，不会把两行之间的空白一起糊掉。
    前半截必须含省/市/区/县，避免「地址：某某路」这种单段短地址被重复处理。
    """
    out = []
    tail = _addr_wrap_tail(text)
    if not tail:
        return out
    s, e = tail
    seg = _addr_wrap_head(nxt_text)
    if not seg:
        return out
    head = text[s:e].strip()
    # 前半截必须有地址特征（行政区划或道路），「住在这里」「居住条件好」不配对
    if not re.search(r"省|市|区|县|旗|路|街|道|巷|镇|乡|村", head):
        return out
    got = _span_rect_contig(entries, s, e)
    if got is not None:
        r, n = got
        out.append({"type": "address", "text": text[s:s + n].strip(), "rect": Rect(r),
                    "page": pno, "note": "跨行前半"})
    got2 = _span_rect_contig(nxt_entries, 0, len(seg))
    if got2 is not None:
        r2, n2 = got2
        out.append({"type": "address", "text": seg[:n2].strip(), "rect": Rect(r2),
                    "page": pno, "note": "跨行承接"})
    return out


def _name_across_lines(text, entries, nxt_text, nxt_entries):
    """折行的「指派本所 某姓名 律师」：标签被换行切断，单行两边都不成立。

    实测样本（律所公文）里的写法是：
        …的委托，指派本
        所某姓名律师，就贵司…
    「本所」被拆成「本」和「所」落在两行，RE_NAME_ROLE / RE_NAME_BEFORE_LAWYER
    都要求标签连续，于是这条姓名两行都漏，导出后完整可读。这里按「本行以残缺
    标签收尾 + 下行是『所/无 + 姓名 + 律师』」配对，只认这一种强形状。
    """
    if not nxt_text or not nxt_entries:
        return None
    head = re.sub(r"\s+", "", (text or "")[-12:])
    if not re.search(r"(?:指派本|委派本|指定本|本所|本|我所)$", head):
        return None
    m = re.match(r"\s*所?\s*([\u4e00-\u9fa5·]{2,4})\s*律师", nxt_text)
    if not m:
        return None
    cand = m.group(1)
    if cand in ("全体", "全部", "所有", "代理", "委托", "其他", "每位", "各位",
                "相关", "本所", "我所", "该所", "以上", "下列"):
        return None
    if not _name_ok(cand, "weak"):
        return None
    s, e = m.start(1), m.end(1)
    full = _span_rect_contig(nxt_entries, s, e)
    if full is None:
        return None
    r_all, n_all = full
    keep = 2 if (len(cand) >= 3 and cand[:2] in COMPOUND_SURNAME) else 1
    if len(cand) - keep < 1:
        return None
    sur = _span_rect_contig(nxt_entries, s + keep - 1, s + keep)
    if sur is not None:
        r_s, _ = sur
        x0 = min(r_s.x1, r_all.x1)
    else:
        x0 = r_all.x0
    cw = max(4.0, (r_all.x1 - r_all.x0) / max(1, e - s))
    # 封顶按「名字还剩几个字」算，不用固定的 3.2 个字宽：后者在「王振华律师」
    # 这种名字后面紧跟汉字的句式里会把「律」一起吃掉，用户看到「所王██ 师」。
    x1 = min(r_all.x1, x0 + cw * (max(1.0, (e - s - keep)) + 0.35)) + cw * 0.18
    out = {"type": "name", "text": cand, "page": None, "note": "跨行律师",
           "rect": Rect(x0, r_all.y0, max(x1, x0 + cw), r_all.y1),
           "rectFull": Rect(r_all.x0, r_all.y0, r_all.x1, r_all.y1),
           "nameKeep": keep, "nameAll": cand}
    return out


def _bank_across_lines(text, entries, nxt_text, nxt_entries):
    """折行的银行卡号：本行末尾一段 + 下行开头一段，拼起来才够 16~19 位。

    扫描件里 19 位卡号经常折成「…开立账户,账号62170038 / 12045691285,余额…」，
    两段分别是 8 位和 11 位，单行看都不像卡号，Luhn 也无法校验，于是整条
    卡号原样留在页面上。只在本行数字顶到行尾、下行以数字开头时才拼接，
    拼完整再做 Luhn 与位数校验，避免把两行无关数字连起来误打。
    """
    m = None
    for mm in _NUM_RUN.finditer(text):
        m = mm
    if m is None:
        return None
    if text[m.end():].strip(" ，,。;；:：、") != "":
        return None
    a = re.sub(r"[^0-9]", "", m.group(0))
    if not (6 <= len(a) <= 14):
        return None
    mb = re.match(r"[0-9][0-9 ]{2,}[0-9]", nxt_text or "")
    if not mb:
        return None
    b = re.sub(r"[^0-9]", "", mb.group(0))
    if not (3 <= len(b) <= 13):
        return None
    whole = a + b
    if not (16 <= len(whole) <= 19) or len(set(whole)) < 5:
        return None
    # 拼接本身已是强证据，但真实材料里卡号未必过 Luhn（生成的样本、OCR 错一位）。
    # 过不了 Luhn 时要求上下文里有银行/账户类字样，别把两行无关数字连起来打。
    if not _luhn_ok(whole):
        near = text[max(0, m.start() - 30):] + (nxt_text or "")[:30]
        if not _BANK_CONTEXT.search(near):
            return None
    ra = _span_rect(entries, m.start(), m.end())
    rb = _span_rect(nxt_entries, 0, mb.end())
    if ra is None or rb is None:
        return None
    return (Rect(ra), Rect(rb), m.group(0), mb.group(0))


def _phone_across_lines(text, entries, nxt_text, nxt_entries):
    """手机号被折行切成「…159103748 / 26,名下车辆…」时把两段都盖掉。

    11 位手机号断在倒数两三位上，两段各自都不是手机号，正则全都不认。
    只在本行数字顶到行尾、下行以 2~3 位数字开头、拼起来是合法手机号、
    且上下文有「手机/电话/绑定」等字样时才认。
    """
    m = None
    for mm in _NUM_RUN.finditer(text):
        m = mm
    if m is None or text[m.end():].strip(" ，,。;；:：、") != "":
        return None
    a = re.sub(r"[^0-9]", "", m.group(0))
    if not (8 <= len(a) <= 10):
        return None
    mb = re.match(r"[0-9]{2,3}(?![0-9])", nxt_text or "")
    if not mb:
        return None
    whole = a + mb.group(0)
    if len(whole) != 11 or not re.match(r"1[3-9][0-9]{9}$", whole):
        return None
    near = text[max(0, m.start() - 20):] + (nxt_text or "")[:6]
    if not _PHONE_CONTEXT.search(near):
        return None
    ra = _span_rect(entries, m.start(), m.end())
    rb = _span_rect(nxt_entries, 0, mb.end())
    if ra is None or rb is None:
        return None
    return (Rect(ra), Rect(rb), m.group(0), mb.group(0))


def _scan_line(text, entries, pno, ocr=False):
    found = []
    taken = []  # 已占用的 (start,end)，避免重复命中

    def add(kind, start, end, raw=None, note="", rect_override=None):
        for (a, b) in taken:
            if start < b and end > a:
                return
        # entries 为 None 表示这段文字没有版面坐标（注释正文、书签标题），
        # 只关心命中位置，不生成矩形。
        r = rect_override if rect_override is not None else (
            _span_rect(entries, start, end) if entries is not None else None)
        if entries is not None and (r is None or (r.width < 0.8 and r.height < 0.8)):
            return
        taken.append((start, end))
        item = {
            "type": kind,
            "text": raw if raw is not None else text[start:end].strip(),
            "rect": r,
            "page": pno,
            "note": note,
        }
        if entries is None:
            # 自由文本模式：把偏移一并带出去，调用方按位置替换
            item["start"] = start
            item["end"] = end
        found.append(item)
        return item

    # 1. 身份证
    def _id_rect(s0, e0):
        """号码首尾各有半个字被裁在识别框外时（拍照件行首那个「1」常被裁掉），
        识别结果少一位、打码块跟着短一截，首位/末位数字原样留在页面上。
        按识别到位数算字宽，左右各补一个字宽，宁可多糊一个标点。与安卓同构。"""
        r = _span_rect(entries, s0, e0) if entries is not None else None
        if r is None:
            return None
        if not ocr:
            return r
        w = r.width / max(1, e0 - s0)
        return r.__class__(r.x0 - w, r.y0, r.x1 + w, r.y1)
    for m in RE_ID18.finditer(text):
        if _id18_ok(m.group(0)):
            add("idcard", m.start(), m.end(), m.group(0), "", _id_rect(m.start(), m.end()))
    for m in RE_ID15.finditer(text):
        if _id15_ok(m.group(0)):
            add("idcard", m.start(), m.end(), m.group(0), "", _id_rect(m.start(), m.end()))
    # 校验位不通过但字段名明确 → 照打（扫描/OCR 错一位很常见）
    # 只要字段名后面是 15 位以上的连续数字串，就整串盖掉：多打的代价是几个
    # 数字糊掉，少打的代价是身份证号留在页面上。实测刁难样本里 19~20 位的
    # 号码靠这条从「一位都不打」变成「整串打掉」。
    for m in RE_ID_LABEL_FB.finditer(text):
        val = re.sub(r"[^0-9Xx]", "", m.group(1))
        if 15 <= len(val) <= 30:
            add("idcard", m.start(1), m.end(1), m.group(1), "标签兜底",
                _id_rect(m.start(1), m.end(1)))

    # 2. 银行卡（16-19 位，Luhn 校验）
    for m in RE_BANK.finditer(text):
        s = m.group(0)
        if _luhn_ok(s) and len(set(s)) >= 5:
            add("bankcard", m.start(), m.end(), s)
    # 2b. 卡面那种「4 位一组」的写法：去掉分隔符后再做长度与 Luhn 校验
    for m in RE_BANK_GROUPED.finditer(text):
        digits = re.sub(r"[^0-9]", "", m.group(0))
        if 16 <= len(digits) <= 19 and _luhn_ok(digits) and len(set(digits)) >= 5:
            add("bankcard", m.start(), m.end(), m.group(0))
    for m in RE_BANK_LABEL_FB.finditer(text):
        add("bankcard", m.start(1), m.end(1), m.group(1), "标签兜底")
    # 车牌：执行裁定书、事故认定上常与「名下车辆」一起出现，属于可定位到个人的信息。
    # 但单独的「苏A·D2F83」在快递单、板书里只是随手记的编号，不该一律糊掉——
    # 要求附近有「车辆/机动车/行驶证/名下」这类归属语境才动手。
    for m in RE_PLATE.finditer(text):
        near = text[max(0, m.start() - 14):m.end() + 8]
        if RE_PLATE_CTX.search(near):
            add("plate", m.start(), m.end(), m.group(0))

    # 3. 手机号
    for rx in (RE_MOBILE, RE_MOBILE_SEP):
        for m in rx.finditer(text):
            add("phone", m.start(), m.end(), m.group(0))
    # 3.1 标签兜底：扫描件的识别偶发「末位数字丢掉」（139-1111-2222 读成 139-1111-222），
    #     正则就因为差一位而全盘不认。只要同一行有手机号标签、后面确实是 9~12 位的号码形态，
    #     就按手机号打掉——少打一块的代价是隐私泄漏，多打一块的代价只是那一小块糊了。
    for m in RE_MOBILE_LABEL.finditer(text):
        val = m.group(1)
        if 9 <= len(re.sub(r"[^0-9]", "", val)) <= 12:
            # 兜底只保「打不打」，不推翻类别：座机形态（0 开头带区号）照样打，
            # 但记成座机号，否则结果清单里会把 0352-8866210 说成手机号。
            kind = "tel" if RE_TEL.fullmatch(val.strip()) else "phone"
            add(kind, m.start(1), m.end(1), val.strip(), "标签兜底")

    # 3.2 门诊号 / 就诊号 / 挂号号 / 病案号
    #     不写死位数（各家医院编码规则不同），只要求「标签后紧跟一段数字」。
    #     放在长串拆分之前认领区间，免得一串 11 位以上的门诊号被拆成手机号。
    for m in RE_OUTPATIENT_LABEL.finditer(text):
        val = m.group(1).strip()
        if 3 <= len(re.sub(r"[^0-9]", "", val)) <= 20:
            add("outpatient", m.start(1), m.end(1), val, "标签:门诊号")
    for m in RE_INPATIENT_LABEL.finditer(text):
        val = m.group(1).strip()
        if 3 <= len(re.sub(r"[^0-9]", "", val)) <= 20:
            add("inpatient", m.start(1), m.end(1), val, "标签:住院号")

    # 3.3 床号
    for m in RE_BED_LABEL.finditer(text):
        val = m.group(1).strip()
        if re.search(r"[0-9]", val) and len(val) <= 10:
            add("bed", m.start(1), m.end(1), val, "标签:床号")

    # 3.5 长数字串拆分：表格里相邻单元格没有分隔时，
    #     「手机号 + 身份证号」会被拼成一整串 29 位数字，正则的边界断言全部失效。
    #     这里在串内滑动取窗口，把合法号码逐段挖出来。
    for m in re.finditer(r"[0-9]{11,}", text):
        run, base = m.group(0), m.start()
        used = [False] * len(run)
        run_items = []
        run_spans = []

        def free(i, n):
            return not any(used[i:i + n])

        def take(i, n, kind, note):
            for k in range(i, i + n):
                used[k] = True
            it = add(kind, base + i, base + i + n, run[i:i + n], note)
            if it is not None:
                run_items.append(it)
                run_spans.append((base + i, base + i + n))
            return it

        # 整串就是一个号码时先整体认领，避免被窗口切出「半截手机号」：
        #   · 17 位且 1 开头：执业证号/资格证号常见形态，不是手机号；
        #   · 18 位且省码、出生日期合理：身份证号（校验位没过也按证件号打，
        #     不能因为 Luhn 恰好成立就改判成银行卡）。
        if len(run) == 17 and run[0] == "1":
            take(0, 17, "idcard", "证件号整串")
        elif len(run) == 18 and _id_plausible(run) \
                and 1940 <= int(run[6:10]) <= 2010:
            take(0, 18, "idcard", "证件号整串·校验位异常")

        # 先取身份证（校验位 + 省份码 + 日期三重约束，最不容易撞）
        for i in range(0, len(run) - 17):
            seg = run[i:i + 18]
            if free(i, 18) and _id18_ok(seg) and _id_plausible(seg):
                take(i, 18, "idcard", "长串拆分")
        # 再取银行卡（Luhn）
        for n in (19, 18, 17, 16):
            for i in range(0, len(run) - n + 1):
                seg = run[i:i + n]
                if free(i, n) and _luhn_ok(seg) and len(set(seg)) >= 5:
                    take(i, n, "bankcard", "长串拆分")
        # 再取手机号
        for i in range(0, len(run) - 10):
            seg = run[i:i + 11]
            if free(i, 11) and re.fullmatch(r"1[3-9][0-9]{9}", seg):
                take(i, 11, "phone", "长串拆分")
        # 结构合理但校验位对不上（OCR 错一位最常见）：只在「明显是多段号码粘连」
        # 的长串里兜底，避免误伤快递单号、发票号这类 13~20 位业务编号。
        if len(run) >= 22:
            for i in range(0, len(run) - 17):
                seg = run[i:i + 18]
                if free(i, 18) and _id_plausible(seg) and 1940 <= int(seg[6:10]) <= 2010:
                    take(i, 18, "idcard", "长串拆分·校验位异常")
        # 剩下还不短的数字段（≥24 位，必定是多段号码粘在一起）：整段打掉
        i = 0
        while i < len(run):
            if used[i]:
                i += 1
                continue
            j = i
            while j < len(run) and not used[j]:
                j += 1
            if j - i >= 24:
                take(i, j - i, "idcard", "粘连长串")
            i = j
        # 残留数字护栏：一串长数字里只认出了其中一段合法号码时，贴在它旁边的
        # 零散数字本来是同一个号码的一部分（只是被位数/校验规则切了出去），
        # 必须一起盖掉——否则灰块只盖中间、首尾数字露在块外，用户会以为已经安全。
        # 实测「执业证号：114022018107743」被印章竖线吃掉一个 1 后读成 14 位，
        # 其中 11 位恰好凑成手机号形态 → 只盖住中间，开头 1 与结尾 743 都露着。
        # 只补「和已覆盖段紧贴」的残段；整串都没认出号码的业务编号（运单号、
        # 订单号）一位都不会动，避免误伤。
        if any(used) and not all(used):
            # 每个已认领条目当前覆盖的绝对区间。合并首/尾残段必须用它，
            # 不能用 run_spans 初始值：先并入左侧残段后，右侧残段再合并
            # 若仍用初始起点，会把刚补上的首位又切掉（R-12.15-07）。
            cur = [[it, a0, a1] for it, (a0, a1) in zip(run_items, run_spans)]
            k = 0
            while k < len(run):
                if used[k]:
                    k += 1
                    continue
                j = k
                while j < len(run) and not used[j]:
                    j += 1
                covered = any(a < base + j and base + k < b for (a, b) in taken)
                if not covered:
                    anchor = None
                    for rec in cur:
                        if rec[2] == base + k or rec[1] == base + j:
                            anchor = rec
                            break
                    if anchor is not None:
                        it, lo, hi = anchor
                        lo = min(lo, base + k)
                        hi = max(hi, base + j)
                        anchor[1], anchor[2] = lo, hi
                        rr = _id_rect(lo, hi) if entries is not None else None
                        if rr is not None and it.get("rect") is not None:
                            it["rect"] = it["rect"] | rr
                        elif rr is not None:
                            it["rect"] = rr
                        it["text"] = text[lo:hi].strip()
                        it["note"] = "长串粘连"
                        if it.get("type") == "phone" \
                                and len(re.sub(r"[^0-9]", "", it["text"])) >= 16:
                            # 17~19 位整串不是一个手机号，是卡号/证件号
                            it["type"] = "bankcard"
                        taken.append((base + k, base + j))
                    else:
                        add("idcard", base + k, base + j, run[k:j], "长串补位",
                            _id_rect(base + k, base + j))
                k = j

    # 4. 邮箱
    for m in RE_EMAIL.finditer(text):
        add("email", m.start(), m.end(), m.group(0))
    # 字距被拉开的邮箱：去掉空格后再匹配，再把位置映射回原串
    if " " in text and "@" in text:
        idx = [i for i, ch in enumerate(text) if ch != " "]
        flat = "".join(text[i] for i in idx)
        for m in RE_EMAIL.finditer(flat):
            s0 = idx[m.start()]
            s1 = idx[m.end() - 1] + 1
            if s1 - s0 > m.end() - m.start():
                add("email", s0, s1, m.group(0), "字距还原")

    for m in RE_EMAIL_LABEL.finditer(text):
        val = m.group(1).rstrip(".")
        if len(val) >= 6 and "@" in val:
            add("email", m.start(1), m.start(1) + len(val), val, "标签兜底")

    # 4b. 骨架修复：@ 被认成 o/0、l 被认成 1 时，上面三条一条都不命中。
    #     ——「邮箱:1isiyuan.testoexample.com」就是这种形态（实测 2/2 全漏）。
    #     骨架切得对不对不影响打码范围（整段一起盖），只用来判「像不像邮箱」。
    for m in RE_EMAIL_LABEL_LOOSE.finditer(text):
        tok = m.group(1)
        if "@" in tok:
            continue                      # 正常邮箱已由上面处理
        if _split_email_skeleton(tok) is None:
            continue
        add("email", m.start(1), m.start(1) + len(tok), tok, "邮箱@混淆")

    # 5. 座机（0xx-xxxxxxxx / 带标签的电话号码）
    for m in RE_TEL.finditer(text):
        add("tel", m.start(), m.end(), m.group(0))
    for m in RE_TEL_LABEL.finditer(text):
        val = m.group(1).strip()
        if re.fullmatch(r"[0-9\-\s\(\)]{7,20}", val) and val.count("-") <= 2:
            add("tel", m.start(1), m.start(1) + len(val), val.strip())

    # 6. 出生日期（必须带出生/生日语义）
    for m in RE_BIRTH_LABEL.finditer(text):
        add("birth", m.start(1), m.end(1), m.group(1).strip(), "标签:出生")
    # 出生词写在日期后面的写法：1992年7月18日出生 / 本人1992年07月18日生
    for m in RE_BIRTH_SUFFIX.finditer(text):
        add("birth", m.start(1), m.end(1), m.group(1).strip(), "后缀:出生")

    # 7. 性别
    for m in RE_GENDER.finditer(text):
        add("gender", m.start(1), m.end(1), m.group(1))
    for rx, nte in ((RE_GENDER_BARE_1, "逗号夹注"), (RE_GENDER_BARE_2, "逗号夹注"),
                    (RE_GENDER_BARE_3, "出生后夹注")):
        for m in rx.finditer(text):
            add("gender", m.start(1), m.end(1), m.group(1), nte)
    if not found and len(text.strip()) == 1 and text.strip() in "男女":
        idx = text.index(text.strip())
        add("gender", idx, idx + 1, text.strip())

    # 8. 年龄
    for m in RE_AGE.finditer(text):
        add("age", m.start(1), m.end(1), m.group(1))
    for m in RE_AGE_2.finditer(text):
        add("age", m.start(1), m.end(1), m.group(1))
    for m in RE_AGE_3.finditer(text):
        try:
            v = int(m.group(1))
        except ValueError:
            continue
        if 1 <= v <= 120:
            add("age", m.start(1), m.end(1), m.group(1))

    # 9. 地址
    for m in RE_ADDR_LABEL.finditer(text):
        s, e = _clip_value(text, m.start(1))
        s = _trim_addr_prefix(text, s, e)
        seg = text[s:e]
        # 「送达下列地址即为有效」「联系地址与联系方式均真实有效」——标签后面
        # 跟的是谓语而不是地址，去掉判据会把整句正文糊掉。
        if e - s >= 4 and seg and seg[0] not in _ADDR_VALUE_BAD_START \
                and _ADDR_VALUE_HINT.search(seg):
            add("address", s, e, seg)
    def _addr_tail(s, e):
        """地址的右边界：字段名、「的」、「，」等都不属于地址本身。

        尾部放宽到 60 字之后，「甲方将坐落于…某村门牌的房屋出租给乙」
        会把后半句一起圈进来。地址里几乎不出现「的」，遇到就截断；
        同时把下一个字段名（「,联系电话」）也截掉。
        """
        seg = text[s:e]
        k = seg.find("的")
        if k > 0:
            e = s + k
            seg = text[s:e]
        cut = RE_ANY_LABEL.search(seg)
        if cut and cut.start() > 0:
            e = s + cut.start()
        return s, e

    for m in RE_ADDR_FREE.finditer(text):
        s, e = _addr_tail(_trim_addr_prefix(text, m.start(), m.end()), m.end())
        add("address", s, e, text[s:e].rstrip(" ,，;；"))
    for m in RE_ADDR_HEAD.finditer(text):
        s, e = _addr_tail(_trim_addr_prefix(text, m.start(), m.end()), m.end())
        seg = text[s:e].rstrip(" ,，;；")
        # 这条兜底最松，实测会把「乙方」「甲方」这类合同角色当成地址头，
        # 一打就是一整块正常上下文。要求值里确实有行政区划 / 道路 / 门牌特征。
        if not seg or not _ADDR_VALUE_HINT.search(seg):
            continue
        add("address", s, e, seg, "无门牌·等续行")

    # 9.2 只剩「省 + 市」两级的住址（「某省某市住址」）
    # 扫描件里「省 + 市 + 区 + 路」常缺后两段（折到下一行，或被认成半截词），
    # 而省市两级已经足够定位到人。上面几条都要求区县或路名，全都会落空。
    # 要求同一行有住址语境词，避免把正文里的机构名一起糊掉。与安卓 9.2 同构。
    if _ADDR_LIVE_HINT.search(text):
        for m in RE_ADDR_PROV_CITY.finditer(text):
            s, e = _addr_tail(_trim_addr_prefix(text, m.start(), m.end()), m.end())
            if e - s < 4:
                continue
            add("address", s, e, text[s:e].rstrip(" ,，;；"), "省市兜底")

    # 9.3 邮编：只认「邮编/邮政编码」后面的 6 位数字，不碰普通 6 位金额/编号
    for m in RE_POSTCODE_LABEL.finditer(text):
        val = m.group(1)
        if len(set(val)) >= 2:
            add("postcode", m.start(1), m.end(1), val, "标签:邮编")

    # 10. 姓名：保留姓氏，只打码名字
    def _name_rect(s, e, keep):
        """姓名遮罩矩形：从姓氏末字的右边界到候选末字的右边界。

        OCR 漏字时（「某姓名」被认成「某姓名片段」）中间那个字在条目表里根本没有
        位置，按字符下标取框只能盖住后半截。用两端边界取区间，漏掉的字形落在
        区间内，一起被盖住。与安卓 Detector.addName 同构。
        """
        if entries is None:
            return None
        full = _span_rect(entries, s, e)
        if full is None:
            return None
        sur = _span_rect(entries, s + keep - 1, s + keep)
        if sur is not None and sur.x1 >= full.x1:
            # 姓氏已经是最后一个字（单名、或 OCR 只认出姓氏）：右边界退到
            # 「姓氏右边再给一个字宽」，别把框缩成零宽——零宽框画不出马赛克。
            full = full.__class__(full.x0, full.y0,
                                 max(full.x1, sur.x1 + (sur.x1 - sur.x0)),
                                 full.y1)
        cw0 = max(1.0, (full.x1 - full.x0) / max(1, e - s))
        # 表格里字号小、又压着表格线时，OCR 给出的每字框会比真实字形宽将近
        # 一倍、相邻两框还互相压着（某姓名：李 224~236、思 229~241、远 234~246，
        # 字距其实只有 7）。拿姓氏框的右沿 236 当起点，等于从「思」的中段开始
        # 遮，名字前两个字整个露在马赛克外面。框明显比字距宽时，改用按字距
        # 推算的姓氏右边界，起点就落在姓氏与名字之间。
        if sur is not None and (sur.x1 - sur.x0) > cw0 * 1.15:
            x0 = min(full.x1, full.x0 + cw0 * keep)
        else:
            x0 = full.x0 if sur is None else min(sur.x1, full.x1)
        x1 = full.x1
        # OCR 漏字/认错字时（「某姓名」读成「错读姓名」），候选末字的右边界只到
        # 「花」为止，真正的「栋」还在框外——用户看到的就是「只打码了中间
        # 那个字，最后一个字整个露着」。往右补到「姓氏之后这一串汉字」的末尾：
        # 姓名后面紧跟着的一定不是汉字（逗号、男、女、职务），所以把其后连续
        # 汉字全部算进姓名区间是安全的；再封顶三个字宽，防止整行没标点时吃太多。
        try:
            # 文字层每个字符都是完整的，不存在「末字被 OCR 截掉」的问题。
            # 只有 OCR 行才需要向右多吞几个连续汉字兜住漏字；文字层照做会把
            # 「某某等三人」里的「等三」一起糊掉（复核包 R-12.15-01）。
            for k in (range(s + keep, min(e + 4, len(entries))) if ocr else ()):
                it = entries[k]
                if not it or it[1] is None:
                    break
                ch = it[0]
                if not ch.strip():
                    continue          # CTC 在窄字之间会插空格，别在这里断
                if not _is_han(ch):
                    break
                x1 = max(x1, it[1].x1)
        except Exception:
            pass
        cw = max(4.0, (full.x1 - full.x0) / max(1, e - s))
        # 末字的右边界是 CTC 反推的，系统性偏里 1~3 pt，末字右沿的笔画常常
        # 整条露在马赛克外面。往右再放 0.18 个字宽——不到半个字，不会咬到
        # 后面的逗号，但足够盖住抗锯齿化的右沿。
        x1 = min(x1, x0 + cw * 3.2)
        if ocr:
            x1 += cw * 0.18
        return full.__class__(x0, full.y0, max(x1, x0 + cw), full.y1)

    def _name_rect_wide(s, e, keep, rov):
        """「连姓氏一起遮」用的矩形：把姓氏那一段并进来。

        不能拿「整串名字的包围盒」重算：右侧补字有封顶，左边界一移，
        封顶位置跟着移，末字右沿反而被裁掉——姓氏糊上了、名字尾巴露着。
        改成并集就只有「多盖」、不会「少盖」，两头都稳。
        """
        if rov is None or entries is None or keep <= 0:
            return rov
        sur = _span_rect(entries, s, s + keep)
        if sur is None:
            return rov
        return rov.__class__(min(rov.x0, sur.x0), min(rov.y0, sur.y0),
                             max(rov.x1, sur.x1), max(rov.y1, sur.y1))

    # 「角色词 + 一个姓」后面跟的不是汉字，说明 OCR 把名字吞成了乱码。
    # 只认这几个明确的自然人角色词，别的词后面出现单个姓不算。
    _STUB_ROLE = re.compile(
        r"(?:委托代理人|法定代理人|代理人|委托人|代表人|负责人|经办人|承办人|"
        r"诉讼代理人|辩护人|律师|报案人|报警人|举报人|控告人|申诉人|"
        r"申请人|被申请人|当事人|受害人|被害人|证人|见证人)$")

    # 角色词后面只剩一个姓、再往后是英数字——名字被 OCR 吞成乱码的典型形状。
    # 正常姓名后面不会紧跟字母数字，所以这条只在「确实坏掉」时才命中。
    _STUB_SCAN = re.compile(
        r"(?:委托代理人|法定代理人|代理人|委托人|代表人|负责人|经办人|承办人|"
        r"诉讼代理人|辩护人|律师|报案人|报警人|举报人|控告人|申诉人|"
        r"申请人|被申请人|当事人|受害人|被害人|证人|见证人)\s*[:：]?\s*"
        r"([\u4e00-\u9fa5])(?=[A-Za-z0-9])")

    # 角色词后面那个「单字姓」未必是人：公文里紧跟日期的介词「于」形状完全一样。
    # 「申请人于2026年10月12日注册」会被补遮成「申请人█026年」——既删了正文里的
    # 介词，灰块又压住年份首字（复核包 R-12.1-01，实测 4 处）。
    # 两道闸：① 单字是公文高频虚词；② 紧跟四位年份。名字被吞成乱码时后面是
    # 「YN-2026…」这类字母串，两道闸都不会拦，真漏打照样补。
    _STUB_NOT_NAME = set("于在向从由为和与及经据按对让使被将把以至就因则并而或如之其此该"
                         "各每某未无有是的着了过")

    def _surname_stub(s, e, cand):
        """角色词后只认出一个姓、名字被 OCR 吞成乱码时，补遮两个字宽。

        扫描件把「当事人委托代理人某姓名」读成「…委托代理人某YN-2026…」：
        姓名只剩一个姓字，下面要求 2~4 个汉字，整条判无效，「某姓名」两个字
        就原样留在纸上（复核包里的实证）。这里只在「前面是明确的自然人角色
        词 + 当前只有一个姓 + 紧跟的下一个字符不是汉字」时补一块矩形，盖住
        「这个姓 + 一个字宽」。字母数字不会是姓名的后半截，不会误伤正文。
        """
        if len(cand) != 1 or cand not in SURNAME_1:
            return
        if cand in _STUB_NOT_NAME:
            return                      # 介词/连词，不是姓名
        if re.match(r"(?:19|20)[0-9]{2}", text[e:e + 4]):
            return                      # 紧跟年份：这是「X于 2026 年」的日期句
        if s <= 0 or not _STUB_ROLE.search(text[max(0, s - 6):s]):
            return
        if e < len(text) and _is_han(text[e]):
            return                      # 后面还有汉字，交给常规规则判
        r0 = _span_rect(entries, s, e) if entries is not None else None
        if r0 is None:
            return
        w = max(4.0, r0.x1 - r0.x0)
        r = r0.__class__(r0.x0, r0.y0, r0.x1 + w, r0.y1)
        n0 = len(found)
        add("name", s, e, cand, "角色后单字姓·补遮", r)
        if len(found) > n0 and found[-1].get("type") == "name":
            # 名字后半截本来就是瞎猜的，勾「姓氏也打码」时不用再扩，两块同框。
            found[-1]["rectFull"] = r
            found[-1]["nameKeep"] = 0
            found[-1]["nameAll"] = cand

    def add_name(s, e, cand, ctx="weak"):
        cand = (cand or "").strip()
        # 「张伟先生」「李静女士」：称谓不是姓名的一部分，先剥掉再判形状。
        # 不剥的话末字落在「生/士」上，四字还会被截成「张伟先」。
        tail = re.search(r"(?:先生|女士|同学|老师|同志|经理|总监|主任|科长|处长|律师)$", cand)
        if tail and len(cand) - len(tail.group(0)) >= 2:
            cand = cand[:tail.start()]
            e -= len(tail.group(0))
        # 「派件员:某派件员工号8823」这类行，标签值会把后面的字段名一起吃进来，
        # 在第一个字段名处截断，否则整个名字都判不合法、直接漏掉。
        for w in _NAME_CUT:
            k = cand.find(w)
            if k > 0:
                e -= len(cand) - k
                cand = cand[:k]
                break
        while cand and cand[-1] in _PUNCT:
            cand = cand[:-1]
            e -= 1
        # 汉字姓名最多四字，而四字几乎只出现在复姓（欧阳/司马/上官…）里。
        # 单姓开头的四字串多半是「王建国买」「解除合同」这类把动词、名词
        # 一起吃进来的假名；以虚词/动词收尾的也不是姓名（「陈志远与」
        # 「马春梅上」「陈述」）。
        # 这里是**截尾**而不是整条丢弃：整条丢掉等于「马春梅上述…」这种常见
        # 写法一个名字都不打，宁可留下干净的三字。
        while len(cand) > 2 and cand[-1] in _NAME_TAIL_STOP:
            cand = cand[:-1]
            e -= 1
        if len(cand) == 4 and cand[:2] not in COMPOUND_SURNAME:
            cand = cand[:3]
            e -= 1
        # ctx="strong"：字段名强到不需要姓氏表背书（扫描件会把「王建国」认成
        # 「主建国」，「主」不在姓氏表里）。只放开首字这一条，L1 黑名单与
        # L2 末字约束一条都不放——否则「申请人：示例市示例大酒店」会把整段
        # 单位名当人名糊掉。
        if not _name_ok(cand, ctx):
            _surname_stub(s, e, cand)
            return
        keep = 2 if (len(cand) >= 3 and cand[:2] in COMPOUND_SURNAME) else 1
        if len(cand) - keep < 1:
            return
        # 遮罩范围用「姓氏末字的右边界 → 候选末字的右边界」，而不是「姓氏之后
        # 第一个字的左边界」。OCR 漏字时（「某姓名」被认成「某姓名片段」）中间那个字
        # 在条目表里根本没有位置，按字符下标取框就只能盖住后半截，「利」整个
        # 露在外面。用两端的边界值取区间，漏掉的字形落在区间内，一起被盖住。
        rov = _name_rect(s, e, keep)
        # 连姓氏一起打码用的备用矩形：识别期就算好一起带出去。
        # 用户在界面上勾「姓氏也打码」时只是把 rect 换成 rectFull，
        # 不需要重新识别、也不需要重新 OCR——换框是纯几何动作。
        rov_full = _name_rect_wide(s, e, keep, rov)
        _n0 = len(found)
        add("name", s + keep, e, cand, "保留姓氏:%s" % cand[:keep], rov)
        if len(found) > _n0 and found[-1].get("type") == "name":
            found[-1]["rectFull"] = rov_full
            found[-1]["nameKeep"] = keep
            found[-1]["nameAll"] = cand

    # 角色词 + 单个姓 + 英数字：名字被 OCR 吞掉，靠角色词硬锚点补遮
    for m in _STUB_SCAN.finditer(text):
        _surname_stub(m.start(1), m.end(1), m.group(1))

    for rx in (RE_NAME_LABEL, RE_NAME_LABEL_CUT, RE_NAME_SIGN, RE_NAME_SELF, RE_NAME_ROLE,
               RE_NAME_BEFORE_LAWYER, RE_NAME_LAWYER_BARE):
        for m in rx.finditer(text):
            # 扫描件会把长标签的尾巴再吐一次：「被保险人:险人:某姓名」——OCR 把
            # 标签末两字又输出一遍、还补了个冒号。正则于是把「险人」当成字段值，
            # 真名「某姓名」反倒漏掉（一边误伤标签、一边泄漏真名）。若捕获段
            # 正好是前面那个标签自己的结尾，就跳过它，从下一个冒号之后取值。
            vs = m.start(1)
            ve = m.end(1)
            echo = _RE_LABEL_ECHO.match(text, vs)
            if echo and re.sub(r"[^\u4e00-\u9fa5]", "", text[m.start(0):vs]).endswith(echo.group(1)):
                vs, ve = echo.start(2), echo.end(2)
            s, e = _clip_value(text, vs)
            cand = text[s:e]
            if not _name_ok(cand.strip(), "weak"):
                s, e = vs, ve
                cand = text[s:e]
            # 匹配段里带冒号/逗号分隔符的，说明前面是明确的字段名，可放宽姓氏校验
            loose = bool(re.search(r"[:：,，、]", text[m.start(0):vs]))
            # 「本所 X 律师」「X 律师」后面紧跟的就是「律师」二字，右侧是硬锚点，
            # 不靠冒号也成立。律所落款那一行 OCR 常把「王」认成「年」，实测
            # 「王振华律师」读成「年振华律师」→ 整条姓名漏打，页尾签名区只靠
            # 旁边的证号/电话框"顺带"盖住，换排版就露（复核包 R-12.1-03）。
            # 只对这组句式放开首字，长度与末字约束一条不放。
            if rx in (RE_NAME_BEFORE_LAWYER, RE_NAME_LAWYER_BARE) and len(cand) <= 3:
                loose = True
            # loose 只为「姓氏被 OCR 认错」（主建国 / 关建国）放开姓氏表校验，
            # 不能连长度和机构尾字一起放开：否则「申请人：示例市示例大酒店」
            # 会把整段单位名当人名糊掉。四字以上、或末字是机构/地名尾字的，
            # 无论有没有冒号都不是个人姓名。
            if loose and (len(cand) > 3 or (cand and cand[-1] in NAME_TAIL_BAD)):
                loose = False
            add_name(s, e, cand, "strong" if loose else "weak")
    # 10.0 称谓「X先生 / X女士」：右侧称谓是硬锚点，姓名从锚点左侧按姓氏表回取。
    #     原来的写法是 `([\u4e00-\u9fa5·]{2,4})(?=先生|…)`，左侧没有边界，
    #     于是「接受李思远先生」会从「受」起算、贪婪取满 4 字，得到「受李思远」，
    #     姓氏校验不通过就整条丢弃；而匹配位置已经越过「先生」，正确的「李思远」
    #     不再有机会被匹配。实测这正是叙述句姓名漏打的真实成因（不是句式不足）。
    #     改用 _name_left_of：以称谓为锚点向左按姓氏表回取，首字必须是姓氏，
    #     「受李思远」取不到姓氏就退一个字，「李思远」通过——边界问题一并解决。
    for m in RE_NAME_HONOR.finditer(text):
        got = _name_left_of(text, m.end(1), 4)
        if got:
            s, e, cand = got
            add_name(s, e, cand)

    def _add_name_rect(s, e, keep, cand, note):
        """结构锚点取名用：插入命中，并把「连姓氏一起遮」的备用矩形一并记上。

        备用矩形在识别期一次算好，界面上勾「姓氏也打码」时只换框、
        不重新识别，所以点一下就是即时生效的。
        """
        r = _name_rect(s, e, keep)
        alt = _name_rect_wide(s, e, keep, r)
        n0 = len(found)
        add("name", s + keep, e, cand, note % cand[:keep], r)
        if len(found) > n0 and found[-1].get("type") == "name":
            found[-1]["rectFull"] = alt
            found[-1]["nameKeep"] = keep
            found[-1]["nameAll"] = cand

    # 10.1 结构锚点取名：整段标签被 OCR 认错时，靠右侧结构反推姓名
    for m in RE_ANCHOR_GENDER.finditer(text):
        got = _name_left_of(text, m.start(), 4)
        if got:
            s, e, cand = got
            keep = 2 if (len(cand) >= 3 and cand[:2] in COMPOUND_SURNAME) else 1
            if len(cand) - keep >= 1:
                _add_name_rect(s, e, keep, cand, "锚点·性别出生 保留姓氏:%s")
    for m in RE_ANCHOR_ID.finditer(text):
        got = _name_left_of(text, m.start(), 4)
        # 左侧必须是冒号（「证人：王秀兰，公民身份证号码」），否则容易把
        # 正文里的「本人，身份证号…」前面那截形容词当成姓名
        if got and got[0] > 0 and text[got[0] - 1] in ":：":
            s, e, cand = got
            keep = 2 if (len(cand) >= 3 and cand[:2] in COMPOUND_SURNAME) else 1
            if len(cand) - keep >= 1:
                _add_name_rect(s, e, keep, cand, "锚点·身份证 保留姓氏:%s")
    # 10.2 行尾「员：姓名」：长标签被 OCR 吃成单个残字
    for m in RE_NAME_TAIL_COLON.finditer(text):
        add_name(m.start(1), m.end(1), m.group(1), "strong")

    # 11. 完全无提示的人名
    #    11a 叙述文本通用规则：姓氏 + 名字常用字（覆盖 2 字、3 字、复姓 4 字）
    for (s, e, cand) in _scan_names_prose(text):
        keep = 2 if (len(cand) >= 3 and cand[:2] in COMPOUND_SURNAME) else 1
        if len(cand) - keep < 1:
            continue
        _add_name_rect(s, e, keep, cand, "叙述·保留姓氏:%s")
    #    11b 老的动词白名单规则，作为补充（末字/黑名单判断统一在 _name_ok 里）
    for m in RE_NAME_BARE.finditer(text):
        add_name(m.start(1), m.end(1), m.group(1))

    #    11c 住址尾部兜底：「…某省某市住址」被认成「…住小工」这类，省名整段
    #    糊掉，省市级规则全部落空，住址一位都不打。同行已经确认有姓名时，「住」
    #    之后到行末整段都当住址遮掉——字符框按整段宽度铺，即使只认出两三个字，
    #    覆盖范围也是整段，真正的「某省某市」跟着被盖住。排除「居住」这种复合词。
    if any(x["type"] == "name" for x in found):
        i = text.find("住")
        if i >= 0 and (i == 0 or text[i - 1] != "居") and 2 <= len(text) - i - 1 <= 12:
            # 范围取「同行姓名块的右边界 → 行尾」：OCR 把「某省某市住址」认成
            # 「住小工」时，单个字的框未必压在真正的字形上，用整段区间才不会
            # 留下半截。
            nm = max((x["rect"].x1 for x in found
                      if x["type"] == "name" and x["rect"] is not None), default=None)
            band = _span_rect(entries, 0, len(text)) if entries is not None else None
            if band is not None:
                x0 = band.x0 if nm is None else min(nm, band.x1)
                add("address", i + 1, len(text), None, "住址尾部兜底",
                    band.__class__(x0, band.y0, band.x1, band.y1))

    # 12. 人名枚举：「王欣、龚宇、姚玲三个人一起到了现场」
    for m in RE_NAME_LIST.finditer(text):
        parts = m.group(1).split("、")
        # 枚举末尾容易把量词吃进来（「姚玲三」），先削掉
        if parts and len(parts[-1]) == 3 and parts[-1][2] in "个人名位两三四五六七八九十几十多余":
            parts[-1] = parts[-1][:2]
        ok = [p for p in parts if _looks_name(p)]
        if len(ok) < 2 or len(ok) < len(parts):
            continue
        pos = m.start(1)
        for p in parts:
            idx = text.find(p, pos)
            if idx >= 0:
                add_name(idx, idx + len(p), p)
                pos = idx + len(p)

    # 13. 并列人名：「张三和李四都到了」
    for m in RE_NAME_CONJ.finditer(text):
        a, b = m.group(1), m.group(2)
        if _looks_name(a) and _looks_name(b):
            add_name(m.start(1), m.end(1), a)
            add_name(m.start(2), m.end(2), b)

    # 14. 带引入语的人名：「同行的金悦在旁边核对清单」
    for m in RE_NAME_CTX.finditer(text):
        cand = m.group(1)
        if cand in NAME_STOP or not _looks_name(cand):
            continue
        add_name(m.start(1), m.end(1), cand)

    # 15. 角色词 + 姓名 + 为/系/担任（强人物槽位，允许两字词形姓名）
    for m in RE_NAME_ROLE_AS.finditer(text):
        add_name(m.start(1), m.end(1), m.group(1), "strong")

    # 16. 个体工商户字号里的姓名：王强石材、李静建材
    for m in RE_NAME_BIZ.finditer(text):
        add_name(m.start(1), m.end(1), m.group(1), "weak")

    return found


# ---------------------------------------------------------------------------
# 文档级检测
# ---------------------------------------------------------------------------

def _to_page_rect(r, page):
    if page.rotation:
        return (r * page.rotation_matrix).normalize()
    return r


# ---------------------------------------------------------------------------
# 表单域（AcroForm）：真实表单类 PDF 里大量字段值存在这里，
# 普通打码（redact）动不了它，必须单独清理，否则文字会原样留在成品里。
# ---------------------------------------------------------------------------

_W_LABELS = [
    ("birth", r"出生|生日|DOB|birth"),
    ("idcard", r"身份|证件|证\s*号|ID\s*No|idcard|\bid\b"),
    ("bankcard", r"卡\s*号|账\s*号|账户|开户|bank|card|account"),
    ("phone", r"手机|电话|联系方式|mobile|phone|tel"),
    ("email", r"邮箱|邮件|e-?mail|mail"),
    ("address", r"地址|住址|address|addr"),
    ("name", r"姓名|名字|人员|客户|申请人|本人|员工|职工|name"),
]
_W_LABEL_RX = [(k, re.compile(p, re.I)) for k, p in _W_LABELS]


def _widget_label(page, rect):
    """取表单域「左侧 / 上方」最近的文字，用来判断这个字段装的是什么"""
    try:
        blocks = page.get_text("blocks")
    except Exception:
        return ""
    parts = []
    for b in blocks:
        try:
            x0, y0, x1, y1, txt = b[0], b[1], b[2], b[3], b[4]
        except Exception:
            continue
        if not str(txt).strip():
            continue
        cy = (y0 + y1) / 2.0
        if x1 <= rect.x0 + 3 and rect.y0 - 8 <= cy <= rect.y1 + 8 and rect.x0 - x1 < 300:
            parts.append(str(txt))
        elif y1 <= rect.y0 + 2 and rect.y0 - y1 < 70 and \
                abs((x0 + x1) / 2.0 - (rect.x0 + rect.x1) / 2.0) < rect.width / 2.0 + 80:
            parts.append(str(txt))
    return " ".join(parts)[:200]


def _classify_value(v, hint):
    """先靠号码自身的结构判定，结构不明时再看字段名/旁边标签"""
    v = (v or "").strip()
    if not v:
        return None
    flat = v.replace(" ", "")
    if re.fullmatch(r"[0-9]{17}[0-9Xx]", flat) and (_id18_ok(flat) or _id_plausible(flat)):
        return "idcard"
    if RE_EMAIL.fullmatch(flat):
        return "email"
    if re.fullmatch(r"1[3-9][0-9]{9}", flat):
        return "phone"
    if re.fullmatch(r"[0-9]{16,19}", flat) and (_luhn_ok(flat) or not hint):
        return "bankcard"
    if re.fullmatch(r"0[0-9]{2,3}-?[0-9]{7,8}", flat):
        return "tel"
    if re.fullmatch(r"[0-9]{4}\s*[年\-/\.]\s*[0-9]{1,2}\s*[月\-/\.]\s*[0-9]{1,2}\s*日?", v):
        return "birth" if re.search(r"出生|生日|DOB|birth", hint, re.I) else None
    if RE_ADDR_FREE.fullmatch(flat) or (re.search(r"路|街|区|县|省|市", flat) and len(flat) >= 8):
        if re.search(r"地址|住址|address|addr", hint, re.I):
            return "address"
    if 2 <= len(flat) <= 4 and _looks_name(flat) and re.search(r"姓名|名字|人员|客户|申请人|本人|员工|职工|name", hint, re.I):
        return "name"
    if re.fullmatch(r"[0-9]{15,18}", flat) and re.search(r"身份|证件|证\s*号", hint, re.I):
        return "idcard"
    return None


def scan_widgets(page, pno):
    """把表单域里填的值也纳入检测。返回 findings 列表。"""
    out = []
    try:
        widgets = list(page.widgets())
    except Exception:
        return out
    for w in widgets:
        try:
            val = w.field_value
        except Exception:
            continue
        if not isinstance(val, str) or not val.strip():
            continue
        try:
            rect = Rect(w.rect)
        except Exception:
            continue
        if rect.is_empty or rect.width < 2 or rect.height < 2:
            continue
        hint = " ".join([str(getattr(w, "field_name", "") or ""), _widget_label(page, rect)])
        kind = _classify_value(val.strip(), hint)
        if not kind:
            continue
        out.append({"type": kind, "text": val.strip(), "rect": rect, "page": pno,
                    "note": "表单域·字段名:%s" % (getattr(w, "field_name", "") or "")})
    return out


def _line_box(entries):
    rs = [r for _, r in entries if r is not None]
    if not rs:
        return None
    b = rs[0]
    for r in rs[1:]:
        b = b | r
    return b


def _header_cols(page_lines, headers):
    """找出表头写着 headers 里任一词的那一列的横向区间。

    真实表单最常见的情况：表头写着「姓名 / 性别 / 人员」，
    下方数据行里却完全没有关键字。这时只能靠列对齐来判定。
    """
    cols = []
    for text, entries in page_lines:
        # 「当事人 :某某」是字段行，不是表格表头。带冒号的行若当表头，
        # 这一列下方所有正文都会被误当姓名（复核包 R-12.15-12「文书退」）。
        if ":" in text or "：" in text:
            continue
        box = _line_box(entries)
        if box is None:
            continue
        hdr = []
        for h in headers:
            i = 0
            while True:
                j = text.find(h, i)
                if j < 0:
                    break
                i = j + len(h)
                left = text[j - 1] if j > 0 else ""
                right = text[j + len(h)] if j + len(h) < len(text) else ""
                if left and "\u4e00" <= left <= "\u9fa5":
                    continue
                if right and "\u4e00" <= right <= "\u9fa5":
                    continue
                r = _span_rect(entries, j, j + len(h))
                if r is not None:
                    hdr.append(r.x0)
        if not hdr:
            continue
        starts = []
        for m in RE_ANY_LABEL.finditer(text):
            r = _span_rect(entries, m.start(), m.end())
            if r is not None:
                starts.append(r.x0)
        starts = sorted(set(starts))
        for x0 in hdr:
            right = [s for s in starts if s > x0 + 2]
            x1 = (min(right) - 3) if right else (x0 + box.width * 0.25)
            cols.append((x0 - 8, max(x1, x0 + 10), box.y1))
    return cols


def _name_columns(page_lines):
    return _header_cols(page_lines, NAME_COL_HEADERS)


def _cell_chars(entries, cx0, cx1, hy):
    out = []
    for ch, r in entries:
        if r is None or r.y0 < hy - 1:
            continue
        if cx0 <= (r.x0 + r.x1) / 2.0 <= cx1:
            out.append((ch, r))
    return out


def _scan_gender_columns(page_lines, pno):
    """表头写「性别」，单元格里只有一个「男 / 女」"""
    cols = _header_cols(page_lines, ["性别", "性 别"])
    if not cols:
        return []
    out = []
    for text, entries in page_lines:
        for (cx0, cx1, hy) in cols:
            cand = _cell_chars(entries, cx0, cx1, hy)
            s = "".join(c[0] for c in cand).strip()
            if s in ("男", "女") and cand:
                ch, r = cand[0]
                out.append({"type": "gender", "text": s, "rect": r, "page": pno,
                            "note": "表头列"})
    return out


def _scan_name_columns(page_lines, pno):
    """按「姓名列」把列下方的短中文名识别成姓名"""
    cols = _name_columns(page_lines)
    if not cols:
        return []
    out = []
    for text, entries in page_lines:
        for (cx0, cx1, hy) in cols:
            cand = _cell_chars(entries, cx0, cx1, hy)
            if not cand:
                continue
            s = "".join(c[0] for c in cand).strip().strip(_PUNCT)
            if not (2 <= len(s) <= 4) or not _looks_name(s):
                continue
            keep = 2 if (len(s) >= 3 and s[:2] in COMPOUND_SURNAME) else 1
            if len(s) - keep < 1:
                continue
            masked = cand[keep:]
            rect = masked[0][1]
            for c in masked[1:]:
                rect = rect | c[1]
            out.append({"type": "name", "text": s, "rect": rect, "page": pno,
                        "note": "表头列·保留姓氏:%s" % s[:keep]})
    return out


def _spread_confirmed_names(doc, findings):
    """已确认的姓名，在全文其它位置独立出现时同样打码。

    否则「表格里认出来了、正文叙述里又裸奔一次」这种真实场景会漏。
    """
    names = {}
    for f in findings:
        if f["type"] == "name" and f.get("text"):
            names[f["text"]] = True
    if not names:
        return findings
    extra = []
    for pno in range(doc.page_count):
        for text, entries in _visual_lines(doc[pno]):
            for nm in names:
                start = 0
                while True:
                    i = text.find(nm, start)
                    if i < 0:
                        break
                    start = i + 1
                    befor = text[i - 1] if i > 0 else ""
                    aftr = text[i + len(nm)] if i + len(nm) < len(text) else ""
                    # 已确认是人名，只要任一侧不是「实词汉字」就认。
                    # 两侧都是汉字时，只有它们属于「的/是/和/与/在…」这类虚词才认，
                    # 否则可能是更长词语的一部分（如「江苏」嵌在「江苏省」里）。
                    soft = "的是了和与跟由对把被让给从在、，。；："
                    left_ok = ((not befor) or not ("\u4e00" <= befor <= "\u9fa5")
                               or befor in soft or befor in LEFT_SOFT_CHARS)
                    if not left_ok and i >= 2 and text[i - 2:i] in LEFT_SOFT_WORDS:
                        left_ok = True
                    right_ok = ((not aftr) or not ("\u4e00" <= aftr <= "\u9fa5")
                                or aftr in soft or aftr in RIGHT_PRED)
                    if not (left_ok or right_ok):
                        continue
                    keep = 2 if (len(nm) >= 3 and nm[:2] in COMPOUND_SURNAME) else 1
                    r = _span_rect(entries, i + keep, i + len(nm))
                    if r is None:
                        continue
                    extra.append({"type": "name", "text": nm, "rect": r,
                                  "page": pno, "note": "同名扩散:%s" % nm[:keep]})
    if not extra:
        return findings
    for f in extra:
        f["rect"] = _to_page_rect(f["rect"], doc[f["page"]])
    return findings + extra


def _scan_birth_across_lines(lines, pno):
    """「1996年3月24日出 / 生，女」——「出生」被换行拆开时，逐行扫描会整条漏掉。

    这里检查相邻两行：上一行以日期结尾、下一行以「生」开头，就按出生日期处理。
    """
    out = []
    for i in range(len(lines) - 1):
        t1, e1 = lines[i]
        t2raw, e2 = lines[i + 1]
        t2 = t2raw.lstrip()
        body = t1.rstrip()
        # 第一种：日期完整、出生词被换行拆开（「…日」+「出生，」/「…日出」+「生，」）
        if t2.startswith("生") or t2.startswith("出生"):
            m = re.search(r"(%s)\s*出?$" % DATE_BODY, body)
            if m:
                s, e = m.start(1), m.end(1)
                r = _span_rect(e1, s, e)
                if r is not None:
                    out.append({"type": "birth", "text": m.group(1), "rect": r, "page": pno,
                                "note": "跨行:出生"})
                continue
        # 第二种：日期自己被折行拆开（「…1983年8月」+「10日生」）。
        # 窄栏表格和手写笔录里很常见；旧规则要求日期完整，整条生日就漏了。
        mb = re.match(r"\s*([0-9]{1,2}\s*日?\s*(?:出生|生(?!\s*效|产|育|成|还|活)))", t2raw)
        if not mb:
            continue
        md = re.search(r"((?:19|20)?[0-9]{2}\s*[年\-/\.]\s*[0-9]{1,2}\s*[月\-/\.]?)$", body)
        if not md:
            continue
        # 只有「年+月」这种明确是日期的前半截才认，避免「第8条」「3月」
        if not re.search(r"年", md.group(1)):
            continue
        r1 = _span_rect(e1, md.start(1), md.end(1))
        r2 = _span_rect(e2, mb.start(1), mb.end(1))
        if r1 is None or r2 is None:
            continue
        out.append({"type": "birth", "text": md.group(1), "rect": r1, "page": pno,
                    "note": "跨行:日期前半"})
        out.append({"type": "birth", "text": mb.group(1), "rect": r2, "page": pno,
                    "note": "跨行:日期后半"})
    return out


def _scan_names_suspect(doc, findings):
    """兜底：列出「像人名但证据不够」的候选，交给用户勾选。

    规则：首字是姓氏、后面 1~2 字全是名字常用字、左边是标点/行首，
    但后面跟的字不在「谓语字表」里（所以自动规则不敢直接打码）。
    再要求这个候选在全文中出现 ≥2 次——同一个「姓+名用字」反复出现，
    基本可以确定是个人名，而不是偶然撞上的普通词。
    """
    taken = {}
    for f in findings:
        if f["type"] == "name":
            taken[f["text"]] = True

    cand = {}   # text -> [(page, rect)]
    for pno in range(doc.page_count):
        page = doc[pno]
        for text, entries in _visual_lines(page):
            n = len(text)
            p = 0
            while p < n - 1:
                ch = text[p]
                if not _is_han(ch):
                    p += 1
                    continue
                if p > 0:
                    prev = text[p - 1]
                    if _is_han(prev) and prev not in LEFT_HARD and prev not in LEFT_SOFT_CHARS:
                        p += 1
                        continue
                sur = 0
                if p + 1 < n and text[p:p + 2] in COMPOUND_SURNAME:
                    sur = 2
                elif ch in SURNAME_1:
                    sur = 1
                if not sur:
                    p += 1
                    continue
                hit = None
                for g in (2, 1):
                    q = p + sur + g
                    if q > n:
                        continue
                    given = text[p + sur:q]
                    if not given or any(c not in GIVEN_CHARS for c in given):
                        continue
                    cand_full = text[p:q]
                    if not _name_ok(cand_full, "weak"):
                        continue
                    # 已经自动打码过的，不用再列
                    if cand_full in taken:
                        hit = (p, q, cand_full)
                        break
                    # 右侧必须是「句子还能往下走」的边界，否则多半是更长词语的一部分
                    if q < n:
                        nxt = text[q]
                        if _is_han(nxt) and (nxt in GIVEN_CHARS or nxt in RIGHT_PRED):
                            continue
                    hit = (p, q, cand_full)
                    break
                if hit:
                    # 只遮名字，姓氏留给用户看
                    r = _span_rect(entries, hit[0] + sur, hit[1])
                    if r is not None and r.width * r.height > 0.5:
                        cand.setdefault(hit[2], []).append((pno, r))
                    p = hit[1]
                else:
                    p += 1

    out = []
    for nm, lst in cand.items():
        if len(lst) < 2 or nm in taken:
            continue
        keep = 2 if (len(nm) >= 3 and nm[:2] in COMPOUND_SURNAME) else 1
        if len(nm) - keep < 1:
            continue
        for (pno, r) in lst:
            out.append({"type": "name", "text": nm, "rect": r, "page": pno,
                        "note": "疑似·保留姓氏:%s" % nm[:keep], "suspect": True})
    return out


_OCR_ENGINE = None
_OCR_TRIED = False

# 最近一次 detect() 的 OCR 情况：哪几页走了 OCR、花了多久。
# 界面上要如实告诉用户「这页是扫描件，已经用本地 OCR 识别过了」。
LAST_OCR = {"pages": [], "secs": 0.0, "used": False}


def ocr_engine():
    """懒加载 OCR 引擎；不可用时返回 None，程序照常按文字层工作"""
    global _OCR_ENGINE, _OCR_TRIED
    if _OCR_TRIED:
        return _OCR_ENGINE
    _OCR_TRIED = True
    if os.environ.get("PDFMASK_NO_OCR"):
        return None
    try:
        import pdfmask_ocr as _o
        if _o.available():
            _OCR_ENGINE = _o.OcrEngine.get()
    except Exception:
        _OCR_ENGINE = None
    return _OCR_ENGINE


# ---------------------------------------------------------------------------
# 处理任务：进度上报 + 暂停 / 停止
# ---------------------------------------------------------------------------
#
# 以前打开文件只在页面上盖一层「正在识别敏感信息…」的文字，用户既看不出
# 在干什么、也不知道还剩多久，更没法中途停下。这里把「一页一页往前推」的
# 过程抽成一个可查询的小状态机：
#
#   - 工作线程（HTTP 处理线程）在处理过程中不断调 report() 更新页码与比例；
#   - 界面每 250ms 拉一次 /api/job，画两条进度条（当前页 / 整个文件）；
#   - 点「暂停」把 paused 置真，工作线程在**页与页之间**的安全点原地等；
#   - 点「停止」抛 JobCancelled，一路冒到接口层，返回「已停止」。
#
# 只在页边界生效：不去打断 pymupdf / onnxruntime 的 native 调用，
# 停下来时不会留下半页的错误状态。

class JobCancelled(Exception):
    """用户点了「停止」。"""


class Job:
    def __init__(self, kind="scan", title="正在处理…", title_en=""):
        self.lock = threading.Lock()
        self.active = True
        self.paused = False
        self.stopped = False
        self.kind = kind          # scan / mask
        self.title = title
        self.title_en = title_en or title
        self.note = ""
        self.page = 0             # 当前页（1 起）
        self.pages = 0
        self.page_frac = 0.0
        self.overall = 0.0
        self._ev = threading.Event()

    # ---- 状态查询（给 /api/job）----------------------------------------
    def status(self):
        with self.lock:
            return {
                "active": self.active,
                "paused": self.paused,
                "kind": self.kind,
                "title": self.title,
                "titleEn": self.title_en,
                "note": self.note,
                "page": self.page,
                "pages": self.pages,
                "pageFrac": round(self.page_frac, 4),
                "overall": round(self.overall, 4),
            }

    # ---- 控制（暂停 / 继续 / 停止）-------------------------------------
    def pause(self):
        with self.lock:
            if not self.stopped:
                self.paused = True

    def resume(self):
        with self.lock:
            if not self.stopped:
                self.paused = False
        self._ev.set()

    def stop(self):
        with self.lock:
            self.stopped = True
            self.paused = False
            self.active = False
        self._ev.set()

    def finish(self):
        with self.lock:
            self.active = False
            self.paused = False
        self._ev.set()

    def checkpoint(self):
        """安全点：暂停则原地等，停止则抛 JobCancelled。"""
        while True:
            with self.lock:
                if self.stopped:
                    raise JobCancelled()
                if not self.paused:
                    return
            self._ev.wait(0.1)
            self._ev.clear()

    # ---- 进度上报 -------------------------------------------------------
    def begin_page(self, page1, pages, title=None, note=None):
        with self.lock:
            self.page = max(1, int(page1))
            self.pages = max(0, int(pages))
            self.page_frac = 0.0
            if title is not None:
                self.title = title
                self.title_en = title
            if note is not None:
                self.note = note

    def report(self, frac=None, overall=None):
        """更新当前页比例；总进度默认由「已完成页数 + 本页比例」推算。"""
        with self.lock:
            if frac is not None:
                self.page_frac = min(1.0, max(0.0, float(frac)))
            if overall is not None:
                self.overall = min(1.0, max(0.0, float(overall)))
            elif self.pages > 0:
                self.overall = min(
                    1.0, max(0.0, (self.page - 1 + self.page_frac) / self.pages))


JOB = None
JOB_LOCK = threading.Lock()


def job_new(kind, title, title_en=""):
    global JOB
    j = Job(kind, title, title_en)
    with JOB_LOCK:
        JOB = j
    return j


def job_current():
    with JOB_LOCK:
        return JOB


def detect(doc, only_pages=None, use_ocr=True, job=None):
    doc = as_doc(doc)          # 允许调用方直接传底层 Document
    eng = ocr_engine() if use_ocr else None
    LAST_OCR["pages"] = []
    LAST_OCR["secs"] = 0.0
    LAST_OCR["used"] = False
    findings = []
    total = doc.page_count
    for pno in range(doc.page_count):
        if only_pages is not None and pno not in only_pages:
            continue
        if job is not None:
            job.checkpoint()
            job.begin_page(pno + 1, total)
        page = doc[pno]
        lines = _visual_lines(page)
        if job is not None:
            job.report(0.12)
        # 没有文字层（扫描件 / 拍照件 / 纯图片页）时，用 OCR 补出「文字 + 每字矩形」，
        # 后面的识别规则完全复用 —— 打码只吃矩形，不关心矩形是谁给的
        ocr_from = len(lines)
        if eng is not None:
            try:
                import pdfmask_ocr as _o
                if _o.needs_ocr(page):
                    _t0 = time.time()
                    # OCR 内部按「渲染 → 检测 → 逐行识别」报比例，映射到本页 0.12~0.85
                    got = eng.page_lines(
                        page,
                        on_stage=(lambda f: job.report(0.12 + 0.73 * f)) if job else None)
                    LAST_OCR["secs"] += time.time() - _t0
                    if got:
                        lines = lines + got
                        LAST_OCR["pages"].append(pno)
                        LAST_OCR["used"] = True
            except Exception:
                pass
        for i, (text, entries) in enumerate(lines):
            is_ocr = i >= ocr_from
            line_findings = _scan_line(text, entries, pno, ocr=is_ocr)
            for f in line_findings:
                # OCR 给的矩形本来就在显示坐标系里，不用再转一次
                f["rect"] = Rect(f["rect"]) if is_ocr else _to_page_rect(f["rect"], page)
                if is_ocr:
                    f["src"] = "ocr"
                findings.append(f)
            # 地址折行：本行的地址若有顶到行尾的，把下一行开头那截地址也打上
            if i + 1 < len(lines) and entries:
                tail = entries[-1][1]
                touched = tail is not None and any(
                    f["type"] == "address" and f["rect"].x1 >= tail.x1 - 2
                    for f in line_findings)
                if touched:
                    nxt_text, nxt_entries = lines[i + 1]
                    seg = _addr_continuation(nxt_text, nxt_entries)
                    if seg:
                        got = _span_rect_contig(nxt_entries, 0, len(seg))
                        if got is not None:
                            r, n = got
                            r = Rect(r)
                            if not is_ocr:
                                r = _to_page_rect(r, page)
                            findings.append({
                                "type": "address", "text": seg[:n].strip(), "rect": r,
                                "page": pno, "note": "跨行承接",
                                "src": "ocr" if is_ocr else "text"})
                            line_findings.append(findings[-1])
            # 地址折行（前半截无门牌、后半截从行政区中段开始）：
            # 「…，住示例省示例 / 市示例区示例北路429-2-4-11」这类写法，
            # 前半截单行规则不认，也不会触发上面的「顶到行尾」分支，
            # 整条住址会原样留下。这里专门配一次对。文字层与 OCR 行都适用，
            # 不能挂在 is_ocr 分支里——否则有文字层（没走 OCR）的页面永远配不上。
            if i + 1 < len(lines):
                nxt_text, nxt_entries = lines[i + 1]
                # 姓名折行：「指派本 / 所某姓名律师」，两行各看一半都不成立
                nm = _name_across_lines(text, entries, nxt_text, nxt_entries)
                if nm is not None:
                    if not is_ocr:
                        nm["rect"] = _to_page_rect(nm["rect"], page)
                        if nm.get("rectFull") is not None:
                            nm["rectFull"] = _to_page_rect(nm["rectFull"], page)
                    else:
                        nm["src"] = "ocr"
                    nm["page"] = pno
                    findings.append(nm)
                    line_findings.append(nm)
                for extra in _addr_wrap_findings(
                        text, entries, nxt_text, nxt_entries, pno):
                    if any(f["type"] == "address" and f["text"] == extra["text"]
                           for f in line_findings):
                        continue
                    if not is_ocr:
                        extra["rect"] = _to_page_rect(extra["rect"], page)
                    else:
                        extra["src"] = "ocr"
                    findings.append(extra)
                    line_findings.append(extra)
                # 手机号折行：11 位断在倒数两三位，两段单看都不成立
                nxt_text, nxt_entries = lines[i + 1]
                gp = _phone_across_lines(text, entries, nxt_text, nxt_entries)
                if gp:
                    ra, rb, ta, tb = gp
                    # 本行若已被「9~10 位的残缺手机号」命中，不能因此跳过：
                    # 那一块只盖了前半截，末尾 2~3 位还在下一行开头露着。
                    covered = any(
                        f["type"] == "phone" and not (f["rect"] & ra).is_empty
                        and len(re.sub(r"[^0-9]", "", f["text"])) >= 11
                        for f in line_findings)
                    # 两段都得是「像手机号的一截」才认。实测把账号末两位
                    # 「26」也当跨行手机号糊掉，属于正常上下文被误打。
                    da = len(re.sub(r"[^0-9]", "", ta))
                    db = len(re.sub(r"[^0-9]", "", tb))
                    if not covered and da >= 5 and db >= 4 and da + db >= 11:
                        findings.append({
                            "type": "phone", "text": ta, "rect": ra, "page": pno,
                            "note": "跨行拼接", "src": "ocr"})
                        findings.append({
                            "type": "phone", "text": tb, "rect": rb, "page": pno,
                            "note": "跨行拼接", "src": "ocr"})
                        line_findings.extend(findings[-2:])
                # 银行卡折行：两段都不到 16 位，单行匹配不上
                got = _bank_across_lines(text, entries, nxt_text, nxt_entries)
                if got:
                    ra, rb, ta, tb = got
                    hit = any(f["type"] == "bankcard" and not (f["rect"] & ra).is_empty
                              for f in line_findings)
                    if not hit:
                        findings.append({
                            "type": "bankcard", "text": ta, "rect": ra, "page": pno,
                            "note": "跨行拼接", "src": "ocr"})
                        findings.append({
                            "type": "bankcard", "text": tb, "rect": rb, "page": pno,
                            "note": "跨行拼接", "src": "ocr"})
                        line_findings.extend(findings[-2:])
        text_lines = lines[:ocr_from]
        for f in _scan_birth_across_lines(text_lines, pno):
            f["rect"] = _to_page_rect(f["rect"], page)
            findings.append(f)
        for f in _scan_name_columns(text_lines, pno):
            f["rect"] = _to_page_rect(f["rect"], page)
            findings.append(f)
        for f in _scan_gender_columns(text_lines, pno):
            f["rect"] = _to_page_rect(f["rect"], page)
            findings.append(f)
        for f in scan_widgets(page, pno):
            f["rect"] = _to_page_rect(f["rect"], page)
            findings.append(f)
        if job is not None:
            job.report(1.0)
    # 长号码左右各留半个字高的余量：OCR 常把「14024198308101512」的首位看成
    # 旁边的字（1 认成 4、或干脆丢掉），紧贴字符框的马赛克会让最前面一两位
    # 露在外面——「1402」露出来，配合出生日期就能猜出整个号码。
    # 号码两侧通常只可能是冒号、逗号、空白，扩半个字高不会盖掉有意义的正文。
    for f in findings:
        if f.get("type") in ("idcard", "bankcard", "phone", "tel") \
                and f.get("src") == "ocr":
            r = f["rect"]
            h = max(1.0, float(r.height))
            f["rect"] = Rect(r.x0 - h * 45 / 100, r.y0, r.x1 + h * 45 / 100, r.y1)
    findings = _dedupe(findings)
    findings = _dedupe(_spread_confirmed_names(doc, findings))
    # 疑似人名：证据不足、默认不打码，但列出来让用户一眼确认
    try:
        sus = _scan_names_suspect(doc, findings)
        if sus:
            for f in sus:
                f["rect"] = _to_page_rect(f["rect"], doc[f["page"]])
            findings = _dedupe(findings + sus)
    except Exception:
        pass
    for i, f in enumerate(findings):
        f["id"] = "f%d" % i
    return findings


def _dedupe(findings):
    prio = {t: i for i, t in enumerate(TYPE_ORDER)}
    findings.sort(key=lambda f: (prio.get(f["type"], 99), -f["rect"].get_area()))
    kept = []
    for f in findings:
        r = f["rect"]
        dup = False
        for k in kept:
            if k["page"] != f["page"]:
                continue
            inter = r & k["rect"]
            if inter.is_empty:
                continue
            # 住址是「容器」：电话、邮编、姓名这些更窄的实体常常就落在住址
            # 里面。以前按「交并面积占较小的那个 60%」判重，一条页眉
            # 「地址:某省某市…电话:…邮编:…」里电话先入库、住址后入库，
            # 整条住址被判成重复整段丢掉，页头地址前八个字原样留着。
            # 只在同为住址时判重，别的类型再窄也不许把住址顶掉。
            if f["type"] == "address" and k["type"] != "address":
                continue
            if inter.get_area() >= min(r.get_area(), k["rect"].get_area()) * 0.6:
                dup = True
                break
        if not dup:
            kept.append(f)
    kept.sort(key=lambda f: (f["page"], round(f["rect"].y0, 1), round(f["rect"].x0, 1)))
    return kept


# ---------------------------------------------------------------------------
# 马赛克
# ---------------------------------------------------------------------------

def _mask_text(kind, s):
    s = (s or "").strip()
    if kind == "phone" and len(s) >= 7:
        return s[:3] + "****" + s[-4:]
    if kind == "tel" and len(s) >= 9:
        return s[:4] + "****" + s[-4:]
    if kind == "idcard":
        return (s[:4] + "*" * (len(s) - 8) + s[-4:]) if len(s) > 8 else "*" * len(s)
    if kind == "bankcard":
        d = re.sub(r"[^0-9]", "", s)
        return (d[:4] + " **** **** " + d[-4:]) if len(d) >= 10 else "*" * len(s)
    if kind == "email" and "@" in s:
        a, b = s.split("@", 1)
        return (a[:2] + "***@" + b) if len(a) > 2 else ("***@" + b)
    if kind == "name" and len(s) >= 2:
        return s[0] + "*" * (len(s) - 1)
    if kind == "address":
        return s[:3] + "……（共 %d 字）" % len(s)
    if kind == "postcode" and len(s) >= 4:
        return s[:2] + "****"
    if kind in ("outpatient", "inpatient", "bed") and len(s) >= 4:
        return s[:2] + "*" * (len(s) - 4) + s[-2:]
    if kind in ("outpatient", "inpatient", "bed") and len(s) > 1:
        return s[0] + "*" * (len(s) - 1)
    if kind == "birth":
        return s[:4] + "年**月**日"
    return s


def _pixelate(img, block, seed=0, flatten=0.30, darken=0.85):
    """真正的马赛克：
    1) 按 block 尺寸做块均值降采样——块内字形信息被直接丢弃；
    2) 再向区域均色压平 flatten 比例——抹掉残留的笔画灰度分布；
    3) 叠加确定性随机扰动并整体压暗，使像素与原文无对应关系。
    """
    w, h = img.size
    bw = max(1, w // max(1, block))
    bh = max(1, h // max(1, block))
    small = img.convert("RGB").resize((bw, bh), Image.BOX)
    px = small.load()
    tot = [0, 0, 0]
    for y in range(bh):
        for x in range(bw):
            r, g, b = px[x, y]
            tot[0] += r
            tot[1] += g
            tot[2] += b
    n = float(bw * bh)
    mean = (tot[0] / n, tot[1] / n, tot[2] / n)
    rnd = random.Random(hash((seed, w, h, block)) & 0xFFFFFFFF)
    for y in range(bh):
        for x in range(bw):
            r, g, b = px[x, y]
            r = r * (1 - flatten) + mean[0] * flatten
            g = g * (1 - flatten) + mean[1] * flatten
            b = b * (1 - flatten) + mean[2] * flatten
            j = rnd.randint(-8, 8)
            px[x, y] = (max(0, min(255, int(r * darken + j))),
                        max(0, min(255, int(g * darken + j))),
                        max(0, min(255, int(b * darken + j))))
    return small.resize((w, h), Image.NEAREST)


def _rect_subtract(outer, holes, eps=0.01):
    """从 outer 里挖掉 holes，返回剩下的矩形列表（互不重叠）。

    用途只有一处：用户先擦掉某一小块，再在擦过的位置补画一个打码框——
    这时橡皮擦不能把新框的像素还原回原文，所以要先把它盖住新框的那部分
    从擦除矩形里挖出去，剩下的碎片才拿去渲染原像素。
    拆分方式是「上 / 下 / 左 / 右」四条带，对轴对齐矩形是精确的，
    不引入任何近似。
    """
    parts = [Rect(outer)]
    for h in holes:
        h = Rect(h)
        if h.is_empty:
            continue
        nxt = []
        for p in parts:
            inter = p & h
            if inter.is_empty or inter.width <= eps or inter.height <= eps:
                nxt.append(p)
                continue
            if inter.y0 - p.y0 > eps:
                nxt.append(Rect(p.x0, p.y0, p.x1, inter.y0))
            if p.y1 - inter.y1 > eps:
                nxt.append(Rect(p.x0, inter.y1, p.x1, p.y1))
            if inter.x0 - p.x0 > eps:
                nxt.append(Rect(p.x0, inter.y0, inter.x0, inter.y1))
            if p.x1 - inter.x1 > eps:
                nxt.append(Rect(inter.x1, inter.y0, p.x1, inter.y1))
        parts = nxt
        if not parts:
            break
    return [r for r in parts if r.width > eps and r.height > eps]


def _ink_env(page, r, reach=0.85, zoom=3.0):
    """量这一块里「真实墨迹」的上下边界（页面坐标）。

    OCR 的框经常只圈住字的中段——实测第 4 页「某姓名」的框高 18.5 pt，
    字形实际 25 pt，照框画块，字顶、字底就各露一条。这里不看框、看像素：
    在框上下各多取 reach 倍字高，取与框相交的那一段墨迹做边界。
    量不出来（纯空白、渲染失败）就返回 None，调用方按原框处理。
    """
    try:
        h = max(0.5, float(r.height))
        pr = Rect(page.rect)
        win = Rect(r.x0, r.y0 - h * reach, r.x1, r.y1 + h * reach)
        win = Rect(max(pr.x0, win.x0), max(pr.y0, win.y0),
                   min(pr.x1, win.x1), min(pr.y1, win.y1))
        if win.width < 1 or win.height < 2:
            return None
        pix = page.get_pixmap(clip=win, matrix=Matrix(zoom, zoom), alpha=False)
        w, hh = int(pix.width), int(pix.height)
        if w < 2 or hh < 2:
            return None
        raw = pix.samples
        if not isinstance(raw, (bytes, bytearray)) or len(raw) < w * hh * 3:
            return None
        arr = np.frombuffer(bytes(raw), dtype=np.uint8)[:w * hh * 3]
        arr = arr.reshape(hh, w, 3)[:, :, 0]
        # 阈值必须自适应：固定「中位数减 N」只在白纸黑字的样本上成立，
        # 泛黄纸、偏灰传真件、深色背景的扫描件会让纸墨分界整体移位，
        # 量出来的墨迹边界要么缩进字身、要么把整片纸面算成墨。用 Otsu
        # 找当前这块自己的纸/墨分界，再向白侧推 35%（抗锯齿浅灰也算墨），
        # 与 pdfmask_ocr._ink_bounds 完全同一套判据。
        import pdfmask_ocr as _o
        thr = _o._otsu_thr(arr)
        thr = thr + (255.0 - thr) * 0.35
        dark = (arr < max(60.0, thr)).sum(axis=1)
        need = max(2, int(w * 0.004))
        segs = []
        run = None
        for y in range(hh):
            if dark[y] >= need:
                if run is None:
                    run = y
            elif run is not None:
                if y - run >= 2:
                    segs.append((run, y))
                run = None
        if run is not None and hh - run >= 2:
            segs.append((run, hh))
        if not segs:
            return None
        # 只保留与框本身相交的段：上下各多取的 reach 里可能有人家的邻行
        # 「压住」而不是「碰到」：以前只要重叠 1 像素就算入选，压在行与行之间
        # 的框会和上下两段都「碰到」，并集起来又是一整块；和上一行重叠一丁点
        # 的框则被整段拉到上一行去——这就是「打码框悬浮在字上方」的直接原因。
        sel = []
        for s in segs:
            s0 = win.y0 + s[0] / zoom
            s1 = win.y0 + s[1] / zoom
            ov = min(s1, r.y1) - max(s0, r.y0)
            if ov >= 0.35 * h and ov >= 0.40 * (s1 - s0):
                sel.append((s0, s1))
        if sel:
            y0 = min(s[0] for s in sel)
            y1 = max(s[1] for s in sel)
            # 段被邻行带走时高度会明显超标，这种情况退回原框
            if (y1 - y0) > h * 1.7:
                return None
            # 墨迹不可能比框还高出一大截：框本身就是行框，留 30% 余量足够，
            # 再多就是把上下两行连成一片，白盖一大块正文
            # 上留 35%、下留 55%：检测框「贴着字顶、掐着字底」是系统性的，
            # 下边尤其短（汉字的横、捺、竖钩都压在框外）。上下对称只留 30%
            # 时，字的下半截总有一线露在灰块外面，顺着一看就认得出是什么字。
            return (max(r.y0 - h * 0.35, y0), min(r.y1 + h * 0.55, y1))
        # 框整个压在字外面（OCR 把两行并成一个框时，报告出来的行带常落在
        # 上面那一行甚至两行之间）：文字一定在框的下半部或下方，取「中心不
        # 低于框中心」的最近一段，整段采信，不再做 ±30% 收口——那一步正是
        # 把块又拉回上方、字继续露在外面的原因。
        cand = [(win.y0 + s[0] / zoom, win.y0 + s[1] / zoom) for s in segs]
        cand = [c for c in cand if (c[1] - c[0]) >= max(3.0, h * 0.35)]
        if not cand:
            return None
        rc = (r.y0 + r.y1) / 2.0
        below = [c for c in cand if (c[0] + c[1]) / 2.0 >= rc - h * 0.15]
        pick = min(below or cand, key=lambda c: abs((c[0] + c[1]) / 2.0 - rc))
        # 位移上限一个多字高：再多就不是「同一个字」，宁可不动
        if pick[0] > r.y1 + h * 1.2 or pick[1] < r.y0 - h * 1.2:
            return None
        return pick
    except Exception:
        return None


def _mask_env(r, page):
    """把框的上下边界量到真实墨迹；量不出来就原样返回。"""
    r = Rect(r)
    env = _ink_env(page, r, reach=1.35)
    if env:
        return Rect(r.x0, min(r.y0, env[0]), r.x1, max(r.y1, env[1]))
    return r


def _snap_line_bands(rects):
    """把同一视觉行上的打码块统一成同一个上下边界。

    每个块原本按自己那一小段量上下界，扫描行一斜，同一条线上相邻两段的
    框底就差出 3~7 pt——预览图上表现为「灰块之间横着一道白缝，缝里正好
    是下一段汉字的下半截」，顺着残留就能补全。同行取并集后这条缝不存在。

    只按「中心点靠近」分组成行，并且组的参考中心固定不动：
    之前用「两两重叠就并」的传递闭包，外扩后的框上下各多出一截，
    相邻两行也被串起来，第 1 页整页被并成 y 305~449 一条大灰带，
    连「记录员：」这种标签都吃掉了。分组 + 固定中心不会再连锁。
    """
    out = [Rect(r) for r in rects]
    if len(out) < 2:
        return out
    groups = []          # [(cy_ref, [idx...])]
    for i, r in enumerate(out):
        cy = (r.y0 + r.y1) / 2.0
        h = max(1.0, float(r.height))
        placed = False
        for g in groups:
            gh = max(1.0, max(out[k].height for k in g[1]))
            if abs(cy - g[0]) <= 0.45 * min(h, gh):
                g[1].append(i)
                placed = True
                break
        if not placed:
            groups.append((cy, [i]))
    for _cy, idxs in groups:
        if len(idxs) < 2:
            continue
        y0 = min(out[i].y0 for i in idxs)
        y1 = max(out[i].y1 for i in idxs)
        for i in idxs:
            out[i].y0 = y0
            out[i].y1 = y1
    return out


def _mask_pad(r, left=0.0):
    """打码矩形向外放一圈：上 16%、下 12% 字高，左右不放。

    为什么要放上下：OCR 检测框系统性地「贴着字顶、掐着字底」，不补就会
    把字的上三分之一整条露在马赛克外面，人眼一眼就能补全（这是本工具
    最典型的一类漏打）。竖向合计约 1.28 倍字高，仍小于中文行距。

    为什么左右不放：左右方向检测框本来就贴合，横向再放 8% 会**切到相邻的
    字**——实测「1983年8月10日生」的「生」被地址块的左边缘切成半截，
    半个字印在马赛克边上，反而制造了新残留。切半字比露一圈抗锯齿更难
    看：抗锯齿只是灰边，半截字是可读的。
    """
    r = Rect(r)
    h = max(0.5, float(r.height))
    return Rect(r.x0 - h * left, r.y0 - h * 0.20, r.x1, r.y1 + h * 0.14)


def _merge_rects(rects):
    """同一行内相邻的框合并成一块，避免马赛克之间切出细缝。

    只合「纵向明显重叠、横向几乎挨着」的框。原来的做法是给每个框加 0.35
    的 pad 后反复求交并集——那会通过传递闭包把整段文字连成一个大矩形
    （判决书第一页十几处命中并成一块 450×120 的灰砖），既盖住大量无关
    内容，也把本来清楚的行一起糊掉。跨行不合并，行与行各自成块。
    """
    items = [Rect(r) for r in rects if not Rect(r).is_empty]
    items.sort(key=lambda r: (round(r.y0, 1), r.x0))
    out = []
    for b in items:
        for i, a in enumerate(out):
            hmin = min(a.height, b.height)
            if hmin <= 0:
                continue
            overlap = min(a.y1, b.y1) - max(a.y0, b.y0)
            gap = max(a.x0, b.x0) - min(a.x1, b.x1)
            # 收紧到 0.35 倍行高：原先 1.2 倍会把同一行里隔了十几个字的
            # 两个字段并成一条，看起来就是「整行被糊掉」。
            if overlap >= hmin * 0.6 and gap <= max(a.height, b.height) * 0.35:
                out[i] = a | b
                break
        else:
            out.append(b)
    return out


# ---------------------------------------------------------------- 注释 / 书签
# 正文打码动不到这两处：PDF 的注释（批注、便签、高亮附言）和书签标题是独立
# 的对象，内容原样留在文件里。这里把这段文字直接喂给行内识别器（_scan_line）
# 再洗一遍，因此注释里独自出现的姓名、地址也能认出来，不必依赖正文命中。


def _scrub_values(findings):
    """把本次正文命中的原文收集起来（姓名、地址这类没法用正则表达的）。"""
    seen = {}
    for f in findings:
        t = (f.get("text") or "").strip()
        kind = f.get("type") or ""
        if len(t) < 2 or kind in ("manual", "gender", "age"):
            continue
        seen.setdefault(t, kind)
    # 长的先替换：整个姓名要在姓氏之前处理，否则会被拆成「张**」
    return sorted(seen.items(), key=lambda kv: -len(kv[0]))


def _scrub_text(text, vals):
    """把一段自由文本里的隐私换成掩码。注释和书签标题都走这里。

    这里不能只认「正文已命中的值」：注释/书签是独立对象，正文里没出现过
    的姓名和地址，在正文扫描时根本不会进 vals。所以先用行内识别器
    （_scan_line）把这段文字本身当作输入跑一遍——号码、姓名、地址、
    出生日期都能就地认出来——最后再用 vals 兜一遍漏网的。
    """
    if not text:
        return text
    spans = []
    try:
        for f in _scan_line(text, None, -1):
            if "start" in f and f["end"] > f["start"]:
                spans.append((f["start"], f["end"], f["type"], f["text"]))
    except Exception:
        spans = []
    # 从后往前替换，前面的偏移才不会失效
    for s, e, kind, raw in sorted(spans, key=lambda x: -x[0]):
        seg = text[s:e]
        if not seg.strip():
            continue
        if kind == "name":
            # 识别出的区间已经不含姓氏（姓氏本就保留），这里要把名字全盖掉
            new = "*" * len(seg)
        else:
            new = _mask_text(kind, seg)
        text = text[:s] + new + text[e:]
    for value, kind in vals:
        if value and value in text:
            text = text.replace(value, _mask_text(kind, value))
    return text


def _scrub_annotations(doc, vals):
    """删掉内容涉敏的注释。

    不改成掩码而是整条删除：注释的弹窗内容、作者名、回复里都可能有残留，
    改一半容易漏。数量返回出去，便于自检统计。
    """
    removed = 0
    for page in doc:
        try:
            annots = list(page.annots() or [])
        except Exception:
            continue
        for a in annots:
            try:
                info = a.info or {}
                parts = [str(info.get(k) or "") for k in ("content", "title", "subject")]
            except Exception:
                continue
            blob = " ".join(parts).strip()
            if not blob:
                continue
            if _scrub_text(blob, vals) == blob:
                continue
            try:
                page.delete_annot(a)
                removed += 1
            except Exception:
                pass
    return removed


def _scrub_toc(doc, vals):
    """书签标题脱敏（层级、目标页都保持不变，只改标题文字）。"""
    try:
        toc = doc.get_toc(simple=False)
    except Exception:
        return 0
    if not toc:
        return 0
    changed = 0
    for item in toc:
        if len(item) < 2:
            continue
        title = item[1] or ""
        new = _scrub_text(title, vals)
        if new != title:
            item[1] = new
            changed += 1
    if not changed:
        return 0
    try:
        doc.set_toc(toc)
    except Exception:
        # 个别文件的书签目标已损坏，退回「层级 + 标题 + 页码」的最简格式
        try:
            doc.set_toc([[it[0], it[1], it[2]] for it in toc])
        except Exception:
            return 0
    return changed


def redact(doc, findings, review_rects=None, erasers=None, job=None):
    """执行打码：先按原文渲染像素 → 马赛克 → 抹除文本层 → 贴回马赛克块

    最后再洗一遍注释与书签（正文打码碰不到它们）。

    `erasers` 是橡皮擦在页面上划出的小矩形（页坐标）。它只把那几块
    **打码前的原始像素**贴回去，不删除任何标记框，也不会越过矩形边界——
    例如只恢复「公民身份证号：」这几个字，后面的号码仍然是马赛克。
    """
    doc = as_doc(doc)          # 同上：外部怎么传进来都收敛成代理对象
    # 每条命中带一个 seq（画的先后）。橡皮擦只负责「恢复它画之前就被打码的
    # 像素」，所以擦除矩形里凡是压到 seq 更大的命中，都要先挖出去——否则
    # 先擦后画的手动框会在导出时被原像素盖回去，等于白画。
    late_by_page = {}
    for f in findings:
        try:
            late_by_page.setdefault(f["page"], []).append(
                (int(f.get("seq", 0)), Rect(f["rect"])))
        except Exception:
            continue

    def _erase_rects(rects):
        """擦除项历史上是纯矩形，现在允许 (矩形, 序号) 或 [x0,y0,x1,y1,seq]，都收。"""
        out = []
        for rr in rects or []:
            try:
                if isinstance(rr, (tuple, list)) and len(rr) >= 5:
                    out.append((Rect(*[float(v) for v in rr[:4]]), int(rr[4])))
                elif isinstance(rr, (tuple, list)) and len(rr) == 2 \
                        and not isinstance(rr[0], (int, float)):
                    out.append((Rect(rr[0]), int(rr[1])))
                else:
                    out.append((Rect(rr), 1 << 30))
            except Exception:
                continue
        return out

    eraser_patches = {}
    for pno, rects in (erasers or {}).items():
        try:
            page = doc[int(pno)]
        except Exception:
            continue
        late = late_by_page.get(int(pno), [])
        for rr, seq in _erase_rects(rects):
            clip = Rect(rr) & page.rect
            if clip.is_empty or clip.width < 0.5 or clip.height < 0.5:
                continue
            holes = [r for q, r in late
                     if q > seq and not (r & clip).is_empty]
            for piece in (_rect_subtract(clip, holes) if holes else [clip]):
                if piece.width < 0.5 or piece.height < 0.5:
                    continue
                try:
                    pm = page.get_pixmap(clip=piece, matrix=Matrix(MOSAIC_ZOOM, MOSAIC_ZOOM),
                                         alpha=False)
                    eraser_patches.setdefault(int(pno), []).append((piece, pm))
                except Exception:
                    continue
    vals = _scrub_values(findings)
    by_page = {}
    for f in findings:
        # 要写替换值的命中不进马赛克这条路：否则先涂一块灰再往上写字，
        # 背景还是灰的，等于没替换成中性文字。
        if f.get("_rep"):
            continue
        by_page.setdefault(f["page"], []).append(
            (f.get("type") or "", Rect(f["rect"]), int(f.get("seq", 0))))
    # 统一替换 / 占位符：这些命中**不涂马赛克**，改为抹掉原文后在原框里写替换值。
    # 与打码分开收集，是因为两者几何必须完全独立：打码要把相邻同类合并成一条
    # 灰带，替换却必须一处一个框（合并后文字就没地方放了）。
    rep_by_page = {}
    for f in findings:
        v = f.get("_rep")
        if not v:
            continue
        try:
            r = _mask_pad(_mask_env(Rect(f["rect"]), doc[f["page"]]))
        except Exception:
            r = Rect(f["rect"])
        if r.width > 0.5 and r.height > 0.5:
            rep_by_page.setdefault(f["page"], []).append((r, str(v)))
    order = list(by_page.items())
    # 只有替换项、没有打码项的页也必须走一遍：否则那些页的原文不会被抹除，
    # 导出后既没马赛克也没替换值，看着像「漏打码」，实际更危险——原文完整留着。
    _has = {p for p, _ in order}
    for p in rep_by_page:
        if p not in _has:
            order.append((p, []))
    order.sort(key=lambda kv: kv[0])
    n_hit = max(1, len(order))
    _last_pct = [-1]

    def _progress(idx, frac):
        """页内进度：当前页与整文件一起推进。

        以前每页只在开头报一次 frac=0，整页的马赛克 / 抹除 / 贴回期间
        当前页进度条一直停在 0%，界面上只剩整文件那条在页与页之间跳，
        看起来就像「当前页没有进度」。导入时 OCR 是按阶段上报的，两条
        都在走；导出的节奏与它对齐。
        打码只碰「有命中」的页，所以总进度按命中页的完成比例算，
        页数仍显示文件真实页码（第 7/12 页），两者不矛盾。

        按 2% 步长节流：块级上报在「处数多的小文档」上会到两百多次，
        每次都加锁赋值，实测占导出总耗时约 3%。2% 的台阶视觉上已经
        足够顺滑（50 级），没必要为看不见的精度付这个钱。
        """
        if job is None:
            return
        pct = int(frac * 50)
        if pct == _last_pct[0] and frac < 1.0:
            return
        _last_pct[0] = pct
        job.report(frac=frac, overall=0.9 * (idx + frac) / n_hit)

    for idx, (pno, items) in enumerate(order):
        if job is not None:
            job.checkpoint()
            job.begin_page(pno + 1, doc.page_count)
        _progress(idx, 0.02)
        page = doc[pno]
        prect = page.rect
        clusters = []
        # 只合并「同一类隐私、且几乎首尾相接」的字符块：
        # 以前把姓名 / 出生日期 / 地址 / 电话全扔进一个 _merge_rects，
        # 同一行里隔几个字的字段会被并成一条长灰带，把「申请执行人：」
        # 「公民身份号码：」这类标签和中间正文一起吃掉。现在不同类绝不合并，
        # 打码形状由一类信息的实际字符位置拼出来，而不是一个标准大矩形。
        by_kind = {}
        for kind, r, _seq in items:
            by_kind.setdefault(kind, []).append(r)
        base = []
        for kind, kind_rects in by_kind.items():
            for r in _merge_rects(kind_rects):
                r = Rect(r)
                r.x0 = max(r.x0, prect.x0)
                r.y0 = max(r.y0, prect.y0)
                r.x1 = min(r.x1, prect.x1)
                r.y1 = min(r.y1, prect.y1)
                if r.width > 0.5 and r.height > 0.5:
                    # 先量到真实墨迹：OCR 框常只圈住字的中段
                    base.append((kind, _mask_env(r, page)))
        # 再按行对齐（在未外扩的框上做，否则相邻行会被连锁合并）
        if base:
            snapped = _snap_line_bands([r for _, r in base])
            base = [(k, r) for (k, _), r in zip(base, snapped)]
        for kind, r in base:
            # 最后向外放一圈。姓名只打「姓」之后的部分，左侧不外扩，
            # 免得把姓氏盖掉一半
            r = _mask_pad(r)
            if r.width > 0.5 and r.height > 0.5:
                clusters.append(r)
        patches = []
        final_clips = []
        n_cl = max(1, len(clusters))
        for ci, r in enumerate(clusters):
            clip = Rect(r)
            try:
                pix = page.get_pixmap(clip=clip, matrix=Matrix(MOSAIC_ZOOM, MOSAIC_ZOOM), alpha=False)
            except Exception:
                continue
            img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            # 块尺寸 ≈ 字高的 3/4：原来给 0.42（每字 3×3 块），实测人眼仍能从
            # 灰块拼出笔画走向——「1402」这种开头几位露出来就能顺着猜完。
            # 提到 0.75 后每个汉字只剩 1~2 块，笔画结构不复存在；
            # 块内再向均色压平，剩下的只是明暗差，与原文没有对应关系。
            block = max(8, int(round(clip.height * MOSAIC_ZOOM * MASK_BLOCK_RATIO)))
            img = _pixelate(img, block, seed=hash((pno, round(r.y0, 1))), flatten=0.42)
            buf = io.BytesIO()
            img.save(buf, format="PNG", optimize=True)
            patches.append((clip, Pixmap.from_bytes(buf.getvalue())))
            final_clips.append(clip)
            # 马赛克是整页里最慢的一段（逐块渲染 + 编码），按块报进度
            _progress(idx, 0.05 + 0.55 * (ci + 1) / n_cl)
            # 马赛克是整页里最慢的一段（逐块渲染 + 编码），按块报进度
            _progress(idx, 0.05 + 0.55 * (ci + 1) / n_cl)
        # 抹除文本层（不动图片、线框、表格线）
        # 表单域单独处理：redact 动不了 widget，字段值会整条留在成品里
        try:
            for w in list(page.widgets()):
                try:
                    wr = Rect(w.rect)
                except Exception:
                    continue
                hit = any(not (wr & r).is_empty for r in clusters)
                if not hit:
                    try:
                        hit = bool(_classify_value(str(w.field_value or ""),
                                                   str(getattr(w, "field_name", "") or "")))
                    except Exception:
                        hit = False
                if hit:
                    page.delete_widget(w)
        except Exception:
            pass
        # 抹除范围必须和贴上去的马赛克一致，否则大框会把邻行像素也清掉、
        # 小图却盖不满，留下白洞
        # 替换项也要抹原文（否则原文还在，只是旁边多了一行假名，
        # 一抽文字就露馅），所以一并加进抹除范围。
        rep_items = rep_by_page.get(pno, [])
        for r, _t in rep_items:
            page.add_redact_annot(r, fill=False)
        for r in final_clips:
            page.add_redact_annot(r, fill=False)
        # 图片必须按像素抹除（PIXELS），不能只抹文字层。
        # 扫描件 / 拍照件的正文是整页底图，马赛克只是盖在上面的一层新图；
        # 以前用 IMAGE_NONE 保留底图不动，视觉上盖住了，但把 PDF 里的图片
        # 抽出来仍然是完整的原文姓名、身份证号、住址——文件层面没脱敏。
        try:
            page.apply_redactions(images=PDF_REDACT_IMAGE_PIXELS,
                                  graphics=PDF_REDACT_LINE_ART_NONE,
                                  text=PDF_REDACT_TEXT_REMOVE)
        except TypeError:
            page.apply_redactions(images=PDF_REDACT_IMAGE_PIXELS,
                                  graphics=PDF_REDACT_LINE_ART_NONE)
        _progress(idx, 0.75)
        n_pt = max(1, len(patches) + len(eraser_patches.get(pno, [])))
        for pi, (clip, pm) in enumerate(patches):
            page.insert_image(clip + (-0.4, -0.4, 0.4, 0.4), pixmap=pm, overlay=True, keep_proportion=False)
            _progress(idx, 0.78 + 0.18 * (pi + 1) / n_pt)
        # 橡皮擦最后贴回：盖在马赛克之上，只恢复用户划过的那一小块原文字，
        # 不碰标记框本身，相邻的号码仍然保持打码状态。
        for ej, (clip, pm) in enumerate(eraser_patches.get(pno, [])):
            page.insert_image(clip, pixmap=pm, overlay=True, keep_proportion=False)
            _progress(idx, 0.78 + 0.18 * (len(patches) + ej + 1) / n_pt)
        # 统一替换 / 占位符：原文已被抹掉，现在在同一个框里写中性文字。
        # 放在最后写，是为了不被上面的贴图盖住。
        for r, txt in rep_items:
            _stamp_text(page, r, txt)
        _progress(idx, 1.0)
    # 清理可能残留隐私的元数据
    try:
        doc.set_metadata({})
    except Exception:
        pass
    # 注释（批注 / 便签 / 高亮附言）与书签标题：正文打码碰不到，单独清洗
    try:
        _scrub_annotations(doc, vals)
    except Exception:
        pass
    try:
        _scrub_toc(doc, vals)
    except Exception:
        pass
    return doc


def detect_document(path):
    doc = load_normalized(path)[0]
    fs = detect(doc)
    return doc, fs


def load_normalized(src):
    """把 /Rotate 页面旋转「固化」进内容，统一成 0° 工作副本。

    旋转页上 get_pixmap 用显示坐标、redact/insert_image 用内容坐标，两套坐标系
    不一致会导致打码错位。固化后全部统一，非旋转页原样拷贝（保留书签与链接）。
    """
    if isinstance(src, str):
        src = open_doc(src)
        own = True
    else:
        own = False
    if src.page_count == 0 or all(p.rotation % 360 == 0 for p in src):
        return src, False
    out = new_doc()
    for i in range(src.page_count):
        p = src[i]
        if p.rotation % 360 == 0:
            out.insert_pdf(src, from_page=i, to_page=i)
        else:
            r = p.rect
            np_ = out.new_page(width=r.width, height=r.height)
            np_.show_pdf_page(Rect(0, 0, r.width, r.height), src, i, rotate=0)
    if own:
        src.close()
    return out, True


def cli(inp, outp, verbose=True):
    doc, fs = detect_document(inp)
    auto = [f for f in fs if not f.get("suspect")]
    sus = [f for f in fs if f.get("suspect")]
    n_pages = doc.page_count
    redact(doc, auto)
    doc.save(outp, garbage=4, deflate=True, clean=True)
    doc.close()
    if verbose:
        # 署名与来源走 stderr，避免污染 stdout 上的 JSON 结果
        print("%s v%s | %s | %s" % (APP_NAME, VERSION, CREDIT_LINE, PROJECT_URL),
              file=sys.stderr)
        rep = {
            "pages": n_pages,
            "count": len(auto),
            "suspect": len(sus),
            "by_type": {},
            "items": [{"type": f["type"], "text": f["text"],
                       "page": f["page"] + 1,
                       "rect": [round(v, 2) for v in f["rect"]]} for f in auto],
        }
        if sus:
            rep["suspect_items"] = [{"text": f["text"], "page": f["page"] + 1} for f in sus]
        for f in auto:
            k = TYPE_NAME.get(f["type"], f["type"])
            rep["by_type"][k] = rep["by_type"].get(k, 0) + 1
        print(json.dumps(rep, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------------------
# 本地 HTTP 服务（只监听 127.0.0.1，不出本机）
# ---------------------------------------------------------------------------

import http.server
import secrets
import shutil
import tempfile
import urllib.parse

from PIL import ImageDraw

SERVE_TOKEN = secrets.token_hex(16)
TMPROOT = tempfile.mkdtemp(prefix="pdfmask_")
DOCS = {}
OUTS = {}
LOCK = threading.Lock()
BOOT_PATH = ""


def _cleanup_tmp():
    """退出时销毁临时目录，避免敏感文件残留在磁盘上"""
    try:
        shutil.rmtree(TMPROOT, ignore_errors=True)
    except Exception:
        pass


def _cleanup_stale():
    """启动时清理上次异常退出遗留的临时目录（超过 1 天的）"""
    import glob
    now = time.time()
    try:
        for p in glob.glob(os.path.join(tempfile.gettempdir(), "pdfmask_*")):
            if os.path.abspath(p) == os.path.abspath(TMPROOT):
                continue
            try:
                if now - os.path.getmtime(p) > 86400:
                    shutil.rmtree(p, ignore_errors=True)
            except Exception:
                pass
    except Exception:
        pass


def _hard_exit(code=0):
    """先清临时文件再退出（os._exit 不会触发 atexit）

    正常退出（code==0）要显式写一行「程序正常退出」——它绕过了 main() 的 finally，
    不写的话下次启动会把这次「用户关掉页面后自动退出」误判成崩溃。
    """
    try:
        if code == 0:
            _log.info("程序正常退出")
        else:
            _log.warn("程序异常退出，代码 %s" % code)
    except Exception:
        pass
    _cleanup_tmp()
    os._exit(code)


import atexit  # noqa: E402

atexit.register(_cleanup_tmp)

TYPE_COLOR = {
    "phone": (245, 158, 11),
    "idcard": (229, 72, 77),
    "bankcard": (124, 92, 255),
    "email": (18, 161, 80),
    "name": (47, 107, 255),
    "tel": (234, 88, 12),
    "address": (10, 162, 192),
    "postcode": (13, 148, 136),
    "birth": (214, 64, 159),
    "gender": (120, 128, 140),
    "age": (120, 128, 140),
    "manual": (17, 24, 39),
}


_WHITE_DROP = re.compile(r"[\s\u3000:：,，.。;；、·\-—_()（）\[\]【】<>《》]+")
_FULL2HALF = str.maketrans(
    "ＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚ０１２３４５６７８９",
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789")


def _white_norm(text):
    """白名单比对用的归一化：去空白与标点、全角转半角、大小写不敏感。

    只用于「要不要跳过这条」，不参与打码判定，改坏了也不影响识别。
    """
    s = (text or "").strip()
    if not s:
        return ""
    return _WHITE_DROP.sub("", s.translate(_FULL2HALF)).casefold()


_STEMS = "甲乙丙丁戊己庚辛壬癸"
# 会被替换的类型（其余类型继续打码）。与安卓 Model.kt 的 Kind 保持同义。
NAME_TYPES = {"name", "person"}
ORG_TYPES = {"org", "company", "unit"}
# 替换模式：off=全部打码 / neutral=中性虚构值（甲某、某公司）/ placeholder=〔人01〕〔企01〕
REPLACE_MODES = ("off", "neutral", "placeholder")


class ReplaceBook:
    """跨文档共享的替换账本：同一原文永远同一个替换值。

    为什么必须是「跨文档共享的单实例」：需求要求批量导入多份 PDF 时上下文一致。
    如果每份文档各建一个账本，第 2 份里先出现的名字会重新从「甲某」开始编号，
    两份文档看起来各自正常，但对照起来同一人变成了两个不同的假名。

    为什么改映射不能重建实例：重建会丢掉已分配的编号，用户已经看过的「甲某」
    在下一份文档里就会变成别的名字，前后不一致。
    """

    def __init__(self, custom=None, mode="neutral"):
        self.custom = dict(custom or {})
        self.mode = mode if mode in REPLACE_MODES else "neutral"
        self._book = {}       # {原文: 替换值}
        self._per_type = {}   # {类型: 已用编号数}

    def set_mode(self, mode):
        """切模式不重建账本；只换规则。已分配的编号保留，避免前后不一致。"""
        if mode in REPLACE_MODES:
            self.mode = mode

    def set_custom(self, custom):
        """就地更新自定义映射（不重建，保住已分配编号）。"""
        self.custom.clear()
        self.custom.update({str(k): str(v) for k, v in (custom or {}).items() if k and v})

    def reset(self):
        self._book.clear()
        self._per_type.clear()

    def get(self, raw, typ):
        """取替换值；None 表示「这个类型/模式不替换，继续打码」。"""
        raw = raw or ""
        if not raw or self.mode == "off":
            return None
        if raw in self._book:
            return self._book[raw]
        if raw in self.custom:
            val = self.custom[raw]
            self._book[raw] = val
            return val
        if self.mode == "placeholder":
            if typ in NAME_TYPES:
                return self._assign(raw, "pname", "〔人%02d〕")
            if typ in ORG_TYPES:
                return self._assign(raw, "porg", "〔企%02d〕")
            return None
        # neutral：姓名→甲某/乙某…，机构→某公司
        if typ in NAME_TYPES:
            return self._assign(raw, typ, "某")
        if typ in ORG_TYPES:
            return self._assign(raw, typ, "某公司")
        return None

    def _assign(self, raw, key, pat):
        n = self._per_type.get(key, 0)
        self._per_type[key] = n + 1
        if pat.endswith("%02d〕"):
            val = pat % (n + 1)
        elif pat == "某公司":
            val = pat if n == 0 else "%s%d" % (pat, n + 1)
        else:
            stem = _STEMS[n % len(_STEMS)]
            rnd = n // len(_STEMS)
            val = "%s%s" % (stem, pat) if rnd == 0 else "%s%s%d" % (stem, pat, rnd + 1)
        self._book[raw] = val
        return val

    def snapshot(self):
        return dict(self._book)


# 进程级单例：所有文档、所有批量任务共用（跨文件上下文一致的唯一保证）
REPLACE_BOOK = ReplaceBook()


def _cjk_font(size):
    """找一个能画中文的系统字体，找不到就用默认位图字体（英文可读）。

    预览只是「看」，不追求排版精度；但必须能显示中文，否则替换值在预览里
    会变成一串方块，用户会以为替换失败。Windows/Linux 常见路径都试一遍。
    """
    cands = [
        "C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/simsun.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/truetype/arphic/uming.ttc",
    ]
    try:
        from PIL import ImageFont
    except Exception:
        return None
    for p in cands:
        try:
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
        except Exception:
            continue
    return None


def _draw_cjk(draw, box, text):
    """在 box 里居中画一段中文/占位符（画不下就缩字号）。"""
    text = (text or "").strip()
    if not text:
        return
    x0, y0, x1, y1 = box
    w, h = max(4, x1 - x0), max(4, y1 - y0)
    size = max(6, int(h * 0.62))
    font = _cjk_font(size)
    if font is None:
        # 没字体就退化成「画个浅色块标出这里被替换了」，至少不会漏看
        try:
            draw.rectangle([x0, y0, x1, y1], fill=(235, 238, 242))
        except Exception:
            pass
        return
    for _ in range(6):
        try:
            bb = draw.textbbox((0, 0), text, font=font)
            tw = bb[2] - bb[0]
        except Exception:
            tw = size * len(text) * 0.6
        if tw <= w * 0.96 or size <= 6:
            break
        size = max(6, int(size * 0.88))
        font = _cjk_font(size) or font
    try:
        bb = draw.textbbox((0, 0), text, font=font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
    except Exception:
        tw, th = size * len(text), size
    draw.text((x0 + max(0, (w - tw) // 2), y0 + max(0, (h - th) // 2 - bb[1])),
              text, fill=(0, 0, 0), font=font)


def _stamp_text(page, clip, text):
    """在 clip 内居中写替换值/占位符，字号自适应框宽。

    走内置 CJK 字体（china-s），不依赖用户机器装没装中文 Unicode 字体；
    导出后 get_text() 能抽到这段文字（dev/proto_stamp_text.py 已实测）。
    """
    text = (text or "").strip()
    if not text:
        return False
    w = max(4.0, float(clip.width))
    h = max(4.0, float(clip.height))
    fs = max(5.0, min(11.0, h * 0.62))
    tw = w
    for _ in range(8):
        tw = text_length(text, fontname="china-s", fontsize=fs)
        if tw <= w * 0.96 or fs <= 5.0:
            break
        fs = max(5.0, fs * 0.88)
    x = clip.x0 + max(0.0, (w - tw) / 2.0)
    y = clip.y0 + (h + fs * 0.72) / 2.0
    try:
        page.insert_text((x, y), text, fontname="china-s", fontsize=fs,
                         color=(0, 0, 0))
        return True
    except Exception:
        return False


class DocState:
    def __init__(self, path, name, job=None):
        self.path = path
        self.name = name
        raw = open_doc(path)
        if raw.needs_pass:
            raise ValueError("该 PDF 有密码保护，请先解除密码后再处理")
        if raw.page_count == 0:
            raise ValueError("这个 PDF 没有任何页面")
        self.doc, _ = load_normalized(raw)
        if _:
            raw.close()
        self.pages = []
        for p in self.doc:
            self.pages.append({
                "w": round(p.rect.width, 2),
                "h": round(p.rect.height, 2),
                "hasText": bool(p.get_text().strip()),
                "rot": p.rotation,
            })
        self.findings = detect(self.doc, job=job)
        # 给每条命中一个递增序号，用来判断「谁先谁后」。
        # 只有橡皮擦需要它：擦除只该抹掉「画它之前就已经存在」的打码块，
        # 擦完再补画的框必须还能打码（见 redact 与 _preview_jpeg）。
        for _i, _f in enumerate(self.findings):
            _f["seq"] = _i
        self.edit_seq = max(0, len(self.findings) - 1)
        # 本文档白名单：[{"k": 关键词, "page": 0=全文档 / 1..N 仅该页}]
        self.white = []
        self.ocr_pages = list(LAST_OCR["pages"])
        self.ocr_secs = round(LAST_OCR["secs"], 2)
        self.manual_n = 0
        # 橡皮擦：{页码: [Rect, ...]}，只恢复像素、不删除任何标记框
        self.erasers = {}
        # 姓名打码范围：False=只遮名字（默认），True=连姓氏一起遮。
        # 打开文档时取设置里的默认值，之后用户随时可以在工作区勾/取消。
        self.name_full = bool(_load_settings().get("maskSurname"))
        # 统一替换：本文档自己的模式（"off"/"neutral"/"placeholder"）。
        # 与设置里的全局值分开存：范围选「仅本文档」时只改这一份，
        # 不动全局设置，下次打开别的文件仍是原来的模式。
        _cfg = _load_settings()
        self.replace_mode = _cfg.get("replacePreset") or "off"
        # 本文档自定义映射（「仅本文档」范围写这里）
        self.replace_custom = {}
        # 「首次替换要问全部/本页/当前一个」：本次会话问过没有
        self.replace_asked = False
        # 本轮替换生效范围："all" 全部 / "page" 仅当页 / "one" 只当前一个
        self.rep_scope = "all"
        self.rep_page = -1
        self.rep_one = ""

    def set_name_full(self, on):
        """把姓名遮罩在「只遮名字」和「连姓氏一起遮」之间切换。

        每条姓名命中在识别期就同时带了两个矩形（rect / rectFull），
        这里只是把两边对调，不重新识别、不重新 OCR，所以点一下立刻生效。
        返回是否有变化。
        """
        on = bool(on)
        if on == self.name_full:
            return False
        n = 0
        for f in self.findings:
            if f.get("type") != "name":
                continue
            alt = f.get("rectFull")
            if alt is None:
                continue
            cur = f.get("rect")
            f["rect"] = alt
            f["rectFull"] = cur
            n += 1
        self.name_full = on
        return n > 0

    # ---- 白名单（不打码关键词）：本文档条目 + 全局条目 ----
    def white_entries(self):
        out = []
        seen = set()
        for e in list(self.white) + [{"k": k, "page": 0}
                                     for k in (SETTINGS.get("whiteGlobal") or [])]:
            k = (e.get("k") or "").strip()
            if not k:
                continue
            key = (k.casefold(), int(e.get("page") or 0))
            if key in seen:
                continue
            seen.add(key)
            out.append({"k": k, "page": int(e.get("page") or 0)})
        return out

    def white_hit(self, f):
        """这条命中是否落在白名单里（按命中文字包含关键词判断）。"""
        ents = self.white_entries()
        if not ents:
            return False
        txt = _white_norm(f.get("text") or "")
        if not txt:
            return False
        for e in ents:
            pg = e["page"]
            if pg and pg != f.get("page"):
                continue
            if _white_norm(e["k"]) and _white_norm(e["k"]) in txt:
                return True
        return False

    def filter_ids(self, ids):
        """把用户设为「不打码」的条目从这次处理里剔掉（导出与预览共用）。"""
        ids = list(ids or [])
        if not self.white_entries():
            return ids
        by = {f["id"]: f for f in self.findings}
        out = []
        for i in ids:
            f = by.get(i)
            if f is not None and self.white_hit(f):
                continue
            out.append(i)
        return out

    # -- 统一替换 ----------------------------------------------------------
    def replace_value(self, f):
        """取这条命中的替换值；None = 继续打码。

        账本是进程级单例（REPLACE_BOOK），所以批量导入多份 PDF 时同一原文
        一定拿到同一个假名——这正是需求里「跨文档上下文一致」的落点。
        """
        if self.replace_mode == "off":
            return None
        # 本文档自定义优先，其次全局自定义，最后预设
        raw = f.get("text") or ""
        if raw and raw in self.replace_custom:
            return self.replace_custom[raw]
        return REPLACE_BOOK.get(raw, f.get("type") or "")

    def replace_map_snapshot(self):
        """本文档视角的替换结果 {原文: 替换值}，给前端画清单与汇总用。"""
        out = {}
        for f in self.findings:
            if f.get("type") == "manual":
                continue
            v = self.replace_value(f)
            if v:
                out[f.get("text") or ""] = v
        return out

    def attach_replace(self, findings):
        """给一批命中挂上 `_rep`（替换值），None 表示这条继续打码。

        导出与预览共用，保证「预览里看到的假名」和「导出后的假名」是同一个——
        两套代码各自算一次，是项目历史上「预览与成品说法不一致」的老毛病来源。
        """
        scope = self.rep_scope or "all"
        for f in findings:
            # 首次替换时用户可能选「仅本页」或「只这一个」：
            # 范围外的条目继续打码，但**仍然算在替换账本里**——
            # 否则这一份文档里同一人会出现「甲某」和灰块两种形态，看着像 bug。
            if scope == "page" and int(f.get("page", -1)) != int(self.rep_page):
                f["_rep"] = None
                continue
            if scope == "one" and f.get("id") != self.rep_one:
                f["_rep"] = None
                continue
            try:
                f["_rep"] = self.replace_value(f)
            except Exception:
                f["_rep"] = None
        return findings

    def payload(self):
        items = []
        for f in self.findings:
            _it = {
                "id": f["id"],
                "type": f["type"],
                "label": TYPE_NAME.get(f["type"], f["type"]),
                "mask": _mask_text(f["type"], f["text"]) if f["type"] != "manual" else "手动框选区域",
                "page": f["page"],
                "rect": [round(v, 2) for v in f["rect"]],
                "seq": int(f.get("seq", 0)),
                "note": f.get("note", ""),
                "suspect": bool(f.get("suspect")),
                "white": False,
            }
            # 命中了「不打码关键词」的条目：界面标成灰的、默认不勾
            try:
                _it["white"] = bool(self.white_hit(f))
            except Exception:
                _it["white"] = False
            if f.get("type") == "name" and f.get("rectFull") is not None:
                # 界面上的「姓氏也打码」需要另一个矩形才能立刻换框，
                # 一起带出去，切换时无需再问后端要数据。
                _it["rectFull"] = [round(v, 2) for v in f["rectFull"]]
                _it["fullName"] = f.get("nameAll") or f.get("text") or ""
                if self.name_full:
                    # 连姓氏一起遮时，清单里的预览也不再保留姓氏首字
                    _it["mask"] = "*" * max(2, len(_it["fullName"]))
            items.append(_it)
        stats = {}
        for f in items:
            if f["suspect"]:
                continue
            stats[f["label"]] = stats.get(f["label"], 0) + 1
        return {
            "docId": self.doc_id,
            "name": self.name,
            "size": os.path.getsize(self.path) if os.path.exists(self.path) else 0,
            "pages": self.pages,
            "findings": items,
            "stats": stats,
            "nameFull": bool(self.name_full),
            "white": list(self.white),
            "whiteGlobal": [str(k) for k in (SETTINGS.get("whiteGlobal") or [])],
            # 统一替换：本文档模式 / 已分配映射 / 是否已经问过「全部·本页·当前一个」
            "replaceMode": self.replace_mode,
            "replaceMap": self.replace_map_snapshot(),
            "replaceCustom": dict(self.replace_custom),
            "replaceAsked": bool(self.replace_asked),
            "scanned": [i for i, p in enumerate(self.pages) if not p["hasText"]],
            "ocrPages": self.ocr_pages,
            "ocrSecs": self.ocr_secs,
            "ocrReady": ocr_engine() is not None,
            "outDir": _default_out_dir(self.path),
        }


# ---------------------------------------------------------------------------
# 用户设置：默认保存位置 / 是否每次询问
# ---------------------------------------------------------------------------

SETTINGS = dict(DEFAULT_SETTINGS)
SETTINGS_LOCK = threading.Lock()


def _load_settings():
    """读配置文件；任何异常都退回默认值，绝不因为配置坏掉而启动失败。"""
    out = dict(DEFAULT_SETTINGS)
    try:
        with open(SETTINGS_PATH, "r", encoding="utf-8") as fh:
            raw = json.load(fh)
        if isinstance(raw, dict):
            if isinstance(raw.get("saveDir"), str):
                out["saveDir"] = raw["saveDir"].strip().strip('"')
            out["rememberDir"] = bool(raw.get("rememberDir", True))
            out["noAsk"] = bool(raw.get("noAsk", False))
            out["lang"] = "en" if raw.get("lang") == "en" else "zh"
            out["autoCheck"] = bool(raw.get("autoCheck", True))
            src = raw.get("updateSource")
            out["updateSource"] = src if src in UPDATE_SOURCES else "auto"
            seen = raw.get("crashSeen")
            out["crashSeen"] = seen.strip() if isinstance(seen, str) else ""
            cats = raw.get("catsOff")
            if isinstance(cats, list):
                out["catsOff"] = [c for c in cats if isinstance(c, str) and c in TYPE_NAME]
            out["catsRemember"] = bool(raw.get("catsRemember", False))
            at = raw.get("askTypes")
            if isinstance(at, list):
                out["askTypes"] = [t for t in at if isinstance(t, str) and t in TYPE_NAME]
            ac = raw.get("askChoices")
            if isinstance(ac, dict):
                out["askChoices"] = {k: v for k, v in ac.items()
                                     if k in TYPE_NAME and v in ("all", "skip")}
            out["maskSurname"] = bool(raw.get("maskSurname", False))
            out["shortcutAsked"] = bool(raw.get("shortcutAsked", False))
            out["desktopShortcut"] = bool(raw.get("desktopShortcut", True))
    except Exception:
        pass
    return out


def _save_settings(cfg):
    """写配置文件（原子替换）。失败不抛异常，只返回 False。"""
    try:
        os.makedirs(SETTINGS_DIR, exist_ok=True)
        tmp = SETTINGS_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(cfg, fh, ensure_ascii=False, indent=2)
        os.replace(tmp, SETTINGS_PATH)
        return True
    except Exception:
        return False


def _get_settings():
    with SETTINGS_LOCK:
        return dict(SETTINGS)


def _update_settings(**kw):
    with SETTINGS_LOCK:
        for k, v in kw.items():
            if k in DEFAULT_SETTINGS:
                SETTINGS[k] = v
        cfg = dict(SETTINGS)
    _save_settings(cfg)
    return cfg


# ---------------------------------------------------------------------------
# 已下载的新版：检测 → 备份 → 替换 → 重启
#
# 为什么要有这一段：浏览器下载的 exe 只会落在「下载」文件夹，程序本体不会被
# 替换。于是「点了更新、重启还是旧版、又提示更新」，下载目录还会越攒越多份。
# 这里补上最后一环，并且只认自家文件名、只动自己的安装位置。
# ---------------------------------------------------------------------------

_EXE_VER_RE = re.compile(
    r"(?:PDFPrivacyMasker|PDF隐私打码工具)[-_ ]?v?(\d+\.\d+\.\d+(?:\.\d+)?)", re.I)


def _running_exe():
    """打包运行的 exe 路径；以源码方式运行时返回空串（不做自替换）。"""
    if not getattr(sys, "frozen", False):
        return ""
    p = os.path.abspath(sys.executable or "")
    return p if p.lower().endswith(".exe") else ""


def _local_newer_exes():
    """在「下载 / 桌面」里找比当前版本新的安装包（只认自家文件名）。"""
    cur = _upd.ver_tuple(VERSION)
    cur_path = os.path.normcase(_running_exe() or "")
    found = []
    for d in _user_dirs():
        try:
            names = os.listdir(d)
        except Exception:
            continue
        for name in names:
            low = name.lower()
            if not low.endswith(".exe"):
                continue
            if not (low.startswith("pdfprivacymasker") or name.startswith("PDF隐私打码工具")):
                continue
            m = _EXE_VER_RE.search(name)
            if not m:
                continue
            ver = m.group(1)
            try:
                if _upd.ver_tuple(ver) <= cur:
                    continue
            except Exception:
                continue
            path = os.path.join(d, name)
            if os.path.normcase(path) == cur_path or not os.path.isfile(path):
                continue
            try:
                st = os.stat(path)
            except OSError:
                continue
            found.append({"path": path, "version": ver,
                          "size": st.st_size, "mtime": int(st.st_mtime)})
    found.sort(key=lambda x: (_upd.ver_tuple(x["version"]), x["mtime"]), reverse=True)
    return found


def selfupdate_scan():
    """列出本机已下载、可用来替换的新版本。不做任何写入。"""
    exe = _running_exe()
    return {"ok": True, "current": VERSION, "storeBuild": bool(IS_STORE_BUILD),
            "canApply": bool(exe) and os.name == "nt" and not IS_STORE_BUILD,
            "exe": exe, "candidates": _local_newer_exes()[:5]}


def _clean_stale_update_files():
    """清掉上次替换留下的 xxx.exe.old-*（只在本程序目录、只认自己的命名）。"""
    exe = _running_exe()
    if not exe:
        return
    d = os.path.dirname(exe)
    try:
        names = os.listdir(d)
    except OSError:
        return
    for name in names:
        if ".exe.old-" in name.lower():
            try:
                os.remove(os.path.join(d, name))
            except OSError:
                pass


def _restart_self(exe):
    """稍等 2 秒再启动新进程，先让本进程退出、把端口让出来。"""
    try:
        subprocess.Popen('cmd /c ping -n 3 127.0.0.1 >nul & start "" "%s"' % exe,
                         shell=True, creationflags=0x08000000)
    except Exception:
        pass
    threading.Timer(0.5, lambda: os._exit(0)).start()


def selfupdate_apply(src):
    """把已下载的新版替换到当前安装位置，然后重启。

    顺序：复制旧版进 _old/ 备份 → 改名运行中的 exe（Windows 允许改名运行中的
    可执行文件，但不允许直接覆盖）→ 复制新版到原路径 → 失败立刻改名回滚。
    """
    if os.name != "nt":
        return {"ok": False, "error": "只有 Windows 版支持自动替换"}
    if IS_STORE_BUILD:
        return {"ok": False, "error": "商店版由 Microsoft Store 更新，程序不自行替换"}
    exe = _running_exe()
    if not exe:
        return {"ok": False, "error": "当前是以源码方式运行，无法替换程序本体"}
    src = os.path.abspath((src or "").strip())
    allowed = {os.path.normcase(c["path"]) for c in _local_newer_exes()}
    if os.path.normcase(src) not in allowed:
        return {"ok": False, "error": "这个文件不在「下载 / 桌面」的新版本列表里，已拒绝"}
    # 1) 备份旧版
    stem = os.path.splitext(os.path.basename(exe))[0]
    old_dir = os.path.join(os.path.dirname(exe), "_old")
    try:
        os.makedirs(old_dir, exist_ok=True)
        backup = os.path.join(old_dir, "%s-%s.exe" % (stem, VERSION))
        n = 1
        while os.path.exists(backup):
            backup = os.path.join(old_dir, "%s-%s_%d.exe" % (stem, VERSION, n))
            n += 1
        shutil.copy2(exe, backup)
    except Exception as e:
        return {"ok": False, "error": "备份旧版失败，未做替换：%s" % e}
    # 2) 改名 + 复制，失败回滚
    tmp = exe + ".old-" + time.strftime("%Y%m%d%H%M%S")
    try:
        os.rename(exe, tmp)
    except Exception as e:
        return {"ok": False, "error": "改名旧程序失败（可能被占用）：%s" % e}
    try:
        shutil.copy2(src, exe)
    except Exception as e:
        try:
            os.rename(tmp, exe)
        except OSError:
            pass
        return {"ok": False, "error": "复制新版本失败，已回滚：%s" % e}
    _restart_self(exe)
    return {"ok": True, "restarting": True, "backup": backup,
            "from": VERSION, "to": _EXE_VER_RE.search(os.path.basename(src)).group(1)}


# ---------------------------------------------------------------------------
# 检查更新：只读公开的版本号，不发送任何本地文件或个人信息
# 通道（Gitee / GitHub）由设置决定，默认按系统语言选
# ---------------------------------------------------------------------------

def check_update():
    """检查更新：简体中文环境优先 Gitee，其次 GitHub。

    具体通道顺序、证书校验、下载域名白名单都在 pdfmask_update 里，
    这里只负责把当前版本号、平台后缀和翻译函数传进去。

    商店特供版走独立分支：只查参考版本号，不返回任何下载地址；
    更新一律引导到 Microsoft Store，不提供 exe 直链或覆盖安装路径。
    """
    cfg = _get_settings() or {}
    if IS_STORE_BUILD:
        r = _upd.reference_versions(VERSION, UPDATE_ASSET_SUFFIX, _L,
                                    ui_lang=cfg.get("lang", "zh"))
        r["storeBuild"] = True
        r["storeUrl"] = STORE_URL
        # 商店包版本是 X.Y.(Z*100+R).0 映射，与开源平台四段号不同是正常的
        r["storeVersion"] = store_version_text(VERSION)
        return r
    return _upd.check_update(VERSION, UPDATE_ASSET_SUFFIX, _L,
                             ui_lang=cfg.get("lang", "zh"),
                             source=cfg.get("updateSource", "auto"))


_USER_DIRS_CACHE = []

# 系统已知文件夹（被 OneDrive 接管、改成中文名时也能定位到真实路径）
_KNOWN_FOLDERS = (
    ("374DE290-123F-4565-9164-39C4925E467B", "Downloads"),
    ("B4BFCC3A-DB2C-424C-B029-7FE99A87C641", "Desktop"),
    ("FDD39AD0-238F-46AF-ADB4-6C85480369C7", "Documents"),
)


def _known_folder(guid_text):
    """取 Windows 已知文件夹的真实路径（如「桌面」中文名 / OneDrive 重定向）。"""
    try:
        import ctypes
        from ctypes import wintypes as wt

        class GUID(ctypes.Structure):
            _fields_ = [("Data1", wt.DWORD), ("Data2", wt.WORD), ("Data3", wt.WORD),
                        ("Data4", ctypes.c_ubyte * 8)]

        g = GUID()
        ctypes.memmove(ctypes.byref(g), uuid.UUID(guid_text).bytes_le, 16)
        out = ctypes.c_wchar_p()
        shell32 = ctypes.windll.shell32
        shell32.SHGetKnownFolderPath.argtypes = [ctypes.c_void_p, wt.DWORD, ctypes.c_void_p,
                                                 ctypes.POINTER(ctypes.c_wchar_p)]
        shell32.SHGetKnownFolderPath.restype = ctypes.c_long
        if shell32.SHGetKnownFolderPath(ctypes.byref(g), 0, None, ctypes.byref(out)) != 0:
            return ""
        path = out.value or ""
        try:
            ctypes.windll.ole32.CoTaskMemFree(ctypes.cast(out, ctypes.c_void_p))
        except Exception:
            pass
        return path
    except Exception:
        return ""


def _create_shortcut(link_path, target, workdir, desc, icon=None):
    """用 Windows 自带的 IShellLink 写一个 .lnk。

    不引入 pywin32，也不起子进程：和「选择文件夹」一样在 ctypes 里直接调 COM。
    返回 (成功?, 说明)。失败只影响快捷方式本身，绝不打断程序启动。
    """
    if os.name != "nt":
        return False, "只在 Windows 上创建快捷方式"
    try:
        import ctypes
        from ctypes import wintypes as wt
    except Exception:
        return False, "系统不支持"
    try:
        class GUID(ctypes.Structure):
            _fields_ = [("Data1", wt.DWORD), ("Data2", wt.WORD), ("Data3", wt.WORD),
                        ("Data4", ctypes.c_ubyte * 8)]

        def _guid(text):
            g = GUID()
            ctypes.memmove(ctypes.byref(g), uuid.UUID(text).bytes_le, 16)
            return g

        def vtbl(obj, index, restype, *argtypes):
            table = ctypes.cast(obj, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p)))[0]
            proto = ctypes.WINFUNCTYPE(restype, ctypes.c_void_p, *argtypes)
            return proto(table[index])

        ole32 = ctypes.windll.ole32
        ole32.CoInitializeEx.argtypes = [ctypes.c_void_p, wt.DWORD]
        ole32.CoInitializeEx.restype = ctypes.c_long
        ole32.CoCreateInstance.argtypes = [ctypes.c_void_p, ctypes.c_void_p, wt.DWORD,
                                           ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
        ole32.CoCreateInstance.restype = ctypes.c_long
        try:
            ole32.CoInitializeEx(None, 2)
        except Exception:
            pass

        clsid = _guid("00021401-0000-0000-C000-000000000046")      # ShellLink
        iid_link = _guid("000214F9-0000-0000-C000-000000000046")   # IShellLinkW
        iid_file = _guid("0000010B-0000-0000-C000-000000000046")   # IPersistFile
        obj = ctypes.c_void_p()
        hr = ole32.CoCreateInstance(ctypes.byref(clsid), None, 1,
                                    ctypes.byref(iid_link), ctypes.byref(obj))
        if hr != 0 or not obj:
            return False, "无法创建快捷方式对象（0x%08X）" % (hr & 0xFFFFFFFF)

        set_path = vtbl(obj, 20, ctypes.c_long, wt.LPCWSTR, ctypes.c_int)
        set_wd = vtbl(obj, 9, ctypes.c_long, wt.LPCWSTR)
        set_desc = vtbl(obj, 7, ctypes.c_long, wt.LPCWSTR)
        set_icon = vtbl(obj, 17, ctypes.c_long, wt.LPCWSTR, ctypes.c_int)
        release = vtbl(obj, 2, ctypes.c_ulong)
        qi = vtbl(obj, 0, ctypes.c_long, ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p))

        set_path(obj, target, 1)
        if workdir:
            set_wd(obj, workdir)
        if desc:
            set_desc(obj, desc)
        try:
            set_icon(obj, icon or target, 0)
        except Exception:
            pass

        pf = ctypes.c_void_p()
        if qi(obj, ctypes.byref(iid_file), ctypes.byref(pf)) != 0 or not pf:
            release(obj)
            return False, "无法写入快捷方式"
        save = vtbl(pf, 6, ctypes.c_long, wt.LPCWSTR, ctypes.c_int)
        os.makedirs(os.path.dirname(link_path), exist_ok=True)
        hr = save(pf, link_path, 1)
        vtbl(pf, 2, ctypes.c_ulong)(pf)
        release(obj)
        if hr != 0:
            return False, "写入失败（0x%08X）" % (hr & 0xFFFFFFFF)
        return True, link_path
    except Exception as e:
        return False, "创建失败：%s" % e


def _apply_shortcuts(desktop=False, menu=False):
    """按用户勾选创建桌面 / 开始菜单快捷方式。只在打包成 exe 时有意义。"""
    if os.name != "nt":
        return {"ok": False, "note": "只在 Windows 上创建快捷方式", "made": []}
    if not getattr(sys, "frozen", False):
        return {"ok": False, "note": "开发模式下不创建快捷方式", "made": []}
    target = sys.executable
    wd = os.path.dirname(target)
    made, fails = [], []
    name = "PDF隐私打码工具"
    if desktop:
        d = _known_folder("B4BFCC3A-DB2C-424C-B029-7FE99A87C641") or \
            os.path.join(os.path.expanduser("~"), "Desktop")
        ok, info = _create_shortcut(os.path.join(d, name + ".lnk"), target, wd,
                                    "本地离线 PDF 隐私信息自动打码", target)
        (made if ok else fails).append(info)
    if menu:
        base = os.path.join(os.environ.get("APPDATA") or os.path.expanduser("~"),
                            "Microsoft", "Windows", "Start Menu", "Programs")
        ok, info = _create_shortcut(os.path.join(base, name + ".lnk"), target, wd,
                                    "本地离线 PDF 隐私信息自动打码", target)
        (made if ok else fails).append(info)
    return {"ok": bool(made) or not fails, "made": made, "fails": fails,
            "note": "" if not fails else "；".join(fails)}


def _user_dirs():
    """候选的用户可用目录，按优先级排列。"""
    if _USER_DIRS_CACHE:
        return list(_USER_DIRS_CACHE)
    home = os.path.expanduser("~")
    cands = [_known_folder(g) for g, _ in _KNOWN_FOLDERS]
    cands += [os.path.join(home, "Downloads"), os.path.join(home, "Desktop"),
              os.path.join(home, "Documents"), home]
    out = []
    for c in cands:
        if c and os.path.isdir(c) and c not in out:
            out.append(c)
    if not out:
        out = [home]
    _USER_DIRS_CACHE[:] = out
    return list(out)


def _fallback_dir():
    for cand in _user_dirs():
        if os.path.isdir(cand):
            return cand
    return TMPROOT


def _default_out_dir(src_path):
    """没设置过保存位置时的默认目录：原 PDF 所在目录；临时上传则用「下载」。"""
    try:
        if not (src_path and os.path.abspath(src_path).startswith(os.path.abspath(TMPROOT))):
            d = os.path.dirname(os.path.abspath(src_path))
            if d and os.path.isdir(d):
                return d
    except Exception:
        pass
    return _fallback_dir()


def _settings_payload(src_path=None):
    cfg = _get_settings()
    hint = _default_out_dir(src_path) if src_path else _fallback_dir()
    saved = cfg["saveDir"]
    return {
        "saveDir": saved,
        "rememberDir": cfg["rememberDir"],
        "noAsk": cfg["noAsk"],
        "defaultDir": hint,
        # 已设过就用设置里的（哪怕目录暂时不存在，保存时会自动创建），否则跟随原文件
        "effectiveDir": saved or hint,
        "configured": bool(saved),
        "settingsPath": SETTINGS_PATH,
        "lang": cfg.get("lang", "zh"),
        # 长期关闭的类别 + 是否记住（只有勾了「记住」才用于下一次任务）
        "catsOff": list(cfg.get("catsOff") or []),
        "catsRemember": bool(cfg.get("catsRemember")),
        "maskSurname": bool(cfg.get("maskSurname")),
        "shortcutAsked": bool(cfg.get("shortcutAsked")),
        "desktopShortcut": bool(cfg.get("desktopShortcut")),
        "autoCheck": cfg.get("autoCheck", True),
        "updDismissed": cfg.get("updDismissed", ""),
        # 可选询问项：被设为「要问我」的类别 + 记住的选择
        "askTypes": list(cfg.get("askTypes") or []),
        "askChoices": dict(cfg.get("askChoices") or {}),
        # 全局「不打码关键词」：设置面板与文档都读这一份
        "whiteGlobal": [str(k) for k in (cfg.get("whiteGlobal") or [])],
        # 统一替换：模式 / 自定义映射 / 映射作用范围
        "replacePreset": cfg.get("replacePreset") or "off",
        "replaceMap": {str(k): str(v) for k, v in (cfg.get("replaceMap") or {}).items()},
        "replaceScope": cfg.get("replaceScope") or "doc",
        # 界面要列全部类别，顺序与识别结果一致
        "allTypes": list(TYPE_ORDER),
        "typeLabels": {t: TYPE_NAME.get(t, t) for t in TYPE_ORDER},
        "updateSource": cfg.get("updateSource", "auto"),
        # 实际会走哪个源（"auto" 时由系统语言 + 界面语言算出），界面用它高亮
        "resolvedSource": _upd.resolve_source(cfg.get("updateSource"), cfg.get("lang", "zh")),
        "version": VERSION,
        # 商店特供版：前端据此隐藏更新源选项、切换成「前往商店」口径
        "storeBuild": IS_STORE_BUILD,
        "storeUrl": STORE_URL,
        "storeVersion": store_version_text(VERSION),
    }


# ---------------------------------------------------------------------------
# Windows 原生「选择文件夹」对话框（ctypes 调 IFileDialog，零额外依赖）
# ---------------------------------------------------------------------------

def _pick_directory_posix(title, initial):
    """Linux 上的文件夹选择：借 zenity / kdialog，两个都没有就交回界面让用户手填。

    返回 (路径, 状态)，状态与 Windows 版一致："ok" / "cancel" / "error"。
    """
    import subprocess
    home = os.path.expanduser("~")
    start = initial or home
    cmds = [
        ["zenity", "--file-selection", "--directory", "--title", title,
         "--filename", start.rstrip("/") + "/"],
        ["kdialog", "--getexistingdirectory", start, "--title", title],
    ]
    for cmd in cmds:
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        except FileNotFoundError:
            continue
        except Exception:
            continue
        if r.returncode == 0 and (r.stdout or "").strip():
            return r.stdout.strip(), "ok"
        if r.returncode == 1:          # 用户按了取消
            return "", "cancel"
        return "", "error"
    return "", "error"


def _pick_directory(title="选择保存位置", initial=""):
    """弹出系统原生的文件夹选择框。

    返回 (路径, 状态)：状态 "ok" / "cancel" / "error"。
    实现在 ctypes 里手搓 COM 调用，避免引入 tkinter（单文件 exe 会因此胖 10MB）。
    Linux 没有这条 COM 路径，改走 zenity / kdialog。
    """
    if os.name != "nt":
        return _pick_directory_posix(title, initial)
    try:
        import ctypes
        from ctypes import wintypes as wt
    except Exception:
        return "", "error"

    class GUID(ctypes.Structure):
        _fields_ = [("Data1", wt.DWORD), ("Data2", wt.WORD), ("Data3", wt.WORD),
                    ("Data4", ctypes.c_ubyte * 8)]

    def _guid(text):
        g = GUID()
        ctypes.memmove(ctypes.byref(g), uuid.UUID(text).bytes_le, 16)
        return g

    CLSID_FILE_OPEN = _guid("DC1C5A9C-E88A-4DDE-A5A1-60F82A20AEF7")
    IID_IFILE_DIALOG = _guid("42F85136-DB7E-439C-85F1-E4075D135FC8")
    IID_ISHELL_ITEM = _guid("43826D1E-E718-42EE-BC55-A1E261C37BFE")

    FOS_PICKFOLDERS = 0x00000020
    FOS_FORCEFILESYSTEM = 0x00000040
    FOS_PATHMUSTEXIST = 0x00000800
    SIGDN_FILESYSPATH = 0x80058000
    ERROR_CANCELLED = 0x800704C7

    def vtbl(obj, index, restype, *argtypes):
        """取 COM 对象的第 index 个虚函数。"""
        table = ctypes.cast(obj, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p)))[0]
        proto = ctypes.WINFUNCTYPE(restype, ctypes.c_void_p, *argtypes)
        return proto(table[index])

    ole32 = ctypes.windll.ole32
    shell32 = ctypes.windll.shell32
    ole32.CoInitializeEx.argtypes = [ctypes.c_void_p, wt.DWORD]
    ole32.CoInitializeEx.restype = ctypes.c_long
    ole32.CoCreateInstance.argtypes = [ctypes.c_void_p, ctypes.c_void_p, wt.DWORD,
                                       ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
    ole32.CoCreateInstance.restype = ctypes.c_long
    ole32.CoTaskMemFree.argtypes = [ctypes.c_void_p]
    ole32.CoTaskMemFree.restype = None

    pdlg = ctypes.c_void_p()
    item = ctypes.c_void_p()
    ctx = ctypes.c_void_p()
    hr_init = ole32.CoInitializeEx(None, 2)  # COINIT_APARTMENTTHREADED
    try:
        hr = ole32.CoCreateInstance(ctypes.byref(CLSID_FILE_OPEN), None, 1,
                                    ctypes.byref(IID_IFILE_DIALOG), ctypes.byref(pdlg))
        if hr != 0 or not pdlg:
            return "", "error"

        get_options = vtbl(pdlg, 10, ctypes.c_long, ctypes.POINTER(wt.DWORD))
        set_options = vtbl(pdlg, 9, ctypes.c_long, wt.DWORD)
        opts = wt.DWORD(0)
        if get_options(pdlg, ctypes.byref(opts)) == 0:
            set_options(pdlg, wt.DWORD(
                opts.value | FOS_PICKFOLDERS | FOS_FORCEFILESYSTEM | FOS_PATHMUSTEXIST))

        set_title = vtbl(pdlg, 17, ctypes.c_long, ctypes.c_wchar_p)
        set_title(pdlg, title)

        # 初始定位到上次用的目录
        start = initial if (initial and os.path.isdir(initial)) else _fallback_dir()
        try:
            shell32.SHCreateItemFromParsingName.argtypes = [
                ctypes.c_wchar_p, ctypes.c_void_p, ctypes.c_void_p,
                ctypes.POINTER(ctypes.c_void_p)]
            shell32.SHCreateItemFromParsingName.restype = ctypes.c_long
            if shell32.SHCreateItemFromParsingName(
                    start, None, ctypes.byref(IID_ISHELL_ITEM), ctypes.byref(item)) == 0 and item:
                set_folder = vtbl(pdlg, 12, ctypes.c_long, ctypes.c_void_p)
                set_folder(pdlg, item)
        except Exception:
            pass

        show = vtbl(pdlg, 3, ctypes.c_long, ctypes.c_void_p)
        owner = None
        try:
            # 挂在当前前台窗口（通常是浏览器）上，避免对话框被浏览器挡住
            fg = ctypes.windll.user32.GetForegroundWindow()
            if fg:
                owner = ctypes.c_void_p(fg)
        except Exception:
            owner = None
        hr = show(pdlg, owner)
        if hr != 0:
            # 0x800704C7 = 用户点了取消，属正常操作
            return "", ("cancel" if (hr & 0xFFFFFFFF) == ERROR_CANCELLED else "error")

        get_result = vtbl(pdlg, 20, ctypes.c_long, ctypes.POINTER(ctypes.c_void_p))
        picked = ctypes.c_void_p()
        if get_result(pdlg, ctypes.byref(picked)) != 0 or not picked:
            return "", "error"

        try:
            get_name = vtbl(picked, 5, ctypes.c_long, wt.DWORD,
                            ctypes.POINTER(ctypes.c_wchar_p))
            buf = ctypes.c_wchar_p()
            if get_name(picked, wt.DWORD(SIGDN_FILESYSPATH), ctypes.byref(buf)) != 0:
                return "", "error"
            path = buf.value or ""
            try:
                ole32.CoTaskMemFree(ctypes.cast(buf, ctypes.c_void_p))
            except Exception:
                pass
        finally:
            vtbl(picked, 2, ctypes.c_ulong)(picked)

        return (path, "ok" if path else "cancel")
    except Exception:
        return "", "error"
    finally:
        try:
            if pdlg:
                vtbl(pdlg, 2, ctypes.c_ulong)(pdlg)
        except Exception:
            pass
        try:
            if item:
                vtbl(item, 2, ctypes.c_ulong)(item)
        except Exception:
            pass
        try:
            if hr_init == 0:
                ctypes.windll.ole32.CoUninitialize()
        except Exception:
            pass


def _ensure_dir(path):
    """确认目录可用；不存在就尝试建。返回 (目录, 错误信息)。"""
    p = (path or "").strip().strip('"').strip("'")
    if not p:
        return "", "请先选择保存位置"
    p = os.path.abspath(os.path.expandvars(os.path.expanduser(p)))
    if os.path.isfile(p):
        return "", "这个路径是一个文件，请选择文件夹"
    if not os.path.isdir(p):
        try:
            os.makedirs(p, exist_ok=True)
        except Exception as e:
            return "", "无法创建这个文件夹：%s" % e
    if not os.access(p, os.W_OK):
        return "", "这个文件夹没有写入权限"
    return p, ""


def _unique_path(folder, base, suffix):
    p = os.path.join(folder, base + suffix + ".pdf")
    i = 2
    while os.path.exists(p):
        p = os.path.join(folder, base + suffix + " (%d).pdf" % i)
        i += 1
    return p


def _unique_file(folder, name):
    """同目录下重名自动加序号，**保留原扩展名**（_unique_path 只认 .pdf）"""
    stem, ext = os.path.splitext(name)
    p = os.path.join(folder, name)
    i = 2
    while os.path.exists(p):
        p = os.path.join(folder, "%s (%d)%s" % (stem, i, ext))
        i += 1
    return p


def _output_dir(src_path):
    return _default_out_dir(src_path)


def _preview_jpeg(state, pno, zoom, sel, show_mask, hi, erasers=None, show_boxes=True):
    sel = state.filter_ids(sel)
    """渲染预览页，编码成 JPEG 返回。

    以前走 PNG：2 倍缩放下实测 172 ms / 1166 KB，3 倍放大 399 ms。预览是
    每次翻页、每次改选框都要重来的操作，这段编码比渲染本身还贵——翻页卡顿
    的主因就在这里。
    改 JPEG q90 + 4:4:4 之后：同样 2 倍缩放 6 ms / 254 KB（编码快 29 倍、
    体积小 78%），3 倍 14 ms。4:4:4 不做色度下采样，正文细笔画不会出彩边；
    马赛克块本身就是大色块，压缩比更高。
    注意只用于「看」，导出仍走 _build_output 里的原图元 + PNG patch，两条
    路径不共用代码，所以这里的有损压缩不会污染成品。
    """
    page = state.doc[pno]
    zoom = max(0.5, min(3.0, float(zoom)))
    pix = page.get_pixmap(matrix=Matrix(zoom, zoom), alpha=False)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    # 橡皮擦统一解析成 (矩形, 序号)：后面的「恢复像素」和「标记框挖空」
    # 必须用同一份，否则会出现「导出已擦、预览还留着红框」的两套结果。
    eraser_items = []
    for item in (erasers or []):
        if isinstance(item, (tuple, list)) and len(item) == 2 \
                and not isinstance(item[0], (int, float)):
            rr, eseq = Rect(item[0]), int(item[1])
        else:
            rr, eseq = Rect(item), 1 << 30
        eraser_items.append((rr, eseq))
    if show_mask:
        paint = []
        reps = []
        for f in state.findings:
            if f["page"] != pno or f["id"] not in sel:
                continue
            # 统一替换 / 占位符：预览里也不涂马赛克，改为「白底 + 替换文字」，
            # 与导出的观感一致（导出那边同样是抹掉原文再写字）。
            v = f.get("_rep")
            if v:
                reps.append((f, _mask_pad(_mask_env(Rect(f["rect"]), page)), v))
                continue
            # 与导出同一套几何：命中框再向外放一圈，否则预览上还能看到笔画边缘，
            # 用户会以为没打全（预览与导出的观感必须一致）
            paint.append((f, _mask_env(Rect(f["rect"]), page)))
        # 同行同带：与 redact() 同一套顺序（先量墨迹、再对齐、最后外扩）
        if paint:
            snapped = _snap_line_bands([r for _, r in paint])
            paint = [(f, _mask_pad(r))
                     for (f, _), r in zip(paint, snapped)]
        for f, r in paint:
            box = (int(round(r.x0 * zoom)), int(round(r.y0 * zoom)),
                   int(round(r.x1 * zoom)), int(round(r.y1 * zoom)))
            x0, y0 = max(0, box[0]), max(0, box[1])
            x1, y1 = min(img.width, box[2]), min(img.height, box[3])
            if x1 - x0 > 1 and y1 - y0 > 1:
                crop = img.crop((x0, y0, x1, y1))
                block = max(3, int(round(r.height * zoom * MASK_BLOCK_RATIO)))
                img.paste(_pixelate(crop, block, seed=abs(hash(f["id"])),
                                    flatten=0.42), (x0, y0))
        # 替换项：白底 + 文字（落款字号按框高缩放，与导出同一套算法）
        for f, r, txt in reps:
            box = (int(round(r.x0 * zoom)), int(round(r.y0 * zoom)),
                   int(round(r.x1 * zoom)), int(round(r.y1 * zoom)))
            x0, y0 = max(0, box[0]), max(0, box[1])
            x1, y1 = min(img.width, box[2]), min(img.height, box[3])
            if x1 - x0 <= 1 or y1 - y0 <= 1:
                continue
            dr = ImageDraw.Draw(img)
            dr.rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], fill=(255, 255, 255))
            _draw_cjk(dr, (x0, y0, x1, y1), txt)
    # 橡皮擦：只把划过的小块恢复成打码前的样子，标记框与相邻号码都还在。
    # 与 redact 同一套规则——擦除不越过「画它之后才出现的框」，否则预览与
    # 导出会给出两个不同的结果（预览看着打了码、导出其实没打）。
    for rr, eseq in eraser_items:
        clip = rr & page.rect
        if clip.is_empty or clip.width < 0.5 or clip.height < 0.5:
            continue
        holes = [Rect(f["rect"]) for f in state.findings
                 if f["page"] == pno and int(f.get("seq", 0)) > eseq
                 and not (Rect(f["rect"]) & clip).is_empty]
        for piece in (_rect_subtract(clip, holes) if holes else [clip]):
            if piece.width < 0.5 or piece.height < 0.5:
                continue
            try:
                q = page.get_pixmap(clip=piece, matrix=Matrix(zoom, zoom), alpha=False)
                img.paste(Image.frombytes("RGB", (q.width, q.height), q.samples),
                          (int(round(piece.x0 * zoom)), int(round(piece.y0 * zoom))))
            except Exception:
                pass
    if show_boxes:
        dr = ImageDraw.Draw(img, "RGBA")
        for f in state.findings:
            if f["page"] != pno:
                continue
            # 被橡皮擦恢复的区域不再画边框/底色：预览与导出一致，
            # 也避免用户看到「已经擦掉了，却还残留一圈红/黑框」。
            fseq = int(f.get("seq", 0))
            cuts = [rr for rr, eseq in eraser_items
                    if eseq > fseq and not (Rect(f["rect"]) & rr).is_empty]
            parts = _rect_subtract(Rect(f["rect"]), cuts) if cuts else [Rect(f["rect"])]
            if not parts:
                continue
            c = TYPE_COLOR.get(f["type"], (120, 120, 120))
            for r in parts:
                box = [r.x0 * zoom, r.y0 * zoom, r.x1 * zoom, r.y1 * zoom]
                if f["id"] in sel:
                    dr.rectangle(box, outline=c + (255,), width=2, fill=c + (34,))
                else:
                    dr.rectangle(box, outline=(160, 166, 178, 210), width=1)
                if hi and f["id"] == hi:
                    dr.rectangle([box[0] - 3, box[1] - 3, box[2] + 3, box[3] + 3],
                                 outline=(255, 64, 96, 255), width=2)
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=90, subsampling=0)
    return buf.getvalue()


# ---------------------------------------------------------------------------
# 按页导出：与安卓端 core/PageExport.kt 同一套规则
#
# 三种方式、两种图片格式、同一套文件名，两端行为必须一致——用户在电脑上
# 看到「第 1-3-4 页.pdf」，在手机上导出同样的选择，应该拿到同名的文件。
# ---------------------------------------------------------------------------
PAGE_MERGED = 0          # 选中的页按顺序合并成一个 PDF
PAGE_PDFS = 1            # 每页一个独立 PDF
PAGE_IMAGES = 2          # 每页一张图片
PAGE_FMT_PNG = 0
PAGE_FMT_JPG = 1
IMAGE_EXPORT_DPI = 200   # 单页图片的分辨率（安卓端 160 dpi，桌面屏大、按 200 出图更清楚）


def _page_bad_chars(name):
    return re.sub(r'[\\/:*?"<>|\x00-\x1f]', "_", name or "")


def _page_base_name(doc_name):
    raw = os.path.splitext(os.path.basename(doc_name or ""))[0]
    s = _page_bad_chars(raw).strip().strip(".")
    if not s:
        s = "PDF"
    # 各家文件系统的名字长度限制不一致，中文按 3 字节算很容易越界
    return s[:48]


def _sanitize_pages(pages, total):
    """去重、保序（点选顺序）、剔除越界——与安卓 PageExport.sanitize 一致。

    顺序就是用户点选顺序：先点 3 再点 1，导出来就是 3、1。
    越界页码（恢复草稿后文档变短）直接丢掉，绝不把 -1 传进渲染器。
    """
    out, seen = [], set()
    for p in pages or []:
        try:
            p = int(p)
        except Exception:
            continue
        if 0 <= p < total and p not in seen:
            seen.add(p)
            out.append(p)
    return out


def _page_ext(mode, fmt):
    if mode == PAGE_IMAGES:
        return "jpg" if int(fmt) == PAGE_FMT_JPG else "png"
    return "pdf"


def _page_file_name(base, page0, mode, fmt):
    return "%s_第%d页.%s" % (base, page0 + 1, _page_ext(mode, fmt))


def _page_tag(pages, sep="、"):
    """页码串：连续页写区间，断开的地方用 sep。

    只导出第 1 页和第 4 页时不能写「第1-4页」——那读起来像 1 到 4 页全都导出了。
    连续性按**列表里的相邻两项**判断（列表是点选顺序），所以点 2、3、1 得「2-3、1」。
    """
    if not pages:
        return ""
    segs = []
    start = prev = pages[0]
    for p in pages[1:]:
        if p == prev + 1:
            prev = p
            continue
        segs.append((start, prev))
        start = prev = p
    segs.append((start, prev))
    return sep.join("%d" % (a + 1) if a == b else "%d-%d" % (a + 1, b + 1)
                    for a, b in segs)


def _merged_file_name(base, pages, mode, fmt):
    ext = _page_ext(mode, fmt)
    # 只选了一页时不留「第3-3页」这种别扭名字
    if mode != PAGE_IMAGES and len(pages) == 1:
        if _L("", "1"):
            return "%s_p%d.%s" % (base, pages[0] + 1, ext)
        return "%s_第%d页.%s" % (base, pages[0] + 1, ext)
    if len(pages) <= 6:
        # 非连续页不能用「第1-4页」：只选了第 1、4 页时，这个名字会被读成
        # 「第 1 页到第 4 页」。连续的才用「-」，断开的用顿号（英文用逗号）。
        if _L("", "1"):
            return "%s_p%s.%s" % (base, _page_tag(pages, ","), ext)
        return "%s_第%s页.%s" % (base, _page_tag(pages), ext)
    if _L("", "1"):
        return "%s_%dpages.%s" % (base, len(pages), ext)
    return "%s_已选%d页.%s" % (base, len(pages), ext)


def _build_page_export(state, ids, pages, mode, fmt, out_dir="", erasers=None, job=None):
    ids = state.filter_ids(ids)
    """按页导出：合并 PDF / 逐页 PDF / 逐页图片。

    先全部写进目标目录下的临时文件夹，**全部成功**才改名搬进目标目录；
    中途失败把临时文件夹整个删掉。安卓端是「建一个记一个、失败全删」，
    这里用临时目录达到同样效果，且不会在用户目录里留下半截文件。
    """
    total = state.doc.page_count if hasattr(state, "doc") and state.doc is not None else 0
    clean = _sanitize_pages(pages, total)
    if not clean:
        raise ValueError("请先选择要导出的页码" if total > 0 else "这份文档没有可导出的页面")
    mode = int(mode)
    fmt = int(fmt)
    if mode not in (PAGE_MERGED, PAGE_PDFS, PAGE_IMAGES):
        mode = PAGE_MERGED
    if fmt not in (PAGE_FMT_PNG, PAGE_FMT_JPG):
        fmt = PAGE_FMT_PNG

    folder, err = _ensure_dir(out_dir or _default_out_dir(state.path))
    if err:
        raise ValueError(err)
    sel = [f for f in state.findings
           if f["id"] in set(ids) and f["page"] in set(clean)]
    state.attach_replace(sel)
    # 只打要导出的那几页：整份重打一遍再抽页，页数多时白等很久。
    # 没被导出的页上的命中与成品无关，不计进这次的「处理 N 处」。
    base = _page_base_name(state.name)

    src = open_doc(state.path)
    work, made = load_normalized(src)
    if not made:
        work = src
    else:
        src.close()

    tmp = ""
    final = []
    try:
        if sel:
            # 打码范围 = 当前勾选的全部命中，与「生成打码 PDF」完全同一口径；
            # 选页只决定输出哪些页，不改变打哪几处。
            redact(work, sel, erasers=erasers, job=job)
        if job is not None:
            job.title = "正在导出…"
            job.title_en = "Exporting…"
            job.report(frac=1.0, overall=0.93)

        tmp = tempfile.mkdtemp(prefix=".pdfmask_export_", dir=folder)
        made_paths = []
        if mode == PAGE_MERGED:
            out = new_doc()
            for p in clean:
                out.insert_pdf(work, from_page=p, to_page=p)
            path = os.path.join(tmp, _merged_file_name(base, clean, mode, fmt))
            out.save(path, garbage=4, deflate=True, clean=True)
            out.close()
            made_paths.append(path)
        elif mode == PAGE_PDFS:
            for k, p in enumerate(clean):
                if job is not None:
                    job.checkpoint()
                    job.begin_page(k + 1, len(clean))
                d = new_doc()
                d.insert_pdf(work, from_page=p, to_page=p)
                path = os.path.join(tmp, _page_file_name(base, p, mode, fmt))
                d.save(path, garbage=4, deflate=True, clean=True)
                d.close()
                made_paths.append(path)
                if job is not None:
                    job.report(
                        frac=1.0, overall=0.30 + 0.60 * (k + 1) / len(clean))
        else:
            for k, p in enumerate(clean):
                if job is not None:
                    job.checkpoint()
                    job.begin_page(k + 1, len(clean))
                zoom = IMAGE_EXPORT_DPI / 72.0
                pix = work[p].get_pixmap(matrix=Matrix(zoom, zoom), alpha=False)
                img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                path = os.path.join(tmp, _page_file_name(base, p, mode, fmt))
                if fmt == PAGE_FMT_JPG:
                    img.save(path, "JPEG", quality=95, subsampling=0)
                else:
                    img.save(path, "PNG", optimize=True)
                made_paths.append(path)
                if job is not None:
                    job.report(
                        frac=1.0, overall=0.30 + 0.60 * (k + 1) / len(clean))

        # 全部成功：搬进目标目录（重名自动加序号，与安卓 uniqueName 一致）
        for p in made_paths:
            dst = _unique_file(folder, os.path.basename(p))
            shutil.move(p, dst)
            final.append(dst)
    except Exception:
        for p in final:      # 已经搬过去的也删掉，别留半套文件
            try:
                os.remove(p)
            except Exception:
                pass
        raise
    finally:
        if tmp:
            shutil.rmtree(tmp, True)
        try:
            work.close()
        except Exception:
            pass

    if job is not None:
        job.report(frac=1.0, overall=1.0)
    tok = uuid.uuid4().hex[:16]
    stats = {}
    for f in sel:
        lab = TYPE_NAME.get(f["type"], f["type"])
        stats[lab] = stats.get(lab, 0) + 1
    OUTS[tok] = final[0] if final else folder
    return {
        "token": tok,
        "path": final[0] if final else folder,
        "dir": folder,
        "name": os.path.basename(final[0]) if final else "",
        "files": [{"name": os.path.basename(p), "size": os.path.getsize(p)}
                  for p in final],
        "size": sum(os.path.getsize(p) for p in final),
        "count": len(sel),
        "stats": stats,
        "pages": total,
        "hitPages": len(set(f["page"] for f in sel)),
        "pageCount": len(clean),
        "mode": mode,
        "format": fmt,
        "dropped": len(list(pages or [])) - len(clean),
    }


def _build_output(state, ids, out_dir="", erasers=None, job=None):
    ids = state.filter_ids(ids)
    sel = [f for f in state.findings if f["id"] in set(ids)]
    if not sel:
        raise ValueError("没有选中需要打码或替换的内容")
    state.attach_replace(sel)
    folder, err = _ensure_dir(out_dir or _default_out_dir(state.path))
    if err:
        raise ValueError(err)
    src = open_doc(state.path)
    work, _made = load_normalized(src)
    if not _made:
        work = src
    else:
        src.close()
    redact(work, sel, erasers=erasers, job=job)
    if job is not None:
        job.title = "正在保存…"
        job.title_en = "Saving…"
        job.report(frac=1.0, overall=0.92)
    total_pages = work.page_count
    base = os.path.splitext(state.name)[0]
    outp = _unique_path(folder, base, "_已打码")
    try:
        work.save(outp, garbage=4, deflate=True, clean=True)
    except Exception as e:
        work.close()
        raise ValueError("保存失败：%s\n请换一个保存位置，或关掉正在打开的同名文件再试" % e)
    work.close()
    if job is not None:
        job.report(frac=1.0, overall=1.0)
    tok = uuid.uuid4().hex[:16]
    stats = {}
    for f in sel:
        lab = TYPE_NAME.get(f["type"], f["type"])
        stats[lab] = stats.get(lab, 0) + 1
    OUTS[tok] = outp
    return {
        "token": tok,
        "path": outp,
        "dir": os.path.dirname(outp),
        "name": os.path.basename(outp),
        "size": os.path.getsize(outp),
        "count": len(sel),
        "stats": stats,
        "pages": total_pages,
        "hitPages": len(set(f["page"] for f in sel)),
    }


class QuietServer(http.server.ThreadingHTTPServer):
    daemon_threads = True
    last_seen = time.time()

    def handle_error(self, request, client_address):
        import sys as _sys
        if _sys.exc_info()[0] in (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
            return
        super().handle_error(request, client_address)


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "PDFMask/1.0"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        pass

    # ---- helpers -------------------------------------------------------
    def _send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        try:
            self.server.last_seen = time.time()
        except Exception:
            pass
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _json(self, obj, code=200):
        self._send(code, json.dumps(obj, ensure_ascii=False))

    def _err(self, msg, code=400):
        self._json({"error": str(msg)}, code)

    def _authed(self):
        if self.headers.get("X-Token") != SERVE_TOKEN:
            self._err("unauthorized", 403)
            return False
        host = (self.headers.get("Host") or "").split(":")[0]
        if host not in ("127.0.0.1", "localhost"):
            self._err("bad host", 403)
            return False
        return True

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        chunks = []
        left = n
        while left > 0:
            b = self.rfile.read(min(65536, left))
            if not b:
                break
            chunks.append(b)
            left -= len(b)
        return b"".join(chunks)

    # ---- routes --------------------------------------------------------
    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        if u.path in ("/", "/index.html"):
            html = HTML_UI.replace("__TOKEN__", SERVE_TOKEN).replace(
                "__BOOT__", json.dumps(BOOT_PATH, ensure_ascii=False)).replace(
                "__VERSION__", VERSION).replace(
                "__AUTHOR__", AUTHOR).replace(
                "__DEVELOPER__", DEVELOPER).replace(
                "__DEVELOPER_NOTE__", DEVELOPER_NOTE).replace(
                "__LICENSE__", LICENSE_NAME).replace(
                "__URL__", PROJECT_URL).replace(
                "__URLGITEE__", GITEE_URL).replace(
                "__SITE__", SITE_URL).replace(
                "__SITE_SHORT__", URL_SHORT_SITE).replace(
                "__CREDIT__", CREDIT_LINE).replace(
                "__URLSHORT__", URL_SHORT).replace(
                "__URLSHORT_GITEE__", URL_SHORT_GITEE).replace(
                "__THANKS__", QR_PNG_B64)
            self._send(200, html, "text/html; charset=utf-8")
            return
        if u.path == "/favicon.ico":
            self._send(204, b"", "image/x-icon")
            return
        if u.path == "/api/ping":
            self._json({"ok": True})
            return
        if u.path == "/api/job":
            # 前端 250ms 拉一次，用来画两条进度条。任务不存在 = 没在跑。
            if not self._authed():
                return
            j = job_current()
            return self._json(j.status() if j is not None else {"active": False})
        if u.path == "/api/check_update":
            # GET / POST 都收：前端一直用 GET（api() 不带 method），
            # 早先只注册了 POST，导致手动检查拿到 404 —— v1.4.2 一并修掉。
            if not self._authed():
                return
            return self._json(check_update())
        if u.path == "/api/selfupdate/scan":
            # 只读：看看「下载 / 桌面」里有没有已下载的新版，供前端提示替换
            if not self._authed():
                return
            return self._json(selfupdate_scan())
        if u.path == "/api/settings":
            if not self._authed():
                return
            st = DOCS.get(q.get("doc", [""])[0])
            return self._json(_settings_payload(st.path if st else None))
        # ---- 运行日志：只读接口 ----
        if u.path == "/api/logs/meta":
            if not self._authed():
                return
            # 同一个崩溃只提示一次：提示过后把会话 id 记进设置，刷新页面也不再弹
            prev_sid = _log.prev_session()
            seen = (_get_settings().get("crashSeen") or "")
            return self._json({
                "session": _log.session_id(),
                "days": _log.list_days(),
                "dir": _log.log_dir(),
                "keepDays": _log.KEEP_DAYS,
                "sizeKB": round(_log.total_size() / 1024.0, 1),
                "version": VERSION,
                "prevCrashed": bool(_log.prev_crashed() and prev_sid and prev_sid != seen),
                "prevSession": prev_sid,
            })
        if u.path == "/api/logs/session":
            if not self._authed():
                return
            return self._json({"text": "\n".join(_log.session_lines()),
                               "session": _log.session_id()})
        if u.path == "/api/logs/day":
            if not self._authed():
                return
            date = (q.get("date", [""])[0] or "").strip()
            return self._json({"date": date, "text": _log.read_day(date)})
        if u.path == "/api/logs/range":
            if not self._authed():
                return
            start = (q.get("start", [""])[0] or "").strip()
            end = (q.get("end", [""])[0] or start).strip()
            return self._json({"start": start, "end": end,
                               "text": _log.read_range(start, end)})
        if u.path == "/api/logs/since":
            if not self._authed():
                return
            try:
                y = int(q.get("y", ["0"])[0]); mo = int(q.get("m", ["1"])[0])
                d = int(q.get("d", ["1"])[0]); h = int(q.get("h", ["0"])[0])
                mi = int(q.get("mi", ["0"])[0])
            except Exception:
                return self._err("时间参数无效")
            return self._json({"text": _log.read_since(y, mo, d, h, mi)})
        if u.path == "/api/preview":
            try:
                st = DOCS.get(q.get("doc", [""])[0])
                if not st:
                    return self._err("文档已失效，请重新选择文件", 404)
                pno = max(0, min(st.doc.page_count - 1, int(q.get("page", ["0"])[0])))
                zoom = float(q.get("zoom", ["1.2"])[0])
                sel = set(x for x in (q.get("sel", [""])[0]).split(",") if x)
                mask = q.get("mask", ["1"])[0] == "1"
                hi = q.get("hi", [""])[0]
                er = []
                for chunk in q.get("er", [""])[0].split(";"):
                    if not chunk:
                        continue
                    try:
                        vals = [float(x) for x in chunk.split(",")]
                        if len(vals) >= 4:
                            er.append((Rect(*vals[:4]),
                                       int(vals[4]) if len(vals) > 4 else 1 << 30))
                    except Exception:
                        continue
                img_bytes = _preview_jpeg(
                    st, pno, zoom, sel, mask, hi, er,
                    show_boxes=q.get("boxes", ["1"])[0] != "0")
                self._send(200, img_bytes, "image/jpeg")
            except Exception as e:
                self._err(e, 500)
            return
        if u.path == "/api/download":
            tok = q.get("token", [""])[0]
            p = OUTS.get(tok)
            if not p or not os.path.exists(p):
                return self._err("文件不存在", 404)
            data = open(p, "rb").read()
            fn = urllib.parse.quote(os.path.basename(p))
            self._send(200, data, "application/pdf",
                       {"Content-Disposition": "attachment; filename*=UTF-8''%s" % fn})
            return
        self._err("not found", 404)

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        if not self._authed():
            return
        try:
            if u.path == "/api/job/pause":
                j = job_current()
                if j is not None:
                    j.pause()
                return self._json(j.status() if j is not None else {"active": False})
            if u.path == "/api/job/resume":
                j = job_current()
                if j is not None:
                    j.resume()
                return self._json(j.status() if j is not None else {"active": False})
            if u.path == "/api/job/stop":
                j = job_current()
                if j is not None:
                    j.stop()
                return self._json(j.status() if j is not None else {"active": False})
            if u.path == "/api/upload":
                return self._upload()
            if u.path == "/api/open":
                data = json.loads(self._body() or b"{}")
                return self._open_path(data.get("path", ""))
            if u.path == "/api/manual":
                data = json.loads(self._body() or b"{}")
                st = DOCS.get(data.get("doc", ""))
                if not st:
                    return self._err("文档已失效")
                r = [float(v) for v in data["rect"]]
                st.manual_n += 1
                st.edit_seq += 1
                fid = "m%d" % st.manual_n
                st.findings.append({
                    "id": fid, "type": "manual", "text": "",
                    "rect": Rect(r[0], r[1], r[2], r[3]),
                    "page": int(data.get("page", 0)), "note": "手动框选",
                    "seq": st.edit_seq,
                })
                return self._json({"ok": True, "id": fid, "seq": st.edit_seq})
            if u.path == "/api/namescope":
                # 姓名打码范围：只遮名字 / 连姓氏一起遮。
                # 两个矩形在识别期就算好了，这里只对调，不重新识别。
                data = json.loads(self._body() or b"{}")
                st = DOCS.get(data.get("doc", ""))
                if not st:
                    return self._err("文档已失效")
                on = bool(data.get("includeSurname"))
                changed = st.set_name_full(on)
                try:
                    _update_settings(maskSurname=on)
                except Exception:
                    pass
                return self._json({"ok": True, "nameFull": st.name_full,
                                   "changed": changed})
            if u.path == "/api/unmanual":
                # 撤销手动框选：撤一步只删掉那一块的 id，重置则整批清空。
                # 手动框是唯一由服务端保存的编辑，撤销/重置必须回来说一声，
                # 否则预览里那块还会被打码。
                data = json.loads(self._body() or b"{}")
                st = DOCS.get(data.get("doc", ""))
                if not st:
                    return self._err("文档已失效")
                if data.get("all"):
                    st.findings = [f for f in st.findings if f.get("type") != "manual"]
                    st.erasers = {}
                else:
                    ids = set(x for x in (data.get("ids") or [])
                              if isinstance(x, str) and x)
                    if ids:
                        st.findings = [f for f in st.findings if not (
                            f.get("type") == "manual" and f.get("id") in ids)]
                left = sum(1 for f in st.findings if f.get("type") == "manual")
                return self._json({"ok": True, "left": left})
            if u.path in ("/api/erase", "/api/erase/undo"):
                data = json.loads(self._body() or b"{}")
                st = DOCS.get(data.get("doc", ""))
                if not st:
                    return self._err("文档已失效")
                pno = int(data.get("page", 0))
                if u.path.endswith("undo"):
                    lst = st.erasers.get(pno, [])
                    if lst:
                        lst.pop()
                    return self._json({"ok": True, "left": len(lst)})
                r = [float(v) for v in data["rect"]]
                # 序号取「此刻」的 edit_seq：擦除永远发生在最后一次新增之后，
                # 所以擦除只影响这之前存在的打码块，之后补画的框照样打码。
                st.erasers.setdefault(pno, []).append(Rect(*r))
                return self._json({"ok": True, "count": len(st.erasers[pno]),
                                   "seq": st.edit_seq})
            if u.path == "/api/render":
                data = json.loads(self._body() or b"{}")
                st = DOCS.get(data.get("doc", ""))
                if not st:
                    return self._err("文档已失效")
                out_dir = data.get("dir") or ""
                erasers = {}
                for k, rects in (data.get("erasers") or {}).items():
                    try:
                        lst = []
                        for r in rects:
                            vals = [float(v) for v in r]
                            seq = int(vals[4]) if len(vals) > 4 else 1 << 30
                            lst.append((Rect(*vals[:4]), seq))
                        erasers[int(k)] = lst
                    except Exception:
                        continue
                job = job_new("mask", "正在打码", "Masking")
                try:
                    if data.get("pages") is not None:
                        # 按页导出：pages 是用户点选的页（0 基，顺序即输出顺序），
                        # mode/fmt 见 PAGE_* 常量
                        res = _build_page_export(
                            st, data.get("ids", []), data.get("pages") or [],
                            data.get("mode", PAGE_MERGED),
                            data.get("format", PAGE_FMT_PNG),
                            out_dir, erasers, job=job)
                    else:
                        res = _build_output(st, data.get("ids", []), out_dir, erasers, job=job)
                except JobCancelled:
                    job.finish()
                    _log.warn("用户中止了打码")
                    return self._err("已停止")
                except Exception:
                    job.finish()
                    _log.exception("打码导出")
                    raise
                job.finish()
                _log.info("打码完成，处理 %d 处，已导出" % len(data.get("ids", [])))
                # 记住用户这次的选择（勾选项只影响「下次」，不改变本次结果）
                kw = {}
                if data.get("remember"):
                    kw["rememberDir"] = True
                    kw["saveDir"] = res["dir"]
                if data.get("noAsk"):
                    kw["rememberDir"] = True
                    kw["noAsk"] = True
                    kw["saveDir"] = res["dir"]
                if kw:
                    _update_settings(**kw)
                return self._json(res)
            if u.path == "/api/pickdir":
                data = json.loads(self._body() or b"{}")
                path, status = _pick_directory(
                    "选择打码后 PDF 的保存位置", data.get("initial") or "")
                return self._json({"path": path, "status": status})
            if u.path == "/api/settings":
                data = json.loads(self._body() or b"{}")
                kw = {}
                if isinstance(data.get("saveDir"), str):
                    kw["saveDir"] = data["saveDir"].strip().strip('"')
                if "rememberDir" in data:
                    kw["rememberDir"] = bool(data["rememberDir"])
                if "noAsk" in data:
                    kw["noAsk"] = bool(data["noAsk"])
                if data.get("lang") in ("zh", "en"):
                    kw["lang"] = data["lang"]
                if "autoCheck" in data:
                    kw["autoCheck"] = bool(data["autoCheck"])
                if data.get("updateSource") in UPDATE_SOURCES:
                    kw["updateSource"] = data["updateSource"]
                if isinstance(data.get("catsOff"), list):
                    kw["catsOff"] = [c for c in data["catsOff"]
                                     if isinstance(c, str) and c in TYPE_NAME]
                if "maskSurname" in data:
                    kw["maskSurname"] = bool(data["maskSurname"])
                if "catsRemember" in data:
                    kw["catsRemember"] = bool(data["catsRemember"])
                if "shortcutAsked" in data:
                    kw["shortcutAsked"] = bool(data["shortcutAsked"])
                if "desktopShortcut" in data:
                    kw["desktopShortcut"] = bool(data["desktopShortcut"])
                if "updDismissed" in data:
                    kw["updDismissed"] = str(data["updDismissed"] or "")[:32]
                if isinstance(data.get("askTypes"), list):
                    kw["askTypes"] = [t for t in data["askTypes"]
                                      if isinstance(t, str) and t in TYPE_NAME]
                if isinstance(data.get("askChoices"), dict):
                    kw["askChoices"] = {str(k): v for k, v in data["askChoices"].items()
                                        if k in TYPE_NAME and v in ("all", "skip")}
                if isinstance(data.get("whiteGlobal"), list):
                    kw["whiteGlobal"] = [str(k).strip()[:64] for k in data["whiteGlobal"]
                                         if isinstance(k, str) and str(k).strip()][:200]
                if data.get("replacePreset") in REPLACE_MODES:
                    kw["replacePreset"] = data["replacePreset"]
                if isinstance(data.get("replaceMap"), dict):
                    kw["replaceMap"] = {str(k).strip()[:64]: str(v).strip()[:64]
                                        for k, v in data["replaceMap"].items()
                                        if isinstance(k, str) and str(k).strip()
                                        and isinstance(v, str) and str(v).strip()}
                if data.get("replaceScope") in ("doc", "global"):
                    kw["replaceScope"] = data["replaceScope"]
                cfg = _update_settings(**kw)
                return self._json({"ok": True, "settings": cfg,
                                   "path": SETTINGS_PATH})
            if u.path == "/api/white":
                # 不打码关键词：add / remove / clear
                # scope = "doc"（本文档全部页）| "page"（仅当页）| "global"（所有文档）
                if not self._authed():
                    return
                data = json.loads(self._body() or b"{}")
                st = DOCS.get(data.get("doc", ""))
                act = (data.get("action") or "add").lower()
                k = str(data.get("k") or "").strip()[:64]
                scope = (data.get("scope") or "doc").lower()
                try:
                    page = int(data.get("page") or 0)
                except Exception:
                    page = 0
                if scope == "global":
                    cur = list(_get_settings().get("whiteGlobal") or [])
                    if act == "add" and k:
                        if all(_white_norm(x) != _white_norm(k) for x in cur):
                            cur.append(k)
                    elif act == "remove":
                        cur = [x for x in cur if _white_norm(x) != _white_norm(k)]
                    elif act == "clear":
                        cur = []
                    _update_settings(whiteGlobal=cur[:200])
                else:
                    if not st:
                        return self._err("文档已失效")
                    if act == "add" and k:
                        pg = page if scope == "page" else 0
                        if all(not (_white_norm(e.get("k")) == _white_norm(k)
                                    and int(e.get("page") or 0) == pg)
                               for e in st.white):
                            st.white.append({"k": k, "page": pg})
                    elif act == "remove":
                        st.white = [e for e in st.white
                                    if not (_white_norm(e.get("k")) == _white_norm(k)
                                            and (not page or int(e.get("page") or 0) == page))]
                    elif act == "clear":
                        st.white = []
                return self._json({"ok": True,
                                   "white": (st.white if st else []),
                                   "whiteGlobal": list(_get_settings().get("whiteGlobal") or []),
                                   "doc": st.payload() if st else None})
            if u.path == "/api/replace":
                # 统一替换 / 占位符：
                #   action=mode     切模式（off/neutral/placeholder），scope=doc/global
                #   action=set      设一条自定义映射 {k: 原文, v: 替换值}
                #   action=del      删一条自定义映射
                #   action=clear    清空自定义映射
                #   action=asked    标记「首次询问」已问过
                if not self._authed():
                    return
                data = json.loads(self._body() or "{}")
                st = DOCS.get(data.get("doc", ""))
                act = (data.get("action") or "mode").lower()
                scope = (data.get("scope") or "doc").lower()
                if act == "mode":
                    m = data.get("mode") or "off"
                    if m not in REPLACE_MODES:
                        return self._err("未知的替换模式")
                    REPLACE_BOOK.set_mode(m)
                    if scope == "global":
                        _update_settings(replacePreset=m)
                    elif st:
                        st.replace_mode = m
                elif act in ("set", "del", "clear"):
                    k = str(data.get("k") or "").strip()[:64]
                    v = str(data.get("v") or "").strip()[:64]
                    if scope == "global":
                        cur = dict(_get_settings().get("replaceMap") or {})
                        if act == "set" and k and v:
                            cur[k] = v
                        elif act == "del":
                            cur.pop(k, None)
                        elif act == "clear":
                            cur = {}
                        _update_settings(replaceMap=cur)
                        REPLACE_BOOK.set_custom(cur)
                    else:
                        if not st:
                            return self._err("文档已失效")
                        if act == "set" and k and v:
                            st.replace_custom[k] = v
                        elif act == "del":
                            st.replace_custom.pop(k, None)
                        elif act == "clear":
                            st.replace_custom = {}
                elif act == "asked":
                    if st:
                        st.replace_asked = True
                elif act == "scope":
                    # 首次替换的「全部 / 仅本页 / 只这一个」
                    if not st:
                        return self._err("文档已失效")
                    sc = (data.get("repScope") or "all").lower()
                    st.rep_scope = sc if sc in ("all", "page", "one") else "all"
                    try:
                        st.rep_page = int(data.get("page") or -1)
                    except Exception:
                        st.rep_page = -1
                    st.rep_one = str(data.get("id") or "")
                    # remember=false：这次只按选的范围做，不写「已问过」，下次继续问。
                    if data.get("remember", True):
                        st.replace_asked = True
                if st and scope != "global":
                    # 换模式可能重新分配编号，清掉已缓存的值让下次按新规则算
                    pass
                return self._json({
                    "ok": True,
                    "mode": (st.replace_mode if (st and scope != "global")
                             else (_get_settings().get("replacePreset") or "off")),
                    "custom": (dict(st.replace_custom) if (st and scope != "global")
                               else dict(_get_settings().get("replaceMap") or {})),
                    "doc": st.payload() if st else None,
                })
            if u.path == "/api/shortcut":
                # 首次运行问一次「要不要桌面 / 开始菜单快捷方式」。
                # 问过就写 shortcutAsked，以后更新不再打扰。
                data = json.loads(self._body() or b"{}")
                res = _apply_shortcuts(bool(data.get("desktop")), bool(data.get("menu")))
                _update_settings(shortcutAsked=True,
                                 desktopShortcut=bool(data.get("desktop")))
                res["ok"] = True
                return self._json(res)
            if u.path == "/api/check_update":
                # 只读 GitHub 上的版本号：启动自动检查与手动检查共用这一个接口
                return self._json(check_update())
            if u.path == "/api/openurl":
                data = json.loads(self._body() or b"{}")
                link = (data.get("url") or "").strip()
                # 只放行这几种协议：http(s) 给通用版下载页，ms-windows-store 给
                # 商店版的「前往 Microsoft Store」。以前只认 http(s)，商店版那个
                # 按钮点下去会被判「链接无效」，等于摆设（复核包 S-01 实测线索）。
                if not link.startswith(("http://", "https://", "ms-windows-store://")):
                    return self._err("链接无效")
                _browser_open(link)
                return self._json({"ok": True, "url": link})
            if u.path == "/api/selfupdate/apply":
                if not self._authed():
                    return
                data = json.loads(self._body() or b"{}")
                res = selfupdate_apply(data.get("path") or "")
                return self._json(res)

            # ---- 运行日志：写操作 ----
            if u.path == "/api/logs/crash_seen":
                # 界面提示过「上次崩溃」之后调一次，免得同一个崩溃反复打扰
                data = json.loads(self._body() or b"{}")
                sid = (data.get("session") or "").strip()
                if not re.fullmatch(r"[0-9a-f]{8}", sid):
                    return self._err("参数无效")
                _update_settings(crashSeen=sid)
                return self._json({"ok": True})
            if u.path == "/api/logs/export":
                data = json.loads(self._body() or b"{}")
                text = data.get("text") or ""
                folder, err = _ensure_dir(data.get("dir") or "")
                if err:
                    return self._err(err)
                name = (data.get("name") or "pdfmask-logs").strip()
                # 只保留安全字符，避免用户输入变成路径
                safe = "".join(c for c in name if c.isalnum() or c in "-_ ").strip() or "pdfmask-logs"
                dst = os.path.join(folder, safe + ".txt")
                i = 2
                while os.path.exists(dst):
                    dst = os.path.join(folder, "%s (%d).txt" % (safe, i))
                    i += 1
                _log.export_text(dst, text)
                _log.info("导出日志到文件")
                return self._json({"ok": True, "path": dst})
            if u.path == "/api/logs/delete":
                data = json.loads(self._body() or b"{}")
                start = (data.get("start") or "").strip()
                end = (data.get("end") or start).strip()
                if not start or not end:
                    return self._err("日期范围无效")
                # 允许两参数颠倒
                if start > end:
                    start, end = end, start
                removed = _log.delete_range(start, end)
                return self._json({"ok": True, "removed": removed,
                                   "days": _log.list_days()})

            if u.path == "/api/copyout":
                data = json.loads(self._body() or b"{}")
                p = OUTS.get(data.get("token", ""))
                if not p or not os.path.exists(p):
                    return self._err("文件不存在", 404)
                folder, err = _ensure_dir(data.get("dir") or "")
                if err:
                    return self._err(err)
                base = os.path.splitext(os.path.basename(p))[0]
                dst = _unique_path(folder, base, "")
                shutil.copy2(p, dst)
                return self._json({"ok": True, "path": dst})
            if u.path in ("/api/openfile", "/api/showfolder"):
                tok = json.loads(self._body() or b"{}").get("token", "")
                p = OUTS.get(tok)
                if not p or not os.path.exists(p):
                    return self._err("文件不存在", 404)
                target = p if u.path == "/api/openfile" else os.path.dirname(p)
                _open_path(target)
                return self._json({"ok": True})
            if u.path == "/api/quit":
                self._json({"ok": True})
                threading.Thread(target=lambda: (time.sleep(0.3), _hard_exit(0)), daemon=True).start()
                return
        except JobCancelled:
            j = job_current()
            if j is not None:
                j.finish()
            return self._err("已停止")
        except Exception as e:
            return self._err(e, 500)
        self._err("not found", 404)

    def _upload(self):
        raw = self._body()
        if not raw:
            return self._err("没有收到文件")
        name = urllib.parse.unquote(self.headers.get("X-File-Name") or "document.pdf")
        name = os.path.basename(name) or "document.pdf"
        if not name.lower().endswith(".pdf"):
            name += ".pdf"
        did = uuid.uuid4().hex[:12]
        path = os.path.join(TMPROOT, did + ".pdf")
        with open(path, "wb") as fh:
            fh.write(raw)
        job = job_new("scan", "正在识别敏感信息", "Scanning for sensitive data")
        try:
            st = DocState(path, name, job=job)
        except JobCancelled:
            # 用户点了停止：别把半成品留在临时目录，也别报成「解析失败」
            job.finish()
            try:
                os.remove(path)
            except Exception:
                pass
            return self._err("已停止")
        except Exception as e:
            job.finish()
            _log.exception("解析上传的 PDF")
            return self._err("无法解析这个 PDF：%s" % e)
        job.finish()
        st.doc_id = did
        DOCS[did] = st
        # 只记页数与识别条数，绝不记文件名与内容
        _log.info("已导入 PDF，共 %d 页，识别到 %d 处" % (st.doc.page_count, len(st.findings)))
        self._json(st.payload())

    def _open_path(self, path):
        path = os.path.abspath(path)
        if not os.path.exists(path) or not path.lower().endswith(".pdf"):
            return self._err("文件不存在或不是 PDF")
        try:
            st = DocState(path, os.path.basename(path), job=job_new("scan", "正在识别敏感信息", "Scanning for sensitive data"))
        except JobCancelled:
            j = job_current()
            if j is not None:
                j.finish()
            return self._err("已停止")
        except Exception as e:
            j = job_current()
            if j is not None:
                j.finish()
            return self._err("无法解析这个 PDF：%s" % e)
        j = job_current()
        if j is not None:
            j.finish()
        st.doc_id = uuid.uuid4().hex[:12]
        DOCS[st.doc_id] = st
        self._json(st.payload())





def _open_path(target):
    """用系统默认程序打开文件或文件夹（Windows 用关联程序，Linux 用 xdg-open）。"""
    if os.name == "nt":
        os.startfile(target)  # noqa: S606  (Windows 本地打开)
        return
    import subprocess
    for cmd in (["xdg-open", target], ["gio", "open", target]):
        try:
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
        except Exception:
            continue
    raise RuntimeError("找不到 xdg-open / gio，无法打开：%s" % target)


def _fatal(msg):
    """致命错误的最后一道提示：Windows 弹系统对话框，其他平台打到 stderr。"""
    if os.name == "nt":
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(None, str(msg), APP_NAME, 0x10)
            return
        except Exception:
            pass
    try:
        sys.stderr.write("%s: %s\n" % (APP_NAME, msg))
        sys.stderr.flush()
    except Exception:
        pass


def main():
    global BOOT_PATH
    # 日志最先起来：之后任何环节崩了都能留痕（含 settings 读取失败）
    _log.init(APP_NAME, VERSION)
    try:
        with SETTINGS_LOCK:
            SETTINGS.update(_load_settings())
    except Exception:
        _log.exception("读取设置")
        raise
    _cleanup_stale()
    # 上次「替换并重启」留下的 xxx.exe.old-* 在退出后可能删不掉，这里补删
    try:
        _clean_stale_update_files()
    except Exception:
        _log.exception("清理替换残留")
    for a in sys.argv[1:]:
        if a.lower().endswith(".pdf") and os.path.exists(a):
            BOOT_PATH = a
            break
    try:
        srv = QuietServer(("127.0.0.1", 0), Handler)
    except Exception as e:
        _log.exception("启动本地服务")
        _fatal("启动本地服务失败：%s" % e)
        return
    port = srv.server_address[1]
    url = "http://127.0.0.1:%d/?t=%s" % (port, SERVE_TOKEN[:8])
    _log.info("本地服务已启动，端口 %d" % port)
    if BOOT_PATH:
        _log.info("从命令行/关联打开文件 " + _log.scrub_path(BOOT_PATH))

    def _watchdog():
        # 页面关闭后 30 分钟无请求则自动退出，避免后台常驻
        while True:
            time.sleep(60)
            if time.time() - srv.last_seen > 1800:
                _hard_exit(0)

    threading.Thread(target=_watchdog, daemon=True).start()
    if os.environ.get("PDFMASK_NO_OPEN") != "1":
        threading.Timer(0.5, lambda: _open_browser(url)).start()
    # flush：输出重定向到文件/管道时是块缓冲，不刷的话地址要等进程退出才出现，
    # 自动化脚本（CI 冒烟、外部启动器）就没法立刻拿到端口
    print("%s v%s 运行于 %s" % (APP_NAME, VERSION, url), flush=True)
    print("  " + CREDIT_LINE + " · " + PROJECT_URL, flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        _log.exception("主循环")
        _fatal("程序异常：%s" % e)
    finally:
        _log.info("程序正常退出")


def _open_browser(url):
    try:
        import webbrowser
        webbrowser.open(url)
    except Exception:
        try:
            _open_path(url)
        except Exception:
            _fatal("请手动用浏览器打开：%s" % url)


def _browser_open(url):
    """打开默认浏览器。失败时抛异常，让界面展示「复制链接」这类兜底方案。"""
    try:
        import webbrowser
        if webbrowser.open(url):
            return True
    except Exception:
        pass
    try:
        _open_path(url)  # noqa: S606  (交给系统默认浏览器)
        return True
    except Exception as e:
        raise RuntimeError(_L("打不开默认浏览器：%s", "Could not launch a browser: %s") % e)



def about_text():
    """命令行里的署名与来源信息（附加条款要求「关于」信息可被看到）"""
    return "\n".join([
        "%s v%s" % (APP_NAME, VERSION),
        "",
        CREDIT_LINE,
        "原项目地址：%s" % PROJECT_URL,
        "镜像地址（Gitee）：%s" % GITEE_URL,
        "开源协议：%s（附 AGPL-3.0 第 7 条(b) 附加条款）" % LICENSE_NAME,
        "",
        "二次开发或商用必须保留作者署名，并在程序中标注上述原项目地址；",
        "改动过的版本须注明「本程序基于该地址修改，非原作者发布」。",
        "详见 ADDITIONAL-TERMS.md。",
    ])


def show_about():
    """打印署名；打包成窗口程序后没有控制台，改用系统弹窗显示"""
    txt = about_text()
    if getattr(sys, "frozen", False):
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(
                None, txt, "%s v%s" % (APP_NAME, VERSION), 0x40)
            return
        except Exception:
            pass
    print(txt)


def ocr_check():
    """OCR 自诊断：逐项打印，哪一步崩/失败一眼能看出来"""
    def show(msg):
        print(msg, flush=True)

    show("0) Python %s / frozen=%s" % (sys.version.split()[0], getattr(sys, "frozen", False)))
    import numpy as _np
    show("1) numpy %s  %s" % (_np.__version__, os.path.dirname(_np.__file__)))
    import pdfmask_ocr as _o
    show("2) 模型目录: %r" % (_o.model_dir(),))
    show("3) 模型可用: %s %s" % (_o.available(), _o.why_unavailable()))
    import onnxruntime as _ort
    show("4) onnxruntime %s / %s" % (_ort.__version__, _ort.get_available_providers()))
    eng = _o.OcrEngine.get()
    show("5) 引擎就绪字数=%d" % (len(eng.chars),))
    show("OK")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--ocr-check"]:
        ocr_check()
    elif sys.argv[1:2] in (["--about"], ["-about"], ["--version"], ["-v"]):
        show_about()
    elif len(sys.argv) >= 4 and sys.argv[1] == "--cli":
        cli(sys.argv[2], sys.argv[3])
    else:
        main()
