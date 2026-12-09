package app.homeupkeep.maintenancelog.ui.onboarding

import androidx.annotation.DrawableRes
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowForward
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Person
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.SegmentedButton
import androidx.compose.material3.SegmentedButtonDefaults
import androidx.compose.material3.SingleChoiceSegmentedButtonRow
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.unit.dp
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.DistanceUnit
import app.homeupkeep.maintenancelog.ui.components.LogoMark
import app.homeupkeep.maintenancelog.ui.theme.Brand
import kotlinx.coroutines.launch
import kotlin.math.absoluteValue

private data class Page(@DrawableRes val image: Int, val eyebrow: String, val title: String, val body: String)

private val pages = listOf(
    Page(R.drawable.img_hero_house, "Your home", "Every repair, filter and fix — in one place",
        "Log what was done, when, by whom and what it cost. Keep receipts and warranty dates handy."),
    Page(R.drawable.img_garage_tools, "Your garage", "Keep every vehicle running right",
        "Oil changes, tire rotations, registrations and fuel economy, tracked by date and mileage."),
    Page(R.drawable.img_drill, "Stay ahead", "Smart reminders before small jobs get big",
        "Recurring schedules, seasonal checklists and a home health score that tells you where you stand."),
)

@OptIn(ExperimentalFoundationApi::class)
@Composable
fun OnboardingScreen(onDone: (owner: String, home: String, unit: DistanceUnit) -> Unit) {
    val pager = rememberPagerState { pages.size + 1 }
    val scope = rememberCoroutineScope()
    Box(Modifier.fillMaxSize().background(Brand.Navy)) {
        HorizontalPager(pager, Modifier.fillMaxSize()) { index ->
            val offset = ((pager.currentPage - index) + pager.currentPageOffsetFraction).absoluteValue
            if (index < pages.size) {
                IntroPage(pages[index], parallax = (pager.currentPage - index + pager.currentPageOffsetFraction), fade = 1f - offset.coerceIn(0f, 1f))
            } else {
                SetupPage(onDone)
            }
        }
        if (pager.currentPage < pages.size) {
            Row(
                Modifier.align(Alignment.BottomCenter).fillMaxWidth().navigationBarsPadding().padding(horizontal = 24.dp, vertical = 20.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    repeat(pages.size + 1) { i ->
                        val selected = pager.currentPage == i
                        val w by animateDpAsState(if (selected) 26.dp else 8.dp, label = "dot")
                        val c by animateColorAsState(if (selected) Brand.Amber else Color.White.copy(alpha = 0.4f), label = "dotc")
                        Box(Modifier.height(8.dp).width(w).clip(CircleShape).background(c))
                    }
                }
                Spacer(Modifier.weight(1f))
                TextButton(onClick = { scope.launch { pager.animateScrollToPage(pages.size) } }) {
                    Text("Skip", color = Color.White.copy(alpha = 0.8f))
                }
                Spacer(Modifier.width(8.dp))
                Button(
                    onClick = { scope.launch { pager.animateScrollToPage(pager.currentPage + 1) } },
                    colors = ButtonDefaults.buttonColors(containerColor = Brand.Amber, contentColor = Brand.Navy),
                    contentPadding = ButtonDefaults.ButtonWithIconContentPadding,
                ) {
                    Text("Next")
                    Spacer(Modifier.width(6.dp))
                    Icon(Icons.AutoMirrored.Filled.ArrowForward, null, Modifier.size(18.dp))
                }
            }
        }
    }
}

@Composable
private fun IntroPage(page: Page, parallax: Float, fade: Float) {
    Box(Modifier.fillMaxSize()) {
        Image(
            painterResource(page.image), null, contentScale = ContentScale.Crop,
            modifier = Modifier.fillMaxSize().graphicsLayer { translationX = parallax * size.width * 0.35f; scaleX = 1.1f; scaleY = 1.1f },
        )
        Box(
            Modifier.fillMaxSize().background(
                Brush.verticalGradient(0f to Color(0x55000000), 0.4f to Color(0x11000000), 0.7f to Brand.Navy.copy(alpha = 0.9f), 1f to Brand.Navy)
            )
        )
        Row(Modifier.statusBarsPadding().padding(24.dp), verticalAlignment = Alignment.CenterVertically) {
            LogoMark(size = 36.dp)
            Spacer(Modifier.width(10.dp))
            Text("HomeUpkeep", style = MaterialTheme.typography.titleMedium, color = Color.White)
        }
        Column(
            Modifier.align(Alignment.BottomStart).padding(start = 28.dp, end = 28.dp, bottom = 120.dp)
                .graphicsLayer { alpha = fade; translationY = (1f - fade) * 60f },
        ) {
            Text(page.eyebrow.uppercase(), style = MaterialTheme.typography.labelMedium, color = Brand.Amber)
            Spacer(Modifier.height(10.dp))
            Text(page.title, style = MaterialTheme.typography.headlineLarge, color = Color.White)
            Spacer(Modifier.height(12.dp))
            Text(page.body, style = MaterialTheme.typography.bodyLarge, color = Color.White.copy(alpha = 0.82f))
        }
    }
}

@Composable
private fun SetupPage(onDone: (String, String, DistanceUnit) -> Unit) {
    var owner by remember { mutableStateOf("") }
    var home by remember { mutableStateOf("") }
    var unit by remember { mutableStateOf(DistanceUnit.MILES) }
    val fieldColors = OutlinedTextFieldDefaults.colors(
        focusedTextColor = Color.White, unfocusedTextColor = Color.White,
        focusedBorderColor = Brand.Amber, unfocusedBorderColor = Color.White.copy(alpha = 0.35f),
        focusedLabelColor = Brand.Amber, unfocusedLabelColor = Color.White.copy(alpha = 0.7f),
        focusedLeadingIconColor = Brand.Amber, unfocusedLeadingIconColor = Color.White.copy(alpha = 0.7f),
        cursorColor = Brand.Amber,
    )
    Box(Modifier.fillMaxSize()) {
        Image(painterResource(R.drawable.img_house_sunset), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxWidth().height(320.dp))
        Box(Modifier.fillMaxSize().background(Brush.verticalGradient(0f to Color(0x33000000), 0.25f to Brand.Navy.copy(alpha = 0.7f), 0.42f to Brand.Navy, 1f to Brand.Navy)))
        Column(
            Modifier.fillMaxSize().statusBarsPadding().imePadding().verticalScroll(rememberScrollState()).padding(28.dp),
        ) {
            Spacer(Modifier.height(140.dp))
            LogoMark(size = 64.dp)
            Spacer(Modifier.height(20.dp))
            Text("Let's set up your place", style = MaterialTheme.typography.headlineMedium, color = Color.White)
            Spacer(Modifier.height(6.dp))
            Text("You can change any of this later in Settings.", style = MaterialTheme.typography.bodyMedium, color = Color.White.copy(alpha = 0.7f))
            Spacer(Modifier.height(24.dp))
            OutlinedTextField(
                owner, { owner = it }, label = { Text("Your first name") }, singleLine = true,
                leadingIcon = { Icon(Icons.Filled.Person, null) }, colors = fieldColors,
                modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(14.dp),
            )
            Spacer(Modifier.height(12.dp))
            OutlinedTextField(
                home, { home = it }, label = { Text("Home nickname (e.g. Maple St. House)") }, singleLine = true,
                leadingIcon = { Icon(Icons.Filled.Home, null) }, colors = fieldColors,
                modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(14.dp),
            )
            Spacer(Modifier.height(18.dp))
            Text("Distance units", style = MaterialTheme.typography.labelLarge, color = Color.White.copy(alpha = 0.8f))
            Spacer(Modifier.height(8.dp))
            SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                DistanceUnit.entries.forEachIndexed { i, u ->
                    SegmentedButton(
                        selected = unit == u, onClick = { unit = u },
                        shape = SegmentedButtonDefaults.itemShape(i, DistanceUnit.entries.size),
                        colors = SegmentedButtonDefaults.colors(
                            activeContainerColor = Brand.Amber, activeContentColor = Brand.Navy,
                            inactiveContainerColor = Color.Transparent, inactiveContentColor = Color.White,
                            activeBorderColor = Brand.Amber, inactiveBorderColor = Color.White.copy(alpha = 0.35f),
                        ),
                    ) { Text(u.long) }
                }
            }
            Spacer(Modifier.height(32.dp))
            Button(
                onClick = { onDone(owner.trim(), home.trim().ifBlank { "My Home" }, unit) },
                modifier = Modifier.fillMaxWidth().height(56.dp),
                colors = ButtonDefaults.buttonColors(containerColor = Brand.Amber, contentColor = Brand.Navy),
                shape = RoundedCornerShape(16.dp),
            ) {
                Text("Get started", style = MaterialTheme.typography.titleMedium)
                Spacer(Modifier.width(8.dp))
                Icon(Icons.AutoMirrored.Filled.ArrowForward, null)
            }
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }
}
