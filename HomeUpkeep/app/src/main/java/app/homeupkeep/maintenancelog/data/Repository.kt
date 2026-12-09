package app.homeupkeep.maintenancelog.data

import android.content.Context
import android.net.Uri
import androidx.room.withTransaction
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import java.io.File
import java.time.LocalDate
import java.util.UUID

class Repository(private val context: Context, private val db: AppDatabase) {

    val vehicles = db.vehicles().observeAll()
    val tasks = db.tasks().observeActive()
    val records = db.records().observeAll()
    val fuel = db.fuel().observeAll()
    val assets = db.assets().observeAll()
    val contractors = db.contractors().observeAll()
    val checklist = db.checklist().observeAll()

    fun vehicle(id: Long) = db.vehicles().observe(id)

    suspend fun seedIfNeeded() {
        if (db.checklist().count() == 0) db.checklist().insertAll(Presets.seasonalItems())
    }

    // ---- Vehicles
    suspend fun saveVehicle(v: Vehicle): Long = db.vehicles().upsert(v).let { if (v.id != 0L) v.id else it }
    suspend fun getVehicle(id: Long) = db.vehicles().get(id)
    suspend fun deleteVehicle(v: Vehicle) = db.withTransaction {
        db.tasks().deleteForVehicle(v.id)
        db.records().deleteForVehicle(v.id)
        db.fuel().deleteForVehicle(v.id)
        db.vehicles().delete(v)
    }

    // ---- Tasks
    suspend fun saveTask(t: MaintenanceTask): Long = db.tasks().upsert(t).let { if (t.id != 0L) t.id else it }
    suspend fun getTask(id: Long) = db.tasks().get(id)
    suspend fun deleteTask(t: MaintenanceTask) = db.tasks().delete(t)
    suspend fun activeTasks() = db.tasks().active()

    suspend fun addFromTemplate(t: TaskTemplate, vehicleId: Long? = null, odometer: Int? = null): Long {
        val next = t.intervalUnit.advance(LocalDate.now(), t.intervalValue)
        return saveTask(
            MaintenanceTask(
                title = t.title, category = t.category, scope = t.scope, notes = t.tip,
                vehicleId = vehicleId, intervalValue = t.intervalValue, intervalUnit = t.intervalUnit,
                mileageInterval = if (vehicleId != null) t.mileageInterval else null,
                nextDue = next.toEpochDay(),
                nextDueMileage = if (vehicleId != null && t.mileageInterval != null && odometer != null) odometer + t.mileageInterval else null,
                priority = t.priority, estimatedCost = t.estimatedCost,
            )
        )
    }

    /** Logs a service record for the task and rolls the task forward to its next due date. */
    suspend fun completeTask(
        task: MaintenanceTask, date: LocalDate, cost: Double, provider: String,
        odometer: Int?, diy: Boolean, notes: String, receiptPath: String?,
    ) = db.withTransaction {
        db.records().upsert(
            ServiceRecord(
                title = task.title, category = task.category, scope = task.scope, date = date.toEpochDay(),
                cost = cost, provider = provider, vehicleId = task.vehicleId, assetId = task.assetId,
                taskId = task.id, odometer = odometer, diy = diy, notes = notes, receiptPath = receiptPath,
            )
        )
        if (odometer != null && task.vehicleId != null) db.vehicles().bumpOdometer(task.vehicleId, odometer)
        if (task.isRecurring) {
            val next = if (task.intervalUnit == IntervalUnit.NONE) date.plusYears(10) else task.intervalUnit.advance(date, task.intervalValue)
            db.tasks().upsert(
                task.copy(
                    nextDue = next.toEpochDay(),
                    nextDueMileage = if (task.mileageInterval != null && odometer != null) odometer + task.mileageInterval else task.nextDueMileage,
                    lastDone = date.toEpochDay(),
                )
            )
        } else {
            db.tasks().upsert(task.copy(archived = true, lastDone = date.toEpochDay()))
        }
    }

    suspend fun snoozeTask(task: MaintenanceTask, days: Long) =
        db.tasks().upsert(task.copy(nextDue = maxOf(task.nextDue, LocalDate.now().toEpochDay()) + days))

    // ---- Records
    suspend fun saveRecord(r: ServiceRecord): Long {
        val id = db.records().upsert(r).let { if (r.id != 0L) r.id else it }
        if (r.odometer != null && r.vehicleId != null) db.vehicles().bumpOdometer(r.vehicleId, r.odometer)
        return id
    }
    suspend fun getRecord(id: Long) = db.records().get(id)
    suspend fun deleteRecord(r: ServiceRecord) = db.records().delete(r)

    // ---- Fuel
    suspend fun saveFuel(f: FuelEntry): Long {
        val id = db.fuel().upsert(f)
        db.vehicles().bumpOdometer(f.vehicleId, f.odometer)
        return id
    }
    suspend fun getFuel(id: Long) = db.fuel().get(id)
    suspend fun deleteFuel(f: FuelEntry) = db.fuel().delete(f)

    // ---- Assets
    suspend fun saveAsset(a: HomeAsset) = db.assets().upsert(a)
    suspend fun getAsset(id: Long) = db.assets().get(id)
    suspend fun deleteAsset(a: HomeAsset) = db.assets().delete(a)

    // ---- Contractors
    suspend fun saveContractor(c: Contractor) = db.contractors().upsert(c)
    suspend fun getContractor(id: Long) = db.contractors().get(id)
    suspend fun deleteContractor(c: Contractor) = db.contractors().delete(c)

    // ---- Checklist
    suspend fun saveChecklist(c: ChecklistItem) = db.checklist().upsert(c)
    suspend fun deleteChecklist(c: ChecklistItem) = db.checklist().delete(c)
    suspend fun resetSeason(s: Season) = db.checklist().resetSeason(s)

    // ---- Photos
    /** Copies a picked image into private storage so it survives the picker's temporary grant. */
    fun importPhoto(uri: Uri): String? = runCatching {
        val dir = File(context.filesDir, "photos").apply { mkdirs() }
        val file = File(dir, "${UUID.randomUUID()}.jpg")
        context.contentResolver.openInputStream(uri)?.use { input -> file.outputStream().use { input.copyTo(it) } }
        file.absolutePath
    }.getOrNull()

    // ---- Backup
    private val json = Json { ignoreUnknownKeys = true; prettyPrint = true }

    suspend fun exportJson(): String = json.encodeToString(
        BackupBundle(
            vehicles = db.vehicles().all(), tasks = db.tasks().all(), records = db.records().all(),
            fuel = db.fuel().all(), assets = db.assets().all(), contractors = db.contractors().all(),
            checklist = db.checklist().all(),
        )
    )

    suspend fun importJson(text: String) {
        val b = json.decodeFromString<BackupBundle>(text)
        db.withTransaction {
            clearAllInternal()
            db.vehicles().insertAll(b.vehicles)
            db.tasks().insertAll(b.tasks)
            db.records().insertAll(b.records)
            db.fuel().insertAll(b.fuel)
            db.assets().insertAll(b.assets)
            db.contractors().insertAll(b.contractors)
            db.checklist().insertAll(b.checklist)
        }
    }

    suspend fun exportRecordsCsv(): String {
        val vehicles = db.vehicles().all().associateBy { it.id }
        val sb = StringBuilder("Date,Title,Category,Vehicle,Cost,Provider,Odometer,DIY,Notes\n")
        db.records().all().sortedByDescending { it.date }.forEach { r ->
            fun q(s: String) = "\"" + s.replace("\"", "\"\"") + "\""
            sb.append(r.localDate).append(',')
                .append(q(r.title)).append(',')
                .append(q(r.category.label)).append(',')
                .append(q(r.vehicleId?.let { vehicles[it]?.title } ?: "")).append(',')
                .append(String.format(java.util.Locale.US, "%.2f", r.cost)).append(',')
                .append(q(r.provider)).append(',')
                .append(r.odometer?.toString() ?: "").append(',')
                .append(if (r.diy) "Yes" else "No").append(',')
                .append(q(r.notes)).append('\n')
        }
        return sb.toString()
    }

    private suspend fun clearAllInternal() {
        db.vehicles().clear(); db.tasks().clear(); db.records().clear(); db.fuel().clear()
        db.assets().clear(); db.contractors().clear(); db.checklist().clear()
    }

    suspend fun clearAll() {
        db.withTransaction {
            clearAllInternal()
            db.checklist().insertAll(Presets.seasonalItems())
        }
        File(context.filesDir, "photos").deleteRecursively()
    }
}
