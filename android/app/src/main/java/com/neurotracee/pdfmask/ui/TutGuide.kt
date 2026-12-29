package com.neurotracee.pdfmask.ui

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue

/**
 * 教程引导状态（安卓端）：教程卡片通过它告诉真实界面「现在要圈出哪个控件」，
 * 真实界面读到后就在那个控件上画蓝框 + 手形，和桌面端 #tutSpot 一套规则。
 *
 * target 取值：
 *  - 0 不在引导
 *  - 4 上手 1：纸面上圈出的那一处方框（双击取消/恢复）
 *  - 5 上手 2 第 1 下：顶部「像素/模糊」效果胶囊
 *  - 6 上手 2 第 2 下：效果条里的「模糊」圆标
 *  - 7 上手 3：底部翻页条的右箭头 ›
 */
object TutGuide {
    var target by mutableIntStateOf(0)
    /** 上手 1 锁定的那一处识别结果的 id（-1 还没锁定） */
    var findingId by mutableIntStateOf(-1)
    /** 效果条是否已经展开（由 WorkScreen 同步，教程据此把蓝框从胶囊换到目标圆标） */
    var styleBarOpen by mutableStateOf(false)
    /** 上手 2 要点的圆标 key：默认 blur；如果当前本来就是 blur 就换 dots，否则点同款不会触发变化 */
    var stylePick by mutableStateOf("blur")

    fun reset() {
        target = 0
        findingId = -1
        styleBarOpen = false
        stylePick = "blur"
    }
}