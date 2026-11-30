# Tip & Split Calculator (Android · Kotlin)

A bill tip and split calculator built in Kotlin with Jetpack Compose (Material 3).
It has **no ads** and asks for **no internet permission**, so it can't track anyone.

- **Package:** `com.malalapps.tipsplitcalculator`
- **minSdk** 26 · **targetSdk** 35 · release APK ≈ 1.4 MB

<img src="screenshots/logo.png" width="110"/>

| Splash | Calculator | Ink theme | Split by item | Log | Settings | Exit popup |
|---|---|---|---|---|---|---|
| <img src="screenshots/0_splash.jpg" width="130"/> | <img src="screenshots/1_calculator.jpg" width="130"/> | <img src="screenshots/2_calculator_ink.jpg" width="130"/> | <img src="screenshots/3_split.jpg" width="130"/> | <img src="screenshots/4_history.jpg" width="130"/> | <img src="screenshots/5_settings.jpg" width="130"/> | <img src="screenshots/6_exit_dialog.jpg" width="130"/> |

## Design

The look is based on a printed receipt: warm paper, ink-black text and one vermilion accent. Nothing else gets a color, so the accent always marks what matters.

- **Type:** IBM Plex Mono for numbers and labels, IBM Plex Sans for body text. Both are bundled in `app/src/main/res/font` under the SIL Open Font License (`FONT_LICENSE_OFL.txt`).
- **Shapes:** hairline borders, small corner radii, torn zig-zag edges on receipts, and no gradients or glows.
- **Themes:** Paper (light, the default) and Ink (dark).
- **Logo:** a receipt cut by a diagonal, where the cut and two coins form a % sign. It's a flat adaptive icon with a separate single-color layer for Android 13+ themed icons. The source is `screenshots/logo.svg`.

## Features

- **Animated splash.** A receipt prints out of a slot and a diagonal cut splits it. Two coins drop in to form the logo's %, then the name types out.
- **Calculator.** The result is printed on a receipt. Tap the Bill, Tax or Tip line and type with the built-in keypad. It has:
  - tip presets for your country, plus Other for a custom tip
  - a people counter
  - three rounding modes: exact, round the total up, or round each share up
  - Save and Share keys on the keypad
- **Split by item.** Each person enters what they ordered, and shared items are split equally. Each person's tip and tax are proportional to their order.
- **22 countries.** Includes the US, Canada, UK, Ireland, Australia, New Zealand, Germany, France, the Nordics, Switzerland, Japan, Singapore, the UAE, Israel and more. Each has the correct currency format, local tip presets and a short tipping note. The country is picked from the device locale automatically.
- **Log.** Saved bills are kept on the device, with totals and options to delete one or clear all.
- **Settings.** Country and currency, default tip, default rounding, tip on pre-tax amount, appearance (System/Paper/Ink), vibrate on tap, Rate us, Share app, Privacy, How it calculates, and Exit.
- **Exit popup.** Pressing back on the Calc tab, or tapping the power button or "Exit app", opens a receipt-style dialog with **Rate us**, **Cancel** and **Exit**.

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
