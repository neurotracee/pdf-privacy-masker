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
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.KeyboardArrowDown
import androidx.compose.material.icons.filled.KeyboardArrowLeft
import androidx.compose.material.icons.filled.KeyboardArrowRight
import androidx.compose.material.icons.filled.KeyboardArrowUp
import androidx.compose.material.icons.filled.ArrowBack
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Info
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
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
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
    initialListOpen: Boolean = false,
    testDragAt: Offset? = null
) {
    var fullPreview by remember { mutableStateOf(false) }
    var editMode by remember(vm.docKey) { mutableStateOf(0) }
    var listOpen by remember { mutableStateOf(initialListOpen) }
    var whiteOpen by remember { mutableStateOf(false) }
    var repOpen by remember { mutableStateOf(false) }
    var styleOpen by remember { mutableStateOf(false) }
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
            // 设置胶囊：打码效果 / 姓名 / 白名单 / 替换
            Row(
                Modifier.fillMaxWidth().horizontalScroll(rememberScrollState())
                    .padding(horizontal = 12.dp, vertical = 8.dp),
                horizontalArrangement = Arrangement.spacedBy(6.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                UiChip(T("◉ " + StyleLabel(AppPrefs.maskStyle), "◉ " + StyleLabel(AppPrefs.maskStyle))) { styleOpen = true }
                UiChip(
                    T(if (vm.effectiveNameFull(vm.current)) "姓氏已遮" else "保留姓氏",
                      if (vm.effectiveNameFull(vm.current)) "Surname masked" else "Keep surname"),
                    active = vm.effectiveNameFull(vm.current)
                ) { vm.updateNameFull(!vm.effectiveNameFull(vm.current)) }
                UiChip(T("白名单", "White list") + (vm.docWhite.size + AppPrefs.whiteGlobal.size).let { if (it > 0) " $it" else "" }) { whiteOpen = true }
                val repMode = vm.replaceMode()
                UiChip(
                    (if (repMode == ReplaceBook.MODE_PLACEHOLDER) T("占位符", "Placeholder") else T("替换", "Replace"))
                            + (if (vm.docReplaceMap.isNotEmpty()) " ${vm.docReplaceMap.size}" else ""),
                    active = vm.docReplaceMap.isNotEmpty() || repMode != ReplaceBook.MODE_OFF
                ) { repOpen = true }
            }
            if (styleOpen) {
                MaskStyleDialog(current = AppPrefs.maskStyle, onPick = { AppPrefs.updateMaskStyle(it) }, onClose = { styleOpen = false })
            }
            if (whiteOpen) WhiteDialog(vm) { whiteOpen = false }
            if (repOpen) ReplaceDialog(vm) { repOpen = false }

            // 画布：只保留悬浮在手势区上的小按钮，不占用预览高度
            Box(Modifier.weight(1f).fillMaxWidth()) {
                PreviewPane(vm, Modifier.fillMaxSize(), editMode, onExpand = { fullPreview = true }, testDragAt = testDragAt)
                if (editMode == 1 || editMode == 2) {
                    Surface(
                        modifier = Modifier.align(Alignment.TopCenter).padding(top = 8.dp),
                        shape = RoundedCornerShape(99.dp),
                        color = MaterialTheme.colorScheme.primary.copy(alpha = 0.94f)
                    ) {
                        Text(
                            if (editMode == 1) T("框选模式 · 拖动要打码的区域", "Box mode · drag to mark")
                            else T("橡皮模式 · 拖动恢复误框处", "Erase mode · drag to restore"),
                            fontSize = 11.5.sp, color = Color.White,
                            modifier = Modifier.padding(horizontal = 12.dp, vertical = 6.dp)
                        )
                    }
                }
                Text(
                    T("OCR 本机识别", "OCR on-device"), fontSize = 10.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.align(Alignment.TopStart).padding(start = 12.dp, top = 10.dp)
                        .clip(RoundedCornerShape(99.dp)).background(MaterialTheme.colorScheme.surface.copy(alpha = 0.9f))
                        .padding(horizontal = 8.dp, vertical = 4.dp)
                )
                Surface(
                    onClick = { fullPreview = true },
                    modifier = Modifier.align(Alignment.TopEnd).padding(end = 12.dp, top = 10.dp).size(34.dp),
                    shape = RoundedCornerShape(10.dp),
                    color = MaterialTheme.colorScheme.surface.copy(alpha = 0.94f),
                    shadowElevation = 2.dp
                ) { Box(contentAlignment = Alignment.Center) { Text("⤢", fontSize = 15.sp, color = MaterialTheme.colorScheme.onSurfaceVariant) } }

                // 底部悬浮工具坞：查看 / 框选 / 橡皮 / 撤销 / 恢复
                Surface(
                    modifier = Modifier.align(Alignment.BottomCenter).padding(bottom = 10.dp),
                    shape = RoundedCornerShape(14.dp),
                    color = MaterialTheme.colorScheme.surface,
                    shadowElevation = 6.dp
                ) {
                    Row(Modifier.padding(horizontal = 4.dp, vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                        DockTool(T("查看", "View"), "✥", editMode == 0) { editMode = 0 }
                        DockTool(T("框选", "Box"), "▢", editMode == 1) { editMode = if (editMode == 1) 0 else 1 }
                        DockTool(T("橡皮", "Erase"), "◺", editMode == 2) { editMode = if (editMode == 2) 0 else 2 }
                        Box(Modifier.width(1.dp).height(20.dp).background(MaterialTheme.colorScheme.outline.copy(alpha = 0.4f)).padding(horizontal = 2.dp))
                        val undoOk = T("已撤销上一步", "Step undone"); val undoNone = T("没有可撤销的操作", "Nothing to undo")
                        val redoOk = T("已恢复下一步", "Step restored"); val redoNone = T("没有可恢复的操作", "Nothing to redo")
                        IconButton(onClick = { vm.toast(if (vm.undo()) undoOk else undoNone) }, enabled = vm.undoDepth > 0, modifier = Modifier.size(34.dp)) {
                            Text("↶", fontSize = 16.sp, color = if (vm.undoDepth > 0) MaterialTheme.colorScheme.onSurfaceVariant else MaterialTheme.colorScheme.outline)
                        }
                        IconButton(onClick = { vm.toast(if (vm.redo()) redoOk else redoNone) }, enabled = vm.redoDepth > 0, modifier = Modifier.size(34.dp)) {
                            Text("↷", fontSize = 16.sp, color = if (vm.redoDepth > 0) MaterialTheme.colorScheme.onSurfaceVariant else MaterialTheme.colorScheme.outline)
                        }
                    }
                }
            }
            // 翻页条：页览 / 上一页 / 当前页 / 下一页 / 适应
            Row(
                Modifier.fillMaxWidth().height(44.dp).padding(horizontal = 10.dp),
                verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Row(Modifier.clip(RoundedCornerShape(9.dp)).clickable { listOpen = true }.padding(horizontal = 4.dp, vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                    Text("▦", fontSize = 15.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    Spacer(Modifier.width(4.dp))
                    Text(T("页览", "Pages"), fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                Row(verticalAlignment = Alignment.CenterVertically) {
                    IconButton(onClick = { vm.goPage(vm.current - 1) }, enabled = vm.current > 0, modifier = Modifier.size(34.dp)) {
                        Icon(Icons.Filled.KeyboardArrowLeft, null, modifier = Modifier.size(22.dp),
                            tint = if (vm.current > 0) MaterialTheme.colorScheme.onSurfaceVariant else MaterialTheme.colorScheme.outline)
                    }
                    Surface(onClick = { listOpen = true }, shape = RoundedCornerShape(8.dp), color = Color.Transparent) {
                        Text("${vm.current + 1} / ${vm.pages.size}", fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold,
                            color = MaterialTheme.colorScheme.onSurface, modifier = Modifier.padding(horizontal = 8.dp, vertical = 5.dp))
                    }
                    IconButton(onClick = { vm.goPage(vm.current + 1) }, enabled = vm.current < vm.pages.size - 1, modifier = Modifier.size(34.dp)) {
                        Icon(Icons.Filled.KeyboardArrowRight, null, modifier = Modifier.size(22.dp),
                            tint = if (vm.current < vm.pages.size - 1) MaterialTheme.colorScheme.onSurfaceVariant else MaterialTheme.colorScheme.outline)
                    }
                }
                Row(Modifier.padding(end = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                    Text("⤢", fontSize = 14.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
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
                onExport = { moreOpen = false; onExport() },
                onEffect = { moreOpen = false; vm.loadEffectPreview(); effectOpen = true },
                onFull = { moreOpen = false; fullPreview = true },
                onSettings = { moreOpen = false; onSettings?.invoke() },
                onAbout = { moreOpen = false; onAbout?.invoke() }
            )
        }
    }
}

@Composable
private fun UiChip(text: String, active: Boolean = false, onClick: () -> Unit) {
    Surface(
        onClick = onClick,
        shape = RoundedCornerShape(10.dp),
        color = if (active) MaterialTheme.colorScheme.primary.copy(alpha = 0.12f) else MaterialTheme.colorScheme.surface,
        border = BorderStroke(1.dp, if (active) MaterialTheme.colorScheme.primary.copy(alpha = 0.45f) else MaterialTheme.colorScheme.outline.copy(alpha = 0.4f))
    ) {
        Row(Modifier.height(34.dp).padding(horizontal = 10.dp), verticalAlignment = Alignment.CenterVertically) {
            Text(text, fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold,
                color = if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurface, maxLines = 1)
            Spacer(Modifier.width(3.dp))
            Text("⌄", fontSize = 10.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}

@Composable
private fun DockTool(label: String, icon: String, active: Boolean, onClick: () -> Unit) {
    Column(
        Modifier.width(48.dp).clip(RoundedCornerShape(9.dp))
            .background(if (active) MaterialTheme.colorScheme.primary.copy(alpha = 0.12f) else Color.Transparent)
            .clickable(onClick = onClick).padding(vertical = 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(icon, fontSize = 14.sp, color = if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurfaceVariant, lineHeight = 15.sp)
        Text(label, fontSize = 10.sp, fontWeight = FontWeight.SemiBold,
            color = if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurfaceVariant, lineHeight = 12.sp)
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
    onExport: () -> Unit,
    onEffect: () -> Unit,
    onFull: () -> Unit,
    onSettings: () -> Unit,
    onAbout: () -> Unit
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
                Column(Modifier.navigationBarsPadding().padding(horizontal = 18.dp, vertical = 16.dp)) {
                    Box(Modifier.align(Alignment.CenterHorizontally).width(36.dp).height(4.dp).clip(RoundedCornerShape(99.dp))
                        .background(MaterialTheme.colorScheme.outline.copy(alpha = 0.45f)))
                    Spacer(Modifier.height(14.dp))
                    Text(T("更多功能", "More"), fontSize = 18.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(8.dp))
                    MoreRow(T("手写体增强（实验）", "Handwriting (beta)"), T("可选下载模型，再扫一遍手写内容", "Optional model to catch handwriting")) { onHandwrite() }
                    MoreRow(T("查看效果", "Preview result"), T("真实渲染打码后的成品效果", "Render the masked result")) { onEffect() }
                    MoreRow(T("全屏查看", "Full screen"), T("放大查看当前页，仍可编辑", "View larger, still editable")) { onFull() }
                    MoreRow(T("重置到初始状态", "Reset to initial"), T("重新勾选全部、清掉手动框和擦除", "Restore auto result and clear edits")) {
                        val changed = vm.restoreDefaults(); vm.toast(if (changed) msgReset else msgAlready); onDismiss()
                    }
                    MoreRow(T("按页导出", "Export pages"), T("选择页面导出为 PDF 或图片", "Pick pages, export PDF or images")) { onExport() }
                    if (vm.stage == Stage.READY) {
                        MoreRow(T("设置", "Settings"), T("语言、主题、打码规则与更新", "Language, theme, rules and updates")) { onSettings() }
                        MoreRow(T("关于", "About"), T("版本、开源协议、日志与致谢", "Version, licence, logs and credits")) { onAbout() }
                    }
                    Spacer(Modifier.height(6.dp))
                    TextButton(onClick = onDismiss, modifier = Modifier.fillMaxWidth()) { Text(T("关闭", "Close")) }
                }
            }
        }
    }
}

@Composable
private fun MoreRow(title: String, sub: String, onClick: () -> Unit) {
    Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).clickable(onClick = onClick).padding(horizontal = 8.dp, vertical = 9.dp)) {
        Text(title, fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = MaterialTheme.colorScheme.onSurface)
        Spacer(Modifier.height(2.dp))
        Text(sub, fontSize = 11.5.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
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
    testDragAt: Offset? = null
) {
    val page = vm.current
    val pageText = vm.pages.getOrNull(page)
    // pointerInput 的 key 里不能放 editMode，否则一切换模式手势就会重建、
    // 正在拖的框会被打断；但手势块里的 lambda 是在注册那一刻捕获的，
    // 一直握着旧的 editMode —— 表现就是「切了按钮但行为没变，偶尔才对」。
    // rememberUpdatedState 给闭包一个永远指向最新值的引用，两头都不误。
    val editModeNow = rememberUpdatedState(editMode)
    BoxWithConstraints(
        modifier.background(MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.55f))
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
            val pad = 8.dp
            val availW = (maxWidth - pad * 2).coerceAtLeast(40.dp)
            val availH = (maxHeight - pad * 2).coerceAtLeast(40.dp)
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
            // 预览缩放与平移：双指捏合或按住拖动空白处；缩放后单指拖动改为平移，
            // 想画框就长按再拖——1 倍时行为完全不变，老用户的手感不会被打乱。
            var zoom by remember(page) { mutableFloatStateOf(1f) }
            var pan by remember(page) { mutableStateOf(Offset.Zero) }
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
                    .padding(pad),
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
                                        if (moved > slop) {
                                            // 单指只干一件事：画框。缩放后的移动交给双指，
                                            // 免得想拖动画框时页面先被推走。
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
                            bitmap = pageBmp,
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
                                    if (f.type == Kind.MANUAL) {
                                        // 手动框选：蓝色虚线，一眼看得出是手画的
                                        drawRect(
                                            color = if (on) Color(0x262563EB) else Color(0x1494A3B8),
                                            topLeft = tl, size = sz
                                        )
                                        drawRect(
                                            color = if (on) Color(0xFF2563EB) else Color(0xFF94A3B8),
                                            topLeft = tl, size = sz,
                                            style = Stroke(width = 1.8.dp.toPx(), pathEffect = dash)
                                        )
                                    } else {
                                        val fill = when {
                                            f.suspect -> Color(0x55F59E0B)
                                            on -> Color(0x66E5484D)
                                            else -> Color(0x3394A3B8)
                                        }
                                        val stroke = when {
                                            f.suspect -> Color(0xFFB45309)
                                            on -> Color(0xFFE5484D)
                                            else -> Color(0xFF94A3B8)
                                        }
                                        drawRect(color = fill, topLeft = tl, size = sz)
                                        if (on) {
                                            drawRect(
                                                color = stroke,
                                                topLeft = tl, size = sz,
                                                style = Stroke(width = 0.8f)
                                            )
                                        }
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
            if (vm.pages.size > 1) {
                PageArrow(
                    left = true,
                    enabled = page > 0,
                    onClick = { vm.goPage(page - 1) },
                    modifier = Modifier.align(Alignment.CenterStart).padding(start = 6.dp)
                )
                PageArrow(
                    left = false,
                    enabled = page < vm.pages.size - 1,
                    onClick = { vm.goPage(page + 1) },
                    modifier = Modifier.align(Alignment.CenterEnd).padding(end = 6.dp)
                )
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
    Dialog(
        onDismissRequest = onClose,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(
            Modifier
                .fillMaxSize()
                .padding(0.dp),
            color = Color(0xFF0B0F14)
        ) {
            Box(Modifier.fillMaxSize()) {
                // 放大视图里同样能画框 / 擦除：以前这里写死 0，用户在这里拉框永远
                // 只会加手动框，橡皮擦看起来像完全没做——就是那个「点了橡皮擦还在框选」。
                PreviewPane(vm, Modifier.fillMaxSize(), editMode, onExpand = {})
                Row(
                    Modifier
                        .align(Alignment.TopStart)
                        .padding(10.dp),
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    ModeChip(
                        on = editMode == 1,
                        label = if (editMode == 1) T("✓ 手动框选", "✓ Box") else T("手动框选", "Box")
                    ) { onEditMode(if (editMode == 1) 0 else 1) }
                    ModeChip(
                        on = editMode == 2,
                        label = if (editMode == 2) T("✓ 橡皮擦", "✓ Erase") else T("橡皮擦", "Erase")
                    ) { onEditMode(if (editMode == 2) 0 else 2) }
                    // 全屏里同样提供撤销/恢复与剩余步数，不必退回主界面
                    TextButton(
                        onClick = { vm.undo() },
                        enabled = vm.undoDepth > 0,
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .background(Color(0x66000000)),
                        colors = ButtonDefaults.textButtonColors(
                            contentColor = Color.White,
                            disabledContentColor = Color(0x66FFFFFF)
                        )
                    ) {
                        Text(
                            T("↶ 撤销", "↶ Undo") + if (vm.undoDepth > 0) " (${vm.undoDepth})" else "",
                            fontSize = 12.sp
                        )
                    }
                    TextButton(
                        onClick = { vm.redo() },
                        enabled = vm.redoDepth > 0,
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .background(Color(0x66000000)),
                        colors = ButtonDefaults.textButtonColors(
                            contentColor = Color.White,
                            disabledContentColor = Color(0x66FFFFFF)
                        )
                    ) {
                        Text(
                            T("↷ 恢复", "↷ Redo") + if (vm.redoDepth > 0) " (${vm.redoDepth})" else "",
                            fontSize = 12.sp
                        )
                    }
                }
                IconButton(
                    onClick = onClose,
                    modifier = Modifier
                        .align(Alignment.TopEnd)
                        .padding(10.dp)
                        .size(38.dp)
                        .clip(RoundedCornerShape(19.dp))
                        .background(Color(0x66000000))
                ) {
                    Icon(Icons.Filled.Close, T("关闭", "Close"), tint = Color.White, modifier = Modifier.size(20.dp))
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
