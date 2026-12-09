package app.homeupkeep.maintenancelog.ui

import android.app.Application
import android.net.Uri
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import app.homeupkeep.maintenancelog.HomeUpkeepApp
import app.homeupkeep.maintenancelog.data.AppSettings
import app.homeupkeep.maintenancelog.data.ChecklistItem
import app.homeupkeep.maintenancelog.data.Contractor
import app.homeupkeep.maintenancelog.data.FuelEntry
import app.homeupkeep.maintenancelog.data.HomeAsset
import app.homeupkeep.maintenancelog.data.MaintenanceTask
import app.homeupkeep.maintenancelog.data.Season
import app.homeupkeep.maintenancelog.data.ServiceRecord
import app.homeupkeep.maintenancelog.data.TaskTemplate
import app.homeupkeep.maintenancelog.data.Vehicle
import app.homeupkeep.maintenancelog.work.ReminderWorker
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.time.LocalDate

class AppViewModel(app: Application) : AndroidViewModel(app) {
    private val container = app as HomeUpkeepApp
    val repo = container.repository
    private val store = container.settingsStore

    private fun <T> kotlinx.coroutines.flow.Flow<T>.state(initial: T): StateFlow<T> =
        stateIn(viewModelScope, SharingStarted.Eagerly, initial)

    val settings: StateFlow<AppSettings?> = store.settings.state(null)
    val vehicles = repo.vehicles.state(emptyList())
    val tasks = repo.tasks.state(emptyList())
    val records = repo.records.state(emptyList())
    val fuel = repo.fuel.state(emptyList())
    val assets = repo.assets.state(emptyList())
    val contractors = repo.contractors.state(emptyList())
    val checklist = repo.checklist.state(emptyList())

    init {
        viewModelScope.launch { repo.seedIfNeeded() }
    }

    private fun io(block: suspend () -> Unit) = viewModelScope.launch(Dispatchers.IO) { block() }

    fun updateSettings(transform: (AppSettings) -> AppSettings) = viewModelScope.launch {
        store.update(transform)
    }

    fun applyReminderSchedule(on: Boolean, hour: Int) {
        val ctx = getApplication<Application>()
        if (on) ReminderWorker.schedule(ctx, hour) else ReminderWorker.cancel(ctx)
    }

    fun saveVehicle(v: Vehicle, then: (Long) -> Unit = {}) = viewModelScope.launch {
        val id = withContext(Dispatchers.IO) { repo.saveVehicle(v) }
        then(id)
    }
    fun deleteVehicle(v: Vehicle) = io { repo.deleteVehicle(v) }

    fun saveTask(t: MaintenanceTask) = io { repo.saveTask(t) }
    fun deleteTask(t: MaintenanceTask) = io { repo.deleteTask(t) }
    fun snooze(t: MaintenanceTask, days: Long) = io { repo.snoozeTask(t, days) }
    fun addTemplate(t: TaskTemplate, vehicleId: Long? = null, odometer: Int? = null) =
        io { repo.addFromTemplate(t, vehicleId, odometer) }

    fun completeTask(
        t: MaintenanceTask, date: LocalDate, cost: Double, provider: String, odometer: Int?,
        diy: Boolean, notes: String, receiptPath: String?,
    ) = io { repo.completeTask(t, date, cost, provider, odometer, diy, notes, receiptPath) }

    fun saveRecord(r: ServiceRecord) = io { repo.saveRecord(r) }
    fun deleteRecord(r: ServiceRecord) = io { repo.deleteRecord(r) }

    fun saveFuel(f: FuelEntry) = io { repo.saveFuel(f) }
    fun deleteFuel(f: FuelEntry) = io { repo.deleteFuel(f) }

    fun saveAsset(a: HomeAsset) = io { repo.saveAsset(a) }
    fun deleteAsset(a: HomeAsset) = io { repo.deleteAsset(a) }

    fun saveContractor(c: Contractor) = io { repo.saveContractor(c) }
    fun deleteContractor(c: Contractor) = io { repo.deleteContractor(c) }

    fun saveChecklist(c: ChecklistItem) = io { repo.saveChecklist(c) }
    fun deleteChecklist(c: ChecklistItem) = io { repo.deleteChecklist(c) }
    fun resetSeason(s: Season) = io { repo.resetSeason(s) }

    suspend fun importPhoto(uri: Uri): String? = withContext(Dispatchers.IO) { repo.importPhoto(uri) }

    suspend fun exportJson() = withContext(Dispatchers.IO) { repo.exportJson() }
    suspend fun exportCsv() = withContext(Dispatchers.IO) { repo.exportRecordsCsv() }
    suspend fun importJson(text: String) = withContext(Dispatchers.IO) { runCatching { repo.importJson(text) } }
    fun clearAll() = io { repo.clearAll() }
}
