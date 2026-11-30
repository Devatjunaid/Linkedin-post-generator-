package com.malalapps.tipsplitcalculator.ui.screens

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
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
import androidx.compose.material.icons.rounded.KeyboardArrowDown
import androidx.compose.material.icons.rounded.PowerSettingsNew
import androidx.compose.material.icons.rounded.Remove
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.Field
import com.malalapps.tipsplitcalculator.data.RoundMode
import com.malalapps.tipsplitcalculator.ui.components.AnimatedMoney
import com.malalapps.tipsplitcalculator.ui.components.AppIntents
import com.malalapps.tipsplitcalculator.ui.components.DashedRule
import com.malalapps.tipsplitcalculator.ui.components.IconBox
import com.malalapps.tipsplitcalculator.ui.components.Key
import com.malalapps.tipsplitcalculator.ui.components.Keypad
import com.malalapps.tipsplitcalculator.ui.components.Label
import com.malalapps.tipsplitcalculator.ui.components.LineItem
import com.malalapps.tipsplitcalculator.ui.components.OptionBox
import com.malalapps.tipsplitcalculator.ui.components.Receipt
import com.malalapps.tipsplitcalculator.ui.components.formatPercent
import com.malalapps.tipsplitcalculator.ui.components.rememberHaptic
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type
import kotlin.math.roundToInt

@Composable
fun CalculatorScreen(
    vm: AppViewModel,
    contentPadding: PaddingValues,
    onPickCountry: () -> Unit,
    onExit: () -> Unit,
    onMessage: (String) -> Unit,
) {
    val context = LocalContext.current
    val haptic = rememberHaptic(vm.haptics)
    val c = vm.country
    val r = vm.result

    BoxWithConstraints(Modifier.fillMaxSize().padding(contentPadding)) {
        val compact = maxHeight < 660.dp
        val keyH = when { compact -> 50.dp; maxHeight > 760.dp -> 66.dp; else -> 58.dp }
        Column(Modifier.fillMaxSize()) {
            Column(
                Modifier.weight(1f).fillMaxWidth().verticalScroll(rememberScrollState()).padding(horizontal = 16.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp),
            ) {
                // ---------- Header ----------
                Row(Modifier.fillMaxWidth().padding(top = 10.dp), verticalAlignment = Alignment.CenterVertically) {
                    Wordmark(Modifier.weight(1f))
                    Row(
                        Modifier.height(40.dp).clip(RoundedCornerShape(6.dp)).border(1.dp, P.ruleStrong, RoundedCornerShape(6.dp))
                            .clickable(onClick = onPickCountry).padding(start = 12.dp, end = 6.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Text(c.currencyCode, style = Type.Num, color = P.ink)
                        Icon(Icons.Rounded.KeyboardArrowDown, null, tint = P.ink2, modifier = Modifier.size(18.dp))
                    }
                    Spacer(Modifier.width(8.dp))
                    IconBox(Icons.Rounded.PowerSettingsNew, "Exit", size = 40.dp, onClick = onExit)
                }

                // ---------- Receipt ----------
                Receipt(padding = 16.dp) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Label(if (vm.people == 1) "Total to pay" else "Each person pays", Modifier.weight(1f))
                        Label("${vm.people} × ${if (vm.people == 1) "guest" else "guests"}", color = P.ink3)
                    }
                    Spacer(Modifier.height(2.dp))
                    AnimatedMoney(r.perPersonTotal, c::format, if (compact) Type.Display.copy(fontSize = 44.sp) else Type.Display, P.ink)
                    Spacer(Modifier.height(10.dp))
                    DashedRule()
                    Spacer(Modifier.height(4.dp))
                    EditLine(
                        label = "Bill",
                        input = vm.billText.ifEmpty { if (c.decimals == 0) "0" else "0.00" },
                        placeholder = vm.billText.isEmpty(),
                        prefix = c.symbol,
                        amount = null,
                        active = vm.active == Field.BILL,
                    ) { vm.activate(Field.BILL) }
                    EditLine(
                        label = "Tax",
                        input = vm.taxText.ifEmpty { "0" },
                        placeholder = vm.taxText.isEmpty(),
                        suffix = "%",
                        amount = c.format(r.tax),
                        active = vm.active == Field.TAX,
                    ) { vm.activate(Field.TAX) }
                    EditLine(
                        label = "Tip",
                        input = vm.tipText.ifEmpty { "0" },
                        placeholder = vm.tipText.isEmpty(),
                        suffix = "%",
                        amount = c.format(r.tip),
                        active = vm.active == Field.TIP,
                    ) { vm.activate(Field.TIP) }
                    Spacer(Modifier.height(4.dp))
                    DashedRule()
                    Spacer(Modifier.height(10.dp))
                    LineItem("Total", c.format(r.total), strong = true)
                    if (vm.roundMode != RoundMode.NONE && r.subtotal > 0) {
                        Spacer(Modifier.height(4.dp))
                        LineItem("Effective tip", formatPercent((r.effectiveTipPercent * 10).roundToInt() / 10.0))
                    }
                    if (!compact) {
                        Spacer(Modifier.height(12.dp))
                        Text("* ${c.etiquette}", style = Type.Caption, color = P.ink2)
                    }
                }

                // ---------- Tip presets ----------
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp), modifier = Modifier.fillMaxWidth()) {
                    c.tipPresets.forEach { p ->
                        OptionBox(formatPercent(p), vm.tipPercent == p && vm.tipText.isNotEmpty(), Modifier.weight(1f)) {
                            haptic(); vm.onTipChange(p)
                        }
                    }
                    OptionBox("Other", vm.active == Field.TIP, Modifier.weight(1f)) { haptic(); vm.activate(Field.TIP) }
                }

                // ---------- People + rounding ----------
                Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth().padding(bottom = 12.dp)) {
                    IconBox(Icons.Rounded.Remove, "Fewer people", enabled = vm.people > 1) { haptic(); vm.decPeople() }
                    Box(Modifier.width(64.dp), contentAlignment = Alignment.Center) {
                        AnimatedContent(
                            targetState = vm.people,
                            transitionSpec = {
                                if (targetState > initialState) (slideInVertically { -it } + fadeIn()) togetherWith (slideOutVertically { it } + fadeOut())
                                else (slideInVertically { it } + fadeIn()) togetherWith (slideOutVertically { -it } + fadeOut())
                            },
                            label = "people",
                        ) { n ->
                            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                                Text("$n", style = Type.Amount, color = P.ink)
                            }
                        }
                    }
                    IconBox(Icons.Rounded.Add, "More people", enabled = vm.people < 99) { haptic(); vm.incPeople() }
                    Spacer(Modifier.width(12.dp))
                    val next = RoundMode.entries[(vm.roundMode.ordinal + 1) % RoundMode.entries.size]
                    Column(
                        Modifier.weight(1f).height(44.dp).clip(RoundedCornerShape(6.dp)).border(1.dp, P.ruleStrong, RoundedCornerShape(6.dp))
                            .clickable { haptic(); vm.onRoundChange(next) }.padding(horizontal = 12.dp),
                        verticalArrangement = Arrangement.Center,
                    ) {
                        Label("Rounding", color = P.ink3)
                        Text(vm.roundMode.label, style = Type.Num, color = if (vm.roundMode == RoundMode.NONE) P.ink else P.accent, maxLines = 1)
                    }
                }
            }

            Keypad(keyH, decimalEnabled = !(vm.active == Field.BILL && c.decimals == 0)) { k ->
                haptic()
                when (k) {
                    is Key.Char -> vm.keypad(k.c)
                    Key.Back -> vm.keypad(null, backspace = true)
                    Key.Clear -> vm.keypad(null, clear = true)
                    Key.Save -> onMessage(if (vm.saveQuick()) "Saved to log" else "Enter a bill amount first")
                    Key.Share ->
                        if (r.subtotal <= 0) onMessage("Enter a bill amount first")
                        else AppIntents.shareText(context, buildShareText(vm), "Share split")
                }
            }
        }
    }
}


@Composable
fun Wordmark(modifier: Modifier = Modifier) {
    Text(
        buildAnnotatedString {
            append("TIP")
            withStyle(SpanStyle(color = P.accent)) { append("/") }
            append("SPLIT")
        },
        style = Type.Num.copy(fontWeight = androidx.compose.ui.text.font.FontWeight.Bold, fontSize = Type.Heading.fontSize, letterSpacing = Type.Label.letterSpacing),
        color = P.ink,
        modifier = modifier,
    )
}

/** A receipt line that the keypad can type into. */
@Composable
private fun EditLine(
    label: String,
    input: String,
    placeholder: Boolean,
    amount: String?,
    active: Boolean,
    prefix: String = "",
    suffix: String = "",
    onClick: () -> Unit,
) {
    val blink by rememberInfiniteTransition(label = "caret").animateFloat(
        1f, 0f, infiniteRepeatable(tween(530, easing = LinearEasing), RepeatMode.Reverse), label = "b",
    )
    Row(
        Modifier.fillMaxWidth().height(40.dp).clip(RoundedCornerShape(4.dp))
            .background(if (active) P.accent.copy(alpha = 0.08f) else Color.Transparent)
            .clickable(onClick = onClick),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.width(3.dp).fillMaxHeight().background(if (active) P.accent else Color.Transparent))
        Spacer(Modifier.width(8.dp))
        Text(label.uppercase(), style = Type.NumSmall, color = if (active) P.ink else P.ink2, modifier = Modifier.width(44.dp))
        val inputView: @Composable () -> Unit = {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(prefix + input + suffix, style = Type.Num, color = if (placeholder) P.ink3 else P.ink)
                if (active) Box(Modifier.padding(start = 2.dp).width(2.dp).height(18.dp).alpha(blink).background(P.accent))
            }
        }
        if (amount == null) {
            Spacer(Modifier.weight(1f)); inputView(); Spacer(Modifier.width(8.dp))
        } else {
            inputView()
            Spacer(Modifier.weight(1f))
            Text(amount, style = Type.NumSmall, color = P.ink2)
            Spacer(Modifier.width(8.dp))
        }
    }
}

private fun buildShareText(vm: AppViewModel): String {
    val r = vm.result
    val c = vm.country
    return buildString {
        appendLine("Bill split")
        appendLine("Subtotal: ${c.format(r.subtotal)}")
        if (r.tax > 0) appendLine("Tax: ${c.format(r.tax)}")
        appendLine("Tip (${formatPercent((r.effectiveTipPercent * 10).roundToInt() / 10.0)}): ${c.format(r.tip)}")
        appendLine("Total: ${c.format(r.total)}")
        if (vm.people > 1) appendLine("${vm.people} people → ${c.format(r.perPersonTotal)} each")
        append("— Tip/Split Calculator")
    }
}
