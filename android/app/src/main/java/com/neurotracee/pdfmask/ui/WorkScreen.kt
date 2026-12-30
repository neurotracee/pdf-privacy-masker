package com.neurotracee.pdfmask.ui

import android.graphics.Bitmap

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.awaitEachGesture
import androidx.compose.foundation.gestures.awaitFirstDown
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.ui.input.pointer.changedToUpIgnoreConsumed
import kotlinx.coroutines.Job
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.ui.platform.LocalContext
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.KeyboardArrowDown
import androidx.compose.material.icons.filled.KeyboardArrowLeft
import androidx.compose.material.icons.filled.KeyboardArrowRight
import androidx.compose.material.icons.filled.KeyboardArrowUp
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Checkbox
import androidx.compose.material3.CheckboxDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Divider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.produceState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.TransformOrigin
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.clipPath
import androidx.compose.ui.graphics.drawscope.withTransform
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.neurotracee.pdfmask.AppPrefs
import com.neurotracee.pdfmask.AppViewModel
import com.neurotracee.pdfmask.Stage
import com.neurotracee.pdfmask.core.Finding
import com.neurotracee.pdfmask.core.Kind
import com.neurotracee.pdfmask.core.Rect
import com.neurotracee.pdfmask.core.ReplaceBook
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

@Composable
fun WorkScreen(
    vm: AppViewModel,
    expanded: Boolean,
    fold: FoldInfo,
    onPickAnother: () -> Unit,
    onGenerate: () -> Unit,
    onExport: () -> Unit,
    onHandwrite: () -> Unit,
    onOpenFile: (String) -> Unit,
    onSettings: (() -> Unit)? = null,
    onAbout: (() -> Unit)? = null,
    onTutorial: () -> Unit = {},
    initialListOpen: Boolean = false,
    testDragAt: Offset? = null
) {
    var fullPreview by remember { mutableStateOf(false) }
    var editMode by remember(vm.docKey) { mutableStateOf(0) }
    var listOpen by remember { mutableStateOf(initialListOpen) }
    var whiteOpen by remember { mutableStateOf(false) }
    var repOpen by remember { mutableStateOf(false) }
    var styleBarOpen by remember { mutableStateOf(false) }
    var styleBarBackup by remember { mutableStateOf(AppPrefs.maskStyle) }
    // 教程引导：把效果条是否展开同步给教程；教程走到第 5 步（胶囊）或第 7 步（翻页）时收起效果条
    SideEffect { TutGuide.styleBarOpen = styleBarOpen }
    LaunchedEffect(TutGuide.target) {
        if (TutGuide.target == 5 || TutGuide.target == 7) styleBarOpen = false
    }
    var surnameOpen by remember { mutableStateOf(false) }
    var pagePickOpen by remember { mutableStateOf(false) }
    val mainZoom = remember(vm.docKey) { PreviewZoom() }
    LaunchedEffect(vm.docKey, vm.current) { mainZoom.reset() }
    val openFullPreview: () -> Unit = { styleBarOpen = false; fullPreview = true }
    var effectOpen by remember { mutableStateOf(false) }
    var moreOpen by remember { mutableStateOf(false) }
    var pendingOpen by remember { mutableStateOf(false) }
    var infoOpen by remember { mutableStateOf(false) }
    val hinge = if (fold.separating && fold.vertical) fold.hingeWidthDp.dp else 0.dp

    BoxWithConstraints(Modifier.fillMaxSize()) {
        Column(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
            // 顶栏：返回 · 文件名/扫描标签/统计 · 按页导出 · 更多
            Row(
                Modifier.fillMaxWidth().height(58.dp).padding(start = 4.dp, end = 6.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                IconButton(onClick = onPickAnother, modifier = Modifier.size(40.dp)) {
                    Icon(Icons.Filled.ArrowBack, T("换一个文件", "Change file"),
                        modifier = Modifier.size(22.dp), tint = MaterialTheme.colorScheme.onSurface)
                }
                Column(Modifier.weight(1f).clickable { infoOpen = true }.padding(horizontal = 4.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text(vm.docName, fontSize = 15.5.sp, fontWeight = FontWeight.SemiBold,
                            maxLines = 1, overflow = TextOverflow.Ellipsis,
                            color = MaterialTheme.colorScheme.onSurface,
                            modifier = Modifier.weight(1f, fill = false))
                        if (vm.ocrPages > 0) {
                            Spacer(Modifier.width(6.dp))
                            Surface(shape = RoundedCornerShape(6.dp), color = MaterialTheme.colorScheme.primary.copy(alpha = 0.12f)) {
                                Text(T("扫描件", "Scanned"), fontSize = 10.5.sp, fontWeight = FontWeight.SemiBold,
                                    color = MaterialTheme.colorScheme.primary,
                                    modifier = Modifier.padding(horizontal = 6.dp, vertical = 2.dp))
                            }
                        }
                    }
                    Text(
                        T("${vm.pages.size} 页 · 识别 ${vm.findings.size} 处 · 已选 ${vm.selected.size} 处",
                          "${vm.pages.size} pages · ${vm.findings.size} found · ${vm.selected.size} selected"),
                        fontSize = 11.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                }
                if (vm.stage == Stage.READY) {
                    TextButton(onClick = onExport, enabled = vm.pages.isNotEmpty(),
                        contentPadding = PaddingValues(horizontal = 8.dp, vertical = 4.dp)) {
                        Text(T("按页导出", "Export"), fontSize = 13.sp, fontWeight = FontWeight.SemiBold,
                            color = MaterialTheme.colorScheme.primary)
                    }
                }
                if (onSettings != null) {
                    IconButton(onClick = { onSettings.invoke() }, modifier = Modifier.size(36.dp)) {
                        Icon(Icons.Filled.Settings, T("设置", "Settings"), modifier = Modifier.size(20.dp),
                            tint = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
                IconButton(onClick = { moreOpen = true }, modifier = Modifier.size(38.dp)) {
                    Text("⋮", fontSize = 24.sp, fontWeight = FontWeight.Bold,
                        color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
            Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.35f))
            BatchStrip(vm)
            if (vm.pendingAsk.isNotEmpty()) {
                Row(
                    Modifier.fillMaxWidth().padding(start = 12.dp, end = 12.dp, top = 8.dp)
                        .clip(RoundedCornerShape(12.dp))
                        .background(Color(0xFFFFF5E1))
                        .clickable { pendingOpen = true }
                        .padding(start = 11.dp, end = 6.dp, top = 5.dp, bottom = 5.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Box(Modifier.size(8.dp).clip(CircleShape).background(Color(0xFFD97706)))
                    Spacer(Modifier.width(8.dp))
                    Text(
                        T("${vm.pendingAsk.size} 处待确认 · 默认暂不打码",
                          "${vm.pendingAsk.size} to confirm · unmasked by default"),
                        fontSize = 12.5.sp, color = Color(0xFF92400E),
                        modifier = Modifier.weight(1f), maxLines = 1, overflow = TextOverflow.Ellipsis
                    )
                    Surface(shape = RoundedCornerShape(7.dp), color = Color(0xFFFFE4B5)) {
                        Text(T("去处理", "Review"), fontSize = 12.sp, fontWeight = FontWeight.SemiBold,
                            color = Color(0xFF92400E),
                            modifier = Modifier.clickable { pendingOpen = true }
                                .padding(horizontal = 9.dp, vertical = 5.dp))
                    }
                }
            }
            // 设置胶囊（HTML .set-chip）：圆点 / 姓氏 / 白名单 / 替换，图标 14dp + 统一居中放大 chevDown 14dp
            val styleActive = styleBarOpen
            val surnameOn = vm.effectiveNameFull(vm.current)
            val whiteCnt = vm.docWhite.size + AppPrefs.whiteGlobal.size
            val repMode = vm.replaceMode()
            Row(
                Modifier.fillMaxWidth().horizontalScroll(rememberScrollState())
                    .padding(horizontal = 12.dp, vertical = 8.dp),
                horizontalArrangement = Arrangement.spacedBy(6.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                SetChip("style", StyleLabel(AppPrefs.maskStyle), 0, styleActive, highlight = TutGuide.target == 5) {
                    if (!styleBarOpen) styleBarBackup = AppPrefs.maskStyle
                    styleBarOpen = !styleBarOpen
                }
                SetChip("user", T(if (surnameOn) "姓氏已遮" else "保留姓氏", if (surnameOn) "Surname masked" else "Keep surname"), 0, surnameOn) {
                    styleBarOpen = false
                    surnameOpen = true
                }
                SetChip("shield", T("白名单", "Whitelist"), whiteCnt, whiteCnt > 0) {
                    styleBarOpen = false
                    whiteOpen = true
                }
                SetChip(
                    "swap",
                    if (repMode == ReplaceBook.MODE_PLACEHOLDER) T("占位符", "Placeholder") else T("替换", "Replace"),
                    vm.docReplaceMap.size,
                    vm.docReplaceMap.isNotEmpty() || repMode != ReplaceBook.MODE_OFF
                ) {
                    styleBarOpen = false
                    repOpen = true
                }
            }
            if (surnameOpen) SurnameSheet(vm) { surnameOpen = false }
            if (pagePickOpen) PagePickDialog(vm) { pagePickOpen = false }
            if (whiteOpen) WhiteDialog(vm) { whiteOpen = false }
            if (repOpen) ReplaceDialog(vm) { repOpen = false }

            // 画布：悬浮 OCR 信息胶囊、四角括号全屏钮、缩放条、底部工具坞与 OPPO 圆标条
            Box(Modifier.weight(1f).fillMaxWidth()) {
                PreviewPane(
                    vm, Modifier.fillMaxSize(), editMode,
                    onExpand = openFullPreview, testDragAt = testDragAt,
                    zoomState = mainZoom, padTop = 56.dp, padBottom = if (styleBarOpen) 188.dp else 72.dp
                )
                if (editMode == 1 || editMode == 2) {
                    Surface(
                        modifier = Modifier.align(Alignment.TopCenter).padding(top = 50.dp),
                        shape = RoundedCornerShape(999.dp),
                        color = Color(0xFFEBF2FF),
                        border = BorderStroke(1.dp, Color(0xFFC7DAFF))
                    ) {
                        Text(
                            if (editMode == 1) T("框选模式 · 拖动要打码的区域", "Box mode · drag to mark")
                            else T("橡皮模式 · 拖动恢复误框处", "Erase mode · drag to restore"),
                            fontSize = 11.5.sp, color = Color(0xFF1D4ED8),
                            modifier = Modifier.padding(horizontal = 12.dp, vertical = 5.dp)
                        )
                    }
                }
                // 左上：OCR 本机识别 meta-pill（高30） + 独立 info 32x32 小方钮
                Row(
                    modifier = Modifier.align(Alignment.TopStart).padding(start = 12.dp, top = 10.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Surface(
                        shape = RoundedCornerShape(9.dp),
                        color = MaterialTheme.colorScheme.surface.copy(alpha = 0.95f),
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline.copy(alpha = 0.4f)),
                        modifier = Modifier.height(30.dp)
                    ) {
                        Row(Modifier.padding(horizontal = 10.dp), verticalAlignment = Alignment.CenterVertically) {
                            Text("OCR", fontSize = 11.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.width(4.dp))
                            Text(T("本机识别", "On-device"), fontSize = 11.5.sp, fontWeight = FontWeight.SemiBold, color = MaterialTheme.colorScheme.onSurface)
                        }
                    }
                    Surface(
                        onClick = { infoOpen = true },
                        shape = RoundedCornerShape(10.dp),
                        color = MaterialTheme.colorScheme.surface.copy(alpha = 0.95f),
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline.copy(alpha = 0.4f)),
                        modifier = Modifier.size(32.dp)
                    ) {
                        Box(contentAlignment = Alignment.Center) {
                            WbSvg("info", Modifier.size(16.dp), MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                }
                // 右上：32x32 四角括号全屏钮（HTML expand SVG，不再用字符 ⤢）
                Surface(
                    onClick = openFullPreview,
                    modifier = Modifier.align(Alignment.TopEnd).padding(end = 12.dp, top = 10.dp).size(32.dp),
                    shape = RoundedCornerShape(10.dp),
                    color = MaterialTheme.colorScheme.surface.copy(alpha = 0.95f),
                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline.copy(alpha = 0.4f))
                ) {
                    Box(contentAlignment = Alignment.Center) {
                        WbSvg("expand", Modifier.size(16.dp), MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }

                // 右侧垂直缩放条：+ / 百分比（点按复位） / −，宽 34 圆角 11
                Surface(
                    modifier = Modifier.align(Alignment.CenterEnd).padding(end = 10.dp).offset(y = (-24).dp).width(34.dp),
                    shape = RoundedCornerShape(11.dp),
                    color = MaterialTheme.colorScheme.surface.copy(alpha = 0.96f),
                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline.copy(alpha = 0.4f)),
                    shadowElevation = 3.dp
                ) {
                    Column(horizontalAlignment = Alignment.CenterHorizontally) {
                        Box(
                            Modifier.size(width = 34.dp, height = 32.dp).clickable { mainZoom.step(1.25f) },
                            contentAlignment = Alignment.Center
                        ) { WbSvg("plus", Modifier.size(15.dp), MaterialTheme.colorScheme.onSurface) }
                        Box(Modifier.fillMaxWidth().height(1.dp).background(MaterialTheme.colorScheme.outline.copy(alpha = 0.25f)))
                        Text(
                            "${(mainZoom.zoom * 100).roundToInt()}%",
                            fontSize = 10.sp, color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.fillMaxWidth().clickable { mainZoom.reset() }.padding(vertical = 6.dp),
                            textAlign = androidx.compose.ui.text.style.TextAlign.Center
                        )
                        Box(Modifier.fillMaxWidth().height(1.dp).background(MaterialTheme.colorScheme.outline.copy(alpha = 0.25f)))
                        Box(
                            Modifier.size(width = 34.dp, height = 32.dp).clickable { mainZoom.step(0.8f) },
                            contentAlignment = Alignment.Center
                        ) { WbSvg("minus", Modifier.size(15.dp), MaterialTheme.colorScheme.onSurface) }
                    }
                }

                if (styleBarOpen) {
                    OppoEffectBar(
                        current = AppPrefs.maskStyle,
                        onPick = { AppPrefs.updateMaskStyle(it) },
                        onCancel = { AppPrefs.updateMaskStyle(styleBarBackup); styleBarOpen = false },
                        onDone = { styleBarOpen = false },
                        highlightStyle = if (TutGuide.target == 6) TutGuide.stylePick else "",
                        modifier = Modifier.align(Alignment.BottomCenter)
                            .padding(bottom = 64.dp, start = 12.dp, end = 12.dp)
                    )
                }
                WorkbenchToolDock(
                    vm = vm, editMode = editMode, onMode = { editMode = it },
                    modifier = Modifier.align(Alignment.BottomCenter).padding(bottom = 10.dp)
                )
            }
            // 翻页条：页览 / chevL + 页码胶囊 + chevR / fit 适应（可点复位）
            Row(
                Modifier.fillMaxWidth().height(44.dp).background(MaterialTheme.colorScheme.surface).padding(horizontal = 12.dp),
                verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Row(Modifier.clip(RoundedCornerShape(9.dp)).clickable { pagePickOpen = true }.padding(horizontal = 4.dp, vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                    WbSvg("grid", Modifier.size(15.dp), MaterialTheme.colorScheme.onSurfaceVariant)
                    Spacer(Modifier.width(5.dp))
                    Text(T("页览", "Pages"), fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(2.dp)) {
                    Box(
                        Modifier.size(34.dp).clip(RoundedCornerShape(9.dp))
                            .clickable(enabled = vm.current > 0) { vm.goPage(vm.current - 1) },
                        contentAlignment = Alignment.Center
                    ) {
                        WbSvg("chevL", Modifier.size(18.dp),
                            if (vm.current > 0) MaterialTheme.colorScheme.onSurface else MaterialTheme.colorScheme.outline)
                    }
                    Surface(onClick = { pagePickOpen = true }, shape = RoundedCornerShape(9.dp), color = MaterialTheme.colorScheme.surfaceVariant) {
                        Text("${vm.current + 1} / ${vm.pages.size}", fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold,
                            color = MaterialTheme.colorScheme.onSurface, modifier = Modifier.widthIn(min = 66.dp).padding(horizontal = 10.dp, vertical = 5.dp),
                            textAlign = androidx.compose.ui.text.style.TextAlign.Center)
                    }
                    Box(
                        Modifier.size(34.dp).tutRing(TutGuide.target == 7).clip(RoundedCornerShape(9.dp))
                            .clickable(enabled = vm.current < vm.pages.size - 1) { vm.goPage(vm.current + 1) },
                        contentAlignment = Alignment.Center
                    ) {
                        WbSvg("chevR", Modifier.size(18.dp),
                            if (vm.current < vm.pages.size - 1) MaterialTheme.colorScheme.onSurface else MaterialTheme.colorScheme.outline)
                    }
                }
                Row(
                    Modifier.clip(RoundedCornerShape(9.dp)).clickable { mainZoom.reset() }.padding(horizontal = 6.dp, vertical = 6.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    WbSvg("fit", Modifier.size(15.dp), MaterialTheme.colorScheme.onSurfaceVariant)
                    Spacer(Modifier.width(4.dp))
                    Text(T("适应", "Fit"), fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
            Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.3f))
            // 识别结果折叠条
            Row(
                Modifier.fillMaxWidth().height(48.dp).padding(horizontal = 12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Row(Modifier.weight(1f).clickable { listOpen = true }, verticalAlignment = Alignment.CenterVertically) {
                    Text("▤", fontSize = 16.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    Spacer(Modifier.width(7.dp))
                    Text(T("识别结果", "Findings"), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = MaterialTheme.colorScheme.onSurface)
                    Spacer(Modifier.width(7.dp))
                    Text(T("${vm.findings.size} 处 · 已选 ${vm.selected.size}", "${vm.findings.size} · ${vm.selected.size} selected"),
                        fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1, overflow = TextOverflow.Ellipsis)
                    Spacer(Modifier.width(4.dp))
                    Text("⌃", fontSize = 14.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                TextButton(onClick = { val all = vm.selected.size == vm.findings.size; vm.selectAll(!all) }, enabled = vm.findings.isNotEmpty(),
                    contentPadding = PaddingValues(horizontal = 6.dp, vertical = 2.dp)) {
                    Text(if (vm.selected.size == vm.findings.size && vm.findings.isNotEmpty()) T("全不选", "None") else T("全选", "All"), fontSize = 12.5.sp)
                }
            }
            Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.35f))
            // 底部主操作条
            Row(
                Modifier.fillMaxWidth().navigationBarsPadding().padding(horizontal = 14.dp, vertical = 10.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Column(Modifier.weight(1f)) {
                    Text(T("已选 ${vm.selected.size}", "${vm.selected.size} selected"), fontSize = 13.sp, fontWeight = FontWeight.SemiBold,
                        color = MaterialTheme.colorScheme.onSurface)
                    val pagesHit = vm.findings.count { it.id in vm.selected && it.page == vm.current }
                    Text(T("共 ${vm.findings.size} · ${vm.pages.size} 页", "${vm.findings.size} total · ${vm.pages.size} pages"),
                        fontSize = 10.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                Button(
                    onClick = onGenerate,
                    enabled = vm.selected.isNotEmpty() && vm.stage == Stage.READY,
                    shape = RoundedCornerShape(12.dp),
                    contentPadding = PaddingValues(horizontal = 18.dp, vertical = 10.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.primary)
                ) {
                    Text(T("生成打码 PDF", "Mask PDF"), fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = Color.White)
                }
            }
        }
        if (vm.stage == Stage.DONE) DoneDialog(vm) { onOpenFile(vm.savedName) }
        if (fullPreview) FullPreviewDialog(vm = vm, editMode = editMode, onEditMode = { editMode = it }) { fullPreview = false }
        if (effectOpen) EffectPreviewDialog(vm) { effectOpen = false; vm.clearEffectPreview() }
        if (listOpen) FindingOverlay(vm = vm, open = listOpen, panelHeight = maxHeight * 0.68f, onClose = { listOpen = false })
        if (pendingOpen) PendingAskDialog(vm) { pendingOpen = false }
        if (infoOpen) InfoDialog(vm) { infoOpen = false }
        if (moreOpen) {
            MoreSheet(
                vm = vm,
                onDismiss = { moreOpen = false },
                onHandwrite = { moreOpen = false; onHandwrite() },
                onEffect = { moreOpen = false; vm.loadEffectPreview(); effectOpen = true },
                onTutorial = { moreOpen = false; onTutorial() }
            )
        }
    }
}

/** HTML .set-chip：高 32、圆角 999、水平 padding 10、左 14dp 图标、可选数量蓝角标、右 14dp chevDown */
@Composable
private fun SetChip(icon: String, label: String, count: Int, active: Boolean, highlight: Boolean = false, onClick: () -> Unit) {
    val fg = if (active) Color(0xFF1D4ED8) else MaterialTheme.colorScheme.onSurface
    Surface(
        onClick = onClick,
        modifier = Modifier.tutRing(highlight),
        shape = RoundedCornerShape(999.dp),
        color = if (active) Color(0xFFEBF2FF) else MaterialTheme.colorScheme.surface,
        border = BorderStroke(1.dp, if (active) Color(0xFFC7DAFF) else MaterialTheme.colorScheme.outlineVariant.copy(alpha = 0.55f))
    ) {
        Row(
            Modifier.height(32.dp).padding(horizontal = 10.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            WbSvg(icon, Modifier.size(14.dp), if (active) Color(0xFF1D4ED8) else MaterialTheme.colorScheme.onSurfaceVariant)
            Text(label, fontSize = 12.sp, fontWeight = FontWeight.Medium, color = fg, maxLines = 1)
            if (count > 0) {
                Box(
                    Modifier.height(17.dp).widthIn(min = 17.dp).background(Color(0xFF2563EB), CircleShape).padding(horizontal = 4.dp),
                    contentAlignment = Alignment.Center
                ) {
                    Text("$count", fontSize = 10.5.sp, lineHeight = 12.sp, color = Color.White, maxLines = 1)
                }
            }
            WbSvg("chevDown", Modifier.size(14.dp), if (active) Color(0xFF1D4ED8) else MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}

/** 姓氏胶囊点击后的底部设置弹层（对齐 HTML 姓氏面板：开关 + 本文档/仅本页/全局 + 完成） */
@Composable
private fun SurnameSheet(vm: AppViewModel, onClose: () -> Unit) {
    var on by remember(vm.current) { mutableStateOf(vm.effectiveNameFull(vm.current)) }
    var scope by remember(vm.surnameScope) { mutableStateOf(vm.surnameScope) }
    Dialog(onDismissRequest = onClose, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Box(Modifier.fillMaxSize().background(Color(0x55000000)).clickable { onClose() }, contentAlignment = Alignment.BottomCenter) {
            Surface(
                modifier = Modifier.fillMaxWidth().clickable { }.navigationBarsPadding(),
                shape = RoundedCornerShape(topStart = 20.dp, topEnd = 20.dp),
                color = MaterialTheme.colorScheme.surface
            ) {
                Column(Modifier.padding(horizontal = 18.dp, vertical = 16.dp)) {
                    Text(T("姓名与姓氏打码", "Name & surname masking"), fontSize = 16.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(4.dp))
                    Text(T("设置姓名中姓氏的遮盖方式与生效范围", "Choose how and where the surname is masked"),
                        fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    Spacer(Modifier.height(12.dp))
                    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text(T("姓氏也打码", "Mask surname too"), fontSize = 13.5.sp, fontWeight = FontWeight.SemiBold)
                            Text(T("开启后姓名整段覆盖；关闭时默认只遮名字", "Cover the full name when on; only given name when off"),
                                fontSize = 11.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                        Switch(checked = on, onCheckedChange = {
                            on = it
                            vm.updateNameFull(it, scope)
                        })
                    }
                    Spacer(Modifier.height(10.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        val scopes = listOf("doc" to T("本文档", "This document"), "page" to T("仅本页", "This page only"), "global" to T("全局", "Global"))
                        for ((key, label) in scopes) {
                            val active = scope == key
                            Surface(
                                onClick = { scope = key; vm.updateNameFull(on, key) },
                                shape = RoundedCornerShape(999.dp),
                                color = if (active) Color(0xFFEBF2FF) else MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.5f),
                                border = BorderStroke(1.dp, if (active) Color(0xFFC7DAFF) else Color.Transparent),
                                modifier = Modifier.weight(1f)
                            ) {
                                Text(label, fontSize = 12.5.sp, textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                                    color = if (active) Color(0xFF1D4ED8) else MaterialTheme.colorScheme.onSurface,
                                    modifier = Modifier.padding(vertical = 8.dp))
                            }
                        }
                    }
                    Spacer(Modifier.height(14.dp))
                    Button(
                        onClick = onClose,
                        modifier = Modifier.fillMaxWidth(),
                        shape = RoundedCornerShape(12.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.primary)
                    ) { Text(T("完成", "Done"), color = Color.White) }
                }
            }
        }
    }
}

/** 页览 / 页码块点击：页号网格直接跳页（不混进识别结果清单） */
@Composable
private fun PagePickDialog(vm: AppViewModel, onClose: () -> Unit) {
    Dialog(onDismissRequest = onClose) {
        Surface(shape = RoundedCornerShape(18.dp), color = MaterialTheme.colorScheme.surface) {
            Column(Modifier.widthIn(max = 340.dp).padding(16.dp)) {
                Text(T("跳转到第几页", "Jump to page"), fontSize = 15.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.height(10.dp))
                Column(Modifier.heightIn(max = 360.dp).verticalScroll(rememberScrollState())) {
                    vm.pages.indices.chunked(6).forEach { row ->
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                            for (i in row) {
                                Surface(
                                    onClick = { vm.goPage(i); onClose() },
                                    shape = RoundedCornerShape(8.dp),
                                    color = if (i == vm.current) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.surfaceVariant,
                                    modifier = Modifier.weight(1f).height(34.dp)
                                ) {
                                    Box(contentAlignment = Alignment.Center) {
                                        Text("${i + 1}", fontSize = 12.sp,
                                            color = if (i == vm.current) Color.White else MaterialTheme.colorScheme.onSurface)
                                    }
                                }
                            }
                            repeat(6 - row.size) { Spacer(Modifier.weight(1f)) }
                        }
                        Spacer(Modifier.height(6.dp))
                    }
                }
            }
        }
    }
}

@Composable
private fun PendingAskDialog(vm: AppViewModel, onClose: () -> Unit) {
    var rememberAsk by remember { mutableStateOf(false) }
    Dialog(onDismissRequest = onClose, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Box(Modifier.fillMaxSize().padding(16.dp), contentAlignment = Alignment.BottomCenter) {
            Surface(shape = RoundedCornerShape(20.dp), color = MaterialTheme.colorScheme.surface, shadowElevation = 12.dp) {
                Column(Modifier.fillMaxWidth().padding(18.dp)) {
                    Text(T("待确认 ${vm.pendingAsk.size} 处", "${vm.pendingAsk.size} to confirm"), fontSize = 17.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(4.dp))
                    Text(T("这些默认暂不打码（建议打码），可以整份、仅本页处理，或保持原样。", "These are left unmasked by default. Mask all, only this page, or keep them as-is."),
                        fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    Spacer(Modifier.height(12.dp))
                    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                        Checkbox(rememberAsk, { rememberAsk = it }, modifier = Modifier.size(32.dp))
                        Text(T("记住这次选择", "Remember this choice"), fontSize = 12.5.sp)
                    }
                    Spacer(Modifier.height(10.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(onClick = { vm.askResolve("all", rememberAsk); onClose() }, modifier = Modifier.weight(1f), shape = RoundedCornerShape(10.dp)) { Text(T("全部打码", "Mask all")) }
                        TextButton(onClick = { vm.askResolve("page", rememberAsk); onClose() }, modifier = Modifier.weight(1f)) { Text(T("仅本页", "This page")) }
                        TextButton(onClick = { vm.askResolve("skip", rememberAsk); onClose() }, modifier = Modifier.weight(1f)) { Text(T("先不打", "Keep")) }
                    }
                }
            }
        }
    }
}

@Composable
private fun InfoDialog(vm: AppViewModel, onClose: () -> Unit) {
    Dialog(onDismissRequest = onClose, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Box(Modifier.fillMaxSize().padding(16.dp), contentAlignment = Alignment.BottomCenter) {
            Surface(shape = RoundedCornerShape(22.dp), color = MaterialTheme.colorScheme.surface, shadowElevation = 12.dp) {
                Column(Modifier.fillMaxWidth().padding(18.dp)) {
                    Text(vm.docName, fontSize = 17.sp, fontWeight = FontWeight.Bold, maxLines = 1, overflow = TextOverflow.Ellipsis)
                    Spacer(Modifier.height(6.dp))
                    Text(T("${vm.pages.size} 页 · 识别 ${vm.findings.size} 处 · 已选 ${vm.selected.size} 处", "${vm.pages.size} pages · ${vm.findings.size} found · ${vm.selected.size} selected"),
                        fontSize = 12.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    if (vm.ocrStats.isNotBlank()) { Spacer(Modifier.height(4.dp)); Text("OCR: ${vm.ocrStats}", fontSize = 11.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant) }
                    Spacer(Modifier.height(12.dp))
                    Button(onClick = onClose, modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(10.dp)) { Text(T("知道了", "Got it")) }
                }
            }
        }
    }
}

@Composable
private fun MoreSheet(
    vm: AppViewModel,
    onDismiss: () -> Unit,
    onHandwrite: () -> Unit,
    onEffect: () -> Unit,
    onTutorial: () -> Unit
) {
    val msgReset = T("已恢复到初始状态", "Back to the initial state")
    val msgAlready = T("当前就是初始状态", "Already at the initial state")
    Dialog(onDismissRequest = onDismiss, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Box(Modifier.fillMaxSize().clickable(onClick = onDismiss), contentAlignment = Alignment.BottomCenter) {
            Surface(
                modifier = Modifier.fillMaxWidth().clickable(enabled = false) {},
                shape = RoundedCornerShape(topStart = 22.dp, topEnd = 22.dp),
                color = MaterialTheme.colorScheme.surface, shadowElevation = 16.dp
            ) {
                Column(Modifier.navigationBarsPadding().verticalScroll(rememberScrollState()).padding(horizontal = 18.dp, vertical = 12.dp)) {
                    Box(Modifier.align(Alignment.CenterHorizontally).width(36.dp).height(4.dp).clip(RoundedCornerShape(99.dp))
                        .background(MaterialTheme.colorScheme.outline.copy(alpha = 0.4f)))
                    Spacer(Modifier.height(10.dp))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text(T("更多", "More"), fontSize = 20.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
                        IconButton(onClick = onDismiss, modifier = Modifier.size(34.dp)) {
                            Icon(Icons.Filled.Close, T("关闭", "Close"), modifier = Modifier.size(20.dp),
                                tint = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                    Spacer(Modifier.height(6.dp))
                    // 按图5精简：只保留 查看效果 / 手写体增强（实验）+ 新增 新手教程与手势，重置项放分隔线下方
                    MoreRow(T("查看效果", "Preview result"), T("渲染打码后的真实成品效果", "Render the real masked result"),
                        icon = "eye") { onEffect() }
                    MoreRow(T("手写体增强", "Handwriting"), T("下载小模型补扫手写内容", "Download the small model to scan handwriting"),
                        icon = "pencil", badge = T("实验", "Beta")) { onHandwrite() }
                    MoreRow(T("新手教程与手势", "Gesture tutorial"), T("带手形演示的分步跟做，可单步跳过", "Step-by-step hand demo, skippable per step"),
                        icon = "hand") { onTutorial() }
                    Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.25f), modifier = Modifier.padding(vertical = 6.dp))
                    MoreRow(T("重置到初始状态", "Reset to initial"), T("清除手动框与擦除，恢复全选", "Clear manual boxes and erasures, re-select all"),
                        icon = "undo", danger = true) {
                        val changed = vm.restoreDefaults(); vm.toast(if (changed) msgReset else msgAlready); onDismiss()
                    }
                    Spacer(Modifier.height(6.dp))
                }
            }
        }
    }
}

@Composable
private fun MoreRow(
    title: String,
    sub: String,
    icon: String,
    badge: String? = null,
    danger: Boolean = false,
    onClick: () -> Unit
) {
    val accent = if (danger) Color(0xFFDC2626) else Color(0xFF2563EB)
    Row(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp)).clickable(onClick = onClick).padding(horizontal = 2.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Box(
            Modifier.size(48.dp).clip(RoundedCornerShape(14.dp))
                .background(if (danger) Color(0xFFFEF2F2) else Color(0xFFEBF2FF)),
            contentAlignment = Alignment.Center
        ) {
            WbSvg(icon, Modifier.size(22.dp), accent)
        }
        Spacer(Modifier.width(14.dp))
        Column(Modifier.weight(1f)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(title, fontSize = 15.5.sp, fontWeight = FontWeight.Bold,
                    color = if (danger) Color(0xFFDC2626) else MaterialTheme.colorScheme.onSurface)
                if (badge != null) {
                    Spacer(Modifier.width(8.dp))
                    Surface(shape = RoundedCornerShape(6.dp), color = MaterialTheme.colorScheme.surfaceVariant) {
                        Text(badge, fontSize = 11.sp, fontWeight = FontWeight.Medium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.padding(horizontal = 7.dp, vertical = 2.dp))
                    }
                }
            }
            Spacer(Modifier.height(3.dp))
            Text(sub, fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        Spacer(Modifier.width(8.dp))
        WbSvg("chevR", Modifier.size(16.dp), MaterialTheme.colorScheme.outline)
    }
}

@Composable
private fun DocHeader(vm: AppViewModel, onPickAnother: () -> Unit, onExport: () -> Unit, onHandwrite: () -> Unit) {
    Row(
        Modifier
            .fillMaxWidth()
            .padding(horizontal = 8.dp, vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        IconButton(onClick = onPickAnother, modifier = Modifier.size(36.dp)) {
            Icon(
                Icons.Filled.ArrowBack, T("换一个文件", "Change file"),
                modifier = Modifier.size(20.dp),
                tint = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        Column(Modifier.weight(1f)) {
            Text(
                vm.docName,
                fontSize = 13.5.sp,
                fontWeight = FontWeight.Medium,
                maxLines = 1,
                color = MaterialTheme.colorScheme.onBackground
            )
            Text(
                // 一处都没检出来、但 OCR 确实跑过时，把体检数字直接摆在这行灰字里：
                // 「渲染 8 页 · 检测框 0 个」和「检测框 120 个 · 认出 0 行」是两种完全
                // 不同的故障，截个图就够定位，不用再让用户配合抓日志。
                if (vm.findings.isEmpty() && vm.ocrStats.isNotBlank()) {
                    T(
                        "${vm.pages.size} 页 · 识别到 0 处 · OCR：${vm.ocrStats}",
                        "${vm.pages.size} pages · 0 found · OCR: ${vm.ocrStats}"
                    )
                } else {
                    T(
                        "${vm.pages.size} 页 · 识别到 ${vm.findings.size} 处 · 已选 ${vm.selected.size} 处",
                        "${vm.pages.size} pages · ${vm.findings.size} found · ${vm.selected.size} selected"
                    )
                },
                fontSize = 11.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        // 按页导出：只在可编辑（识别完成、没在跑任务）时出现，
        // 打码进行中/完成弹窗时没有意义，也别让人点出并发任务
        if (vm.stage == Stage.READY) {
            TextButton(
                onClick = onHandwrite,
                enabled = vm.pages.isNotEmpty() && !vm.jobActive,
                contentPadding = PaddingValues(horizontal = 8.dp, vertical = 4.dp)
            ) {
                Text(T("手写增强", "Handwriting"), fontSize = 12.5.sp)
            }
            TextButton(
                onClick = onExport,
                enabled = vm.pages.isNotEmpty(),
                contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp)
            ) {
                Text(T("按页导出", "Export"), fontSize = 12.5.sp)
            }
        }
    }
}

/** 批量导入后的「本批 N 份」列表：一份一段，点任一项切到那份处理/导出 */
@Composable
private fun BatchStrip(vm: AppViewModel) {
    val items = vm.batchItems
    if (items.size < 2) return
    val busy = vm.stage == Stage.LOADING || vm.stage == Stage.MASKING
    Column(
        Modifier
            .fillMaxWidth()
            .padding(horizontal = 10.dp)
            .padding(bottom = 5.dp)
            .clip(RoundedCornerShape(8.dp))
            .background(MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.45f))
            .padding(horizontal = 8.dp, vertical = 4.dp)
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Icon(
                Icons.Filled.Info, contentDescription = null,
                modifier = Modifier.size(12.dp),
                tint = MaterialTheme.colorScheme.onSurfaceVariant
            )
            Spacer(Modifier.width(4.dp))
            Text(
                T(
                    "本批 ${items.size} 份（已完成 ${vm.batchDone}）· 点一项切换",
                    "Batch of ${items.size} (${vm.batchDone} done) · tap to switch"
                ),
                fontSize = 11.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        Spacer(Modifier.height(3.dp))
        Row(
            Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            items.forEachIndexed { i, it ->
                val cur = i == vm.batchActive
                val state = when {
                    !it.done -> T("待识别", "pending")
                    it.ok -> "✓ ${it.count} " + T("处", "")
                    else -> "✕"
                }
                Row(
                    Modifier
                        .clip(RoundedCornerShape(6.dp))
                        .background(
                            if (cur) MaterialTheme.colorScheme.primary.copy(alpha = 0.16f)
                            else MaterialTheme.colorScheme.surface
                        )
                        .clickable(enabled = !cur && it.done && !busy) { vm.switchBatch(i) }
                        .padding(horizontal = 6.dp, vertical = 3.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text(
                        it.name,
                        fontSize = 11.sp,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                        color = if (cur) MaterialTheme.colorScheme.primary
                        else MaterialTheme.colorScheme.onSurface,
                        modifier = Modifier.widthIn(max = 120.dp)
                    )
                    Spacer(Modifier.width(4.dp))
                    Text(
                        state,
                        fontSize = 10.5.sp,
                        color = when {
                            it.done && !it.ok -> MaterialTheme.colorScheme.error
                            cur -> MaterialTheme.colorScheme.primary
                            else -> MaterialTheme.colorScheme.onSurfaceVariant
                        }
                    )
                }
            }
        }
    }
}

/** 顶部精简提示：告诉用户能拖、能双击取消，省得自己摸索 */
@Composable
private fun WorkHintBar(editMode: Int = 0) {
    Row(
        Modifier
            .fillMaxWidth()
            .padding(horizontal = 12.dp)
            .padding(bottom = 7.dp)
            .clip(RoundedCornerShape(8.dp))
            .background(MaterialTheme.colorScheme.primary.copy(alpha = 0.07f))
            .padding(horizontal = 10.dp, vertical = 5.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(
            Icons.Filled.Info,
            contentDescription = null,
            modifier = Modifier.size(13.dp),
            tint = MaterialTheme.colorScheme.primary
        )
        Spacer(Modifier.width(6.dp))
        Text(
            if (editMode == 2) T(
                "橡皮擦：长按拖过要恢复的那一小块 · 只恢复划过的范围 · 撤销请用上方「撤销」按钮",
                "Eraser: long-press and drag over the area to restore · only that patch comes back · use Undo above"
            ) else if (editMode == 1) T(
                "手动框选：长按拖动画框 · 双指拖动/缩放页面 · 双击取消这处打码",
                "Box: long-press to draw · two fingers to drag/zoom the page · double-tap to toggle a mask"
            ) else T(
                "双指拖动 = 移动页面，双指捏合 = 放大缩小 · 长按拖动画框 · 双击取消 · 全屏点上方按钮",
                "Two fingers = move the page, pinch = zoom · long-press to box · double-tap to toggle · Full screen button above"
            ),
            fontSize = 11.5.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
    }
}

/** 浮层宿主：独立成函数，避免外层 ColumnScope 的 AnimatedVisibility 重载抢占解析 */
@Composable
private fun FindingOverlay(
    vm: AppViewModel,
    open: Boolean,
    panelHeight: Dp,
    onClose: () -> Unit
) {
    Box(Modifier.fillMaxSize()) {
        AnimatedVisibility(
            visible = open,
            enter = slideInVertically(tween(200)) { it } + fadeIn(tween(200)),
            exit = slideOutVertically(tween(160)) { it } + fadeOut(tween(160)),
            modifier = Modifier
                .align(Alignment.BottomCenter)
                .padding(bottom = 48.dp)
        ) {
            FindingPanel(vm, height = panelHeight, onClose = onClose)
        }
    }
}

/** 底部折叠条：平时只占 48dp，把屏幕让给预览；点一下展开识别结果 */
@Composable
private fun CollapseBar(vm: AppViewModel, open: Boolean, onToggle: () -> Unit) {
    Surface(color = MaterialTheme.colorScheme.surface, shadowElevation = 4.dp) {
        Row(
            Modifier
                .fillMaxWidth()
                .height(48.dp)
                .clickable { onToggle() }
                .padding(horizontal = 16.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Text(
                T("自动识别结果", "Detected"),
                fontSize = 12.5.sp,
                fontWeight = FontWeight.Medium,
                color = MaterialTheme.colorScheme.onSurface
            )
            Spacer(Modifier.width(7.dp))
            Text(
                T(
                    "${vm.findings.size} 处 · 已选 ${vm.selected.size}",
                    "${vm.findings.size} found · ${vm.selected.size} on"
                ),
                fontSize = 11.5.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
            Spacer(Modifier.weight(1f))
            Text(
                if (open) T("收起", "Hide") else T("展开", "Show"),
                fontSize = 12.sp,
                color = MaterialTheme.colorScheme.primary
            )
            Icon(
                if (open) Icons.Filled.KeyboardArrowDown else Icons.Filled.KeyboardArrowUp,
                contentDescription = null,
                modifier = Modifier.size(18.dp),
                tint = MaterialTheme.colorScheme.primary
            )
        }
    }
}

/** 识别结果浮层面板：从折叠条上方升起，覆盖预览下半部分，不影响底部按钮 */
@Composable
private fun FindingPanel(vm: AppViewModel, height: Dp, onClose: () -> Unit) {
    Surface(
        Modifier
            .fillMaxWidth()
            .height(height),
        shape = RoundedCornerShape(topStart = 18.dp, topEnd = 18.dp),
        color = MaterialTheme.colorScheme.surface,
        shadowElevation = 16.dp
    ) {
        Column(Modifier.fillMaxSize()) {
            Row(
                Modifier
                    .fillMaxWidth()
                    .clickable { onClose() }
                    .padding(start = 16.dp, end = 12.dp, top = 10.dp, bottom = 8.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Column(Modifier.weight(1f)) {
                    Text(
                        T("自动识别结果", "Detected items"),
                        fontSize = 13.5.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = MaterialTheme.colorScheme.onSurface
                    )
                    Text(
                        T(
                            "已选 ${vm.selected.size} / ${vm.findings.size} 处",
                            "${vm.selected.size} / ${vm.findings.size} selected"
                        ),
                        fontSize = 11.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
                TextButton(
                    onClick = {
                        val all = vm.selected.size == vm.findings.size && vm.findings.isNotEmpty()
                        vm.selectAll(!all)
                    },
                    contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 8.dp)
                ) {
                    Text(
                        if (vm.selected.size == vm.findings.size && vm.findings.isNotEmpty())
                            T("全不选", "None") else T("全选", "All"),
                        fontSize = 12.sp
                    )
                }
                Icon(
                    Icons.Filled.KeyboardArrowDown,
                    contentDescription = T("收起", "Hide"),
                    modifier = Modifier.size(22.dp),
                    tint = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.35f))
            FindingList(vm, Modifier.weight(1f))
        }
    }
}

@Composable
private fun FindingList(vm: AppViewModel, modifier: Modifier) {
    val state = rememberLazyListState()
    val grouped = remember(vm.findings) {
        Kind.ORDER.mapNotNull { k ->
            val list = vm.findings.filter { it.type == k }
            if (list.isEmpty()) null else k to list
        }
    }
    LazyColumn(modifier.fillMaxWidth(), state = state) {
        grouped.forEach { (k, list) ->
            item(key = "h_$k") {
                Row(
                    Modifier
                        .fillMaxWidth()
                        .background(MaterialTheme.colorScheme.background)
                        .padding(start = 16.dp, end = 16.dp, top = 8.dp, bottom = 4.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text(
                        if (com.neurotracee.pdfmask.AppPrefs.isEn) Kind.labelEn(k) else Kind.label(k),
                        fontSize = 11.5.sp,
                        fontWeight = FontWeight.SemiBold,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    Spacer(Modifier.width(6.dp))
                    Text(
                        "${list.size}",
                        fontSize = 11.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.7f)
                    )
                    if (k == Kind.MANUAL) {
                        Spacer(Modifier.weight(1f))
                        Text(
                            T("清除全部", "Clear all"),
                            fontSize = 11.5.sp,
                            color = MaterialTheme.colorScheme.primary,
                            modifier = Modifier.clickable { vm.clearManual() }
                        )
                    }
                }
            }
            items(list, key = { it.id }) { f ->
                FindingRow(
                    f = f,
                    checked = f.id in vm.selected,
                    nameFull = vm.effectiveNameFull(f.page),
                    onToggle = { vm.toggle(f.id) },
                    onClick = { vm.goPage(f.page) },
                    onDelete = { vm.removeFinding(f.id) }
                )
            }
        }
        item { Spacer(Modifier.height(10.dp)) }
    }
}

@Composable
private fun FindingRow(
    f: Finding,
    checked: Boolean,
    /** 姓名是否连姓氏一起遮：清单里的预览也要跟着变成全遮 */
    nameFull: Boolean = false,
    onToggle: () -> Unit,
    onClick: () -> Unit,
    onDelete: () -> Unit
) {
    Row(
        Modifier
            .fillMaxWidth()
            .clickable { onClick() }
            .padding(start = 12.dp, end = 14.dp, top = 2.dp, bottom = 2.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Checkbox(
            checked = checked,
            onCheckedChange = { onToggle() },
            modifier = Modifier.size(38.dp),
            colors = CheckboxDefaults.colors(
                checkedColor = MaterialTheme.colorScheme.primary,
                uncheckedColor = MaterialTheme.colorScheme.outline
            )
        )
        Spacer(Modifier.width(4.dp))
        Column(Modifier.weight(1f)) {
            Text(
                if (f.type == Kind.MANUAL) T("手动框选区域", "Manual region")
                else if (f.type == Kind.NAME && nameFull) "*".repeat(f.text.length.coerceAtLeast(2))
                else maskPreview(f.type, f.text),
                fontSize = 13.5.sp,
                color = MaterialTheme.colorScheme.onSurface,
                maxLines = 1
            )
            Text(
                T("第 ${f.page + 1} 页", "Page ${f.page + 1}") +
                    if (f.note.isNotEmpty()) " · ${f.note}" else "",
                fontSize = 10.5.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                maxLines = 1
            )
        }
        if (f.suspect) AmberChip(T("疑似", "Likely"))
        if (f.type == Kind.MANUAL) {
            TextButton(
                onClick = { onDelete() },
                contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 8.dp),
                modifier = Modifier.size(width = 42.dp, height = 34.dp)
            ) {
                Text(T("删除", "Del"), fontSize = 11.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
    }
}

@Composable
private fun PreviewPane(
    vm: AppViewModel,
    modifier: Modifier,
    editMode: Int = 0,
    onExpand: () -> Unit,
    testDragAt: Offset? = null,
    zoomState: PreviewZoom? = null,
    padTop: androidx.compose.ui.unit.Dp = 14.dp,
    padBottom: androidx.compose.ui.unit.Dp = 14.dp,
    bgColor: Color? = null
) {
    val page = vm.current
    val pageText = vm.pages.getOrNull(page)
    val editModeNow = rememberUpdatedState(editMode)
    BoxWithConstraints(
        modifier.background(bgColor ?: MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.55f))
    ) {
        val density = LocalDensity.current
        val widthPx = with(density) { maxWidth.toPx() }.toInt()
        LaunchedEffect(page, widthPx) {
            vm.ensureThumb(page, widthPx.coerceIn(320, 1500))
        }
        val bmp = vm.thumb(page)
        if (bmp == null || pageText == null) {
            Box(
                Modifier.fillMaxSize().clickable { onExpand() },
                contentAlignment = Alignment.Center
            ) {
                CircularProgressIndicator(
                    modifier = Modifier.size(22.dp),
                    strokeWidth = 2.dp,
                    color = MaterialTheme.colorScheme.primary
                )
            }
        } else {
            // 页面等比例「完整放进」预览区：不裁切、不变形
            val wh = if (pageText.height > 0f) pageText.width / pageText.height else 0.707f
            val padH = 14.dp
            val availW = (maxWidth - padH * 2).coerceAtLeast(40.dp)
            val availH = (maxHeight - padTop - padBottom).coerceAtLeast(40.dp)
            var bw = availW
            var bh = bw / wh
            if (bh > availH) {
                bh = availH
                bw = bh * wh
            }
            val boxWpx = with(density) { bw.toPx() }
            val boxHpx = with(density) { bh.toPx() }
            val scaleX = if (boxWpx > 0f) boxWpx / pageText.width else 1f
            val scaleY = if (boxHpx > 0f) boxHpx / pageText.height else 1f

            var dragFrom by remember(page) {
                mutableStateOf(testDragAt?.let { Offset(it.x * boxWpx, it.y * boxHpx) })
            }
            var dragTo by remember(page) {
                mutableStateOf(
                    testDragAt?.let {
                        Offset((it.x + 0.10f) * boxWpx, (it.y + 0.12f) * boxHpx)
                    }
                )
            }
            val dash = remember { PathEffect.dashPathEffect(floatArrayOf(9f, 6f)) }
            val pageBmp = remember(bmp) { bmp.asImageBitmap() }
            // 真实像素马赛克：直接调用导出同款 Mosaic.apply（内部处理 MaskGeom 余量与擦除减法），
            // 不再用半透明红灰块假装打码；打码期间保留上一帧位图避免闪白。
            val maskStyleNow = AppPrefs.maskStyle
            val maskedBmp by produceState<ImageBitmap?>(null, bmp, page, vm.selected, vm.findings, vm.erasers, maskStyleNow) {
                value = withContext(Dispatchers.Default) {
                    runCatching {
                        val copy = bmp.copy(Bitmap.Config.ARGB_8888, true)
                        val sel = vm.findings.filter { it.page == page && it.id in vm.selected }
                        com.neurotracee.pdfmask.core.Mosaic.apply(
                            copy, sel,
                            copy.width.toFloat() / (if (pageText.width > 0f) pageText.width else copy.width.toFloat()),
                            copy.height.toFloat() / (if (pageText.height > 0f) pageText.height else copy.height.toFloat()),
                            vm.erasers[page].orEmpty(), maskStyleNow
                        )
                        copy.asImageBitmap()
                    }.getOrNull()
                }
            }
            val zState = zoomState ?: remember(page) { PreviewZoom() }
            var zoom by zState.zoomProp
            var pan by zState.panProp
            var lastTapAt by remember { mutableLongStateOf(0L) }
            var lastTapPos by remember { mutableStateOf(Offset.Zero) }
            var pendingTap by remember { mutableStateOf<Job?>(null) }
            val gestureScope = rememberCoroutineScope()
            // 双击命中：按页面坐标判断，另加 10dp 宽容，小字框也点得中
            val touchPadPx = with(density) { 10.dp.toPx() }
            // 提示文案在组合期取好，双击回调里不能调 @Composable
            val msgMaskOff = T("已取消这处打码", "Mask removed")
            val msgMaskOn = T("已恢复这处打码", "Mask restored")
            val hitTest: (Offset) -> Finding? = { pos ->
                val x = pos.x / scaleX
                val y = pos.y / scaleY
                val padX = if (scaleX > 0f) touchPadPx / scaleX else 0f
                val padY = if (scaleY > 0f) touchPadPx / scaleY else 0f
                vm.findings.lastOrNull {
                    if (it.page != page) return@lastOrNull false
                    if (x < it.rect.x0 - padX || x > it.rect.x1 + padX ||
                        y < it.rect.y0 - padY || y > it.rect.y1 + padY
                    ) return@lastOrNull false
                    // 点在已经被橡皮擦恢复的区域上：这里本来就没有马赛克，
                    // 不能再当成「取消这处打码」——否则界面显示已取消、
                    // 导出却仍是擦除结果，两边状态对不上。
                    !vm.erasers[page].orEmpty().any { e ->
                        e.seq > it.seq &&
                            x >= e.rect.x0 && x <= e.rect.x1 &&
                            y >= e.rect.y0 && y <= e.rect.y1
                    }
                }
            }

            Column(
                Modifier
                    .fillMaxSize()
                    .padding(start = padH, end = padH, top = padTop, bottom = padBottom),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.Center
            ) {
                Box(
                    Modifier
                        .size(bw, bh)
                        .clip(RoundedCornerShape(4.dp))
                        // 手势约定（和桌面端一致）：
                        //   · 双指捏合 = 放大/缩小；两指一起移动 = 看前后左右
                        //   · 单指长按后拖动 = 画虚线框（放大到 6 倍也能画，框自动落回页面坐标）
                        //   · 单指直接拖也能画框（1 倍时的老习惯不变）
                        //   · 轻点 = 放大查看，双击方框 = 取消/恢复该处打码
                        .pointerInput(page, scaleX, scaleY, boxWpx, boxHpx) {
                            val slop = 10f
                            fun toContent(p: Offset) =
                                Offset((p.x - pan.x) / zoom, (p.y - pan.y) / zoom)
                            fun clampPan() {
                                val c = com.neurotracee.pdfmask.core.PageZoom
                                    .clampPan(zoom, pan.x, pan.y, boxWpx, boxHpx)
                                pan = Offset(c[0], c[1])
                            }
                            awaitEachGesture {
                                val down = awaitFirstDown(requireUnconsumed = false)
                                val t0 = System.currentTimeMillis()
                                var mode = 0          // 0 未定 / 1 缩放或平移 / 2 画框
                                val start = down.position
                                var prevPos = down.position
                                var lastDist = 0f
                                var lastCentroid = Offset.Zero
                                var isTap = true
                                var multi = false
                                // 双指抬起一根后，剩下的那根手指不能拿「捏合前」的旧坐标
                                // 做差，否则会突然平移一大截（用户说的「抽一下」）。
                                var needResync = false

                                while (true) {
                                    val ev = awaitPointerEvent()
                                    val pressed = ev.changes.filter { it.pressed }
                                    if (pressed.isEmpty()) break

                                    if (pressed.size >= 2) {
                                        multi = true
                                        isTap = false
                                        needResync = true
                                        val cx = pressed.map { it.position.x }.average().toFloat()
                                        val cy = pressed.map { it.position.y }.average().toFloat()
                                        val c = Offset(cx, cy)
                                        val d = (pressed[0].position - pressed[1].position).getDistance()
                                        if (mode != 1) {
                                            // 进入缩放：以本帧中心为基准，避免首帧把 pan 拽到 (0,0)
                                            mode = 1
                                            lastDist = d
                                            lastCentroid = c
                                            dragFrom = null
                                            dragTo = null
                                            ev.changes.forEach { it.consume() }
                                            continue
                                        }
                                        // 锚点缩放 + 跟随平移：一次算完，避免重复累加导致画面漂移
                                        val r = com.neurotracee.pdfmask.core.PageZoom.pinch(
                                            zoom, pan.x, pan.y,
                                            lastCentroid.x, lastCentroid.y, c.x, c.y,
                                            lastDist, d, boxWpx, boxHpx
                                        )
                                        zoom = r[0]
                                        pan = Offset(r[1], r[2])
                                        lastDist = d
                                        lastCentroid = c
                                        ev.changes.forEach { it.consume() }
                                        continue
                                    }

                                    val pos = pressed[0].position
                                    if (mode == 0) {
                                        val moved = (pos - start).getDistance()
                                        if (moved > slop && editModeNow.value == 0) {
                                            // 查看模式：单指拖动平移页面（对齐 HTML hand/查看）
                                            isTap = false
                                            mode = 3
                                        } else if (moved > slop) {
                                            isTap = false
                                            mode = 2
                                            dragFrom = toContent(start)
                                            dragTo = toContent(pos)
                                        } else if (System.currentTimeMillis() - t0 > 380L) {
                                            // 长按：不管当前缩放多少，都开始画框
                                            isTap = false
                                            mode = 2
                                            dragFrom = toContent(start)
                                            dragTo = toContent(pos)
                                        }
                                    }
                                    when (mode) {
                                        1 -> {
                                            if (needResync) {
                                                // 刚少了一根手指：本帧只对齐基准、不平移，
                                                // prevPos 由循环末尾统一更新成当前点
                                                needResync = false
                                            } else {
                                                pan = Offset(
                                                    pan.x + (pos.x - prevPos.x),
                                                    pan.y + (pos.y - prevPos.y)
                                                )
                                                clampPan()
                                            }
                                            ev.changes.forEach { it.consume() }
                                        }
                                        3 -> {
                                            pan = Offset(pan.x + (pos.x - prevPos.x), pan.y + (pos.y - prevPos.y))
                                            clampPan()
                                            ev.changes.forEach { it.consume() }
                                        }
                                        2 -> {
                                            dragTo = toContent(pos)
                                            pressed[0].consume()
                                        }
                                    }
                                    prevPos = pos
                                    if (pressed[0].changedToUpIgnoreConsumed()) break
                                }

                                if (mode == 2) {
                                    val a = dragFrom
                                    val b = dragTo
                                    dragFrom = null
                                    dragTo = null
                                    if (a != null && b != null) {
                                        val l = min(a.x, b.x)
                                        val t = min(a.y, b.y)
                                        val w = kotlin.math.abs(b.x - a.x)
                                        val h = kotlin.math.abs(b.y - a.y)
                                        if (w > 12f && h > 12f && scaleX > 0f && scaleY > 0f) {
                                            val pr = Rect(l / scaleX, t / scaleY,
                                                          (l + w) / scaleX, (t + h) / scaleY)
                                            if (editModeNow.value == 2) vm.addEraser(page, pr)
                                            else vm.addManual(page, pr)
                                        }
                                    }
                                } else {
                                    dragFrom = null
                                    dragTo = null
                                }

                                if (isTap && !multi) {
                                    // 轻点在任何模式下都只做一件事：打开放大视图。
                                    // 以前橡皮擦模式里「点空白 = 撤销上一笔」，同一次点击还会
                                    // 顺带进放大视图，又难预料又容易误撤；现在撤销只走上方按钮。
                                    run {
                                        val now = System.currentTimeMillis()
                                        val near = (down.position - lastTapPos).getDistance() < 90f
                                        if (now - lastTapAt < 340L && near) {
                                            // 双击：取消/恢复这一处打码
                                            lastTapAt = 0L
                                            pendingTap?.cancel()
                                            pendingTap = null
                                            val hit = hitTest(toContent(down.position))
                                            if (hit != null) {
                                                val wasOn = hit.id in vm.selected
                                                vm.toggle(hit.id)
                                                vm.toast(if (wasOn) msgMaskOff else msgMaskOn)
                                            }
                                        } else {
                                            lastTapAt = now
                                            lastTapPos = down.position
                                            pendingTap?.cancel()
                                            // 延迟 340ms 再进放大视图，给双击留出判定时间
                                            pendingTap = gestureScope.launch {
                                                delay(340)
                                                onExpand()
                                            }
                                        }
                                    }
                                }
                            }
                        }
                ) {
                    // 缩放/平移只作用于页面内容这一层：手势本身在外层用原始坐标收，
                    // 所以放大到 6 倍画出来的框，坐标依然能准确落回页面。
                    Box(
                        Modifier
                            .fillMaxSize()
                            .graphicsLayer {
                                // 用 this. 前缀：外层有同名的 scaleX/scaleY（页面点→像素比例），
                                // 不加限定符会被外层 val 遮住，报「Val cannot be reassigned」
                                this.scaleX = zoom
                                this.scaleY = zoom
                                this.translationX = pan.x
                                this.translationY = pan.y
                                this.transformOrigin = TransformOrigin(0f, 0f)
                            }
                    ) {
                        Image(
                            bitmap = maskedBmp ?: pageBmp,
                            contentDescription = T("第 ${page + 1} 页预览", "Page ${page + 1} preview"),
                            contentScale = ContentScale.FillBounds,
                            modifier = Modifier.fillMaxSize()
                        )
                        Canvas(Modifier.fillMaxSize()) {
                            val sx = size.width / pageText.width
                            val sy = size.height / pageText.height
                            // 橡皮擦与导出共用同一套「打码区域减法」：被擦掉的小块直接从
                            // 打码范围里挖掉，所以预览里看到的就是原图像素本身。
                            // 以前这里是从原图裁一块贴上来，叠划几次就会贴出错位副本，
                            // 看起来像「框选后又复制了一层内容」——现在不可能再出现。
                            val ers = vm.erasers[page].orEmpty()
                            for (f in vm.findings) {
                                if (f.page != page) continue
                                val on = f.id in vm.selected
                                val parts =
                                    if (ers.isEmpty()) listOf(f.rect)
                                    else {
                                        // 只减比自己早的擦除：后画的框盖住之前的擦除区
                                        val cuts = ers.filter { it.seq > f.seq }.map { it.rect }
                                        if (cuts.isEmpty()) listOf(f.rect)
                                        else com.neurotracee.pdfmask.core.MaskRegion.subtract(f.rect, cuts)
                                    }
                                for (part in parts) {
                                    // 画「最终会被涂掉的矩形」，不是字框：
                                    // 两者差着一圈上下余量，画小了一直被当成没修好
                                    val r = com.neurotracee.pdfmask.core.MaskGeom.pad(part)
                                    val tl = Offset(r.x0 * sx, r.y0 * sy)
                                    val sz = Size(
                                        (r.width * sx).coerceAtLeast(1f),
                                        (r.height * sy).coerceAtLeast(1f)
                                    )
                                    // 像素本身已经打好马赛克：这里只画细框线，不再铺半透明色块
                                    if (f.type == Kind.MANUAL) {
                                        drawRect(
                                            color = if (on) Color(0xCC2563EB) else Color(0xFF94A3B8),
                                            topLeft = tl, size = sz,
                                            style = Stroke(width = 1.2.dp.toPx(), pathEffect = dash)
                                        )
                                    } else if (!on && f.suspect) {
                                        drawRect(
                                            color = Color(0xFFD97706), topLeft = tl, size = sz,
                                            style = Stroke(width = 1.dp.toPx(), pathEffect = dash)
                                        )
                                    } else {
                                        drawRect(
                                            color = if (on) Color(0x592563EB) else Color(0x8094A3B8),
                                            topLeft = tl, size = sz,
                                            style = Stroke(width = 1.dp.toPx())
                                        )
                                    }
                                }
                            }
                            // 橡皮擦只画一圈淡绿虚线：区域里的内容是页面位图本身，
                            // 不需要（也不允许）再从别处复制像素过来
                            for (m in ers) {
                                val r = m.rect
                                if (r.width <= 0f || r.height <= 0f) continue
                                val dx0 = r.x0 * sx
                                val dy0 = r.y0 * sy
                                val dw = (r.width * sx).coerceAtLeast(1f)
                                val dh = (r.height * sy).coerceAtLeast(1f)
                                drawRect(
                                    color = Color(0xCC2FA84F),
                                    topLeft = Offset(dx0, dy0),
                                    size = Size(dw, dh),
                                    style = Stroke(width = 1.dp.toPx(), pathEffect = dash)
                                )
                            }
                            // 正在拖拽的虚线预览框
                            val a = dragFrom
                            val b = dragTo
                            if (a != null && b != null) {
                                val l = min(a.x, b.x)
                                val t = min(a.y, b.y)
                                val w = kotlin.math.abs(b.x - a.x)
                                val h = kotlin.math.abs(b.y - a.y)
                                if (w > 1f && h > 1f) {
                                    // 拉框时就用当前模式的配色：手动=蓝、橡皮擦=绿。
                                    // 以前固定蓝色，切到橡皮擦后手上拖的框还是蓝的，
                                    // 看着像「模式没切过去」。
                                    val erasing = editMode == 2
                                    val edge = if (erasing) Color(0xFF2FA84F) else Color(0xFF2563EB)
                                    val fill = if (erasing) Color(0x262FA84F) else Color(0x262563EB)
                                    drawRect(fill, Offset(l, t), Size(w, h))
                                    drawRect(
                                        edge, Offset(l, t), Size(w, h),
                                        style = Stroke(
                                            width = 1.8.dp.toPx(),
                                            pathEffect = PathEffect.dashPathEffect(floatArrayOf(6f, 4f))
                                        )
                                    )
                                }
                            }
                            // 教程上手 1：蓝框 + 手形圈出要双击的那一处（只在教程第 5 步出现，不拦截手势）
                            if (TutGuide.target == 4) {
                                val tf = vm.findings.firstOrNull { it.page == page && it.id == TutGuide.findingId }
                                if (tf != null) {
                                    val rp = com.neurotracee.pdfmask.core.MaskGeom.pad(tf.rect)
                                    val zz = if (zoom > 0.01f) zoom else 1f
                                    val padG = 6.dp.toPx() / zz
                                    val tl0 = Offset(rp.x0 * sx - padG, rp.y0 * sy - padG)
                                    val sz0 = Size(
                                        (rp.width * sx + padG * 2).coerceAtLeast(10.dp.toPx() / zz),
                                        (rp.height * sy + padG * 2).coerceAtLeast(10.dp.toPx() / zz)
                                    )
                                    val cr0 = androidx.compose.ui.geometry.CornerRadius(8.dp.toPx() / zz, 8.dp.toPx() / zz)
                                    drawRoundRect(
                                        color = Color(0x333B82F6), topLeft = tl0, size = sz0, cornerRadius = cr0,
                                        style = Stroke(width = 9.dp.toPx() / zz)
                                    )
                                    drawRoundRect(
                                        color = Color(0xF2FFFFFF), topLeft = tl0, size = sz0, cornerRadius = cr0,
                                        style = Stroke(width = 5.dp.toPx() / zz)
                                    )
                                    drawRoundRect(
                                        color = Color(0xFF3B82F6), topLeft = tl0, size = sz0, cornerRadius = cr0,
                                        style = Stroke(width = 2.5.dp.toPx() / zz)
                                    )
                                    drawHandAt(
                                        tl0.x + sz0.width - 10.dp.toPx() / zz,
                                        tl0.y + sz0.height + 2.dp.toPx() / zz,
                                        (34.dp.toPx() / zz) / 100f,
                                        true
                                    )
                                }
                            }
                        }

                    }

                    // 放大镜：拖拽时在手指上方/右上方实时放大，松手即消失，
                    // 手指压住的那几个字在镜里看得清，落点也就准了；
                    // 正在拉的那条虚线框也一起映射进镜里，边框和手指始终对得上
                    val finger = dragTo?.let { Offset(it.x * zoom + pan.x, it.y * zoom + pan.y) }
                    if (finger != null) {
                        val a0 = dragFrom?.let { Offset(it.x * zoom + pan.x, it.y * zoom + pan.y) }
                        LoupeOverlay(
                            bmp = bmp,
                            finger = finger,
                            viewW = boxWpx,
                            viewH = boxHpx,
                            band = if (a0 != null) {
                                Rect(
                                    min(a0.x, finger.x), min(a0.y, finger.y),
                                    max(a0.x, finger.x), max(a0.y, finger.y)
                                )
                            } else null,
                            erase = editMode == 2
                        )
                    }
                }

            }
        }
    }
}

/** 预览区左右边缘的大翻页按钮；样式与桌面端圆形按钮保持一致 */
@Composable
private fun PageArrow(
    left: Boolean,
    enabled: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier.size(42.dp),
        shape = CircleShape,
        color = MaterialTheme.colorScheme.surface.copy(alpha = if (enabled) 0.94f else 0.55f),
        shadowElevation = if (enabled) 4.dp else 0.dp
    ) {
        IconButton(onClick = onClick, enabled = enabled) {
            Icon(
                if (left) Icons.Filled.KeyboardArrowLeft else Icons.Filled.KeyboardArrowRight,
                contentDescription = if (left) T("上一页", "Previous page") else T("下一页", "Next page"),
                tint = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
    }
}

/**
 * 拖拽框选时的圆形放大镜：优先放在手指右上方（不挡视线），贴边时自动翻到另一侧。
 * 直接裁一块位图放大，渲染结果稳定，不依赖图层变换。
 * [band] 是正在拉的虚线框（页面坐标），会按同样的放大倍率画进镜里，
 * 这样手指被挡住时也能看清框边到底走到哪了。
 */
@Composable
private fun LoupeOverlay(
    bmp: Bitmap,
    finger: Offset,
    viewW: Float,
    viewH: Float,
    band: Rect? = null,
    erase: Boolean = false
) {
    val density = LocalDensity.current
    val zoom = 2.8f
    val d = 96.dp
    val dPx = with(density) { d.toPx() }
    val radius = dPx / 2f
    val pad = with(density) { 6.dp.toPx() }
    val dx = radius * 1.55f
    val dy = radius * 1.75f
    var cx = if (finger.x + dx + radius + pad <= viewW) finger.x + dx else finger.x - dx
    var cy = if (finger.y - dy - radius - pad >= 0f) finger.y - dy else finger.y + dy
    cx = cx.coerceIn(radius + pad, (viewW - radius - pad).coerceAtLeast(radius + pad))
    cy = cy.coerceIn(radius + pad, (viewH - radius - pad).coerceAtLeast(radius + pad))

    // 手指每挪 3px 才重裁一次，省得每帧都建位图
    val qx = (finger.x / 3f).toInt()
    val qy = (finger.y / 3f).toInt()
    val zoomed = remember(qx, qy, bmp) {
        cropLoupe(bmp, finger, viewW, viewH, dPx.toInt(), zoom)
    }

    Box(
        Modifier
            .offset { IntOffset((cx - radius).roundToInt(), (cy - radius).roundToInt()) }
            .size(d)
            .clip(CircleShape)
            .background(Color.White)
    ) {
        Image(
            bitmap = zoomed.asImageBitmap(),
            contentDescription = null,
            contentScale = ContentScale.FillBounds,
            modifier = Modifier.fillMaxSize()
        )
        Canvas(Modifier.matchParentSize()) {
            val r = size.minDimension / 2f
            val c = Offset(size.width / 2f, size.height / 2f)
            // 正在拉的虚线框：页面坐标 → 镜内坐标，倍率与位图一致，所以边和手指始终对齐
            if (band != null && band.width > 1f && band.height > 1f) {
                fun mx(x: Float) = c.x + (x - finger.x) * zoom
                fun my(y: Float) = c.y + (y - finger.y) * zoom
                val l = mx(band.x0)
                val t = my(band.y0)
                val rr = mx(band.x1)
                val bb = my(band.y1)
                drawRect(
                    color = if (erase) Color(0x332FA84F) else Color(0x332563EB),
                    topLeft = Offset(l, t),
                    size = Size(rr - l, bb - t)
                )
                drawRect(
                    color = if (erase) Color(0xFF2FA84F) else Color(0xFF2563EB),
                    topLeft = Offset(l, t),
                    size = Size(rr - l, bb - t),
                    style = Stroke(
                        width = 1.6.dp.toPx(),
                        pathEffect = PathEffect.dashPathEffect(floatArrayOf(5f, 4f))
                    )
                )
            }
            // 镜片外圈：白边压住图片，让圆看起来是块玻璃
            drawCircle(Color.White, r - 1.5.dp.toPx(), c, style = Stroke(width = 3.dp.toPx()))
            drawCircle(Color(0x552563EB), r - 0.5.dp.toPx(), c, style = Stroke(width = 1.dp.toPx()))
            // 镜心一个小圆点：对准的就是手指压住的那一点（比十字更不挡字）
            drawCircle(Color(0xCC2563EB), 2.dp.toPx(), c)
            drawCircle(Color.White, 1.dp.toPx(), c)
        }
    }
}

/** 从页面位图里裁出以手指为中心的一小块，放大到镜片大小 */
private fun cropLoupe(
    src: Bitmap,
    finger: Offset,
    viewW: Float,
    viewH: Float,
    dPx: Int,
    zoom: Float
): Bitmap {
    val sx = if (viewW > 0f) src.width / viewW else 1f
    val sy = if (viewH > 0f) src.height / viewH else 1f
    val halfX = dPx / 2f / zoom * sx
    val halfY = dPx / 2f / zoom * sy
    val ccx = finger.x * sx
    val ccy = finger.y * sy
    val x0 = (ccx - halfX).roundToInt().coerceIn(0, src.width - 1)
    val y0 = (ccy - halfY).roundToInt().coerceIn(0, src.height - 1)
    val x1 = (ccx + halfX).roundToInt().coerceIn(x0 + 1, src.width)
    val y1 = (ccy + halfY).roundToInt().coerceIn(y0 + 1, src.height)
    val crop = Bitmap.createBitmap(src, x0, y0, x1 - x0, y1 - y0)
    return Bitmap.createScaledBitmap(crop, dPx, dPx, true)
}

@Composable
private fun EffectPreviewDialog(vm: AppViewModel, onClose: () -> Unit) {
    Dialog(
        onDismissRequest = onClose,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(Modifier.fillMaxSize(), color = Color(0xFF0B0F14)) {
            Column(Modifier.fillMaxSize().padding(12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
                    Text(
                        T("第 ${vm.current + 1} 页 · 导出前效果预览",
                            "Page ${vm.current + 1} · Preview"),
                        color = Color.White,
                        fontSize = 14.sp,
                        fontWeight = FontWeight.SemiBold
                    )
                    Spacer(Modifier.weight(1f))
                    TextButton(onClick = onClose) {
                        Text(T("返回继续编辑", "Back to edit"), color = Color.White, fontSize = 12.5.sp)
                    }
                }
                Text(
                    T("这是按当前勾选、替换模式与打码效果真实渲染的成品页面，关闭后可继续修改再导出。",
                        "Rendered exactly as it will be exported. Close to keep editing before export."),
                    color = Color(0xFFB8C2CC),
                    fontSize = 11.sp
                )
                Spacer(Modifier.height(8.dp))
                Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                    val b = vm.effectBmp
                    if (b != null) {
                        Image(
                            bitmap = b.asImageBitmap(),
                            contentDescription = T("成品效果预览", "Rendered preview"),
                            modifier = Modifier.fillMaxSize(),
                            contentScale = ContentScale.Fit
                        )
                    } else {
                        Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            if (vm.effectLoading) CircularProgressIndicator(
                                modifier = Modifier.size(28.dp), strokeWidth = 2.5.dp, color = Color.White
                            )
                            Spacer(Modifier.height(8.dp))
                            Text(
                                if (vm.effectLoading) T("正在生成效果预览…", "Rendering preview…")
                                else T("预览生成失败，关闭后请重试", "Preview failed — close and try again"),
                                color = Color.White, fontSize = 12.sp
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun FullPreviewDialog(
    vm: AppViewModel,
    editMode: Int,
    onEditMode: (Int) -> Unit,
    onClose: () -> Unit
) {
    val fullZoom = remember(vm.docKey) { PreviewZoom() }
    LaunchedEffect(vm.current) { fullZoom.reset() }
    Dialog(
        onDismissRequest = onClose,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        // 折中配色：深灰蓝画布 #2E3A4D + 顶/底栏 #232D3D + 深灰蓝控制台 #42516A，
        // 不再用纯黑 #0B0F14 配纯白控制台，柔和不刺眼且整套全屏一致。
        Surface(Modifier.fillMaxSize(), color = Color(0xFF2E3A4D)) {
            Column(Modifier.fillMaxSize()) {
                Column(Modifier.fillMaxWidth().background(Color(0xFF232D3D)).statusBarsPadding()) {
                    Row(
                        Modifier.fillMaxWidth().padding(start = 12.dp, end = 12.dp, top = 10.dp, bottom = 10.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Column(Modifier.weight(1f)) {
                            Text(
                                T("全屏查看 · 第 ${vm.current + 1} / ${vm.pages.size} 页", "Fullscreen · ${vm.current + 1} / ${vm.pages.size}"),
                                fontSize = 14.sp, fontWeight = FontWeight.Bold, color = Color.White,
                                maxLines = 1, overflow = TextOverflow.Ellipsis
                            )
                            Text(
                                T("拖动移页 · 双指或上方加减缩放 · 点工具编辑", "Pan to move · pinch or use +/- to zoom · use tools to edit"),
                                fontSize = 11.5.sp, color = Color(0xFFA9B7CA),
                                maxLines = 1, overflow = TextOverflow.Ellipsis
                            )
                        }
                        Spacer(Modifier.width(10.dp))
                        Surface(
                            onClick = onClose,
                            shape = RoundedCornerShape(10.dp),
                            color = Color(0xFF35445B),
                            border = BorderStroke(1.dp, Color(0x26FFFFFF)),
                            modifier = Modifier.size(36.dp)
                        ) {
                            Box(contentAlignment = Alignment.Center) {
                                WbSvg("close", Modifier.size(18.dp), Color(0xFFE2E8F0))
                            }
                        }
                    }
                }
                Box(
                    Modifier.weight(1f).fillMaxWidth().background(Color(0xFF2E3A4D))
                ) {
                    PreviewPane(
                        vm, Modifier.fillMaxSize(), editMode, onExpand = {},
                        zoomState = fullZoom, padTop = 58.dp, padBottom = 22.dp,
                        bgColor = Color(0xFF2E3A4D)
                    )
                    // 顶部水平缩放胶囊：− → 100% → +（与全屏工具坞同套深灰蓝控制台色）
                    Surface(
                        modifier = Modifier.align(Alignment.TopCenter).padding(top = 10.dp).height(36.dp),
                        shape = RoundedCornerShape(12.dp),
                        color = Color(0xFF42516A),
                        border = BorderStroke(1.dp, Color(0xFF5A6B88)),
                        shadowElevation = 4.dp
                    ) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Box(
                                Modifier.size(width = 36.dp, height = 30.dp).clickable { fullZoom.step(0.8f) },
                                contentAlignment = Alignment.Center
                            ) { WbSvg("minus", Modifier.size(15.dp), Color(0xFFE2E8F0)) }
                            Text(
                                "${(fullZoom.zoom * 100).roundToInt()}%",
                                fontSize = 11.5.sp, fontWeight = FontWeight.Medium, color = Color(0xFFE2E8F0),
                                textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                                modifier = Modifier.widthIn(min = 56.dp).clickable { fullZoom.reset() }
                            )
                            Box(
                                Modifier.size(width = 36.dp, height = 30.dp).clickable { fullZoom.step(1.25f) },
                                contentAlignment = Alignment.Center
                            ) { WbSvg("plus", Modifier.size(15.dp), Color(0xFFE2E8F0)) }
                        }
                    }
                }
                Column(
                    Modifier.fillMaxWidth().background(Color(0xFF232D3D))
                        .navigationBarsPadding()
                        .padding(horizontal = 10.dp).padding(top = 6.dp, bottom = 14.dp),
                    verticalArrangement = Arrangement.spacedBy(8.dp),
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    Surface(
                        shape = RoundedCornerShape(12.dp),
                        color = Color(0xFF35445B),
                        border = BorderStroke(1.dp, Color(0x26FFFFFF))
                    ) {
                        Row(
                            Modifier.padding(horizontal = 8.dp, vertical = 3.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(10.dp)
                        ) {
                            Box(
                                Modifier.size(width = 34.dp, height = 32.dp)
                                    .clickable(enabled = vm.current > 0) { vm.goPage(vm.current - 1) },
                                contentAlignment = Alignment.Center
                            ) {
                                WbSvg("chevL", Modifier.size(17.dp),
                                    if (vm.current > 0) Color.White else Color(0x66FFFFFF))
                            }
                            Text(
                                "${vm.current + 1} / ${vm.pages.size}",
                                fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = Color.White,
                                textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                                modifier = Modifier.widthIn(min = 54.dp)
                            )
                            Box(
                                Modifier.size(width = 34.dp, height = 32.dp)
                                    .clickable(enabled = vm.current < vm.pages.size - 1) { vm.goPage(vm.current + 1) },
                                contentAlignment = Alignment.Center
                            ) {
                                WbSvg("chevR", Modifier.size(17.dp),
                                    if (vm.current < vm.pages.size - 1) Color.White else Color(0x66FFFFFF))
                            }
                        }
                    }
                    WorkbenchToolDock(vm = vm, editMode = editMode, onMode = onEditMode, inFullscreen = true)
                }
            }
        }
    }
}

/** 放大视图顶部的小模式按钮：深色背景上保证看得清 */
@Composable
private fun ModeChip(on: Boolean, label: String, onClick: () -> Unit) {
    TextButton(
        onClick = onClick,
        modifier = Modifier
            .clip(RoundedCornerShape(10.dp))
            .background(if (on) Color(0xFF2563EB) else Color(0x66000000)),
        colors = ButtonDefaults.textButtonColors(contentColor = Color.White)
    ) {
        Text(label, fontSize = 12.sp)
    }
}

/** 右下角操作区上方的「上一页 / 当前页 / 下一页」，与桌面端浮动条位置一致 */
@Composable
private fun PageNavBar(vm: AppViewModel) {
    Row(
        Modifier
            .fillMaxWidth()
            .padding(horizontal = 14.dp),
        horizontalArrangement = Arrangement.End
    ) {
        Surface(
            shape = RoundedCornerShape(12.dp),
            color = MaterialTheme.colorScheme.surface,
            shadowElevation = 3.dp
        ) {
            Row(
                Modifier.padding(horizontal = 4.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                TextButton(
                    onClick = { vm.goPage(vm.current - 1) },
                    enabled = vm.current > 0,
                    contentPadding = PaddingValues(horizontal = 8.dp, vertical = 2.dp)
                ) {
                    Text(T("上一页", "Prev"), fontSize = 11.5.sp)
                }
                Text(
                    "${vm.current + 1} / ${vm.pages.size}",
                    fontSize = 11.5.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                TextButton(
                    onClick = { vm.goPage(vm.current + 1) },
                    enabled = vm.current < vm.pages.size - 1,
                    contentPadding = PaddingValues(horizontal = 8.dp, vertical = 2.dp)
                ) {
                    Text(T("下一页", "Next"), fontSize = 11.5.sp)
                }
            }
        }
    }
}

@Composable
private fun BottomBar(vm: AppViewModel, onGenerate: () -> Unit) {
    Surface(color = MaterialTheme.colorScheme.surface, shadowElevation = 6.dp) {
        Row(
            Modifier
                .fillMaxWidth()
                .navigationBarsPadding()
                .padding(horizontal = 14.dp, vertical = 10.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Column(Modifier.weight(1f)) {
                Text(
                    T(
                        "已选 ${vm.selected.size} / ${vm.findings.size}",
                        "${vm.selected.size} / ${vm.findings.size} selected"
                    ),
                    fontSize = 13.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = MaterialTheme.colorScheme.onSurface
                )
                val pagesHit = vm.findings.filter { it.id in vm.selected }.map { it.page }.toSet().size
                Text(
                    T("涉及 $pagesHit 页", "$pagesHit page(s)"),
                    fontSize = 11.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            TextButton(
                onClick = {
                    val all = vm.selected.size == vm.findings.size
                    vm.selectAll(!all)
                },
                enabled = vm.findings.isNotEmpty()
            ) {
                Text(
                    if (vm.selected.size == vm.findings.size && vm.findings.isNotEmpty())
                        T("全不选", "None")
                    else T("全选", "All"),
                    fontSize = 12.5.sp
                )
            }
            Spacer(Modifier.width(4.dp))
            Button(
                onClick = onGenerate,
                enabled = vm.selected.isNotEmpty() && vm.stage == Stage.READY,
                shape = RoundedCornerShape(10.dp),
                colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.primary)
            ) {
                Text(
                    T("生成打码 PDF", "Mask PDF"),
                    fontSize = 13.sp,
                    fontWeight = FontWeight.SemiBold
                )
            }
        }
    }
}

@Composable
private fun DoneDialog(vm: AppViewModel, onOpen: () -> Unit) {
    var leaveAsk by remember { mutableStateOf(false) }
    val msgDraftSaved = T("已保存草稿", "Draft saved")
    val msgDraftFail = T("草稿保存失败，请重试", "Could not save draft — try again")
    val s = vm.summary
    val exporting = vm.doneIsExport
    Dialog(onDismissRequest = { vm.continueEditing() }) {
        Surface(shape = RoundedCornerShape(18.dp), color = MaterialTheme.colorScheme.surface) {
            Column(Modifier.padding(22.dp)) {
                Text(
                    if (exporting) T("导出完成", "Exported") else T("打码完成", "Done"),
                    fontSize = 18.sp,
                    fontWeight = FontWeight.Bold,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Spacer(Modifier.height(10.dp))
                if (exporting) {
                    // 多文件时逐个列出来（最多 6 条），用户能一眼确认导出了哪几页
                    val names = vm.exportedNames
                    Text(
                        if (names.size == 1) names[0]
                        else T("共 ${names.size} 个文件：", "${names.size} files:"),
                        fontSize = 13.sp,
                        color = MaterialTheme.colorScheme.primary,
                        maxLines = 2
                    )
                    if (names.size > 1) {
                        Spacer(Modifier.height(6.dp))
                        names.take(6).forEach { n ->
                            Text(
                                "· $n",
                                fontSize = 12.sp,
                                lineHeight = 18.sp,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                maxLines = 1
                            )
                        }
                        if (names.size > 6) {
                            Text(
                                T("…等 ${names.size} 个文件", "…and ${names.size - 6} more"),
                                fontSize = 11.5.sp,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }
                } else {
                    Text(
                        vm.savedName,
                        fontSize = 13.sp,
                        color = MaterialTheme.colorScheme.primary,
                        maxLines = 2
                    )
                }
                if (!exporting && s != null) {
                    Spacer(Modifier.height(12.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(18.dp)) {
                        Stat(T("页数", "Pages"), "${s.pages}")
                        Stat(T("打码处", "Masks"), "${s.count}")
                        Stat(T("命中页", "Pages hit"), "${s.hitPages}")
                    }
                    Spacer(Modifier.height(12.dp))
                    val txt = s.stats.entries.joinToString(" · ") { "${it.key} ${it.value}" }
                    if (txt.isNotEmpty()) {
                        Text(
                            txt,
                            fontSize = 11.5.sp,
                            lineHeight = 18.sp,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }
                Spacer(Modifier.height(14.dp))
                Text(
                    if (exporting) T(
                        "导出的是打码后的页面，原文件没有被改动。",
                        "Exported pages are masked; the original file was not changed."
                    ) else T(
                        "输出为图片型 PDF，文字层已完全移除。",
                        "Output is an image-only PDF; the text layer is gone."
                    ),
                    fontSize = 11.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                Spacer(Modifier.height(18.dp))
                if (!leaveAsk) {
                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        Button(
                            onClick = { vm.continueEditing() },
                            modifier = Modifier.weight(1f),
                            shape = RoundedCornerShape(10.dp)
                        ) {
                            Text(T("继续编辑", "Keep editing"), fontSize = 13.sp)
                        }
                        TextButton(
                            onClick = { leaveAsk = true },
                            modifier = Modifier.weight(1f)
                        ) {
                            Text(T("返回主界面", "Home"), fontSize = 13.sp)
                        }
                    }
                } else {
                    Text(
                        T("返回主界面？本次处理结果还没关闭，可以先保留为草稿，下次接着编辑。",
                            "Back to Home? Keep this task as a draft to resume later."),
                        fontSize = 12.sp,
                        color = MaterialTheme.colorScheme.onSurface
                    )
                    Spacer(Modifier.height(10.dp))
                    Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Button(
                            onClick = {
                                if (vm.saveDraft()) {
                                    vm.toast(msgDraftSaved)
                                    vm.reset()
                                } else {
                                    vm.toast(msgDraftFail)
                                }
                            },
                            modifier = Modifier.fillMaxWidth(),
                            shape = RoundedCornerShape(10.dp)
                        ) {
                            Text(T("保留草稿并返回主界面", "Save draft and go Home"), fontSize = 13.sp)
                        }
                        TextButton(
                            onClick = { vm.reset() },
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            Text(T("不保留，直接返回主界面", "Discard and go Home"), fontSize = 13.sp)
                        }
                        TextButton(
                            onClick = { leaveAsk = false },
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            Text(T("继续编辑（取消返回）", "Keep editing (cancel)"), fontSize = 13.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun Stat(label: String, value: String) {
    Column {
        Text(
            value,
            fontSize = 18.sp,
            fontWeight = FontWeight.Bold,
            color = MaterialTheme.colorScheme.onSurface
        )
        Text(label, fontSize = 11.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
    }
}
