package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.foundation.Canvas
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
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.PersonShare
import com.malalapps.tipsplitcalculator.data.Country
import com.malalapps.tipsplitcalculator.ui.components.AnimatedMoney
import com.malalapps.tipsplitcalculator.ui.components.DashedRule
import com.malalapps.tipsplitcalculator.ui.components.Label
import com.malalapps.tipsplitcalculator.ui.components.LineField
import com.malalapps.tipsplitcalculator.ui.components.LineItem
import com.malalapps.tipsplitcalculator.ui.components.OptionBox
import com.malalapps.tipsplitcalculator.ui.components.PrimaryButton
import com.malalapps.tipsplitcalculator.ui.components.Receipt
import com.malalapps.tipsplitcalculator.ui.components.ScreenHeader
import com.malalapps.tipsplitcalculator.ui.components.SecondaryButton
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.components.rememberHaptic
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type

@Composable
fun SplitScreen(vm: AppViewModel, contentPadding: PaddingValues, onMessage: (String) -> Unit) {
    val c = vm.country
    val haptic = rememberHaptic(vm.haptics)
    val shares = vm.splitShares
    val total = shares.sumOf { it.total }
    val tip = shares.sumOf { it.tip }
    val tax = shares.sumOf { it.tax }
    val items = shares.sumOf { it.items }

    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(contentPadding).padding(horizontal = 16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        ScreenHeader("02 / Split", "Split by item", "Everyone pays for what they ordered. Tip and tax follow each order.")

        Receipt {
            Row(Modifier.fillMaxWidth()) {
                Label("#", Modifier.width(28.dp), P.ink3)
                Label("Name", Modifier.weight(1f), P.ink3)
                Label("Ordered", Modifier.width(96.dp), P.ink3)
            }
            Spacer(Modifier.height(4.dp))
            shares.forEachIndexed { i, s -> PersonLine(i, s, c, vm) }
            Spacer(Modifier.height(10.dp))
            AddPersonRow { haptic(); vm.addPerson() }
            Spacer(Modifier.height(14.dp))
            DashedRule()
            Spacer(Modifier.height(8.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("SHARED", style = Type.NumSmall, color = P.ink2, modifier = Modifier.weight(1f))
                LineField(vm.sharedText, vm::onSharedChange, "0", Modifier.width(120.dp), numeric = true, prefix = c.symbol, align = TextAlign.End)
            }
            Text("Split equally — starters, drinks, bottles.", style = Type.Caption, color = P.ink3)
            Spacer(Modifier.height(8.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("TAX", style = Type.NumSmall, color = P.ink2, modifier = Modifier.weight(1f))
                LineField(vm.splitTaxText, vm::onSplitTaxChange, "0", Modifier.width(120.dp), numeric = true, suffix = "%", align = TextAlign.End)
            }
            Spacer(Modifier.height(12.dp))
            Text("TIP", style = Type.NumSmall, color = P.ink2)
            Spacer(Modifier.height(6.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp), modifier = Modifier.fillMaxWidth()) {
                c.tipPresets.forEach { p ->
                    OptionBox(formatPercent(p), vm.splitTipPercent == p, Modifier.weight(1f), height = 40.dp) { haptic(); vm.onSplitTipChange(p) }
                }
            }
            Spacer(Modifier.height(14.dp))
            DashedRule()
            Spacer(Modifier.height(10.dp))
            LineItem("Items", c.format(items))
            if (tax > 0) LineItem("Tax", c.format(tax))
            LineItem("Tip ${formatPercent(vm.splitTipPercent)}", c.format(tip))
            Spacer(Modifier.height(8.dp))
            Row(verticalAlignment = Alignment.Bottom) {
                Text("TOTAL", style = Type.Num, color = P.ink, modifier = Modifier.weight(1f))
                AnimatedMoney(total, c::format, Type.Amount, P.ink)
            }
        }

        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            SecondaryButton("Reset", Modifier.weight(1f)) { haptic(); vm.resetSplit() }
            PrimaryButton("Save split", Modifier.weight(1.5f)) {
                haptic(); onMessage(if (vm.saveSplit()) "Split saved to log" else "Add some amounts first")
            }
        }
        Spacer(Modifier.height(4.dp))
    }
}

@Composable
private fun PersonLine(index: Int, share: PersonShare, c: Country, vm: AppViewModel) {
    val p = share.person
    Column(Modifier.fillMaxWidth().padding(vertical = 4.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text("%02d".format(index + 1), style = Type.NumSmall, color = P.ink3, modifier = Modifier.width(28.dp))
            LineField(p.name, { vm.renamePerson(p.id, it) }, "Name", Modifier.weight(1f), style = Type.Body)
            Spacer(Modifier.width(10.dp))
            LineField(p.amountText, { vm.setPersonAmount(p.id, it) }, "0", Modifier.width(86.dp), numeric = true, prefix = c.symbol, align = TextAlign.End)
        }
        Row(Modifier.padding(start = 28.dp, top = 4.dp), verticalAlignment = Alignment.CenterVertically) {
            Text("pays ", style = Type.Caption, color = P.ink3)
            AnimatedMoney(share.total, c::format, Type.Num, if (share.total > 0) P.accent else P.ink3)
            Spacer(Modifier.weight(1f))
            if (vm.splitPeople.size > 1) {
                Row(
                    Modifier.clip(RoundedCornerShape(4.dp)).clickable { vm.removePerson(p.id) }.padding(4.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(Icons.Rounded.Close, "Remove", tint = P.ink3, modifier = Modifier.size(14.dp))
                    Text("REMOVE", style = Type.Label, color = P.ink3)
                }
            }
        }
    }
}

@Composable
private fun AddPersonRow(onClick: () -> Unit) {
    val p = P
    Box(
        Modifier.fillMaxWidth().height(44.dp).clip(RoundedCornerShape(6.dp)).clickable(onClick = onClick),
        contentAlignment = Alignment.Center,
    ) {
        Canvas(Modifier.matchParentSize()) {
            drawRoundRect(p.ruleStrong, cornerRadius = CornerRadius(6.dp.toPx()),
                style = Stroke(1.dp.toPx(), pathEffect = PathEffect.dashPathEffect(floatArrayOf(6.dp.toPx(), 4.dp.toPx()))))
        }
        Row(verticalAlignment = Alignment.CenterVertically) {
            Icon(Icons.Rounded.Add, null, tint = p.ink, modifier = Modifier.size(16.dp))
            Spacer(Modifier.width(6.dp))
            Text("ADD PERSON", style = Type.Button, color = p.ink)
        }
    }
}
