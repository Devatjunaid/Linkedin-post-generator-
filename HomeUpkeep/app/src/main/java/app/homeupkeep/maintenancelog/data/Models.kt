package app.homeupkeep.maintenancelog.data

import androidx.room.Entity
import androidx.room.Index
import androidx.room.PrimaryKey
import kotlinx.serialization.Serializable
import java.time.LocalDate

/** Where a task or record belongs. */
enum class Scope { HOME, VEHICLE }

enum class Category(val label: String, val scope: Scope, val color: Long) {
    HVAC("Heating & Cooling", Scope.HOME, 0xFFE4572E),
    PLUMBING("Plumbing", Scope.HOME, 0xFF2E86DE),
    ELECTRICAL("Electrical", Scope.HOME, 0xFFF4A63A),
    APPLIANCES("Appliances", Scope.HOME, 0xFF7E57C2),
    ROOF_GUTTERS("Roof & Gutters", Scope.HOME, 0xFF6D4C41),
    EXTERIOR("Exterior & Siding", Scope.HOME, 0xFF546E7A),
    LAWN_GARDEN("Lawn & Garden", Scope.HOME, 0xFF43A047),
    INTERIOR("Interior & Paint", Scope.HOME, 0xFFEC407A),
    SAFETY("Safety & Security", Scope.HOME, 0xFFD32F2F),
    POOL_SPA("Pool & Spa", Scope.HOME, 0xFF00ACC1),
    PEST("Pest Control", Scope.HOME, 0xFF8D6E63),
    CLEANING("Cleaning", Scope.HOME, 0xFF26A69A),
    GARAGE("Garage & Driveway", Scope.HOME, 0xFF5C6BC0),
    OIL_FLUIDS("Oil & Fluids", Scope.VEHICLE, 0xFFFFB300),
    TIRES_BRAKES("Tires & Brakes", Scope.VEHICLE, 0xFF455A64),
    ENGINE("Engine & Filters", Scope.VEHICLE, 0xFFEF6C00),
    BATTERY("Battery & Electrical", Scope.VEHICLE, 0xFF3949AB),
    INSPECTION("Inspection & Registration", Scope.VEHICLE, 0xFF00897B),
    DETAILING("Wash & Detailing", Scope.VEHICLE, 0xFF039BE5),
    REPAIR("Repairs", Scope.VEHICLE, 0xFFC62828),
    OTHER("Other", Scope.HOME, 0xFF78909C);

    companion object {
        fun forScope(scope: Scope) = entries.filter { it.scope == scope || it == OTHER }
    }
}

enum class IntervalUnit(val label: String, val singular: String) {
    NONE("One-time", "once"),
    DAYS("Days", "day"),
    WEEKS("Weeks", "week"),
    MONTHS("Months", "month"),
    YEARS("Years", "year");

    fun advance(from: LocalDate, value: Int): LocalDate = when (this) {
        NONE -> from
        DAYS -> from.plusDays(value.toLong())
        WEEKS -> from.plusWeeks(value.toLong())
        MONTHS -> from.plusMonths(value.toLong())
        YEARS -> from.plusYears(value.toLong())
    }
}

enum class Priority(val label: String) { LOW("Low"), NORMAL("Normal"), HIGH("High") }

enum class Season(val label: String, val months: String) {
    SPRING("Spring", "Mar – May"),
    SUMMER("Summer", "Jun – Aug"),
    FALL("Fall", "Sep – Nov"),
    WINTER("Winter", "Dec – Feb");

    companion object {
        fun current(date: LocalDate = LocalDate.now()): Season = when (date.monthValue) {
            3, 4, 5 -> SPRING
            6, 7, 8 -> SUMMER
            9, 10, 11 -> FALL
            else -> WINTER
        }
    }
}

@Serializable
@Entity(tableName = "vehicles")
data class Vehicle(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val nickname: String,
    val year: Int?,
    val make: String,
    val model: String,
    val trim: String = "",
    val vin: String = "",
    val plate: String = "",
    val odometer: Int = 0,
    val color: Long = 0xFF1D5C96,
    val photoPath: String? = null,
    val purchaseDate: Long? = null,
    val insuranceRenewal: Long? = null,
    val registrationRenewal: Long? = null,
    val notes: String = "",
) {
    val title: String get() = nickname.ifBlank { listOfNotNull(year?.toString(), make, model).joinToString(" ") }
    val subtitle: String get() = listOfNotNull(year?.toString(), make.ifBlank { null }, model.ifBlank { null }, trim.ifBlank { null }).joinToString(" ")
}

@Serializable
@Entity(tableName = "tasks", indices = [Index("vehicleId"), Index("assetId")])
data class MaintenanceTask(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val title: String,
    val category: Category,
    val scope: Scope,
    val notes: String = "",
    val vehicleId: Long? = null,
    val assetId: Long? = null,
    val intervalValue: Int = 3,
    val intervalUnit: IntervalUnit = IntervalUnit.MONTHS,
    val mileageInterval: Int? = null,
    val nextDue: Long, // epoch day
    val nextDueMileage: Int? = null,
    val priority: Priority = Priority.NORMAL,
    val estimatedCost: Double? = null,
    val lastDone: Long? = null,
    val archived: Boolean = false,
    val createdAt: Long = System.currentTimeMillis(),
) {
    val dueDate: LocalDate get() = LocalDate.ofEpochDay(nextDue)
    val isRecurring: Boolean get() = intervalUnit != IntervalUnit.NONE || mileageInterval != null
}

@Serializable
@Entity(tableName = "records", indices = [Index("vehicleId"), Index("assetId"), Index("date")])
data class ServiceRecord(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val title: String,
    val category: Category,
    val scope: Scope,
    val date: Long, // epoch day
    val cost: Double = 0.0,
    val provider: String = "",
    val contractorId: Long? = null,
    val vehicleId: Long? = null,
    val assetId: Long? = null,
    val taskId: Long? = null,
    val odometer: Int? = null,
    val diy: Boolean = false,
    val receiptPath: String? = null,
    val notes: String = "",
) {
    val localDate: LocalDate get() = LocalDate.ofEpochDay(date)
}

@Serializable
@Entity(tableName = "fuel", indices = [Index("vehicleId")])
data class FuelEntry(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val vehicleId: Long,
    val date: Long,
    val odometer: Int,
    val gallons: Double,
    val pricePerGallon: Double,
    val fullTank: Boolean = true,
    val station: String = "",
) {
    val total: Double get() = gallons * pricePerGallon
}

@Serializable
@Entity(tableName = "assets")
data class HomeAsset(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val name: String,
    val category: Category,
    val room: String = "",
    val brand: String = "",
    val modelNumber: String = "",
    val serialNumber: String = "",
    val purchaseDate: Long? = null,
    val price: Double? = null,
    val warrantyUntil: Long? = null,
    val photoPath: String? = null,
    val notes: String = "",
)

@Serializable
@Entity(tableName = "contractors")
data class Contractor(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val name: String,
    val trade: String,
    val company: String = "",
    val phone: String = "",
    val email: String = "",
    val website: String = "",
    val rating: Int = 0,
    val favorite: Boolean = false,
    val notes: String = "",
)

@Serializable
@Entity(tableName = "checklist")
data class ChecklistItem(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val season: Season,
    val title: String,
    val detail: String = "",
    val done: Boolean = false,
    val custom: Boolean = false,
    val sort: Int = 0,
)

@Serializable
data class BackupBundle(
    val version: Int = 1,
    val exportedAt: Long = System.currentTimeMillis(),
    val vehicles: List<Vehicle>,
    val tasks: List<MaintenanceTask>,
    val records: List<ServiceRecord>,
    val fuel: List<FuelEntry>,
    val assets: List<HomeAsset>,
    val contractors: List<Contractor>,
    val checklist: List<ChecklistItem>,
)
