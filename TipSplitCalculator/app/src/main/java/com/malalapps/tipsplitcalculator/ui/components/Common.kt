package com.malalapps.tipsplitcalculator.ui.components

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Outline
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.drawOutline
import androidx.compose.ui.graphics.drawscope.translate
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import com.malalapps.tipsplitcalculator.R
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type

/** Haptics that respect the user's setting. */
@Composable
fun rememberHaptic(enabled: Boolean): () -> Unit {
    val h = LocalHapticFeedback.current
    return remember(enabled, h) { { if (enabled) h.performHapticFeedback(HapticFeedbackType.TextHandleMove) } }
}

@Composable
fun AppLogo(size: Dp, modifier: Modifier = Modifier) {
    Image(painterResource(R.drawable.ic_logo), null, modifier.size(size))
}

/** Rectangle with a torn, zig-zag bottom edge — like a till receipt. */
class ReceiptShape(private val tooth: Dp = 12.dp, private val depth: Dp = 6.dp) : Shape {
    override fun createOutline(size: Size, layoutDirection: LayoutDirection, density: Density): Outline {
        val t = with(density) { tooth.toPx() }
        val d = with(density) { depth.toPx() }
        val teeth = (size.width / t).toInt().coerceAtLeast(1)
        val step = size.width / teeth
        val p = Path().apply {
            moveTo(0f, 0f)
            lineTo(size.width, 0f)
            lineTo(size.width, size.height - d)
            for (i in teeth downTo 1) {
                val x = i * step
                lineTo(x - step / 2, size.height)
                lineTo(x - step, size.height - d)
            }
            close()
        }
        return Outline.Generic(p)
    }
}

/** A paper slip with a torn edge and a hard offset shadow. */
@Composable
fun Receipt(modifier: Modifier = Modifier, padding: Dp = 18.dp, content: @Composable ColumnScope.() -> Unit) {
    val p = P
    val shape = remember { ReceiptShape() }
    Column(
        modifier
            .fillMaxWidth()
            .drawBehind {
                val o = shape.createOutline(size, layoutDirection, this)
                translate(0f, 3.dp.toPx()) { drawOutline(o, p.ruleStrong.copy(alpha = if (p.isDark) 0.6f else 0.55f)) }
            }
            .clip(shape)
            .background(p.paper)
            .padding(start = padding, end = padding, top = padding, bottom = padding + 6.dp),
        content = content,
    )
}

@Composable
fun DashedRule(modifier: Modifier = Modifier, color: Color = P.ruleStrong) {
    Canvas(modifier.fillMaxWidth().height(1.dp)) {
        drawLine(color, Offset(0f, 0f), Offset(size.width, 0f), strokeWidth = 1.dp.toPx(),
            pathEffect = PathEffect.dashPathEffect(floatArrayOf(4.dp.toPx(), 4.dp.toPx())))
    }
}

@Composable
fun Hairline(modifier: Modifier = Modifier) {
    Box(modifier.fillMaxWidth().height(1.dp).background(P.rule))
}

@Composable
fun Label(text: String, modifier: Modifier = Modifier, color: Color = P.ink2) {
    Text(text.uppercase(), style = Type.Label, color = color, modifier = modifier, maxLines = 1)
}

@Composable
fun ScreenHeader(index: String, title: String, caption: String? = null, trailing: @Composable () -> Unit = {}) {
    Row(Modifier.fillMaxWidth().padding(top = 12.dp), verticalAlignment = Alignment.Top) {
        Column(Modifier.weight(1f)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Box(Modifier.size(8.dp).background(P.accent))
                Spacer(Modifier.width(8.dp))
                Label(index)
            }
            Spacer(Modifier.height(6.dp))
            Text(title, style = Type.Title, color = P.ink)
            if (caption != null) {
                Spacer(Modifier.height(4.dp))
                Text(caption, style = Type.Caption, color = P.ink2)
            }
        }
        trailing()
    }
}

/** Two-column line, the core element of a receipt. */
@Composable
fun LineItem(
    label: String,
    value: String,
    modifier: Modifier = Modifier,
    strong: Boolean = false,
    valueColor: Color = P.ink,
) {
    Row(modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
        Text(label.uppercase(), style = if (strong) Type.Num else Type.NumSmall, color = if (strong) P.ink else P.ink2, modifier = Modifier.weight(1f), maxLines = 1, overflow = TextOverflow.Ellipsis)
        Text(value, style = if (strong) Type.Num else Type.NumSmall, color = valueColor, maxLines = 1)
    }
}

@Composable
fun PrimaryButton(text: String, modifier: Modifier = Modifier, icon: ImageVector? = null, height: Dp = 52.dp, onClick: () -> Unit) {
    Row(
        modifier.height(height).clip(RoundedCornerShape(6.dp)).background(P.accent).clickable(onClick = onClick).padding(horizontal = 16.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center,
    ) {
        if (icon != null) { Icon(icon, null, tint = P.onAccent, modifier = Modifier.size(18.dp)); Spacer(Modifier.width(8.dp)) }
        Text(text.uppercase(), style = Type.Button, color = P.onAccent, maxLines = 1)
    }
}

@Composable
fun SecondaryButton(text: String, modifier: Modifier = Modifier, icon: ImageVector? = null, height: Dp = 52.dp, color: Color = P.ink, onClick: () -> Unit) {
    Row(
        modifier.height(height).clip(RoundedCornerShape(6.dp)).border(BorderStroke(1.dp, P.ink.copy(alpha = 0.8f)), RoundedCornerShape(6.dp)).clickable(onClick = onClick).padding(horizontal = 16.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center,
    ) {
        if (icon != null) { Icon(icon, null, tint = color, modifier = Modifier.size(18.dp)); Spacer(Modifier.width(8.dp)) }
        Text(text.uppercase(), style = Type.Button, color = color, maxLines = 1)
    }
}

/** Square outlined icon button. */
@Composable
fun IconBox(icon: ImageVector, description: String, modifier: Modifier = Modifier, size: Dp = 44.dp, enabled: Boolean = true, tint: Color = P.ink, onClick: () -> Unit) {
    Box(
        modifier.size(size).clip(RoundedCornerShape(6.dp)).border(1.dp, P.ruleStrong, RoundedCornerShape(6.dp))
            .clickable(enabled = enabled, onClick = onClick),
        contentAlignment = Alignment.Center,
    ) { Icon(icon, description, tint = if (enabled) tint else P.ink3, modifier = Modifier.size(size * 0.45f)) }
}

/** Selectable box. Selected = solid ink, like a filled checkbox on a form. */
@Composable
fun OptionBox(text: String, selected: Boolean, modifier: Modifier = Modifier, height: Dp = 44.dp, onClick: () -> Unit) {
    val bg by animateColorAsState(if (selected) P.ink else Color.Transparent, tween(160), label = "bg")
    val fg by animateColorAsState(if (selected) P.paper else P.ink, tween(160), label = "fg")
    Box(
        modifier.height(height).clip(RoundedCornerShape(6.dp)).background(bg)
            .border(1.dp, if (selected) P.ink else P.ruleStrong, RoundedCornerShape(6.dp))
            .clickable(onClick = onClick).padding(horizontal = 8.dp),
        contentAlignment = Alignment.Center,
    ) { Text(text, style = Type.Num, color = fg, maxLines = 1, textAlign = TextAlign.Center) }
}

@Composable
fun <T> Segmented(options: List<T>, selected: T, label: (T) -> String, modifier: Modifier = Modifier, onSelect: (T) -> Unit) {
    Row(
        modifier.fillMaxWidth().clip(RoundedCornerShape(6.dp)).border(1.dp, P.ruleStrong, RoundedCornerShape(6.dp)),
    ) {
        options.forEachIndexed { i, o ->
            val sel = o == selected
            if (i > 0) Box(Modifier.width(1.dp).height(40.dp).background(P.ruleStrong))
            Box(
                Modifier.weight(1f).height(40.dp).background(if (sel) P.ink else Color.Transparent).clickable { onSelect(o) },
                contentAlignment = Alignment.Center,
            ) { Text(label(o).uppercase(), style = Type.Label, color = if (sel) P.paper else P.ink2, maxLines = 1) }
        }
    }
}

/** Underlined inline text field used on receipt lines. */
@Composable
fun LineField(
    value: String,
    onValueChange: (String) -> Unit,
    placeholder: String,
    modifier: Modifier = Modifier,
    numeric: Boolean = false,
    prefix: String? = null,
    suffix: String? = null,
    style: TextStyle = Type.Num,
    align: TextAlign = TextAlign.Start,
) {
    val p = P
    Row(
        modifier.height(40.dp).drawBehind {
            drawLine(p.ruleStrong, Offset(0f, size.height - 1f), Offset(size.width, size.height - 1f), 1.dp.toPx())
        },
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (prefix != null) { Text(prefix, style = style, color = p.ink3); Spacer(Modifier.width(4.dp)) }
        Box(Modifier.weight(1f), contentAlignment = if (align == TextAlign.End) Alignment.CenterEnd else Alignment.CenterStart) {
            if (value.isEmpty()) Text(placeholder, style = style, color = p.ink3, maxLines = 1)
            BasicTextField(
                value = value, onValueChange = onValueChange, singleLine = true,
                textStyle = style.copy(color = p.ink, textAlign = align),
                cursorBrush = SolidColor(p.accent),
                keyboardOptions = KeyboardOptions(
                    keyboardType = if (numeric) KeyboardType.Decimal else KeyboardType.Text,
                    imeAction = ImeAction.Done,
                ),
                modifier = Modifier.fillMaxWidth(),
            )
        }
        if (suffix != null) { Spacer(Modifier.width(4.dp)); Text(suffix, style = style, color = p.ink3) }
    }
}

/** Number that rolls to its new value. */
@Composable
fun AnimatedMoney(value: Double, format: (Double) -> String, style: TextStyle, color: Color, modifier: Modifier = Modifier) {
    val animated by animateFloatAsState(value.toFloat(), tween(320), label = "money")
    val shown = if (animated == value.toFloat()) value else animated.toDouble()
    Text(format(shown), style = style, color = color, modifier = modifier, maxLines = 1)
}

fun formatPercent(p: Double): String =
    if (p % 1.0 == 0.0) "${p.toInt()}%" else "${"%.1f".format(p)}%"

/** Clickable row used in settings lists. */
@Composable
fun ListRow(title: String, value: String? = null, subtitle: String? = null, onClick: (() -> Unit)? = null, trailing: @Composable () -> Unit = {}) {
    Row(
        Modifier.fillMaxWidth().then(if (onClick != null) Modifier.clickable(onClick = onClick) else Modifier)
            .padding(horizontal = 16.dp, vertical = 14.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(Modifier.weight(1f)) {
            Text(title, style = Type.Body, color = P.ink)
            if (subtitle != null) Text(subtitle, style = Type.Caption, color = P.ink2)
        }
        if (value != null) Text(value, style = Type.NumSmall, color = P.ink2, maxLines = 1)
        trailing()
    }
}
