package app.homeupkeep.maintenancelog.ui.splash

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.scale
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.ui.components.LogoMark
import app.homeupkeep.maintenancelog.ui.theme.Brand
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

@Composable
fun SplashScreen(onFinished: () -> Unit) {
    val bgZoom = remember { Animatable(1.18f) }
    val bgAlpha = remember { Animatable(0f) }
    val tile = remember { Animatable(0f) }
    val roof = remember { Animatable(0f) }
    val body = remember { Animatable(0f) }
    val slats = remember { Animatable(0f) }
    val badge = remember { Animatable(0f) }
    val check = remember { Animatable(0f) }
    val title = remember { Animatable(0f) }
    val tagline = remember { Animatable(0f) }
    val progress = remember { Animatable(0f) }

    LaunchedEffect(Unit) {
        launch { bgAlpha.animateTo(1f, tween(900)) }
        launch { bgZoom.animateTo(1f, tween(2600, easing = LinearEasing)) }
        launch { progress.animateTo(1f, tween(2300, easing = FastOutSlowInEasing)) }
        tile.animateTo(1f, spring(dampingRatio = Spring.DampingRatioMediumBouncy, stiffness = Spring.StiffnessLow))
        listOf(
            async { roof.animateTo(1f, tween(450, easing = FastOutSlowInEasing)) },
            async { delay(150); body.animateTo(1f, tween(420, easing = FastOutSlowInEasing)) },
        ).awaitAll()
        launch { slats.animateTo(1f, tween(380)) }
        badge.animateTo(1f, spring(dampingRatio = 0.45f, stiffness = Spring.StiffnessMedium))
        launch { check.animateTo(1f, tween(300)) }
        launch { title.animateTo(1f, tween(500, easing = FastOutSlowInEasing)) }
        delay(180)
        tagline.animateTo(1f, tween(450))
        delay(500)
        onFinished()
    }

    Box(Modifier.fillMaxSize().background(Brand.Navy)) {
        Image(
            painterResource(R.drawable.img_hero_house), null, contentScale = ContentScale.Crop,
            modifier = Modifier.fillMaxSize().scale(bgZoom.value).alpha(bgAlpha.value * 0.55f),
        )
        Box(
            Modifier.fillMaxSize().background(
                Brush.verticalGradient(listOf(Brand.NavyDeep.copy(alpha = 0.55f), Brand.Navy.copy(alpha = 0.85f), Brand.NavyDeep))
            )
        )
        Column(Modifier.align(Alignment.Center), horizontalAlignment = Alignment.CenterHorizontally) {
            LogoMark(
                size = 128.dp,
                modifier = Modifier.graphicsLayer {
                    scaleX = 0.4f + 0.6f * tile.value; scaleY = 0.4f + 0.6f * tile.value
                    alpha = tile.value.coerceIn(0f, 1f)
                    rotationZ = (1f - tile.value) * -12f
                },
                roofProgress = roof.value, bodyProgress = body.value, slatProgress = slats.value,
                badgeProgress = badge.value, checkProgress = check.value,
            )
            Spacer(Modifier.height(28.dp))
            Text(
                buildAnnotatedString {
                    withStyle(SpanStyle(color = Color.White)) { append("Home") }
                    withStyle(SpanStyle(color = Brand.Amber)) { append("Upkeep") }
                },
                style = MaterialTheme.typography.displaySmall.copy(fontSize = 38.sp, letterSpacing = (-0.5).sp),
                modifier = Modifier.graphicsLayer { alpha = title.value; translationY = (1f - title.value) * 40f },
            )
            Spacer(Modifier.height(8.dp))
            Text(
                "Home & Garage Maintenance Log",
                style = MaterialTheme.typography.titleSmall,
                color = Color.White.copy(alpha = 0.78f),
                modifier = Modifier.graphicsLayer { alpha = tagline.value; translationY = (1f - tagline.value) * 24f },
            )
        }
        LinearProgressIndicator(
            progress = { progress.value },
            modifier = Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 56.dp).width(120.dp).height(4.dp),
            color = Brand.Amber, trackColor = Color.White.copy(alpha = 0.15f), strokeCap = StrokeCap.Round,
            drawStopIndicator = {},
        )
    }
}
