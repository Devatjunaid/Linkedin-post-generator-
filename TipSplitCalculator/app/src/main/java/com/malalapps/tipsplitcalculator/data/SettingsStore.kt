package com.malalapps.tipsplitcalculator.data

import android.content.Context

enum class ThemeMode(val label: String) { SYSTEM("System"), LIGHT("Light"), DARK("Dark") }

/** Small SharedPreferences wrapper. All data stays on the device. */
class SettingsStore(context: Context) {
    private val prefs = context.getSharedPreferences("tip_split_prefs", Context.MODE_PRIVATE)

    var countryCode: String?
        get() = prefs.getString("country", null)
        set(v) = prefs.edit().putString("country", v).apply()

    var defaultTip: Double
        get() = prefs.getFloat("default_tip", -1f).toDouble()
        set(v) = prefs.edit().putFloat("default_tip", v.toFloat()).apply()

    var roundMode: RoundMode
        get() = runCatching { RoundMode.valueOf(prefs.getString("round", "NONE")!!) }.getOrDefault(RoundMode.NONE)
        set(v) = prefs.edit().putString("round", v.name).apply()

    var themeMode: ThemeMode
        get() = runCatching { ThemeMode.valueOf(prefs.getString("theme", "LIGHT")!!) }.getOrDefault(ThemeMode.LIGHT)
        set(v) = prefs.edit().putString("theme", v.name).apply()

    var haptics: Boolean
        get() = prefs.getBoolean("haptics", true)
        set(v) = prefs.edit().putBoolean("haptics", v).apply()

    var tipOnPreTax: Boolean
        get() = prefs.getBoolean("pre_tax", true)
        set(v) = prefs.edit().putBoolean("pre_tax", v).apply()

    var history: List<HistoryEntry>
        get() = HistoryEntry.listFromJson(prefs.getString("history", null))
        set(v) = prefs.edit().putString("history", HistoryEntry.listToJson(v)).apply()
}
