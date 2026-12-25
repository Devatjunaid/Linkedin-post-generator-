from products.common import *

T = Theme(head='Fraunces', body='Inter', paper='#FBF8F3', ink='#2E2925', muted='#8A7F74', accent='#9C6B53',
          accent2='#7C8A6E', soft='#F2EBE1', line='#DCD2C5', header='rule', cb='square', head_weight=420)
P = Product(1, '01_HOME_RESET_SYSTEM', 'The Ultimate Home Reset System',
            'A calm, complete system for a clean, organised home that practically runs itself.', T, '$14', 'Home & Lifestyle')
NAME = 'Home Reset Workbook'
FAM = ['Alex', 'Jordan', 'Mia (12)', 'Leo (8)']

ROOMS = {
 'Kitchen': dict(photo='kitchen2', intro='The kitchen gets used more than any other room, so it rewards small daily habits more than big weekend efforts. Organise by **zones** so everything lives where it is used.',
   zones=[('Prep zone', 'Knives, chopping boards, mixing bowls, measuring tools — next to the largest clear counter.'), ('Cooking zone', 'Pans, utensils, oils, spices — beside the hob/stove.'), ('Clean-up zone', 'Dish soap, cloths, bin bags, dishwasher items — around the sink.'), ('Storage zone', 'Food, containers and wraps — pantry or tall cupboards.'), ('Serving zone', 'Plates, glasses, cutlery — nearest the dishwasher and table.')],
   steps=['Empty one cupboard or drawer at a time — never the whole kitchen at once.', 'Remove duplicates, broken items and gadgets unused in the last year.', 'Wipe the shelf, then return items to the zone where they are used.', 'Put daily items between hip and eye height; rarely used items up high.', 'Group small items in trays or bins so drawers stay tidy.'],
   daily=['Clear and wipe counters', 'Dishes washed or dishwasher loaded', 'Wipe hob/stove top', 'Sink emptied and rinsed', 'Sweep high-traffic floor area'],
   weekly=['Clean microwave inside and out', 'Wipe cupboard fronts and handles', 'Check fridge and discard expired food', 'Mop the floor', 'Empty and wash the bin'],
   monthly=['Clean inside the fridge shelves', 'Descale kettle / coffee machine', 'Clean oven door glass', 'Wipe small appliances', 'Declutter one drawer']),
 'Living Room': dict(photo='living3', intro='The living room is where the household relaxes, so the goal is a space that resets in five minutes. Give every category — remotes, blankets, books, toys, chargers — one obvious home.',
   zones=[('Relax zone', 'Sofa, throws and cushions — one basket for blankets.'), ('Media zone', 'Remotes, consoles, chargers — one lidded box or tray.'), ('Reading zone', 'Books and magazines — a shelf, not the coffee table.'), ('Drop zone', 'A small tray for things that need to go elsewhere.'), ('Play zone', 'If you have children: one or two toy bins that fit fully when packed away.')],
   steps=['Remove everything that does not belong in the room into a laundry basket.', 'Return each item in the basket to its own room.', 'Decide a home for every category left in the room.', 'Reduce surface items to three or fewer decorative pieces per surface.', 'Add a basket or lidded box for the category that causes the most mess.'],
   daily=['Fold throws and plump cushions', 'Return items in the drop tray', 'Clear coffee table', 'Put toys and games away', 'Quick floor check'],
   weekly=['Vacuum floor and under cushions', 'Dust surfaces and electronics', 'Wipe light switches and remotes', 'Water plants', 'Tidy bookshelves'],
   monthly=['Vacuum or brush the sofa', 'Wash cushion covers and throws', 'Dust skirting boards', 'Clean windows and sills', 'Rotate or edit decor']),
 'Bedrooms': dict(photo='living2', intro='A calm bedroom supports better rest. Keep surfaces nearly empty, give clothes a clear path from wearing to washing to storing, and keep under-bed storage intentional.',
   zones=[('Sleep zone', 'Bed, bedside table: lamp, book, water, phone charger only.'), ('Dressing zone', 'Wardrobe and drawers — everyday clothes at easy reach.'), ('Laundry zone', 'A hamper with a lid, ideally with two compartments.'), ('Storage zone', 'Under-bed boxes for off-season clothing or spare bedding.'), ('Personal zone', 'A small tray for jewellery, watches and keys.')],
   steps=['Clear the bedside tables completely, then return only daily essentials.', 'Sort clothing into keep, donate, repair and discard piles.', 'Hang clothes by type, then by colour.', 'Fold drawer items upright so everything is visible.', 'Label under-bed boxes clearly.'],
   daily=['Make the bed', 'Clothes into hamper or put away', 'Clear bedside table', 'Open curtains / air the room', 'Nothing left on the floor'],
   weekly=['Change bed linen', 'Vacuum floor and under bed', 'Dust surfaces and lamps', 'Return stray items', 'Empty waste basket'],
   monthly=['Rotate or flip the mattress (if recommended by the maker)', 'Wash pillows/duvet per care label', 'Declutter one drawer', 'Wipe skirting and door frames', 'Check wardrobe for repairs']),
 'Bathrooms': dict(photo='kitchen5', intro='Bathrooms stay fresh with quick daily wipe-downs and a short weekly clean. Store products in clear containers or caddies so counters can be wiped in seconds.',
   zones=[('Sink zone', 'Toothbrushes, hand soap, daily skincare only.'), ('Shower zone', 'One caddy: shampoo, conditioner, body wash, razor.'), ('Storage zone', 'Spare toiletries, grouped by category in labelled bins.'), ('Linen zone', 'Towels and bath mats, folded and stacked.'), ('Cleaning zone', 'A small caddy with bathroom cleaner, cloths and brush (out of reach of children).')],
   steps=['Empty the cabinet and drawers, checking expiry dates on products.', 'Discard expired items safely (follow local guidance for medicines).', 'Group remaining items by category.', 'Use clear bins so you can see when supplies run low.', 'Keep counters clear except for daily essentials.'],
   daily=['Wipe sink and taps', 'Squeegee or wipe shower glass', 'Hang towels to dry', 'Clear counter', 'Quick toilet check'],
   weekly=['Clean toilet inside and out', 'Scrub shower/bath', 'Clean mirror', 'Mop floor', 'Replace hand towels'],
   monthly=['Wash bath mats and shower curtain', 'Clean grout and seals', 'Clear drains of hair', 'Check product expiry dates', 'Wipe extractor fan cover']),
 'Laundry Area': dict(photo='closet5', intro='A good laundry area is simple: sort, wash, dry, fold, return. Keep detergents together, keep a home for odd socks and items needing repair, and never let clean laundry pile up unfolded.',
   zones=[('Sorting zone', 'Two or three baskets: lights, darks, delicates/towels.'), ('Washing zone', 'Detergent, stain remover, fabric conditioner on one shelf.'), ('Drying zone', 'Airer, hangers, pegs.'), ('Folding zone', 'A clear surface for folding immediately.'), ('Repairs zone', 'A small box for items needing mending or missing buttons.')],
   steps=['Remove anything that does not belong in the laundry area.', 'Combine half-used bottles of the same product (only identical products).', 'Store products upright on one shelf, heaviest on the bottom.', 'Set up labelled sorting baskets.', 'Add a hook or rail for hanging clothes straight from the dryer.'],
   daily=['Move a load along (wash → dry → fold)', 'Wipe detergent spills', 'Empty pockets before washing', 'Return folded items', 'Leave washer door open to air'],
   weekly=['Clean lint filter', 'Wipe washer seal', 'Wash towels and bedding', 'Check repairs box', 'Sweep floor'],
   monthly=['Run a washer cleaning cycle (per manufacturer)', 'Clean detergent drawer', 'Check hoses for wear (visual only)', 'Restock supplies', 'Declutter odd-sock basket']),
 'Storage Spaces': dict(photo='closet3', intro='Storage spaces — cupboards, closets, lofts, sheds and under-stairs — fill up silently. The rule: store only what you will actually use or truly want to keep, and label everything.',
   zones=[('Everyday access', 'Items used weekly: front and centre.'), ('Occasional access', 'Items used a few times a year: higher shelves or labelled boxes.'), ('Long-term storage', 'Keepsakes and documents: sealed, labelled, off the floor.'), ('Tools & DIY', 'Grouped by task, with a basic kit easy to grab.'), ('Outgoing', 'A box for items to donate, sell or return.')],
   steps=['Choose one storage space and a time limit (30–60 minutes).', 'Take everything out and group similar items together.', 'Decide: keep, donate, sell, recycle or discard.', 'Use matching, clearly labelled containers for what you keep.', 'Write a simple inventory and tape it inside the door.'],
   daily=['Return borrowed items to storage', 'Keep walkways clear', 'Close boxes and lids', 'Put the outgoing box by the door when full', 'No new items without a home'],
   weekly=['Tidy one shelf', 'Take the outgoing box to its destination', 'Check for damp or pests', 'Re-label anything unclear', 'Sweep the floor'],
   monthly=['Review the inventory list', 'Rotate stored food/water if applicable', 'Check holiday-neutral decor and keepsake boxes', 'Clear one corner completely', 'Check smoke-alarm battery reminders']),
 'Home Office': dict(photo='free4', intro='A clear desk makes focused work easier. Separate active work from storage, give paper a strict flow (in → action → file → out), and tame cables once rather than every day.',
   zones=[('Work zone', 'Laptop/monitor, notebook, one pen pot — nothing else.'), ('Paper zone', 'In-tray, action folder, filing box.'), ('Supplies zone', 'One drawer for stationery, sorted with dividers.'), ('Tech zone', 'Chargers and cables labelled and routed.'), ('Reference zone', 'Books and binders on a shelf within reach.')],
   steps=['Clear the desk completely and wipe it.', 'Return only the items you use daily.', 'Sort all papers into action, file, shred or recycle.', 'Label cables and bundle them with ties.', 'Set up a simple filing system with broad categories.'],
   daily=['Clear desk at the end of the day', 'Process in-tray', 'Charge devices', 'Write tomorrow\'s top three tasks', 'Empty mugs and glasses'],
   weekly=['File or shred papers', 'Wipe keyboard, mouse and screen', 'Empty waste bin', 'Restock printer paper', 'Back up important files'],
   monthly=['Declutter supplies drawer', 'Delete or archive old digital files', 'Dust shelves and books', 'Review subscriptions in use', 'Check chair and lighting setup']),
}

RESET = [('Kitchen counters cleared and wiped', '3 min'), ('Dishes washed or dishwasher loaded/started', '3 min'), ('Sink rinsed and dish cloth hung to dry', '1 min'),
         ('Living room: cushions, throws and remotes reset', '2 min'), ('Drop-zone tray emptied — items returned to their rooms', '2 min'),
         ('Shoes, bags and coats put away at the entrance', '1 min'), ('Quick sweep or vacuum of the busiest floor', '2 min'),
         ('Laundry moved one step forward', '1 min'), ('Tomorrow prepared: bags, keys, lunch notes', '1 min'), ('Bins checked — emptied if full', '1 min')]
MORNING = [('Open curtains and air the bedroom', '1 min'), ('Make the bed', '2 min'), ('Unload the dishwasher or drying rack', '4 min'), ('Start a laundry load if needed', '2 min'),
           ('Wipe the bathroom sink after use', '1 min'), ('Check the day\'s calendar and meal plan', '2 min'), ('Take out anything defrosting for dinner', '1 min'), ('Quick tidy of the breakfast area', '3 min')]
EVENING = [('Complete the 15-minute reset', '15 min'), ('Set the dishwasher running', '1 min'), ('Lay out clothes for tomorrow', '2 min'), ('Charge phones and devices in one place', '1 min'),
           ('Lock doors and switch off lights/appliances', '2 min'), ('Clear the bedside table', '1 min'), ('Glance at tomorrow\'s plan', '2 min'), ('Five-minute bedroom tidy', '5 min')]
WEEKLY = {
 'Monday — Kitchen': ['Wipe cupboard fronts and handles', 'Clean microwave', 'Clear fridge of old leftovers', 'Mop kitchen floor'],
 'Tuesday — Bathrooms': ['Clean toilets', 'Scrub showers and baths', 'Clean mirrors and taps', 'Mop floors and replace towels'],
 'Wednesday — Living Areas': ['Dust surfaces and electronics', 'Vacuum floors and sofa', 'Wipe light switches and door handles', 'Water plants'],
 'Thursday — Bedrooms': ['Change bed linen', 'Vacuum bedrooms', 'Dust bedside tables and lamps', 'Return stray items'],
 'Friday — Floors & Entrances': ['Vacuum stairs and hallway', 'Shake out door mats', 'Wipe front door and entrance', 'Clean inside the car / bags (optional)'],
 'Saturday — Laundry & Linens': ['Wash towels and bedding', 'Fold and put away all laundry', 'Check the repairs box', 'Wash cleaning cloths'],
 'Sunday — Plan & Reset': ['Weekly household review', 'Plan meals and shopping list', 'Restock supplies', 'Take out recycling'],
}
DEEP = {
 'Kitchen': ['Clean inside fridge and freezer drawers', 'Clean oven and hob (manufacturer-approved products only)', 'Descale kettle and coffee machine', 'Wipe inside cupboards', 'Clean extractor filter (per manual)', 'Wash bins'],
 'Bathrooms': ['Clean grout and silicone seals', 'Wash shower curtain and bath mats', 'Clear drains of hair', 'Wipe extractor fan cover', 'Check and discard expired products'],
 'Living & Bedrooms': ['Vacuum under furniture and sofa cushions', 'Wash cushion covers and throws', 'Dust skirting boards and door frames', 'Clean windows and sills', 'Vacuum mattresses'],
 'Whole Home': ['Wipe light switches, sockets (dry cloth) and handles', 'Dust ceiling corners and light fittings', 'Wash internal windows', 'Test smoke and CO alarms', 'Declutter one storage space'],
}
MAINT = [
 ('Monthly', ['Test smoke and carbon monoxide alarms', 'Clean extractor/range-hood filter or check per manual', 'Run washing machine cleaning cycle', 'Check under sinks for drips (visual)', 'Clean dishwasher filter']),
 ('Every 3 months', ['Vacuum fridge vents/coils (if accessible, unplugged, per manual)', 'Flush or descale showerheads', 'Check fire extinguisher pressure gauge', 'Inspect window and door seals for draughts', 'Deep-clean bins']),
 ('Every 6 months', ['Replace or wash HVAC/air filters (per manufacturer)', 'Test GFCI/RCD trip buttons where fitted', 'Clean behind and under large appliances', 'Check gutters from the ground for blockages', 'Review emergency supplies']),
 ('Every 12 months', ['Book a qualified boiler/furnace/heating service', 'Have chimneys/flues inspected by a professional', 'Check roof from the ground for missing tiles/shingles', 'Replace smoke-alarm batteries (non-sealed units)', 'Review home insurance and inventory']),
]
CHALLENGE = [
 ('Entrance', 'Clear the entrance: shoes, coats, bags — keep only what is used this week', 15), ('Kitchen', 'Clear and wipe every counter; leave out only daily appliances', 15),
 ('Kitchen', 'Empty and reorganise the cutlery and utensil drawers', 15), ('Kitchen', 'Clear out the fridge, wipe shelves, discard expired food', 20), ('Kitchen', 'Sort food containers — match lids, recycle orphans', 15),
 ('Living', 'Living room surfaces: keep three decor items per surface', 15), ('Living', 'Corral remotes, chargers and cables into one box', 10), ('Bathroom', 'Empty the bathroom cabinet, check expiry dates', 20),
 ('Bathroom', 'Set up a shower caddy and clear the bath edge', 10), ('Bedroom', 'Clear both bedside tables and return only essentials', 10), ('Bedroom', 'Wardrobe edit: remove 10 items you no longer wear', 20),
 ('Bedroom', 'Refold one drawer using upright folding', 15), ('Laundry', 'Clear the laundry area and set up sorting baskets', 20), ('Whole home', 'Laundry catch-up: wash, fold and put away every item', 30),
 ('Paper', 'Sort the paper pile: action, file, shred, recycle', 20), ('Office', 'Clear the desk and set up an in-tray', 15), ('Storage', 'Under-sink cupboards: group cleaning products, discard empties', 15),
 ('Storage', 'Linen cupboard: keep two sets of bedding per bed', 15), ('Kitchen', 'Pantry or food cupboard: group by category, note low items', 20), ('Whole home', 'Create a donation box and fill it with 15 items', 15),
 ('Living', 'Vacuum under sofa cushions and furniture', 15), ('Bathroom', 'Deep-clean the shower and grout', 20), ('Kitchen', 'Clean the microwave, kettle and toaster', 15),
 ('Entrance', 'Set up a drop zone: tray for keys, hooks for bags', 10), ('Storage', 'Tackle one cupboard you avoid — set a 20-minute timer', 20), ('Whole home', 'Wipe all door handles and light switches', 10),
 ('Digital', 'Clear phone photos and downloads for 15 minutes', 15), ('Whole home', 'Deliver donation box and recycling', 20), ('Whole home', 'Assign the weekly responsibility chart with your household', 15),
 ('Review', 'Walk every room, celebrate progress and plan maintenance', 20)]
SUPPLIES = [('Toilet paper', 'Bathroom', 'Linen cupboard', '6 rolls'), ('Paper towels', 'Kitchen', 'Pantry', '2 rolls'), ('Bin bags', 'Kitchen', 'Under sink', '1 roll'), ('Dish soap', 'Kitchen', 'Under sink', '1 bottle'),
            ('Dishwasher tablets', 'Kitchen', 'Under sink', '10'), ('Laundry detergent', 'Laundry', 'Laundry shelf', '1 bottle'), ('Hand soap', 'Bathroom', 'Bathroom cabinet', '2'), ('Light bulbs', 'Household', 'Storage cupboard', '2 of each type'),
            ('Batteries AA/AAA', 'Household', 'Kitchen drawer', '4 of each'), ('Tissues', 'Household', 'Linen cupboard', '2 boxes'), ('Sponges & cloths', 'Cleaning', 'Under sink', '3'), ('Toothpaste', 'Bathroom', 'Bathroom cabinet', '1 spare')]
CLEANING = ['All-purpose cleaner', 'Glass / mirror cleaner', 'Bathroom cleaner', 'Toilet cleaner', 'Floor cleaner', 'Dish soap', 'Dishwasher tablets', 'Laundry detergent', 'Stain remover', 'Microfibre cloths', 'Scrub brush', 'Rubber gloves', 'Mop head / pads', 'Vacuum bags or filters', 'Descaler', 'Bin bags']
APPLIANCES = [['Dishwasher', 'Clean filter', 'Monthly', '03/02', '03/03'], ['Washing machine', 'Cleaning cycle + seal wipe', 'Monthly', '28/01', '28/02'], ['Fridge-freezer', 'Vacuum vents (unplugged)', '3 months', '15/12', '15/03'],
              ['Range hood', 'Wash grease filter', 'Monthly', '10/02', '10/03'], ['Vacuum cleaner', 'Empty bin, wash filter', '2 weeks', '20/02', '06/03'], ['Smoke alarms', 'Test button', 'Monthly', '01/02', '01/03'],
              ['Heating system', 'Professional service', '12 months', 'Oct', 'Oct']]


def room_page(d, name, r):
    d.page(name, [
        Cols([Lead(r['intro']), KV([[z, t] for z, t in r['zones']], head=['Zone', 'What lives here'], widths=[1, 2.6], small=True)],
             [Photo(r['photo'], h='2.35in'), Box('Organise it in five steps', [Prose('\n'.join(f'{i+1}. {s}' for i, s in enumerate(r['steps'])), size='8.6pt')], tone='soft')], widths=[1.25, 1]),
        Cols([Checklist(r['daily'], title='Daily', compact=True)], [Checklist(r['weekly'], title='Weekly', compact=True)], [Checklist(r['monthly'], title='Monthly', compact=True)]),
        Lines(label='My notes for this room', fill=True),
    ], sub='Zones, a five-step organising method, and the routine that keeps it that way.', kicker='Room-by-Room Guide')


def workbook():
    d = Doc(P.info, NAME, T, short='The Home Reset System')
    d.cover('The Ultimate *Home Reset* System', 'A complete household organisation workbook: daily resets, weekly schedules, room-by-room guides, inventories, maintenance and a 30-day challenge.',
            photo='living4', kicker='Home Management Workbook', badge='51 pages + tracker', note='Routines · Schedules · Room guides · Inventories · 30-day challenge')
    d.page('Welcome home', [
        Cols([Lead('This workbook replaces the mental load of “what needs doing?” with a simple rhythm you can follow on autopilot.'),
              Prose("""You do not need a free weekend, a perfect house or a new set of storage boxes to start. You need a short list of the right things, done in the right order, often enough that mess never gets the upper hand.

The **Home Reset System** is built around four rhythms:

- **Daily** — a 15-minute evening reset plus short morning and evening routines.
- **Weekly** — one focus area per day, so no single day is overwhelming.
- **Monthly** — deeper cleaning and maintenance, spread out and scheduled.
- **As needed** — room-by-room organising, inventories and a 30-day reset challenge.

Every page is practical and fully usable. Where it helps, you will find **completed examples** written in blue handwriting showing exactly how a real household might fill it in. Use the examples as a guide, then make the blank pages your own.""")],
             [Photo('living2', h='3.6in'), Callout('Start with the 15-minute daily reset for one week before adding anything else. Small wins build the habit.', 'Start small')], widths=[1.3, 1]),
    ], kicker='Introduction')
    d.toc()
    d.page('How to use this system', [
        Steps([('Take your home snapshot', 'Rate each room on page 5 so you know where to focus first and can measure progress later.'),
               ('Install the daily reset', 'Print the 15-minute reset checklist and do it every evening for seven days.'),
               ('Add the weekly schedule', 'One focus area per day. Adjust days to suit your work pattern.'),
               ('Share the load', 'Fill in the household responsibility chart with everyone who lives with you.'),
               ('Schedule the deeper work', 'Use the monthly deep-clean list and maintenance calendar so nothing is forgotten.'),
               ('Organise room by room', 'When you have energy for bigger projects, follow the room guides one zone at a time.'),
               ('Review every week', 'Ten minutes on Sunday: what worked, what slipped, what to change.')], cols=1),
        Box('Which pages to print', [KV([['Print once', 'Room guides, deep-clean checklist, maintenance calendar, challenge calendar'],
                                         ['Print weekly', 'Daily reset tracker, weekly planner, laundry schedule, weekly review'],
                                         ['Print as needed', 'Inventories, appliance tracker, room project planner, notes']], widths=[1, 3])], tone='soft'),
        Callout('Prefer typing? The **Editable Checklists** Word files and the **Household Tracker** spreadsheet in your download cover the same system digitally.', 'Digital option'),
    ], kicker='Introduction')
    d.page('Home snapshot — where are you starting?', [
        Prose('Rate how each area feels today: **1 = overwhelming**, **5 = calm and under control**. Repeat after the 30-day challenge to see your progress.'),
        Table(['Area', ('Today (1–5)', 0.8), ('Biggest problem', 2), ('After 30 days (1–5)', 0.9), ('Priority', 0.6)], rows=0,
              data=[[a, '', '', '', ''] for a in ['Kitchen', 'Living room', 'Bedrooms', 'Bathrooms', 'Laundry area', 'Entrance / hallway', 'Storage spaces', 'Home office', 'Paperwork', 'Outdoor / garage']], first_col_bold=True, rowh='0.42in'),
        Cols([Lines(5, 'What would a “reset” home feel like for you?')], [Lines(5, 'Three things that would make the biggest difference')]),
        Fields(['Date of snapshot', 'Household members', 'Best time of day for chores', 'Minutes available on weekdays'], cols=2),
    ], kicker='Introduction')

    # ---- Daily
    d.divider('The Daily Rhythm', 'A 15-minute evening reset plus simple morning and evening routines — the foundation of a home that stays under control.', photo='kitchen1')
    d.page('The Daily 15-Minute Reset', [
        Lead('Do these ten steps every evening, in this order. Set a 15-minute timer and stop when it rings — consistency beats perfection.'),
        Table(['', ('Reset step', 5), ('Time', 0.8), ('Done', 0.6)], rows=0, data=[[str(i + 1), t, m, ''] for i, (t, m) in enumerate(RESET)], check_cols={3}, rowh='0.42in', first_col_bold=True),
        Cols([Callout('Put on music or a podcast and work top-to-bottom, left-to-right through each room. Ask everyone at home to join for the same 15 minutes — many hands make it a five-minute job.', 'Make it easy')],
             [Callout('Skipped a day? Just do tonight\'s reset. Never try to “catch up” two days at once.', 'Missed a day')]),
    ])
    d.page('Morning & evening routines', [
        Cols([Box('Morning routine · 15 minutes', [Table([('Step', 4), ('Time', 1), ('✓', 0.6)], rows=0, data=[[t, m, ''] for t, m in MORNING], check_cols={2}, rowh='0.36in')], tone='soft')],
             [Box('Evening routine · 30 minutes', [Table([('Step', 4), ('Time', 1), ('✓', 0.6)], rows=0, data=[[t, m, ''] for t, m in EVENING], check_cols={2}, rowh='0.36in')], tone='soft')]),
        Heading('Customise your routines'),
        Cols([Table(['My morning additions', ('Time', 0.4)], rows=6, rowh='0.33in')], [Table(['My evening additions', ('Time', 0.4)], rows=6, rowh='0.33in')]),
        Callout('Attach each routine to something you already do — the morning routine starts when the kettle goes on; the evening routine starts straight after dinner.', 'Habit anchor'),
    ])
    d.page('Daily reset tracker', [
        Prose('Tick a dot each day you complete each routine. Aim for a streak, not perfection. One tracker = one month.'),
        Fields(['Month', 'My goal (days per week)'], cols=2),
        Habit(['15-minute reset', 'Morning routine', 'Evening routine', 'Dishes done', 'Laundry moved on', 'Bed made', 'Floors quick-swept', 'Bins checked', 'Drop zone cleared', 'Tomorrow prepared', 'Own habit:', 'Own habit:'], days=31, fill=True),
        Cols([Lines(3, 'What helped this month?')], [Lines(3, 'What will I change next month?')]),
    ])
    d.page('Completed example — daily reset week', [
        Callout('This is how the Patel household (two adults, two children) used the reset during their first week. Notice the honest notes — that is how the system improves.', 'Example', 'example'),
        Table(['Day', ('Reset done?', 0.8), ('Minutes', 0.7), ('Who helped', 1.4), ('What slowed us down', 2.6)], rows=0, example=True, first_col_bold=True, rowh='0.44in',
              data=[['Mon', '✓', '18', 'Alex, Mia', 'Dishes from the weekend still in the sink'], ['Tue', '✓', '14', 'Alex, Jordan', 'Smooth — timer helped'], ['Wed', '', '—', '—', 'Late dinner, skipped. Did tomorrow instead.'],
                    ['Thu', '✓', '15', 'Everyone', 'Leo did the shoes — loved the timer'], ['Fri', '✓', '12', 'Jordan', 'Quick — counters already clear'], ['Sat', '✓', '20', 'Alex, Leo', 'Toys everywhere after friends came'], ['Sun', '✓', '15', 'Everyone', 'Did reset + weekly review together']]),
        Cols([Box('Their weekly notes', [Lines(4, text='Doing the reset straight after dinner works best.\nKids help more when it is a race against the timer.\nNeed a basket for toys in the living room.')])],
             [Box('Their changes for next week', [Lines(4, text='Move laundry step to the morning routine.\nBuy one lidded toy basket.\nSunday: plan meals during the review.')])]),
    ])

    # ---- Weekly
    d.divider('The Weekly Rhythm', 'One focus area each day, a laundry system, a fair responsibility chart and a ten-minute weekly review.', photo='family3')
    d.page('Weekly cleaning schedule', [
        Prose('Each day has one focus area and four tasks — roughly 20–30 minutes. Swap days around to fit your life; the important part is that every area gets attention once a week.'),
        Checklist(groups=WEEKLY, cols=2),
        Callout('Short on time? Do only the first task of the day. You will still be ahead.', 'Busy week'),
    ])
    d.page('My weekly cleaning planner', [
        Fields(['Week of', 'Focus this week'], cols=2),
        Week(['Focus area', 'Task 1', 'Task 2', 'Task 3', 'Task 4', 'Who', 'Done?']),
        Lines(3, 'Notes'),
    ])
    d.page('Laundry sorting & washing guide', [
        Cols([KV([['Whites & lights', 'White and pale cotton, bed linen, underwear', 'Warm/hot cycle as care label allows'],
                  ['Darks', 'Jeans, black and navy items, dark towels', 'Cool cycle, inside out'],
                  ['Colours', 'Bright and mid-tone clothing', 'Cool to warm cycle'],
                  ['Towels & linens', 'Bath towels, tea towels, bedding', 'Warm/hot cycle as label allows'],
                  ['Delicates', 'Wool, silk, lace, activewear', 'Gentle/hand-wash cycle, mesh bag'],
                  ['Heavily soiled', 'Sports kit, work clothes', 'Pre-treat stains, wash separately']], head=['Pile', 'What goes in', 'Typical approach'], widths=[1, 1.6, 1.6], small=True)], [Photo('closet1', h='3in')], widths=[2.2, 1]),
        Cols([Box('Before every load', [Checklist(['Empty pockets', 'Close zips, unbutton shirts', 'Check care labels', 'Pre-treat stains', 'Do not overfill the drum'], compact=True)], tone='soft')],
             [Box('Care-label basics', [Prose('Always follow the **care label** and your **machine manual**. Temperature, spin and drying settings vary by fabric and appliance. When unsure, choose the cooler, gentler option.', size='8.6pt')], tone='soft')]),
        Heading('A simple laundry schedule'),
        KV([['Mon', 'Darks'], ['Wed', 'Colours & delicates'], ['Fri', 'Whites & lights'], ['Sat', 'Towels & bedding'], ['Daily', 'Move any load one step forward (wash → dry → fold → put away)']], widths=[0.5, 4]),
    ])
    d.page('Laundry schedule planner', [
        Prose('Plan which loads happen on which day and who folds and puts away. Tick each stage as it is completed.'),
        Table([('Day', 0.7), ('Load type', 1.4), ('Washed', 0.6), ('Dried', 0.6), ('Folded', 0.6), ('Put away', 0.7), ('Who', 1), ('Notes', 2)], rows=14, fill=True, check_cols={2, 3, 4, 5}),
    ])
    d.page('Household responsibility chart', [
        Prose('Write each household member\'s name in a column, then assign tasks. Mark **D** for daily, **W** for weekly or a tick when done. Rotate jobs monthly so nobody gets stuck with the worst ones.'),
        Table([('Task', 2.2), ('Frequency', 0.9), ('Name:', 1), ('Name:', 1), ('Name:', 1), ('Name:', 1), ('Name:', 1)], rows=0, fill=True,
              data=[[t, '', '', '', '', '', ''] for t in ['Dishes / dishwasher', 'Wipe counters', 'Take out bins', 'Recycling', 'Laundry — wash', 'Laundry — fold & put away', 'Vacuum', 'Mop', 'Bathrooms', 'Change bed linen', 'Water plants', 'Pet care', 'Grocery shopping', 'Cooking', 'Tidy living room', '', '', '']], first_col_bold=True),
    ])
    d.page('Completed example — responsibility chart', [
        Callout('A household of four with two working adults and children aged 12 and 8. Age-appropriate tasks for children build independence — younger children can match socks, set the table and water plants.', 'Example', 'example'),
        Table([('Task', 2.2), ('Frequency', 0.9)] + [(n, 1) for n in FAM], rows=0, example=True, first_col_bold=True, fill=True,
              data=[['Dishes / dishwasher', 'Daily', 'Mon/Wed', 'Tue/Thu', 'Fri', 'Sat (help)'], ['Wipe counters', 'Daily', '', '✓', '✓', ''], ['Take out bins', 'Weekly', '', '✓', '', ''], ['Recycling', 'Weekly', '', '', '', '✓'],
                    ['Laundry — wash', '3× week', '✓', '', '', ''], ['Laundry — fold & put away', '3× week', '', '', 'own', 'own + socks'], ['Vacuum', 'Weekly', '', '✓', '', ''], ['Bathrooms', 'Weekly', '✓', '', '', ''],
                    ['Change bed linen', 'Weekly', 'adults', 'adults', 'own bed', 'with help'], ['Water plants', 'Weekly', '', '', '', '✓'], ['Pet care (cat)', 'Daily', '', '', 'feed AM', 'feed PM'], ['Grocery shopping', 'Weekly', '✓', '', 'list', ''],
                    ['Cooking', 'Daily', 'Mon–Thu', 'Fri–Sun', 'helps Sat', ''], ['Tidy living room', 'Daily', '', '', '✓', '✓']]),
    ])
    d.page('Weekly household review', [
        Prose('Ten minutes, once a week — ideally the same day and time. This is where the system adjusts to real life.'),
        Fields(['Week of', 'Overall feeling (1–5)'], cols=2),
        Cols([Box('What went well?', [Lines(4, fill=True)], fill=True)], [Box('What slipped?', [Lines(4, fill=True)], fill=True)], fill=True),
        Cols([Checklist(['Daily reset done 5+ days', 'Weekly tasks completed', 'Laundry caught up', 'Supplies checked', 'Bins and recycling out', 'Next week\'s calendar checked', 'Meals and shopping planned', 'Responsibilities agreed'], title='This week', compact=True)],
             [Box('Next week', [Fields(['Top priority', 'Extra task', 'Who needs help?', 'Reward / treat'], cols=1)], tone='soft')]),
    ])
    d.page('Completed example — weekly review', [
        Callout('Jordan\'s Sunday review after week two of the system.', 'Example', 'example'),
        Fields([('Week of', 'Week 2'), ('Overall feeling (1–5)', '4 — much calmer')], cols=2, example=True),
        Cols([Box('What went well?', [Lines(6, text='Reset done 6 of 7 nights.\nKitchen stays clear now — huge difference.\nMia took over wiping counters without reminders.\nLaundry finally caught up on Saturday.')])],
             [Box('What slipped?', [Lines(6, text='Bathrooms skipped Tuesday (late meeting).\nPaper pile on the hall table is growing.\nForgot to buy dishwasher tablets.')])]),
        Cols([Checklist(['Daily reset done 5+ days', 'Weekly tasks completed', 'Laundry caught up', 'Supplies checked', 'Bins and recycling out', 'Next week\'s calendar checked', 'Meals and shopping planned', 'Responsibilities agreed'], title='This week', compact=True,
                        example=['Daily reset done 5+ days', 'Laundry caught up', 'Bins and recycling out', 'Meals and shopping planned', 'Responsibilities agreed'])],
             [Box('Next week', [Fields([('Top priority', 'Sort the paper pile (Day 15 task)'), ('Extra task', 'Bathrooms on Wednesday'), ('Who needs help?', 'Leo with bedroom tidy'), ('Reward / treat', 'Pizza & film night')], cols=1, example=True)], tone='soft')]),
    ])

    # ---- Monthly & maintenance
    d.divider('Deep Cleaning & Maintenance', 'The jobs that only need doing occasionally — scheduled so they never pile up or get forgotten.', photo='kitchen4')
    d.page('Monthly deep-cleaning checklist', [
        Prose('Spread these across the month — one area per weekend, or one task per day. Always follow product labels and appliance manuals, and ventilate rooms while cleaning.'),
        Checklist(groups=DEEP, cols=2),
        Callout('Never mix cleaning products (especially bleach with ammonia or acids). Store all products out of reach of children and pets.', 'Safety'),
    ])
    d.page('Deep-clean tracker — 12 months', [
        Prose('Write the month name at the top of each column (start whenever you like). Tick each task when done.'),
        Table([('Task', 2.6)] + [(f'M{i}', 0.5) for i in range(1, 13)], rows=0, fill=True, small=True, first_col_bold=False,
              data=[[t] + [''] * 12 for g in DEEP.values() for t in g]),
    ])
    d.page('Home maintenance calendar', [
        Prose('General, safe maintenance tasks for most homes. Anything involving gas, electrics beyond a test button, roofs, ladders or structural work should be done by a **qualified professional**.'),
        Cols(*[[Box(f, [Checklist(items, compact=True)], tone='soft')] for f, items in MAINT[:2]]),
        Cols(*[[Box(f, [Checklist(items, compact=True)], tone='soft')] for f, items in MAINT[2:]]),
        Callout('Always check your appliance manuals — manufacturers\' schedules take priority over general guidance.', 'Note'),
    ])
    d.page('Maintenance planner', [
        Prose('Write in the month you plan to do each recurring job, then record the date it was actually done.'),
        Table([('Task', 2.2), ('Frequency', 0.9), ('Planned month(s)', 1.3), ('Last done', 0.9), ('Next due', 0.9), ('Done by', 0.9)], rows=0, fill=True,
              data=[[t, f, '', '', '', ''] for f, items in MAINT for t in items]),
    ])
    d.page('Appliance & equipment maintenance tracker', [
        Prose('Record each appliance\'s regular care task. Your manual lists the recommended frequency.'),
        Table([('Appliance / equipment', 1.6), ('Brand & model', 1.3), ('Care task', 1.6), ('Frequency', 0.8), ('Last done', 0.8), ('Next due', 0.8), ('Notes', 1.2)], rows=16, fill=True),
    ])
    d.page('Completed example — appliance tracker', [
        Callout('How one household tracks routine appliance care. Dates are written day/month so the page can be reused.', 'Example', 'example'),
        Table([('Appliance', 1.4), ('Care task', 2), ('Frequency', 0.9), ('Last done', 0.8), ('Next due', 0.8)], rows=0, example=True, first_col_bold=True, rowh='0.5in', data=APPLIANCES),
        Lines(4, 'Their notes', text='Washing machine smelled musty — cleaning cycle + leaving door open fixed it.\nHeating service booked with a registered engineer every October.'),
    ])

    # ---- Rooms
    d.divider('Room-by-Room Guides', 'Seven practical guides with zones, a five-step organising method and daily, weekly and monthly checklists for each space.', photo='living5')
    for name, r in ROOMS.items():
        room_page(d, name, r)
    d.page('Room project planner', [
        Prose('Use one copy per organising project. Break big rooms into small zones and schedule them over several sessions.'),
        Fields(['Room', 'Start date', 'Target finish', 'Time per session'], cols=2),
        Table([('Zone / area', 1.6), ('What needs doing', 2.4), ('Supplies needed', 1.4), ('Session date', 0.9), ('Done', 0.5)], rows=8, check_cols={4}),
        Cols([Box('Keep / donate / sell / discard', [Table(['Keep', 'Donate', 'Sell', 'Discard'], rows=6, fill=True)], fill=True)], [Box('Progress notes', [Lines(fill=True)], fill=True)], fill=True),
    ])

    # ---- Supplies
    d.divider('Supplies & Inventories', 'Know what you have, where it lives and when to restock — no more emergency shop for toilet paper.', photo='pantry4')
    d.page('Household supplies inventory', [
        Prose('List the everyday supplies you never want to run out of. Set a **minimum** — when you reach it, add the item to your restock list.'),
        Table([('Item', 1.8), ('Category', 1), ('Storage location', 1.3), ('Minimum', 0.8), ('In stock', 0.8), ('Restock?', 0.7)], rows=22, fill=True, check_cols={5}),
    ])
    d.page('Cleaning products inventory & restock checklist', [
        Table([('Product', 1.8), ('Brand / type', 1.3), ('Where stored', 1.2), ('Full', 0.5), ('Half', 0.5), ('Low', 0.5), ('Restock', 0.6)], rows=0, fill=True, check_cols={3, 4, 5, 6},
              data=[[p, '', '', '', '', '', ''] for p in CLEANING]),
        Callout('Keep products in their original, labelled containers. Never decant cleaners into food or drink bottles.', 'Safety'),
    ])
    d.page('Restock shopping list', [
        Cols([Table([('Kitchen & food storage', 3), ('Qty', 0.6), ('✓', 0.4)], rows=12, check_cols={2}, rowh='0.3in'), Table([('Bathroom & personal', 3), ('Qty', 0.6), ('✓', 0.4)], rows=10, check_cols={2}, rowh='0.3in')],
             [Table([('Cleaning & laundry', 3), ('Qty', 0.6), ('✓', 0.4)], rows=12, check_cols={2}, rowh='0.3in'), Table([('Household & other', 3), ('Qty', 0.6), ('✓', 0.4)], rows=10, check_cols={2}, rowh='0.3in')]),
        Fields(['Store / website', 'Budget'], cols=2),
    ])
    d.page('Completed example — supplies inventory', [
        Callout('A starting inventory for a family home. Items at or below the minimum are ticked for restocking.', 'Example', 'example'),
        Table([('Item', 1.6), ('Category', 1), ('Location', 1.3), ('Minimum', 1), ('In stock', 0.8), ('Restock?', 0.7)], rows=0, example=True, first_col_bold=True, fill=True,
              data=[[a, b, c, m, s, '✓' if k in (2, 4, 8, 10) else ''] for k, ((a, b, c, m), s) in enumerate(zip(SUPPLIES, ['12 rolls', '3 rolls', '1 roll', '2 bottles', '6', '1 bottle', '3', '4', '2 AA, 0 AAA', '3 boxes', '2', '2']))]),
    ])

    # ---- Challenge
    d.divider('The 30-Day Home Reset Challenge', 'Thirty short, specific missions — most take 15–20 minutes. By day 30 every area of your home will have had a reset.', photo='living6')
    d.page('Your 30-day challenge calendar', [
        Prose('Do one mission a day, in any order that suits you. Tick the box when done. Missed one? Simply continue — the challenge is about momentum.'),
        Calendar(30, tasks=[f'**{a}** · {t} ({m} min)' for a, t, m in CHALLENGE], cols=5),
    ])
    for part in range(3):
        rows = CHALLENGE[part * 10:(part + 1) * 10]
        d.page(f'Daily missions — days {part*10+1}–{part*10+10}', [
            Table([('Day', 0.45), ('Area', 0.9), ('Mission', 3.6), ('Mins', 0.5), ('Done', 0.5), ('Notes / how it went', 2)], rows=0, fill=True, first_col_bold=True, check_cols={4},
                  data=[[str(part * 10 + i + 1), a, t, str(m), '', ''] for i, (a, t, m) in enumerate(rows)]),
            Callout(['Begin with the areas you see every day — quick visible wins keep motivation high.', 'Halfway point: notice which daily habits are starting to stick.', 'Finish strong: the last missions lock in the routines that keep your home reset.'][part], ['Week 1–2', 'Week 2–3', 'Final stretch'][part]),
        ])
    d.page('Challenge reflection', [
        Cols([Box('Before (day 1)', [Lines(6, fill=True)], fill=True)], [Box('After (day 30)', [Lines(6, fill=True)], fill=True)], fill=True),
        Table([('Area', 1.4), ('Score day 1', 0.8), ('Score day 30', 0.8), ('Habit I will keep', 2.4)], rows=0, rowh='0.36in',
              data=[[a, '', '', ''] for a in ['Kitchen', 'Living room', 'Bedrooms', 'Bathrooms', 'Laundry', 'Storage', 'Office / paper']], first_col_bold=True),
        Lines(3, 'My biggest win'),
    ], kicker='The 30-Day Challenge')
    d.certificate('Home Reset Complete', 'This certifies that', 'completed all 30 missions of the Home Reset Challenge and created a calmer, more organised home.', sign=('Signature', 'Date completed'))

    # ---- Extras
    d.divider('Toolkit & Notes', 'A cleaning caddy list, a guide to getting back on track, and space for your own notes.')
    d.page('Cleaning caddy & surface guide', [
        Cols([Box('Build a cleaning caddy', [Checklist(['All-purpose spray', 'Glass cleaner', 'Microfibre cloths (4+)', 'Scrub brush', 'Old toothbrush for corners', 'Rubber gloves', 'Small dustpan & brush', 'Bin bags', 'Sponge', 'Squeegee'], compact=True)], tone='soft')],
             [KV([['Glass & mirrors', 'Glass cleaner or water + microfibre; buff dry'], ['Laminate counters', 'Mild all-purpose cleaner, soft cloth'], ['Stone counters', 'Check maker\'s guidance — avoid acidic cleaners on natural stone'], ['Wood furniture', 'Dry or lightly damp cloth; follow finish guidance'], ['Stainless steel', 'Damp microfibre, wipe with the grain, dry'], ['Tiles & grout', 'Bathroom cleaner and brush; rinse well'], ['Upholstery', 'Vacuum; spot-clean per care code']], head=['Surface', 'Gentle general approach'], widths=[1, 2], small=True)], widths=[1, 1.6]),
        Callout('When unsure, test any cleaner on a small hidden area first and always follow the manufacturer\'s instructions for your surface or appliance.', 'Test first'),
        Box('Getting back on track after a busy patch', [Prose("""1. **Forgive the gap.** Life happens — the system is designed to restart in one evening.
2. **Do one 15-minute reset tonight** — nothing else.
3. **Tomorrow, do today\'s weekly-schedule task only.** Skip the backlog.
4. **At the weekend, pick the one area that bothers you most** and give it a 30-minute session.
5. **Hold a weekly review** and adjust anything that was not realistic.""", size='9pt')]),
    ])
    for i in range(2):
        d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


# ----------------------------------------------------------------------------
def spreadsheet(sample, path):
    x = XL(accent='#9C6B53', soft='#F2EBE1', ink='#2E2925', accent2='#7C8A6E')
    x.instructions('Household Tracker', 'The digital companion to The Ultimate Home Reset System. Track chores, responsibilities, supplies, maintenance, appliances and the 30-day challenge in one place.', [
        ('How to use', ['1. Go to the Settings tab and type your household members, rooms and supply categories — every drop-down list updates automatically.',
                        '2. Chores: list recurring chores, choose who does them and tick the Done column each week. Clear the Done column every Sunday (select the column, press Delete).',
                        '3. Supplies: enter how many of each item you have and your minimum. Status changes to RESTOCK automatically and the row turns amber.',
                        '4. Maintenance: enter the last date each task was done and how often (in months). The next due date and status are calculated for you; overdue tasks turn red, tasks due within 30 days turn amber.',
                        '5. Appliances: record purchase date and warranty length; the sheet works out when each warranty ends.',
                        '6. Challenge: tick each of the 30 missions as you complete them.',
                        '7. The Dashboard summarises everything at a glance.']),
        ('Tips', ['Dates: type them in your normal local format (e.g. 14/03/2025 or 3/14/2025) — the spreadsheet stores real dates.', 'To add more rows, insert rows above the last formatted row so formulas copy automatically, or copy a formula row down.']),
    ])
    S = x.sheet('Settings', 'Settings', 'Edit these lists — drop-downs throughout the workbook use them.', widths=[24, 24, 24, 4, 30])
    x.headers(S, 4, ['Household members', 'Rooms / areas', 'Supply categories'])
    mem = FAM if sample else ['Person 1', 'Person 2', 'Person 3', 'Person 4']
    rooms = ['Kitchen', 'Living room', 'Bedrooms', 'Bathrooms', 'Laundry', 'Entrance', 'Storage', 'Home office', 'Outdoor', 'Whole home']
    cats = ['Kitchen', 'Bathroom', 'Cleaning', 'Laundry', 'Household', 'Personal care', 'Pets', 'Other']
    for i in range(12):
        S.cell(row=5 + i, column=1, value=mem[i] if i < len(mem) else None)
        S.cell(row=5 + i, column=2, value=rooms[i] if i < len(rooms) else None)
        S.cell(row=5 + i, column=3, value=cats[i] if i < len(cats) else None)
    x.grid(S, 5, 16, 1, 3, inputs={1, 2, 3})
    x.label(S, 'E4', 'Frequencies (used in Chores)')
    for i, f in enumerate(['Daily', 'Weekly', 'Fortnightly', 'Monthly']):
        S.cell(row=5 + i, column=5, value=f)

    # Chores
    C = x.sheet('Chores', 'Weekly Chores', 'Assign recurring chores and tick them off each week.', widths=[34, 16, 14, 18, 14, 10, 30])
    x.headers(C, 4, ['Chore', 'Room / area', 'Frequency', 'Assigned to', 'Day', 'Done?', 'Notes'])
    chores = [('Dishes / dishwasher', 'Kitchen', 'Daily', 0, 'Every day', 'Yes'), ('Wipe counters', 'Kitchen', 'Daily', 1, 'Every day', 'Yes'), ('Take out bins', 'Kitchen', 'Weekly', 1, 'Thu', 'Yes'),
              ('Recycling', 'Whole home', 'Weekly', 3, 'Thu', 'No'), ('Laundry — wash', 'Laundry', 'Weekly', 0, 'Mon/Wed/Fri', 'Yes'), ('Fold & put away laundry', 'Bedrooms', 'Weekly', 2, 'Sat', 'Yes'),
              ('Vacuum', 'Whole home', 'Weekly', 1, 'Wed', 'No'), ('Clean bathrooms', 'Bathrooms', 'Weekly', 0, 'Tue', 'No'), ('Change bed linen', 'Bedrooms', 'Weekly', 0, 'Thu', 'Yes'),
              ('Water plants', 'Living room', 'Weekly', 3, 'Wed', 'Yes'), ('Mop floors', 'Kitchen', 'Weekly', 1, 'Mon', 'No'), ('Feed cat', 'Kitchen', 'Daily', 2, 'Every day', 'Yes'),
              ('Grocery shop', 'Kitchen', 'Weekly', 0, 'Sun', 'Yes'), ('Tidy living room', 'Living room', 'Daily', 3, 'Every day', 'Yes'), ('Clean microwave', 'Kitchen', 'Weekly', 2, 'Mon', 'No')]
    if sample:
        x.put(C, 5, 1, [[c, r, f, mem[m], dday, dn, None] for c, r, f, m, dday, dn in chores])
    x.grid(C, 5, 64, 1, 7, inputs={1, 2, 3, 4, 5, 6, 7})
    x.dv_list(C, 'B5:B64', formula='Settings!$B$5:$B$16')
    x.dv_list(C, 'C5:C64', formula='Settings!$E$5:$E$8')
    x.dv_list(C, 'D5:D64', formula='Settings!$A$5:$A$16')
    x.dv_list(C, 'F5:F64', ['Yes', 'No'])
    x.cf(C, 'A5:G64', 'AND($A5<>"",$F5="Yes")', 'E3EEDF')
    x.cf(C, 'A5:G64', 'AND($A5<>"",$F5="No")', 'FBEDE3')
    C.freeze_panes = 'A5'; C.auto_filter.ref = 'A4:G64'

    # Supplies
    U = x.sheet('Supplies', 'Supplies Inventory', 'Status turns to RESTOCK when stock is at or below your minimum.', widths=[28, 16, 22, 12, 12, 14, 26])
    x.headers(U, 4, ['Item', 'Category', 'Storage location', 'In stock', 'Minimum', 'Status', 'Notes'])
    sup = [('Toilet paper', 'Bathroom', 'Linen cupboard', 12, 6), ('Paper towels', 'Kitchen', 'Pantry', 1, 2), ('Bin bags', 'Kitchen', 'Under sink', 1, 1), ('Dish soap', 'Kitchen', 'Under sink', 2, 1),
           ('Dishwasher tablets', 'Kitchen', 'Under sink', 6, 10), ('Laundry detergent', 'Laundry', 'Laundry shelf', 1, 1), ('Hand soap', 'Bathroom', 'Bathroom cabinet', 3, 2), ('Light bulbs', 'Household', 'Storage', 4, 2),
           ('AA batteries', 'Household', 'Kitchen drawer', 2, 4), ('Tissues', 'Household', 'Linen cupboard', 3, 2), ('Sponges & cloths', 'Cleaning', 'Under sink', 2, 3), ('Toothpaste', 'Personal care', 'Bathroom cabinet', 2, 1),
           ('All-purpose cleaner', 'Cleaning', 'Under sink', 1, 1), ('Cat litter', 'Pets', 'Laundry', 1, 1)]
    if sample:
        x.put(U, 5, 1, [[a, b, c, d_, e] for a, b, c, d_, e in sup])
    for r in range(5, 105):
        U.cell(row=r, column=6, value=f'=IF(A{r}="","",IF(D{r}<=E{r},"RESTOCK","OK"))')
    x.grid(U, 5, 104, 1, 7, inputs={1, 2, 3, 4, 5, 7})
    x.dv_list(U, 'B5:B104', formula='Settings!$C$5:$C$16')
    x.dv_num(U, 'D5:E104')
    x.cf(U, 'A5:G104', '$F5="RESTOCK"', 'FCE8C8', '8A4B00', bold=True)
    U.freeze_panes = 'A5'; U.auto_filter.ref = 'A4:G104'

    # Maintenance
    M = x.sheet('Maintenance', 'Maintenance Schedule', 'Next due = last done + frequency. Red = overdue, amber = due within 30 days.', widths=[40, 16, 14, 14, 14, 12, 16, 24])
    x.headers(M, 4, ['Task', 'Area', 'Every (months)', 'Last done', 'Next due', 'Days left', 'Status', 'Notes'])
    import datetime as dt
    today = dt.date.today()
    mt = [('Test smoke & CO alarms', 'Whole home', 1, -20), ('Clean dishwasher filter', 'Kitchen', 1, -40), ('Washing machine cleaning cycle', 'Laundry', 1, -10), ('Wash range-hood filter', 'Kitchen', 1, -35),
          ('Descale showerheads', 'Bathrooms', 3, -80), ('Vacuum fridge vents (unplugged)', 'Kitchen', 3, -100), ('Replace HVAC / air filters', 'Whole home', 6, -150), ('Clean behind large appliances', 'Kitchen', 6, -60),
          ('Check gutters from ground', 'Outdoor', 6, -200), ('Professional heating service', 'Whole home', 12, -300), ('Chimney/flue inspection (professional)', 'Whole home', 12, -400), ('Review home insurance', 'Whole home', 12, -120)]
    if sample:
        x.put(M, 5, 1, [[a, b, c, today + dt.timedelta(days=dd)] for a, b, c, dd in mt])
    for r in range(5, 65):
        M.cell(row=r, column=5, value=f'=IF(OR(D{r}="",C{r}=""),"",EDATE(D{r},C{r}))')
        M.cell(row=r, column=6, value=f'=IF(E{r}="","",E{r}-TODAY())')
        M.cell(row=r, column=7, value=f'=IF(E{r}="","",IF(F{r}<0,"OVERDUE",IF(F{r}<=30,"DUE SOON","OK")))')
    x.grid(M, 5, 64, 1, 8, inputs={1, 2, 3, 4, 8}, fmt={4: 'dd mmm yyyy', 5: 'dd mmm yyyy', 6: '0'})
    x.dv_list(M, 'B5:B64', formula='Settings!$B$5:$B$16')
    x.dv_list(M, 'C5:C64', ['1', '2', '3', '4', '6', '12', '24'])
    x.dv_date(M, 'D5:D64')
    x.cf(M, 'A5:H64', '$G5="OVERDUE"', 'F8D7D3', '8B1E12', bold=True)
    x.cf(M, 'A5:H64', '$G5="DUE SOON"', 'FCEFD0', '7A5200')
    M.freeze_panes = 'A5'; M.auto_filter.ref = 'A4:H64'

    # Appliances
    A = x.sheet('Appliances', 'Appliance Register', 'Warranty end date is calculated from purchase date + warranty months.', widths=[24, 16, 18, 14, 12, 16, 14, 30])
    x.headers(A, 4, ['Appliance', 'Brand', 'Model', 'Purchased', 'Warranty (months)', 'Warranty ends', 'Status', 'Care notes'])
    ap = [('Dishwasher', 'Brand A', 'DW-450', -400, 24, 'Clean filter monthly'), ('Washing machine', 'Brand B', 'WM-8KG', -900, 24, 'Cleaning cycle monthly'), ('Fridge-freezer', 'Brand C', 'FF-300', -200, 24, 'Vacuum vents quarterly'),
          ('Vacuum cleaner', 'Brand D', 'V-12', -100, 24, 'Wash filter monthly'), ('Oven', 'Brand A', 'OV-60', -1500, 12, 'Clean door glass monthly'), ('Microwave', 'Brand E', 'MW-20', -30, 12, 'Wipe weekly')]
    if sample:
        x.put(A, 5, 1, [[a, b, c, today + dt.timedelta(days=d_), w, None, None, n] for a, b, c, d_, w, n in ap])
    for r in range(5, 45):
        A.cell(row=r, column=6, value=f'=IF(OR(D{r}="",E{r}=""),"",EDATE(D{r},E{r}))')
        A.cell(row=r, column=7, value=f'=IF(F{r}="","",IF(F{r}<TODAY(),"Expired",IF(F{r}-TODAY()<=60,"Ends soon","Covered")))')
    x.grid(A, 5, 44, 1, 8, inputs={1, 2, 3, 4, 5, 8}, fmt={4: 'dd mmm yyyy', 6: 'dd mmm yyyy'})
    x.dv_date(A, 'D5:D44')
    x.cf(A, 'A5:H44', '$G5="Ends soon"', 'FCEFD0')
    x.cf(A, 'A5:H44', '$G5="Expired"', 'EEEEEE', '777777')
    A.freeze_panes = 'A5'

    # Challenge
    H = x.sheet('Challenge', '30-Day Reset Challenge', 'Mark each mission Yes when complete.', widths=[8, 14, 70, 10, 10])
    x.headers(H, 4, ['Day', 'Area', 'Mission', 'Minutes', 'Done?'])
    for i, (a, t, m) in enumerate(CHALLENGE):
        x.put(H, 5 + i, 1, [[i + 1, a, t, m, ('Yes' if (sample and i < 18) else None)]])
    x.grid(H, 5, 34, 1, 5, inputs={5})
    x.dv_list(H, 'E5:E34', ['Yes', 'No'])
    x.cf(H, 'A5:E34', '$E5="Yes"', 'E3EEDF')

    # Dashboard
    D = x.sheet('Dashboard', 'Household Dashboard', 'Everything at a glance — updates automatically.', widths=[22, 14, 4, 22, 14, 4, 22, 14])
    x.kpi(D, 4, 1, 'CHORES DONE THIS WEEK', '=IFERROR(COUNTIFS(Chores!F5:F64,"Yes")/COUNTA(Chores!A5:A64),0)', '0%')
    x.kpi(D, 4, 4, 'ITEMS TO RESTOCK', '=COUNTIF(Supplies!F5:F104,"RESTOCK")', '0')
    x.kpi(D, 4, 7, 'MAINTENANCE OVERDUE', '=COUNTIF(Maintenance!G5:G64,"OVERDUE")', '0')
    x.kpi(D, 7, 1, 'DUE IN NEXT 30 DAYS', '=COUNTIF(Maintenance!G5:G64,"DUE SOON")', '0')
    x.kpi(D, 7, 4, 'WARRANTIES ENDING SOON', '=COUNTIF(Appliances!G5:G44,"Ends soon")', '0')
    x.kpi(D, 7, 7, 'CHALLENGE PROGRESS', '=COUNTIF(Challenge!E5:E34,"Yes")/30', '0%')
    x.section(D, 'A11', 'Chores by household member')
    x.headers(D, 12, ['Member', 'Assigned', '', 'Done', 'Completion'], fill='7C8A6E')
    for i in range(6):
        r = 13 + i
        D.cell(row=r, column=1, value=f'=IF(Settings!A{5+i}="","",Settings!A{5+i})')
        D.cell(row=r, column=2, value=f'=IF(A{r}="","",COUNTIF(Chores!$D$5:$D$64,A{r}))')
        D.cell(row=r, column=4, value=f'=IF(A{r}="","",COUNTIFS(Chores!$D$5:$D$64,A{r},Chores!$F$5:$F$64,"Yes"))')
        D.cell(row=r, column=5, value=f'=IF(OR(A{r}="",B{r}=0),"",D{r}/B{r})')
    x.grid(D, 13, 18, 1, 5, fmt={5: '0%'})
    x.bar(D, 'E13:E18', '7C8A6E')
    x.chart(D, 'col', 'G11', Reference(D, min_col=2, min_row=12, max_row=16), Reference(D, min_col=1, min_row=13, max_row=16), 'Chores assigned per person', w=13, hgt=7)
    x.section(D, 'A21', 'Next maintenance tasks')
    D['A22'] = 'See the Maintenance tab — sort or filter the Status column to show OVERDUE and DUE SOON tasks first.'
    D['A22'].font = D['A22'].font.copy(italic=True, color='777777')
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Ultimate Home Reset System', price='$14', tagline='Daily resets, weekly schedules and room-by-room guides for a home that stays calm — without weekend marathons.',
    cover_text='THE ULTIMATE HOME RESET SYSTEM — 51-page workbook · 15-minute daily reset · Room-by-room guides · Household tracker spreadsheet',
    description="""If your home feels like it is always one busy week away from chaos, the problem is not effort — it is the lack of a simple system.

**The Ultimate Home Reset System** gives you that system, fully built. Instead of figuring out what to clean, when, and who should do it, you follow four easy rhythms: a 15-minute evening reset, a weekly schedule with one focus area per day, a monthly deep-clean and maintenance plan, and practical room-by-room organising guides.

Inside the 51-page workbook you will find ready-to-use routines, a fair household responsibility chart, laundry sorting and washing schedules, supply and cleaning-product inventories, an appliance maintenance tracker, a home maintenance calendar, a weekly review and a 30-day Home Reset Challenge with 30 specific missions. Completed examples (written in handwriting style) show exactly how a real household fills each page in.

Prefer digital? The download also includes editable Word checklists and a Household Tracker spreadsheet for Excel and Google Sheets that flags supplies to restock, overdue maintenance and expiring warranties automatically.

Print it in US Letter or A4, use what you need, and reprint the trackers for personal use as often as you like.""",
    customer='Busy individuals, couples and families who want a tidy, organised home but do not have time to plan it — especially people who feel overwhelmed by housework, share a home with others and want chores split fairly, or have tried cleaning “marathons” that never last.',
    benefits=['Know exactly what to do each day — no more deciding where to start', 'Keep the house presentable with just 15 minutes each evening', 'Spread cleaning across the week so weekends stay free',
              'Share chores fairly with a clear responsibility chart', 'Never run out of essentials thanks to simple inventories and minimum levels', 'Remember occasional jobs like filter changes and alarm tests',
              'Organise each room using a proven zone-based method', 'Build momentum with a 30-day challenge of short, specific missions', 'See how to fill every page with realistic completed examples',
              'Work on paper or digitally — PDF, Word and spreadsheet versions included'],
    included=['51-page Home Reset Workbook (US Letter + A4 PDF)', 'Daily 15-minute reset checklist and monthly reset tracker', 'Morning and evening household routines', 'Weekly cleaning schedule (tasks for every day) + blank planner',
              'Monthly deep-cleaning checklist and 12-month tracker', '7 room-by-room organisation guides: kitchen, living room, bedrooms, bathrooms, laundry, storage, home office', 'Appliance and equipment maintenance tracker',
              'Laundry sorting guide and washing schedule', 'Household responsibility chart with customisable family columns', 'Household supplies inventory + cleaning product inventory and restock checklist',
              'Home maintenance calendar and planner', 'Weekly household review worksheet', '30-Day Home Reset Challenge with calendar, 30 missions and certificate', 'Completed examples throughout',
              'Editable DOCX checklists (Letter + A4)', 'Household Tracker spreadsheet (blank + sample) for Excel & Google Sheets', 'Quick-Start Guide'],
    how=['Download the ZIP and open the Quick-Start Guide.', 'Take the five-minute home snapshot to choose your priorities.', 'Print the daily reset checklist and do it every evening for a week.', 'Add the weekly schedule and share the responsibility chart.', 'Use the room guides, inventories and maintenance calendar as you go.'],
    faq=[('Is this a physical product?', 'No — it is an instant digital download. You print the pages you need at home or at a print shop.'), ('Which paper size should I use?', 'US Letter for the USA and Canada, A4 for the UK, Australia and most other countries. Both are included.'),
         ('Do I need Excel?', 'No. The printable workbook works on its own. The spreadsheet is a bonus and also opens in Google Sheets (free) and Apple Numbers.'), ('Can I edit the checklists?', 'Yes — the Word (DOCX) files are fully editable.'),
         ('Does it include cleaning-product recipes?', 'No. It gives general, safe guidance and always defers to product labels and appliance manuals.'), ('Is it dated?', 'No. Everything is undated and evergreen, so you can start any day of the year.')],
    alt_titles=['Home Reset Workbook & Household Tracker', 'The 15-Minute Home Reset Planner', 'Complete Household Management Binder', 'Clean Home Routine System', 'The Calm Home Cleaning & Organisation Planner'],
    keywords=['cleaning schedule printable', 'home management binder', 'household planner', 'weekly cleaning checklist', 'chore chart for family', 'home organization printable', 'daily cleaning routine', 'house reset checklist', 'deep cleaning checklist', '30 day cleaning challenge'],
    pins=['The 15-minute evening reset that keeps my whole house tidy', 'A weekly cleaning schedule that actually fits real life', 'Printable home management binder (51 pages)', 'How to split chores fairly — free chart idea inside',
          'Room-by-room organising guide for busy families', 'The 30-day home reset challenge: one small mission a day', 'Never forget filter changes again: home maintenance calendar', 'Kitchen zones explained: organise once, tidy forever',
          'My Sunday 10-minute household review', 'Cleaning routine printables for overwhelmed parents'],
    carousels=['“5 slides to a calmer home”: snapshot → daily reset → weekly schedule → chart → review', 'Kitchen zones: one slide per zone with what lives there', 'Before your weekend: 7 days, 7 focus areas — one slide each',
               '30-day challenge preview: day 1, 7, 15, 22, 30 missions', 'Inside the workbook: cover, reset checklist, responsibility chart, room guide, tracker'],
    ads=['Lifestyle photo of a calm living room + headline “15 minutes a night. A calm home every morning.”', 'Flat-lay of printed pages with pen: “The Home Reset System — 58 printable pages”',
         'Close-up of the responsibility chart: “Stop being the only one who cleans.”', 'Spreadsheet dashboard on laptop: “Restock alerts & maintenance reminders, done for you.”', 'Calendar page: “30 days. 30 small missions. One reset home.”'],
    hooks=['Your home does not need a weekend marathon — it needs 15 minutes and a list.', 'What if you never had to decide what to clean next?', 'The reason your house is messy again by Wednesday (and the simple fix).',
           'One focus area a day. Every room covered by Sunday.', 'Stop carrying the household to-do list in your head.'],
    upsells=['30-Day Decluttering Challenge (Product 02)', 'Pantry & Freezer Inventory System (Product 11)', 'Complete Homeowner\'s Handbook (Product 04)', 'Bundle: “Organised Home Collection” — Home Reset + Decluttering + Pantry Inventory'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Home_Reset_Workbook', 'The complete 51-page home management workbook', docx=True,
              docx_desc='Editable checklists, schedules, charts and inventories (all workbook pages)')
    qs = quickstart(P, T, 'Thank you for choosing The Ultimate Home Reset System. This guide shows you how to set up the system in ten minutes and which files to use for what.',
                    [('Open the workbook PDF', 'Choose US Letter or A4 and skim the welcome and “How to use” pages.'), ('Take your home snapshot', 'Rate each area on page 5 — it takes five minutes.'),
                     ('Print the 15-minute reset', 'Stick it on the fridge and use it tonight.'), ('Fill in the responsibility chart', 'Do it together with your household.'),
                     ('Open the Household Tracker', 'Look at the SAMPLE file first, then enter your own information in the BLANK file.')],
                    [('Home_Reset_Workbook_US_LETTER.pdf / _A4.pdf', 'The full printable workbook'), ('Home_Reset_Workbook_EDITABLE_*.docx', 'Editable checklists and forms (Word, Google Docs, Pages)'),
                     ('Household_Tracker_BLANK.xlsx', 'Your digital tracker, ready for your data'), ('Household_Tracker_SAMPLE.xlsx', 'The same tracker filled with example data'), ('Quick_Start_Guide_*.pdf', 'This guide')],
                    sheet_steps=[('Settings', 'Type your household members, rooms and categories.'), ('Chores', 'List chores, pick a person, mark Done each week.'), ('Supplies', 'Enter stock and minimum — restock alerts appear automatically.'),
                                 ('Maintenance & Appliances', 'Enter last-done and purchase dates — due dates and warranty ends calculate automatically.'), ('Dashboard', 'Check your household at a glance.')],
                    tips=['Do the reset at the same time every day', 'Keep the responsibility chart visible', 'Reprint tracker pages monthly', 'Review weekly — adjust, do not abandon', 'Celebrate the small wins'], photo='living4')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank = P.path('SPREADSHEETS', 'Household_Tracker_BLANK.xlsx')
    samp = P.path('SPREADSHEETS', 'Household_Tracker_SAMPLE.xlsx')
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Household_Tracker_BLANK.xlsx', 'Household Tracker — clean workbook ready for your data (Excel / Google Sheets / Numbers)')
    P.add_file('SPREADSHEETS/Household_Tracker_SAMPLE.xlsx', 'Household Tracker — filled with realistic sample data so you can see how it works')
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'D5', 8, 'Items to restock (sample)'), ('Dashboard', 'G8', 0.6, 'Challenge progress 18/30'),
                                    ('Supplies', 'F6', 'RESTOCK', 'Paper towels 1 <= min 2'), ('Supplies', 'F5', 'OK', 'Toilet paper OK'),
                                    ('Maintenance', 'G6', 'OVERDUE', 'Dishwasher filter last done 40 days ago, monthly'), ('Dashboard', 'A5', 10 / 15, 'Chores done 10/15')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank: chores ratio 0 without error'), ('Dashboard', 'D5', 0, 'Blank restock 0')]))
    pv = Previews(P, T, ['living4', 'kitchen2', 'living3'], P.path('PDF', 'Home_Reset_Workbook_US_LETTER.pdf'), [7, 13, 8, 17, 21, 31, 37, 45, 50, 10],
                  ['51-page workbook', 'Letter + A4', 'Editable DOCX', 'Excel / Sheets tracker'],
                  ['15-minute daily reset + routines', 'Weekly cleaning schedule', 'Monthly deep-clean checklist', '7 room-by-room guides', 'Responsibility chart', 'Laundry system', 'Supplies & cleaning inventories',
                   'Appliance & maintenance trackers', 'Weekly review', '30-day reset challenge', 'Completed examples', 'Household Tracker spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Maintenance', max_rows=14, max_cols=7, start_row=4, title='Household_Tracker.xlsx', col_w=[230, 90, 70, 90, 90, 60, 80]),
                  labels={7: 'Daily 15-minute reset', 13: 'Weekly cleaning schedule', 8: 'Morning & evening routines', 17: 'Responsibility chart', 21: 'Weekly review example', 31: 'Kitchen guide',
                          37: 'Home office guide', 45: 'Challenge calendar', 50: 'Certificate', 10: 'Completed example',
                          'use_head': 'A calmer home, 15 minutes at a time', 'use_sub': 'Print the routines for the fridge, share the chart with your household, and track the details in the spreadsheet.'})
    pv.build()
    finish(P, 'A complete, ready-to-use household organisation system: daily, weekly and monthly routines, room-by-room guides, inventories, maintenance tracking and a 30-day challenge.',
           '1. Open `INSTRUCTIONS/Quick_Start_Guide_US_LETTER.pdf` (or A4).\n2. Print the workbook (or just the pages you need).\n3. Open `SPREADSHEETS/Household_Tracker_SAMPLE.xlsx` to see the tracker in action, then use the BLANK version for your home.',
           SALES, compat=COMPAT)


if __name__ == '__main__':
    build()
