package com.malalapps.tipsplitcalculator

import android.app.Application
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.unit.dp
import androidx.test.core.app.ApplicationProvider
import com.github.takahirom.roborazzi.RobolectricDeviceQualifiers
import com.github.takahirom.roborazzi.captureScreenRoboImage
import com.malalapps.tipsplitcalculator.data.Countries
import com.malalapps.tipsplitcalculator.ui.components.ExitDialog
import com.malalapps.tipsplitcalculator.ui.screens.CalculatorScreen
import com.malalapps.tipsplitcalculator.ui.screens.HistoryScreen
import com.malalapps.tipsplitcalculator.ui.screens.SettingsScreen
import com.malalapps.tipsplitcalculator.ui.screens.SplashScreen
import com.malalapps.tipsplitcalculator.ui.screens.SplitScreen
import com.malalapps.tipsplitcalculator.ui.theme.TipSplitTheme
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/** Renders each screen to build/screenshots for visual review. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [34], qualifiers = RobolectricDeviceQualifiers.Pixel7)
class ScreenshotTest {
    @get:Rule val rule = createComposeRule()

    private val pad = PaddingValues(top = 24.dp, bottom = 0.dp)

    private fun vm(): AppViewModel {
        val vm = AppViewModel(ApplicationProvider.getApplicationContext<Application>())
        vm.selectCountry(Countries.byCode("US"))
        vm.onBillChange("86.40")
        vm.onTipChange(20.0)
        repeat(3) { vm.incPeople() }
        return vm
    }

    @androidx.compose.runtime.Composable
    private fun Themed(dark: Boolean, content: @androidx.compose.runtime.Composable () -> Unit) {
        TipSplitTheme(dark) {
            androidx.compose.foundation.layout.Box(
                androidx.compose.ui.Modifier.fillMaxSize().background(androidx.compose.material3.MaterialTheme.colorScheme.background)
            ) { content() }
        }
    }

    private fun shot(name: String) {
        rule.mainClock.advanceTimeBy(1500)
        rule.waitForIdle()
        captureScreenRoboImage("build/screenshots/$name.png")
    }

    @Test fun calculatorLight() {
        val vm = vm()
        rule.setContent { Themed(false) { CalculatorScreen(vm, pad, {}, {}, {}) } }
        shot("1_calculator")
    }

    @Test fun calculatorDark() {
        val vm = vm()
        vm.activate(Field.TAX); vm.keypad("8")
        rule.setContent { Themed(true) { CalculatorScreen(vm, pad, {}, {}, {}) } }
        shot("2_calculator_ink")
    }

    @Test fun split() {
        val vm = vm()
        vm.setPersonAmount(vm.splitPeople[0].id, "32.50")
        vm.setPersonAmount(vm.splitPeople[1].id, "24")
        vm.onSharedChange("18")
        rule.setContent { Themed(false) { SplitScreen(vm, pad) {} } }
        shot("3_split")
    }

    @Test fun history() {
        val vm = vm()
        vm.clearHistory()
        vm.saveQuick(); vm.saveSplit()
        rule.setContent { Themed(false) { HistoryScreen(vm, pad) } }
        shot("4_history")
    }

    @Test fun settings() {
        val vm = vm()
        rule.setContent { Themed(false) { SettingsScreen(vm, pad, {}, {}) } }
        shot("5_settings")
    }

    @Test fun exitDialog() {
        val vm = vm()
        rule.setContent { Themed(false) { CalculatorScreen(vm, pad, {}, {}, {}); ExitDialog({}, {}, {}) } }
        shot("6_exit_dialog")
    }

    @Test fun splash() {
        rule.mainClock.autoAdvance = false
        rule.setContent { Themed(true) { SplashScreen {} } }
        rule.mainClock.advanceTimeBy(2600)
        captureScreenRoboImage("build/screenshots/0_splash.png")
    }
}
