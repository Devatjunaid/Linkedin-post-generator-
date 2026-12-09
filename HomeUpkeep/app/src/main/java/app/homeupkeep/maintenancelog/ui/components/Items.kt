package app.homeupkeep.maintenancelog.ui.components

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.DirectionsCar
import androidx.compose.material.icons.filled.Handyman
import androidx.compose.material.icons.filled.Receipt
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import app.homeupkeep.maintenancelog.data.MaintenanceTask
import app.homeupkeep.maintenancelog.data.ServiceRecord
import app.homeupkeep.maintenancelog.data.Vehicle
import app.homeupkeep.maintenancelog.ui.DueState
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.theme.Brand

fun DueState.color(): Color = when (this) {
    DueState.OVERDUE -> Brand.Danger
    DueState.DUE_SOON -> Brand.Warning
    DueState.UPCOMING -> Brand.Success
}

@Composable
fun TaskCard(
    task: MaintenanceTask, state: DueState, vehicle: Vehicle?, distanceUnit: String,
    onClick: () -> Unit, onComplete: () -> Unit, modifier: Modifier = Modifier,
) {
    SurfaceCard(modifier.fillMaxWidth(), onClick = onClick) {
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.width(5.dp).height(84.dp).background(state.color()))
            Spacer(Modifier.width(12.dp))
            CategoryBadge(task.category)
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f).padding(vertical = 12.dp)) {
                Text(task.title, style = MaterialTheme.typography.titleSmall, maxLines = 1, overflow = TextOverflow.Ellipsis)
                Spacer(Modifier.height(2.dp))
                val dueText = buildString {
                    append(Fmt.relative(task.dueDate))
                    if (task.nextDueMileage != null) append(" · at ${Fmt.number(task.nextDueMileage)} $distanceUnit")
                }
                Text(dueText, style = MaterialTheme.typography.bodySmall, color = state.color(), maxLines = 1)
                if (vehicle != null) {
                    Spacer(Modifier.height(2.dp))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Filled.DirectionsCar, null, Modifier.size(13.dp), tint = MaterialTheme.colorScheme.onSurfaceVariant)
                        Spacer(Modifier.width(4.dp))
                        Text(vehicle.title, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1)
                    }
                } else {
                    Spacer(Modifier.height(2.dp))
                    Text(task.category.label, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1)
                }
            }
            FilledTonalIconButton(
                onClick = onComplete, modifier = Modifier.padding(end = 10.dp),
                colors = IconButtonDefaults.filledTonalIconButtonColors(containerColor = Brand.Success.copy(alpha = 0.14f), contentColor = Brand.Success),
            ) { Icon(Icons.Filled.Check, "Mark done") }
        }
    }
}

@Composable
fun RecordRow(record: ServiceRecord, vehicle: Vehicle?, onClick: () -> Unit, modifier: Modifier = Modifier) {
    SurfaceCard(modifier.fillMaxWidth(), onClick = onClick) {
        Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
            CategoryBadge(record.category, size = 42.dp)
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Text(record.title, style = MaterialTheme.typography.titleSmall, maxLines = 1, overflow = TextOverflow.Ellipsis)
                val sub = listOfNotNull(
                    Fmt.date(record.localDate),
                    vehicle?.title,
                    record.provider.ifBlank { null } ?: if (record.diy) "DIY" else null,
                ).joinToString(" · ")
                Text(sub, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1, overflow = TextOverflow.Ellipsis)
            }
            Spacer(Modifier.width(8.dp))
            Column(horizontalAlignment = Alignment.End) {
                Text(if (record.cost > 0) Fmt.money(record.cost) else "—", style = MaterialTheme.typography.titleSmall)
                Row {
                    if (record.receiptPath != null) Icon(Icons.Filled.Receipt, "Has receipt", Modifier.size(14.dp), tint = MaterialTheme.colorScheme.primary)
                    if (record.diy) Icon(Icons.Filled.Handyman, "DIY", Modifier.size(14.dp), tint = MaterialTheme.colorScheme.tertiary)
                }
            }
        }
    }
}

/** Animated ring used for the home health score. */
@Composable
fun ScoreRing(score: Int, size: Dp = 96.dp, stroke: Dp = 10.dp, color: Color = Brand.Amber, track: Color = Color.White.copy(alpha = 0.18f), content: @Composable () -> Unit = {}) {
    val anim = remember { Animatable(0f) }
    LaunchedEffect(score) { anim.animateTo(score / 100f, tween(1200)) }
    Box(Modifier.size(size), contentAlignment = Alignment.Center) {
        Canvas(Modifier.size(size)) {
            val sw = stroke.toPx()
            val arcSize = Size(this.size.width - sw, this.size.height - sw)
            val tl = Offset(sw / 2, sw / 2)
            drawArc(track, -90f, 360f, false, tl, arcSize, style = Stroke(sw))
            drawArc(color, -90f, 360f * anim.value, false, tl, arcSize, style = Stroke(sw, cap = StrokeCap.Round))
        }
        content()
    }
}

data class Slice(val label: String, val value: Double, val color: Color)

@Composable
fun DonutChart(slices: List<Slice>, size: Dp = 168.dp, stroke: Dp = 26.dp, center: @Composable () -> Unit = {}) {
    val anim = remember { Animatable(0f) }
    LaunchedEffect(slices) { anim.snapTo(0f); anim.animateTo(1f, tween(900)) }
    val total = slices.sumOf { it.value }.takeIf { it > 0 } ?: 1.0
    val track = MaterialTheme.colorScheme.surfaceContainerHigh
    Box(Modifier.size(size), contentAlignment = Alignment.Center) {
        Canvas(Modifier.size(size)) {
            val sw = stroke.toPx()
            val arc = Size(this.size.width - sw, this.size.height - sw)
            val tl = Offset(sw / 2, sw / 2)
            drawArc(track, 0f, 360f, false, tl, arc, style = Stroke(sw))
            var start = -90f
            slices.forEach { s ->
                val sweep = (s.value / total * 360f * anim.value).toFloat()
                if (sweep > 0.5f) drawArc(s.color, start, sweep - 1.2f, false, tl, arc, style = Stroke(sw, cap = StrokeCap.Butt))
                start += sweep
            }
        }
        center()
    }
}

@Composable
fun BarChart(values: List<Pair<String, Double>>, modifier: Modifier = Modifier, barColor: Color = MaterialTheme.colorScheme.primary, highlightLast: Boolean = true) {
    val anim = remember { Animatable(0f) }
    LaunchedEffect(values) { anim.snapTo(0f); anim.animateTo(1f, tween(900)) }
    val max = values.maxOfOrNull { it.second }?.takeIf { it > 0 } ?: 1.0
    val track = MaterialTheme.colorScheme.surfaceContainerHigh
    Column(modifier) {
        Row(Modifier.fillMaxWidth().height(140.dp), horizontalArrangement = Arrangement.spacedBy(6.dp), verticalAlignment = Alignment.Bottom) {
            values.forEachIndexed { i, (_, v) ->
                val color = if (highlightLast && i == values.lastIndex) Brand.Amber else barColor
                Canvas(Modifier.weight(1f).fillMaxHeight()) {
                    val r = CornerRadius(8.dp.toPx())
                    drawRoundRect(track, cornerRadius = r)
                    val h = (v / max * size.height * anim.value).toFloat()
                    if (h > 0f) drawRoundRect(color, topLeft = Offset(0f, size.height - h), size = Size(size.width, h), cornerRadius = r)
                }
            }
        }
        Spacer(Modifier.height(6.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            values.forEach { (label, _) ->
                Text(label, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.weight(1f), textAlign = androidx.compose.ui.text.style.TextAlign.Center, maxLines = 1)
            }
        }
    }
}

@Composable
fun LegendDot(color: Color, label: String, value: String) {
    Row(Modifier.fillMaxWidth().padding(vertical = 5.dp), verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(10.dp).clip(CircleShape).background(color))
        Spacer(Modifier.width(10.dp))
        Text(label, style = MaterialTheme.typography.bodyMedium, modifier = Modifier.weight(1f), maxLines = 1, overflow = TextOverflow.Ellipsis)
        Text(value, style = MaterialTheme.typography.labelLarge)
    }
}
