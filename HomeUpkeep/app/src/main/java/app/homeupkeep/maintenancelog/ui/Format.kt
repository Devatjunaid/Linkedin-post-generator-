package app.homeupkeep.maintenancelog.ui

import app.homeupkeep.maintenancelog.data.MaintenanceTask
import app.homeupkeep.maintenancelog.data.Vehicle
import java.text.NumberFormat
import java.time.LocalDate
import java.time.format.DateTimeFormatter
import java.time.temporal.ChronoUnit
import java.util.Currency
import java.util.Locale

object Fmt {
    private val dateFmt = DateTimeFormatter.ofPattern("MMM d, yyyy", Locale.US)
    private val shortFmt = DateTimeFormatter.ofPattern("MMM d", Locale.US)
    private val monthFmt = DateTimeFormatter.ofPattern("MMMM yyyy", Locale.US)

    var currencyCode: String = "USD"

    fun money(v: Double, decimals: Boolean = true): String {
        val f = NumberFormat.getCurrencyInstance(Locale.US)
        runCatching { f.currency = Currency.getInstance(currencyCode) }
        if (!decimals) { f.maximumFractionDigits = 0; f.minimumFractionDigits = 0 }
        return f.format(v)
    }

    fun number(v: Int): String = NumberFormat.getIntegerInstance(Locale.US).format(v)
    fun decimal(v: Double, digits: Int = 1): String = String.format(Locale.US, "%.${digits}f", v)

    fun date(d: LocalDate): String = d.format(dateFmt)
    fun date(epochDay: Long): String = date(LocalDate.ofEpochDay(epochDay))
    fun short(d: LocalDate): String = d.format(shortFmt)
    fun month(d: LocalDate): String = d.format(monthFmt)

    fun relative(d: LocalDate, today: LocalDate = LocalDate.now()): String {
        val days = ChronoUnit.DAYS.between(today, d)
        return when {
            days == 0L -> "Due today"
            days == 1L -> "Due tomorrow"
            days == -1L -> "1 day overdue"
            days < 0 -> "${-days} days overdue"
            days < 14 -> "Due in $days days"
            days < 60 -> "Due in ${days / 7} weeks"
            else -> "Due ${short(d)}${if (d.year != today.year) ", ${d.year}" else ""}"
        }
    }

    fun parseMoney(s: String): Double? = s.replace(",", "").replace("$", "").trim().toDoubleOrNull()
    fun parseInt(s: String): Int? = s.replace(",", "").trim().toIntOrNull()
}

enum class DueState { OVERDUE, DUE_SOON, UPCOMING }

fun MaintenanceTask.state(vehicles: Map<Long, Vehicle>, dueSoonDays: Int, today: LocalDate = LocalDate.now()): DueState {
    val odo = vehicleId?.let { vehicles[it]?.odometer }
    if (nextDueMileage != null && odo != null) {
        if (odo >= nextDueMileage) return DueState.OVERDUE
        if (nextDueMileage - odo <= 500) return DueState.DUE_SOON
    }
    val days = ChronoUnit.DAYS.between(today, dueDate)
    return when {
        days < 0 -> DueState.OVERDUE
        days <= dueSoonDays -> DueState.DUE_SOON
        else -> DueState.UPCOMING
    }
}

fun MaintenanceTask.intervalText(unit: String = "mi"): String {
    val parts = mutableListOf<String>()
    if (intervalUnit != app.homeupkeep.maintenancelog.data.IntervalUnit.NONE) {
        parts += if (intervalValue == 1) "Every ${intervalUnit.singular}" else "Every $intervalValue ${intervalUnit.label.lowercase()}"
    }
    mileageInterval?.let { parts += "${Fmt.number(it)} $unit" }
    return if (parts.isEmpty()) "One-time" else parts.joinToString(" or ")
}
