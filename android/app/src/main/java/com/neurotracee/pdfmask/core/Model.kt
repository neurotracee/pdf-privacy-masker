package com.neurotracee.pdfmask.core

import kotlin.math.max
import kotlin.math.min

/** 页面坐标系（PDF 点，1/72 英寸），原点在页面左上角 */
data class Rect(val x0: Float, val y0: Float, val x1: Float, val y1: Float) {
    val width: Float get() = x1 - x0
    val height: Float get() = y1 - y0
    val area: Float get() = width * height

    fun union(o: Rect) = Rect(min(x0, o.x0), min(y0, o.y0), max(x1, o.x1), max(y1, o.y1))

    fun intersect(o: Rect): Rect? {
        val ax0 = max(x0, o.x0)
        val ay0 = max(y0, o.y0)
        val ax1 = min(x1, o.x1)
        val ay1 = min(y1, o.y1)
        return if (ax1 <= ax0 || ay1 <= ay0) null else Rect(ax0, ay0, ax1, ay1)
    }

    /** 四周留出余量，保证马赛克盖满字形 */
    fun inflate(dx: Float, dy: Float) = Rect(x0 - dx, y0 - dy, x1 + dx, y1 + dy)
}

/** 一个字符及其外框；rect 为 null 表示"虚拟空格"（版面空隙，不占实际字形） */
data class CharBox(val ch: Char, val rect: Rect?)

/** 一个视觉行；ocr=true 表示来自扫描件 OCR（字框可能偏窄/重叠，走 OCR 边界补偿） */
data class Line(val text: String, val chars: List<CharBox?>, val ocr: Boolean = false)

/** 一页的文字内容 */
data class PageText(val index: Int, val width: Float, val height: Float, val lines: List<Line>)

/** 识别类型 */
object Kind {
    const val IDCARD = "idcard"
    const val BANKCARD = "bankcard"
    const val PHONE = "phone"
    const val TEL = "tel"
    const val EMAIL = "email"
    const val ADDRESS = "address"

    /** 邮编：只在「邮编/邮政编码」标签后识别，单独 6 位数字不乱打 */
    const val POSTCODE = "postcode"

    /** 车牌号：执行裁定、事故认定、快递单上常见，可定位到个人 */
    const val PLATE = "plate"
    const val COMPANY = "company"
    const val NAME = "name"
    const val BIRTH = "birth"
    const val GENDER = "gender"
    const val AGE = "age"

    /** 门诊号 / 就诊号 / 挂号号：医院单据上唯一标识一次就诊，配合姓名可定位到人 */
    const val OUTPATIENT = "outpatient"

    /** 住院号 / 病案号 / 病历号：与门诊号同类，但单独一类，清单里不会说错 */
    const val INPATIENT = "inpatient"

    /** 床号：住院单、护理记录、检验申请单上都带着 */
    const val BED = "bed"

    /** 手动框选，text 为空，只在 rect 上打码 */
    const val MANUAL = "manual"

    /** 注释区域：内容涉敏、整块盖掉（打码阶段生成，不出现在识别列表里） */
    const val ANNOT = "annot"

    val ORDER = listOf(IDCARD, BANKCARD, PHONE, TEL, EMAIL, ADDRESS, POSTCODE, PLATE, COMPANY, NAME, BIRTH, GENDER, AGE,
        OUTPATIENT, INPATIENT, BED, MANUAL, ANNOT)

    fun labelEn(k: String): String = when (k) {
        IDCARD -> "ID number"
        BANKCARD -> "Bank card"
        PHONE -> "Mobile"
        TEL -> "Landline"
        EMAIL -> "Email"
        ADDRESS -> "Address"
        POSTCODE -> "Postcode"
        PLATE -> "Plate"
        COMPANY -> "Company"
        NAME -> "Name"
        BIRTH -> "Birth date"
        GENDER -> "Gender"
        AGE -> "Age"
        OUTPATIENT -> "Outpatient No."
        INPATIENT -> "Admission No."
        BED -> "Bed No."
        MANUAL -> "Manual"
        ANNOT -> "Comment"
        else -> k
    }

    fun label(k: String): String = when (k) {
        IDCARD -> "身份证号"
        BANKCARD -> "银行卡号"
        PHONE -> "手机号"
        TEL -> "座机号"
        EMAIL -> "邮箱"
        ADDRESS -> "地址"
        POSTCODE -> "邮编"
        PLATE -> "车牌号"
        COMPANY -> "企业名称"
        NAME -> "姓名"
        BIRTH -> "出生日期"
        GENDER -> "性别"
        AGE -> "年龄"
        OUTPATIENT -> "门诊号"
        INPATIENT -> "住院号"
        BED -> "床号"
        MANUAL -> "手动框选"
        ANNOT -> "注释"
        else -> k
    }
}

/** 一条命中 */
data class Finding(
    val page: Int,
    val type: String,
    val text: String,
    val rect: Rect,
    val note: String = "",
    /** 证据不足、默认不打码，只列出来让用户勾选 */
    var suspect: Boolean = false,
    var id: Int = -1,
    /**
     * 编辑序号：0 = 自动识别（永远最先），手动框选/橡皮擦按操作先后递增。
     * 橡皮擦只擦「比它早画下」的打码块，所以擦完还能在同一块里重新框选。
     */
    val seq: Int = 0,
    /**
     * 姓名专用：「连姓氏一起遮」的备用矩形。
     *
     * 识别期一次算好，界面上勾「姓氏也打码」时只换框，不重新识别、不重新 OCR。
     * 其它类型为 null。
     */
    var rectFull: Rect? = null,
    /** 当前 rect 是否已切换到「连姓氏一起遮」的形态（切页/切范围时避免重复对调） */
    var shownFull: Boolean = false
)

/**
 * 一次橡皮擦操作：矩形 + 操作序号。
 *
 * 早先只存矩形，打码时无条件从所有命中里减掉——用户先擦一大片、再在
 * 里面手动画框时，新框立刻被同一块擦除区减掉，看起来像「框不进去」。
 * 带上序号后，只有「擦除之前的打码块」会被减掉，后画的框覆盖擦除。
 */
data class EraserMark(val rect: Rect, val seq: Int = 1)

/** 打码后的统计 */
data class MaskSummary(
    val pages: Int,
    val count: Int,
    val stats: Map<String, Int>,
    val hitPages: Int
)


/**
 * 一条「不打码关键词」：命中文字里包含该词就不打码。
 *
 * page = 0 表示本文档全部页；>0 表示只对那一页生效（界面上的「仅当页」）。
 */
data class WhiteEntry(
    val k: String,
    val page: Int = 0
)

/** 白名单比对用的归一化：去空白标点、全角转半角、忽略大小写 */
fun whiteNorm(text: String): String {
    val dropped = Regex("[\\s\\u3000:：,，.。;；、·\\-—_()（）\\[\\]【】<>《》]+")
    val sb = StringBuilder(text.length)
    for (c in text) {
        sb.append(if (c.code in 0xFF01..0xFF5E) (c.code - 0xFEE0).toChar() else c)
    }
    return dropped.replace(sb.toString(), "").lowercase()
}

/**
 * 统一替换账本：同一原文永远同一个替换值。
 *
 * 与桌面端 pdfmask.py 的 ReplaceBook 同构（规则改动必须两边同改，
 * 由 dev/check_rule_parity_text.py 与 RuleParityTest 把关）。
 *
 * 为什么要跨文档共享一个实例：需求要求批量导入多份 PDF 时上下文一致。
 * 每份文档各建一个账本，第 2 份里先出现的名字会重新从「甲某」编号，
 * 两份对照起来同一人就成了两个不同假名。
 */
class ReplaceBook(
    custom: Map<String, String> = emptyMap(),
    mode: String = MODE_OFF
) {
    companion object {
        const val MODE_OFF = "off"
        const val MODE_NEUTRAL = "neutral"
        const val MODE_PLACEHOLDER = "placeholder"
        val MODES = listOf(MODE_OFF, MODE_NEUTRAL, MODE_PLACEHOLDER)
        val ORG_TYPES = setOf(Kind.COMPANY, "org", "unit")
        private const val STEMS = "甲乙丙丁戊己庚辛壬癸"

        /** 进程级单例：所有文档、所有批量任务共用 */
        val shared: ReplaceBook by lazy { ReplaceBook() }
    }

    var mode: String = if (mode in MODES) mode else MODE_OFF
        private set

    private val customMap = LinkedHashMap<String, String>().apply { putAll(custom) }

    /**
     * 每个替换模式各自缓存一份已分配值。
     *
     * 以前共用一个 book：先按中性分到「甲某」，再切占位符还继续返回旧值，
     * 切回中性时又可能被重算成别的编号。分模式缓存后同模式编号稳定、
     * 切模式立即按新模式呈现，与桌面端 ReplaceBook._books 同构。
     */
    private val books = mapOf(
        MODE_NEUTRAL to LinkedHashMap<String, String>(),
        MODE_PLACEHOLDER to LinkedHashMap<String, String>()
    )

    /** {类型: 已用编号数} */
    private val perType = HashMap<String, Int>()

    fun setMode(m: String) { if (m in MODES) mode = m }

    /** 就地更新自定义映射：不改各模式预设缓存，删掉自定义后仍回到原编号 */
    fun setCustom(map: Map<String, String>) {
        customMap.clear()
        map.forEach { (k, v) -> if (k.isNotBlank() && v.isNotBlank()) customMap[k] = v }
    }

    fun reset() {
        books.values.forEach { it.clear() }
        perType.clear()
    }

    /** 取替换值；null 表示「继续打码」。modeOverride 用于显式指定模式（默认用 self.mode） */
    fun get(raw: String, type: String, modeOverride: String? = null): String? {
        val m = if (modeOverride != null && modeOverride in MODES) modeOverride else mode
        if (raw.isBlank() || m == MODE_OFF) return null
        // 自定义映射永远优先于预设，并且要在缓存之前判断：
        // 同一个词先按预设分过号，后来加自定义映射也必须立刻生效。
        customMap[raw]?.let { return it }
        val cache = books[m] ?: return null
        cache[raw]?.let { return it }
        val v = when {
            m == MODE_PLACEHOLDER && type == Kind.NAME -> assign("pname", "人")
            m == MODE_PLACEHOLDER && type in ORG_TYPES -> assign("porg", "企")
            m == MODE_PLACEHOLDER -> null
            type == Kind.NAME -> assign(type, "某")
            type in ORG_TYPES -> assignOrg(raw)
            else -> null
        }
        if (v != null) cache[raw] = v
        return v
    }

    private fun assignOrg(raw: String): String {
        val n = perType["org"] ?: 0
        perType["org"] = n + 1
        val letter = ('A' + (n % 26)) + if (n >= 26) (n / 26 + 1).toString() else ""
        val suf = when {
            "集团" in raw -> "集团"
            "分公司" in raw -> "分公司"
            "事务所" in raw -> "事务所"
            else -> "公司"
        }
        return letter + suf
    }

    private fun assign(key: String, tail: String): String {
        val n = perType[key] ?: 0
        perType[key] = n + 1
        if (tail == "人") {
            // 〔人01〕〔人02〕…两位补零，超过 99 自然溢出为三位
            return "〔人" + (n + 1).toString().padStart(2, '0') + "〕"
        }
        if (tail == "企") {
            return "〔企" + (n + 1).toString().padStart(2, '0') + "〕"
        }
        val stem = STEMS[n % STEMS.length].toString()
        val rnd = n / STEMS.length
        return if (rnd == 0) "$stem$tail" else "$stem$tail${rnd + 1}"
    }

    fun snapshot(): Map<String, String> = LinkedHashMap(books[mode] ?: emptyMap())
}
