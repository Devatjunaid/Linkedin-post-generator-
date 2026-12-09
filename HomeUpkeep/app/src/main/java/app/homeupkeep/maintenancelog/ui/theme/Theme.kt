package app.homeupkeep.maintenancelog.ui.theme

import android.app.Activity
import android.os.Build
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.SideEffect
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.text.ExperimentalTextApi
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontVariation
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.view.WindowCompat
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.ThemeMode

object Brand {
    val Navy = Color(0xFF0B2239)
    val NavyDeep = Color(0xFF07182A)
    val Blue = Color(0xFF1D5C96)
    val Sky = Color(0xFF5FA8E8)
    val Amber = Color(0xFFF4A63A)
    val AmberDeep = Color(0xFFD9851A)
    val Success = Color(0xFF2E9E6A)
    val Danger = Color(0xFFD64545)
    val Warning = Color(0xFFE8A317)
}

private val LightColors = lightColorScheme(
    primary = Color(0xFF1D5C96),
    onPrimary = Color.White,
    primaryContainer = Color(0xFFD3E4FF),
    onPrimaryContainer = Color(0xFF001C38),
    secondary = Color(0xFF3F5F7F),
    onSecondary = Color.White,
    secondaryContainer = Color(0xFFDCE7F3),
    onSecondaryContainer = Color(0xFF0C2235),
    tertiary = Color(0xFFB4680A),
    onTertiary = Color.White,
    tertiaryContainer = Color(0xFFFFDDB5),
    onTertiaryContainer = Color(0xFF2C1700),
    background = Color(0xFFF6F8FB),
    onBackground = Color(0xFF151C24),
    surface = Color(0xFFF6F8FB),
    onSurface = Color(0xFF151C24),
    surfaceVariant = Color(0xFFDFE3EA),
    onSurfaceVariant = Color(0xFF434851),
    surfaceContainerLowest = Color.White,
    surfaceContainerLow = Color(0xFFF0F3F8),
    surfaceContainer = Color(0xFFEAEEF4),
    surfaceContainerHigh = Color(0xFFE4E8EF),
    surfaceContainerHighest = Color(0xFFDEE3EA),
    outline = Color(0xFF737882),
    outlineVariant = Color(0xFFC6CBD3),
    error = Color(0xFFBA1A1A),
)

private val DarkColors = darkColorScheme(
    primary = Color(0xFFA2C9FF),
    onPrimary = Color(0xFF00315B),
    primaryContainer = Color(0xFF15497A),
    onPrimaryContainer = Color(0xFFD3E4FF),
    secondary = Color(0xFFB8C8DA),
    onSecondary = Color(0xFF22323F),
    secondaryContainer = Color(0xFF2D4256),
    onSecondaryContainer = Color(0xFFDCE7F3),
    tertiary = Color(0xFFFFB960),
    onTertiary = Color(0xFF482900),
    tertiaryContainer = Color(0xFF673D00),
    onTertiaryContainer = Color(0xFFFFDDB5),
    background = Color(0xFF0C131B),
    onBackground = Color(0xFFE1E6EE),
    surface = Color(0xFF0C131B),
    onSurface = Color(0xFFE1E6EE),
    surfaceVariant = Color(0xFF3D444D),
    onSurfaceVariant = Color(0xFFC1C7D0),
    surfaceContainerLowest = Color(0xFF070D14),
    surfaceContainerLow = Color(0xFF141C25),
    surfaceContainer = Color(0xFF18212B),
    surfaceContainerHigh = Color(0xFF222B36),
    surfaceContainerHighest = Color(0xFF2C3641),
    outline = Color(0xFF8B919A),
    outlineVariant = Color(0xFF3D444D),
)

@OptIn(ExperimentalTextApi::class)
private fun jakarta(weight: Int) = Font(
    R.font.plus_jakarta_sans, FontWeight(weight),
    variationSettings = FontVariation.Settings(FontVariation.weight(weight)),
)

@OptIn(ExperimentalTextApi::class)
val Jakarta = FontFamily(jakarta(400), jakarta(500), jakarta(600), jakarta(700), jakarta(800))

private val base = Typography()
val AppTypography = Typography(
    displayLarge = base.displayLarge.copy(fontFamily = Jakarta, fontWeight = FontWeight.ExtraBold),
    displayMedium = base.displayMedium.copy(fontFamily = Jakarta, fontWeight = FontWeight.ExtraBold),
    displaySmall = base.displaySmall.copy(fontFamily = Jakarta, fontWeight = FontWeight.Bold),
    headlineLarge = base.headlineLarge.copy(fontFamily = Jakarta, fontWeight = FontWeight.Bold),
    headlineMedium = base.headlineMedium.copy(fontFamily = Jakarta, fontWeight = FontWeight.Bold),
    headlineSmall = base.headlineSmall.copy(fontFamily = Jakarta, fontWeight = FontWeight.Bold),
    titleLarge = base.titleLarge.copy(fontFamily = Jakarta, fontWeight = FontWeight.Bold),
    titleMedium = base.titleMedium.copy(fontFamily = Jakarta, fontWeight = FontWeight.SemiBold),
    titleSmall = base.titleSmall.copy(fontFamily = Jakarta, fontWeight = FontWeight.SemiBold),
    bodyLarge = base.bodyLarge.copy(fontFamily = Jakarta),
    bodyMedium = base.bodyMedium.copy(fontFamily = Jakarta),
    bodySmall = base.bodySmall.copy(fontFamily = Jakarta),
    labelLarge = base.labelLarge.copy(fontFamily = Jakarta, fontWeight = FontWeight.SemiBold),
    labelMedium = base.labelMedium.copy(fontFamily = Jakarta, fontWeight = FontWeight.SemiBold),
    labelSmall = base.labelSmall.copy(fontFamily = Jakarta, fontWeight = FontWeight.SemiBold, letterSpacing = 0.6.sp),
)

val AppShapes = Shapes(
    extraSmall = RoundedCornerShape(8.dp),
    small = RoundedCornerShape(12.dp),
    medium = RoundedCornerShape(18.dp),
    large = RoundedCornerShape(24.dp),
    extraLarge = RoundedCornerShape(32.dp),
)

val NumberStyle = TextStyle(fontFamily = Jakarta, fontWeight = FontWeight.ExtraBold)

@Composable
fun HomeUpkeepTheme(
    mode: ThemeMode = ThemeMode.SYSTEM,
    dynamicColor: Boolean = false,
    content: @Composable () -> Unit,
) {
    val dark = when (mode) {
        ThemeMode.SYSTEM -> isSystemInDarkTheme()
        ThemeMode.LIGHT -> false
        ThemeMode.DARK -> true
    }
    val ctx = LocalContext.current
    val colors = when {
        dynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S ->
            if (dark) dynamicDarkColorScheme(ctx) else dynamicLightColorScheme(ctx)
        dark -> DarkColors
        else -> LightColors
    }
    val view = LocalView.current
    if (!view.isInEditMode) {
        SideEffect {
            val window = (view.context as Activity).window
            WindowCompat.getInsetsController(window, view).apply {
                isAppearanceLightStatusBars = !dark
                isAppearanceLightNavigationBars = !dark
            }
        }
    }
    MaterialTheme(colorScheme = colors, typography = AppTypography, shapes = AppShapes, content = content)
}
