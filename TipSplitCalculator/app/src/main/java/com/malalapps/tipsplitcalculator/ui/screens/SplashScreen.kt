package com.malalapps.tipsplitcalculator.ui.screens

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
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Verified
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.ui.components.AppLogo
import com.malalapps.tipsplitcalculator.ui.theme.Brand
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlin.math.cos
import kotlin.math.sin

@Composable
fun SplashScreen(onFinished: () -> Unit) {
    val finish by rememberUpdatedState(onFinished)
    val logoScale = remember { Animatable(0.2f) }
    val logoRotation = remember { Animatable(-30f) }
    val logoAlpha = remember { Animatable(0f) }
    val ringReveal = remember { Animatable(0f) }
    val textReveal = remember { Animatable(0f) }
    val taglineAlpha = remember { Animatable(0f) }
    val progress = remember { Animatable(0f) }

    LaunchedEffect(Unit) {
        launch { logoAlpha.animateTo(1f, tween(350)) }
        launch { logoScale.animateTo(1f, spring(Spring.DampingRatioMediumBouncy, Spring.StiffnessLow)) }
        launch { logoRotation.animateTo(0f, spring(Spring.DampingRatioLowBouncy, Spring.StiffnessLow)) }
        launch { delay(250); ringReveal.animateTo(1f, tween(900, easing = FastOutSlowInEasing)) }
        launch { delay(550); textReveal.animateTo(1f, tween(900, easing = FastOutSlowInEasing)) }
        launch { delay(1100); taglineAlpha.animateTo(1f, tween(500)) }
        launch { delay(400); progress.animateTo(1f, tween(2000, easing = FastOutSlowInEasing)) }
        delay(2650)
        finish()
    }

    val inf = rememberInfiniteTransition(label = "splash")
    val spin by inf.animateFloat(0f, 360f, infiniteRepeatable(tween(6000, easing = LinearEasing)), label = "spin")
    val orbit by inf.animateFloat(0f, 360f, infiniteRepeatable(tween(3200, easing = LinearEasing)), label = "orbit")
    val pulse by inf.animateFloat(0.85f, 1.15f, infiniteRepeatable(tween(1400, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "pulse")

    Box(
        Modifier
            .fillMaxSize()
            .background(Brush.verticalGradient(listOf(Color(0xFF140B3A), Brand.Night, Color(0xFF041B24)))),
        contentAlignment = Alignment.Center,
    ) {
        // Ambient glows
        Canvas(Modifier.fillMaxSize()) {
            drawCircle(
                Brush.radialGradient(listOf(Brand.Violet.copy(alpha = 0.55f), Color.Transparent), center = Offset(size.width * 0.5f, size.height * 0.42f), radius = size.width * 0.75f * pulse),
                radius = size.width * 0.75f * pulse, center = Offset(size.width * 0.5f, size.height * 0.42f),
            )
            drawCircle(
                Brush.radialGradient(listOf(Brand.Teal.copy(alpha = 0.30f), Color.Transparent), center = Offset(size.width, size.height), radius = size.width * 0.8f),
                radius = size.width * 0.8f, center = Offset(size.width, size.height),
            )
            drawCircle(
                Brush.radialGradient(listOf(Brand.Pink.copy(alpha = 0.22f), Color.Transparent), center = Offset(0f, size.height * 0.1f), radius = size.width * 0.6f),
                radius = size.width * 0.6f, center = Offset(0f, size.height * 0.1f),
            )
            // Floating particles
            val pts = listOf(0.12f to 0.2f, 0.85f to 0.18f, 0.2f to 0.72f, 0.78f to 0.7f, 0.5f to 0.12f, 0.92f to 0.45f, 0.06f to 0.48f)
            pts.forEachIndexed { i, (x, y) ->
                val wobble = sin(Math.toRadians((orbit + i * 50).toDouble())).toFloat() * 14f
                drawCircle(Color.White.copy(alpha = 0.25f + (i % 3) * 0.12f), radius = 3f + (i % 3) * 2f, center = Offset(size.width * x, size.height * y + wobble))
            }
        }

        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Box(Modifier.size(240.dp), contentAlignment = Alignment.Center) {
                // Rotating gradient ring + dashed orbit + orbiting coins
                Canvas(Modifier.fillMaxSize().graphicsLayer { alpha = ringReveal.value; scaleX = 0.6f + 0.4f * ringReveal.value; scaleY = scaleX }) {
                    val stroke = 6.dp.toPx()
                    val inset = 22.dp.toPx()
                    rotate(spin) {
                        drawArc(
                            Brush.sweepGradient(listOf(Brand.Violet, Brand.Teal, Brand.Gold, Brand.Pink, Brand.Violet)),
                            startAngle = 0f, sweepAngle = 300f * ringReveal.value, useCenter = false,
                            topLeft = Offset(inset, inset), size = Size(size.width - inset * 2, size.height - inset * 2),
                            style = Stroke(stroke, cap = StrokeCap.Round),
                        )
                    }
                    rotate(-spin * 0.6f) {
                        drawCircle(
                            Color.White.copy(alpha = 0.18f), radius = size.minDimension / 2 - 4.dp.toPx(),
                            style = Stroke(1.5.dp.toPx(), pathEffect = PathEffect.dashPathEffect(floatArrayOf(10f, 14f))),
                        )
                    }
                    val r = size.minDimension / 2 - 4.dp.toPx()
                    listOf(Brand.Gold to 0f, Brand.Pink to 120f, Brand.Cyan to 240f).forEach { (c, off) ->
                        val a = Math.toRadians((orbit + off).toDouble())
                        val p = Offset(center.x + r * cos(a).toFloat(), center.y + r * sin(a).toFloat())
                        drawCircle(c.copy(alpha = 0.35f), radius = 13.dp.toPx() / 2 + 4f, center = p)
                        drawCircle(c, radius = 13.dp.toPx() / 2, center = p)
                    }
                }
                AppLogo(
                    132.dp,
                    Modifier.graphicsLayer {
                        scaleX = logoScale.value; scaleY = logoScale.value
                        rotationZ = logoRotation.value; alpha = logoAlpha.value
                    },
                )
            }

            Spacer(Modifier.height(18.dp))
            // Staggered letter reveal
            val title = "Tip & Split"
            Row {
                title.forEachIndexed { i, ch ->
                    val start = i / (title.length + 4f)
                    val t = ((textReveal.value - start) * 3f).coerceIn(0f, 1f)
                    Text(
                        ch.toString(),
                        fontSize = 40.sp,
                        fontWeight = FontWeight.Black,
                        color = if (ch == '&') Brand.Gold else Color.White,
                        modifier = Modifier.graphicsLayer { alpha = t; translationY = (1 - t) * 40f },
                    )
                }
            }
            Text(
                "CALCULATOR",
                color = Brand.Cyan,
                fontSize = 14.sp,
                fontWeight = FontWeight.Bold,
                letterSpacing = 8.sp,
                modifier = Modifier.graphicsLayer { alpha = textReveal.value },
            )
            Spacer(Modifier.height(14.dp))
            Text(
                "Calculate  •  Tip  •  Split",
                color = Color.White.copy(alpha = 0.7f),
                fontSize = 15.sp,
                modifier = Modifier.graphicsLayer { alpha = taglineAlpha.value },
            )
        }

        Column(
            Modifier
                .align(Alignment.BottomCenter)
                .navigationBarsPadding()
                .padding(bottom = 48.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Box(
                Modifier
                    .width(180.dp)
                    .height(6.dp)
                    .clip(RoundedCornerShape(3.dp))
                    .background(Color.White.copy(alpha = 0.12f))
            ) {
                Box(
                    Modifier
                        .fillMaxWidth(progress.value)
                        .height(6.dp)
                        .clip(RoundedCornerShape(3.dp))
                        .background(Brush.horizontalGradient(listOf(Brand.Violet, Brand.Teal, Brand.Gold)))
                )
            }
            Spacer(Modifier.height(16.dp))
            Row(
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.Center,
                modifier = Modifier.graphicsLayer { alpha = taglineAlpha.value },
            ) {
                Icon(Icons.Rounded.Verified, null, tint = Brand.Mint, modifier = Modifier.size(16.dp))
                Spacer(Modifier.width(6.dp))
                Text("100% ad-free", color = Color.White.copy(alpha = 0.75f), fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
            }
        }
    }
}
