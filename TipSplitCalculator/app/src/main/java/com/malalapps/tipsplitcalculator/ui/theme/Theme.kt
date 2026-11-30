package com.malalapps.tipsplitcalculator.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import com.malalapps.tipsplitcalculator.R

val Mono = FontFamily(
    Font(R.font.plex_mono_regular, FontWeight.Normal),
    Font(R.font.plex_mono_medium, FontWeight.Medium),
    Font(R.font.plex_mono_semibold, FontWeight.SemiBold),
    Font(R.font.plex_mono_bold, FontWeight.Bold),
)

val Sans = FontFamily(
    Font(R.font.plex_sans_regular, FontWeight.Normal),
    Font(R.font.plex_sans_medium, FontWeight.Medium),
    Font(R.font.plex_sans_semibold, FontWeight.SemiBold),
    Font(R.font.plex_sans_bold, FontWeight.Bold),
)

/** App text styles. Numbers and labels use mono, prose uses sans. */
object Type {
    val Display = TextStyle(fontFamily = Mono, fontWeight = FontWeight.SemiBold, fontSize = 52.sp, letterSpacing = (-2).sp, lineHeight = 56.sp)
    val Amount = TextStyle(fontFamily = Mono, fontWeight = FontWeight.SemiBold, fontSize = 30.sp, letterSpacing = (-1).sp)
    val Num = TextStyle(fontFamily = Mono, fontWeight = FontWeight.Medium, fontSize = 16.sp)
    val NumSmall = TextStyle(fontFamily = Mono, fontWeight = FontWeight.Normal, fontSize = 13.sp)
    val Label = TextStyle(fontFamily = Mono, fontWeight = FontWeight.Medium, fontSize = 11.sp, letterSpacing = 1.4.sp)
    val Key = TextStyle(fontFamily = Mono, fontWeight = FontWeight.Normal, fontSize = 26.sp)
    val Button = TextStyle(fontFamily = Mono, fontWeight = FontWeight.SemiBold, fontSize = 14.sp, letterSpacing = 1.sp)
    val Title = TextStyle(fontFamily = Sans, fontWeight = FontWeight.SemiBold, fontSize = 28.sp, letterSpacing = (-0.5).sp, lineHeight = 32.sp)
    val Heading = TextStyle(fontFamily = Sans, fontWeight = FontWeight.SemiBold, fontSize = 17.sp)
    val Body = TextStyle(fontFamily = Sans, fontWeight = FontWeight.Normal, fontSize = 15.sp, lineHeight = 21.sp)
    val Caption = TextStyle(fontFamily = Sans, fontWeight = FontWeight.Normal, fontSize = 13.sp, lineHeight = 18.sp)
}

val P: Palette
    @Composable @ReadOnlyComposable get() = LocalPalette.current

@Composable
fun TipSplitTheme(dark: Boolean, content: @Composable () -> Unit) {
    val p = if (dark) InkPalette else PaperPalette
    val base = if (dark) darkColorScheme() else lightColorScheme()
    val scheme = base.copy(
        primary = p.accent, onPrimary = p.onAccent,
        primaryContainer = p.rule, onPrimaryContainer = p.ink,
        secondary = p.ink, onSecondary = p.paper,
        background = p.bg, onBackground = p.ink,
        surface = p.paper, onSurface = p.ink,
        surfaceVariant = p.bg, onSurfaceVariant = p.ink2,
        surfaceContainerLow = p.paper, surfaceContainer = p.paper, surfaceContainerHigh = p.paper,
        surfaceContainerHighest = p.rule,
        outline = p.ruleStrong, outlineVariant = p.rule,
        error = p.danger, inverseSurface = p.ink, inverseOnSurface = p.paper,
    )
    val t = Typography()
    val typography = Typography(
        displayLarge = t.displayLarge.copy(fontFamily = Sans), displayMedium = t.displayMedium.copy(fontFamily = Sans),
        displaySmall = t.displaySmall.copy(fontFamily = Sans), headlineLarge = t.headlineLarge.copy(fontFamily = Sans),
        headlineMedium = t.headlineMedium.copy(fontFamily = Sans), headlineSmall = t.headlineSmall.copy(fontFamily = Sans, fontWeight = FontWeight.SemiBold),
        titleLarge = t.titleLarge.copy(fontFamily = Sans, fontWeight = FontWeight.SemiBold), titleMedium = t.titleMedium.copy(fontFamily = Sans),
        titleSmall = t.titleSmall.copy(fontFamily = Sans), bodyLarge = t.bodyLarge.copy(fontFamily = Sans),
        bodyMedium = t.bodyMedium.copy(fontFamily = Sans), bodySmall = t.bodySmall.copy(fontFamily = Sans),
        labelLarge = t.labelLarge.copy(fontFamily = Mono), labelMedium = t.labelMedium.copy(fontFamily = Mono),
        labelSmall = t.labelSmall.copy(fontFamily = Mono),
    )
    CompositionLocalProvider(LocalPalette provides p) {
        MaterialTheme(colorScheme = scheme, typography = typography, content = content)
    }
}
