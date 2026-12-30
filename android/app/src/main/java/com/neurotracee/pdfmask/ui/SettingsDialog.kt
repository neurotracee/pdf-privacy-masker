package com.neurotracee.pdfmask.ui

import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.widget.Toast
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.defaultMinSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Checkbox
import androidx.compose.material3.CheckboxDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Divider
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import com.neurotracee.pdfmask.AppPrefs
import com.neurotracee.pdfmask.BuildConfig
import com.neurotracee.pdfmask.Updater
import com.neurotracee.pdfmask.core.Kind
import com.neurotracee.pdfmask.tr
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

@Composable
fun SettingsDialog(
    onClose: () -> Unit,
    onPickSaveDir: () -> Unit,
    onShowAbout: () -> Unit,
    onShowLogs: () -> Unit,
    onOpenTutorial: () -> Unit = {},
    onOpenSample: () -> Unit = {}
) {
    Dialog(onDismissRequest = onClose) {
        Surface(
            shape = RoundedCornerShape(18.dp),
            color = MaterialTheme.colorScheme.surface
        ) {
            SettingsPanel(onClose, onPickSaveDir, onShowAbout, onShowLogs, onOpenTutorial, onOpenSample)
        }
    }
}

/** 设置面板本体（不含 Dialog 外壳，便于单独渲染） */
@Composable
fun SettingsPanel(
    onClose: () -> Unit,
    onPickSaveDir: () -> Unit,
    onShowAbout: () -> Unit,
    onShowLogs: () -> Unit,
    onOpenTutorial: () -> Unit = {},
    onOpenSample: () -> Unit = {}
) {
    // 内容比早先多了「版本与更新」，按屏高给个上限，常见机型一屏能看全，小屏仍可滚动
    val maxH = (LocalConfiguration.current.screenHeightDp * 0.88f).dp
    Column(
        Modifier
            .heightIn(max = maxH)
            .verticalScroll(rememberScrollState())
            .padding(20.dp)
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                T("设置", "Settings"),
                fontSize = 18.sp,
                fontWeight = FontWeight.Bold,
                color = MaterialTheme.colorScheme.onSurface
            )
            Spacer(Modifier.weight(1f))
            TextButton(onClick = onClose) {
                Text(T("完成", "Done"), fontSize = 13.sp)
            }
        }

        Spacer(Modifier.height(6.dp))
        Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.4f))
        Spacer(Modifier.height(14.dp))

        // ---- 语言 ----
        SectionLabel(T("界面语言", "Language"))
        Spacer(Modifier.height(8.dp))
        Segmented(
            options = listOf("中文" to "zh", "English" to "en"),
            selected = AppPrefs.lang,
            onSelect = { AppPrefs.updateLang(it) }
        )

        Spacer(Modifier.height(18.dp))

        // ---- 主题 ----
        SectionLabel(T("外观", "Appearance"))
        Spacer(Modifier.height(8.dp))
        Segmented(
            options = listOf(
                T("跟随系统", "System") to "system",
                T("浅色", "Light") to "light",
                T("深色", "Dark") to "dark"
            ),
            selected = AppPrefs.themeMode,
            onSelect = { AppPrefs.updateTheme(it) }
        )
        Spacer(Modifier.height(6.dp))
        Text(
            T(
                "选「跟随系统」时，会随手机的深色模式自动切换。",
                "With “System”, the app follows your phone's dark mode."
            ),
            fontSize = 11.5.sp,
            lineHeight = 17.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )

        Spacer(Modifier.height(18.dp))

        // ---- 保存位置 ----
        SectionLabel(T("保存位置", "Save location"))
        Spacer(Modifier.height(8.dp))
        Surface(
            shape = RoundedCornerShape(10.dp),
            color = MaterialTheme.colorScheme.surfaceVariant,
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                Modifier.padding(horizontal = 12.dp, vertical = 10.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Column(Modifier.weight(1f)) {
                    Text(
                        prettyTree(AppPrefs.saveTreeUri)
                            ?: T("未设置（每次都会问你）", "Not set — you'll be asked each time"),
                        fontSize = 13.sp,
                        color = MaterialTheme.colorScheme.onSurface,
                        maxLines = 1
                    )
                    Text(
                        T("打码后的文件存到这里", "Masked PDFs are saved here"),
                        fontSize = 11.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
                Spacer(Modifier.width(8.dp))
                TextButton(onClick = onPickSaveDir) {
                    Text(T("选择", "Choose"), fontSize = 12.5.sp)
                }
            }
        }
        Spacer(Modifier.height(4.dp))
        CheckRow(
            checked = !AppPrefs.noAsk,
            label = T(
                "生成前先问我保存到哪里",
                "Ask me where to save before generating"
            ),
            onCheck = { AppPrefs.updateNoAsk(!it) }
        )
        Text(
            T(
                "取消勾选后，会直接静默保存到上面的文件夹；原 PDF 只读不改。",
                "Unchecked: files go straight to the folder above. The original PDF is never modified."
            ),
            fontSize = 11.sp,
            lineHeight = 16.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(start = 2.dp)
        )

        Spacer(Modifier.height(18.dp))

        // ---- 编辑状态 ----
        SectionLabel(T("编辑状态", "Editing state"))
        Spacer(Modifier.height(8.dp))
        CheckRow(
            checked = AppPrefs.keepLastEdit,
            label = T(
                "同一份文档再次导入时，保留上次的编辑与橡皮擦状态",
                "Keep my last edits and erasures when reopening the same file"
            ),
            onCheck = { AppPrefs.updateKeepLastEdit(it) }
        )
        Text(
            T(
                "默认不勾选：再次导入会从「刚识别完」的干净状态开始。" +
                    "工作界面右上角的「恢复默认」可以随时把擦除、手动框和取消掉的勾选全部复位。",
                "Off by default: reopening starts from a clean, freshly-detected state. " +
                    "Use Reset in the workspace to clear erasures, manual boxes and unchecked items at any time."
            ),
            fontSize = 11.sp,
            lineHeight = 16.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(start = 2.dp)
        )

        Spacer(Modifier.height(18.dp))

        // ---- 版本与更新 ----
        UpdateSection()

        Spacer(Modifier.height(18.dp))
        Divider(color = MaterialTheme.colorScheme.outline.copy(alpha = 0.4f))
        Spacer(Modifier.height(12.dp))
        Surface(
            onClick = onShowLogs,
            shape = RoundedCornerShape(10.dp),
            color = MaterialTheme.colorScheme.surfaceVariant,
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                Modifier.padding(horizontal = 12.dp, vertical = 12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    T("运行日志（查看 / 导出）", "App logs (view / export)"),
                    fontSize = 13.sp,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Spacer(Modifier.weight(1f))
                Text("›", fontSize = 16.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
        Spacer(Modifier.height(8.dp))
        Surface(
            onClick = onOpenTutorial,
            shape = RoundedCornerShape(10.dp),
            color = MaterialTheme.colorScheme.surfaceVariant,
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                Modifier.padding(horizontal = 12.dp, vertical = 12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    T("新手教程与手势（带手形演示）", "Gesture tutorial & gestures"),
                    fontSize = 13.sp,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Spacer(Modifier.weight(1f))
                Text("›", fontSize = 16.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
        Spacer(Modifier.height(8.dp))
        Surface(
            onClick = onOpenSample,
            shape = RoundedCornerShape(10.dp),
            color = MaterialTheme.colorScheme.surfaceVariant,
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                Modifier.padding(horizontal = 12.dp, vertical = 12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    T("打开示例 PDF（两页虚构数据）", "Open sample PDF (2 fictional pages)"),
                    fontSize = 13.sp,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Spacer(Modifier.weight(1f))
                Text("›", fontSize = 16.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
        Spacer(Modifier.height(8.dp))
        Surface(
            onClick = onShowAbout,
            shape = RoundedCornerShape(10.dp),
            color = MaterialTheme.colorScheme.surfaceVariant,
            modifier = Modifier.fillMaxWidth()
        ) {
            Row(
                Modifier.padding(horizontal = 12.dp, vertical = 12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    T("关于与开源信息", "About & license"),
                    fontSize = 13.sp,
                    color = MaterialTheme.colorScheme.onSurface
                )
                Spacer(Modifier.weight(1f))
                Text("›", fontSize = 16.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
        Spacer(Modifier.height(6.dp))
    }
}

/**
 * 两三个选项的分段选择器。
 *
 * 选项文案长短不一时（例如「Gitee（建议中国大陆用户）」）会折成两行，
 * 所以这里统一：按钮等高、文字居中、行高放宽——不会出现一项顶对齐、
 * 一项底对齐的错位。
 */
@Composable
private fun Segmented(options: List<Pair<String, String>>, selected: String, onSelect: (String) -> Unit) {
    Row(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(10.dp))
            .background(MaterialTheme.colorScheme.surfaceVariant)
            .padding(3.dp),
        horizontalArrangement = Arrangement.spacedBy(3.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        options.forEach { (label, key) ->
            val on = key == selected
            Box(
                Modifier
                    .weight(1f)
                    .defaultMinSize(minHeight = 40.dp)
                    .clip(RoundedCornerShape(8.dp))
                    .background(if (on) MaterialTheme.colorScheme.surface else Color.Transparent)
                    .clickable { onSelect(key) }
                    .padding(horizontal = 4.dp, vertical = 8.dp),
                contentAlignment = Alignment.Center
            ) {
                Text(
                    label,
                    fontSize = if (label.length > 10) 12.sp else 13.sp,
                    lineHeight = 16.sp,
                    textAlign = TextAlign.Center,
                    fontWeight = if (on) FontWeight.SemiBold else FontWeight.Normal,
                    color = if (on) MaterialTheme.colorScheme.onSurface
                    else MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
        }
    }
}

/**
 * 竖排单选。文案较长（「Gitee（建议中国大陆用户）」、英文更长）时，
 * 一列放不下会折行，分段按钮又会被挤成两行不等高，所以单独用列表：
 * 每项一行、整行可点，选中的那项带主色边框和圆点。
 */
@Composable
private fun ChoiceList(options: List<Pair<String, String>>, selected: String, onSelect: (String) -> Unit) {
    Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(6.dp)) {
        options.forEach { (label, key) ->
            val on = key == selected
            Surface(
                onClick = { onSelect(key) },
                shape = RoundedCornerShape(10.dp),
                color = if (on) MaterialTheme.colorScheme.primary.copy(alpha = 0.10f)
                else MaterialTheme.colorScheme.surfaceVariant,
                border = if (on) BorderStroke(1.dp, MaterialTheme.colorScheme.primary) else null,
                modifier = Modifier.fillMaxWidth()
            ) {
                Row(
                    Modifier.padding(horizontal = 12.dp, vertical = 11.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    RadioButton(
                        selected = on,
                        onClick = { onSelect(key) },
                        modifier = Modifier.size(20.dp)
                    )
                    Spacer(Modifier.width(10.dp))
                    Text(
                        label,
                        fontSize = 12.5.sp,
                        lineHeight = 17.sp,
                        fontWeight = if (on) FontWeight.SemiBold else FontWeight.Normal,
                        color = if (on) MaterialTheme.colorScheme.primary
                        else MaterialTheme.colorScheme.onSurface
                    )
                }
            }
        }
    }
}

@Composable
private fun CheckRow(checked: Boolean, label: String, onCheck: (Boolean) -> Unit) {
    Row(
        Modifier
            .fillMaxWidth()
            .clickable { onCheck(!checked) }
            .padding(vertical = 2.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Checkbox(
            checked = checked,
            onCheckedChange = { onCheck(it) },
            modifier = Modifier.size(36.dp),
            colors = CheckboxDefaults.colors(
                checkedColor = MaterialTheme.colorScheme.primary,
                uncheckedColor = MaterialTheme.colorScheme.outline
            )
        )
        Spacer(Modifier.width(6.dp))
        Text(label, fontSize = 12.5.sp, color = MaterialTheme.colorScheme.onSurface)
    }
}

/** 把 SAF 的 tree uri 变成能看懂的名字 */
fun prettyTree(uri: String?): String? {
    if (uri.isNullOrBlank()) return null
    val decoded = Uri.decode(uri)
    val seg = decoded.substringAfter("tree/", "").substringAfterLast(":", "")
    val fallback = decoded.substringAfterLast('/')
    val name = seg.ifBlank { fallback }
    return name.ifBlank { null }
}

/**
 * 检查更新：只有手动点一下才会联网，只读 GitHub 上的版本号。
 * 有新版本直接用默认浏览器打开下载；跳不过去就给链接、复制按钮和排查清单。
 */
@Composable
private fun UpdateSection() {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    val current = BuildConfig.VERSION_NAME
    var busy by remember { mutableStateOf(false) }
    var result by remember { mutableStateOf<Updater.Result?>(null) }

    fun openInBrowser(url: String): Boolean = try {
        ctx.startActivity(
            Intent(Intent.ACTION_VIEW, Uri.parse(url))
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        )
        true
    } catch (e: Exception) {
        false
    }

    fun copyLink(url: String) {
        val cm = ctx.getSystemService(Context.CLIPBOARD_SERVICE) as? ClipboardManager
        cm?.setPrimaryClip(ClipData.newPlainText("releases", url))
        Toast.makeText(
            ctx,
            tr("链接已复制，粘到浏览器里打开", "Link copied — paste it into your browser"),
            Toast.LENGTH_SHORT
        ).show()
    }

    // FD 版由 F-Droid 托管更新：不出现自动检查、更新源、检查按钮与下载入口。
    if (BuildConfig.IS_FDROID) {
        FdSettingsBlock(current)
        return
    }

    // ---- 更新检查方式 ----
    SectionLabel(T("更新检查方式", "Update checking"))
    Spacer(Modifier.height(8.dp))
    Segmented(
        options = listOf(
            T("自动检查（启动时）", "Automatic") to "auto",
            T("手动检查", "Manual only") to "manual"
        ),
        selected = if (AppPrefs.autoCheck) "auto" else "manual",
        onSelect = { AppPrefs.updateAutoCheck(it == "auto") }
    )
    Spacer(Modifier.height(6.dp))
    Text(
        T(
            "自动：每次启动在后台静默查一次，没网就不响。手动：只有点下面的「检查更新」才联网。",
            "Automatic: one silent check at every launch, skipped when offline. Manual: only the button below goes online."
        ),
        fontSize = 11.sp,
        lineHeight = 16.sp,
        color = MaterialTheme.colorScheme.onSurfaceVariant
    )

    Spacer(Modifier.height(14.dp))

    // ---- 更新源 ----
    SectionLabel(T("更新源", "Update source"))
    Spacer(Modifier.height(8.dp))
    ChoiceList(
        options = listOf(
            T("自动（按规则）", "Auto (by rules)") to "auto",
            T("Gitee（建议中国大陆用户）", "Gitee (recommended in mainland China)") to "gitee",
            T("CNB", "CNB") to "cnb",
            T("AtomGit", "AtomGit") to "atomgit",
            T("GitHub（海外用户）", "GitHub (outside mainland China)") to "github"
        ),
        selected = AppPrefs.updateSource,
        onSelect = { AppPrefs.updateUpdateSource(it) }
    )
    Spacer(Modifier.height(6.dp))
    Text(
        T(
            "默认「自动」：按系统语言、地区、时区、IP 归属四项综合评分——国内优先 Gitee，明显在海外才优先 GitHub；" +
                "更新检查与下载按 Gitee → CNB → AtomGit → GitHub（海外自动为 GitHub → Gitee → CNB → AtomGit）依次回退。" +
                "也可以强制先用某个源；该源连不上时仍按顺序再试其它源，换源时界面上会说明。",
            "Default “Auto” scores four signals — system language, region, time zone and IP country — Gitee first in " +
                "mainland China and GitHub only when clearly abroad. Checks and downloads fall back in the order " +
                "Gitee → CNB → AtomGit → GitHub (or GitHub → Gitee → CNB → AtomGit when Auto picks GitHub abroad). " +
                "You can also force one source first; if it is unreachable the others are tried in order and the UI says so."
        ),
        fontSize = 11.sp,
        lineHeight = 16.sp,
        color = MaterialTheme.colorScheme.onSurfaceVariant
    )

    Spacer(Modifier.height(14.dp))

    // ---- 更新弹窗里的侧载说明：关掉后可在这里重新打开 ----
    SectionLabel(T("更新弹窗的安装提示", "Sideload hint in update dialog"))
    Spacer(Modifier.height(6.dp))
    Row(
        Modifier.fillMaxWidth(),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Checkbox(
            checked = !AppPrefs.hideInstallHint,
            onCheckedChange = { AppPrefs.updateHideInstallHint(!it) },
            modifier = Modifier.size(34.dp)
        )
        Spacer(Modifier.width(6.dp))
        Column(Modifier.weight(1f)) {
            Text(
                T("提示「开发者身份未验证」的处理方法", "Show the \"unverified developer\" note"),
                fontSize = 12.5.sp,
                color = MaterialTheme.colorScheme.onSurface
            )
            Text(
                T(
                    "取消勾选后更新弹窗不再显示这段说明；想再看时回到这里重新勾上。",
                    "Untick to hide that note in update dialogs; tick again anytime to bring it back."
                ),
                fontSize = 10.5.sp,
                lineHeight = 15.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
    }

    Spacer(Modifier.height(18.dp))

    // ---- 哪些类型要先问我 ----
    SectionLabel(T("哪些类型要先问我", "Ask before masking"))
    Spacer(Modifier.height(6.dp))
    Text(
        T(
            "勾上的类型识别后默认不打码，由你在结果里确认后再打码。年龄、性别排在最前。",
            "Types checked here stay unmasked until you confirm. Age and gender come first."
        ),
        fontSize = 11.5.sp,
        lineHeight = 16.sp,
        color = MaterialTheme.colorScheme.onSurfaceVariant
    )
    Spacer(Modifier.height(8.dp))
    AskTypeChips()
    Spacer(Modifier.height(18.dp))

    SectionLabel(T("版本与更新", "Version & updates"))
    Spacer(Modifier.height(8.dp))
    Row(verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(
                T("当前版本", "Current") + " v" + current,
                fontSize = 13.sp,
                color = MaterialTheme.colorScheme.onSurface
            )
            Text(
                T(
                    "查到的更新来自下面的更新源",
                    "Updates come from the source below"
                ),
                fontSize = 11.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        TextButton(
            enabled = !busy,
            onClick = {
                busy = true
                result = null
                scope.launch {
                    val r = withContext(Dispatchers.IO) {
                        Updater.check(current, AppPrefs.updateSource)
                    }
                    result = r
                    busy = false
                }
            }
        ) {
            Text(
                if (busy) T("检查中…", "Checking…") else T("检查更新", "Check"),
                fontSize = 12.5.sp
            )
        }
    }

    if (busy) {
        Row(
            Modifier.padding(top = 8.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            CircularProgressIndicator(Modifier.size(14.dp), strokeWidth = 2.dp)
            Spacer(Modifier.width(8.dp))
            Text(
                T("正在连接更新源…", "Contacting the update source…"),
                fontSize = 11.5.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        return
    }

    val r = result ?: return
    Spacer(Modifier.height(10.dp))
    UpdateResultCard(
        r = r,
        onOpen = { url -> openInBrowser(url) },
        onCopy = { url -> copyLink(url) }
    )
}

/** FD 版的“版本与更新”区：只显示版本信息与 F-Droid 入口，不检查、不下载、不安装。 */
@Composable
private fun FdSettingsBlock(current: String) {
    val ctx = LocalContext.current
    SectionLabel(T("版本与更新", "Version & updates"))
    Spacer(Modifier.height(8.dp))
    Text(
        T("当前版本", "Current") + " v" + current + " · " + T("FD 版", "FD build"),
        fontSize = 13.sp,
        color = MaterialTheme.colorScheme.onSurface
    )
    Spacer(Modifier.height(6.dp))
    Text(
        T(
            "此版本由 F-Droid 构建并签名，更新由 F-Droid 客户端托管。程序不会自动检查外部更新，" +
                "也不会从代码仓库下载或安装 APK；两个渠道签名不同，不能互相覆盖安装。",
            "This build is built and signed by F-Droid, and updates are handled by the F-Droid client. " +
                "The app never checks an external update source or downloads and installs APKs from the " +
                "code repository. The two channels use different signing keys, so they cannot update each other."
        ),
        fontSize = 11.sp,
        lineHeight = 16.sp,
        color = MaterialTheme.colorScheme.onSurfaceVariant
    )
    Spacer(Modifier.height(10.dp))
    TextButton(onClick = { openUrlInBrowser(ctx, BuildConfig.FD_URL) }) {
        Text(T("在 F-Droid 中查看", "View on F-Droid"), fontSize = 12.5.sp)
    }
}

/** 检查结果卡片：最新 / 有新版 / 失败三种形态，独立出来便于单独渲染核对 */
@Composable
internal fun UpdateResultCard(
    r: Updater.Result,
    onOpen: (String) -> Unit,
    onCopy: (String) -> Unit
) {
    val accent = when {
        !r.ok -> Color(0xFFE5484D)
        r.hasUpdate -> MaterialTheme.colorScheme.primary
        else -> Color(0xFF12A150)
    }
    Spacer(Modifier.height(10.dp))
    Surface(
        shape = RoundedCornerShape(10.dp),
        color = accent.copy(alpha = 0.08f),
        modifier = Modifier.fillMaxWidth()
    ) {
        Column(Modifier.padding(12.dp)) {
            Text(
                when {
                    !r.ok -> T("检查失败", "Check failed")
                    r.hasUpdate -> T("发现新版本 v" + r.latest, "New version v" + r.latest)
                    else -> T("已是最新版本", "Already up to date")
                },
                fontSize = 12.5.sp,
                fontWeight = FontWeight.SemiBold,
                color = accent
            )
            Spacer(Modifier.height(3.dp))
            Text(
                when {
                    !r.ok -> r.detail
                    r.hasUpdate -> T(
                        "当前 v" + r.current + "，下面可以直接下载并安装，不用经过浏览器。",
                        "You have v" + r.current + " — download and install right below, no browser needed."
                    )
                    else -> T(
                        "当前 v" + r.current + "，仓库里最新的也是这个版本。",
                        "You have v" + r.current + ", which is already the newest release."
                    )
                },
                fontSize = 11.5.sp,
                lineHeight = 17.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )

            if (r.ok) {
                Spacer(Modifier.height(3.dp))
                SourceNote(r)
            }

            // 有新版时：一行摘要 + 按 Windows / 安卓 分开的详细条目，
            // 和启动时自动检查弹出的窗口用的是同一套组件。
            if (r.hasUpdate) {
                Spacer(Modifier.height(8.dp))
                UpdateNotesBlock(
                    r = r,
                    accent = accent,
                    onOpenPage = { onOpen(r.page) }
                )
                Spacer(Modifier.height(10.dp))
                UpdateActionBlock(
                    r = r,
                    accent = accent,
                    onOpenBrowser = { onOpen(r.url) },
                    onCopyLink = { onCopy(r.url) }
                )
            }

            if (!r.ok) {
                Text(
                    T(
                        "打不开？按顺序看：\n" +
                            "① 网络：是不是开了飞行模式；校园网、公司网常会拦 GitHub。\n" +
                            "② 应用权限：个别安全软件会单独限制本应用的联网，去权限管理里放开。\n" +
                            "③ 更新源：设置 → 更新源，换成另一个源再试一次。\n" +
                            "都不行就点「复制链接」自己粘到发布页。",
                        "Still blocked? Check in order:\n" +
                            "① Network: is airplane mode on? Campus and corporate Wi-Fi often block GitHub.\n" +
                            "② App permission: some security suites restrict this app's network access separately.\n" +
                            "③ Update source: Settings → Update source, try the other one.\n" +
                            "Otherwise tap “Copy link” and open the release page yourself."
                    ),
                    fontSize = 11.sp,
                    lineHeight = 17.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
        }
    }
}

/** 「哪些类型要先问我」的勾选条：年龄、性别排最前，手动框/注释不参与 */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun AskTypeChips() {
    val base = listOf(Kind.AGE, Kind.GENDER) +
        Kind.ORDER.filter { it != Kind.AGE && it != Kind.GENDER && it != Kind.MANUAL && it != Kind.ANNOT }
    FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
        base.forEach { t ->
            val on = AppPrefs.askTypes.contains(t)
            FilterChip(
                selected = on,
                onClick = {
                    val cur = AppPrefs.askTypes
                    AppPrefs.updateAskTypes(if (on) cur - t else cur + t)
                },
                label = {
                    Text(
                        if (AppPrefs.lang == "en") Kind.labelEn(t) else Kind.label(t),
                        fontSize = 11.5.sp
                    )
                }
            )
        }
    }
}
