# Tip & Split Calculator (Android · Kotlin)

A bill tip and split calculator built in Kotlin with Jetpack Compose (Material 3).
It has **no ads** and asks for **no internet permission**, so it can't track anyone.

- **Package:** `com.malalapps.tipsplitcalculator`
- **minSdk** 26 · **targetSdk** 35 · release APK ≈ 1.2 MB

<p>
<img src="screenshots/logo.png" width="120"/>
</p>

| Splash | Calculator | Itemized split | Settings | Exit popup |
|---|---|---|---|---|
| <img src="screenshots/0_splash.jpg" width="160"/> | <img src="screenshots/1_calculator_dark.jpg" width="160"/> | <img src="screenshots/3_split.jpg" width="160"/> | <img src="screenshots/5_settings.jpg" width="160"/> | <img src="screenshots/6_exit_dialog.jpg" width="160"/> |

The light grey bar at the top of the screenshots comes from the test harness. It isn't part of the app.

## Features

- **Animated splash.** The logo springs in. A gradient ring rotates around it, coins orbit, the title letters appear one by one, and a progress bar fills.
- **Logo.** A layered adaptive icon: a gradient background with a receipt, a % sign, a gold coin, a "split" pie badge and sparkles. It includes a monochrome layer for themed icons.
- **Quick calculator.** A large hero card shows the animated amount each person pays. You can:
  - pick a tip preset for your country or use the slider
  - add tax/VAT, with an option to tip on the pre-tax amount
  - set the number of people with a stepper
  - round to exact amounts, round the total up, or round each share up
  - see a full breakdown
  - save to history or share as text
- **Itemized split.** Each person enters their own items, and shared items are split equally. Each person's tip and tax are proportional to what they ordered.
- **22 countries.** Includes the US, Canada, UK, Ireland, Australia, New Zealand, Germany, France, the Nordics, Switzerland, Japan, Singapore, the UAE, Israel and more. Each has the correct currency format and local tipping presets, plus a tipping-etiquette tip. The country is picked from the device locale automatically.
- **History.** Saved bills are kept on the device, with stats (bills saved, total tips) and options to delete one or clear all.
- **Settings.** Country and currency, default tip, default rounding, theme (System/Light/Dark), haptics, Rate us, Share app, Privacy policy, About, and Exit.
- **Exit popup.** Pressing back on the home tab, or tapping the power button or "Exit app", opens an animated dialog with **Rate Us**, **Cancel** and **Exit**.

## Build

Open the `TipSplitCalculator/` folder in Android Studio, or run:

```bash
cd TipSplitCalculator
./gradlew assembleDebug        # app/build/outputs/apk/debug/app-debug.apk
./gradlew bundleRelease        # AAB for Play Store (configure signing first)
```

Before publishing, add a release `signingConfig` in `app/build.gradle.kts`.
The Rate Us button opens the Play Store listing for `com.malalapps.tipsplitcalculator`.

## Screenshot tests

`app/src/test/.../ScreenshotTest.kt` renders every screen with Robolectric and Roborazzi into `app/build/screenshots/`:

```bash
./gradlew testDebugUnitTest
```

## Project structure

```
app/src/main/java/com/malalapps/tipsplitcalculator/
├── MainActivity.kt          edge-to-edge, theme, system splash hand-off
├── AppViewModel.kt          all state + persistence
├── data/                    Countries, TipCalculator, HistoryEntry, SettingsStore
└── ui/
    ├── AppRoot.kt           splash → main shell, floating bottom bar, back/exit handling
    ├── components/          cards, gradient buttons, chips, fields, ExitDialog, CountryPicker
    ├── screens/             Splash, Calculator, Split, History, Settings
    └── theme/               brand colors, gradients, typography
```
