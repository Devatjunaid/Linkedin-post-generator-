package com.devatjunaid.examclock.domain

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class ScoreStatsTest {

    @Test
    fun percent_handlesZeroAndCaps() {
        assertEquals(72f, ScoreStats.percent(36.0, 50.0), 0.001f)
        assertEquals(0f, ScoreStats.percent(10.0, 0.0), 0.001f)
        assertEquals(100f, ScoreStats.percent(120.0, 100.0), 0.001f)
    }

    @Test
    fun summary_usesDateOrderNotInsertOrder() {
        val s = ScoreStats.summarize(
            listOf(ScorePoint(80f, 3), ScorePoint(50f, 1), ScorePoint(60f, 2), ScorePoint(70f, 4)),
        )!!
        assertEquals(4, s.count)
        assertEquals(70f, s.latest, 0.001f)
        assertEquals(80f, s.best, 0.001f)
        assertEquals(65f, s.average, 0.001f)
        // Latest 70 vs average of the three before it (50, 60, 80) = 63.33
        assertEquals(6.667f, s.trend!!, 0.01f)
    }

    @Test
    fun summary_singleAndEmpty() {
        assertNull(ScoreStats.summarize(emptyList()))
        assertNull(ScoreStats.summarize(listOf(ScorePoint(55f, 1)))!!.trend)
    }
}
