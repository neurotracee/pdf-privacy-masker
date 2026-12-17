package com.neurotracee.pdfmask.core

import android.graphics.Bitmap
import android.graphics.Color
import android.graphics.pdf.PdfRenderer
import android.os.ParcelFileDescriptor
import android.content.Context
import com.tom_roush.pdfbox.android.PDFBoxResourceLoader
import com.tom_roush.pdfbox.cos.COSName
import com.tom_roush.pdfbox.pdmodel.PDDocument
import com.tom_roush.pdfbox.pdmodel.PDPage
import com.tom_roush.pdfbox.pdmodel.PDPageContentStream
import com.tom_roush.pdfbox.pdmodel.common.PDRectangle
import com.tom_roush.pdfbox.pdmodel.graphics.image.JPEGFactory
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.OutputStream
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * 打码并输出。
 *
 * 做法：把每一页按目标 DPI 渲染成位图 → 在命中位置做像素级马赛克 →
 * 整页重新压成 JPEG 组装成新的 PDF。
 *
 * 这样输出文件里只有图片，没有文字层：原文档的任何文字都不再存在，
 * 复制、搜文字都取不到原文，比「在原 PDF 上盖一个矩形」彻底。
 */
object PdfMasker {

    data class Options(val dpi: Int = 160, val quality: Int = 78)

    /**
     * 源文件句柄：渲染器 + 只读的 PDFBox 文档（用来读注释文字），一次打开多页复用。
     */
    private class Source(
        val pfd: ParcelFileDescriptor,
        val renderer: PdfRenderer,
        val doc: PDDocument?
    ) : java.io.Closeable {
        val pages: Int get() = renderer.pageCount

        override fun close() {
            try {
                doc?.close()
            } catch (_: Exception) {
            }
            try {
                renderer.close()
            } catch (_: Exception) {
            }
            try {
                pfd.close()
            } catch (_: Exception) {
            }
        }
    }

    private fun openSource(src: File): Source {
        val pfd = ParcelFileDescriptor.open(src, ParcelFileDescriptor.MODE_READ_ONLY)
        val renderer = try {
            PdfRenderer(pfd)
        } catch (t: Throwable) {
            try {
                pfd.close()
            } catch (_: Exception) {
            }
            throw t
        }
        // 注释（批注、便签、FreeText）不在正文文字流里，PdfRenderer 会把它们
        // 连同文字一起画进位图——号码就成了像素，永远不会被识别到。所以先用
        // PDFBox 读出注释文字，命中敏感内容就把该注释整块区域也盖上马赛克。
        val srcDoc: PDDocument? = try {
            PDDocument.load(src)
        } catch (_: Exception) {
            null
        }
        return Source(pfd, renderer, srcDoc)
    }

    /**
     * 渲染一页并把马赛克打进像素。
     * @param items 本页要打码的自动/手动命中
     * @param annots 本页涉敏注释的整块区域
     */
    private fun renderMasked(
        source: Source,
        index: Int,
        items: List<Finding>,
        annots: List<Rect>,
        erasers: Map<Int, List<EraserMark>>,
        dpi: Int,
        replaces: Map<Int, String> = emptyMap(),
        maskStyle: String = Mosaic.STYLE_PIXEL,
        onFrac: (Float) -> Unit
    ): Bitmap {
        val page = source.renderer.openPage(index)
        val pw = page.width.toFloat()
        val ph = page.height.toFloat()
        val scale = dpi / 72f
        val w = max(1, (pw * scale).roundToInt())
        val h = max(1, (ph * scale).roundToInt())

        val bmp = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
        try {
            bmp.eraseColor(Color.WHITE)
            page.render(bmp, null, null, PdfRenderer.Page.RENDER_MODE_FOR_DISPLAY)
        } finally {
            page.close()
        }
        onFrac(0.25f)

        // 有替换值的条目**不涂马赛克**：先涂灰再往上写字，背景还是灰的，
        // 等于没替换成中性文字。两组几何完全分开处理。
        val repItems = items.filter { replaces.containsKey(it.id) }
        val maskItems = items.filterNot { replaces.containsKey(it.id) }

        // 橡皮擦：从「要打码的区域」里减掉用户划过的小块。
        // 减法的好处是那些像素**从来没被写过**，显示的就是原图，
        // 反复叠划也不会出现错位副本（以前从备份回贴会有重影）。
        val eraserRects = erasers[index].orEmpty()
        if (maskItems.isNotEmpty()) {
            Mosaic.apply(bmp, maskItems, w / pw, h / ph, eraserRects, maskStyle)
        }
        if (repItems.isNotEmpty()) {
            MaskText.draw(
                bmp,
                repItems.map { MaskText.Item(it, replaces[it.id] ?: "") },
                w / pw, h / ph
            )
        }
        if (annots.isNotEmpty()) {
            Mosaic.apply(
                bmp, annots.map { Finding(index, Kind.ANNOT, "", it) },
                w / pw, h / ph, eraserRects, maskStyle
            )
        }
        return bmp
    }

    /** 把一页位图压成 JPEG 并挂到一个新页面上 */
    private fun addImagePage(doc: PDDocument, bmp: Bitmap, pw: Float, ph: Float, quality: Int) {
        val bos = ByteArrayOutputStream()
        bmp.compress(Bitmap.CompressFormat.JPEG, quality, bos)
        val img = JPEGFactory.createFromStream(doc, ByteArrayInputStream(bos.toByteArray()))
        val pdfPage = PDPage(PDRectangle(pw, ph))
        doc.addPage(pdfPage)
        PDPageContentStream(doc, pdfPage).use { cs ->
            cs.drawImage(img, 0f, 0f, pw, ph)
        }
    }

    private fun pageSize(source: Source, index: Int): Pair<Float, Float> {
        val p = source.renderer.openPage(index)
        return try {
            p.width.toFloat() to p.height.toFloat()
        } finally {
            p.close()
        }
    }

    fun mask(
        context: Context,
        src: File,
        findings: List<Finding>,
        out: OutputStream,
        options: Options = Options(),
        erasers: Map<Int, List<EraserMark>> = emptyMap(),
        replaces: Map<Int, String> = emptyMap(),
        maskStyle: String = Mosaic.STYLE_PIXEL,
        job: JobControl? = null,
        onPage: (Int, Float) -> Unit = { _, _ -> },
        onProgress: (Float) -> Unit = {},
        /**
         * 要写进输出的页（0 基、**按给定顺序**）。null = 原文档全部页按原顺序。
         * 按页导出就靠它：顺序即用户点选顺序，重复/越界的页由调用方先清洗。
         */
        pageOrder: List<Int>? = null
    ): MaskSummary {
        PDFBoxResourceLoader.init(context.applicationContext)
        val source = openSource(src)
        val total = source.pages
        val order = (pageOrder ?: (0 until total).toList()).filter { it in 0 until total }
        val doc = PDDocument()
        val stats = LinkedHashMap<String, Int>()
        val hitPages = HashSet<Int>()
        var count = 0
        try {
            for ((k, i) in order.withIndex()) {
                // 页与页之间是安全点：上一页已经写进 PDF 了，停下来不会留下半页
                job?.checkpoint()
                onPage(k, 0f)
                val items = findings.filter { it.page == i && !it.suspect }
                if (items.isNotEmpty()) {
                    hitPages.add(i)
                    count += items.size
                    for (f in items) {
                        val lab = if (com.neurotracee.pdfmask.AppPrefs.isEn) Kind.labelEn(f.type)
                        else Kind.label(f.type)
                        stats[lab] = (stats[lab] ?: 0) + 1
                    }
                }
                val annotRects = annotationRects(source.doc, i)
                if (annotRects.isNotEmpty()) {
                    hitPages.add(i)
                    count += annotRects.size
                    val lab = if (com.neurotracee.pdfmask.AppPrefs.isEn) Kind.labelEn(Kind.ANNOT)
                    else Kind.label(Kind.ANNOT)
                    stats[lab] = (stats[lab] ?: 0) + annotRects.size
                }

                // 页尺寸按渲染器报的值来定（与渲染位图同一套坐标，不会出现半页白边）
                val (pw, ph) = pageSize(source, i)
                val bmp = renderMasked(source, i, items, annotRects, erasers, options.dpi, replaces, maskStyle) { fr ->
                    onPage(k, fr)
                }
                try {
                    addImagePage(doc, bmp, pw, ph, options.quality)
                } finally {
                    bmp.recycle()
                }
                onPage(k, 0.7f)
                onPage(k, 1f)
                if (order.isNotEmpty()) onProgress((k + 1f) / order.size)
            }
            doc.save(out)
        } finally {
            try {
                doc.close()
            } catch (_: Exception) {
            }
            source.close()
        }
        return MaskSummary(order.size, count, stats, hitPages.size)
    }

    /**
     * 逐页导出为图片：一次打开源文件，按 [pages] 的顺序逐页渲染并打码，
     * 把位图交给 [sink] 去压缩写出。[sink] 负责回收位图（返回后这里也会兜底）。
     */
    fun exportImages(
        context: Context,
        src: File,
        pages: List<Int>,
        findings: List<Finding>,
        options: Options = Options(),
        erasers: Map<Int, List<EraserMark>> = emptyMap(),
        replaces: Map<Int, String> = emptyMap(),
        maskStyle: String = Mosaic.STYLE_PIXEL,
        job: JobControl? = null,
        onPage: (Int, Float) -> Unit = { _, _ -> },
        onProgress: (Float) -> Unit = {},
        sink: (orderIndex: Int, pageIndex: Int, bmp: Bitmap) -> Unit
    ) {
        PDFBoxResourceLoader.init(context.applicationContext)
        val source = openSource(src)
        val order = pages.filter { it in 0 until source.pages }
        try {
            for ((k, i) in order.withIndex()) {
                job?.checkpoint()
                onPage(k, 0f)
                val items = findings.filter { it.page == i && !it.suspect }
                val annots = annotationRects(source.doc, i)
                val bmp = renderMasked(source, i, items, annots, erasers, options.dpi, replaces, maskStyle) { fr ->
                    onPage(k, fr)
                }
                try {
                    sink(k, i, bmp)
                } finally {
                    if (!bmp.isRecycled) bmp.recycle()
                }
                onPage(k, 1f)
                if (order.isNotEmpty()) onProgress((k + 1f) / order.size)
            }
        } finally {
            source.close()
        }
    }

    /**
     * 逐页导出为独立 PDF：一次打开源文件，每页打码后单独存成一个文档，
     * 输出流由 [sink] 提供（SAF 的 createDocument 结果）。
     */
    fun exportPagePdfs(
        context: Context,
        src: File,
        pages: List<Int>,
        findings: List<Finding>,
        options: Options = Options(),
        erasers: Map<Int, List<EraserMark>> = emptyMap(),
        replaces: Map<Int, String> = emptyMap(),
        maskStyle: String = Mosaic.STYLE_PIXEL,
        job: JobControl? = null,
        onPage: (Int, Float) -> Unit = { _, _ -> },
        onProgress: (Float) -> Unit = {},
        sink: (orderIndex: Int, pageIndex: Int) -> OutputStream
    ) {
        PDFBoxResourceLoader.init(context.applicationContext)
        val source = openSource(src)
        val order = pages.filter { it in 0 until source.pages }
        try {
            for ((k, i) in order.withIndex()) {
                job?.checkpoint()
                onPage(k, 0f)
                val items = findings.filter { it.page == i && !it.suspect }
                val annots = annotationRects(source.doc, i)
                val (pw, ph) = pageSize(source, i)
                val bmp = renderMasked(source, i, items, annots, erasers, options.dpi, replaces, maskStyle) { fr ->
                    onPage(k, fr)
                }
                val doc = PDDocument()
                try {
                    try {
                        addImagePage(doc, bmp, pw, ph, options.quality)
                    } finally {
                        bmp.recycle()
                    }
                    sink(k, i).use { doc.save(it) }
                } finally {
                    try {
                        doc.close()
                    } catch (_: Exception) {
                    }
                }
                onPage(k, 1f)
                if (order.isNotEmpty()) onProgress((k + 1f) / order.size)
            }
        } finally {
            source.close()
        }
    }

    /**
     * 本页里内容涉敏的注释区域，坐标以页面左上角为原点、单位 PDF 点。
     *
     * 只判断「有没有敏感内容」，不做逐字定位：注释的排版由阅读器自己决定，
     * 与其猜字形位置，不如整块盖掉——FreeText 的内容就长在它的矩形里。
     * 页面带 /Rotate 时按顺时针角度换算到渲染后的方向。
     */
    private fun annotationRects(doc: PDDocument?, index: Int): List<Rect> {
        if (doc == null || index < 0 || index >= doc.numberOfPages) return emptyList()
        val page = try {
            doc.getPage(index)
        } catch (_: Exception) {
            return emptyList()
        }
        val annots = try {
            page.annotations
        } catch (_: Exception) {
            null
        } ?: return emptyList()
        val box = try {
            page.cropBox ?: page.mediaBox
        } catch (_: Exception) {
            return emptyList()
        }
        val pw = box.width
        val ph = box.height
        if (pw <= 0f || ph <= 0f) return emptyList()
        val rot = ((page.rotation % 360) + 360) % 360
        val out = mutableListOf<Rect>()
        for (a in annots) {
            val txt = try {
                val co = a.cosObject
                listOfNotNull(
                    co.getString(COSName.CONTENTS),
                    co.getString(COSName.SUBJ),
                    co.getString(COSName.getPDFName("T"))
                ).joinToString(" ").trim()
            } catch (_: Exception) {
                ""
            }
            if (txt.isEmpty() || !Detector.looksSensitive(txt)) continue
            val r = try {
                a.rectangle
            } catch (_: Exception) {
                null
            } ?: continue
            val x0 = r.lowerLeftX - box.lowerLeftX
            val x1 = r.upperRightX - box.lowerLeftX
            val y0 = ph - (r.upperRightY - box.lowerLeftY)
            val y1 = ph - (r.lowerLeftY - box.lowerLeftY)
            val mapped = when (rot) {
                90 -> Rect(ph - y1, x0, ph - y0, x1)
                180 -> Rect(pw - x1, ph - y1, pw - x0, ph - y0)
                270 -> Rect(y0, pw - x1, y1, pw - x0)
                else -> Rect(x0, y0, x1, y1)
            }
            if (mapped.width < 2f || mapped.height < 2f) continue
            out.add(mapped)
        }
        return out
    }
}

/**
 * 真马赛克：块均值降采样 + 向区域均色压平 + 整体压暗 + 确定性噪声。
 * 块内的字形信息被直接丢弃，不是「盖一层半透明蒙版」那种能被还原的做法。
 */
object Mosaic {

    // 与桌面端 pdfmask.MASK_BLOCK_RATIO / _pixelate(flatten=) 保持一致：
    // 块边长 = 0.75 倍字高，每个汉字只剩 1~2 块，笔画结构不复存在；
    // 压平系数 0.42 把块内残余的明暗分布再削掉一层，只剩没有对应关系的灰度差。
    // 两端不一致时，同一个文件在手机和电脑上打出来的效果肉眼可辨，会被当成 bug。
    private const val FLATTEN = 0.42f
    private const val DARKEN = 0.62f
    private const val BLOCK_RATIO = 0.75f

    // 四种打码效果，取值与桌面端 pdfmask.MASK_STYLES 一致：pixel 是旧行为（默认不变）。
    const val STYLE_PIXEL = "pixel"
    const val STYLE_BLUR = "blur"
    const val STYLE_SMEAR = "smear"
    const val STYLE_DOTS = "dots"
    val STYLES = listOf(STYLE_PIXEL, STYLE_BLUR, STYLE_SMEAR, STYLE_DOTS)

    fun normalizeStyle(s: String?): String = if (s != null && s in STYLES) s else STYLE_PIXEL

    fun apply(
        bmp: Bitmap,
        items: List<Finding>,
        sx: Float,
        sy: Float,
        erasers: List<EraserMark> = emptyList(),
        style: String = STYLE_PIXEL
    ) {
        val W = bmp.width
        val H = bmp.height
        for (f in items) {
            // 先减掉被擦掉的小块，再对剩下的每一块做马赛克。
            // 擦干净的地方不会被写入，原文原样保留，不存在「贴回一份副本」。
            // 只减「比这一块更早」的擦除：先擦一片、再在里面手动画框时，
            // 新框的 seq 更大，不会被旧擦除减掉，表现就是「框得进去」。
            val cuts = if (erasers.isEmpty()) emptyList()
                       else erasers.filter { it.seq > f.seq }.map { it.rect }
            val parts = if (cuts.isEmpty()) listOf(f.rect)
                        else MaskRegion.subtract(f.rect, cuts)
            for (r in parts) {
                // 余量几何只有一份（MaskGeom），预览画的就是这里涂的
                val m = MaskGeom.pad(r)
                val bx0 = m.x0
                val by0 = m.y0
                val bx1 = m.x1
                val by1 = m.y1
                val x0 = (bx0 * sx - 1.5f).toInt().coerceIn(0, W - 1)
                val y0 = (by0 * sy - 1.5f).toInt().coerceIn(0, H - 1)
                val x1 = (bx1 * sx + 1.5f).toInt().coerceIn(x0 + 1, W)
                val y1 = (by1 * sy + 1.5f).toInt().coerceIn(y0 + 1, H)
                val w = x1 - x0
                val h = y1 - y0
                if (w < 3 || h < 3) continue
                val px = IntArray(w * h)
                bmp.getPixels(px, 0, w, x0, y0, w, h)
                applyStyle(px, w, h, x0, y0, style)
                bmp.setPixels(px, 0, w, x0, y0, w, h)
            }
        }
    }

    /** 按所选效果改写这一块像素；未知取值一律退回像素马赛克（老行为）。 */
    fun applyStyle(
        px: IntArray,
        w: Int,
        h: Int,
        originX: Int = 0,
        originY: Int = 0,
        style: String = STYLE_PIXEL
    ) {
        when (normalizeStyle(style)) {
            STYLE_BLUR -> blur(px, w, h, originX, originY)
            STYLE_SMEAR -> smear(px, w, h, originX, originY)
            STYLE_DOTS -> dots(px, w, h)
            else -> pixelate(px, w, h, originX, originY)
        }
    }

    private fun clampF(v: Float): Int = if (v < 0f) 0 else if (v > 255f) 255 else v.toInt()
    private fun clampI(v: Int): Int = if (v < 0) 0 else if (v > 255) 255 else v

    private fun noiseAt(x: Int, y: Int, range: Int): Int {
        var seed = (x + 17) * 73856093 xor (y + 29) * 19349663
        seed = seed xor (seed ushr 13)
        seed *= 1274126177
        seed = seed xor (seed ushr 16)
        val span = range * 2 + 1
        return (seed and 0x7FFFFFFF) % span - range
    }

    /** 把整块像素按区域平均降采样到 gw×gh 的 RGB 浮点网格（几何映射与缩放无关） */
    private fun downSample(px: IntArray, w: Int, h: Int, gw: Int, gh: Int): FloatArray {
        val out = FloatArray(gw * gh * 3)
        for (gy in 0 until gh) {
            val y0 = (gy * h / gh).coerceIn(0, h - 1)
            val y1 = (((gy + 1) * h + gh - 1) / gh).coerceIn(y0 + 1, h)
            for (gx in 0 until gw) {
                val x0 = (gx * w / gw).coerceIn(0, w - 1)
                val x1 = (((gx + 1) * w + gw - 1) / gw).coerceIn(x0 + 1, w)
                var sr = 0L
                var sg = 0L
                var sb = 0L
                var n = 0
                for (y in y0 until y1) {
                    var idx = y * w + x0
                    for (x in x0 until x1) {
                        val c = px[idx]
                        idx++
                        sr += (c shr 16) and 0xFF
                        sg += (c shr 8) and 0xFF
                        sb += c and 0xFF
                        n++
                    }
                }
                if (n == 0) n = 1
                val o = (gy * gw + gx) * 3
                out[o] = sr.toFloat() / n
                out[o + 1] = sg.toFloat() / n
                out[o + 2] = sb.toFloat() / n
            }
        }
        return out
    }

    /** 把浮点网格双线性放大回整块像素，顺带乘系数、加偏移和确定性噪声 */
    private fun upSample(
        g: FloatArray, gw: Int, gh: Int, px: IntArray, w: Int, h: Int,
        scale: Float, add: Float, noiseRange: Int, originX: Int, originY: Int
    ) {
        for (y in 0 until h) {
            val fy = ((y + 0.5f) / h * gh - 0.5f).coerceIn(0f, (gh - 1).toFloat())
            val y0 = fy.toInt()
            val y1 = min(gh - 1, y0 + 1)
            val ty = fy - y0
            for (x in 0 until w) {
                val fx = ((x + 0.5f) / w * gw - 0.5f).coerceIn(0f, (gw - 1).toFloat())
                val x0 = fx.toInt()
                val x1 = min(gw - 1, x0 + 1)
                val tx = fx - x0
                val i00 = (y0 * gw + x0) * 3
                val i10 = (y0 * gw + x1) * 3
                val i01 = (y1 * gw + x0) * 3
                val i11 = (y1 * gw + x1) * 3
                val w00 = (1 - tx) * (1 - ty)
                val w10 = tx * (1 - ty)
                val w01 = (1 - tx) * ty
                val w11 = tx * ty
                val r = g[i00] * w00 + g[i10] * w10 + g[i01] * w01 + g[i11] * w11
                val gg = g[i00 + 1] * w00 + g[i10 + 1] * w10 + g[i01 + 1] * w01 + g[i11 + 1] * w11
                val b = g[i00 + 2] * w00 + g[i10 + 2] * w10 + g[i01 + 2] * w01 + g[i11 + 2] * w11
                val j = if (noiseRange > 0) noiseAt(originX + x, originY + y, noiseRange) else 0
                val rr = clampI(Math.round(r * scale + add).toInt() + j)
                val rg = clampI(Math.round(gg * scale + add).toInt() + j)
                val rb = clampI(Math.round(b * scale + add).toInt() + j)
                px[y * w + x] = (0xFF shl 24) or (rr shl 16) or (rg shl 8) or rb
            }
        }
    }

    /** 模糊（柔光）：降采样后做盒式模糊近似高斯，再放大回填，细节不可恢复 */
    fun blur(px: IntArray, w: Int, h: Int, originX: Int = 0, originY: Int = 0) {
        if (w < 3 || h < 3 || px.size < w * h) return
        val block = max(8, (h * BLOCK_RATIO).toInt())
        val sw = max(2, w / 3)
        val sh = max(2, h / 3)
        val base = downSample(px, w, h, sw, sh)
        val rad = max(1, (block * 0.06f).toInt())
        var src = base
        repeat(3) {
            val tmp = FloatArray(sw * sh * 3)
            for (y in 0 until sh) for (x in 0 until sw) {
                var sr = 0f
                var sg = 0f
                var sb = 0f
                var n = 0
                for (dx in -rad..rad) {
                    val xx = (x + dx).coerceIn(0, sw - 1)
                    val i = (y * sw + xx) * 3
                    sr += src[i]
                    sg += src[i + 1]
                    sb += src[i + 2]
                    n++
                }
                val o = (y * sw + x) * 3
                tmp[o] = sr / n
                tmp[o + 1] = sg / n
                tmp[o + 2] = sb / n
            }
            val tmp2 = FloatArray(sw * sh * 3)
            for (y in 0 until sh) for (x in 0 until sw) {
                var sr = 0f
                var sg = 0f
                var sb = 0f
                var n = 0
                for (dy in -rad..rad) {
                    val yy = (y + dy).coerceIn(0, sh - 1)
                    val i = (yy * sw + x) * 3
                    sr += tmp[i]
                    sg += tmp[i + 1]
                    sb += tmp[i + 2]
                    n++
                }
                val o = (y * sw + x) * 3
                tmp2[o] = sr / n
                tmp2[o + 1] = sg / n
                tmp2[o + 2] = sb / n
            }
            src = tmp2
        }
        upSample(src, sw, sh, px, w, h, 0.92f, 6f, 4, originX, originY)
    }

    /** 擦色（涂抹）：相邻格颜色沿水平/垂直方向拉扯混合成条纹 */
    fun smear(px: IntArray, w: Int, h: Int, originX: Int = 0, originY: Int = 0) {
        if (w < 3 || h < 3 || px.size < w * h) return
        val block = max(8, (h * BLOCK_RATIO).toInt())
        val cell = max(4, (block * 0.34f).toInt())
        val sw = max(3, Math.round(w / cell.toFloat()))
        val sh = max(2, Math.round(h / max(3f, cell * 0.6f)))
        val a = downSample(px, w, h, sw, sh)
        for (x in 1 until sw) for (y in 0 until sh) {
            val o = (y * sw + x) * 3
            val p = (y * sw + x - 1) * 3
            for (c in 0..2) a[o + c] = a[o + c] * 0.38f + a[p + c] * 0.62f
        }
        for (y in 1 until sh) for (x in 0 until sw) {
            val o = (y * sw + x) * 3
            val p = ((y - 1) * sw + x) * 3
            for (c in 0..2) a[o + c] = a[o + c] * 0.62f + a[p + c] * 0.38f
        }
        upSample(a, sw, sh, px, w, h, 0.80f, 0f, 6, originX, originY)
    }

    /** 圆点（半色调）：浅色底 + 按格平均色画的圆点阵列 */
    fun dots(px: IntArray, w: Int, h: Int) {
        if (w < 3 || h < 3 || px.size < w * h) return
        val block = max(8, (h * BLOCK_RATIO).toInt())
        val cell = max(5, Math.round(block * 0.52f))
        val cols = max(2, Math.round(w.toFloat() / cell))
        val rows = max(2, Math.round(h.toFloat() / cell))
        val g = downSample(px, w, h, cols, rows)
        var mr = 0f
        var mg = 0f
        var mb = 0f
        val n = cols * rows
        for (i in 0 until n) {
            mr += g[i * 3]
            mg += g[i * 3 + 1]
            mb += g[i * 3 + 2]
        }
        mr /= n
        mg /= n
        mb /= n
        val br = clampI(Math.round(255 * 0.70f + mr * 0.30f))
        val bg = clampI(Math.round(255 * 0.70f + mg * 0.30f))
        val bb = clampI(Math.round(255 * 0.70f + mb * 0.30f))
        val bgColor = (0xFF shl 24) or (br shl 16) or (bg shl 8) or bb
        java.util.Arrays.fill(px, 0, w * h, bgColor)
        val cw = w / cols.toFloat()
        val ch = h / rows.toFloat()
        val rad = max(1.4f, min(cw, ch) * 0.43f)
        for (ry in 0 until rows) for (cx in 0 until cols) {
            val o = (ry * cols + cx) * 3
            val cr = clampI(Math.round(g[o] * 0.72f))
            val cg = clampI(Math.round(g[o + 1] * 0.72f))
            val cb = clampI(Math.round(g[o + 2] * 0.72f))
            val ccx = (cx + 0.5f) * cw
            val ccy = (ry + 0.5f) * ch
            val x0 = max(0, (ccx - rad - 1).toInt())
            val x1 = min(w - 1, (ccx + rad + 1).toInt())
            val y0 = max(0, (ccy - rad - 1).toInt())
            val y1 = min(h - 1, (ccy + rad + 1).toInt())
            for (y in y0..y1) for (x in x0..x1) {
                val dx = x + 0.5f - ccx
                val dy = y + 0.5f - ccy
                val d = kotlin.math.sqrt(dx * dx + dy * dy)
                val cov = (rad - d + 0.5f).coerceIn(0f, 1f)
                if (cov <= 0f) continue
                val idx = y * w + x
                val old = px[idx]
                val or = (old shr 16) and 0xFF
                val og = (old shr 8) and 0xFF
                val ob = old and 0xFF
                val rr = clampI(Math.round(or + (cr - or) * cov))
                val rg = clampI(Math.round(og + (cg - og) * cov))
                val rb = clampI(Math.round(ob + (cb - ob) * cov))
                px[idx] = (0xFF shl 24) or (rr shl 16) or (rg shl 8) or rb
            }
        }
    }

    /**
     * 在一个 ARGB 像素块上原地做马赛克（纯函数，便于单元测试）。
     * originX/originY 是这块像素在整页中的位置，只用于生成确定性噪声。
     */
    fun pixelate(px: IntArray, w: Int, h: Int, originX: Int = 0, originY: Int = 0) {
        if (w < 3 || h < 3 || px.size < w * h) return

        // 块大小：按区域高度取 0.75（与桌面端同一公式）。以前用 min(w,h)/2.2，
        // 每个汉字被切成 3×3 块，块与块之间的明暗台阶正好勾出笔画走向，
        // 放大后人眼仍能顺着拼出「利」「栋」这类字——等于没打干净。
        val block = max(8, (h * BLOCK_RATIO).toInt())

        // 区域均色，用于压平
        var tr = 0L
        var tg = 0L
        var tb = 0L
        for (c in px) {
            tr += (c shr 16) and 0xFF
            tg += (c shr 8) and 0xFF
            tb += c and 0xFF
        }
        val n = px.size
        val mr = (tr / n).toInt()
        val mg = (tg / n).toInt()
        val mb = (tb / n).toInt()

        var by = 0
        while (by < h) {
            val bh = min(block, h - by)
            var bx = 0
            while (bx < w) {
                val bw = min(block, w - bx)
                var sr = 0
                var sg = 0
                var sb = 0
                var cnt = 0
                for (yy in by until by + bh) {
                    var idx = yy * w + bx
                    for (xx in bx until bx + bw) {
                        val c = px[idx]
                        sr += (c shr 16) and 0xFF
                        sg += (c shr 8) and 0xFF
                        sb += c and 0xFF
                        cnt++
                        idx++
                    }
                }
                if (cnt == 0) cnt = 1
                var ar = sr / cnt
                var ag = sg / cnt
                var ab = sb / cnt
                // 向区域均色压平，抹掉块内残留的笔画灰度分布
                ar = (ar * (1 - FLATTEN) + mr * FLATTEN).toInt()
                ag = (ag * (1 - FLATTEN) + mg * FLATTEN).toInt()
                ab = (ab * (1 - FLATTEN) + mb * FLATTEN).toInt()
                // 整体压暗
                ar = (ar * DARKEN).toInt()
                ag = (ag * DARKEN).toInt()
                ab = (ab * DARKEN).toInt()
                // 确定性扰动：同一位置每次结果一致，但像素与原文无对应关系
                var seed = (originX + bx) * 73856093 xor (originY + by) * 19349663
                seed = seed xor (seed ushr 13)
                val jr = ((seed and 0x1F) - 16) / 2
                val jg = (((seed ushr 5) and 0x1F) - 16) / 2
                val jb = (((seed ushr 10) and 0x1F) - 16) / 2
                ar = (ar + jr).coerceIn(0, 255)
                ag = (ag + jg).coerceIn(0, 255)
                ab = (ab + jb).coerceIn(0, 255)
                val argb = (0xFF shl 24) or (ar shl 16) or (ag shl 8) or ab

                for (yy in by until by + bh) {
                    var idx = yy * w + bx
                    for (xx in bx until bx + bw) {
                        px[idx] = argb
                        idx++
                    }
                }
                bx += block
            }
            by += block
        }
    }
}
