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
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AttachMoney
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.EventRepeat
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material.icons.filled.Storefront
import androidx.compose.material3.AssistChip
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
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
import app.homeupkeep.maintenancelog.data.IntervalUnit
import app.homeupkeep.maintenancelog.data.MaintenanceTask
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.components.CategoryBadge
import app.homeupkeep.maintenancelog.ui.components.DateField
import app.homeupkeep.maintenancelog.ui.components.Field
import app.homeupkeep.maintenancelog.ui.components.FormTopBar
import app.homeupkeep.maintenancelog.ui.components.PhotoPickerBox
import app.homeupkeep.maintenancelog.ui.intervalText
import app.homeupkeep.maintenancelog.ui.theme.Brand
import java.time.LocalDate

@Composable
fun CompleteTaskScreen(vm: AppViewModel, id: Long, onBack: () -> Unit) {
    val contractors by vm.contractors.collectAsStateWithLifecycle()
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val unit = settings?.distanceUnit?.short ?: "mi"
    var task by remember { mutableStateOf<MaintenanceTask?>(null) }
    var date by remember { mutableStateOf<LocalDate?>(LocalDate.now()) }
    var cost by remember { mutableStateOf("") }
    var provider by remember { mutableStateOf("") }
    var diy by remember { mutableStateOf(false) }
    var odometer by remember { mutableStateOf("") }
    var notes by remember { mutableStateOf("") }
    var receipt by remember { mutableStateOf<String?>(null) }

    LaunchedEffect(id) {
        task = vm.repo.getTask(id)
        task?.estimatedCost?.let { cost = Fmt.decimal(it, 2) }
        task?.vehicleId?.let { vid -> vm.repo.getVehicle(vid)?.let { if (it.odometer > 0) odometer = it.odometer.toString() } }
    }
    val t = task

    Scaffold(topBar = { FormTopBar("Mark as done", onBack) }) { pad ->
        if (t == null) return@Scaffold
        val vehicle = t.vehicleId?.let { vid -> vehicles.find { it.id == vid } }
        val d = date ?: LocalDate.now()
        val next = if (t.intervalUnit == IntervalUnit.NONE) null else t.intervalUnit.advance(d, t.intervalValue)
        Column(
            Modifier.fillMaxSize().padding(pad).imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            Surface(color = MaterialTheme.colorScheme.surfaceContainer, shape = MaterialTheme.shapes.large) {
                Row(Modifier.fillMaxWidth().padding(16.dp), verticalAlignment = Alignment.CenterVertically) {
                    CategoryBadge(t.category, 52.dp)
                    Spacer(Modifier.width(14.dp))
                    Column(Modifier.weight(1f)) {
                        Text(t.title, style = MaterialTheme.typography.titleMedium)
                        Text(listOfNotNull(vehicle?.title, t.intervalText(unit)).joinToString(" · "), style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
            DateField("Date completed", date, { date = it })
            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("I did it myself", style = MaterialTheme.typography.titleSmall)
                    Text("Track your DIY savings", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                Switch(diy, { diy = it })
            }
            Field(cost, { cost = it }, if (diy) "Cost of parts & supplies" else "Total cost", keyboard = KeyboardType.Decimal, leading = Icons.Filled.AttachMoney)
            if (!diy) {
                Field(provider, { provider = it }, "Service provider", leading = Icons.Filled.Storefront)
                if (contractors.isNotEmpty()) {
                    LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        items(contractors.take(8)) { c -> AssistChip(onClick = { provider = c.company.ifBlank { c.name } }, label = { Text(c.company.ifBlank { c.name }) }) }
                    }
                }
            }
            if (t.vehicleId != null) {
                Field(odometer, { odometer = it.filter(Char::isDigit).take(7) }, "Odometer", keyboard = KeyboardType.Number, suffix = unit, leading = Icons.Filled.Speed)
            }
            Field(notes, { notes = it }, "Notes", singleLine = false, minLines = 2)
            Text("Receipt or photo", style = MaterialTheme.typography.titleSmall)
            PhotoPickerBox(receipt, { receipt = it }, vm::importPhoto, label = "Attach receipt", height = 140.dp)

            if (next != null || t.mileageInterval != null) {
                Surface(color = MaterialTheme.colorScheme.primaryContainer, shape = MaterialTheme.shapes.medium) {
                    Row(Modifier.fillMaxWidth().padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Filled.EventRepeat, null, tint = MaterialTheme.colorScheme.onPrimaryContainer)
                        Spacer(Modifier.width(12.dp))
                        val odo = Fmt.parseInt(odometer)
                        val parts = listOfNotNull(
                            next?.let { Fmt.date(it) },
                            if (t.mileageInterval != null && odo != null) "${Fmt.number(odo + t.mileageInterval)} $unit" else null,
                        )
                        Text("Next one scheduled for ${parts.joinToString(" or ")}", style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onPrimaryContainer)
                    }
                }
            }
            Button(
                onClick = {
                    vm.completeTask(t, d, Fmt.parseMoney(cost) ?: 0.0, if (diy) "" else provider.trim(), Fmt.parseInt(odometer), diy, notes.trim(), receipt)
                    onBack()
                },
                modifier = Modifier.fillMaxWidth().height(56.dp),
                colors = ButtonDefaults.buttonColors(containerColor = Brand.Success),
            ) {
                Icon(Icons.Filled.CheckCircle, null, Modifier.size(20.dp)); Spacer(Modifier.width(8.dp))
                Text("Save to history", style = MaterialTheme.typography.titleSmall)
            }
            Spacer(Modifier.navigationBarsPadding().height(16.dp))
        }
    }
}
