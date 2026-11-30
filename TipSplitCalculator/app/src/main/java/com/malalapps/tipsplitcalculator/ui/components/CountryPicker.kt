package com.malalapps.tipsplitcalculator.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.data.Countries
import com.malalapps.tipsplitcalculator.data.Country

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CountryPickerSheet(selected: Country, onSelect: (Country) -> Unit, onDismiss: () -> Unit) {
    val cs = MaterialTheme.colorScheme
    var query by remember { mutableStateOf("") }
    val filtered = remember(query) {
        Countries.all.filter {
            query.isBlank() || it.name.contains(query, true) || it.currencyCode.contains(query, true)
        }
    }
    ModalBottomSheet(
        onDismissRequest = onDismiss,
        sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true),
        containerColor = cs.surface,
    ) {
        Column(Modifier.padding(horizontal = 20.dp).navigationBarsPadding()) {
            Text("Country & currency", style = MaterialTheme.typography.titleLarge, color = cs.onSurface)
            Spacer(Modifier.height(4.dp))
            Text("Sets your currency and local tipping suggestions.", color = cs.onSurfaceVariant, fontSize = 14.sp)
            Spacer(Modifier.height(14.dp))
            SmallField(query, { query = it }, "Search country or currency", Modifier.fillMaxWidth())
            Spacer(Modifier.height(10.dp))
            LazyColumn(Modifier.heightIn(max = 520.dp)) {
                items(filtered, key = { it.code }) { c ->
                    val sel = c.code == selected.code
                    Row(
                        Modifier
                            .fillMaxWidth()
                            .padding(vertical = 3.dp)
                            .clip(RoundedCornerShape(16.dp))
                            .background(if (sel) cs.primaryContainer else cs.surface)
                            .clickable { onSelect(c) }
                            .padding(horizontal = 14.dp, vertical = 12.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Text(c.flag, fontSize = 26.sp)
                        Spacer(Modifier.width(14.dp))
                        Column(Modifier.weight(1f)) {
                            Text(c.name, fontWeight = FontWeight.SemiBold, color = cs.onSurface)
                            Text("${c.currencyCode} · ${c.symbol} · usual tip ${formatPercent(c.defaultTip)}", fontSize = 12.sp, color = cs.onSurfaceVariant)
                        }
                        if (sel) Icon(Icons.Rounded.CheckCircle, null, tint = cs.primary)
                    }
                }
            }
            Spacer(Modifier.height(16.dp))
        }
    }
}
