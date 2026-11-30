package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.animation.animateContentSize
import androidx.compose.foundation.Canvas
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
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.BookmarkAdd
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.Percent
import androidx.compose.material.icons.rounded.PersonAdd
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material.icons.rounded.RestaurantMenu
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.PersonShare
import com.malalapps.tipsplitcalculator.data.Country
import com.malalapps.tipsplitcalculator.ui.components.AnimatedMoney
import com.malalapps.tipsplitcalculator.ui.components.GradientButton
import com.malalapps.tipsplitcalculator.ui.components.OutlineButton
import com.malalapps.tipsplitcalculator.ui.components.SectionCard
import com.malalapps.tipsplitcalculator.ui.components.SelectChip
import com.malalapps.tipsplitcalculator.ui.components.SmallField
import com.malalapps.tipsplitcalculator.ui.components.bouncyClick
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.components.rememberHaptic
import com.malalapps.tipsplitcalculator.ui.theme.AmountStyle
import com.malalapps.tipsplitcalculator.ui.theme.Brand

@Composable
fun SplitScreen(vm: AppViewModel, contentPadding: PaddingValues, onMessage: (String) -> Unit) {
    val cs = MaterialTheme.colorScheme
    val c = vm.country
    val haptic = rememberHaptic(vm.haptics)
    val shares = vm.splitShares
    val total = shares.sumOf { it.total }
    val tip = shares.sumOf { it.tip }
    val tax = shares.sumOf { it.tax }

    Column(
        Modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(contentPadding)
            .padding(horizontal = 18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Column(Modifier.padding(top = 8.dp)) {
            Text("Itemized Split", style = MaterialTheme.typography.headlineSmall, color = cs.onBackground)
            Text("Everyone pays for what they ordered, plus a fair share of tip & tax.", color = cs.onSurfaceVariant, fontSize = 13.sp)
        }

        // Summary card
        Box(
            Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(30.dp))
                .background(Brand.Sunset)
        ) {
            Canvas(Modifier.matchParentSize()) {
                drawCircle(Color.White.copy(alpha = 0.12f), radius = size.height * 0.7f, center = Offset(size.width, 0f))
                drawCircle(Color.White.copy(alpha = 0.08f), radius = size.height * 0.45f, center = Offset(0f, size.height))
            }
            Column(Modifier.padding(22.dp)) {
                Text("GRAND TOTAL", color = Color.White.copy(alpha = 0.85f), fontWeight = FontWeight.Bold, fontSize = 12.sp, letterSpacing = 1.5.sp)
                AnimatedMoney(total, c::format, AmountStyle, Color.White)
                Spacer(Modifier.height(12.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Pill("Tip ${c.format(tip)}")
                    if (tax > 0) Pill("Tax ${c.format(tax)}")
                    Pill("${shares.size} people")
                }
            }
        }

        SectionCard("Shared items", Icons.Rounded.RestaurantMenu, Brand.Ocean) {
            Text("Starters, drinks or anything everyone shared — split equally.", color = cs.onSurfaceVariant, fontSize = 13.sp)
            Spacer(Modifier.height(10.dp))
            SmallField(vm.sharedText, vm::onSharedChange, "0", Modifier.fillMaxWidth(), numeric = true, prefix = c.symbol)
        }

        SectionCard(
            "Tip & tax",
            Icons.Rounded.Percent,
            Brand.Sunset,
            trailing = { Text(formatPercent(vm.splitTipPercent), color = cs.primary, fontWeight = FontWeight.Black, fontSize = 16.sp) },
        ) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.fillMaxWidth()) {
                c.tipPresets.forEach { p ->
                    SelectChip(formatPercent(p), vm.splitTipPercent == p, Modifier.weight(1f)) { haptic(); vm.onSplitTipChange(p) }
                }
            }
            Spacer(Modifier.height(12.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("Tax / VAT", color = cs.onSurfaceVariant, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
                SmallField(vm.splitTaxText, vm::onSplitTaxChange, "0", Modifier.width(120.dp), numeric = true, suffix = "%")
            }
        }

        Text("People", style = MaterialTheme.typography.titleMedium, color = cs.onBackground)
        shares.forEachIndexed { i, s -> PersonCard(i, s, c, vm) }

        // Add person (dashed)
        val outline = cs.primary
        Box(
            Modifier
                .fillMaxWidth()
                .height(58.dp)
                .clip(RoundedCornerShape(20.dp))
                .background(cs.primary.copy(alpha = 0.06f))
                .bouncyClick { haptic(); vm.addPerson() },
            contentAlignment = Alignment.Center,
        ) {
            Canvas(Modifier.matchParentSize()) {
                drawRoundRect(
                    outline.copy(alpha = 0.6f),
                    cornerRadius = androidx.compose.ui.geometry.CornerRadius(20.dp.toPx()),
                    style = Stroke(1.5.dp.toPx(), pathEffect = PathEffect.dashPathEffect(floatArrayOf(14f, 10f))),
                )
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Rounded.PersonAdd, null, tint = cs.primary)
                Spacer(Modifier.width(8.dp))
                Text("Add person", color = cs.primary, fontWeight = FontWeight.Bold)
            }
        }

        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            OutlineButton("Reset", Icons.Rounded.Refresh, Modifier.weight(1f)) { haptic(); vm.resetSplit() }
            GradientButton("Save split", Icons.Rounded.BookmarkAdd, Modifier.weight(1.4f), brush = Brand.Sunset) {
                haptic()
                onMessage(if (vm.saveSplit()) "Split saved to history" else "Add some amounts first")
            }
        }
        Spacer(Modifier.height(8.dp))
    }
}

@Composable
private fun Pill(text: String) {
    Text(
        text,
        color = Color.White,
        fontSize = 12.sp,
        fontWeight = FontWeight.Bold,
        modifier = Modifier.clip(RoundedCornerShape(50)).background(Color.White.copy(alpha = 0.2f)).padding(horizontal = 10.dp, vertical = 5.dp),
        maxLines = 1,
    )
}

@Composable
private fun PersonCard(index: Int, share: PersonShare, c: Country, vm: AppViewModel) {
    val cs = MaterialTheme.colorScheme
    val p = share.person
    val colors = Brand.avatars[index % Brand.avatars.size]
    Column(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(22.dp))
            .background(cs.surface)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(22.dp))
            .animateContentSize()
            .padding(14.dp)
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Box(
                Modifier.size(42.dp).clip(CircleShape).background(Brush.linearGradient(colors)),
                contentAlignment = Alignment.Center,
            ) {
                Text(p.name.trim().firstOrNull()?.uppercase() ?: "?", color = Color.White, fontWeight = FontWeight.Black, fontSize = 18.sp)
            }
            Spacer(Modifier.width(10.dp))
            SmallField(p.name, { vm.renamePerson(p.id, it) }, "Name", Modifier.weight(1f))
            Spacer(Modifier.width(8.dp))
            Box(
                Modifier.size(36.dp).clip(CircleShape).background(cs.error.copy(alpha = 0.12f)).bouncyClick { vm.removePerson(p.id) },
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.Rounded.Close, "Remove", tint = cs.error, modifier = Modifier.size(18.dp)) }
        }
        Spacer(Modifier.height(10.dp))
        Row(verticalAlignment = Alignment.CenterVertically) {
            SmallField(p.amountText, { vm.setPersonAmount(p.id, it) }, "Their items", Modifier.weight(1f), numeric = true, prefix = c.symbol)
            Spacer(Modifier.width(12.dp))
            Column(horizontalAlignment = Alignment.End) {
                Text("Pays", color = cs.onSurfaceVariant, fontSize = 11.sp)
                AnimatedMoney(share.total, c::format, MaterialTheme.typography.titleLarge.copy(fontWeight = FontWeight.Black), colors.first())
            }
        }
    }
}
