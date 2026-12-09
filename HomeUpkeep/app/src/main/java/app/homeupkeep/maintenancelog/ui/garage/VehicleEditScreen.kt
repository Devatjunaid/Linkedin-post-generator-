package app.homeupkeep.maintenancelog.ui.garage

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.LocalGasStation
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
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
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.data.FuelEntry
import app.homeupkeep.maintenancelog.data.Vehicle
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.ConfirmDialog
import app.homeupkeep.maintenancelog.ui.components.DateField
import app.homeupkeep.maintenancelog.ui.components.Field
import app.homeupkeep.maintenancelog.ui.components.FormTopBar
import app.homeupkeep.maintenancelog.ui.components.PhotoPickerBox
import java.time.LocalDate

private val vehicleColors = listOf(
    0xFF1D5C96, 0xFF0B2239, 0xFFC62828, 0xFF2E7D32, 0xFF37474F, 0xFF9E9E9E, 0xFFF4A63A, 0xFF6A1B9A, 0xFF4E342E, 0xFF00838F,
)

@Composable
fun VehicleEditScreen(vm: AppViewModel, id: Long, nav: NavController) {
    val settings by vm.settings.collectAsStateWithLifecycle()
    val unit = settings?.distanceUnit?.short ?: "mi"
    var existing by remember { mutableStateOf<Vehicle?>(null) }
    var nickname by remember { mutableStateOf("") }
    var year by remember { mutableStateOf("") }
    var make by remember { mutableStateOf("") }
    var model by remember { mutableStateOf("") }
    var trim by remember { mutableStateOf("") }
    var vin by remember { mutableStateOf("") }
    var plate by remember { mutableStateOf("") }
    var odometer by remember { mutableStateOf("") }
    var color by remember { mutableStateOf(vehicleColors.first()) }
    var photo by remember { mutableStateOf<String?>(null) }
    var purchase by remember { mutableStateOf<LocalDate?>(null) }
    var insurance by remember { mutableStateOf<LocalDate?>(null) }
    var registration by remember { mutableStateOf<LocalDate?>(null) }
    var notes by remember { mutableStateOf("") }
    var error by remember { mutableStateOf(false) }

    LaunchedEffect(id) {
        if (id != 0L) vm.repo.getVehicle(id)?.let { v ->
            existing = v; nickname = v.nickname; year = v.year?.toString() ?: ""; make = v.make; model = v.model; trim = v.trim
            vin = v.vin; plate = v.plate; odometer = if (v.odometer > 0) v.odometer.toString() else ""; color = v.color
            photo = v.photoPath; purchase = v.purchaseDate?.let(LocalDate::ofEpochDay)
            insurance = v.insuranceRenewal?.let(LocalDate::ofEpochDay); registration = v.registrationRenewal?.let(LocalDate::ofEpochDay); notes = v.notes
        }
    }

    fun save() {
        if (make.isBlank() && model.isBlank() && nickname.isBlank()) { error = true; return }
        val v = (existing ?: Vehicle(nickname = "", year = null, make = "", model = "")).copy(
            nickname = nickname.trim(), year = year.toIntOrNull(), make = make.trim(), model = model.trim(), trim = trim.trim(),
            vin = vin.trim().uppercase(), plate = plate.trim().uppercase(), odometer = Fmt.parseInt(odometer) ?: 0, color = color,
            photoPath = photo, purchaseDate = purchase?.toEpochDay(), insuranceRenewal = insurance?.toEpochDay(),
            registrationRenewal = registration?.toEpochDay(), notes = notes.trim(),
        )
        vm.saveVehicle(v) { newId ->
            nav.popBackStack()
            if (existing == null) nav.navigate(Routes.vehicle(newId))
        }
    }

    Scaffold(topBar = { FormTopBar(if (id == 0L) "Add vehicle" else "Edit vehicle", { nav.popBackStack() }) { TextButton(onClick = ::save) { Text("Save") } } }) { pad ->
        Column(
            Modifier.fillMaxSize().padding(pad).imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            PhotoPickerBox(photo, { photo = it }, vm::importPhoto, label = "Add a photo of your vehicle", height = 180.dp)
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Field(year, { year = it.filter(Char::isDigit).take(4) }, "Year", Modifier.weight(0.7f), keyboard = KeyboardType.Number)
                Field(make, { make = it }, "Make", Modifier.weight(1.3f), isError = error)
            }
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Field(model, { model = it }, "Model", Modifier.weight(1.2f), isError = error)
                Field(trim, { trim = it }, "Trim", Modifier.weight(0.8f))
            }
            Field(nickname, { nickname = it }, "Nickname (optional)", supporting = if (error) "Enter a make, model or nickname" else null, isError = error)
            Field(odometer, { odometer = it.filter(Char::isDigit).take(7) }, "Current odometer", keyboard = KeyboardType.Number, suffix = unit, leading = Icons.Filled.Speed)
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Field(plate, { plate = it }, "License plate", Modifier.weight(1f))
                Field(vin, { vin = it.take(17) }, "VIN", Modifier.weight(1.4f))
            }
            Text("Color", style = MaterialTheme.typography.titleSmall)
            androidx.compose.foundation.layout.FlowRow(horizontalArrangement = Arrangement.spacedBy(10.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                vehicleColors.forEach { c ->
                    Box(
                        Modifier.size(30.dp).clip(CircleShape).background(Color(c))
                            .border(2.dp, if (c == color) MaterialTheme.colorScheme.onSurface else Color.Transparent, CircleShape)
                            .clickable { color = c },
                        contentAlignment = Alignment.Center,
                    ) {
                        if (c == color) Icon(Icons.Filled.Check, null, tint = Color.White, modifier = Modifier.size(16.dp))
                    }
                }
            }
            DateField("Purchase date", purchase, { purchase = it }, clearable = true)
            DateField("Insurance renewal", insurance, { insurance = it }, clearable = true)
            DateField("Registration renewal", registration, { registration = it }, clearable = true)
            Field(notes, { notes = it }, "Notes (tire size, oil type, etc.)", singleLine = false, minLines = 3)
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }
}

@Composable
fun FuelEditScreen(vm: AppViewModel, vehicleId: Long, id: Long, onBack: () -> Unit) {
    val settings by vm.settings.collectAsStateWithLifecycle()
    val du = settings?.distanceUnit
    var existing by remember { mutableStateOf<FuelEntry?>(null) }
    var date by remember { mutableStateOf<LocalDate?>(LocalDate.now()) }
    var odometer by remember { mutableStateOf("") }
    var gallons by remember { mutableStateOf("") }
    var price by remember { mutableStateOf("") }
    var full by remember { mutableStateOf(true) }
    var station by remember { mutableStateOf("") }
    var confirmDelete by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf(false) }

    LaunchedEffect(id) {
        if (id != 0L) vm.repo.getFuel(id)?.let { f ->
            existing = f; date = LocalDate.ofEpochDay(f.date); odometer = f.odometer.toString()
            gallons = Fmt.decimal(f.gallons, 3); price = Fmt.decimal(f.pricePerGallon, 3); full = f.fullTank; station = f.station
        } else vm.repo.getVehicle(vehicleId)?.let { if (it.odometer > 0) odometer = it.odometer.toString() }
    }

    fun save() {
        val o = Fmt.parseInt(odometer); val g = gallons.toDoubleOrNull(); val p = Fmt.parseMoney(price)
        if (o == null || g == null || g <= 0 || p == null) { error = true; return }
        vm.saveFuel((existing ?: FuelEntry(vehicleId = vehicleId, date = 0, odometer = 0, gallons = 0.0, pricePerGallon = 0.0)).copy(
            date = (date ?: LocalDate.now()).toEpochDay(), odometer = o, gallons = g, pricePerGallon = p, fullTank = full, station = station.trim(),
        ))
        onBack()
    }

    Scaffold(topBar = {
        FormTopBar(if (id == 0L) "Fuel fill-up" else "Edit fill-up", onBack) {
            if (existing != null) TextButton(onClick = { confirmDelete = true }) { Text("Delete", color = MaterialTheme.colorScheme.error) }
            TextButton(onClick = ::save) { Text("Save") }
        }
    }) { pad ->
        Column(
            Modifier.fillMaxSize().padding(pad).imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            DateField("Date", date, { date = it })
            Field(odometer, { odometer = it.filter(Char::isDigit).take(7) }, "Odometer", keyboard = KeyboardType.Number, suffix = du?.short, leading = Icons.Filled.Speed, isError = error && Fmt.parseInt(odometer) == null)
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Field(gallons, { gallons = it }, if (du?.fuel == "L") "Liters" else "Gallons", Modifier.weight(1f), keyboard = KeyboardType.Decimal, isError = error && gallons.toDoubleOrNull() == null)
                Field(price, { price = it }, "Price per ${du?.fuel ?: "gal"}", Modifier.weight(1f), keyboard = KeyboardType.Decimal, prefix = "$", isError = error && Fmt.parseMoney(price) == null)
            }
            val total = (gallons.toDoubleOrNull() ?: 0.0) * (Fmt.parseMoney(price) ?: 0.0)
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Filled.LocalGasStation, null, tint = MaterialTheme.colorScheme.primary)
                Spacer(Modifier.size(10.dp))
                Text("Total: ${Fmt.money(total)}", style = MaterialTheme.typography.titleMedium)
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("Filled the tank", style = MaterialTheme.typography.titleSmall)
                    Text("Needed for accurate ${du?.economy ?: "MPG"}", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                Switch(full, { full = it })
            }
            Field(station, { station = it }, "Gas station (optional)")
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }
    if (confirmDelete) ConfirmDialog("Delete fill-up?", "This entry will be removed from your fuel log.", "Delete",
        onConfirm = { existing?.let(vm::deleteFuel); onBack() }, onDismiss = { confirmDelete = false })
}
