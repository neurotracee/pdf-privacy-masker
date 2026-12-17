package com.neurotracee.pdfmask.ui

import android.graphics.BitmapFactory
import android.graphics.ImageDecoder
import android.graphics.drawable.BitmapDrawable
import android.graphics.drawable.Drawable
import android.os.Build
import android.view.ViewGroup
import android.widget.ImageView
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import com.neurotracee.pdfmask.ReleaseDigest
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.ByteArrayOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.nio.ByteBuffer

/**
 * 更新说明里的外链图片 / 动图（v1.4.12.5）。
 *
 * 工程里没有引入图片加载库：这里用系统 API 自己拉取并解码——PNG / JPG / WebP
 * 直接显示；GIF 在 Android 9（API 28）以上走 [ImageDecoder]，得到的
 * AnimatedImageDrawable 放进 ImageView 会自己播放动图；更低版本退回第一帧。
 * 最长边压到 1280 像素以内，避免一张大图把更新弹窗撑爆内存。
 * 加载失败只给占位提示（不显示 URL 源码），符合「把源码当文字吐出来」的修复要求。
 */
private object NoteImgCache {
    private val map = object : LinkedHashMap<String, ByteArray>(8, 0.75f, true) {}
    private var total = 0L
    private const val MAX_TOTAL = 12L * 1024 * 1024
    private const val MAX_ONE = 4 * 1024 * 1024

    @Synchronized
    fun get(k: String): ByteArray? = map[k]

    @Synchronized
    fun put(k: String, b: ByteArray) {
        if (b.size > MAX_ONE) return
        map[k] = b
        total += b.size
        while (total > MAX_TOTAL && map.isNotEmpty()) {
            val it = map.entries.iterator()
            val e = it.next()
            it.remove()
            total -= e.value.size
        }
    }
}

private sealed interface ImgState {
    object Loading : ImgState
    class Ok(val drawable: Drawable) : ImgState
    object Failed : ImgState
}

private fun fetchImageBytes(raw: String): ByteArray? {
    NoteImgCache.get(raw)?.let { return it }
    return try {
        var url = URL(raw)
        var hop = 0
        while (hop <= 3) {
            val conn = (url.openConnection() as? HttpURLConnection) ?: return null
            try {
                conn.connectTimeout = 8000
                conn.readTimeout = 12000
                conn.instanceFollowRedirects = false
                conn.setRequestProperty("User-Agent", "PDFPrivacyMasker-Android")
                conn.setRequestProperty("Accept", "image/*,*/*;q=0.8")
                val code = conn.responseCode
                if (code in 300..399) {
                    val loc = conn.getHeaderField("Location") ?: return null
                    url = URL(url, loc)
                    hop++
                    continue
                }
                if (code != 200) return null
                if (conn.contentLength > 4 * 1024 * 1024) return null
                val bos = ByteArrayOutputStream()
                conn.inputStream.use { inp ->
                    val buf = ByteArray(8192)
                    var tot = 0
                    while (true) {
                        val n = inp.read(buf)
                        if (n <= 0) break
                        tot += n
                        if (tot > 4 * 1024 * 1024) return null
                        bos.write(buf, 0, n)
                    }
                }
                val bytes = bos.toByteArray()
                NoteImgCache.put(raw, bytes)
                return bytes
            } finally {
                try {
                    conn.disconnect()
                } catch (_: Throwable) {
                }
            }
        }
        null
    } catch (_: Throwable) {
        null
    }
}

@Suppress("NewApi")
private fun decodeDrawable(bytes: ByteArray): Drawable? {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
        try {
            val src = ImageDecoder.createSource(ByteBuffer.wrap(bytes))
            return ImageDecoder.decodeDrawable(src) { decoder, info, _ ->
                decoder.allocator = ImageDecoder.ALLOCATOR_SOFTWARE
                val w = info.size.width
                val h = info.size.height
                if (w > 1280 || h > 1280) {
                    val s = 1280f / maxOf(w, h)
                    decoder.setTargetSize(
                        (w * s).toInt().coerceAtLeast(1),
                        (h * s).toInt().coerceAtLeast(1)
                    )
                }
            }
        } catch (_: Throwable) {
            // 个别机型/格式走系统解码失败时退回静态位图
        }
    }
    val bmp = BitmapFactory.decodeByteArray(bytes, 0, bytes.size) ?: return null
    return BitmapDrawable(android.content.res.Resources.getSystem(), bmp)
}

@Composable
fun RemoteNoteImage(img: ReleaseDigest.Img) {
    val ctx = LocalContext.current.applicationContext
    var state by remember(img.url) { mutableStateOf<ImgState>(ImgState.Loading) }
    LaunchedEffect(img.url) {
        state = withContext(Dispatchers.IO) {
            val bytes = fetchImageBytes(img.url)
            val d = if (bytes != null) decodeDrawable(bytes) else null
            if (d != null) ImgState.Ok(d) else ImgState.Failed
        }
    }
    Column(
        modifier = Modifier.fillMaxWidth(),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        when (val st = state) {
            is ImgState.Ok -> {
                val d = st.drawable
                AndroidView(
                    modifier = Modifier
                        .fillMaxWidth()
                        .heightIn(max = 220.dp),
                    factory = { c ->
                        ImageView(c).apply {
                            adjustViewBounds = true
                            scaleType = ImageView.ScaleType.FIT_CENTER
                            layoutParams = ViewGroup.LayoutParams(
                                ViewGroup.LayoutParams.MATCH_PARENT,
                                ViewGroup.LayoutParams.WRAP_CONTENT
                            )
                            setImageDrawable(d)
                        }
                    },
                    update = { v -> if (v.drawable !== d) v.setImageDrawable(d) }
                )
            }
            ImgState.Failed -> Surface(
                shape = RoundedCornerShape(8.dp),
                color = MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.5f),
                modifier = Modifier.fillMaxWidth()
            ) {
                Text(
                    T(
                        "图片加载失败，可到 Release 页面查看",
                        "Image failed to load — see the release page"
                    ),
                    Modifier.padding(horizontal = 10.dp, vertical = 8.dp),
                    fontSize = 11.sp,
                    textAlign = TextAlign.Center,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            else -> Surface(
                shape = RoundedCornerShape(8.dp),
                color = MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.35f),
                modifier = Modifier.fillMaxWidth()
            ) {
                Text(
                    T("图片加载中…", "Loading image…"),
                    Modifier.padding(horizontal = 10.dp, vertical = 8.dp),
                    fontSize = 11.sp,
                    textAlign = TextAlign.Center,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
        }
        if (img.alt.isNotBlank()) {
            Text(
                img.alt,
                Modifier.padding(top = 3.dp),
                fontSize = 10.5.sp,
                textAlign = TextAlign.Center,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
    }
}
