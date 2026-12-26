from products.common import *
import datetime as dt
from openpyxl.styles import Font

CSS = '''.raw:has(.tj){display:flex;flex-direction:column;min-height:0}.tj{flex:1;min-height:0;display:flex;flex-direction:column;border:1px solid var(--line);border-radius:10px;padding:6px 12px}
.tj>b{font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:700}.tj>i{flex:1;border-bottom:1px solid var(--line);min-height:0.2in}
.tj-ph{height:1.9in;border:1.5px dashed var(--line);border-radius:10px;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:8pt;letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px}
'''
T0 = Theme(head='Bricolage Grotesque', body='DM Sans', paper='#FFFFFF', ink='#16324F', muted='#5E6E80', accent='#0F7C8C', accent2='#E07A3F',
           soft='#E8F4F5', line='#D5E3E6', header='left', cb='round', head_weight=700, radius='10px', head_track='-0.01em', body_size='9.3pt')
T = Theme(**{**T0.__dict__, 'extra_css': CSS})
P = Product(28, '28_TRAVEL_PLANNING_COMMAND_CENTER', 'The Travel Planning Command Center',
            'A complete travel binder for any trip — 22 planning templates, packing and document checklists, a trip journal and a budget spreadsheet with group expense sharing.', T, '$12', 'Travel')
NOTE = ('Country-neutral: use any currency, any destination, domestic or international. Always check official government sources for entry, visa, '
        'health and insurance requirements for your destination — this binder helps you organise, it does not give travel, legal or medical advice.')


def journal_page(title):
    return [Fields(['Date', 'Place', 'Weather', 'Mood'], cols=4), Raw('<div class="tj-ph">Photo · ticket · pressed flower</div>', docx_text=lambda w: w.para('[ Space for a photo or ticket ]')),
            Raw('<div class="tj"><b>Today</b>' + '<i></i>' * 12 + '</div>', fill=True, docx_text=lambda w: [w.para('_' * 80) for _ in range(12)]),
            Fields(['Best moment', 'Something new I tried'], cols=2)]


def binder():
    d = Doc(P.info, 'Travel Planning Command Center', T, short='Travel Command Center')
    d.cover('The Travel Planning *Command Center*', 'Plan, book, pack, track and remember — for any trip, anywhere.', photo='tr1', style='split', kicker='Travel binder', badge='22 templates')
    d.page('How to use this binder', [
        Lead('Use the binder for every trip: a weekend away, a family holiday, a group adventure or a long journey abroad. Print the pages you need for each trip and keep them together.'),
        Steps([('Dream & decide', 'Travel goals, destination worksheet and trip overview.'), ('Budget & compare', 'Budget calculator, transport and accommodation comparisons.'),
               ('Book & schedule', 'Booking record, itinerary builder, daily planner and transport schedule.'), ('Pack & prepare', 'Packing checklists, document checklist and organiser, emergency contacts.'),
               ('Travel & track', 'Daily expenses, receipts and the trip journal.'), ('Review & dream again', 'Post-trip review and future travel ideas.')]),
        Callout(NOTE, 'Good to know'),
        Box('Pair it with', [Checklist(['Travel Budget spreadsheet — planned vs actual, bookings, itinerary and group expense sharing', 'The editable Word templates for typing on screen'], compact=True)], tone='soft'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {kicker}')
            d.pages[-1].tid = n[0]

    d.divider('Dream & Decide', 'Where, why and with whom.', photo='tr5')
    tp('Travel goal and destination worksheet', [
        Table([('Question', 2.2), ('My answer', 3.8)], rows=0, rowh='0.55in', first_col_bold=True,
              data=[[q, ''] for q in ['What kind of trip do we want? (rest, adventure, culture, family…)', 'Who is travelling?', 'When can we go, and for how long?', 'Rough total budget', 'Must-haves', 'Deal-breakers']]),
        Table([('Destination', 1.4), ('Why it appeals', 1.6), ('Best time', 0.8), ('Est. cost', 0.8), ('Travel time', 0.8), ('Score /10', 0.6)], rows=4, rowh='0.48in', title='Destination shortlist'),
        Fields(['Our choice', 'Decided on'], cols=2),
    ], 'Dream')
    tp('Trip overview', [
        Fields(['Trip name', 'Destination(s)', 'Start date', 'End date', 'Number of nights', 'Travellers', 'Total budget', 'Currency'], cols=2),
        Table([('Item', 1.6), ('Details', 3.0), ('Status', 1.4)], rows=0, rowh='0.48in', first_col_bold=True, title='At a glance',
              data=[[i, '', ''] for i in ['Getting there', 'Getting back', 'Accommodation', 'Local transport', 'Travel insurance', 'Documents / entry requirements', 'Money & cards', 'Phone & data']]),
        Cols([Box('Top 5 experiences', [Lines(5)])], [Box('Notes', [Lines(5)])]),
    ], 'Dream')
    d.divider('Budget & Compare', 'Know the numbers before you book.', photo='tr2')
    tp('Travel budget calculator', [
        Fields(['Trip', 'Travellers', 'Nights', 'Currency'], cols=4),
        Table([('Category', 1.6), ('Planned', 0.9), ('Actual', 0.9), ('Difference', 0.9), ('Notes', 1.7)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[c, '', '', '', ''] for c in ['Transport (getting there & back)', 'Accommodation', 'Food & drink', 'Activities & tickets', 'Local transport', 'Insurance & documents', 'Shopping & gifts', 'Phone & data', 'Tips & fees', 'Emergency fund', 'Other', 'TOTAL']]),
        Fields(['Per person', 'Per day', 'Savings needed', 'Save per week'], cols=4),
    ], 'Budget')
    tp('Transportation comparison worksheet', [
        Prose('Compare options for getting there (and around): flights, trains, coaches, ferries, car hire or driving your own car.'),
        Table([('Factor', 1.4), ('Option A', 1.55), ('Option B', 1.55), ('Option C', 1.5)], rows=0, rowh='0.56in', first_col_bold=True,
              data=[[f, '', '', ''] for f in ['Mode & provider', 'Departure / arrival', 'Total travel time', 'Cost (all travellers)', 'Luggage included', 'Changes / transfers', 'Flexibility / refunds', 'Travel to/from station or airport', 'Comfort', 'Score /10']]),
        Fields(['Chosen option', 'Booked on'], cols=2),
    ], 'Compare')
    tp('Accommodation comparison sheet', [
        Table([('Factor', 1.4), ('Option A', 1.55), ('Option B', 1.55), ('Option C', 1.5)], rows=0, rowh='0.54in', first_col_bold=True,
              data=[[f, '', '', ''] for f in ['Name & type', 'Location / area', 'Price per night', 'Total cost (incl. fees)', 'Beds / rooms', 'Kitchen / breakfast', 'Distance to key places', 'Parking / transport', 'Cancellation policy', 'Reviews notes', 'Score /10']]),
        Fields(['Chosen option', 'Booked on'], cols=2),
    ], 'Compare')
    d.divider('Book & Schedule', 'Every booking, every day, in one place.', photo='tr4')
    bk = lambda: [Table([('Item', 1.1), ('Provider', 0.9), ('Date(s)', 0.7), ('Confirmation #', 1.0), ('Cost', 0.6), ('Paid', 0.6), ('Status', 0.6), ('Cancel by', 0.5)], rows=0, rowh='0.46in', data=[[''] * 8 for _ in range(17)])]
    tp('Booking record', bk(), 'Bookings', more=[('Booking record (2)', bk())])
    tp('Travel itinerary builder', [
        Fields(['Trip', 'Dates'], cols=2),
        Table([('Day', 0.4), ('Date', 0.6), ('Location', 1.1), ('Morning', 1.0), ('Afternoon', 1.0), ('Evening', 1.0), ('Stay', 0.9)], rows=0, rowh='0.56in', data=[[str(i), '', '', '', '', '', ''] for i in range(1, 15)]),
    ], 'Itinerary')
    dp = lambda: [Fields(['Day', 'Date', 'Location', 'Weather'], cols=4),
                  Table([('Time', 0.7), ('Activity / plan', 2.4), ('Address / meeting point', 1.6), ('Booked?', 0.6), ('Cost', 0.7)], rows=0, rowh='0.4in',
                        data=[[t, '', '', '', ''] for t in ['07:00', '08:00', '09:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00', '18:00', '19:00', '20:00', '21:00']]),
                  Cols([Box('Don\'t forget', [Lines(3)])], [Box('Food to try', [Lines(3)])])]
    tp('Daily activity planner', dp(), 'Daily plan', more=[(f'Daily activity planner ({k})', dp()) for k in (2, 3)])
    tp('Transportation schedule', [
        Table([('Date', 0.6), ('From', 1.0), ('To', 1.0), ('Mode / no.', 0.9), ('Depart', 0.6), ('Arrive', 0.6), ('Seat / ref', 0.8), ('✓', 0.5)], rows=0, rowh='0.44in', check_cols={7}, data=[[''] * 8 for _ in range(18)]),
    ], 'Schedule')
    rs = lambda kind, cols: [Table(cols, rows=0, rowh='0.52in', data=[[''] * len(cols) for _ in range(15)])]
    tp('Restaurant research sheet', rs('r', [('Name', 1.3), ('Area / address', 1.2), ('Cuisine', 0.8), ('Price', 0.5), ('Book ahead?', 0.7), ('Notes / dishes', 1.1), ('✓', 0.4)]), 'Research',
       more=[('Activity research sheet', rs('a', [('Activity / place', 1.4), ('Area', 0.9), ('Cost', 0.6), ('Hours', 0.7), ('Time needed', 0.7), ('Book ahead?', 0.7), ('✓', 0.4)]))])
    d.divider('Pack & Prepare', 'Nothing forgotten, everything findable.', photo='tr7')
    PACK = {'Clothing': ['Tops', 'Trousers / skirts / shorts', 'Underwear', 'Socks', 'Sleepwear', 'Jumper / fleece', 'Jacket / raincoat', 'Swimwear', 'Shoes', 'Hat / sun hat'],
            'Toiletries': ['Toothbrush & toothpaste', 'Deodorant', 'Shampoo & soap', 'Sun cream', 'Hairbrush', 'Razor', 'Medication', 'First-aid basics', 'Glasses / contacts', 'Insect repellent'],
            'Tech': ['Phone & charger', 'Power bank', 'Travel adapter', 'Headphones', 'Camera', 'E-reader / tablet', 'Cables', 'Offline maps downloaded'],
            'Travel day': ['Tickets / boarding passes', 'ID / passport', 'Wallet & cards', 'Some local cash', 'Water bottle', 'Snacks', 'Travel pillow', 'Pen', 'Reusable bag', 'Keys'],
            'Home before leaving': ['Bins emptied', 'Fridge cleared', 'Plants & pets arranged', 'Windows locked', 'Heating / appliances off', 'Post held / neighbour told']}
    tp('Travel packing checklist', [
        Cols([Checklist(PACK['Clothing'], title='Clothing', compact=True), Checklist(PACK['Tech'], title='Tech', compact=True)],
             [Checklist(PACK['Toiletries'], title='Toiletries', compact=True), Checklist(PACK['Travel day'], title='Travel day bag', compact=True)]),
        Checklist(PACK['Home before leaving'], title='Before leaving home', cols=2, compact=True),
        Lines(4, 'Extra items for this trip', fill=True),
    ], 'Packing')
    tp('Personal packing list', [
        Fields(['Name', 'Trip', 'Bag(s)', 'Weight limit'], cols=4),
        Table([('Item', 2.6), ('Qty', 0.5), ('Packed', 0.6), ('Item', 1.7), ('Qty', 0.3), ('Packed', 0.3)], rows=0, rowh='0.36in', check_cols={2, 5}, data=[[''] * 6 for _ in range(22)]),
    ], 'Packing')
    tp('Family packing list', [
        Prose('One column per person. Tick each item as it goes into a bag.'),
        Table([('Item', 1.8), ('Name: ____', 0.84), ('Name: ____', 0.84), ('Name: ____', 0.84), ('Name: ____', 0.84), ('Name: ____', 0.84)], rows=0, rowh='0.36in', check_cols={1, 2, 3, 4, 5},
              data=[[i, '', '', '', '', ''] for i in ['Outfits (number of days)', 'Pyjamas', 'Underwear & socks', 'Shoes', 'Jacket / raincoat', 'Swimwear', 'Toothbrush', 'Medication', 'ID / passport', 'Comfort item / toy',
                                                       'Entertainment', 'Snacks', 'Water bottle', 'Sun hat & sun cream', 'Charger', '', '', '', '', '']]),
    ], 'Packing')
    tp('Document checklist', [
        Prose('Check official government sources for the exact requirements for your destination and nationality.'),
        Table([('Document', 2.0), ('Needed?', 0.6), ('Have it', 0.6), ('Expiry / valid until', 1.1), ('Copy saved', 0.7), ('Notes', 1.0)], rows=0, rowh='0.5in', check_cols={2, 4},
              data=[[x, '', '', '', '', ''] for x in ['Passport / national ID', 'Visa / entry authorisation', 'Driving licence (and international permit if required)', 'Travel insurance policy', 'Health / vaccination records (if required)', 'Tickets & boarding passes',
                                                       'Accommodation confirmations', 'Car hire documents', 'Bank / credit cards', 'Prescriptions', 'Consent letter for travelling minors (if required)', 'Emergency contact card', '', '']]),
    ], 'Documents')
    tp('Travel document information organizer', [
        Callout('Keep this page somewhere safe and separate from your documents. Consider storing only partial numbers if you prefer.', 'Security tip'),
        *[Box(f'Traveller {k}', [Fields(['Name', 'Document type & number', 'Issued / expires', 'Insurance policy & phone', 'Card emergency phone', 'Medical notes / allergies'], cols=2)]) for k in (1, 2, 3)],
    ], 'Documents')
    tp('Emergency contact page', [
        Fields(['Local emergency number', 'Nearest hospital', 'Our embassy / consulate', 'Insurance emergency line'], cols=2),
        Table([('Contact', 1.6), ('Relationship / role', 1.3), ('Phone', 1.4), ('Email / notes', 1.7)], rows=0, rowh='0.55in', title='People to contact', data=[[''] * 4 for _ in range(8)]),
        Cols([Box('Medical information', [Lines(4)])], [Box('If we get separated, we meet at…', [Lines(4)])]),
    ], 'Safety')
    tp('Important address and contact sheet', [
        Table([('Name / place', 1.5), ('Address', 2.1), ('Phone', 1.1), ('Notes', 1.3)], rows=0, rowh='0.6in', data=[[x, '', '', ''] for x in ['Accommodation 1', 'Accommodation 2', 'Accommodation 3', 'Car hire', 'Tour / activity provider', 'Local contact / host', 'Pharmacy', 'Taxi', '', '', '', '', '', '']]),
    ], 'Contacts')
    d.divider('Travel & Track', 'Spend wisely and remember everything.', photo='tr6')
    de = lambda: [Fields(['Trip', 'Daily budget', 'Currency'], cols=3),
                  Table([('Date', 0.6), ('Item', 1.7), ('Category', 0.9), ('Amount', 0.7), ('Paid by', 0.8), ('Method', 0.7), ('Split?', 0.6)], rows=0, rowh='0.4in', data=[[''] * 7 for _ in range(18)]),
                  Fields(['Total spent', 'Under / over budget'], cols=2)]
    tp('Daily expense tracker', de(), 'Expenses', more=[('Daily expense tracker (2)', de())])
    tp('Travel receipt log', [
        Table([('#', 0.35), ('Date', 0.6), ('Merchant', 1.4), ('Amount', 0.8), ('Category', 0.9), ('Receipt kept?', 0.7), ('Claim / refund', 1.25)], rows=0, rowh='0.42in', check_cols={5}, data=[[str(i), '', '', '', '', '', ''] for i in range(1, 21)]),
    ], 'Receipts')
    tp('Trip memories journal', journal_page(1), 'Journal', more=[(f'Trip memories journal ({k})', journal_page(k)) for k in range(2, 7)])
    d.divider('Review & Dream Again', 'Learn from this trip, plan the next.', photo='tr3')
    tp('Post-trip expense review', [
        Fields(['Trip', 'Dates', 'Total budget', 'Total spent'], cols=4),
        Table([('Category', 1.6), ('Planned', 0.9), ('Actual', 0.9), ('Difference', 0.9), ('Lesson for next time', 1.7)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[c, '', '', '', ''] for c in ['Transport', 'Accommodation', 'Food & drink', 'Activities', 'Local transport', 'Insurance & documents', 'Shopping', 'Other', 'TOTAL']]),
        Table([('Question', 2.2), ('Answer', 3.8)], rows=0, rowh='0.55in', first_col_bold=True, data=[[q, ''] for q in ['Best value for money', 'What wasn\'t worth it', 'Group balances settled?', 'What I\'d do differently']]),
    ], 'Review')
    tp('Future travel ideas list', [
        Table([('Destination / trip idea', 1.8), ('Why', 1.4), ('Best time', 0.8), ('Est. budget', 0.8), ('With whom', 0.8), ('Priority', 0.4)], rows=0, rowh='0.48in', data=[[''] * 6 for _ in range(14)]),
        Box('Travel bucket list', [Lines(3)], tone='soft'),
    ], 'Future')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
START = TODAY + dt.timedelta(days=20)
D = lambda n: START + dt.timedelta(days=n)
CATS = ['Transport', 'Accommodation', 'Food & drink', 'Activities', 'Local transport', 'Insurance & documents', 'Shopping', 'Other']
PLANNED = [900, 1100, 600, 400, 150, 120, 200, 100]
TRAV = ['Alex', 'Sam', 'Jordan', 'Riley']
STAT = ['Idea', 'To book', 'Booked', 'Paid', 'Cancelled']
BOOK = [('Return train tickets', 'Transport', 'Rail operator', D(0), 'TRN-4821', 720, 720, 'Paid', None),
        ('Apartment, 6 nights', 'Accommodation', 'Holiday rental', D(0), 'APT-1193', 1020, 300, 'Booked', D(-14)),
        ('Cooking class', 'Activities', 'Local tour company', D(2), 'CK-77', 160, 0, 'Booked', D(1)),
        ('Boat trip', 'Activities', 'Harbour tours', D(4), None, 140, 0, 'To book', None),
        ('Travel insurance', 'Insurance & documents', 'Insurer', TODAY, 'POL-5521', 96, 96, 'Paid', None),
        ('Museum pass', 'Activities', 'City museums', D(1), None, 80, 0, 'Idea', None)]
ITIN = [(D(0), '09:10', 'Train to the coast', 'Central station', 'Transport', 'TRN-4821'), (D(0), '15:00', 'Check in to apartment', 'Old town', 'Accommodation', 'APT-1193'),
        (D(1), '10:00', 'Walking tour of the old town', 'Main square', 'Activities', None), (D(2), '17:00', 'Cooking class', 'Market hall', 'Activities', 'CK-77'),
        (D(4), '11:00', 'Boat trip along the coast', 'Harbour', 'Activities', None), (D(6), '16:40', 'Train home', 'Coast station', 'Transport', 'TRN-4821')]
EXP = [(D(0), 'Train tickets', 'Transport', 720, 'Alex', 'All', 'Card'), (D(0), 'Apartment deposit', 'Accommodation', 300, 'Sam', 'All', 'Card'),
       (D(0), 'Groceries', 'Food & drink', 84, 'Jordan', 'All', 'Card'), (D(1), 'Lunch', 'Food & drink', 62, 'Riley', 'All', 'Cash'),
       (D(1), 'Souvenir', 'Shopping', 25, 'Riley', 'Riley', 'Cash'), (D(1), 'Bus day passes', 'Local transport', 32, 'Alex', 'All', 'Card'),
       (D(2), 'Cooking class', 'Activities', 160, 'Sam', 'All', 'Card'), (D(2), 'Dinner', 'Food & drink', 118, 'Jordan', 'All', 'Card'),
       (TODAY, 'Travel insurance', 'Insurance & documents', 96, 'Alex', 'All', 'Card')]


def spreadsheet(sample, path, charts=True):
    x = XL(accent='#0F7C8C', soft='#E8F4F5', ink='#16324F', accent2='#E07A3F')
    x.instructions('Travel Budget & Planner', 'Trip budget, planned vs actual by category, bookings, itinerary, expenses and automatic group expense sharing — any currency, any destination.', [
        ('Set up', ['1. Settings — trip name, dates, currency label, total budget, travellers (up to 8) and planned amount per category.']),
        ('Plan', ['2. Bookings — every booking with cost, amount paid, status and cancel-by date. Balance due and flags are automatic.', '3. Itinerary — date, time, activity and place. Day number is automatic.']),
        ('Track', ['4. Expenses — date, description, category, amount, who paid and who it is for ("All" splits equally among all travellers, or choose one person).',
                   '5. Budget shows planned vs actual by category. Group split shows what each person paid, their share and the balance (positive = they are owed money).']),
        ('Currency', ['Amounts have no currency symbol so you can use any currency. Record all expenses in one currency (convert at the rate you paid).']),
        ('Important', [NOTE]),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. A Google Sheets–ready copy (no charts) is included. Functions: SUMIFS, COUNTIFS, COUNTA, INDEX, SMALL, IFERROR, TODAY, MAX. Not tested inside Google Sheets itself — check results after importing.',
                           'Sample names, providers and amounts are fictional.'])])
    S = x.sheet('Settings', 'Trip Settings', 'Edit the yellow cells.', widths=[30, 18, 4, 24, 14, 4, 18])
    vals = [('Trip name', 'Coastal week' if sample else None), ('Start date', START if sample else None), ('End date', D(6) if sample else None), ('Currency (label)', 'Any' if sample else None),
            ('Total budget', 3600 if sample else None)]
    for i, (lab, v) in enumerate(vals):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); S.cell(row=5 + i, column=2, value=v)
    S['A10'] = 'Trip length (days)'; S['A10'].font = Font(bold=True); S['B10'] = '=IF(OR(B6="",B7=""),0,B7-B6+1)'
    S['A11'] = 'Travellers'; S['A11'].font = Font(bold=True); S['B11'] = '=COUNTA(G13:G20)'
    x.grid(S, 5, 9, 1, 2, inputs={2}, fmt={2: 'dd mmm yyyy'}); x.grid(S, 10, 11, 1, 2)
    S['B9'].number_format = '#,##0.00'
    x.headers(S, 12, ['', '', '', 'Category', 'Planned', '', 'Traveller'])
    for i, c in enumerate(CATS + [None, None]):
        S.cell(row=13 + i, column=4, value=c); S.cell(row=13 + i, column=5, value=PLANNED[i] if (sample and i < len(CATS)) else None)
    for i in range(8):
        S.cell(row=13 + i, column=7, value=TRAV[i] if (sample and i < len(TRAV)) else None)
    x.grid(S, 13, 22, 4, 5, inputs={4, 5}, fmt={5: '#,##0.00'}); x.grid(S, 13, 20, 7, 7, inputs={7})
    S['H13'] = 'All'
    for i in range(8):
        S[f'H{14+i}'] = f'=IF(G{13+i}="","",G{13+i})'
    S.column_dimensions['H'].hidden = True
    B = x.sheet('Bookings', 'Bookings', 'Status: Idea · To book · Booked · Paid · Cancelled.', widths=[28, 18, 20, 13, 14, 11, 11, 11, 11, 13, 16])
    x.headers(B, 4, ['Item', 'Category', 'Provider', 'Date', 'Confirmation #', 'Cost', 'Paid', 'Status', 'Balance due', 'Cancel / pay by', 'Flag'])
    if sample:
        for i, b in enumerate(BOOK):
            x.put(B, 5 + i, 1, [list(b[:8]) + [None, b[8]]])
    NB = 300
    for r in range(5, 5 + NB):
        B[f'I{r}'] = f'=IF(OR(A{r}="",H{r}="Cancelled"),"",MAX(0,N(F{r})-N(G{r})))'
        B[f'K{r}'] = f'=IF(A{r}="","",IF(H{r}="Cancelled","",IF(OR(H{r}="Idea",H{r}="To book"),"NOT BOOKED",IF(J{r}="",IF(N(I{r})>0,"BALANCE DUE",""),IF(J{r}<TODAY(),IF(N(I{r})>0,"OVERDUE",""),IF(J{r}-TODAY()<=7,"DUE SOON",""))))))'
    x.grid(B, 5, 4 + NB, 1, 11, inputs=set(range(1, 9)) | {10}, fmt={4: 'dd mmm yyyy', 6: '#,##0.00', 7: '#,##0.00', 9: '#,##0.00', 10: 'dd mmm yyyy'})
    x.dv_list(B, f'B5:B{4+NB}', formula='Settings!$D$13:$D$22'); x.dv_list(B, f'H5:H{4+NB}', STAT); x.dv_date(B, f'D5:D{4+NB}'); x.dv_date(B, f'J5:J{4+NB}')
    for flag, bg, fg in (('OVERDUE', 'FDE2E1', 'B42318'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('NOT BOOKED', 'EEF2F6', '5E6E80'), ('BALANCE DUE', 'FFF1D6', '9A6A10')):
        x.cf(B, f'K5:K{4+NB}', f'K5="{flag}"', bg, fg, bold=True)
    x.cf(B, f'H5:H{4+NB}', 'H5="Paid"', 'E3F6EA', '1E7B46', bold=True)
    B.freeze_panes = 'B5'
    I = x.sheet('Itinerary', 'Itinerary', 'Day number is calculated from the trip start date.', widths=[8, 13, 9, 36, 22, 18, 16, 30])
    x.headers(I, 4, ['Day', 'Date', 'Time', 'Activity', 'Place', 'Category', 'Booking ref', 'Notes'])
    if sample:
        for i, it in enumerate(ITIN):
            x.put(I, 5 + i, 2, [list(it)])
    NI = 300
    for r in range(5, 5 + NI):
        I[f'A{r}'] = f'=IF(OR(B{r}="",Settings!$B$6=""),"",B{r}-Settings!$B$6+1)'
    x.grid(I, 5, 4 + NI, 1, 8, inputs=set(range(2, 9)), fmt={2: 'ddd dd mmm'})
    x.dv_date(I, f'B5:B{4+NI}'); x.dv_list(I, f'F5:F{4+NI}', formula='Settings!$D$13:$D$22')
    I.freeze_panes = 'A5'
    E = x.sheet('Expenses', 'Expenses', '"For" = All (split equally among all travellers) or one traveller\'s name.', widths=[13, 30, 20, 12, 14, 14, 12])
    x.headers(E, 4, ['Date', 'Description', 'Category', 'Amount', 'Paid by', 'For', 'Method'])
    if sample:
        for i, e in enumerate(EXP):
            x.put(E, 5 + i, 1, [list(e)])
    NE = 1500
    x.grid(E, 5, 4 + NE, 1, 7, inputs=set(range(1, 8)), fmt={1: 'dd mmm yyyy', 4: '#,##0.00'})
    x.dv_date(E, f'A5:A{4+NE}'); x.dv_list(E, f'C5:C{4+NE}', formula='Settings!$D$13:$D$22'); x.dv_list(E, f'E5:E{4+NE}', formula='Settings!$G$13:$G$20')
    x.dv_list(E, f'F5:F{4+NE}', formula='Settings!$H$13:$H$21'); x.dv_list(E, f'G5:G{4+NE}', ['Card', 'Cash', 'Bank transfer', 'Mobile wallet', 'Other']); x.dv_num(E, f'D5:D{4+NE}', 0, 10000000)
    E.freeze_panes = 'A5'
    EC = lambda c: f'Expenses!${c}$5:${c}${4+NE}'
    Bu = x.sheet('Budget', 'Budget: Planned vs Actual', 'Actual = sum of Expenses by category. Committed = booking costs not yet in Expenses are not included.', widths=[26, 13, 13, 13, 11, 12])
    x.headers(Bu, 4, ['Category', 'Planned', 'Actual', 'Difference', '% used', 'Flag'])
    for i in range(10):
        r = 5 + i
        Bu[f'A{r}'] = f'=IF(Settings!D{13+i}="","",Settings!D{13+i})'
        Bu[f'B{r}'] = f'=IF(A{r}="","",N(Settings!E{13+i}))'
        Bu[f'C{r}'] = f'=IF(A{r}="","",SUMIFS({EC("D")},{EC("C")},A{r}))'
        Bu[f'D{r}'] = f'=IF(A{r}="","",B{r}-C{r})'
        Bu[f'E{r}'] = f'=IF(OR(A{r}="",N(B{r})=0),"",C{r}/B{r})'
        Bu[f'F{r}'] = f'=IF(A{r}="","",IF(N(D{r})<0,"OVER",""))'
    Bu['A15'] = 'TOTAL'; Bu['B15'] = '=SUM(B5:B14)'; Bu['C15'] = '=SUM(C5:C14)'; Bu['D15'] = '=B15-C15'; Bu['E15'] = '=IF(B15=0,"",C15/B15)'
    x.grid(Bu, 5, 15, 1, 6, fmt={2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '0%'})
    for c in 'ABCDE':
        Bu[f'{c}15'].font = Font(bold=True)
    x.cf(Bu, 'F5:F14', 'F5="OVER"', 'FDE2E1', 'B42318', bold=True); x.bar_auto(Bu, 'E5:E14', '0F7C8C')
    if charts:
        x.chart(Bu, 'bar', 'H4', Reference(Bu, min_col=2, max_col=3, min_row=4, max_row=12), Reference(Bu, min_col=1, min_row=5, max_row=12), 'Planned vs actual by category', w=16, hgt=9)
    G = x.sheet('Group split', 'Group Expense Sharing', 'Balance > 0: this person is owed money. Balance < 0: this person owes the group.', widths=[20, 14, 14, 14, 26])
    x.headers(G, 4, ['Traveller', 'Paid', 'Share', 'Balance', 'Status'])
    for i in range(8):
        r = 5 + i
        G[f'A{r}'] = f'=IF(Settings!G{13+i}="","",Settings!G{13+i})'
        G[f'B{r}'] = f'=IF(A{r}="","",SUMIFS({EC("D")},{EC("E")},A{r}))'
        G[f'C{r}'] = f'=IF(A{r}="","",IF(Settings!$B$11=0,0,SUMIFS({EC("D")},{EC("F")},"All")/Settings!$B$11)+SUMIFS({EC("D")},{EC("F")},A{r}))'
        G[f'D{r}'] = f'=IF(A{r}="","",B{r}-C{r})'
        G[f'E{r}'] = f'=IF(A{r}="","",IF(ABS(D{r})<0.005,"Settled",IF(D{r}>0,"Is owed "&TEXT(D{r},"#,##0.00"),"Owes "&TEXT(-D{r},"#,##0.00"))))'
    G['A13'] = 'TOTAL'; G['B13'] = '=SUM(B5:B12)'; G['C13'] = '=SUM(C5:C12)'; G['D13'] = '=ROUND(SUM(D5:D12),2)'
    x.grid(G, 5, 13, 1, 5, fmt={2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00'})
    x.cf(G, 'D5:D12', 'AND(ISNUMBER(D5),D5<-0.005)', 'FDE2E1', 'B42318', bold=True); x.cf(G, 'D5:D12', 'AND(ISNUMBER(D5),D5>0.005)', 'E3F6EA', '1E7B46', bold=True)
    G['A15'] = 'Tip: the person who owes pays the person who is owed until every balance is close to zero.'; G['A15'].font = Font(italic=True, color='5E6E80')
    Db = x.sheet('Dashboard', 'Trip Dashboard', None, widths=[26, 14, 4, 26, 14, 4, 26, 14])
    x.kpi(Db, 4, 1, 'TOTAL BUDGET', '=N(Settings!B9)', '#,##0')
    x.kpi(Db, 4, 4, 'SPENT SO FAR', '=Budget!C15', '#,##0')
    x.kpi(Db, 4, 7, 'REMAINING', '=A5-D5', '#,##0')
    x.kpi(Db, 7, 1, 'BUDGET USED', '=IF(A5=0,0,D5/A5)', '0%')
    x.kpi(Db, 7, 4, 'DAYS UNTIL TRIP', '=IF(Settings!B6="",0,MAX(0,Settings!B6-TODAY()))', '0')
    x.kpi(Db, 7, 7, 'COST PER TRAVELLER', '=IF(Settings!B11=0,0,D5/Settings!B11)', '#,##0')
    x.kpi(Db, 10, 1, 'BOOKING BALANCES DUE', f'=SUM(Bookings!$I$5:$I${4+NB})', '#,##0')
    x.kpi(Db, 10, 4, 'BOOKINGS NOT YET MADE', f'=COUNTIF(Bookings!$H$5:$H${4+NB},"Idea")+COUNTIF(Bookings!$H$5:$H${4+NB},"To book")', '0')
    x.kpi(Db, 10, 7, 'COST PER DAY', '=IF(Settings!B10=0,0,D5/Settings!B10)', '#,##0')
    x.section(Db, 'A14', 'Planned vs actual')
    x.headers(Db, 15, ['Category', 'Planned', '', 'Actual'], fill='0F7C8C')
    for i in range(8):
        r = 16 + i
        Db[f'A{r}'] = f'=Budget!A{5+i}'; Db[f'B{r}'] = f'=Budget!B{5+i}'; Db[f'D{r}'] = f'=Budget!C{5+i}'
    x.grid(Db, 16, 23, 1, 4, fmt={2: '#,##0', 4: '#,##0'})
    x.section(Db, 'A26', 'Upcoming booking deadlines')
    x.headers(Db, 27, ['Booking', 'Due by', '', 'Balance'], fill='E07A3F')
    for r in range(5, 5 + NB):
        B[f'Z{r}'] = f'=IF(OR(J{r}="",N(I{r})=0),"",J{r}+ROW()/100000)'
    B.column_dimensions['Z'].hidden = True
    for i in range(4):
        r = 28 + i
        Db[f'Z{r}'] = f'=IFERROR(SMALL(Bookings!$Z$5:$Z${4+NB},{i + 1}),"")'
        Db[f'Y{r}'] = f'=IF(Z{r}="","",ROUND((Z{r}-INT(Z{r}))*100000,0))'
        Db[f'A{r}'] = f'=IF(Y{r}="","",INDEX(Bookings!$A:$A,Y{r}))'
        Db[f'B{r}'] = f'=IF(Y{r}="","",INDEX(Bookings!$J:$J,Y{r}))'
        Db[f'D{r}'] = f'=IF(Y{r}="","",INDEX(Bookings!$I:$I,Y{r}))'
    Db.column_dimensions['Y'].hidden = True; Db.column_dimensions['Z'].hidden = True
    x.grid(Db, 28, 31, 1, 4, fmt={2: 'dd mmm yyyy', 4: '#,##0.00'})
    x.section(Db, 'G14', 'Who owes whom')
    x.headers(Db, 15, ['Traveller', 'Balance'], col=7, fill='16324F')
    for i in range(8):
        r = 16 + i
        Db[f'G{r}'] = f"='Group split'!A{5+i}"; Db[f'H{r}'] = f"='Group split'!D{5+i}"
    x.grid(Db, 16, 23, 7, 8, fmt={8: '#,##0.00'})
    if charts:
        x.chart(Db, 'pie', 'J4', Reference(Bu, min_col=3, min_row=4, max_row=12), Reference(Bu, min_col=1, min_row=5, max_row=12), 'Spending by category', w=12, hgt=7.5)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Travel Planning Command Center', price='$12',
    tagline='A complete travel binder for any trip — 22 templates, packing and document checklists, a trip journal and a budget spreadsheet with planned-vs-actual and group expense sharing.',
    cover_text='THE TRAVEL PLANNING COMMAND CENTER — Travel binder · Budget · Packing · Itinerary · Group expense sharing',
    description="""Plan any trip — a weekend away, a family holiday, a group adventure or a big journey abroad — with one organised system.

**PDF travel binder (22 templates):** travel goal & destination worksheet · trip overview · budget calculator · transportation comparison · accommodation comparison · booking record · itinerary builder · daily activity planner · travel packing checklist · personal packing list · family packing list · document checklist · travel document organizer · emergency contacts · addresses & contacts · transportation schedule · restaurant & activity research sheets · daily expense tracker · receipt log · trip memories journal · post-trip expense review · future travel ideas.

**Travel Budget spreadsheet:** trip budget, expense categories, planned vs actual, booking status with balance-due flags, itinerary with automatic day numbers, **group expense sharing** (who paid, each person's share, who owes whom) and an automatic dashboard. Blank, sample and Google Sheets–ready versions.

**Country-neutral:** any currency, any destination, domestic or international. Every template is also an editable Word file.""",
    customer='Individuals, couples, families and friend groups planning trips of any size who want everything — bookings, budget, packing and documents — in one place.',
    benefits=['See your whole trip on one page', 'Set and stick to a realistic budget', 'Compare transport and stays side by side', 'Never lose a confirmation number', 'Pack without forgetting essentials', 'Keep documents and emergency info organised',
              'Split group costs fairly and automatically', 'Know which bookings still need paying', 'Capture memories while they are fresh', 'Reuse the binder for every trip'],
    included=['Travel binder (PDF, Letter & A4)', '22 templates as separate editable DOCX files', 'Travel Budget spreadsheet — blank, sample & Google Sheets–ready', 'Quick-Start Guide'],
    how=['Choose a destination and fill in the trip overview.', 'Set your budget and compare options.', 'Record bookings and build the itinerary.', 'Pack with the checklists and organise documents.', 'Track spending, split costs and journal the trip.'],
    faq=[('Does it work for my country or currency?', 'Yes — it is country-neutral and uses no currency symbols.'), ('How does group expense sharing work?', 'Enter who paid and who each expense is for ("All" or one person). The sheet shows each person\'s share and balance.'),
         ('Does it tell me visa or entry requirements?', 'No — it gives you a checklist to organise them. Always check official government sources.'), ('Does it work in Google Sheets?', 'A Google Sheets–ready copy (no charts) is included. Formulas were tested in LibreOffice Calc, not inside Google Sheets — check after importing.'),
         ('Can I reuse it?', 'Yes — print fresh pages or save a new copy of the spreadsheet for every trip.')],
    alt_titles=['Travel Planner Binder & Budget Spreadsheet', 'Ultimate Trip Planner', 'Family Travel Planner', 'Group Trip Planner & Expense Splitter', 'Vacation Planning Kit'],
    keywords=['travel planner', 'trip planner printable', 'travel budget spreadsheet', 'packing list', 'itinerary template', 'vacation planner', 'family travel', 'group trip expenses', 'travel binder', 'road trip planner'],
    pins=['The only travel planner you need', 'Family packing list printable', 'Split group trip costs fairly', 'Travel budget: planned vs actual', 'Itinerary template for any trip', 'Travel document checklist',
          'How to compare accommodation', 'Daily travel expense tracker', 'Trip memories journal pages', 'Plan your next trip in one binder'],
    carousels=['7 things to organise before any trip', 'Packing checklist essentials', 'How to split group travel costs', 'Planned vs actual travel budget', 'Inside the Travel Command Center'],
    ads=['Binder flat lay: "Your whole trip, organised."', 'Group split sheet: "Who owes whom — solved."', 'Packing list: "Never forget the charger again."', 'Dashboard: "Budget, bookings and balances at a glance."', 'Journal page: "Remember every moment."'],
    hooks=['Planning a trip in 10 browser tabs?', 'Who paid for dinner again?', 'Never forget the passport.', 'Budget like a pro traveller.', 'Every trip, one command center.'],
    upsells=['Complete Wedding Planning System (Product 29)', 'Bundle: Life Planning Collection'],
)


def build():
    P.setup()
    b = binder()
    P.add_doc(b, 'Travel_Binder', 'Travel planning binder (22 templates)', docx=True, docx_desc='Full binder in one editable Word file', fillable=True)
    qs = quickstart(P, T, 'Welcome! Print the pages you need for this trip and use the spreadsheet for money and bookings.',
                    [('Dream', 'Goals, destination, overview.'), ('Budget', 'Calculator & comparisons.'), ('Book', 'Bookings, itinerary, daily plans.'), ('Pack', 'Checklists, documents, contacts.'), ('Track', 'Expenses, receipts, journal, review.')],
                    [('Travel_Binder_*.pdf', 'Print binder'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Templates_US_LETTER / A4', '22 editable DOCX'), ('Travel_Budget_*.xlsx', 'Budget (blank, sample, Google Sheets)')],
                    sheet_steps=[('Settings', 'Trip, dates, budget, travellers.'), ('Bookings', 'Costs, paid, status.'), ('Itinerary', 'Day-by-day plan.'), ('Expenses', 'Who paid, for whom.'), ('Dashboard', 'Budget & balances.')],
                    tips=['One currency per sheet', 'Photograph receipts', 'Copy documents separately', 'Check official entry rules', 'Settle balances before home'], photo='tr1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, b, 'Templates', 'tid', 'Template')
    blank, samp, gs = (P.path('SPREADSHEETS', f'Travel_Budget_{t}.xlsx') for t in ('BLANK', 'SAMPLE', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); spreadsheet(True, samp); spreadsheet(False, gs, charts=False)
    for f, dsc in [('BLANK', 'Travel budget — blank'), ('SAMPLE', 'Travel budget — sample trip (fictional)'), ('GOOGLE_SHEETS_READY', 'Travel budget — Google Sheets–ready copy (no charts)')]:
        P.add_file(f'SPREADSHEETS/Travel_Budget_{f}.xlsx', dsc)
    spent = sum(e[3] for e in EXP)
    allsum = sum(e[3] for e in EXP if e[5] == 'All')
    paid = {t: sum(e[3] for e in EXP if e[4] == t) for t in TRAV}
    share = {t: allsum / 4 + sum(e[3] for e in EXP if e[5] == t) for t in TRAV}
    food = sum(e[3] for e in EXP if e[2] == 'Food & drink')
    bal_due = sum(max(0, b_[5] - b_[6]) for b_ in BOOK)
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    checks = [('Dashboard', 'A5', 3600, 'Budget'), ('Dashboard', 'D5', near(spent), f'Spent {spent}'), ('Dashboard', 'G5', near(3600 - spent), 'Remaining'), ('Dashboard', 'A8', near(spent / 3600), 'Budget used'),
              ('Dashboard', 'D8', 20, 'Days until trip'), ('Dashboard', 'G8', near(spent / 4), 'Cost per traveller'), ('Dashboard', 'A11', near(bal_due), f'Booking balances {bal_due}'), ('Dashboard', 'D11', 2, 'Not booked 2'),
              ('Dashboard', 'G11', near(spent / 7), 'Cost per day'), ('Budget', 'C7', near(food), 'Food actual'), ('Budget', 'D5', near(900 - 720), 'Transport difference'), ('Budget', 'B15', sum(PLANNED), 'Planned total'),
              ('Group split', 'B5', near(paid['Alex']), 'Alex paid'), ('Group split', 'C8', near(share['Riley']), 'Riley share incl. own souvenir'), ('Group split', 'D6', near(paid['Sam'] - share['Sam']), 'Sam balance'),
              ('Group split', 'D13', 0, 'Balances sum to zero'), ('Bookings', 'I6', near(720), 'Apartment balance due'), ('Bookings', 'K6', 'OVERDUE' if D(-14) < TODAY else 'DUE SOON', 'Apartment flag'),
              ('Bookings', 'K7', 'DUE SOON' if (D(1) - TODAY).days <= 7 else lambda v: v in (None, ''), 'Cooking class flag'), ('Bookings', 'K8', 'NOT BOOKED', 'Boat trip flag'), ('Itinerary', 'A9', 5, 'Day number 5'),
              ('Dashboard', 'A28', 'Apartment, 6 nights', 'First deadline'), ('Settings', 'B11', 4, 'Travellers 4')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'D5', 0, 'Blank spent 0'), ('Settings', 'B11', 0, 'Blank travellers 0')]))
    P.add_xlsx_test(test_xlsx(gs, [('Dashboard', 'D5', 0, 'Google copy spent 0'), ('Budget', 'C15', 0, 'Google copy actual 0')]))
    pg = b.find
    pv = Previews(P, T, ['tr1', 'tr2', 'tr6'], P.path('PDF', 'Travel_Binder_US_LETTER.pdf'),
                  [pg('Trip overview'), pg('Travel itinerary builder'), pg('Travel packing checklist'), pg('Travel budget calculator'), pg('Accommodation comparison sheet'), pg('Document checklist'),
                   pg('Daily activity planner'), pg('Family packing list'), pg('Trip memories journal')],
                  ['22 templates', 'Budget spreadsheet', 'Group expense split', 'Any destination'],
                  ['Destination worksheet & trip overview', 'Budget calculator', 'Transport & accommodation comparisons', 'Booking record', 'Itinerary builder & daily planner', 'Packing checklists (travel, personal, family)',
                   'Document checklist & organizer', 'Emergency & address contacts', 'Transportation schedule', 'Restaurant & activity research', 'Expense tracker & receipt log', 'Trip memories journal', 'Post-trip review & future ideas'],
                  labels={pg('Trip overview'): 'Trip overview', pg('Travel itinerary builder'): 'Itinerary', pg('Travel packing checklist'): 'Packing', pg('Travel budget calculator'): 'Budget',
                          pg('Accommodation comparison sheet'): 'Accommodation', pg('Document checklist'): 'Documents', pg('Daily activity planner'): 'Daily plan', pg('Family packing list'): 'Family packing',
                          pg('Trip memories journal'): 'Trip journal', 'use_head': 'Every trip, one command center', 'use_sub': 'Plan on paper, track money in the spreadsheet.',
                          'files': [('PDF', 'Binder — Letter & A4'), ('PDF', 'Fillable binder'), ('DOCX', '22 editable templates'), ('XLSX', 'Travel budget + Google copy')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Group split', max_rows=10, max_cols=5, start_row=4, title='Travel_Budget.xlsx — Group split', col_w=[150, 110, 110, 110, 200]),
                  xlsx_slides=[('Trip dashboard', 'Budget, bookings and balances at a glance', 'Planned vs actual, booking deadlines and who owes whom — calculated automatically.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=28, max_cols=8, start_row=4, title='Travel_Budget.xlsx — Dashboard', col_w=[210, 100, 20, 200, 100, 20, 200, 100]))])
    pv.build()
    finish(P, 'A complete, country-neutral travel planning system: a 22-template PDF binder (Letter & A4 + fillable), editable Word templates and a formula-tested travel budget spreadsheet with planned vs actual, bookings, itinerary and group expense sharing.',
           '1. Read the Quick-Start Guide.\n2. Print the pages you need from `PDF/Travel_Binder_*.pdf`.\n3. Track money in `SPREADSHEETS/Travel_Budget_BLANK.xlsx`.', SALES, compat=COMPAT, extra=NOTE)


if __name__ == '__main__':
    build()
