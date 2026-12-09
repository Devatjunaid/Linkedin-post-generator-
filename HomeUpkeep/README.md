# HomeUpkeep: Home & Garage Maintenance Log

A native Android app (Kotlin + Jetpack Compose + Material 3) for keeping track of home and vehicle maintenance, built for the US market (US dollars, miles/MPG by default, US seasonal tasks).

- **App name / keyword:** HomeUpkeep
- **Package / applicationId:** `app.homeupkeep.maintenancelog`
- **minSdk 26 · targetSdk 35**

![Feature graphic](store/feature_graphic_1024x500.png)

## Features

**Home dashboard**
- Photo header with a greeting, your home's nickname and an animated **home health score**
- Overdue, due-soon and year-to-date spending at a glance
- "Needs attention" task list, the current season's checklist progress, a garage carousel, warranties ending soon, recent activity and a daily pro tip

**Maintenance tasks**
- Recurring schedules (days, weeks, months, years, or one-time) plus **mileage intervals** for vehicles
- Priority, estimated cost, notes, snooze (3 days to 1 month)
- **Mark as done** logs a service record (date, cost, provider, odometer, DIY, receipt photo) and schedules the next one automatically
- Filters by Home/Vehicles and Overdue/Due soon/Upcoming
- **Task library** with 47 common US schedules (HVAC filters, smoke/CO tests, gutters, dryer vent, water heater flush, oil change, tire rotation, registration, and more)

**Garage**
- Vehicles with photo, color, year/make/model/trim, VIN, plate, odometer, purchase date, insurance and registration renewal dates
- Per-vehicle reminders, service history, **fuel log with MPG** (or km/L), and cost totals

**Service history**
- Searchable log grouped by month with monthly totals, category filters and receipt photos

**More**
- **Home inventory**: appliances and systems with brand, model and serial numbers, room, price, photo and warranty expiry
- **Pros & contacts**: contractors and mechanics with trade, rating, favorites, and one-tap call or email
- **Seasonal checklists** for Spring, Summer, Fall and Winter (US climate), with custom items and reset
- **Spending reports**: yearly totals, donut chart by category, monthly bar chart, by-vehicle costs, **CSV export**
- **Settings**: light/dark/auto theme, wallpaper colors (Android 12+), miles/km, daily reminder time, "due soon" window, **JSON backup and restore**, erase all data

**Polish**
- Animated splash screen (system splash with an animated vector icon, then a staged Compose animation of the logo drawing itself)
- Onboarding with parallax photo pages and a quick setup step
- **Exit confirmation popup** on back press from the Home tab (back on other tabs returns to Home)
- Daily reminder notifications via WorkManager
- Adaptive launcher icon with a themed (monochrome) layer
- No ads, no account, no trackers

## Tech

Kotlin 2.0 · Jetpack Compose (BOM 2024.12) · Material 3 · Navigation Compose · Room · DataStore · WorkManager · Coil · kotlinx.serialization · core-splashscreen

```
app/src/main/java/app/homeupkeep/maintenancelog/
├── data/        Room entities and DAOs, repository, presets (templates and seasonal), settings
├── work/        Daily reminder worker
└── ui/          theme, components, splash, onboarding, main (tabs and exit dialog),
                 home, tasks, garage, history, more (inventory, pros, seasonal, reports, settings)
```

## Build

```bash
./gradlew assembleDebug        # app/build/outputs/apk/debug/app-debug.apk
./gradlew bundleRelease        # sign with your own keystore for Play upload
```

To make a release that can be uploaded, add a `signingConfig` with your upload keystore (don't commit it).

## Store assets

- `store/ic_launcher_512.png`: Play Store icon (512×512)
- `store/feature_graphic_1024x500.png`: Play Store feature graphic
- `store/logo.svg`: vector logo source

## Credits

Photos from [Pexels](https://www.pexels.com) and [Unsplash](https://unsplash.com) (free to use under their licenses). Typeface: [Plus Jakarta Sans](https://github.com/tokotype/PlusJakartaSans), SIL Open Font License 1.1 (see `store/FONT_OFL.txt`).
