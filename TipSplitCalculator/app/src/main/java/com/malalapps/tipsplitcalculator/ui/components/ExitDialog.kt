package com.malalapps.tipsplitcalculator.ui.components

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.tween
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Star
import androidx.compose.material.icons.rounded.StarOutline
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type
import kotlinx.coroutines.delay

/** Exit confirmation printed as a little receipt slip. */
@Composable
fun ExitDialog(onDismiss: () -> Unit, onRate: () -> Unit, onExit: () -> Unit) {
    Dialog(onDismissRequest = onDismiss, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        val enter = remember { Animatable(0f) }
        LaunchedEffect(Unit) { enter.animateTo(1f, tween(320, easing = FastOutSlowInEasing)) }
        Receipt(
            Modifier
                .padding(horizontal = 24.dp)
                .graphicsLayer { alpha = enter.value; translationY = (1 - enter.value) * 48.dp.toPx() },
            padding = 22.dp,
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                AppLogo(36.dp)
                Spacer(Modifier.width(12.dp))
                Label("Before you go", Modifier.weight(1f))
            }
            Spacer(Modifier.height(18.dp))
            Text("Enjoying Tip/Split?", style = Type.Title.copy(fontSize = Type.Title.fontSize * 0.85f), color = P.ink)
            Spacer(Modifier.height(8.dp))
            Text(
                "A rating takes five seconds and helps other people find a calculator without ads.",
                style = Type.Body, color = P.ink2,
            )
            Spacer(Modifier.height(18.dp))
            Stars()
            Spacer(Modifier.height(18.dp))
            DashedRule()
            Spacer(Modifier.height(18.dp))
            PrimaryButton("Rate us", Modifier.fillMaxWidth(), icon = Icons.Rounded.Star) { onRate() }
            Spacer(Modifier.height(10.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                SecondaryButton("Cancel", Modifier.weight(1f)) { onDismiss() }
                SecondaryButton("Exit", Modifier.weight(1f), color = P.danger) { onExit() }
            }
        }
    }
}

@Composable
private fun Stars() {
    Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
        repeat(5) { i ->
            val fill = remember { Animatable(0f) }
            LaunchedEffect(Unit) { delay(260L + i * 110L); fill.animateTo(1f, tween(180)) }
            val filled = fill.value > 0.5f
            Icon(
                if (filled) Icons.Rounded.Star else Icons.Rounded.StarOutline,
                null,
                tint = if (filled) P.accent else P.ruleStrong,
                modifier = Modifier.size(30.dp).graphicsLayer {
                    val s = 1f + 0.25f * (1f - kotlin.math.abs(fill.value * 2 - 1f)) * if (fill.value > 0f) 1f else 0f
                    scaleX = s; scaleY = s
                },
            )
        }
    }
}
