package com.neurotracee.pdfmask

import com.neurotracee.pdfmask.core.PageExport
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** 按页导出的纯逻辑：选页清洗、文件数、文件名 */
class PageExportTest {

    @Test
    fun keepsOrderDropsDuplicates() {
        // 用户先点 3、再点 1、再点 3（第二次是取消再点回）：顺序按第一次出现算
        assertEquals(listOf(2, 0), PageExport.sanitize(listOf(2, 0, 2), 10))
    }

    @Test
    fun dropsOutOfRange() {
        assertEquals(listOf(0, 4), PageExport.sanitize(listOf(0, -1, 4, 99), 5))
        assertEquals(0, PageExport.sanitize(listOf(0, 1), 0).size)
        assertEquals(0, PageExport.sanitize(listOf(-3), 5).size)
    }

    @Test
    fun droppedCountCoversBothCases() {
        assertEquals(2, PageExport.droppedCount(listOf(0, 0, 7), 3))
        assertEquals(0, PageExport.droppedCount(listOf(0, 1), 3))
    }

    @Test
    fun fileCountPerMode() {
        val pages = listOf(0, 2, 3)
        assertEquals(1, PageExport.fileCount(pages, PageExport.MODE_MERGED))
        assertEquals(3, PageExport.fileCount(pages, PageExport.MODE_PAGE_PDFS))
        assertEquals(3, PageExport.fileCount(pages, PageExport.MODE_PAGE_IMAGES))
        assertEquals(1, PageExport.fileCount(listOf(1), PageExport.MODE_MERGED))
    }

    @Test
    fun namesArePredictable() {
        val merged = PageExport.mergedName("合同 2026.pdf", listOf(0, 2, 3), PageExport.MODE_MERGED)
        // 断开的两段用顿号：1、3-4。旧行为「第1-3-4页」会被读成第 1 到第 4 页。
        assertEquals("合同 2026_第1、3-4页.pdf", merged)

        val onePage = PageExport.mergedName("合同.pdf", listOf(4), PageExport.MODE_MERGED)
        assertEquals("合同_第5页.pdf", onePage)

        val img = PageExport.pageName("合同.pdf", 2, PageExport.MODE_PAGE_IMAGES)
        assertEquals("合同_第3页.png", img)

        val pdf = PageExport.pageName("合同.pdf", 0, PageExport.MODE_PAGE_PDFS)
        assertEquals("合同_第1页.pdf", pdf)
    }

    @Test
    fun baseNameStripsIllegalCharsAndExtension() {
        val n = PageExport.baseName("a/b:c*d?.pdf")
        assertFalse(n.contains("/"))
        assertFalse(n.contains(":"))
        assertFalse(n.contains("*"))
        assertFalse(n.contains("?"))
        assertFalse(n.endsWith(".pdf"))
        assertTrue(n.isNotBlank())
    }

    @Test
    fun baseNameFallsBackAndTruncates() {
        assertEquals("PDF", PageExport.baseName(".pdf"))
        assertEquals(48, PageExport.baseName("文".repeat(200) + ".pdf").length)
    }
}
