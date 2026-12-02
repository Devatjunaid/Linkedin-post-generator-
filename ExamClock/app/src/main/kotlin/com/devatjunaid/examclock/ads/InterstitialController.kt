package com.devatjunaid.examclock.ads

import android.app.Activity
import android.content.Context
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import com.devatjunaid.examclock.AppVisibility
import com.devatjunaid.examclock.domain.AdRetryPolicy
import com.devatjunaid.examclock.domain.FrequencyCap
import com.google.android.gms.ads.AdError
import com.google.android.gms.ads.AdRequest
import com.google.android.gms.ads.FullScreenContentCallback
import com.google.android.gms.ads.LoadAdError
import com.google.android.gms.ads.interstitial.InterstitialAd
import com.google.android.gms.ads.interstitial.InterstitialAdLoadCallback

/**
 * Keeps one interstitial ready and shows it after major actions (saving an exam, adding exams from
 * the catalog, generating a plan, finishing a focus session) — never on app start and never in the
 * middle of a task.
 *
 * - Frequency cap: at most one interstitial per 30 seconds, counted from when the last one closed.
 * - Requests: one at a time; failed loads back off and stop after a few tries, and nothing is
 *   requested while the app is in the background. An ad older than 55 minutes is dropped (AdMob
 *   ads expire after an hour) and the next major action loads a fresh one.
 */
class InterstitialController(
    private val context: Context,
    private val adUnitId: String,
    private val canRequestAds: () -> Boolean,
) {
    private val handler = Handler(Looper.getMainLooper())
    private val cap = FrequencyCap(intervalMillis = 30_000L) { SystemClock.elapsedRealtime() }
    private val retry = AdRetryPolicy()
    private var ad: InterstitialAd? = null
    private var loadedAt = 0L
    private var loading = false
    private var showing = false
    private val retryRunnable = Runnable { load() }

    /** Starts loading if no fresh ad is ready. Safe to call often. */
    fun preload() {
        if (ad != null && SystemClock.elapsedRealtime() - loadedAt > MAX_AGE_MS) ad = null
        if (ad != null || loading) return
        retry.reset()
        handler.removeCallbacks(retryRunnable)
        load()
    }

    private fun load() {
        if (!canRequestAds() || loading || ad != null || !AppVisibility.isForeground) return
        loading = true
        InterstitialAd.load(
            context,
            adUnitId,
            AdRequest.Builder().build(),
            object : InterstitialAdLoadCallback() {
                override fun onAdLoaded(interstitialAd: InterstitialAd) {
                    loading = false
                    retry.onSuccess()
                    ad = interstitialAd
                    loadedAt = SystemClock.elapsedRealtime()
                }

                override fun onAdFailedToLoad(error: LoadAdError) {
                    loading = false
                    // Null means stop for now; the next major action calls preload() again.
                    retry.onFailure()?.let { handler.postDelayed(retryRunnable, it) }
                }
            },
        )
    }

    /** Shows the ad if one is ready and the cap allows it, then runs [onContinue] exactly once. */
    fun showIfAllowed(activity: Activity?, onContinue: () -> Unit) {
        val loaded = ad?.takeIf { SystemClock.elapsedRealtime() - loadedAt <= MAX_AGE_MS }
        if (activity == null || loaded == null || showing || !cap.canShow() || activity.isFinishing) {
            onContinue()
            preload()
            return
        }
        var continued = false
        fun continueOnce() {
            if (!continued) {
                continued = true
                onContinue()
            }
        }
        loaded.fullScreenContentCallback = object : FullScreenContentCallback() {
            override fun onAdShowedFullScreenContent() {
                cap.markShown()
            }

            override fun onAdDismissedFullScreenContent() {
                showing = false
                cap.markShown()
                continueOnce()
                preload()
            }

            override fun onAdFailedToShowFullScreenContent(error: AdError) {
                showing = false
                continueOnce()
                preload()
            }
        }
        ad = null
        showing = true
        loaded.show(activity)
    }

    private companion object {
        const val MAX_AGE_MS = 55 * 60 * 1000L
    }
}
