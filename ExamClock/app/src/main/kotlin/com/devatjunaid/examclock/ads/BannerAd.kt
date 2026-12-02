package com.devatjunaid.examclock.ads

import androidx.compose.animation.animateContentSize
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.devatjunaid.examclock.LocalAppContainer
import com.devatjunaid.examclock.domain.AdRetryPolicy
import com.google.android.gms.ads.AdListener
import com.google.android.gms.ads.AdRequest
import com.google.android.gms.ads.AdSize
import com.google.android.gms.ads.AdView
import com.google.android.gms.ads.LoadAdError
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.first

/**
 * Anchored adaptive banner.
 *
 * Request cap: if the first two load calls both fail, the next call waits 15 seconds, then the wait
 * doubles, and it stops after a few failures. Once an ad has loaded, the SDK's own refresh takes
 * over and no manual retries are made. No request is sent while the app is in the background.
 * The banner takes no space until an ad is actually showing.
 */
@Composable
fun BannerAd(modifier: Modifier = Modifier) {
    val ads = LocalAppContainer.current.ads
    val ready by ads.ready.collectAsStateWithLifecycle()
    if (!ready) return

    BoxWithConstraints(modifier.fillMaxWidth()) {
        val context = LocalContext.current
        // The ad must never be wider than the space it is shown in.
        val widthDp = maxWidth.value.toInt()
        val adSize = remember(widthDp) { AdSize.getLargeAnchoredAdaptiveBannerAdSize(context, widthDp) }
        val lifecycleOwner = LocalLifecycleOwner.current

        val adView = remember(adSize) {
            AdView(context).apply {
                adUnitId = ads.bannerUnitId
                setAdSize(adSize)
            }
        }

        // Everything below belongs to one AdView: a new AdView (e.g. after rotation) starts clean.
        val policy = remember(adView) { AdRetryPolicy() }
        var loaded by remember(adView) { mutableStateOf(false) }
        var requestNumber by remember(adView) { mutableIntStateOf(0) }
        var nextDelay by remember(adView) { mutableLongStateOf(0L) }

        DisposableEffect(adView) {
            adView.adListener = object : AdListener() {
                override fun onAdLoaded() {
                    policy.onSuccess()
                    loaded = true
                }

                override fun onAdFailedToLoad(error: LoadAdError) {
                    // After the first ad, the SDK's own refresh takes over. Before it, retry on the
                    // policy's schedule and stop after a few failures instead of hammering AdMob.
                    if (!loaded) {
                        policy.onFailure()?.let {
                            nextDelay = it
                            requestNumber++
                        }
                    }
                }
            }
            onDispose { adView.destroy() }
        }

        LaunchedEffect(adView, requestNumber) {
            if (requestNumber > 0) delay(nextDelay)
            // Never request while the screen is in the background.
            lifecycleOwner.lifecycle.currentStateFlow.first { it.isAtLeast(Lifecycle.State.RESUMED) }
            adView.loadAd(AdRequest.Builder().build())
        }
        DisposableEffect(lifecycleOwner, adView) {
            val observer = LifecycleEventObserver { _, event ->
                when (event) {
                    Lifecycle.Event.ON_RESUME -> adView.resume()
                    Lifecycle.Event.ON_PAUSE -> adView.pause()
                    else -> Unit
                }
            }
            lifecycleOwner.lifecycle.addObserver(observer)
            onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
        }

        AndroidView(
            factory = { adView },
            modifier = Modifier
                .fillMaxWidth()
                .animateContentSize()
                .height(if (loaded) adSize.height.dp else 0.dp),
        )
    }
}
