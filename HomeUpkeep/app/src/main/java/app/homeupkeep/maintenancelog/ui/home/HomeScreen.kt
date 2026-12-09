package app.homeupkeep.maintenancelog.ui.home

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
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
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.AttachMoney
import androidx.compose.material.icons.filled.Checklist
import androidx.compose.material.icons.filled.Engineering
import androidx.compose.material.icons.filled.Insights
import androidx.compose.material.icons.filled.Inventory2
import androidx.compose.material.icons.filled.Lightbulb
import androidx.compose.material.icons.filled.LibraryAdd
import androidx.compose.material.icons.filled.Schedule
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material.icons.filled.VerifiedUser
import androidx.compose.material.icons.filled.WarningAmber
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.Season
import app.homeupkeep.maintenancelog.data.Vehicle
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.DueState
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.components.RecordRow
import app.homeupkeep.maintenancelog.ui.components.ScoreRing
import app.homeupkeep.maintenancelog.ui.components.SectionHeader
import app.homeupkeep.maintenancelog.ui.components.StatTile
import app.homeupkeep.maintenancelog.ui.components.SurfaceCard
import app.homeupkeep.maintenancelog.ui.components.TaskCard
import app.homeupkeep.maintenancelog.ui.garage.VehicleCard
import app.homeupkeep.maintenancelog.ui.state
import app.homeupkeep.maintenancelog.ui.theme.Brand
import app.homeupkeep.maintenancelog.ui.theme.NumberStyle
import java.time.LocalDate
import java.time.LocalTime

fun Season.image(): Int = when (this) {
    Season.SPRING -> R.drawable.img_garden
    Season.SUMMER -> R.drawable.img_pool_house
    Season.FALL -> R.drawable.img_fall_house
    Season.WINTER -> R.drawable.img_winter_house
}

private val tips = listOf(
    "Snap a photo of every appliance's model & serial sticker. It makes warranty claims and part orders painless.",
    "Know where your main water shut-off valve is — and make sure everyone in the house does too.",
    "A clogged HVAC filter can raise energy use by up to 15%. Mark the filter size on your task notes.",
    "Check tire pressure monthly, when tires are cold. Under-inflation hurts MPG and tire life.",
    "Keep receipts for big repairs: home improvements can raise your cost basis when you sell.",
    "Test your garage door's auto-reverse with a roll of paper towels on the floor.",
    "Clean dryer lint traps after every load and the full vent duct once a year.",
)

@Composable
fun HomeScreen(vm: AppViewModel, nav: NavController, onOpenTab: (Int) -> Unit) {
    val settings by vm.settings.collectAsStateWithLifecycle()
    val tasks by vm.tasks.collectAsStateWithLifecycle()
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val records by vm.records.collectAsStateWithLifecycle()
    val assets by vm.assets.collectAsStateWithLifecycle()
    val checklist by vm.checklist.collectAsStateWithLifecycle()
    val s = settings ?: return
    val vMap = vehicles.associateBy { it.id }
    val states = tasks.associate { it.id to it.state(vMap, s.dueSoonDays) }
    val overdue = states.values.count { it == DueState.OVERDUE }
    val dueSoon = states.values.count { it == DueState.DUE_SOON }
    val today = LocalDate.now()
    val spentYear = records.filter { it.localDate.year == today.year }.sumOf { it.cost }
    val score = if (tasks.isEmpty()) null else (100 - overdue * 12 - dueSoon * 3).coerceIn(0, 100)
    val attention = tasks.filter { states[it.id] != DueState.UPCOMING }.take(4).ifEmpty { tasks.take(3) }
    val season = Season.current(today)
    val seasonItems = checklist.filter { it.season == season }
    val warranties = assets.filter { a -> a.warrantyUntil?.let { it >= today.toEpochDay() && it <= today.plusDays(90).toEpochDay() } == true }
    val tip = remember { tips[(today.dayOfYear) % tips.size] }

    val greeting = when (LocalTime.now().hour) {
        in 5..11 -> "Good morning"
        in 12..16 -> "Good afternoon"
        else -> "Good evening"
    }

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 96.dp)) {
        item {
            Box {
                PhotoHeader(
                    image = R.drawable.img_house_dusk,
                    eyebrow = s.homeName,
                    title = if (s.ownerName.isNotBlank()) "$greeting,\n${s.ownerName}" else greeting,
                    subtitle = when {
                        overdue > 0 -> "$overdue ${if (overdue == 1) "item needs" else "items need"} attention"
                        dueSoon > 0 -> "$dueSoon coming up in the next ${s.dueSoonDays} days"
                        tasks.isEmpty() -> "Let's build your maintenance plan"
                        else -> "Everything is on schedule"
                    },
                    height = 300.dp,
                )
                Box(Modifier.align(Alignment.BottomEnd).padding(end = 20.dp, bottom = 22.dp)) {
                    ScoreRing(score ?: 0, size = 88.dp, stroke = 8.dp, color = scoreColor(score)) {
                        Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            Text(score?.toString() ?: "—", style = NumberStyle.copy(fontSize = MaterialTheme.typography.headlineSmall.fontSize), color = Color.White)
                            Text("HEALTH", style = MaterialTheme.typography.labelSmall, color = Color.White.copy(alpha = 0.75f))
                        }
                    }
                }
            }
        }
        item {
            Row(
                Modifier.fillMaxWidth().offset(y = (-18).dp).padding(horizontal = 16.dp),
                horizontalArrangement = Arrangement.spacedBy(10.dp),
            ) {
                StatTile("Overdue", "$overdue", Icons.Filled.WarningAmber, Brand.Danger, Modifier.weight(1f)) { onOpenTab(1) }
                StatTile("Due soon", "$dueSoon", Icons.Filled.Schedule, Brand.Warning, Modifier.weight(1f)) { onOpenTab(1) }
                StatTile("Spent ${today.year}", Fmt.money(spentYear, decimals = false), Icons.Filled.AttachMoney, Brand.Success, Modifier.weight(1.25f)) { nav.navigate(Routes.REPORTS) }
            }
        }

        if (tasks.isEmpty()) {
            item { StarterCard(onTemplates = { nav.navigate(Routes.templates()) }, onNew = { nav.navigate(Routes.taskEdit()) }) }
        } else {
            item { SectionHeader("Needs attention", action = "See all") { onOpenTab(1) } }
            items(attention, key = { "t${it.id}" }) { t ->
                TaskCard(
                    t, states[t.id] ?: DueState.UPCOMING, t.vehicleId?.let { vMap[it] }, s.distanceUnit.short,
                    onClick = { nav.navigate(Routes.taskEdit(t.id)) }, onComplete = { nav.navigate(Routes.complete(t.id)) },
                    modifier = Modifier.padding(horizontal = 16.dp, vertical = 5.dp),
                )
            }
        }

        item { SectionHeader("${season.label} checklist", action = "Open") { nav.navigate(Routes.SEASONAL) } }
        item {
            val done = seasonItems.count { it.done }
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth(), onClick = { nav.navigate(Routes.SEASONAL) }) {
                Box(Modifier.fillMaxWidth().height(150.dp)) {
                    Image(painterResource(season.image()), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
                    Box(Modifier.fillMaxSize().background(Brush.horizontalGradient(listOf(Brand.NavyDeep.copy(alpha = 0.92f), Color.Transparent))))
                    Column(Modifier.align(Alignment.CenterStart).padding(18.dp).width(210.dp)) {
                        Text(season.months.uppercase(), style = MaterialTheme.typography.labelSmall, color = Brand.Amber)
                        Text("Get ${season.label.lowercase()}-ready", style = MaterialTheme.typography.titleLarge, color = Color.White)
                        Spacer(Modifier.height(10.dp))
                        LinearProgressIndicator(
                            progress = { if (seasonItems.isEmpty()) 0f else done / seasonItems.size.toFloat() },
                            color = Brand.Amber, trackColor = Color.White.copy(alpha = 0.25f), strokeCap = StrokeCap.Round,
                            modifier = Modifier.fillMaxWidth().height(6.dp), drawStopIndicator = {},
                        )
                        Spacer(Modifier.height(6.dp))
                        Text("$done of ${seasonItems.size} done", style = MaterialTheme.typography.labelMedium, color = Color.White.copy(alpha = 0.85f))
                    }
                }
            }
        }

        item { SectionHeader("Your garage", action = if (vehicles.isEmpty()) null else "View all") { onOpenTab(2) } }
        item {
            LazyRow(contentPadding = PaddingValues(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                items(vehicles, key = { it.id }) { v ->
                    VehicleCard(v, s.distanceUnit.short, nextTaskFor(v, tasks), Modifier.width(280.dp)) { nav.navigate(Routes.vehicle(v.id)) }
                }
                item { AddVehicleCard { nav.navigate(Routes.vehicleEdit()) } }
            }
        }

        if (warranties.isNotEmpty()) {
            item { SectionHeader("Warranties ending soon", action = "Inventory") { nav.navigate(Routes.INVENTORY) } }
            items(warranties, key = { "w${it.id}" }) { a ->
                SurfaceCard(Modifier.padding(horizontal = 16.dp, vertical = 4.dp).fillMaxWidth(), onClick = { nav.navigate(Routes.assetEdit(a.id)) }) {
                    Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Filled.VerifiedUser, null, tint = Brand.Warning)
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Text(a.name, style = MaterialTheme.typography.titleSmall)
                            Text("Warranty ends ${Fmt.date(a.warrantyUntil!!)}", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                }
            }
        }

        item { SectionHeader("Toolbox") }
        item {
            Column(Modifier.padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    ToolTile("Home inventory", "${assets.size} items", Icons.Filled.Inventory2, R.drawable.img_kitchen, Modifier.weight(1f)) { nav.navigate(Routes.INVENTORY) }
                    ToolTile("Pros & contacts", "Your trusted crew", Icons.Filled.Engineering, R.drawable.img_electrician, Modifier.weight(1f)) { nav.navigate(Routes.CONTRACTORS) }
                }
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    ToolTile("Spending reports", "Where it all goes", Icons.Filled.Insights, R.drawable.img_living, Modifier.weight(1f)) { nav.navigate(Routes.REPORTS) }
                    ToolTile("Task library", "45+ common jobs", Icons.Filled.LibraryAdd, R.drawable.img_tools_flat, Modifier.weight(1f)) { nav.navigate(Routes.templates()) }
                }
            }
        }

        if (records.isNotEmpty()) {
            item { SectionHeader("Recent activity", action = "History") { onOpenTab(3) } }
            items(records.take(3), key = { "r${it.id}" }) { r ->
                RecordRow(r, r.vehicleId?.let { vMap[it] }, onClick = { nav.navigate(Routes.recordEdit(r.id)) }, modifier = Modifier.padding(horizontal = 16.dp, vertical = 4.dp))
            }
        }

        item {
            Surface(
                color = MaterialTheme.colorScheme.tertiaryContainer, shape = MaterialTheme.shapes.large,
                modifier = Modifier.padding(16.dp).padding(top = 8.dp).fillMaxWidth(),
            ) {
                Row(Modifier.padding(18.dp)) {
                    Icon(Icons.Filled.Lightbulb, null, tint = MaterialTheme.colorScheme.onTertiaryContainer)
                    Spacer(Modifier.width(12.dp))
                    Column {
                        Text("Pro tip", style = MaterialTheme.typography.titleSmall, color = MaterialTheme.colorScheme.onTertiaryContainer)
                        Spacer(Modifier.height(4.dp))
                        Text(tip, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onTertiaryContainer)
                    }
                }
            }
        }
    }
}

private fun scoreColor(score: Int?): Color = when {
    score == null -> Color.White.copy(alpha = 0.4f)
    score >= 80 -> Color(0xFF4CD39A)
    score >= 55 -> Brand.Amber
    else -> Color(0xFFFF7A7A)
}

fun nextTaskFor(v: Vehicle, tasks: List<app.homeupkeep.maintenancelog.data.MaintenanceTask>) =
    tasks.filter { it.vehicleId == v.id }.minByOrNull { it.nextDue }

@Composable
private fun StarterCard(onTemplates: () -> Unit, onNew: () -> Unit) {
    SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
        Box(Modifier.fillMaxWidth().height(140.dp)) {
            Image(painterResource(R.drawable.img_tools_flat), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
        }
        Column(Modifier.padding(18.dp)) {
            Text("Build your maintenance plan", style = MaterialTheme.typography.titleLarge)
            Spacer(Modifier.height(6.dp))
            Text(
                "Start with proven schedules for HVAC filters, smoke detectors, gutters, oil changes and more — or create your own.",
                style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
            Spacer(Modifier.height(14.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                androidx.compose.material3.Button(onClick = onTemplates) {
                    Icon(Icons.Filled.Checklist, null, Modifier.size(18.dp)); Spacer(Modifier.width(6.dp)); Text("Browse library")
                }
                androidx.compose.material3.OutlinedButton(onClick = onNew) { Text("Custom task") }
            }
        }
    }
}

@Composable
private fun AddVehicleCard(onClick: () -> Unit) {
    Surface(
        onClick = onClick, shape = MaterialTheme.shapes.large, color = MaterialTheme.colorScheme.surfaceContainer,
        modifier = Modifier.width(150.dp).height(196.dp),
    ) {
        Column(Modifier.fillMaxSize(), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
            Box(Modifier.size(52.dp).clip(CircleShape).background(MaterialTheme.colorScheme.primaryContainer), contentAlignment = Alignment.Center) {
                Icon(Icons.Filled.Add, null, tint = MaterialTheme.colorScheme.onPrimaryContainer)
            }
            Spacer(Modifier.height(10.dp))
            Text("Add vehicle", style = MaterialTheme.typography.labelLarge)
            Text("Car, truck, bike, RV", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}

@Composable
private fun ToolTile(title: String, subtitle: String, icon: ImageVector, image: Int, modifier: Modifier, onClick: () -> Unit) {
    Surface(onClick = onClick, shape = MaterialTheme.shapes.medium, modifier = modifier.height(120.dp)) {
        Box(Modifier.fillMaxSize()) {
            Image(painterResource(image), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
            Box(Modifier.fillMaxSize().background(Brush.verticalGradient(listOf(Color(0x33000000), Color(0xDD071828)))))
            Box(
                Modifier.padding(10.dp).size(32.dp).clip(RoundedCornerShape(10.dp)).background(Color.White.copy(alpha = 0.2f)),
                contentAlignment = Alignment.Center,
            ) { Icon(icon, null, tint = Color.White, modifier = Modifier.size(18.dp)) }
            Column(Modifier.align(Alignment.BottomStart).padding(12.dp)) {
                Text(title, style = MaterialTheme.typography.titleSmall, color = Color.White, maxLines = 1, overflow = TextOverflow.Ellipsis)
                Text(subtitle, style = MaterialTheme.typography.labelSmall, color = Color.White.copy(alpha = 0.8f), maxLines = 1)
            }
        }
    }
}

