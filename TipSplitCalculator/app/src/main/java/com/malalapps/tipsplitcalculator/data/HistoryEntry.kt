package com.malalapps.tipsplitcalculator.data

import org.json.JSONArray
import org.json.JSONObject

data class HistoryEntry(
    val id: Long,
    val timestamp: Long,
    val type: String, // "Quick" or "Itemized"
    val countryCode: String,
    val bill: Double,
    val tipPercent: Double,
    val tip: Double,
    val total: Double,
    val people: Int,
    val perPerson: Double,
) {
    fun toJson(): JSONObject = JSONObject()
        .put("id", id).put("ts", timestamp).put("type", type).put("cc", countryCode)
        .put("bill", bill).put("tipPct", tipPercent).put("tip", tip).put("total", total)
        .put("people", people).put("pp", perPerson)

    companion object {
        fun fromJson(o: JSONObject) = HistoryEntry(
            id = o.optLong("id"),
            timestamp = o.optLong("ts"),
            type = o.optString("type", "Quick"),
            countryCode = o.optString("cc", "US"),
            bill = o.optDouble("bill", 0.0),
            tipPercent = o.optDouble("tipPct", 0.0),
            tip = o.optDouble("tip", 0.0),
            total = o.optDouble("total", 0.0),
            people = o.optInt("people", 1),
            perPerson = o.optDouble("pp", 0.0),
        )

        fun listToJson(list: List<HistoryEntry>): String =
            JSONArray().apply { list.forEach { put(it.toJson()) } }.toString()

        fun listFromJson(json: String?): List<HistoryEntry> {
            if (json.isNullOrBlank()) return emptyList()
            return runCatching {
                val arr = JSONArray(json)
                (0 until arr.length()).map { fromJson(arr.getJSONObject(it)) }
            }.getOrDefault(emptyList())
        }
    }
}
