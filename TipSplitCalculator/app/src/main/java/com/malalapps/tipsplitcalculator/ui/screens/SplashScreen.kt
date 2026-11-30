package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.clipPath
import androidx.compose.ui.graphics.drawscope.clipRect
import androidx.compose.ui.graphics.drawscope.scale
import androidx.compose.ui.graphics.drawscope.translate
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.ui.theme.Mono
import com.malalapps.tipsplitcalculator.ui.theme.Type
import com.malalapps.tipsplitcalculator.ui.theme.Vermilion
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val SPaper = Color(0xFFF6F1E7)
private val SInk = Color(0xFF151413)
private val SShadow = Color(0xFFB8320C)

/**
 * The logo assembles itself: a receipt prints out of a slot, a diagonal cut
 * splits it in two, and two coins drop in to complete the % sign.
 */
@Composable
fun SplashScreen(onFinished: () -> Unit) {
    val finish by rememberUpdatedState(onFinished)
    val slot = remember { Animatable(0f) }
    val print = remember { Animatable(0f) }
    val cut = remember { Animatable(0f) }
    val coinA = remember { Animatable(0f) }
    val coinB = remember { Animatable(0f) }
    val type = remember { Animatable(0f) }
    val caption = remember { Animatable(0f) }

    LaunchedEffect(Unit) {
        slot.animateTo(1f, tween(220, easing = FastOutSlowInEasing))
        print.animateTo(1f, tween(760, easing = LinearEasing))
        launch { cut.animateTo(1f, tween(240, easing = FastOutSlowInEasing)) }
        delay(180)
        launch { coinA.animateTo(1f, spring(Spring.DampingRatioMediumBouncy, Spring.StiffnessMedium)) }
        delay(110)
        launch { coinB.animateTo(1f, spring(Spring.DampingRatioMediumBouncy, Spring.StiffnessMedium)) }
        delay(120)
        type.animateTo(1f, tween(520, easing = LinearEasing))
        caption.animateTo(1f, tween(260))
        delay(420)
        finish()
    }

    Box(Modifier.fillMaxSize().background(Vermilion), contentAlignment = Alignment.Center) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Canvas(Modifier.size(240.dp)) {
                val u = size.width / 108f
                scale(u, u, pivot = Offset.Zero) {
                    drawMark(slot.value, print.value, cut.value, coinA.value, coinB.value)
                }
            }
            Spacer(Modifier.height(8.dp))
            val word = "TIP/SPLIT"
            val n = (type.value * word.length).toInt().coerceIn(0, word.length)
            Text(
                buildAnnotatedString {
                    word.take(n).forEach { ch ->
                        if (ch == '/') withStyle(SpanStyle(color = SPaper)) { append(ch) } else append(ch)
                    }
                    if (type.value in 0.001f..0.999f) withStyle(SpanStyle(color = SInk.copy(alpha = 0.6f))) { append("▌") }
                },
                style = Type.Num.copy(fontFamily = Mono, fontWeight = FontWeight.Bold, fontSize = 34.sp, letterSpacing = 2.sp),
                color = SInk,
            )
            Spacer(Modifier.height(6.dp))
            Text(
                "CALCULATOR",
                style = Type.Label.copy(fontSize = 12.sp, letterSpacing = 6.sp),
                color = SInk.copy(alpha = 0.7f),
                modifier = Modifier.graphicsLayer { alpha = caption.value },
            )
        }
        Text(
            "NO ADS · NO TRACKING",
            style = Type.Label,
            color = SInk.copy(alpha = 0.6f),
            modifier = Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 40.dp)
                .graphicsLayer { alpha = caption.value },
        )
    }
}

// Geometry in a 108×108 grid, shared with the launcher icon.
private fun zigReceipt(dy: Float): Path = Path().apply {
    moveTo(36f, 28f + dy); lineTo(72f, 28f + dy); lineTo(72f, 78f + dy)
    var x = 72f
    repeat(6) { lineTo(x - 3f, 75f + dy); lineTo(x - 6f, 78f + dy); x -= 6f }
    close()
}

private fun DrawScope.drawMark(slot: Float, print: Float, cut: Float, coinA: Float, coinB: Float) {
    val dy = -52f * (1f - print)
    val gap = 2.8f * cut
    val shift = 1.2f * cut
    val left = Path().apply { moveTo(0f, 0f); lineTo(75.2f - gap, 0f); lineTo(32f - gap, 108f); lineTo(0f, 108f); close() }
    val right = Path().apply { moveTo(75.2f + gap, 0f); lineTo(108f, 0f); lineTo(108f, 108f); lineTo(32f + gap, 108f); close() }

    clipRect(top = 27.5f) {
        listOf(left to -shift, right to shift).forEach { (clip, dx) ->
            clipPath(clip) {
                translate(dx, 0f) {
                    translate(2f, 2f) { drawPath(zigReceipt(dy), SShadow) }
                    drawPath(zigReceipt(dy), SPaper)
                    val faint = SInk.copy(alpha = 0.28f)
                    drawRect(faint, Offset(41f, 50f + dy), Size(11f, 2.4f))
                    drawRect(faint, Offset(41f, 55f + dy), Size(8f, 2.4f))
                    drawRect(faint, Offset(58f, 38f + dy), Size(9f, 2.4f))
                    drawRect(faint, Offset(56f, 43f + dy), Size(11f, 2.4f))
                    drawRect(SInk, Offset(41f, 70f + dy), Size(26f, 3.2f))
                    coin(Offset(45f, 39f + dy), coinA)
                    coin(Offset(63f, 61f + dy), coinB)
                }
            }
        }
    }
    // Printer slot
    val w = 46f * slot
    drawRoundRect(SInk, Offset(54f - w / 2, 24.5f), Size(w, 3f), CornerRadius(1.5f))
}

private fun DrawScope.coin(center: Offset, t: Float) {
    if (t <= 0f) return
    val r = 6f * t
    drawCircle(SInk, r, center)
    drawCircle(SPaper, 2.4f * t, center)
}
