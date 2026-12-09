package app.homeupkeep.maintenancelog.ui.more

import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.Crossfade
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowLeft
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowRight
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.DirectionsCar
import androidx.compose.material.icons.filled.FileDownload
import androidx.compose.material.icons.filled.Handyman
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.RestartAlt
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Checkbox
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.PrimaryTabRow
import androidx.compose.material3.SegmentedButton
import androidx.compose.material3.SegmentedButtonDefaults
import androidx.compose.material3.SingleChoiceSegmentedButtonRow
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Tab
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.ChecklistItem
import app.homeupkeep.maintenancelog.data.Presets
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.data.Season
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.components.BarChart
import app.homeupkeep.maintenancelog.ui.components.CategoryBadge
import app.homeupkeep.maintenancelog.ui.components.ConfirmDialog
import app.homeupkeep.maintenancelog.ui.components.DonutChart
import app.homeupkeep.maintenancelog.ui.components.DropdownField
import app.homeupkeep.maintenancelog.ui.components.Field
import app.homeupkeep.maintenancelog.ui.components.GlassIconButton
import app.homeupkeep.maintenancelog.ui.components.LegendDot
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.components.ScoreRing
import app.homeupkeep.maintenancelog.ui.components.SectionHeader
import app.homeupkeep.maintenancelog.ui.components.Slice
import app.homeupkeep.maintenancelog.ui.components.SurfaceCard
import app.homeupkeep.maintenancelog.ui.components.tint
import app.homeupkeep.maintenancelog.ui.home.image
import app.homeupkeep.maintenancelog.ui.intervalText
import app.homeupkeep.maintenancelog.ui.theme.Brand
import app.homeupkeep.maintenancelog.ui.theme.NumberStyle
import kotlinx.coroutines.launch
import java.time.LocalDate
import java.time.Month
import java.time.format.TextStyle
import java.util.Locale

// ------------------------------------------------------------------ Seasonal

@Composable
fun SeasonalScreen(vm: AppViewModel, onBack: () -> Unit) {
    val items by vm.checklist.collectAsStateWithLifecycle()
    var season by rememberSaveable { mutableStateOf(Season.current()) }
    var adding by remember { mutableStateOf(false) }
    var confirmReset by remember { mutableStateOf(false) }
    val list = items.filter { it.season == season }
    val done = list.count { it.done }

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 40.dp)) {
        item {
            Box(Modifier.fillMaxWidth().height(260.dp)) {
                Crossfade(season, label = "season") { s ->
                    Image(painterResource(s.image()), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
                }
                Box(Modifier.fillMaxSize().background(Brush.verticalGradient(0f to Color(0x88000000), 0.4f to Color(0x22000000), 1f to Color(0xEE071828))))
                Row(Modifier.statusBarsPadding().padding(8.dp)) {
                    GlassIconButton(Icons.AutoMirrored.Filled.ArrowBack, "Back", onBack)
                    Spacer(Modifier.weight(1f))
                    GlassIconButton(Icons.Filled.RestartAlt, "Reset season") { confirmReset = true }
                }
                Row(Modifier.align(Alignment.BottomStart).padding(20.dp), verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Text(season.months.uppercase(), style = MaterialTheme.typography.labelSmall, color = Brand.Amber)
                        Text("${season.label} checklist", style = MaterialTheme.typography.headlineMedium, color = Color.White)
                        Text("$done of ${list.size} complete", style = MaterialTheme.typography.bodyMedium, color = Color.White.copy(alpha = 0.85f))
                    }
                    ScoreRing(if (list.isEmpty()) 0 else done * 100 / list.size, size = 72.dp, stroke = 7.dp) {
                        Text(if (list.isEmpty()) "—" else "${done * 100 / list.size}%", style = MaterialTheme.typography.labelLarge, color = Color.White)
                    }
                }
            }
        }
        item {
            PrimaryTabRow(selectedTabIndex = season.ordinal, containerColor = MaterialTheme.colorScheme.background) {
                Season.entries.forEach { s -> Tab(selected = season == s, onClick = { season = s }, text = { Text(s.label) }) }
            }
            Spacer(Modifier.height(8.dp))
        }
        items(list, key = { it.id }) { item ->
            ChecklistRow(item, onToggle = { vm.saveChecklist(item.copy(done = !item.done)) }, onDelete = { vm.deleteChecklist(item) })
        }
        item {
            Box(Modifier.fillMaxWidth().padding(16.dp), contentAlignment = Alignment.Center) {
                OutlinedButton(onClick = { adding = true }) { Icon(Icons.Filled.Add, null); Spacer(Modifier.width(6.dp)); Text("Add your own item") }
            }
        }
    }

    if (adding) {
        var text by remember { mutableStateOf("") }
        AlertDialog(
            onDismissRequest = { adding = false },
            title = { Text("Add to ${season.label}") },
            text = { Field(text, { text = it }, "Checklist item") },
            confirmButton = {
                TextButton(onClick = {
                    if (text.isNotBlank()) vm.saveChecklist(ChecklistItem(season = season, title = text.trim(), custom = true, sort = 100 + list.size))
                    adding = false
                }) { Text("Add") }
            },
            dismissButton = { TextButton(onClick = { adding = false }) { Text("Cancel") } },
        )
    }
    if (confirmReset) ConfirmDialog("Start ${season.label} fresh?", "Unchecks every item for this season so you can use it again this year.", "Reset",
        onConfirm = { vm.resetSeason(season) }, onDismiss = { confirmReset = false }, icon = Icons.Filled.RestartAlt, destructive = false)
}

@Composable
private fun ChecklistRow(item: ChecklistItem, onToggle: () -> Unit, onDelete: () -> Unit) {
    SurfaceCard(Modifier.padding(horizontal = 16.dp, vertical = 4.dp).fillMaxWidth(), onClick = onToggle) {
        Row(Modifier.padding(start = 4.dp, end = 8.dp, top = 6.dp, bottom = 6.dp), verticalAlignment = Alignment.CenterVertically) {
            Checkbox(item.done, { onToggle() })
            Column(Modifier.weight(1f).padding(vertical = 6.dp)) {
                Text(
                    item.title, style = MaterialTheme.typography.titleSmall,
                    textDecoration = if (item.done) TextDecoration.LineThrough else null,
                    color = if (item.done) MaterialTheme.colorScheme.onSurfaceVariant else MaterialTheme.colorScheme.onSurface,
                )
                if (item.detail.isNotBlank()) Text(item.detail, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            if (item.custom) IconButton(onClick = onDelete) { Icon(Icons.Filled.Close, "Remove", tint = MaterialTheme.colorScheme.onSurfaceVariant) }
        }
    }
}

// ------------------------------------------------------------------ Templates

@Composable
fun TemplatesScreen(vm: AppViewModel, presetVehicleId: Long, onBack: () -> Unit) {
    val tasks by vm.tasks.collectAsStateWithLifecycle()
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val unit = settings?.distanceUnit?.short ?: "mi"
    var scope by rememberSaveable { mutableStateOf(if (presetVehicleId != 0L) Scope.VEHICLE else Scope.HOME) }
    var vehicleId by rememberSaveable { mutableStateOf(presetVehicleId.takeIf { it != 0L }) }
    val snackbar = remember { SnackbarHostState() }
    val scope2 = rememberCoroutineScope()
    if (scope == Scope.VEHICLE && vehicleId == null) vehicleId = vehicles.firstOrNull()?.id
    val vehicle = vehicles.find { it.id == vehicleId }

    val templates = if (scope == Scope.HOME) Presets.homeTemplates else Presets.vehicleTemplates
    fun isAdded(title: String) = tasks.any { it.title == title && it.scope == scope && (scope == Scope.HOME || it.vehicleId == vehicleId) }

    Scaffold(snackbarHost = { SnackbarHost(snackbar) }, contentWindowInsets = androidx.compose.foundation.layout.WindowInsets(0)) { pad ->
        LazyColumn(Modifier.fillMaxSize().padding(pad), contentPadding = PaddingValues(bottom = 40.dp)) {
            item {
                PhotoHeader(
                    if (scope == Scope.HOME) R.drawable.img_tools_flat else R.drawable.img_tire,
                    "Task library", eyebrow = "Proven schedules",
                    subtitle = "Tap + to add a recurring reminder", height = 220.dp, onBack = onBack,
                )
            }
            item {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                        SegmentedButton(scope == Scope.HOME, { scope = Scope.HOME }, SegmentedButtonDefaults.itemShape(0, 2), icon = { Icon(Icons.Filled.Home, null) }) { Text("Home (${Presets.homeTemplates.size})") }
                        SegmentedButton(scope == Scope.VEHICLE, { scope = Scope.VEHICLE }, SegmentedButtonDefaults.itemShape(1, 2), icon = { Icon(Icons.Filled.DirectionsCar, null) }) { Text("Vehicle (${Presets.vehicleTemplates.size})") }
                    }
                    if (scope == Scope.VEHICLE) {
                        if (vehicles.isEmpty()) Text("Add a vehicle in the Garage tab to use these.", color = MaterialTheme.colorScheme.error, style = MaterialTheme.typography.bodyMedium)
                        else DropdownField("For vehicle", vehicle ?: vehicles.first(), vehicles, { it.title }, { vehicleId = it.id })
                    }
                }
            }
            templates.groupBy { it.category }.forEach { (cat, list) ->
                item(key = "c${cat.name}") {
                    Row(Modifier.padding(start = 20.dp, top = 12.dp, bottom = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                        Box(Modifier.size(8.dp).background(cat.tint, androidx.compose.foundation.shape.CircleShape))
                        Spacer(Modifier.width(8.dp))
                        Text(cat.label, style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
                items(list, key = { "${scope}_${it.title}" }) { t ->
                    val added = isAdded(t.title)
                    SurfaceCard(Modifier.padding(horizontal = 16.dp, vertical = 4.dp).fillMaxWidth()) {
                        Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
                            CategoryBadge(t.category, 42.dp)
                            Spacer(Modifier.width(12.dp))
                            Column(Modifier.weight(1f)) {
                                Text(t.title, style = MaterialTheme.typography.titleSmall)
                                val interval = app.homeupkeep.maintenancelog.data.MaintenanceTask(
                                    title = "", category = t.category, scope = t.scope, intervalValue = t.intervalValue,
                                    intervalUnit = t.intervalUnit, mileageInterval = t.mileageInterval, nextDue = 0,
                                ).intervalText(unit)
                                Text(interval + (t.estimatedCost?.let { " · ~${Fmt.money(it, false)}" } ?: ""), style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.primary)
                                Text(t.tip, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            }
                            Spacer(Modifier.width(8.dp))
                            if (added) {
                                Icon(Icons.Filled.Check, "Added", tint = Brand.Success, modifier = Modifier.padding(12.dp))
                            } else {
                                androidx.compose.material3.FilledTonalIconButton(
                                    enabled = scope == Scope.HOME || vehicle != null,
                                    onClick = {
                                        vm.addTemplate(t, vehicle?.id.takeIf { scope == Scope.VEHICLE }, vehicle?.odometer)
                                        scope2.launch { snackbar.showSnackbar("Added “${t.title}”") }
                                    },
                                ) { Icon(Icons.Filled.Add, "Add") }
                            }
                        }
                    }
                }
            }
        }
    }
}

// ------------------------------------------------------------------ Reports

@Composable
fun ReportsScreen(vm: AppViewModel, onBack: () -> Unit) {
    val records by vm.records.collectAsStateWithLifecycle()
    val fuel by vm.fuel.collectAsStateWithLifecycle()
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    var year by rememberSaveable { mutableIntStateOf(LocalDate.now().year) }
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    val csvLauncher = rememberLauncherForActivityResult(ActivityResultContracts.CreateDocument("text/csv")) { uri ->
        if (uri != null) scope.launch {
            val csv = vm.exportCsv()
            runCatching { ctx.contentResolver.openOutputStream(uri)?.use { it.write(csv.toByteArray()) } }
            android.widget.Toast.makeText(ctx, "Service history exported", android.widget.Toast.LENGTH_SHORT).show()
        }
    }

    val yr = records.filter { it.localDate.year == year }
    val fuelYr = fuel.filter { LocalDate.ofEpochDay(it.date).year == year }
    val total = yr.sumOf { it.cost }
    val fuelTotal = fuelYr.sumOf { it.total }
    val home = yr.filter { it.scope == Scope.HOME }.sumOf { it.cost }
    val auto = yr.filter { it.scope == Scope.VEHICLE }.sumOf { it.cost }
    val byCat = yr.groupBy { it.category }.mapValues { (_, l) -> l.sumOf { it.cost } }.filterValues { it > 0 }.toList().sortedByDescending { it.second }
    val slices = byCat.map { (c, v) -> Slice(c.label, v, c.tint) }
    val months = (1..12).map { m -> Month.of(m).getDisplayName(TextStyle.NARROW, Locale.US) to yr.filter { it.localDate.monthValue == m }.sumOf { it.cost } }
    val diyCount = yr.count { it.diy }
    val years = (records.map { it.localDate.year } + LocalDate.now().year).distinct().sorted()

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 40.dp)) {
        item {
            PhotoHeader(R.drawable.img_scanner, "Spending reports", eyebrow = "Insights", subtitle = "Know exactly where your money goes", height = 220.dp, onBack = onBack)
        }
        item {
            Row(Modifier.fillMaxWidth().padding(horizontal = 8.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                IconButton(onClick = { year-- }, enabled = year > (years.firstOrNull() ?: year)) { Icon(Icons.AutoMirrored.Filled.KeyboardArrowLeft, "Previous year") }
                Text("$year", style = MaterialTheme.typography.titleLarge, modifier = Modifier.weight(1f), textAlign = androidx.compose.ui.text.style.TextAlign.Center)
                IconButton(onClick = { year++ }, enabled = year < LocalDate.now().year) { Icon(Icons.AutoMirrored.Filled.KeyboardArrowRight, "Next year") }
            }
        }
        item {
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                Column(Modifier.padding(18.dp)) {
                    Text("Total maintenance spend", style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    Text(Fmt.money(total), style = NumberStyle.copy(fontSize = MaterialTheme.typography.displaySmall.fontSize))
                    Spacer(Modifier.height(12.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(16.dp)) {
                        MiniStat("Home", Fmt.money(home, false), Icons.Filled.Home, Modifier.weight(1f))
                        MiniStat("Vehicles", Fmt.money(auto, false), Icons.Filled.DirectionsCar, Modifier.weight(1f))
                        MiniStat("DIY jobs", "$diyCount", Icons.Filled.Handyman, Modifier.weight(1f))
                    }
                    if (fuelTotal > 0) {
                        Spacer(Modifier.height(10.dp))
                        Text("Plus ${Fmt.money(fuelTotal)} on fuel", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        }
        item { SectionHeader("By category") }
        item {
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                if (slices.isEmpty()) {
                    Text("No costs logged for $year yet.", Modifier.padding(24.dp), color = MaterialTheme.colorScheme.onSurfaceVariant)
                } else Column(Modifier.padding(18.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    DonutChart(slices) {
                        Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            Text("${byCat.size}", style = NumberStyle.copy(fontSize = MaterialTheme.typography.headlineMedium.fontSize))
                            Text("categories", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                    Spacer(Modifier.height(16.dp))
                    slices.take(8).forEach { s -> LegendDot(s.color, s.label, "${Fmt.money(s.value, false)} · ${(s.value / total * 100).toInt()}%") }
                }
            }
        }
        item { SectionHeader("By month") }
        item {
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                BarChart(months, Modifier.padding(18.dp), highlightLast = false)
            }
        }
        if (vehicles.isNotEmpty()) {
            item { SectionHeader("By vehicle") }
            item {
                SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                    Column(Modifier.padding(horizontal = 18.dp, vertical = 10.dp)) {
                        vehicles.forEach { v ->
                            val s = yr.filter { it.vehicleId == v.id }.sumOf { it.cost }
                            val f = fuelYr.filter { it.vehicleId == v.id }.sumOf { it.total }
                            LegendDot(Color(v.color), v.title, "${Fmt.money(s, false)} service · ${Fmt.money(f, false)} fuel")
                        }
                    }
                }
            }
        }
        item {
            Box(Modifier.fillMaxWidth().padding(20.dp), contentAlignment = Alignment.Center) {
                FilledTonalButton(onClick = { csvLauncher.launch("homeupkeep-service-history.csv") }) {
                    Icon(Icons.Filled.FileDownload, null); Spacer(Modifier.width(8.dp)); Text("Export history (CSV)")
                }
            }
        }
    }
}

@Composable
private fun MiniStat(label: String, value: String, icon: androidx.compose.ui.graphics.vector.ImageVector, modifier: Modifier) {
    Column(modifier) {
        Icon(icon, null, tint = MaterialTheme.colorScheme.primary, modifier = Modifier.size(18.dp))
        Spacer(Modifier.height(4.dp))
        Text(value, style = MaterialTheme.typography.titleMedium)
        Text(label, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
    }
}
