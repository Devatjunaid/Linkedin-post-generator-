package app.homeupkeep.maintenancelog.ui.history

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
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AttachMoney
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material.icons.filled.Storefront
import androidx.compose.material3.AssistChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SegmentedButton
import androidx.compose.material3.SegmentedButtonDefaults
import androidx.compose.material3.SingleChoiceSegmentedButtonRow
import androidx.compose.material3.Switch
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
import app.homeupkeep.maintenancelog.data.HomeAsset
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.data.ServiceRecord
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.components.CategoryDropdown
import app.homeupkeep.maintenancelog.ui.components.ConfirmDialog
import app.homeupkeep.maintenancelog.ui.components.DateField
import app.homeupkeep.maintenancelog.ui.components.DropdownField
import app.homeupkeep.maintenancelog.ui.components.Field
import app.homeupkeep.maintenancelog.ui.components.FormTopBar
import app.homeupkeep.maintenancelog.ui.components.PhotoPickerBox
import java.time.LocalDate

private val quickTitles = mapOf(
    Scope.HOME to listOf("HVAC filter", "Plumbing repair", "Gutter cleaning", "Appliance repair", "Lawn service", "Pest control", "Painting"),
    Scope.VEHICLE to listOf("Oil change", "Tire rotation", "New tires", "Brake pads", "Car wash", "Battery", "Inspection"),
)

@Composable
fun RecordEditScreen(vm: AppViewModel, id: Long, presetVehicleId: Long, presetScope: Scope, onBack: () -> Unit) {
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val assets by vm.assets.collectAsStateWithLifecycle()
    val contractors by vm.contractors.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val unit = settings?.distanceUnit?.short ?: "mi"

    var existing by remember { mutableStateOf<ServiceRecord?>(null) }
    var scope by remember { mutableStateOf(if (presetVehicleId != 0L) Scope.VEHICLE else presetScope) }
    var title by remember { mutableStateOf("") }
    var category by remember { mutableStateOf(if (scope == Scope.VEHICLE) Category.OIL_FLUIDS else Category.PLUMBING) }
    var vehicleId by remember { mutableStateOf(presetVehicleId.takeIf { it != 0L }) }
    var assetId by remember { mutableStateOf<Long?>(null) }
    var date by remember { mutableStateOf<LocalDate?>(LocalDate.now()) }
    var cost by remember { mutableStateOf("") }
    var provider by remember { mutableStateOf("") }
    var diy by remember { mutableStateOf(false) }
    var odometer by remember { mutableStateOf("") }
    var notes by remember { mutableStateOf("") }
    var receipt by remember { mutableStateOf<String?>(null) }
    var confirmDelete by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf(false) }

    LaunchedEffect(id) {
        if (id != 0L) vm.repo.getRecord(id)?.let { r ->
            existing = r; scope = r.scope; title = r.title; category = r.category; vehicleId = r.vehicleId; assetId = r.assetId
            date = r.localDate; cost = if (r.cost > 0) Fmt.decimal(r.cost, 2) else ""; provider = r.provider; diy = r.diy
            odometer = r.odometer?.toString() ?: ""; notes = r.notes; receipt = r.receiptPath
        }
    }
    LaunchedEffect(vehicles, scope) { if (scope == Scope.VEHICLE && vehicleId == null) vehicleId = vehicles.firstOrNull()?.id }

    fun save() {
        if (title.isBlank()) { error = true; return }
        vm.saveRecord(
            (existing ?: ServiceRecord(title = "", category = category, scope = scope, date = 0)).copy(
                title = title.trim(), category = category, scope = scope, date = (date ?: LocalDate.now()).toEpochDay(),
                cost = Fmt.parseMoney(cost) ?: 0.0, provider = if (diy) "" else provider.trim(), diy = diy,
                vehicleId = if (scope == Scope.VEHICLE) vehicleId else null, assetId = if (scope == Scope.HOME) assetId else null,
                odometer = if (scope == Scope.VEHICLE) Fmt.parseInt(odometer) else null, notes = notes.trim(), receiptPath = receipt,
            )
        )
        onBack()
    }

    Scaffold(topBar = {
        FormTopBar(if (id == 0L) "Log service" else "Service record", onBack) {
            if (existing != null) IconButton(onClick = { confirmDelete = true }) { Icon(Icons.Filled.Delete, "Delete") }
            TextButton(onClick = ::save) { Text("Save") }
        }
    }) { pad ->
        Column(
            Modifier.fillMaxSize().padding(pad).imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                Scope.entries.forEachIndexed { i, sc ->
                    SegmentedButton(
                        selected = scope == sc, shape = SegmentedButtonDefaults.itemShape(i, 2),
                        onClick = { scope = sc; if (category.scope != sc && category != Category.OTHER) category = Category.forScope(sc).first() },
                    ) { Text(if (sc == Scope.HOME) "Home" else "Vehicle") }
                }
            }
            Field(title, { title = it }, "What was done?", isError = error && title.isBlank(), supporting = if (error && title.isBlank()) "Required" else null)
            if (existing == null) {
                LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(quickTitles[scope].orEmpty()) { q -> AssistChip(onClick = { title = q }, label = { Text(q) }) }
                }
            }
            CategoryDropdown(category, Category.forScope(scope), { category = it })
            if (scope == Scope.VEHICLE && vehicles.isNotEmpty()) {
                DropdownField("Vehicle", vehicles.find { it.id == vehicleId } ?: vehicles.first(), vehicles, { it.title }, { vehicleId = it.id })
                Field(odometer, { odometer = it.filter(Char::isDigit).take(7) }, "Odometer", keyboard = KeyboardType.Number, suffix = unit, leading = Icons.Filled.Speed)
            }
            if (scope == Scope.HOME && assets.isNotEmpty()) {
                val none = HomeAsset(id = -1, name = "None", category = Category.OTHER)
                DropdownField("Related item (optional)", assets.find { it.id == assetId } ?: none, listOf(none) + assets, { it.name }, { assetId = it.id.takeIf { x -> x > 0 } })
            }
            DateField("Date", date, { date = it })
            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                Text("I did it myself", style = MaterialTheme.typography.titleSmall, modifier = Modifier.weight(1f))
                Switch(diy, { diy = it })
            }
            Field(cost, { cost = it }, "Cost", keyboard = KeyboardType.Decimal, leading = Icons.Filled.AttachMoney)
            if (!diy) {
                Field(provider, { provider = it }, "Service provider", leading = Icons.Filled.Storefront)
                if (contractors.isNotEmpty()) {
                    LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        items(contractors.take(8)) { c -> AssistChip(onClick = { provider = c.company.ifBlank { c.name } }, label = { Text(c.company.ifBlank { c.name }) }) }
                    }
                }
            }
            Field(notes, { notes = it }, "Notes, parts used, warranty info…", singleLine = false, minLines = 3)
            Text("Receipt or photo", style = MaterialTheme.typography.titleSmall)
            PhotoPickerBox(receipt, { receipt = it }, vm::importPhoto, label = "Attach receipt", height = 180.dp)
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }

    if (confirmDelete) ConfirmDialog("Delete record?", "This service record will be permanently removed.", "Delete",
        onConfirm = { existing?.let(vm::deleteRecord); onBack() }, onDismiss = { confirmDelete = false }, icon = Icons.Filled.Delete)
}
