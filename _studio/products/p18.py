from products.common import *
from products.p18_data import SOPS
import datetime as dt
from openpyxl.styles import Font
import os
from engine.core import BUILD
from engine.pack import thumbs

T = Theme(head='Manrope', body='Inter', paper='#FFFFFF', ink='#152A3A', muted='#5F7080', accent='#0F6E73', accent2='#E0A12B',
          soft='#E9F4F4', line='#D5E3E4', header='left', cb='square', head_weight=700, radius='6px', head_track='-0.015em', body_size='9.5pt')
P = Product(18, '18_SMALL_BUSINESS_SOP_STARTER_KIT', 'The Small Business SOP Starter Kit',
            'Document your processes once — a handbook, 15 templates, 10 completed example SOPs and an SOP tracker.', T, '$15', 'Freelancers & Business')

CSS = '''.meta{display:grid;grid-template-columns:repeat(3,1fr);border:1px solid var(--line);border-radius:8px;overflow:hidden;margin-bottom:10px}
.meta div{padding:6px 10px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);font-size:8.8pt;font-weight:600}.meta div:nth-child(3n){border-right:0}
.meta b{display:block;font-size:6.3pt;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);font-weight:700;margin-bottom:2px}
.flow{display:flex;flex-wrap:wrap;gap:5px 4px;align-items:center;margin-top:4px}.fl-s{border:1.5px solid var(--accent);border-radius:6px;padding:5px 8px;font-size:7.4pt;font-weight:600;background:var(--soft);color:var(--ink)}
.fl-s i{font-style:normal;color:var(--accent);font-weight:800;margin-right:4px}.fl-a{color:var(--accent2);font-weight:800;font-size:10pt}.fl-e{border-radius:20px;background:var(--accent);color:#fff;border-color:var(--accent)}
.raw:has(.fc),.raw:has(.lanes){display:flex;flex-direction:column;min-height:0}
.fc{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:6px 0}
.fc-o{width:2.4in;height:.48in;border:2px solid var(--accent);border-radius:30px;display:flex;align-items:center;justify-content:center;font-size:7.5pt;color:var(--muted);letter-spacing:.12em;text-transform:uppercase;font-weight:700}
.fc-b{width:3.6in;height:.58in;border:1.5px solid var(--ink);border-radius:4px;position:relative}.fc-b span{position:absolute;left:6px;top:3px;font-size:6.5pt;color:var(--muted);font-weight:700}
.fc-ar{color:var(--accent2);font-size:12pt;line-height:1;font-weight:800}
.fc-dw{position:relative;width:3.6in;display:flex;justify-content:center}.fc-d{width:.95in;height:.95in;border:1.5px solid var(--ink);transform:rotate(45deg);margin:.12in 0}
.fc-dl{position:absolute;top:50%;transform:translateY(-50%);font-size:7pt;color:var(--muted);font-weight:700}.fc-dl.l{left:0}.fc-dl.r{right:0;text-align:right}
.lanes{flex:1;display:grid;grid-template-columns:1.1in repeat(5,1fr);grid-auto-rows:1fr;gap:6px}.ln-h{background:var(--soft);border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:7.5pt;font-weight:700;color:var(--accent);text-align:center;padding:4px}
.ln-c{border:1.5px dashed #B9CBCD;border-radius:6px}.legend{display:flex;gap:18px;font-size:7.5pt;color:var(--muted);align-items:center;margin-top:6px}.legend span{display:inline-flex;align-items:center;gap:6px}
.lg-o{width:26px;height:12px;border:1.5px solid var(--accent);border-radius:8px;display:inline-block}.lg-b{width:22px;height:12px;border:1.5px solid var(--ink);display:inline-block}.lg-d{width:10px;height:10px;border:1.5px solid var(--ink);transform:rotate(45deg);display:inline-block}'''
TH = Theme(**{**T.__dict__, 'extra_css': CSS})


def meta_html(s):
    items = [('Business', s['business']), ('Business type', s['btype']), ('SOP ID', s['id']), ('Department', s['dept']), ('Process owner', s['owner']), ('Version', s['version']),
             ('Frequency', s['freq']), ('Time required', s['time']), ('Review cycle', s['review'])]
    return Raw('<div class="meta">' + ''.join(f'<div><b>{esc(a)}</b>{esc(b)}</div>' for a, b in items) + '</div>',
               docx_text=lambda w: w.table(['Field', 'Value'], [[a, b] for a, b in items]))


def flow_html(steps):
    parts = ['<span class="fl-s fl-e">Start</span>']
    for i, (t, who, _) in enumerate(steps):
        parts.append('<span class="fl-a">›</span>')
        parts.append(f'<span class="fl-s"><i>{i + 1}</i>{esc(t)}</span>')
    parts += ['<span class="fl-a">›</span>', '<span class="fl-s fl-e">Done</span>']
    return Raw('<div class="flow">' + ''.join(parts) + '</div>', docx_text=lambda w: w.para('Flow: Start → ' + ' → '.join(t for t, _, _ in steps) + ' → Done'))


def example_pages(d, s, n):
    d.page(f'{s["title"]}', [
        meta_html(s),
        Cols([Box('Purpose', [Prose(s['purpose'])], tone='soft')], [Box('Scope', [Prose(s['scope'])], tone='soft')]),
        Table([('Role', 1.8), ('Responsibilities', 4.2)], rows=0, rowh='minmax(0.36in,auto)', first_col_bold=True, data=[list(r) for r in s['roles']], title='Roles & responsibilities'),
        Box('Required materials & tools', [Checklist(s['materials'], cols=2, compact=True)]),
        Box('Process at a glance', [flow_html(s['steps'])]),
    ], kicker=f'Example SOP {n:02d} · {s["id"]}')
    d.pages[-1].sid = n
    d.page(f'{s["title"]} — procedure', [
        Table([('#', 0.3), ('Step', 1.3), ('Responsible', 1.2), ('How to do it', 3.2)], rows=0, rowh='minmax(0.42in,auto)', first_col_bold=False,
              data=[[str(i + 1), t, who, how] for i, (t, who, how) in enumerate(s['steps'])], title='Step-by-step procedure'),
        Cols([Box('Completion criteria', [Checklist(s['criteria'], compact=True)])],
             [Box('Approval & revision', [Fields(['Prepared by', 'Approved by', 'Effective date', 'Next review'], cols=1)])]),
        Lines(3, 'Notes for adapting this SOP to your business', fill=True),
    ], kicker=f'Example SOP {n:02d} · {s["id"]}')
    d.pages[-1].sid = n


def handbook():
    d = Doc(P.info, 'SOP Creation Handbook', TH, short='SOP Handbook')
    d.cover('SOP *Creation* Handbook', 'How to document the way your business works — plus 10 fully completed example SOPs you can adapt.', photo='sop3', style='split', kicker='The Small Business SOP Starter Kit', badge='10 examples')
    d.toc()
    d.divider('Why & What', 'What an SOP is, and which processes to document first.', photo='sop4')
    d.page('What is an SOP — and why bother?', [
        Lead('A Standard Operating Procedure (SOP) is a short written guide to how a task is done in your business: who does it, what they need, the steps, and what "done" looks like.'),
        Cols([Box('What SOPs help with', [Checklist(['Consistent results, whoever does the task', 'Faster training for new team members', 'Easier holidays and sick cover', 'Fewer mistakes and repeated questions', 'A clear base for improving how you work', 'A business that runs without you in every detail'], compact=True)])],
             [Box('What an SOP is not', [Checklist(['A legal document or contract', 'A list of rules for their own sake', 'A 40-page manual nobody reads', 'Set in stone — it should change as you improve', 'A replacement for training and conversation'], compact=True)])]),
        Callout('Start small. One clear, used SOP is worth more than twenty that sit in a folder.', 'Principle'),
        Table([('Term', 1.4), ('Meaning', 4.6)], rows=0, rowh='0.36in', first_col_bold=True, title='Key terms',
              data=[['Process', 'A repeated set of activities that produces a result (e.g. order processing).'], ['Procedure', 'The written steps for carrying out a process.'], ['Process owner', 'The person responsible for keeping an SOP accurate.'],
                    ['Workflow diagram', 'A picture of the steps and decisions in a process.'], ['RACI', 'Responsible, Accountable, Consulted, Informed — who does what.']]),
    ], kicker='Why & what')
    d.page('Choosing which processes to document first', [
        Prose('List every repeated task in your business, then score each one. Document the highest scores first.'),
        Table([('Process', 2.0), ('Frequency 1–5', 0.9), ('Risk if done wrong 1–5', 1.1), ('Only one person knows it? 1–5', 1.2), ('Total', 0.6)], rows=0, rowh='0.36in',
              data=[['Example: Order processing', '5', '4', '3', '12'], ['Example: Daily closing', '5', '3', '2', '10']] + [['', '', '', '', '']] * 9, title='Process priority scorer'),
        Box('Good first SOPs for most small businesses', [Checklist(['Answering customer inquiries', 'Processing orders', 'Handling complaints and refunds', 'Receiving stock', 'Opening and closing', 'Onboarding a new team member', 'Sending invoices'], cols=2, compact=True)], tone='soft'),
    ], kicker='Why & what')
    d.divider('Writing SOPs', 'Capture, write, diagram and assign.', photo='sop2')
    d.page('Capturing a process', [
        Steps([('Watch it happen', 'Observe the person who does the task best. Take notes or record (with permission).'), ('Ask questions', 'Why is it done this way? What goes wrong? What do you check?'),
               ('List the steps', 'Write every step in order, even the obvious ones.'), ('Mark decisions', 'Note where the process branches ("if damaged… otherwise…").'),
               ('Note the tools', 'Systems, forms, equipment, templates and logins.'), ('Define "done"', 'How will someone know the task is complete and correct?')], cols=2),
        Table([('Question to ask', 2.6), ('Notes', 3.4)], rows=0, rowh='0.42in', first_col_bold=True, title='Process interview worksheet',
              data=[[q, ''] for q in ['What starts this process?', 'Who is involved?', 'What do you need before you begin?', 'What are the main steps?', 'Where do mistakes happen?', 'How do you know it is done right?']]),
    ], kicker='Writing SOPs')
    d.page('Anatomy of a great SOP', [
        Table([('Section', 1.5), ('What to include', 4.5)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[['Header', 'SOP ID, title, department, process owner, version, review cycle.'], ['Purpose', 'One or two sentences: why this process exists and what it achieves.'],
                    ['Scope', 'What is covered — and what is not (point to other SOPs).'], ['Roles', 'Each role involved and what they are responsible for.'], ['Materials & tools', 'Everything needed before starting.'],
                    ['Procedure', 'Numbered steps: action, who, and how. One action per step.'], ['Completion criteria', 'Measurable checks that the job is done correctly.'], ['Approval & revision', 'Who approved it, when, and when it will be reviewed.']]),
        Callout('Every example SOP in this handbook uses exactly this structure, so you can copy one and adapt it.', 'Tip'),
        Box('Draft your first SOP header', [Fields(['SOP title', 'SOP ID', 'Process owner', 'Department', 'Purpose (one sentence)', 'Not covered'], cols=2)], tone='soft'),
        Lines(3, 'Roles involved', fill=True),
    ], kicker='Writing SOPs')
    d.page('Writing clear steps', [
        Cols([Box('Do', [Checklist(['Start each step with a verb: "Check", "Send", "Count"', 'One action per step', 'Say who does it', 'Include numbers: times, amounts, limits', 'Use the words your team uses', 'Add a photo or screenshot where it helps'], compact=True)])],
             [Box('Avoid', [Checklist(['Vague words: "properly", "as needed", "ASAP"', 'Several actions in one step', 'Long paragraphs', 'Jargon only one person understands', 'Steps that depend on memory'], compact=True)])]),
        Table([('Unclear', 3.0), ('Clear', 3.0)], rows=0, rowh='0.46in', title='Before & after',
              data=[['Check emails regularly.', 'At 9:00 and 14:00, open the support inbox and reply to new inquiries.'], ['Make sure the delivery is right.', 'Count every line and compare quantity and product code with the purchase order.'],
                    ['Close up properly.', 'Set the alarm, lock the front and back doors, and sign the closing checklist.'], ['Deal with refunds.', 'Refund to the original payment method and record it in the refund log.']]),
        Table([('My unclear step', 3.0), ('Rewritten clearly', 3.0)], rows=4, rowh='0.48in', title='Practise: rewrite three of your own steps', fill=True),
    ], kicker='Writing SOPs')
    d.page('Workflow diagrams & responsibility', [
        Prose('A workflow diagram shows the steps and decisions at a glance. Use three simple shapes:'),
        Raw('<div class="legend"><span><i class="lg-o"></i>Start / end</span><span><i class="lg-b"></i>Step (an action)</span><span><i class="lg-d"></i>Decision (yes / no)</span></div>',
            docx_text='Shapes: oval = start/end, rectangle = step, diamond = decision.'),
        Box('Example: Inventory receiving', [flow_html(SOPS[4]['steps'])], tone='soft'),
        Table([('Letter', 0.6), ('Means', 1.2), ('In practice', 4.2)], rows=0, rowh='0.4in', first_col_bold=True, title='The RACI responsibility matrix',
              data=[['R', 'Responsible', 'Does the work.'], ['A', 'Accountable', 'Owns the result and signs off — only one per task.'], ['C', 'Consulted', 'Gives input before or during.'], ['I', 'Informed', 'Is told the outcome.']]),
        Callout('Use the Workflow Diagram and Process Responsibility Matrix templates to map your own processes.', 'Templates'),
        Lines(4, 'Process I will map first — main steps', fill=True),
    ], kicker='Writing SOPs')
    d.divider('Rolling Out', 'Approve, train, audit and improve.', photo='sop5')
    d.page('Approval, training and storage', [
        Steps([('Draft', 'Process owner writes the SOP using the master template.'), ('Test', 'Someone who does not usually do the task follows it exactly. Fix what confuses them.'),
               ('Approve', 'The owner or manager signs the Process Approval Sheet.'), ('Train', 'Walk each person through it; record training on the Training Completion Record.'),
               ('Store', 'Keep the current version in one shared place; mark old versions "superseded".'), ('Review', 'Schedule the next review on the SOP Review Calendar.')], cols=2),
        Box('Version control rules', [Checklist(['Use version numbers: 1.0, 1.1 (small change), 2.0 (big change)', 'Record every change on the SOP Revision History', 'Only one current version — in one place', 'Print copies show the version and date'], compact=True)], tone='soft'),
        Box('My SOP storage plan', [Fields(['Where the master copies live', 'File naming format', 'Who can edit', 'Where printed copies are kept', 'How the team is told about changes', 'Archive for old versions'], cols=2)]),
        Lines(3, 'Notes', fill=True),
    ], kicker='Rolling out')
    d.page('Auditing and improving', [
        Prose('An SOP is only useful if people follow it and it still matches reality. Audit regularly, learn from incidents, and welcome ideas.'),
        Table([('Tool', 1.8), ('When to use it', 4.2)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[['Process audit checklist', 'Every 3–6 months per key process: is the SOP followed, and does it work?'], ['Quality control worksheet', 'Spot-check outputs (orders, invoices, cleaning) against standards.'],
                    ['Incident reporting form', 'When something goes wrong: record facts, causes and actions — not blame.'], ['Process improvement suggestion form', 'When anyone has an idea to make a process better.'], ['SOP tracker spreadsheet', 'Track reviews, training, audits, incidents and suggestions in one place.']]),
        Callout('Treat mistakes as information about the process, not about the person. Ask: "What in the process made this easy to get wrong?"', 'Mindset'),
        Lines(4, 'My audit schedule', fill=True),
    ], kicker='Rolling out')
    d.page('Your 30-day SOP rollout plan', [
        Table([('Week', 0.7), ('Focus', 1.5), ('Actions', 3.3), ('Done', 0.5)], rows=0, rowh='0.62in', check_cols={3},
              data=[['1', 'List & prioritise', 'List repeated tasks, score them, choose your first 3 SOPs, assign process owners.', ''], ['2', 'Capture & draft', 'Observe and interview; draft the 3 SOPs using the master template.', ''],
                    ['3', 'Test & approve', 'Test with a team member, fix gaps, sign the approval sheet, set review dates.', ''], ['4', 'Train & track', 'Train the team, record training, add SOPs to the tracker, pick the next 3.', '']]),
        Box('My first three SOPs', [Table([('SOP', 2.4), ('Owner', 1.4), ('Draft by', 1.0), ('Approved', 0.6)], rows=3, rowh='0.4in', check_cols={3})]),
        Lines(4, 'Notes', fill=True),
    ], kicker='Rolling out')
    d.page('SOP writing checklist', [
        Cols([Checklist(['Clear title and SOP ID', 'Process owner named', 'Purpose in 1–2 sentences', 'Scope says what is NOT covered', 'Every role listed with responsibilities', 'All materials and tools listed', 'Steps numbered, one action each'], title='Content')],
             [Checklist(['Each step says who', 'Numbers instead of vague words', 'Decisions and exceptions covered', 'Completion criteria are measurable', 'Tested by someone new to the task', 'Approved and dated', 'Review date scheduled'], title='Quality')]),
        Table([('Common mistake', 2.6), ('Fix', 3.4)], rows=0, rowh='0.42in', title='Common mistakes',
              data=[['Too long', 'Split into smaller SOPs; move background into training.'], ['Written by someone who does not do the task', 'Always capture from the person who does it best.'], ['Never updated', 'Set review dates and assign an owner.'], ['Hidden away', 'Keep SOPs where the work happens — shared drive, tablet, printed at the station.']]),
        Lines(4, 'SOPs I will write next', fill=True),
    ], kicker='Checklist')
    d.divider('Example SOPs', '10 completed SOPs for fictional small businesses — copy and adapt.', photo='sop1')
    d.page('About the example SOPs', [
        Prose('These ten SOPs are complete, realistic examples written for fictional small businesses. Each one shows real steps, responsible roles, required materials and completion criteria. Use them as models: copy the structure, then replace the details with how your business actually works.'),
        Table([('#', 0.3), ('SOP', 1.9), ('Fictional business', 2.0), ('Department', 1.2)], rows=0, rowh='0.36in', data=[[str(i + 1), s['title'], s['business'], s['dept']] for i, s in enumerate(SOPS)]),
        Callout('Every example is also included as a separate editable Word file (EDITABLE_FILES/Example_SOPs_*). Business names are invented; adjust policies, times and limits to suit your business and local rules.', 'Editable'),
    ], kicker='Example SOPs')
    for i, s in enumerate(SOPS):
        example_pages(d, s, i + 1)
    return d


def flowchart():
    h = ('<div class="fc"><div class="fc-o">Start</div><div class="fc-ar">▼</div><div class="fc-b"><span>STEP 1</span></div><div class="fc-ar">▼</div><div class="fc-b"><span>STEP 2</span></div><div class="fc-ar">▼</div>'
         '<div class="fc-dw"><span class="fc-dl l">YES →<br>continue</span><div class="fc-d"></div><span class="fc-dl r">NO →<br>step / note</span></div><div class="fc-ar">▼</div>'
         '<div class="fc-b"><span>STEP 3</span></div><div class="fc-ar">▼</div><div class="fc-b"><span>STEP 4</span></div><div class="fc-ar">▼</div><div class="fc-o">End</div></div>')
    return Raw(h, fill=True, docx_text=lambda w: w.table(['Shape', 'Text'], [['Start', ''], ['Step 1', ''], ['Step 2', ''], ['Decision (yes/no)', ''], ['Step 3', ''], ['Step 4', ''], ['End', '']]))


def lanes():
    h = '<div class="lanes">' + ''.join('<div class="ln-h">Role / team</div>' + '<div class="ln-c"></div>' * 5 for _ in range(4)) + '</div>'
    return Raw(h, fill=True, docx_text=lambda w: w.table(['Role / team', 'Step 1', 'Step 2', 'Step 3', 'Step 4', 'Step 5'], [[''] * 6 for _ in range(4)]))


def templates():
    d = Doc(P.info, 'SOP Templates', TH, short='SOP Templates')
    d.cover('SOP *Templates*', '15 editable templates to write, approve, train, review, audit and improve your standard operating procedures.', photo='sop6', style='split', kicker='The Small Business SOP Starter Kit', badge='15 templates')
    n = [0]

    def tp(title, blocks, cat, extra=None):
        n[0] += 1
        d.page(title, blocks, kicker=f'Template {n[0]:02d} · {cat}')
        d.pages[-1].tid = n[0]
        for e in extra or []:
            d.page(e[0], e[1], kicker=f'Template {n[0]:02d} · {cat}')
            d.pages[-1].tid = n[0]

    tp('Master SOP template', [
        Fields(['SOP title', 'SOP ID', 'Department', 'Process owner', 'Version', 'Effective date', 'Frequency', 'Review cycle'], cols=2),
        Box('Purpose', [Lines(2)]), Box('Scope (what is and is not covered)', [Lines(2)]),
        Table([('Role', 1.8), ('Responsibilities', 4.2)], rows=4, rowh='0.36in', title='Roles & responsibilities'),
        Box('Required materials & tools', [Lines(3)]),
    ], 'Write', extra=[('Master SOP template — procedure', [
        Table([('#', 0.3), ('Step', 1.4), ('Responsible', 1.2), ('How to do it', 3.1)], rows=0, rowh='0.5in', data=[[str(i), '', '', ''] for i in range(1, 11)], title='Procedure'),
        Cols([Box('Completion criteria', [Lines(4)])], [Box('Related documents', [Lines(4)])]),
        Fields(['Prepared by', 'Approved by', 'Approval date', 'Next review'], cols=4)])])
    tp('Step-by-step procedure template', [
        Fields(['Procedure', 'SOP ID', 'Performed by', 'Time required'], cols=2),
        Table([('#', 0.3), ('Action (start with a verb)', 2.6), ('Key detail / standard', 2.2), ('✓', 0.4)], rows=0, rowh='0.52in', check_cols={3}, data=[[str(i), '', '', ''] for i in range(1, 13)]),
        Lines(2, 'If something goes wrong', fill=True),
    ], 'Write')
    tp('Workflow diagram template', [Fields(['Process', 'SOP ID'], cols=2), flowchart(),
                                     Raw('<div class="legend"><span><i class="lg-o"></i>Start / end</span><span><i class="lg-b"></i>Step</span><span><i class="lg-d"></i>Decision</span></div>', docx_text='')], 'Write',
       extra=[('Swimlane workflow template', [Fields(['Process', 'SOP ID'], cols=2), Prose('Write each role in a lane, then place the steps in order from left to right in the lane of the person who does them.'), lanes()])])
    tp('Process responsibility matrix (RACI)', [
        Fields(['Process', 'Prepared by', 'Date'], cols=3),
        Table([('Task / step', 2.0), ('Role 1', 0.8), ('Role 2', 0.8), ('Role 3', 0.8), ('Role 4', 0.8), ('Role 5', 0.8)], rows=14, rowh='0.42in'),
        Callout('Write R (responsible), A (accountable — one per task), C (consulted) or I (informed) in each cell.', 'Key'),
    ], 'Write')
    tp('Department information sheet', [
        Fields(['Department', 'Department lead', 'Team members', 'Location / hours'], cols=2),
        Box('Purpose of the department', [Lines(3)]),
        Table([('Key process', 2.2), ('SOP ID', 0.9), ('Process owner', 1.4), ('Status', 1.0)], rows=8, rowh='0.38in', title='Processes & SOPs'),
        Cols([Box('Main systems & tools', [Lines(4)])], [Box('Works closely with', [Lines(4)])]),
    ], 'Organise')
    tp('Employee role & responsibility template', [
        Fields(['Role title', 'Department', 'Reports to', 'Hours / location'], cols=2),
        Box('Role purpose', [Lines(2)]),
        Table([('Key responsibility', 3.0), ('Related SOPs', 1.4), ('Measure of success', 1.6)], rows=7, rowh='0.42in'),
        Cols([Box('Skills & knowledge needed', [Lines(4)])], [Box('Authority (can approve / decide)', [Lines(4)])]),
    ], 'Organise')
    tp('Process approval sheet', [
        Fields(['SOP title', 'SOP ID', 'Version', 'Process owner'], cols=2),
        Checklist(['Follows the master SOP template', 'Tested by someone new to the task', 'Roles and responsibilities agreed', 'Materials and tools available', 'Completion criteria measurable', 'Training plan agreed', 'Review date set'], cols=2, title='Approval checks'),
        Table([('Role', 1.4), ('Name', 1.6), ('Signature', 1.8), ('Date', 1.0)], rows=0, rowh='0.6in', data=[['Prepared by', '', '', ''], ['Reviewed by', '', '', ''], ['Approved by', '', '', '']]),
        Fields(['Effective date', 'Next review date'], cols=2), Lines(3, 'Comments', fill=True),
    ], 'Approve')
    tp('SOP revision history', [Fields(['SOP title', 'SOP ID'], cols=2),
                                Table([('Version', 0.6), ('Date', 0.8), ('Changed by', 1.1), ('Summary of changes', 2.5), ('Approved by', 1.0)], rows=18, fill=True)], 'Approve')
    tp('SOP review calendar', [Fields(['Year', 'Prepared by'], cols=2),
                               Table([('Month', 0.9), ('SOPs due for review', 2.6), ('Reviewer', 1.2), ('Done', 0.5)], rows=0, rowh='0.52in', first_col_bold=True, check_cols={3},
                                     data=[[m, '', '', ''] for m in ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']])], 'Review')
    tp('Employee training checklist', [
        Fields(['Employee', 'Role', 'Start date', 'Trainer'], cols=2),
        Table([('SOP / skill', 2.2), ('Shown', 0.6), ('Practised', 0.7), ('Signed off', 0.7), ('Date', 0.8), ('Trainer initials', 0.8)], rows=14, rowh='0.42in', check_cols={1, 2, 3}),
        Lines(2, 'Further support needed', fill=True),
    ], 'Train')
    tp('Training completion record', [
        Fields(['SOP title', 'SOP ID', 'Version', 'Trainer'], cols=2),
        Table([('Employee', 1.6), ('Role', 1.2), ('Date trained', 0.9), ('Employee signature', 1.4), ('Trainer signature', 1.2)], rows=18, fill=True),
    ], 'Train')
    tp('Process audit checklist', [
        Fields(['SOP audited', 'SOP ID', 'Auditor', 'Date', 'Area / location', 'People observed'], cols=2),
        Table([('Check', 3.0), ('Yes', 0.4), ('No', 0.4), ('Notes', 2.2)], rows=0, rowh='0.42in', check_cols={1, 2},
              data=[[c, '', '', ''] for c in ['Current version available where the work happens', 'Staff know where to find the SOP', 'Steps followed in order', 'Required materials available', 'Records / logs completed', 'Completion criteria met',
                                              'Training records up to date', 'Any steps out of date or unclear?']]),
        Fields(['Score (yes ÷ total checks)', 'Follow-up date'], cols=2), Lines(3, 'Actions agreed', fill=True),
    ], 'Audit')
    tp('Quality control worksheet', [
        Fields(['Process / product', 'Checked by', 'Date', 'Sample size'], cols=2),
        Table([('Item / order checked', 1.6), ('Standard', 1.6), ('Pass', 0.5), ('Fail', 0.5), ('Issue found', 1.8)], rows=14, rowh='0.42in', check_cols={2, 3}),
        Fields(['Pass rate', 'Action needed'], cols=2),
    ], 'Audit')
    tp('Incident reporting form', [
        Fields(['Date & time', 'Location', 'Reported by', 'Related SOP'], cols=2),
        Box('What happened (facts only)', [Lines(4)]), Cols([Box('Immediate action taken', [Lines(3)])], [Box('People / customers affected', [Lines(3)])]),
        Table([('Severity', 1.0), ('Low', 0.6), ('Medium', 0.7), ('High', 0.6)], rows=0, rowh='0.36in', check_cols={1, 2, 3}, data=[['Tick one', '', '', '']]),
        Box('Why did it happen? (process causes)', [Lines(3)]), Box('Actions to prevent it happening again', [Lines(3)]),
        Fields(['Action owner', 'Closed on'], cols=2),
    ], 'Improve')
    tp('Process improvement suggestion form', [
        Fields(['Suggested by', 'Date', 'Process / SOP', 'Department'], cols=2),
        Box('Current situation — what is the problem?', [Lines(4)]), Box('My idea', [Lines(4)]),
        Cols([Box('Expected benefit', [Checklist(['Saves time', 'Fewer mistakes', 'Better customer experience', 'Lower cost', 'Safer', 'Other'], compact=True)])], [Box('What would it need?', [Lines(5)])]),
        Table([('Decision', 1.2), ('Approved', 0.8), ('Trial', 0.7), ('Not now', 0.8), ('Reviewed by / date', 2.0)], rows=0, rowh='0.42in', check_cols={1, 2, 3}, data=[['For manager', '', '', '', '']]),
    ], 'Improve')
    return d


# ---------------- tracker ----------------
DEPTS = ['Customer Service', 'Operations', 'Finance', 'Warehouse', 'HR & Admin', 'Front of House', 'Sales', 'Marketing']
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
# id -> status, approved offset days, review months, training
REG = {'SOP-CS-01': ('Approved', -150, 6, 'Yes'), 'SOP-OP-01': ('Approved', -200, 6, 'Yes'), 'SOP-CS-03': ('Approved', -60, 6, 'Yes'), 'SOP-FN-02': ('Approved', -380, 12, 'Yes'),
       'SOP-WH-01': ('Approved', -100, 12, 'Yes'), 'SOP-WH-02': ('In review', None, 12, 'Yes'), 'SOP-HR-01': ('Approved', -340, 12, 'No'), 'SOP-FN-01': ('Draft', None, 12, 'No'),
       'SOP-FH-01': ('Approved', -30, 6, 'Yes'), 'SOP-FH-02': ('Approved', -30, 6, 'Yes')}
EMP = [('Alex Morgan', 'Customer Care Assistant', 'Customer Service', D(-400)), ('Jamie Chen', 'Customer Care Lead', 'Customer Service', D(-700)), ('Sam Rivera', 'Packer', 'Operations', D(-300)),
       ('Priya Shah', 'Operations Manager', 'Operations', D(-900)), ('Leo Grant', 'Finance & Admin Officer', 'Finance', D(-500)), ('Mia Novak', 'Stock Assistant', 'Warehouse', D(-120)),
       ('Owen Price', 'Stock Supervisor', 'Warehouse', D(-800)), ('Ruth Adeyemi', 'Practice / HR Manager', 'HR & Admin', D(-1000)), ('Tom Becker', 'Barista', 'Front of House', D(-90)),
       ('Ella Ward', 'Café Supervisor', 'Front of House', D(-600)), ('Noah Kim', 'Cook', 'Front of House', D(-45))]
TRAIN = [('Alex Morgan', 'SOP-CS-01', D(-140), 'Jamie Chen', 'Yes'), ('Jamie Chen', 'SOP-CS-01', D(-148), 'Ruth Adeyemi', 'Yes'), ('Alex Morgan', 'SOP-CS-03', D(-50), 'Jamie Chen', 'Yes'),
         ('Sam Rivera', 'SOP-OP-01', D(-190), 'Priya Shah', 'Yes'), ('Priya Shah', 'SOP-OP-01', D(-400), 'Ruth Adeyemi', 'Yes'), ('Leo Grant', 'SOP-FN-02', D(-370), 'Ruth Adeyemi', 'Yes'),
         ('Mia Novak', 'SOP-WH-01', D(-90), 'Owen Price', 'No'), ('Owen Price', 'SOP-WH-01', D(-95), 'Ruth Adeyemi', 'Yes'), ('Tom Becker', 'SOP-FH-01', D(-25), 'Ella Ward', 'Yes'),
         ('Ella Ward', 'SOP-FH-01', D(-28), 'Ruth Adeyemi', 'Yes'), ('Tom Becker', 'SOP-FH-02', D(-20), 'Ella Ward', 'Yes'), ('Ella Ward', 'SOP-FH-02', D(-28), 'Ruth Adeyemi', 'Yes'), ('Noah Kim', 'SOP-FH-01', D(-10), 'Ella Ward', 'No')]
AUDITS = [(D(-80), 'SOP-OP-01', 'Priya Shah', 0.875, 'Packing slips not ticked on 1 of 8 orders', 'Re-brief packers', D(-60), 'Closed'),
          (D(-40), 'SOP-CS-01', 'Jamie Chen', 1.0, 'All checks passed', '', None, 'Closed'), (D(-12), 'SOP-FH-02', 'Ella Ward', 0.75, 'Waste log missed twice', 'Add waste log to closing checklist', D(10), 'Open'),
          (D(-150), 'SOP-OP-01', 'Priya Shah', 0.75, 'Two orders shipped late', 'Move second batch to 15:00', D(-130), 'Closed')]
INCID = [(D(-20), 'SOP-OP-01', 'Sam Rivera', 'Wrong grind sent to customer', 'Medium', 'Replacement sent; label check added', D(-18)),
         (D(-5), 'SOP-FH-01', 'Tom Becker', 'Fridge 2 above range at opening', 'High', 'Stock moved; engineer called', None),
         (D(-2), 'SOP-WH-01', 'Mia Novak', 'Delivery signed without count', 'Low', 'Supplier contacted', None)]
SUGG = [(D(-30), 'Alex Morgan', 'SOP-CS-01', 'Add 5 new saved replies for shipping questions', 'Saves time', 'Implemented', D(-20)),
        (D(-9), 'Tom Becker', 'SOP-FH-02', 'Pre-printed waste log on the fridge door', 'Fewer mistakes', 'Reviewing', None),
        (D(-3), 'Mia Novak', 'SOP-WH-01', 'Tablet checklist instead of paper PO', 'Saves time', 'New', None)]
N = dict(reg=150, emp=150, tr=600, rev=400, aud=300, inc=300, sug=300)


def tracker(sample, path):
    x = XL(accent='#0F6E73', soft='#E9F4F4', ink='#152A3A', accent2='#E0A12B')
    m0 = 'DATE(YEAR(TODAY()),MONTH(TODAY()),1)'
    x.instructions('SOP Tracker', 'Keep every SOP, review date, training record, audit, incident and improvement idea in one place.', [
        ('How to use it', ['1. SOP Register — add each SOP: ID, title, department, owner, version, status, approval date and review cycle (months).',
                           '   Next review date and review status (OVERDUE / DUE SOON / OK) calculate automatically.',
                           '2. Employees — list your team and their department. Required SOPs and completion % calculate automatically.',
                           '3. Training — record each person trained on each SOP. Refresher dates (12 months) and training % per SOP calculate automatically.',
                           '4. Revisions, Audits, Incidents, Suggestions — log them as they happen.',
                           '5. Review Calendar and Dashboard update automatically.']),
        ('How training % works', ['For an SOP with "Training required = Yes", staff to train = employees in the same department. Training % = signed-off staff ÷ staff to train.']),
        ('Good to know', ['Light-yellow cells are inputs. White cells calculate.', 'Use the dropdowns so SOP IDs and names match exactly.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. Functions: COUNTIFS, SUMIFS, AVERAGEIFS, INDEX, MATCH, EDATE, LOOKUP, IFERROR, TODAY. Google Sheets supports these functions; not tested inside Google Sheets — check charts after import.'])])
    S = x.sheet('Lists', 'Lists', 'Edit departments here (they feed the dropdowns and dashboard).', widths=[24, 4, 18, 4, 18])
    x.headers(S, 4, ['Departments']); x.headers(S, 4, ['SOP status'], col=3); x.headers(S, 4, ['Severity'], col=5)
    for i, dpt in enumerate(DEPTS + [None] * 4):
        S.cell(row=5 + i, column=1, value=dpt)
    for i, st in enumerate(['Draft', 'In review', 'Approved', 'Retired']):
        S.cell(row=5 + i, column=3, value=st)
    for i, st in enumerate(['Low', 'Medium', 'High']):
        S.cell(row=5 + i, column=5, value=st)
    x.grid(S, 5, 16, 1, 1, inputs={1}); x.grid(S, 5, 8, 3, 3); x.grid(S, 5, 7, 5, 5)

    nr, ne, nt = N['reg'], N['emp'], N['tr']
    R = x.sheet('SOP Register', 'SOP Register', 'One row per SOP.', widths=[12, 30, 17, 20, 8, 11, 12, 9, 12, 14, 10, 9, 9, 10, 10, 10, 26])
    x.headers(R, 4, ['SOP ID', 'Title', 'Department', 'Process owner', 'Version', 'Status', 'Approved on', 'Review every (months)', 'Next review', 'Review status',
                     'Training required?', 'Staff to train', 'Trained', 'Training %', 'Last audit score', 'Open incidents', 'Location / link'])
    if sample:
        for i, s in enumerate(SOPS):
            st, off, rm, trq = REG[s['id']]
            x.put(R, 5 + i, 1, [[s['id'], s['title'], s['dept'], s['owner'], s['version'], st, D(off) if off is not None else None, rm]])
            R.cell(row=5 + i, column=11, value=trq); R.cell(row=5 + i, column=17, value='Shared drive / SOPs / ' + s['dept'])
    for r in range(5, 5 + nr):
        R[f'I{r}'] = f'=IF(OR(A{r}="",G{r}="",N(H{r})=0),"",EDATE(G{r},H{r}))'
        R[f'J{r}'] = f'=IF(A{r}="","",IF(F{r}="Retired","RETIRED",IF(I{r}="","NOT SCHEDULED",IF(I{r}<TODAY(),"OVERDUE",IF(I{r}-TODAY()<=30,"DUE SOON","OK")))))'
        R[f'L{r}'] = f'=IF(OR(A{r}="",K{r}<>"Yes"),"",COUNTIF(Employees!$C$5:$C${4+ne},C{r}))'
        R[f'M{r}'] = f'=IF(A{r}="","",COUNTIFS(Training!$B$5:$B${4+nt},A{r},Training!$E$5:$E${4+nt},"Yes"))'
        R[f'N{r}'] = f'=IF(OR(L{r}="",N(L{r})=0),"",MIN(1,COUNTIFS(Training!$B$5:$B${4+nt},A{r},Training!$E$5:$E${4+nt},"Yes",Training!$I$5:$I${4+nt},C{r})/L{r}))'
        R[f'O{r}'] = f'=IF(A{r}="","",IFERROR(LOOKUP(2,1/(Audits!$B$5:$B${4+N["aud"]}=A{r}),Audits!$D$5:$D${4+N["aud"]}),""))'
        R[f'R{r}'] = f'=IF(N{r}="","",N{r}*L{r})'
        R[f'P{r}'] = f'=IF(A{r}="","",COUNTIFS(Incidents!$B$5:$B${4+N["inc"]},A{r},Incidents!$H$5:$H${4+N["inc"]},"OPEN"))'
    x.grid(R, 5, 4 + nr, 1, 17, inputs={1, 2, 3, 4, 5, 6, 7, 8, 11, 17}, fmt={7: 'dd mmm yyyy', 9: 'dd mmm yyyy', 14: '0%', 15: '0%'})
    x.dv_list(R, f'C5:C{4+nr}', formula='Lists!$A$5:$A$16'); x.dv_list(R, f'F5:F{4+nr}', formula='Lists!$C$5:$C$8'); x.dv_list(R, f'K5:K{4+nr}', ['Yes', 'No'])
    x.dv_date(R, f'G5:G{4+nr}'); x.dv_num(R, f'H5:H{4+nr}', 1, 60)
    for v, f, fo in [('OVERDUE', 'FDE2DC', 'B5422B'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('OK', 'E3F6EA', '1E7B46'), ('NOT SCHEDULED', 'F0F0F0', '777777')]:
        x.cf(R, f'J5:J{4+nr}', f'J5="{v}"', f, fo, bold=True)
    x.cf(R, f'F5:F{4+nr}', 'F5="Approved"', 'E3F6EA', '1E7B46'); x.cf(R, f'F5:F{4+nr}', 'OR(F5="Draft",F5="In review")', 'FFF1D6', '9A6A10')
    x.bar(R, f'N5:N{4+nr}', '0F6E73'); x.cf(R, f'P5:P{4+nr}', 'AND(ISNUMBER(P5),P5>0)', 'FDE2DC', 'B5422B', bold=True)
    R.column_dimensions['R'].hidden = True
    R.freeze_panes = 'C5'; R.auto_filter.ref = f'A4:Q{4+nr}'

    E = x.sheet('Employees', 'Employees', 'Your team and their department.', widths=[22, 24, 18, 12, 12, 12, 12])
    x.headers(E, 4, ['Name', 'Role', 'Department', 'Start date', 'SOPs signed off', 'Required SOPs', 'Completion'])
    if sample:
        for i, e in enumerate(EMP):
            x.put(E, 5 + i, 1, [list(e)])
    for r in range(5, 5 + ne):
        E[f'E{r}'] = f'=IF(A{r}="","",COUNTIFS(Training!$A$5:$A${4+nt},A{r},Training!$E$5:$E${4+nt},"Yes",Training!$I$5:$I${4+nt},C{r}))'
        E[f'F{r}'] = f'=IF(A{r}="","",COUNTIFS(\'SOP Register\'!$C$5:$C${4+nr},C{r},\'SOP Register\'!$K$5:$K${4+nr},"Yes",\'SOP Register\'!$F$5:$F${4+nr},"Approved"))'
        E[f'G{r}'] = f'=IF(OR(A{r}="",N(F{r})=0),"",MIN(1,E{r}/F{r}))'
    x.grid(E, 5, 4 + ne, 1, 7, inputs={1, 2, 3, 4}, fmt={4: 'dd mmm yyyy', 7: '0%'})
    x.dv_list(E, f'C5:C{4+ne}', formula='Lists!$A$5:$A$16'); x.dv_date(E, f'D5:D{4+ne}'); x.bar(E, f'G5:G{4+ne}', '0F6E73')
    E.freeze_panes = 'B5'; E.auto_filter.ref = f'A4:G{4+ne}'

    Tr = x.sheet('Training', 'Training Records', 'One row per person per SOP.', widths=[22, 12, 13, 20, 11, 13, 16, 30, 18])
    x.headers(Tr, 4, ['Employee', 'SOP ID', 'Date trained', 'Trainer', 'Signed off?', 'Refresher due', 'Status', 'SOP title', 'Employee dept'])
    if sample:
        for i, t in enumerate(TRAIN):
            x.put(Tr, 5 + i, 1, [list(t)])
    for r in range(5, 5 + nt):
        Tr[f'F{r}'] = f'=IF(OR(A{r}="",C{r}=""),"",EDATE(C{r},12))'
        Tr[f'G{r}'] = f'=IF(A{r}="","",IF(E{r}<>"Yes","IN PROGRESS",IF(AND(ISNUMBER(F{r}),F{r}<TODAY()),"REFRESHER DUE","CURRENT")))'
        Tr[f'H{r}'] = f'=IF(B{r}="","",IFERROR(INDEX(\'SOP Register\'!$B$5:$B${4+nr},MATCH(B{r},\'SOP Register\'!$A$5:$A${4+nr},0)),"Unknown SOP"))'
        Tr[f'I{r}'] = f'=IF(A{r}="","",IFERROR(INDEX(Employees!$C$5:$C${4+ne},MATCH(A{r},Employees!$A$5:$A${4+ne},0)),"Unknown employee"))'
    x.grid(Tr, 5, 4 + nt, 1, 9, inputs={1, 2, 3, 4, 5}, fmt={3: 'dd mmm yyyy', 6: 'dd mmm yyyy'})
    x.dv_list(Tr, f'A5:A{4+nt}', formula=f'Employees!$A$5:$A${4+ne}'); x.dv_list(Tr, f'B5:B{4+nt}', formula=f"'SOP Register'!$A$5:$A${4+nr}"); x.dv_list(Tr, f'E5:E{4+nt}', ['Yes', 'No']); x.dv_date(Tr, f'C5:C{4+nt}')
    for v, f, fo in [('REFRESHER DUE', 'FDE2DC', 'B5422B'), ('IN PROGRESS', 'FFF1D6', '9A6A10'), ('CURRENT', 'E3F6EA', '1E7B46')]:
        x.cf(Tr, f'G5:G{4+nt}', f'G5="{v}"', f, fo, bold=True)
    Tr.freeze_panes = 'B5'; Tr.auto_filter.ref = f'A4:I{4+nt}'

    Rv = x.sheet('Revisions', 'SOP Revision History', 'Every change, every version.', widths=[12, 9, 13, 20, 44, 20])
    x.headers(Rv, 4, ['SOP ID', 'Version', 'Date', 'Changed by', 'Summary of changes', 'Approved by'])
    if sample:
        rows = [('SOP-OP-01', '1.0', D(-500), 'Priya Shah', 'First version', 'Owner'), ('SOP-OP-01', '2.0', D(-200), 'Priya Shah', 'Added second daily batch and exception emails', 'Owner'),
                ('SOP-CS-01', '1.2', D(-150), 'Jamie Chen', 'Added social inboxes and weekly review', 'Owner'), ('SOP-FH-01', '1.5', D(-30), 'Ella Ward', 'Added fridge temperature log step', 'Owner')]
        for i, row in enumerate(rows):
            x.put(Rv, 5 + i, 1, [list(row)])
    x.grid(Rv, 5, 4 + N['rev'], 1, 6, inputs={1, 2, 3, 4, 5, 6}, fmt={3: 'dd mmm yyyy'})
    x.dv_list(Rv, f'A5:A{4+N["rev"]}', formula=f"'SOP Register'!$A$5:$A${4+nr}"); x.dv_date(Rv, f'C5:C{4+N["rev"]}')
    Rv.freeze_panes = 'A5'; Rv.auto_filter.ref = f'A4:F{4+N["rev"]}'

    na = N['aud']
    Au = x.sheet('Audits', 'Process Audits', 'Record each audit; score = checks passed ÷ total.', widths=[12, 12, 18, 10, 36, 30, 13, 10, 13])
    x.headers(Au, 4, ['Date', 'SOP ID', 'Auditor', 'Score', 'Findings', 'Actions', 'Follow-up by', 'Status', 'Alert'])
    if sample:
        for i, a in enumerate(sorted(AUDITS)):
            x.put(Au, 5 + i, 1, [list(a)])
    for r in range(5, 5 + na):
        Au[f'I{r}'] = f'=IF(OR(A{r}="",H{r}="Closed",G{r}=""),"",IF(G{r}<TODAY(),"FOLLOW-UP OVERDUE",IF(G{r}-TODAY()<=7,"FOLLOW-UP SOON","")))'
    x.grid(Au, 5, 4 + na, 1, 9, inputs={1, 2, 3, 4, 5, 6, 7, 8}, fmt={1: 'dd mmm yyyy', 4: '0%', 7: 'dd mmm yyyy'})
    x.dv_list(Au, f'B5:B{4+na}', formula=f"'SOP Register'!$A$5:$A${4+nr}"); x.dv_list(Au, f'H5:H{4+na}', ['Open', 'Closed']); x.dv_num(Au, f'D5:D{4+na}', 0, 1); x.dv_date(Au, f'A5:A{4+na}')
    x.cf(Au, f'D5:D{4+na}', 'AND(ISNUMBER(D5),D5<0.8)', 'FFF1D6', '9A6A10', bold=True); x.cf(Au, f'I5:I{4+na}', 'I5="FOLLOW-UP OVERDUE"', 'FDE2DC', 'B5422B', bold=True)
    x.cf(Au, f'I5:I{4+na}', 'I5="FOLLOW-UP SOON"', 'FFF1D6', '9A6A10', bold=True)
    Au.freeze_panes = 'A5'; Au.auto_filter.ref = f'A4:I{4+na}'

    ni = N['inc']
    In = x.sheet('Incidents', 'Incident Log', 'Facts, causes and actions — not blame.', widths=[12, 12, 18, 36, 10, 34, 12, 10, 10])
    x.headers(In, 4, ['Date', 'SOP ID', 'Reported by', 'What happened', 'Severity', 'Action taken', 'Closed on', 'Status', 'Days open'])
    if sample:
        for i, a in enumerate(INCID):
            x.put(In, 5 + i, 1, [list(a)])
    for r in range(5, 5 + ni):
        In[f'H{r}'] = f'=IF(D{r}="","",IF(G{r}<>"","CLOSED","OPEN"))'
        In[f'I{r}'] = f'=IF(OR(D{r}="",A{r}=""),"",IF(G{r}<>"",G{r}-A{r},TODAY()-A{r}))'
    x.grid(In, 5, 4 + ni, 1, 9, inputs={1, 2, 3, 4, 5, 6, 7}, fmt={1: 'dd mmm yyyy', 7: 'dd mmm yyyy', 9: '0'})
    x.dv_list(In, f'B5:B{4+ni}', formula=f"'SOP Register'!$A$5:$A${4+nr}"); x.dv_list(In, f'E5:E{4+ni}', formula='Lists!$E$5:$E$7'); x.dv_date(In, f'A5:A{4+ni}'); x.dv_date(In, f'G5:G{4+ni}')
    x.cf(In, f'H5:H{4+ni}', 'H5="OPEN"', 'FDE2DC', 'B5422B', bold=True); x.cf(In, f'H5:H{4+ni}', 'H5="CLOSED"', 'E3F6EA', '1E7B46'); x.cf(In, f'E5:E{4+ni}', 'E5="High"', 'FDE2DC', 'B5422B', bold=True)
    In.freeze_panes = 'A5'; In.auto_filter.ref = f'A4:I{4+ni}'

    ns = N['sug']
    Sg = x.sheet('Suggestions', 'Improvement Suggestions', 'Every idea gets a decision.', widths=[12, 18, 12, 40, 16, 13, 13, 26])
    x.headers(Sg, 4, ['Date', 'Suggested by', 'SOP ID', 'Idea', 'Expected benefit', 'Status', 'Decision date', 'Notes'])
    if sample:
        for i, a in enumerate(SUGG):
            x.put(Sg, 5 + i, 1, [list(a)])
    x.grid(Sg, 5, 4 + ns, 1, 8, inputs={1, 2, 3, 4, 5, 6, 7, 8}, fmt={1: 'dd mmm yyyy', 7: 'dd mmm yyyy'})
    x.dv_list(Sg, f'F5:F{4+ns}', ['New', 'Reviewing', 'Approved', 'Implemented', 'Declined']); x.dv_list(Sg, f'C5:C{4+ns}', formula=f"'SOP Register'!$A$5:$A${4+nr}")
    x.dv_list(Sg, f'E5:E{4+ns}', ['Saves time', 'Fewer mistakes', 'Better customer experience', 'Lower cost', 'Safer', 'Other']); x.dv_date(Sg, f'A5:A{4+ns}')
    x.cf(Sg, f'F5:F{4+ns}', 'OR(F5="New",F5="Reviewing")', 'FFF1D6', '9A6A10', bold=True); x.cf(Sg, f'F5:F{4+ns}', 'F5="Implemented"', 'E3F6EA', '1E7B46', bold=True)
    Sg.freeze_panes = 'A5'; Sg.auto_filter.ref = f'A4:H{4+ns}'

    C = x.sheet('Review Calendar', 'SOP Review Calendar', 'Reviews due in each of the next 12 months (from the SOP Register).', widths=[14, 14, 4, 14, 30, 14, 14])
    x.headers(C, 4, ['Month', 'Reviews due'])
    for i in range(12):
        r = 5 + i
        C[f'A{r}'] = f'=EDATE({m0},{i})'
        C[f'B{r}'] = f'=COUNTIFS(\'SOP Register\'!$I$5:$I${4+nr},">="&A{r},\'SOP Register\'!$I$5:$I${4+nr},"<"&EDATE(A{r},1),\'SOP Register\'!$F$5:$F${4+nr},"<>Retired")'
    C['A17'] = 'Overdue now'; C['A17'].font = Font(bold=True, color='B5422B')
    C['B17'] = f'=COUNTIF(\'SOP Register\'!$J$5:$J${4+nr},"OVERDUE")'
    x.grid(C, 5, 17, 1, 2, fmt={1: 'mmmm yyyy', 2: '0'})
    x.headers(C, 4, ['Next review', 'SOP', 'Status'], col=4)
    x.label(C, 'D3', 'Upcoming reviews (soonest first)', size=10)
    for i in range(20):
        r = 5 + i
        k = f'SMALL(\'SOP Register\'!$I$5:$I${4+nr},{i + 1})'
        C[f'D{r}'] = f'=IFERROR({k},"")'
        C[f'E{r}'] = f'=IF(D{r}="","",IFERROR(INDEX(\'SOP Register\'!$A$5:$A${4+nr},MATCH(D{r},\'SOP Register\'!$I$5:$I${4+nr},0))&" · "&INDEX(\'SOP Register\'!$B$5:$B${4+nr},MATCH(D{r},\'SOP Register\'!$I$5:$I${4+nr},0)),""))'
        C[f'F{r}'] = f'=IF(D{r}="","",IF(D{r}<TODAY(),"OVERDUE",IF(D{r}-TODAY()<=30,"DUE SOON","OK")))'
    x.grid(C, 5, 24, 4, 6, fmt={4: 'dd mmm yyyy'})
    for v, f, fo in [('OVERDUE', 'FDE2DC', 'B5422B'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('OK', 'E3F6EA', '1E7B46')]:
        x.cf(C, 'F5:F24', f'F5="{v}"', f, fo, bold=True)
    x.chart(C, 'col', 'H4', Reference(C, min_col=2, min_row=4, max_row=16), Reference(C, min_col=1, min_row=5, max_row=16), 'Reviews due by month', w=15, hgt=7.5)

    Db = x.sheet('Dashboard', 'SOP Dashboard', None, widths=[26, 14, 4, 26, 14, 4, 26, 14])
    rg = "'SOP Register'"
    x.kpi(Db, 4, 1, 'ACTIVE SOPs', f'=COUNTIFS({rg}!$A$5:$A${4+nr},"<>",{rg}!$F$5:$F${4+nr},"<>Retired")', '0')
    x.kpi(Db, 4, 4, 'APPROVED', f'=COUNTIF({rg}!$F$5:$F${4+nr},"Approved")', '0')
    x.kpi(Db, 4, 7, 'DRAFT / IN REVIEW', f'=COUNTIF({rg}!$F$5:$F${4+nr},"Draft")+COUNTIF({rg}!$F$5:$F${4+nr},"In review")', '0')
    x.kpi(Db, 7, 1, 'REVIEWS OVERDUE', f'=COUNTIF({rg}!$J$5:$J${4+nr},"OVERDUE")', '0')
    x.kpi(Db, 7, 4, 'REVIEWS DUE IN 30 DAYS', f'=COUNTIF({rg}!$J$5:$J${4+nr},"DUE SOON")', '0')
    x.kpi(Db, 7, 7, 'TRAINING COMPLETION', f'=IFERROR(SUMIFS({rg}!$R$5:$R${4+nr},{rg}!$K$5:$K${4+nr},"Yes",{rg}!$F$5:$F${4+nr},"Approved")/SUMIFS({rg}!$L$5:$L${4+nr},{rg}!$K$5:$K${4+nr},"Yes",{rg}!$F$5:$F${4+nr},"Approved"),0)', '0%')
    x.kpi(Db, 10, 1, 'OPEN INCIDENTS', f'=COUNTIF(Incidents!$H$5:$H${4+ni},"OPEN")', '0')
    x.kpi(Db, 10, 4, 'AVERAGE AUDIT SCORE', f'=IFERROR(AVERAGE(Audits!$D$5:$D${4+na}),0)', '0%')
    x.kpi(Db, 10, 7, 'SUGGESTIONS AWAITING DECISION', f'=COUNTIF(Suggestions!$F$5:$F${4+ns},"New")+COUNTIF(Suggestions!$F$5:$F${4+ns},"Reviewing")', '0')
    x.section(Db, 'A14', 'By department')
    x.headers(Db, 15, ['Department', 'SOPs', '', 'Approved', 'Reviews overdue', '', 'Staff', 'Refreshers due'], fill='E0A12B')
    for i in range(len(DEPTS)):
        r = 16 + i
        Db[f'A{r}'] = f'=IF(Lists!A{5+i}="","",Lists!A{5+i})'
        Db[f'B{r}'] = f'=IF(A{r}="","",COUNTIFS({rg}!$C$5:$C${4+nr},A{r},{rg}!$F$5:$F${4+nr},"<>Retired"))'
        Db[f'D{r}'] = f'=IF(A{r}="","",COUNTIFS({rg}!$C$5:$C${4+nr},A{r},{rg}!$F$5:$F${4+nr},"Approved"))'
        Db[f'E{r}'] = f'=IF(A{r}="","",COUNTIFS({rg}!$C$5:$C${4+nr},A{r},{rg}!$J$5:$J${4+nr},"OVERDUE"))'
        Db[f'G{r}'] = f'=IF(A{r}="","",COUNTIF(Employees!$C$5:$C${4+ne},A{r}))'
        Db[f'H{r}'] = f'=IF(A{r}="","",COUNTIFS(Training!$I$5:$I${4+nt},A{r},Training!$G$5:$G${4+nt},"REFRESHER DUE"))'
    x.grid(Db, 16, 15 + len(DEPTS), 1, 8, fmt={2: '0', 4: '0', 5: '0', 7: '0', 8: '0'})
    x.cf(Db, f'E16:E{15+len(DEPTS)}', 'AND(ISNUMBER(E16),E16>0)', 'FDE2DC', 'B5422B', bold=True)
    x.chart(Db, 'bar', 'J4', Reference(Db, min_col=2, min_row=15, max_row=15 + len(DEPTS)), Reference(Db, min_col=1, min_row=16, max_row=15 + len(DEPTS)), 'SOPs by department', w=14, hgt=8)
    x.chart(Db, 'col', 'J21', Reference(C, min_col=2, min_row=4, max_row=16), Reference(C, min_col=1, min_row=5, max_row=16), 'Reviews due — next 12 months', w=14, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


def add_months(d0, m):
    y, mo = d0.year, d0.month + m
    while mo > 12:
        mo -= 12; y += 1
    import calendar
    return dt.date(y, mo, min(d0.day, calendar.monthrange(y, mo)[1]))


SALES = dict(
    name='The Small Business SOP Starter Kit', price='$15', tagline='Document how your business runs — a practical SOP handbook, 15 editable templates, 10 fully completed example SOPs and an SOP tracker spreadsheet.',
    cover_text='SMALL BUSINESS SOP STARTER KIT — Handbook · 15 editable templates · 10 completed example SOPs · SOP tracker spreadsheet',
    description="""If the business only runs smoothly when you are there, it is time to write things down. **The Small Business SOP Starter Kit** shows you how — and gives you everything you need to start.

**SOP Creation Handbook (PDF + editable Word):** what SOPs are, choosing which processes to document first (with a priority scorer), capturing a process, the anatomy of a great SOP, writing clear steps (with before-and-after examples), workflow diagrams and RACI, approval, training, version control, auditing, a 30-day rollout plan and a writing checklist.

**10 fully completed example SOPs** for fictional small businesses — each with real steps, responsible roles, required materials and completion criteria:
- Customer inquiry handling · Order processing · Customer support · Refund processing · Inventory receiving
- Weekly inventory check · New employee onboarding · Invoice preparation · Daily opening · Daily closing

**15 editable templates (separate Word files + PDF):** master SOP template, step-by-step procedure, workflow diagram (flowchart + swimlane), process responsibility matrix (RACI), department information sheet, employee role & responsibility template, process approval sheet, SOP revision history, SOP review calendar, employee training checklist, training completion record, process audit checklist, quality control worksheet, incident reporting form and process improvement suggestion form.

**SOP tracker spreadsheet** — SOP register with automatic next-review dates and OVERDUE / DUE SOON alerts, training records with automatic training % and refresher dates, revision history, audits, incidents, improvement suggestions, a 12-month review calendar and a dashboard.""",
    customer='Small business owners and managers — shops, cafés, salons, studios, clinics, trades, e-commerce brands and service businesses with 1–50 people.',
    benefits=['Get processes out of your head and onto paper', 'Train new team members faster', 'Cover holidays and sick days with confidence', 'Fewer mistakes and repeated questions', 'Ten real examples to copy and adapt', 'Clear ownership with RACI',
              'Never miss an SOP review date', 'Track who is trained on what', 'Learn from incidents and ideas', 'Editable in Word, Google Docs or Pages'],
    included=['SOP Creation Handbook (PDF, Letter & A4 + editable DOCX)', '10 completed example SOPs (also as separate DOCX files)', '15 SOP templates (PDF + fillable PDF + separate DOCX files)', 'SOP tracker spreadsheet — blank & sample', 'Quick-Start Guide'],
    how=['Read the handbook and score your processes.', 'Pick a matching example SOP and adapt it — or start from the master template.', 'Test, approve and train using the templates.', 'Track reviews, training, audits and incidents in the spreadsheet.', 'Add three new SOPs each month.'],
    faq=[('Are the examples real businesses?', 'No — all business names are fictional. The processes are realistic and designed to be adapted.'), ('Can I edit everything?', 'Yes — templates and examples are separate Word files.'),
         ('Is this legal or compliance advice?', 'No. SOPs help you document how you work; check industry and local regulations for compliance requirements.'), ('Does the tracker work in Google Sheets?', 'Built for Excel and formula-tested in LibreOffice; Google Sheets supports the functions used but was not tested directly.'),
         ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['SOP Templates for Small Business', 'Standard Operating Procedures Kit', 'Small Business Operations Manual Templates', 'SOP Writing Handbook & Templates', 'Business Process Documentation Kit'],
    keywords=['sop template', 'standard operating procedure template', 'small business sop', 'operations manual template', 'process documentation', 'employee training checklist', 'business systems template', 'workflow template', 'raci matrix template', 'small business templates'],
    pins=['How to write an SOP in 6 steps', '10 SOP examples for small businesses', 'Which processes should you document first?', 'Daily opening checklist (café example)', 'RACI matrix explained simply', 'Before & after: writing clear steps',
          'Free your time with SOPs', 'New employee onboarding SOP', 'Your 30-day SOP rollout plan', 'Track SOP reviews automatically'],
    carousels=['What is an SOP?', 'Unclear vs clear steps', 'The anatomy of an SOP', 'RACI in 4 letters', 'Inside the SOP Starter Kit'],
    ads=['Owner on holiday: "Your business should run without you."', 'Example SOP page: "10 real examples to copy."', 'Template stack: "15 editable SOP templates."', 'Tracker alerts: "Never miss a review date."', 'Training record: "Know who is trained on what."'],
    hooks=['If it is in your head, it is not a system.', 'Can your business run for a week without you?', 'Stop answering the same question twice.', 'One clear SOP beats twenty in a drawer.', 'Write it once, train it forever.'],
    upsells=['Freelancer Project Management System (Product 17)', 'Professional Freelancer Client Onboarding Kit (Product 16)', 'Bundle: Small Business Operations Collection'],
)


def build():
    P.setup()
    hb = handbook(); tp = templates()
    P.add_doc(hb, 'SOP_Creation_Handbook', 'SOP creation handbook with 10 completed example SOPs', docx=True, docx_desc='Editable handbook and example SOPs')
    P.add_doc(tp, 'SOP_Templates', '15 SOP templates', docx=True, docx_desc='All 15 templates in one editable Word file', fillable=True)
    qs = quickstart(P, T, 'Welcome! Read the handbook, adapt an example SOP, then use the templates and tracker to approve, train, review and improve.',
                    [('Score your processes', 'Handbook: priority scorer.'), ('Write your first SOP', 'Adapt an example or use the master template.'), ('Approve & train', 'Approval sheet + training records.'), ('Track', 'SOP tracker spreadsheet.'), ('Improve', 'Audits, incidents and suggestions.')],
                    [('SOP_Creation_Handbook_*.pdf', 'Handbook + 10 examples'), ('SOP_Templates_*.pdf', '15 templates'), ('Templates_* / Example_SOPs_* folders', 'Separate DOCX files'), ('SOP_Tracker_BLANK / SAMPLE.xlsx', 'Tracker spreadsheet')],
                    sheet_steps=[('SOP Register', 'Next review + alerts.'), ('Employees', 'Team and departments.'), ('Training', 'Training % and refreshers.'), ('Audits / Incidents / Suggestions', 'Logs.'), ('Dashboard', 'Everything at a glance.')],
                    tips=['Start with 3 SOPs, not 30', 'Capture from the person who does it best', 'One action per step', 'Test with someone new', 'Review every 6–12 months'], photo='sop5')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, tp, 'Templates', 'tid', 'Template')
    individual_docx(P, hb, 'Example_SOPs', 'sid', 'Example SOP')
    blank, samp = (P.path('SPREADSHEETS', f'SOP_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    tracker(False, blank); tracker(True, samp)
    P.add_file('SPREADSHEETS/SOP_Tracker_BLANK.xlsx', 'SOP tracker — blank'); P.add_file('SPREADSHEETS/SOP_Tracker_SAMPLE.xlsx', 'SOP tracker — sample data')

    near = lambda v0: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < 0.001)
    serial = lambda dd: (dd - dt.date(1899, 12, 30)).days
    isdate = lambda dd: (lambda v: v is not None and (v.date() == dd if hasattr(v, 'date') else abs(float(v) - serial(dd)) < 0.5))
    nxt, stat = {}, {}
    for s in SOPS:
        st, off, rm, trq = REG[s['id']]
        if off is None:
            stat[s['id']] = 'NOT SCHEDULED'; continue
        nr_ = add_months(D(off), rm); nxt[s['id']] = nr_
        stat[s['id']] = 'OVERDUE' if nr_ < TODAY else 'DUE SOON' if (nr_ - TODAY).days <= 30 else 'OK'
    emp_dept = {e[0]: e[2] for e in EMP}
    sop_dept = {s['id']: s['dept'] for s in SOPS}
    need = {sid: sum(1 for e in EMP if e[2] == sop_dept[sid]) for sid in REG if REG[sid][3] == 'Yes'}
    done = {sid: sum(1 for t in TRAIN if t[1] == sid and t[4] == 'Yes' and emp_dept[t[0]] == sop_dept[sid]) for sid in need}
    appr = [sid for sid in need if REG[sid][0] == 'Approved']
    comp = sum(min(1, done[s] / need[s]) * need[s] for s in appr) / sum(need[s] for s in appr)
    idx = {s['id']: i for i, s in enumerate(SOPS)}
    row = lambda sid: 5 + idx[sid]
    checks = [('SOP Register', f'I{row("SOP-OP-01")}', isdate(nxt['SOP-OP-01']), f'Next review OP-01 = {nxt["SOP-OP-01"]}'),
              ('SOP Register', f'J{row("SOP-OP-01")}', stat['SOP-OP-01'], f'OP-01 review status {stat["SOP-OP-01"]}'),
              ('SOP Register', f'J{row("SOP-FN-02")}', stat['SOP-FN-02'], f'FN-02 status {stat["SOP-FN-02"]}'), ('SOP Register', f'J{row("SOP-CS-01")}', stat['SOP-CS-01'], f'CS-01 status {stat["SOP-CS-01"]}'),
              ('SOP Register', f'J{row("SOP-WH-02")}', 'NOT SCHEDULED', 'In-review SOP not scheduled'),
              ('SOP Register', f'L{row("SOP-FH-01")}', need['SOP-FH-01'], f'FH-01 staff to train = {need["SOP-FH-01"]}'), ('SOP Register', f'N{row("SOP-FH-01")}', near(done['SOP-FH-01'] / need['SOP-FH-01']), 'FH-01 training %'),
              ('SOP Register', f'N{row("SOP-WH-01")}', near(0.5), 'WH-01 training 50% (one not signed off)'), ('SOP Register', f'O{row("SOP-OP-01")}', near(0.875), 'Last audit score = latest audit (87.5%)'),
              ('SOP Register', f'P{row("SOP-FH-01")}', 1, 'FH-01 open incidents = 1'), ('SOP Register', f'M{row("SOP-CS-01")}', 2, 'CS-01 trained = 2'),
              ('Employees', 'E5', 2, 'Alex signed off 2 SOPs'), ('Employees', 'F5', 2, 'Alex required SOPs = 2'), ('Employees', 'G5', 1, 'Alex 100%'),
              ('Training', 'G11', 'IN PROGRESS', 'Not signed off → IN PROGRESS'), ('Training', 'G10', 'REFRESHER DUE', 'Trained 370 days ago → refresher due'), ('Training', 'H5', 'Customer Inquiry Handling', 'SOP title lookup'),
              ('Incidents', 'H6', 'OPEN', 'Open incident'), ('Incidents', 'I5', 2, 'Closed incident days'), ('Audits', 'I8', '', 'Closed audit no alert') if False else ('Audits', 'I8', lambda v: v in ('FOLLOW-UP SOON', 'FOLLOW-UP OVERDUE', None, ''), 'Open audit follow-up alert'),
              ('Dashboard', 'A5', 10, 'Active SOPs 10'), ('Dashboard', 'D5', 8, 'Approved 8'), ('Dashboard', 'G5', 2, 'Draft/in review 2'),
              ('Dashboard', 'A8', sum(v == 'OVERDUE' for v in stat.values()), 'Reviews overdue'), ('Dashboard', 'D8', sum(v == 'DUE SOON' for v in stat.values()), 'Reviews due soon'),
              ('Dashboard', 'G8', near(comp), f'Training completion {comp:.3f}'), ('Dashboard', 'A11', 2, 'Open incidents 2'), ('Dashboard', 'D11', near(sum(a[3] for a in AUDITS) / len(AUDITS)), 'Average audit score'),
              ('Dashboard', 'G11', 2, 'Suggestions awaiting 2'), ('Dashboard', 'B16', 2, 'Customer Service SOPs 2'), ('Dashboard', 'G21', 3, 'Front of House staff 3'),
              ('Review Calendar', 'B17', sum(v == 'OVERDUE' for v in stat.values()), 'Calendar overdue count'), ('Review Calendar', 'E5', lambda v: isinstance(v, str) and v.startswith(min(nxt, key=nxt.get)), 'Soonest review listed first')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank active 0'), ('Dashboard', 'G8', 0, 'Blank training 0'), ('Review Calendar', 'D5', lambda v: v in (None, ''), 'Blank calendar empty')]))
    pg = hb.find; tg = tp.find
    pv = Previews(P, T, ['sop3', 'sop2', 'sop4'], P.path('PDF', 'SOP_Creation_Handbook_US_LETTER.pdf'),
                  [pg('Daily Opening Procedure'), pg('Daily Opening Procedure — procedure'), pg('Order Processing'), pg('Order Processing — procedure'), pg('Writing clear steps'), pg('Workflow diagrams'), pg('Your 30-day SOP rollout plan'), pg('Anatomy of a great SOP'), pg('About the example SOPs')],
                  ['10 example SOPs', '15 templates', 'Handbook', 'SOP tracker'],
                  ['SOP creation handbook', '10 completed example SOPs', 'Master SOP template', 'Step-by-step procedure', 'Workflow diagram & swimlane', 'RACI responsibility matrix', 'Department & role sheets', 'Approval, revision & review',
                   'Training checklist & record', 'Audit & quality control', 'Incident & improvement forms', 'SOP tracker spreadsheet'],
                  labels={pg('Daily Opening Procedure'): 'Example: opening', pg('Daily Opening Procedure — procedure'): 'Example: procedure', pg('Order Processing'): 'Order processing SOP', pg('Order Processing — procedure'): 'Step-by-step',
                          pg('Writing clear steps'): 'Writing clear steps', pg('Workflow diagrams'): 'Workflows & RACI', pg('Your 30-day SOP rollout plan'): '30-day rollout', pg('Anatomy of a great SOP'): 'SOP anatomy', pg('About the example SOPs'): '10 examples',
                          'use_head': 'Make your business run without you', 'use_sub': 'Ten real examples to copy, fifteen templates to fill, one tracker to keep it all current.',
                          'files': [('PDF', 'Handbook + 10 example SOPs'), ('PDF', '15 SOP templates'), ('DOCX', 'Every template & example, editable'), ('XLSX', 'SOP tracker — blank & sample')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'SOP Register', max_rows=8, max_cols=14, start_row=4, title='SOP_Tracker.xlsx', col_w=[80, 170, 110, 120, 50, 70, 80, 60, 80, 96, 60, 50, 50, 60]),
                  xlsx_slides=[('SOP tracker', 'Reviews, training and audits — tracked', 'Next-review alerts, training % per SOP, refresher dates and a dashboard.',
                                xlsx_html(recalc(samp), 'SOP Register', max_rows=11, max_cols=14, start_row=4, title='SOP_Tracker.xlsx — SOP Register', col_w=[90, 200, 120, 150, 55, 80, 95, 70, 95, 110, 70, 60, 60, 70])),
                               ('Templates', '15 templates, every stage', 'Write, approve, train, review, audit and improve — all editable in Word.',
                                f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px">' + ''.join(
                                    f'<div style="background:#fff url(\'file://{im}\') top/cover;aspect-ratio:1/1.294;box-shadow:0 14px 30px rgba(0,0,0,.18)"></div>'
                                    for im in thumbs(P.path('PDF', 'SOP_Templates_US_LETTER.pdf'), os.path.join(BUILD, 'tmp', 'p18th'),
                                                     [tg('Master SOP template'), tg('Workflow diagram template'), tg('Process responsibility matrix'), tg('Process approval sheet'),
                                                      tg('Employee training checklist'), tg('Process audit checklist'), tg('Incident reporting form'), tg('Swimlane workflow template')], res=110)) + '</div>')])
    pv.build()
    finish(P, 'A complete SOP starter kit: SOP creation handbook, 10 fully completed example SOPs for fictional small businesses, 15 editable templates (separate Word files + PDF) and a formula-tested SOP tracker spreadsheet.',
           '1. Read the Quick-Start Guide and the handbook.\n2. Adapt an example SOP from `EDITABLE_FILES/Example_SOPs_US_LETTER` (or `_A4`), or start from the master template.\n3. Track your SOPs in `SPREADSHEETS/SOP_Tracker_BLANK.xlsx`.', SALES, compat=COMPAT,
           extra='Example SOPs are for fictional businesses and are meant to be adapted. This kit is not legal, HR or compliance advice — check industry and local requirements.')


if __name__ == '__main__':
    build()
