from products.common import *
from products.p23_data import CATS, Q, EXAMPLES, ASK, FOLLOW

CSS = '''.iq-q{border:1px solid var(--line);border-left:4px solid var(--c);border-radius:8px;padding:8px 12px 6px;margin-bottom:8px;break-inside:avoid}
.iq-t{display:flex;gap:10px;align-items:baseline}.iq-n{font-family:var(--head);color:var(--c);font-weight:700;font-size:11pt;min-width:26px}
.iq-qq{font-family:var(--head);font-size:11pt;font-weight:600;color:var(--ink);line-height:1.3}
.iq-g{display:grid;grid-template-columns:1.55in 1fr;gap:2px 10px;margin:5px 0 0 36px;font-size:8.3pt;line-height:1.38}
.iq-g b{color:var(--muted);font-size:6.8pt;letter-spacing:.12em;text-transform:uppercase;font-weight:700;padding-top:1px}
.raw:has(.iq-qs){display:flex;flex-direction:column;min-height:0}.iq-qs{flex:1;display:flex;flex-direction:column;min-height:0}.iq-qs .iq-q{flex:1;display:flex;flex-direction:column}
.iq-ln{flex:1;margin:5px 0 0 36px;min-height:0.4in;background:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.2in + 1px)}
.iq-ex{display:flex;flex-direction:column;gap:7px}.iq-exh{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid var(--accent);padding-bottom:4px}
.iq-exq{font-family:var(--head);font-size:13pt;font-weight:600}.iq-exp{font-size:7.5pt;color:var(--accent);letter-spacing:.1em;text-transform:uppercase;font-weight:700;text-align:right;max-width:2.4in}
.iq-exa{font-size:9.2pt;line-height:1.55;background:var(--soft);border-radius:10px;padding:10px 14px}
.iq-exw{font-size:8.3pt;color:var(--muted)}.iq-exw b{color:var(--ink)}
.raw:has(.iq-fill){display:flex;flex-direction:column;min-height:0}.iq-fill{flex:1;display:flex;flex-direction:column;gap:14px;min-height:0}
.iq-fill .iq-ex{flex:1}.iq-mine{flex:1;min-height:0.6in;border-top:1px dashed var(--line);padding-top:4px;font-size:6.8pt;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:700;background:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.28in + 1px);background-position:0 0.14in}
.iq-c{height:100%;border-radius:12px;border:1.3px solid var(--c);display:flex;flex-direction:column;overflow:hidden;background:#fff}
.iq-ch{background:var(--c);color:#fff;padding:6px 12px;display:flex;justify-content:space-between;align-items:center}.iq-ch span:first-child{font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;font-weight:700}
.iq-ch span:last-child{font-family:var(--head);font-size:12pt;font-weight:600}
.iq-cb{padding:10px 14px 6px;font-family:var(--head);font-size:12pt;line-height:1.32;color:var(--ink);font-weight:600}
.iq-cf{margin-top:auto;padding:6px 14px 10px;font-size:7.4pt;line-height:1.38;color:var(--muted);border-top:1px dashed var(--line)}.iq-cf b{color:var(--c);font-size:6.6pt;letter-spacing:.12em;text-transform:uppercase}
'''
T0 = Theme(head='Fraunces', body='Inter', paper='#FFFFFF', ink='#1F1B2E', muted='#6B6680', accent='#6A3FC8', accent2='#E9A23B',
           soft='#F3EFFC', line='#E1DAF3', header='left', cb='round', head_weight=600, radius='10px', head_track='-0.01em', body_size='9.5pt')
T = Theme(**{**T0.__dict__, 'extra_css': CSS})
COL = ['#6A3FC8', '#2D6FD6', '#0F8A7E', '#2E8B4E', '#B4662A', '#C2413B', '#A6378F', '#4B5BC9', '#8A6A1E', '#3F4A5C']
P = Product(23, '23_ULTIMATE_INTERVIEW_PREPARATION_WORKBOOK', 'The Ultimate Interview Preparation Workbook',
            '100 original interview questions with answer frameworks, 20 complete example answers, STAR worksheets, mock interview scorecards and printable question cards.', T, '$12', 'Career & Education')
NOTE = 'This workbook helps you prepare and practise. It cannot guarantee a job offer. Example answers are fictional illustrations — always answer with your own real experience.'
NUM = {}
k = 0
for c in CATS:
    for q in Q[c]:
        k += 1
        NUM[(c, q[0])] = k


def q_html(n, q, col):
    qq, why, fw, tip = q
    return (f'<div class="iq-q" style="--c:{col}"><div class="iq-t"><span class="iq-n">{n:03d}</span><span class="iq-qq">{esc(qq)}</span></div>'
            f'<div class="iq-g"><b>They want to know</b><span>{esc(why)}</span><b>Answer framework</b><span>{esc(fw)}</span><b>Tip</b><span>{esc(tip)}</span><b>My key points</b><span></span></div><div class="iq-ln"></div></div>')


def q_docx(items):
    def f(w):
        for n, q in items:
            w.heading(f'{n:03d}. {q[0]}', 3)
            w.para(f'They want to know: {q[1]}')
            w.para(f'Answer framework: {q[2]}')
            w.para(f'Tip: {q[3]}')
            w.para('My key points: ______________________________________________')
    return f


def ex_html(i, e):
    q, who, a, why = e
    return (f'<div class="iq-ex"><div class="iq-exh"><span class="iq-exq">{i:02d}. {esc(q)}</span><span class="iq-exp">{esc(who)}</span></div>'
            f'<div class="iq-exa">{esc(a)}</div><div class="iq-exw"><b>Why it works:</b> {esc(why)}</div><div class="iq-mine">My version — key points</div></div>')


def workbook():
    d = Doc(P.info, 'The Ultimate Interview Preparation Workbook', T, short='Interview Preparation Workbook')
    d.cover('The Ultimate *Interview* Preparation Workbook', 'Prepare structured answers, practise with purpose and walk in confident.', photo='iv2', style='split', kicker='Workbook', badge='100 questions')
    d.page('How to use this workbook', [
        Lead('Good interviews are rarely improvised. This workbook helps you understand the role, build a bank of real stories, and practise answering clearly — so on the day you can focus on the conversation.'),
        Steps([('Research', 'Understand the company and the role (Part 1).'), ('Build your material', 'Introduction, strengths, weaknesses and STAR stories.'), ('Practise', 'Work through the 100 questions and frameworks (Part 2) and study the 20 example answers (Part 3).'),
               ('Rehearse', 'Run mock interviews with the scorecard and feedback sheet (Part 4).'), ('Reflect & follow up', 'Reflect after every interview and send a thank-you email.')]),
        Table([('Time before interview', 1.6), ('Focus', 4.4)], rows=0, rowh='0.36in', first_col_bold=True, title='Suggested plan',
              data=[['1 week+', 'Research, role analysis, introduction, STAR story bank'], ['3–5 days', 'Practise the most likely questions out loud; 1 mock interview'], ['1–2 days', 'Questions to ask, logistics, confidence checklist'], ['On the day', 'Review your one-page summary, arrive early, breathe'], ['Afterwards', 'Thank-you email, reflection, update your story bank']]),
        Callout(NOTE, 'Honest note'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Practice sheet {n[0]:02d} · {kicker}')
            d.pages[-1].tid = n[0]

    d.divider('Part 1 · Prepare', 'Research, self-knowledge and the STAR method.', photo='iv1')
    d.page('Interview preparation guide', [
        Prose('Interviewers usually want to answer three questions: Can you do the job? Will you do it well and with enthusiasm? Will you fit in with the team? Every part of your preparation should help you answer these clearly.'),
        Cols([Box('Common interview formats', [Table([('Format', 1.1), ('How to prepare', 1.9)], rows=0, rowh='minmax(0.3in,auto)', first_col_bold=True,
                                                     data=[['Phone screen', 'Short answers; notes in front of you; quiet room'], ['Video', 'Test tech; light from the front; look at the camera'], ['In person', 'Plan route; arrive 10 minutes early'],
                                                           ['Panel', 'Address everyone; note names and roles'], ['Competency', 'STAR stories mapped to the listed skills'], ['Case / task', 'Think aloud; clarify; structure your answer']])])],
             [Box('What interviewers listen for', [Checklist(['Clear, structured answers', 'Specific examples, not generalities', 'Your role ("I"), not just the team\'s', 'Results and learning', 'Genuine interest in the role', 'Honesty and self-awareness', 'Good questions at the end'], compact=True)])]),
        Box('The 4-step preparation method', [Steps([('Decode the role', 'List the 5–6 skills the job description emphasises.'), ('Map your evidence', 'Match a STAR story to each skill.'), ('Practise out loud', 'Say answers aloud, record yourself, refine.'), ('Rehearse the whole', 'Run a full mock interview and score it.')])], tone='soft'),
    ], kicker='Part 1 · Prepare')
    d.page('Interview preparation guide (continued)', [
        Cols([Box('Body language & voice', [Checklist(['Sit upright, relaxed shoulders', 'Natural eye contact (camera on video)', 'Pause before answering — it\'s fine', 'Slow down slightly; vary your tone', 'Smile when it\'s natural'], compact=True)])],
             [Box('Answer length guide', [Table([('Question type', 1.5), ('Aim for', 1.2)], rows=0, rowh='0.3in', first_col_bold=True, data=[['Introduction', '60–90 sec'], ['Behavioural (STAR)', '1.5–2 min'], ['Simple factual', '20–40 sec'], ['Closing statement', '30 sec']])])]),
        Box('If you go blank', [Prose('It happens to everyone. Say: "That\'s a good question — let me think for a moment." Take a breath, pick the closest story from your bank and use the framework. You can also ask the interviewer to repeat or rephrase the question.')], tone='soft'),
        Box('If you don\'t have a direct example', [Prose('Be honest, then bridge: "I haven\'t faced exactly that, but a similar situation was…" or explain step by step how you would approach it.')]),
        Table([('Avoid', 2.6), ('Do instead', 3.4)], rows=0, rowh='0.36in', title='Common pitfalls',
              data=[['Criticising past employers', 'Focus on what you learned and want next'], ['Rambling answers', 'Use a framework and stop at the result'], ['"We did…" for everything', 'Explain your specific actions'], ['Memorised scripts', 'Memorise key points, not every word'], ['No questions at the end', 'Prepare 3–5 thoughtful questions']]),
    ], kicker='Part 1 · Prepare')
    tp('Company research worksheet', [
        Fields(['Company', 'Website', 'Industry', 'Size & locations', 'Interview date', 'Interviewer(s)'], cols=2),
        Table([('Area', 1.6), ('What I found', 4.4)], rows=0, rowh='0.58in', first_col_bold=True,
              data=[[a, ''] for a in ['Products / services', 'Customers they serve', 'Mission & values', 'Recent news, launches or projects', 'Competitors & market', 'Culture clues (website, social, reviews)', 'Likely challenges', 'Why I want to work here', 'How I could add value']]),
    ], 'Prepare')
    tp('Role analysis worksheet', [
        Fields(['Job title', 'Team / department', 'Reports to', 'Key purpose of the role'], cols=2),
        Table([('Requirement / skill', 1.8), ('Priority (H/M/L)', 0.8), ('My evidence or STAR story', 2.6), ('Strength 1–5', 0.8)], rows=0, rowh='0.5in', data=[['', '', '', ''] for _ in range(10)]),
        Cols([Box('Likely questions based on this role', [Lines(4)])], [Box('Gaps & how I will address them', [Lines(4)])]),
    ], 'Prepare')
    tp('Personal introduction builder', [
        Prose('Your answer to "Tell me about yourself" sets the tone. Build it from three short parts, then join them into a 60–90 second answer.'),
        Table([('Part', 1.3), ('Prompt', 2.2), ('My notes', 2.5)], rows=0, rowh='0.9in', first_col_bold=True,
              data=[['Present', 'Your current role or situation and main focus', ''], ['Past', '1–2 experiences or achievements that led you here', ''], ['Future', 'Why this role is the logical next step', ''], ['Hook', 'One memorable detail or strength', '']]),
        Box('My full introduction', [Lines(6)], tone='soft'),
        Fields(['Time when spoken aloud', 'Version for networking (20 seconds)'], cols=2),
    ], 'Prepare')
    tp('Strengths and weaknesses worksheet', [
        Table([('Strength', 1.4), ('Evidence / example', 2.6), ('Why it matters for this role', 2.0)], rows=0, rowh='0.62in', title='My top strengths', data=[['', '', ''] for _ in range(5)]),
        Table([('Weakness (genuine)', 1.4), ('Impact it had', 1.5), ('What I\'m doing about it', 1.8), ('Progress', 1.3)], rows=0, rowh='0.62in', title='Areas I\'m developing', data=[['', '', '', ''] for _ in range(3)]),
        Callout('Choose a real weakness that is not essential to the role, and spend most of your answer on the steps you are taking and the progress you have made.', 'Tip'),
    ], 'Prepare')
    d.page('The STAR method explained', [
        Lead('STAR gives behavioural answers a clear shape, so the interviewer can follow your story and see what you did.'),
        Table([('Letter', 0.6), ('Means', 1.0), ('What to include', 2.9), ('Share of answer', 1.0)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[['S', 'Situation', 'Brief context: where, when, what was going on', '~15%'], ['T', 'Task', 'Your responsibility or the goal', '~10%'], ['A', 'Action', 'What YOU did, step by step, and why', '~50%'], ['R', 'Result', 'The outcome — numbers if genuine — plus what you learned', '~25%']]),
        Box('Example (short)', [Raw('<div style="font-size:9pt;line-height:1.55"><b>S:</b> Our team\'s monthly report took three days to compile. <b>T:</b> I was asked to speed it up. <b>A:</b> I mapped each step, found two manual copy-paste stages and built a simple template that pulled the data automatically. I trained two colleagues to use it. <b>R:</b> The report now takes one day, and the team uses the saved time for analysis.</div>', docx_text=lambda w: w.para('S: Our team\'s monthly report took three days to compile. T: I was asked to speed it up. A: I mapped each step, found two manual copy-paste stages and built a simple template that pulled the data automatically. I trained two colleagues to use it. R: The report now takes one day, and the team uses the saved time for analysis.'))], tone='soft'),
        Cols([Checklist(['Pick a specific, single example', 'Keep the situation brief', 'Use "I" for your actions', 'Finish with a clear result', 'Add the lesson learned'], title='Do', compact=True)],
             [Checklist(['Tell a vague, general story', 'Spend half the time on context', 'Hide behind "we"', 'Stop without a result', 'Invent or exaggerate details'], title='Avoid', compact=True)]),
        Lines(4, 'Try it: outline one of your own stories in four lines (S / T / A / R)', fill=True),
    ], kicker='Part 1 · Prepare')
    star = lambda k: Box(f'STAR story {k}', [Fields(['Story title', 'Skills it shows'], cols=2), Table([('Part', 0.9), ('Notes', 5.1)], rows=0, rowh='0.52in', first_col_bold=True, data=[['Situation', ''], ['Task', ''], ['Action', ''], ['Result', '']])])
    tp('STAR answer-building worksheet', [star(1), star(2)], 'STAR', more=[(f'STAR answer-building worksheet ({k})', [star(2 * k - 1), star(2 * k)]) for k in range(2, 6)])
    tp('STAR story bank — skills map', [
        Prose('Map each story to the skills it demonstrates. Aim to cover every major skill in the job description with at least one story.'),
        Table([('Story', 1.6), *[(s, 0.43) for s in ['Team', 'Lead', 'Problem', 'Conflict', 'Adapt', 'Pressure', 'Initiative', 'Mistake', 'Customer']]], rows=0, rowh='0.46in', check_cols=set(range(1, 10)), data=[['', *[''] * 9] for _ in range(12)]),
        Callout('A strong story can often answer several questions — practise adapting its focus.', 'Tip'),
    ], 'STAR')

    d.divider('Part 2 · 100 Interview Questions', 'Original questions in 10 categories, each with an answer framework.', photo='iv5')
    d.page('How to use the question bank', [
        Prose('The 100 questions below are written to apply across industries and levels. For each one you\'ll see what the interviewer is really trying to learn, a framework for structuring your answer, and a practical tip.'),
        Table([('#', 0.6), ('Category', 1.7), ('Focus', 3.7)], rows=0, rowh='0.33in', first_col_bold=False,
              data=[[f'{i * 10 + 1:03d}–{i * 10 + 10:03d}', c, f] for i, (c, f) in enumerate(zip(CATS, ['Introductions, motivation and fit', 'Real examples of past behaviour', 'Thinking, analysis and decisions', 'Collaboration and contribution', 'Leading people and projects', 'Disagreements and difficult conversations',
                                                                                                     'Change, ambiguity and learning', 'Goals, moves and growth', 'Hypothetical "what would you do" scenarios', 'Wrapping up strongly']))]),
        Steps([('Read', 'Read the question and what they want to know.'), ('Choose', 'Pick a story or point from your bank.'), ('Structure', 'Use the framework.'), ('Say it aloud', 'Practise out loud and time yourself.'), ('Note', 'Write key points — not a script.')]),
    ], kicker='Part 2 · Questions')
    for ci, c in enumerate(CATS):
        qs = [(NUM[(c, q[0])], q) for q in Q[c]]
        for h, (s0, s1) in enumerate([(0, 4), (4, 7), (7, 10)]):
            part = qs[s0:s1]
            d.page(f'{c} questions' + ('' if h == 0 else f' ({h + 1})'), [Raw('<div class="iq-qs">' + ''.join(q_html(nn, q, COL[ci]) for nn, q in part) + '</div>', fill=True, docx_text=q_docx(part))], kicker=f'Part 2 · {ci + 1:02d} {c}')

    d.divider('Part 3 · 20 Example Answers', 'Fully written answers to learn from — then make your own.', photo='iv4')
    d.page('How to use the example answers', [
        Prose('These 20 answers show the frameworks in action. They are fictional and written for different roles and levels so you can see how structure stays the same while the content changes.'),
        Table([('#', 0.35), ('Question', 3.25), ('Example persona', 2.4)], rows=0, rowh='minmax(0.28in,auto)', data=[[f'{i + 1:02d}', e[0], e[1]] for i, e in enumerate(EXAMPLES)]),
        Callout('Never memorise or copy these answers. Use them to see structure and level of detail, then write your own using real experience.', 'Important'),
    ], kicker='Part 3 · Examples')
    for i in range(0, 20, 2):
        pair = EXAMPLES[i:i + 2]
        d.page(f'Example answers {i + 1}–{i + 2}', [Raw(f'<div class="iq-fill">{"".join(ex_html(i + 1 + j, e) for j, e in enumerate(pair))}</div>', fill=True,
                                                         docx_text=lambda w, pair=pair, i=i: [(w.heading(f'{i + 1 + j:02d}. {e[0]} ({e[1]})', 3), w.para(e[2]), w.para('Why it works: ' + e[3]), w.para('My version: ______________________________')) for j, e in enumerate(pair)])],
               kicker='Part 3 · Example answers')

    d.divider('Part 4 · Practise, Perform, Reflect', 'Mock interviews, questions to ask, follow-up and confidence.', photo='iv3')
    tp('Questions to ask an interviewer', [
        *[Box(cat, [Checklist(qs, compact=True)]) for cat, qs in list(ASK.items())[:3]],
    ], 'Questions', more=[('Questions to ask an interviewer (continued)', [*[Box(cat, [Checklist(qs, compact=True)]) for cat, qs in list(ASK.items())[3:]],
                                                                            Box('My top 5 questions for this interview', [Table([('#', 0.4), ('Question', 5.6)], rows=0, rowh='0.42in', data=[[str(i), ''] for i in range(1, 6)])], tone='soft'),
                                                                            Callout('Avoid asking about salary, holidays or benefits in the first interview unless the interviewer raises them — save those for when an offer is being discussed.', 'Tip')])])
    tp('Mock interview scorecard', [
        Fields(['Candidate', 'Practice partner', 'Date', 'Role practised'], cols=2),
        Table([('Question asked', 2.2), ('Structure', 0.6), ('Specific', 0.6), ('Result', 0.6), ('Delivery', 0.6), ('Total /20', 0.6), ('Notes', 0.8)], rows=0, rowh='0.48in', data=[['', '', '', '', '', '', ''] for _ in range(8)]),
        Table([('Score', 0.6), ('Meaning', 5.4)], rows=0, rowh='0.26in', first_col_bold=True, title='Scoring guide (1–5 per column)', data=[['1', 'Missing or unclear'], ['3', 'Present but could be stronger'], ['5', 'Clear, specific and convincing']]),
    ], 'Mock interview', more=[('Mock interview scorecard — overall impression', [
        Table([('Area', 2.2), ('1', 0.5), ('2', 0.5), ('3', 0.5), ('4', 0.5), ('5', 0.5), ('Comment', 1.3)], rows=0, rowh='0.46in', first_col_bold=True, check_cols={1, 2, 3, 4, 5},
              data=[[a, '', '', '', '', '', ''] for a in ['Introduction', 'Eye contact & body language', 'Pace and clarity', 'Use of examples', 'Enthusiasm', 'Knowledge of company', 'Questions asked', 'Closing']]),
        Cols([Box('Strongest moments', [Lines(5)])], [Box('Top 3 improvements', [Lines(5)])]),
        Fields(['Overall score /40', 'Next practice date'], cols=2)])])
    tp('Interview feedback sheet', [
        Fields(['Company', 'Role', 'Interview date', 'Stage', 'Feedback from', 'Date received'], cols=2),
        Table([('Feedback point', 2.6), ('Positive / development', 1.2), ('My action', 2.2)], rows=0, rowh='0.55in', data=[['', '', ''] for _ in range(7)]),
        Box('Questions I\'d like to ask about the feedback', [Lines(3)], tone='soft'),
    ], 'Feedback')
    tp('Post-interview reflection', [
        Fields(['Company', 'Role', 'Date', 'How I felt (1–5)'], cols=2),
        Table([('Question', 2.4), ('Reflection', 3.6)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[q, ''] for q in ['Which answers went well?', 'Which answers would I improve, and how?', 'Questions I didn\'t expect', 'What I learned about the role and team', 'Do I still want this role? Why?', 'Next steps and timeline given']]),
        Checklist(['Thank-you email sent', 'Notes saved', 'Story bank updated', 'Follow-up date added to my calendar'], title='After-interview actions', cols=2),
    ], 'Reflection')
    fb = lambda t, b: Box(t, [Raw(f'<div style="white-space:pre-wrap;font-size:8.5pt;line-height:1.45">{esc(b)}</div>', docx_text=lambda w, b=b: [w.para(x) for x in b.split("\n")])], tone='soft')
    tp('Follow-up email templates', [Prose('Original templates — personalise each one and replace everything in [brackets].'), *[fb(t, b) for t, b in FOLLOW[:3]]], 'Follow-up',
       more=[('Follow-up email templates (continued)', [*[fb(t, b) for t, b in FOLLOW[3:]], Lines(6, 'Notes for my follow-up', fill=True)])])
    tp('Interview confidence preparation checklist', [
        Cols([Checklist(['Company research complete', 'Role analysis complete', 'Introduction practised aloud', '6–8 STAR stories ready', 'Answers to likely questions practised', 'Salary range researched', '3–5 questions to ask ready', 'One mock interview completed'], title='Preparation')],
             [Checklist(['Outfit chosen and ready', 'Route / tech tested', 'Copies of CV, notes, pen', 'Interviewer names noted', 'Good sleep and a proper meal', 'Arrive / log in 10 minutes early', 'Phone on silent', 'Water nearby'], title='Logistics & self-care')]),
        Box('Confidence boosters', [Table([('Prompt', 2.2), ('My answer', 3.8)], rows=0, rowh='0.5in', first_col_bold=True,
                                          data=[['Three achievements I\'m proud of', ''], ['Why I\'m a strong fit', ''], ['What I\'ll remind myself if I feel nervous', ''], ['How I\'ll celebrate afterwards', '']])], tone='soft'),
    ], 'Confidence')
    tp('One-page interview summary', [
        Prose('Fill this in the day before and read it just before you go in.'),
        Fields(['Company & role', 'Date / time / place or link', 'Interviewer(s)'], cols=1),
        Cols([Box('Three reasons I want this role', [Lines(3)]), Box('My top 3 selling points', [Lines(3)])], [Box('STAR stories to use', [Lines(3)]), Box('Questions I\'ll ask', [Lines(3)])]),
        Box('My closing statement', [Lines(3)], tone='soft'),
    ], 'Summary')
    tp('Question practice tracker', [
        Table([('#', 0.45), ('Category', 1.5), ('Practised', 0.7), ('Confident', 0.7), ('Notes', 2.65)], rows=0, rowh='0.36in', first_col_bold=True, check_cols={2, 3},
              data=[[f'{i * 10 + 1:03d}–{i * 10 + 10:03d}', c, '', '', ''] for i, c in enumerate(CATS)]),
        Table([('Question # / text', 3.0), ('Times practised', 0.9), ('Confidence 1–5', 0.9), ('Next step', 1.2)], rows=0, rowh='0.36in', title='Priority questions for my next interview', data=[['', '', '', ''] for _ in range(11)]),
    ], 'Practice')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


def card_html(c):
    return (f'<div class="iq-c" style="--c:{c["col"]}"><div class="iq-ch"><span>{esc(c["cat"])}</span><span>{c["n"]:03d}</span></div>'
            f'<div class="iq-cb">{esc(c["q"])}</div><div class="iq-cf"><b>Framework</b><br>{esc(c["fw"])}</div></div>')


def cards_doc():
    d = Doc(P.info, '100 Interview Question Cards', T, short='Question Cards')
    d.cover('100 Interview *Question* Cards', 'Print, cut and shuffle for realistic practice — alone or with a partner.', photo='iv6', style='frame', kicker='The Ultimate Interview Preparation Workbook')
    d.page('How to use the question cards', [
        Steps([('Print', 'Print at 100% scale on card stock or heavy paper. Eight cards per page.'), ('Cut', 'Cut along the faint dashed lines.'), ('Shuffle', 'Mix the categories, or pick a category to focus on.'),
               ('Answer aloud', 'Draw a card and answer out loud, using the framework on the card.'), ('Score', 'Have a partner score you with the mock interview scorecard.')]),
        Table([('Game', 1.4), ('How it works', 4.6)], rows=0, rowh='0.42in', first_col_bold=True, title='Practice games',
              data=[['Rapid five', 'Draw 5 cards; 2 minutes per answer; no notes'], ['Panel mode', 'Two partners take turns asking; you address both'], ['Curveball', 'Partner adds a follow-up: "Why?", "What would you do differently?"'], ['Category sprint', 'Answer all 10 cards from one category in one session'], ['Daily card', 'One card a day, recorded on your phone and reviewed']]),
        Raw('<div style="font-size:7pt;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--muted);margin:4px 0 6px">Colour key</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px 18px">'
            + ''.join(f'<div style="display:flex;align-items:center;gap:8px;font-size:9pt"><span style="width:0.42in;height:0.16in;border-radius:4px;background:{COL[i]}"></span><b style="min-width:0.7in">{i * 10 + 1:03d}–{i * 10 + 10:03d}</b>{esc(c)}</div>' for i, c in enumerate(CATS)) + '</div>',
            docx_text=lambda w: [w.para(f'{i * 10 + 1:03d}–{i * 10 + 10:03d}: {c}') for i, c in enumerate(CATS)]),
    ], kicker='Question cards')
    cs = []
    for ci, c in enumerate(CATS):
        for q in Q[c]:
            n_ = NUM[(c, q[0])]
            cs.append(dict(n=n_, cat=c, q=q[0], fw=q[2], col=COL[ci], docx=(lambda n_=n_, c=c, q=q: (lambda w: (w.heading(f'{n_:03d} · {c}', 3), w.para(q[0]), w.para('Framework: ' + q[2]))))()))
    d.cards(cs, card_html, per=8)
    return d


SALES = dict(
    name='The Ultimate Interview Preparation Workbook', price='$12',
    tagline='100 original interview questions with answer frameworks, 20 fully written example answers, STAR worksheets, mock interview scorecards and printable question cards.',
    cover_text='THE ULTIMATE INTERVIEW PREPARATION WORKBOOK — 100 questions · Answer frameworks · 20 example answers · STAR worksheets · Question cards',
    description="""Walk into your next interview prepared. **The Ultimate Interview Preparation Workbook** helps you research the role, build a bank of real stories and practise answering clearly and confidently.

**Inside the workbook (70+ pages):**
• Interview preparation guide — formats, what interviewers listen for, pitfalls, what to do if you go blank
• Company research and role analysis worksheets
• Personal introduction builder and strengths & weaknesses worksheet
• The STAR method explained, with 10 STAR answer-building worksheets and a skills map
• **100 original interview questions** in 10 categories — general, behavioural, problem-solving, teamwork, leadership, conflict resolution, adaptability, career development, situational and closing
• **An answer framework for every question**, plus what the interviewer wants to know and a practical tip
• **20 fully written example answers** across different roles and levels
• Questions to ask an interviewer, mock interview scorecard, feedback sheet and post-interview reflection
• 5 follow-up email templates, confidence checklist and a one-page interview summary

**Also included:** 100 printable question cards and every practice sheet as a separate editable Word file.

Questions are written to apply across industries. *Honest note: this workbook helps you prepare — it cannot guarantee a job offer. Example answers are fictional illustrations.*""",
    customer='Job seekers at any level — graduates, career changers and experienced professionals — preparing for interviews in any industry.',
    benefits=['Know what interviewers are really asking', 'Structure answers with clear frameworks', 'Build a bank of real STAR stories', 'Learn from 20 complete example answers', 'Practise realistically with question cards',
              'Get useful feedback with a scorecard', 'Prepare thoughtful questions to ask', 'Follow up professionally', 'Reflect and improve after every interview', 'Feel calmer and more confident'],
    included=['Interview Preparation Workbook (PDF, Letter & A4 + fillable)', '100 Interview Question Cards (PDF, Letter & A4)', 'Editable practice sheets (DOCX, Letter & A4)', 'Complete workbook in Word', 'Quick-Start Guide'],
    how=['Research the company and analyse the role.', 'Build your introduction and STAR stories.', 'Work through the 100 questions and frameworks.', 'Study the example answers, then write your own.', 'Run mock interviews and reflect afterwards.'],
    faq=[('Are the questions industry-specific?', 'No — they are written to apply across industries and levels. Pair them with your role analysis to add role-specific detail.'),
         ('Should I memorise the example answers?', 'No. They show structure and level of detail. Always answer with your own real experience.'),
         ('Will this guarantee I get the job?', 'No product can promise that. It helps you prepare thoroughly and practise effectively.'),
         ('Can I use it digitally?', 'Yes — use the fillable PDF or the editable Word practice sheets.'), ('How do I print the cards?', 'Print at 100% on card stock; eight cards per page with cut lines.')],
    alt_titles=['Interview Prep Workbook & Question Cards', '100 Interview Questions Workbook', 'Job Interview Practice Kit', 'STAR Method Interview Workbook', 'Interview Confidence Workbook'],
    keywords=['interview preparation', 'job interview questions', 'STAR method', 'interview practice', 'behavioral interview', 'interview workbook', 'interview tips', 'mock interview', 'career printable', 'job seeker'],
    pins=['100 interview questions with answer frameworks', 'The STAR method explained simply', 'How to answer "Tell me about yourself"', 'Questions to ask at the end of an interview', 'Thank-you email after an interview template', 'Mock interview scorecard',
          'How to answer "What is your weakness?"', 'Interview confidence checklist', 'Printable interview question cards', 'Post-interview reflection worksheet'],
    carousels=['STAR in 4 slides', '5 questions to ask your interviewer', 'What interviewers are really asking', 'Answer "Tell me about yourself" in 3 parts', 'Inside the Interview Preparation Workbook'],
    ads=['Question page close-up: "Know what they\'re really asking."', 'Cards fanned out: "Practise like it\'s the real thing."', 'Example answer spread: "See great answers — then write yours."', 'STAR worksheet: "Turn experience into stories."', 'Scorecard: "Practise with feedback."'],
    hooks=['Interview next week?', 'What are they really asking?', 'Stop rambling — use a framework.', '100 questions. One calm, prepared you.', 'Practise out loud, not in your head.'],
    upsells=['Job Search Command Center (Product 22)', 'Resume Achievement Builder (Product 24)', 'Bundle: Career Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Interview_Preparation_Workbook', 'Interview preparation workbook (70+ pages)', docx=True, docx_desc='Complete workbook in one editable Word file', fillable=True)
    cd = cards_doc()
    P.add_doc(cd, 'Interview_Question_Cards', '100 printable interview question cards', docx=True, docx_desc='Question cards as editable Word text', fillable=False)
    qs = quickstart(P, T, 'Welcome! Start with Part 1, build your story bank, then practise with the questions and cards.',
                    [('Research', 'Company and role worksheets.'), ('Build', 'Introduction, strengths, STAR stories.'), ('Practise', '100 questions with frameworks.'), ('Learn', '20 example answers.'), ('Rehearse', 'Cards, scorecard and reflection.')],
                    [('Interview_Preparation_Workbook_*.pdf', 'The workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Interview_Question_Cards_*.pdf', 'Print & cut cards'), ('Practice_Sheets_US_LETTER / A4', 'Editable Word practice sheets')],
                    tips=['Say answers out loud', 'Key points, not scripts', 'Use real examples', 'Practise with a partner', 'No guaranteed outcomes'], photo='iv2')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, wb, 'Practice_Sheets', 'tid', 'Practice sheet')
    pg = wb.find
    pv = Previews(P, T, ['iv2', 'iv4', 'iv6'], P.path('PDF', 'Interview_Preparation_Workbook_US_LETTER.pdf'),
                  [pg('Behavioural questions'), pg('Example answers 1–2'), pg('The STAR method explained'), pg('Mock interview scorecard'), pg('Personal introduction builder'), pg('Questions to ask an interviewer'),
                   pg('Leadership questions (2)'), pg('Example answers 11–12'), pg('Interview confidence preparation')],
                  ['100 questions', 'Answer frameworks', '20 example answers', 'Question cards'],
                  ['Interview preparation guide', 'Company research & role analysis', 'Introduction builder', 'Strengths & weaknesses', 'STAR method + 10 story worksheets', '100 original questions in 10 categories', 'Framework for every question',
                   '20 fully written example answers', 'Questions to ask', 'Mock interview scorecard', 'Feedback & reflection sheets', '5 follow-up email templates', '100 printable question cards'],
                  labels={pg('Behavioural questions'): 'Questions + frameworks', pg('Example answers 1–2'): 'Example answers', pg('The STAR method explained'): 'STAR method', pg('Mock interview scorecard'): 'Mock scorecard',
                          pg('Personal introduction builder'): 'Introduction builder', pg('Questions to ask an interviewer'): 'Questions to ask', pg('Leadership questions (2)'): 'Leadership', pg('Example answers 11–12'): 'Example answers',
                          pg('Interview confidence preparation'): 'Confidence checklist',
                          'use_head': 'Walk in prepared', 'use_sub': 'Frameworks, real stories and realistic practice — for any industry.',
                          'files': [('PDF', 'Workbook — Letter & A4'), ('PDF', '100 question cards'), ('DOCX', 'Editable practice sheets'), ('PDF', 'Quick-start guide')]})
    pv.build()
    finish(P, 'A 70+ page interview preparation workbook with 100 original questions, an answer framework for each, 20 example answers, STAR worksheets, mock interview tools and follow-up templates — plus 100 printable question cards and editable practice sheets.',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/Interview_Preparation_Workbook_*.pdf` (or the fillable PDF / Word practice sheets).\n3. Print `PDF/Interview_Question_Cards_*.pdf` for practice.', SALES, extra=NOTE)


if __name__ == '__main__':
    build()
