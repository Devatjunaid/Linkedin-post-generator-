package app.homeupkeep.maintenancelog.data

import android.content.Context
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

enum class ThemeMode(val label: String) { SYSTEM("System default"), LIGHT("Light"), DARK("Dark") }
enum class DistanceUnit(val short: String, val long: String, val fuel: String, val economy: String) {
    MILES("mi", "Miles", "gal", "MPG"),
    KILOMETERS("km", "Kilometers", "L", "km/L"),
}

data class AppSettings(
    val onboarded: Boolean = false,
    val ownerName: String = "",
    val homeName: String = "My Home",
    val themeMode: ThemeMode = ThemeMode.SYSTEM,
    val dynamicColor: Boolean = false,
    val distanceUnit: DistanceUnit = DistanceUnit.MILES,
    val currency: String = "USD",
    val remindersOn: Boolean = true,
    val reminderHour: Int = 9,
    val dueSoonDays: Int = 14,
    val yearBuilt: String = "",
)

private val Context.dataStore by preferencesDataStore("settings")

class SettingsStore(private val context: Context) {
    private object K {
        val onboarded = booleanPreferencesKey("onboarded")
        val ownerName = stringPreferencesKey("owner_name")
        val homeName = stringPreferencesKey("home_name")
        val theme = stringPreferencesKey("theme")
        val dynamic = booleanPreferencesKey("dynamic")
        val distance = stringPreferencesKey("distance")
        val currency = stringPreferencesKey("currency")
        val reminders = booleanPreferencesKey("reminders")
        val reminderHour = intPreferencesKey("reminder_hour")
        val dueSoon = intPreferencesKey("due_soon")
        val yearBuilt = stringPreferencesKey("year_built")
    }

    val settings: Flow<AppSettings> = context.dataStore.data.map { p ->
        read(p)
    }


    private fun read(p: Preferences) = AppSettings(
        onboarded = p[K.onboarded] ?: false,
        ownerName = p[K.ownerName] ?: "",
        homeName = p[K.homeName] ?: "My Home",
        themeMode = p[K.theme]?.let { runCatching { ThemeMode.valueOf(it) }.getOrNull() } ?: ThemeMode.SYSTEM,
        dynamicColor = p[K.dynamic] ?: false,
        distanceUnit = p[K.distance]?.let { runCatching { DistanceUnit.valueOf(it) }.getOrNull() } ?: DistanceUnit.MILES,
        currency = p[K.currency] ?: "USD",
        remindersOn = p[K.reminders] ?: true,
        reminderHour = p[K.reminderHour] ?: 9,
        dueSoonDays = p[K.dueSoon] ?: 14,
        yearBuilt = p[K.yearBuilt] ?: "",
    )

    suspend fun update(transform: (AppSettings) -> AppSettings) {
        context.dataStore.edit { p ->
            val cur = read(p)
            val n = transform(cur)
            p[K.onboarded] = n.onboarded
            p[K.ownerName] = n.ownerName
            p[K.homeName] = n.homeName
            p[K.theme] = n.themeMode.name
            p[K.dynamic] = n.dynamicColor
            p[K.distance] = n.distanceUnit.name
            p[K.currency] = n.currency
            p[K.reminders] = n.remindersOn
            p[K.reminderHour] = n.reminderHour
            p[K.dueSoon] = n.dueSoonDays
            p[K.yearBuilt] = n.yearBuilt
        }
    }
}
