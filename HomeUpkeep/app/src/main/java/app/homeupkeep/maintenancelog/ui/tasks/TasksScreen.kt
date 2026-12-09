package app.homeupkeep.maintenancelog.ui.tasks

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.DirectionsCar
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.LibraryAdd
import androidx.compose.material3.FilterChip
import androidx.compose.material3.FilterChipDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.DueState
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.EmptyState
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.components.SectionHeader
import app.homeupkeep.maintenancelog.ui.components.TaskCard
import app.homeupkeep.maintenancelog.ui.components.color
import app.homeupkeep.maintenancelog.ui.state

private enum class ScopeFilter(val label: String) { ALL("All"), HOME("Home"), VEHICLE("Vehicles") }

@Composable
fun TasksScreen(vm: AppViewModel, nav: NavController) {
    val tasks by vm.tasks.collectAsStateWithLifecycle()
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val s = settings ?: return
    var scope by rememberSaveable { mutableStateOf(ScopeFilter.ALL) }
    var stateFilter by rememberSaveable { mutableStateOf<DueState?>(null) }
    val vMap = vehicles.associateBy { it.id }

    val filtered = tasks.filter {
        when (scope) {
            ScopeFilter.ALL -> true
            ScopeFilter.HOME -> it.scope == Scope.HOME
            ScopeFilter.VEHICLE -> it.scope == Scope.VEHICLE
        }
    }.map { it to it.state(vMap, s.dueSoonDays) }
        .filter { stateFilter == null || it.second == stateFilter }
    val grouped = filtered.groupBy { it.second }

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 96.dp)) {
        item {
            PhotoHeader(
                R.drawable.img_tools_flat, title = "Maintenance tasks",
                eyebrow = "Plan", subtitle = "${tasks.size} active · ${filtered.count { it.second == DueState.OVERDUE }} overdue",
                height = 200.dp,
            )
        }
        item {
            Column(Modifier.padding(top = 12.dp)) {
                LazyRow(contentPadding = PaddingValues(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(ScopeFilter.entries) { f ->
                        FilterChip(
                            selected = scope == f, onClick = { scope = f }, label = { Text(f.label) },
                            leadingIcon = when (f) {
                                ScopeFilter.HOME -> { { Icon(Icons.Filled.Home, null) } }
                                ScopeFilter.VEHICLE -> { { Icon(Icons.Filled.DirectionsCar, null) } }
                                else -> null
                            },
                        )
                    }
                    item { androidx.compose.foundation.layout.Spacer(Modifier.padding(4.dp)) }
                    items(DueState.entries) { st ->
                        val label = when (st) { DueState.OVERDUE -> "Overdue"; DueState.DUE_SOON -> "Due soon"; DueState.UPCOMING -> "Upcoming" }
                        FilterChip(
                            selected = stateFilter == st, onClick = { stateFilter = if (stateFilter == st) null else st },
                            label = { Text(label) },
                            colors = FilterChipDefaults.filterChipColors(selectedContainerColor = st.color().copy(alpha = 0.2f), selectedLabelColor = st.color()),
                        )
                    }
                }
            }
        }
        if (filtered.isEmpty()) {
            item {
                EmptyState(
                    R.drawable.img_drill,
                    title = if (tasks.isEmpty()) "No tasks yet" else "Nothing here",
                    message = if (tasks.isEmpty()) "Pick from the task library to set up recurring reminders in seconds." else "No tasks match these filters.",
                    action = if (tasks.isEmpty()) "Open task library" else null,
                    onAction = { nav.navigate(Routes.templates()) },
                )
            }
        } else {
            listOf(DueState.OVERDUE, DueState.DUE_SOON, DueState.UPCOMING).forEach { st ->
                val group = grouped[st].orEmpty()
                if (group.isNotEmpty()) {
                    item(key = "h$st") {
                        val title = when (st) { DueState.OVERDUE -> "Overdue"; DueState.DUE_SOON -> "Coming up"; DueState.UPCOMING -> "Later" }
                        SectionHeader("$title · ${group.size}")
                    }
                    items(group, key = { it.first.id }) { (t, state) ->
                        TaskCard(
                            t, state, t.vehicleId?.let { vMap[it] }, s.distanceUnit.short,
                            onClick = { nav.navigate(Routes.taskEdit(t.id)) },
                            onComplete = { nav.navigate(Routes.complete(t.id)) },
                            modifier = Modifier.padding(horizontal = 16.dp, vertical = 5.dp).animateItem(),
                        )
                    }
                }
            }
            item {
                Row(Modifier.fillMaxWidth().padding(16.dp), horizontalArrangement = Arrangement.Center, verticalAlignment = Alignment.CenterVertically) {
                    TextButton(onClick = { nav.navigate(Routes.templates()) }) {
                        Icon(Icons.Filled.LibraryAdd, null); androidx.compose.foundation.layout.Spacer(Modifier.padding(4.dp)); Text("Add from task library")
                    }
                }
            }
        }
    }
}
