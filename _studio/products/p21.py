from products.common import *
from products.p21_data import OUTREACH, CONCEPTS
import datetime as dt
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as L
from engine.xl import BOX

T = Theme(head='Bricolage Grotesque', body='Inter', paper='#FFFFFF', ink='#231A24', muted='#6E6370', accent='#D9487D', accent2='#F2A541',
          soft='#FCEEF3', line='#F0DCE4', header='left', cb='round', head_weight=700, radius='12px', head_track='-0.02em', body_size='9.5pt')
P = Product(21, '21_UGC_CREATOR_BUSINESS_STARTER_KIT', 'The UGC Creator Business Starter Kit',
            'Set up, pitch, create, deliver and get paid as a UGC creator — guide, 20 templates, portfolio layouts and a business tracker.', T, '$15', 'Freelancers & Business')

CSS = '''.om{border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:10px;break-inside:avoid}.om .h{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px}
.om h4{font-family:var(--head);font-size:12pt;margin:0}.om .ch{font-size:7pt;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:#fff;background:var(--accent);border-radius:20px;padding:2px 9px}
.om .sit{font-size:8pt;color:var(--muted);font-style:italic;margin-bottom:6px}.om .sub{font-size:8.6pt;margin-bottom:4px}.om .sub b{color:var(--accent)}
.om pre{white-space:pre-wrap;font-family:var(--body);font-size:8.6pt;line-height:1.48;margin:0;background:var(--soft);border-radius:8px;padding:9px 11px}
.raw:has(.cc){display:flex;flex-direction:column;min-height:0;flex:1}
.cc{flex:1;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:10px;display:flex;flex-direction:column}.cc:last-child{margin-bottom:0}
.cc .t{display:flex;justify-content:space-between;align-items:baseline}.cc h4{font-family:var(--head);font-size:13.5pt;margin:0}.cc .no{font-family:var(--head);font-size:20pt;color:var(--accent);font-weight:700}
.cc .chips{margin:3px 0 7px}.cc .chips span{display:inline-block;font-size:7.2pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;background:var(--soft);color:var(--accent);border-radius:20px;padding:2px 9px;margin-right:5px}
.cc .hook{font-family:var(--head);font-size:11.5pt;line-height:1.3;border-left:3px solid var(--accent2);padding-left:10px;margin-bottom:8px}
.cc .g{display:grid;grid-template-columns:1.25fr 1fr;gap:14px;font-size:8.6pt;line-height:1.45;flex:1}.cc ol{margin:0;padding-left:1.25em}.cc .lab{font-size:7pt;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:var(--accent);margin-bottom:3px}
.sb{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;flex:1}.raw:has(.sb){display:flex;flex-direction:column;flex:1;min-height:0}
.sb .fr{border:1px solid var(--line);border-radius:10px;display:flex;flex-direction:column;overflow:hidden}.sb .scr{flex:1.5;background:repeating-linear-gradient(45deg,#fff,#fff 6px,var(--soft) 6px,var(--soft) 12px);border-bottom:1px solid var(--line);position:relative}
.sb .scr span{position:absolute;top:6px;left:8px;font-size:7pt;font-weight:800;color:var(--accent);letter-spacing:.12em}.sb .nt{flex:1;padding:6px 8px;font-size:7pt;color:var(--muted);background:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.24in + 1px);background-position:0 0.22in}
'''
TH = Theme(**{**T.__dict__, 'extra_css': CSS})
NOTE = 'This kit helps you organise and present your UGC services professionally. It does not guarantee brand deals, bookings or earnings — results depend on your work, niche, outreach and market.'
LEGAL = 'General information only, not legal or tax advice. Laws and platform rules differ by country; consider professional advice for contracts and tax.'


def esc_br(s):
    return esc(s)


def outreach_card(i, o):
    title, ch, sit, subj, body = o
    html = (f'<div class="om"><div class="h"><h4>{i + 1:02d}. {esc(title)}</h4><span class="ch">{esc(ch)}</span></div><div class="sit">When: {esc(sit)}</div>'
            + (f'<div class="sub"><b>Subject:</b> {esc(subj)}</div>' if subj else '') + f'<pre>{esc(body)}</pre></div>')
    return Raw(html, docx_text=lambda w: (w.para(f'{i + 1:02d}. {title} ({ch})', bold=True), w.para('When: ' + sit, italic=True), w.para('Subject: ' + subj) if subj else None, [w.para(x) for x in body.split('\n')]))


def concept_card(i, c):
    title, prod, fmt, length, hook, shots, script, cta = c
    return (f'<div class="cc"><div class="t"><h4>{esc(title)}</h4><span class="no">{i + 1:02d}</span></div><div class="chips"><span>{esc(prod)}</span><span>{esc(fmt)}</span><span>{esc(length)}</span></div>'
            f'<div class="hook">{esc(hook)}</div><div class="g"><div><div class="lab">Shot list</div><ol>{"".join(f"<li>{esc(s)}</li>" for s in shots)}</ol></div>'
            f'<div><div class="lab">Script notes</div>{esc(script)}<div class="lab" style="margin-top:8px">Call to action</div>{esc(cta)}</div></div></div>')


def concept_docx(c):
    title, prod, fmt, length, hook, shots, script, cta = c
    return lambda w: (w.para(f'{title} — {prod} · {fmt} · {length}', bold=True), w.para('Hook: ' + hook), [w.para(f'   {n + 1}. {s}') for n, s in enumerate(shots)], w.para('Script notes: ' + script), w.para('CTA: ' + cta))


def storyboard(n=6):
    html = '<div class="sb">' + ''.join(f'<div class="fr"><div class="scr"><span>FRAME {k + 1}</span></div><div class="nt">Action / voiceover / text</div></div>' for k in range(n)) + '</div>'
    return Raw(html, fill=True, docx_text=lambda w: w.table(['Frame', 'Shot (sketch/describe)', 'Action / voiceover / on-screen text'], [[str(k + 1), '', ''] for k in range(n)]))


def guide():
    d = Doc(P.info, 'UGC Creator Business Guide', TH, short='UGC Business Guide')
    d.cover('The UGC Creator *Business* Guide', 'Set up, pitch, create, deliver and get paid — with 20 templates, sample outreach messages and video concepts.', photo='ugc1', style='split', kicker='The UGC Creator Business Starter Kit', badge='20 templates')
    d.page('How to use this kit', [
        Lead('User-generated content (UGC) creators make authentic-looking photos and videos that brands use on their own channels and in ads. This kit gives you a professional system for every stage of that work.'),
        Table([('Stage', 1.3), ('What is inside', 3.6), ('Templates', 1.1)], rows=0, rowh='0.46in', first_col_bold=True,
              data=[['1. Set up', 'Business introduction guide, creator profile, portfolio structure and case studies', '01–04'], ['2. Find brands', 'Brand research, prospect tracker, outreach and follow-up templates', '05–08'],
                    ['3. Create', 'Brief questionnaire, concept planning, shot list, scripts, storyboard', '09–13'], ['4. Deliver & get paid', 'Delivery checklist, revisions, usage rights, collaboration and payment tracking, feedback, portfolio updates', '14–20'],
                    ['Swipe files', '20 sample outreach messages and 15 UGC video concepts', '—'], ['Spreadsheet', 'Prospects, collaborations, revisions, invoices, payments and dashboard', 'XLSX']]),
        Callout(NOTE, 'Honest note'),
        Box('My UGC business at a glance', [Fields(['Creator / business name', 'Main niche', 'Services', 'Goal for the next 90 days'], cols=2)], tone='soft'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, stage, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {stage}')
            d.pages[-1].tid = n[0]

    d.divider('Set Up', 'Understand UGC, define your offer and build a portfolio.', photo='ugc2')
    tp('UGC business introduction guide', [
        Lead('UGC is content that looks and feels like it was made by a real customer — because it is made by a real person, not a studio. Brands use it on product pages, social media and in paid ads.'),
        Cols([Box('UGC creator', [Checklist(['Creates content for the brand to post', 'Audience size usually doesn\'t matter', 'Paid for content creation (and usage)', 'Focus: clear, natural, useful videos'], compact=True)])],
             [Box('Influencer', [Checklist(['Posts content on their own channels', 'Audience size and engagement matter', 'Paid for reach and promotion', 'Focus: building and serving an audience'], compact=True)])]),
        Table([('Service', 1.6), ('What brands receive', 4.4)], rows=0, rowh='0.38in', first_col_bold=True, title='Services you can offer',
              data=[['Product demos', 'Short videos showing how a product works'], ['Unboxings', 'First-impression and packaging videos'], ['Testimonial-style videos', 'Talking-head videos sharing your honest experience'],
                    ['Tutorials / how-to', 'Step-by-step product use'], ['Voiceovers', 'Your voice over brand or stock footage'], ['Photos', 'Lifestyle and product photography'], ['Raw footage', 'Unedited clips for the brand\'s own editors'], ['Hooks / variations', 'Alternative openings for ad testing']]),
    ], 'Set up', more=[
        ('UGC business introduction — what brands look for', [
            Table([('Brands look for', 1.8), ('How to show it', 4.2)], rows=0, rowh='0.5in', first_col_bold=True,
                  data=[['Clear, well-lit video', 'Natural light or a simple light, steady phone, clean background'], ['Good audio', 'Quiet room, phone close or a basic microphone'], ['A strong hook', 'Grab attention in the first 1–3 seconds'],
                        ['Authenticity', 'Speak naturally; real settings; honest reactions'], ['Following the brief', 'Read carefully, ask questions, confirm key messages'], ['Reliability', 'Clear communication and on-time delivery'], ['Professionalism', 'Agreements, invoices and organised files']]),
            Table([('Equipment', 1.6), ('Starter option', 2.2), ('Nice to have later', 2.2)], rows=0, rowh='0.4in', first_col_bold=True, title='Equipment basics',
                  data=[['Camera', 'Your smartphone (rear camera)', 'Newer phone or mirrorless camera'], ['Light', 'Window light', 'Ring light or soft box'], ['Sound', 'Quiet room, phone close', 'Clip-on or wireless mic'], ['Stability', 'Books / shelf', 'Tripod with phone mount'], ['Editing', 'Free phone editing apps', 'Desktop editor']]),
        ]),
        ('UGC business introduction — business basics', [
            Table([('Area', 1.4), ('What to set up', 3.2), ('Done', 0.5)], rows=0, rowh='0.48in', first_col_bold=True, check_cols={2},
                  data=[['Business name', 'Your name or a simple brand name; check it is not taken', ''], ['Email', 'A dedicated, professional address', ''], ['Portfolio', 'A simple page or PDF with your best 6–12 videos', ''],
                        ['Agreement', 'A written agreement for every paid project', ''], ['Invoicing', 'Invoice template, numbering and payment terms', ''], ['Payments', 'A way to receive payments (bank transfer, payment platform)', ''],
                        ['Records', 'Track income and expenses (use the spreadsheet)', ''], ['Tax', 'Check how self-employment income is taxed where you live', ''], ['Disclosure', 'Learn the advertising disclosure rules for your country if you post brand content yourself', '']]),
            Callout(LEGAL, 'Important'),
            Box('Setting your prices — questions to answer', [Fields(['Hours per video (brief, filming, editing, admin)', 'Value of your hour', 'Extra for paid ad usage?', 'Extra for exclusivity or raw footage?', 'Package options (e.g. 1, 3, 5 videos)', 'Minimum project fee'], cols=2)], tone='soft'),
        ]),
        ('UGC business introduction — realistic expectations', [
            Prose('Building a UGC business usually takes consistent effort: improving your portfolio, sending outreach regularly and learning from every project. There is no guaranteed number of pitches that leads to a booking.'),
            Table([('Focus', 1.4), ('Weekly habit', 3.2), ('My target', 1.2)], rows=0, rowh='0.52in', first_col_bold=True,
                  data=[['Skills', 'Film one practice video or new hook style', ''], ['Portfolio', 'Add or replace one piece; refresh the best 3', ''], ['Research', 'Add new brands to your prospect tracker', ''], ['Outreach', 'Send personalised pitches and follow-ups', ''], ['Admin', 'Update the tracker, invoices and files', ''], ['Learning', 'Review one ad or creator video you admire — what makes it work?', '']]),
            Lines(5, 'My plan for the next 30 days', fill=True)]),
    ])
    tp('Creator profile worksheet', [
        Fields(['Name / creator name', 'Location / time zone', 'Niche(s)', 'Languages', 'Age range shown (optional)', 'Content style (e.g. calm, energetic, funny)'], cols=2),
        Cols([Box('Products I use and love', [Lines(5)])], [Box('Settings I can film in', [Lines(5)])]),
        Cols([Box('My strengths on camera', [Lines(4)])], [Box('Skills to improve', [Lines(4)])]),
        Box('My one-line pitch: "I create … for … brands who want …"', [Lines(2)], tone='soft'),
    ], 'Set up')
    tp('Portfolio structure guide', [
        Prose('Your portfolio is your shop window. Keep it simple, fast to load and focused on the type of work you want more of.'),
        Table([('Section', 1.4), ('What to include', 3.0), ('My notes', 1.6)], rows=0, rowh='0.58in', first_col_bold=True,
              data=[['1. Intro', 'Name, niche, one-line pitch, friendly photo', ''], ['2. Featured videos', 'Best 3–6 videos, each labelled with type (demo, unboxing…)', ''], ['3. By category', 'Group videos by niche or format', ''],
                    ['4. Case studies', '1–3 short project stories (template 04)', ''], ['5. Services', 'What you offer; packages or "rates on request"', ''], ['6. Feedback', 'Client quotes — only real, with permission', ''], ['7. Contact', 'Email, booking link, response time', '']]),
        Checklist(['Mix of formats', 'Vertical videos for social', 'Clear audio in every piece', 'No content you do not have rights to share', 'Mock-up / spec work labelled as such'], title='Portfolio quality check', cols=2),
    ], 'Set up')
    tp('Portfolio case study templates', [
        Prose('Use one case study per project — or per spec piece if you are just starting (label it as a sample project).'),
        Fields(['Project / brand (or "Sample project")', 'Product type', 'Deliverables', 'Platforms'], cols=2),
        Table([('Part', 1.3), ('Write it here', 4.7)], rows=0, rowh='0.82in', first_col_bold=True, data=[['The goal', ''], ['The brief', ''], ['My approach / concept', ''], ['What I delivered', ''], ['Feedback (with permission)', ''], ['What I learned', '']]),
    ], 'Set up', more=[('Portfolio case study — short format', [
        Prose('A shorter version for portfolio pages, PDFs and pitch emails.'),
        Box('Case study 1', [Fields(['Project', 'Format'], cols=2), Lines(4, 'Goal → approach → result (in your own words; only real outcomes)')]),
        Box('Case study 2', [Fields(['Project', 'Format'], cols=2), Lines(4, 'Goal → approach → result')]),
        Box('Case study 3', [Fields(['Project', 'Format'], cols=2), Lines(4, 'Goal → approach → result')])])])
    d.divider('Find Brands', 'Research, prospect and pitch — then follow up.', photo='ugc5')
    tp('Brand research worksheet', [
        Fields(['Brand', 'Website', 'Product(s) to feature', 'Niche'], cols=2),
        Table([('Question', 2.4), ('Notes', 3.6)], rows=0, rowh='0.56in', first_col_bold=True,
              data=[[q, ''] for q in ['Who is their customer?', 'What platforms are they active on?', 'Do they use creator content already?', 'What style is their content (tone, pace, look)?', 'What problems does the product solve?', 'What do customers praise in reviews?',
                                      'What questions do customers ask?', 'Who should I contact (role / name)?', 'Best way to reach them', 'My video idea for them']]),
    ], 'Find brands')
    tp('Brand prospect tracker', [
        Table([('Brand', 1.2), ('Contact', 1.0), ('Channel', 0.7), ('Sent', 0.6), ('Follow-up 1', 0.7), ('Follow-up 2', 0.7), ('Status', 0.8), ('Notes', 0.9)], rows=18, fill=True),
        Callout('Status ideas: to contact · contacted · replied · negotiating · booked · not now · declined. The spreadsheet calculates follow-up dates for you.', 'Tip'),
    ], 'Find brands')
    tp('Outreach email templates', [
        Prose('A good pitch is short, specific and about the brand — not about you. Use this structure, then see the 20 sample messages in the swipe file.'),
        Table([('Part', 1.3), ('Purpose', 2.2), ('My version', 2.5)], rows=0, rowh='0.72in', first_col_bold=True,
              data=[['Subject line', 'Specific, curiosity-sparking, no clickbait', ''], ['Personal opening', 'Show you know the brand / product', ''], ['Who you are', 'One sentence: what you create and for whom', ''], ['The idea', 'A specific video concept for their product', ''],
                    ['Proof', 'Portfolio link; 1–2 most relevant samples', ''], ['Simple ask', 'One easy next step (a chat, sending scripts)', ''], ['Sign-off', 'Name, link, contact', '']]),
    ], 'Find brands')
    tp('Follow-up message templates', [
        Table([('Follow-up', 1.1), ('Timing', 0.8), ('Purpose', 1.6), ('My message', 2.5)], rows=0, rowh='1.0in', first_col_bold=True,
              data=[['1. Nudge', '3–5 days', 'Bring your email back to the top', ''], ['2. Add value', '7–10 days', 'Share a concept or useful idea', ''], ['3. Close the loop', '14+ days', 'Polite final note; leave the door open', ''], ['Re-engage', '2–6 months', 'New season, product or idea', '']]),
        Callout('Keep follow-ups friendly and brief. Stop after three if there is no reply, and always respect a "no".', 'Etiquette'),
    ], 'Find brands')
    d.divider('Create', 'From brief to concept, script, shots and storyboard.', photo='ugc3')
    tp('Campaign brief questionnaire', [
        Prose('Send these questions to the brand (or use them on a kickoff call) so you understand exactly what is needed.'),
        Table([('Question', 2.6), ('Brand\'s answer', 3.4)], rows=0, rowh='0.48in', first_col_bold=True,
              data=[[q, ''] for q in ['What is the goal of this content?', 'Who is the target customer?', 'Which product(s) and key features?', 'Key messages that must be included', 'Anything to avoid (words, claims, competitors)?', 'Platforms and placements',
                                      'Number of videos, length and format (vertical/horizontal)', 'Hooks / variations needed?', 'Music, captions and text overlays?', 'Usage: organic, paid, whitelisting? Duration?', 'Deadline for drafts and finals', 'Who approves and how many revision rounds?', 'Examples of content they like']]),
    ], 'Create')
    tp('Creative concept planning worksheet', [
        Fields(['Brand / product', 'Video length', 'Platform', 'Format'], cols=2),
        Table([('Concept', 0.9), ('Hook', 1.6), ('Idea in one sentence', 2.0), ('Setting', 0.8), ('Fit to brief 1–5', 0.7)], rows=0, rowh='0.9in', first_col_bold=True, data=[['A', '', '', '', ''], ['B', '', '', '', ''], ['C', '', '', '', '']]),
        Box('Chosen concept & why', [Lines(4)], tone='soft'),
        Cols([Box('Props & materials', [Lines(4)])], [Box('Key messages to include', [Lines(4)])]),
    ], 'Create')
    tp('Video shot list', [
        Fields(['Project', 'Shoot date', 'Location', 'Lighting'], cols=2),
        Table([('#', 0.3), ('Shot description', 2.2), ('Angle', 0.8), ('Framing', 0.8), ('Audio / VO', 1.0), ('Done', 0.5)], rows=0, rowh='0.46in', check_cols={5}, data=[[str(i), '', '', '', '', ''] for i in range(1, 15)]),
        Callout('Film extra B-roll: hands using the product, close-ups of texture and details, and a clean product shot. Editors love options.', 'Tip'),
    ], 'Create')
    tp('Script writing templates', [
        Table([('Structure', 1.3), ('Hook (0–3s)', 1.5), ('Middle', 1.7), ('CTA', 1.5)], rows=0, rowh='0.6in', first_col_bold=True, title='Three proven structures',
              data=[['Problem → solution', 'Name a relatable problem', 'Show the product solving it', 'Invite them to try it'], ['Listicle', '"3 reasons / ways…"', 'One point per beat', 'Ask which they like'], ['Testimonial', '"I\'ve used this for…"', 'What you like and who it suits', 'Honest recommendation']]),
        Fields(['Project', 'Structure chosen', 'Length'], cols=3),
        Table([('Beat', 0.8), ('Time', 0.6), ('Script / voiceover', 2.8), ('Visual', 1.8)], rows=0, rowh='0.62in', first_col_bold=True, data=[['Hook', '', '', ''], ['Beat 1', '', '', ''], ['Beat 2', '', '', ''], ['Beat 3', '', '', ''], ['CTA', '', '', '']]),
    ], 'Create', more=[('Script writing — hook variations', [
        Prose('Brands often want 2–5 different hooks for the same video so they can test which works best in ads.'),
        Table([('#', 0.3), ('Hook (first 1–3 seconds)', 3.2), ('Type', 1.0), ('Visual', 1.5)], rows=0, rowh='0.55in', data=[[str(i), '', '', ''] for i in range(1, 9)]),
        Callout('Types: question · bold statement · problem · POV · result · curiosity · "stop scrolling if…"', 'Hook types'), Lines(4, 'Notes', fill=True)])])
    tp('Product demonstration storyboard', [Fields(['Project', 'Product', 'Length', 'Format'], cols=4), storyboard(6)], 'Create')
    d.divider('Deliver & Get Paid', 'Deliver professionally, protect your work and track every payment.', photo='ugc6')
    tp('Content delivery checklist', [
        Cols([Checklist(['Brief requirements all covered', 'Key messages included', 'Nothing on the "avoid" list', 'Product shown clearly and correctly', 'Good light and focus throughout', 'Clean, clear audio', 'Correct length and aspect ratio'], title='Content')],
             [Checklist(['Captions / text spelled correctly', 'Music licensed or removed (as agreed)', 'File names clear (Brand_Concept_V1)', 'Correct resolution and format', 'Raw footage folder (if agreed)', 'Hook variations labelled', 'Download link tested'], title='Files')]),
        Checklist(['Delivery email sent with file list', 'Revision deadline stated', 'Invoice prepared or sent', 'Tracker updated'], title='Communication', cols=2),
        Lines(4, 'Notes', fill=True),
    ], 'Deliver')
    tp('Revision tracking form', [
        Fields(['Project', 'Revisions included', 'Brand contact', 'Draft sent'], cols=2),
        Table([('Round', 0.6), ('Date received', 0.9), ('Requested change', 2.4), ('Within scope?', 0.8), ('Completed', 0.8), ('Done', 0.5)], rows=0, rowh='0.62in', check_cols={5}, data=[['1', '', '', '', '', ''], ['', '', '', '', '', ''], ['2', '', '', '', '', ''], ['', '', '', '', '', ''], ['3', '', '', '', '', ''], ['', '', '', '', '', ''], ['Extra', '', '', '', '', ''], ['', '', '', '', '', '']]),
        Callout('Agree how many revision rounds are included before you start. Requests outside the original brief (new concept, reshoot) can be quoted separately.', 'Tip'),
    ], 'Deliver')
    tp('Usage rights discussion checklist', [
        Prose('Usage rights describe how, where and for how long a brand may use your content. Agree them in writing before you start.'),
        Table([('Topic', 1.5), ('Questions to agree', 3.0), ('Agreed', 1.5)], rows=0, rowh='0.55in', first_col_bold=True,
              data=[['Organic use', 'Can they post it on their own social channels and website?', ''], ['Paid ads', 'Can they use it in paid advertising? On which platforms?', ''], ['Whitelisting / allowlisting', 'Will ads run through your account or handle?', ''],
                    ['Duration', 'How long can they use it (e.g. 3, 6, 12 months, or perpetual)?', ''], ['Territory', 'Which countries or regions?', ''], ['Exclusivity', 'Can you work with competitors? For how long?', ''],
                    ['Raw footage', 'Do they receive unedited clips? Can they re-edit?', ''], ['Edits & derivatives', 'Can they cut, combine or add text to your video?', ''], ['Credit', 'Will you be credited / tagged?', ''], ['Your portfolio', 'Can you show the work in your portfolio? When?', '']]),
        Callout(LEGAL, 'Important'),
    ], 'Deliver')
    tp('Collaboration tracking sheet', [
        Table([('Brand', 1.0), ('Deliverables', 1.1), ('Fee', 0.6), ('Usage', 0.8), ('Draft due', 0.7), ('Final due', 0.7), ('Status', 0.7), ('Paid', 0.5)], rows=16, fill=True, check_cols={7}),
        Callout('The spreadsheet version flags overdue deliveries, revisions over the limit and usage periods ending soon.', 'Tip'),
    ], 'Deliver')
    tp('Invoice and payment tracker', [
        Table([('Invoice #', 0.8), ('Brand', 1.1), ('Issued', 0.7), ('Due', 0.7), ('Amount', 0.7), ('Paid', 0.7), ('Paid date', 0.7), ('Balance', 0.7)], rows=16, fill=True),
    ], 'Deliver', more=[('Invoice template', [
        Cols([Fields(['Your name / business', 'Address', 'Email', 'Tax / business number (if any)'], cols=1)], [Fields(['Invoice number', 'Invoice date', 'Due date', 'Bill to'], cols=1)]),
        Table([('Description', 3.2), ('Qty', 0.6), ('Rate', 1.0), ('Amount', 1.2)], rows=7, rowh='0.42in'),
        Cols([Fields(['Payment details', 'Payment terms'], cols=1)], [Fields(['Subtotal', 'Tax (if applicable)', 'Total due'], cols=1)]),
        Lines(2, 'Thank-you note', fill=True)])])
    tp('Client feedback form', [
        Prose('Thank you for working with me! Your feedback helps me improve. (1 = not at all, 5 = very much)'),
        Table([('Question', 3.6), ('1', 0.4), ('2', 0.4), ('3', 0.4), ('4', 0.4), ('5', 0.4)], rows=0, rowh='0.42in', check_cols={1, 2, 3, 4, 5},
              data=[[q, '', '', '', '', ''] for q in ['The content matched the brief', 'Communication was clear and timely', 'Delivery was on time', 'Revisions were handled well', 'The content quality met expectations', 'I would work together again']]),
        Table([('Question', 2.4), ('Answer', 3.6)], rows=0, rowh='0.62in', first_col_bold=True, data=[[q, ''] for q in ['What did you like most?', 'What could be improved?', 'How did the content perform (if you can share)?', 'May I quote your feedback in my portfolio? (yes / no)']]),
    ], 'Deliver')
    tp('Portfolio update checklist', [
        Cols([Checklist(['Add new approved videos (once allowed)', 'Replace weaker pieces', 'Update featured top 3', 'Add a case study', 'Add new client feedback (with permission)', 'Check every link works'], title='Every month')],
             [Checklist(['Review niches — still the right focus?', 'Update services & packages', 'Refresh profile photo and bio', 'Check video formats & sizes', 'Remove expired-usage or confidential work', 'Ask a friend for honest feedback'], title='Every quarter')]),
        Table([('Date', 0.8), ('Change made', 3.2), ('Why', 2.0)], rows=8, rowh='0.42in', title='Update log'),
    ], 'Deliver')
    d.divider('Swipe Files', '20 sample outreach messages and 15 UGC video concepts.', photo='ugc4')
    d.page('20 sample outreach messages', [
        Prose('Original templates for common situations. Replace everything in [brackets], personalise every message, and keep it honest.'),
        Table([('#', 0.3), ('Message', 2.3), ('Channel', 0.7), ('Use when', 2.7)], rows=0, rowh='minmax(0.3in,auto)', data=[[str(i + 1), o[0], o[1], o[2]] for i, o in enumerate(OUTREACH)]),
    ], kicker='Swipe file')
    order = list(range(20))
    pages, cur, size = [], [], 0
    for i in order:
        o = OUTREACH[i]
        s = len(o[4]) + 140
        if cur and size + s > 1150:
            pages.append(cur); cur, size = [], 0
        cur.append(i); size += s
    pages.append(cur)
    for grp in pages:
        d.page(f'Outreach messages {grp[0] + 1}–{grp[-1] + 1}' if len(grp) > 1 else f'Outreach message {grp[0] + 1}', [outreach_card(i, OUTREACH[i]) for i in grp], kicker='Swipe file')
    d.page('15 UGC video concepts', [
        Prose('Original concept outlines you can adapt for almost any product. Each includes a hook, a five-shot list, script notes and a call to action. Always follow the brand\'s brief and only describe results you have genuinely seen.'),
        Table([('#', 0.3), ('Concept', 1.8), ('Product type', 1.6), ('Format', 1.3), ('Length', 0.7)], rows=0, rowh='0.36in', data=[[str(i + 1), c[0], c[1], c[2], c[3]] for i, c in enumerate(CONCEPTS)]),
    ], kicker='Swipe file')
    for k in range(0, 15, 2):
        idx = [k] + ([k + 1] if k + 1 < 15 else [])
        html = ''.join(concept_card(i, CONCEPTS[i]) for i in idx)
        blocks = [Raw(html, fill=True, docx_text=lambda w, idx=idx: [concept_docx(CONCEPTS[i])(w) for i in idx])]
        if len(idx) == 1:
            blocks = [Raw(html, docx_text=lambda w, idx=idx: [concept_docx(CONCEPTS[i])(w) for i in idx]), Box('My concept idea', [Lines(9)], tone='soft')]
        d.page(f'Video concepts {idx[0] + 1}–{idx[-1] + 1}' if len(idx) > 1 else f'Video concept {idx[0] + 1}', blocks, kicker='Swipe file')
    return d


PL_CSS = '''.pl{flex:1;display:flex;flex-direction:column;gap:12px;min-height:0}.raw:has(.pl){display:flex;flex-direction:column;flex:1;min-height:0}
.u-ph{background:repeating-linear-gradient(45deg,#fff,#fff 7px,var(--soft) 7px,var(--soft) 14px);border:1.5px dashed var(--accent);border-radius:12px;display:flex;align-items:center;justify-content:center;color:var(--accent);font-size:8pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;text-align:center;padding:8px}
.pl .u-big{font-family:var(--head);font-size:30pt;line-height:1.05;font-weight:700}.pl .u-sm{font-size:7.5pt;letter-spacing:.18em;text-transform:uppercase;font-weight:800;color:var(--accent)}
.pl .u-ln{border-bottom:1px solid var(--line);height:0.3in}.pl .u-row{display:grid;gap:12px}.pl .u-card{border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.pl .u-card h5{margin:0 0 6px;font-size:8pt;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}'''


def lines(n):
    return ''.join('<div class="u-ln"></div>' for _ in range(n))


def portfolio():
    th = Theme(**{**T.__dict__, 'extra_css': CSS + PL_CSS})
    d = Doc(P.info, 'UGC Portfolio Layouts', th, short='Portfolio Layouts')
    d.cover('UGC *Portfolio* Layouts', 'Eight ready-to-fill portfolio and media-kit page layouts. Replace each striped frame with your own photo or video thumbnail.', photo='ugc2', style='frame', kicker='The UGC Creator Business Starter Kit')
    d.page('How to use these layouts', [
        Steps([('Choose your pages', 'Most creators use: intro, featured work, services and contact. Add case studies and feedback as you grow.'), ('Edit', 'Open the Word version (EDITABLE_FILES) and replace the text in [brackets].'),
               ('Add your images', 'Replace each striped frame with your own photo or a screenshot/thumbnail from your videos — only content you have the right to share.'), ('Export', 'Save as PDF to email, or recreate the layout on your website or link-in-bio page.')]),
        Table([('Layout', 1.8), ('Use it for', 4.2)], rows=0, rowh='0.36in', first_col_bold=True,
              data=[['1. Intro / cover', 'Who you are and what you create'], ['2. Featured work', 'Your best 6 videos'], ['3. Services', 'What brands can book'], ['4. Case study (full)', 'One project in detail'], ['5. Case studies (short)', 'Three projects at a glance'],
                    ['6. Feedback', 'Real client quotes with permission'], ['7. Process', 'How working with you works'], ['8. Contact', 'How to book you']]),
        Callout('Do not show work you are not allowed to share, and label sample (spec) projects clearly. Only include real feedback, with permission.', 'Honesty'),
    ], kicker='Layouts')

    def lay(title, html, docx_lines):
        d.page(title, [Raw(f'<div class="pl">{html}</div>', fill=True, docx_text=lambda w: [w.para(x) for x in docx_lines])], kicker='Portfolio layout')
    lay('Layout 1 — Intro', '<div class="u-row" style="grid-template-columns:1fr 1.2fr;flex:1"><div class="u-ph">Your photo</div><div style="display:flex;flex-direction:column;justify-content:center;gap:10px">'
        '<div class="u-sm">UGC Creator · [Niche]</div><div class="u-big">[Your Name]</div><div style="font-size:11pt;line-height:1.5">I create [type of content] for [type of] brands who want [result]. Based in [location], filming in [settings].</div>'
        '<div class="u-card"><h5>I create</h5>' + lines(3) + '</div><div class="u-card"><h5>Brands I love working with</h5>' + lines(2) + '</div></div></div>',
        ['[Your photo]', 'UGC Creator · [Niche]', '[Your Name]', 'I create [type of content] for [type of] brands who want [result].', 'I create: ____', 'Brands I love working with: ____'])
    lay('Layout 2 — Featured work', '<div class="u-sm">Featured work</div><div class="u-big" style="font-size:22pt">Recent videos</div><div class="u-row" style="grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;flex:1">'
        + ''.join(f'<div style="display:flex;flex-direction:column;gap:5px"><div class="u-ph" style="flex:1">Video {k + 1} thumbnail</div><div style="font-size:8pt"><b>[Format]</b> · [Product type] · [length]</div></div>' for k in range(6)) + '</div>',
        ['Featured work — Recent videos'] + [f'Video {k + 1}: [thumbnail] [Format] · [Product type] · [length] · [link]' for k in range(6)])
    lay('Layout 3 — Services', '<div class="u-sm">Services</div><div class="u-big" style="font-size:22pt">What you can book</div><div class="u-row" style="grid-template-columns:1fr 1fr 1fr;flex:1">'
        + ''.join(f'<div class="u-card" style="display:flex;flex-direction:column"><h5>{n}</h5><div style="font-family:var(--head);font-size:14pt;margin-bottom:6px">[Package name]</div>{lines(6)}<div style="margin-top:auto;font-weight:700">[Your price or "on request"]</div></div>' for n in ('Starter', 'Standard', 'Bundle'))
        + '</div><div class="u-card"><h5>Add-ons</h5>' + lines(3) + '</div>',
        ['Services — What you can book', 'Starter: [Package name] — [deliverables] — [price]', 'Standard: [Package name] — [deliverables] — [price]', 'Bundle: [Package name] — [deliverables] — [price]', 'Add-ons: ____'])
    lay('Layout 4 — Case study', '<div class="u-sm">Case study</div><div class="u-big" style="font-size:22pt">[Project name or "Sample project"]</div><div class="u-row" style="grid-template-columns:1fr 1.3fr;flex:1"><div class="u-ph">Video thumbnail</div>'
        '<div style="display:flex;flex-direction:column;gap:10px">' + ''.join(f'<div class="u-card"><h5>{h}</h5>{lines(2)}</div>' for h in ('The goal', 'The brief', 'My approach', 'What I delivered', 'Feedback (with permission)')) + '</div></div>',
        ['Case study — [Project name]', '[Video thumbnail]', 'The goal: ____', 'The brief: ____', 'My approach: ____', 'What I delivered: ____', 'Feedback (with permission): ____'])
    lay('Layout 5 — Case studies at a glance', '<div class="u-sm">Projects</div><div class="u-big" style="font-size:22pt">Case studies</div>'
        + ''.join(f'<div class="u-row" style="grid-template-columns:1.6in 1fr;flex:1"><div class="u-ph">Thumbnail {k + 1}</div><div class="u-card"><h5>[Project {k + 1}] · [Format]</h5>{lines(3)}</div></div>' for k in range(3)),
        [f'Project {k + 1}: [thumbnail] [Format] — goal, approach, result' for k in range(3)])
    lay('Layout 6 — Client feedback', '<div class="u-sm">Kind words</div><div class="u-big" style="font-size:22pt">Client feedback</div><div style="font-size:8.5pt;color:var(--muted)">Only real feedback, shared with permission.</div><div class="u-row" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;flex:1">'
        + ''.join(f'<div class="u-card" style="display:flex;flex-direction:column"><div style="font-family:var(--head);font-size:30pt;color:var(--accent);line-height:.8">“</div>{lines(4)}<div style="margin-top:auto;font-size:8pt"><b>[Name]</b>, [Role], [Brand]</div></div>' for _ in range(4)) + '</div>',
        ['Client feedback (real, with permission)'] + ['"____" — [Name], [Role], [Brand]'] * 4)
    lay('Layout 7 — How it works', '<div class="u-sm">Process</div><div class="u-big" style="font-size:22pt">How working with me works</div>'
        + ''.join(f'<div class="u-row" style="grid-template-columns:0.6in 1fr;flex:1;align-items:center"><div style="font-family:var(--head);font-size:30pt;color:var(--accent);font-weight:700">{k + 1}</div><div class="u-card"><h5>{h}</h5>{lines(2)}</div></div>' for k, h in enumerate(['Brief & questions', 'Concept & script', 'Filming & editing', 'Review & revisions', 'Final delivery'])),
        ['How working with me works'] + [f'{k + 1}. {h}: ____' for k, h in enumerate(['Brief & questions', 'Concept & script', 'Filming & editing', 'Review & revisions', 'Final delivery'])])
    lay('Layout 8 — Contact', '<div class="u-row" style="grid-template-columns:1.2fr 1fr;flex:1"><div style="display:flex;flex-direction:column;justify-content:center;gap:12px"><div class="u-sm">Let\'s work together</div><div class="u-big">[Your Name]</div>'
        + ''.join(f'<div class="u-card"><h5>{h}</h5>{lines(1)}</div>' for h in ('Email', 'Portfolio / website', 'Booking link', 'Typical turnaround', 'Response time')) + '</div><div class="u-ph">Your photo</div></div>',
        ["Let's work together — [Your Name]", 'Email: ____', 'Portfolio / website: ____', 'Booking link: ____', 'Typical turnaround: ____', 'Response time: ____'])
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
P_STAT = ['To contact', 'Contacted', 'Replied', 'Negotiating', 'Booked', 'Not now', 'Declined']
REPLIED = ['Replied', 'Negotiating', 'Booked', 'Not now', 'Declined']
C_STAT = ['Brief', 'Filming', 'Editing', 'Draft sent', 'Revisions', 'Approved', 'Delivered', 'Cancelled']
USAGE = ['Organic only', 'Paid ads', 'Whitelisting', 'Raw footage', 'Perpetual']
FOLLOW = 5
PROSPECTS = [('Willowmere Candles', 'Home fragrance', 'Marketing manager', 'Email', D(-30), D(-18), 2, 'Booked'), ('Peakline Bottles', 'Outdoor', 'Social lead', 'DM', D(-20), D(-14), 1, 'Negotiating'),
             ('Cosy Paws Beds', 'Pets', 'Founder', 'Email', D(-12), D(-12), 0, 'Contacted'), ('Glowroot Skincare', 'Skincare', 'Brand manager', 'LinkedIn', D(-9), D(-3), 1, 'Contacted'),
             ('Tidynest Storage', 'Home', 'Marketing', 'Email', D(-40), D(-26), 2, 'Booked'), ('Brewbird Coffee', 'Food & drink', 'Social media', 'DM', D(-25), D(-25), 0, 'Declined'),
             ('Fernleaf Tea Co.', 'Food & drink', 'Founder', 'Email', D(-15), D(-8), 1, 'Replied'), ('Lumo Desk Lamps', 'Tech', 'Growth', 'Email', D(-6), D(-6), 0, 'Contacted'),
             ('Harbour Linen', 'Home', 'Marketing', 'Email', D(-50), D(-36), 2, 'Booked'), ('Sproutling Toys', 'Kids', 'Founder', 'DM', D(-18), D(-4), 2, 'Not now'),
             ('Kitecraft Bags', 'Accessories', '', 'Email', None, None, 0, 'To contact'), ('Bloomwell Plants', 'Home & garden', '', 'DM', None, None, 0, 'To contact')]
COLLABS = [('C001', 'Harbour Linen', 'Spring bedding', 3, 450, 'Paid ads', 6, D(-45), D(-38), D(-33), 2, 'Delivered', D(-33)),
           ('C002', 'Tidynest Storage', 'Entryway makeover', 2, 300, 'Organic only', 12, D(-28), D(-20), D(-15), 2, 'Delivered', D(-16)),
           ('C003', 'Willowmere Candles', 'Gift guide', 3, 420, 'Whitelisting', 3, D(-14), D(-5), D(-2), 2, 'Revisions', None),
           ('C004', 'Peakline Bottles', 'Trail day-in-life', 2, 380, 'Paid ads', 6, D(-3), D(4), D(9), 1, 'Filming', None),
           ('C005', 'Harbour Linen', 'Summer hooks pack', 5, 250, 'Paid ads', 3, D(-85), D(-80), D(-77), 1, 'Delivered', D(-75))]
REVS = [(D(-36), 'C001', 1, 'Shorter hook on video 2', 'Done', D(-35)), (D(-18), 'C002', 1, 'Swap music track', 'Done', D(-17)), (D(-4), 'C003', 1, 'Add product name on screen', 'Done', D(-3)),
        (D(-2), 'C003', 2, 'Brighter colour grade', 'Done', D(-1)), (D(-1), 'C003', 3, 'New ending line', 'In progress', None)]
INVS = [('INV-001', 'C005', D(-75), 14, 250), ('INV-002', 'C001', D(-33), 14, 450), ('INV-003', 'C002', D(-16), 14, 300), ('INV-004', 'C003', D(-10), 14, 210)]
PAYS = [(D(-68), 'INV-001', 250, 'Bank transfer'), (D(-25), 'INV-002', 450, 'Bank transfer'), (D(-5), 'INV-003', 150, 'Payment platform')]


def spreadsheet(sample, path):
    x = XL(accent='#D9487D', soft='#FCEEF3', ink='#231A24', accent2='#F2A541')
    x.instructions('UGC Business Tracker', 'Track brand prospects and follow-ups, collaborations and revisions, usage periods, invoices and payments — with a dashboard.', [
        ('Set up', ['1. Settings — your business name, follow-up interval (days), payment terms and monthly income goal.']),
        ('Every week', ['2. Prospects — add brands, log first contact and last contact dates. "Next follow-up" and flags calculate automatically.',
                        '3. Collaborations — one row per project. Flags: OVERDUE, DUE SOON, REVISIONS OVER (more rounds logged than included) and USAGE ENDING (within 30 days).',
                        '4. Revisions — log each revision round; the count feeds the Collaborations tab.', '5. Invoices & Payments — record invoices and every payment; balances and OVERDUE flags update automatically.']),
        ('Results', ['Monthly: booked fees, invoiced and received for the last 12 months. Dashboard: pipeline, reply rate, active projects, income and alerts.']),
        ('Important', [NOTE, LEGAL]),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. Functions: COUNTIFS, SUMIFS, INDEX, MATCH, EDATE, IFERROR, TODAY. Google Sheets supports these functions; not tested inside Google Sheets — check charts after import.'])])
    S = x.sheet('Settings', 'Settings', 'Edit the yellow cells.', widths=[34, 22, 4, 20, 4, 20, 4, 20])
    for i, (lab, v, fm) in enumerate([('Business / creator name', '[Your name]', '@'), ('Follow-up interval (days)', FOLLOW, '0'), ('Payment terms (days)', 14, '0'), ('Monthly income goal', 1000, '#,##0'), ('Usage warning (days before end)', 30, '0')]):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); c = S.cell(row=5 + i, column=2, value=v); c.number_format = fm
    x.grid(S, 5, 9, 1, 2, inputs={2})
    x.headers(S, 12, ['Prospect statuses', '', '', 'Project statuses', '', 'Usage types'], col=1)
    for i, s in enumerate(P_STAT):
        S.cell(row=13 + i, column=1, value=s)
    for i, s in enumerate(C_STAT):
        S.cell(row=13 + i, column=4, value=s)
    for i, s in enumerate(USAGE):
        S.cell(row=13 + i, column=6, value=s)
    x.grid(S, 13, 20, 1, 1); x.grid(S, 13, 20, 4, 4); x.grid(S, 13, 20, 6, 6, inputs={6})
    NPR, NC, NR, NI, NPA = 500, 300, 600, 400, 600
    PR = lambda c: f'Prospects!${c}$5:${c}${4+NPR}'
    CO = lambda c: f'Collaborations!${c}$5:${c}${4+NC}'
    IV = lambda c: f'Invoices!${c}$5:${c}${4+NI}'
    PY = lambda c: f'Payments!${c}$5:${c}${4+NPA}'

    Pr = x.sheet('Prospects', 'Brand Prospects', 'Follow-ups are due every N days (Settings) after the last contact while status is Contacted.', widths=[24, 16, 18, 10, 12, 12, 10, 13, 13, 16, 30])
    x.headers(Pr, 4, ['Brand', 'Niche', 'Contact / role', 'Channel', 'First contact', 'Last contact', 'Follow-ups sent', 'Status', 'Next follow-up', 'Flag', 'Notes'])
    if sample:
        for i, p in enumerate(PROSPECTS):
            x.put(Pr, 5 + i, 1, [list(p)])
    for r in range(5, 5 + NPR):
        Pr[f'I{r}'] = f'=IF(OR(A{r}="",F{r}="",H{r}<>"Contacted"),"",IF(N(G{r})>=3,"",F{r}+Settings!$B$6))'
        Pr[f'J{r}'] = f'=IF(A{r}="","",IF(H{r}="To contact","TO CONTACT",IF(I{r}="",IF(AND(H{r}="Contacted",N(G{r})>=3),"NO REPLY",""),IF(I{r}<=TODAY(),"FOLLOW UP",""))))'
    x.grid(Pr, 5, 4 + NPR, 1, 11, inputs={1, 2, 3, 4, 5, 6, 7, 8, 11}, fmt={5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 9: 'dd mmm yyyy'})
    x.dv_list(Pr, f'H5:H{4+NPR}', formula='Settings!$A$13:$A$19'); x.dv_list(Pr, f'D5:D{4+NPR}', ['Email', 'DM', 'LinkedIn', 'Agency', 'Platform', 'Other']); x.dv_date(Pr, f'E5:F{4+NPR}'); x.dv_num(Pr, f'G5:G{4+NPR}', 0)
    x.cf(Pr, f'J5:J{4+NPR}', 'J5="FOLLOW UP"', 'FFF1D6', '9A6A10', bold=True); x.cf(Pr, f'H5:H{4+NPR}', 'H5="Booked"', 'E3F6EA', '1E7B46', bold=True); x.cf(Pr, f'J5:J{4+NPR}', 'J5="TO CONTACT"', 'EEF2FF', '2D5BFF')
    Pr.freeze_panes = 'B5'; Pr.auto_filter.ref = f'A4:K{4+NPR}'

    Co = x.sheet('Collaborations', 'Collaborations', 'One row per project. Revisions used are counted from the Revisions tab.', widths=[7, 20, 22, 8, 10, 14, 9, 12, 12, 12, 9, 9, 12, 12, 12, 15, 11, 11, 11])
    x.headers(Co, 4, ['ID', 'Brand', 'Campaign', 'Videos', 'Fee', 'Usage', 'Usage months', 'Start', 'Draft due', 'Final due', 'Revisions incl.', 'Revisions used', 'Status', 'Delivered', 'Usage ends', 'Flag', 'Invoiced', 'Paid', 'Outstanding'])
    if sample:
        for i, c in enumerate(COLLABS):
            x.put(Co, 5 + i, 1, [list(c[:11])]); Co.cell(row=5 + i, column=13, value=c[11]); Co.cell(row=5 + i, column=14, value=c[12])
    for r in range(5, 5 + NC):
        Co[f'L{r}'] = f'=IF(A{r}="","",COUNTIF(Revisions!$B$5:$B${4+NR},A{r}))'
        Co[f'O{r}'] = f'=IF(OR(N{r}="",N(G{r})=0),"",EDATE(N{r},G{r}))'
        rest = f'IF(N(L{r})>N(K{r}),"REVISIONS OVER",IF(O{r}="","",IF(O{r}<TODAY(),"USAGE ENDED",IF(O{r}-TODAY()<=Settings!$B$9,"USAGE ENDING",""))))'
        Co[f'P{r}'] = f'=IF(A{r}="","",IF(M{r}="Cancelled","",IF(AND(M{r}<>"Delivered",J{r}<>""),IF(J{r}<TODAY(),"OVERDUE",IF(J{r}-TODAY()<=3,"DUE SOON",{rest})),{rest})))'
        Co[f'Q{r}'] = f'=IF(A{r}="","",SUMIFS({IV("F")},{IV("B")},A{r}))'
        Co[f'R{r}'] = f'=IF(A{r}="","",SUMIFS({IV("G")},{IV("B")},A{r}))'
        Co[f'S{r}'] = f'=IF(A{r}="","",N(E{r})-N(R{r}))'
    x.grid(Co, 5, 4 + NC, 1, 19, inputs={1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14}, fmt={5: '#,##0.00', 8: 'dd mmm yy', 9: 'dd mmm yy', 10: 'dd mmm yy', 14: 'dd mmm yy', 15: 'dd mmm yy', 17: '#,##0.00', 18: '#,##0.00', 19: '#,##0.00'})
    x.dv_list(Co, f'M5:M{4+NC}', formula='Settings!$D$13:$D$20'); x.dv_list(Co, f'F5:F{4+NC}', formula='Settings!$F$13:$F$20'); x.dv_list(Co, f'B5:B{4+NC}', formula=f'{PR("A")}')
    x.dv_date(Co, f'H5:J{4+NC}'); x.dv_date(Co, f'N5:N{4+NC}')
    for flag, bg, fg in (('OVERDUE', 'FDE2DC', 'B5422B'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('REVISIONS OVER', 'FFF1D6', '9A6A10'), ('USAGE ENDING', 'EEF2FF', '2D5BFF'), ('USAGE ENDED', 'EEEEEE', '777777')):
        x.cf(Co, f'P5:P{4+NC}', f'P5="{flag}"', bg, fg, bold=True)
    x.cf(Co, f'M5:M{4+NC}', 'M5="Delivered"', 'E3F6EA', '1E7B46')
    Co.freeze_panes = 'C5'; Co.auto_filter.ref = f'A4:S{4+NC}'

    Rv = x.sheet('Revisions', 'Revision Log', 'One row per revision round.', widths=[12, 10, 8, 44, 13, 12])
    x.headers(Rv, 4, ['Date received', 'Project ID', 'Round', 'Requested change', 'Status', 'Completed'])
    if sample:
        for i, rv in enumerate(REVS):
            x.put(Rv, 5 + i, 1, [list(rv)])
    x.grid(Rv, 5, 4 + NR, 1, 6, inputs={1, 2, 3, 4, 5, 6}, fmt={1: 'dd mmm yyyy', 6: 'dd mmm yyyy'})
    x.dv_list(Rv, f'B5:B{4+NR}', formula=CO('A')); x.dv_list(Rv, f'E5:E{4+NR}', ['To do', 'In progress', 'Done', 'Out of scope — quoted']); x.dv_date(Rv, f'A5:A{4+NR}'); x.dv_date(Rv, f'F5:F{4+NR}')
    Rv.freeze_panes = 'A5'

    Iv = x.sheet('Invoices', 'Invoices', 'Due date = issue date + payment terms (Settings) unless you type one. Paid amounts come from Payments.', widths=[11, 9, 22, 12, 8, 11, 11, 11, 12, 12])
    x.headers(Iv, 4, ['Invoice #', 'Project ID', 'Brand', 'Issued', 'Terms', 'Amount', 'Paid', 'Balance', 'Due date', 'Status'])
    if sample:
        for i, v in enumerate(INVS):
            Iv.cell(row=5 + i, column=1, value=v[0]); Iv.cell(row=5 + i, column=2, value=v[1]); Iv.cell(row=5 + i, column=4, value=v[2]); Iv.cell(row=5 + i, column=5, value=v[3]); Iv.cell(row=5 + i, column=6, value=v[4])
    for r in range(5, 5 + NI):
        Iv[f'C{r}'] = f'=IF(B{r}="","",IFERROR(INDEX({CO("B")},MATCH(B{r},{CO("A")},0)),""))'
        Iv[f'G{r}'] = f'=IF(A{r}="","",SUMIFS({PY("C")},{PY("B")},A{r}))'
        Iv[f'H{r}'] = f'=IF(A{r}="","",N(F{r})-N(G{r}))'
        Iv[f'I{r}'] = f'=IF(OR(A{r}="",D{r}=""),"",D{r}+IF(E{r}="",Settings!$B$7,E{r}))'
        Iv[f'J{r}'] = f'=IF(A{r}="","",IF(AND(N(F{r})>0,H{r}<=0),"PAID",IF(AND(I{r}<>"",I{r}<TODAY()),"OVERDUE",IF(N(G{r})>0,"PART-PAID","DUE"))))'
    x.grid(Iv, 5, 4 + NI, 1, 10, inputs={1, 2, 4, 5, 6}, fmt={4: 'dd mmm yyyy', 6: '#,##0.00', 7: '#,##0.00', 8: '#,##0.00', 9: 'dd mmm yyyy'})
    x.dv_list(Iv, f'B5:B{4+NI}', formula=CO('A')); x.dv_date(Iv, f'D5:D{4+NI}')
    for flag, bg, fg in (('PAID', 'E3F6EA', '1E7B46'), ('OVERDUE', 'FDE2DC', 'B5422B'), ('PART-PAID', 'FFF1D6', '9A6A10'), ('DUE', 'EEF2FF', '2D5BFF')):
        x.cf(Iv, f'J5:J{4+NI}', f'J5="{flag}"', bg, fg, bold=True)
    Iv.freeze_panes = 'B5'; Iv.auto_filter.ref = f'A4:J{4+NI}'

    Pa = x.sheet('Payments', 'Payments Received', 'One row per payment.', widths=[12, 11, 11, 18, 30, 11])
    x.headers(Pa, 4, ['Date', 'Invoice #', 'Amount', 'Method', 'Notes', 'Month'])
    if sample:
        for i, p in enumerate(PAYS):
            x.put(Pa, 5 + i, 1, [list(p)])
    for r in range(5, 5 + NPA):
        Pa[f'F{r}'] = f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r}),1))'
    x.grid(Pa, 5, 4 + NPA, 1, 6, inputs={1, 2, 3, 4, 5}, fmt={1: 'dd mmm yyyy', 3: '#,##0.00', 6: 'mmm yyyy'})
    x.dv_list(Pa, f'B5:B{4+NPA}', formula=IV('A')); x.dv_date(Pa, f'A5:A{4+NPA}'); x.dv_list(Pa, f'D5:D{4+NPA}', ['Bank transfer', 'Payment platform', 'Card', 'Cheque', 'Other'])
    Pa.freeze_panes = 'A5'

    # helper month columns
    for r in range(5, 5 + NC):
        Co[f'T{r}'] = f'=IF(H{r}="","",DATE(YEAR(H{r}),MONTH(H{r}),1))'
    for r in range(5, 5 + NI):
        Iv[f'K{r}'] = f'=IF(D{r}="","",DATE(YEAR(D{r}),MONTH(D{r}),1))'
    Co.column_dimensions['T'].hidden = True; Iv.column_dimensions['K'].hidden = True

    Mo = x.sheet('Monthly', 'Monthly Summary', 'Last 12 months.', widths=[12, 10, 12, 12, 12, 12, 10])
    x.headers(Mo, 4, ['Month', 'Projects started', 'Booked fees', 'Invoiced', 'Received', 'Goal', 'Goal %'])
    for i in range(12):
        r = 5 + i
        Mo[f'A{r}'] = f'=EDATE(DATE(YEAR(TODAY()),MONTH(TODAY()),1),{i - 11})'
        Mo[f'B{r}'] = f'=COUNTIFS({CO("T")},A{r},{CO("M")},"<>Cancelled")'
        Mo[f'C{r}'] = f'=SUMIFS({CO("E")},{CO("T")},A{r},{CO("M")},"<>Cancelled")'
        Mo[f'D{r}'] = f'=SUMIFS({IV("F")},{IV("K")},A{r})'
        Mo[f'E{r}'] = f'=SUMIFS({PY("C")},{PY("F")},A{r})'
        Mo[f'F{r}'] = '=Settings!$B$8'
        Mo[f'G{r}'] = f'=IF(F{r}=0,"",E{r}/F{r})'
    Mo['A17'] = 'Total'; Mo['A17'].font = Font(bold=True)
    for c in 'BCDE':
        Mo[f'{c}17'] = f'=SUM({c}5:{c}16)'; Mo[f'{c}17'].font = Font(bold=True)
    x.grid(Mo, 5, 17, 1, 7, fmt={1: 'mmm yyyy', 3: '#,##0.00', 4: '#,##0.00', 5: '#,##0.00', 6: '#,##0.00', 7: '0%'})
    x.chart(Mo, 'col', 'I4', Reference(Mo, min_col=5, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Payments received per month', w=16, hgt=8)

    Db = x.sheet('Dashboard', 'UGC Business Dashboard', None, widths=[28, 14, 4, 28, 14, 4, 28, 14])
    x.kpi(Db, 4, 1, 'BRANDS IN PIPELINE', f'=COUNTA({PR("A")})', '0')
    x.kpi(Db, 4, 4, 'PITCHES SENT', f'=COUNTIFS({PR("A")},"<>",{PR("H")},"<>To contact")', '0')
    x.kpi(Db, 4, 7, 'REPLY RATE', '=IF(D5=0,0,(' + '+'.join(f'COUNTIF({PR("H")},"{s}")' for s in REPLIED) + ')/D5)', '0%')
    x.kpi(Db, 7, 1, 'BOOKED BRANDS', f'=COUNTIF({PR("H")},"Booked")', '0')
    x.kpi(Db, 7, 4, 'ACTIVE PROJECTS', f'=COUNTA({CO("A")})-COUNTIF({CO("M")},"Delivered")-COUNTIF({CO("M")},"Cancelled")', '0')
    x.kpi(Db, 7, 7, 'FOLLOW-UPS DUE', f'=COUNTIF({PR("J")},"FOLLOW UP")', '0')
    x.kpi(Db, 10, 1, 'RECEIVED THIS MONTH', '=Monthly!E16', '#,##0.00')
    x.kpi(Db, 10, 4, 'RECEIVED (12 MONTHS)', '=Monthly!E17', '#,##0.00')
    x.kpi(Db, 10, 7, 'MONTHLY GOAL PROGRESS', '=IF(Settings!B8=0,0,A11/Settings!B8)', '0%')
    x.kpi(Db, 13, 1, 'OUTSTANDING INVOICES', f'=SUMIFS({IV("H")},{IV("A")},"<>")', '#,##0.00')
    x.kpi(Db, 13, 4, 'OVERDUE INVOICES', f'=COUNTIF({IV("J")},"OVERDUE")', '0')
    x.kpi(Db, 13, 7, 'PROJECT ALERTS', f'=COUNTIF({CO("P")},"OVERDUE")+COUNTIF({CO("P")},"DUE SOON")+COUNTIF({CO("P")},"REVISIONS OVER")+COUNTIF({CO("P")},"USAGE ENDING")', '0')
    x.section(Db, 'A17', 'Pipeline by status')
    x.headers(Db, 18, ['Status', 'Brands'], fill='F2A541')
    for i, s in enumerate(P_STAT):
        Db[f'A{19+i}'] = f'=Settings!A{13+i}'; Db[f'B{19+i}'] = f'=COUNTIF({PR("H")},A{19+i})'
    x.grid(Db, 19, 25, 1, 2)
    x.section(Db, 'D17', 'Project alerts')
    x.headers(Db, 18, ['Project', 'Flag'], col=4, fill='F2A541')
    for r in range(5, 5 + NC):
        Co[f'U{r}'] = f'=IF(OR(P{r}="",P{r}="USAGE ENDED"),"",ROW())'
    Co.column_dimensions['U'].hidden = True
    for i in range(7):
        r = 19 + i
        Db[f'Z{r}'] = f'=IFERROR(SMALL({CO("U")},{i + 1}),"")'
        Db[f'D{r}'] = f'=IF(Z{r}="","",INDEX(Collaborations!$B:$B,Z{r})&" — "&INDEX(Collaborations!$C:$C,Z{r}))'
        Db[f'E{r}'] = f'=IF(Z{r}="","",INDEX(Collaborations!$P:$P,Z{r}))'
    Db.column_dimensions['Z'].hidden = True
    x.grid(Db, 19, 25, 4, 5)
    for flag, bg, fg in (('OVERDUE', 'FDE2DC', 'B5422B'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('REVISIONS OVER', 'FFF1D6', '9A6A10'), ('USAGE ENDING', 'EEF2FF', '2D5BFF')):
        x.cf(Db, 'E19:E25', f'E19="{flag}"', bg, fg, bold=True)
    x.chart(Db, 'bar', 'J4', Reference(Db, min_col=2, min_row=18, max_row=25), Reference(Db, min_col=1, min_row=19, max_row=25), 'Pipeline by status', w=14, hgt=7.5)
    x.chart(Db, 'col', 'J20', Reference(Mo, min_col=5, min_row=4, max_row=16), Reference(Mo, min_col=1, min_row=5, max_row=16), 'Payments received (12 months)', w=14, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The UGC Creator Business Starter Kit', price='$15', tagline='Set up, pitch, create, deliver and get paid as a UGC creator — a business guide, 20 templates, portfolio layouts, 20 outreach messages, 15 video concepts and a business tracker.',
    cover_text='UGC CREATOR BUSINESS STARTER KIT — Business guide · 20 templates · 8 portfolio layouts · 20 outreach messages · 15 video concepts · Tracker',
    description="""Run your UGC (user-generated content) services like a professional. **The UGC Creator Business Starter Kit** gives you a clear system for every stage — from building your portfolio and pitching brands to delivering videos and tracking payments.

**Business guide with 20 templates:** UGC business introduction guide · creator profile worksheet · portfolio structure guide · portfolio case study templates · brand research worksheet · brand prospect tracker · outreach email templates · follow-up message templates · campaign brief questionnaire · creative concept planning worksheet · video shot list · script writing templates · product demonstration storyboard · content delivery checklist · revision tracking form · usage rights discussion checklist · collaboration tracking sheet · invoice and payment tracker (plus invoice template) · client feedback form · portfolio update checklist.

**Swipe files:**
- 20 original sample outreach messages: cold emails, DMs, LinkedIn, agencies, follow-ups, rate replies, booking confirmations and more
- 15 original UGC video concepts, each with a hook, shot list, script notes and CTA

**8 portfolio layouts:** intro, featured work, services, case studies, client feedback, process and contact pages, as PDF and editable Word files.

**UGC Business Tracker spreadsheet:** brand prospects with automatic follow-up dates, collaborations with overdue / revisions / usage-ending alerts, revision log, invoices and payments, monthly income and a dashboard. Blank and sample versions, formula-tested.

*Honest note: this kit helps you work professionally. It does not guarantee brand deals, bookings or earnings.*""",
    customer='New and growing UGC creators, content creators adding UGC services, and freelancers who make product videos for brands.',
    benefits=['Understand UGC and the services you can offer', 'Build a portfolio that is clear and professional', 'Research brands and pitch with specific ideas', 'Never wonder what to write — 20 sample messages', 'Follow up politely and consistently',
              'Plan videos with briefs, concepts, scripts and shot lists', 'Discuss usage rights clearly before you start', 'Deliver organised, professional files', 'Track invoices, payments and overdue amounts', 'See your pipeline and income at a glance'],
    included=['UGC Creator Business Guide (PDF, Letter & A4 + fillable)', '20 templates as separate editable DOCX files', '20 sample outreach messages + 15 video concepts', '8 portfolio layouts (PDF + editable DOCX)', 'UGC Business Tracker — blank & sample', 'Quick-Start Guide'],
    how=['Complete your creator profile and portfolio.', 'Research brands and add them to the tracker.', 'Pitch with the outreach templates and follow up.', 'Plan and film with the brief, concept, script and shot list templates.', 'Deliver, invoice and track payments.'],
    faq=[('Will this get me brand deals?', 'No product can promise that. This kit gives you professional tools and templates; results depend on your work, niche and outreach.'), ('Do I need a big following?', 'UGC usually focuses on content quality rather than audience size, but every brand sets its own criteria.'),
         ('Does it include rates?', 'It includes a pricing worksheet and package layouts with your own prices — no promised earnings.'), ('Is the usage rights checklist legal advice?', 'No. It lists topics to agree in writing; consider professional advice for contracts.'),
         ('Can I edit everything?', 'Yes — every template and portfolio layout is a Word file, and the guide has a fillable PDF.')],
    alt_titles=['UGC Creator Toolkit', 'UGC Business Starter Pack', 'UGC Portfolio & Pitch Kit', 'Content Creator Brand Pitch Kit', 'UGC Creator Planner & Tracker'],
    keywords=['ugc creator', 'ugc portfolio template', 'ugc pitch email', 'brand pitch template', 'content creator business', 'ugc rate card', 'ugc tips for beginners', 'creator media kit', 'video script template', 'freelance content creator'],
    pins=['How to start a UGC business (step by step)', '20 UGC outreach message templates', 'UGC portfolio layout ideas', '15 UGC video ideas for any product', 'UGC shot list template', 'Usage rights checklist for creators',
          'How to follow up with brands politely', 'UGC script templates: 3 structures', 'Track brand pitches and payments', 'What brands look for in UGC creators'],
    carousels=['UGC vs influencer: the difference', 'Anatomy of a great brand pitch', '5 usage rights questions to ask', '15 video concepts — swipe for ideas', 'Inside the UGC Creator Starter Kit'],
    ads=['Portfolio layout pages: "Look professional from day one."', 'Outreach templates: "Know exactly what to send."', 'Shot list + storyboard: "Plan every video."', 'Tracker dashboard: "Every pitch and payment in one place."', 'Concept cards: "15 video ideas ready to adapt."'],
    hooks=['Your UGC work deserves a professional system.', 'Stop staring at a blank pitch email.', 'Do you know which brands to follow up with today?', 'Usage rights: agree before you film.', 'From first pitch to final payment.'],
    upsells=['Content Repurposing Machine (Product 20)', 'Freelancer Client Onboarding Kit (Product 16)', 'Bundle: Creator Business Collection'],
)


def build():
    P.setup()
    g = guide(); pf = portfolio()
    P.add_doc(g, 'UGC_Creator_Business_Guide', 'Business guide with 20 templates, 20 outreach messages and 15 video concepts', docx=True, docx_desc='Full guide in one editable Word file', fillable=True)
    P.add_doc(pf, 'UGC_Portfolio_Layouts', '8 portfolio / media-kit page layouts', docx=True, docx_desc='Portfolio layouts as an editable Word file')
    qs = quickstart(P, T, 'Welcome! Start with your creator profile and portfolio, then pitch brands and track everything in the spreadsheet.',
                    [('Profile', 'Creator profile and portfolio structure.'), ('Portfolio', 'Fill the layouts with your work.'), ('Prospect', 'Research and add brands.'), ('Pitch', 'Outreach and follow-ups.'), ('Deliver', 'Brief → concept → shots → delivery → invoice.')],
                    [('UGC_Creator_Business_Guide_*.pdf', 'Business guide'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('UGC_Portfolio_Layouts_*.pdf', '8 portfolio layouts'), ('Templates_US_LETTER / A4', '20 separate DOCX templates'), ('UGC_Business_Tracker_BLANK / SAMPLE.xlsx', 'Tracker')],
                    sheet_steps=[('Settings', 'Follow-up days, terms, goal.'), ('Prospects', 'Brands & follow-ups.'), ('Collaborations', 'Projects & alerts.'), ('Invoices / Payments', 'Get paid.'), ('Dashboard', 'Overview.')],
                    tips=['Personalise every pitch', 'Agree usage in writing', 'Only real feedback', 'Follow up 3 times max', 'No guaranteed deals'], photo='ugc5')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, g, 'Templates', 'tid', 'Template')
    blank, samp = (P.path('SPREADSHEETS', f'UGC_Business_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/UGC_Business_Tracker_BLANK.xlsx', 'UGC business tracker — blank'); P.add_file('SPREADSHEETS/UGC_Business_Tracker_SAMPLE.xlsx', 'UGC business tracker — sample data')

    sent = sum(1 for p in PROSPECTS if p[7] != 'To contact'); rep = sum(1 for p in PROSPECTS if p[7] in REPLIED)
    fu = sum(1 for p in PROSPECTS if p[7] == 'Contacted' and p[6] < 3 and p[5] + dt.timedelta(days=FOLLOW) <= TODAY)
    revs = {}
    for rv in REVS:
        revs[rv[1]] = revs.get(rv[1], 0) + 1
    m0 = TODAY.replace(day=1)
    recv_m = sum(p[2] for p in PAYS if p[0].replace(day=1) == m0)
    m12 = (m0.replace(year=m0.year - 1) if m0.month == 12 else m0.replace(year=m0.year - 1, month=m0.month + 1))
    recv_12 = sum(p[2] for p in PAYS if p[0] >= m12)
    paid = {}
    for p in PAYS:
        paid[p[1]] = paid.get(p[1], 0) + p[2]
    outst = sum(v[4] - paid.get(v[0], 0) for v in INVS)
    over = sum(1 for v in INVS if v[4] - paid.get(v[0], 0) > 0 and v[2] + dt.timedelta(days=v[3]) < TODAY)

    def flag(c):
        cid, _, _, _, _, _, um, _, _, fin, incl, st, dlv = c
        if st != 'Delivered' and fin < TODAY:
            return 'OVERDUE'
        if st != 'Delivered' and (fin - TODAY).days <= 3:
            return 'DUE SOON'
        if revs.get(cid, 0) > incl:
            return 'REVISIONS OVER'
        if dlv:
            m = dlv.month - 1 + um
            y = dlv.year + m // 12
            import calendar
            ue = dt.date(y, m % 12 + 1, min(dlv.day, calendar.monthrange(y, m % 12 + 1)[1]))
            if TODAY <= ue and (ue - TODAY).days <= 30:
                return 'USAGE ENDING'
            if ue < TODAY:
                return 'USAGE ENDED'
        return ''
    flags = [flag(c) for c in COLLABS]
    alerts = sum(1 for f in flags if f in ('OVERDUE', 'DUE SOON', 'REVISIONS OVER', 'USAGE ENDING'))
    active = sum(1 for c in COLLABS if c[11] not in ('Delivered', 'Cancelled'))
    EMPTY = lambda v: v in (None, '')
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    first_alert = next(i for i, f in enumerate(flags) if f and f != 'USAGE ENDED')
    checks = [('Dashboard', 'A5', len(PROSPECTS), 'Brands in pipeline'), ('Dashboard', 'D5', sent, f'Pitches sent {sent}'), ('Dashboard', 'G5', near(rep / sent), f'Reply rate {rep}/{sent}'), ('Dashboard', 'A8', 3, 'Booked brands 3'),
              ('Dashboard', 'D8', active, f'Active projects {active}'), ('Dashboard', 'G8', fu, f'Follow-ups due {fu}'), ('Dashboard', 'A11', recv_m, f'Received this month {recv_m}'), ('Dashboard', 'D11', recv_12, f'Received 12 months {recv_12}'),
              ('Dashboard', 'A14', outst, f'Outstanding {outst}'), ('Dashboard', 'D14', over, f'Overdue invoices {over}'), ('Dashboard', 'G14', alerts, f'Project alerts {alerts}'), ('Dashboard', 'B23', 3, 'Pipeline Booked = 3'),
              ('Dashboard', 'E19', flags[first_alert], 'First alert flag'), ('Collaborations', 'L7', 3, 'C003 revisions used 3'), ('Collaborations', 'P7', flags[2] or EMPTY, f'C003 flag {flags[2]}'), ('Collaborations', 'P8', flags[3] or EMPTY, f'C004 flag {flags[3]}'),
              ('Collaborations', 'P5', flags[0] or EMPTY, f'C001 flag {flags[0]}'), ('Collaborations', 'P6', flags[1] or EMPTY, f'C002 flag {flags[1]}'), ('Collaborations', 'P9', flags[4] or EMPTY, f'C005 flag {flags[4]}'),
              ('Collaborations', 'R6', 150, 'C002 paid 150'), ('Collaborations', 'S6', 150, 'C002 outstanding 150'), ('Invoices', 'J5', 'PAID', 'INV-001 paid'), ('Invoices', 'J7', 'OVERDUE' if TODAY > INVS[2][2] + dt.timedelta(days=14) else 'PART-PAID', 'INV-003 status'),
              ('Invoices', 'J8', 'DUE', 'INV-004 due'), ('Invoices', 'C8', 'Willowmere Candles', 'Invoice brand lookup'), ('Prospects', 'J7', 'FOLLOW UP', 'Cosy Paws follow-up due'), ('Prospects', 'J8', EMPTY, 'Glowroot not yet due'),
              ('Prospects', 'J15', 'TO CONTACT', 'To contact flag'), ('Prospects', 'I8', lambda v: str(v)[:10] == D(2).isoformat(), 'Next follow-up date')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank pipeline 0'), ('Dashboard', 'G5', 0, 'Blank reply rate 0'), ('Dashboard', 'A14', 0, 'Blank outstanding 0')]))
    pg = g.find
    pv = Previews(P, T, ['ugc1', 'ugc2', 'ugc6'], P.path('PDF', 'UGC_Creator_Business_Guide_US_LETTER.pdf'),
                  [pg('Usage rights discussion'), pg('Video concepts 1'), pg('Campaign brief questionnaire'), pg('Product demonstration storyboard'), pg('Outreach messages 1'), pg('Video shot list'), pg('Creator profile worksheet'),
                   pg('Script writing templates'), pg('Brand research worksheet')],
                  ['20 templates', '20 outreach messages', '15 video concepts', 'Portfolio layouts'],
                  ['UGC business introduction guide', 'Creator profile & portfolio structure', 'Portfolio case studies', 'Brand research & prospect tracker', 'Outreach & follow-up templates', 'Brief questionnaire & concept planning', 'Shot list, scripts & storyboard',
                   'Delivery checklist & revision form', 'Usage rights checklist', 'Collaboration, invoice & payment tracking', '20 sample outreach messages', '15 UGC video concepts', '8 portfolio layouts', 'UGC business tracker spreadsheet'],
                  labels={pg('Usage rights discussion'): 'Usage rights', pg('Video concepts 1'): 'Video concepts', pg('Campaign brief questionnaire'): 'Brief questionnaire', pg('Product demonstration storyboard'): 'Storyboard', pg('Outreach messages 1'): 'Outreach messages',
                          pg('Video shot list'): 'Shot list', pg('Creator profile worksheet'): 'Creator profile', pg('Script writing templates'): 'Script templates', pg('Brand research worksheet'): 'Brand research',
                          'use_head': 'From first pitch to final payment', 'use_sub': 'Portfolio, outreach, scripts, delivery and tracking — all in one kit.',
                          'files': [('PDF', 'Business guide — Letter & A4'), ('PDF', '8 portfolio layouts'), ('DOCX', '20 editable templates'), ('XLSX', 'Business tracker — blank & sample')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Collaborations', max_rows=6, max_cols=16, start_row=4, title='UGC_Business_Tracker.xlsx', col_w=[40, 130, 130, 44, 60, 86, 50, 70, 70, 70, 50, 50, 76, 70, 70, 110]),
                  xlsx_slides=[('Portfolio layouts', 'Look professional from day one', 'Eight ready-to-fill portfolio pages — intro, featured work, services, case studies, feedback, process and contact.', None),
                               ('Business tracker', 'Every pitch, project and payment', 'Automatic follow-up dates, project alerts, invoice status and monthly income.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=22, max_cols=8, start_row=4, title='UGC_Business_Tracker.xlsx — Dashboard', col_w=[230, 110, 30, 260, 150, 30, 230, 120]))])
    pdf_pf = P.path('PDF', 'UGC_Portfolio_Layouts_US_LETTER.pdf')
    pv.xlsx_slides[0] = (*pv.xlsx_slides[0][:3], pages_mock(pdf_pf, [3, 4, 5]))
    pv.build()
    finish(P, 'A UGC creator business kit: guide with 20 templates (also as separate Word files), 20 sample outreach messages, 15 video concepts, 8 portfolio layouts (PDF + DOCX) and a formula-tested UGC business tracker.',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/UGC_Creator_Business_Guide_*.pdf`.\n3. Build your portfolio with `PDF/UGC_Portfolio_Layouts_*.pdf` or the Word version.\n4. Track prospects, projects and payments in `SPREADSHEETS/UGC_Business_Tracker_BLANK.xlsx`.',
           SALES, compat=COMPAT, extra=NOTE + ' ' + LEGAL)


def pages_mock(pdf, pages):
    import fitz, base64
    doc = fitz.open(pdf)
    imgs = []
    for p in pages:
        pix = doc[p - 1].get_pixmap(dpi=130)
        imgs.append(base64.b64encode(pix.tobytes('png')).decode())
    return '<div style="display:flex;gap:18px">' + ''.join(f'<img src="data:image/png;base64,{b}" style="width:390px;border-radius:6px;box-shadow:0 10px 30px rgba(0,0,0,.15)">' for b in imgs) + '</div>'


if __name__ == '__main__':
    build()
