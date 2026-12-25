from products.common import *
import datetime as dt

T = Theme(head='Manrope', body='Inter', paper='#FFFFFF', ink='#1E2B33', muted='#64717A', accent='#3C7A4E', accent2='#E0A030',
          soft='#EDF5EE', line='#DCE6DE', header='left', cb='square', head_weight=700, radius='8px', head_track='-0.02em', body_size='9.5pt')
P = Product(12, '12_SMART_GROCERY_BUDGET_TOOLKIT', 'The Smart Grocery Budget Toolkit',
            'Plan your grocery spending, compare prices and see exactly where the food money goes.', T, '$10', 'Food & Household')

CATS = ['Fruit & vegetables', 'Meat & fish', 'Dairy & eggs', 'Bakery', 'Pantry staples', 'Frozen', 'Snacks & treats', 'Drinks', 'Household & cleaning', 'Personal care', 'Baby & pet', 'Other']
SECTIONS = ['Produce', 'Meat & fish', 'Dairy & eggs', 'Bakery', 'Pantry & dry goods', 'Canned & jars', 'Frozen', 'Snacks', 'Drinks', 'Household', 'Personal care', 'Other']
STORES = ['Store A', 'Store B', 'Store C', 'Online', 'Market']


def save_chart():
    cols = ''.join('<div class="sv-col"><div class="sv-cells">' + '<div class="sv-c"></div>' * 20 + f'</div><div class="sv-m">M{m}</div></div>' for m in range(1, 13))
    axis = '<div class="sv-ax">' + ''.join('<div data-field="text"></div>' for _ in range(5)) + '</div>'
    return f'<div class="sv">{axis}<div class="sv-cols">{cols}</div></div>'


SAVE_CSS = '''.raw:has(.sv){display:flex;flex-direction:column;min-height:0}.sv{flex:1;display:flex;gap:8px;min-height:0}.sv-ax{width:0.55in;display:flex;flex-direction:column;justify-content:space-between;padding-bottom:22px}.sv-ax div{border-bottom:1px solid var(--line);height:18px}
.sv-cols{flex:1;display:grid;grid-template-columns:repeat(12,1fr);gap:5px}.sv-col{display:flex;flex-direction:column}.sv-cells{flex:1;display:grid;grid-template-rows:repeat(20,1fr);gap:2px}
.sv-c{border:1px solid #CFDCD2;border-radius:3px;background:#FAFCFA}.sv-col .sv-c:nth-child(5n+1){border-top:2px solid #9DB8A4}.sv-m{text-align:center;font-size:7.5pt;font-weight:700;color:var(--accent);padding-top:4px;height:18px}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.kpi-b{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--soft)}.kpi-l{font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--accent)}.kpi-v{height:0.42in;border-bottom:1px solid var(--line)}'''


def kit():
    d = Doc(P.info, 'Grocery Budget Printable Kit', Theme(**{**T.__dict__, 'extra_css': SAVE_CSS}), short='Smart Grocery Budget Toolkit')
    d.cover('Smart *Grocery Budget* Toolkit', 'Budget planners, price book, unit-price and bulk-buy calculators, receipt records, monthly summaries and a savings progress chart.',
            photo='shop2', style='split', kicker='Grocery Spending Planner', badge='Print + spreadsheet', note='Plan · Compare · Record · Review')
    d.page('How to use this toolkit', [
        Lead('Grocery spending is easier to control when you plan before you shop, compare prices by unit, and record what you actually spend. This kit takes about 10 minutes a week.'),
        Steps([('Set your monthly budget', 'Use the monthly planner to split your grocery budget into categories.'), ('Shop from the pantry first', 'Check what you already have before writing the list.'),
               ('Plan each trip', 'Write the list by store section and estimate the cost on the weekly worksheet.'), ('Compare prices', 'Keep a price book and compare unit prices — the price per 100 g, per litre or per item.'),
               ('Record receipts', 'Note each shop by category, then compare planned versus actual spending.'), ('Review monthly', 'Fill in the monthly summary and colour in your savings progress chart.')]),
        Callout('This toolkit helps you plan and track spending. How much you save depends on your prices, household and choices — there are no promised results.', 'Good to know'),
    ], kicker='Start here')
    d.toc()
    d.divider('Plan', 'Budgets, preferences and the pantry-first checklist.', photo='groc2')
    d.page('Monthly grocery budget planner', [
        Fields(['Month', 'Total grocery budget', 'Number of shops planned', 'People in household'], cols=4),
        Table([('Category', 1.6), ('Budget', 0.7), ('Week 1', 0.6), ('Week 2', 0.6), ('Week 3', 0.6), ('Week 4', 0.6), ('Week 5', 0.6), ('Spent', 0.7), ('Left', 0.7)], rows=0, rowh='0.34in', first_col_bold=True,
              data=[[c] + [''] * 8 for c in CATS] + [['', '', '', '', '', '', '', '', '']] * 2 + [['TOTAL', '', '', '', '', '', '', '', '']]),
        Lines(2, 'Notes for this month', fill=True),
    ])
    for i in range(2):
        d.page(f'Weekly shopping budget worksheet ({i + 1}/2)', [
            Fields(['Week of', 'Weekly budget', 'Store(s)'], cols=3),
            Table([('Item', 1.8), ('Section', 0.9), ('Qty', 0.4), ('Est. price', 0.7), ('Est. total', 0.7), ('Actual', 0.7), ('✓', 0.3)], rows=20, fill=True, check_cols={6}),
            Table([('', 2.2), ('Estimated', 1.0), ('Actual', 1.0)], rows=0, first_col_bold=True, rowh='0.3in', data=[['Total', '', ''], ['Weekly budget', '', ''], ['Left over / (over budget)', '', '']]),
        ])
    d.page('Household grocery preference sheet', [
        Prose('Record what each person likes, dislikes and needs so the list is right first time. Note allergies and dietary requirements as advised by your own healthcare provider.'),
        Table([('Name', 1.0), ('Favourite foods & snacks', 1.6), ('Will not eat', 1.2), ('Preferred brands', 1.2), ('Allergies / dietary needs', 1.3)], rows=8, rowh='0.62in'),
        Cols([Box('Household staples we always buy', [Lines(5)])], [Box('Treats & occasional items', [Lines(5)])]),
    ])
    d.page('Pantry-first shopping checklist', [
        Lead('Before you write the list, shop your own kitchen first.'),
        Cols([Checklist(['Check the fridge — what needs using in the next 3 days?', 'Check the freezer for meals and ingredients', 'Check the pantry for staples and open packets', 'Plan meals around what you already have',
                         'Cross off list items you already have', 'Check for duplicates in other cupboards', 'Check toiletries and cleaning supplies', 'Note anything close to its date'], title='Before the list')],
             [Checklist(['Set the budget for this shop', 'Group the list by store section', 'Estimate the cost of each item', 'Check offers you would actually use', 'Bring bags and your list', 'Eat before you go', 'Stick to the list (allow a small "extras" amount)', 'Record the receipt afterwards'], title='Before you go')]),
        Box('Use-it-up list (items to use before shopping again)', [Table([('Item', 2), ('Where', 1), ('Use in', 2)], rows=8)], fill=True),
    ])
    d.divider('Shop', 'Trip planner, shopping list and price comparisons.', photo='shop4')
    d.page('Shopping trip planner', [
        Fields(['Date', 'Day / time', 'Budget for this trip', 'Transport'], cols=4),
        Table([('Stop', 0.4), ('Store', 1.4), ('What to buy here', 2.6), ('Est. spend', 0.8), ('Actual', 0.8)], rows=0, rowh='0.48in', data=[[str(n), '', '', '', ''] for n in range(1, 6)]),
        Cols([Box('Bring with me', [Checklist(['Shopping list', 'Reusable bags', 'Cool bag for chilled items', 'Loyalty cards / app', 'Coupons I will use', 'Price book'], compact=True)])],
             [Box('Trip notes', [Lines(6)])]),
        Lines(3, 'Afterwards: what went well / what to change', fill=True),
    ])
    d.page('Shopping list by store section', [
        Fields(['Shop date', 'Store', 'Budget'], cols=3),
        Cols(*[[Table([(s, 2.2), ('Est.', 0.6), ('✓', 0.3)], rows=0, data=[['', '', ''] for _ in range(4)], check_cols={2}, rowh='0.25in') for s in g] for g in [SECTIONS[:6], SECTIONS[6:]]]),
    ])
    d.page('Grocery price comparison sheet', [
        Prose('Compare the same item across stores. Write the price and size, then circle the best value.'),
        Table([('Item', 1.4), ('Size', 0.6), ('Store A', 0.75), ('Store B', 0.75), ('Store C', 0.75), ('Store D', 0.75), ('Best value', 0.8)], rows=0, rowh='0.34in',
              data=[['Store name →', '', '', '', '', '', '']] + [[''] * 7 for _ in range(20)]),
    ])
    for i in range(2):
        d.page(f'Store price book ({i + 1}/2)', [
            Prose('Record the usual price of the items you buy most. Over time you will know a genuinely good offer when you see one.') if i == 0 else Prose('Continue your price book. Update prices when they change.'),
            Table([('Item', 1.4), ('Brand', 0.8), ('Store', 0.8), ('Size', 0.6), ('Usual price', 0.7), ('Unit price', 0.7), ('Lowest seen', 0.7), ('Date', 0.6)], rows=22, fill=True),
        ])
    d.page('Unit price comparison calculator', [
        Callout('Unit price = price ÷ size. Use the same unit for every option (per 100 g, per kg, per litre, per item). The lowest unit price is the better value — if you will use it all.', 'How it works', kind='example'),
        Table([('Item', 1.3), ('Option', 0.5), ('Price', 0.6), ('Size', 0.6), ('Unit', 0.5), ('Price ÷ size', 0.8), ('= unit price', 0.8), ('Best', 0.4)], rows=0, rowh='0.33in', check_cols={7},
              data=[['', 'A' if k % 3 == 0 else 'B' if k % 3 == 1 else 'C', '', '', '', '', '', ''] for k in range(18)]),
        Callout('Example: cereal 500 g for 2.40 → 2.40 ÷ 5 = 0.48 per 100 g. 750 g for 3.30 → 3.30 ÷ 7.5 = 0.44 per 100 g. The 750 g box is better value per unit.', 'Example', kind='example'),
    ])
    d.page('Bulk buying comparison worksheet', [
        Prose('A bigger pack is only a better deal if the unit price is lower AND you can store and use it before it expires.'),
        Table([('Item', 1.2), ('Regular: price / size', 1.0), ('Regular unit price', 0.8), ('Bulk: price / size', 1.0), ('Bulk unit price', 0.8), ('Space?', 0.5), ('Use in time?', 0.6), ('Buy bulk?', 0.6)], rows=12, rowh='0.42in', check_cols={5, 6, 7}),
        Cols([Box('Good bulk candidates', [Prose('Long-life items you use often: rice, pasta, tins, toilet paper, cleaning supplies, frozen vegetables.')])],
             [Box('Think twice', [Prose('Fresh food, items with short dates, things you have not tried before, and anything you do not have room for.')])]),
    ])
    d.divider('Track & Review', 'Receipts, summaries and your savings progress.', photo='shop5')
    for i in range(2):
        d.page(f'Grocery receipt recording sheet ({i + 1}/2)', [
            Table([('Date', 0.6), ('Store', 1.0), ('Total', 0.6), ('Fruit & veg', 0.55), ('Meat & fish', 0.55), ('Dairy', 0.5), ('Pantry', 0.5), ('Frozen', 0.5), ('Snacks / drinks', 0.6), ('Household', 0.6), ('Other', 0.5), ('Planned?', 0.5)], rows=20, fill=True, check_cols={11}),
            Prose('Tip: tick "Planned?" if the shop was on your weekly worksheet. Unplanned top-up shops are often where budgets slip.'),
        ])
    d.page('Planned versus actual spending tracker', [
        Table([('Week', 0.5), ('Dates', 1.0), ('Planned', 0.8), ('Actual', 0.8), ('Difference', 0.8), ('Unplanned extras', 1.0), ('Why?', 1.8)], rows=0, rowh='0.5in', first_col_bold=True,
              data=[[str(w), '', '', '', '', '', ''] for w in range(1, 6)] + [['Total', '', '', '', '', '', '']]),
        Cols([Box('Biggest difference this month', [Lines(3)])], [Box('One change for next month', [Lines(3)])]),
        Lines(3, 'Notes', fill=True),
    ])
    d.page('Grocery category breakdown', [
        Fields(['Month', 'Total spent'], cols=2),
        Table([('Category', 1.5), ('Spent', 0.7), ('% of total', 0.6), ('Share (shade one box per 10%)', 2.6), ('Budget', 0.7)], rows=0, rowh='0.36in', first_col_bold=True,
              data=[[c, '', '', '☐ ☐ ☐ ☐ ☐ ☐ ☐ ☐ ☐ ☐', ''] for c in CATS]),
        Callout('% of total = category spent ÷ total spent × 100. Shade one box for every 10%.', 'How to calculate'),
    ])
    d.page('Monthly spending summary (12 months)', [
        Fields(['Year starting', 'Monthly budget'], cols=2),
        Table([('Month', 0.9), ('Budget', 0.8), ('Spent', 0.8), ('Difference', 0.8), ('Running total saved / (over)', 1.3), ('No. of shops', 0.7), ('Notes', 1.4)], rows=0, rowh='0.37in', first_col_bold=True,
              data=[[f'Month {m}', '', '', '', '', '', ''] for m in range(1, 13)] + [['Total', '', '', '', '', '', '']]),
    ])
    d.page('Grocery savings progress chart', [
        Fields(['Savings goal', 'Each box is worth', 'Start month'], cols=3),
        Raw(save_chart(), fill=True, docx_text=lambda w: (w.para('Colour in one box for each amount you finish under budget. Use the PDF version of this page for the chart.'),
                                                            w.table(['Month', 'Under budget', 'Running total'], [[f'Month {m}', '', ''] for m in range(1, 13)]))),
        Prose('Write the amount each box represents (for example 5 or 10) and the scale on the left. Each month, colour in boxes for the amount you came in under budget.'),
    ])
    d.page('Monthly snapshot', [
        Raw('<div class="kpis">' + ''.join(f'<div class="kpi-b"><div class="kpi-l">{esc(k)}</div><div class="kpi-v" data-field="text"></div></div>' for k in ['Budget', 'Spent', 'Left / over', 'Number of shops', 'Unplanned spend', 'Top category']) + '</div>'),
        Cols([Box('What worked', [Lines(5)])], [Box('What to change', [Lines(5)])]),
        Box('Price wins this month (good prices found)', [Table([('Item', 2), ('Store', 1.2), ('Price / unit price', 1.4)], rows=6)]),
        Lines(3, 'Goal for next month', fill=True),
    ])
    d.page('Completed example — weekly worksheet', [
        Callout('An illustrative example. Prices are made up — use your own.', 'Example', kind='example'),
        Fields(['Week of', 'Weekly budget', 'Store(s)'], cols=3, example=True),
        Table([('Item', 1.8), ('Section', 0.9), ('Qty', 0.4), ('Est. price', 0.7), ('Est. total', 0.7), ('Actual', 0.7), ('✓', 0.3)], rows=0, example=True, rowh='0.32in',
              data=[['Bananas', 'Produce', '1', '1.20', '1.20', '1.15', '✓'], ['Chicken thighs', 'Meat', '1', '5.50', '5.50', '5.50', '✓'], ['Milk 2 L', 'Dairy', '2', '1.40', '2.80', '2.80', '✓'], ['Bread', 'Bakery', '1', '1.30', '1.30', '1.30', '✓'],
                    ['Rice 1 kg', 'Pantry', '1', '1.80', '1.80', '1.60', '✓'], ['Frozen peas', 'Frozen', '1', '1.50', '1.50', '1.50', '✓'], ['Washing-up liquid', 'Household', '1', '1.20', '1.20', '0.95', '✓'], ['Biscuits (extra)', 'Snacks', '1', '—', '—', '1.60', '']]),
        Table([('', 2.2), ('Estimated', 1.0), ('Actual', 1.0)], rows=0, first_col_bold=True, rowh='0.3in', example=True, data=[['Total', '15.30', '16.40'], ['Weekly budget', '20.00', '20.00'], ['Left over / (over budget)', '4.70', '3.60']]),
        Callout('The unplanned biscuits (1.60) were the only extra — still 3.60 under budget for the week.', 'Reading the example', kind='example'),
    ], kicker='Example')
    return d


def sample_receipts(today):
    m0 = dt.date(today.year, today.month, 1)
    starts = []
    for k in range(5, -1, -1):
        y, m = m0.year, m0.month - k
        while m <= 0:
            m += 12; y -= 1
        starts.append(dt.date(y, m, 1))
    pattern = [(2, 'Store A', 'Fruit & vegetables', 24.60, 'Planned'), (2, 'Store A', 'Meat & fish', 31.20, 'Planned'), (2, 'Store A', 'Pantry staples', 18.40, 'Planned'), (5, 'Market', 'Fruit & vegetables', 9.80, 'Unplanned'),
               (9, 'Store B', 'Dairy & eggs', 14.30, 'Planned'), (9, 'Store B', 'Household & cleaning', 11.90, 'Planned'), (12, 'Store B', 'Snacks & treats', 7.40, 'Unplanned'), (16, 'Store A', 'Meat & fish', 27.80, 'Planned'),
               (16, 'Store A', 'Frozen', 12.60, 'Planned'), (16, 'Store A', 'Bakery', 6.20, 'Planned'), (19, 'Online', 'Drinks', 13.50, 'Planned'), (23, 'Store C', 'Fruit & vegetables', 21.10, 'Planned'), (23, 'Store C', 'Dairy & eggs', 12.70, 'Planned'),
               (23, 'Store C', 'Personal care', 9.90, 'Planned'), (26, 'Store B', 'Snacks & treats', 5.60, 'Unplanned')]
    out = []
    for mi, s in enumerate(starts):
        f = 1 + (mi % 3 - 1) * 0.06
        for day, store, cat, amt, pl in pattern:
            d = s + dt.timedelta(days=day - 1)
            if d > today:
                continue
            out.append((d, store, cat, round(amt * f, 2), pl))
    return starts, out


BUD = {'Fruit & vegetables': 60, 'Meat & fish': 65, 'Dairy & eggs': 30, 'Bakery': 12, 'Pantry staples': 25, 'Frozen': 15, 'Snacks & treats': 12, 'Drinks': 15, 'Household & cleaning': 15, 'Personal care': 12, 'Baby & pet': 0, 'Other': 9}


def spreadsheet(sample, path):
    today = dt.date.today()
    x = XL(accent='#3C7A4E', soft='#EDF5EE', ink='#1E2B33', accent2='#E0A030')
    x.instructions('Smart Grocery Budget', 'Set a budget, record receipts and see where the money goes — with automatic totals, budget remaining, unit-price comparisons and monthly charts.', [
        ('Start here', ['1. Settings: choose your currency symbol, monthly grocery budget, the first month of your tracking year, and edit the category and store lists.',
                        '2. Budget: split the monthly budget across categories. Spent-this-month and remaining calculate automatically.',
                        '3. Receipts: record each shop — date, store, category, amount and whether it was planned. Split one receipt across several rows if you want category detail.',
                        '4. Weekly List: plan a shop with estimated prices; actual totals and the weekly budget remaining calculate.',
                        '5. Price Book & Unit Price: compare stores and pack sizes by price per unit.', '6. Monthly Summary & Dashboard: totals, budget remaining, planned vs actual, category spending and charts update automatically.']),
        ('Currency', ['Type any symbol in Settings (for example $, £, €, A$, C$). Amount columns show the symbol in their headers; values are plain numbers so the maths always works.']),
        ('Compatibility', ['Built for Microsoft Excel 2016+ / Microsoft 365 and tested in LibreOffice Calc. Uses standard functions (SUM, SUMIFS, COUNTIFS, INDEX, MATCH, MIN, EDATE, DATE, TODAY, IFERROR). Google Sheets: see the import notes in the user guide.'])])
    S = x.sheet('Settings', 'Settings', widths=[34, 18, 4, 28, 4, 22])
    S['A5'] = 'Currency symbol'; S['B5'] = '$'
    S['A6'] = 'Monthly grocery budget'; S['B6'] = 270 if sample else 0
    S['A7'] = 'Weekly budget (calculated)'; S['B7'] = '=B6*12/52'
    S['A8'] = 'First month of tracking year'
    starts, recs = sample_receipts(today)
    S['B8'] = starts[0] if sample else dt.date(today.year, 1, 1)
    S['A9'] = 'Current month (calculated)'; S['B9'] = '=DATE(YEAR(TODAY()),MONTH(TODAY()),1)'
    x.grid(S, 5, 9, 1, 2, inputs={2})
    for c in ('B6', 'B7'):
        S[c].number_format = '#,##0.00'
    for c in ('B8', 'B9'):
        S[c].number_format = 'mmm yyyy'
    from copy import copy as _cp
    for c in ('B7', 'B9'):
        S[c].fill = _cp(S['A7'].fill)
    x.headers(S, 11, ['Categories'], col=4); x.headers(S, 11, ['Stores'], col=6)
    for i, c in enumerate(CATS):
        S.cell(row=12 + i, column=4, value=c)
    for i, s in enumerate(STORES):
        S.cell(row=12 + i, column=6, value=s)
    x.grid(S, 12, 27, 4, 4, inputs={4}); x.grid(S, 12, 23, 6, 6, inputs={6})
    cur = 'Settings!$B$5'
    # Receipts
    N = 600
    R = x.sheet('Receipts', 'Receipt Records', 'One row per receipt (or per category on a receipt). Yellow cells are yours.', widths=[13, 18, 22, 12, 12, 28, 11])
    x.headers(R, 4, ['Date', 'Store', 'Category', 'Amount', 'Planned?', 'Notes', 'Month'])
    R['D4'] = f'="Amount ("&{cur}&")"'
    if sample:
        for i, (d_, st, ct, a, pl) in enumerate(recs):
            x.put(R, 5 + i, 1, [[d_, st, ct, a, pl]])
    for r in range(5, 5 + N):
        R.cell(row=r, column=7, value=f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))')
    x.grid(R, 5, 4 + N, 1, 7, inputs={1, 2, 3, 4, 5, 6}, fmt={1: 'dd mmm yyyy', 4: '#,##0.00', 7: 'mmm yyyy'})
    x.dv_date(R, f'A5:A{4+N}'); x.dv_list(R, f'B5:B{4+N}', formula='Settings!$F$12:$F$23'); x.dv_list(R, f'C5:C{4+N}', formula='Settings!$D$12:$D$27')
    x.dv_list(R, f'E5:E{4+N}', ['Planned', 'Unplanned']); x.dv_num(R, f'D5:D{4+N}', 0)
    x.cf(R, f'E5:E{4+N}', 'E5="Unplanned"', 'FFF1D6', '9A6A10', bold=True)
    R.auto_filter.ref = f'A4:G{4+N}'; R.freeze_panes = 'A5'
    rng = lambda col: f'Receipts!${col}$5:${col}${4+N}'
    # Budget
    B = x.sheet('Budget', 'Monthly Category Budget', 'Budget per category for a typical month. Spent and remaining are for the current month.', widths=[28, 14, 14, 14, 12, 4, 30])
    x.headers(B, 4, ['Category', 'Monthly budget', 'Spent this month', 'Remaining', '% used'])
    B['B4'] = f'="Monthly budget ("&{cur}&")"'
    for i, c in enumerate(CATS):
        r = 5 + i
        B.cell(row=r, column=1, value=f'=IF(Settings!D{12 + i}="","",Settings!D{12 + i})')
        if sample:
            B.cell(row=r, column=2, value=BUD[c])
        B.cell(row=r, column=3, value=f'=IF(A{r}="","",SUMIFS({rng("D")},{rng("C")},A{r},{rng("G")},Settings!$B$9))')
        B.cell(row=r, column=4, value=f'=IF(A{r}="","",N(B{r})-C{r})')
        B.cell(row=r, column=5, value=f'=IF(OR(A{r}="",N(B{r})=0),"",C{r}/B{r})')
    r = 5 + len(CATS) + 4
    for k in range(len(CATS), len(CATS) + 4):
        rr = 5 + k
        B.cell(row=rr, column=1, value=f'=IF(Settings!D{12 + k}="","",Settings!D{12 + k})')
        B.cell(row=rr, column=3, value=f'=IF(A{rr}="","",SUMIFS({rng("D")},{rng("C")},A{rr},{rng("G")},Settings!$B$9))')
        B.cell(row=rr, column=4, value=f'=IF(A{rr}="","",N(B{rr})-C{rr})')
        B.cell(row=rr, column=5, value=f'=IF(OR(A{rr}="",N(B{rr})=0),"",C{rr}/B{rr})')
    B.cell(row=r, column=1, value='TOTAL'); B.cell(row=r, column=2, value=f'=SUM(B5:B{r-1})'); B.cell(row=r, column=3, value=f'=SUM(C5:C{r-1})'); B.cell(row=r, column=4, value=f'=B{r}-C{r}')
    B.cell(row=r, column=5, value=f'=IF(B{r}=0,"",C{r}/B{r})')
    x.grid(B, 5, r, 1, 5, inputs={2}, fmt={2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '0%'})
    for c in range(1, 6):
        B.cell(row=r, column=c).font = B.cell(row=r, column=c).font.copy(bold=True)
    x.bar(B, f'E5:E{r-1}', '3C7A4E')
    x.cf(B, f'D5:D{r}', f'AND(ISNUMBER(D5),D5<0)', 'FDE2DC', 'B5422B', bold=True)
    B['G4'] = 'Check'; B['G5'] = f'=IF(B{r}=Settings!B6,"Category budgets match the monthly budget ✓","Category total differs from monthly budget by "&TEXT(B{r}-Settings!B6,"0.00"))'
    BT = r
    # Weekly list
    W = x.sheet('Weekly List', 'Weekly Shopping Budget', 'Plan a shop: estimated cost vs actual. Clear the yellow cells each week.', widths=[28, 18, 7, 12, 12, 12, 12, 8])
    W['A4'] = 'Week of'; W['B4'] = today - dt.timedelta(days=today.weekday()) if sample else None
    x.grid(W, 4, 4, 2, 2, inputs={2}, fmt={2: 'dd mmm yyyy'})
    x.headers(W, 6, ['Item', 'Section', 'Qty', 'Est. price', 'Est. total', 'Actual price', 'Actual total', 'Got it'])
    items = [('Bananas', 'Produce', 1, 1.2, 1.15), ('Chicken thighs', 'Meat & fish', 1, 5.5, 5.5), ('Milk 2 L', 'Dairy & eggs', 2, 1.4, 1.4), ('Bread', 'Bakery', 1, 1.3, 1.3), ('Rice 1 kg', 'Pantry & dry goods', 1, 1.8, 1.6),
             ('Frozen peas', 'Frozen', 1, 1.5, 1.5), ('Tomatoes (tin)', 'Canned & jars', 4, 0.7, 0.65), ('Washing-up liquid', 'Household', 1, 1.2, 0.95)]
    if sample:
        for i, (it, sc, q, ep, ap) in enumerate(items):
            x.put(W, 7 + i, 1, [[it, sc, q, ep]]); W.cell(row=7 + i, column=6, value=ap); W.cell(row=7 + i, column=8, value='✓')
    for r in range(7, 47):
        W.cell(row=r, column=5, value=f'=IF(OR(C{r}="",D{r}=""),"",C{r}*D{r})')
        W.cell(row=r, column=7, value=f'=IF(OR(C{r}="",F{r}=""),"",C{r}*F{r})')
    x.grid(W, 7, 46, 1, 8, inputs={1, 2, 3, 4, 6, 8}, fmt={4: '#,##0.00', 5: '#,##0.00', 6: '#,##0.00', 7: '#,##0.00'})
    x.dv_list(W, 'B7:B46', SECTIONS); x.dv_list(W, 'H7:H46', ['✓'])
    for r_, (lab, f) in enumerate([('Estimated total', '=SUM(E7:E46)'), ('Actual total', '=SUM(G7:G46)'), ('Weekly budget', '=Settings!B7'), ('Remaining (budget − actual)', '=D50-D49')]):
        W.cell(row=48 + r_, column=1, value=lab); W.cell(row=48 + r_, column=4, value=f)
    x.grid(W, 48, 51, 1, 4, fmt={4: '#,##0.00'})
    x.cf(W, 'D51', 'D51<0', 'FDE2DC', 'B5422B', bold=True)
    # Price book
    PB = x.sheet('Price Book', 'Store Price Book', 'Enter price and size at up to three stores. Unit prices and the best store calculate.', widths=[24, 8, 12, 10, 12, 10, 12, 10, 12, 12, 14, 12])
    x.headers(PB, 4, ['Item', 'Unit', 'Store 1', 'Price', 'Size', 'Store 2', 'Price', 'Size', 'Store 3', 'Price', 'Size'])
    x.headers(PB, 4, ['Unit price 1', 'Unit price 2', 'Unit price 3', 'Best store', 'Best unit price'], col=12)
    pbs = [('Rice', 'kg', 'Store A', 1.80, 1, 'Store B', 8.50, 5, 'Store C', 2.10, 1), ('Oats', 'kg', 'Store A', 1.20, 0.5, 'Store B', 3.10, 1.5, 'Store C', 1.15, 0.5), ('Olive oil', 'L', 'Store A', 5.50, 0.75, 'Store B', 9.00, 1, 'Store C', 5.20, 0.75),
           ('Coffee', 'kg', 'Store A', 4.80, 0.2, 'Store B', 4.50, 0.2, 'Store C', 11.50, 0.5), ('Milk', 'L', 'Store A', 1.40, 2, 'Store B', 1.50, 2, 'Store C', 0.65, 1)]
    if sample:
        for i, row in enumerate(pbs):
            x.put(PB, 5 + i, 1, [list(row)])
    for r in range(5, 105):
        for k, (pc, sc) in enumerate([('D', 'E'), ('G', 'H'), ('J', 'K')]):
            PB.cell(row=r, column=12 + k, value=f'=IF(OR({pc}{r}="",{sc}{r}="",N({sc}{r})=0),"",{pc}{r}/{sc}{r})')
        PB.cell(row=r, column=16, value=f'=IF(COUNT(L{r}:N{r})=0,"",IF(L{r}=MIN(L{r}:N{r}),C{r},IF(M{r}=MIN(L{r}:N{r}),F{r},I{r})))')
        PB.cell(row=r, column=17, value=f'=IF(COUNT(L{r}:N{r})=0,"",MIN(L{r}:N{r}))')
    x.grid(PB, 5, 104, 1, 16, inputs=set(range(1, 12)), fmt={4: '#,##0.00', 7: '#,##0.00', 10: '#,##0.00', 12: '0.000', 13: '0.000', 14: '0.000', 17: '0.000'})
    x.grid(PB, 5, 104, 17, 17, fmt={17: '0.000'})
    PB.column_dimensions['P'].width = 14; PB.column_dimensions['Q'].width = 14
    x.dv_list(PB, 'C5:C104', formula='Settings!$F$12:$F$23'); x.dv_list(PB, 'F5:F104', formula='Settings!$F$12:$F$23'); x.dv_list(PB, 'I5:I104', formula='Settings!$F$12:$F$23')
    # Unit price
    U = x.sheet('Unit Price', 'Unit Price Calculator', 'Compare pack sizes of the same item. Use the same unit for every option.', widths=[24, 10, 12, 10, 10, 14, 10, 14])
    x.headers(U, 4, ['Item', 'Option', 'Price', 'Size', 'Unit', 'Unit price', 'Rank', 'Best value?'])
    ups = [('Cereal', 'A', 2.40, 500, 'g'), ('Cereal', 'B', 3.30, 750, 'g'), ('Cereal', 'C', 5.00, 1000, 'g'), ('Toilet roll', 'A', 3.50, 9, 'roll'), ('Toilet roll', 'B', 6.00, 18, 'roll')]
    if sample:
        for i, row in enumerate(ups):
            x.put(U, 5 + i, 1, [list(row)])
    for r in range(5, 65):
        U.cell(row=r, column=6, value=f'=IF(OR(C{r}="",D{r}="",N(D{r})=0),"",C{r}/D{r})')
        U.cell(row=r, column=7, value=f'=IF(F{r}="","",COUNTIFS($A$5:$A$64,A{r},$F$5:$F$64,"<"&F{r})+1)')
        U.cell(row=r, column=8, value=f'=IF(G{r}=1,"BEST VALUE","")')
    x.grid(U, 5, 64, 1, 8, inputs={1, 2, 3, 4, 5}, fmt={3: '#,##0.00', 6: '0.0000'})
    x.cf(U, 'H5:H64', 'H5="BEST VALUE"', 'E5F2E8', '3C7A4E', bold=True)
    # Bulk
    BK = x.sheet('Bulk Compare', 'Bulk Buying Comparison', 'Bulk is only better value if you have space and will use it in time.', widths=[22, 12, 10, 12, 12, 10, 12, 14, 12, 12, 16])
    x.headers(BK, 4, ['Item', 'Regular price', 'Regular size', 'Regular unit price', 'Bulk price', 'Bulk size', 'Bulk unit price', 'Saving per unit', 'Space? (Y/N)', 'Use in time? (Y/N)', 'Verdict'])
    if sample:
        for i, row in enumerate([('Rice (kg)', 1.80, 1, 8.50, 5, 'Y', 'Y'), ('Olive oil (L)', 5.50, 0.75, 9.00, 1, 'Y', 'Y'), ('Yoghurt (kg)', 1.90, 0.5, 3.40, 1, 'Y', 'N')]):
            x.put(BK, 5 + i, 1, [[row[0], row[1], row[2]]]); BK.cell(row=5 + i, column=5, value=row[3]); BK.cell(row=5 + i, column=6, value=row[4]); BK.cell(row=5 + i, column=9, value=row[5]); BK.cell(row=5 + i, column=10, value=row[6])
    for r in range(5, 45):
        BK.cell(row=r, column=4, value=f'=IF(OR(B{r}="",N(C{r})=0),"",B{r}/C{r})')
        BK.cell(row=r, column=7, value=f'=IF(OR(E{r}="",N(F{r})=0),"",E{r}/F{r})')
        BK.cell(row=r, column=8, value=f'=IF(OR(D{r}="",G{r}=""),"",D{r}-G{r})')
        BK.cell(row=r, column=11, value=f'=IF(H{r}="","",IF(H{r}<=0,"Regular is cheaper",IF(AND(I{r}="Y",J{r}="Y"),"Buy bulk","Cheaper, but check space/use")))')
    x.grid(BK, 5, 44, 1, 11, inputs={1, 2, 3, 5, 6, 9, 10}, fmt={2: '#,##0.00', 4: '0.000', 5: '#,##0.00', 7: '0.000', 8: '0.000'})
    x.dv_list(BK, 'I5:J44', ['Y', 'N'])
    x.cf(BK, 'K5:K44', 'K5="Buy bulk"', 'E5F2E8', '3C7A4E', bold=True)
    # Monthly summary
    M = x.sheet('Monthly Summary', 'Monthly Spending Summary', 'Budget defaults to Settings; type over a month to change it.', widths=[14, 13, 13, 13, 16, 13, 13, 10])
    x.headers(M, 4, ['Month', 'Budget', 'Spent', 'Difference', 'Running total saved', 'Planned', 'Unplanned', 'Shops'])
    for i in range(12):
        r = 5 + i
        M.cell(row=r, column=1, value=f'=EDATE(Settings!$B$8,{i})')
        M.cell(row=r, column=2, value='=Settings!$B$6')
        M.cell(row=r, column=3, value=f'=SUMIFS({rng("D")},{rng("G")},A{r})')
        M.cell(row=r, column=4, value=f'=IF(C{r}=0,"",B{r}-C{r})')
        M.cell(row=r, column=5, value=f'=IF(D{r}="","",SUM($D$5:D{r}))')
        M.cell(row=r, column=6, value=f'=SUMIFS({rng("D")},{rng("G")},A{r},{rng("E")},"Planned")')
        M.cell(row=r, column=7, value=f'=SUMIFS({rng("D")},{rng("G")},A{r},{rng("E")},"Unplanned")')
        M.cell(row=r, column=8, value=f'=SUMPRODUCT(({rng("G")}=A{r})/COUNTIFS({rng("A")},{rng("A")}&"",{rng("B")},{rng("B")}&"",{rng("G")},{rng("G")}&""))')
    M.cell(row=17, column=1, value='TOTAL')
    for c, L in [(2, 'B'), (3, 'C'), (6, 'F'), (7, 'G')]:
        M.cell(row=17, column=c, value=f'=SUM({L}5:{L}16)')
    M.cell(row=17, column=4, value='=SUM(D5:D16)')
    x.grid(M, 5, 17, 1, 8, inputs={2}, fmt={1: 'mmm yyyy', 2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00', 6: '#,##0.00', 7: '#,##0.00', 8: '0'})
    x.cf(M, 'D5:D16', 'AND(ISNUMBER(D5),D5<0)', 'FDE2DC', 'B5422B', bold=True); x.cf(M, 'D5:D16', 'AND(ISNUMBER(D5),D5>=0)', 'E5F2E8', '3C7A4E', bold=True)
    x.chart(M, 'col', 'J4', Reference(M, min_col=2, max_col=3, min_row=4, max_row=16), Reference(M, min_col=1, min_row=5, max_row=16), 'Budget vs spent by month', w=17, hgt=8)
    x.chart(M, 'line', 'J21', Reference(M, min_col=5, min_row=4, max_row=16), Reference(M, min_col=1, min_row=5, max_row=16), 'Running total saved (under budget)', w=17, hgt=7)
    # Dashboard
    D = x.sheet('Dashboard', 'Grocery Budget Dashboard', widths=[28, 14, 4, 28, 14, 4, 28, 14])
    D['A3'] = '=IF(Settings!B6=0,"Set your monthly budget in Settings to get started.","Current month: "&TEXT(Settings!B9,"mmmm yyyy")&"   ·   Currency: "&Settings!B5)'
    tm = f'{rng("G")},Settings!$B$9'
    x.kpi(D, 5, 1, 'BUDGET THIS MONTH', f'=Budget!B{BT}', '#,##0.00')
    x.kpi(D, 5, 4, 'SPENT THIS MONTH', f'=SUMIFS({rng("D")},{tm})', '#,##0.00')
    x.kpi(D, 5, 7, 'BUDGET REMAINING', '=A6-D6', '#,##0.00')
    x.kpi(D, 8, 1, 'UNPLANNED SPEND THIS MONTH', f'=SUMIFS({rng("D")},{tm},{rng("E")},"Unplanned")', '#,##0.00')
    x.kpi(D, 8, 4, 'RECEIPT LINES THIS MONTH', f'=COUNTIFS({tm})', '0')
    x.kpi(D, 8, 7, 'SAVED SO FAR THIS YEAR', '=SUM(\'Monthly Summary\'!D5:D16)', '#,##0.00')
    x.kpi(D, 11, 1, 'TOTAL SPENT THIS YEAR', "='Monthly Summary'!C17", '#,##0.00')
    x.kpi(D, 11, 4, 'AVERAGE PER MONTH (MONTHS WITH SPENDING)', "=IFERROR('Monthly Summary'!C17/COUNTIF('Monthly Summary'!C5:C16,\">0\"),0)", '#,##0.00')
    x.kpi(D, 11, 7, 'BIGGEST CATEGORY THIS MONTH', f'=IF(MAX(Budget!C5:C{BT-1})=0,"—",INDEX(Budget!A5:A{BT-1},MATCH(MAX(Budget!C5:C{BT-1}),Budget!C5:C{BT-1},0)))', '@')
    x.cf(D, 'G6', 'G6<0', 'FDE2DC', 'B5422B', bold=True)
    x.section(D, 'A15', 'Category spending — this month and this year')
    x.headers(D, 16, ['Category', 'This month', '', 'This year', 'Budget (month)'], fill='E0A030')
    for i in range(len(CATS)):
        r = 17 + i
        D.cell(row=r, column=1, value=f'=IF(Budget!A{5 + i}="","",Budget!A{5 + i})')
        D.cell(row=r, column=2, value=f'=Budget!C{5 + i}')
        D.cell(row=r, column=4, value=f"=IF(A{r}=\"\",\"\",SUMIFS({rng('D')},{rng('C')},A{r},{rng('G')},\">=\"&Settings!$B$8,{rng('G')},\"<\"&EDATE(Settings!$B$8,12)))")
        D.cell(row=r, column=5, value=f'=Budget!B{5 + i}')
    last = 16 + len(CATS)
    x.grid(D, 17, last, 1, 5, fmt={2: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00'})
    x.chart(D, 'pie', 'G15', Reference(D, min_col=4, min_row=16, max_row=last), Reference(D, min_col=1, min_row=17, max_row=last), 'Spending by category (this year)', w=13, hgt=9)
    x.chart(D, 'bar', 'G34', Reference(D, min_col=2, min_row=16, max_row=last), Reference(D, min_col=1, min_row=17, max_row=last), 'This month by category', w=13, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)
    return starts, recs


def compute_tests(today, starts, recs):
    m = dt.date(today.year, today.month, 1)
    this = [r for r in recs if r[0].replace(day=1) == m]
    spent = round(sum(r[3] for r in this), 2)
    unpl = round(sum(r[3] for r in this if r[4] == 'Unplanned'), 2)
    budget = sum(BUD.values())
    months = {}
    for r in recs:
        months.setdefault(r[0].replace(day=1), []).append(r)
    diff = round(sum(budget - sum(x[3] for x in v) for v in months.values()), 2)
    first = round(sum(r[3] for r in months[starts[0]]), 2)
    shops0 = len({(r[0], r[1]) for r in months[starts[0]]})
    fv = round(sum(r[3] for r in this if r[2] == 'Fruit & vegetables'), 2)
    return dict(spent=spent, unpl=unpl, budget=budget, diff=diff, first=first, shops0=shops0, lines=len(this), fv=fv, total=round(sum(r[3] for r in recs), 2))


SALES = dict(
    name='The Smart Grocery Budget Toolkit', price='$10', tagline='Plan your grocery spending, compare prices by unit and see exactly where the food money goes.',
    cover_text='SMART GROCERY BUDGET TOOLKIT — Budget planners · Price book · Unit-price calculator · Receipt tracker · Spreadsheet with charts',
    description="""Grocery bills add up quietly — a top-up shop here, a "bargain" there. **The Smart Grocery Budget Toolkit** helps you plan before you shop, compare prices by unit and see where your food money goes each month.

The **printable kit** includes:
- A **monthly grocery budget planner** and **weekly shopping budget worksheets**
- A **shopping list by store section** and a **shopping trip planner**
- A **pantry-first shopping checklist** and a **household grocery preference sheet**
- A **grocery price comparison sheet**, a **store price book**, a **unit price comparison calculator** and a **bulk buying comparison worksheet**
- **Receipt recording sheets** and a **planned vs actual spending tracker**
- A **category breakdown**, a **12-month spending summary**, a **monthly snapshot** and a colour-in **grocery savings progress chart**

The **spreadsheet** does the maths:
- Choose any currency symbol and set a monthly budget
- Record receipts by store, category and planned/unplanned
- **Budget remaining**, category spending and planned vs actual calculate automatically
- A **price book** that finds the cheapest store per unit
- A **unit price calculator** and a **bulk-buy checker**
- **Monthly charts** of budget vs spending and your running total under budget

Includes **sample and blank versions**, plus a user guide.""",
    customer='Households who want to control grocery spending without extreme couponing — families on a budget, students, couples combining finances and anyone tired of surprise grocery totals.',
    benefits=['Set a realistic grocery budget and split it by category', 'See budget remaining at a glance', 'Compare prices by unit, not by pack price', 'Know a genuinely good offer with a price book', 'Decide when bulk buying makes sense',
              'Spot unplanned top-up spending', 'Shop the pantry first and buy less twice', 'Faster trips with a list by store section', 'Track progress month by month with charts', 'Works on paper and in a spreadsheet'],
    included=['Monthly grocery budget planner', 'Weekly shopping budget worksheet (2 pages)', 'Shopping list by store section', 'Grocery price comparison sheet', 'Store price book (2 pages)', 'Unit price comparison calculator', 'Bulk buying comparison worksheet',
              'Grocery receipt recording sheet (2 pages)', 'Monthly spending summary (12 months)', 'Grocery category breakdown', 'Planned vs actual spending tracker', 'Pantry-first shopping checklist', 'Shopping trip planner', 'Household grocery preference sheet',
              'Grocery savings progress chart', 'Monthly snapshot', 'Completed example', 'Budget spreadsheet — blank & sample', 'Editable DOCX', 'User guide'],
    how=['Set your monthly budget and split it by category.', 'Check the pantry, then plan each shop with estimated costs.', 'Compare prices by unit using the price book and calculators.', 'Record receipts — planned or unplanned.', 'Review the monthly summary and charts.'],
    faq=[('Which currency does it use?', 'Any — type your symbol in Settings.'), ('Will it save me money?', 'It helps you plan, compare and track. Results depend on your prices and choices, so no specific savings are promised.'),
         ('Does it work in Google Sheets?', 'It uses standard functions; charts may look slightly different after import. See the import notes in the guide.'), ('Do I need to record every item?', 'No — record receipt totals by category. Split a receipt across rows only if you want category detail.'),
         ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Grocery Budget Planner & Spreadsheet', 'Food Spending Tracker Kit', 'Grocery Price Book & Unit Price Calculator', 'Family Grocery Budget Printables', 'Supermarket Spending Planner'],
    keywords=['grocery budget planner', 'grocery budget spreadsheet', 'price book printable', 'unit price calculator', 'meal budget printable', 'grocery spending tracker', 'family budget printable', 'shopping list by aisle', 'save on groceries', 'frugal living printables'],
    pins=['How to set a grocery budget you can stick to', 'The price book trick: know a real deal', 'Unit price maths in 10 seconds', 'Shopping list by store section (printable)', 'Pantry-first shopping checklist', 'Is buying in bulk actually cheaper?',
          'Track grocery spending by category', 'Colour-in grocery savings chart', 'Planned vs actual: where budgets slip', 'Grocery budget spreadsheet tour'],
    carousels=['5 steps to a grocery budget', 'Unit price vs pack price', 'Where unplanned spending hides', 'Build a price book in a month', 'Inside the toolkit'],
    ads=['Receipt + calculator: "Where does the food money go?"', 'Spreadsheet dashboard: "Budget remaining, at a glance."', 'Two cereal boxes: "Which is cheaper? Check the unit price."', 'Shopping list by aisle: "Faster trips, fewer extras."', 'Savings chart coloured in: "Watch your progress."'],
    hooks=['The bigger pack isn\'t always cheaper.', 'Your top-up shops are adding up.', 'Shop your pantry first.', 'Know a real deal when you see one.', 'One page a week for your grocery budget.'],
    upsells=['4-Week Meal Prep Operating System (Product 10)', 'Pantry & Freezer Inventory System (Product 11)', 'Household Money Management Workbook (Product 13)', 'Bundle: Organised Kitchen Collection'],
)


def build():
    P.setup()
    k = kit()
    P.add_doc(k, 'Grocery_Budget_Printable_Kit', 'Printable kit: budget planners, price comparisons, receipt records, summaries and savings chart', docx=True, docx_desc='Editable kit', fillable=True)
    qs = quickstart(P, T, 'Welcome! Use the printable kit at home and in the store, the spreadsheet for automatic totals and charts — or both.',
                    [('Set a budget', 'Monthly total, split by category.'), ('Shop the pantry first', 'Checklist before every list.'), ('Plan the shop', 'Weekly worksheet with estimated prices.'),
                     ('Compare unit prices', 'Price book, unit price and bulk calculators.'), ('Record & review', 'Receipts, planned vs actual, monthly summary.')],
                    [('Grocery_Budget_Printable_Kit_*.pdf', 'Printable kit'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('*_EDITABLE_*.docx', 'Editable kit'), ('Grocery_Budget_BLANK.xlsx', 'Your spreadsheet'), ('Grocery_Budget_SAMPLE.xlsx', 'Filled example')],
                    sheet_steps=[('Settings', 'Currency, monthly budget, tracking-year start, categories, stores.'), ('Budget', 'Category budgets; spent and remaining calculate.'), ('Receipts', 'Record each shop.'),
                                 ('Price Book / Unit Price / Bulk', 'Compare by price per unit.'), ('Monthly Summary & Dashboard', 'Totals and charts update automatically.')],
                    tips=['Record receipts the same day', 'Keep a small "extras" amount in the budget', 'Compare unit prices, not pack prices', 'Review on the same day each month', 'Google Sheets: upload, then File → Save as Google Sheets; check charts after import'], photo='shop3')
    P.add_doc(qs, 'User_Guide', 'User guide / quick start', instructions=True)
    P.render_docs()
    blank, samp = (P.path('SPREADSHEETS', f'Grocery_Budget_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); starts, recs = spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Grocery_Budget_BLANK.xlsx', 'Grocery budget spreadsheet — blank'); P.add_file('SPREADSHEETS/Grocery_Budget_SAMPLE.xlsx', 'Grocery budget spreadsheet — sample data')
    t = compute_tests(dt.date.today(), starts, recs)
    near = lambda v0: (lambda v: v is not None and abs(float(v) - v0) < 0.01)
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A6', t['budget'], f"Budget = {t['budget']}"), ('Dashboard', 'D6', near(t['spent']), f"Spent this month = {t['spent']}"), ('Dashboard', 'G6', near(t['budget'] - t['spent']), 'Remaining = budget − spent'),
                                    ('Dashboard', 'A9', near(t['unpl']), f"Unplanned = {t['unpl']}"), ('Dashboard', 'D9', t['lines'], f"Lines this month = {t['lines']}"), ('Dashboard', 'G9', near(t['diff']), f"Saved this year = {t['diff']}"),
                                    ('Dashboard', 'A12', near(t['total']), f"Total year = {t['total']}"), ('Monthly Summary', 'C5', near(t['first']), f"First month spent = {t['first']}"), ('Monthly Summary', 'H5', near(t['shops0']), f"First month shops = {t['shops0']}"),
                                    ('Budget', 'C5', near(t['fv']), f"Fruit & veg this month = {t['fv']}"), ('Budget', 'G5', lambda v: '✓' in str(v), 'Category budgets match'),
                                    ('Price Book', 'P5', 'Store B', 'Rice cheapest at Store B'), ('Price Book', 'P9', 'Store C', 'Milk cheapest at Store C'), ('Unit Price', 'H6', 'BEST VALUE', 'Cereal 750 g best value'), ('Unit Price', 'H7', lambda v: v in (None, ''), 'Cereal 1 kg not best'), ('Unit Price', 'H9', 'BEST VALUE', 'Toilet roll 18 best'),
                                    ('Bulk Compare', 'K7', 'Cheaper, but check space/use', 'Yoghurt bulk flagged'), ('Bulk Compare', 'K5', 'Buy bulk', 'Rice buy bulk'), ('Weekly List', 'D48', near(18.1), 'Weekly est total 18.10'), ('Weekly List', 'D49', near(17.4), 'Weekly actual 17.40')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'D6', 0, 'Blank spent 0'), ('Dashboard', 'G9', 0, 'Blank saved 0'), ('Monthly Summary', 'C5', 0, 'Blank month 0')]))
    pg = k.find
    pv = Previews(P, T, ['shop2', 'shop4', 'shop5'], P.path('PDF', 'Grocery_Budget_Printable_Kit_US_LETTER.pdf'),
                  [pg('Monthly grocery budget planner'), pg('Weekly shopping budget worksheet (1'), pg('Shopping list by store'), pg('Store price book (1'), pg('Unit price comparison'), pg('Bulk buying'), pg('receipt recording sheet (1'), pg('Monthly spending summary'), pg('savings progress chart')],
                  ['Budget planners', 'Price book', 'Unit-price calculator', 'Spreadsheet + charts'],
                  ['Monthly & weekly budget planners', 'Shopping list by store section', 'Shopping trip planner', 'Pantry-first checklist', 'Price comparison & price book', 'Unit price calculator', 'Bulk buying worksheet', 'Receipt records',
                   'Planned vs actual tracker', 'Category breakdown & monthly summary', 'Savings progress chart', 'Spreadsheet with charts'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Budget', max_rows=17, max_cols=5, start_row=4, title='Grocery_Budget.xlsx', col_w=[180, 120, 120, 110, 80]),
                  labels={pg('Monthly grocery budget planner'): 'Monthly planner', pg('Weekly shopping budget worksheet (1'): 'Weekly worksheet', pg('Shopping list by store'): 'List by section', pg('Store price book (1'): 'Price book',
                          pg('Unit price comparison'): 'Unit price', pg('Bulk buying'): 'Bulk buying', pg('receipt recording sheet (1'): 'Receipts', pg('Monthly spending summary'): '12-month summary', pg('savings progress chart'): 'Savings chart',
                          'use_head': 'Plan it. Compare it. Track it.', 'use_sub': 'Budget planners, unit-price tools and a spreadsheet with charts.',
                          'files': [('PDF', 'Printable kit — Letter & A4'), ('PDF', 'Fillable kit'), ('DOCX', 'Editable kit'), ('XLSX', 'Budget spreadsheet — blank & sample')]})
    pv.build()
    finish(P, 'A complete grocery budget system: printable planners, price comparison tools and receipt trackers, plus a formula-tested spreadsheet with automatic totals, budget remaining, unit prices and monthly charts.',
           '1. Open the User Guide.\n2. Explore `SPREADSHEETS/Grocery_Budget_SAMPLE.xlsx`, then use the BLANK copy.\n3. Print the kit from `PDF/`.', SALES, compat=COMPAT,
           extra='Google Sheets: formulas use functions documented as supported by Google Sheets; charts may need restyling after import. Formula-tested in LibreOffice, not inside Google Sheets itself. No savings are promised — results depend on your prices and choices.')


if __name__ == '__main__':
    build()
