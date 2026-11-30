package com.malalapps.tipsplitcalculator.ui.components

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ExitToApp
import androidx.compose.material.icons.rounded.Star
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.malalapps.tipsplitcalculator.ui.theme.Brand
import kotlinx.coroutines.delay

@Composable
fun ExitDialog(onDismiss: () -> Unit, onRate: () -> Unit, onExit: () -> Unit) {
    Dialog(onDismissRequest = onDismiss, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        val cs = MaterialTheme.colorScheme
        val enter = remember { Animatable(0.85f) }
        LaunchedEffect(Unit) { enter.animateTo(1f, spring(Spring.DampingRatioMediumBouncy, Spring.StiffnessMediumLow)) }

        Column(
            Modifier
                .padding(horizontal = 28.dp)
                .fillMaxWidth()
                .graphicsLayer { scaleX = enter.value; scaleY = enter.value }
                .clip(RoundedCornerShape(32.dp))
                .background(cs.surface)
        ) {
            // Gradient header with floating logo and twinkling sparkles
            val inf = rememberInfiniteTransition(label = "exit")
            val float by inf.animateFloat(-6f, 6f, infiniteRepeatable(tween(1600, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "f")
            val spin by inf.animateFloat(0f, 360f, infiniteRepeatable(tween(9000, easing = LinearEasing)), label = "s")
            Box(
                Modifier
                    .fillMaxWidth()
                    .height(170.dp)
                    .background(Brand.Hero),
                contentAlignment = Alignment.Center,
            ) {
                Canvas(Modifier.fillMaxSize()) {
                    drawCircle(Color.White.copy(alpha = 0.10f), radius = size.minDimension * 0.62f, center = Offset(size.width * 0.9f, size.height * 0.1f))
                    drawCircle(Color.White.copy(alpha = 0.07f), radius = size.minDimension * 0.4f, center = Offset(size.width * 0.05f, size.height))
                }
                Canvas(Modifier.size(150.dp).rotate(spin)) {
                    val r = size.minDimension / 2
                    for (i in 0 until 8) {
                        val a = Math.toRadians(i * 45.0)
                        drawCircle(
                            Color.White.copy(alpha = if (i % 2 == 0) 0.85f else 0.4f),
                            radius = if (i % 2 == 0) 4f else 2.5f,
                            center = Offset(center.x + (r * kotlin.math.cos(a)).toFloat(), center.y + (r * kotlin.math.sin(a)).toFloat()),
                        )
                    }
                }
                AppLogo(96.dp, Modifier.graphicsLayer { translationY = float.dp.toPx() })
            }

            Column(Modifier.padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                Text("Leaving so soon?", style = MaterialTheme.typography.headlineSmall, color = cs.onSurface)
                Spacer(Modifier.height(8.dp))
                Text(
                    "If Tip & Split made your bills easier, a quick rating helps us keep the app free and ad-free.",
                    textAlign = TextAlign.Center,
                    color = cs.onSurfaceVariant,
                    fontSize = 14.sp,
                    lineHeight = 20.sp,
                )
                Spacer(Modifier.height(16.dp))
                StarRow()
                Spacer(Modifier.height(20.dp))
                GradientButton("Rate Us", Icons.Rounded.Star, Modifier.fillMaxWidth(), brush = Brand.GoldGlowButton) { onRate() }
                Spacer(Modifier.height(12.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    OutlineButton("Cancel", null, Modifier.weight(1f), height = 52.dp) { onDismiss() }
                    OutlineButton(
                        "Exit",
                        Icons.AutoMirrored.Rounded.ExitToApp,
                        Modifier.weight(1f),
                        height = 52.dp,
                        color = cs.error,
                    ) { onExit() }
                }
            }
        }
    }
}

@Composable
private fun StarRow() {
    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
        repeat(5) { i ->
            val s = remember { Animatable(0f) }
            LaunchedEffect(Unit) {
                delay(120L + i * 90L)
                s.animateTo(1f, spring(Spring.DampingRatioHighBouncy, Spring.StiffnessMedium))
            }
            Icon(
                Icons.Rounded.Star,
                null,
                tint = Brand.Gold,
                modifier = Modifier
                    .size(34.dp)
                    .graphicsLayer { scaleX = s.value; scaleY = s.value; rotationZ = (1 - s.value) * -90f },
            )
        }
    }
}
