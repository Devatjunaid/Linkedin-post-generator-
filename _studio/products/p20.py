from products.common import *
from products.p20_data import CATEGORIES, PROMPTS, EXAMPLES
import datetime as dt
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as L
from engine.xl import BOX

T = Theme(head='Fraunces', body='Inter', paper='#FFFFFF', ink='#16242B', muted='#5E6E75', accent='#0F8B8D', accent2='#F26B4F',
          soft='#E9F5F4', line='#D3E6E4', header='left', cb='round', head_weight=600, radius='10px', head_track='-0.01em', body_size='9.5pt')
P = Product(20, '20_CONTENT_REPURPOSING_MACHINE', 'The Content Repurposing Machine',
            'Turn one idea into a week of content — 16 templates, 100 prompt cards, 20 worked examples and a tracking spreadsheet.', T, '$15', 'Freelancers & Business')

CAT_COL = ['#0F8B8D', '#F26B4F', '#3D5A80', '#7A9E3B', '#B5487A', '#E0A030', '#C2453A', '#5B6FD6', '#2E8B57', '#8A5A44']
CSS = '''.wx-src{background:var(--soft);border-radius:12px;padding:12px 16px;margin-bottom:10px;display:grid;grid-template-columns:1.6fr 1fr;gap:4px 18px}
.wx-src .k{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:var(--accent)}.wx-src .s{font-family:var(--head);font-size:13pt;line-height:1.2;grid-column:1/3;margin-bottom:4px}
.wx-src .v{font-size:8.8pt;line-height:1.4}
.raw:has(.wx-grid){display:flex;flex-direction:column;min-height:0}
.wx-grid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:auto;gap:8px}
.wb{border:1px solid var(--line);border-radius:10px;padding:9px 12px;font-size:8.7pt;line-height:1.42}.wb h5{margin:0 0 4px;font-size:7pt;letter-spacing:.16em;text-transform:uppercase;color:var(--accent2);font-weight:800}
.wb ol,.wb ul{margin:2px 0 0;padding-left:1.25em}.wb li{margin-bottom:1px}.wb .em{font-family:var(--head);font-size:11pt;line-height:1.3}.wb.wide{grid-column:1/3}
.pc{height:100%;border-radius:14px;border:1.4px solid var(--c);display:flex;flex-direction:column;overflow:hidden;background:#fff}
.pc-h{background:var(--c);color:#fff;padding:9px 14px;display:flex;justify-content:space-between;align-items:center}.pc-h .cat{font-size:7.5pt;letter-spacing:.18em;text-transform:uppercase;font-weight:700}
.pc-h .no{font-family:var(--head);font-size:15pt;font-weight:600}
.pc-b{padding:16px 18px 10px;font-family:var(--head);font-size:14.5pt;line-height:1.4;color:var(--ink)}.pc-l{flex:1;margin:0 18px;border-top:1px dashed var(--line);padding-top:6px;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--c);font-weight:700;background:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.3in + 1px);background-position:0 0.3in}
.pc-f{padding:0 16px 12px;font-size:7.6pt;color:var(--muted)}.pc-f div{border-bottom:1px solid var(--line);padding:9px 0 2px}
.raw:has(.map){display:flex;flex-direction:column;min-height:0}
.map{flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:1fr 1fr 1fr;gap:12px}
.map .hub{border-radius:50%;aspect-ratio:1;align-self:center;justify-self:center;width:100%;max-width:2.1in;background:var(--soft);border:2px solid var(--accent);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:14px}
.map .hub b{font-family:var(--head);font-size:13pt;color:var(--accent)}.map .hub span{font-size:7.5pt;color:var(--muted);margin-top:4px}
.map .sp{border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:#fff linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.3in + 1px);background-position:0 0.32in}
.map .sp b{font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--accent2);background:#fff;padding-right:4px}'''
TH = Theme(**{**T.__dict__, 'extra_css': CSS})
NOTE = 'These templates and prompts help you plan and create content. They do not guarantee views, followers, engagement or sales.'


def ex_page(i, e):
    v_h, beats = e['video']
    html = (f'<div class="wx-src"><div class="k">Example {i + 1:02d} · {esc(e["niche"])}</div><div class="k" style="text-align:right">Audience</div>'
            f'<div class="s">{esc(e["source"])}</div><div class="v"><b>Core idea:</b> {esc(e["idea"])}</div><div class="v">{esc(e["audience"])}</div></div>'
            '<div class="wx-grid">'
            f'<div class="wb"><h5>1 · Short-form video</h5><div class="em">{esc(v_h)}</div><ol>{"".join(f"<li>{esc(b)}</li>" for b in beats)}</ol></div>'
            f'<div class="wb"><h5>2 · Carousel (6 slides)</h5><ol>{"".join(f"<li>{esc(s)}</li>" for s in e["carousel"])}</ol></div>'
            f'<div class="wb"><h5>3 · Newsletter</h5><b>{esc(e["newsletter"][0])}</b><br>{esc(e["newsletter"][1])}</div>'
            f'<div class="wb"><h5>4 · Blog post outline</h5><b>{esc(e["blog"][0])}</b><ul>{"".join(f"<li>{esc(h)}</li>" for h in e["blog"][1])}</ul></div>'
            f'<div class="wb wide"><h5>5 · Social media post</h5>{esc(e["social"])}</div>'
            f'<div class="wb"><h5>6 · Quote graphic</h5><div class="em">{esc(e["quote"])}</div></div>'
            f'<div class="wb"><h5>7 · Hook</h5><div class="em">{esc(e["hook"])}</div></div>'
            f'<div class="wb wide"><h5>8 · Call to action</h5>{esc(e["cta"])}</div></div>')

    def dx(w):
        w.para(f'Source: {e["source"]}', bold=True); w.para(f'Core idea: {e["idea"]}  ·  Audience: {e["audience"]}')
        w.para('1. Short-form video — ' + v_h, bold=True); [w.para('   • ' + b) for b in beats]
        w.para('2. Carousel', bold=True); [w.para(f'   {n + 1}. {s}') for n, s in enumerate(e['carousel'])]
        w.para('3. Newsletter — ' + ' / '.join(e['newsletter']))
        w.para('4. Blog — ' + e['blog'][0], bold=True); [w.para('   • ' + h) for h in e['blog'][1]]
        w.para('5. Social post — ' + e['social']); w.para('6. Quote — ' + e['quote']); w.para('7. Hook — ' + e['hook']); w.para('8. CTA — ' + e['cta'])
    return Raw(html, fill=True, docx_text=dx)


def repurpose_map():
    labs = ['Short video', 'Carousel', 'Newsletter', 'Blog post', None, 'Social post', 'Quote graphic', 'Hook ideas', 'CTA / offer']
    cells = ''.join('<div class="hub"><b>Source idea</b><span>Write your one core idea here</span></div>' if l is None else f'<div class="sp"><b>{l}</b></div>' for l in labs)
    return Raw(f'<div class="map">{cells}</div>', fill=True, docx_text=lambda w: [w.para(f'{l}: ______________________________') for l in ['Source idea'] + [x for x in labs if x]])


def workbook():
    d = Doc(P.info, 'Content Repurposing Workbook', TH, short='Repurposing Workbook')
    d.cover('The Content *Repurposing* Machine', 'Turn one idea into a week of content — templates, prompts and worked examples.', photo='cr1', style='split', kicker='Workbook', badge='16 templates')
    d.page('How the machine works', [
        Lead('Most creators run out of time, not ideas. Repurposing means taking one strong piece of content — a blog post, video, podcast, talk or client conversation — and adapting it for every place your audience spends time.'),
        Steps([('Choose a source', 'Pick one piece with a clear, useful idea (Template 01).'), ('Break it down', 'Extract the key ideas, stories and quotes (Templates 02–03, 11).'),
               ('Find angles', 'Match each idea to an audience need and a platform (Templates 04–05).'), ('Create', 'Use the format templates and prompt cards to draft each piece (Templates 06–10, 12–13).'),
               ('Publish & track', 'Schedule, publish and learn what works (Templates 14–16 and the spreadsheet).')]),
        Callout('Repurposing is adapting, not copy-pasting. Each platform has its own length, tone and format — the Platform Adaptation Matrix shows how to adjust.', 'Key idea'),
        Cols([Box('Great sources to start with', [Checklist(['A blog post that still gets visits', 'A video or podcast episode you are proud of', 'A talk, workshop or webinar', 'A long client email that explained something well', 'A FAQ you answer often', 'Notes from a course or book you created'], compact=True)])],
             [Box('Repurposing rules', [Checklist(['One core idea per piece', 'Adapt length and tone to the platform', 'Lead with a hook made for that format', 'Add a fresh example or angle', 'One clear call to action', 'Space pieces out over days or weeks'], compact=True)])]),
        Callout(NOTE, 'Honest note'),
    ], kicker='Start here')
    d.page('One source, eight pieces', [Prose('Use this map for any source. Write the core idea in the centre and one draft idea in each box. The 20 worked examples later in this workbook follow exactly this shape.'), repurpose_map()], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, stage, more=()):
        n[0] += 1
        for k, (t2, b2) in enumerate([(title, blocks), *more]):
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {stage}')
            d.pages[-1].tid = n[0]

    d.divider('Plan', 'Choose your source and pull out the ideas worth sharing.', photo='cr3')
    tp('Content source planning worksheet', [
        Prose('List content you have already made. Score each one to choose the best source for this round of repurposing.'),
        Table([('Source title', 2.0), ('Format', 0.8), ('Date', 0.6), ('Still accurate?', 0.6), ('Useful idea?', 0.6), ('Story / example?', 0.6), ('Score', 0.5)], rows=12, rowh='0.42in'),
        Fields(['Chosen source', 'Why this one', 'Target audience', 'Repurposing deadline'], cols=2),
    ], 'Plan')
    tp('Original content breakdown framework', [
        Fields(['Source title', 'Format & length', 'Link / location', 'Original audience'], cols=2),
        Table([('Part', 1.3), ('What it says', 3.0), ('Reusable as…', 1.7)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[p_, '', ''] for p_ in ['Main message', 'Problem addressed', 'Key points (1)', 'Key points (2)', 'Key points (3)', 'Story / example', 'Data or facts (with source)', 'Steps / process', 'Strongest line', 'Call to action']]),
    ], 'Plan')
    tp('Key idea extraction worksheet', [
        Prose('Find every idea that could stand on its own as a post. Aim for at least 8.'),
        Table([('#', 0.3), ('Key idea (one sentence)', 3.0), ('Type', 1.0), ('Strength 1–5', 0.7), ('Use first?', 0.6)], rows=0, rowh='0.52in', check_cols={4}, data=[[str(i), '', '', '', ''] for i in range(1, 13)]),
        Callout('Types: tip · story · mistake · opinion · step-by-step · question · stat · quote.', 'Idea types'),
    ], 'Plan')
    tp('Audience angle mapping', [
        Fields(['Core idea'], cols=1),
        Table([('Audience segment', 1.4), ('Their situation', 1.6), ('What they care about', 1.5), ('Angle for them', 1.5)], rows=0, rowh='0.7in', first_col_bold=True,
              data=[['Complete beginner', '', '', ''], ['Intermediate', '', '', ''], ['Advanced / expert', '', '', ''], ['Sceptic', '', '', ''], ['Busy / time-poor', '', '', ''], ['Potential customer', '', '', ''], ['', '', '', '']]),
        Lines(3, 'Strongest angle and why', fill=True),
    ], 'Plan')
    tp('Platform adaptation matrix', [
        Prose('A reference for adapting the same idea to different formats. Adjust to your own audience and platforms — guidelines change, so test and observe.'),
        Table([('Format', 1.1), ('Length', 1.0), ('Tone', 1.0), ('Structure', 1.6), ('Visual', 1.3)], rows=0, rowh='0.55in', first_col_bold=True,
              data=[['Short video', '15–60 seconds', 'Direct, energetic', 'Hook → 3 beats → payoff', 'Face, text on screen'], ['Carousel', '5–10 slides', 'Clear, scannable', 'Promise → steps → summary', 'Bold text, one idea per slide'],
                    ['Newsletter', '300–800 words', 'Personal, warm', 'Story → lesson → action', 'Minimal, one image'], ['Blog post', '800–2,000 words', 'Helpful, thorough', 'Intro → H2 sections → summary', 'Headers, images, lists'],
                    ['Text post', '50–250 words', 'Conversational', 'Hook → insight → question', 'Optional image'], ['Quote graphic', '5–20 words', 'Memorable', 'One strong line', 'Large type, brand colours'],
                    ['Pin', 'Title + 1–2 sentences', 'Search-friendly', 'Keyword title → benefit', 'Vertical image + text'], ['Podcast / audio', '5–30 minutes', 'Natural', 'Intro → story → takeaways', 'Cover art'], ['Thread / long post', '5–10 parts', 'Punchy', 'Hook → numbered points → recap', 'Text only']]),
    ], 'Plan', more=[('Platform adaptation matrix — my platforms', [
        Table([('My platform', 1.2), ('Format', 1.0), ('Length', 0.9), ('Tone', 0.9), ('Best posting days', 1.0), ('Notes', 1.0)], rows=10, rowh='0.62in'),
        Lines(4, 'What I have learned works on each platform', fill=True)])])
    d.page('Content pillar planner', [
        Prose('Pillars are the 3–5 topics you return to again and again. Sorting sources by pillar keeps your content balanced.'),
        Table([('Pillar', 1.3), ('Why it matters to my audience', 2.0), ('Sources I already have', 1.6), ('Ideas to create', 1.1)], rows=0, rowh='0.95in', first_col_bold=True, data=[[f'{i}.', '', '', ''] for i in range(1, 6)]),
        Lines(3, 'Balance check — which pillar needs more attention?', fill=True),
    ], kicker='Plan')
    d.divider('Create', 'Templates for every format — plus hooks, quotes and CTAs.', photo='cr2')
    tp('Short-form video script template', [
        Fields(['Video title', 'Platform', 'Target length', 'Source idea'], cols=2),
        Table([('Section', 1.1), ('Time', 0.6), ('What I say', 2.6), ('On screen / text overlay', 1.7)], rows=0, rowh='0.78in', first_col_bold=True,
              data=[['Hook', '0–3s', '', ''], ['Context', '3–8s', '', ''], ['Point 1', '', '', ''], ['Point 2', '', '', ''], ['Point 3', '', '', ''], ['Payoff', '', '', ''], ['CTA', '', '', '']]),
        Fields(['Caption', 'Hashtags / keywords'], cols=2),
    ], 'Create')
    tp('Carousel outline template', [
        Fields(['Carousel title', 'Platform', 'Source idea', 'Slide count'], cols=2),
        Table([('Slide', 0.6), ('Headline (max ~8 words)', 2.4), ('Supporting text', 2.2), ('Visual', 0.8)], rows=0, rowh='0.5in', first_col_bold=True,
              data=[['1 Cover', '', '', ''], ['2', '', '', ''], ['3', '', '', ''], ['4', '', '', ''], ['5', '', '', ''], ['6', '', '', ''], ['7', '', '', ''], ['8', '', '', ''], ['9 Summary', '', '', ''], ['10 CTA', '', '', '']]),
        Fields(['Caption'], cols=1),
    ], 'Create')
    tp('Newsletter conversion template', [
        Fields(['Source', 'Send date'], cols=2),
        Table([('Part', 1.3), ('Notes', 4.7)], rows=0, rowh='0.72in', first_col_bold=True,
              data=[['Subject line options', ''], ['Preview text', ''], ['Personal opening', ''], ['The story or problem', ''], ['The lesson / key idea', ''], ['How to apply it', ''], ['Call to action', ''], ['P.S.', '']]),
    ], 'Create')
    tp('Blog post outline', [
        Fields(['Working title', 'Main search phrase', 'Reader', 'Target length'], cols=2),
        Table([('Section', 1.2), ('Heading', 2.0), ('Key points', 2.8)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[['Intro', '', ''], ['H2 — 1', '', ''], ['H2 — 2', '', ''], ['H2 — 3', '', ''], ['H2 — 4', '', ''], ['Example', '', ''], ['Summary', '', ''], ['CTA', '', '']]),
        Fields(['Meta description', 'Internal links / related posts'], cols=2),
    ], 'Create')
    tp('Social media post template', [
        Fields(['Platform', 'Post date', 'Source idea', 'Post type'], cols=2),
        Box('Hook (first line)', [Lines(2)]), Box('Body', [Lines(7)]), Box('Closing question or CTA', [Lines(2)]),
        Cols([Box('Visual idea', [Lines(3)])], [Box('Hashtags / keywords', [Lines(3)])]),
    ], 'Create')
    tp('Quote extraction worksheet', [
        Prose('Pull short, memorable lines from your source. Good quotes are specific, surprising or reassuring — and under about 20 words.'),
        Table([('#', 0.3), ('Quote', 3.6), ('Where in source', 1.0), ('Use for', 1.1)], rows=0, rowh='0.56in', data=[[str(i), '', '', ''] for i in range(1, 13)]),
    ], 'Create')
    tp('Content hook worksheet', [
        Table([('Hook type', 1.3), ('Starter', 2.2), ('My hook', 2.5)], rows=0, rowh='0.56in', first_col_bold=True,
              data=[['Question', '"What if…?" / "Why do…?"', ''], ['Bold claim', '"[Common belief] is wrong."', ''], ['Mistake', '"Stop doing [X] if you want [Y]."', ''], ['Story', '"Last week, something happened…"', ''],
                    ['Curiosity', '"The [topic] trick nobody talks about."', ''], ['Number', '"3 things I wish I knew about…"', ''], ['Relatable', '"If you\'ve ever [situation]…"', ''], ['Result', '"How I [result] without [pain]."', ''],
                    ['Contrast', '"[A] vs. [B]: what actually matters."', ''], ['Direct', '"Here\'s how to [result] in [time]."', '']]),
        Callout('A good hook makes a promise the content keeps. Avoid exaggerated claims or clickbait you can\'t deliver on.', 'Tip'),
    ], 'Create')
    tp('CTA writing worksheet', [
        Table([('Goal', 1.3), ('Example CTA', 2.4), ('My CTA', 2.3)], rows=0, rowh='0.58in', first_col_bold=True,
              data=[['Save', '"Save this for your next…"', ''], ['Comment', '"Tell me your… in the comments."', ''], ['Share', '"Send this to a friend who…"', ''], ['Follow', '"Follow for more on [topic]."', ''],
                    ['Subscribe', '"Get the full guide in my newsletter."', ''], ['Click', '"Read the full post (link in bio)."', ''], ['Download', '"Grab the free template."', ''], ['Buy', '"Find the full kit in my shop."', ''], ['Reply', '"Reply and tell me…"', '']]),
        Lines(3, 'One CTA per piece — which matters most this week?', fill=True),
    ], 'Create')
    d.divider('Publish & Track', 'Schedule, publish and learn what works.', photo='cr5')
    tp('Publishing calendar', [
        Fields(['Month', 'Main source this month'], cols=2),
        Table([('Mon', 1.0), ('Tue', 1.0), ('Wed', 1.0), ('Thu', 1.0), ('Fri', 1.0), ('Sat', 1.0), ('Sun', 1.0)], rows=5, fill=True),
        Callout('Write the platform and format in each day, e.g. "IG carousel — budgeting steps".', 'Tip'),
    ], 'Publish', more=[('Publishing calendar — weekly plan', [
        Table([('Day', 0.8), ('Platform', 1.0), ('Format', 1.0), ('Piece / title', 2.2), ('Status', 0.7), ('Done', 0.5)], rows=0, rowh='0.42in', first_col_bold=True, check_cols={5},
              data=[[dd, '', '', '', '', ''] for dd in ['Mon', '', 'Tue', '', 'Wed', '', 'Thu', '', 'Fri', '', 'Sat', '', 'Sun', '']]),
        Lines(3, 'Notes', fill=True)])])
    d.page('Weekly repurposing routine', [
        Prose('A simple routine that turns repurposing into a habit. Adjust the days to fit your week.'),
        Table([('Day', 0.9), ('Task', 3.3), ('Time', 0.7), ('Done', 0.5)], rows=0, rowh='0.46in', first_col_bold=True, check_cols={3},
              data=[['Monday', 'Choose this week\'s source; complete breakdown and key ideas', '30 min', ''], ['Monday', 'Draw 3 prompt cards; map angles and platforms', '15 min', ''],
                    ['Tuesday', 'Draft short video script and carousel', '45 min', ''], ['Wednesday', 'Draft newsletter and social posts', '45 min', ''], ['Thursday', 'Create visuals and quote graphics', '45 min', ''],
                    ['Friday', 'Schedule everything; update the tracker', '20 min', ''], ['Friday', 'Log last week\'s performance; note one lesson', '15 min', '']]),
        Cols([Box('This week\'s source', [Lines(3)])], [Box('Lesson from last week', [Lines(3)])]),
    ], kicker='Publish')
    tp('Repurposing workflow tracker', [
        Fields(['Source', 'Start date'], cols=2),
        Table([('Piece', 1.6), ('Platform', 0.9), ('Draft', 0.5), ('Edit', 0.5), ('Visual', 0.5), ('Scheduled', 0.6), ('Published', 0.6), ('Date', 0.7)], rows=0, rowh='0.46in', check_cols={2, 3, 4, 5, 6},
              data=[[p_, '', '', '', '', '', '', ''] for p_ in ['Short video', 'Carousel', 'Newsletter', 'Blog post', 'Social post', 'Quote graphic', 'Pin', 'Thread', '', '', '', '', '']]),
    ], 'Publish')
    tp('Content performance tracker', [
        Table([('Piece', 1.5), ('Platform', 0.8), ('Date', 0.6), ('Views', 0.6), ('Likes', 0.5), ('Comments', 0.6), ('Shares', 0.5), ('Saves', 0.5), ('Clicks', 0.5)], rows=16, fill=True),
        Cols([Box('What worked best', [Lines(3)])], [Box('What I\'ll try next', [Lines(3)])]),
    ], 'Publish')
    d.divider('20 Worked Examples', 'One source idea, eight finished content pieces — twenty times.', photo='cr4')
    d.page('Worked examples at a glance', [
        Prose('Each example takes one original source and turns it into eight pieces: a short-form video, carousel, newsletter, blog outline, social post, quote, hook and call to action. All examples are original and illustrative — adapt them to your own voice and audience.'),
        Table([('#', 0.3), ('Niche', 1.3), ('Source', 4.4)], rows=0, rowh='0.3in', data=[[str(i + 1), e['niche'], e['source']] for i, e in enumerate(EXAMPLES)]),
        Callout('Read the source and core idea first. Then compare how the hook, length and tone change across formats. Finally, rewrite one example for your own niche — keep the structure, change the topic.', 'How to study an example'),
    ], kicker='Worked examples')
    for i, e in enumerate(EXAMPLES):
        d.page(f'Example {i + 1}: {e["niche"]}', [ex_page(i, e)], kicker='Worked example')
    d.divider('Prompt Library', '100 original content transformation prompts in 10 categories.', photo='cr6')
    for ci, c in enumerate(CATEGORIES):
        d.page(f'{c} prompts', [Table([('#', 0.35), ('Prompt', 3.7), ('My idea', 1.95)], rows=0, rowh='minmax(0.66in,auto)', data=[[str(ci * 10 + k + 1), p_, ''] for k, p_ in enumerate(PROMPTS[c])])], kicker=f'Prompt library · {ci + 1:02d}')
    return d


def card_html(c):
    return (f'<div class="pc" style="--c:{c["col"]}"><div class="pc-h"><span class="cat">{esc(c["cat"])}</span><span class="no">#{c["n"]:03d}</span></div>'
            f'<div class="pc-b">{esc(c["p"])}</div><div class="pc-l">My idea</div><div class="pc-f"><div>My source:</div><div>Format / platform:</div></div></div>')


def cards_doc():
    d = Doc(P.info, '100 Content Prompt Cards', TH, short='Prompt Cards')
    d.cover('100 Content *Prompt* Cards', 'Original prompts for turning one idea into many pieces of content. Print, cut and shuffle.', photo='cr3', style='frame', kicker='The Content Repurposing Machine')
    d.page('How to use the prompt cards', [
        Steps([('Print', 'Print at 100% scale on card stock or heavy paper. Four cards per page.'), ('Cut', 'Cut along the faint dashed lines.'), ('Pick a source', 'Choose one piece of content you have already made.'),
               ('Draw cards', 'Draw three cards from different categories and apply each to your source.'), ('Draft', 'Write the idea on the card and draft the piece with the matching template.')]),
        Table([('Category', 1.8), ('Cards', 0.8), ('Best for', 3.4)], rows=0, rowh='0.28in', first_col_bold=True,
              data=[[c, f'{i * 10 + 1:03d}–{i * 10 + 10:03d}', b] for i, (c, b) in enumerate(zip(CATEGORIES, ['Teaching and explaining', 'Connection and memorability', 'Proof and practical examples', 'Step-by-step help', 'Thought leadership',
                                                                                                         'Scannable, saveable posts', 'Helpful warnings', 'Answering real questions', 'Selling honestly', 'Building trust']))]),
        Table([('Card recipe', 1.2), ('Draw', 2.9), ('Great for', 1.9)], rows=0, rowh='0.3in', first_col_bold=True, title='Card recipes to try',
              data=[['The teacher', 'Educational + Tutorials + FAQs', 'A week of helpful, saveable posts'], ['The storyteller', 'Storytelling + Personal Experience + Mistakes', 'Building connection and trust'],
                    ['The expert', 'Case Studies + Opinions + Lists', 'Showing depth and point of view'], ['The launch', 'Product Promotion + FAQs + Case Studies', 'Introducing an offer honestly'], ['Wild card', 'Any three, shuffled', 'Breaking a creative rut']]),
        Callout('Prefer screens? Use the Prompt Library pages in the workbook or the editable Word file.', 'Digital use'),
    ], kicker='Prompt cards')
    cs = []
    for ci, c in enumerate(CATEGORIES):
        for k, p_ in enumerate(PROMPTS[c]):
            n_ = ci * 10 + k + 1
            cs.append(dict(n=n_, cat=c, p=p_, col=CAT_COL[ci], docx=(lambda n_=n_, c=c, p_=p_: (lambda w: (w.heading(f'#{n_:03d} · {c}', 3), w.para(p_), w.para('My source: ____________   Format / platform: ____________'))))()))
    d.cards(cs, card_html, per=4)
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
PLATFORMS = ['TikTok', 'Instagram', 'Email', 'Blog', 'LinkedIn', 'Pinterest', 'YouTube', 'Facebook', 'Podcast', 'Other']
FORMATS = ['Short video', 'Carousel', 'Newsletter', 'Blog post', 'Social post', 'Quote graphic', 'Pin', 'Thread', 'Podcast', 'Other']
STATUSES = ['Idea', 'Drafting', 'Scheduled', 'Published']
SOURCES = [('Why I give every pound a job before payday', 'Blog post', D(-75), 'Money', EXAMPLES[0]['idea']), ('Why I raised my rates (and how)', 'YouTube video', D(-50), 'Business', EXAMPLES[4]['idea']),
           ('The two-list method', 'Newsletter', D(-25), 'Productivity', EXAMPLES[11]['idea']), ('Cook once, eat three ways', 'Blog post', D(-6), 'Home', EXAMPLES[7]['idea'])]
PLAN = [('Short video', 'TikTok', 'Storytelling'), ('Carousel', 'Instagram', 'Tutorials'), ('Newsletter', 'Email', 'Personal Experience'), ('Blog post', 'Blog', 'Educational'), ('Social post', 'LinkedIn', 'Opinions'), ('Pin', 'Pinterest', 'Lists')]


def pieces():
    out = []
    n = 1
    for si, s in enumerate(SOURCES):
        for k, (fmt, plat, cat) in enumerate(PLAN):
            base = (s[2] - TODAY).days
            if si < 2:
                st, sch, pub = 'Published', D(base + 2 + 2 * k), D(base + 2 + 2 * k)
            elif si == 2:
                st, sch, pub = (('Published', D(base + 2 + 2 * k), D(base + 2 + 2 * k)) if k < 4 else ('Scheduled', D(3), None) if k == 4 else ('Drafting', D(-2), None))
            else:
                st, sch, pub = (('Scheduled', D(5), None), ('Scheduled', D(12), None), ('Drafting', None, None), ('Drafting', None, None), ('Idea', None, None), ('Idea', None, None))[k]
            title = {'Short video': EXAMPLES_BY[si]['video'][0].replace('Hook: ', ''), 'Carousel': EXAMPLES_BY[si]['carousel'][0], 'Newsletter': EXAMPLES_BY[si]['newsletter'][0].replace('Subject: ', ''),
                     'Blog post': EXAMPLES_BY[si]['blog'][0], 'Social post': EXAMPLES_BY[si]['hook'], 'Pin': EXAMPLES_BY[si]['carousel'][0]}[fmt].strip('"')
            out.append((f'P{n:03d}', s[0], fmt, plat, cat, title, st, sch, pub))
            n += 1
    return out


EXAMPLES_BY = [EXAMPLES[0], EXAMPLES[4], EXAMPLES[11], EXAMPLES[7]]


def perf_rows():
    out = []
    mult = {'TikTok': 9, 'Instagram': 6, 'Email': 2, 'Blog': 3, 'LinkedIn': 4, 'Pinterest': 5}
    for i, p in enumerate(x for x in pieces() if x[6] == 'Published'):
        v = 180 * mult[p[3]] + 37 * i
        out.append((p[0], p[8] + dt.timedelta(days=7) if p[8] + dt.timedelta(days=7) <= TODAY else TODAY, v, v // 18 + i, v // 120 + 1, v // 200 + i % 3, v // 60, v // 90 + 2))
    return out


def spreadsheet(sample, path):
    x = XL(accent='#0F8B8D', soft='#E9F5F4', ink='#16242B', accent2='#F26B4F')
    x.instructions('Content Repurposing Tracker', 'Plan sources, track every repurposed piece from idea to published, see your publishing calendar and measure performance by platform and format.', [
        ('Set up', ['1. Lists — edit platforms and formats to match the places you publish.', '2. Sources — add each original piece of content you want to repurpose.']),
        ('Every week', ['3. Pieces — add one row per repurposed piece: source, format, platform, prompt category, title, status and dates. Flags show OVERDUE and THIS WEEK.',
                        '4. Calendar — type any date into the yellow cell to see that month with the number of pieces scheduled each day.', '5. Performance — after a piece has been live for a while, log its numbers (one row per piece; update as needed).']),
        ('Results', ['Summary: pieces, published, views and engagement rate by platform and by format, plus published per month.', 'Dashboard: everything at a glance with charts.']),
        ('Important', [NOTE, 'Engagement rate = (likes + comments + shares + saves) ÷ views. Platforms measure numbers differently; compare like with like.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. Functions: COUNTIFS, SUMIFS, INDEX, MATCH, WEEKDAY, EDATE, IFERROR, TODAY. Google Sheets supports these functions; not tested inside Google Sheets — check charts after import.'])])
    Li = x.sheet('Lists', 'Lists', 'Edit these lists — dropdowns and summaries update automatically.', widths=[22, 4, 22, 4, 22, 4, 22])
    x.headers(Li, 4, ['Platforms', '', 'Formats', '', 'Prompt categories', '', 'Statuses'])
    for i in range(12):
        Li.cell(row=5 + i, column=1, value=PLATFORMS[i] if i < len(PLATFORMS) else None); Li.cell(row=5 + i, column=3, value=FORMATS[i] if i < len(FORMATS) else None)
    for i, c in enumerate(CATEGORIES):
        Li.cell(row=5 + i, column=5, value=c)
    for i, s in enumerate(STATUSES):
        Li.cell(row=5 + i, column=7, value=s)
    x.grid(Li, 5, 16, 1, 1, inputs={1}); x.grid(Li, 5, 16, 3, 3, inputs={3}); x.grid(Li, 5, 14, 5, 5); x.grid(Li, 5, 8, 7, 7)
    NS, NP, NF = 200, 1500, 1500
    PC = lambda c: f'Pieces!${c}$5:${c}${4+NP}'
    FC = lambda c: f'Performance!${c}$5:${c}${4+NF}'

    So = x.sheet('Sources', 'Content Sources', 'Original pieces you repurpose. Counts come from the Pieces tab.', widths=[40, 15, 12, 14, 46, 9, 10, 10, 11, 13])
    x.headers(So, 4, ['Source title', 'Format', 'Date', 'Pillar / topic', 'Core idea', 'Pieces', 'Published', 'Remaining', 'Views', 'Status'])
    if sample:
        for i, s in enumerate(SOURCES):
            x.put(So, 5 + i, 1, [list(s)])
    for r in range(5, 5 + NS):
        So[f'F{r}'] = f'=IF(A{r}="","",COUNTIF({PC("B")},A{r}))'
        So[f'G{r}'] = f'=IF(A{r}="","",COUNTIFS({PC("B")},A{r},{PC("G")},"Published"))'
        So[f'H{r}'] = f'=IF(A{r}="","",F{r}-G{r})'
        So[f'I{r}'] = f'=IF(A{r}="","",SUMIFS({FC("G")},{FC("E")},A{r}))'
        So[f'J{r}'] = f'=IF(A{r}="","",IF(F{r}=0,"NOT STARTED",IF(H{r}=0,"COMPLETE","IN PROGRESS")))'
    x.grid(So, 5, 4 + NS, 1, 10, inputs={1, 2, 3, 4, 5}, fmt={3: 'dd mmm yyyy', 9: '#,##0'})
    x.dv_date(So, f'C5:C{4+NS}')
    x.cf(So, f'J5:J{4+NS}', 'J5="COMPLETE"', 'E3F6EA', '1E7B46', bold=True); x.cf(So, f'J5:J{4+NS}', 'J5="IN PROGRESS"', 'FFF1D6', '9A6A10', bold=True)
    So.freeze_panes = 'B5'; So.auto_filter.ref = f'A4:J{4+NS}'

    Pi = x.sheet('Pieces', 'Repurposed Pieces (Workflow)', 'One row per piece. Flags: OVERDUE (scheduled date passed, not published) and THIS WEEK.', widths=[8, 34, 14, 13, 18, 44, 12, 12, 12, 24, 12, 11])
    x.headers(Pi, 4, ['ID', 'Source', 'Format', 'Platform', 'Prompt category', 'Title / hook', 'Status', 'Scheduled', 'Published', 'Link / notes', 'Flag', 'Pub. month'])
    if sample:
        for i, p in enumerate(pieces()):
            x.put(Pi, 5 + i, 1, [list(p)])
    for r in range(5, 5 + NP):
        Pi[f'K{r}'] = f'=IF(F{r}="","",IF(G{r}="Published","PUBLISHED",IF(H{r}="","",IF(H{r}<TODAY(),"OVERDUE",IF(H{r}-TODAY()<=7,"THIS WEEK","")))))'
        Pi[f'L{r}'] = f'=IF(I{r}="","",DATE(YEAR(I{r}),MONTH(I{r}),1))'
    x.grid(Pi, 5, 4 + NP, 1, 12, inputs={1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, fmt={8: 'dd mmm yyyy', 9: 'dd mmm yyyy', 12: 'mmm yyyy'})
    x.dv_list(Pi, f'B5:B{4+NP}', formula=f'Sources!$A$5:$A${4+NS}'); x.dv_list(Pi, f'C5:C{4+NP}', formula='Lists!$C$5:$C$16'); x.dv_list(Pi, f'D5:D{4+NP}', formula='Lists!$A$5:$A$16')
    x.dv_list(Pi, f'E5:E{4+NP}', formula='Lists!$E$5:$E$14'); x.dv_list(Pi, f'G5:G{4+NP}', formula='Lists!$G$5:$G$8'); x.dv_date(Pi, f'H5:I{4+NP}')
    x.cf(Pi, f'K5:K{4+NP}', 'K5="OVERDUE"', 'FDE2DC', 'B5422B', bold=True); x.cf(Pi, f'K5:K{4+NP}', 'K5="THIS WEEK"', 'FFF1D6', '9A6A10', bold=True); x.cf(Pi, f'K5:K{4+NP}', 'K5="PUBLISHED"', 'E3F6EA', '1E7B46')
    Pi.freeze_panes = 'C5'; Pi.auto_filter.ref = f'A4:L{4+NP}'

    Pf = x.sheet('Performance', 'Content Performance', 'One row per published piece. Title, platform and source fill in from the ID.', widths=[8, 36, 12, 13, 30, 12, 10, 9, 10, 9, 9, 9, 12, 11])
    x.headers(Pf, 4, ['Piece ID', 'Title', 'Platform', 'Format', 'Source', 'Measured on', 'Views', 'Likes', 'Comments', 'Shares', 'Saves', 'Clicks', 'Engagements', 'Eng. rate'])
    if sample:
        for i, f in enumerate(perf_rows()):
            Pf.cell(row=5 + i, column=1, value=f[0]); Pf.cell(row=5 + i, column=6, value=f[1])
            for k, v in enumerate(f[2:]):
                Pf.cell(row=5 + i, column=7 + k, value=v)
    lk = lambda col, r: f'IFERROR(INDEX({PC(col)},MATCH(A{r},{PC("A")},0)),"")'
    for r in range(5, 5 + NF):
        Pf[f'B{r}'] = f'=IF(A{r}="","",{lk("F", r)})'; Pf[f'C{r}'] = f'=IF(A{r}="","",{lk("D", r)})'; Pf[f'D{r}'] = f'=IF(A{r}="","",{lk("C", r)})'; Pf[f'E{r}'] = f'=IF(A{r}="","",{lk("B", r)})'
        Pf[f'M{r}'] = f'=IF(A{r}="","",N(H{r})+N(I{r})+N(J{r})+N(K{r}))'
        Pf[f'N{r}'] = f'=IF(OR(A{r}="",N(G{r})=0),"",M{r}/G{r})'
    x.grid(Pf, 5, 4 + NF, 1, 14, inputs={1, 6, 7, 8, 9, 10, 11, 12}, fmt={6: 'dd mmm yyyy', 7: '#,##0', 8: '#,##0', 9: '#,##0', 10: '#,##0', 11: '#,##0', 12: '#,##0', 13: '#,##0', 14: '0.0%'})
    x.dv_list(Pf, f'A5:A{4+NF}', formula=f'Pieces!$A$5:$A${4+NP}'); x.dv_date(Pf, f'F5:F{4+NF}'); x.dv_num(Pf, f'G5:L{4+NF}', 0)
    x.bar_auto(Pf, f'N5:N{4+NF}', '0F8B8D')
    Pf.freeze_panes = 'C5'; Pf.auto_filter.ref = f'A4:N{4+NF}'

    Su = x.sheet('Summary', 'Summary by Platform & Format', 'Calculated from Pieces and Performance.', widths=[18, 10, 11, 12, 13, 11, 3, 18, 10, 11, 12, 13, 11])
    for col0, title, lst, pcol, fcol in ((1, 'By platform', 'A', 'D', 'C'), (8, 'By format', 'C', 'C', 'D')):
        x.section(Su, f'{L(col0)}4', title)
        x.headers(Su, 5, ['Platform' if lst == 'A' else 'Format', 'Pieces', 'Published', 'Views', 'Engagements', 'Eng. rate'], col=col0)
        for i in range(12):
            r = 6 + i
            a = f'{L(col0)}{r}'
            Su[a] = f'=IF(Lists!{lst}{5+i}="","",Lists!{lst}{5+i})'
            Su[f'{L(col0+1)}{r}'] = f'=IF({a}="","",COUNTIF({PC(pcol)},{a}))'
            Su[f'{L(col0+2)}{r}'] = f'=IF({a}="","",COUNTIFS({PC(pcol)},{a},{PC("G")},"Published"))'
            Su[f'{L(col0+3)}{r}'] = f'=IF({a}="","",SUMIFS({FC("G")},{FC(fcol)},{a}))'
            Su[f'{L(col0+4)}{r}'] = f'=IF({a}="","",SUMIFS({FC("M")},{FC(fcol)},{a}))'
            Su[f'{L(col0+5)}{r}'] = f'=IF(OR({a}="",N({L(col0+3)}{r})=0),"",{L(col0+4)}{r}/{L(col0+3)}{r})'
        x.grid(Su, 6, 17, col0, col0 + 5, fmt={col0 + 3: '#,##0', col0 + 4: '#,##0', col0 + 5: '0.0%'})
    x.section(Su, 'A20', 'Published per month')
    x.headers(Su, 21, ['Month', 'Published', 'Views'], col=1)
    for i in range(12):
        r = 22 + i
        Su[f'A{r}'] = f'=EDATE(DATE(YEAR(TODAY()),MONTH(TODAY()),1),{i - 11})'
        Su[f'B{r}'] = f'=COUNTIFS({PC("L")},A{r})'
        Su[f'C{r}'] = f'=SUMIFS({FC("G")},{FC("P")},A{r})'
    x.grid(Su, 22, 33, 1, 3, fmt={1: 'mmm yyyy', 3: '#,##0'})
    x.chart(Su, 'col', 'H20', Reference(Su, min_col=2, min_row=21, max_row=33), Reference(Su, min_col=1, min_row=22, max_row=33), 'Pieces published per month', w=15, hgt=7)

    # helper column on Performance: publish month of the piece
    for r in range(5, 5 + NF):
        Pf[f'P{r}'] = f'=IF(A{r}="","",{lk("L", r)})'
    Pf.column_dimensions['P'].hidden = True

    Ca = x.sheet('Calendar', 'Publishing Calendar', 'Type any date in the yellow cell. Each day shows how many pieces are scheduled (and how many are already published).', widths=[16] * 7)
    Ca['A4'] = 'Month (any date):'; Ca['A4'].font = Font(bold=True)
    Ca['C4'] = '=TODAY()'; Ca['C4'].number_format = 'mmmm yyyy'; Ca['C4'].fill = x.input_fill; Ca['C4'].font = Font(bold=True, size=13, color='0F8B8D')
    Ca['E4'] = '=DATE(YEAR(C4),MONTH(C4),1)'; Ca['E4'].number_format = 'dd mmm yyyy'; Ca.column_dimensions['E'].width = 16
    Ca['F4'] = 'First day →'; Ca['F4'].font = Font(italic=True, color='777777', size=9)
    x.headers(Ca, 6, ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
    for w in range(6):
        for dcol in range(7):
            rd, rc = 7 + w * 2, 8 + w * 2
            off = w * 7 + dcol
            c = Ca.cell(row=rd, column=dcol + 1, value=f'=$E$4-WEEKDAY($E$4,2)+1+{off}')
            c.number_format = 'd'; c.font = Font(bold=True, color='16242B'); c.border = BOX
            cc = Ca.cell(row=rc, column=dcol + 1, value=f'=IF(COUNTIFS({PC("H")},{L(dcol+1)}{rd})=0,"",COUNTIFS({PC("H")},{L(dcol+1)}{rd})&IF(COUNTIFS({PC("H")},{L(dcol+1)}{rd})=1," piece"," pieces"))')
            cc.border = BOX; cc.font = Font(size=9, color='0F8B8D', bold=True)
            Ca.row_dimensions[rc].height = 30
        x.cf(Ca, f'A{7+w*2}:G{7+w*2}', f'MONTH(A{7+w*2})<>MONTH($E$4)', 'F4F4F4', 'BBBBBB')
        x.cf(Ca, f'A{7+w*2}:G{7+w*2}', f'A{7+w*2}=TODAY()', 'F26B4F', 'FFFFFF', bold=True)

    Db = x.sheet('Dashboard', 'Content Dashboard', None, widths=[28, 14, 4, 28, 14, 4, 28, 14])
    x.kpi(Db, 4, 1, 'SOURCES', f'=COUNTA(Sources!$A$5:$A${4+NS})', '0')
    x.kpi(Db, 4, 4, 'PIECES PLANNED', f'=COUNTA({PC("F")})', '0')
    x.kpi(Db, 4, 7, 'PUBLISHED', f'=COUNTIF({PC("G")},"Published")', '0')
    x.kpi(Db, 7, 1, 'PIECES PER SOURCE', '=IF(A5=0,0,D5/A5)', '0.0')
    x.kpi(Db, 7, 4, 'DUE IN NEXT 7 DAYS', f'=COUNTIF({PC("K")},"THIS WEEK")', '0')
    x.kpi(Db, 7, 7, 'OVERDUE', f'=COUNTIF({PC("K")},"OVERDUE")', '0')
    x.kpi(Db, 10, 1, 'TOTAL VIEWS', f'=SUM({FC("G")})', '#,##0')
    x.kpi(Db, 10, 4, 'ENGAGEMENTS', f'=SUM({FC("M")})', '#,##0')
    x.kpi(Db, 10, 7, 'ENGAGEMENT RATE', '=IF(A11=0,0,D11/A11)', '0.0%')
    x.kpi(Db, 13, 1, 'TOP PIECE (ENGAGEMENTS)', f'=IFERROR(INDEX({FC("B")},MATCH(MAX({FC("M")}),{FC("M")},0)),"—")', '@')
    x.kpi(Db, 13, 4, 'TOP PLATFORM (VIEWS)', '=IF(MAX(Summary!$D$6:$D$17)=0,"—",INDEX(Summary!$A$6:$A$17,MATCH(MAX(Summary!$D$6:$D$17),Summary!$D$6:$D$17,0)))', '@')
    x.kpi(Db, 13, 7, 'TOP FORMAT (ENG. RATE)', '=IF(COUNT(Summary!$M$6:$M$17)=0,"—",INDEX(Summary!$H$6:$H$17,MATCH(MAX(Summary!$M$6:$M$17),Summary!$M$6:$M$17,0)))', '@')
    for c_ in ('A14', 'D14', 'G14'):
        Db[c_].font = Font(size=11, bold=True, color='0F8B8D')
    x.section(Db, 'A17', 'Coming up (next scheduled pieces)')
    x.headers(Db, 18, ['Title', 'Date', '', 'Platform', 'Format', '', 'Source', 'Flag'], fill='F26B4F')
    Db.column_dimensions['Y'].hidden = True; Db.column_dimensions['Z'].hidden = True
    # upcoming pieces: sortable key on a hidden Pieces helper column (M)
    for r in range(5, 5 + NP):
        Pi[f'M{r}'] = f'=IF(AND(H{r}<>"",G{r}<>"Published",H{r}>=TODAY()),H{r}+ROW()/100000,"")'
    Pi.column_dimensions['M'].hidden = True
    for i in range(8):
        r = 19 + i
        Db[f'Z{r}'] = f'=IFERROR(SMALL({PC("M")},{i + 1}),"")'
        Db[f'Y{r}'] = f'=IF(Z{r}="","",MATCH(Z{r},{PC("M")},0))'
        g = lambda col: f'=IF(Y{r}="","",INDEX({PC(col)},Y{r}))'
        Db[f'A{r}'] = g('F'); Db[f'B{r}'] = g('H'); Db[f'D{r}'] = g('D'); Db[f'E{r}'] = g('C'); Db[f'G{r}'] = g('B'); Db[f'H{r}'] = g('K')
    x.grid(Db, 19, 26, 1, 8, fmt={2: 'dd mmm'})
    x.cf(Db, 'H19:H26', 'H19="THIS WEEK"', 'FFF1D6', '9A6A10', bold=True)
    x.chart(Db, 'bar', 'J4', Reference(Su, min_col=4, min_row=5, max_row=11), Reference(Su, min_col=1, min_row=6, max_row=11), 'Views by platform', w=14, hgt=7.5)
    x.chart(Db, 'col', 'J20', Reference(Su, min_col=2, min_row=21, max_row=33), Reference(Su, min_col=1, min_row=22, max_row=33), 'Published per month', w=14, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Content Repurposing Machine', price='$15', tagline='Turn one idea into a week of content — 16 templates, 100 original prompt cards, 20 worked examples and a content tracking spreadsheet.',
    cover_text='THE CONTENT REPURPOSING MACHINE — 16 templates · 100 prompt cards · 20 worked examples · Content tracker spreadsheet',
    description="""Stop starting from a blank page. **The Content Repurposing Machine** helps you turn one blog post, video, podcast or idea into a short video, carousel, newsletter, blog post, social posts, quotes and more — adapted properly for each platform.

**Workbook with 16 templates:** content source planning · original content breakdown · key idea extraction · audience angle mapping · platform adaptation matrix · short-form video script · carousel outline · newsletter conversion · blog post outline · social media post · quote extraction · content hook worksheet · CTA writing worksheet · publishing calendar · repurposing workflow tracker · content performance tracker.

**100 original prompt cards** across 10 categories: educational, storytelling, case studies, tutorials, opinions, lists, mistakes, FAQs, product promotion and personal experience. Print, cut and shuffle — or use the digital prompt library.

**20 fully worked examples:** each takes one source idea and turns it into eight finished pieces — a video hook and beats, 6-slide carousel, newsletter subject and opening, blog outline, social post, quote, hook and CTA.

**Content tracking spreadsheet:** sources, repurposed pieces with overdue/this-week flags, a monthly publishing calendar, performance tracking, summaries by platform and format, and a dashboard. Blank and sample versions, formula-tested.

Every template is also a **separate editable Word file**.

*These tools help you plan and create content; they do not guarantee views, followers or sales.*""",
    customer='Creators, coaches, consultants, freelancers and small businesses who publish on several platforms and want more content from less effort.',
    benefits=['Get more from every piece of content you make', 'Never start from a blank page', 'Adapt content properly for each platform', 'Find new angles for different audiences', 'Write stronger hooks and CTAs',
              'See exactly how one idea becomes eight pieces', 'Plan a consistent publishing calendar', 'Track every piece from idea to published', 'Learn which platforms and formats work for you', 'Reuse the system every week'],
    included=['Content Repurposing Workbook (PDF, Letter & A4 + fillable)', '16 templates as separate editable DOCX files', '100 Prompt Cards (PDF, Letter & A4, 4 per page) + editable DOCX', '20 worked examples', 'Content tracker spreadsheet — blank & sample', 'Quick-Start Guide'],
    how=['Choose one source you have already made.', 'Break it down and extract key ideas.', 'Map angles and platforms.', 'Draft each piece with the templates and prompt cards.', 'Schedule, publish and track results in the spreadsheet.'],
    faq=[('Do I need existing content?', 'It helps, but you can start with a single idea or a set of notes.'), ('Which platforms does it cover?', 'Any — the templates cover video, carousels, newsletters, blogs, text posts, pins and quotes, and the spreadsheet lists are editable.'),
         ('Are the prompts AI prompts?', 'They are content-creation prompts for you to answer. You can also use them with any writing tool you like.'), ('Will this grow my following?', 'It helps you publish more consistently; results depend on your content, audience and platforms. No guarantees.'),
         ('Can I edit the templates?', 'Yes — every template is a separate Word file, and the workbook has a fillable PDF.')],
    alt_titles=['Content Repurposing System', 'One Idea, Many Posts Toolkit', 'Content Creator Repurposing Kit', 'Social Media Content Multiplier', 'Content Planning & Repurposing Workbook'],
    keywords=['content repurposing', 'content planner', 'social media planner', 'content calendar', 'content creator templates', 'content ideas', 'carousel template', 'newsletter template', 'short video script template', 'small business marketing'],
    pins=['How to turn one blog post into 8 pieces of content', '100 content prompts when you\'re stuck', 'Short video script template', 'Carousel outline template', 'Hook formulas for social posts', 'CTA ideas that feel natural',
          'Content calendar that actually works', 'Platform adaptation cheat sheet', 'Track your content performance', 'Repurposing workflow for busy creators'],
    carousels=['One idea → eight posts', '10 hook types (with starters)', 'How to adapt for each platform', 'A worked example, step by step', 'Inside the Content Repurposing Machine'],
    ads=['Map graphic: "One idea. Eight pieces of content."', 'Prompt cards fanned out: "100 prompts for when you\'re stuck."', 'Worked example page: "See exactly how it\'s done."', 'Spreadsheet dashboard: "Know what\'s working."', 'Calendar: "Publish consistently without burning out."'],
    hooks=['You don\'t need more ideas. You need more from each idea.', 'One blog post can become a week of content.', 'Stuck for content? Draw a card.', 'Stop posting the same thing everywhere.', 'What happened to the content you made last month?'],
    upsells=['Digital Product Seller Launch Kit (Product 19)', 'Freelancer Project Management System (Product 17)', 'Bundle: Creator Business Collection'],
)


def build():
    P.setup()
    wb = workbook(); cd = cards_doc()
    P.add_doc(wb, 'Content_Repurposing_Workbook', 'Workbook with 16 templates, 20 worked examples and the prompt library', docx=True, docx_desc='Full workbook in one editable Word file', fillable=True)
    P.add_doc(cd, 'Content_Prompt_Cards', '100 printable prompt cards, 4 per page', docx=True, docx_desc='All 100 prompts in an editable Word file')
    qs = quickstart(P, T, 'Welcome! Choose one piece of content you have already made and run it through the machine.',
                    [('Plan', 'Source, breakdown, key ideas, angles, platforms.'), ('Create', 'Format templates, hooks, quotes, CTAs and prompt cards.'), ('Learn', 'Study a worked example in your niche.'), ('Publish', 'Calendar and workflow tracker.'), ('Track', 'Performance in the spreadsheet.')],
                    [('Content_Repurposing_Workbook_*.pdf', 'Workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Content_Prompt_Cards_*.pdf', '100 printable cards'), ('Templates_US_LETTER / A4', '16 separate DOCX templates'), ('Content_Tracker_BLANK / SAMPLE.xlsx', 'Tracking spreadsheet')],
                    sheet_steps=[('Lists', 'Your platforms & formats.'), ('Sources', 'Original content.'), ('Pieces', 'Each repurposed piece.'), ('Calendar', 'Month view.'), ('Performance', 'Results by piece.')],
                    tips=['Adapt, don\'t copy-paste', 'One CTA per piece', 'Draw 3 cards per source', 'Track what works', 'Results are not guaranteed'], photo='cr2')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, wb, 'Templates', 'tid', 'Template')
    blank, samp = (P.path('SPREADSHEETS', f'Content_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Content_Tracker_BLANK.xlsx', 'Content tracker — blank'); P.add_file('SPREADSHEETS/Content_Tracker_SAMPLE.xlsx', 'Content tracker — sample data')

    ps = pieces(); pr = perf_rows()
    pub = [p for p in ps if p[6] == 'Published']
    tv = sum(f[2] for f in pr); te = sum(f[3] + f[4] + f[5] + f[6] for f in pr)
    od = sum(1 for p in ps if p[6] != 'Published' and p[7] and p[7] < TODAY)
    wk = sum(1 for p in ps if p[6] != 'Published' and p[7] and 0 <= (p[7] - TODAY).days <= 7)
    byid = {p[0]: p for p in ps}
    top = max(pr, key=lambda f: f[3] + f[4] + f[5] + f[6]); top_t = byid[top[0]][5]
    pv = {}
    for f in pr:
        pv[byid[f[0]][3]] = pv.get(byid[f[0]][3], 0) + f[2]
    top_p = max(pv, key=pv.get)
    up = sorted([p for p in ps if p[6] != 'Published' and p[7] and p[7] >= TODAY], key=lambda p: (p[7], ps.index(p)))
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    f0 = pr[0]
    checks = [('Dashboard', 'A5', 4, 'Sources 4'), ('Dashboard', 'D5', len(ps), f'Pieces {len(ps)}'), ('Dashboard', 'G5', len(pub), f'Published {len(pub)}'), ('Dashboard', 'A8', near(len(ps) / 4), 'Pieces per source'),
              ('Dashboard', 'D8', wk, f'Due this week {wk}'), ('Dashboard', 'G8', od, f'Overdue {od}'), ('Dashboard', 'A11', tv, f'Views {tv}'), ('Dashboard', 'D11', te, f'Engagements {te}'), ('Dashboard', 'G11', near(te / tv), 'Engagement rate'),
              ('Dashboard', 'A14', top_t, 'Top piece by engagements'), ('Dashboard', 'D14', top_p, f'Top platform {top_p}'), ('Dashboard', 'A19', up[0][5], 'Next scheduled piece'), ('Dashboard', 'A20', up[1][5], 'Second scheduled piece'),
              ('Sources', 'F5', 6, 'Source 1 pieces'), ('Sources', 'J5', 'COMPLETE', 'Source 1 complete'), ('Sources', 'J7', 'IN PROGRESS', 'Source 3 in progress'), ('Sources', 'H8', 6, 'Source 4 remaining 6'),
              ('Sources', 'I5', sum(f[2] for f in pr if byid[f[0]][1] == SOURCES[0][0]), 'Source 1 views'),
              ('Pieces', 'K21', 'THIS WEEK', 'Scheduled +3 flagged THIS WEEK'), ('Pieces', 'K22', 'OVERDUE', 'Drafting with past date flagged OVERDUE'), ('Pieces', 'K5', 'PUBLISHED', 'Published flag'),
              ('Performance', 'B5', byid[f0[0]][5], 'Lookup title'), ('Performance', 'C5', byid[f0[0]][3], 'Lookup platform'), ('Performance', 'N5', near((f0[3] + f0[4] + f0[5] + f0[6]) / f0[2]), 'Engagement rate row 1'),
              ('Summary', 'C6', sum(1 for p in pub if p[3] == 'TikTok'), 'TikTok published'), ('Summary', 'D6', pv['TikTok'], 'TikTok views'), ('Summary', 'B33', sum(1 for p in pub if p[8].replace(day=1) == TODAY.replace(day=1)), 'Published this month'),
              ('Summary', 'C33', sum(f[2] for f in pr if byid[f[0]][8].replace(day=1) == TODAY.replace(day=1)), 'Views of pieces published this month')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'D5', 0, 'Blank pieces 0'), ('Dashboard', 'A14', '—', 'Blank top piece dash'), ('Dashboard', 'G11', 0, 'Blank engagement rate 0')]))
    pg = wb.find
    pv_ = Previews(P, T, ['cr1', 'cr2', 'cr5'], P.path('PDF', 'Content_Repurposing_Workbook_US_LETTER.pdf'),
                   [pg('One source, eight pieces'), pg('Example 1:'), pg('Short-form video script'), pg('Carousel outline'), pg('Platform adaptation matrix'), pg('Content hook worksheet'), pg('Example 5:'), pg('Educational prompts'), pg('Publishing calendar')],
                   ['16 templates', '100 prompt cards', '20 worked examples', 'Content tracker'],
                   ['Source planning & breakdown', 'Key idea & quote extraction', 'Audience angle mapping', 'Platform adaptation matrix', 'Video script & carousel outline', 'Newsletter & blog outline', 'Social post, hook & CTA worksheets',
                    'Publishing calendar & workflow tracker', 'Performance tracker', '100 prompt cards (10 categories)', '20 worked examples', 'Tracking spreadsheet'],
                   labels={pg('One source, eight pieces'): 'Repurposing map', pg('Example 1:'): 'Worked example', pg('Short-form video script'): 'Video script', pg('Carousel outline'): 'Carousel outline', pg('Platform adaptation matrix'): 'Platform matrix',
                           pg('Content hook worksheet'): 'Hook worksheet', pg('Example 5:'): 'Worked example', pg('Educational prompts'): 'Prompt library', pg('Publishing calendar'): 'Publishing calendar',
                           'use_head': 'One idea. Eight pieces of content.', 'use_sub': 'Plan, create, publish and track — with templates, prompts and worked examples.',
                           'files': [('PDF', 'Workbook — Letter & A4'), ('PDF', '100 prompt cards'), ('DOCX', '16 editable templates'), ('XLSX', 'Content tracker — blank & sample')]},
                   xlsx_mock=xlsx_html(recalc(samp), 'Pieces', max_rows=10, max_cols=11, start_row=4, title='Content_Tracker.xlsx', col_w=[50, 190, 80, 76, 100, 230, 70, 70, 70, 60, 80]),
                   xlsx_slides=[('100 prompt cards', 'Stuck? Draw a card.', '100 original prompts in 10 colour-coded categories — print, cut and shuffle, or use the digital library.', None),
                                ('Content dashboard', 'Know what\'s working', 'Pieces, publishing, views and engagement by platform and format — calculated from your entries.',
                                 xlsx_html(recalc(samp), 'Dashboard', max_rows=23, max_cols=8, start_row=4, title='Content_Tracker.xlsx — Dashboard', col_w=[250, 110, 30, 200, 130, 30, 220, 120]))])
    pv_.xlsx_slides[0] = (pv_.xlsx_slides[0][0], pv_.xlsx_slides[0][1], pv_.xlsx_slides[0][2], cards_preview(cd))
    pv_.build()
    finish(P, 'A content repurposing system: workbook with 16 templates (also as separate Word files), 100 original prompt cards in 10 categories, 20 fully worked examples and a formula-tested content tracking spreadsheet.',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/Content_Repurposing_Workbook_*.pdf` with one source.\n3. Print `PDF/Content_Prompt_Cards_*.pdf`.\n4. Track pieces in `SPREADSHEETS/Content_Tracker_BLANK.xlsx`.', SALES, compat=COMPAT, extra=NOTE)


def cards_preview(cd):
    """HTML mock showing four real prompt cards for the preview slide."""
    sample = [(0, 0), (1, 2), (5, 0), (8, 2)]
    out = []
    for ci, k in sample:
        c = dict(n=ci * 10 + k + 1, cat=CATEGORIES[ci], p=PROMPTS[CATEGORIES[ci]][k], col=CAT_COL[ci])
        out.append(f'<div style="width:300px;height:300px;font-family:Inter">' + card_html(c).replace('class="pc"', 'class="pc" ') + '</div>')
    css = CSS.replace('var(--line)', '#D3E6E4').replace('var(--ink)', '#16242B').replace('var(--muted)', '#5E6E75').replace('var(--head)', 'Fraunces')
    return f'<style>{css}</style><div style="display:grid;grid-template-columns:300px 300px;gap:16px">{"".join(out)}</div>'


if __name__ == '__main__':
    build()
