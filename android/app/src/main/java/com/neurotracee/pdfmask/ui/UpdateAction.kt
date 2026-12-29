package com.neurotracee.pdfmask.ui

import android.widget.Toast
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLifecycleOwner
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.neurotracee.pdfmask.BuildConfig
import com.neurotracee.pdfmask.Updater
import com.neurotracee.pdfmask.UpdateApk
import com.neurotracee.pdfmask.tr
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import kotlinx.coroutines.launch
import java.io.File

/**
 * 这次结果是从哪个通道读到的。发生自动切换时据实说明一句，
 * 免得用户以为「我明明默认 Gitee，怎么跑去 GitHub 了」。
 */
@Composable
internal fun SourceNote(r: Updater.Result) {
    if (r.channel.isBlank()) return
    val text = when {
        // 限流不是「连不上」：说清楚是接口次数用完了，而且下载照样优先走 Gitee
        r.fallbackFrom.isNotBlank() && r.fallbackWhy == "limited" -> T(
            r.fallbackFrom + " 的接口次数用完了，这次改用 " + r.channel + " 查询；下载仍然优先走 Gitee。",
            r.fallbackFrom + " hit its API rate limit, so " + r.channel +
                " was used to check; the download still prefers Gitee."
        )
        r.fallbackFrom.isNotBlank() -> T(
            r.fallbackFrom + " 这次没连上，已经自动改用 " + r.channel + " 了。",
            r.fallbackFrom + " could not be reached, so " + r.channel + " was used instead."
        )
        else -> T(
            "本次从 " + r.channel + " 读取。",
            "Read from " + r.channel + "."
        )
    }
    Text(
        text,
        fontSize = 10.5.sp,
        lineHeight = 15.sp,
        color = MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.75f)
    )
}

/**
 * 「立即更新」这一块：应用内下载 + 交给系统安装器。
 *
 * 以前是把下载地址扔给浏览器，结果 Gitee 的 APK 附件带着 `application/zip` 的
 * MIME，浏览器就把文件存成 `xxx.apk.zip`，用户点了装不上。现在一律先自己下，
 * 下完核对包名和版本号，再拉起系统安装器；浏览器那条路留着，作为最后的退路。
 *
 * 两个入口（启动时的自动检查、设置里的手动检查）共用这一个组件，
 * 保证两处行为一字不差。
 */
@Composable
internal fun UpdateActionBlock(
    r: Updater.Result,
    accent: Color,
    onOpenBrowser: () -> Unit,
    onCopyLink: () -> Unit,
    onDone: () -> Unit = {}
) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()

    // FD 版没有外部更新通道：不下载、不拉起安装器，只指向 F-Droid 应用页。
    if (BuildConfig.IS_FDROID) {
        FdUpdateNotice(accent)
        return
    }

    var downloading by remember(r) { mutableStateOf(false) }
    var percent by remember(r) { mutableStateOf(0) }
    var needPerm by remember(r) { mutableStateOf(false) }
    var started by remember(r) { mutableStateOf(false) }
    var error by remember(r) { mutableStateOf("") }
    var apk by remember(r) { mutableStateOf<File?>(null) }

    fun begin() {
        downloading = true
        percent = 0
        error = ""
        needPerm = false
        scope.launch {
            val f = UpdateApk.fetchAndInstall(
                ctx = ctx,
                // 候选地址：Gitee 在前，通道原地址在后，逐个试
                urls = r.urls.ifEmpty { listOf(r.url) },
                version = r.latest
            ) { done, total ->
                percent = if (total > 0) ((done * 100) / total).toInt().coerceIn(0, 100) else 0
            }
            apk = f.apk
            downloading = false
            when (val o = f.outcome) {
                is UpdateApk.Outcome.Started -> {
                    started = true
                    onDone()
                }
                is UpdateApk.Outcome.NeedPermission -> needPerm = true
                is UpdateApk.Outcome.Failed -> error = o.reason
            }
        }
    }

    fun resume() {
        val f = apk ?: run { begin(); return }
        when (val o = UpdateApk.retryInstall(ctx, f)) {
            is UpdateApk.Outcome.Started -> {
                started = true
                needPerm = false
                onDone()
            }
            is UpdateApk.Outcome.NeedPermission -> needPerm = true
            is UpdateApk.Outcome.Failed -> error = o.reason
        }
    }

    val lifecycle = LocalLifecycleOwner.current.lifecycle
    DisposableEffect(lifecycle) {
        val obs = LifecycleEventObserver { _, event ->
            // 用户去系统设置开了「安装应用」再回来：不用再点一次「去允许安装」
            if (event == Lifecycle.Event.ON_RESUME && needPerm && UpdateApk.canInstall(ctx)) {
                needPerm = false
            }
        }
        lifecycle.addObserver(obs)
        onDispose { lifecycle.removeObserver(obs) }
    }

    Column(Modifier.fillMaxWidth()) {
        // ---- 状态说明（只在下载中 / 需要权限 / 已拉起安装 / 出错时显示） ----
        if (downloading || needPerm || started || error.isNotBlank()) {
            Text(
                when {
                    downloading -> T(
                        "正在下载 v" + r.latest + "… " + percent + "%（不用离开这个页面，下完直接弹出安装）",
                        "Downloading v" + r.latest + "… " + percent + "% — stay here, the installer opens by itself"
                    )
                    needPerm -> T(
                        "安装包已经下好了，但系统还没允许本应用「安装应用」。点「继续安装」会带你去开那个开关，" +
                            "开完回到这里再点一次就好。",
                        "The file is downloaded, but Android has not allowed this app to install apps yet. " +
                            "“Continue” takes you to that switch; turn it on and tap again when you come back."
                    )
                    started -> T(
                        "已经打开系统安装界面。装完覆盖旧版即可，不用先卸载。",
                        "The system installer is open. Install over the old version — no need to uninstall first."
                    )
                    else -> error
                },
                fontSize = 11.5.sp,
                lineHeight = 18.sp,
                color = if (error.isNotBlank() && !downloading) Color(0xFFE5484D)
                else MaterialTheme.colorScheme.onSurfaceVariant
            )
            Spacer(Modifier.height(8.dp))
        }

        if (downloading) {
            LinearProgressIndicator(
                progress = { percent / 100f },
                modifier = Modifier.fillMaxWidth(),
                color = accent
            )
            Spacer(Modifier.height(8.dp))
        }

        // ---- 底部并排两个大按钮：左「立即更新」，右「或去浏览器下载」 ----
        Row(
            Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            Button(
                enabled = !downloading,
                onClick = {
                    when {
                        // 已经开了「安装应用」就直接装；还没开才带用户去开
                        needPerm && UpdateApk.canInstall(ctx) -> resume()
                        needPerm -> {
                            UpdateApk.openInstallPermission(ctx)
                            Toast.makeText(
                                ctx,
                                tr("打开开关后回到这里点「继续安装」", "Turn it on, then come back and tap “Continue”"),
                                Toast.LENGTH_LONG
                            ).show()
                        }
                        apk != null -> resume()
                        else -> begin()
                    }
                },
                contentPadding = PaddingValues(horizontal = 8.dp, vertical = 0.dp),
                shape = RoundedCornerShape(12.dp),
                colors = ButtonDefaults.buttonColors(containerColor = accent),
                modifier = Modifier.weight(1f).height(42.dp)
            ) {
                Text(
                    when {
                        downloading -> T("下载中 " + percent + "%", "Downloading " + percent + "%")
                        needPerm -> T("继续安装", "Continue")
                        apk != null -> T("继续安装", "Continue")
                        error.isNotBlank() -> T("重试", "Retry")
                        else -> T("立即更新", "Update now")
                    },
                    fontSize = 13.sp,
                    maxLines = 1,
                    softWrap = false,
                    overflow = TextOverflow.Clip,
                    fontWeight = FontWeight.SemiBold
                )
            }
            OutlinedButton(
                enabled = !downloading,
                onClick = onOpenBrowser,
                shape = RoundedCornerShape(12.dp),
                contentPadding = PaddingValues(horizontal = 8.dp, vertical = 0.dp),
                border = BorderStroke(1.dp, accent.copy(alpha = 0.55f)),
                modifier = Modifier.weight(1f).height(42.dp)
            ) {
                Text(
                    T("或去浏览器下载", "Browser download"),
                    fontSize = 13.sp,
                    maxLines = 1,
                    softWrap = false,
                    overflow = TextOverflow.Clip,
                    color = accent
                )
            }
        }

        // ---- 复制链接压成右对齐小字一行（下载目标已合并到上方说明框底行） ----
        Row(
            Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.End,
            verticalAlignment = Alignment.CenterVertically
        ) {
            TextButton(
                onClick = onCopyLink,
                contentPadding = PaddingValues(horizontal = 4.dp, vertical = 0.dp),
                modifier = Modifier.height(22.dp)
            ) {
                Text(T("复制下载链接", "Copy link"), fontSize = 11.sp, maxLines = 1)
            }
        }

        // ---- 走浏览器那条退路的提醒 ----
        if (error.isNotBlank() || started) {
            Text(
                T(
                    "如果改用浏览器下载：Gitee 有时会把文件存成「…apk.zip」，把结尾的 .zip 删掉就能正常安装。",
                    "If you use a browser instead: Gitee sometimes saves the file as “…apk.zip” — delete the " +
                        "trailing .zip and it installs fine."
                ),
                fontSize = 10.5.sp,
                lineHeight = 15.sp,
                fontWeight = FontWeight.Normal,
                color = MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.85f),
                modifier = Modifier.padding(top = 2.dp)
            )
        }
    }
}

/** FD 版唯一的更新说明：只跳 F-Droid 页面，不提供任何下载地址或安装动作。 */
@Composable
private fun FdUpdateNotice(accent: Color) {
    val ctx = LocalContext.current
    Column(Modifier.fillMaxWidth()) {
        Text(
            T(
                "FD 版由 F-Droid 构建与签名，更新由 F-Droid 客户端托管。这里不会从代码仓库下载或安装 APK。",
                "The FD build is built and signed by F-Droid; updates are handled by the F-Droid client. " +
                    "Nothing is downloaded or installed from the code repository here."
            ),
            fontSize = 11.5.sp,
            lineHeight = 18.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
        Spacer(Modifier.height(6.dp))
        TextButton(onClick = { openUrlInBrowser(ctx, BuildConfig.FD_URL) }) {
            Text(T("在 F-Droid 中查看", "View on F-Droid"), fontSize = 12.sp, color = accent)
        }
    }
}
