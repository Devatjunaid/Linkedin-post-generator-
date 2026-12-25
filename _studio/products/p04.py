from products.common import *
import datetime as dt

T = Theme(head='DM Serif Display', body='Work Sans', paper='#F7F3EA', ink='#2A2B2D', muted='#6E6A62', accent='#5F7A64', accent2='#A9865A',
          soft='#ECE8DC', line='#D8D1C1', header='rule', cb='square', head_weight=400, radius='2px', head_track='-0.01em', body_size='9.4pt',
          extra_css='.cover .c-title{letter-spacing:-.01em}.dv-num{font-family:var(--head)}')
P = Product(4, '04_HOMEOWNERS_HANDBOOK', "The Complete Homeowner's Handbook",
            'Every warranty, repair, contractor and maintenance task for your home — organised in one permanent binder.', T, '$14', 'Home & Lifestyle')

MONTHLY = ['Test smoke and carbon monoxide alarms (press test button)', 'Check HVAC / furnace filter; replace if dirty', 'Clean kitchen extractor / range hood filter', 'Look under sinks for drips or damp',
           'Run water and flush toilets in unused rooms', 'Test RCD / GFCI outlets with the test button', 'Clean dishwasher filter', 'Check fire extinguisher gauge is in the green', 'Clear drains with hot water / strainers', 'Walk around outside: anything loose or damaged?']
QUARTERLY = ['Replace HVAC filter (or as manufacturer recommends)', 'Clean refrigerator coils / vents (unplug first)', 'Check caulk and grout around baths and showers', 'Inspect washing machine hoses for bulges or cracks',
             'Check window and door locks', 'Clean shower heads and tap aerators', 'Vacuum bathroom extractor fan covers', 'Check for signs of pests (droppings, nests, damage)']
TWICE = [('Spring', ['Book HVAC / air-conditioning service with a qualified technician', 'Check gutters and downpipes from the ground; book cleaning if needed', 'Inspect exterior paint, siding and fences', 'Check outdoor taps and hoses for leaks',
                     'Clean windows and screens', 'Check decks, patios and paths for trip hazards', 'Change smoke-alarm batteries (if not sealed units)', 'Review emergency kit and torch batteries']),
         ('Autumn / Fall', ['Book heating / boiler / furnace service with a qualified technician', 'Gutters cleared of leaves (use a professional for work at height)', 'Drain and store garden hoses; protect outdoor taps', 'Check weather-stripping and draught-proofing',
                            'Check chimney / flue is inspected by a professional (if used)', 'Test heating before cold weather', 'Clear leaves from drains and paths', 'Check loft / attic for damp or pests (visual)'])]
ANNUAL = ['Professional boiler / furnace / heat pump service', 'Chimney sweep and inspection (if applicable)', 'Water heater check by a professional (or per manual)', 'Roof inspection from the ground; professional inspection if concerns',
          'Review home insurance cover and sums insured', 'Update home inventory photos', 'Check all appliance warranties and registrations', 'Deep clean carpets and upholstery', 'Septic tank inspection (if applicable)',
          'Review property tax / rates bill', 'Check attic / loft insulation (visual)', 'Electrical safety inspection as recommended in your area']
SAFE = [('Safe for most homeowners', ['Testing alarms with the test button', 'Replacing HVAC filters', 'Cleaning filters, coils (unplugged) and drains', 'Visual inspections from the ground', 'Resetting a tripped breaker once (if it trips again, call an electrician)', 'Recording meter readings']),
        ('Always call a qualified professional', ['Any gas appliance, gas line or smell of gas', 'Electrical wiring, panels, sockets or fixtures', 'Roof work or anything at height', 'Structural cracks, load-bearing walls or foundations', 'Boiler, furnace and water-heater repairs', 'Asbestos, mould remediation or lead paint'])]
ROOMS = ['Entrance / hall', 'Living room', 'Kitchen', 'Dining room', 'Main bedroom', 'Bedroom 2', 'Bedroom 3', 'Bathroom', 'En-suite / 2nd bath', 'Office', 'Utility / laundry', 'Garage']
APPS = ['Refrigerator / fridge-freezer', 'Oven / range', 'Hob / cooktop', 'Dishwasher', 'Microwave', 'Washing machine', 'Dryer', 'Furnace / boiler', 'Air conditioner / heat pump', 'Water heater', 'Water softener / filter', 'Garage door opener', 'Smoke / CO alarms', 'Security system']
CONTRACTORS = ['Plumber', 'Electrician', 'HVAC / heating engineer', 'Gas-safe / licensed gas fitter', 'Roofer', 'Handyman', 'Painter / decorator', 'Locksmith', 'Pest control', 'Gardener / landscaper', 'Window cleaner', 'Appliance repair', 'Builder / general contractor', 'Carpet / flooring', 'Chimney sweep', 'Gutter cleaning']


def workbook():
    d = Doc(P.info, "The Complete Homeowner's Handbook", T, short="The Complete Homeowner's Handbook")
    d.cover("The Complete *Homeowner's* Handbook", 'A permanent record of your home: property details, appliances, warranties, maintenance schedules, repairs, contractors, projects and the annual review.',
            photo='house2', style='split', kicker='Home Records Binder', note='Profile · Appliances · Maintenance · Repairs · Projects · Review')
    d.page('How to use this handbook', [
        Lead('Your home is probably your largest asset. This handbook keeps everything about it in one place — so you never hunt for a warranty, forget a service or lose a good contractor\'s number again.'),
        Steps([('Start with the Home Profile', 'Record property details, key shut-off locations and room information. It takes about an hour and you only do it once.'),
               ('Register appliances and warranties', 'Note model and serial numbers and when warranties expire. Staple receipts in a pocket at the back.'),
               ('Follow the maintenance schedules', 'Monthly, quarterly, twice-yearly and annual checklists keep small problems small.'),
               ('Log every repair and contractor', 'A repair history adds value when you sell and helps diagnose recurring problems.'),
               ('Plan projects and review yearly', 'Budget improvements and complete the annual home review each year.')], cols=1),
        Callout('Maintenance guidance in this handbook is general. Always follow manufacturer instructions, and use qualified, licensed professionals for any gas, electrical, structural, roofing or height work.', 'Safety first'),
    ], kicker='Introduction')
    d.toc()

    d.divider('Home Profile', 'The essential facts about your property, recorded once and kept up to date.', photo='house1')
    d.page('Home information profile', [
        Cols([Box('Property', [Fields(['Address', '', 'Purchase / move-in date', 'Year built', 'Property type', 'Floor area', 'Lot / plot size', 'Bedrooms / bathrooms'], cols=1)])],
             [Box('Ownership & finance', [Fields(['Owner(s)', 'Mortgage lender', 'Loan / account no.', 'Property tax / rates ref.', 'HOA / management company', 'Title / deed location', 'Survey / inspection report location', 'Home insurer'], cols=1)])]),
        Table([('Utility', 1.3), ('Provider', 1.6), ('Account no.', 1.4), ('Phone / website', 1.6)], rows=0, first_col_bold=True, rowh='0.34in',
              data=[[u, '', '', ''] for u in ['Electricity', 'Gas / heating fuel', 'Water / sewer', 'Internet', 'Waste collection', 'Security / alarm']]),
    ])
    d.page('Property details & systems', [
        Prose('Record what your home is built from and which systems it uses. You will need this for insurance, contractors and when you sell.'),
        Table([('Feature', 1.4), ('Type / material', 1.6), ('Age / installed', 1), ('Last serviced', 1), ('Notes', 1.6)], rows=0, first_col_bold=True, fill=True,
              data=[[f, '', '', '', ''] for f in ['Roof covering', 'Exterior walls / siding', 'Windows', 'Foundation / basement', 'Heating system', 'Cooling system', 'Water heater', 'Electrical panel / consumer unit',
                                                   'Plumbing pipes', 'Insulation (attic / loft)', 'Septic / sewer connection', 'Driveway / paths', 'Fencing', 'Solar / renewables']]),
    ])
    d.page('Key locations & shut-offs', [
        Prose('In an emergency you need to find these fast. Record **where** each one is and add a photo to your phone. Only operate shut-offs you have been shown how to use safely.'),
        Table([('Item', 1.6), ('Location in the home', 2.6), ('Photo on phone', 0.8), ('Notes', 1.6)], rows=0, first_col_bold=True, check_cols={2}, rowh='0.42in',
              data=[[i, '', '', ''] for i in ['Main water shut-off (stopcock)', 'Water meter', 'Electrical panel / fuse box', 'Gas meter & emergency control', 'Boiler / furnace', 'Water heater', 'Outdoor tap isolation',
                                               'Smoke & CO alarms', 'Fire extinguisher / blanket', 'Spare keys', 'Alarm control panel', 'Sump pump (if any)']]),
        Callout('If you smell gas: do not use switches or flames, open windows, leave the property and call your gas emergency number from outside. Never attempt gas repairs yourself.', 'Gas safety'),
    ])
    for i in range(2):
        rs = ROOMS[i * 6:(i + 1) * 6]
        d.page(f'Room inventory ({i + 1}/2)', [
            Prose('Record dimensions and finishes for each room — handy for buying furniture, flooring, blinds and paint.') if i == 0 else Spacer('0'),
            Table([('Room', 1.2), ('Size (L × W)', 0.9), ('Flooring', 1.1), ('Wall colour / code', 1.3), ('Window sizes', 1), ('Light fittings', 1), ('Notes', 1.2)], rows=0, first_col_bold=True, fill=True,
                  data=[[r, '', '', '', '', '', ''] for r in rs] + [['', '', '', '', '', '', '']] * 2),
        ])
    d.page('Paint, finishes & materials record', [
        Prose('Keep leftover paint labelled and record exactly what was used — touch-ups become effortless.'),
        Table([('Room / area', 1.3), ('Surface', 0.9), ('Brand', 1), ('Colour name & code', 1.6), ('Finish', 0.8), ('Date', 0.7), ('Leftover?', 0.6)], rows=12, check_cols={6}, rowh='0.36in'),
        Table([('Other materials (tiles, flooring, worktops)', 2.2), ('Supplier', 1.2), ('Product / code', 1.4), ('Qty spare', 0.7)], rows=5, rowh='0.36in'),
    ])

    d.divider('Appliances & Paperwork', 'Appliance register, warranties, receipts and insurance details.', photo='kitchen1')
    for i in range(2):
        d.page(f'Appliance register ({i + 1}/2)', [
            Prose('Model and serial numbers are usually on a sticker inside the door, on the back or underneath. Photograph the sticker too.') if i == 0 else Spacer('0'),
            Table([('Appliance', 1.5), ('Brand', 0.9), ('Model no.', 1.1), ('Serial no.', 1.1), ('Purchased', 0.8), ('Price', 0.6), ('Warranty ends', 0.9), ('Manual?', 0.55)], rows=0, first_col_bold=True, fill=True, check_cols={7},
                  data=[[a, '', '', '', '', '', '', ''] for a in (APPS[:7] if i == 0 else APPS[7:])] + [['', '', '', '', '', '', '', '']] * (5 if i == 0 else 5)),
        ])

    def appcard(_):
        return Box('Appliance', [Fields(['Appliance', 'Brand / model', 'Serial no.', 'Purchased from', 'Date / price', 'Warranty ends', 'Service contact'], cols=1),
                                 Lines(2, 'Maintenance notes (filters, cleaning, servicing)')])
    for _ in range(2):
        d.page('Appliance detail cards', [Cols([appcard(0), appcard(0)], [appcard(0), appcard(0)], fill=True)] if False else
               [Cols([appcard(0)], [appcard(0)]), Cols([appcard(0)], [appcard(0)])])
    d.page('Warranty & receipt register', [
        Prose('Log every purchase with a warranty. Keep receipts in a plastic pocket behind this page or scan them to a folder named **Home warranties**.'),
        Table([('Item', 1.6), ('Store / supplier', 1.1), ('Purchase date', 0.8), ('Warranty length', 0.8), ('Expires', 0.8), ('Registered?', 0.7), ('Receipt location', 1.2)], rows=18, fill=True, check_cols={5}),
    ])
    d.page('Home insurance information organizer', [
        Cols([Box('Buildings / homeowners policy', [Fields(['Insurer', 'Policy number', 'Renewal date', 'Sum insured / dwelling cover', 'Excess / deductible', 'Claims phone'], cols=1)])],
             [Box('Contents / personal property', [Fields(['Insurer', 'Policy number', 'Renewal date', 'Contents cover amount', 'Excess / deductible', 'High-value items listed?'], cols=1)])]),
        Fields(['Other cover (flood, earthquake, home emergency, boiler cover)', 'Broker / agent & phone', 'Where policy documents are kept', 'Home inventory last updated'], cols=2),
        Table([('Claim date', 0.9), ('Incident', 2), ('Claim no.', 1), ('Amount', 0.8), ('Outcome', 1.4)], rows=5, rowh='0.36in', title='Claims history'),
    ])

    d.page('Home contents inventory (for insurance)', [
        Prose('List higher-value belongings room by room. Photograph or video each room and store the files off-site (cloud or with a relative). Update yearly.'),
        Table([('Item', 1.8), ('Room', 0.9), ('Brand / model / serial', 1.5), ('Purchased', 0.7), ('Value (approx.)', 0.8), ('Photo', 0.5), ('Receipt', 0.55)], rows=18, fill=True, check_cols={5, 6}),
    ])

    d.divider('Maintenance', 'Monthly, quarterly, twice-yearly and annual schedules plus system records.', photo='tools2')
    d.page('Maintenance: what to do yourself — and what not to', [
        Lead('Regular, simple maintenance prevents most expensive repairs. Knowing where to stop is just as important.'),
        Cols([Box(SAFE[0][0], [Checklist(SAFE[0][1])], tone='soft')], [Box(SAFE[1][0], [Checklist(SAFE[1][1])], tone='accent')]),
        Steps([('Use the schedules', 'Tick each task in the month you complete it. Each page covers a full year.'), ('Record system work', 'Log services in the HVAC, plumbing and electrical records.'),
               ('Note anything unusual', 'Write it in the repair history so a professional can see patterns.')], cols=3),
        Callout('Manufacturer instructions take priority over any general schedule. If in doubt, ask a qualified professional.', 'Remember'),
    ])
    MO = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']
    d.page('Monthly maintenance schedule', [
        Fields(['Year'], cols=3),
        Habit(MONTHLY + ['', ''], heads=MO, fill=True, label='Monthly task', lw='4.4fr'),
    ])
    d.page('Quarterly maintenance schedule', [
        Fields(['Year'], cols=3),
        Habit(QUARTERLY + ['', ''], heads=['Q1', 'Q2', 'Q3', 'Q4'], label='Quarterly task', lw='5fr', fill=True),
        Lines(3, 'Notes'),
    ])
    d.page('Twice-yearly maintenance schedule', [
        Fields(['Year'], cols=3),
        Cols(*[[Table([(s, 3), ('Done', 0.6), ('Date', 0.8)], rows=0, data=[[t, '', ''] for t in items] + [['', '', '']] * 2, check_cols={1}, rowh='0.5in')] for s, items in TWICE]),
        Lines(3, 'Notes', fill=True),
    ])
    d.page('Annual maintenance schedule', [
        Table([('Annual task', 3.2), ('DIY / Pro', 0.7), ('Year 1', 0.7), ('Year 2', 0.7), ('Year 3', 0.7), ('Who / cost', 1.2)], rows=0, fill=True,
              data=[[t, 'Pro' if any(w in t for w in ['Professional', 'professional', 'sweep', 'Septic', 'Electrical']) else 'DIY', '', '', '', ''] for t in ANNUAL] + [['', '', '', '', '', '']] * 2),
    ])
    d.page('Seasonal maintenance calendar', [
        Prose('A year at a glance. Add your own reminders (service bookings, insurance renewal, property tax dates).'),
        Calendar(days=12, tasks=None, cols=4, fill=True, label='Month') if False else
        Table([('Month', 0.8), ('Planned maintenance', 3), ('Bookings / reminders', 2)], rows=0, fill=True, first_col_bold=True,
              data=[[m, '', ''] for m in ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']]),
    ])
    d.page('HVAC maintenance record', [
        Fields(['System type', 'Make / model', 'Installed', 'Filter size', 'Filter change interval', 'Service company'], cols=3),
        Table([('Date', 0.8), ('Work done (filter, service, repair)', 2.6), ('By (me / company)', 1.2), ('Cost', 0.6), ('Next due', 0.8)], rows=16, fill=True),
    ])
    d.page('Plumbing inspection log', [
        Cols([Box('Visual checks (every quarter)', [Checklist(['No drips under kitchen and bathroom sinks', 'Toilets do not run after flushing', 'No damp patches on ceilings or walls', 'Washing machine hoses intact',
                                                               'Drains flowing freely', 'Outdoor taps not leaking', 'Water pressure normal', 'Water meter does not move when all taps are off'], compact=True)], tone='soft')],
             [Fields(['Main shut-off location', 'Stopcock tested on', 'Plumber', 'Phone', 'Water heater type / age', 'Pipe material'], cols=1)]),
        Table([('Date', 0.8), ('Area', 1), ('Finding / work done', 2.6), ('By', 1), ('Cost', 0.6)], rows=12, fill=True),
    ])
    d.page('Electrical maintenance record', [
        Callout('Electrical work must be carried out by a qualified, licensed electrician. Homeowner checks here are visual only, plus pressing the built-in test buttons on alarms and RCD/GFCI devices.', 'Safety', 'tip'),
        Cols([Box('Visual checks', [Checklist(['RCD / GFCI test buttons work (monthly)', 'No scorch marks, buzzing or warm sockets', 'No damaged cables or plugs', 'Extension leads not overloaded', 'Outdoor lights working', 'Breakers labelled clearly'], compact=True)], tone='soft')],
             [Fields(['Panel / consumer unit location', 'Panel age / type', 'Last professional inspection', 'Next inspection due', 'Electrician', 'Phone'], cols=1)]),
        Table([('Date', 0.8), ('Issue / work done', 2.8), ('Electrician', 1.2), ('Certificate?', 0.7), ('Cost', 0.6)], rows=9, fill=True, check_cols={3}),
    ])
    d.page('Roof & exterior inspection checklist', [
        Prose('Inspect from the ground with binoculars or a phone camera zoom — **never climb on the roof**. Book a professional if you see damage.'),
        Table([('Area', 1.6), ('What to look for', 2.6), ('Spring', 0.55), ('Autumn', 0.55), ('Notes / action', 1.6)], rows=0, first_col_bold=True, check_cols={2, 3}, fill=True,
              data=[['Roof covering', 'Missing, slipped or cracked tiles/shingles', '', '', ''], ['Flashing & chimney', 'Gaps, leaning, loose mortar', '', '', ''], ['Gutters & downpipes', 'Blockages, sagging, overflow stains', '', '', ''],
                    ['Fascias & soffits', 'Rot, flaking paint, gaps', '', '', ''], ['Exterior walls / siding', 'Cracks, damp, loose panels', '', '', ''], ['Windows & doors', 'Seals, rot, draughts, locks', '', '', ''],
                    ['Foundation (visible)', 'New cracks, standing water nearby', '', '', ''], ['Paths & driveway', 'Trip hazards, drainage', '', '', ''], ['Fences & gates', 'Leaning, rot, hinges', '', '', ''],
                    ['Decks & patios', 'Loose boards, slippery surfaces', '', '', ''], ['Trees near the house', 'Overhanging branches (use a tree surgeon)', '', '', ''], ['Outdoor lighting', 'Working, secure', '', '', '']]),
    ])
    d.page('Pest inspection log', [
        Cols([Box('Common signs', [Checklist(['Droppings in cupboards, attic or garage', 'Gnaw marks on wood, cables or packaging', 'Nests or wasp activity near eaves', 'Ant trails in kitchen', 'Damaged wood or sawdust', 'Unusual smells or sounds'], compact=True)], tone='soft')],
             [Fields(['Pest control company', 'Phone', 'Contract / visit schedule', 'Last treatment'], cols=1), Callout('Keep children and pets away from any treatments and follow the professional\'s instructions.', 'Note')]),
        Table([('Date', 0.8), ('Location', 1.1), ('Sign / pest', 1.4), ('Action taken', 2), ('By', 0.9)], rows=12, fill=True),
    ])
    for i, (title, groups) in enumerate([('Home inspection checklist (1/2)', {'Exterior': ['Roof (from ground)', 'Gutters', 'Walls & siding', 'Windows & frames', 'Doors & locks', 'Paths, drive, steps'],
                                                                             'Kitchen': ['Taps & sink seal', 'Under-sink cupboard', 'Appliances working', 'Extractor fan', 'Worktop & tiles'],
                                                                             'Bathrooms': ['Taps & shower', 'Toilet flush & seal', 'Grout & sealant', 'Extractor fan', 'Signs of mould'],
                                                                             'Living areas': ['Walls & ceilings', 'Floors & stairs', 'Windows open/lock', 'Heating works', 'Sockets (visual)']}),
                                        ('Home inspection checklist (2/2)', {'Bedrooms': ['Windows & locks', 'Walls & ceilings', 'Wardrobes & doors', 'Heating', 'Alarm nearby'],
                                                                             'Attic / loft': ['Insulation (visual)', 'Signs of leaks', 'Signs of pests', 'Ventilation'],
                                                                             'Basement / garage': ['Damp or flooding signs', 'Garage door works', 'Stored chemicals secure', 'Water heater area clear'],
                                                                             'Safety': ['Smoke alarms tested', 'CO alarms tested', 'Extinguisher in date', 'Escape routes clear', 'First-aid kit stocked']})]):
        d.page(title, [
            Prose('Walk through the home once a year (and before buying or selling). Mark each item **OK**, **Watch** or **Fix**.') if i == 0 else Spacer('0'),
            Cols(*[[Table([(g, 2.4), ('OK', 0.4), ('Watch', 0.5), ('Fix', 0.4)], rows=0, data=[[x_, '', '', ''] for x_ in its], check_cols={1, 2, 3}, rowh='0.4in')] for g, its in list(groups.items())[:2]]),
            Cols(*[[Table([(g, 2.4), ('OK', 0.4), ('Watch', 0.5), ('Fix', 0.4)], rows=0, data=[[x_, '', '', ''] for x_ in its], check_cols={1, 2, 3}, rowh='0.4in')] for g, its in list(groups.items())[2:]]),
            Lines(4, 'Items to fix and who will do them', fill=True),
        ])

    d.divider('Repairs & Contractors', 'Repair history, trusted contacts, quote comparisons and emergency numbers.', photo='tools4')
    for i in range(2):
        d.page(f'Repair history ({i + 1}/2)', [
            Table([('Date', 0.75), ('Area / item', 1.1), ('Problem', 1.6), ('Repair done', 1.6), ('Contractor', 1), ('Cost', 0.6), ('Guarantee', 0.7)], rows=18, fill=True),
        ])
    for i in range(2):
        cs = CONTRACTORS[i * 8:(i + 1) * 8]
        d.page(f'Contractor contact directory ({i + 1}/2)', [
            Table([('Trade', 1.3), ('Company / name', 1.5), ('Phone', 1.1), ('Email / website', 1.4), ('Licence / reg. no.', 1), ('Rating', 0.6)], rows=0, first_col_bold=True, fill=True,
                  data=[[c, '', '', '', '', ''] for c in cs] + [['', '', '', '', '', '']] * 4),
        ])
    d.page('Service provider comparison worksheet', [
        Fields(['Job / project', 'Date needed by'], cols=2),
        Table([('Question', 2), ('Provider A', 1.3), ('Provider B', 1.3), ('Provider C', 1.3)], rows=0, first_col_bold=True, fill=True,
              data=[[q, '', '', ''] for q in ['Company & contact', 'Licensed / insured? (ask to see proof)', 'Written quote total', 'What is included', 'What is excluded', 'Start date & duration', 'Deposit required',
                                               'Payment schedule', 'Guarantee on work', 'Reviews / references checked', 'Clean-up & waste removal', 'Permits handled?', 'Overall rating (1–5)']]),
        Fields(['Chosen provider', 'Reason'], cols=2),
    ])
    d.page('Emergency repair contact sheet', [
        Prose('Keep a copy on the fridge or inside a kitchen cupboard door. Fill in your **local** emergency numbers.'),
        Table([('Emergency', 1.6), ('Who to call', 1.6), ('Phone', 1.2), ('Notes / account no.', 1.6)], rows=0, first_col_bold=True, fill=True,
              data=[[e, '', '', ''] for e in ['Emergency services (local number)', 'Gas emergency line', 'Power cut / electricity network', 'Water supplier emergency', 'Emergency plumber', 'Emergency electrician',
                                               'Locksmith', 'Home insurer claims line', 'Home emergency cover', 'Landlord / HOA / management', 'Trusted neighbour', 'Glazier (broken windows)']]),
        Callout('Your safety comes first. Leave the property and call the emergency services if there is any risk of fire, gas leak, flooding near electrics or structural collapse.', 'Safety'),
    ])

    d.divider('Projects & Renovations', 'Plan improvements, set budgets and track every cost.', photo='house3')
    for i in range(2):
        d.page('Home improvement project planner', [
            Cols([Fields(['Project', 'Room / area', 'Goal', 'Target start', 'Target finish', 'Budget'], cols=1)],
                 [Box('Priority', [Checklist(['Safety / urgent', 'Prevents damage', 'Adds value', 'Comfort / style'], compact=True)], tone='soft'), Lines(3, 'Permits or approvals needed?')]),
            Table([('Step / task', 2.6), ('Who', 1), ('Due', 0.8), ('Cost', 0.7), ('Done', 0.5)], rows=10, check_cols={4}, rowh='0.33in'),
            Cols([Lines(4, 'Materials & finishes')], [Lines(4, 'Ideas & inspiration')]),
        ])
    d.page('Project wish list & priorities', [
        Prose('List every improvement you would like to make, then score it. Tackle high-impact, lower-cost projects first.'),
        Table([('Project idea', 2.2), ('Est. cost', 0.8), ('Urgency 1–5', 0.7), ('Value 1–5', 0.7), ('Enjoyment 1–5', 0.8), ('Total', 0.6), ('Target year', 0.8)], rows=16, fill=True),
    ])
    d.page('Renovation budget tracker', [
        Fields(['Project', 'Total budget', 'Contingency (10–20%)'], cols=3),
        Table([('Category', 1.6), ('Budget', 0.8), ('Quote', 0.8), ('Actual', 0.8), ('Difference', 0.8), ('Paid', 0.5)], rows=0, first_col_bold=True, check_cols={5}, fill=True,
              data=[[c, '', '', '', '', ''] for c in ['Design / plans', 'Permits & fees', 'Demolition & waste', 'Labour', 'Materials', 'Fixtures & fittings', 'Appliances', 'Flooring', 'Paint & decorating', 'Electrical (licensed)', 'Plumbing (licensed)',
                                                       'Tool / equipment hire', 'Cleaning', 'Contingency', 'TOTAL']]),
    ])
    d.page('Renovation expense log', [
        Table([('Date', 0.8), ('Supplier / payee', 1.4), ('Item / description', 2), ('Category', 1), ('Amount', 0.7), ('Receipt', 0.55)], rows=20, fill=True, check_cols={5}),
    ])

    d.divider('Annual Home Review', 'Once a year, review the home, the paperwork and next year\'s plan.', photo='house6')
    d.page('Annual home review', [
        Fields(['Year', 'Date completed'], cols=2),
        Cols([Box('Paperwork', [Checklist(['Insurance cover reviewed', 'Warranties checked', 'Home inventory photos updated', 'Property tax / rates checked', 'Contractor list updated', 'Receipts filed'], compact=True)], tone='soft')],
             [Box('Home', [Checklist(['Annual inspection walk-through done', 'Annual maintenance complete', 'Alarms tested and dated', 'Repairs list cleared', 'Emergency contacts checked', 'Shut-off locations confirmed'], compact=True)], tone='soft')]),
        Table([('This year', 1.2), ('Total', 1), ('Notes', 2.6)], rows=0, first_col_bold=True, rowh='0.34in',
              data=[['Maintenance spend', '', ''], ['Repair spend', '', ''], ['Improvement spend', '', ''], ['Utility costs', '', '']]),
        Cols([Lines(4, 'Biggest wins this year', fill=True)], [Lines(4, 'Priorities for next year', fill=True)], fill=True),
    ])
    d.page('Completed example — appliance register & repairs', [
        Callout('Fictional example showing how entries might look.', 'Example', 'example'),
        Table([('Appliance', 1.4), ('Brand', 0.9), ('Model no.', 1.1), ('Purchased', 0.8), ('Warranty ends', 0.9), ('Manual?', 0.55)], rows=0, example=True, check_cols={5}, rowh='0.34in',
              data=[['Fridge-freezer', 'Brand A', 'FF-4021', 'Mar, yr 1', 'Mar, yr 3', '✓'], ['Dishwasher', 'Brand B', 'DW-77', 'Jun, yr 1', 'Jun, yr 3', '✓'], ['Boiler / furnace', 'Brand C', 'HX-30', 'Installed yr 0', 'Yr 7', '✓'], ['Washing machine', 'Brand A', 'WM-8', 'Jan, yr 2', 'Jan, yr 4', '']]),
        Table([('Date', 0.75), ('Area', 0.9), ('Problem', 1.6), ('Repair', 1.6), ('By', 0.9), ('Cost', 0.6)], rows=0, example=True, rowh='0.36in', title='Repair history',
              data=[['12 Feb', 'Kitchen', 'Drip under sink', 'Trap washer replaced', 'Plumber', '85'], ['3 May', 'Exterior', 'Gutter overflowing', 'Gutters cleared', 'Gutter co.', '120'], ['18 Oct', 'Heating', 'Annual service', 'Serviced, no faults', 'Heating eng.', '95']]),
        Habit(['Test smoke & CO alarms', 'Check HVAC filter', 'Clean extractor filter', 'Check under sinks', 'Test RCD / GFCI'], heads=MO, label='Monthly task (example)', lw='4.4fr', ticks={0: range(0, 9), 1: range(0, 9), 2: [1, 4, 7], 3: range(0, 9), 4: [0, 2, 5, 8]}),
        Lines(3, 'Notes', fill=True),
    ], kicker='Example')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    d.page('Sketch & floor plan', [Fields(['Area', 'Scale'], cols=2), GridPaper()], kicker='Notes')
    return d


MAINT = [('Test smoke & CO alarms', 'Safety', 'Monthly', 'DIY'), ('Check / replace HVAC filter', 'Heating & cooling', 'Monthly', 'DIY'), ('Clean extractor hood filter', 'Kitchen', 'Monthly', 'DIY'),
         ('Check under sinks for leaks', 'Plumbing', 'Monthly', 'DIY'), ('Test RCD / GFCI buttons', 'Electrical', 'Monthly', 'DIY'), ('Clean dishwasher filter', 'Kitchen', 'Monthly', 'DIY'),
         ('Clean fridge coils (unplugged)', 'Kitchen', 'Quarterly', 'DIY'), ('Inspect washing machine hoses', 'Plumbing', 'Quarterly', 'DIY'), ('Check bath / shower sealant', 'Bathroom', 'Quarterly', 'DIY'),
         ('Gutter cleaning', 'Exterior', 'Twice yearly', 'Pro'), ('Exterior walk-around inspection', 'Exterior', 'Twice yearly', 'DIY'), ('Air-conditioning service', 'Heating & cooling', 'Annually', 'Pro'),
         ('Boiler / furnace service', 'Heating & cooling', 'Annually', 'Pro'), ('Chimney sweep', 'Exterior', 'Annually', 'Pro'), ('Review home insurance', 'Paperwork', 'Annually', 'DIY'), ('Update home inventory photos', 'Paperwork', 'Annually', 'DIY')]
# days ago last done (sample) -> designed to give known overdue / due-soon counts
AGO = [40, 20, 35, 10, 45, 5, 100, 60, 20, 200, 150, 380, 300, 100, 340, 20]


def spreadsheet(sample, path):
    x = XL(accent='#5F7A64', soft='#ECE8DC', ink='#2A2B2D', accent2='#A9865A')
    x.instructions('Home Maintenance Tracker', 'Track maintenance, appliances and warranties, repairs, contractors and project budgets — with automatic due dates and alerts.', [
        ('Start here', ['1. Settings: enter your home name and currency symbol.', '2. Maintenance: enter the date you last did each task. The next due date, days left and status (OVERDUE / DUE SOON / OK) calculate automatically.',
                        '3. Appliances: enter purchase date and warranty length in months — the expiry date and warranty status calculate automatically.', '4. Repairs: log every repair with cost. Totals by area feed the dashboard.',
                        '5. Contractors: keep trusted contacts with ratings.', '6. Projects: budget vs actual for each improvement project.', '7. Dashboard: overdue tasks, warranties expiring and spending at a glance.']),
        ('Frequencies', ['Monthly = 1 month, Quarterly = 3, Twice yearly = 6, Annually = 12. Choose from the drop-down; add your own tasks at the bottom of the list.']),
        ('Safety', ['Tasks marked Pro should be done by a qualified professional. Never attempt gas, electrical, structural or roof work yourself.'])])
    S = x.sheet('Settings', 'Settings', widths=[30, 22, 4, 18, 10])
    x.label(S, 'A4', 'Home name'); S['B4'] = 'Maple Street house' if sample else ''
    x.label(S, 'A5', 'Currency symbol'); S['B5'] = '$'
    x.label(S, 'A6', '"Due soon" warning (days)'); S['B6'] = 14
    x.label(S, 'A7', 'Warranty warning (days)'); S['B7'] = 90
    x.grid(S, 4, 7, 2, 2, inputs={2}); x.dv_num(S, 'B6:B7')
    x.label(S, 'D4', 'Frequency'); x.label(S, 'E4', 'Months')
    for i, (f, m) in enumerate([('Monthly', 1), ('Quarterly', 3), ('Twice yearly', 6), ('Annually', 12), ('Every 2 years', 24)]):
        S.cell(row=5 + i, column=4, value=f); S.cell(row=5 + i, column=5, value=m)
    x.grid(S, 5, 9, 4, 5)
    x.label(S, 'A10', 'Areas')
    areas = ['Safety', 'Heating & cooling', 'Kitchen', 'Plumbing', 'Electrical', 'Bathroom', 'Exterior', 'Paperwork', 'Garden', 'Other']
    for i, a in enumerate(areas):
        S.cell(row=11 + i, column=1, value=a)
    x.grid(S, 11, 20, 1, 1, inputs={1})
    today = dt.date.today()
    M = x.sheet('Maintenance', 'Maintenance Schedule', 'Enter the date each task was last done. Status updates automatically.', widths=[34, 18, 14, 8, 14, 14, 10, 13, 26])
    x.headers(M, 4, ['Task', 'Area', 'Frequency', 'DIY / Pro', 'Last done', 'Next due', 'Days left', 'Status', 'Notes'])
    N = 60
    for i in range(N):
        r = 5 + i
        if i < len(MAINT):
            t, a, f, w = MAINT[i]
            M.cell(row=r, column=1, value=t); M.cell(row=r, column=2, value=a); M.cell(row=r, column=3, value=f); M.cell(row=r, column=4, value=w)
            if sample:
                M.cell(row=r, column=5, value=today - dt.timedelta(days=AGO[i]))
        M.cell(row=r, column=6, value=f'=IF(OR(E{r}="",C{r}=""),"",EDATE(E{r},IFERROR(VLOOKUP(C{r},Settings!$D$5:$E$9,2,FALSE),12)))')
        M.cell(row=r, column=7, value=f'=IF(F{r}="","",F{r}-TODAY())')
        M.cell(row=r, column=8, value=f'=IF(A{r}="","",IF(E{r}="","NOT STARTED",IF(G{r}<0,"OVERDUE",IF(G{r}<=Settings!$B$6,"DUE SOON","OK"))))')
    x.grid(M, 5, 4 + N, 1, 9, inputs={1, 2, 3, 4, 5, 9}, fmt={5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 7: '0'})
    x.dv_list(M, f'B5:B{4+N}', formula='Settings!$A$11:$A$20'); x.dv_list(M, f'C5:C{4+N}', formula='Settings!$D$5:$D$9'); x.dv_list(M, f'D5:D{4+N}', ['DIY', 'Pro']); x.dv_date(M, f'E5:E{4+N}')
    x.cf(M, f'H5:H{4+N}', f'H5="OVERDUE"', 'F6D5D1', '8A2A1E', bold=True)
    x.cf(M, f'H5:H{4+N}', f'H5="DUE SOON"', 'F8E9C8', '7A5A12', bold=True)
    x.cf(M, f'H5:H{4+N}', f'H5="OK"', 'DCE8DD', '2F5A36')
    M.freeze_panes = 'A5'; M.auto_filter.ref = f'A4:I{4+N}'
    A = x.sheet('Appliances', 'Appliance & Warranty Register', 'Warranty expiry and status calculate from purchase date and warranty months.', widths=[26, 14, 14, 16, 14, 12, 10, 14, 14, 22])
    x.headers(A, 4, ['Appliance', 'Brand', 'Model no.', 'Serial no.', 'Purchase date', '="Price ("&Settings!$B$5&")"', 'Warranty (months)', 'Warranty ends', 'Status', 'Service contact'])
    apps = [('Fridge-freezer', 'Brand A', 'FF-4021', 'SN100231', 400, 1199, 24), ('Dishwasher', 'Brand B', 'DW-77', 'SN55821', 650, 549, 24), ('Washing machine', 'Brand A', 'WM-8', 'SN88812', 100, 699, 36),
            ('Boiler / furnace', 'Brand C', 'HX-30', 'SN4471', 2100, 3200, 84), ('Oven', 'Brand D', 'OV-6', 'SN3390', 1600, 899, 12), ('Air conditioner', 'Brand E', 'AC-12', 'SN7788', 690, 1450, 24), ('Water heater', 'Brand F', 'WH-50', 'SN2211', 1200, 980, 60)]
    NA = 40
    for i in range(NA):
        r = 5 + i
        if sample and i < len(apps):
            n_, b, m, s_, ago, p, w = apps[i]
            x.put(A, r, 1, [[n_, b, m, s_, today - dt.timedelta(days=ago), p, w]])
        A.cell(row=r, column=8, value=f'=IF(OR(E{r}="",G{r}=""),"",EDATE(E{r},G{r}))')
        A.cell(row=r, column=9, value=f'=IF(H{r}="","",IF(H{r}<TODAY(),"Expired",IF(H{r}-TODAY()<=Settings!$B$7,"Expiring soon","Active")))')
    x.grid(A, 5, 4 + NA, 1, 10, inputs={1, 2, 3, 4, 5, 6, 7, 10}, fmt={5: 'dd mmm yyyy', 6: '#,##0.00', 8: 'dd mmm yyyy'})
    x.dv_date(A, f'E5:E{4+NA}'); x.dv_num(A, f'F5:G{4+NA}')
    x.cf(A, f'I5:I{4+NA}', 'I5="Expired"', 'EAE6DE', '6E6A62'); x.cf(A, f'I5:I{4+NA}', 'I5="Expiring soon"', 'F8E9C8', '7A5A12', bold=True); x.cf(A, f'I5:I{4+NA}', 'I5="Active"', 'DCE8DD', '2F5A36')
    A.freeze_panes = 'A5'
    R = x.sheet('Repairs', 'Repair History', widths=[14, 18, 34, 34, 20, 12, 14])
    x.headers(R, 4, ['Date', 'Area', 'Problem', 'Repair done', 'Contractor', '="Cost ("&Settings!$B$5&")"', 'Guarantee until'])
    reps = [(300, 'Plumbing', 'Drip under kitchen sink', 'Trap washer replaced', 'City Plumbing', 85), (220, 'Exterior', 'Gutter overflowing', 'Gutters cleared and resealed', 'Gutter Pros', 120),
            (150, 'Heating & cooling', 'Annual service', 'Serviced, no faults', 'Warm Homes', 95), (90, 'Electrical', 'Outdoor light not working', 'Fitting replaced by electrician', 'Bright Electric', 140),
            (30, 'Kitchen', 'Dishwasher not draining', 'Filter and pump cleared', 'Appliance Fix', 75)]
    NR = 80
    if sample:
        x.put(R, 5, 1, [[today - dt.timedelta(days=a), b, c, d_, e, f] for a, b, c, d_, e, f in reps])
    x.grid(R, 5, 4 + NR, 1, 7, inputs=set(range(1, 8)), fmt={1: 'dd mmm yyyy', 6: '#,##0.00', 7: 'dd mmm yyyy'})
    x.dv_list(R, f'B5:B{4+NR}', formula='Settings!$A$11:$A$20'); x.dv_date(R, f'A5:A{4+NR}'); x.dv_num(R, f'F5:F{4+NR}')
    R.freeze_panes = 'A5'
    C = x.sheet('Contractors', 'Contractor Directory', widths=[22, 24, 16, 28, 18, 10, 30])
    x.headers(C, 4, ['Trade', 'Company / name', 'Phone', 'Email / website', 'Licence / reg. no.', 'Rating 1-5', 'Notes'])
    if sample:
        x.put(C, 5, 1, [['Plumber', 'City Plumbing', '(555) 010-2030', 'cityplumbing.example', 'PL-2231', 5, 'Fast, tidy'], ['Electrician', 'Bright Electric', '(555) 010-4455', 'brightelectric.example', 'EL-9921', 4, ''],
                        ['Heating engineer', 'Warm Homes', '(555) 010-7788', 'warmhomes.example', 'GS-5510', 5, 'Annual service each October']])
    for i, c in enumerate(CONTRACTORS):
        if not sample or i >= 3:
            pass
    x.grid(C, 5, 44, 1, 7, inputs=set(range(1, 8)))
    x.dv_list(C, 'F5:F44', ['1', '2', '3', '4', '5'])
    PJ = x.sheet('Projects', 'Project Budgets', 'Difference turns red when a project goes over budget.', widths=[30, 16, 14, 14, 14, 14, 14])
    x.headers(PJ, 4, ['Project', 'Status', '="Budget ("&Settings!$B$5&")"', '="Actual ("&Settings!$B$5&")"', 'Difference', '% of budget used', 'Target date'])
    if sample:
        x.put(PJ, 5, 1, [['Repaint living room', 'Done', 600, 540], ['Bathroom refresh', 'In progress', 4500, 3100], ['Garden decking', 'Planned', 2800, None], ['Loft insulation top-up', 'Done', 900, 975]])
    for r in range(5, 25):
        PJ.cell(row=r, column=5, value=f'=IF(C{r}="","",C{r}-N(D{r}))')
        PJ.cell(row=r, column=6, value=f'=IF(OR(C{r}="",C{r}=0),"",N(D{r})/C{r})')
    x.grid(PJ, 5, 24, 1, 7, inputs={1, 2, 3, 4, 7}, fmt={3: '#,##0', 4: '#,##0', 5: '#,##0;[Red]-#,##0', 6: '0%', 7: 'dd mmm yyyy'})
    x.dv_list(PJ, 'B5:B24', ['Idea', 'Planned', 'In progress', 'Done', 'On hold']); x.dv_num(PJ, 'C5:D24')
    x.bar(PJ, 'F5:F24')
    PJ['A26'] = 'TOTAL'; PJ['C26'] = '=SUM(C5:C24)'; PJ['D26'] = '=SUM(D5:D24)'; PJ['E26'] = '=C26-D26'
    x.grid(PJ, 26, 26, 1, 5, fmt={3: '#,##0', 4: '#,##0', 5: '#,##0;[Red]-#,##0'})
    D = x.sheet('Dashboard', 'Home Dashboard', widths=[22, 12, 4, 22, 12, 4, 22, 12])
    x.kpi(D, 4, 1, 'OVERDUE TASKS', f'=COUNTIF(Maintenance!H5:H{4+N},"OVERDUE")', '0')
    x.kpi(D, 4, 4, 'DUE SOON', f'=COUNTIF(Maintenance!H5:H{4+N},"DUE SOON")', '0')
    x.kpi(D, 4, 7, 'WARRANTIES EXPIRING', f'=COUNTIF(Appliances!I5:I{4+NA},"Expiring soon")', '0')
    x.kpi(D, 7, 1, 'REPAIRS — LAST 12 MONTHS', f'=SUMIFS(Repairs!F5:F{4+NR},Repairs!A5:A{4+NR},">="&(TODAY()-365))', '#,##0')
    x.kpi(D, 7, 4, 'APPLIANCES REGISTERED', f'=COUNTA(Appliances!A5:A{4+NA})', '0')
    x.kpi(D, 7, 7, 'PROJECT SPEND', '=Projects!D26', '#,##0')
    x.section(D, 'A11', 'Repair spend by area')
    x.headers(D, 12, ['Area', 'Spend', '', 'Tasks'], fill='A9865A')
    for i in range(10):
        r = 13 + i
        D.cell(row=r, column=1, value=f'=Settings!A{11+i}')
        D.cell(row=r, column=2, value=f'=SUMIF(Repairs!$B$5:$B${4+NR},A{r},Repairs!$F$5:$F${4+NR})')
        D.cell(row=r, column=4, value=f'=COUNTIF(Maintenance!$B$5:$B${4+N},A{r})')
    x.grid(D, 13, 22, 1, 4, fmt={2: '#,##0'})
    x.chart(D, 'bar', 'F11', Reference(D, min_col=2, min_row=12, max_row=22), Reference(D, min_col=1, min_row=13, max_row=22), 'Repair spend by area', w=14, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)
    return N, NA, NR


def expected():
    """Compute expected sample values in Python, independent of the spreadsheet."""
    import calendar
    today = dt.date.today()

    def edate(d, m):
        y, mo = divmod(d.month - 1 + m, 12)
        y += d.year; mo += 1
        return dt.date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))
    months = {'Monthly': 1, 'Quarterly': 3, 'Twice yearly': 6, 'Annually': 12}
    over = soon = 0
    for (t, a, f, w), ago in zip(MAINT, AGO):
        left = (edate(today - dt.timedelta(days=ago), months[f]) - today).days
        if left < 0:
            over += 1
        elif left <= 14:
            soon += 1
    return over, soon


SALES = dict(
    name="The Complete Homeowner's Handbook", price='$14', tagline='Your home\'s permanent record — maintenance schedules, appliance and warranty register, repair history, contractors, projects and an annual review, plus a tracker that tells you what is due.',
    cover_text="THE COMPLETE HOMEOWNER'S HANDBOOK — 50-page binder · Maintenance schedules · Home Maintenance Tracker spreadsheet",
    description="""Where is the warranty for the dishwasher? When was the boiler last serviced? Who was that great plumber? **The Complete Homeowner's Handbook** answers all of it — permanently.

This 50-page binder is your home's operating manual. Start with the **Home Profile**: property details, building systems, room inventory, paint colours and — most importantly — where every shut-off is. Then register every **appliance and warranty**, and keep your **insurance details** in one place.

The **maintenance section** gives you monthly, quarterly, twice-yearly and annual schedules, a seasonal calendar, HVAC, plumbing and electrical records, a roof and exterior checklist, a pest log and a full home inspection checklist. All guidance is general and safe, and clearly separates what a homeowner can do from what needs a qualified professional.

Track every **repair**, keep a **contractor directory**, compare quotes like for like, plan **home improvement projects** and control **renovation budgets**. Finish each year with the **annual home review**.

The **Home Maintenance Tracker** spreadsheet calculates next due dates, flags overdue and due-soon tasks, works out when warranties expire and totals repair and project spending on a dashboard.""",
    customer='Homeowners — first-time buyers especially — and long-term renters who want to keep maintenance, warranties, repairs and property information organised in one place.',
    benefits=['Find any warranty, manual or receipt in seconds', 'Never forget a filter change or annual service', 'Know exactly where your water, gas and power shut-offs are', 'Catch small problems before they become expensive', 'Build a repair history that helps when you sell',
              'Keep trusted contractors\' details in one place', 'Compare quotes fairly before hiring', 'Keep renovation budgets under control', 'Understand clearly which jobs need a professional', 'Review your home and paperwork once a year in under an hour'],
    included=["50-page Homeowner's Handbook (US Letter + A4)", 'Home information profile', 'Property details & systems', 'Key locations & shut-offs', 'Room inventory and paint/finishes record', 'Appliance register + appliance detail cards',
              'Monthly, quarterly, twice-yearly and annual maintenance schedules', 'Seasonal maintenance calendar', 'HVAC, plumbing and electrical records', 'Roof & exterior inspection checklist', 'Pest inspection log', 'Home inspection checklist (2 pages)',
              'Repair history', 'Contractor contact directory', 'Service provider comparison worksheet', 'Emergency repair contact sheet', 'Home improvement project planner', 'Project wish list', 'Renovation budget tracker & expense log',
              'Warranty & receipt register', 'Home insurance organizer', 'Annual home review', 'Completed example page', 'Editable DOCX version', 'Home Maintenance Tracker spreadsheet (blank + sample)', 'Quick-Start Guide'],
    how=['Fill in the Home Profile and shut-off locations (about an hour, once).', 'Register appliances and warranties.', 'Enter last-done dates in the tracker — it calculates what is due next.', 'Tick off maintenance as you go and log repairs and contractors.', 'Do the annual home review each year.'],
    faq=[('Does it tell me how to repair things?', 'No. It gives general, safe maintenance routines and records. Gas, electrical, structural, roofing and height work should always be done by qualified professionals.'),
         ('Is it for houses only?', 'It works for houses, apartments, condos and townhouses — skip any pages that do not apply.'), ('Which countries does it suit?', 'It uses neutral terms (e.g. "boiler / furnace", "RCD / GFCI") for the USA, UK, Canada and Australia.'),
         ('Does the spreadsheet work in Google Sheets?', 'Yes — upload the .xlsx and save as Google Sheets. Tested formulas use functions common to Excel, Google Sheets and LibreOffice.'), ('Is anything physical shipped?', 'No — instant digital download.')],
    alt_titles=['Home Maintenance Binder & Tracker', 'The House Manual Planner', 'Homeowner Organizer Binder', 'Home Records & Maintenance Log', 'First Home Binder'],
    keywords=['home maintenance checklist', 'homeowner binder', 'house manual printable', 'home maintenance schedule', 'appliance warranty tracker', 'home inventory', 'first time home buyer', 'home organization binder', 'home repair log', 'home maintenance spreadsheet'],
    pins=['The monthly home maintenance checklist every homeowner needs', 'Where is your water shut-off? Write it down today', 'Home maintenance: what to DIY and what to leave to pros', 'Appliance warranty tracker (never lose a receipt again)', 'Twice-yearly home checklist: spring & autumn',
          'Build a house manual for your home', 'First-time buyer? Start this binder now', 'Compare contractor quotes like a pro', 'Renovation budget tracker that keeps you honest', 'Annual home review in under an hour'],
    carousels=['12 monthly maintenance tasks — one per slide', 'DIY vs call a pro: 6 + 6', 'Inside the handbook: 6 sections', 'Home Profile essentials checklist', 'Spreadsheet: overdue, due soon, OK'],
    ads=['Modern house exterior: "Your home deserves an operating manual."', 'Toolbox flat lay: "Small maintenance, fewer big repairs."', 'Dashboard screenshot: "Know what is overdue at a glance."', 'Binder on kitchen counter: "Every warranty in one place."', 'Shut-off checklist: "Could you find your water shut-off in an emergency?"'],
    hooks=['Could you find your main water shut-off in 30 seconds?', 'The 10-minute monthly routine that protects your biggest asset.', 'Stop losing warranties — here\'s the system.', 'What first-time buyers wish they had recorded on day one.', 'One binder. Every receipt, repair and service.'],
    upsells=['Moving House Command Center (Product 03)', 'Family Emergency Information Binder (Product 05)', 'Ultimate Home Reset System (Product 01)', 'Bundle: New Homeowner Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Homeowners_Handbook', "The Homeowner's Handbook binder (PDF)", docx=True, docx_desc='Editable version of every handbook page')
    qs = quickstart(P, T, "Welcome to your Homeowner's Handbook. Spend an hour setting up the Home Profile once — then the binder and tracker keep everything under control.",
                    [('Complete the Home Profile', 'Property details, systems, rooms and — most importantly — shut-off locations.'), ('Register appliances', 'Model/serial numbers and warranty dates.'),
                     ('Set up the tracker', 'Enter last-done dates in the Maintenance tab.'), ('Follow the schedules', 'Tick tasks monthly, quarterly, twice-yearly and annually.'), ('Log repairs & contractors', 'Every job, every time.')],
                    [('Homeowners_Handbook_*.pdf', 'Printable binder'), ('Homeowners_Handbook_EDITABLE_*.docx', 'Editable version'), ('Home_Maintenance_Tracker_BLANK.xlsx', 'Your tracker'), ('Home_Maintenance_Tracker_SAMPLE.xlsx', 'Filled example')],
                    sheet_steps=[('Settings', 'Home name, currency, warning periods.'), ('Maintenance', 'Enter last-done dates; next due and status calculate.'), ('Appliances', 'Purchase date + warranty months = expiry and status.'),
                                 ('Repairs, Contractors, Projects', 'Log costs and contacts.'), ('Dashboard', 'Overdue, due soon, warranties and spend.')],
                    tips=['Photograph every appliance label', 'Keep receipts in a pocket behind the warranty page', 'Put the emergency contact sheet on the fridge', 'Book annual services at the same time each year', 'Always use licensed pros for gas and electrics'], photo='house2')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = P.path('SPREADSHEETS', 'Home_Maintenance_Tracker_BLANK.xlsx'), P.path('SPREADSHEETS', 'Home_Maintenance_Tracker_SAMPLE.xlsx')
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Home_Maintenance_Tracker_BLANK.xlsx', 'Home maintenance tracker — blank'); P.add_file('SPREADSHEETS/Home_Maintenance_Tracker_SAMPLE.xlsx', 'Home maintenance tracker — sample data')
    over, soon = expected()
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', over, f'Overdue tasks = {over}'), ('Dashboard', 'D5', soon, f'Due soon = {soon}'), ('Dashboard', 'G5', 2, 'Warranties expiring (dishwasher, AC)'),
                                    ('Dashboard', 'A8', 515, 'Repairs last 12 months = 85+120+95+140+75'), ('Dashboard', 'D8', 7, 'Appliances registered'), ('Projects', 'D26', 4615, 'Project actual total'),
                                    ('Appliances', 'I8', 'Active', 'Boiler warranty active'), ('Appliances', 'I9', 'Expired', 'Oven warranty expired'), ('Maintenance', 'H5', lambda v: v in ('OK', 'DUE SOON', 'OVERDUE'), 'Status computed')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank overdue 0'), ('Maintenance', 'H5', 'NOT STARTED', 'Blank status NOT STARTED')]))
    pg = wb.find
    pv = Previews(P, T, ['house2', 'tools2', 'house1'], P.path('PDF', 'Homeowners_Handbook_US_LETTER.pdf'),
                  [pg('How to use'), pg('Key locations'), pg('Appliance register (1'), pg('Monthly maintenance'), pg('what to do yourself'), pg('Roof & exterior'), pg('Contractor contact directory (1'), pg('Renovation budget'), pg('Completed example')],
                  ['50-page binder', 'Letter + A4', 'Editable DOCX', 'Excel tracker'],
                  ['Home information profile', 'Property details & shut-offs', 'Room inventory & paint record', 'Appliance & warranty register', 'Maintenance schedules (4)', 'HVAC, plumbing & electrical records',
                   'Roof, pest & home inspection', 'Repair history', 'Contractor directory', 'Quote comparison', 'Project planner & renovation budget', 'Annual home review'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Maintenance', max_rows=14, max_cols=8, start_row=4, title='Home_Maintenance_Tracker.xlsx', col_w=[230, 120, 90, 60, 90, 90, 60, 90]),
                  labels={pg('How to use'): 'How it works', pg('Key locations'): 'Shut-off locations', pg('Appliance register (1'): 'Appliance register', pg('Monthly maintenance'): 'Monthly schedule', pg('what to do yourself'): 'DIY vs professional',
                          pg('Roof & exterior'): 'Exterior inspection', pg('Contractor contact directory (1'): 'Contractor directory', pg('Renovation budget'): 'Renovation budget', pg('Completed example'): 'Completed example',
                          'use_head': 'Your home, fully documented', 'use_sub': 'Warranties, services, repairs and contractors — recorded once, found in seconds.',
                          'files': [('PDF', 'Handbook — US Letter & A4'), ('DOCX', 'Editable handbook'), ('XLSX', 'Home Maintenance Tracker'), ('PDF', 'Quick-Start Guide')]})
    pv.build()
    finish(P, "A permanent home-records binder: home profile, appliance and warranty register, maintenance schedules and system records, repairs, contractors, projects and annual review — plus a maintenance tracker spreadsheet.",
           '1. Open the Quick-Start Guide.\n2. Print `PDF/Homeowners_Handbook_US_LETTER.pdf` (or A4) and complete the Home Profile.\n3. Open `SPREADSHEETS/Home_Maintenance_Tracker_BLANK.xlsx` and enter last-done dates.', SALES, compat=COMPAT,
           extra='## Safety note\nMaintenance guidance is general. Always follow manufacturer instructions and use qualified, licensed professionals for gas, electrical, structural, roofing and height work.')


if __name__ == '__main__':
    build()
