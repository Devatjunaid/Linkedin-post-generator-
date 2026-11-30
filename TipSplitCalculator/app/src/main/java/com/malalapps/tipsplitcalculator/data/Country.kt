package com.malalapps.tipsplitcalculator.data

import java.text.NumberFormat
import java.util.Currency
import java.util.Locale

/** A supported country with its currency and local tipping customs. */
data class Country(
    val code: String,
    val name: String,
    val flag: String,
    val currencyCode: String,
    val localeTag: String,
    val tipPresets: List<Double>,
    val defaultTip: Double,
    val etiquette: String,
) {
    val currency: Currency get() = Currency.getInstance(currencyCode)
    val decimals: Int get() = currency.defaultFractionDigits.coerceAtLeast(0)
    val symbol: String get() = currency.getSymbol(Locale.forLanguageTag(localeTag))

    fun format(amount: Double): String {
        val nf = NumberFormat.getCurrencyInstance(Locale.forLanguageTag(localeTag))
        nf.currency = currency
        nf.minimumFractionDigits = decimals
        nf.maximumFractionDigits = decimals
        return nf.format(amount)
    }
}

object Countries {
    private val euro = listOf(5.0, 10.0, 15.0, 20.0)

    val all: List<Country> = listOf(
        Country("US", "United States", "🇺🇸", "USD", "en-US", listOf(15.0, 18.0, 20.0, 25.0), 20.0,
            "In the US, 18–22% is standard for table service. Tip on the pre-tax amount."),
        Country("CA", "Canada", "🇨🇦", "CAD", "en-CA", listOf(15.0, 18.0, 20.0, 25.0), 18.0,
            "In Canada, 15–20% is customary at sit-down restaurants."),
        Country("GB", "United Kingdom", "🇬🇧", "GBP", "en-GB", listOf(10.0, 12.5, 15.0, 20.0), 12.5,
            "In the UK, 10–15% is common. Check whether a service charge is already on the bill."),
        Country("IE", "Ireland", "🇮🇪", "EUR", "en-IE", listOf(10.0, 12.5, 15.0, 20.0), 12.5,
            "In Ireland, 10–15% is appreciated for good table service."),
        Country("AU", "Australia", "🇦🇺", "AUD", "en-AU", listOf(5.0, 10.0, 15.0, 20.0), 10.0,
            "In Australia tipping is optional; around 10% rewards great service."),
        Country("NZ", "New Zealand", "🇳🇿", "NZD", "en-NZ", listOf(5.0, 10.0, 15.0, 20.0), 10.0,
            "In New Zealand tipping isn't expected, but 10% is a kind gesture."),
        Country("DE", "Germany", "🇩🇪", "EUR", "de-DE", euro, 10.0,
            "In Germany, round up or add 5–10% and tell the server the total you want to pay."),
        Country("FR", "France", "🇫🇷", "EUR", "fr-FR", euro, 5.0,
            "In France service is included (service compris); leave 5–10% extra for great service."),
        Country("NL", "Netherlands", "🇳🇱", "EUR", "nl-NL", euro, 10.0,
            "In the Netherlands, 5–10% or rounding up is customary."),
        Country("BE", "Belgium", "🇧🇪", "EUR", "nl-BE", euro, 5.0,
            "In Belgium service is usually included; rounding up is appreciated."),
        Country("CH", "Switzerland", "🇨🇭", "CHF", "de-CH", euro, 5.0,
            "In Switzerland service is included; rounding up or 5% is polite."),
        Country("AT", "Austria", "🇦🇹", "EUR", "de-AT", euro, 10.0,
            "In Austria, around 10% is customary at restaurants."),
        Country("IT", "Italy", "🇮🇹", "EUR", "it-IT", euro, 10.0,
            "In Italy a 'coperto' cover charge may apply; 5–10% for good service."),
        Country("ES", "Spain", "🇪🇸", "EUR", "es-ES", euro, 10.0,
            "In Spain tipping is modest: 5–10% or leaving small change."),
        Country("SE", "Sweden", "🇸🇪", "SEK", "sv-SE", euro, 10.0,
            "In Sweden service is included; 5–10% is a nice extra."),
        Country("NO", "Norway", "🇳🇴", "NOK", "nb-NO", euro, 10.0,
            "In Norway, around 10% is appreciated for good service."),
        Country("DK", "Denmark", "🇩🇰", "DKK", "da-DK", euro, 10.0,
            "In Denmark service is included; rounding up is common."),
        Country("FI", "Finland", "🇫🇮", "EUR", "fi-FI", listOf(5.0, 10.0, 15.0), 5.0,
            "In Finland tipping isn't expected; rounding up is welcome."),
        Country("JP", "Japan", "🇯🇵", "JPY", "ja-JP", listOf(0.0, 5.0, 10.0, 15.0), 0.0,
            "In Japan tipping isn't customary. Excellent service is the norm."),
        Country("SG", "Singapore", "🇸🇬", "SGD", "en-SG", listOf(0.0, 5.0, 10.0, 15.0), 10.0,
            "In Singapore a 10% service charge is often already included."),
        Country("AE", "United Arab Emirates", "🇦🇪", "AED", "en-AE", listOf(10.0, 15.0, 20.0), 15.0,
            "In the UAE, 10–15% is customary when service isn't included."),
        Country("IL", "Israel", "🇮🇱", "ILS", "he-IL", listOf(10.0, 12.0, 15.0, 20.0), 12.0,
            "In Israel, 12–15% is standard at restaurants."),
    )

    fun byCode(code: String?): Country = all.firstOrNull { it.code == code } ?: all.first()

    /** Picks a country from the device locale, falling back to the US. */
    fun fromDevice(): Country = byCode(Locale.getDefault().country)
}
