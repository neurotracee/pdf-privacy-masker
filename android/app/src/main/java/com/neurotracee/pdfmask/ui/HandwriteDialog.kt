package com.neurotracee.pdfmask.ui

import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.neurotracee.pdfmask.AppViewModel
import com.neurotracee.pdfmask.core.HandwriteModel
import kotlinx.coroutines.delay

/** 手写体增强（实验）：可选下载 v6 模型，选定全部页或自选页做增量复扫。 */
@Composable
fun HandwriteDialog(vm: AppViewModel, onClose: () -> Unit) {
    var allPages by remember { mutableStateOf(true) }
    var picked by remember { mutableStateOf(setOf<Int>()) }
    LaunchedEffect(Unit) { vm.refreshHandwrite() }
    LaunchedEffect(vm.hwRunning) {
        while (vm.hwRunning) {
            delay(300)
            vm.refreshHandwrite()
        }
    }
    AlertDialog(
        onDismissRequest = { if (!vm.hwRunning) onClose() },
        title = { Text(T("手写体增强（实验）", "Handwritten enhance (experimental)")) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState())) {
                Text(
                    T(
                        "模型：PP-OCRv6_small 手写增强模型（约 24.9 MB，Apache-2.0）。\n" +
                            "来源：GitHub、Gitee、CNB、AtomGit 公开 Release，只下载模型、不上传文档；" +
                            "存放于应用私有目录，升级不会丢失。",
                        "Model: PP-OCRv6_small handwritten pack (~24.9 MB, Apache-2.0).\n" +
                            "Source: public GitHub / Gitee / CNB / AtomGit releases; downloads the model only, never uploads your document; " +
                            "stored in app-private storage so updates do not lose it."
                    ),
                    fontSize = 12.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                if (vm.hwRunning) {
                    val frac = if (HandwriteModel.SIZE > 0) (vm.hwDone.toFloat() / HandwriteModel.SIZE).coerceIn(0f, 1f) else 0f
                    LinearProgressIndicator(progress = frac, modifier = Modifier.fillMaxWidth().padding(top = 10.dp))
                    Text(
                        "${(frac * 100).toInt()}% · ${"%.1f".format(vm.hwDone / 1048576f)} / 24.9 MB",
                        fontSize = 12.sp,
                        modifier = Modifier.padding(top = 4.dp)
                    )
                }
                if (vm.hwError.isNotBlank()) {
                    Text(T("上次下载失败：", "Last download failed: ") + vm.hwError,
                        color = MaterialTheme.colorScheme.error, fontSize = 12.sp,
                        modifier = Modifier.padding(top = 6.dp))
                }
                if (vm.hwReady) {
                    Text(T("扫描范围", "Pages to scan"), fontSize = 12.5.sp,
                        modifier = Modifier.padding(top = 10.dp))
                    Row {
                        TextButton(onClick = { allPages = true }) {
                            Text((if (allPages) "● " else "○ ") + T("全部页面", "All pages"), fontSize = 12.5.sp)
                        }
                        TextButton(onClick = { allPages = false }) {
                            Text((if (!allPages) "● " else "○ ") + T("自选页面", "Pick pages"), fontSize = 12.5.sp)
                        }
                    }
                    if (!allPages) {
                        vm.pages.indices.chunked(6).forEach { row ->
                            Row {
                                row.forEach { i ->
                                    TextButton(onClick = {
                                        picked = if (i in picked) picked - i else picked + i
                                    }, contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 6.dp, vertical = 0.dp)) {
                                        Text((if (i in picked) "✓" else "") + "${i + 1}", fontSize = 12.5.sp)
                                    }
                                }
                            }
                        }
                    }
                    Text(
                        T("只追加新命中（清单标注「手写」），不删除、不重复已有结果；撤销可整批撤回，橡皮擦/双击取消/手动框选照常可用。",
                            "Only new items are added (tagged “handwritten”); nothing is removed or duplicated. " +
                                "Undo reverts the whole batch; eraser, double-tap cancel and manual boxes keep working."),
                        fontSize = 11.5.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(top = 8.dp)
                    )
                } else if (!vm.hwRunning) {
                    Text(
                        T("首次使用需下载手写增强模型包；实验功能，准确率有限，认不出的手写仍可手动框选。",
                            "First use downloads the handwritten-enhance model pack. This is experimental: " +
                                "accuracy is limited, and manual boxes still cover anything it misses."),
                        fontSize = 12.sp,
                        modifier = Modifier.padding(top = 10.dp)
                    )
                }
            }
        },
        confirmButton = {
            if (vm.hwReady) {
                TextButton(
                    onClick = {
                        vm.handwriteScan(if (allPages) null else picked)
                        onClose()
                    },
                    enabled = vm.pages.isNotEmpty() && (allPages || picked.isNotEmpty())
                ) { Text(T("开始扫描", "Start scan")) }
            } else {
                TextButton(onClick = { vm.startHandwriteDownload() }, enabled = !vm.hwRunning) {
                    Text(if (vm.hwRunning) T("下载中…", "Downloading…") else T("下载并继续", "Download and continue"))
                }
            }
        },
        dismissButton = {
            TextButton(onClick = onClose, enabled = !vm.hwRunning) { Text(T("取消", "Cancel")) }
        }
    )
}
