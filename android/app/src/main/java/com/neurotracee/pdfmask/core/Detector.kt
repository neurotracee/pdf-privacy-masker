package com.neurotracee.pdfmask.core

import kotlin.math.min

/**
 * 识别引擎：从桌面版 pdfmask.py 逐条移植，规则保持一致。
 *
 * 输入是已经还原成「视觉行」的文字（每行带每个字符的外框），
 * 输出是带页面坐标的命中列表。不依赖 Android，可以直接跑 JVM 单元测试。
 */
object Detector {

    private const val HAN_START = '\u4e00'
    private const val HAN_END = '\u9fa5'
    private const val PUNCT = " :：,，、;；。.|·-—_"
    private const val DATE_BODY = """[0-9]{4}\s*[年\-/\.]\s*[0-9]{1,2}\s*[月\-/\.]\s*[0-9]{1,2}\s*日?"""

    private val RE_DIGIT_RUN = Regex("""[0-9]{11,}""")
    private val RE_BIRTH_ACROSS = Regex("""($DATE_BODY)\s*出?$""")

    /** 长数字串里切出来的手机号（循环里反复用，提前编译） */
    private val RE_PHONE_STRICT = Regex("""1[3-9][0-9]{9}""")

    /** 座机字段值的样子：数字、连字符、空格、括号 */
    private val RE_TEL_VALUE = Regex("""[0-9\-\s\(\)]{7,20}""")

    private val ADDR_TRIM_PREFIX = listOf(
        "户口地址", "户籍地址", "家庭住址", "通讯地址", "联系地址", "邮寄地址", "办公地址", "单位地址",
        "现住址", "住址", "现居住于", "现居住在", "现居于", "现居住", "居住于", "居住地", "住所在",
        "家住", "住在", "居所", "位于", "地址为", "为", "在"
    )

    private val NAME_TAIL_SIMPLE = "省市区县镇乡村街道路号楼层室栋幢园湖山河桥站厂店铺堂馆院校系部处科室"
    private val HONOR_SUFFIX = Regex("(?:先生|女士|同学|老师|同志|经理|总监|主任|科长|处长|律师)$")

    fun isHan(c: Char) = c in HAN_START..HAN_END

    /** 身份证上的出生年份上限 = 今年（跟系统时钟走，跨年不会漏打） */
    fun maxYear(): Int = java.util.Calendar.getInstance().get(java.util.Calendar.YEAR)

    // ---------------------------------------------------------------- 校验

    fun id18Ok(s: String): Boolean {
        if (s.length != 18) return false
        val w = intArrayOf(7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
        val m = "10X98765432"
        var tot = 0
        for (i in 0 until 17) {
            val d = s[i] - '0'
            if (d < 0 || d > 9) return false
            tot += d * w[i]
        }
        return m[tot % 11] == s[17].uppercaseChar()
    }

    fun idPlausible(s: String): Boolean {
        if (s.length != 18) return false
        for (i in 0 until 17) if (s[i] !in '0'..'9') return false
        val prov = s.substring(0, 2)
        if (prov !in PROVINCES) return false
        val y = s.substring(6, 10).toIntOrNull() ?: return false
        val mo = s.substring(10, 12).toIntOrNull() ?: return false
        val d = s.substring(12, 14).toIntOrNull() ?: return false
        return y in 1900..maxYear() && mo in 1..12 && d in 1..31
    }

    /** 18 位前 17 位全数字、出生年月日合理（不限省份码白名单与末位校验位），与桌面端 _id_date_like 一致 */
    fun idDateLike(s: String): Boolean {
        if (s.length != 18) return false
        for (i in 0 until 17) if (s[i] !in '0'..'9') return false
        val y = s.substring(6, 10).toIntOrNull() ?: return false
        val mo = s.substring(10, 12).toIntOrNull() ?: return false
        val d = s.substring(12, 14).toIntOrNull() ?: return false
        return y in 1900..maxYear() && mo in 1..12 && d in 1..31
    }

    fun luhnOk(s: String): Boolean {
        if (s.isEmpty()) return false
        var tot = 0
        var alt = false
        for (i in s.indices.reversed()) {
            var d = s[i] - '0'
            if (d < 0 || d > 9) return false
            if (alt) {
                d *= 2
                if (d > 9) d -= 9
            }
            tot += d
            alt = !alt
        }
        return tot % 10 == 0
    }

    fun id15Ok(s: String): Boolean {
        if (s.length != 15) return false
        for (c in s) if (c !in '0'..'9') return false
        if (s.substring(0, 2) !in PROVINCES) return false
        val mo = s.substring(8, 10).toInt()
        val d = s.substring(10, 12).toInt()
        return mo in 1..12 && d in 1..31
    }

    private val PROVINCES = setOf(
        "11", "12", "13", "14", "15", "21", "22", "23", "31", "32", "33",
        "34", "35", "36", "37", "41", "42", "43", "44", "45", "46",
        "50", "51", "52", "53", "54", "61", "62", "63", "64", "65",
        "71", "81", "82", "91"
    )

    /**
     * 统一姓名判定，与 Windows 端 pdfmask._name_ok 同构。
     *
     * ctx = "strong"：前面是明确字段名/角色词且带冒号、逗号分隔。
     *                  只在这一档放宽「首字必须是标准姓氏」（OCR 会把王认成主）。
     * ctx = "weak"  ：叙述、枚举、无分隔符的标签。仍要求名用字证据。
     */
    fun nameKeep(cand: String): Int {
        // 占位姓名「某某」「某某某」：没有真实姓氏可留，整段打码
        if (cand.length >= 2 && (cand.substring(1).contains('某') || cand.all { it == '某' })) return 0
        if (cand.length >= 3 && cand.substring(0, 2) in T.COMPOUND_SURNAME) return 2
        if ('·' in cand) return 0
        return 1
    }

    fun nameOk(word0: String, ctx: String = "weak", allowOcr: Boolean = true): Boolean {
        val w = word0.trim(' ', '·', '\t')
        if (w.isEmpty()) return false
        if ('·' in w) {
            val parts = w.split('·')
            if (parts.size < 2 || parts.any { it.isEmpty() }) return false
            if (parts.any { p -> p.any { !isHan(it) } }) return false
            if (parts[0] in T.COMPOUND_SURNAME) {
                return parts[1].length in 1..2 && parts[1].all { it in T.GIVEN_CHARS }
            }
            // 「纸质合同一份·申报价值」这类用间隔号连起来的公文短语不是姓名：
            // 任一段里出现普通词表里的两字词就否决（与 Windows 端 _name_ok 同构）
            for (p in parts) {
                for (k in 0 until p.length - 1) {
                    val bg = p.substring(k, k + 2)
                    if (bg in T.COMMON_WORD_STOP || bg in T.NAME_STOP) return false
                }
            }
            return parts[0].length >= 2 && parts.drop(1).all { it.length >= 2 } &&
                parts.sumOf { it.length } + parts.size - 1 <= 16
        }
        if (w.length < 2 || w.length > 4) return false
        if (w.any { it in '0'..'9' }) return false
        if (w.any { !isHan(it) && it != '·' }) return false
        if (w in T.NAME_STOP || w in T.COMMON_WORD_STOP) return false
        // 「于 / 按 + 时间/普通词」（于每月、于当月、按月…）不是人名
        if (w[0] in "于按" && w.substring(1) in T.NAME_FALSE) return false
        if (w.last() in T.NAME_TAIL_HARD) return false
        if (w.last() in T.NAME_TAIL_BAD) {
            // 强上下文的三字姓名（姓 + 名用字 + 「河」），如「陆星河」
            if (!(ctx == "strong" && w.length == 3 && w[0] in T.SURNAME_1 &&
                    w[1] in T.GIVEN_CHARS && w.last() == '河')) return false
        }
        if (w.length >= 3 && w.last() in T.NAME_TAIL_ROLE) return false
        // 占位姓名：「某」不是名用字，但整串「某」本身就是姓名占位写法
        if (w.all { it == '某' }) return w.length >= 3 || ctx == "strong"
        // 占位姓名：姓氏 + 某（赵某 / 张某某）
        if (w.substring(1).contains('某')) return w[0] in T.SURNAME_1 || ctx == "strong"
        val keep = nameKeep(w)
        if (keep == 1) {
            if (w[0] in T.SURNAME_1) {
                // 「张某某」「李某某」「王某某」：姓氏 + 1~2 个「某」占位名
                if (w.length >= 3 && w.substring(1).all { it == '某' }) return true
            } else {
                if (ctx == "strong" && w[0] in T.SURNAME_OCR_FIX) {
                    // 只救 2~3 字短名，且后面必须是名用字；四字串一律不救
                    return w.length <= 3 && w.substring(1).any { it in T.GIVEN_CHARS }
                }
                // OCR 把姓氏认成普通字/吞掉：强上下文里后面全是名用字仍按姓名处理；
                // 仅扫描件行放行，且首字不能是高频虚词/动词（「代理人到庭」的「到」）
                if (!(ctx == "strong" && allowOcr && w.length in 2..3 &&
                        w[0] !in T.NAME_WEAK_TAIL &&
                        w.substring(1).all { it in T.GIVEN_CHARS })) {
                    return false
                }
            }
        }
        // 强上下文里的两字值几乎只能是姓名（常用两字词已被 L1 拦掉）
        if (w.length == 2 && ctx == "strong") return true
        val given = w.substring(keep)
        return given.isNotEmpty() &&
            (given.any { it in T.GIVEN_CHARS } ||
                given.all { it == '某' } ||
                (w.length == 2 && given[0] in T.NAME_SINGLE_OK))
    }

    fun looksName(word0: String): Boolean = nameOk(word0, "weak")

    // ---- 叙述/扩散路径的上下文护栏（与 Windows 端 _name_context_ok 同构） ----
    // 两侧都是破折号/箭头/斜杠 = 路线、并列项；紧跟省市区县或机构尾词 = 地名/机构；
    // 候选前缀或左邻拼出高频普通词 = 跨词边界的巧合（凌晨才/同程显）。
    private val nameListSep: Set<Char> = "—–-－→←↔~～/／|｜".toSet()
    private val nameAdminTail: Set<Char> = "省市区县镇乡村州旗盟".toSet()
    private val nameOrgTail: List<String> = listOf(
        "公司", "集团", "旅行", "旅游", "航空", "机场", "车站", "酒店", "宾馆",
        "大学", "学院", "医院", "银行", "科技", "商贸", "超市", "商行", "经营部"
    )

    private fun nameContextOk(
        text: String, p: Int, q: Int, cand: String,
        prevTail: String = "", nextHead: String = "", ctx: String = "weak"
    ): Boolean {
        if (cand.isEmpty()) return false
        if (ctx == "weak" && cand.last() in T.NAME_WEAK_TAIL) return false
        val n = text.length
        val prev = if (p > 0) text[p - 1] else null
        val next = if (q < n) text[q] else null
        if (prev != null && next != null && prev in nameListSep && next in nameListSep) return false
        if (next != null && next in nameAdminTail) return false
        for (suf in nameOrgTail) {
            if (text.startsWith(suf, q)) return false
        }
        if (p == 0 && prevTail.isNotEmpty()) {
            for (k in 1..2) {
                if (cand.length >= k) {
                    val cross = prevTail + cand.substring(0, k)
                    if (cross in T.COMMON_WORD_STOP || cross in T.NAME_STOP) return false
                }
            }
        }
        if (q >= n && nextHead.isNotEmpty()) {
            val cross = cand.last() + nextHead
            if (cross in T.COMMON_WORD_STOP || cross in T.NAME_STOP ||
                cross.last() in T.NAME_TAIL_HARD) return false
        }
        for (k in 2..cand.length) {
            val w = cand.substring(0, k)
            if (w in T.COMMON_WORD_STOP || w in T.NAME_STOP) return false
        }
        for (k in 1..2) {
            if (p - k >= 0) {
                val left = text.substring(p - k, p) + cand.substring(0, 1)
                if (left in T.COMMON_WORD_STOP || left in T.NAME_STOP) return false
                if (k == 2 && cand.length >= 2 &&
                    text.substring(p - 2, p) + cand.substring(0, 2) in T.COMMON_WORD_STOP
                ) return false
            }
        }
        return true
    }

    // ---------------------------------------------------------------- 主入口

    fun detect(
        pages: List<PageText>,
        onProgress: (Int, Int) -> Unit = { _, _ -> },
        job: JobControl? = null
    ): List<Finding> {
        val findings = mutableListOf<Finding>()
        for ((i, p) in pages.withIndex()) {
            job?.checkpoint()
            onProgress(i + 1, pages.size)
            var skipNext = 0
            for ((li, line) in p.lines.withIndex()) {
                val prevTail = if (li > 0) p.lines[li - 1].text.trimEnd().takeLast(1) else ""
                val nextHead = if (li + 1 < p.lines.size) p.lines[li + 1].text.trimStart().take(1) else ""
                val curSkip = skipNext
                skipNext = 0
                val before = findings.size
                findings.addAll(scanLine(line, p.index, curSkip, prevTail, nextHead))
                if (li + 1 < p.lines.size) {
                    val joined = nameAcrossLines(line, p.lines[li + 1], p.index)
                    if (joined != null) {
                        val sup = joined.third
                        if (sup != null) {
                            // 复姓折行合并后，本行按标签认出的残缺「欧阳」要撤掉，避免重复/半截
                            for (k in findings.size - 1 downTo before) {
                                if (findings[k].type == Kind.NAME && findings[k].text == sup) {
                                    findings.removeAt(k)
                                }
                            }
                        }
                        findings.add(joined.first)
                        skipNext = joined.second
                    }
                    // 英文姓名折行：Mr. John / Smith（两行都标完整姓名）
                    val enJoin = enNameAcrossLines(line, p.lines[li + 1], p.index)
                    if (enJoin != null) {
                        val firstPart = enJoin.second
                        for (k in findings.size - 1 downTo before) {
                            if (findings[k].type == Kind.NAME && findings[k].text == firstPart) {
                                findings.removeAt(k)
                            }
                        }
                        findings.addAll(enJoin.first)
                    }
                }
            }
            findings.addAll(scanBirthAcrossLines(p))
            findings.addAll(scanGenderByHeader(p))
            findings.addAll(scanNumberAcrossLines(p))
        }
        var res = dedupe(findings)
        res = dedupe(spreadConfirmedNames(pages, res))
        val sus = scanNamesSuspect(pages, res)
        if (sus.isNotEmpty()) res = dedupe(res + sus)
        res.forEachIndexed { i, f -> f.id = i }
        return res
    }

    // ---------------------------------------------------------------- 单行

    /**
     * 随便一段文字里有没有敏感内容。
     *
     * 注释正文、批注标题不在页面正文流里，走不了 scanLine（没有字形坐标）。
     * 命中时打码会把该注释的整块区域盖掉——FreeText 这类注释会被
     * PdfRenderer 直接渲染进位图，只有整块马赛克才盖得住。
     */
    fun looksSensitive(text0: String): Boolean {
        val text = text0.trim()
        if (text.isEmpty()) return false
        if (T.RE_MOBILE.containsMatchIn(text)) return true
        if (T.RE_MOBILE_SEP.containsMatchIn(text)) return true
        if (T.RE_EMAIL.containsMatchIn(text)) return true
        if (T.RE_TEL.containsMatchIn(text)) return true
        if (T.RE_TEL_LABEL.containsMatchIn(text)) return true
        if (T.RE_ID_LABEL_FB.containsMatchIn(text)) return true
        if (T.RE_BANK_LABEL_FB.containsMatchIn(text)) return true
        if (T.RE_ADDR_FREE.containsMatchIn(text)) return true
        if (T.RE_ADDR_LABEL.containsMatchIn(text)) return true
        for (m in T.RE_ID18.findAll(text)) if (id18Ok(m.value)) return true
        for (m in T.RE_ID15.findAll(text)) if (id15Ok(m.value)) return true
        for (m in T.RE_BANK.findAll(text)) {
            if (luhnOk(m.value)) return true
        }
        for (m in T.RE_BANK_GROUPED.findAll(text)) {
            val d = m.value.filter { it.isDigit() }
            val binOk = Regex("""[3-6][0-9]{3}(?:[ \-][0-9]{4}){3}""").matches(m.value)
            if (d.length in 15..19 && (luhnOk(d) || binOk)) return true
        }
        if (scanNamesProse(text).isNotEmpty()) return true
        return false
    }

    private fun spanRect(chars: List<CharBox?>, start: Int, end: Int): Rect? {
        var r: Rect? = null
        val e = min(end, chars.size)
        for (i in start until e) {
            if (i < 0) continue
            val c = chars[i]?.rect ?: continue
            r = if (r == null) c else r.union(c)
        }
        return r
    }

    /**
     * 取 [start,end) 内**连续相邻**字符的包围盒，返回 (矩形, 实际覆盖字数)。
     *
     * OCR 偶尔把装订边残字挂到行尾，直接 union 会把整行圈进去，
     * 还会让后续去重把同一行的出生日期/性别当成重复项吃掉。
     * 与桌面端 pdfmask._span_rect_contig 同构。
     */
    private fun spanRectContig(chars: List<CharBox?>, start: Int, end: Int): Pair<Rect, Int>? {
        var r: Rect? = null
        var prev: Rect? = null
        var used = 0
        val e = min(end, chars.size)
        for (i in start until e) {
            if (i < 0) continue
            val c = chars[i]?.rect
            if (c == null) {
                used = i - start + 1
                continue
            }
            if (prev != null) {
                val h = maxOf(prev!!.height, c.height, 1f)
                val gap = maxOf(c.x0, prev!!.x0) - minOf(c.x1, prev!!.x1)
                if (gap > maxOf(24f, h * 2.5f)) break
            }
            r = if (r == null) c else r.union(c)
            prev = c
            used = i - start + 1
        }
        return if (r == null) null else Pair(r, used)
    }

    private fun clipValue(text: String, valueStart: Int): Pair<Int, Int> {
        var s = valueStart.coerceIn(0, text.length)
        while (s < text.length && text[s] in " :：·/／") s++
        // 「工作地址 / Office Address:」这类中文标签后紧跟英文同义标签再冒号：值从英文冒号后取
        val me = Regex("""^\s*(?i:[a-z. ]*?add(?:ress|r)\b)\s*[:：]\s*""").find(text.substring(s, minOf(s + 50, text.length)))
        if (me != null) s += me.range.last + 1
        val seg = text.substring(s)
        var end = s + seg.length
        // 英文标签冒号同样是右边界（防左栏中文地址把右栏 Address: ... 包进同一框）
        val mcEn = Regex("""(?i)\b(?:mailing\s+address|office\s+address|home\s+address|address|addr\.?|phone|mobile|tel\.?|email|dob|name|passport)\s*[:：]""").find(seg)
        if (mcEn != null && mcEn.range.first > 0) end = s + mcEn.range.first
        val m = T.RE_ANY_LABEL.find(seg.substring(0, end - s))
        if (m != null) end = s + m.range.first
        for (stop in charArrayOf('。', '；', ';')) {
            val i = text.indexOf(stop, s)
            if (i > s && i < end) {
                end = i
                break
            }
        }
        var i = text.indexOf('，', s)
        while (i in (s + 1) until end) {
            val tail = text.substring(i + 1, end).trimStart()
            if (tail.isNotEmpty() && T.RE_ANY_LABEL.matchAt(tail, 0) != null) {
                end = i
                break
            }
            i = text.indexOf('，', i + 1)
        }
        while (end > s && text[end - 1] in PUNCT) end--
        while (s < end && text[s] in " :：·") s++
        if (s > end) s = end
        return s to end
    }

    private fun trimAddrPrefix(text: String, s0: Int, e: Int): Int {
        var s = s0
        while (s < e && text[s] in " :：·，,、/／") s++
        val me = Regex("""(?i:[a-z. ]*?add(?:ress|r)\b)\s*[:：]\s*""").find(text.substring(s, minOf(s + 50, e)))
        if (me != null) {
            s += me.range.last + 1
            while (s < e && text[s] in " :：·") s++
        }
        val seg = text.substring(s, e)
        for (pre in ADDR_TRIM_PREFIX) {
            if (seg.startsWith(pre) && (e - s) - pre.length >= 4) return s + pre.length
        }
        // 范围放到 12 字：合同里常写「甲方将坐落于示例省…」，那个「于」在第 6 位
        for (k in 0 until min(12, e - s)) {
            if (text[s + k] in "在于" && (e - (s + k + 1)) >= 4) return s + k + 1
        }
        return s
    }

    // ------------------------------------------------------------ 英文规则
    private data class EnTok(val s: Int, val e: Int, val w: String)

    private fun enIsInit(t: String) = Regex("""[A-Z]\.""").matches(t)

    private fun enPartsOk(parts: List<String>): Boolean {
        if (parts.isEmpty()) return false
        for (w in parts) {
            val lw = w.lowercase().trimEnd('.', ',')
            if (lw in T.EN_STOP || lw in T.EN_DOC_WORDS || lw in T.EN_ORG_SUFFIX) return false
            if (w.trimEnd('.').length < 2) return false
        }
        return true
    }

    /** 标签锚定的英文姓名词校验：允许全大写拼音 SAN / NA，其余仍拒停用词与文档词 */
    private fun enNameToksOk(toks: List<String>): Boolean {
        if (toks.isEmpty() || toks.size > 4) return false
        for (w in toks) {
            val lw = w.lowercase().trimEnd('.', ',')
            if ((lw == "san" || lw == "na") && w.all { it.isUpperCase() || !it.isLetter() }) continue
            if (lw in T.EN_STOP || lw in T.EN_DOC_WORDS || lw in T.EN_ORG_SUFFIX || lw.length < 2 || lw.length > 22) return false
        }
        return true
    }

    private fun enFollowOrg(text: String, end: Int): Boolean {
        if (end >= text.length) return false
        val seg = text.substring(end, minOf(end + 30, text.length))
        val m = Regex("""\s+([A-Za-z][A-Za-z.]*)""").find(seg) ?: return false
        return m.groupValues[1].lowercase() in T.EN_ORG_SUFFIX
    }

    private fun enChunks(toks: List<EnTok>): List<List<EnTok>>? {
        val n = toks.size
        if (n == 0) return emptyList()
        for (k in minOf(n, 3) downTo 1) {
            val chunk = toks.subList(0, k)
            val inits = chunk.filter { enIsInit(it.w) }
            val words = chunk.filter { !enIsInit(it.w) }
            if (words.isEmpty()) continue
            if (words.size < 2 && inits.size < 1) continue
            if (!enPartsOk(words.map { it.w })) continue
            val rest = enChunks(toks.subList(k, n)) ?: continue
            return listOf(chunk) + rest
        }
        return null
    }

    private fun scanEnNames(text: String): List<Triple<Int, Int, String>> {
        val out = mutableListOf<Triple<Int, Int, String>>()
        // OCR 容错：标签后首字母小写 / 名字被拆成两段 / 大小写混合全大写姓名
        for (m in T.RE_EN_LABEL_LOWER_FIRST.findAll(text)) {
            val a = m.groups[1] ?: continue
            val b2 = m.groups[2] ?: continue
            val b = b2.value.split(Regex("""\s+""")).first()
            if (a.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX)) continue
            if (b.lowercase().trimEnd('.') in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX)) continue
            out.add(Triple(a.range.first, b2.range.last + 1, "英文姓名·大小写容错"))
        }
        for (m in T.RE_EN_LABEL_SPLIT_WORD.findAll(text)) {
            val a = m.groups[1] ?: continue
            val c = m.groups[3] ?: continue
            if (a.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX) ||
                c.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX)) continue
            out.add(Triple(a.range.first, c.range.last + 1, "英文姓名·拆词容错"))
        }
        for (m in T.RE_EN_LABEL_MIXED.findAll(text)) {
            val g = m.groups[1] ?: continue
            val v = g.value
            if (v.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX)) continue
            val ups = v.count { it.isUpperCase() }
            val lows = v.count { it.isLowerCase() }
            if (ups >= 2 && lows >= 1 && v.length >= 5) {
                out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·大小写混合容错"))
            }
        }
        var pos = 0
        val wsRe = Regex("""\S+""")
        val suffixSet = setOf("jr", "sr", "ii", "iii", "iv")
        while (true) {
            val m = T.RE_EN_RUN.find(text, pos) ?: break
            val s = m.range.first
            val endAll = m.range.last + 1
            val toks = wsRe.findAll(m.value)
                .map { EnTok(s + it.range.first, s + it.range.last + 1, it.value) }.toList()
            if (toks.isEmpty()) { pos = s + 1; continue }
            if (toks.last().w.lowercase().trimEnd('.') in T.EN_ORG_SUFFIX) { pos = s + 1; continue }
            val core = toks.toMutableList()
            var hadSuffix = false
            while (core.isNotEmpty() && core.last().w.lowercase().trimEnd('.') in suffixSet) {
                core.removeAt(core.size - 1); hadSuffix = true
            }
            val stopUnion = T.EN_STOP + T.EN_DOC_WORDS
            while (core.isNotEmpty() && core.first().w.lowercase().trimEnd('.') in stopUnion) core.removeAt(0)
            while (core.isNotEmpty() && core.last().w.lowercase().trimEnd('.') in stopUnion) {
                core.removeAt(core.size - 1); hadSuffix = false
            }
            if (core.isEmpty()) { pos = s + 1; continue }
            val chunks = enChunks(core)
            if (chunks == null) { pos = s + 1; continue }
            for ((ci, ch) in chunks.withIndex()) {
                if (ch.none { !enIsInit(it.w) }) continue
                var lastEnd = ch.last().e
                if (ci == chunks.size - 1 && hadSuffix) lastEnd = endAll
                if (enFollowOrg(text, lastEnd)) continue
                out.add(Triple(ch.first().s, lastEnd, "英文姓名"))
            }
            pos = endAll
        }
        for (m in T.RE_EN_TITLE.findAll(text)) {
            val g = m.groups[1] ?: continue
            val ws = g.value.split(Regex("""\s+""")).filter { it.isNotEmpty() }
            if (ws.isEmpty()) continue
            if (ws.any { it.lowercase().trimEnd('.') in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX) }) continue
            out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·称谓"))
        }
        for (m in T.RE_EN_TITLE_CAPS.findAll(text)) {
            val g = m.groups[1] ?: continue
            val ws = g.value.split(Regex("""\s+""")).filter { it.isNotEmpty() }
            if (ws.isEmpty()) continue
            if (ws.any { it.lowercase().trimEnd('.') in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX) }) continue
            out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·大写称谓"))
        }
        for (m in T.RE_EN_TITLE_LOWER.findAll(text)) {
            val g1 = m.groups[1] ?: continue
            val g2 = m.groups[2] ?: continue
            val bad = g1.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX) ||
                g2.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX)
            if (bad) continue
            out.add(Triple(g1.range.first, g2.range.last + 1, "英文姓名·称谓"))
        }
        for (m in T.RE_EN_CAPS_PROSE.findAll(text)) {
            val g = m.groups[1] ?: continue
            val ws = g.value.split(Regex("""\s+""")).filter { it.isNotEmpty() }
            if (ws.size < 2) continue
            if (ws.any { it.lowercase().trimEnd('.') in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX) }) continue
            out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·全大写"))
        }
        for (m in T.RE_EN_CAPS_SINGLE.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX)) continue
            // Reference: ABC-2026-0001 这类编号（紧跟 -数字）不是姓名
            if (text.startsWith("-", g.range.last + 1) &&
                g.range.last + 2 < text.length && text[g.range.last + 2] in '0'..'9') continue
            out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·大写连写"))
        }
        for (m in T.RE_EN_REVERSE.findAll(text)) {
            val a = m.groups[1] ?: continue
            val b = m.groups[2] ?: continue
            if (!enPartsOk(listOf(a.value, b.value))) continue
            out.add(Triple(a.range.first, b.range.last + 1, "英文姓名·倒序"))
        }
        for (m in T.RE_EN_REVERSE2.findAll(text)) {
            val a = m.groups[1] ?: continue
            val b = m.groups[2] ?: continue
            if (!enNameToksOk(listOf(a.value) + b.value.split(Regex("""\s+""")))) continue
            out.add(Triple(a.range.first, b.range.last + 1, "英文姓名·标签倒装"))
        }
        for (m in T.RE_EN_LABEL_CAPS2_BILING.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (!enNameToksOk(g.value.split(Regex("""\s+""")))) continue
            out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·标签全大写"))
        }
        val trimmed = text.trim()
        if (trimmed.isNotEmpty()) {
            val m = T.RE_EN_REVERSE_STANDALONE.matchEntire(trimmed)
            if (m != null) {
                val a = m.groups[1]
                val b = m.groups[2]
                if (a != null && b != null && enPartsOk(listOf(a.value, b.value))) {
                    val off = text.indexOf(trimmed)
                    out.add(Triple(off + a.range.first, off + b.range.last + 1, "英文姓名·倒序"))
                }
            }
        }
        for (m in T.RE_EN_TRIG_COMPOUND.findAll(text)) {
            val g = m.groups[1] ?: continue
            out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·复合姓"))
        }
        for (m in T.RE_EN_PARTICLE_NAME.findAll(text)) {
            val g = m.groups[1] ?: continue
            val ws = g.value.split(Regex("""\s+"""))
            if (ws.isEmpty() || !enPartsOk(listOf(ws.last()))) continue
            var st = g.range.first
            // 名字 + 小写前缀姓（Ana María de la Cruz）：把左边紧挨的名并入同一范围
            var pre = text.substring(0, st)
            for (step in 0 until 2) {
                val ml = Regex("""([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ]+)?)\s+$""").find(pre) ?: break
                if (!enPartsOk(listOf(ml.groupValues[1]))) break
                st = ml.groups[1]!!.range.first
                pre = text.substring(0, st)
            }
            out.add(Triple(st, g.range.last + 1, "英文姓名·前缀姓"))
        }
        for (m in T.RE_EN_INITIALS.findAll(text)) {
            val w = m.value.split(Regex("""\s+""")).last()
            if (!enPartsOk(listOf(w))) continue
            out.add(Triple(m.range.first, m.range.last + 1, "英文姓名·缩写"))
        }
        for (m in T.RE_EN_AMBIG_NAME.findAll(text)) {
            val g = m.groups[1] ?: continue
            val b = m.groups[2] ?: continue
            if (b.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS + T.EN_ORG_SUFFIX)) continue
            out.add(Triple(g.range.first, b.range.last + 1, "英文姓名"))
        }
        for (m in T.RE_EN_SOLO_COMPOUND.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (!enPartsOk(g.value.split("-"))) continue
            if (g.value.lowercase() in (T.EN_STOP + T.EN_DOC_WORDS)) continue
            out.add(Triple(g.range.first, g.range.last + 1, "英文姓名·单姓"))
        }
        // 偏好/显示名称（Preferred Name: ...）不作为法定实名自动打码
        val prefRe = Regex("""(?i)\b(?:preferred|display|screen|nickname)\s*name\s*[:：]\s*$""")
        val filtered = out.filter { !prefRe.containsMatchIn(text.substring(0, it.first)) }
        // 去重叠：保留覆盖范围最长的
        val finalList = mutableListOf<Triple<Int, Int, String>>()
        for (x in filtered.sortedWith(compareBy<Triple<Int, Int, String>>({ it.first }, { -(it.second - it.first) }))) {
            if (finalList.any { x.first >= it.first && x.second <= it.second }) continue
            finalList.removeAll { x.first <= it.first && x.second >= it.second }
            finalList.add(x)
        }
        finalList.sortWith(compareBy<Triple<Int, Int, String>>({ it.first }, { -(it.second - it.first) }))
        return finalList
    }

    // ---- 企业名称（与 Windows 端 _scan_company_mentions 同构） --------------------
    private val orgSuffixRe = Regex(
        "(有限责任公司|股份有限公司|集团有限公司|有限公司|集团公司|分公司|公司|集团|" +
            "律师事务所|会计师事务所|合作社|合伙企业)"
    )
    private val orgStopChars: Set<Char> = "的了着过是在有与和及或并而则即就都也还又很更最太再已曾正将要把被让给使令经据按依凭此因所但若如虽故其之该本各每某由从向对为于告应须遵".toSet()
    private val orgBadSub: List<String> = listOf(
        "遵守", "应当", "应该", "必须", "不得", "规定", "制度", "员工", "人员",
        "依法", "按照", "负责", "同意", "签订", "履行", "违反", "告知", "通知",
        "使用", "执行", "监督", "保障", "维护", "保护", "建立", "健全", "落实",
        "加强", "促进", "推动", "支持", "鼓励", "禁止", "限制", "要求", "申请",
        "办理", "缴纳", "支付", "收取", "退还", "赔偿", "承担", "享受", "行使"
    )
    private val orgLeadStrip: Set<Char> = "由系与和及向对为被把将从于在的之其该本原经据按等并而则即就都也还又已曾正".toSet()
    private val orgGeneric: Set<String> = setOf(
        "公司", "集团", "企业", "单位", "有限", "责任", "股份", "分公司", "子公司", "母公司", "总公司",
        "本公司", "该公司", "其公司", "劳务", "建筑", "贸易", "科技", "服务", "网络", "信息", "咨询",
        "管理", "投资", "发展", "实业", "餐饮", "文化", "传媒", "教育", "医疗", "医药", "物流", "运输",
        "房地产", "物业", "装饰", "工程", "建设", "环保", "能源", "电子", "电器", "机械", "制造", "食品",
        "农业", "商贸", "商业", "连锁", "控股", "合伙", "合作", "事务所", "律师", "会计", "员工", "人员",
        "用人", "用工", "对方", "双方", "相关", "有关", "上述", "以上", "以下", "这家", "那家", "一家",
        "多家", "某家", "某市", "某区", "某县", "某镇", "某公司", "某集团", "这人", "他人", "本人"
    )

    private fun scanCompanyMentions(text: String): List<Triple<Int, Int, String>> {
        val out = mutableListOf<Triple<Int, Int, String>>()
        for (m in orgSuffixRe.findAll(text)) {
            val suf = m.value
            val end = m.range.first + suf.length
            var j = m.range.first
            while (j > 0 && isHan(text[j - 1]) && (m.range.first - j) < 24 &&
                text[j - 1] !in orgStopChars
            ) j--
            while (j >= 2 && text.substring(j - 2, j) == "某某") j -= 2
            while (j < m.range.first && text[j] in orgLeadStrip) j++
            val base = text.substring(j, m.range.first)
            if (base.length < 2) continue
            if (orgBadSub.any { base.contains(it) } || base.contains("公司") || base.contains("集团")) continue
            val cand = base + suf
            if (cand.length > 24) continue
            if (cand in T.COMMON_WORD_STOP || cand in T.NAME_STOP || cand in orgGeneric) continue
            if (base in orgGeneric || base in T.COMMON_WORD_STOP || base in T.NAME_STOP) continue
            out.add(Triple(j, end, cand))
        }
        return out
    }

    // ---- 跨行姓名（与 Windows 端 _name_across_lines 同构） ------------------------
    // 护栏（复核包 2026-12-19 ISSUE-01）：
    // ① 下一行以字段/角色标签 + 冒号开头（「申请人：张伟」），行首是标签不是名字；
    // ② 上一行行尾已经是一条完整「标签 + 姓名」（「患者姓名：李方」），末字已是姓名尾字。
    private val crossLabelHead = Regex(
        """^[\s\u3000]*(?:姓\s*名|患者姓名|学生姓名|员工姓名|申请人|申请单号|申请单|被申请人|联系人|承办人|""" +
            """出租方|承租方|出租人|承租人|借款人|出借人|原告|被告|第三人|证人|委托代理人|""" +
            """法定代理人|法定代表人|负责人|被保险人|投保人|持卡人|户\s*名|开户名|""" +
            """收件人|签收人|客户姓名|经办人|代理人|委托人)\s*[:：]"""
    )
    private val crossApplyHead = Regex("""^[\s\u3000]*申请""")
    private val nameTailDone = Regex(
        """(?:姓\s*名|患者姓名|学生姓名|员工姓名|申请人|被申请人|联系人|承办人|""" +
            """出租方|承租方|出租人|承租人|借款人|出借人|原告|被告|第三人|证人|""" +
            """被保险人|投保人|持卡人|户\s*名|开户名|收件人|签收人|客户姓名|经办人|代理人|委托人)""" +
            """\s*[:：]?\s*[\u4e00-\u9fa5]{2,4}$"""
    )

    private fun nameAcrossLines(cur: Line, nxt: Line, page: Int): Triple<Finding, Int, String?>? {
        val stripped = cur.text.trimEnd()
        val nt = nxt.text
        if (stripped.isEmpty() || nt.isEmpty()) return null
        if (crossLabelHead.containsMatchIn(nt)) return null
        if (crossApplyHead.containsMatchIn(nt)) return null
        // 「一、委托事项」短标题行末字虽是姓氏，下一行又是「代为办理…」时拼出的不是姓名
        if (stripped.trim().length <= 16 &&
            Regex("""^(?:[一二三四五六七八九十]+[、.．]|第[一二三四五六七八九十0-9]+[条章节])""").containsMatchIn(stripped.trim())
        ) return null
        if (Regex("""^[\s　]*(?:代为|代理|办理|处理|履行|负责)""").containsMatchIn(nt)) return null
        val endsCompound = T.COMPOUND_SURNAME.any { stripped.endsWith(it) }
        if (nameTailDone.containsMatchIn(stripped) && !endsCompound) return null
        // ③ 复姓折行（与桌面端 _name_across_lines 同构）：「原告：欧阳」+「志强，男…」
        //    上一行以复姓收尾、下一行以 1~2 个名用字开头。合并成「欧阳志强」，
        //    默认只遮下一行的名（姓氏留在上行），rectFull 为两行并集供「连姓氏一起遮」。
        //    第三返回值是需要在主循环里抑制掉的残缺复姓姓名（本行已按标签认出的「欧阳」）。
        if (endsCompound) {
            val cs = T.COMPOUND_SURNAME.firstOrNull { stripped.endsWith(it) }
            if (cs != null && stripped.length - cs.length >= 0) {
                val csStart = stripped.length - cs.length
                val m2 = Regex("^[\\s\\u3000]*([\\u4e00-\\u9fa5]{1,2})").find(nt)
                if (m2 != null && csStart + 2 <= cur.chars.size) {
                    val head2 = m2.groups[1]!!.value
                    val hs2 = m2.groups[1]!!.range.first
                    for (gl in listOf(2, 1)) {
                        if (gl > head2.length) continue
                        val part = head2.substring(0, gl)
                        if (part.any { it !in T.GIVEN_CHARS }) continue
                        val cand = cs + part
                        if (cand in T.COMMON_WORD_STOP || cand in T.NAME_STOP || cand in T.NAME_FALSE) continue
                        if (!nameOk(cand, "weak")) continue
                        val after = if (hs2 + gl < nt.length) nt[hs2 + gl] else null
                        if (after != null && isHan(after) && after !in T.RIGHT_PRED) continue
                        val r1 = spanRectContig(cur.chars, csStart, csStart + 2) ?: continue
                        val r2 = spanRectContig(nxt.chars, hs2, hs2 + gl) ?: continue
                        val f = Finding(page, Kind.NAME, cand, r2.first, "跨行姓名")
                        f.rectFull = r1.first.union(r2.first)
                        return Triple(f, hs2 + gl, cs)
                    }
                }
            }
        }
        val li = stripped.length - 1
        if (stripped.endsWith("单") && li >= 1 && stripped[li - 1] in "请清账名") return null
        val tail = stripped[li]
        if (!isHan(tail)) return null
        val m = Regex("^[\\s\\u3000]*([\\u4e00-\\u9fa5]{1,2})").find(nt) ?: return null
        val head = m.groupValues[1]
        val hs = m.range.first + m.value.length - head.length
        for (gl in listOf(2, 1)) {
            if (gl > head.length) continue
            val part = head.substring(0, gl)
            if (part.none { it in T.GIVEN_CHARS }) continue
            val cand = tail + part
            if (cand in T.COMMON_WORD_STOP || cand in T.NAME_STOP || cand in T.NAME_FALSE) continue
            if (!nameOk(cand, "weak")) continue
            val after = if (hs + gl < nt.length) nt[hs + gl] else null
            if (after != null && isHan(after) && after !in T.RIGHT_PRED) continue
            val r2 = spanRectContig(nxt.chars, hs, hs + gl) ?: continue
            val keep = nameKeep(cand)
            if (cand.length - keep < 1) continue
            val f = Finding(page, Kind.NAME, cand, r2.first, "跨行姓名")
            f.rectFull = r2.first
            return Triple(f, hs + gl, null)
        }
        return null
    }

    /**
     * 英文姓名折行：上一行末尾是名（可带称谓/标签），下一行开头是姓。
     * 与桌面端 pdfmask._en_name_across_lines 同构；返回两段（两行各一个框）与被撤掉的残缺名。
     */
    private fun enNameAcrossLines(cur: Line, nxt: Line, page: Int): Pair<List<Finding>, String>? {
        val ct = cur.text.trimEnd()
        val nt = nxt.text
        if (ct.isEmpty() || nt.isEmpty()) return null
        val mt = Regex("""([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’\-]+)\.?\s*$""").find(ct) ?: return null
        val mh = Regex("""^\s*([A-ZÀ-Þ][A-Za-zÀ-ÿ'’\-]+)""").find(nt) ?: return null
        val first = mt.groupValues[1].trimEnd('.')
        val second = mh.groupValues[1]
        if (!enPartsOk(listOf(first, second))) return null
        val mtStart = mt.groups[1]!!.range.first
        val mhStart = mh.groups[1]!!.range.first
        val mhEnd = mh.groups[1]!!.range.last + 1
        val pre = ct.substring(0, mtStart).trimEnd().trimEnd('.')
        if (pre.isNotEmpty() && !Regex(
                """(?i)(?:^|[\s:：,])(?:mr|mrs|ms|miss|mx|dr|prof|hon|sen|gov|rev|sgt|capt|lt|col|applicant|tenant|landlord|contact|name|witness|employee|signed\s+by|by|guarantor|buyer|seller)$"""
            ).containsMatchIn(pre)) return null
        val after = if (mhEnd < nt.length) nt[mhEnd] else null
        if (after != null && (after.isLetterOrDigit() || after == '\'' || after == '’')) return null
        if (Regex("""(?:\s+[A-ZÀ-Þ][A-Za-zÀ-ÿ'’\-]+){2,}""").containsMatchIn(nt.substring(mhEnd))) return null
        val g1 = spanRectContig(cur.chars, mtStart, mtStart + first.length) ?: return null
        val g2 = spanRectContig(nxt.chars, mhStart, mhEnd) ?: return null
        val whole = "$first $second"
        return Pair(
            listOf(
                Finding(page, Kind.NAME, whole, g1.first, "英文跨行拼接"),
                Finding(page, Kind.NAME, whole, g2.first, "英文跨行拼接")
            ),
            first
        )
    }

    /**
     * 姓名遮罩矩形（与 Windows 端 pdfmask._name_boundary_rect 同构）。
     *
     * 硬约束（复核包 2026-12-19「姓名框右扩」）：
     *  · 右边界只来自姓名自身字符的包围盒（spanRect），文字层绝不外扩；
     *  · 已删除 e+4 连续汉字吞并循环与 3.2 字宽封顶；
     *  · OCR 末字框偏窄（< 行内中位字宽 × 0.8）才把末字右沿补到「末字 x0 + 中位字宽」，
     *    硬上限 = 下一个字框 x0（数学上不可能盖到后一个字）；
     *  · 识别期与同名扩散共用本函数（同一套边界）。
     */
    private fun nameRect(chars: List<CharBox?>, s: Int, e: Int, keep: Int, ocr: Boolean): Rect? {
        val full0 = spanRect(chars, s, e) ?: return null
        // 竖排 / 旋转 90°：字符沿 y 排列，只能按字符框并集取
        val vrs = (s until minOf(e, chars.size)).mapNotNull { chars.getOrNull(it)?.rect }
        if (vrs.size >= 2) {
            val xc = vrs.map { (it.x0 + it.x1) / 2f }
            val yc = vrs.map { (it.y0 + it.y1) / 2f }
            if ((yc.max() - yc.min()) > (xc.max() - xc.min()) * 1.2f) {
                if (keep <= 0) return full0
                val r = spanRect(chars, s + keep, e)
                if (r != null) return r
            }
        }
        var full = full0
        val surname = if (keep <= 0) null else spanRect(chars, s + keep - 1, s + keep)
        if (surname != null && surname.x1 >= full.x1) {
            full = Rect(
                full.x0, full.y0,
                maxOf(full.x1, surname.x1 + (surname.x1 - surname.x0)), full.y1
            )
        }
        val cw0 = maxOf(1f, (full.x1 - full.x0) / maxOf(1, e - s).toFloat())
        // OCR 字框明显宽于真实字距时按字距纠偏姓氏右边界；正常 OCR 字框比字距
        // 宽 1.2~1.4 倍且相邻框互压，拿 surname.x1 当起点已经够准，只有表格小字
        // 压线（框宽 ≈ 字距 2 倍以上）才回推，否则会啃掉正常姓氏右缘（F11/F17/F18）
        val xs = (s until minOf(e, chars.size)).mapNotNull { chars.getOrNull(it)?.rect?.x0 }
        val pitch = if (xs.size >= 2) (xs.last() - xs.first()) / (xs.size - 1).toFloat() else cw0
        val x0 = if (ocr && surname != null && (surname.x1 - surname.x0) > pitch * 1.6f) {
            minOf(full.x1, full.x0 + pitch * keep)
        } else {
            (surname?.x1 ?: full.x0).coerceAtMost(full.x1)
        }
        var x1 = full.x1
        var nextX0: Float? = null
        if (ocr) {
            val ws = chars.filter { it != null && it.rect != null && !it.ch.isWhitespace() }
                .map { it!!.rect!!.x1 - it!!.rect!!.x0 }
            val lr = if (e - 1 in chars.indices) chars[e - 1]?.rect else null
            if (ws.isNotEmpty() && lr != null) {
                val med = ws.sorted()[ws.size / 2]
                if ((lr.x1 - lr.x0) < med * 0.8f) {
                    var want = lr.x0 + med
                    for (k in e until chars.size) {
                        val it = chars[k] ?: continue
                        val r = it.rect ?: continue
                        if (!it.ch.isWhitespace()) { nextX0 = r.x0; break }
                    }
                    if (nextX0 != null) want = minOf(want, nextX0!!)
                    x1 = maxOf(x1, want)
                }
            }
            if (nextX0 == null) {
                for (k in e until chars.size) {
                    val it = chars[k] ?: continue
                    val r = it.rect ?: continue
                    if (!it.ch.isWhitespace()) { nextX0 = r.x0; break }
                }
            }
        }
        x1 = maxOf(x1, x0 + if (ocr) cw0 else 1f)
        if (ocr && nextX0 != null && nextX0!! > x0) x1 = minOf(x1, nextX0!!)
        return Rect(x0, full.y0, x1, full.y1)
    }

    private fun scanLine(
        line: Line, page: Int, skipPrefix: Int = 0,
        prevTail: String = "", nextHead: String = ""
    ): List<Finding> {
        val text = line.text
        val chars = line.chars
        val isOcr = line.ocr
        val found = mutableListOf<Finding>()
        val taken = mutableListOf<IntRange>()
        // 不动产单元号 / 宗地号 / 工号 / 学号 这类编号字段的值区间：不认领为地址/手机/证件号
        val skipSpans = T.RE_EXCLUDE_VAL.findAll(text).mapNotNull { it.groups[1]?.range }.toList()

        fun add(
            kind: String, start: Int, end: Int, raw: String? = null, note: String = "",
            rectOverride: Rect? = null
        ) {
            val s = start.coerceIn(0, text.length)
            val e = end.coerceIn(0, text.length)
            if (s >= e) return
            if (kind == Kind.NAME && skipPrefix > 0 && s < skipPrefix) return
            if (skipSpans.any { s >= it.first && e - 1 <= it.last }) return
            for (r in taken) {
                if (s < r.last + 1 && e > r.first) return
            }
            val rect = rectOverride ?: spanRect(chars, s, e) ?: return
            if (rect.width < 0.8f && rect.height < 0.8f) return
            taken.add(s until e)
            found.add(Finding(page, kind, raw ?: text.substring(s, e).trim(), rect, note))
        }

        // 角色词后只剩一个姓、紧跟英数字：名字被 OCR 吞成乱码时的补遮。
        // 正常姓名后面不会紧跟字母数字，所以只会在「确实坏掉」时命中。
        val stubRole = Regex(
            "(?:委托代理人|法定代理人|代理人|委托人|代表人|负责人|经办人|承办人|" +
                "诉讼代理人|辩护人|律师|报案人|报警人|举报人|控告人|申诉人|" +
                "申请人|被申请人|当事人|受害人|被害人|证人|见证人)$"
        )

        // 角色词后面那个「单字姓」未必是人：公文里紧跟日期的介词「于」形状完全一样。
        // 「申请人于2026年10月12日注册」会被补遮成「申请人█026年」——既删了正文里的
        // 介词，灰块又压住年份首字（复核包 R-12.1-01）。两道闸：① 单字是公文高频虚词；
        // ② 紧跟四位年份。名字被吞成乱码时后面是「YN-2026…」这类字母串，两道闸都不会拦。
        val stubNotName = "于在向从由为和与及经据按对让使被将把以至就因则并而或如之其此该" +
            "各每某未无有是的着了过".toSet()

        fun surnameStub(s0: Int, e0: Int, cand0: String) {
            val cand = cand0.trim()
            if (cand.length != 1 || !T.SURNAME_1.contains(cand)) return
            if (cand[0] in stubNotName) return
            val tail4 = text.substring(e0, minOf(e0 + 4, text.length))
            if (Regex("^(?:19|20)[0-9]{2}$").matches(tail4)) return
            if (s0 <= 0) return
            if (!stubRole.containsMatchIn(text.substring(maxOf(0, s0 - 6), s0))) return
            if (e0 < text.length && isHan(text[e0])) return
            val r0 = spanRect(chars, s0, e0) ?: return
            val w = maxOf(4f, r0.x1 - r0.x0)
            val r = Rect(r0.x0, r0.y0, r0.x1 + w, r0.y1)
            val n0 = found.size
            add(Kind.NAME, s0, e0, cand, "角色后单字姓·补遮", r)
            if (found.size > n0) found[found.size - 1].rectFull = r
        }

        fun addName(s0: Int, e0: Int, cand0: String, ctx: String = "weak") {
            var e = e0
            var cand = (cand0).trim()
            // 「张伟先生」「李静女士」：称谓不是姓名的一部分，先剥掉再判形状。
            val honor = HONOR_SUFFIX.find(cand)
            if (honor != null && cand.length - honor.value.length >= 2) {
                cand = cand.substring(0, honor.range.first)
                e -= honor.value.length
            }
            // 「派件员:某派件员工号8823」这类行，标签值会把下一个字段名一起吃进来，
            // 在第一个字段名处截断，否则整个名字都判不合法、直接漏掉。
            for (w in T.NAME_CUT) {
                val k = cand.indexOf(w)
                if (k > 0) {
                    e -= cand.length - k
                    cand = cand.substring(0, k)
                    break
                }
            }
            while (cand.isNotEmpty() && cand.last() in PUNCT) {
                cand = cand.dropLast(1)
                e--
            }
            // 四字姓名几乎只出现在复姓里；单姓开头的四字串多半是
            // 「王建国买」「解除合同」这类把动词一起吃进来的假名。
            // 以虚词收尾的（「陈志远与」「马春梅上」「陈述」）一律截尾，
            // 而不是整条丢弃——整条丢掉等于「马春梅上述…」一个名字都不打。
            if (cand.length == 4 && cand.substring(0, 2) !in T.COMPOUND_SURNAME) {
                cand = cand.substring(0, 3)
            }
            while (cand.length > 2 && cand.last() in T.NAME_TAIL_STOP) {
                // 候选末尾的「和」后紧跟标点/行尾（非汉字）时是名字一部分，不削
                val afterPos = s0 + cand.length
                if (cand.last() in "和与及" && (afterPos >= text.length || !isHan(text[afterPos]))) break
                cand = cand.dropLast(1)
            }
            if (cand.isNotEmpty() && cand.length > 2 && cand.last() in T.NAME_TAIL_STOP &&
                !nameOk(cand, ctx, allowOcr = isOcr)) {
                while (cand.length > 2 && !nameOk(cand, ctx, allowOcr = isOcr)) cand = cand.dropLast(1)
            }
            e = s0 + cand.length
            // 形状判定统一走 nameOk：strong 只放宽首字，黑名单与末字一条不放；
            // 非姓氏首字兜底只在 OCR 行放行（文字层姓名首字必为姓氏）
            if (cand.isEmpty() || !nameOk(cand, ctx, allowOcr = isOcr)) {
                surnameStub(s0, e, cand)
                return
            }
            if (ctx == "weak" && !nameContextOk(
                    text, s0, e, cand, prevTail, nextHead, ctx)) return
            var keep = nameKeep(cand)
            if (ctx == "strong" && keep == 1 && cand.length == 2 &&
                cand[0] !in T.SURNAME_1 && cand.all { it in T.GIVEN_CHARS }) {
                // 姓氏整字被 OCR 吞掉（只剩「建军」）：两字都是名用字，整段遮
                keep = 0
            }
            if (cand.length - keep < 1) return
            val surname = if (keep <= 0) null else spanRect(chars, s0 + keep - 1, s0 + keep)
            val rect = nameRect(chars, s0, e, keep, isOcr)
            // 「连姓氏一起遮」的备用矩形：与姓氏框取并集，只多盖不少盖。
            val rectFull = if (rect == null) null else {
                val sr = surname
                if (sr == null) rect else Rect(
                    minOf(rect.x0, sr.x0), minOf(rect.y0, sr.y0),
                    maxOf(rect.x1, sr.x1), maxOf(rect.y1, sr.y1)
                )
            }
            val n0 = found.size
            val note = if ('某' in cand) "占位姓名"
            else if (keep == 0) "整名打码" else "保留姓氏:" + cand.substring(0, keep)
            add(Kind.NAME, s0 + keep, e, cand, note, rect)
            if (found.size > n0) found[found.size - 1].rectFull = rectFull
        }

        // 1. 身份证
        // 号码首尾各有半个字被裁在识别框外时（拍照件行首那个「1」常被裁掉），
        // 识别结果少一位，打码块跟着短一截，首位/末位数字原样留在页面上。
        // 这里按识别到位数算字宽，左右各补一个字宽，宁可多糊一个标点。
        fun idRect(s0: Int, e0: Int): Rect? {
            val r = spanRect(chars, s0, e0) ?: return null
            val w = r.width / maxOf(1, e0 - s0).toFloat()
            var x0 = r.x0 - w
            var x1 = r.x1 + w
            if (isOcr) {
                // 与 Windows 端动态余量同口径：左扩不越过前一个非空字符（标签冒号），
                // 右扩不越过后一个非空字符（右列文字）
                var prev: Rect? = null
                for (k in s0 - 1 downTo 0) {
                    val it = chars.getOrNull(k) ?: continue
                    val rr = it.rect ?: continue
                    if (!it.ch.isWhitespace()) { prev = rr; break }
                }
                var next: Rect? = null
                for (k in e0 until chars.size) {
                    val it = chars.getOrNull(k) ?: continue
                    val rr = it.rect ?: continue
                    if (!it.ch.isWhitespace()) { next = rr; break }
                }
                if (prev != null && prev.x1 > x0) x0 = prev.x1 + 0.15f
                if (next != null && next.x0 < x1) x1 = next.x0 - 0.15f
            }
            return Rect(minOf(x0, r.x0), r.y0, maxOf(x1, r.x1), r.y1)
        }
        for (m in T.RE_ID18.findAll(text)) {
            if (id18Ok(m.value)) {
                add(Kind.IDCARD, m.range.first, m.range.last + 1, m.value, "", idRect(m.range.first, m.range.last + 1))
            }
        }
        for (m in T.RE_ID15.findAll(text)) {
            if (id15Ok(m.value)) {
                add(Kind.IDCARD, m.range.first, m.range.last + 1, m.value, "", idRect(m.range.first, m.range.last + 1))
            }
        }
        for (m in T.RE_ID_LABEL_FB.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isEmpty()) continue
            // 只要字段名后面是 15 位以上的数字串就整串盖掉：多打几个数字只是糊掉，
            // 少打等于身份证号留在页面上。与 Windows 端口径一致。
            val digits = g.value.count { it in '0'..'9' || it == 'X' || it == 'x' }
            if (digits !in 15..30) continue
            var rr = idRect(g.range.first, g.range.last + 1)
            if (digits < 18) {
                val base = spanRect(chars, g.range.first, g.range.last + 1)
                if (base != null) {
                    val cw = base.width / maxOf(1, digits)
                    rr = Rect(base.x0, base.y0, base.x1 + minOf(18 - digits, 3) * cw, base.y1)
                }
            }
            add(Kind.IDCARD, g.range.first, g.range.last + 1, g.value, "标签兜底", rr)
        }
        for (m in Regex("""(?<![0-9A-Za-z])([0-9]{17}[Xx])(?![0-9A-Za-z])""").findAll(text)) {
            if (idDateLike(m.value.substring(0, 17) + "0")) {
                add(Kind.IDCARD, m.range.first, m.range.last + 1, m.value, "证件号末位X",
                    idRect(m.range.first, m.range.last + 1))
            }
        }

        // 2. 银行卡（不再按「不同数字≥5」过滤测试卡，避免半遮露前 4 位）
        for (m in T.RE_BANK.findAll(text)) {
            val s = m.value
            if (luhnOk(s) && !idDateLike(s)) add(Kind.BANKCARD, m.range.first, m.range.last + 1, s)
        }
        // 2b. 卡面分组（4-4-4-4 / 4-4-4-4-3 / 4-6-5 Amex）：去分隔符后校验长度与 Luhn
        for (m in T.RE_BANK_GROUPED.findAll(text)) {
            val d = m.value.filter { it.isDigit() }
            val binOk = Regex("""[3-6][0-9]{3}(?:[ \-][0-9]{4}){3}""").matches(m.value)
            if (d.length in 15..19 && (luhnOk(d) || binOk)) {
                add(Kind.BANKCARD, m.range.first, m.range.last + 1, m.value)
            }
        }
        for (m in T.RE_BANK_LABEL_FB.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isEmpty()) continue
            add(Kind.BANKCARD, g.range.first, g.range.last + 1, g.value, "标签兜底")
        }
        // 车牌：只在有「车辆/名下/行驶证」这类归属语境时打。单独一个「苏A·D2F83」
        // 可能只是板书上的编号，不该一律糊掉（与 Windows 端口径一致）。
        for (m in T.RE_PLATE.findAll(text)) {
            val near = text.substring(maxOf(0, m.range.first - 14), minOf(text.length, m.range.last + 9))
            if (T.PLATE_CONTEXT.containsMatchIn(near)) {
                add(Kind.PLATE, m.range.first, m.range.last + 1, m.value)
            }
        }

        // 3. 手机号
        // 3.0 表格相邻单元格无空格粘连：带分隔符手机号后面直接贴 15 位以上数字
        //     （「139-1234-5678」+ 身份证号粘成一串），先按前置手机号单独认领。
        for (m in RE_GLUED_PHONE.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.PHONE, g.range.first, g.range.last + 1, g.value, "粘连拆分")
        }
        for (rx in listOf(T.RE_MOBILE, T.RE_MOBILE_SEP)) {
            for (m in rx.findAll(text)) add(Kind.PHONE, m.range.first, m.range.last + 1, m.value)
        }
        // 3.1 标签兜底：识别偶发把末位读丢（139-1111-2222 → 139-1111-222），
        //     差一位就整条不认。有手机号标签、后面是 9~12 位号码形态就按手机号打。
        for (m in T.RE_MOBILE_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val dg = g.value.count { it in '0'..'9' }
            if (dg in 9..12) {
                add(Kind.PHONE, g.range.first, g.range.first + g.value.length, g.value.trim(), "标签兜底")
            }
        }

        // 3.2 门诊号 / 就诊号 / 挂号号（不写死位数，各医院编码规则不同）
        for (m in T.RE_OUTPATIENT_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val v = g.value.trim()
            val dg = v.count { it in '0'..'9' }
            if (dg in 3..20) add(Kind.OUTPATIENT, g.range.first, g.range.first + g.value.length, v, "标签:门诊号")
        }
        // 3.2b 住院号 / 病案号 / 病历号
        for (m in T.RE_INPATIENT_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val v = g.value.trim()
            val dg = v.count { it in '0'..'9' }
            if (dg in 3..20) add(Kind.INPATIENT, g.range.first, g.range.first + g.value.length, v, "标签:住院号")
        }
        // 3.3 床号
        for (m in T.RE_BED_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val v = g.value.trim()
            if (v.any { it in '0'..'9' } && v.length <= 10) {
                add(Kind.BED, g.range.first, g.range.first + g.value.length, v, "标签:床号")
            }
        }

        // 3.5 表格相邻单元格无分隔：日期 + 手机号粘连（1985-03-1413935207788）
        for (m in RE_DATE_GLUED_PHONE.findAll(text)) {
            val g1 = m.groups[1] ?: continue
            val g2 = m.groups[2] ?: continue
            add(Kind.BIRTH, g1.range.first, g1.range.last + 1, g1.value, "表格:日期粘连")
            add(Kind.PHONE, g2.range.first, g2.range.last + 1, g2.value, "表格:日期粘连")
        }
        // 3.5 长数字串拆分（表格相邻单元格无分隔时会粘成一串）
        for (m in RE_DIGIT_RUN.findAll(text)) {
            val run = m.value
            val base = m.range.first
            val used = BooleanArray(run.length)

            fun free(i: Int, n: Int): Boolean {
                if (i < 0 || i + n > run.length) return false
                for (k in i until i + n) if (used[k]) return false
                return true
            }

            fun take(i: Int, n: Int, kind: String, note: String) {
                for (k in i until i + n) used[k] = true
                add(kind, base + i, base + i + n, run.substring(i, i + n), note)
            }

            for (i in 0..(run.length - 18)) {
                if (i < 0) break
                val seg = run.substring(i, i + 18)
                if (free(i, 18) && id18Ok(seg) && idPlausible(seg)) take(i, 18, Kind.IDCARD, "长串拆分")
            }
            // 出生日期段合理但省码/校验位异常（含测试号段）的 18 位优先于卡号/手机号窗口认领
            // 前紧贴英文字母（如学籍号 G310104…）时排除
            for (i in 0..(run.length - 18)) {
                if (i < 0) break
                if (Regex("""[A-Za-z]\s*$""").containsMatchIn(text.substring(0, base + i))) continue
                val seg = run.substring(i, i + 18)
                if (free(i, 18) && idDateLike(seg)) take(i, 18, Kind.IDCARD, "证件号·结构日期")
            }
            // 先认校验位异常的 18 位证件号（长串里先被 Luhn/手机号抢走会错位）
            if (run.length >= 22) {
                for (i in 0..(run.length - 18)) {
                    if (i < 0) break
                    val seg = run.substring(i, i + 18)
                    val yr = seg.substring(6, 10).toIntOrNull()
                    if (free(i, 18) && idPlausible(seg) && yr != null && yr in 1940..2010) {
                        take(i, 18, Kind.IDCARD, "长串拆分·校验位异常")
                    }
                }
            }
            for (n in intArrayOf(19, 18, 17, 16)) {
                for (i in 0..(run.length - n)) {
                    if (i < 0) break
                    val seg = run.substring(i, i + n)
                    if (free(i, n) && luhnOk(seg) && seg.toSet().size >= 5) take(i, n, Kind.BANKCARD, "长串拆分")
                }
            }
            for (i in 0..(run.length - 11)) {
                if (i < 0) break
                val seg = run.substring(i, i + 11)
                if (free(i, 11) && RE_PHONE_STRICT.matches(seg)) take(i, 11, Kind.PHONE, "长串拆分")
            }
            var i = 0
            while (i < run.length) {
                if (used[i]) {
                    i++
                    continue
                }
                var j = i
                while (j < run.length && !used[j]) j++
                if (j - i >= 24) take(i, j - i, Kind.IDCARD, "粘连长串")
                i = j
            }
        }

        // 4. 邮箱（先认标签兜底：邮箱:zhang wei@example.com 要整段盖住，不能被裸邮箱先占位）
        for (m in T.RE_EMAIL_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val v = g.value.trimEnd('.')
            if (v.length >= 6 && v.contains('@')) {
                add(Kind.EMAIL, g.range.first, g.range.first + v.length, v, "标签兜底")
            }
        }
        for (m in T.RE_EMAIL.findAll(text)) add(Kind.EMAIL, m.range.first, m.range.last + 1, m.value)
        if (text.contains(' ') && text.contains('@')) {
            val idx = text.indices.filter { text[it] != ' ' }
            val flat = idx.map { text[it] }.joinToString("")
            for (m in T.RE_EMAIL.findAll(flat)) {
                val s0 = idx[m.range.first]
                val s1 = idx[m.range.last] + 1
                if (s1 - s0 > m.value.length) add(Kind.EMAIL, s0, s1, m.value, "字距还原")
            }
        }
        // 4b. @ 被认成 o/0、l 被认成 1 时上面几条都不命中，按骨架兜一次
        for (m in T.RE_EMAIL_LABEL_LOOSE.findAll(text)) {
            val g = m.groups[1] ?: continue
            val tok = g.value
            if (tok.contains('@')) continue
            if (T.emailSkeleton(tok) == null) continue
            add(Kind.EMAIL, g.range.first, g.range.first + tok.length, tok, "邮箱@混淆")
        }

        // 5. 座机
        for (m in T.RE_TEL.findAll(text)) add(Kind.TEL, m.range.first, m.range.last + 1, m.value)
        for (m in T.RE_TEL_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val v = g.value.trim()
            if (v.matches(RE_TEL_VALUE) && v.count { it == '-' } <= 2) {
                add(Kind.TEL, g.range.first, g.range.first + g.value.length, v)
            }
        }

        // 6. 出生日期
        for (m in T.RE_BIRTH_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isNotEmpty()) add(Kind.BIRTH, g.range.first, g.range.last + 1, g.value.trim(), "标签:出生")
            // 同一出生值内的第二种日期格式（如「1991年6月15日 / 15 June 1991」斜杠后半段）
            val msl = Regex("""^\s*[/／]\s*""").find(text.substring(g.range.last + 1, minOf(g.range.last + 9, text.length)))
            if (msl != null && g.value.isNotEmpty()) {
                val b2 = g.range.last + 1 + msl.range.last + 1
                val m2 = Regex(
                    """(?:[0-9]{1,2}\s*[/\-]\s*[0-9]{1,2}\s*[/\-]\s*[0-9]{4}|[0-9]{2,4}\s*[年\-/.]\s*[0-9]{1,2}\s*[月\-/.]\s*[0-9]{1,2}\s*日?|[0-9]{4}\s*年\s*[0-9]{1,2}\s*月(?:\s*[0-9]{1,2}\s*日?)?|(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?\s*[0-9]{1,2}(?:st|nd|rd|th)?,?\s*[0-9]{4}|[0-9]{1,2}\s+(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?,?\s*[0-9]{4})""",
                    RegexOption.IGNORE_CASE
                ).find(text.substring(b2, minOf(b2 + 42, text.length)))
                if (m2 != null) add(Kind.BIRTH, b2 + m2.range.first, b2 + m2.range.last + 1, m2.value.trim(), "标签:出生·双格式")
            }
        }
        for (m in T.RE_BIRTH_SUFFIX.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isNotEmpty()) add(Kind.BIRTH, g.range.first, g.range.last + 1, g.value.trim(), "后缀:出生")
        }

        // 7. 性别
        for (m in T.RE_GENDER.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.GENDER, g.range.first, g.range.last + 1, g.value)
        }
        for (pair in listOf(
            T.RE_GENDER_BARE_1 to "逗号夹注",
            T.RE_GENDER_BARE_2 to "逗号夹注",
            T.RE_GENDER_BARE_3 to "出生后夹注"
        )) {
            for (m in pair.first.findAll(text)) {
                val g = m.groups[1] ?: continue
                add(Kind.GENDER, g.range.first, g.range.last + 1, g.value, pair.second)
            }
        }
        if (found.isEmpty()) {
            val t = text.trim()
            if (t.length == 1 && (t == "男" || t == "女")) {
                val i = text.indexOf(t)
                add(Kind.GENDER, i, i + 1, t)
            }
        }

        // 8. 年龄
        for (m in T.RE_AGE.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.AGE, g.range.first, g.range.last + 1, g.value)
        }
        for (m in T.RE_AGE_2.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.AGE, g.range.first, g.range.last + 1, g.value)
        }
        for (m in T.RE_AGE_3.findAll(text)) {
            val g = m.groups[1] ?: continue
            val v = g.value.toIntOrNull() ?: continue
            if (v in 1..120) add(Kind.AGE, g.range.first, g.range.last + 1, g.value)
        }

        // 8.5 企业名称（先于地址/姓名：避免公司名里的地名、人名片段被拆开误遮）
        for ((s, e, cand) in scanCompanyMentions(text)) {
            add(Kind.COMPANY, s, e, cand, "企业名称")
        }

        // 9. 地址
        // 地址右边界：字段名、「的」、「，」、OCR 横线「一一」都不属于地址本身
        fun addrTail(s0: Int, e0: Int): Pair<Int, Int> {
            var s = s0
            var e = e0
            val mnP = Regex("""^[\u4e00-\u9fa5]{2,4}[,，](?=[\u4e00-\u9fa5]{2,10}(?:省|自治区|市))""")
                .find(text.substring(s, e))
            if (mnP != null) s += mnP.value.length
            val k = text.substring(s, e).indexOf('的')
            if (k > 0) e = s + k
            val mcEn = Regex(
                """(?i)\b(?:mailing\s+address|office\s+address|home\s+address|address|addr\.?|phone|mobile|tel\.?|email|dob|name|passport)\s*[:：]"""
            ).find(text.substring(s, e))
            if (mcEn != null && mcEn.range.first > 0) e = s + mcEn.range.first
            val cut = T.RE_ANY_LABEL.find(text.substring(s, e))
            if (cut != null && cut.range.first > 0) e = s + cut.range.first
            val mn = Regex("""\s+[一—–\-]{2,}\s*""").find(text.substring(s, e))
            if (mn != null && mn.range.first > 0) e = s + mn.range.first
            var seg2 = text.substring(s, e)
            val mcSl = Regex("""\s+[/／]\s+(?=[A-Za-z])""").find(seg2)
            if (mcSl != null && mcSl.range.first > 0) e = s + mcSl.range.first
            seg2 = text.substring(s, e)
            if (seg2.isNotEmpty() && seg2[0] in '一'..'鿿') {
                val mcCom = Regex("""[,，]""").find(seg2)
                if (mcCom != null && mcCom.range.first > 0) e = s + mcCom.range.first
            }
            seg2 = text.substring(s, e)
            val mEnd = Regex("""[0-9]{1,5}\s*(?:室|层)""").findAll(seg2).lastOrNull()
            if (mEnd != null && mEnd.range.last + 1 < seg2.length) {
                val tail = seg2.substring(mEnd.range.last + 1)
                val hasDigit = tail.any { it in '0'..'9' }
                if (tail.isNotBlank() && !hasDigit && tail.trim().length <= 12) e = s + mEnd.range.last + 1
            }
            return s to e
        }
        for (m in T.RE_ADDR_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val (cs0, ce0) = clipValue(text, g.range.first)
            val s0 = trimAddrPrefix(text, cs0, ce0)
            val (s, e0) = addrTail(s0, ce0)
            if (e0 - s < 4) continue
            val seg = text.substring(s, e0).trimEnd(' ', ',', '，', ';', '；')
            // 「送达下列地址即为有效」「联系地址与联系方式均真实有效」——标签
            // 后面跟的是谓语而不是地址，不设判据会把整句正文糊掉。
            if (seg.isEmpty() || seg[0] in T.ADDR_VALUE_BAD_START) continue
            if (!T.ADDR_VALUE_HINT.containsMatchIn(seg)) continue
            add(Kind.ADDRESS, s, e0, seg)
        }
        for (m in T.RE_ADDR_FREE.findAll(text)) {
            val (s0, e0) = addrTail(trimAddrPrefix(text, m.range.first, m.range.last + 1), m.range.last + 1)
            val segF = text.substring(s0, e0).trim(' ', ',', '，', ';', '；')
            if (T.RE_ANY_LABEL.matchEntire(segF) != null) continue
            add(Kind.ADDRESS, s0, e0, text.substring(s0, e0).trimEnd(' ', ',', '，', ';', '；'))
        }
        for (m in T.RE_ADDR_HEAD.findAll(text)) {
            val (s0, e0) = addrTail(trimAddrPrefix(text, m.range.first, m.range.last + 1), m.range.last + 1)
            add(Kind.ADDRESS, s0, e0, text.substring(s0, e0).trimEnd(' ', ',', '，', ';', '；'), "无门牌·等续行")
        }
        for (m in T.RE_ADDR_DISTRICT.findAll(text)) {
            val (s0, e0) = addrTail(trimAddrPrefix(text, m.range.first, m.range.last + 1), m.range.last + 1)
            val seg = text.substring(s0, e0).trimEnd(' ', ',', '，', ';', '；')
            if (seg.isNotEmpty() && T.ADDR_VALUE_HINT.containsMatchIn(seg)) {
                add(Kind.ADDRESS, s0, e0, seg, "区县街道兜底")
            }
        }
        // 9.1 只剩「路名 + 门牌号」的住址：拍照件常把「省市区」认成半截词
        // （「平城区」→「城区」），四段俱全的规则一律落空，住址就漏打了。
        // 同一行必须还有行政区划/住址线索，正文里的「道路3个」才不会中招。
        if (T.ADDR_REGION_HINT.containsMatchIn(text)) {
            for (m in T.RE_ADDR_STREET_NUM.findAll(text)) {
                // 「公民身份证同城区新开北路…」：匹配会把前面的字段名当前缀吃进来
                // （「{2,10} 汉字」跨过了「公民身份证同」）。字段名右边才是地址值，
                // 从第一个字段名之后起算；不修的话打码块会多盖一段标签文字。
                var s1 = m.range.first
                val lit = text.substring(m.range.first, m.range.last + 1)
                val lab = T.RE_ANY_LABEL.find(lit)
                if (lab != null && lab.range.first > 0) s1 = m.range.first + lab.range.last + 1
                val (s0, e0) = addrTail(trimAddrPrefix(text, s1, m.range.last + 1), m.range.last + 1)
                if (e0 - s0 < 6) continue
                add(Kind.ADDRESS, s0, e0, text.substring(s0, e0).trimEnd(' ', ',', '，', ';', '；'), "路名+门牌")
            }
        }
        // 9.2 只剩「省 + 市」两级的住址（「某省某市住址」）
        if (T.ADDR_LIVE_HINT.containsMatchIn(text)) {
            for (m in T.RE_ADDR_PROV_CITY.findAll(text)) {
                val (s0, e0) = addrTail(trimAddrPrefix(text, m.range.first, m.range.last + 1), m.range.last + 1)
                if (e0 - s0 < 4) continue
                add(Kind.ADDRESS, s0, e0, text.substring(s0, e0).trimEnd(' ', ',', '，', ';', '；'), "省市兜底")
            }
        }

        // 9.3 邮编：只认标签后的 6 位数字，不碰普通金额/编号
        for (m in T.RE_POSTCODE_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.toSet().size >= 2) {
                add(Kind.POSTCODE, g.range.first, g.range.last + 1, g.value, "标签:邮编")
            }
        }

        // 10. 姓名（标签 / 签名 / 自指 / 称谓）
        // 10.0 角色词 + 单个姓 + 英数字：名字被 OCR 吞成乱码，靠角色词硬锚点补遮
        for (m in T.RE_NAME_STUB.findAll(text)) {
            surnameStub(m.range.first, m.range.last + 1, m.value)
        }
        for (rx in listOf(T.RE_NAME_LABEL, T.RE_NAME_LABEL_CUT, T.RE_NAME_SIGN, T.RE_NAME_SELF, T.RE_NAME_ROLE, T.RE_NAME_BEFORE_LAWYER, T.RE_NAME_LAWYER_BARE)) {
            for (m in rx.findAll(text)) {
                val g = m.groups[1] ?: continue
                if (g.value.isEmpty()) continue
                var (s, e) = clipValue(text, g.range.first)
                var cand = text.substring(s, e)
                if (!nameOk(cand.trim())) {
                    s = g.range.first
                    e = g.range.last + 1
                    cand = text.substring(s, e)
                }
                // 强上下文只认「字段名/角色词 + 冒号逗号分隔」。
                // 「申请人申请回避」这种标签后直接接动词的不算，否则整串被当名字。
                val head = text.substring(m.range.first, g.range.first)
                var strong = head.any { it in ":：,，、" }
                // 「X 律师」后面紧跟的就是「律师」，右侧是硬锚点，不靠冒号也成立；
                // 律所落款那一行 OCR 常把「王」认成「年」，不放开首字就整条漏打。
                if ((rx === T.RE_NAME_BEFORE_LAWYER || rx === T.RE_NAME_LAWYER_BARE) && cand.length <= 3) {
                    strong = true
                }
                addName(s, e, cand, if (strong) "strong" else "weak")
            }
        }
        for (m in T.RE_NAME_HONOR.findAll(text)) {
            // 右边界（「先生/女士」）是稳的锚点，但左侧不能放贪婪窗口：
            // 叙述句里「接受李思远先生」「由张伟先生」会被连动词一起吞成
            // 「受李思远」「由张伟」，判名一失败整条就静默丢掉（与 Windows 端同因）。
            // 改成从锚点向左、按姓氏表回取 4→2 字。
            val cut = m.range.first
            val got = nameLeftOf(text, cut, 4)
            if (got != null) addName(got.first, got.second, got.third)
        }

        // 10.1 结构锚点取名：整段标签被 OCR 认烂时，靠右侧结构反推姓名。
        // 实测「申请人：某姓名，男，1983年…」被读成「城区新杨升托,男,1933年…」，
        // 「申请人：」四个字全错，任何标签正则都匹配不上；但右边「，男，1983年」
        // 「，公民身份证号码」这种结构极少认错。与桌面端 pdfmask.py 10.1 同构。
        for (m in T.RE_ANCHOR_GENDER.findAll(text)) {
            val got = nameLeftOf(text, m.range.first) ?: continue
            addName(got.first, got.second, got.third, "strong")
        }
        for (m in T.RE_ANCHOR_ID.findAll(text)) {
            val got = nameLeftOf(text, m.range.first) ?: continue
            // 左侧必须是冒号（「证人：王秀兰，公民身份证号码」），
            // 否则容易把正文里「本人，身份证号…」前面那截形容词当成姓名
            if (got.first > 0 && text[got.first - 1] in ":：") {
                addName(got.first, got.second, got.third, "strong")
            }
        }
        // 10.2 行尾「员：姓名」：长标签被 OCR 吃成单个残字
        for (m in T.RE_NAME_TAIL_COLON.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isNotEmpty()) addName(g.range.first, g.range.last + 1, g.value, "strong")
        }

        // 10.2b 医疗落款（含冒号被吃掉连写的情况）：「主治医师：张伟」「住院医师李静」。
        //  与 Windows 端 pdfmask.py 10.2b 同构。
        for (m in T.RE_NAME_MEDIC.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isNotEmpty()) addName(g.range.first, g.range.last + 1, g.value, "weak")
        }

        // 10.4 英文角色/标签后接中文姓名（中英混排合同；tenant 王五 / Landlord: 王五）
        for (m in T.RE_HAN_AFTER_EN_ROLE.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isNotEmpty() && g.value !in T.NAME_STOP) {
                addName(g.range.first, g.range.last + 1, g.value, "strong")
            }
        }

        // 10.3 对话称呼：「王建国，你新手机号是」——聊天截图里句首姓名没有角色词，
        //     后面紧跟「，你/您/请/麻烦/帮」是最典型的当面称呼。姓名从逗号往左按姓氏表取。
        //     与 Windows 端 pdfmask.py 10.3 同构。
        for (m in T.RE_DIALOG_CALL.findAll(text)) {
            var got = nameLeftOf(text, m.range.first, 4)
            if (got != null && got.third.length == 4 && got.third.substring(0, 2) !in T.COMPOUND_SURNAME) {
                // 单字粘在姓名前面（「李」+「王建国，你…」）会把 4 字串当单姓姓名；
                // 退回 3 字取右对齐的真名。
                got = nameLeftOf(text, m.range.first, 3)
            }
            if (got != null) addName(got.first, got.second, got.third, "strong")
        }

        // 11a. 纯叙述文本里的姓名（走 addName 统一算 rectFull，否则勾「姓氏也打码」
        // 时这些条目 rectFull 为空，永远只遮名——同一文档一半全遮一半只遮名）
        for ((s, e, cand) in scanNamesProse(text, skipPrefix, prevTail, nextHead)) {
            val keep = nameKeep(cand)
            if (cand.length - keep < 1) continue
            addName(s, e, cand)
        }
        // 11b. 老规则的动词白名单兜底（末字/黑名单判断统一在 nameOk 里）
        for (m in T.RE_NAME_BARE.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isEmpty()) continue
            addName(g.range.first, g.range.last + 1, g.value)
        }
        // 「中文名/大写拼音」：标签与值分处两行时，中文名 + 斜杠 + 大写拼音兜底
        for (m in Regex("""(?<![\u4e00-\u9fa5])([\u4e00-\u9fa5]{2,4})\s*[/／]\s*[A-Z][A-Za-z]{2,}""").findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value !in T.NAME_STOP && nameOk(g.value, "weak")) {
                addName(g.range.first, g.range.last + 1, g.value, "weak")
            }
        }

        // 11c. 住址尾部兜底：「…某省某市住址」被认成「…住小工」这类，
        // 省名整段糊掉，省市级规则全部落空，住址就一位都不打。同行已经确认
        // 有姓名时，「住」字之后到行末整段都当住址遮掉——字符框是按整段宽度
        // 铺的，即使只认出两三个字，覆盖范围也是整段，真正的「某省某市」
        // 跟着被盖住。排除「居住」这种复合词，避免把正文里的动词当标签。
        if (found.any { it.type == Kind.NAME } && found.none { it.type == Kind.ADDRESS }) {
            val i = text.indexOf('住')
            if (i >= 0 && (i == 0 || text[i - 1] != '居') &&
                text.length - i - 1 in 2..12 &&
                !listOf("住院", "住房", "住宿", "住校", "住户", "住店").any { text.startsWith(it, i) } &&
                !Regex("[：:]").containsMatchIn(text.substring(i))
            ) {
                // 只遮「住」之后的字符段自身，不再从姓名右边界铺到行尾吞掉同行情形。
                val rr = spanRect(chars, i + 1, text.length)
                if (rr != null) {
                    add(
                        Kind.ADDRESS, i + 1, text.length, text.substring(i + 1).trim(), "住址尾部兜底", rr
                    )
                }
            }
        }

        // 12. 人名枚举
        for (m in T.RE_NAME_LIST.findAll(text)) {
            val g = m.groups[1] ?: continue
            val parts = g.value.split("、").toMutableList()
            if (parts.isEmpty()) continue
            val lastP = parts.last()
            if (lastP.length == 3 && lastP[2] in "个人名位两三四五六七八九十多余") {
                parts[parts.size - 1] = lastP.substring(0, 2)
            }
            // 枚举末位后面紧跟动词/虚词（「王欣、龚宇、姚玲共同出席」）：先剥到
            // 最后一个合法汉字姓名长度，否则末位不合法会导致整条枚举被丢弃
            while (parts.last().length > 2 && parts.last().last() in T.NAME_TAIL_STOP) {
                parts[parts.size - 1] = parts.last().dropLast(1)
            }
            fun partOk(w: String): Boolean {
                if (looksName(w)) return true
                return w.length == 2 && w[0] in T.SURNAME_1 && w[1] in "一二三四五六七八九十百千万某"
            }
            while (parts.isNotEmpty() && parts[0].length > 2 && !partOk(parts[0])) {
                parts[0] = parts[0].substring(1)
            }
            val ok = parts.filter { partOk(it) }
            if (ok.size < 2 || ok.size < parts.size) continue
            var pos = g.range.first
            for (p in parts) {
                val idx = text.indexOf(p, pos)
                if (idx >= 0) {
                    addName(idx, idx + p.length, p, if (looksName(p)) "weak" else "strong")
                    pos = idx + p.length
                }
            }
        }

        // 13. 并列人名
        for (m in T.RE_NAME_CONJ.findAll(text)) {
            val a = m.groups[1] ?: continue
            val b = m.groups[2] ?: continue
            if (looksName(a.value) && looksName(b.value)) {
                addName(a.range.first, a.range.last + 1, a.value)
                addName(b.range.first, b.range.last + 1, b.value)
            }
        }

        // 14. 带引入语的人名
        for (m in T.RE_NAME_CTX.findAll(text)) {
            val g = m.groups[1] ?: continue
            val cand = g.value
            if (cand in T.NAME_STOP || !looksName(cand)) continue
            addName(g.range.first, g.range.last + 1, cand)
        }

        // 15. 角色词 + 姓名 + 为/系/担任（强人物槽位）
        for (m in T.RE_NAME_ROLE_AS.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isNotEmpty()) addName(g.range.first, g.range.last + 1, g.value, "strong")
        }

        // 16. 个体工商户字号里的姓名：王强石材、李静建材
        for (m in T.RE_NAME_BIZ.findAll(text)) {
            val g = m.groups[1] ?: continue
            if (g.value.isNotEmpty()) addName(g.range.first, g.range.last + 1, g.value, "weak")
        }

        // 17. 英文实体：电话 / SSN / 驾照号 / 护照 / 银行账号 / 地址 / 机构名
        for (m in T.RE_EN_PHONE.findAll(text)) {
            add(Kind.TEL, m.range.first, m.range.last + 1, m.value, "英文电话")
        }
        for (m in T.RE_EN_PHONE_TOLL.findAll(text)) {
            add(Kind.TEL, m.range.first, m.range.last + 1, m.value, "英文免费电话")
        }
        for (m in T.RE_EN_PHONE_INTL.findAll(text)) {
            add(Kind.TEL, m.range.first, m.range.last + 1, m.value, "英文国际电话")
        }
        for (m in T.RE_EN_SSN.findAll(text)) {
            add(Kind.IDCARD, m.range.first, m.range.last + 1, m.value, "英文社保号SSN")
        }
        for (m in T.RE_EN_SSN_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.IDCARD, g.range.first, g.range.last + 1, g.value, "英文社保号SSN")
        }
        for (m in T.RE_EN_DL.findAll(text)) {
            add(Kind.IDCARD, m.range.first, m.range.last + 1, m.value, "英文驾照号")
        }
        for (m in T.RE_EN_DL_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.IDCARD, g.range.first, g.range.last + 1, g.value, "英文驾照号")
        }
        for (m in T.RE_EN_PASSPORT.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.IDCARD, g.range.first, g.range.last + 1, g.value, "英文护照号")
        }
        for (m in T.RE_PASSPORT_CN.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.IDCARD, g.range.first, g.range.last + 1, g.value, "标签:护照号")
        }
        for (m in T.RE_PERMIT_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.IDCARD, g.range.first, g.range.last + 1, g.value, "标签:港澳通行证")
        }
        for (m in T.RE_EN_MRZ.findAll(text)) {
            add(Kind.IDCARD, m.range.first, m.range.last + 1, m.value, "护照机读码MRZ")
        }
        for (m in T.RE_EN_BANK_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.BANKCARD, g.range.first, g.range.last + 1, g.value, "英文银行账号")
        }
        for (m in T.RE_EN_ADDR_LABEL.findAll(text)) {
            val g = m.groups[1] ?: continue
            val seg = g.value.trimEnd('，', ',', '.', ';', '；', ' ')
            // 公司收件/货运地址（Ship to: Example Company Ltd., ...）是公司地址而非住宅个人地址，跳过
            if (Regex("""(?i)\b(?:ltd\.?|limited|company|inc\.?|llc|corp\.?|corporation)\b""").containsMatchIn(seg)) continue
            if (seg.replace(Regex("""\s"""), "").length >= 6 && seg.any { it.isDigit() }) {
                add(Kind.ADDRESS, g.range.first, g.range.first + seg.length, seg, "英文地址")
            }
        }
        for (m in T.RE_EN_POBOX.findAll(text)) {
            add(Kind.ADDRESS, m.range.first, m.range.last + 1, m.value, "英文邮政信箱")
        }
        for (m in T.RE_EN_ADDR.findAll(text)) {
            val pre = text.substring(maxOf(0, m.range.first - 50), m.range.first)
            if (Regex("""(?i)(?:ltd\.?|limited|company|inc\.?|llc|corp\.?|corporation|pharmacy)\b[^.;:]{0,30},\s*$""").containsMatchIn(pre)) continue
            add(Kind.ADDRESS, m.range.first, m.range.last + 1, m.value, "英文地址")
        }
        for (m in T.RE_EN_ORG.findAll(text)) {
            val g = m.groups[1] ?: continue
            add(Kind.COMPANY, g.range.first, g.range.last + 1, g.value, "英文机构名")
        }
        // 18. 英文姓名
        for ((s, e, note) in scanEnNames(text)) {
            add(Kind.NAME, s, e, text.substring(s, e).trim(), note)
        }

        return found
    }

    // ---------------------------------------------------------------- 纯段落人名

    /**
     * 从 cut 位置向左取一个姓名（首字必须是姓氏）。
     *
     * 扫描件会把整段标签认烂：「申请人：某姓名」被读成「城区新杨升托」，
     * 标签正则全部失效，姓名整条漏打。但右边的结构锚点极少认错，
     * 所以从锚点向左按姓氏表取人。与桌面端 pdfmask._name_left_of 逐行同构。
     */
    private fun nameLeftOf(text: String, cut: Int, maxLen: Int = 4): Triple<Int, Int, String>? {
        for (k in maxLen downTo 2) {
            val s = cut - k
            if (s < 0) continue
            val cand = text.substring(s, cut)
            if (!cand.all { isHan(it) || it == '·' }) continue
            // 首字也允许走形近字修复表：扫描件把「杨」认成「扬」时，
            // 只认标准姓氏表就会把整条姓名漏掉。右侧锚点已经足够强，
            // 这里放宽首字不会把普通词组认成人名（nameOk 的长度/末字/黑名单一条不放）。
            val firstOk = cand[0] in T.SURNAME_1 ||
                cand[0] in T.SURNAME_OCR_FIX ||
                cand.substring(0, 2) in T.COMPOUND_SURNAME
            if (firstOk && nameOk(cand, "strong")) return Triple(s, cut, cand)
        }
        return null
    }

    private fun scanNamesProse(
        text: String, skipPrefix: Int = 0, prevTail: String = "", nextHead: String = ""
    ): List<Triple<Int, Int, String>> {
        val out = mutableListOf<Triple<Int, Int, String>>()
        val n = text.length
        if (n < 2) return out
        // 票据/公文标题、印章、表头这类行里常把底纹上的字拼成「两字姓名」
        // （第三轮 R01 印章「合同专用章」读出「关月」、R05 银行回单表头读出「单电」）。
        // 这类行正常不会用无标签叙述句写人名（真实姓名都跟「户名/甲方/法定代表人」等
        // 字段走强规则），两字叙述候选一律不要。与 Windows 端 _boiler 同构。
        val boiler = listOf(
            "专用章", "盖章", "银行", "回单", "发票", "收据", "医院",
            "有限", "公司", "委员会", "转账", "存根"
        ).any { it in text }

        fun leftOk(p: Int): Boolean {
            if (p <= 0) return true
            val c = text[p - 1]
            if (!isHan(c)) return true
            if (c in T.LEFT_HARD || c in T.LEFT_SOFT_CHARS) return true
            if (p >= 2 && text.substring(p - 2, p) in T.LEFT_SOFT_WORDS) return true
            return false
        }

        fun rightOk(q: Int): Boolean {
            if (q >= n) return true
            val c = text[q]
            // 斜杠两侧是「两项并列」：检验报告单的「谷草/谷丙」首字是姓氏、
            // 次字是名用字，不挡掉就会把「草」当人名糊掉（与 Windows 端同构）
            if (c in T.NAME_RIGHT_BAD) return false
            if (!isHan(c)) return true
            return c in T.RIGHT_PRED
        }

        var p = 0
        while (p < n - 1) {
            if (p < skipPrefix) {
                p = skipPrefix
                continue
            }
            val ch = text[p]
            if (!isHan(ch) || ch.toString() in T.NAME_STOP) {
                p++
                continue
            }
            val sur = mutableListOf<Int>()
            if (p + 1 < n && text.substring(p, p + 2) in T.COMPOUND_SURNAME) sur.add(2)
            if (ch in T.SURNAME_1) sur.add(1)
            if (sur.isEmpty() || !leftOk(p)) {
                p++
                continue
            }
            var hit: Triple<Int, Int, String>? = null
            outer@ for (k in sur) {
                for (g in intArrayOf(2, 1)) {
                    val q = p + k + g
                    if (q > n) continue
                    val given = text.substring(p + k, q)
                    if (given.isEmpty() || given.any {
                            it !in T.GIVEN_CHARS && !(it == '某' && given.length == 2)
                        }) continue
                    if (!rightOk(q)) continue
                    val cand = text.substring(p, q)
                    if (cand.length == 2 && boiler) continue
                    if (!nameOk(cand, "weak")) continue
                    if (!nameContextOk(text, p, q, cand, prevTail, nextHead)) continue
                    hit = Triple(p, q, cand)
                    break@outer
                }
            }
            if (hit != null) {
                out.add(hit)
                p = hit.second
            } else {
                p++
            }
        }
        return out
    }

    // ---------------------------------------------------------------- 性别列

    /**
     * 表格里「性别」那一列通常只写一个「男」或「女」，前后都是空白，没有标签也没有逗号。
     * 只要本页出现过「性别」表头，就把页内这种独立成格的男/女都按性别处理。
     * （正文里的「男同学」「女装」不会被波及，因为它们前后不是空白。）
     */
    private fun scanGenderByHeader(page: PageText): List<Finding> {
        if (page.lines.none { it.text.contains("性别") }) return emptyList()
        val out = mutableListOf<Finding>()
        val soft = "，,。、；;：:|｜（）()／/"
        for (line in page.lines) {
            val t = line.text
            for (i in t.indices) {
                val c = t[i]
                if (c != '男' && c != '女') continue
                val prev = if (i > 0) t[i - 1] else ' '
                val next = if (i + 1 < t.length) t[i + 1] else ' '
                val okPrev = prev.isWhitespace() || prev in soft
                val okNext = next.isWhitespace() || next in soft
                if (!okPrev || !okNext) continue
                val r = spanRect(line.chars, i, i + 1) ?: continue
                out.add(Finding(page.index, Kind.GENDER, c.toString(), r, "性别列"))
            }
        }
        return out
    }

    // ---------------------------------------------------------------- 跨行号码 / 地址

    /**
     * 折行补全：扫描件的长信息几乎都会在页边断开。
     *
     * - 地址：「…某道路前半段 / 某住址后半段」
     * - 银行卡：「…账号62170038 / 12045691285,余额…」（两段都不足 16 位）
     * - 手机号：「…绑定手机号159103748 / 26,名下车辆…」（断在倒数两位）
     *
     * 单行看它们都不成立，正则全都不认，于是整条原样留在页面上。
     * 只在「本行顶到行尾、下行接着写」时拼接，并且拼完整后要过形态校验。
     */
    private val RE_GLUED_PHONE = Regex("""(?<![0-9])(1[3-9][0-9][\- ][0-9]{4}[\- ][0-9]{4})(?=[0-9]{15,})""")
    private val RE_DATE_GLUED_PHONE = Regex("""([0-9]{4}[-/.][0-9]{1,2}[-/.][0-9]{1,2})(1[3-9][0-9]{9})""")

    private fun scanNumberAcrossLines(page: PageText): List<Finding> {
        val out = mutableListOf<Finding>()
        for (i in 0 until page.lines.size - 1) {
            val cur = page.lines[i]
            val nxt = page.lines[i + 1]
            val t1 = cur.text
            val t2 = nxt.text.trimStart()
            if (t1.isBlank() || t2.isBlank()) continue
            val here = scanLine(cur, page.index)

            // 1) 地址续行
            val tailAddr = here.filter { it.type == Kind.ADDRESS }.maxByOrNull { it.text.length }
            if (tailAddr != null && t1.trimEnd().endsWith(tailAddr.text.trim()) &&
                tailAddr.text.trim().length >= 4
            ) {
                if (Regex(
                    """^(?:户口地址|户籍地址|现住址|家庭住址|通讯地址|联系地址|邮寄地址|单位地址|住址|地址|邮编|邮政编码|联系电话|手机|电话号码|性别|身份证号|身份证号码|证件号码|工作单位|出生日期)"""
                ).containsMatchIn(t2)) continue
                var end = 0
                while (end < t2.length && end < 40 && t2[end] !in ADDR_CONT_STOP) end++
                val seg = t2.substring(0, end)
                // 行首是行政层级字（市/区/县…）时也算续行：「住示例省示例 /
                // 市城区示例北路…」这种从中间切开的写法，旧判据整条拒掉。
                // 统一走 addrWrapHead：既接受「市示例区示例北路429」，
                // 也拒绝「市场监督管理局」这类只是以行政区字开头的普通词。
                if (end >= 2 && addrWrapHead(t2) != null) {
                    spanRectContig(nxt.chars, 0, end)?.let { (r, n) ->
                        out.add(Finding(page.index, Kind.ADDRESS, seg.substring(0, n).trim(), r, "跨行承接"))
                    }
                    continue
                }
            }

            // 1b) 地址前半截没有门牌号、后半截从行政层级中段开始（如
            //     「…，住示例省示例」+「城区示例北路429-2-4-11」）。
            //     前半截单行规则不认，也就不会触发上面的续行分支，整条住址会漏。
            //     scanNumberAcrossLines 对文字层与 OCR 行都跑（不分来源），
            //     这里同样不挑行来源，两端行为保持一致。
            val tailStart = addrWrapTail(t1)
            if (tailStart != null) {
                val seg2 = addrWrapHead(t2)
                if (seg2 != null) {
                    val head = t1.substring(tailStart).trim()
                    if (ADDR_FEATURE.containsMatchIn(head)) {
                        spanRectContig(cur.chars, tailStart, t1.length)?.let { (r1, n1) ->
                            out.add(Finding(page.index, Kind.ADDRESS,
                                t1.substring(tailStart, tailStart + n1).trim(), r1, "跨行前半"))
                        }
                        spanRectContig(nxt.chars, 0, seg2.length)?.let { (r2, n2) ->
                            out.add(Finding(page.index, Kind.ADDRESS,
                                seg2.substring(0, n2).trim(), r2, "跨行承接"))
                        }
                    }
                }
            }

            // 1b2) 英文地址续行：本行英文地址顶到行尾，下一行是「City, ST ZIP」或 Suite 开头
            val enTailAddr = here.filter { it.type == Kind.ADDRESS }
                .maxByOrNull { it.text.length }
            if (enTailAddr != null && t1.trimEnd().endsWith(enTailAddr.text.trim()) &&
                enTailAddr.text.trim().length >= 6
            ) {
                val m2 = Regex(
                    """^([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)?,?\s+[A-Z]{2}\s+\d{5}(?:-\d{4})?""" +
                        """|(?:Suite|Ste|Apt|Unit|Floor|Fl|Building|Bldg)\.?\s*[A-Za-z0-9\-]+""" +
                        """(?:,\s*[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){0,2})?(?:,?\s*[A-Z]{2}\s+\d{5}(?:-\d{4})?)?)"""
                ).find(t2)
                if (m2 != null) {
                    val g2 = m2.groups[1]!!
                    spanRectContig(nxt.chars, g2.range.first, g2.range.last + 1)?.let { (r, n) ->
                        out.add(Finding(page.index, Kind.ADDRESS,
                            g2.value.substring(0, n).trim(), r, "跨行承接"))
                    }
                    continue
                }
            }

            // 1c) 联系电话标签折行（与桌面端 _phone_label_wrap 同构）：
            //     上一行以「联系电话：」或「联系电话：1」收尾，下一行以数字开头。
            //     长行在页边被截断，11 位号码被拆成「1」+「3700137000」，
            //     两段单看都不是手机号；强标签在、拼起来 9~13 位就把两段都盖掉。
            val lp = Regex("""(?:联系电话|联系方式|手机号码|手机号|电\s*话|手\s*机|Tel|TEL)\s*[:：]?\s*([0-9][0-9\-\s]{0,4})?\s*[:：]?\s*$""")
                .find(t1.trimEnd())
            if (lp != null) {
                val nb = Regex("""^([0-9][0-9\-\s]{3,14})""").find(t2)
                if (nb != null) {
                    val gb = nb.groups[1]!!
                    val btxt = gb.value.trimEnd()
                    val ga = lp.groups[1]
                    val aDigits = ga?.value?.filter { it.isDigit() } ?: ""
                    val bDigits = btxt.filter { it.isDigit() }
                    if (aDigits.length + bDigits.length in 9..13) {
                        if (ga != null) {
                            val aRaw = ga.value.trimEnd()
                            if (aRaw.isNotEmpty()) {
                                spanRect(cur.chars, ga.range.first, ga.range.first + aRaw.length)?.let {
                                    out.add(Finding(page.index, Kind.PHONE, aRaw, it, "跨行拼接"))
                                }
                            }
                        }
                        val lead2 = nxt.text.length - nxt.text.trimStart().length
                        spanRect(nxt.chars, lead2, lead2 + btxt.length)?.let {
                            out.add(Finding(page.index, Kind.PHONE, btxt, it, "跨行拼接"))
                        }
                        continue
                    }
                }
            }

            // 2) 号码跨行：本行末尾的数字串顶到行尾，下一行以数字开头
            val run = T.RE_NUM_RUN.findAll(t1).lastOrNull() ?: continue
            if (t1.substring(run.range.last + 1).trim(' ', '，', ',', '。', '；', ';', '：', ':', '、').isNotEmpty()) continue
            val a = run.value.filter { it.isDigit() }
            if (a.length !in 6..14) continue
            val mb = Regex("""^[0-9][0-9 ]{2,}[0-9]""").find(t2) ?: continue
            val b = mb.value.filter { it.isDigit() }
            if (b.length !in 2..13) continue
            val whole = a + b
            val near = t1.takeLast(30) + t2.take(6)

            // 2a) 手机号：拼起来必须是合法 11 位号码
            if (whole.length == 11 && Regex("""^1[3-9][0-9]{9}$""").matches(whole) &&
                T.PHONE_CONTEXT.containsMatchIn(near)
            ) {
                spanRect(cur.chars, run.range.first, run.range.last + 1)?.let {
                    out.add(Finding(page.index, Kind.PHONE, run.value, it, "跨行拼接"))
                }
                spanRect(nxt.chars, 0, mb.range.last + 1)?.let {
                    out.add(Finding(page.index, Kind.PHONE, mb.value, it, "跨行拼接"))
                }
                continue
            }

            // 2b) 银行卡：拼起来 16~19 位；过不了 Luhn 时要求上下文有账户字样
            if (whole.length in 16..19 && whole.toSet().size >= 5 &&
                (luhnOk(whole) || T.BANK_CONTEXT.containsMatchIn(near))
            ) {
                spanRect(cur.chars, run.range.first, run.range.last + 1)?.let {
                    out.add(Finding(page.index, Kind.BANKCARD, run.value, it, "跨行拼接"))
                }
                spanRect(nxt.chars, 0, mb.range.last + 1)?.let {
                    out.add(Finding(page.index, Kind.BANKCARD, mb.value, it, "跨行拼接"))
                }
            }
        }
        return out
    }

    private val ADDR_CONT_STOP = "，,。；;：:！？!?"
    private val ADDR_FEATURE = Regex("""省|市|区|县|旗|路|街|道|巷|镇|乡|村""")
    private val ADDR_CONT_HINT = Regex(
        """(?:[0-9０-９]{1,5}\s*[号室楼座栋幢院]|小区|广场|花园|大厦|公寓|写字楼|单元|胡同|大道|商厦|新村|苑)"""
    )

    // 地址前半截的锚点与后半截形态，与桌面端 pdfmask._ADDR_WRAP_* 同构。
    // 扫描件常写成「…，住示例省示例」折到下一行「市示例区示例北路…」，
    // 前半截没有门牌、后半截从行政层级中段开始，单行规则都不认，整条住址会漏。
    private val ADDR_TAIL_ANCHOR = Regex(
        """(?:家庭住址|现住址|通讯地址|联系地址|单位地址|邮寄地址|收货地址|户籍地址|注册地址|办公地址|居住地址|居住于|居住地|住址|地址|家住|住在|现住|居住在|位于|住)"""
    )
    private val ADDR_HEAD_STREET = Regex(
        """(?:路|街|道|巷|胡同|大道|大街)[\u4e00-\u9fa5A-Za-z0-9]{0,12}[0-9]|[0-9]{1,5}\s*[号室楼座栋幢院]|小区|广场|花园|大厦|公寓|单元|新村|苑"""
    )
    private val ADDR_HEAD_BAD = Regex(
        """(?:公司|委员会|酒店|宾馆|银行|事务所|法院|检察院|管理局|学校|医院|政府|中心|有限)"""
    )

    /** 本行末尾是否是一截被折行截断的地址；返回地址的起始下标。 */
    private fun addrWrapTail(text: String): Int? {
        val t = text.trimEnd()
        if (t.length < 4) return null
        val m = ADDR_TAIL_ANCHOR.findAll(t).lastOrNull() ?: return null
        var s = m.range.last + 1
        while (s < t.length && t[s] in " :：·，,、") s++
        if (s <= m.range.first) return null
        val seg = t.substring(s)
        if (seg.length !in 4..40) return null
        if (seg[0] in T.ADDR_VALUE_BAD_START) return null
        if (!T.ADDR_VALUE_HINT.containsMatchIn(seg)) return null
        if (!Regex("省|市|区|县|旗|路|街|道|巷|镇|乡|村").containsMatchIn(seg)) return null
        return s
    }

    /** 下一行开头是否是地址承接段；是则返回该段文字。 */
    private fun addrWrapHead(nextText: String): String? {
        val t = nextText.trimStart()
        if (t.length < 3) return null
        if (Regex(
            """^(?:户口地址|户籍地址|现住址|家庭住址|通讯地址|联系地址|邮寄地址|单位地址|住址|地址|邮编|邮政编码|联系电话|手机|电话号码|性别|身份证号|身份证号码|证件号码|工作单位|出生日期)"""
        ).containsMatchIn(t)) return null
        var end = 0
        while (end < t.length && end < 40 && t[end] !in ADDR_CONT_STOP) end++
        val seg = t.substring(0, end).trim()
        if (seg.length < 3 || ADDR_HEAD_BAD.containsMatchIn(seg)) return null
        if (seg[0] in "市区县镇乡村街路巷号") {
            if (!Regex("[区县旗镇乡村路街道巷号室楼]").containsMatchIn(seg.substring(1))) return null
            return seg
        }
        if (ADDR_HEAD_STREET.containsMatchIn(seg)) return seg
        return null
    }

    // ---------------------------------------------------------------- 跨行出生

    private fun scanBirthAcrossLines(page: PageText): List<Finding> {
        val out = mutableListOf<Finding>()
        val reHead = Regex("""^\s*([0-9]{1,2}\s*日?\s*(?:出生|生(?!\s*效|产|育|成|还|活)))""")
        val reTailDate = Regex("""((?:19|20)?[0-9]{2}\s*[年\-/\.]\s*[0-9]{1,2}\s*[月\-/\.]?)$""")
        val reLabelEnd = Regex("""(?:出生日期|出生年月日|出生年月|生日|生\s*日|出\s*生\s*日\s*期|DOB)\s*[:：]?\s*$""", RegexOption.IGNORE_CASE)
        val reWholeDate = Regex("""^\s*($DATE_BODY)\s*$""")
        for (i in 0 until page.lines.size - 1) {
            val line1 = page.lines[i]
            val line2 = page.lines[i + 1]
            val t1 = line1.text
            val t2raw = line2.text
            val t2 = t2raw.trimStart()
            val body = t1.trimEnd()
            // 标签在上一行末尾（「出生日期：」），下一行整行是日期值
            if (reLabelEnd.containsMatchIn(body)) {
                val m0 = reWholeDate.find(t2raw)
                if (m0 != null) {
                    val g0 = m0.groups[1]
                    if (g0 != null) {
                        val rr = spanRect(line2.chars, g0.range.first, g0.range.last + 1)
                        if (rr != null) {
                            out.add(Finding(page.index, Kind.BIRTH, g0.value, rr, "跨行:标签值分行"))
                            continue
                        }
                    }
                }
            }
            // 第一种：日期完整、出生词被换行拆开（「…日」+「出生，」）
            if (t2.startsWith("生") || t2.startsWith("出生")) {
                val m = RE_BIRTH_ACROSS.find(body)
                if (m != null) {
                    val g = m.groups[1]
                    if (g != null && g.value.isNotEmpty()) {
                        spanRect(line1.chars, g.range.first, g.range.last + 1)?.let {
                            out.add(Finding(page.index, Kind.BIRTH, g.value, it, "跨行:出生"))
                        }
                    }
                    continue
                }
            }
            // 第二种：日期自己被折行拆开（「…1983年8月」+「10日生」）。
            // 旧规则要求日期完整，窄栏表格里的生日会整条漏掉。
            val mb = reHead.find(t2raw) ?: continue
            val md = reTailDate.find(body) ?: continue
            if (!md.value.contains("年")) continue
            val g1 = md.groups[1] ?: continue
            val g2 = mb.groups[1] ?: continue
            val r1 = spanRect(line1.chars, g1.range.first, g1.range.last + 1) ?: continue
            val r2 = spanRect(line2.chars, g2.range.first, g2.range.last + 1) ?: continue
            out.add(Finding(page.index, Kind.BIRTH, g1.value, r1, "跨行:日期前半"))
            out.add(Finding(page.index, Kind.BIRTH, g2.value, r2, "跨行:日期后半"))
        }
        return out
    }

    // ---------------------------------------------------------------- 同名扩散

    private fun spreadConfirmedNames(pages: List<PageText>, findings: List<Finding>): List<Finding> {
        val names = LinkedHashSet<String>()
        for (f in findings) {
            if (f.type == Kind.NAME && f.text.isNotEmpty()) names.add(f.text)
        }
        if (names.isEmpty()) return findings
        val extra = mutableListOf<Finding>()
        val soft = "的是了和与跟由对把被让给从在、，。；："
        for (p in pages) {
            for (line in p.lines) {
                val text = line.text
                for (nm in names) {
                    val nmAscii = nm.all { it in 'a'..'z' || it in 'A'..'Z' }
                    if (nmAscii && nm.length < 3) continue
                    var start = 0
                    while (true) {
                        val i = text.indexOf(nm, start)
                        if (i < 0) break
                        start = i + 1
                        val before = if (i > 0) text[i - 1] else null
                        val after = if (i + nm.length < text.length) text[i + nm.length] else null
                        if (nmAscii && ((before != null && before in '0'..'9' || before != null && before in 'a'..'z' || before != null && before in 'A'..'Z') ||
                                (after != null && after in '0'..'9' || after != null && after in 'a'..'z' || after != null && after in 'A'..'Z'))) continue
                        if (!nameContextOk(text, i, i + nm.length, nm)) continue
                        val leftOk = before == null || !isHan(before) || before in soft
                        val rightOk = after == null || !isHan(after) || after in soft
                        if (!(leftOk || rightOk)) continue
                        val keep = nameKeep(nm)
                        // 与识别期共用同一套边界函数（OCR 末字窄框补偿 + 下一字 x0 硬上限）
                        val r = nameRect(line.chars, i, i + nm.length, keep, line.ocr) ?: continue
                        var fullR = spanRect(line.chars, i, i + nm.length)
                        if (fullR != null && keep > 0) {
                            val sr = spanRect(line.chars, i, i + keep)
                            if (sr != null) fullR = Rect(
                                minOf(fullR.x0, sr.x0), minOf(fullR.y0, sr.y0),
                                maxOf(fullR.x1, sr.x1), maxOf(fullR.y1, sr.y1)
                            )
                        }
                        val note = if (keep == 0 && nm.all { it == '某' }) "同名扩散:" + nm
                        else "同名扩散:" + nm.substring(0, keep)
                        val nf = Finding(p.index, Kind.NAME, nm, r, note)
                        nf.rectFull = fullR
                        extra.add(nf)
                    }
                }
            }
        }
        return findings + extra
    }

    // ---------------------------------------------------------------- 疑似人名

    private fun scanNamesSuspect(pages: List<PageText>, findings: List<Finding>): List<Finding> {
        val taken = HashSet<String>()
        for (f in findings) if (f.type == Kind.NAME) taken.add(f.text)

        val cand = LinkedHashMap<String, MutableList<Triple<Int, Rect, Rect?>>>()
        for (p in pages) {
            for (line in p.lines) {
                val text = line.text
                val n = text.length
                var i = 0
                while (i < n - 1) {
                    val ch = text[i]
                    if (!isHan(ch)) {
                        i++
                        continue
                    }
                    if (i > 0) {
                        val prev = text[i - 1]
                        if (isHan(prev) && prev !in T.LEFT_HARD && prev !in T.LEFT_SOFT_CHARS) {
                            i++
                            continue
                        }
                    }
                    var sur = 0
                    if (i + 1 < n && text.substring(i, i + 2) in T.COMPOUND_SURNAME) sur = 2
                    else if (ch in T.SURNAME_1) sur = 1
                    if (sur == 0) {
                        i++
                        continue
                    }
                    var hit: Triple<Int, Int, String>? = null
                    for (g in intArrayOf(2, 1)) {
                        val q = i + sur + g
                        if (q > n) continue
                        val given = text.substring(i + sur, q)
                        if (given.isEmpty() || given.any { it !in T.GIVEN_CHARS }) continue
                        val full = text.substring(i, q)
                        if (!nameOk(full, "weak")) continue
                        if (!nameContextOk(text, i, q, full)) continue
                        if (full in taken) {
                            hit = Triple(i, q, full)
                            break
                        }
                        if (q < n) {
                            val nxt = text[q]
                            if (isHan(nxt) && (nxt in T.GIVEN_CHARS || nxt in T.RIGHT_PRED)) continue
                        }
                        hit = Triple(i, q, full)
                        break
                    }
                    if (hit != null) {
                        val r = spanRect(line.chars, hit.first + sur, hit.second)
                        val fullR = spanRect(line.chars, hit.first, hit.second)
                        if (r != null && r.width * r.height > 0.5f) {
                            cand.getOrPut(hit.third) { mutableListOf() }.add(Triple(p.index, r, fullR))
                        }
                        i = hit.second
                    } else {
                        i++
                    }
                }
            }
        }

        val out = mutableListOf<Finding>()
        for ((nm, list) in cand) {
            if (list.size < 2 || nm in taken) continue
            val keep = nameKeep(nm)
            if (nm.length - keep < 1) continue
            for ((pno, r, fullR) in list) {
                val nf = Finding(
                    pno, Kind.NAME, nm, r,
                    "疑似·保留姓氏:" + nm.substring(0, keep), suspect = true
                )
                nf.rectFull = fullR
                out.add(nf)
            }
        }
        return out
    }

    // ---------------------------------------------------------------- 去重

    private fun dedupe(list: List<Finding>): List<Finding> {
        val prio = HashMap<String, Int>()
        Kind.ORDER.forEachIndexed { i, k -> prio[k] = i }
        val sorted = list.sortedWith(
            compareBy<Finding>({ prio[it.type] ?: 99 }, { -it.rect.area })
        )
        val kept = mutableListOf<Finding>()
        for (f in sorted) {
            var dup = false
            for (k in kept) {
                if (k.page != f.page) continue
                val inter = f.rect.intersect(k.rect) ?: continue
                // 住址是「容器」：电话、邮编、姓名常常落在住址里面。以前按交并面积
                // 判重，页眉「地址:某省某市…电话:…」里电话先入库，整条住址被判成
                // 重复丢掉，地址前八个字原样留着。只在同为住址时判重。
                if (f.type == Kind.ADDRESS && k.type != Kind.ADDRESS) continue
                if (inter.area >= minOf(f.rect.area, k.rect.area) * 0.6f) {
                    dup = true
                    break
                }
            }
            if (!dup) kept.add(f)
        }
        return kept.sortedWith(
            compareBy<Finding>(
                { it.page },
                { Math.round(it.rect.y0 * 10f) },
                { Math.round(it.rect.x0 * 10f) }
            )
        )
    }
}
