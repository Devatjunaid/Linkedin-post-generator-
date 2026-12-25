from products.common import *
import datetime as dt
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as L
from engine.xl import BOX

T = Theme(head='Fraunces', body='Inter', paper='#FFFFFF', ink='#17223B', muted='#5F6B80', accent='#2D5BD7', accent2='#F0A23B',
          soft='#EDF2FD', line='#D9E2F5', header='left', cb='round', head_weight=600, radius='10px', head_track='-0.01em', body_size='9.5pt')
P = Product(22, '22_JOB_SEARCH_COMMAND_CENTER', 'The Job Search Command Center',
            'Plan, track and manage every application, contact, follow-up and interview — workbook, 18 templates and a job search tracker.', T, '$12', 'Career & Education')
NOTE = 'This system helps you organise your job search. It cannot guarantee interviews or job offers — outcomes depend on many factors, including the job market.'

FOLLOW_MSGS = [
    ('After applying (5–7 working days)', 'Subject: Application for [Job title] — [Your name]\n\nHi [Name], I recently applied for the [Job title] role and wanted to say how interested I am in [specific thing about the company/team]. My experience in [relevant skill] fits the role\'s focus on [requirement]. I\'d be glad to share anything else that would help. Thank you for your time, [Your name]'),
    ('After a networking conversation (1–2 days)', 'Hi [Name], thank you for taking the time to talk about [topic] — I especially appreciated your advice on [specific point]. I\'ll [action you\'ll take]. If you hear of roles in [area], I\'d be grateful if you kept me in mind. Best, [Your name]'),
    ('Thank-you after an interview (same day)', 'Subject: Thank you — [Job title] interview\n\nHi [Name], thank you for meeting with me today about the [Job title] role. I enjoyed learning about [project/challenge], and our conversation confirmed my interest. [One sentence linking your strength to their need.] Please let me know if I can provide anything else. Kind regards, [Your name]'),
    ('No news after the interview (after the stated date)', 'Hi [Name], I hope you\'re well. I wanted to check in on the [Job title] role following my interview on [date]. I\'m still very interested and happy to provide anything further. Thank you, [Your name]'),
    ('To a recruiter (introduction)', 'Hi [Name], I\'m a [role] with [X] years\' experience in [industry/skills], looking for [type of role] in [location/remote]. I noticed you recruit for [area]. Could we have a brief call to see if any of your current roles might be a fit? CV attached. Thanks, [Your name]'),
    ('After a rejection (keep the door open)', 'Hi [Name], thank you for letting me know, and for considering me for the [Job title] role. I enjoyed learning about [company]. If you\'re able to share any feedback, I\'d appreciate it — and I\'d be glad to be considered for future roles. Best wishes, [Your name]'),
]


def follow_block(t, b):
    return Box(t, [Raw(f'<div style="white-space:pre-wrap;font-size:8.6pt;line-height:1.48">{esc(b)}</div>', docx_text=lambda w, b=b: [w.para(x) for x in b.split("\n")])], tone='soft')


def workbook():
    d = Doc(P.info, 'Job Search Command Center Workbook', T, short='Job Search Workbook')
    d.cover('The Job Search *Command* Center', 'Plan, track and manage your whole job search in one organised system.', photo='job5', style='split', kicker='Workbook', badge='18 templates')
    d.page('How to use this workbook', [
        Lead('A job search is a project. This workbook helps you run it like one: a clear target, a weekly rhythm, organised applications and contacts, and regular reviews so you can adjust.'),
        Steps([('Plan', 'Define your target role, skills and experience (Templates 01–04).'), ('Search', 'Plan each week, research companies and analyse job descriptions (05–09).'), ('Connect', 'Track recruiters, networking and follow-ups (10–12).'),
               ('Interview', 'Prepare, take notes and record outcomes (13–15).'), ('Review & decide', 'Weekly reviews, monthly progress and offer comparison (16–18).')]),
        Callout('Use the paper templates, the fillable PDF, the Word files or the spreadsheet — or mix them. Most people track applications in the spreadsheet and use the workbook for planning, research and interview prep.', 'Tip'),
        Callout(NOTE, 'Honest note'),
        Box('My job search at a glance', [Fields(['Target role', 'Start date', 'Weekly hours available', 'Target start date for new job'], cols=2)], tone='soft'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, stage, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {stage}')
            d.pages[-1].tid = n[0]

    d.divider('Plan', 'Know what you want and what you offer.', photo='job4')
    tp('Job search strategy workbook', [
        Prose('A focused search is usually more effective than applying to everything. Start by defining your target.'),
        Fields(['Target job titles (2–3)', 'Industries', 'Locations / remote', 'Company size & type', 'Salary range I\'m aiming for', 'Must-haves', 'Deal-breakers', 'Ideal start date'], cols=2),
        Table([('Channel', 1.6), ('How I\'ll use it', 2.6), ('% of my time', 0.8), ('Weekly target', 0.9)], rows=0, rowh='0.44in', first_col_bold=True, title='Search channel mix',
              data=[['Job boards', '', '', ''], ['Company career pages', '', '', ''], ['Recruiters / agencies', '', '', ''], ['Networking & referrals', '', '', ''], ['Professional networks', '', '', ''], ['Events / job fairs', '', '', '']]),
    ], 'Plan', more=[
        ('Job search strategy — weekly rhythm', [
            Table([('Activity', 1.8), ('Weekly target', 0.9), ('Best day/time', 1.2), ('Notes', 2.1)], rows=0, rowh='0.5in', first_col_bold=True,
                  data=[['Tailored applications', '', '', ''], ['Company research', '', '', ''], ['Networking messages', '', '', ''], ['Follow-ups', '', '', ''], ['Skill building', '', '', ''], ['Interview practice', '', '', ''], ['Rest & wellbeing', '', '', '']]),
            Cols([Box('My strongest selling points', [Lines(5)])], [Box('Gaps to address (and how)', [Lines(5)])]),
            Callout('Quality usually beats quantity: a tailored application to a well-matched role is often worth several generic ones.', 'Tip')]),
        ('Job search strategy — 30-day plan', [
            Table([('Week', 0.7), ('Focus', 1.5), ('Key actions', 3.0), ('Done', 0.5)], rows=0, rowh='1.1in', first_col_bold=True, check_cols={3},
                  data=[['1', 'Foundations', 'Target defined · CV and profile updated · tracker set up · first 10 companies researched', ''], ['2', 'Applications', 'Tailored applications · first networking messages', ''],
                        ['3', 'Momentum', 'Follow-ups · more networking · interview practice', ''], ['4', 'Review', 'Review results · adjust target, CV or channels', '']]),
            Lines(5, 'What success looks like at the end of 30 days', fill=True)]),
    ])
    tp('Career objective worksheet', [
        Table([('Question', 2.4), ('My answer', 3.6)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[q, ''] for q in ['What kind of work energises me?', 'What do I want to do less of?', 'What problems do I enjoy solving?', 'What environment helps me do my best work?', 'What do I want to learn next?', 'What matters most: pay, growth, flexibility, purpose, stability?', 'Where do I want to be in 2–3 years?']]),
        Box('My career objective (2–3 sentences)', [Lines(3)], tone='soft'),
        Box('My elevator pitch (30 seconds)', [Lines(3)]),
    ], 'Plan')
    tp('Skills inventory', [
        Table([('Skill', 1.6), ('Level 1–5', 0.7), ('Evidence (where I used it)', 2.6), ('In demand for my target?', 1.1)], rows=0, rowh='0.44in', title='Technical / hard skills', data=[['', '', '', ''] for _ in range(9)]),
        Table([('Skill', 1.6), ('Level 1–5', 0.7), ('Evidence', 2.6), ('Example story?', 1.1)], rows=0, rowh='0.44in', title='Interpersonal / soft skills', data=[['', '', '', ''] for _ in range(7)]),
    ], 'Plan', more=[('Skills inventory — transferable skills & development', [
        Table([('Transferable skill', 1.6), ('Where I built it', 2.0), ('How it applies to my target role', 2.4)], rows=0, rowh='0.62in', data=[['', '', ''] for _ in range(7)]),
        Table([('Skill to develop', 1.6), ('Why it matters', 1.6), ('How (course, project, practice)', 2.0), ('By when', 0.8)], rows=0, rowh='0.55in', title='Development plan', data=[['', '', '', ''] for _ in range(5)])])])
    tp('Experience inventory', [
        Prose('List every role, project or volunteer position. You will draw on this for CVs, applications and interviews.'),
        Table([('Role / project', 1.4), ('Organisation', 1.1), ('Dates', 0.8), ('Key responsibilities', 1.6), ('Key achievements', 1.1)], rows=0, rowh='1.15in', data=[['', '', '', '', ''] for _ in range(7)]),
    ], 'Plan', more=[('Experience inventory — achievement bank (STAR)', [
        Prose('Write your best examples using STAR: Situation, Task, Action, Result. Use real, specific results — numbers where you have them.'),
        *[Box(f'Story {k}', [Table([('Part', 1.0), ('Notes', 5.0)], rows=0, rowh='0.36in', first_col_bold=True, data=[['Situation', ''], ['Task', ''], ['Action', ''], ['Result', '']])]) for k in range(1, 4)],
        Fields(['Skills this shows (story 1)', 'Skills this shows (story 2)', 'Skills this shows (story 3)'], cols=3)])])
    d.divider('Search', 'Plan each week and target the right roles.', photo='job1')
    tp('Job search weekly planner', [
        Fields(['Week of', 'Weekly focus'], cols=2),
        Table([('Day', 0.8), ('Applications', 1.3), ('Networking', 1.3), ('Follow-ups', 1.3), ('Other', 1.3)], rows=0, rowh='0.86in', first_col_bold=True, data=[[dd, '', '', '', ''] for dd in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']]),
        Cols([Box('Top 3 priorities', [Checklist(['', '', ''], compact=True)])], [Box('Targets', [Fields(['Applications', 'Networking', 'Follow-ups'], cols=1)])]),
    ], 'Search')
    tp('Company research worksheet', [
        Fields(['Company', 'Website', 'Industry', 'Size / locations'], cols=2),
        Table([('Area', 1.6), ('Notes', 4.4)], rows=0, rowh='0.7in', first_col_bold=True,
              data=[[q, ''] for q in ['What they do / main products', 'Mission and values', 'Recent news or projects', 'Culture (reviews, social media)', 'Competitors', 'Challenges they may face', 'Why I want to work there', 'How I could add value', 'People I know / could contact', 'Questions to ask them']]),
    ], 'Search')
    tp('Job application tracker', [
        Table([('Company', 1.1), ('Job title', 1.1), ('Applied', 0.6), ('Contact', 0.9), ('Status', 0.7), ('Follow-up', 0.6), ('Interview', 0.6), ('Outcome', 0.7)], rows=18, fill=True),
        Callout('The spreadsheet version highlights overdue follow-ups automatically and builds your dashboard.', 'Tip'),
    ], 'Search')
    tp('Job description analysis sheet', [
        Fields(['Company', 'Job title', 'Closing date', 'Link'], cols=2),
        Table([('Requirement from the job description', 2.6), ('Must / nice', 0.7), ('My matching evidence', 2.2), ('Match 0–2', 0.5)], rows=0, rowh='0.48in', data=[['', '', '', ''] for _ in range(10)]),
        Fields(['Keywords to use in my CV / application', 'Match score (total ÷ max)', 'Apply? (yes / no / maybe)'], cols=3),
    ], 'Search')
    tp('Application deadline tracker', [
        Table([('Closing date', 0.8), ('Company', 1.3), ('Job title', 1.4), ('CV tailored', 0.6), ('Cover letter', 0.6), ('Submitted', 0.6), ('Notes', 0.7)], rows=0, rowh='0.42in', check_cols={3, 4, 5}, data=[['', '', '', '', '', '', ''] for _ in range(18)]),
    ], 'Search')
    d.page('CV / résumé tailoring checklist', [
        Fields(['Role applied for', 'Company'], cols=2),
        Cols([Checklist(['Headline / summary matches the role', 'Top third shows the most relevant experience', 'Keywords from the job description used naturally', 'Achievements, not just duties', 'Numbers added where genuine', 'Irrelevant details trimmed'], title='Content')],
             [Checklist(['1–2 pages, clean layout', 'Consistent dates and formatting', 'Spelling and grammar checked', 'Contact details correct', 'File name: Firstname_Lastname_CV', 'Saved as PDF (unless asked otherwise)'], title='Format')]),
        Table([('Job description keyword', 2.2), ('Where it appears in my CV', 2.6), ('Done', 0.5)], rows=0, rowh='0.42in', check_cols={2}, data=[['', '', ''] for _ in range(13)]),
    ], kicker='Search')
    d.page('Cover letter planner', [
        Fields(['Company', 'Role', 'Hiring manager (if known)', 'Closing date'], cols=2),
        Table([('Paragraph', 1.4), ('Purpose', 1.8), ('My notes', 2.8)], rows=0, rowh='1.0in', first_col_bold=True,
              data=[['Opening', 'The role, and why this company specifically', ''], ['Why me', '2–3 strongest matches to their needs, with evidence', ''], ['Why them', 'What draws you to their mission, product or team', ''], ['Close', 'Enthusiasm, availability, thank you', '']]),
        Checklist(['Addressed to a person where possible', 'Under one page', 'No copy-paste from the CV — adds context', 'Specific to this company'], title='Check before sending', cols=2),
    ], kicker='Search')
    d.page('Salary research worksheet', [
        Prose('Research typical pay before interviews so you can discuss salary calmly. Use several sources and note the date — ranges change.'),
        Table([('Source', 1.6), ('Role / level', 1.4), ('Location', 1.0), ('Low', 0.6), ('Typical', 0.7), ('High', 0.6)], rows=10, rowh='0.5in'),
        Fields(['My target range', 'My minimum (walk-away)', 'Benefits that matter most', 'How I will phrase my expectations'], cols=2),
        Callout('Consider the whole package: salary, bonus, pension, benefits, holiday, flexibility and growth.', 'Tip'),
    ], kicker='Search')
    d.divider('Connect', 'Recruiters, networking and timely follow-ups.', photo='job3')
    tp('Recruiter contact database', [
        Table([('Name', 1.1), ('Agency / company', 1.1), ('Specialism', 1.0), ('Email / phone', 1.2), ('Last contact', 0.7), ('Next step', 0.9)], rows=16, fill=True),
    ], 'Connect')
    tp('Networking activity log', [
        Table([('Date', 0.6), ('Person', 1.0), ('Company / role', 1.1), ('How we connected', 1.0), ('What we discussed', 1.5), ('Follow-up', 0.8)], rows=16, fill=True),
        Callout('Networking is about relationships, not asking for jobs. Ask for advice, share something useful, and say thank you.', 'Tip'),
    ], 'Connect')
    tp('Follow-up schedule', [
        Table([('When', 1.4), ('What to do', 4.6)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[['After applying', 'Follow up after 5–7 working days if there is a contact and no reply'], ['After networking', 'Thank-you within 1–2 days'], ['After an interview', 'Thank-you email the same day'], ['After the decision date', 'Polite check-in 1–2 days after the date they gave'], ['After a rejection', 'Thank them; ask for feedback; stay in touch']]),
        Table([('Date due', 0.7), ('Company', 1.2), ('Person', 1.1), ('Type', 1.0), ('Sent', 0.5), ('Reply?', 0.6), ('Next', 0.9)], rows=12, rowh='0.4in', check_cols={4}),
    ], 'Connect', more=[('Follow-up message examples', [Prose('Original examples to adapt. Personalise every message and replace everything in [brackets].'), *[follow_block(t, b) for t, b in FOLLOW_MSGS[:4]]]),
                        ('Follow-up message examples (continued)', [*[follow_block(t, b) for t, b in FOLLOW_MSGS[4:]], Lines(8, 'My own follow-up template', fill=True)])])
    d.divider('Interview', 'Prepare well, take notes and record outcomes.', photo='job2')
    tp('Interview preparation checklist', [
        Fields(['Company', 'Role', 'Date & time', 'Format (phone / video / in person)', 'Interviewer(s)', 'Location / link'], cols=2),
        Cols([Checklist(['Re-read the job description', 'Complete company research', 'Prepare 5–6 STAR stories', 'Practise common questions out loud', 'Prepare questions to ask', 'Know my salary expectations', 'Check route or test video set-up'], title='Before')],
             [Checklist(['Outfit ready', 'Copies of CV / portfolio', 'Notepad and pen', 'Arrive / log in 10 minutes early', 'Phone on silent', 'Water nearby', 'Thank-you email drafted'], title='On the day')]),
        Box('Questions I will ask', [Lines(4)], tone='soft'),
    ], 'Interview', more=[('Interview preparation — common questions', [
        Table([('Question', 2.2), ('Key points / STAR story to use', 3.8)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[q, ''] for q in ['Tell me about yourself.', 'Why do you want this role?', 'Why this company?', 'What are your strengths?', 'Tell me about a challenge you overcame.', 'Tell me about a time you worked in a team.', 'Tell me about a mistake and what you learned.', 'Where do you see yourself in a few years?', 'Why are you leaving / did you leave?', 'What are your salary expectations?', 'Do you have any questions for us?']])])])
    tp('Interview notes template', [
        Fields(['Company', 'Role', 'Date', 'Round', 'Interviewer(s) & roles'], cols=2),
        Table([('Question asked', 2.6), ('How I answered / notes', 3.4)], rows=0, rowh='0.6in', data=[['', ''] for _ in range(7)]),
        Cols([Box('What I learned about the role/team', [Lines(4)])], [Box('Next steps & timeline', [Lines(4)])]),
        Fields(['How I felt it went (1–5)', 'Thank-you sent (date)'], cols=2),
    ], 'Interview')
    tp('Application outcome tracker', [
        Table([('Company', 1.2), ('Role', 1.2), ('Stage reached', 0.9), ('Outcome', 0.9), ('Feedback received', 1.3), ('Lesson', 0.9)], rows=16, fill=True),
        Callout('Patterns matter more than single results. If applications rarely reach interview, revisit targeting and CV; if interviews rarely lead to offers, focus on interview practice.', 'Reading your results'),
    ], 'Interview')
    d.page('References list', [
        Prose('Always ask permission before listing someone as a reference, and let them know when to expect a call.'),
        *[Box(f'Reference {k}', [Fields(['Name', 'Job title & organisation', 'Relationship to me', 'Email / phone', 'Permission asked (date)', 'Briefed on roles (date)'], cols=2)]) for k in range(1, 4)],
    ], kicker='Interview')
    d.divider('Review & Decide', 'Learn from each week and choose the right offer.', photo='job6')
    tp('Weekly job search review', [
        Fields(['Week of', 'Hours spent'], cols=2),
        Table([('Activity', 1.8), ('Target', 0.8), ('Actual', 0.8), ('Notes', 2.6)], rows=0, rowh='0.45in', first_col_bold=True, data=[[a, '', '', ''] for a in ['Applications', 'Networking conversations', 'Follow-ups', 'Interviews', 'Skill-building hours']]),
        Table([('Question', 2.4), ('Reflection', 3.6)], rows=0, rowh='0.62in', first_col_bold=True, data=[[q, ''] for q in ['What went well?', 'What didn\'t go to plan?', 'What did I learn?', 'What will I change next week?', 'How am I feeling? What do I need?']]),
    ], 'Review')
    tp('Monthly progress dashboard', [
        Fields(['Month', 'Main focus'], cols=2),
        Table([('Measure', 1.8), ('Wk 1', 0.7), ('Wk 2', 0.7), ('Wk 3', 0.7), ('Wk 4', 0.7), ('Wk 5', 0.7), ('Total', 0.7)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[[m, '', '', '', '', '', ''] for m in ['Applications sent', 'Responses', 'Interviews', 'Networking contacts', 'Follow-ups', 'Offers']]),
        Fields(['Response rate (responses ÷ applications)', 'Interview rate (interviews ÷ applications)'], cols=2),
        Cols([Box('Wins this month', [Lines(5)])], [Box('Adjustments for next month', [Lines(5)])]),
    ], 'Review')
    tp('Job offer comparison worksheet', [
        Table([('Factor', 1.6), ('Weight 1–5', 0.7), ('Offer A', 1.2), ('Offer B', 1.2), ('Offer C', 1.2)], rows=0, rowh='0.4in', first_col_bold=True,
              data=[['Company & role', '—', '', '', ''], ['Base salary', '', '', '', ''], ['Bonus / commission', '', '', '', ''], ['Pension / retirement', '', '', '', ''], ['Health & other benefits', '', '', '', ''], ['Holiday / PTO', '', '', '', ''],
                    ['Flexibility / remote', '', '', '', ''], ['Commute', '', '', '', ''], ['Growth & learning', '', '', '', ''], ['Manager & team', '', '', '', ''], ['Culture & values', '', '', '', ''], ['Job security', '', '', '', ''], ['Start date', '', '', '', '']]),
        Prose('Score each factor 1–5 per offer, multiply by the weight and add up. The spreadsheet does this automatically.'),
        Fields(['Weighted total A', 'Weighted total B', 'Weighted total C'], cols=3),
        Lines(3, 'My decision and why', fill=True),
    ], 'Decide')
    d.page('Looking after yourself during the search', [
        Prose('Job searching can be tiring and uncertain. A steady routine and kindness to yourself help you keep going.'),
        Cols([Checklist(['Set working hours for your search — and stop', 'Celebrate actions, not just outcomes', 'Move your body every day', 'Keep in touch with friends', 'Take at least one full day off each week', 'Ask for support when you need it'], title='Healthy habits')],
             [Box('What helps me recharge', [Lines(6)])]),
        Table([('Date', 0.8), ('Small win', 3.2), ('How I feel (1–5)', 1.0)], rows=10, rowh='0.42in', title='Small wins log'),
    ], kicker='Wellbeing')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
STATUSES = ['Saved', 'Applied', 'Follow-up sent', 'Interviewing', 'Offer', 'Accepted', 'Rejected', 'Withdrawn', 'No response']
ACTIVE = ['Applied', 'Follow-up sent', 'Interviewing']
RESPONDED = ['Interviewing', 'Offer', 'Accepted', 'Rejected']
OUTCOMES = ['Pending', 'Offer accepted', 'Offer declined', 'Rejected', 'Withdrawn', 'No response']
SOURCES = ['Job board', 'Company website', 'Recruiter', 'Referral', 'Professional network', 'Event', 'Other']
APPS = [  # company, title, location, source, applied, deadline, url, contact, status, followup, interview, outcome, salary
    ('Northbeam Analytics', 'Data Analyst', 'Remote', 'Job board', D(-40), None, 'https://example.com/jobs/101', 'A. Patel (Recruiter)', 'Rejected', D(-33), D(-28), 'Rejected', '45–50k'),
    ('Harbourview Health', 'Reporting Analyst', 'Hybrid', 'Company website', D(-30), None, 'https://example.com/jobs/102', 'J. Moreno', 'Interviewing', D(-23), D(3), 'Pending', '48k'),
    ('Copperleaf Retail', 'Insights Analyst', 'On-site', 'Referral', D(-26), None, 'https://example.com/jobs/103', 'S. Okafor (Referral)', 'Offer', D(-19), D(-12), 'Pending', '52k'),
    ('Bluegate Logistics', 'Operations Analyst', 'Hybrid', 'Recruiter', D(-21), None, 'https://example.com/jobs/104', 'M. Chen (Agency)', 'Follow-up sent', D(-2), None, 'Pending', '46k'),
    ('Fernway Energy', 'BI Developer', 'Remote', 'Job board', D(-15), None, 'https://example.com/jobs/105', '', 'Applied', D(-8), None, 'Pending', '55k'),
    ('Lumen Learning Co.', 'Data Analyst', 'Remote', 'Professional network', D(-12), None, 'https://example.com/jobs/106', 'R. Silva', 'Applied', D(-5), None, 'Pending', '47k'),
    ('Oakridge Finance', 'Junior Analyst', 'On-site', 'Job board', D(-50), None, 'https://example.com/jobs/107', '', 'No response', D(-43), None, 'No response', '40k'),
    ('Tidewater Media', 'Marketing Analyst', 'Hybrid', 'Company website', D(-8), None, 'https://example.com/jobs/108', 'K. Brown', 'Applied', D(0), None, 'Pending', '44k'),
    ('Summit Outdoors', 'Data Analyst', 'Hybrid', 'Event', D(-4), None, 'https://example.com/jobs/109', 'L. Nguyen', 'Applied', D(3), None, 'Pending', '46k'),
    ('Kestrel Software', 'Product Analyst', 'Remote', 'Referral', D(-35), None, 'https://example.com/jobs/110', 'D. Ali', 'Withdrawn', D(-28), D(-24), 'Withdrawn', '58k'),
    ('Greenfield Council', 'Performance Analyst', 'Hybrid', 'Job board', None, D(6), 'https://example.com/jobs/111', '', 'Saved', None, None, 'Pending', '43k'),
    ('Brightway Charity', 'Impact Analyst', 'Remote', 'Professional network', None, D(10), 'https://example.com/jobs/112', '', 'Saved', None, None, 'Pending', '41k'),
]
CONTACTS = [('A. Patel', 'Northbeam Analytics', 'Recruiter', 'Internal recruiter', 'apatel@example.com', D(-30), 'Closed'), ('M. Chen', 'Talentline Agency', 'Recruiter', 'Data roles', 'mchen@example.com', D(-2), 'Await reply'),
            ('S. Okafor', 'Copperleaf Retail', 'Referral', 'Former colleague', 'sokafor@example.com', D(-10), 'Thank for referral'), ('R. Silva', 'Lumen Learning Co.', 'Hiring manager', 'Met at webinar', 'rsilva@example.com', D(-12), 'Follow up')]
NETWORK = [(D(-20), 'S. Okafor', 'Copperleaf Retail', 'Coffee chat', 'Team structure; referral offered', D(-18)), (D(-13), 'R. Silva', 'Lumen Learning Co.', 'Webinar', 'Data roadmap', D(-6)), (D(-6), 'L. Nguyen', 'Summit Outdoors', 'Job fair', 'Analyst role', D(-4)),
           (D(-3), 'P. Grant', 'Freelance', 'Professional network', 'Portfolio feedback', None)]
INTERVIEWS = [(D(-28), 'Northbeam Analytics', 'First round', 'Video', 'Hiring manager', 'Yes', 'Yes', 3), (D(-12), 'Copperleaf Retail', 'Final', 'In person', 'Panel', 'Yes', 'Yes', 4),
              (D(-24), 'Kestrel Software', 'First round', 'Phone', 'Recruiter', 'Yes', 'Yes', 3), (D(3), 'Harbourview Health', 'Second round', 'Video', 'Team lead', 'In progress', 'No', None)]
FOLLOW = 7


def spreadsheet(sample, path):
    x = XL(accent='#2D5BD7', soft='#EDF2FD', ink='#17223B', accent2='#F0A23B')
    x.instructions('Job Search Tracker', 'Track every application, follow-up, contact, networking conversation and interview — with automatic overdue follow-up highlighting and a dashboard.', [
        ('Set up', ['1. Settings — weekly application goal, default follow-up interval and interview warning days.']),
        ('Daily / weekly', ['2. Applications — one row per job: company, title, application date, job URL, contact, status, follow-up date, interview date and outcome.',
                            '   Leave "Follow-up date" empty to use the automatic date (application date + Settings interval). Type a date to override it.',
                            '   Flags: OVERDUE FOLLOW-UP (date passed and still waiting), FOLLOW UP TODAY, INTERVIEW SOON, DEADLINE SOON (saved roles).',
                            '3. Contacts, Networking and Interviews — log people, conversations and interview rounds.']),
        ('Results', ['Dashboard: application statistics, response and interview rates, flags, status and source breakdowns, and 12-week activity chart.', 'Offers: weighted comparison of up to three offers.']),
        ('Important', [NOTE, 'Example companies and links in the sample file are fictional.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. Functions: COUNTIFS, SUMPRODUCT, INDEX, MATCH, IFERROR, TODAY, WEEKDAY. Google Sheets supports these functions; not tested inside Google Sheets — check charts after import.'])])
    S = x.sheet('Settings', 'Settings', 'Edit the yellow cells. Lists feed the dropdowns.', widths=[34, 14, 4, 20, 4, 20, 4, 20])
    for i, (lab, v) in enumerate([('Weekly application goal', 8), ('Default follow-up after applying (days)', FOLLOW), ('Interview warning (days ahead)', 7), ('Deadline warning (days ahead)', 7)]):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); S.cell(row=5 + i, column=2, value=v)
    x.grid(S, 5, 8, 1, 2, inputs={2})
    x.headers(S, 11, ['Statuses', '', '', 'Outcomes', '', 'Sources'])
    for i, s in enumerate(STATUSES):
        S.cell(row=12 + i, column=1, value=s)
    for i, s in enumerate(OUTCOMES):
        S.cell(row=12 + i, column=4, value=s)
    for i, s in enumerate(SOURCES):
        S.cell(row=12 + i, column=6, value=s)
    x.grid(S, 12, 20, 1, 1); x.grid(S, 12, 17, 4, 4); x.grid(S, 12, 20, 6, 6, inputs={6})
    NA = 1000
    AP = lambda c: f'Applications!${c}$5:${c}${4+NA}'

    A = x.sheet('Applications', 'Job Applications', 'Follow-up date: leave blank for automatic (applied + interval), or type your own in column J.', widths=[22, 22, 11, 16, 12, 12, 30, 20, 15, 12, 12, 13, 14, 11, 20, 9, 10])
    x.headers(A, 4, ['Company', 'Job title', 'Location', 'Source', 'Application date', 'Closing date', 'Job URL', 'Contact person', 'Status', 'Follow-up (override)', 'Follow-up date', 'Interview date', 'Outcome', 'Salary', 'Flag', 'Days since applied', 'Week'])
    if sample:
        for i, a in enumerate(APPS):
            co, ti, loc, src, ap, dl, url, ct, st, fu, iv, oc, sal = a
            x.put(A, 5 + i, 1, [[co, ti, loc, src, ap, dl, url, ct or None, st, fu if fu and ap and fu != ap + dt.timedelta(days=FOLLOW) else None, None, iv, oc, sal]])
    for r in range(5, 5 + NA):
        A[f'K{r}'] = f'=IF(A{r}="","",IF(J{r}<>"",J{r},IF(E{r}="","",E{r}+Settings!$B$6)))'
        A[f'O{r}'] = (f'=IF(A{r}="","",IF(AND(I{r}="Saved",F{r}<>""),IF(F{r}-TODAY()<=Settings!$B$8,IF(F{r}<TODAY(),"DEADLINE PASSED","DEADLINE SOON"),""),'
                      f'IF(AND(L{r}<>"",I{r}="Interviewing"),IF(AND(L{r}>=TODAY(),L{r}-TODAY()<=Settings!$B$7),"INTERVIEW SOON",IF(OR(I{r}="Applied",I{r}="Follow-up sent"),"","")),'
                      f'IF(AND(OR(I{r}="Applied",I{r}="Follow-up sent"),K{r}<>""),IF(K{r}<TODAY(),"OVERDUE FOLLOW-UP",IF(K{r}=TODAY(),"FOLLOW UP TODAY","")),""))))')
        A[f'P{r}'] = f'=IF(OR(A{r}="",E{r}=""),"",TODAY()-E{r})'
        A[f'Q{r}'] = f'=IF(E{r}="","",E{r}-WEEKDAY(E{r},2)+1)'
    x.grid(A, 5, 4 + NA, 1, 17, inputs={1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14}, fmt={5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 10: 'dd mmm yyyy', 11: 'dd mmm yyyy', 12: 'dd mmm yyyy', 16: '0', 17: 'dd mmm'})
    x.dv_list(A, f'I5:I{4+NA}', formula='Settings!$A$12:$A$20'); x.dv_list(A, f'M5:M{4+NA}', formula='Settings!$D$12:$D$17'); x.dv_list(A, f'D5:D{4+NA}', formula='Settings!$F$12:$F$20')
    x.dv_date(A, f'E5:F{4+NA}'); x.dv_date(A, f'J5:J{4+NA}'); x.dv_date(A, f'L5:L{4+NA}')
    x.cf(A, f'A5:O{4+NA}', f'$O5="OVERDUE FOLLOW-UP"', 'FDE2DC', 'B5422B')
    for flag, bg, fg in (('OVERDUE FOLLOW-UP', 'F8C9BE', '9E2F1A'), ('FOLLOW UP TODAY', 'FFF1D6', '9A6A10'), ('INTERVIEW SOON', 'E3F6EA', '1E7B46'), ('DEADLINE SOON', 'EEF2FF', '2D5BFF'), ('DEADLINE PASSED', 'EEEEEE', '777777')):
        x.cf(A, f'O5:O{4+NA}', f'O5="{flag}"', bg, fg, bold=True)
    for st, bg, fg in (('Offer', 'E3F6EA', '1E7B46'), ('Accepted', 'C8EED6', '14663A'), ('Rejected', 'F3F3F3', '888888'), ('Interviewing', 'EEF2FF', '2D5BFF')):
        x.cf(A, f'I5:I{4+NA}', f'I5="{st}"', bg, fg, bold=True)
    A.column_dimensions['Q'].hidden = True
    A.freeze_panes = 'C5'; A.auto_filter.ref = f'A4:P{4+NA}'

    C = x.sheet('Contacts', 'Recruiter & Contact Database', 'Recruiters, hiring managers, referrals and other contacts.', widths=[20, 22, 16, 24, 26, 13, 24, 30])
    x.headers(C, 4, ['Name', 'Company / agency', 'Type', 'Specialism / how we met', 'Email / phone', 'Last contact', 'Next step', 'Notes'])
    if sample:
        for i, c in enumerate(CONTACTS):
            x.put(C, 5 + i, 1, [list(c)])
    x.grid(C, 5, 304, 1, 8, inputs={1, 2, 3, 4, 5, 6, 7, 8}, fmt={6: 'dd mmm yyyy'})
    x.dv_list(C, 'C5:C304', ['Recruiter', 'Hiring manager', 'Referral', 'Former colleague', 'Mentor', 'Other']); x.dv_date(C, 'F5:F304'); C.freeze_panes = 'B5'

    N = x.sheet('Networking', 'Networking Activity Log', 'One row per conversation or message.', widths=[12, 20, 22, 18, 36, 13, 12])
    x.headers(N, 4, ['Date', 'Person', 'Company / role', 'How we connected', 'What we discussed', 'Follow-up date', 'Week'])
    if sample:
        for i, nn in enumerate(NETWORK):
            x.put(N, 5 + i, 1, [list(nn)])
    for r in range(5, 505):
        N[f'G{r}'] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'
    x.grid(N, 5, 504, 1, 7, inputs={1, 2, 3, 4, 5, 6}, fmt={1: 'dd mmm yyyy', 6: 'dd mmm yyyy', 7: 'dd mmm'}); x.dv_date(N, 'A5:A504'); N.column_dimensions['G'].hidden = True; N.freeze_panes = 'A5'

    I = x.sheet('Interviews', 'Interviews', 'One row per interview round.', widths=[12, 22, 14, 12, 18, 12, 14, 12, 30])
    x.headers(I, 4, ['Date', 'Company', 'Round', 'Format', 'Interviewer(s)', 'Prep done', 'Thank-you sent', 'Feeling 1–5', 'Notes'])
    if sample:
        for i, iv in enumerate(INTERVIEWS):
            x.put(I, 5 + i, 1, [list(iv)])
    x.grid(I, 5, 304, 1, 9, inputs=set(range(1, 10)), fmt={1: 'dd mmm yyyy'}); x.dv_date(I, 'A5:A304'); x.dv_list(I, 'D5:D304', ['Phone', 'Video', 'In person', 'Assessment', 'Other'])
    x.dv_list(I, 'F5:G304', ['Yes', 'No', 'In progress']); x.dv_num(I, 'H5:H304', 1, 5); I.freeze_panes = 'B5'

    O = x.sheet('Offers', 'Job Offer Comparison', 'Weight each factor 1–5, score each offer 1–5. Weighted totals and the leading offer calculate automatically.', widths=[30, 10, 16, 16, 16])
    x.headers(O, 4, ['Factor', 'Weight', 'Offer A', 'Offer B', 'Offer C'])
    O['A5'] = 'Company & role'; O['A5'].font = Font(bold=True)
    for i, f in enumerate(['Salary & bonus', 'Pension / retirement', 'Health & benefits', 'Holiday / PTO', 'Flexibility / remote', 'Commute', 'Growth & learning', 'Manager & team', 'Culture & values', 'Job security']):
        O.cell(row=6 + i, column=1, value=f)
    if sample:
        O['C5'], O['D5'] = 'Copperleaf — Insights Analyst', 'Harbourview — Reporting Analyst'
        wts = [5, 3, 3, 3, 4, 2, 5, 4, 4, 3]; sa = [4, 3, 3, 4, 2, 2, 5, 4, 4, 4]; sb = [3, 4, 4, 3, 5, 4, 3, 3, 4, 4]
        for i in range(10):
            O.cell(row=6 + i, column=2, value=wts[i]); O.cell(row=6 + i, column=3, value=sa[i]); O.cell(row=6 + i, column=4, value=sb[i])
    O['A17'] = 'Weighted total'; O['A17'].font = Font(bold=True)
    O['A18'] = 'Score out of 100'; O['A18'].font = Font(bold=True)
    for c in 'CDE':
        O[f'{c}17'] = f'=IF(COUNT({c}6:{c}15)=0,"",SUMPRODUCT($B$6:$B$15,{c}6:{c}15))'
        O[f'{c}18'] = f'=IF(OR({c}17="",SUM($B$6:$B$15)=0),"",ROUND({c}17/(SUM($B$6:$B$15)*5)*100,0))'
        O[f'{c}17'].font = Font(bold=True); O[f'{c}18'].font = Font(bold=True, color='2D5BD7', size=13)
    O['A20'] = 'Leading offer'; O['A20'].font = Font(bold=True)
    O['C20'] = '=IF(COUNT(C18:E18)=0,"—",INDEX(C5:E5,MATCH(MAX(C18:E18),C18:E18,0)))'; O['C20'].font = Font(bold=True, color='2D5BD7', size=12)
    x.grid(O, 5, 15, 1, 5, inputs={2, 3, 4, 5}); x.grid(O, 17, 18, 1, 5); x.dv_num(O, 'B6:E15', 1, 5)
    x.label(O, 'A22', 'Numbers help you think clearly, but trust your judgement too — the highest score is a guide, not a decision.', size=9, bold=False, italic=True, color='777777')

    W = x.sheet('Weekly', 'Weekly Activity', 'Last 12 weeks (Monday start).', widths=[14, 13, 13, 13, 13, 11])
    x.headers(W, 4, ['Week starting', 'Applications', 'Networking', 'Interviews', 'Goal', 'Goal %'])
    for i in range(12):
        r = 5 + i
        W[f'A{r}'] = f'=TODAY()-WEEKDAY(TODAY(),2)+1-7*{11 - i}'
        W[f'B{r}'] = f'=COUNTIFS({AP("Q")},A{r})'
        W[f'C{r}'] = f'=COUNTIFS(Networking!$G$5:$G$504,A{r})'
        W[f'D{r}'] = f'=COUNTIFS(Interviews!$A$5:$A$304,">="&A{r},Interviews!$A$5:$A$304,"<"&(A{r}+7))'
        W[f'E{r}'] = '=Settings!$B$5'
        W[f'F{r}'] = f'=IF(E{r}=0,"",B{r}/E{r})'
    x.grid(W, 5, 16, 1, 6, fmt={1: 'dd mmm yyyy', 6: '0%'})
    x.chart(W, 'col', 'H4', Reference(W, min_col=2, max_col=3, min_row=4, max_row=16), Reference(W, min_col=1, min_row=5, max_row=16), 'Weekly applications & networking', w=17, hgt=8)

    Db = x.sheet('Dashboard', 'Job Search Dashboard', None, widths=[28, 14, 4, 28, 14, 4, 28, 14])
    applied = f'(COUNTA({AP("A")})-COUNTIF({AP("I")},"Saved"))'
    x.kpi(Db, 4, 1, 'APPLICATIONS SENT', f'={applied}', '0')
    x.kpi(Db, 4, 4, 'THIS WEEK', '=Weekly!B16', '0')
    x.kpi(Db, 4, 7, 'WEEKLY GOAL PROGRESS', '=IF(Settings!B5=0,0,D5/Settings!B5)', '0%')
    x.kpi(Db, 7, 1, 'ACTIVE APPLICATIONS', '=' + '+'.join(f'COUNTIF({AP("I")},"{s}")' for s in ACTIVE), '0')
    x.kpi(Db, 7, 4, 'RESPONSE RATE', '=IF(A5=0,0,(' + '+'.join(f'COUNTIF({AP("I")},"{s}")' for s in RESPONDED) + ')/A5)', '0%')
    x.kpi(Db, 7, 7, 'INTERVIEW RATE', f'=IF(A5=0,0,COUNTIFS({AP("L")},"<>",{AP("I")},"<>Saved")/A5)', '0%')
    x.kpi(Db, 10, 1, 'OVERDUE FOLLOW-UPS', f'=COUNTIF({AP("O")},"OVERDUE FOLLOW-UP")', '0')
    x.kpi(Db, 10, 4, 'INTERVIEWS NEXT 7 DAYS', f'=COUNTIFS({AP("L")},">="&TODAY(),{AP("L")},"<="&(TODAY()+7))', '0')
    x.kpi(Db, 10, 7, 'OFFERS', f'=COUNTIF({AP("I")},"Offer")+COUNTIF({AP("I")},"Accepted")', '0')
    x.kpi(Db, 13, 1, 'SAVED (NOT YET APPLIED)', f'=COUNTIF({AP("I")},"Saved")', '0')
    x.kpi(Db, 13, 4, 'NETWORKING CONTACTS', '=COUNTA(Networking!$B$5:$B$504)', '0')
    x.kpi(Db, 13, 7, 'AVG DAYS SINCE APPLYING (ACTIVE)', f'=IFERROR(AVERAGEIFS({AP("P")},{AP("I")},"Applied"),0)', '0')
    x.section(Db, 'A17', 'Applications by status')
    x.headers(Db, 18, ['Status', 'Count'], fill='F0A23B')
    for i in range(len(STATUSES)):
        Db[f'A{19+i}'] = f'=Settings!A{12+i}'; Db[f'B{19+i}'] = f'=COUNTIF({AP("I")},A{19+i})'
    x.grid(Db, 19, 27, 1, 2)
    x.section(Db, 'D17', 'Applications by source')
    x.headers(Db, 18, ['Source', 'Count', '', 'Responses'], col=4, fill='F0A23B')
    for i in range(len(SOURCES)):
        r = 19 + i
        Db[f'D{r}'] = f'=Settings!F{12+i}'
        Db[f'E{r}'] = f'=IF(D{r}="","",COUNTIFS({AP("D")},D{r},{AP("I")},"<>Saved"))'
        Db[f'G{r}'] = f'=IF(D{r}="","",' + '+'.join(f'COUNTIFS({AP("D")},D{r},{AP("I")},"{s}")' for s in RESPONDED) + ')'
    x.grid(Db, 19, 25, 4, 7)
    x.section(Db, 'A30', 'Needs attention')
    x.headers(Db, 31, ['Company — role', 'Flag', '', 'Date'], fill='D94F3D')
    for r in range(5, 5 + NA):
        A[f'R{r}'] = f'=IF(OR(O{r}="",O{r}="DEADLINE PASSED"),"",ROW())'
    A.column_dimensions['R'].hidden = True
    for i in range(8):
        r = 32 + i
        Db[f'Z{r}'] = f'=IFERROR(SMALL({AP("R")},{i + 1}),"")'
        Db[f'A{r}'] = f'=IF(Z{r}="","",INDEX(Applications!$A:$A,Z{r})&" — "&INDEX(Applications!$B:$B,Z{r}))'
        Db[f'B{r}'] = f'=IF(Z{r}="","",INDEX(Applications!$O:$O,Z{r}))'
        Db[f'D{r}'] = f'=IF(Z{r}="","",IF(B{r}="INTERVIEW SOON",INDEX(Applications!$L:$L,Z{r}),IF(LEFT(B{r},8)="DEADLINE",INDEX(Applications!$F:$F,Z{r}),INDEX(Applications!$K:$K,Z{r}))))'
    Db.column_dimensions['Z'].hidden = True
    x.grid(Db, 32, 39, 1, 4, fmt={4: 'dd mmm yyyy'})
    for flag, bg, fg in (('OVERDUE FOLLOW-UP', 'FDE2DC', 'B5422B'), ('FOLLOW UP TODAY', 'FFF1D6', '9A6A10'), ('INTERVIEW SOON', 'E3F6EA', '1E7B46'), ('DEADLINE SOON', 'EEF2FF', '2D5BFF')):
        x.cf(Db, 'B32:B39', f'B32="{flag}"', bg, fg, bold=True)
    x.chart(Db, 'bar', 'J4', Reference(Db, min_col=2, min_row=18, max_row=27), Reference(Db, min_col=1, min_row=19, max_row=27), 'Applications by status', w=14, hgt=7.5)
    x.chart(Db, 'col', 'J20', Reference(W, min_col=2, min_row=4, max_row=16), Reference(W, min_col=1, min_row=5, max_row=16), 'Applications per week', w=14, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Job Search Command Center', price='$12', tagline='Plan, track and manage every application, contact, follow-up and interview — a workbook with 18 templates plus a job search tracker spreadsheet with automatic follow-up alerts.',
    cover_text='THE JOB SEARCH COMMAND CENTER — Workbook · 18 templates · Application tracker with follow-up alerts · Dashboard · Offer comparison',
    description="""Bring order to your job search. **The Job Search Command Center** helps you set a clear target, apply strategically, follow up on time, prepare for interviews and compare offers — all in one organised system.

**Workbook with 18 templates:** job search strategy workbook · career objective worksheet · skills inventory · experience inventory (with STAR achievement bank) · job search weekly planner · company research worksheet · job application tracker · job description analysis sheet · application deadline tracker · recruiter contact database · networking activity log · follow-up schedule (with 6 example messages) · interview preparation checklist (with common questions) · interview notes template · application outcome tracker · weekly job search review · monthly progress dashboard · job offer comparison worksheet.

**Job Search Tracker spreadsheet:** company, job title, application date, job URL, contact person, status, follow-up date, interview date and outcome — with **automatic overdue follow-up highlighting**, interview and deadline alerts, contacts, networking log, interview log, weighted offer comparison and a dashboard of application statistics. Blank and sample versions, formula-tested.

Every template is also a **separate editable Word file**.

*Honest note: this system helps you stay organised; it cannot guarantee interviews or offers.*""",
    customer='Job seekers, career changers, graduates and anyone actively applying for jobs who wants a calm, organised process.',
    benefits=['Know exactly which applications need follow-up', 'Never miss a closing date or interview', 'Target roles that genuinely fit', 'Tailor applications using job description analysis', 'Build a bank of STAR stories for interviews',
              'Keep recruiter and networking contacts organised', 'See your response and interview rates', 'Review and adjust every week', 'Compare offers objectively', 'Feel more in control of the process'],
    included=['Job Search Workbook (PDF, Letter & A4 + fillable)', '18 templates as separate editable DOCX files', 'Job Search Tracker spreadsheet — blank & sample', '6 follow-up message examples', 'Quick-Start Guide'],
    how=['Define your target and inventory your skills and experience.', 'Plan each week and research companies.', 'Log applications — follow-up dates calculate automatically.', 'Prepare for interviews and record outcomes.', 'Review weekly and compare offers.'],
    faq=[('Will this get me a job?', 'No tool can promise that. It helps you run an organised, consistent search and learn what is working.'), ('Does it work for any industry?', 'Yes — the templates and tracker are general and editable.'),
         ('How do the follow-up alerts work?', 'The follow-up date defaults to your application date plus a number of days you choose. If it passes while the status is still Applied or Follow-up sent, the row is highlighted.'),
         ('Can I use it on paper?', 'Yes — print the workbook, use the fillable PDF or the Word templates.'), ('Which spreadsheet apps work?', 'Excel 2016+ / Microsoft 365, tested in LibreOffice Calc. Google Sheets supports the functions used but was not tested directly.')],
    alt_titles=['Job Application Tracker & Planner', 'Job Hunt Organizer', 'Job Search Planner Workbook', 'Career Search Command Center', 'Job Search Tracker Spreadsheet & Workbook'],
    keywords=['job search tracker', 'job application tracker', 'job hunt planner', 'job search spreadsheet', 'interview preparation', 'career planner', 'job search organizer', 'resume planning', 'networking tracker', 'job offer comparison'],
    pins=['Job application tracker that highlights follow-ups', 'Weekly job search planner', 'How to analyse a job description', 'STAR story worksheet for interviews', 'Follow-up email examples after applying', 'Interview preparation checklist',
          'Compare job offers with a weighted score', 'Networking log for job seekers', 'Job search strategy in 30 days', 'Monthly job search review'],
    carousels=['Run your job search like a project', '5 follow-ups every job seeker needs', 'Analyse a job description in 10 minutes', 'Your STAR story bank', 'Inside the Job Search Command Center'],
    ads=['Tracker with red overdue rows: "Never forget a follow-up."', 'Dashboard: "See your response rate."', 'Workbook spread: "Plan, apply, interview, decide."', 'Offer comparison: "Choose with confidence."', 'Weekly planner: "A calm weekly rhythm."'],
    hooks=['Lost track of where you applied?', 'Which applications need a follow-up today?', 'A job search is a project. Run it like one.', 'Stop guessing — track what works.', 'Two offers? Compare them properly.'],
    upsells=['Ultimate Interview Preparation Workbook (Product 23)', 'Professional Résumé Template Pack (Product 24)', 'Bundle: Career Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Job_Search_Workbook', 'Workbook with 18 templates', docx=True, docx_desc='Full workbook in one editable Word file', fillable=True)
    qs = quickstart(P, T, 'Welcome! Set your target in the workbook, then log every application in the tracker.',
                    [('Plan', 'Strategy, objective, skills, experience.'), ('Search', 'Weekly planner, research, job analysis.'), ('Track', 'Applications, deadlines, follow-ups.'), ('Interview', 'Prep, notes, outcomes.'), ('Review', 'Weekly review, monthly dashboard, offers.')],
                    [('Job_Search_Workbook_*.pdf', 'Workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Templates_US_LETTER / A4', '18 separate DOCX templates'), ('Job_Search_Tracker_BLANK / SAMPLE.xlsx', 'Tracker')],
                    sheet_steps=[('Settings', 'Goal & follow-up days.'), ('Applications', 'One row per job.'), ('Contacts / Networking', 'People & conversations.'), ('Interviews / Offers', 'Rounds & comparison.'), ('Dashboard', 'Statistics & alerts.')],
                    tips=['Tailor, don\'t spray', 'Follow up politely', 'Review every Friday', 'Rest is part of the plan', 'No guaranteed outcomes'], photo='job4')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, wb, 'Templates', 'tid', 'Template')
    blank, samp = (P.path('SPREADSHEETS', f'Job_Search_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE'))
    spreadsheet(False, blank); spreadsheet(True, samp)
    P.add_file('SPREADSHEETS/Job_Search_Tracker_BLANK.xlsx', 'Job search tracker — blank'); P.add_file('SPREADSHEETS/Job_Search_Tracker_SAMPLE.xlsx', 'Job search tracker — sample data')

    apps = APPS
    sent = sum(1 for a in apps if a[8] != 'Saved')
    active = sum(1 for a in apps if a[8] in ACTIVE)
    resp = sum(1 for a in apps if a[8] in RESPONDED)
    ivr = sum(1 for a in apps if a[10] and a[8] != 'Saved')
    wk = TODAY - dt.timedelta(days=TODAY.weekday())
    this_week = sum(1 for a in apps if a[4] and a[4] >= wk and a[4] < wk + dt.timedelta(days=7))

    def fu(a):
        return a[9] if a[9] else (a[4] + dt.timedelta(days=FOLLOW) if a[4] else None)

    def flag(a):
        st, dl, iv = a[8], a[5], a[10]
        if st == 'Saved' and dl:
            return ('DEADLINE PASSED' if dl < TODAY else 'DEADLINE SOON') if (dl - TODAY).days <= 7 else ''
        if iv and st == 'Interviewing':
            return 'INTERVIEW SOON' if iv >= TODAY and (iv - TODAY).days <= 7 else ''
        f = fu(a)
        if st in ('Applied', 'Follow-up sent') and f:
            return 'OVERDUE FOLLOW-UP' if f < TODAY else ('FOLLOW UP TODAY' if f == TODAY else '')
        return ''
    flags = [flag(a) for a in apps]
    od = flags.count('OVERDUE FOLLOW-UP')
    iv7 = sum(1 for a in apps if a[10] and TODAY <= a[10] <= TODAY + dt.timedelta(days=7))
    first = next(i for i, f in enumerate(flags) if f and f != 'DEADLINE PASSED')
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    EMPTY = lambda v: v in (None, '')
    wts = [5, 3, 3, 3, 4, 2, 5, 4, 4, 3]; sa = [4, 3, 3, 4, 2, 2, 5, 4, 4, 4]; sb = [3, 4, 4, 3, 5, 4, 3, 3, 4, 4]
    ta = sum(w * s for w, s in zip(wts, sa)); tb = sum(w * s for w, s in zip(wts, sb))
    checks = [('Dashboard', 'A5', sent, f'Applications sent {sent}'), ('Dashboard', 'D5', this_week, f'This week {this_week}'), ('Dashboard', 'A8', active, f'Active {active}'), ('Dashboard', 'D8', near(resp / sent), f'Response rate {resp}/{sent}'),
              ('Dashboard', 'G8', near(ivr / sent), f'Interview rate {ivr}/{sent}'), ('Dashboard', 'A11', od, f'Overdue follow-ups {od}'), ('Dashboard', 'D11', iv7, f'Interviews next 7 days {iv7}'), ('Dashboard', 'G11', 1, 'Offers 1'),
              ('Dashboard', 'A14', 2, 'Saved 2'), ('Dashboard', 'D14', len(NETWORK), 'Networking contacts'), ('Dashboard', 'B32', flags[first], f'First attention flag {flags[first]}'),
              ('Applications', 'O5', EMPTY, 'Rejected — no flag'), ('Applications', 'O6', flags[1] or EMPTY, f'Harbourview {flags[1]}'), ('Applications', 'O8', flags[3] or EMPTY, f'Bluegate {flags[3]}'),
              ('Applications', 'O9', flags[4] or EMPTY, f'Fernway {flags[4]}'), ('Applications', 'O12', flags[7] or EMPTY, f'Tidewater {flags[7]}'), ('Applications', 'O13', flags[8] or EMPTY, f'Summit {flags[8]}'),
              ('Applications', 'O15', flags[10] or EMPTY, f'Greenfield {flags[10]}'), ('Applications', 'K9', lambda v: str(v)[:10] == (APPS[4][4] + dt.timedelta(days=FOLLOW)).isoformat(), 'Auto follow-up date'),
              ('Applications', 'K8', lambda v: str(v)[:10] == APPS[3][9].isoformat(), 'Override follow-up date'), ('Dashboard', 'B20', 4, 'Status Applied = 4'), ('Dashboard', 'E19', 3, 'Job board applications 3'),
              ('Offers', 'C17', ta, f'Offer A weighted {ta}'), ('Offers', 'D17', tb, f'Offer B weighted {tb}'), ('Offers', 'C20', 'Copperleaf — Insights Analyst' if ta >= tb else 'Harbourview — Reporting Analyst', 'Leading offer'),
              ('Weekly', 'B16', this_week, 'Weekly this week')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank applications 0'), ('Dashboard', 'D8', 0, 'Blank response rate 0'), ('Offers', 'C20', '—', 'Blank leading offer dash')]))
    pg = wb.find
    pv = Previews(P, T, ['job5', 'job3', 'job4'], P.path('PDF', 'Job_Search_Workbook_US_LETTER.pdf'),
                  [pg('Job description analysis'), pg('Job search weekly planner'), pg('Experience inventory — achievement bank'), pg('Interview preparation checklist'), pg('Job offer comparison'), pg('Company research worksheet'),
                   pg('Follow-up message examples'), pg('Skills inventory'), pg('Weekly job search review')],
                  ['18 templates', 'Follow-up alerts', 'Dashboard', 'Offer comparison'],
                  ['Job search strategy workbook', 'Career objective worksheet', 'Skills & experience inventories', 'STAR achievement bank', 'Weekly planner', 'Company research & job description analysis', 'Application & deadline trackers',
                   'Recruiter database & networking log', 'Follow-up schedule + 6 message examples', 'Interview prep, notes & outcomes', 'Weekly review & monthly dashboard', 'Job offer comparison', 'Tracker spreadsheet with alerts'],
                  labels={pg('Job description analysis'): 'Job description analysis', pg('Job search weekly planner'): 'Weekly planner', pg('Experience inventory — achievement bank'): 'STAR stories', pg('Interview preparation checklist'): 'Interview prep',
                          pg('Job offer comparison'): 'Offer comparison', pg('Company research worksheet'): 'Company research', pg('Follow-up message examples'): 'Follow-up messages', pg('Skills inventory'): 'Skills inventory', pg('Weekly job search review'): 'Weekly review',
                          'use_head': 'Your whole job search, organised', 'use_sub': 'Plan, apply, follow up, interview and decide — with a clear system.',
                          'files': [('PDF', 'Workbook — Letter & A4'), ('DOCX', '18 editable templates'), ('XLSX', 'Tracker — blank & sample'), ('PDF', 'Quick-start guide')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Applications', max_rows=10, max_cols=15, start_row=4, title='Job_Search_Tracker.xlsx', col_w=[130, 110, 60, 90, 74, 66, 150, 110, 90, 66, 74, 74, 80, 54, 130]),
                  xlsx_slides=[('Job search dashboard', 'See what\'s working — and what needs attention', 'Applications, response and interview rates, overdue follow-ups, upcoming interviews and source breakdowns.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=36, max_cols=8, start_row=4, title='Job_Search_Tracker.xlsx — Dashboard', col_w=[250, 130, 20, 200, 110, 20, 200, 90])),
                               ('Offer comparison', 'Two offers? Compare them properly', 'Weight what matters to you, score each offer and see a clear weighted total.',
                                xlsx_html(recalc(samp), 'Offers', max_rows=17, max_cols=5, start_row=4, title='Job_Search_Tracker.xlsx — Offers', col_w=[260, 80, 230, 230, 120]))])
    pv.build()
    finish(P, 'A job search management system: workbook with 18 templates (also as separate Word files) and a formula-tested job search tracker with automatic overdue follow-up highlighting, contacts, networking, interviews, offer comparison and a dashboard.',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/Job_Search_Workbook_*.pdf` (or the fillable PDF / Word templates).\n3. Track applications in `SPREADSHEETS/Job_Search_Tracker_BLANK.xlsx`.', SALES, compat=COMPAT, extra=NOTE)


if __name__ == '__main__':
    build()
