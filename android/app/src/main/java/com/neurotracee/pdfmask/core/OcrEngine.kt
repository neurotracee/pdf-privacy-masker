package com.neurotracee.pdfmask.core

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.pdf.PdfRenderer
import android.os.ParcelFileDescriptor
import ai.onnxruntime.OnnxTensor
import ai.onnxruntime.OrtEnvironment
import ai.onnxruntime.OrtSession
import java.io.File
import java.nio.FloatBuffer
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * 端侧 OCR：给「没有文字层」的 PDF（扫描件、拍照件、纯图片页）补出文字与坐标。
 *
 * 和 Windows 端 `pdfmask_ocr.py` 是同一套算法、同一份模型：
 * PP-OCRv4 det（DB 网络，出文字区域概率图）+ rec（CRNN+CTC，出字符），
 * 推理用 onnxruntime 的 CPU 后端，模型随 apk 分发，**运行时不联网**。
 *
 * 关键点是「每字矩形」从哪来：通用 OCR 只给整行一个框，而打码需要知道
 * 「这行里的手机号是第几个字到第几个字」。rec 网络是 CTC 结构，输出 T 个时间步，
 * 把相邻同类的时间步合并成一组，那组的时间步区间就是该字在行内的横向比例。
 * 这样产出的 [Line] 与文字层路径完全同构，[Detector] 一行都不用改。
 */
object OcrEngine {

    private const val DET_MODEL = "ocr/ch_PP-OCRv4_det_infer.onnx"
    private const val REC_MODEL = "ocr/ch_PP-OCRv4_rec_infer.onnx"
    private const val REC_DICT = "ocr/ppocr_keys_v1.txt"

    /** 检测输入长边上限：越大越准也越慢，低端机取 1280 已经够用 */
    private const val DET_LIMIT = 1280
    private const val DET_THRESH = 0.30f
    private const val BOX_THRESH = 0.50f
    private const val UNCLIP_RATIO = 1.6f
    private const val UNCLIP_MAX_RATIO = 0.12f
    private const val MIN_BOX_SIDE = 3

    /**
     * 跨行框是否切开。
     *
     * 行与行横平竖直的扫描件上切开是对的；但手机拍的申请表整页带透视，
     * 同一行左右的纵坐标差出十几像素，相邻两行在检测层连成一个 L 形连通域，
     * 横着一刀切出来的「段」必然一头压上一头压下——切出来的行带比真实行
     * 整体高出一行，打码块就浮到上一行，露出来的偏偏是姓名和住址。
     * 整框采信虽然块偏大，但盖得住字：隐私工具宁可多盖，不可漏盖。
     * 与桌面端 `pdfmask_ocr._ROW_SPLIT` 同一个开关。
     */
    private const val ROW_SPLIT = true

    private const val REC_HEIGHT = 48
    /**
     * 单行裁剪的最大宽度；超过才压缩，别把正常行长压变形。
     *
     * 必须与 Windows 端 pdfmask_ocr.REC_MAX_W 保持一致（2560）。
     * 这里原本写的是 1280：180 dpi 下一行「标签：值，标签：值」常有 2000~2700 px 宽，
     * 按 48 高归一化后 nw 会到 2500 以上，被压到 1280 等于横向砍掉一半多，整行糊掉。
     * 实测后果是「证人：某姓名，公民身份证号码：…」这类长行整行识别失败——
     * 同一行上的姓名、出生日期、住址一起漏打，而短行（单独一列号码）仍然正常。
     */
    private const val REC_MAX_W = 2560

    /** 渲染页面用的 DPI（180 相当于 2.5 倍缩放）。
     *
     *  曾试验按桌面端口径抬到 270~300 dpi：对同一份 300 dpi 扫描件实测，
     *  长行识别不但没变准，反而多出噪声（「2城区新开北路」被读成「2区8新开北路」），
     *  代价是耗时接近翻倍。所以维持 180 dpi——提高分辨率换不来准确率，
     *  漏打与时序无关，问题在字框几何。
     */
    const val RENDER_DPI = 180
    const val PAD_RATIO = 0.85f

    /** 判断「这一列有墨」的亮度上限（0~255，纸面一般 150 以上） */
    private const val INK_LUMA = 110

    /** 裁切边找空白的最大回退量（折算成字高） */
    private const val EDGE_BACK_UNIT = 1.2f

    private val MEAN = floatArrayOf(0.485f, 0.456f, 0.406f)
    private val STD = floatArrayOf(0.229f, 0.224f, 0.225f)

    @Volatile private var env: OrtEnvironment? = null
    @Volatile private var det: OrtSession? = null
    @Volatile private var rec: OrtSession? = null
    @Volatile private var chars: Array<String>? = null
    @Volatile private var failed = false

    /** 最近一次初始化失败的原因，供界面如实提示（空串表示没失败过） */
    @Volatile var lastError: String = ""
        private set

    /**
     * 最近一次 [augment] 的体检结果：渲染了几页、det 出几个框、识别出几行。
     *
     * 0 检出的三种情况必须能分开：「OCR 没跑起来」「跑了但一个字没认出来」
     * 「认出来了但规则没命中」。只报「没有识别到隐私信息」，用户和排查的人
     * 都只能靠猜。
     */
    @Volatile var lastStats: String = ""
        private set

    private var statPages = 0
    private var statBoxes = 0
    private var statLines = 0
    private var statFail = ""
    private var statPeak = 0f
    private var statFallback = 0
    private var statSample = ""

    /** 模型和推理库是否就绪；失败时整个 OCR 静默跳过，不影响其它功能 */
    fun available(ctx: Context): Boolean = ensure(ctx)

    @Synchronized
    private fun ensure(ctx: Context): Boolean {
        if (chars != null && det != null && rec != null) return true
        if (failed) return false
        return try {
            val e = OrtEnvironment.getEnvironment()
            val opts = OrtSession.SessionOptions().apply {
                // 低端机上别把核占满，留一个给界面线程
                setIntraOpNumThreads(max(1, min(4, Runtime.getRuntime().availableProcessors() - 1)))
                setOptimizationLevel(OrtSession.SessionOptions.OptLevel.ALL_OPT)
            }
            det = e.createSession(cacheModel(ctx, DET_MODEL), opts)
            rec = e.createSession(cacheModel(ctx, REC_MODEL), opts)
            chars = loadDict(ctx)
            env = e
            true
        } catch (t: Throwable) {
            failed = true
            // 记下原因：模型解压失败、内存不足、ABI 不匹配都会落到这里。
            // 以前是纯静默返回 false，用户只看到「没有识别到隐私信息」，
            // 分不清是「真没有」还是「OCR 根本没跑起来」。
            lastError = t.javaClass.simpleName + ": " + (t.message ?: "")
            false
        }
    }

    /** 模型放 assets 里，onnxruntime 只认文件路径，首次启动时解到私有目录 */
    private fun cacheModel(ctx: Context, asset: String): String {
        val out = File(ctx.filesDir, asset.replace('/', '_'))
        val needCopy = !out.exists() || runCatching {
            ctx.assets.open(asset).available().toLong() != out.length()
        }.getOrDefault(true)
        if (needCopy) {
            ctx.assets.open(asset).use { ins ->
                out.outputStream().use { outs -> ins.copyTo(outs) }
            }
        }
        return out.absolutePath
    }

    private fun loadDict(ctx: Context): Array<String> {
        val list = ArrayList<String>()
        list.add("")                                  // 0 = blank
        ctx.assets.open(REC_DICT).bufferedReader().useLines { seq ->
            seq.forEach { line -> list.add(line.trimEnd('\r', '\n')) }
        }
        list.add(" ")                                 // 末位 = 空格
        return list.toTypedArray()
    }

    // ------------------------------------------------------------------ 全角折半角

    /** 中文文档里全角数字/字母很常见，规则里的正则只认半角，这里 1:1 折过来 */
    fun foldWidth(c: Char): Char {
        val o = c.code
        if (o in 0xFF01..0xFF5E) return (o - 0xFEE0).toChar()
        if (o == 0x3000) return ' '
        return c
    }

    // ------------------------------------------------------------------ 推理

    private fun detTensor(bmp: Bitmap): Pair<FloatArray, IntArray> {
        val w = bmp.width
        val h = bmp.height
        val padW = (32 - w % 32) % 32
        val padH = (32 - h % 32) % 32
        val W = w + padW
        val H = h + padH
        val px = IntArray(w * h)
        bmp.getPixels(px, 0, w, 0, 0, w, h)
        val data = FloatArray(3 * H * W)
        val plane = H * W
        // 补边用白色（255），归一化后与训练时的 padding 一致
        for (c in 0 until 3) {
            val mean = MEAN[c]
            val std = STD[c]
            val base = c * plane
            for (i in 0 until plane) data[base + i] = ((255f / 255f) - mean) / std
        }
        for (y in 0 until h) {
            val row = y * w
            for (x in 0 until w) {
                val p = px[row + x]
                val dst = y * W + x
                data[dst] = ((((p shr 16) and 0xFF) / 255f) - MEAN[0]) / STD[0]
                data[plane + dst] = ((((p shr 8) and 0xFF) / 255f) - MEAN[1]) / STD[1]
                data[2 * plane + dst] = (((p and 0xFF) / 255f) - MEAN[2]) / STD[2]
            }
        }
        return data to intArrayOf(1, 3, H, W)
    }

    /** 返回检测图坐标系的框：[x0, y0, x1, y1] */
    private fun detectBoxes(bmp: Bitmap): List<FloatArray> {
        val e = env ?: return emptyList()
        val d = det ?: return emptyList()
        val (data, shape) = detTensor(bmp)
        val tensor = OnnxTensor.createTensor(e, FloatBuffer.wrap(data), longArrayOf(
            shape[0].toLong(), shape[1].toLong(), shape[2].toLong(), shape[3].toLong()
        ))
        val out = try {
            d.run(mapOf(d.inputNames.first() to tensor)).use { r ->
                val t = r[0] as OnnxTensor
                val s = t.info.shape              // [1, 1, H, W]
                val buf = t.floatBuffer
                val arr = FloatArray(s[0].toInt() * s[1].toInt() * s[2].toInt() * s[3].toInt())
                buf.get(arr)
                arr to intArrayOf(s[0].toInt(), s[1].toInt(), s[2].toInt(), s[3].toInt())
            }
        } finally {
            tensor.close()
        }
        val prob = out.first
        val ph = out.second[2]
        val pw = out.second[3]
        // 概率图与补齐后的输入同尺寸，换算回未补齐的检测图
        val sx = bmp.width.toFloat() / pw
        val sy = bmp.height.toFloat() / ph

        val mask = BooleanArray(ph * pw)
        var any = false
        var peak = 0f
        for (i in 0 until ph * pw) {
            val v = prob[i]
            if (v > peak) peak = v
            if (v > DET_THRESH) { mask[i] = true; any = true }
        }
        // 概率图峰值是判断「模型到底有没有被激活」的唯一直接证据：
        // 整页 0.02 说明喂进去的图模型不认识（输入/前处理错了），
        // 0.9 以上说明检测正常，问题出在后面的过滤或识别环节。
        if (peak > statPeak) statPeak = peak
        if (!any) return emptyList()

        val boxes = ArrayList<FloatArray>()
        val visited = BooleanArray(ph * pw)
        val queue = IntArray(ph * pw)
        for (start in 0 until ph * pw) {
            if (!mask[start] || visited[start]) continue
            var head = 0
            var tail = 0
            queue[tail++] = start
            visited[start] = true
            var x0 = pw; var y0 = ph; var x1 = 0; var y1 = 0
            var sum = 0f; var n = 0
            while (head < tail) {
                val idx = queue[head++]
                val y = idx / pw
                val x = idx % pw
                if (x < x0) x0 = x
                if (x > x1) x1 = x
                if (y < y0) y0 = y
                if (y > y1) y1 = y
                sum += prob[idx]; n++
                for (dy in -1..1) {
                    val ny = y + dy
                    if (ny < 0 || ny >= ph) continue
                    for (dx in -1..1) {
                        val nx = x + dx
                        if (nx < 0 || nx >= pw) continue
                        val ni = ny * pw + nx
                        if (mask[ni] && !visited[ni]) {
                            visited[ni] = true
                            queue[tail++] = ni
                        }
                    }
                }
            }
            val bw = x1 - x0 + 1
            val bh = y1 - y0 + 1
            if (bw < MIN_BOX_SIDE || bh < MIN_BOX_SIDE) continue
            if (sum / n < BOX_THRESH) continue
            // unclip：按面积/周长外扩，把笔画框撑成整行框。两个方向需求正好相反：
            //   · 横向必须留够余量，否则行首行尾的字被切掉半个
            //     （「出生日期」读成「出生期」、末尾的「日」丢掉）；
            //   · 纵向绝不能大，长行按公式会扩到 0.8 倍行高，把上下相邻行
            //     吞进裁剪框，识别出来是「楼2单元…楼2执行人…」这种半截串。
            // 所以横向照公式扩，纵向只对细长行（bw >= 6*bh）压到 0.12 倍行高。
            // 与 Windows 端 pdfmask_ocr._detect 逐行对齐，两端同图同结果。
            val d = bw * bh * UNCLIP_RATIO / (2f * (bw + bh) + 1e-6f)
            val dx = d
            val dy = if (bw >= 6 * bh) min(d, bh * UNCLIP_MAX_RATIO) else d
            // 后两个值：外扩**之前**的上下边（就是笔画本身）。外扩是给识别留余量的，
            // 里面已经含了相邻行；字高只能取紧框，否则打码块会盖到上一行。
            boxes.add(floatArrayOf(
                (x0 - dx) * sx, (y0 - dy) * sy, (x1 + 1 + dx) * sx, (y1 + 1 + dy) * sy,
                y0 * sy, (y1 + 1) * sy
            ))
        }
        return boxes
    }

    /**
     * 把裁切边推到最近的空白列上（left：往左找；right：往右找）。
     *
     * 边上的第一列本来就没墨时原样返回；一路找不到空白列就退到 limit（最多 1.2 字高）。
     * 返回的是新的裁切边（左边含、右边不含，与 [Bitmap.createBitmap] 一致）。
     */
    private fun blankEdge(
        bmp: Bitmap, x: Int, y0: Int, y1: Int, limit: Int, bw: Int, right: Boolean
    ): Int {
        val hh = max(1, y1 - y0)
        val room = (if (right) bw - x else x).coerceAtLeast(0)
        val w = min(limit, room)
        if (w <= 0) return x
        val sx = if (right) x else x - w
        val px = IntArray(w * hh)
        bmp.getPixels(px, 0, w, sx, y0, w, hh)
        for (k in 0 until w) {
            val col = if (right) k else w - 1 - k
            var ink = 0
            for (r in 0 until hh) {
                val c = px[r * w + col]
                val l = ((((c shr 16) and 0xFF) * 299 + ((c shr 8) and 0xFF) * 587 +
                    (c and 0xFF) * 114) / 1000)
                if (l < INK_LUMA) ink++
            }
            if (ink <= 1) return if (right) sx + col else sx + col + 1
        }
        // 一条空白列都没找到：说明这一段整片都有墨（扫描件带底纹、纸面噪点没去干净），
        // 没有几何边界可依。此时不能扩到上限——实测刁难文档 4 会把左右邻栏整段吞进来，
        // 姓名被读成「季秀英」。没有边界就按原框走，与 Windows 端同一条判据。
        return x
    }

    /**
     * 一个检测框里压着两行字时，把它切成两段，让两行各自识别。
     *
     * 为什么必须切：相机拍的公文，行距紧、又带透视，PP-OCR 的检测头会把
     * 「申请人：某姓名，男，1983年8月10日生，某省某市住址」和它下面那行
     * 「平城区新开北路429-2-4-11，公民身份证号码：」连成一个连通域。整块
     * 送进识别网络，读出来是「城区新利花,男,193年8月10日」这种把两行揉在
     * 一起的乱码——姓名就此丢失，打码块也跟着落到行距里。
     *
     * 判据（全部相对，不针对任何一份文档调参）：
     *  - 框高不到 1.45 个字高，不切（单行框常有 2~3 行高，不能按比例切）；
     *  - 只在框内找「整行都白」的空白段：按纸面亮度取阈值（墨迹一般不到
     *    纸面的六成），只看检测框的横向内容范围——crop 左右各有 0.85 字高的
     *    留白，那里常常压着页面边缘的竖排字，按全宽投影永远找不到空白；
     *  - 空白段上下都必须还剩至少 0.35 个字高的墨迹，两段各自不低于 0.55、
     *    不超过 1.7 个字高——否则那是字的笔画间隙或者框外的空白，不是行间；
     *  - 只切一刀（最多两段），宁可少切也不能把一个字切成两半。
     *
     * 返回空列表表示「不切」。元素是 [y0, y1)（crop 内像素），上下各留 4% 余量。
     */
    internal fun splitRows(
        lum: IntArray,
        w: Int,
        h: Int,
        unitH: Float,
        xL: Int = 0,
        xR: Int = -1,
        hintTop: Float = 0f,
        hintBottom: Float = h.toFloat(),
        enabled: Boolean = ROW_SPLIT
    ): List<IntArray> {
        if (!enabled) return emptyList()
        if (unitH <= 1f || lum.size < w * h) return emptyList()
        val x0 = xL.coerceIn(0, w - 2)
        val x1 = (if (xR < 0) w else xR).coerceIn(x0 + 1, w)
        val hT = hintTop.toInt().coerceIn(0, h - 1)
        val hB = hintBottom.roundToInt().coerceIn(hT + 1, h)
        // 单行框的检测框常有一倍半到两倍字高（含行距与检测余量），按比例切会
        // 把一个字劈开。只有「两行确实挤在一起」才值得动手。
        if (hB - hT < unitH * 1.45f) return emptyList()

        // 纸面亮度：处理过的扫描件墨迹亮度一般不到纸面的六成，
        // 用 85% 分位当纸面，再取 0.60 倍当墨迹门槛。
        // 这里不能沿用 Otsu + 往白侧推 35%：那种算法在「大片白纸 + 少量灰字」
        // 的拍照件上会把纸面的纹理也判成墨，行间空白永远找不到（实测这份
        // 材料上每一个框都「不切」，双行框全被整块识别成乱码）。
        val hist = IntArray(256)
        for (y in hT until hB) {
            val row = y * w
            for (x in x0 until x1) hist[lum[row + x].coerceIn(0, 255)]++
        }
        val total = (hB - hT) * (x1 - x0)
        var acc = 0
        var paper = 255
        val want = total * 0.85f
        for (v in 0..255) {
            acc += hist[v]
            if (acc >= want) { paper = v; break }
        }
        val dark = (paper * 0.60f).coerceIn(48f, 232f)
        val need = max(2, ((x1 - x0) * 0.006f).toInt())
        val rows = IntArray(h)
        for (y in hT until hB) {
            val row = y * w
            var c = 0
            for (x in x0 until x1) if (lum[row + x] < dark) c++
            rows[y] = c
        }

        // 候选空白段：整行都几乎没墨
        var cut = -1
        var cutLen = 0
        var y = hT
        while (y < hB) {
            if (rows[y] >= need) { y++; continue }
            var j = y
            while (j + 1 < hB && rows[j + 1] < need) j++
            val a = y
            val b = j + 1
            var up = 0
            for (k in hT until a) if (rows[k] >= need) up++
            var dn = 0
            for (k in b until hB) if (rows[k] >= need) dn++
            val top = a - hT
            val bot = hB - b
            // 空白段太窄的不算行间：抗锯齿会在笔画之间留下 1~2 像素的白缝，
            // 照着它切等于把一个字劈成两半。只挡「一两个像素的缝」——这份材料上
            // 真实的行间空隙最窄只有 7 像素（行距紧、又带透视），门槛取到 0.28
            // 个字高就把真正的双行框全挡掉了（那是老实现从不切行的直接原因）。
            val gapMin = max(2f, unitH * 0.08f)
            if (b - a >= gapMin &&
                up >= unitH * 0.35f && dn >= unitH * 0.35f &&
                top >= unitH * 0.55f && bot >= unitH * 0.55f &&
                top <= unitH * 1.7f && bot <= unitH * 1.7f
            ) {
                // 多个候选时取最靠近框中间的那个
                if (cut < 0 || abs((a + b) / 2f - (hT + hB) / 2f) <
                    abs((cut + cutLen) / 2f - (hT + hB) / 2f)
                ) {
                    cut = a
                    cutLen = b - a
                }
            }
            y = b
        }
        if (cut < 0) return emptyList()

        // 两段各自往 crop 的两端延伸：crop 上下各留了 0.2 字高的余量，
        // 收在 hint 上会把第二行的下半截（「429-2-4-11」这类）连同识别一起切掉，
        // 地址就退化成「429。口工」，规则匹配不上——省掉半行等于没修。
        return listOf(intArrayOf(0, cut), intArrayOf(cut, h))
    }

    /** 一行的识别结果：文本 + 每个字的 横向比例区间 [f0, f1] */
    private class Rec(val text: String, val spans: List<FloatArray>)

    private fun recognize(crop: Bitmap): Rec {
        val e = env ?: return Rec("", emptyList())
        val r = rec ?: return Rec("", emptyList())
        val w = crop.width
        val h = crop.height
        if (w < 2 || h < 2) return Rec("", emptyList())
        var nw = max(8, (w * REC_HEIGHT.toFloat() / h).roundToInt())
        nw = min(nw, REC_MAX_W)
        nw += (4 - nw % 4) % 4
        val scaled = Bitmap.createScaledBitmap(crop, nw, REC_HEIGHT, true)
        val px = IntArray(nw * REC_HEIGHT)
        scaled.getPixels(px, 0, nw, 0, 0, nw, REC_HEIGHT)
        if (scaled !== crop) scaled.recycle()

        val plane = REC_HEIGHT * nw
        val data = FloatArray(3 * plane)
        for (y in 0 until REC_HEIGHT) {
            val row = y * nw
            for (x in 0 until nw) {
                val p = px[row + x]
                val i = y * nw + x
                data[i] = ((((p shr 16) and 0xFF) / 255f) - 0.5f) / 0.5f
                data[plane + i] = ((((p shr 8) and 0xFF) / 255f) - 0.5f) / 0.5f
                data[2 * plane + i] = (((p and 0xFF) / 255f) - 0.5f) / 0.5f
            }
        }
        val tensor = OnnxTensor.createTensor(e, FloatBuffer.wrap(data),
            longArrayOf(1, 3, REC_HEIGHT.toLong(), nw.toLong()))
        val pred = try {
            r.run(mapOf(r.inputNames.first() to tensor)).use { res ->
                val t = res[0] as OnnxTensor
                val s = t.info.shape              // [1, T, C]
                val T = s[1].toInt()
                val C = s[2].toInt()
                val arr = FloatArray(T * C)
                t.floatBuffer.get(arr)
                arr to intArrayOf(T, C)
            }
        } finally {
            tensor.close()
        }
        val flat = pred.first
        val T = pred.second[0]
        val C = pred.second[1]
        val dict = chars ?: return Rec("", emptyList())

        fun argmax(off: Int): Int {
            var best = 0
            var bv = flat[off]
            for (c in 1 until C) {
                val v = flat[off + c]
                if (v > bv) { bv = v; best = c }
            }
            return best
        }

        // CTC 去重：相邻同类合并成一个字，同时记下时间步区间
        val sb = StringBuilder()
        val spans = ArrayList<FloatArray>()
        val ids = IntArray(T) { argmax(it * C) }
        for (g in ctcGroups(ids)) {
            val c = g[0]
            val ch = if (c < dict.size) dict[c] else ""
            // 空白字符不进结果：spans 与文本必须严格 1:1，否则字和框会错位
            if (ch.isBlank()) continue
            sb.append(foldWidth(ch[0]))
            spans.add(floatArrayOf(g[1].toFloat() / T, g[2].toFloat() / T))
        }
        return Rec(sb.toString(), spans)
    }

    // ------------------------------------------------------------------ 对外

    /**
     * 给一页补 OCR 结果。
     *
     * @param page 已经由 PDFBox 读出的页面（可能是空的 lines）
     * @param bitmap 该页渲染好的位图，坐标按 page.width / bitmap.width 换算
     * @param onStage 本页内部的进度（0~1），给界面上的「当前页」进度条用
     * @param job 暂停 / 停止开关；在页内的几个大阶段之间采样
     */
    fun readPage(
        page: PageText,
        bitmap: Bitmap,
        onStage: (Float) -> Unit = {},
        job: JobControl? = null
    ): List<Line> {
        job?.checkpoint()
        val bw = bitmap.width
        val bh = bitmap.height
        // 灰字 + 泛黄底 / 一边亮一边暗的扫描页，先拉黑白场、除掉光照再送进网络。
        // 不做这一步时，检测头对这类页面几乎不激活（实测整页 0 检出），
        // 与 Windows 端 OcrEngine 的 normalize_contrast / flatten_illumination 同源。
        //
        // 前处理只是「锦上添花」，绝不能让整页作废：以前它抛异常会一路冒到
        // augment 的 catch，整页直接判空，界面上还只显示「没有识别到隐私信息」。
        val work = try {
            OcrPreprocess.normalize(bitmap)
        } catch (t: Throwable) {
            if (statFail.isBlank()) statFail = "preprocess " + t.javaClass.simpleName
            null
        } ?: bitmap
        onStage(0.08f)
        // 扫描件 / 拍照件几乎都带零点几度的歪，歪着送进检测网络会整行漏掉。
        // 与 Windows 端一样：先摆正再检测，最后把框转回原来的页面坐标。
        val skew = try { OcrPreprocess.estimateSkew(work) } catch (t: Throwable) { 0f }
        val aligned = if (skew != 0f) OcrPreprocess.rotate(work, skew) else work
        onStage(0.18f)
        var lines: List<Line>
        try {
            lines = readPageInner(page, aligned, bw, bh, skew, onStage, job)
        } finally {
            if (aligned !== work) aligned.recycle()
            if (work !== bitmap) work.recycle()
        }
        // 加了前处理反而一个字都没认出来 → 退回原图再跑一次。
        // 前处理的判据是按页自适应的（对比度、光照），遇到「整页本来偏暗」
        // 或「彩色底纹」这类页面有可能把它拉坏；宁可多花一次检测，
        // 也不能因为一道可选的增强把整页判死。
        if (lines.isEmpty() && work !== bitmap) {
            statFallback++
            lines = readPageInner(page, bitmap, bw, bh, 0f, onStage, job)
        }
        onStage(1f)
        return lines
    }

    /**
     * 一页的检测 + 识别，产出与文字层路径完全同构的 [Line]。
     *
     * 坐标有三层，必须分清（以前混在一起，倾斜页上的框就是从这里开始偏的）：
     *  - 检测图坐标：缩小图上的像素，box 里还带 det 的紧框上下边；
     *  - 摆正图坐标（aligned）：`bitmap` 本身，裁剪、识别、量墨迹都在这一层；
     *  - 原图/页面坐标：按 [skew] 逆变换回去，再乘页面缩放，才是真正要打码的位置。
     *
     * 裁剪一定要在**摆正图**上按**摆正图坐标**取；一旦先转成原图坐标再去裁，
     * 歪 1 度、离页心 500px 就差出十几像素——正好差半行，识别会读到邻行去。
     */
    private fun readPageInner(page: PageText, bitmap: Bitmap, bw: Int, bh: Int,
                              skew: Float = 0f,
                              onStage: (Float) -> Unit = {},
                              job: JobControl? = null): List<Line> {
        // 检测在缩小图上跑（快），识别回到原图裁（准）
        val scale = min(1f, DET_LIMIT / max(bw, bh).toFloat())
        val small = if (scale < 1f) {
            Bitmap.createScaledBitmap(
                bitmap,
                max(1, (bw * scale).roundToInt()),
                max(1, (bh * scale).roundToInt()),
                true
            )
        } else bitmap
        val boxes = try {
            detectBoxes(small)
        } finally {
            if (small !== bitmap) small.recycle()
        }
        statBoxes += boxes.size
        onStage(0.34f)
        if (boxes.isEmpty()) {
            onStage(0.95f)
            return emptyList()
        }

        val inv = 1f / scale                      // 检测图 → 摆正图
        val scaleX = page.width / bw              // 摆正图 → 页面点
        val scaleY = page.height / bh
        val map = AlignMap(bw, bh, skew, page.width, page.height)
        fun toPage(r: Rect): Rect = map.toPage(r)

        // chars 是**页面坐标**下的逐字矩形；tol 是外扩框高度，只用于「同一行」的聚类容差。
        // hTop/hBot 是检测紧框的上下边（页面坐标），封顶时要靠它判断「行带上边是不是
        // 已经贴到字顶之上」——见下面按行距封顶那一段。
        class Item(
            val text: String, val chars: List<Rect>, val tol: Float,
            val hTop: Float = 0f, val hBot: Float = 0f
        ) {
            fun band(): Rect {
                var r = chars[0]
                for (k in 1 until chars.size) r = r.union(chars[k])
                return r
            }
        }

        val items = ArrayList<Item>()
        val total = boxes.size
        // 单行字高（摆正图像素）：判断「一个框里压了几行」全靠它。
        // 用紧框中位数，跨行框的紧框本身就是两行高，落在分布上端，不会把基准抬高。
        val unitHint = run {
            val hs = boxes.map { (it[5] - it[4]) * inv }.sorted()
            if (hs.isEmpty()) 0f else hs[hs.size / 2]
        }
        for ((bi, b) in boxes.withIndex()) {
            // 逐框识别是整页里最慢的一段，按框数报进度（0.34 → 0.90）
            onStage(0.34f + 0.56f * bi / total.coerceAtLeast(1))
            job?.checkpoint()
            val X0 = (b[0] * inv).toInt().coerceIn(0, bw - 1)
            val Y0 = (b[1] * inv).toInt().coerceIn(0, bh - 1)
            val X1 = ((b[2] * inv).toInt() + 1).coerceIn(X0 + 1, bw)
            val Y1 = ((b[3] * inv).toInt() + 1).coerceIn(Y0 + 1, bh)
            // 检测框常常比字形窄一点，按字高比例补边：识别看得全，打码也盖得住
            val h = (Y1 - Y0).coerceAtLeast(1)
            // 0.45 时末位数字常被切掉半个，放宽到 0.85（与 Windows 端 PAD_RATIO 对齐）
            val padX = max(2, (h * PAD_RATIO).roundToInt())
            val padY = max(2, (h * 0.20f).roundToInt())
            var cx0 = (X0 - padX).coerceAtLeast(0)
            val cy0 = (Y0 - padY).coerceAtLeast(0)
            var cx1 = (X1 + padX).coerceAtMost(bw)
            val cy1 = (Y1 + padY).coerceAtMost(bh)
            // 裁切不能从字中间开始，也不能在字中间收尾：被切掉半个的字，识别网络会
            // 当成噪声整字丢掉。第 1 页的身份证号就栽在这里——整串 140624198308101512
            // 只认出 40624198308101512，打码块跟着短一位，最前面那个「1」留在页面上。
            // 只看紧框那一条（hint 上下边之间）的像素，邻居行的墨不参与，所以最多
            // 退 1.2 个字高，不会把上一行/下一行的字拉进裁剪框。
            run {
                val lim = max(6, (unitHint * EDGE_BACK_UNIT).roundToInt())
                val ey0 = (b[4] * inv).toInt().coerceIn(0, bh - 1)
                val ey1 = ((b[5] * inv).toInt() + 1).coerceIn(ey0 + 1, bh)
                cx0 = blankEdge(bitmap, cx0, ey0, ey1, lim, bw, right = false)
                cx1 = blankEdge(bitmap, cx1, ey0, ey1, lim, bw, right = true)
            }
            val cw = cx1 - cx0
            val chh = cy1 - cy0
            if (cw < 6 || chh < 6) continue

            val crop = Bitmap.createBitmap(bitmap, cx0, cy0, cw, chh)
            val lum = IntArray(cw * chh)
            val hintTopRaw = (b[4] * inv - cy0)
            val hintBotRaw = max(hintTopRaw + 1f, (b[5] * inv - cy0))
            try {
                crop.getPixels(lum, 0, cw, 0, 0, cw, chh)
                for (i in lum.indices) {
                    val c = lum[i]
                    lum[i] = ((((c shr 16) and 0xFF) * 299 +
                        ((c shr 8) and 0xFF) * 587 +
                        (c and 0xFF) * 114) / 1000)
                }

                // 一个检测框里压着两行字时，必须切开分别识别。
                // 整条一起送进识别网络，横纵比被拉坏：输入宽度按 w*48/h 算，
                // h 一旦变成两行高，18 位身份证只剩每字 10px，只能认出中间十来位
                // ——打出来的块就是「只遮中间一段」；同时字框也成了两行高，
                // 打码块压到邻行。切开之后两个毛病一起消失。
                // 只在检测框的横向内容范围内找行间空白：crop 左右那圈留白里
                // 常压着页面边缘的竖排字，按全宽投影永远等不到「空行」
                val segs = splitRows(
                    lum, cw, chh, unitHint,
                    (X0 - cx0).coerceIn(0, cw - 1), (X1 - cx0).coerceIn(1, cw),
                    hintTopRaw, hintBotRaw
                )
                val ranges = if (segs.size > 1) segs else listOf(intArrayOf(0, chh))
                // 切段后再把整框也送进去识别一遍，两次结果互补：切段后每段文字
                // 清楚，姓名、号码认得准；但拍照件整页带透视，切点常常落在行中间，
                // 一句话被拦腰截断（「某省某市住址」的尾巴掉进下一段）。整框识别
                // 认得准跨段的住址与省市，认不准姓名——两条都报，矩形各自按真实
                // 墨迹给，重叠打码不碍事，漏盖才是事故。
                val allRanges = if (ranges.size > 1) ranges + listOf(intArrayOf(0, chh)) else ranges
                for (rg in allRanges) {
                    val sy0 = rg[0]
                    val sh = rg[1] - rg[0]
                    if (sh < 6) continue
                    val sub: Bitmap
                    val subLum: IntArray
                    if (rg[0] == 0 && rg[1] == chh) {
                        sub = crop
                        subLum = lum
                    } else {
                        sub = Bitmap.createBitmap(bitmap, cx0, cy0 + sy0, cw, sh)
                        subLum = lum.copyOfRange(sy0 * cw, rg[1] * cw)
                    }
                    val rr: Rec
                    try {
                        rr = recognize(sub)
                    } finally {
                        if (sub !== crop) sub.recycle()
                    }
                    val n = min(rr.text.length, rr.spans.size)
                    if (n <= 0) continue
                    // 切过段的框，整框紧框对单段已经没有意义：hintTop 落在段外会被压成 0，
                    // hintBot 又会顶到段底，等于给了一个「段高」的假 hint，行带搜索的
                    // 窗口中心和重叠判据全部跟着错位（框整体偏移，甚至落到行距里）。
                    // 段本身是按墨迹投影切出来的，段范围就是这一行的墨迹上下界，直接用。
                    val hTop: Float
                    val hBot: Float
                    if (allRanges.size > 1) {
                        hTop = 0f
                        hBot = sh.toFloat()
                    } else {
                        hTop = (hintTopRaw - sy0).coerceAtLeast(0f)
                        hBot = (hintBotRaw - sy0).coerceIn(hTop + 1f, sh.toFloat())
                    }
                    val sp = CharLayout.split(
                        subLum, cw, sh, rr.text.substring(0, n), rr.spans.subList(0, n),
                        hTop, hBot,
                        (X0 - cx0).toFloat(), (X1 - cx0).toFloat()
                    )
                    val top = (cy0 + sy0 + sp.top).toFloat()
                    val bot = (cy0 + sy0 + sp.bottom).toFloat()
                    val cs = ArrayList<Rect>(n)
                    for (k in 0 until n) {
                        cs.add(toPage(Rect(cx0 + sp.xs[k], top, cx0 + sp.xs[k + 1], bot)))
                    }
                    items.add(
                        Item(
                            rr.text.substring(0, n), cs, sh * scaleY,
                            map.toPage(Rect(cx0.toFloat(), cy0 + sy0 + hTop, cx1.toFloat(), cy0 + sy0 + hBot)).y0,
                            map.toPage(Rect(cx0.toFloat(), cy0 + sy0 + hTop, cx1.toFloat(), cy0 + sy0 + hBot)).y1
                        )
                    )
                }
            } finally {
                crop.recycle()
            }
        }
        if (items.isEmpty()) {
            onStage(0.95f)
            return emptyList()
        }

        // 按本页行距封顶：墨迹实测后一般不会超标，这里只兜「两条线粘成一段」这类极端情况。
        // 90% 行距几乎不会切到字，却能把误吞的邻行挡在外面。
        run {
            val cys = items.map { val r = it.band(); (r.y0 + r.y1) / 2f }.sorted()
            val gaps = ArrayList<Float>()
            for (k in 1 until cys.size) {
                val g = cys[k] - cys[k - 1]
                if (g > 1f) gaps.add(g)
            }
            if (gaps.isNotEmpty()) {
                gaps.sort()
                // 取 75 分位而不是中位数：同一行被切成几个框时，相邻框中心差只有
                // 几 pt（行内碎片），中位数被它们拉低，兜底高度和封顶高度跟着缩水。
                val pitch = gaps[minOf(gaps.size - 1, gaps.size * 3 / 4)]
                // 行距中位数会被跨行的检测框带偏：跨行框的中心落在两行之间，
                // 相邻中心的间距会被拉成半个行距，cap 反而缩小到把字裁掉。
                // 所以再用「本页单行字高」兜一道：取 25% 分位（跨行框都在分布上端，
                // 占不到四分之一），上限 1.35 倍、下限 0.9 倍，两头都不至于失真。
                val hs = items.map { it.band().height }.sorted()
                val unit = hs[hs.size / 4].coerceAtLeast(8f)
                val cap = min(pitch * 0.92f, unit * 1.35f).coerceAtLeast(unit * 0.90f)
                for (idx in items.indices) {
                    val it0 = items[idx]
                    val band = it0.band()
                    if (band.height > cap) {
                        // 封顶从哪一头裁，差别很大：行带上边已经越过紧框上边时，说明
                        // 「顶端屑墨」补边起了作用——草字头的两个点、汉字最上面那一横
                        // 就压在那里，这一段一旦被平均掉，字顶又会露出来（第 5 页
                        // 「某姓名」的艹只有两三个像素宽，正是这样露的）。
                        // 所以这种情况保住上边、只从下面收；否则按紧框中心对称收。
                        val hintH = it0.hBot - it0.hTop
                        val keepTop = hintH > 0f && band.y0 < it0.hTop - hintH * 0.05f
                        val c = (band.y0 + band.y1) / 2f
                        val top = if (keepTop) band.y0 else c - cap / 2f
                        items[idx] = Item(
                            it0.text,
                            it0.chars.map { Rect(it.x0, top, it.x1, top + cap) },
                            it0.tol, it0.hTop, it0.hBot
                        )
                    } else if (band.height < cap * 0.80f) {
                        // 反过来也兜一次底：检测头对小字给的框常常只有字高的一半
                        // （实测「某姓名」框高 11.7pt，字高约 26pt），打码块只盖住
                        // 字的上半截，下半截露在外面照样认得出。只向下补。
                        val add = (cap * 0.80f - band.height) / 2f
                        items[idx] = Item(
                            it0.text,
                            it0.chars.map { Rect(it.x0, it.y0 - add, it.x1, it.y1 + add) },
                            it0.tol, it0.hTop, it0.hBot
                        )
                    }
                }
            }
        }

        // 按纵向中心分行，与文字层路径的口径一致
        items.sortWith(compareBy({ val r = it.band(); (r.y0 + r.y1) / 2f }, { it.band().x0 }))
        // 聚类容差用的是「框高」，而检测头偶尔会把两三行（标题+副标题、正文+手写批注）
        // 框成一个大块，那个块的框高是单行的两三倍。一旦它被并进组，组的容差跟着涨，
        // 于是继续往下吞邻行（正反馈），最后整组 band 变成两三行高、起点被抬到上一行，
        // 打码块就「悬浮在字上方、盖不住字」。这里把单个框的容差夹到本页单行框高的
        // 1.35 倍以内：跨行框仍然算它自己那一行，但再也带不动邻行。
        // 取 25% 分位而不是中位数——跨行框都在分布上端，占不到四分之一。
        val tolCap = run {
            val ts = items.map { it.tol }.sorted()
            if (ts.isEmpty()) 0f else ts[ts.size / 4] * 1.35f
        }
        val groups = ArrayList<MutableList<Item>>()
        val centers = ArrayList<Float>()
        val heights = ArrayList<Float>()
        for (it in items) {
            val r = it.band()
            val cy = (r.y0 + r.y1) / 2f
            val tolUse = minOf(it.tol, tolCap)
            var hit = -1
            for (g in groups.indices) {
                // 容差系数必须与 Windows 端 pdfmask_ocr._group_lines 一致（0.42）。
                // 这里曾是 0.30：拍照件带透视变形和残余倾斜，同一行左右两端的中心 y 差
                // 常落在 30%~42% 之间，0.30 会把一行拆成两段——「证人：」一段、
                // 「XXX，公民身份证号码：…」另一段，标签和值分家，姓名/出生日期/住址
                // 整行漏打，而页面中间那些行没事。实测第 5 页「证人：」开头的行就这样丢的。
                if (abs(centers[g] - cy) <= max(2f, max(heights[g], tolUse) * 0.42f)) { hit = g; break }
            }
            if (hit < 0) {
                groups.add(mutableListOf(it))
                centers.add(cy)
                heights.add(tolUse)
            } else {
                groups[hit].add(it)
                heights[hit] = max(heights[hit], tolUse)
            }
        }

        // 行带的上下各留一点抗锯齿余量，但绝不超过与邻行之间空隙的 45%，
        // 这样既不会留下一条灰边，也不会把上一行/下一行的字一起糊掉。
        //
        // 【不再往字符框里加】这段 pad 以前直接并进 CharBox，打码时 Mosaic.apply
        // 又按「上 16%、下 12%」补一次，等于放了两遍：单行框变成 1.28×1.28≈1.64
        // 倍字高，越过行距压到下一行正常文字（第 1 页出生日期就糊掉了下面一行）。
        // 现在与桌面端同构：这里只产出字形本身的紧框，外扩统一由打码层做一次。
        fun bandOf(g: List<Item>): Rect {
            var r = g[0].band()
            for (k in 1 until g.size) r = r.union(g[k].band())
            return r
        }
        val order = groups.indices.sortedBy { centers[it] }
        val bands = groups.map { bandOf(it) }

        val out = ArrayList<Line>()
        for ((gi, g) in groups.withIndex()) {
            g.sortBy { it.band().x0 }
            val sb = StringBuilder()
            val boxesOut = ArrayList<CharBox?>()
            var prevX1 = Float.NaN
            var prevH = bands[gi].height
            for (it in g) {
                val band = it.band()
                val hgt = max(1f, band.height)
                // 两段之间空出半个字宽以上，才算一个空格（表格式排版常见）
                if (!prevX1.isNaN() && band.x0 - prevX1 > max(0.9f, min(prevH, hgt) * 0.42f)) {
                    sb.append(' ')
                    boxesOut.add(null)
                }
                for ((k, ch) in it.text.withIndex()) {
                    val r = it.chars[k]
                    sb.append(ch)
                    boxesOut.add(CharBox(ch, r))
                }
                prevX1 = band.x1
                prevH = hgt
            }
            if (sb.isNotBlank()) out.add(Line(sb.toString(), boxesOut, ocr = true))
        }
        statLines += out.size
        if (statSample.isBlank() && out.isNotEmpty()) statSample = out.first().text
        onStage(0.95f)
        return out
    }

    // ---- 手写体增强（可选 v6 模型，实验）--------------------------------
    private fun loadDictFile(f: File): Array<String> {
        val list = ArrayList<String>()
        list.add("")
        f.bufferedReader().useLines { seq ->
            seq.forEach { line -> list.add(line.trimEnd('\r', '\n')) }
        }
        list.add(" ")
        return list.toTypedArray()
    }

    private fun ensureHandwrite(ctx: Context): Boolean {
        val d = HandwriteModel.dir(ctx)
        if (!HandwriteModel.ready(ctx)) { lastError = "手写增强模型未下载"; return false }
        return try {
            val e = OrtEnvironment.getEnvironment()
            val opts = OrtSession.SessionOptions().apply {
                setIntraOpNumThreads(max(1, min(4, Runtime.getRuntime().availableProcessors() - 1)))
                setOptimizationLevel(OrtSession.SessionOptions.OptLevel.ALL_OPT)
            }
            det = e.createSession(File(d, "det.onnx").absolutePath, opts)
            rec = e.createSession(File(d, "rec.onnx").absolutePath, opts)
            chars = loadDictFile(File(d, "dict.txt"))
            env = e
            failed = false
            true
        } catch (t: Throwable) {
            failed = true
            lastError = t.javaClass.simpleName + ": " + (t.message ?: "")
            false
        }
    }

    private fun closeActive() {
        try { det?.close() } catch (_: Throwable) {}
        try { rec?.close() } catch (_: Throwable) {}
        det = null; rec = null; chars = null; failed = false
    }

    /**
     * 手写体增强复扫：临时加载用户下载的 v6 模型，只对 targetPages 渲染识别，
     * 返回选页的 OCR 行（未选页 lines 为空）。结束后关闭 v6 会话，下一份/
     * 默认扫描会由 [ensure] 自动重新加载内置 v4 模型，互不影响。
     */
    fun augmentHandwrite(
        ctx: Context,
        src: File,
        pages: List<PageText>,
        targetPages: Set<Int>,
        onProgress: (Int) -> Unit = {},
        job: JobControl? = null,
        onPageFrac: (Float) -> Unit = {}
    ): List<PageText> {
        closeActive()
        val emptyOut = pages.map { it.copy(lines = emptyList()) }
        if (targetPages.isEmpty()) { lastStats = "未选页"; return emptyOut }
        if (!ensureHandwrite(ctx)) { lastStats = "手写模型未就绪"; return emptyOut }
        try {
            return augment(ctx, src, pages, onProgress, job, onPageFrac, targetPages)
        } finally {
            closeActive()
        }
    }

    /**
     * 串起「哪些页要 OCR → 渲染 → 识别」。
     *
     * 判据与桌面端一致：这页几乎没有字，或者字很少但整页被图片盖住。
     * 任何一页出错都只跳过该页，不影响其它页和整体流程。
     */
    fun augment(
        ctx: Context,
        src: File,
        pages: List<PageText>,
        onProgress: (Int) -> Unit = {},
        job: JobControl? = null,
        onPageFrac: (Float) -> Unit = {},
        targetPages: Set<Int>? = null,
        onPageBegin: (Int, Int) -> Unit = { _, _ -> }
    ): List<PageText> {
        statPages = 0
        statBoxes = 0
        statLines = 0
        statFail = ""
        statPeak = 0f
        statFallback = 0
        statSample = ""
        if (!ensure(ctx)) {
            lastStats = "模型未就绪"
            return if (targetPages != null) pages.map { it.copy(lines = emptyList()) } else pages
        }
        val need = if (targetPages != null) pages.filter { it.index in targetPages }
                   else pages.filter { it.lines.isEmpty() }
        if (need.isEmpty()) {
            lastStats = "无需 OCR"
            return if (targetPages != null) pages.map { it.copy(lines = emptyList()) } else pages
        }
        val result = if (targetPages != null) pages.map { it.copy(lines = emptyList()) }.toMutableList()
                     else pages.toMutableList()
        var pfd: ParcelFileDescriptor? = null
        var renderer: PdfRenderer? = null
        try {
            pfd = ParcelFileDescriptor.open(src, ParcelFileDescriptor.MODE_READ_ONLY)
            renderer = PdfRenderer(pfd)
            for ((i, p) in need.withIndex()) {
                // 页与页之间是天然的暂停点：上一页做完了才停，不会把一页切一半
                job?.checkpoint()
                onPageBegin(p.index + 1, pages.size)
                onProgress(i + 1)
                onPageFrac(0f)
                if (p.index < 0 || p.index >= renderer.pageCount) continue
                val bmp = try {
                    renderer.openPage(p.index).use { pg ->
                        val scale = RENDER_DPI / 72f
                        val w = max(1, (pg.width * scale).roundToInt())
                        val h = max(1, (pg.height * scale).roundToInt())
                        val b = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
                        // PdfRenderer 不铺底色，透明区会被当成黑色，先填白
                        Canvas(b).drawColor(Color.WHITE)
                        pg.render(b, null, null, PdfRenderer.Page.RENDER_MODE_FOR_DISPLAY)
                        b
                    }
                } catch (t: Throwable) {
                    noteFail("render", t)
                    null
                } ?: continue
                statPages++
                val lines = try {
                    readPage(p, bmp, onPageFrac, job)
                } catch (t: Throwable) {
                    // 用户点了「停止」：这不是故障，不能计到体检数字里，直接往上拔
                    if (t is JobCancelled) throw t
                    noteFail("ocr", t)
                    emptyList()
                } finally {
                    bmp.recycle()
                }
                if (lines.isNotEmpty()) result[p.index] = p.copy(lines = lines)
                onPageFrac(1f)
            }
        } catch (t: Throwable) {
            // 用户主动停：同样不是「渲染不了」，原样往上拔
            if (t is JobCancelled) throw t
            // 渲染不了就当没有 OCR，保持原样——但原因必须留下来，不能静默
            noteFail("open", t)
        } finally {
            try { renderer?.close() } catch (_: Throwable) {}
            try { pfd?.close() } catch (_: Throwable) {}
        }
        lastStats = "渲染 $statPages 页 · 检测框 $statBoxes 个 · 认出文字行 $statLines 行" +
            (if (statPages > 0) " · 峰值 ${String.format(java.util.Locale.US, "%.2f", statPeak)}" else "") +
            (if (statFallback > 0) " · 退回原图 $statFallback 页" else "") +
            (if (statSample.isNotBlank()) " · 首行「${statSample.take(16)}」" else "") +
            (if (statFail.isNotBlank()) " · 中断：$statFail" else "")
        // 打进 logcat，插上数据线就能看到这一份到底是「没渲染」「没出框」还是「没认出字」
        android.util.Log.i("PdfMaskOcr", lastStats)
        return result
    }

    /** 记下第一处异常：真正吞掉整份文档的，往往是内存不足而不是网络或模型 */
    private fun noteFail(where: String, t: Throwable) {
        if (statFail.isNotBlank()) return
        statFail = where + " " + t.javaClass.simpleName
        if (lastError.isBlank()) lastError = statFail + (t.message?.let { " ($it)" } ?: "")
        android.util.Log.e("PdfMaskOcr", "OCR 中断于 $where", t)
    }
}

/**
 * CTC 贪心解码：把「每帧的 argmax 字符索引」压成 `[字符索引, 起始帧, 结束帧)`。
 *
 * 抽成纯函数是为了能被单元测试覆盖。这里曾经出过一个把整份扫描件打成 0 检出的
 * 事故：CTC 的 blank 是 0，而「还没有上一个字符」用 -1 当哨兵，若把 -1 也送进
 * 字典查表就是 `ArrayIndexOutOfBoundsException: length=6625; index=-1`，
 * 异常又被上层 catch 吞成「这页没有文字」，界面上只显示「没有识别到隐私信息」。
 * 所以这里只收 > 0 的索引，0 与 -1 一律跳过。
 */
internal fun ctcGroups(ids: IntArray): List<IntArray> {
    val out = ArrayList<IntArray>()
    var prev = -1
    var t0 = 0
    for (t in ids.indices) {
        val c = ids[t]
        if (c == prev) continue
        if (prev > 0) out.add(intArrayOf(prev, t0, t))
        prev = c
        t0 = t
    }
    if (prev > 0) out.add(intArrayOf(prev, t0, ids.size))
    return out
}
