from products.common import *
import datetime as dt
from openpyxl.styles import Font

CSS = '''.fe{display:grid;grid-template-columns:1fr 1fr;gap:12px}.fe>div{border:1px solid var(--line);border-radius:8px;padding:10px 12px;background:#fff}
.fe b{display:block;font-family:var(--head);font-size:12pt;color:var(--accent);margin-bottom:3px}.fe code{font-family:var(--body);font-weight:700;color:var(--ink);font-size:9.5pt}
.fe p{margin:4px 0 0;font-size:8.6pt;color:var(--muted)}
'''
T0 = Theme(head='Barlow Condensed', body='Barlow', paper='#FFFFFF', ink='#1E2329', muted='#5D6670', accent='#D9480F', accent2='#2B6CB0',
           soft='#FFF1E8', line='#E3E6EA', header='left', cb='square', head_weight=600, radius='4px', head_track='0.01em', body_size='9.6pt')
T = Theme(**{**T0.__dict__, 'extra_css': CSS})
P = Product(30, '30_CAR_OWNERSHIP_MAINTENANCE_LOG', 'The Complete Car Ownership & Maintenance Log',
            'A practical vehicle record book — 25 logs and checklists for maintenance, fuel, expenses and service history, plus a vehicle spreadsheet with fuel economy, cost per mile/km and maintenance due tracking.', T, '$10', 'Home & Life Admin')
NOTE = ('Always follow your vehicle manufacturer\'s handbook for service intervals and specifications. The intervals in the sample spreadsheet are examples only. '
        'This log helps you keep records; it is not mechanical, legal or financial advice, and checklists do not replace a professional inspection.')


def logbook():
    d = Doc(P.info, 'Car Ownership & Maintenance Log', T, short='Car Ownership Log')
    d.cover('The Complete Car Ownership & *Maintenance* Log', 'Every service, fill-up, repair and cost — recorded in one place.', photo='cr1', style='split', kicker='Vehicle logbook', badge='25 logs')
    d.page('How to use this logbook', [
        Lead('A complete record makes maintenance easier, helps you spot problems early, shows your true cost of ownership and adds value when you sell.'),
        Steps([('Profile your vehicle', 'Vehicle, purchase, registration, insurance and warranty details.'), ('Log as you go', 'Mileage, fuel, services, oil changes, tyres, battery, brakes, repairs and parts.'),
               ('Track costs', 'Expense tracker, monthly cost report and annual review.'), ('Check & inspect', 'Pre-trip checklist and inspection records.'), ('Buy & sell well', 'Used vehicle inspection worksheet, sale preparation checklist and resale record.')]),
        Callout('Distances work in miles or kilometres, and fuel in gallons or litres — circle your units on each page and stay consistent.', 'Units'),
        Callout(NOTE, 'Important'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Log {n[0]:02d} · {kicker}')
            d.pages[-1].tid = n[0]

    d.divider('Vehicle Profile', 'The key facts, all in one place.', photo='cr9')
    tp('Vehicle information profile', [
        Fields(['Make', 'Model', 'Year', 'Trim / version', 'Colour', 'Body type', 'Engine / motor', 'Fuel type', 'Transmission', 'Drive (FWD/RWD/AWD)', 'VIN / chassis no.', 'Registration / plate'], cols=2),
        Table([('Specification', 2.2), ('Value', 3.8)], rows=0, rowh='0.42in', first_col_bold=True, title='Handy specifications (from your handbook)',
              data=[[s, ''] for s in ['Engine oil type & capacity', 'Tyre size', 'Tyre pressures (front / rear)', 'Fuel tank capacity', 'Wiper blade sizes', 'Bulb types', 'Battery type', 'Key / fob code']]),
        Fields(['Units: distance (mi / km)', 'Units: fuel (gal / L)'], cols=2),
    ], 'Profile')
    tp('Vehicle purchase record', [
        Fields(['Purchase date', 'Bought from', 'Address / contact', 'Odometer at purchase', 'New / used', 'Previous owners'], cols=2),
        Table([('Item', 2.4), ('Amount', 1.4), ('Notes', 2.2)], rows=0, rowh='0.42in', first_col_bold=True, title='Purchase costs',
              data=[[i, '', ''] for i in ['Agreed price', 'Trade-in value', 'Deposit', 'Taxes & fees', 'Registration', 'Extras / accessories', 'Extended warranty', 'TOTAL']]),
        Fields(['Finance provider', 'Term / rate', 'Monthly payment', 'Final payment date'], cols=2),
        Box('Documents received', [Checklist(['Title / ownership document', 'Service history', 'Spare key', 'Handbook', 'Warranty booklet', 'Receipt / bill of sale'], cols=3, compact=True)]),
    ], 'Purchase')
    tp('Registration information organizer', [
        Fields(['Registration / plate no.', 'Registered keeper / owner', 'Registration authority', 'Document reference'], cols=2),
        Table([('Year', 0.7), ('Renewal due', 1.1), ('Renewed on', 1.1), ('Cost', 0.9), ('Reference', 1.3), ('Notes', 0.9)], rows=10, rowh='0.42in', title='Registration / road tax renewals'),
        Fields(['Parking permit no.', 'Permit renewal', 'Toll account / tag', 'Account no.'], cols=2),
    ], 'Registration')
    tp('Insurance information tracker', [
        Fields(['Insurer', 'Policy number', 'Policy type / cover', 'Claims phone', 'Agent / broker', 'Excess / deductible'], cols=2),
        Table([('Policy year', 0.9), ('Start', 0.9), ('End', 0.9), ('Premium', 0.9), ('Insurer', 1.2), ('Notes', 1.2)], rows=8, rowh='0.42in', title='Policy history'),
        Table([('Date', 0.8), ('Claim / incident', 2.2), ('Claim no.', 1.0), ('Outcome', 2.0)], rows=4, rowh='0.42in', title='Claims & incidents'),
    ], 'Insurance')
    tp('Warranty details', [
        Table([('Warranty', 1.6), ('Provider', 1.2), ('Starts', 0.8), ('Ends (date / distance)', 1.2), ('Covers', 1.2)], rows=0, rowh='0.5in', first_col_bold=True,
              data=[[w, '', '', '', ''] for w in ['Manufacturer (bumper to bumper)', 'Powertrain', 'Battery / hybrid system', 'Corrosion', 'Extended warranty', 'Tyres', 'Battery (12V)', 'Repair / parts warranty', '']]),
        Box('Warranty claims', [Table([('Date', 0.8), ('Issue', 2.4), ('Claim ref', 1.0), ('Result', 1.4)], rows=4, rowh='0.36in')]),
    ], 'Warranty')
    d.divider('Mileage & Fuel', 'Know your distance, your fuel and your economy.', photo='cr3')
    ml = lambda: [Fields(['Year', 'Units (mi / km)'], cols=2),
                  Table([('Date', 0.7), ('Start odometer', 1.0), ('End odometer', 1.0), ('Distance', 0.7), ('Purpose', 0.9), ('Business?', 0.6), ('Notes', 1.1)], rows=0, rowh='0.38in', check_cols={5}, data=[[''] * 7 for _ in range(21)])]
    tp('Mileage recording log', ml(), 'Mileage', more=[(f'Mileage recording log ({k})', ml()) for k in (2, 3)])
    fl = lambda: [Fields(['Units: distance (mi / km)', 'Units: fuel (gal / L)'], cols=2),
                  Table([('Date', 0.6), ('Odometer', 0.8), ('Distance since last', 0.8), ('Fuel qty', 0.6), ('Price / unit', 0.6), ('Total cost', 0.7), ('Full?', 0.4), ('Economy', 0.6), ('Station', 0.9)], rows=0, rowh='0.38in', check_cols={6},
                        data=[[''] * 9 for _ in range(21)])]
    tp('Fuel purchase log', fl(), 'Fuel', more=[(f'Fuel purchase log ({k})', fl()) for k in (2, 3, 4)])
    tp('Fuel economy calculator', [
        Prose('Fill the tank completely, note the odometer, and next time you fill up completely use the distance driven and the fuel added.'),
        Raw('<div class="fe"><div><b>Miles per gallon (MPG)</b><code>MPG = miles driven ÷ gallons added</code><p>Example: 300 miles ÷ 10 gallons = 30 MPG. Higher is better.</p></div>'
            '<div><b>Litres per 100 km</b><code>L/100 km = litres added ÷ km driven × 100</code><p>Example: 40 L ÷ 500 km × 100 = 8.0 L/100 km. Lower is better.</p></div>'
            '<div><b>Kilometres per litre</b><code>km/L = km driven ÷ litres added</code><p>Example: 500 km ÷ 40 L = 12.5 km/L.</p></div>'
            '<div><b>Converting</b><code>L/100 km = 235.215 ÷ MPG (US gallons)</code><p>For imperial (UK) gallons use 282.481 ÷ MPG. Cost per distance = total fuel cost ÷ distance.</p></div></div>',
            docx_text=lambda w: [w.para(t) for t in ['MPG = miles driven ÷ gallons added (300 ÷ 10 = 30 MPG)', 'L/100 km = litres ÷ km × 100 (40 ÷ 500 × 100 = 8.0)', 'km/L = km ÷ litres (500 ÷ 40 = 12.5)', 'L/100 km = 235.215 ÷ MPG (US) or 282.481 ÷ MPG (UK)']]),
        Table([('#', 0.4), ('Distance driven', 1.2), ('Fuel added', 1.0), ('Economy', 1.0), ('Fuel cost', 1.0), ('Cost per distance', 1.4)], rows=0, rowh='0.42in', title='My calculations', data=[[str(i), '', '', '', '', ''] for i in range(1, 11)]),
    ], 'Fuel')
    d.divider('Service & Repairs', 'A complete service history adds value.', photo='cr2')
    sh = lambda: [Table([('Date', 0.6), ('Odometer', 0.8), ('Service / work done', 2.0), ('Garage', 1.0), ('Cost', 0.6), ('Next due', 0.9)], rows=0, rowh='0.5in', data=[[''] * 6 for _ in range(16)])]
    tp('Service history', sh(), 'Service', more=[(f'Service history ({k})', sh()) for k in (2, 3)])
    tp('Oil change record', [
        Fields(['Oil type / grade', 'Capacity', 'Filter part no.', 'Interval (handbook)'], cols=2),
        Table([('Date', 0.7), ('Odometer', 0.9), ('Oil used', 1.1), ('Filter changed', 0.8), ('Done by', 1.0), ('Cost', 0.6), ('Next due', 0.9)], rows=0, rowh='0.44in', check_cols={3}, data=[[''] * 7 for _ in range(16)]),
    ], 'Oil')
    tp('Tire rotation record', [
        Fields(['Tyre size', 'Rotation pattern', 'Interval', 'Pressures F / R'], cols=2),
        Table([('Date', 0.7), ('Odometer', 0.9), ('Rotation', 0.8), ('Balanced', 0.7), ('Alignment', 0.7), ('Done by', 1.1), ('Cost', 0.6), ('Next due', 0.5)], rows=0, rowh='0.44in', check_cols={2, 3, 4}, data=[[''] * 8 for _ in range(16)]),
    ], 'Tyres')
    tp('Tire condition log', [
        Prose('Record tread depth (mm or 32nds of an inch) and condition for each tyre. Check your local legal minimum tread depth.'),
        Table([('Date', 0.7), ('Odometer', 0.8), ('Front L', 0.7), ('Front R', 0.7), ('Rear L', 0.7), ('Rear R', 0.7), ('Spare', 0.6), ('Notes (damage, wear)', 1.1)], rows=0, rowh='0.44in', data=[[''] * 8 for _ in range(12)]),
        Table([('Position', 1.0), ('Brand / model', 1.6), ('Fitted on', 1.0), ('Odometer', 1.0), ('Cost', 1.4)], rows=0, rowh='0.36in', first_col_bold=True, title='Tyres fitted', data=[[p_, '', '', '', ''] for p_ in ['Front left', 'Front right', 'Rear left', 'Rear right']]),
    ], 'Tyres')
    tp('Battery maintenance record', [
        Fields(['Battery type / size', 'Brand', 'Installed on', 'Warranty until'], cols=2),
        Table([('Date', 0.7), ('Odometer', 0.9), ('Check / test result', 1.6), ('Terminals cleaned', 0.8), ('Replaced', 0.7), ('Cost', 0.6), ('Notes', 0.7)], rows=0, rowh='0.46in', check_cols={3, 4}, data=[[''] * 7 for _ in range(14)]),
        Callout('Electric and hybrid vehicles: also record high-voltage battery health checks and charging notes if your manufacturer provides them.', 'EV / hybrid'),
    ], 'Battery')
    tp('Brake service history', [
        Table([('Date', 0.7), ('Odometer', 0.9), ('Pads F / R', 0.8), ('Discs / rotors', 0.8), ('Fluid', 0.6), ('Garage', 1.0), ('Cost', 0.6), ('Notes', 0.6)], rows=0, rowh='0.48in', check_cols={4}, data=[[''] * 8 for _ in range(14)]),
        Box('Warning signs noticed', [Checklist(['Squealing or grinding', 'Vibration when braking', 'Soft / spongy pedal', 'Pulling to one side', 'Brake warning light'], cols=2, compact=True)]),
    ], 'Brakes')
    rp = lambda: [Table([('Date', 0.6), ('Odometer', 0.8), ('Problem', 1.4), ('Repair done', 1.4), ('Garage', 0.8), ('Cost', 0.5), ('Warranty', 0.5)], rows=0, rowh='0.56in', data=[[''] * 7 for _ in range(14)])]
    tp('Repair history', rp(), 'Repairs', more=[('Repair history (2)', rp())])
    tp('Inspection record', [
        Prose('Record official safety / emissions inspections (name varies by country) and any other inspections.'),
        Table([('Date', 0.7), ('Type', 1.0), ('Odometer', 0.8), ('Result', 0.7), ('Advisories / failures', 1.6), ('Next due', 0.7), ('Cost', 0.5)], rows=0, rowh='0.52in', data=[[''] * 7 for _ in range(14)]),
    ], 'Inspection')
    tp('Parts replacement log', [
        Table([('Date', 0.6), ('Odometer', 0.8), ('Part', 1.3), ('Brand / part no.', 1.2), ('Supplier', 0.9), ('Cost', 0.6), ('Warranty', 0.6)], rows=0, rowh='0.44in',
              data=[[''] * 7 for _ in range(18)]),
    ], 'Parts')
    tp('Mechanic and service center directory', [
        *[Box(f'Garage / specialist {k}', [Fields(['Name', 'Speciality', 'Phone', 'Address', 'Hours', 'Notes / rating'], cols=2)]) for k in range(1, 5)],
        Fields(['Roadside assistance', 'Membership no.'], cols=2),
    ], 'Directory')
    d.divider('Costs & Reviews', 'Your true cost of ownership.', photo='cr6')
    ex = lambda: [Fields(['Month / year', 'Currency'], cols=2),
                  Table([('Date', 0.6), ('Category', 1.1), ('Description', 1.9), ('Odometer', 0.8), ('Amount', 0.7), ('Paid by', 0.9)], rows=0, rowh='0.38in', data=[[''] * 6 for _ in range(21)])]
    tp('Vehicle expense tracker', ex(), 'Expenses', more=[(f'Vehicle expense tracker ({k})', ex()) for k in (2, 3)])
    mr = lambda: [Fields(['Month', 'Start odometer', 'End odometer', 'Distance driven'], cols=4),
                  Table([('Category', 2.0), ('Amount', 1.2), ('Notes', 2.8)], rows=0, rowh='0.4in', first_col_bold=True,
                        data=[[c, '', ''] for c in ['Fuel / charging', 'Maintenance & servicing', 'Repairs', 'Tyres', 'Insurance', 'Registration / tax', 'Loan / lease payment', 'Parking & tolls', 'Cleaning', 'Other', 'TOTAL']]),
                  Fields(['Cost per distance (total ÷ distance)', 'Average economy'], cols=2), Box('Notes', [Lines(3)])]
    tp('Monthly vehicle cost report', mr(), 'Monthly', more=[(f'Monthly vehicle cost report ({k})', mr()) for k in (2, 3)])
    tp('Annual maintenance review', [
        Fields(['Year', 'Start odometer', 'End odometer', 'Distance driven'], cols=4),
        Table([('Category', 2.0), ('Annual total', 1.2), ('Last year', 1.2), ('Notes', 1.6)], rows=0, rowh='0.38in', first_col_bold=True,
              data=[[c, '', '', ''] for c in ['Fuel / charging', 'Maintenance', 'Repairs', 'Tyres', 'Insurance', 'Registration / tax', 'Finance', 'Other', 'TOTAL', 'Cost per distance']]),
        Table([('Question', 2.2), ('Answer', 3.8)], rows=0, rowh='0.5in', first_col_bold=True, data=[[q, ''] for q in ['Work done this year', 'Recurring issues', 'Due next year', 'Keep, repair or replace?']]),
    ], 'Annual')
    d.divider('Checklists', 'Inspect, buy and sell with confidence.', photo='cr4')
    tp('Pre-trip vehicle inspection checklist', [
        Cols([Checklist(['Tyre pressures (incl. spare)', 'Tyre tread & damage', 'Engine oil level', 'Coolant level', 'Washer fluid', 'Brake fluid level'], title='Under the bonnet & tyres', compact=True),
              Checklist(['Headlights & indicators', 'Brake lights', 'Wipers', 'Mirrors & windows clean', 'Horn'], title='Lights & visibility', compact=True)],
             [Checklist(['Driving licence', 'Insurance & breakdown details', 'Registration documents', 'Phone charger', 'Navigation / maps'], title='Documents & tech', compact=True),
              Checklist(['Warning triangle / hi-vis (where required)', 'First-aid kit', 'Torch', 'Water & snacks', 'Blanket', 'Jump leads'], title='Emergency kit', compact=True)]),
        Fields(['Trip', 'Date', 'Odometer', 'Checked by'], cols=2),
    ], 'Pre-trip')
    UV = {'Exterior': ['Panels: dents, rust, uneven gaps', 'Paint match (signs of repair)', 'Glass: chips & cracks', 'Lights all working', 'Tyres: matching, tread, wear pattern'],
          'Interior': ['Seats & upholstery', 'Dashboard warning lights', 'Air-con & heating', 'Windows, locks & electrics', 'Odometer reading plausible'],
          'Under the bonnet': ['Oil level & colour', 'Coolant level & colour', 'Leaks or residue', 'Belts & hoses', 'Battery condition'],
          'Test drive': ['Starts easily from cold', 'Smooth gear changes', 'Brakes straight & quiet', 'Steering straight', 'No odd noises or smells'],
          'Documents': ['Ownership document matches seller', 'VIN matches documents', 'Service history', 'Inspection history', 'Outstanding finance / history check']}
    uv = lambda secs: Table([('Check', 2.8), ('Good', 0.6), ('Fair', 0.6), ('Poor', 0.6), ('Notes', 1.4)], rows=0, rowh='0.36in', check_cols={1, 2, 3},
                            data=[[it, '', '', '', ''] for sec in secs for it in [f'— {sec.upper()} —'] + UV[sec]])
    tp('Used vehicle inspection worksheet', [
        Fields(['Vehicle', 'Seller', 'Asking price', 'Odometer'], cols=4),
        uv(['Exterior', 'Interior', 'Under the bonnet']),
    ], 'Buying', more=[('Used vehicle inspection worksheet (2)', [
        uv(['Test drive', 'Documents']),
        Fields(['Overall condition', 'Estimated repairs', 'Fair price', 'Decision'], cols=2),
        Callout('Consider a professional pre-purchase inspection and a vehicle history check before you buy.', 'Tip'),
        Lines(4, 'Notes', fill=True)])])
    tp('Vehicle sale preparation checklist', [
        Cols([Checklist(['Gather service history & receipts', 'Ownership / title document', 'Spare keys & handbook', 'Inspection certificate (if required)', 'Settle or note outstanding finance'], title='Paperwork', compact=True),
              Checklist(['Research market value', 'Set asking & minimum price', 'Decide where to advertise'], title='Pricing', compact=True)],
             [Checklist(['Deep clean inside & out', 'Fix small faults', 'Top up fluids', 'Remove personal items', 'Take clear photos'], title='Preparation', compact=True),
              Checklist(['Meet safely', 'Accompany test drives', 'Confirm payment before handing over', 'Complete transfer paperwork', 'Cancel insurance / tolls'], title='Sale day', compact=True)]),
        Lines(4, 'Notes', fill=True),
    ], 'Selling')
    tp('Vehicle resale information record', [
        Fields(['Date sold', 'Odometer at sale', 'Buyer name', 'Buyer contact', 'Sale price', 'Payment method'], cols=2),
        Table([('Item', 2.4), ('Amount', 1.4), ('Notes', 2.2)], rows=0, rowh='0.42in', first_col_bold=True, title='Ownership summary',
              data=[[i, '', ''] for i in ['Purchase price', 'Total running costs', 'Sale price', 'Net cost of ownership', 'Years owned', 'Distance driven', 'Cost per distance']]),
        Box('Handover checklist', [Checklist(['Keys handed over', 'Documents handed over', 'Transfer of ownership submitted', 'Insurance cancelled', 'Receipt given / signed'], cols=2, compact=True)]),
    ], 'Resale')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
SCHED = [('Oil & filter change', 5000, 6), ('Tyre rotation', 6000, 6), ('Brake inspection', 12000, 12), ('Air filter', 15000, 12), ('Cabin filter', 15000, 12),
         ('Coolant check / change', 30000, 24), ('Battery check', None, 12), ('Wiper blades', None, 12), ('Safety inspection', None, 12), ('Spark plugs', 60000, 60)]
START_ODO = 42000
FUEL = [(D(-150), 42320, 10.2, 36.70, 'Yes'), (D(-120), 42640, 10.6, 38.10, 'Yes'), (D(-95), 42950, 10.0, 37.00, 'Yes'), (D(-70), 43270, 10.4, 39.50, 'Yes'),
        (D(-45), 43590, 10.8, 41.00, 'Yes'), (D(-25), 43880, 6.0, 23.40, 'No'), (D(-8), 44190, 10.1, 39.40, 'Yes')]
SERV = [(D(-200), 41500, 'Oil & filter change', 'Synthetic oil + filter', 'Corner Garage', 85), (D(-140), 42400, 'Tyre rotation', 'Rotate & balance', 'Tyre Centre', 40),
        (D(-60), 43400, 'Brake inspection', 'Front pads replaced', 'Corner Garage', 210), (D(-300), 40200, 'Battery check', 'Load test OK', 'Corner Garage', 0),
        (D(-370), 39000, 'Safety inspection', 'Passed', 'Test Centre', 55)]
EXPS = [(D(-160), 'Insurance', 'Annual premium', 640), (D(-90), 'Parking & tolls', 'Monthly parking', 60), (D(-30), 'Cleaning', 'Valet', 35), (D(-10), 'Registration / tax', 'Annual renewal', 180)]
ECATS = ['Insurance', 'Registration / tax', 'Loan / lease', 'Parking & tolls', 'Cleaning', 'Accessories', 'Tyres', 'Repairs', 'Other']


def edate(d0, months):
    m = d0.month - 1 + months
    y, m = d0.year + m // 12, m % 12 + 1
    import calendar
    return dt.date(y, m, min(d0.day, calendar.monthrange(y, m)[1]))


def spreadsheet(sample, path, charts=True):
    x = XL(accent='#D9480F', soft='#FFF1E8', ink='#1E2329', accent2='#2B6CB0')
    x.instructions('Vehicle Log', 'Mileage, fuel economy, cost per mile/km, service history, maintenance due dates and a monthly cost dashboard.', [
        ('Set up', ['1. Settings — vehicle, distance unit (miles or km), fuel unit (gallons or litres), currency label, starting odometer and warning thresholds.',
                    '2. Maintenance schedule (Settings) — edit service types and intervals from YOUR vehicle handbook. The sample intervals are examples only.']),
        ('Log', ['3. Fuel — one row per fill-up in date order: date, odometer, quantity, total cost, full tank Yes/No. Distance, price per unit and economy are automatic (economy needs a full fill).',
                 '4. Service — date, odometer, service type (dropdown), work done, garage and cost.', '5. Expenses — insurance, tax, parking, finance and other costs.']),
        ('Results', ['Maintenance tab: last done, next due (date and distance) and status — OVERDUE, DUE SOON or OK.', 'Monthly tab and Dashboard: costs by month, cost per distance unit and average economy.']),
        ('Important', [NOTE]),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. A Google Sheets–ready copy (no charts) is included. Functions: SUMIFS, COUNTIFS, SUMPRODUCT, MAX, EDATE, INDEX, IFERROR, TODAY. Not tested inside Google Sheets itself — check results after importing.',
                           'Sample vehicle, garages and amounts are fictional.'])])
    S = x.sheet('Settings', 'Vehicle Settings', 'Edit the yellow cells.', widths=[34, 20, 4, 28, 14, 14])
    vals = [('Vehicle name', 'Family hatchback' if sample else None), ('Make / model / year', 'Example model, 2019' if sample else None), ('Distance unit', 'miles'), ('Fuel unit', 'gallons'),
            ('Currency (label)', 'Any'), ('Starting odometer', START_ODO if sample else None), ('Purchase date', D(-400) if sample else None), ('Purchase price', 14500 if sample else None),
            ('"Due soon" if within this distance', 500), ('"Due soon" if within this many days', 30)]
    for i, (lab, v) in enumerate(vals):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); S.cell(row=5 + i, column=2, value=v)
    x.grid(S, 5, 14, 1, 2, inputs={2}); S['B11'].number_format = 'dd mmm yyyy'; S['B12'].number_format = '#,##0'; S['B10'].number_format = '#,##0'
    x.dv_list(S, 'B7', ['miles', 'km']); x.dv_list(S, 'B8', ['gallons', 'litres'])
    x.headers(S, 4, ['Maintenance schedule (from your handbook)', 'Every (distance)', 'Every (months)'], col=4)
    for i in range(14):
        s = SCHED[i] if i < len(SCHED) else (None, None, None)
        S.cell(row=5 + i, column=4, value=s[0]); S.cell(row=5 + i, column=5, value=s[1]); S.cell(row=5 + i, column=6, value=s[2])
    x.grid(S, 5, 18, 4, 6, inputs={4, 5, 6}, fmt={5: '#,##0'})
    F = x.sheet('Fuel', 'Fuel Log', 'Enter fill-ups in date order. Economy is shown only for full-tank fills.', widths=[13, 12, 10, 11, 12, 9, 12, 12, 13, 22])
    x.headers(F, 4, ['Date', 'Odometer', 'Quantity', 'Total cost', 'Full tank?', 'Distance', 'Price / unit', 'Economy (dist/unit)', 'Per 100 dist.', 'Station / notes'])
    if sample:
        for i, f in enumerate(FUEL):
            x.put(F, 5 + i, 1, [list(f)])
    NF = 1500
    for r in range(5, 5 + NF):
        prev = 'Settings!$B$10' if r == 5 else f'IF(B{r-1}="",Settings!$B$10,B{r-1})'
        F[f'F{r}'] = f'=IF(OR(B{r}="",N({prev})=0),"",B{r}-{prev})'
        F[f'G{r}'] = f'=IF(OR(N(C{r})=0,D{r}=""),"",D{r}/C{r})'
        F[f'H{r}'] = f'=IF(OR(E{r}<>"Yes",F{r}="",N(C{r})=0),"",F{r}/C{r})'
        F[f'I{r}'] = f'=IF(OR(H{r}="",N(F{r})=0),"",C{r}/F{r}*100)'
    x.grid(F, 5, 4 + NF, 1, 10, inputs={1, 2, 3, 4, 5, 10}, fmt={1: 'dd mmm yyyy', 2: '#,##0', 3: '0.00', 4: '#,##0.00', 6: '#,##0', 7: '0.000', 8: '0.0', 9: '0.0'})
    x.dv_date(F, f'A5:A{4+NF}'); x.dv_list(F, f'E5:E{4+NF}', ['Yes', 'No']); x.dv_num(F, f'B5:B{4+NF}', 0, 10000000); x.dv_num(F, f'C5:C{4+NF}', 0, 1000)
    F.freeze_panes = 'A5'
    Sv = x.sheet('Service', 'Service History', 'Choose the service type from the dropdown so the Maintenance tab can track it.', widths=[13, 12, 26, 32, 20, 11])
    x.headers(Sv, 4, ['Date', 'Odometer', 'Service type', 'Work done', 'Garage', 'Cost'])
    if sample:
        for i, s in enumerate(SERV):
            x.put(Sv, 5 + i, 1, [list(s)])
    NS = 1000
    x.grid(Sv, 5, 4 + NS, 1, 6, inputs=set(range(1, 7)), fmt={1: 'dd mmm yyyy', 2: '#,##0', 6: '#,##0.00'})
    x.dv_date(Sv, f'A5:A{4+NS}'); x.dv_list(Sv, f'C5:C{4+NS}', formula='Settings!$D$5:$D$18')
    Sv.freeze_panes = 'A5'
    E = x.sheet('Expenses', 'Other Vehicle Expenses', 'Fuel and service costs come from their own tabs — record everything else here.', widths=[13, 20, 34, 11])
    x.headers(E, 4, ['Date', 'Category', 'Description', 'Amount'])
    if sample:
        for i, e in enumerate(EXPS):
            x.put(E, 5 + i, 1, [list(e)])
    NE = 1000
    x.grid(E, 5, 4 + NE, 1, 4, inputs={1, 2, 3, 4}, fmt={1: 'dd mmm yyyy', 4: '#,##0.00'})
    x.dv_date(E, f'A5:A{4+NE}'); x.dv_list(E, f'B5:B{4+NE}', ECATS)
    FC = lambda c: f'Fuel!${c}$5:${c}${4+NF}'
    SC = lambda c: f'Service!${c}$5:${c}${4+NS}'
    EC = lambda c: f'Expenses!${c}$5:${c}${4+NE}'
    M = x.sheet('Maintenance', 'Maintenance Due', 'Status uses whichever comes first: the distance or the date interval.', widths=[26, 13, 13, 13, 14, 13, 12, 14])
    x.headers(M, 4, ['Service', 'Last done', 'Last odometer', 'Next due date', 'Next due odometer', 'Distance left', 'Days left', 'Status'])
    M['J4'] = 'Current odometer'; M['J4'].font = Font(bold=True)
    M['J5'] = f'=MAX(N(Settings!B10),MAX({FC("B")}),MAX({SC("B")}))'; M['J5'].number_format = '#,##0'
    for i in range(14):
        r = 5 + i
        M[f'A{r}'] = f'=IF(Settings!D{5+i}="","",Settings!D{5+i})'
        M[f'B{r}'] = f'=IF(A{r}="","",IF(COUNTIF({SC("C")},A{r})=0,"",SUMPRODUCT(MAX(({SC("C")}=A{r})*({SC("A")})))))'
        M[f'C{r}'] = f'=IF(A{r}="","",IF(COUNTIF({SC("C")},A{r})=0,"",SUMPRODUCT(MAX(({SC("C")}=A{r})*({SC("B")})))))'
        M[f'D{r}'] = f'=IF(OR(B{r}="",N(Settings!F{5+i})=0),"",EDATE(B{r},Settings!F{5+i}))'
        M[f'E{r}'] = f'=IF(OR(C{r}="",N(Settings!E{5+i})=0),"",C{r}+Settings!E{5+i})'
        M[f'F{r}'] = f'=IF(E{r}="","",E{r}-$J$5)'
        M[f'G{r}'] = f'=IF(D{r}="","",D{r}-TODAY())'
        M[f'H{r}'] = (f'=IF(A{r}="","",IF(B{r}="","NO RECORD",IF(OR(AND(F{r}<>"",N(F{r})<0),AND(G{r}<>"",N(G{r})<0)),"OVERDUE",'
                      f'IF(OR(AND(F{r}<>"",N(F{r})<=Settings!$B$13),AND(G{r}<>"",N(G{r})<=Settings!$B$14)),"DUE SOON","OK"))))')
    x.grid(M, 5, 18, 1, 8, fmt={2: 'dd mmm yyyy', 3: '#,##0', 4: 'dd mmm yyyy', 5: '#,##0', 6: '#,##0', 7: '0'})
    for flag, bg, fg in (('OVERDUE', 'FDE2E1', 'B42318'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('OK', 'E3F6EA', '1E7B46'), ('NO RECORD', 'EEF2F6', '5D6670')):
        x.cf(M, 'H5:H18', f'H5="{flag}"', bg, fg, bold=True)
    Mo = x.sheet('Monthly', 'Monthly Costs (last 12 months)', 'Distance = sum of distances on fuel fills in that month.', widths=[12, 11, 11, 11, 11, 11, 13])
    x.headers(Mo, 4, ['Month', 'Fuel', 'Service', 'Other', 'Total', 'Distance', 'Cost / distance'])
    for i in range(12):
        r = 5 + i
        Mo[f'A{r}'] = f'=DATE(YEAR(TODAY()),MONTH(TODAY())-{11 - i},1)'
        rng = lambda c, col: f'{c(col)},">="&A{r},{c(col)},"<"&EDATE(A{r},1)'
        Mo[f'B{r}'] = f'=SUMIFS({FC("D")},{rng(FC, "A")})'
        Mo[f'C{r}'] = f'=SUMIFS({SC("F")},{rng(SC, "A")})'
        Mo[f'D{r}'] = f'=SUMIFS({EC("D")},{rng(EC, "A")})'
        Mo[f'E{r}'] = f'=B{r}+C{r}+D{r}'
        Mo[f'F{r}'] = f'=SUMIFS({FC("F")},{rng(FC, "A")})'
        Mo[f'G{r}'] = f'=IF(F{r}=0,"",E{r}/F{r})'
    Mo['A17'] = 'TOTAL'
    for c in 'BCDEF':
        Mo[f'{c}17'] = f'=SUM({c}5:{c}16)'
    Mo['G17'] = '=IF(F17=0,"",E17/F17)'
    x.grid(Mo, 5, 17, 1, 7, fmt={1: 'mmm yyyy', 2: '#,##0', 3: '#,##0', 4: '#,##0', 5: '#,##0', 6: '#,##0', 7: '0.00'})
    for c in 'ABCDEFG':
        Mo[f'{c}17'].font = Font(bold=True)
    if charts:
        x.chart(Mo, 'col', 'I4', Reference(Mo, min_col=2, max_col=4, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Monthly vehicle costs', w=17, hgt=9)
    Db = x.sheet('Dashboard', 'Vehicle Dashboard', None, widths=[28, 14, 4, 28, 14, 4, 28, 14])
    x.kpi(Db, 4, 1, 'CURRENT ODOMETER', '=Maintenance!J5', '#,##0')
    x.kpi(Db, 4, 4, 'DISTANCE TRACKED', '=IF(N(Settings!B10)=0,0,Maintenance!J5-Settings!B10)', '#,##0')
    x.kpi(Db, 4, 7, 'TOTAL RUNNING COSTS', f'=SUM({FC("D")})+SUM({SC("F")})+SUM({EC("D")})', '#,##0')
    x.kpi(Db, 7, 1, 'COST PER DISTANCE UNIT', '=IF(D5=0,0,G5/D5)', '0.00')
    x.kpi(Db, 7, 4, 'AVERAGE ECONOMY (DIST / FUEL UNIT)', f'=IFERROR(SUMIFS({FC("F")},{FC("H")},">0")/SUMIFS({FC("C")},{FC("H")},">0"),0)', '0.0')
    x.kpi(Db, 7, 7, 'AVERAGE FUEL PRICE / UNIT', f'=IFERROR(SUM({FC("D")})/SUM({FC("C")}),0)', '0.000')
    x.kpi(Db, 10, 1, 'COSTS THIS MONTH', '=Monthly!E16', '#,##0')
    x.kpi(Db, 10, 4, 'MAINTENANCE OVERDUE', '=COUNTIF(Maintenance!H5:H18,"OVERDUE")', '0')
    x.kpi(Db, 10, 7, 'MAINTENANCE DUE SOON', '=COUNTIF(Maintenance!H5:H18,"DUE SOON")', '0')
    Db['A13'] = '="Units: "&Settings!B7&" · "&Settings!B8&" · currency: "&Settings!B9'; Db['A13'].font = Font(italic=True, color='5D6670')
    x.section(Db, 'A15', 'Maintenance status')
    x.headers(Db, 16, ['Service', 'Status', '', 'Next due date', 'Next due odometer'], fill='D9480F')
    for i in range(10):
        r = 17 + i
        Db[f'A{r}'] = f'=Maintenance!A{5+i}'; Db[f'B{r}'] = f'=Maintenance!H{5+i}'; Db[f'D{r}'] = f'=Maintenance!D{5+i}'; Db[f'E{r}'] = f'=Maintenance!E{5+i}'
    x.grid(Db, 17, 26, 1, 5, fmt={4: 'dd mmm yyyy', 5: '#,##0'})
    for flag, bg, fg in (('OVERDUE', 'FDE2E1', 'B42318'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('OK', 'E3F6EA', '1E7B46')):
        x.cf(Db, 'B17:B26', f'B17="{flag}"', bg, fg, bold=True)
    x.section(Db, 'G15', 'Costs by type (all time)')
    x.headers(Db, 16, ['Type', 'Amount'], col=7, fill='2B6CB0')
    for i, (lab, f) in enumerate([('Fuel', f'=SUM({FC("D")})'), ('Service & maintenance', f'=SUM({SC("F")})')] + [(c, f'=SUMIFS({EC("D")},{EC("B")},"{c}")') for c in ECATS]):
        Db[f'G{17+i}'] = lab; Db[f'H{17+i}'] = f
    x.grid(Db, 17, 27, 7, 8, fmt={8: '#,##0'})
    if charts:
        x.chart(Db, 'col', 'J4', Reference(Mo, min_col=5, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Total cost by month', w=13, hgt=7.5)
        x.chart(Db, 'pie', 'J20', Reference(Db, min_col=8, min_row=16, max_row=27), Reference(Db, min_col=7, min_row=17, max_row=27), 'Costs by type', w=13, hgt=7.5)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Complete Car Ownership & Maintenance Log', price='$10',
    tagline='A practical vehicle record book — 25 logs and checklists, plus a vehicle spreadsheet with fuel economy, cost per mile/km, service history and maintenance due-date tracking.',
    cover_text='CAR OWNERSHIP & MAINTENANCE LOG — Service history · Fuel economy · Costs · Maintenance due tracker',
    description="""Keep every service, fill-up, repair and cost for your vehicle in one organised place — and always know what maintenance is due next.

**Printable logbook (25 logs & checklists):** vehicle profile · purchase record · registration organizer · insurance tracker · warranty details · mileage log · fuel purchase log · fuel economy calculator · service history · oil change record · tyre rotation record · tyre condition log · battery maintenance · brake service history · repair history · inspection record · parts replacement log · mechanic directory · expense tracker · monthly cost report · annual maintenance review · pre-trip inspection checklist · used vehicle inspection worksheet · sale preparation checklist · resale information record.

**Vehicle spreadsheet:** mileage tracking, automatic fuel economy (distance per fuel unit and per-100 figure), cost per mile/km, service history, maintenance due dates by distance *and* time with OVERDUE / DUE SOON highlighting, monthly cost dashboard. Editable distance (miles/km), fuel (gallons/litres) and currency settings. Sample and clean versions plus a Google Sheets–ready copy.

*Always follow your manufacturer's handbook for service intervals — sample intervals are examples only.*""",
    customer='Car owners, families with more than one vehicle, new drivers and anyone buying or selling a used car who wants organised records.',
    benefits=['Never miss scheduled maintenance', 'Know your real fuel economy', 'See your true cost per mile/km', 'Keep a complete service history', 'Add value and trust when selling', 'Find receipts and records fast',
              'Spot rising costs early', 'Inspect used cars methodically', 'Prepare for road trips safely', 'Works in miles or kilometres, any currency'],
    included=['Car ownership logbook (PDF, Letter & A4 + fillable)', '25 logs as separate editable DOCX files', 'Vehicle spreadsheet — sample, clean & Google Sheets–ready', 'Quick-Start Guide'],
    how=['Fill in the vehicle profile and documents.', 'Enter your handbook service intervals.', 'Log fuel, services and expenses as they happen.', 'Check the maintenance tab for what\'s due.', 'Review costs monthly and yearly.'],
    faq=[('Does it work with kilometres and litres?', 'Yes — choose miles or km and gallons or litres in Settings; labels and calculations work with either.'), ('Does it work for electric cars?', 'Yes for service, tyres, costs and maintenance. Record charging costs as expenses; the fuel economy log is designed for liquid fuel.'),
         ('Are the service intervals correct for my car?', 'Sample intervals are examples only. Enter the intervals from your own handbook.'), ('Does it work in Google Sheets?', 'A Google Sheets–ready copy (no charts) is included. Formulas were tested in LibreOffice Calc, not inside Google Sheets — check after importing.'),
         ('Can I track more than one vehicle?', 'Use one spreadsheet copy and one printed logbook per vehicle.')],
    alt_titles=['Vehicle Maintenance Log & Spreadsheet', 'Car Service Record Book', 'Auto Maintenance Tracker', 'Mileage & Fuel Log', 'Car Owner\'s Record Keeper'],
    keywords=['car maintenance log', 'vehicle maintenance tracker', 'mileage log', 'fuel log', 'car service record', 'auto expense tracker', 'oil change log', 'car organizer', 'cost per mile', 'used car checklist'],
    pins=['Car maintenance log printable', 'Track your real fuel economy', 'Cost per mile spreadsheet', 'Never miss an oil change', 'Used car inspection checklist', 'Pre-road-trip car checklist',
          'Selling your car? Prepare with this list', 'Vehicle expense tracker', 'Tyre rotation and tread log', 'Car ownership binder'],
    carousels=['10 things to log for your car', 'How to calculate fuel economy', 'Used car inspection basics', 'Road trip car checklist', 'Inside the Car Ownership Log'],
    ads=['Maintenance tab: "Know what\'s due — before the warning light."', 'Fuel log: "Your real MPG, calculated."', 'Service history: "Records that add resale value."', 'Dashboard: "Cost per mile, every month."', 'Used car worksheet: "Buy with confidence."'],
    hooks=['When was your last oil change?', 'What does your car really cost per mile?', 'Selling your car soon?', 'Records = resale value.', 'Never miss maintenance again.'],
    upsells=['Travel Planning Command Center — for road trips (Product 28)', 'Bundle: Home & Life Admin Collection'],
)


def build():
    P.setup()
    lb = logbook()
    P.add_doc(lb, 'Car_Ownership_Log', 'Car ownership & maintenance logbook (25 logs)', docx=True, docx_desc='Full logbook in one editable Word file', fillable=True)
    qs = quickstart(P, T, 'Welcome! Fill in your vehicle profile and handbook intervals once — then log as you go.',
                    [('Profile', 'Vehicle, purchase, registration, insurance, warranty.'), ('Mileage & fuel', 'Mileage and fuel logs, economy calculator.'), ('Service', 'Service, oil, tyres, battery, brakes, repairs.'),
                     ('Costs', 'Expenses, monthly report, annual review.'), ('Checklists', 'Pre-trip, used car, sale & resale.')],
                    [('Car_Ownership_Log_*.pdf', 'Printable logbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Templates_US_LETTER / A4', '25 editable DOCX'), ('Vehicle_Log_*.xlsx', 'Spreadsheet (sample, clean, Google Sheets)')],
                    sheet_steps=[('Settings', 'Units, odometer, intervals.'), ('Fuel', 'Fill-ups & economy.'), ('Service', 'Work done & costs.'), ('Maintenance', 'What\'s due next.'), ('Dashboard', 'Costs & cost per distance.')],
                    tips=['Keep receipts in one folder', 'Use handbook intervals', 'Log every fill-up in order', 'Check tyres monthly', 'Note warning signs early'], photo='cr1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, lb, 'Templates', 'tid', 'Log')
    samp, blank, gs = (P.path('SPREADSHEETS', f'Vehicle_Log_{t}.xlsx') for t in ('SAMPLE', 'BLANK', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); spreadsheet(True, samp); spreadsheet(False, gs, charts=False)
    for f, dsc in [('BLANK', 'Vehicle log — blank (clean) workbook'), ('SAMPLE', 'Vehicle log — sample data (fictional)'), ('GOOGLE_SHEETS_READY', 'Vehicle log — Google Sheets–ready copy (no charts)')]:
        P.add_file(f'SPREADSHEETS/Vehicle_Log_{f}.xlsx', dsc)
    cur = max(FUEL[-1][1], max(s[1] for s in SERV))
    total = sum(f[3] for f in FUEL) + sum(s[5] for s in SERV) + sum(e[3] for e in EXPS)
    prev = [START_ODO] + [f[1] for f in FUEL[:-1]]
    dist = [f[1] - p_ for f, p_ in zip(FUEL, prev)]
    full = [(dd, f[2]) for dd, f in zip(dist, FUEL) if f[4] == 'Yes']
    econ = sum(a for a, _ in full) / sum(b for _, b in full)
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)

    def status(name):
        i = [s[0] for s in SCHED].index(name); _, di, mo = SCHED[i]
        rec = [s for s in SERV if s[2] == name]
        if not rec:
            return 'NO RECORD'
        ld = max(r[0] for r in rec); lo = max(r[1] for r in rec)
        dl = (lo + di - cur) if di else None; dd = (edate(ld, mo) - TODAY).days if mo else None
        if (dl is not None and dl < 0) or (dd is not None and dd < 0):
            return 'OVERDUE'
        if (dl is not None and dl <= 500) or (dd is not None and dd <= 30):
            return 'DUE SOON'
        return 'OK'
    sts = [status(s[0]) for s in SCHED]
    month_start = TODAY.replace(day=1)
    this_month = sum(f[3] for f in FUEL if f[0] >= month_start) + sum(s[5] for s in SERV if s[0] >= month_start) + sum(e[3] for e in EXPS if e[0] >= month_start)
    checks = [('Dashboard', 'A5', cur, f'Current odometer {cur}'), ('Dashboard', 'D5', cur - START_ODO, 'Distance tracked'), ('Dashboard', 'G5', near(total), f'Total costs {total:.2f}'),
              ('Dashboard', 'A8', near(total / (cur - START_ODO)), 'Cost per distance'), ('Dashboard', 'D8', near(econ), f'Average economy {econ:.2f}'), ('Dashboard', 'G8', near(sum(f[3] for f in FUEL) / sum(f[2] for f in FUEL)), 'Avg fuel price'),
              ('Dashboard', 'A11', near(this_month), f'Costs this month {this_month}'), ('Dashboard', 'D11', sts.count('OVERDUE'), f'Overdue {sts.count("OVERDUE")}'), ('Dashboard', 'G11', sts.count('DUE SOON'), f'Due soon {sts.count("DUE SOON")}'),
              ('Fuel', 'F5', 320, 'First distance from start odometer'), ('Fuel', 'H5', near(320 / 10.2), 'First economy'), ('Fuel', 'H10', lambda v: v in (None, ''), 'Partial fill: no economy'),
              ('Fuel', 'I6', near(10.6 / 320 * 100), 'Per-100 figure'), ('Maintenance', 'H5', sts[0], f'Oil status {sts[0]}'), ('Maintenance', 'H6', sts[1], f'Tyre rotation {sts[1]}'),
              ('Maintenance', 'H7', sts[2], f'Brakes {sts[2]}'), ('Maintenance', 'H8', 'NO RECORD', 'Air filter no record'), ('Maintenance', 'H13', sts[8], f'Inspection {sts[8]}'),
              ('Maintenance', 'E5', 41500 + 5000, 'Oil next due odometer'), ('Maintenance', 'D5', lambda v: str(v)[:10] == edate(SERV[0][0], 6).isoformat(), 'Oil next due date'),
              ('Monthly', 'E17', near(sum(f[3] for f in FUEL if f[0] >= edate(month_start, -11)) + sum(s[5] for s in SERV if s[0] >= edate(month_start, -11)) + sum(e[3] for e in EXPS if e[0] >= edate(month_start, -11))), '12-month total')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'G5', 0, 'Blank total 0'), ('Maintenance', 'H5', 'NO RECORD', 'Blank: no record')]))
    P.add_xlsx_test(test_xlsx(gs, [('Dashboard', 'G5', 0, 'Google copy total 0'), ('Dashboard', 'D8', 0, 'Google copy economy 0')]))
    pg = lb.find
    pv = Previews(P, T, ['cr1', 'cr3', 'cr8'], P.path('PDF', 'Car_Ownership_Log_US_LETTER.pdf'),
                  [pg('Vehicle information profile'), pg('Service history'), pg('Fuel purchase log'), pg('Fuel economy calculator'), pg('Used vehicle inspection worksheet'), pg('Tire condition log'),
                   pg('Monthly vehicle cost report'), pg('Pre-trip vehicle inspection checklist'), pg('Oil change record')],
                  ['25 logs', 'Maintenance due tracker', 'Fuel economy', 'Miles or km'],
                  ['Vehicle profile & purchase record', 'Registration, insurance & warranty', 'Mileage log', 'Fuel log & economy calculator', 'Service, oil, tyre & battery records', 'Brake, repair & parts history',
                   'Inspection record', 'Mechanic directory', 'Expense tracker & monthly report', 'Annual maintenance review', 'Pre-trip checklist', 'Used car inspection worksheet', 'Sale preparation & resale record'],
                  labels={pg('Vehicle information profile'): 'Vehicle profile', pg('Service history'): 'Service history', pg('Fuel purchase log'): 'Fuel log', pg('Fuel economy calculator'): 'Economy calculator',
                          pg('Used vehicle inspection worksheet'): 'Used car check', pg('Tire condition log'): 'Tyre condition', pg('Monthly vehicle cost report'): 'Monthly costs',
                          pg('Pre-trip vehicle inspection checklist'): 'Pre-trip check', pg('Oil change record'): 'Oil changes', 'use_head': 'Every service, every mile, every cost',
                          'use_sub': 'Print the logbook, or track it all in the spreadsheet.', 'files': [('PDF', 'Logbook — Letter & A4'), ('PDF', 'Fillable logbook'), ('DOCX', '25 editable logs'), ('XLSX', 'Vehicle log + Google copy')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Maintenance', max_rows=11, max_cols=8, start_row=4, title='Vehicle_Log.xlsx — Maintenance', col_w=[170, 90, 90, 90, 100, 90, 70, 90]),
                  xlsx_slides=[('Vehicle dashboard', 'Costs, economy and what\'s due', 'Cost per distance, average economy, monthly costs and maintenance status — calculated automatically.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=24, max_cols=8, start_row=4, title='Vehicle_Log.xlsx — Dashboard', col_w=[210, 100, 20, 210, 100, 20, 190, 90]))])
    pv.build()
    finish(P, 'A practical vehicle ownership record book: a 25-log printable logbook (Letter & A4 + fillable), editable Word logs and a formula-tested vehicle spreadsheet with fuel economy, cost per distance, service history and maintenance due tracking (sample, clean and Google Sheets–ready).',
           '1. Read the Quick-Start Guide.\n2. Print `PDF/Car_Ownership_Log_*.pdf` (or use the fillable PDF / Word logs).\n3. Enter your units and handbook intervals in `SPREADSHEETS/Vehicle_Log_BLANK.xlsx` → Settings.', SALES, compat=COMPAT, extra=NOTE)


if __name__ == '__main__':
    build()
