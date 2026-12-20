package com.neurotracee.pdfmask

import com.neurotracee.pdfmask.core.CharBox
import com.neurotracee.pdfmask.core.Detector
import com.neurotracee.pdfmask.core.Kind
import com.neurotracee.pdfmask.core.Line
import com.neurotracee.pdfmask.core.PageText
import com.neurotracee.pdfmask.core.Rect
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * 姓名/证件号在一行里的覆盖范围。
 *
 * 这几个用例来自实测反馈：第 4 页「证人:李小雨,公民身份证号码:…」的「小雨」
 * 没有打码，而同一份文档在桌面端正常。这里固定几种真实行形态，
 * 保证规则层本身不漏——漏的时候能立刻分辨是「规则没认出」还是「框画歪了」。
 */
class NameScanTest {

    /** 按字符铺出一行的逐字框；半角字符窄、全角字符宽，贴近真实排版 */
    private fun line(text: String, y: Float = 100f, left: Float = 40f): Line {
        var x = left
        val boxes = ArrayList<CharBox?>(text.length)
        for (ch in text) {
            val w = if (ch.code < 0x2E80) 7f else 22f
            boxes.add(CharBox(ch, Rect(x, y, x + w, y + 22f)))
            x += w
        }
        return Line(text, boxes)
    }

    private fun page(vararg lines: Line) = PageText(0, 595f, 842f, lines.toList())

    @Test
    fun name_after_colon_is_masked_without_surname() {
        val fs = Detector.detect(listOf(
            page(line("证人:李小雨,公民身份证号码:11000019920718000X。"))
        ))
        fs.forEach { println("${it.type}\t${it.text}\t${it.rect}\t${it.note}") }
        val name = fs.firstOrNull { it.type == Kind.NAME }
        assertTrue("整行姓名都没识别出来", name != null)
        // 只打名（保留姓氏）是两端一致的设计：李小雨 → 打「小雨」
        assertTrue("名没有完整覆盖：「${name!!.text}」", name.text.contains("小雨"))
    }

    @Test
    fun id_card_18_digits_is_masked_as_a_whole() {
        val fs = Detector.detect(listOf(
            page(line("证人:李小雨,公民身份证号码:11000019920718000X。"))
        ))
        val id = fs.firstOrNull { it.type == Kind.IDCARD }
        assertTrue("18 位身份证没识别", id != null)
        assertTrue("证件号被截断：「${id!!.text}」", id.text.replace(" ", "").length >= 18)
        assertTrue("证件号框太窄：${id.rect.width}", id.rect.width > 100f)
    }

    @Test
    fun plain_words_are_not_taken_as_names() {
        // 实测误判：路线里的地名「安康」、公司名「同程旅行」、时间词「凌晨才到」
        // 被当成姓名去替换成假名。上下文护栏落地后这些都必须是 0 命中。
        val lines = listOf(
            "大同去重庆省钱路线：安康—重庆 直达",
            "安康→重庆 中转方案",
            "同程旅行 机票查询",
            "凌晨才到重庆，换乘高铁",
            "携程/飞猪 比价",
            "劳动关系成立，用人单位应依法承担责任",
            "由单位承担举证责任，拒不提供的承担不利后果",
            "资金紧张为借口与单位协商"
        )
        val names = Detector.detect(listOf(page(*lines.map { line(it) }.toTypedArray())))
            .filter { it.type == Kind.NAME }
        assertTrue("普通词被当成姓名：${names.map { it.text }}", names.isEmpty())
    }

    @Test
    fun company_names_are_detected_whole() {
        val lines = listOf(
            "甲方：平城市恒远劳务有限公司",
            "乙方：云州建工集团有限公司",
            "丙方：平城鑫达分公司",
            "丁方：宏达集团",
            "本公司制度规定：公司财产不得挪用"
        )
        val fs = Detector.detect(listOf(page(
            *lines.mapIndexed { i, s -> line(s, y = 100f + i * 34f) }.toTypedArray()
        )))
        val orgs = fs.filter { it.type == Kind.COMPANY }.map { it.text }
        assertTrue("企业名称漏检：$orgs",
            "平城市恒远劳务有限公司" in orgs && "云州建工集团有限公司" in orgs &&
                "平城鑫达分公司" in orgs && "宏达集团" in orgs)
        assertTrue("普通名词「本公司/公司」不应被当企业名：$orgs",
            orgs.none { it == "本公司" || it == "公司" || it == "公司制度" })
        // 企业名已整体占用，不应再被姓名规则拆出碎片
        assertTrue("企业名里拆出了姓名命中：${fs.filter { it.type == Kind.NAME }.map { it.text }}",
            fs.none { it.type == Kind.NAME })
    }

    @Test
    fun anon_style_name_with_mou_is_detected() {
        val fs = Detector.detect(listOf(page(line("证人：姬某媛，女，1988年生"))))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("「姓某名」式姓名漏检：$names", names.any { it.contains("某") })
    }

    @Test
    fun name_box_does_not_overshoot_next_char() {
        val fs = Detector.detect(listOf(page(line("原告：王建国，男，1980年生"))))
        val nm = fs.firstOrNull { it.type == Kind.NAME && it.text == "王建国" }
        assertTrue("王建国没识别", nm != null)
        // 「建国」两个字各 22pt，宽应 ≈44pt；旧版统一定位右沿 +0.18 字宽会多出 ~2.16pt
        assertTrue("姓名框右边界多打了字：${nm!!.rect}", nm.rect.width <= 45.0f)
    }

    @Test
    fun cross_line_name_is_joined_not_fragmented() {
        val fs = Detector.detect(listOf(page(
            line("仅有与其有利害关系的郭", y = 100f),
            line("艾平的证人证言佐证，无其他有效证据", y = 134f)
        )))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("跨行姓名没有合并：$names", "郭艾平" in names)
        assertTrue("不应再拆出半截姓名：$names", "艾平" !in names)
    }

    @Test
    fun name_after_long_label_gone_is_still_found() {
        // 「证人：」被认成「:」这种残片，靠右侧证件号锚点反推
        val fs = Detector.detect(listOf(
            page(line(":王小明,公民身份证号码:110000199001010005。"))
        ))
        fs.forEach { println("${it.type}\t${it.text}\t${it.rect}") }
        val name = fs.firstOrNull { it.type == Kind.NAME }
        assertTrue("锚点后姓名漏了", name != null)
        assertTrue("名没覆盖：「${name!!.text}」", name.text.contains("小明"))
    }

    // ---- 2026-12-19 复核包：占位姓名 / 到庭误判 -------------------------------------------------

    @Test
    fun placeholder_names_are_masked_and_daoting_is_not() {
        val texts = listOf(
            "原告张某某于 2026 年 1 月申请仲裁。",
            "被告李某某系该公司员工。",
            "第三人王某某的委托诉讼代理人到庭。",
            "证人赵某到庭作证。",
            "被告某某某未到庭答辩。"
        )
        val fs = Detector.detect(listOf(page(
            *texts.mapIndexed { i, s -> line(s, y = 100f + i * 34f) }.toTypedArray()
        )))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        for (want in listOf("张某某", "李某某", "王某某", "赵某", "某某某")) {
            assertTrue("占位姓名漏检：$want / $names", want in names)
        }
        assertTrue("「到庭」被误判成姓名：$names", names.none { it.contains("到庭") })
    }

    // ---- 2026-12-19 二轮 issue：编号 / 车牌 / 并列末位 / 跨行护栏 --------------------------------

    @Test
    fun letter_prefixed_medical_numbers_are_detected() {
        val fs = Detector.detect(listOf(page(
            line("门诊号：MZ20261128001", y = 100f),
            line("住院号：ZY20261201007", y = 134f),
            line("病案号：BA-102938", y = 168f),
            line("就诊号 887123", y = 202f)
        )))
        val out = fs.filter { it.type == Kind.OUTPATIENT }.map { it.text }
        val inp = fs.filter { it.type == Kind.INPATIENT }.map { it.text }
        assertTrue("门诊号漏检：$out", "MZ20261128001" in out && "887123" in out)
        assertTrue("住院/病案号漏检：$inp", "ZY20261201007" in inp && "BA-102938" in inp)
    }

    @Test
    fun plate_context_accepts_plate_number_labels() {
        val fs = Detector.detect(listOf(page(
            line("公务用车车牌号：晋B12345", y = 100f),
            line("公司车辆：京A12345", y = 134f)
        )))
        val plates = fs.filter { it.type == Kind.PLATE }.map { it.text }
        assertTrue("车牌漏检：$plates", "晋B12345" in plates && "京A12345" in plates)
    }

    @Test
    fun list_last_name_before_verb_is_detected() {
        val fs = Detector.detect(listOf(page(line("王欣、龚宇、姚玲共同出席。"))))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("并列末位姓名漏检：$names", "姚玲" in names && "王欣" in names && "龚宇" in names)
    }

    @Test
    fun cross_line_merge_ignores_label_lines() {
        val fs = Detector.detect(listOf(page(
            line("患者姓名：李方", y = 100f),
            line("申请人：张伟", y = 134f)
        )))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("标签行首被拼成假名：$names", names.none { it.contains("方申") })
        assertTrue("原姓名漏检：$names", "李方" in names && "张伟" in names)
    }

    // ---- 2026-12-19 复核包：姓名框右边界只能来自姓名自身字符框 ---------------------------------

    @Test
    fun name_box_right_edge_is_name_bbox_only_text_and_ocr() {
        val text = "双方存在劳动关系，杨利栋于 2026 年 1 月申请仲裁。"
        val i = text.indexOf("杨利栋")
        val e = i + 3
        // 文字层
        val fs = Detector.detect(listOf(page(line(text))))
        val nm = fs.firstOrNull { it.type == Kind.NAME && it.text == "杨利栋" }
        assertTrue("杨利栋没识别", nm != null)
        val tl = line(text)
        val lastX1 = tl.chars[e - 1]!!.rect!!.x1
        val nextX0 = tl.chars[e]!!.rect!!.x0
        assertTrue("文字层姓名框右扩：${nm!!.rect} 末字x1=$lastX1 下一字x0=$nextX0",
            nm.rect.x1 <= lastX1 + 0.5f && nm.rect.x1 <= nextX0 + 0.01f)

        // OCR 行：字框互相压着（字距 8、框宽 10），且末字框故意偏窄（宽 5）
        fun ocrBoxes(t: String): ArrayList<CharBox?> {
            val out = ArrayList<CharBox?>()
            for ((k, ch) in t.withIndex()) {
                val x = 40f + k * 8f
                val w = if (ch.code < 0x2E80) 4f else 10f
                out.add(CharBox(ch, Rect(x, 100f, x + w, 122f)))
            }
            return out
        }
        val boxes = ocrBoxes(text)
        val lr = boxes[e - 1]!!.rect!!
        boxes[e - 1] = CharBox('栋', Rect(lr.x0, lr.y0, lr.x0 + 5f, lr.y1))
        val fo = Detector.detect(listOf(PageText(0, 595f, 842f, listOf(Line(text, boxes, ocr = true)))))
        val no = fo.firstOrNull { it.type == Kind.NAME && it.text == "杨利栋" }
        assertTrue("OCR 杨利栋没识别", no != null)
        assertTrue("OCR 姓名框右扩：${no!!.rect} 下一字x0=${boxes[e]!!.rect!!.x0}",
            no.rect.x1 <= boxes[e]!!.rect!!.x0 + 0.01f)
        assertTrue("OCR 末字窄框没有补宽：${no.rect}", no.rect.x1 >= lr.x0 + 5f - 0.01f)
    }

    // ---- 2026-12-19 第三轮真实文档：安卓端补齐文字层折行/粘连三项 -----------------------------

    @Test
    fun compound_surname_wrap_is_joined_and_fragment_removed() {
        val fs = Detector.detect(listOf(page(
            line("原告：欧阳", y = 100f),
            line("志强，男，1978年9月12日出生。", y = 134f)
        )))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("复姓折行没合并：$names", "欧阳志强" in names)
        assertTrue("残缺复姓没撤掉：$names", "欧阳" !in names)
    }

    @Test
    fun glued_phone_before_idcard_is_split() {
        val fs = Detector.detect(listOf(page(line("139-1234-5678440301198506151238"))))
        val phones = fs.filter { it.type == Kind.PHONE }.map { it.text }
        assertTrue("粘连表格里手机号没拆出来：$phones",
            phones.any { it.filter { c -> c.isDigit() }.length == 11 })
    }

    @Test
    fun phone_label_wrap_joins_both_halves() {
        val fs = Detector.detect(listOf(page(
            line("出租方（甲方）：赵志强，联系电话：1", y = 100f),
            line("3700137000。", y = 134f)
        )))
        val ph = fs.filter { it.type == Kind.PHONE && it.note == "跨行拼接" }
        assertTrue("电话折行两段没盖全：${ph.map { it.text + "@" + it.rect }}", ph.size >= 2)
        val digits = ph.joinToString("") { f -> f.text.filter { c -> c.isDigit() } }
        assertTrue("拼起来不是原号码：$digits", digits == "13700137000")
    }

    // ---- 2026-12-19 第三轮：安卓端补齐医疗落款/聊天称呼/票据降噪三项 ---------------------------

    @Test
    fun medic_signature_is_detected_with_or_without_colon() {
        val fs = Detector.detect(listOf(page(line("科主任:周志强 主治医师:王建国 住院医师李静"))))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("医疗落款姓名漏检：$names",
            "周志强" in names && "王建国" in names && "李静" in names)
    }

    @Test
    fun dialog_call_name_before_you_is_detected() {
        val fs = Detector.detect(listOf(page(line("李周志强,你新手机号是"))))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("对话称呼姓名漏检：$names", "周志强" in names)
        assertTrue("头像单字粘进姓名：$names", "李周志强" !in names)
    }

    @Test
    fun boiler_line_does_not_take_two_char_prose_names() {
        val lines = listOf(
            line("用亡(关月)言向专用草中方(盖单):甲方(盖章)合同专用章", y = 100f),
            line("中国工商银行国工K工中国工商银行行日电子转账向单电发恒丰电子转账回单", y = 134f)
        )
        val names = Detector.detect(listOf(page(*lines.toTypedArray())))
            .filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("票据/印章行误判姓名：$names", names.isEmpty())
    }

    // ---- 2026-12-20 Rev9 深度复核 + 第四轮 English 专项：安卓文字层英文规则同步 -------------

    @Test
    fun english_names_title_caps_reverse_and_accents() {
        val fs = Detector.detect(listOf(page(
            line("Mr. John Smith signed the agreement.", y = 100f),
            line("JOHN SMITH signed the attached affidavit.", y = 134f),
            line("Name: Smith, John", y = 168f),
            line("José García and François Müller met.", y = 202f),
            line("Ana María de la Cruz signed.", y = 236f)
        )))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        for (want in listOf("John Smith", "JOHN SMITH", "Smith, John", "José García",
                "Ana María de la Cruz")) {
            assertTrue("英文姓名「$want」漏检：$names", names.any { it == want })
        }
    }

    @Test
    fun english_cross_line_name_and_chinese_after_role() {
        val fs = Detector.detect(listOf(page(
            line("Mr. John", y = 100f),
            line("Smith signed the lease.", y = 134f),
            line("The tenant 王五 signed another lease.", y = 168f)
        )))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("英文跨行姓名漏检：$names", names.count { it == "John Smith" } >= 1)
        assertTrue("中英混排角色后中文名漏检：$names", "王五" in names)
    }

    @Test
    fun english_entities_test_cards_and_international_address() {
        val fs = Detector.detect(listOf(page(
            line("Phone: 1-800-555-0199", y = 100f),
            line("Passport No: X12345678", y = 134f),
            line("SSN: 123 45 6789", y = 168f),
            line("Bank Card: 4000 0000 0000 0002", y = 202f),
            line("3782 822463 10005", y = 236f),
            line("Address: 10 Downing Street, London SW1A 2AA", y = 270f)
        )))
        val texts = fs.map { it.type to it.text }
        assertTrue("英文免费电话漏检：$texts",
            texts.any { it.first == Kind.TEL && it.second == "1-800-555-0199" })
        assertTrue("护照号漏检：$texts",
            texts.any { it.first == Kind.IDCARD && it.second == "X12345678" })
        assertTrue("空格 SSN 漏检：$texts",
            texts.any { it.first == Kind.IDCARD && it.second == "123 45 6789" })
        assertTrue("测试卡漏检：$texts",
            texts.any { it.first == Kind.BANKCARD && it.second.contains("4000") })
        assertTrue("Amex 分组漏检：$texts",
            texts.any { it.first == Kind.BANKCARD && it.second.contains("3782") })
        assertTrue("多国地址尾部残留：$texts",
            texts.any { it.first == Kind.ADDRESS && it.second.contains("SW1A 2AA") })
    }

    @Test
    fun english_contract_phrases_are_not_names() {
        val fs = Detector.detect(listOf(page(
            line("The Notary Public clause applies here.", y = 100f),
            line("The Intellectual Property clause applies here.", y = 134f),
            line("Software Engineer and Quality Assurance", y = 168f)
        )))
        val names = fs.filter { it.type == Kind.NAME }.map { it.text }
        assertTrue("英文合同短语误判姓名：$names", names.isEmpty())
    }
}
