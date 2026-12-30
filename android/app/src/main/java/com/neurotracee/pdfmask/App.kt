package com.neurotracee.pdfmask

import android.app.Activity
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.provider.DocumentsContract
import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContract
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.viewmodel.compose.viewModel
import com.neurotracee.pdfmask.core.PageExport
import com.neurotracee.pdfmask.ui.AppInfoDialog
import com.neurotracee.pdfmask.ui.PageExportDialog
import com.neurotracee.pdfmask.ui.HandwriteDialog
import com.neurotracee.pdfmask.ui.LogDialog
import com.neurotracee.pdfmask.ui.AutoUpdateGate
import com.neurotracee.pdfmask.ui.HomeScreen
import com.neurotracee.pdfmask.ui.JobOverlay
import com.neurotracee.pdfmask.ui.LeaveConfirmDialog
import com.neurotracee.pdfmask.ui.GreenTag
import com.neurotracee.pdfmask.ui.SaveTargetDialog
import com.neurotracee.pdfmask.ui.SettingsDialog
import com.neurotracee.pdfmask.ui.TutorialOverlay
import com.neurotracee.pdfmask.ui.openTutorialSample
import com.neurotracee.pdfmask.ui.T
import com.neurotracee.pdfmask.ui.WorkScreen
import com.neurotracee.pdfmask.ui.rememberFold
import kotlinx.coroutines.launch

class CreatePdfDocument : ActivityResultContract<Pair<String, Uri?>, Uri?>() {
    override fun createIntent(context: Context, input: Pair<String, Uri?>): Intent {
        val i = Intent(Intent.ACTION_CREATE_DOCUMENT)
            .addCategory(Intent.CATEGORY_OPENABLE)
            .setType("application/pdf")
            .putExtra(Intent.EXTRA_TITLE, input.first)
        input.second?.let {
            i.putExtra(DocumentsContract.EXTRA_INITIAL_URI, it)
        }
        return i
    }

    override fun parseResult(resultCode: Int, intent: Intent?): Uri? =
        if (resultCode == Activity.RESULT_OK) intent?.data else null
}

/** 导出单张图片：与创建 PDF 同一套 SAF 流程，只换 MIME（PNG / JPEG） */
class CreateImageDocument : ActivityResultContract<Pair<String, String>, Uri?>() {
    override fun createIntent(context: Context, input: Pair<String, String>): Intent =
        Intent(Intent.ACTION_CREATE_DOCUMENT)
            .addCategory(Intent.CATEGORY_OPENABLE)
            .setType(input.second)
            .putExtra(Intent.EXTRA_TITLE, input.first)

    override fun parseResult(resultCode: Int, intent: Intent?): Uri? =
        if (resultCode == Activity.RESULT_OK) intent?.data else null
}

@Composable
fun AppRoot(vm: AppViewModel = viewModel()) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    val snackbar = remember { SnackbarHostState() }
    var showSettings by remember { mutableStateOf(false) }
    var showTutorial by remember { mutableStateOf(false) }
    var showAbout by remember { mutableStateOf(false) }
    var showLogs by remember { mutableStateOf(false) }
    // 上次运行疑似崩溃：首次进入时提示去看日志
    // 只认「日志里真有未捕获异常」的崩溃（见 LogStore.detectPrevCrash），
    // 正常退出、切后台、被系统或用户杀掉都不算；同一个崩溃也只提示一次。
    var showCrashAsk by remember { mutableStateOf(false) }
    LaunchedEffect(Unit) {
        if (LogStore.prevCrashed && LogStore.prevSession != AppPrefs.seenCrashSession) {
            showCrashAsk = true
        }
    }
    var showSaveAsk by remember { mutableStateOf(false) }
    // 按页导出：选页弹窗、以及「这次选目录是为了批量导出」的标记
    var showPageExport by remember { mutableStateOf(false) }
    var showHandwrite by remember { mutableStateOf(false) }
    var pendingExportTree by remember { mutableStateOf(false) }
    // 手里还有文件时按返回：先问一句，别直接退出应用
    var showLeaveAsk by remember { mutableStateOf(false) }

    /** 关掉「上次崩溃」提示：记下这个会话，转屏 / 切回前台都别再弹一遍 */
    fun markCrashAskSeen() {
        showCrashAsk = false
        AppPrefs.markCrashSeen(LogStore.prevSession)
        LogStore.dismissCrash()
    }
    // 「保存后离开」：保存成功后再回主页，用这个标记告诉回调该收尾了
    var leaveAfterSave by remember { mutableStateOf(false) }
    // 这些文案要在 onClick 里用，而 T() 只能在 Composable 上下文调用，先算好
    val draftSavedMsg = T("已临时保存，下次打开可以接着编辑", "Saved. Open the app later to continue.")
    val draftFailMsg = T("临时保存失败，可能是存储空间不足", "Could not save the draft — storage may be full.")
    val draftGoneMsg = T("草稿已丢弃", "Draft discarded")

    /**
     * 真的离开当前文件：正在打码就先中断，然后回主页。
     * 注意是回主页，不是结束进程——用户还能重新选文件，不会一下子被踢出应用。
     */
    fun finishLeaving() {
        leaveAfterSave = false
        showLeaveAsk = false
        scope.launch {
            if (vm.stage == Stage.MASKING) vm.cancelMasking()
            vm.reset()
        }
    }
    val fold = rememberFold()

    val config = LocalConfiguration.current
    val expanded = config.screenWidthDp >= 600

    val picker = rememberLauncherForActivityResult(ActivityResultContractsOpenPdf()) { uri ->
        if (uri != null) {
            vm.clearBatch()
            vm.load(uri)
        }
    }

    // 批量：一次选多份，逐份识别（替换账本跨文件共享，同名必得同一假名）
    val batchPicker = rememberLauncherForActivityResult(ActivityResultContractsOpenPdfMulti()) { uris ->
        if (uris.isNotEmpty()) vm.startBatch(uris)
    }

    // 选目录：拿持久授权，之后就能免弹窗直接存
    val dirPicker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocumentTree()) { tree ->
        val forExport = pendingExportTree
        pendingExportTree = false
        if (tree != null) {
            runCatching {
                ctx.contentResolver.takePersistableUriPermission(
                    tree,
                    Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_GRANT_WRITE_URI_PERMISSION
                )
            }
            // 只为这一次导出挑的目录，不改变「默认保存目录」——那是设置里的另一个语义
            if (forExport) vm.exportToTree(tree)
            else AppPrefs.updateSaveDir(tree.toString())
        } else if (forExport) {
            vm.cancelExport()
        }
    }

    fun savedMsg(name: String) {
        scope.launch { snackbar.showSnackbar(tr("已保存：", "Saved: ") + name) }
    }

    val saver = rememberLauncherForActivityResult(CreatePdfDocument()) { uri ->
        if (uri == null) {
            // 用户取消了另存：顺手清掉「保存后离开」的意图，免得下次保存时突然离开
            leaveAfterSave = false
            vm.cancelMasking()
        } else {
            vm.writeTo(uri) { name ->
                savedMsg(name)
                if (leaveAfterSave) finishLeaving()
            }
        }
    }

    fun saveToDefaultDir() {
        val u = AppPrefs.saveTreeUri?.let { runCatching { Uri.parse(it) }.getOrNull() }
        if (u == null) {
            saver.launch(vm.suggestOutName() to null)
        } else {
            vm.saveToTree(u) { name ->
                savedMsg(name)
                if (leaveAfterSave) finishLeaving()
            }
        }
    }

    fun startSave() {
        when {
            AppPrefs.noAsk && AppPrefs.saveTreeUri != null -> saveToDefaultDir()
            !AppPrefs.askedSaveOnce -> showSaveAsk = true
            else -> saver.launch(vm.suggestOutName() to null)
        }
    }

    // 单个文件（合并 PDF / 单页 PDF）
    val exportPdfSaver = rememberLauncherForActivityResult(CreatePdfDocument()) { uri ->
        if (uri == null) vm.cancelExport() else vm.exportTo(uri)
    }
    // 单张图片
    val exportImageSaver = rememberLauncherForActivityResult(CreateImageDocument()) { uri ->
        if (uri == null) vm.cancelExport() else vm.exportTo(uri)
    }

    /**
     * 按页导出的入口：先算计划，再决定保存方式。
     * 一个文件 → 系统保存框（PDF 或 PNG）；多个文件 → 已有目录或现选一个目录。
     */
    fun beginExport(pages: List<Int>, mode: Int, imageFormat: Int) {
        showPageExport = false
        val plan = vm.prepareExport(pages, mode, imageFormat) ?: return
        if (plan.fileCount <= 1) {
            if (PageExport.isImage(plan.mode)) {
                exportImageSaver.launch(plan.fileName to PageExport.imageMime(plan.imageFormat))
            } else {
                exportPdfSaver.launch(plan.fileName to null)
            }
        } else {
            val tree = AppPrefs.saveTreeUri?.let { runCatching { Uri.parse(it) }.getOrNull() }
            if (tree != null) {
                vm.exportToTree(tree)
            } else {
                pendingExportTree = true
                dirPicker.launch(null)
            }
        }
    }

    LaunchedEffect(vm) {
        ViewModelHolder.pending = { uri -> vm.load(uri) }
        // 首页一进来就读一次草稿，别等用户点开什么才刷新
        vm.refreshDraft()
    }

    LaunchedEffect(vm.message) {
        vm.message?.let {
            snackbar.showSnackbar(it)
            vm.clearMessage()
        }
    }

    Scaffold(
        containerColor = MaterialTheme.colorScheme.background,
        snackbarHost = { SnackbarHost(snackbar) },
        topBar = {
            // 工作台自带文档顶栏（返回 / 文件名 / 按页导出 / 更多），不再叠一层全局品牌栏
            if (vm.stage == Stage.HOME || vm.stage == Stage.LOADING) {
                AppTopBar(onSettings = { showSettings = true })
            }
        }
    ) { pad ->
        Box(Modifier.padding(pad).fillMaxSize()) {
            when (vm.stage) {
                Stage.HOME, Stage.LOADING -> HomeScreen(
                    loading = vm.stage == Stage.LOADING,
                    onPick = { picker.launch(arrayOf("application/pdf")) },
                    onPickBatch = { batchPicker.launch(arrayOf("application/pdf")) },
                    fold = fold,
                    expanded = expanded,
                    draft = vm.draftMeta,
                    onResumeDraft = { vm.resumeDraft() },
                    onDiscardDraft = {
                        vm.discardDraft()
                        vm.toast(draftGoneMsg)
                    }
                )

                else -> WorkScreen(
                    vm = vm,
                    expanded = expanded,
                    fold = fold,
                    onPickAnother = { vm.reset() },
                    onGenerate = { startSave() },
                    onExport = { showPageExport = true },
                    onHandwrite = { showHandwrite = true },
                    onOpenFile = { name -> savedMsg(name) },
                    onSettings = { showSettings = true },
                    onAbout = { showAbout = true },
                    onTutorial = { showTutorial = true }
                )
            }

            // 识别 / 打码进行中：底部居中的进度面板（两条进度 + 暂停/停止/继续）
            if (vm.jobActive) JobOverlay(vm)
        }
    }

    if (showSettings) {
        SettingsDialog(
            onClose = { showSettings = false },
            onPickSaveDir = { dirPicker.launch(null) },
            onShowAbout = {
                showSettings = false
                showAbout = true
            },
            onShowLogs = {
                showSettings = false
                showLogs = true
            },
            onOpenTutorial = {
                showSettings = false
                showTutorial = true
            },
            onOpenSample = {
                showSettings = false
                openTutorialSample(ctx, vm)
            }
        )
    }

    if (showAbout) {
        AppInfoDialog(
            onClose = { showAbout = false },
            onShowLogs = {
                showAbout = false
                showLogs = true
            }
        )
    }

    if (showLogs) {
        LogDialog(onClose = { showLogs = false })
    }

    if (showCrashAsk) {
        AlertDialog(
            onDismissRequest = { markCrashAskSeen() },
            title = { Text(T("上次运行崩溃了", "The last session crashed")) },
            text = {
                Text(T("上次运行时遇到了没有处理的错误，日志里留了现场。要现在去看看吗？",
                       "An unhandled error ended the last session. Open the logs to check?"))
            },
            confirmButton = {
                TextButton(onClick = { markCrashAskSeen(); showLogs = true }) {
                    Text(T("查看日志", "View logs"))
                }
            },
            dismissButton = {
                TextButton(onClick = { markCrashAskSeen() }) { Text(T("以后再说", "Later")) }
            }
        )
    }

    // 手里有文件时，返回（含全面屏手势左右滑）先问一句：
    // 继续编辑 / 保存后离开 / 直接离开。以前这里没人接，系统直接退出应用，
    // 用户刚框好、刚打完还没存的东西全丢。
    BackHandler(enabled = vm.stage != Stage.HOME) {
        showLeaveAsk = true
    }

    if (showLeaveAsk) {
        LeaveConfirmDialog(
            stage = vm.stage,
            onStay = { showLeaveAsk = false },
            onSaveAndLeave = if (vm.stage == Stage.DONE) {
                {
                    leaveAfterSave = true
                    showLeaveAsk = false
                    startSave()
                }
            } else null,
            onSaveDraft = if (vm.stage == Stage.MASKING) null else {
                {
                    if (vm.saveDraft()) {
                        finishLeaving()
                        vm.toast(draftSavedMsg)
                    } else {
                        vm.toast(draftFailMsg)
                    }
                }
            },
            onLeave = { finishLeaving() }
        )
    }

    // 启动先自动查一次版本：断网静默跳过，慢的话给一个能关掉的提示。
    // FD 版由 F-Droid 托管更新，整段不执行，也不持有 INTERNET 权限。
    if (!BuildConfig.IS_FDROID) {
        AutoUpdateGate()
    }

    if (showHandwrite) {
        HandwriteDialog(vm = vm, onClose = { showHandwrite = false })
    }

    if (showPageExport) {
        PageExportDialog(
            total = vm.pages.size,
            initial = emptyList(),
            thumb = { p -> vm.thumb(p) },
            onNeedThumb = { p -> vm.ensureThumb(p, 320) },
            onCancel = { showPageExport = false },
            onConfirm = { pages, mode, imageFormat -> beginExport(pages, mode, imageFormat) }
        )
    }

    if (showSaveAsk) {
        SaveTargetDialog(
            onPickDir = { dirPicker.launch(null) },
            onCancel = {
                showSaveAsk = false
                leaveAfterSave = false
            },
            onConfirm = {
                showSaveAsk = false
                if (AppPrefs.saveTreeUri != null) saveToDefaultDir()
                else saver.launch(vm.suggestOutName() to null)
            }
        )
    }

    // 首次安装自动弹一次新手引导：只要 AppPrefs.tutorialDone 还是 false（没看完也没跳过），
    // 就引导一次；与版本号无关，以后升级更新绝不重复弹。手动入口在设置与更多菜单。
    LaunchedEffect(AppPrefs.tutorialDone, showCrashAsk, showSettings, showAbout, showLogs) {
        if (!AppPrefs.tutorialDone && !showCrashAsk && !showSettings && !showAbout && !showLogs) {
            kotlinx.coroutines.delay(1400)
            if (!AppPrefs.tutorialDone && !showCrashAsk && !showSettings && !showAbout && !showLogs) {
                showTutorial = true
            }
        }
    }

    if (showTutorial) {
        TutorialOverlay(
            vm = vm,
            onDone = { showTutorial = false }
        )
    }
}

@Composable
internal fun AppTopBar(onSettings: () -> Unit) {
    Column(
        Modifier
            .fillMaxWidth()
            .background(MaterialTheme.colorScheme.background)
            // 关键：给状态栏让出高度，否则标题会被时间/信号图标压住
            .windowInsetsPadding(WindowInsets.statusBars)
            .padding(start = 16.dp, end = 6.dp, top = 8.dp, bottom = 8.dp)
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                text = T("PDF 隐私打码", "PDF Privacy Masker"),
                fontSize = 19.sp,
                fontWeight = FontWeight.Bold,
                color = MaterialTheme.colorScheme.onBackground
            )
            Spacer(Modifier.width(7.dp))
            GreenTag(T("支持扫描件", "Scans OK"))
            Spacer(Modifier.weight(1f))
            IconButton(
                onClick = onSettings,
                modifier = Modifier.size(46.dp)
            ) {
                Icon(
                    Icons.Filled.Settings,
                    contentDescription = T("设置", "Settings"),
                    tint = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.size(22.dp)
                )
            }
        }
        Text(
            text = T(
                "真马赛克 · 全程本地零上传 · 扫描件自动识别",
                "Real mosaic · 100% on-device · scans read locally"
            ),
            fontSize = 11.5.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(top = 2.dp, bottom = 2.dp)
        )
    }
}

/** 打开 PDF：只接受 application/pdf，只拿单个文件的临时读权限 */
class ActivityResultContractsOpenPdf : ActivityResultContract<Array<String>, Uri?>() {
    override fun createIntent(context: Context, input: Array<String>): Intent =
        Intent(Intent.ACTION_OPEN_DOCUMENT)
            .addCategory(Intent.CATEGORY_OPENABLE)
            .setType("application/pdf")
            .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)

    override fun parseResult(resultCode: Int, intent: Intent?): Uri? =
        if (resultCode == Activity.RESULT_OK) intent?.data else null
}

/** 批量打开 PDF：允许一次选中多份，返回全部 Uri */
class ActivityResultContractsOpenPdfMulti : ActivityResultContract<Array<String>, List<Uri>>() {
    override fun createIntent(context: Context, input: Array<String>): Intent =
        Intent(Intent.ACTION_OPEN_DOCUMENT)
            .addCategory(Intent.CATEGORY_OPENABLE)
            .setType("application/pdf")
            .putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true)
            .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)

    override fun parseResult(resultCode: Int, intent: Intent?): List<Uri> {
        if (resultCode != Activity.RESULT_OK || intent == null) return emptyList()
        val clip = intent.clipData
        if (clip != null && clip.itemCount > 0) {
            return (0 until clip.itemCount).mapNotNull { clip.getItemAt(it).uri }
        }
        return listOfNotNull(intent.data)
    }
}
