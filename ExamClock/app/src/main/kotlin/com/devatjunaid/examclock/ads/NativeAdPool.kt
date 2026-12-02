package com.devatjunaid.examclock.ads

import android.content.Context
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import com.devatjunaid.examclock.AppVisibility
import com.devatjunaid.examclock.domain.AdRetryPolicy
import com.google.android.gms.ads.AdListener
import com.google.android.gms.ads.AdLoader
import com.google.android.gms.ads.AdRequest
import com.google.android.gms.ads.LoadAdError
import com.google.android.gms.ads.nativead.NativeAd
import com.google.android.gms.ads.nativead.NativeAdOptions

/**
 * Shared native ads for the whole app. A screen borrows an ad while it is open and hands it back
 * when it closes, so moving between screens or scrolling an ad off screen reuses the same ad
 * instead of sending a new request. Only one screen holds a given ad at a time, ads older than
 * 55 minutes are discarded, and failed loads back off and stop after a few tries.
 */
class NativeAdPool(
    private val context: Context,
    private val adUnitId: String,
    private val canRequestAds: () -> Boolean,
) {
    private class Entry(val ad: NativeAd, val loadedAt: Long)

    private val handler = Handler(Looper.getMainLooper())
    private val available = ArrayDeque<Entry>()
    private val loadedAtByAd = HashMap<NativeAd, Long>()
    private val waiters = ArrayDeque<(NativeAd) -> Unit>()
    private val retry = AdRetryPolicy()
    private var loading = false
    private val retryRunnable = Runnable { load() }

    /**
     * Calls [onReady] with an ad as soon as one is available (immediately if one is waiting in the
     * pool). Returns a function that cancels the request if the screen closes first.
     */
    fun acquire(onReady: (NativeAd) -> Unit): () -> Unit {
        dropExpired()
        val ready = available.removeFirstOrNull()
        if (ready != null) {
            onReady(ready.ad)
            return {}
        }
        waiters.addLast(onReady)
        if (!loading) {
            retry.reset()
            handler.removeCallbacks(retryRunnable)
            load()
        }
        return { waiters.remove(onReady) }
    }

    /** Hands an ad back for the next screen; expired or surplus ads are destroyed. */
    fun release(ad: NativeAd) {
        val loadedAt = loadedAtByAd[ad] ?: 0L
        if (SystemClock.elapsedRealtime() - loadedAt > MAX_AGE_MS || available.size >= MAX_POOLED) {
            destroy(ad)
            return
        }
        val waiter = waiters.removeFirstOrNull()
        if (waiter != null) waiter(ad) else available.addFirst(Entry(ad, loadedAt))
    }

    private fun load() {
        if (waiters.isEmpty() || loading || !canRequestAds() || !AppVisibility.isForeground) return
        loading = true
        AdLoader.Builder(context, adUnitId)
            .forNativeAd { ad ->
                loading = false
                retry.onSuccess()
                loadedAtByAd[ad] = SystemClock.elapsedRealtime()
                val waiter = waiters.removeFirstOrNull()
                if (waiter != null) waiter(ad) else available.addLast(Entry(ad, loadedAtByAd.getValue(ad)))
                if (waiters.isNotEmpty()) load()
            }
            .withAdListener(object : AdListener() {
                override fun onAdFailedToLoad(error: LoadAdError) {
                    loading = false
                    retry.onFailure()?.let { handler.postDelayed(retryRunnable, it) }
                }
            })
            .withNativeAdOptions(
                NativeAdOptions.Builder()
                    .setAdChoicesPlacement(NativeAdOptions.ADCHOICES_TOP_RIGHT)
                    .setMediaAspectRatio(NativeAdOptions.NATIVE_MEDIA_ASPECT_RATIO_LANDSCAPE)
                    .build(),
            )
            .build()
            .loadAd(AdRequest.Builder().build())
    }

    private fun dropExpired() {
        val now = SystemClock.elapsedRealtime()
        available.removeAll { entry -> (now - entry.loadedAt > MAX_AGE_MS).also { if (it) destroy(entry.ad) } }
    }

    private fun destroy(ad: NativeAd) {
        loadedAtByAd.remove(ad)
        ad.destroy()
    }

    private companion object {
        const val MAX_AGE_MS = 55 * 60 * 1000L
        const val MAX_POOLED = 2
    }
}
