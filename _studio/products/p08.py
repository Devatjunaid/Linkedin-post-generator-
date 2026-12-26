from products.common import *
from products.p08_data import CATS
import datetime as dt
import random

CC = {'hunt': '#C8553D', 'scent': '#D49A2A', 'puzzle': '#2F8F8B', 'interactive': '#C24F86', 'climb': '#4F7A3A', 'calm': '#5A6BB0'}
CODE = {'hunt': 'HC', 'scent': 'SE', 'puzzle': 'PZ', 'interactive': 'IP', 'climb': 'CE', 'calm': 'CI'}
PHOTO = {'hunt': 'cat4', 'scent': 'cat12', 'puzzle': 'cat3', 'interactive': 'cat6', 'climb': 'cat9', 'calm': 'cat7'}
ICON = {
    'hunt': '<path d="M5 20c4-1 6-7 11-7s7 6 11 7M16 13V5M12 8l4-3 4 3" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    'scent': '<path d="M6 16c3-4 7 4 10 0s7 4 10 0M6 10c3-4 7 4 10 0s7 4 10 0M6 22c3-4 7 4 10 0s7 4 10 0" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    'puzzle': '<path d="M8 8h6a3 3 0 1 1 6 0h4v6a3 3 0 1 0 0 6v4h-6a3 3 0 1 1-6 0H8v-6a3 3 0 1 0 0-6z" fill="currentColor"/>',
    'interactive': '<path d="M16 27s-11-6.6-11-14a6 6 0 0 1 11-3.4A6 6 0 0 1 27 13c0 7.4-11 14-11 14z" fill="currentColor"/>',
    'climb': '<path d="M8 28V6h16v22M8 12h16M8 20h16M14 6v6M18 12v8M14 20v8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/>',
    'calm': '<path d="M21 4a12 12 0 1 0 8 19A10 10 0 0 1 21 4z" fill="currentColor"/>',
}
PAW = '<svg viewBox="0 0 24 24" width="11" height="11"><g fill="currentColor"><ellipse cx="12" cy="16" rx="5" ry="4.2"/><circle cx="5.5" cy="10" r="2.3"/><circle cx="9.5" cy="5.8" r="2.3"/><circle cx="14.5" cy="5.8" r="2.3"/><circle cx="18.5" cy="10" r="2.3"/></g></svg>'


def icon(key, size=22, color='#fff'):
    return f'<svg viewBox="0 0 32 32" width="{size}" height="{size}" style="color:{color}">{ICON[key]}</svg>'


T = Theme(head='Fraunces', body='Nunito Sans', paper='#FBF8F3', ink='#2A2833', muted='#76717D', accent='#C8553D', accent2='#2F8F8B',
          soft='#F6ECE4', line='#E8DFD6', header='center', cb='round', head_weight=600, radius='14px', head_track='-0.01em', body_size='9.6pt')
P = Product(8, '08_INDOOR_CAT_ENRICHMENT_KIT', 'The Indoor Cat Enrichment Kit',
            '80 cat-safe enrichment activities on printable cards, plus a guidebook and eight trackers for happier indoor cats.', T, '$12', 'Pets')

ACTS = []
n = 0
for cname, key, items in CATS:
    for k, a in enumerate(items):
        n += 1
        ACTS.append(dict(n=n, code=f'{CODE[key]}{k + 1:02d}', cat=cname, key=key, a=a))
DIFF = {1: 'Easy', 2: 'Medium', 3: 'Challenging'}
SUPC = {'Always': '#B5422B', 'Recommended': '#B07A12', 'Not required once set up': '#3C7A4A'}


def act_card(c):
    name, diff, mins, sup, mats, steps, tip, safety = c['a']
    col = CC[c['key']]
    paws = ''.join(f'<span style="opacity:{1 if i < diff else .25}">{PAW}</span>' for i in range(3))
    st = ''.join(f'<li>{esc(s)}</li>' for s in steps)
    return f'''<div class="ac" style="--c:{col}">
<div class="ac-h"><div class="ac-ic">{icon(c["key"], 26)}</div><div class="ac-ttl"><div class="ac-cat">{esc(c["cat"])} · {c["code"]}</div><div class="ac-n">{esc(name)}</div></div><div class="ac-no">{c["n"]:02d}</div></div>
<div class="ac-chips"><span class="chip"><b>Difficulty</b> <span class="paws">{paws}</span> {DIFF[diff]}</span><span class="chip"><b>Time</b> {esc(mins)} min</span><span class="chip"><b>Supervision</b> <span style="color:{SUPC[sup]};font-weight:700">{esc(sup)}</span></span></div>
<div class="ac-eq"><b>Materials:</b> {esc(mats)}</div>
<div class="ac-g"><div><div class="ac-l">Instructions</div><ol>{st}</ol></div>
<div class="ac-side"><div class="ac-box"><div class="ac-l">Tip</div>{esc(tip)}</div></div></div>
<div class="ac-l" style="margin:0 0.22in 0">My notes</div><div class="ac-notes"></div>
<div class="ac-safe"><b>Safety</b> {esc(safety)}</div>
<div class="ac-f"><span>Tried on: __________</span><span>My cat's rating: ☆ ☆ ☆ ☆ ☆</span></div></div>'''


def blank_card(c):
    col = CC[c['key']]
    rows = ''.join(f'<div class="bl-r"><b>{l}</b><span></span></div>' for l in ['Activity name', 'Difficulty', 'Time', 'Materials'])
    return f'''<div class="ac" style="--c:{col}">
<div class="ac-h"><div class="ac-ic">{icon(c["key"], 26)}</div><div class="ac-ttl"><div class="ac-cat">{esc(c["cat"])} · your own</div><div class="ac-n">Create your own activity</div></div></div>
<div style="padding:0.12in 0.22in 0">{rows}</div><div class="ac-l" style="margin:6px 0.22in 0">Step by step</div><div class="ac-notes"></div>
<div class="ac-safe"><b>Safety</b> Check every material is safe for your cat and supervise new activities.</div>
<div class="ac-f"><span>Tried on: __________</span><span>My cat's rating: ☆ ☆ ☆ ☆ ☆</span></div></div>'''


def deck_card(c):
    return blank_card(c) if c.get('blank') else act_card(c)


CARD_CSS = '''.ac{border-radius:20px;background:#fff;border:2px solid var(--c);height:100%;display:flex;flex-direction:column;overflow:hidden}
.ac-h{background:var(--c);color:#fff;display:flex;align-items:center;gap:12px;padding:0.13in 0.22in}
.ac-ic{width:0.48in;height:0.48in;border-radius:50%;background:rgba(255,255,255,.22);display:flex;align-items:center;justify-content:center;flex:0 0 auto}
.ac-ttl{flex:1}.ac-cat{font-size:7.4pt;letter-spacing:.16em;text-transform:uppercase;font-weight:800;opacity:.9}.ac-n{font-family:var(--head);font-size:20pt;font-weight:600;line-height:1.08}
.ac-no{font-family:var(--head);font-size:24pt;font-weight:600;opacity:.55}
.ac-chips{display:flex;gap:8px;padding:0.1in 0.22in 0;flex-wrap:wrap}.chip{background:color-mix(in srgb,var(--c) 11%,white);color:var(--ink);border-radius:20px;padding:4px 10px;font-size:8.4pt;display:flex;align-items:center;gap:4px}
.chip b{color:var(--c);font-size:7pt;letter-spacing:.1em;text-transform:uppercase}.paws{color:var(--c);display:inline-flex;gap:1px}
.ac-eq{padding:0.08in 0.22in 0;font-size:9.8pt}.ac-eq b{color:var(--c)}
.ac-g{display:grid;grid-template-columns:1.6fr 1fr;gap:0.2in;padding:0.1in 0.22in;font-size:10.6pt;line-height:1.45}
.ac-g ol{margin-left:18px}.ac-g li{margin-bottom:5px}.ac-g li::marker{color:var(--c);font-weight:800}
.ac-l{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;font-weight:800;color:var(--c);margin-bottom:4px}
.ac-side{display:flex;flex-direction:column;gap:8px}.ac-box{background:color-mix(in srgb,var(--c) 8%,white);border-radius:12px;padding:9px 11px;font-size:9.8pt}
.ac-notes{flex:1;margin:0 0.22in 0.08in;min-height:0.3in;background-image:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.3in + 1px)}
.ac-safe{margin:0 0.22in;border-left:3px solid var(--c);background:#FFF6EE;padding:7px 10px;font-size:9.4pt;border-radius:0 8px 8px 0}.ac-safe b{color:#B5422B;font-size:7pt;letter-spacing:.12em;text-transform:uppercase;margin-right:6px}
.bl-r{display:flex;gap:10px;align-items:flex-end;margin-bottom:10px;font-size:9.5pt}.bl-r b{color:var(--c);white-space:nowrap}.bl-r span{flex:1;border-bottom:1px solid var(--line);height:1.1em}
.ac-f{display:flex;justify-content:space-between;padding:0.07in 0.22in 0.1in;font-size:8pt;color:var(--muted)}
.catdv{flex:1;border-radius:24px;overflow:hidden;display:flex;flex-direction:column;background:var(--c)}
.catdv .ph{flex:1.3;background-size:cover;background-position:center}.catdv .tx{padding:0.4in 0.5in;color:#fff}
.catdv .k{font-size:9pt;letter-spacing:.24em;text-transform:uppercase;font-weight:800;opacity:.85}.catdv h2{font-family:var(--head);font-size:38pt;line-height:1;margin:8px 0 10px;font-weight:600}
.catdv .ls{columns:2;font-size:9.5pt;line-height:1.6}'''

CHAL_CSS = '''.chal{flex:1;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(6,1fr);gap:6px}
.chd{border:1.5px solid var(--c);border-top:6px solid var(--c);border-radius:10px;padding:6px 8px;position:relative;display:flex;flex-direction:column;gap:3px}
.chn{font-family:var(--head);font-weight:600;color:var(--c);font-size:11pt}.cht{font-size:7.8pt;line-height:1.25}.chd .cb{position:absolute;right:7px;bottom:7px}'''


def cat_divider(cname, key, items):
    from engine.core import photo_path
    start = next(c['n'] for c in ACTS if c['key'] == key)
    ls = ''.join(f'<div>{start + i:02d} · {esc(a[0])}</div>' for i, a in enumerate(items))
    return (f'<div class="catdv" style="--c:{CC[key]}"><div class="ph" style="background-image:url(\'file://{photo_path(PHOTO[key])}\')"></div>'
            f'<div class="tx"><div class="k">{len(items)} activities</div><h2>{icon(key, 38)} {esc(cname)}</h2><div class="ls">{ls}</div></div></div>')


def rng(key):
    s = next(x['n'] for x in ACTS if x['key'] == key)
    return s, s + sum(1 for x in ACTS if x['key'] == key) - 1


def deck_doc():
    th = Theme(**{**T.__dict__, 'extra_css': CARD_CSS})
    d = Doc(P.info, '80 Indoor Cat Enrichment Activity Cards', th, short='Indoor Cat Enrichment Kit')
    d.cover('80 Indoor Cat *Enrichment* Cards', 'Hunting, scent, puzzles, play, climbing and calm — six colour-coded categories, two cards per page, every one checked for cat-safe materials.',
            photo='cat5', style='split', kicker='The Indoor Cat Enrichment Kit', badge='80 activities', note='Hunt · Scent · Puzzles · Play · Climb · Calm')
    d.page('How to use the cards', [
        Steps([('Print', 'Print on card stock or heavy paper at 100% scale. Two cards per page — cut along the dashed line.'), ('Pick by colour', 'Each category has its own colour and icon. Mix categories through the week.'),
               ('Check supervision', 'Every card says whether you need to stay with your cat: Always, Recommended, or Not required once set up.'), ('Watch your cat', 'Follow your cat\'s lead — stop if they seem stressed, and try something easier.'),
               ('Record', 'Write the date and your cat\'s star rating on the card and in the completion log.')]),
        KV([[f'<span style="color:{CC[k]};font-weight:800">{icon(k, 14, CC[k])} {esc(c)}</span>', f'{len(it)} activities · cards {rng(k)[0]:02d}–{rng(k)[1]:02d}'] for c, k, it in CATS],
           head=['Category', 'Cards'], widths=[2, 2]),
        Callout('Put wand toys, strings, ribbons, elastic bands and hair ties away after every session — they can be swallowed and cause serious harm. Check every plant in your home is non-toxic to cats (all true lilies and day lilies are extremely dangerous). Ask your vet before increasing activity for kittens, seniors or cats with health conditions.', 'Safety first'),
    ], kicker='Activity cards')
    for cname, key, items in CATS:
        d.custom(cat_divider(cname, key, items), cls='nofoot')
        cs = [c for c in ACTS if c['key'] == key]
        for c in cs:
            def dx(w, c=c):
                name, diff, mins, sup, mats, steps, tip, safety = c['a']
                w.heading(f'{c["n"]:02d} · {name}  ({c["cat"]})', 2)
                w.para(f'Difficulty: {DIFF[diff]}   Time: {mins} min   Supervision: {sup}', bold=True)
                w.para(f'Materials: {mats}')
                for k, s in enumerate(steps):
                    w.para(f'{k + 1}. {s}')
                w.para('Tip: ' + tip)
                w.para('Safety: ' + safety, italic=True)
            c['docx'] = dx
        if len(cs) % 2:
            cs = cs + [dict(blank=True, key=key, cat=cname, docx=lambda w, cname=cname: (w.heading(f'Create your own activity ({cname})', 2), [w.para(l + ': ________________________') for l in ['Activity name', 'Difficulty', 'Time', 'Materials', 'Steps', 'Safety']]))]
        d.cards(cs, deck_card, per=2)
    return d


def challenge_plan():
    random.seed(8)
    by = {k: [c for c in ACTS if c['key'] == k] for _, k, _ in CATS}
    order = ['hunt', 'scent', 'puzzle', 'interactive', 'climb', 'calm']
    plan = []
    for day in range(30):
        key = order[day % 6]
        lvl = 1 if day < 10 else 2 if day < 20 else 3
        pool = [c for c in by[key] if c['a'][1] <= lvl and c not in plan] or [c for c in by[key] if c not in plan]
        plan.append(random.choice(pool))
    return plan


def manual_doc():
    d = Doc(P.info, 'Guidebook & Tracking Sheets', T, short='Indoor Cat Enrichment Kit — Guidebook')
    d.cover('Indoor Cat *Enrichment* Guidebook', 'How to build a richer indoor life for your cat — with a daily play planner, weekly calendar, eight trackers and a 30-day challenge.',
            photo='cat1', style='split', kicker='The Indoor Cat Enrichment Kit')
    d.page('Welcome to your enrichment kit', [
        Lead('Indoor cats can live long, safe lives — and enrichment helps make those lives interesting. It gives cats outlets for hunting, exploring, climbing, scratching and resting the way they naturally want to.'),
        Prose('This kit gives you 80 different activities, sorted into six categories, plus the planners and trackers to turn them into a routine. Most activities use simple household items or common cat toys.'),
        Steps([('Read the guidebook', 'Especially the safety, materials and body-language pages.'), ('Check your home', 'Work through the environmental enrichment checklist.'), ('Find favourites', 'Try one card from each category and fill in the preference tracker.'),
               ('Plan', 'Use the daily play planner and weekly calendar.'), ('Track & challenge', 'Log activities, rotate toys and try the 30-day challenge.')], cols=1),
    ], kicker='Introduction')
    d.toc()
    d.divider('Understanding Enrichment', 'What indoor cats need, and how to provide it safely.', photo='cat8')
    d.page('What indoor cats need', [
        Prose('Cats are both predators and prey animals. A comfortable indoor home usually gives them these things:'),
        *[Box(t, [Prose(b)], tone='soft') for t, b in [
            ('A safe place to retreat', 'Hiding spots and high perches where your cat can rest undisturbed.'),
            ('Separate key resources', 'Food, water, litter trays, scratching posts, play areas and resting places spread around the home — not all in one spot, and enough for every cat.'),
            ('Chances to play and "hunt"', 'Regular, short play sessions that let your cat stalk, chase, pounce and catch.'),
            ('Positive, predictable contact', 'Interaction on your cat\'s terms — let them choose when to approach and when to leave.'),
            ('Respect for their sense of smell', 'Cats rely on scent. Avoid strong air fresheners and give them safe new smells to explore.')]],
    ])
    d.page('Six kinds of enrichment', [
        *[Box(f'{c}', [Prose(t)], tone='soft') for c, t in [
            ('Hunting & chasing', 'Wand toys and chase games let your cat complete the hunt sequence: stalk, chase, pounce, catch.'),
            ('Scent & exploration', 'New smells, boxes, textures and spaces satisfy curiosity.'),
            ('Puzzles & problem solving', 'Food puzzles slow eating and make your cat think — start easy.'),
            ('Interactive play', 'Training and games with you build trust and confidence.'),
            ('Climbing & environment', 'Vertical space, perches and scratchers make your home more cat-friendly.'),
            ('Calm & independent', 'Window watching, cosy hideaways and solo toys for quiet times.')]],
    ])
    d.page('Reading your cat\'s body language', [
        Prose('Every cat is different, but these general signs can help you judge how an activity is going. If you are unsure, end calmly and try something gentler.'),
        Cols([Box('Usually relaxed & engaged', [Checklist(['Tail up or held loosely', 'Ears forward, eyes soft or slow-blinking', 'Approaches the activity on their own', 'Stalking crouch with a wiggle before pouncing', 'Returns for more', 'Grooms or rests calmly afterwards'], compact=True)], tone='soft')],
             [Box('May be stressed or overstimulated', [Checklist(['Tail lashing or thumping', 'Ears flattened sideways or back', 'Dilated pupils with a tense body', 'Skin rippling along the back', 'Hissing, growling or swatting', 'Hiding or leaving the room'], compact=True)], tone='accent')]),
        Callout('Sudden changes in behaviour, appetite, litter-tray habits or activity can be a sign of illness. Contact your vet.', 'When to ask your vet'),
    ])
    d.page('Safe & unsafe materials', [
        Cols([Box('Generally safe with supervision', [Checklist(['Plain cardboard boxes and tubes (tape, staples and labels removed)', 'Plain paper bags with handles cut off', 'Plain, uncoated paper', 'Fleece and cotton fabric without loose threads', 'Ping-pong balls (replace if cracked)', 'Toys too large to swallow, in good condition', 'Cat grass grown for cats', 'Catnip and silvervine sold for cats'], compact=True)], tone='soft')],
             [Box('Avoid', [Checklist(['String, yarn, ribbon, thread, tinsel, elastic bands and hair ties left out', 'Plastic bags, cling film and packing material', 'Small parts: bells, googly eyes, buttons, sequins', 'Toys with damaged seams or exposed stuffing', 'Essential oils and diffusers', 'Laser pointers shone near eyes', 'Anything with a loop that can catch a head or paw'], compact=True)], tone='accent')]),
        Box('Plants', [Prose('Many common plants are toxic to cats. **All true lilies (Lilium) and day lilies (Hemerocallis) are extremely dangerous — even a small amount of pollen or vase water.** Others to keep away include sago palm, tulip and daffodil bulbs, dieffenbachia, pothos, philodendron and azalea. This is not a complete list: check every plant against a reputable toxic-plant database (for example the ASPCA\'s) before bringing it home, and contact your vet immediately if you think your cat has eaten something harmful.')], tone='line'),
    ])
    d.page('Choosing activities & difficulty', [
        Table([('Level', 0.8), ('Paws', 0.6), ('Best for', 2.2), ('Signs it\'s right', 2.2)], rows=0, first_col_bold=True, rowh='0.55in',
              data=[['Easy', '●○○', 'New activities, kittens, seniors, shy cats', 'Your cat succeeds quickly and stays interested'], ['Medium', '●●○', 'Confident cats who know the basics', 'Some thinking or effort, success within a minute or two'],
                    ['Challenging', '●●●', 'Experienced, active cats', 'Real problem solving or physical effort, with breaks']]),
        Table([('Supervision', 1.4), ('What it means', 4)], rows=0, first_col_bold=True, rowh='0.45in',
              data=[['Always', 'Stay with your cat the whole time and put the materials away afterwards.'], ['Recommended', 'Stay nearby and check in. Remove anything that is being chewed or shredded.'],
                    ['Not required once set up', 'Safe for independent use once installed or checked — inspect regularly for damage.']]),
        Callout('Short, frequent sessions (5–15 minutes, a few times a day) suit most cats better than one long session. End on a successful "catch".', 'Rule of thumb'),
    ])
    d.page('A sample day of enrichment', [
        Table([('Time', 1), ('Activity', 2.4), ('Category', 1.6)], rows=0, first_col_bold=True, rowh='0.42in',
              data=[['Morning', 'Treat ball breakfast (part of daily food)', 'Puzzles'], ['Mid-morning', 'Window perch & bird watching', 'Calm'], ['Lunchtime', 'Paper bag station', 'Scent'],
                    ['Afternoon', 'Solo toy basket (rotated)', 'Calm'], ['Early evening', 'Bird flight wand play', 'Hunting'], ['Dinner', 'Hunt–catch–eat routine', 'Hunting'], ['Night', 'Evening wind-down', 'Calm']]),
        Box('Making time', [Checklist(['Attach play to fixed moments — before meals, after work, before bed', 'Keep wand toys somewhere you will see them (but out of the cat\'s reach)', 'Share play sessions between family members', 'Two 10-minute sessions are better than none'], compact=True)], tone='soft'),
    ])
    d.divider('Plan & Track', 'Eight trackers to build a routine and learn what your cat loves.', photo='cat11')
    for i in range(2):
        d.page('Daily play routine planner', [
            Fields(['Date', 'Cat\'s name', 'Energy today (1–5)'], cols=3),
            Table([('Time', 0.8), ('Activity (card no.)', 2), ('Minutes', 0.6), ('Done', 0.5), ('How it went', 2)], rows=0, check_cols={3}, fill=True, first_col_bold=True,
                  data=[[t, '', '', '', ''] for t in ['Morning', 'Mid-morning', 'Midday', 'Afternoon', 'Early evening', 'Evening', 'Before bed']]),
            Lines(3, 'Notes for tomorrow'),
        ])
    d.page('Weekly enrichment calendar', [
        Fields(['Week of', 'Focus this week'], cols=2),
        Table([('Day', 0.6), ('Hunting / play', 1.4), ('Scent / puzzle', 1.4), ('Climb / environment', 1.4), ('Calm', 1.2)], rows=0, first_col_bold=True, fill=True,
              data=[[d_, '', '', '', ''] for d_ in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']]),
    ])
    d.page('Weekly enrichment calendar', [
        Fields(['Week of', 'Focus this week'], cols=2),
        Table([('Day', 0.6), ('Hunting / play', 1.4), ('Scent / puzzle', 1.4), ('Climb / environment', 1.4), ('Calm', 1.2)], rows=0, first_col_bold=True, fill=True,
              data=[[d_, '', '', '', ''] for d_ in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']]),
    ])
    d.page('Cat preference tracker', [
        Fields(['Cat\'s name', 'Age', 'Personality in three words'], cols=3),
        Table([('Category', 1.6), ('Tried (card nos.)', 1.4), ('Interest 1–5', 0.8), ('Favourite', 1.4), ('Not for us', 1.4)], rows=0, first_col_bold=True, rowh='0.42in', data=[[c, '', '', '', ''] for c, _, _ in CATS]),
        Cols(*[[Table([(g, 2), ('1–5', 0.5)], rows=0, data=[[x_, ''] for x_ in its], rowh='0.3in')] for g, its in
               [('Toy types', ['Feathers', 'Furry mice', 'Crinkle toys', 'Balls', 'Kickers', 'Wand toys', '']), ('Movement styles', ['Fast & darting', 'Slow & sneaky', 'Flying (bird-like)', 'Hiding & peeking', 'On the floor', 'In the air', ''])]]),
        Cols([Lines(3, 'Favourite resting spots')], [Lines(3, 'Favourite treats')]),
    ])
    d.page('Toy rotation tracker', [
        Prose('Rotating toys keeps them interesting. Keep 3–5 toys out and store the rest; swap every few days and note what gets the most attention.'),
        Table([('Toy', 1.6), ('Out on', 0.8), ('Put away', 0.8), ('Interest 1–5', 0.8), ('Condition OK?', 0.8), ('Notes', 1.6)], rows=20, fill=True),
        Callout('Throw away any toy with loose parts, frayed string or exposed stuffing.', 'Check every swap'),
    ])
    env = [('Safe spaces', ['A hiding place in each main room the cat uses', 'At least one high perch or shelf', 'A quiet resting area away from noise', 'Escape routes in multi-pet homes']),
           ('Resources', ['Food and water away from the litter tray', 'Water in more than one place', 'Enough litter trays (one per cat + one)', 'Resources spread out in multi-cat homes']),
           ('Scratching & climbing', ['A tall, sturdy vertical scratching post', 'A horizontal scratcher', 'A stable cat tree or shelves', 'Scratchers near sleeping spots and doorways']),
           ('Stimulation', ['A window view or window perch', 'A selection of rotated toys', 'Food puzzles or treat balls', 'Daily interactive play']),
           ('Safety', ['Windows & balconies closed or screened', 'No toxic plants (check all of them)', 'Cords, strings and hair ties out of reach', 'Cleaning products and medicines locked away', 'Washing machine and dryer checked before use'])]
    d.page('Environmental enrichment checklist', [
        Prose('Walk around your home and tick what you already have. Plan improvements for anything missing.'),
        Cols(*[[Table([(g, 2.6), ('✓', 0.35)], rows=0, data=[[x_, ''] for x_ in its], check_cols={1}, rowh='0.33in') for g, its in env[k::2]] for k in (0, 1)]),
        Lines(3, 'Improvements to make'),
    ])
    for i in range(2):
        d.page(f'Activity completion log ({i + 1}/2)', [
            Table([('Date', 0.7), ('Card no.', 0.6), ('Activity', 1.9), ('Minutes', 0.6), ('Rating 1–5', 0.7), ('Notes', 2)], rows=22, fill=True),
        ])
    for i in range(2):
        d.page(f'Behaviour observation journal ({i + 1}/2)', [
            Prose('Note anything you notice — play style, energy, appetite, sleep, mood, or new behaviours. Patterns help you plan, and the notes are useful to share with your vet.'),
            Table([('Date', 0.7), ('What I observed', 2.6), ('Before / after what?', 1.4), ('Mood 1–5', 0.6)], rows=12, fill=True),
        ])
    plan = challenge_plan()
    d.page('30-day indoor enrichment challenge', [
        Prose('One new activity a day for 30 days. Days 1–10 are easy, 11–20 add medium activities and 21–30 include challenging ones. Swap any day for another card of the same colour.'),
        Raw('<div class="chal">' + ''.join(f'<div class="chd" style="--c:{CC[c["key"]]}"><div class="chn">Day {i + 1}</div><div class="cht">{c["n"]:02d} · {esc(c["a"][0])}</div><span class="cb" data-field="check"></span></div>' for i, c in enumerate(plan)) + '</div>'),
    ])
    d.page('30-day challenge log', [
        Table([('Day', 0.5), ('Activity', 1.9), ('Done', 0.5), ('Rating 1–5', 0.7), ('What I noticed', 2.5)], rows=0, check_cols={2}, fill=True, small=True,
              data=[[str(i + 1), f'{c["n"]:02d} {c["a"][0]}', '', '', ''] for i, c in enumerate(plan)]),
    ])
    for i, chunk in enumerate([ACTS[k:k + 20] for k in range(0, 80, 20)]):
        d.page(f'Activity index ({i + 1}/4)', [
            KV([[f'<span style="color:{CC[c["key"]]};font-weight:800">{c["n"]:02d}</span>', esc(c['a'][0]), esc(c['cat']), DIFF[c['a'][1]], f'{esc(c["a"][2])} min', esc(c['a'][3])] for c in chunk],
               head=['No.', 'Activity', 'Category', 'Level', 'Time', 'Supervision'], widths=[0.4, 1.8, 1.5, 0.7, 0.6, 1.1], small=True),
        ], kicker='Index')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


SAMPLE_ROWS = []


def spreadsheet(sample, path):
    today = dt.date.today()
    x = XL(accent='#C8553D', soft='#F6ECE4', ink='#2A2833', accent2='#2F8F8B')
    x.instructions('Indoor Cat Enrichment Tracker', 'All 80 activities in a filterable library, an activity log, a toy rotation list and a dashboard.', [
        ('Start here', ['1. Library: filter by category, difficulty or supervision to choose activities.', '2. Log: enter the date and card number — the activity name and category fill in automatically. Add minutes and a rating (1–5).',
                        '3. Toys: list your toys with the date they went out and were put away — days out are calculated.', '4. Dashboard: sessions, activities tried, average rating, minutes and ratings by category.']),
        ('Tip', ['Use the Library filter arrows to find, for example, all Easy activities that do not need supervision once set up.'])])
    L = x.sheet('Library', 'Activity Library (80)', 'Use the filter arrows to choose activities.', widths=[7, 9, 30, 26, 12, 10, 24, 50])
    x.headers(L, 4, ['No.', 'Code', 'Activity', 'Category', 'Difficulty', 'Minutes', 'Supervision', 'Materials'])
    for i, c in enumerate(ACTS):
        a = c['a']
        x.put(L, 5 + i, 1, [[c['n'], c['code'], a[0], c['cat'], DIFF[a[1]], a[2], a[3], a[4]]])
    x.grid(L, 5, 84, 1, 8)
    L.auto_filter.ref = 'A4:H84'; L.freeze_panes = 'A5'
    for c, k, _ in CATS:
        x.cf(L, 'D5:D84', f'D5="{c}"', 'FFFFFF', CC[k].lstrip('#'), bold=True)
    G = x.sheet('Log', 'Activity Log', 'Enter the card number — name and category fill in automatically.', widths=[14, 9, 30, 26, 10, 12, 36])
    x.headers(G, 4, ['Date', 'Card no.', 'Activity', 'Category', 'Minutes', 'Rating 1-5', 'Notes'])
    NG = 500
    if sample:
        random.seed(18)
        rows = []
        for k in range(26):
            no = random.choice([1, 2, 3, 6, 16, 20, 31, 34, 35, 46, 49, 61, 63, 71, 73, 1, 3, 31])
            rows.append([today - dt.timedelta(days=26 - k), no, random.choice([5, 10, 15]), random.choice([3, 4, 4, 5, 5])])
        for r_, row in enumerate(rows):
            G.cell(row=5 + r_, column=1, value=row[0]); G.cell(row=5 + r_, column=2, value=row[1]); G.cell(row=5 + r_, column=5, value=row[2]); G.cell(row=5 + r_, column=6, value=row[3])
        SAMPLE_ROWS[:] = rows
    for r in range(5, 5 + NG):
        G.cell(row=r, column=3, value=f'=IF(B{r}="","",IFERROR(INDEX(Library!$C$5:$C$84,MATCH(B{r},Library!$A$5:$A$84,0)),"Check no."))')
        G.cell(row=r, column=4, value=f'=IF(B{r}="","",IFERROR(INDEX(Library!$D$5:$D$84,MATCH(B{r},Library!$A$5:$A$84,0)),""))')
    x.grid(G, 5, 4 + NG, 1, 7, inputs={1, 2, 5, 6, 7}, fmt={1: 'dd mmm yyyy'})
    x.dv_date(G, f'A5:A{4+NG}'); x.dv_num(G, f'B5:B{4+NG}', 1, 80); x.dv_list(G, f'F5:F{4+NG}', ['1', '2', '3', '4', '5'])
    G.freeze_panes = 'A5'
    Y = x.sheet('Toys', 'Toy Rotation', 'Days out is calculated. Leave "Put away" blank while the toy is out.', widths=[28, 14, 14, 10, 12, 12, 30])
    x.headers(Y, 4, ['Toy', 'Out on', 'Put away', 'Days out', 'Interest 1-5', 'Condition', 'Notes'])
    if sample:
        toys = [('Feather wand (stored away)', 20, 13, 5, 'Good'), ('Crinkle ball', 12, None, 4, 'Good'), ('Catnip kicker', 9, None, 5, 'Worn - check'), ('Treat ball', 15, 6, 3, 'Good'), ('Ball track', 6, None, 3, 'Good')]
        for i, (t, o, p, s, cnd) in enumerate(toys):
            r = 5 + i
            Y.cell(row=r, column=1, value=t); Y.cell(row=r, column=2, value=today - dt.timedelta(days=o))
            if p is not None:
                Y.cell(row=r, column=3, value=today - dt.timedelta(days=p))
            Y.cell(row=r, column=5, value=s); Y.cell(row=r, column=6, value=cnd)
    for r in range(5, 105):
        Y.cell(row=r, column=4, value=f'=IF(B{r}="","",IF(C{r}="",TODAY(),C{r})-B{r})')
    x.grid(Y, 5, 104, 1, 7, inputs={1, 2, 3, 5, 6, 7}, fmt={2: 'dd mmm yyyy', 3: 'dd mmm yyyy', 4: '0'})
    x.dv_date(Y, 'B5:C104'); x.dv_list(Y, 'E5:E104', ['1', '2', '3', '4', '5']); x.dv_list(Y, 'F5:F104', ['Good', 'Worn - check', 'Replace'])
    x.cf(Y, 'F5:F104', 'F5="Replace"', 'FDE2DC', 'B5422B', bold=True)
    D = x.sheet('Dashboard', 'Enrichment Dashboard', widths=[30, 12, 4, 22, 12, 4, 22, 12])
    x.kpi(D, 4, 1, 'SESSIONS LOGGED', f'=COUNT(Log!B5:B{4+NG})', '0')
    x.kpi(D, 4, 4, 'DIFFERENT ACTIVITIES TRIED', f'=SUMPRODUCT(--(COUNTIF(Log!B5:B{4+NG},Library!A5:A84)>0))', '0')
    x.kpi(D, 4, 7, 'AVERAGE RATING', f'=IFERROR(AVERAGE(Log!F5:F{4+NG}),0)', '0.0')
    x.kpi(D, 7, 1, 'MINUTES OF PLAY & ENRICHMENT', f'=SUM(Log!E5:E{4+NG})', '0')
    x.kpi(D, 7, 4, 'LAST 7 DAYS', f'=COUNTIFS(Log!A5:A{4+NG},">="&(TODAY()-6))', '0')
    x.kpi(D, 7, 7, 'TOYS CURRENTLY OUT', '=COUNTIFS(Toys!B5:B104,"<>",Toys!C5:C104,"")', '0')
    x.section(D, 'A11', 'By category')
    x.headers(D, 12, ['Category', 'Sessions', '', 'Avg rating'], fill='2F8F8B')
    for i, (c, k, _) in enumerate(CATS):
        r = 13 + i
        D.cell(row=r, column=1, value=c)
        D.cell(row=r, column=2, value=f'=COUNTIF(Log!$D$5:$D${4+NG},A{r})')
        D.cell(row=r, column=4, value=f'=IFERROR(AVERAGEIF(Log!$D$5:$D${4+NG},A{r},Log!$F$5:$F${4+NG}),0)')
    x.grid(D, 13, 18, 1, 4, fmt={4: '0.0'})
    x.chart(D, 'bar', 'F11', Reference(D, min_col=2, min_row=12, max_row=18), Reference(D, min_col=1, min_row=13, max_row=18), 'Sessions by category', w=14, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Indoor Cat Enrichment Kit', price='$12', tagline='80 cat-safe enrichment activities on printable cards, plus a guidebook and eight trackers for a happier indoor cat.',
    cover_text='THE INDOOR CAT ENRICHMENT KIT — 80 activity cards · Guidebook · 8 trackers · 30-day challenge',
    description="""Indoor cats are safe from traffic, but they still need to hunt, explore, climb and play. **The Indoor Cat Enrichment Kit** gives you 80 different activities, plus a routine to make them happen.

The activities come in six colour-coded categories: **15 hunting and chasing games**, **15 scent and exploration ideas**, **15 puzzles and problem-solving challenges**, **15 interactive play and training games**, **10 climbing and environment ideas** and **10 calm and independent activities**.

Every card lists the **materials**, **difficulty**, **estimated time**, **supervision level** (Always, Recommended, or Not required once set up), clear **instructions**, a practical tip and **safety notes**. Every activity uses cat-safe materials. The guidebook explains which strings, small parts and plants to keep away from cats.

The **Guidebook** covers what indoor cats need, the six kinds of enrichment, reading body language, safe and unsafe materials (including toxic plants), choosing difficulty and a sample day. It includes all eight trackers: **daily play routine planner**, **weekly enrichment calendar**, **cat preference tracker**, **toy rotation tracker**, **environmental enrichment checklist**, **activity completion log**, **behaviour observation journal** and a **30-day indoor enrichment challenge**.

The **Indoor Cat Enrichment Tracker** spreadsheet holds a filterable library of all 80 activities, an activity log, a toy rotation sheet and a dashboard.""",
    customer='Owners of indoor cats — especially flat and apartment dwellers, new cat owners, people with bored or high-energy cats, and anyone wanting more variety in their cat\'s day.',
    benefits=['80 genuinely different activities', 'Clear supervision level on every card', 'Cat-safe materials — no strings, toxic plants or hazardous toys', 'Ideas using household items', 'Find your cat\'s favourite play style', 'Build a simple daily play routine',
              'Keep toys interesting with rotation', 'Audit your home with the environment checklist', 'Spot patterns with the behaviour journal', 'A fun 30-day challenge to get started'],
    included=['80 printable activity cards (US Letter + A4, 2 per page)', '6 colour-coded category dividers', 'Guidebook: what indoor cats need', 'Six kinds of enrichment', 'Body-language guide', 'Safe & unsafe materials + toxic plants', 'Choosing difficulty & supervision', 'Sample day',
              'Daily play routine planner', 'Weekly enrichment calendar', 'Cat preference tracker', 'Toy rotation tracker', 'Environmental enrichment checklist', 'Activity completion log', 'Behaviour observation journal', '30-day indoor enrichment challenge + log', 'Activity index',
              'Editable DOCX of cards and guidebook', 'Enrichment Tracker spreadsheet (blank + sample)', 'Quick-Start Guide'],
    how=['Read the safety and materials pages.', 'Work through the environment checklist.', 'Try one card from each colour and fill in the preference tracker.', 'Plan play with the daily planner and weekly calendar.', 'Log, rotate toys and take the 30-day challenge.'],
    faq=[('Do I need to buy lots of toys?', 'No. Many activities use boxes, paper bags, tubes and egg boxes. A wand toy and a treat ball cover many of the rest.'), ('Is it suitable for kittens and senior cats?', 'Many activities are. Easy activities and the supervision guidance help, and the guidebook suggests asking your vet before increasing activity for seniors or cats with health conditions.'),
         ('Are the activities safe?', 'Each card has safety notes and a supervision level, and the guidebook covers materials and plants to avoid. Always supervise as indicated.'), ('Can I edit the cards?', 'Yes — editable DOCX files are included.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['80 Indoor Cat Enrichment Ideas', 'Indoor Cat Activity Cards & Trackers', 'Bored Cat Boredom Buster Kit', 'Cat Play & Enrichment Planner', 'Happy Indoor Cat Activity System'],
    keywords=['indoor cat enrichment', 'cat enrichment ideas', 'diy cat toys', 'cat play ideas', 'bored cat activities', 'cat puzzle feeder diy', 'cat toy rotation', 'apartment cat ideas', 'cat enrichment printable', 'happy indoor cat'],
    pins=['80 indoor cat enrichment ideas', '15 hunting games for indoor cats', 'DIY cat puzzles from cardboard', 'Cat-safe vs unsafe toys: what to know', 'How to rotate your cat\'s toys', '30-day indoor cat enrichment challenge',
          'Is your cat bored? Signs to watch for', 'The hunt–catch–eat play routine', 'Make your home more cat-friendly: checklist', 'Calm activities for anxious cats'],
    carousels=['6 kinds of enrichment, one per slide', '5 DIY puzzles from household items', 'Safe vs unsafe materials', 'Hunt–catch–eat in 4 steps', 'Inside the kit'],
    ads=['Cat pouncing on wand: "80 ways to beat indoor boredom."', 'Fan of colour cards: "Pick a colour. Play."', 'Cat at window: "Indoor life, made interesting."', 'Checklist close-up: "Is your home cat-friendly?"', 'Toy rotation tracker: "Same toys, new excitement."'],
    hooks=['Indoor doesn\'t have to mean bored.', 'Your cat wants to hunt — give them a safe way.', 'A cardboard box can be a puzzle.', 'Rotate toys and watch them feel new again.', '80 activities. Every one cat-safe.'],
    upsells=['Ultimate Dog Enrichment Activity Deck (Product 07)', 'Pet Sitter Information Pack (Product 09)', 'Family Emergency Information Binder (Product 05)', 'Bundle: Happy Pet Collection'],
)


def build():
    P.setup()
    dk = deck_doc()
    P.add_doc(dk, 'Cat_Enrichment_Activity_Cards', '80 printable activity cards (2 per page) with category dividers', docx=True, docx_desc='Editable text of all 80 activity cards')
    mn = manual_doc()
    mn.theme = Theme(**{**T.__dict__, 'extra_css': CHAL_CSS})
    P.add_doc(mn, 'Guidebook_and_Tracking_Sheets', 'Guidebook plus 8 trackers: daily planner, weekly calendar, preference, toy rotation, environment checklist, completion log, behaviour journal, 30-day challenge', docx=True, docx_desc='Editable guidebook and trackers')
    qs = quickstart(P, T, 'Welcome! Read the safety and materials pages first, check your home with the environment checklist, then try one card from each colour.',
                    [('Read safety & materials', 'In the Guidebook.'), ('Check your home', 'Environmental enrichment checklist.'), ('Print the cards', 'Card stock, 100% scale, cut in half.'),
                     ('Try one card per colour', 'Note reactions on the preference tracker.'), ('Plan & track', 'Daily planner, weekly calendar, logs and the 30-day challenge.')],
                    [('Cat_Enrichment_Activity_Cards_*.pdf', '80 cards + dividers'), ('Guidebook_and_Tracking_Sheets_*.pdf', 'Guidebook + 8 trackers'), ('*_EDITABLE_*.docx', 'Editable versions'),
                     ('Cat_Enrichment_Tracker_BLANK.xlsx', 'Library, log, toys'), ('Cat_Enrichment_Tracker_SAMPLE.xlsx', 'Filled example')],
                    sheet_steps=[('Library', 'Filter all 80 activities.'), ('Log', 'Date + card number = name and category.'), ('Toys', 'Track toy rotation; days out calculated.'), ('Dashboard', 'Sessions, activities tried, ratings by category.')],
                    tips=['Short sessions, several times a day', 'End play with a real "catch"', 'Put wand toys and strings away after play', 'Check every plant is cat-safe', 'Let your cat choose when to stop'], photo='cat5')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = P.path('SPREADSHEETS', 'Cat_Enrichment_Tracker_BLANK.xlsx'), P.path('SPREADSHEETS', 'Cat_Enrichment_Tracker_SAMPLE.xlsx')
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Cat_Enrichment_Tracker_BLANK.xlsx', 'Enrichment tracker — blank'); P.add_file('SPREADSHEETS/Cat_Enrichment_Tracker_SAMPLE.xlsx', 'Enrichment tracker — sample data')
    distinct = len({r[1] for r in SAMPLE_ROWS}); avg = sum(r[3] for r in SAMPLE_ROWS) / len(SAMPLE_ROWS); mins = sum(r[2] for r in SAMPLE_ROWS)
    last7 = sum(1 for r in SAMPLE_ROWS if r[0] >= dt.date.today() - dt.timedelta(days=6))
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', 26, 'Sessions = 26'), ('Dashboard', 'D5', distinct, f'Distinct activities = {distinct}'), ('Dashboard', 'G5', lambda v: abs(v - avg) < 1e-6, f'Average rating = {avg:.2f}'),
                                    ('Dashboard', 'A8', mins, f'Minutes = {mins}'), ('Dashboard', 'D8', last7, f'Last 7 days = {last7}'), ('Dashboard', 'G8', 3, 'Toys out = 3'), ('Toys', 'D5', 7, 'Days out (put away) = 7'), ('Toys', 'D6', 12, 'Days out (still out) = 12'),
                                    ('Log', 'C5', lambda v: isinstance(v, str) and len(v) > 2, 'Name lookup works'), ('Library', 'C84', 'Evening Wind-Down', 'Library has 80 rows')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank sessions 0'), ('Dashboard', 'D5', 0, 'Blank distinct 0'), ('Dashboard', 'G8', 0, 'Blank toys out 0')]))
    pv = Previews(P, T, ['cat5', 'cat9', 'cat11'], P.path('PDF', 'Cat_Enrichment_Activity_Cards_US_LETTER.pdf'),
                  [2, 4, 12, 13, 22, 31, 39, 40, 46],
                  ['80 activity cards', '6 categories', '8 trackers', '30-day challenge'],
                  ['15 hunting & chasing games', '15 scent & exploration ideas', '15 puzzles', '15 interactive games', '10 climbing & environment ideas', '10 calm activities', 'Materials, time & supervision on every card',
                   'Safety notes on every card', 'Guidebook incl. toxic-plant guidance', 'Daily planner & weekly calendar', 'Preference, toy rotation & behaviour trackers', 'Enrichment Tracker spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Library', max_rows=14, max_cols=7, start_row=4, title='Cat_Enrichment_Tracker.xlsx', col_w=[40, 50, 190, 170, 80, 60, 150]),
                  labels={2: 'How to use', 4: 'Hunting cards', 12: 'Category divider', 13: 'Scent & exploration', 22: 'Puzzle cards', 31: 'Interactive play', 39: 'Climbing divider', 40: 'Climbing cards', 46: 'Calm cards',
                          'use_head': '80 ways to beat indoor boredom', 'use_sub': 'Colour-coded cards with materials, supervision and safety notes on every one.',
                          'files': [('PDF', '80 activity cards — Letter & A4'), ('PDF', 'Guidebook & 8 trackers'), ('DOCX', 'Editable cards & guidebook'), ('XLSX', 'Enrichment Tracker spreadsheet')]})
    pv.build()
    finish(P, '80 cat-safe indoor enrichment activities on printable cards, plus a guidebook, eight trackers, a 30-day challenge and a tracker spreadsheet.',
           '1. Open the Quick-Start Guide.\n2. Read the safety and materials pages in `Guidebook_and_Tracking_Sheets`.\n3. Print `PDF/Cat_Enrichment_Activity_Cards_US_LETTER.pdf` (or A4) on card stock.', SALES, compat=COMPAT,
           extra='Safety: activities are general enrichment ideas, not veterinary advice. Supervise as shown on each card, keep strings and small parts away from cats, check all plants for toxicity and contact your vet with any health concerns.')


if __name__ == '__main__':
    build()
