from products.common import *
from products.p24_data import VERBS, VERB_HINT, BULLETS, BEFORE_AFTER, PROFILES, DISCOVERY

CSS = '''.rz{flex:1;display:flex;flex-direction:column;font-family:var(--body);color:#222;font-size:10.4pt;line-height:1.6;min-height:0}
.rz h1{font-family:var(--head);font-size:30pt;margin:0;line-height:1.05;font-weight:600;color:var(--ink)}
.rz .rz-t{font-size:12pt;color:var(--accent);font-weight:600;margin-top:3px}
.rz .rz-c{font-size:9pt;color:#666;margin-top:4px}
.rz h2{font-size:8.4pt;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);margin:24px 0 9px;font-weight:700;border-bottom:1px solid var(--line);padding-bottom:3px}
.rz .rz-j{margin-bottom:15px}.rz .rz-jh{display:flex;justify-content:space-between;font-weight:700;font-size:10.8pt}.rz .rz-jh span:last-child{font-weight:500;color:#666;font-size:9.4pt}
.rz .rz-co{color:#555;font-style:italic;font-size:9.6pt;margin-bottom:2px}
.rz ul{margin:2px 0 0 0;padding-left:14px}.rz li{margin:3px 0}
.rz .rz-sk{display:flex;flex-wrap:wrap;gap:5px}.rz .rz-sk span{background:var(--soft);border-radius:4px;padding:3px 9px;font-size:9pt}
.rz-side{display:grid;grid-template-columns:2.25in 1fr;flex:1;margin:-0.55in -0.6in -0.42in;min-height:0}
.rz-side .rz-l{background:var(--ink);color:#e9eef2;padding:0.6in 0.3in}.rz-side .rz-l h1{color:#fff;font-size:24pt}.rz-side .rz-l .rz-t{color:var(--accent2)}.rz-side .rz-l .rz-c{color:#c9d3da}
.rz-side .rz-l h2{color:var(--accent2);border-color:rgba(255,255,255,.2)}.rz-side .rz-l .rz-sk span{background:rgba(255,255,255,.1);color:#fff}
.rz-side .rz-r{padding:0.6in 0.5in 0.45in 0.38in}
.rz-min{text-align:left}.rz-min .rz-top{border-bottom:3px solid var(--accent);padding-bottom:10px;margin-bottom:4px;display:flex;justify-content:space-between;align-items:flex-end}
.rz-min .rz-top .rz-c{text-align:right}
.rz-ph{color:#9aa4ad}
.rz-note{position:absolute;right:0.25in;bottom:0.14in;font-size:6.5pt;color:#9aa;letter-spacing:.08em}
.ba{display:grid;grid-template-columns:1fr 18px 1.35fr;gap:6px;align-items:stretch;margin-bottom:7px}
.ba-b{background:#f6f6f6;border-radius:8px;padding:7px 10px;font-size:8.4pt;color:#777;text-decoration:line-through;text-decoration-color:#d9a3a3}
.ba-a{background:var(--soft);border-radius:8px;padding:7px 10px;font-size:8.6pt;color:var(--ink)}.ba-a i{display:block;font-style:normal;font-size:6.8pt;color:var(--accent);letter-spacing:.1em;text-transform:uppercase;font-weight:700;margin-top:3px}
.ba-x{display:flex;align-items:center;justify-content:center;color:var(--accent);font-weight:700}
.vb{display:grid;grid-template-columns:1fr 1fr;gap:10px}.vb-c{border:1px solid var(--line);border-radius:10px;padding:8px 12px}
.vb-c h4{margin:0;font-family:var(--head);font-size:11pt;color:var(--accent)}.vb-c p{margin:1px 0 5px;font-size:7.6pt;color:var(--muted)}.vb-c div{display:flex;flex-wrap:wrap;gap:4px}.vb-c span{font-size:8.4pt;background:var(--soft);border-radius:4px;padding:1px 6px}
'''
T0 = Theme(head='Fraunces', body='Inter', paper='#FFFFFF', ink='#1D3141', muted='#617080', accent='#1F7A72', accent2='#E7B04B',
           soft='#E8F3F1', line='#D3E4E1', header='left', cb='round', head_weight=600, radius='10px', head_track='-0.01em', body_size='9.5pt')
T = Theme(**{**T0.__dict__, 'extra_css': CSS})
P = Product(24, '24_RESUME_ACHIEVEMENT_BUILDER', 'The Resume Achievement Builder',
            'A guided workbook that turns your real experience into stronger resume content — 18 worksheets, 100 action verbs, 50 bullet examples, 20 before-and-after rewrites and sample resume layouts.', T, '$11', 'Career & Education')
NOTE = 'Use only true information. Never invent qualifications, job titles, dates, achievements or numbers. Examples and profiles in this product are fictional and for illustration only.'


def ba_html(i, b, a, why):
    return f'<div class="ba"><div class="ba-b">{esc(b)}</div><div class="ba-x">→</div><div class="ba-a">{esc(a)}<i>{i:02d} · {esc(why)}</i></div></div>'


def workbook():
    d = Doc(P.info, 'The Resume Achievement Builder', T, short='Resume Achievement Builder')
    d.cover('The Resume *Achievement* Builder', 'Discover what you have really achieved — and write it so employers notice.', photo='rs2', style='split', kicker='Workbook', badge='18 worksheets')
    d.page('How to use this workbook', [
        Lead('Most resumes list duties. Strong resumes show results. This workbook guides you from gathering your history, to uncovering achievements, to writing clear, honest bullets and tailoring them for each job.'),
        Steps([('Gather', 'Career history, employment details and skills (Worksheets 01–03).'), ('Discover', 'Achievement questions, projects and responsibilities vs achievements (04–06).'), ('Strengthen', 'Quantify, choose verbs and write bullets with clear frameworks (07–10).'),
               ('Build', 'Summary, experience, skills, education and career gaps (11–15).'), ('Polish & tailor', 'Review checklist, job customisation and your achievement bank (16–18).')]),
        Callout(NOTE, 'Honesty first'),
        Box('What you\'ll need', [Checklist(['Your current resume (if you have one)', 'Old job descriptions, appraisals or feedback', 'Any reports, emails or awards that show results', 'One or two job adverts you\'re interested in', '60–90 minutes for the first session'], compact=True, cols=2)], tone='soft'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Worksheet {n[0]:02d} · {kicker}')
            d.pages[-1].tid = n[0]

    d.divider('Gather', 'Collect the raw material of your career.', photo='rs3')
    tp('Career history inventory', [
        Prose('List every role in reverse order — paid, voluntary, freelance, internships and significant projects. Don\'t filter yet.'),
        Table([('Role / title', 1.4), ('Organisation', 1.3), ('From', 0.6), ('To', 0.6), ('Type', 0.8), ('Main focus', 1.3)], rows=14, rowh='0.48in'),
    ], 'Gather')
    tp('Employment information worksheet', [
        Prose('Complete one sheet per role. Accurate details now save time later and keep your resume consistent.'),
        Fields(['Job title (exactly as held)', 'Organisation', 'Location', 'Start (month/year)', 'End (month/year)', 'Reported to', 'Team size', 'Employment type'], cols=2),
        Table([('Area', 1.6), ('Notes', 4.4)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[a, ''] for a in ['Purpose of the role', 'Main responsibilities', 'Tools, systems & software', 'People I worked with (internal / external)', 'Projects I contributed to', 'Feedback or recognition received', 'Why I left / am leaving']]),
    ], 'Gather')
    tp('Skills inventory', [
        Table([('Skill', 1.7), ('Type', 0.9), ('Level 1–5', 0.7), ('Where I used it (evidence)', 2.7)], rows=0, rowh='0.45in', title='Technical & job-specific skills', data=[['', '', '', ''] for _ in range(9)]),
        Table([('Skill', 1.7), ('Level 1–5', 0.7), ('Example that proves it', 3.6)], rows=0, rowh='0.45in', title='Transferable skills', data=[[s, '', ''] for s in ['Communication', 'Problem-solving', 'Organisation', 'Teamwork', 'Leadership', 'Adaptability', 'Customer focus']]),
    ], 'Gather')

    d.divider('Discover', 'Uncover achievements you may have forgotten.', photo='rs1')
    tp('Achievement discovery questions', [
        Prose('Answer for each role. Write quickly — you will refine later. If a question doesn\'t apply, skip it.'),
        Table([('#', 0.35), ('Question', 2.9), ('My answer', 2.75)], rows=0, rowh='0.58in', data=[[str(i + 1), q, ''] for i, q in enumerate(DISCOVERY[:10])]),
    ], 'Discover', more=[('Achievement discovery questions (continued)', [Table([('#', 0.35), ('Question', 2.9), ('My answer', 2.75)], rows=0, rowh='0.58in', data=[[str(i + 11), q, ''] for i, q in enumerate(DISCOVERY[10:])]),
                                                                       Callout('Stuck? Ask a former colleague or manager: "What do you think I did best when we worked together?"', 'Tip')])])
    proj = lambda k: Box(f'Project {k}', [Fields(['Project name', 'Role / dates'], cols=2), Table([('Question', 1.8), ('Notes', 4.2)], rows=0, rowh='0.6in', first_col_bold=True,
                                                                                                 data=[['Goal / problem', ''], ['My specific contribution', ''], ['Obstacles overcome', ''], ['Result (with evidence)', ''], ['Skills shown', '']])])
    tp('Project achievement worksheet', [proj(1), proj(2)], 'Discover')
    tp('Responsibility versus achievement comparison', [
        Prose('A responsibility says what you were supposed to do. An achievement shows how well you did it and what changed because of you.'),
        Table([('Responsibility', 1.5), ('Achievement', 3.0), ('Difference', 1.5)], rows=0, rowh='0.5in', first_col_bold=False, title='Examples',
              data=[['Answering customer emails', 'Responded to 40+ emails a day, resolving most on first reply', 'Volume + result'], ['Managing the office budget', 'Managed a £50k budget and delivered all events within it', 'Size + outcome'], ['Training new staff', 'Trained eight new starters to work independently within a month', 'Number + impact']]),
        Table([('My responsibility', 2.0), ('What I achieved in it (true and specific)', 4.0)], rows=0, rowh='0.7in', title='My turn', data=[['', ''] for _ in range(7)]),
    ], 'Discover')

    d.divider('Strengthen', 'Quantify, choose strong verbs and write clear bullets.', photo='rs4')
    tp('Quantification worksheet', [
        Prose('Numbers make achievements concrete — but only use figures you can honestly support. Estimates should be reasonable and phrased carefully ("around", "about", "more than").'),
        Table([('Type of number', 1.4), ('Prompt', 2.3), ('Example', 2.3)], rows=0, rowh='0.36in', first_col_bold=True,
              data=[['Volume', 'How many? How often?', '35 enquiries a day'], ['Scale', 'How big? How many people?', 'Team of 8; 120 pupils'], ['Money', 'Budget, revenue, savings', '£50k events budget'], ['Time', 'Faster? Time saved?', 'From 5 days to 3'], ['Quality', 'Accuracy, scores, ratings', 'Above team target for 10 months'], ['Ranking', 'Compared with others', 'Top 3 of 12']]),
        Table([('Achievement (draft)', 2.4), ('Number I can support', 1.4), ('Source / evidence', 1.3), ('Rewritten with number', 0.9)], rows=0, rowh='0.72in', data=[['', '', '', ''] for _ in range(7)]),
    ], 'Strengthen')
    d.page('Action verb reference library', [
        Prose('100 strong verbs in 10 groups. Start each bullet with a verb that accurately describes what you did — avoid "responsible for" and "helped with".'),
        Raw('<div class="vb">' + ''.join(f'<div class="vb-c"><h4>{esc(c)}</h4><p>{esc(VERB_HINT[c])}</p><div>' + ''.join(f'<span>{esc(v)}</span>' for v in vs) + '</div></div>' for c, vs in VERBS.items()) + '</div>',
            docx_text=lambda w: [w.para(f'{c} ({VERB_HINT[c]}): ' + ', '.join(vs)) for c, vs in VERBS.items()]),
        Callout('Choose the verb that is accurate, not the most impressive. "Supported" is better than "Led" if you did not lead.', 'Honesty check'),
    ], kicker='Reference')
    tp('Resume bullet writing framework', [
        Box('The ACR formula: Action + Context + Result', [Table([('Part', 0.9), ('Ask yourself', 2.4), ('Example', 2.7)], rows=0, rowh='0.42in', first_col_bold=True,
                                                               data=[['Action', 'What did I do? (strong verb)', 'Redesigned'], ['Context', 'What, where, how much, for whom?', 'the returns workflow for an 8-person team'], ['Result', 'What changed? (evidence)', 'reducing resolution time from 5 days to 3']])], tone='soft'),
        Cols([Checklist(['Starts with an accurate action verb', 'One idea per bullet', '1–2 lines long', 'Includes context or scale', 'Shows a result where possible', 'Uses words from the job advert (truthfully)'], title='A strong bullet…', compact=True)],
             [Checklist(['"Responsible for…"', 'Vague claims ("excellent communicator")', 'Unexplained jargon or acronyms', 'Personal pronouns ("I", "my")', 'Numbers you can\'t support', 'Inconsistent tense'], title='Avoid…', compact=True)]),
        Table([('Action verb', 1.0), ('Context', 2.2), ('Result', 1.8), ('Final bullet ✓', 1.0)], rows=0, rowh='0.5in', title='Practice', data=[['', '', '', ''] for _ in range(6)]),
    ], 'Strengthen')
    tp('STAR achievement framework', [
        Prose('Unpack a bigger achievement with STAR, then compress it into one resume bullet.'),
        *[Box(f'Achievement {k}', [Table([('Part', 0.9), ('Notes', 5.1)], rows=0, rowh='0.38in', first_col_bold=True, data=[['Situation', ''], ['Task', ''], ['Action', ''], ['Result', ''], ['Bullet', '']])]) for k in (1, 2, 3)],
    ], 'Strengthen')
    d.page('50 resume bullet examples', [
        Prose('Original examples across 10 fields. They show structure — verb, context, result. Numbers are illustrative: use only your own true figures.'),
        Table([('#', 0.35), ('Field', 1.1), ('Example bullet', 4.55)], rows=0, rowh='minmax(0.3in,auto)', data=[[str(i + 1), f, b] for i, (f, b) in enumerate(BULLETS[:17])]),
    ], kicker='Reference')
    d.page('50 resume bullet examples (continued)', [Table([('#', 0.35), ('Field', 1.1), ('Example bullet', 4.55)], rows=0, rowh='minmax(0.3in,auto)', data=[[str(i + 18), f, b] for i, (f, b) in enumerate(BULLETS[17:34])])], kicker='Reference')
    d.page('50 resume bullet examples (continued)', [Table([('#', 0.35), ('Field', 1.1), ('Example bullet', 4.55)], rows=0, rowh='minmax(0.3in,auto)', data=[[str(i + 35), f, b] for i, (f, b) in enumerate(BULLETS[34:])]),
                                                     Lines(4, 'Bullets I want to adapt (using my own true details)', fill=True)], kicker='Reference')
    for h, (s0, s1) in enumerate([(0, 7), (7, 14), (14, 20)]):
        part = BEFORE_AFTER[s0:s1]
        d.page('20 before-and-after transformations' + ('' if h == 0 else f' ({h + 1})'), [
            *([Prose('Each "before" is a common weak bullet. Each "after" shows how adding action, context and result transforms it. Details are fictional.')] if h == 0 else []),
            Raw(''.join(ba_html(s0 + j + 1, b, a, why) for j, (b, a, why) in enumerate(part)), docx_text=lambda w, part=part: [w.para(f'Before: {b}\nAfter: {a}  ({why})') for b, a, why in part]),
            *([Callout('Notice the pattern: a precise verb, a sense of scale and a visible outcome.', 'Pattern'), Lines(3, 'Rewrite one of my own bullets', fill=True)] if h == 2 else [])], kicker='Reference')

    d.divider('Build', 'Assemble each section of your resume.', photo='rs5')
    tp('Professional summary builder', [
        Prose('A summary is 2–4 lines at the top of your resume that tells the reader who you are, what you offer and what you want next.'),
        Table([('Ingredient', 1.4), ('Prompt', 2.2), ('My notes', 2.4)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[['Identity', 'Your professional title and years of experience (true)', ''], ['Strengths', '2–3 skills most relevant to your target role', ''], ['Proof', 'One achievement or area of impact', ''], ['Direction', 'What you\'re looking for or bring next', '']]),
        Box('Formula', [Prose('[Title] with [X years] in [area], known for [strength 1] and [strength 2]. [Proof]. Seeking / ready to [direction].')], tone='soft'),
        Lines(5, 'Draft 1'), Lines(5, 'Final version', fill=True),
    ], 'Build')
    exp = lambda k: Box(f'Role {k}', [Fields(['Job title', 'Organisation, location', 'Dates'], cols=3), Table([('#', 0.3), ('Bullet (verb + context + result)', 5.7)], rows=0, rowh='0.36in', data=[[str(i), ''] for i in range(1, 5)])])
    tp('Experience section worksheet', [Prose('List roles in reverse chronological order. Put your strongest, most relevant bullet first.'), exp(1), exp(2), exp(3)], 'Build')
    tp('Skills section organizer', [
        Table([('Category', 1.5), ('Skills (only ones I can demonstrate)', 3.6), ('Matches job advert?', 0.9)], rows=0, rowh='0.58in', first_col_bold=True,
              data=[[c, '', ''] for c in ['Technical / tools', 'Job-specific', 'Languages', 'Certifications', 'Transferable', 'Other']]),
        Cols([Checklist(['Group related skills', 'Mirror the job advert\'s wording where accurate', 'Put the most relevant first', 'Keep it scannable — no paragraphs'], title='Tips', compact=True)],
             [Checklist(['Skills you can\'t back up', 'Outdated software (unless asked)', 'Generic words like "hard-working"', 'Rating bars or percentages'], title='Leave out', compact=True)]),
        Lines(4, 'My final skills section', fill=True),
    ], 'Build')
    tp('Education section organizer', [
        Table([('Qualification (exact name)', 1.9), ('Institution', 1.5), ('Year', 0.6), ('Grade (optional)', 0.8), ('Relevant details', 1.2)], rows=0, rowh='0.5in', title='Formal education', data=[['', '', '', '', ''] for _ in range(5)]),
        Table([('Course / certification', 2.2), ('Provider', 1.6), ('Year', 0.6), ('Relevance', 1.6)], rows=0, rowh='0.45in', title='Courses, certifications & training', data=[['', '', '', ''] for _ in range(6)]),
        Callout('List qualifications exactly as awarded. If a course is in progress, say so ("expected" plus the year). Never list qualifications you have not completed as complete.', 'Accuracy'),
    ], 'Build')
    tp('Career gap explanation worksheet', [
        Prose('Gaps are common — caring, study, health, relocation, redundancy or travel. A short, honest explanation is usually best.'),
        Fields(['Gap dates', 'Reason (for my own clarity)'], cols=2),
        Table([('Question', 2.2), ('My notes', 3.8)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[['What did I do or learn during this time?', ''], ['Any courses, volunteering or projects?', ''], ['Skills I kept or gained', ''], ['Why I\'m ready to return now', '']]),
        Box('Resume line (optional)', [Lines(2)], tone='soft'), Box('Interview explanation (2–3 sentences)', [Lines(3)]),
        Callout('You don\'t have to share private details. Keep it brief, honest and focused on your readiness now.', 'Tip'),
    ], 'Build')
    d.divider('Polish & Tailor', 'Review, customise and keep your achievements safe.', photo='rs6')
    tp('Resume review checklist', [
        Cols([Checklist(['Name and contact details correct', 'Professional email address', 'Summary tailored to the role', 'Reverse chronological order', 'Bullets start with action verbs', 'Results shown where possible', 'Every fact is true and checkable'], title='Content')],
             [Checklist(['1–2 pages (or as expected locally)', 'Consistent fonts, dates and spacing', 'Readable font size (10–12 pt)', 'No spelling or grammar errors', 'Saved as PDF unless told otherwise', 'File named Firstname_Lastname_Resume', 'Readable when printed in black & white'], title='Format')]),
        Cols([Checklist(['Keywords from the advert used truthfully', 'Most relevant achievements first', 'Irrelevant detail removed'], title='Tailoring', compact=True)],
             [Checklist(['Read aloud once', 'Asked someone to proofread', 'Checked links work'], title='Final checks', compact=True)]),
        Lines(4, 'Changes to make', fill=True),
    ], 'Polish')
    tp('Job-specific resume customization worksheet', [
        Fields(['Job title', 'Company', 'Closing date', 'Link'], cols=2),
        Table([('Requirement from the advert', 2.3), ('My matching evidence (true)', 2.5), ('Where on my resume', 1.2)], rows=0, rowh='0.64in', data=[['', '', ''] for _ in range(8)]),
        Fields(['Keywords to include', 'Summary changes', 'Bullets to move up', 'Bullets to remove'], cols=2),
    ], 'Tailor')
    tp('Resume achievement bank', [
        Prose('Keep every strong bullet here, so tailoring a resume takes minutes. Add new achievements as they happen.'),
        Table([('Bullet', 3.3), ('Role', 1.0), ('Skills tag', 1.0), ('Evidence', 0.7)], rows=18, rowh='0.42in'),
    ], 'Bank', more=[('Resume achievement bank (continued)', [Table([('Bullet', 3.3), ('Role', 1.0), ('Skills tag', 1.0), ('Evidence', 0.7)], rows=20, rowh='0.42in')])])

    d.divider('Sample Profiles', 'Five fictional professionals across different industries.', photo='rs2')
    for pr in PROFILES:
        d.page(f'Sample profile: {pr["name"]}', [
            Box(f'{pr["title"]} · {pr["industry"]} · {pr["loc"]}', [Prose(pr['summary'])], tone='soft'),
            Table([('Key skills', 6.0)], rows=0, rowh='minmax(0.3in,auto)', data=[[' · '.join(pr['skills'])]]),
            *[Box(f'{t} — {co} ({dates})', [Checklist(bl, compact=True)]) for t, co, dates, bl in pr['jobs']],
            Table([('Education & training', 6.0)], rows=0, rowh='minmax(0.3in,auto)', data=[[f'{q}, {i} ({y})'] for q, i, y in pr['edu']] + [[x] for x in pr['extra']]),
            Callout('Fictional profile for illustration. Notice how each bullet starts with a verb and adds context or a result.', 'Why it works'),
            Lines(4, 'Ideas I can adapt — using my own true experience', fill=True),
        ], kicker='Sample profile')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


# ---------- Resume layouts ----------
def jobs_html(jobs, ph=False):
    return ''.join(f'<div class="rz-j"><div class="rz-jh"><span>{esc(t)}</span><span>{esc(dt)}</span></div><div class="rz-co">{esc(co)}</div><ul>' + ''.join(f'<li>{esc(b)}</li>' for b in bl) + '</ul></div>' for t, co, dt, bl in jobs)


def edu_html(pr):
    return ''.join(f'<div class="rz-j"><div class="rz-jh"><span>{esc(q)}</span><span>{esc(y)}</span></div><div class="rz-co">{esc(i)}</div></div>' for q, i, y in pr['edu']) + ''.join(f'<div>{esc(x)}</div>' for x in pr['extra'])


def contact(pr):
    first = pr['name'].split()[0].lower()
    return f'{pr["loc"]} · {first}@example.com · 000 000 0000' if not pr.get('ph') else '[City, Country] · [email] · [phone] · [LinkedIn or portfolio]'


def layout(kind, pr):
    sk = '<div class="rz-sk">' + ''.join(f'<span>{esc(s)}</span>' for s in pr['skills']) + '</div>'
    if kind == 'classic':
        h = (f'<div class="rz"><h1>{esc(pr["name"])}</h1><div class="rz-t">{esc(pr["title"])}</div><div class="rz-c">{esc(contact(pr))}</div>'
             f'<h2>Professional summary</h2><div>{esc(pr["summary"])}</div><h2>Experience</h2>{jobs_html(pr["jobs"])}<h2>Skills</h2>{sk}<h2>Education & training</h2>{edu_html(pr)}</div>')
    elif kind == 'sidebar':
        h = (f'<div class="rz rz-side"><div class="rz-l"><h1>{esc(pr["name"])}</h1><div class="rz-t">{esc(pr["title"])}</div><div class="rz-c" style="margin-top:12px">{"<br>".join(esc(x) for x in contact(pr).split(" · "))}</div>'
             f'<h2>Skills</h2>{sk}<h2>Education</h2>{edu_html(pr)}</div><div class="rz-r"><h2 style="margin-top:0">Profile</h2><div>{esc(pr["summary"])}</div><h2>Experience</h2>{jobs_html(pr["jobs"])}</div></div>')
    else:
        h = (f'<div class="rz rz-min"><div class="rz-top"><div><h1>{esc(pr["name"])}</h1><div class="rz-t">{esc(pr["title"])}</div></div><div class="rz-c">{"<br>".join(esc(x) for x in contact(pr).split(" · "))}</div></div>'
             f'<h2>Summary</h2><div>{esc(pr["summary"])}</div><h2>Key skills</h2>{sk}<h2>Experience</h2>{jobs_html(pr["jobs"])}<h2>Education & training</h2>{edu_html(pr)}</div>')
    return h + ('<div class="rz-note">FICTIONAL SAMPLE</div>' if not pr.get('ph') else '')


def layout_docx(pr):
    def f(w):
        w.para(pr['name'], bold=True, size=20)
        w.para(pr['title'], bold=True, color=w.accent)
        w.para(contact(pr), size=9)
        w.heading('Professional summary', 2); w.para(pr['summary'])
        w.heading('Experience', 2)
        for t, co, dt, bl in pr['jobs']:
            w.para(f'{t} — {co}   |   {dt}', bold=True)
            for b in bl:
                w.para('• ' + b)
        w.heading('Skills', 2); w.para(' · '.join(pr['skills']))
        w.heading('Education & training', 2)
        for q, i, y in pr['edu']:
            w.para(f'{q}, {i} ({y})')
        for x in pr['extra']:
            w.para(x)
    return f


BLANK = dict(name='[Your Name]', title='[Target Job Title]', loc='', ph=True, summary='[2–4 lines: who you are, your strongest relevant skills, one proof point and what you are looking for. Use the Professional Summary Builder.]',
             skills=['[Skill]', '[Skill]', '[Skill]', '[Skill]', '[Skill]', '[Skill]'],
             jobs=[('[Job Title]', '[Organisation, Location]', '[Month Year – Month Year]', ['[Action verb + context + result]'] * 4),
                   ('[Job Title]', '[Organisation, Location]', '[Month Year – Month Year]', ['[Action verb + context + result]'] * 3),
                   ('[Job Title]', '[Organisation, Location]', '[Month Year – Month Year]', ['[Action verb + context + result]'] * 2)],
             edu=[('[Qualification]', '[Institution]', '[Year]')], extra=['[Certification or training]'])
LAYOUTS = [('classic', 'Classic single-column'), ('sidebar', 'Modern sidebar'), ('minimal', 'Clean minimal')]
SAMPLES = [('classic', 0), ('sidebar', 1), ('minimal', 2), ('classic', 3), ('sidebar', 4)]


def layouts_doc():
    d = Doc(P.info, 'Sample Resume Layouts', T, short='Sample Resume Layouts')
    d.cover('Sample *Resume* Layouts', 'Three clean layouts — shown with five fictional sample profiles and as blank templates.', photo='rs6', style='frame', kicker='The Resume Achievement Builder')
    d.page('How to use the layouts', [
        Steps([('Choose a layout', 'Classic suits most roles and applicant tracking systems; Sidebar is modern and visual; Minimal is compact and elegant.'), ('Open the Word file', 'Each blank layout and sample is in EDITABLE_FILES/Resume_Layouts_*.'),
               ('Replace placeholders', 'Replace everything in [square brackets] with your own true details from the workbook.'), ('Export as PDF', 'Save as PDF to keep formatting, unless the employer asks for Word.')]),
        Table([('Layout', 1.5), ('Best for', 2.6), ('Note', 1.9)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[['Classic single-column', 'Most roles; online application systems', 'Simplest to parse'], ['Modern sidebar', 'Creative, marketing, tech and visual roles', 'Word version uses a simple single column'], ['Clean minimal', 'Professional and senior roles', 'Fits a lot on one page']]),
        Callout('Some online application systems read single-column layouts more reliably. If in doubt, use Classic. The editable Word versions use simple, easy-to-edit formatting.', 'Applicant tracking systems'),
        Callout(NOTE, 'Important'),
    ], kicker='Layouts')
    k = 0
    for kind, lbl in LAYOUTS:
        k += 1
        d.custom(layout(kind, BLANK), cls='nofoot', docx_text=layout_docx(BLANK))
        d.pages[-1].title = f'Blank layout — {lbl}'; d.pages[-1].tid = k
    for kind, i in SAMPLES:
        k += 1
        pr = PROFILES[i]
        d.custom(layout(kind, pr), cls='nofoot', docx_text=layout_docx(pr))
        d.pages[-1].title = f'Sample — {pr["name"]} ({pr["industry"]})'; d.pages[-1].tid = k
    return d


SALES = dict(
    name='The Resume Achievement Builder', price='$11',
    tagline='Turn your real experience into stronger resume content — 18 guided worksheets, 100 action verbs, 50 bullet examples, 20 before-and-after rewrites and three sample resume layouts.',
    cover_text='THE RESUME ACHIEVEMENT BUILDER — 18 worksheets · 100 action verbs · 50 bullet examples · 20 before & after · Resume layouts',
    description="""Stop listing duties — start showing results. **The Resume Achievement Builder** guides you step by step from "I don't know what to write" to clear, honest, achievement-focused resume content.

**18 guided worksheets:** career history inventory · employment information · skills inventory · achievement discovery questions (20 prompts) · project achievement worksheet · responsibility vs achievement comparison · quantification worksheet · resume bullet writing framework · STAR achievement framework · professional summary builder · experience section worksheet · skills section organizer · education section organizer · career gap explanation worksheet · resume review checklist · job-specific customization worksheet · resume achievement bank — plus an action verb reference library.

**Reference library:** 100 action verbs in 10 groups · 50 original bullet examples across 10 fields · 20 before-and-after transformations · 5 fictional sample profiles (retail, technology, healthcare, logistics, creative).

**Sample resume layouts:** three clean designs (classic, modern sidebar, minimal) shown with sample profiles and as blank editable Word templates.

*Honesty first: this workbook helps you present real experience clearly. It never asks you to invent qualifications, achievements or numbers. All examples are fictional.*""",
    customer='Job seekers, career changers, graduates and professionals updating their resume who struggle to describe their achievements.',
    benefits=['Remember achievements you\'d forgotten', 'Turn duties into results', 'Quantify honestly', 'Choose accurate, strong verbs', 'Write bullets with a clear formula', 'Build a summary that fits the role',
              'Explain career gaps calmly', 'Tailor your resume in minutes', 'Keep an achievement bank for the future', 'Start from clean resume layouts'],
    included=['Resume Achievement Builder workbook (PDF, Letter & A4 + fillable)', '18 worksheets as separate editable DOCX files', 'Sample Resume Layouts (PDF) — 3 layouts, 5 samples', 'Editable resume layouts (DOCX)', 'Quick-Start Guide'],
    how=['Gather your history and skills.', 'Discover achievements with guided questions.', 'Quantify and write bullets with the ACR formula.', 'Build each resume section.', 'Tailor for each job and save your best bullets.'],
    faq=[('Will this write my resume for me?', 'It guides you to write it yourself, with frameworks, examples and layouts — using only your true experience.'), ('Can I copy the example bullets?', 'Use them to see structure, then rewrite with your own real details and numbers.'),
         ('Does it work outside the US?', 'Yes — it uses "resume" but works equally for CVs in the UK, Canada and Australia. Check local conventions on length and photos.'),
         ('Are the layouts ATS-friendly?', 'The classic single-column layout is the simplest for applicant tracking systems. The Word versions use simple formatting.'), ('Can I edit everything?', 'Yes — all worksheets and layouts are editable Word files.')],
    alt_titles=['Resume Bullet Point Workbook', 'Achievement-Based Resume Workbook', 'Resume Writing Workbook & Templates', 'Accomplishments Resume Builder', 'Resume Rewrite Kit'],
    keywords=['resume writing', 'resume template', 'resume action verbs', 'resume bullet points', 'cv writing', 'job search printable', 'career workbook', 'resume tips', 'achievement resume', 'professional summary'],
    pins=['100 resume action verbs', 'Turn duties into achievements', 'Before & after resume bullets', 'The ACR formula for resume bullets', 'How to quantify your resume honestly', 'Write a professional summary in 4 steps',
          'How to explain a career gap', 'Resume review checklist', 'Tailor your resume for every job', 'Clean resume layouts'],
    carousels=['Duty → achievement in 3 steps', '10 resume verbs to replace "responsible for"', '5 before & after bullets', 'Quantify without exaggerating', 'Inside the Resume Achievement Builder'],
    ads=['Before/after bullet: "Same job. Stronger story."', 'Verb library: "100 verbs that show impact."', 'Workbook spread: "Find achievements you forgot."', 'Layouts: "Clean layouts, ready to edit."', 'Checklist: "Send it with confidence."'],
    hooks=['Is your resume just a list of duties?', 'Replace "responsible for" today.', 'You\'ve achieved more than you think.', 'Numbers make bullets stronger — honestly.', 'Tailor your resume in 10 minutes.'],
    upsells=['Ultimate Interview Preparation Workbook (Product 23)', 'Job Search Command Center (Product 22)', 'Bundle: Career Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Resume_Achievement_Builder', 'Resume Achievement Builder workbook', docx=True, docx_desc='Full workbook in one editable Word file', fillable=True)
    rl = layouts_doc()
    P.add_doc(rl, 'Sample_Resume_Layouts', 'Sample resume layouts (3 layouts, 5 fictional samples)', docx=False, fillable=False)
    qs = quickstart(P, T, 'Welcome! Work through the worksheets in order, then build your resume in one of the layouts.',
                    [('Gather', 'History, details, skills.'), ('Discover', 'Achievement questions and projects.'), ('Strengthen', 'Quantify, verbs, bullets.'), ('Build', 'Summary, experience, skills, education.'), ('Tailor', 'Checklist, customisation, bank.')],
                    [('Resume_Achievement_Builder_*.pdf', 'Workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Worksheets_US_LETTER / A4', '18 editable worksheets'), ('Sample_Resume_Layouts_*.pdf', 'Layouts & samples'), ('Resume_Layouts_US_LETTER / A4', 'Editable resume layouts')],
                    tips=['Use only true information', 'Verb + context + result', 'Numbers you can support', 'Tailor every time', 'Proofread aloud'], photo='rs2')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, wb, 'Worksheets', 'tid', 'Worksheet')
    individual_docx(P, rl, 'Resume_Layouts', 'tid', 'Resume layout')
    pg = wb.find
    pv = Previews(P, T, ['rs2', 'rs4', 'rs6'], P.path('PDF', 'Resume_Achievement_Builder_US_LETTER.pdf'),
                  [pg('20 before-and-after transformations'), pg('Action verb reference'), pg('Resume bullet writing framework'), pg('Achievement discovery questions'), pg('Quantification worksheet'), pg('Professional summary builder'),
                   pg('Responsibility versus achievement'), pg('Sample profile: Maya'), pg('Resume achievement bank')],
                  ['18 worksheets', '100 action verbs', '50 bullet examples', 'Resume layouts'],
                  ['Career history & employment details', 'Skills inventory', '20 achievement discovery questions', 'Project & STAR frameworks', 'Responsibility vs achievement', 'Quantification worksheet', '100 action verbs',
                   '50 bullet examples', '20 before & after rewrites', 'Summary, experience, skills & education builders', 'Career gap worksheet', 'Review checklist & tailoring', '3 resume layouts + 5 samples'],
                  labels={pg('20 before-and-after transformations'): 'Before & after', pg('Action verb reference'): '100 action verbs', pg('Resume bullet writing framework'): 'Bullet formula', pg('Achievement discovery questions'): 'Discovery questions',
                          pg('Quantification worksheet'): 'Quantify', pg('Professional summary builder'): 'Summary builder', pg('Responsibility versus achievement'): 'Duty vs achievement', pg('Sample profile: Maya'): 'Sample profile',
                          pg('Resume achievement bank'): 'Achievement bank', 'use_head': 'Show what you achieved', 'use_sub': 'Guided worksheets, examples and clean layouts — using only your real experience.',
                          'files': [('PDF', 'Workbook — Letter & A4'), ('DOCX', '18 editable worksheets'), ('PDF', 'Sample resume layouts'), ('DOCX', 'Editable resume layouts')]},
                  xlsx_slides=[('Sample resume layouts', 'Three clean layouts, ready to edit', 'Classic, modern sidebar and minimal — shown with fictional sample profiles and as blank Word templates.',
                                pages_mock(P.path('PDF', 'Sample_Resume_Layouts_US_LETTER.pdf'), [6, 7, 8]))])
    pv.build()
    finish(P, 'A guided resume workbook with 18 worksheets, 100 action verbs, 50 bullet examples, 20 before-and-after transformations, 5 fictional sample profiles and three sample resume layouts (PDF + editable Word).',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/Resume_Achievement_Builder_*.pdf` (or the fillable PDF / Word worksheets).\n3. Build your resume from `EDITABLE_FILES/Resume_Layouts_*`.', SALES, extra=NOTE)


def pages_mock(pdf, pages):
    import fitz, base64
    doc = fitz.open(pdf)
    imgs = [base64.b64encode(doc[p - 1].get_pixmap(dpi=130).tobytes('png')).decode() for p in pages]
    return '<div style="display:flex;gap:18px">' + ''.join(f'<img src="data:image/png;base64,{b}" style="width:390px;border-radius:6px;box-shadow:0 10px 30px rgba(0,0,0,.15)">' for b in imgs) + '</div>'


if __name__ == '__main__':
    build()
