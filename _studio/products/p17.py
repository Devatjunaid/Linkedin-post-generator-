from products.common import *
import datetime as dt
import shutil
import os
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as L
from engine.xl import BOX
from engine.core import BUILD

T = Theme(head='Space Grotesk', body='Inter', paper='#FFFFFF', ink='#16202B', muted='#677382', accent='#2D5BFF', accent2='#FF7A45',
          soft='#EEF2FF', line='#DCE2F0', header='left', cb='square', head_weight=600, radius='8px', head_track='-0.02em', body_size='9.5pt')
P = Product(17, '17_FREELANCER_PROJECT_MANAGEMENT_SYSTEM', 'The Freelancer Project Management System',
            'A 15-tab spreadsheet that runs your freelance business — clients, projects, time, invoices and profit — plus an operating guide.', T, '$15', 'Freelancers & Business')

TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
M0 = dt.date(TODAY.year, TODAY.month, 1)

CLIENTS = [('Brightleaf Studio', 'Maya Patel', 'maya@brightleaf.example', 'United States', 'Design agency', 'Referral', 'Active', D(-200)),
           ('Northway Coaching', 'Tom Ellis', 'tom@northway.example', 'United Kingdom', 'Coaching', 'LinkedIn', 'Active', D(-160)),
           ('Harbour & Co Bakery', 'Grace Lin', 'grace@harbourco.example', 'Australia', 'Food & drink', 'Website', 'Active', D(-45)),
           ('Maple Ridge Dental', 'Dr. Sam Okafor', 'sam@mapleridge.example', 'Canada', 'Healthcare', 'Referral', 'Active', D(-20)),
           ('Fern Analytics', 'Priya Nair', 'priya@fern.example', 'United States', 'Software', 'Past client', 'Active', D(-300)),
           ('Oakline Interiors', 'Ben Carter', 'ben@oakline.example', 'United Kingdom', 'Interiors', 'Instagram', 'Past', D(-260))]

# id, name, client, start, due, pricing, fee, rate, status, completed, expenses
PROJECTS = [('P01', 'Website redesign', 'Brightleaf Studio', D(-60), D(10), 'Fixed', 4800, None, 'In progress', None, 120),
            ('P02', 'Brand identity', 'Northway Coaching', D(-90), D(-20), 'Fixed', 2500, None, 'Completed', D(-25), 60),
            ('P03', 'SEO retainer', 'Fern Analytics', D(-120), D(60), 'Hourly', 3000, 75, 'In progress', None, 0),
            ('P04', 'Menu & packaging design', 'Harbour & Co Bakery', D(-30), D(-3), 'Fixed', 1600, None, 'In progress', None, 85),
            ('P05', 'Booking landing page', 'Maple Ridge Dental', D(-10), D(5), 'Fixed', 1400, None, 'In progress', None, 40),
            ('P06', 'Social media templates', 'Oakline Interiors', D(-150), D(-100), 'Fixed', 900, None, 'Completed', D(-102), 0),
            ('P07', 'Annual report layout', 'Fern Analytics', D(7), D(45), 'Fixed', 1800, None, 'Not started', None, 0),
            ('P08', 'Email newsletter setup', 'Northway Coaching', D(-40), D(25), 'Hourly', 1200, 60, 'On hold', None, 0)]

# task, project, priority, due, status, completed
TASKS = [('Sitemap & wireframes', 'Website redesign', 'High', D(-40), 'Done', D(-42)), ('Homepage design', 'Website redesign', 'High', D(-20), 'Done', D(-21)),
         ('Inner page designs', 'Website redesign', 'High', D(-2), 'In progress', None), ('Build in CMS', 'Website redesign', 'Medium', D(6), 'To do', None),
         ('Launch checklist', 'Website redesign', 'Medium', D(10), 'To do', None),
         ('Logo concepts', 'Brand identity', 'High', D(-70), 'Done', D(-71)), ('Brand guidelines', 'Brand identity', 'Medium', D(-30), 'Done', D(-28)),
         ('Keyword research', 'SEO retainer', 'High', D(-100), 'Done', D(-101)), ('Monthly report', 'SEO retainer', 'Medium', D(3), 'To do', None),
         ('On-page fixes', 'SEO retainer', 'Medium', D(-5), 'In progress', None),
         ('Menu layout', 'Menu & packaging design', 'High', D(-15), 'Done', D(-16)), ('Packaging dielines', 'Menu & packaging design', 'High', D(-4), 'In progress', None),
         ('Print-ready files', 'Menu & packaging design', 'High', D(-3), 'To do', None),
         ('Wireframe', 'Booking landing page', 'High', D(-5), 'Done', D(-6)), ('Copy & design', 'Booking landing page', 'High', D(1), 'In progress', None),
         ('Booking form integration', 'Booking landing page', 'Medium', D(4), 'To do', None),
         ('Template set', 'Social media templates', 'High', D(-110), 'Done', D(-111)),
         ('Kickoff call', 'Annual report layout', 'Medium', D(8), 'To do', None),
         ('Audience list import', 'Email newsletter setup', 'Low', D(-12), 'Done', D(-12)), ('Welcome sequence', 'Email newsletter setup', 'Low', D(20), 'To do', None)]

MILESTONES = [('Website redesign', 'Design approved', D(-15), D(-14)), ('Website redesign', 'Site live', D(10), None), ('Menu & packaging design', 'Print files delivered', D(-3), None),
              ('Booking landing page', 'Page live', D(5), None), ('SEO retainer', 'Quarterly review', D(30), None), ('Annual report layout', 'First draft', D(30), None)]

DELIVERABLES = [('Website redesign', 'Homepage design', 'Figma', D(-20), D(-21), 'Yes'), ('Website redesign', 'Inner pages', 'Figma', D(-2), None, None),
                ('Brand identity', 'Logo files', 'SVG/PNG', D(-30), D(-29), 'Yes'), ('Brand identity', 'Brand guidelines', 'PDF', D(-25), D(-26), 'Yes'),
                ('Menu & packaging design', 'Menu', 'PDF', D(-12), D(-12), None), ('Booking landing page', 'Landing page design', 'Figma', D(3), None, None),
                ('SEO retainer', 'Monthly SEO report', 'PDF', D(3), None, None)]

REVISIONS = [('Website redesign', 'Homepage design', 1, D(-19), 'Change hero image and headline', 'Yes', 0, D(-17)),
             ('Brand identity', 'Logo files', 1, D(-60), 'Try a warmer colour palette', 'Yes', 0, D(-57)),
             ('Brand identity', 'Logo files', 3, D(-40), 'Extra icon set requested', 'No', 250, D(-35)),
             ('Menu & packaging design', 'Menu', 1, D(-8), 'Update prices and add allergen key', 'Yes', 0, None)]

MEETINGS = [(D(-61), 'Brightleaf Studio', 'Website redesign', 'Kickoff', 45, 'Maya, me', 'Agreed sitemap and launch date', 'Send wireframes', D(-45)),
            (D(-14), 'Brightleaf Studio', 'Website redesign', 'Review', 30, 'Maya, me', 'Design approved', 'Start build', None),
            (D(-9), 'Maple Ridge Dental', 'Booking landing page', 'Kickoff', 30, 'Dr. Okafor, me', 'Agreed page structure', 'Send copy draft', D(2)),
            (D(-6), 'Harbour & Co Bakery', 'Menu & packaging design', 'Feedback', 20, 'Grace, me', 'Price updates needed', 'Revise menu', D(-2))]


def time_entries():
    out = []
    plan = {'Website redesign': (-58, 9, 4.0), 'Brand identity': (-88, 6, 5.0), 'SEO retainer': (-118, 12, 3.0), 'Menu & packaging design': (-28, 5, 3.5),
            'Booking landing page': (-9, 3, 4.0), 'Social media templates': (-148, 3, 4.0), 'Email newsletter setup': (-38, 2, 2.5)}
    for proj, (start, n, hrs) in plan.items():
        step = max(1, (-start - 1) // n) if start < -n else 2
        for k in range(n):
            day = D(start + k * step)
            if day > TODAY:
                continue
            out.append((day, proj, 'Work session', hrs + (0.5 if k % 3 == 0 else 0), 'Yes'))
    out.append((D(-3), 'Website redesign', 'Admin & email', 1.0, 'No'))
    out.append((D(-1), 'SEO retainer', 'Monthly call', 1.0, 'Yes'))
    return sorted(out)


# number, issue, client, project, amount, terms
INVOICES = [('INV-1001', D(-150), 'Oakline Interiors', 'Social media templates', 900, 14), ('INV-1002', D(-90), 'Northway Coaching', 'Brand identity', 1250, 14),
            ('INV-1003', D(-60), 'Brightleaf Studio', 'Website redesign', 2400, 14), ('INV-1004', D(-25), 'Northway Coaching', 'Brand identity', 1500, 14),
            ('INV-1005', D(-31), 'Fern Analytics', 'SEO retainer', 1125, 30), ('INV-1006', D(-28), 'Harbour & Co Bakery', 'Menu & packaging design', 800, 14),
            ('INV-1007', D(-10), 'Maple Ridge Dental', 'Booking landing page', 700, 14), ('INV-1008', D(-2), 'Fern Analytics', 'SEO retainer', 900, 30)]
PAYMENTS = [(D(-140), 'INV-1001', 900, 'Bank transfer'), (D(-80), 'INV-1002', 1250, 'Bank transfer'), (D(-50), 'INV-1003', 2400, 'Card'),
            (D(-12), 'INV-1004', 1500, 'Bank transfer'), (D(-2), 'INV-1005', 1125, 'Bank transfer'), (D(-5), 'INV-1006', 300, 'PayPal'), (TODAY, 'INV-1007', 700, 'Card')]

LEADS = [(D(-12), 'Lucy Fox', 'Fox & Field Florists', 'Instagram', 'Website', 2200, 0.5, 'Proposal sent', D(-1)), (D(-6), 'Raj Mehta', 'Mehta Physio', 'Referral', 'Branding', 1800, 0.3, 'Contacted', D(2)),
         (D(-3), 'Chloe Martin', 'Bloom Yoga', 'Website', 'Landing page', 900, 0.2, 'New', None), (D(-30), 'Owen Hughes', 'Hughes Builders', 'LinkedIn', 'Website', 3500, 1.0, 'Won', None),
         (D(-25), 'Ana Silva', 'Silva Legal', 'Directory', 'Newsletter', 600, 0, 'Lost', None)]

N_P, N_T, N_L, N_TIME, N_INV, N_PAY = 50, 300, 200, 1000, 300, 400


def spreadsheet(sample, path, filt='All'):
    x = XL(accent='#2D5BFF', soft='#EEF2FF', ink='#16202B', accent2='#FF7A45')
    m0 = 'DATE(YEAR(TODAY()),MONTH(TODAY()),1)'
    x.instructions('Freelancer Project Management System', 'One workbook to run your freelance business: leads, clients, projects, tasks, milestones, deliverables, revisions, meetings, time, invoices, payments, revenue and profitability.', [
        ('Set up (10 minutes)', ['1. Settings: enter your default hourly rate and your target effective hourly rate.', '2. Clients: add your clients (one row each).',
                                 '3. Projects: add each project, choose the client from the dropdown, pricing (Fixed or Hourly), fee or budget, dates and status.',
                                 '4. From then on, log tasks, time, invoices and payments as they happen. Everything else calculates automatically.']),
        ('Daily & weekly use', ['Tasks — overdue tasks turn red; tasks due within 2 days turn amber.', 'Time Tracking — log hours; billable value uses the project hourly rate, or your default rate.',
                                'Invoice Register — due date, amount paid, balance and status (PAID / PART-PAID / DUE / OVERDUE) update from the Payments tab.',
                                'Dashboard — choose a client in the filter cell (B4) to see only that client, or "All". Every table also has filter arrows in its header row.']),
        ('Automatic indicators', ['Projects: progress % (tasks done ÷ tasks), days left, and an alert: OVERDUE, DUE SOON (7 days), ON TRACK, ON HOLD or DONE.',
                                  'Leads: follow-up alerts. Milestones & Deliverables: LATE / OVERDUE / DUE SOON. Project Archive lists completed projects automatically.',
                                  'Profitability: revenue (invoiced), expenses, profit, margin and effective hourly rate vs your target rate.']),
        ('Good to know', ['Light-yellow cells are inputs. White cells calculate — avoid typing over them.', 'Type project and client names exactly as listed (the dropdowns help). Revenue figures are plain numbers in any currency.',
                          'Do not sort the Projects tab while the Profitability tab is in use — Profitability mirrors Projects row by row. Use the filter arrows instead.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. Functions: SUMIFS, COUNTIFS, INDEX, MATCH, SMALL, IFERROR, EDATE, TODAY. Google Sheets supports these functions; it was not tested inside Google Sheets — check charts after import.'])])

    S = x.sheet('Settings', 'Settings', 'Your defaults.', widths=[34, 16, 50])
    for i, (lab, val, note) in enumerate([('Your name / business', 'Your Business' if sample else None, ''), ('Currency symbol (for your reference)', '$' if sample else None, 'Amounts are plain numbers'),
                                          ('Default hourly rate', 60, 'Used for time entries on projects without an hourly rate'), ('Target effective hourly rate', 55, 'Profitability compares each project with this'),
                                          ('Due-soon warning (days)', 7, 'Projects, milestones and deliverables')]):
        S.cell(row=4 + i, column=1, value=lab).font = Font(bold=True)
        S.cell(row=4 + i, column=2, value=val); S.cell(row=4 + i, column=3, value=note)
    x.grid(S, 4, 8, 1, 3, inputs={2})
    x.label(S, 'A11', 'Lists (edit to suit you)')
    lists = {'Project status': ['Not started', 'In progress', 'On hold', 'Completed', 'Cancelled'], 'Task status': ['To do', 'In progress', 'Done'], 'Priority': ['High', 'Medium', 'Low'],
             'Lead stage': ['New', 'Contacted', 'Proposal sent', 'Won', 'Lost']}

    C = x.sheet('Clients', 'Client Database', 'One row per client.', widths=[24, 18, 28, 16, 16, 14, 11, 12, 10, 10, 13, 13, 13, 10, 30])
    x.headers(C, 4, ['Client', 'Contact', 'Email', 'Country', 'Industry', 'Source', 'Status', 'Client since', 'Projects', 'Active', 'Invoiced', 'Paid', 'Outstanding', 'Hours', 'Notes'])
    if sample:
        for i, c in enumerate(CLIENTS):
            x.put(C, 5 + i, 1, [list(c)])
    for r in range(5, 105):
        C[f'I{r}'] = f'=IF(A{r}="","",COUNTIF(Projects!$C$5:$C${4+N_P},A{r}))'
        C[f'J{r}'] = f'=IF(A{r}="","",COUNTIFS(Projects!$C$5:$C${4+N_P},A{r},Projects!$I$5:$I${4+N_P},"In progress"))'
        C[f'K{r}'] = f'=IF(A{r}="","",SUMIFS(Invoices!$E$5:$E${4+N_INV},Invoices!$C$5:$C${4+N_INV},A{r}))'
        C[f'L{r}'] = f'=IF(A{r}="","",SUMIFS(Payments!$C$5:$C${4+N_PAY},Payments!$E$5:$E${4+N_PAY},A{r}))'
        C[f'M{r}'] = f'=IF(A{r}="","",K{r}-L{r})'
        C[f'N{r}'] = f'=IF(A{r}="","",SUMIFS(Time!$D$5:$D${4+N_TIME},Time!$I$5:$I${4+N_TIME},A{r}))'
    x.grid(C, 5, 104, 1, 15, inputs={1, 2, 3, 4, 5, 6, 7, 8, 15}, fmt={8: 'dd mmm yyyy', 11: '#,##0.00', 12: '#,##0.00', 13: '#,##0.00', 14: '0.0'})
    x.dv_list(C, 'G5:G104', ['Active', 'Past', 'Prospect']); x.dv_date(C, 'H5:H104')
    x.cf(C, 'M5:M104', 'AND(ISNUMBER(M5),M5>0)', 'FFF1E8', 'C2501C', bold=True)
    C.freeze_panes = 'B5'; C.auto_filter.ref = 'A4:O104'

    L_ = x.sheet('Leads', 'Lead Tracker', 'Track enquiries until they are won or lost.', widths=[12, 18, 24, 13, 16, 12, 11, 12, 15, 14, 16, 30])
    x.headers(L_, 4, ['Date', 'Name', 'Company', 'Source', 'Service', 'Est. value', 'Probability', 'Weighted value', 'Stage', 'Next follow-up', 'Follow-up alert', 'Notes'])
    if sample:
        for i, l in enumerate(LEADS):
            x.put(L_, 5 + i, 1, [list(l[:7])]); x.put(L_, 5 + i, 9, [list(l[7:])])
    for r in range(5, 5 + N_L):
        L_[f'H{r}'] = f'=IF(B{r}="","",N(F{r})*N(G{r}))'
        L_[f'K{r}'] = f'=IF(B{r}="","",IF(OR(I{r}="Won",I{r}="Lost"),"",IF(J{r}="","NO FOLLOW-UP SET",IF(J{r}<TODAY(),"OVERDUE",IF(J{r}=TODAY(),"TODAY",IF(J{r}-TODAY()<=3,"SOON",""))))))'
    x.grid(L_, 5, 4 + N_L, 1, 12, inputs={1, 2, 3, 4, 5, 6, 7, 9, 10, 12}, fmt={1: 'dd mmm yyyy', 6: '#,##0', 7: '0%', 8: '#,##0', 10: 'dd mmm yyyy'})
    x.dv_list(L_, f'I5:I{4+N_L}', lists['Lead stage']); x.dv_num(L_, f'G5:G{4+N_L}', 0, 1); x.dv_date(L_, f'A5:A{4+N_L}'); x.dv_date(L_, f'J5:J{4+N_L}')
    x.dv_list(L_, f'D5:D{4+N_L}', ['Referral', 'Website', 'LinkedIn', 'Instagram', 'Directory', 'Past client', 'Cold outreach', 'Other'])
    for v, f, fo in [('OVERDUE', 'FDE2DC', 'B5422B'), ('TODAY', 'FFF1D6', '9A6A10'), ('SOON', 'FFF1D6', '9A6A10')]:
        x.cf(L_, f'K5:K{4+N_L}', f'K5="{v}"', f, fo, bold=True)
    x.cf(L_, f'I5:I{4+N_L}', 'I5="Won"', 'E3F6EA', '1E7B46', bold=True); x.cf(L_, f'I5:I{4+N_L}', 'I5="Lost"', 'F0F0F0', '888888')
    L_.freeze_panes = 'C5'; L_.auto_filter.ref = f'A4:L{4+N_L}'

    Pj = x.sheet('Projects', 'Project Tracker', 'One row per project. Progress, alerts, hours and invoicing update automatically.',
                 widths=[7, 26, 22, 12, 12, 9, 11, 9, 12, 12, 10, 7, 7, 10, 9, 12, 9, 12, 12, 4, 4])
    x.headers(Pj, 4, ['ID', 'Project', 'Client', 'Start', 'Due', 'Pricing', 'Fee / budget', 'Hourly rate', 'Status', 'Completed on', 'Expenses', 'Tasks', 'Done', 'Progress', 'Days left', 'Alert', 'Hours', 'Invoiced', 'Paid', '', ''])
    if sample:
        for i, p in enumerate(PROJECTS):
            x.put(Pj, 5 + i, 1, [list(p)])
    R = lambda col, n=N_P: f'{col}$5:${col}${4+n}'
    for r in range(5, 5 + N_P):
        Pj[f'L{r}'] = f'=IF(B{r}="","",COUNTIF(Tasks!$B$5:$B${4+N_T},B{r}))'
        Pj[f'M{r}'] = f'=IF(B{r}="","",COUNTIFS(Tasks!$B$5:$B${4+N_T},B{r},Tasks!$E$5:$E${4+N_T},"Done"))'
        Pj[f'N{r}'] = f'=IF(B{r}="","",IF(I{r}="Completed",1,IF(L{r}=0,0,M{r}/L{r})))'
        Pj[f'O{r}'] = f'=IF(OR(B{r}="",E{r}=""),"",IF(OR(I{r}="Completed",I{r}="Cancelled"),"",E{r}-TODAY()))'
        Pj[f'P{r}'] = (f'=IF(B{r}="","",IF(I{r}="Completed","DONE",IF(I{r}="Cancelled","CANCELLED",IF(I{r}="On hold","ON HOLD",IF(O{r}="","",'
                       f'IF(O{r}<0,"OVERDUE",IF(O{r}<=Settings!$B$8,"DUE SOON","ON TRACK")))))))')
        Pj[f'Q{r}'] = f'=IF(B{r}="","",SUMIFS(Time!$D$5:$D${4+N_TIME},Time!$B$5:$B${4+N_TIME},B{r}))'
        Pj[f'R{r}'] = f'=IF(B{r}="","",SUMIFS(Invoices!$E$5:$E${4+N_INV},Invoices!$D$5:$D${4+N_INV},B{r}))'
        Pj[f'S{r}'] = f'=IF(B{r}="","",SUMIFS(Invoices!$H$5:$H${4+N_INV},Invoices!$D$5:$D${4+N_INV},B{r}))'
        Pj[f'T{r}'] = f'=IF(AND(B{r}<>"",I{r}="Completed"),ROW(),"")'
        Pj[f'U{r}'] = f'=IF(B{r}="","",IF(OR(Dashboard!$B$4="",Dashboard!$B$4="All",C{r}=Dashboard!$B$4),ROW(),""))'
    x.grid(Pj, 5, 4 + N_P, 1, 21, inputs={1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
           fmt={4: 'dd mmm yy', 5: 'dd mmm yy', 7: '#,##0', 8: '#,##0', 10: 'dd mmm yy', 11: '#,##0', 14: '0%', 15: '0', 17: '0.0', 18: '#,##0', 19: '#,##0'})
    Pj.column_dimensions['T'].hidden = True; Pj.column_dimensions['U'].hidden = True
    x.dv_list(Pj, f'C5:C{4+N_P}', formula='Clients!$A$5:$A$104'); x.dv_list(Pj, f'F5:F{4+N_P}', ['Fixed', 'Hourly', 'Retainer'])
    x.dv_list(Pj, f'I5:I{4+N_P}', lists['Project status']); x.dv_date(Pj, f'D5:E{4+N_P}'); x.dv_date(Pj, f'J5:J{4+N_P}')
    x.bar(Pj, f'N5:N{4+N_P}', '2D5BFF')
    for v, f, fo in [('OVERDUE', 'FDE2DC', 'B5422B'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('ON TRACK', 'E3F6EA', '1E7B46'), ('DONE', 'EEF2FF', '2D5BFF'), ('ON HOLD', 'F0F0F0', '666666')]:
        x.cf(Pj, f'P5:P{4+N_P}', f'P5="{v}"', f, fo, bold=True)
    x.cf(Pj, f'A5:K{4+N_P}', '$P5="OVERDUE"', 'FFF5F3')
    Pj.freeze_panes = 'C5'; Pj.auto_filter.ref = f'A4:S{4+N_P}'

    Tk = x.sheet('Tasks', 'Task Manager', 'Overdue tasks are highlighted automatically.', widths=[32, 26, 22, 10, 12, 12, 13, 13, 30])
    x.headers(Tk, 4, ['Task', 'Project', 'Client', 'Priority', 'Status', 'Due', 'Completed on', 'Alert', 'Notes'])
    if sample:
        for i, (t, p, pr, due, st, comp) in enumerate(TASKS):
            x.put(Tk, 5 + i, 1, [[t, p]]); x.put(Tk, 5 + i, 4, [[pr, st, due, comp]])
    for r in range(5, 5 + N_T):
        Tk[f'C{r}'] = f'=IF(B{r}="","",IFERROR(INDEX(Projects!$C$5:$C${4+N_P},MATCH(B{r},Projects!$B$5:$B${4+N_P},0)),"Unknown project"))'
        Tk[f'H{r}'] = f'=IF(A{r}="","",IF(E{r}="Done","DONE",IF(F{r}="","",IF(F{r}<TODAY(),"OVERDUE",IF(F{r}-TODAY()<=2,"DUE SOON","")))))'
    x.grid(Tk, 5, 4 + N_T, 1, 9, inputs={1, 2, 4, 5, 6, 7, 9}, fmt={6: 'dd mmm yy', 7: 'dd mmm yy'})
    x.dv_list(Tk, f'B5:B{4+N_T}', formula=f'Projects!$B$5:$B${4+N_P}'); x.dv_list(Tk, f'D5:D{4+N_T}', lists['Priority']); x.dv_list(Tk, f'E5:E{4+N_T}', lists['Task status'])
    x.dv_date(Tk, f'F5:G{4+N_T}')
    x.cf(Tk, f'A5:I{4+N_T}', '$H5="OVERDUE"', 'FDE2DC', 'B5422B'); x.cf(Tk, f'A5:I{4+N_T}', '$H5="DUE SOON"', 'FFF1D6', '9A6A10'); x.cf(Tk, f'A5:I{4+N_T}', '$H5="DONE"', 'F4F6FA', '9AA3AF')
    Tk.freeze_panes = 'B5'; Tk.auto_filter.ref = f'A4:I{4+N_T}'

    def status_sheet(name, title, sub, hdr, widths, rows, n, inputs, fmt, formulas, cf_col, cfs, dvs):
        ws = x.sheet(name, title, sub, widths=widths)
        x.headers(ws, 4, hdr)
        for i, row in enumerate(rows if sample else []):
            for k, v in enumerate(row):
                if v is not None:
                    ws.cell(row=5 + i, column=1 + k, value=v)
        for r in range(5, 5 + n):
            for col, f in formulas.items():
                ws[f'{col}{r}'] = f.format(r=r)
        x.grid(ws, 5, 4 + n, 1, len(hdr), inputs=inputs, fmt=fmt)
        for v, f, fo in cfs:
            x.cf(ws, f'{cf_col}5:{cf_col}{4+n}', f'{cf_col}5="{v}"', f, fo, bold=True)
        x.dv_list(ws, f'A5:A{4+n}', formula=f'Projects!$B$5:$B${4+N_P}')
        for rng, kind, items in dvs:
            (x.dv_date(ws, rng.format(n=4 + n)) if kind == 'date' else x.dv_list(ws, rng.format(n=4 + n), items))
        ws.freeze_panes = 'B5'; ws.auto_filter.ref = f'A4:{L(len(hdr))}{4+n}'
        return ws

    RED, AMB, GRN, BLU = ('FDE2DC', 'B5422B'), ('FFF1D6', '9A6A10'), ('E3F6EA', '1E7B46'), ('EEF2FF', '2D5BFF')
    status_sheet('Milestones', 'Project Milestones', 'Key dates for each project.', ['Project', 'Milestone', 'Due', 'Completed on', 'Status', 'Days left', 'Notes'], [26, 28, 12, 13, 13, 10, 30],
                 [list(m) for m in MILESTONES], 150, {1, 2, 3, 4, 7}, {3: 'dd mmm yy', 4: 'dd mmm yy', 6: '0'},
                 {'E': '=IF(B{r}="","",IF(D{r}<>"","DONE",IF(C{r}="","",IF(C{r}<TODAY(),"LATE",IF(C{r}-TODAY()<=Settings!$B$8,"DUE SOON","UPCOMING")))))',
                  'F': '=IF(OR(B{r}="",C{r}="",D{r}<>""),"",C{r}-TODAY())'}, 'E', [('LATE', *RED), ('DUE SOON', *AMB), ('DONE', *GRN), ('UPCOMING', *BLU)], [('C5:D{n}', 'date', None)])
    status_sheet('Deliverables', 'Deliverables Tracker', 'What you owe each client — and whether it is approved.', ['Project', 'Deliverable', 'Format', 'Due', 'Sent on', 'Approved?', 'Status', 'Notes'],
                 [26, 26, 12, 12, 12, 11, 20, 28], [list(d_) for d_ in DELIVERABLES], 200, {1, 2, 3, 4, 5, 6, 8}, {4: 'dd mmm yy', 5: 'dd mmm yy'},
                 {'G': '=IF(B{r}="","",IF(F{r}="Yes","APPROVED",IF(E{r}<>"","AWAITING APPROVAL",IF(D{r}="","IN PROGRESS",IF(D{r}<TODAY(),"OVERDUE",IF(D{r}-TODAY()<=Settings!$B$8,"DUE SOON","IN PROGRESS"))))))'},
                 'G', [('OVERDUE', *RED), ('DUE SOON', *AMB), ('APPROVED', *GRN), ('AWAITING APPROVAL', *BLU)], [('D5:E{n}', 'date', None), ('F5:F{n}', 'list', ['Yes', 'No'])])
    status_sheet('Revisions', 'Revision Tracker', 'Log every revision request — and whether it is in scope.', ['Project', 'Deliverable', 'Round', 'Requested', 'Change requested', 'In scope?', 'Extra fee', 'Completed on', 'Status', 'Days to complete'],
                 [26, 22, 8, 12, 36, 10, 10, 13, 10, 12], [list(v) for v in REVISIONS], 200, {1, 2, 3, 4, 5, 6, 7, 8}, {4: 'dd mmm yy', 7: '#,##0', 8: 'dd mmm yy', 10: '0'},
                 {'I': '=IF(AND(A{r}="",E{r}=""),"",IF(H{r}<>"","DONE","OPEN"))', 'J': '=IF(AND(ISNUMBER(D{r}),ISNUMBER(H{r})),H{r}-D{r},"")'},
                 'I', [('OPEN', *AMB), ('DONE', *GRN)], [('D5:D{n}', 'date', None), ('H5:H{n}', 'date', None), ('F5:F{n}', 'list', ['Yes', 'No'])])
    Mt = x.sheet('Meetings', 'Meeting Log', 'Calls and meetings, decisions and follow-ups.', widths=[12, 22, 24, 12, 9, 20, 34, 28, 13, 14])
    x.headers(Mt, 4, ['Date', 'Client', 'Project', 'Type', 'Minutes', 'Attendees', 'Notes & decisions', 'Actions', 'Follow-up by', 'Follow-up alert'])
    if sample:
        for i, m in enumerate(MEETINGS):
            x.put(Mt, 5 + i, 1, [[v if v is not None else None for v in m]])
    for r in range(5, 305):
        Mt[f'J{r}'] = f'=IF(OR(A{r}="",I{r}=""),"",IF(I{r}<TODAY(),"CHECK",IF(I{r}-TODAY()<=2,"SOON","")))'
    x.grid(Mt, 5, 304, 1, 10, inputs={1, 2, 3, 4, 5, 6, 7, 8, 9}, fmt={1: 'dd mmm yy', 9: 'dd mmm yy'})
    x.dv_list(Mt, 'B5:B304', formula='Clients!$A$5:$A$104'); x.dv_list(Mt, 'C5:C304', formula=f'Projects!$B$5:$B${4+N_P}')
    x.dv_list(Mt, 'D5:D304', ['Discovery', 'Kickoff', 'Review', 'Feedback', 'Check-in', 'Handover', 'Other']); x.dv_date(Mt, 'A5:A304'); x.dv_date(Mt, 'I5:I304')
    x.cf(Mt, 'J5:J304', 'J5="CHECK"', *RED, bold=True); x.cf(Mt, 'J5:J304', 'J5="SOON"', *AMB, bold=True)
    Mt.freeze_panes = 'B5'; Mt.auto_filter.ref = 'A4:J304'

    Tm = x.sheet('Time', 'Time Tracking', 'Log hours as you work. Rate = project hourly rate, or your default rate.', widths=[12, 26, 28, 8, 9, 9, 11, 11, 22])
    x.headers(Tm, 4, ['Date', 'Project', 'Description', 'Hours', 'Billable', 'Rate', 'Value', 'Month', 'Client'])
    if sample:
        for i, e in enumerate(time_entries()):
            x.put(Tm, 5 + i, 1, [list(e)])
    for r in range(5, 5 + N_TIME):
        Tm[f'F{r}'] = f'=IF(B{r}="","",IFERROR(IF(N(INDEX(Projects!$H$5:$H${4+N_P},MATCH(B{r},Projects!$B$5:$B${4+N_P},0)))>0,INDEX(Projects!$H$5:$H${4+N_P},MATCH(B{r},Projects!$B$5:$B${4+N_P},0)),Settings!$B$6),Settings!$B$6))'
        Tm[f'G{r}'] = f'=IF(B{r}="","",IF(E{r}="Yes",N(D{r})*F{r},0))'
        Tm[f'H{r}'] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
        Tm[f'I{r}'] = f'=IF(B{r}="","",IFERROR(INDEX(Projects!$C$5:$C${4+N_P},MATCH(B{r},Projects!$B$5:$B${4+N_P},0)),""))'
    x.grid(Tm, 5, 4 + N_TIME, 1, 9, inputs={1, 2, 3, 4, 5}, fmt={1: 'dd mmm yy', 4: '0.00', 6: '#,##0', 7: '#,##0.00', 8: 'mmm yyyy'})
    x.dv_list(Tm, f'B5:B{4+N_TIME}', formula=f'Projects!$B$5:$B${4+N_P}'); x.dv_list(Tm, f'E5:E{4+N_TIME}', ['Yes', 'No']); x.dv_date(Tm, f'A5:A{4+N_TIME}'); x.dv_num(Tm, f'D5:D{4+N_TIME}', 0, 24)
    Tm.freeze_panes = 'B5'; Tm.auto_filter.ref = f'A4:I{4+N_TIME}'

    Iv = x.sheet('Invoices', 'Invoice Register', 'Status updates automatically from the Payments tab.', widths=[12, 12, 22, 26, 11, 8, 12, 11, 11, 12, 10, 4])
    x.headers(Iv, 4, ['Invoice #', 'Issued', 'Client', 'Project', 'Amount', 'Terms (days)', 'Due', 'Paid', 'Balance', 'Status', 'Days overdue', ''])
    if sample:
        for i, v in enumerate(INVOICES):
            x.put(Iv, 5 + i, 1, [list(v[:5])]); Iv.cell(row=5 + i, column=6, value=v[5])
    for r in range(5, 5 + N_INV):
        Iv[f'G{r}'] = f'=IF(OR(A{r}="",B{r}=""),"",B{r}+N(F{r}))'
        Iv[f'H{r}'] = f'=IF(A{r}="","",SUMIFS(Payments!$C$5:$C${4+N_PAY},Payments!$B$5:$B${4+N_PAY},A{r}))'
        Iv[f'I{r}'] = f'=IF(A{r}="","",N(E{r})-H{r})'
        Iv[f'J{r}'] = f'=IF(A{r}="","",IF(I{r}<=0.005,"PAID",IF(AND(ISNUMBER(G{r}),G{r}<TODAY()),"OVERDUE",IF(H{r}>0,"PART-PAID","DUE"))))'
        Iv[f'K{r}'] = f'=IF(J{r}="OVERDUE",TODAY()-G{r},"")'
        Iv[f'L{r}'] = f'=IF(B{r}="","",DATE(YEAR(B{r}),MONTH(B{r}),1))'
    x.grid(Iv, 5, 4 + N_INV, 1, 12, inputs={1, 2, 3, 4, 5, 6}, fmt={2: 'dd mmm yy', 5: '#,##0.00', 7: 'dd mmm yy', 8: '#,##0.00', 9: '#,##0.00', 11: '0', 12: 'mmm yy'})
    Iv.column_dimensions['L'].hidden = True
    x.dv_list(Iv, f'C5:C{4+N_INV}', formula='Clients!$A$5:$A$104'); x.dv_list(Iv, f'D5:D{4+N_INV}', formula=f'Projects!$B$5:$B${4+N_P}'); x.dv_date(Iv, f'B5:B{4+N_INV}')
    for v, f, fo in [('OVERDUE', *RED), ('PART-PAID', *AMB), ('DUE', *BLU), ('PAID', *GRN)]:
        x.cf(Iv, f'J5:J{4+N_INV}', f'J5="{v}"', f, fo, bold=True)
    Iv.freeze_panes = 'B5'; Iv.auto_filter.ref = f'A4:K{4+N_INV}'

    Py = x.sheet('Payments', 'Payment Tracking', 'Record each payment against an invoice number.', widths=[12, 12, 12, 16, 22, 11, 30])
    x.headers(Py, 4, ['Date', 'Invoice #', 'Amount', 'Method', 'Client', 'Month', 'Notes'])
    if sample:
        for i, p in enumerate(PAYMENTS):
            x.put(Py, 5 + i, 1, [list(p)])
    for r in range(5, 5 + N_PAY):
        Py[f'E{r}'] = f'=IF(B{r}="","",IFERROR(INDEX(Invoices!$C$5:$C${4+N_INV},MATCH(B{r},Invoices!$A$5:$A${4+N_INV},0)),"Unknown invoice"))'
        Py[f'F{r}'] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
    x.grid(Py, 5, 4 + N_PAY, 1, 7, inputs={1, 2, 3, 4, 7}, fmt={1: 'dd mmm yy', 3: '#,##0.00', 6: 'mmm yy'})
    x.dv_list(Py, f'B5:B{4+N_PAY}', formula=f'Invoices!$A$5:$A${4+N_INV}'); x.dv_list(Py, f'D5:D{4+N_PAY}', ['Bank transfer', 'Card', 'PayPal', 'Stripe', 'Cheque', 'Cash', 'Other']); x.dv_date(Py, f'A5:A{4+N_PAY}')
    x.cf(Py, f'E5:E{4+N_PAY}', 'E5="Unknown invoice"', *RED)
    Py.freeze_panes = 'A5'; Py.auto_filter.ref = f'A4:G{4+N_PAY}'

    Mo = x.sheet('Monthly Revenue', 'Monthly Revenue', 'Rolling 12 months, updated automatically.', widths=[12, 13, 13, 13, 13, 14, 4])
    x.headers(Mo, 4, ['Month', 'Invoiced', 'Received', 'Billable hours', 'Total hours', 'Billable value'])
    for i in range(12):
        r = 5 + i
        Mo[f'A{r}'] = f'=EDATE({m0},{i - 11})'
        Mo[f'B{r}'] = f'=SUMIFS(Invoices!$E$5:$E${4+N_INV},Invoices!$L$5:$L${4+N_INV},A{r})'
        Mo[f'C{r}'] = f'=SUMIFS(Payments!$C$5:$C${4+N_PAY},Payments!$F$5:$F${4+N_PAY},A{r})'
        Mo[f'D{r}'] = f'=SUMIFS(Time!$D$5:$D${4+N_TIME},Time!$H$5:$H${4+N_TIME},A{r},Time!$E$5:$E${4+N_TIME},"Yes")'
        Mo[f'E{r}'] = f'=SUMIFS(Time!$D$5:$D${4+N_TIME},Time!$H$5:$H${4+N_TIME},A{r})'
        Mo[f'F{r}'] = f'=SUMIFS(Time!$G$5:$G${4+N_TIME},Time!$H$5:$H${4+N_TIME},A{r})'
    Mo['A17'] = 'Total'; Mo['A17'].font = Font(bold=True)
    for c in 'BCDEF':
        Mo[f'{c}17'] = f'=SUM({c}5:{c}16)'; Mo[f'{c}17'].font = Font(bold=True)
    x.grid(Mo, 5, 17, 1, 6, fmt={1: 'mmm yyyy', 2: '#,##0', 3: '#,##0', 4: '0.0', 5: '0.0', 6: '#,##0'})
    x.chart(Mo, 'col', 'H4', Reference(Mo, min_col=2, max_col=3, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Invoiced vs received', w=18, hgt=8)
    x.chart(Mo, 'line', 'H21', Reference(Mo, min_col=4, max_col=5, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Hours per month', w=18, hgt=7)

    Pf = x.sheet('Profitability', 'Project Profitability', 'Mirrors the Projects tab. Revenue = amount invoiced so far.', widths=[26, 22, 10, 12, 11, 9, 12, 10, 13, 12, 15])
    x.headers(Pf, 4, ['Project', 'Client', 'Pricing', 'Revenue', 'Expenses', 'Hours', 'Profit', 'Margin', 'Effective rate', 'Target rate', 'vs target'])
    for i in range(N_P):
        r, pr = 5 + i, 5 + i
        Pf[f'A{r}'] = f'=IF(Projects!B{pr}="","",Projects!B{pr})'
        Pf[f'B{r}'] = f'=IF(A{r}="","",Projects!C{pr})'
        Pf[f'C{r}'] = f'=IF(A{r}="","",Projects!F{pr})'
        Pf[f'D{r}'] = f'=IF(A{r}="","",Projects!R{pr})'
        Pf[f'E{r}'] = f'=IF(A{r}="","",N(Projects!K{pr}))'
        Pf[f'F{r}'] = f'=IF(A{r}="","",Projects!Q{pr})'
        Pf[f'G{r}'] = f'=IF(A{r}="","",D{r}-E{r})'
        Pf[f'H{r}'] = f'=IF(OR(A{r}="",N(D{r})=0),"",G{r}/D{r})'
        Pf[f'I{r}'] = f'=IF(OR(A{r}="",N(F{r})=0),"",G{r}/F{r})'
        Pf[f'J{r}'] = f'=IF(A{r}="","",Settings!$B$7)'
        Pf[f'K{r}'] = f'=IF(OR(I{r}="",D{r}=0),"",IF(I{r}>=J{r},"ABOVE TARGET","BELOW TARGET"))'
    x.grid(Pf, 5, 4 + N_P, 1, 11, fmt={4: '#,##0', 5: '#,##0', 6: '0.0', 7: '#,##0', 8: '0%', 9: '#,##0.00', 10: '#,##0'})
    x.cf(Pf, f'K5:K{4+N_P}', 'K5="ABOVE TARGET"', *GRN, bold=True); x.cf(Pf, f'K5:K{4+N_P}', 'K5="BELOW TARGET"', *AMB, bold=True)
    x.cf(Pf, f'G5:G{4+N_P}', 'AND(ISNUMBER(G5),G5<0)', *RED)
    Pf.freeze_panes = 'B5'; Pf.auto_filter.ref = f'A4:K{4+N_P}'

    Ar = x.sheet('Project Archive', 'Project Completion Archive', 'Completed projects are listed here automatically (status = Completed).', widths=[26, 22, 12, 13, 12, 10, 12, 13])
    x.headers(Ar, 4, ['Project', 'Client', 'Started', 'Completed on', 'Revenue', 'Hours', 'Profit', 'Effective rate'])
    for i in range(N_P):
        r = 5 + i
        k = f'SMALL(Projects!$T$5:$T${4+N_P},{i + 1})'
        for col, src in zip('ABCDEFGH', ['B', 'C', 'D', 'J', 'R', 'Q', None, None]):
            if src:
                Ar[f'{col}{r}'] = f'=IFERROR(INDEX(Projects!${src}:${src},{k}),"")'
        Ar[f'G{r}'] = f'=IF(A{r}="","",IFERROR(INDEX(Profitability!$G:$G,{k}),""))'
        Ar[f'H{r}'] = f'=IF(A{r}="","",IFERROR(INDEX(Profitability!$I:$I,{k}),""))'
    x.grid(Ar, 5, 4 + N_P, 1, 8, fmt={3: 'dd mmm yy', 4: 'dd mmm yy', 5: '#,##0', 6: '0.0', 7: '#,##0', 8: '#,##0.00'})
    x.label(Ar, 'J4', 'Lessons learned? Use the printable Project Closure Checklist.', size=9, bold=False, italic=True, color='777777')

    Db = x.sheet('Dashboard', 'Freelance Dashboard', None, widths=[26, 16, 4, 26, 16, 4, 26, 16, 4, 16, 10, 4])
    Db['A4'] = 'Filter by client ▸'; Db['A4'].font = Font(bold=True, color='2D5BFF', size=11)
    Db['B4'] = filt; Db['B4'].fill = x.input_fill; Db['B4'].font = Font(bold=True, size=11); Db['B4'].border = BOX
    Db.merge_cells('B4:D4')
    x.dv_list(Db, 'B4', formula='Clients!$A$4:$A$104', prompt='Choose a client, or type All')
    Db['A2'] = 'Choose a client in the yellow cell (or "All"). Updated ' + ''; Db['A2'] = None
    Db['L4'] = '=IF(OR(B4="",B4="All",B4="Client"),"*",B4)'; Db['L4'].font = Font(color='FFFFFF')
    Db['E4'] = '=IF(L4="*","Showing all clients","Showing: "&B4)'; Db['E4'].font = Font(italic=True, color='777777')
    cr = '$L$4'
    x.kpi(Db, 6, 1, 'ACTIVE PROJECTS', f'=COUNTIFS(Projects!$C$5:$C${4+N_P},{cr},Projects!$I$5:$I${4+N_P},"In progress")', '0')
    x.kpi(Db, 6, 4, 'OVERDUE PROJECTS', f'=COUNTIFS(Projects!$C$5:$C${4+N_P},{cr},Projects!$P$5:$P${4+N_P},"OVERDUE")', '0')
    x.kpi(Db, 6, 7, 'OVERDUE TASKS', f'=COUNTIFS(Tasks!$C$5:$C${4+N_T},{cr},Tasks!$H$5:$H${4+N_T},"OVERDUE")', '0')
    x.kpi(Db, 9, 1, 'TASKS DUE IN NEXT 7 DAYS', f'=COUNTIFS(Tasks!$C$5:$C${4+N_T},{cr},Tasks!$E$5:$E${4+N_T},"<>Done",Tasks!$F$5:$F${4+N_T},">="&TODAY(),Tasks!$F$5:$F${4+N_T},"<="&(TODAY()+7))', '0')
    x.kpi(Db, 9, 4, 'OUTSTANDING (UNPAID)', f'=SUMIFS(Invoices!$I$5:$I${4+N_INV},Invoices!$C$5:$C${4+N_INV},{cr})', '#,##0.00')
    x.kpi(Db, 9, 7, 'OVERDUE INVOICES', f'=COUNTIFS(Invoices!$C$5:$C${4+N_INV},{cr},Invoices!$J$5:$J${4+N_INV},"OVERDUE")', '0')
    x.kpi(Db, 12, 1, 'RECEIVED THIS MONTH', f'=SUMIFS(Payments!$C$5:$C${4+N_PAY},Payments!$E$5:$E${4+N_PAY},{cr},Payments!$F$5:$F${4+N_PAY},{m0})', '#,##0.00')
    x.kpi(Db, 12, 4, 'INVOICED — LAST 12 MONTHS', f'=SUMIFS(Invoices!$E$5:$E${4+N_INV},Invoices!$C$5:$C${4+N_INV},{cr},Invoices!$B$5:$B${4+N_INV},">="&EDATE({m0},-11))', '#,##0.00')
    x.kpi(Db, 12, 7, 'BILLABLE HOURS THIS MONTH', f'=SUMIFS(Time!$D$5:$D${4+N_TIME},Time!$I$5:$I${4+N_TIME},{cr},Time!$H$5:$H${4+N_TIME},{m0},Time!$E$5:$E${4+N_TIME},"Yes")', '0.0')
    x.kpi(Db, 15, 1, 'EFFECTIVE HOURLY RATE', f'=IFERROR(SUMIFS(Profitability!$G$5:$G${4+N_P},Profitability!$B$5:$B${4+N_P},{cr})/SUMIFS(Profitability!$F$5:$F${4+N_P},Profitability!$B$5:$B${4+N_P},{cr}),0)', '#,##0.00')
    x.kpi(Db, 15, 4, 'WEIGHTED PIPELINE (ALL LEADS)', f'=SUMIFS(Leads!$H$5:$H${4+N_L},Leads!$I$5:$I${4+N_L},"<>Won",Leads!$I$5:$I${4+N_L},"<>Lost")', '#,##0')
    x.kpi(Db, 15, 7, 'MILESTONES DUE SOON / LATE', '=COUNTIF(Milestones!$E$5:$E$154,"DUE SOON")+COUNTIF(Milestones!$E$5:$E$154,"LATE")', '0')
    x.section(Db, 'J6', 'Projects by status')
    x.headers(Db, 7, ['Status', 'Count'], col=10, fill='FF7A45')
    for i, s_ in enumerate(lists['Project status']):
        Db.cell(row=8 + i, column=10, value=s_)
        Db.cell(row=8 + i, column=11, value=f'=COUNTIFS(Projects!$C$5:$C${4+N_P},{cr},Projects!$I$5:$I${4+N_P},J{8+i})')
    x.grid(Db, 8, 12, 10, 11, fmt={11: '0'})
    x.section(Db, 'A19', 'Projects (filtered)')
    x.headers(Db, 20, ['Project', 'Client', '', 'Due', 'Progress', '', 'Alert', 'Outstanding'], fill='2D5BFF')
    for i in range(15):
        r = 21 + i
        k = f'SMALL(Projects!$U$5:$U${4+N_P},{i + 1})'
        Db[f'A{r}'] = f'=IFERROR(INDEX(Projects!$B:$B,{k}),"")'
        Db[f'B{r}'] = f'=IFERROR(INDEX(Projects!$C:$C,{k}),"")'
        Db[f'D{r}'] = f'=IFERROR(INDEX(Projects!$E:$E,{k}),"")'
        Db[f'E{r}'] = f'=IFERROR(INDEX(Projects!$N:$N,{k}),"")'
        Db[f'G{r}'] = f'=IFERROR(INDEX(Projects!$P:$P,{k}),"")'
        Db[f'H{r}'] = f'=IF(A{r}="","",IFERROR(INDEX(Projects!$R:$R,{k})-INDEX(Projects!$S:$S,{k}),""))'
    x.grid(Db, 21, 35, 1, 8, fmt={4: 'dd mmm yy', 5: '0%', 8: '#,##0'})
    x.bar(Db, 'E21:E35', '2D5BFF')
    for v, f, fo in [('OVERDUE', *RED), ('DUE SOON', *AMB), ('ON TRACK', *GRN)]:
        x.cf(Db, 'G21:G35', f'G21="{v}"', f, fo, bold=True)
    x.chart(Db, 'pie', 'J14', Reference(Db, min_col=11, min_row=7, max_row=12), Reference(Db, min_col=10, min_row=8, max_row=12), 'Projects by status', w=11, hgt=7)
    x.chart(Db, 'col', 'J29', Reference(Mo, min_col=2, max_col=3, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Invoiced vs received (12 months)', w=14, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


# ---------------- PDF guide ----------------
EMAILS = [
    ('Project kickoff', 'Kickoff for [Project] — agenda & next steps', 'Hi [Name],\n\nLooking forward to our kickoff on [date] at [time]. I will walk through goals, scope, timeline, how we will share feedback, and what I need from you.\n\nBefore then, could you send [assets / access] to [link]?\n\nSee you then,\n[Your Name]'),
    ('Weekly status update', '[Project] — weekly update', 'Hi [Name],\n\nDone this week: [items]\nNext week: [items]\nNeeded from you: [item] by [date]\nStatus: [On track / at risk — reason]\n\nThanks,\n[Your Name]'),
    ('Deadline at risk', '[Project] — timeline update', 'Hi [Name],\n\nA quick heads-up: [reason, e.g. we are still waiting for content]. To keep the [date] launch, I need [item] by [date]. Otherwise, the new delivery date would be [date].\n\nWhich would you prefer?\n\nBest,\n[Your Name]'),
    ('Scope change', 'Change request: [item]', 'Hi [Name],\n\nThanks for the idea about [item]. It falls outside the original scope, so here are the options:\n\n1. Add it now for [fee], with delivery moving to [date].\n2. Keep it for a phase two after launch.\n\nJust let me know and I will update the plan.\n\n[Your Name]'),
    ('Invoice sent', 'Invoice [number] for [Project]', 'Hi [Name],\n\nPlease find invoice [number] for [milestone] attached. The amount is [amount], due on [date]. Payment details are on the invoice.\n\nThank you!\n[Your Name]'),
    ('Friendly payment reminder', 'Reminder: invoice [number] due [date]', 'Hi [Name],\n\nJust a friendly reminder that invoice [number] for [amount] was due on [date]. I have attached it again for convenience.\n\nCould you let me know when payment is scheduled?\n\nThanks so much,\n[Your Name]'),
    ('Project wrap-up', '[Project] — wrapped up!', 'Hi [Name],\n\nEverything for [Project] is delivered: [link]. Thank you for being great to work with.\n\nIf you have a moment, I would really value a short testimonial — reply to this email anytime. I will check in again in [timeframe].\n\n[Your Name]'),
]


def guide():
    d = Doc(P.info, 'Freelancer Operating Guide', T, short='Freelancer Operating Guide')
    d.cover('Freelancer *Operating* Guide', 'How to run every client and project through one simple system — from lead to paid invoice.', photo='pm1', style='split', kicker='The Freelancer Project Management System', badge='15-tab system')
    d.toc()
    d.divider('The System', 'How the workbook fits together.', photo='free5')
    d.page('How the system works', [
        Lead('Every piece of freelance work follows the same path: a lead becomes a client, a client gets a project, a project is broken into tasks, time is logged, invoices go out and payments come in. The workbook mirrors that path.'),
        Table([('Stage', 1.1), ('Tabs', 1.8), ('What you do', 3.1)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[['Win work', 'Leads · Clients', 'Log every enquiry, set a follow-up date, convert winners into clients.'], ['Plan', 'Projects · Milestones', 'Add the project, fee, dates and key milestones.'],
                    ['Deliver', 'Tasks · Deliverables · Revisions · Meetings', 'Break work into tasks, track what you owe and log every change request.'], ['Track', 'Time', 'Log hours daily — billable or not.'],
                    ['Get paid', 'Invoices · Payments', 'Record invoices and payments; statuses update automatically.'], ['Review', 'Dashboard · Monthly Revenue · Profitability · Archive', 'Weekly check, monthly numbers, project profit.']]),
        Callout('You only type into the light-yellow cells. Everything else — progress, alerts, balances, revenue, profit — is calculated for you.', 'Remember'),
        Box('My business numbers', [Fields(['Default hourly rate', 'Target effective hourly rate', 'Hours available per week', 'Billable hours goal per week', 'Monthly income goal', 'Typical payment terms (days)'], cols=2)], tone='soft'),
        Lines(4, 'What I want this system to fix first', fill=True),
    ], kicker='The system')
    tabs = [('Dashboard', 'Your control panel. Pick a client in the filter cell (or "All") to see active and overdue projects, overdue tasks, money outstanding, revenue and hours.'),
            ('Client database', 'One row per client with contact details. Projects, invoiced, paid, outstanding and hours fill in automatically.'),
            ('Lead tracker', 'Every enquiry, its value, probability and stage. Follow-up alerts show OVERDUE, TODAY or SOON.'),
            ('Project tracker', 'Fee, dates and status. Progress %, days left and an alert (OVERDUE / DUE SOON / ON TRACK) calculate from your tasks.'),
            ('Task manager', 'Tasks per project with priority and due date. Overdue rows turn red; tasks due within two days turn amber.'),
            ('Project milestones', 'Key dates. Status shows LATE, DUE SOON, UPCOMING or DONE.'), ('Deliverables tracker', 'What you owe, when it was sent and whether it is approved.'),
            ('Revision tracker', 'Each change request, its round, whether it is in scope and any extra fee.'), ('Meeting log', 'Calls, decisions, actions and follow-up dates.'),
            ('Time tracking', 'Hours per project. Value uses the project hourly rate, or your default rate.'), ('Invoice register', 'Due date, paid, balance and status update from the Payments tab.'),
            ('Payment tracking', 'Each payment against an invoice number.'), ('Monthly revenue', 'Rolling 12 months of invoiced, received and hours, with charts.'),
            ('Project profitability', 'Revenue, expenses, profit, margin and effective hourly rate against your target.'), ('Project archive', 'Completed projects, listed automatically.')]
    d.page('The 15 tabs at a glance', [Table([('Tab', 1.4), ('What it does', 4.6)], rows=0, rowh='0.52in', first_col_bold=True, data=[[a, b] for a, b in tabs])], kicker='The system')
    d.page('Setting up in 10 minutes', [
        Steps([('Settings', 'Enter your default hourly rate and the effective hourly rate you are aiming for.'), ('Clients', 'Add your current clients — name, contact, email, country.'),
               ('Projects', 'Add each live project: client (dropdown), pricing, fee or budget, start and due dates, status.'), ('Tasks', 'Add the next 3–5 tasks for each project, with due dates.'),
               ('Invoices & payments', 'Enter any open invoices and payments already received.'), ('Check the dashboard', 'Make sure the numbers look right, then start your weekly routine.')], cols=2),
        Box('Naming tips', [Checklist(['Keep project names short and unique', 'Use the dropdowns so names match exactly', 'Use one invoice-number format (e.g. INV-1001)', 'Enter withdrawals or refunds as notes, not negative invoices'], compact=True)], tone='soft'),
        Table([('Client', 1.6), ('Project', 1.8), ('Fee', 0.7), ('Due', 0.8), ('Added', 0.5)], rows=8, rowh='0.4in', check_cols={4}, title='My first clients & projects to enter'),
    ], kicker='Getting started')
    d.divider('Routines', 'Daily, weekly and monthly habits.', photo='pm2')
    d.page('Daily, weekly and monthly routines', [
        Cols([Box('Daily (5 minutes)', [Checklist(['Check overdue and due-soon tasks', 'Log today\'s hours', 'Update task statuses', 'Reply to follow-ups due today'], compact=True)])],
             [Box('Weekly (20 minutes)', [Checklist(['Run the weekly project review', 'Send client status updates', 'Check lead follow-ups', 'Invoice completed milestones', 'Chase overdue invoices'], compact=True)])]),
        Box('Monthly (45 minutes)', [Checklist(['Review Monthly Revenue: invoiced vs received', 'Check Profitability: which projects were above target?', 'Archive completed projects (set status = Completed)', 'Review your pipeline and plan outreach', 'Set next month\'s income goal'], compact=True)]),
        Callout('Consistency beats complexity: logging time daily for one month will tell you more about your real hourly rate than any estimate.', 'Tip'),
        Table([('Day', 1.0), ('Focus / client work', 2.6), ('Admin & business time', 2.4)], rows=0, rowh='0.4in', first_col_bold=True, title='My ideal week',
              data=[[d_, '', ''] for d_ in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']]),
    ], kicker='Routines')
    d.divider('Delivery & Money', 'Scope, revisions, invoicing and your numbers.', photo='free7')
    d.page('Managing scope, revisions and feedback', [
        Prose('Scope creep is the most common reason freelance projects become unprofitable. The system helps you spot it early.'),
        Steps([('Write scope down', 'List deliverables and the number of revision rounds included before you start.'), ('Log every request', 'Use the Revision tracker for every change, with a round number.'),
               ('Mark in or out of scope', 'If it is out of scope, record the extra fee you quoted.'), ('Keep feedback in one round', 'Ask clients for consolidated feedback by a set date.'),
               ('Get approval in writing', 'Mark deliverables Approved only when the client confirms.')]),
        Box('Revision rules to share with clients', [Lines(5)], tone='soft'),
        Lines(4, 'Phrases I will use to explain out-of-scope requests', fill=True),
    ], kicker='Delivery')
    d.page('Invoicing and getting paid', [
        Table([('Habit', 2.0), ('Why it matters', 4.0)], rows=0, rowh='0.48in', first_col_bold=True,
              data=[['Ask for a deposit', 'Many freelancers ask for a deposit before starting; it confirms commitment.'], ['Invoice on milestones', 'Smaller, regular invoices are easier for clients to approve.'],
                    ['Clear terms', 'Put the due date and payment methods on every invoice.'], ['Log payments promptly', 'Balances and statuses stay accurate.'],
                    ['Polite reminders', 'Send a reminder on the due date and again a week later (templates included).'], ['Review monthly', 'Compare invoiced vs received to see your cash flow.']]),
        Callout('This guide is general business organisation guidance — not legal, tax or accounting advice. Check local rules for invoicing and tax.', 'Note'),
        Box('My payment terms', [Fields(['Deposit %', 'Payment due (days)', 'Accepted methods', 'Reminder schedule', 'Late-payment policy', 'Invoice number format'], cols=2)], tone='soft'),
        Lines(3, 'Notes', fill=True),
    ], kicker='Money')
    d.page('Understanding your numbers', [
        Table([('Number', 1.6), ('Where', 1.4), ('How to read it', 3.0)], rows=0, rowh='0.5in', first_col_bold=True,
              data=[['Effective hourly rate', 'Profitability', '(Revenue − expenses) ÷ hours logged. Compare it with your target rate.'], ['Margin', 'Profitability', 'Profit as a % of revenue.'],
                    ['Outstanding', 'Dashboard, Clients', 'Invoiced but not yet paid.'], ['Weighted pipeline', 'Dashboard, Leads', 'Lead value × probability, for open leads.'],
                    ['Billable share', 'Monthly Revenue', 'Billable hours ÷ total hours.'], ['Invoiced vs received', 'Monthly Revenue', 'The gap is money you are waiting for.']]),
        Box('Worked example', [Prose('A fixed-fee project of 1,600 with 85 in expenses and 18.5 hours logged: profit = 1,515; effective rate = 1,515 ÷ 18.5 = 81.89 per hour. If your target is 55, this project is above target.')], tone='soft'),
        Table([('Project', 1.6), ('Revenue', 0.8), ('Expenses', 0.8), ('Hours', 0.6), ('Profit', 0.8), ('Rate', 0.7)], rows=7, rowh='0.4in', title='Try it: calculate your last few projects', fill=True),
    ], kicker='Money')
    d.divider('Reference', 'Dashboard filter and troubleshooting.', photo='free1')
    d.page('Using the client filter', [
        Steps([('Open the Dashboard', 'Click the yellow cell next to "Filter by client".'), ('Choose a client', 'Pick from the dropdown. Choose "Client" or type All to see everything.'),
               ('Read the KPIs', 'Projects, tasks, invoices, payments, hours and effective rate now show that client only.'), ('Use table filters', 'Every tab has filter arrows in the header row — filter by client, status or date.')]),
        Callout('The weighted pipeline and milestone counts always show all leads and milestones.', 'Note'),
        Lines(6, 'My notes', fill=True),
    ], kicker='Dashboard')
    d.page('FAQ & troubleshooting', [
        Table([('Question', 2.2), ('Answer', 3.8)], rows=0, rowh='0.5in', first_col_bold=True,
              data=[['A task shows "Unknown project"', 'The project name does not match exactly — use the dropdown.'], ['A payment shows "Unknown invoice"', 'Check the invoice number matches the Invoice Register.'],
                    ['Progress shows 0%', 'Add tasks to the project and mark them Done as you go.'], ['Profitability rows look wrong', 'Profitability mirrors Projects row by row — do not sort Projects; use filters.'],
                    ['Can I add more rows?', 'Yes — copy the last formula row down, or insert rows inside the table.'], ['Different currency?', 'Amounts are plain numbers; use any currency.'],
                    ['Google Sheets?', 'Upload the file to Google Drive and open with Google Sheets. Functions used are supported; check charts after import.']]),
        Lines(5, 'My questions & customisations', fill=True),
    ], kicker='Help')
    return d


def templates():
    d = Doc(P.info, 'Printable Templates', T, short='Printable Templates')
    d.cover('Printable *Project* Templates', 'Kickoff checklist, weekly review, client communication templates, closure checklist and project planning pages.', photo='pm3', style='split', kicker='The Freelancer Project Management System', badge='Printables')
    d.page('Project kickoff checklist', [
        Fields(['Project', 'Client', 'Start date', 'Target delivery'], cols=2),
        Cols([Checklist(['Proposal accepted', 'Contract / terms signed', 'Deposit invoiced', 'Deposit received', 'Project added to tracker', 'Milestones added', 'Tasks added for first 2 weeks'], title='Admin')],
             [Checklist(['Welcome email sent', 'Kickoff call booked', 'Agenda sent', 'Assets & access received', 'Communication preferences agreed', 'Feedback process explained', 'Shared folder created'], title='Client')]),
        Table([('Kickoff topic', 2.6), ('Notes', 3.4)], rows=0, rowh='0.44in', first_col_bold=True, data=[[t, ''] for t in ['Goals & success measures', 'Scope & deliverables', 'Out of scope', 'Timeline & key dates', 'Revision rounds', 'Next steps']]),
        Lines(4, 'Risks, questions & first actions', fill=True),
    ], kicker='Template')
    for i in range(2):
        d.page(f'Weekly project review ({i + 1}/2)', [
            Fields(['Week of', 'Hours logged', 'Invoiced this week', 'Received this week'], cols=4),
            Table([('Project', 1.5), ('Status', 0.8), ('Done this week', 1.4), ('Next week', 1.4), ('Blockers / client input', 1.3)], rows=9, rowh='0.5in'),
            Cols([Checklist(['Overdue tasks reviewed', 'Status updates sent', 'Leads followed up', 'Invoices sent', 'Overdue invoices chased', 'Time log complete'], title='Weekly checks', compact=True)],
                 [Box('Wins & lessons', [Lines(5)])]),
            Lines(2, 'Top 3 priorities for next week', fill=True),
        ], kicker='Template')
    d.page('Project overview sheet', [
        Fields(['Project', 'Client', 'Pricing (fixed / hourly)', 'Fee / budget', 'Start', 'Due', 'Revision rounds included', 'Main contact'], cols=2),
        Box('Goals', [Lines(3)]), Cols([Box('In scope', [Lines(5)])], [Box('Out of scope', [Lines(5)])]),
        Table([('Milestone', 2.6), ('Due', 1.0), ('Invoice?', 1.0), ('Done', 0.5)], rows=6, check_cols={3}),
    ], kicker='Template')
    d.page('Task list', [Fields(['Project', 'Week / month'], cols=2), Table([('Task', 2.8), ('Priority', 0.7), ('Due', 0.8), ('Status', 0.8), ('Done', 0.5)], rows=22, fill=True, check_cols={4})], kicker='Template')
    d.page('Time log', [Fields(['Name', 'Week of'], cols=2), Table([('Date', 0.8), ('Project', 1.6), ('Description', 2.2), ('Start', 0.6), ('End', 0.6), ('Hours', 0.6), ('Bill?', 0.5)], rows=22, fill=True, check_cols={6})], kicker='Template')
    d.page('Invoice & payment log', [Table([('Invoice #', 0.9), ('Client', 1.4), ('Issued', 0.8), ('Amount', 0.8), ('Due', 0.8), ('Paid on', 0.8), ('Reminder sent', 0.8)], rows=22, fill=True)], kicker='Template')
    for k in range(0, len(EMAILS), 2):
        blocks = [Box(f'{EMAILS[j][0]} — Subject: {EMAILS[j][1]}', [Prose(EMAILS[j][2].replace('\n\n', '\n'))], tone='soft') for j in range(k, min(k + 2, len(EMAILS)))]
        if len(blocks) == 1:
            blocks.append(Box('My own template', [Lines(8)]))
        blocks.append(Lines(3, 'My personal touches (sign-off, links, tone)', fill=True))
        d.page(f'Client communication templates ({k // 2 + 1}/4)', blocks, kicker='Templates')
    d.page('Project closure checklist', [
        Fields(['Project', 'Client', 'Completed on', 'Final fee'], cols=2),
        Cols([Checklist(['Final files delivered', 'Client approval received', 'Handover / training done', 'Access removed or transferred', 'Files archived'], title='Deliver')],
             [Checklist(['Final invoice sent', 'Final payment received', 'Status set to Completed', 'Testimonial requested', 'Thank-you sent', 'Follow-up date set'], title='Close')]),
        Table([('Review', 2.0), ('Notes', 4.0)], rows=0, rowh='0.5in', first_col_bold=True, data=[[q, ''] for q in ['Effective hourly rate vs target', 'What went well', 'What I would change', 'Scope / revision issues', 'Would I work with this client again?']]),
        Lines(4, 'Testimonial / portfolio notes', fill=True),
    ], kicker='Template')
    d.page('Monthly business review', [
        Fields(['Month', 'Invoiced', 'Received', 'Outstanding', 'Billable hours', 'Effective rate'], cols=3),
        Table([('Question', 2.6), ('Notes', 3.4)], rows=0, rowh='0.52in', first_col_bold=True, data=[[q, ''] for q in ['Most profitable project and why', 'Least profitable project and why', 'Lead sources that worked', 'Clients to follow up', 'Price or process changes', 'Goal for next month']]),
        Lines(4, 'Notes', fill=True),
    ], kicker='Template')
    return d


SALES = dict(
    name='The Freelancer Project Management System', price='$15', tagline='A 15-tab spreadsheet that runs your freelance business — leads, clients, projects, tasks, time, invoices, payments and profit — with automatic alerts and a dashboard.',
    cover_text='FREELANCER PROJECT MANAGEMENT SYSTEM — 15-tab spreadsheet · Dashboard with client filter · Time, invoices & profit · Operating guide + printables',
    description="""Stop juggling sticky notes, five apps and a messy inbox. **The Freelancer Project Management System** puts every client and project in one formula-driven workbook.

**15 connected tabs:** Dashboard · Client database · Lead tracker · Project tracker · Task manager · Project milestones · Deliverables tracker · Revision tracker · Meeting log · Time tracking · Invoice register · Payment tracking · Monthly revenue · Project profitability · Project completion archive.

**What happens automatically:**
- **Status indicators** for projects, tasks, milestones, deliverables, leads and invoices (OVERDUE, DUE SOON, ON TRACK, PAID, PART-PAID…)
- **Due-date alerts and overdue highlighting** through conditional formatting
- **Project progress %** from completed tasks
- **Client filter** on the dashboard, plus filter arrows on every tab
- **Revenue calculations:** outstanding balances, received this month, invoiced over 12 months
- **Profitability:** profit, margin and effective hourly rate vs your target
- **Monthly summary charts** and an auto-filled completion archive

**Also included:** a **Freelancer Operating Guide** (PDF) and **printable templates** — project kickoff checklist, weekly project review, client communication templates, project closure checklist, project overview, task list, time log, invoice log and monthly business review.

Comes as a **clean blank spreadsheet** and a **sample-filled spreadsheet** so you can see it working first. Formula-tested with zero errors.""",
    customer='Freelancers, consultants, designers, developers, writers, VAs and solo service businesses managing several clients and projects at once.',
    benefits=['See every project and deadline in one place', 'Never miss an overdue task', 'Know exactly who owes you money', 'Track time and see your real hourly rate', 'Spot unprofitable projects early', 'Log revisions and stop scope creep',
              'Follow up leads on time', 'Filter everything by client', 'Monthly revenue charts', 'Works in Excel; also opens in Google Sheets'],
    included=['15-tab project management spreadsheet — blank', 'Sample-filled spreadsheet', 'Freelancer Operating Guide (PDF, Letter & A4)', 'Printable templates (PDF, Letter & A4 + fillable)', 'Editable DOCX templates', 'Quick-Start Guide'],
    how=['Enter your rates in Settings.', 'Add clients and projects.', 'Log tasks, time, invoices and payments as you work.', 'Check the dashboard daily and run the weekly review.', 'Review revenue and profitability monthly.'],
    faq=[('Excel or Google Sheets?', 'Built for Excel 2016+ / Microsoft 365 and formula-tested in LibreOffice. Google Sheets supports the functions used; it was not tested inside Google Sheets, so check charts after import.'), ('Do I need formula skills?', 'No — type into the yellow cells; everything else calculates.'),
         ('Can I add more rows?', 'Yes — tables have room for 50 projects, 300 tasks, 1,000 time entries and 300 invoices, and you can copy formula rows down.'), ('Does it create invoices?', 'It tracks invoices you send; use your usual invoicing tool to create them.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Freelance Business Spreadsheet', 'Freelancer CRM & Project Tracker', 'Client & Project Management Template', 'Freelance Dashboard Spreadsheet', 'Solo Business Operating System'],
    keywords=['freelance project tracker', 'freelancer spreadsheet', 'client tracker template', 'project management spreadsheet', 'freelance invoice tracker', 'time tracking spreadsheet', 'freelance dashboard', 'small business crm spreadsheet', 'excel project tracker', 'freelance business planner'],
    pins=['The spreadsheet that runs my freelance business', '15 tabs every freelancer needs', 'How to find your real hourly rate', 'Track overdue invoices automatically', 'Freelance weekly review routine', 'Stop scope creep with a revision tracker',
          'Client filter dashboard for freelancers', 'Freelance time tracking made simple', 'Project profitability: are you undercharging?', 'Printable project kickoff checklist'],
    carousels=['Lead → paid: the freelance workflow', 'Your real hourly rate, explained', '5 automatic alerts that save deadlines', 'Weekly review in 20 minutes', 'Inside the 15-tab system'],
    ads=['Dashboard close-up: "Your whole freelance business, one screen."', 'Overdue red rows: "Never miss a deadline again."', 'Invoice statuses: "Know who owes you."', 'Profitability tab: "Find your real hourly rate."', 'Client filter: "Every client, one click."'],
    hooks=['How much do you really earn per hour?', 'Your projects deserve better than sticky notes.', 'Who owes you money right now?', 'One spreadsheet. Fifteen tabs. Zero chaos.', 'Scope creep has a paper trail.'],
    upsells=['Professional Freelancer Client Onboarding Kit (Product 16)', 'Small Business SOP Starter Kit (Product 18)', 'Bundle: Freelancer Business Collection'],
)


def build():
    P.setup()
    g = guide(); tp = templates()
    P.add_doc(g, 'Freelancer_Operating_Guide', 'Freelancer operating guide — how to run the system', docx=False)
    P.add_doc(tp, 'Printable_Project_Templates', 'Printable templates: kickoff, weekly review, communication templates, closure checklist and planning pages', docx=True, docx_desc='Editable printable templates', fillable=True)
    qs = quickstart(P, T, 'Welcome! Set your rates, add clients and projects, then log work as it happens — the dashboard does the rest.',
                    [('Settings', 'Default and target hourly rates.'), ('Clients & projects', 'Add who you work for and what you are delivering.'), ('Log work', 'Tasks, time, invoices, payments.'), ('Dashboard', 'Filter by client; watch alerts.'), ('Review', 'Weekly review + monthly numbers.')],
                    [('Freelancer_PM_System_BLANK.xlsx', 'Your clean workbook'), ('Freelancer_PM_System_SAMPLE.xlsx', 'Filled example'), ('Freelancer_Operating_Guide_*.pdf', 'How to run the system'), ('Printable_Project_Templates_*.pdf', 'Printables'), ('*_EDITABLE_*.docx', 'Editable templates')],
                    sheet_steps=[('Projects', 'Progress, days left and alert.'), ('Tasks', 'Overdue rows turn red.'), ('Time', 'Hours and billable value.'), ('Invoices / Payments', 'Balances and status.'), ('Profitability', 'Effective hourly rate.')],
                    tips=['Use the dropdowns so names match', 'Log time daily', 'Do not sort Projects — use filters', 'Invoice on milestones', 'Not legal, tax or accounting advice'], photo='pm2')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = (P.path('SPREADSHEETS', f'Freelancer_PM_System_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); spreadsheet(True, samp)
    tmpf = os.path.join(BUILD, 'tmp', 'p17_filtered.xlsx'); os.makedirs(os.path.dirname(tmpf), exist_ok=True)
    spreadsheet(True, tmpf, filt='Fern Analytics')
    P.add_file('SPREADSHEETS/Freelancer_PM_System_BLANK.xlsx', 'Freelancer project management system — blank'); P.add_file('SPREADSHEETS/Freelancer_PM_System_SAMPLE.xlsx', 'Freelancer project management system — sample data')

    # ---- python reference ----
    EMPTY = lambda v: v in (None, '')
    near = lambda v0: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < 0.01)
    te = time_entries()
    paid = {}
    for d_, inv, a, m in PAYMENTS:
        paid[inv] = paid.get(inv, 0) + a
    inv_rows = []
    for num, iss, cl, pj, amt, terms in INVOICES:
        due = iss + dt.timedelta(days=terms); bal = amt - paid.get(num, 0)
        st = 'PAID' if bal <= 0.005 else 'OVERDUE' if due < TODAY else 'PART-PAID' if paid.get(num, 0) > 0 else 'DUE'
        inv_rows.append((num, cl, pj, amt, bal, st))
    outstanding = sum(r[4] for r in inv_rows); n_over_inv = sum(r[5] == 'OVERDUE' for r in inv_rows)
    tasks_by = {}
    for t, p, pr, due, st, comp in TASKS:
        a = tasks_by.setdefault(p, [0, 0]); a[0] += 1; a[1] += st == 'Done'
    overdue_tasks = sum(1 for t, p, pr, due, st, c in TASKS if st != 'Done' and due < TODAY)
    due7 = sum(1 for t, p, pr, due, st, c in TASKS if st != 'Done' and TODAY <= due <= TODAY + dt.timedelta(days=7))
    hours = {}
    for d_, p, desc, h_, b in te:
        hours[p] = hours.get(p, 0) + h_
    invd = {}
    for num, iss, cl, pj, amt, terms in INVOICES:
        invd[pj] = invd.get(pj, 0) + amt
    rec_m = sum(a for d_, inv, a, m in PAYMENTS if d_.replace(day=1) == M0)
    exp = {p[1]: p[10] for p in PROJECTS}
    prof = {p: invd.get(p, 0) - exp[p] for p in exp}
    eff_all = sum(prof.values()) / sum(hours.get(p, 0) for p in exp)
    client_of = {p[1]: p[2] for p in PROJECTS}
    fern_p = [p for p in exp if client_of[p] == 'Fern Analytics']
    fern_out = sum(r[4] for r in inv_rows if r[1] == 'Fern Analytics')
    fern_eff = sum(prof[p] for p in fern_p) / sum(hours.get(p, 0) for p in fern_p)
    seo_rate_val = sum(h_ * 75 for d_, p, desc, h_, b in te if p == 'SEO retainer' and b == 'Yes')
    p04 = 'Menu & packaging design'
    pipeline = sum(v * pr for *_, v, pr, st, fu in [(l[0], l[1], l[2], l[3], l[4], l[5], l[6], l[7], l[8]) for l in LEADS] if st not in ('Won', 'Lost'))
    pipeline = sum(l[5] * l[6] for l in LEADS if l[7] not in ('Won', 'Lost'))
    bill_m = sum(h_ for d_, p, desc, h_, b in te if b == 'Yes' and d_.replace(day=1) == M0)
    _y, _m = M0.year, M0.month - 11
    if _m <= 0:
        _m += 12; _y -= 1
    m12 = dt.date(_y, _m, 1)
    checks = [('Projects', 'N5', near(tasks_by['Website redesign'][1] / tasks_by['Website redesign'][0]), 'Website redesign progress = done/total tasks'),
              ('Projects', 'P5', 'ON TRACK', 'P01 due in 10 days → ON TRACK'), ('Projects', 'P8', 'OVERDUE', 'P04 past due → OVERDUE'), ('Projects', 'P9', 'DUE SOON', 'P05 due in 5 days → DUE SOON'),
              ('Projects', 'P6', 'DONE', 'Completed project → DONE'), ('Projects', 'P12', 'ON HOLD', 'On hold'), ('Projects', 'N6', 1, 'Completed project progress 100%'),
              ('Projects', 'Q7', near(hours['SEO retainer']), f"SEO hours = {hours['SEO retainer']}"), ('Projects', 'R5', 2400, 'Website invoiced 2400'),
              ('Tasks', 'H7', 'OVERDUE', 'Inner page designs overdue'), ('Tasks', 'C5', 'Brightleaf Studio', 'Task client lookup'),
              ('Invoices', 'J10', 'PART-PAID', 'INV-1006 part-paid (not yet overdue)') if inv_rows[5][5] == 'PART-PAID' else ('Invoices', 'J10', inv_rows[5][5], 'INV-1006 status'),
              ('Invoices', 'I10', 500, 'INV-1006 balance 500'), ('Invoices', 'J5', 'PAID', 'INV-1001 paid'), ('Invoices', 'J12', inv_rows[7][5], f'INV-1008 status {inv_rows[7][5]}'),
              ('Payments', 'E5', 'Oakline Interiors', 'Payment client lookup'),
              ('Time', 'G' + str(5 + [i for i, e in enumerate(te) if e[1] == 'SEO retainer'][0]), near(te[[i for i, e in enumerate(te) if e[1] == 'SEO retainer'][0]][3] * 75), 'Hourly project uses project rate 75'),
              ('Time', 'F' + str(5 + [i for i, e in enumerate(te) if e[1] == 'Website redesign'][0]), 60, 'Fixed project uses default rate 60'),
              ('Profitability', 'G8', near(prof[p04]), f'Menu project profit = {prof[p04]}'), ('Profitability', 'I8', near(prof[p04] / hours[p04]), 'Menu effective rate'),
              ('Profitability', 'K8', 'ABOVE TARGET' if prof[p04] / hours[p04] >= 55 else 'BELOW TARGET', 'vs target'),
              ('Project Archive', 'A5', 'Brand identity', 'Archive row 1 = first completed project'), ('Project Archive', 'A6', 'Social media templates', 'Archive row 2'), ('Project Archive', 'A7', EMPTY, 'Archive row 3 empty'),
              ('Clients', 'M7', near(500), 'Harbour outstanding 500'), ('Clients', 'I5', 1, 'Brightleaf 1 project'),
              ('Leads', 'K5', 'OVERDUE', 'Lead follow-up overdue'), ('Leads', 'H6', 540, 'Weighted value 1800×0.3'),
              ('Milestones', 'E7', 'LATE', 'Milestone late'), ('Deliverables', 'G9', 'AWAITING APPROVAL', 'Deliverable sent, not approved'), ('Revisions', 'J7', 5, 'Revision days to complete'),
              ('Dashboard', 'A7', 4, 'Active projects = 4'), ('Dashboard', 'D7', 1, 'Overdue projects = 1'), ('Dashboard', 'G7', overdue_tasks, f'Overdue tasks = {overdue_tasks}'),
              ('Dashboard', 'A10', due7, f'Tasks due next 7 days = {due7}'), ('Dashboard', 'D10', near(outstanding), f'Outstanding = {outstanding}'), ('Dashboard', 'G10', n_over_inv, f'Overdue invoices = {n_over_inv}'),
              ('Dashboard', 'A13', near(rec_m), f'Received this month = {rec_m}'), ('Dashboard', 'G13', near(bill_m), f'Billable hours this month = {bill_m}'),
              ('Dashboard', 'A16', near(eff_all), f'Effective rate all = {eff_all:.2f}'), ('Dashboard', 'D16', near(pipeline), f'Weighted pipeline = {pipeline}'),
              ('Dashboard', 'A21', 'Website redesign', 'Filtered list row 1 (All)'), ('Dashboard', 'K9', 4, 'Status count In progress = 4'),
              ('Monthly Revenue', 'C16', near(rec_m), 'Monthly received current month'), ('Monthly Revenue', 'B17', near(sum(i[4] for i in INVOICES if i[1] >= m12)), 'Invoiced 12 months')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(tmpf, [('Dashboard', 'D10', near(fern_out), f'FILTER Fern: outstanding = {fern_out}'), ('Dashboard', 'A7', 1, 'FILTER Fern: active projects = 1'),
                                     ('Dashboard', 'A21', 'SEO retainer', 'FILTER Fern: list row 1'), ('Dashboard', 'A22', 'Annual report layout', 'FILTER Fern: list row 2'), ('Dashboard', 'A23', EMPTY, 'FILTER Fern: list row 3 empty'),
                                     ('Dashboard', 'A16', near(fern_eff), f'FILTER Fern: effective rate {fern_eff:.2f}'), ('Dashboard', 'K8', 1, 'FILTER Fern: Not started = 1')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A7', 0, 'Blank active 0'), ('Dashboard', 'D10', 0, 'Blank outstanding 0'), ('Project Archive', 'A5', EMPTY, 'Blank archive empty'), ('Dashboard', 'A21', EMPTY, 'Blank list empty')]))
    P.qa['notes'].append('Client filter tested with a temporary copy filtered to "Fern Analytics" (not shipped).')
    pg = tp.find
    pv = Previews(P, T, ['pm1', 'free5', 'pm2'], P.path('PDF', 'Printable_Project_Templates_US_LETTER.pdf'),
                  [pg('Project kickoff checklist'), pg('Weekly project review (1/2)'), pg('Project overview sheet'), pg('Client communication templates (1/4)'), pg('Project closure checklist'), pg('Time log'), pg('Task list'), pg('Monthly business review'), pg('Invoice & payment log')],
                  ['15-tab spreadsheet', 'Client filter dashboard', 'Time, invoices & profit', 'Guide + printables'],
                  ['Dashboard with client filter', 'Client database & lead tracker', 'Project tracker with progress %', 'Task manager with overdue alerts', 'Milestones, deliverables & revisions', 'Meeting log', 'Time tracking',
                   'Invoice register & payments', 'Monthly revenue charts', 'Project profitability', 'Auto completion archive', 'Operating guide + printables'],
                  xlsx_slides=[('The dashboard', 'Your whole business on one screen', 'KPIs, a client filter, project alerts and progress — all calculated from your entries.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=26, max_cols=8, start_row=4, title='Freelancer_PM_System.xlsx — Dashboard', col_w=[230, 150, 30, 190, 150, 30, 190, 150])),
                               ('Automatic alerts', 'Overdue? Due soon? You will know.', 'Projects, tasks, milestones, deliverables, leads and invoices flag themselves.',
                                [xlsx_html(recalc(samp), 'Tasks', max_rows=12, max_cols=8, start_row=4, title='Freelancer_PM_System.xlsx — Task Manager', col_w=[230, 190, 170, 80, 110, 100, 120, 110]), xlsx_html(recalc(samp), 'Invoices', max_rows=9, max_cols=11, start_row=4, title='Freelancer_PM_System.xlsx — Invoice Register', col_w=[100, 100, 170, 190, 90, 70, 100, 90, 90, 110, 80])])],
                  xlsx_mock=xlsx_html(recalc(samp), 'Projects', max_rows=8, max_cols=16, start_row=4, title='Freelancer_PM_System.xlsx', col_w=[34, 120, 110, 60, 60, 50, 60, 50, 66, 64, 54, 38, 38, 52, 46, 70]),
                  labels={pg('Project kickoff checklist'): 'Kickoff checklist', pg('Weekly project review (1/2)'): 'Weekly review', pg('Project overview sheet'): 'Project overview', pg('Client communication templates (1/4)'): 'Client emails',
                          pg('Project closure checklist'): 'Closure checklist', pg('Time log'): 'Time log', pg('Task list'): 'Task list', pg('Monthly business review'): 'Monthly review', pg('Invoice & payment log'): 'Invoice log',
                          'use_head': 'Run your business from one sheet', 'use_sub': 'Automatic alerts, client filter, time, invoices and profit — in Excel.',
                          'files': [('XLSX', '15-tab system — blank & sample'), ('PDF', 'Freelancer operating guide'), ('PDF', 'Printable templates'), ('DOCX', 'Editable templates')]})
    pv.build()
    finish(P, 'A 15-tab freelance project management spreadsheet (blank and sample, formula-tested) with automatic status indicators, due-date alerts, progress, client filter, revenue and profitability — plus a Freelancer Operating Guide and printable templates.',
           '1. Read the Quick-Start Guide.\n2. Open `SPREADSHEETS/Freelancer_PM_System_SAMPLE.xlsx` to see it working.\n3. Use `Freelancer_PM_System_BLANK.xlsx` for your own business; follow the Operating Guide.', SALES, compat=COMPAT,
           extra='General business organisation tool — not legal, tax or accounting advice. Revenue and profitability figures are calculated from your entries.')


if __name__ == '__main__':
    build()
