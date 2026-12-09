package app.homeupkeep.maintenancelog.ui.more

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowRight
import androidx.compose.material.icons.filled.Checklist
import androidx.compose.material.icons.filled.Engineering
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Insights
import androidx.compose.material.icons.filled.Inventory2
import androidx.compose.material.icons.filled.LibraryAdd
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material.icons.filled.Share
import androidx.compose.material.icons.filled.StarRate
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.ListItem
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.LogoMark
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.components.SectionHeader
import app.homeupkeep.maintenancelog.ui.components.SurfaceCard
import app.homeupkeep.maintenancelog.ui.theme.Brand

@Composable
fun MoreScreen(vm: AppViewModel, nav: NavController) {
    val settings by vm.settings.collectAsStateWithLifecycle()
    val assets by vm.assets.collectAsStateWithLifecycle()
    val contractors by vm.contractors.collectAsStateWithLifecycle()
    val ctx = LocalContext.current

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = 32.dp)) {
        item {
            PhotoHeader(
                R.drawable.img_house_sunset, title = settings?.homeName ?: "My Home", eyebrow = "Your place",
                subtitle = settings?.ownerName?.takeIf { it.isNotBlank() }?.let { "Managed by $it" }, height = 210.dp,
                actions = { LogoMark(size = 40.dp, modifier = Modifier.padding(8.dp)) },
            )
        }
        item { SectionHeader("Organize") }
        item {
            MenuGroup(
                listOf(
                    MenuItem("Home inventory", "${assets.size} appliances & systems, warranties", Icons.Filled.Inventory2, Color(0xFF7E57C2)) { nav.navigate(Routes.INVENTORY) },
                    MenuItem("Pros & contacts", "${contractors.size} saved service providers", Icons.Filled.Engineering, Color(0xFF00897B)) { nav.navigate(Routes.CONTRACTORS) },
                    MenuItem("Seasonal checklists", "Spring, summer, fall & winter", Icons.Filled.Checklist, Color(0xFF43A047)) { nav.navigate(Routes.SEASONAL) },
                    MenuItem("Task library", "Proven schedules for home & auto", Icons.Filled.LibraryAdd, Brand.Amber) { nav.navigate(Routes.templates()) },
                )
            )
        }
        item { SectionHeader("Insights") }
        item {
            MenuGroup(listOf(MenuItem("Spending reports", "By category, month and vehicle", Icons.Filled.Insights, Color(0xFF1D5C96)) { nav.navigate(Routes.REPORTS) }))
        }
        item { SectionHeader("App") }
        item {
            MenuGroup(
                listOf(
                    MenuItem("Settings", "Appearance, units, reminders, backup", Icons.Filled.Settings, Color(0xFF546E7A)) { nav.navigate(Routes.SETTINGS) },
                    MenuItem("Share HomeUpkeep", "Tell a friend or neighbor", Icons.Filled.Share, Color(0xFFEC407A)) {
                        val send = android.content.Intent(android.content.Intent.ACTION_SEND).apply {
                            type = "text/plain"
                            putExtra(android.content.Intent.EXTRA_TEXT, "I keep track of my home and car maintenance with HomeUpkeep: https://play.google.com/store/apps/details?id=${ctx.packageName}")
                        }
                        ctx.startActivity(android.content.Intent.createChooser(send, "Share via"))
                    },
                    MenuItem("Rate the app", "Your feedback helps a lot", Icons.Filled.StarRate, Color(0xFFF4A63A)) {
                        runCatching {
                            ctx.startActivity(android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse("market://details?id=${ctx.packageName}")))
                        }.onFailure {
                            ctx.startActivity(android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse("https://play.google.com/store/apps/details?id=${ctx.packageName}")))
                        }
                    },
                    MenuItem("About", "Version, credits & privacy", Icons.Filled.Info, Color(0xFF78909C)) { nav.navigate(Routes.ABOUT) },
                )
            )
        }
    }
}

data class MenuItem(val title: String, val subtitle: String, val icon: ImageVector, val color: Color, val onClick: () -> Unit)

@Composable
fun MenuGroup(items: List<MenuItem>) {
    SurfaceCard(Modifier.padding(horizontal = 16.dp).fillMaxWidth()) {
        Column {
            items.forEachIndexed { i, item ->
                ListItem(
                    headlineContent = { Text(item.title, style = MaterialTheme.typography.titleSmall) },
                    supportingContent = { Text(item.subtitle, style = MaterialTheme.typography.bodySmall) },
                    leadingContent = {
                        Box(Modifier.size(40.dp).clip(RoundedCornerShape(12.dp)).background(item.color.copy(alpha = 0.15f)), contentAlignment = Alignment.Center) {
                            Icon(item.icon, null, tint = item.color)
                        }
                    },
                    trailingContent = { Icon(Icons.AutoMirrored.Filled.KeyboardArrowRight, null) },
                    colors = ListItemDefaults.colors(containerColor = Color.Transparent),
                    modifier = Modifier.clickableItem(item.onClick),
                )
                if (i < items.lastIndex) HorizontalDivider(Modifier.padding(start = 72.dp), color = MaterialTheme.colorScheme.outlineVariant.copy(alpha = 0.5f))
            }
        }
    }
}

fun Modifier.clickableItem(onClick: () -> Unit) = clickable(onClick = onClick)
