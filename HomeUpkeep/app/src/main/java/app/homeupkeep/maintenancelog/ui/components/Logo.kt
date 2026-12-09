package app.homeupkeep.maintenancelog.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.size
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathMeasure
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.scale
import androidx.compose.ui.graphics.drawscope.translate
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import app.homeupkeep.maintenancelog.ui.theme.Brand

/**
 * The HomeUpkeep mark: a house with a garage door and a check badge.
 * Each `*Progress` (0..1) drives one part of the reveal so the splash can stage it.
 */
@Composable
fun LogoMark(
    modifier: Modifier = Modifier,
    size: Dp = 120.dp,
    showTile: Boolean = true,
    roofProgress: Float = 1f,
    bodyProgress: Float = 1f,
    slatProgress: Float = 1f,
    badgeProgress: Float = 1f,
    checkProgress: Float = 1f,
) {
    Canvas(modifier.size(size)) {
        val unit = this.size.minDimension / 108f
        if (showTile) {
            drawRoundRect(
                brush = Brush.linearGradient(listOf(Brand.Navy, Brand.Blue), Offset.Zero, Offset(this.size.width, this.size.height)),
                cornerRadius = androidx.compose.ui.geometry.CornerRadius(30 * unit),
            )
        }
        val s = if (showTile) 0.8f else 1.05f
        scale(s, pivot = center) {
            translate(0f, 0f) { drawMark(unit, roofProgress, bodyProgress, slatProgress, badgeProgress, checkProgress) }
        }
    }
}

private fun DrawScope.drawMark(u: Float, roof: Float, body: Float, slats: Float, badge: Float, check: Float) {
    fun p(x: Float, y: Float) = Offset(x * u, y * u)

    // Body (scales up from the floor line)
    if (body > 0f) {
        scale(1f, body, pivot = p(54f, 78f)) {
            val bodyPath = Path().apply {
                moveTo(36 * u, 51 * u); lineTo(54 * u, 36.5f * u); lineTo(72 * u, 51 * u)
                lineTo(72 * u, 76 * u); quadraticBezierTo(72 * u, 78 * u, 70 * u, 78 * u)
                lineTo(38 * u, 78 * u); quadraticBezierTo(36 * u, 78 * u, 36 * u, 76 * u); close()
            }
            drawPath(bodyPath, Color.White)
            drawRect(Color(0xFF123E68), topLeft = p(43f, 57f), size = Size(22 * u, 21 * u))
        }
    }
    // Garage door slats
    listOf(62f, 67f, 72f).forEachIndexed { i, y ->
        val local = ((slats * 3f) - i).coerceIn(0f, 1f)
        if (local > 0f) {
            drawLine(Color.White, p(46f, y), p(46f + 16f * local, y), strokeWidth = 2 * u, cap = StrokeCap.Round)
        }
    }
    // Roof chevron drawn as a trimmed path
    if (roof > 0f) {
        val roofPath = Path().apply { moveTo(28 * u, 51 * u); lineTo(54 * u, 30 * u); lineTo(80 * u, 51 * u) }
        drawPath(trim(roofPath, roof), Color.White, style = Stroke(7 * u, cap = StrokeCap.Round, join = StrokeJoin.Round))
    }
    // Badge
    if (badge > 0f) {
        drawCircle(Color(0xFF17507F), radius = 12.5f * u * badge, center = p(74f, 74f))
        drawCircle(Brand.Amber, radius = 10.5f * u * badge, center = p(74f, 74f))
    }
    if (check > 0f) {
        val c = Path().apply { moveTo(68.8f * u, 74.2f * u); lineTo(72.4f * u, 77.6f * u); lineTo(79.2f * u, 70.6f * u) }
        drawPath(trim(c, check), Brand.Navy, style = Stroke(3 * u, cap = StrokeCap.Round, join = StrokeJoin.Round))
    }
}

private fun trim(path: Path, fraction: Float): Path {
    if (fraction >= 1f) return path
    val pm = PathMeasure().apply { setPath(path, false) }
    return Path().also { pm.getSegment(0f, pm.length * fraction, it, true) }
}
