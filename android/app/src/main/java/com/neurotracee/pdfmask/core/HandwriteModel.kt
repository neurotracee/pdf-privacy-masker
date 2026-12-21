package com.neurotracee.pdfmask.core

import android.content.Context
import com.neurotracee.pdfmask.AppPrefs
import com.neurotracee.pdfmask.DownloadSource
import java.io.File
import java.io.FileOutputStream
import java.io.InputStream
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest
import java.util.zip.ZipInputStream

/**
 * 可选下载的「手写体增强」模型包（PP-OCRv6_small det+rec，Apache-2.0）。
 *
 * 权重不随 APK 分发：用户点击按钮并确认体积/来源后，从两平台公开 Release
 * 下载 zip（约 24.9 MB），校验 SHA256 后解压到应用私有 filesDir/models 下。
 * 升级覆盖安装不会清除 filesDir，因此模型得以保留。只下载模型，不上传文档。
 */
object HandwriteModel {
    const val SIZE = 26062447L
    const val SHA256 = "f2a142be8d0cd23da22138f5d8f5a9c7806472943d1987dd347a066534a755a7"
    const val LABEL = "PP-OCRv6_small 手写增强模型"
    const val LICENSE = "Apache-2.0"
    // 默认国内优先（Gitee 在前）；实际顺序由 DownloadSource 按语言/地区/时区/IP
    // 归属四维综合判定，与安装包更新器同一套规则，海外环境才把 GitHub 放前面。
    private const val GITEE_URL =
        "https://gitee.com/bio234/pdf-privacy-masker/releases/download/ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
    private const val CNB_URL =
        "https://cnb.cool/neurotracee/pdf-privacy-masker/-/releases/download/ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
    private const val ATOMGIT_URL =
        "https://atomgit.com/neurotracee/pdf-privacy-masker/releases/download/ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
    private const val GITHUB_URL =
        "https://github.com/neurotracee/pdf-privacy-masker/releases/download/ocr-model-ppocrv6-small-20261221/ppocrv6_small_handwrite.zip"
    private val FILES = arrayOf("det.onnx", "rec.onnx", "dict.txt")

    @Volatile var running: Boolean = false
        private set
    @Volatile var done: Long = 0L
        private set
    @Volatile var error: String = ""
        private set
    @Volatile private var started = false

    fun dir(ctx: Context): File = File(File(ctx.filesDir, "models"), "ppocrv6_small")

    fun ready(ctx: Context): Boolean {
        val d = dir(ctx)
        return FILES.all { val f = File(d, it); f.isFile && f.length() > 1024 }
    }

    @Synchronized
    fun start(ctx: Context): Boolean {
        if (ready(ctx) || running) return false
        running = true
        done = 0L
        error = ""
        val app = ctx.applicationContext
        Thread {
            val cache = File(app.cacheDir, "hw_model")
            val tmpZip = File(cache, "ppocrv6_small_handwrite.zip")
            val parent = dir(app).parentFile ?: File(app.filesDir, "models")
            val tmpDir = File(parent, ".hw_extract_tmp")
            try {
                cache.mkdirs()
                parent.mkdirs()
                var ok = false
                var last = ""
                try {
                    DownloadSource.refreshIpIfStale(app)
                } catch (_: Throwable) {
                }
                val urls = DownloadSource.order(
                    app, AppPrefs.updateSource, GITEE_URL, CNB_URL, ATOMGIT_URL, GITHUB_URL
                )
                for (u in urls) {
                    for (attempt in 0 until 2) {
                        try {
                            if (tmpZip.exists()) tmpZip.delete()
                            download(u, tmpZip)
                            ok = true
                            break
                        } catch (t: Throwable) {
                            last = t.message ?: t.javaClass.simpleName
                            if (attempt == 0) Thread.sleep(1500)
                        }
                    }
                    if (ok) break
                }
                if (!ok) throw IllegalStateException("下载失败：$last")
                val got = sha256(tmpZip)
                if (!got.equals(SHA256, ignoreCase = true)) throw IllegalStateException("模型文件校验失败（SHA256 不匹配）")
                if (tmpDir.exists()) tmpDir.deleteRecursively()
                tmpDir.mkdirs()
                ZipInputStream(tmpZip.inputStream().buffered()).use { z ->
                    while (true) {
                        val e = z.nextEntry ?: break
                        val name = e.name
                        if (name in FILES || name == "LICENSE-APACHE-2.0.txt" || name == "NOTICE.txt") {
                            val out = File(tmpDir, File(name).name)
                            FileOutputStream(out).use { o -> z.copyTo(o, 64 * 1024) }
                        }
                    }
                }
                if (!FILES.all { File(tmpDir, it).length() > 1024 }) throw IllegalStateException("模型文件不完整")
                val dst = dir(app)
                if (dst.exists()) dst.deleteRecursively()
                if (!tmpDir.renameTo(dst)) {
                    dst.mkdirs()
                    tmpDir.listFiles()?.forEach { f -> f.copyTo(File(dst, f.name), overwrite = true) }
                    tmpDir.deleteRecursively()
                }
                tmpZip.delete()
                done = SIZE
                error = ""
            } catch (t: Throwable) {
                error = (t.message ?: t.javaClass.simpleName).take(200)
            } finally {
                running = false
            }
        }.apply { isDaemon = true; start() }
        return true
    }

    private fun download(urlStr: String, dst: File) {
        var url = URL(urlStr)
        var conn: HttpURLConnection? = null
        var attempt = 0
        while (attempt < 6) {
            conn = (url.openConnection() as HttpURLConnection)
            conn.connectTimeout = 30000
            conn.readTimeout = 45000
            conn.instanceFollowRedirects = false
            conn.setRequestProperty("User-Agent", "PDFPrivacyMasker/1.4")
            val code = conn.responseCode
            if (code in 300..399) {
                val loc = conn.getHeaderField("Location") ?: break
                conn.disconnect()
                url = URL(url, loc)
                attempt++
                continue
            }
            if (code != 200) {
                val msg = "HTTP $code"
                conn.disconnect()
                throw IllegalStateException(msg)
            }
            break
        }
        val c = conn ?: throw IllegalStateException("网络不可用")
        try {
            val total = c.contentLengthLong.let { if (it > 0) it else SIZE }
            c.inputStream.use { ins ->
                FileOutputStream(dst).use { out ->
                    val buf = ByteArray(64 * 1024)
                    var n = 0L
                    while (true) {
                        val k = ins.read(buf)
                        if (k < 0) break
                        out.write(buf, 0, k)
                        n += k
                        done = n
                    }
                }
            }
            if (dst.length() != SIZE) throw IllegalStateException("下载大小不符（${dst.length()} / $SIZE）")
        } finally {
            c.disconnect()
        }
    }

    private fun sha256(f: File): String {
        val md = MessageDigest.getInstance("SHA-256")
        f.inputStream().use { ins ->
            val buf = ByteArray(1 shl 20)
            while (true) {
                val n = ins.read(buf)
                if (n < 0) break
                md.update(buf, 0, n)
            }
        }
        return md.digest().joinToString("") { "%02x".format(it) }
    }
}
