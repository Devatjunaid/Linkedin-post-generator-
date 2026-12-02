package com.devatjunaid.examclock.ads

import android.view.LayoutInflater
import android.view.View
import android.widget.Button
import android.widget.ImageView
import android.widget.TextView
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.viewinterop.AndroidView
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import coil3.load
import com.devatjunaid.examclock.LocalAppContainer
import com.devatjunaid.examclock.R
import com.google.android.gms.ads.nativead.MediaView
import com.google.android.gms.ads.nativead.NativeAd
import com.google.android.gms.ads.nativead.NativeAdView

/**
 * Borrows a native ad from the shared pool for as long as the calling screen is open. Call it at
 * screen level (outside lazy lists), so scrolling the ad card away and back does not request a new
 * ad. Pass [enabled] = false where the card would not be shown, so no ad is requested for it.
 * Returns null until an ad is available.
 */
@Composable
fun rememberNativeAd(enabled: Boolean = true): NativeAd? {
    val ads = LocalAppContainer.current.ads
    val ready by ads.ready.collectAsStateWithLifecycle()
    var nativeAd by remember { mutableStateOf<NativeAd?>(null) }
    DisposableEffect(ready, enabled) {
        if (!ready || !enabled) {
            nativeAd = null
            return@DisposableEffect onDispose { }
        }
        var held: NativeAd? = null
        val cancel = ads.nativeAds.acquire { ad ->
            held = ad
            nativeAd = ad
        }
        onDispose {
            cancel()
            held?.let { ads.nativeAds.release(it) }
        }
    }
    return nativeAd
}

/**
 * Native ad card for free space between content sections. Draws nothing until [ad] is loaded, so
 * screens never show an empty box. Clearly labelled "Ad", with the SDK's AdChoices overlay and
 * MediaView as AdMob policy requires.
 */
@Composable
fun NativeAdCard(ad: NativeAd?, modifier: Modifier = Modifier) {
    if (ad == null) return
    AndroidView(
        modifier = modifier.fillMaxWidth(),
        factory = { ctx -> LayoutInflater.from(ctx).inflate(R.layout.native_ad_card, null) as NativeAdView },
        update = { view -> if (view.tag !== ad) { bind(view, ad); view.tag = ad } },
    )
}

private fun bind(view: NativeAdView, ad: NativeAd) {
    val headline = view.findViewById<TextView>(R.id.ad_headline)
    val body = view.findViewById<TextView>(R.id.ad_body)
    val advertiser = view.findViewById<TextView>(R.id.ad_advertiser)
    val icon = view.findViewById<ImageView>(R.id.ad_icon)
    val media = view.findViewById<MediaView>(R.id.ad_media)
    val cta = view.findViewById<Button>(R.id.ad_call_to_action)

    view.headlineView = headline
    view.bodyView = body
    view.advertiserView = advertiser
    view.iconView = icon
    view.mediaView = media
    view.callToActionView = cta

    headline.text = ad.headline
    body.text = ad.body
    body.visibility = if (ad.body.isNullOrBlank()) View.GONE else View.VISIBLE
    advertiser.text = ad.advertiser
    advertiser.visibility = if (ad.advertiser.isNullOrBlank()) View.GONE else View.VISIBLE
    cta.text = ad.callToAction
    cta.visibility = if (ad.callToAction.isNullOrBlank()) View.INVISIBLE else View.VISIBLE

    val adIcon = ad.icon
    when {
        adIcon?.drawable != null -> {
            icon.setImageDrawable(adIcon.drawable)
            icon.visibility = View.VISIBLE
        }
        adIcon?.uri != null -> {
            // Coil handles downsampling, caching and threading for remote icons.
            icon.load(adIcon.uri)
            icon.visibility = View.VISIBLE
        }
        else -> icon.visibility = View.GONE
    }

    ad.mediaContent?.let { media.setMediaContent(it) }
    view.setNativeAd(ad)
}
