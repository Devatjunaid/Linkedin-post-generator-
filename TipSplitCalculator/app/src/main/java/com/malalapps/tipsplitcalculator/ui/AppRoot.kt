package com.malalapps.tipsplitcalculator.ui

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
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
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Calculate
import androidx.compose.material.icons.rounded.Groups
import androidx.compose.material.icons.rounded.History
import androidx.compose.material.icons.rounded.Settings
import androidx.compose.material3.Icon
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
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalFocusManager
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.AppViewModel
import com.malalapps.tipsplitcalculator.ui.components.AppIntents
import com.malalapps.tipsplitcalculator.ui.components.CountryPickerSheet
import com.malalapps.tipsplitcalculator.ui.components.ExitDialog
import com.malalapps.tipsplitcalculator.ui.components.bouncyClick
import com.malalapps.tipsplitcalculator.ui.screens.CalculatorScreen
import com.malalapps.tipsplitcalculator.ui.screens.HistoryScreen
import com.malalapps.tipsplitcalculator.ui.screens.SettingsScreen
import com.malalapps.tipsplitcalculator.ui.screens.SplashScreen
import com.malalapps.tipsplitcalculator.ui.screens.SplitScreen
import com.malalapps.tipsplitcalculator.ui.theme.Brand
import kotlinx.coroutines.launch

private data class Tab(val label: String, val icon: ImageVector)

private val tabs = listOf(
    Tab("Tip", Icons.Rounded.Calculate),
    Tab("Split", Icons.Rounded.Groups),
    Tab("History", Icons.Rounded.History),
    Tab("Settings", Icons.Rounded.Settings),
)

@Composable
fun AppRoot(vm: AppViewModel, onExitApp: () -> Unit) {
    var showSplash by rememberSaveable { mutableStateOf(true) }
    AnimatedContent(
        targetState = showSplash,
        transitionSpec = { fadeIn(tween(500)) + scaleIn(initialScale = 0.96f) togetherWith fadeOut(tween(400)) },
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
    val padding = PaddingValues(top = top + 4.dp, bottom = if (imeVisible) 16.dp else navBottom + 104.dp)

    Box(
        Modifier
            .fillMaxSize()
            .background(MaterialTheme.colorScheme.background)
            .imePadding()
    ) {
        AnimatedContent(
            targetState = tab,
            transitionSpec = {
                val dir = if (targetState > initialState) 1 else -1
                (fadeIn(tween(250)) + slideInVertically(tween(300)) { it / 12 * dir }) togetherWith fadeOut(tween(150))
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
            Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 96.dp),
        ) { data ->
            Snackbar(
                containerColor = MaterialTheme.colorScheme.onBackground,
                contentColor = MaterialTheme.colorScheme.background,
                shape = RoundedCornerShape(16.dp),
                modifier = Modifier.padding(horizontal = 18.dp),
            ) { Text(data.visuals.message, fontWeight = FontWeight.SemiBold) }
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
    val cs = MaterialTheme.colorScheme
    Row(
        Modifier
            .navigationBarsPadding()
            .padding(start = 18.dp, end = 18.dp, bottom = 14.dp)
            .fillMaxWidth()
            .shadow(24.dp, RoundedCornerShape(28.dp), ambientColor = Brand.Violet, spotColor = Brand.Violet)
            .clip(RoundedCornerShape(28.dp))
            .background(cs.surface)
            .border(1.dp, cs.outlineVariant, RoundedCornerShape(28.dp))
            .padding(8.dp),
        horizontalArrangement = Arrangement.SpaceBetween,
        verticalAlignment = Alignment.CenterVertically,
    ) {
        tabs.forEachIndexed { i, t ->
            val sel = i == selected
            val tint by animateColorAsState(if (sel) Color.White else cs.onSurfaceVariant, label = "tab")
            Row(
                Modifier
                    .height(52.dp)
                    .clip(RoundedCornerShape(20.dp))
                    .then(if (sel) Modifier.background(Brand.Primary) else Modifier)
                    .bouncyClick { onSelect(i) }
                    .padding(horizontal = if (sel) 16.dp else 14.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Icon(t.icon, t.label, tint = tint, modifier = Modifier.size(24.dp))
                AnimatedVisibility(sel) {
                    Row {
                        Spacer(Modifier.width(8.dp))
                        Text(t.label, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 14.sp, maxLines = 1)
                    }
                }
            }
        }
    }
}
