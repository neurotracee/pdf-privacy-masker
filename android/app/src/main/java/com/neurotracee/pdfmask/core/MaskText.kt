package com.neurotracee.pdfmask.core

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Typeface
import kotlin.math.max
import kotlin.math.min

/**
 * 在已渲染的页面位图上写「统一替换值 / 占位符」。
 *
 * 为什么安卓端是「画在位图上」而不是像桌面端那样写 PDF 文字层：
 * 安卓的 `PdfMasker.mask()` 走的是整页位图 → JPEG → 图片页路线，
 * 输出本来就没有文字层（这是既有的脱敏设计，不是缺陷）。
 * 因此这里只需要在像素上把内容画对，验收标准是「看得到、位置在框内」，
 * 不追求「可抽取」——那一条只对桌面端的矢量导出成立。
 */
object MaskText {

    /** 一次绘制的任务：在 finding 的框里写下 text */
    class Item(val finding: Finding, val text: String)

    /**
     * @param sx 位图宽 / 页面宽（横坐标缩放）
     * @param sy 位图高 / 页面高（纵坐标缩放）
     */
    fun draw(bmp: Bitmap, items: List<Item>, sx: Float, sy: Float) {
        if (items.isEmpty()) return
        val canvas = Canvas(bmp)
        val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = Color.BLACK
            typeface = Typeface.create(Typeface.DEFAULT, Typeface.NORMAL)
        }
        val white = Paint().apply { color = Color.WHITE }

        for (it in items) {
            val r = it.finding.rect
            val x0 = max(0f, r.x0 * sx)
            val y0 = max(0f, r.y0 * sy)
            val x1 = min(bmp.width.toFloat(), r.x1 * sx)
            val y1 = min(bmp.height.toFloat(), r.y1 * sy)
            if (x1 - x0 < 2f || y1 - y0 < 2f) continue

            // 先盖白底：原文像素还在，不盖住就成了「原文 + 旁边多一行假名」
            canvas.drawRect(x0 - 1f, y0 - 1f, x1 + 1f, y1 + 1f, white)

            // 字号按框高取，超宽就缩，保证一行放得下
            var size = max(6f, min(11f * sy, (y1 - y0) * 0.78f))
            paint.textSize = size
            var w = paint.measureText(it.text)
            val boxW = (x1 - x0) * 0.96f
            var guard = 0
            while (w > boxW && size > 6f && guard < 8) {
                size *= 0.88f
                paint.textSize = size
                w = paint.measureText(it.text)
                guard++
            }
            // 垂直居中：基线 = 中心 + 字高的一半（近似 ascent 修正）
            val fm = paint.fontMetrics
            val baseline = (y0 + y1) / 2f - (fm.ascent + fm.descent) / 2f
            canvas.drawText(it.text, x0 + max(0f, ((x1 - x0) - w) / 2f), baseline, paint)
        }
    }
}
