package com.neurotracee.pdfmask

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * 发布正文 → 更新弹窗文案：一句话摘要要在 100 字内，条目要按平台归类，
 * 正文里不能残留 Markdown 记号。
 */
class ReleaseDigestTest {

    private val body = """
        # v1.4.4 版本说明（Windows + 安卓）

        **中文** | [English](#v144-release-notes)

        更新级别：建议

        > **一句话**：注释和书签里只出现的姓名地址不再漏打；安卓注释文字改成整块马赛克。

        这一版补掉上一版留下的三处同类残口。

        ---

        ## 1. 修复：注释和书签里独自出现的姓名、地址会漏（Windows）

        正文里没出现过的姓名、地址，现在也会被认出来。

        ```
        书签: 附件：赵** 体检报告
        ```

        ## 2. 修复：安卓端注释里的文字会变成像素（安卓）

        整块盖马赛克，宁可多盖也不漏。`0512****1234` 也遮住了。

        ## 3. 下载

        - Windows：PDFPrivacyMasker-1.4.4.exe

        # v1.4.4 Release Notes (Windows + Android)

        [中文](#v144) | **English**

        Update level: suggested

        > **In one line**: annotation/bookmark leaks fixed; Android comment text now mosaicked.

        ## 1. Fixed: annotation and bookmark leaks (Windows)

        Names that never appeared in the body are recognised now.

        ## 2. Fixed: Android comment text became pixels (Android)

        The annotation box is mosaicked whole.
    """.trimIndent()

    @Test
    fun brief_is_short_and_clean() {
        val d = ReleaseDigest.of(body)
        val zh = d.zh!!.brief
        assertTrue(zh.isNotEmpty())
        assertTrue("中文摘要 $zh", zh.length <= ReleaseDigest.MAX_BRIEF_ZH)
        assertTrue(zh.startsWith("注释和书签里只出现的姓名地址"))
        assertFalse(zh.contains("**"))
        assertFalse(zh.startsWith("更新级别"))

        val en = d.en!!.brief
        assertTrue(en.isNotEmpty())
        assertTrue(en.length <= ReleaseDigest.MAX_BRIEF_EN)
        assertTrue(en.startsWith("annotation/bookmark"))
    }

    @Test
    fun items_carry_platform_tags() {
        val d = ReleaseDigest.of(body)
        val items = d.zh!!.items
        assertEquals(2, items.size)
        assertEquals("win", items[0].platform)
        assertEquals("android", items[1].platform)
        assertTrue(items[0].title.startsWith("修复："))
        // 平台标注已经从标题里剥掉，界面用标签单独显示
        assertFalse(items[0].title.contains("Windows"))
        // 下载章节不该占弹窗的地方
        assertTrue(items.none { it.title.contains("下载") })
        // 打码示例里的星号必须原样保留
        assertTrue(items[1].lines.joinToString("\n").contains("0512****1234"))
        assertTrue(d.en!!.items.size == 2)
    }

    @Test
    fun upgrade_hint_section_is_not_an_item() {
        // 标题里夹着「需要手动下载」的升级提示，是说明不是变更，不该占弹窗
        val d = ReleaseDigest.of(
            "# v9.9.9\n\n> **一句话**：这是一段足够长的摘要文字，用来验证解析。\n\n" +
                "## ⚠️ 从 1.4.10.1 及更早版本升级，需要手动下载这一次\n\n旧版看不到新版。\n\n" +
                "## 修复（Windows）\n\n- 某个按钮点不动。"
        )
        assertTrue(d.zh!!.items.none { it.title.contains("下载") })
        assertTrue(d.zh!!.items.isNotEmpty())
    }

    @Test
    fun real_fix_mentioning_download_is_kept() {
        // 但「修复：下载…」是真条目，不能因为含「下载」就丢（历史上退回过一次）
        val d = ReleaseDigest.of(
            "# v9.9.9\n\n> **一句话**：这是一段足够长的摘要文字，用来验证解析。\n\n" +
                "## 修复：下载回来的包是 .zip\n\n- 安卓下载地址后缀错了。"
        )
        assertEquals(1, d.zh!!.items.size)
        assertTrue(d.zh!!.items[0].title.contains("下载"))
    }

    @Test
    fun empty_body_gives_nothing() {
        val d = ReleaseDigest.of("")
        assertTrue(d.zh!!.brief.isEmpty())
        assertTrue(d.zh!!.items.isEmpty())
        assertEquals(null, d.en)
        assertEquals(null, d.pick(en = true))
    }

    @Test
    fun desktop_tag_is_not_windows() {
        // 「桌面端 / desktop」不等于 Windows：标题里写了 macOS 就归 mac
        val d = ReleaseDigest.of(
            "# v9.9.9\n\n> **一句话**：这是一段足够长的摘要文字，用来验证解析。\n\n" +
                "## 1. 修复中英混排（Windows + 安卓）\n\n- 漏遮。\n\n" +
                "## 2. macOS 实测问题修复（桌面端）\n\n- 图标。\n\n" +
                "## 3. 内核升级至 PyMuPDF 2.3（Windows / Linux / macOS Apple Silicon）\n\n- 引擎换代。\n\n" +
                "## 4. 同步修复（桌面端）\n\n- 通用。\n\n" +
                "## 5. 修复 MAC 地址识别（桌面端）\n\n- 不是 macOS。\n\n" +
                "## 安装包与校验\n\n- PDFPrivacyMasker-9.9.9.exe"
        )
        val items = d.zh!!.items
        assertEquals(listOf("both", "mac", "desktop", "desktop", "desktop"), items.map { it.platform })
        assertFalse(items.any { it.title.contains("安装包") })
        assertEquals("mac", ReleaseDigest.of(
            "# v9.9.9\n\n中文说明。\n\n# Release Notes\n\n" +
                "## macOS fixes (desktop)\n\n- Icon.\n"
        ).en!!.items.single().platform)
    }

    @Test
    fun falls_back_to_first_paragraph() {
        val d = ReleaseDigest.of("# v9.9.9\n\n这次就是修了几个小问题。\n\n## 修复\n\n- 某个按钮点不动。")
        assertEquals("这次就是修了几个小问题。", d.zh!!.brief)
        assertEquals("both", d.zh!!.items.single().platform)
    }
}
