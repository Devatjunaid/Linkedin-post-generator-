from products.common import *
from products.p15_data import CH
import datetime as dt

T = Theme(head='Fredoka', body='Nunito Sans', paper='#FFFFFF', ink='#26303A', muted='#6A7480', accent='#2E8B6E', accent2='#F2A541',
          soft='#EAF6F1', line='#D8E7E1', header='left', cb='round', head_weight=600, radius='12px', head_track='-0.01em', body_size='9.5pt')
P = Product(15, '15_SAVINGS_GOAL_SYSTEM', 'The Ultimate Savings Goal System',
            '20 original savings challenges, a goal workbook and a spreadsheet that estimates your completion dates.', T, '$10', 'Personal Finance')

FMT_COL = {'Fixed weekly': '#2E8B6E', 'Variable': '#7A5BC7', 'Round-up': '#2F7DB8', 'No-spend': '#D9534F', 'Small daily': '#E8913A', 'Milestone': '#3A9AA0', 'Custom': '#8C6D3F'}
NOTE = 'Totals are what the challenge adds up to if completed. Choose amounts that fit your budget — you can scale any challenge up or down.'


def cells_html(cells, cols, color):
    rows = -(-len(cells) // cols)
    out = ''.join(f'<div class="cc" style="--c:{color}"><div class="cc-l">{esc(a)}</div><div class="cc-v">{esc(b)}</div></div>' for a, b in cells)
    return f'<div class="cgrid" style="grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr)">{out}</div>'


def stairs_html(steps, color):
    n = len(steps)
    out = ''.join(f'<div class="stp" style="--c:{color};grid-column:{i + 1};grid-row:{n - i}/{n + 1}"><div class="stp-a">{esc(s)}</div><div class="stp-n">Step {i + 1}</div><div class="stp-r" data-field="text"></div></div>' for i, s in enumerate(steps))
    return f'<div class="stairs" style="grid-template-columns:repeat({n},1fr);grid-template-rows:repeat({n},1fr)">{out}</div>'


def completion(c, n):
    col = FMT_COL[c['fmt']]
    return f'''<div class="cp" style="--c:{col}"><div class="cp-in">
<div class="cp-badge"><div class="cp-num">{n:02d}</div><div class="cp-bl">challenge</div></div>
<div class="cp-k">Challenge complete</div><div class="cp-t">{esc(c['name'])}</div>
<div class="cp-grid"><div><div class="cp-line" data-field="text"></div><div class="cp-cap">Started</div></div><div><div class="cp-line" data-field="text"></div><div class="cp-cap">Finished</div></div>
<div><div class="cp-line" data-field="text"></div><div class="cp-cap">Total saved</div></div><div><div class="cp-line" data-field="text"></div><div class="cp-cap">Saved for</div></div></div>
<div class="cp-box"><div class="cp-bt">What I learned</div><div class="cp-l"></div><div class="cp-l"></div><div class="cp-l"></div></div>
<div class="cp-box"><div class="cp-bt">How I will celebrate (free or low-cost)</div><div class="cp-l"></div><div class="cp-l"></div></div>
<div class="cp-sig"><div class="cp-line" data-field="text"></div><div class="cp-cap">Signed</div></div>
</div></div>'''


def card(c):
    ch = c['c']
    col = FMT_COL[ch['fmt']]
    rules = ''.join(f'<li>{esc(r)}</li>' for r in ch['rules'])
    ms = ''.join(f'<div class="cd-m"><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a, b in ch['milestones'])
    return f'''<div class="cd" style="--c:{col}"><div class="cd-h"><div class="cd-n">{c['n']:02d}</div><div><div class="cd-f">{esc(ch['fmt'])}</div><div class="cd-t">{esc(ch['name'])}</div></div></div>
<div class="cd-o">{esc(ch['objective'])}</div><div class="cd-chips"><span>⏱ {esc(ch['duration'])}</span><span>Total: {esc(ch['total'])}</span></div>
<div class="cd-s">Rules</div><ol class="cd-r">{rules}</ol><div class="cd-s">Milestones</div><div class="cd-ms">{ms}</div><div class="cd-notes"><div class="cd-s">My notes</div><div class="cd-nl"></div><div class="cd-nl"></div><div class="cd-nl"></div></div><div class="cd-tip">{esc(ch['tip'])}</div>
<div class="cd-foot"><span>Started ______</span><span>Finished ______</span><span>Saved ______</span></div></div>'''


def thermo_big():
    marks = ''.join(f'<div class="tb-m"><span>{p}%</span><div class="tb-line" data-field="text"></div></div>' for p in range(100, -1, -10))
    return f'<div class="tb"><div class="tb-tube"><div class="tb-glass"></div><div class="tb-bulb"></div></div><div class="tb-marks">{marks}</div></div>'


def envelope(label):
    return f'''<div class="env"><div class="env-flap"></div><div class="env-body"><div class="env-lab">{esc(label) if label else '<span class="env-blank" data-field="text"></span>'}</div>
<div class="env-rows">{''.join('<div class="env-r"><span></span><span></span><span></span></div>' for _ in range(7))}</div><div class="env-head"><span>Date</span><span>Amount</span><span>Total</span></div></div>
<div class="env-note">Cut on the outer line · fold the flap · tape the sides</div></div>'''


def milestone_cards():
    items = ['First deposit made!', 'One week strong', '10% of my goal', '25% of my goal', 'Halfway there!', '75% of my goal', 'One month of saving', 'Goal reached!']
    return '<div class="mcg">' + ''.join(f'<div class="mc"><div class="mc-star">★</div><div class="mc-t">{esc(t)}</div><div class="mc-l" data-field="text"></div><div class="mc-c">Date &amp; amount</div></div>' for t in items) + '</div>'


CSS = '''.chip-row{display:flex;gap:8px}.fchip{font-size:8pt;font-weight:800;color:#fff;background:var(--c);border-radius:20px;padding:4px 12px;letter-spacing:.05em}.fchip.ghost{background:var(--soft);color:var(--accent)}
.rules{margin:0;padding-left:1.2em;line-height:1.5}.rules li{margin-bottom:4px}
.raw:has(.cgrid),.raw:has(.stairs),.raw:has(.tb),.raw:has(.mcg){display:flex;flex-direction:column;min-height:0}
.cgrid{flex:1;display:grid;gap:5px;min-height:0}.cc{border:1.5px solid color-mix(in srgb,var(--c) 45%,white);border-radius:9px;padding:3px 6px;display:flex;flex-direction:column;justify-content:space-between;background:color-mix(in srgb,var(--c) 4%,white)}
.cc-l{font-size:7pt;font-weight:800;color:var(--c)}.cc-v{font-size:7.5pt;text-align:right;color:var(--muted)}
.stairs{flex:1;display:grid;gap:4px;min-height:0}.stp{background:color-mix(in srgb,var(--c) 10%,white);border:1.5px solid var(--c);border-radius:8px 8px 0 0;display:flex;flex-direction:column;align-items:center;padding:6px 3px;gap:3px}
.stp-a{font-family:var(--head);font-size:12pt;color:var(--c);font-weight:600}.stp-n{font-size:6.5pt;text-transform:uppercase;letter-spacing:.1em;color:var(--muted)}.stp-r{width:90%;border-bottom:1px solid #C9D9D3;height:14px}
.cp{position:absolute;inset:0.5in;border:3px solid var(--c);border-radius:22px;padding:10px}.cp-in{height:100%;border:1.5px dashed color-mix(in srgb,var(--c) 50%,white);border-radius:16px;display:flex;flex-direction:column;align-items:center;padding:0.45in 0.6in;gap:14px;text-align:center}
.cp-badge{width:1.3in;height:1.3in;border-radius:50%;background:var(--c);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 0 8px color-mix(in srgb,var(--c) 18%,white)}
.cp-num{font-family:var(--head);font-size:34pt;line-height:1}.cp-bl{font-size:7pt;letter-spacing:.2em;text-transform:uppercase}.cp-k{font-size:10pt;letter-spacing:.3em;text-transform:uppercase;color:var(--c);font-weight:800;margin-top:8px}
.cp-t{font-family:var(--head);font-size:30pt;line-height:1.05;color:var(--ink)}.cp-grid{width:100%;display:grid;grid-template-columns:1fr 1fr;gap:16px 0.5in;margin-top:10px}
.cp-line{border-bottom:1.5px solid var(--ink);height:28px}.cp-cap{font-size:7.5pt;letter-spacing:.15em;text-transform:uppercase;color:var(--muted);margin-top:4px}
.cp-box{width:100%;text-align:left;border:1px solid var(--line);border-radius:12px;padding:10px 14px}.cp-bt{font-weight:800;color:var(--c);font-size:9pt}.cp-l{border-bottom:1px solid var(--line);height:24px}.cp-sig{width:55%;margin-top:auto}
.cd{height:100%;border:2px solid var(--c);border-radius:16px;padding:0.2in 0.25in;display:flex;flex-direction:column;gap:7px;background:linear-gradient(180deg,color-mix(in srgb,var(--c) 7%,white),#fff 35%)}
.cd-h{display:flex;gap:12px;align-items:center}.cd-n{width:0.62in;height:0.62in;border-radius:50%;background:var(--c);color:#fff;font-family:var(--head);font-size:19pt;display:flex;align-items:center;justify-content:center;flex:none}
.cd-f{font-size:7.5pt;letter-spacing:.18em;text-transform:uppercase;font-weight:800;color:var(--c)}.cd-t{font-family:var(--head);font-size:22pt;line-height:1.05}.cd-o{font-size:12pt;line-height:1.35}
.cd-chips{display:flex;gap:8px}.cd-chips span{font-size:9.5pt;font-weight:700;background:color-mix(in srgb,var(--c) 12%,white);color:var(--c);border-radius:20px;padding:3px 10px}
.cd-s{font-size:7.5pt;letter-spacing:.15em;text-transform:uppercase;font-weight:800;color:var(--muted);margin-top:2px}.cd-r{margin:0;padding-left:1.2em;font-size:11pt;line-height:1.45}.cd-ms{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.cd-m{border:1px solid var(--line);border-radius:8px;padding:6px 8px;font-size:9pt;display:flex;flex-direction:column}.cd-m b{color:var(--c)}.cd-tip{font-size:10pt;font-style:italic;color:var(--muted)}.cd-notes{flex:1;display:flex;flex-direction:column;justify-content:space-around}.cd-nl{border-bottom:1px solid var(--line);flex:1;max-height:26px}
.cd-foot{display:flex;justify-content:space-between;font-size:8pt;color:var(--muted);border-top:1px dashed var(--line);padding-top:6px}
.tb{flex:1;display:flex;gap:0.3in;justify-content:center;min-height:0;padding:6px 0}.tb-tube{position:relative;width:1.1in;display:flex;flex-direction:column;align-items:center}
.tb-glass{flex:1;width:0.55in;border:3px solid var(--accent);border-bottom:none;border-radius:0.3in 0.3in 0 0;background:repeating-linear-gradient(180deg,transparent 0 calc(10% - 1px),#C9DED6 calc(10% - 1px) 10%)}
.tb-bulb{width:1.05in;height:1.05in;border-radius:50%;border:3px solid var(--accent);margin-top:-6px;background:color-mix(in srgb,var(--accent) 12%,white)}
.tb-marks{display:flex;flex-direction:column;justify-content:space-between;padding-bottom:1.05in;width:3in}.tb-m{display:flex;gap:10px;align-items:flex-end}.tb-m span{width:0.45in;font-weight:800;color:var(--accent);font-size:9pt}.tb-line{flex:1;border-bottom:1px solid var(--line);height:16px}
.mcg{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:0.18in}.mc{border:1.5px dashed #BFD3CB;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:10px;
background:radial-gradient(circle at 50% 0%,#FFF6E6,#fff 70%)}.mc-star{font-size:26pt;color:var(--accent2);line-height:1}.mc-t{font-family:var(--head);font-size:17pt;color:var(--accent);text-align:center}.mc-l{width:70%;border-bottom:1px solid #C9D9D3;height:20px}.mc-c{font-size:7pt;letter-spacing:.15em;text-transform:uppercase;color:var(--muted)}
.envs{position:absolute;inset:0.4in;display:grid;grid-template-rows:1fr 1fr;gap:0.3in}.env{border:1.5px dashed #9FB7AE;border-radius:6px;display:flex;flex-direction:column;position:relative}
.env-flap{height:28%;background:linear-gradient(180deg,#F4FAF7,#E3F1EB);clip-path:polygon(0 100%,8% 0,92% 0,100% 100%);border-bottom:1.5px dashed #9FB7AE}
.env-body{flex:1;padding:10px 18px;display:flex;flex-direction:column;gap:6px}.env-lab{font-family:var(--head);font-size:22pt;color:var(--accent);text-align:center}.env-blank{display:inline-block;width:60%;border-bottom:1.5px solid var(--ink);height:30px}
.env-head{order:-1;display:none}.env-rows{flex:1;display:flex;flex-direction:column;justify-content:space-around}.env-r{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}.env-r span{border-bottom:1px solid var(--line);height:14px}
.env-note{position:absolute;bottom:-0.22in;left:0;font-size:7pt;color:var(--muted)}'''


def challenge_book():
    d = Doc(P.info, '20 Savings Challenges Workbook', Theme(**{**T.__dict__, 'extra_css': CSS}), short='Ultimate Savings Goal System')
    d.cover('20 *Savings* Challenges', 'Twenty original challenges — fixed weekly, variable, round-up, no-spend, small daily, milestone and custom — each with rules, milestones, a progress chart and a completion page.',
            photo='save1', style='split', kicker='The Ultimate Savings Goal System', badge='20 challenges', note='Choose · Save · Colour in · Celebrate')
    d.page('How the challenges work', [
        Lead('Pick a challenge that fits your budget and personality. Each one has three pages: the brief (rules and milestones), a progress chart to colour in, and a completion page.'),
        Table([('#', 0.3), ('Challenge', 1.7), ('Format', 1.0), ('Duration', 1.6), ('Total', 0.9)], rows=0, rowh='0.25in', data=[[f'{i + 1:02d}', c['name'], c['fmt'], c['duration'], c['total']] for i, c in enumerate(CH)]),
        Callout(NOTE + ' Keep challenge savings somewhere separate so they are not spent by accident.', 'Good to know'),
    ], kicker='Start here')
    d.page('Choosing your challenge', [
        Cols([Box('If you want…', [Table([('You want…', 1.6), ('Try', 1.6)], rows=0, rowh='0.3in', data=[['A steady habit', 'Ten-a-Week Year, Steady Fifty'], ['Something fun', 'Dice Month, Hundred Square'],
                                                                                                    ['To barely notice it', 'Round-Up Jar, Daily Two'], ['To change habits', '30-Day Reset, Category Pause'],
                                                                                                    ['A specific goal', 'Custom Goal Map, Quarter Quest'], ['A safety net', 'Starter Buffer Sprint'], ['To match your income', 'Payday Percent']])])]),
        Steps([('Start small', 'Choose a challenge you are confident you can finish. Success builds momentum.'), ('Pick a home for the money', 'A separate savings account, pot or jar — and label it.'),
               ('Set a reminder', 'Same day, same time each week or day.'), ('Colour in progress', 'The chart is the fun part. Put it somewhere you will see it.'), ('Finish with a celebration', 'Complete the completion page and choose a low-cost reward.')]),
        Box('My challenge plan', [Table([('Challenge', 2.0), ('Start', 0.8), ('End', 0.8), ('Amount', 0.8), ('Done', 0.5)], rows=6, check_cols={4})], tone='soft'),
    ], kicker='Start here')
    d.toc()
    for i, c in enumerate(CH):
        n = i + 1
        col = FMT_COL[c['fmt']]
        d.page(f'{n:02d} · {c["name"]}', [
            Raw(f'<div class="chip-row"><span class="fchip" style="--c:{col}">{esc(c["fmt"])}</span><span class="fchip ghost">⏱ {esc(c["duration"])}</span><span class="fchip ghost">Total: {esc(c["total"])}</span></div>'),
            Lead(c['objective']),
            Cols([Box('Rules', [Raw('<ol class="rules">' + ''.join(f'<li>{esc(r)}</li>' for r in c['rules']) + '</ol>')], tone='soft')],
                 [Box('Milestones', [Table([('Milestone', 1.2), ('Target', 1.2), ('✓', 0.4)], rows=0, rowh='0.3in', data=[[a.split(' — ')[0], ' · '.join(x for x in [b] + a.split(' — ')[1:] if x), ''] for a, b in c['milestones']], check_cols={2})])]),
            Callout(c['tip'], 'Make it yours'),
            Fields(['My start date', 'My target end date', 'Where the money goes', 'My amount (if different)'], cols=2),
            Lines(4, 'Why I am doing this challenge', fill=True),
        ], kicker=f'Challenge {n:02d}')
        kind, data, cols = c['chart']
        if kind == 'cells':
            body = [Raw(cells_html(data, cols, col), fill=True, docx_text=lambda w, data=data, cols=cols: w.table([''] * cols, [[f'{a} {b} ☐'.strip() for a, b in data[k:k + cols]] + [''] * (cols - len(data[k:k + cols])) for k in range(0, len(data), cols)], head=False))]
        elif kind == 'stairs':
            body = [Raw(stairs_html(data, col), fill=True, docx_text=lambda w, data=data: w.table(['Step', 'Total reached', 'Reward'], [[str(k + 1), s, ''] for k, s in enumerate(data)])),
                    Prose('Write your reward under each step. Colour the step when your total savings reach it.')]
        else:
            body = [Table([(h, 1.0) for h in data], rows=cols, fill=True)]
        d.page(f'{n:02d} · {c["name"]} — progress chart', [Fields(['Started', 'Running total'], cols=2), *body,
                                                             Prose('Colour in or tick each box as you save it.') if kind == 'cells' else Raw('')], kicker=f'Challenge {n:02d}')
        d.custom(completion(c, n), cls='nofoot', docx_text=lambda w, c=c: (w.heading(f'Challenge complete — {c["name"]}', 2), w.para('Started: ______  Finished: ______  Total saved: ______  Saved for: ______'), w.para('What I learned:'), w.lines(3), w.para('How I will celebrate:'), w.lines(2)))
    return d


def cards_doc():
    d = Doc(P.info, '20 Savings Challenge Cards', Theme(**{**T.__dict__, 'extra_css': CSS}), short='Savings Challenge Cards')
    d.cover('Savings *Challenge* Cards', 'Twenty printable challenge cards — two per page. Cut them out, shuffle, and pick your next challenge.', photo='save2', style='split', kicker='The Ultimate Savings Goal System', badge='20 cards')
    d.page('How to use the cards', [
        Steps([('Print', 'Print on card stock at 100% scale. Two cards per page — cut along the dashed line.'), ('Choose or shuffle', 'Pick the challenge that suits this month — or shuffle and draw one.'),
               ('Pin it up', 'Keep the card on the fridge or in your wallet as a reminder.'), ('Track it', 'Use the matching progress chart and completion page in the challenges workbook.')]),
        Table([('Format', 1.4), ('Cards', 3.0)], rows=0, rowh='0.3in', data=[[f, ', '.join(f'{i + 1:02d}' for i, c in enumerate(CH) if c['fmt'] == f)] for f in FMT_COL]),
        Callout(NOTE, 'Good to know'),
    ], kicker='Cards')
    items = []
    for i, c in enumerate(CH):
        items.append(dict(n=i + 1, c=c, docx=lambda w, c=c, i=i: (w.heading(f'{i + 1:02d} · {c["name"]} ({c["fmt"]})', 2), w.para(c['objective']), w.para(f'Duration: {c["duration"]}   Total: {c["total"]}', bold=True),
                                                                   [w.para(f'{k + 1}. {r}') for k, r in enumerate(c['rules'])], w.para('Milestones: ' + ' · '.join(f'{a} {b}'.strip() for a, b in c['milestones'])), w.para(c['tip'], italic=True))))
    d.cards(items, card, per=2)
    return d


def workbook():
    d = Doc(P.info, 'Savings Goal Workbook', Theme(**{**T.__dict__, 'extra_css': CSS}), short='Savings Goal Workbook')
    d.cover('Savings *Goal* Workbook', 'Goal planner, multiple goal tracker, thermometer, deposit log, milestone cards, motivation worksheet, monthly and annual reviews, emergency fund sheet and printable savings envelopes.',
            photo='save6', style='split', kicker='The Ultimate Savings Goal System', badge='Goal workbook')
    d.toc()
    d.divider('Plan', 'Goals, motivation and your emergency fund.', photo='save5')
    for i in range(2):
        d.page(f'Savings goal planner ({i + 1}/2)', [
            *[Box(f'Goal {i * 2 + k}', [Fields(['Goal', 'Target amount', 'Saved already', 'Still needed', 'Target date', 'Months until then', 'Monthly amount needed', 'Weekly amount needed'], cols=4),
                                        Lines(2, 'Why this goal matters / first step')]) for k in (1, 2)],
            Callout('Monthly amount needed = still needed ÷ months until target date. Weekly ≈ monthly × 12 ÷ 52.', 'Simple maths') if i == 0 else Lines(3, 'Notes', fill=True),
        ])
    d.page('Goal motivation worksheet', [
        Cols([Box('What I am saving for', [Lines(4)])], [Box('How I will feel when I get there', [Lines(4)])]),
        Cols([Box('What usually gets in the way', [Lines(4)])], [Box('My plan for those moments', [Lines(4)])]),
        Box('My savings promise', [Lines(3)], tone='soft'),
        Fields(['Signed', 'Date'], cols=2),
    ])
    d.page('Emergency fund progress sheet', [
        Fields(['Monthly essential costs', 'Starter target', 'Full target (months of essentials × costs)', 'Account it is kept in'], cols=2),
        Table([('Level', 1.8), ('Amount', 1.0), ('Reached on', 1.0), ('✓', 0.4)], rows=0, rowh='0.36in', first_col_bold=True, check_cols={3},
              data=[[x, '', '', ''] for x in ['Starter buffer', '1 month of essentials', '2 months', '3 months', '4 months', '5 months', '6 months', 'My full target']]),
        Table([('Date', 0.8), ('Used for', 2.2), ('Amount used', 0.9), ('Rebuilt by', 0.9)], rows=6, title='When the fund is used (and rebuilt)'),
        Callout('How much to keep is a personal decision. Many people start with a small starter buffer and build from there.', 'Note'),
    ])
    d.divider('Track', 'Thermometer, multiple goals, deposits and milestones.', photo='save4')
    d.page('Multiple goal tracker', [
        Table([('Goal', 1.5), ('Target', 0.7), ('Start', 0.6), ('M1', 0.45), ('M2', 0.45), ('M3', 0.45), ('M4', 0.45), ('M5', 0.45), ('M6', 0.45), ('Saved', 0.6), ('%', 0.4)], rows=10, rowh='0.36in'),
        Table([('Goal', 1.5), ('Target', 0.7), ('M7', 0.45), ('M8', 0.45), ('M9', 0.45), ('M10', 0.45), ('M11', 0.45), ('M12', 0.45), ('Saved', 0.6), ('%', 0.4), ('Done', 0.4)], rows=10, rowh='0.36in', check_cols={10}),
    ])
    for i in range(2):
        d.page(f'Savings progress thermometer ({i + 1}/2)', [
            Fields(['Goal', 'Target amount', 'Start date'], cols=3),
            Raw(thermo_big(), fill=True, docx_text=lambda w: w.table(['%', 'Amount'], [[f'{p}%', ''] for p in range(100, -1, -10)])),
            Prose('Write the amount for each 10% next to the scale, then colour the thermometer up as you save.'),
        ])
    for i in range(2):
        d.page(f'Monthly deposit log ({i + 1}/2)', [
            Fields(['Month', 'Goal(s)'], cols=2),
            Table([('Date', 0.7), ('Goal / pot', 1.4), ('Deposit', 0.7), ('Withdrawal', 0.7), ('Balance', 0.8), ('Notes', 1.6)], rows=24, fill=True),
        ])
    d.page('Savings milestone cards', [
        Prose('Cut out and fill in a card each time you hit a milestone. Stick them on the fridge or keep them with your planner.'),
        Raw(milestone_cards(), fill=True, docx_text=lambda w: [w.para(t + ' — date & amount: ______') for t in ['First deposit made!', 'One week strong', '10% of my goal', '25% of my goal', 'Halfway there!', '75% of my goal', 'One month of saving', 'Goal reached!']]),
    ])
    d.divider('Review', 'Monthly and annual reviews.', photo='save3')
    d.page('Monthly savings review', [
        Fields(['Month', 'Total saved this month', 'Total saved so far', 'Challenge(s) in progress'], cols=2),
        Table([('Question', 3.0), ('Notes', 3.0)], rows=0, rowh='0.48in', first_col_bold=True,
              data=[[q, ''] for q in ['What helped me save this month?', 'What made saving harder?', 'Did I use any savings? Why?', 'Which goal is closest to complete?', 'What will I change next month?', 'My savings win this month']]),
        Lines(4, 'Notes', fill=True),
    ])
    d.page('Annual savings overview', [
        Fields(['Year', 'Total saved this year'], cols=2),
        Table([('Month', 0.9), ('Deposits', 0.8), ('Withdrawals', 0.8), ('Net saved', 0.8), ('Running total', 0.9), ('Challenge / note', 1.8)], rows=0, rowh='0.38in', first_col_bold=True,
              data=[[m, '', '', '', '', ''] for m in ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']] + [['Total', '', '', '', '', '']]),
        Lines(3, 'Biggest savings win of the year', fill=True),
    ])
    d.divider('Savings Envelopes', 'Print, cut, fold — one envelope per goal.', photo='save7')
    labels = ['Emergency', 'Holiday', 'Gifts', 'Car', 'Home', '']
    for k in range(0, 6, 2):
        d.custom(f'<div class="envs">{envelope(labels[k])}{envelope(labels[k + 1])}</div>', cls='nofoot',
                 docx_text=lambda w, a=labels[k], b=labels[k + 1]: (w.heading(f'Savings envelopes: {a or "Blank"} / {b or "Blank"}', 2), w.para('Print the PDF version to cut and fold envelopes. Each envelope has a date / amount / total log.')))
    return d


# ---------------- spreadsheet ----------------
GOALS = [('Emergency fund', 'Safety', 3000, 400, 150, 9, None, 250), ('Summer holiday', 'Travel', 1800, 0, 100, 5, 8, 200), ('New laptop', 'Purchase', 1200, 150, 50, 4, 6, None), ('Car repairs', 'Car', 800, 800, 0, 12, None, 50),
         ('Christmas gifts', 'Gifts', 600, 0, 60, 3, 11, 100)]


def deposits(today):
    out = []
    for g, cat, tgt, start, monthly, months_ago, due_m, plan in GOALS:
        if monthly == 0:
            continue
        for k in range(months_ago):
            mo = today.month - months_ago + k + 1
            y = today.year
            while mo <= 0:
                mo += 12; y -= 1
            d_ = dt.date(y, mo, 3)
            if d_ <= today:
                out.append((d_, g, monthly + (10 if k % 2 else 0), ''))
    out.append((today - dt.timedelta(days=20), 'Emergency fund', -120, 'Boiler call-out'))
    return sorted(out)


def spreadsheet(sample, path):
    today = dt.date.today()
    x = XL(accent='#2E8B6E', soft='#EAF6F1', ink='#26303A', accent2='#F2A541')
    x.instructions('Savings Goal Tracker', 'Track multiple goals: target, current amount, remaining, automatic progress and an estimated completion date based on your monthly amount.', [
        ('Start here', ['1. Goals: add each goal — target amount, starting amount, start date, an optional target date, and the amount you plan to save each month.',
                        '2. Deposits: record every deposit (and any withdrawal as a negative number) against a goal.',
                        '3. Current amount, remaining, progress % and estimated completion date update automatically.', '   Estimated completion uses your planned monthly amount; if that is blank, it uses your average monthly deposits so far.',
                        '4. Challenges: log savings for any of the 20 challenges and see your total against each challenge.', '5. Dashboard: overall progress, goals complete, monthly deposits chart.']),
        ('Notes', ['Estimated dates are estimates based on your inputs, not promises. Amounts are plain numbers in any currency.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365, tested in LibreOffice Calc. Functions: SUMIFS, COUNTIFS, IF, IFERROR, EDATE, DATEDIF, ROUNDUP, MAX, MIN, TODAY. Google Sheets supports these; check charts after import.'])])
    N = 600
    G = x.sheet('Goals', 'Savings Goals', 'Yellow cells are yours.', widths=[24, 14, 12, 12, 13, 13, 13, 12, 12, 12, 10, 13, 16, 14, 16])
    hdr = ['Goal', 'Category', 'Target', 'Starting amount', 'Start date', 'Target date (optional)', 'Planned per month', 'Deposits', 'Current', 'Remaining', 'Progress', 'Monthly rate used', 'Est. completion', 'Needed per month for target date', 'Status']
    x.headers(G, 4, hdr)
    if sample:
        for i, (g, cat, tgt, st, monthly, ago, due_m, plan) in enumerate(GOALS):
            sd = dt.date(today.year, today.month, 1)
            mo = today.month - ago
            y = today.year
            while mo <= 0:
                mo += 12; y -= 1
            sd = dt.date(y, mo, 1)
            td = None
            if due_m:
                mo2 = today.month + due_m; y2 = today.year
                while mo2 > 12:
                    mo2 -= 12; y2 += 1
                td = dt.date(y2, mo2, 1)
            x.put(G, 5 + i, 1, [[g, cat, tgt, st, sd, td, plan]])
    for r in range(5, 35):
        G[f'H{r}'] = f'=IF(A{r}="","",SUMIFS(Deposits!$C$5:$C${4+N},Deposits!$B$5:$B${4+N},A{r}))'
        G[f'I{r}'] = f'=IF(A{r}="","",N(D{r})+H{r})'
        G[f'J{r}'] = f'=IF(A{r}="","",MAX(0,N(C{r})-I{r}))'
        G[f'K{r}'] = f'=IF(OR(A{r}="",N(C{r})=0),"",MIN(1,I{r}/C{r}))'
        G[f'L{r}'] = f'=IF(A{r}="","",IF(N(G{r})>0,G{r},IF(OR(E{r}="",H{r}<=0),"",H{r}/MAX(1,DATEDIF(E{r},TODAY(),"m")+1))))'
        G[f'M{r}'] = f'=IF(A{r}="","",IF(J{r}=0,"Complete",IF(OR(L{r}="",N(L{r})<=0),"Add a monthly amount",EDATE(DATE(YEAR(TODAY()),MONTH(TODAY()),1),ROUNDUP(J{r}/L{r},0)))))'
        G[f'N{r}'] = f'=IF(OR(A{r}="",F{r}=""),"",IF(J{r}=0,0,IF(F{r}<=TODAY(),"Target date passed",J{r}/MAX(1,DATEDIF(TODAY(),F{r},"m")))))'
        G[f'O{r}'] = f'=IF(A{r}="","",IF(J{r}=0,"COMPLETE",IF(F{r}="","In progress",IF(ISNUMBER(M{r}),IF(M{r}<=F{r},"ON TRACK","BEHIND"),"BEHIND"))))'
    x.grid(G, 5, 34, 1, 15, inputs={1, 2, 3, 4, 5, 6, 7}, fmt={3: '#,##0.00', 4: '#,##0.00', 5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 7: '#,##0.00', 8: '#,##0.00', 9: '#,##0.00', 10: '#,##0.00', 11: '0%', 12: '#,##0.00', 13: 'mmm yyyy', 14: '#,##0.00'})
    x.bar(G, 'K5:K34', '2E8B6E')
    for v, f, fo in [('COMPLETE', 'E5F2E8', '2E8B6E'), ('ON TRACK', 'E5F2E8', '2E8B6E'), ('BEHIND', 'FFF1D6', '9A6A10')]:
        x.cf(G, 'O5:O34', f'O5="{v}"', f, fo, bold=True)
    x.dv_date(G, 'E5:F34'); x.dv_num(G, 'C5:D34', 0); x.dv_num(G, 'G5:G34', 0)
    x.dv_list(G, 'B5:B34', ['Safety', 'Travel', 'Purchase', 'Car', 'Home', 'Gifts', 'Education', 'Family', 'Health', 'Other'])
    G.freeze_panes = 'B5'
    Dp = x.sheet('Deposits', 'Deposit Log', 'Withdrawals: enter a negative amount.', widths=[13, 24, 12, 30, 12])
    x.headers(Dp, 4, ['Date', 'Goal', 'Amount', 'Notes', 'Month'])
    deps = deposits(today) if sample else []
    for i, row in enumerate(deps):
        x.put(Dp, 5 + i, 1, [list(row)])
    for r in range(5, 5 + N):
        Dp[f'E{r}'] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
    x.grid(Dp, 5, 4 + N, 1, 5, inputs={1, 2, 3, 4}, fmt={1: 'dd mmm yyyy', 3: '#,##0.00', 5: 'mmm yyyy'})
    x.dv_date(Dp, f'A5:A{4+N}'); x.dv_list(Dp, f'B5:B{4+N}', formula='Goals!$A$5:$A$34')
    x.cf(Dp, f'C5:C{4+N}', 'AND(ISNUMBER(C5),C5<0)', 'FDE2DC', 'B5422B')
    Dp.freeze_panes = 'A5'
    C = x.sheet('Challenges', 'Challenge Tracker', 'Log savings for any of the 20 challenges.', widths=[13, 28, 12, 4, 6, 28, 16, 14, 12, 12])
    x.headers(C, 4, ['Date', 'Challenge', 'Amount'])
    x.headers(C, 4, ['#', 'Challenge', 'Format', 'Total if completed', 'Saved so far', 'Entries'], col=5)
    for i, c in enumerate(CH):
        r = 5 + i
        C.cell(row=r, column=5, value=i + 1); C.cell(row=r, column=6, value=c['name']); C.cell(row=r, column=7, value=c['fmt']); C.cell(row=r, column=8, value=c['total'])
        C.cell(row=r, column=9, value=f'=SUMIFS($C$5:$C$404,$B$5:$B$404,F{r})'); C.cell(row=r, column=10, value=f'=COUNTIFS($B$5:$B$404,F{r})')
    if sample:
        for i, (dd, ch, a) in enumerate([(today - dt.timedelta(days=21), 'Ten-a-Week Year', 10), (today - dt.timedelta(days=14), 'Ten-a-Week Year', 10), (today - dt.timedelta(days=7), 'Ten-a-Week Year', 10), (today - dt.timedelta(days=10), 'The Hundred Square', 37), (today - dt.timedelta(days=3), 'The Hundred Square', 64)]):
            x.put(C, 5 + i, 1, [[dd, ch, a]])
    x.grid(C, 5, 404, 1, 3, inputs={1, 2, 3}, fmt={1: 'dd mmm yyyy', 3: '#,##0.00'})
    x.grid(C, 5, 24, 5, 10, fmt={9: '#,##0.00'})
    x.dv_list(C, 'B5:B404', formula='$F$5:$F$24'); x.dv_date(C, 'A5:A404')
    M = x.sheet('Monthly', 'Monthly Savings Summary', 'Last 12 months of deposits.', widths=[14, 14, 14, 14, 14])
    x.headers(M, 4, ['Month', 'Deposits', 'Withdrawals', 'Net saved', 'Running total'])
    for i in range(12):
        r = 5 + i
        M[f'A{r}'] = f'=EDATE(DATE(YEAR(TODAY()),MONTH(TODAY()),1),{i - 11})'
        M[f'B{r}'] = f'=SUMIFS(Deposits!$C$5:$C${4+N},Deposits!$E$5:$E${4+N},A{r},Deposits!$C$5:$C${4+N},">0")'
        M[f'C{r}'] = f'=-SUMIFS(Deposits!$C$5:$C${4+N},Deposits!$E$5:$E${4+N},A{r},Deposits!$C$5:$C${4+N},"<0")'
        M[f'D{r}'] = f'=B{r}-C{r}'
        M[f'E{r}'] = f'=SUM($D$5:D{r})'
    x.grid(M, 5, 16, 1, 5, fmt={1: 'mmm yyyy', 2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00'})
    x.chart(M, 'col', 'G4', Reference(M, min_col=4, min_row=4, max_row=16), Reference(M, min_col=1, min_row=5, max_row=16), 'Net saved by month', w=16, hgt=8)
    D = x.sheet('Dashboard', 'Savings Dashboard', widths=[28, 14, 4, 28, 14, 4, 28, 14])
    x.kpi(D, 4, 1, 'TOTAL TARGET (ALL GOALS)', '=SUM(Goals!C5:C34)', '#,##0.00')
    x.kpi(D, 4, 4, 'TOTAL SAVED', '=SUM(Goals!I5:I34)', '#,##0.00')
    x.kpi(D, 4, 7, 'STILL TO SAVE', '=SUM(Goals!J5:J34)', '#,##0.00')
    x.kpi(D, 7, 1, 'OVERALL PROGRESS', '=IF(A5=0,0,MIN(1,D5/A5))', '0%')
    x.kpi(D, 7, 4, 'GOALS COMPLETE', '=COUNTIF(Goals!O5:O34,"COMPLETE")', '0')
    x.kpi(D, 7, 7, 'GOALS BEHIND TARGET DATE', '=COUNTIF(Goals!O5:O34,"BEHIND")', '0')
    x.kpi(D, 10, 1, 'SAVED THIS MONTH (NET)', '=Monthly!D16', '#,##0.00')
    x.kpi(D, 10, 4, 'AVERAGE NET PER MONTH (12 MO)', '=AVERAGE(Monthly!D5:D16)', '#,##0.00')
    x.kpi(D, 10, 7, 'CHALLENGE SAVINGS LOGGED', '=SUM(Challenges!C5:C404)', '#,##0.00')
    x.section(D, 'A14', 'Goal progress')
    x.headers(D, 15, ['Goal', 'Progress', '', 'Est. completion', 'Status'], fill='F2A541')
    for i in range(12):
        r = 16 + i
        D[f'A{r}'] = f'=IF(Goals!A{5+i}="","",Goals!A{5+i})'; D[f'B{r}'] = f'=IF(A{r}="","",Goals!K{5+i})'; D[f'D{r}'] = f'=IF(A{r}="","",Goals!M{5+i})'; D[f'E{r}'] = f'=IF(A{r}="","",Goals!O{5+i})'
    x.grid(D, 16, 27, 1, 5, fmt={2: '0%', 4: 'mmm yyyy'})
    x.bar(D, 'B16:B27', '2E8B6E')
    x.chart(D, 'bar', 'G14', Reference(D, min_col=2, min_row=15, max_row=15 + len(GOALS) if sample else 27), Reference(D, min_col=1, min_row=16, max_row=15 + len(GOALS) if sample else 27), 'Progress by goal', w=14, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)
    return deps


SALES = dict(
    name='The Ultimate Savings Goal System', price='$10', tagline='20 original savings challenges, a goal workbook with printable envelopes, and a spreadsheet that estimates when you will reach each goal.',
    cover_text='ULTIMATE SAVINGS GOAL SYSTEM — 20 savings challenges · Challenge cards · Goal workbook · Envelopes · Goal tracker spreadsheet',
    description="""Saving is easier when it is visual — and a little bit fun. **The Ultimate Savings Goal System** gives you **20 original savings challenges** plus the tools to plan and track every goal.

**20 challenges in 7 formats:**
- **Fixed weekly:** The Steady Fifty, Ten-a-Week Year, Starter Buffer Sprint
- **Variable:** The Hundred Square, Dice Month, Forty Envelopes
- **Round-up:** Round-Up Jar, Spare Change Sweep
- **No-spend:** No-Spend Weekends, The 30-Day Reset, Category Pause
- **Small daily:** Daily Two, Home Brew Swap, The Dime Ladder, Steps to Savings
- **Milestone:** Milestone Staircase, Quarter Quest, Declutter & Deposit
- **Custom:** Custom Goal Map, Payday Percent

Each challenge has an **objective, duration, rules, milestones, a colour-in progress chart and a completion page**. A matching **20-card deck** prints two cards per page.

**The goal workbook** has a savings goal planner, a multiple goal tracker, savings progress thermometers, monthly deposit logs, milestone cards, a goal motivation worksheet, monthly and annual reviews, an emergency fund progress sheet and **printable savings envelopes**.

**The spreadsheet** tracks **multiple goals**: target, current amount, remaining balance, **automatic progress %** and an **estimated completion date** based on your monthly amount. It also has a deposit log, a challenge tracker and a dashboard with charts.

All amounts are currency-neutral and can be scaled up or down. Totals are what each challenge adds up to if completed, not promises.""",
    customer='Savers of every level who like visual progress — families, young adults, couples saving for a holiday, anyone building an emergency buffer or saving for a purchase.',
    benefits=['20 different ways to save — never get bored', 'Visual progress charts to colour in', 'A completion page for every challenge', 'Plan any goal with simple maths', 'Track several goals at once', 'See an estimated completion date',
              'Build an emergency fund step by step', 'Printable envelopes for cash savers', 'Milestone cards to celebrate progress', 'Scale any challenge to your budget'],
    included=['20 savings challenges (brief + progress chart + completion page each)', '20 printable challenge cards', 'Savings goal planner (2 pages)', 'Multiple goal tracker', 'Savings progress thermometers', 'Monthly deposit log', 'Savings milestone cards',
              'Goal motivation worksheet', 'Monthly savings review', 'Annual savings overview', 'Emergency fund progress sheet', 'Printable savings envelopes', 'Savings goal tracker spreadsheet — blank & sample', 'Editable DOCX templates', 'Quick-start guide'],
    how=['Choose a challenge (or two).', 'Plan your goal and choose a home for the money.', 'Colour in the progress chart as you save.', 'Log deposits in the spreadsheet to see progress and an estimated date.', 'Complete the completion page and celebrate.'],
    faq=[('What currency?', 'Any — amounts are plain numbers.'), ('Can I change the amounts?', 'Yes. Every challenge can be scaled up or down; tips on each brief show how.'), ('Will I definitely save the total?', 'Totals show what a challenge adds up to if completed. What you save depends on you.'),
         ('How is the completion date estimated?', 'Remaining amount ÷ your planned monthly amount (or your average monthly deposits so far), counted from this month.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['20 Savings Challenges Printable Bundle', 'Savings Goal Tracker & Challenges', 'Money Saving Challenge Kit', 'Savings Tracker Printables + Spreadsheet', 'Visual Savings Challenge Workbook'],
    keywords=['savings challenge', 'savings tracker printable', 'money saving challenge', 'savings goal tracker', 'no spend challenge', 'emergency fund tracker', 'cash envelope printable', 'savings thermometer', '100 envelope challenge alternative', 'budget savings printable'],
    pins=['20 savings challenges to try this year', 'The Hundred Square savings challenge', 'No-spend weekends: the rules', 'Dice Month: a fun savings game', 'Printable savings envelopes', 'Savings thermometer to colour in',
          'Build a starter emergency buffer in 13 weeks', 'The Dime Ladder: start with 0.10', 'Track multiple savings goals in one sheet', 'Savings milestone cards'],
    carousels=['7 savings challenge formats', 'Pick your challenge quiz', 'How the Hundred Square works', 'Emergency fund in steps', 'Inside the savings system'],
    ads=['Colour-in chart half full: "Watch your savings grow."', 'Challenge cards fanned out: "20 ways to save."', 'Envelope printables: "One envelope per goal."', 'Spreadsheet goal bars: "See when you\'ll get there."', 'Dice and jar: "Let the dice decide."'],
    hooks=['Roll a dice, save the number.', 'Small daily habits add up.', 'Saving can be a game.', 'Which of these 20 challenges would you try?', 'Colour in every box.'],
    upsells=['Household Money Management Workbook (Product 13)', 'Debt Payoff Progress System (Product 14)', 'Smart Grocery Budget Toolkit (Product 12)', 'Bundle: Personal Finance Organizer Collection'],
)


def build():
    P.setup()
    cb = challenge_book(); cd = cards_doc(); wb = workbook()
    P.add_doc(cb, 'Savings_Challenges_Workbook', '20 savings challenges — brief, progress chart and completion page each', docx=True, docx_desc='Editable challenges', fillable=True)
    P.add_doc(cd, 'Savings_Challenge_Cards', '20 printable challenge cards', docx=True, docx_desc='Editable cards')
    P.add_doc(wb, 'Savings_Goal_Workbook', 'Goal planner, trackers, thermometer, reviews, emergency fund sheet and envelopes', docx=True, docx_desc='Editable goal workbook', fillable=True)
    qs = quickstart(P, T, 'Welcome! Pick a challenge, plan your goal, and colour in your progress — the spreadsheet estimates when you will get there.',
                    [('Choose a challenge', 'Use the card deck or the overview table.'), ('Plan your goal', 'Goal planner: amount, date, monthly amount.'), ('Colour in progress', 'Each challenge has its own chart.'),
                     ('Track in the spreadsheet', 'Goals + deposits → progress and estimated date.'), ('Celebrate', 'Completion page and milestone cards.')],
                    [('Savings_Challenges_Workbook_*.pdf', '20 challenges'), ('Savings_Challenge_Cards_*.pdf', 'Card deck'), ('Savings_Goal_Workbook_*.pdf', 'Goal workbook + envelopes'), ('*_FILLABLE.pdf', 'Fill in on screen'),
                     ('*_EDITABLE_*.docx', 'Editable templates'), ('Savings_Goal_Tracker_BLANK / SAMPLE.xlsx', 'Goal tracker')],
                    sheet_steps=[('Goals', 'Target, start amount, dates, planned monthly amount.'), ('Deposits', 'Every deposit or withdrawal.'), ('Challenges', 'Log challenge savings.'), ('Monthly', '12-month summary + chart.'), ('Dashboard', 'Overall progress & estimated dates.')],
                    tips=['Start with a challenge you can finish', 'Keep savings separate', 'Same day, same time', 'Put the chart where you see it', 'Estimates are not promises'], photo='save3')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = (P.path('SPREADSHEETS', f'Savings_Goal_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); deps = spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Savings_Goal_Tracker_BLANK.xlsx', 'Savings goal tracker — blank'); P.add_file('SPREADSHEETS/Savings_Goal_Tracker_SAMPLE.xlsx', 'Savings goal tracker — sample data')
    today = dt.date.today()
    dsum = {}
    for d_, g, a, n in deps:
        dsum[g] = dsum.get(g, 0) + a
    cur = {g: st + dsum.get(g, 0) for g, cat, tgt, st, *_ in GOALS}
    tot_t = sum(g[2] for g in GOALS); tot_s = sum(cur.values()); rem = sum(max(0, g[2] - cur[g[0]]) for g in GOALS)
    import math
    em_rem = 3000 - cur['Emergency fund']; em_months = math.ceil(em_rem / 250)
    y, m = today.year, today.month + em_months
    while m > 12:
        m -= 12; y += 1
    em_date = dt.date(y, m, 1)
    lap_rem = 1200 - cur['New laptop']; lap_avg = dsum['New laptop'] / (4 + 0)
    serial = lambda dd: (dd - dt.date(1899, 12, 30)).days
    isdate = lambda dd: (lambda v: v is not None and (v.date() == dd if hasattr(v, 'date') else abs(float(v) - serial(dd)) < 0.5))
    near = lambda v0: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < 0.01)
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', tot_t, f'Total target = {tot_t}'), ('Dashboard', 'D5', near(tot_s), f'Total saved = {tot_s}'), ('Dashboard', 'G5', near(rem), f'Remaining = {rem}'),
                                    ('Goals', 'I5', near(cur['Emergency fund']), f"Emergency current = {cur['Emergency fund']} (incl. withdrawal)"), ('Goals', 'M5', isdate(em_date), f'Emergency est. completion = {em_date}'),
                                    ('Goals', 'O8', 'COMPLETE', 'Car repairs complete'), ('Goals', 'M8', 'Complete', 'Car repairs est = Complete'), ('Dashboard', 'D8', 1, 'Goals complete = 1'),
                                    ('Goals', 'K6', near(min(1, cur['Summer holiday'] / 1800)), 'Holiday progress %'), ('Challenges', 'I6', 30, 'Ten-a-Week logged 30'), ('Challenges', 'J7', 2, 'Hundred Square 2 entries'),
                                    ('Monthly', 'C16', lambda v: v is not None, 'Monthly withdrawals calc')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank target 0'), ('Dashboard', 'D8', 0, 'Blank complete 0')]))
    pg = cb.find
    pv = Previews(P, T, ['save1', 'save6', 'save4'], P.path('PDF', 'Savings_Challenges_Workbook_US_LETTER.pdf'),
                  [pg('03 · The Hundred Square — progress'), pg('01 · The Steady Fifty'), pg('04 · Dice Month — progress'), pg('13 · Milestone Staircase — progress'), pg('10 · Daily Two — progress'), pg('17 · Forty Envelopes — progress'),
                   pg('08 · The 30-Day Reset'), pg('03 · The Hundred Square — progress') + 1, pg('How the challenges work')],
                  ['20 challenges', 'Challenge cards', 'Goal workbook', 'Goal tracker'],
                  ['20 original savings challenges', 'Progress chart for every challenge', 'Completion page for every challenge', '20 printable challenge cards', 'Savings goal planner', 'Multiple goal tracker', 'Savings thermometers',
                   'Deposit log & milestone cards', 'Monthly & annual reviews', 'Emergency fund sheet', 'Printable savings envelopes', 'Goal tracker spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Goals', max_rows=6, max_cols=15, start_row=4, title='Savings_Goal_Tracker.xlsx', col_w=[110, 70, 60, 64, 72, 72, 64, 62, 62, 64, 52, 64, 70, 80, 70]),
                  labels={pg('03 · The Hundred Square — progress'): 'Hundred Square', pg('01 · The Steady Fifty'): 'Challenge brief', pg('04 · Dice Month — progress'): 'Dice Month', pg('13 · Milestone Staircase — progress'): 'Milestone Staircase',
                          pg('10 · Daily Two — progress'): 'Daily Two', pg('17 · Forty Envelopes — progress'): 'Forty Envelopes', pg('08 · The 30-Day Reset'): '30-Day Reset', pg('03 · The Hundred Square — progress') + 1: 'Completion page',
                          pg('How the challenges work'): 'All 20 challenges', 'use_head': 'Saving, made visual', 'use_sub': '20 challenges to colour in — and a tracker that estimates your finish date.',
                          'files': [('PDF', '20 challenges — Letter & A4'), ('PDF', 'Challenge cards + goal workbook'), ('DOCX', 'Editable templates'), ('XLSX', 'Goal tracker — blank & sample')]})
    pv.build()
    finish(P, '20 original savings challenges (each with brief, progress chart and completion page), a 20-card deck, a savings goal workbook with printable envelopes, and a formula-tested goal tracker spreadsheet.',
           '1. Read the Quick-Start Guide.\n2. Choose a challenge from `PDF/Savings_Challenges_Workbook_*.pdf` or the card deck.\n3. Track goals in `SPREADSHEETS/Savings_Goal_Tracker_BLANK.xlsx` (see the SAMPLE first).', SALES, compat=COMPAT,
           extra='Estimated completion dates are calculated from your inputs and are estimates only. Challenge totals assume the challenge is completed as written.')


if __name__ == '__main__':
    build()
