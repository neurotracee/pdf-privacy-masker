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
}
