from products.common import *
import datetime as dt
import random

T = Theme(head='Fredoka', body='Nunito', paper='#FFFDF8', ink='#2E2A27', muted='#7A716A', accent='#E07A4F', accent2='#4F8FBF',
          soft='#FBEFE6', line='#EADFD4', header='center', cb='round', head_weight=600, radius='12px', head_track='0', body_size='9.6pt')
P = Product(6, '06_NEW_PUPPY_30_DAY_KIT', 'The New Puppy First 30 Days Kit',
            'A calm, organised first month with your puppy — routines, potty and crate training, socialisation and progress tracking.', T, '$12', 'Pets')

VET = 'Your veterinarian is your best source of advice on food, vaccinations, parasite treatments and health. This kit helps you record information — it does not replace professional advice.'

CMDS = [
    ('Name recognition', 'Foundation', 'Your puppy looks at you when they hear their name.', 'Small soft treats', ['Say the name once in a happy voice.', 'The moment they look at you, say "yes" and give a treat.', 'Repeat 5–10 times, a few sessions a day.', 'Practise in different rooms, then with mild distractions.'], 'Never use the name to scold — keep it positive.', 'Looks at you 8 out of 10 times indoors'),
    ('Sit', 'Foundation', 'Bottom on the floor until released.', 'Treats', ['Hold a treat at the puppy\'s nose.', 'Slowly move it up and back over the head — the bottom lowers.', 'Say "yes" the moment the bottom touches the floor and reward.', 'Add the word "sit" just before you lure, once the movement is reliable.'], 'Keep sessions to 2–3 minutes.', 'Sits on the word alone, 8 out of 10'),
    ('Down', 'Foundation', 'Lying down calmly.', 'Treats, a mat', ['Start from a sit.', 'Move a treat from the nose straight down to the floor, then slowly forward.', 'Mark and reward when elbows touch the floor.', 'Add the word "down" once the movement is easy.'], 'Practise on a comfortable surface.', 'Lies down on cue in a quiet room'),
    ('Come (recall)', 'Essential', 'Coming to you when called.', 'High-value treats, a helper', ['Crouch down a short distance away and say the name + "come" in a happy voice.', 'Reward generously and gently hold the collar as you treat.', 'Play "puppy ping-pong" between two people.', 'Gradually increase distance, indoors then in a secure garden.'], 'Never call your puppy to something unpleasant.', 'Comes from across a room every time'),
    ('Stay', 'Building', 'Remaining in position until released.', 'Treats', ['Ask for a sit, show a flat hand and say "stay".', 'Wait one second, then mark and reward in position.', 'Release with a word like "free".', 'Build up duration first, then distance, then distractions — one at a time.'], 'Go back to an easier step if your puppy breaks the stay.', 'Holds a stay for 10 seconds with you 2 steps away'),
    ('Wait (doors)', 'Building', 'Pausing at doors and gates.', 'Lead, treats', ['Approach a door with your puppy on lead.', 'Begin to open it; if the puppy moves forward, close it gently.', 'When they pause, open a little more and say "wait".', 'Release with "OK" and walk through together.'], 'Practise at every doorway for safety.', 'Pauses at the front door without reminders'),
    ('Leave it', 'Essential', 'Ignoring something on cue.', 'Two types of treat', ['Show a treat in a closed fist. Let the puppy sniff and lick.', 'When they back off, say "yes" and reward from the OTHER hand.', 'Add "leave it" as they start to look away.', 'Progress to an open hand, then items on the floor (covered by your foot).'], 'Always reward with something better than what they left.', 'Leaves a treat on the floor when asked'),
    ('Drop it', 'Essential', 'Letting go of an item.', 'Toys, treats', ['Play gently with a toy.', 'Hold a treat by the puppy\'s nose and say "drop".', 'When the toy drops, mark, reward, then give the toy back.', 'Practise often so dropping is never a loss.'], 'Avoid chasing your puppy for items — trade instead.', 'Drops a toy on cue for a treat'),
    ('Touch (hand target)', 'Fun', 'Nose-bumping your palm.', 'Treats', ['Present a flat palm close to the puppy\'s nose.', 'When they sniff or bump it, mark and reward.', 'Add the word "touch".', 'Move your hand to different positions — great for recall and moving your puppy.'], 'Keep it a game — short and fun.', 'Touches your hand from 1 metre away'),
    ('Settle on a mat', 'Calm', 'Relaxing on a mat or bed.', 'Mat, calm treats, chew', ['Place the mat down and reward any interaction with it.', 'Reward for standing, then sitting, then lying on the mat.', 'Drop calm rewards between the paws while they stay relaxed.', 'Build duration slowly; give a long-lasting chew.'], 'Practise when your puppy is already a little tired.', 'Settles on the mat for 5 minutes'),
    ('Loose-lead walking', 'Building', 'Walking without pulling.', 'Comfortable harness or collar, lead, treats', ['Start indoors. Reward your puppy for being by your side.', 'Take a step; reward if the lead stays loose.', 'If the lead tightens, stop and wait, or change direction.', 'Move to the garden, then quiet streets once your vet says outings are OK.'], 'Short, positive walks are better than long ones at this age.', 'Walks 10 steps on a loose lead'),
    ('Crate: "bed"', 'Calm', 'Going into the crate happily.', 'Crate, bedding, treats, chew', ['Leave the door open and toss treats inside.', 'Feed meals near, then inside, the crate.', 'Say "bed" as they step in; reward inside.', 'Close the door for a few seconds, then build up gradually while you stay nearby.'], 'Never use the crate as punishment.', 'Walks in on cue and settles with the door closed for 10 minutes'),
    ('Off', 'Manners', 'Four paws on the floor.', 'Treats', ['When your puppy jumps, turn away calmly.', 'The moment four paws are on the floor, mark and reward low.', 'Ask visitors to do the same.', 'Reward sitting to say hello.'], 'Be consistent — everyone in the home should do the same.', 'Greets family without jumping'),
    ('Watch me', 'Focus', 'Eye contact on cue.', 'Treats', ['Hold a treat near your eyes.', 'When your puppy looks at your face, mark and reward.', 'Add "watch me".', 'Increase the time they hold eye contact and practise with distractions.'], 'A useful way to refocus on walks.', 'Holds eye contact for 3 seconds'),
    ('Handling & gentle touch', 'Care', 'Comfortable with being handled.', 'Treats, soft brush', ['Touch an ear briefly, then treat. Repeat with paws, mouth, tail.', 'Keep it very short and stop before your puppy wriggles.', 'Introduce a soft brush and toothbrush the same way.', 'Ask your vet or groomer to show you safe nail and teeth care.'], 'Go slowly — this helps vet visits and grooming for life.', 'Accepts paw and ear handling calmly'),
    ('Potty cue', 'Foundation', 'Toileting on a cue word outside.', 'Treats in your pocket', ['Take your puppy to the same spot at regular times.', 'Quietly say your cue (e.g. "go potty") as they start to go.', 'Reward immediately after they finish — outside, not back indoors.', 'Record times in the potty log to spot patterns.'], 'Accidents happen — clean with an enzyme cleaner and do not scold.', 'Goes on cue at the usual spot'),
]


def cmd_card(c):
    name, lvl, goal, need, steps, tip, ready = c['c']
    st = ''.join(f'<li>{esc(s)}</li>' for s in steps)
    days = ''.join(f'<div class="tc-d"><span>{k+1}</span></div>' for k in range(7))
    return f'''<div class="tc"><div class="tc-h"><div><div class="tc-n">{c["i"]+1:02d}</div><div class="tc-t">{esc(name)}</div></div><div class="tc-lv">{esc(lvl)}</div></div>
<div class="tc-goal"><b>Goal:</b> {esc(goal)} &nbsp; <b>You need:</b> {esc(need)}</div>
<div class="tc-g"><div><div class="tc-l">Steps</div><ol>{st}</ol></div><div><div class="tc-l">Tip</div><div class="tc-tip">{esc(tip)}</div><div class="tc-l" style="margin-top:8px">Ready when</div><div class="tc-tip">{esc(ready)}</div></div></div>
<div class="tc-l" style="margin-top:10px">My notes</div><div class="tc-notes"></div><div class="tc-l" style="margin-top:6px">Practice days</div><div class="tc-ds">{days}</div></div>'''


CARD_CSS = '''.tc{border:2px solid var(--accent);border-radius:18px;padding:0.2in 0.26in;background:#fff;display:flex;flex-direction:column;height:100%}
.tc-h{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:2px dotted var(--line);padding-bottom:6px;margin-bottom:8px}
.tc-n{font-family:var(--head);font-size:11pt;color:var(--accent);font-weight:600}.tc-t{font-family:var(--head);font-size:22pt;font-weight:600;line-height:1.05}
.tc-lv{background:var(--soft);color:var(--accent);font-weight:800;font-size:8pt;letter-spacing:.1em;text-transform:uppercase;padding:5px 10px;border-radius:20px}
.tc-goal{font-size:9pt;margin-bottom:8px}.tc-goal b{color:var(--accent)}
.tc-g{display:grid;grid-template-columns:1.6fr 1fr;gap:0.25in;font-size:10.6pt;line-height:1.45}
.tc-notes{flex:1;margin-top:8px;background-image:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.3in + 1px);min-height:0.6in}
.tc-g ol{margin-left:18px}.tc-g li{margin-bottom:6px}.tc-g li::marker{color:var(--accent);font-weight:800}
.tc-l{font-size:7.2pt;letter-spacing:.16em;text-transform:uppercase;font-weight:800;color:var(--accent2);margin-bottom:4px}
.tc-tip{background:var(--soft);border-radius:10px;padding:7px 9px;font-size:9.4pt}
.tc-ds{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}.tc-d{border:1.5px solid var(--line);border-radius:10px;height:0.36in;font-size:7pt;color:var(--muted);padding:2px 5px}'''


def cards_doc():
    th = Theme(**{**T.__dict__, 'extra_css': CARD_CSS})
    d = Doc(P.info, '16 Puppy Training Cards', th, short='New Puppy Kit — Training Cards')
    d.cover('16 Puppy *Training* Cards', 'Short, positive, step-by-step cards for the first skills every puppy learns. Print, cut and keep them where you train.', photo='puppy2', style='split', kicker='The New Puppy First 30 Days Kit')
    d.page('How to use the training cards', [
        Steps([('One skill at a time', 'Pick one or two cards to practise each day. Start with Name, Sit, Potty cue and Crate.'), ('Keep it short', 'Sessions of 2–5 minutes, several times a day, work best for puppies.'),
               ('Mark and reward', 'Say "yes" (or use a clicker) the instant your puppy does it right, then reward.'), ('Track practice', 'Tick a practice day box on the card each time you train.'),
               ('Move on when ready', 'Each card says what "ready" looks like. Then add distance, duration or distractions.')]),
        Callout('All methods use positive reinforcement. If your puppy seems fearful, unwell or you see aggression, stop and speak to your vet or a qualified, accredited trainer or behaviourist.', 'Important'),
        Heading('All 16 skills'),
        Cols([KV([[f'{i+1:02d}', f'{c[0]} — {c[1]}'] for i, c in enumerate(CMDS[:8])], widths=[0.4, 2], small=True)], [KV([[f'{i+9:02d}', f'{c[0]} — {c[1]}'] for i, c in enumerate(CMDS[8:])], widths=[0.4, 2], small=True)]),
    ], kicker='Training cards')
    cs = [{'i': i, 'c': c} for i, c in enumerate(CMDS)]
    for c in cs:
        name, lvl, goal, need, steps, tip, ready = c['c']
        c['docx'] = (lambda c=c, name=name, lvl=lvl, goal=goal, need=need, steps=steps, tip=tip, ready=ready: (lambda w: (
            w.heading(f'{c["i"]+1:02d} — {name} ({lvl})', 2), w.para(f'Goal: {goal}   You need: {need}'), [w.para(f'{k+1}. {s}') for k, s in enumerate(steps)],
            w.para('Tip: ' + tip, italic=True), w.para('Ready when: ' + ready, bold=True), w.para('Practice days: ☐1 ☐2 ☐3 ☐4 ☐5 ☐6 ☐7'))))()
    d.cards(cs, cmd_card, per=2)
    return d


def workbook():
    d = Doc(P.info, 'New Puppy First 30 Days Workbook', T, short='The New Puppy First 30 Days Kit')
    d.cover('The New Puppy *First 30 Days* Kit', 'Preparation, routines, potty and crate training, socialisation, health records and weekly progress reviews for your puppy\'s first month at home.',
            photo='puppy1', style='split', kicker='Puppy Onboarding Workbook', badge='30-day plan', note='Prepare · First week · Training · Health & care · Progress')
    d.page('How to use this workbook', [
        Lead('The first month shapes your puppy\'s habits for life. This workbook gives you a simple routine and somewhere to record everything — so you can see progress and spot patterns.'),
        Steps([('Before day one', 'Use the preparation, shopping and puppy-proofing checklists.'), ('Week one', 'Follow the adjustment schedule and daily routine. Log potty breaks, meals and sleep.'),
               ('Weeks two to four', 'Train with the command tracker and training cards. Tick off socialisation experiences.'), ('Every week', 'Complete the weekly progress review and update the milestones tracker.'),
               ('Day 30', 'Celebrate with the achievement certificate!')], cols=1),
        Callout(VET, 'Health'),
        Callout('Completed fictional examples (for a puppy called Biscuit) are included at the end so you can see how each log works.', 'Examples', 'example'),
    ], kicker='Introduction')
    d.toc()
    d.page('Meet my puppy', [
        Cols([Box('Puppy profile', [Fields(['Name', 'Breed / mix', 'Date of birth', 'Arrival date', 'Colour & markings', 'Sex', 'Microchip number', 'From (breeder / rescue)'], cols=1)])],
             [Box('First photo', [Raw('<div style="height:2.6in;border:2px dashed var(--line);border-radius:12px;display:flex;align-items:center;justify-content:center;color:var(--muted)">Stick a photo here</div>')])]),
        Fields(['Veterinarian', 'Vet phone', 'Emergency vet', 'Emergency phone', 'Pet insurance', 'Policy no.'], cols=2),
        Lines(3, 'First impressions'),
    ], kicker='Introduction')

    d.divider('Before Day One', 'Get your home, your supplies and your family ready.', photo='puppy3')
    d.page('First-day preparation checklist', [
        Cols([Box('One to two weeks before', [Checklist(['Choose a vet and book a first check-up', 'Decide on house rules as a family (sofa? bedrooms?)', 'Choose a potty spot outside', 'Set up the crate / puppy area', 'Buy essentials (see shopping list)',
                                                         'Ask the breeder/rescue what food and routine they use', 'Arrange time off or help for the first days', 'Check pet insurance options'], compact=True)], tone='soft')],
             [Box('Collection day', [Checklist(['Bring a crate or secure carrier for the journey', 'Bring towels, wipes and a bag for accidents', 'Collect paperwork: health, vaccination and microchip records', 'Ask for a blanket that smells of mum and littermates',
                                               'Note the feeding times and food used', 'Plan a calm, quiet first evening', 'Take your puppy to the potty spot as soon as you arrive', 'Keep visitors to a minimum for the first days'], compact=True)], tone='soft')]),
        Table([('Family member', 1.4), ('Responsibility (feeding, potty, training, walks)', 3.4)], rows=5, title='Who does what', fill=True),
    ])
    d.page('Puppy essentials shopping list', [
        Cols(*[[Table([(g, 2.6), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in its], check_cols={1}, rowh='0.3in')] for g, its in
               [('Home & sleep', ['Crate or puppy pen', 'Comfortable bed + washable blankets', 'Water bowl + food bowl', 'Baby gates', 'Enzyme cleaner for accidents', 'Puppy pads (optional)', 'Poo bags', 'Towels']),
                ('Food & treats', ['Food recommended by your vet / breeder', 'Small, soft training treats', 'Treat pouch', 'Food storage container', 'Puzzle feeder or lick mat', 'Safe chews (ask your vet)'])]]),
        Cols(*[[Table([(g, 2.6), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in its], check_cols={1}, rowh='0.3in')] for g, its in
               [('Walking & ID', ['Collar with ID tag', 'Harness (well fitted)', 'Lead (1.2–2 m)', 'Long line for recall practice', 'Car restraint / crate']),
                ('Care & play', ['Soft brush / comb', 'Puppy toothbrush & dog toothpaste', 'Puppy-safe toys (various textures)', 'Tug toy', 'Snuffle mat'])]]),
        Fields(['Budget', 'Spent'], cols=2),
    ])
    d.page('Home puppy-proofing checklist', [
        Prose('Get down to puppy height and look around each room. Anything chewable, swallowable or dangerous should be moved or blocked.'),
        Cols(*[[Box(r, [Checklist(its, compact=True)], tone='soft')] for r, its in
               [('Living areas', ['Cables tidied or covered', 'Small objects off the floor', 'Houseplants moved out of reach (check which are toxic)', 'Shoes, bags and remotes put away', 'Baby gates on stairs']),
                ('Kitchen & bathroom', ['Bins with secure lids', 'Cleaning products in closed cupboards', 'Medicines locked away', 'Food kept off low surfaces', 'Toilet lids down'])]]),
        Cols(*[[Box(r, [Checklist(its, compact=True)], tone='soft')] for r, its in
               [('Garden & outside', ['Fences and gates checked for gaps', 'Garden chemicals and slug pellets removed', 'Ponds and pools covered or fenced', 'Toxic plants identified (ask your vet)', 'Sharp tools stored']),
                ('Bedrooms & laundry', ['Socks and laundry off the floor', 'Hair ties, jewellery and coins put away', 'Washing machine & dryer doors closed', 'Chargers unplugged', 'Children\'s small toys tidied'])]]),
    ])

    d.divider('The First Week', 'Routine, feeding, potty breaks and sleep — recorded every day.', photo='puppy4')
    d.page('First-week adjustment schedule', [
        Prose('Keep the first week calm and predictable. Short sessions, lots of sleep and plenty of potty breaks.'),
        Table([('Day', 0.6), ('Focus', 1.6), ('Ideas', 3), ('Done', 0.5)], rows=0, first_col_bold=True, check_cols={3}, fill=True,
              data=[['1', 'Arrive & explore', 'Quiet arrival, potty spot first, explore one room, early night near you', ''], ['2', 'Routine', 'Same times for meals, potty breaks and naps; introduce the crate with the door open', ''],
                    ['3', 'Name & handling', 'Name game, gentle handling for a treat, short play sessions', ''], ['4', 'Crate comfort', 'Meals near or in the crate, short door-closed periods while you are close', ''],
                    ['5', 'New sounds', 'Household sounds at low volume, visitors one at a time', ''], ['6', 'Short alone time', 'A few minutes in another room with a chew; return calmly', ''],
                    ['7', 'Review', 'Complete the week 1 review. What is working? What needs to change?', '']]),
    ])
    d.page('Daily puppy routine planner', [
        Fields(['Week of'], cols=3),
        Table([('Time', 0.8), ('Activity (potty, meal, play, training, nap)', 3), ('Who', 1), ('Notes', 1.6)], rows=0, fill=True,
              data=[[t, '', '', ''] for t in ['6:00', '7:00', '8:00', '9:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00', '18:00', '19:00', '20:00', '21:00', '22:00', 'Night']]),
    ])
    d.page('Feeding schedule & record', [
        Callout('Feed the food and amounts recommended by your vet or on the food label for your puppy\'s age and expected size. Record what you are told here. Fresh water should always be available.', 'Food & amounts', 'tip'),
        Fields(['Food brand & type', 'Recommended by', 'Amount per day (as advised)', 'Meals per day', 'Meal times', 'Date to review with vet'], cols=2),
        Table([('Date', 0.8), ('Breakfast', 1), ('Lunch', 1), ('Dinner', 1), ('Treats / chews', 1.2), ('Ate well?', 0.6), ('Notes', 1.2)], rows=14, fill=True, check_cols={5}),
    ])
    for i in range(2):
        d.page(f'Potty training log ({i + 1}/2)', [
            Prose('Record every trip. Puppies usually need to go after waking, after eating, after play and every couple of hours. Patterns will appear within days.') if i == 0 else Spacer('0'),
            Table([('Date', 0.7), ('Time', 0.6), ('Trigger (woke, ate, played)', 1.3), ('Location', 1), ('Pee', 0.4), ('Poo', 0.4), ('Success?', 0.6), ('Notes', 1.3)], rows=22, fill=True, check_cols={4, 5, 6}),
        ])
    d.page('Accident tracking sheet', [
        Prose('Accidents are normal. Clean with an enzyme cleaner, never scold, and look for patterns — time, place and what happened just before.'),
        Table([('Date', 0.7), ('Time', 0.6), ('Where', 1.1), ('What happened before', 1.8), ('Minutes since last break', 0.9), ('What I\'ll change', 1.5)], rows=16, fill=True),
    ])
    d.page('Sleep & nap recording sheet', [
        Prose('Young puppies need a lot of sleep. Note naps and night-time waking to plan a routine that works.'),
        Table([('Date', 0.7), ('Nap 1', 0.8), ('Nap 2', 0.8), ('Nap 3', 0.8), ('Nap 4', 0.8), ('Bedtime', 0.8), ('Night wakes', 0.8), ('Up at', 0.7), ('Notes', 1.2)], rows=16, fill=True),
    ])

    d.divider('Training & Socialisation', 'Crate training, basic commands and positive new experiences.', photo='dog2')
    d.page('Crate training progress log', [
        Prose('Build up crate time in tiny steps. Your puppy should be relaxed at each step before you move to the next.'),
        Table([('Step', 2.6), ('Date started', 0.8), ('Relaxed?', 0.6), ('Notes', 1.6)], rows=0, first_col_bold=True, check_cols={2}, rowh='0.36in',
              data=[[s, '', '', ''] for s in ['Treats tossed into crate (door open)', 'Eats meals in crate (door open)', 'Goes in on cue "bed"', 'Door closed for 10 seconds (you there)', 'Door closed 1 minute (you there)', 'Door closed 5 minutes with a chew',
                                               'You leave the room briefly', 'Naps in crate with door closed', 'Sleeps in crate overnight', '15–30 minutes while you are home', '']]),
        Lines(3, 'Notes', fill=True),
    ])
    d.page('Basic command training tracker', [
        Prose('Shade one circle each day you practise. Mark the date when the skill is reliable (8 out of 10 in a quiet room).'),
        Habit([c[0] for c in CMDS], heads=[str(i) for i in range(1, 15)], label='Skill (days 1–14)', lw='3fr', fill=True),
    ])
    d.page('Basic command training tracker (days 15–30)', [
        Habit([c[0] for c in CMDS], heads=[str(i) for i in range(15, 31)], label='Skill (days 15–30)', lw='3fr', fill=True),
        Fields(['Skills reliable by day 30', 'Next skills to learn'], cols=2),
    ])
    d.page('Training session log', [
        Table([('Date', 0.7), ('Skill', 1.2), ('Minutes', 0.6), ('Location / distractions', 1.4), ('Success (out of 10)', 0.8), ('Next step', 1.6)], rows=18, fill=True),
    ])
    d.page('Socialisation exposure log', [
        Prose('Positive, gentle experiences now help your puppy grow into a confident adult. Keep distance, go at your puppy\'s pace and reward calm curiosity. Ask your vet when outdoor visits are safe.'),
        Table([('Date', 0.7), ('Experience', 1.8), ('Category', 1), ('Reaction 1–5', 0.7), ('What helped', 1.6)], rows=16, fill=True),
        Raw('<div style="font-size:8pt;color:var(--muted)">Reaction: 1 = worried / avoided · 3 = unsure but OK · 5 = relaxed and curious. If your puppy scores 1–2, go back to a greater distance or a quieter version.</div>'),
    ])
    groups = {'People': ['Men', 'Women', 'Children (calm, supervised)', 'People in hats', 'People with beards', 'Delivery person', 'Someone using a walking aid', 'Visitors at the door'],
              'Sounds': ['Vacuum cleaner', 'Doorbell', 'Traffic', 'Thunder (recording, low volume)', 'Fireworks (recording, low volume)', 'Washing machine', 'Hairdryer', 'Babies crying'],
              'Places & surfaces': ['Car journey', 'Grass', 'Gravel', 'Wet surfaces', 'Stairs', 'Vet waiting room (happy visit)', 'Pet-friendly shop', 'Busy street (from a distance)'],
              'Animals & handling': ['Calm, vaccinated adult dog', 'Cat (at a distance)', 'Birds', 'Ears & paws handled', 'Brushing', 'Teeth checked', 'Harness on/off', 'Lifted and carried']}
    d.page('Socialisation checklist', [
        Cols(*[[Table([(g, 2.6), ('✓', 0.35), ('1–5', 0.45)], rows=0, data=[[x_, '', ''] for x_ in its], check_cols={1}, rowh='0.42in')] for g, its in list(groups.items())[:2]]),
        Cols(*[[Table([(g, 2.6), ('✓', 0.35), ('1–5', 0.45)], rows=0, data=[[x_, '', ''] for x_ in its], check_cols={1}, rowh='0.42in')] for g, its in list(groups.items())[2:]]),
    ])

    d.divider('Health & Care', 'Vet visits, records, growth and grooming.', photo='dog4')
    d.page('Veterinary appointment record', [
        Callout(VET, 'Note'),
        Table([('Date', 0.8), ('Vet / clinic', 1.2), ('Reason', 1.4), ('Weight', 0.6), ('Vet\'s advice (write what you are told)', 2.2), ('Next visit', 0.8)], rows=8, fill=True),
        Lines(3, 'Questions to ask at the next visit'),
    ])
    d.page('Vaccination & treatment record', [
        Prose('Record treatments exactly as given by your vet. Keep the official vaccination card or certificate with this page.'),
        Table([('Date given', 0.8), ('Vaccine / treatment (as recorded by vet)', 2.2), ('Batch / ref.', 0.9), ('Given by', 1), ('Next due', 0.8)], rows=8, rowh='0.4in', title='Vaccinations'),
        Table([('Date given', 0.8), ('Parasite treatment / other (as advised by vet)', 2.2), ('Product', 0.9), ('Given by', 1), ('Next due', 0.8)], rows=8, rowh='0.4in', title='Other treatments'),
    ])
    d.page('Weight & growth log', [
        Prose('Weigh your puppy weekly at the same time of day. Your vet can tell you whether growth is on track.'),
        Table([('Date', 0.9), ('Age (weeks)', 0.8), ('Weight', 0.8), ('Change', 0.8), ('Notes', 2.4)], rows=10, rowh='0.36in'),
        GridPaper(h='2.8in', fill=False),
        Raw('<div style="font-size:8pt;color:var(--muted)">Plot weight (up) against week (across) to see the growth curve.</div>'),
    ])
    d.page('Grooming & hygiene tracker', [
        Habit(['Brush coat', 'Check ears', 'Wipe eyes (if needed)', 'Handle paws', 'Teeth handling / brushing', 'Check skin & coat', 'Bath (only as needed)', 'Nail check'], heads=['W1', 'W1', 'W2', 'W2', 'W3', 'W3', 'W4', 'W4'], label='Task (twice a week)', lw='3fr'),
        Callout('Ask your vet or a professional groomer to show you how to trim nails safely, or have them do it.', 'Tip'),
        Lines(4, 'Grooming notes', fill=True),
    ])

    d.divider('Progress', 'Behaviour notes, weekly reviews and milestones.', photo='puppy2')
    d.page('Behaviour observation journal', [
        Prose('Note anything you notice — what happened, what came just before and what happened after. Patterns make it easier to help your puppy.'),
        Table([('Date / time', 0.8), ('Before (trigger)', 1.4), ('Behaviour', 1.6), ('After (what I did)', 1.4), ('Next time', 1.3)], rows=14, fill=True),
        Callout('For persistent fear, guarding or aggression, speak to your vet and a qualified, accredited behaviourist.', 'Support'),
    ])
    for w in range(1, 5):
        d.page(f'Weekly progress review — week {w}', [
            Fields(['Dates'], cols=3),
            Cols([Box('This week', [Fields(['Potty successes', 'Accidents', 'Crate step reached', 'New skills learned', 'New experiences', 'Hours of sleep (avg)'], cols=1)], tone='soft')],
                 [Box('How are we doing? (1–5)', [Scale(['Potty training', 'Crate comfort', 'Settling alone', 'Training focus', 'Socialisation', 'Our routine'], n=5)])]),
            Cols([Lines(5, 'Wins this week', fill=True)], [Lines(5, 'Challenges & what we\'ll try', fill=True)], fill=True),
            Lines(3, 'Goals for next week'),
        ])
    d.page('Puppy milestones tracker', [
        Table([('Milestone', 2.6), ('Date achieved', 0.9), ('Notes', 2)], rows=0, check_cols=set(), fill=True,
              data=[[m, '', ''] for m in ['First night at home', 'First potty outside', 'Responds to name', 'First full day with no accidents', 'Sleeps through the night', 'Sits on cue', 'Comes when called indoors', 'Happy in crate with door closed',
                                           'First vet visit', 'Wears harness happily', 'First walk outside (when vet says OK)', 'Meets a calm adult dog', 'Settles on mat for 5 minutes', 'First car journey', 'Drops a toy on cue', 'Day 30!']]),
    ])
    d.page('30-day progress tracker', [
        Prose('Colour in one square for each day your puppy has a good day — your own definition! Write a word in the box to remember it.'),
        Tracker(30, cols=6, label_fn=lambda i: f'Day {i+1}'),
    ])

    d.divider('Examples', 'A completed potty log and weekly review for a fictional puppy, Biscuit.', photo='puppy1')
    d.page('Completed example — potty log', [
        Callout('Biscuit, a 10-week-old mixed breed, day 4 at home (fictional example).', 'Example', 'example'),
        Table([('Date', 0.7), ('Time', 0.6), ('Trigger', 1.3), ('Location', 1), ('Pee', 0.4), ('Poo', 0.4), ('Success?', 0.6), ('Notes', 1.3)], rows=0, example=True, check_cols={4, 5, 6}, rowh='0.33in',
              data=[['Thu', '6:30', 'Woke up', 'Back lawn', '✓', '', '✓', 'Straight out'], ['Thu', '7:15', 'After breakfast', 'Back lawn', '✓', '✓', '✓', ''], ['Thu', '9:00', 'After play', 'Back lawn', '✓', '', '✓', ''],
                    ['Thu', '10:40', 'Woke from nap', 'Kitchen', '✓', '', '', 'Too slow — carry out'], ['Thu', '12:30', 'After lunch', 'Back lawn', '✓', '✓', '✓', 'Used cue word'], ['Thu', '14:30', 'Woke up', 'Back lawn', '✓', '', '✓', ''],
                    ['Thu', '16:00', 'After training', 'Back lawn', '✓', '', '✓', ''], ['Thu', '17:30', 'After dinner', 'Back lawn', '✓', '✓', '✓', ''], ['Thu', '19:00', 'After play', 'Living room', '✓', '', '', 'Zoomies first'],
                    ['Thu', '21:30', 'Bedtime', 'Back lawn', '✓', '', '✓', 'Quiet, no play'], ['Thu', '2:10', 'Woke (night)', 'Back lawn', '✓', '', '✓', 'Back to crate fine']]),
        Lines(3, 'Pattern spotted', text='Accidents happen 5–10 minutes after waking or wild play — go out IMMEDIATELY.\n9 of 11 trips successful today (82%).'),
    ], kicker='Example')
    d.page('Completed example — weekly review', [
        Fields([('Dates', 'Week 2')], cols=3, example=True),
        Cols([Box('This week', [Fields([('Potty successes', '61'), ('Accidents', '7 (down from 15)'), ('Crate step reached', 'Door closed 5 min with chew'), ('New skills learned', 'Sit, touch, name'), ('New experiences', '14 logged'), ('Hours of sleep (avg)', '18')], cols=1, example=True)], tone='soft')],
             [Box('Wins & challenges', [Lines(8, text='Sits for every meal now!\nSlept 6 hours straight on Friday.\nLoved the car ride to the vet.\nChallenge: nips during play — swap in a tug toy and pause play.\nChallenge: whines first 2 min in crate — give chew first.')])]),
        Lines(3, 'Goals for next week', text='Short stays. Recall in garden. Meet neighbour\'s calm adult dog (vet says OK).'),
    ], kicker='Example')
    d.certificate('Certificate of Achievement', 'This certifies that', 'has successfully completed the **New Puppy First 30 Days** — with patience, practice and plenty of treats.', sign=('Proud owner', 'Date'))
    return d


def potty_sample(today):
    random.seed(6)
    rows = []
    for k in range(13, -1, -1):
        day = today - dt.timedelta(days=k)
        n = 9
        p = 0.6 + (13 - k) * 0.025
        for j in range(n):
            ok = random.random() < p
            rows.append([day, f'{7 + j * 1.5:.0f}:{"30" if j % 2 else "00"}', random.choice(['Woke up', 'After meal', 'After play', 'Scheduled']), 'Outside' if ok else random.choice(['Kitchen', 'Living room', 'Hall']),
                         'Pee' if j % 3 else 'Both'])
    return rows


def spreadsheet(sample, path):
    today = dt.date.today()
    x = XL(accent='#E07A4F', soft='#FBEFE6', ink='#2E2A27', accent2='#4F8FBF')
    x.instructions('Puppy Tracker', 'Log potty breaks, meals, training, socialisation, weight and vet visits. The dashboard shows progress automatically.', [
        ('Start here', ['1. Settings: enter your puppy\'s name, arrival date and weight unit.', '2. Potty Log: one row per trip — date, time, trigger, location (Outside or a room) and result. Success rate updates automatically.',
                        '3. Feeding: record meals and amounts as advised by your vet or food label.', '4. Training: set each skill\'s status (Not started / Learning / Reliable) and add sessions.',
                        '5. Socialisation: record experiences and your puppy\'s reaction (1–5).', '6. Weight & Vet: weekly weight and vet visit notes.', '7. Dashboard: days at home, potty success (last 7 days), accidents, skills and growth chart.']),
        ('Health', ['This tracker records information only. Always follow your veterinarian\'s advice on food, vaccinations and treatments.'])])
    S = x.sheet('Settings', 'Settings', widths=[28, 22])
    x.label(S, 'A4', 'Puppy name'); S['B4'] = 'Biscuit' if sample else ''
    x.label(S, 'A5', 'Arrival date'); S['B5'] = today - dt.timedelta(days=13) if sample else today; S['B5'].number_format = 'dd mmm yyyy'
    x.label(S, 'A6', 'Weight unit'); S['B6'] = 'kg'
    x.grid(S, 4, 6, 2, 2, inputs={2}); x.dv_date(S, 'B5'); x.dv_list(S, 'B6', ['kg', 'lb'])
    x.label(S, 'A8', 'Locations')
    for i, v in enumerate(['Outside', 'Kitchen', 'Living room', 'Hall', 'Bedroom', 'Crate', 'Other indoors']):
        S.cell(row=9 + i, column=1, value=v)
    x.grid(S, 9, 15, 1, 1, inputs={1})
    PL = x.sheet('Potty Log', 'Potty Training Log', 'Location "Outside" counts as a success.', widths=[14, 10, 16, 16, 10, 12, 30])
    x.headers(PL, 4, ['Date', 'Time', 'Trigger', 'Location', 'Result', 'Success?', 'Notes'])
    NP = 400
    rows = potty_sample(today) if sample else []
    if rows:
        x.put(PL, 5, 1, rows)
    for r in range(5, 5 + NP):
        PL.cell(row=r, column=6, value=f'=IF(D{r}="","",IF(D{r}="Outside","Yes","No"))')
    x.grid(PL, 5, 4 + NP, 1, 7, inputs={1, 2, 3, 4, 5, 7}, fmt={1: 'dd mmm yyyy'})
    x.dv_date(PL, f'A5:A{4+NP}'); x.dv_list(PL, f'C5:C{4+NP}', ['Woke up', 'After meal', 'After play', 'After training', 'Scheduled', 'Sniffing / circling', 'Night'])
    x.dv_list(PL, f'D5:D{4+NP}', formula='Settings!$A$9:$A$15'); x.dv_list(PL, f'E5:E{4+NP}', ['Pee', 'Poo', 'Both', 'Nothing'])
    x.cf(PL, f'A5:G{4+NP}', '$F5="No"', 'FBE3DA')
    PL.freeze_panes = 'A5'
    F = x.sheet('Feeding', 'Feeding Record', 'Record amounts exactly as advised by your vet or food label.', widths=[14, 10, 14, 22, 16, 12, 30])
    x.headers(F, 4, ['Date', 'Time', 'Meal', 'Food', 'Amount (as advised)', 'Ate all?', 'Notes'])
    if sample:
        x.put(F, 5, 1, [[today - dt.timedelta(days=k // 3), ['7:00', '12:30', '17:30'][k % 3], ['Breakfast', 'Lunch', 'Dinner'][k % 3], 'Puppy food (vet recommended)', 'As per label', 'Yes' if k != 4 else 'No', ''] for k in range(12)])
    x.grid(F, 5, 204, 1, 7, inputs=set(range(1, 8)), fmt={1: 'dd mmm yyyy'}); x.dv_list(F, 'F5:F204', ['Yes', 'No', 'Partly']); x.dv_date(F, 'A5:A204')
    TR = x.sheet('Training', 'Training Tracker', 'Set the status as your puppy progresses. Reliable = 8 out of 10 in a quiet room.', widths=[26, 14, 12, 14, 30])
    x.headers(TR, 4, ['Skill', 'Status', 'Sessions', 'Date reliable', 'Notes'])
    st = ['Reliable', 'Reliable', 'Learning', 'Learning', 'Learning', 'Not started', 'Learning', 'Reliable', 'Reliable', 'Not started', 'Not started', 'Learning', 'Learning', 'Not started', 'Learning', 'Reliable']
    for i, c in enumerate(CMDS):
        r = 5 + i
        TR.cell(row=r, column=1, value=c[0])
        if sample:
            TR.cell(row=r, column=2, value=st[i]); TR.cell(row=r, column=3, value={'Reliable': 12, 'Learning': 5, 'Not started': 0}[st[i]])
            if st[i] == 'Reliable':
                TR.cell(row=r, column=4, value=today - dt.timedelta(days=i % 5))
        else:
            TR.cell(row=r, column=2, value='Not started')
    x.grid(TR, 5, 28, 1, 5, inputs={1, 2, 3, 4, 5}, fmt={4: 'dd mmm yyyy'})
    x.dv_list(TR, 'B5:B28', ['Not started', 'Learning', 'Reliable'])
    x.cf(TR, 'B5:B28', 'B5="Reliable"', 'DDEFE2', '24613A', bold=True); x.cf(TR, 'B5:B28', 'B5="Learning"', 'FCEBD9', '8A4A1E')
    SO = x.sheet('Socialisation', 'Socialisation Log', 'Reaction: 1 = worried, 3 = unsure but OK, 5 = relaxed and curious.', widths=[14, 30, 18, 12, 30])
    x.headers(SO, 4, ['Date', 'Experience', 'Category', 'Reaction 1-5', 'What helped'])
    if sample:
        exps = [('Vacuum cleaner (other room)', 'Sounds', 3), ('Doorbell', 'Sounds', 2), ('Neighbour (man with beard)', 'People', 5), ('Car journey', 'Places & surfaces', 4), ('Grass and gravel', 'Places & surfaces', 5),
                ('Calm adult dog', 'Animals & handling', 4), ('Paws handled', 'Animals & handling', 4), ('Children visiting', 'People', 5), ('Thunder recording (low)', 'Sounds', 3), ('Vet happy visit', 'Places & surfaces', 4)]
        x.put(SO, 5, 1, [[today - dt.timedelta(days=12 - i), e, c, s, ''] for i, (e, c, s) in enumerate(exps)])
    x.grid(SO, 5, 204, 1, 5, inputs=set(range(1, 6)), fmt={1: 'dd mmm yyyy'})
    x.dv_list(SO, 'C5:C204', ['People', 'Sounds', 'Places & surfaces', 'Animals & handling', 'Other']); x.dv_list(SO, 'D5:D204', ['1', '2', '3', '4', '5'])
    x.cf(SO, 'D5:D204', 'AND(D5<>"",D5<=2)', 'FBE3DA', '8A2A1E')
    W = x.sheet('Weight', 'Weight & Growth', widths=[14, 12, 14, 30])
    x.headers(W, 4, ['Date', 'Age (weeks)', '="Weight ("&Settings!$B$6&")"', 'Notes'])
    if sample:
        x.put(W, 5, 1, [[today - dt.timedelta(days=14), 8, 3.1], [today - dt.timedelta(days=7), 9, 3.6], [today, 10, 4.2]])
    x.grid(W, 5, 34, 1, 4, inputs={1, 2, 3, 4}, fmt={1: 'dd mmm yyyy', 3: '0.0'}); x.dv_num(W, 'B5:C34')
    x.chart(W, 'line', 'F4', Reference(W, min_col=3, min_row=4, max_row=20), Reference(W, min_col=2, min_row=5, max_row=20), 'Weight by age (weeks)', w=14, hgt=8)
    V = x.sheet('Vet', 'Vet Visits & Treatments', 'Write what your vet tells you. Next-due dates within 14 days turn amber.', widths=[14, 22, 26, 36, 14])
    x.headers(V, 4, ['Date', 'Clinic', 'Reason', 'Vet\'s advice / treatment given (as recorded by vet)', 'Next due'])
    if sample:
        x.put(V, 5, 1, [[today - dt.timedelta(days=10), 'Riverside Vets', 'First check-up', 'Healthy. Vaccination given — see card.', today + dt.timedelta(days=11)]])
    x.grid(V, 5, 34, 1, 5, inputs=set(range(1, 6)), fmt={1: 'dd mmm yyyy', 5: 'dd mmm yyyy'})
    x.cf(V, 'E5:E34', 'AND(E5<>"",E5-TODAY()<=14,E5>=TODAY())', 'FCEBD9', '8A4A1E', bold=True)
    D = x.sheet('Dashboard', 'Puppy Dashboard', widths=[22, 12, 4, 22, 12, 4, 22, 12])
    x.kpi(D, 4, 1, 'DAYS AT HOME', '=TODAY()-Settings!B5+1', '0')
    x.kpi(D, 4, 4, 'POTTY SUCCESS — LAST 7 DAYS', f'=IFERROR(COUNTIFS(\'Potty Log\'!A5:A{4+NP},">="&(TODAY()-6),\'Potty Log\'!D5:D{4+NP},"Outside")/COUNTIFS(\'Potty Log\'!A5:A{4+NP},">="&(TODAY()-6)),0)', '0%')
    x.kpi(D, 4, 7, 'ACCIDENTS — LAST 7 DAYS', f'=COUNTIFS(\'Potty Log\'!A5:A{4+NP},">="&(TODAY()-6),\'Potty Log\'!F5:F{4+NP},"No")', '0')
    x.kpi(D, 7, 1, 'SKILLS RELIABLE', '=COUNTIF(Training!B5:B28,"Reliable")&" / "&COUNTA(Training!A5:A28)', '@')
    x.kpi(D, 7, 4, 'SOCIALISATION EXPERIENCES', '=COUNTA(Socialisation!B5:B204)', '0')
    x.kpi(D, 7, 7, 'LATEST WEIGHT', '=IFERROR(LOOKUP(2,1/(Weight!C5:C34<>""),Weight!C5:C34),"")', '0.0')
    x.section(D, 'A11', 'Potty success by day (last 7 days)')
    x.headers(D, 12, ['Date', 'Trips', '', 'Success %'], fill='4F8FBF')
    for i in range(7):
        r = 13 + i
        D.cell(row=r, column=1, value=f'=TODAY()-{6 - i}'); D.cell(row=r, column=1).number_format = 'ddd dd'
        D.cell(row=r, column=2, value=f'=COUNTIF(\'Potty Log\'!$A$5:$A${4+NP},A{r})')
        D.cell(row=r, column=4, value=f'=IFERROR(COUNTIFS(\'Potty Log\'!$A$5:$A${4+NP},A{r},\'Potty Log\'!$D$5:$D${4+NP},"Outside")/B{r},0)')
    x.grid(D, 13, 19, 1, 4, fmt={1: 'ddd dd', 4: '0%'})
    x.chart(D, 'line', 'F11', Reference(D, min_col=4, min_row=12, max_row=19), Reference(D, min_col=1, min_row=13, max_row=19), 'Potty success %', w=14, hgt=8)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)
    return NP


SALES = dict(
    name='The New Puppy First 30 Days Kit', price='$12', tagline='Routines, potty and crate training, socialisation, health records and weekly reviews for your puppy\'s first month — plus 16 training cards and a tracker spreadsheet.',
    cover_text='THE NEW PUPPY FIRST 30 DAYS KIT — 40-page workbook · 16 training cards · Puppy Tracker spreadsheet',
    description="""Bringing a puppy home is joyful — and exhausting. **The New Puppy First 30 Days Kit** gives you a calm routine and a place to record everything, so you can see progress and spot patterns from day one.

The **40-page workbook** starts before your puppy arrives with a preparation checklist, essentials shopping list and room-by-room puppy-proofing checklist. Then it guides you through the **first week** with an adjustment schedule, daily routine planner, feeding record, **potty training log** (time, trigger, location and result), accident tracker and sleep sheet.

Track **crate training** step by step, practise 16 skills with the **command tracker**, log **socialisation** experiences, keep **vet, vaccination and treatment records** (as recorded by your vet), track **weight and grooming**, write **behaviour observations**, complete **weekly progress reviews** and tick off **milestones**. Day 30 ends with a printable **achievement certificate**.

**16 printable training cards** give short, positive, step-by-step instructions for skills like sit, come, leave it, settle and crate. The **Puppy Tracker spreadsheet** calculates potty success rates, accidents, skills learned and growth on a dashboard.

Completed fictional examples show exactly how each log works. The kit never prescribes food quantities, medication or veterinary treatment — your vet is always your first source of health advice.""",
    customer='New puppy owners — first-time dog owners especially — and families adopting a puppy who want a calm, organised first month.',
    benefits=['Know exactly what to prepare before day one', 'Follow a calm first-week schedule', 'Spot potty patterns within days', 'Build crate comfort step by step', 'Teach 16 foundation skills with simple cards',
              'Give your puppy positive new experiences', 'Keep every vet record in one place', 'See progress with weekly reviews and milestones', 'Share routines with the whole family', 'Celebrate day 30 with a certificate'],
    included=['40-page puppy workbook (US Letter + A4)', 'First-day preparation checklist', 'Essentials shopping list', 'Puppy-proofing checklist', 'First-week adjustment schedule', 'Daily routine planner', 'Feeding schedule & record',
              'Potty training log (2 pages)', 'Accident tracking sheet', 'Sleep & nap sheet', 'Crate training progress log', 'Command training tracker (30 days)', 'Training session log', 'Socialisation log + checklist', 'Vet appointment record',
              'Vaccination & treatment record', 'Weight & growth log', 'Grooming tracker', 'Behaviour journal', '4 weekly progress reviews', 'Milestones tracker', '30-day progress tracker', 'Completed examples', '30-day achievement certificate',
              '16 printable training cards', 'Editable DOCX versions', 'Puppy Tracker spreadsheet (blank + sample)', 'Quick-Start Guide'],
    how=['Use the "Before Day One" checklists.', 'Follow the first-week schedule and log potty trips, meals and sleep.', 'Practise one or two training cards a day.', 'Complete a weekly review every Sunday.', 'Print the certificate on day 30.'],
    faq=[('Does it tell me how much to feed?', 'No. Amounts depend on your puppy and food. Record the amounts your vet or food label recommends.'), ('Is it breed-specific?', 'No — it works for any breed or mix.'),
         ('What training method is used?', 'Positive reinforcement only. For fear or aggression, it recommends a vet and an accredited behaviourist.'), ('Does the spreadsheet work on Google Sheets?', 'Yes — upload the .xlsx and save as Google Sheets.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['New Puppy Planner & Training Kit', 'Puppy First Month Workbook', 'Puppy Potty Training Log & Planner', 'Puppy Starter Kit Printable', 'New Puppy Checklist Bundle'],
    keywords=['new puppy checklist', 'puppy training log', 'potty training chart puppy', 'puppy schedule printable', 'puppy planner', 'crate training schedule', 'puppy socialization checklist', 'puppy shopping list', 'dog training cards', 'puppy tracker'],
    pins=['New puppy checklist: everything to buy before day one', 'Puppy potty log that reveals patterns in 3 days', 'First week with a puppy: a day-by-day plan', 'Crate training in 10 tiny steps', 'Puppy socialisation checklist (32 experiences)',
          'Puppy-proof your home room by room', '16 puppy training cards (positive methods)', 'Daily puppy routine planner', 'What to record at every vet visit', 'Day 30 puppy certificate printable'],
    carousels=['Before day one: 5 slides', 'Potty training: when puppies need to go', 'Crate training steps', '6 first skills to teach', 'Inside the kit'],
    ads=['Puppy on blanket: "Your first 30 days, organised."', 'Potty log page: "Spot the pattern. Fewer accidents."', 'Training card close-up: "Sit, come, leave it — step by step."', 'Dashboard: "See potty success climb."', 'Certificate: "Celebrate day 30."'],
    hooks=['Puppy coming home? Print this first.', 'The potty log trick that cuts accidents fast.', 'Crate training without tears: 10 tiny steps.', 'What nobody tells you about week one with a puppy.', '16 skills, one card each.'],
    upsells=['Ultimate Dog Enrichment Activity Deck (Product 07)', 'Pet Sitter Information Pack (Product 09)', 'Bundle: New Dog Owner Collection'],
)


def expected_potty(today):
    rows = potty_sample(today)
    last = [r for r in rows if r[0] >= today - dt.timedelta(days=6)]
    ok = sum(1 for r in last if r[3] == 'Outside')
    return ok / len(last), len(last) - ok


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'New_Puppy_Workbook', 'The 40-page New Puppy First 30 Days workbook', docx=True, docx_desc='Editable workbook pages')
    cd = cards_doc()
    P.add_doc(cd, 'Puppy_Training_Cards', '16 printable training cards (2 per page)', docx=True, docx_desc='Editable training cards')
    qs = quickstart(P, T, 'Welcome! The first month with a puppy is busy. Print the workbook, put the routine planner on the fridge and keep a pen by the back door for the potty log.',
                    [('Prepare', 'Shopping list, puppy-proofing and first-day checklists.'), ('Fill in "Meet my puppy"', 'Profile, vet and insurance details.'), ('Start logging', 'Potty trips, meals and sleep from day one.'),
                     ('Train a little, often', 'Use 1–2 training cards a day.'), ('Review weekly', 'Weekly review + milestones.')],
                    [('New_Puppy_Workbook_*.pdf', 'The 40-page workbook'), ('Puppy_Training_Cards_*.pdf', '16 training cards'), ('*_EDITABLE_*.docx', 'Editable versions'), ('Puppy_Tracker_BLANK.xlsx', 'Your tracker'), ('Puppy_Tracker_SAMPLE.xlsx', 'Filled example')],
                    sheet_steps=[('Settings', 'Name, arrival date, weight unit.'), ('Potty Log', 'One row per trip — "Outside" = success.'), ('Feeding & Vet', 'Record what your vet advises.'), ('Training & Socialisation', 'Status and reactions.'), ('Dashboard', 'Success rate, accidents, skills, weight.')],
                    tips=['Go outside immediately after waking, eating and play', 'Keep training sessions to 2–5 minutes', 'Never punish accidents', 'Let your puppy sleep — a lot', 'Ask your vet before outdoor socialising'], photo='puppy1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = P.path('SPREADSHEETS', 'Puppy_Tracker_BLANK.xlsx'), P.path('SPREADSHEETS', 'Puppy_Tracker_SAMPLE.xlsx')
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Puppy_Tracker_BLANK.xlsx', 'Puppy tracker — blank'); P.add_file('SPREADSHEETS/Puppy_Tracker_SAMPLE.xlsx', 'Puppy tracker — sample data')
    rate, acc = expected_potty(dt.date.today())
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', 14, 'Days at home = 14'), ('Dashboard', 'D5', lambda v: abs(v - rate) < 1e-6, f'Potty success last 7 days = {rate:.3f}'), ('Dashboard', 'G5', acc, f'Accidents last 7 days = {acc}'),
                                    ('Dashboard', 'A8', '5 / 16', 'Skills reliable'), ('Dashboard', 'D8', 10, 'Socialisation experiences'), ('Dashboard', 'G8', 4.2, 'Latest weight')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 1, 'Blank days at home = 1'), ('Dashboard', 'D5', 0, 'Blank success 0'), ('Dashboard', 'A8', '0 / 16', 'Blank skills')]))
    pg = wb.find
    pv = Previews(P, T, ['puppy1', 'puppy3', 'puppy2'], P.path('PDF', 'New_Puppy_Workbook_US_LETTER.pdf'),
                  [pg('How to use'), pg('shopping list'), pg('First-week adjustment'), pg('Potty training log (1'), pg('Crate training'), pg('Socialisation checklist'), pg('weekly progress review — week 1'), pg('Completed example — potty'), pg('Certificate')],
                  ['40-page workbook', '16 training cards', 'Excel tracker', 'Letter + A4'],
                  ['Preparation & shopping lists', 'Puppy-proofing checklist', 'First-week schedule', 'Daily routine planner', 'Feeding record', 'Potty & accident logs', 'Crate & command trackers',
                   'Socialisation log & checklist', 'Vet, vaccination & weight records', 'Weekly reviews & milestones', 'Achievement certificate', '16 training cards'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Potty Log', max_rows=14, max_cols=6, start_row=4, title='Puppy_Tracker.xlsx', col_w=[110, 70, 120, 120, 80, 80]),
                  labels={pg('How to use'): 'How it works', pg('shopping list'): 'Shopping list', pg('First-week adjustment'): 'First-week schedule', pg('Potty training log (1'): 'Potty log', pg('Crate training'): 'Crate training',
                          pg('Socialisation checklist'): 'Socialisation', pg('weekly progress review — week 1'): 'Weekly review', pg('Completed example — potty'): 'Completed example', pg('Certificate'): 'Day-30 certificate',
                          'use_head': 'A calmer first month', 'use_sub': 'Routines, potty patterns and training progress — all in one place.',
                          'files': [('PDF', 'Workbook — Letter & A4'), ('PDF', '16 training cards'), ('DOCX', 'Editable versions'), ('XLSX', 'Puppy Tracker spreadsheet')]})
    pv.build()
    finish(P, 'A 30-day puppy onboarding kit: 40-page workbook, 16 training cards, editable files and a Puppy Tracker spreadsheet.',
           '1. Open the Quick-Start Guide.\n2. Print `PDF/New_Puppy_Workbook_US_LETTER.pdf` (or A4) and the training cards.\n3. Log potty trips in `SPREADSHEETS/Puppy_Tracker_BLANK.xlsx` or on paper.', SALES, compat=COMPAT,
           extra='## Health note\n' + VET)


if __name__ == '__main__':
    build()
