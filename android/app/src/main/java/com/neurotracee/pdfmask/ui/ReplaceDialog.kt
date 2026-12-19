package com.neurotracee.pdfmask.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.AssistChip
import androidx.compose.material3.Checkbox
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.neurotracee.pdfmask.AppPrefs
import com.neurotracee.pdfmask.AppViewModel
import com.neurotracee.pdfmask.core.ReplaceBook

/**
 * 统一替换 / 占位符：把敏感内容换成看不出原意的中性文字。
 *
 * 三种模式：
 *  - 打码：维持现状，涂马赛克（默认）
 *  - 替换：姓名→甲某/乙某…，其余类型仍打码
 *  - 占位符：姓名→〔人01〕〔人02〕…，便于对照而完全不露原意
 *
 * 自定义映射优先于预设，且分「仅本文档 / 全局」两个范围：
 * 全局写进偏好，以后打开的每份文件都按同一张表替换——这正是
 * 「批量导入多份 PDF 上下文一致」的前提。
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ReplaceDialog(vm: AppViewModel, onClose: () -> Unit) {
    var from by remember { mutableStateOf("") }
    var to by remember { mutableStateOf("") }
    var global by remember { mutableStateOf(false) }
    // 第一次切到「替换/占位符」时先问范围；用户取消就什么都不改。
    var askOpen by remember { mutableStateOf(false) }
    var pendingMode by remember { mutableStateOf(ReplaceBook.MODE_OFF) }
    var rememberAsk by remember { mutableStateOf(true) }
    val oneId = vm.selected.firstOrNull() ?: -1
    val docMap = vm.docReplaceMap
    val globals = AppPrefs.replaceMap
    val mode = vm.replaceMode()

    fun chooseScope(scope: String, page: Int, id: Int) {
        vm.setReplaceMode(pendingMode)
        vm.resolveReplaceScope(scope, page, id, rememberAsk)
        askOpen = false
    }

    AlertDialog(
        onDismissRequest = onClose,
        title = { Text(T("统一替换", "Replace consistently"), fontSize = 16.sp) },
        text = {
            Column(Modifier.heightIn(max = 440.dp).verticalScroll(rememberScrollState())) {
                Text(
                    T("把敏感内容换成中性文字，同一份文件里同一个名字/企业永远换成同一个假名。",
                      "Swap sensitive text for neutral aliases; the same name or company always gets the same alias within a document."),
                    fontSize = 12.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                Text(
                    T("• 打码：涂马赛克/模糊，原文不可读（默认）\n" +
                      "• 替换：姓名→甲某/乙某…，企业→A公司/A集团（其余类型继续打码）\n" +
                      "• 占位符：姓名→〔人01〕、企业→〔企01〕，便于对照且不露原意",
                      "• Mask: mosaic/blur, original unreadable (default)\n" +
                      "• Replace: names → 甲某/乙某…, companies → A公司/A集团 (other types stay masked)\n" +
                      "• Placeholder: names → 〔人01〕, companies → 〔企01〕 for cross-reference"),
                    fontSize = 11.5.sp,
                    lineHeight = 17.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(top = 6.dp)
                )
                Row(
                    Modifier.fillMaxWidth().padding(top = 10.dp),
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    listOf(
                        ReplaceBook.MODE_OFF to T("打码", "Mask"),
                        ReplaceBook.MODE_NEUTRAL to T("替换", "Replace"),
                        ReplaceBook.MODE_PLACEHOLDER to T("占位符", "Placeholder")
                    ).forEach { (m, label) ->
                        FilterChip(
                            selected = mode == m,
                            onClick = {
                                if (m == ReplaceBook.MODE_OFF) {
                                    vm.setReplaceMode(m)
                                    askOpen = false
                                } else if (!vm.replaceAsked) {
                                    // 还没问过：只记下待定模式，等用户选范围后再真正切换
                                    pendingMode = m
                                    askOpen = true
                                } else {
                                    vm.setReplaceMode(m)
                                }
                            },
                            label = { Text(label, fontSize = 12.sp) }
                        )
                    }
                }
                if (askOpen) {
                    Column(Modifier.fillMaxWidth().padding(top = 6.dp)) {
                        Text(
                            T("这次替换的范围？", "Apply replacement to?"),
                            fontSize = 12.sp, fontWeight = FontWeight.Medium
                        )
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            TextButton(onClick = { chooseScope("all", -1, -1) }) {
                                Text(T("全部", "All"), fontSize = 12.sp)
                            }
                            TextButton(onClick = { chooseScope("page", vm.current, -1) }) {
                                Text(T("仅本页", "This page"), fontSize = 12.sp)
                            }
                            TextButton(
                                enabled = oneId >= 0,
                                onClick = { chooseScope("one", -1, oneId) }
                            ) {
                                Text(T("只这一个", "Just this one"), fontSize = 12.sp)
                            }
                        }
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Checkbox(checked = rememberAsk, onCheckedChange = { rememberAsk = it })
                            Text(
                                T("记住本次选择（以后不再问）", "Remember this choice (do not ask again)"),
                                fontSize = 11.sp
                            )
                        }
                        TextButton(onClick = { askOpen = false }) {
                            Text(T("取消", "Cancel"), fontSize = 11.sp)
                        }
                    }
                }
                Text(
                    T("自定义映射（优先于预设）", "Custom mapping (overrides presets)"),
                    fontSize = 12.sp,
                    fontWeight = FontWeight.Medium,
                    modifier = Modifier.padding(top = 12.dp)
                )
                Row(
                    Modifier.fillMaxWidth().padding(top = 4.dp),
                    horizontalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    OutlinedTextField(
                        value = from, onValueChange = { from = it.take(64) },
                        label = { Text(T("原文", "Original"), fontSize = 11.sp) },
                        singleLine = true, modifier = Modifier.weight(1f)
                    )
                    OutlinedTextField(
                        value = to, onValueChange = { to = it.take(64) },
                        label = { Text(T("改成", "Replace with"), fontSize = 11.sp) },
                        singleLine = true, modifier = Modifier.weight(1f)
                    )
                }
                Row(
                    Modifier.fillMaxWidth().padding(top = 6.dp),
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    FilterChip(
                        selected = !global,
                        onClick = { global = false },
                        label = { Text(T("仅本文档", "This doc"), fontSize = 11.sp) }
                    )
                    FilterChip(
                        selected = global,
                        onClick = { global = true },
                        label = { Text(T("全局", "Global"), fontSize = 11.sp) }
                    )
                    Spacer(Modifier.weight(1f))
                    TextButton(onClick = {
                        vm.addReplace(from, to, global)
                        from = ""; to = ""
                    }) { Text(T("添加", "Add"), fontSize = 12.sp) }
                }
                if (docMap.isNotEmpty()) {
                    Text(T("本文档", "This document"), fontSize = 11.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(top = 8.dp))
                    docMap.forEach { (k, v) ->
                        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                            AssistChip(
                                onClick = { vm.removeReplace(k) },
                                label = { Text("$k → $v  ×", fontSize = 11.sp) }
                            )
                        }
                    }
                }
                if (globals.isNotEmpty()) {
                    Text(T("全局（以后每份文件都生效）", "Global (applies to future files)"),
                        fontSize = 11.sp, color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(top = 8.dp))
                    globals.forEach { (k, v) ->
                        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                            Text("$k → $v", fontSize = 11.sp)
                        }
                    }
                }
            }
        },
        confirmButton = { TextButton(onClick = onClose) { Text(T("完成", "Done")) } }
    )
}
