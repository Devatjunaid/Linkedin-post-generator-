from products.common import *

T = Theme(head='Cormorant Garamond', body='Manrope', paper='#F7F6F2', ink='#2B302D', muted='#7F857F', accent='#6B8A72',
          accent2='#B49C80', soft='#ECEFE9', line='#D5D9D2', header='left', cb='round', head_weight=600, radius='10px',
          extra_css='.ph h1{font-size:28pt}.cv-title{font-size:46pt}')
P = Product(2, '02_DECLUTTERING_CHALLENGE', 'The 30-Day Decluttering Challenge',
            'Declutter your whole home in small daily missions — no overwhelming weekend clear-outs.', T, '$12', 'Home & Lifestyle')

M = [  # area, title, minutes, items to sort, decisions (keep, donate, sell, discard), completion checklist
 ('Entrance', 'Clear the entryway of everything that does not belong there', 15, ['Shoes and boots', 'Coats and jackets', 'Bags and umbrellas', 'Post and papers'],
  ('Items worn this week', 'Outgrown or spare shoes/coats in good condition', 'Quality coats/boots you no longer wear', 'Broken umbrellas, worn-out shoes'), ['Floor clear except daily shoes', 'Hooks hold only current coats', 'Post moved to paper tray', 'Outgoing items bagged']),
 ('Wardrobe', 'Remove every item you have not worn in the last 12 months', 25, ['Tops and shirts', 'Trousers and skirts', 'Dresses and suits', 'Knitwear'],
  ('Fits, flatters, worn in 12 months', 'Good condition, no longer worn', 'Branded or barely worn pieces', 'Stained, torn, beyond repair'), ['Hanging rail has breathing space', 'Donate bag sealed', 'Sell items photographed', 'Hangers removed for empty spaces']),
 ('Wardrobe', 'Sort socks, underwear and sleepwear', 15, ['Socks (pair them all)', 'Underwear', 'Pyjamas and loungewear', 'Tights'],
  ('Comfortable, fits, in good shape', 'New/unworn items in packaging', 'Rarely relevant', 'Odd socks, overstretched or holey items'), ['Every sock paired or gone', 'Drawer closes easily', 'Items folded upright', 'Textile recycling bag ready']),
 ('Kitchen', 'Edit mugs, cups and glasses down to what you use', 15, ['Mugs', 'Drinking glasses', 'Wine/novelty glasses', 'Travel cups and bottles'],
  ('Daily favourites, enough for household + guests', 'Matching sets in good condition', 'Designer or collectible glassware', 'Chipped or cracked items'), ['Cupboard has a single front row', 'Spare items boxed for donation', 'Chipped items wrapped safely for disposal', 'Shelf wiped']),
 ('Kitchen', 'Clear kitchen cabinets of duplicates and unused gadgets', 25, ['Pots and pans', 'Baking trays and tins', 'Small appliances', 'Single-use gadgets'],
  ('Used in the last 6 months', 'Duplicates in good condition', 'Working appliances you never use', 'Warped, rusted, non-stick peeling'), ['One of each tool unless used daily', 'Appliances you keep fit in cupboards', 'Gadget box ready to go', 'Cabinets wiped']),
 ('Kitchen', 'Match every food container to a lid — recycle the rest', 15, ['Plastic containers', 'Glass containers', 'Lids', 'Takeaway tubs'],
  ('Complete sets with lids, no stains', 'Spare matched sets', '—', 'Lidless, warped, cracked or stained'), ['Containers nested by size', 'Lids stored upright', 'Recycling sorted per local rules', 'Drawer/shelf wiped']),
 ('Fridge', 'Empty the fridge, wipe shelves, keep only what is fresh', 20, ['Condiments and sauces', 'Leftovers', 'Dairy', 'Produce drawers'],
  ('In date and actually eaten', '—', '—', 'Past use-by, unidentifiable leftovers, mouldy produce'), ['Shelves and drawers wiped', 'Like with like grouped', 'Oldest items at the front', 'Shopping list updated']),
 ('Pantry', 'Check pantry dates and group food by category', 20, ['Tins and jars', 'Dry goods (pasta, rice, grains)', 'Snacks', 'Baking supplies'],
  ('In date and likely to be used', 'Unopened, in-date food (check food-bank rules)', '—', 'Expired or stale opened packets'), ['Categories grouped', 'Low items added to list', 'Food-bank bag ready', 'Shelves wiped']),
 ('Bathroom', 'Clear bathroom storage of expired and unused products', 20, ['Skincare and makeup', 'Hair products', 'First-aid items', 'Samples and miniatures'],
  ('Used regularly, within expiry', 'Unopened products (where accepted)', '—', 'Expired items, dried-out makeup, empty bottles'), ['Expiry dates checked', 'Medicines returned to pharmacy per local guidance', 'Products grouped in bins', 'Counter clear']),
 ('Bathroom', 'Edit towels and bath linens to two sets per person', 15, ['Bath towels', 'Hand towels', 'Face cloths', 'Bath mats'],
  ('Two sets per person + guest set', 'Good-condition spares', '—', 'Threadbare towels (animal shelters often accept these)'), ['Linen shelf has space', 'Towels folded the same way', 'Old towels set aside for shelter/rags', 'Shelf labelled']),
 ('Paperwork', 'Sort the paper pile into action, file, shred and recycle', 25, ['Unopened post', 'Receipts', 'Bills and statements', 'Leaflets and flyers'],
  ('Action items and documents you must keep', '—', '—', 'Junk mail (recycle) and sensitive old papers (shred)'), ['Action tray contains only to-dos', 'Filing done', 'Shred bag ready', 'Surface clear']),
 ('Paperwork', 'Clear old manuals, warranties and guarantees', 15, ['Appliance manuals', 'Expired warranties', 'Guarantee cards', 'Old instructions'],
  ('Manuals for appliances you still own (or save the PDF)', '—', '—', 'Manuals for items you no longer own; expired warranties'), ['One folder for manuals', 'Expired paperwork recycled', 'Digital copies saved where useful', 'Folder labelled']),
 ('Children\'s toys', 'Sort toys with your child: keep, donate, rotate', 25, ['Soft toys', 'Building sets', 'Games and puzzles', 'Craft supplies'],
  ('Loved and played with now', 'Outgrown toys in good condition', 'Complete sets, collectables', 'Broken, incomplete, unsafe items'), ['Each toy type has one bin', 'Rotation box stored away', 'Missing pieces checked', 'Child chose favourites']),
 ('Children\'s toys', 'Clear books, puzzles and games with missing pieces', 15, ['Picture and chapter books', 'Jigsaw puzzles', 'Board games', 'Activity books'],
  ('Age-appropriate and complete', 'Outgrown, complete books and games', 'Collectable or sought-after sets', 'Torn books, incomplete puzzles'), ['Shelf reflects current age', 'Games stored with pieces', 'Donation box filled', 'Shelf dusted']),
 ('Electronics', 'Gather every cable and charger — label or let go', 20, ['Phone and device chargers', 'Mystery cables', 'Adapters and plugs', 'Headphones'],
  ('Matches a device you own', '—', 'Working accessories with value', 'Unknown, frayed or broken cables (e-waste recycling)'), ['Kept cables labelled', 'Cables coiled and boxed', 'E-waste bag ready', 'Drawer tidy']),
 ('Electronics', 'Retire old phones, tablets and gadgets safely', 20, ['Old phones', 'Old tablets/laptops', 'Cameras and consoles', 'Remote controls'],
  ('Devices in regular use', 'Working devices (wipe data first)', 'Working devices with resale value', 'Broken devices (e-waste/take-back schemes)'), ['Personal data backed up', 'Devices factory-reset before leaving', 'Sell listings drafted', 'E-waste drop-off planned']),
 ('Living room', 'Edit decor, cushions and throws', 15, ['Decorative objects', 'Cushions and throws', 'Candles', 'Photo frames'],
  ('Items you love and that suit the room', 'Good-condition decor you no longer display', 'Quality or designer pieces', 'Broken, faded or worn-out items'), ['Max three decor items per surface', 'Spare cushions donated', 'Throws in one basket', 'Surfaces dusted']),
 ('Living room', 'Clear books, DVDs and games from shelves', 20, ['Books', 'DVDs/CDs', 'Video games', 'Magazines'],
  ('Re-read, reference or treasured', 'Read once, good condition', 'Collectable editions, games', 'Damaged items; old magazines (recycle)'), ['Shelves have 20% space', 'Sell pile listed or boxed', 'Donation box sealed', 'Shelves dusted']),
 ('Bedroom', 'Clear the bedside tables and under-bed space', 20, ['Bedside drawer contents', 'Under-bed boxes', 'Books and chargers', 'Loose items'],
  ('Nightly essentials; labelled seasonal storage', 'Unused items in good condition', '—', 'Old receipts, dried pens, rubbish'), ['Bedside holds only essentials', 'Under-bed boxes labelled', 'Floor fully visible', 'Area vacuumed']),
 ('Bedroom', 'Edit bed linen to two sets per bed', 15, ['Duvet covers', 'Sheets', 'Pillowcases', 'Spare pillows/duvets'],
  ('Two sets per bed in good condition', 'Clean spares', '—', 'Torn or stained linen (textile recycling)'), ['Sets stored inside a pillowcase', 'Shelf has space', 'Outgoing linen bagged', 'Labels added']),
 ('Garage', 'Clear one garage wall or zone completely', 30, ['Tools', 'Sports equipment', 'Garden items', 'Car supplies'],
  ('Used in the last year, in working order', 'Usable items in good condition', 'Bikes, tools, equipment with value', 'Broken items; hazardous waste to approved sites'), ['Zone cleared to the floor', 'Hazardous items taken to proper disposal', 'Kept items grouped on shelves', 'Floor swept']),
 ('Garage', 'Sort DIY, paint and hardware leftovers', 20, ['Paint tins', 'Screws, nails and fixings', 'Spare timber/tiles', 'Old cleaning products'],
  ('Paint for touch-ups (labelled with room)', 'Usable materials (some reuse centres accept)', '—', 'Dried paint, rusty fixings — follow local hazardous-waste rules'), ['Paint labelled by room', 'Fixings in one organiser', 'Hazardous items set aside safely', 'Shelf wiped']),
 ('Storage room', 'Open three unlabelled boxes and decide on every item', 30, ['Box 1', 'Box 2', 'Box 3', 'Loose items'],
  ('Items with a clear use or real sentimental value', 'Items someone else could use', 'Items with resale value', 'Broken or unusable items'), ['Three boxes processed', 'Kept items labelled', 'Outgoing items bagged', 'Space recorded']),
 ('Storage room', 'Sentimental items: choose the best and photograph the rest', 25, ['Cards and letters', 'Children\'s artwork', 'Souvenirs', 'Inherited items'],
  ('The most meaningful pieces, in one memory box', 'Usable items others might value', 'Antiques or collectables (get advice)', 'Duplicates; items photographed and released'), ['One memory box per person', 'Photos taken of released items', 'Box labelled', 'No guilt — the memory stays']),
 ('Office', 'Clear the desk and stationery drawer', 15, ['Pens and markers', 'Notebooks', 'Stationery supplies', 'Desk accessories'],
  ('Working pens, notebooks in use', 'Unused stationery (schools/charities)', '—', 'Dried pens, broken items'), ['Desk holds only daily tools', 'One pen pot', 'Drawer divided', 'Surface wiped']),
 ('Digital files', 'Clean up your computer desktop and downloads folder', 20, ['Desktop files', 'Downloads folder', 'Screenshots', 'Duplicate files'],
  ('Files you need (moved to proper folders)', '—', '—', 'Old installers, duplicates, outdated downloads'), ['Desktop has five items or fewer', 'Downloads folder emptied', 'Backup checked', 'Recycle bin emptied']),
 ('Digital files', 'Delete duplicate and blurry photos on your phone', 20, ['Screenshots', 'Burst/duplicate shots', 'Blurry photos', 'Saved memes and images'],
  ('Best shot of each moment', '—', '—', 'Duplicates, blurs, screenshots no longer needed'), ['Screenshots folder cleared', 'Favourites album started', 'Photos backed up', 'Storage space checked']),
 ('Digital files', 'Unsubscribe from emails and tidy the inbox', 20, ['Newsletters', 'Promotional emails', 'Old notifications', 'Inbox folders'],
  ('Messages you need to act on or keep', '—', '—', 'Promotions and newsletters you never read'), ['10+ unsubscribes done', 'Inbox under 50 messages', 'Simple folders created', 'Filters set up']),
 ('Car / bags', 'Clear the car, handbags and backpacks', 15, ['Glovebox', 'Door pockets and boot/trunk', 'Handbags', 'Backpacks'],
  ('Documents and essentials', 'Spare bags in good condition', 'Designer bags you no longer use', 'Receipts, wrappers, rubbish'), ['Car rubbish-free', 'Glovebox has documents only', 'One everyday bag set up', 'Spare bags donated']),
 ('Whole home', 'Deliver every donation and list every sale item', 30, ['Donation bags', 'Sell pile', 'Recycling', 'Items to return to others'],
  ('—', 'Drop off today', 'List online or arrange a sale date', 'Recycle and dispose responsibly'), ['Car loaded and donations dropped off', 'Sale items listed', 'Borrowed items returned', 'Celebrate — you did it']),
]

GUIDES = {
 'Wardrobes': ('closet2', ['Have I worn it in the last 12 months?', 'Does it fit me now — not one day?', 'Does it need repairs I will genuinely make this month?', 'Would I buy it again today?'],
               ['Take everything off the rail and pile it on the bed — you must handle each item.', 'Sort into keep, donate, sell, repair and discard piles.', 'Try on anything uncertain.', 'Hang kept items by type, then colour.', 'Turn hangers backwards; after six months, let go of anything still backwards.'],
               'Charity shops, clothing banks, textile recycling for worn items; resale apps for branded pieces.'),
 'Kitchen cabinets': ('kitchen3', ['Have I used it in the last six months?', 'Do I have another tool that does the same job?', 'Is it chipped, warped or missing parts?', 'Do I have space to store it easily?'],
                      ['Empty one cabinet at a time.', 'Group like items together on the counter.', 'Keep the best one of each duplicate.', 'Store daily items at waist-to-eye height.', 'Box uncertain items and date the box — donate if untouched in three months.'],
                      'Charity shops and community groups take working kitchenware; recycle broken items where accepted.'),
 'Refrigerators': ('kitchen4', ['Is it within its use-by date?', 'Will it realistically be eaten this week?', 'Is it a duplicate of something already open?', 'Do I know what it is?'],
                   ['Remove everything and check dates.', 'Discard expired food and wipe the shelves.', 'Group by category: dairy, meat, leftovers, condiments, produce.', 'Put oldest items at the front.', 'Make a list of what needs using first.'],
                   'Compost food waste where available; never donate opened or expired food.'),
 'Bathroom storage': ('kitchen5', ['Has it passed its expiry or period-after-opening date?', 'Have I used it in the last three months?', 'Did it irritate my skin?', 'Is it an unwanted sample or gift?'],
                      ['Empty cabinets and drawers completely.', 'Check expiry dates and the open-jar symbol.', 'Return unwanted medicines to a pharmacy where that service exists.', 'Group items into labelled bins.', 'Keep only daily items on the counter.'],
                      'Some shelters accept unopened toiletries; always follow local rules for medicines and aerosols.'),
 'Paperwork': ('budget2', ['Is it needed for tax, legal or insurance reasons?', 'Is it available online?', 'Does it require an action?', 'Is it sentimental and worth keeping?'],
               ['Gather every paper into one pile.', 'Sort into action, file, shred and recycle.', 'Check local guidance on how long to keep financial records.', 'Shred anything with personal information.', 'Create a simple filing system with broad categories.'],
               'Recycle plain paper; shred documents with personal data before recycling.'),
 'Children\'s toys': ('dog2', ['Has my child played with it in the last month?', 'Is it complete and safe?', 'Is it age-appropriate now?', 'Could it go into a rotation box instead?'],
                      ['Involve children where age-appropriate — they choose favourites.', 'Sort by category: building, soft toys, games, crafts.', 'Remove broken or incomplete items.', 'Keep one bin per category.', 'Rotate a box of toys every few weeks to keep interest fresh.'],
                      'Nurseries, schools, toy libraries and charity shops (check they accept toys).'),
 'Electronics': ('free5', ['Do I own the device it belongs to?', 'Does it still work?', 'Have I used it in the last year?', 'Is my data backed up and wiped?'],
                 ['Collect all cables, chargers and devices in one place.', 'Match cables to devices and label them.', 'Back up and factory-reset devices before they leave.', 'Sell or donate working items.', 'Take broken electronics to e-waste recycling.'],
                 'Retailer take-back schemes, e-waste centres, refurbishers.'),
 'Garage': ('car5', ['Have I used it in the last year?', 'Is it in working order?', 'Do I have a duplicate?', 'Is it hazardous and in need of proper disposal?'],
            ['Work one zone or wall at a time.', 'Take everything out onto a tarp.', 'Group by activity: tools, garden, sports, car.', 'Use wall storage to get items off the floor.', 'Take hazardous items (paint, chemicals, batteries) to approved sites only.'],
            'Reuse centres, local selling groups, hazardous-waste facilities.'),
 'Storage rooms': ('closet3', ['Do I know what is in this box?', 'Have I needed anything from it in two years?', 'Is it sentimental — or just obligation?', 'Would I move it to a new home?'],
                   ['Set a timer for 30–60 minutes.', 'Open boxes one at a time.', 'Decide on every item before opening the next box.', 'Label kept boxes on two sides.', 'Keep an inventory list taped inside the door.'],
                   'Charity shops, local selling groups, auction houses for valuable items.'),
 'Digital files': ('tablet1', ['Do I need this file?', 'Is there a better copy elsewhere?', 'Is it backed up?', 'Can I find it in under 30 seconds?'],
                   ['Back up your files before you start.', 'Clear the desktop and downloads folder.', 'Create a simple folder structure (e.g. Home, Work, Finance, Photos).', 'Delete duplicates and blurry photos.', 'Unsubscribe from unwanted emails as they arrive.'],
                   'Empty the recycle bin/trash once you are sure; keep at least one backup copy of important files.'),
}


def card(c):
    i, (area, title, mins, items, dec, chk) = c['i'], c['m']
    decs = ''.join(f'<div class="dc"><div class="dl">{lab}</div><div class="dt">{esc(t)}</div></div>' for lab, t in zip(['Keep', 'Donate', 'Sell', 'Discard'], dec))
    its = ''.join(f'<li>{esc(x)}</li>' for x in items)
    ch = ''.join(f'<div class="ci"><span class="cb"></span>{esc(x)}</div>' for x in chk)
    return f'''<div class="mc"><div class="mc-h"><div><div class="mc-day">Day {i+1:02d}</div><div class="mc-area">{esc(area)}</div></div><div class="mc-min">{mins}<span>min</span></div></div>
<div class="mc-t">{esc(title)}</div>
<div class="mc-g"><div><div class="mc-l">Items to sort</div><ul>{its}</ul></div><div><div class="mc-l">Completion checklist</div>{ch}</div></div>
<div class="mc-l" style="margin-top:8px">Decide: keep · donate · sell · discard</div><div class="mc-d">{decs}</div>
<div class="mc-f"><span>Items out: ______</span><span>Done on: ____________</span></div></div>'''


CARD_CSS = '''.mc{border:1.2px solid var(--accent);border-radius:14px;padding:0.22in 0.28in;background:#fff;display:flex;flex-direction:column;height:100%}
.mc-h{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:1px solid var(--line);padding-bottom:8px;margin-bottom:8px}
.mc-day{font-family:var(--head);font-size:26pt;font-weight:600;line-height:1;color:var(--accent)}
.mc-area{font-size:7.5pt;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:var(--muted);margin-top:4px}
.mc-min{font-family:var(--head);font-size:24pt;font-weight:600;color:var(--ink);text-align:right;line-height:1}.mc-min span{display:block;font-family:var(--body);font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
.mc-t{font-family:var(--head);font-size:17pt;font-weight:600;line-height:1.15;margin-bottom:10px}
.mc-g{display:grid;grid-template-columns:1fr 1.25fr;gap:0.25in;font-size:9pt}
.mc-g ul{margin-left:16px}.mc-g li{margin-bottom:2px}.mc-g li::marker{color:var(--accent)}
.mc-l{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;font-weight:800;color:var(--accent);margin-bottom:5px}
.ci{display:flex;gap:7px;align-items:flex-start;margin-bottom:4px;font-size:8.8pt}.ci .cb{margin-top:2px}
.mc-d{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;flex:1}
.dc{background:var(--soft);border-radius:8px;padding:6px 8px;background-image:linear-gradient(to bottom,transparent calc(100% - 1px),rgba(0,0,0,.09) calc(100% - 1px));background-size:100% calc(0.27in + 1px);background-position:0 0.62in;background-repeat:no-repeat;background-size:100% calc(100% - 0.7in)}.dl{font-weight:800;font-size:8pt;color:var(--ink);margin-bottom:2px}.dt{font-size:7.6pt;line-height:1.3;color:var(--ink)}
.mc-f{display:flex;justify-content:space-between;font-size:8pt;color:var(--muted);margin-top:8px}'''


def guide_page(d, name, g):
    photo, qs, steps, where = g
    d.page(name, [
        Cols([Photo(photo, h='2.2in'), Box('Ask yourself', [Checklist(qs, compact=True)], tone='soft')],
             [Steps([(f'Step {i+1}', s) for i, s in enumerate(steps)])], widths=[1, 1.35]),
        Cols([Box('Where it can go', [Prose(where, size='9pt')], tone='line')], [Table([('Item', 2), ('Decision', 1)], rows=5, rowh='0.28in')], widths=[1, 1.4]),
        Lines(label='Notes & items to deal with', fill=True),
    ], sub='Questions, a step-by-step method and where things can go.', kicker='Decluttering Guide')


def workbook():
    d = Doc(P.info, '30-Day Decluttering Workbook', T, short='The 30-Day Decluttering Challenge')
    d.extra_fonts = ['Manrope']
    d.cover('The *30-Day* Decluttering Challenge', 'A calm, guided programme that clears your home one small mission at a time.', photo='living2', style='side', kicker='Workbook')
    d.page('Welcome', [
        Lead('Clutter rarely appears in a weekend, so it rarely leaves in one. This challenge works the way clutter builds up: a little at a time.'),
        Cols([Prose("""Each day you complete one **mission** — a specific, achievable task in one area of your home. Most take 15–25 minutes. You sort what you find into **keep, donate, sell or discard**, tick off a short completion checklist, and stop.

Over 30 days you will work through wardrobes, kitchen cabinets, the fridge, bathroom storage, paperwork, toys, electronics, the garage, storage rooms and your digital files — without ever facing a whole room at once.

**What you will need**

- Four boxes or bags labelled Keep, Donate, Sell, Discard
- Bin bags and a recycling bag
- A timer (your phone is fine)
- This workbook and the 30 mission cards""")],
             [Photo('closet1', h='3.1in'), Callout('Done is better than perfect. If a mission takes longer than the time shown, stop and continue tomorrow.', 'Golden rule')], widths=[1.4, 1]),
    ], kicker='Introduction')
    d.toc()
    d.page('How the challenge works', [
        Steps([('Choose your start day', 'Any day works. Write the date on your calendar page.'), ('Read today\'s mission card', 'It tells you the area, the exact task, the items to sort and how long it should take.'),
               ('Set a timer', 'Work only on that mission until the timer ends.'), ('Sort into four piles', 'Keep · Donate · Sell · Discard. Use the decision guide if you are stuck.'),
               ('Finish the checklist', 'Every card ends with a short checklist so you know when you are done.'), ('Log it', 'Record items removed in your mission log and colour a square on the dashboard.'),
               ('Move items out the same week', 'Donations go in the car; sell items get listed. Clutter only leaves when it leaves the house.')]),
        Box('The four-box method', [KV([['Keep', 'You use it, love it, and have a home for it.'], ['Donate', 'Good condition, but not needed by you. Someone else will use it.'],
                                         ['Sell', 'Worth enough to justify the effort of listing it — give yourself a deadline.'], ['Discard', 'Broken, expired, stained or unsafe. Recycle where possible.']], widths=[0.6, 4])], tone='soft'),
    ], kicker='Introduction')
    d.page('The decision guide', [
        Prose('Stuck on an item? Ask these questions in order. The first “no” usually tells you what to do.'),
        Table([('Question', 3), ('If YES', 1.6), ('If NO', 1.6)], rows=0, rowh='0.48in', first_col_bold=True, data=[
            ['1. Have I used or enjoyed it in the last 12 months?', 'Go to question 2', 'Donate, sell or discard'],
            ['2. Does it work, fit and have all its parts?', 'Go to question 3', 'Repair this week — or discard'],
            ['3. Do I have a place to store it?', 'Go to question 4', 'Make space or let it go'],
            ['4. Would I buy it again today?', 'Keep it', 'Donate or sell'],
            ['5. Is it worth more than about an hour of my time to sell?', 'Sell — set a deadline', 'Donate']]),
        Cols([Box('If it is sentimental', [Prose('Keep the best example, photograph the rest. Choose a single memory box per person as your limit. The memory stays with you — not the object.', size='9pt')], tone='soft')],
             [Box('If you feel guilty', [Prose('The money was spent when you bought it. Keeping an unused item does not get it back — but passing it on helps someone else and gives you space.', size='9pt')], tone='soft')],
             [Box('Just-in-case items', [Prose('If it costs little and could be replaced within 20 minutes, it is usually safe to let go.', size='9pt')], tone='soft')]),
    ], kicker='Introduction')
    d.page('Your why & starting point', [
        Cols([Lines(5, 'Why I want to declutter'), Lines(4, 'How I want my home to feel in 30 days')], [Lines(5, 'The three areas that bother me most'), Lines(4, 'What usually stops me')]),
        Table(['Area', ('Clutter level today (1–5)', 1), ('Notes', 2.5)], rows=0, rowh='0.36in', first_col_bold=True,
              data=[[a, '', ''] for a in ['Entrance', 'Wardrobes & bedrooms', 'Kitchen & fridge', 'Bathroom', 'Living room', 'Paperwork', 'Toys', 'Electronics', 'Garage & storage', 'Digital files']]),
        Fields(['Start date', 'Finish date'], cols=2),
    ], kicker='Introduction')

    d.divider('Your 30-Day Challenge', 'A calendar, a progress dashboard and a mission log to record every item that leaves your home.', photo='living3')
    d.page('30-day mission calendar', [
        Calendar(30, tasks=[f'**{a}** — {t}' for a, t, *_ in M], cols=5),
    ], sub='One mission per day. Tick each one off. Missed a day? Simply pick up where you left off.')
    d.page('Decluttering progress dashboard', [
        Prose('Colour one square for each completed day, and one square in the items counter for every **10 items** that leave your home.'),
        Box('Days completed', [Tracker(30, cols=15, fill=False)], tone='line'),
        Box('Items out (each square = 10 items)', [Tracker(100, cols=20, label_fn=lambda i: (i + 1) * 10, fill=False)], tone='line'),
        Cols([Table(['Area', ('Done', 0.5)], rows=0, data=[[a, ''] for a in ['Entrance', 'Wardrobes', 'Kitchen', 'Fridge & pantry', 'Bathroom']], check_cols={1}, rowh='0.3in')],
             [Table(['Area', ('Done', 0.5)], rows=0, data=[[a, ''] for a in ['Paperwork', 'Toys', 'Electronics', 'Garage & storage', 'Digital files']], check_cols={1}, rowh='0.3in')],
             [Fields(['Bags donated', 'Items sold', 'Money raised', 'Bags discarded/recycled'], cols=1)]),
    ], kicker='Your 30-Day Challenge')
    for part in range(3):
        d.page(f'Mission log — days {part*10+1}–{part*10+10}', [
            Table([('Day', 0.45), ('Area', 1), ('Mission', 2.8), ('Keep', 0.5), ('Donate', 0.6), ('Sell', 0.5), ('Discard', 0.6), ('✓', 0.35)], rows=0, fill=True, small=True, check_cols={7},
                  data=[[str(part * 10 + i + 1), M[part * 10 + i][0], M[part * 10 + i][1], '', '', '', '', ''] for i in range(10)]),
            Lines(3, 'Reflections this stretch'),
        ], kicker='Your 30-Day Challenge')
    d.page('Completed example — mission log', [
        Callout('How Sam used the log in week one. Counting items is motivating — and useful when you look back.', 'Example', 'example'),
        Table([('Day', 0.45), ('Area', 1), ('Mission', 2.8), ('Keep', 0.5), ('Donate', 0.6), ('Sell', 0.5), ('Discard', 0.6), ('✓', 0.35)], rows=0, example=True, small=True, rowh='0.5in',
              data=[['1', 'Entrance', 'Clear the entryway', '6', '4', '1', '3', '✓'], ['2', 'Wardrobe', 'Clothes not worn in 12 months', '41', '23', '4', '6', '✓'], ['3', 'Wardrobe', 'Socks, underwear, sleepwear', '28', '2', '', '19', '✓'],
                    ['4', 'Kitchen', 'Mugs, cups and glasses', '14', '11', '', '3', '✓'], ['5', 'Kitchen', 'Cabinets & gadgets', '22', '9', '2', '4', '✓'], ['6', 'Kitchen', 'Containers & lids', '12', '', '', '17', '✓'], ['7', 'Fridge', 'Empty & wipe the fridge', '—', '', '', '11', '✓']]),
        Lines(4, 'Sam\'s reflection', text='Wardrobe day was the hardest but freed a whole rail.\nThe kitchen feels twice as big — 52 items gone this week.\nNext week: book a donation drop-off for Saturday.'),
    ], kicker='Your 30-Day Challenge')

    d.divider('Area-by-Area Guides', 'Ten practical guides for the spaces that collect the most clutter.', photo='closet2')
    for name, g in GUIDES.items():
        guide_page(d, name, g)

    d.divider('Trackers & Records', 'Donation inventory, items-to-sell tracker and before-and-after pages.', photo='move4')
    d.page('Donation inventory', [
        Prose('Record what you donate and where. Some people find it useful for personal records — check local rules if you plan to claim donations for tax purposes.'),
        Table([('Item', 2.2), ('Category', 1), ('Qty', 0.5), ('Condition', 0.9), ('Destination', 1.4), ('Date dropped off', 1)], rows=20, fill=True),
    ], kicker='Trackers & Records')
    d.page('Items-to-sell tracker', [
        Prose('Give every sale item a deadline. If it has not sold by then, donate it — your space is worth more.'),
        Table([('Item', 1.8), ('Where listed', 1.1), ('Asking price', 0.8), ('Date listed', 0.8), ('Sell-by deadline', 0.9), ('Sold price', 0.8), ('Sold?', 0.5)], rows=18, fill=True, check_cols={6}),
        Fields(['Total raised', 'What I will do with the money'], cols=2),
    ], kicker='Trackers & Records')
    d.page('Completed example — items to sell', [
        Callout('A realistic sell list. Note the deadline column — two items went to donation instead of hanging around.', 'Example', 'example'),
        Table([('Item', 1.8), ('Where listed', 1.1), ('Asking', 0.7), ('Listed', 0.7), ('Deadline', 0.8), ('Sold for', 0.7), ('Outcome', 1.1)], rows=0, example=True, rowh='0.5in',
              data=[['Stand mixer (boxed)', 'Local marketplace', '120', 'Day 6', 'Day 20', '100', 'Sold'], ['Winter coat (barely worn)', 'Resale app', '45', 'Day 3', 'Day 17', '38', 'Sold'],
                    ['Games console + 6 games', 'Local marketplace', '150', 'Day 17', 'Day 30', '140', 'Sold'], ['Designer handbag', 'Resale app', '90', 'Day 28', 'Day 42', '—', 'Still listed'],
                    ['Bread maker', 'Local group', '25', 'Day 5', 'Day 19', '—', 'Donated instead'], ['Box of DVDs', 'Media buy-back site', '12', 'Day 18', 'Day 25', '9', 'Sold']]),
        Fields([('Total raised', '287'), ('What I will do with the money', 'Shelving for the garage + a family meal out')], cols=2, example=True),
    ], kicker='Trackers & Records')
    for k in range(3):
        d.page('Before & after', [
            Prose('Sketch, stick in printed photos or write notes about each space before and after its mission.') if k == 0 else Spacer('0'),
            *[Box(None, [Fields(['Area', 'Mission day'], cols=2), Cols([Box('Before', [Spacer(fill=True)], fill=True)], [Box('After', [Spacer(fill=True)], fill=True)], fill=True),
                         Fields(['Items removed', 'How it feels now'], cols=2)], fill=True) for _ in range(2)],
        ], kicker='Trackers & Records')

    d.divider('Keep It Clear', 'A maintenance routine to stop clutter returning, and a final transformation review.', photo='living4')
    d.page('Clutter-free maintenance routine', [
        Cols([Box('Daily · 5 minutes', [Checklist(['Return items to their homes before bed', 'Deal with post the day it arrives', 'Keep surfaces clear', 'Clothes go in the hamper or back in the wardrobe'], compact=True)], tone='soft')],
             [Box('Weekly · 15 minutes', [Checklist(['Empty the donation box if full', 'Clear the fridge before shopping', 'Reset one hot spot', 'Delete screenshots and empty downloads'], compact=True)], tone='soft')],
             [Box('Monthly · 30 minutes', [Checklist(['Re-do one mission card', 'Review subscriptions and email lists', 'Check expiry dates in the bathroom', 'Rotate children\'s toys'], compact=True)], tone='soft')]),
        Heading('House rules that keep clutter away'),
        KV([['One in, one out', 'For clothes, shoes, toys, books and mugs: something new arrives, something old leaves.'], ['A home for everything', 'If an item has no home, it does not come in — or something else leaves.'],
            ['24-hour pause', 'Wait a day before non-essential purchases. Many wants pass.'], ['Donation box always open', 'Keep a box in a cupboard; drop it off whenever it is full.'],
            ['Containers are limits', 'When the drawer or box is full, that is your signal to edit.']], widths=[1, 3]),
        Table([('My clutter hot spot', 1.5), ('Why it collects', 2), ('My fix', 2)], rows=4, rowh='0.42in'),
    ], kicker='Keep It Clear')
    d.page('Final home transformation review', [
        Table([('Area', 1.4), ('Day 1 (1–5)', 0.7), ('Day 30 (1–5)', 0.7), ('Biggest change', 2.5)], rows=0, rowh='0.34in', first_col_bold=True,
              data=[[a, '', '', ''] for a in ['Entrance', 'Wardrobes & bedrooms', 'Kitchen & fridge', 'Bathroom', 'Living room', 'Paperwork', 'Toys', 'Electronics', 'Garage & storage', 'Digital files']]),
        Fields(['Total items removed', 'Bags donated', 'Money from sales', 'Days completed'], cols=4),
        Cols([Lines(5, 'What I learned about my habits')], [Lines(5, 'What I will keep doing')]),
    ], kicker='Keep It Clear')
    d.certificate('Decluttering Challenge Complete', 'Awarded to', 'for completing the 30-Day Decluttering Challenge and creating a lighter, calmer home.', sign=('Signature', 'Date'))
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


def cards_doc():
    d = Doc(P.info, '30 Daily Mission Cards', T, short='30-Day Decluttering Challenge — Mission Cards')
    d.theme = Theme(**{**T.__dict__, 'extra_css': T.extra_css + CARD_CSS})
    d.cover('30 Daily *Mission* Cards', 'Print, cut along the dashed lines and keep one card on the fridge each day.', photo='closet5', style='frame', kicker='The 30-Day Decluttering Challenge')
    d.page('How to use your mission cards', [
        Steps([('Print', 'Print on card stock or heavy paper at 100% scale. Two cards per page.'), ('Cut', 'Cut along the faint dashed lines.'), ('Display', 'Put today\'s card somewhere visible — the fridge works well.'),
               ('Complete', 'Follow the task, sort into the four piles, tick the checklist.'), ('Record', 'Write the number of items out and the date at the bottom. Keep finished cards as a record.')]),
        Callout('Every card shows the target area, the exact task, the estimated time, the items to sort, how to decide keep/donate/sell/discard for that area, a completion checklist — and space in each decision box to jot down items.', 'On every card'),
        Heading('All 30 missions at a glance'),
        Cols([KV([[f'Day {i+1}', f'{m[0]} · {m[2]} min'] for i, m in enumerate(M[:15])], widths=[0.6, 2], small=True)], [KV([[f'Day {i+16}', f'{m[0]} · {m[2]} min'] for i, m in enumerate(M[15:])], widths=[0.6, 2], small=True)]),
    ], kicker='Mission cards')

    cs = [{'i': i, 'm': m} for i, m in enumerate(M)]
    for c in cs:
        area, title, mins, items, dec, chk = c['m']
        c['docx'] = (lambda c=c, area=area, title=title, mins=mins, items=items, dec=dec, chk=chk: (lambda w: (
            w.heading(f'Day {c["i"]+1:02d} — {area} ({mins} min)', 2), w.para(title, bold=True), w.para('Items to sort: ' + ', '.join(items)),
            w.table(['Keep', 'Donate', 'Sell', 'Discard'], [list(dec)]), [w.check(x) for x in chk], w.para('Items out: ______    Done on: ____________'))))()
    d.cards(cs, card, per=2)
    return d


def spreadsheet(sample, path):
    x = XL(accent='#6B8A72', soft='#ECEFE9', ink='#2B302D', accent2='#B49C80')
    x.instructions('Decluttering Progress Tracker', 'Track your 30 missions, every item that leaves your home, your donations and your sales — the dashboard updates automatically.', [
        ('How to use', ['1. Daily Log: each evening, mark the mission Done, enter the date and how many items you kept, donated, sold and discarded.',
                        '2. Donations: record items as they go into the donation box; enter the drop-off date when they leave.',
                        '3. Sell Tracker: list items, asking price and deadline. When sold, enter the sold price and any fees — net income calculates automatically. Rows past their deadline and unsold turn amber.',
                        '4. Dashboard: see days completed, total items out, decision breakdown and money raised.']),
        ('Settings', ['Change the currency symbol on the Settings tab — money headings update automatically.'])])
    S = x.sheet('Settings', 'Settings', widths=[26, 16])
    x.label(S, 'A4', 'Currency symbol'); S['B4'] = '$' if not sample else '£'
    x.grid(S, 4, 4, 2, 2, inputs={2})
    x.label(S, 'A6', 'Donation destinations (edit)')
    for i, v in enumerate(['Charity shop', 'Clothing bank', 'Food bank', 'School / nursery', 'Animal shelter', 'Friend / family', 'E-waste / recycling', 'Other']):
        S.cell(row=7 + i, column=1, value=v)
    x.grid(S, 7, 16, 1, 1, inputs={1})
    L_ = x.sheet('Daily Log', '30-Day Mission Log', 'Mark Done = Yes and enter your counts.', widths=[6, 16, 54, 12, 9, 9, 9, 9, 9, 10])
    x.headers(L_, 4, ['Day', 'Area', 'Mission', 'Date', 'Done?', 'Keep', 'Donate', 'Sell', 'Discard', 'Items out'])
    import random
    random.seed(2)
    for i, m in enumerate(M):
        r = 5 + i
        row = [i + 1, m[0], m[1]]
        x.put(L_, r, 1, [row])
        if sample and i < 21:
            import datetime as dt
            x.put(L_, r, 4, [[dt.date.today() - dt.timedelta(days=21 - i), 'Yes', random.randint(5, 30), random.randint(1, 15), random.randint(0, 3), random.randint(0, 12)]])
        L_.cell(row=r, column=10, value=f'=IF(E{r}="Yes",G{r}+H{r}+I{r},"")')
    x.grid(L_, 5, 34, 1, 10, inputs={4, 5, 6, 7, 8, 9}, fmt={4: 'dd mmm'}, wrap=True)
    x.dv_list(L_, 'E5:E34', ['Yes', 'No']); x.dv_date(L_, 'D5:D34'); x.dv_num(L_, 'F5:I34')
    x.cf(L_, 'A5:J34', '$E5="Yes"', 'E2EBE1')
    L_.freeze_panes = 'A5'
    Dn = x.sheet('Donations', 'Donation Inventory', widths=[30, 16, 8, 14, 22, 16])
    x.headers(Dn, 4, ['Item', 'Category', 'Qty', 'Condition', 'Destination', 'Dropped off'])
    if sample:
        import datetime as dt
        x.put(Dn, 5, 1, [['Winter coats', 'Clothing', 3, 'Good', 'Charity shop', dt.date.today() - dt.timedelta(days=10)], ['Mugs', 'Kitchen', 11, 'Good', 'Charity shop', dt.date.today() - dt.timedelta(days=10)],
                         ['Children\'s books', 'Toys & books', 24, 'Good', 'School / nursery', None], ['Towels', 'Linen', 6, 'Worn', 'Animal shelter', dt.date.today() - dt.timedelta(days=3)],
                         ['Tinned food', 'Food', 9, 'In date', 'Food bank', dt.date.today() - dt.timedelta(days=3)], ['Picture frames', 'Decor', 5, 'Good', 'Charity shop', None], ['Old chargers', 'Electronics', 14, 'Mixed', 'E-waste / recycling', None]])
    x.grid(Dn, 5, 104, 1, 6, inputs={1, 2, 3, 4, 5, 6}, fmt={6: 'dd mmm yyyy'})
    x.dv_list(Dn, 'E5:E104', formula='Settings!$A$7:$A$16'); x.dv_list(Dn, 'D5:D104', ['New', 'Good', 'Fair', 'Worn', 'In date', 'Mixed']); x.dv_date(Dn, 'F5:F104')
    x.cf(Dn, 'A5:F104', 'AND($A5<>"",$F5="")', 'FBF1E2')
    Dn.freeze_panes = 'A5'; Dn.auto_filter.ref = 'A4:F104'
    Sl = x.sheet('Sell Tracker', 'Items to Sell', 'Amber = past deadline and not sold. Consider donating.', widths=[28, 18, 12, 13, 13, 12, 10, 12, 12])
    x.headers(Sl, 4, ['Item', 'Where listed', '="Asking ("&Settings!$B$4&")"', 'Date listed', 'Deadline', 'Status', '="Sold for ("&Settings!$B$4&")"', '="Fees ("&Settings!$B$4&")"', '="Net ("&Settings!$B$4&")"'])
    if sample:
        import datetime as dt
        t0 = dt.date.today()
        x.put(Sl, 5, 1, [['Stand mixer', 'Local marketplace', 120, t0 - dt.timedelta(days=18), t0 - dt.timedelta(days=4), 'Sold', 100, 0], ['Winter coat', 'Resale app', 45, t0 - dt.timedelta(days=20), t0 - dt.timedelta(days=6), 'Sold', 38, 3.8],
                         ['Games console', 'Local marketplace', 150, t0 - dt.timedelta(days=6), t0 + dt.timedelta(days=8), 'Listed', None, None], ['Bread maker', 'Local group', 25, t0 - dt.timedelta(days=19), t0 - dt.timedelta(days=5), 'Listed', None, None],
                         ['Box of DVDs', 'Buy-back site', 12, t0 - dt.timedelta(days=9), t0 + dt.timedelta(days=5), 'Sold', 9, 0]])
    for r in range(5, 65):
        Sl.cell(row=r, column=9, value=f'=IF(G{r}="","",G{r}-N(H{r}))')
    x.grid(Sl, 5, 64, 1, 9, inputs={1, 2, 3, 4, 5, 6, 7, 8}, fmt={3: '#,##0.00', 4: 'dd mmm', 5: 'dd mmm', 7: '#,##0.00', 8: '#,##0.00', 9: '#,##0.00'})
    x.dv_list(Sl, 'F5:F64', ['Not listed', 'Listed', 'Sold', 'Donated instead'])
    x.cf(Sl, 'A5:I64', 'AND($A5<>"",$F5<>"Sold",$F5<>"Donated instead",$E5<>"",$E5<TODAY())', 'FCEBD2', '7A4A00')
    x.cf(Sl, 'A5:I64', '$F5="Sold"', 'E2EBE1')
    Sl.freeze_panes = 'A5'
    D = x.sheet('Dashboard', 'Decluttering Dashboard', widths=[20, 12, 4, 20, 12, 4, 20, 12])
    x.kpi(D, 4, 1, 'DAYS COMPLETED', '=COUNTIF(\'Daily Log\'!E5:E34,"Yes")&" / 30"', '@')
    x.kpi(D, 4, 4, 'ITEMS OUT OF YOUR HOME', '=SUM(\'Daily Log\'!G5:I34)', '#,##0')
    x.kpi(D, 4, 7, 'MONEY RAISED', '=Settings!B4&TEXT(SUM(\'Sell Tracker\'!I5:I64),"#,##0.00")', '@')
    x.kpi(D, 7, 1, 'ITEMS KEPT', '=SUM(\'Daily Log\'!F5:F34)', '#,##0')
    x.kpi(D, 7, 4, 'DONATIONS LOGGED', '=SUM(Donations!C5:C104)', '#,##0')
    x.kpi(D, 7, 7, 'DONATIONS STILL AT HOME', '=COUNTIFS(Donations!A5:A104,"<>",Donations!F5:F104,"")', '0')
    x.section(D, 'A11', 'Decision breakdown')
    x.headers(D, 12, ['Decision', 'Items'], fill='B49C80')
    for i, (lab, col) in enumerate([('Keep', 'F'), ('Donate', 'G'), ('Sell', 'H'), ('Discard', 'I')]):
        D.cell(row=13 + i, column=1, value=lab); D.cell(row=13 + i, column=2, value=f"=SUM('Daily Log'!{col}5:{col}34)")
    x.grid(D, 13, 16, 1, 2)
    x.chart(D, 'doughnut', 'D11', Reference(D, min_col=2, min_row=12, max_row=16), Reference(D, min_col=1, min_row=13, max_row=16), 'Where your items went', w=12, hgt=7.5)
    x.section(D, 'A19', 'Overall progress')
    D['A20'] = 'Challenge complete'; D['B20'] = "=COUNTIF('Daily Log'!E5:E34,\"Yes\")/30"; D['B20'].number_format = '0%'
    x.bar(D, 'B20')
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The 30-Day Decluttering Challenge', price='$12', tagline='Thirty small, specific missions that declutter your entire home — 15–25 minutes a day.',
    cover_text='THE 30-DAY DECLUTTERING CHALLENGE — 30 mission cards · 10 area guides · progress tracker',
    description="""Big decluttering weekends are exhausting, and the clutter usually creeps back. **The 30-Day Decluttering Challenge** takes the opposite approach: one small, specific mission each day.

Every mission card tells you exactly where to go, what to do, how long it should take, which items to sort, how to decide what to keep, donate, sell or discard *for that specific area*, and a short checklist so you know when you are done. The 30 missions are all different — wardrobes, kitchen cabinets, the fridge, bathroom storage, paperwork, toys, electronics, the garage, storage rooms and digital files — so you make visible progress every day.

The workbook guides you through the method, gives you a decision guide for tricky items (including sentimental ones), ten detailed area guides, a donation inventory, an items-to-sell tracker with deadlines, before-and-after pages, a progress dashboard, a maintenance routine to stop clutter returning and a final transformation review.

The included spreadsheet tracks every item that leaves your home, your donations and how much your sales raised.""",
    customer='Anyone who feels weighed down by stuff but overwhelmed by the idea of a full clear-out: busy parents, people preparing to move or downsize, minimalism beginners, and anyone who has started decluttering before but lost momentum.',
    benefits=['Declutter without giving up a weekend', 'Know exactly what to do each day — no decision fatigue', 'Make faster decisions with area-specific keep/donate/sell/discard guidance', 'Handle sentimental items with less guilt',
              'Actually get donations out of the house with a tracker and drop-off dates', 'Turn unwanted items into money with sell deadlines', 'See motivating progress on the dashboard', 'Cover every area, including digital clutter',
              'Keep clutter from returning with a simple maintenance routine', 'Use paper cards, the workbook or the spreadsheet — whatever suits you'],
    included=['Decluttering workbook (US Letter + A4)', '30 printable daily mission cards (US Letter + A4)', '30-day challenge calendar', 'Decision guide and four-box method', '10 area guides: wardrobes, kitchen cabinets, refrigerators, bathroom storage, paperwork, children\'s toys, electronics, garage, storage rooms, digital files',
              'Mission log with keep/donate/sell/discard counts', 'Donation inventory', 'Items-to-sell tracker', 'Before-and-after recording pages', 'Progress dashboard page', 'Clutter-free maintenance routine', 'Final home transformation review + certificate',
              'Completed examples', 'Editable DOCX version of workbook and cards', 'Progress tracker spreadsheet (blank + sample)', 'Quick-Start Guide'],
    how=['Read the short introduction and decision guide.', 'Print the mission cards and the calendar.', 'Do one mission a day, sorting into four piles.', 'Log your counts on paper or in the spreadsheet.', 'Move donations and sales out each week.'],
    faq=[('Do I have to do the missions in order?', 'No. They are ordered to build momentum, but you can swap days to suit your home.'), ('What if I do not have a garage or children?', 'Swap those missions for any area that needs attention, or repeat a mission in another room.'),
         ('How long does each mission take?', 'Most take 15–25 minutes; a few larger ones take 30.'), ('Is it a physical product?', 'No — it is an instant digital download to print at home.'), ('Will it work in the UK/Australia?', 'Yes — A4 files are included and the guidance is country-neutral.')],
    alt_titles=['30 Days to a Clutter-Free Home', 'Declutter Your Home Challenge Kit', 'The Daily Declutter Mission Cards', 'Minimalist Home Reset: 30-Day Declutter', 'The Gentle Declutter Programme'],
    keywords=['30 day declutter challenge', 'declutter checklist printable', 'decluttering plan', 'minimalism for beginners', 'declutter your home', 'decluttering tips', 'home organization challenge', 'konmari style checklist', 'declutter calendar', 'clutter free home'],
    pins=['30 decluttering missions that take 20 minutes or less', 'The 4-box method that makes decluttering decisions easy', 'Declutter your wardrobe in 25 minutes (day 2 mission)', 'What to declutter first: a 30-day plan',
          'Sentimental clutter: how to let go without guilt', 'A printable decluttering calendar for busy people', 'Digital declutter: 3 missions for phone, inbox and desktop', 'Garage declutter checklist (one zone at a time)',
          'How to actually get donations out of your house', 'Declutter and earn: a sell tracker with deadlines'],
    carousels=['Week 1 missions — one slide per day', 'The decision guide: 5 questions, 5 slides', '10 area guides preview — one area per slide', 'Before & after: how to record your progress', 'Clutter rules: one in one out, 24-hour pause, container limits'],
    ads=['Mission card close-up on a fridge: “Today: 15 minutes. One drawer.”', 'Calm minimalist living room: “30 days. 30 small missions. A lighter home.”', 'Flat-lay of cards fanned out: “30 printable decluttering missions”',
         'Dashboard spreadsheet: “Watch the items leave your home — tracked automatically.”', 'Donation boxes by the door: “Finally get it out of the house.”'],
    hooks=['You do not need a free weekend to declutter — you need 20 minutes and a plan.', 'Why decluttering “marathons” fail (and what works instead).', 'Day 2 is the wardrobe. Ready?', 'The question that settles almost every “should I keep it?” debate.', 'Clutter builds up a little at a time. So should your clear-out.'],
    upsells=['Ultimate Home Reset System (Product 01)', 'Moving House Command Center (Product 03)', 'Pantry & Freezer Inventory System (Product 11)', 'Bundle: Organised Home Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Decluttering_Workbook', 'The 30-Day Decluttering Workbook', docx=True)
    cd = cards_doc()
    P.add_doc(cd, 'Daily_Mission_Cards', '30 printable daily mission cards (2 per page)', docx=True, docx_desc='Editable text version of all 30 mission cards')
    qs = quickstart(P, T, 'Welcome to the 30-Day Decluttering Challenge. Here is how to get started today.',
                    [('Print the mission cards', 'Card stock works best. Cut along the dashed lines.'), ('Read the decision guide', 'Two pages in the workbook that make every choice easier.'),
                     ('Prepare four boxes', 'Keep · Donate · Sell · Discard.'), ('Do Day 1', 'Clear the entryway — 15 minutes.'), ('Log your progress', 'In the workbook or the spreadsheet.')],
                    [('Decluttering_Workbook_*.pdf', 'Main workbook: method, calendar, logs, 10 guides, trackers'), ('Daily_Mission_Cards_*.pdf', '30 printable mission cards'),
                     ('*_EDITABLE_*.docx', 'Editable Word versions'), ('Decluttering_Tracker_BLANK.xlsx', 'Progress spreadsheet for your data'), ('Decluttering_Tracker_SAMPLE.xlsx', 'Example data showing how it works')],
                    sheet_steps=[('Settings', 'Set your currency symbol and donation destinations.'), ('Daily Log', 'Mark each mission Done and enter item counts.'), ('Donations & Sell Tracker', 'Record outgoing items, prices and deadlines.'), ('Dashboard', 'See your totals and decision breakdown.')],
                    tips=['Keep the boxes by the door so they leave the house', 'Book a weekly drop-off slot', 'Take before photos — you will love the comparison', 'Stop when the timer ends'], photo='living2')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = P.path('SPREADSHEETS', 'Decluttering_Tracker_BLANK.xlsx'), P.path('SPREADSHEETS', 'Decluttering_Tracker_SAMPLE.xlsx')
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Decluttering_Tracker_BLANK.xlsx', 'Progress tracker — clean workbook')
    P.add_file('SPREADSHEETS/Decluttering_Tracker_SAMPLE.xlsx', 'Progress tracker — with sample data')
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', '21 / 30', 'Days completed'), ('Sell Tracker', 'I6', 34.2, 'Net = 38 - 3.8'), ('Dashboard', 'G5', '£143.20', 'Money raised 100+34.2+9'),
                                    ('Dashboard', 'G8', 3, 'Donations still at home'), ('Dashboard', 'B20', 0.7, 'Progress 70%')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', '0 / 30', 'Blank days'), ('Dashboard', 'D5', 0, 'Blank items')]))
    pv = Previews(P, T, ['living2', 'closet1', 'living3'], P.path('PDF', 'Decluttering_Workbook_US_LETTER.pdf'), [8, 9, 5, 21, 13, 34, 33, 6, 10],
                  ['30 daily missions', 'Letter + A4', '10 area guides', 'Progress tracker'],
                  ['30 printable mission cards', '30-day calendar', 'Decision guide & four-box method', '10 area-by-area guides', 'Mission log', 'Donation inventory', 'Items-to-sell tracker', 'Before & after pages',
                   'Progress dashboard', 'Maintenance routine', 'Final transformation review', 'Progress spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Daily Log', max_rows=13, max_cols=10, start_row=4, title='Decluttering_Tracker.xlsx', col_w=[40, 80, 300, 70, 50, 45, 50, 40, 50, 60]),
                  labels={8: '30-day calendar', 9: 'Progress dashboard', 5: 'Decision guide', 21: 'Paperwork guide', 13: 'Completed example', 34: 'Maintenance routine', 33: 'Before & after', 6: 'Your why', 10: 'Mission log',
                          'use_head': 'One small mission a day', 'use_sub': 'Pin today\'s card to the fridge, set a timer, sort into four piles — and watch your home get lighter.'})
    pv.build()
    finish(P, 'A complete 30-day decluttering programme: 30 genuinely different daily missions, a guided workbook, ten area guides and a progress tracker.',
           '1. Open the Quick-Start Guide in `INSTRUCTIONS`.\n2. Print `Daily_Mission_Cards` (card stock recommended) and the workbook.\n3. Start Day 1 and log your progress in the workbook or spreadsheet.', SALES, compat=COMPAT)


if __name__ == '__main__':
    build()
