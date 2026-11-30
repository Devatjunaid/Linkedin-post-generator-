package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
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
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.DeleteOutline
import androidx.compose.material.icons.rounded.DeleteSweep
import androidx.compose.material.icons.rounded.Groups
import androidx.compose.material.icons.rounded.History
import androidx.compose.material.icons.rounded.Receipt
import androidx.compose.material.icons.rounded.Savings
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.data.Countries
import com.malalapps.tipsplitcalculator.data.HistoryEntry
import com.malalapps.tipsplitcalculator.ui.components.AppLogo
import com.malalapps.tipsplitcalculator.ui.components.IconBadge
import com.malalapps.tipsplitcalculator.ui.components.bouncyClick
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.theme.Brand
import java.text.DateFormat
import java.util.Date
import kotlin.math.roundToInt

@Composable
fun HistoryScreen(vm: AppViewModel, contentPadding: PaddingValues) {
    val cs = MaterialTheme.colorScheme
    var confirmClear by remember { mutableStateOf(false) }

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(
            start = 18.dp, end = 18.dp,
            top = contentPadding.calculateTopPadding() + 8.dp,
            bottom = contentPadding.calculateBottomPadding() + 8.dp,
        ),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        item {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("History", style = MaterialTheme.typography.headlineSmall, color = cs.onBackground)
                    Text("Your saved bills, stored only on this device.", color = cs.onSurfaceVariant, fontSize = 13.sp)
                }
                if (vm.history.isNotEmpty()) {
                    Box(
                        Modifier.size(42.dp).clip(RoundedCornerShape(14.dp)).background(cs.error.copy(alpha = 0.12f)).bouncyClick { confirmClear = true },
                        contentAlignment = Alignment.Center,
                    ) { Icon(Icons.Rounded.DeleteSweep, "Clear all", tint = cs.error) }
                }
            }
        }

        if (vm.history.isEmpty()) {
            item { EmptyHistory() }
        } else {
            item {
                val country = vm.country
                val sameCurrency = vm.history.filter { Countries.byCode(it.countryCode).currencyCode == country.currencyCode }
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    StatTile("Bills saved", "${vm.history.size}", Icons.Rounded.Receipt, Brand.Ocean, Modifier.weight(1f))
                    StatTile("Tips given", country.format(sameCurrency.sumOf { it.tip }), Icons.Rounded.Savings, Brand.GoldGlow, Modifier.weight(1f))
                }
            }
            items(vm.history, key = { it.id }) { e -> HistoryCard(e) { vm.deleteHistory(e.id) } }
        }
    }

    if (confirmClear) {
        AlertDialog(
            onDismissRequest = { confirmClear = false },
            title = { Text("Clear history?") },
            text = { Text("All saved bills will be removed from this device.") },
            confirmButton = { TextButton({ vm.clearHistory(); confirmClear = false }) { Text("Clear", color = cs.error) } },
            dismissButton = { TextButton({ confirmClear = false }) { Text("Cancel") } },
            containerColor = cs.surface,
        )
    }
}

@Composable
private fun StatTile(label: String, value: String, icon: androidx.compose.ui.graphics.vector.ImageVector, brush: Brush, modifier: Modifier) {
    val cs = MaterialTheme.colorScheme
    Column(
        modifier
            .clip(RoundedCornerShape(22.dp))
            .background(cs.surface)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(22.dp))
            .padding(16.dp)
    ) {
        IconBadge(icon, brush, 34.dp)
        Spacer(Modifier.height(10.dp))
        Text(value, fontWeight = FontWeight.Black, fontSize = 20.sp, color = cs.onSurface, maxLines = 1)
        Text(label, color = cs.onSurfaceVariant, fontSize = 12.sp)
    }
}

@Composable
private fun HistoryCard(e: HistoryEntry, onDelete: () -> Unit) {
    val cs = MaterialTheme.colorScheme
    val c = Countries.byCode(e.countryCode)
    val itemized = e.type == "Itemized"
    Row(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(22.dp))
            .background(cs.surface)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(22.dp))
            .padding(14.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        IconBadge(if (itemized) Icons.Rounded.Groups else Icons.Rounded.Receipt, if (itemized) Brand.Sunset else Brand.Hero, 46.dp)
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(c.format(e.total), fontWeight = FontWeight.Black, fontSize = 18.sp, color = cs.onSurface)
                Spacer(Modifier.width(8.dp))
                Text(
                    e.type,
                    fontSize = 10.sp,
                    fontWeight = FontWeight.Bold,
                    color = if (itemized) Brand.Pink else cs.primary,
                    modifier = Modifier.clip(RoundedCornerShape(6.dp)).background((if (itemized) Brand.Pink else cs.primary).copy(alpha = 0.12f)).padding(horizontal = 6.dp, vertical = 2.dp),
                )
            }
            Text(
                "${c.flag} Tip ${formatPercent((e.tipPercent * 10).roundToInt() / 10.0)} · ${e.people} ${if (e.people == 1) "person" else "people"} · ${c.format(e.perPerson)} each",
                color = cs.onSurfaceVariant, fontSize = 12.sp,
            )
            Text(DateFormat.getDateTimeInstance(DateFormat.MEDIUM, DateFormat.SHORT).format(Date(e.timestamp)), color = cs.onSurfaceVariant.copy(alpha = 0.7f), fontSize = 11.sp)
        }
        Box(
            Modifier.size(36.dp).clip(CircleShape).bouncyClick(onDelete),
            contentAlignment = Alignment.Center,
        ) { Icon(Icons.Rounded.DeleteOutline, "Delete", tint = cs.onSurfaceVariant) }
    }
}

@Composable
private fun EmptyHistory() {
    val cs = MaterialTheme.colorScheme
    Column(
        Modifier.fillMaxWidth().padding(top = 60.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Box(contentAlignment = Alignment.Center) {
            Box(Modifier.size(150.dp).clip(CircleShape).background(Brush.radialGradient(listOf(Brand.Violet.copy(alpha = 0.35f), Color.Transparent))))
            AppLogo(90.dp, Modifier.alpha(0.95f))
        }
        Spacer(Modifier.height(16.dp))
        Icon(Icons.Rounded.History, null, tint = cs.primary)
        Spacer(Modifier.height(6.dp))
        Text("No saved bills yet", style = MaterialTheme.typography.titleMedium, color = cs.onBackground)
        Spacer(Modifier.height(4.dp))
        Text(
            "Tap Save on the calculator or split screen and your bills will show up here.",
            color = cs.onSurfaceVariant, textAlign = TextAlign.Center, fontSize = 14.sp,
            modifier = Modifier.padding(horizontal = 32.dp),
        )
    }
}
