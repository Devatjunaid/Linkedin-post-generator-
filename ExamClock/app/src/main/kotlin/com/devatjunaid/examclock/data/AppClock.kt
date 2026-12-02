package com.devatjunaid.examclock.data

import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.flow.flow
import java.time.Duration
import java.time.LocalDate
import java.time.LocalDateTime

/**
 * Time sources for screens that stay alive for a long time (Home is the app's root screen).
 * Collected with WhileSubscribed, they restart with a fresh value whenever the app comes back to
 * the foreground, and keep ticking while it is visible.
 */
object AppClock {
    /** Today's date; emits again just after every midnight. */
    fun today(): Flow<LocalDate> = flow {
        while (true) {
            val now = LocalDateTime.now()
            emit(now.toLocalDate())
            val nextMidnight = now.toLocalDate().plusDays(1).atStartOfDay()
            delay(Duration.between(now, nextMidnight).toMillis() + 1_000L)
        }
    }.distinctUntilChanged()

    /** Current time, emitted at the start of every minute. */
    fun everyMinute(): Flow<Long> = flow {
        while (true) {
            val now = System.currentTimeMillis()
            emit(now)
            delay(60_000L - now % 60_000L)
        }
    }
}
