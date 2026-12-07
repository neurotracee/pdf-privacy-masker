package com.neurotracee.pdfmask.core

import com.neurotracee.pdfmask.AppPrefs

/**
 * 按页导出的规则：选页清洗、文件名、文件数量。
 *
 * 这里全部是纯函数，不碰文件系统，便于单元测试——导出的正确性主要就是
 * 「页序对不对、名字会不会重、越界页有没有被丢掉」这几件事。
 */
object PageExport {

    /** 合并成一个 PDF（按选页顺序） */
    const val MODE_MERGED = 0

    /** 每页一个独立 PDF */
    const val MODE_PAGE_PDFS = 1

    /** 每页一张图片 */
    const val MODE_PAGE_IMAGES = 2

    /** 图片格式：PNG 无损（默认）/ JPEG 体积小 */
    const val FMT_PNG = 0
    const val FMT_JPG = 1

    fun isImage(mode: Int): Boolean = mode == MODE_PAGE_IMAGES

    fun imageExt(format: Int): String = if (format == FMT_JPG) "jpg" else "png"

    fun imageMime(format: Int): String = if (format == FMT_JPG) "image/jpeg" else "image/png"

    /**
     * 选页清洗：**去重、保序、剔除越界**。
     *
     * 顺序就是用户点选顺序——用户先点 3 再点 1，导出来就是 3、1。
     * 重复点同一页不报错，只保留第一次的位置；越界页码（比如恢复草稿后
     * 文档变短了）直接丢掉，绝不把 -1 之类的值传进渲染器。
     */
    fun sanitize(pages: List<Int>, total: Int): List<Int> {
        if (total <= 0) return emptyList()
        val seen = LinkedHashSet<Int>(pages.size)
        for (p in pages) if (p in 0 until total) seen.add(p)
        return seen.toList()
    }

    /** 被丢掉的页码个数（越界 + 重复），用来在界面上给一句提示 */
    fun droppedCount(pages: List<Int>, total: Int): Int =
        pages.size - sanitize(pages, total).size

    /** 会生成几个文件 */
    fun fileCount(pages: List<Int>, mode: Int): Int =
        if (mode == MODE_MERGED) 1 else pages.size

    /** 去掉扩展名，并清掉文件名里不能出现的字符 */
    fun baseName(docName: String): String {
        val raw = docName.substringBeforeLast('.', docName)
        val cleaned = raw.map { c ->
            if (c in "\\/:*?\"<>|" || c.code < 0x20) '_' else c
        }.joinToString("").trim().trim('.')
        val safe = cleaned.ifBlank { "PDF" }
        // SAF / 各家文件管理器的名字长度限制不一致，中文按 3 字节算很容易越界
        return if (safe.length > 48) safe.take(48) else safe
    }

    /** 合并导出（或单页导出）时的文件名 */
    fun mergedName(docName: String, pages: List<Int>, mode: Int, format: Int = FMT_PNG): String {
        val base = baseName(docName)
        val ext = if (isImage(mode)) imageExt(format) else "pdf"
        if (!isImage(mode) && pages.size == 1) {
            return if (AppPrefs.isEn) "${base}_page_${pages[0] + 1}.$ext"
            else "${base}_第${pages[0] + 1}页.$ext"
        }
        if (isImage(mode)) {
            return if (AppPrefs.isEn) "${base}_page_${pages[0] + 1}.$ext"
            else "${base}_第${pages[0] + 1}页.$ext"
        }
        val tag = if (pages.size in 1..6) pageTag(pages, if (AppPrefs.isEn) "," else "、")
        else if (AppPrefs.isEn) "${pages.size}pages"
        else "已选${pages.size}页"
        return if (AppPrefs.isEn) "${base}_p$tag.$ext" else "${base}_第${tag}页.$ext"
    }

    /** 逐页导出时，第 [page]（0 基）那一份的文件名 */
    fun pageName(docName: String, page: Int, mode: Int, format: Int = FMT_PNG): String {
        val base = baseName(docName)
        val ext = if (isImage(mode)) imageExt(format) else "pdf"
        return if (AppPrefs.isEn) "${base}_page_${page + 1}.$ext"
        else "${base}_第${page + 1}页.$ext"
    }

    /**
     * 页码串：连续页用「-」合区间，断开的地方用顿号（英文用逗号）。
     *
     * 只导出第 1 页和第 4 页时不能写「第1-4页」——那读起来像 1 到 4 页全都导出了，
     * 用户拿到文件会以为少了三页。这里的「连续」按**点选顺序的相邻两项**判断：
     * 点 2、3、1 会写成「2-3、1」，与实际输出顺序一致。
     */
    fun pageTag(pages: List<Int>, sep: String = "、"): String {
        if (pages.isEmpty()) return ""
        val segs = ArrayList<IntArray>()
        var start = pages[0]
        var prev = pages[0]
        for (k in 1 until pages.size) {
            val p = pages[k]
            if (p == prev + 1) {
                prev = p
                continue
            }
            segs.add(intArrayOf(start, prev))
            start = p
            prev = p
        }
        segs.add(intArrayOf(start, prev))
        return segs.joinToString(sep) {
            if (it[0] == it[1]) "${it[0] + 1}" else "${it[0] + 1}-${it[1] + 1}"
        }
    }
}
