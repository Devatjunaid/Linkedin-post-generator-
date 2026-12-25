from products.common import *
from products.p19_data import DESCRIPTIONS, FORMULAS, PIN_HEADLINES, PIN_CONCEPTS, SUPPORT
import datetime as dt
import math
from openpyxl.styles import Font
from engine.xl import BOX

T = Theme(head='Bricolage Grotesque', body='Inter', paper='#FFFFFF', ink='#1F1B2E', muted='#6C6880', accent='#6B4EFF', accent2='#FF8A5B',
          soft='#F1EEFF', line='#E1DCF5', header='left', cb='round', head_weight=700, radius='10px', head_track='-0.02em', body_size='9.5pt')
P = Product(19, '19_DIGITAL_PRODUCT_SELLER_LAUNCH_KIT', 'The Digital Product Seller Launch Kit',
            'Research, build, price, package and launch your own digital products — a 70-page workbook, swipe files and a seller dashboard.', T, '$15', 'Freelancers & Business')

CSS = '''.raw:has(.desc){display:flex;flex-direction:column;min-height:0}
.desc{flex:1;border:1px solid var(--line);border-radius:12px;padding:18px 22px;display:flex;flex-direction:column;justify-content:center}.desc h4{font-family:var(--head);font-size:17pt;margin:0 0 6px}
.desc .dm{font-size:7.5pt;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:6px}.desc p{font-size:10.8pt;line-height:1.6;margin:0 0 10px}
.desc ul{margin:0 0 10px;padding-left:1.2em;font-size:10.2pt;line-height:1.6}.desc .who{font-size:10pt;font-style:italic;color:var(--muted)}
.desc .why{margin-top:12px;padding:10px 12px;background:var(--soft);border-radius:8px;font-size:8.8pt;color:var(--ink)}.desc .why b{color:var(--accent)}'''
TH = Theme(**{**T.__dict__, 'extra_css': CSS})
NOTE = 'These tools help you plan and make informed decisions. They do not guarantee sales, revenue or search ranking — results depend on your product, audience, marketing and market.'


def desc_card(d_):
    name, typ, style, body, bullets, who = d_
    html = (f'<div class="desc"><div class="dm">{esc(typ)} · {esc(style)}</div><h4>{esc(name)}</h4><p>{esc(body)}</p><ul>{"".join(f"<li>{esc(b)}</li>" for b in bullets)}</ul>'
            f'<div class="who">{esc(who)}</div><div class="why"><b>Why it works:</b> {esc(WHY[style])}</div></div>')
    return Raw(html, fill=True, docx_text=lambda w: (w.para(f'{name} — {typ} ({style})', bold=True), w.para(body), [w.para('• ' + b) for b in bullets], w.para(who, italic=True)))


WHY = {'Problem → solution': 'Opens with a situation the buyer recognises, then shows exactly how the product helps.', 'Benefit-led': 'Leads with the result the buyer wants, then lists features that deliver it.',
       'Story': 'A short, relatable moment makes the buyer feel understood before the product appears.', 'Feature list': 'Clear and scannable — ideal for practical products where buyers compare features.',
       'Sensory': 'Describes look and feel, which matters most for art, design and gift-style products.', 'Outcome-first': 'States the transformation in the first sentence, then removes doubt with specifics.'}


def workbook():
    d = Doc(P.info, 'Digital Product Launch Workbook', TH, short='Launch Workbook')
    d.cover('Digital Product *Launch* Workbook', 'Research, build, price, package and launch digital products people want — step by step.', photo='dp3', style='split', kicker='The Digital Product Seller Launch Kit', badge='20 templates')
    d.page('How to use this workbook', [
        Lead('This workbook takes one product idea from a blank page to launch day and beyond. Work through it in order the first time; afterwards, reuse the templates for every new product.'),
        Table([('Stage', 1.2), ('Templates', 3.4), ('Time', 0.8)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[['1. Research', 'Idea brainstorm · Customer problem · Buyer persona · Competitor research · Demand tracker · Differentiation · Validation scorecard', '1–2 weeks'],
                    ['2. Build', 'Feature planning · Content outline · Production timeline · Quality checklist', '2–4 weeks'], ['3. Price', 'Pricing calculator · Platform fee calculator · Break-even calculator', '1 day'],
                    ['4. Package', 'Listing title worksheet · Description framework · Image planning', '2–3 days'], ['5. Launch & improve', 'Launch checklist · Launch calendar · Feedback form · Improvement tracker', 'Ongoing']]),
        Callout(NOTE, 'Honest note'),
        Box('My launch commitment', [Fields(['Product working title', 'Target launch date', 'Hours per week I can give', 'Why this matters to me'], cols=2)], tone='soft'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, stage, more=()):
        n[0] += 1
        d.page(title, blocks, kicker=f'Template {n[0]:02d} · {stage}')
        d.pages[-1].tid = n[0]
        for t2, b2 in more:
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {stage}')
            d.pages[-1].tid = n[0]

    d.divider('Research', 'Find a problem worth solving — and people who will pay.', photo='dp6')
    tp('Digital product idea brainstorm', [
        Prose('Write freely. Quantity first, judgement later. Aim for 20+ ideas across the prompts below.'),
        Cols([Box('What I know well (skills, jobs, hobbies)', [Lines(6)])], [Box('What people ask me for help with', [Lines(6)])]),
        Cols([Box('Problems I have solved for myself', [Lines(6)])], [Box('Tools I made for myself that others could use', [Lines(6)])]),
    ], 'Research', more=[('Idea brainstorm — idea list & filter', [
        Table([('Idea', 2.2), ('Format', 0.9), ('I can make it', 0.7), ('I enjoy it', 0.6), ('Clear buyer', 0.6), ('Total', 0.5)], rows=18, fill=True),
        Callout('Score each filter 1–3. Take your top three ideas into the customer problem worksheet.', 'Next step')]),
        ('Idea brainstorm — format explorer', [
            Table([('Format', 1.4), ('Good for', 2.4), ('My idea in this format', 2.2)], rows=0, rowh='0.5in', first_col_bold=True,
                  data=[['Printable PDF', 'Planners, checklists, worksheets, guides', ''], ['Spreadsheet', 'Trackers, calculators, budgets, dashboards', ''], ['Editable templates', 'Documents, proposals, résumés, social posts', ''],
                        ['Digital art / clipart', 'Illustrations, patterns, graphics', ''], ['Card deck / prompts', 'Journaling, learning, conversation', ''], ['Workbook / course', 'Teaching a skill step by step', ''],
                        ['Bundle', 'Several related tools together', ''], ['Swipe file', 'Examples, scripts, formulas', ''], ['Other', '', '']])])])
    tp('Customer problem identification worksheet', [
        Fields(['Product idea', 'Who has this problem?'], cols=2),
        Table([('Question', 2.4), ('My answer', 3.6)], rows=0, rowh='0.58in', first_col_bold=True,
              data=[[q, ''] for q in ['What problem or frustration do they have?', 'When and where does it show up?', 'What does it cost them (time, money, stress)?', 'What have they already tried?', 'Why did those not work?',
                                      'What words do they use to describe it?', 'What would "solved" look like?', 'How urgent is it (1–5)?']]),
        Lines(3, 'Problem statement: "[Audience] struggle with [problem] because [reason], so they need [solution]."', fill=True),
    ], 'Research')
    tp('Buyer persona template', [
        Fields(['Persona name', 'Age range', 'Location', 'Life / work situation', 'Where they spend time online', 'Budget for products like this'], cols=2),
        Cols([Box('Goals', [Lines(5)])], [Box('Frustrations', [Lines(5)])]),
        Cols([Box('What they search for', [Lines(5)])], [Box('Objections to buying', [Lines(5)])]),
        Box('A day in their life (where your product fits)', [Lines(4)], tone='soft'),
    ], 'Research', more=[('Buyer persona — second persona', [
        Fields(['Persona name', 'Age range', 'Situation', 'Main goal'], cols=2),
        Cols([Box('Frustrations', [Lines(6)])], [Box('Objections', [Lines(6)])]),
        Box('How my product helps this persona differently', [Lines(5)]), Lines(3, 'Notes', fill=True)])])
    tp('Competitor research worksheet', [
        Fields(['Search terms used', 'Platforms checked'], cols=2),
        Table([('Product / shop', 1.4), ('Price', 0.6), ('Format & size', 1.0), ('Strengths', 1.3), ('Weaknesses / gaps', 1.3), ('Review themes', 1.1)], rows=10, rowh='0.62in'),
        Callout('Look at reviews for what buyers love and what they wish were different — the gaps are your opportunity. Never copy another seller\'s content or designs.', 'Tip'),
    ], 'Research', more=[('Competitor research — summary', [
        Cols([Box('What every competitor does (expected)', [Lines(6)])], [Box('What nobody does well (gap)', [Lines(6)])]),
        Table([('', 1.6), ('Low', 1.0), ('Typical', 1.0), ('High', 1.0)], rows=0, rowh='0.42in', first_col_bold=True, title='Price range seen', data=[['Price', '', '', ''], ['Pages / items', '', '', ''], ['Extras included', '', '', '']]),
        Lines(5, 'My positioning idea', fill=True)])])
    tp('Product demand research tracker', [
        Prose('Collect evidence that people want this. Each row is one signal you found.'),
        Table([('Date', 0.7), ('Source (search, forum, platform…)', 1.6), ('What I found', 2.4), ('Strength 1–3', 0.7), ('Link / note', 1.0)], rows=16, fill=True),
    ], 'Research', more=[('Demand research — signal summary', [
        Table([('Signal type', 2.0), ('Count', 0.6), ('Strongest example', 3.4)], rows=0, rowh='0.52in', first_col_bold=True,
              data=[[s, '', ''] for s in ['Search suggestions & related searches', 'Competitors with reviews', 'Questions in forums / groups', 'Requests from my audience', 'Bestseller or trending lists', 'Pre-orders / waitlist sign-ups']]),
        Lines(5, 'My demand conclusion', fill=True)])])
    tp('Product differentiation worksheet', [
        Table([('Angle', 1.4), ('How competitors do it', 2.2), ('How I will do it differently', 2.4)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[[a, '', ''] for a in ['Audience (more specific)', 'Format', 'Design / style', 'Depth / completeness', 'Ease of use', 'Extras / bonuses', 'Support & updates', 'Price point']]),
        Box('My one-sentence difference', [Lines(2)], tone='soft'),
    ], 'Research')
    tp('Product validation scorecard', [
        Fields(['Product idea', 'Date'], cols=2),
        Table([('Criterion', 2.4), ('Score 1–5', 0.7), ('Evidence', 2.9)], rows=0, rowh='0.48in', first_col_bold=True,
              data=[[c, '', ''] for c in ['Clear, specific buyer', 'Painful or desirable problem', 'Evidence of demand', 'Competitors exist (market is real)', 'I can make it better or different', 'I can create it in my time frame',
                                          'Price covers my time and costs', 'I can reach buyers (audience or platform)', 'Easy to explain in one sentence', 'I am excited to make it']]),
        Fields(['Total (out of 50)', 'Decision: go / refine / park'], cols=2),
        Callout('A high score means the idea is worth testing — not that it will sell. Many sellers validate further with a waitlist or a small first version.', 'Reading your score'),
    ], 'Research')
    d.page('Keyword & search phrase worksheet', [
        Prose('List the words your buyers actually type. Use platform search suggestions, related searches and the words in competitor reviews.'),
        Table([('Search phrase', 2.4), ('Where found', 1.2), ('Competition (L/M/H)', 1.0), ('Fits my product?', 0.9), ('Use in', 0.9)], rows=18, fill=True),
    ], kicker='Research')
    d.page('Product ladder & roadmap', [
        Prose('Plan how products connect: a small entry product, a core product and a bigger bundle or premium version.'),
        Table([('Level', 1.0), ('Product idea', 2.0), ('Price range', 0.9), ('Who it is for', 1.4), ('Target date', 0.8)], rows=0, rowh='0.7in', first_col_bold=True,
              data=[['Free / lead magnet', '', '', '', ''], ['Entry product', '', '', '', ''], ['Core product', '', '', '', ''], ['Bundle', '', '', '', ''], ['Premium / custom', '', '', '', '']]),
        Lines(5, 'How buyers move from one level to the next', fill=True),
    ], kicker='Research')
    d.divider('Build', 'Plan features, outline content and create to a schedule.', photo='free7')
    tp('Product feature planning sheet', [
        Table([('Feature / component', 2.0), ('Problem it solves', 2.0), ('Must / nice', 0.7), ('Effort S/M/L', 0.7), ('Version', 0.6)], rows=14, rowh='0.46in'),
        Lines(3, 'What I will deliberately leave out of version 1', fill=True),
    ], 'Build')
    tp('Product content outline', [
        Fields(['Product', 'Format', 'Total pages / items', 'File types'], cols=2),
        Table([('#', 0.3), ('Section / page / file', 2.2), ('Purpose', 2.0), ('Pages', 0.6), ('Done', 0.5)], rows=0, rowh='0.42in', check_cols={4}, data=[[str(i), '', '', '', ''] for i in range(1, 17)]),
    ], 'Build', more=[('Content outline — bonuses & extras', [
        Table([('Extra', 2.0), ('Why buyers value it', 2.6), ('Effort', 0.7), ('Include?', 0.6)], rows=8, rowh='0.48in', check_cols={3}),
        Cols([Box('Instructions / quick-start must cover', [Lines(6)])], [Box('Licence / terms to include', [Lines(6)])])])])
    tp('Production timeline', [
        Fields(['Start date', 'Launch date'], cols=2),
        Table([('Task', 2.2), ('Start', 0.7), ('Due', 0.7), ('Hours', 0.6), ('Status', 0.8), ('Done', 0.5)], rows=0, rowh='0.42in', check_cols={5},
              data=[[t, '', '', '', '', ''] for t in ['Final outline', 'Draft content', 'Design / layout', 'Create extras', 'Self-check & edit', 'Test with 2–3 people', 'Fix feedback', 'Export final files', 'Create mockups & images', 'Write listing',
                                                      'Set up product page', 'Prepare launch content', 'Launch!', '', '']]),
    ], 'Build')
    tp('Product quality checklist', [
        Cols([Checklist(['Spelling and grammar checked', 'Consistent fonts, colours and spacing', 'Every page has a clear purpose', 'No placeholder or "lorem ipsum" text', 'Page numbers and contents correct', 'Links work', 'Prints correctly on Letter and A4'], title='Content & design')],
             [Checklist(['Files open on Windows, Mac and mobile', 'Spreadsheet formulas tested', 'Fillable fields work (if any)', 'File names are clear', 'Instructions included', 'Licence / terms included', 'File size reasonable'], title='Files')]),
        Checklist(['Tested by at least two people', 'Feedback addressed', 'Listing matches what is delivered', 'Preview images show real pages'], title='Before launch', cols=2),
        Lines(4, 'Issues to fix', fill=True),
    ], 'Build')
    d.divider('Price', 'Calculate prices, fees and your break-even point.', photo='dp1')
    tp('Product pricing calculator', [
        Prose('Use this worksheet (or the Calculators tab in the spreadsheet) to find a price that covers your time and costs, then compare it with the market.'),
        Table([('Line', 0.4), ('Item', 2.6), ('How to calculate', 2.0), ('Amount', 1.0)], rows=0, rowh='0.42in',
              data=[['A', 'Hours to create', '', ''], ['B', 'Value of your hour', '', ''], ['C', 'Time cost', 'A × B', ''], ['D', 'Other costs (fonts, tools, images)', '', ''], ['E', 'Total to recover', 'C + D', ''],
                    ['F', 'Sales you expect in 12 months (be cautious)', '', ''], ['G', 'Net needed per sale', 'E ÷ F', ''], ['H', 'Platform fee % (incl. payment processing)', '', ''], ['I', 'Fixed fees per sale', '', ''],
                    ['J', 'Price to recover costs', '(G + I) ÷ (1 − H)', ''], ['K', 'Competitor price range', 'Low – high', ''], ['L', 'My chosen price', '', '']]),
        Callout('Worked example: 20 hours × 25 = 500 + 40 costs = 540. Expecting 60 sales → 9.00 net per sale. With 10% fees and 0.30 fixed: (9.00 + 0.30) ÷ 0.90 = 10.33 → price around 10–12, if the market supports it.', 'Example'),
    ], 'Price')
    tp('Platform fee calculator', [
        Prose('Fees change, so enter the current fees from each platform\'s pricing page. The spreadsheet version does the maths for you.'),
        Table([('', 1.5), ('Platform 1', 1.1), ('Platform 2', 1.1), ('Platform 3', 1.1)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[r, '', '', ''] for r in ['Platform name', 'Listing / monthly fee', 'Transaction fee %', 'Fixed fee per sale', 'Payment processing %', 'Processing fixed fee', 'My price', 'Total fees per sale', 'Net per sale', 'Net as % of price']]),
        Callout('Total fees per sale = price × (transaction % + processing %) + fixed fees. Net = price − total fees. Taxes (e.g. VAT/sales tax) may also apply — check your local rules.', 'Formula'),
    ], 'Price')
    tp('Break-even calculator', [
        Table([('Line', 0.4), ('Item', 2.8), ('How to calculate', 1.8), ('Amount', 1.0)], rows=0, rowh='0.46in',
              data=[['A', 'One-off costs (tools, design assets, your time if you count it)', '', ''], ['B', 'Monthly costs (subscriptions, ads)', '', ''], ['C', 'Months to recover over', '', ''], ['D', 'Total to recover', 'A + B × C', ''],
                    ['E', 'Net per sale (after fees)', 'From fee calculator', ''], ['F', 'Break-even sales', 'D ÷ E (round up)', ''], ['G', 'Sales per month needed', 'F ÷ C', '']]),
        Callout('Example: 300 one-off + 15/month for 6 months = 390. Net per sale 9.40 → 390 ÷ 9.40 = 41.5 → 42 sales, about 7 per month.', 'Example'),
        Lines(4, 'What this tells me', fill=True),
    ], 'Price')
    d.page('Pricing strategy & bundles', [
        Table([('Option', 1.3), ('What is included', 2.4), ('Price', 0.8), ('Net after fees', 0.9), ('Who it suits', 1.0)], rows=0, rowh='0.62in', first_col_bold=True, title='Tiered pricing planner',
              data=[['Basic', '', '', '', ''], ['Standard', '', '', '', ''], ['Bundle', '', '', '', ''], ['Launch offer (optional)', '', '', '', '']]),
        Cols([Box('Price checks', [Checklist(['Covers my time and costs', 'Fits the market range', 'Easy to understand', 'Leaves room for occasional offers', 'Matches the value delivered'], compact=True)])],
             [Box('My pricing decision & reasons', [Lines(6)])]),
        Callout('Offers and discounts are optional. Avoid fake "was" prices or countdowns that are not real.', 'Honesty'),
    ], kicker='Price')
    d.divider('Package & List', 'Titles, descriptions and images that explain your product.', photo='dp2')
    tp('Product listing title worksheet', [
        Fields(['Product', 'Main keyword / search phrase', 'Audience', 'Main benefit'], cols=2),
        Table([('#', 0.3), ('Title option', 4.0), ('Clear?', 0.6), ('Keyword?', 0.7), ('Score', 0.5)], rows=0, rowh='0.48in', data=[[str(i), '', '', '', ''] for i in range(1, 11)]),
        Callout('Put the clearest description of the product first. Avoid keyword stuffing — titles should read naturally. See the 30 headline formulas in the swipe file.', 'Tip'),
    ], 'Package')
    tp('Product description writing framework', [
        Table([('Part', 1.3), ('What to write', 2.3), ('My draft', 2.4)], rows=0, rowh='0.72in', first_col_bold=True,
              data=[['1. Hook', 'The problem, desire or moment your buyer recognises.', ''], ['2. What it is', 'Product type, format and the main result in one sentence.', ''],
                    ['3. What\'s inside', '3–6 bullet points: features and what they do for the buyer.', ''], ['4. Who it\'s for', 'Describe the ideal buyer (and who it is not for).', ''],
                    ['5. How it works', 'Download, open, print or edit — and what software is needed.', ''], ['6. Details', 'File types, sizes, pages, licence.', ''], ['7. Close', 'A friendly line inviting them to start.', '']]),
        Callout('No fake reviews, invented statistics or guarantees. Describe exactly what the buyer receives.', 'Honesty'),
    ], 'Package', more=[('Description framework — full draft', [Fields(['Product', 'Style (problem→solution, story, benefit-led…)'], cols=2), Lines(26, fill=True)])])
    tp('Product image planning sheet', [
        Table([('#', 0.3), ('Image', 1.4), ('What it shows', 2.0), ('Text overlay', 1.4), ('Done', 0.5)], rows=0, rowh='0.48in', check_cols={4},
              data=[['1', 'Cover / thumbnail', 'Product + clear title', '', ''], ['2', "What's included", 'All files / pages laid out', '', ''], ['3', 'Inside look', '2–3 real pages', '', ''], ['4', 'In use', 'Lifestyle / device mockup', '', ''],
                    ['5', 'Feature close-up', 'Key feature zoomed in', '', ''], ['6', 'Formats & sizes', 'Letter / A4, file types', '', ''], ['7', 'How it works', '3 steps', '', ''], ['8', 'Bonus', 'Extras included', '', ''], ['9', '', '', '', ''], ['10', '', '', '', '']]),
        Fields(['Image size / ratio needed', 'Brand colours & fonts'], cols=2),
        Callout('Use real pages from your product in previews, and photos you have the right to use.', 'Tip'),
    ], 'Package')
    d.page('Keyword placement planner', [
        Table([('Place', 1.4), ('Main phrase', 2.0), ('Secondary phrases', 2.6)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[['Title', '', ''], ['First line of description', '', ''], ['Description body', '', ''], ['Tags / categories', '', ''], ['Image file names / alt text', '', ''], ['Pinterest pin titles', '', ''], ['Pin descriptions', '', '']]),
        Lines(5, 'Notes', fill=True),
    ], kicker='Package')
    d.page('Licence & terms worksheet', [
        Fields(['Product', 'Licence type (personal / commercial)'], cols=2),
        Cols([Box('Buyers MAY', [Lines(7)])], [Box('Buyers may NOT', [Lines(7)])]),
        Table([('Question', 2.6), ('My policy', 3.4)], rows=0, rowh='0.52in', first_col_bold=True, data=[[q, ''] for q in ['Refunds on digital files', 'Updates (free / paid)', 'Sharing with others', 'Credit / attribution required?', 'Support contact & response time']]),
        Callout('This is a planning worksheet, not legal advice. Consider professional advice for licence wording.', 'Note'),
    ], kicker='Package')
    d.page('FAQ builder', [
        Prose('Answer the questions buyers ask before they purchase. Add the best ones to your listing.'),
        Table([('Question', 2.4), ('Answer', 3.6)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[q, ''] for q in ['What file types are included?', 'What software do I need?', 'Can I edit it?', 'Can I print it at home?', 'Is it a physical product?', 'Can I use it for my business?', 'What if I need help?', '', '']]),
    ], kicker='Package')
    d.divider('Launch & Improve', 'Launch with a plan, listen, and keep improving.', photo='dp4')
    tp('Product launch checklist', [
        Cols([Checklist(['Final files exported and tested', 'Product page created', 'Price and fees checked', 'Title, description and tags written', 'Preview images uploaded', 'Download tested as a buyer', 'Licence / terms added'], title='Two weeks before')],
             [Checklist(['Launch announcement drafted', 'Email to list scheduled', 'Social posts scheduled', 'Pinterest pins created', 'Support replies saved', 'Launch offer decided (optional)', 'Thank-you email ready'], title='One week before')]),
        Cols([Checklist(['Publish product', 'Send announcement', 'Share on social', 'Reply to every comment', 'Note first questions'], title='Launch day')],
             [Checklist(['Ask first buyers for feedback', 'Update listing from questions', 'Log sales and fees', 'Plan next promotion', 'Review after 30 days'], title='First two weeks')]),
    ], 'Launch')
    d.page('Email launch sequence planner', [
        Table([('Email', 0.9), ('Send day', 0.7), ('Subject line', 1.8), ('Main message', 2.0), ('Call to action', 0.9)], rows=0, rowh='0.72in', first_col_bold=True,
              data=[['1. Teaser', '−5', '', '', ''], ['2. Behind the scenes', '−2', '', '', ''], ['3. Launch', '0', '', '', ''], ['4. How to use it', '+2', '', '', ''], ['5. Questions answered', '+5', '', '', ''], ['6. Last reminder (if offer)', '+7', '', '', '']]),
        Lines(4, 'Notes', fill=True),
    ], kicker='Launch')
    d.page('Pinterest pin planner', [
        Fields(['Product', 'Main link'], cols=2),
        Table([('#', 0.3), ('Pin concept', 1.4), ('Headline', 2.0), ('Board', 1.0), ('Publish date', 0.8), ('Done', 0.5)], rows=0, rowh='0.42in', check_cols={5}, data=[[str(i), '', '', '', '', ''] for i in range(1, 17)]),
    ], kicker='Launch')
    tp('Customer feedback form', [
        Prose('Thank you for your purchase! Your honest feedback helps me improve. (1 = not at all, 5 = very much)'),
        Table([('Question', 3.6), ('1', 0.4), ('2', 0.4), ('3', 0.4), ('4', 0.4), ('5', 0.4)], rows=0, rowh='0.42in', check_cols={1, 2, 3, 4, 5},
              data=[[q, '', '', '', '', ''] for q in ['The product matched the description', 'It was easy to download and open', 'It was easy to use', 'It helped with my goal', 'It was good value', 'I would recommend it']]),
        Table([('Question', 2.4), ('Answer', 3.6)], rows=0, rowh='0.62in', first_col_bold=True, data=[[q, ''] for q in ['What did you find most useful?', 'What was confusing or missing?', 'What would you add?', 'May I quote your answers? (yes / no)']]),
    ], 'Launch')
    tp('Product improvement tracker', [
        Fields(['Product', 'Current version'], cols=2),
        Table([('Date', 0.7), ('Feedback / idea', 2.2), ('Source', 0.9), ('Impact H/M/L', 0.7), ('Effort S/M/L', 0.7), ('Version', 0.6), ('Done', 0.5)], rows=16, fill=True, check_cols={6}),
    ], 'Launch')
    d.page('30-day launch review', [
        Fields(['Product', 'Launch date', 'Units sold', 'Net revenue after fees'], cols=2),
        Table([('Question', 2.6), ('Notes', 3.4)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[[q, ''] for q in ['Where did buyers come from?', 'Which content or pins worked best?', 'What questions did buyers ask?', 'What feedback did I receive?', 'What will I change in the listing?', 'What will I improve in the product?', 'What will I make next?']]),
        Lines(3, 'Biggest lesson', fill=True),
    ], kicker='Launch')
    d.page('Monthly product review', [
        Fields(['Month', 'Total units', 'Net revenue', 'Profit'], cols=4),
        Table([('Product', 1.8), ('Units', 0.6), ('Net', 0.8), ('Trend ↑ ↓', 0.7), ('Action', 2.1)], rows=10, rowh='0.46in'),
        Lines(4, 'Focus for next month', fill=True),
    ], kicker='Launch')
    d.page('Product launch calendar', [
        Prose('A simple 4-week launch plan. Adapt the days to your schedule and channels.'),
        Table([('Day', 0.7), ('Focus', 1.3), ('Tasks', 3.4), ('Done', 0.5)], rows=0, rowh='0.42in', first_col_bold=True, check_cols={3},
              data=[['−14', 'Finish', 'Final files, quality checklist, test downloads', ''], ['−12', 'Listing', 'Title, description, tags, price', ''], ['−10', 'Images', 'Create preview images and mockups', ''],
                    ['−8', 'Content', 'Write launch email and 5 social posts', ''], ['−6', 'Pins', 'Create 5–10 Pinterest pins', ''], ['−4', 'Warm up', 'Share behind-the-scenes, open a waitlist (optional)', ''],
                    ['−2', 'Schedule', 'Schedule emails and posts; save support replies', ''], ['0', 'Launch', 'Publish, announce, reply to every comment', ''], ['+1', 'Engage', 'Answer questions, thank buyers', ''],
                    ['+3', 'Share', 'Post a "how to use" tip or video', ''], ['+5', 'Feedback', 'Send feedback form to first buyers', ''], ['+7', 'Review', 'Check sales, fees, traffic sources in the dashboard', ''],
                    ['+10', 'Improve', 'Update listing from questions; fix small issues', ''], ['+14', 'Plan', 'Plan next promotion and next product', '']]),
    ], kicker='Launch')
    d.page('Product launch calendar — my dates', [
        Fields(['Product', 'Launch day'], cols=2),
        Table([('Mon', 1.0), ('Tue', 1.0), ('Wed', 1.0), ('Thu', 1.0), ('Fri', 1.0), ('Sat', 1.0), ('Sun', 1.0)], rows=4, fill=True, title='Four-week launch grid'),
    ], kicker='Launch')
    d.divider('Swipe Files', 'Examples, formulas, Pinterest ideas and support replies.', photo='dp5')
    d.page('20 product description examples', [
        Prose('Twenty original descriptions for invented digital products, written in six different styles. Use them to see the framework in action — then write your own in your voice. Never copy another seller\'s descriptions.'),
        Table([('#', 0.3), ('Example product', 2.3), ('Type', 1.6), ('Style', 1.4)], rows=0, rowh='0.28in', data=[[str(i + 1), x[0], x[1], x[2]] for i, x in enumerate(DESCRIPTIONS)]),
    ], kicker='Swipe file')
    for k in range(0, 20, 2):
        d.page(f'Description examples {k + 1}–{k + 2}', [desc_card(DESCRIPTIONS[k]), desc_card(DESCRIPTIONS[k + 1])], kicker='Swipe file')
    for k in (0, 15):
        d.page(f'30 headline formulas ({k + 1}–{k + 15})', [Table([('#', 0.3), ('Formula', 2.6), ('Example', 3.1)], rows=0, rowh='0.46in', data=[[str(k + i + 1), f, e] for i, (f, e) in enumerate(FORMULAS[k:k + 15])])], kicker='Swipe file')
    for k in (0, 15):
        d.page(f'30 Pinterest headline examples ({k + 1}–{k + 15})', [Table([('#', 0.3), ('Pin headline', 5.7)], rows=0, rowh='0.4in', data=[[str(k + i + 1), h] for i, h in enumerate(PIN_HEADLINES[k:k + 15])]),
                                                                     Callout('Keep pin text short and readable on a phone. Match the headline to the page the pin links to.', 'Tip') if k == 0 else Lines(5, 'My pin headlines', fill=True)], kicker='Swipe file')
    for k in (0, 15):
        d.page(f'30 Pinterest pin concepts ({k + 1}–{k + 15})', [Table([('#', 0.3), ('Concept', 1.2), ('Visual', 2.0), ('Text overlay', 1.5), ('Links to', 1.0)], rows=0, rowh='0.44in',
                                                                       data=[[str(k + i + 1), *c] for i, c in enumerate(PIN_CONCEPTS[k:k + 15])])], kicker='Swipe file')
    for k in range(0, 10, 2):
        d.page(f'Customer support templates {k + 1}–{k + 2}', [Box(f'{k + j + 1}. {SUPPORT[k + j][0]}', [Prose(SUPPORT[k + j][1])], tone='soft') for j in (0, 1)] + [Lines(3, 'My version', fill=True)], kicker='Swipe file')
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
PLATS = [('Marketplace (example)', 0.065, 0.20, 0.03, 0.25), ('Own store (example)', 0.0, 0.0, 0.029, 0.30), ('Creator platform (example)', 0.10, 0.50, 0.0, 0.0)]
PRODS = [('Calm Mornings Planner', 'Printable', 'Marketplace (example)', 9.0, 'Live', D(-170), 60), ('Shop Bookkeeping Spreadsheet', 'Spreadsheet', 'Own store (example)', 14.0, 'Live', D(-140), 40),
         ('Meal Plan Bundle', 'Printable', 'Marketplace (example)', 7.0, 'Live', D(-100), 25), ('Freelance Proposal Pack', 'Templates', 'Creator platform (example)', 12.0, 'Live', D(-50), 30),
         ('Garden Planner', 'Printable', 'Marketplace (example)', 8.0, 'In progress', None, 15)]
CAMPS = [('Spring pins', 'Pinterest', 'Calm Mornings Planner', D(-90), D(-30), 0), ('Newsletter launch', 'Email', 'Freelance Proposal Pack', D(-50), D(-40), 0), ('Promoted pins test', 'Pinterest ads', 'Meal Plan Bundle', D(-25), D(5), 45)]
EXP = [(D(-160), 'Software', '', 12), (D(-130), 'Software', '', 12), (D(-100), 'Software', '', 12), (D(-70), 'Software', '', 12), (D(-40), 'Software', '', 12), (D(-10), 'Software', '', 12),
       (D(-150), 'Design assets', 'Calm Mornings Planner', 18), (D(-95), 'Fonts', 'Meal Plan Bundle', 15), (D(-25), 'Advertising', 'Meal Plan Bundle', 45)]


def sales_rows():
    out = []
    pat = {'Calm Mornings Planner': (3, -165), 'Shop Bookkeeping Spreadsheet': (6, -135), 'Meal Plan Bundle': (5, -95), 'Freelance Proposal Pack': (4, -48)}
    for p, (step, start) in pat.items():
        price = next(x[3] for x in PRODS if x[0] == p)
        plat = next(x[2] for x in PRODS if x[0] == p)
        k = 0
        day = start
        while day <= 0:
            camp = ''
            if p == 'Calm Mornings Planner' and -90 <= day <= -30:
                camp = 'Spring pins'
            if p == 'Freelance Proposal Pack' and -50 <= day <= -40:
                camp = 'Newsletter launch'
            if p == 'Meal Plan Bundle' and -25 <= day <= 0:
                camp = 'Promoted pins test'
            disc = 1.0 if (k % 7 == 3) else 0
            qty = 2 if k % 9 == 4 else 1
            pl = 'Own store (example)' if (p == 'Calm Mornings Planner' and k % 5 == 2) else plat
            out.append((D(day), p, pl, qty, price, disc, camp))
            k += 1
            day += step
    return sorted(out)


def fee(gross, qty, plat):
    _, pct, fx, pp, pf = next(x for x in PLATS if x[0] == plat)
    return gross * pct + fx * qty + gross * pp + pf


def spreadsheet(sample, path):
    x = XL(accent='#6B4EFF', soft='#F1EEFF', ink='#1F1B2E', accent2='#FF8A5B')
    m0 = 'DATE(YEAR(TODAY()),MONTH(TODAY()),1)'
    x.instructions('Digital Product Seller Dashboard', 'Track your product catalog, sales, platform fees, expenses, profit, marketing campaigns and product performance — plus pricing, platform-fee and break-even calculators.', [
        ('Set up', ['1. Platforms & Fees — enter each platform you sell on and its CURRENT fees (they change; check each platform\'s pricing page). Example values are placeholders.',
                    '2. Products — add each product with its main platform, price, status, launch date and any one-off cost to create it.']),
        ('Every week', ['3. Sales — log sales (or paste a monthly export): date, product, platform, quantity, unit price, discount, optional campaign. Fees and net calculate automatically.',
                        '4. Expenses — log software, assets, ads and other costs (optionally linked to a product).', '5. Campaigns — log marketing campaigns; revenue and units attributed come from the Sales tab campaign column.']),
        ('Results', ['Products: units, gross, fees, net, profit, net per sale, break-even units and status, last-30-day units and rank.', 'Monthly: 12 months of gross, fees, net, expenses and profit, with charts. Dashboard: everything at a glance.',
                     'Calculators: pricing, platform fee comparison and break-even — change the yellow cells.']),
        ('Important', [NOTE, 'Figures are calculated from your entries. Taxes (VAT, sales tax, income tax) are not included — check local rules.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. Functions: SUMIFS, COUNTIFS, INDEX, MATCH, MAX, ROUNDUP, EDATE, IFERROR, TODAY. Google Sheets supports these functions; not tested inside Google Sheets — check charts after import.'])])
    F = x.sheet('Platforms & Fees', 'Platforms & Fees', 'Enter current fees for each platform. Example values are placeholders — replace them.', widths=[30, 14, 14, 14, 14, 16, 36])
    x.headers(F, 4, ['Platform', 'Transaction fee %', 'Fixed fee per item', 'Payment processing %', 'Processing fixed (per order)', 'Monthly fee', 'Notes'])
    for i, (nm, pct, fx, pp, pf) in enumerate(PLATS):
        x.put(F, 5 + i, 1, [[nm, pct, fx, pp, pf, 0, 'Placeholder — check current fees']])
    x.grid(F, 5, 14, 1, 7, inputs={1, 2, 3, 4, 5, 6, 7}, fmt={2: '0.0%', 3: '#,##0.00', 4: '0.0%', 5: '#,##0.00', 6: '#,##0.00'})
    x.dv_num(F, 'B5:E14', 0)
    NP, NS, NE, NC = 100, 2000, 600, 100
    fl = lambda col, plat: f'IFERROR(INDEX(\'Platforms & Fees\'!${col}$5:${col}$14,MATCH({plat},\'Platforms & Fees\'!$A$5:$A$14,0)),0)'

    Pr = x.sheet('Products', 'Product Catalog & Performance', 'One row per product. Performance columns calculate from Sales and Expenses.', widths=[28, 13, 24, 9, 11, 12, 11, 8, 11, 10, 11, 11, 11, 10, 11, 18, 9, 7])
    x.headers(Pr, 4, ['Product', 'Type', 'Main platform', 'Price', 'Status', 'Launch date', 'One-off cost', 'Units', 'Gross', 'Fees', 'Net', 'Expenses', 'Profit', 'Net per sale', 'Break-even units', 'Break-even status', 'Units (30 days)', 'Rank'])
    if sample:
        for i, p in enumerate(PRODS):
            x.put(Pr, 5 + i, 1, [list(p)])
    for r in range(5, 5 + NP):
        S = lambda col: f'Sales!${col}$5:${col}${4+NS}'
        Pr[f'H{r}'] = f'=IF(A{r}="","",SUMIFS({S("D")},{S("B")},A{r}))'
        Pr[f'I{r}'] = f'=IF(A{r}="","",SUMIFS({S("H")},{S("B")},A{r}))'
        Pr[f'J{r}'] = f'=IF(A{r}="","",SUMIFS({S("I")},{S("B")},A{r}))'
        Pr[f'K{r}'] = f'=IF(A{r}="","",I{r}-J{r})'
        Pr[f'L{r}'] = f'=IF(A{r}="","",SUMIFS(Expenses!$D$5:$D${4+NE},Expenses!$C$5:$C${4+NE},A{r}))'
        Pr[f'M{r}'] = f'=IF(A{r}="","",K{r}-L{r}-N(G{r}))'
        Pr[f'N{r}'] = f'=IF(OR(A{r}="",N(D{r})=0),"",D{r}-(D{r}*{fl("B", f"C{r}")}+{fl("C", f"C{r}")}+D{r}*{fl("D", f"C{r}")}+{fl("E", f"C{r}")}))'
        Pr[f'O{r}'] = f'=IF(OR(N{r}="",N(N{r})<=0),"",ROUNDUP((N(G{r})+N(L{r}))/N{r},0))'
        Pr[f'P{r}'] = f'=IF(O{r}="","",IF(H{r}>=O{r},"BROKEN EVEN",O{r}-H{r}&" sales to go"))'
        Pr[f'Q{r}'] = f'=IF(A{r}="","",SUMIFS({S("D")},{S("B")},A{r},{S("A")},">"&(TODAY()-30)))'
        Pr[f'R{r}'] = f'=IF(OR(A{r}="",K{r}=""),"",COUNTIF($K$5:$K${4+NP},">"&K{r})+1)'
    x.grid(Pr, 5, 4 + NP, 1, 18, inputs={1, 2, 3, 4, 5, 6, 7}, fmt={4: '#,##0.00', 6: 'dd mmm yyyy', 7: '#,##0.00', 9: '#,##0.00', 10: '#,##0.00', 11: '#,##0.00', 12: '#,##0.00', 13: '#,##0.00', 14: '#,##0.00'})
    x.dv_list(Pr, f'C5:C{4+NP}', formula="'Platforms & Fees'!$A$5:$A$14"); x.dv_list(Pr, f'E5:E{4+NP}', ['Idea', 'In progress', 'Live', 'Paused', 'Retired'])
    x.dv_list(Pr, f'B5:B{4+NP}', ['Printable', 'Spreadsheet', 'Templates', 'Digital art', 'Course', 'Bundle', 'Other']); x.dv_date(Pr, f'F5:F{4+NP}')
    x.cf(Pr, f'P5:P{4+NP}', 'P5="BROKEN EVEN"', 'E3F6EA', '1E7B46', bold=True); x.cf(Pr, f'P5:P{4+NP}', 'AND(P5<>"",P5<>"BROKEN EVEN")', 'FFF1D6', '9A6A10')
    x.cf(Pr, f'M5:M{4+NP}', 'AND(ISNUMBER(M5),M5<0)', 'FDE2DC', 'B5422B'); x.bar_auto(Pr, f'K5:K{4+NP}', '6B4EFF')
    Pr.freeze_panes = 'B5'; Pr.auto_filter.ref = f'A4:R{4+NP}'

    Sa = x.sheet('Sales', 'Sales Log', 'One row per order line. Fees use the Platforms & Fees tab.', widths=[12, 28, 24, 6, 10, 10, 20, 11, 10, 11, 11])
    x.headers(Sa, 4, ['Date', 'Product', 'Platform', 'Qty', 'Unit price', 'Discount', 'Campaign (optional)', 'Gross', 'Fees', 'Net', 'Month'])
    if sample:
        for i, s in enumerate(sales_rows()):
            x.put(Sa, 5 + i, 1, [[s[0], s[1], s[2], s[3], s[4], s[5] or None, s[6] or None]])
    for r in range(5, 5 + NS):
        Sa[f'H{r}'] = f'=IF(B{r}="","",N(D{r})*N(E{r})-N(F{r}))'
        Sa[f'I{r}'] = f'=IF(B{r}="","",H{r}*{fl("B", f"C{r}")}+N(D{r})*{fl("C", f"C{r}")}+H{r}*{fl("D", f"C{r}")}+{fl("E", f"C{r}")})'
        Sa[f'J{r}'] = f'=IF(B{r}="","",H{r}-I{r})'
        Sa[f'K{r}'] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
    x.grid(Sa, 5, 4 + NS, 1, 11, inputs={1, 2, 3, 4, 5, 6, 7}, fmt={1: 'dd mmm yyyy', 5: '#,##0.00', 6: '#,##0.00', 8: '#,##0.00', 9: '#,##0.00', 10: '#,##0.00', 11: 'mmm yyyy'})
    x.dv_list(Sa, f'B5:B{4+NS}', formula=f'Products!$A$5:$A${4+NP}'); x.dv_list(Sa, f'C5:C{4+NS}', formula="'Platforms & Fees'!$A$5:$A$14"); x.dv_list(Sa, f'G5:G{4+NS}', formula=f'Campaigns!$A$5:$A${4+NC}')
    x.dv_date(Sa, f'A5:A{4+NS}'); x.dv_num(Sa, f'D5:D{4+NS}', 0)
    Sa.freeze_panes = 'B5'; Sa.auto_filter.ref = f'A4:K{4+NS}'

    Ex = x.sheet('Expenses', 'Expenses', 'Software, assets, ads and other costs. Link to a product if it belongs to one.', widths=[12, 18, 28, 11, 30, 11])
    x.headers(Ex, 4, ['Date', 'Category', 'Product (optional)', 'Amount', 'Notes', 'Month'])
    if sample:
        for i, e in enumerate(EXP):
            x.put(Ex, 5 + i, 1, [[e[0], e[1], e[2] or None, e[3]]])
    for r in range(5, 5 + NE):
        Ex[f'F{r}'] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
    x.grid(Ex, 5, 4 + NE, 1, 6, inputs={1, 2, 3, 4, 5}, fmt={1: 'dd mmm yyyy', 4: '#,##0.00', 6: 'mmm yyyy'})
    x.dv_list(Ex, f'B5:B{4+NE}', ['Software', 'Design assets', 'Fonts', 'Advertising', 'Platform fees (monthly)', 'Equipment', 'Education', 'Other']); x.dv_list(Ex, f'C5:C{4+NE}', formula=f'Products!$A$5:$A${4+NP}')
    x.dv_date(Ex, f'A5:A{4+NE}'); Ex.freeze_panes = 'A5'; Ex.auto_filter.ref = f'A4:F{4+NE}'

    Ca = x.sheet('Campaigns', 'Marketing Campaigns', 'Revenue and units attributed come from the Sales tab "Campaign" column.', widths=[22, 15, 26, 12, 12, 10, 9, 11, 11, 12, 11])
    x.headers(Ca, 4, ['Campaign', 'Channel', 'Product', 'Start', 'End', 'Spend', 'Units', 'Revenue (net)', 'Return on spend', 'Cost per sale', 'Status'])
    if sample:
        for i, c in enumerate(CAMPS):
            x.put(Ca, 5 + i, 1, [list(c)])
    for r in range(5, 5 + NC):
        Ca[f'G{r}'] = f'=IF(A{r}="","",SUMIFS(Sales!$D$5:$D${4+NS},Sales!$G$5:$G${4+NS},A{r}))'
        Ca[f'H{r}'] = f'=IF(A{r}="","",SUMIFS(Sales!$J$5:$J${4+NS},Sales!$G$5:$G${4+NS},A{r}))'
        Ca[f'I{r}'] = f'=IF(OR(A{r}="",N(F{r})=0),"",H{r}/F{r})'
        Ca[f'J{r}'] = f'=IF(OR(A{r}="",N(F{r})=0,N(G{r})=0),"",F{r}/G{r})'
        Ca[f'K{r}'] = f'=IF(A{r}="","",IF(D{r}>TODAY(),"PLANNED",IF(AND(E{r}<>"",E{r}<TODAY()),"ENDED","ACTIVE")))'
    x.grid(Ca, 5, 4 + NC, 1, 11, inputs={1, 2, 3, 4, 5, 6}, fmt={4: 'dd mmm yyyy', 5: 'dd mmm yyyy', 6: '#,##0.00', 8: '#,##0.00', 9: '0.00"x"', 10: '#,##0.00'})
    x.dv_list(Ca, f'B5:B{4+NC}', ['Pinterest', 'Pinterest ads', 'Email', 'Instagram', 'TikTok', 'YouTube', 'Blog / SEO', 'Collaboration', 'Other']); x.dv_list(Ca, f'C5:C{4+NC}', formula=f'Products!$A$5:$A${4+NP}')
    x.dv_date(Ca, f'D5:E{4+NC}')
    x.cf(Ca, f'K5:K{4+NC}', 'K5="ACTIVE"', 'E3F6EA', '1E7B46', bold=True); x.cf(Ca, f'K5:K{4+NC}', 'K5="PLANNED"', 'EEF2FF', '2D5BFF', bold=True)
    Ca.freeze_panes = 'B5'; Ca.auto_filter.ref = f'A4:K{4+NC}'

    Mo = x.sheet('Monthly', 'Monthly Summary', 'Rolling 12 months.', widths=[12, 9, 12, 12, 12, 12, 12, 10])
    x.headers(Mo, 4, ['Month', 'Units', 'Gross', 'Fees', 'Net', 'Expenses', 'Profit', 'Fees %'])
    for i in range(12):
        r = 5 + i
        Mo[f'A{r}'] = f'=EDATE({m0},{i - 11})'
        Mo[f'B{r}'] = f'=SUMIFS(Sales!$D$5:$D${4+NS},Sales!$K$5:$K${4+NS},A{r})'
        Mo[f'C{r}'] = f'=SUMIFS(Sales!$H$5:$H${4+NS},Sales!$K$5:$K${4+NS},A{r})'
        Mo[f'D{r}'] = f'=SUMIFS(Sales!$I$5:$I${4+NS},Sales!$K$5:$K${4+NS},A{r})'
        Mo[f'E{r}'] = f'=C{r}-D{r}'
        Mo[f'F{r}'] = f'=SUMIFS(Expenses!$D$5:$D${4+NE},Expenses!$F$5:$F${4+NE},A{r})'
        Mo[f'G{r}'] = f'=E{r}-F{r}'
        Mo[f'H{r}'] = f'=IF(C{r}=0,"",D{r}/C{r})'
    Mo['A17'] = 'Total'; Mo['A17'].font = Font(bold=True)
    for c in 'BCDEFG':
        Mo[f'{c}17'] = f'=SUM({c}5:{c}16)'; Mo[f'{c}17'].font = Font(bold=True)
    x.grid(Mo, 5, 17, 1, 8, fmt={1: 'mmm yyyy', 2: '0', 3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00', 6: '#,##0.00', 7: '#,##0.00', 8: '0.0%'})
    x.chart(Mo, 'col', 'J4', Reference(Mo, min_col=5, max_col=6, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Net revenue vs expenses', w=17, hgt=8)
    x.chart(Mo, 'line', 'J21', Reference(Mo, min_col=7, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Monthly profit', w=17, hgt=7)

    Cl = x.sheet('Calculators', 'Calculators', 'Change the yellow cells.', widths=[40, 16, 4, 30, 14, 14, 14, 12])
    x.section(Cl, 'A4', 'Pricing calculator')
    rows = [('Hours to create', 20), ('Value of your hour', 25), ('Other costs (fonts, tools, images)', 40), ('Sales expected in 12 months (be cautious)', 60), ('Platform', 'Marketplace (example)')]
    for i, (lab, v) in enumerate(rows):
        Cl.cell(row=5 + i, column=1, value=lab); Cl.cell(row=5 + i, column=2, value=v)
    x.grid(Cl, 5, 9, 1, 2, inputs={2}); x.dv_list(Cl, 'B9', formula="'Platforms & Fees'!$A$5:$A$14")
    outs = [('Total to recover', '=B5*B6+B7', '#,##0.00'), ('Net needed per sale', '=IFERROR(B10/B8,0)', '#,##0.00'),
            ('Price to recover costs', f'=IFERROR((B11+{fl("C", "B9")}+{fl("E", "B9")})/(1-{fl("B", "B9")}-{fl("D", "B9")}),0)', '#,##0.00')]
    for i, (lab, f, fm) in enumerate(outs):
        Cl.cell(row=10 + i, column=1, value=lab).font = Font(bold=True); c = Cl.cell(row=10 + i, column=2, value=f); c.number_format = fm; c.font = Font(bold=True, color='6B4EFF')
    x.grid(Cl, 10, 12, 1, 2)
    Cl['A13'] = 'Rounded up to a whole price'; Cl['B13'] = '=ROUNDUP(B12,0)-0.01'; Cl['B13'].number_format = '#,##0.00'; Cl['B13'].font = Font(bold=True, color='6B4EFF')
    x.grid(Cl, 13, 13, 1, 2)
    x.section(Cl, 'A16', 'Break-even calculator')
    for i, (lab, v) in enumerate([('One-off costs', 300), ('Monthly costs', 15), ('Months to recover over', 6), ('Your price', 10), ('Platform', 'Own store (example)')]):
        Cl.cell(row=17 + i, column=1, value=lab); Cl.cell(row=17 + i, column=2, value=v)
    x.grid(Cl, 17, 21, 1, 2, inputs={2}); x.dv_list(Cl, 'B21', formula="'Platforms & Fees'!$A$5:$A$14")
    for i, (lab, f, fm) in enumerate([('Total to recover', '=B17+B18*B19', '#,##0.00'), ('Net per sale (after fees)', f'=B20-(B20*{fl("B", "B21")}+{fl("C", "B21")}+B20*{fl("D", "B21")}+{fl("E", "B21")})', '#,##0.00'),
                                      ('Break-even sales', '=IF(B23<=0,"Price too low",ROUNDUP(B22/B23,0))', '0'), ('Sales per month needed', '=IF(ISNUMBER(B24),ROUNDUP(B24/B19,0),"")', '0')]):
        Cl.cell(row=22 + i, column=1, value=lab).font = Font(bold=True); c = Cl.cell(row=22 + i, column=2, value=f); c.number_format = fm; c.font = Font(bold=True, color='6B4EFF')
    x.grid(Cl, 22, 25, 1, 2)
    x.section(Cl, 'D4', 'Platform fee calculator')
    Cl['D5'] = 'Price to test'; Cl['E5'] = 12; Cl['E5'].fill = x.input_fill; Cl['E5'].border = BOX; Cl['E5'].number_format = '#,##0.00'
    x.headers(Cl, 7, ['Platform', 'Total fees', 'Net per sale', 'Net %'], col=4)
    for i in range(10):
        r = 8 + i
        Cl[f'D{r}'] = f'=IF(\'Platforms & Fees\'!A{5+i}="","",\'Platforms & Fees\'!A{5+i})'
        Cl[f'E{r}'] = f'=IF(D{r}="","",$E$5*(\'Platforms & Fees\'!B{5+i}+\'Platforms & Fees\'!D{5+i})+\'Platforms & Fees\'!C{5+i}+\'Platforms & Fees\'!E{5+i})'
        Cl[f'F{r}'] = f'=IF(D{r}="","",$E$5-E{r})'
        Cl[f'G{r}'] = f'=IF(OR(D{r}="",$E$5=0),"",F{r}/$E$5)'
    x.grid(Cl, 8, 17, 4, 7, fmt={5: '#,##0.00', 6: '#,##0.00', 7: '0.0%'})
    x.label(Cl, 'D19', 'Fees are placeholders until you enter current platform fees. Taxes not included.', size=9, bold=False, italic=True, color='777777')

    Db = x.sheet('Dashboard', 'Seller Dashboard', None, widths=[28, 14, 4, 28, 14, 4, 28, 14])
    PP = lambda col: f'Products!${col}$5:${col}${4+NP}'
    x.kpi(Db, 4, 1, 'LIVE PRODUCTS', f'=COUNTIF({PP("E")},"Live")', '0')
    x.kpi(Db, 4, 4, 'UNITS SOLD', f'=SUM(Sales!$D$5:$D${4+NS})', '#,##0')
    x.kpi(Db, 4, 7, 'UNITS — LAST 30 DAYS', f'=SUMIFS(Sales!$D$5:$D${4+NS},Sales!$A$5:$A${4+NS},">"&(TODAY()-30))', '#,##0')
    x.kpi(Db, 7, 1, 'GROSS REVENUE', f'=SUM(Sales!$H$5:$H${4+NS})', '#,##0.00')
    x.kpi(Db, 7, 4, 'PLATFORM FEES', f'=SUM(Sales!$I$5:$I${4+NS})', '#,##0.00')
    x.kpi(Db, 7, 7, 'NET AFTER FEES', '=A8-D8', '#,##0.00')
    x.kpi(Db, 10, 1, 'EXPENSES + ONE-OFF COSTS', f'=SUM(Expenses!$D$5:$D${4+NE})+SUM({PP("G")})', '#,##0.00')
    x.kpi(Db, 10, 4, 'PROFIT', '=G8-A11', '#,##0.00')
    x.kpi(Db, 10, 7, 'PROFIT MARGIN (OF GROSS)', '=IF(A8=0,0,D11/A8)', '0%')
    x.kpi(Db, 13, 1, 'TOP PRODUCT (NET)', f'=IFERROR(INDEX({PP("A")},MATCH(MAX({PP("K")}),{PP("K")},0)),"—")', '@')
    x.kpi(Db, 13, 4, 'ACTIVE CAMPAIGNS', f'=COUNTIF(Campaigns!$K$5:$K${4+NC},"ACTIVE")', '0')
    x.kpi(Db, 13, 7, 'MARKETING SPEND', f'=SUM(Campaigns!$F$5:$F${4+NC})', '#,##0.00')
    Db['A14'].font = Font(size=13, bold=True, color='6B4EFF')
    x.section(Db, 'A17', 'Product performance')
    x.headers(Db, 18, ['Product', 'Units', '', 'Net', 'Profit', '', 'Break-even', 'Rank'], fill='FF8A5B')
    for i in range(10):
        r = 19 + i
        Db[f'A{r}'] = f'=IF(Products!A{5+i}="","",Products!A{5+i})'
        for col, src in (('B', 'H'), ('D', 'K'), ('E', 'M'), ('G', 'P'), ('H', 'R')):
            Db[f'{col}{r}'] = f'=IF(A{r}="","",Products!{src}{5+i})'
    x.grid(Db, 19, 28, 1, 8, fmt={2: '0', 4: '#,##0.00', 5: '#,##0.00'})
    x.bar_auto(Db, 'D19:D28', '6B4EFF')
    x.chart(Db, 'bar', 'J4', Reference(Db, min_col=4, min_row=18, max_row=23 if sample else 28), Reference(Db, min_col=1, min_row=19, max_row=23 if sample else 28), 'Net revenue by product', w=14, hgt=7.5)
    x.chart(Db, 'col', 'J20', Reference(Mo, min_col=5, max_col=6, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Net vs expenses (12 months)', w=14, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Digital Product Seller Launch Kit', price='$15', tagline='Research, build, price, package and launch your own digital products — a 70-page workbook, 20 templates, swipe files and a seller dashboard spreadsheet.',
    cover_text='DIGITAL PRODUCT SELLER LAUNCH KIT — 70-page workbook · 20 editable templates · Swipe files · Pricing, fee & break-even calculators · Seller dashboard',
    description="""Turn what you know into a digital product — with a clear plan instead of guesswork. **The Digital Product Seller Launch Kit** walks you from idea to launch, then helps you track what happens next.

**70-page workbook with 20 templates:** idea brainstorming workbook · customer problem identification · buyer persona · competitor research · product demand research tracker · differentiation worksheet · validation scorecard · feature planning · content outline · production timeline · quality checklist · pricing calculator · platform fee calculator (editable fees) · break-even calculator · listing title worksheet · description writing framework · image planning sheet · launch checklist · customer feedback form · product improvement tracker. Plus a **4-week product launch calendar**.

**Swipe files:**
- 20 original product description examples in six writing styles (with notes on why each works)
- 30 original product headline formulas with examples
- 30 Pinterest headline examples and 30 pin content concepts
- 10 customer support response templates

**Seller dashboard spreadsheet:** product catalog, sales log, platform fees (enter each platform's current fees), expenses, profit, marketing campaigns and product performance — plus pricing, platform-fee and break-even calculators. Blank and sample versions, formula-tested.

Every template is also a **separate editable Word file**.

*Honest note: these tools help you plan and decide. They do not guarantee sales, revenue or ranking.*""",
    customer='Creators, teachers, designers, coaches, freelancers and side-hustlers who want to sell printables, templates, spreadsheets, art or workbooks online.',
    benefits=['A clear path from idea to launch', 'Validate ideas before you spend weeks building', 'Understand your buyer in detail', 'Price with confidence using real fee maths', 'Know your break-even point', 'Write clearer titles and descriptions',
              'Plan preview images that show real value', 'Launch with a day-by-day calendar', 'Track sales, fees and profit in one place', 'Reuse every template for future products'],
    included=['70-page Launch Workbook (PDF, Letter & A4 + fillable)', '20 templates as separate editable DOCX files', '20 description examples, 30 headline formulas, 30 Pinterest headlines, 30 pin concepts, 10 support templates', 'Product launch calendar',
              'Seller dashboard spreadsheet — blank & sample', 'Quick-Start Guide'],
    how=['Brainstorm and validate an idea with the research templates.', 'Plan, outline and build it on a timeline.', 'Price it with the calculators.', 'Write the listing and plan images using the swipe files.', 'Launch with the checklist and calendar; track results in the dashboard.'],
    faq=[('Will this guarantee sales?', 'No. It gives you a structured process and tools to make informed decisions; results depend on your product, audience and marketing.'), ('Which platforms does it work with?', 'Any. The fee calculator uses fees you enter, so it works with marketplaces, your own store or creator platforms.'),
         ('Are platform fees included?', 'Example placeholder fees are included; replace them with each platform\'s current fees.'), ('Can I edit the templates?', 'Yes — every template is a separate Word file, and the workbook has a fillable PDF.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Digital Product Business Planner', 'Sell Digital Products Toolkit', 'Printable & Template Seller Kit', 'Digital Product Launch Planner', 'Creator Product Launch Workbook'],
    keywords=['digital product planner', 'sell digital products', 'digital product launch', 'printable business', 'product pricing calculator', 'online shop planner', 'online business planner', 'product launch checklist', 'side hustle planner', 'creator business toolkit'],
    pins=['How to validate a digital product idea', 'Price your digital product (with fee maths)', '30 headline formulas for product listings', 'Digital product launch checklist', 'Write a product description in 7 parts', '4-week launch calendar for creators',
          'Break-even calculator for sellers', 'Buyer persona template for creators', '30 Pinterest pin ideas for product sellers', '10 customer support replies to save'],
    carousels=['Idea to launch in 5 stages', 'Is your idea worth making? Scorecard', 'The fee maths nobody explains', 'Anatomy of a product description', 'Inside the Seller Launch Kit'],
    ads=['Workbook + laptop: "From idea to launch, step by step."', 'Pricing calculator close-up: "Price it properly."', 'Swipe file pages: "Never stare at a blank listing again."', 'Dashboard: "See your real profit after fees."', 'Launch calendar: "Launch with a plan."'],
    hooks=['Your first digital product deserves a plan.', 'Do you know your real profit after fees?', 'Validate before you build.', 'The listing is half the product.', 'Launch day is a process, not a moment.'],
    upsells=['Content Repurposing Machine (Product 20)', 'Freelancer Project Management System (Product 17)', 'Bundle: Creator Business Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Digital_Product_Launch_Workbook', '70-page launch workbook with 20 templates and swipe files', docx=True, docx_desc='Full workbook in one editable Word file', fillable=True)
    qs = quickstart(P, T, 'Welcome! Work through the workbook in order for your first product; track results in the seller dashboard.',
                    [('Research', 'Brainstorm, persona, competitors, validation.'), ('Build', 'Features, outline, timeline, quality.'), ('Price', 'Pricing, fees and break-even.'), ('Package', 'Titles, description, images.'), ('Launch & track', 'Checklist, calendar, dashboard.')],
                    [('Digital_Product_Launch_Workbook_*.pdf', '70-page workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Templates_US_LETTER / A4', '20 separate DOCX templates'), ('Seller_Dashboard_BLANK / SAMPLE.xlsx', 'Seller dashboard')],
                    sheet_steps=[('Platforms & Fees', 'Enter current fees.'), ('Products', 'Catalog + performance.'), ('Sales / Expenses', 'Log weekly.'), ('Campaigns', 'Marketing results.'), ('Calculators', 'Pricing, fees, break-even.')],
                    tips=['Validate before you build', 'Use real pages in previews', 'Replace placeholder fees', 'No fake reviews or claims', 'Tools do not guarantee sales'], photo='dp6')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, wb, 'Templates', 'tid', 'Template')
    blank, samp = (P.path('SPREADSHEETS', f'Seller_Dashboard_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Seller_Dashboard_BLANK.xlsx', 'Seller dashboard — blank'); P.add_file('SPREADSHEETS/Seller_Dashboard_SAMPLE.xlsx', 'Seller dashboard — sample data')

    near = lambda v0, tol=0.01: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    rows = sales_rows()
    g = lambda s: s[3] * s[4] - s[5]
    tot_g = sum(g(s) for s in rows); tot_f = sum(fee(g(s), s[3], s[2]) for s in rows); tot_u = sum(s[3] for s in rows)
    exp = sum(e[3] for e in EXP) + sum(p[6] for p in PRODS)
    by = {}
    for s in rows:
        a = by.setdefault(s[1], [0, 0, 0]); a[0] += s[3]; a[1] += g(s); a[2] += g(s) - fee(g(s), s[3], s[2])
    pexp = {p[0]: sum(e[3] for e in EXP if e[2] == p[0]) for p in PRODS}
    top = max(by, key=lambda k: by[k][2])

    def npu(p):
        _, _, plat, price, *_ = p
        return price - fee(price, 1, plat)
    p0 = PRODS[0]; be0 = math.ceil((p0[6] + pexp[p0[0]]) / npu(p0))
    u30 = sum(s[3] for s in rows if s[0] > TODAY - dt.timedelta(days=30))
    sp = next(c for c in CAMPS if c[0] == 'Promoted pins test')
    sp_u = sum(s[3] for s in rows if s[6] == 'Promoted pins test'); sp_net = sum(g(s) - fee(g(s), s[3], s[2]) for s in rows if s[6] == 'Promoted pins test')
    pc_price = (540 / 60 + 0.20 + 0.25) / (1 - 0.065 - 0.03)
    be_net = 10 - (10 * 0.029 + 0.30); be_units = math.ceil(390 / be_net)
    checks = [('Dashboard', 'D5', tot_u, f'Units = {tot_u}'), ('Dashboard', 'A8', near(tot_g), f'Gross = {tot_g:.2f}'), ('Dashboard', 'D8', near(tot_f), f'Fees = {tot_f:.2f}'),
              ('Dashboard', 'G8', near(tot_g - tot_f), 'Net after fees'), ('Dashboard', 'A11', near(exp), f'Expenses + one-off = {exp}'), ('Dashboard', 'D11', near(tot_g - tot_f - exp), 'Profit'),
              ('Dashboard', 'A14', top, f'Top product = {top}'), ('Dashboard', 'G5', u30, f'Units last 30 days = {u30}'), ('Dashboard', 'A5', 4, 'Live products 4'), ('Dashboard', 'D14', 1, 'Active campaigns 1'),
              ('Products', 'H5', by[p0[0]][0], 'Planner units'), ('Products', 'K5', near(by[p0[0]][2]), 'Planner net'), ('Products', 'N5', near(npu(p0)), f'Planner net per sale {npu(p0):.4f}'),
              ('Products', 'O5', be0, f'Planner break-even units {be0}'), ('Products', 'P5', 'BROKEN EVEN' if by[p0[0]][0] >= be0 else f'{be0 - by[p0[0]][0]} sales to go', 'Planner break-even status'),
              ('Products', 'M7', near(by['Meal Plan Bundle'][2] - pexp['Meal Plan Bundle'] - 25), 'Meal bundle profit (net − expenses − one-off)'), ('Products', 'H9', 0, 'In-progress product 0 units'),
              ('Products', f'R{5 + list(by).index(top) if False else 5 + [p[0] for p in PRODS].index(top)}', 1, 'Top product rank 1'),
              ('Campaigns', 'G7', sp_u, f'Campaign units {sp_u}'), ('Campaigns', 'H7', near(sp_net), 'Campaign net revenue'), ('Campaigns', 'I7', near(sp_net / 45), 'Return on spend'), ('Campaigns', 'K7', 'ACTIVE', 'Campaign active'), ('Campaigns', 'K5', 'ENDED', 'Campaign ended'),
              ('Calculators', 'B10', 540, 'Pricing total to recover 540'), ('Calculators', 'B12', near(pc_price, 0.001), f'Price to recover {pc_price:.4f}'), ('Calculators', 'B23', near(be_net, 0.001), 'Break-even net per sale'),
              ('Calculators', 'B24', be_units, f'Break-even sales {be_units}'), ('Calculators', 'F9', near(12 - (12 * 0.029 + 0.30)), 'Fee calc own store net @12'), ('Calculators', 'E10', near(12 * 0.10 + 0.50), 'Fee calc creator platform fees @12'),
              ('Monthly', 'C17', near(tot_g), 'Monthly gross total (all sales within 12 months)'), ('Sales', 'I5', near(fee(g(rows[0]), rows[0][3], rows[0][2])), 'First sale fee')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A8', 0, 'Blank gross 0'), ('Dashboard', 'A14', '—', 'Blank top product dash') if False else ('Dashboard', 'D11', 0, 'Blank profit 0'), ('Calculators', 'B24', be_units, 'Calculators work in blank (placeholder fees)')]))
    pg = wb.find
    pv = Previews(P, T, ['dp3', 'dp6', 'dp4'], P.path('PDF', 'Digital_Product_Launch_Workbook_US_LETTER.pdf'),
                  [pg('Product validation scorecard'), pg('Product pricing calculator'), pg('Customer problem identification'), pg('Product description writing framework'), pg('Description examples 1'), pg('Product launch calendar'),
                   pg('30 Pinterest pin concepts (1'), pg('Buyer persona template'), pg('Platform fee calculator')],
                  ['70-page workbook', '20 templates', 'Swipe files', 'Seller dashboard'],
                  ['Idea, problem & persona templates', 'Competitor & demand research', 'Validation scorecard', 'Feature, outline & timeline', 'Quality checklist', 'Pricing, fee & break-even calculators', 'Title, description & image planning',
                   'Launch checklist & 4-week calendar', '20 description examples', '30 headline formulas', '30 Pinterest headlines + 30 pin concepts', '10 support reply templates'],
                  labels={pg('Product validation scorecard'): 'Validation scorecard', pg('Product pricing calculator'): 'Pricing calculator', pg('Customer problem identification'): 'Customer problem', pg('Product description writing framework'): 'Description framework',
                          pg('Description examples 1'): 'Description examples', pg('Product launch calendar'): 'Launch calendar', pg('30 Pinterest pin concepts (1'): 'Pin concepts', pg('Buyer persona template'): 'Buyer persona', pg('Platform fee calculator'): 'Fee calculator',
                          'use_head': 'From idea to launch — with a plan', 'use_sub': 'Research, build, price, package and launch. Then track what happens.',
                          'files': [('PDF', '70-page workbook — Letter & A4'), ('DOCX', '20 editable templates'), ('XLSX', 'Seller dashboard — blank & sample'), ('PDF', 'Quick-start guide')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Products', max_rows=6, max_cols=16, start_row=4, title='Seller_Dashboard.xlsx', col_w=[150, 70, 130, 50, 60, 76, 60, 44, 60, 56, 60, 60, 60, 56, 60, 100]),
                  xlsx_slides=[('Seller dashboard', 'See your real profit after fees', 'Sales, platform fees, expenses, campaigns and product performance — calculated from your entries.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=25, max_cols=8, start_row=4, title='Seller_Dashboard.xlsx — Dashboard', col_w=[240, 130, 30, 200, 150, 30, 200, 140])),
                               ('Calculators', 'Price it. Check the fees. Know your break-even.', 'Change the yellow cells and every number updates.',
                                xlsx_html(recalc(samp), 'Calculators', max_rows=22, max_cols=7, start_row=4, title='Seller_Dashboard.xlsx — Calculators', col_w=[330, 120, 30, 240, 120, 120, 100]))])
    pv.build()
    finish(P, 'A digital product launch kit: 70-page workbook with 20 templates (also as separate Word files), swipe files (20 description examples, 30 headline formulas, 30 Pinterest headlines, 30 pin concepts, 10 support templates), a launch calendar and a formula-tested seller dashboard spreadsheet.',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/Digital_Product_Launch_Workbook_*.pdf` (or the fillable version / DOCX templates).\n3. Enter your platform fees and products in `SPREADSHEETS/Seller_Dashboard_BLANK.xlsx`.', SALES, compat=COMPAT,
           extra=NOTE + ' Platform fees in the spreadsheet are placeholders; enter current fees from each platform. Taxes are not included.')


if __name__ == '__main__':
    build()
