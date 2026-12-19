package com.neurotracee.pdfmask

import com.neurotracee.pdfmask.core.Kind
import com.neurotracee.pdfmask.core.ReplaceBook
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * 统一替换账本的规则测试。
 *
 * 与桌面端 dev/proto_replace_map.py 的 7 个用例一一对应：
 * 两端规则必须同义，任何一侧改了编号规则，这里就该红。
 */
class ReplaceBookTest {

    @Test
    fun offModeNeverReplaces() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_OFF)
        assertNull(b.get("张某某", Kind.NAME))
    }

    @Test
    fun sameNameSameAliasWithinDocument() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        val vals = (1..5).map { b.get("张某某", Kind.NAME) }
        assertEquals(setOf("甲某"), vals.toSet())
        assertEquals(5, vals.size)
    }

    @Test
    fun crossDocumentConsistent() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        b.get("张某某", Kind.NAME)
        // 第 2 份文档里先出现别的名字，再出现旧名字：旧名字不能重编号
        val other = b.get("李某某", Kind.NAME)
        val again = b.get("张某某", Kind.NAME)
        assertEquals("甲某", again)
        assertEquals("乙某", other)
    }

    @Test
    fun firstSeenOrderAssignsStems() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        assertEquals(listOf("甲某", "乙某", "丙某"),
            listOf("李某某", "张某某", "王某某").map { b.get(it, Kind.NAME) })
    }

    @Test
    fun customWinsOverPreset() {
        val b = ReplaceBook(custom = mapOf("张某某" to "赵某某"), mode = ReplaceBook.MODE_NEUTRAL)
        assertEquals("赵某某", b.get("张某某", Kind.NAME))
        assertEquals("甲某", b.get("李某某", Kind.NAME))
    }

    @Test
    fun otherTypesKeepMasked() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        assertNull(b.get("某手机号", Kind.PHONE))
        assertNull(b.get("某证件号", Kind.IDCARD))
    }

    @Test
    fun placeholderModeUsesBracketNumbers() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_PLACEHOLDER)
        assertEquals("〔人01〕", b.get("张某某", Kind.NAME))
        assertEquals("〔人02〕", b.get("李某某", Kind.NAME))
        // 同一人再问仍是同一个占位符
        assertEquals("〔人01〕", b.get("张某某", Kind.NAME))
    }

    @Test
    fun repeatedQueryIsIdempotent() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        val first = b.get("张某某", Kind.NAME)
        repeat(20) { assertEquals(first, b.get("张某某", Kind.NAME)) }
        assertEquals(1, b.snapshot().size)
    }

    @Test
    fun modesKeepSeparateBooks() {
        // 先在中性模式分过号，再切占位符：不能被中性缓存截住继续吐「甲某」
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        assertEquals("甲某", b.get("张某某", Kind.NAME))
        b.setMode(ReplaceBook.MODE_PLACEHOLDER)
        assertEquals("〔人01〕", b.get("张某某", Kind.NAME))
        // 切回去仍回到原来的编号
        b.setMode(ReplaceBook.MODE_NEUTRAL)
        assertEquals("甲某", b.get("张某某", Kind.NAME))
    }

    @Test
    fun customAddedAfterPresetWinsImmediately() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        assertEquals("甲某", b.get("张某某", Kind.NAME))
        b.setCustom(mapOf("张某某" to "赵某某"))
        // 自定义必须在缓存之前判断，否则先分过号的词永远换不掉
        assertEquals("赵某某", b.get("张某某", Kind.NAME))
        b.setCustom(emptyMap())
        // 删掉自定义后回到原预设编号，不重新发号
        assertEquals("甲某", b.get("张某某", Kind.NAME))
    }

    @Test
    fun explicitModeOverridesStoredMode() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_PLACEHOLDER)
        assertEquals("甲某", b.get("张某某", Kind.NAME, ReplaceBook.MODE_NEUTRAL))
        assertEquals("〔人01〕", b.get("张某某", Kind.NAME, ReplaceBook.MODE_PLACEHOLDER))
    }

    @Test
    fun orgAliasesUseLetterAndSuffix() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        assertEquals("A公司", b.get("平城市恒远劳务有限公司", Kind.COMPANY))
        assertEquals("B集团", b.get("云州建工集团有限公司", Kind.COMPANY))
        assertEquals("C分公司", b.get("平城鑫达分公司", Kind.COMPANY))
        // 同一原文再问仍是同一个假名
        assertEquals("A公司", b.get("平城市恒远劳务有限公司", Kind.COMPANY))
        assertEquals("〔企01〕", b.get("平城市恒远劳务有限公司", Kind.COMPANY, ReplaceBook.MODE_PLACEHOLDER))
    }

    @Test
    fun stemOverflowCycles() {
        val b = ReplaceBook(mode = ReplaceBook.MODE_NEUTRAL)
        val vals = (0 until 12).map { b.get("人%02d".format(it), Kind.NAME) ?: "" }
        assertEquals("甲某", vals[0])
        assertEquals("癸某", vals[9])
        assertEquals("甲某2", vals[10])
        assertEquals(12, vals.toSet().size)
        assertTrue(vals.all { it.endsWith("某") || it.last().isDigit() })
    }
}
