package app.homeupkeep.maintenancelog.ui.garage

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.DirectionsCar
import androidx.compose.material.icons.filled.EventRepeat
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.FuelEntry
import app.homeupkeep.maintenancelog.data.MaintenanceTask
import app.homeupkeep.maintenancelog.data.Vehicle
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.EmptyState
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.home.nextTaskFor
import coil.compose.AsyncImage
import java.io.File

/** Average economy across consecutive full-tank fill-ups (distance / fuel). */
fun economy(entries: List<FuelEntry>): Double? {
    val sorted = entries.sortedBy { it.odometer }
    var distance = 0.0
    var fuel = 0.0
    for (i in 1 until sorted.size) {
        val cur = sorted[i]
        if (!cur.fullTank) continue
        val d = cur.odometer - sorted[i - 1].odometer
        if (d <= 0) continue
        distance += d; fuel += cur.gallons
    }
    return if (fuel > 0) distance / fuel else null
}

@Composable
fun GarageScreen(vm: AppViewModel, nav: NavController) {
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val tasks by vm.tasks.collectAsStateWithLifecycle()
    val records by vm.records.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val unit = settings?.distanceUnit?.short ?: "mi"
    val spent = records.filter { it.vehicleId != null }.sumOf { it.cost }

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 96.dp)) {
        item {
            PhotoHeader(
                R.drawable.img_garage_lift, title = "Your garage", eyebrow = "Vehicles",
                subtitle = if (vehicles.isEmpty()) "Cars, trucks, motorcycles and more" else "${vehicles.size} ${if (vehicles.size == 1) "vehicle" else "vehicles"} · ${Fmt.money(spent, false)} in service",
                height = 220.dp,
            )
        }
        if (vehicles.isEmpty()) {
            item {
                EmptyState(
                    R.drawable.img_mechanic, "Park your first vehicle",
                    "Track oil changes, tire rotations, registration renewals and fuel economy for every car in the driveway.",
                    action = "Add vehicle", onAction = { nav.navigate(Routes.vehicleEdit()) },
                )
            }
        } else {
            items(vehicles, key = { it.id }) { v ->
                VehicleCard(v, unit, nextTaskFor(v, tasks), Modifier.padding(horizontal = 16.dp, vertical = 8.dp).fillMaxWidth(), tall = true) {
                    nav.navigate(Routes.vehicle(v.id))
                }
            }
        }
    }
}

@Composable
fun VehicleCard(v: Vehicle, unit: String, next: MaintenanceTask?, modifier: Modifier = Modifier, tall: Boolean = false, onClick: () -> Unit) {
    Surface(onClick = onClick, shape = MaterialTheme.shapes.large, modifier = modifier.height(if (tall) 220.dp else 196.dp), shadowElevation = 2.dp) {
        Box(Modifier.fillMaxSize()) {
            VehicleImage(v, Modifier.fillMaxSize())
            Box(Modifier.fillMaxSize().background(Brush.verticalGradient(0f to Color(0x22000000), 0.45f to Color(0x33000000), 1f to Color(0xF0071828))))
            Surface(
                color = Color.Black.copy(alpha = 0.35f), shape = RoundedCornerShape(50),
                modifier = Modifier.padding(12.dp).align(Alignment.TopEnd),
            ) {
                Row(Modifier.padding(horizontal = 10.dp, vertical = 5.dp), verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Filled.Speed, null, tint = Color.White, modifier = Modifier.size(14.dp))
                    Spacer(Modifier.width(5.dp))
                    Text("${Fmt.number(v.odometer)} $unit", style = MaterialTheme.typography.labelMedium, color = Color.White)
                }
            }
            Column(Modifier.align(Alignment.BottomStart).padding(16.dp)) {
                Text(v.title, style = MaterialTheme.typography.titleLarge, color = Color.White, maxLines = 1, overflow = TextOverflow.Ellipsis)
                if (v.nickname.isNotBlank()) Text(v.subtitle, style = MaterialTheme.typography.bodySmall, color = Color.White.copy(alpha = 0.8f), maxLines = 1)
                Spacer(Modifier.height(8.dp))
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Filled.EventRepeat, null, tint = Color(0xFFF4A63A), modifier = Modifier.size(15.dp))
                    Spacer(Modifier.width(6.dp))
                    Text(
                        next?.let { "${it.title} · ${Fmt.relative(it.dueDate)}" } ?: "No reminders set",
                        style = MaterialTheme.typography.labelMedium, color = Color.White.copy(alpha = 0.92f), maxLines = 1, overflow = TextOverflow.Ellipsis,
                    )
                }
            }
        }
    }
}

@Composable
fun VehicleImage(v: Vehicle, modifier: Modifier = Modifier) {
    if (v.photoPath != null) {
        AsyncImage(File(v.photoPath), null, contentScale = ContentScale.Crop, modifier = modifier)
    } else {
        Box(modifier.background(Brush.linearGradient(listOf(Color(v.color), Color(v.color).copy(alpha = 0.55f), Color(0xFF0B2239))))) {
            Image(painterResource(R.drawable.img_engine), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize(), alpha = 0.35f)
            Icon(
                Icons.Filled.DirectionsCar, null, tint = Color.White.copy(alpha = 0.22f),
                modifier = Modifier.align(Alignment.CenterEnd).padding(end = 18.dp).size(120.dp).clip(RoundedCornerShape(8.dp)),
            )
        }
    }
}
