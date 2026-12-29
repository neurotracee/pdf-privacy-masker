package com.neurotracee.pdfmask

import android.content.Context
import android.content.SharedPreferences
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue

import com.neurotracee.pdfmask.core.Mosaic
import com.neurotracee.pdfmask.core.ReplaceBook

/**
 * 全局偏好：语言、主题模式、保存位置、更新检查方式与更新源。
 * 用 Compose 的 MutableState 承载，改动后界面立即重组，不需要重启。
 */
object AppPrefs {

    private const val FILE = "pdfmask"

    /** 语言：zh / en */
    var lang by mutableStateOf("zh")
        private set

    /** 主题：system / light / dark */
    var themeMode by mutableStateOf("system")
        private set

    /** 默认保存目录（SAF 树 Uri，带持久授权）；null 表示还没设置 */
    var saveTreeUri by mutableStateOf<String?>(null)
        private set

    /** 下次默认使用这个路径 */
    var rememberDir by mutableStateOf(true)
        private set

    /** 不再询问，直接存到默认目录 */
    var noAsk by mutableStateOf(false)
        private set

    /** 是否已经问过保存位置（首次两问只问一次） */
    var askedSaveOnce by mutableStateOf(false)
        private set

    /** 启动时自动检查更新；关掉就是纯手动 */
    var autoCheck by mutableStateOf(true)
        private set

    /** 更新源：auto（跟随环境）/ gitee / github */
    var updateSource by mutableStateOf("auto")
        private set

    /**
     * 同一份文档再次导入时，是否保留上次的编辑与橡皮擦。
     *
     * 默认**关**：处理完导出后再导入同一份文件，应该从「刚识别完」的干净状态开始。
     * 以前是隐式保留（且连换了文件都会套用旧的擦除框），用户会以为是 bug。
     */
    var keepLastEdit by mutableStateOf(false)
        private set

    /**
     * 姓名打码范围：false = 只遮名字、保留姓氏（默认）；true = 连姓氏一起遮。
     *
     * 这是**长期偏好**：改了之后新导入的文件都按它来。当前这份文件随时可以在
     * 工作区上方勾/取消，勾选状态同时写进这里，下次打开不用再点。
     */
    var maskSurname by mutableStateOf(false)
        private set

    /** 打码效果：pixel（默认）/ blur / smear / dots，与桌面端 maskStyle 同一套取值 */
    var maskStyle by mutableStateOf(Mosaic.STYLE_PIXEL)
        private set

    /**
     * 更新弹窗里「开发者身份未验证」的侧载说明是否不再提醒。
     * 默认 false（每次更新都正常显示）；用户点「不再提醒」后为 true 并持久化；
     * 设置里可随时重新打开（改成 false）。
     */
    var hideInstallHint by mutableStateOf(false)
        private set

    /** 新手手势教程是否已看完或跳过：只记一次布尔值，不绑版本号，应用升级后绝不重复自动弹出 */
    var tutorialDone by mutableStateOf(false)
        private set

    /**
     * 「这台机器默认该走 Gitee 吗」——启动时算一次就固定，之后不再变。
     *
     * 为什么要在启动时算一次：之前每次调用都现读 [java.util.Locale.getDefault()]，
     * 而这个值在进程刚起来、系统配置还没应用时可能是 en，界面渲染完之后才变成 zh，
     * 于是同一个「自动」在启动瞬间判成 GitHub、过一会儿又变回 Gitee（用户就看到了
     * 更新窗口从 GitHub 拉、关掉窗口又显示 Gitee）。现在改成一次性算好，全程一致。
     *
     * 判断依据是系统语言、地区、时区与 IP 归属的多维综合评分（见 DownloadSource），
     * 不看界面语言——用户可能只是把界面切成英文，那不代表他在海外。
     * 默认国内优先（Gitee）；只有多维信号一致指向海外才改用 GitHub。
     */
    var envPrefersGitee by mutableStateOf(true)
        private set

    /**
     * 全局「不打码关键词」：命中的内容在任何文档里都不打码。
     *
     * 范围由用户选：本文档 / 仅当页 / 全局。选「全局」才写进这里，
     * 另外两种只存在当前文档的编辑状态里，导出后即失效。
     */
    var whiteGlobal by mutableStateOf<List<String>>(emptyList())
        private set

    /**
     * 统一替换模式：off（全部打码）/ neutral（甲某、某公司）/ placeholder（〔人01〕）。
     * 与桌面端 settings.replacePreset 同一套取值，规则改动必须两端同改。
     */
    var replacePreset by mutableStateOf(ReplaceBook.MODE_OFF)
        private set

    /** 全局自定义替换映射（原文 → 替换值），优先于预设 */
    var replaceMap by mutableStateOf<Map<String, String>>(emptyMap())
        private set

    /**
     * 设为「先问我」的类别：识别后默认不勾选，等用户确认。
     * 与桌面同一套语义，顺序展示时年龄、性别排最前（由界面负责）。
     */
    var askTypes by mutableStateOf<List<String>>(emptyList())
        private set

    /** 记住的询问结果：类别 -> "all"（总是打码）/ "skip"（总不打码） */
    var askChoices by mutableStateOf<Map<String, String>>(emptyMap())
        private set

    private var sp: SharedPreferences? = null

    /** 应用级 Context：下载源判定（IP 归属缓存）使用 */
    internal var appCtx: Context? = null
        private set

    fun init(ctx: Context) {
        if (sp != null) return
        val p = ctx.applicationContext.getSharedPreferences(FILE, Context.MODE_PRIVATE)
        sp = p
        appCtx = ctx.applicationContext
        envPrefersGitee = DownloadSource.preferGitee(ctx)
        lang = if (p.getString("lang", "zh") == "en") "en" else "zh"
        themeMode = when (p.getString("themeMode", "system")) {
            "light", "dark" -> p.getString("themeMode", "system")!!
            else -> "system"
        }
        saveTreeUri = p.getString("saveTreeUri", null)
        rememberDir = p.getBoolean("rememberDir", true)
        noAsk = p.getBoolean("noAsk", false)
        askedSaveOnce = p.getBoolean("askedSaveOnce", false)
        // FD 版由 F-Droid 托管更新：即使旧偏好里存了 autoCheck=true 也强制关闭，绝不联网查外部更新。
        autoCheck = !BuildConfig.IS_FDROID && p.getBoolean("autoCheck", true)
        keepLastEdit = p.getBoolean("keepLastEdit", false)
        maskSurname = p.getBoolean("maskSurname", false)
        maskStyle = Mosaic.normalizeStyle(p.getString("maskStyle", Mosaic.STYLE_PIXEL))
        hideInstallHint = p.getBoolean("hideInstallHint", false)
        tutorialDone = p.getBoolean("tutorialDone", false)
        updateSource = p.getString("updateSource", "auto").let {
            if (it == "gitee" || it == "cnb" || it == "atomgit" || it == "github") it else "auto"
        }
            ?.takeIf { it == "gitee" || it == "github" || it == "auto" } ?: "auto"
        seenCrashSession = p.getString("seenCrashSession", "") ?: ""
        whiteGlobal = (p.getString("whiteGlobal", "") ?: "")
            .split("\n").map { it.trim() }.filter { it.isNotEmpty() }.take(200)
        replacePreset = (p.getString("replacePreset", ReplaceBook.MODE_OFF) ?: ReplaceBook.MODE_OFF)
            .takeIf { it in ReplaceBook.MODES } ?: ReplaceBook.MODE_OFF
        replaceMap = (p.getString("replaceMap", "") ?: "")
            .split("\n").mapNotNull { line ->
                val i = line.indexOf('=')
                if (i <= 0) null
                else line.substring(0, i).trim() to line.substring(i + 1).trim()
            }.filter { it.first.isNotEmpty() && it.second.isNotEmpty() }.toMap()
        // 企业名称默认「先问一次」（建议打码）；其余类型默认直接打码
        askTypes = (p.getString("askTypes", "company") ?: "company")
            .split(",").map { it.trim() }.filter { it.isNotEmpty() }.take(64)
        askChoices = (p.getString("askChoices", "") ?: "")
            .split(",").mapNotNull { pair ->
                val i = pair.indexOf('=')
                if (i <= 0) null else pair.substring(0, i).trim() to pair.substring(i + 1).trim()
            }.filter { it.first.isNotEmpty() && (it.second == "all" || it.second == "skip") }
            .toMap()
        // 冷启动就把账本对齐到已保存的模式与自定义映射：
        // 以前只在本进程点过按钮才同步，重启后全局替换映射/模式在账本里是空的。
        ReplaceBook.shared.setCustom(replaceMap)
        ReplaceBook.shared.setMode(replacePreset)
    }

    fun updateLang(v: String) {
        lang = if (v == "en") "en" else "zh"
        sp?.edit()?.putString("lang", lang)?.apply()
    }

    fun updateTheme(v: String) {
        themeMode = if (v == "light" || v == "dark") v else "system"
        sp?.edit()?.putString("themeMode", themeMode)?.apply()
    }

    fun updateSaveDir(v: String?) {
        saveTreeUri = v
        sp?.edit()?.putString("saveTreeUri", v)?.apply()
    }

    fun updateRememberDir(v: Boolean) {
        rememberDir = v
        sp?.edit()?.putBoolean("rememberDir", v)?.apply()
    }

    fun updateNoAsk(v: Boolean) {
        noAsk = v
        sp?.edit()?.putBoolean("noAsk", v)?.apply()
    }

    fun updateAutoCheck(v: Boolean) {
        autoCheck = v
        sp?.edit()?.putBoolean("autoCheck", v)?.apply()
    }

    fun updateAskTypes(list: List<String>) {
        askTypes = list.map { it.trim() }.filter { it.isNotEmpty() }.distinct()
        sp?.edit()?.putString("askTypes", askTypes.joinToString(","))?.apply()
    }

    fun updateAskChoices(map: Map<String, String>) {
        askChoices = map.filterValues { it == "all" || it == "skip" }
        sp?.edit()?.putString("askChoices",
            askChoices.entries.joinToString(",") { it.key + "=" + it.value })?.apply()
    }

    fun updateWhiteGlobal(list: List<String>) {
        whiteGlobal = list.map { it.trim() }.filter { it.isNotEmpty() }.distinct().take(200)
        sp?.edit()?.putString("whiteGlobal", whiteGlobal.joinToString("\n"))?.apply()
    }

    fun updateReplacePreset(m: String) {
        replacePreset = if (m in ReplaceBook.MODES) m else ReplaceBook.MODE_OFF
        sp?.edit()?.putString("replacePreset", replacePreset)?.apply()
    }

    fun updateReplaceMap(map: Map<String, String>) {
        replaceMap = map.filterKeys { it.isNotBlank() }.filterValues { it.isNotBlank() }
        sp?.edit()?.putString("replaceMap",
            replaceMap.entries.joinToString("\n") { it.key + "=" + it.value })?.apply()
    }

    fun updateKeepLastEdit(v: Boolean) {
        keepLastEdit = v
        sp?.edit()?.putBoolean("keepLastEdit", v)?.apply()
    }

    fun updateMaskSurname(v: Boolean) {
        maskSurname = v
        sp?.edit()?.putBoolean("maskSurname", v)?.apply()
    }

    fun updateMaskStyle(v: String) {
        maskStyle = Mosaic.normalizeStyle(v)
        sp?.edit()?.putString("maskStyle", maskStyle)?.apply()
    }

    fun updateHideInstallHint(v: Boolean) {
        hideInstallHint = v
        sp?.edit()?.putBoolean("hideInstallHint", v)?.apply()
    }

    fun updateTutorialDone(v: Boolean) {
        tutorialDone = v
        sp?.edit()?.putBoolean("tutorialDone", v)?.apply()
    }

    /** 更新源：auto（默认，按环境规则）或强制指定 gitee / cnb / atomgit / github */
    fun updateUpdateSource(v: String) {
        updateSource = if (v == "gitee" || v == "cnb" || v == "atomgit" || v == "github") v else "auto"
        sp?.edit()?.putString("updateSource", updateSource)?.apply()
    }

    /** 实际会走的第一个源：强制源直接用它；auto 时问环境，问不出来按 Gitee 兜底 */
    val resolvedUpdateSource: String
        get() = when (updateSource) {
            "gitee", "cnb", "atomgit", "github" -> updateSource
            else -> if (Updater.preferGitee()) "gitee" else "github"
        }

    fun markAsked() {
        askedSaveOnce = true
        sp?.edit()?.putBoolean("askedSaveOnce", true)?.apply()
    }

    /**
     * 已经提示过的崩溃会话 id。
     *
     * 同一个崩溃只提醒一次：用户点了「看日志」或「以后再说」都算看到过了，
     * 之后从后台切回来、转屏重建界面，都不该再弹一遍。
     */
    var seenCrashSession: String = ""
        private set

    fun markCrashSeen(session: String) {
        if (session.isEmpty()) return
        seenCrashSession = session
        // 用 commit 而不是 apply：这个标记就是为了「别再弹」，写丢了就白记一笔
        sp?.edit()?.putString("seenCrashSession", session)?.commit()
    }

    /** 是否该弹「保存位置」对话框 */
    fun shouldAskSave(): Boolean = !noAsk || saveTreeUri == null

    val isEn: Boolean get() = lang == "en"

    /** IP 归属缓存更新后刷新偏好（Compose 状态切回主线程更新） */
    internal fun onGeoUpdated(ctx: Context) {
        val v = DownloadSource.preferGitee(ctx)
        if (envPrefersGitee == v) return
        try {
            android.os.Handler(android.os.Looper.getMainLooper()).post { envPrefersGitee = v }
        } catch (e: Exception) {
            envPrefersGitee = v
        }
    }
}

/** 非 Composable 环境（ViewModel / 工具函数）里取当前语言文案 */
fun tr(zh: String, en: String): String = if (AppPrefs.isEn) en else zh
