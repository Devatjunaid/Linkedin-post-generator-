package com.malalapps.tipsplitcalculator.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.Backspace
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.IosShare
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type

sealed interface Key {
    data class Char(val c: String) : Key
    data object Back : Key
    data object Clear : Key
    data object Share : Key
    data object Save : Key
}

/** Printed-grid keypad: hairline cells, one accent key. */
@Composable
fun Keypad(keyHeight: Dp, decimalEnabled: Boolean, onKey: (Key) -> Unit) {
    val rows: List<List<Key>> = listOf(
        listOf(Key.Char("7"), Key.Char("8"), Key.Char("9"), Key.Back),
        listOf(Key.Char("4"), Key.Char("5"), Key.Char("6"), Key.Clear),
        listOf(Key.Char("1"), Key.Char("2"), Key.Char("3"), Key.Share),
        listOf(Key.Char("00"), Key.Char("0"), Key.Char("."), Key.Save),
    )
    Column(Modifier.fillMaxWidth().background(P.paper)) {
        Hairline()
        rows.forEachIndexed { ri, row ->
            if (ri > 0) Hairline()
            Row(Modifier.fillMaxWidth().height(keyHeight)) {
                row.forEachIndexed { ci, k ->
                    if (ci > 0) Box(Modifier.width(1.dp).height(keyHeight).background(P.rule))
                    val enabled = !(k is Key.Char && k.c == "." && !decimalEnabled)
                    KeyCell(k, enabled, Modifier.weight(1f).height(keyHeight)) { onKey(k) }
                }
            }
        }
    }
}

@Composable
private fun KeyCell(k: Key, enabled: Boolean, modifier: Modifier, onClick: () -> Unit) {
    val isSave = k is Key.Save
    Box(
        modifier.background(if (isSave) P.accent else Color.Transparent).clickable(enabled = enabled, onClick = onClick),
        contentAlignment = Alignment.Center,
    ) {
        when (k) {
            is Key.Char -> Text(k.c, style = Type.Key, color = if (enabled) P.ink else P.ink3.copy(alpha = 0.4f))
            Key.Back -> KeyIcon(Icons.AutoMirrored.Rounded.Backspace, "Delete", P.ink2)
            Key.Clear -> Text("C", style = Type.Key, color = P.ink2)
            Key.Share -> KeyIcon(Icons.Rounded.IosShare, "Share", P.ink2)
            Key.Save -> Column(horizontalAlignment = Alignment.CenterHorizontally) {
                Icon(Icons.Rounded.Check, "Save", tint = P.onAccent, modifier = Modifier.size(22.dp))
                Text("SAVE", style = Type.Label, color = P.onAccent)
            }
        }
    }
}

@Composable
private fun KeyIcon(icon: ImageVector, desc: String, tint: Color) {
    Icon(icon, desc, tint = tint, modifier = Modifier.size(24.dp))
}
