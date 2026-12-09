package app.homeupkeep.maintenancelog.ui.tasks

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AttachMoney
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Snooze
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SegmentedButton
import androidx.compose.material3.SegmentedButtonDefaults
import androidx.compose.material3.SingleChoiceSegmentedButtonRow
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import app.homeupkeep.maintenancelog.data.Category
import app.homeupkeep.maintenancelog.data.IntervalUnit
import app.homeupkeep.maintenancelog.data.MaintenanceTask
import app.homeupkeep.maintenancelog.data.Priority
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.components.CategoryDropdown
import app.homeupkeep.maintenancelog.ui.components.ConfirmDialog
import app.homeupkeep.maintenancelog.ui.components.DateField
import app.homeupkeep.maintenancelog.ui.components.DropdownField
import app.homeupkeep.maintenancelog.ui.components.Field
import app.homeupkeep.maintenancelog.ui.components.FormTopBar
import app.homeupkeep.maintenancelog.ui.components.RecordRow
import app.homeupkeep.maintenancelog.ui.theme.Brand
import java.time.LocalDate

@Composable
fun TaskEditScreen(vm: AppViewModel, id: Long, presetVehicleId: Long, presetScope: Scope, onBack: () -> Unit, onComplete: (Long) -> Unit = {}) {
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val records by vm.records.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val unit = settings?.distanceUnit?.short ?: "mi"

    var existing by remember { mutableStateOf<MaintenanceTask?>(null) }
    var loaded by remember { mutableStateOf(id == 0L) }
    var title by remember { mutableStateOf("") }
    var scope by remember { mutableStateOf(if (presetVehicleId != 0L) Scope.VEHICLE else presetScope) }
    var vehicleId by remember { mutableStateOf(presetVehicleId.takeIf { it != 0L }) }
    var category by remember { mutableStateOf(if (scope == Scope.VEHICLE) Category.OIL_FLUIDS else Category.HVAC) }
    var intervalValue by remember { mutableStateOf("3") }
    var intervalUnit by remember { mutableStateOf(IntervalUnit.MONTHS) }
    var mileage by remember { mutableStateOf("") }
    var nextDue by remember { mutableStateOf<LocalDate?>(LocalDate.now().plusMonths(3)) }
    var nextDueMileage by remember { mutableStateOf("") }
    var priority by remember { mutableStateOf(Priority.NORMAL) }
    var cost by remember { mutableStateOf("") }
    var notes by remember { mutableStateOf("") }
    var confirmDelete by remember { mutableStateOf(false) }
    var snoozeMenu by remember { mutableStateOf(false) }
    var showErrors by remember { mutableStateOf(false) }

    LaunchedEffect(id) {
        if (id != 0L) {
            vm.repo.getTask(id)?.let { t ->
                existing = t; title = t.title; scope = t.scope; vehicleId = t.vehicleId; category = t.category
                intervalValue = t.intervalValue.toString(); intervalUnit = t.intervalUnit
                mileage = t.mileageInterval?.toString() ?: ""; nextDue = t.dueDate
                nextDueMileage = t.nextDueMileage?.toString() ?: ""; priority = t.priority
                cost = t.estimatedCost?.let { Fmt.decimal(it, 2) } ?: ""; notes = t.notes
            }
            loaded = true
        }
    }
    LaunchedEffect(vehicles, scope) {
        if (scope == Scope.VEHICLE && vehicleId == null) vehicleId = vehicles.firstOrNull()?.id
    }

    fun save() {
        if (title.isBlank() || nextDue == null || (scope == Scope.VEHICLE && vehicleId == null)) { showErrors = true; return }
        val base = existing ?: MaintenanceTask(title = "", category = category, scope = scope, nextDue = 0)
        vm.saveTask(
            base.copy(
                title = title.trim(), category = category, scope = scope,
                vehicleId = if (scope == Scope.VEHICLE) vehicleId else null,
                intervalValue = Fmt.parseInt(intervalValue)?.coerceAtLeast(1) ?: 1, intervalUnit = intervalUnit,
                mileageInterval = if (scope == Scope.VEHICLE) Fmt.parseInt(mileage) else null,
                nextDue = nextDue!!.toEpochDay(),
                nextDueMileage = if (scope == Scope.VEHICLE) Fmt.parseInt(nextDueMileage) ?: run {
                    val m = Fmt.parseInt(mileage); val odo = vehicles.find { it.id == vehicleId }?.odometer
                    if (m != null && odo != null && existing == null) odo + m else null
                } else null,
                priority = priority, estimatedCost = Fmt.parseMoney(cost), notes = notes.trim(),
            )
        )
        onBack()
    }

    Scaffold(
        topBar = {
            FormTopBar(if (id == 0L) "New task" else "Edit task", onBack) {
                existing?.let { t ->
                    IconButton(onClick = { snoozeMenu = true }) { Icon(Icons.Filled.Snooze, "Snooze") }
                    DropdownMenu(snoozeMenu, onDismissRequest = { snoozeMenu = false }) {
                        listOf(3L to "3 days", 7L to "1 week", 14L to "2 weeks", 30L to "1 month").forEach { (d, l) ->
                            DropdownMenuItem(text = { Text("Snooze $l") }, onClick = { vm.snooze(t, d); snoozeMenu = false; onBack() })
                        }
                    }
                    IconButton(onClick = { confirmDelete = true }) { Icon(Icons.Filled.Delete, "Delete") }
                }
                TextButton(onClick = ::save) { Text("Save") }
            }
        },
    ) { pad ->
        if (!loaded) return@Scaffold
        Column(
            Modifier.fillMaxSize().padding(pad).imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            Spacer(Modifier.height(4.dp))
            SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                Scope.entries.forEachIndexed { i, sc ->
                    SegmentedButton(
                        selected = scope == sc,
                        onClick = {
                            scope = sc
                            if (category.scope != sc && category != Category.OTHER) category = Category.forScope(sc).first()
                        },
                        shape = SegmentedButtonDefaults.itemShape(i, 2),
                    ) { Text(if (sc == Scope.HOME) "Home" else "Vehicle") }
                }
            }
            Field(title, { title = it }, "Task name", isError = showErrors && title.isBlank(), supporting = if (showErrors && title.isBlank()) "Required" else null)
            if (scope == Scope.VEHICLE) {
                if (vehicles.isEmpty()) {
                    Text("Add a vehicle in the Garage tab first.", color = MaterialTheme.colorScheme.error, style = MaterialTheme.typography.bodyMedium)
                } else {
                    DropdownField("Vehicle", vehicles.find { it.id == vehicleId } ?: vehicles.first(), vehicles, { it.title }, { vehicleId = it.id })
                }
            }
            CategoryDropdown(category, Category.forScope(scope), { category = it })

            Text("Repeats", style = MaterialTheme.typography.titleSmall)
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp), verticalAlignment = Alignment.CenterVertically) {
                if (intervalUnit != IntervalUnit.NONE) {
                    Field(intervalValue, { intervalValue = it.filter(Char::isDigit).take(3) }, "Every", Modifier.weight(0.8f), keyboard = KeyboardType.Number)
                }
                DropdownField("Unit", intervalUnit, IntervalUnit.entries, { it.label }, { intervalUnit = it }, Modifier.weight(1.2f))
            }
            if (scope == Scope.VEHICLE) {
                Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    Field(mileage, { mileage = it.filter(Char::isDigit).take(7) }, "Or every", Modifier.weight(1f), keyboard = KeyboardType.Number, suffix = unit)
                    Field(nextDueMileage, { nextDueMileage = it.filter(Char::isDigit).take(7) }, "Next due at", Modifier.weight(1f), keyboard = KeyboardType.Number, suffix = unit)
                }
            }
            DateField("Next due date", nextDue, { nextDue = it })

            Text("Priority", style = MaterialTheme.typography.titleSmall)
            SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                Priority.entries.forEachIndexed { i, p ->
                    SegmentedButton(selected = priority == p, onClick = { priority = p }, shape = SegmentedButtonDefaults.itemShape(i, Priority.entries.size)) { Text(p.label) }
                }
            }
            Field(cost, { cost = it }, "Estimated cost", keyboard = KeyboardType.Decimal, leading = Icons.Filled.AttachMoney)
            Field(notes, { notes = it }, "Notes, part numbers, filter size…", singleLine = false, minLines = 3)

            existing?.let { t ->
                Button(
                    onClick = { onComplete(t.id) }, modifier = Modifier.fillMaxWidth().height(52.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Brand.Success),
                ) {
                    Icon(Icons.Filled.CheckCircle, null, Modifier.size(20.dp)); Spacer(Modifier.width(8.dp)); Text("Mark as done")
                }
                val history = records.filter { it.taskId == t.id }
                if (history.isNotEmpty()) {
                    Text("History", style = MaterialTheme.typography.titleSmall)
                    history.forEach { r -> RecordRow(r, null, onClick = {}) }
                }
            }
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }

    if (confirmDelete) {
        ConfirmDialog(
            "Delete task?", "This removes the reminder. Past service records stay in your history.", "Delete",
            onConfirm = { existing?.let(vm::deleteTask); onBack() }, onDismiss = { confirmDelete = false }, icon = Icons.Filled.Delete,
        )
    }
}

