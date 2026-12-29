package com.neurotracee.pdfmask.ui

import android.content.Context
import android.net.Uri
import android.os.Handler
import android.os.Looper
import androidx.activity.compose.BackHandler
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTransformGestures
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.withTransform
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.neurotracee.pdfmask.AppPrefs
import com.neurotracee.pdfmask.AppViewModel
import com.neurotracee.pdfmask.Stage
import kotlinx.coroutines.delay
import java.io.File
import kotlin.math.abs
import kotlin.math.cos
import kotlin.math.sin

/**
 * 把 APK 内置的两页虚构示例 PDF（assets/tutorial_sample.pdf，由根目录 assets/ 自动打进 APK）
 * 释放到缓存目录并交给正常文档管线识别。所有数据均为虚构练习数据，不碰用户真实文件。
 */
internal fun openTutorialSample(context: Context, vm: AppViewModel) {
    val appCtx = context.applicationContext
    Thread {
        runCatching {
            val out = File(appCtx.cacheDir, "tutorial_sample.pdf")
            appCtx.assets.open("tutorial_sample.pdf").use { ins ->
                out.outputStream().use { outs -> ins.copyTo(outs) }
            }
            Handler(Looper.getMainLooper()).post {
                vm.clearBatch()
                vm.load(Uri.fromFile(out))
            }
        }
    }.start()
}

private fun handPath(): Path = Path().apply {
    moveTo(38f, 92f)
    cubicTo(26f, 92f, 20f, 82f, 22f, 70f)
    lineTo(18f, 52f)
    cubicTo(16f, 43f, 27f, 40f, 31f, 48f)
    lineTo(35f, 56f)
    lineTo(35f, 20f)
    cubicTo(35f, 11f, 47f, 11f, 47f, 20f)
    lineTo(47f, 44f)
    cubicTo(50f, 36f, 59f, 37f, 59f, 45f)
    lineTo(59f, 48f)
    cubicTo(63f, 41f, 72f, 43f, 72f, 51f)
    cubicTo(77f, 45f, 85f, 50f, 82f, 62f)
    lineTo(78f, 82f)
    cubicTo(75f, 89f, 68f, 92f, 60f, 92f)
    close()
}

private fun androidx.compose.ui.graphics.drawscope.DrawScope.drawHandAt(
    x: Float, y: Float, scaleF: Float, fingerGlow: Boolean
) {
    val p = handPath()
    withTransform({
        translate(x, y)
        scale(scaleF, scaleF, Offset.Zero)
    }) {
        drawPath(p, Color.White)
        drawPath(p, Color(0xFF1E293B), style = Stroke(width = 3.2f, cap = StrokeCap.Round, join = StrokeJoin.Round))
        drawCircle(if (fingerGlow) Color(0xFF2F6BFF) else Color(0xFF93C5FD), radius = 5.5f, center = Offset(41f, 21f))
    }
}

/**
 * 动画手形演示层：放在练习画布「最上层」，但不挂 pointerInput，因此绝不拦截用户手指/鼠标动作。
 * mode: tap（点按）/ pinch（双手捏合）/ drag（拖画框）/ dbl（双击）/ wave（轻摆）
 */
@Composable
private fun HandDemoOverlay(mode: String, modifier: Modifier = Modifier) {
    val inf = rememberInfiniteTransition(label = "handLoop")
    val t by inf.animateFloat(
        initialValue = 0f, targetValue = 1f,
        animationSpec = infiniteRepeatable(tween(durationMillis = if (mode == "pinch") 2200 else 2100, easing = LinearEasing)),
        label = "handT"
    )
    val d = LocalDensity.current
    Canvas(modifier) {
        val w = size.width
        val h = size.height
        val hw = with(d) { 36.dp.toPx() }
        val s = hw / 100f
        val ink = Color(0xFF2F6BFF)
        when (mode) {
            "pinch" -> {
                val spread = (0.5f - abs(t - 0.5f)) * 2f
                drawHandAt(w * 0.32f - spread * w * 0.10f, h * 0.24f, s, true)
                drawHandAt(w * 0.55f + spread * w * 0.10f, h * 0.38f, s, true)
            }
            "drag" -> {
                val p = if (t < 0.8f) t / 0.8f else 1f - (t - 0.8f) / 0.2f
                val x0 = w * 0.22f; val y0 = h * 0.22f
                val x1 = w * 0.60f; val y1 = h * 0.56f
                drawLine(ink, Offset(x0, y0), Offset(x1, y1), strokeWidth = 3f,
                    pathEffect = PathEffect.dashPathEffect(floatArrayOf(8f, 7f)))
                val cx = x0 + (x1 - x0) * p
                val cy = y0 + (y1 - y0) * p
                drawRect(Color(0x2E2F6BFF), topLeft = Offset(x0, y0), size = androidx.compose.ui.geometry.Size(cx - x0, cy - y0))
                drawHandAt(cx - hw * 0.4f, cy - hw * 0.2f, s, true)
            }
            "dbl" -> {
                val tapPhase = (t * 4f) % 1f
                val pulse = if (tapPhase < 0.4f) 0.86f else 1f
                drawCircle(Color(0x442F6BFF), radius = hw * (0.3f + t * 0.5f), center = Offset(w * 0.62f, h * 0.45f), style = Stroke(2.5f))
                drawHandAt(w * 0.58f, h * 0.20f, s * pulse, tapPhase < 0.4f)
            }
            else -> {
                val ang = t * 6.283185f
                val dy = sin(ang) * with(d) { 4.dp.toPx() }
                val press = if (sin(ang) < -0.3f) 0.88f else 1f
                val ring = ((t + 0.3f) % 1f)
                drawCircle(Color(0x552F6BFF), radius = hw * (0.25f + ring * 0.45f),
                    center = Offset(w * 0.56f, h * 0.42f + dy), style = Stroke(2.5f))
                drawHandAt(w * 0.54f, h * 0.22f + dy, s * press, press < 1f)
            }
        }
    }
}

@Composable
fun TutorialOverlay(vm: AppViewModel, onDone: (Boolean) -> Unit) {
    val ctx = LocalContext.current
    var step by remember { mutableIntStateOf(0) }
    var taskDone by remember { mutableStateOf(false) }
    var pickedBoxes by remember { mutableStateOf(setOf<Int>()) }
    var padZoom by remember { mutableFloatStateOf(1f) }
    var baseSel by remember { mutableStateOf<Set<Int>?>(null) }
    var baseStyle by remember { mutableStateOf("") }
    var basePage by remember { mutableIntStateOf(0) }
    var sampleRequested by remember { mutableStateOf(false) }
    val minDragPx = with(LocalDensity.current) { 20.dp.toPx() }

    fun complete() { taskDone = true }
    fun close(skipped: Boolean) {
        // 看完或点跳过都记一次完成：以后应用更新也绝不自动弹（与版本号无关的持久键）
        AppPrefs.updateTutorialDone(true)
        onDone(skipped)
    }

    BackHandler(enabled = true) { close(true) }

    // 进入某一步时的状态复位与真实示例准备
    LaunchedEffect(step) {
        taskDone = (step == 7)
        if (step == 4) {
            sampleRequested = true
            baseSel = null
            openTutorialSample(ctx, vm)
        } else if (step == 5) {
            baseStyle = AppPrefs.maskStyle
        } else if (step == 6) {
            basePage = vm.current
        }
    }
    // 第 5 步（索引 4）：在真实示例 PDF 上切换任意一处勾选即完成
    LaunchedEffect(vm.selected, vm.stage, step) {
        if (step == 4 && sampleRequested && vm.stage == Stage.READY) {
            val cur = vm.selected
            val b = baseSel
            if (b == null) baseSel = cur else if (cur != b) taskDone = true
        }
    }
    // 第 6 步（索引 5）：换打码效果（圆标条里点选即刻写入 AppPrefs.maskStyle）
    LaunchedEffect(AppPrefs.maskStyle, step) {
        if (step == 5 && AppPrefs.maskStyle != baseStyle) taskDone = true
    }
    // 第 7 步（索引 6）：翻到第 2 页（vm.current 变化）
    LaunchedEffect(vm.current, step) {
        if (step == 6 && vm.current != basePage) taskDone = true
    }
    // 跟做完成后稍停片刻自动进入下一步（用户也可直接点「下一步」）
    LaunchedEffect(taskDone, step) {
        if (taskDone && step < 7) {
            val s = step
            delay(950)
            if (step == s && taskDone) step = s + 1
        }
    }

    val titles = listOf(
        T("欢迎使用新手引导", "Welcome"),
        T("手势 1：轻点勾选 / 取消", "Gesture 1: tap to select"),
        T("手势 2：双指缩放查看", "Gesture 2: pinch to zoom"),
        T("手势 3：拖动框选", "Gesture 3: drag to box"),
        T("上手 1：示例 PDF 点方框", "Practice 1: tap a box"),
        T("上手 2：换打码效果", "Practice 2: mask style"),
        T("上手 3：翻到第 2 页", "Practice 3: go to page 2"),
        T("小技巧与导出", "Tips & export")
    )
    val descs = listOf(
        T("下面用手形演示 3 个核心手势，再用两页虚构示例 PDF（不含真实信息）带你练一遍。每步亲手跟做后才进下一步；不想学随时点「跳过」。",
          "Hand demos of 3 gestures plus a 2-page fictional sample PDF. Do each action to advance; tap Skip anytime."),
        T("照着手的样子，轻点下面任意一个红色方框，看它变成选中（深底）状态。正式文档点方框或列表项可勾选/取消。",
          "Tap any red box in the practice area like the hand."),
        T("双指按住画面捏合放大或缩小（也可点右下角 −/+）。正式文档双指缩放、两指一起移动平移看四周。",
          "Pinch with two fingers on the pad to zoom (or use −/+). Two-finger move pans the real document."),
        T("用手指照着手在练习区按住拖出一个方框。正式文档长按拖动或单指拖动即可框选漏掉的敏感信息。",
          "Drag your finger to draw a box on the pad. Long-press drag works in the document too."),
        T(if (vm.stage == Stage.READY || vm.stage == Stage.MASKING) "已载入两页虚构示例 PDF：请在页面上轻点任意方框（或点右侧列表一项）切换勾选。"
          else "正在载入并本地识别两页虚构示例 PDF，请稍候几秒…",
          "Sample PDF loaded: tap any box in the document above to toggle it."),
        T("点上方「像素/模糊」胶囊打开圆标效果条，点选模糊、擦色或圆点；选好后点「完成」。底部工具坞不会被动。",
          "Tap the top style pill to open the effect bar and pick Blur, Smear or Dots."),
        T("点底部翻页条的右箭头（页码右侧 › 图标）翻到第 2 页。点中间页码胶囊还能直接跳页。",
          "Tap the › next arrow in the bottom page bar to go to page 2."),
        T("① 双击方框：取消/恢复这一处打码。\n② 右上四角括号钮：进全屏核对（底栏可换效果）。\n③ 右下「生成打码 PDF」导出，原文件永不改动。",
          "1) Double-tap a box to unmask/re-mask. 2) Top-right expand button opens fullscreen. 3) Bottom button exports; original PDF stays untouched.")
    )

    // 真实文档跟做（4/5/6 步）：卡片放顶部胶囊行下方紧凑展示，不挡底部工具坞、OPPO 圆标条与翻页条；
    // 前 4 步与结尾步放在底部居中。外层 Box 不吃触摸，卡片外区域可正常点按文档。
    val topDock = step in 4..6

    Box(Modifier.fillMaxSize()) {
        Surface(
            modifier = Modifier
                .align(if (topDock) Alignment.TopCenter else Alignment.BottomCenter)
                .statusBarsPadding()
                .navigationBarsPadding()
                .padding(top = if (topDock) 104.dp else 0.dp, bottom = if (topDock) 0.dp else 10.dp)
                .padding(horizontal = 10.dp)
                .fillMaxWidth(),
            shape = RoundedCornerShape(16.dp),
            color = MaterialTheme.colorScheme.surface,
            border = BorderStroke(1.dp, Color(0xFFCBD8EE)),
            shadowElevation = 14.dp
        ) {
            Column(Modifier.padding(horizontal = 12.dp, vertical = 10.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Surface(shape = RoundedCornerShape(99.dp), color = Color(0xFFEBF2FF)) {
                        Text(
                            T("第 ${step + 1} / 8 步", "Step ${step + 1}/8"),
                            fontSize = 11.sp, fontWeight = FontWeight.Bold, color = Color(0xFF2563EB),
                            modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
                        )
                    }
                    Spacer(Modifier.width(8.dp))
                    Text(titles[step], fontSize = 13.5.sp, fontWeight = FontWeight.Bold,
                        color = MaterialTheme.colorScheme.onSurface, maxLines = 1,
                        modifier = Modifier.weight(1f))
                    TextButton(onClick = { close(true) }, contentPadding = PaddingValues(horizontal = 6.dp, vertical = 2.dp)) {
                        Text(T("跳过", "Skip"), fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
                Spacer(Modifier.height(5.dp))
                Box(Modifier.fillMaxWidth().height(3.dp).background(Color(0xFFE8EEF8), RoundedCornerShape(4.dp))) {
                    Box(Modifier.fillMaxWidth((step + 1) / 8f).fillMaxHeight().background(Color(0xFF2F6BFF), RoundedCornerShape(4.dp)))
                }
                Spacer(Modifier.height(7.dp))

                if (step < 4 || step == 7) {
                    val stageMod = Modifier
                        .fillMaxWidth()
                        .height(if (step == 7) 74.dp else 108.dp)
                        .background(Color(0xFFF5F8FD), RoundedCornerShape(10.dp))
                    Box(stageMod) {
                        // 背景与手势练习层（底层接手势，顶层只画手不拦截）
                        when (step) {
                            0 -> Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                                Button(
                                    onClick = { complete() },
                                    shape = RoundedCornerShape(8.dp),
                                    colors = ButtonDefaults.buttonColors(containerColor = if (taskDone) Color(0xFF16A34A) else Color(0xFF2F6BFF))
                                ) { Text(if (taskDone) T("✓ 很好！", "✓ Nice!") else T("点我试一下", "Tap me"), fontSize = 13.sp) }
                            }
                            1 -> Row(Modifier.fillMaxSize(), horizontalArrangement = Arrangement.SpaceEvenly, verticalAlignment = Alignment.CenterVertically) {
                                listOf("138****1234", "张*", "1101****").forEachIndexed { idx, txt ->
                                    val on = pickedBoxes.contains(idx)
                                    Box(
                                        Modifier
                                            .background(if (on) Color(0xFF334155) else Color(0xFFFFF1F2), RoundedCornerShape(6.dp))
                                            .clickable {
                                                pickedBoxes = if (on) pickedBoxes - idx else pickedBoxes + idx
                                                complete()
                                            }
                                            .padding(horizontal = 9.dp, vertical = 6.dp)
                                    ) {
                                        Text(txt, fontSize = 12.sp, color = if (on) Color.White else Color(0xFFB91C1C))
                                    }
                                }
                            }
                            2 -> Box(
                                Modifier.fillMaxSize().pointerInput(Unit) {
                                    detectTransformGestures { _, _, zoom, _ ->
                                        padZoom = (padZoom * zoom).coerceIn(0.5f, 2.5f)
                                        if (abs(padZoom - 1f) >= 0.15f) complete()
                                    }
                                },
                                contentAlignment = Alignment.Center
                            ) {
                                Column(
                                    Modifier
                                        .background(Color.White, RoundedCornerShape(6.dp))
                                        .padding(horizontal = 14.dp, vertical = 6.dp)
                                        .graphicsLayerScale(padZoom),
                                    horizontalAlignment = Alignment.CenterHorizontally
                                ) {
                                    Text("138 1234 5678", fontSize = 12.sp, color = Color(0xFF334155))
                                    Text(T("放大到这里看清细节", "Zoomed view"), fontSize = 10.sp, color = Color(0xFF64748B))
                                }
                            }
                            3 -> {
                                var dragA by remember { mutableStateOf<Offset?>(null) }
                                var dragB by remember { mutableStateOf<Offset?>(null) }
                                val drawn = remember { mutableStateListOf<Pair<Offset, Offset>>() }
                                Canvas(
                                    Modifier.fillMaxSize().pointerInput(Unit) {
                                        detectDragGestures(
                                            onDragStart = { off -> dragA = off; dragB = off },
                                            onDragEnd = {
                                                val a = dragA; val b = dragB
                                                if (a != null && b != null && abs(b.x - a.x) > minDragPx && abs(b.y - a.y) > minDragPx * 0.55f) {
                                                    drawn.add(Pair(Offset(minOf(a.x, b.x), minOf(a.y, b.y)), Offset(maxOf(a.x, b.x), maxOf(a.y, b.y))))
                                                    complete()
                                                }
                                                dragA = null; dragB = null
                                            },
                                            onDragCancel = { dragA = null; dragB = null },
                                            onDrag = { change, _ -> change.consume(); dragB = change.position }
                                        )
                                    }
                                ) {
                                    drawn.forEach { (tl, br) ->
                                        drawRect(Color(0x55334155), topLeft = tl, size = androidx.compose.ui.geometry.Size(br.x - tl.x, br.y - tl.y))
                                    }
                                    val a = dragA; val b = dragB
                                    if (a != null && b != null) {
                                        val tl = Offset(minOf(a.x, b.x), minOf(a.y, b.y))
                                        val sz = androidx.compose.ui.geometry.Size(abs(b.x - a.x), abs(b.y - a.y))
                                        drawRect(Color(0x2E2F6BFF), topLeft = tl, size = sz)
                                        drawRect(Color(0xFF2563EB), topLeft = tl, size = sz,
                                            style = Stroke(width = 2.5f, pathEffect = PathEffect.dashPathEffect(floatArrayOf(8f, 6f))))
                                    }
                                }
                            }
                        }
                        HandDemoOverlay(
                            mode = when (step) { 2 -> "pinch"; 3 -> "drag"; 7 -> "dbl"; else -> "tap" },
                            modifier = Modifier.matchParentSize()
                        )
                        if (step == 2) {
                            Row(Modifier.align(Alignment.BottomEnd).padding(4.dp)) {
                                Text("−", fontSize = 16.sp, fontWeight = FontWeight.Bold, color = Color(0xFF1D4ED8),
                                    modifier = Modifier.clickable { padZoom = (padZoom - 0.3f).coerceIn(0.5f, 2.5f); if (abs(padZoom - 1f) >= 0.15f) complete() }
                                        .background(Color.White).padding(horizontal = 9.dp, vertical = 2.dp))
                                Spacer(Modifier.width(4.dp))
                                Text("+", fontSize = 16.sp, fontWeight = FontWeight.Bold, color = Color(0xFF1D4ED8),
                                    modifier = Modifier.clickable { padZoom = (padZoom + 0.3f).coerceIn(0.5f, 2.5f); if (abs(padZoom - 1f) >= 0.15f) complete() }
                                        .background(Color.White).padding(horizontal = 9.dp, vertical = 2.dp))
                            }
                        }
                    }
                    Spacer(Modifier.height(7.dp))
                }

                Text(descs[step], fontSize = 12.sp, lineHeight = 17.sp, color = MaterialTheme.colorScheme.onSurface)
                Spacer(Modifier.height(4.dp))
                Text(
                    text = if (step == 7) T("完成后不再自动弹出；入口保留在「设置」和「更多」菜单。", "Never auto-pops again; replay in Settings or More.")
                        else if (taskDone) T("✓ 跟做完成！即将进入下一步…", "✓ Done! Moving on…")
                        else T("亲手完成上面的动作后继续（也可直接跳过）。", "Perform the action above to continue."),
                    fontSize = 11.sp,
                    color = if (taskDone) Color(0xFF16A34A) else MaterialTheme.colorScheme.onSurfaceVariant
                )
                Row(verticalAlignment = Alignment.CenterVertically) {
                    if (step > 0) {
                        TextButton(onClick = { step = step - 1 }) { Text(T("上一步", "Back"), fontSize = 12.sp) }
                    }
                    Spacer(Modifier.weight(1f))
                    Button(
                        onClick = {
                            if (step >= 7) close(false)
                            else if (taskDone) step = step + 1
                        },
                        enabled = taskDone || step == 7,
                        shape = RoundedCornerShape(10.dp),
                        contentPadding = PaddingValues(horizontal = 16.dp, vertical = 8.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF2F6BFF))
                    ) {
                        Text(if (step == 7) T("完成引导", "Finish") else T("下一步", "Next"), fontSize = 13.sp)
                    }
                }
            }
        }
    }
}

/** 避免额外 import 歧义的图形缩放小扩展（由 graphicsLayer 实现，保持布局尺寸不变只缩放绘制内容） */
private fun Modifier.graphicsLayerScale(s: Float): Modifier = this.then(
    Modifier.graphicsLayer {
        scaleX = s
        scaleY = s
    }
)
