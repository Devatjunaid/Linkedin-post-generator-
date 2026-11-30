package com.malalapps.tipsplitcalculator

import android.app.Application
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.AndroidViewModel
import com.malalapps.tipsplitcalculator.data.Countries
import com.malalapps.tipsplitcalculator.data.Country
import com.malalapps.tipsplitcalculator.data.HistoryEntry
import com.malalapps.tipsplitcalculator.data.RoundMode
import com.malalapps.tipsplitcalculator.data.SettingsStore
import com.malalapps.tipsplitcalculator.data.ThemeMode
import com.malalapps.tipsplitcalculator.data.TipCalculator
import com.malalapps.tipsplitcalculator.data.TipResult

enum class Field { BILL, TAX, TIP }

data class SplitPerson(val id: Long, val name: String, val amountText: String)

data class PersonShare(val person: SplitPerson, val items: Double, val tax: Double, val tip: Double) {
    val total get() = items + tax + tip
}

class AppViewModel(app: Application) : AndroidViewModel(app) {
    private val store = SettingsStore(app)

    // ---------- Settings ----------
    var country by mutableStateOf(store.countryCode?.let { Countries.byCode(it) } ?: Countries.fromDevice())
        private set
    var defaultTip by mutableStateOf(store.defaultTip.takeIf { it >= 0 } ?: country.defaultTip)
        private set
    var defaultRound by mutableStateOf(store.roundMode)
        private set
    var themeMode by mutableStateOf(store.themeMode)
        private set
    var haptics by mutableStateOf(store.haptics)
        private set

    // ---------- Quick calculator ----------
    var billText by mutableStateOf("")
        private set
    var taxText by mutableStateOf("")
        private set
    var tipText by mutableStateOf(pctText(defaultTip))
        private set
    val tipPercent: Double get() = TipCalculator.parse(tipText)
    var active by mutableStateOf(Field.BILL)
        private set
    var people by mutableStateOf(1)
        private set
    var tipOnPreTax by mutableStateOf(store.tipOnPreTax)
        private set
    var roundMode by mutableStateOf(defaultRound)
        private set

    val result: TipResult by derivedStateOf {
        TipCalculator.calculate(
            bill = TipCalculator.parse(billText),
            taxPercent = TipCalculator.parse(taxText),
            tipPercent = tipPercent,
            people = people,
            tipOnPreTax = tipOnPreTax,
            round = roundMode,
            decimals = country.decimals,
        )
    }

    // ---------- Itemized split ----------
    private var nextId = 3L
    val splitPeople = mutableStateListOf(
        SplitPerson(1, "You", ""),
        SplitPerson(2, "Friend", ""),
    )
    var sharedText by mutableStateOf("")
        private set
    var splitTipPercent by mutableStateOf(defaultTip)
        private set
    var splitTaxText by mutableStateOf("")
        private set

    val splitShares: List<PersonShare> by derivedStateOf {
        val n = splitPeople.size.coerceAtLeast(1)
        val sharedEach = TipCalculator.parse(sharedText) / n
        val taxPct = TipCalculator.parse(splitTaxText) / 100.0
        val tipPct = splitTipPercent / 100.0
        splitPeople.map { p ->
            val items = TipCalculator.parse(p.amountText) + sharedEach
            val tax = items * taxPct
            val tipBase = if (tipOnPreTax) items else items + tax
            PersonShare(p, items, tax, tipBase * tipPct)
        }
    }

    // ---------- History ----------
    val history = mutableStateListOf<HistoryEntry>().apply { addAll(store.history) }

    // ---------- Actions: settings ----------
    fun selectCountry(c: Country) {
        country = c
        store.countryCode = c.code
        // Follow the country's custom unless the user picked their own default tip.
        if (store.defaultTip < 0) {
            defaultTip = c.defaultTip
        }
        tipText = pctText(defaultTip)
        splitTipPercent = defaultTip
        val d = c.decimals
        billText = TipCalculator.sanitize(billText, d)
        sharedText = TipCalculator.sanitize(sharedText, d)
        splitPeople.replaceAll { it.copy(amountText = TipCalculator.sanitize(it.amountText, d)) }
    }

    fun updateDefaultTip(v: Double) {
        defaultTip = v
        store.defaultTip = v
    }

    fun updateDefaultRound(m: RoundMode) {
        defaultRound = m
        roundMode = m
        store.roundMode = m
    }

    fun updateTheme(m: ThemeMode) {
        themeMode = m
        store.themeMode = m
    }

    fun updateHaptics(on: Boolean) {
        haptics = on
        store.haptics = on
    }

    // ---------- Actions: quick calculator ----------
    fun onBillChange(t: String) { billText = TipCalculator.sanitize(t, country.decimals) }
    fun onTaxChange(t: String) { taxText = TipCalculator.sanitize(t, 3, 2) }
    fun onTipChange(v: Double) { tipText = pctText(v.coerceIn(0.0, 100.0)) }
    fun activate(f: Field) { active = f }

    /** Handles a press on the in-app keypad for the active field. */
    fun keypad(input: String?, backspace: Boolean = false, clear: Boolean = false) {
        val current = when (active) { Field.BILL -> billText; Field.TAX -> taxText; Field.TIP -> tipText }
        val next = when {
            clear -> ""
            backspace -> current.dropLast(1)
            input != null -> current + input
            else -> current
        }
        when (active) {
            Field.BILL -> billText = TipCalculator.sanitize(next, country.decimals)
            Field.TAX -> taxText = TipCalculator.sanitize(next, 3, 2)
            Field.TIP -> {
                val t = TipCalculator.sanitize(next, 1, 3)
                tipText = if (TipCalculator.parse(t) > 100) "100" else t
            }
        }
    }
    fun incPeople() { if (people < 99) people++ }
    fun decPeople() { if (people > 1) people-- }
    fun onRoundChange(m: RoundMode) { roundMode = m }
    fun onPreTaxChange(on: Boolean) { tipOnPreTax = on; store.tipOnPreTax = on }

    fun resetCalculator() {
        billText = ""; taxText = ""; tipText = pctText(defaultTip); people = 1; roundMode = defaultRound; active = Field.BILL
    }

    fun saveQuick(): Boolean {
        val r = result
        if (r.subtotal <= 0) return false
        addHistory(
            HistoryEntry(
                id = System.currentTimeMillis(), timestamp = System.currentTimeMillis(), type = "Quick",
                countryCode = country.code, bill = r.subtotal + r.tax, tipPercent = r.effectiveTipPercent,
                tip = r.tip, total = r.total, people = people, perPerson = r.perPersonTotal,
            )
        )
        return true
    }

    // ---------- Actions: itemized split ----------
    fun onSharedChange(t: String) { sharedText = TipCalculator.sanitize(t, country.decimals) }
    fun onSplitTaxChange(t: String) { splitTaxText = TipCalculator.sanitize(t, 3, 2) }
    fun onSplitTipChange(v: Double) { splitTipPercent = v.coerceIn(0.0, 100.0) }

    fun addPerson() {
        if (splitPeople.size >= 20) return
        splitPeople.add(SplitPerson(nextId++, "Person ${splitPeople.size + 1}", ""))
    }

    fun removePerson(id: Long) {
        if (splitPeople.size > 1) splitPeople.removeAll { it.id == id }
    }

    fun renamePerson(id: Long, name: String) {
        val i = splitPeople.indexOfFirst { it.id == id }
        if (i >= 0) splitPeople[i] = splitPeople[i].copy(name = name.take(20))
    }

    fun setPersonAmount(id: Long, t: String) {
        val i = splitPeople.indexOfFirst { it.id == id }
        if (i >= 0) splitPeople[i] = splitPeople[i].copy(amountText = TipCalculator.sanitize(t, country.decimals))
    }

    fun resetSplit() {
        splitPeople.clear()
        splitPeople.addAll(listOf(SplitPerson(nextId++, "You", ""), SplitPerson(nextId++, "Friend", "")))
        sharedText = ""; splitTaxText = ""; splitTipPercent = defaultTip
    }

    fun saveSplit(): Boolean {
        val shares = splitShares
        val items = shares.sumOf { it.items }
        if (items <= 0) return false
        val total = shares.sumOf { it.total }
        val tip = shares.sumOf { it.tip }
        val tax = shares.sumOf { it.tax }
        addHistory(
            HistoryEntry(
                id = System.currentTimeMillis(), timestamp = System.currentTimeMillis(), type = "Itemized",
                countryCode = country.code, bill = items + tax, tipPercent = splitTipPercent,
                tip = tip, total = total, people = shares.size, perPerson = total / shares.size,
            )
        )
        return true
    }

    private fun pctText(v: Double): String =
        if (v % 1.0 == 0.0) v.toInt().toString() else "%.1f".format(java.util.Locale.US, v)

    // ---------- Actions: history ----------
    private fun addHistory(e: HistoryEntry) {
        history.add(0, e)
        while (history.size > 100) history.removeAt(history.lastIndex)
        store.history = history.toList()
    }

    fun deleteHistory(id: Long) {
        history.removeAll { it.id == id }
        store.history = history.toList()
    }

    fun clearHistory() {
        history.clear()
        store.history = emptyList()
    }
}
