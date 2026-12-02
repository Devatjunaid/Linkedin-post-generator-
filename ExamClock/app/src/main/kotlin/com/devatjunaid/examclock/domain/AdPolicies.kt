package com.devatjunaid.examclock.domain

/**
 * Retry schedule for ad requests that fail before an ad is shown.
 *
 * The first [immediateAttempts] requests go out back to back; after that the next request waits
 * [backoffMillis], and each further failure doubles the wait up to [maxDelayMillis]. After
 * [maxFailures] failures in a row it gives up ([onFailure] returns null) until the next success or
 * [reset]. Unlimited retries inflate the request count without filling more ads, which is what
 * drags the AdMob match rate down.
 */
class AdRetryPolicy(
    private val immediateAttempts: Int = 2,
    private val backoffMillis: Long = 15_000L,
    private val maxDelayMillis: Long = 120_000L,
    private val maxFailures: Int = 6,
) {
    var consecutiveFailures: Int = 0
        private set

    fun onSuccess() {
        consecutiveFailures = 0
    }

    fun reset() {
        consecutiveFailures = 0
    }

    /** Records a failure and returns how long to wait before the next request, or null to stop. */
    fun onFailure(): Long? {
        consecutiveFailures++
        if (consecutiveFailures >= maxFailures) return null
        if (consecutiveFailures < immediateAttempts) return 0L
        val doublings = consecutiveFailures - immediateAttempts
        return (backoffMillis shl doublings.coerceAtMost(10)).coerceAtMost(maxDelayMillis)
    }
}

/** Allows at most one event per [intervalMillis], measured from the last [markShown]. */
class FrequencyCap(
    private val intervalMillis: Long = 30_000L,
    private val clock: () -> Long,
) {
    private var lastShownAt: Long? = null

    fun canShow(): Boolean {
        val last = lastShownAt ?: return true
        return clock() - last >= intervalMillis
    }

    fun markShown() {
        lastShownAt = clock()
    }
}
