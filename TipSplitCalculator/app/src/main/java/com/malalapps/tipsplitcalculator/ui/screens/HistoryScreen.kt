package com.malalapps.tipsplitcalculator.ui.screens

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
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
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
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.data.Countries
import com.malalapps.tipsplitcalculator.data.HistoryEntry
import com.malalapps.tipsplitcalculator.ui.components.AppLogo
import com.malalapps.tipsplitcalculator.ui.components.DashedRule
import com.malalapps.tipsplitcalculator.ui.components.Label
import com.malalapps.tipsplitcalculator.ui.components.Receipt
import com.malalapps.tipsplitcalculator.ui.components.ScreenHeader
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import kotlin.math.roundToInt

@Composable
fun HistoryScreen(vm: AppViewModel, contentPadding: PaddingValues) {
    var confirmClear by remember { mutableStateOf(false) }

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(
            start = 16.dp, end = 16.dp,
            top = contentPadding.calculateTopPadding(),
            bottom = contentPadding.calculateBottomPadding() + 8.dp,
        ),
        verticalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        item {
            ScreenHeader("03 / Log", "Saved bills", "Stored only on this phone.") {
                if (vm.history.isNotEmpty()) {
                    Text(
                        "CLEAR",
                        style = Type.Button,
                        color = P.danger,
                        modifier = Modifier.padding(top = 18.dp).clip(RoundedCornerShape(4.dp)).clickable { confirmClear = true }.padding(8.dp),
                    )
                }
            }
            Spacer(Modifier.height(6.dp))
        }

        if (vm.history.isEmpty()) {
            item { EmptyLog() }
        } else {
            item {
                val country = vm.country
                val same = vm.history.filter { Countries.byCode(it.countryCode).currencyCode == country.currencyCode }
                Row(
                    Modifier.fillMaxWidth().clip(RoundedCornerShape(6.dp)).border(1.dp, P.ruleStrong, RoundedCornerShape(6.dp)),
                ) {
                    Stat("Bills", "${vm.history.size}", Modifier.weight(1f))
                    Box(Modifier.width(1.dp).height(72.dp).background(P.ruleStrong))
                    Stat("Tips (${country.currencyCode})", country.format(same.sumOf { it.tip }), Modifier.weight(1.4f))
                }
                Spacer(Modifier.height(6.dp))
            }
            items(vm.history, key = { it.id }) { e -> LogItem(e) { vm.deleteHistory(e.id) } }
        }
    }

    if (confirmClear) {
        AlertDialog(
            onDismissRequest = { confirmClear = false },
            title = { Text("Clear the log?", style = Type.Heading) },
            text = { Text("All saved bills will be removed from this phone.", style = Type.Body) },
            confirmButton = { TextButton({ vm.clearHistory(); confirmClear = false }) { Text("CLEAR", style = Type.Button, color = P.danger) } },
            dismissButton = { TextButton({ confirmClear = false }) { Text("CANCEL", style = Type.Button, color = P.ink) } },
            containerColor = P.paper,
            shape = RoundedCornerShape(8.dp),
        )
    }
}

@Composable
private fun Stat(label: String, value: String, modifier: Modifier) {
    Column(modifier.padding(14.dp)) {
        Label(label)
        Spacer(Modifier.height(4.dp))
        Text(value, style = Type.Amount.copy(fontSize = Type.Heading.fontSize * 1.3f), color = P.ink, maxLines = 1)
    }
}

@Composable
private fun LogItem(e: HistoryEntry, onDelete: () -> Unit) {
    val c = Countries.byCode(e.countryCode)
    val date = SimpleDateFormat("dd MMM yyyy · HH:mm", Locale.getDefault()).format(Date(e.timestamp))
    Receipt(padding = 14.dp) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Label(date, Modifier.weight(1f), P.ink3)
            Label(if (e.type == "Itemized") "By item" else "Quick", color = if (e.type == "Itemized") P.accent else P.ink2)
            Spacer(Modifier.width(6.dp))
            Box(Modifier.size(28.dp).clip(RoundedCornerShape(4.dp)).clickable(onClick = onDelete), contentAlignment = Alignment.Center) {
                Icon(Icons.Rounded.Close, "Delete", tint = P.ink3, modifier = Modifier.size(16.dp))
            }
        }
        Spacer(Modifier.height(4.dp))
        Row(verticalAlignment = Alignment.Bottom) {
            Text(c.format(e.total), style = Type.Amount, color = P.ink, modifier = Modifier.weight(1f))
            Text("${e.people} × ${c.format(e.perPerson)}", style = Type.NumSmall, color = P.ink2)
        }
        Spacer(Modifier.height(8.dp))
        DashedRule()
        Spacer(Modifier.height(8.dp))
        Text(
            "BILL ${c.format(e.bill)}   TIP ${formatPercent((e.tipPercent * 10).roundToInt() / 10.0)} ${c.format(e.tip)}",
            style = Type.NumSmall, color = P.ink2, maxLines = 1,
        )
    }
}

@Composable
private fun EmptyLog() {
    Column(Modifier.fillMaxWidth().padding(top = 72.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        AppLogo(72.dp, Modifier.alpha(0.9f))
        Spacer(Modifier.height(20.dp))
        Label("— No receipts yet —", color = P.ink2)
        Spacer(Modifier.height(8.dp))
        Text(
            "Press SAVE on the calculator or split screen and your bills will be kept here.",
            style = Type.Body, color = P.ink2, textAlign = TextAlign.Center,
            modifier = Modifier.padding(horizontal = 40.dp),
        )
    }
}
