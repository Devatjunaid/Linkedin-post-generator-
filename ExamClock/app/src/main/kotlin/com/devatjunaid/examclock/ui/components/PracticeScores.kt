package com.devatjunaid.examclock.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Event
import androidx.compose.material.icons.rounded.TrendingDown
import androidx.compose.material.icons.rounded.TrendingFlat
import androidx.compose.material.icons.rounded.TrendingUp
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.DatePicker
import androidx.compose.material3.DatePickerDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.rememberDatePickerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import com.devatjunaid.examclock.R
import com.devatjunaid.examclock.data.db.SessionWithExam
import com.devatjunaid.examclock.domain.SessionType
import com.devatjunaid.examclock.domain.ScorePoint
import com.devatjunaid.examclock.domain.ScoreSummary
import java.time.Instant
import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneOffset
import java.util.Locale
import kotlin.math.abs

/** What the user entered in [LogScoreDialog]. */
data class ScoreInput(val title: String, val score: Double, val maxScore: Double, val takenAt: Long)

private fun parseNumber(text: String): Double? = text.trim().replace(',', '.').toDoubleOrNull()

/**
 * Dialog to record a practice test or past paper result. [examTitle] is shown so the user knows
 * which exam it is for; [defaultTitle] pre-fills the name (e.g. "Past paper").
 */
@Composable
fun LogScoreDialog(
    examTitle: String,
    defaultTitle: String,
    onDismiss: () -> Unit,
    onSave: (ScoreInput) -> Unit,
) {
    var title by remember { mutableStateOf(defaultTitle) }
    var score by remember { mutableStateOf("") }
    var max by remember { mutableStateOf("100") }
    var date by remember { mutableStateOf(LocalDate.now()) }
    var pickDate by remember { mutableStateOf(false) }

    val scoreValue = parseNumber(score)
    val maxValue = parseNumber(max)
    val error = when {
        score.isNotBlank() && scoreValue == null -> stringResource(R.string.score_error_number)
        max.isNotBlank() && (maxValue == null || maxValue <= 0.0) -> stringResource(R.string.score_error_max)
        scoreValue != null && maxValue != null && scoreValue > maxValue -> stringResource(R.string.score_error_above_max)
        else -> null
    }
    val canSave = error == null && scoreValue != null && maxValue != null && scoreValue >= 0.0

    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(stringResource(R.string.score_dialog_title)) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Text(examTitle, style = MaterialTheme.typography.titleSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                OutlinedTextField(
                    value = title,
                    onValueChange = { title = it.take(80) },
                    label = { Text(stringResource(R.string.score_field_title)) },
                    singleLine = true,
                    modifier = Modifier.fillMaxWidth(),
                )
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    OutlinedTextField(
                        value = score,
                        onValueChange = { score = it.take(7) },
                        label = { Text(stringResource(R.string.score_field_score)) },
                        singleLine = true,
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal, imeAction = ImeAction.Next),
                        modifier = Modifier.weight(1f),
                    )
                    OutlinedTextField(
                        value = max,
                        onValueChange = { max = it.take(7) },
                        label = { Text(stringResource(R.string.score_field_max)) },
                        singleLine = true,
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal, imeAction = ImeAction.Done),
                        modifier = Modifier.weight(1f),
                    )
                }
                if (error != null) {
                    Text(error, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.error)
                }
                OutlinedButton(onClick = { pickDate = true }, modifier = Modifier.fillMaxWidth()) {
                    Icon(Icons.Rounded.Event, contentDescription = null, modifier = Modifier.size(18.dp))
                    Text(stringResource(R.string.score_taken_on, Format.date(date)), modifier = Modifier.padding(start = 8.dp))
                }
            }
        },
        confirmButton = {
            TextButton(enabled = canSave, onClick = {
                onSave(
                    ScoreInput(
                        title = title.ifBlank { defaultTitle },
                        score = scoreValue ?: 0.0,
                        maxScore = maxValue ?: 100.0,
                        // Noon keeps the result on the chosen day in every time zone shift.
                        takenAt = Format.millis(date, if (date == LocalDate.now()) LocalTime.now() else LocalTime.NOON),
                    ),
                )
            }) { Text(stringResource(R.string.action_save)) }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.action_cancel)) } },
    )

    if (pickDate) {
        val state = rememberDatePickerState(
            initialSelectedDateMillis = date.atStartOfDay(ZoneOffset.UTC).toInstant().toEpochMilli(),
        )
        DatePickerDialog(
            onDismissRequest = { pickDate = false },
            confirmButton = {
                TextButton(onClick = {
                    state.selectedDateMillis?.let { ms ->
                        val picked = Instant.ofEpochMilli(ms).atZone(ZoneOffset.UTC).toLocalDate()
                        date = if (picked.isAfter(LocalDate.now())) LocalDate.now() else picked
                    }
                    pickDate = false
                }) { Text(stringResource(R.string.action_ok)) }
            },
            dismissButton = { TextButton(onClick = { pickDate = false }) { Text(stringResource(R.string.action_cancel)) } },
        ) { DatePicker(state = state) }
    }
}

fun formatPercent(value: Float): String = "${Math.round(value)}%"

/** "Latest 72% · Best 80% · Average 68%" plus a trend icon and label. */
@Composable
fun ScoreSummaryRow(summary: ScoreSummary, modifier: Modifier = Modifier) {
    Column(modifier, verticalArrangement = Arrangement.spacedBy(4.dp)) {
        Text(
            stringResource(R.string.score_summary, formatPercent(summary.latest), formatPercent(summary.best), formatPercent(summary.average)),
            style = MaterialTheme.typography.bodyMedium,
        )
        val trend = summary.trend
        if (trend != null) {
            val (icon, label) = when {
                trend >= 2f -> Icons.Rounded.TrendingUp to stringResource(R.string.score_trend_up, String.format(Locale.getDefault(), "%.0f", trend))
                trend <= -2f -> Icons.Rounded.TrendingDown to stringResource(R.string.score_trend_down, String.format(Locale.getDefault(), "%.0f", abs(trend)))
                else -> Icons.Rounded.TrendingFlat to stringResource(R.string.score_trend_flat)
            }
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                Icon(icon, contentDescription = null, tint = MaterialTheme.colorScheme.primary, modifier = Modifier.size(18.dp))
                Text(label, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
    }
}

/** Results over time on a fixed 0–100% scale: one line, one colour, a dot per result. */
@Composable
fun ScoreSparkline(points: List<ScorePoint>, modifier: Modifier = Modifier) {
    val ordered = points.sortedBy { it.takenAt }.takeLast(12)
    if (ordered.size < 2) return
    val line = MaterialTheme.colorScheme.primary
    val surface = MaterialTheme.colorScheme.surface
    val baseline = MaterialTheme.colorScheme.outlineVariant
    val description = stringResource(R.string.cd_score_chart, ordered.joinToString(", ") { formatPercent(it.percent) })
    Canvas(
        modifier
            .fillMaxWidth()
            .height(72.dp)
            .semantics { contentDescription = description },
    ) {
        val pad = 6.dp.toPx()
        val w = size.width - pad * 2
        val h = size.height - pad * 2
        fun at(i: Int) = Offset(pad + w * i / (ordered.size - 1), pad + h * (1f - ordered[i].percent / 100f))
        drawLine(baseline, Offset(0f, size.height - 1f), Offset(size.width, size.height - 1f), strokeWidth = 1.dp.toPx())
        val path = Path().apply {
            moveTo(at(0).x, at(0).y)
            for (i in 1 until ordered.size) lineTo(at(i).x, at(i).y)
        }
        drawPath(path, line, style = Stroke(2.dp.toPx(), cap = StrokeCap.Round))
        for (i in ordered.indices) {
            drawCircle(surface, radius = 5.dp.toPx(), center = at(i))
            drawCircle(line, radius = 4.dp.toPx(), center = at(i))
        }
    }
}

/** True for a finished past-paper session that belongs to an exam, i.e. one worth logging a score for. */
fun SessionWithExam.asksForScore(): Boolean =
    SessionType.fromCode(session.type) == SessionType.PAST_PAPER && session.examId != null

/** Offered right after a past-paper session is ticked off, so the result is captured while it is fresh. */
@Composable
fun PastPaperScorePrompt(item: SessionWithExam?, onDismiss: () -> Unit, onSave: (examId: Long, ScoreInput) -> Unit) {
    val examId = item?.session?.examId ?: return
    LogScoreDialog(
        examTitle = item.examTitle.orEmpty(),
        defaultTitle = stringResource(R.string.score_default_past_paper),
        onDismiss = onDismiss,
        onSave = { onSave(examId, it) },
    )
}
