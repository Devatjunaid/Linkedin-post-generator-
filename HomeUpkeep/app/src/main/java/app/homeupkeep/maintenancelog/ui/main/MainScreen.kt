package app.homeupkeep.maintenancelog.ui.main

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ExitToApp
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.DirectionsCar
import androidx.compose.material.icons.filled.EventRepeat
import androidx.compose.material.icons.filled.Garage
import androidx.compose.material.icons.filled.History
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Inventory2
import androidx.compose.material.icons.filled.LocalGasStation
import androidx.compose.material.icons.filled.MoreHoriz
import androidx.compose.material.icons.filled.ReceiptLong
import androidx.compose.material.icons.filled.TaskAlt
import androidx.compose.material.icons.outlined.Garage
import androidx.compose.material.icons.outlined.History
import androidx.compose.material.icons.outlined.Home
import androidx.compose.material.icons.outlined.MoreHoriz
import androidx.compose.material.icons.outlined.TaskAlt
import androidx.compose.material3.Badge
import androidx.compose.material3.BadgedBox
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExtendedFloatingActionButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.DueState
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.LogoMark
import app.homeupkeep.maintenancelog.ui.garage.GarageScreen
import app.homeupkeep.maintenancelog.ui.history.HistoryScreen
import app.homeupkeep.maintenancelog.ui.home.HomeScreen
import app.homeupkeep.maintenancelog.ui.more.MoreScreen
import app.homeupkeep.maintenancelog.ui.state
import app.homeupkeep.maintenancelog.ui.tasks.TasksScreen
import app.homeupkeep.maintenancelog.ui.theme.Brand

private data class Tab(val label: String, val selected: ImageVector, val unselected: ImageVector)

private val tabs = listOf(
    Tab("Home", Icons.Filled.Home, Icons.Outlined.Home),
    Tab("Tasks", Icons.Filled.TaskAlt, Icons.Outlined.TaskAlt),
    Tab("Garage", Icons.Filled.Garage, Icons.Outlined.Garage),
    Tab("History", Icons.Filled.History, Icons.Outlined.History),
    Tab("More", Icons.Filled.MoreHoriz, Icons.Outlined.MoreHoriz),
)

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MainScreen(vm: AppViewModel, nav: NavController, onExit: () -> Unit) {
    var tab by rememberSaveable { mutableIntStateOf(0) }
    var showExit by remember { mutableStateOf(false) }
    var showQuickAdd by remember { mutableStateOf(false) }
    val tasks by vm.tasks.collectAsStateWithLifecycle()
    val vehicles by vm.vehicles.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val vMap = vehicles.associateBy { it.id }
    val dueSoonDays = settings?.dueSoonDays ?: 14
    val overdue = tasks.count { it.state(vMap, dueSoonDays) == DueState.OVERDUE }
    val dueSoon = tasks.count { it.state(vMap, dueSoonDays) == DueState.DUE_SOON }

    BackHandler {
        if (tab != 0) tab = 0 else showExit = true
    }

    Scaffold(
        contentWindowInsets = WindowInsets(0, 0, 0, 0),
        bottomBar = {
            NavigationBar(containerColor = MaterialTheme.colorScheme.surfaceContainerLowest, tonalElevation = 0.dp) {
                tabs.forEachIndexed { i, t ->
                    NavigationBarItem(
                        selected = tab == i, onClick = { tab = i },
                        icon = {
                            if (i == 1 && overdue > 0) {
                                BadgedBox(badge = { Badge { Text("$overdue") } }) { Icon(if (tab == i) t.selected else t.unselected, t.label) }
                            } else Icon(if (tab == i) t.selected else t.unselected, t.label)
                        },
                        label = { Text(t.label) },
                    )
                }
            }
        },
        floatingActionButton = {
            val (label, action) = when (tab) {
                0 -> "Add" to { showQuickAdd = true }
                1 -> "New task" to { nav.navigate(Routes.taskEdit()) }
                2 -> "Add vehicle" to { nav.navigate(Routes.vehicleEdit()) }
                3 -> "Log service" to { nav.navigate(Routes.recordEdit()) }
                else -> null to {}
            }
            if (label != null) {
                ExtendedFloatingActionButton(
                    onClick = action, icon = { Icon(Icons.Filled.Add, null) }, text = { Text(label) },
                    containerColor = Brand.Amber, contentColor = Brand.Navy,
                )
            }
        },
    ) { padding ->
        Box(Modifier.fillMaxSize().padding(padding)) {
            AnimatedContent(tab, transitionSpec = { fadeIn(tween(220)) togetherWith fadeOut(tween(150)) }, label = "tabs") { t ->
                when (t) {
                    0 -> HomeScreen(vm, nav, onOpenTab = { tab = it })
                    1 -> TasksScreen(vm, nav)
                    2 -> GarageScreen(vm, nav)
                    3 -> HistoryScreen(vm, nav)
                    else -> MoreScreen(vm, nav)
                }
            }
        }
    }

    if (showQuickAdd) {
        ModalBottomSheet(onDismissRequest = { showQuickAdd = false }, sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true)) {
            Column(Modifier.padding(horizontal = 20.dp).navigationBarsPadding().padding(bottom = 16.dp)) {
                Text("Quick add", style = MaterialTheme.typography.titleLarge)
                Spacer(Modifier.height(16.dp))
                val items = buildList {
                    add(Triple("Maintenance task", Icons.Filled.EventRepeat) { nav.navigate(Routes.taskEdit()) })
                    add(Triple("Service record", Icons.Filled.ReceiptLong) { nav.navigate(Routes.recordEdit()) })
                    add(Triple("Vehicle", Icons.Filled.DirectionsCar) { nav.navigate(Routes.vehicleEdit()) })
                    if (vehicles.isNotEmpty()) add(Triple("Fuel fill-up", Icons.Filled.LocalGasStation) { nav.navigate(Routes.fuelEdit(vehicles.first().id)) })
                    add(Triple("Home inventory item", Icons.Filled.Inventory2) { nav.navigate(Routes.assetEdit()) })
                    add(Triple("From templates", Icons.Filled.TaskAlt) { nav.navigate(Routes.templates()) })
                }
                items.chunked(3).forEach { row ->
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                        row.forEach { (label, icon, go) ->
                            Surface(
                                onClick = { showQuickAdd = false; go() },
                                shape = MaterialTheme.shapes.medium,
                                color = MaterialTheme.colorScheme.surfaceContainer,
                                modifier = Modifier.weight(1f).height(104.dp),
                            ) {
                                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.SpaceBetween) {
                                    Box(Modifier.size(38.dp).clip(RoundedCornerShape(12.dp)).background(MaterialTheme.colorScheme.primaryContainer), contentAlignment = Alignment.Center) {
                                        Icon(icon, null, tint = MaterialTheme.colorScheme.onPrimaryContainer)
                                    }
                                    Text(label, style = MaterialTheme.typography.labelLarge, maxLines = 2)
                                }
                            }
                        }
                        repeat(3 - row.size) { Spacer(Modifier.weight(1f)) }
                    }
                    Spacer(Modifier.height(12.dp))
                }
            }
        }
    }

    if (showExit) ExitDialog(overdue = overdue, dueSoon = dueSoon, onStay = { showExit = false }, onExit = onExit)
}

@Composable
private fun ExitDialog(overdue: Int, dueSoon: Int, onStay: () -> Unit, onExit: () -> Unit) {
    Dialog(onDismissRequest = onStay, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Surface(
            shape = RoundedCornerShape(28.dp),
            color = MaterialTheme.colorScheme.surfaceContainerLowest,
            modifier = Modifier.padding(horizontal = 28.dp).fillMaxWidth(),
        ) {
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                Box(Modifier.fillMaxWidth().height(150.dp)) {
                    Image(painterResource(R.drawable.img_house_dusk), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
                    Box(Modifier.fillMaxSize().background(Brush.verticalGradient(listOf(Color.Transparent, Brand.Navy.copy(alpha = 0.75f)))))
                }
                LogoMark(size = 68.dp, modifier = Modifier.offset(y = (-34).dp))
                Column(Modifier.offset(y = (-20).dp).padding(horizontal = 24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text("Heading out?", style = MaterialTheme.typography.headlineSmall)
                    Spacer(Modifier.height(8.dp))
                    val msg = when {
                        overdue > 0 -> "You have $overdue overdue ${if (overdue == 1) "task" else "tasks"}. We'll keep them here for you."
                        dueSoon > 0 -> "$dueSoon ${if (dueSoon == 1) "task is" else "tasks are"} coming up soon. See you next time!"
                        else -> "Everything's on track. See you next time!"
                    }
                    Text(msg, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant, textAlign = TextAlign.Center)
                    Spacer(Modifier.height(22.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                        OutlinedButton(onClick = onStay, modifier = Modifier.weight(1f).height(50.dp)) { Text("Stay") }
                        Button(
                            onClick = onExit, modifier = Modifier.weight(1f).height(50.dp),
                            colors = ButtonDefaults.buttonColors(containerColor = Brand.Navy, contentColor = Color.White),
                        ) {
                            Icon(Icons.AutoMirrored.Filled.ExitToApp, null, Modifier.size(18.dp))
                            Spacer(Modifier.width(6.dp))
                            Text("Exit")
                        }
                    }
                }
            }
        }
    }
}
