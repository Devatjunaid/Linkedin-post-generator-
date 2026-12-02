package com.devatjunaid.examclock

import android.app.Application
import com.devatjunaid.examclock.notifications.Notifications
import com.devatjunaid.examclock.notifications.ReminderScheduler
import com.devatjunaid.examclock.widget.ExamCountdownWidget
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.collectLatest
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.launch

class ExamClockApp : Application() {

    lateinit var container: AppContainer
        private set

    val appScope = CoroutineScope(SupervisorJob() + Dispatchers.Default)

    override fun onCreate() {
        super.onCreate()
        AppVisibility.register(this)
        container = AppContainer(this)
        Notifications.createChannels(this)
        appScope.launch {
            val prefs = container.preferences.current()
            if (prefs.onboardingDone) ReminderScheduler.schedule(this@ExamClockApp, prefs.remindersEnabled, prefs.reminderMinuteOfDay)
        }
        // Keep the home-screen widget in step with exams and topics while the app process is alive.
        appScope.launch {
            combine(container.repository.observeExams(), container.repository.observeAllTopics()) { _, _ -> Unit }
                .collectLatest {
                    delay(1_000L) // coalesce bursts of edits
                    ExamCountdownWidget.refresh(this@ExamClockApp)
                }
        }
    }
}
