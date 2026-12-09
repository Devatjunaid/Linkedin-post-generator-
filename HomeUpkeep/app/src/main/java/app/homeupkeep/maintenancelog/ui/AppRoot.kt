package app.homeupkeep.maintenancelog.ui

import android.Manifest
import android.os.Build
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.material3.MaterialTheme
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.ui.garage.FuelEditScreen
import app.homeupkeep.maintenancelog.ui.garage.VehicleDetailScreen
import app.homeupkeep.maintenancelog.ui.garage.VehicleEditScreen
import app.homeupkeep.maintenancelog.ui.history.RecordEditScreen
import app.homeupkeep.maintenancelog.ui.main.MainScreen
import app.homeupkeep.maintenancelog.ui.more.AboutScreen
import app.homeupkeep.maintenancelog.ui.more.AssetEditScreen
import app.homeupkeep.maintenancelog.ui.more.ContractorEditScreen
import app.homeupkeep.maintenancelog.ui.more.ContractorsScreen
import app.homeupkeep.maintenancelog.ui.more.InventoryScreen
import app.homeupkeep.maintenancelog.ui.more.ReportsScreen
import app.homeupkeep.maintenancelog.ui.more.SeasonalScreen
import app.homeupkeep.maintenancelog.ui.more.SettingsScreen
import app.homeupkeep.maintenancelog.ui.more.TemplatesScreen
import app.homeupkeep.maintenancelog.ui.onboarding.OnboardingScreen
import app.homeupkeep.maintenancelog.ui.splash.SplashScreen
import app.homeupkeep.maintenancelog.ui.tasks.CompleteTaskScreen
import app.homeupkeep.maintenancelog.ui.tasks.TaskEditScreen
import app.homeupkeep.maintenancelog.ui.theme.HomeUpkeepTheme

object Routes {
    const val MAIN = "main"
    fun taskEdit(id: Long = 0, vehicleId: Long = 0, scope: Scope = Scope.HOME) = "task/edit?id=$id&vehicleId=$vehicleId&scope=${scope.name}"
    fun complete(id: Long) = "task/complete/$id"
    fun vehicle(id: Long) = "vehicle/$id"
    fun vehicleEdit(id: Long = 0) = "vehicle/edit?id=$id"
    fun fuelEdit(vehicleId: Long, id: Long = 0) = "fuel/edit?vehicleId=$vehicleId&id=$id"
    fun recordEdit(id: Long = 0, vehicleId: Long = 0, scope: Scope = Scope.HOME) = "record/edit?id=$id&vehicleId=$vehicleId&scope=${scope.name}"
    const val INVENTORY = "inventory"
    fun assetEdit(id: Long = 0) = "asset/edit?id=$id"
    const val CONTRACTORS = "contractors"
    fun contractorEdit(id: Long = 0) = "contractor/edit?id=$id"
    const val SEASONAL = "seasonal"
    const val REPORTS = "reports"
    fun templates(vehicleId: Long = 0) = "templates?vehicleId=$vehicleId"
    const val SETTINGS = "settings"
    const val ABOUT = "about"
}

@Composable
fun AppRoot(vm: AppViewModel, onExit: () -> Unit) {
    val settings by vm.settings.collectAsStateWithLifecycle()
    val s = settings ?: return
    Fmt.currencyCode = s.currency

    HomeUpkeepTheme(mode = s.themeMode, dynamicColor = s.dynamicColor) {
        var splashDone by rememberSaveable { mutableStateOf(false) }
        val notifLauncher = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { }

        val stage = when {
            !splashDone -> 0
            !s.onboarded -> 1
            else -> 2
        }
        var justOnboarded by rememberSaveable { mutableStateOf(false) }
        LaunchedEffect(stage) {
            if (stage == 1) justOnboarded = true
            if (stage == 2) {
                vm.applyReminderSchedule(s.remindersOn, s.reminderHour)
                if (justOnboarded && Build.VERSION.SDK_INT >= 33 && s.remindersOn) notifLauncher.launch(Manifest.permission.POST_NOTIFICATIONS)
            }
        }

        AnimatedContent(
            targetState = stage,
            transitionSpec = { (fadeIn(tween(500)) + scaleIn(initialScale = 1.04f, animationSpec = tween(500))) togetherWith fadeOut(tween(350)) },
            label = "root",
            modifier = Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background),
        ) { st ->
            when (st) {
                0 -> SplashScreen(onFinished = { splashDone = true })
                1 -> OnboardingScreen { owner, home, unit ->
                    vm.updateSettings { it.copy(onboarded = true, ownerName = owner, homeName = home, distanceUnit = unit) }
                }
                else -> AppNav(vm, onExit)
            }
        }
    }
}

@Composable
private fun AppNav(vm: AppViewModel, onExit: () -> Unit) {
    val nav = rememberNavController()
    val back: () -> Unit = { nav.popBackStack() }
    val idArg = navArgument("id") { type = NavType.LongType; defaultValue = 0L }
    val vehicleArg = navArgument("vehicleId") { type = NavType.LongType; defaultValue = 0L }
    val scopeArg = navArgument("scope") { type = NavType.StringType; defaultValue = Scope.HOME.name }

    Box(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        NavHost(
            navController = nav, startDestination = Routes.MAIN,
            enterTransition = { slideInHorizontally(tween(320)) { it / 4 } + fadeIn(tween(320)) },
            exitTransition = { fadeOut(tween(200)) },
            popEnterTransition = { fadeIn(tween(250)) },
            popExitTransition = { slideOutHorizontally(tween(280)) { it / 4 } + fadeOut(tween(280)) },
        ) {
            composable(Routes.MAIN) { MainScreen(vm, nav, onExit) }
            composable("task/edit?id={id}&vehicleId={vehicleId}&scope={scope}", listOf(idArg, vehicleArg, scopeArg)) { e ->
                val a = e.arguments!!
                TaskEditScreen(vm, a.getLong("id"), a.getLong("vehicleId"), Scope.valueOf(a.getString("scope") ?: "HOME"), back) { tid ->
                    nav.navigate(Routes.complete(tid)) { popUpTo(Routes.MAIN) }
                }
            }
            composable("task/complete/{id}", listOf(idArg)) { e -> CompleteTaskScreen(vm, e.arguments!!.getLong("id"), back) }
            composable("vehicle/{id}", listOf(idArg)) { e -> VehicleDetailScreen(vm, e.arguments!!.getLong("id"), nav) }
            composable("vehicle/edit?id={id}", listOf(idArg)) { e -> VehicleEditScreen(vm, e.arguments!!.getLong("id"), nav) }
            composable("fuel/edit?vehicleId={vehicleId}&id={id}", listOf(vehicleArg, idArg)) { e ->
                FuelEditScreen(vm, e.arguments!!.getLong("vehicleId"), e.arguments!!.getLong("id"), back)
            }
            composable("record/edit?id={id}&vehicleId={vehicleId}&scope={scope}", listOf(idArg, vehicleArg, scopeArg)) { e ->
                val a = e.arguments!!
                RecordEditScreen(vm, a.getLong("id"), a.getLong("vehicleId"), Scope.valueOf(a.getString("scope") ?: "HOME"), back)
            }
            composable(Routes.INVENTORY) { InventoryScreen(vm, nav) }
            composable("asset/edit?id={id}", listOf(idArg)) { e -> AssetEditScreen(vm, e.arguments!!.getLong("id"), back) }
            composable(Routes.CONTRACTORS) { ContractorsScreen(vm, nav) }
            composable("contractor/edit?id={id}", listOf(idArg)) { e -> ContractorEditScreen(vm, e.arguments!!.getLong("id"), back) }
            composable(Routes.SEASONAL) { SeasonalScreen(vm, back) }
            composable(Routes.REPORTS) { ReportsScreen(vm, back) }
            composable("templates?vehicleId={vehicleId}", listOf(vehicleArg)) { e -> TemplatesScreen(vm, e.arguments!!.getLong("vehicleId"), back) }
            composable(Routes.SETTINGS) { SettingsScreen(vm, nav) }
            composable(Routes.ABOUT) { AboutScreen(back) }
        }
    }
}
