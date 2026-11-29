package com.neurotracee.pdfmask

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import org.junit.Assert.assertEquals
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner

/**
 * 「上次崩溃」提示只弹一次：记下的会话 id 必须落到 SharedPreferences 里。
 *
 * 真实反馈：正常退出、切后台、被系统杀掉之后，下次一开就弹「上次可能崩溃过」。
 * 判定已经改成「只有日志里真有 FATAL 才算崩溃」（见 LogStore），
 * 这里守的是另一半——同一个崩溃只打扰一次，重开程序 / 转屏都不该再弹。
 *
 * 注意：AppPrefs 是单例、init 只认第一次（Robolectric 每个测试方法换一个
 * Application，但 object 不重建），所以这里只用**一个**测试方法，避免
 * 「sp 指向上一个 Application」的假失败。
 */
@RunWith(RobolectricTestRunner::class)
class AppPrefsCrashTest {

    @Test
    fun seen_crash_session_is_persisted_and_not_cleared_by_empty() {
        val ctx = ApplicationProvider.getApplicationContext<Context>()
        AppPrefs.init(ctx)

        AppPrefs.markCrashSeen("deadbeef")
        assertEquals("deadbeef", AppPrefs.seenCrashSession)
        val sp = ctx.getSharedPreferences("pdfmask", Context.MODE_PRIVATE)
        assertEquals("deadbeef", sp.getString("seenCrashSession", null))

        // 空会话 id 不能把已有记录清掉，否则同一个崩溃会重新弹
        AppPrefs.markCrashSeen("")
        assertEquals("deadbeef", AppPrefs.seenCrashSession)
    }
}
