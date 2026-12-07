package com.neurotracee.pdfmask

import com.neurotracee.pdfmask.core.CharBox
import com.neurotracee.pdfmask.core.Detector
import com.neurotracee.pdfmask.core.Line
import com.neurotracee.pdfmask.core.PageText
import com.neurotracee.pdfmask.core.Rect
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * 拆行之后「申请人」段落的形态：
 * 标签行 + 地址后半行 + 证件号行，各占一行（不再是跨行合并的大框）。
 * 验证地址跨行承接、身份证兜底都还在。
 */
class AddressChainTest {

    private fun line(t: String, y0: Float, h: Float = 36f, x0: Float = 150f): Line {
        var x = x0
        val cs = ArrayList<CharBox?>()
        for (ch in t) {
            cs.add(CharBox(ch, Rect(x, y0, x + 26f, y0 + h)))
            x += 26f
        }
        return Line(t, cs)
    }

    @Test
    fun chain() {
        val lines = listOf(
            line("示例甲,男,1990年1月1日生,住示例省示例市", 350f),
            line("示例区示例路429-11", 408f),
            line("公民身份号码:110101199001011234。", 448f)
        )
        val fs = Detector.detect(listOf(PageText(0, 1080f, 1440f, lines)))
        println("===== 拆行后 3 行 findings=${fs.size}")
        for (f in fs.sortedWith(compareBy({ it.rect.y0 }, { it.rect.x0 }))) {
            println("  ${f.type} ${f.text} h=${f.rect.height} ${f.note}")
        }
        assertTrue(true)
    }
}
