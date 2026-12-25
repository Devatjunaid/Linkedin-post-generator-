from products.common import *
import datetime as dt

T = Theme(head='Bricolage Grotesque', body='Inter', paper='#FBFAF6', ink='#23302A', muted='#6A746E', accent='#4E7D4A', accent2='#E08A3C',
          soft='#EEF3E9', line='#DCE3D6', header='left', cb='square', head_weight=700, radius='10px', head_track='-0.02em', body_size='9.5pt')
P = Product(10, '10_MEAL_PREP_OPERATING_SYSTEM', 'The 4-Week Meal Prep Operating System',
            'Plan, shop, prep and track a month of meals — a 45-page workbook, editable planner and smart spreadsheet.', T, '$12', 'Food & Household')

# 28 sample day combinations using general, customisable categories (breakfast, lunch, dinner, snack)
COMBOS = [
    ('Overnight oats + fruit + seeds', 'Grain bowl: rice + roasted veg + protein of choice + dressing', 'Tray bake: protein + root veg + green veg', 'Yoghurt or dairy-free alternative + fruit'),
    ('Eggs or tofu scramble + toast', 'Wrap: leftover tray-bake protein + salad + sauce', 'Pasta + tomato-veg sauce + cheese or alternative', 'Crackers + spread'),
    ('Breakfast muffins (batch) + fruit', 'Soup (batch) + bread', 'Stir-fry: protein + mixed veg + noodles or rice', 'Vegetable sticks + dip'),
    ('Porridge + nut butter + banana', 'Pasta salad: leftover pasta + veg + protein', 'Chilli (batch): beans or mince + rice', 'Fruit + handful of nuts or seeds'),
    ('Smoothie: fruit + yoghurt + oats', 'Leftover chilli + baked potato', 'Sheet-pan fajitas: protein + peppers + wraps', 'Popcorn or rice cakes'),
    ('Toast + eggs or beans', 'Big salad: greens + grain + protein + dressing', 'Homemade pizza: base + sauce + toppings', 'Yoghurt + granola'),
    ('Pancakes (batch-frozen) + fruit', 'Fridge-clear-out frittata or omelette', 'Roast: protein + potatoes + seasonal veg', 'Fruit'),
    ('Overnight oats (new flavour)', 'Roast leftovers sandwich + salad', 'Curry (batch): protein or lentils + veg + rice', 'Hummus + pitta'),
    ('Breakfast burrito (batch-frozen)', 'Leftover curry + flatbread', 'Pasta bake: pasta + sauce + veg + cheese', 'Vegetable sticks + dip'),
    ('Yoghurt + fruit + granola', 'Soup (new batch) + toast', 'Fish or bean cakes + potatoes + green veg', 'Crackers + cheese or alternative'),
    ('Porridge + stewed fruit (batch)', 'Grain bowl: quinoa or couscous + roasted veg + protein', 'Noodle soup: broth + noodles + veg + protein', 'Fruit + nuts or seeds'),
    ('Eggs or tofu + toast + tomatoes', 'Leftover pasta bake + side salad', 'Burgers (meat or veggie) + wedges + salad', 'Popcorn'),
    ('Smoothie bowl + toppings', 'Wrap: hummus + roasted veg + protein', 'Risotto or one-pot rice + veg + protein', 'Yoghurt'),
    ('Pancakes or waffles (freezer)', 'Leftovers night: use up the fridge', 'Slow-cooker stew + bread', 'Fruit'),
    ('Overnight oats + seasonal fruit', 'Stew leftovers + rice', 'Tacos: protein or beans + slaw + toppings', 'Vegetable sticks + dip'),
    ('Breakfast muffins (new batch)', 'Taco-filling salad bowl', 'Pasta + pesto + veg + protein', 'Crackers + spread'),
    ('Toast + nut butter + fruit', 'Pesto pasta salad', 'Tray bake: sausages or veggie sausages + veg + potatoes', 'Yoghurt + fruit'),
    ('Porridge + toppings', 'Soup (batch) + sandwich', 'Stir-fry: tofu or protein + greens + rice', 'Fruit + nuts or seeds'),
    ('Eggs or beans on toast', 'Grain bowl: rice + stir-fry leftovers', 'Shepherd\'s or lentil pie (batch)', 'Hummus + veg'),
    ('Smoothie + toast', 'Leftover pie + green veg', 'Homemade flatbread pizzas', 'Popcorn'),
    ('Yoghurt + granola + fruit', 'Freezer soup + bread', 'Roast: protein + veg; cook extra for the week', 'Fruit'),
    ('Overnight oats (batch for 3 days)', 'Roast leftovers grain bowl', 'Curry or dahl (batch) + rice', 'Vegetable sticks + dip'),
    ('Breakfast burrito (freezer)', 'Leftover curry + naan or flatbread', 'Pasta + meat or lentil sauce (batch)', 'Crackers + cheese or alternative'),
    ('Porridge + fruit', 'Big salad + leftover protein', 'Fish or chickpea traybake + grain + veg', 'Yoghurt'),
    ('Eggs or tofu + toast', 'Pasta-sauce leftovers + baked potato', 'Noodle stir-fry + veg + protein', 'Fruit + nuts or seeds'),
    ('Pancakes (freezer) + fruit', 'Wrap: leftover stir-fry', 'Burrito bowls: rice + beans + protein + toppings', 'Popcorn'),
    ('Smoothie + muffin', 'Burrito-bowl leftovers', 'Soup and sandwich night', 'Hummus + pitta'),
    ('Toast + eggs or beans', 'Fridge-clear-out bowl', 'Family favourite (your choice)', 'Fruit'),
]
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
GROCERY_CATS = ['Fruit & vegetables', 'Protein (meat, fish, eggs, tofu, beans)', 'Dairy & alternatives', 'Grains, bread & pasta', 'Tins, jars & dry goods', 'Frozen', 'Herbs, spices & sauces', 'Snacks & drinks', 'Household']


def week_pages(d, w):
    d.page(f'Week {w} · Meal plan', [
        Fields(['Week of', 'Busy days this week', 'Prep day(s)'], cols=3),
        Table([('Day', 0.55), ('Breakfast', 1.45), ('Lunch', 1.45), ('Dinner', 1.45), ('Snack', 1.1)], rows=0, first_col_bold=True, fill=True, data=[[x, '', '', '', ''] for x in DAYS]),
        Lines(2, 'Leftovers to use / meals in the freezer'),
    ], kicker=f'Week {w}')
    d.page(f'Week {w} · Grocery list', [
        Fields(['Shop on', 'Where', 'Budget'], cols=3),
        Cols(*[[Table([(c, 2.4), ('✓', 0.35)], rows=0, data=[['', ''] for _ in range(6 if c != 'Household' else 3)], check_cols={1}, rowh='0.24in') for c in GROCERY_CATS[k::2]] for k in (0, 1)]),
        Lines(2, 'Also need / notes', fill=True),
    ], kicker=f'Week {w}')
    d.page(f'Week {w} · Ingredient quantity planning', [
        Prose('List each ingredient, how much each meal needs, and add it up — then check what you already have before you shop.'),
        Table([('Ingredient', 1.5), ('Meal(s)', 1.5), ('Per meal', 0.8), ('Total needed', 0.8), ('Already have', 0.8), ('To buy', 0.8)], rows=20, fill=True),
    ], kicker=f'Week {w}')
    d.page(f'Week {w} · Batch cooking worksheet', [
        Table([('Batch recipe', 1.6), ('Portions', 0.7), ('Prep time', 0.7), ('Cook time', 0.7), ('Fridge / freezer', 0.9), ('Containers', 0.8), ('Labelled?', 0.6)], rows=6, rowh='0.45in', check_cols={6}),
        Table([('Order', 0.5), ('Task (chop, roast, boil, assemble…)', 3), ('Time', 0.7), ('Done', 0.5)], rows=12, fill=True, check_cols={3}),
    ], kicker=f'Week {w}')
    d.page(f'Week {w} · Prep schedule & checklist', [
        Cols([Box('Prep schedule', [Table([('When', 0.9), ('What to prep', 2)], rows=0, first_col_bold=True, rowh='0.42in',
                                          data=[[x, ''] for x in ['Prep day — morning', 'Prep day — afternoon', 'Prep day — evening', 'Mid-week top-up', 'Night before', 'Defrost reminders', '']])], tone='soft')],
             [Checklist(['Check the fridge, freezer & cupboards', 'Plan meals around what needs using up', 'Write the grocery list', 'Do the shop', 'Clear fridge space', 'Wash & chop vegetables', 'Cook grains & proteins',
                         'Make sauces & dressings', 'Portion & label containers', 'Cool food before refrigerating', 'Move freezer meals to the fridge to defrost as needed', 'Clean as you go'], title='Weekly prep checklist')]),
        Lines(3, 'Notes — what worked, what to change next week', fill=True),
    ], kicker=f'Week {w}')


def calendar(d, title, data, sample):
    cells = ''
    for i in range(28):
        txt = (f'<div class="mc-l"><b>B</b> {esc(data[i][0])}</div><div class="mc-l"><b>L</b> {esc(data[i][1])}</div><div class="mc-l"><b>D</b> {esc(data[i][2])}</div>' if sample
               else ''.join(f'<div class="mc-l"><b>{m}</b><span class="mc-ln" data-field="text"></span></div>' for m in 'BLDS'))
        cells += f'<div class="mc"><div class="mc-n">Day {i + 1}</div>{txt}</div>'
    head = ''.join(f'<div class="mc-h">{x}</div>' for x in DAYS)
    d.page(title, [Raw(f'<div class="mcal">{head}{cells}</div>')], kicker='28-day calendar')


CAL_CSS = '''.mcal{flex:1;display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:auto repeat(4,1fr);gap:4px}
.mc-h{font-size:7pt;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--accent);text-align:center}
.mc{border:1px solid var(--line);border-radius:8px;padding:5px 6px;display:flex;flex-direction:column;gap:3px;background:#fff}
.mc-n{font-family:var(--head);font-weight:700;color:var(--accent);font-size:9pt}.mc-l{font-size:6.6pt;line-height:1.25;display:flex;gap:3px}.mc-l b{color:var(--accent2)}
.mc-ln{flex:1;border-bottom:1px solid var(--line);min-height:0.28in}'''


def workbook():
    d = Doc(P.info, '4-Week Meal Prep Workbook', Theme(**{**T.__dict__, 'extra_css': CAL_CSS}), short='4-Week Meal Prep Operating System')
    d.cover('The 4-Week *Meal Prep* Operating System', 'Plan, shop, batch-cook and track a month of meals — with weekly planners, grocery lists, prep schedules, freezer and leftover trackers, and 28 sample meal combinations.',
            photo='meal3', style='split', kicker='Meal Prep Workbook', badge='45 pages', note='Plan · Shop · Prep · Store · Track')
    d.page('How the system works', [
        Lead('Meal prep is not about eating the same box of food all week. It is about making a few decisions once, shopping once and doing the slow jobs in one go — so weeknights are easy.'),
        Steps([('Set up (once)', 'Fill in the family preference sheet, check your equipment and stock your staples.'), ('Plan (15 minutes a week)', 'Choose meals on the weekly plan — start from the sample combinations if you like.'),
               ('Shop (once a week)', 'Use the quantity planner and grocery list so you buy what you need.'), ('Prep (1–3 hours)', 'Follow the batch cooking worksheet and prep schedule.'),
               ('Store & track', 'Label containers, log the freezer and leftovers, and record waste and spending.'), ('Review', 'Note what worked and adjust next week.')]),
        Callout('The sample combinations use general food categories so you can adapt them to your household\'s tastes, budget, dietary needs and cultural preferences. This workbook does not give nutritional or medical advice — follow guidance from a qualified professional for specific dietary needs.', 'Make it yours'),
    ], kicker='Start here')
    d.toc()
    d.divider('Set Up', 'Preferences, equipment, staples and substitutions.', photo='veg1')
    d.page('Four ways to meal prep', [
        *[Box(t, [Prose(b)], tone='soft') for t, b in [
            ('1 · Ingredient prep', 'Wash, chop and cook building blocks (grains, proteins, roasted veg, sauces) and mix them into different meals during the week. Most flexible.'),
            ('2 · Batch cooking', 'Cook one or two large recipes (chilli, curry, soup) and portion them for several meals or the freezer.'),
            ('3 · Full meal prep', 'Assemble complete meals in containers, ready to reheat. Great for lunches.'),
            ('4 · Freezer prep', 'Make meals or components to freeze for busy weeks. Label with the contents and date.')]],
        Callout('Most households mix approaches: ingredient prep for dinners, full prep for lunches and a few freezer meals as back-up.', 'Tip'),
    ])
    d.page('The mix-and-match meal formula', [
        Prose('Most meals combine a few building blocks. Plan the blocks, and the meals follow.'),
        Table([('Building block', 1.4), ('Ideas (adapt to your household)', 3.4), ('Prep ahead?', 1)], rows=0, first_col_bold=True, rowh='0.5in',
              data=[['Base', 'Rice, pasta, noodles, potatoes, couscous, bread, wraps, quinoa', 'Yes'], ['Protein', 'Chicken, beef, fish, eggs, tofu, beans, lentils, chickpeas', 'Yes'],
                    ['Vegetables', 'Roasted, steamed, raw, stir-fried — whatever is in season', 'Yes'], ['Sauce / flavour', 'Tomato sauce, curry, pesto, stir-fry sauce, dressings, spice mixes', 'Yes'],
                    ['Extras', 'Cheese, herbs, seeds, pickles, toppings', 'Some']]),
        Box('Example: one batch, three meals', [Steps([('Prep', 'Roast a tray of vegetables and cook a pot of rice and a protein.'), ('Meal 1', 'Grain bowl with dressing.'), ('Meal 2', 'Wrap with salad and sauce.'), ('Meal 3', 'Stir-fried rice with an egg or tofu.')], cols=4)], tone='soft'),
        Lines(3, 'My go-to building blocks', fill=True),
    ])
    d.page('Family meal preference sheet', [
        Table([('Name', 1.1), ('Favourite meals', 1.6), ('Will not eat', 1.3), ('Allergies / dietary needs*', 1.3), ('Lunch away from home?', 0.8)], rows=6, rowh='0.5in'),
        Cols([Box('Everyone loves', [Lines(4)])], [Box('Want to try', [Lines(4)])]),
        Cols([Box('Quick weeknight favourites', [Lines(4)])], [Box('Weekend / special meals', [Lines(4)])]),
        Callout('*Record allergies and dietary needs as advised by a doctor or dietitian, and check every label.', 'Allergies', kind='tip'),
    ])
    d.page('Kitchen equipment preparation checklist', [
        Cols(*[[Table([(g, 2.5), ('Have', 0.45), ('Need', 0.45)], rows=0, data=[[x_, '', ''] for x_ in its], check_cols={1, 2}, rowh='0.3in')] for g, its in
               [('Cooking', ['Large saucepan / stockpot', 'Frying pan / skillet', '2 baking trays', 'Casserole / oven dish', 'Slow / pressure cooker (optional)', 'Rice cooker (optional)', 'Sharp chef\'s knife', 'Large chopping board', 'Measuring cups / scales', 'Mixing bowls', 'Colander', 'Food processor or blender (optional)']),
                ('Storing', ['Meal prep containers (fridge)', 'Freezer-safe containers', 'Glass jars for sauces', 'Freezer bags', 'Labels / masking tape & marker', 'Muffin tin (portions & egg bites)', 'Ice cube trays (sauces, herbs)', 'Reusable wraps / foil', 'Lunch bags / cool packs', 'Fridge organiser bins', '', ''])]]),
        Lines(3, 'Equipment to buy or replace', fill=True),
    ])
    d.page('Pantry staples checklist', [
        Prose('Keep these stocked and most weeks need only a short fresh-food shop. Cross out what you never use and add your own.'),
        Cols(*[[Table([(g, 2.5), ('✓', 0.4)], rows=0, data=[[x_, ''] for x_ in its], check_cols={1}, rowh='0.28in') for g, its in grp] for grp in
               [[('Dry goods', ['Rice', 'Pasta', 'Oats', 'Noodles', 'Lentils / dried beans', 'Flour', '']), ('Tins & jars', ['Chopped tomatoes', 'Beans & chickpeas', 'Coconut milk', 'Stock cubes / bouillon', 'Tomato purée', ''])],
                [('Flavour', ['Oil', 'Vinegar', 'Soy sauce', 'Mustard', 'Dried herbs', 'Spices', 'Salt & pepper']), ('Freezer', ['Frozen vegetables', 'Frozen fruit', 'Bread', 'Peas / sweetcorn', ''])]]]),
        Lines(3, 'My household\'s extra staples', fill=True),
    ])
    d.page('Ingredient substitution notes', [
        Prose('Common cooking swaps for when you run out — always check labels for allergens and dietary needs.'),
        Table([('If you are out of…', 1.6), ('Try…', 2.6), ('Notes', 1.6)], rows=0, rowh='0.36in',
              data=[['Buttermilk', 'Milk with a little lemon juice or vinegar, rested a few minutes', ''], ['Fresh herbs', 'Dried herbs — use a smaller amount', ''], ['Breadcrumbs', 'Crushed crackers or oats', ''],
                    ['Rice', 'Another grain such as couscous, quinoa or bulgur', 'Cooking times differ'], ['Stock', 'Water plus a stock cube or bouillon', ''], ['Sour cream', 'Plain yoghurt', ''],
                    ['Canned tomatoes', 'Passata or chopped fresh tomatoes', ''], ['One vegetable', 'A similar vegetable that cooks in the same time', ''], ['', '', ''], ['', '', ''], ['', '', ''], ['', '', '']]),
        Lines(2, 'My household\'s swaps', fill=True),
    ])
    d.divider('28 Sample Combinations', 'A month of ideas built from flexible food categories.', photo='meal4')
    for k in (0, 14):
        d.page(f'28 sample meal combinations (days {k + 1}–{k + 14})', [
            Table([('Day', 0.45), ('Breakfast', 1.5), ('Lunch', 1.7), ('Dinner', 1.7), ('Snack', 1.1)], rows=0, first_col_bold=True, small=True, fill=True,
                  data=[[str(k + i + 1)] + list(c) for i, c in enumerate(COMBOS[k:k + 14])]),
        ], kicker='Sample combinations')
    calendar(d, '28-day meal planning calendar (sample)', COMBOS, True)
    calendar(d, '28-day meal planning calendar (blank)', COMBOS, False)
    d.divider('Four Weekly Plans', 'Plan, shop, quantify, batch-cook and prep — every week.', photo='veg2')
    for w in range(1, 5):
        week_pages(d, w)
    d.divider('Store, Track & Review', 'Inventory, freezer, leftovers, waste, budget and recipes.', photo='meal1')
    d.page('Food storage inventory', [
        Prose('A quick stock-take before you plan saves money. Use the "use by" column so nothing is forgotten.'),
        Table([('Item', 1.6), ('Location (fridge / cupboard)', 1.3), ('Qty', 0.5), ('Use / best before', 0.9), ('Plan to use in', 1.4)], rows=20, fill=True),
    ])
    d.page('Freezer meal tracker', [
        Table([('Meal / item', 1.7), ('Portions', 0.6), ('Date frozen', 0.8), ('Use by*', 0.8), ('Portions left (cross off)', 1.6)], rows=18, fill=True),
        Callout('*Follow packaging and your local food-safety guidance for freezer times, defrosting and reheating. Label every container with the contents and date.', 'Food safety'),
    ])
    d.page('Leftover management tracker', [
        Table([('Date made', 0.8), ('Leftover', 1.7), ('Portions', 0.6), ('Eat by*', 0.8), ('Plan (lunch, freeze, remix)', 1.6), ('Used ✓', 0.5)], rows=18, fill=True, check_cols={5}),
        Callout('*Cool leftovers promptly, refrigerate in covered containers and follow your local food-safety guidance on how long to keep them.', 'Food safety'),
    ])
    d.page('Food waste recording sheet', [
        Prose('Tracking what gets thrown away is the fastest way to plan better. Look for patterns every week.'),
        Table([('Date', 0.7), ('Item', 1.6), ('Amount', 0.8), ('Why? (went off, too much, forgotten…)', 2), ('Next time I will…', 1.6)], rows=14, fill=True),
        Cols([Box('Most-wasted items this month', [Lines(3)])], [Box('Changes to make', [Lines(3)])]),
    ])
    d.page('Monthly meal budget tracker', [
        Fields(['Month', 'Monthly food budget', 'Household size'], cols=3),
        Table([('Week', 0.8), ('Budget', 0.9), ('Groceries', 0.9), ('Top-up shops', 0.9), ('Takeaway / eating out', 1), ('Total spent', 0.9), ('Over / under', 0.9)], rows=0, first_col_bold=True, rowh='0.45in',
              data=[['Week 1', '', '', '', '', '', ''], ['Week 2', '', '', '', '', '', ''], ['Week 3', '', '', '', '', '', ''], ['Week 4', '', '', '', '', '', ''], ['Extra days', '', '', '', '', '', ''], ['Month total', '', '', '', '', '', '']]),
        Cols([Box('What went well', [Lines(4)])], [Box('Money-saving ideas for next month', [Lines(4)])]),
        Lines(2, 'Notes', fill=True),
    ])
    d.page('Recipe index', [
        Table([('Recipe', 1.8), ('Category', 1), ('Serves', 0.5), ('Freezes?', 0.6), ('Page / source', 1), ('Rating', 0.6)], rows=22, fill=True, check_cols={3}),
    ], kicker='Recipes')
    for i in range(2):
        d.page('Recipe page', [
            Fields(['Recipe name', 'Category', 'Serves', 'Prep time', 'Cook time', 'Freezes well?'], cols=3),
            Cols([Table([('Ingredients', 2), ('Qty', 0.6)], rows=14, rowh='0.3in')], [Lines(14, 'Method')], widths=[1, 1.3]),
            Fields(['Storage & reheating notes', 'Swaps / variations', 'Family rating'], cols=1),
        ], kicker='Recipes')
    return d


def planner():
    d = Doc(P.info, 'Editable Weekly Meal Planner', T, short='4-Week Meal Prep — Editable Planner')
    d.cover('Weekly *Meal* Planner', 'The two pages you will use every week — meal plan and grocery list. Edit in Word or Google Docs, or fill in the PDF on screen.', photo='groc2', style='split', kicker='Meal Prep Operating System')
    week_pages(d, 'A')
    return d


def spreadsheet(sample, path):
    today = dt.date.today()
    monday = today - dt.timedelta(days=today.weekday())
    x = XL(accent='#4E7D4A', soft='#EEF3E9', ink='#23302A', accent2='#E08A3C')
    x.instructions('Meal Prep Planner', 'Plan 28 days of meals, build your grocery list, track spending against budget and keep your freezer in check.', [
        ('Start here', ['1. Settings: enter your start date, household size and monthly budget.', '2. Meals: build your list of go-to meals (category, prep time, freezer-friendly).',
                        '3. Plan: pick breakfast, lunch, dinner and snack for each of the 28 days from the drop-downs (or type your own).', '4. Grocery: list items with week, category, quantity and estimated price; tick when bought.',
                        '5. Spending: log what you actually spend each week.', '6. Freezer: record meals you freeze — the use-by date and status calculate from the months you enter.', '7. Dashboard: see planned meals, grocery estimate, budget status and freezer alerts.']),
        ('Food safety', ['Enter freezer times that follow packaging and your local food-safety guidance. The spreadsheet only does the date maths.'])])
    S = x.sheet('Settings', 'Settings', widths=[30, 18])
    for i, (k, v, f) in enumerate([('Plan start date (a Monday works well)', monday - dt.timedelta(days=7) if sample else None, 'dd mmm yyyy'), ('Household size', 4 if sample else None, '0'), ('Monthly food budget', 600 if sample else None, '#,##0.00'), ('Freezer warning (days before use-by)', 14, '0')]):
        S.cell(row=5 + i, column=1, value=k); S.cell(row=5 + i, column=2, value=v)
    x.grid(S, 5, 8, 1, 2, inputs={2}, fmt={2: '#,##0.00'})
    S['B5'].number_format = 'dd mmm yyyy'; S['B6'].number_format = '0'; S['B8'].number_format = '0'
    x.dv_date(S, 'B5')
    M = x.sheet('Meals', 'Meal Library', 'Your go-to meals. These feed the drop-downs on the Plan sheet.', widths=[36, 14, 12, 14, 30])
    x.headers(M, 4, ['Meal', 'Meal type', 'Prep mins', 'Freezer-friendly', 'Notes'])
    lib = [('Overnight oats + fruit', 'Breakfast', 5, 'No'), ('Eggs or tofu scramble + toast', 'Breakfast', 10, 'No'), ('Breakfast muffins (batch)', 'Breakfast', 30, 'Yes'), ('Smoothie', 'Breakfast', 5, 'No'), ('Breakfast burrito (batch)', 'Breakfast', 30, 'Yes'),
           ('Grain bowl', 'Lunch', 15, 'No'), ('Soup (batch) + bread', 'Lunch', 40, 'Yes'), ('Wrap + salad', 'Lunch', 10, 'No'), ('Leftovers', 'Lunch', 5, 'No'), ('Pasta salad', 'Lunch', 15, 'No'),
           ('Tray bake', 'Dinner', 45, 'No'), ('Chilli (batch) + rice', 'Dinner', 50, 'Yes'), ('Stir-fry + rice', 'Dinner', 25, 'No'), ('Curry (batch) + rice', 'Dinner', 50, 'Yes'), ('Pasta bake', 'Dinner', 45, 'Yes'),
           ('Homemade pizza', 'Dinner', 40, 'Yes'), ('Tacos', 'Dinner', 30, 'No'), ('Slow-cooker stew', 'Dinner', 20, 'Yes'), ('Fruit', 'Snack', 0, 'No'), ('Yoghurt + granola', 'Snack', 2, 'No'), ('Veg sticks + dip', 'Snack', 5, 'No'), ('Crackers + spread', 'Snack', 2, 'No')]
    for i, row in enumerate(lib):
        x.put(M, 5 + i, 1, [list(row)])
    x.grid(M, 5, 104, 1, 5, inputs={1, 2, 3, 4, 5})
    x.dv_list(M, 'B5:B104', ['Breakfast', 'Lunch', 'Dinner', 'Snack']); x.dv_list(M, 'D5:D104', ['Yes', 'No'])
    Pn = x.sheet('Plan', '28-Day Meal Plan', 'Choose from the drop-downs (Meal Library) or type your own.', widths=[7, 14, 8, 28, 28, 28, 22])
    x.headers(Pn, 4, ['Day', 'Date', 'Week', 'Breakfast', 'Lunch', 'Dinner', 'Snack'])
    for i in range(28):
        r = 5 + i
        Pn.cell(row=r, column=1, value=i + 1)
        Pn.cell(row=r, column=2, value=f'=IF(Settings!$B$5="","",Settings!$B$5+{i})')
        Pn.cell(row=r, column=3, value=f'=INT((A{r}-1)/7)+1')
        if sample:
            pick = [lib[i % 5][0], lib[5 + i % 5][0], lib[10 + i % 8][0], lib[18 + i % 4][0]]
            if i % 7 == 6:
                pick[1] = ''
            for j, v in enumerate(pick):
                Pn.cell(row=r, column=4 + j, value=v or None)
    x.grid(Pn, 5, 32, 1, 7, inputs={4, 5, 6, 7}, fmt={2: 'ddd dd mmm'})
    x.dv_list(Pn, 'D5:G32', 'Meals!$A$5:$A$104')
    G = x.sheet('Grocery', 'Grocery List', 'Tick "Bought" when it is in the basket.', widths=[30, 8, 30, 10, 10, 12, 12, 9])
    x.headers(G, 4, ['Item', 'Week', 'Category', 'Qty', 'Unit', 'Est. price', 'Line total', 'Bought'])
    groc = [('Oats', 1, 'Grains, bread & pasta', 1, 'bag', 2.10), ('Rice', 1, 'Grains, bread & pasta', 2, 'kg', 1.80), ('Chicken or tofu', 1, 'Protein (meat, fish, eggs, tofu, beans)', 2, 'pack', 4.50), ('Mixed vegetables', 1, 'Fruit & vegetables', 3, 'bag', 1.60),
            ('Bananas', 1, 'Fruit & vegetables', 1, 'bunch', 1.20), ('Yoghurt', 1, 'Dairy & alternatives', 2, 'pot', 1.90), ('Chopped tomatoes', 1, 'Tins, jars & dry goods', 4, 'tin', 0.70), ('Pasta', 2, 'Grains, bread & pasta', 2, 'bag', 1.10),
            ('Cheese', 2, 'Dairy & alternatives', 1, 'block', 3.40), ('Beans', 2, 'Tins, jars & dry goods', 4, 'tin', 0.65), ('Frozen peas', 2, 'Frozen', 1, 'bag', 1.50), ('Wraps', 2, 'Grains, bread & pasta', 2, 'pack', 1.50)]
    for i in range(300):
        r = 5 + i
        G.cell(row=r, column=7, value=f'=IF(OR(D{r}="",F{r}=""),"",D{r}*F{r})')
    if sample:
        for i, row in enumerate(groc):
            x.put(G, 5 + i, 1, [list(row)])
            G.cell(row=5 + i, column=8, value='✓' if i < 7 else None)
    x.grid(G, 5, 304, 1, 8, inputs={1, 2, 3, 4, 5, 6, 8}, fmt={6: '#,##0.00', 7: '#,##0.00'})
    x.dv_list(G, 'C5:C304', GROCERY_CATS); x.dv_list(G, 'B5:B304', ['1', '2', '3', '4']); x.dv_list(G, 'H5:H304', ['✓'])
    G.freeze_panes = 'A5'
    W = x.sheet('Spending', 'Weekly Spending', 'Log actual spending. Budget per week = monthly budget ÷ 4.', widths=[12, 14, 14, 14, 16, 14, 14])
    x.headers(W, 4, ['Week', 'Budget', 'Groceries', 'Top-ups', 'Takeaway / out', 'Total', 'Over / under'])
    spend = [(140, 18, 25), (152, 10, 0), (None, None, None), (None, None, None)]
    for i in range(4):
        r = 5 + i
        W.cell(row=r, column=1, value=f'Week {i + 1}')
        W.cell(row=r, column=2, value='=IF(Settings!$B$7="","",Settings!$B$7/4)')
        if sample and spend[i][0] is not None:
            for j in range(3):
                W.cell(row=r, column=3 + j, value=spend[i][j])
        W.cell(row=r, column=6, value=f'=SUM(C{r}:E{r})')
        W.cell(row=r, column=7, value=f'=IF(OR(B{r}="",F{r}=0),"",B{r}-F{r})')
    W.cell(row=9, column=1, value='Month'); W.cell(row=9, column=2, value='=SUM(B5:B8)'); W.cell(row=9, column=6, value='=SUM(F5:F8)'); W.cell(row=9, column=7, value='=IF(F9=0,"",B9-F9)')
    x.grid(W, 5, 9, 1, 7, inputs={3, 4, 5}, fmt={2: '#,##0.00', 3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00', 6: '#,##0.00', 7: '#,##0.00;[Red]-#,##0.00'})
    Fz = x.sheet('Freezer', 'Freezer Tracker', 'Enter months to use within, following packaging/local guidance.', widths=[30, 10, 14, 12, 14, 10, 14])
    x.headers(Fz, 4, ['Meal / item', 'Portions', 'Date frozen', 'Use within (months)', 'Use by', 'Days left', 'Status'])
    if sample:
        fz = [('Chilli', 4, 70, 3), ('Soup', 3, 20, 3), ('Breakfast muffins', 8, 85, 3), ('Curry', 2, 5, 3), ('Pasta bake', 0, 40, 3)]
        for i, (m, p, ago, mo) in enumerate(fz):
            x.put(Fz, 5 + i, 1, [[m, p, today - dt.timedelta(days=ago), mo]])
        FZ[:] = fz
    for r in range(5, 105):
        Fz.cell(row=r, column=5, value=f'=IF(OR(C{r}="",D{r}=""),"",EDATE(C{r},D{r}))')
        Fz.cell(row=r, column=6, value=f'=IF(E{r}="","",E{r}-TODAY())')
        Fz.cell(row=r, column=7, value=f'=IF(A{r}="","",IF(B{r}=0,"USED UP",IF(E{r}="","",IF(F{r}<0,"PAST DATE",IF(F{r}<=Settings!$B$8,"USE SOON","OK")))))')
    x.grid(Fz, 5, 104, 1, 7, inputs={1, 2, 3, 4}, fmt={3: 'dd mmm yyyy', 5: 'dd mmm yyyy', 6: '0'})
    x.dv_date(Fz, 'C5:C104'); x.dv_num(Fz, 'D5:D104', 0, 24)
    x.cf(Fz, 'G5:G104', 'G5="PAST DATE"', 'FDE2DC', 'B5422B', bold=True); x.cf(Fz, 'G5:G104', 'G5="USE SOON"', 'FFF1D6', '9A6A10', bold=True); x.cf(Fz, 'G5:G104', 'G5="OK"', 'E6F2E2', '3C6E38', bold=True)
    D = x.sheet('Dashboard', 'Meal Prep Dashboard', widths=[28, 14, 4, 28, 14, 4, 28, 14])
    x.kpi(D, 4, 1, 'MEALS PLANNED (OF 112)', '=COUNTA(Plan!D5:G32)', '0')
    x.kpi(D, 4, 4, 'GROCERY ESTIMATE', '=SUM(Grocery!G5:G304)', '#,##0.00')
    x.kpi(D, 4, 7, 'ITEMS STILL TO BUY', '=COUNTA(Grocery!A5:A304)-COUNTIF(Grocery!H5:H304,"✓")', '0')
    x.kpi(D, 7, 1, 'SPENT THIS MONTH', '=Spending!F9', '#,##0.00')
    x.kpi(D, 7, 4, 'BUDGET REMAINING', '=IF(Settings!B7="","",Settings!B7-Spending!F9)', '#,##0.00')
    x.kpi(D, 7, 7, 'FREEZER: USE SOON / PAST', '=COUNTIF(Freezer!G5:G104,"USE SOON")+COUNTIF(Freezer!G5:G104,"PAST DATE")', '0')
    x.section(D, 'A11', 'Grocery estimate by week')
    x.headers(D, 12, ['Week', 'Estimate', '', 'Actual spend'], fill='E08A3C')
    for i in range(4):
        r = 13 + i
        D.cell(row=r, column=1, value=i + 1)
        D.cell(row=r, column=2, value=f'=SUMIF(Grocery!$B$5:$B$304,A{r},Grocery!$G$5:$G$304)')
        D.cell(row=r, column=4, value=f'=Spending!F{5 + i}')
    x.grid(D, 13, 16, 1, 4, fmt={2: '#,##0.00', 4: '#,##0.00'})
    x.chart(D, 'bar', 'F11', Reference(D, min_col=4, min_row=12, max_row=16), Reference(D, min_col=1, min_row=13, max_row=16), 'Actual spend by week', w=14, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


FZ = []

SALES = dict(
    name='The 4-Week Meal Prep Operating System', price='$12', tagline='Plan, shop, batch-cook and track a month of meals — a 45-page workbook, editable planner and smart spreadsheet.',
    cover_text='THE 4-WEEK MEAL PREP OPERATING SYSTEM — 45-page workbook · 28 sample combinations · Planner spreadsheet',
    description="""Dinner decisions every night are draining. **The 4-Week Meal Prep Operating System** turns meal planning into a simple weekly routine: plan, shop, prep, store and track.

The **45-page workbook** covers set-up first, with four ways to meal prep, a mix-and-match meal formula, a **family meal preference sheet**, a **kitchen equipment checklist**, a pantry staples list and **ingredient substitution notes**. Then come **28 sample meal-planning combinations** built from flexible food categories, shown as a list and on a **28-day calendar**, plus a blank calendar.

**Four complete weekly sections** each include a meal plan (breakfast, lunch, dinner and snack every day), a **grocery list** by store section, an **ingredient quantity planner**, a **batch cooking worksheet**, and a **prep schedule with weekly checklist**.

The tracking section has a **food storage inventory**, **freezer meal tracker**, **leftover tracker**, **food waste sheet**, **monthly budget tracker** and **recipe pages**.

The **Meal Prep Planner spreadsheet** includes a meal library, a 28-day plan with drop-downs, a grocery list with line totals, weekly spending against budget, a freezer tracker with use-by dates and alerts, and a dashboard.

The combinations use general food categories, so they adapt to your household's tastes, budget and dietary needs. They are not nutrition advice.""",
    customer='Busy households, working parents, students and anyone who wants to spend less time deciding what to eat, waste less food and keep grocery spending on track.',
    benefits=['Decide meals once a week, not every night', 'Shop with a complete, organised list', 'Batch-cook efficiently with a clear schedule', 'Waste less with freezer, leftover and waste trackers', 'Keep spending on track with the budget tracker', '28 sample combinations to get started',
              'Adapt every idea to your family', 'Store recipes in one place', 'Use on paper, in Word or in the spreadsheet', 'Evergreen — start any week of the year'],
    included=['45-page Meal Prep Workbook (US Letter + A4)', '28 sample meal combinations + sample 28-day calendar', 'Blank 28-day calendar', '4 weekly meal plans', '4 grocery lists', '4 ingredient quantity planners', '4 batch cooking worksheets', '4 prep schedules & checklists',
              'Family preference sheet', 'Equipment & pantry checklists', 'Substitution notes', 'Storage, freezer, leftover & waste trackers', 'Monthly budget tracker', 'Recipe index & pages', 'Editable Weekly Meal Planner (DOCX + PDF)', 'Meal Prep Planner spreadsheet (blank + sample)', 'Quick-Start Guide'],
    how=['Fill in the set-up pages once.', 'Plan your week — use the sample combinations if you like.', 'Build your grocery list with the quantity planner.', 'Prep using the batch worksheet and schedule.', 'Track freezer, leftovers, waste and spending.'],
    faq=[('Does it include recipes?', 'It includes 28 flexible meal combinations and recipe pages for your own recipes — not a recipe book.'), ('Is it suitable for special diets?', 'The categories are customisable. It does not give nutrition or medical advice — follow your professional\'s guidance.'),
         ('Does the spreadsheet work in Google Sheets?', 'It was tested in LibreOffice and is built with standard Excel functions. A Google Sheets import guide is included.'), ('Which currency?', 'Any — the spreadsheet uses plain numbers.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Meal Prep Planner Workbook', '4-Week Meal Planning System', 'Monthly Meal Planner & Grocery List', 'Batch Cooking Planner Kit', 'Family Meal Prep Organizer'],
    keywords=['meal prep planner', 'meal planning printable', 'weekly meal planner', 'grocery list printable', 'batch cooking plan', 'meal prep for beginners', 'family meal planner', 'freezer meal tracker', 'food budget tracker', 'meal planner spreadsheet'],
    pins=['How to meal prep for a whole month', 'The mix-and-match meal formula', '28 days of meal ideas (printable)', 'Weekly meal prep checklist', 'Grocery list by store section', 'Batch cooking worksheet',
          'Stop wasting food: track this', 'Freezer meal tracker printable', 'Meal prep budget tracker', '4 ways to meal prep (which suits you?)'],
    carousels=['4 ways to meal prep', 'One batch, three meals', 'Plan–shop–prep–store–track', 'A week of meals from building blocks', 'Inside the workbook'],
    ads=['Stacked containers: "A month of meals, planned in minutes."', 'Calendar spread: "28 days of ideas."', 'Spreadsheet dashboard: "See your food budget at a glance."', 'Grocery bag: "Shop once. Eat well all week."', 'Freezer tracker: "Know what is in your freezer."'],
    hooks=['What\'s for dinner? Decided — for the whole month.', 'One prep session, five easy weeknights.', 'Food waste starts with no plan.', 'Your grocery list, already organised.', 'Meal prep that adapts to your family.'],
    upsells=['Family Budget & Expense Tracker', 'Weekly Cleaning System', 'Moving Day Planner (Product 03)', 'Bundle: Organised Home Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Meal_Prep_Workbook', '45-page meal prep workbook', docx=True, docx_desc='Editable workbook')
    pl = planner()
    P.add_doc(pl, 'Weekly_Meal_Planner', 'Editable weekly meal planner (meal plan, grocery list, quantities, batch worksheet, prep checklist)', docx=True, docx_desc='Editable weekly meal planner', fillable=True)
    qs = quickstart(P, T, 'Welcome! Fill in the set-up pages once, then spend 15 minutes each week planning with the weekly section — or use the spreadsheet.',
                    [('Set up', 'Preference sheet, equipment and pantry checklists.'), ('Browse the 28 combinations', 'Use them as-is or swap the categories.'), ('Plan week 1', 'Meal plan, then quantities, then grocery list.'),
                     ('Prep', 'Batch cooking worksheet + prep schedule.'), ('Track', 'Freezer, leftovers, waste and budget.')],
                    [('Meal_Prep_Workbook_*.pdf', '45-page workbook'), ('Weekly_Meal_Planner_*.pdf / _FILLABLE.pdf', 'Reusable weekly pages'), ('*_EDITABLE_*.docx', 'Editable versions'), ('Meal_Prep_Planner_BLANK.xlsx', 'Planner spreadsheet'), ('Meal_Prep_Planner_SAMPLE.xlsx', 'Filled example')],
                    sheet_steps=[('Settings', 'Start date, household size, budget.'), ('Meals & Plan', 'Build your library, then pick meals for 28 days.'), ('Grocery & Spending', 'List, tick off and log spending.'), ('Freezer', 'Use-by dates and alerts calculate automatically.')],
                    tips=['Plan around what is already in the fridge', 'Cook once, eat twice', 'Label everything with contents and date', 'Keep one "leftovers night" a week', 'Review waste and budget weekly'], photo='meal1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    blank, samp = P.path('SPREADSHEETS', 'Meal_Prep_Planner_BLANK.xlsx'), P.path('SPREADSHEETS', 'Meal_Prep_Planner_SAMPLE.xlsx')
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Meal_Prep_Planner_BLANK.xlsx', 'Meal prep planner — blank'); P.add_file('SPREADSHEETS/Meal_Prep_Planner_SAMPLE.xlsx', 'Meal prep planner — sample data')
    groc_total = round(sum(q * p for q, p in [(1, 2.10), (2, 1.80), (2, 4.50), (3, 1.60), (1, 1.20), (2, 1.90), (4, .70), (2, 1.10), (1, 3.40), (4, .65), (1, 1.50), (2, 1.50)]), 2)
    today = dt.date.today()

    def status(ago, mo, p):
        if p == 0:
            return 'USED UP'
        import calendar as cal
        d0 = today - dt.timedelta(days=ago)
        m = d0.month - 1 + mo
        y, m = d0.year + m // 12, m % 12 + 1
        ub = dt.date(y, m, min(d0.day, cal.monthrange(y, m)[1]))
        left = (ub - today).days
        return 'PAST DATE' if left < 0 else 'USE SOON' if left <= 14 else 'OK'
    sts = [status(a, m, p) for _, p, a, m in FZ]
    alerts = sum(1 for s in sts if s in ('USE SOON', 'PAST DATE'))
    P.add_xlsx_test(test_xlsx(samp, [('Dashboard', 'A5', 28 * 4 - 4, 'Meals planned = 108'), ('Dashboard', 'D5', lambda v: abs(v - groc_total) < 0.01, f'Grocery estimate = {groc_total}'), ('Dashboard', 'G5', 5, 'Items to buy = 5'),
                                    ('Dashboard', 'A8', 345, 'Spent = 345'), ('Dashboard', 'D8', 255, 'Budget remaining = 255'), ('Dashboard', 'G8', alerts, f'Freezer alerts = {alerts}'),
                                    ('Freezer', 'G5', sts[0], f'Chilli status {sts[0]}'), ('Freezer', 'G9', 'USED UP', 'Used-up status'), ('Plan', 'C33', None, 'Plan has 28 rows') if False else ('Plan', 'C32', 4, 'Day 28 is week 4'),
                                    ('Spending', 'G5', -33, 'Week 1 over by 33')]))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank meals 0'), ('Dashboard', 'D5', 0, 'Blank grocery 0'), ('Dashboard', 'G8', 0, 'Blank freezer alerts 0')]))
    pg = wb.find
    pv = Previews(P, T, ['meal1', 'veg1', 'meal3'], P.path('PDF', 'Meal_Prep_Workbook_US_LETTER.pdf'),
                  [pg('mix-and-match'), pg('Family meal'), pg('days 1–14'), pg('(sample)'), pg('Week 1 · Meal'), pg('Week 1 · Grocery'), pg('Week 1 · Batch'), pg('Freezer meal'), pg('Monthly meal budget')],
                  ['45-page workbook', '28 sample combos', '4 weekly plans', 'Planner spreadsheet'],
                  ['Four weekly meal plans', 'Breakfast, lunch, dinner & snack', 'Grocery lists by section', 'Ingredient quantity planner', 'Batch cooking worksheet', 'Prep schedule & checklist', '28 sample combinations', '28-day calendar',
                   'Freezer, leftover & waste trackers', 'Monthly budget tracker', 'Recipe pages', 'Meal Prep Planner spreadsheet'],
                  xlsx_mock=xlsx_html(recalc(samp), 'Plan', max_rows=14, max_cols=7, start_row=4, title='Meal_Prep_Planner.xlsx', col_w=[40, 90, 50, 170, 150, 150, 120]),
                  labels={pg('mix-and-match'): 'Meal formula', pg('Family meal'): 'Preferences', pg('days 1–14'): '28 combinations', pg('(sample)'): '28-day calendar', pg('Week 1 · Meal'): 'Weekly meal plan',
                          pg('Week 1 · Grocery'): 'Grocery list', pg('Week 1 · Batch'): 'Batch cooking', pg('Freezer meal'): 'Freezer tracker', pg('Monthly meal budget'): 'Budget tracker',
                          'use_head': 'A month of meals, sorted', 'use_sub': 'Plan, shop, prep and track — on paper, in Word or in the spreadsheet.',
                          'files': [('PDF', '45-page workbook — Letter & A4'), ('PDF', 'Weekly planner (fillable)'), ('DOCX', 'Editable workbook & planner'), ('XLSX', 'Meal Prep Planner spreadsheet')]})
    pv.build()
    finish(P, 'A complete 4-week meal prep system: 45-page workbook, editable weekly planner and a formula-tested planner spreadsheet.',
           '1. Open the Quick-Start Guide.\n2. Print `PDF/Meal_Prep_Workbook_US_LETTER.pdf` (or A4).\n3. Reuse `Weekly_Meal_Planner` each week, or plan in `SPREADSHEETS/Meal_Prep_Planner_BLANK.xlsx`.', SALES, compat=COMPAT,
           extra='The 28 sample combinations use general, customisable food categories. This product does not provide nutritional, medical or food-safety advice — follow packaging and local food-safety guidance.')


if __name__ == '__main__':
    build()
