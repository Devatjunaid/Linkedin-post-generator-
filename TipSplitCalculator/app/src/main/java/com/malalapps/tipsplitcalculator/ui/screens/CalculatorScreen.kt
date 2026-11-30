package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.animation.togetherWith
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
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.BookmarkAdd
import androidx.compose.material.icons.rounded.Groups
import androidx.compose.material.icons.rounded.KeyboardArrowDown
import androidx.compose.material.icons.rounded.Lightbulb
import androidx.compose.material.icons.rounded.Percent
import androidx.compose.material.icons.rounded.Person
import androidx.compose.material.icons.rounded.PowerSettingsNew
import androidx.compose.material.icons.rounded.Receipt
import androidx.compose.material.icons.rounded.Refresh
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material.icons.rounded.Share
import androidx.compose.material.icons.rounded.Tune
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Slider
import androidx.compose.material3.SliderDefaults
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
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
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.data.RoundMode
import com.malalapps.tipsplitcalculator.ui.components.AnimatedMoney
import com.malalapps.tipsplitcalculator.ui.components.AppIntents
import com.malalapps.tipsplitcalculator.ui.components.AppLogo
import com.malalapps.tipsplitcalculator.ui.components.CircleGradientButton
import com.malalapps.tipsplitcalculator.ui.components.GradientButton
import com.malalapps.tipsplitcalculator.ui.components.MoneyField
import com.malalapps.tipsplitcalculator.ui.components.OutlineButton
import com.malalapps.tipsplitcalculator.ui.components.SectionCard
import com.malalapps.tipsplitcalculator.ui.components.SegmentedControl
import com.malalapps.tipsplitcalculator.ui.components.SelectChip
import com.malalapps.tipsplitcalculator.ui.components.SmallField
import com.malalapps.tipsplitcalculator.ui.components.bouncyClick
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.components.rememberHaptic
import com.malalapps.tipsplitcalculator.ui.theme.AmountStyle
import com.malalapps.tipsplitcalculator.ui.theme.Brand
import kotlin.math.roundToInt

@Composable
fun CalculatorScreen(
    vm: AppViewModel,
    contentPadding: PaddingValues,
    onPickCountry: () -> Unit,
    onExit: () -> Unit,
    onMessage: (String) -> Unit,
) {
    val cs = MaterialTheme.colorScheme
    val context = LocalContext.current
    val haptic = rememberHaptic(vm.haptics)
    val c = vm.country
    val r = vm.result

    Column(
        Modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(contentPadding)
            .padding(horizontal = 18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        // ---------- Header ----------
        Row(Modifier.fillMaxWidth().padding(top = 8.dp), verticalAlignment = Alignment.CenterVertically) {
            AppLogo(44.dp)
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Text("Tip & Split", style = MaterialTheme.typography.titleLarge, color = cs.onBackground)
                Text("Smart bill calculator", fontSize = 13.sp, color = cs.onSurfaceVariant)
            }
            Row(
                Modifier
                    .clip(RoundedCornerShape(14.dp))
                    .background(cs.surface)
                    .border(1.dp, cs.outlineVariant, RoundedCornerShape(14.dp))
                    .bouncyClick(onPickCountry)
                    .padding(horizontal = 10.dp, vertical = 8.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text(c.flag, fontSize = 18.sp)
                Spacer(Modifier.width(6.dp))
                Text(c.currencyCode, fontWeight = FontWeight.Bold, color = cs.onSurface, fontSize = 14.sp)
                Icon(Icons.Rounded.KeyboardArrowDown, null, tint = cs.onSurfaceVariant, modifier = Modifier.size(18.dp))
            }
            Spacer(Modifier.width(8.dp))
            Box(
                Modifier
                    .size(42.dp)
                    .clip(RoundedCornerShape(14.dp))
                    .background(cs.error.copy(alpha = 0.14f))
                    .bouncyClick(onExit),
                contentAlignment = Alignment.Center,
            ) {
                Icon(Icons.Rounded.PowerSettingsNew, "Exit", tint = cs.error, modifier = Modifier.size(22.dp))
            }
        }

        // ---------- Hero result card ----------
        HeroCard(
            perPerson = r.perPersonTotal,
            tip = r.tip,
            total = r.total,
            perPersonTip = r.perPersonTip,
            people = vm.people,
            format = c::format,
        )

        // ---------- Bill ----------
        var showTax by remember { mutableStateOf(vm.taxText.isNotEmpty()) }
        SectionCard(
            title = "Bill amount",
            icon = Icons.Rounded.Receipt,
            iconBrush = Brand.Ocean,
            trailing = {
                Text(
                    if (showTax) "Hide tax" else "+ Add tax",
                    color = cs.primary,
                    fontWeight = FontWeight.Bold,
                    fontSize = 14.sp,
                    modifier = Modifier.clip(RoundedCornerShape(8.dp)).bouncyClick { showTax = !showTax }.padding(6.dp),
                )
            },
        ) {
            MoneyField(vm.billText, vm::onBillChange, c.symbol, if (c.decimals == 0) "0" else "0.00")
            AnimatedVisibility(showTax, enter = expandVertically() + fadeIn(), exit = shrinkVertically() + fadeOut()) {
                Column {
                    Spacer(Modifier.height(12.dp))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("Tax / VAT", color = cs.onSurfaceVariant, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
                        SmallField(vm.taxText, vm::onTaxChange, "0", Modifier.width(120.dp), numeric = true, suffix = "%")
                    }
                    Spacer(Modifier.height(10.dp))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text("Tip on pre-tax amount", color = cs.onSurface, fontWeight = FontWeight.SemiBold)
                            Text("Recommended in the US & Canada", color = cs.onSurfaceVariant, fontSize = 12.sp)
                        }
                        Switch(
                            vm.tipOnPreTax, vm::onPreTaxChange,
                            colors = SwitchDefaults.colors(checkedTrackColor = cs.primary),
                        )
                    }
                }
            }
        }

        // ---------- Tip ----------
        SectionCard(
            title = "Tip",
            icon = Icons.Rounded.Percent,
            iconBrush = Brand.Sunset,
            trailing = {
                AnimatedContent(
                    targetState = formatPercent(vm.tipPercent),
                    transitionSpec = { (slideInVertically { -it } + fadeIn()) togetherWith (slideOutVertically { it } + fadeOut()) },
                    label = "tip",
                ) { t ->
                    Text(
                        t,
                        color = Color.White,
                        fontWeight = FontWeight.Black,
                        fontSize = 16.sp,
                        modifier = Modifier.clip(RoundedCornerShape(10.dp)).background(Brand.Sunset).padding(horizontal = 12.dp, vertical = 4.dp),
                    )
                }
            },
        ) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.fillMaxWidth()) {
                c.tipPresets.forEach { p ->
                    SelectChip(formatPercent(p), vm.tipPercent == p, Modifier.weight(1f)) { haptic(); vm.onTipChange(p) }
                }
            }
            Spacer(Modifier.height(12.dp))
            Slider(
                value = vm.tipPercent.toFloat().coerceIn(0f, 40f),
                onValueChange = { vm.onTipChange(it.roundToInt().toDouble()) },
                valueRange = 0f..40f,
                colors = SliderDefaults.colors(
                    thumbColor = Brand.Pink,
                    activeTrackColor = Brand.Violet,
                    inactiveTrackColor = cs.surfaceVariant,
                ),
            )
            Row(
                Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(14.dp))
                    .background(Brand.Gold.copy(alpha = 0.12f))
                    .padding(12.dp),
                verticalAlignment = Alignment.Top,
            ) {
                Icon(Icons.Rounded.Lightbulb, null, tint = Brand.Gold, modifier = Modifier.size(18.dp))
                Spacer(Modifier.width(8.dp))
                Text(c.etiquette, color = cs.onSurface, fontSize = 13.sp, lineHeight = 18.sp)
            }
        }

        // ---------- Split ----------
        SectionCard(title = "Split between", icon = Icons.Rounded.Groups, iconBrush = Brand.Mintish) {
            Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
                CircleGradientButton(Icons.Rounded.Remove, vm.people > 1) { haptic(); vm.decPeople() }
                Column(Modifier.weight(1f), horizontalAlignment = Alignment.CenterHorizontally) {
                    AnimatedContent(
                        targetState = vm.people,
                        transitionSpec = {
                            if (targetState > initialState) (slideInVertically { -it } + fadeIn()) togetherWith (slideOutVertically { it } + fadeOut())
                            else (slideInVertically { it } + fadeIn()) togetherWith (slideOutVertically { -it } + fadeOut())
                        },
                        label = "people",
                    ) { n -> Text("$n", fontSize = 40.sp, fontWeight = FontWeight.Black, color = cs.onSurface) }
                    Text(if (vm.people == 1) "person" else "people", color = cs.onSurfaceVariant, fontSize = 13.sp)
                }
                CircleGradientButton(Icons.Rounded.Add, vm.people < 99) { haptic(); vm.incPeople() }
            }
            Spacer(Modifier.height(12.dp))
            PeopleRow(vm.people)
        }

        // ---------- Rounding ----------
        SectionCard(title = "Rounding", icon = Icons.Rounded.Tune, iconBrush = Brand.GoldGlow) {
            SegmentedControl(RoundMode.entries, vm.roundMode, { it.label }) { haptic(); vm.onRoundChange(it) }
            Spacer(Modifier.height(8.dp))
            Text(
                when (vm.roundMode) {
                    RoundMode.NONE -> "Exact amounts, no rounding."
                    RoundMode.TOTAL -> "Total rounded up to the next whole ${c.currencyCode}; the tip absorbs the difference."
                    RoundMode.PER_PERSON -> "Each share rounded up to a whole ${c.currencyCode} — easy for cash."
                },
                color = cs.onSurfaceVariant,
                fontSize = 12.sp,
            )
        }

        // ---------- Breakdown ----------
        Breakdown(vm)

        // ---------- Actions ----------
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            OutlineButton("Reset", Icons.Rounded.Refresh, Modifier.weight(1f)) { haptic(); vm.resetCalculator() }
            GradientButton("Save", Icons.Rounded.BookmarkAdd, Modifier.weight(1.3f)) {
                haptic()
                onMessage(if (vm.saveQuick()) "Saved to history" else "Enter a bill amount first")
            }
            Box(
                Modifier
                    .size(56.dp)
                    .clip(RoundedCornerShape(18.dp))
                    .background(Brand.Mintish)
                    .bouncyClick {
                        if (r.subtotal <= 0) onMessage("Enter a bill amount first")
                        else AppIntents.shareText(context, buildShareText(vm), "Share split")
                    },
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.Rounded.Share, "Share", tint = Color.White) }
        }
        Spacer(Modifier.height(8.dp))
    }
}

@Composable
private fun HeroCard(
    perPerson: Double,
    tip: Double,
    total: Double,
    perPersonTip: Double,
    people: Int,
    format: (Double) -> String,
) {
    Box(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(30.dp))
            .background(Brand.Hero)
    ) {
        Canvas(Modifier.matchParentSize()) {
            drawCircle(Color.White.copy(alpha = 0.12f), radius = size.height * 0.75f, center = Offset(size.width * 1.02f, -size.height * 0.1f))
            drawCircle(Color.White.copy(alpha = 0.07f), radius = size.height * 0.5f, center = Offset(size.width * 0.05f, size.height * 1.1f))
            drawCircle(Brand.Gold.copy(alpha = 0.9f), radius = 6f, center = Offset(size.width * 0.86f, size.height * 0.2f))
            drawCircle(Color.White.copy(alpha = 0.7f), radius = 4f, center = Offset(size.width * 0.75f, size.height * 0.1f))
        }
        Column(Modifier.padding(22.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    if (people == 1) "TOTAL TO PAY" else "EACH PERSON PAYS",
                    color = Color.White.copy(alpha = 0.85f),
                    fontWeight = FontWeight.Bold,
                    fontSize = 12.sp,
                    letterSpacing = 1.5.sp,
                    modifier = Modifier.weight(1f),
                )
                Row(
                    Modifier.clip(RoundedCornerShape(50)).background(Color.White.copy(alpha = 0.18f)).padding(horizontal = 10.dp, vertical = 4.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(Icons.Rounded.Person, null, tint = Color.White, modifier = Modifier.size(14.dp))
                    Spacer(Modifier.width(4.dp))
                    Text("× $people", color = Color.White, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                }
            }
            Spacer(Modifier.height(6.dp))
            AnimatedMoney(perPerson, format, AmountStyle, Color.White)
            Spacer(Modifier.height(16.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                HeroStat("Tip", tip, format, Modifier.weight(1f))
                HeroStat("Total", total, format, Modifier.weight(1f))
                HeroStat("Tip / person", perPersonTip, format, Modifier.weight(1f))
            }
        }
    }
}

@Composable
private fun HeroStat(label: String, value: Double, format: (Double) -> String, modifier: Modifier) {
    Column(
        modifier
            .clip(RoundedCornerShape(16.dp))
            .background(Color.White.copy(alpha = 0.16f))
            .padding(horizontal = 10.dp, vertical = 10.dp)
    ) {
        Text(label, color = Color.White.copy(alpha = 0.8f), fontSize = 11.sp, fontWeight = FontWeight.SemiBold, maxLines = 1)
        Spacer(Modifier.height(2.dp))
        AnimatedMoney(value, format, MaterialTheme.typography.titleSmall.copy(fontWeight = FontWeight.ExtraBold), Color.White)
    }
}

@Composable
private fun PeopleRow(n: Int) {
    val shown = n.coerceAtMost(8)
    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.Center) {
        for (i in 0 until shown) {
            val colors = Brand.avatars[i % Brand.avatars.size]
            Box(
                Modifier
                    .offset(x = (-8 * i).dp)
                    .size(34.dp)
                    .clip(CircleShape)
                    .background(MaterialTheme.colorScheme.surface)
                    .padding(2.dp)
                    .clip(CircleShape)
                    .background(Brush.linearGradient(colors)),
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.Rounded.Person, null, tint = Color.White, modifier = Modifier.size(18.dp)) }
        }
        if (n > shown) {
            Box(
                Modifier
                    .offset(x = (-8 * shown).dp)
                    .size(34.dp)
                    .clip(CircleShape)
                    .background(MaterialTheme.colorScheme.surfaceVariant),
                contentAlignment = Alignment.Center,
            ) { Text("+${n - shown}", fontWeight = FontWeight.Bold, fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurface) }
        }
    }
}

@Composable
private fun Breakdown(vm: AppViewModel) {
    val cs = MaterialTheme.colorScheme
    val r = vm.result
    val c = vm.country
    Column(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(26.dp))
            .background(cs.surface)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(26.dp))
            .padding(18.dp),
        verticalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        Text("Breakdown", style = MaterialTheme.typography.titleMedium, color = cs.onSurface)
        BreakdownRow("Subtotal", c.format(r.subtotal), cs.onSurfaceVariant)
        if (r.tax > 0) BreakdownRow("Tax", c.format(r.tax), cs.onSurfaceVariant)
        BreakdownRow("Tip (${formatPercent(roundOne(r.effectiveTipPercent))})", c.format(r.tip), Brand.Pink)
        Box(Modifier.fillMaxWidth().height(1.dp).background(cs.outlineVariant))
        BreakdownRow("Grand total", c.format(r.total), cs.onSurface, bold = true)
        if (vm.people > 1) BreakdownRow("Per person", c.format(r.perPersonTotal), cs.primary, bold = true)
    }
}

@Composable
private fun BreakdownRow(label: String, value: String, valueColor: Color, bold: Boolean = false) {
    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
        Text(label, color = MaterialTheme.colorScheme.onSurfaceVariant, fontWeight = if (bold) FontWeight.Bold else FontWeight.Normal, modifier = Modifier.weight(1f))
        Text(value, color = valueColor, fontWeight = if (bold) FontWeight.Black else FontWeight.SemiBold, fontSize = if (bold) 18.sp else 15.sp)
    }
}

private fun roundOne(v: Double) = (v * 10).roundToInt() / 10.0

private fun buildShareText(vm: AppViewModel): String {
    val r = vm.result
    val c = vm.country
    return buildString {
        appendLine("🧾 Bill split")
        appendLine("Subtotal: ${c.format(r.subtotal)}")
        if (r.tax > 0) appendLine("Tax: ${c.format(r.tax)}")
        appendLine("Tip (${formatPercent(roundOne(r.effectiveTipPercent))}): ${c.format(r.tip)}")
        appendLine("Total: ${c.format(r.total)}")
        if (vm.people > 1) appendLine("👥 ${vm.people} people → ${c.format(r.perPersonTotal)} each")
        append("— via Tip & Split Calculator")
    }
}
