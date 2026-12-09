package app.homeupkeep.maintenancelog.work

import android.Manifest
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import androidx.work.CoroutineWorker
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import app.homeupkeep.maintenancelog.HomeUpkeepApp
import app.homeupkeep.maintenancelog.MainActivity
import app.homeupkeep.maintenancelog.R
import kotlinx.coroutines.flow.first
import java.time.Duration
import java.time.LocalDate
import java.time.LocalDateTime
import java.util.concurrent.TimeUnit

class ReminderWorker(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {

    override suspend fun doWork(): Result {
        val app = applicationContext as HomeUpkeepApp
        val settings = app.settingsStore.settings.first()
        if (!settings.remindersOn) return Result.success()
        if (ContextCompat.checkSelfPermission(app, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED &&
            android.os.Build.VERSION.SDK_INT >= 33
        ) return Result.success()

        val today = LocalDate.now().toEpochDay()
        val vehicles = app.database.vehicles().all().associateBy { it.id }
        val tasks = app.repository.activeTasks()
        val overdue = tasks.filter { t ->
            t.nextDue < today || (t.nextDueMileage != null && t.vehicleId != null &&
                (vehicles[t.vehicleId]?.odometer ?: 0) >= t.nextDueMileage)
        }
        val dueToday = tasks.filter { it.nextDue == today && it !in overdue }
        if (overdue.isEmpty() && dueToday.isEmpty()) return Result.success()

        val title = when {
            overdue.isNotEmpty() && dueToday.isNotEmpty() -> "${overdue.size} overdue · ${dueToday.size} due today"
            overdue.isNotEmpty() -> if (overdue.size == 1) "1 task is overdue" else "${overdue.size} tasks are overdue"
            else -> if (dueToday.size == 1) "1 task due today" else "${dueToday.size} tasks due today"
        }
        val lines = (overdue + dueToday).take(5).map { it.title }
        val intent = PendingIntent.getActivity(
            app, 0, Intent(app, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP),
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )
        val style = NotificationCompat.InboxStyle().also { s -> lines.forEach { s.addLine(it) } }
        val n = NotificationCompat.Builder(app, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_notification)
            .setColor(0xFF1D5C96.toInt())
            .setContentTitle(title)
            .setContentText(lines.joinToString(" • "))
            .setStyle(style)
            .setContentIntent(intent)
            .setAutoCancel(true)
            .build()
        runCatching { NotificationManagerCompat.from(app).notify(NOTIFICATION_ID, n) }
        return Result.success()
    }

    companion object {
        const val CHANNEL_ID = "reminders"
        private const val NOTIFICATION_ID = 4101
        private const val WORK_NAME = "daily_reminders"

        fun schedule(context: Context, hour: Int) {
            val now = LocalDateTime.now()
            var next = now.toLocalDate().atTime(hour, 0)
            if (!next.isAfter(now)) next = next.plusDays(1)
            val delay = Duration.between(now, next).toMinutes()
            val req = PeriodicWorkRequestBuilder<ReminderWorker>(1, TimeUnit.DAYS)
                .setInitialDelay(delay, TimeUnit.MINUTES)
                .build()
            WorkManager.getInstance(context).enqueueUniquePeriodicWork(WORK_NAME, ExistingPeriodicWorkPolicy.UPDATE, req)
        }

        fun cancel(context: Context) = WorkManager.getInstance(context).cancelUniqueWork(WORK_NAME)
    }
}
