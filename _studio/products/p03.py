from products.common import *
import datetime as dt

SEC = {'s1': '#3A6EA5', 's2': '#E0773C', 's3': '#3E8E64', 's4': '#7A5BA6', 's5': '#C94A3D', 's6': '#2B8A8A'}
SEC_CSS = ''.join(f'.{k}{{--accent:{v};--soft:{v}14}}' for k, v in SEC.items()) + '.divider.s1,.divider.s2,.divider.s3,.divider.s4,.divider.s5,.divider.s6{background:var(--soft)}.dv-num{font-weight:700}'
T = Theme(head='Space Grotesk', body='DM Sans', paper='#FFFFFF', ink='#1E2328', muted='#6B7480', accent='#3A6EA5', accent2='#E0773C',
          soft='#EEF3F9', line='#DCE1E7', header='band', cb='square', head_weight=600, radius='6px', head_track='-0.02em', extra_css=SEC_CSS)
P = Product(3, '03_MOVING_HOUSE_COMMAND_CENTER', 'The Moving House Command Center',
            'Every stage of your move — planned, packed, tracked and settled — in one colour-coded system.', T, '$14', 'Home & Lifestyle')

ROOMS = [('Kitchen', '#E0773C'), ('Living Room', '#3A6EA5'), ('Main Bedroom', '#7A5BA6'), ('Bedroom 2', '#B45C9B'), ('Bathroom', '#2B8A8A'), ('Office', '#5C6B7A'), ('Kids\' Room', '#D4A72C'), ('Garage / Outdoor', '#3E8E64')]
W12 = ['Set your moving budget and open a moving folder', 'Research and request quotes from at least three removal companies', 'Decide what to move, sell, donate or discard', 'Book time off work for moving day and the day after',
       'If renting: check your notice period and give notice in writing', 'If buying/selling: confirm key dates with your solicitor/agent', 'Start decluttering one room per week', 'Research schools, doctors and services near the new home',
       'Measure large furniture and check it fits the new home', 'Check insurance: contents cover during the move', 'Create an inventory of valuables (photos + notes)', 'Start using up frozen and pantry food']
W8 = ['Book your removal company or van hire and confirm in writing', 'Order packing supplies (boxes, tape, markers, wrap)', 'Start packing rarely used items (books, decor, off-season clothes)', 'Arrange pet and childcare for moving day',
      'Notify your employer and update payroll address (effective date)', 'Book disconnection/connection of utilities for the move date', 'Arrange internet installation at the new home', 'Sell or donate large unwanted furniture',
      'Request school records / transfer if applicable', 'Plan parking/access for the moving vehicle at both properties', 'Gather important documents into one folder', 'Label boxes using the room-colour system']
W4 = ['Confirm moving company date, time and arrival window', 'Set up mail forwarding/redirection with your postal service', 'Start the address change list (banks, insurers, subscriptions)', 'Pack most non-essential rooms',
      'Arrange cleaning of the old property (or book cleaners)', 'Confirm key handover arrangements', 'Refill prescriptions you will need during the move', 'Plan meals to run down food stocks',
      'Dispose of hazardous items you cannot move (paint, fuel, chemicals) at approved sites', 'Back up computer files', 'Photograph electronics wiring before unplugging', 'Book a new-home deep clean if needed']
FINAL = [('7 days before', ['Confirm all bookings once more', 'Pack everything except essentials', 'Defrost freezer (if moving it) per manufacturer guidance']),
         ('5 days before', ['Pack the open-first box for each person', 'Collect keys for the new home (if available)', 'Return borrowed items']),
         ('3 days before', ['Clean rooms as they are emptied', 'Disassemble furniture — bag and label screws', 'Charge phones and power banks']),
         ('2 days before', ['Prepare snacks, drinks and moving-day cash', 'Pack a box of cleaning supplies', 'Confirm parking arrangements']),
         ('1 day before', ['Final walk-through for packing', 'Pack bedding last (or first-night bag)', 'Take meter photos if possible', 'Early night'])]
PACK = {
 'Kitchen': ['Pack rarely used appliances and serving dishes first', 'Wrap plates vertically like records', 'Wrap glasses individually; fill gaps with tea towels', 'Pack spices and pantry items in sealed bags', 'Keep a “first night” kitchen box: kettle, mugs, cutlery, plates, washing-up liquid', 'Defrost and dry the fridge-freezer per manual'],
 'Living Room': ['Photograph TV and media cables before unplugging', 'Pack books in small boxes (they get heavy)', 'Wrap frames and mirrors with corner protectors', 'Bag cushions and throws (use as padding)', 'Remove and bag furniture feet/legs — tape bag to the item', 'Keep remotes together in a labelled bag'],
 'Main Bedroom': ['Pack off-season clothes first', 'Use wardrobe boxes or keep clothes on hangers in bin bags', 'Pack jewellery and valuables to transport yourself', 'Keep a first-night bag: pyjamas, toiletries, chargers, change of clothes', 'Disassemble bed last; bag and label all fixings', 'Pack bedding in vacuum bags or as padding'],
 'Bedroom 2': ['Clear and pack wardrobe and drawers', 'Pack decor and books', 'Strip bed and pack linens', 'Disassemble furniture and bag screws', 'Label boxes with room colour', 'Check under bed and inside drawers'],
 'Bathroom': ['Pack spare toiletries and towels first', 'Seal liquids with cling film under lids', 'Transport medicines yourself', 'Keep a bathroom essentials bag: toilet paper, soap, towel, toothbrushes', 'Pack shower curtain and bath mats last', 'Discard expired products before packing'],
 'Office': ['Back up computers before moving', 'Pack documents in a sealed, labelled file box you transport yourself', 'Photograph cable set-ups', 'Wrap monitors in blankets or original boxes', 'Shred papers you do not need', 'Pack stationery in small boxes'],
 'Kids\' Room': ['Let children pack a special box of favourites', 'Pack toys by category in labelled boxes', 'Keep comfort items and a night light with you', 'Pack books and games with pieces secured', 'Disassemble cots/beds last', 'Set up their room first at the new home'],
 'Garage / Outdoor': ['Drain fuel from mowers/tools per manufacturer guidance — do not transport fuel', 'Dispose of chemicals and paint safely (removers usually cannot carry them)', 'Clean garden tools and furniture', 'Bundle long tools together', 'Pack plant pots securely', 'Empty and clean bins'],
}
ADDR = {'Personal & official': ['Postal mail forwarding', 'Driving licence', 'Vehicle registration', 'Electoral roll / voter registration', 'Passport (if required)', 'Tax authority'],
        'Money': ['Bank(s)', 'Credit cards', 'Loans / mortgage', 'Pension provider', 'Investments / savings', 'Payroll / employer'],
        'Insurance': ['Home / contents insurance', 'Car insurance', 'Life insurance', 'Health insurance', 'Pet insurance', 'Travel insurance'],
        'Health & family': ['Doctor / GP', 'Dentist', 'Optician', 'Pharmacy', 'Schools / childcare', 'Vet'],
        'Subscriptions & accounts': ['Mobile phone provider', 'Streaming services', 'Online shopping accounts', 'Magazines / deliveries', 'Gym / clubs', 'Charities you support'],
        'Friends & others': ['Family', 'Friends', 'Work contacts', 'Clubs / associations', 'Loyalty schemes', 'Professional bodies']}
UTIL = ['Electricity', 'Gas / heating fuel', 'Water', 'Sewer / waste collection', 'Internet / broadband', 'TV / cable / satellite', 'Landline', 'Home security / alarm', 'Council tax / property tax / local rates', 'Parking permit']
ESSENTIALS = {'Documents & money': ['ID and important documents folder', 'Moving contract and contact numbers', 'Keys for both homes', 'Cash for tips/snacks', 'Payment cards'],
              'Tech': ['Phones and chargers', 'Power bank', 'Laptop (if needed)', 'Extension lead', 'Wi-Fi router details'],
              'Food & drink': ['Water bottles', 'Snacks', 'Kettle, mugs, tea/coffee', 'Paper plates and cutlery', 'Bin bags'],
              'Personal': ['Medications', 'Toiletries and towels', 'Change of clothes', 'Bedding for the first night', 'Toilet paper'],
              'Tools & cleaning': ['Box cutter / scissors', 'Screwdriver set and Allen keys', 'Tape and marker', 'Cleaning spray and cloths', 'Light bulbs and torch'],
              'Kids & pets': ['Comfort toys, games, tablets', 'Snacks and drinks', 'Pet food, bowls, lead, litter', 'Pet carrier and records', 'First-aid kit']}
HANDOVER = {'Kitchen': ['Inside and outside of all cupboards', 'Oven, hob and extractor (or as tenancy requires)', 'Fridge-freezer defrosted and cleaned', 'Sink, taps, worktops', 'Floor mopped'],
            'Bathrooms': ['Toilet, bath, shower, sink', 'Tiles, grout and mirrors', 'Remove all toiletries', 'Floor mopped'],
            'All rooms': ['Walls spot-cleaned, picture hooks as agreed', 'Skirting boards and door frames dusted', 'Windows and sills wiped', 'Floors vacuumed / mopped', 'Light fittings and switches wiped'],
            'Final handover': ['Take dated photos/video of every room', 'Record meter readings (photo)', 'All keys, fobs and remotes collected', 'Bins emptied', 'Windows and doors locked', 'Forwarding address given to landlord/agent/buyer']}
INSPECT = {'Entry & living areas': ['Doors and locks work; keys for all locks', 'Windows open, close and lock', 'Walls and ceilings — stains, cracks, damp', 'Floors and carpets condition', 'Light switches and sockets (visual)'],
           'Kitchen': ['Taps run hot and cold; no leaks under sink', 'Appliances work (if included)', 'Cupboards and drawers open/close', 'Extractor fan works', 'Signs of pests'],
           'Bathrooms': ['Toilet flushes; no leaks', 'Shower pressure and temperature', 'Extractor fan works', 'Sealant condition', 'Signs of mould'],
           'Bedrooms': ['Windows and blinds', 'Wardrobes and doors', 'Heating/radiators work', 'Walls and floors condition', 'Sockets (visual)'],
           'Safety & systems': ['Smoke alarms present and tested', 'Carbon monoxide alarm present (if applicable)', 'Locate stopcock / water shut-off', 'Locate fuse box / breaker panel', 'Locate gas meter/shut-off (do not adjust)'],
           'Outside': ['Gutters and roof (visual from ground)', 'Fences and gates', 'Bins and collection day', 'Garden/outdoor taps', 'Exterior lights']}
FIRST7 = [('Day 1', ['Set up beds and the open-first boxes', 'Check smoke alarms', 'Locate water shut-off and fuse box', 'Order a takeaway — you have earned it']),
          ('Day 2', ['Unpack kitchen essentials', 'Set up internet / check connection', 'Unpack bathrooms', 'Take meter readings if not done']),
          ('Day 3', ['Unpack bedrooms and clothes', 'Assemble remaining furniture', 'Flatten boxes for recycling', 'Find the nearest supermarket and pharmacy']),
          ('Day 4', ['Change locks if advised/appropriate (use a qualified locksmith)', 'Register with local doctor/dentist', 'Set up bin collection reminders', 'Introduce yourself to neighbours']),
          ('Day 5', ['Unpack living room and office', 'Hang curtains/blinds', 'Update remaining address changes', 'Check all utilities are in your name']),
          ('Day 6', ['Explore the neighbourhood', 'Find local services: post office, library, parks', 'Recycle packaging', 'Plan meals for next week']),
          ('Day 7', ['Review the new-home issues log', 'Report any problems to landlord/seller/builder', 'Arrange any home insurance updates', 'Celebrate — you are home'])]


def label(room, colour, n=None):
    return f'''<div class="lb" style="--c:{colour}"><div class="lb-top"><span class="lb-room">{esc(room)}</span><span class="lb-no">BOX&nbsp;#<b>{n or ""}</b></span></div>
<div class="lb-body"><div class="lb-l">Contents</div><div class="lb-lines"></div>
<div class="lb-row"><span><span class="cb"></span> Fragile</span><span><span class="cb"></span> This way up</span><span><span class="cb"></span> Open first</span></div>
<div class="lb-row"><span>Priority:&nbsp; <span class="cb"></span> 1 &nbsp;<span class="cb"></span> 2 &nbsp;<span class="cb"></span> 3</span><span>Packed by: ______</span></div></div></div>'''


LABEL_CSS = '''.lbgrid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr 1fr;gap:0.25in}
.lb{border:2px solid var(--c);border-radius:10px;overflow:hidden;display:flex;flex-direction:column;background:#fff}
.lb-top{background:var(--c);color:#fff;display:flex;justify-content:space-between;align-items:center;padding:8px 12px}
.lb-room{font-family:var(--head);font-size:17pt;font-weight:700;letter-spacing:-.01em}.lb-no{font-size:9pt;letter-spacing:.12em}.lb-no b{font-size:18pt;font-family:var(--head);margin-left:4px}
.lb-body{flex:1;padding:8px 12px;display:flex;flex-direction:column;gap:6px;font-size:8.6pt}
.lb-l{font-size:7pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--c)}
.lb-lines{flex:1;background-image:linear-gradient(to bottom,transparent calc(100% - 1px),#cfd5dc calc(100% - 1px));background-size:100% calc(0.26in + 1px)}
.lb-row{display:flex;justify-content:space-between;align-items:center}.lb .cb{border-color:var(--c)}
.sign{flex:1;border:3px solid var(--c);border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:linear-gradient(var(--c),var(--c)) top/100% 0.5in no-repeat,#fff}
.sign-k{font-size:12pt;letter-spacing:.3em;text-transform:uppercase;color:var(--muted);margin-bottom:0.2in}
.sign-r{font-family:var(--head);font-size:64pt;font-weight:700;color:var(--c);letter-spacing:-.02em;text-align:center;line-height:1}
.sign-s{margin-top:0.35in;font-size:12pt;color:var(--muted)}'''


def labels_doc():
    th = Theme(**{**T.__dict__, 'extra_css': T.extra_css + LABEL_CSS})
    d = Doc(P.info, 'Printable Box Labels & Room Signs', th, short='Moving House Command Center — Labels')
    d.cover('Box Labels & *Room Signs*', 'Colour-coded labels for every room, plus door signs for the new home so movers know exactly where each box goes.', photo='move3', style='split', kicker='The Moving House Command Center')
    d.page('How to use the labels', [
        Steps([('Print', 'Print on plain paper (tape it on) or full-sheet sticker paper at 100% scale. Six labels per page.'),
               ('Match colours', 'Each room has its own colour. Print extra pages of any room as needed.'), ('Number every box', 'Write the box number on the label and record it in your box inventory (workbook or spreadsheet).'),
               ('Label two sides', 'Stick a label on the top and one side so it is visible when stacked.'), ('Put up room signs', 'Tape the matching colour sign on each door in the new home before the movers arrive.')]),
        KV([[r, f'<span style="display:inline-block;width:60px;height:12px;border-radius:3px;background:{c}"></span>'] for r, c in ROOMS], head=['Room', 'Colour'], widths=[2, 1]),
    ], kicker='Labels')
    for r, c in ROOMS + [('Room: __________', '#8A96A3')]:
        d.custom(f'<div class="lbgrid">{"".join(label(r, c) for _ in range(6))}</div>', cls='nofoot')
    d.custom(f'<div class="lbgrid">{"".join(label(r, c) for r, c in ROOMS[:6])}</div>', cls='nofoot')
    for r, c in ROOMS:
        d.custom(f'<div class="sign" style="--c:{c}"><div class="sign-k">Boxes labelled</div><div class="sign-r">{esc(r)}</div><div class="sign-s">Please place boxes with this colour label in this room</div></div>', cls='nofoot')
    return d


def workbook():
    d = Doc(P.info, 'Moving House Planner', T, short='The Moving House Command Center')
    d.cover('The Moving House *Command Center*', 'Your complete relocation planner: timeline, budget, packing system, box inventory, transfers, move-day plan and settling-in checklists.', photo='move1', style='split',
            kicker='Relocation Planner', badge='Colour-coded system', note='Plan · Countdown · Pack · Transfers · Move day · Settle in')
    d.page('How this command center works', [
        Lead('Moving involves hundreds of small tasks. This planner breaks them into six colour-coded stages so you always know what to do next.'),
        KV([[f'<span style="color:{SEC["s1"]};font-weight:700">■ Plan</span>', 'Budget, quotes, moving-company comparison and key dates.'], [f'<span style="color:{SEC["s2"]};font-weight:700">■ Countdown</span>', '12-week, 8-week, 4-week and final-week checklists plus a moving-day schedule.'],
            [f'<span style="color:{SEC["s3"]};font-weight:700">■ Pack</span>', 'Packing method, room-by-room packing lists and box inventory.'], [f'<span style="color:{SEC["s4"]};font-weight:700">■ Transfers</span>', 'Address changes, utilities, internet and important documents.'],
            [f'<span style="color:{SEC["s5"]};font-weight:700">■ Move day</span>', 'Emergency essentials, cleaning and property handover.'], [f'<span style="color:{SEC["s6"]};font-weight:700">■ Settle in</span>', 'New-home inspection, unpacking priorities and your first seven days.']], widths=[1, 3.5]),
        Steps([('Fill in your move overview', 'Addresses, dates and key contacts on the next page.'), ('Open the spreadsheet', 'Type your moving date in Settings — every task in the timeline gets a due date automatically.'),
               ('Work through the countdown', 'Tick tasks off week by week.'), ('Label and log every box', 'Use the colour labels and record each box in the inventory.')], cols=2),
        Callout('A complete **example moving plan** for a fictional household is included at the end of the planner, showing how every section fits together.', 'Example'),
    ], kicker='Introduction')
    d.toc()
    d.page('My move overview', [
        Cols([Box('Moving from', [Fields(['Address', '', 'Move-out date', 'Keys returned to'], cols=1)])], [Box('Moving to', [Fields(['Address', '', 'Move-in date', 'Keys collected from'], cols=1)])]),
        Table([('Key contact', 1.4), ('Name / company', 1.6), ('Phone', 1.1), ('Email', 1.5), ('Reference no.', 1)], rows=0, rowh='0.36in', first_col_bold=True,
              data=[[k, '', '', '', ''] for k in ['Removal company', 'Estate agent / landlord (old)', 'Estate agent / landlord (new)', 'Solicitor / conveyancer', 'Storage company', 'Cleaner', 'Childcare / pet care', 'Emergency contact']]),
        Cols([Fields(['Total budget', 'Household members', 'Pets', 'Vehicle(s)'], cols=1)], [Lines(4, 'Special considerations (access, parking, lifts, stairs)')]),
    ], kicker='Introduction')
    d.page('Moving timeline at a glance', [
        Table([('When', 1), ('Focus', 1.6), ('Key actions', 4)], rows=0, first_col_bold=True, rowh='0.62in', data=[
            ['12 weeks', 'Plan & research', 'Budget, quotes, decide what to move, notice periods, schools and services'], ['8 weeks', 'Book & organise', 'Book movers, order supplies, start packing rarely used items, book utilities'],
            ['4 weeks', 'Notify & pack', 'Mail forwarding, address changes, pack non-essential rooms, arrange cleaning'], ['Final week', 'Finish & prepare', 'Pack essentials last, disassemble furniture, confirm everything'],
            ['Moving day', 'Execute', 'Meter readings, final checks, supervise loading, hand over keys'], ['First week', 'Settle in', 'Inspect, unpack by priority, register locally, finish address changes']]),
        Fields(['My moving date', 'Countdown starts (12 weeks before)', '8 weeks before', '4 weeks before', 'Final week begins', 'First week ends'], cols=2),
        Callout('In the spreadsheet, enter your moving date once and every task date is calculated for you.', 'Configurable dates'),
    ], kicker='Introduction')

    d.cls = 's1'
    d.divider('Plan', 'Set a budget, compare moving companies and gather quotes before you book anything.', photo='budget5')
    d.page('Moving budget planner', [
        Prose('Estimate each cost, then record the actual amount. The spreadsheet version totals everything automatically.'),
        Table([('Category', 1.5), ('Item / detail', 2), ('Estimated', 0.9), ('Actual', 0.9), ('Difference', 0.9), ('Paid', 0.5)], rows=0, fill=True, check_cols={5}, first_col_bold=True,
              data=[[c, '', '', '', '', ''] for c in ['Removal company / van hire', 'Packing supplies', 'Packing service', 'Storage', 'Cleaning (old home)', 'Cleaning (new home)', 'Fuel & travel', 'Accommodation', 'Pet / childcare', 'Utility connection fees', 'Deposits', 'Legal / admin fees', 'Insurance', 'New furniture / essentials', 'Takeaways & snacks', 'Contingency (≈10%)', 'Other', 'TOTAL']]),
    ])
    d.page('Moving company comparison worksheet', [
        Prose('Ask every company the same questions so you can compare like for like. Always get quotes in writing.'),
        Table([('Question', 2.2), ('Company A', 1), ('Company B', 1), ('Company C', 1)], rows=0, fill=True, first_col_bold=True,
              data=[[q, '', '', ''] for q in ['Company name & contact', 'Quote type (fixed / hourly / estimate)', 'Total quoted price', 'Deposit required', 'Insurance / liability cover included?', 'Packing service offered?', 'Packing materials included?',
                                                 'Dismantling / reassembly included?', 'Number of movers & vehicle size', 'Available on my date?', 'Arrival window', 'Cancellation policy', 'Online reviews checked?', 'Registered / accredited (where applicable)', 'Gut feeling (1–5)']]),
    ])
    d.page('Quote comparison & decision', [
        Table([('Company', 1.5), ('Date quoted', 0.9), ('Price', 0.8), ('Insurance', 0.8), ('Packing', 0.7), ('Available', 0.7), ('Rating', 0.6), ('Notes', 1.6)], rows=8, rowh='0.42in'),
        Cols([Box('Decision', [Fields(['Chosen company', 'Booked on', 'Confirmation no.', 'Deposit paid', 'Arrival time', 'Balance due'], cols=1)], tone='soft')],
             [Box('Questions to confirm in writing', [Checklist(['Exact date and arrival window', 'What is and is not included', 'Insurance limits and claims process', 'Items they will not move', 'Parking/access requirements', 'Payment terms'], compact=True)])]),
    ])
    d.page('Moving with children & pets', [
        Cols([Box('Children', [Checklist(['Tell them early and explain what will happen', 'Visit the new area or look at photos together', 'Let them pack a special box of favourites', 'Keep routines (meals, bedtime) as normal as possible',
                                          'Arrange childcare for moving day', 'Set up their room first at the new home', 'Find local parks, clubs and activities', 'Plan school transfer and records'], compact=True)], tone='soft')],
             [Box('Pets', [Checklist(['Book pet care or a quiet room for moving day', 'Update microchip and ID tag details', 'Pack a pet essentials bag (food, bowls, lead, litter, meds)', 'Find a new vet and transfer records',
                                      'Keep pets indoors for the first days in the new home', 'Check gardens and fences for gaps', 'Keep familiar bedding and toys unwashed', 'Ask your vet about travel or stress concerns'], compact=True)], tone='soft')]),
        Table([('Name', 1.2), ('Moving-day plan', 2.4), ('Contact / carer', 1.4), ('Phone', 1)], rows=5, rowh='0.42in'),
        Lines(3, 'Notes'),
    ])
    d.page('Decide what moves', [
        Prose('Every item you do not move saves packing time and money. Walk through each room before you request final quotes.'),
        Cols([Table([('Selling', 3), ('Done', 0.5)], rows=10, check_cols={1}, rowh='0.3in'), Table([('Donating', 3), ('Done', 0.5)], rows=8, check_cols={1}, rowh='0.3in')],
             [Table([('Large items moving', 3), ('Fits new home?', 0.9)], rows=10, rowh='0.3in'), Table([('Discarding / recycling', 3), ('Done', 0.5)], rows=8, check_cols={1}, rowh='0.3in')]),
    ])

    d.cls = 's2'
    d.divider('Countdown', 'Week-by-week checklists from twelve weeks out to moving day itself.', photo='move2')
    for title, items, tip in [('12 weeks before', W12, 'If you are renting, check your contract notice period first — it often sets the whole timeline.'),
                              ('8 weeks before', W8, 'Book movers as early as possible for weekends, month-ends and school holidays — the busiest times.'),
                              ('4 weeks before', W4, 'Pack one room at a time and label every box with the room colour and number.')]:
        d.page(f'Checklist: {title}', [
            Table([('Task', 4.2), ('Who', 0.9), ('Due', 0.8), ('Done', 0.5)], rows=0, data=[[t, '', '', ''] for t in items] + [['', '', '', ''] for _ in range(3)], check_cols={3}, fill=True),
            Callout(tip, 'Tip'),
        ])
    d.page('Checklist: the final week', [
        Cols(*[[Box(day, [Checklist(items, compact=True)], tone='soft')] for day, items in FINAL[:3]]),
        Cols(*[[Box(day, [Checklist(items, compact=True)], tone='soft')] for day, items in FINAL[3:]], [Box('Extra tasks', [Lines(4)])]),
        Table([('Last-minute task', 4), ('Done', 0.5)], rows=6, check_cols={1}, rowh='0.32in'),
    ])
    d.page('Moving day schedule', [
        Table([('Time', 0.8), ('Task', 3.2), ('Who', 1), ('Done', 0.5)], rows=0, fill=True, check_cols={3}, data=[
            ['', 'Wake up, breakfast, strip beds and pack bedding', '', ''], ['', 'Final pack of the open-first boxes — load into your own car', '', ''], ['', 'Take meter readings and photos', '', ''],
            ['', 'Movers arrive — walk them through the house and point out fragile items', '', ''], ['', 'Supervise loading; check rooms are empty', '', ''], ['', 'Final clean of empty rooms', '', ''],
            ['', 'Lock windows, collect all keys, final photos', '', ''], ['', 'Travel to new home', '', ''], ['', 'Put up room signs before movers arrive', '', ''], ['', 'Direct boxes to rooms; check inventory', '', ''],
            ['', 'Check for damage before movers leave', '', ''], ['', 'Assemble beds; unpack open-first boxes', '', ''], ['', '', '', ''], ['', '', '', '']]),
    ])

    d.cls = 's3'
    d.divider('Pack', 'A simple packing method, room-by-room packing lists and an inventory of every box.', photo='move4')
    d.page('Packing method & supplies', [
        Cols([Box('Supplies checklist', [Checklist(['Small boxes (books, heavy items)', 'Medium boxes (kitchen, toys)', 'Large boxes (bedding, cushions)', 'Wardrobe boxes', 'Strong packing tape + dispenser', 'Permanent markers', 'Packing paper / wrap', 'Mattress and sofa covers', 'Furniture blankets', 'Zip bags for screws', 'Stretch wrap', 'Colour labels (included)'], compact=True)], tone='soft')],
             [Steps([('Pack least-used first', 'Books, decor, guest rooms and off-season items.'), ('Heavy in small, light in large', 'No box should be too heavy for one person to lift safely.'), ('Fill every gap', 'Movement breaks things — use towels and paper.'),
                     ('Label top and side', 'Room colour, box number, contents and priority.'), ('Log the box', 'Record it in the box inventory immediately.'), ('Seal open-first boxes clearly', 'One per person plus a kitchen and bathroom box.')])], widths=[1, 1.4]),
        Table([('Supply', 2), ('Quantity needed', 1), ('Have', 0.8), ('To buy', 0.8)], rows=6, rowh='0.3in'),
    ])
    d.page('Valuables & high-value items inventory', [
        Prose('Photograph valuables before packing and keep this list with your documents. Transport jewellery, cash, documents and irreplaceable items **yourself**.'),
        Table([('Item', 2), ('Room', 0.9), ('Value (approx.)', 0.9), ('Photo taken', 0.7), ('Travels with me', 0.8), ('Checked on arrival', 0.8)], rows=16, fill=True, check_cols={3, 4, 5}),
    ])
    rooms = list(PACK.items())
    for i in range(0, 8, 2):
        d.page(f'Packing lists: {rooms[i][0]} & {rooms[i+1][0]}', [
            Cols(*[[Box(r, [Checklist(items, compact=True), Table([('Also pack', 3), ('✓', 0.4)], rows=5, check_cols={1}, rowh='0.28in'), Fields(['Boxes used', 'Box numbers'], cols=1)], fill=True)] for r, items in rooms[i:i + 2]], fill=True),
        ])
    for k in range(3):
        d.page(f'Box inventory ({k+1}/3)', [
            Table([('Box #', 0.55), ('Room', 1), ('Contents', 2.6), ('Fragile', 0.55), ('Priority', 0.6), ('Packed', 0.55), ('Arrived', 0.6)], rows=22, fill=True, check_cols={3, 5, 6}),
        ], sub='Priority: 1 = unpack on day one · 2 = first week · 3 = when convenient' if k == 0 else '')
    d.page('Packing progress by room', [
        Prose('Shade the bar as each room progresses. Aim to finish non-essential rooms a week before moving day.'),
        Table([('Room', 1.4), ('Boxes needed', 0.8), ('25%', 0.5), ('50%', 0.5), ('75%', 0.5), ('100%', 0.5), ('Target date', 0.9), ('Box numbers', 1.5)], rows=0, fill=True, check_cols={2, 3, 4, 5}, first_col_bold=True,
              data=[[r, '', '', '', '', '', '', ''] for r, _ in ROOMS] + [['', '', '', '', '', '', '', '']] * 3),
    ])
    d.page('Completed example — box inventory', [
        Callout('Part of the Okafor family\'s inventory. Notice the numbering by room and the priority column.', 'Example', 'example'),
        Table([('Box #', 0.55), ('Room', 1), ('Contents', 2.6), ('Fragile', 0.55), ('Priority', 0.6), ('Packed', 0.55), ('Arrived', 0.6)], rows=0, example=True, fill=True, data=[
            ['K1', 'Kitchen', 'Open first: kettle, mugs, tea, cutlery, 4 plates', '✓', '1', '✓', '✓'], ['K2', 'Kitchen', 'Glasses (wrapped) + jug', '✓', '2', '✓', '✓'], ['K3', 'Kitchen', 'Pans and baking trays', '', '2', '✓', '✓'],
            ['K4', 'Kitchen', 'Spices, oils, pantry jars (sealed)', '', '2', '✓', ''], ['L1', 'Living', 'Books A–M', '', '3', '✓', '✓'], ['L2', 'Living', 'Books N–Z + photo albums', '', '3', '✓', '✓'], ['L3', 'Living', 'TV cables, remotes (bagged), router', '', '1', '✓', '✓'],
            ['B1', 'Main bed', 'Bedding + pillows (first night)', '', '1', '✓', '✓'], ['B2', 'Main bed', 'Jewellery box — TRAVELLED WITH US', '✓', '1', '✓', '✓'], ['C1', 'Kids', 'Zara\'s favourites + night light', '', '1', '✓', '✓'],
            ['BA1', 'Bathroom', 'Toiletries, towels, toilet paper', '', '1', '✓', '✓'], ['O1', 'Office', 'Documents file box — TRAVELLED WITH US', '', '1', '✓', '✓']]),
    ])

    d.cls = 's4'
    d.divider('Transfers & Admin', 'Change your address everywhere, move utilities and services, and keep important documents safe.', photo='debt3')
    d.page('Address change checklist', [
        Cols(*[[Box(g, [Checklist(items, compact=True)], tone='soft') for g, items in list(ADDR.items())[k::3]] for k in range(3)]),
        Table([('Other organisation', 2.5), ('Changed on', 1), ('Done', 0.5)], rows=5, check_cols={2}, rowh='0.3in'),
    ])
    d.page('Utility transfer checklist', [
        Prose('Arrange final readings and stop dates at the old home and start dates at the new home. Take dated meter photos at both.'),
        Table([('Utility', 1.4), ('Provider', 1.2), ('Account no.', 1), ('Old home: stop date', 1), ('Final reading', 0.9), ('New home: start date', 1), ('Opening reading', 0.9), ('✓', 0.4)], rows=0, fill=True, check_cols={7}, first_col_bold=True,
              data=[[u, '', '', '', '', '', '', ''] for u in UTIL] + [['', '', '', '', '', '', '', '']] * 3, small=True),
    ])
    d.page('Internet & services transfer tracker', [
        Table([('Service', 1.4), ('Provider', 1.2), ('Contacted', 0.8), ('Action (move / cancel / new)', 1.3), ('Install / effective date', 1), ('Confirmation no.', 1), ('Status', 0.8)], rows=0, fill=True, first_col_bold=True,
              data=[[s, '', '', '', '', '', ''] for s in ['Internet / broadband', 'Mobile phone', 'TV / streaming', 'Home security', 'Insurance (home/contents)', 'Cleaner / gardener', 'Gym / clubs', 'Deliveries / subscriptions', 'Parking permit', '', '', '', '']]),
    ])
    d.page('Important document checklist', [
        Prose('Keep these in one labelled folder or file box that **travels with you**, not in the moving van.'),
        Cols([Checklist(['Passports and ID', 'Birth / marriage certificates', 'Tenancy or purchase contracts', 'Mortgage / loan documents', 'Insurance policies', 'Removal company contract', 'Utility account numbers', 'Bank and card details'], compact=True)],
             [Checklist(['Medical records & prescriptions', 'School records', 'Vehicle documents', 'Pet records & vaccinations', 'Employment documents', 'Warranties & receipts for valuables', 'Inventory photos of valuables', 'Spare keys'], compact=True)]),
        Table([('Document', 2), ('Where it is', 1.6), ('Digital copy saved?', 1), ('✓', 0.4)], rows=6, check_cols={3}, rowh='0.34in'),
    ])

    d.cls = 's5'
    d.divider('Moving Day', 'Essentials to keep with you, plus cleaning and property handover.', photo='move5')
    d.page('Moving day emergency essentials', [
        Prose('Pack these in clearly marked **open-first** boxes and bags that travel in your own car.'),
        Cols(*[[Box(g, [Checklist(items, compact=True)], tone='soft') for g, items in list(ESSENTIALS.items())[k::3]] for k in range(3)]),
        Lines(3, 'Personal additions'),
    ])
    d.page('Keys, codes & access log', [
        Prose('Record every key, fob, code and remote for both homes. Store codes securely and change them where appropriate after moving in.'),
        Cols([Table([('Old home: key / code', 2), ('Qty', 0.5), ('Returned', 0.7)], rows=8, check_cols={2}, rowh='0.34in')], [Table([('New home: key / code', 2), ('Qty', 0.5), ('Received', 0.7)], rows=8, check_cols={2}, rowh='0.34in')]),
        Fields(['Alarm company', 'Alarm code changed on', 'Locks changed on', 'Locksmith used', 'Spare keys given to', 'Garage / gate remote'], cols=2),
        Callout('Do not write full alarm or safe codes in a binder that will be packed. Keep sensitive codes in a secure password manager.', 'Security'),
    ])
    d.page('Cleaning & property handover checklist', [
        Cols(*[[Box(g, [Checklist(items, compact=True)], tone='soft') for g, items in list(HANDOVER.items())[k::2]] for k in range(2)]),
        Fields(['Electricity reading', 'Gas reading', 'Water reading', 'Keys handed over (number)', 'Handed to', 'Date & time'], cols=2),
    ])

    d.cls = 's6'
    d.divider('Settle In', 'Inspect the new home, unpack by priority and make the first seven days easy.', photo='move6')
    d.page('New home inspection checklist', [
        Prose('Check everything on day one, before unpacking hides problems. Photograph any issues with the date.'),
        Cols(*[[Box(g, [Checklist(items, compact=True)], tone='soft') for g, items in list(INSPECT.items())[k::3]] for k in range(3)]),
        Callout('Do not attempt gas, electrical or structural repairs yourself. Report issues to your landlord, seller, builder or a qualified professional.', 'Safety'),
    ])
    d.page('New home issues log', [
        Table([('Room', 1), ('Issue', 2.4), ('Photo taken', 0.7), ('Reported to', 1.1), ('Date reported', 0.8), ('Resolved', 0.6)], rows=16, fill=True, check_cols={2, 5}),
    ])
    d.page('Unpacking priority tracker', [
        Table([('Priority', 0.7), ('Room / box', 1.6), ('What to unpack', 2.6), ('Who', 0.8), ('Done', 0.5)], rows=0, fill=True, check_cols={4}, data=[
            ['1', 'Open-first boxes', 'Kettle, toiletries, chargers, bedding', '', ''], ['1', 'Bedrooms', 'Assemble beds, make them up', '', ''], ['1', 'Bathroom', 'Toilet paper, towels, soap', '', ''],
            ['1', 'Kitchen', 'Basic kitchen box, fridge on', '', ''], ['2', 'Kitchen', 'Remaining kitchen boxes', '', ''], ['2', 'Clothes', 'Wardrobes and drawers', '', ''], ['2', 'Office / tech', 'Internet, computers', '', ''],
            ['2', 'Kids\' room', 'Toys and decor', '', ''], ['3', 'Living room', 'Books, decor, pictures', '', ''], ['3', 'Storage / garage', 'Tools, seasonal items', '', ''], ['', '', '', '', ''], ['', '', '', '', ''], ['', '', '', '', '']]),
    ])
    d.page('Furniture measurements & fit check', [
        Prose('Measure large items and doorways, stairs and alcoves at the new home before moving day.'),
        Table([('Furniture item', 1.8), ('W', 0.5), ('D', 0.5), ('H', 0.5), ('Destination room', 1.2), ('Space / door width', 1), ('Fits?', 0.5)], rows=12, check_cols={6}, rowh='0.36in'),
        Fields(['Front door width', 'Stair width / turn', 'Lift size (if any)', 'Narrowest doorway'], cols=2),
    ])
    d.page('New home floor-plan sketch', [
        Prose('Sketch each room and plan where furniture will go (one square = 0.5 m / 1.5 ft, or choose your own scale). Share it with your movers.'),
        Fields(['Room', 'Scale'], cols=2),
        GridPaper(),
    ])
    d.page('New home essentials shopping list', [
        Cols([Table([('Kitchen & cleaning', 3), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in ['Washing-up liquid & sponges', 'Bin bags', 'All-purpose cleaner', 'Toilet paper & kitchen roll', 'Basic groceries', 'Light bulbs', '', '']], check_cols={1}, rowh='0.3in'),
              Table([('Safety', 3), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in ['Smoke alarm batteries', 'Torch', 'First-aid kit', 'Fire blanket / extinguisher', '', '']], check_cols={1}, rowh='0.3in')],
             [Table([('Home & furnishings', 3), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in ['Curtains / blinds', 'Door mat', 'Extension leads', 'Shower curtain', 'Hooks & picture hangers', 'Storage boxes', '', '']], check_cols={1}, rowh='0.3in'),
              Table([('Tools & DIY', 3), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in ['Screwdriver set', 'Tape measure', 'Spirit level', 'Picture hooks', '', '']], check_cols={1}, rowh='0.3in')]),
        Fields(['Budget', 'Spent'], cols=2),
    ])
    d.page('Your first 7 days in the new home', [
        Cols(*[[Box(day, [Checklist(items, compact=True)], tone='soft') for day, items in FIRST7[k::2]] for k in range(2)]),
        Box('New neighbourhood', [Fields(['Nearest supermarket', 'Pharmacy', 'Doctor / clinic', 'Bin collection day', 'Post office', 'Local emergency number'], cols=2)]),
    ])

    d.cls = ''
    d.divider('Example Moving Plan', 'The fictional Okafor family\'s move — a complete worked example of the system.', photo='move1')
    d.page('Example: the Okafor family move', [
        Callout('Fictional example. Two adults, one child (Zara, 7) and a dog, moving from a two-bedroom flat to a three-bedroom house about 40 km away.', 'Example', 'example'),
        Cols([Box('Overview', [Fields([('Move date', 'Saturday, week 12'), ('From', '2-bed flat, 3rd floor (lift)'), ('To', '3-bed house, driveway parking'), ('Budget', '2,400'), ('Movers', 'Company B (fixed quote)'), ('Boxes', '64 boxes, 8 rooms')], cols=1, example=True)])],
             [Box('Their timeline highlights', [Lines(7, text='Wk 1: budget + 3 quotes requested\nWk 3: gave landlord notice (8 weeks)\nWk 4: booked Company B, ordered boxes\nWk 6: packed books, decor, spare room\nWk 8: utilities + internet booked\nWk 10: mail redirection, address changes\nWk 12: move day — done by 4pm!')])]),
        Table([('Category', 1.6), ('Estimated', 0.8), ('Actual', 0.8), ('Notes', 2.2)], rows=0, example=True, first_col_bold=True, rowh='0.34in', data=[
            ['Removal company', '1,350', '1,350', 'Fixed quote incl. insurance'], ['Packing supplies', '180', '146', 'Bought used boxes locally'], ['Cleaning (old flat)', '220', '220', 'End-of-tenancy clean'],
            ['Dog boarding', '90', '75', 'One night'], ['Utility fees', '60', '0', 'No connection fee'], ['New essentials', '300', '412', 'Curtains for bigger windows'], ['Takeaways & snacks', '60', '54', ''], ['Contingency', '140', '0', 'Not needed'],
            ['TOTAL', '2,400', '2,257', 'Under budget']]),
    ], kicker='Example Moving Plan')
    d.page('Example: lessons from the Okafor move', [
        Cols([Box('What worked', [Lines(6, text='Colour labels + door signs — movers never asked where to put a box.\nOpen-first boxes in our own car.\nBooking internet 6 weeks early: online on day 1.\nZara packed her own “special box”.')])],
             [Box('What they would change', [Lines(6, text='Order more small boxes — books were heavy.\nDisassemble the wardrobe the day before, not on the day.\nTake meter photos earlier in the morning.')])]),
        Table([('Stage', 1.2), ('Status at move day', 2), ('Tip', 2.4)], rows=0, example=True, first_col_bold=True, rowh='0.42in', data=[
            ['12-week checklist', 'All done', 'Start quotes early'], ['8-week checklist', 'All done', 'Book movers by week 4'], ['4-week checklist', '1 task late (cleaner)', 'Book cleaners earlier'],
            ['Address changes', '28 of 31 done', 'Finish within first week'], ['Box inventory', '64 boxes, 64 arrived', 'Tick “Arrived” as boxes come in']]),
    ], kicker='Example Moving Plan')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


def spreadsheet(sample, path):
    x = XL(accent='#3A6EA5', soft='#EEF3F9', ink='#1E2328', accent2='#E0773C')
    x.instructions('Moving Dashboard', 'Your digital move control room: timeline with automatic dates, budget calculator, quote comparison, box inventory and service transfers.', [
        ('Start here', ['1. Settings: enter your moving date and currency symbol. Every task date in the Timeline updates automatically.', '2. Timeline: change the status of each task as you go. Overdue tasks turn red; tasks due in the next 7 days turn amber.',
                        '3. Budget: enter estimated and actual costs — totals, differences and the remaining budget calculate automatically.', '4. Quotes: enter each moving quote; the cheapest is highlighted green.',
                        '5. Boxes: log every box with room, contents, fragile and priority; mark Packed and Arrived.', '6. Transfers: track utilities and services.', '7. Dashboard: days to go, task progress, budget and box counts at a glance.']),
        ('Adding tasks', ['Add your own tasks at the bottom of the Timeline. Enter how many days BEFORE moving day (use a negative number for days after) and the due date is calculated.'])])
    S = x.sheet('Settings', 'Settings', widths=[30, 22])
    x.label(S, 'A4', 'Moving date'); S['B4'] = (dt.date.today() + dt.timedelta(days=34)) if sample else (dt.date.today() + dt.timedelta(days=84)); S['B4'].number_format = 'dd mmm yyyy'
    x.label(S, 'A5', 'Currency symbol'); S['B5'] = '$'
    x.label(S, 'A6', 'Total moving budget'); S['B6'] = 2400 if sample else 0
    x.label(S, 'A7', 'Household name'); S['B7'] = 'Okafor family' if sample else ''
    x.grid(S, 4, 7, 2, 2, inputs={2}); x.dv_date(S, 'B4')
    x.label(S, 'A9', 'Rooms (used in Boxes)')
    for i, (r, _) in enumerate(ROOMS):
        S.cell(row=10 + i, column=1, value=r)
    S.cell(row=18, column=1, value='Other')
    x.grid(S, 10, 19, 1, 1, inputs={1})
    TL = x.sheet('Timeline', 'Moving Timeline', 'Due dates calculate from your moving date in Settings.', widths=[10, 14, 58, 14, 14, 10, 14])
    x.headers(TL, 4, ['Days before', 'Stage', 'Task', 'Due date', 'Status', 'Days left', 'Who'])
    tasks = [(84, '12 weeks', t) for t in W12] + [(56, '8 weeks', t) for t in W8] + [(28, '4 weeks', t) for t in W4] + [(7 - i, 'Final week', t) for i, (_, its) in enumerate(FINAL) for t in its] + [(0, 'Moving day', 'Meter readings, final checks, hand over keys')] + [(-i, 'First week', t) for i, (_, its) in enumerate(FIRST7, 1) for t in its[:2]]
    for i, (o, st, t) in enumerate(tasks):
        r = 5 + i
        x.put(TL, r, 1, [[o, st, t]])
        if sample:
            stt = 'Done' if o > 34 else ('In progress' if o > 28 else 'To do')
            if o == 56 and i % 4 == 0:
                stt = 'To do'
            TL.cell(row=r, column=5, value=stt)
    last = 5 + len(tasks) + 15
    for r in range(5, last):
        TL.cell(row=r, column=4, value=f'=IF(A{r}="","",Settings!$B$4-A{r})')
        TL.cell(row=r, column=6, value=f'=IF(D{r}="","",D{r}-TODAY())')
    x.grid(TL, 5, last - 1, 1, 7, inputs={1, 2, 3, 5, 7}, fmt={4: 'ddd dd mmm', 6: '0'})
    x.dv_list(TL, f'E5:E{last-1}', ['To do', 'In progress', 'Done', 'Not needed'])
    x.cf(TL, f'A5:G{last-1}', '$E5="Done"', 'E3F1E8', '5C7A66')
    x.cf(TL, f'A5:G{last-1}', 'AND($D5<>"",$E5<>"Done",$E5<>"Not needed",$F5<0)', 'F8D9D5', '8B1E12', bold=True)
    x.cf(TL, f'A5:G{last-1}', 'AND($D5<>"",$E5<>"Done",$E5<>"Not needed",$F5>=0,$F5<=7)', 'FCEFD0')
    TL.freeze_panes = 'A5'; TL.auto_filter.ref = f'A4:G{last-1}'
    B = x.sheet('Budget', 'Moving Budget Calculator', widths=[30, 30, 14, 14, 14, 10])
    x.headers(B, 4, ['Category', 'Detail', '="Estimated ("&Settings!$B$5&")"', '="Actual ("&Settings!$B$5&")"', 'Difference', 'Paid?'])
    cats = ['Removal company / van hire', 'Packing supplies', 'Packing service', 'Storage', 'Cleaning (old home)', 'Cleaning (new home)', 'Fuel & travel', 'Accommodation', 'Pet / childcare', 'Utility connection fees', 'Deposits', 'Legal / admin fees', 'Insurance', 'New furniture / essentials', 'Takeaways & snacks', 'Contingency', 'Other']
    est = [1350, 180, 0, 0, 220, 0, 60, 0, 90, 60, 0, 0, 0, 300, 60, 140, 0]
    act = [1350, 146, 0, 0, 220, None, 48, 0, 75, 0, None, 0, 0, 412, 54, 0, None]
    for i, c in enumerate(cats):
        r = 5 + i
        B.cell(row=r, column=1, value=c)
        if sample:
            B.cell(row=r, column=3, value=est[i]); B.cell(row=r, column=4, value=act[i]); B.cell(row=r, column=6, value='Yes' if act[i] else None)
        B.cell(row=r, column=5, value=f'=IF(AND(C{r}="",D{r}=""),"",N(C{r})-N(D{r}))')
    tr = 5 + len(cats) + 3
    for r in range(5 + len(cats), tr):
        B.cell(row=r, column=5, value=f'=IF(AND(C{r}="",D{r}=""),"",N(C{r})-N(D{r}))')
    x.grid(B, 5, tr - 1, 1, 6, inputs={1, 2, 3, 4, 6}, fmt={3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00;[Red]-#,##0.00'})
    x.dv_list(B, f'F5:F{tr-1}', ['Yes', 'No']); x.dv_num(B, f'C5:D{tr-1}')
    B.cell(row=tr, column=1, value='TOTAL'); B.cell(row=tr, column=3, value=f'=SUM(C5:C{tr-1})'); B.cell(row=tr, column=4, value=f'=SUM(D5:D{tr-1})'); B.cell(row=tr, column=5, value=f'=C{tr}-D{tr}')
    x.grid(B, tr, tr, 1, 6, fmt={3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00;[Red]-#,##0.00'})
    for c in range(1, 7):
        B.cell(row=tr, column=c).font = B.cell(row=tr, column=c).font.copy(bold=True)
    B.cell(row=tr + 2, column=1, value='Budget set in Settings'); B.cell(row=tr + 2, column=4, value='=Settings!B6')
    B.cell(row=tr + 3, column=1, value='Remaining after actual spend'); B.cell(row=tr + 3, column=4, value=f'=Settings!B6-D{tr}')
    x.grid(B, tr + 2, tr + 3, 1, 4, fmt={4: '#,##0.00;[Red]-#,##0.00'})
    x.chart(B, 'bar', 'H4', Reference(B, min_col=3, max_col=4, min_row=4, max_row=4 + len(cats)), Reference(B, min_col=1, min_row=5, max_row=4 + len(cats)), 'Estimated vs actual', w=16, hgt=11)
    Q = x.sheet('Quotes', 'Moving Quote Comparison', 'The lowest total price is highlighted green.', widths=[24, 14, 14, 12, 12, 14, 12, 10, 30])
    x.headers(Q, 4, ['Company', 'Quote type', '="Price ("&Settings!$B$5&")"', 'Insurance incl.?', 'Packing incl.?', 'Available date?', 'Movers', 'Rating 1-5', 'Notes'])
    if sample:
        x.put(Q, 5, 1, [['Company A', 'Hourly estimate', 1180, 'Basic', 'No', 'Yes', 2, 3, 'Estimate could rise'], ['Company B', 'Fixed', 1350, 'Yes', 'Optional', 'Yes', 3, 5, 'Great reviews, fixed price'],
                        ['Company C', 'Fixed', 1620, 'Yes', 'Yes', 'No', 3, 4, 'Not available on our date'], ['Van hire (DIY)', 'Daily hire', 240, 'Excess applies', 'No', 'Yes', 0, 2, 'Plus fuel; we do lifting']])
    x.grid(Q, 5, 24, 1, 9, inputs=set(range(1, 10)), fmt={3: '#,##0.00'})
    x.dv_list(Q, 'F5:F24', ['Yes', 'No', 'Pending']); x.dv_list(Q, 'H5:H24', ['1', '2', '3', '4', '5'])
    x.cf(Q, 'A5:I24', 'AND($C5<>"",$C5=MIN($C$5:$C$24))', 'DDF0E3', '1F5E37', bold=True)
    Q['A27'] = 'Cheapest quote:'; Q['C27'] = '=IFERROR(INDEX(A5:A24,MATCH(MIN(C5:C24),C5:C24,0)),"")'; Q['A28'] = 'Highest rated:'; Q['C28'] = '=IFERROR(INDEX(A5:A24,MATCH(MAX(H5:H24),H5:H24,0)),"")'
    BX = x.sheet('Boxes', 'Box Inventory', 'Log every box. Priority 1 = unpack on day one.', widths=[9, 18, 46, 10, 10, 10, 10])
    x.headers(BX, 4, ['Box #', 'Room', 'Contents', 'Fragile?', 'Priority', 'Packed?', 'Arrived?'])
    if sample:
        import random
        random.seed(4)
        rows = []
        content = {'Kitchen': ['Open first: kettle, mugs, cutlery', 'Glasses (wrapped)', 'Pans and trays', 'Pantry jars', 'Plates and bowls', 'Small appliances'], 'Living Room': ['Books A–M', 'Books N–Z', 'TV cables & remotes', 'Cushions & throws', 'Photo frames'],
                   'Main Bedroom': ['Bedding (first night)', 'Clothes — winter', 'Clothes — summer', 'Shoes'], 'Bedroom 2': ['Guest bedding', 'Spare-room decor'], 'Bathroom': ['Toiletries & towels', 'Spare toiletries'],
                   'Office': ['Documents file box', 'Monitor + cables', 'Stationery'], 'Kids\' Room': ['Favourites + night light', 'Lego & games', 'Books'], 'Garage / Outdoor': ['Hand tools', 'Garden tools']}
        n = 0
        for room, items in content.items():
            for it in items:
                n += 1
                rows.append([f'{room[0]}{n}', room, it, 'Yes' if any(w in it for w in ['Glass', 'Plates', 'frames', 'Monitor']) else 'No', 1 if any(w in it for w in ['first', 'Bedding (first', 'Toiletries &', 'Documents', 'Favourites']) else random.choice([2, 3]),
                             'Yes' if n <= 24 else 'No', None])
        x.put(BX, 5, 1, rows)
    x.grid(BX, 5, 204, 1, 7, inputs=set(range(1, 8)))
    x.dv_list(BX, 'B5:B204', formula='Settings!$A$10:$A$19'); x.dv_list(BX, 'D5:D204', ['Yes', 'No']); x.dv_list(BX, 'E5:E204', ['1', '2', '3']); x.dv_list(BX, 'F5:G204', ['Yes', 'No'])
    x.cf(BX, 'A5:G204', '$D5="Yes"', 'FCE9E6')
    x.cf(BX, 'A5:G204', '$G5="Yes"', 'E3F1E8')
    BX.freeze_panes = 'A5'; BX.auto_filter.ref = 'A4:G204'
    TR = x.sheet('Transfers', 'Utilities & Services', widths=[26, 20, 16, 16, 16, 18, 14])
    x.headers(TR, 4, ['Service', 'Provider', 'Account no.', 'Stop date (old)', 'Start date (new)', 'Confirmation no.', 'Status'])
    for i, u in enumerate(UTIL + ['Mobile phone', 'Insurance (home/contents)', 'Mail forwarding']):
        TR.cell(row=5 + i, column=1, value=u)
        if sample and i < 6:
            TR.cell(row=5 + i, column=7, value='Booked' if i < 4 else 'To do')
    x.grid(TR, 5, 34, 1, 7, inputs=set(range(1, 8)), fmt={4: 'dd mmm yyyy', 5: 'dd mmm yyyy'})
    x.dv_list(TR, 'G5:G34', ['To do', 'Requested', 'Booked', 'Done', 'Not needed']); x.dv_date(TR, 'D5:E34')
    x.cf(TR, 'A5:G34', '$G5="Done"', 'E3F1E8'); x.cf(TR, 'A5:G34', '$G5="Booked"', 'E6EEF8')
    D = x.sheet('Dashboard', 'Moving Dashboard', widths=[22, 12, 4, 22, 12, 4, 22, 12])
    x.kpi(D, 4, 1, 'DAYS UNTIL MOVING DAY', '=Settings!B4-TODAY()', '0')
    x.kpi(D, 4, 4, 'TIMELINE TASKS DONE', f'=IFERROR(COUNTIF(Timeline!E5:E{last-1},"Done")/COUNTA(Timeline!C5:C{last-1}),0)', '0%')
    x.kpi(D, 4, 7, 'OVERDUE TASKS', f'=COUNTIFS(Timeline!F5:F{last-1},"<0",Timeline!E5:E{last-1},"<>Done",Timeline!E5:E{last-1},"<>Not needed")', '0')
    x.kpi(D, 7, 1, 'BUDGET SPENT', f'=Budget!D{tr}', '#,##0')
    x.kpi(D, 7, 4, 'BOXES PACKED', '=COUNTIF(Boxes!F5:F204,"Yes")&" / "&COUNTA(Boxes!A5:A204)', '@')
    x.kpi(D, 7, 7, 'CHEAPEST QUOTE', '=Quotes!C27', '@')
    x.section(D, 'A11', 'Boxes by room')
    x.headers(D, 12, ['Room', 'Boxes', '', 'Packed'], fill='E0773C')
    for i in range(8):
        r = 13 + i
        D.cell(row=r, column=1, value=f'=Settings!A{10+i}')
        D.cell(row=r, column=2, value=f'=COUNTIF(Boxes!$B$5:$B$204,A{r})')
        D.cell(row=r, column=4, value=f'=COUNTIFS(Boxes!$B$5:$B$204,A{r},Boxes!$F$5:$F$204,"Yes")')
    x.grid(D, 13, 20, 1, 4)
    x.chart(D, 'bar', 'F11', Reference(D, min_col=2, min_row=12, max_row=20), Reference(D, min_col=1, min_row=13, max_row=20), 'Boxes per room', w=14, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)
    return tr, last


SALES = dict(
    name='The Moving House Command Center', price='$14', tagline='Plan, pack, move and settle in — with a colour-coded planner, printable box labels and a moving dashboard that calculates every date for you.',
    cover_text='THE MOVING HOUSE COMMAND CENTER — 50-page planner · Colour box labels & room signs · Excel moving dashboard',
    description="""Moving house means hundreds of tasks, dozens of companies to notify and a mountain of boxes. **The Moving House Command Center** turns all of it into one calm, colour-coded system.

The planner is organised into six stages — Plan, Countdown, Pack, Transfers, Move Day and Settle In — each with its own colour. You get a moving budget planner, a moving-company comparison worksheet, 12-week, 8-week, 4-week and final-week checklists, a moving-day schedule, room-by-room packing lists, a box inventory, address-change, utility and internet transfer checklists, an important-documents list, a moving-day essentials list, cleaning and handover checklists, a new-home inspection checklist, an unpacking priority tracker and a first-seven-days plan.

Printable, colour-coded **box labels and matching door signs** mean movers know exactly where every box goes. And the **Moving Dashboard spreadsheet** calculates every task date from the moving date you enter, totals your budget, highlights the cheapest quote and tracks every box.

A complete example plan for a fictional family shows how everything fits together.""",
    customer='Renters and homeowners preparing to move — families, couples, first-time movers and anyone relocating for work — who want to stay organised, avoid forgotten tasks and keep moving costs under control.',
    benefits=['Know exactly what to do each week from 12 weeks out', 'Stop worrying about forgotten address changes and utilities', 'Compare moving quotes like for like', 'Keep moving costs on budget with automatic totals',
              'Find any item after the move with a numbered box inventory', 'Save time on moving day with colour labels and door signs', 'Keep critical documents and essentials with you', 'Protect your deposit with a cleaning and handover checklist',
              'Catch problems early with a new-home inspection checklist', 'Settle in faster with a first-seven-days plan'],
    included=['50-page Moving House Planner (US Letter + A4)', 'Moving budget planner + calculator', 'Moving timeline (dates calculate automatically in Excel)', '12-week, 8-week, 4-week and final-week checklists', 'Moving-day schedule',
              'Room-by-room packing lists (8 rooms)', 'Box inventory pages', 'Printable colour box labels (9 sets) + 8 room door signs', 'Address change checklist (36 organisations)', 'Utility transfer checklist', 'Internet & services transfer tracker',
              'Moving company comparison worksheet', 'Quote comparison spreadsheet', 'Cleaning & property handover checklist', 'New home inspection checklist + issues log', 'Unpacking priority tracker', 'Important document checklist',
              'Moving-day emergency essentials list', 'First 7 days in the new home checklist', 'Complete example moving plan', 'Editable DOCX forms', 'Moving Dashboard spreadsheet (blank + sample)', 'Quick-Start Guide'],
    how=['Fill in your move overview and enter your moving date in the spreadsheet.', 'Work through the countdown checklists week by week.', 'Print colour labels and log every box as you pack.', 'Use the transfer checklists to notify everyone.', 'On moving day, follow the schedule and handover checklist — then settle in with the first-week plan.'],
    faq=[('Does it work for renters and buyers?', 'Yes — tasks cover both, with notes where they differ.'), ('Is it country-specific?', 'No. Organisation names are generic (e.g. tax authority, postal service) so it works in the USA, UK, Canada and Australia.'),
         ('Can I change the timeline?', 'Yes. In the spreadsheet, edit the “days before” number for any task or add your own.'), ('Do the labels need special paper?', 'No — plain paper and tape work. Full-sheet sticker paper is optional.'),
         ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Moving Planner & Box Label Kit', 'The Ultimate Moving Checklist Binder', 'Stress-Free Moving Planner', 'Relocation Planner + Moving Dashboard', 'House Move Organiser'],
    keywords=['moving checklist printable', 'moving planner', 'moving box labels', 'moving binder', 'packing checklist', 'moving timeline', 'change of address checklist', 'moving budget spreadsheet', 'first home checklist', 'moving tips'],
    pins=['The 12-week moving checklist that keeps you sane', 'Colour-coded box labels: movers will thank you', 'Who to notify when you move: 36-item checklist', 'Moving budget spreadsheet with automatic totals', 'Room-by-room packing lists (printable)',
          'What to pack in your open-first box', 'End-of-tenancy cleaning checklist to protect your deposit', 'New home inspection: check these on day one', 'Your first 7 days in a new home — a simple plan', 'Compare moving quotes like a pro'],
    carousels=['Moving countdown: 12 weeks → move day, one slide per stage', 'Colour label system explained in 5 slides', 'Open-first box: 6 categories, 6 slides', 'Address change checklist by category', 'Inside the planner: 6 colour-coded sections'],
    ads=['Couple carrying boxes: “Moving? Here is your command center.”', 'Labels on boxes close-up: “Every box, in the right room.”', 'Dashboard screenshot: “Enter your moving date. Every task date appears.”', 'Checklist page with pen: “The 12-week moving checklist”', 'Door sign in new home: “Movers know exactly where it goes.”'],
    hooks=['Moving in 12 weeks? Start with this list.', 'The colour trick that makes moving day twice as fast.', 'You will forget to change your address somewhere — unless you use this.', 'What to keep with you on moving day (never in the van).', 'One date. Every moving task scheduled.'],
    upsells=['30-Day Decluttering Challenge (Product 02) — declutter before you pack', 'Complete Homeowner\'s Handbook (Product 04)', 'Family Emergency Information Binder (Product 05)', 'Bundle: New Home Starter Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Moving_House_Planner', 'The 50-page colour-coded moving planner (PDF binder)', docx=True, docx_desc='Editable forms and checklists from the planner')
    lb = labels_doc()
    P.add_doc(lb, 'Box_Labels_and_Room_Signs', 'Printable colour box labels (6 per page) and room door signs')
    qs = quickstart(P, T, 'Welcome to your Moving House Command Center. Set it up in ten minutes, then follow the countdown.',
                    [('Fill in “My move overview”', 'Addresses, dates and key contacts.'), ('Open the Moving Dashboard', 'Enter your moving date in Settings — all task dates appear.'), ('Print the countdown checklists', 'Pin the current week somewhere visible.'),
                     ('Print colour labels', 'One room set at a time as you pack.'), ('Log boxes', 'In the planner or the Boxes tab.')],
                    [('Moving_House_Planner_*.pdf', 'The full planner binder'), ('Box_Labels_and_Room_Signs_*.pdf', 'Colour labels + door signs'), ('Moving_House_Planner_EDITABLE_*.docx', 'Editable forms'),
                     ('Moving_Dashboard_BLANK.xlsx', 'Your spreadsheet'), ('Moving_Dashboard_SAMPLE.xlsx', 'Filled example')],
                    sheet_steps=[('Settings', 'Moving date, currency, budget, rooms.'), ('Timeline', 'Dates calculate automatically; update Status as you go.'), ('Budget & Quotes', 'Totals and cheapest quote update automatically.'), ('Boxes & Transfers', 'Log boxes and services.'), ('Dashboard', 'Your move at a glance.')],
                    tips=['Start 12 weeks out if you can', 'Number boxes by room (K1, K2…)', 'Keep documents and valuables with you', 'Photograph meters at both homes', 'Book internet early'], photo='move1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = P.path('SPREADSHEETS', 'Moving_Dashboard_BLANK.xlsx'), P.path('SPREADSHEETS', 'Moving_Dashboard_SAMPLE.xlsx')
    spreadsheet(False, blank); tr, last = spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Moving_Dashboard_BLANK.xlsx', 'Moving dashboard — blank'); P.add_file('SPREADSHEETS/Moving_Dashboard_SAMPLE.xlsx', 'Moving dashboard — sample data')
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', 34, 'Days until move = 34'), (f'Budget', f'D{tr}', 2305, 'Actual total'), ('Budget', f'C{tr}', 2460, 'Estimated total'), ('Quotes', 'C27', 'Van hire (DIY)', 'Cheapest quote'),
                                    ('Quotes', 'C28', 'Company B', 'Highest rated'), ('Timeline', 'D5', lambda v: v is not None, 'Task date computed'), ('Dashboard', 'D8', '24 / 27', 'Boxes packed')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 84, 'Blank days to move'), ('Budget', f'D{tr}', 0, 'Blank total 0')]))
    pg = wb.find
    pv = Previews(P, T, ['move1', 'move4', 'move6'], P.path('PDF', 'Moving_House_Planner_US_LETTER.pdf'),
                  [pg('How this'), pg('12 weeks before'), pg('Moving budget'), pg('Kitchen & Living'), pg('example — box'), pg('Utility transfer'), pg('Okafor family move'), pg('floor-plan'), pg('emergency essentials')],
                  ['50-page planner', 'Letter + A4', 'Colour box labels', 'Excel dashboard'],
                  ['Colour-coded 6-stage planner', 'Budget planner & calculator', '12/8/4-week & final-week checklists', 'Moving-day schedule', 'Room-by-room packing lists', 'Box inventory', 'Box labels & door signs',
                   'Address, utility & internet transfers', 'Mover & quote comparison', 'Handover & inspection checklists', 'First 7 days plan', 'Moving Dashboard spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Timeline', max_rows=14, max_cols=6, start_row=4, title='Moving_Dashboard.xlsx', col_w=[70, 80, 330, 100, 90, 60]),
                  labels={pg('How this'): 'How it works', pg('12 weeks before'): 'Countdown checklist', pg('Moving budget'): 'Budget planner', pg('Kitchen & Living'): 'Packing lists', pg('example — box'): 'Box inventory example',
                          pg('Utility transfer'): 'Utility transfers', pg('Okafor family move'): 'Example moving plan', pg('floor-plan'): 'Floor-plan sketch', pg('emergency essentials'): 'Emergency essentials',
                          'use_head': 'Every box, in the right room', 'use_sub': 'Colour labels on every box, matching signs on every door, and a plan that tells you what to do each week.',
                          'files': [('PDF', 'Planner — US Letter & A4'), ('PDF', 'Box labels & room signs'), ('DOCX', 'Editable forms'), ('XLSX', 'Moving Dashboard spreadsheet')]})
    pv.build()
    finish(P, 'A complete relocation system: colour-coded 50-page planner, printable box labels and door signs, editable forms and a moving dashboard spreadsheet with automatic dates.',
           '1. Open the Quick-Start Guide.\n2. Enter your moving date in `SPREADSHEETS/Moving_Dashboard_BLANK.xlsx` (Settings tab).\n3. Print the planner and labels and follow the countdown.', SALES, compat=COMPAT)


if __name__ == '__main__':
    build()
