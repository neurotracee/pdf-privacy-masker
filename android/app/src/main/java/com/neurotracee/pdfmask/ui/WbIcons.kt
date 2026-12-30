package com.neurotracee.pdfmask.ui

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.withTransform
import androidx.compose.ui.graphics.vector.PathParser
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.neurotracee.pdfmask.AppViewModel
import com.neurotracee.pdfmask.core.Mosaic

private val wbPathCache = HashMap<String, Path>()
private fun wbPath(d: String): Path = wbPathCache.getOrPut(d) { PathParser().parsePathString(d).toPath() }

private val WB_PATHS = mapOf(
    "chevL" to "M15 18l-6-6 6-6",
    "chevR" to "M9 18l6-6-6-6",
    "chevDown" to "M6 9l6 6 6-6",
    "close" to "M18 6L6 18M6 6l12 12",
    "expand" to "M8 3H3v5M16 3h5v5M8 21H3v-5M16 21h5v-5",
    // 注意：弧线标志位必须与坐标用空格分开（如 "0 0 1 3 0"），不能写成紧凑的 "013"——
    // 浏览器 SVG 能拆单字符标志位，但 Compose PathParser 会把 "013" 整体读成一个数，导致手掌/橡皮变形。
    "hand" to "M8 13V5.5a 1.5 1.5 0 0 1 3 0V12m0 -1.5v-6a 1.5 1.5 0 0 1 3 0V12m0 -1.5a 1.5 1.5 0 0 1 3 0V13m0 -1a 1.5 1.5 0 0 1 3 0v4.5c0 3.5-2.5 5.5-6 5.5h-1.5c-2 0-3.2-.8-4.5-2.5L5.5 15a 1.6 1.6 0 0 1 2.5-2L10 15",
    "eraser" to "M7 20l-4-4a 2 2 0 0 1 0 -2.8L12.2 4a 2 2 0 0 1 2.8 0l5 5a 2 2 0 0 1 0 2.8L13 18.8H8.5M7 20h14M8.5 8.5l7 7",
    "user" to "M12 12a4 4 0 100-8 4 4 0 000 8M4.5 21a7.5 7.5 0 0115 0",
    "shield" to "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3zM9 12l2 2 4-4",
    "swap" to "M7 4v16m0-16L3 8m4-4l4 4M17 20V4m0 16l4-4m-4 4l-4-4",
    "plus" to "M12 5v14M5 12h14",
    "minus" to "M5 12h14",
    "undo" to "M9 3L4 8l5 5M4 8h10a 6 6 0 0 1 0 12",
    "redo" to "M15 3l5 5-5 5M20 8H10a 6 6 0 0 0 0 12"
)

/** 定稿 HTML ICON_PATHS 同款线性图标：viewBox 24、stroke 1.8、round cap/join */
@Composable
fun WbSvg(kind: String, modifier: Modifier = Modifier, color: Color = Color(0xFF5D6B80)) {
    Canvas(modifier) {
        val s = size.minDimension / 24f
        withTransform({
            scale(s, s, Offset.Zero)
        }) {
            val st = Stroke(width = 1.8f, cap = StrokeCap.Round, join = StrokeJoin.Round)
            when (kind) {
                "style" -> {
                    drawCircle(color, radius = 8f, center = Offset(12f, 12f), style = st)
                    for (cx in listOf(10f, 14f)) for (cy in listOf(10f, 14f)) {
                        drawCircle(color, radius = 1.15f, center = Offset(cx, cy))
                    }
                }
                "info" -> {
                    drawCircle(color, radius = 9f, center = Offset(12f, 12f), style = st)
                    drawPath(wbPath("M12 11v6M12 7.2v.2"), color, style = st)
                }
                "box" -> {
                    drawRoundRect(
                        color = color,
                        topLeft = Offset(4f, 4f),
                        size = Size(16f, 16f),
                        cornerRadius = CornerRadius(2f, 2f),
                        style = Stroke(
                            width = 1.8f, cap = StrokeCap.Round, join = StrokeJoin.Round,
                            pathEffect = PathEffect.dashPathEffect(floatArrayOf(4f, 3f))
                        )
                    )
                }
                "eye" -> {
                    drawPath(wbPath("M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"), color, style = st)
                    drawCircle(color, radius = 3f, center = Offset(12f, 12f), style = st)
                }
                "pencil" -> {
                    drawPath(wbPath("M17 3l4 4L7 21H3v-4L17 3zM15 5l4 4"), color, style = st)
                }
                "grid" -> {
                    for (pt in listOf(3f to 3f, 14f to 3f, 3f to 14f, 14f to 14f)) {
                        drawRoundRect(
                            color, Offset(pt.first, pt.second), Size(7f, 7f),
                            CornerRadius(1.5f, 1.5f), style = st
                        )
                    }
                }
                "fit" -> {
                    drawPath(wbPath("M4 9V4h5M15 4h5v5M4 15v5h5M15 20h5v-5"), color, style = st)
                    drawRoundRect(color, Offset(8f, 8f), Size(8f, 8f), CornerRadius(1f, 1f), style = st)
                }
                "user" -> {
                    drawCircle(color, radius = 4f, center = Offset(12f, 8f), style = st)
                    drawPath(wbPath("M4.5 21a7.5 7.5 0 0115 0"), color, style = st)
                }
                else -> drawPath(
                    wbPath(WB_PATHS[kind] ?: ""),
                    color,
                    style = Stroke(
                        width = if (kind.startsWith("chev")) 2f else 1.8f,
                        cap = StrokeCap.Round, join = StrokeJoin.Round
                    )
                )
            }
        }
    }
}

/** 外部可读写的预览缩放状态（供右侧/顶部加减条与「适应」复位直接控制） */
class PreviewZoom {
    val zoomProp = mutableFloatStateOf(1f)
    val panProp = mutableStateOf(Offset.Zero)
    val zoom: Float get() = zoomProp.floatValue
    val pan: Offset get() = panProp.value

    fun step(factor: Float) {
        val cur = zoomProp.floatValue
        val nz = (cur * factor).coerceIn(0.75f, 3.5f)
        val ratio = nz / cur
        val p = panProp.value
        panProp.value = if (nz <= 1f) Offset.Zero else Offset(p.x * ratio, p.y * ratio)
        zoomProp.floatValue = nz
    }

    fun reset() {
        zoomProp.floatValue = 1f
        panProp.value = Offset.Zero
    }
}

@Composable
private fun DockBtn(
    label: String,
    icon: String,
    active: Boolean,
    inFullscreen: Boolean = false,
    onClick: () -> Unit
) {
    val fg = if (active) {
        if (inFullscreen) Color.White else Color(0xFF2563EB)
    } else {
        if (inFullscreen) Color(0xFFE2E8F0) else Color(0xFF475569)
    }
    val bg = if (active) {
        if (inFullscreen) Color(0xFF2563EB) else Color(0xFFEBF2FF)
    } else Color.Transparent
    Row(
        modifier = Modifier
            .height(38.dp)
            .widthIn(min = 54.dp)
            .background(bg, RoundedCornerShape(10.dp))
            .clickable(onClick = onClick)
            .padding(horizontal = 11.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center
    ) {
        WbSvg(icon, Modifier.size(18.dp), fg)
        Spacer(Modifier.width(5.dp))
        Text(label, fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = fg, maxLines = 1)
    }
}

/**
 * 横排工具坞：查看（手掌）/ 框选（虚线框）/ 橡皮（斜橡皮）+ 分隔线 + 弧形撤销/恢复（主界面与全屏共用）。
 * 主界面沿用 HTML 原型白底圆角悬浮卡片；全屏使用折中的深灰蓝控制台色，避免纯黑底配纯白卡片的刺眼反差。
 */
@Composable
fun WorkbenchToolDock(
    vm: AppViewModel,
    editMode: Int,
    onMode: (Int) -> Unit,
    modifier: Modifier = Modifier,
    inFullscreen: Boolean = false
) {
    val surfaceBg = if (inFullscreen) Color(0xFF42516A) else Color.White
    val borderCol = if (inFullscreen) Color(0xFF5A6B88) else Color(0xFFE2E8F0)
    val undoFg = if (inFullscreen) Color(0xFFE2E8F0) else Color(0xFF475569)
    Surface(
        modifier = modifier,
        shape = RoundedCornerShape(14.dp),
        color = surfaceBg,
        border = androidx.compose.foundation.BorderStroke(1.dp, borderCol),
        shadowElevation = 6.dp
    ) {
        Row(
            Modifier.padding(4.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(2.dp)
        ) {
            DockBtn(T("查看", "View"), "hand", editMode == 0, inFullscreen) { onMode(0) }
            DockBtn(T("框选", "Box"), "box", editMode == 1, inFullscreen) { onMode(1) }
            DockBtn(T("橡皮", "Erase"), "eraser", editMode == 2, inFullscreen) { onMode(2) }
            Spacer(Modifier.width(3.dp))
            Box(Modifier.width(1.dp).height(20.dp).background(borderCol))
            Spacer(Modifier.width(3.dp))
            val undoEnabled = vm.undoDepth > 0
            val redoEnabled = vm.redoDepth > 0
            Box(
                Modifier
                    .size(width = 36.dp, height = 38.dp)
                    .clickable(enabled = undoEnabled) { vm.undo() },
                contentAlignment = Alignment.Center
            ) {
                WbSvg("undo", Modifier.size(18.dp), undoFg.copy(alpha = if (undoEnabled) 1f else 0.34f))
            }
            Box(
                Modifier
                    .size(width = 36.dp, height = 38.dp)
                    .clickable(enabled = redoEnabled) { vm.redo() },
                contentAlignment = Alignment.Center
            ) {
                WbSvg("redo", Modifier.size(18.dp), undoFg.copy(alpha = if (redoEnabled) 1f else 0.34f))
            }
        }
    }
}

private val OPPO_ITEMS = listOf(
    Triple(Mosaic.STYLE_PIXEL, "pixel", Pair("像素", "Pixel")),
    Triple(Mosaic.STYLE_BLUR, "blur", Pair("模糊", "Blur")),
    Triple(Mosaic.STYLE_SMEAR, "smear", Pair("擦色", "Smear")),
    Triple(Mosaic.STYLE_DOTS, "dots", Pair("圆点", "Dots"))
)

@Composable
private fun OppoGlyph(key: String) {
    Canvas(Modifier.size(24.dp)) {
        val s = size.minDimension / 24f
        withTransform({ scale(s, s, Offset.Zero) }) {
            val st16 = Stroke(width = 1.6f)
            when (key) {
                "pixel" -> {
                    drawRect(Color.White, Offset(4f, 4f), Size(7.4f, 7.4f))
                    drawRect(Color.White, Offset(12.6f, 12.6f), Size(7.4f, 7.4f))
                    drawRect(Color(0xFFCBD5E1), Offset(12.6f, 4f), Size(7.4f, 7.4f), style = st16)
                    drawRect(Color(0xFFCBD5E1), Offset(4f, 12.6f), Size(7.4f, 7.4f), style = st16)
                }
                "blur" -> {
                    drawCircle(
                        brush = Brush.radialGradient(
                            colors = listOf(Color.White, Color(0x00FFFFFF)),
                            center = Offset(12f, 12f), radius = 11f
                        ),
                        radius = 11f, center = Offset(12f, 12f)
                    )
                }
                "smear" -> {
                    val w = Stroke(width = 2.2f, cap = StrokeCap.Round)
                    drawPath(wbPath("M4 6.5 C8 4.5 12 8.5 20 6"), Color.White, style = w)
                    drawPath(wbPath("M3 12 C7 9.8 12 14.2 22 11.2"), Color.White, style = w)
                    drawPath(wbPath("M4 17.5 C8 15.5 12 19.5 19 16.7"), Color.White, style = w)
                }
                else -> {
                    drawCircle(Color.White, radius = 3f, center = Offset(8.5f, 8.5f))
                    drawCircle(Color.White, radius = 3f, center = Offset(16.5f, 16.5f))
                    drawCircle(Color.White, radius = 3f, center = Offset(16.5f, 8.5f), style = Stroke(width = 1.7f))
                    drawCircle(Color.White, radius = 3f, center = Offset(8.5f, 16.5f), style = Stroke(width = 1.7f))
                }
            }
        }
    }
}

/** HTML OPPO 相册式内嵌圆标效果条：4 个 50dp 圆标 + 当前项白双圈 + 取消/打码效果/完成 */
@Composable
fun OppoEffectBar(
    current: String,
    onPick: (String) -> Unit,
    onCancel: () -> Unit,
    onDone: () -> Unit,
    highlightStyle: String = "",
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier.fillMaxWidth().widthIn(max = 336.dp),
        shape = RoundedCornerShape(20.dp),
        color = Color(0xF5171B23),
        shadowElevation = 12.dp
    ) {
        Column(Modifier.padding(start = 12.dp, end = 12.dp, top = 12.dp, bottom = 8.dp)) {
            Row(Modifier.fillMaxWidth()) {
                for (it in OPPO_ITEMS) {
                    val active = Mosaic.normalizeStyle(current) == it.first
                    Column(
                        modifier = Modifier.weight(1f)
                            .tutRing(highlightStyle.isNotEmpty() && it.first == highlightStyle)
                            .clickable { onPick(it.first) },
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        // 60dp 固定槽位：外白圈 + 内 2.5dp 深色环 + 50dp 圆标，选中态不跳动
                        Box(Modifier.size(60.dp), contentAlignment = Alignment.Center) {
                            if (active) {
                                Box(Modifier.size(60.dp).background(Color.White, CircleShape))
                            }
                            Box(Modifier.size(55.dp).background(Color(0xFF171B23), CircleShape))
                            Box(
                                Modifier
                                    .size(50.dp)
                                    .background(if (active) Color(0xFF262C37) else Color(0xFF2E3440), CircleShape),
                                contentAlignment = Alignment.Center
                            ) { OppoGlyph(it.second) }
                        }
                        Text(
                            T(it.third.first, it.third.second),
                            fontSize = 11.sp,
                            lineHeight = 14.sp,
                            fontWeight = if (active) FontWeight.Bold else FontWeight.Normal,
                            color = if (active) Color.White else Color(0xFF9CA3AF),
                            textAlign = TextAlign.Center,
                            maxLines = 1,
                            modifier = Modifier.padding(top = 8.dp)
                        )
                    }
                }
            }
            Row(
                Modifier.fillMaxWidth().padding(top = 10.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Text(
                    T("取消", "Cancel"), fontSize = 13.sp, color = Color(0xFFE5E7EB),
                    modifier = Modifier.clickable(onClick = onCancel).padding(horizontal = 6.dp, vertical = 4.dp)
                )
                Text(T("打码效果", "Mask effect"), fontSize = 12.sp, color = Color(0xFFCBD5E1))
                Text(
                    T("完成", "Done"), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = Color(0xFFFB923C),
                    modifier = Modifier.clickable(onClick = onDone).padding(horizontal = 6.dp, vertical = 4.dp)
                )
            }
        }
    }
}
