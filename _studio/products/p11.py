from products.common import *
import datetime as dt
import shutil

T = Theme(head='Outfit', body='Inter', paper='#FFFFFF', ink='#22313A', muted='#66737B', accent='#2F7A78', accent2='#D9822B',
          soft='#EAF3F2', line='#D9E3E3', header='left', cb='square', head_weight=600, radius='8px', head_track='-0.015em', body_size='9.5pt')
P = Product(11, '11_PANTRY_FREEZER_INVENTORY_SYSTEM', 'The Ultimate Pantry & Freezer Inventory System',
            'Know what you have, what needs using and what to buy — printable kit plus a smart inventory spreadsheet.', T, '$12', 'Food & Household')

CATS = ['Baking', 'Breakfast & cereals', 'Canned & jarred', 'Condiments & sauces', 'Dairy & eggs', 'Drinks', 'Fruit & vegetables', 'Grains, pasta & rice', 'Herbs & spices', 'Meat, fish & alternatives', 'Oils & vinegars', 'Ready meals & leftovers', 'Snacks', 'Other']
LOCS = ['Pantry', 'Fridge', 'Freezer', 'Cupboard', 'Garage / extra storage']
LABEL_SETS = [('Pantry categories', ['Baking', 'Breakfast', 'Cereals', 'Canned goods', 'Pasta', 'Rice & grains', 'Sauces', 'Condiments', 'Herbs & spices', 'Oils & vinegars', 'Snacks', 'Tea & coffee', 'Spreads', 'Soups', 'Beans & lentils', 'Nuts & seeds', 'Dried fruit', 'Use first', 'Back stock', 'Lunchbox']),
              ('Fridge & freezer zones', ['Dairy', 'Eggs', 'Leftovers', 'Ready to eat', 'Fruit', 'Vegetables', 'Drinks', 'Sauces & jars', 'Meat & fish', 'Use first', 'Freezer meals', 'Frozen veg', 'Frozen fruit', 'Bread', 'Ice', 'Batch cooking', 'Desserts', 'Snacks', 'Meal prep', 'Kids\' items'])]


def label_grid(words, color):
    cells = ''.join(f'<div class="pl" style="--c:{color}"><div class="pl-w">{esc(w)}</div></div>' for w in words)
    return f'<div class="plgrid">{cells}</div>'


def date_labels():
    cell = '<div class="dl"><div class="dl-r"><b>Item</b><span></span></div><div class="dl-r"><b>Opened / made</b><span></span></div><div class="dl-r"><b>Use by</b><span></span></div></div>'
    return f'<div class="dlgrid">{cell * 24}</div>'


LCSS = '''.plgrid{flex:1;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(5,1fr);gap:0.18in}
.pl{border:1.5px dashed #C9D3D3;border-radius:12px;display:flex;align-items:center;justify-content:center;padding:6px;position:relative}
.pl::before{content:"";position:absolute;inset:7px;border-radius:9px;background:color-mix(in srgb,var(--c) 10%,white);border:1.5px solid var(--c)}
.pl-w{position:relative;font-family:var(--head);font-weight:600;font-size:15pt;color:var(--c);text-align:center;line-height:1.05}
.dlgrid{flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(8,1fr);gap:0.12in}
.dl{border:1.5px dashed #C9D3D3;border-radius:10px;padding:7px 10px;display:flex;flex-direction:column;justify-content:space-around}
.dl-r{display:flex;gap:6px;align-items:flex-end;font-size:7.5pt}.dl-r b{color:var(--accent);white-space:nowrap}.dl-r span{flex:1;border-bottom:1px solid #C9D3D3;height:1em}'''


def inv_table(title_cols, rows):
    return Table(title_cols, rows=rows, fill=True)


INV_COLS = [('Item', 1.6), ('Category', 1.0), ('Location / shelf', 0.9), ('Qty', 0.4), ('Min', 0.4), ('Bought', 0.7), ('Best before / use by', 0.9), ('✓', 0.3)]


def kit():
    d = Doc(P.info, 'Pantry & Freezer Organization Kit', Theme(**{**T.__dict__, 'extra_css': LCSS}), short='Pantry & Freezer Inventory System')
    d.cover('Pantry & Freezer *Inventory* System', 'Inventories for pantry, fridge and freezer, rotation and restocking tools, a shopping list, waste log, monthly review and printable labels.',
            photo='pantry2', style='split', kicker='Kitchen Organization Kit', badge='Print + spreadsheet', note='Inventory · Rotate · Restock · Shop · Review')
    d.page('How the system works', [
        Lead('A kitchen inventory answers three questions: what do we have, what needs using first, and what do we need to buy? This kit gives you a simple routine for all three.'),
        Steps([('Set up your zones', 'Use the category and storage location sheets to decide where everything lives. Print labels for shelves and bins.'),
               ('Take stock', 'Fill in the pantry, fridge and freezer inventories — or enter them in the spreadsheet.'), ('Set minimums', 'For staples, write the minimum quantity you want on hand. Below that, it goes on the list.'),
               ('Rotate', 'Use the rotation checklist: oldest to the front, newest to the back.'), ('Shop from the list', 'Low-stock items and restocking priorities feed your shopping list.'),
               ('Review monthly', 'Log waste, update dates and complete the monthly review.')]),
        Callout('"Best before" dates are about quality; "use by" dates are about safety. Follow the label and your local food-safety guidance — this kit helps you track dates, not judge whether food is safe.', 'About dates'),
    ], kicker='Start here')
    d.toc()
    d.divider('Set Up', 'Categories, storage locations and labels.', photo='pantry3')
    d.page('Food category organization sheet', [
        Prose('Decide which categories you will use and where each one lives. Keep categories consistent across the paper kit and spreadsheet.'),
        Table([('Category', 1.6), ('Where it lives', 1.6), ('Container / bin', 1.2), ('Labelled?', 0.6), ('Notes', 1.4)], rows=0, rowh='0.36in', check_cols={3}, data=[[c, '', '', '', ''] for c in CATS] + [['', '', '', '', '']] * 2),
    ])
    d.page('Storage location records', [
        Prose('Give each shelf, drawer or bin a short code (for example P1 = pantry top shelf, F2 = freezer drawer 2) and use it in your inventories.'),
        Table([('Code', 0.6), ('Location', 1.6), ('What is stored here', 2.4), ('Capacity notes', 1.4)], rows=0, first_col_bold=True, fill=True,
              data=[['P1', 'Pantry — top shelf', '', ''], ['P2', 'Pantry — middle shelf', '', ''], ['P3', 'Pantry — bottom shelf', '', ''], ['R1', 'Fridge — top shelf', '', ''], ['R2', 'Fridge — middle shelf', '', ''], ['R3', 'Fridge — salad drawer', '', ''],
                    ['RD', 'Fridge — door', '', ''], ['F1', 'Freezer — drawer 1', '', ''], ['F2', 'Freezer — drawer 2', '', ''], ['F3', 'Freezer — drawer 3', '', ''], ['C1', 'Cupboard', '', ''], ['X1', 'Extra storage', '', ''], ['', '', '', ''], ['', '', '', '']]),
    ])
    d.divider('Inventories', 'Pantry, fridge, freezer and freezer meals.', photo='fridge1')
    for i in range(3):
        d.page(f'Pantry inventory ({i + 1}/3)', [Fields(['Date', 'Checked by'], cols=2), inv_table(INV_COLS, 22)], kicker='Inventories')
    for i in range(2):
        d.page(f'Refrigerator inventory ({i + 1}/2)', [Fields(['Date', 'Checked by'], cols=2),
                                                      Table([('Item', 1.7), ('Shelf / drawer', 0.9), ('Qty', 0.4), ('Opened on', 0.8), ('Use by', 0.8), ('Use in (meal)', 1.4), ('✓', 0.3)], rows=22, fill=True)], kicker='Inventories')
    for i in range(2):
        d.page(f'Freezer inventory ({i + 1}/2)', [Fields(['Date', 'Checked by'], cols=2),
                                                 Table([('Item', 1.7), ('Drawer', 0.6), ('Qty / portions', 0.7), ('Date frozen', 0.8), ('Use by*', 0.8), ('Portions left (cross off)', 1.4), ('✓', 0.3)], rows=22, fill=True),
                                                 Prose('*Follow packaging and your local food-safety guidance for freezer storage times.')], kicker='Inventories')
    d.page('Freezer meal inventory', [
        Table([('Meal', 1.7), ('Portions', 0.6), ('Date made', 0.8), ('Use by*', 0.8), ('Reheat notes', 1.6), ('Left', 0.6)], rows=18, fill=True),
        Callout('Label every container with the meal name, date and portions. Defrost and reheat following your local food-safety guidance.', 'Freezer tip'),
    ], kicker='Inventories')
    d.divider('Rotate & Restock', 'First in, first out — and never run out of staples.', photo='pantry4')
    d.page('Food rotation checklist', [
        Cols([Checklist(['Bring older items to the front', 'Put new shopping behind older stock', 'Check best-before / use-by dates on the front row', 'Move items close to date to the "Use first" bin', 'Wipe shelves while they are empty', 'Check opened jars and packets', 'Combine half-used packets of the same item', 'Note anything close to date on the meal plan'], title='Every shop')],
             [Checklist(['Check the freezer for older items', 'Defrost / tidy the freezer if needed', 'Update the inventories', 'Review the "Use first" bin', 'Check spices and baking items', 'Check cleaning of fridge seals and drawers'], title='Every month')]),
        Table([('Date', 0.8), ('Area rotated', 1.6), ('Items moved to "use first"', 2.4), ('Done', 0.5)], rows=10, fill=True, check_cols={3}),
    ])
    d.page('Low-stock warning list', [
        Prose('List your staples and the minimum you want on hand. When stock drops to the minimum, tick "Add to list".'),
        Table([('Staple', 1.7), ('Usual size', 0.9), ('Minimum on hand', 0.8), ('Currently have', 0.8), ('Add to list', 0.6), ('Preferred brand / store', 1.4)], rows=22, fill=True, check_cols={4}),
    ])
    d.page('Restocking priority tracker', [
        Table([('Item', 1.7), ('Priority (H/M/L)', 0.8), ('Needed by', 0.8), ('Qty', 0.5), ('Where to buy', 1.2), ('Est. cost', 0.7), ('Bought', 0.5)], rows=20, fill=True, check_cols={6}),
        Callout('High = needed this week or a staple you are out of. Medium = running low. Low = stock up when on offer.', 'Priority guide'),
    ])
    d.page('Shopping list', [
        Fields(['Shop date', 'Store', 'Budget'], cols=3),
        Cols(*[[Table([(c, 2.4), ('✓', 0.35)], rows=0, data=[['', ''] for _ in range(6)], check_cols={1}, rowh='0.25in') for c in g] for g in
               [['Fruit & vegetables', 'Meat, fish & alternatives', 'Dairy & eggs', 'Frozen'], ['Grains, pasta & rice', 'Canned & jarred', 'Baking & breakfast', 'Household & other']]]),
    ])
    d.page('Bulk purchase comparison sheet', [
        Prose('Is the big pack really cheaper — and will you use it before it expires? Compare price per unit (per 100 g, per item, per litre).'),
        Table([('Item', 1.3), ('Option', 0.6), ('Price', 0.6), ('Size', 0.6), ('Unit', 0.5), ('Price ÷ size = unit price', 1.3), ('Will we use it in time?', 1.0), ('Best', 0.4)], rows=0, rowh='0.36in', check_cols={7},
              data=[[('' if k % 2 else ''), 'A' if k % 2 == 0 else 'B', '', '', '', '', '', ''] for k in range(16)]),
        Callout('Worked example: 1 kg rice for 2.00 = 0.20 per 100 g. 5 kg for 8.50 = 0.17 per 100 g. The bulk bag is cheaper per unit — if you have space and will use it before the date.', 'Example', kind='example'),
    ])
    d.divider('Review', 'Waste log, monthly review and dashboard.', photo='jars1')
    d.page('Food waste log', [
        Table([('Date', 0.7), ('Item', 1.5), ('Qty', 0.5), ('Reason', 1.2), ('Est. value', 0.7), ('How to avoid next time', 1.9)], rows=18, fill=True),
        Prose('Common reasons: went past date · bought too much · forgotten at the back · cooked too much · did not like it · stored incorrectly.'),
    ])
    d.page('Monthly pantry review', [
        Fields(['Month', 'Reviewed by'], cols=2),
        Table([('Question', 3.4), ('Notes', 2.6)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[q, ''] for q in ['Which items did we run out of?', 'What did we buy too much of?', 'What went to waste — and why?', 'Which items are close to date?', 'Do any minimum levels need changing?', 'Is anything stored in the wrong place?', 'What will we use up next month?']]),
        Cols([Box('Wins this month', [Lines(3)])], [Box('Changes for next month', [Lines(3)])]),
    ])
    d.page('Food inventory dashboard (monthly snapshot)', [
        Raw('<div class="kpis">' + ''.join(f'<div class="kpi-b"><div class="kpi-l">{esc(k)}</div><div class="kpi-v" data-field="text"></div></div>' for k in ['Items tracked', 'Low stock', 'Out of stock', 'Expiring soon', 'Waste items', 'Waste value']) + '</div>'),
        Table([('Location', 1.4), ('Items', 0.8), ('Low', 0.8), ('Expiring soon', 1), ('Notes', 2)], rows=0, first_col_bold=True, rowh='0.42in', data=[[l, '', '', '', ''] for l in LOCS]),
        Lines(4, 'Focus for next month', fill=True),
    ])
    d.page('Pantry organization labels — how to use', [
        Steps([('Print', 'Print the label pages on full-sheet sticker paper or card at 100% scale.'), ('Cut', 'Cut along the dashed lines.'), ('Stick or clip', 'Stick to jars, bins or shelf edges, or slide into label holders.'), ('Date labels', 'Use the date labels for opened jars, leftovers and freezer meals.')]),
        Table([('Label page', 1.6), ('What is on it', 3.2), ('Count', 0.6)], rows=0, first_col_bold=True, rowh='0.42in',
              data=[['Pantry categories', 'Baking, cereals, pasta, rice, sauces, spices, snacks, tea & coffee, use first, back stock and more', '20'], ['Fridge & freezer zones', 'Dairy, leftovers, ready to eat, freezer meals, frozen veg, batch cooking and more', '20'],
                    ['Blank labels', 'Write your own categories with a permanent marker', '20'], ['Date labels', 'Item, opened / made and use-by — for jars, leftovers and freezer meals', '24']]),
        Callout('Blank labels are included for your own categories — write with a permanent marker.', 'Tip'),
        Box('Label ideas for a calmer kitchen', [Checklist(['A "Use first" bin at eye level in the pantry and fridge', 'One label per bin — not per item', 'Matching colours for pantry (teal) and fridge/freezer (orange)', 'Date labels on every freezer meal', 'A "Back stock" shelf for spare staples'], compact=True)], tone='soft'),
    ], kicker='Labels')
    colors = ['#2F7A78', '#D9822B']
    for (name, words), col in zip(LABEL_SETS, colors):
        d.custom(label_grid(words, col), cls='nofoot', docx_text=lambda w, name=name, words=words: (w.heading(name + ' labels', 2), w.para(' · '.join(words))))
    d.custom(label_grid([''] * 20, '#2F7A78'), cls='nofoot', docx_text=lambda w: w.heading('Blank labels (print the PDF)', 2))
    d.custom(date_labels(), cls='nofoot', docx_text=lambda w: (w.heading('Date labels', 2), [w.para('Item: ______   Opened / made: ______   Use by: ______') for _ in range(6)]))
    d.page('Completed example — pantry inventory', [
        Callout('A filled-in example. Names, dates and quantities are illustrative.', 'Example', kind='example'),
        Table(INV_COLS, rows=0, example=True, rowh='0.34in',
              data=[['Rice (long grain)', 'Grains', 'P2', '2', '1', '3rd', '12/next yr', '✓'], ['Pasta (penne)', 'Grains', 'P2', '1', '2', '3rd', '8/next yr', ''], ['Chopped tomatoes', 'Canned', 'P3', '6', '4', '10th', '2 yrs', '✓'],
                    ['Plain flour', 'Baking', 'P1', '1', '1', '1st', '6 months', ''], ['Olive oil', 'Oils', 'P1', '1', '1', '15th', '1 yr', '✓'], ['Oats', 'Breakfast', 'P2', '0', '1', '—', '—', ''], ['Peanut butter', 'Condiments', 'P1', '1', '1', '20th', '9 months', '✓']]),
        Callout('Pasta (1, minimum 2) and oats (0, minimum 1) are at or below minimum — they go on the shopping list.', 'Reading the example', kind='example'),
        Lines(3, 'Notes', fill=True),
    ], kicker='Example')
    return d


KPI_CSS = '.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.kpi-b{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--soft)}.kpi-l{font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--accent)}.kpi-v{height:0.5in;border-bottom:1px solid var(--line)}'

SAMPLE_INV = [
    # item, category, location, qty, unit, min, target, days_since_purchase, days_to_expiry(None), price, priority
    ('Long-grain rice', 'Grains, pasta & rice', 'Pantry', 2, 'kg bag', 1, 3, 20, 400, 1.80, 'Medium'),
    ('Penne pasta', 'Grains, pasta & rice', 'Pantry', 1, 'pack', 2, 4, 15, 300, 1.10, 'High'),
    ('Rolled oats', 'Breakfast & cereals', 'Pantry', 0, 'bag', 1, 2, 40, None, 2.10, 'High'),
    ('Chopped tomatoes', 'Canned & jarred', 'Pantry', 6, 'tin', 4, 8, 10, 600, 0.70, 'Low'),
    ('Chickpeas', 'Canned & jarred', 'Pantry', 3, 'tin', 2, 4, 25, 500, 0.65, 'Low'),
    ('Plain flour', 'Baking', 'Pantry', 2, 'kg bag', 1, 2, 60, 120, 0.90, 'Medium'),
    ('Olive oil', 'Oils & vinegars', 'Pantry', 2, 'bottle', 1, 2, 30, 280, 5.50, 'Medium'),
    ('Milk', 'Dairy & eggs', 'Fridge', 1, 'litre', 2, 3, 2, 3, 1.10, 'High'),
    ('Eggs', 'Dairy & eggs', 'Fridge', 6, 'eggs', 6, 12, 5, 12, 0.25, 'Medium'),
    ('Yoghurt', 'Dairy & eggs', 'Fridge', 2, 'pot', 1, 3, 6, -1, 1.90, 'Low'),
    ('Cheddar', 'Dairy & eggs', 'Fridge', 1, 'block', 1, 1, 8, 20, 3.40, 'Low'),
    ('Spinach', 'Fruit & vegetables', 'Fridge', 1, 'bag', 1, 2, 3, 2, 1.30, 'Medium'),
    ('Frozen peas', 'Fruit & vegetables', 'Freezer', 2, 'bag', 1, 2, 30, 240, 1.50, 'Low'),
    ('Chicken thighs', 'Meat, fish & alternatives', 'Freezer', 4, 'portion', 2, 6, 25, 65, 1.60, 'Medium'),
    ('Chilli (batch)', 'Ready meals & leftovers', 'Freezer', 3, 'portion', 0, 0, 40, 50, 0, 'Low'),
    ('Bread', 'Breakfast & cereals', 'Freezer', 2, 'loaf', 1, 2, 12, 80, 1.20, 'Medium'),
    ('Coffee', 'Drinks', 'Cupboard', 0, 'jar', 1, 2, 35, None, 4.80, 'High'),
    ('Peanut butter', 'Condiments & sauces', 'Pantry', 2, 'jar', 1, 2, 20, 200, 2.30, 'Low'),
    ('Cumin', 'Herbs & spices', 'Cupboard', 1, 'jar', 0, 1, 200, 10, 1.20, 'Low'),
    ('Crisps', 'Snacks', 'Cupboard', 4, 'pack', 2, 6, 7, 45, 0.80, 'Low'),
]
WASTE = [('Spinach', 1, 'bag', 'Went past date', 1.30, 12), ('Bread', 2, 'slice', 'Went stale', 0.20, 9), ('Leftover curry', 1, 'portion', 'Forgotten at back', 2.00, 4), ('Yoghurt', 1, 'pot', 'Bought too much', 0.95, 40)]


def spreadsheet(sample, path, gs=False):
    today = dt.date.today()
    x = XL(accent='#2F7A78', soft='#EAF3F2', ink='#22313A', accent2='#D9822B')
    x.instructions('Pantry & Freezer Inventory', 'One inventory for pantry, fridge and freezer — with automatic low-stock and expiry status, a search box, an auto-generated shopping list and a dashboard.', [
        ('Start here', ['1. Settings: set the currency symbol, "expiring soon" warning days and your category & location lists.', '2. Inventory: add every item — category and location from the drop-downs, quantity, minimum and target quantities, purchase and best-before/use-by dates.',
                        '   Stock status (OUT / LOW / OK) and expiry status (EXPIRED / SOON / OK) calculate automatically and are colour-highlighted. Use the filter arrows to filter by category, location or status.',
                        '3. Search: type any word into the yellow box to list matching items.', '4. Shopping List: every LOW or OUT item appears automatically with the quantity needed to reach the target. Add extras at the bottom, then print (set to fit one page wide).',
                        '5. Freezer Meals, Waste Log and Bulk Compare: track meals, wasted food and unit prices.', '6. Dashboard: totals, alerts, inventory value and waste — updated as you go.']),
        ('Dates', ['"Best before" is about quality; "use by" is about safety. Enter what the label says and follow local food-safety guidance — the spreadsheet only does the date maths.']),
        ('Google Sheets', ['This workbook uses standard functions (IF, COUNTIF(S), SUMIF(S), SUMPRODUCT, INDEX, SMALL, ROW, SEARCH, ISNUMBER, IFERROR, TODAY). See the Google Sheets import guide in the PDF quick-start.'] if not gs else
         ['This is the Google Sheets–ready copy: no charts or extra styling that can change on import. Upload to Google Drive, open, then File → Save as Google Sheets.'])])
    S = x.sheet('Settings', 'Settings', widths=[30, 18, 4, 30, 4, 26])
    S['A5'] = 'Currency symbol'; S['B5'] = '$'
    S['A6'] = 'Expiring soon = within (days)'; S['B6'] = 7
    x.grid(S, 5, 6, 1, 2, inputs={2})
    x.headers(S, 8, ['Categories'], col=4); x.headers(S, 8, ['Locations'], col=6)
    for i, c in enumerate(CATS):
        S.cell(row=9 + i, column=4, value=c)
    for i, l in enumerate(LOCS):
        S.cell(row=9 + i, column=6, value=l)
    x.grid(S, 9, 28, 4, 4, inputs={4}); x.grid(S, 9, 18, 6, 6, inputs={6})
    N = 400
    I = x.sheet('Inventory', 'Inventory', 'Yellow cells are yours. Status columns calculate automatically. Use the filter arrows.', widths=[28, 22, 14, 7, 10, 7, 8, 13, 15, 9, 10, 10, 10, 11, 10, 10, 6])
    hdr = ['Item', 'Category', 'Location', 'Qty', 'Unit', 'Min', 'Target', 'Purchased', 'Best before / use by', 'Days left', 'Expiry status', 'Stock status', 'Priority', 'Unit price', 'Value', 'Need to buy', 'Match']
    x.headers(I, 4, hdr)
    if sample:
        for r_, it in enumerate(SAMPLE_INV):
            r = 5 + r_
            name, cat, loc, q, u, mn, tg, bought, exp, pr, prio = it
            for c, v in zip([1, 2, 3, 4, 5, 6, 7], [name, cat, loc, q, u, mn, tg]):
                I.cell(row=r, column=c, value=v)
            I.cell(row=r, column=8, value=today - dt.timedelta(days=bought))
            if exp is not None:
                I.cell(row=r, column=9, value=today + dt.timedelta(days=exp))
            I.cell(row=r, column=13, value=prio); I.cell(row=r, column=14, value=pr)
    for r in range(5, 5 + N):
        I.cell(row=r, column=10, value=f'=IF(I{r}="","",I{r}-TODAY())')
        I.cell(row=r, column=11, value=f'=IF(OR(A{r}="",I{r}=""),"",IF(J{r}<0,"EXPIRED",IF(J{r}<=Settings!$B$6,"SOON","OK")))')
        I.cell(row=r, column=12, value=f'=IF(A{r}="","",IF(D{r}<=0,"OUT",IF(D{r}<=F{r},"LOW","OK")))')
        I.cell(row=r, column=15, value=f'=IF(OR(A{r}="",N{r}=""),"",D{r}*N{r})')
        I.cell(row=r, column=16, value=f'=IF(OR(L{r}="LOW",L{r}="OUT"),MAX(G{r},F{r}+1)-D{r},"")')
        I.cell(row=r, column=17, value=f'=IF(A{r}="","",IF(Search!$B$4="",ROW(),IF(ISNUMBER(SEARCH(Search!$B$4,A{r}&" "&B{r}&" "&C{r}&" "&E{r})),ROW(),"")))')
    x.grid(I, 5, 4 + N, 1, 17, inputs={1, 2, 3, 4, 5, 6, 7, 8, 9, 13, 14}, fmt={8: 'dd mmm yyyy', 9: 'dd mmm yyyy', 10: '0', 14: '#,##0.00', 15: '#,##0.00'})
    x.dv_list(I, f'B5:B{4+N}', formula='Settings!$D$9:$D$28'); x.dv_list(I, f'C5:C{4+N}', formula='Settings!$F$9:$F$18'); x.dv_list(I, f'M5:M{4+N}', ['High', 'Medium', 'Low'])
    x.dv_date(I, f'H5:I{4+N}'); x.dv_num(I, f'D5:D{4+N}', 0); x.dv_num(I, f'F5:G{4+N}', 0)
    for col, val, fill, font in [('K', 'EXPIRED', 'FDE2DC', 'B5422B'), ('K', 'SOON', 'FFF1D6', '9A6A10'), ('K', 'OK', 'E5F2EF', '2F7A78'), ('L', 'OUT', 'FDE2DC', 'B5422B'), ('L', 'LOW', 'FFF1D6', '9A6A10'), ('L', 'OK', 'E5F2EF', '2F7A78')]:
        x.cf(I, f'{col}5:{col}{4+N}', f'{col}5="{val}"', fill, font, bold=True)
    x.cf(I, f'I5:I{4+N}', f'AND(I5<>"",I5-TODAY()<0)', 'FDE2DC', 'B5422B'); x.cf(I, f'I5:I{4+N}', f'AND(I5<>"",I5-TODAY()>=0,I5-TODAY()<=Settings!$B$6)', 'FFF1D6', '9A6A10')
    I.auto_filter.ref = f'A4:Q{4+N}'; I.freeze_panes = 'B5'
    I.column_dimensions['Q'].hidden = True
    # Search
    Sr = x.sheet('Search', 'Search the inventory', widths=[16, 30, 22, 14, 8, 10, 15, 12, 10])
    Sr['A4'] = 'Search for:'; Sr['A4'].font = Sr['A4'].font.copy(bold=True)
    Sr['B4'] = 'tom' if sample else None
    x.grid(Sr, 4, 4, 2, 2, inputs={2})
    Sr['C4'] = '← type any word (item, category, location or unit). Leave blank to list everything.'
    x.headers(Sr, 6, ['#', 'Item', 'Category', 'Location', 'Qty', 'Unit', 'Best before', 'Expiry status', 'Stock'])
    cols = {'B': 'A', 'C': 'B', 'D': 'C', 'E': 'D', 'F': 'E', 'G': 'I', 'H': 'K', 'I': 'L'}
    for k in range(1, 61):
        r = 6 + k
        Sr.cell(row=r, column=1, value=f'=IF(COUNT(Inventory!$Q$5:$Q${4+N})<{k},"",{k})')
        for out_col, in_col in cols.items():
            Sr[f'{out_col}{r}'] = f'=IF($A{r}="","",INDEX(Inventory!${in_col}:${in_col},SMALL(Inventory!$Q$5:$Q${4+N},$A{r})))'
    x.grid(Sr, 7, 66, 1, 9, fmt={7: 'dd mmm yyyy'})
    x.cf(Sr, 'H7:H66', 'H7="EXPIRED"', 'FDE2DC', 'B5422B', bold=True); x.cf(Sr, 'I7:I66', 'OR(I7="LOW",I7="OUT")', 'FFF1D6', '9A6A10', bold=True)
    # Shopping list
    Sh = x.sheet('Shopping List', 'Shopping List', 'LOW and OUT items appear automatically. Add extras below row 50. Print: fits one page wide.', widths=[6, 30, 22, 12, 10, 12, 8])
    x.headers(Sh, 4, ['#', 'Item', 'Category', 'Need to buy', 'Unit', 'Priority', 'Got it'])
    for r in range(5, 5 + N):
        I.cell(row=r, column=18, value=f'=IF(OR(L{r}="LOW",L{r}="OUT"),ROW(),"")')
    I.column_dimensions['R'].hidden = True
    for k in range(1, 46):
        r = 4 + k
        Sh.cell(row=r, column=1, value=f'=IF(COUNT(Inventory!$R$5:$R${4+N})<{k},"",{k})')
        for oc, ic in {'B': 'A', 'C': 'B', 'D': 'P', 'E': 'E', 'F': 'M'}.items():
            Sh[f'{oc}{r}'] = f'=IF($A{r}="","",INDEX(Inventory!${ic}:${ic},SMALL(Inventory!$R$5:$R${4+N},$A{r})))'
    x.grid(Sh, 5, 49, 1, 7, inputs={7})
    x.section(Sh, 'B51', 'Extras (type your own)')
    x.headers(Sh, 52, ['', 'Item', 'Category', 'Qty', 'Unit', 'Priority', 'Got it'])
    x.grid(Sh, 53, 72, 1, 7, inputs={2, 3, 4, 5, 6, 7})
    x.dv_list(Sh, 'G5:G72', ['✓'])
    Sh.print_area = 'A1:G72'
    x.cf(Sh, 'F5:F49', 'F5="High"', 'FDE2DC', 'B5422B', bold=True)
    # Freezer meals
    Fm = x.sheet('Freezer Meals', 'Freezer Meal Inventory', 'Use-within months: follow packaging and local guidance.', widths=[30, 10, 14, 12, 14, 10, 12])
    x.headers(Fm, 4, ['Meal', 'Portions', 'Date frozen', 'Use within (months)', 'Use by', 'Days left', 'Status'])
    if sample:
        for i, (m, p_, ago, mo) in enumerate([('Chilli', 3, 40, 3), ('Lentil soup', 4, 85, 3), ('Breakfast burritos', 6, 20, 2), ('Bolognese', 0, 30, 3)]):
            x.put(Fm, 5 + i, 1, [[m, p_, today - dt.timedelta(days=ago), mo]])
    for r in range(5, 105):
        Fm.cell(row=r, column=5, value=f'=IF(OR(C{r}="",D{r}=""),"",EDATE(C{r},D{r}))')
        Fm.cell(row=r, column=6, value=f'=IF(E{r}="","",E{r}-TODAY())')
        Fm.cell(row=r, column=7, value=f'=IF(A{r}="","",IF(B{r}=0,"USED UP",IF(E{r}="","",IF(F{r}<0,"PAST DATE",IF(F{r}<=Settings!$B$6,"USE SOON","OK")))))')
    x.grid(Fm, 5, 104, 1, 7, inputs={1, 2, 3, 4}, fmt={3: 'dd mmm yyyy', 5: 'dd mmm yyyy', 6: '0'})
    x.cf(Fm, 'G5:G104', 'G5="PAST DATE"', 'FDE2DC', 'B5422B', bold=True); x.cf(Fm, 'G5:G104', 'G5="USE SOON"', 'FFF1D6', '9A6A10', bold=True)
    # Waste
    Wl = x.sheet('Waste Log', 'Food Waste Log', widths=[14, 26, 8, 10, 22, 12])
    x.headers(Wl, 4, ['Date', 'Item', 'Qty', 'Unit', 'Reason', 'Est. value'])
    reasons = ['Went past date', 'Went stale', 'Bought too much', 'Forgotten at back', 'Cooked too much', 'Did not like it', 'Stored incorrectly', 'Other']
    if sample:
        for i, (it, q, u, rs, v, ago) in enumerate(WASTE):
            x.put(Wl, 5 + i, 1, [[today - dt.timedelta(days=ago), it, q, u, rs, v * q]])
    x.grid(Wl, 5, 204, 1, 6, inputs={1, 2, 3, 4, 5, 6}, fmt={1: 'dd mmm yyyy', 6: '#,##0.00'})
    x.dv_list(Wl, 'E5:E204', reasons); x.dv_date(Wl, 'A5:A204')
    # Bulk compare
    B = x.sheet('Bulk Compare', 'Bulk Purchase Comparison', 'Unit price = price ÷ size. The cheaper option per unit is marked.', widths=[24, 12, 10, 10, 12, 12, 10, 10, 12, 12])
    x.headers(B, 4, ['Item', 'A price', 'A size', 'Unit', 'A unit price', 'B price', 'B size', 'B unit price', 'Cheaper per unit', 'Saving per unit'])
    if sample:
        for i, row in enumerate([('Rice', 2.00, 1000, 'g', 8.50, 5000), ('Oats', 1.20, 500, 'g', 3.10, 1500), ('Olive oil', 5.50, 750, 'ml', 9.00, 1000)]):
            B.cell(row=5 + i, column=1, value=row[0]); B.cell(row=5 + i, column=2, value=row[1]); B.cell(row=5 + i, column=3, value=row[2]); B.cell(row=5 + i, column=4, value=row[3]); B.cell(row=5 + i, column=6, value=row[4]); B.cell(row=5 + i, column=7, value=row[5])
    for r in range(5, 55):
        B.cell(row=r, column=5, value=f'=IF(OR(B{r}="",C{r}="",C{r}=0),"",B{r}/C{r})')
        B.cell(row=r, column=8, value=f'=IF(OR(F{r}="",G{r}="",G{r}=0),"",F{r}/G{r})')
        B.cell(row=r, column=9, value=f'=IF(OR(E{r}="",H{r}=""),"",IF(E{r}<H{r},"A",IF(H{r}<E{r},"B","Same")))')
        B.cell(row=r, column=10, value=f'=IF(I{r}="","",ABS(E{r}-H{r}))')
    x.grid(B, 5, 54, 1, 10, inputs={1, 2, 3, 4, 6, 7}, fmt={2: '#,##0.00', 5: '0.0000', 6: '#,##0.00', 8: '0.0000', 10: '0.0000'})
    # Dashboard
    D = x.sheet('Dashboard', 'Food Inventory Dashboard', widths=[28, 14, 4, 28, 14, 4, 28, 14])
    x.kpi(D, 4, 1, 'ITEMS TRACKED', f'=COUNTA(Inventory!A5:A{4+N})', '0')
    x.kpi(D, 4, 4, 'LOW STOCK', f'=COUNTIF(Inventory!L5:L{4+N},"LOW")', '0')
    x.kpi(D, 4, 7, 'OUT OF STOCK', f'=COUNTIF(Inventory!L5:L{4+N},"OUT")', '0')
    x.kpi(D, 7, 1, 'EXPIRING SOON', f'=COUNTIF(Inventory!K5:K{4+N},"SOON")', '0')
    x.kpi(D, 7, 4, 'PAST DATE', f'=COUNTIF(Inventory!K5:K{4+N},"EXPIRED")', '0')
    x.kpi(D, 7, 7, 'INVENTORY VALUE', f'=SUM(Inventory!O5:O{4+N})', '#,##0.00')
    x.kpi(D, 10, 1, 'TOTAL QUANTITY (ALL UNITS)', f'=SUM(Inventory!D5:D{4+N})', '0')
    x.kpi(D, 10, 4, 'WASTE VALUE — LAST 30 DAYS', '=SUMIFS(\'Waste Log\'!F5:F204,\'Waste Log\'!A5:A204,">="&(TODAY()-30))', '#,##0.00')
    x.kpi(D, 10, 7, 'FREEZER MEALS: USE SOON / PAST', "=COUNTIF('Freezer Meals'!G5:G104,\"USE SOON\")+COUNTIF('Freezer Meals'!G5:G104,\"PAST DATE\")", '0')
    x.section(D, 'A14', 'By category')
    x.headers(D, 15, ['Category', 'Items', '', 'Total qty', 'Low / out'], fill='D9822B')
    for i, c in enumerate(CATS):
        r = 16 + i
        D.cell(row=r, column=1, value=f'=Settings!D{9 + i}')
        D.cell(row=r, column=2, value=f'=IF(A{r}="","",COUNTIF(Inventory!$B$5:$B${4+N},A{r}))')
        D.cell(row=r, column=4, value=f'=IF(A{r}="","",SUMIF(Inventory!$B$5:$B${4+N},A{r},Inventory!$D$5:$D${4+N}))')
        D.cell(row=r, column=5, value=f'=IF(A{r}="","",COUNTIFS(Inventory!$B$5:$B${4+N},A{r},Inventory!$L$5:$L${4+N},"LOW")+COUNTIFS(Inventory!$B$5:$B${4+N},A{r},Inventory!$L$5:$L${4+N},"OUT"))')
    x.grid(D, 16, 29, 1, 5)
    x.section(D, 'G14', 'By location')
    x.headers(D, 15, ['Location', 'Items'], col=7, fill='D9822B')
    for i, l in enumerate(LOCS):
        r = 16 + i
        D.cell(row=r, column=7, value=f'=Settings!F{9 + i}'); D.cell(row=r, column=8, value=f'=IF(G{r}="","",COUNTIF(Inventory!$C$5:$C${4+N},G{r}))')
    x.grid(D, 16, 20, 7, 8)
    if not gs:
        x.chart(D, 'bar', 'G22', Reference(D, min_col=2, min_row=15, max_row=29), Reference(D, min_col=1, min_row=16, max_row=29), 'Items by category', w=13, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Ultimate Pantry & Freezer Inventory System', price='$12', tagline='Know what you have, what needs using and what to buy — a printable kitchen organization kit plus a smart inventory spreadsheet.',
    cover_text='PANTRY & FREEZER INVENTORY SYSTEM — Printable kit · Labels · Smart spreadsheet with low-stock & expiry alerts',
    description="""Ever bought a third jar of cumin, or found something forgotten at the back of the freezer? **The Ultimate Pantry & Freezer Inventory System** shows you what you have, what needs using first and what to buy.

The **printable organization kit** includes **pantry, refrigerator and freezer inventories** with quantity, purchase date, best-before / use-by and location fields. There is also a **freezer meal inventory**, a **food category organization sheet**, **storage location records**, a **food rotation checklist**, a **low-stock warning list**, a **restocking priority tracker**, a **shopping list**, a **bulk purchase comparison sheet**, a **food waste log**, a **monthly pantry review** and a **printable dashboard**. Finish your shelves with **60 printable pantry, fridge and freezer labels** plus blank and date labels.

The **Inventory spreadsheet** handles the rest automatically:
- **Stock status** (OUT / LOW / OK) and **expiry status** (EXPIRED / SOON / OK), colour-highlighted
- **Category and location filters**, plus a **search box** that lists matching items as you type
- An **auto-generated, printable shopping list** of every low or out-of-stock item, with the quantity needed
- A dashboard with totals, alerts, inventory value, waste value and items by category

Includes **blank and sample workbooks** and a **Google Sheets–ready copy** with an import guide.""",
    customer='Households who want less food waste and fewer duplicate purchases — busy families, batch cooks, people with big freezers, bulk shoppers and anyone organizing a pantry.',
    benefits=['Know exactly what is in your pantry, fridge and freezer', 'Stop buying duplicates', 'Use food before it goes past date', 'Never run out of staples', 'Build a shopping list in seconds', 'See which bulk buy is cheaper per unit',
              'Spot waste patterns and fix them', 'Organize shelves with matching labels', 'Works on paper and in a spreadsheet', 'Search your whole inventory instantly'],
    included=['Pantry inventory (3 pages)', 'Refrigerator inventory (2 pages)', 'Freezer inventory (2 pages)', 'Freezer meal inventory', 'Food category organization sheet', 'Storage location records', 'Food rotation checklist', 'Low-stock warning list',
              'Restocking priority tracker', 'Shopping list', 'Bulk purchase comparison sheet', 'Food waste log', 'Monthly pantry review', 'Printable dashboard', '60+ pantry, fridge & freezer labels + date labels', 'Completed example',
              'Inventory spreadsheet — blank, sample & Google Sheets–ready', 'Editable DOCX', 'Quick-Start Guide'],
    how=['Set up categories and storage locations.', 'Take stock on paper or in the spreadsheet.', 'Set minimum and target quantities for staples.', 'Shop from the auto-generated list.', 'Rotate, log waste and review monthly.'],
    faq=[('Does it work in Google Sheets?', 'A Google Sheets–ready copy is included with an import guide. It uses standard functions supported by Google Sheets; charts are omitted from that copy so nothing changes on import.'), ('Which currency?', 'Set any currency symbol in Settings.'),
         ('Can I change the categories?', 'Yes — edit the category and location lists in Settings and the drop-downs update.'), ('Does it tell me if food is safe?', 'No. It tracks the dates you enter; always follow the label and your local food-safety guidance.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Kitchen Inventory Spreadsheet & Printables', 'Pantry Organization Kit', 'Freezer Inventory Tracker', 'Food Stock & Shopping List System', 'Pantry Labels & Inventory Bundle'],
    keywords=['pantry inventory', 'freezer inventory printable', 'pantry organization', 'kitchen inventory spreadsheet', 'pantry labels printable', 'food inventory tracker', 'reduce food waste', 'fridge inventory list', 'grocery stock list', 'pantry staples list'],
    pins=['The pantry inventory system that ends duplicate buys', 'Freezer inventory printable (free up space!)', 'How to rotate your pantry: first in, first out', 'Printable pantry labels', 'Auto shopping list from your pantry', 'Is the bulk buy really cheaper?',
          'Monthly pantry review checklist', 'Food waste log: find your patterns', 'Fridge inventory: use it before you lose it', 'Kitchen inventory spreadsheet tour'],
    carousels=['Pantry, fridge, freezer: one system', 'First in, first out in 5 steps', 'Low stock → shopping list (spreadsheet demo)', 'Unit price maths made easy', 'Inside the kit'],
    ads=['Organized pantry: "Know what you have."', 'Spreadsheet with red/amber alerts: "See what is running low."', 'Freezer drawer: "No more mystery bags."', 'Label sheet: "Labels for every shelf."', 'Shopping list printout: "Your list, built for you."'],
    hooks=['How many jars of cumin do you own?', 'Your freezer has secrets.', 'Stop buying what you already have.', 'The shopping list that writes itself.', 'Use it first: the simple rule that cuts waste.'],
    upsells=['4-Week Meal Prep Operating System (Product 10)', 'Smart Grocery Budget Toolkit (Product 12)', 'Ultimate Home Reset System (Product 01)', 'Bundle: Organised Kitchen Collection'],
)


def build():
    P.setup()
    k = kit()
    k.theme = Theme(**{**T.__dict__, 'extra_css': LCSS + KPI_CSS})
    P.add_doc(k, 'Pantry_Freezer_Organization_Kit', 'Printable organization kit: inventories, rotation, restocking, shopping, waste, review, dashboard and labels', docx=True, docx_desc='Editable organization kit', fillable=True)
    qs = quickstart(P, T, 'Welcome! Start with the spreadsheet or the printable kit — or use both: paper by the pantry, spreadsheet for alerts and the shopping list.',
                    [('Set up categories & locations', 'In Settings (spreadsheet) or the set-up sheets (PDF).'), ('Take stock', 'One area at a time: pantry, fridge, freezer.'), ('Set minimums & targets', 'For staples you always want on hand.'),
                     ('Shop from the list', 'Shopping List sheet fills itself with LOW/OUT items.'), ('Review monthly', 'Waste log and monthly review.')],
                    [('Pantry_Freezer_Organization_Kit_*.pdf', 'Printable kit + labels'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('*_EDITABLE_*.docx', 'Editable kit'), ('Pantry_Inventory_BLANK.xlsx', 'Your inventory'), ('Pantry_Inventory_SAMPLE.xlsx', 'Filled example'),
                     ('Pantry_Inventory_GOOGLE_SHEETS_READY.xlsx', 'For Google Sheets import')],
                    sheet_steps=[('Settings', 'Currency, warning days, categories, locations.'), ('Inventory', 'Status columns calculate; filter by category or location.'), ('Search', 'Type a word to list matching items.'),
                                 ('Shopping List', 'LOW/OUT items appear automatically — print it.'), ('Dashboard', 'Totals, alerts, value and waste.')],
                    tips=['Do one area at a time', 'Update quantities after each shop', 'Keep a "use first" bin', 'Set realistic minimums', 'Check the dashboard before planning meals'], photo='pantry1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp, gsf = (P.path('SPREADSHEETS', f'Pantry_Inventory_{t}.xlsx') for t in ('BLANK', 'SAMPLE', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); spreadsheet(True, samp); spreadsheet(False, gsf, gs=True)
    P.add_file('SPREADSHEETS/Pantry_Inventory_BLANK.xlsx', 'Inventory spreadsheet — blank'); P.add_file('SPREADSHEETS/Pantry_Inventory_SAMPLE.xlsx', 'Inventory spreadsheet — sample data')
    P.add_file('SPREADSHEETS/Pantry_Inventory_GOOGLE_SHEETS_READY.xlsx', 'Google Sheets–ready copy (no charts) — upload to Drive and Save as Google Sheets')
    low = sum(1 for it in SAMPLE_INV if 0 < it[3] <= it[5]); out = sum(1 for it in SAMPLE_INV if it[3] <= 0)
    soon = sum(1 for it in SAMPLE_INV if it[8] is not None and 0 <= it[8] <= 7); past = sum(1 for it in SAMPLE_INV if it[8] is not None and it[8] < 0)
    value = round(sum(it[3] * it[9] for it in SAMPLE_INV), 2)
    tom = sum(1 for it in SAMPLE_INV if 'tom' in (it[0] + ' ' + it[1] + ' ' + it[2] + ' ' + it[4]).lower())
    waste30 = round(sum(v * q for _, q, _, _, v, ago in WASTE if ago <= 30), 2)
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', 20, 'Items = 20'), ('Dashboard', 'D5', low, f'Low = {low}'), ('Dashboard', 'G5', out, f'Out = {out}'), ('Dashboard', 'A8', soon, f'Expiring soon = {soon}'), ('Dashboard', 'D8', past, f'Past date = {past}'),
                                    ('Dashboard', 'G8', lambda v: abs(v - value) < 0.01, f'Value = {value}'), ('Dashboard', 'D11', lambda v: abs(v - waste30) < 0.01, f'Waste 30d = {waste30}'),
                                    ('Shopping List', 'B5', 'Penne pasta', 'Shopping list first item = Penne pasta'), ('Shopping List', 'D5', 3, 'Penne need 3 (target 4 - 1)'), ('Search', 'B7', 'Chopped tomatoes', 'Search "tom" finds tomatoes'),
                                    ('Search', f'A{6 + tom}', tom, f'Search returns {tom} rows'), ('Bulk Compare', 'I5', 'B', 'Bulk rice cheaper'), ('Inventory', 'K14', 'EXPIRED', 'Yoghurt expired')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank items 0'), ('Dashboard', 'G8', 0, 'Blank value 0'), ('Shopping List', 'B5', lambda v: v in (None, ''), 'Blank list empty')]))
    P.add_xlsx_test(test_xlsx(gsf, [('Dashboard', 'A5', 0, 'GS copy items 0')]))
    pg = k.find
    pv = Previews(P, T, ['pantry2', 'pantry3', 'jars1'], P.path('PDF', 'Pantry_Freezer_Organization_Kit_US_LETTER.pdf'),
                  [pg('category organization'), pg('Pantry inventory (1'), pg('Freezer inventory (1'), pg('rotation'), pg('Low-stock'), pg('Shopping list'), pg('Bulk purchase'), pg('labels — how') + 1, pg('labels — how') + 4],
                  ['Pantry, fridge & freezer', 'Low-stock alerts', 'Auto shopping list', '60+ labels'],
                  ['Pantry, fridge & freezer inventories', 'Freezer meal inventory', 'Category & location sheets', 'Rotation checklist', 'Low-stock list & restock priorities', 'Shopping list', 'Bulk purchase comparison', 'Waste log & monthly review',
                   'Printable labels', 'Spreadsheet with auto status & search', 'Auto-generated shopping list', 'Google Sheets–ready copy'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Inventory', max_rows=14, max_cols=12, start_row=4, title='Pantry_Inventory.xlsx', col_w=[130, 120, 60, 34, 50, 34, 40, 70, 80, 44, 60, 52]),
                  labels={pg('category organization'): 'Categories', pg('Pantry inventory (1'): 'Pantry inventory', pg('Freezer inventory (1'): 'Freezer inventory', pg('rotation'): 'Rotation checklist', pg('Low-stock'): 'Low-stock list',
                          pg('Shopping list'): 'Shopping list', pg('Bulk purchase'): 'Bulk comparison', pg('labels — how') + 1: 'Pantry labels', pg('labels — how') + 4: 'Date labels',
                          'use_head': 'Know what you have', 'use_sub': 'Inventories, alerts and a shopping list that builds itself.',
                          'files': [('PDF', 'Organization kit + labels — Letter & A4'), ('PDF', 'Fillable kit'), ('DOCX', 'Editable kit'), ('XLSX', 'Inventory spreadsheet + Google Sheets copy')]})
    pv.build()
    finish(P, 'A complete kitchen stock system: printable pantry, fridge and freezer kit with labels, plus a formula-tested inventory spreadsheet (blank, sample and Google Sheets–ready).',
           '1. Open the Quick-Start Guide.\n2. Open `SPREADSHEETS/Pantry_Inventory_SAMPLE.xlsx` to see it in action, then use the BLANK copy.\n3. Print the kit and labels from `PDF/`.', SALES, compat=COMPAT,
           extra='Google Sheets: `Pantry_Inventory_GOOGLE_SHEETS_READY.xlsx` omits charts so nothing changes on import; all formulas use functions documented as supported by Google Sheets. It was formula-tested in LibreOffice, not inside Google Sheets itself. Dates: the spreadsheet only calculates days from the dates you enter — always follow the label and local food-safety guidance.')


if __name__ == '__main__':
    build()
