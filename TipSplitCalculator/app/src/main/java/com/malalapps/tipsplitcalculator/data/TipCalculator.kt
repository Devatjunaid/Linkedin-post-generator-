package com.malalapps.tipsplitcalculator.data

import kotlin.math.ceil
import kotlin.math.pow

enum class RoundMode(val label: String) {
    NONE("Exact"),
    TOTAL("Round total"),
    PER_PERSON("Round each"),
}

data class TipResult(
    val subtotal: Double,
    val tax: Double,
    val tip: Double,
    val total: Double,
    val perPersonTotal: Double,
    val perPersonTip: Double,
    val effectiveTipPercent: Double,
)

object TipCalculator {

    /**
     * @param bill amount on the bill before tax
     * @param taxPercent sales tax / VAT percent to add (0 if already included)
     * @param tipOnPreTax when true the tip is computed on the bill without tax
     * @param decimals currency fraction digits, used for rounding up to whole units
     */
    fun calculate(
        bill: Double,
        taxPercent: Double,
        tipPercent: Double,
        people: Int,
        tipOnPreTax: Boolean,
        round: RoundMode,
        decimals: Int,
    ): TipResult {
        val n = people.coerceAtLeast(1)
        val subtotal = bill.coerceAtLeast(0.0)
        val tax = subtotal * taxPercent.coerceAtLeast(0.0) / 100.0
        val tipBase = if (tipOnPreTax) subtotal else subtotal + tax
        var tip = tipBase * tipPercent.coerceAtLeast(0.0) / 100.0
        var total = subtotal + tax + tip

        when (round) {
            RoundMode.NONE -> Unit
            RoundMode.TOTAL -> {
                total = ceilUnit(total)
                tip = total - subtotal - tax
            }
            RoundMode.PER_PERSON -> {
                total = ceilUnit(total / n) * n
                tip = total - subtotal - tax
            }
        }
        // Avoid floating-point noise such as 12.000000001 after rounding.
        total = roundTo(total, decimals)
        tip = roundTo(tip, decimals + 2)

        return TipResult(
            subtotal = subtotal,
            tax = tax,
            tip = tip,
            total = total,
            perPersonTotal = total / n,
            perPersonTip = tip / n,
            effectiveTipPercent = if (tipBase > 0) tip / tipBase * 100.0 else 0.0,
        )
    }

    private fun ceilUnit(v: Double): Double = ceil(v - 1e-9)

    private fun roundTo(v: Double, decimals: Int): Double {
        val f = 10.0.pow(decimals.coerceIn(0, 6))
        return Math.round(v * f) / f
    }

    /** Parses user input such as "1,234.50" or "12,5" into a number. */
    fun parse(text: String): Double {
        val cleaned = text.trim().replace(" ", "")
        if (cleaned.isEmpty()) return 0.0
        val normalized = if (cleaned.count { it == ',' } == 1 && !cleaned.contains('.')) {
            cleaned.replace(',', '.')
        } else {
            cleaned.replace(",", "")
        }
        return normalized.toDoubleOrNull() ?: 0.0
    }

    /** Keeps only characters that form a valid decimal number with at most [decimals] digits. */
    fun sanitize(input: String, decimals: Int = 2, maxIntDigits: Int = 9): String {
        val sb = StringBuilder()
        var sepSeen = false
        var intDigits = 0
        var fracDigits = 0
        for (c in input) {
            when {
                c.isDigit() && !sepSeen -> if (intDigits < maxIntDigits) { sb.append(c); intDigits++ }
                c.isDigit() && sepSeen -> if (fracDigits < decimals) { sb.append(c); fracDigits++ }
                (c == '.' || c == ',') && !sepSeen && decimals > 0 -> {
                    if (sb.isEmpty()) sb.append('0')
                    sb.append('.'); sepSeen = true
                }
            }
        }
        return sb.toString()
    }
}
