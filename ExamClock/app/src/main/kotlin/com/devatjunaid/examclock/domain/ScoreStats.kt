package com.devatjunaid.examclock.domain

/** One practice-test result, as a percentage of the maximum score. */
data class ScorePoint(val percent: Float, val takenAt: Long)

data class ScoreSummary(
    val count: Int,
    val latest: Float,
    val best: Float,
    val average: Float,
    /** Latest minus the average of the up-to-3 results before it, in percentage points; null with one result. */
    val trend: Float?,
)

object ScoreStats {
    fun percent(score: Double, maxScore: Double): Float =
        if (maxScore <= 0.0) 0f else (score / maxScore * 100.0).toFloat().coerceIn(0f, 100f)

    fun summarize(points: List<ScorePoint>): ScoreSummary? {
        if (points.isEmpty()) return null
        val ordered = points.sortedBy { it.takenAt }
        val latest = ordered.last().percent
        val previous = ordered.dropLast(1).takeLast(3)
        return ScoreSummary(
            count = ordered.size,
            latest = latest,
            best = ordered.maxOf { it.percent },
            average = ordered.map { it.percent }.average().toFloat(),
            trend = if (previous.isEmpty()) null else latest - previous.map { it.percent }.average().toFloat(),
        )
    }
}
