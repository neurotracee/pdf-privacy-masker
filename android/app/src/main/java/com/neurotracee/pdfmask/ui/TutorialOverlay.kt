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
import androidx.compose.foundation.gestures.detectTapGestures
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
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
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

internal fun androidx.compose.ui.graphics.drawscope.DrawScope.drawHandAt(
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
 * 套在真实控件外面的引导蓝框 + 右下角手形（与桌面端 #tutSpot 一致）：
 * 只在教程进行到对应步骤时生效，不拦截任何点击（纯绘制），手形上下轻摆提示「点这里」。
 */
@Composable
internal fun Modifier.tutRing(active: Boolean): Modifier {
    if (!active) return this
    val inf = rememberInfiniteTransition(label = "tutSpot")
    val t by inf.animateFloat(
        initialValue = 0f, targetValue = 1f,
        animationSpec = infiniteRepeatable(tween(durationMillis = 1100, easing = LinearEasing)),
        label = "tutSpotT"
    )
    return this.drawWithContent {
        drawContent()
        val pad = 5.dp.toPx()
        val r = CornerRadius(14.dp.toPx(), 14.dp.toPx())
        val tl = Offset(-pad, -pad)
        val sz = Size(size.width + pad * 2, size.height + pad * 2)
        // 外圈呼吸光晕（越往外越淡）
        val grow = 3.dp.toPx() + 7.dp.toPx() * t
        drawRoundRect(
            Color(0xFF3B82F6).copy(alpha = 0.30f * (1f - t)),
            topLeft = Offset(-pad - grow, -pad - grow),
            size = Size(sz.width + grow * 2, sz.height + grow * 2),
            cornerRadius = CornerRadius(14.dp.toPx() + grow, 14.dp.toPx() + grow),
            style = Stroke(2.dp.toPx())
        )
        // 白底描边：圈在深色效果条上也能看清
        drawRoundRect(Color(0xF2FFFFFF), topLeft = tl, size = sz, cornerRadius = r, style = Stroke(5.5.dp.toPx()))
        drawRoundRect(Color(0xFF3B82F6), topLeft = tl, size = sz, cornerRadius = r, style = Stroke(2.5.dp.toPx()))
        // 右下角手形，随呼吸轻摆（指尖朝上指向控件）
        val bob = sin(t * 6.283185f) * 3.dp.toPx()
        drawHandAt(
            size.width + pad - 10.dp.toPx(),
            size.height + pad + 2.dp.toPx() + bob,
            34.dp.toPx() / 100f,
            true
        )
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
    var sampleLoadingSeen by remember { mutableStateOf(false) }
    val minDragPx = with(LocalDensity.current) { 20.dp.toPx() }

    fun complete() { taskDone = true }
    fun close(skipped: Boolean) {
        // 完整看完、在最后一步点结束/跳过或按返回关闭时记一次完成，以后升级绝不自动弹出
        AppPrefs.updateTutorialDone(true)
        onDone(skipped)
    }
    // 「跳过本步」只跳过当前这一步，不关闭整个新手教程、不写入 tutorialDone；最后一步跳过即结束教程
    fun skipCurrentStep() {
        if (step < 7) {
            TutGuide.reset()
            pickedBoxes = emptySet()
            step = step + 1
        } else {
            close(false)
        }
    }

    // 教程结束 / 被关闭时把引导蓝框全部清掉，不在真实界面上残留
    DisposableEffect(Unit) { onDispose { TutGuide.reset() } }

    BackHandler(enabled = true) { close(true) }

    // 进入某一步时的状态复位与真实示例准备
    LaunchedEffect(step) {
        taskDone = (step == 7)
        if (step == 4) {
            sampleRequested = true
            sampleLoadingSeen = false
            baseSel = null
            TutGuide.findingId = -1
            openTutorialSample(ctx, vm)
        } else if (step == 5) {
            baseStyle = AppPrefs.maskStyle
            // 目标圆标按当前效果动态选：默认「模糊」，当前本来就是模糊就改成「圆点」，
            // 否则点一个已经选中的圆标状态不会变化，会卡在这一步。
            TutGuide.stylePick = when (AppPrefs.maskStyle) {
                com.neurotracee.pdfmask.core.Mosaic.STYLE_BLUR -> com.neurotracee.pdfmask.core.Mosaic.STYLE_DOTS
                com.neurotracee.pdfmask.core.Mosaic.STYLE_SMEAR -> com.neurotracee.pdfmask.core.Mosaic.STYLE_BLUR
                com.neurotracee.pdfmask.core.Mosaic.STYLE_DOTS -> com.neurotracee.pdfmask.core.Mosaic.STYLE_SMEAR
                else -> com.neurotracee.pdfmask.core.Mosaic.STYLE_BLUR
            }
        } else if (step == 6) {
            basePage = vm.current
        }
        TutGuide.target = when {
            step == 7 -> 0
            step == 4 -> 4
            step == 5 -> 5
            step == 6 -> 7
            else -> 0
        }
    }
    // 第 6 步（索引 5）第 2 下：效果条展开后，蓝框从顶部胶囊挪到条里的「模糊」圆标
    LaunchedEffect(step, taskDone, TutGuide.styleBarOpen) {
        if (step == 5 && !taskDone) TutGuide.target = if (TutGuide.styleBarOpen) 6 else 5
    }
    // 第 5 步（索引 4）：锁定纸面上第一处已选中的方框，只有切换「这一处」的勾选才算完成
    LaunchedEffect(step, vm.selected, vm.stage, vm.findings, vm.current) {
        if (step != 4 || taskDone) return@LaunchedEffect
        if (vm.stage != Stage.READY) { sampleLoadingSeen = true; return@LaunchedEffect }
        if (!sampleLoadingSeen) return@LaunchedEffect
        if (vm.current != 0) { vm.goPage(0); return@LaunchedEffect }
        if (TutGuide.findingId < 0) {
            val f = vm.findings.firstOrNull { it.page == vm.current && it.id in vm.selected }
                ?: vm.findings.firstOrNull { it.page == vm.current }
            if (f != null) {
                TutGuide.findingId = f.id
                baseSel = vm.selected
            }
        } else {
            val b = baseSel
            if (b != null && vm.selected.contains(TutGuide.findingId) != b.contains(TutGuide.findingId)) {
                taskDone = true
                TutGuide.target = 0
            }
        }
    }
    // 第 6 步（索引 5）：换打码效果（圆标条里点选即刻写入 AppPrefs.maskStyle）
    LaunchedEffect(AppPrefs.maskStyle, step) {
        if (step == 5 && AppPrefs.maskStyle != baseStyle) { taskDone = true; TutGuide.target = 0 }
    }
    // 第 7 步（索引 6）：翻到第 2 页（vm.current 变化）
    LaunchedEffect(vm.current, step) {
        if (step == 6 && vm.current != basePage) { taskDone = true; TutGuide.target = 0 }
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
        T("手势 1：双击取消 / 恢复", "Gesture 1: double-click"),
        T("手势 2：双指缩放查看", "Gesture 2: pinch to zoom"),
        T("手势 3：拖动框选", "Gesture 3: drag to box"),
        T("上手 1：双击圈出的方框", "Practice 1: double-click the box"),
        T("上手 2：换打码效果", "Practice 2: mask style"),
        T("上手 3：翻到第 2 页", "Practice 3: go to page 2"),
        T("小技巧与导出", "Tips & export")
    )
    val descs = listOf(
        T("下面用手形演示 3 个核心手势，再用两页虚构示例 PDF（不含真实信息）带你练一遍。每步亲手跟做后才进下一步；某一步不想练可点「跳过本步」只跳过当前步。",
          "Hand demos of 3 gestures plus a 2-page fictional sample PDF. Do each action to advance; tap Skip anytime."),
        T("照着手的样子，在上面练习区里「双击」任意一个红色方框（快速点两下）：双击一次 = 取消打码，再双击 = 恢复。正式文档的纸面方框也是双击取消/恢复，列表复选框才是单击。",
          "Follow the hand: double-click (two quick taps) a red box to unmask it, double-click again to re-mask. Real document boxes work the same way; list checkboxes are single-tap."),
        T("双指按住画面捏合放大或缩小（也可点右下角 −/+）。正式文档双指缩放、两指一起移动平移看四周。",
          "Pinch with two fingers on the pad to zoom (or use −/+). Two-finger move pans the real document."),
        T("用手指照着手在练习区按住拖出一个方框。正式文档长按拖动或单指拖动即可框选漏掉的敏感信息。",
          "Drag your finger to draw a box on the pad. Long-press drag works in the document too."),
        T(if (vm.stage == Stage.READY || vm.stage == Stage.MASKING) "已载入两页虚构示例 PDF：照蓝框和手的位置，在纸面上「双击」圈出的那个方框（快速点两下）= 取消这处打码，再双击 = 恢复。"
          else "正在载入并本地识别两页虚构示例 PDF，请稍候几秒，看到蓝框后再双击它…",
          "Sample PDF loaded: double-click the circled box on the page to unmask it (double-click again to re-mask)."),
        T("照蓝框分两下点：① 先点上方圈出的效果胶囊，打开打码效果条；② 再点效果条里圈出的「" + styleLabelOf(TutGuide.stylePick) + "」圆标。点「完成」收条。",
          "Two taps, follow the rings: ① tap the circled style pill on top to open the effect bar; ② tap the circled “" + styleLabelOf(TutGuide.stylePick) + "” circle in it. Tap Done to close."),
        T("点底部翻页条里蓝框圈出的右箭头 ›，翻到第 2 页。点中间页码胶囊也能直接跳页。",
          "Tap the circled › arrow in the bottom page bar to go to page 2."),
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
                    TextButton(onClick = { skipCurrentStep() }, contentPadding = PaddingValues(horizontal = 6.dp, vertical = 2.dp)) {
                        Text(if (step < 7) T("跳过本步", "Skip step") else T("结束教程", "Finish tutorial"),
                            fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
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
                                            // 正式文档里纸面方框要「双击」才取消/恢复，练习区同样只认双击，避免误导成单击
                                            .pointerInput(on) {
                                                detectTapGestures(onDoubleTap = {
                                                    pickedBoxes = if (on) pickedBoxes - idx else pickedBoxes + idx
                                                    complete()
                                                })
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
                            mode = when (step) { 1 -> "dbl"; 2 -> "pinch"; 3 -> "drag"; 7 -> "dbl"; else -> "tap" },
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
                        else T("亲手完成上面的动作后继续；点右上「跳过本步」只跳过这一步。", "Perform the action above to continue, or Skip step to jump past only this step."),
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
