package com.neurotracee.pdfmask.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.AssistChip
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

/**
 * 不打码关键词：命中的内容不做任何遮挡。
 *
 * 三个范围：
 *  - 本文档：这份文件的所有页都生效，导出后失效
 *  - 仅当页：只对当前页生效（页间同名的内容仍然会被打码）
 *  - 全局：写进偏好，以后打开的每份文件都生效
 *
 * 用来处理「单位名、公开的机构名、自己公司的名字」这类不需要遮蔽的内容，
 * 免得每次都要在清单里一个个取消勾选。
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun WhiteDialog(vm: AppViewModel, onClose: () -> Unit) {
    var text by remember { mutableStateOf("") }
    var scope by remember { mutableStateOf("doc") }   // doc / page / global
    val docWords = vm.docWhite
    val globals = AppPrefs.whiteGlobal

    AlertDialog(
        onDismissRequest = onClose,
        title = { Text(T("不打码关键词", "Keep-as-is keywords"), fontSize = 16.sp) },
        text = {
            Column(Modifier.heightIn(max = 420.dp).verticalScroll(rememberScrollState())) {
                Text(
                    T("输入不想打码的词（如单位名、公开机构名）。命中这些词的条目会标成灰色且默认不勾选。",
                      "Type words that should stay visible (company or public body names). Matches are greyed out and left unticked."),
                    fontSize = 12.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                OutlinedTextField(
                    value = text,
                    onValueChange = { text = it.take(64) },
                    singleLine = true,
                    label = { Text(T("关键词", "Keyword"), fontSize = 12.sp) },
                    modifier = Modifier.fillMaxWidth().padding(top = 10.dp),
                    shape = RoundedCornerShape(10.dp)
                )
                Row(
                    Modifier.fillMaxWidth().padding(top = 6.dp),
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    listOf(
                        Triple("doc", T("本文档", "This doc"), "doc"),
                        Triple("page", T("仅当页", "This page"), "page"),
                        Triple("global", T("全局", "Global"), "global")
                    ).forEach { (key, label, _) ->
                        FilterChip(
                            selected = scope == key,
                            onClick = { scope = key },
                            label = { Text(label, fontSize = 11.5.sp) }
                        )
                    }
                    TextButton(
                        onClick = {
                            vm.addWhite(text, scope, vm.current + 1)
                            text = ""
                        },
                        enabled = text.trim().isNotEmpty()
                    ) { Text(T("添加", "Add"), fontSize = 12.sp) }
                }
                if (docWords.isEmpty() && globals.isEmpty()) {
                    Text(
                        T("还没有设置。识别到的一切都会打码。",
                          "Nothing yet — everything detected gets masked."),
                        fontSize = 11.5.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(top = 8.dp)
                    )
                } else {
                    Text(
                        T("已设置", "Set"), fontSize = 11.5.sp,
                        fontWeight = FontWeight.Medium,
                        modifier = Modifier.padding(top = 10.dp, bottom = 4.dp)
                    )
                    docWords.forEach { e ->
                        AssistChip(
                            onClick = { vm.removeWhite(e.k, "doc", e.page) },
                            label = {
                                Text(
                                    e.k + if (e.page > 0) "  ·${T("第" + e.page + "页", "p" + e.page)}" else "",
                                    fontSize = 11.5.sp
                                )
                            },
                            modifier = Modifier.padding(end = 4.dp, bottom = 4.dp)
                        )
                    }
                    globals.forEach { k ->
                        AssistChip(
                            onClick = { vm.removeWhite(k, "global", 0) },
                            label = { Text(k + "  ·" + T("全局", "global"), fontSize = 11.5.sp) },
                            modifier = Modifier.padding(end = 4.dp, bottom = 4.dp)
                        )
                    }
                    TextButton(onClick = { vm.clearWhite() }) {
                        Text(T("全部清空", "Clear all"), fontSize = 11.5.sp)
                    }
                }
            }
        },
        confirmButton = {
            TextButton(onClick = onClose) { Text(T("完成", "Done"), fontSize = 13.sp) }
        }
    )
}
