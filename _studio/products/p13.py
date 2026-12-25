from products.common import *
import datetime as dt
from copy import copy as _cp

T = Theme(head='DM Serif Display', body='DM Sans', paper='#FFFFFF', ink='#1F2A37', muted='#667180', accent='#2B4C7E', accent2='#C8963E',
          soft='#EEF2F8', line='#DCE2EC', header='left', cb='square', head_weight=400, radius='6px', head_track='-0.005em', body_size='9.5pt')
P = Product(13, '13_HOUSEHOLD_MONEY_MANAGEMENT_WORKBOOK', 'The Household Money Management Workbook',
            'A clear view of income, bills, spending and monthly cash flow — a 50-page workbook plus a budget spreadsheet.', T, '$14', 'Personal Finance')

EXP = [('Housing (rent / mortgage)', 'Fixed'), ('Utilities', 'Fixed'), ('Phone & internet', 'Fixed'), ('Insurance', 'Fixed'), ('Loan & card payments', 'Fixed'), ('Childcare & school', 'Fixed'), ('Subscriptions', 'Fixed'),
       ('Groceries', 'Variable'), ('Transport & fuel', 'Variable'), ('Eating out', 'Variable'), ('Household & home', 'Variable'), ('Health & personal care', 'Variable'), ('Clothing', 'Variable'), ('Entertainment & hobbies', 'Variable'),
       ('Gifts & giving', 'Variable'), ('Pets', 'Variable'), ('Miscellaneous', 'Variable'), ('Savings transfers', 'Savings')]
CATS = [c for c, _ in EXP]
INCOME = ['Salary / wages (1)', 'Salary / wages (2)', 'Self-employment', 'Benefits / allowances', 'Other income']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def bills_calendar():
    cells = ''.join(f'<div class="bc"><div class="bc-n">{d}</div><div class="bc-l"></div><div class="bc-l"></div></div>' for d in range(1, 32))
    cells += '<div class="bc bc-note" style="grid-column:span 4"><div class="bc-n">Notes</div><div class="bc-l"></div><div class="bc-l"></div></div>'
    return f'<div class="bcal">{cells}</div>'


CSS = '''.raw:has(.bcal){display:flex;flex-direction:column;min-height:0}.bcal{flex:1;display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:repeat(5,1fr);gap:5px}
.bc{border:1px solid var(--line);border-radius:6px;padding:4px 6px;display:flex;flex-direction:column;justify-content:space-around}.bc-n{font-family:var(--head);font-size:12pt;color:var(--accent);line-height:1}
.bc-l{border-bottom:1px solid #DDE3EC;height:12px}.bc-note{background:var(--soft)}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.kpi-b{border:1px solid var(--line);border-radius:8px;padding:9px 12px;background:var(--soft)}.kpi-l{font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--accent)}.kpi-v{height:0.4in;border-bottom:1px solid var(--line)}'''


def month_budget(title, example=False):
    return [
        Fields(['Month', 'Pay dates', 'Budget set on'], cols=3),
        Cols([Table([('Income source', 1.5), ('Planned', 0.7), ('Actual', 0.7)], rows=0, rowh='0.27in', data=[[s, '', ''] for s in INCOME] + [['Total income', '', '']], first_col_bold=True)],
             [Box('Monthly cash flow', [Table([('', 1.6), ('Planned', 0.7), ('Actual', 0.7)], rows=0, rowh='0.3in', first_col_bold=True,
                                              data=[['Total income', '', ''], ['− Total expenses', '', ''], ['− Savings transfers', '', ''], ['= Left over', '', '']])], tone='soft')]),
        Table([('Expense category', 1.8), ('Type', 0.6), ('Planned', 0.7), ('Actual', 0.7), ('Difference', 0.7), ('Notes', 1.3)], rows=0, rowh='0.28in', first_col_bold=True,
              data=[[c, t[0], '', '', '', ''] for c, t in EXP] + [['Total', '', '', '', '', '']]),
    ]


def workbook():
    d = Doc(P.info, 'Household Money Management Workbook', Theme(**{**T.__dict__, 'extra_css': CSS}), short='Household Money Workbook')
    d.cover('Household *Money* Management Workbook', 'Income, bills, subscriptions, monthly budgets, spending logs, reviews and an annual overview — your household finances on one clear page at a time.',
            photo='fin2', style='split', kicker='Household Finance Organizer', badge='50 pages', note='Overview · Plan · Track · Review')
    d.page('How to use this workbook', [
        Lead('This workbook gives you a calm, simple routine: one set-up session, a short weekly check-in and a monthly review. No jargon, no judgement.'),
        Steps([('Set up (about an hour)', 'Complete the overview, income worksheet, fixed expense register, bills calendar, subscriptions and recurring payments.'),
               ('Plan each month', 'Fill in a monthly budget page before the month starts: planned income, expenses and savings.'),
               ('Track as you go', 'Log spending in the weekly log and variable expense tracker. Ten minutes a week is enough.'),
               ('Review monthly', 'Fill in the actual figures, the monthly review and the planned-versus-actual analysis.'),
               ('Look back yearly', 'Use the annual overview and goal planner to see the bigger picture.')]),
        Callout('This workbook is an organizing tool, not financial advice. It does not recommend investments or promise savings. For advice on your situation, speak to a qualified, regulated adviser.', 'Important'),
    ], kicker='Start here')
    d.toc()
    d.divider('Overview', 'Where you are now, and where you want to go.', photo='fin1')
    d.page('Household financial overview', [
        Fields(['Household members', 'Date completed', 'Main pay day(s)', 'Main bank account'], cols=2),
        Cols([Table([('Monthly money in', 1.6), ('Amount', 0.8)], rows=0, rowh='0.3in', first_col_bold=True, data=[[s, ''] for s in INCOME] + [['Total', '']])],
             [Table([('Monthly money out', 1.6), ('Amount', 0.8)], rows=0, rowh='0.3in', first_col_bold=True, data=[['Fixed expenses', ''], ['Variable expenses', ''], ['Debt payments', ''], ['Savings transfers', ''], ['Other', ''], ['Total', '']])]),
        Table([('Account / balance', 1.8), ('Type', 1.0), ('Balance', 0.8), ('As of', 0.7), ('Notes', 1.5)], rows=7, title='Accounts & balances (current, savings, cards, loans)'),
        Cols([Box('What is going well', [Lines(4)])], [Box('What I want to improve', [Lines(4)])]),
    ])
    d.page('Debts & loans list', [
        Prose('A simple list of what is owed, so payments can be planned in your monthly budget. This is for record-keeping only. For help with debt, contact a reputable, free debt advice service in your country.'),
        Table([('Lender / account', 1.5), ('Type', 0.8), ('Balance', 0.7), ('Interest rate', 0.6), ('Minimum payment', 0.7), ('Due day', 0.5), ('Balance as of', 0.7)], rows=12, rowh='0.36in'),
        Fields(['Total balances', 'Total minimum payments', 'Date updated'], cols=3),
        Lines(4, 'Notes', fill=True),
    ])
    d.page('Financial document checklist', [
        Prose('Know where important documents are kept. Record the location only — never write full account numbers or passwords in this workbook.'),
        Table([('Document', 2.0), ('Have it', 0.5), ('Where it is kept', 1.8), ('Review / renewal date', 1.0)], rows=0, rowh='0.3in', check_cols={1},
              data=[[x, '', '', ''] for x in ['Bank statements', 'Payslips / income records', 'Tax returns & records', 'Mortgage or tenancy agreement', 'Home / renters insurance', 'Car insurance & registration', 'Life / health insurance policies',
                                              'Pension / retirement statements', 'Loan & credit card agreements', 'Utility contracts', 'Warranties & receipts (large items)', 'Will & power of attorney', 'Birth & marriage certificates', 'Passports & ID', 'Benefit / allowance letters', 'Savings account details', '', '']]),
    ])
    for i in range(2):
        d.page(f'Household financial goal planner ({i + 1}/2)', [
            Prose('Turn each goal into a clear target with a date and a monthly amount. Goals can be saving for something, building a buffer or paying something off.') if i == 0 else Prose('More goals — or break a big goal into smaller milestones.'),
            *[Box(f'Goal {i * 3 + n}', [Fields(['Goal', 'Target amount', 'Target date', 'Monthly amount needed', 'Saved so far', 'Why it matters'], cols=3), Lines(2, 'Steps & milestones')], tone='line') for n in range(1, 4)],
            Callout('Monthly amount needed = (target amount − saved so far) ÷ months until the target date.', 'Simple maths') if i == 0 else Lines(3, 'Notes', fill=True),
        ])
    d.divider('Income & Bills', 'Money in, money out, and when it happens.', photo='fin4')
    d.page('Monthly income worksheet', [
        Table([('Source', 1.4), ('Who', 0.7), ('How often', 0.8), ('Amount each time', 0.9), ('Monthly equivalent', 0.9), ('Pay date(s)', 0.8)], rows=0, rowh='0.36in', data=[[s, '', '', '', '', ''] for s in INCOME] + [[''] * 6] * 4 + [['Total monthly', '', '', '', '', '']]),
        Callout('Monthly equivalent: weekly × 52 ÷ 12 · every two weeks × 26 ÷ 12 · twice a month × 2 · quarterly ÷ 3 · yearly ÷ 12. If income varies, use a cautious (lower) typical month.', 'Converting to monthly', kind='example'),
        Lines(4, 'Notes (irregular income, expected changes, bonuses)', fill=True),
    ])
    d.page('Paycheck allocation planner', [
        Prose('Give every payment a job as soon as it arrives. Use one column per pay day in the month.'),
        Table([('Pay day →', 1.6), ('Pay 1', 0.8), ('Pay 2', 0.8), ('Pay 3', 0.8), ('Pay 4', 0.8)], rows=0, rowh='0.34in', first_col_bold=True,
              data=[['Date received', '', '', '', ''], ['Amount received', '', '', '', '']] + [[c, '', '', '', ''] for c in ['Housing', 'Utilities & phone', 'Insurance', 'Loan & card payments', 'Groceries', 'Transport', 'Annual bills set-aside', 'Savings pots', 'Spending money', 'Other']] + [['Total allocated', '', '', '', ''], ['Unallocated (should be 0)', '', '', '', '']]),
        Callout('Received − total allocated = unallocated. When it reaches zero, every unit of money has a plan.', 'How it works'),
    ])
    d.page('Fixed expense register', [
        Prose('Fixed expenses are the same (or nearly the same) every month: rent or mortgage, insurance, contracts, loan payments.'),
        Table([('Expense', 1.5), ('Category', 1.0), ('Amount', 0.6), ('How often', 0.7), ('Monthly equiv.', 0.7), ('Due day', 0.5), ('Paid from', 0.8), ('Auto?', 0.4)], rows=22, fill=True, check_cols={7}),
    ])
    d.page('Monthly bills calendar', [
        Fields(['Month', 'Total bills this month'], cols=2),
        Raw(bills_calendar(), fill=True, docx_text=lambda w: (w.para('Write each bill on its due day. Use the PDF for the calendar grid.'), w.table(['Day', 'Bill', 'Amount', 'Paid'], [[str(n), '', '', ''] for n in range(1, 32)]))),
        Prose('Write each bill on the day it leaves your account. Tick it when paid. Colour-code by account if you have more than one.'),
    ])
    d.page('Subscription inventory', [
        Prose('List every subscription and membership — streaming, apps, software, boxes, gym, cloud storage, news. Check bank statements to find them all.'),
        Table([('Subscription', 1.4), ('Cost', 0.6), ('Monthly / yearly', 0.8), ('Annual cost', 0.7), ('Renewal date', 0.8), ('Used in last month?', 0.8), ('Keep / review / cancel', 1.0)], rows=20, fill=True),
    ])
    d.page('Recurring payment tracker', [
        Prose('Payments that repeat but not monthly: annual insurance, quarterly bills, memberships, licences, subscriptions billed yearly, car tax, birthdays and holidays.'),
        Table([('Payment', 1.4), ('Amount', 0.6), ('How often', 0.7), ('Next due', 0.7), ('Monthly set-aside', 0.8), ('Paid from', 0.8), ('Done', 0.4)], rows=18, fill=True, check_cols={6}),
        Callout('Monthly set-aside = annual amount ÷ 12. Putting this aside each month means the big bill is ready when it arrives.', 'Sinking funds'),
    ])
    d.page('Savings allocation worksheet', [
        Fields(['Total available to save each month', 'Month starting'], cols=2),
        Table([('Savings pot / purpose', 1.6), ('% of savings', 0.6), ('Monthly amount', 0.8), ('Current balance', 0.8), ('Target', 0.8), ('Where it is kept', 1.2)], rows=0, rowh='0.38in',
              data=[[x, '', '', '', '', ''] for x in ['Emergency buffer', 'Annual bills (sinking fund)', 'Car / transport', 'Home repairs', 'Holidays', 'Gifts & celebrations', 'Big purchase', 'Other goal']] + [['Total', '100%', '', '', '', '']]),
        Callout('This sheet helps you divide money you have chosen to save. It does not recommend any savings or investment product.', 'Note'),
        Lines(3, 'Notes', fill=True),
    ])
    d.divider('Monthly Pages', 'A budget page for every month, plus weekly and variable spending trackers.', photo='fin7')
    for m in MONTHS:
        d.page(f'Monthly budget — {m}', month_budget(m), kicker='Monthly budget')
    for i in range(4):
        d.page(f'Variable expense tracker ({i + 1}/4)', [
            Fields(['Month', 'Variable budget'], cols=2),
            Table([('Date', 0.6), ('Description', 1.6), ('Category', 1.1), ('Amount', 0.6), ('Paid by', 0.7), ('Running total', 0.8)], rows=24, fill=True),
        ], kicker='Monthly pages')
    for i in range(4):
        d.page(f'Weekly spending log ({i + 1}/4)', [
            Fields(['Week of', 'Weekly spending limit'], cols=2),
            Cols(*[[Table([(dname, 1.6), ('Amount', 0.6)], rows=0, rowh='0.24in', data=[['', ''] for _ in range(9)] + [['Day total', '']])] for dname in ['Monday', 'Tuesday', 'Wednesday', 'Thursday']]),
            Cols(*[[Table([(dname, 1.6), ('Amount', 0.6)], rows=0, rowh='0.24in', data=[['', ''] for _ in range(9)] + [['Day total', '']])] for dname in ['Friday', 'Saturday', 'Sunday']],
                 [Box('Week summary', [Table([('', 1.2), ('Amount', 0.6)], rows=0, rowh='0.26in', first_col_bold=True, data=[['Spent', ''], ['Limit', ''], ['Left', '']])], tone='soft')]),
            Lines(3, 'Wins & notes this week', fill=True),
        ], kicker='Monthly pages')
    d.divider('Review', 'Look back, learn and adjust — without judgement.', photo='fin3')
    d.page('Monthly budget review', [
        Fields(['Month', 'Reviewed on'], cols=2),
        Raw('<div class="kpis">' + ''.join(f'<div class="kpi-b"><div class="kpi-l">{esc(k)}</div><div class="kpi-v" data-field="text"></div></div>' for k in ['Income', 'Expenses', 'Savings', 'Left over', 'Biggest category', 'Bills paid on time']) + '</div>'),
        Table([('Question', 3.0), ('Notes', 3.0)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[q, ''] for q in ['Which categories went over — and why?', 'Which came in under?', 'Any unexpected costs?', 'Anything to add to the recurring payments list?', 'What will I change next month?', 'One money win this month']]),
        Lines(3, 'Notes', fill=True),
    ])
    d.page('Planned versus actual spending analysis', [
        Fields(['Period', 'Completed on'], cols=2),
        Table([('Category', 1.8), ('Planned', 0.7), ('Actual', 0.7), ('Difference', 0.7), ('% of plan', 0.6), ('Reason / action', 1.6)], rows=0, rowh='0.3in', first_col_bold=True, data=[[c, '', '', '', '', ''] for c in CATS] + [['Total', '', '', '', '', '']]),
        Callout('Difference = planned − actual (negative means over). % of plan = actual ÷ planned × 100.', 'How to calculate'),
    ])
    for i in range(2):
        d.page(f'Expense reduction audit ({i + 1}/2)', [
            Prose('Go through each regular cost and ask: do we still need it, can we get it for less, or can we use less of it? Record what you decide and what happens.') if i == 0 else Prose('Continue the audit. Record actual changes in the final column once you see them on a statement.'),
            Table([('Expense', 1.4), ('Current cost', 0.7), ('Still needed?', 0.6), ('Option (switch, reduce, cancel, renegotiate)', 1.6), ('Action & date', 0.9), ('New cost (actual)', 0.8)], rows=16, fill=True),
            Callout('Only count a saving once it shows on a statement. Check contract terms and exit fees before switching or cancelling.', 'Good practice') if i == 0 else Lines(2, 'Notes', fill=True),
        ])
    d.page('Quarterly check-in', [
        Table([('Question', 2.4), ('Q1', 0.9), ('Q2', 0.9), ('Q3', 0.9), ('Q4', 0.9)], rows=0, rowh='0.55in', first_col_bold=True,
              data=[[q, '', '', '', ''] for q in ['Average monthly income', 'Average monthly spending', 'Average left over', 'Savings pots — total', 'Subscriptions reviewed?', 'Annual bills coming next quarter', 'Goal progress', 'One thing to change']]),
        Lines(4, 'Notes', fill=True),
    ])
    d.page('Annual financial overview', [
        Fields(['Year', 'Completed on'], cols=2),
        Table([('Month', 0.9), ('Income', 0.7), ('Fixed', 0.7), ('Variable', 0.7), ('Savings', 0.7), ('Left over', 0.7), ('Notes', 1.5)], rows=0, rowh='0.38in', first_col_bold=True, data=[[m, '', '', '', '', '', ''] for m in MONTHS] + [['Total', '', '', '', '', '', ''], ['Average', '', '', '', '', '', '']]),
    ])
    d.page('Annual category summary', [
        Table([('Category', 1.8), ('Q1', 0.6), ('Q2', 0.6), ('Q3', 0.6), ('Q4', 0.6), ('Year total', 0.8), ('Monthly average', 0.8)], rows=0, rowh='0.3in', first_col_bold=True, data=[[c, '', '', '', '', '', ''] for c in CATS] + [['Total', '', '', '', '', '', '']]),
        Lines(2, 'Biggest surprises this year', fill=True),
    ])
    d.page('Year-end reflection', [
        Cols([Box('Money wins this year', [Lines(6)])], [Box('Lessons learned', [Lines(6)])]),
        Cols([Box('Goals reached', [Lines(5)])], [Box('Goals for next year', [Lines(5)])]),
        Lines(4, 'Changes to make to our budget next year', fill=True),
    ])
    d.page('Money words in plain English', [
        Table([('Term', 1.4), ('What it means', 4.6)], rows=0, first_col_bold=True, rowh='0.42in',
              data=[['Budget', 'A plan for how money coming in will be spent, saved or used to pay debts.'], ['Cash flow', 'Money in minus money out over a period. Positive = money left over.'],
                    ['Fixed expense', 'A cost that is the same (or nearly) each month, such as rent or insurance.'], ['Variable expense', 'A cost that changes month to month, such as groceries or fuel.'],
                    ['Sinking fund', 'Money set aside monthly for a known future cost, such as an annual bill.'], ['Emergency buffer', 'Money kept aside for unexpected costs.'],
                    ['Net income', 'Income after tax and deductions — what actually reaches your account.'], ['Recurring payment', 'A payment that repeats on a schedule — monthly, quarterly or yearly.'],
                    ['Planned vs actual', 'Comparing what you expected to spend with what you really spent.'], ['Monthly equivalent', 'Any cost converted to a per-month amount so it can be compared.']]),
        Callout('Definitions are general explanations for organizing a household budget, not financial advice.', 'Note'),
    ])
    d.page('Completed example — monthly budget', [
        Callout('An illustrative example with made-up figures.', 'Example', kind='example'),
        Cols([Table([('Income source', 1.5), ('Planned', 0.7), ('Actual', 0.7)], rows=0, rowh='0.27in', example=True, data=[['Salary (1)', '2,400', '2,400'], ['Salary (2)', '1,350', '1,350'], ['Other income', '50', '85'], ['Total income', '3,800', '3,835']])],
             [Table([('', 1.6), ('Planned', 0.7), ('Actual', 0.7)], rows=0, rowh='0.27in', example=True, data=[['Total income', '3,800', '3,835'], ['− Total expenses', '3,350', '3,418'], ['− Savings transfers', '300', '300'], ['= Left over', '150', '117']])]),
        Table([('Expense category', 1.8), ('Type', 0.6), ('Planned', 0.7), ('Actual', 0.7), ('Difference', 0.7), ('Notes', 1.3)], rows=0, rowh='0.27in', example=True,
              data=[['Housing', 'F', '1,250', '1,250', '0', ''], ['Utilities', 'F', '210', '228', '−18', 'Cold month'], ['Phone & internet', 'F', '85', '85', '0', ''], ['Insurance', 'F', '120', '120', '0', ''], ['Subscriptions', 'F', '45', '45', '0', ''],
                    ['Groceries', 'V', '620', '655', '−35', 'Hosted family'], ['Transport & fuel', 'V', '260', '240', '20', ''], ['Eating out', 'V', '120', '150', '−30', 'Birthday'], ['Household & home', 'V', '90', '62', '28', ''], ['Other variable', 'V', '550', '583', '−33', ''],
                    ['Total', '', '3,350', '3,418', '−68', '']]),
        Callout('Over plan by 68 overall (groceries and eating out), but extra income covered it and 117 was left over. Next month: raise the groceries line or trim eating out.', 'Reading the example', kind='example'),
    ], kicker='Example')
    d.page('Completed example — subscriptions & recurring', [
        Callout('Illustrative figures.', 'Example', kind='example'),
        Table([('Subscription', 1.4), ('Cost', 0.6), ('Monthly / yearly', 0.8), ('Annual cost', 0.7), ('Renewal date', 0.8), ('Used?', 0.6), ('Decision', 0.8)], rows=0, rowh='0.3in', example=True,
              data=[['Streaming service', '10.99', 'Monthly', '131.88', '14th', 'Yes', 'Keep'], ['Music app', '11.99', 'Monthly', '143.88', '2nd', 'Yes', 'Keep'], ['Second streaming', '7.99', 'Monthly', '95.88', '20th', 'No', 'Cancel'],
                    ['Cloud storage', '29.99', 'Yearly', '29.99', 'March', 'Yes', 'Keep'], ['Gym', '35.00', 'Monthly', '420.00', '1st', 'Rarely', 'Review']]),
        Table([('Payment', 1.4), ('Amount', 0.6), ('How often', 0.7), ('Next due', 0.7), ('Monthly set-aside', 0.8), ('Paid from', 0.8)], rows=0, rowh='0.3in', example=True,
              data=[['Car insurance', '540', 'Yearly', 'August', '45', 'Bills account'], ['Water bill', '120', 'Quarterly', 'Next qtr', '40', 'Bills account'], ['Christmas / holidays', '600', 'Yearly', 'December', '50', 'Savings']]),
        Callout('Cancelling the unused streaming service and saving 135 a month for recurring costs means the big annual bills are ready when they arrive.', 'Reading the example', kind='example'),
        Lines(4, 'Notes', fill=True),
    ], kicker='Example')
    return d


# ---------------- spreadsheet -----------------
def sample_data(today):
    m0 = dt.date(today.year, today.month, 1)
    start = dt.date(m0.year - (1 if m0.month < 12 else 0), (m0.month % 12) + 1, 1) if m0.month != 12 else dt.date(m0.year, 1, 1)
    months = []
    y, m = start.year, start.month
    for _ in range(12):
        months.append(dt.date(y, m, 1)); m += 1
        if m > 12:
            m = 1; y += 1
    months = [mm for mm in months if mm <= m0]
    inc, exp = [], []
    fixed = [(1, 'Housing (rent / mortgage)', 'Rent', 1250, 'Bank transfer'), (5, 'Utilities', 'Energy', 140, 'Direct debit'), (8, 'Utilities', 'Water', 40, 'Direct debit'), (10, 'Phone & internet', 'Broadband + phones', 85, 'Direct debit'),
             (12, 'Insurance', 'Contents & life', 62, 'Direct debit'), (15, 'Loan & card payments', 'Car loan', 210, 'Direct debit'), (14, 'Subscriptions', 'Streaming & apps', 31, 'Card'), (2, 'Savings transfers', 'Monthly savings', 300, 'Bank transfer')]
    var = [(3, 'Groceries', 'Weekly shop', 142), (10, 'Groceries', 'Weekly shop', 128), (17, 'Groceries', 'Weekly shop', 151), (24, 'Groceries', 'Weekly shop', 136), (6, 'Transport & fuel', 'Fuel', 58), (20, 'Transport & fuel', 'Fuel', 61),
           (9, 'Eating out', 'Takeaway', 34), (22, 'Eating out', 'Dinner out', 72), (13, 'Household & home', 'Cleaning & bits', 27), (18, 'Health & personal care', 'Pharmacy', 19), (25, 'Clothing', 'Kids shoes', 45), (11, 'Entertainment & hobbies', 'Cinema', 28),
           (27, 'Pets', 'Pet food', 32), (16, 'Miscellaneous', 'Haircut', 22)]
    for i, mm in enumerate(months):
        f = 1 + ((i % 4) - 1.5) * 0.04
        for day, src, amt in [(1, 'Salary / wages (1)', 2400), (15, 'Salary / wages (2)', 1350)]:
            dd = mm.replace(day=day)
            if dd <= today:
                inc.append((dd, src, amt, ''))
        if i % 3 == 1 and mm.replace(day=18) <= today:
            inc.append((mm.replace(day=18), 'Other income', 85, 'Sold items'))
        for day, cat, desc, amt, pm in fixed:
            dd = mm.replace(day=day)
            if dd <= today:
                exp.append((dd, cat, desc, amt, pm))
        for day, cat, desc, amt in var:
            dd = mm.replace(day=day)
            if dd <= today:
                exp.append((dd, cat, desc, round(amt * f, 2), 'Card'))
    return months[0], months, inc, exp


BILLS = [('Rent', 'Housing (rent / mortgage)', 1250, 'Monthly', 1, 'Y'), ('Energy', 'Utilities', 140, 'Monthly', 5, 'Y'), ('Water', 'Utilities', 120, 'Quarterly', 8, 'Y'), ('Broadband + phones', 'Phone & internet', 85, 'Monthly', 10, 'Y'),
         ('Contents & life insurance', 'Insurance', 62, 'Monthly', 12, 'Y'), ('Car loan', 'Loan & card payments', 210, 'Monthly', 15, 'Y'), ('Car insurance', 'Insurance', 540, 'Yearly', 20, 'N'), ('Council / property tax', 'Housing (rent / mortgage)', 160, 'Monthly', 1, 'Y')]
SUBS = [('Streaming service', 'Entertainment', 10.99, 'Monthly', 14, 'Keep'), ('Music app', 'Entertainment', 11.99, 'Monthly', 2, 'Keep'), ('Second streaming', 'Entertainment', 7.99, 'Monthly', 20, 'Cancel'), ('Cloud storage', 'Software', 29.99, 'Yearly', 3, 'Keep'),
        ('Gym', 'Health', 35.00, 'Monthly', 1, 'Review')]


def first_due(today, day, offset_months):
    y, m = today.year, today.month + offset_months
    while m <= 0:
        m += 12; y -= 1
    while m > 12:
        m -= 12; y += 1
    return dt.date(y, m, min(day, 28))


def spreadsheet(sample, path, gs=False):
    today = dt.date.today()
    start, months, inc, exp = sample_data(today)
    x = XL(accent='#2B4C7E', soft='#EEF2F8', ink='#1F2A37', accent2='#C8963E')
    x.instructions('Household Money Manager', 'Income, expenses, bills, subscriptions and a monthly dashboard — with an annual overview. Enter transactions; everything else calculates.', [
        ('Start here', ['1. Settings: currency symbol, the first month of your tracking year, the month to view on the Dashboard, and your income sources and expense categories (each category is Fixed, Variable or Savings).',
                        '2. Budget: enter a planned monthly amount for each category.', '3. Income and Expenses: record each item with date, category and amount. Use the drop-downs.',
                        '4. Bills: list each bill with amount, frequency and its first (or most recent) due date — the next due date, days until due and monthly equivalent calculate automatically.',
                        '5. Subscriptions: cost, billing cycle and renewal date — monthly and annual cost and next renewal calculate.', '6. Dashboard: the selected month at a glance. Annual Overview: all twelve months.']),
        ('Important', ['This spreadsheet organizes your own figures. It does not give financial or investment advice and does not promise any savings.']),
        ('Compatibility', (['Microsoft Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. Functions used: SUM, SUMIFS, COUNTIFS, INDEX, MATCH, IF, IFERROR, EDATE, DATEDIF, DATE, TODAY, INT, MAX.'] if not gs else
                           ['Google Sheets–ready copy: no charts. Upload to Google Drive, open with Google Sheets, then File → Save as Google Sheets. All functions used are standard in Google Sheets. Formula-tested in LibreOffice, not inside Google Sheets itself.']))])
    S = x.sheet('Settings', 'Settings', widths=[32, 16, 4, 30, 12, 4, 26])
    S['A5'] = 'Currency symbol'; S['B5'] = '$'
    S['A6'] = 'First month of tracking year'; S['B6'] = start if sample else dt.date(today.year, 1, 1)
    S['A7'] = 'Month to view on Dashboard'; S['B7'] = '=DATE(YEAR(TODAY()),MONTH(TODAY()),1)'
    S['A8'] = 'Bill reminder window (days)'; S['B8'] = 7
    x.grid(S, 5, 8, 1, 2, inputs={2})
    S['B6'].number_format = 'mmm yyyy'; S['B7'].number_format = 'mmm yyyy'
    S['C7'] = '← formula shows the current month; type a date (e.g. 1 Mar) to view another month'
    x.headers(S, 10, ['Expense categories', 'Type'], col=4); x.headers(S, 10, ['Income sources'], col=7)
    for i, (c, t) in enumerate(EXP):
        S.cell(row=11 + i, column=4, value=c); S.cell(row=11 + i, column=5, value=t)
    for i, s in enumerate(INCOME):
        S.cell(row=11 + i, column=7, value=s)
    NC = 24
    x.grid(S, 11, 10 + NC, 4, 5, inputs={4, 5}); x.grid(S, 11, 20, 7, 7, inputs={7})
    x.dv_list(S, f'E11:E{10+NC}', ['Fixed', 'Variable', 'Savings'])
    CAT = f'Settings!$D$11:$D${10+NC}'
    cur = 'Settings!$B$5'
    N = 1500
    # Income
    I = x.sheet('Income', 'Income', 'One row per payment received.', widths=[13, 24, 13, 28, 11])
    x.headers(I, 4, ['Date', 'Source', 'Amount', 'Notes', 'Month'])
    I['C4'] = f'="Amount ("&{cur}&")"'
    if sample:
        for k, row in enumerate(inc):
            x.put(I, 5 + k, 1, [list(row)])
    for r in range(5, 405):
        I.cell(row=r, column=5, value=f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))')
    x.grid(I, 5, 404, 1, 5, inputs={1, 2, 3, 4}, fmt={1: 'dd mmm yyyy', 3: '#,##0.00', 5: 'mmm yyyy'})
    x.dv_date(I, 'A5:A404'); x.dv_list(I, 'B5:B404', formula='Settings!$G$11:$G$20'); x.dv_num(I, 'C5:C404', 0)
    I.auto_filter.ref = 'A4:E404'; I.freeze_panes = 'A5'
    # Expenses
    E = x.sheet('Expenses', 'Expenses', 'One row per payment. Type fills in from the category.', widths=[13, 26, 26, 12, 16, 11, 10])
    x.headers(E, 4, ['Date', 'Category', 'Description', 'Amount', 'Paid by', 'Month', 'Type'])
    E['D4'] = f'="Amount ("&{cur}&")"'
    if sample:
        for k, row in enumerate(exp):
            x.put(E, 5 + k, 1, [list(row)])
    for r in range(5, 5 + N):
        E.cell(row=r, column=6, value=f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))')
        E.cell(row=r, column=7, value=f'=IF(B{r}="","",IFERROR(INDEX(Settings!$E$11:$E${10+NC},MATCH(B{r},{CAT},0)),"?"))')
    x.grid(E, 5, 4 + N, 1, 7, inputs={1, 2, 3, 4, 5}, fmt={1: 'dd mmm yyyy', 4: '#,##0.00', 6: 'mmm yyyy'})
    x.dv_date(E, f'A5:A{4+N}'); x.dv_list(E, f'B5:B{4+N}', formula=CAT); x.dv_list(E, f'E5:E{4+N}', ['Card', 'Cash', 'Direct debit', 'Bank transfer', 'Other']); x.dv_num(E, f'D5:D{4+N}', 0)
    E.auto_filter.ref = f'A4:G{4+N}'; E.freeze_panes = 'A5'
    ER = lambda c: f'Expenses!${c}$5:${c}${4+N}'
    IR = lambda c: f'Income!${c}$5:${c}$404'
    # Budget
    B = x.sheet('Budget', 'Monthly Budget by Category', 'Planned monthly amount per category. Actual is for the month selected in Settings.', widths=[30, 10, 14, 14, 14, 10])
    x.headers(B, 4, ['Category', 'Type', 'Planned', 'Actual', 'Difference', '% used'])
    plan = {'Housing (rent / mortgage)': 1250, 'Utilities': 180, 'Phone & internet': 85, 'Insurance': 62, 'Loan & card payments': 210, 'Childcare & school': 0, 'Subscriptions': 35, 'Groceries': 560, 'Transport & fuel': 130, 'Eating out': 100,
            'Household & home': 40, 'Health & personal care': 25, 'Clothing': 50, 'Entertainment & hobbies': 40, 'Gifts & giving': 30, 'Pets': 35, 'Miscellaneous': 30, 'Savings transfers': 300}
    for i in range(NC):
        r = 5 + i
        B.cell(row=r, column=1, value=f'=IF(Settings!D{11+i}="","",Settings!D{11+i})')
        B.cell(row=r, column=2, value=f'=IF(Settings!E{11+i}="","",Settings!E{11+i})')
        if sample and i < len(EXP):
            B.cell(row=r, column=3, value=plan[EXP[i][0]])
        B.cell(row=r, column=4, value=f'=IF(A{r}="","",SUMIFS({ER("D")},{ER("B")},A{r},{ER("F")},Settings!$B$7))')
        B.cell(row=r, column=5, value=f'=IF(A{r}="","",N(C{r})-D{r})')
        B.cell(row=r, column=6, value=f'=IF(OR(A{r}="",N(C{r})=0),"",D{r}/C{r})')
    BT = 5 + NC
    B.cell(row=BT, column=1, value='TOTAL')
    for c, L in [(3, 'C'), (4, 'D')]:
        B.cell(row=BT, column=c, value=f'=SUM({L}5:{L}{BT-1})')
    B.cell(row=BT, column=5, value=f'=C{BT}-D{BT}')
    x.grid(B, 5, BT, 1, 6, inputs={3}, fmt={3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00', 6: '0%'})
    x.cf(B, f'E5:E{BT}', 'AND(ISNUMBER(E5),E5<0)', 'FDE2DC', 'B5422B', bold=True); x.bar(B, f'F5:F{BT-1}', '2B4C7E')
    # Bills
    BL = x.sheet('Bills', 'Bill Due Date Tracker', 'Enter the first (or most recent) due date. Next due date rolls forward automatically.', widths=[26, 24, 11, 13, 14, 13, 10, 13, 8, 14])
    x.headers(BL, 4, ['Bill', 'Category', 'Amount', 'Frequency', 'First / last due date', 'Next due', 'Days until', 'Monthly equiv.', 'Auto-pay', 'Status'])
    if sample:
        for k, (nm, ct, am, fq, day, ap) in enumerate(BILLS):
            off = {'Monthly': -3, 'Quarterly': -4, 'Yearly': -7}[fq]
            x.put(BL, 5 + k, 1, [[nm, ct, am, fq, first_due(today, day, off)]]); BL.cell(row=5 + k, column=9, value=ap)
    FM = lambda r: f'IF(D{r}="Monthly",1,IF(D{r}="Quarterly",3,IF(D{r}="Every 6 months",6,12)))'
    for r in range(5, 65):
        n = f'INT(DATEDIF(E{r},TODAY(),"m")/{FM(r)})'
        BL.cell(row=r, column=6, value=f'=IF(OR(E{r}="",D{r}=""),"",IF(E{r}>=TODAY(),E{r},IF(EDATE(E{r},{FM(r)}*{n})>=TODAY(),EDATE(E{r},{FM(r)}*{n}),EDATE(E{r},{FM(r)}*({n}+1)))))')
        BL.cell(row=r, column=7, value=f'=IF(F{r}="","",F{r}-TODAY())')
        BL.cell(row=r, column=8, value=f'=IF(OR(C{r}="",D{r}=""),"",C{r}/{FM(r)})')
        BL.cell(row=r, column=10, value=f'=IF(G{r}="","",IF(G{r}=0,"DUE TODAY",IF(G{r}<=Settings!$B$8,"DUE SOON","Upcoming")))')
    x.grid(BL, 5, 64, 1, 10, inputs={1, 2, 3, 4, 5, 9}, fmt={3: '#,##0.00', 5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 7: '0', 8: '#,##0.00'})
    x.dv_list(BL, 'D5:D64', ['Monthly', 'Quarterly', 'Every 6 months', 'Yearly']); x.dv_list(BL, 'B5:B64', formula=CAT); x.dv_list(BL, 'I5:I64', ['Y', 'N']); x.dv_date(BL, 'E5:E64')
    x.cf(BL, 'J5:J64', 'OR(J5="DUE SOON",J5="DUE TODAY")', 'FFF1D6', '9A6A10', bold=True)
    # Subscriptions
    SB = x.sheet('Subscriptions', 'Subscription Tracker', 'Renewal dates roll forward automatically. Use the Decision column to review.', widths=[24, 16, 11, 11, 14, 13, 10, 13, 13, 11])
    x.headers(SB, 4, ['Subscription', 'Type', 'Cost', 'Billing', 'Start / last renewal', 'Next renewal', 'Days until', 'Monthly cost', 'Annual cost', 'Decision'])
    if sample:
        for k, (nm, ty, c, bl, day, dec) in enumerate(SUBS):
            x.put(SB, 5 + k, 1, [[nm, ty, c, bl, first_due(today, day, -2 if bl == 'Monthly' else -9)]]); SB.cell(row=5 + k, column=10, value=dec)
    for r in range(5, 55):
        k = f'IF(D{r}="Monthly",1,12)'
        n = f'INT(DATEDIF(E{r},TODAY(),"m")/{k})'
        SB.cell(row=r, column=6, value=f'=IF(OR(E{r}="",D{r}=""),"",IF(E{r}>=TODAY(),E{r},IF(EDATE(E{r},{k}*{n})>=TODAY(),EDATE(E{r},{k}*{n}),EDATE(E{r},{k}*({n}+1)))))')
        SB.cell(row=r, column=7, value=f'=IF(F{r}="","",F{r}-TODAY())')
        SB.cell(row=r, column=8, value=f'=IF(OR(C{r}="",D{r}=""),"",C{r}/{k})')
        SB.cell(row=r, column=9, value=f'=IF(H{r}="","",H{r}*12)')
    x.grid(SB, 5, 54, 1, 10, inputs={1, 2, 3, 4, 5, 10}, fmt={3: '#,##0.00', 5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 7: '0', 8: '#,##0.00', 9: '#,##0.00'})
    x.dv_list(SB, 'D5:D54', ['Monthly', 'Yearly']); x.dv_list(SB, 'J5:J54', ['Keep', 'Review', 'Cancel']); x.dv_date(SB, 'E5:E54')
    x.cf(SB, 'J5:J54', 'J5="Cancel"', 'FDE2DC', 'B5422B', bold=True); x.cf(SB, 'J5:J54', 'J5="Review"', 'FFF1D6', '9A6A10', bold=True)
    SB['A57'] = 'Total monthly cost'; SB['C57'] = '=SUM(H5:H54)'; SB['A58'] = 'Total annual cost'; SB['C58'] = '=SUM(I5:I54)'; SB['A59'] = 'Monthly cost marked Cancel / Review'; SB['C59'] = '=SUMIFS(H5:H54,J5:J54,"Cancel")+SUMIFS(H5:H54,J5:J54,"Review")'
    x.grid(SB, 57, 59, 1, 3, fmt={3: '#,##0.00'})
    # Annual overview
    A = x.sheet('Annual Overview', 'Annual Overview', 'Twelve months from the first month in Settings.', widths=[13, 13, 13, 13, 13, 13, 13, 11])
    x.headers(A, 4, ['Month', 'Income', 'Fixed', 'Variable', 'Savings', 'Total out', 'Left over', 'Savings %'])
    for i in range(12):
        r = 5 + i
        A.cell(row=r, column=1, value=f'=EDATE(Settings!$B$6,{i})')
        A.cell(row=r, column=2, value=f'=SUMIFS({IR("C")},{IR("E")},A{r})')
        for c, t in [(3, 'Fixed'), (4, 'Variable'), (5, 'Savings')]:
            A.cell(row=r, column=c, value=f'=SUMIFS({ER("D")},{ER("F")},A{r},{ER("G")},"{t}")')
        A.cell(row=r, column=6, value=f'=SUM(C{r}:E{r})')
        A.cell(row=r, column=7, value=f'=B{r}-F{r}')
        A.cell(row=r, column=8, value=f'=IF(B{r}=0,"",E{r}/B{r})')
    A['A17'] = 'TOTAL'
    for L in 'BCDEFG':
        A[f'{L}17'] = f'=SUM({L}5:{L}16)'
    A['H17'] = '=IF(B17=0,"",E17/B17)'
    A['A18'] = 'AVERAGE'
    for L in 'BCDEFG':
        A[f'{L}18'] = f'=IFERROR({L}17/COUNTIF($B$5:$B$16,">0"),0)'
    x.grid(A, 5, 18, 1, 8, fmt={1: 'mmm yyyy', 2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00', 6: '#,##0.00', 7: '#,##0.00', 8: '0%'})
    x.cf(A, 'G5:G16', 'G5<0', 'FDE2DC', 'B5422B', bold=True)
    x.section(A, 'A21', 'Category totals for the year')
    x.headers(A, 22, ['Category', 'Year total', 'Monthly avg'], fill='C8963E')
    for i in range(NC):
        r = 23 + i
        A.cell(row=r, column=1, value=f'=IF(Settings!D{11+i}="","",Settings!D{11+i})')
        A.cell(row=r, column=2, value=f'=IF(A{r}="","",SUMIFS({ER("D")},{ER("B")},A{r},{ER("F")},">="&Settings!$B$6,{ER("F")},"<"&EDATE(Settings!$B$6,12)))')
        A.cell(row=r, column=3, value=f'=IF(A{r}="","",IFERROR(B{r}/COUNTIF($B$5:$B$16,">0"),0))')
    x.grid(A, 23, 22 + NC, 1, 3, fmt={2: '#,##0.00', 3: '#,##0.00'})
    if not gs:
        x.chart(A, 'col', 'J4', Reference(A, min_col=2, max_col=2, min_row=4, max_row=16), Reference(A, min_col=1, min_row=5, max_row=16), 'Income by month', w=17, hgt=7)
        x.chart(A, 'col', 'J19', Reference(A, min_col=3, max_col=5, min_row=4, max_row=16), Reference(A, min_col=1, min_row=5, max_row=16), 'Money out by month (fixed / variable / savings)', w=17, hgt=8, stacked=True)
    # Dashboard
    D = x.sheet('Dashboard', 'Monthly Dashboard', widths=[30, 14, 4, 30, 14, 4, 30, 14])
    D['A3'] = f'="Month: "&TEXT(Settings!B7,"mmmm yyyy")&"   ·   Currency: "&{cur}&"   ·   change the month in Settings"'
    mm = 'Settings!$B$7'
    x.kpi(D, 5, 1, 'INCOME', f'=SUMIFS({IR("C")},{IR("E")},{mm})', '#,##0.00')
    x.kpi(D, 5, 4, 'EXPENSES (EXCL. SAVINGS)', f'=SUMIFS({ER("D")},{ER("F")},{mm},{ER("G")},"Fixed")+SUMIFS({ER("D")},{ER("F")},{mm},{ER("G")},"Variable")', '#,##0.00')
    x.kpi(D, 5, 7, 'SAVINGS TRANSFERS', f'=SUMIFS({ER("D")},{ER("F")},{mm},{ER("G")},"Savings")', '#,##0.00')
    x.kpi(D, 8, 1, 'LEFT OVER (CASH FLOW)', '=A6-D6-G6', '#,##0.00')
    x.kpi(D, 8, 4, 'BUDGET REMAINING', f'=Budget!E{BT}', '#,##0.00')
    x.kpi(D, 8, 7, 'SAVINGS RATE', '=IF(A6=0,0,G6/A6)', '0%')
    x.kpi(D, 11, 1, 'FIXED EXPENSES', f'=SUMIFS({ER("D")},{ER("F")},{mm},{ER("G")},"Fixed")', '#,##0.00')
    x.kpi(D, 11, 4, 'VARIABLE EXPENSES', f'=SUMIFS({ER("D")},{ER("F")},{mm},{ER("G")},"Variable")', '#,##0.00')
    x.kpi(D, 11, 7, 'BILLS DUE IN REMINDER WINDOW', '=COUNTIF(Bills!J5:J64,"DUE SOON")+COUNTIF(Bills!J5:J64,"DUE TODAY")', '0')
    x.kpi(D, 14, 1, 'SUBSCRIPTIONS PER MONTH', '=Subscriptions!C57', '#,##0.00')
    x.kpi(D, 14, 4, 'BILLS — MONTHLY EQUIVALENT', '=SUM(Bills!H5:H64)', '#,##0.00')
    x.kpi(D, 14, 7, 'LEFT OVER — YEAR TO DATE', "='Annual Overview'!G17", '#,##0.00')
    x.cf(D, 'A9', 'A9<0', 'FDE2DC', 'B5422B', bold=True)
    x.section(D, 'A18', 'Category summary — selected month')
    x.headers(D, 19, ['Category', 'Planned', '', 'Actual', 'Difference'], fill='C8963E')
    for i in range(NC):
        r = 20 + i
        D.cell(row=r, column=1, value=f'=Budget!A{5+i}'); D.cell(row=r, column=2, value=f'=IF(A{r}="","",N(Budget!C{5+i}))')
        D.cell(row=r, column=4, value=f'=Budget!D{5+i}'); D.cell(row=r, column=5, value=f'=Budget!E{5+i}')
    x.grid(D, 20, 19 + NC, 1, 5, fmt={2: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00'})
    x.cf(D, f'E20:E{19+NC}', 'AND(ISNUMBER(E20),E20<0)', 'FDE2DC', 'B5422B', bold=True)
    x.section(D, 'G18', 'Bills due soon')
    x.headers(D, 19, ['Bill', 'Next due'], col=7, fill='C8963E')
    for k in range(1, 9):
        r = 19 + k
        D.cell(row=r, column=7, value=f'=IFERROR(INDEX(Bills!$A$5:$A$64,MATCH(SMALL(Bills!$G$5:$G$64,{k}),Bills!$G$5:$G$64,0)),"")')
        D.cell(row=r, column=8, value=f'=IFERROR(SMALL(Bills!$F$5:$F$64,{k}),"")')
    x.grid(D, 20, 27, 7, 8, fmt={8: 'dd mmm'})
    if not gs:
        x.chart(D, 'bar', 'G30', Reference(D, min_col=4, min_row=19, max_row=19 + len(EXP)), Reference(D, min_col=1, min_row=20, max_row=19 + len(EXP)), 'Spending by category (selected month)', w=14, hgt=10)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)
    return start, months, inc, exp


SALES = dict(
    name='The Household Money Management Workbook', price='$14', tagline='A clear view of your income, bills, spending and monthly cash flow — a 50-page printable workbook plus a household budget spreadsheet.',
    cover_text='HOUSEHOLD MONEY MANAGEMENT WORKBOOK — 50 pages · Bills calendar · Subscriptions · Monthly budgets · Annual overview + spreadsheet',
    description="""Money feels calmer when you can see it. **The Household Money Management Workbook** gives your household one clear place for income, bills, subscriptions, spending and goals, with a simple monthly routine.

**The 50-page printable workbook includes:**
- A household financial overview and a financial document checklist
- A goal planner, a monthly income worksheet and a fixed expense register
- A monthly bills calendar, a subscription inventory and a recurring payment tracker
- A savings allocation worksheet
- **Twelve monthly budget pages**, variable expense trackers and weekly spending logs
- A monthly budget review and a planned vs actual analysis
- An expense reduction audit and an annual financial overview with category summary
- A year-end reflection, a plain-English money glossary and completed examples

**The household budget spreadsheet** includes:
- Editable currency, plus categories marked Fixed, Variable or Savings
- Income and expense logs with automatic monthly totals
- A **monthly dashboard** with income, expenses, savings, cash flow and budget remaining
- A **bill due-date tracker** where next due dates roll forward automatically
- A **subscription tracker** with monthly and annual cost and renewal dates
- An **annual overview** with charts

Comes in **blank, sample and Google Sheets–ready** versions.

It is an organizing tool, not financial advice. It does not recommend investments or promise savings.""",
    customer='Households, couples and individuals who want a simple, judgement-free system for bills, budgets and cash flow — beginners welcome.',
    benefits=['See all income and bills in one place', 'Know which bills are due and when', 'Find and review every subscription', 'Plan each month before it starts', 'Track spending in 10 minutes a week', 'Compare planned with actual spending',
              'Prepare for annual and quarterly bills', 'Divide savings into clear pots', 'Look back on the whole year', 'Paper and spreadsheet work together'],
    included=['50-page printable workbook (Letter & A4)', 'Fillable PDF version', 'Household financial overview', 'Financial document checklist', 'Goal planner (2 pages)', 'Monthly income worksheet', 'Fixed expense register', 'Monthly bills calendar',
              'Subscription inventory', 'Recurring payment tracker', 'Savings allocation worksheet', '12 monthly budget pages', 'Variable expense trackers & weekly spending logs', 'Monthly budget review', 'Planned vs actual analysis',
              'Expense reduction audit', 'Annual overview & category summary', 'Completed examples', 'Budget spreadsheet — blank, sample & Google Sheets–ready', 'Editable DOCX', 'Guide'],
    how=['Complete the set-up pages: overview, income, fixed expenses, bills, subscriptions.', 'Plan each month on a budget page or in the spreadsheet.', 'Log spending weekly.', 'Review monthly: actuals, review page, planned vs actual.', 'Use the annual overview at year end.'],
    faq=[('Is this financial advice?', 'No. It is an organizing tool. It does not recommend investments or promise savings.'), ('Which currency?', 'Any — set the symbol in the spreadsheet; the printables are currency-neutral.'),
         ('Does it work in Google Sheets?', 'A Google Sheets–ready copy (no charts) is included with step-by-step import instructions. It uses only standard functions available in Google Sheets; formulas were tested in LibreOffice Calc rather than inside Google Sheets, so check results after importing.'), ('Can I change categories?', 'Yes — edit them in Settings and mark each as Fixed, Variable or Savings.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Household Budget Workbook & Spreadsheet', 'Family Finance Organizer', 'Monthly Budget Planner Printable', 'Bills & Budget Binder', 'Money Management Planner'],
    keywords=['budget planner printable', 'household budget spreadsheet', 'bill tracker printable', 'monthly budget template', 'subscription tracker', 'finance planner', 'family budget binder', 'expense tracker printable', 'budget binder', 'cash flow planner'],
    pins=['The household budget binder that actually gets used', 'Monthly bills calendar (printable)', 'Find every subscription you pay for', 'Plan your month in 20 minutes', 'Fixed vs variable expenses explained', 'Sinking funds for annual bills',
          'Weekly spending log: 10 minutes a week', 'Planned vs actual: the monthly review', 'Annual money overview template', 'Budget spreadsheet with bill tracker'],
    carousels=['Set up your money binder in 5 steps', 'Bills calendar: never miss a due date', 'The subscription audit', 'Monthly budget walk-through', 'Inside the 50-page workbook'],
    ads=['Couple at kitchen table: "One clear place for household money."', 'Bills calendar page: "Every due date, at a glance."', 'Spreadsheet dashboard: "Your month in one view."', 'Subscription list: "What are you still paying for?"', 'Workbook stack: "50 pages. One calm system."'],
    hooks=['Do you know what leaves your account this month?', 'The 10-minute weekly money check-in.', 'Annual bills shouldn\'t be a surprise.', 'One page per month. That\'s it.', 'Money feels calmer when you can see it.'],
    upsells=['Debt Payoff Progress System (Product 14)', 'Ultimate Savings Goal System (Product 15)', 'Smart Grocery Budget Toolkit (Product 12)', 'Bundle: Personal Finance Organizer Collection'],
)


def build():
    P.setup()
    w = workbook()
    P.add_doc(w, 'Money_Management_Workbook', '50-page household money management workbook', docx=True, docx_desc='Editable workbook', fillable=True)
    qs = quickstart(P, T, 'Welcome! Start with the set-up pages in the workbook, or open the spreadsheet — or both. Paper for planning and reflection, spreadsheet for the maths.',
                    [('Set up', 'Overview, income, fixed expenses, bills, subscriptions.'), ('Plan the month', 'Monthly budget page or Budget sheet.'), ('Track weekly', 'Weekly log or Expenses sheet.'),
                     ('Review monthly', 'Monthly review and planned vs actual.'), ('Look back yearly', 'Annual overview.')],
                    [('Money_Management_Workbook_*.pdf', '50-page workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('*_EDITABLE_*.docx', 'Editable workbook'), ('Household_Budget_BLANK.xlsx', 'Your spreadsheet'),
                     ('Household_Budget_SAMPLE.xlsx', 'Filled example'), ('Household_Budget_GOOGLE_SHEETS_READY.xlsx', 'For Google Sheets')],
                    sheet_steps=[('Settings', 'Currency, tracking year, month to view, categories & types.'), ('Budget', 'Planned amount per category.'), ('Income / Expenses', 'Record transactions.'),
                                 ('Bills / Subscriptions', 'Next due dates calculate automatically.'), ('Dashboard / Annual Overview', 'Monthly and yearly totals with charts.')],
                    tips=['Pick one weekly check-in time', 'Use a cautious income figure if pay varies', 'Set aside monthly for annual bills', 'Review subscriptions every quarter', 'This is an organizing tool — not financial advice'], photo='fin1')
    P.add_doc(qs, 'Guide', 'Guide / quick start', instructions=True)
    P.render_docs()
    blank, samp, gsf = (P.path('SPREADSHEETS', f'Household_Budget_{t}.xlsx') for t in ('BLANK', 'SAMPLE', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); start, months, inc, exp = spreadsheet(True, samp); spreadsheet(False, gsf, gs=True)
    for f, dsc in [('BLANK', 'Household budget spreadsheet — blank'), ('SAMPLE', 'Household budget spreadsheet — sample data'), ('GOOGLE_SHEETS_READY', 'Google Sheets–ready copy (no charts)')]:
        P.add_file(f'SPREADSHEETS/Household_Budget_{f}.xlsx', dsc)
    today = dt.date.today(); m0 = dt.date(today.year, today.month, 1)
    typ = dict(EXP)
    ti = round(sum(a for d_, s, a, n in inc if d_.replace(day=1) == m0), 2)
    te = round(sum(a for d_, c, ds, a, p in exp if d_.replace(day=1) == m0 and typ[c] != 'Savings'), 2)
    ts = round(sum(a for d_, c, ds, a, p in exp if d_.replace(day=1) == m0 and typ[c] == 'Savings'), 2)
    gro = round(sum(a for d_, c, ds, a, p in exp if d_.replace(day=1) == m0 and c == 'Groceries'), 2)
    yi = round(sum(a for d_, s, a, n in inc), 2); yo = round(sum(a for d_, c, ds, a, p in exp), 2)
    sub_m = round(sum(c if b == 'Monthly' else c / 12 for _, _, c, b, _, _ in SUBS), 2)
    bills_m = round(sum(a / {'Monthly': 1, 'Quarterly': 3, 'Yearly': 12}[f] for _, _, a, f, _, _ in BILLS), 2)

    def nxt(day, off, k):
        f = first_due(today, day, off)
        while f < today:
            y, m = f.year, f.month + k
            while m > 12:
                m -= 12; y += 1
            f = dt.date(y, m, f.day)
        return f
    rent_next = nxt(1, -3, 1); water_next = nxt(8, -4, 3); car_next = nxt(20, -7, 12)
    near = lambda v0: (lambda v: v is not None and abs(float(v) - v0) < 0.01)
    serial = lambda dd: (dd - dt.date(1899, 12, 30)).days
    isdate = lambda dd: (lambda v: v is not None and (getattr(v, 'date', lambda: v)() == dd if hasattr(v, 'year') else abs(float(v) - serial(dd)) < 0.5))
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A6', near(ti), f'Income this month = {ti}'), ('Dashboard', 'D6', near(te), f'Expenses this month = {te}'), ('Dashboard', 'G6', near(ts), f'Savings = {ts}'),
                                    ('Dashboard', 'A9', near(ti - te - ts), 'Left over = income − expenses − savings'), ('Dashboard', 'A15', near(sub_m), f'Subscriptions per month = {sub_m}'), ('Dashboard', 'D15', near(bills_m), f'Bills monthly equiv = {bills_m}'),
                                    ('Dashboard', 'G15', near(yi - yo), f'Year-to-date left over = {round(yi - yo, 2)}'), ('Budget', 'D12', near(gro), f'Groceries actual = {gro}'), ('Annual Overview', 'B17', near(yi), f'Year income = {yi}'),
                                    ('Bills', 'F5', isdate(rent_next), f'Rent next due = {rent_next}'), ('Bills', 'F7', isdate(water_next), f'Water (quarterly) next due = {water_next}'), ('Bills', 'F11', isdate(car_next), f'Car insurance (yearly) next due = {car_next}'),
                                    ('Subscriptions', 'C59', near(7.99 + 35), 'Cancel/Review monthly = 42.99'), ('Expenses', 'G5', lambda v: v in ('Fixed', 'Savings', 'Variable'), 'Type lookup works')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A6', 0, 'Blank income 0'), ('Dashboard', 'A9', 0, 'Blank left over 0'), ('Annual Overview', 'B17', 0, 'Blank year 0')]))
    P.add_xlsx_test(test_xlsx(gsf, [('Dashboard', 'A6', 0, 'GS copy income 0')]))
    pg = w.find
    pv = Previews(P, T, ['fin2', 'fin1', 'fin7'], P.path('PDF', 'Money_Management_Workbook_US_LETTER.pdf'),
                  [pg('Household financial overview'), pg('Monthly income worksheet'), pg('Monthly bills calendar'), pg('Subscription inventory'), pg('Monthly budget — January'), pg('Weekly spending log (1'), pg('Planned versus actual'), pg('Annual financial overview'), pg('goal planner (1')],
                  ['50 pages', 'Bills calendar', 'Monthly dashboard', 'Google Sheets copy'],
                  ['Household financial overview', 'Income worksheet & fixed expense register', 'Monthly bills calendar', 'Subscription inventory', 'Recurring payment tracker', 'Savings allocation worksheet', '12 monthly budget pages',
                   'Weekly & variable spending logs', 'Monthly review & planned vs actual', 'Expense reduction audit', 'Annual overview', 'Spreadsheet: dashboard, bills & subscriptions'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Bills', max_rows=9, max_cols=10, start_row=4, title='Household_Budget.xlsx', col_w=[150, 150, 64, 76, 92, 84, 60, 80, 52, 82]),
                  labels={pg('Household financial overview'): 'Financial overview', pg('Monthly income worksheet'): 'Income worksheet', pg('Monthly bills calendar'): 'Bills calendar', pg('Subscription inventory'): 'Subscriptions',
                          pg('Monthly budget — January'): 'Monthly budget', pg('Weekly spending log (1'): 'Weekly log', pg('Planned versus actual'): 'Planned vs actual', pg('Annual financial overview'): 'Annual overview', pg('goal planner (1'): 'Goal planner',
                          'use_head': 'Money feels calmer when you can see it', 'use_sub': 'A 50-page workbook and a spreadsheet that does the maths.',
                          'files': [('PDF', '50-page workbook — Letter & A4'), ('PDF', 'Fillable workbook'), ('DOCX', 'Editable workbook'), ('XLSX', 'Budget spreadsheet + Google Sheets copy')]})
    pv.build()
    finish(P, 'A 50-page household money workbook plus a formula-tested budget spreadsheet (blank, sample and Google Sheets–ready) with a monthly dashboard, bill due-date tracker, subscription tracker and annual overview.',
           '1. Read the Guide.\n2. Explore `SPREADSHEETS/Household_Budget_SAMPLE.xlsx`, then use the BLANK copy.\n3. Print the workbook from `PDF/`.', SALES, compat=COMPAT,
           extra='Google Sheets: `Household_Budget_GOOGLE_SHEETS_READY.xlsx` omits charts; functions used are standard in Google Sheets. Formula-tested in LibreOffice, not inside Google Sheets itself. This product is an organizing tool — not financial or investment advice — and does not promise savings.')


if __name__ == '__main__':
    build()
