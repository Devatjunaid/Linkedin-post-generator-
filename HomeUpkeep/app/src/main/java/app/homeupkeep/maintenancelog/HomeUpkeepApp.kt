package app.homeupkeep.maintenancelog

import android.app.Application
import android.app.NotificationChannel
import android.app.NotificationManager
import app.homeupkeep.maintenancelog.data.AppDatabase
import app.homeupkeep.maintenancelog.data.Repository
import app.homeupkeep.maintenancelog.data.SettingsStore
import app.homeupkeep.maintenancelog.work.ReminderWorker

class HomeUpkeepApp : Application() {
    val database by lazy { AppDatabase.build(this) }
    val repository by lazy { Repository(this, database) }
    val settingsStore by lazy { SettingsStore(this) }

    override fun onCreate() {
        super.onCreate()
        val channel = NotificationChannel(
            ReminderWorker.CHANNEL_ID, getString(R.string.channel_reminders), NotificationManager.IMPORTANCE_DEFAULT,
        ).apply { description = getString(R.string.channel_reminders_desc) }
        getSystemService(NotificationManager::class.java).createNotificationChannel(channel)
    }
}
