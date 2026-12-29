package com.neurotracee.pdfmask

import android.app.Application
import android.content.Context
import android.graphics.Bitmap
import android.graphics.Color
import android.graphics.pdf.PdfRenderer
import android.net.Uri
import android.os.ParcelFileDescriptor
import android.provider.DocumentsContract
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.neurotracee.pdfmask.core.Detector
import com.neurotracee.pdfmask.core.DraftStore
import com.neurotracee.pdfmask.core.EraserMark
import com.neurotracee.pdfmask.core.Finding
import com.neurotracee.pdfmask.core.JobCancelled
import com.neurotracee.pdfmask.core.JobControl
import com.neurotracee.pdfmask.core.ReplaceBook
import com.neurotracee.pdfmask.core.WhiteEntry
import com.neurotracee.pdfmask.core.whiteNorm
import com.neurotracee.pdfmask.core.Kind
import com.neurotracee.pdfmask.core.MaskSummary
import com.neurotracee.pdfmask.core.PageText
import com.neurotracee.pdfmask.core.PageExport
import com.neurotracee.pdfmask.core.PdfMasker
import com.neurotracee.pdfmask.core.OcrEngine
import com.neurotracee.pdfmask.core.HandwriteModel
import com.neurotracee.pdfmask.core.PdfTextExtractor
import com.neurotracee.pdfmask.core.Rect
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileOutputStream

enum class Stage { HOME, LOADING, READY, MASKING, DONE }

/** 当前跑的是哪一类长任务（决定底部面板的标题与按钮可用性） */
enum class JobKind { NONE, SCAN, MASK }

/**
 * 一次「按页导出」的计划：选页（已清洗、按用户点选顺序）、模式、目标文件名、文件数。
 * 由 [AppViewModel.prepareExport] 生成，界面据此决定走「保存单个文件」还是「选目录批量写」。
 */
data class ExportPlan(
    val pages: List<Int>,
    val mode: Int,
    val fileName: String,
    val fileCount: Int,
    /** 图片模式的格式：PageExport.FMT_PNG / FMT_JPG（PDF 模式忽略） */
    val imageFormat: Int = 0
)

/** 一次成功的打开：名字、缓存文件、页面文字、命中列表、文档身份 */
private data class Loaded(
    val name: String,
    val file: File,
    val pages: List<PageText>,
    val findings: List<Finding>,
    val key: String
)

class AppViewModel(app: Application) : AndroidViewModel(app) {

    var stage by mutableStateOf(Stage.HOME)
        private set
    var docName by mutableStateOf("")
        private set
    var docFile by mutableStateOf<File?>(null)
        private set
    var pages by mutableStateOf<List<PageText>>(emptyList())
        private set
    var findings by mutableStateOf<List<Finding>>(emptyList())
        private set
    var selected by mutableStateOf<Set<Int>>(emptySet())
        private set
    /** 待确认的命中 id：类别被设为「先问我」时，默认不勾选，等用户决定 */
    var pendingAsk by mutableStateOf<Set<Int>>(emptySet())
        private set

    /** 按设置重新算一遍「待确认」：这些 id 从选择里摘掉 */
    fun computePendingAsk() {
        val at = AppPrefs.askTypes
        if (at.isEmpty()) { pendingAsk = emptySet(); return }
        val pend = mutableSetOf<Int>()
        findings.forEach { f ->
            if (f.type == Kind.MANUAL || f.suspect) return@forEach
            if (whiteHit(f)) return@forEach
            if (!at.contains(f.type)) return@forEach
            if ((AppPrefs.askChoices[f.type] ?: "") == "all") return@forEach
            pend.add(f.id)
        }
        if (pend.isNotEmpty()) selected = selected - pend
        pendingAsk = pend
    }

    /**
     * 处理待确认项：mode = all（全部打码）/ page（仅本页）/ skip（先不打码）。
     * remember 只对 all / skip 有意义——「仅本页」是逐页决定，不写长期偏好。
     */
    fun askResolve(mode: String, remember: Boolean) {
        val ids = pendingAsk
        if (ids.isEmpty()) return
        val types = findings.filter { it.id in ids }.map { it.type }.distinct()
        if (remember && (mode == "all" || mode == "skip")) {
            AppPrefs.updateAskChoices(AppPrefs.askChoices + types.associateWith { mode })
        }
        pushEdit()
        when (mode) {
            "all" -> { selected = selected + ids; pendingAsk = emptySet() }
            "page" -> {
                val pg = current
                val here = ids.filter { id -> findings.any { it.id == id && it.page == pg } }
                selected = selected + here
                pendingAsk = ids - here.toSet()
            }
            else -> pendingAsk = emptySet()
        }
    }

    /** 本文档的「不打码关键词」条目（全局词在 AppPrefs.whiteGlobal 里） */
    var docWhite by mutableStateOf<List<WhiteEntry>>(emptyList())
        private set

    /** 命中白名单：文字里包含关键词就不打码（仅当页条目只对该页生效） */
    fun whiteHit(f: Finding): Boolean {
        val txt = whiteNorm(f.text)
        if (txt.isEmpty()) return false
        val all = docWhite + AppPrefs.whiteGlobal.map { WhiteEntry(it, 0) }
        return all.any { e ->
            val key = whiteNorm(e.k)
            key.isNotEmpty() && (e.page == 0 || e.page == f.page + 1) && txt.contains(key)
        }
    }

    /** 添加一条关键词：scope = doc / page / global */
    fun addWhite(k: String, scope: String, page: Int = 0) {
        val word = k.trim().take(64)
        if (word.isEmpty()) return
        if (scope == "global") {
            AppPrefs.updateWhiteGlobal(AppPrefs.whiteGlobal + word)
        } else {
            val pg = if (scope == "page") page else 0
            if (docWhite.none { whiteNorm(it.k) == whiteNorm(word) && it.page == pg }) {
                docWhite = docWhite + WhiteEntry(word, pg)
            }
        }
        reselectExcludingWhite()
    }

    fun removeWhite(k: String, scope: String, page: Int = 0) {
        val key = whiteNorm(k)
        if (scope == "global") {
            AppPrefs.updateWhiteGlobal(AppPrefs.whiteGlobal.filter { whiteNorm(it) != key })
        } else {
            docWhite = docWhite.filterNot { whiteNorm(it.k) == key && (page == 0 || it.page == page) }
        }
        reselectExcludingWhite()
    }

    fun clearWhite() {
        docWhite = emptyList()
        AppPrefs.updateWhiteGlobal(emptyList())
        reselectExcludingWhite()
    }

    /** 白名单变动后：把命中的条目从选择里摘掉，其余保持原样 */
    private fun reselectExcludingWhite() {
        selected = selected.filter { id ->
            findings.none { it.id == id && whiteHit(it) }
        }.toSet()
    }

    // -- 统一替换 / 占位符 ------------------------------------------------
    /** 本文档自定义映射（「仅本文档」范围） */
    var docReplaceMap by mutableStateOf<Map<String, String>>(emptyMap())
        private set
    /** 本轮替换范围：all / page / one（首次替换时问用户） */
    private var repScope: String = "all"
    private var repPage: Int = -1
    private var repOneId: Int = -1
    var replaceAsked by mutableStateOf(false)
        private set

    fun replaceMode(): String = AppPrefs.replacePreset

    /** 这条命中该显示成什么；null = 继续打码 */
    fun replaceValue(f: Finding): String? {
        if (replaceMode() == ReplaceBook.MODE_OFF) return null
        docReplaceMap[f.text]?.let { return it }
        // 全局自定义映射同样优先于预设，且不能等 ReplaceBook 缓存命中——
        // 同一原文先按预设分过号，后来加的自定义映射也要立刻生效。
        AppPrefs.replaceMap[f.text]?.let { return it }
        return ReplaceBook.shared.get(f.text, f.type, replaceMode())
    }

    /** 导出时传给 PdfMasker 的 {findingId: 替换值}，范围外的返回空 */
    private fun replaceMapFor(items: List<Finding>): Map<Int, String> {
        if (replaceMode() == ReplaceBook.MODE_OFF) return emptyMap()
        val out = LinkedHashMap<Int, String>()
        items.forEach { f ->
            if (repScope == "page" && f.page != repPage) return@forEach
            if (repScope == "one" && f.id != repOneId) return@forEach
            replaceValue(f)?.let { out[f.id] = it }
        }
        return out
    }

    fun setReplaceMode(mode: String) {
        AppPrefs.updateReplacePreset(mode)
        ReplaceBook.shared.setMode(mode)
        // 每次切换模式都是一次新的替换动作：上一次选的「仅本页 / 只这一个」
        // 不能残留，否则下一次替换会被旧范围悄悄截成只替换一处。
        repScope = "all"
        repPage = -1
        repOneId = -1
    }

    fun addReplace(k: String, v: String, global: Boolean) {
        val a = k.trim().take(64)
        val b = v.trim().take(64)
        if (a.isEmpty() || b.isEmpty()) return
        if (global) {
            AppPrefs.updateReplaceMap(AppPrefs.replaceMap + (a to b))
            ReplaceBook.shared.setCustom(AppPrefs.replaceMap)
        } else {
            docReplaceMap = docReplaceMap + (a to b)
        }
    }

    fun removeReplace(k: String) {
        docReplaceMap = docReplaceMap - k
        if (k in AppPrefs.replaceMap) {
            AppPrefs.updateReplaceMap(AppPrefs.replaceMap - k)
            ReplaceBook.shared.setCustom(AppPrefs.replaceMap)
        }
    }

    fun resolveReplaceScope(scope: String, page: Int, id: Int, remember: Boolean = true) {
        repScope = if (scope in listOf("all", "page", "one")) scope else "all"
        repPage = page
        repOneId = id
        // 只有用户勾了「记住本次选择」才不再问；没勾就下次继续问。
        if (remember) replaceAsked = true
    }

    /** 姓名是否连姓氏一起遮（true）/ 只遮名字（false，默认） */
    var nameFull by mutableStateOf(false)
        private set
    /** 本页级覆盖：{页码: 是否连姓氏一起遮}；未覆盖的页回落到本文档 nameFull */
    var nameFullPages by mutableStateOf<Map<Int, Boolean>>(emptyMap())
        private set
    /** 姓氏开关当前作用域：page / doc / global（界面可切换） */
    var surnameScope by mutableStateOf("doc")
        private set

    fun effectiveNameFull(page: Int = current): Boolean =
        nameFullPages[page] ?: nameFull

    fun cycleSurnameScope() {
        surnameScope = when (surnameScope) {
            "page" -> "doc"
            "doc" -> "global"
            else -> "page"
        }
    }
    var current by mutableStateOf(0)
        private set
    var progress by mutableStateOf(0f)
        private set
    var message by mutableStateOf<String?>(null)
        private set
    var summary by mutableStateOf<MaskSummary?>(null)
        private set
    var savedName by mutableStateOf("")
        private set
    /** 导出前「查看效果」：当前页真实渲染结果（与导出走同一条 MaskText/PdfMasker 路径） */
    var effectBmp by mutableStateOf<Bitmap?>(null)
        private set
    var effectLoading by mutableStateOf(false)
        private set

    fun clearEffectPreview() {
        effectBmp = null
        effectLoading = false
    }

    fun loadEffectPreview() {
        val f = docFile ?: return
        val page = current
        if (effectLoading) return
        effectLoading = true
        effectBmp = null
        val ctx = getApplication<Application>()
        val sel = selectedFindings()
        val reps = replaceMapFor(sel)
        val eras = erasers
        viewModelScope.launch {
            val bmp = withContext(Dispatchers.IO) {
                runCatching {
                    var out: Bitmap? = null
                    PdfMasker.exportImages(
                        ctx, f, listOf(page), sel,
                        erasers = eras, replaces = reps,
                        maskStyle = AppPrefs.maskStyle, job = null,
                        onPage = { _, _ -> }, onProgress = {}
                    ) { _, _, b ->
                        out = b.copy(Bitmap.Config.ARGB_8888, false)
                    }
                    out
                }.getOrNull()
            }
            effectBmp = bmp
            effectLoading = false
        }
    }

    /** 导出/打码完成后回到编辑状态：保留当前勾选、橡皮擦与手动框，不丢结果 */
    fun continueEditing() {
        summary = null
        savedName = ""
        exportedNames = emptyList()
        exportPlan = null
        doneIsExport = false
        stage = Stage.READY
    }

    // ------------------------------------------------------------ 按页导出状态
    //
    // 导出和「生成打码 PDF」共用同一条流水线（同一套识别结果、橡皮擦、马赛克），
    // 区别只在于写哪些页、写几个文件。这里只记住「待执行的那一份计划」：
    // 用户点确定后先生成计划，再由界面去要保存位置（单个文件走系统保存框，
    // 多个文件走目录），中途取消保存框就把计划清掉，不会留下半截状态。
    var exportPlan by mutableStateOf<ExportPlan?>(null)
        private set

    /** 导出完成后实际写出的文件名（DoneDialog 列表用） */
    var exportedNames by mutableStateOf<List<String>>(emptyList())
        private set

    /** 当前 DONE 界面是「导出完成」还是「打码完成」 */
    var doneIsExport by mutableStateOf(false)
        private set

    // ------------------------------------------------------------ 任务进度面板
    //
    // 以前界面上只有个转圈，用户不知道在干什么、也不知道还要多久。现在统一成
    // 「文件总进度 + 当前页进度」两条，外加暂停 / 停止 / 继续三个按钮。
    // 数字全部由工作线程推进（IO 线程写 Compose 状态与 pdfmask 里既有的
    // `progress = p` 是同一做法），界面只负责画。
    var jobActive by mutableStateOf(false)
        private set
    var jobPaused by mutableStateOf(false)
        private set
    var jobKind by mutableStateOf(JobKind.NONE)
        private set
    var jobTitle by mutableStateOf("")
        private set

    /** 标题后的小字说明，例如「扫描页」——OCR 阶段页数只算要 OCR 的那几页 */
    var jobNote by mutableStateOf("")
        private set
    var jobPage by mutableStateOf(0)
        private set
    var jobPages by mutableStateOf(0)
        private set
    var jobPageFrac by mutableStateOf(0f)
        private set
    var jobOverall by mutableStateOf(0f)
        private set
    /** 当前处理的是第几份（批量）/总共几份 / 文件名；单份时 docTotal=0，只显示文件名 */
    var jobDocName by mutableStateOf("")
        private set
    var jobDocIndex by mutableStateOf(0)
        private set
    var jobDocTotal by mutableStateOf(0)
        private set

    private var ctl: JobControl? = null

    /** 保存目录记忆（SAF 授权过的树 Uri） */
    var saveTreeUri by mutableStateOf<String?>(null)
        private set

    private val thumbs = mutableStateMapOf<Int, Bitmap>()

    /** 手动框选的 id 从 -1 往下走，避开自动识别用的非负 id */
    private var nextManualId = -1

    /** 本次打开时成功用 OCR 读出文字的扫描页数（用于提示文案） */
    var ocrPages = 0
        private set

    /**
     * 本次 OCR 的体检数字（渲染几页 / 出几个框 / 认出几行）。
     *
     * 只在「一处都没检出来」时显示在标题下面，正常情况界面上不出现，
     * 这样万一哪天又整份 0 检出，截图本身就带着线索，不用再靠猜。
     */
    var ocrStats by mutableStateOf("")
        private set

    fun toast(msg: String) {
        message = msg
    }

    // ---------------------------------------------------- 手写体增强（实验，可选模型）
    var hwReady by mutableStateOf(false)
        private set
    var hwRunning by mutableStateOf(false)
        private set
    var hwDone by mutableStateOf(0L)
        private set
    var hwError by mutableStateOf("")
        private set
    private var hwPolling = false

    /** 读一次模型状态（界面弹窗打开与下载轮询用） */
    fun refreshHandwrite() {
        val ctx = getApplication<Application>()
        hwReady = HandwriteModel.ready(ctx)
        hwRunning = HandwriteModel.running
        hwDone = HandwriteModel.done
        hwError = HandwriteModel.error
    }

    fun startHandwriteDownload() {
        val ctx = getApplication<Application>()
        refreshHandwrite()
        if (hwReady || hwRunning) return
        HandwriteModel.start(ctx)
        refreshHandwrite()
        if (!hwPolling) {
            hwPolling = true
            viewModelScope.launch {
                while (HandwriteModel.running) {
                    delay(300)
                    refreshHandwrite()
                }
                refreshHandwrite()
                hwPolling = false
            }
        }
    }

    fun handwriteScan(targetPages: Set<Int>? = null) {
        val src = docFile ?: return
        if (stage != Stage.READY || jobActive) return
        val ctx = getApplication<Application>()
        val target = targetPages ?: pages.indices.toSet()
        if (target.isEmpty()) { toast(tr("请至少选择一页", "Pick at least one page")); return }
        if (!HandwriteModel.ready(ctx)) {
            toast(tr("请先下载手写增强模型", "Download the handwriting model first")); return
        }
        val job = beginJob(JobKind.SCAN, tr("正在手写增强", "Enhancing handwriting"))
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) {
                    job.checkpoint()
                    var cur = 0
                    val tmp = OcrEngine.augmentHandwrite(
                        ctx, src, pages, target,
                        onProgress = { i ->
                            cur = i - 1
                            reportProgress(0f, 0.72f, i - 1, 0f, target.size,
                                tr("正在手写增强", "Enhancing handwriting"), tr("手写识别", "handwriting"))
                        },
                        job = job,
                        onPageFrac = { f ->
                            reportProgress(0f, 0.72f, cur, f, target.size)
                        }
                    )
                    job.checkpoint()
                    val raw = Detector.detect(tmp, onProgress = { i, n ->
                        reportProgress(0.72f, 1f, i - 1, 0f, n,
                            tr("正在手写增强", "Enhancing handwriting"), "")
                    }, job = job)
                    raw to tmp
                }
            }.onSuccess { pair ->
                val raw = pair.first
                endJob()
                val existing = findings
                val added = ArrayList<Finding>()
                var maxId = (existing.maxOfOrNull { it.id } ?: 0).coerceAtLeast(0)
                fun overlap(a: Rect, b: Rect, ca: Boolean, cb: Boolean): Boolean {
                    val inter = a.intersect(b) ?: return false
                    val aa = kotlin.math.max(1f, a.area)
                    val ab = kotlin.math.max(1f, b.area)
                    return if (ca && !cb) inter.area >= aa * 0.6f
                           else inter.area >= kotlin.math.min(aa, ab) * 0.6f
                }
                for (f in raw) {
                    val pg = f.page
                    if (pg !in target) continue
                    var skip = false
                    for (k in existing) {
                        if (k.page == pg && overlap(f.rect, k.rect,
                                f.type == Kind.ADDRESS, k.type == Kind.ADDRESS)) { skip = true; break }
                    }
                    if (!skip) {
                        val els = erasers[pg]
                        if (els != null) for (e in els) {
                            if (overlap(f.rect, e.rect, false, false)) { skip = true; break }
                        }
                    }
                    if (skip) continue
                    val id = ++maxId
                    val extra = if (f.note.isNotBlank()) "·" + f.note else ""
                    val nf = f.copy(id = id, seq = nextSeq(), note = "手写增强$extra")
                    added.add(nf)
                }
                if (added.isEmpty()) {
                    toast(tr("没有发现新的手写内容（已与现有结果去重）",
                             "No new handwritten items (deduplicated)"))
                    return@onSuccess
                }
                pushEdit()
                findings = findings + added
                selected = selected + added.filter { !it.suspect && !whiteHit(it) }.map { it.id }
                toast(tr("手写增强新增 ${added.size} 处", "Handwritten enhance added ${added.size}"))
            }.onFailure { e ->
                endJob()
                if (e is JobCancelled) toast(tr("已停止", "Stopped"))
                else toast((if (e is OutOfMemoryError) tr("内存不足：", "Out of memory: ")
                            else tr("手写增强失败：", "Handwriting enhance failed: "))
                           + (e.message ?: e.javaClass.simpleName))
            }
        }
    }

    // -------------------------------------------------------------- 任务控制

    private fun beginJob(kind: JobKind, title: String): JobControl {
        val c = JobControl()
        ctl = c
        jobKind = kind
        jobActive = true
        jobPaused = false
        jobTitle = title
        jobNote = ""
        jobPage = 0
        jobPages = 0
        jobPageFrac = 0f
        jobOverall = 0f
        jobDocTotal = if (batchTotal > 0) batchTotal else 0
        jobDocIndex = if (batchTotal > 0) (batchDone + 1) else 0
        jobDocName = if (batchTotal > 0) "" else docName
        return c
    }

    private fun endJob() {
        jobActive = false
        jobPaused = false
        jobKind = JobKind.NONE
        jobTitle = ""
        jobNote = ""
        ctl = null
    }

    fun pauseJob() {
        ctl?.pause()
        jobPaused = true
    }

    fun resumeJob() {
        ctl?.resume()
        jobPaused = false
    }

    /** 停止：工作线程在下一个安全点（页与页之间）抛 [JobCancelled] 退出 */
    fun stopJob() {
        ctl?.stop()
        jobPaused = false
    }

    /**
     * 上报进度。整个任务按「阶段权重」换算成一条总进度：
     * 例如「读取文字层」占 0.05~0.20，那么读到第 2/10 页时总进度就是 0.08。
     *
     * @param page0 当前页（从 0 开始）
     * @param total 本阶段的页数（OCR 阶段只算需要 OCR 的页）
     */
    private fun reportProgress(
        from: Float, to: Float, page0: Int, pageFrac: Float, total: Int,
        title: String? = null, note: String? = null,
        displayPage: Int? = null, displayPages: Int? = null
    ) {
        if (total <= 0) return
        val p = page0.coerceIn(0, total - 1)
        val f = pageFrac.coerceIn(0f, 1f)
        if (title != null) jobTitle = title
        if (note != null) jobNote = note
        // total/page0 用于阶段内平滑推进 overall；displayPage 是真实 PDF 页号（扫描子集跳页时不串号）
        jobPages = displayPages ?: total
        jobPage = displayPage ?: (p + 1)
        jobPageFrac = f
        jobOverall = (from + (to - from) * ((p + f) / total)).coerceIn(0f, 1f)
    }

    /**
     * 橡皮擦：只记「页面 pt 坐标的小矩形 + 操作序号」，打码时把这些小块从
     * **更早画下的**打码范围里减掉。不删除任何标记框，也不会越过矩形边界。
     *
     * 序号是关键：先擦一大片、再在同一片里手动画框时，新框的序号更大，
     * 不会被旧擦除减掉——否则表现为「擦完之后框不进去」。
     */
    var erasers by mutableStateOf<Map<Int, List<EraserMark>>>(emptyMap())
        private set

    /** 手动框选 / 橡皮擦共用的操作序号，单调递增 */
    private var editSeq = 0

    private fun nextSeq(): Int = ++editSeq

    // ---------------------------------------------------------------- 撤销/恢复
    /**
     * 一步编辑的快照。只存「用户改出来的东西」——勾选集合、擦除区、手动框，
     * 自动识别的结果本身不动，所以「重置」回到的就是自动打码完成那一刻。
     */
    data class EditSnap(
        val selected: Set<Int>,
        val erasers: Map<Int, List<EraserMark>>,
        val manuals: List<Finding>,
        val autos: List<Finding> = emptyList()
    )

    private val undoStack = ArrayDeque<EditSnap>()
    private val redoStack = ArrayDeque<EditSnap>()

    /** 给界面用：还有几步可以撤销 / 恢复（0 就置灰按钮） */
    var undoDepth by mutableStateOf(0)
        private set
    var redoDepth by mutableStateOf(0)
        private set

    private fun editSnap(): EditSnap =
        EditSnap(selected, erasers, findings.filter { it.type == Kind.MANUAL },
                 findings.filter { it.type != Kind.MANUAL })

    private fun syncDepth() {
        undoDepth = undoStack.size
        redoDepth = redoStack.size
    }

    /** 每次改动之前调一次；没真改动就别调，免得占空步 */
    private fun pushEdit() {
        undoStack.addLast(editSnap())
        while (undoStack.size > 120) undoStack.removeFirst()
        redoStack.clear()
        syncDepth()
    }

    private fun applySnap(s: EditSnap) {
        findings = s.autos + s.manuals
        val alive = findings.map { it.id }.toSet()
        selected = s.selected.filter { it in alive }.toSet()
        erasers = s.erasers
        if (current >= pages.size) current = (pages.size - 1).coerceAtLeast(0)
    }

    fun undo(): Boolean {
        val prev = undoStack.removeLastOrNull() ?: return false
        redoStack.addLast(editSnap())
        while (redoStack.size > 120) redoStack.removeFirst()
        applySnap(prev)
        syncDepth()
        return true
    }

    fun redo(): Boolean {
        val next = redoStack.removeLastOrNull() ?: return false
        undoStack.addLast(editSnap())
        while (undoStack.size > 120) undoStack.removeFirst()
        applySnap(next)
        syncDepth()
        return true
    }

    /** 换文件 / 重新识别时把历史清空，别让上一份文件的步骤串过来 */
    private fun clearHistory() {
        undoStack.clear()
        redoStack.clear()
        syncDepth()
    }

    /**
     * 当前文档身份（文件名 + 字节数）。换文件时 [load] 会换掉它，
     * 界面据此把「编辑模式」等临时状态归零，不会把上一份的模式带过来。
     */
    var docKey by mutableStateOf("")
        private set

    /** 上一份文档的编辑快照：只有勾了「保留上次编辑/橡皮擦状态」才会回填 */
    private var lastKey: String = ""
    private var lastErasers: Map<Int, List<EraserMark>> = emptyMap()
    private var lastManuals: List<Pair<Int, Rect>> = emptyList()
    private var lastDeselected: Set<String> = emptySet()

    /** 自动识别项的身份：同一份文档重新识别后 id 会重排，用内容 + 位置更稳 */
    private fun findingKey(f: Finding): String =
        "${f.page}|${f.type}|${f.text}|${f.rect.x0.toInt()}|${f.rect.y0.toInt()}"

    /** 离开/换文件前把这次的编辑留下来（不落盘，只活在本次进程里） */
    private fun snapshot() {
        if (findings.isEmpty() && erasers.isEmpty()) return
        lastKey = docKey
        lastErasers = erasers
        lastManuals = findings.filter { it.type == Kind.MANUAL }.map { it.page to it.rect }
        lastDeselected = findings
            .filter { it.type != Kind.MANUAL && it.id !in selected }
            .map { findingKey(it) }
            .toSet()
    }

    /**
     * 恢复到「刚识别完」的初始状态：擦除、手动框、取消掉的勾选全部复位。
     * @return 是否真的改动过（用于提示文案，没改就不说「已恢复」）
     */
    fun restoreDefaults(): Boolean {
        val hadEraser = erasers.isNotEmpty()
        val hadManual = findings.any { it.type == Kind.MANUAL }
        val hadOff = findings.any { it.type != Kind.MANUAL && it.id !in selected }
        if (!hadEraser && !hadManual && !hadOff) return false
        erasers = emptyMap()
        findings = findings.filter { it.type != Kind.MANUAL }
        selected = findings.filter { !it.suspect && !whiteHit(it) }.map { it.id }.toSet()
        // 重置是「回到起点」，起点之前没有可撤销的东西，历史一并清掉
        clearHistory()
        return true
    }

    /**
     * 姓名打码范围：只遮名字 / 连姓氏一起遮。
     *
     * 两个矩形在识别期都算好了（rect / rectFull），这里只对调，
     * 不重新识别、不重新 OCR，所以点一下立刻生效。
     */
    private fun applyNameGeometry() {
        findings = findings.map { f ->
            val alt = f.rectFull
            if (f.type != Kind.NAME || alt == null) f
            else {
                val want = effectiveNameFull(f.page)
                if (f.shownFull == want) f
                else f.copy(rect = alt, rectFull = f.rect, shownFull = want)
            }
        }
    }

    fun updateNameFull(on: Boolean, scope: String = surnameScope) {
        surnameScope = if (scope in listOf("page", "doc", "global")) scope else "doc"
        when (surnameScope) {
            "page" -> nameFullPages = nameFullPages + (current to on)
            "global" -> {
                nameFull = on
                nameFullPages = emptyMap()
                AppPrefs.updateMaskSurname(on)
            }
            else -> {
                nameFull = on
                nameFullPages = emptyMap()
            }
        }
        applyNameGeometry()
    }

    fun addEraser(page: Int, rect: Rect) {
        pushEdit()
        erasers = erasers + (page to (erasers[page].orEmpty() + EraserMark(rect, nextSeq())))
    }

    fun undoEraser(page: Int) {
        val list = erasers[page].orEmpty()
        if (list.isNotEmpty()) {
            pushEdit()
            erasers = erasers + (page to list.dropLast(1))
        }
    }

    /** 加一个手动框选区域（rect 为页面 pt 坐标） */
    fun addManual(page: Int, rect: Rect): Int {
        pushEdit()
        val id = nextManualId--
        val f = Finding(
            page = page,
            type = Kind.MANUAL,
            text = "",
            rect = rect,
            note = tr("手动框选", "Manual"),
            suspect = false,
            id = id,
            seq = nextSeq()
        )
        findings = findings + f
        selected = selected + id
        return id
    }

    /** 删除某一条（含手动框选） */
    fun removeFinding(id: Int) {
        pushEdit()
        findings = findings.filter { it.id != id }
        selected = selected - id
    }

    fun clearManual(page: Int? = null) {
        val drop = findings.filter {
            it.type == Kind.MANUAL && (page == null || it.page == page)
        }.map { it.id }.toSet()
        if (drop.isEmpty()) return
        pushEdit()
        findings = findings.filter { it.id !in drop }
        selected = selected - drop
    }

    val manualCount: Int get() = findings.count { it.type == Kind.MANUAL }

    /** 建议的输出文件名 */
    fun suggestOutName(): String {
        val base = docName.substringBeforeLast('.', docName)
        return (if (base.isBlank()) tr("文档", "document") else base) +
            tr("_已打码.pdf", "_masked.pdf")
    }

    fun cancelMasking() {
        if (stage == Stage.MASKING) {
            stopJob()
            stage = Stage.READY
        }
    }

    fun clearMessage() {
        message = null
    }

    // -- 批量导入（多份 PDF 依次识别，共用同一替换账本）-------------------
    /** 本批列表：选完文件就预填，识别完逐项更新，可点任一项切回查看/导出 */
    var batchItems by mutableStateOf<List<BatchItem>>(emptyList())
        private set
    var batchTotal by mutableStateOf(0)
        private set
    var batchDone by mutableStateOf(0)
        private set
    /** 当前在看的批次项下标（-1 = 不在批量里） */
    var batchActive by mutableStateOf(-1)
        private set

    /** 本次 load 是否由批量流程自动推进（只有它才在本份识别完后自动 load 下一份） */
    private var batchAuto = false

    data class BatchItem(
        val uri: Uri,
        val name: String,
        val count: Int = 0,
        val ok: Boolean = false,
        val err: String = "",
        val done: Boolean = false
    )

    /**
     * 批量导入：把多份 PDF 排进本批列表，逐份识别。
     *
     * 不自动导出，是因为安卓的保存要走 SAF 授权（用户得选目录），
     * 静默写盘既拿不到权限也不该替用户决定存哪儿。
     * 每份识别完都留在本批列表里（见 [batchItems]），用户点某一项就能切回去
     * 逐份确认、逐份导出；替换账本是进程级单例，跨文件同名必得同一假名。
     */
    fun startBatch(uris: List<Uri>) {
        val list = uris.filter { it != null }.distinct()
        if (list.isEmpty()) return
        if (list.size == 1) {
            clearBatch()
            load(list[0])
            return
        }
        clearBatch()
        val ctx = getApplication<Application>()
        batchItems = list.map { u ->
            val n = runCatching { queryName(ctx, u) }.getOrNull()
                ?: (tr("文档", "document") + ".pdf")
            BatchItem(u, n)
        }
        batchTotal = batchItems.size
        batchDone = 0
        batchActive = 0
        batchAuto = true
        load(batchItems[0].uri)
    }

    /** 当前批次项的识别结果写回列表（切回来的那份刷新处数/状态） */
    private fun syncActiveBatchItem() {
        val idx = batchActive
        if (idx !in batchItems.indices) return
        batchItems = batchItems.toMutableList().also {
            it[idx] = it[idx].copy(count = findings.size, ok = true, err = "", done = true)
        }
        batchDone = batchItems.count { it.done }
    }

    /** 批量自动推进：把当前项记为已完成，再 load 下一个未完成项 */
    private fun advanceBatch(ok: Boolean, err: String = "") {
        if (batchTotal == 0) return
        val idx = batchActive
        if (idx in batchItems.indices) {
            batchItems = batchItems.toMutableList().also {
                it[idx] = it[idx].copy(
                    count = if (ok) findings.size else 0,
                    ok = ok, err = if (ok) "" else err, done = true
                )
            }
            batchDone = batchItems.count { it.done }
        }
        if (ok) saveDocSnapshot()
        val next = batchItems.indexOfFirst { !it.done }
        if (next >= 0) {
            batchActive = next
            batchAuto = true
            load(batchItems[next].uri)
        } else {
            batchAuto = false
            toast(
                tr(
                    "批量识别完成：${batchItems.count { it.ok }}/${batchTotal} 份，可在本批列表里点选切换",
                    "Batch scanned: ${batchItems.count { it.ok }}/$batchTotal · tap a file in the batch list to switch"
                )
            )
        }
    }

    /**
     * 本批列表点哪份切哪份：只切已识别完的项，切过去后识别完停在那一份，
     * 不再自动跳到下一份（batchAuto=false），可以单独勾选/修改/按页导出。
     */
    // ---- 多 PDF 会话缓存：切回已扫描文档直接恢复勾选/编辑/页码，绝不重扫 ----
    private data class DocSessionSnap(
        val name: String,
        val file: File,
        val pages: List<PageText>,
        val findings: List<Finding>,
        val selected: Set<Int>,
        val pendingAsk: Set<Int>,
        val docWhite: List<WhiteEntry>,
        val docReplaceMap: Map<String, String>,
        val repScope: String, val repPage: Int, val repOneId: Int, val replaceAsked: Boolean,
        val nameFull: Boolean, val nameFullPages: Map<Int, Boolean>, val surnameScope: String,
        val current: Int, val erasers: Map<Int, List<EraserMark>>,
        val nextManualId: Int, val editSeq: Int, val ocrPages: Int, val ocrStats: String,
        val docKey: String, val thumbs: Map<Int, Bitmap>,
        val undo: List<EditSnap>, val redo: List<EditSnap>
    )
    private val docCache = LinkedHashMap<String, DocSessionSnap>()
    private var currentDocUriStr: String = ""

    private fun saveDocSnapshot(expectedUri: String? = null) {
        val u = currentDocUriStr
        if (u.isBlank() || (expectedUri != null && u != expectedUri)) return
        if (stage != Stage.READY) return
        val f = docFile ?: return
        if (pages.isEmpty()) return
        // 缩略图只缓存当前页前后几页，避免长文档多份驻留占满内存
        val near = (current - 4..current + 4).toSet()
        val keptThumbs = thumbs.entries.filter { it.key in near }.associate { it.key to it.value }
        docCache[u] = DocSessionSnap(
            docName, f, pages, findings, selected, pendingAsk, docWhite, docReplaceMap,
            repScope, repPage, repOneId, replaceAsked,
            nameFull, nameFullPages, surnameScope,
            current, erasers, nextManualId, editSeq, ocrPages, ocrStats,
            docKey, keptThumbs, undoStack.toList(), redoStack.toList()
        )
        while (docCache.size > 12) {
            val oldest = docCache.keys.firstOrNull() ?: break
            docCache.remove(oldest)
        }
    }

    private fun restoreDocSnapshot(s: DocSessionSnap) {
        endJob()
        docName = s.name
        docFile = s.file
        pages = s.pages
        findings = s.findings
        selected = s.selected
        pendingAsk = s.pendingAsk
        docWhite = s.docWhite
        docReplaceMap = s.docReplaceMap
        repScope = s.repScope
        repPage = s.repPage
        repOneId = s.repOneId
        replaceAsked = s.replaceAsked
        nameFull = s.nameFull
        nameFullPages = s.nameFullPages
        surnameScope = s.surnameScope
        erasers = s.erasers
        nextManualId = s.nextManualId
        editSeq = s.editSeq
        ocrPages = s.ocrPages
        ocrStats = s.ocrStats
        docKey = s.docKey
        summary = null
        current = s.current.coerceIn(0, (pages.size - 1).coerceAtLeast(0))
        thumbs.clear()
        thumbs.putAll(s.thumbs)
        clearHistory()
        undoStack.addAll(s.undo)
        redoStack.addAll(s.redo)
        syncDepth()
        stage = Stage.READY
        syncActiveBatchItem()
    }

    fun switchBatch(i: Int) {
        if (i !in batchItems.indices) return
        if (i == batchActive) return
        if (!batchItems[i].done) return
        if (stage == Stage.LOADING || stage == Stage.MASKING) return
        saveDocSnapshot()
        batchActive = i
        batchAuto = false
        val cached = docCache[batchItems[i].uri.toString()]
        if (cached != null) {
            currentDocUriStr = batchItems[i].uri.toString()
            restoreDocSnapshot(cached)
        } else {
            load(batchItems[i].uri)
        }
    }

    fun clearBatch() {
        batchAuto = false
        batchActive = -1
        batchItems = emptyList()
        batchTotal = 0
        batchDone = 0
        docCache.clear()
        currentDocUriStr = ""
    }

    fun thumb(page: Int): Bitmap? = thumbs[page]

    fun load(uri: Uri) {
        currentDocUriStr = uri.toString()
        stage = Stage.LOADING
        progress = 0f
        thumbs.clear()
        synchronized(thumbWant) { thumbWant.clear(); thumbBusy.clear() }
        // 换文档先归零：以前这里不清 erasers，上一份划过的擦除框会原地
        // 套到新文档的同一坐标上，看起来像「默认继承了上次的编辑」。
        erasers = emptyMap()
        nextManualId = -1
        editSeq = 0
        clearHistory()
        val job = beginJob(JobKind.SCAN, tr("正在读取文件", "Reading file"))
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) {
                    val ctx = getApplication<Application>()
                    val name = queryName(ctx, uri) ?: (tr("文档", "document") + ".pdf")
                    jobDocName = name
                    jobDocTotal = if (batchTotal > 0) batchTotal else 0
                    jobDocIndex = if (batchTotal > 0 && batchActive >= 0) batchActive + 1 else 0
                    val tmp = File(ctx.cacheDir, "src_" + System.currentTimeMillis() + ".pdf")
                    // 拷文件也报进度：大文件在低端机上要几秒，不给数字就像卡死
                    val totalBytes = runCatching {
                        ctx.contentResolver.openFileDescriptor(uri, "r")?.use { it.statSize }
                    }.getOrNull() ?: -1L
                    ctx.contentResolver.openInputStream(uri)?.use { ins ->
                        FileOutputStream(tmp).use { outs ->
                            val buf = ByteArray(64 * 1024)
                            var done = 0L
                            while (true) {
                                job.checkpoint()
                                val n = ins.read(buf)
                                if (n < 0) break
                                outs.write(buf, 0, n)
                                done += n
                                if (totalBytes > 0) {
                                    jobTitle = tr("正在读取文件", "Reading file")
                                    jobOverall = 0.05f * (done.toFloat() / totalBytes).coerceAtMost(1f)
                                }
                            }
                        }
                    } ?: error(tr("无法读取这个文件", "Cannot read this file"))

                    // 扫描件 / 拍照件没有文字层，PDFBox 读不出任何字形；
                    // 这类页面交给端侧 OCR 补出「文字 + 每字矩形」，后续规则完全复用
                    val rawText = PdfTextExtractor.extract(ctx, tmp) { pno, n ->
                        reportProgress(0.05f, 0.20f, pno, 0f, n,
                            tr("正在读取文字层", "Reading text layer"), "")
                    }
                    val scanTotal = rawText.count { it.lines.isEmpty() }
                    var ocrAt = 0
                    var curPdfPage = 1
                    var curPdfPages = rawText.size
                    val pageText = if (scanTotal > 0)
                        OcrEngine.augment(
                            ctx, tmp, rawText,
                            onProgress = { i ->
                                ocrAt = i - 1
                                reportProgress(0.20f, 0.90f, i - 1, 0f, scanTotal,
                                    tr("正在识别扫描页", "Reading scanned pages"),
                                    tr("扫描页", "scanned"),
                                    displayPage = curPdfPage, displayPages = curPdfPages)
                            },
                            job = job,
                            onPageFrac = { f ->
                                reportProgress(0.20f, 0.90f, ocrAt, f, scanTotal,
                                    displayPage = curPdfPage, displayPages = curPdfPages)
                            },
                            onPageBegin = { realP, totalP ->
                                curPdfPage = realP
                                curPdfPages = totalP
                            }
                        ) else rawText
                    ocrPages = rawText.indices.count {
                        rawText[it].lines.isEmpty() && pageText[it].lines.isNotEmpty()
                    }
                    val found = Detector.detect(
                        pageText,
                        onProgress = { i, n ->
                            reportProgress(0.90f, 1f, i - 1, 0f, n,
                                tr("正在定位敏感信息", "Locating sensitive data"), "")
                        },
                        job = job
                    )
                    Loaded(name, tmp, pageText, found, "$name|${tmp.length()}")
                }
            }.onSuccess { r ->
                endJob()
                LogStore.info("已导入 PDF，共 ${r.pages.size} 页，识别到 ${r.findings.size} 处")
                val key = r.key
                docName = r.name
                docFile = r.file
                pages = r.pages
                findings = r.findings
                // 换了文件：本文档白名单从零开始（全局词仍从 AppPrefs 生效）
                docWhite = emptyList()
                // 替换状态也是按文档隔离的：上一份的映射、范围、询问记录不能串过来
                docReplaceMap = emptyMap()
                repScope = "all"
                repPage = -1
                repOneId = -1
                replaceAsked = false
                selected = r.findings.filter { !it.suspect && !whiteHit(it) }.map { it.id }.toSet()
                computePendingAsk()
                summary = null
                savedName = ""
                doneIsExport = false
                exportedNames = emptyList()
                exportPlan = null
                current = 0
                docKey = key
                // 姓名打码范围跟着长期偏好走；三级作用域：本页 > 本文档 > 全局
                nameFull = AppPrefs.maskSurname
                nameFullPages = emptyMap()
                surnameScope = "doc"
                applyNameGeometry()
                // 新文件 = 新的一段编辑历史，上一份的步骤不能串过来
                clearHistory()
                // 默认永远是「刚识别完」的干净状态；只有用户显式勾了
                // 「保留上次编辑/橡皮擦状态」、且确实是同一份文档，才把上次的编辑接回来。
                if (AppPrefs.keepLastEdit && lastKey == key) {
                    erasers = lastErasers.filterKeys { it in pages.indices }
                    editSeq = erasers.values.flatten().map { it.seq }.maxOrNull() ?: 0
                    for ((p, rect) in lastManuals) if (p in pages.indices) addManual(p, rect)
                    if (lastDeselected.isNotEmpty()) {
                        val off = findings.filter { findingKey(it) in lastDeselected }.map { it.id }
                        selected = selected - off.toSet()
                    }
                    toast(tr("已恢复上次的编辑与擦除", "Restored your last edits"))
                }
                stage = Stage.READY
                // 批量：自动推进时记这一份并 load 下一份；点列表切回来的那份只刷新状态
                if (batchTotal > 0) {
                    if (batchAuto) advanceBatch(true) else syncActiveBatchItem()
                }
                ocrStats = OcrEngine.lastStats.let {
                    if (it == "无需 OCR" || it == "模型未就绪") "" else it
                }
                if (r.findings.isEmpty()) {
                    val ocrErr = OcrEngine.lastError
                    val stats = OcrEngine.lastStats
                    toast(
                        when {
                            // 有扫描页、但 OCR 没跑起来：必须说清楚，不能报「没有隐私信息」
                            ocrPages == 0 && ocrErr.isNotBlank() ->
                                tr("这一份是扫描件，需要本机 OCR 才能识别，但 OCR 没能完成（" +
                                        ocrErr + "）。" + stats +
                                        " 请确认安装的是完整安装包，重启应用再试。",
                                    "This is a scanned document and needs on-device OCR, but OCR did not finish (" +
                                        ocrErr + "). " + stats +
                                        " Make sure you installed the full package and reopen the app.")
                            ocrPages > 0 -> tr(
                                "扫描页已用本机 OCR 识别（" + stats + "），未发现敏感信息；可在预览上手动框选补充",
                                "Scanned pages were read with on-device OCR (" + stats +
                                    ") and nothing was found. Add boxes manually if needed."
                            )
                            // 跑了 OCR 却一行字都没认出来：把体检数字摊开，别再让人猜
                            stats.isNotBlank() && stats != "无需 OCR" -> tr(
                                "本机 OCR 跑完了（" + stats + "），没有认出文字，可在预览上手动框选",
                                "On-device OCR finished (" + stats +
                                    ") but read no text. You can drag boxes on the preview."
                            )
                            else -> tr(
                                "没有识别到隐私信息，可以在预览上手动框选",
                                "Nothing detected. You can drag boxes on the preview."
                            )
                        }
                    )
                }
            }.onFailure {
                endJob()
                // 批量里某一份失败要往下走，不能整批停在这里；
                // 点列表切回来的那份失败、或用户自己点了停止，不再自动往下跑
                if (batchTotal > 0 && batchAuto && it !is JobCancelled) {
                    advanceBatch(false, it.message ?: tr("未知错误", "unknown error"))
                    return@launch
                }
                batchAuto = false
                docKey = ""
                erasers = emptyMap()
                stage = Stage.HOME
                // 用户自己点的「停止」不是失败，不要说成「打开失败」
                if (it is JobCancelled) {
                    LogStore.warn("用户中止了导入")
                    toast(tr("已停止", "Stopped"))
                } else {
                    LogStore.exception("导入 PDF", it)
                    toast(tr("打开失败：", "Open failed: ") + (it.message ?: tr("未知错误", "unknown error")))
                }
            }
        }
    }

    fun toggle(id: Int) {
        pushEdit()
        selected = if (id in selected) selected - id else selected + id
    }

    fun selectAll(on: Boolean) {
        pushEdit()
        selected = if (on) findings.filter { !whiteHit(it) }.map { it.id }.toSet() else emptySet()
    }

    fun goPage(page: Int) {
        current = page.coerceIn(0, (pages.size - 1).coerceAtLeast(0))
    }

    // ---------------------------------------------------------------- 临时保存
    //
    // 返回键给了三个出口：继续编辑 / 临时保存 / 直接离开。选「临时保存」时把
    // 源 PDF 和当前编辑状态一起落到私有目录，下次在首页点「继续编辑」接上。
    // 只留最近一份——这是临走前的收尾动作，不是多文档工作台。

    /** 首页卡片用；null 表示没有待续的草稿 */
    var draftMeta by mutableStateOf<DraftStore.Meta?>(null)
        private set

    fun refreshDraft() {
        draftMeta = DraftStore.meta(getApplication())
    }

    /** @return 是否真的写成功——失败时界面要说「没存上」，不能假装成功 */
    fun saveDraft(): Boolean {
        val f = docFile ?: return false
        val ctx = getApplication<Application>()
        val ok = DraftStore.save(ctx, f, docName, pages.size, findings, selected, erasers, current)
        refreshDraft()
        return ok
    }

    fun discardDraft() {
        DraftStore.clear(getApplication())
        refreshDraft()
    }

    /**
     * 恢复草稿。
     *
     * 只重新读文字层（`PdfTextExtractor`，纯解析、不跑 OCR），识别结果和编辑
     * 状态全部用草稿里的：重新 detect 既慢又可能因为模型/规则版本差异把用户
     * 手动删掉的框又冒出来，那就不叫「接着编辑」了。
     */
    fun resumeDraft() {
        clearBatch()
        val ctx = getApplication<Application>()
        val snap = DraftStore.load(ctx)
        if (snap == null) {
            toast(tr("草稿已失效", "This draft is no longer available"))
            refreshDraft()
            return
        }
        // 显式命名：smart-cast 进到协程 lambda 里会失效，直接写 snap.pdf 推断不出来
        val draft: DraftStore.Snapshot = snap
        stage = Stage.LOADING
        progress = 0f
        thumbs.clear()
        synchronized(thumbWant) { thumbWant.clear(); thumbBusy.clear() }
        erasers = emptyMap()
        nextManualId = -1
        editSeq = 0
        clearHistory()
        beginJob(JobKind.SCAN, tr("正在恢复编辑", "Restoring"))
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) {
                    val tmp = File(ctx.cacheDir, "src_" + System.currentTimeMillis() + ".pdf")
                    draft.pdf.copyTo(tmp, overwrite = true)
                    val pageText = PdfTextExtractor.extract(ctx, tmp) { pno, n ->
                        reportProgress(0f, 1f, pno, 0f, n,
                            tr("正在读取文字层", "Reading text layer"), "")
                    }
                    Triple(tmp, pageText, draft)
                }
            }.onSuccess { r ->
                endJob()
                val (tmp, pageText, s) = r
                docName = s.name
                docFile = tmp
                pages = pageText
                // 页数对不上（换了文件、或草稿里的页被删）只保留仍然落在页内的框
                findings = s.findings.filter { it.page in pageText.indices }
                selected = s.selected.filter { id -> findings.any { it.id == id } }.toSet()
                erasers = s.erasers.filterKeys { it in pageText.indices }
                nameFull = AppPrefs.maskSurname
                nameFullPages = emptyMap()
                applyNameGeometry()
                // 草稿里的序号决定「谁盖谁」：新画的框必须比已恢复的都大
                editSeq = (findings.map { it.seq } +
                        erasers.values.flatten().map { it.seq }).maxOrNull() ?: 0
                // 手动框的 id 从 -1 往下走，接着草稿里最小的那个继续
                nextManualId = ((findings.minOfOrNull { it.id } ?: 0).coerceAtMost(0)) - 1
                current = s.current.coerceIn(0, (pageText.size - 1).coerceAtLeast(0))
                summary = null
                savedName = ""
                doneIsExport = false
                exportedNames = emptyList()
                exportPlan = null
                docKey = "$docName|${tmp.length()}"
                stage = Stage.READY
                toast(tr("已恢复上次未完成的编辑", "Restored your unfinished edits"))
            }.onFailure {
                endJob()
                stage = Stage.HOME
                docKey = ""
                toast(tr("恢复失败：", "Restore failed: ") + (it.message ?: tr("未知错误", "unknown error")))
            }
        }
    }

    fun reset() {
        // 先把这次的编辑记下来（勾了「保留上次编辑」的话，下次导入同一份还能接回来）
        snapshot()
        clearBatch()
        docFile?.let { runCatching { it.delete() } }
        stage = Stage.HOME
        docName = ""
        docKey = ""
        docFile = null
        pages = emptyList()
        findings = emptyList()
        selected = emptySet()
        erasers = emptyMap()
        nextManualId = -1
        editSeq = 0
        clearHistory()
        thumbs.clear()
        synchronized(thumbWant) {
            thumbWant.clear()
            thumbBusy.clear()
        }
        summary = null
        current = 0
        nameFullPages = emptyMap()
        surnameScope = "doc"
        effectBmp = null
        effectLoading = false
        jobDocName = ""
        jobDocIndex = 0
        jobDocTotal = 0
        doneIsExport = false
        exportPlan = null
        exportedNames = emptyList()
    }

    /**
     * 真正干打码活的地方：三个保存入口（另存为 / 复制 / 直接存目录）都走这里，
     * 保证进度上报、暂停停止、擦除减法在三条路径上完全一致。
     */
    private fun maskInto(ctx: Context, src: File, os: java.io.OutputStream) {
        val total = pages.size.coerceAtLeast(1)
        val job = beginJob(JobKind.MASK, tr("正在打码", "Masking"))
        PdfMasker.mask(
            ctx, src, findings.filter { it.id in selected }, os,
            erasers = erasers,
            replaces = replaceMapFor(findings.filter { it.id in selected }),
            maskStyle = AppPrefs.maskStyle,
            job = job,
            onPage = { i, fr -> reportProgress(0f, 1f, i, fr, total) },
            onProgress = { p -> progress = p }
        )
    }

    /**
     * 渲染某一页缩略图（预览区与「按页导出」弹窗共用同一个缓存）。
     *
     * 不能只判断「缓存里有没有」：导出弹窗先要 320px 的小图，预览区随后要
     * 1200px，早退就会把 320px 的小图拉满全屏、字糊成一片。所以按**宽度**判断，
     * 缓存够大才复用；同一页同一时间只跑一个渲染任务，渲染期间来的更大请求
     * 会排在它后面补一张（[thumbWant] 里取最大值）。
     */
    private val thumbWant = HashMap<Int, Int>()
    private val thumbBusy = HashSet<Int>()

    fun ensureThumb(page: Int, maxWidthPx: Int) {
        val f = docFile ?: return
        if (page < 0) return
        val cached = thumbs[page]
        if (cached != null && cached.width >= maxWidthPx * 0.9f) return
        val started = synchronized(thumbWant) {
            val prev = thumbWant[page] ?: 0
            thumbWant[page] = if (maxWidthPx > prev) maxWidthPx else prev
            thumbBusy.add(page)
        }
        if (!started) return
        viewModelScope.launch {
            while (true) {
                val want = synchronized(thumbWant) {
                    val w = thumbWant.remove(page)
                    if (w == null) thumbBusy.remove(page)
                    w
                } ?: break
                val bmp = withContext(Dispatchers.IO) { renderPage(f, page, want) }
                val old = thumbs[page]
                if (bmp != null && (old == null || bmp.width > old.width)) thumbs[page] = bmp
            }
        }
    }

    fun writeTo(uri: Uri, onDone: (String) -> Unit) {
        val f = docFile ?: return
        stage = Stage.MASKING
        progress = 0f
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) {
                    val ctx = getApplication<Application>()
                    val out = ctx.contentResolver.openOutputStream(uri)
                        ?: error(tr("无法写入这个位置", "Cannot write to this location"))
                    out.use { os -> maskInto(ctx, f, os) }
                    queryName(ctx, uri) ?: (tr("已打码", "masked") + ".pdf")
                }
            }.onSuccess { name ->
                endJob()
                savedName = name
                stage = Stage.DONE
                onDone(name)
            }.onFailure {
                endJob()
                stage = Stage.READY
                if (it is JobCancelled) toast(tr("已停止", "Stopped"))
                else toast(tr("生成失败：", "Failed: ") + (it.message ?: tr("未知错误", "unknown error")))
            }
        }
    }

    fun copyTo(uri: Uri) {
        val f = docFile ?: return
        stage = Stage.MASKING
        progress = 0f
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) {
                    val ctx = getApplication<Application>()
                    // 需要一个源文件：先写到缓存，再复制到用户选的位置
                    val tmp = File(ctx.cacheDir, "rerun_" + System.currentTimeMillis() + ".pdf")
                    FileOutputStream(tmp).use { os -> maskInto(ctx, f, os) }
                    ctx.contentResolver.openOutputStream(uri)?.use { os ->
                        tmp.inputStream().use { it.copyTo(os) }
                    }
                    tmp.delete()
                    queryName(ctx, uri) ?: (tr("已打码", "masked") + ".pdf")
                }
            }.onSuccess {
                endJob()
                savedName = it
                stage = Stage.DONE
            }.onFailure {
                endJob()
                stage = Stage.READY
                if (it is JobCancelled) toast(tr("已停止", "Stopped"))
                else toast(tr("保存失败：", "Save failed: ") + (it.message ?: tr("未知错误", "unknown error")))
            }
        }
    }

    /** 直接保存到用户授权过的目录（不再弹系统保存框） */
    fun saveToTree(treeUri: Uri, onDone: (String) -> Unit) {
        val f = docFile ?: return
        stage = Stage.MASKING
        progress = 0f
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) {
                    val ctx = getApplication<Application>()
                    val parentDocId = DocumentsContract.getTreeDocumentId(treeUri)
                    val parent = DocumentsContract.buildDocumentUriUsingTree(treeUri, parentDocId)
                    val name = uniqueName(ctx, treeUri, parentDocId, suggestOutName())
                    val docUri = DocumentsContract.createDocument(
                        ctx.contentResolver, parent, "application/pdf", name
                    ) ?: error(tr("无法在该目录创建文件", "Cannot create file in that folder"))
                    ctx.contentResolver.openOutputStream(docUri)?.use { os ->
                        maskInto(ctx, f, os)
                    } ?: error(tr("无法写入这个位置", "Cannot write to this location"))
                    name
                }
            }.onSuccess { name ->
                endJob()
                savedName = name
                stage = Stage.DONE
                LogStore.info("打码完成，处理 ${findings.count { it.id in selected }} 处，已导出")
                onDone(name)
            }.onFailure {
                endJob()
                stage = Stage.READY
                if (it is JobCancelled) { LogStore.warn("用户中止了打码"); toast(tr("已停止", "Stopped")) }
                else {
                    LogStore.exception("打码导出", it)
                    toast(tr("保存失败：", "Save failed: ") + (it.message ?: tr("未知错误", "unknown error")))
                }
            }
        }
    }

    // ---------------------------------------------------------------- 按页导出

    /**
     * 生成导出计划（不做 IO）：清洗选页、算文件名、算文件数。
     *
     * @return null 表示没有可导出的页（调用方不要继续走保存流程）
     */
    fun prepareExport(pages0: List<Int>, mode: Int, imageFormat: Int = 0): ExportPlan? {
        val total = pages.size
        val clean = PageExport.sanitize(pages0, total)
        if (clean.isEmpty()) {
            toast(
                if (total <= 0) tr("这份文档没有可导出的页面", "This document has no pages to export")
                else tr("请先选择要导出的页码", "Pick at least one page first")
            )
            return null
        }
        val dropped = PageExport.droppedCount(pages0, total)
        if (dropped > 0) {
            toast(
                tr(
                    "有 $dropped 个重复或超出范围的页码，已自动跳过",
                    "$dropped duplicate or out-of-range page(s) were skipped"
                )
            )
        }
        val plan = ExportPlan(
            pages = clean,
            mode = mode,
            fileName = PageExport.mergedName(docName, clean, mode, imageFormat),
            fileCount = PageExport.fileCount(clean, mode),
            imageFormat = imageFormat
        )
        exportPlan = plan
        return plan
    }

    /** 用户在保存框里取消了：把计划清掉，界面留在原状态 */
    fun cancelExport() {
        exportPlan = null
    }

    private fun bitmapFormat(fmt: Int): Bitmap.CompressFormat =
        if (fmt == PageExport.FMT_JPG) Bitmap.CompressFormat.JPEG else Bitmap.CompressFormat.PNG

    /** JPEG 用 95 保住字形边缘，PNG 的 quality 参数会被忽略 */
    private fun imageQuality(fmt: Int): Int = if (fmt == PageExport.FMT_JPG) 95 else 100

    /** 当前选中的命中（导出与打码用同一份口径） */
    private fun selectedFindings(): List<Finding> = findings.filter { it.id in selected }

    /** 把计划写进一个输出流（单个文件：合并 PDF / 单页 PDF / 单页图片共用） */
    private fun writeExportPlan(
        ctx: Context,
        src: File,
        plan: ExportPlan,
        os: java.io.OutputStream,
        job: JobControl
    ) {
        val total = plan.pages.size.coerceAtLeast(1)
        if (PageExport.isImage(plan.mode)) {
            val page = plan.pages.first()
            var ok = false
            PdfMasker.exportImages(
                ctx, src, listOf(page), selectedFindings(),
                erasers = erasers,
                replaces = replaceMapFor(selectedFindings()),
                maskStyle = AppPrefs.maskStyle,
                job = job,
                onPage = { i, fr -> reportProgress(0f, 1f, i, fr, total) },
                onProgress = { p -> progress = p }
            ) { _, _, bmp ->
                ok = bmp.compress(bitmapFormat(plan.imageFormat), imageQuality(plan.imageFormat), os)
            }
            if (!ok) error(tr("图片编码失败", "Could not encode the image"))
        } else {
            PdfMasker.mask(
                ctx, src, selectedFindings(), os,
                erasers = erasers,
                replaces = replaceMapFor(selectedFindings()),
                maskStyle = AppPrefs.maskStyle,
                job = job,
                pageOrder = plan.pages,
                onPage = { i, fr -> reportProgress(0f, 1f, i, fr, total) },
                onProgress = { p -> progress = p }
            )
        }
    }

    private fun finishExport(names: List<String>) {
        endJob()
        exportedNames = names
        savedName = names.firstOrNull().orEmpty()
        summary = null
        doneIsExport = true
        stage = Stage.DONE
        LogStore.info("按页导出完成，共 ${names.size} 个文件")
    }

    private fun failExport(e: Throwable) {
        endJob()
        stage = Stage.READY
        if (e is JobCancelled) {
            LogStore.warn("用户中止了导出")
            toast(tr("已停止", "Stopped"))
        } else {
            LogStore.exception("按页导出", e)
            toast(tr("导出失败：", "Export failed: ") + (e.message ?: tr("未知错误", "unknown error")))
        }
    }

    /** 单个文件（合并 PDF / 单页 PDF / 单页图片）：写到系统保存框选定的 Uri */
    fun exportTo(uri: Uri) {
        val plan = exportPlan ?: return
        val f = docFile ?: return
        stage = Stage.MASKING
        progress = 0f
        doneIsExport = false
        val job = beginJob(JobKind.MASK, tr("正在导出", "Exporting"))
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) {
                    val ctx = getApplication<Application>()
                    ctx.contentResolver.openOutputStream(uri)?.use { os ->
                        writeExportPlan(ctx, f, plan, os, job)
                    } ?: error(tr("无法写入这个位置", "Cannot write to this location"))
                    queryName(ctx, uri) ?: plan.fileName
                }
            }.onSuccess { name ->
                exportPlan = null
                finishExport(listOf(name))
            }.onFailure { e ->
                // 写了一半失败：把刚建出来的空壳删掉，别在用户目录里留坏文件
                runCatching { DocumentsContract.deleteDocument(getApplication<Application>().contentResolver, uri) }
                exportPlan = null
                failExport(e)
            }
        }
    }

    /**
     * 多个文件（逐页 PDF / 逐页图片）：写到用户授权过的目录里。
     * 每个文件都单独建、单独写；任何一个失败就把本次已建的文件全删掉再报错。
     */
    fun exportToTree(treeUri: Uri) {
        val plan = exportPlan ?: return
        val f = docFile ?: return
        val ctx = getApplication<Application>()
        stage = Stage.MASKING
        progress = 0f
        doneIsExport = false
        val job = beginJob(JobKind.MASK, tr("正在导出", "Exporting"))
        viewModelScope.launch {
            runCatching {
                withContext(Dispatchers.IO) { exportBatch(ctx, f, plan, treeUri, job) }
            }.onSuccess { names ->
                exportPlan = null
                finishExport(names)
            }.onFailure { e ->
                exportPlan = null
                failExport(e)
            }
        }
    }

    private fun exportBatch(
        ctx: Context,
        src: File,
        plan: ExportPlan,
        treeUri: Uri,
        job: JobControl
    ): List<String> {
        val total = plan.pages.size.coerceAtLeast(1)
        val parentDocId = DocumentsContract.getTreeDocumentId(treeUri)
        val parent = DocumentsContract.buildDocumentUriUsingTree(treeUri, parentDocId)
        val names = ArrayList<String>(total)
        val created = ArrayList<Uri>(total)
        fun create(name: String, mime: String): Uri {
            val uri = DocumentsContract.createDocument(ctx.contentResolver, parent, mime, name)
                ?: error(tr("无法在该目录创建文件", "Cannot create file in that folder"))
            created.add(uri)
            return uri
        }
        try {
            if (PageExport.isImage(plan.mode)) {
                PdfMasker.exportImages(
                    ctx, src, plan.pages, selectedFindings(),
                    erasers = erasers,
                    replaces = replaceMapFor(selectedFindings()),
                    maskStyle = AppPrefs.maskStyle,
                    job = job,
                    onPage = { i, fr -> reportProgress(0f, 1f, i, fr, total) },
                    onProgress = { p -> progress = p }
                ) { _, page, bmp ->
                    val name = uniqueName(
                        ctx, treeUri, parentDocId,
                        PageExport.pageName(docName, page, plan.mode, plan.imageFormat)
                    )
                    val uri = create(name, PageExport.imageMime(plan.imageFormat))
                    ctx.contentResolver.openOutputStream(uri)?.use { os ->
                        if (!bmp.compress(
                                bitmapFormat(plan.imageFormat),
                                imageQuality(plan.imageFormat),
                                os
                            )
                        ) {
                            error(tr("图片编码失败", "Could not encode the image"))
                        }
                    } ?: error(tr("无法写入这个位置", "Cannot write to this location"))
                    names.add(name)
                }
            } else {
                PdfMasker.exportPagePdfs(
                    ctx, src, plan.pages, selectedFindings(),
                    erasers = erasers,
                    maskStyle = AppPrefs.maskStyle,
                    job = job,
                    onPage = { i, fr -> reportProgress(0f, 1f, i, fr, total) },
                    onProgress = { p -> progress = p }
                ) { _, page ->
                    val name = uniqueName(
                        ctx, treeUri, parentDocId,
                        PageExport.pageName(docName, page, plan.mode, plan.imageFormat)
                    )
                    val uri = create(name, "application/pdf")
                    names.add(name)
                    ctx.contentResolver.openOutputStream(uri)
                        ?: error(tr("无法写入这个位置", "Cannot write to this location"))
                }
            }
        } catch (t: Throwable) {
            for (u in created) {
                runCatching { DocumentsContract.deleteDocument(ctx.contentResolver, u) }
            }
            throw t
        }
        return names
    }

    /** 同目录下重名自动加序号 */
    private fun uniqueName(ctx: Context, treeUri: Uri, parentDocId: String, base: String): String {
        val stem = base.substringBeforeLast('.', base)
        val ext = base.substringAfterLast('.', "pdf")
        val names = HashSet<String>()
        runCatching {
            val children = DocumentsContract.buildChildDocumentsUriUsingTree(treeUri, parentDocId)
            ctx.contentResolver.query(
                children,
                arrayOf(DocumentsContract.Document.COLUMN_DISPLAY_NAME),
                null, null, null
            )?.use { c ->
                while (c.moveToNext()) c.getString(0)?.let { names.add(it) }
            }
        }
        if (base !in names) return base
        var i = 1
        while (i < 500) {
            val n = "$stem ($i).$ext"
            if (n !in names) return n
            i++
        }
        return base
    }

    private fun renderPage(file: File, page: Int, maxWidth: Int): Bitmap? {        return try {
            val pfd = ParcelFileDescriptor.open(file, ParcelFileDescriptor.MODE_READ_ONLY)
            val r = PdfRenderer(pfd)
            r.use {
                if (page !in 0 until r.pageCount) return null
                val p = r.openPage(page)
                val scale = maxWidth.toFloat() / p.width
                val w = maxWidth
                val h = (p.height * scale).toInt().coerceAtLeast(1)
                val bmp = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
                bmp.eraseColor(Color.WHITE)
                p.render(bmp, null, null, PdfRenderer.Page.RENDER_MODE_FOR_DISPLAY)
                p.close()
                bmp
            }
        } catch (e: Exception) {
            null
        }
    }

    /** 仅供界面截图测试：直接注入一份已识别结果，跳过真实的 PDF 解析 */
    fun seedForPreview(
        name: String,
        pageTexts: List<PageText>,
        found: List<Finding>,
        sel: Set<Int>,
        thumbBitmaps: Map<Int, Bitmap> = emptyMap()
    ) {
        docName = name
        docKey = name
        pages = pageTexts
        findings = found
        selected = sel
        summary = null
        savedName = ""
        doneIsExport = false
        exportedNames = emptyList()
        exportPlan = null
        current = 0
        stage = Stage.READY
        for ((k, v) in thumbBitmaps) thumbs[k] = v
    }

    private fun queryName(ctx: Context, uri: Uri): String? {        return try {
            ctx.contentResolver.query(uri, null, null, null, null)?.use { c ->
                if (c.moveToFirst()) {
                    val i = c.getColumnIndex(android.provider.OpenableColumns.DISPLAY_NAME)
                    if (i >= 0) c.getString(i) else null
                } else null
            }
        } catch (e: Exception) {
            null
        }
    }
}
