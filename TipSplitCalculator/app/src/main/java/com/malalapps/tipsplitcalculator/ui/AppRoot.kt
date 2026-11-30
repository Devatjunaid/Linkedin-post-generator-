package com.malalapps.tipsplitcalculator.ui

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.asPaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.isImeVisible
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Snackbar
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalFocusManager
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.ui.components.AppIntents
import com.malalapps.tipsplitcalculator.ui.components.CountryPickerSheet
import com.malalapps.tipsplitcalculator.ui.components.ExitDialog
import com.malalapps.tipsplitcalculator.ui.screens.CalculatorScreen
import com.malalapps.tipsplitcalculator.ui.screens.HistoryScreen
import com.malalapps.tipsplitcalculator.ui.screens.SettingsScreen
import com.malalapps.tipsplitcalculator.ui.screens.SplashScreen
import com.malalapps.tipsplitcalculator.ui.screens.SplitScreen
import com.malalapps.tipsplitcalculator.ui.theme.P
import com.malalapps.tipsplitcalculator.ui.theme.Type
import com.malalapps.tipsplitcalculator.ui.components.Hairline
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.animation.slideInHorizontally
import kotlinx.coroutines.launch

private data class Tab(val label: String)

private val tabs = listOf(Tab("Calc"), Tab("Split"), Tab("Log"), Tab("Settings"))

@Composable
fun AppRoot(vm: AppViewModel, onExitApp: () -> Unit) {
    var showSplash by rememberSaveable { mutableStateOf(true) }
    AnimatedContent(
        targetState = showSplash,
        transitionSpec = { fadeIn(tween(350)) togetherWith fadeOut(tween(250)) },
        label = "root",
    ) { splash ->
        if (splash) SplashScreen { showSplash = false } else MainShell(vm, onExitApp)
    }
}

@OptIn(ExperimentalLayoutApi::class, ExperimentalFoundationApi::class)
@Composable
private fun MainShell(vm: AppViewModel, onExitApp: () -> Unit) {
    val context = LocalContext.current
    val focus = LocalFocusManager.current
    var tab by rememberSaveable { mutableIntStateOf(0) }
    var showExit by remember { mutableStateOf(false) }
    var showCountry by remember { mutableStateOf(false) }
    val snackbar = remember { SnackbarHostState() }
    val scope = rememberCoroutineScope()
    val message: (String) -> Unit = { m -> focus.clearFocus(); scope.launch { snackbar.currentSnackbarData?.dismiss(); snackbar.showSnackbar(m) } }

    BackHandler {
        if (tab != 0) tab = 0 else showExit = true
    }

    val imeVisible = WindowInsets.isImeVisible
    val top = WindowInsets.statusBars.asPaddingValues().calculateTopPadding()
    val navBottom = WindowInsets.navigationBars.asPaddingValues().calculateBottomPadding()
    val padding = PaddingValues(top = top, bottom = if (imeVisible) 16.dp else navBottom + 57.dp)

    Box(
        Modifier
            .fillMaxSize()
            .background(P.bg)
            .imePadding()
    ) {
        AnimatedContent(
            targetState = tab,
            transitionSpec = {
                val dir = if (targetState > initialState) 1 else -1
                (fadeIn(tween(200)) + slideInHorizontally(tween(240)) { it / 16 * dir }) togetherWith fadeOut(tween(120))
            },
            label = "tabs",
        ) { t ->
            when (t) {
                0 -> CalculatorScreen(vm, padding, onPickCountry = { showCountry = true }, onExit = { showExit = true }, onMessage = message)
                1 -> SplitScreen(vm, padding, onMessage = message)
                2 -> HistoryScreen(vm, padding)
                else -> SettingsScreen(vm, padding, onPickCountry = { showCountry = true }, onExit = { showExit = true })
            }
        }

        AnimatedVisibility(
            visible = !imeVisible,
            enter = slideInVertically { it } + fadeIn(),
            exit = slideOutVertically { it } + fadeOut(),
            modifier = Modifier.align(Alignment.BottomCenter),
        ) {
            BottomBar(tab) { focus.clearFocus(); tab = it }
        }

        SnackbarHost(
            snackbar,
            Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 64.dp),
        ) { data ->
            Snackbar(
                containerColor = P.ink,
                contentColor = P.paper,
                shape = RoundedCornerShape(6.dp),
                modifier = Modifier.padding(horizontal = 16.dp),
            ) { Text(data.visuals.message.uppercase(), style = Type.Label, color = P.paper) }
        }
    }

    if (showExit) {
        ExitDialog(
            onDismiss = { showExit = false },
            onRate = { showExit = false; AppIntents.rateApp(context) },
            onExit = { showExit = false; onExitApp() },
        )
    }
    if (showCountry) {
        CountryPickerSheet(vm.country, onSelect = { vm.selectCountry(it); showCountry = false }, onDismiss = { showCountry = false })
    }
}

@Composable
private fun BottomBar(selected: Int, onSelect: (Int) -> Unit) {
    Column(Modifier.fillMaxWidth().background(P.bg)) {
        Hairline()
        Row(Modifier.fillMaxWidth().navigationBarsPadding().height(56.dp)) {
            tabs.forEachIndexed { i, t ->
                val sel = i == selected
                val color by animateColorAsState(if (sel) P.ink else P.ink3, label = "tab")
                Column(
                    Modifier.weight(1f).fillMaxHeight().clickable { onSelect(i) },
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center,
                ) {
                    Box(Modifier.size(width = 18.dp, height = 3.dp).background(if (sel) P.accent else Color.Transparent))
                    Spacer(Modifier.height(8.dp))
                    Text(t.label.uppercase(), style = Type.Label, color = color, maxLines = 1)
                }
            }
        }
    }
}
