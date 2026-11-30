package com.malalapps.tipsplitcalculator.ui.components

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.R
import com.malalapps.tipsplitcalculator.ui.theme.Brand

/** Haptics that respect the user's setting. */
@Composable
fun rememberHaptic(enabled: Boolean): () -> Unit {
    val h = LocalHapticFeedback.current
    return remember(enabled, h) { { if (enabled) h.performHapticFeedback(HapticFeedbackType.TextHandleMove) } }
}

@Composable
fun AppLogo(size: Dp, modifier: Modifier = Modifier) {
    Image(
        painter = painterResource(R.drawable.ic_logo),
        contentDescription = null,
        modifier = modifier.size(size),
    )
}

/** Press-to-shrink feedback for any clickable surface. */
@Composable
fun Modifier.bouncyClick(onClick: () -> Unit): Modifier {
    val source = remember { MutableInteractionSource() }
    val pressed by source.collectIsPressedAsState()
    val s by animateFloatAsState(if (pressed) 0.94f else 1f, spring(Spring.DampingRatioMediumBouncy), label = "press")
    return this
        .scale(s)
        .clickable(interactionSource = source, indication = null, onClick = onClick)
}

@Composable
fun SectionCard(
    title: String,
    icon: ImageVector,
    iconBrush: Brush,
    modifier: Modifier = Modifier,
    trailing: @Composable RowScope.() -> Unit = {},
    content: @Composable () -> Unit,
) {
    val cs = MaterialTheme.colorScheme
    Column(
        modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(26.dp))
            .background(cs.surface)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(26.dp))
            .padding(18.dp)
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            IconBadge(icon, iconBrush, 36.dp)
            Spacer(Modifier.width(12.dp))
            Text(title, style = MaterialTheme.typography.titleMedium, color = cs.onSurface, modifier = Modifier.weight(1f))
            trailing()
        }
        Spacer(Modifier.height(14.dp))
        content()
    }
}

@Composable
fun IconBadge(icon: ImageVector, brush: Brush, size: Dp, iconTint: Color = Color.White) {
    Box(
        Modifier
            .size(size)
            .clip(RoundedCornerShape(size * 0.32f))
            .background(brush),
        contentAlignment = Alignment.Center,
    ) {
        Icon(icon, null, tint = iconTint, modifier = Modifier.size(size * 0.55f))
    }
}

@Composable
fun GradientButton(
    text: String,
    icon: ImageVector?,
    modifier: Modifier = Modifier,
    brush: Brush = Brand.Primary,
    height: Dp = 56.dp,
    onClick: () -> Unit,
) {
    Row(
        modifier
            .height(height)
            .clip(RoundedCornerShape(18.dp))
            .background(brush)
            .bouncyClick(onClick)
            .padding(horizontal = 18.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center,
    ) {
        if (icon != null) {
            Icon(icon, null, tint = Color.White, modifier = Modifier.size(20.dp))
            Spacer(Modifier.width(8.dp))
        }
        Text(text, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 16.sp, maxLines = 1)
    }
}

@Composable
fun OutlineButton(
    text: String,
    icon: ImageVector?,
    modifier: Modifier = Modifier,
    height: Dp = 56.dp,
    color: Color = MaterialTheme.colorScheme.onSurface,
    onClick: () -> Unit,
) {
    val cs = MaterialTheme.colorScheme
    Row(
        modifier
            .height(height)
            .clip(RoundedCornerShape(18.dp))
            .background(cs.surface)
            .border(BorderStroke(1.5.dp, cs.outline), RoundedCornerShape(18.dp))
            .bouncyClick(onClick)
            .padding(horizontal = 16.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center,
    ) {
        if (icon != null) {
            Icon(icon, null, tint = color, modifier = Modifier.size(20.dp))
            Spacer(Modifier.width(8.dp))
        }
        Text(text, color = color, fontWeight = FontWeight.Bold, fontSize = 16.sp, maxLines = 1)
    }
}

@Composable
fun CircleGradientButton(icon: ImageVector, enabled: Boolean, size: Dp = 52.dp, onClick: () -> Unit) {
    val alpha by animateFloatAsState(if (enabled) 1f else 0.35f, label = "alpha")
    Box(
        Modifier
            .size(size)
            .clip(CircleShape)
            .background(Brand.Primary, alpha = alpha)
            .bouncyClick { if (enabled) onClick() },
        contentAlignment = Alignment.Center,
    ) {
        Icon(icon, null, tint = Color.White, modifier = Modifier.size(size * 0.48f))
    }
}

@Composable
fun SelectChip(text: String, selected: Boolean, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val cs = MaterialTheme.colorScheme
    val textColor by animateColorAsState(if (selected) Color.White else cs.onSurface, tween(200), label = "c")
    Box(
        modifier
            .height(46.dp)
            .clip(RoundedCornerShape(14.dp))
            .then(
                if (selected) Modifier.background(Brand.Primary)
                else Modifier.background(cs.surfaceVariant).border(1.dp, cs.outlineVariant, RoundedCornerShape(14.dp))
            )
            .bouncyClick(onClick)
            .padding(horizontal = 12.dp),
        contentAlignment = Alignment.Center,
    ) {
        Text(text, color = textColor, fontWeight = FontWeight.Bold, fontSize = 15.sp, maxLines = 1)
    }
}

@Composable
fun <T> SegmentedControl(options: List<T>, selected: T, label: (T) -> String, onSelect: (T) -> Unit) {
    val cs = MaterialTheme.colorScheme
    Row(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(16.dp))
            .background(cs.surfaceVariant)
            .padding(4.dp),
        horizontalArrangement = Arrangement.spacedBy(4.dp),
    ) {
        options.forEach { o ->
            val sel = o == selected
            val tc by animateColorAsState(if (sel) Color.White else cs.onSurfaceVariant, label = "seg")
            Box(
                Modifier
                    .weight(1f)
                    .height(40.dp)
                    .clip(RoundedCornerShape(12.dp))
                    .then(if (sel) Modifier.background(Brand.Primary) else Modifier)
                    .clickable { onSelect(o) },
                contentAlignment = Alignment.Center,
            ) {
                Text(label(o), color = tc, fontWeight = FontWeight.SemiBold, fontSize = 13.sp, maxLines = 1, overflow = TextOverflow.Ellipsis)
            }
        }
    }
}

/** Large money input with a currency prefix. */
@Composable
fun MoneyField(
    value: String,
    onValueChange: (String) -> Unit,
    prefix: String,
    placeholder: String,
    modifier: Modifier = Modifier,
    fontSize: Int = 34,
    decimal: Boolean = true,
) {
    val cs = MaterialTheme.colorScheme
    Row(
        modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(18.dp))
            .background(cs.surfaceVariant)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(18.dp))
            .padding(horizontal = 16.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(
            prefix,
            fontSize = (fontSize * 0.7f).sp,
            fontWeight = FontWeight.Bold,
            color = cs.primary,
        )
        Spacer(Modifier.width(8.dp))
        Box(Modifier.weight(1f)) {
            if (value.isEmpty()) {
                Text(placeholder, fontSize = fontSize.sp, fontWeight = FontWeight.Black, color = cs.onSurfaceVariant.copy(alpha = 0.4f), maxLines = 1)
            }
            BasicTextField(
                value = value,
                onValueChange = onValueChange,
                singleLine = true,
                textStyle = TextStyle(fontSize = fontSize.sp, fontWeight = FontWeight.Black, color = cs.onSurface),
                cursorBrush = SolidColor(cs.primary),
                keyboardOptions = KeyboardOptions(
                    keyboardType = if (decimal) KeyboardType.Decimal else KeyboardType.Number,
                    imeAction = ImeAction.Done,
                ),
                modifier = Modifier.fillMaxWidth(),
            )
        }
    }
}

/** Compact inline text input used for names, tax and shared amounts. */
@Composable
fun SmallField(
    value: String,
    onValueChange: (String) -> Unit,
    placeholder: String,
    modifier: Modifier = Modifier,
    numeric: Boolean = false,
    prefix: String? = null,
    suffix: String? = null,
) {
    val cs = MaterialTheme.colorScheme
    Row(
        modifier
            .height(48.dp)
            .clip(RoundedCornerShape(14.dp))
            .background(cs.surfaceVariant)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(14.dp))
            .padding(horizontal = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (prefix != null) {
            Text(prefix, color = cs.primary, fontWeight = FontWeight.Bold, fontSize = 15.sp)
            Spacer(Modifier.width(6.dp))
        }
        Box(Modifier.weight(1f)) {
            if (value.isEmpty()) Text(placeholder, color = cs.onSurfaceVariant.copy(alpha = 0.55f), fontSize = 15.sp, maxLines = 1)
            BasicTextField(
                value = value,
                onValueChange = onValueChange,
                singleLine = true,
                textStyle = TextStyle(fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = cs.onSurface),
                cursorBrush = SolidColor(cs.primary),
                keyboardOptions = KeyboardOptions(
                    keyboardType = if (numeric) KeyboardType.Decimal else KeyboardType.Text,
                    imeAction = ImeAction.Done,
                ),
                modifier = Modifier.fillMaxWidth(),
            )
        }
        if (suffix != null) {
            Spacer(Modifier.width(6.dp))
            Text(suffix, color = cs.onSurfaceVariant, fontWeight = FontWeight.Bold, fontSize = 15.sp)
        }
    }
}

/** Number that counts smoothly to its new value. */
@Composable
fun AnimatedMoney(value: Double, format: (Double) -> String, style: TextStyle, color: Color, modifier: Modifier = Modifier) {
    val animated by animateFloatAsState(value.toFloat(), tween(450), label = "money")
    val shown = if (animated == value.toFloat()) value else animated.toDouble()
    Text(format(shown), style = style, color = color, modifier = modifier, maxLines = 1)
}

fun formatPercent(p: Double): String =
    if (p % 1.0 == 0.0) "${p.toInt()}%" else "${"%.1f".format(p)}%"
