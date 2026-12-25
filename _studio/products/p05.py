from products.common import *
from engine.docxw import card_grid

T = Theme(head='Archivo', body='Atkinson Hyperlegible', paper='#FFFFFF', ink='#1D2A3A', muted='#5E6B7A', accent='#C23B2A', accent2='#2F5C8A',
          soft='#F6F0EC', line='#DADFE5', header='left', cb='square', head_weight=700, radius='4px', head_track='-0.015em', body_size='9.4pt')
P = Product(5, '05_FAMILY_EMERGENCY_BINDER', 'The Family Emergency Information Binder',
            'Your household\'s critical information, contacts and plans — organised before you ever need them.', T, '$12', 'Home & Lifestyle')

DISCLAIMER = ('This binder is an information organiser. It does not provide medical advice and cannot guarantee safety in any situation. '
              'Always follow instructions from your local emergency services and authorities.')


def member_page(n):
    return [
        Cols([Box('Personal details', [Fields(['Full name', 'Preferred name', 'Date of birth', 'Relationship', 'Mobile phone', 'Email', 'Height / eye / hair colour', 'Distinguishing features'], cols=1)])],
             [Box('Photo', [Raw('<div style="height:1.55in;border:1.5px dashed var(--line);border-radius:4px;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:8pt">Attach a recent photo</div>')]),
              Fields(['School / workplace', 'Address & phone', 'Usual schedule'], cols=1)], widths=[1.5, 1]),
        Box('Health information (as provided by a healthcare professional)', [Fields(['Doctor / clinic & phone', 'Allergies', 'Medical conditions', 'Current medications (name only — see prescription)', 'Mobility, sensory or communication needs', 'Health insurance / ID number'], cols=2)], tone='soft'),
        Fields(['ID / passport number (last 4 digits only)', 'Where ID document is kept', 'Who to contact first', 'Phone'], cols=2),
        Lines(4, 'Other important information (routines, comfort items, languages spoken)', fill=True),
    ]


def workbook():
    d = Doc(P.info, 'Family Emergency Information Binder', T, short='Family Emergency Information Binder')
    d.cover('Family Emergency *Information Binder*', 'Household information, emergency contacts, communication and evacuation plans, supplies, documents and review logs — in one place.',
            photo='emerg1', style='split', kicker='Household Preparedness', badge='Country-neutral', note='Household · Contacts · Plans · Supplies · Documents · Review')
    d.page('How to use this binder', [
        Lead('In an unexpected situation, nobody wants to search for a phone number or a policy document. Fill this binder in once, review it every year, and keep it where every adult in the home can find it.'),
        Steps([('Fill in the quick-reference page first', 'Local emergency numbers, your address and meeting places — then put a copy on the fridge.'),
               ('Complete one information sheet per person and pet', 'Include anyone who depends on you, such as children or older relatives.'),
               ('Agree your plans together', 'Communication plan, meeting places, evacuation routes and who does what.'),
               ('Check supplies and documents', 'Use the inventories and note expiry dates.'),
               ('Practise and review', 'Record practice runs and complete the annual review checklist.')]),
        Callout('Store this binder somewhere safe but easy to grab. Keep a digital copy (encrypted or password-protected) and consider giving a copy of the contacts pages to your out-of-area contact.', 'Storage'),
        Callout(DISCLAIMER, 'Important'),
    ], kicker='Introduction')
    d.toc()
    d.page('Quick reference — keep on the fridge', [
        Box('Local emergency numbers (fill in for your country and area)', [Table([('Service', 1.6), ('Number', 1.2), ('Service', 1.6), ('Number', 1.2)], rows=0, first_col_bold=True, rowh='0.42in',
                                                                            data=[['Emergency services', '', 'Non-emergency police', ''], ['Poison information', '', 'Local authority / council', ''], ['Gas emergency', '', 'Power outage line', ''], ['Water emergency', '', 'Doctor / clinic', '']])], tone='accent'),
        Fields(['Our address', 'Nearest cross street / landmark', 'Home phone', 'Out-of-area contact & phone'], cols=2),
        Cols([Box('Meeting places', [Fields(['Just outside the home', 'In our neighbourhood', 'Outside our area'], cols=1)], tone='soft')],
             [Box('Key locations in the home', [Fields(['Water shut-off', 'Electrical panel', 'Gas shut-off (do not adjust unless trained)', 'First-aid kit', 'Emergency supplies'], cols=1)], tone='soft')]),
        Lines(3, 'Other important information'),
    ], kicker='Quick reference')

    d.divider('Household', 'One information sheet for every person and pet in the home.', photo='family1')
    for i in range(4):
        d.page(f'Household member information — person {i + 1}', member_page(i))
    d.page('Childcare & dependent contacts', [
        Prose('Record everyone who looks after a child or dependent adult, and who is authorised to collect them.'),
        Table([('Dependent', 1.2), ('School / care provider', 1.6), ('Address', 1.6), ('Phone', 1), ('Pick-up policy', 1.2)], rows=5, rowh='0.42in'),
        Table([('Authorised to collect', 1.6), ('Relationship', 1), ('Phone', 1.1), ('For which dependent(s)', 1.6), ('Provider informed?', 0.8)], rows=6, rowh='0.38in', check_cols={4}),
        Lines(3, 'Notes (routines, comfort items, special instructions)', fill=True),
    ])
    d.page('Pet emergency information sheet', [
        Cols(*[[Box(f'Pet {k}', [Fields(['Name', 'Species / breed', 'Colour & markings', 'Age / sex', 'Microchip number', 'Registration / licence'], cols=1),
                                 Raw('<div style="height:1.0in;border:1.5px dashed var(--line);border-radius:4px;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:8pt;margin-top:6px">Attach photo</div>')])] for k in (1, 2)]),
        Fields(['Veterinarian & phone', 'Emergency vet clinic & phone', 'Pet insurance & policy no.', 'Pet-friendly accommodation / boarding', 'Pet carer if we cannot get home', 'Carer phone'], cols=2),
        Lines(3, 'Feeding routine, behaviour notes, medications (as prescribed by your vet)', fill=True),
    ])

    d.divider('Contacts', 'Everyone you might need to call — local and out of the area.', photo='family4')
    d.page('Emergency contact directory', [
        Prose('Write numbers in full, including country/area codes. Mobile phones may be lost or flat — this list is your backup.'),
        Table([('Contact', 1.6), ('Name', 1.4), ('Mobile', 1.1), ('Other phone', 1.1), ('Email', 1.4)], rows=0, first_col_bold=True, fill=True,
              data=[[c, '', '', '', ''] for c in ['Emergency services (local)', 'Police (non-emergency)', 'Fire service (non-emergency)', 'Neighbour 1', 'Neighbour 2', 'Close family 1', 'Close family 2', 'Close friend', 'Employer — adult 1',
                                                  'Employer — adult 2', 'School / childcare', 'Landlord / property manager', 'Local authority', '', '']]),
    ])
    d.page('Out-of-area contact sheet', [
        Lead('During a local emergency, phone lines can be busy and it may be easier to reach someone far away. Every family member calls or messages the out-of-area contact to say where they are.'),
        Cols([Box('Primary out-of-area contact', [Fields(['Name', 'Relationship', 'City / country', 'Mobile', 'Other phone', 'Email', 'Messaging app / username', 'Time zone'], cols=1)], tone='soft')],
             [Box('Backup out-of-area contact', [Fields(['Name', 'Relationship', 'City / country', 'Mobile', 'Other phone', 'Email', 'Messaging app / username', 'Time zone'], cols=1)], tone='soft')]),
        Checklist(['Both contacts know they are our out-of-area contacts', 'Every family member has the numbers saved and written on a contact card', 'Children know how to call or text the contact', 'Contacts have a copy of our household contact list'], title='Set-up checklist'),
        Lines(3, 'Notes', fill=True),
    ])
    d.page('Medical, utility & service contacts', [
        Table([('Service', 1.5), ('Provider / name', 1.6), ('Phone', 1.1), ('Account / patient no.', 1.3), ('Notes', 1.2)], rows=0, first_col_bold=True, fill=True,
              data=[[c, '', '', '', ''] for c in ['Family doctor / GP', 'Dentist', 'Pharmacy', 'Nearest hospital', 'Specialist', 'Veterinarian', 'Electricity supplier', 'Gas / heating supplier', 'Water supplier', 'Internet / phone provider',
                                                  'Home insurer', 'Car insurer / breakdown', 'Plumber', 'Electrician', 'Locksmith']]),
    ])

    d.divider('Plans', 'How you will communicate, where you will meet and how you will leave.', photo='house1')
    d.page('Household communication plan', [
        Steps([('If we are apart', 'Each person messages the family group, then the out-of-area contact.'), ('If phones do not work', 'Go to the agreed meeting place and wait for the agreed time.'),
               ('Keep messages short', 'Texts often get through when calls do not. Save battery.')], cols=3),
        Fields(['Family group chat / app', 'Out-of-area contact', 'Local information sources (radio station, website, app)', 'Local alert / warning system to sign up for'], cols=2),
        Table([('Person', 1.2), ('Mobile', 1.1), ('Usually at (weekdays)', 1.6), ('Phone there', 1.1), ('How they get home', 1.4)], rows=6, rowh='0.4in'),
        Lines(4, 'Code word for collecting children / other agreements', fill=True),
    ])
    d.page('Meeting location planning sheet', [
        Prose('Choose places everyone can find and reach safely. Walk or drive to each one together so everyone knows the way.'),
        *[Box(t, [Fields(['Location', 'Address / description', 'How to get there', 'Wait how long before moving on?'], cols=2)], tone='soft') for t in ['1. Just outside the home (e.g. a specific tree or neighbour\'s gate)', '2. In our neighbourhood (e.g. library, park entrance)', '3. Outside our area (e.g. relative\'s home in another town)']],
        Lines(3, 'Accessibility needs, pets or other considerations', fill=True),
    ])
    d.page('Evacuation planning worksheet (1/2)', [
        Prose('If local authorities advise you to leave, a plan saves time. Follow official instructions on routes and timing.'),
        Cols([Fields(['Destination 1 (friend / family)', 'Address & phone', 'Destination 2', 'Address & phone', 'Pet-friendly option', 'Address & phone'], cols=1)],
             [Fields(['Main route out of the area', 'Alternative route', 'Vehicle(s) & who drives', 'If no vehicle: transport plan', 'Fuel / charging plan', 'Where we listen for official updates'], cols=1)]),
        Table([('Before leaving (if time and it is safe)', 3), ('Who', 1), ('Done', 0.5)], rows=0, check_cols={2}, rowh='0.36in', fill=True,
              data=[[t, '', ''] for t in ['Grab go-bags and this binder', 'Take phones, chargers and power banks', 'Collect pets, carriers and leads', 'Take medications and glasses', 'Lock doors and windows', 'Tell our out-of-area contact where we are going', '', '']]),
    ])
    d.page('Evacuation planning worksheet (2/2)', [
        Table([('Person', 1.2), ('Grabs / carries', 2.2), ('Helps', 1.2), ('Meets at', 1.2)], rows=6, rowh='0.48in', title='Who does what'),
        Table([('If we have', 1), ('We take', 3.2)], rows=0, first_col_bold=True, rowh='0.5in', title='Prioritise by time available',
              data=[['5 minutes', ''], ['15 minutes', ''], ['1 hour', '']]),
        Lines(4, 'Notes (neighbours who may need help, special equipment)', fill=True),
    ])
    for fl in ['Ground floor / main level', 'Upper floor / other level']:
        d.page(f'Home exit route drawing — {fl.lower()}', [
            Prose('Draw the floor plan. Mark **two ways out** of every room, doors, windows, stairs, smoke alarms, fire extinguisher, first-aid kit and utility shut-offs. Use arrows for exit routes.'),
            Fields(['Level', 'Drawn by / date'], cols=2),
            GridPaper(),
            Raw('<div style="display:flex;gap:18px;font-size:8pt;color:var(--muted)"><span><b style="color:var(--accent)">→</b> Exit route</span><span><b>D</b> Door</span><span><b>W</b> Window</span><span><b>S</b> Smoke alarm</span><span><b>E</b> Extinguisher</span><span><b>+</b> First aid</span><span><b>U</b> Utility shut-off</span></div>'),
        ])
    d.page('Household emergency responsibilities chart', [
        Prose('Agree who is responsible for each task, plus a backup. Review when the household changes.'),
        Table([('Responsibility', 2.2), ('Person responsible', 1.3), ('Backup', 1.3), ('Notes', 1.6)], rows=0, first_col_bold=True, fill=True,
              data=[[r, '', '', ''] for r in ['Calls the out-of-area contact', 'Collects children from school / care', 'Takes care of pets', 'Grabs go-bags and this binder', 'Helps a person with extra needs', 'Checks supplies twice a year',
                                               'Tests smoke / CO alarms monthly', 'Keeps phones and power banks charged', 'Updates this binder', 'Checks on neighbours', 'Monitors official updates', '']]),
    ])

    d.divider('Supplies', 'Inventories with quantities and expiry dates.', photo='emerg3')
    d.page('Emergency supply inventory', [
        Prose('Recommended supplies vary by location — check guidance from your local emergency management authority. Record what you have, where it is stored and when to check it.'),
        Table([('Item', 2), ('Qty', 0.5), ('Stored where', 1.3), ('Expiry / check date', 1), ('OK', 0.4)], rows=0, fill=True, check_cols={4},
              data=[[i, '', '', '', ''] for i in ['First-aid kit', 'Torches / flashlights', 'Spare batteries', 'Battery or wind-up radio', 'Power banks', 'Whistle', 'Dust masks', 'Multi-tool', 'Matches / lighter (stored safely)', 'Blankets / emergency blankets',
                                                    'Rain gear', 'Hygiene supplies', 'Bin bags & ties', 'Copies of documents', 'Cash in small notes', 'Spare keys', 'Local map', '', '']]),
    ])
    d.page('Water & food supply tracking', [
        Prose('Rotate stored water and food before it expires. Follow local guidance on how much to store for your household.'),
        Fields(['People in household', 'Pets', 'Storage location'], cols=3),
        Table([('Item', 1.8), ('Qty', 0.6), ('Date stored', 0.9), ('Use / replace by', 1), ('Rotated on', 0.9), ('Notes', 1.2)], rows=16, fill=True),
    ])
    d.page('Flashlight, battery & equipment checklist', [
        Table([('Equipment', 1.8), ('Location', 1.2), ('Battery type', 0.9), ('Spring check', 0.7), ('Autumn check', 0.7), ('Notes', 1.1)], rows=0, check_cols={3, 4}, first_col_bold=True, rowh='0.4in',
              data=[[e, '', '', '', '', ''] for e in ['Torch / flashlight 1', 'Torch / flashlight 2', 'Head torch', 'Radio', 'Power bank 1', 'Power bank 2', 'Smoke alarms', 'CO alarms', 'Fire extinguisher (gauge)', 'Lanterns', '', '']]),
        Callout('Follow manufacturer guidance for storing batteries, fuel and any generator. Never run a generator or fuel-burning heater indoors.', 'Safety'),
    ])
    d.page('Go-bag checklist', [
        Prose('One small bag per person, ready to grab. Personalise for each person\'s needs.'),
        Cols(*[[Table([(f'{who}', 2.2), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in its], check_cols={1}, rowh='0.3in')] for who, its in
               [('Everyone', ['Water bottle', 'Snacks', 'Torch + batteries', 'Phone charger / power bank', 'Change of clothes', 'Rain layer', 'Copy of contact card', 'Hygiene items', 'Cash', 'Medications (as prescribed)', 'Glasses / contact lenses', 'Whistle']),
                ('Children / dependents / pets', ['Comfort item', 'Small game / book', 'Nappies / care items', 'Contact card in pocket', 'Pet food & bowl', 'Pet lead / carrier', 'Pet waste bags', 'Pet records copy', '', '', '', ''])]]),
        Fields(['Bags stored at', 'Last checked'], cols=2),
        Lines(3, 'Personal additions', fill=True),
    ])

    d.divider('Documents & Money', 'Where your important documents, policies and accounts are.', photo='family2')
    d.page('Important document inventory', [
        Prose('Record **where** each original is kept and whether you have a copy. Do not write passwords or full account numbers in this binder.'),
        Table([('Document', 1.8), ('Whose', 0.9), ('Original kept at', 1.4), ('Copy in binder', 0.6), ('Digital copy', 0.6), ('Expires', 0.8)], rows=0, fill=True, check_cols={3, 4},
              data=[[d_, '', '', '', '', ''] for d_ in ['Passports', 'Birth certificates', 'Marriage / civil partnership certificate', 'Driving licences', 'Social security / national insurance cards', 'Property deed / lease', 'Wills & powers of attorney',
                                                        'Insurance policies', 'Vehicle documents', 'Medical / vaccination records', 'Pet records', 'Tax records', 'Bank statements', '', '']]),
    ])
    d.page('Insurance & property information organizer', [
        Table([('Policy', 1.4), ('Insurer', 1.3), ('Policy no.', 1.2), ('Claims phone', 1.1), ('Renewal', 0.8)], rows=0, first_col_bold=True, rowh='0.42in',
              data=[[p_, '', '', '', ''] for p_ in ['Home / buildings', 'Contents / renters', 'Car', 'Life', 'Health', 'Travel', 'Pet', '']]),
        Fields(['Property address', 'Owner / landlord', 'Mortgage lender / letting agent', 'Phone', 'Home inventory (photos/video) stored at', 'Date last updated'], cols=2),
        Lines(3, 'Notes', fill=True),
    ])
    d.page('Emergency expense record', [
        Prose('Keep receipts for any costs during or after an emergency — insurers and assistance programmes may ask for them.'),
        Table([('Date', 0.8), ('Paid to', 1.4), ('Description', 2), ('Amount', 0.8), ('Receipt', 0.55), ('Claimed', 0.55)], rows=18, fill=True, check_cols={4, 5}),
    ])
    d.page('Financial accounts quick list', [
        Callout('List institutions and contact numbers only. Never write passwords, PINs or full account numbers here.', 'Security'),
        Table([('Institution', 1.6), ('Type of account', 1.2), ('Account holder(s)', 1.3), ('Last 4 digits', 0.8), ('Phone', 1.2)], rows=14, fill=True),
    ])

    d.divider('Review & Practice', 'Practise your plans and keep information current.', photo='family3')
    d.page('Emergency practice & review log', [
        Prose('Practise your exit routes and communication plan at least twice a year. Note what went well and what to change.'),
        Table([('Date', 0.8), ('What we practised', 1.8), ('Who took part', 1.3), ('Time taken', 0.7), ('What to improve', 1.8)], rows=14, fill=True),
    ])
    d.page('Annual information review checklist', [
        Fields(['Year', 'Reviewed by', 'Date'], cols=3),
        Cols([Box('Information', [Checklist(['Household member sheets updated', 'New photos added', 'Contact directory checked', 'Out-of-area contacts confirmed', 'School / work details updated', 'Pet information updated', 'Insurance details current'], compact=True)], tone='soft')],
             [Box('Supplies & plans', [Checklist(['Expired food and water replaced', 'Batteries tested / replaced', 'Go-bags checked and resized', 'Meeting places still suitable', 'Exit routes practised', 'Contact cards reprinted', 'Digital copy updated'], compact=True)], tone='soft')]),
        Lines(5, 'Changes made this year', fill=True),
    ])
    d.page('Completed example — communication plan', [
        Callout('Fictional example: the Rivera household (two adults, two children, one dog).', 'Example', 'example'),
        Fields([('Family group chat / app', 'Rivera Family group (messaging app)'), ('Out-of-area contact', 'Aunt Lucia — 2 hours away'), ('Local information sources', 'Local radio + council website'), ('Local alert system', 'Signed up — both adults')], cols=2, example=True),
        Table([('Person', 1.2), ('Mobile', 1.1), ('Usually at (weekdays)', 1.6), ('Phone there', 1.1), ('How they get home', 1.4)], rows=0, example=True, rowh='0.4in',
              data=[['Marco', '(555) 010-2211', 'Office, city centre', '(555) 010-9000', 'Train, then walk'], ['Elena', '(555) 010-3344', 'Primary school (teacher)', '(555) 010-7788', 'Car'], ['Sofia (12)', '(555) 010-5566', 'Secondary school', '(555) 010-4455', 'Bus or Elena collects'],
                    ['Leo (7)', '—', 'Primary school', '(555) 010-7788', 'With Elena'], ['Bruno (dog)', '—', 'Home', '—', 'Neighbour Ana has a key']]),
        Box('Meeting places', [Fields([('Just outside', 'The oak tree by the front gate'), ('Neighbourhood', 'Library main entrance, Park Road'), ('Outside area', 'Aunt Lucia\'s house')], cols=1, example=True)], tone='soft'),
    ], kicker='Example')
    d.page('Completed example — responsibilities & supplies', [
        Table([('Responsibility', 2.2), ('Person responsible', 1.3), ('Backup', 1.3)], rows=0, example=True, rowh='0.36in',
              data=[['Calls the out-of-area contact', 'Elena', 'Marco'], ['Collects children', 'Elena', 'Neighbour Ana'], ['Takes care of Bruno', 'Sofia', 'Marco'], ['Grabs go-bags & binder', 'Marco', 'Sofia'], ['Checks supplies (Mar & Sep)', 'Marco', 'Elena'], ['Tests alarms monthly', 'Sofia', 'Marco']]),
        Table([('Item', 2), ('Qty', 0.5), ('Stored where', 1.3), ('Check date', 1), ('OK', 0.4)], rows=0, example=True, check_cols={4}, rowh='0.36in', title='Supply inventory (excerpt)',
              data=[['First-aid kit', '1', 'Kitchen cupboard', 'Sep', '✓'], ['Torches', '3', 'Hall drawer', 'Sep', '✓'], ['Spare batteries', '12', 'Hall drawer', 'Mar', '✓'], ['Power banks', '2', 'Charging station', 'Monthly', '✓'], ['Wind-up radio', '1', 'Garage shelf', 'Sep', '']]),
        Lines(4, 'What the Riveras learned from their last practice', text='Leo did not know the library meeting place — we walked there together.\nSofia\'s go-bag was too heavy; we moved items to Marco\'s.\nTook 3 minutes to get everyone and Bruno outside.'),
    ], kicker='Example')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    d.page('Binder record', [
        Fields(['Household name', 'Binder completed on', 'Kept at', 'Digital copy stored at', 'Copy given to'], cols=1),
        Table([('Review date', 1), ('Reviewed by', 1.5), ('Pages updated', 2.5)], rows=12, fill=True),
    ], kicker='Notes')
    return d


CARD_CSS = '''.cgrid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:0.2in 0.3in;padding:0.1in 0.2in}
.ecard{border:1.5px dashed #b9c0c8;border-radius:8px;padding:0.09in 0.14in;display:flex;flex-direction:column;gap:3px;overflow:hidden;font-size:7.4pt}
.ecard .eh{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--accent);padding-bottom:3px;margin-bottom:2px}
.ecard .eh b{font-family:var(--head);font-size:9.5pt;color:var(--accent);letter-spacing:.02em;text-transform:uppercase}.ecard .eh span{font-size:6.6pt;color:var(--muted)}
.ecard .er{display:flex;align-items:flex-end;gap:6px;flex:1}.ecard .er label{font-size:6.2pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);white-space:nowrap}
.ecard .er .v{flex:1;border-bottom:1px solid #c5ccd3;min-height:0.17in;font-family:var(--script);font-size:10pt;color:var(--hw);line-height:1}
.cnote{font-size:8pt;color:var(--muted);text-align:center}'''


CARD_ROWS = {True: ['Name', 'Address', 'Home phone', 'Emergency contact 1', 'Phone', 'Emergency contact 2', 'Phone'],
             False: ['Local emergency no.', 'Out-of-area contact', 'Phone', 'Meeting place (near)', 'Meeting place (away)', 'Doctor & phone', 'Allergies / notes']}
CARD_HEAD = {True: 'Emergency contact card', False: 'If we are separated'}


def card(front=True, vals=None):
    vals = vals or {}
    if front:
        rows = ['Name', 'Address', 'Home phone', 'Emergency contact 1', 'Phone', 'Emergency contact 2', 'Phone']
        head = '<b>Emergency contact card</b><span>Keep in wallet or bag</span>'
    else:
        rows = ['Local emergency no.', 'Out-of-area contact', 'Phone', 'Meeting place (near)', 'Meeting place (away)', 'Doctor & phone', 'Allergies / notes']
        head = '<b>If we are separated</b><span>Call or text our contact</span>'
    out = []
    for r in rows:
        v = vals.get(r, '')
        f = '' if v else ' data-field="text"'
        out.append(f'<div class="er"><label>{esc(r)}</label><span class="v"{f}>{esc(v)}</span></div>')
    return f'<div class="ecard"><div class="eh">{head}</div>{"".join(out)}</div>'


def cards_doc():
    th = Theme(**{**T.__dict__, 'extra_css': CARD_CSS})
    d = Doc(P.info, 'Emergency Contact Cards', th, short='Family Emergency Binder — Contact Cards')
    d.cover('Emergency *Contact Cards*', 'Wallet-size cards for every family member — type into the fillable PDF or edit the Word version, then print, cut and fold or laminate.',
            photo='emerg3', style='split', kicker='Family Emergency Information Binder')
    d.page('How to use the contact cards', [
        Steps([('Fill in', 'Type directly into the fillable PDF (free Adobe Acrobat Reader or most browsers), or edit the DOCX in Word / Google Docs. You can also print blank and write by hand.'),
               ('Print', 'Print the front page and back page at 100% scale. For double-sided cards, print the back page on the reverse of the front page.'),
               ('Cut', 'Cut along the dashed lines. Each card is wallet size.'), ('Protect', 'Laminate or use a clear card sleeve. Put one in every wallet, school bag and go-bag.'),
               ('Update', 'Reprint whenever a number changes and at your annual review.')]),
        Callout('For young children, write only what they need (a parent\'s number and the out-of-area contact). Do not include home address on a child\'s card if you prefer not to — use a parent\'s phone instead.', 'Children'),
    ], kicker='Contact cards')
    for front in (True, False, True, False):
        d.custom(f'<div class="cgrid">{"".join(card(front) for _ in range(8))}</div><div class="cnote">{"Fronts" if front else "Backs"} — cut along the dashed lines</div>', cls='nofoot',
                 docx_text=lambda w, f=front: (w.heading('Card fronts' if f else 'Card backs'), card_grid(w, [(CARD_HEAD[f], CARD_ROWS[f])] * 8)))
    ex = {'Name': 'Sofia Rivera', 'Address': '14 Park Road', 'Home phone': '(555) 010-1000', 'Emergency contact 1': 'Elena (mum)', 'Phone': '(555) 010-3344', 'Emergency contact 2': 'Marco (dad)'}
    exb = {'Local emergency no.': '(your local no.)', 'Out-of-area contact': 'Aunt Lucia', 'Phone': '(555) 010-8899', 'Meeting place (near)': 'Oak tree by front gate', 'Meeting place (away)': 'Library, Park Road', 'Doctor & phone': 'Dr Patel (555) 010-6000', 'Allergies / notes': 'None known'}
    d.page('Completed example cards', [
        Callout('Fictional example for the Rivera household.', 'Example', 'example'),
        Raw(f'<div class="cgrid" style="grid-template-rows:2.1in;flex:0">{card(True, ex)}{card(False, exb)}</div>'),
        Lines(4, 'Card checklist', text='One card per wallet, school bag and go-bag.\nOut-of-area contact has a copy.\nReprinted after any change.'),
    ], kicker='Example')
    return d


SALES = dict(
    name='The Family Emergency Information Binder', price='$12', tagline='Contacts, household information, communication and evacuation plans, supplies and documents — organised before you need them.',
    cover_text='FAMILY EMERGENCY INFORMATION BINDER — 40 pages · Fillable PDF · Editable contact cards',
    description="""When something unexpected happens, the last thing you want is to search for a phone number, a policy document or the name of your child's doctor. **The Family Emergency Information Binder** puts your household's critical information in one place.

This 40-page, country-neutral binder includes a one-page **quick-reference sheet** for the fridge, **information sheets** for each household member and pet, an **emergency contact directory**, an **out-of-area contact** sheet, a **household communication plan**, **meeting locations**, **evacuation planning worksheets** and **exit-route drawing pages**.

Keep track of **emergency supplies**, **water and food** expiry dates, torches and batteries, and go-bags. Record where your **important documents** and **insurance policies** are, log **emergency expenses**, assign **household responsibilities**, and keep a **practice and review log**.

Includes **wallet-size emergency contact cards** (fillable PDF + editable Word), completed fictional examples, and a fillable PDF version of the whole binder so you can type instead of writing.

This is an information organiser — it does not give medical advice and cannot guarantee safety. Always follow your local emergency services and authorities. Local numbers are left blank so it works in any country.""",
    customer='Parents, carers, couples, multigenerational households and anyone who wants their family\'s essential information and plans organised and easy to find.',
    benefits=['Find any critical number or document in seconds', 'Give babysitters, carers and relatives the information they need', 'Agree a family communication plan before it is needed', 'Know where everyone meets if you are separated',
              'Plan exit routes from every room', 'Keep supplies in date with simple tracking', 'Know where every important document is kept', 'Make sure everyone knows their role', 'Wallet cards for every family member', 'Review everything once a year in under an hour'],
    included=['40-page binder (US Letter + A4)', 'Fillable PDF version (type into the fields)', 'Quick-reference fridge sheet', 'Household member information sheets (4)', 'Childcare & dependent contacts', 'Pet emergency information sheet', 'Emergency contact directory',
              'Out-of-area contact sheet', 'Medical, utility & service contacts', 'Household communication plan', 'Meeting location planning sheet', 'Evacuation planning worksheets (2)', 'Home exit-route drawing pages (2)', 'Household responsibilities chart',
              'Emergency supply inventory', 'Water & food supply tracking', 'Flashlight, battery & equipment checklist', 'Go-bag checklist', 'Important document inventory', 'Insurance & property organizer', 'Emergency expense record', 'Financial accounts quick list',
              'Practice & review log', 'Annual review checklist', 'Completed examples', 'Emergency contact cards (fillable PDF + DOCX)', 'Editable DOCX binder', 'Quick-Start Guide'],
    how=['Fill in the quick-reference sheet and put a copy on the fridge.', 'Complete a sheet for each person and pet.', 'Agree your communication plan, meeting places and exit routes together.', 'Check supplies and documents.', 'Print contact cards for every wallet and bag, and review yearly.'],
    faq=[('Which country is it for?', 'Any. Emergency numbers and local authorities are blank fields — fill in your own.'), ('Can I type into it?', 'Yes. A fillable PDF version and editable DOCX files are included.'),
         ('Does it include medical instructions?', 'No. It provides spaces to record information given by healthcare professionals, but it does not give medical advice.'), ('Is it safe to store personal information?', 'Store the binder securely. It advises never writing passwords, PINs or full account numbers.'),
         ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Family Emergency Binder Printable', 'Household Emergency Planner', 'In Case of Emergency Binder', 'Family Preparedness Organiser', 'Emergency Information Kit'],
    keywords=['emergency binder', 'family emergency plan', 'in case of emergency binder', 'emergency contact list printable', 'household binder', 'evacuation plan template', 'emergency preparedness checklist', 'important documents organizer', 'family organizer', 'go bag checklist'],
    pins=['Make a family emergency binder this weekend', 'Printable emergency contact cards for every wallet', 'Family communication plan: 3 simple rules', 'Draw your home exit routes (printable)', 'Important documents: where is the original?',
          'Go-bag checklist for every family member', 'Out-of-area contact: why every family needs one', 'Emergency supplies inventory with expiry tracking', 'Babysitter info sheet that covers everything', 'Annual family preparedness review'],
    carousels=['5 steps to a family emergency binder', 'Communication plan in 4 slides', 'What goes on a wallet emergency card', 'Inside the binder: 6 sections', 'Annual review checklist'],
    ads=['Binder on kitchen counter: "Everything in one place — before you need it."', 'Contact card close-up: "A card in every wallet."', 'Exit-route drawing page: "Two ways out of every room."', 'Quick-reference sheet on fridge: "Your family\'s one-page plan."', 'Supply flat lay: "Know what you have and when it expires."'],
    hooks=['If your phone died right now, could you call your family?', 'Does your babysitter know where the water shut-off is?', 'The one contact every family should have outside their town.', 'Fill this in once. Review it once a year.', 'Where is your passport — really?'],
    upsells=['Complete Homeowner\'s Handbook (Product 04)', 'Pet Sitter Information Pack (Product 09)', 'Household Money Management Workbook (Product 13)', 'Bundle: Organised Family Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Family_Emergency_Binder', 'The 40-page family emergency information binder', docx=True, docx_desc='Editable binder pages', fillable=True)
    cd = cards_doc()
    P.add_doc(cd, 'Emergency_Contact_Cards', 'Wallet-size emergency contact cards (8 per page)', docx=True, docx_desc='Editable contact cards', fillable=True)
    qs = quickstart(P, T, 'Welcome. This binder works best when it is filled in, agreed as a family and reviewed once a year. Start with the quick-reference page — it is the single most useful sheet.',
                    [('Fill in the quick-reference page', 'Local emergency numbers, address and meeting places. Copy it for the fridge.'), ('Complete the household sheets', 'One per person and pet.'),
                     ('Agree your plans', 'Communication plan, meeting places, exit routes, responsibilities.'), ('Check supplies & documents', 'Use the inventories.'), ('Print contact cards', 'One for every wallet, school bag and go-bag.')],
                    [('Family_Emergency_Binder_*.pdf', 'Printable binder'), ('Family_Emergency_Binder_*_FILLABLE.pdf', 'Type-in version'), ('Emergency_Contact_Cards_*.pdf', 'Wallet cards (also fillable)'),
                     ('*_EDITABLE_*.docx', 'Editable Word versions')],
                    tips=['Keep the binder somewhere easy to grab', 'Never write passwords or PINs', 'Give a copy of contacts to your out-of-area contact', 'Practise exit routes twice a year', 'Review every year on a memorable date'],
                    faq=[('How do I type into the PDF?', 'Open the FILLABLE file in Adobe Acrobat Reader (free) or a modern browser and click into any field.'), ('Can I add more people?', 'Print extra copies of the member page or duplicate it in the DOCX.')], photo='emerg1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    pg = wb.find
    pv = Previews(P, T, ['emerg1', 'family4', 'emerg3'], P.path('PDF', 'Family_Emergency_Binder_US_LETTER.pdf'),
                  [pg('Quick reference'), pg('person 1'), pg('Out-of-area'), pg('communication plan'), pg('exit route drawing — ground'), pg('supply inventory'), pg('Important document'), pg('Completed example — communication'), pg('responsibilities chart')],
                  ['40-page binder', 'Fillable PDF', 'Contact cards', 'Country-neutral'],
                  ['Quick-reference fridge sheet', 'Household member sheets', 'Pet emergency sheet', 'Emergency contact directory', 'Out-of-area contact', 'Communication plan', 'Meeting places',
                   'Evacuation worksheets', 'Exit-route drawing pages', 'Supply, food & water tracking', 'Document & insurance organizer', 'Wallet contact cards'],
                  labels={pg('Quick reference'): 'Quick-reference sheet', pg('person 1'): 'Household member sheet', pg('Out-of-area'): 'Out-of-area contact', pg('communication plan'): 'Communication plan', pg('exit route drawing — ground'): 'Exit-route drawing',
                          pg('supply inventory'): 'Supply inventory', pg('Important document'): 'Document inventory', pg('Completed example — communication'): 'Completed example', pg('responsibilities chart'): 'Responsibilities chart',
                          'use_head': 'Ready before you need it', 'use_sub': 'Contacts, plans and documents in one binder — and a contact card in every wallet.',
                          'files': [('PDF', 'Binder — Letter & A4 (+ fillable)'), ('PDF', 'Contact cards (fillable)'), ('DOCX', 'Editable binder & cards'), ('PDF', 'Quick-Start Guide')]})
    pv.build()
    finish(P, 'A country-neutral family emergency information binder with household sheets, contacts, communication and evacuation plans, supply and document inventories, plus fillable wallet contact cards.',
           '1. Open the Quick-Start Guide.\n2. Fill in `PDF/Family_Emergency_Binder_US_LETTER_FILLABLE.pdf` (or A4) on screen, or print and write.\n3. Print `Emergency_Contact_Cards` for every family member.', SALES,
           extra='## Important\n' + DISCLAIMER)


if __name__ == '__main__':
    build()
