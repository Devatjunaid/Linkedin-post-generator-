package app.homeupkeep.maintenancelog.ui.more

import android.os.Build
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.CloudDownload
import androidx.compose.material.icons.filled.CloudUpload
import androidx.compose.material.icons.filled.DeleteForever
import androidx.compose.material.icons.filled.Edit
import androidx.compose.material.icons.filled.Palette
import androidx.compose.material.icons.filled.WarningAmber
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.ListItem
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SegmentedButton
import androidx.compose.material3.SegmentedButtonDefaults
import androidx.compose.material3.SingleChoiceSegmentedButtonRow
import androidx.compose.material3.Slider
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.BuildConfig
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.DistanceUnit
import app.homeupkeep.maintenancelog.data.ThemeMode
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.components.BackTopBar
import app.homeupkeep.maintenancelog.ui.components.ConfirmDialog
import app.homeupkeep.maintenancelog.ui.components.Field
import app.homeupkeep.maintenancelog.ui.components.LogoMark
import app.homeupkeep.maintenancelog.ui.components.SectionHeader
import app.homeupkeep.maintenancelog.ui.components.SurfaceCard
import kotlinx.coroutines.launch
import java.time.LocalDate

@Composable
fun SettingsScreen(vm: AppViewModel, nav: NavController) {
    val settings by vm.settings.collectAsStateWithLifecycle()
    val s = settings ?: return
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    var editProfile by remember { mutableStateOf(false) }
    var confirmClear by remember { mutableStateOf(false) }
    var pendingImport by remember { mutableStateOf<String?>(null) }

    val notifLauncher = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { }
    val exportLauncher = rememberLauncherForActivityResult(ActivityResultContracts.CreateDocument("application/json")) { uri ->
        if (uri != null) scope.launch {
            val json = vm.exportJson()
            val ok = runCatching { ctx.contentResolver.openOutputStream(uri)?.use { it.write(json.toByteArray()) } }.isSuccess
            Toast.makeText(ctx, if (ok) "Backup saved" else "Couldn't save backup", Toast.LENGTH_SHORT).show()
        }
    }
    val importLauncher = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) scope.launch {
            pendingImport = runCatching { ctx.contentResolver.openInputStream(uri)?.bufferedReader()?.use { it.readText() } }.getOrNull()
            if (pendingImport == null) Toast.makeText(ctx, "Couldn't read that file", Toast.LENGTH_SHORT).show()
        }
    }

    Scaffold(topBar = { BackTopBar("Settings", { nav.popBackStack() }) }) { pad ->
        Column(Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState())) {
            SectionHeader("Profile")
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth(), onClick = { editProfile = true }) {
                ListItem(
                    leadingContent = { LogoMark(size = 44.dp) },
                    headlineContent = { Text(s.homeName, style = MaterialTheme.typography.titleSmall) },
                    supportingContent = { Text(listOf(s.ownerName, s.yearBuilt.takeIf { it.isNotBlank() }?.let { "Built $it" } ?: "").filter { it.isNotBlank() }.joinToString(" · ").ifBlank { "Tap to edit" }) },
                    trailingContent = { androidx.compose.material3.Icon(Icons.Filled.Edit, null) },
                    colors = ListItemDefaults.colors(containerColor = Color.Transparent),
                )
            }

            SectionHeader("Appearance")
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Text("Theme", style = MaterialTheme.typography.titleSmall)
                    SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                        ThemeMode.entries.forEachIndexed { i, m ->
                            SegmentedButton(s.themeMode == m, { vm.updateSettings { it.copy(themeMode = m) } }, SegmentedButtonDefaults.itemShape(i, 3)) {
                                Text(when (m) { ThemeMode.SYSTEM -> "Auto"; ThemeMode.LIGHT -> "Light"; ThemeMode.DARK -> "Dark" })
                            }
                        }
                    }
                    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                        ToggleRow("Wallpaper colors", "Match Material You colors from your wallpaper", s.dynamicColor) { v -> vm.updateSettings { it.copy(dynamicColor = v) } }
                    }
                }
            }

            SectionHeader("Units")
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Text("Distance & fuel", style = MaterialTheme.typography.titleSmall)
                    SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                        DistanceUnit.entries.forEachIndexed { i, u ->
                            SegmentedButton(s.distanceUnit == u, { vm.updateSettings { it.copy(distanceUnit = u) } }, SegmentedButtonDefaults.itemShape(i, 2)) {
                                Text("${u.long} (${u.fuel})")
                            }
                        }
                    }
                }
            }

            SectionHeader("Reminders")
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    ToggleRow("Daily reminder", "A notification when tasks are due or overdue", s.remindersOn) { v ->
                        vm.updateSettings { it.copy(remindersOn = v) }; vm.applyReminderSchedule(v, s.reminderHour)
                        if (v && Build.VERSION.SDK_INT >= 33) notifLauncher.launch(android.Manifest.permission.POST_NOTIFICATIONS)
                    }
                    if (s.remindersOn) {
                        Text("Notify at ${hourLabel(s.reminderHour)}", style = MaterialTheme.typography.bodyMedium)
                        Slider(
                            value = s.reminderHour.toFloat(), valueRange = 5f..21f, steps = 15,
                            onValueChange = { h -> vm.updateSettings { it.copy(reminderHour = h.toInt()) } },
                            onValueChangeFinished = { vm.applyReminderSchedule(true, s.reminderHour) },
                        )
                    }
                    HorizontalDivider()
                    Text("Show as “due soon” within ${s.dueSoonDays} days", style = MaterialTheme.typography.bodyMedium)
                    Slider(value = s.dueSoonDays.toFloat(), valueRange = 3f..30f, onValueChange = { d -> vm.updateSettings { it.copy(dueSoonDays = d.toInt()) } })
                }
            }

            SectionHeader("Your data")
            SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
                Column {
                    ActionRow(Icons.Filled.CloudUpload, "Back up to file", "Save everything as a JSON file you can keep anywhere") {
                        exportLauncher.launch("homeupkeep-backup-${LocalDate.now()}.json")
                    }
                    HorizontalDivider(Modifier.padding(start = 56.dp))
                    ActionRow(Icons.Filled.CloudDownload, "Restore from file", "Replace current data with a backup") {
                        importLauncher.launch(arrayOf("application/json", "text/plain", "application/octet-stream"))
                    }
                    HorizontalDivider(Modifier.padding(start = 56.dp))
                    ActionRow(Icons.Filled.DeleteForever, "Erase all data", "Start over with a clean slate", destructive = true) { confirmClear = true }
                }
            }
            Text(
                "Version ${BuildConfig.VERSION_NAME}", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth().padding(24.dp).navigationBarsPadding(),
            )
        }
    }

    if (editProfile) {
        var owner by remember { mutableStateOf(s.ownerName) }
        var home by remember { mutableStateOf(s.homeName) }
        var built by remember { mutableStateOf(s.yearBuilt) }
        AlertDialog(
            onDismissRequest = { editProfile = false },
            title = { Text("Your home") },
            text = {
                Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Field(owner, { owner = it }, "Your first name")
                    Field(home, { home = it }, "Home nickname")
                    Field(built, { built = it.filter(Char::isDigit).take(4) }, "Year built", keyboard = androidx.compose.ui.text.input.KeyboardType.Number)
                }
            },
            confirmButton = {
                TextButton(onClick = {
                    vm.updateSettings { it.copy(ownerName = owner.trim(), homeName = home.trim().ifBlank { "My Home" }, yearBuilt = built) }
                    editProfile = false
                }) { Text("Save") }
            },
            dismissButton = { TextButton(onClick = { editProfile = false }) { Text("Cancel") } },
        )
    }
    if (confirmClear) ConfirmDialog(
        "Erase all data?", "Vehicles, tasks, history, inventory and contacts will be permanently deleted. Consider backing up first.", "Erase",
        onConfirm = { vm.clearAll(); Toast.makeText(ctx, "All data erased", Toast.LENGTH_SHORT).show() },
        onDismiss = { confirmClear = false }, icon = Icons.Filled.WarningAmber,
    )
    pendingImport?.let { text ->
        ConfirmDialog(
            "Restore this backup?", "Your current data will be replaced with the contents of the backup file.", "Restore",
            onConfirm = {
                scope.launch {
                    val r = vm.importJson(text)
                    Toast.makeText(ctx, if (r.isSuccess) "Backup restored" else "That file isn't a valid HomeUpkeep backup", Toast.LENGTH_LONG).show()
                }
            },
            onDismiss = { pendingImport = null }, destructive = false,
        )
    }
}

private fun hourLabel(h: Int) = when {
    h == 0 -> "12:00 AM"; h < 12 -> "$h:00 AM"; h == 12 -> "12:00 PM"; else -> "${h - 12}:00 PM"
}

@Composable
private fun ToggleRow(title: String, subtitle: String, checked: Boolean, onChange: (Boolean) -> Unit) {
    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(title, style = MaterialTheme.typography.titleSmall)
            Text(subtitle, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        Spacer(Modifier.width(12.dp))
        Switch(checked, onChange)
    }
}

@Composable
private fun ActionRow(icon: androidx.compose.ui.graphics.vector.ImageVector, title: String, subtitle: String, destructive: Boolean = false, onClick: () -> Unit) {
    val color = if (destructive) MaterialTheme.colorScheme.error else MaterialTheme.colorScheme.onSurface
    ListItem(
        leadingContent = { androidx.compose.material3.Icon(icon, null, tint = if (destructive) color else MaterialTheme.colorScheme.primary) },
        headlineContent = { Text(title, color = color, style = MaterialTheme.typography.titleSmall) },
        supportingContent = { Text(subtitle, style = MaterialTheme.typography.bodySmall) },
        colors = ListItemDefaults.colors(containerColor = Color.Transparent),
        modifier = Modifier.clickableItem(onClick),
    )
}

@Composable
fun AboutScreen(onBack: () -> Unit) {
    Scaffold(topBar = { BackTopBar("About", onBack) }) { pad ->
        Column(
            Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState()).padding(20.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Image(
                painterResource(R.drawable.img_hero_house), null, contentScale = ContentScale.Crop,
                modifier = Modifier.fillMaxWidth().height(180.dp).clip(MaterialTheme.shapes.large),
            )
            Spacer(Modifier.height(20.dp))
            LogoMark(size = 72.dp)
            Spacer(Modifier.height(12.dp))
            Text("HomeUpkeep", style = MaterialTheme.typography.headlineSmall)
            Text("Home & Garage Maintenance Log · v${BuildConfig.VERSION_NAME}", style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
            Spacer(Modifier.height(20.dp))
            SurfaceCard(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(18.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Text("Built for homeowners", style = MaterialTheme.typography.titleSmall)
                    Text(
                        "HomeUpkeep helps you stay on top of the hundreds of small jobs that keep a house and the cars in its driveway in great shape — and keeps a tidy record of everything you've done.",
                        style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                    HorizontalDivider()
                    Text("Your privacy", style = MaterialTheme.typography.titleSmall)
                    Text(
                        "Your records stay on your device. HomeUpkeep doesn't require an account and doesn't collect personal information. Backups are saved only where you choose.",
                        style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                    HorizontalDivider()
                    Text("Credits", style = MaterialTheme.typography.titleSmall)
                    Text(
                        "Photography courtesy of photographers on Pexels and Unsplash. Typeface: Plus Jakarta Sans (SIL Open Font License).",
                        style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
            }
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }
}
