package com.devatjunaid.examclock.widget

import android.content.Context
import android.text.format.DateFormat
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.glance.GlanceId
import androidx.glance.GlanceModifier
import androidx.glance.action.actionStartActivity
import androidx.glance.action.clickable
import androidx.glance.appwidget.GlanceAppWidget
import androidx.glance.appwidget.GlanceAppWidgetReceiver
import androidx.glance.appwidget.cornerRadius
import androidx.glance.appwidget.provideContent
import androidx.glance.appwidget.updateAll
import androidx.glance.background
import androidx.glance.color.ColorProvider
import androidx.glance.layout.Alignment
import androidx.glance.layout.Column
import androidx.glance.layout.Row
import androidx.glance.layout.Spacer
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.height
import androidx.glance.layout.padding
import androidx.glance.layout.width
import androidx.glance.text.FontWeight
import androidx.glance.text.Text
import androidx.glance.text.TextStyle
import com.devatjunaid.examclock.ExamClockApp
import com.devatjunaid.examclock.MainActivity
import com.devatjunaid.examclock.R
import com.devatjunaid.examclock.domain.Countdown
import com.devatjunaid.examclock.domain.Readiness
import com.devatjunaid.examclock.domain.TopicStatus
import kotlinx.coroutines.flow.first
import java.time.Instant
import java.time.LocalDate
import java.time.ZoneId
import java.util.Date

/** What the widget shows: the next exam large, then up to two more. */
private data class WidgetExam(val title: String, val days: Long, val dateText: String, val readinessPercent: Int?)

/**
 * Home-screen countdown: days left to the next exam with its date and syllabus readiness, plus the
 * two exams after it. Tapping it opens the app. It refreshes when exams or topics change, after the
 * daily reminder runs, and at least hourly (so the day count rolls over soon after midnight).
 */
class ExamCountdownWidget : GlanceAppWidget() {

    override suspend fun provideGlance(context: Context, id: GlanceId) {
        val exams = load(context)
        provideContent { WidgetBody(context, exams) }
    }

    private suspend fun load(context: Context): List<WidgetExam> {
        val repo = (context.applicationContext as ExamClockApp).container.repository
        val zone = ZoneId.systemDefault()
        val today = LocalDate.now(zone)
        val topicsByExam = repo.observeAllTopics().first().groupBy { it.examId }
        return repo.upcomingExams().take(3).map { exam ->
            val at = exam.examAt ?: 0L
            val statuses = topicsByExam[exam.id].orEmpty().map { TopicStatus.fromCode(it.status) }
            WidgetExam(
                title = exam.title,
                days = Countdown.calendarDays(today, Instant.ofEpochMilli(at).atZone(zone).toLocalDate()).coerceAtLeast(0),
                dateText = DateFormat.getMediumDateFormat(context).format(Date(at)) + " · " + DateFormat.getTimeFormat(context).format(Date(at)),
                readinessPercent = if (statuses.isEmpty()) null else (Readiness.score(statuses) * 100).toInt(),
            )
        }
    }

    companion object {
        /** Redraws every placed widget; does nothing when none is on the home screen. */
        suspend fun refresh(context: Context) = ExamCountdownWidget().updateAll(context)
    }
}

class ExamCountdownWidgetReceiver : GlanceAppWidgetReceiver() {
    override val glanceAppWidget: GlanceAppWidget = ExamCountdownWidget()
}

private val ink = Color(0xFF15171C)
private fun fixed(color: Color) = ColorProvider(day = color, night = color)
private val white = fixed(Color.White)
private val muted = fixed(Color(0xFFB9BDC9))
private val accent = fixed(Color(0xFF7E9BFF))

@Composable
private fun WidgetBody(context: Context, exams: List<WidgetExam>) {
    Column(
        modifier = GlanceModifier
            .fillMaxSize()
            .background(ink)
            .cornerRadius(20.dp)
            .padding(14.dp)
            .clickable(actionStartActivity<MainActivity>()),
    ) {
        val next = exams.firstOrNull()
        if (next == null) {
            Text(context.getString(R.string.widget_no_exams), style = TextStyle(color = white, fontSize = 15.sp, fontWeight = FontWeight.Bold))
            Spacer(GlanceModifier.height(4.dp))
            Text(context.getString(R.string.widget_tap_to_add), style = TextStyle(color = muted, fontSize = 12.sp))
            return@Column
        }
        Text(context.getString(R.string.next_exam).uppercase(), style = TextStyle(color = muted, fontSize = 11.sp, fontWeight = FontWeight.Medium))
        Text(next.title, maxLines = 1, style = TextStyle(color = white, fontSize = 15.sp, fontWeight = FontWeight.Bold))
        Row(verticalAlignment = Alignment.Vertical.Bottom) {
            Text(
                if (next.days == 0L) context.getString(R.string.widget_today) else next.days.toString(),
                style = TextStyle(color = white, fontSize = 38.sp, fontWeight = FontWeight.Bold),
            )
            if (next.days > 0L) {
                Spacer(GlanceModifier.width(6.dp))
                Text(
                    context.resources.getQuantityString(R.plurals.unit_days_plural, next.days.toInt()),
                    style = TextStyle(color = white, fontSize = 14.sp),
                    modifier = GlanceModifier.padding(bottom = 6.dp),
                )
            }
        }
        Text(next.dateText, maxLines = 1, style = TextStyle(color = muted, fontSize = 11.sp))
        next.readinessPercent?.let {
            Text(context.getString(R.string.widget_ready, it), style = TextStyle(color = accent, fontSize = 11.sp, fontWeight = FontWeight.Medium))
        }
        exams.drop(1).forEach { exam ->
            Spacer(GlanceModifier.height(4.dp))
            Row(modifier = GlanceModifier.fillMaxWidth()) {
                Text(exam.title, maxLines = 1, style = TextStyle(color = white, fontSize = 12.sp), modifier = GlanceModifier.defaultWeight())
                Text(
                    context.resources.getQuantityString(R.plurals.days_short, exam.days.toInt(), exam.days.toInt()),
                    style = TextStyle(color = muted, fontSize = 12.sp),
                )
            }
        }
    }
}
