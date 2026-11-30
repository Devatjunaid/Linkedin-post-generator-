package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.KeyboardArrowRight
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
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
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.BuildConfig
import com.malalapps.tipsplitcalculator.data.RoundMode
import com.malalapps.tipsplitcalculator.data.ThemeMode
import com.malalapps.tipsplitcalculator.ui.components.AppIntents
import com.malalapps.tipsplitcalculator.ui.components.AppLogo
import com.malalapps.tipsplitcalculator.ui.components.Hairline
import com.malalapps.tipsplitcalculator.ui.components.Label
import com.malalapps.tipsplitcalculator.ui.components.ListRow
import com.malalapps.tipsplitcalculator.ui.components.ScreenHeader
import com.malalapps.tipsplitcalculator.ui.components.Segmented
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type
import kotlin.math.roundToInt

@Composable
fun SettingsScreen(vm: AppViewModel, contentPadding: PaddingValues, onPickCountry: () -> Unit, onExit: () -> Unit) {
    val context = LocalContext.current
    var dialog by remember { mutableStateOf<String?>(null) }

    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(contentPadding).padding(horizontal = 16.dp),
        verticalArrangement = Arrangement.spacedBy(20.dp),
    ) {
        ScreenHeader("04 / Settings", "Settings")

        Group("Calculation") {
            ListRow("Country & currency", "${vm.country.name} · ${vm.country.currencyCode}", onClick = onPickCountry) { Chevron() }
            Hairline()
            Column(Modifier.padding(horizontal = 16.dp, vertical = 14.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("Default tip", style = Type.Body, color = P.ink, modifier = Modifier.weight(1f))
                    Text(formatPercent(vm.defaultTip), style = Type.Num, color = P.ink)
                }
                Slider(
                    value = vm.defaultTip.toFloat().coerceIn(0f, 40f),
                    onValueChange = { vm.updateDefaultTip(it.roundToInt().toDouble()) },
                    valueRange = 0f..40f,
                    colors = SliderDefaults.colors(thumbColor = P.ink, activeTrackColor = P.ink, inactiveTrackColor = P.rule, activeTickColor = P.ink, inactiveTickColor = P.rule),
                )
            }
            Hairline()
            Column(Modifier.padding(horizontal = 16.dp, vertical = 14.dp)) {
                Text("Default rounding", style = Type.Body, color = P.ink)
                Spacer(Modifier.height(10.dp))
                Segmented(RoundMode.entries, vm.defaultRound, { it.label }, onSelect = vm::updateDefaultRound)
            }
            Hairline()
            ListRow("Tip on pre-tax amount", subtitle = "Usual in the US and Canada") {
                Switch(vm.tipOnPreTax, vm::onPreTaxChange, colors = switchColors())
            }
        }

        Group("App") {
            Column(Modifier.padding(horizontal = 16.dp, vertical = 14.dp)) {
                Text("Appearance", style = Type.Body, color = P.ink)
                Spacer(Modifier.height(10.dp))
                Segmented(ThemeMode.entries, vm.themeMode, { if (it == ThemeMode.LIGHT) "Paper" else if (it == ThemeMode.DARK) "Ink" else "System" }, onSelect = vm::updateTheme)
            }
            Hairline()
            ListRow("Vibrate on tap") { Switch(vm.haptics, vm::updateHaptics, colors = switchColors()) }
        }

        Group("Support") {
            ListRow("Rate us", "Play Store", onClick = { AppIntents.rateApp(context) }) { Chevron() }
            Hairline()
            ListRow("Share app", onClick = { AppIntents.shareApp(context) }) { Chevron() }
            Hairline()
            ListRow("Privacy", onClick = { dialog = "privacy" }) { Chevron() }
            Hairline()
            ListRow("How it calculates", onClick = { dialog = "about" }) { Chevron() }
        }

        Text(
            "EXIT APP",
            style = Type.Button,
            color = P.danger,
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth().clip(RoundedCornerShape(6.dp)).border(1.dp, P.danger.copy(alpha = 0.5f), RoundedCornerShape(6.dp))
                .clickable(onClick = onExit).padding(16.dp),
        )

        Column(Modifier.fillMaxWidth().padding(vertical = 8.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            AppLogo(44.dp)
            Spacer(Modifier.height(10.dp))
            Wordmark()
            Spacer(Modifier.height(2.dp))
            Label("Version ${BuildConfig.VERSION_NAME}", color = P.ink3)
            Spacer(Modifier.height(6.dp))
            Label("No ads · No tracking · No internet", color = P.ink3)
        }
    }

    when (dialog) {
        "privacy" -> InfoDialog(
            "Privacy",
            "This app collects nothing.\n\n" +
                "It has no accounts, analytics or ads, and doesn't request internet access. " +
                "Your settings and saved bills stay on this phone and are deleted when you uninstall the app.",
        ) { dialog = null }
        "about" -> InfoDialog(
            "How it calculates",
            "Tip = bill × tip %. With tax entered and \"Tip on pre-tax amount\" on, the tip is worked out before tax.\n\n" +
                "Round total: the grand total goes up to the next whole unit. Round each: every share goes up to a whole unit. The extra is added to the tip.\n\n" +
                "Split by item: shared items are divided equally; each person's tip and tax are proportional to what they ordered.",
        ) { dialog = null }
    }
}

@Composable
private fun switchColors() = SwitchDefaults.colors(
    checkedThumbColor = P.paper, checkedTrackColor = P.ink, checkedBorderColor = P.ink,
    uncheckedThumbColor = P.ink2, uncheckedTrackColor = P.paper, uncheckedBorderColor = P.ruleStrong,
)

@Composable
private fun Chevron() {
    Spacer(Modifier.width(6.dp))
    Icon(Icons.AutoMirrored.Rounded.KeyboardArrowRight, null, tint = P.ink3)
}

@Composable
private fun Group(title: String, content: @Composable () -> Unit) {
    Column {
        Label(title, Modifier.padding(start = 2.dp, bottom = 8.dp))
        Column(
            Modifier.fillMaxWidth().clip(RoundedCornerShape(6.dp))
                .border(1.dp, P.ruleStrong, RoundedCornerShape(6.dp))
                .background(P.paper),
        ) { content() }
    }
}

@Composable
private fun InfoDialog(title: String, body: String, onDismiss: () -> Unit) {
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(title, style = Type.Heading) },
        text = { Text(body, style = Type.Body) },
        confirmButton = { TextButton(onDismiss) { Text("OK", style = Type.Button, color = P.ink) } },
        containerColor = P.paper,
        shape = RoundedCornerShape(8.dp),
    )
}
