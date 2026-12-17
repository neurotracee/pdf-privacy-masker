package com.neurotracee.pdfmask.ui

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import com.neurotracee.pdfmask.AppPrefs
import com.neurotracee.pdfmask.core.Mosaic

/** 打码效果的中文/英文名，顺序与桌面端一致：像素 / 模糊 / 擦色 / 圆点 */
fun styleLabelOf(style: String): String {
    return when (Mosaic.normalizeStyle(style)) {
        Mosaic.STYLE_BLUR -> t("模糊", "Blur")
        Mosaic.STYLE_SMEAR -> t("擦色", "Smear")
        Mosaic.STYLE_DOTS -> t("圆点", "Dots")
        else -> t("像素", "Pixel")
    }
}

@Composable
fun StyleLabel(style: String): String {
    return when (Mosaic.normalizeStyle(style)) {
        Mosaic.STYLE_BLUR -> T("模糊", "Blur")
        Mosaic.STYLE_SMEAR -> T("擦色", "Smear")
        Mosaic.STYLE_DOTS -> T("圆点", "Dots")
        else -> T("像素", "Pixel")
    }
}

/**
 * 打码效果自绘图标（默认 32×32 视口按尺寸等比放大）。
 *
 * 四个图标都是自己用基础几何图形重新设计的：错位方块（像素）、同心柔化圆（模糊）、
 * 斜向拉扯笔画（擦色）、大小错落圆点阵列（圆点），与任何第三方截图里的图标
 * 在形状、线条和填充方式上都不同。
 */
@Composable
fun MaskStyleIcon(style: String, tint: Color, modifier: Modifier = Modifier) {
    Canvas(modifier) {
        val u = size.width / 32f
        when (Mosaic.normalizeStyle(style)) {
            Mosaic.STYLE_PIXEL -> {
                drawRoundRect(tint, Offset(4 * u, 4 * u), Size(10 * u, 10 * u), CornerRadius(2 * u))
                drawRoundRect(
                    tint.copy(alpha = .55f), Offset(17 * u, 6 * u), Size(10 * u, 8 * u),
                    CornerRadius(2 * u)
                )
                drawRoundRect(
                    tint.copy(alpha = .55f), Offset(5 * u, 17 * u), Size(9 * u, 10 * u),
                    CornerRadius(2 * u)
                )
                drawRoundRect(tint, Offset(17 * u, 18 * u), Size(10 * u, 10 * u), CornerRadius(2 * u))
            }
            Mosaic.STYLE_BLUR -> {
                drawCircle(tint.copy(alpha = .20f), 11 * u, Offset(15 * u, 16 * u))
                drawCircle(tint.copy(alpha = .32f), 8 * u, Offset(15 * u, 16 * u))
                drawCircle(tint.copy(alpha = .65f), 5 * u, Offset(15 * u, 16 * u))
                drawCircle(tint.copy(alpha = .35f), 2.4f * u, Offset(24 * u, 9 * u))
            }
            Mosaic.STYLE_SMEAR -> {
                val sw = 3.2f * u
                drawLine(tint, Offset(5 * u, 23 * u), Offset(13 * u, 9 * u), sw, StrokeCap.Round)
                drawLine(
                    tint.copy(alpha = .72f), Offset(12 * u, 24 * u), Offset(23 * u, 12 * u),
                    sw, StrokeCap.Round
                )
                drawLine(
                    tint.copy(alpha = .48f), Offset(18 * u, 25 * u), Offset(27 * u, 17 * u),
                    sw, StrokeCap.Round
                )
            }
            else -> {
                drawCircle(tint, 3.4f * u, Offset(8 * u, 9 * u))
                drawCircle(tint.copy(alpha = .7f), 2.2f * u, Offset(17 * u, 7 * u))
                drawCircle(tint.copy(alpha = .5f), 1.5f * u, Offset(25 * u, 10 * u))
                drawCircle(tint.copy(alpha = .7f), 2.2f * u, Offset(12 * u, 17 * u))
                drawCircle(tint, 3.4f * u, Offset(21 * u, 16 * u))
                drawCircle(tint.copy(alpha = .5f), 1.5f * u, Offset(7 * u, 25 * u))
                drawCircle(tint, 3.4f * u, Offset(16 * u, 24 * u))
                drawCircle(tint.copy(alpha = .7f), 2.2f * u, Offset(25 * u, 23 * u))
            }
        }
    }
}

/**
 * 选择打码效果：四个圆形图标横排居中，下方中文名，当前选中项有高亮圆环。
 * 顺序固定为 像素 → 模糊 → 擦色 → 圆点（第一个是旧的默认效果，其余三个与参考截图顺序不同）。
 * 默认值是像素，不改变现有用户习惯；选择结果写入 AppPrefs.maskStyle，导出时生效。
 */
@Composable
fun MaskStyleDialog(
    current: String,
    onPick: (String) -> Unit,
    onClose: () -> Unit
) {
    var sel by remember(current) { mutableStateOf(Mosaic.normalizeStyle(current)) }
    val primary = MaterialTheme.colorScheme.primary
    val onSurface = MaterialTheme.colorScheme.onSurface
    val onVariant = MaterialTheme.colorScheme.onSurfaceVariant

    Dialog(onDismissRequest = onClose) {
        Surface(
            shape = RoundedCornerShape(18.dp),
            color = MaterialTheme.colorScheme.surface,
            tonalElevation = 3.dp
        ) {
            Column(Modifier.padding(horizontal = 18.dp, vertical = 16.dp)) {
                Text(
                    T("打码效果", "Mask style"),
                    fontSize = 16.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = onSurface
                )
                Text(
                    T(
                        "导出时会用这种效果。四种都是把原像素直接改写，保存后不可还原。",
                        "Export uses this style. All four rewrite the original pixels; once saved it cannot be undone."
                    ),
                    fontSize = 11.5.sp,
                    color = onVariant,
                    modifier = Modifier.padding(top = 4.dp)
                )
                Row(
                    Modifier.fillMaxWidth().padding(top = 16.dp, bottom = 2.dp),
                    horizontalArrangement = Arrangement.Center,
                    verticalAlignment = Alignment.Top
                ) {
                    Mosaic.STYLES.forEach { st ->
                        val on = st == sel
                        Column(
                            Modifier
                                .width(74.dp)
                                .clickable { sel = st }
                                .padding(vertical = 4.dp),
                            horizontalAlignment = Alignment.CenterHorizontally
                        ) {
                            Box(
                                Modifier
                                    .size(54.dp)
                                    .clip(CircleShape)
                                    .background(
                                        if (on) primary.copy(alpha = .13f)
                                        else MaterialTheme.colorScheme.surfaceVariant.copy(alpha = .45f)
                                    )
                                    .border(
                                        2.dp,
                                        if (on) primary else Color.Transparent,
                                        CircleShape
                                    ),
                                contentAlignment = Alignment.Center
                            ) {
                                MaskStyleIcon(
                                    style = st,
                                    tint = if (on) primary else onVariant,
                                    modifier = Modifier.size(30.dp)
                                )
                            }
                            Text(
                                StyleLabel(st),
                                fontSize = 12.sp,
                                fontWeight = if (on) FontWeight.SemiBold else FontWeight.Normal,
                                color = if (on) onSurface else onVariant,
                                modifier = Modifier.padding(top = 6.dp)
                            )
                        }
                    }
                }
                Text(
                    T(
                        "默认是像素（传统马赛克）。换效果只影响打码区域的样子，不会移动位置、也不会改动其他内容。",
                        "Pixel (classic mosaic) is the default. Switching only changes how masked areas look — positions and everything else stay the same."
                    ),
                    fontSize = 11.sp,
                    color = onVariant,
                    modifier = Modifier.padding(top = 12.dp)
                )
                Row(
                    Modifier.fillMaxWidth().padding(top = 10.dp),
                    horizontalArrangement = Arrangement.End
                ) {
                    TextButton(onClick = onClose) {
                        Text(T("取消", "Cancel"), fontSize = 13.sp)
                    }
                    TextButton(onClick = { onPick(sel); onClose() }) {
                        Text(T("确定", "OK"), fontSize = 13.sp)
                    }
                }
            }
        }
    }
}
