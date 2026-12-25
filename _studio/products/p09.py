from products.common import *

T = Theme(head='Lexend', body='Source Sans 3', paper='#FFFFFF', ink='#1F2D2E', muted='#627070', accent='#2E6E73', accent2='#C98B3E',
          soft='#EEF4F3', line='#D8E2E1', header='left', cb='square', head_weight=600, radius='8px', head_track='-0.015em', body_size='9.6pt')
P = Product(9, '09_PET_SITTER_INFORMATION_PACK', 'The Professional Pet Sitter Information Pack',
            '20 professional forms that hand over everything a sitter needs — in dog, cat and small-pet editions.', T, '$10', 'Pets')

MED = ('Medication must only be given exactly as written by the owner and as shown on the pharmacy or vet label. The sitter should not change doses or give any '
       'medication that is not listed here. Contact the vet with any questions or if a dose is missed, refused or vomited.')
PHOTO_BOX = '<div style="height:{h};border:1.5px dashed var(--line);border-radius:8px;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:8pt">Attach a recent photo</div>'

SP = {
    'dog': dict(label='Dog', noun='dog', nouns='dogs', photo='dog13', photo2='sitter1', cover='dog9', file='Dog',
                walk_title='Walking instructions',
                walk=lambda: [
                    Fields(['Walks per day', 'Usual times', 'Usual length / duration', 'Preferred routes', 'Lead / harness used', 'Where lead, harness & bags are kept'], cols=2),
                    Table([('Question', 2.6), ('Yes', 0.45), ('No', 0.45), ('Details', 2.3)], rows=0, check_cols={1, 2}, rowh='0.36in',
                          data=[[q, '', '', ''] for q in ['Allowed off lead?', 'Reliable recall?', 'Pulls on the lead?', 'Reacts to other dogs?', 'Reacts to people, bikes or traffic?', 'Chases wildlife / cats?', 'Eats things on walks?', 'Needs a muzzle on walks?']]),
                    Cols([Box('Places to avoid', [Lines(3)])], [Box('After the walk', [Lines(3, 'e.g. wipe paws, check for ticks, towel dry')])]),
                    Callout('Use a well-fitted lead and ID tag on every walk. In hot weather walk early or late, avoid hot pavements and carry water.', 'Walk safety'),
                    Lines(2, 'Other walking notes', fill=True),
                ],
                behaviour=['Comfortable being left alone (how long?)', 'Barks at noises / doorbell', 'Jumps up at people', 'Guards food, toys or places', 'Afraid of loud noises (fireworks, storms)', 'Chews household items', 'Tries to escape / door-dashes', 'Good with children', 'Good with other dogs', 'Good with cats / small pets'],
                visit=['Greet & check overall wellbeing', 'Fresh water', 'Feed as instructed', 'Walk / toilet break', 'Pick up after dog (garden)', 'Medication (if listed)', 'Play / enrichment', 'Check doors, gates & windows', 'Lights / heating as agreed', 'Send update to owner'],
                toys=['Favourite toys', 'Favourite games', 'Treats allowed for play/training', 'Chews allowed', 'Words / cues the dog knows', 'Things the dog dislikes']),
    'cat': dict(label='Cat', noun='cat', nouns='cats', photo='cat8', photo2='cat5', cover='cat1', file='Cat',
                walk_title='Litter, access & grooming instructions',
                walk=lambda: [
                    Fields(['Number of litter trays & locations', 'Litter type & where spare litter is kept', 'How often to scoop', 'How to dispose of waste', 'Indoor only or outdoor access?', 'Cat flap: locked / unlocked / times'], cols=2),
                    Table([('Question', 2.6), ('Yes', 0.45), ('No', 0.45), ('Details', 2.3)], rows=0, check_cols={1, 2}, rowh='0.36in',
                          data=[[q, '', '', ''] for q in ['Will try to slip out of doors?', 'Allowed in the garden (supervised)?', 'Must be kept in at night?', 'Usually comes home when called / shaken treats?', 'Uses a scratching post (location noted)?', 'Needs brushing (how often)?', 'Hides when strangers visit (where)?', 'Windows must be kept closed or screened?']]),
                    Cols([Box('Normal toileting (what is usual)', [Lines(3)])], [Box('Grooming notes', [Lines(3)])]),
                    Callout('Tell the owner if the cat has not used the litter tray, has diarrhoea, is straining, or has not eaten within the time agreed. A cat straining to urinate needs urgent veterinary attention.', 'Watch for'),
                    Lines(2, 'Other care notes', fill=True),
                ],
                behaviour=['Comfortable being handled / picked up', 'Likes to be stroked (where?)', 'Hides when people visit', 'Swats or bites when overstimulated', 'Afraid of loud noises', 'Scratches furniture', 'Tries to escape / door-dashes', 'Good with children', 'Good with other cats', 'Good with dogs / small pets'],
                visit=['Greet & check overall wellbeing', 'Fresh water (all bowls/fountains)', 'Feed as instructed & remove old wet food', 'Scoop litter trays', 'Medication (if listed)', 'Play session', 'Check cat is indoors / accounted for', 'Check doors & windows', 'Lights / heating as agreed', 'Send update to owner'],
                toys=['Favourite toys', 'Favourite games', 'Treats allowed', 'Favourite resting spots', 'Hiding spots', 'Things the cat dislikes']),
    'small': dict(label='Small Pet', noun='pet', nouns='pets', photo='gpig2', photo2='gpig1', cover='rabbit1', file='Small_Pet',
                  walk_title='Enclosure, cleaning & handling instructions',
                  walk=lambda: [
                      Fields(['Species (rabbit, guinea pig, hamster, etc.)', 'Enclosure location', 'Spot-clean: what & how often', 'Full clean: what & how often', 'Bedding type & where it is kept', 'Where to dispose of waste'], cols=2),
                      Table([('Question', 2.6), ('Yes', 0.45), ('No', 0.45), ('Details', 2.3)], rows=0, check_cols={1, 2}, rowh='0.36in',
                            data=[[q, '', '', ''] for q in ['OK to handle / pick up?', 'Needs time out of the enclosure (where & how long)?', 'Outdoor run used (when)?', 'Must be secured at night?', 'Room temperature needs (no draughts / direct sun)?', 'Shares an enclosure with a companion?', 'Water bottle or bowl (check it flows)?', 'Any escape-prone spots?']]),
                      Cols([Box('How to handle safely', [Lines(3, 'Owner\'s instructions')])], [Box('What is normal (eating, droppings, activity)', [Lines(3)])]),
                      Callout('Small pets can become unwell quickly. Contact the owner and vet promptly if the pet stops eating, stops passing droppings, seems lethargic or is breathing with difficulty.', 'Watch for'),
                      Lines(2, 'Other care notes', fill=True),
                  ],
                  behaviour=['Comfortable being handled', 'Likes to be stroked (where?)', 'Hides when people are near', 'May nip when handled', 'Startled by loud noises', 'Chews enclosure / cables when out', 'Tries to escape', 'Good with children (supervised)', 'Gets on with cage-mate(s)', 'Must be kept away from other pets'],
                  visit=['Check pet(s) are bright & active', 'Fresh water (bottle flows)', 'Hay / food as instructed', 'Fresh foods as listed by owner', 'Spot-clean enclosure', 'Medication (if listed)', 'Supervised time out (if agreed)', 'Check enclosure is secure', 'Room temperature OK', 'Send update to owner'],
                  toys=['Favourite toys / chews', 'Hideaways', 'Favourite treats allowed', 'Activities out of the enclosure', 'Things that frighten the pet', 'Signs of contentment']),
}

FORMS = ['Pet owner information', 'Individual pet profile', 'Feeding instructions', 'Daily routine', None, 'Behaviour & personality profile', 'Favourite activities & toys', 'House rules & boundaries',
         'Medication record', 'Veterinary contact information', 'Emergency contacts', 'Allergies & dietary restrictions', 'Home access instructions', 'Daily visit checklist',
         'Pet update report', 'Incident record', 'Key handover checklist', 'Return-home checklist', 'Multi-pet household sheet', 'Pet sitter handover summary']


def pack(kind):
    s = SP[kind]
    nn = s['noun']
    d = Doc(P.info, f'Pet Sitter Information Pack — {s["label"]} Edition', T, short=f'Pet Sitter Information Pack · {s["label"]} Edition')
    d.cover(f'Pet Sitter *Information Pack*', f'{s["label"]} edition — 20 forms that give your sitter everything they need: routines, feeding, health, home access, emergencies and daily updates.',
            photo=s['cover'], style='split', kicker='Professional Pet Sitter Pack', badge=f'{s["label"]} edition', note='Owner · Pet · Care · Health · Home · Visits · Handover')
    d.page('How to use this pack', [
        Lead(f'Fill these forms in before you go away and leave them with your sitter — printed in a folder, or as a completed fillable PDF. A good handover means fewer phone calls and a happier {nn}.'),
        Cols([Box('For owners', [Steps([('Fill in the essentials first', 'Owner information, pet profile, vet and emergency contacts.'), ('Add the care details', 'Feeding, routine, medication, house rules and home access.'),
                                        ('Finish with the summary', 'The one-page handover summary goes at the front of the folder.'), ('Walk through it together', 'Meet the sitter, show them around and hand over keys using the checklist.')], cols=1)], tone='soft')],
             [Box('For sitters', [Steps([('Read everything before the first visit', 'Ask about anything unclear.'), ('Use the daily visit checklist', 'Tick each task on every visit.'), ('Send updates', 'Use the update report template or message the owner.'),
                                         ('Record anything unusual', 'Use the incident record and contact the owner straight away.')], cols=1)], tone='soft')]),
        Callout('Keep alarm codes, safe codes and passwords off paper where possible — share them privately and fill in only where they are kept. Store completed forms securely and destroy old copies.', 'Privacy'),
        Callout(MED, 'Medication'),
    ], kicker='Start here')
    d.toc()
    forms = FORMS[:]
    forms[4] = s['walk_title']
    d.divider('Owner, Pet & Care', f'Who you are, who your {nn} is, and how to care for them.', photo=s['photo'])
    d.page('1 · Pet owner information form', [
        Cols([Box('Owner(s)', [Fields(['Owner name(s)', 'Mobile', 'Second contact number', 'Email', 'Home address'], cols=1)])],
             [Box('While we are away', [Fields(['Leaving on (date & time)', 'Returning on (date & time)', 'Destination / accommodation', 'Contact number while away', 'Time zone difference'], cols=1)])]),
        Box('Sitter details', [Fields(['Sitter name', 'Sitter phone', 'Visits per day / overnight stays', 'Visit times', 'Agreed fee & payment method', 'Agreed start & end dates'], cols=2)], tone='soft'),
        Fields(['Preferred update method (text, photo, call)', 'Update frequency', 'Best time to contact us', 'Contact us immediately if...'], cols=2),
        Lines(3, 'Anything else the sitter should know', fill=True),
    ], kicker='Owner, Pet & Care')
    d.page('2 · Individual pet profile', [
        Cols([Fields(['Pet\'s name', 'Nickname(s)', 'Species / breed', 'Date of birth / age', 'Sex & neutered?', 'Colour & markings', 'Weight (as last recorded by vet)'], cols=1)],
             [Raw(PHOTO_BOX.format(h='1.9in')), Fields(['Microchip number', 'ID tag / registration', 'Insurance provider & policy no.'], cols=1)], widths=[1.4, 1]),
        Fields(['Personality in three words', 'Health conditions (as diagnosed by vet)', 'Vaccinations up to date? (date)', 'Parasite treatment last given (date)'], cols=2),
        Lines(3, 'What a "normal day" looks like for this pet', fill=True),
    ])
    feed_rows = [['Breakfast', '', '', '', ''], ['Midday', '', '', '', ''], ['Evening', '', '', '', ''], ['Other', '', '', '', '']]
    if kind == 'small':
        feed_rows = [['Hay (unlimited?)', '', '', '', ''], ['Pellets / nuggets', '', '', '', ''], ['Fresh vegetables / greens', '', '', '', ''], ['Other', '', '', '', '']]
    d.page('3 · Feeding instructions', [
        Prose('Please write food types and amounts exactly as you feed them. The sitter should follow these instructions and not change food or amounts.'),
        Table([('Meal / item', 1.2), ('Food (brand & type)', 1.6), ('Amount (owner-specified)', 1.2), ('Time', 0.7), ('Notes', 1.4)], rows=0, first_col_bold=True, rowh='0.5in', data=feed_rows),
        Fields(['Where food is stored', 'Where bowls / feeders are', 'Spare food location', 'Water: bowl / fountain / bottle — refresh how often?'], cols=2),
        Cols([Box('Treats allowed (and how many)', [Lines(3)])], [Box('Foods that must NOT be given', [Lines(3)])]),
        Lines(2, 'If the pet does not eat, please...', fill=True),
    ])
    rt = [['Morning'], ['Mid-morning'], ['Midday'], ['Afternoon'], ['Evening'], ['Bedtime'], ['Overnight']]
    d.page('4 · Daily routine sheet', [
        Table([('Time of day', 1.1), ('Usual time', 0.8), ('What happens', 2.6), ('Notes', 1.6)], rows=0, first_col_bold=True, fill=True, data=[r + ['', '', ''] for r in rt]),
        Fields(['Where the pet sleeps', 'Bedtime ritual', 'Lights / radio / TV left on?', 'Heating or cooling settings'], cols=2),
    ])
    d.page(f'5 · {s["walk_title"]}', s['walk']())
    d.page('6 · Behaviour & personality profile', [
        Table([('Behaviour', 2.6), ('Yes', 0.45), ('No', 0.45), ('Details / what to do', 2.3)], rows=0, check_cols={1, 2}, rowh='0.36in', data=[[b, '', '', ''] for b in s['behaviour']]),
        Cols([Box('Signs my pet is happy & relaxed', [Lines(3)])], [Box('Signs my pet is stressed or unwell', [Lines(3)])]),
        Lines(3, 'How to calm or reassure my pet', fill=True),
    ])
    d.page('7 · Favourite activities & toys', [
        Fields(s['toys'], cols=2, tall=True),
        Table([('Activity', 1.8), ('How often', 1), ('How to do it', 2.4), ('Loves it?', 0.6)], rows=6, rowh='0.42in'),
        Lines(3, 'Comfort items (blanket, bed, worn T-shirt)', fill=True),
    ])
    d.page('8 · House rules & boundaries', [
        Table([('Rule', 2.6), ('Yes', 0.45), ('No', 0.45), ('Details', 2.3)], rows=0, check_cols={1, 2}, rowh='0.36in',
              data=[[q, '', '', ''] for q in ['Allowed on sofas / chairs', 'Allowed on beds', 'Allowed upstairs', 'Allowed in the garden unsupervised', 'Doors that must stay closed', 'Rooms that are off-limits', 'Visitors allowed while we are away',
                                            'Sitter may take photos / post online', 'Sitter may have guests', 'Sitter may use TV / Wi-Fi / kitchen']]),
        Cols([Box('Never...', [Lines(4)])], [Box('Always...', [Lines(4)])]),
        Lines(2, 'Other house rules', fill=True),
    ])
    d.page('9 · Medication recording form', [
        Callout(MED, 'Owner-provided instructions only'),
        Table([('Medication (as labelled)', 1.5), ('Dose (as on label)', 1), ('When', 0.8), ('How to give', 1.2), ('With food?', 0.6), ('Stored', 0.9)], rows=3, rowh='0.48in'),
        Heading('Administration log'),
        Table([('Date', 0.7), ('Time', 0.6), ('Medication', 1.6), ('Given?', 0.5), ('By (initials)', 0.7), ('Notes (refused, vomited, etc.)', 2)], rows=12, fill=True, check_cols={3}),
    ])
    d.divider('Health, Safety & Home', 'Vets, emergencies, allergies and how to access the home.', photo=s['photo2'])
    d.page('10 · Veterinary contact information', [
        Cols([Box('Regular vet', [Fields(['Practice name', 'Vet\'s name', 'Phone', 'Address', 'Opening hours', 'Account in the name of'], cols=1)], tone='soft')],
             [Box('Emergency / out-of-hours vet', [Fields(['Practice name', 'Phone', 'Address', 'Hours', 'Directions / parking', 'Distance from home'], cols=1)], tone='accent')]),
        Box('Treatment authorisation (owner to complete)', [Fields(['I authorise the sitter to seek veterinary treatment for my pet(s)', 'Spending limit before the vet must contact me', 'How treatment will be paid', 'Insurance provider, policy & claim phone'], cols=1),
                                                            Fields(['Owner signature', 'Date'], cols=2)], tone='line'),
        Lines(2, 'Transport to the vet (carrier, car, taxi)', fill=True),
    ])
    d.page('11 · Emergency contact sheet', [
        Table([('Contact', 1.6), ('Name', 1.4), ('Phone', 1.2), ('Notes', 1.8)], rows=0, first_col_bold=True, fill=True,
              data=[[c, '', '', ''] for c in ['Owner (primary)', 'Owner (second)', 'Back-up carer (can take over)', 'Trusted neighbour', 'Family member / friend', 'Emergency vet', 'Animal poison helpline (your country)', 'Emergency services (local number)',
                                          'Landlord / property manager', 'Plumber / electrician', 'Pet insurer', '']]),
        Callout('If a pet may have eaten something toxic, call the vet or a poison helpline immediately. Do not try to make the pet vomit unless a vet tells you to.', 'Possible poisoning'),
    ])
    d.page('12 · Allergies & dietary restrictions', [
        Table([('Allergy / restriction', 1.8), ('Type (food, medicine, environment)', 1.6), ('Reaction to watch for', 1.6), ('What to do', 1.4)], rows=6, rowh='0.48in'),
        Cols([Box('Foods to avoid (owner\'s list)', [Lines(5)])], [Box('Products to avoid (shampoo, cleaning, plants)', [Lines(5)])]),
        Lines(2, 'Other notes', fill=True),
        Callout('Many human foods and some houseplants are toxic to pets. When in doubt, do not offer it — check with the owner or vet.', 'Rule of thumb'),
    ])
    d.page('13 · Home access instructions', [
        Cols([Box('Getting in', [Fields(['Keys provided (which doors)', 'Main entrance used', 'Alarm: where code is shared (not written here)', 'How to set / unset alarm', 'Parking'], cols=1)])],
             [Box('Inside the home', [Fields(['Wi-Fi network (password shared separately)', 'Heating / cooling controls', 'Fuse box / consumer unit location', 'Water stopcock location', 'Cleaning supplies & bin bags'], cols=1)])]),
        Table([('Task', 2), ('Yes', 0.45), ('Details', 3.2)], rows=0, check_cols={1}, rowh='0.34in',
              data=[[t, '', ''] for t in ['Bring in post / parcels', 'Put bins out (day)', 'Water plants', 'Open / close curtains', 'Lights on a timer']]),
        Lines(2, 'If locked out or keys are lost, please...', fill=True),
    ])
    d.divider('Visits & Handover', 'Daily checklists, updates, incidents, keys and coming home.', photo={'dog': 'sitter2', 'cat': 'cat13', 'small': 'rabbit1'}[kind])
    days = ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7']
    d.page('14 · Daily visit checklist', [
        Fields(['Week starting', 'Visits per day'], cols=2),
        Table([('Task', 2.4)] + [(x, 0.55) for x in days], rows=0, check_cols=set(range(1, 8)), first_col_bold=True, fill=True, data=[[v] + [''] * 7 for v in s['visit'] + ['', '']]),
        Lines(2, 'Notes'),
    ])
    rep = lambda: Box('Pet update report', [Fields(['Date', 'Visit time', 'Sitter'], cols=3),
                                            Table([('Checked', 1.4), ('✓', 0.3), ('Checked', 1.4), ('✓', 0.3)], rows=0, check_cols={1, 3}, rowh='0.28in',
                                                  data=[['Fed / ate well', '', 'Water refreshed', ''], ['Toilet / litter / cleaning', '', 'Exercise / play', ''], ['Medication given (if any)', '', 'Home secure', '']]),
                                            Fields(['Mood & behaviour', 'Anything unusual?'], cols=1), Lines(2, 'Message to owner')], tone='line')
    d.page('15 · Pet update report template', [rep(), rep()])
    d.page('16 · Incident recording form', [
        Fields(['Date', 'Time', 'Pet(s) involved', 'Location', 'Recorded by'], cols=3),
        Lines(4, 'What happened (facts only)'),
        Lines(3, 'Action taken', fill=True),
        Table([('Who was contacted', 1.8), ('Time', 0.7), ('Outcome', 2.8)], rows=4, rowh='0.36in'),
        Fields(['Vet visit needed? (practice & time)', 'Follow-up required', 'Sitter signature', 'Owner signature on return'], cols=2),
    ])
    d.page('17 · Key handover checklist', [
        Table([('Item', 2), ('Qty', 0.5), ('Handed over', 0.8), ('Returned', 0.8), ('Notes', 1.8)], rows=0, check_cols={2, 3}, rowh='0.4in',
              data=[[t, '', '', '', ''] for t in ['Front door key', 'Back door key', 'Garage / gate key', 'Alarm fob', 'Window / patio key', 'Car / parking permit', 'Pet carrier / supplies', '', '']]),
        Cols([Box('Handed over', [Fields(['Date', 'Owner signature', 'Sitter signature'], cols=1)], tone='soft')], [Box('Returned', [Fields(['Date', 'Owner signature', 'Sitter signature'], cols=1)], tone='soft')]),
        Lines(2, 'Notes', fill=True),
    ])
    d.page('18 · Return-home checklist', [
        Cols([Checklist([f'Final visit completed & {nn}(s) settled', 'Food & water topped up', 'Cleaning done (bowls, litter, enclosure, garden)', 'Medication log complete', 'Post / parcels brought in', 'Bins returned', 'Heating / lights reset as agreed',
                         'Keys returned or left as agreed', 'Supplies running low noted', 'Final update sent'], title='Sitter — before the owner returns')],
             [Checklist([f'{s["noun"].capitalize()}(s) checked over', 'Read update reports & incident records', 'Checked medication log', 'Keys received (see checklist)', 'Supplies restocked', 'Sitter paid', 'Feedback shared', 'Book next sit'], title='Owner — on return')]),
        Lines(4, 'Notes for next time', fill=True),
    ])
    d.page('19 · Multi-pet household information sheet', [
        Table([('', 1.5), ('Pet 1', 1.2), ('Pet 2', 1.2), ('Pet 3', 1.2), ('Pet 4', 1.2)], rows=0, first_col_bold=True, fill=True,
              data=[[r, '', '', '', ''] for r in ['Name', 'Species / breed', 'Age', 'Feeding time & place', 'Must be fed separately?', 'Gets on with', 'Must be kept apart from', 'Medication? (see form 9)', 'Sleeps where']]),
        Lines(3, 'How to manage the pets together (feeding, play, resting areas)'),
    ])
    d.page('20 · Pet sitter handover summary', [
        Prose('Complete this last and put it at the front of the folder — the key facts at a glance.'),
        Cols([Box('Pets', [Table([('Name', 1.2), ('Species', 1), ('Key need', 1.4)], rows=4, rowh='0.32in')], tone='soft')],
             [Box('Contacts', [Fields(['Owner mobile', 'Back-up carer', 'Regular vet', 'Emergency vet'], cols=1)], tone='accent')]),
        Fields(['Feeding in one line', 'Medication in one line', 'Visits / walks in one line', 'Biggest risk (escape, food theft, etc.)', 'Keys & alarm', 'Return date & time'], cols=2),
        Lines(3, 'If you remember one thing...', fill=True),
    ])
    ex = {'dog': [('Pets', 'Biscuit — Labrador, 6 yrs'), ('Owner mobile', '07700 900123 (example)'), ('Back-up carer', 'Sam (neighbour), No. 14'), ('Regular vet', 'Park Lane Vets — 01234 567890'), ('Emergency vet', 'Out-of-hours clinic on Hill St'),
                  ('Feeding in one line', '1 scoop dry food 7am & 6pm (scoop in tub)'), ('Medication in one line', 'None'), ('Visits / walks in one line', '3 visits: 7am walk 30 min, 1pm garden, 6pm walk 30 min'),
                  ('Biggest risk', 'Steals food from counters — keep kitchen door shut'), ('Keys & alarm', '2 front keys; alarm code shared by text'), ('Return date & time', 'Sunday, about 8pm')],
          'cat': [('Pets', 'Luna & Pepper — indoor cats, 4 & 9 yrs'), ('Owner mobile', '07700 900123 (example)'), ('Back-up carer', 'Priya (sister), lives 10 min away'), ('Regular vet', 'Riverside Vets — 01234 567890'), ('Emergency vet', 'Out-of-hours clinic on Hill St'),
                  ('Feeding in one line', 'Half pouch each 8am & 6pm; Pepper eats in the bedroom'), ('Medication in one line', 'Pepper: 1 tablet in a pill pocket at 6pm (see form 9)'), ('Visits / walks in one line', '2 visits: scoop both trays, play 10 min'),
                  ('Biggest risk', 'Luna door-dashes — check where she is before opening'), ('Keys & alarm', '1 front key; no alarm'), ('Return date & time', 'Friday, about 3pm')],
          'small': [('Pets', 'Pip & Nutmeg — guinea pigs, 2 yrs'), ('Owner mobile', '07700 900123 (example)'), ('Back-up carer', 'Jo (friend), 07700 900456'), ('Regular vet', 'Exotics clinic — 01234 567890'), ('Emergency vet', 'Out-of-hours clinic on Hill St'),
                    ('Feeding in one line', 'Unlimited hay; pellets & veg from the fridge list at 8am & 6pm'), ('Medication in one line', 'None'), ('Visits / walks in one line', '2 visits: spot-clean, check water bottle flows'),
                    ('Biggest risk', 'Not eating = call vet the same day'), ('Keys & alarm', '1 front key; alarm code shared by text'), ('Return date & time', 'Monday, about noon')]}[kind]
    d.page('Completed example — handover summary', [
        Callout('A filled-in example to show the level of detail that helps a sitter most. All names and numbers are fictional.', 'Example', kind='example'),
        Fields(ex, cols=2, example=True),
        Heading('Completed example — pet update report'),
        Fields([('Date', 'Day 2'), ('Visit time', '6:10pm'), ('Fed / ate well', 'Yes — ate everything'), ('Water / cleaning', 'Refreshed; all cleaned'), ('Exercise / play', 'Played for 15 minutes'), ('Medication', 'As listed on form 9 — given at 6:15pm'), ('Mood & behaviour', 'Relaxed, came to greet me'), ('Anything unusual?', 'Nothing — all normal')], cols=2, example=True),
        Callout('Photo sent by text at 6:30pm. Home locked, lights on timer.', 'Message to owner', kind='example'),
    ], kicker='Example')
    return d


SALES = dict(
    name='The Professional Pet Sitter Information Pack', price='$10', tagline='20 professional pet sitter forms in dog, cat and small-pet editions — editable, printable and fillable.',
    cover_text='PET SITTER INFORMATION PACK — 20 forms · Dog, Cat & Small-Pet editions · Fillable PDF + DOCX',
    description="""Going away should not mean a stream of "where's the food?" messages. **The Professional Pet Sitter Information Pack** puts everything your sitter needs into 20 clear, organised forms.

It comes in **three editions: dogs, cats and small household pets** (rabbits, guinea pigs, hamsters and more). Each edition is tailored to the animal. The dog edition has walking instructions, the cat edition covers litter, outdoor access and grooming, and the small-pet edition covers enclosure cleaning and handling. Behaviour prompts and visit checklists also change with the species.

The 20 forms are: **Pet owner information**, **individual pet profile**, **feeding instructions**, **daily routine**, **walking / care instructions**, **behaviour & personality profile**, **favourite activities & toys**, **house rules & boundaries**, **medication record** (owner-provided instructions only), **veterinary contacts with treatment authorisation**, **emergency contacts**, **allergies & dietary restrictions**, **home access instructions**, **daily visit checklist**, **pet update report**, **incident record**, **key handover checklist**, **return-home checklist**, **multi-pet household sheet** and a **one-page handover summary**. Each edition also includes a completed example of the summary.

Every edition comes as a **printable PDF** (US Letter + A4), a **fillable PDF** you can complete on screen, and an **editable Word document**.""",
    customer='Pet owners who use sitters, neighbours or family for pet care — and professional pet sitters who want a polished intake pack for clients.',
    benefits=['Hand over everything in one folder', 'Fewer calls and messages while you are away', 'Tailored dog, cat and small-pet editions', 'Fill in on screen or by hand', 'Edit in Word to match your home', 'Clear medication record using your own instructions',
              'Vet authorisation ready in an emergency', 'Daily checklist keeps visits consistent', 'Update reports give you peace of mind', 'Key handover and return checklists close the loop'],
    included=['Dog edition — 20 forms + example', 'Cat edition — 20 forms + example', 'Small-pet edition — 20 forms + example', 'Printable PDFs (US Letter + A4)', 'Fillable PDFs (Letter + A4)', 'Editable DOCX for each edition', 'Quick-Start Guide'],
    how=['Choose the edition for your pet (use more than one for mixed households).', 'Fill in on screen (fillable PDF), in Word, or by hand.', 'Complete the handover summary last.', 'Walk your sitter through the pack and hand over keys with the checklist.', 'Review updates and the return checklist when you get home.'],
    faq=[('Which edition do I need?', 'Choose by species. For a home with a dog and a cat, use both and the multi-pet sheet.'), ('Can pet sitters use it with clients?', 'Yes — it works as a client intake pack. Edit the DOCX to add your business details.'),
         ('Does it give medical advice?', 'No. The medication form records the owner\'s and vet\'s instructions only.'), ('Can I fill it in on my phone?', 'The fillable PDF works best in a desktop or tablet PDF app such as Adobe Acrobat Reader.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Pet Sitter Forms Bundle', 'Pet Care Instructions Pack', 'Dog & Cat Sitter Information Sheets', 'Pet Sitting Client Intake Forms', 'Pet Sitter Handover Binder'],
    keywords=['pet sitter forms', 'pet sitter checklist', 'dog sitter instructions', 'cat sitter checklist', 'pet care instructions printable', 'pet sitting business forms', 'pet sitter template', 'pet information sheet', 'pet sitter binder', 'pet emergency form'],
    pins=['20 forms every pet sitter needs', 'What to leave your dog sitter (checklist)', 'Cat sitter instructions made easy', 'Going on holiday? Prepare your pet sitter', 'The one-page pet handover summary', 'Pet sitter daily visit checklist',
          'Pet medication log for sitters', 'Small pet care sheet for sitters', 'Pet sitting business intake forms', 'Key handover checklist for pet sitters'],
    carousels=['What to leave your pet sitter (5 essentials)', 'Dog vs cat vs small-pet editions', 'The handover summary explained', 'Daily visit checklist walkthrough', 'Inside the pack'],
    ads=['Suitcase + dog: "Going away? Hand over everything in one folder."', 'Form close-up: "20 forms. Zero guesswork."', 'Three edition covers: "Dog, cat or small pet."', 'Phone with update report: "Know your pet is OK."', 'Pet sitter with clipboard: "A professional intake pack for your clients."'],
    hooks=['Your sitter shouldn\'t have to guess.', 'The folder every pet owner should leave behind.', 'One page your pet sitter will thank you for.', 'Going away? Start with these 20 forms.', 'Dog, cat or guinea pig — there\'s an edition for that.'],
    upsells=['Family Emergency Information Binder (Product 05)', 'New Puppy First 30 Days Kit (Product 06)', 'Indoor Cat Enrichment Kit (Product 08)', 'Bundle: Happy Pet Collection'],
)


def build():
    P.setup()
    docs = {}
    for kind in ['dog', 'cat', 'small']:
        s = SP[kind]
        docs[kind] = pack(kind)
        P.add_doc(docs[kind], f'Pet_Sitter_Pack_{s["file"]}_Edition', f'{s["label"]} edition — 20 forms + completed example', docx=True, docx_desc=f'Editable {s["label"].lower()} edition', fillable=True)
    qs = quickstart(P, T, 'Welcome! Choose the edition for your pet, fill it in on screen or by hand, and give it to your sitter before you go.',
                    [('Choose your edition', 'Dog, Cat or Small Pet — use more than one for mixed homes.'), ('Pick a format', 'Fillable PDF (on screen), DOCX (edit in Word), or print the standard PDF.'), ('Fill in the essentials', 'Owner, pet profile, vet and emergency contacts first.'),
                     ('Complete the handover summary', 'Form 20 — put it at the front.'), ('Walk the sitter through it', 'Hand over keys with the checklist.')],
                    [('Pet_Sitter_Pack_*_Edition_US_LETTER.pdf / _A4.pdf', 'Print-ready forms'), ('*_FILLABLE.pdf', 'Type into the forms on screen'), ('*_EDITABLE_*.docx', 'Edit in Word / Google Docs'), ('INSTRUCTIONS/', 'This guide')],
                    tips=['Keep alarm codes and passwords off paper — share them privately', 'Use the fillable PDF in Adobe Acrobat Reader for best results', 'Print the summary and stick it on the fridge', 'Update the pack after each sit', 'Store completed forms securely'], photo='sitter1',
                    faq=[('Fillable fields not working?', 'Open the file in Adobe Acrobat Reader (free) or another full PDF app — some browser viewers do not save form entries.'), ('Need extra pages?', 'Print extra copies of any page or duplicate it in the DOCX.')])
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    pg = docs['dog'].find
    pv = Previews(P, T, ['dog13', 'sitter1', 'dog12'], P.path('PDF', 'Pet_Sitter_Pack_Dog_Edition_US_LETTER.pdf'),
                  [2, pg('1 ·'), pg('3 ·'), pg('5 ·'), pg('9 ·'), pg('10 ·'), pg('14 ·'), pg('15 ·'), pg('20 ·')],
                  ['20 forms', '3 editions', 'Fillable PDF', 'Editable DOCX'],
                  ['Owner & pet profile', 'Feeding & daily routine', 'Walking / litter / enclosure care', 'Behaviour & favourite things', 'House rules', 'Medication record', 'Vet & emergency contacts', 'Home access',
                   'Daily visit checklist', 'Update & incident reports', 'Key handover & return checklists', 'One-page handover summary'],
                  labels={2: 'How to use', pg('1 ·'): 'Owner information', pg('3 ·'): 'Feeding', pg('5 ·'): 'Walking instructions', pg('9 ·'): 'Medication record', pg('10 ·'): 'Vet contacts', pg('14 ·'): 'Daily visit checklist', pg('15 ·'): 'Update reports', pg('20 ·'): 'Handover summary',
                          'use_head': 'Everything your sitter needs', 'use_sub': '20 forms in dog, cat and small-pet editions — print, type or edit.',
                          'files': [('PDF', 'Dog, Cat & Small-Pet editions — Letter & A4'), ('PDF', 'Fillable versions of every edition'), ('DOCX', 'Editable Word versions'), ('PDF', 'Quick-Start Guide')]})
    pv.build()
    finish(P, 'Twenty professional pet sitter forms in three editions (dog, cat, small pet), each as a printable PDF, fillable PDF and editable DOCX.',
           '1. Open the Quick-Start Guide.\n2. Choose your edition in `PDF/` (use `_FILLABLE` to type on screen).\n3. Or edit the DOCX in `EDITABLE_FILES/`.', SALES,
           extra='Editions: form 5 is "Walking instructions" in the Dog edition, "Litter, access & grooming instructions" in the Cat edition and "Enclosure, cleaning & handling instructions" in the Small-Pet edition. '
                 'The medication form records owner- and vet-provided instructions only and is not medical advice. Fillable PDFs work best in Adobe Acrobat Reader or another full PDF app.')


if __name__ == '__main__':
    build()
