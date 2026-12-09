package app.homeupkeep.maintenancelog.ui.garage

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AttachMoney
import androidx.compose.material.icons.filled.Badge
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Edit
import androidx.compose.material.icons.filled.EventRepeat
import androidx.compose.material.icons.filled.LibraryAdd
import androidx.compose.material.icons.filled.LocalGasStation
import androidx.compose.material.icons.filled.Pin
import androidx.compose.material.icons.filled.ReceiptLong
import androidx.compose.material.icons.filled.Security
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material.icons.filled.Verified
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.PrimaryScrollableTabRow
import androidx.compose.material3.Tab
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.ConfirmDialog
import app.homeupkeep.maintenancelog.ui.components.GlassIconButton
import app.homeupkeep.maintenancelog.ui.components.InfoRow
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.components.RecordRow
import app.homeupkeep.maintenancelog.ui.components.StatTile
import app.homeupkeep.maintenancelog.ui.components.SurfaceCard
import app.homeupkeep.maintenancelog.ui.components.TaskCard
import app.homeupkeep.maintenancelog.ui.state
import app.homeupkeep.maintenancelog.ui.theme.Brand

@Composable
fun VehicleDetailScreen(vm: AppViewModel, id: Long, nav: NavController) {
    val vehicle by remember(id) { vm.repo.vehicle(id) }.collectAsStateWithLifecycle(null)
    val tasks by vm.tasks.collectAsStateWithLifecycle()
    val records by vm.records.collectAsStateWithLifecycle()
    val fuel by vm.fuel.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    var tab by rememberSaveable { mutableIntStateOf(0) }
    var confirmDelete by remember { mutableStateOf(false) }
    val v = vehicle ?: return
    val s = settings ?: return
    val du = s.distanceUnit
    val vTasks = tasks.filter { it.vehicleId == id }
    val vRecords = records.filter { it.vehicleId == id }
    val vFuel = fuel.filter { it.vehicleId == id }
    val econ = economy(vFuel)
    val totalSpent = vRecords.sumOf { it.cost } + vFuel.sumOf { it.total }

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 40.dp)) {
        item {
            PhotoHeader(
                image = R.drawable.img_engine, imagePath = v.photoPath, title = v.title,
                eyebrow = listOfNotNull(v.plate.ifBlank { null }, "Garage").first(),
                subtitle = if (v.nickname.isNotBlank()) v.subtitle else null, height = 280.dp,
                onBack = { nav.popBackStack() },
                actions = {
                    GlassIconButton(Icons.Filled.Edit, "Edit") { nav.navigate(Routes.vehicleEdit(v.id)) }
                    Spacer(Modifier.width(6.dp))
                    GlassIconButton(Icons.Filled.Delete, "Delete") { confirmDelete = true }
                },
            )
        }
        item {
            Row(Modifier.fillMaxWidth().offset(y = (-18).dp).padding(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                StatTile("Odometer", Fmt.number(v.odometer), Icons.Filled.Speed, MaterialTheme.colorScheme.primary, Modifier.weight(1f))
                StatTile("Avg ${du.economy}", econ?.let { Fmt.decimal(it) } ?: "—", Icons.Filled.LocalGasStation, Brand.Amber, Modifier.weight(1f))
                StatTile("Total cost", Fmt.money(totalSpent, false), Icons.Filled.AttachMoney, Brand.Success, Modifier.weight(1.1f))
            }
        }
        item {
            Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                FilledTonalButton(onClick = { nav.navigate(Routes.recordEdit(vehicleId = id, scope = Scope.VEHICLE)) }, Modifier.weight(1f)) {
                    Icon(Icons.Filled.ReceiptLong, null, Modifier.size(18.dp)); Spacer(Modifier.width(6.dp)); Text("Service")
                }
                FilledTonalButton(onClick = { nav.navigate(Routes.fuelEdit(id)) }, Modifier.weight(1f)) {
                    Icon(Icons.Filled.LocalGasStation, null, Modifier.size(18.dp)); Spacer(Modifier.width(6.dp)); Text("Fuel")
                }
                FilledTonalButton(onClick = { nav.navigate(Routes.taskEdit(vehicleId = id, scope = Scope.VEHICLE)) }, Modifier.weight(1f)) {
                    Icon(Icons.Filled.EventRepeat, null, Modifier.size(18.dp)); Spacer(Modifier.width(6.dp)); Text("Reminder")
                }
            }
        }
        item {
            PrimaryScrollableTabRow(selectedTabIndex = tab, modifier = Modifier.padding(top = 12.dp), containerColor = MaterialTheme.colorScheme.background, edgePadding = 16.dp) {
                listOf("Reminders (${vTasks.size})", "Service (${vRecords.size})", "Fuel (${vFuel.size})", "Details").forEachIndexed { i, label ->
                    Tab(selected = tab == i, onClick = { tab = i }, text = { Text(label, maxLines = 1) })
                }
            }
            Spacer(Modifier.height(8.dp))
        }
        when (tab) {
            0 -> {
                if (vTasks.isEmpty()) {
                    item {
                        EmptyHint("No reminders yet. Add oil changes, tire rotations and more in one tap.", "Add from library") {
                            nav.navigate(Routes.templates(id))
                        }
                    }
                } else {
                    val vMap = mapOf(v.id to v)
                    items(vTasks, key = { "t${it.id}" }) { t ->
                        TaskCard(
                            t, t.state(vMap, s.dueSoonDays), null, du.short,
                            onClick = { nav.navigate(Routes.taskEdit(t.id)) }, onComplete = { nav.navigate(Routes.complete(t.id)) },
                            modifier = Modifier.padding(horizontal = 16.dp, vertical = 5.dp),
                        )
                    }
                    item {
                        Box(Modifier.fillMaxWidth().padding(8.dp), contentAlignment = Alignment.Center) {
                            androidx.compose.material3.TextButton(onClick = { nav.navigate(Routes.templates(id)) }) {
                                Icon(Icons.Filled.LibraryAdd, null); Spacer(Modifier.width(6.dp)); Text("Add from library")
                            }
                        }
                    }
                }
            }
            1 -> {
                if (vRecords.isEmpty()) item { EmptyHint("Service records you log for this vehicle will appear here.", "Log service") { nav.navigate(Routes.recordEdit(vehicleId = id, scope = Scope.VEHICLE)) } }
                items(vRecords, key = { "r${it.id}" }) { r ->
                    RecordRow(r, null, onClick = { nav.navigate(Routes.recordEdit(r.id)) }, modifier = Modifier.padding(horizontal = 16.dp, vertical = 4.dp))
                }
            }
            2 -> {
                if (vFuel.isEmpty()) item { EmptyHint("Log fill-ups to track ${du.economy} and cost per ${du.short}.", "Add fill-up") { nav.navigate(Routes.fuelEdit(id)) } }
                else item {
                    val totalFuel = vFuel.sumOf { it.total }
                    val gallons = vFuel.sumOf { it.gallons }
                    SurfaceCard(Modifier.padding(horizontal = 16.dp, vertical = 4.dp).fillMaxWidth()) {
                        Row(Modifier.padding(16.dp)) {
                            FuelStat("Spent on fuel", Fmt.money(totalFuel), Modifier.weight(1f))
                            FuelStat("Total ${du.fuel}", Fmt.decimal(gallons), Modifier.weight(1f))
                            FuelStat("Avg price", if (gallons > 0) Fmt.money(totalFuel / gallons) else "—", Modifier.weight(1f))
                        }
                    }
                }
                val sorted = vFuel.sortedBy { it.odometer }
                items(vFuel, key = { "f${it.id}" }) { f ->
                    val prev = sorted.getOrNull(sorted.indexOf(f) - 1)
                    val e = if (prev != null && f.fullTank && f.odometer > prev.odometer && f.gallons > 0) (f.odometer - prev.odometer) / f.gallons else null
                    SurfaceCard(Modifier.padding(horizontal = 16.dp, vertical = 4.dp).fillMaxWidth(), onClick = { nav.navigate(Routes.fuelEdit(id, f.id)) }) {
                        Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
                            Icon(Icons.Filled.LocalGasStation, null, tint = Brand.Amber)
                            Spacer(Modifier.width(12.dp))
                            Column(Modifier.weight(1f)) {
                                Text("${Fmt.decimal(f.gallons, 2)} ${du.fuel} · ${Fmt.money(f.pricePerGallon, true)}/${du.fuel}", style = MaterialTheme.typography.titleSmall)
                                Text(listOfNotNull(Fmt.date(f.date), "${Fmt.number(f.odometer)} ${du.short}", f.station.ifBlank { null }).joinToString(" · "),
                                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            }
                            Column(horizontalAlignment = Alignment.End) {
                                Text(Fmt.money(f.total), style = MaterialTheme.typography.titleSmall)
                                if (e != null) Text("${Fmt.decimal(e)} ${du.economy}", style = MaterialTheme.typography.labelSmall, color = Brand.Success)
                            }
                        }
                    }
                }
            }
            else -> item {
                SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                    Column(Modifier.padding(horizontal = 16.dp, vertical = 8.dp)) {
                        InfoRow(Icons.Filled.Badge, "Vehicle", v.subtitle.ifBlank { "—" })
                        InfoRow(Icons.Filled.Pin, "VIN", v.vin.ifBlank { "—" })
                        InfoRow(Icons.Filled.Badge, "License plate", v.plate.ifBlank { "—" })
                        InfoRow(Icons.Filled.EventRepeat, "Purchased", v.purchaseDate?.let { Fmt.date(it) } ?: "—")
                        InfoRow(Icons.Filled.Security, "Insurance renews", v.insuranceRenewal?.let { Fmt.date(it) } ?: "—")
                        InfoRow(Icons.Filled.Verified, "Registration renews", v.registrationRenewal?.let { Fmt.date(it) } ?: "—")
                    }
                }
                if (v.notes.isNotBlank()) {
                    SurfaceCard(Modifier.padding(16.dp).fillMaxWidth()) {
                        Column(Modifier.padding(16.dp)) {
                            Text("Notes", style = MaterialTheme.typography.titleSmall)
                            Spacer(Modifier.height(4.dp))
                            Text(v.notes, style = MaterialTheme.typography.bodyMedium)
                        }
                    }
                }
            }
        }
    }

    if (confirmDelete) {
        ConfirmDialog(
            "Delete ${v.title}?", "This also deletes its reminders, service records and fuel log. This can't be undone.", "Delete",
            onConfirm = { vm.deleteVehicle(v); nav.popBackStack() }, onDismiss = { confirmDelete = false }, icon = Icons.Filled.Delete,
        )
    }
}

@Composable
private fun FuelStat(label: String, value: String, modifier: Modifier) {
    Column(modifier) {
        Text(value, style = MaterialTheme.typography.titleMedium)
        Text(label, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
    }
}

@Composable
private fun EmptyHint(text: String, action: String, onAction: () -> Unit) {
    Column(Modifier.fillMaxWidth().padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        Text(text, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant, textAlign = androidx.compose.ui.text.style.TextAlign.Center)
        Spacer(Modifier.height(12.dp))
        FilledTonalButton(onClick = onAction) { Text(action) }
    }
}
