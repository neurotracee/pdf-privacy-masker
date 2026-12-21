package com.neurotracee.pdfmask

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner

/**
 * 下载源多维判定（与桌面端 pdfmask_update.score_source_signals 同一套权重）。
 * 纯函数，不发网络请求。
 */
@RunWith(RobolectricTestRunner::class)
class DownloadSourceTest {
    @Test
    fun domestic_environment_prefers_gitee() {
        assertTrue(DownloadSource.preferGiteeByScore(true, "CN", 480, "domestic"))
        assertTrue(DownloadSource.preferGiteeByScore(true, "CN", 480, null))
    }

    @Test
    fun foreign_environment_prefers_github() {
        assertFalse(DownloadSource.preferGiteeByScore(false, "US", -300, "foreign"))
        assertFalse(DownloadSource.preferGiteeByScore(false, "JP", 540, "foreign"))
    }

    @Test
    fun single_condition_is_not_enough() {
        // 只有系统语言是外语，其余国内/未知 → 底分 2 -1 +2 +2 = 5 → Gitee
        assertTrue(DownloadSource.preferGiteeByScore(false, "CN", 480, null))
        // 外语 + 海外地区 + 东八区 + IP 未知：2 -1 -1 +2 = 2 → Gitee（不靠单一条件）
        assertTrue(DownloadSource.preferGiteeByScore(false, "US", 480, null))
        // 但海外 IP 能压下东八区：2 -1 -1 +2 -3 = -1 → GitHub
        assertFalse(DownloadSource.preferGiteeByScore(false, "US", 480, "foreign"))
    }

    @Test
    fun ip_confirms_domestic_when_other_signals_foreign() {
        // 2 -1 -1 -2 +4 = 2 → Gitee
        assertTrue(DownloadSource.preferGiteeByScore(false, "US", -300, "domestic"))
    }

    @Test
    fun chinese_abroad_uses_github() {
        // 中文/中国地区但海外时区、海外 IP：2 +1 +2 -2 -3 = 0 → GitHub
        assertFalse(DownloadSource.preferGiteeByScore(true, "CN", -300, "foreign"))
    }

    @Test
    fun chinese_domestic_beats_foreign_ip() {
        // 2 +1 +2 +2 -3 = 4 → Gitee
        assertTrue(DownloadSource.preferGiteeByScore(true, "CN", 480, "foreign"))
    }

    @Test
    fun unknown_environment_falls_back_to_gitee() {
        assertTrue(DownloadSource.preferGiteeByScore(null, null, null, null))
        assertTrue(DownloadSource.preferGiteeByScore(false, null, null, null))
        assertTrue(DownloadSource.preferGiteeByScore(null, "HK", 480, null))
    }

    @Test
    fun parsers_detect_domestic_and_foreign() {
        assertEquals("domestic", DownloadSource.parseIpip("当前 IP：1.1.1.1  来自于：中国 山西 大同 移动"))
        assertEquals("foreign", DownloadSource.parseIpip("当前 IP：8.8.8.8  来自于：美国 加利福尼亚"))
        assertNull(DownloadSource.parseIpip("当前 IP：10.0.0.1  来自于：局域网"))
        assertEquals("domestic", DownloadSource.parsePconline("{\"ip\":\"1.1.1.1\",\"pro\":\"广东省\",\"city\":\"深圳市\"}"))
        assertEquals("foreign", DownloadSource.parsePconline("{\"ip\":\"8.8.8.8\",\"pro\":\"美国\",\"city\":\"\"}"))
        assertNull(DownloadSource.parsePconline("not json"))
    }

    @Test
    fun forced_source_parsing() {
        assertEquals("cnb", DownloadSource.forcedSource("CNB"))
        assertEquals("atomgit", DownloadSource.forcedSource(" AtomGit "))
        assertEquals("gitee", DownloadSource.forcedSource("gitee"))
        assertEquals("github", DownloadSource.forcedSource("GITHUB"))
        assertNull(DownloadSource.forcedSource("auto"))
        assertNull(DownloadSource.forcedSource(""))
        assertNull(DownloadSource.forcedSource(null))
        assertNull(DownloadSource.forcedSource("nonsense"))
    }

    @Test
    fun download_urls_follow_preferred_source() {
        val giteeFirst = Updater.downloadUrls(
            "https://github.com/neurotracee/pdf-privacy-masker/releases/download/v1.4.12.17/PDFPrivacyMasker-1.4.12.17-arm64.apk",
            "v1.4.12.17", "PDFPrivacyMasker-1.4.12.17-arm64.apk", preferGitee = true
        )
        assertEquals(4, giteeFirst.size)
        assertTrue(giteeFirst[0].startsWith("https://gitee.com/"))
        assertTrue(giteeFirst[1].startsWith("https://cnb.cool/"))
        assertTrue(giteeFirst[2].startsWith("https://atomgit.com/"))
        assertTrue(giteeFirst[3].contains("github.com"))

        val githubFirst = Updater.downloadUrls(
            "https://github.com/neurotracee/pdf-privacy-masker/releases/download/v1.4.12.17/PDFPrivacyMasker-1.4.12.17-arm64.apk",
            "v1.4.12.17", "PDFPrivacyMasker-1.4.12.17-arm64.apk", preferGitee = false
        )
        assertEquals(4, githubFirst.size)
        assertTrue(githubFirst[0].startsWith("https://github.com/"))
        assertTrue(githubFirst[1].startsWith("https://gitee.com/"))
        assertTrue(githubFirst[2].startsWith("https://cnb.cool/"))
        assertTrue(githubFirst[3].startsWith("https://atomgit.com/"))
    }
}
