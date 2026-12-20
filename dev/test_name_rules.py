# -*- coding: utf-8 -*-
"""姓名识别通用回归：不针对某一份文档，覆盖各类文书的常见写法。

背景（1.4.10.4）：仲裁笔录 / 合同 / 简历 / 快递单这类材料里，
「申请人陈述未缴纳」「申请回避」「这的时候」都被当成姓名遮掉，
而「记录员：李慧敏」「证人：王秀兰」又整条漏掉。根因不在某份文档，
而是三类通用问题：

  1. 角色词 / 虚词被当成「姓氏 + 名字」（回、时、陈都是姓氏表里的字）；
  2. 角色标签不全（证人、记录员、仲裁员、法定代表人……），名字整条漏；
  3. 装订边切掉行首一两个字，标签变成「请人：」「裁 员：」，正则整条不认。

这里用「文本 → 命中/不命中」的方式锁住这三类行为，任何一端改规则
都要先过这份用例；它跑的是 Python 权威实现，安卓侧由 RuleParityTest 对齐。

用法：
    python dev/test_name_rules.py
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))

import pdfmask as m  # noqa: E402


# (场景, 文本, 必须命中的姓名, 必须不命中的文本片段)
CASES = [
    # ---- 仲裁 / 诉讼笔录：角色标签 + 陈述性正文混排 ----
    ("笔录", "申请人：张伟志，男，1985年生", ["张伟志"], []),
    ("笔录", "被申请人：示例市示例大酒店", [], ["示例大酒店", "示例市"]),
    ("笔录", "申请人陈述未缴纳社会保险费", [], ["陈述"]),
    ("笔录", "申请回避的请求被驳回", [], ["回避", "申请"]),
    ("笔录", "这的时候我们三个人都在场", [], ["这时", "时候"]),
    ("笔录", "记录员：李慧敏", ["李慧敏"], []),
    ("笔录", "记 录 员：李慧敏", ["李慧敏"], []),
    ("笔录", "请人：张伟志", ["张伟志"], []),
    ("笔录", "证 人：王秀兰", ["王秀兰"], []),
    ("笔录", "仲裁员：赵强", ["赵强"], []),
    ("笔录", "裁 员：赵强", ["赵强"], []),
    ("笔录", "书记员：孙丽", ["孙丽"], []),

    # ---- 合同 / 协议：甲方乙方、括注、OCR 把姓认错 ----
    ("合同", "甲方（签字）：赵国安", ["赵国安"], []),
    ("合同", "出租方(甲方):主建国", ["主建国"], []),
    ("合同", "法定代表人：周雅琴", ["周雅琴"], []),
    ("合同", "委托代理人：李振华", ["李振华"], []),

    # ---- 简历 / 登记表 ----
    ("简历", "姓名：李思远", ["李思远"], []),
    ("简历", "曾用名：李思远", ["李思远"], []),
    ("简历", "紧急联系人：王秀兰", ["王秀兰"], []),

    # ---- 医疗 / 保险 ----
    ("病历", "患者：王秀兰，女，62岁", ["王秀兰"], []),
    ("保单", "被保险人：陈志远", ["陈志远"], []),

    # ---- 快递 / 银行 ----
    ("快递", "派件员:王小明工号8823", ["王小明"], []),
    ("银行", "户名：张伟", ["张伟"], []),

    # ---- 叙述体：姓名必须仍能抓到 ----
    ("叙述", "孙丽于当日下午到场", ["孙丽"], []),
    ("叙述", "赵强负责核对清单", ["赵强"], []),
    ("叙述", "同行的金悦在旁边核对清单", ["金悦"], []),
    ("叙述", "周建国、王秀兰两个人一起到的", ["周建国", "王秀兰"], []),
    # 复核包 v1.4.12.6：法律/公文高频普通词不能当姓名（「成立」「单位承」「张为」）
    ("文书", "劳动关系成立，用人单位应依法承担责任", [], ["成立", "单位承"]),
    ("文书", "由单位承担举证责任，拒不提供的承担不利后果", [], ["单位承", "单位"]),
    ("叙述", "资金紧张为借口与单位协商", [], ["张为"]),

    # ---- 机构 / 地名不能被当成人名 ----
    ("负例", "示例市示例大酒店", [], ["示例大酒店"]),
    ("负例", "示例省示例市城区示例北路429号", [], ["新开"]),
    ("负例", "本次会议由市总工会主办", [], ["工会", "主办"]),

    # ---- 1.4.10.5 追加：首字恰好是姓氏的普通词与角色词 ----
    # 这批词的共同点：首字（申/付/时/向/常/于/任/何/万）都在姓氏表里，
    # 只靠「首字是姓氏」必然误判，必须靠整词黑名单与末字约束拦住。
    ("虚词", "申请申报材料，付款人未到庭", [], ["申报", "付款人", "付款"]),
    ("虚词", "会议时间另行通知，常委向往常一样出席", [], ["时间", "常委", "向往"]),
    ("虚词", "任何单位和个人不得挪用资金", [], ["任何"]),
    ("虚词", "于是本月底前付清，逾期按合同处理", [], ["于是", "付清"]),
    ("虚词", "表格居中打印，其中第三栏为空", [], ["居中", "其中"]),
    ("量词", "施工方对合格率、完成度负责", [], ["施工方", "合格率", "完成度"]),
    ("职务", "董事长、总经理、部门经理均未出席", [], ["董事长", "经理"]),
    ("负例", "里面的号码要核对一下", [], ["里面"]),

    # ---- 1.4.10.5 追加：不能因为收紧而漏掉的真名 ----
    ("称谓", "张伟先生与李静女士到场", ["张伟", "李静"], []),
    ("生僻名", "姓名：曹操", ["曹操"], []),          # 名用字不在常用表，靠强上下文兜住
    ("单名", "签字：李方", ["李方"], []),            # 「方」不在 GIVEN_CHARS
    ("单名", "委托人：高圆", ["高圆"], []),          # 「圆」不在 GIVEN_CHARS

    # ---- 1.4.12.2：律所落款裸句式（复核包 R-12.1-03）----
    # 律师函页尾写「王振华 律师」，OCR 把「王」认成「年」。旧规则要求「本所」前缀，
    # 整条姓名一个都没命中，签名区只靠旁边的证号/电话框顺带盖住。
    ("律师", "年振华律师", ["年振华"], []),
    ("律师", "王振华 律师", ["王振华"], []),
    ("律师", "本所李思远律师", ["李思远"], []),
    ("律师", "本所全体律师均未出席", [], ["全体律师"]),
    ("律师", "招商银行律师函", [], ["招商银行"]),

    # ---- 1.4.12.8：占位姓名与「到庭」误判（复核包 2026-12-19 第 4 节）----
    ("占位名", "原告张某某于 2026 年 1 月申请仲裁。", ["张某某"], ["到庭"]),
    ("占位名", "被告李某某系该公司员工。", ["李某某"], []),
    ("占位名", "第三人王某某的委托诉讼代理人到庭。", ["王某某"], ["到庭", "代理人"]),
    ("占位名", "证人赵某到庭作证。", ["赵某"], ["到庭"]),
    ("占位名", "被告某某某未到庭答辩。", ["某某某"], ["到庭", "答辩"]),

    # ---- 1.4.12.8：ISSUE-03 并列末位后接动词（同/共）----
    ("并列", "王欣、龚宇、姚玲共同出席。", ["王欣", "龚宇", "姚玲"], ["共同", "姚玲共"]),

    # ---- 1.4.12.10：复核包 Rev8 / 第三轮回归 ----
    ("到庭", "原告张三到庭。", ["张三"], ["到庭"]),
    ("到庭", "原告王五到庭。", ["王五"], ["到庭"]),
    ("到庭", "原告张三出庭。", ["张三"], ["出庭"]),
    ("到庭", "被告李四到庭应诉。", ["李四"], ["到庭"]),
    ("并列", "甲方张三、李四、王五共同签订本合同。", ["张三", "李四", "王五"], ["合同"]),
    ("并列", "张三、李四、王五到庭。", ["张三", "李四", "王五"], ["到庭"]),
    ("职工", "兹证明我单位职工王建国，身份证号：110105199003070017。", ["王建国"], ["职工"]),
    ("误报", "文件材料应齐全完整，签字盖章手续完备。", [], ["盖章", "盖章手"]),
]

# 单字姓补遮（角色词 + 一个姓 + 不是汉字）必须在「带版面坐标」时测：
# entries 为 None 时这条路径本来就不生成矩形（见 _surname_stub 的 r0 判空）。
# (场景, 文本, 必须命中的姓名, 必须不命中的文本片段)
STUB_CASES = [
    # 复核包 R-12.1-01：介词「于」+ 年份，被补遮成「申请人█026年」
    ("误伤", "申请人于2026年10月12日注册使用被申请人运营的APP。", [], ["于"]),
    ("误伤", "被申请人于2026年11月3日委托山西云衡律师事务所发出律师函。", [], ["于"]),
    # 真漏打：名字被 OCR 吞成乱码，只剩一个姓，必须继续补遮
    ("补遮", "二、当事人委托代理人孙YN-2026-1103-017)1份。", ["孙"], []),
]


def names_of(text):
    out = []
    for f in m._scan_line(text, None, 0):
        if f["type"] == "name":
            out.append(f["text"])
    return out


def names_with_layout(text):
    """带版面坐标跑一遍：单字姓补遮只在有坐标时才会生成矩形。"""
    entries = [(c, m.Rect(i * 10, 0, i * 10 + 10, 10)) for i, c in enumerate(text)]
    out = []
    for f in m._scan_line(text, entries, 0):
        if f["type"] == "name":
            out.append(f["text"])
    return out


def box_checks():
    """姓名框右边界硬约束（复核包 2026-12-19 第 3/5 节）：文字层 + OCR 两条路径。"""
    bad = 0
    total = 0
    sents = [
        "双方存在劳动关系，杨利栋于 2026 年 1 月申请仲裁。",
        "故对杨利栋的该项主张不予支持。",
        "此后杨利栋此后再向单位主张权利。",
        "公司已因杨利栋自愿辞职解除劳动合同。",
        "故杨利栋系因个人原因主动离职。",
        "杨利栋未就该部分诉求申请仲裁。",
        "单位已为杨利栋办理了社会保险手续。",
        "杨利栋要求补缴社保。",
        "杨利栋主张的 2016 年 6 月至 2017 年 2 月工资。",
        "杨利栋主张单位支付经济补偿金。",
        "杨利栋提交的仲裁申请书载明入职时间。",
    ]
    for text in sents:
        i = text.find("杨利栋")
        e = i + 3
        keep = 1
        entries = [(c, m.Rect(k * 12, 0, k * 12 + 11, 12)) for k, c in enumerate(text)]
        last_x1 = entries[e - 1][1].x1
        nxt_x0 = entries[e][1].x0 if e < len(entries) else None
        # ① 文字层：x1 ≤ 末字 bbox.x1 + 0.5pt，且不碰下一字
        total += 1
        r = m._name_boundary_rect(entries, i, e, keep, False)
        if r is None or r.x1 > last_x1 + 0.5 or (nxt_x0 is not None and r.x1 >= nxt_x0):
            print("FAIL [文字层姓名框] %r -> %s 末字x1=%.1f 下一字x0=%s" % (text, r, last_x1, nxt_x0))
            bad += 1
        # ② OCR 正常框宽：同样不越下一字 x0
        total += 1
        ro = m._name_boundary_rect(entries, i, e, keep, True)
        if ro is None or (nxt_x0 is not None and ro.x1 > nxt_x0):
            print("FAIL [OCR正常姓名框] %r -> %s 下一字x0=%s" % (text, ro, nxt_x0))
            bad += 1
        # ③ OCR 末字框偏窄（宽 5 < 行内中位字宽 11×0.8）：补到 x0+中位字宽，硬上限=下一字 x0
        total += 1
        oe = list(entries)
        lr = oe[e - 1][1]
        oe[e - 1] = (oe[e - 1][0], m.Rect(lr.x0, lr.y0, lr.x0 + 5, lr.y1))
        rn = m._name_boundary_rect(oe, i, e, keep, True)
        want_x1 = min(lr.x0 + 11, nxt_x0) if nxt_x0 is not None else lr.x0 + 11
        if rn is None or rn.x1 < lr.x0 + 5 - 0.01 or rn.x1 > want_x1 + 0.01:
            print("FAIL [OCR窄末字框] %r -> %s 期望 %.1f" % (text, rn, want_x1))
            bad += 1
    # 占位名整段打码（keep=0：某某某 3 字宽约 33pt，不越下一字）
    text = "被告某某某未到庭答辩。"
    i = text.find("某某某")
    e = i + 3
    entries = [(c, m.Rect(k * 12, 0, k * 12 + 11, 12)) for k, c in enumerate(text)]
    r = m._name_boundary_rect(entries, i, e, 0, False)
    total += 1
    if r is None or r.x0 != entries[i][1].x0 or r.x1 > entries[e - 1][1].x1 + 0.5:
        print("FAIL [占位名整段框] %s" % (r,))
        bad += 1
    return bad, total


def extra_checks():
    """编号放宽 / 车牌上下文 / 跨行合并护栏（2026-12-19 二轮 issue）。"""
    bad = 0
    total = 0
    for scene, text, typ, want in [
        ("门诊号", "门诊号：MZ20261128001", "outpatient", "MZ20261128001"),
        ("住院号", "住院号：ZY20261201007", "inpatient", "ZY20261201007"),
        ("病案号", "病案号：BA-102938", "inpatient", "BA-102938"),
        ("门诊号", "就诊号 887123", "outpatient", "887123"),
        ("车牌", "公务用车车牌号：晋B12345", "plate", "晋B12345"),
        ("车牌", "公司车辆：京A12345", "plate", "京A12345"),
    ]:
        total += 1
        got = [f["text"].strip() for f in m._scan_line(text, None, 0) if f["type"] == typ]
        if want not in got:
            print("FAIL [%s] 漏了 %s「%s」 -> %s" % (scene, typ, want, got))
            bad += 1

    def mk(s, y=0):
        return [(c, m.Rect(k * 12, y, k * 12 + 11, y + 12)) for k, c in enumerate(s)]

    # ISSUE-01：上一行完整姓名「李方」的末字不得与下行标签首字「申」拼成「方申」
    total += 1
    joined = m._name_across_lines("患者姓名：李方", mk("患者姓名：李方", 0),
                                  "申请人：张伟", mk("申请人：张伟", 20))
    if joined is not None:
        print("FAIL [跨行合并] 标签行首被拼成假名：%s" % (joined.get("text"),))
        bad += 1
    # 真跨行姓名仍要合并
    total += 1
    a = "仅有与其有利害关系的郭"
    b = "艾平的证人证言佐证"
    joined = m._name_across_lines(a, mk(a), b, mk(b, 20))
    if not joined or joined.get("text") != "郭艾平":
        print("FAIL [跨行合并] 真折行姓名没合并：%s" % (joined,))
        bad += 1

    # 企业名：正文动作句不得当机构名；「某某科技」占位前缀机构名要识别
    total += 1
    bad_co = [x[2] for x in m._scan_company_mentions("公司员工应遵守公司制度。")]
    if bad_co:
        print("FAIL [企业名] 正文误判：%s" % (bad_co,))
        bad += 1
    total += 1
    good_co = [x[2] for x in m._scan_company_mentions("甲方：某某科技有限公司。")]
    if "某某科技有限公司" not in good_co:
        print("FAIL [企业名] 漏了某某科技有限公司：%s" % (good_co,))
        bad += 1

    # 占位姓名整名打码：赵某/张某某/某某某 nameKeep=0
    for w in ("赵某", "张某某", "李某某", "某某某"):
        total += 1
        if m._name_keep(w) != 0:
            print("FAIL [占位名] %s keep=%s，应整名打码" % (w, m._name_keep(w)))
            bad += 1

    # 体检编号（第三轮 R09）
    total += 1
    got = [f["text"] for f in m._scan_line("体检编号：TJ20261219003", None, 0)
           if f["type"] == "outpatient"]
    if "TJ20261219003" not in got:
        print("FAIL [体检编号] 漏检：%s" % (got,))
        bad += 1

    # 粘连表格：手机号 + 身份证号无空格（第三轮 R13）
    total += 1
    got = [(f["type"], f["text"]) for f in m._scan_line(
        "2 李静 139-1234-5678440301198506151238 租住", None, 0)]
    if not any(t == "phone" and x == "139-1234-5678" for t, x in got) \
            or not any(t == "idcard" and x == "440301198506151238" for t, x in got):
        print("FAIL [粘连表格] 拆分不对：%s" % (got,))
        bad += 1

    # 第三轮 R06 聊天称呼：头像字「李」粘在姓名前，也要取右对齐的真名王建国
    total += 1
    got = [(f["type"], f["text"]) for f in m._scan_line(
        "財木園4李王建国,你新手机号是", None, 0) if f["type"] == "name"]
    if not any(x == "王建国" for _, x in got):
        print("FAIL [对话称呼] 没认出王建国：%s" % (got,))
        bad += 1

    # 第三轮 R02 医疗落款：OCR 吃掉冒号（住院医师李静），且不得把尾部当成地址兜底
    total += 1
    fs = m._scan_line("科主任:周志强 主治医师:王建国 住院医师李静", None, 0)
    nms = [f["text"] for f in fs if f["type"] == "name"]
    if not all(n in nms for n in ("周志强", "王建国", "李静")):
        print("FAIL [医疗落款] 姓名漏检：%s" % (nms,))
        bad += 1

    # 第三轮 R01/R05 印章/表头噪声：票据公文行里的两字叙述姓名一律不认
    total += 1
    bad_names = []
    for line in ("用亡(关月)言向专用草中方(盖单):甲方(盖章)合同专用章",
                 "中国工商银行国工K工中国工商银行行日电子转账向单电发恒丰电子转账回单"):
        bad_names += [f["text"] for f in m._scan_line(line, None, 0) if f["type"] == "name"]
    if bad_names:
        print("FAIL [票据噪声] 误判姓名：%s" % (bad_names,))
        bad += 1

    # ---- 英文规则（Rev9 深度复核 + 第四轮 English 专项） ----
    for scene, text, want in [
        ("英文称谓", "Mr. John Smith signed the agreement.", "John Smith"),
        ("英文全大写", "JOHN SMITH signed the attached affidavit.", "JOHN SMITH"),
        ("英文倒序", "Name: Smith, John", "Smith, John"),
        ("英文重音", "José García and François Müller met.", "José García"),
        ("英文前缀姓", "Ana María de la Cruz signed.", "Ana María de la Cruz"),
        ("中英混排角色", "The tenant 王五 signed the lease.", "王五"),
        ("英文标签", "Contact: David Chen", "David Chen"),
    ]:
        total += 1
        got = [f["text"] for f in m._scan_line(text, None, 0) if f["type"] == "name"]
        if not any(want in g or g in want for g in got):
            print("FAIL [%s] 漏了「%s」：%r -> %s" % (scene, want, text, got))
            bad += 1

    for text in ("The Notary Public clause applies here.",
                 "The Intellectual Property clause applies here.",
                 "Software Engineer and Quality Assurance",
                 "The Force Majeure event does not apply."):
        total += 1
        got = [f["text"] for f in m._scan_line(text, None, 0) if f["type"] == "name"]
        if got:
            print("FAIL [英文短语误报] %r -> %s" % (text, got))
            bad += 1

    total += 1
    _a, _b = "Mr. John", "Smith signed the lease."
    _fs = m._en_name_across_lines(_a, mk(_a), _b, mk(_b, 20))
    if len(_fs) != 2 or any(f.get("text") != "John Smith" for f in _fs):
        print("FAIL [英文跨行] %s" % (_fs,))
        bad += 1

    total += 1
    _ents = [(f["type"], f["text"]) for f in m._scan_line(
        "Phone: 1-800-555-0199; Passport No: X12345678; SSN: 123 45 6789", None, 0)]
    if not any(t == "tel" and x == "1-800-555-0199" for t, x in _ents) \
            or not any(t == "idcard" and x == "X12345678" for t, x in _ents) \
            or not any(t == "idcard" and x == "123 45 6789" for t, x in _ents):
        print("FAIL [英文号码] %s" % (_ents,))
        bad += 1

    for _card in ("Bank Card: 4000 0000 0000 0002", "3782 822463 10005",
                  "4111 1111 1111 1111", "5500 0000 0000 0004"):
        total += 1
        _fs = [f for f in m._scan_line(_card, None, 0) if f["type"] == "bankcard"]
        if not _fs:
            print("FAIL [英文测试卡] 漏了 %r" % (_card,))
            bad += 1

    total += 1
    _ad = "Address: 1234 Main Street, Springfield, IL"
    _g = [f["text"] for f in m._scan_line(_ad, None, 0) if f["type"] == "address"]
    if not any("IL" in x for x in _g):
        print("FAIL [英文地址州缩写] %r -> %s" % (_ad, _g))
        bad += 1
    return bad, total


def main():
    bad = 0
    for scene, text, must, must_not in CASES:
        got = names_of(text)
        for want in must:
            if want not in got:
                print("FAIL [%s] 漏了「%s」：%r -> %s" % (scene, want, text, got))
                bad += 1
        for one in must_not:
            if any(one in g for g in got):
                print("FAIL [%s] 误判「%s」：%r -> %s" % (scene, one, text, got))
                bad += 1
    for scene, text, must, must_not in STUB_CASES:
        got = names_with_layout(text)
        for want in must:
            if want not in got:
                print("FAIL [%s] 漏了「%s」：%r -> %s" % (scene, want, text, got))
                bad += 1
        for one in must_not:
            if any(one == g or one in g for g in got):
                print("FAIL [%s] 误判「%s」：%r -> %s" % (scene, one, text, got))
                bad += 1
    # 地址折行：行首是行政层级字时也要认作续行
    entries = [("x", m.Rect(i * 12, 0, i * 12 + 12, 12)) for i in range(30)]
    seg = m._addr_continuation("市城区示例北路429-2-4-11", entries)
    if not seg:
        print("FAIL [地址] 行首「市」的承接行没认出来")
        bad += 1
    seg2 = m._addr_continuation("本次会议纪要如下", entries)
    if seg2:
        print("FAIL [地址] 普通正文被当成地址续行：%r" % seg2)
        bad += 1

    bx_bad, bx_total = box_checks()
    ex_bad, ex_total = extra_checks()
    bad += bx_bad + ex_bad
    total = len(CASES) + len(STUB_CASES) + 2 + bx_total + ex_total
    if bad:
        print("\n结论：%d/%d 项未通过" % (bad, total))
        return 1
    print("结论：%d/%d 项全部通过" % (total, total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
