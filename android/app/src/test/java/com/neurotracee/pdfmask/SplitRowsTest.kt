package com.neurotracee.pdfmask

import com.neurotracee.pdfmask.core.OcrEngine
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** splitRows：一个检测框里压着两行字时必须切开，单行绝不能切。 */
class SplitRowsTest {

    private fun img(w: Int, h: Int, rows: List<IntRange>, ink: Int = 30): IntArray {
        val a = IntArray(w * h) { 240 }
        for (r in rows) for (y in r) if (y in 0 until h) for (x in 2 until w - 2) a[y * w + x] = ink
        return a
    }

    @Test
    fun twoRowsSplit() {
        val a = img(300, 110, listOf(6..44, 66..104))
        val segs = OcrEngine.splitRows(a, 300, 110, 40f)
        println("两行 -> $segs")
        assertEquals(2, segs.size)
    }

    @Test
    fun singleRowUntouched() {
        val a = img(300, 46, listOf(6..40))
        val segs = OcrEngine.splitRows(a, 300, 46, 40f)
        println("单行 -> $segs")
        assertTrue(segs.isEmpty())
    }

    @Test
    fun innerGapNotSplit() {
        // 同一个字的上下两截之间只有 2 像素白缝（抗锯齿留下的），不能当成两行。
        // 门槛按 0.08 字高走：这份材料上真实的行间空隙最窄只有 7 像素
        // （行距紧、带透视），门槛再高一点，真正的双行框就会被全部挡掉。
        val a = img(300, 64, listOf(6..28, 30..58))
        val segs = OcrEngine.splitRows(a, 300, 64, 40f)
        println("字内空隙 -> $segs")
        assertTrue(segs.isEmpty())
    }
}
