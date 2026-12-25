from products.common import *
import datetime as dt
from openpyxl.utils import get_column_letter as CL

T = Theme(head='Sora', body='Inter', paper='#FFFFFF', ink='#1C2733', muted='#5F6B78', accent='#1F6F6B', accent2='#E07A4F',
          soft='#E9F3F2', line='#D7E3E2', header='left', cb='square', head_weight=600, radius='8px', head_track='-0.02em', body_size='9.5pt')
P = Product(14, '14_DEBT_PAYOFF_PROGRESS_SYSTEM', 'The Debt Payoff Progress System',
            'Organize every debt, compare snowball and avalanche, and watch your balances fall — workbook plus calculator spreadsheet.', T, '$12', 'Personal Finance')

ND = 10
MONTHS = 360
SAMPLE = [('Credit card A', 'Credit card', 3200, 0.229, 95), ('Store card', 'Store card', 850, 0.279, 30), ('Car loan', 'Car loan', 7400, 0.069, 210), ('Personal loan', 'Personal loan', 4100, 0.115, 140), ('Family loan', 'Other', 600, 0.0, 50)]
EXTRA = 200
DISCLAIMER = 'This product helps you organize and estimate. It is not financial advice, and every payoff date it shows is an estimate based on the figures and assumptions you enter — not a guarantee. For advice on your situation, contact a qualified adviser or a reputable free debt advice service in your country.'


def thermos(n=8):
    cols = ''.join('<div class="th-col"><div class="th-cells">' + '<div class="th-c"></div>' * 20 + '</div><div class="th-lab" data-field="text"></div></div>' for _ in range(n))
    return f'<div class="th">{cols}</div>'


def timeline():
    head = '<div class="tl-r tl-h"><div class="tl-n">Debt</div>' + ''.join(f'<div class="tl-y" style="grid-column:span 12">Year {y}</div>' for y in range(1, 6)) + '</div>'
    rows = ''.join('<div class="tl-r"><div class="tl-n" data-field="text"></div>' + ''.join(f'<div class="tl-c{" q" if m % 12 == 0 else ""}"></div>' for m in range(60)) + '</div>' for _ in range(10))
    return f'<div class="tl">{head}{rows}</div>'


def hundred():
    return '<div class="hd100">' + ''.join(f'<div class="hc"><span>{i}</span></div>' for i in range(1, 101)) + '</div>'


def certificate():
    return '''<div class="cert"><div class="cert-in">
<div class="cert-k">Certificate of Progress</div>
<div class="cert-t">Debt-Free<br>Milestone</div>
<div class="cert-s">This certifies that</div><div class="cert-line" data-field="text"></div>
<div class="cert-s">has paid off</div><div class="cert-line" data-field="text"></div>
<div class="cert-row"><div><div class="cert-line sm" data-field="text"></div><div class="cert-cap">Total paid off</div></div><div><div class="cert-line sm" data-field="text"></div><div class="cert-cap">Date</div></div></div>
<div class="cert-q">Every payment counted.</div>
<div class="cert-row"><div><div class="cert-line sm" data-field="text"></div><div class="cert-cap">Signed</div></div><div><div class="cert-line sm" data-field="text"></div><div class="cert-cap">Celebrated by</div></div></div>
</div></div>'''


CSS = '''.raw:has(.tl){display:flex;flex-direction:column;min-height:0}.tl{flex:1;display:flex;flex-direction:column;gap:6px}.tl-r{flex:1;display:grid;grid-template-columns:1.3in repeat(60,1fr);gap:1px;align-items:stretch}
.tl-h{flex:0 0 18px}.tl-y{font-size:7pt;font-weight:700;color:var(--accent);text-align:center;border-bottom:2px solid var(--accent)}.tl-n{border-bottom:1px solid var(--line);margin-right:6px;font-size:7pt;font-weight:700;color:var(--muted)}
.tl-c{border:1px solid #D2E2E0;border-radius:2px}.tl-c.q{margin-left:3px}
.raw:has(.th),.raw:has(.hd100){display:flex;flex-direction:column;min-height:0}
.th{flex:1;display:grid;grid-template-columns:repeat(8,1fr);gap:10px;min-height:0}.th-col{display:flex;flex-direction:column;align-items:center}
.th-cells{flex:1;width:62%;display:grid;grid-template-rows:repeat(20,1fr);gap:2px;border:2px solid var(--accent);border-radius:14px 14px 6px 6px;padding:4px}
.th-c{border:1px solid #CFE0DE;border-radius:3px}.th-cells .th-c:nth-child(5n+1){border-top:2px solid #8FB9B5}.th-lab{width:100%;height:20px;border-bottom:1px solid var(--line);margin-top:6px}
.hd100{flex:1;display:grid;grid-template-columns:repeat(10,1fr);grid-template-rows:repeat(10,1fr);gap:4px}.hc{border:1.5px solid #C8DCDA;border-radius:6px;display:flex;align-items:flex-start;justify-content:flex-end;padding:3px 5px}
.hc span{font-size:7pt;color:#9AB2AF;font-weight:600}
.cert{position:absolute;inset:0.45in;border:3px solid var(--accent);border-radius:18px;padding:10px}.cert-in{height:100%;border:1px solid var(--accent2);border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;padding:0 0.6in;
background:radial-gradient(circle at 50% 0%,#F3F9F8,#FFFFFF 60%)}
.cert-k{font-size:10pt;letter-spacing:.3em;text-transform:uppercase;color:var(--accent2);font-weight:700}.cert-t{font-family:var(--head);font-size:44pt;line-height:1;color:var(--accent);font-weight:700;margin:10px 0 14px}
.cert-s{font-size:12pt;color:var(--muted)}.cert-line{width:80%;border-bottom:1.5px solid var(--ink);height:34px}.cert-line.sm{width:100%;height:30px}.cert-row{width:85%;display:grid;grid-template-columns:1fr 1fr;gap:0.5in;margin-top:14px}
.cert-cap{font-size:8pt;letter-spacing:.15em;text-transform:uppercase;color:var(--muted);margin-top:4px}.cert-q{font-family:var(--head);font-size:14pt;color:var(--accent2);margin-top:10px}'''


def workbook():
    d = Doc(P.info, 'Debt Payoff Workbook', Theme(**{**T.__dict__, 'extra_css': CSS}), short='Debt Payoff Progress System')
    d.cover('Debt Payoff *Progress* System', 'Debt inventory, creditor register, snowball and avalanche planners, extra-payment calculator, payment log, progress charts, milestones and a debt-free certificate.',
            photo='fin5', style='split', kicker='Debt Organization Workbook', badge='Workbook + calculator', note='Organize · Plan · Pay · Celebrate')
    d.page('How to use this workbook', [
        Lead('Debt feels lighter when it is organized. This workbook helps you list every debt, choose a repayment order, track every payment and see your progress.'),
        Steps([('List your debts', 'Complete the debt inventory and creditor register using your latest statements.'), ('Record starting balances', 'Write the date and balance of each debt — your starting line.'),
               ('Choose a method', 'Compare snowball (smallest balance first) and avalanche (highest interest first). Both pay all minimums every month.'), ('Add any extra', 'Decide on a fixed extra amount you can pay each month, if any.'),
               ('Track payments', 'Log every payment and update balances from your statements.'), ('Colour in your progress', 'Use the progress charts, milestone tracker and — at the end — the certificate.')]),
        Callout(DISCLAIMER, 'Important'),
    ], kicker='Start here')
    d.page('Snowball or avalanche? How the methods work', [
        Cols([Box('Debt snowball', [Prose('Pay minimums on every debt. Put any extra money on the debt with the **smallest balance**. When it is paid off, roll its payment onto the next smallest.'),
                                    Checklist(['Quick early wins', 'Fewer accounts sooner', 'Good if motivation matters most'], compact=True)], tone='soft')],
             [Box('Debt avalanche', [Prose('Pay minimums on every debt. Put any extra money on the debt with the **highest interest rate**. When it is paid off, roll its payment onto the next highest rate.'),
                                     Checklist(['Usually less total interest', 'Can take longer to see the first payoff', 'Good if total cost matters most'], compact=True)], tone='soft')]),
        Box('The rollover — why both methods speed up', [Prose('Your total monthly debt payment stays the same. As each debt is cleared, its minimum payment is added to the payment on the next target debt, so the amount going to the target grows over time.')]),
        Table([('Assumption used in the calculations', 3.2), ('What it means for you', 2.8)], rows=0, first_col_bold=True, rowh='0.42in',
              data=[['Interest is charged monthly at the annual rate ÷ 12', 'Real lenders may calculate daily or differently'], ['Rates and minimum payments stay the same', 'Update the figures if your lender changes them'],
                    ['No new borrowing or fees', 'New charges will lengthen the timeline'], ['Payments are made in full every month', 'Missed payments change the results']]),
        Callout('Either method works when you stick with it. Choose the one you will keep doing.', 'Bottom line'),
    ], kicker='Start here')
    d.toc()
    d.divider('Organize', 'Every debt, every creditor, every starting balance.', photo='fin6')
    d.page('Debt inventory worksheet', [
        Prose('List every debt from your latest statements. Include interest rates and minimum payments — they drive every calculation.'),
        Table([('#', 0.3), ('Debt name', 1.3), ('Type', 0.8), ('Balance', 0.7), ('Interest rate (APR %)', 0.7), ('Minimum payment', 0.7), ('Due day', 0.5), ('Promo rate ends', 0.7)], rows=0, rowh='0.4in', data=[[str(n), '', '', '', '', '', '', ''] for n in range(1, 13)]),
        Fields(['Total balance', 'Total minimum payments', 'Extra I can pay each month', 'Total monthly debt payment'], cols=2),
    ])
    d.page('Creditor information register', [
        Prose('Contact details for each lender. Record only the last 4 digits of any account number — never full numbers, PINs or passwords.'),
        *[Box(f'Creditor {n}', [Fields(['Lender', 'Account (last 4)', 'Phone', 'Website / app', 'Payment method', 'Notes'], cols=3)]) for n in range(1, 6)],
    ])
    d.page('Creditor information register (continued)', [*[Box(f'Creditor {n}', [Fields(['Lender', 'Account (last 4)', 'Phone', 'Website / app', 'Payment method', 'Notes'], cols=3)]) for n in range(6, 11)],
                                                          Lines(2, 'Notes', fill=True)])
    d.page('Starting balance tracker', [
        Fields(['Start date', 'Total starting balance'], cols=2),
        Table([('Debt', 1.6), ('Starting balance', 0.9), ('Date', 0.7), ('25% paid at', 0.8), ('50% paid at', 0.8), ('75% paid at', 0.8), ('Paid off', 0.7)], rows=0, rowh='0.42in', data=[[''] * 7 for _ in range(10)] + [['Total', '', '', '', '', '', '']]),
        Callout('25% paid at = starting balance × 0.75 (the balance when a quarter is paid). 50% = × 0.5. 75% = × 0.25. Tick off each milestone as you reach it.', 'Milestone balances', kind='example'),
    ])
    d.page('Interest rate & minimum payment record', [
        Prose('Rates and minimums change — promotional rates end, minimums fall as balances drop. Record every change so your plan stays accurate.'),
        Table([('Date', 0.7), ('Debt', 1.4), ('Old rate %', 0.6), ('New rate %', 0.6), ('Old minimum', 0.7), ('New minimum', 0.7), ('Reason / notes', 1.6)], rows=18, fill=True),
    ])
    d.divider('Plan', 'Snowball, avalanche, extra payments and your estimated timeline.', photo='fin3')
    for nm, key, note in [('Snowball repayment planner', 'Smallest balance first', 'List debts from smallest to largest balance. Ignore interest rates for ordering.'),
                          ('Avalanche repayment planner', 'Highest interest rate first', 'List debts from highest to lowest interest rate. Ignore balances for ordering.')]:
        d.page(nm, [
            Prose(f'**Order: {key}.** {note}'),
            Table([('Order', 0.5), ('Debt', 1.4), ('Balance', 0.8), ('Rate %', 0.6), ('Minimum', 0.7), ('Payment when it becomes the target (minimum + rollover)', 1.7), ('Est. payoff', 0.7)], rows=0, rowh='0.42in', data=[[str(n), '', '', '', '', '', ''] for n in range(1, 11)]),
            Box('Rollover worksheet', [Table([('', 1.6), ('Amount', 0.9)], rows=0, first_col_bold=True, rowh='0.3in', data=[['Total minimum payments', ''], ['+ Extra each month', ''], ['= Total monthly debt payment (keep this the same)', ''], ['Target debt gets: total − other minimums', '']])], tone='soft'),
            Lines(3, 'Notes — promo rates ending, payments that might change', fill=True),
        ])
    d.page('Side-by-side repayment method comparison', [
        Prose('Copy the results from the spreadsheet\'s Compare sheet (or your own estimates). All figures are estimates based on your inputs.'),
        Table([('', 2.2), ('Snowball', 1.2), ('Avalanche', 1.2), ('Minimum payments only', 1.4)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[q, '', '', ''] for q in ['Monthly payment used', 'First debt paid off (month)', 'Estimated months to debt-free', 'Estimated total interest', 'Estimated total paid', 'Order of payoff']]),
        Cols([Box('Which suits us?', [Checklist(['We want quick wins → snowball', 'We want lowest total cost → avalanche', 'Results are close → choose either', 'We will review the plan every month'], compact=True)])],
             [Box('Our choice & why', [Lines(5)])]),
        Box('Start date & commitment', [Fields(['Method chosen', 'Start month', 'Total monthly debt payment', 'Review day each month'], cols=2)], tone='soft'),
        Lines(4, 'Notes', fill=True),
    ])
    d.page('Extra payment calculator worksheet', [
        Callout('Monthly interest ≈ balance × (rate ÷ 100) ÷ 12. Any payment above this reduces the balance. The spreadsheet calculates exact months and interest for you — this page helps you estimate on paper.', 'How it works', kind='example'),
        Table([('Debt', 1.3), ('Balance', 0.7), ('Rate %', 0.6), ('Monthly interest (approx.)', 0.9), ('Current payment', 0.8), ('+ Extra', 0.6), ('New payment', 0.7), ('Est. months', 0.6)], rows=10, rowh='0.42in'),
        Callout('Example: 3,200 at 22.9% → 3,200 × 0.229 ÷ 12 ≈ 61 interest in the first month. A 95 payment reduces the balance by about 34; a 195 payment reduces it by about 134.', 'Example', kind='example'),
        Lines(3, 'Where the extra money will come from', fill=True),
    ])
    d.page('Estimated payoff timeline', [
        Prose('Shade each debt\'s bar up to its estimated payoff month (from your planner or the spreadsheet). Months are counted from your start date.'),
        Raw(timeline(), fill=True, docx_text=lambda w: w.table(['Debt', 'Estimated payoff month'], [['', ''] for _ in range(10)])),
        Fields(['Start date', 'Estimated debt-free month (estimate only)'], cols=2),
        Callout('Each box is one month. Timelines are estimates and will change if rates, payments or balances change.', 'Note'),
    ])
    d.divider('Track & Celebrate', 'Payments, progress, milestones — and the finish line.', photo='fin4')
    for i in range(3):
        d.page(f'Payment history log ({i + 1}/3)', [
            Table([('Date', 0.6), ('Debt', 1.3), ('Payment', 0.7), ('Extra?', 0.5), ('Balance after (statement)', 1.0), ('Confirmation / notes', 1.6)], rows=24, fill=True),
        ], kicker='Track')
    d.page('Debt reduction progress chart — each debt', [
        Prose('Write a debt name under each bar. Each bar has 20 segments — each segment is 5% of that debt\'s starting balance. Colour in a segment for every 5% paid off.'),
        Raw(thermos(), fill=True, docx_text=lambda w: w.para('Colour-in progress bars: use the PDF version of this page.')),
    ], kicker='Track')
    d.page('Total debt progress — 100 squares', [
        Fields(['Total starting balance', 'Each square = 1% =', 'Start date'], cols=3),
        Raw(hundred(), fill=True, docx_text=lambda w: w.para('100-square progress chart: use the PDF version of this page.')),
        Prose('Colour in one square for every 1% of your total starting debt that you pay off.'),
    ], kicker='Track')
    for i in range(2):
        d.page(f'Monthly debt review ({i + 1}/2)', [
            Fields(['Month', 'Total paid this month', 'Total balance now', 'Change since last month'], cols=2),
            Table([('Debt', 1.6), ('Balance last month', 0.9), ('Paid', 0.7), ('Interest charged', 0.8), ('Balance now', 0.8), ('On plan?', 0.6)], rows=0, rowh='0.36in', check_cols={5}, data=[[''] * 6 for _ in range(8)]),
            Cols([Box('What went well', [Lines(3)])], [Box('What got in the way', [Lines(3)])]),
            Lines(2, 'Plan for next month', fill=True),
        ], kicker='Track')
    d.page('Debt milestone tracker', [
        Table([('Milestone', 2.2), ('Target date (estimate)', 0.9), ('Reached on', 0.8), ('How we celebrated (low-cost!)', 2.1)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[m, '', '', ''] for m in ['Listed every debt', 'First month of the plan completed', 'First extra payment made', 'First debt paid off', '10% of total debt paid', '25% of total debt paid', 'Second debt paid off',
                                               '50% of total debt paid', '75% of total debt paid', 'Last debt paid off — debt-free!', '', '']]),
    ], kicker='Celebrate')
    d.page('Financial motivation worksheet', [
        Cols([Box('Why I am doing this', [Lines(5)])], [Box('What being debt-free will let us do', [Lines(5)])]),
        Cols([Box('What might get in the way', [Lines(4)])], [Box('What I will do when it gets hard', [Lines(4)])]),
        Box('People who support me', [Lines(2)]),
        Fields(['My debt-free date (estimate)', 'Signature'], cols=2),
    ], kicker='Celebrate')
    d.custom(certificate(), cls='nofoot', docx_text=lambda w: (w.heading('Debt-Free Milestone — Certificate of Progress', 2), w.para('This certifies that ______ has paid off ______.'), w.para('Total paid off: ______   Date: ______'), w.para('Every payment counted.')))
    d.page('Completed example — debt inventory & plan', [
        Callout('Illustrative figures — the same sample used in the spreadsheet.', 'Example', kind='example'),
        Table([('Debt', 1.3), ('Balance', 0.7), ('APR %', 0.6), ('Minimum', 0.7), ('Snowball order', 0.8), ('Avalanche order', 0.8)], rows=0, rowh='0.32in', example=True,
              data=[['Credit card A', '3,200', '22.9', '95', '3', '2'], ['Store card', '850', '27.9', '30', '2', '1'], ['Car loan', '7,400', '6.9', '210', '5', '4'], ['Personal loan', '4,100', '11.5', '140', '4', '3'], ['Family loan', '600', '0.0', '50', '1', '5']]),
        Table([('', 2.2), ('Amount', 1.0)], rows=0, rowh='0.3in', example=True, first_col_bold=True, data=[['Total minimum payments', '525'], ['+ Extra each month', '200'], ['= Total monthly debt payment', '725']]),
        Callout('Snowball: 725 a month — the family loan gets 50 + 200 = 250 until cleared, then 300 rolls to the store card, and so on. Avalanche: the store card (27.9%) is first. See the spreadsheet\'s Compare sheet for the estimated months and interest of each.', 'Reading the example', kind='example'),
        Lines(3, 'Notes', fill=True),
    ], kicker='Example')
    return d


# ---------------- spreadsheet -----------------
def simulate(debts, extra, method):
    """Python reference of the spreadsheet algorithm."""
    act = [(i, d) for i, d in enumerate(debts) if d[2] > 0]
    if method == 'snowball':
        order = sorted(act, key=lambda t: (t[1][2], t[0]))
    elif method == 'avalanche':
        order = sorted(act, key=lambda t: (-t[1][3], t[0]))
    else:
        order = act
    bal = [d[2] for _, d in order]
    budget = sum(d[4] for _, d in order) + (extra if method != 'minimum' else 0)
    tot_int, payoff, m = 0.0, {}, 0
    while sum(bal) > 0.005 and m < MONTHS:
        m += 1
        bi = [b * (1 + d[3] / 12) for b, (_, d) in zip(bal, order)]
        tot_int += sum(bi) - sum(bal)
        mins = [min(d[4], x) for x, (_, d) in zip(bi, order)]
        pool = max(0, budget - sum(mins))
        used = 0
        new = []
        for x, mn in zip(bi, mins):
            ex = min(x - mn, pool - used) if method != 'minimum' else 0
            ex = max(ex, 0); used += ex
            new.append(x - mn - ex)
        for k, (b0, b1) in enumerate(zip(bal, new)):
            if b0 > 0.005 and b1 <= 0.005:
                payoff[order[k][1][0]] = m
        bal = [max(b, 0) for b in new]
    return m, round(tot_int, 2), payoff, budget


def spreadsheet(sample, path):
    today = dt.date.today()
    x = XL(accent='#1F6F6B', soft='#E9F3F2', ink='#1C2733', accent2='#E07A4F')
    x.instructions('Debt Payoff Calculator', 'List your debts, add any extra monthly amount, and compare snowball and avalanche estimates side by side. Log payments to track real progress.', [
        ('Start here', ['1. Debts: enter up to 10 debts — name, type, current balance, interest rate (APR %) and minimum payment. Set the start date and any extra monthly payment at the top.',
                        '2. Compare: estimated months to debt-free, total interest and payoff month of each debt for Snowball, Avalanche and Minimum-payments-only.',
                        '3. Snowball and Avalanche: the month-by-month projections (balances fall as payments roll over).', '4. Extra Payment: test how a different payment changes one debt.',
                        '5. Payments: log every payment and the balance shown on your statement. The Dashboard shows real progress from these balances.']),
        ('Assumptions & calculation notes', ['• Interest is added monthly at APR ÷ 12 on the balance at the start of the month; then payments are applied.', '• Interest rates and minimum payments stay as entered. No new borrowing, fees or missed payments.',
                                             '• Total monthly payment = all minimums + extra, and stays the same. When a debt is paid off, its payment rolls to the next debt in the chosen order.',
                                             '• Snowball order: smallest balance first. Avalanche order: highest APR first. Ties: the debt listed first.', '• Projection runs up to 360 months. If payments do not cover interest, the debt will not clear — shown as "Not within 30 years".',
                                             '• Real lenders may calculate interest daily, change minimums or apply payments differently, so actual results will differ.']),
        ('Important', [DISCLAIMER]),
        ('Compatibility', ['Excel 2016+ / Microsoft 365, tested in LibreOffice Calc. Functions: SUM, MIN, MAX, INDEX, MATCH, COUNTIF, NPER, IFERROR, EDATE, LOOKUP. Google Sheets supports these functions; check charts after import.'])])
    # Debts
    Dt = x.sheet('Debts', 'Debt Inventory', 'Yellow cells are yours. Enter balances from your latest statements.', widths=[5, 24, 16, 14, 12, 14, 4, 14, 14, 12, 12])
    Dt['B4'] = 'Start date'; Dt['C4'] = (dt.date(today.year - (1 if today.month <= 3 else 0), (today.month - 4) % 12 + 1, 1)) if sample else None
    Dt['B5'] = 'Extra payment each month'; Dt['C5'] = EXTRA if sample else 0
    Dt['B6'] = 'Currency symbol'; Dt['C6'] = '$'
    x.grid(Dt, 4, 6, 2, 3, inputs={3}, fmt={3: '#,##0.00'})
    Dt['C4'].number_format = 'dd mmm yyyy'
    x.headers(Dt, 8, ['#', 'Debt name', 'Type', 'Balance', 'APR %', 'Minimum payment', '', 'Snowball key', 'Avalanche key', 'Snowball rank', 'Avalanche rank'])
    for i in range(ND):
        r = 9 + i
        Dt.cell(row=r, column=1, value=i + 1)
        if sample and i < len(SAMPLE):
            nm, ty, b, apr, mn = SAMPLE[i]
            for c, v in zip(range(2, 7), [nm, ty, b, apr, mn]):
                Dt.cell(row=r, column=c, value=v)
        Dt.cell(row=r, column=8, value=f'=IF(N(D{r})>0,D{r}+ROW()/1000000,1E+15)')
        Dt.cell(row=r, column=9, value=f'=IF(N(D{r})>0,-E{r}+ROW()/1000000,1E+15)')
        Dt.cell(row=r, column=10, value=f'=COUNTIF($H$9:$H${8+ND},"<"&H{r})+1')
        Dt.cell(row=r, column=11, value=f'=COUNTIF($I$9:$I${8+ND},"<"&I{r})+1')
    x.grid(Dt, 9, 8 + ND, 1, 11, inputs={2, 3, 4, 5, 6}, fmt={4: '#,##0.00', 5: '0.00%', 6: '#,##0.00', 8: '0.000', 9: '0.000'})
    for c in 'HIJK':
        Dt.column_dimensions[c].hidden = True
    Dt.cell(row=9 + ND, column=2, value='TOTAL'); Dt.cell(row=9 + ND, column=4, value=f'=SUM(D9:D{8+ND})'); Dt.cell(row=9 + ND, column=6, value=f'=SUM(F9:F{8+ND})')
    Dt.cell(row=10 + ND, column=2, value='Total monthly payment (minimums + extra)'); Dt.cell(row=10 + ND, column=6, value=f'=F{9+ND}+C5')
    x.grid(Dt, 9 + ND, 10 + ND, 2, 6, fmt={4: '#,##0.00', 6: '#,##0.00'})
    x.dv_num(Dt, f'D9:D{8+ND}', 0); x.dv_num(Dt, f'E9:E{8+ND}', 0, 1); x.dv_num(Dt, f'F9:F{8+ND}', 0); x.dv_date(Dt, 'C4')
    x.dv_list(Dt, f'C9:C{8+ND}', ['Credit card', 'Store card', 'Personal loan', 'Car loan', 'Student loan', 'Overdraft', 'Medical', 'Buy now pay later', 'Mortgage', 'Other'])
    x.cf(Dt, f'F9:F{8+ND}', f'AND(N(D9)>0,N(F9)<=D9*E9/12)', 'FDE2DC', 'B5422B', bold=True)
    Dt['B22'] = 'APR: type 22.9% (or 0.229). Red minimum = it does not cover the monthly interest, so that debt will not clear on minimums alone.'
    # schedule sheets
    sch = {}
    for method, rankcol, title in [('Snowball', 'J', 'Snowball Projection'), ('Avalanche', 'K', 'Avalanche Projection'), ('Minimum', None, 'Minimum Payments Only')]:
        Sx = x.sheet(method if method != 'Minimum' else 'Minimum Only', title, 'Calculated — no inputs. Each block: balance after interest, minimum, extra, end balance.', widths=[8, 12, 12, 12] + [11] * (4 * ND))
        Sx.sheet_properties.tabColor = 'A0A0A0'
        # header rows: slot debt mapping
        Sx['A4'] = 'Slot'; Sx['A5'] = 'Debt row'; Sx['A6'] = 'Debt'; Sx['A7'] = 'APR'; Sx['A8'] = 'Minimum'; Sx['A9'] = 'Start balance'
        for k in range(ND):
            c0 = 5 + 4 * k
            C0 = CL(c0)
            Sx.cell(row=4, column=c0, value=k + 1)
            if rankcol:
                Sx.cell(row=5, column=c0, value=f'=IFERROR(MATCH({k+1},Debts!${rankcol}$9:${rankcol}${8+ND},0),"")')
            else:
                Sx.cell(row=5, column=c0, value=k + 1)
            for rr, col in [(6, 'B'), (7, 'E'), (8, 'F'), (9, 'D')]:
                Sx.cell(row=rr, column=c0, value=f'=IF({C0}$5="","",IF(N(INDEX(Debts!$D$9:$D${8+ND},{C0}$5))<=0,IF({rr}=6,"",0),' + (f'INDEX(Debts!${col}$9:${col}${8+ND},{C0}$5)' if rr == 6 else f'N(INDEX(Debts!${col}$9:${col}${8+ND},{C0}$5))') + '))')
            for j, lab in enumerate(['After interest', 'Minimum', 'Extra', 'End balance']):
                Sx.cell(row=11, column=c0 + j, value=f'=IF({C0}$6="","",{C0}$6&" — {lab}")' if j == 0 else lab)
        Sx['A11'] = 'Month'; Sx['B11'] = 'Date'; Sx['C11'] = 'Extra pool'; Sx['D11'] = 'Total balance'
        budget = f'(Debts!$F${9+ND}+Debts!$C$5)' if method != 'Minimum' else f'Debts!$F${9+ND}'
        R0 = 12
        Sx.cell(row=R0, column=1, value=0); Sx.cell(row=R0, column=2, value='=Debts!$C$4')
        for k in range(ND):
            c0 = 5 + 4 * k
            Sx.cell(row=R0, column=c0 + 3, value=f'=N({CL(c0)}$9)')
        Sx.cell(row=R0, column=4, value='=' + '+'.join(f'{CL(5 + 4 * k + 3)}{R0}' for k in range(ND)))
        for m in range(1, MONTHS + 1):
            r = R0 + m
            Sx.cell(row=r, column=1, value=m)
            Sx.cell(row=r, column=2, value=f'=IF(Debts!$C$4="","",EDATE(Debts!$C$4,A{r}))')
            mins = []
            for k in range(ND):
                c0 = 5 + 4 * k
                A_, M_, E_, B_ = (CL(c0 + j) for j in range(4))
                Sx[f'{A_}{r}'] = f'={B_}{r-1}*(1+N({A_}$7)/12)'
                Sx[f'{M_}{r}'] = f'=MIN(N({A_}$8),{A_}{r})'
                mins.append(f'{M_}{r}')
                if method == 'Minimum':
                    Sx[f'{E_}{r}'] = 0
                else:
                    prev = '+'.join(f'{CL(5 + 4 * j + 2)}{r}' for j in range(k)) or '0'
                    Sx[f'{E_}{r}'] = f'=MAX(0,MIN({A_}{r}-{M_}{r},$C{r}-({prev})))'
                Sx[f'{B_}{r}'] = f'=IF({A_}{r}-{M_}{r}-{E_}{r}<0.005,0,{A_}{r}-{M_}{r}-{E_}{r})'
            Sx.cell(row=r, column=3, value=f'=MAX(0,{budget}-SUM({",".join(mins)}))')
            Sx.cell(row=r, column=4, value='=' + '+'.join(f'{CL(5 + 4 * k + 3)}{r}' for k in range(ND)))
        last = R0 + MONTHS
        x.grid(Sx, 4, 9, 5, 4 + 4 * ND, fmt={})
        for k in range(ND):
            c0 = 5 + 4 * k
            Sx.cell(row=7, column=c0).number_format = '0.00%'
            for rr in (8, 9):
                Sx.cell(row=rr, column=c0).number_format = '#,##0.00'
        x.headers(Sx, 11, [Sx.cell(row=11, column=c).value for c in range(1, 5 + 4 * ND)])
        x.grid(Sx, R0, last, 1, 4 + 4 * ND, fmt={**{2: 'mmm yyyy', 3: '#,##0.00', 4: '#,##0.00'}, **{c: '#,##0.00' for c in range(5, 5 + 4 * ND)}})
        Sx.freeze_panes = 'E12'
        sch[method] = (Sx.title, R0, last)
    # Compare
    Cp = x.sheet('Compare', 'Repayment Method Comparison', 'Estimates only — based on your inputs and the assumptions on the Start Here sheet.', widths=[34, 18, 18, 22, 4, 26, 14, 14, 14])
    x.headers(Cp, 4, ['', 'Snowball', 'Avalanche', 'Minimum payments only'])
    rows = ['Monthly payment used', 'Estimated months to debt-free', 'Estimated debt-free month', 'Estimated total interest', 'Estimated total paid', 'Interest difference vs minimum only']
    for i, lab in enumerate(rows):
        Cp.cell(row=5 + i, column=1, value=lab)
    for j, method in enumerate(['Snowball', 'Avalanche', 'Minimum']):
        col = CL(2 + j)
        sn, R0, last = sch[method]
        q = f"'{sn}'"
        Cp[f'{col}5'] = f'=Debts!$F${9+ND}' + ('+Debts!$C$5' if method != 'Minimum' else '')
        Cp[f'{col}6'] = f'=IF(Debts!$D${9+ND}<=0,0,IFERROR(INDEX({q}!$A${R0+1}:$A${last},MATCH(0,{q}!$D${R0+1}:$D${last},0)),"Not within 30 years"))'
        Cp[f'{col}7'] = f'=IF(ISNUMBER({col}6),IF(Debts!$C$4="","(set start date)",EDATE(Debts!$C$4,{col}6)),"—")'
        ints = '+'.join(f'SUM({q}!{CL(5 + 4 * k)}{R0+1}:{CL(5 + 4 * k)}{last})-SUM({q}!{CL(5 + 4 * k + 3)}{R0}:{CL(5 + 4 * k + 3)}{last-1})' for k in range(ND))
        Cp[f'{col}8'] = f'=IF(ISNUMBER({col}6),{ints},"—")'
        Cp[f'{col}9'] = f'=IF(ISNUMBER({col}8),Debts!$D${9+ND}+{col}8,"—")'
        Cp[f'{col}10'] = f'=IF(AND(ISNUMBER({col}8),ISNUMBER($D$8)),$D$8-{col}8,"—")'
    x.grid(Cp, 5, 10, 1, 4, fmt={2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00'})
    for c in 'BCD':
        Cp[f'{c}6'].number_format = '0'; Cp[f'{c}7'].number_format = 'mmm yyyy'
    Cp['A12'] = '=IF(AND(ISNUMBER(B8),ISNUMBER(C8)),IF(C8<B8,"Avalanche is estimated to cost "&TEXT(B8-C8,"#,##0.00")&" less in interest; snowball clears its first debt in month "&B17&" vs month "&C17&".",IF(B8<C8,"Snowball is estimated to cost less in interest with these figures.","Both methods are estimated to cost the same in interest.")),"")'
    x.section(Cp, 'A14', 'Estimated payoff month of each debt')
    x.headers(Cp, 15, ['Debt', 'Snowball', 'Avalanche', 'Minimum only'])
    for i in range(ND):
        r = 16 + i
        Cp.cell(row=r, column=1, value=f'=IF(N(Debts!D{9+i})>0,Debts!B{9+i},"")')
        for j, method in enumerate(['Snowball', 'Avalanche', 'Minimum']):
            sn, R0, last = sch[method]
            q = f"'{sn}'"
            slot = f'MATCH({i+1},{q}!$E$5:${CL(4+4*ND)}$5,0)'
            endcol = f'INDEX({q}!$E${R0}:${CL(4+4*ND)}${last},0,{slot}+3)'
            Cp.cell(row=r, column=2 + j, value=f'=IF($A{r}="","",IFERROR(MATCH(0,INDEX({q}!$E${R0+1}:${CL(4+4*ND)}${last},0,{slot}+3),0),"—"))')
    x.grid(Cp, 16, 15 + ND, 1, 4)
    Cp['A28'] = 'First debt cleared (month)'
    Cp['B28'] = '=IFERROR(MIN(B16:B25),"—")'; Cp['C28'] = '=IFERROR(MIN(C16:C25),"—")'; Cp['D28'] = '=IFERROR(MIN(D16:D25),"—")'
    x.grid(Cp, 28, 28, 1, 4)
    Cp['A12'] = '=IF(AND(ISNUMBER(B8),ISNUMBER(C8)),IF(C8<B8,"With these figures, avalanche is estimated to cost "&TEXT(B8-C8,"#,##0.00")&" less in interest. Snowball clears its first debt in month "&B28&" (avalanche: month "&C28&").",IF(B8<C8,"With these figures, snowball is estimated to cost less in interest.","With these figures, both methods are estimated to cost the same in interest.")),"")'
    # balance chart data
    x.section(Cp, 'F4', 'Projected total balance (every 3 months)')
    x.headers(Cp, 5, ['Month', 'Snowball', 'Avalanche', 'Minimum only'], col=6)
    for k in range(41):
        r = 6 + k
        Cp.cell(row=r, column=6, value=k * 3)
        for j, method in enumerate(['Snowball', 'Avalanche', 'Minimum']):
            sn, R0, last = sch[method]
            Cp.cell(row=r, column=7 + j, value=f"=INDEX('{sn}'!$D${R0}:$D${last},F{r}+1)")
    x.grid(Cp, 6, 46, 6, 9, fmt={7: '#,##0', 8: '#,##0', 9: '#,##0'})
    x.chart(Cp, 'line', 'A31', Reference(Cp, min_col=7, max_col=9, min_row=5, max_row=46), Reference(Cp, min_col=6, min_row=6, max_row=46), 'Projected total balance (estimate)', w=18, hgt=8)
    # Extra payment calculator
    Ex = x.sheet('Extra Payment', 'Extra Payment Calculator', 'Test one debt: how does a different monthly payment change the estimate?', widths=[36, 18, 4, 36, 18])
    labels = [('Balance', 3200 if sample else None), ('APR %', 0.229 if sample else None), ('Current monthly payment', 95 if sample else None), ('Extra per month', 100 if sample else None)]
    for i, (lab, v) in enumerate(labels):
        Ex.cell(row=5 + i, column=1, value=lab); Ex.cell(row=5 + i, column=2, value=v)
    x.grid(Ex, 5, 8, 1, 2, inputs={2}, fmt={2: '#,##0.00'})
    Ex['B6'].number_format = '0.00%'
    calc = [('Monthly interest now (approx.)', '=IF(B5="","",B5*B6/12)'),
            ('Months at current payment', '=IF(OR(B5="",B7=""),"",IF(B7<=B5*B6/12,"Payment does not cover interest",IF(B6=0,ROUNDUP(B5/B7,0),ROUNDUP(NPER(B6/12,-B7,B5),0))))'),
            ('Total interest at current payment (est.)', '=IF(ISNUMBER(B11),IF(B6=0,0,B7*NPER(B6/12,-B7,B5)-B5),"")'),
            ('Months with extra', '=IF(OR(B5="",B7=""),"",IF(B7+N(B8)<=B5*B6/12,"Payment does not cover interest",IF(B6=0,ROUNDUP(B5/(B7+N(B8)),0),ROUNDUP(NPER(B6/12,-(B7+N(B8)),B5),0))))'),
            ('Total interest with extra (est.)', '=IF(ISNUMBER(B13),IF(B6=0,0,(B7+N(B8))*NPER(B6/12,-(B7+N(B8)),B5)-B5),"")'),
            ('Months sooner (est.)', '=IF(AND(ISNUMBER(B11),ISNUMBER(B13)),B11-B13,"")'), ('Interest difference (est.)', '=IF(AND(ISNUMBER(B12),ISNUMBER(B14)),B12-B14,"")')]
    for i, (lab, f) in enumerate(calc):
        Ex.cell(row=10 + i, column=1, value=lab); Ex.cell(row=10 + i, column=2, value=f)
    x.grid(Ex, 10, 16, 1, 2, fmt={2: '#,##0.00'})
    for c in ('B11', 'B13', 'B15'):
        Ex[c].number_format = '0'
    Ex['A18'] = 'Uses the standard loan formula (NPER) with interest at APR ÷ 12 and a fixed payment. An estimate only — your lender\'s figures may differ.'
    # Payments
    N = 500
    Py = x.sheet('Payments', 'Payment History Log', 'Log each payment and the balance shown on your statement afterwards.', widths=[13, 24, 13, 10, 18, 30])
    x.headers(Py, 4, ['Date', 'Debt', 'Payment', 'Extra?', 'Balance after (statement)', 'Notes'])
    if sample:
        st = Dt['C4'].value
        out, balA, balC = [], 3200.0, 7400.0
        fam = [350, 100, 0]
        for k in range(3):
            y, mo = st.year, st.month + k
            while mo > 12:
                mo -= 12; y += 1
            d0 = dt.date(y, mo, 1)
            out.append((d0.replace(day=5), 'Family loan', 250 if k < 2 else 100, 'Y', fam[k]))
            balA = round(balA * (1 + 0.229 / 12) - 95, 2); out.append((d0.replace(day=12), 'Credit card A', 95, 'N', balA))
            balC = round(balC * (1 + 0.069 / 12) - 210, 2); out.append((d0.replace(day=15), 'Car loan', 210, 'N', balC))
        for i, row in enumerate(out):
            x.put(Py, 5 + i, 1, [list(row)])
        spreadsheet.sample_payments = out
    x.grid(Py, 5, 4 + N, 1, 6, inputs={1, 2, 3, 4, 5, 6}, fmt={1: 'dd mmm yyyy', 3: '#,##0.00', 5: '#,##0.00'})
    x.dv_date(Py, f'A5:A{4+N}'); x.dv_list(Py, f'B5:B{4+N}', formula='Debts!$B$9:$B$18'); x.dv_list(Py, f'D5:D{4+N}', ['Y', 'N'])
    Py.freeze_panes = 'A5'
    # Dashboard
    D = x.sheet('Dashboard', 'Payoff Progress Dashboard', widths=[26, 15, 15, 15, 12, 4, 26, 14])
    D['A3'] = 'Progress uses the latest statement balance logged on the Payments sheet (or the balance on Debts if none logged yet). Estimates on the Compare sheet are not guarantees.'
    x.headers(D, 14, ['Debt', 'Starting balance', 'Latest balance', 'Paid off', '% paid'])
    for i in range(ND):
        r = 15 + i
        D.cell(row=r, column=1, value=f'=IF(N(Debts!D{9+i})>0,Debts!B{9+i},"")')
        D.cell(row=r, column=2, value=f'=IF(A{r}="","",Debts!D{9+i})')
        D.cell(row=r, column=3, value=f'=IF(A{r}="","",IFERROR(LOOKUP(2,1/((Payments!$B$5:$B${4+N}=A{r})*(Payments!$E$5:$E${4+N}<>"")),Payments!$E$5:$E${4+N}),B{r}))')
        D.cell(row=r, column=4, value=f'=IF(A{r}="","",B{r}-C{r})')
        D.cell(row=r, column=5, value=f'=IF(OR(A{r}="",N(B{r})=0),"",D{r}/B{r})')
    x.grid(D, 15, 14 + ND, 1, 5, fmt={2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '0%'})
    D.cell(row=15 + ND, column=1, value='TOTAL')
    for c, L in [(2, 'B'), (3, 'C'), (4, 'D')]:
        D.cell(row=15 + ND, column=c, value=f'=SUM({L}15:{L}{14+ND})')
    D.cell(row=15 + ND, column=5, value=f'=IF(B{15+ND}=0,"",D{15+ND}/B{15+ND})')
    x.grid(D, 15 + ND, 15 + ND, 1, 5, fmt={2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '0%'})
    x.bar(D, f'E15:E{14+ND}', '1F6F6B')
    TR = 15 + ND
    x.kpi(D, 5, 1, 'STARTING DEBT', f'=B{TR}', '#,##0.00')
    x.kpi(D, 5, 3, 'LATEST TOTAL BALANCE', f'=C{TR}', '#,##0.00')
    x.kpi(D, 5, 7, 'PAID OFF SO FAR', f'=D{TR}', '#,##0.00')
    x.kpi(D, 9, 1, '% OF DEBT PAID', f'=IF(B{TR}=0,0,D{TR}/B{TR})', '0%')
    x.kpi(D, 9, 3, 'DEBTS CLEARED', f'=COUNTIFS(C15:C{14+ND},0,A15:A{14+ND},"<>")', '0')
    x.kpi(D, 9, 7, 'TOTAL PAYMENTS LOGGED', f'=SUM(Payments!C5:C{4+N})', '#,##0.00')
    x.chart(D, 'bar', 'G13', Reference(D, min_col=2, max_col=3, min_row=14, max_row=14 + ND), Reference(D, min_col=1, min_row=15, max_row=14 + ND), 'Starting vs latest balance', w=15, hgt=9)
    x.chart(D, 'line', 'A28', Reference(Cp, min_col=7, max_col=8, min_row=5, max_row=46), Reference(Cp, min_col=6, min_row=6, max_row=46), 'Projected total balance — snowball vs avalanche (estimate)', w=18, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Debt Payoff Progress System', price='$12', tagline='Organize every debt, compare snowball and avalanche side by side, and watch your balances fall — printable workbook plus a debt payoff calculator spreadsheet.',
    cover_text='DEBT PAYOFF PROGRESS SYSTEM — Snowball vs avalanche · Payoff calculator · Progress charts · Debt-free certificate',
    description="""When debts are spread across statements and apps, it is hard to know where to start. **The Debt Payoff Progress System** puts everything in one place, compares the two most popular repayment methods and shows your progress.

**The printable workbook** includes a **debt inventory** with balance, interest rate and minimum payment fields, a **creditor information register** and a **starting balance tracker** with 25/50/75% milestones. It also has a log of **interest rate and minimum payment changes** and **snowball and avalanche repayment planners** with rollover worksheets. A **side-by-side method comparison**, an **extra payment calculator worksheet** and an **estimated payoff timeline** help you plan. To track progress, there are **payment history logs**, colour-in **progress charts** (one bar per debt plus a 100-square total chart) and **monthly debt reviews**. It finishes with a **milestone tracker**, a **motivation worksheet** and a **debt-free progress certificate**.

**The spreadsheet calculator:**
- Up to 10 debts with editable balances, interest rates and minimum payments, plus an optional extra monthly payment
- **Month-by-month balance projections** for snowball, avalanche and minimum-payments-only
- A **side-by-side comparison**: estimated months to debt-free, total interest, and each debt's payoff month
- An **extra payment calculator** for any single debt
- A **payment log** and a **progress dashboard** built from your real statement balances
- **Clear assumptions and calculation notes**, with every formula tested on sample scenarios

Every date and total is an **estimate** based on your figures. This is an organizing tool, not financial advice.""",
    customer='Anyone paying off credit cards, store cards, car or personal loans who wants a clear, organized plan and a visual way to stay motivated.',
    benefits=['See every debt, rate and minimum in one place', 'Compare snowball and avalanche with your own numbers', 'Estimate how an extra payment changes the timeline', 'Understand the rollover effect', 'Track every payment and balance',
              'Colour in your progress — it is motivating', 'Celebrate milestones along the way', 'Spot minimums that do not cover interest', 'Clear assumptions, no jargon', 'Printable and spreadsheet versions work together'],
    included=['Debt inventory worksheet', 'Creditor information register (2 pages)', 'Starting balance tracker with milestones', 'Interest rate & minimum payment record', 'Snowball repayment planner', 'Avalanche repayment planner',
              'Side-by-side method comparison', 'Extra payment calculator worksheet', 'Estimated payoff timeline', 'Payment history log (3 pages)', 'Progress charts (per debt + 100 squares)', 'Monthly debt review (2 pages)', 'Debt milestone tracker',
              'Financial motivation worksheet', 'Debt-free progress certificate', 'Completed example', 'Debt payoff calculator spreadsheet — blank & sample', 'Editable DOCX', 'Instruction guide'],
    how=['List debts, rates and minimums.', 'Add any extra monthly amount.', 'Compare snowball and avalanche estimates.', 'Choose a method and follow the order.', 'Log payments, update balances and colour in progress.'],
    faq=[('Will it tell me exactly when I will be debt-free?', 'No tool can guarantee that. It gives estimates based on your figures and clear assumptions; real results depend on your lenders and payments.'),
         ('Is this financial advice?', 'No. It is an organizing and estimating tool. For advice, contact a qualified adviser or a free debt advice service.'), ('How many debts?', 'Up to 10 in the spreadsheet; the printables have room for 10–12.'),
         ('Which currency?', 'Any — the calculator works with plain numbers.'), ('Does it work in Google Sheets?', 'The functions used are supported by Google Sheets; check charts after importing.')],
    alt_titles=['Debt Snowball & Avalanche Calculator', 'Debt Payoff Planner Printable', 'Debt Free Tracker Bundle', 'Credit Card Payoff Workbook', 'Debt Repayment Progress Kit'],
    keywords=['debt payoff planner', 'debt snowball printable', 'debt avalanche calculator', 'debt tracker printable', 'debt free chart', 'credit card payoff tracker', 'debt payoff spreadsheet', 'debt free journey', 'budget and debt planner', 'loan payoff tracker'],
    pins=['Snowball vs avalanche: which suits you?', 'Debt payoff tracker you colour in', 'How the debt snowball rollover works', 'List every debt in 20 minutes', 'Debt payoff calculator spreadsheet', 'Extra payment: see the difference',
          '100-square debt progress chart', 'Debt milestones worth celebrating', 'Monthly debt review template', 'Printable debt-free certificate'],
    carousels=['Snowball vs avalanche explained', 'The rollover effect in 5 slides', 'Organize your debts in an afternoon', 'What an extra payment does', 'Inside the workbook'],
    ads=['Colour-in progress bars: "Watch it fall."', 'Spreadsheet comparison: "Snowball or avalanche? Compare with your numbers."', 'Debt inventory page: "Every debt in one place."', 'Certificate: "Plan your finish line."', 'Calculator screen: "What does an extra payment change?"'],
    hooks=['Snowball or avalanche?', 'Your first step: list every debt.', 'One extra payment, side by side.', 'Colour in every 1%.', 'Debt feels lighter when it\'s organized.'],
    upsells=['Household Money Management Workbook (Product 13)', 'Ultimate Savings Goal System (Product 15)', 'Smart Grocery Budget Toolkit (Product 12)', 'Bundle: Personal Finance Organizer Collection'],
)


def build():
    P.setup()
    w = workbook()
    P.add_doc(w, 'Debt_Payoff_Workbook', 'Printable debt payoff workbook', docx=True, docx_desc='Editable workbook', fillable=True)
    qs = quickstart(P, T, 'Welcome! List your debts once, compare repayment methods in the spreadsheet, then track and colour in your progress on paper.',
                    [('List every debt', 'Balance, APR, minimum payment — from your latest statements.'), ('Add an extra amount', 'Optional — any fixed monthly extra.'), ('Compare methods', 'Snowball vs avalanche on the Compare sheet.'),
                     ('Follow your order', 'Minimums on all, extra on the target debt.'), ('Track & celebrate', 'Payment log, progress charts, milestones.')],
                    [('Debt_Payoff_Workbook_*.pdf', 'Printable workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('*_EDITABLE_*.docx', 'Editable workbook'), ('Debt_Payoff_Calculator_BLANK.xlsx', 'Your calculator'), ('Debt_Payoff_Calculator_SAMPLE.xlsx', 'Sample scenario')],
                    sheet_steps=[('Debts', 'Up to 10 debts, start date, extra payment.'), ('Compare', 'Estimated months, interest and payoff order.'), ('Projections', 'Month-by-month balances for each method.'),
                                 ('Extra Payment', 'Test a different payment for one debt.'), ('Payments & Dashboard', 'Log statement balances; see real progress.')],
                    tips=['Use balances from statements, not memory', 'Update rates when promos end', 'Keep the total monthly payment the same', 'Review monthly', 'All dates are estimates, not guarantees'], photo='fin6')
    P.add_doc(qs, 'Instruction_Guide', 'Instruction guide', instructions=True)
    P.render_docs()
    blank, samp = (P.path('SPREADSHEETS', f'Debt_Payoff_Calculator_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Debt_Payoff_Calculator_BLANK.xlsx', 'Debt payoff calculator — blank'); P.add_file('SPREADSHEETS/Debt_Payoff_Calculator_SAMPLE.xlsx', 'Debt payoff calculator — sample scenario')
    debts = [(nm, ty, b, apr, mn) for nm, ty, b, apr, mn in SAMPLE]
    sm, si, sp, sb = simulate(debts, EXTRA, 'snowball'); am, ai, ap, _ = simulate(debts, EXTRA, 'avalanche'); mm, mi, mp, _ = simulate(debts, EXTRA, 'minimum')
    near = lambda v0, tol=0.05: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    import math
    n_cur = math.ceil(math.log(1 / (1 - 3200 * 0.229 / 12 / 95)) / math.log(1 + 0.229 / 12)); n_ex = math.ceil(math.log(1 / (1 - 3200 * 0.229 / 12 / 195)) / math.log(1 + 0.229 / 12))
    pays = spreadsheet.sample_payments
    latest = {}
    for dte, nm, p, e, b in pays:
        latest[nm] = b
    start_tot = sum(d[2] for d in SAMPLE)
    latest_tot = round(sum(latest.get(d[0], d[2]) for d in SAMPLE), 2)
    P.add_xlsx_test(test_xlsx(samp, [('Compare', 'B5', sb, f'Monthly payment = {sb}'), ('Compare', 'B6', sm, f'Snowball months = {sm}'), ('Compare', 'C6', am, f'Avalanche months = {am}'), ('Compare', 'D6', mm, f'Minimum-only months = {mm}'),
                                    ('Compare', 'B8', near(si), f'Snowball interest = {si}'), ('Compare', 'C8', near(ai), f'Avalanche interest = {ai}'), ('Compare', 'D8', near(mi), f'Minimum-only interest = {mi}'),
                                    ('Compare', 'B16', sp['Credit card A'], f"Snowball: card A paid month {sp['Credit card A']}"), ('Compare', 'C17', ap['Store card'], f"Avalanche: store card paid month {ap['Store card']}"),
                                    ('Compare', 'B20', sp['Family loan'], f"Snowball: family loan month {sp['Family loan']}"), ('Compare', 'C18', ap['Car loan'], f"Avalanche: car loan month {ap['Car loan']}"),
                                    ('Extra Payment', 'B11', n_cur, f'Card A months at 95 = {n_cur}'), ('Extra Payment', 'B13', n_ex, f'Card A months at 195 = {n_ex}'),
                                    ('Dashboard', 'A6', start_tot, f'Starting debt = {start_tot}'), ('Dashboard', 'C6', near(latest_tot, 0.01), f'Latest balance = {latest_tot}'), ('Dashboard', 'C10', 1, 'Debts cleared = 1 (family loan)')]))
    P.add_xlsx_test(test_xlsx(blank, [('Compare', 'B6', 0, 'Blank: 0 months'), ('Dashboard', 'A6', 0, 'Blank starting debt 0')]))
    pg = w.find
    pv = Previews(P, T, ['fin5', 'fin6', 'fin3'], P.path('PDF', 'Debt_Payoff_Workbook_US_LETTER.pdf'),
                  [pg('Debt inventory worksheet'), pg('Starting balance tracker'), pg('Snowball repayment planner'), pg('Avalanche repayment planner'), pg('Side-by-side'), pg('Extra payment calculator'), pg('progress chart — each'), pg('100 squares'), pg('milestone tracker') + 2],
                  ['Snowball vs avalanche', 'Payoff calculator', 'Colour-in progress', 'Debt-free certificate'],
                  ['Debt inventory', 'Creditor register', 'Starting balance tracker', 'Rate & minimum record', 'Snowball planner', 'Avalanche planner', 'Method comparison', 'Extra payment calculator', 'Payoff timeline & payment log',
                   'Progress charts & monthly review', 'Milestones & certificate', 'Calculator spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Compare', max_rows=12, max_cols=4, start_row=4, title='Debt_Payoff_Calculator.xlsx', col_w=[250, 120, 120, 170]),
                  labels={pg('Debt inventory worksheet'): 'Debt inventory', pg('Starting balance tracker'): 'Starting balances', pg('Snowball repayment planner'): 'Snowball planner', pg('Avalanche repayment planner'): 'Avalanche planner',
                          pg('Side-by-side'): 'Comparison', pg('Extra payment calculator'): 'Extra payments', pg('progress chart — each'): 'Progress bars', pg('100 squares'): '100 squares', pg('milestone tracker') + 2: 'Certificate',
                          'use_head': 'Organize it. Plan it. Watch it fall.', 'use_sub': 'Snowball vs avalanche with your own numbers — estimates, clearly explained.',
                          'files': [('PDF', 'Workbook — Letter & A4'), ('PDF', 'Fillable workbook'), ('DOCX', 'Editable workbook'), ('XLSX', 'Payoff calculator — blank & sample')]})
    pv.build()
    finish(P, 'A printable debt organization and progress workbook plus a formula-tested debt payoff calculator (snowball, avalanche and minimum-only projections, comparison, extra-payment calculator and progress dashboard).',
           '1. Read the Instruction Guide.\n2. Open `SPREADSHEETS/Debt_Payoff_Calculator_SAMPLE.xlsx` to see a worked scenario, then enter your own debts in the BLANK copy.\n3. Print the workbook from `PDF/`.', SALES, compat=COMPAT,
           extra='Calculations: interest at APR ÷ 12 monthly, fixed rates and minimums, no new borrowing; total payment stays constant with rollover. Results are estimates, not guarantees, and not financial advice. Formulas verified against an independent calculation for the sample scenario.')


if __name__ == '__main__':
    build()
