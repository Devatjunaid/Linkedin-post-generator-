package com.malalapps.tipsplitcalculator.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

private val DarkColors = darkColorScheme(
    primary = Color(0xFF9B6BFF),
    onPrimary = Color.White,
    primaryContainer = Color(0xFF2C2163),
    onPrimaryContainer = Color(0xFFE6DCFF),
    secondary = Brand.Cyan,
    onSecondary = Color(0xFF00252B),
    tertiary = Brand.Pink,
    background = Brand.Night,
    onBackground = Color(0xFFF2EFFF),
    surface = Brand.NightSurface,
    onSurface = Color(0xFFF2EFFF),
    surfaceVariant = Brand.NightSurface2,
    onSurfaceVariant = Color(0xFFA9A3CC),
    surfaceContainerHigh = Color(0xFF221C47),
    outline = Color(0xFF3A3366),
    outlineVariant = Color(0xFF2A2450),
    error = Color(0xFFFF5C7A),
)

private val LightColors = lightColorScheme(
    primary = Color(0xFF6A2CF0),
    onPrimary = Color.White,
    primaryContainer = Color(0xFFEDE5FF),
    onPrimaryContainer = Color(0xFF250A6B),
    secondary = Color(0xFF0097A7),
    tertiary = Brand.Pink,
    background = Color(0xFFF6F4FF),
    onBackground = Color(0xFF15122B),
    surface = Color.White,
    onSurface = Color(0xFF15122B),
    surfaceVariant = Color(0xFFEFEBFF),
    onSurfaceVariant = Color(0xFF615C80),
    surfaceContainerHigh = Color(0xFFF1EEFF),
    outline = Color(0xFFD5CFF2),
    outlineVariant = Color(0xFFE6E1FA),
    error = Color(0xFFD9214A),
)

private val AppTypography = Typography().run {
    copy(
        displayLarge = displayLarge.copy(fontWeight = FontWeight.Black, letterSpacing = (-1.5).sp),
        displayMedium = displayMedium.copy(fontWeight = FontWeight.Black, letterSpacing = (-1).sp),
        headlineMedium = headlineMedium.copy(fontWeight = FontWeight.ExtraBold),
        headlineSmall = headlineSmall.copy(fontWeight = FontWeight.ExtraBold),
        titleLarge = titleLarge.copy(fontWeight = FontWeight.Bold),
        titleMedium = titleMedium.copy(fontWeight = FontWeight.SemiBold),
        labelLarge = labelLarge.copy(fontWeight = FontWeight.SemiBold),
    )
}

val AmountStyle = TextStyle(fontWeight = FontWeight.Black, fontSize = 46.sp, letterSpacing = (-1).sp)

@Composable
fun TipSplitTheme(dark: Boolean, content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = if (dark) DarkColors else LightColors,
        typography = AppTypography,
        content = content,
    )
}
