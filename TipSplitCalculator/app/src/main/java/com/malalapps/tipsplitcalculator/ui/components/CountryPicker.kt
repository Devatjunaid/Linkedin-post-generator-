package com.malalapps.tipsplitcalculator.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.ExperimentalMaterial3Api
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
import androidx.compose.ui.unit.dp
import com.malalapps.tipsplitcalculator.data.Countries
import com.malalapps.tipsplitcalculator.data.Country
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CountryPickerSheet(selected: Country, onSelect: (Country) -> Unit, onDismiss: () -> Unit) {
    var query by remember { mutableStateOf("") }
    val filtered = remember(query) {
        Countries.all.filter { query.isBlank() || it.name.contains(query, true) || it.currencyCode.contains(query, true) }
    }
    ModalBottomSheet(
        onDismissRequest = onDismiss,
        sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true),
        containerColor = P.paper,
        shape = RoundedCornerShape(topStart = 12.dp, topEnd = 12.dp),
        dragHandle = { Box(Modifier.padding(vertical = 12.dp).width(36.dp).height(4.dp).background(P.ruleStrong)) },
    ) {
        Column(Modifier.padding(horizontal = 20.dp).navigationBarsPadding()) {
            Label("Country & currency")
            Spacer(Modifier.height(6.dp))
            Text("Sets the currency format and the usual tips.", style = Type.Body, color = P.ink2)
            Spacer(Modifier.height(10.dp))
            LineField(query, { query = it }, "Search", Modifier.fillMaxWidth(), style = Type.Body)
            Spacer(Modifier.height(8.dp))
            LazyColumn(Modifier.heightIn(max = 520.dp)) {
                items(filtered, key = { it.code }) { c ->
                    val sel = c.code == selected.code
                    Row(
                        Modifier.fillMaxWidth().clickable { onSelect(c) }.padding(vertical = 12.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Box(Modifier.size(8.dp).background(if (sel) P.accent else P.paper))
                        Spacer(Modifier.width(10.dp))
                        Text(c.currencyCode, style = Type.Num, color = P.ink, modifier = Modifier.width(52.dp))
                        Column(Modifier.weight(1f)) {
                            Text(c.name, style = Type.Body, color = P.ink)
                        }
                        Text("tip ${formatPercent(c.defaultTip)}", style = Type.NumSmall, color = P.ink3)
                    }
                    Hairline()
                }
            }
            Spacer(Modifier.height(16.dp))
        }
    }
}
