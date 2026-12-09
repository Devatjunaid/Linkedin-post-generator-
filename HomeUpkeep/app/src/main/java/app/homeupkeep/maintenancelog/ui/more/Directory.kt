package app.homeupkeep.maintenancelog.ui.more

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.AttachMoney
import androidx.compose.material.icons.filled.Call
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Email
import androidx.compose.material.icons.filled.Favorite
import androidx.compose.material.icons.filled.FavoriteBorder
import androidx.compose.material.icons.filled.Language
import androidx.compose.material.icons.filled.Star
import androidx.compose.material.icons.filled.StarBorder
import androidx.compose.material3.ExtendedFloatingActionButton
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.navigation.NavController
import app.homeupkeep.maintenancelog.R
import app.homeupkeep.maintenancelog.data.Category
import app.homeupkeep.maintenancelog.data.Contractor
import app.homeupkeep.maintenancelog.data.HomeAsset
import app.homeupkeep.maintenancelog.data.Presets
import app.homeupkeep.maintenancelog.data.Scope
import app.homeupkeep.maintenancelog.ui.AppViewModel
import app.homeupkeep.maintenancelog.ui.Fmt
import app.homeupkeep.maintenancelog.ui.Routes
import app.homeupkeep.maintenancelog.ui.components.CategoryBadge
import app.homeupkeep.maintenancelog.ui.components.CategoryDropdown
import app.homeupkeep.maintenancelog.ui.components.ConfirmDialog
import app.homeupkeep.maintenancelog.ui.components.DateField
import app.homeupkeep.maintenancelog.ui.components.DropdownField
import app.homeupkeep.maintenancelog.ui.components.EmptyState
import app.homeupkeep.maintenancelog.ui.components.Field
import app.homeupkeep.maintenancelog.ui.components.FormTopBar
import app.homeupkeep.maintenancelog.ui.components.PhotoHeader
import app.homeupkeep.maintenancelog.ui.components.PhotoPickerBox
import app.homeupkeep.maintenancelog.ui.components.Pill
import app.homeupkeep.maintenancelog.ui.components.SurfaceCard
import app.homeupkeep.maintenancelog.ui.theme.Brand
import coil.compose.AsyncImage
import java.io.File
import java.time.LocalDate

// ------------------------------------------------------------------ Inventory

@Composable
fun InventoryScreen(vm: AppViewModel, nav: NavController) {
    val assets by vm.assets.collectAsStateWithLifecycle()
    val today = LocalDate.now().toEpochDay()
    val totalValue = assets.sumOf { it.price ?: 0.0 }
    Scaffold(
        floatingActionButton = {
            ExtendedFloatingActionButton(onClick = { nav.navigate(Routes.assetEdit()) }, icon = { Icon(Icons.Filled.Add, null) }, text = { Text("Add item") },
                containerColor = Brand.Amber, contentColor = Brand.Navy)
        },
        contentWindowInsets = androidx.compose.foundation.layout.WindowInsets(0),
    ) { pad ->
        LazyColumn(Modifier.fillMaxSize().padding(pad), contentPadding = PaddingValues(bottom = 96.dp)) {
            item {
                PhotoHeader(
                    R.drawable.img_kitchen, "Home inventory", eyebrow = "Appliances & systems",
                    subtitle = "${assets.size} items · ${Fmt.money(totalValue, false)} recorded value", height = 220.dp,
                    onBack = { nav.popBackStack() },
                )
            }
            if (assets.isEmpty()) item {
                EmptyState(R.drawable.img_tools_flat, "Catalog what you own",
                    "Save model & serial numbers, purchase dates and warranty expirations for appliances, HVAC, water heaters and more. Handy for repairs and insurance.",
                    action = "Add first item", onAction = { nav.navigate(Routes.assetEdit()) })
            }
            items(assets, key = { it.id }) { a ->
                SurfaceCard(Modifier.padding(horizontal = 16.dp, vertical = 5.dp).fillMaxWidth(), onClick = { nav.navigate(Routes.assetEdit(a.id)) }) {
                    Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
                        if (a.photoPath != null) {
                            AsyncImage(File(a.photoPath), null, contentScale = ContentScale.Crop, modifier = Modifier.size(56.dp).clip(RoundedCornerShape(14.dp)))
                        } else CategoryBadge(a.category, 56.dp)
                        Spacer(Modifier.width(14.dp))
                        Column(Modifier.weight(1f)) {
                            Text(a.name, style = MaterialTheme.typography.titleSmall, maxLines = 1, overflow = TextOverflow.Ellipsis)
                            Text(listOf(a.brand, a.modelNumber, a.room).filter { it.isNotBlank() }.joinToString(" · ").ifBlank { a.category.label },
                                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1)
                            a.warrantyUntil?.let { w ->
                                Spacer(Modifier.height(6.dp))
                                val active = w >= today
                                Pill(if (active) "Warranty until ${Fmt.date(w)}" else "Warranty expired", if (active) Brand.Success else MaterialTheme.colorScheme.outline)
                            }
                        }
                        a.price?.let { Text(Fmt.money(it, false), style = MaterialTheme.typography.labelLarge) }
                    }
                }
            }
        }
    }
}

@Composable
fun AssetEditScreen(vm: AppViewModel, id: Long, onBack: () -> Unit) {
    var existing by remember { mutableStateOf<HomeAsset?>(null) }
    var name by remember { mutableStateOf("") }
    var category by remember { mutableStateOf(Category.APPLIANCES) }
    var room by remember { mutableStateOf(Presets.rooms.first()) }
    var brand by remember { mutableStateOf("") }
    var modelNo by remember { mutableStateOf("") }
    var serial by remember { mutableStateOf("") }
    var purchase by remember { mutableStateOf<LocalDate?>(null) }
    var price by remember { mutableStateOf("") }
    var warranty by remember { mutableStateOf<LocalDate?>(null) }
    var photo by remember { mutableStateOf<String?>(null) }
    var notes by remember { mutableStateOf("") }
    var confirmDelete by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf(false) }

    LaunchedEffect(id) {
        if (id != 0L) vm.repo.getAsset(id)?.let { a ->
            existing = a; name = a.name; category = a.category; room = a.room.ifBlank { Presets.rooms.first() }; brand = a.brand
            modelNo = a.modelNumber; serial = a.serialNumber; purchase = a.purchaseDate?.let(LocalDate::ofEpochDay)
            price = a.price?.let { Fmt.decimal(it, 2) } ?: ""; warranty = a.warrantyUntil?.let(LocalDate::ofEpochDay); photo = a.photoPath; notes = a.notes
        }
    }
    fun save() {
        if (name.isBlank()) { error = true; return }
        vm.saveAsset((existing ?: HomeAsset(name = "", category = category)).copy(
            name = name.trim(), category = category, room = room, brand = brand.trim(), modelNumber = modelNo.trim(),
            serialNumber = serial.trim(), purchaseDate = purchase?.toEpochDay(), price = Fmt.parseMoney(price),
            warrantyUntil = warranty?.toEpochDay(), photoPath = photo, notes = notes.trim(),
        ))
        onBack()
    }
    Scaffold(topBar = {
        FormTopBar(if (id == 0L) "Add item" else "Edit item", onBack) {
            if (existing != null) IconButton(onClick = { confirmDelete = true }) { Icon(Icons.Filled.Delete, "Delete") }
            TextButton(onClick = ::save) { Text("Save") }
        }
    }) { pad ->
        Column(
            Modifier.fillMaxSize().padding(pad).imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            PhotoPickerBox(photo, { photo = it }, vm::importPhoto, label = "Photo of item or label", height = 160.dp)
            Field(name, { name = it }, "Item name (e.g. Water heater)", isError = error && name.isBlank())
            CategoryDropdown(category, Category.forScope(Scope.HOME), { category = it })
            DropdownField("Room / location", room, Presets.rooms, { it }, { room = it })
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Field(brand, { brand = it }, "Brand", Modifier.weight(1f))
                Field(modelNo, { modelNo = it }, "Model #", Modifier.weight(1f))
            }
            Field(serial, { serial = it }, "Serial number")
            DateField("Purchase / install date", purchase, { purchase = it }, clearable = true)
            Field(price, { price = it }, "Price paid", keyboard = KeyboardType.Decimal, leading = Icons.Filled.AttachMoney)
            DateField("Warranty expires", warranty, { warranty = it }, clearable = true)
            Field(notes, { notes = it }, "Notes (filter size, installer, manual link…)", singleLine = false, minLines = 3)
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }
    if (confirmDelete) ConfirmDialog("Delete item?", "This item will be removed from your inventory.", "Delete",
        onConfirm = { existing?.let(vm::deleteAsset); onBack() }, onDismiss = { confirmDelete = false })
}

// ------------------------------------------------------------------ Contractors

@Composable
fun ContractorsScreen(vm: AppViewModel, nav: NavController) {
    val contractors by vm.contractors.collectAsStateWithLifecycle()
    val ctx = LocalContext.current
    Scaffold(
        floatingActionButton = {
            ExtendedFloatingActionButton(onClick = { nav.navigate(Routes.contractorEdit()) }, icon = { Icon(Icons.Filled.Add, null) }, text = { Text("Add pro") },
                containerColor = Brand.Amber, contentColor = Brand.Navy)
        },
        contentWindowInsets = androidx.compose.foundation.layout.WindowInsets(0),
    ) { pad ->
        LazyColumn(Modifier.fillMaxSize().padding(pad), contentPadding = PaddingValues(bottom = 96.dp)) {
            item {
                PhotoHeader(R.drawable.img_electrician, "Pros & contacts", eyebrow = "Your crew",
                    subtitle = "Plumbers, electricians, mechanics & more", height = 220.dp, onBack = { nav.popBackStack() })
            }
            if (contractors.isEmpty()) item {
                EmptyState(R.drawable.img_mechanic, "Keep your go-to pros handy",
                    "Save the plumber who showed up on time, the honest mechanic and the HVAC tech you trust — call or email in one tap.",
                    action = "Add a pro", onAction = { nav.navigate(Routes.contractorEdit()) })
            }
            items(contractors, key = { it.id }) { c ->
                SurfaceCard(Modifier.padding(horizontal = 16.dp, vertical = 5.dp).fillMaxWidth(), onClick = { nav.navigate(Routes.contractorEdit(c.id)) }) {
                    Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
                        Box(
                            Modifier.size(48.dp).clip(RoundedCornerShape(16.dp)).then(Modifier),
                            contentAlignment = Alignment.Center,
                        ) {
                            androidx.compose.material3.Surface(color = MaterialTheme.colorScheme.primaryContainer, modifier = Modifier.fillMaxSize()) {
                                Box(contentAlignment = Alignment.Center) {
                                    Text(c.name.take(1).uppercase(), style = MaterialTheme.typography.titleLarge, color = MaterialTheme.colorScheme.onPrimaryContainer)
                                }
                            }
                        }
                        Spacer(Modifier.width(14.dp))
                        Column(Modifier.weight(1f)) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Text(c.name, style = MaterialTheme.typography.titleSmall, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
                                if (c.favorite) { Spacer(Modifier.width(4.dp)); Icon(Icons.Filled.Favorite, null, Modifier.size(14.dp), tint = Brand.Danger) }
                            }
                            Text(listOf(c.trade, c.company).filter { it.isNotBlank() }.joinToString(" · "), style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1)
                            if (c.rating > 0) Row { repeat(5) { i -> Icon(if (i < c.rating) Icons.Filled.Star else Icons.Filled.StarBorder, null, Modifier.size(14.dp), tint = Brand.Amber) } }
                        }
                        if (c.phone.isNotBlank()) {
                            FilledTonalIconButton(onClick = { ctx.startActivity(Intent(Intent.ACTION_DIAL, Uri.parse("tel:${c.phone}"))) }) { Icon(Icons.Filled.Call, "Call") }
                        }
                        if (c.email.isNotBlank()) {
                            FilledTonalIconButton(onClick = { runCatching { ctx.startActivity(Intent(Intent.ACTION_SENDTO, Uri.parse("mailto:${c.email}"))) } }) { Icon(Icons.Filled.Email, "Email") }
                        }
                    }
                }
            }
        }
    }
}

@Composable
fun ContractorEditScreen(vm: AppViewModel, id: Long, onBack: () -> Unit) {
    var existing by remember { mutableStateOf<Contractor?>(null) }
    var name by remember { mutableStateOf("") }
    var trade by remember { mutableStateOf(Presets.contractorTrades.first()) }
    var company by remember { mutableStateOf("") }
    var phone by remember { mutableStateOf("") }
    var email by remember { mutableStateOf("") }
    var website by remember { mutableStateOf("") }
    var rating by remember { mutableIntStateOf(0) }
    var favorite by remember { mutableStateOf(false) }
    var notes by remember { mutableStateOf("") }
    var confirmDelete by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf(false) }

    LaunchedEffect(id) {
        if (id != 0L) vm.repo.getContractor(id)?.let { c ->
            existing = c; name = c.name; trade = c.trade; company = c.company; phone = c.phone; email = c.email
            website = c.website; rating = c.rating; favorite = c.favorite; notes = c.notes
        }
    }
    fun save() {
        if (name.isBlank()) { error = true; return }
        vm.saveContractor((existing ?: Contractor(name = "", trade = trade)).copy(
            name = name.trim(), trade = trade, company = company.trim(), phone = phone.trim(), email = email.trim(),
            website = website.trim(), rating = rating, favorite = favorite, notes = notes.trim(),
        ))
        onBack()
    }
    Scaffold(topBar = {
        FormTopBar(if (id == 0L) "Add pro" else "Edit pro", onBack) {
            IconButton(onClick = { favorite = !favorite }) {
                Icon(if (favorite) Icons.Filled.Favorite else Icons.Filled.FavoriteBorder, "Favorite", tint = if (favorite) Brand.Danger else MaterialTheme.colorScheme.onSurface)
            }
            if (existing != null) IconButton(onClick = { confirmDelete = true }) { Icon(Icons.Filled.Delete, "Delete") }
            TextButton(onClick = ::save) { Text("Save") }
        }
    }) { pad ->
        Column(
            Modifier.fillMaxSize().padding(pad).imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            Field(name, { name = it }, "Contact name", isError = error && name.isBlank())
            DropdownField("Trade", trade, Presets.contractorTrades, { it }, { trade = it })
            Field(company, { company = it }, "Company")
            Field(phone, { phone = it }, "Phone", keyboard = KeyboardType.Phone, leading = Icons.Filled.Call)
            Field(email, { email = it }, "Email", keyboard = KeyboardType.Email, leading = Icons.Filled.Email)
            Field(website, { website = it }, "Website", keyboard = KeyboardType.Uri, leading = Icons.Filled.Language)
            Text("Your rating", style = MaterialTheme.typography.titleSmall)
            Row {
                repeat(5) { i ->
                    IconButton(onClick = { rating = if (rating == i + 1) 0 else i + 1 }) {
                        Icon(if (i < rating) Icons.Filled.Star else Icons.Filled.StarBorder, "${i + 1} stars", tint = Brand.Amber, modifier = Modifier.size(32.dp))
                    }
                }
            }
            Field(notes, { notes = it }, "Notes (pricing, license #, availability…)", singleLine = false, minLines = 3)
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }
    if (confirmDelete) ConfirmDialog("Delete contact?", "This contact will be removed.", "Delete",
        onConfirm = { existing?.let(vm::deleteContractor); onBack() }, onDismiss = { confirmDelete = false })
}
