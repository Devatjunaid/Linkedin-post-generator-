from products.common import *
import datetime as dt
from openpyxl.styles import Font

T = Theme(head='Fraunces', body='Inter', paper='#FFFFFF', ink='#1E2A3A', muted='#5F6B7A', accent='#3B6FE0', accent2='#F2A93B',
          soft='#EEF3FD', line='#D8E2F6', header='left', cb='round', head_weight=600, radius='10px', head_track='-0.01em', body_size='9.5pt', extra_css='.raw:has(.cn){display:flex;flex-direction:column;min-height:0}.cn{flex:1}')
CARD_CSS = '''.rc{height:100%;border-radius:12px;border:1.3px solid var(--c);display:flex;flex-direction:column;overflow:hidden;background:#fff}
.rc-h{background:var(--c);color:#fff;padding:9px 16px;display:flex;justify-content:space-between;align-items:center;font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;font-weight:700}
.rc-t{padding:14px 16px 6px;font-family:var(--head);font-size:19pt;font-weight:600;color:var(--ink);line-height:1.2}
.rc-b{padding:6px 16px;font-size:10.5pt;line-height:1.5;color:#333}.rc-b b{color:var(--c)}
.rc-l{flex:1;margin:8px 16px 6px;font-size:6.8pt;letter-spacing:.14em;text-transform:uppercase;color:var(--c);font-weight:700;border-top:1px dashed var(--line);padding-top:6px;background:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.3in + 1px);background-position:0 0.12in}
.rc-ex{margin:0 14px 14px;background:var(--soft);border-radius:8px;padding:10px 12px;font-size:9.6pt;line-height:1.4;color:#444}
.fc{height:100%;border:1.3px dashed var(--line);border-radius:12px;display:flex;flex-direction:column;padding:10px 14px}
.fc-h{display:flex;justify-content:space-between;font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:700}
.fc-b{flex:1;display:flex;align-items:center;justify-content:center;color:#c3cbe0;font-family:var(--head);font-size:11pt}
.fc-f{display:flex;gap:10px;font-size:7pt;color:var(--muted)}.fc-f span{flex:1;border-bottom:1px solid var(--line);padding-bottom:2px}
'''
TC = Theme(**{**T.__dict__, 'extra_css': CARD_CSS})
P = Product(25, '25_STUDENT_STUDY_REVISION_SYSTEM', 'The Student Study & Revision System',
            'A reusable study system: 50+ page workbook with 20 templates, 10 revision techniques, a 30-day challenge, revision cards and a study tracker spreadsheet.', T, '$12', 'Education')
NOTE = 'This system helps you organise and practise effectively. Results depend on many factors; it cannot guarantee grades.'

TECH = [
    ('Active recall', 'Close your notes and try to remember the information before checking.', 'After reading about photosynthesis, write down the inputs, outputs and stages from memory, then check and correct in a different colour.', 'Memorising facts, processes and definitions'),
    ('Spaced repetition', 'Review material at increasing intervals — e.g. after 1, 3, 7, 14 and 30 days.', 'Learn ten French verbs on Monday, review Tuesday, Thursday, next Monday and two weeks later. Move any you forget back to day 1.', 'Vocabulary, formulas, key dates'),
    ('Practice testing', 'Answer exam-style questions under realistic conditions.', 'Complete a past-paper style question on quadratic equations in 20 minutes with no notes, then mark it using a mark scheme.', 'Exam technique and timing'),
    ('Interleaving', 'Mix different topics or problem types in one session.', 'Instead of 20 algebra questions, do 5 algebra, 5 geometry, 5 statistics and 5 ratio — you practise choosing the method.', 'Maths, sciences, problem-solving'),
    ('Elaboration', 'Ask "why?" and "how?" and connect new ideas to what you already know.', 'Explain why rising interest rates might reduce consumer spending, linking to borrowing costs and saving incentives.', 'Understanding, essays, cause and effect'),
    ('Feynman technique', 'Explain a topic in simple words as if teaching a younger student. Gaps show what to relearn.', 'Explain how a vaccine works to an imaginary 12-year-old; where you get stuck, return to your notes.', 'Complex concepts'),
    ('Dual coding', 'Combine words with visuals — diagrams, timelines, flowcharts.', 'Turn a page of notes about the causes of a historical conflict into a timeline with short labels and icons.', 'Processes, timelines, relationships'),
    ('Mind mapping', 'Organise a topic visually with branches from a central idea.', 'Put "Romeo and Juliet" in the centre with branches for themes, characters, key quotes and context.', 'Overviews and connections'),
    ('Blurting', 'Write everything you remember about a topic on a blank page, then compare with notes.', 'Spend five minutes writing all you know about the water cycle, then fill gaps from your textbook in a second colour.', 'Quick knowledge checks'),
    ('Pomodoro focus', 'Study in focused blocks (e.g. 25 minutes) followed by short breaks.', 'Four 25-minute blocks with 5-minute breaks, then a longer 20-minute break. Phone in another room.', 'Concentration and starting tasks'),
]
SUBJ_EX = [
    ('Mathematics', ['Practice questions daily (interleaved topics)', 'Formula sheet reviewed with spaced repetition', 'One timed past-paper section each week', 'Error log: note why each mistake happened']),
    ('History', ['Timeline of key events and dates (dual coding)', 'Flashcards for causes, consequences and key figures', 'Plan one essay outline per week', 'Practise source analysis questions']),
    ('Biology', ['Diagram drawing from memory (blurting)', 'Key term flashcards with spaced repetition', 'Explain processes aloud (Feynman technique)', 'Exam questions on required practicals']),
    ('English Literature', ['Quote bank with themes (5 quotes per theme)', 'Mind map for each character and theme', 'Timed paragraph practice (PEE / PEEL)', 'Compare two texts in a short plan']),
    ('Languages', ['10 new words a day with spaced repetition', 'Speak for 2 minutes on a topic and record it', 'Grammar practice with mixed tenses', 'Read a short article and summarise in the language']),
    ('Business / Economics', ['Key definitions flashcards', 'Case study practice with real-world examples', 'Draw and label diagrams from memory', 'Evaluate: write "however" paragraphs']),
]
CHALLENGE = ['Set up your study space and remove one distraction', 'List every subject and exam date', 'Try a 25-minute Pomodoro session', 'Write a blurt page for one topic', 'Make 10 flashcards', 'Plan next week in the timetable', 'Rest day: review your week',
             'Try active recall on yesterday\'s topic', 'Do one practice question under timed conditions', 'Teach a topic aloud (Feynman)', 'Create a mind map', 'Review flashcards from Day 5', 'Log your distractions for one session', 'Rest day: weekly review',
             'Interleave three topic types', 'Turn notes into a diagram', 'Complete a topic mastery check', 'Study with phone in another room', 'Write an exam answer plan', 'Spaced review of week 1 topics', 'Rest day: progress review',
             'Do a mini mock (30 minutes)', 'Mark it and log mistakes', 'Relearn your two weakest topics', 'Explain a topic to a friend or family member', 'Two Pomodoros on your hardest subject', 'Review all flashcards due', 'Rest day: celebrate progress',
             'Plan your next 30 days', 'Reflect: what worked best for you?']


def workbook():
    d = Doc(P.info, 'Student Study & Revision System', T, short='Study & Revision System')
    d.cover('The Student *Study* & Revision System', 'Organise classes, assignments, revision and exams — and study in ways that work.', photo='st1', style='split', kicker='Workbook', badge='20 templates')
    d.page('How to use this system', [
        Lead('This workbook is reusable: print the pages you need each term, or type into the fillable PDF. Pair it with the study tracker spreadsheet for automatic deadlines, review dates and progress charts.'),
        Steps([('Set up', 'Profile, subjects and semester overview (Templates 01–03).'), ('Plan', 'Weekly timetable, daily planner, assignments, deadlines and exams (04–08).'), ('Revise', 'Revision calendar, topic mastery, active recall, spaced repetition and flashcards (09–13).'),
               ('Practise & track', 'Practice questions, mock scores, study sessions and distractions (14–17).'), ('Review', 'Progress review, exam day checklist and post-exam reflection (18–20).')]),
        Cols([Box('Also inside', [Checklist(['10 bonus templates', '10 revision techniques with examples', 'Sample weekly study plan', 'Subject-specific planning examples', '30-day study improvement challenge'], compact=True)])],
             [Box('Included separately', [Checklist(['Printable revision cards', 'Study tracker spreadsheet (Excel + Google Sheets copy)', 'Editable Word templates'], compact=True)])]),
        Callout(NOTE, 'Honest note'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {kicker}')
            d.pages[-1].tid = n[0]

    d.divider('Set Up', 'Your profile, subjects and term at a glance.', photo='st5')
    tp('Student profile sheet', [
        Fields(['Name', 'School / college / university', 'Year / level', 'Course', 'Academic year', 'Student ID (optional)'], cols=2),
        Table([('Question', 2.2), ('My answer', 3.8)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[[q, ''] for q in ['My goals for this year', 'Grades or results I\'m aiming for', 'When and where I study best', 'Subjects I find easiest / hardest', 'My biggest study challenge', 'Who I can ask for help', 'How I will reward progress']]),
        Box('Key contacts', [Table([('Name', 1.8), ('Role', 1.6), ('Contact', 2.6)], rows=4, rowh='0.34in')], tone='soft'),
    ], 'Set up')
    tp('Subject information register', [
        Table([('Subject', 1.2), ('Teacher / lecturer', 1.1), ('Room / link', 0.8), ('Exam board / code', 0.9), ('Target', 0.6), ('Current', 0.6), ('Resources', 0.8)], rows=10, rowh='0.62in'),
        Callout('Keep course specifications or syllabus documents in one folder so you can check exactly what each exam covers.', 'Tip'),
    ], 'Set up')
    tp('Semester overview', [
        Fields(['Term / semester', 'Start date', 'End date', 'Holidays / breaks'], cols=2),
        Table([('Week', 0.5), ('Dates', 0.9), ('Assignments due', 1.6), ('Tests / exams', 1.3), ('Events / notes', 1.7)], rows=0, rowh='0.42in', first_col_bold=True, data=[[str(i), '', '', '', ''] for i in range(1, 17)]),
    ], 'Set up')
    d.divider('Plan', 'Timetables, planners, assignments and exams.', photo='st2')
    tp('Weekly study timetable', [
        Fields(['Week of', 'Study hours goal'], cols=2),
        Table([('Time', 0.75), *[(dd, 0.75) for dd in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']]], rows=0, rowh='0.52in', first_col_bold=True, data=[[t, '', '', '', '', '', '', ''] for t in ['7–8', '8–9', '9–10', '10–11', '11–12', '12–1', '1–2', '2–3', '3–4', '4–5', '5–6', '6–7', '7–8', '8–9']]),
    ], 'Plan')
    tp('Daily study planner', [
        Fields(['Date', 'Energy (1–5)', 'Hours planned', 'Hours done'], cols=4),
        Cols([Box('Top 3 priorities', [Checklist(['', '', ''], compact=True)]), Box('Study blocks', [Table([('Time', 0.7), ('Subject / task', 1.6), ('✓', 0.3)], rows=8, rowh='0.38in', check_cols={2})])],
             [Box('To do', [Checklist([''] * 8, compact=True)]), Box('Review today (spaced repetition)', [Lines(4)]), Box('Wins & notes', [Lines(4)])]),
    ], 'Plan')
    tp('Assignment tracker', [
        Table([('Subject', 0.9), ('Assignment', 1.7), ('Set', 0.6), ('Due', 0.6), ('Priority', 0.6), ('Status', 0.8), ('Grade', 0.8)], rows=18, fill=True),
        Callout('Break big assignments into steps: research → plan → draft → edit → submit. Put each step in your planner.', 'Tip'),
    ], 'Plan')
    tp('Deadline tracker', [
        Table([('Due date', 0.8), ('Subject', 1.0), ('What', 1.9), ('Start by', 0.8), ('Submitted', 0.7), ('Notes', 0.8)], rows=0, rowh='0.42in', check_cols={4}, data=[[''] * 6 for _ in range(18)]),
    ], 'Plan')
    tp('Exam schedule', [
        Table([('Date', 0.7), ('Time', 0.6), ('Subject / paper', 1.6), ('Location / seat', 1.0), ('Length', 0.6), ('Equipment', 1.0), ('Ready?', 0.5)], rows=0, rowh='0.46in', check_cols={6}, data=[[''] * 7 for _ in range(14)]),
        Callout('Add every exam to your phone calendar with two reminders, and check the official timetable again a week before.', 'Tip'),
    ], 'Plan')
    d.divider('Revise', 'Plan revision and use techniques that work.', photo='st4')
    tp('Revision calendar', [
        Fields(['Month', 'Exams this month'], cols=2),
        Table([(dd, 0.857) for dd in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']], rows=6, rowh='1.15in'),
        Prose('Write the subject and topic in each day. Mark exam days clearly and leave one lighter day each week.'),
    ], 'Revise')
    tp('Topic mastery tracker', [
        Fields(['Subject', 'Exam date'], cols=2),
        Table([('Topic', 2.0), ('RAG start', 0.6), ('Notes made', 0.6), ('Recall test', 0.6), ('Practice Qs', 0.6), ('RAG now', 0.6), ('Next step', 1.0)], rows=0, rowh='0.42in', check_cols={2, 3, 4}, data=[[''] * 7 for _ in range(16)]),
        Prose('RAG = Red (not confident), Amber (partly), Green (confident). Focus revision on red and amber topics.'),
    ], 'Revise')
    tp('Active recall worksheet', [
        Fields(['Subject', 'Topic', 'Date'], cols=3),
        Cols([Box('1 · Write everything I remember (no notes)', [Lines(14)])], [Box('2 · Check notes — add what I missed (new colour)', [Lines(14)])]),
        Table([('Question to test myself next time', 4.2), ('Answer location', 1.8)], rows=4, rowh='0.42in'),
    ], 'Revise', more=[('Active recall worksheet — question & answer', [Fields(['Subject', 'Topic'], cols=2),
                                                                         Table([('Question (write before testing)', 2.6), ('My answer from memory', 2.4), ('✓ / ✗', 0.5), ('Fix', 0.5)], rows=12, rowh='0.6in')])])
    tp('Spaced repetition tracker', [
        Prose('Review each topic on the days shown after first learning it. If you struggle, restart from Day 1.'),
        Table([('Topic', 1.7), ('Learned', 0.65), ('+1 day', 0.6), ('+3 days', 0.6), ('+7 days', 0.6), ('+14 days', 0.6), ('+30 days', 0.65)], rows=0, rowh='0.42in', data=[[''] * 7 for _ in range(16)]),
        Callout('The spreadsheet calculates each next review date for you and flags topics that are due today.', 'Tip'),
    ], 'Revise')
    fc = lambda: Box('', [Table([('Front — question / term', 3.0), ('Back — answer / definition', 3.0)], rows=6, rowh='0.95in')])
    tp('Flashcard creation templates', [Prose('Write one idea per card. Cut along the lines or fold down the middle so the answer is hidden.'), fc()], 'Revise',
       more=[('Flashcard creation templates (2)', [fc(), Callout('Keep cards short: a question you can answer in a few seconds. Make "reverse" cards too (answer → question).', 'Tip')])])
    d.divider('Practise & Track', 'Practice questions, mocks, sessions and focus.', photo='st6')
    tp('Practice question log', [
        Table([('Date', 0.6), ('Subject / topic', 1.4), ('Source', 0.9), ('Marks', 0.6), ('Out of', 0.6), ('Mistake type', 1.0), ('Fix / lesson', 0.9)], rows=18, fill=True),
        Prose('Mistake types: K = knowledge gap · M = misread question · T = timing · C = careless · E = exam technique.'),
    ], 'Practise')
    tp('Mock exam score tracker', [
        Table([('Date', 0.6), ('Subject / paper', 1.6), ('Score', 0.6), ('Out of', 0.6), ('%', 0.5), ('Target %', 0.6), ('Weakest area', 1.5)], rows=14, rowh='0.42in'),
        Cols([Box('Patterns I notice', [Lines(4)])], [Box('Actions before the next mock', [Lines(4)])]),
    ], 'Practise')
    tp('Study session log', [
        Table([('Date', 0.6), ('Start–end', 0.8), ('Subject', 0.9), ('Technique', 1.0), ('Focus 1–5', 0.6), ('What I covered', 1.6), ('Mins', 0.5)], rows=18, fill=True),
    ], 'Track')
    tp('Distraction recording worksheet', [
        Prose('Notice what pulls your attention away. Awareness is the first step to fixing it.'),
        Table([('Date / time', 0.9), ('Distraction', 1.6), ('Trigger (boredom, tired, phone…)', 1.6), ('Minutes lost', 0.7), ('Fix to try', 1.2)], rows=12, rowh='0.42in'),
        Cols([Checklist(['Phone in another room', 'Website blocker during sessions', 'Water and snacks ready', 'Tidy desk before starting', 'Tell people when you\'re studying'], title='Fixes to try', compact=True)], [Box('My biggest distraction & plan', [Lines(5)])]),
    ], 'Track')
    d.divider('Review', 'Reflect, prepare and finish strong.', photo='st7')
    tp('Study progress review', [
        Fields(['Period (week / month)', 'Total study hours'], cols=2),
        Table([('Subject', 1.4), ('Hours', 0.6), ('Topics now green', 0.9), ('Practice %', 0.8), ('Confidence 1–5', 0.9), ('Focus next', 1.4)], rows=8, rowh='0.42in'),
        Table([('Question', 2.4), ('Reflection', 3.6)], rows=0, rowh='0.6in', first_col_bold=True, data=[[q, ''] for q in ['What worked well?', 'What didn\'t work?', 'Which technique helped most?', 'What will I change next?']]),
    ], 'Review')
    tp('Exam day checklist', [
        Fields(['Exam', 'Date & time', 'Location / seat', 'Arrive by'], cols=2),
        Cols([Checklist(['Pack bag the night before', 'Pens (black) + spares', 'Pencil, ruler, eraser', 'Calculator (approved) + batteries', 'Clear water bottle', 'ID / candidate number', 'Watch (if allowed)'], title='The night before')],
             [Checklist(['Good sleep', 'Breakfast', 'Light review only — no new topics', 'Arrive early', 'Toilet before the exam', 'Phone off and handed in', 'Deep breaths'], title='On the day')]),
        Box('In the exam', [Checklist(['Read instructions and all questions first', 'Check marks per question to plan time', 'Answer the questions you know first', 'Leave time to check answers'], compact=True, cols=2)], tone='soft'),
        Lines(3, 'A calm thought for exam day', fill=True),
    ], 'Exam')
    tp('Post-exam reflection', [
        Fields(['Exam', 'Date', 'How I felt (1–5)', 'Expected result'], cols=2),
        Table([('Question', 2.4), ('Reflection', 3.6)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[q, ''] for q in ['Which questions went well?', 'Where did I struggle?', 'Was my timing right?', 'What revision helped most?', 'What will I do differently next time?', 'Topics to revisit (if there\'s another paper)']]),
        Box('When results arrive', [Fields(['Result', 'Compared with target', 'Next step'], cols=3)], tone='soft'),
    ], 'Exam')

    d.divider('Bonus Templates', 'Ten extra pages for notes, goals, essays and exam countdowns.', photo='st2')
    tp('Termly goals', [
        Fields(['Term / semester', 'Date set'], cols=2),
        Table([('Subject', 1.3), ('Goal (specific)', 2.2), ('Why it matters', 1.3), ('First step', 1.2)], rows=8, rowh='0.62in'),
        Cols([Box('Habits that will help', [Checklist([''] * 5, compact=True)])], [Box('How I will celebrate', [Lines(5)])]),
    ], 'Bonus')
    tp('Monthly overview', [
        Fields(['Month', 'Main focus'], cols=2),
        Table([(dd, 0.857) for dd in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']], rows=5, rowh='1.2in'),
        Cols([Box('Deadlines', [Lines(4)])], [Box('Exams & events', [Lines(4)])]),
    ], 'Bonus')
    tp('Cornell notes template', [
        Fields(['Subject', 'Topic', 'Date'], cols=3),
        Raw('<div class="cn" style="display:grid;grid-template-columns:1.8in 1fr;grid-template-rows:1fr 1.5in;border:1px solid var(--line);border-radius:10px;overflow:hidden;min-height:0">'
            '<div style="border-right:1px solid var(--line);padding:8px 10px;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:700">Cues & questions</div>'
            '<div style="padding:8px 10px;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:700;background:linear-gradient(to bottom,transparent calc(100% - 1px),var(--line) calc(100% - 1px));background-size:100% calc(0.3in + 1px);background-position:0 0.32in">Notes</div>'
            '<div style="grid-column:1/3;border-top:1px solid var(--line);padding:8px 10px;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:700;background:var(--soft)">Summary (in my own words)</div></div>',
            fill=True, docx_text=lambda w: w.table(['Cues & questions', 'Notes'], [['', '']] * 12, widths=[1.8, 4.6])),
    ], 'Bonus')
    tp('Weekly review', [
        Fields(['Week of', 'Study hours (goal / actual)'], cols=2),
        Table([('Question', 2.4), ('Reflection', 3.6)], rows=0, rowh='0.66in', first_col_bold=True,
              data=[[q, ''] for q in ['What did I complete this week?', 'Which topics improved?', 'What did I avoid — and why?', 'Which technique worked best?', 'Upcoming deadlines next week', 'My top 3 priorities for next week', 'One thing I\'m proud of']]),
        Fields(['Energy (1–5)', 'Stress (1–5)', 'Sleep average (hours)'], cols=3),
    ], 'Bonus')
    tp('Subject revision plan', [
        Fields(['Subject', 'Exam date(s)', 'Target', 'Weeks until exam'], cols=2),
        Table([('Week', 0.6), ('Topics to cover', 2.2), ('Technique', 1.1), ('Practice / past paper', 1.2), ('Done', 0.5)], rows=0, rowh='0.5in', first_col_bold=True, check_cols={4}, data=[[str(i), '', '', '', ''] for i in range(1, 11)]),
        Box('Resources', [Lines(3)], tone='soft'),
    ], 'Bonus')
    tp('Exam countdown — last 4 weeks', [
        Table([('Week', 0.9), ('Focus', 1.6), ('Daily actions', 2.6), ('Done', 0.5)], rows=0, rowh='0.9in', first_col_bold=True, check_cols={3},
              data=[['4 weeks', 'Cover every topic once', 'Notes → recall → flashcards for each topic', ''], ['3 weeks', 'Fix red topics', 'Relearn weakest topics; practice questions', ''],
                    ['2 weeks', 'Exam practice', 'Timed past-paper sections; mark and log mistakes', ''], ['Final week', 'Consolidate & rest', 'Short reviews, flashcards, good sleep — no cramming', '']]),
        Table([('Day', 0.9), ('Subject / topic', 3.0), ('✓', 0.4), ('Notes', 1.7)], rows=7, rowh='0.38in', check_cols={2}, title='This week'),
    ], 'Bonus')
    tp('Error log', [
        Prose('Write down every mistake from practice questions and mocks. Fixing patterns is one of the fastest ways to improve.'),
        Table([('Date', 0.6), ('Subject / topic', 1.3), ('Question', 1.2), ('What went wrong', 1.4), ('Type', 0.5), ('Correct method / fix', 1.0)], rows=16, rowh='0.42in'),
        Prose('Types: K = knowledge gap · M = misread · T = timing · C = careless · E = exam technique.'),
    ], 'Bonus')
    tp('Past paper tracker', [
        Table([('Subject', 1.1), ('Paper / year', 1.2), ('Date done', 0.7), ('Score', 0.6), ('%', 0.5), ('Timed?', 0.5), ('Marked?', 0.6), ('Key lesson', 0.8)], rows=0, rowh='0.42in', check_cols={5, 6}, data=[[''] * 8 for _ in range(18)]),
    ], 'Bonus')
    tp('Essay planning template', [
        Fields(['Subject', 'Question / title', 'Word count / time', 'Due'], cols=2),
        Table([('Section', 1.2), ('Main point', 1.9), ('Evidence / quote / example', 1.9), ('Analysis', 1.0)], rows=0, rowh='0.72in', first_col_bold=True,
              data=[['Introduction', '', '', ''], ['Paragraph 1', '', '', ''], ['Paragraph 2', '', '', ''], ['Paragraph 3', '', '', ''], ['Counter-argument', '', '', ''], ['Conclusion', '', '', '']]),
        Box('My argument in one sentence', [Lines(2)], tone='soft'),
    ], 'Bonus')
    tp('Study space & routine setup', [
        Cols([Checklist(['Clear desk, good light', 'Comfortable chair', 'Everything I need within reach', 'Water bottle', 'Phone out of sight', 'Timer for focus blocks', 'Headphones (if helpful)'], title='My study space')],
             [Checklist(['Same start time each day', 'Plan before I start', 'Hardest subject first', 'Breaks every 25–50 minutes', 'Finish with a quick review', 'Stop at a set time', 'Prepare tomorrow\'s plan'], title='My routine')]),
        Table([('Time of day', 1.4), ('Energy (1–5)', 0.9), ('Best for', 3.7)], rows=0, rowh='0.42in', first_col_bold=True, title='When do I study best?',
              data=[['Early morning', '', ''], ['Late morning', '', ''], ['Afternoon', '', ''], ['Evening', '', ''], ['Late evening', '', '']]),
        Lines(4, 'My ideal study day', fill=True),
    ], 'Bonus')

    d.divider('Techniques & Examples', 'Ten revision techniques, sample plans and a 30-day challenge.', photo='st1')
    for i in range(0, 10, 2):
        blocks = []
        for j, (t, how, ex, best) in enumerate(TECH[i:i + 2]):
            blocks.append(Box(f'{i + j + 1}. {t}', [Prose(how), Callout(ex, 'Example'), Raw(f'<div style="font-size:8.6pt"><b>Best for:</b> {esc(best)}</div>', docx_text=lambda w, best=best: w.para('Best for: ' + best)),
                                                         Lines(3, 'How I will use it')]))
        d.page(f'Revision techniques {i + 1}–{i + 2}', blocks, kicker='Techniques')
    d.page('Sample weekly study plan', [
        Prose('An example for a student with four subjects, classes on weekdays and exams in about eight weeks. Adapt the times to your own schedule.'),
        Table([('Time', 0.8), ('Mon', 0.74), ('Tue', 0.74), ('Wed', 0.74), ('Thu', 0.74), ('Fri', 0.74), ('Sat', 0.74), ('Sun', 0.74)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[['4:00–4:30', 'Review today\'s notes', 'Review today\'s notes', 'Review today\'s notes', 'Review today\'s notes', 'Review today\'s notes', '—', '—'],
                    ['4:30–5:20', 'Maths practice Qs', 'Biology recall', 'History timeline', 'English quotes', 'Assignment work', 'Maths timed paper', 'Rest'],
                    ['5:20–5:30', 'Break', 'Break', 'Break', 'Break', 'Break', 'Break', '—'],
                    ['5:30–6:20', 'Biology flashcards', 'English essay plan', 'Maths interleaved', 'History sources', 'Flashcards (due)', 'Mark & error log', 'Plan next week (20 min)'],
                    ['Evening', 'Free', 'Homework', 'Free', 'Homework', 'Free', 'Free', 'Free']]),
        Cols([Box('Why it works', [Checklist(['Short daily review (spaced repetition)', 'Mix of subjects (interleaving)', 'Weekly timed practice', 'Built-in breaks and rest day'], compact=True)])],
             [Box('Weekly totals', [Table([('Subject', 1.3), ('Hours', 0.6)], rows=0, rowh='0.28in', data=[['Maths', '3.0'], ['Biology', '1.7'], ['History', '1.7'], ['English', '1.7'], ['Review & planning', '2.8']])])]),
    ], kicker='Example')
    d.page('Subject-specific planning examples', [
        Prose('How revision might look in different subjects. Combine these ideas with the techniques that work best for you.'),
        Cols([*[Box(s, [Checklist(items, compact=True)]) for s, items in SUBJ_EX[:3]]], [*[Box(s, [Checklist(items, compact=True)]) for s, items in SUBJ_EX[3:]]]),
        Lines(4, 'My subject plan ideas', fill=True),
    ], kicker='Example')
    d.page('30-day study improvement challenge', [
        Prose('One small action a day to build better study habits. Tick each day as you complete it.'),
        Table([('Day', 0.45), ('Challenge', 3.6), ('✓', 0.4), ('Notes', 1.55)], rows=0, rowh='0.33in', first_col_bold=True, check_cols={2}, data=[[str(i + 1), c, '', ''] for i, c in enumerate(CHALLENGE[:15])]),
    ], kicker='Challenge')
    d.page('30-day study improvement challenge (continued)', [
        Table([('Day', 0.45), ('Challenge', 3.6), ('✓', 0.4), ('Notes', 1.55)], rows=0, rowh='0.33in', first_col_bold=True, check_cols={2}, data=[[str(i + 16), c, '', ''] for i, c in enumerate(CHALLENGE[15:])]),
        Box('Challenge reflection', [Fields(['Days completed', 'Favourite new habit', 'Habit I\'ll keep'], cols=3), Lines(3)], tone='soft'),
    ], kicker='Challenge')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


COLS = ['#3B6FE0', '#0F8A7E', '#C2413B', '#8E44AD', '#E08A1E', '#2E8B4E', '#B4662A', '#4B5BC9', '#A6378F', '#3F4A5C']


def tcard(c):
    if c['kind'] == 'tech':
        return (f'<div class="rc" style="--c:{c["col"]}"><div class="rc-h"><span>Revision technique</span><span>{c["n"]:02d}</span></div><div class="rc-t">{esc(c["t"])}</div>'
                f'<div class="rc-b">{esc(c["how"])}<br><b>Best for:</b> {esc(c["best"])}</div><div class="rc-l">Today I\'ll use it for</div><div class="rc-ex"><b>Example:</b> {esc(c["ex"])}</div></div>')
    return (f'<div class="fc"><div class="fc-h"><span>{c["side"]}</span><span>#____</span></div><div class="fc-b">{"Question / term" if c["side"] == "Front" else "Answer / definition"}</div>'
            f'<div class="fc-f"><span>Subject:</span><span>Topic:</span></div></div>')


def cards_doc():
    d = Doc(P.info, 'Revision Cards', TC, short='Revision Cards')
    d.cover('Revision *Cards*', '10 technique cards to guide each session, plus printable blank flashcards.', photo='st4', style='frame', kicker='The Student Study & Revision System')
    d.page('How to use the revision cards', [
        Steps([('Print', 'Print at 100% on card stock. Technique cards: 4 per page. Flashcards: 8 per page.'), ('Pick a technique', 'Before each session, draw a technique card and use it for that topic.'),
               ('Make flashcards', 'Print fronts and backs double-sided (flip on long edge), or write the answer on the back by hand.'), ('Review', 'Sort flashcards into piles: Know it · Nearly · Not yet. Review "Not yet" daily.')]),
        Table([('Pile', 1.3), ('Review again in', 1.6), ('Move when…', 3.1)], rows=0, rowh='0.36in', first_col_bold=True, title='Simple spaced repetition with three piles',
              data=[['Not yet', 'Tomorrow', 'You answer correctly → move to Nearly'], ['Nearly', '3 days', 'Correct again → move to Know it; wrong → back to Not yet'], ['Know it', '1–2 weeks', 'Wrong → back to Not yet']]),
    ], kicker='Revision cards')
    d.cards([dict(kind='tech', n=i + 1, t=t, how=h, ex=e, best=b, col=COLS[i], docx=(lambda t=t, h=h, e=e, b=b: (lambda w: (w.heading(t, 3), w.para(h), w.para('Example: ' + e), w.para('Best for: ' + b))))()) for i, (t, h, e, b) in enumerate(TECH)], tcard, per=4)
    for side in ('Front', 'Back', 'Front', 'Back'):
        d.cards([dict(kind='fc', side=side, docx=(lambda side=side: (lambda w: w.para(f'{side}: ________________________')))()) for _ in range(8)], tcard, per=8)
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
SUBJECTS = ['Mathematics', 'Biology', 'History', 'English Literature', 'Chemistry', 'French']
A_STATUS = ['Not started', 'In progress', 'Submitted', 'Graded']
TECHS = [t[0] for t in TECH]
INTERVALS = [1, 3, 7, 14, 30]
ASSIGN = [('Mathematics', 'Algebra problem set', D(-10), D(-2), 'In progress', 'High', None), ('Biology', 'Cell structure poster', D(-14), D(-5), 'Graded', 'Medium', 'A'),
          ('History', 'Essay: causes of the conflict', D(-7), D(4), 'In progress', 'High', None), ('English Literature', 'Character analysis', D(-3), D(9), 'Not started', 'Medium', None),
          ('Chemistry', 'Lab report: rates of reaction', D(-12), D(-1), 'Submitted', 'High', None), ('French', 'Vocabulary test prep', D(-1), D(2), 'Not started', 'Low', None)]
EXAMS = [('Mathematics', 'Paper 1 (non-calculator)', D(12), '09:00', 'Main Hall', 0.6), ('Biology', 'Paper 1', D(15), '13:30', 'Main Hall', 0.7), ('History', 'Paper 2', D(19), '09:00', 'Room 12', 0.5), ('English Literature', 'Paper 1', D(26), '09:00', 'Main Hall', 0.4),
         ('Chemistry', 'Paper 1', D(30), '13:30', 'Main Hall', 0.55), ('Mathematics', 'Paper 2 (calculator)', D(33), '09:00', 'Main Hall', 0.5)]
TOPICS = [('Mathematics', 'Quadratic equations', 4, D(-3), 2), ('Mathematics', 'Simultaneous equations', 2, D(-1), 1), ('Mathematics', 'Trigonometry', 3, D(-7), 3), ('Biology', 'Cell division', 5, D(-14), 4),
          ('Biology', 'Enzymes', 2, D(-2), 1), ('History', 'Causes of the conflict', 3, D(-5), 2), ('History', 'Key treaties', 2, D(-4), 1), ('English Literature', 'Theme: ambition', 4, D(-6), 2),
          ('Chemistry', 'Rates of reaction', 3, D(-2), 2), ('French', 'Past tense verbs', 2, D(0), 1)]
SESS = [(D(-8), 'Mathematics', 50, 'Practice testing', 4), (D(-7), 'Biology', 45, 'Active recall', 4), (D(-6), 'History', 40, 'Dual coding', 3), (D(-5), 'Mathematics', 50, 'Interleaving', 4), (D(-4), 'English Literature', 35, 'Mind mapping', 3),
        (D(-3), 'Chemistry', 45, 'Blurting', 4), (D(-2), 'Biology', 50, 'Spaced repetition', 5), (D(-1), 'Mathematics', 60, 'Practice testing', 4), (D(0), 'French', 30, 'Spaced repetition', 3)]
MOCKS = [('Mathematics', 'Mock paper 1', D(-20), 58, 80, 0.75), ('Biology', 'Mock paper 1', D(-18), 62, 90, 0.7), ('History', 'Mock paper 2', D(-16), 34, 60, 0.65), ('English Literature', 'Mock paper 1', D(-15), 30, 64, 0.6), ('Chemistry', 'Mock paper 1', D(-12), 51, 70, 0.7)]


def spreadsheet(sample, path, charts=True):
    x = XL(accent='#3B6FE0', soft='#EEF3FD', ink='#1E2A3A', accent2='#F2A93B')
    x.instructions('Study Tracker', 'Track assignments, exams, topic reviews (spaced repetition), study sessions and mock scores — with a dashboard.', [
        ('Set up', ['1. Settings — your subjects, weekly study goal (hours) and warning days.']),
        ('Use', ['2. Assignments — due dates; flags show OVERDUE and DUE SOON.', '3. Exams — dates; days to go and a countdown flag.',
                 '4. Topics — confidence 1–5, last reviewed and review count. Next review is calculated: confidence below 3 → tomorrow; otherwise 1, 3, 7, 14 then 30 days by review count. "REVIEW DUE" shows topics to review today.',
                 '5. Sessions — log each study session (minutes, technique, focus). 6. Mocks — scores and targets.']),
        ('Results', ['Dashboard: hours this week vs goal, deadlines, next exam, reviews due, average confidence and mock results by subject, plus charts.']),
        ('Important', [NOTE, 'Sample data is fictional.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. A Google Sheets–ready copy (no charts) is included — upload it to Google Drive and open with Google Sheets. Functions: COUNTIFS, SUMIFS, AVERAGEIFS, CHOOSE, INDEX, SMALL, IFERROR, TODAY, WEEKDAY. Not tested inside Google Sheets itself — check results after importing.'])])
    S = x.sheet('Settings', 'Settings', 'Edit the yellow cells.', widths=[34, 14, 4, 24, 4, 22])
    for i, (lab, v) in enumerate([('Weekly study goal (hours)', 10), ('Assignment warning (days)', 3), ('Exam warning (days)', 14)]):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); S.cell(row=5 + i, column=2, value=v)
    x.grid(S, 5, 7, 1, 2, inputs={2})
    x.headers(S, 10, ['Subjects', '', '', 'Techniques', '', 'Assignment status'])
    for i in range(10):
        S.cell(row=11 + i, column=1, value=SUBJECTS[i] if sample and i < len(SUBJECTS) else None)
    for i, t in enumerate(TECHS + ['Other']):
        S.cell(row=11 + i, column=4, value=t)
    for i, t in enumerate(A_STATUS):
        S.cell(row=11 + i, column=6, value=t)
    x.grid(S, 11, 20, 1, 1, inputs={1}); x.grid(S, 11, 21, 4, 4); x.grid(S, 11, 14, 6, 6)
    SUBJ = 'Settings!$A$11:$A$20'

    A = x.sheet('Assignments', 'Assignments', 'Flags: OVERDUE (past due and not submitted) · DUE SOON (within the warning days).', widths=[18, 30, 12, 12, 13, 10, 9, 10, 14])
    x.headers(A, 4, ['Subject', 'Assignment', 'Set date', 'Due date', 'Status', 'Priority', 'Grade', 'Days left', 'Flag'])
    if sample:
        for i, a in enumerate(ASSIGN):
            x.put(A, 5 + i, 1, [list(a)])
    NA = 300
    for r in range(5, 5 + NA):
        A[f'H{r}'] = f'=IF(OR(B{r}="",D{r}=""),"",D{r}-TODAY())'
        A[f'I{r}'] = f'=IF(OR(B{r}="",D{r}=""),"",IF(OR(E{r}="Submitted",E{r}="Graded"),"DONE",IF(D{r}<TODAY(),"OVERDUE",IF(D{r}-TODAY()<=Settings!$B$6,"DUE SOON",""))))'
    x.grid(A, 5, 4 + NA, 1, 9, inputs={1, 2, 3, 4, 5, 6, 7}, fmt={3: 'dd mmm', 4: 'dd mmm yyyy', 8: '0'})
    x.dv_list(A, f'A5:A{4+NA}', formula=SUBJ); x.dv_list(A, f'E5:E{4+NA}', formula='Settings!$F$11:$F$14'); x.dv_list(A, f'F5:F{4+NA}', ['High', 'Medium', 'Low']); x.dv_date(A, f'C5:D{4+NA}')
    for fl, bg, fg in (('OVERDUE', 'FDE2DC', 'B5422B'), ('DUE SOON', 'FFF1D6', '9A6A10'), ('DONE', 'E3F6EA', '1E7B46')):
        x.cf(A, f'I5:I{4+NA}', f'I5="{fl}"', bg, fg, bold=True)
    x.cf(A, f'A5:H{4+NA}', '$I5="OVERDUE"', 'FDF0EC', 'B5422B')
    A.freeze_panes = 'C5'

    E = x.sheet('Exams', 'Exam Schedule', 'Readiness: your own estimate (0–100%).', widths=[18, 26, 13, 8, 14, 11, 11, 12])
    x.headers(E, 4, ['Subject', 'Paper', 'Date', 'Time', 'Location', 'Readiness', 'Days to go', 'Flag'])
    if sample:
        for i, e in enumerate(EXAMS):
            x.put(E, 5 + i, 1, [list(e)])
    for r in range(5, 105):
        E[f'G{r}'] = f'=IF(OR(A{r}="",C{r}=""),"",C{r}-TODAY())'
        E[f'H{r}'] = f'=IF(OR(A{r}="",C{r}=""),"",IF(C{r}<TODAY(),"DONE",IF(C{r}=TODAY(),"TODAY",IF(C{r}-TODAY()<=Settings!$B$7,"SOON",""))))'
    x.grid(E, 5, 104, 1, 8, inputs={1, 2, 3, 4, 5, 6}, fmt={3: 'ddd dd mmm yyyy', 6: '0%', 7: '0'})
    x.dv_list(E, 'A5:A104', formula=SUBJ); x.dv_date(E, 'C5:C104'); x.dv_num(E, 'F5:F104', 0, 1)
    x.bar_auto(E, 'F5:F104', '3B6FE0')
    for fl, bg, fg in (('TODAY', 'FDE2DC', 'B5422B'), ('SOON', 'FFF1D6', '9A6A10'), ('DONE', 'EEEEEE', '777777')):
        x.cf(E, 'H5:H104', f'H5="{fl}"', bg, fg, bold=True)
    E.freeze_panes = 'B5'

    Tp = x.sheet('Topics', 'Topics & Spaced Repetition', 'Update "Last reviewed" and add 1 to "Reviews" after each review. Next review is automatic.', widths=[18, 30, 12, 14, 10, 14, 13])
    x.headers(Tp, 4, ['Subject', 'Topic', 'Confidence 1–5', 'Last reviewed', 'Reviews', 'Next review', 'Status'])
    if sample:
        for i, t in enumerate(TOPICS):
            x.put(Tp, 5 + i, 1, [list(t)])
    NT = 500
    for r in range(5, 5 + NT):
        Tp[f'F{r}'] = f'=IF(OR(B{r}="",D{r}=""),"",D{r}+IF(N(C{r})<3,1,CHOOSE(MIN(MAX(N(E{r}),1),5),1,3,7,14,30)))'
        Tp[f'G{r}'] = f'=IF(B{r}="","",IF(D{r}="","NOT STARTED",IF(F{r}<=TODAY(),"REVIEW DUE","Scheduled")))'
    x.grid(Tp, 5, 4 + NT, 1, 7, inputs={1, 2, 3, 4, 5}, fmt={4: 'dd mmm yyyy', 6: 'dd mmm yyyy'})
    x.dv_list(Tp, f'A5:A{4+NT}', formula=SUBJ); x.dv_num(Tp, f'C5:C{4+NT}', 1, 5); x.dv_date(Tp, f'D5:D{4+NT}')
    x.cf(Tp, f'G5:G{4+NT}', 'G5="REVIEW DUE"', 'FFF1D6', '9A6A10', bold=True); x.cf(Tp, f'G5:G{4+NT}', 'G5="NOT STARTED"', 'EEEEEE', '777777')
    x.cf(Tp, f'C5:C{4+NT}', 'AND(C5<>"",C5<3)', 'FDE2DC', 'B5422B', bold=True); x.cf(Tp, f'C5:C{4+NT}', 'AND(C5<>"",C5>=4)', 'E3F6EA', '1E7B46', bold=True)
    Tp.freeze_panes = 'C5'

    Se = x.sheet('Sessions', 'Study Session Log', 'One row per session.', widths=[13, 18, 10, 18, 10, 30, 11])
    x.headers(Se, 4, ['Date', 'Subject', 'Minutes', 'Technique', 'Focus 1–5', 'What I covered', 'Week'])
    if sample:
        for i, s in enumerate(SESS):
            x.put(Se, 5 + i, 1, [list(s)])
    NS = 1000
    for r in range(5, 5 + NS):
        Se[f'G{r}'] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'
    x.grid(Se, 5, 4 + NS, 1, 7, inputs={1, 2, 3, 4, 5, 6}, fmt={1: 'ddd dd mmm', 7: 'dd mmm'})
    x.dv_date(Se, f'A5:A{4+NS}'); x.dv_list(Se, f'B5:B{4+NS}', formula=SUBJ); x.dv_list(Se, f'D5:D{4+NS}', formula='Settings!$D$11:$D$21'); x.dv_num(Se, f'E5:E{4+NS}', 1, 5); x.dv_num(Se, f'C5:C{4+NS}', 1, 600)
    Se.column_dimensions['G'].hidden = True; Se.freeze_panes = 'A5'

    M = x.sheet('Mocks', 'Mock Exam Scores', 'Percent and gap to target calculate automatically.', widths=[18, 22, 13, 9, 9, 9, 10, 10])
    x.headers(M, 4, ['Subject', 'Paper', 'Date', 'Score', 'Out of', '%', 'Target %', 'Gap'])
    if sample:
        for i, m in enumerate(MOCKS):
            x.put(M, 5 + i, 1, [[m[0], m[1], m[2], m[3], m[4], None, m[5]]])
    for r in range(5, 205):
        M[f'F{r}'] = f'=IF(OR(D{r}="",N(E{r})=0),"",D{r}/E{r})'
        M[f'H{r}'] = f'=IF(OR(F{r}="",G{r}=""),"",F{r}-G{r})'
    x.grid(M, 5, 204, 1, 8, inputs={1, 2, 3, 4, 5, 7}, fmt={3: 'dd mmm yyyy', 6: '0%', 7: '0%', 8: '+0%;-0%;0%'})
    x.dv_list(M, 'A5:A204', formula=SUBJ); x.dv_date(M, 'C5:C204')
    x.cf(M, 'H5:H204', 'AND(H5<>"",H5<0)', 'FDE2DC', 'B5422B', bold=True); x.cf(M, 'H5:H204', 'AND(H5<>"",H5>=0)', 'E3F6EA', '1E7B46', bold=True)
    M.freeze_panes = 'B5'

    W = x.sheet('Weekly', 'Weekly Study Hours', 'Last 8 weeks (Monday start).', widths=[14, 12, 12, 10])
    x.headers(W, 4, ['Week starting', 'Hours', 'Goal', 'Goal %'])
    for i in range(8):
        r = 5 + i
        W[f'A{r}'] = f'=TODAY()-WEEKDAY(TODAY(),2)+1-7*{7 - i}'
        W[f'B{r}'] = f'=ROUND(SUMIFS(Sessions!$C$5:$C${4+NS},Sessions!$G$5:$G${4+NS},A{r})/60,1)'
        W[f'C{r}'] = '=Settings!$B$5'
        W[f'D{r}'] = f'=IF(C{r}=0,"",B{r}/C{r})'
    x.grid(W, 5, 12, 1, 4, fmt={1: 'dd mmm yyyy', 2: '0.0', 4: '0%'})
    if charts:
        x.chart(W, 'col', 'F4', Reference(W, min_col=2, max_col=3, min_row=4, max_row=12), Reference(W, min_col=1, min_row=5, max_row=12), 'Study hours vs goal', w=16, hgt=8)

    Db = x.sheet('Dashboard', 'Study Dashboard', None, widths=[26, 13, 4, 26, 13, 4, 26, 13])
    AS = lambda c: f'Assignments!${c}$5:${c}${4+NA}'
    TS = lambda c: f'Topics!${c}$5:${c}${4+NT}'
    x.kpi(Db, 4, 1, 'HOURS THIS WEEK', '=Weekly!B12', '0.0')
    x.kpi(Db, 4, 4, 'WEEKLY GOAL PROGRESS', '=IF(Settings!B5=0,0,A5/Settings!B5)', '0%')
    x.kpi(Db, 4, 7, 'SESSIONS LOGGED', '=COUNT(Sessions!$A$5:$A$1004)', '0')
    x.kpi(Db, 7, 1, 'OVERDUE ASSIGNMENTS', f'=COUNTIF({AS("I")},"OVERDUE")', '0')
    x.kpi(Db, 7, 4, 'DUE IN NEXT 7 DAYS', f'=COUNTIFS({AS("D")},">="&TODAY(),{AS("D")},"<="&(TODAY()+7),{AS("I")},"<>DONE")', '0')
    x.kpi(Db, 7, 7, 'DAYS TO NEXT EXAM', '=IFERROR(SMALL(Exams!$Z$5:$Z$104,1),"—")', '0')
    x.kpi(Db, 10, 1, 'TOPICS TO REVIEW TODAY', f'=COUNTIF({TS("G")},"REVIEW DUE")', '0')
    x.kpi(Db, 10, 4, 'AVERAGE CONFIDENCE (1–5)', f'=IFERROR(AVERAGE({TS("C")}),0)', '0.0')
    x.kpi(Db, 10, 7, 'AVERAGE MOCK SCORE', '=IFERROR(AVERAGE(Mocks!$F$5:$F$204),0)', '0%')
    for r in range(5, 105):
        E[f'Z{r}'] = f'=IF(G{r}="","",IF(G{r}>=0,G{r},""))'
    E.column_dimensions['Z'].hidden = True
    x.section(Db, 'A14', 'By subject')
    x.headers(Db, 15, ['Subject', 'Hours (all)', '', 'Avg confidence', 'Topics due', '', 'Avg mock %', 'Open tasks'], fill='F2A93B')
    for i in range(10):
        r = 16 + i
        Db[f'A{r}'] = f'=IF(Settings!A{11+i}="","",Settings!A{11+i})'
        Db[f'B{r}'] = f'=IF(A{r}="","",ROUND(SUMIFS(Sessions!$C$5:$C$1004,Sessions!$B$5:$B$1004,A{r})/60,1))'
        Db[f'D{r}'] = f'=IF(A{r}="","",IFERROR(AVERAGEIFS({TS("C")},{TS("A")},A{r}),""))'
        Db[f'E{r}'] = f'=IF(A{r}="","",COUNTIFS({TS("A")},A{r},{TS("G")},"REVIEW DUE"))'
        Db[f'G{r}'] = f'=IF(A{r}="","",IFERROR(AVERAGEIFS(Mocks!$F$5:$F$204,Mocks!$A$5:$A$204,A{r}),""))'
        Db[f'H{r}'] = f'=IF(A{r}="","",COUNTIFS({AS("A")},A{r},{AS("I")},"<>DONE"))'
    x.grid(Db, 16, 25, 1, 8, fmt={2: '0.0', 4: '0.0', 7: '0%'})
    x.section(Db, 'A28', 'Upcoming deadlines & exams (next 14 days)')
    x.headers(Db, 29, ['Item', 'Type', '', 'Date', 'Days'], fill='3B6FE0')
    for r in range(5, 5 + NA):
        A[f'Y{r}'] = f'=IF(OR(B{r}="",D{r}=""),"",IF(OR(E{r}="Submitted",E{r}="Graded"),"",IF(AND(D{r}>=TODAY(),D{r}<=TODAY()+14),D{r}+ROW()/100000,"")))'
    A.column_dimensions['Y'].hidden = True
    for r in range(5, 105):
        E[f'Y{r}'] = f'=IF(OR(A{r}="",C{r}=""),"",IF(AND(C{r}>=TODAY(),C{r}<=TODAY()+14),C{r}+ROW()/100000+0.5,""))'
    E.column_dimensions['Y'].hidden = True
    # Upcoming list: next 5 assignments, then next 3 exams (hidden helper columns Y/Z)
    for i in range(5):
        r = 30 + i
        Db[f'Y{r}'] = f'=IFERROR(SMALL(Assignments!$Y$5:$Y${4+NA},{i + 1}),"")'
        Db[f'Z{r}'] = f'=IF(Y{r}="","",ROUND((Y{r}-INT(Y{r}))*100000,0))'
        Db[f'A{r}'] = f'=IF(Z{r}="","",INDEX(Assignments!$A:$A,Z{r})&" — "&INDEX(Assignments!$B:$B,Z{r}))'
        Db[f'B{r}'] = f'=IF(Z{r}="","","Assignment")'
        Db[f'D{r}'] = f'=IF(Z{r}="","",INT(Y{r}))'
        Db[f'E{r}'] = f'=IF(D{r}="","",D{r}-TODAY())'
    for i in range(3):
        r = 35 + i
        Db[f'Y{r}'] = f'=IFERROR(SMALL(Exams!$Y$5:$Y$104,{i + 1}),"")'
        Db[f'Z{r}'] = f'=IF(Y{r}="","",ROUND((Y{r}-0.5-INT(Y{r}))*100000,0))'
        Db[f'A{r}'] = f'=IF(Z{r}="","",INDEX(Exams!$A:$A,Z{r})&" — "&INDEX(Exams!$B:$B,Z{r}))'
        Db[f'B{r}'] = f'=IF(Z{r}="","","Exam")'
        Db[f'D{r}'] = f'=IF(Z{r}="","",INT(Y{r}))'
        Db[f'E{r}'] = f'=IF(D{r}="","",D{r}-TODAY())'
    Db.column_dimensions['Y'].hidden = True; Db.column_dimensions['Z'].hidden = True
    x.grid(Db, 30, 37, 1, 5, fmt={4: 'ddd dd mmm', 5: '0'})
    x.cf(Db, 'B30:B37', 'B30="Exam"', 'FDE2DC', 'B5422B', bold=True)
    if charts:
        x.chart(Db, 'bar', 'J4', Reference(Db, min_col=2, min_row=15, max_row=25), Reference(Db, min_col=1, min_row=16, max_row=25), 'Study hours by subject', w=14, hgt=7.5)
        x.chart(Db, 'col', 'J20', Reference(Db, min_col=7, min_row=15, max_row=25), Reference(Db, min_col=1, min_row=16, max_row=25), 'Average mock score by subject', w=14, hgt=7.5)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Student Study & Revision System', price='$12',
    tagline='Organise classes, assignments, revision and exams — a 50+ page workbook with 20 templates, 10 revision techniques, a 30-day challenge, revision cards and a study tracker spreadsheet.',
    cover_text='THE STUDENT STUDY & REVISION SYSTEM — 20 templates · 10 revision techniques · 30-day challenge · Revision cards · Study tracker',
    description="""A complete, reusable system for students who want to stay organised and revise effectively.

**Workbook (50+ pages, 20 templates):** student profile · subject register · semester overview · weekly study timetable · daily study planner · assignment tracker · deadline tracker · exam schedule · revision calendar · topic mastery tracker · active recall worksheets · spaced repetition tracker · flashcard templates · practice question log · mock exam score tracker · study session log · distraction recording worksheet · study progress review · exam day checklist · post-exam reflection.

**10 bonus templates:** termly goals · monthly overview · Cornell notes · weekly review · subject revision plan · exam countdown · error log · past paper tracker · essay planner · study space & routine.

**Also inside:** 10 revision techniques with practical examples (active recall, spaced repetition, interleaving, Feynman technique and more) · a sample weekly study plan · subject-specific planning examples · a 30-day study improvement challenge.

**Revision cards:** 10 printable technique cards + blank flashcard sheets (front & back).

**Study tracker spreadsheet:** assignments with overdue alerts, exam countdown, topics with automatic spaced-repetition review dates, session log, mock scores and a dashboard. Blank, sample and Google Sheets–ready versions.

*Works for high school, college and university. Honest note: this system helps you organise and practise — it cannot guarantee grades.*""",
    customer='High school, college and university students — and adult learners — preparing for coursework and exams.',
    benefits=['See every deadline and exam in one place', 'Know exactly what to revise each day', 'Use well-established revision techniques', 'Never forget to review a topic', 'Track study hours against a goal', 'Spot weak topics early',
              'Learn from mock exam results', 'Reduce distractions', 'Arrive calm and prepared on exam day', 'Reuse it every term'],
    included=['Study & Revision workbook (PDF, Letter & A4 + fillable)', 'Revision Cards (PDF)', '30 templates (20 core + 10 bonus) as separate editable DOCX files', 'Study Tracker spreadsheet — blank, sample & Google Sheets–ready', 'Quick-Start Guide'],
    how=['Set up your profile and subjects.', 'Plan weeks, deadlines and exams.', 'Revise with techniques and spaced repetition.', 'Log sessions, practice and mocks.', 'Review progress and prepare for exam day.'],
    faq=[('What level is it for?', 'High school through university — subjects and terms are fully editable.'), ('Does it work in Google Sheets?', 'A Google Sheets–ready copy (no charts) is included. Formulas use standard functions and were tested in LibreOffice Calc, not inside Google Sheets — check results after importing.'),
         ('How does the spaced repetition work?', 'Enter when you last reviewed a topic, your confidence and how many reviews you have done. The next review date is calculated automatically.'), ('Can I reuse it?', 'Yes — print fresh pages each term or keep using the spreadsheet.'),
         ('Will it guarantee better grades?', 'No product can promise that. It helps you organise and use effective study methods.')],
    alt_titles=['Student Study Planner & Revision Tracker', 'Exam Revision Planner', 'Study Planner Workbook', 'Revision Timetable & Tracker', 'College Study System'],
    keywords=['study planner', 'revision planner', 'exam planner', 'student planner', 'study tracker', 'spaced repetition', 'active recall', 'study tips', 'assignment tracker', 'revision timetable'],
    pins=['10 revision techniques that work', 'Spaced repetition schedule explained', 'Weekly study timetable printable', 'Active recall worksheet', '30-day study challenge', 'Exam day checklist',
          'How to make better flashcards', 'Sample weekly study plan', 'Track study hours automatically', 'Post-exam reflection worksheet'],
    carousels=['5 revision techniques in 5 slides', 'Spaced repetition: 1-3-7-14-30', 'Build a weekly study plan', 'Exam day checklist', 'Inside the Study & Revision System'],
    ads=['Dashboard: "Every deadline, one view."', 'Technique cards: "Study smarter, not longer."', 'Workbook spread: "Plan, revise, practise, review."', 'Spaced repetition tracker: "Never forget a topic."', '30-day challenge: "Small daily habits."'],
    hooks=['Exams coming up?', 'Re-reading isn\'t revising.', 'What should you revise today?', 'Study smarter with spaced repetition.', 'One system for every subject.'],
    upsells=['Language Learning Practice Journal (Product 26)', 'Bundle: Education Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Study_Revision_Workbook', 'Study & revision workbook (20 templates)', docx=True, docx_desc='Full workbook in one editable Word file', fillable=True)
    cd = cards_doc()
    P.add_doc(cd, 'Revision_Cards', 'Revision technique cards and blank flashcards', docx=False, fillable=False)
    qs = quickstart(P, T, 'Welcome! Set up your subjects, plan your weeks and use the techniques — the tracker handles dates for you.',
                    [('Set up', 'Profile, subjects, semester.'), ('Plan', 'Timetable, planner, deadlines, exams.'), ('Revise', 'Techniques, recall, spaced repetition.'), ('Track', 'Sessions, practice, mocks.'), ('Review', 'Progress, exam day, reflection.')],
                    [('Study_Revision_Workbook_*.pdf', 'Workbook'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Revision_Cards_*.pdf', 'Print & cut cards'), ('Templates_US_LETTER / A4', '30 editable DOCX (20 + 10 bonus)'), ('Study_Tracker_*.xlsx', 'Tracker (blank, sample, Google Sheets)')],
                    sheet_steps=[('Settings', 'Subjects & weekly goal.'), ('Assignments / Exams', 'Dates & flags.'), ('Topics', 'Automatic review dates.'), ('Sessions / Mocks', 'Hours & scores.'), ('Dashboard', 'Your overview.')],
                    tips=['Test yourself, don\'t re-read', 'Little and often', 'Mix topics', 'Sleep matters', 'No guaranteed grades'], photo='st1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, wb, 'Templates', 'tid', 'Template')
    blank, samp, gs = (P.path('SPREADSHEETS', f'Study_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); spreadsheet(True, samp); spreadsheet(False, gs, charts=False)
    for f, dsc in [('BLANK', 'Study tracker — blank'), ('SAMPLE', 'Study tracker — sample data'), ('GOOGLE_SHEETS_READY', 'Study tracker — Google Sheets–ready copy (no charts)')]:
        P.add_file(f'SPREADSHEETS/Study_Tracker_{f}.xlsx', dsc)

    # reference values
    done = lambda a: a[4] in ('Submitted', 'Graded')
    flag = lambda a: 'DONE' if done(a) else ('OVERDUE' if a[3] < TODAY else ('DUE SOON' if (a[3] - TODAY).days <= 3 else ''))
    overdue = sum(1 for a in ASSIGN if flag(a) == 'OVERDUE')
    due7 = sum(1 for a in ASSIGN if TODAY <= a[3] <= TODAY + dt.timedelta(days=7) and not done(a))
    nxt = min((e[2] - TODAY).days for e in EXAMS if e[2] >= TODAY)
    nr = lambda t: t[3] + dt.timedelta(days=1 if t[2] < 3 else INTERVALS[min(max(t[4], 1), 5) - 1])
    revdue = sum(1 for t in TOPICS if nr(t) <= TODAY)
    avgc = sum(t[2] for t in TOPICS) / len(TOPICS)
    wk = TODAY - dt.timedelta(days=TODAY.weekday())
    hrs = round(sum(s[2] for s in SESS if s[0] >= wk) / 60, 1)
    mavg = sum(m[3] / m[4] for m in MOCKS) / len(MOCKS)
    math_h = round(sum(s[2] for s in SESS if s[1] == 'Mathematics') / 60, 1)
    up_a = sorted([a for a in ASSIGN if not done(a) and TODAY <= a[3] <= TODAY + dt.timedelta(days=14)], key=lambda a: a[3])
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    checks = [('Dashboard', 'A5', near(hrs, 0.05), f'Hours this week {hrs}'), ('Dashboard', 'A8', overdue, f'Overdue {overdue}'), ('Dashboard', 'D8', due7, f'Due next 7 days {due7}'), ('Dashboard', 'G8', nxt, f'Days to next exam {nxt}'),
              ('Dashboard', 'A11', revdue, f'Reviews due {revdue}'), ('Dashboard', 'D11', near(avgc), f'Avg confidence {avgc:.2f}'), ('Dashboard', 'G11', near(mavg), f'Avg mock {mavg:.3f}'), ('Dashboard', 'G5', len(SESS), 'Sessions logged'),
              ('Dashboard', 'B16', near(math_h, 0.05), f'Maths hours {math_h}'), ('Dashboard', 'A30', f'{up_a[0][0]} — {up_a[0][1]}', 'First upcoming assignment'), ('Dashboard', 'A35', f'{EXAMS[0][0]} — {EXAMS[0][1]}', 'First upcoming exam'),
              ('Assignments', 'I5', flag(ASSIGN[0]), f'Maths flag {flag(ASSIGN[0])}'), ('Assignments', 'I6', 'DONE', 'Graded = DONE'), ('Assignments', 'I7', flag(ASSIGN[2]) or (lambda v: v in (None, '')), 'History flag'),
              ('Assignments', 'I10', flag(ASSIGN[5]), 'French flag'), ('Topics', 'F5', lambda v: str(v)[:10] == nr(TOPICS[0]).isoformat(), 'Next review interval (conf 4, 2 reviews → +3)'),
              ('Topics', 'F6', lambda v: str(v)[:10] == nr(TOPICS[1]).isoformat(), 'Low confidence → +1 day'), ('Topics', 'F8', lambda v: str(v)[:10] == nr(TOPICS[3]).isoformat(), '4 reviews → +14'),
              ('Mocks', 'F5', near(58 / 80), 'Mock % 72.5'), ('Mocks', 'H5', near(58 / 80 - 0.75), 'Gap -2.5%'), ('Exams', 'G5', 12, 'Days to go'), ('Exams', 'H5', 'SOON', 'Exam SOON flag'), ('Weekly', 'B12', near(hrs, 0.05), 'Weekly this week')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank hours 0'), ('Dashboard', 'A8', 0, 'Blank overdue 0'), ('Dashboard', 'G8', '—', 'Blank next exam dash')]))
    P.add_xlsx_test(test_xlsx(gs, [('Dashboard', 'A5', 0, 'Google copy hours 0'), ('Dashboard', 'D11', 0, 'Google copy avg confidence 0')]))
    pg = wb.find
    pv = Previews(P, T, ['st1', 'st5', 'st7'], P.path('PDF', 'Study_Revision_Workbook_US_LETTER.pdf'),
                  [pg('Weekly study timetable'), pg('Revision techniques 1–2'), pg('Topic mastery tracker'), pg('Active recall worksheet'), pg('Sample weekly study plan'), pg('Spaced repetition tracker'),
                   pg('30-day study improvement challenge'), pg('Exam day checklist'), pg('Daily study planner')],
                  ['20 templates', '10 techniques', 'Revision cards', 'Study tracker'],
                  ['Student profile & subject register', 'Semester overview', 'Weekly timetable & daily planner', 'Assignment, deadline & exam trackers', 'Revision calendar & topic mastery', 'Active recall & spaced repetition',
                   'Flashcard templates', 'Practice, mock & session logs', '10 bonus templates (Cornell notes, essay planner…)', 'Distraction worksheet', 'Progress review & exam day checklist', '10 revision techniques with examples', '30-day challenge', 'Tracker spreadsheet + Google Sheets copy'],
                  labels={pg('Weekly study timetable'): 'Weekly timetable', pg('Revision techniques 1–2'): 'Revision techniques', pg('Topic mastery tracker'): 'Topic mastery', pg('Active recall worksheet'): 'Active recall',
                          pg('Sample weekly study plan'): 'Sample plan', pg('Spaced repetition tracker'): 'Spaced repetition', pg('30-day study improvement challenge'): '30-day challenge', pg('Exam day checklist'): 'Exam day', pg('Daily study planner'): 'Daily planner',
                          'use_head': 'Study smarter, every term', 'use_sub': 'Plan, revise, practise and review — on paper or on screen.',
                          'files': [('PDF', 'Workbook — Letter & A4'), ('PDF', 'Revision cards'), ('DOCX', '30 editable templates'), ('XLSX', 'Tracker + Google Sheets copy')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Topics', max_rows=11, max_cols=7, start_row=4, title='Study_Tracker.xlsx — Topics', col_w=[130, 190, 90, 110, 70, 110, 110]),
                  xlsx_slides=[('Study dashboard', 'Know what to do next', 'Hours vs goal, deadlines, next exam, reviews due and results by subject.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=34, max_cols=8, start_row=4, title='Study_Tracker.xlsx — Dashboard', col_w=[240, 100, 20, 200, 100, 20, 200, 100]))])
    pv.build()
    finish(P, 'A reusable study and revision system: 50+ page workbook with 20 templates, 10 revision techniques, sample plans and a 30-day challenge, printable revision cards, and a formula-tested study tracker spreadsheet (blank, sample and Google Sheets–ready).',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/Study_Revision_Workbook_*.pdf` (or the fillable PDF / Word templates).\n3. Track everything in `SPREADSHEETS/Study_Tracker_BLANK.xlsx` (or the Google Sheets–ready copy).', SALES, compat=COMPAT, extra=NOTE)


if __name__ == '__main__':
    build()
