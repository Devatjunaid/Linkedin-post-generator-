from products.common import *
from products.p07_data import CATS
import datetime as dt
import random

CC = {'scent': '#E0823D', 'puzzle': '#3E8F7C', 'obedience': '#4D6FB5', 'outdoor': '#6A9A3C', 'interactive': '#D2577A', 'calm': '#7B67B0'}
CODE = {'scent': 'SC', 'puzzle': 'PZ', 'obedience': 'OB', 'outdoor': 'OD', 'interactive': 'IN', 'calm': 'CA'}
PHOTO = {'scent': 'dog6', 'puzzle': 'dog2', 'obedience': 'dog11', 'outdoor': 'dog7', 'interactive': 'dog1', 'calm': 'dog9'}
ICON = {
    'scent': '<path d="M6 16c3-4 7 4 10 0s7 4 10 0M6 10c3-4 7 4 10 0s7 4 10 0M6 22c3-4 7 4 10 0s7 4 10 0" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    'puzzle': '<path d="M8 8h6a3 3 0 1 1 6 0h4v6a3 3 0 1 0 0 6v4h-6a3 3 0 1 1-6 0H8v-6a3 3 0 1 0 0-6z" fill="currentColor"/>',
    'obedience': '<path d="M16 4l3.6 7.6 8.4 1-6.2 5.8 1.6 8.2L16 22.6 8.6 26.6l1.6-8.2L4 12.6l8.4-1z" fill="currentColor"/>',
    'outdoor': '<path d="M3 26l8-13 5 7 4-5 9 11z" fill="currentColor"/><circle cx="23" cy="8" r="3.4" fill="currentColor"/>',
    'interactive': '<path d="M16 27s-11-6.6-11-14a6 6 0 0 1 11-3.4A6 6 0 0 1 27 13c0 7.4-11 14-11 14z" fill="currentColor"/>',
    'calm': '<path d="M21 4a12 12 0 1 0 8 19A10 10 0 0 1 21 4z" fill="currentColor"/>',
}
PAW = '<svg viewBox="0 0 24 24" width="11" height="11"><g fill="currentColor"><ellipse cx="12" cy="16" rx="5" ry="4.2"/><circle cx="5.5" cy="10" r="2.3"/><circle cx="9.5" cy="5.8" r="2.3"/><circle cx="14.5" cy="5.8" r="2.3"/><circle cx="18.5" cy="10" r="2.3"/></g></svg>'


def icon(key, size=22, color='#fff'):
    return f'<svg viewBox="0 0 32 32" width="{size}" height="{size}" style="color:{color}">{ICON[key]}</svg>'


T = Theme(head='Baloo 2', body='Nunito', paper='#FFFCF6', ink='#2B2A33', muted='#77737E', accent='#E0823D', accent2='#3E8F7C',
          soft='#FDF0E4', line='#EBE2D6', header='center', cb='round', head_weight=700, radius='14px', head_track='-0.01em', body_size='9.6pt')
P = Product(7, '07_DOG_ENRICHMENT_ACTIVITY_DECK', 'The Ultimate Dog Enrichment Activity Deck',
            '100 genuinely different enrichment activities on printable cards — with planner, trackers, a 30-day challenge and an owner manual.', T, '$12', 'Pets')

ACTS = []
n = 0
for cname, key, items in CATS:
    for k, a in enumerate(items):
        n += 1
        ACTS.append(dict(n=n, code=f'{CODE[key]}{k + 1:02d}', cat=cname, key=key, a=a))
DIFF = {1: 'Easy', 2: 'Medium', 3: 'Challenging'}


def act_card(c):
    name, diff, mins, where, equip, steps, easier, harder, safety = c['a']
    col = CC[c['key']]
    paws = ''.join(f'<span style="opacity:{1 if i < diff else .25}">{PAW}</span>' for i in range(3))
    st = ''.join(f'<li>{esc(s)}</li>' for s in steps)
    return f'''<div class="ac" style="--c:{col}">
<div class="ac-h"><div class="ac-ic">{icon(c["key"], 26)}</div><div class="ac-ttl"><div class="ac-cat">{esc(c["cat"])} · {c["code"]}</div><div class="ac-n">{esc(name)}</div></div><div class="ac-no">{c["n"]:03d}</div></div>
<div class="ac-chips"><span class="chip"><b>Difficulty</b> <span class="paws">{paws}</span> {DIFF[diff]}</span><span class="chip"><b>Time</b> {esc(mins)} min</span><span class="chip"><b>Where</b> {esc(where)}</span></div>
<div class="ac-eq"><b>You need:</b> {esc(equip)}</div>
<div class="ac-g"><div><div class="ac-l">Step by step</div><ol>{st}</ol></div>
<div class="ac-side"><div class="ac-box"><div class="ac-l">Make it easier</div>{esc(easier)}</div><div class="ac-box"><div class="ac-l">Make it harder</div>{esc(harder)}</div></div></div>
<div class="ac-l" style="margin:0 0.22in 0">My notes</div><div class="ac-notes"></div><div class="ac-safe"><b>Safety</b> {esc(safety)}</div>
<div class="ac-f"><span>Tried on: __________</span><span>My dog's rating: ☆ ☆ ☆ ☆ ☆</span></div></div>'''


def blank_card(c):
    col = CC[c['key']]
    rows = ''.join(f'<div class="bl-r"><b>{l}</b><span></span></div>' for l in ['Activity name', 'Difficulty', 'Time', 'Materials'])
    return f'''<div class="ac" style="--c:{col}">
<div class="ac-h"><div class="ac-ic">{icon(c["key"], 26)}</div><div class="ac-ttl"><div class="ac-cat">{esc(c["cat"])} · your own</div><div class="ac-n">Create your own activity</div></div></div>
<div style="padding:0.12in 0.22in 0">{rows}</div><div class="ac-l" style="margin:6px 0.22in 0">Step by step</div><div class="ac-notes"></div>
<div class="ac-safe"><b>Safety</b> Check every material is safe for your dog and supervise new activities.</div>
<div class="ac-f"><span>Tried on: __________</span><span>My dog's rating: ☆ ☆ ☆ ☆ ☆</span></div></div>'''


def deck_card(c):
    return blank_card(c) if c.get('blank') else act_card(c)


CARD_CSS = '''.ac{border-radius:20px;background:#fff;border:2px solid var(--c);height:100%;display:flex;flex-direction:column;overflow:hidden}
.ac-h{background:var(--c);color:#fff;display:flex;align-items:center;gap:12px;padding:0.13in 0.22in}
.ac-ic{width:0.48in;height:0.48in;border-radius:50%;background:rgba(255,255,255,.22);display:flex;align-items:center;justify-content:center;flex:0 0 auto}
.ac-ttl{flex:1}.ac-cat{font-size:7.4pt;letter-spacing:.16em;text-transform:uppercase;font-weight:800;opacity:.9}.ac-n{font-family:var(--head);font-size:21pt;font-weight:700;line-height:1.05}
.ac-no{font-family:var(--head);font-size:24pt;font-weight:700;opacity:.55}
.ac-chips{display:flex;gap:8px;padding:0.1in 0.22in 0;flex-wrap:wrap}.chip{background:color-mix(in srgb,var(--c) 12%,white);color:var(--ink);border-radius:20px;padding:4px 10px;font-size:8.4pt;display:flex;align-items:center;gap:4px}
.chip b{color:var(--c);font-size:7pt;letter-spacing:.1em;text-transform:uppercase}.paws{color:var(--c);display:inline-flex;gap:1px}
.ac-eq{padding:0.08in 0.22in 0;font-size:9.8pt}.ac-eq b{color:var(--c)}
.ac-g{display:grid;grid-template-columns:1.55fr 1fr;gap:0.2in;padding:0.1in 0.22in;font-size:10.8pt;line-height:1.45}
.ac-notes{flex:1;margin:0 0.22in 0.08in;min-height:0.3in;background-image:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.3in + 1px)}
.ac-g ol{margin-left:18px}.ac-g li{margin-bottom:5px}.ac-g li::marker{color:var(--c);font-weight:800}
.ac-l{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;font-weight:800;color:var(--c);margin-bottom:4px}
.ac-side{display:flex;flex-direction:column;gap:8px}.ac-box{background:color-mix(in srgb,var(--c) 8%,white);border-radius:12px;padding:8px 10px;font-size:9.8pt}
.ac-safe{margin:0 0.22in;border-left:3px solid var(--c);background:#FFF8EE;padding:7px 10px;font-size:9.4pt;border-radius:0 8px 8px 0}.ac-safe b{color:#B5522B;font-size:7pt;letter-spacing:.12em;text-transform:uppercase;margin-right:6px}
.bl-r{display:flex;gap:10px;align-items:flex-end;margin-bottom:10px;font-size:9.5pt}.bl-r b{color:var(--c);white-space:nowrap}.bl-r span{flex:1;border-bottom:1px solid var(--line);height:1.1em}
.ac-f{display:flex;justify-content:space-between;padding:0.07in 0.22in 0.1in;font-size:8pt;color:var(--muted)}
.catdv{flex:1;border-radius:24px;overflow:hidden;display:flex;flex-direction:column;background:var(--c)}
.catdv .ph{flex:1.3;background-size:cover;background-position:center}.catdv .tx{padding:0.4in 0.5in;color:#fff}
.catdv .k{font-size:9pt;letter-spacing:.24em;text-transform:uppercase;font-weight:800;opacity:.85}.catdv h2{font-family:var(--head);font-size:40pt;line-height:1;margin:8px 0 10px;font-weight:700}
.catdv .ls{columns:2;font-size:9.5pt;line-height:1.6}'''


def cat_divider(cname, key, items):
    from engine.core import photo_path
    start = next(c['n'] for c in ACTS if c['key'] == key)
    ls = ''.join(f'<div>{start + i:03d} · {esc(a[0])}</div>' for i, a in enumerate(items))
    return (f'<div class="catdv" style="--c:{CC[key]}"><div class="ph" style="background-image:url(\'file://{photo_path(PHOTO[key])}\')"></div>'
            f'<div class="tx"><div class="k">{len(items)} activities</div><h2>{icon(key, 40)} {esc(cname)}</h2><div class="ls">{ls}</div></div></div>')


def deck_doc():
    th = Theme(**{**T.__dict__, 'extra_css': CARD_CSS})
    d = Doc(P.info, '100 Dog Enrichment Activity Cards', th, short='Dog Enrichment Activity Deck')
    d.cover('100 Dog *Enrichment* Activity Cards', 'Scent games, food puzzles, learning, outdoor adventures, play and calm — six colour-coded categories, two cards per page.',
            photo='dog3', style='split', kicker='The Ultimate Dog Enrichment Activity Deck', badge='100 activities', note='Scent · Puzzles · Learning · Outdoor · Interactive · Calm')
    d.page('How to use the cards', [
        Steps([('Print', 'Print on card stock or heavy paper at 100% scale. Two cards per page — cut along the faint dashed line.'), ('Pick by colour', 'Each category has its own colour and icon. Mix categories through the week.'),
               ('Check the chips', 'Difficulty (paws), time and indoor/outdoor are at the top of every card.'), ('Adjust', 'Use "make it easier" if your dog struggles and "make it harder" when they find it easy.'),
               ('Record', 'Write the date and your dog\'s star rating at the bottom — and in the history tracker.')]),
        KV([[f'<span style="color:{CC[k]};font-weight:800">{icon(k, 14, CC[k])} {esc(c)}</span>', f'{len(it)} activities · cards {next(x["n"] for x in ACTS if x["key"] == k):03d}–{next(x["n"] for x in ACTS if x["key"] == k) + len(it) - 1:03d}'] for c, k, it in CATS],
           head=['Category', 'Cards'], widths=[2, 2]),
        Callout('Always supervise enrichment with food, cardboard, fabric or toys, and check every food is safe for dogs. Stop any activity if your dog seems stressed, frustrated or in pain, and ask your vet before starting new physical activities with puppies, senior dogs or dogs with health conditions.', 'Safety first'),
    ], kicker='Activity deck')
    for cname, key, items in CATS:
        d.custom(cat_divider(cname, key, items), cls='nofoot')
        cs = [c for c in ACTS if c['key'] == key]
        for c in cs:
            name, diff, mins, where, equip, steps, easier, harder, safety = c['a']
            c['docx'] = (lambda c=c, name=name, diff=diff, mins=mins, where=where, equip=equip, steps=steps, easier=easier, harder=harder, safety=safety: (lambda w: (
                w.heading(f'{c["n"]:03d} · {name}  ({c["cat"]})', 2), w.para(f'Difficulty: {DIFF[diff]}   Time: {mins} min   Where: {where}', bold=True), w.para(f'You need: {equip}'),
                [w.para(f'{k + 1}. {s}') for k, s in enumerate(steps)], w.para('Make it easier: ' + easier), w.para('Make it harder: ' + harder), w.para('Safety: ' + safety, italic=True))))()
        if len(cs) % 2:
            cs = cs + [dict(blank=True, key=key, cat=cname, docx=lambda w, cname=cname: (w.heading(f'Create your own activity ({cname})', 2), [w.para(l + ': ________________________') for l in ['Activity name', 'Difficulty', 'Time', 'Materials', 'Steps', 'Safety']]))]
        d.cards(cs, deck_card, per=2)
    return d


def challenge_plan():
    random.seed(7)
    by = {k: [c for c in ACTS if c['key'] == k] for _, k, _ in CATS}
    order = ['scent', 'puzzle', 'obedience', 'outdoor', 'interactive', 'calm']
    plan = []
    for day in range(30):
        key = order[day % 6]
        pool = [c for c in by[key] if c['a'][1] <= (1 if day < 10 else 2 if day < 20 else 3)]
        pool = [c for c in pool if c not in plan] or by[key]
        plan.append(random.choice(pool))
    return plan


def manual_doc():
    d = Doc(P.info, 'Owner Instruction Manual & Trackers', T, short='Dog Enrichment Activity Deck — Manual')
    d.cover('Enrichment *Owner* Manual', 'How to choose, adapt and track enrichment for your dog — plus a weekly planner, history tracker, preference sheet and a 30-day challenge.',
            photo='dog12', style='split', kicker='The Ultimate Dog Enrichment Activity Deck')
    d.page('Welcome to your enrichment deck', [
        Lead('Enrichment means giving your dog chances to do the things dogs love to do — sniff, forage, chew, explore, learn and play — in safe, satisfying ways.'),
        Prose('A few minutes of the right activity each day can help a dog feel more settled and content. This deck gives you 100 different ideas, sorted into six categories, so you can build variety into everyday life without buying expensive equipment.'),
        Steps([('Read this manual', 'Especially the safety and body-language pages.'), ('Fill in the preference sheet', 'Try one activity from each category and note what your dog loves.'), ('Plan your week', 'Use the weekly planner to mix categories.'),
               ('Track', 'Log activities in the history tracker or the spreadsheet.'), ('Take the 30-day challenge', 'One new activity a day for a month.')], cols=1),
    ], kicker='Introduction')
    d.toc()
    d.divider('Understanding Enrichment', 'What it is, why it helps and how to do it safely.', photo='dog6')
    d.page('Six kinds of enrichment', [
        *[Box(f'{c}', [Prose(t)], tone='soft') for c, t in [
            ('Indoor scent', 'Using the nose is one of the most natural and satisfying things a dog can do. Scent games are mentally tiring in a good way and work in small spaces.'),
            ('Food puzzles & problem solving', 'Working for food slows eating and gives your dog a challenge to solve. Start easy so your dog succeeds quickly.'),
            ('Obedience & learning', 'Short training games build communication and confidence. New tricks keep life interesting for clever dogs.'),
            ('Outdoor exploration', 'New places, surfaces and smells give dogs rich information about the world. Slow, sniffy walks count as enrichment.'),
            ('Owner & dog interactive', 'Games you play together strengthen your bond and burn energy with clear rules.'),
            ('Calm enrichment', 'Quiet activities like licking, chewing and settling help dogs relax and switch off.')]],
    ])
    d.page('Reading your dog\'s body language', [
        Prose('Every dog is an individual, but these general signs can help you judge whether an activity is going well. If you are unsure, end the activity and try something easier or calmer.'),
        Cols([Box('Usually enjoying it', [Checklist(['Loose, wiggly body', 'Relaxed mouth, soft eyes', 'Tail at a natural height, wagging loosely', 'Keeps returning to the activity', 'Sniffs and explores with curiosity', 'Takes treats gently'], compact=True)], tone='soft')],
             [Box('May be stressed or frustrated', [Checklist(['Lip licking, yawning, turning away', 'Ears pinned back, tail tucked', 'Whining, barking or pawing at you constantly', 'Freezing or avoiding the activity', 'Snatching treats roughly', 'Chewing or destroying equipment out of frustration'], compact=True)], tone='accent')]),
        Callout('If your dog shows fear, aggression or persistent stress, stop and speak to your vet or a qualified, accredited behaviourist.', 'Support'),
    ])
    d.page('Safety principles', [
        Steps([('Supervise', 'Always supervise activities involving food, cardboard, paper, fabric or toys, especially with dogs who chew or swallow things.'),
               ('Check food safety', 'Use dog-safe treats. Never use chocolate, grapes or raisins, onions, garlic, macadamia nuts, or anything containing xylitol. Ask your vet if unsure.'),
               ('Count the calories', 'Use part of your dog\'s daily food for enrichment so they do not gain weight.'), ('Choose the right size', 'Toys and balls should be too large to swallow; remove damaged items.'),
               ('Mind the body', 'Avoid jumping, stairs and slippery floors for puppies, seniors and dogs with joint problems. Ask your vet before new physical activities.'),
               ('Manage multi-dog homes', 'Separate dogs for food activities to prevent guarding or squabbles.'), ('Watch the weather', 'Avoid strenuous outdoor games in heat; provide shade and water.')]),
    ])
    d.page('Choosing the right difficulty', [
        Table([('Level', 0.8), ('Paws', 0.6), ('Best for', 2.2), ('Signs it\'s right', 2.2)], rows=0, first_col_bold=True, rowh='0.6in',
              data=[['Easy', '●○○', 'First tries, puppies, seniors, anxious dogs, any new category', 'Your dog succeeds within seconds and stays keen'], ['Medium', '●●○', 'Dogs who know the basics and enjoy a challenge', 'Some thinking, success within a minute or two'],
                    ['Challenging', '●●●', 'Experienced, confident dogs', 'Real problem solving with occasional help from you']]),
        Callout('A good rule: if your dog gives up or gets frustrated, make it easier. If they solve it instantly every time, make it harder. Every card shows you how.', 'Rule of thumb'),
        Box('A balanced week (example)', [Table([('Day', 0.8), ('Morning', 2), ('Evening', 2)], rows=0, first_col_bold=True, rowh='0.3in',
                                               data=[['Mon', 'Sniffari walk', 'Snuffle mat meal'], ['Tue', 'Find It!', 'Settle on a mat'], ['Wed', 'Spin & paw tricks', 'Frozen lick mat'], ['Thu', 'Texture trail', 'Gentle massage'],
                                                     ['Fri', 'Box line-up', 'Tug with rules'], ['Sat', 'Decompression walk', 'Muffin tin puzzle'], ['Sun', 'Garden treasure hunt', 'Bedtime wind-down']])], tone='soft'),
    ])
    d.page('DIY enrichment supplies', [
        Prose('Most activities use things you already have. Keep a small enrichment box ready.'),
        Cols(*[[Table([(g, 2.6), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in its], check_cols={1}, rowh='0.32in')] for g, its in
               [('Household items', ['Cardboard boxes (tape removed)', 'Cardboard tubes', 'Egg boxes', 'Plain paper bags', 'Muffin tin', 'Old towels & blankets', 'Plastic cups', 'Laundry basket', 'Hula hoop', 'Sticky notes']),
                ('Pet supplies', ['Small soft treats', 'Snuffle mat', 'Lick mat', 'Rubber stuffable toy', 'Treat-dispensing ball', 'Puzzle feeder', 'Tug toy', 'Flirt pole', 'Long line & harness', 'Pet-safe bubbles'])]]),
        Callout('Remove tape, staples and plastic from cardboard. Throw away chewed or broken items.', 'Tip'),
    ])
    d.divider('Plan & Track', 'Planner, history tracker, preferences and the 30-day challenge.', photo='dog13')
    for i in range(2):
        d.page('Weekly activity planner', [
            Fields(['Week of', 'Focus this week'], cols=2),
            Table([('Day', 0.6), ('Activity 1 (card no.)', 1.6), ('Activity 2 (card no.)', 1.6), ('Walk / outdoor', 1.4), ('Rating', 0.6)], rows=0, first_col_bold=True, fill=True,
                  data=[[d_, '', '', '', ''] for d_ in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']]),
            Lines(3, 'Notes'),
        ])
    for i in range(2):
        d.page(f'Activity history tracker ({i + 1}/2)', [
            Table([('Date', 0.7), ('Card no.', 0.6), ('Activity', 1.8), ('Minutes', 0.6), ('Level used', 0.8), ('Rating 1–5', 0.7), ('Notes', 1.6)], rows=22, fill=True),
        ])
    d.page('Dog preference observation sheet', [
        Fields(['Dog\'s name', 'Age', 'Breed / mix'], cols=3),
        Table([('Category', 1.6), ('Tried (card nos.)', 1.4), ('Interest 1–5', 0.8), ('Favourite', 1.4), ('Not for us', 1.4)], rows=0, first_col_bold=True, rowh='0.42in', data=[[c, '', '', '', ''] for c, _, _ in CATS]),
        Cols([Table([('Favourite treats & food rewards', 2.6)], rows=5, rowh='0.32in')], [Table([('Favourite toys & textures', 2.6)], rows=5, rowh='0.32in')]),
        Cols([Lines(4, 'Best time of day for activities')], [Lines(4, 'Things that worry or overexcite my dog')]),
    ])
    d.page('Preference observations: smells, surfaces & sounds', [
        Prose('Note your dog\'s reaction to new experiences. 1 = avoided, 3 = curious, 5 = loved it.'),
        Cols(*[[Table([(g, 2.2), ('1–5', 0.5), ('Notes', 1.2)], rows=0, data=[[x_, '', ''] for x_ in its], rowh='0.36in')] for g, its in
               [('Smells', ['Grass & leaves', 'A friend\'s jumper', 'Pine cones', 'New cardboard', 'Other animals\' areas (outdoors)', '', '']), ('Surfaces', ['Grass', 'Gravel', 'Sand', 'Bark chips', 'Low logs', 'Wobbly cushion', ''])]]),
        Cols(*[[Table([(g, 2.2), ('1–5', 0.5), ('Notes', 1.2)], rows=0, data=[[x_, '', ''] for x_ in its], rowh='0.36in')] for g, its in
               [('Sounds', ['Calm music', 'Doorbell', 'Traffic', 'Crinkly paper', '']), ('Play styles', ['Tug', 'Chase', 'Fetch', 'Puzzles', ''])]]),
    ])
    plan = challenge_plan()
    d.page('30-day enrichment challenge', [
        Prose('One activity a day for 30 days. Days 1–10 are easy, 11–20 medium, 21–30 include challenging activities. Swap any day for another card in the same colour if you prefer.'),
        Raw('<div class="chal">' + ''.join(f'<div class="chd" style="--c:{CC[c["key"]]}"><div class="chn">Day {i + 1}</div><div class="cht">{c["n"]:03d} · {esc(c["a"][0])}</div><span class="cb" data-field="check"></span></div>' for i, c in enumerate(plan)) + '</div>'),
    ])
    d.page('30-day challenge log', [
        Table([('Day', 0.5), ('Activity', 1.8), ('Done', 0.5), ('Rating 1–5', 0.7), ('What I noticed', 2.6)], rows=0, check_cols={2}, fill=True, small=True,
              data=[[str(i + 1), f'{c["n"]:03d} {c["a"][0]}', '', '', ''] for i, c in enumerate(plan)]),
    ])
    for i, chunk in enumerate([ACTS[k:k + 20] for k in range(0, 100, 20)]):
        d.page(f'Activity index ({i + 1}/5)', [
            KV([[f'<span style="color:{CC[c["key"]]};font-weight:800">{c["n"]:03d}</span>', esc(c['a'][0]), esc(c['cat']), DIFF[c['a'][1]], f'{esc(c["a"][2])} min', c['a'][3]] for c in chunk],
               head=['No.', 'Activity', 'Category', 'Level', 'Time', 'Where'], widths=[0.4, 1.8, 1.6, 0.8, 0.6, 0.6], small=True),
        ], kicker='Index')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


CHAL_CSS = '''.chal{flex:1;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(6,1fr);gap:6px}
.chd{border:1.5px solid var(--c);border-top:6px solid var(--c);border-radius:10px;padding:6px 8px;position:relative;display:flex;flex-direction:column;gap:3px}
.chn{font-family:var(--head);font-weight:700;color:var(--c);font-size:11pt}.cht{font-size:7.8pt;line-height:1.25}.chd .cb{position:absolute;right:7px;bottom:7px}'''


def spreadsheet(sample, path):
    today = dt.date.today()
    x = XL(accent='#E0823D', soft='#FDF0E4', ink='#2B2A33', accent2='#3E8F7C')
    x.instructions('Dog Enrichment Tracker', 'All 100 activities in a filterable library, an activity log and a dashboard showing what your dog has tried and enjoyed most.', [
        ('Start here', ['1. Library: filter by category, difficulty, time or indoor/outdoor to choose activities.', '2. Log: enter the date and card number — the activity name and category fill in automatically. Add minutes and a rating (1–5).',
                        '3. Dashboard: sessions logged, different activities tried, average rating, ratings by category and your dog\'s top activity.']),
        ('Tip', ['Use the Library filters (the arrows in the header row) to find, for example, all Easy indoor activities under 10 minutes.'])])
    L = x.sheet('Library', 'Activity Library (100)', 'Use the filter arrows to choose activities.', widths=[7, 9, 30, 26, 12, 10, 10, 50])
    x.headers(L, 4, ['No.', 'Code', 'Activity', 'Category', 'Difficulty', 'Minutes', 'Where', 'Equipment'])
    for i, c in enumerate(ACTS):
        a = c['a']
        x.put(L, 5 + i, 1, [[c['n'], c['code'], a[0], c['cat'], DIFF[a[1]], a[2], a[3], a[4]]])
    x.grid(L, 5, 104, 1, 8)
    L.auto_filter.ref = 'A4:H104'; L.freeze_panes = 'A5'
    for k, col in CC.items():
        x.cf(L, 'D5:D104', f'D5="{next(c for c, kk, _ in CATS if kk == k)}"', 'FFFFFF', col.lstrip('#'), bold=True)
    G = x.sheet('Log', 'Activity Log', 'Enter the card number — name and category fill in automatically.', widths=[14, 9, 30, 26, 10, 12, 36])
    x.headers(G, 4, ['Date', 'Card no.', 'Activity', 'Category', 'Minutes', 'Rating 1-5', 'Notes'])
    NG = 500
    if sample:
        random.seed(17)
        rows = []
        for k in range(24):
            no = random.choice([1, 2, 7, 21, 30, 41, 44, 56, 57, 71, 72, 86, 87, 91, 7, 21, 56])
            rows.append([today - dt.timedelta(days=24 - k), no, None, None, random.choice([5, 10, 15]), random.choice([3, 4, 4, 5, 5])])
        for r_, row in enumerate(rows):
            G.cell(row=5 + r_, column=1, value=row[0]); G.cell(row=5 + r_, column=2, value=row[1]); G.cell(row=5 + r_, column=5, value=row[4]); G.cell(row=5 + r_, column=6, value=row[5])
        SAMPLE_ROWS[:] = rows
    for r in range(5, 5 + NG):
        G.cell(row=r, column=3, value=f'=IF(B{r}="","",IFERROR(INDEX(Library!$C$5:$C$104,MATCH(B{r},Library!$A$5:$A$104,0)),"Check no."))')
        G.cell(row=r, column=4, value=f'=IF(B{r}="","",IFERROR(INDEX(Library!$D$5:$D$104,MATCH(B{r},Library!$A$5:$A$104,0)),""))')
    x.grid(G, 5, 4 + NG, 1, 7, inputs={1, 2, 5, 6, 7}, fmt={1: 'dd mmm yyyy'})
    x.dv_date(G, f'A5:A{4+NG}'); x.dv_num(G, f'B5:B{4+NG}', 1, 100); x.dv_list(G, f'F5:F{4+NG}', ['1', '2', '3', '4', '5'])
    G.freeze_panes = 'A5'
    D = x.sheet('Dashboard', 'Enrichment Dashboard', widths=[30, 12, 4, 22, 12, 4, 22, 12])
    x.kpi(D, 4, 1, 'SESSIONS LOGGED', f'=COUNT(Log!B5:B{4+NG})', '0')
    x.kpi(D, 4, 4, 'DIFFERENT ACTIVITIES TRIED', f'=SUMPRODUCT(--(COUNTIF(Log!B5:B{4+NG},Library!A5:A104)>0))', '0')
    x.kpi(D, 4, 7, 'AVERAGE RATING', f'=IFERROR(AVERAGE(Log!F5:F{4+NG}),0)', '0.0')
    x.kpi(D, 7, 1, 'MINUTES OF ENRICHMENT', f'=SUM(Log!E5:E{4+NG})', '0')
    x.kpi(D, 7, 4, 'LAST 7 DAYS', f'=COUNTIFS(Log!A5:A{4+NG},">="&(TODAY()-6))', '0')
    x.kpi(D, 7, 7, 'ACTIVITIES STILL TO TRY', '=100-D5', '0')
    x.section(D, 'A11', 'By category')
    x.headers(D, 12, ['Category', 'Sessions', '', 'Avg rating'], fill='3E8F7C')
    for i, (c, k, _) in enumerate(CATS):
        r = 13 + i
        D.cell(row=r, column=1, value=c)
        D.cell(row=r, column=2, value=f'=COUNTIF(Log!$D$5:$D${4+NG},A{r})')
        D.cell(row=r, column=4, value=f'=IFERROR(AVERAGEIF(Log!$D$5:$D${4+NG},A{r},Log!$F$5:$F${4+NG}),0)')
    x.grid(D, 13, 18, 1, 4, fmt={4: '0.0'})
    x.chart(D, 'bar', 'F11', Reference(D, min_col=2, min_row=12, max_row=18), Reference(D, min_col=1, min_row=13, max_row=18), 'Sessions by category', w=14, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SAMPLE_ROWS = []

SALES = dict(
    name='The Ultimate Dog Enrichment Activity Deck', price='$12', tagline='100 genuinely different enrichment activities on beautiful printable cards — with an owner manual, weekly planner, trackers and a 30-day challenge.',
    cover_text='THE ULTIMATE DOG ENRICHMENT DECK — 100 activity cards · Owner manual · 30-day challenge · Tracker spreadsheet',
    description="""Bored dogs find their own entertainment — usually with your shoes. **The Ultimate Dog Enrichment Activity Deck** gives you 100 genuinely different ways to keep your dog's brain and nose busy, using things you already have at home.

The activities are sorted into six colour-coded categories: **20 indoor scent games**, **20 food puzzles and problem-solving challenges**, **15 obedience and learning games**, **15 outdoor exploration ideas**, **15 owner-and-dog interactive games** and **15 calm enrichment activities**.

Every card shows the **difficulty**, **time needed**, whether it is **indoor or outdoor**, the **equipment** required, clear **step-by-step instructions**, how to make it **easier** and **harder**, and **safety notes**.

The **Owner Instruction Manual** explains the six types of enrichment, how to read your dog's body language, safety principles, choosing the right difficulty and a DIY supplies list. It also includes a **weekly activity planner**, **activity history tracker**, **dog preference observation sheets**, a **30-day enrichment challenge** and a full activity index.

The **Dog Enrichment Tracker** spreadsheet holds all 100 activities in a filterable library, plus a log and dashboard showing how many activities you have tried and which ones your dog rates highest.""",
    customer='Dog owners who want simple, varied ways to keep their dog mentally stimulated — busy households, owners of high-energy or young dogs, rainy-day planners, and anyone with a dog who is easily bored.',
    benefits=['Never run out of ideas — 100 distinct activities', 'Use household items, not expensive gadgets', 'Pick the right activity in seconds with colour-coded cards', 'Adapt every activity up or down a level', 'Keep your dog safe with clear safety notes',
              'Discover what your dog enjoys most', 'Plan a balanced week of enrichment', 'Make rainy days easier with indoor games', 'Build your bond with interactive games', 'Help your dog settle with calm activities'],
    included=['100 printable activity cards (US Letter + A4, 2 per page)', '6 colour-coded category dividers', 'Owner Instruction Manual', 'Six kinds of enrichment explained', 'Body-language guide', 'Safety principles', 'Choosing difficulty + example balanced week', 'DIY supplies checklist',
              'Weekly activity planner (2 pages)', 'Activity history tracker (2 pages)', 'Dog preference observation sheets (2)', '30-day enrichment challenge + log', 'Activity index', 'Editable DOCX of cards and manual', 'Dog Enrichment Tracker spreadsheet (blank + sample)', 'Quick-Start Guide'],
    how=['Read the manual\'s safety and body-language pages.', 'Try one card from each colour and fill in the preference sheet.', 'Plan your week with the planner.', 'Log activities and ratings.', 'Take the 30-day challenge.'],
    faq=[('Do I need special equipment?', 'No. Most activities use household items like boxes, towels and muffin tins. A few optional items (snuffle mat, lick mat) are listed.'), ('Is it suitable for puppies and senior dogs?', 'Many activities are. Each card has an easier version, and the manual explains which activities to avoid for young, older or less mobile dogs. Ask your vet if unsure.'),
         ('Are the activities really different?', 'Yes — 100 distinct activities, not the same game renamed.'), ('Can I print just some cards?', 'Yes. Print any page range, or edit the DOCX.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['100 Dog Enrichment Ideas Card Deck', 'Dog Brain Games Printable Cards', 'Dog Boredom Buster Activity Deck', 'Canine Enrichment Activity Kit', 'Rainy Day Dog Games Deck'],
    keywords=['dog enrichment ideas', 'dog enrichment activities', 'dog brain games', 'diy dog puzzle', 'snuffle mat ideas', 'indoor dog games', 'dog boredom busters', 'nose work for dogs', 'dog training games', 'dog enrichment printable'],
    pins=['100 dog enrichment ideas (printable cards)', '20 indoor scent games for rainy days', 'DIY dog puzzles from household items', 'Calm enrichment: 15 ways to help your dog settle', 'The muffin tin game your dog will love',
          '30-day dog enrichment challenge', 'How to tell if your dog is enjoying a game', 'Sniffari walks: why your dog needs them', 'Dog tricks to teach this week', 'Easy enrichment for senior dogs'],
    carousels=['6 types of enrichment, 1 slide each', '5 DIY puzzles with household items', 'Signs your dog is enjoying it vs stressed', 'Easy → hard: one game three ways', 'Inside the deck'],
    ads=['Dog with snuffle mat: "100 ways to beat boredom."', 'Fan of colour cards: "Pick a colour. Pick a game."', 'Rainy window + dog: "20 indoor scent games for days like this."', 'Calm dog on bed: "Enrichment can be calm too."', 'Spreadsheet dashboard: "See what your dog loves most."'],
    hooks=['Your dog isn\'t naughty — they might be bored.', '100 games. No fancy gadgets.', 'Ten minutes of sniffing can tire a dog more than you think.', 'The muffin-tin trick every dog owner should know.', 'Try one new game a day for 30 days.'],
    upsells=['New Puppy First 30 Days Kit (Product 06)', 'Pet Sitter Information Pack (Product 09)', 'Indoor Cat Enrichment Kit (Product 08)', 'Bundle: Happy Pet Collection'],
)


def build():
    P.setup()
    dk = deck_doc()
    P.add_doc(dk, 'Dog_Enrichment_Activity_Cards', '100 printable activity cards (2 per page) with category dividers', docx=True, docx_desc='Editable text of all 100 activity cards')
    mn = manual_doc()
    mn.theme = Theme(**{**T.__dict__, 'extra_css': CHAL_CSS})
    P.add_doc(mn, 'Owner_Manual_and_Trackers', 'Owner instruction manual, weekly planner, history tracker, preference sheets, 30-day challenge and index', docx=True, docx_desc='Editable manual and trackers')
    qs = quickstart(P, T, 'Welcome! Print the cards on card stock, read the safety pages in the manual and start with one easy card from each colour.',
                    [('Read the safety & body-language pages', 'In the Owner Manual.'), ('Print the cards', 'Card stock, 100% scale, cut in half.'), ('Try one card per colour', 'Note reactions on the preference sheet.'),
                     ('Plan your week', 'Mix categories in the weekly planner.'), ('Track & challenge', 'Use the history tracker or spreadsheet; try the 30-day challenge.')],
                    [('Dog_Enrichment_Activity_Cards_*.pdf', '100 cards + dividers'), ('Owner_Manual_and_Trackers_*.pdf', 'Manual, planner, trackers, challenge'), ('*_EDITABLE_*.docx', 'Editable versions'),
                     ('Dog_Enrichment_Tracker_BLANK.xlsx', 'Library + log'), ('Dog_Enrichment_Tracker_SAMPLE.xlsx', 'Filled example')],
                    sheet_steps=[('Library', 'Filter all 100 activities.'), ('Log', 'Date + card number = name and category.'), ('Dashboard', 'Sessions, activities tried, ratings by category.')],
                    tips=['Start easy so your dog wins quickly', 'Use part of daily food as rewards', 'Supervise food, cardboard and fabric games', 'End while your dog is still keen', 'Mix calm and active games each day'], photo='dog3')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = P.path('SPREADSHEETS', 'Dog_Enrichment_Tracker_BLANK.xlsx'), P.path('SPREADSHEETS', 'Dog_Enrichment_Tracker_SAMPLE.xlsx')
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Dog_Enrichment_Tracker_BLANK.xlsx', 'Enrichment tracker — blank'); P.add_file('SPREADSHEETS/Dog_Enrichment_Tracker_SAMPLE.xlsx', 'Enrichment tracker — sample data')
    distinct = len({r[1] for r in SAMPLE_ROWS}); avg = sum(r[5] for r in SAMPLE_ROWS) / len(SAMPLE_ROWS); mins = sum(r[4] for r in SAMPLE_ROWS)
    last7 = sum(1 for r in SAMPLE_ROWS if r[0] >= dt.date.today() - dt.timedelta(days=6))
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', 24, 'Sessions = 24'), ('Dashboard', 'D5', distinct, f'Distinct activities = {distinct}'), ('Dashboard', 'G5', lambda v: abs(v - avg) < 1e-6, f'Average rating = {avg:.2f}'),
                                    ('Dashboard', 'A8', mins, f'Minutes = {mins}'), ('Dashboard', 'D8', last7, f'Last 7 days = {last7}'), ('Log', 'C5', lambda v: isinstance(v, str) and len(v) > 2, 'Name lookup works'), ('Library', 'C104', 'Slow Figure-Eight Walk', 'Library has 100 rows')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank sessions 0'), ('Dashboard', 'D5', 0, 'Blank distinct 0'), ('Dashboard', 'G8', 100, 'Blank still to try 100')]))
    pv = Previews(P, T, ['dog3', 'dog13', 'dog6'], P.path('PDF', 'Dog_Enrichment_Activity_Cards_US_LETTER.pdf'),
                  [2, 4, 14, 15, 26, 35, 44, 52, 53],
                  ['100 activity cards', '6 categories', 'Owner manual', '30-day challenge'],
                  ['20 indoor scent games', '20 food puzzles', '15 learning games', '15 outdoor adventures', '15 interactive games', '15 calm activities', 'Difficulty, time & equipment on every card',
                   'Easier & harder versions', 'Safety notes', 'Owner manual & body-language guide', 'Planner, trackers & 30-day challenge', 'Enrichment Tracker spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Library', max_rows=14, max_cols=7, start_row=4, title='Dog_Enrichment_Tracker.xlsx', col_w=[40, 50, 190, 170, 80, 60, 70]),
                  labels={2: 'How to use', 4: 'Scent cards', 14: 'Category divider', 15: 'Food puzzles', 26: 'Learning games', 35: 'Outdoor', 44: 'Interactive', 52: 'Calm divider', 53: 'Calm cards',
                          'use_head': '100 ways to beat boredom', 'use_sub': 'Colour-coded cards with steps, levels and safety notes — using things you already have.',
                          'files': [('PDF', '100 activity cards — Letter & A4'), ('PDF', 'Owner manual & trackers'), ('DOCX', 'Editable cards & manual'), ('XLSX', 'Enrichment Tracker spreadsheet')]})
    pv.build()
    finish(P, '100 distinct dog enrichment activities on printable cards, plus an owner manual, planner, trackers, preference sheets, a 30-day challenge and a tracker spreadsheet.',
           '1. Open the Quick-Start Guide.\n2. Print `PDF/Dog_Enrichment_Activity_Cards_US_LETTER.pdf` (or A4) on card stock.\n3. Read the safety pages in `Owner_Manual_and_Trackers`.', SALES, compat=COMPAT)


if __name__ == '__main__':
    build()
