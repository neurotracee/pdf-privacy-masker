package com.neurotracee.pdfmask.ui

import android.graphics.Bitmap
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Divider
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.neurotracee.pdfmask.core.PageExport

/**
 * 按页导出：看大图选页 + 选导出方式。
 *
 * 交互上的几个要点：
 * 1. 每页显示**足够大的真实缩略图**（两列布局、整页 FIT）。只给页码用户不知道
 *    自己点的是哪一页，图太小同样等于没有。缩略图按需渲染：网格只组合可见格子，
 *    几百页也不会一次性全画。
 * 2. 页码按**点选顺序**记录，选中卡右上角的小数字就是最终排列顺序——
 *    用户先点 3 再点 1，导出来就是 3、1。
 * 3. 重复点同一页就是取消该页，天然不会出现重复页；越界页在打开时和
 *    确认前各洗一次（恢复草稿后文档可能变短）。
 * 4. 一页都没选时确认按钮是灰的，旁边直接写清原因，不会点了没反应。
 */
@Composable
fun PageExportDialog(
    total: Int,
    initial: List<Int> = emptyList(),
    /** 取某一页的缩略图（可能还没渲染好，返回 null 时显示占位） */
    thumb: (Int) -> Bitmap? = { null },
    /** 请求渲染某一页的缩略图 */
    onNeedThumb: (Int) -> Unit = {},
    /** 仅截图/预览用：初始导出方式与图片格式 */
    initialMode: Int = PageExport.MODE_MERGED,
    initialFormat: Int = PageExport.FMT_PNG,
    onCancel: () -> Unit,
    onConfirm: (pages: List<Int>, mode: Int, imageFormat: Int) -> Unit
) {
    Dialog(
        onDismissRequest = onCancel,
        properties = DialogProperties(usePlatformDefaultWidth = false)
    ) {
        Surface(
            shape = RoundedCornerShape(18.dp),
            color = MaterialTheme.colorScheme.surface,
            modifier = Modifier
                .fillMaxWidth(0.94f)
                .widthIn(max = 560.dp)
                // 接近满屏高度：把纵向空间让给缩略图
                .fillMaxHeight(0.9f)
        ) {
            PageExportPanel(
                total = total,
                initial = initial,
                thumb = thumb,
                onNeedThumb = onNeedThumb,
                initialMode = initialMode,
                initialFormat = initialFormat,
                onCancel = onCancel,
                onConfirm = onConfirm
            )
        }
    }
}

@Composable
fun PageExportPanel(
    total: Int,
    initial: List<Int> = emptyList(),
    thumb: (Int) -> Bitmap? = { null },
    onNeedThumb: (Int) -> Unit = {},
    initialMode: Int = PageExport.MODE_MERGED,
    initialFormat: Int = PageExport.FMT_PNG,
    onCancel: () -> Unit,
    onConfirm: (pages: List<Int>, mode: Int, imageFormat: Int) -> Unit
) {
    // 清洗一次：越界页、重复页在进来时就剔掉，顺序保持用户原来的点选顺序
    val picked = remember(total) {
        mutableStateListOf<Int>().apply { addAll(PageExport.sanitize(initial, total)) }
    }
    var mode by remember { mutableStateOf(initialMode) }
    var imageFormat by remember { mutableStateOf(initialFormat) }
    val usable = total.coerceAtLeast(0)
    val canExport = usable > 0 && picked.isNotEmpty()
    val fileCount = PageExport.fileCount(picked, mode)

    Column(Modifier.padding(horizontal = 18.dp, vertical = 16.dp)) {
        Text(
            T("按页导出", "Export pages"),
            fontSize = 18.sp,
            fontWeight = FontWeight.Bold,
            color = MaterialTheme.colorScheme.onSurface
        )
        Spacer(Modifier.height(4.dp))
        Text(
            T(
                "点缩略图选择要导出的页，按点选顺序排列；再点一次取消。",
                "Tap a page preview to pick it — pages keep the order you tapped. " +
                    "Tap again to remove."
            ),
            fontSize = 12.sp,
            lineHeight = 17.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
        Spacer(Modifier.height(10.dp))

        if (usable <= 0) {
            Text(
                T("这份文档没有可导出的页面。", "This document has no pages to export."),
                fontSize = 13.sp,
                color = MaterialTheme.colorScheme.error,
                modifier = Modifier.weight(1f)
            )
        } else {
            PageGrid(
                usable = usable,
                picked = picked,
                thumb = thumb,
                onNeedThumb = onNeedThumb,
                onToggle = { i -> if (picked.contains(i)) picked.remove(i) else picked.add(i) },
                onAll = {
                    if (picked.size == usable) picked.clear()
                    else {
                        picked.clear()
                        for (i in 0 until usable) picked.add(i)
                    }
                },
                onReverse = { picked.reverse() },
                modifier = Modifier.weight(1f)
            )
        }

        Spacer(Modifier.height(8.dp))
        Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.4f))
        Spacer(Modifier.height(8.dp))

        // 导出方式压成一行小卡片，把纵向空间留给缩略图
        Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            ExportModeChip(
                T("合并 PDF", "Merge PDF"),
                mode == PageExport.MODE_MERGED,
                Modifier.weight(1f)
            ) { mode = PageExport.MODE_MERGED }
            ExportModeChip(
                T("每页 PDF", "PDF each"),
                mode == PageExport.MODE_PAGE_PDFS,
                Modifier.weight(1f)
            ) { mode = PageExport.MODE_PAGE_PDFS }
            ExportModeChip(
                T("每页图片", "Image each"),
                mode == PageExport.MODE_PAGE_IMAGES,
                Modifier.weight(1f)
            ) { mode = PageExport.MODE_PAGE_IMAGES }
        }
        if (PageExport.isImage(mode)) {
            Spacer(Modifier.height(6.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    T("图片格式", "Format"),
                    fontSize = 11.5.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                Spacer(Modifier.width(8.dp))
                FormatChip(T("PNG 无损", "PNG"), imageFormat == PageExport.FMT_PNG) {
                    imageFormat = PageExport.FMT_PNG
                }
                Spacer(Modifier.width(6.dp))
                FormatChip(T("JPG 小体积", "JPG"), imageFormat == PageExport.FMT_JPG) {
                    imageFormat = PageExport.FMT_JPG
                }
            }
        }

        Spacer(Modifier.height(6.dp))
        Text(
            exportNote(picked.size, mode, fileCount, imageFormat),
            fontSize = 11.5.sp,
            lineHeight = 16.sp,
            color = if (picked.isEmpty()) MaterialTheme.colorScheme.error
            else MaterialTheme.colorScheme.onSurfaceVariant
        )

        Spacer(Modifier.height(6.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.End) {
            TextButton(onClick = onCancel) {
                Text(T("取消", "Cancel"), fontSize = 13.sp)
            }
            Spacer(Modifier.width(8.dp))
            Button(
                onClick = {
                    // 确认前再洗一次：按钮灰着的时候用户也可能改过选页
                    onConfirm(PageExport.sanitize(picked, usable), mode, imageFormat)
                },
                enabled = canExport,
                shape = RoundedCornerShape(10.dp),
                colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.primary)
            ) {
                Text(
                    if (fileCount > 1) T("导出 $fileCount 个文件", "Export $fileCount files")
                    else T("导出", "Export"),
                    fontSize = 13.sp
                )
            }
        }
    }
}

/** 底部那行说明：说清楚「这次会产生几个什么文件」 */
@Composable
private fun exportNote(
    pickedCount: Int,
    mode: Int,
    fileCount: Int,
    imageFormat: Int
): String {
    val ext = PageExport.imageExt(imageFormat).uppercase()
    return when {
        pickedCount <= 0 ->
            T("还没有选择页面，先点上面的缩略图。", "No page picked yet — tap a preview above.")
        pickedCount == 1 && PageExport.isImage(mode) ->
            T("将导出 1 张 $ext 图片。", "1 $ext image will be created.")
        pickedCount == 1 && mode == PageExport.MODE_MERGED ->
            T("将导出 1 个单页 PDF。", "1 single-page PDF will be created.")
        fileCount == 1 ->
            T("将导出 1 个 PDF（共 $pickedCount 页）。", "1 PDF with $pickedCount pages.")
        else ->
            T(
                "将导出 $pickedCount 个文件，保存时需要选一个文件夹。",
                "$pickedCount files will be created in one folder you choose."
            )
    }
}

/** 缩略图网格（两列大图）+ 全选 / 倒序 */
@Composable
private fun PageGrid(
    usable: Int,
    picked: List<Int>,
    thumb: (Int) -> Bitmap?,
    onNeedThumb: (Int) -> Unit,
    onToggle: (Int) -> Unit,
    onAll: () -> Unit,
    onReverse: () -> Unit,
    modifier: Modifier = Modifier
) {
    Column(modifier) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                T("共 $usable 页 · 已选 ${picked.size} 页", "$usable pages · ${picked.size} picked"),
                fontSize = 12.sp,
                fontWeight = FontWeight.Medium,
                color = MaterialTheme.colorScheme.onSurface,
                modifier = Modifier.weight(1f)
            )
            TextButton(onClick = onAll) {
                Text(
                    if (picked.size == usable) T("清空", "Clear") else T("全选", "All"),
                    fontSize = 12.5.sp
                )
            }
            if (picked.size > 1) {
                TextButton(onClick = onReverse) {
                    Text(T("倒序", "Reverse"), fontSize = 12.5.sp)
                }
            }
        }
        Spacer(Modifier.height(4.dp))

        LazyVerticalGrid(
            columns = GridCells.Fixed(2),
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f),
            horizontalArrangement = Arrangement.spacedBy(10.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            items(count = usable, key = { it }) { i ->
                PageCell(
                    page = i,
                    order = picked.indexOf(i),
                    thumb = thumb(i),
                    onNeedThumb = { onNeedThumb(i) }
                ) { onToggle(i) }
            }
        }
    }
}

/**
 * 一页的缩略图卡：大图 + 页码，选中时描边加粗、右上角标出排列顺序。
 * 按 A4 宽高比显示整页内容（FIT，不裁切），能看清是哪一页。
 */
@Composable
private fun PageCell(
    page: Int,
    order: Int,
    thumb: Bitmap?,
    onNeedThumb: () -> Unit,
    onClick: () -> Unit
) {
    val on = order >= 0
    val primary = MaterialTheme.colorScheme.primary
    // 只对「滚到可见范围」的格子请求渲染，几百页也不会一次性全画
    LaunchedEffect(page) { onNeedThumb() }

    Surface(
        shape = RoundedCornerShape(10.dp),
        color = MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.35f),
        border = BorderStroke(
            if (on) 2.dp else 1.dp,
            if (on) primary else MaterialTheme.colorScheme.outline.copy(alpha = 0.55f)
        ),
        modifier = Modifier
            .fillMaxWidth()
            .aspectRatio(0.72f)
            .clickable { onClick() }
    ) {
        Box(Modifier.fillMaxSize()) {
            if (thumb != null) {
                Image(
                    bitmap = thumb.asImageBitmap(),
                    contentDescription = T("第 ${page + 1} 页", "Page ${page + 1}"),
                    modifier = Modifier.fillMaxSize(),
                    contentScale = ContentScale.Fit
                )
            } else {
                Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                    Text(
                        T("第 ${page + 1} 页", "Page ${page + 1}"),
                        fontSize = 12.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
            }
            // 页码常驻左下角：缩略图看不清字的时候，靠这个也知道是第几页。
            //
            // 颜色写死成「黑底白字」，不跟主题走：以前底色用 scrim、字色用
            // inverseOnSurface，深色主题下这两个都是黑的（scrim 黑、inverseOnSurface
            // 也是黑），半透明黑底上压黑字——落在浅灰的纸面上几乎看不见。
            // 缩略图底色是任意的（纸白、灰、阴影都有），只有不透明的黑底 + 白字
            // 才能在每一种背景上都读得出来。
            Box(
                Modifier
                    .align(Alignment.BottomStart)
                    .padding(5.dp)
                    .background(Color(0xE6000000), RoundedCornerShape(5.dp))
                    .border(0.5.dp, Color(0x33FFFFFF), RoundedCornerShape(5.dp))
                    .padding(horizontal = 6.dp, vertical = 1.dp)
            ) {
                Text(
                    T("第 ${page + 1} 页", "P${page + 1}"),
                    fontSize = 10.sp,
                    fontWeight = FontWeight.Bold,
                    color = Color.White
                )
            }
            if (on) {
                Box(
                    Modifier
                        .align(Alignment.TopEnd)
                        .padding(5.dp)
                        .size(20.dp)
                        .background(primary, CircleShape),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        "${order + 1}",
                        fontSize = 10.sp,
                        fontWeight = FontWeight.Bold,
                        color = MaterialTheme.colorScheme.onPrimary
                    )
                }
            }
        }
    }
}

/** 导出方式的一枚小卡片（合并 / 每页 PDF / 每页图片） */
@Composable
private fun ExportModeChip(
    label: String,
    on: Boolean,
    modifier: Modifier = Modifier,
    onClick: () -> Unit
) {
    val primary = MaterialTheme.colorScheme.primary
    Surface(
        shape = RoundedCornerShape(9.dp),
        color = if (on) primary.copy(alpha = 0.12f)
        else MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.3f),
        border = BorderStroke(
            if (on) 1.5.dp else 1.dp,
            if (on) primary else MaterialTheme.colorScheme.outline.copy(alpha = 0.5f)
        ),
        modifier = modifier.clickable { onClick() }
    ) {
        Text(
            label,
            fontSize = 12.sp,
            fontWeight = if (on) FontWeight.SemiBold else FontWeight.Normal,
            color = if (on) primary else MaterialTheme.colorScheme.onSurfaceVariant,
            textAlign = TextAlign.Center,
            modifier = Modifier
                .fillMaxWidth()
                .padding(vertical = 8.dp)
        )
    }
}

/** 图片格式：PNG 无损 / JPEG 体积小 */
@Composable
private fun FormatChip(label: String, on: Boolean, onClick: () -> Unit) {
    val primary = MaterialTheme.colorScheme.primary
    Surface(
        shape = RoundedCornerShape(8.dp),
        color = if (on) primary.copy(alpha = 0.12f) else MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.3f),
        border = BorderStroke(
            1.dp,
            if (on) primary else MaterialTheme.colorScheme.outline.copy(alpha = 0.5f)
        ),
        modifier = Modifier.clickable { onClick() }
    ) {
        Text(
            label,
            fontSize = 11.sp,
            fontWeight = if (on) FontWeight.SemiBold else FontWeight.Normal,
            color = if (on) primary else MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(horizontal = 9.dp, vertical = 4.dp)
        )
    }
}
