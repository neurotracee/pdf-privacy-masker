package com.neurotracee.pdfmask

import android.content.Context
import android.content.SharedPreferences
import java.io.ByteArrayOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.util.Locale
import java.util.TimeZone

/**
 * 下载源的国内优先多维判定（v1.4.12.17 起）。
 *
 * 规则与桌面端 pdfmask_update.py 完全一致：默认优先国内资源（Gitee），
 * 再看系统语言、地区、时区、IP 归属四个维度加权评分（>= 1 判为国内环境）。
 * 任何单一条件都不足以把国内用户赶去 GitHub；IP 查询失败只记 0 分，
 * 其余维度照常综合，所有维度都拿不到时仍按国内兜底。
 * 后续新增任何下载场景（更新包、模型包等）都必须经由本对象给出的偏好/顺序。
 */
object DownloadSource {
    private const val PREF = "download_geo"
    private const val KEY_STATE = "ipState"
    private const val KEY_AT = "ipAt"
    private const val TTL_MS = 12L * 3600L * 1000L
    private val DOMESTIC = setOf("CN", "HK", "MO", "TW")
    private const val URL_IPIP = "https://myip.ipip.net"
    private const val URL_PCONLINE = "https://whois.pconline.com.cn/ipJson.jsp?json=true"
    private val DOMESTIC_MARKERS = listOf(
        "中国", "北京", "天津", "上海", "重庆", "河北", "山西", "辽宁", "吉林",
        "黑龙江", "江苏", "浙江", "安徽", "福建", "江西", "山东", "河南", "湖北",
        "湖南", "广东", "海南", "四川", "贵州", "云南", "陕西", "甘肃", "青海",
        "台湾", "内蒙古", "广西", "西藏", "宁夏", "新疆", "香港", "澳门"
    )
    @Volatile private var refreshing = false

    /**
     * 纯评分函数（可单测）：>= 1 判为国内环境（Gitee / 国内资源优先）。
     *
     * - 底分 +2：没有任何证据时默认国内优先，单一外语信号不足以翻到 GitHub；
     * - 语言：中文 +1 / 明确外语 -1；
     * - 地区：CN/HK/MO/TW +2 / 明确其它地区 -1；
     * - 时区：UTC+8 +2（UTC+7/+9 +1）/ 其它已知时区 -2；
     * - IP 归属：国内 +4 / 明确海外 -3 / 查不到 0。
     * 任一参数为 null 表示该维度取不到，按 0 处理。
     */
    fun score(langZh: Boolean?, region: String?, utcOffsetMinutes: Int?, ipState: String?): Int {
        var score = 2
        when (langZh) {
            true -> score += 1
            false -> score -= 1
            null -> {}
        }
        val r = (region ?: "").trim().uppercase(Locale.US)
        if (r in DOMESTIC) score += 2 else if (r.isNotEmpty()) score -= 1
        if (utcOffsetMinutes != null) {
            score += when (utcOffsetMinutes) {
                480 -> 2
                420, 540 -> 1
                else -> -2
            }
        }
        score += when (ipState) {
            "domestic" -> 4
            "foreign" -> -3
            else -> 0
        }
        return score
    }

    fun preferGiteeByScore(
        langZh: Boolean?, region: String?, utcOffsetMinutes: Int?, ipState: String?
    ): Boolean = score(langZh, region, utcOffsetMinutes, ipState) >= 1

    private fun prefs(ctx: Context): SharedPreferences =
        ctx.applicationContext.getSharedPreferences(PREF, Context.MODE_PRIVATE)

    fun cachedIpState(ctx: Context): String? {
        val p = prefs(ctx)
        val at = p.getLong(KEY_AT, 0L)
        if (at <= 0 || System.currentTimeMillis() - at > TTL_MS) return null
        return p.getString(KEY_STATE, null)?.takeIf { it == "domestic" || it == "foreign" }
    }

    /** 系统语言是否中文；取不到返回 null（该维度记 0 分，不按海外处理）。 */
    private fun localLanguageZh(ctx: Context): Boolean? {
        return try {
            val lang = ctx.resources.configuration.locales.get(0)
                ?.language?.lowercase(Locale.US).orEmpty()
            if (lang.isBlank()) null else lang.startsWith("zh")
        } catch (e: Exception) {
            null
        }
    }

    /** 系统地区（ISO 两位，如 CN/US）；取不到返回 null。 */
    private fun localRegion(ctx: Context): String? {
        return try {
            val c = ctx.resources.configuration.locales.get(0)
                ?.country?.uppercase(Locale.US).orEmpty()
            c.ifBlank { null }
        } catch (e: Exception) {
            null
        }
    }

    private fun localUtcMinutes(): Int? {
        return try {
            TimeZone.getDefault().getOffset(System.currentTimeMillis()) / 60000
        } catch (e: Exception) {
            null
        }
    }

    /** 当前是否优先国内资源（Gitee）：本地三维 + 缓存的 IP 归属（不发网络请求）。 */
    fun preferGitee(ctx: Context): Boolean {
        return preferGiteeByScore(
            localLanguageZh(ctx), localRegion(ctx), localUtcMinutes(), cachedIpState(ctx)
        )
    }

    private val SOURCE_NAMES = listOf("gitee", "cnb", "atomgit", "github")

    /** 用户强制指定的源（gitee / cnb / atomgit / github）；auto/空/非法值返回 null。 */
    fun forcedSource(updateSource: String?): String? {
        val p = (updateSource ?: "auto").trim().lowercase(Locale.US)
        return if (p in SOURCE_NAMES) p else null
    }

    /** 显式更新源是否优先 Gitee（仅用于旧的布尔判断；四源完整排序见 [sourceOrder]）。 */
    fun preferGiteeFor(ctx: Context, updateSource: String?): Boolean {
        return when (forcedSource(updateSource)) {
            "gitee" -> true
            "github", "cnb", "atomgit" -> false
            else -> preferGitee(ctx)
        }
    }

    /**
     * 四源优先级：
     * - auto：国内 Gitee→CNB→AtomGit→GitHub；海外 GitHub→Gitee→CNB→AtomGit；
     * - 强制某个源：该源排第一，其余按 Gitee→CNB→AtomGit→GitHub 补位。
     */
    fun sourceOrder(ctx: Context, updateSource: String?): List<String> {
        val forced = forcedSource(updateSource)
        if (forced != null) return listOf(forced) + SOURCE_NAMES.filter { it != forced }
        return if (preferGitee(ctx)) SOURCE_NAMES
        else listOf("github", "gitee", "cnb", "atomgit")
    }

    /** 候选下载地址按 [sourceOrder] 排序，空地址自动跳过。 */
    fun order(
        ctx: Context,
        updateSource: String?,
        giteeUrl: String,
        cnbUrl: String,
        atomgitUrl: String,
        githubUrl: String
    ): List<String> {
        val urls = mapOf(
            "gitee" to giteeUrl, "cnb" to cnbUrl,
            "atomgit" to atomgitUrl, "github" to githubUrl
        )
        return sourceOrder(ctx, updateSource).mapNotNull { urls[it]?.takeIf { u -> u.isNotBlank() } }
    }

    /**
     * 缓存过期时联网查一次 IP 归属（只查国家/地区，不保存 IP），失败也记时间避免反复超时；
     * 必须由后台线程调用。查询完成后通知界面刷新偏好。
     */
    fun refreshIpIfStale(ctx: Context) {
        val app = ctx.applicationContext
        val p = prefs(app)
        val at = p.getLong(KEY_AT, 0L)
        if (at > 0 && System.currentTimeMillis() - at <= TTL_MS) return
        if (refreshing) return
        synchronized(this) {
            if (refreshing) return
            refreshing = true
        }
        try {
            val st = fetchIpState()
            p.edit().putString(KEY_STATE, st ?: "").putLong(KEY_AT, System.currentTimeMillis()).apply()
            if (st != null) AppPrefs.onGeoUpdated(app)
        } catch (_: Throwable) {
            // 失败不写缓存，下次仍可重试；本次继续按本地维度判定
        } finally {
            refreshing = false
        }
    }

    private fun fetchIpState(): String? {
        fetchText(URL_IPIP, 1800)?.let { parseIpip(it) }?.let { return it }
        fetchText(URL_PCONLINE, 1500)?.let { parsePconline(it) }?.let { return it }
        return null
    }

    private fun fetchText(url: String, timeoutMs: Int): String? {
        var conn: HttpURLConnection? = null
        return try {
            conn = (URL(url).openConnection() as HttpURLConnection).apply {
                requestMethod = "GET"
                connectTimeout = timeoutMs
                readTimeout = timeoutMs
                instanceFollowRedirects = true
                setRequestProperty("User-Agent", "PDFPrivacyMasker/geo")
                setRequestProperty("Accept", "*/*")
            }
            if (conn.responseCode !in 200..299) return null
            conn.inputStream.use { input ->
                val out = ByteArrayOutputStream()
                val buf = ByteArray(4096)
                var total = 0
                while (total < 16384) {
                    val n = input.read(buf)
                    if (n <= 0) break
                    out.write(buf, 0, n)
                    total += n
                }
                String(out.toByteArray(), Charsets.UTF_8)
            }
        } catch (e: Throwable) {
            null
        } finally {
            try {
                conn?.disconnect()
            } catch (_: Throwable) {
            }
        }
    }

    internal fun parseIpip(text: String?): String? {
        if (text.isNullOrBlank() || !text.contains("来自于")) return null
        val loc = text.substringAfter("来自于").trimStart('：', ':', ' ', '\t', '\r', '\n').trim()
        if (loc.isEmpty()) return null
        if (loc.contains("中国") || loc.contains("香港") || loc.contains("澳门") || loc.contains("台湾")) {
            return "domestic"
        }
        if (loc.contains("局域网") || loc.contains("保留") || loc.contains("未知") || loc.contains("内网")) {
            return null
        }
        return "foreign"
    }

    internal fun parsePconline(text: String?): String? {
        if (text.isNullOrBlank()) return null
        val i = text.indexOf('{')
        if (i < 0) return null
        return try {
            val obj = org.json.JSONObject(text.substring(i))
            val loc = listOf("pro", "city", "addr")
                .joinToString(" ") { obj.optString(it, "") }.trim()
            if (loc.isEmpty()) return null
            if (DOMESTIC_MARKERS.any { loc.contains(it) }) "domestic" else "foreign"
        } catch (e: Throwable) {
            null
        }
    }
}
