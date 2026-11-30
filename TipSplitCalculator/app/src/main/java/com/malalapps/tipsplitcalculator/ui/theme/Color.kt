package com.malalapps.tipsplitcalculator.ui.theme

import androidx.compose.runtime.Immutable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color

/**
 * Receipt-inspired palette: warm paper, ink and a single vermilion accent.
 * Nothing else gets a color, so the accent always means "this matters".
 */
@Immutable
data class Palette(
    val bg: Color,
    val paper: Color,
    val ink: Color,
    val ink2: Color,
    val ink3: Color,
    val rule: Color,
    val ruleStrong: Color,
    val accent: Color,
    val onAccent: Color,
    val danger: Color,
    val isDark: Boolean,
)

val PaperPalette = Palette(
    bg = Color(0xFFEDE8DD),
    paper = Color(0xFFFAF7F0),
    ink = Color(0xFF151413),
    ink2 = Color(0xFF5F5A51),
    ink3 = Color(0xFF9A948A),
    rule = Color(0xFFDCD5C7),
    ruleStrong = Color(0xFFBDB5A5),
    accent = Color(0xFFFF4D1C),
    onAccent = Color(0xFF151413),
    danger = Color(0xFFC0261A),
    isDark = false,
)

val InkPalette = Palette(
    bg = Color(0xFF121110),
    paper = Color(0xFF1D1C1A),
    ink = Color(0xFFF2EDE3),
    ink2 = Color(0xFFA8A296),
    ink3 = Color(0xFF6E695F),
    rule = Color(0xFF2F2D29),
    ruleStrong = Color(0xFF47443E),
    accent = Color(0xFFFF5A2B),
    onAccent = Color(0xFF151413),
    danger = Color(0xFFFF6B5B),
    isDark = true,
)

val Vermilion = Color(0xFFFF4D1C)

val LocalPalette = staticCompositionLocalOf { PaperPalette }
