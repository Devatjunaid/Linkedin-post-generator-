package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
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
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ExitToApp
import androidx.compose.material.icons.automirrored.rounded.KeyboardArrowRight
import androidx.compose.material.icons.rounded.DarkMode
import androidx.compose.material.icons.rounded.Info
import androidx.compose.material.icons.rounded.Percent
import androidx.compose.material.icons.rounded.Public
import androidx.compose.material.icons.rounded.Share
import androidx.compose.material.icons.rounded.Shield
import androidx.compose.material.icons.rounded.Star
import androidx.compose.material.icons.rounded.Tune
import androidx.compose.material.icons.rounded.Vibration
import androidx.compose.material.icons.rounded.Verified
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Slider
import androidx.compose.material3.SliderDefaults
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.BuildConfig
import com.malalapps.tipsplitcalculator.data.RoundMode
import com.malalapps.tipsplitcalculator.data.ThemeMode
import com.malalapps.tipsplitcalculator.ui.components.AppIntents
import com.malalapps.tipsplitcalculator.ui.components.AppLogo
import com.malalapps.tipsplitcalculator.ui.components.IconBadge
import com.malalapps.tipsplitcalculator.ui.components.SegmentedControl
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.theme.Brand
import kotlin.math.roundToInt

@Composable
fun SettingsScreen(vm: AppViewModel, contentPadding: PaddingValues, onPickCountry: () -> Unit, onExit: () -> Unit) {
    val cs = MaterialTheme.colorScheme
    val context = LocalContext.current
    var dialog by remember { mutableStateOf<String?>(null) }

    Column(
        Modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(contentPadding)
            .padding(horizontal = 18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Text("Settings", style = MaterialTheme.typography.headlineSmall, color = cs.onBackground, modifier = Modifier.padding(top = 8.dp))

        // App identity card
        Box(Modifier.fillMaxWidth().clip(RoundedCornerShape(28.dp)).background(Brand.Hero)) {
            Canvas(Modifier.matchParentSize()) {
                drawCircle(Color.White.copy(alpha = 0.12f), radius = size.height * 0.8f, center = Offset(size.width, size.height))
            }
            Row(Modifier.padding(20.dp), verticalAlignment = Alignment.CenterVertically) {
                AppLogo(64.dp)
                Spacer(Modifier.width(14.dp))
                Column(Modifier.weight(1f)) {
                    Text("Tip & Split Calculator", color = Color.White, fontWeight = FontWeight.ExtraBold, fontSize = 18.sp)
                    Text("Version ${BuildConfig.VERSION_NAME}", color = Color.White.copy(alpha = 0.8f), fontSize = 13.sp)
                    Spacer(Modifier.height(6.dp))
                    Row(
                        Modifier.clip(RoundedCornerShape(50)).background(Color.White.copy(alpha = 0.2f)).padding(horizontal = 10.dp, vertical = 4.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Icon(Icons.Rounded.Verified, null, tint = Color.White, modifier = Modifier.padding(end = 4.dp).size(14.dp))
                        Text("No ads · No tracking", color = Color.White, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                    }
                }
            }
        }

        Group("Preferences") {
            SettingRow(Icons.Rounded.Public, Brand.Ocean, "Country & currency", "${vm.country.flag} ${vm.country.name} · ${vm.country.currencyCode}", onClick = onPickCountry)
            Divider()
            Column(Modifier.padding(horizontal = 14.dp, vertical = 12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    IconBadge(Icons.Rounded.Percent, Brand.Sunset, 38.dp)
                    Spacer(Modifier.width(12.dp))
                    Column(Modifier.weight(1f)) {
                        Text("Default tip", fontWeight = FontWeight.SemiBold, color = cs.onSurface)
                        Text("Used for new calculations", color = cs.onSurfaceVariant, fontSize = 12.sp)
                    }
                    Text(formatPercent(vm.defaultTip), color = cs.primary, fontWeight = FontWeight.Black, fontSize = 16.sp)
                }
                Slider(
                    value = vm.defaultTip.toFloat().coerceIn(0f, 40f),
                    onValueChange = { vm.updateDefaultTip(it.roundToInt().toDouble()) },
                    valueRange = 0f..40f,
                    colors = SliderDefaults.colors(thumbColor = Brand.Pink, activeTrackColor = Brand.Violet, inactiveTrackColor = cs.surfaceVariant),
                )
            }
            Divider()
            Column(Modifier.padding(horizontal = 14.dp, vertical = 12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    IconBadge(Icons.Rounded.Tune, Brand.GoldGlow, 38.dp)
                    Spacer(Modifier.width(12.dp))
                    Text("Default rounding", fontWeight = FontWeight.SemiBold, color = cs.onSurface)
                }
                Spacer(Modifier.height(10.dp))
                SegmentedControl(RoundMode.entries, vm.defaultRound, { it.label }, vm::updateDefaultRound)
            }
            Divider()
            Column(Modifier.padding(horizontal = 14.dp, vertical = 12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    IconBadge(Icons.Rounded.DarkMode, Brush.linearGradient(listOf(Color(0xFF3A2D8F), Color(0xFF7B2FF7))), 38.dp)
                    Spacer(Modifier.width(12.dp))
                    Text("Theme", fontWeight = FontWeight.SemiBold, color = cs.onSurface)
                }
                Spacer(Modifier.height(10.dp))
                SegmentedControl(ThemeMode.entries, vm.themeMode, { it.label }, vm::updateTheme)
            }
            Divider()
            Row(Modifier.padding(horizontal = 14.dp, vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                IconBadge(Icons.Rounded.Vibration, Brand.Mintish, 38.dp)
                Spacer(Modifier.width(12.dp))
                Text("Haptic feedback", fontWeight = FontWeight.SemiBold, color = cs.onSurface, modifier = Modifier.weight(1f))
                Switch(vm.haptics, vm::updateHaptics, colors = SwitchDefaults.colors(checkedTrackColor = cs.primary))
            }
        }

        Group("Support") {
            SettingRow(Icons.Rounded.Star, Brand.GoldGlow, "Rate us", "Enjoying the app? Leave a review") { AppIntents.rateApp(context) }
            Divider()
            SettingRow(Icons.Rounded.Share, Brand.Mintish, "Share app", "Tell your friends") { AppIntents.shareApp(context) }
            Divider()
            SettingRow(Icons.Rounded.Shield, Brand.Ocean, "Privacy policy", "Your data never leaves your device") { dialog = "privacy" }
            Divider()
            SettingRow(Icons.Rounded.Info, Brand.Hero, "About", "How calculations work") { dialog = "about" }
        }

        Row(
            Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(20.dp))
                .background(cs.error.copy(alpha = 0.12f))
                .clickable(onClick = onExit)
                .padding(16.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
        ) {
            Icon(Icons.AutoMirrored.Rounded.ExitToApp, null, tint = cs.error)
            Spacer(Modifier.width(8.dp))
            Text("Exit app", color = cs.error, fontWeight = FontWeight.Bold)
        }
        Spacer(Modifier.height(8.dp))
    }

    when (dialog) {
        "privacy" -> InfoDialog(
            "Privacy policy",
            "Tip & Split Calculator does not collect, store or share any personal data.\n\n" +
                "• No accounts, no analytics, no advertising.\n" +
                "• No internet permission is requested.\n" +
                "• Your settings and saved bills are stored only on your device and are removed when you uninstall the app.",
        ) { dialog = null }
        "about" -> InfoDialog(
            "About",
            "Tip = bill × tip %. When tax is entered and \"Tip on pre-tax amount\" is on, the tip is calculated on the bill before tax.\n\n" +
                "Rounding: \"Round total\" rounds the grand total up to the next whole unit; \"Round each\" rounds every person's share up. The extra goes to the tip.\n\n" +
                "Itemized split: shared items are divided equally, and each person's tip and tax are proportional to what they ordered.",
        ) { dialog = null }
    }
}

@Composable
private fun Group(title: String, content: @Composable () -> Unit) {
    val cs = MaterialTheme.colorScheme
    Column {
        Text(title.uppercase(), color = cs.onSurfaceVariant, fontSize = 12.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.2.sp, modifier = Modifier.padding(start = 6.dp, bottom = 8.dp))
        Column(
            Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(24.dp))
                .background(cs.surface)
                .border(1.dp, cs.outlineVariant, RoundedCornerShape(24.dp))
        ) { content() }
    }
}

@Composable
private fun Divider() {
    Box(Modifier.fillMaxWidth().padding(start = 64.dp).height(1.dp).background(MaterialTheme.colorScheme.outlineVariant))
}

@Composable
private fun SettingRow(icon: ImageVector, brush: Brush, title: String, subtitle: String, onClick: () -> Unit) {
    val cs = MaterialTheme.colorScheme
    Row(
        Modifier.fillMaxWidth().clickable(onClick = onClick).padding(horizontal = 14.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        IconBadge(icon, brush, 38.dp)
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f)) {
            Text(title, fontWeight = FontWeight.SemiBold, color = cs.onSurface)
            Text(subtitle, color = cs.onSurfaceVariant, fontSize = 12.sp)
        }
        Icon(Icons.AutoMirrored.Rounded.KeyboardArrowRight, null, tint = cs.onSurfaceVariant)
    }
}

@Composable
private fun InfoDialog(title: String, body: String, onDismiss: () -> Unit) {
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(title, fontWeight = FontWeight.Bold) },
        text = { Text(body, lineHeight = 20.sp) },
        confirmButton = { TextButton(onDismiss) { Text("Got it") } },
        containerColor = MaterialTheme.colorScheme.surface,
    )
}
