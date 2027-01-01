package com.neurotracee.pdfmask

import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

/**
 * 检查更新：Gitee / CNB / AtomGit / GitHub 四通道。
 *
 * 只向发布页读一次公开的发布列表，不发送任何本地内容。
 * 用系统自带的 HttpURLConnection + org.json，不额外引依赖（走系统默认的
 * TLS 校验，任何版本都不放宽证书）。
 *
 * 通道顺序由设置里的「更新源」决定：默认为 auto（按系统语言/地区/时区/IP 四维
 * 综合评分：国内 Gitee→CNB→AtomGit→GitHub，海外 GitHub→Gitee→CNB→AtomGit）；
 * 用户也可强制指定 gitee / cnb / atomgit / github，该源排第一，其余源按
 * Gitee→CNB→AtomGit→GitHub 补位。连不上会自动换下一个再试，全部拿不到才报错。
 *
 * 版本号优先从安装包文件名里取（PDFPrivacyMasker-1.4.0-arm64.apk），
 * 文件名没带版本号时退回 release 的 tag（v1.4.0）。
 *
 * 更新级别由发布正文决定，只有两档，都只是「建议」，用户永远能关掉：
 * - 正文里写「更新级别：强烈建议」→ 强烈建议更新（提醒更醒目，关掉前多说一句挽留）；
 * - 没写 / 写成「更新级别：建议」→ 普通建议更新。
 * 没有任何「不更新就不给用」的路径。
 */
object Updater {

    const val GITHUB_REPO = "neurotracee/pdf-privacy-masker"
    const val GITEE_REPO = "bio234/pdf-privacy-masker"

    /** 网络不通时唯一还能用的地址：发布页 */
    const val RELEASES_PAGE = "https://github.com/$GITHUB_REPO/releases/latest"
    const val GITEE_PAGE = "https://gitee.com/$GITEE_REPO/releases/latest"

    // 国内补充镜像（v1.4.12.18 起）：更新检查读各自仓库里的 update-manifest.json，
    // 附件直接从各自 Release 下载。清单地址与下载地址均匿名可读，不放任何令牌。
    const val CNB_REPO = "neurotracee/pdf-privacy-masker"
    const val ATOMGIT_REPO = "neurotracee/pdf-privacy-masker"
    const val CNB_PAGE = "https://cnb.cool/$CNB_REPO/-/releases"
    const val ATOMGIT_PAGE = "https://atomgit.com/$ATOMGIT_REPO/releases"
    const val CNB_MANIFEST_URL = "https://cnb.cool/$CNB_REPO/-/git/raw/main/update-manifest.json"
    // AtomGit 的 raw 预览有白名单限制，改从固定 tag「update-manifest」的 Release 附件读取清单
    const val ATOMGIT_MANIFEST_TAG = "update-manifest"
    const val ATOMGIT_MANIFEST_URL =
        "https://atomgit.com/$ATOMGIT_REPO/releases/download/$ATOMGIT_MANIFEST_TAG/update-manifest.json"
    private const val CNB_DL = "https://cnb.cool/$CNB_REPO/-/releases/download/%s/%s"
    private const val ATOMGIT_DL = "https://atomgit.com/$ATOMGIT_REPO/releases/download/%s/%s"
    private const val GITEE_DL = "https://gitee.com/$GITEE_REPO/releases/download/%s/%s"
    private const val GITHUB_DL = "https://github.com/$GITHUB_REPO/releases/download/%s/%s"

    /** 本平台安装包的后缀 */
    private const val ASSET_SUFFIX = ".apk"

    /**
     * 允许的下载域名：GitHub 的发布资产走 objects./release-assets. 两个 CDN，
     * Gitee 的附件走 gitee.com 自身。白名单外的一律只给发布页。
     */
    val ALLOWED_HOSTS = listOf(
        "github.com",
        "objects.githubusercontent.com",
        "release-assets.githubusercontent.com",
        "codeload.github.com",
        "gitee.com",
        // Gitee 的附件会 302 到自己的 CDN，不放行的话国内下载反而会被自己的白名单挡住
        "giteeusercontent.com",
        // CNB 与 AtomGit 公开镜像（附件 302 到各自 CDN；清单走各自 raw 域名）
        "cnb.cool",
        "atomgit.com",
        "raw.atomgit.com"
    )

    /** 一个更新通道。assetTpl：清单镜像的附件地址模板（`%s/%s` = tag/文件名），API 通道留空 */
    data class Channel(
        val name: String,
        val label: String,
        val api: String,
        val page: String,
        val assetTpl: String = ""
    )

    private const val TRIES_PREFERRED = 3       // 首选通道最多试几轮
    private const val TRIES_FALLBACK = 2        // 备用通道：够了，别让用户干等
    private const val RETRY_PAUSE_MS = 600L     // 轮与轮之间歇多久（乘上轮次）

    /**
     * 翻页参数：一次只取一页会漏掉最新版。
     *
     * Gitee 的 releases 列表是**旧→新**排的，接口写死 per_page=20，发满 20 个版本
     * 以后第一页只能看到最老的那 20 个——用户看到的「最新版」会停在几个月前，
     * 点「检查更新」永远说已是最新（2026-11 实际踩到：26 个版本只查到 1.4.8.0）。
     * 现在第一页取满就继续翻，最多 5 页（100 个版本）。
     */
    private const val API_PER_PAGE = 20
    private const val API_MAX_PAGES = 5

    val GITHUB = Channel(
        "github", "GitHub",
        "https://api.github.com/repos/$GITHUB_REPO/releases?per_page=20", RELEASES_PAGE
    )
    val GITEE = Channel(
        "gitee", "Gitee",
        "https://gitee.com/api/v5/repos/$GITEE_REPO/releases?per_page=20", GITEE_PAGE
    )
    val CNB = Channel(
        "cnb", "CNB", CNB_MANIFEST_URL, CNB_PAGE, CNB_DL
    )
    val ATOMGIT = Channel(
        "atomgit", "AtomGit", ATOMGIT_MANIFEST_URL, ATOMGIT_PAGE, ATOMGIT_DL
    )

    data class Result(
        val ok: Boolean,
        val current: String,
        val latest: String = "",
        val hasUpdate: Boolean = false,
        val url: String = RELEASES_PAGE,
        val detail: String = "",
        /** 强烈建议：发布正文里标了「更新级别：强烈建议」。仍然可以关掉，只是关的时候多劝一句 */
        val strong: Boolean = false,
        /** 这次结果来自哪个通道：Gitee / CNB / AtomGit / GitHub */
        val channel: String = "",
        /** 发布正文拆出来的弹窗文案：一行摘要 + 按平台归类的详细条目 */
        val digest: ReleaseDigest.Digest? = null,
        /** 这个通道的发布页：详细说明都在那儿 */
        val page: String = RELEASES_PAGE,
        /**
         * 本来该走的是哪个通道，但它连不上、于是换了一个。
         * 空串表示没有发生切换；界面上据实说明一句，用户就不会以为「明明选了 Gitee 怎么用了 GitHub」。
         */
        val fallbackFrom: String = "",

        /**
         * 换通道的原因：""=没换，"limited"=只是接口限流（下载仍然优先走 Gitee）。
         * 限流不是「连不上」，界面上要分开说，否则用户会以为 Gitee 挂了。
         */
        val fallbackWhy: String = "",

        /** 本次版本在仓库里的 tag（例如 v1.4.9.0）与安装包文件名，用来拼备用下载地址 */
        val tag: String = "",
        val asset: String = "",

        /**
         * 候选下载地址，按优先级排好：Gitee 的固定下载地址在前，通道给的原地址在后。
         * 国内 GitHub 的资产 CDN 基本下不动，所以哪怕更新信息是从 GitHub 查到的，
         * 也先试着从 Gitee 拿同名附件（最新两版 Gitee 都留着）。
         */
        val urls: List<String> = emptyList(),

        /**
         * 比当前版本新的每一个版本（升序，旧 → 新），用来在更新弹窗里逐页翻看说明。
         *
         * 只收「本平台确实有安装包」的版本，页数 = 用户落后的版本数。
         * **只用于展示**：下载与安装永远用 [url]（= 最大版本），翻到哪一页都不变。
         */
        val pending: List<PendingNote> = emptyList()
    )

    /** 更新弹窗里的一页：某一版的说明。下载目标不由它决定。 */
    data class PendingNote(
        val ver: String,
        val digest: ReleaseDigest.Digest?,
        val strong: Boolean,
        val page: String
    )

    /** 解析阶段的临时记录 */
    private data class NoteEntry(
        val v: IntArray,
        val url: String,
        val strong: Boolean,
        val body: String,
        val page: String
    )

    /** 下载地址是否可信：必须 https，域名在白名单内（含其子域） */
    fun allowedDownload(url: String?): Boolean {
        if (url.isNullOrBlank()) return false
        val host = try {
            URL(url).host?.lowercase() ?: return false
        } catch (e: Exception) {
            return false
        }
        if (!url.startsWith("https://", ignoreCase = true)) return false
        return ALLOWED_HOSTS.any { host == it || host.endsWith(".$it") }
    }

    /**
     * 默认源是不是 Gitee：使用 [DownloadSource] 的综合评分
     * （语言 / 地区 / 时区 / IP 归属四维加权，默认国内优先），**不看界面语言**。
     * 有应用上下文时实时按缓存判定；单元测试/无上下文时退回启动时算好的偏好。
     */
    fun preferGitee(): Boolean {
        val ctx = AppPrefs.appCtx
        if (ctx != null) {
            try {
                return DownloadSource.preferGitee(ctx)
            } catch (_: Throwable) {
            }
        }
        return AppPrefs.envPrefersGitee
    }

    /** 设置里的更新源解析成「是否优先 Gitee」（仅旧布尔判断；强制 cnb/atomgit 走 [orderFor]） */
    fun resolve(source: String? = "auto"): Boolean = when (DownloadSource.forcedSource(source)) {
        "gitee" -> true
        "github" -> false
        else -> preferGitee()
    }

    fun order(preferGitee: Boolean = preferGitee()): List<Channel> =
        if (preferGitee) listOf(GITEE, CNB, ATOMGIT, GITHUB)
        else listOf(GITHUB, GITEE, CNB, ATOMGIT)

    private val ALL_CHANNELS = listOf(GITEE, CNB, ATOMGIT, GITHUB)

    /** 按设置解析通道顺序：auto 用四维规则；强制源排第一，其余按 Gitee→CNB→AtomGit→GitHub 补位。 */
    fun orderFor(source: String = "auto"): List<Channel> {
        val forced = DownloadSource.forcedSource(source) ?: return order(preferGitee())
        val first = ALL_CHANNELS.first { it.name == forced }
        return listOf(first) + ALL_CHANNELS.filter { it.name != forced }
    }

    fun check(current: String, source: String = "auto"): Result {
        // 调用方都在后台线程；缓存过期时补一次 IP 归属查询（只查国家/地区）
        AppPrefs.appCtx?.let {
            try {
                DownloadSource.refreshIpIfStale(it)
            } catch (_: Throwable) {
            }
        }
        val errors = ArrayList<String>()
        var noAsset: Channel? = null
        val preferG = resolve(source)
        val channels = orderFor(source)
        val wanted = channels.first()
        var lastWhy = ""

        for (ch in channels) {
            // 首选通道多给几轮机会；备用通道少一点，别让用户干等
            val tries = if (ch.label == wanted.label) TRIES_PREFERRED else TRIES_FALLBACK
            val text = try {
                fetchReleases(ch, tries)
            } catch (e: RateLimited) {
                // 限流 ≠ 连不上：不重试（越试锁得越久），如实记一笔再换通道
                errors.add(
                    ch.label + ": " + tr(
                        "接口限流（HTTP " + e.code + "），本次查询没拿到",
                        "rate limited (HTTP " + e.code + ")"
                    )
                )
                lastWhy = "limited"
                continue
            } catch (e: Exception) {
                errors.add(
                    ch.label + ": " + (e.message ?: e.javaClass.simpleName)
                )
                continue
            }
            val got = try {
                parse(text, current, ch.page)
            } catch (e: Exception) {
                errors.add(ch.label + ": JSON " + (e.message ?: "parse error"))
                continue
            }
            if (got == null) {
                errors.add(ch.label + ": " + tr("没有适用于安卓的安装包", "no Android build"))
                noAsset = ch
                continue
            }
            return got.copy(
                channel = ch.label,
                // 首选通道没成功才可能走到这里，如实记下来给界面用
                fallbackFrom = if (ch.label == wanted.label) "" else wanted.label,
                fallbackWhy = if (ch.label == wanted.label) "" else lastWhy,
                urls = downloadUrls(got.url, got.tag, got.asset, preferG, source)
            )
        }

        val detail = errors.joinToString(" | ")
        if (noAsset != null) {
            return Result(
                ok = false,
                current = current,
                url = noAsset.page,
                detail = detail
            )
        }
        return Result(
            ok = false,
            current = current,
            detail = tr("连不上任何下载源（Gitee / CNB / AtomGit / GitHub），可能是网络、代理或安全软件拦住了。",
                "Cannot reach any download source (Gitee / CNB / AtomGit / GitHub) — network, proxy or security software may be blocking it.") +
                (if (detail.isBlank()) "" else "\n$detail")
        )
    }

    /**
     * 解析一段 releases JSON。返回 null 表示「没有本平台的安装包」。
     * pageFallback 是该通道的发布页，资产地址不在白名单时用它兜底。
     */
    fun parse(text: String, current: String, pageFallback: String): Result? {
        val cur = ver(current) ?: intArrayOf(0, 0, 0, 0)
        val arr = JSONArray(text)
        var bestVer: IntArray? = null
        var bestUrl = ""
        var bestStrong = false
        var bestBody = ""
        var bestTag = ""
        var bestAsset = ""
        var tagVer: IntArray? = null
        var tagUrl = ""
        var tagStrong = false
        var tagBody = ""
        // 本平台每个可下载版本各记一条，最后按版本升序给弹窗翻页用
        val notes = ArrayList<NoteEntry>()

        for (i in 0 until arr.length()) {
            val rel = arr.optJSONObject(i) ?: continue
            if (rel.optBoolean("draft")) continue
            // 预发布（如手写增强模型包附件 Release）不是应用版本，不提示更新
            if (rel.optBoolean("prerelease")) continue
            val page = rel.optString("html_url").ifBlank { pageFallback }
                .let { if (allowedDownload(it)) it else pageFallback }
            val body = rel.optString("body")
            val strong = isStrongUpdate(body)

            val assets = rel.optJSONArray("assets")
            val names = ArrayList<String>()
            if (assets != null) {
                for (j in 0 until assets.length()) {
                    names.add((assets.optJSONObject(j)?.optString("name") ?: "").lowercase())
                }
            }
            // 这一版只给另一个平台发了包（例如只发 Windows 的 exe）时，安卓没有更新。
            // 此时不能拿 tag 版本兜底，否则会提示一条下载不到 apk 的假更新。
            val mineCount = names.count { it.endsWith(ASSET_SUFFIX) }
            val anyPkg = names.count { it.endsWith(".exe") || it.endsWith(".apk") }
            val otherOnly = anyPkg > 0 && mineCount == 0

            if (!otherOnly) {
                ver(rel.optString("tag_name"))?.let { v ->
                    val old = tagVer
                    if (old == null || cmp(v, old) > 0) {
                        tagVer = v
                        tagUrl = page
                        tagStrong = strong
                        tagBody = body
                    }
                }
            }

            if (assets == null) continue
            for (j in 0 until assets.length()) {
                val a = assets.optJSONObject(j) ?: continue
                val name = a.optString("name")
                if (!name.lowercase().endsWith(ASSET_SUFFIX)) continue
                val v = ver(name) ?: continue
                val raw = a.optString("browser_download_url")
                // 白名单外 → 只给发布页，绝不把用户送到陌生域名
                val url = if (allowedDownload(raw)) raw else page
                val old = bestVer
                if (old == null || cmp(v, old) > 0) {
                    bestVer = v
                    bestUrl = url
                    bestStrong = strong
                    bestBody = body
                    bestTag = rel.optString("tag_name")
                    bestAsset = name
                }
                if (notes.none { cmp(it.v, v) == 0 }) {
                    notes.add(NoteEntry(v, url, strong, body, page))
                }
            }
        }

        // 升序（旧 → 新），只留比当前新的：弹窗默认停在最后一页 = 最新版
        val pending = notes
            .sortedWith { a, b -> cmp(a.v, b.v) }
            .filter { cmp(it.v, cur) > 0 }
            .map { PendingNote(fmt(it.v), ReleaseDigest.of(it.body), it.strong, it.page) }

        bestVer?.let { v ->
            return Result(true, current, fmt(v), cmp(v, cur) > 0, bestUrl, strong = bestStrong,
                digest = ReleaseDigest.of(bestBody), page = pageFallback, pending = pending,
                tag = bestTag, asset = bestAsset)
        }
        tagVer?.let { v ->
            return Result(true, current, fmt(v), cmp(v, cur) > 0, tagUrl, strong = tagStrong,
                digest = ReleaseDigest.of(tagBody), page = pageFallback, pending = pending)
        }
        return null
    }

    /**
     * 发布正文里的更新级别标记。只认行首的两种写法：
     * - 单独一行「更新级别：强烈建议」（普通建议写「更新级别：建议」或干脆不写）
     * - 单独一行的旧注释 <!-- update:force -->（早期版本这么写，现在降级成「强烈建议」，不再锁人）
     * 刻意不认正文里出现的「强烈建议」几个字，避免正文举例时误判。
     */
    private val STRONG_RE = Regex(
        "^[ \\t]*(?:更新级别\\s*[：:]\\s*强烈建议|<!--\\s*update\\s*:\\s*force\\s*-->)",
        setOf(RegexOption.IGNORE_CASE, RegexOption.MULTILINE)
    )

    fun isStrongUpdate(body: String?): Boolean = !body.isNullOrBlank() && STRONG_RE.containsMatchIn(body)

    /** 取版本号的前四段（主.次.修订.小版本）；不足四段补 0，取不到返回 null */
    fun ver(text: String): IntArray? {
        val m = VER_RE.find(text) ?: return null
        return intArrayOf(
            m.groupValues[1].toIntOrNull() ?: 0,
            m.groupValues[2].toIntOrNull() ?: 0,
            m.groupValues[3].toIntOrNull() ?: 0,
            m.groupValues[4].toIntOrNull() ?: 0
        )
    }

    /** 四段版本号：主.次.修订.小版本。老的三段写法（1.4.6）在这里补 0，与 1.4.6.0 同版 */
    private val VER_RE = Regex("(\\d+)\\.(\\d+)(?:\\.(\\d+))?(?:\\.(\\d+))?")

    fun cmp(a: IntArray, b: IntArray): Int {
        for (i in 0 until 4) {
            val x = if (i < a.size) a[i] else 0
            val y = if (i < b.size) b[i] else 0
            if (x != y) return if (x > y) 1 else -1
        }
        return 0
    }

    fun fmt(v: IntArray): String = "${v[0]}.${v[1]}.${v[2]}.${v[3]}"

    private fun fetch(api: String): String {
        val conn = URL(api).openConnection() as HttpURLConnection
        conn.connectTimeout = 8000
        conn.readTimeout = 8000
        conn.requestMethod = "GET"
        conn.setRequestProperty("User-Agent", "PDFPrivacyMasker-Android")
        conn.setRequestProperty("Accept", "application/vnd.github+json")
        try {
            val code = conn.responseCode
            // 403 / 429 是接口限流，不是网络不通：再试只会让限流持续更久
            if (code == 403 || code == 429) throw RateLimited(code)
            if (code !in 200..299) throw RuntimeException("HTTP $code")
            return conn.inputStream.bufferedReader().use { it.readText() }
        } finally {
            conn.disconnect()
        }
    }

    /** 接口限流。单独一类，是为了让它「不重试」并且能被如实说明。 */
    class RateLimited(val code: Int) : Exception("HTTP $code")

    /**
     * 同一个通道多试几轮再换人。
     *
     * 早先一次就下结论：Gitee 一次 DNS 慢或 TLS 握手超时，就跳到 GitHub——而国内
     * GitHub 往往更连不上，等于帮了倒忙。现在首选通道 3 轮、备用 2 轮，每轮之间
     * 歇一下；限流则立刻放弃（重试只会让锁更久）。
     */
    private fun fetchWithRetry(ch: Channel, tries: Int): String {
        var last: Exception? = null
        for (i in 0 until tries.coerceAtLeast(1)) {
            try {
                return fetch(ch.api)
            } catch (e: RateLimited) {
                throw e
            } catch (e: Exception) {
                last = e
            }
            if (i + 1 < tries) {
                try {
                    Thread.sleep(RETRY_PAUSE_MS * (i + 1))
                } catch (ignored: InterruptedException) {
                    Thread.currentThread().interrupt()
                    break
                }
            }
        }
        throw last ?: RuntimeException("unreachable")
    }

    /** 带查询串的地址后面追加 `&page=N`（第 1 页就是原地址）。 */
    internal fun pageUrl(api: String, page: Int): String =
        if (page <= 1) api
        else api + (if (api.contains("?")) "&" else "?") + "page=" + page

    /** 把多页 releases 数组拼成一个；同一个 tag 只留一次，免得弹窗里重复列。 */
    internal fun mergePages(pages: List<String>): String {
        val all = JSONArray()
        val seen = HashSet<String>()
        for (text in pages) {
            val arr = try {
                JSONArray(text)
            } catch (e: Exception) {
                continue
            }
            for (i in 0 until arr.length()) {
                val obj = arr.optJSONObject(i) ?: continue
                val key = (obj.optString("tag_name") + "|" + obj.optString("html_url")).trim()
                if (key != "|" && !seen.add(key)) continue
                all.put(obj)
            }
        }
        return all.toString()
    }

    /**
     * 取一个通道的 releases（必要时翻页）。
     *
     * 第一页仍走 [fetchWithRetry]：它失败就等于这个通道失败，交回上层换人。
     * 第 2 页往后是**尽力而为**——翻不动就用已经拿到的数据，绝不能让「翻页失败」
     * 把本来查得好好的通道判成连不上（那会把用户送去 GitHub，国内往往更连不上）。
     */
    private fun fetchReleases(ch: Channel, tries: Int): String {
        val first = fetchWithRetry(ch, tries)
        if (ch.assetTpl.isNotBlank()) return enrichManifest(ch, first)
        val arr = try {
            JSONArray(first)
        } catch (e: Exception) {
            return first
        }
        if (arr.length() < API_PER_PAGE) return first
        val pages = arrayListOf(first)
        var page = 2
        while (page <= API_MAX_PAGES) {
            val more = try {
                fetch(pageUrl(ch.api, page))
            } catch (e: RateLimited) {
                break                      // 限流：别再要了，手上这些够用
            } catch (e: Exception) {
                break                      // 翻页失败不能把通道判死
            }
            val moreArr = try {
                JSONArray(more)
            } catch (e: Exception) {
                break
            }
            if (moreArr.length() == 0) break
            pages.add(more)
            if (moreArr.length() < API_PER_PAGE) break
            page++
        }
        return if (pages.size == 1) first else mergePages(pages)
    }

    /**
     * 清单镜像（CNB / AtomGit）的 releases 数组里只记附件文件名，
     * 这里按当前镜像模板补出 `browser_download_url`，再交给 [parse]。
     */
    private fun enrichManifest(ch: Channel, text: String): String {
        val arr = JSONArray(text)
        for (i in 0 until arr.length()) {
            val rel = arr.optJSONObject(i) ?: continue
            val tag = rel.optString("tag_name")
            val assets = rel.optJSONArray("assets") ?: continue
            for (j in 0 until assets.length()) {
                val a = assets.optJSONObject(j) ?: continue
                val name = a.optString("name")
                if (name.isBlank()) continue
                val url = String.format(ch.assetTpl, tag, name)
                a.put("browser_download_url", url)
            }
        }
        return arr.toString()
    }

    /**
     * 候选下载地址：四源按优先源排序（与更新通道顺序一致）。
     *
     * 国内环境（默认 auto）：Gitee → CNB → AtomGit → GitHub；
     * 海外环境（auto）或显式 GitHub：GitHub → Gitee → CNB → AtomGit；
     * 强制某个源（gitee/cnb/atomgit/github）：该源排第一，其余按 Gitee→CNB→AtomGit→GitHub 补位。
     * 通道原地址（primary）若是文件地址但不在模板里，追加在末尾作备用。
     * preferGitee 仅兼容旧的布尔调用；传入 source 时以强制源为准。
     */
    fun downloadUrls(
        primary: String,
        tag: String,
        asset: String,
        preferGitee: Boolean = true,
        source: String = "auto"
    ): List<String> {
        val named = tag.isNotBlank() && asset.isNotBlank()
        val gitee = if (named) String.format(GITEE_DL, tag, asset) else ""
        val cnb = if (named) String.format(CNB_DL, tag, asset) else ""
        val atomgit = if (named) String.format(ATOMGIT_DL, tag, asset) else ""
        val github = if (named) String.format(GITHUB_DL, tag, asset) else ""
        val byName = mapOf("gitee" to gitee, "cnb" to cnb, "atomgit" to atomgit, "github" to github)
        val forced = DownloadSource.forcedSource(source)
        val orderedNames = when {
            forced != null -> listOf(forced) + listOf("gitee", "cnb", "atomgit", "github").filter { it != forced }
            preferGitee -> listOf("gitee", "cnb", "atomgit", "github")
            else -> listOf("github", "gitee", "cnb", "atomgit")
        }
        val ordered = orderedNames.map { byName.getValue(it) }
        val out = ArrayList<String>()
        ordered.filter { it.isNotBlank() && allowedDownload(it) }.forEach { out.add(it) }
        // 只有本身就是「文件地址」时才排进候选；发布页不能当下载地址用
        if ((primary.contains("/download/") || primary.contains("/attach_files/")) &&
            allowedDownload(primary) && out.none { it == primary }) {
            out.add(primary)
        }
        return out.distinct()
    }
}

/** 给测试用的假数据入口：解析一段 JSON 文本，不发网络请求（按 GitHub 通道兜底） */
internal fun parseReleasesForTest(text: String, current: String): Updater.Result {
    return Updater.parse(text, current, Updater.RELEASES_PAGE)
        ?: Updater.Result(false, current, detail = "no apk")
}
