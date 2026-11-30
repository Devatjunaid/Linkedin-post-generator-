package com.malalapps.tipsplitcalculator.ui.theme

import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color

object Brand {
    val Violet = Color(0xFF7B2FF7)
    val Indigo = Color(0xFF4A3AFF)
    val Teal = Color(0xFF00D4C8)
    val Cyan = Color(0xFF22D3EE)
    val Pink = Color(0xFFFF3D71)
    val Coral = Color(0xFFFF6E8A)
    val Gold = Color(0xFFFFC400)
    val Amber = Color(0xFFFF8F00)
    val Mint = Color(0xFF2EE59D)

    val Night = Color(0xFF0B0820)
    val NightSurface = Color(0xFF16122F)
    val NightSurface2 = Color(0xFF201A42)

    val Hero = Brush.linearGradient(listOf(Violet, Indigo, Teal))
    val Primary = Brush.horizontalGradient(listOf(Violet, Indigo))
    val Sunset = Brush.linearGradient(listOf(Coral, Pink, Violet))
    val GoldGlow = Brush.linearGradient(listOf(Color(0xFFFFE57F), Gold, Amber))
    val GoldGlowButton = Brush.horizontalGradient(listOf(Color(0xFFFFA000), Color(0xFFFF6D00)))
    val Ocean = Brush.linearGradient(listOf(Indigo, Cyan))
    val Mintish = Brush.linearGradient(listOf(Teal, Mint))

    /** Colors for person avatars in the itemized split. */
    val avatars = listOf(
        listOf(Violet, Indigo), listOf(Pink, Coral), listOf(Teal, Cyan),
        listOf(Amber, Gold), listOf(Color(0xFF2E7DFF), Cyan), listOf(Mint, Teal),
    )
}
