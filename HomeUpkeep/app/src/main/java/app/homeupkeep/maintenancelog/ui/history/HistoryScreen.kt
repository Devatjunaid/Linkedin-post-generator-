package app.homeupkeep.maintenancelog.ui.history

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.Category
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.EmptyState
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.components.RecordRow
import app.homeupkeep.maintenancelog.ui.components.icon
import app.homeupkeep.maintenancelog.ui.components.tint
import java.time.LocalDate

@Composable
fun HistoryScreen(vm: AppViewModel, nav: NavController) {
    val records by vm.records.collectAsStateWithLifecycle()
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    var query by rememberSaveable { mutableStateOf("") }
    var category by rememberSaveable { mutableStateOf<Category?>(null) }
    val vMap = vehicles.associateBy { it.id }
    val used = records.map { it.category }.distinct().sortedBy { it.ordinal }

    val filtered = records.filter { r ->
        (category == null || r.category == category) &&
            (query.isBlank() || listOf(r.title, r.provider, r.notes, r.category.label, r.vehicleId?.let { vMap[it]?.title } ?: "")
                .any { it.contains(query.trim(), ignoreCase = true) })
    }
    val byMonth = filtered.groupBy { it.localDate.withDayOfMonth(1) }.toSortedMap(compareByDescending { it })
    val year = LocalDate.now().year

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 96.dp)) {
        item {
            PhotoHeader(
                R.drawable.img_hammer, title = "Service history", eyebrow = "Log",
                subtitle = "${records.size} records · ${Fmt.money(records.filter { it.localDate.year == year }.sumOf { it.cost }, false)} spent in $year",
                height = 210.dp,
            )
        }
        item {
            OutlinedTextField(
                query, { query = it }, placeholder = { Text("Search repairs, providers, notes…") },
                leadingIcon = { Icon(Icons.Filled.Search, null) },
                trailingIcon = if (query.isNotEmpty()) { { IconButton(onClick = { query = "" }) { Icon(Icons.Filled.Close, "Clear") } } } else null,
                singleLine = true, shape = MaterialTheme.shapes.extraLarge,
                colors = OutlinedTextFieldDefaults.colors(
                    unfocusedContainerColor = MaterialTheme.colorScheme.surfaceContainerLowest,
                    focusedContainerColor = MaterialTheme.colorScheme.surfaceContainerLowest,
                ),
                modifier = Modifier.fillMaxWidth().offset(y = (-26).dp).padding(horizontal = 16.dp),
            )
        }
        if (used.size > 1) {
            item {
                LazyRow(Modifier.offset(y = (-14).dp), contentPadding = PaddingValues(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    item { FilterChip(category == null, { category = null }, label = { Text("All") }) }
                    items(used) { c ->
                        FilterChip(
                            category == c, { category = if (category == c) null else c }, label = { Text(c.label) },
                            leadingIcon = { Icon(c.icon, null, tint = c.tint) },
                        )
                    }
                }
            }
        }
        if (filtered.isEmpty()) {
            item {
                EmptyState(
                    R.drawable.img_living,
                    if (records.isEmpty()) "Your history starts here" else "No matches",
                    if (records.isEmpty()) "Every completed task and repair you log builds a full record of your home and vehicles — great for resale and warranty claims."
                    else "Try a different search or filter.",
                    action = if (records.isEmpty()) "Log a service" else null, onAction = { nav.navigate(Routes.recordEdit()) },
                )
            }
        }
        byMonth.forEach { (month, list) ->
            item(key = "m$month") {
                Row(Modifier.fillMaxWidth().padding(start = 20.dp, end = 20.dp, top = 14.dp, bottom = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                    Text(Fmt.month(month), style = MaterialTheme.typography.titleSmall, modifier = Modifier.weight(1f))
                    Text(Fmt.money(list.sumOf { it.cost }), style = MaterialTheme.typography.labelLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
            items(list, key = { it.id }) { r ->
                RecordRow(r, r.vehicleId?.let { vMap[it] }, onClick = { nav.navigate(Routes.recordEdit(r.id)) },
                    modifier = Modifier.padding(horizontal = 16.dp, vertical = 4.dp).animateItem())
            }
        }
    }
}
