from products.common import *
import datetime as dt
from openpyxl.styles import Font

CSS = '''.raw:has(.lj-pg){display:flex;flex-direction:column;min-height:0}.lj-pg{flex:1;min-height:0;border:1px solid var(--line);border-radius:10px;background:repeating-linear-gradient(to bottom,transparent 0,transparent 0.32in,var(--line) 0.32in,var(--line) calc(0.32in + 1px));background-position:0 0.3in;padding:6px 12px;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:700}
.lp{height:100%;border-radius:12px;border:1.3px solid var(--c);display:flex;flex-direction:column;overflow:hidden;background:#fff}
.lp-h{background:var(--c);color:#fff;padding:6px 12px;display:flex;justify-content:space-between;font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;font-weight:700}
.lp-b{padding:10px 14px;font-family:var(--head);font-size:11.5pt;line-height:1.35;color:var(--ink)}
.lp-l{flex:1;margin:0 14px 10px;border-top:1px dashed var(--line);background:repeating-linear-gradient(to bottom,transparent 0,transparent 0.26in,var(--line) 0.26in,var(--line) calc(0.26in + 1px))}
.vf{height:100%;border:1.3px dashed var(--line);border-radius:12px;display:flex;flex-direction:column;padding:10px 14px}
.vf-h{display:flex;justify-content:space-between;font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:700}
.vf-b{flex:1;display:flex;align-items:center;justify-content:center;color:#c9c3dc;font-family:var(--head);font-size:11pt}
.vf-f{display:flex;gap:10px;font-size:7pt;color:var(--muted)}.vf-f span{flex:1;border-bottom:1px solid var(--line);padding-bottom:2px}
'''
T0 = Theme(head='Fraunces', body='Inter', paper='#FFFFFF', ink='#2A2340', muted='#6A6480', accent='#D2553F', accent2='#2F7D7A',
           soft='#FBEFEB', line='#EBDCD6', header='left', cb='round', head_weight=600, radius='10px', head_track='-0.01em', body_size='9.5pt')
T = Theme(**{**T0.__dict__, 'extra_css': CSS})
P = Product(26, '26_LANGUAGE_LEARNING_PRACTICE_JOURNAL', 'The Language Learning Practice Journal',
            'A reusable practice journal for any language — 23 templates, 50 original practice prompts, printable flashcards and a vocabulary tracker spreadsheet.', T, '$11', 'Education')
NOTE = ('This journal is a practice and organisation tool for any language. It does not teach a specific language, contain translations or replace a course, teacher or dictionary. '
        'Use reliable sources (a teacher, textbook, quality dictionary or native speaker) to check meanings and grammar.')

PROMPTS = {
    'Vocabulary': ['Choose 10 words for objects in the room you are in. Write each with an example sentence.', 'Pick one topic (food, travel, work). Write 8 related words and group them by type: nouns, verbs, adjectives.',
                   'Write five pairs of opposites you know, then look up two new pairs.', 'Describe your morning routine using at least six verbs. Underline any you had to look up.', 'Choose one new word and write it in three different sentences: a question, a negative and a statement.',
                   'List words you would need to order a meal. Check pronunciation with a reliable audio source.', 'Write a mini word family: one root word and as many related forms as you can find.', 'Find five words that are similar in your native language and the target language. Check that their meanings really match.',
                   'Create a "my week" word list: 10 words you actually needed this week.', 'Write a short paragraph using five words from your review list.'],
    'Grammar': ['Write three sentences about yesterday, three about today and three about tomorrow.', 'Take one sentence and change it into a question, a negative and a command (if the language allows).', 'Write five sentences comparing two things you know well (bigger, better, more…).',
                'Describe your home using words for position (next to, under, between…).', 'Write a short paragraph using linking words (and, but, because, so, however).', 'Choose a grammar point from this week and write your own explanation in simple words, with two examples.',
                'Rewrite a paragraph you wrote last week, fixing any errors you now notice.', 'Write five sentences about things you used to do as a child.', 'Make a mini table of one verb in all the forms you have learned.', 'Write a short dialogue that uses one new grammar structure at least three times.'],
    'Speaking': ['Talk for one minute about your favourite food. Record yourself and listen back.', 'Introduce yourself as if meeting someone new: name, where you live, work or study, and a hobby.', 'Describe a photo or picture out loud for 90 seconds without stopping.',
                 'Explain how to make a simple drink or snack, step by step, out loud.', 'Role-play asking for directions and understanding the answer.', 'Tell a short story about something that happened to you this week.', 'Give your opinion on a simple topic (city or countryside?) with two reasons.',
                 'Shadow a short audio clip: listen and repeat at the same time, copying rhythm and tone.', 'Prepare and practise five questions you could ask a new friend.', 'Describe your plans for next weekend in as much detail as you can.'],
    'Listening & Reading': ['Listen to a short audio or video clip twice. Write down every word you recognise.', 'Read a short text and write a three-sentence summary in the target language.', 'Listen to a clip and note the main topic, two details and one new word.',
                            'Read a short article and underline every word you don\'t know. Choose three to learn.', 'Listen to a song or podcast segment and try to write down one complete sentence you heard.', 'Read the same short text three times on three days. Note how much more you understand.',
                            'Find a short recipe or set of instructions in the target language and follow it (or explain it).', 'Listen to a conversation and write who is speaking, where they are and what they want.', 'Read a short story or graded reader chapter and write five questions about it.',
                            'Watch a short clip with target-language subtitles, then again without. Note the difference.'],
    'Writing': ['Write a diary entry about your day in 5–8 sentences.', 'Write a short message to a friend inviting them to an event.', 'Describe a person you admire: appearance, personality and why you admire them.', 'Write a review of a film, book or meal you enjoyed.',
                'Write a postcard from a place you would like to visit.', 'Write instructions for something you know how to do well.', 'Write a short story that begins with "I opened the door and…" (in the target language).', 'Write a formal email asking for information about a course or service.',
                'Write about your goals for learning this language and why they matter.', 'Choose a photo and write a paragraph describing what is happening.'],
}
PCOL = ['#D2553F', '#2F7D7A', '#7A4FB8', '#D08A1E', '#3F6FC4']
LEVELS = [('Beginner', 'I can understand and use a few everyday words and simple phrases.'), ('Elementary', 'I can handle simple, routine exchanges about familiar topics.'), ('Intermediate', 'I can deal with most everyday situations and describe experiences.'),
          ('Upper intermediate', 'I can interact with some fluency and understand the main ideas of complex texts.'), ('Advanced', 'I can express myself fluently and use the language flexibly.'), ('Highly proficient', 'I can understand virtually everything and express myself precisely.')]


def workbook():
    d = Doc(P.info, 'Language Learning Practice Journal', T, short='Language Practice Journal')
    d.cover('The Language Learning *Practice* Journal', 'A reusable journal for practising any language — every day, every skill.', photo='lg3', style='split', kicker='Practice journal', badge='50 prompts')
    d.page('How to use this journal', [
        Lead('Language skills grow through regular practice across vocabulary, grammar, listening, reading, speaking and writing. This journal gives you a structure for all of them — for any language, at any level.'),
        Steps([('Set your direction', 'Goals, self-assessment and a milestone tracker.'), ('Plan & log', 'Weekly planner, daily log and a 30-day streak tracker keep practice consistent.'), ('Build vocabulary & grammar', 'Collect, review and use new words; log grammar; build sentences; practise verbs.'),
               ('Practise the four skills', 'Listening, reading, speaking, pronunciation, writing, conversation and a media log.'), ('Correct & reflect', 'Mistake log, weekly reflection and monthly review.')]),
        Callout(NOTE, 'Honest note'),
        Box('Pair it with', [Checklist(['The vocabulary tracker spreadsheet (automatic review dates)', 'Printable vocabulary flashcards and prompt cards', 'Your course, app, teacher, textbook or conversation partner'], compact=True)], tone='soft'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {kicker}')
            d.pages[-1].tid = n[0]

    d.page('How to practise each skill', [
        Prose('Simple, proven ways to practise each skill on your own. Pick one or two per skill and use them consistently.'),
        Table([('Skill', 1.2), ('Ways to practise', 3.3), ('Use these templates', 1.5)], rows=0, rowh='minmax(0.62in,auto)', first_col_bold=True,
              data=[['Vocabulary', 'Learn words in context; write your own example sentences; review on a schedule (1, 3, 7, 14, 30 days); group words by topic.', 'Vocabulary pages, review tracker, flashcards'],
                    ['Grammar', 'Notice a pattern in real texts; write the rule in your own words; make your own examples; check them with a reliable source.', 'Grammar log, sentence construction'],
                    ['Listening', 'Listen once for the gist, again for detail; use subtitles in the target language, then remove them; shadow short clips.', 'Listening tracker'],
                    ['Reading', 'Choose texts slightly above your level; read the same text several times; summarise it; collect useful phrases.', 'Reading worksheet, phrase bank'],
                    ['Speaking', 'Talk to yourself about your day; record one-minute talks; prepare phrases before conversations; speak with partners or tutors.', 'Speaking log, conversation notes'],
                    ['Pronunciation', 'Listen to reliable audio; record and compare; focus on one difficult sound at a time; copy rhythm and intonation.', 'Pronunciation record'],
                    ['Writing', 'Write short, regular texts (diary, messages); reuse new words; ask for corrections; rewrite after feedback.', 'Writing pages, mistake log']]),
    ], kicker='Guide')
    d.page('Sample practice routines', [
        Prose('Short daily practice usually works better than occasional long sessions. Choose the routine that fits your day.'),
        Cols([Box('15 minutes a day', [Table([('Min', 0.5), ('Activity', 2.0)], rows=0, rowh='0.36in', data=[['5', 'Review flashcards that are due'], ['5', 'Listen to a short clip'], ['5', 'Say or write 3 sentences with new words']])]),
              Box('30 minutes a day', [Table([('Min', 0.5), ('Activity', 2.0)], rows=0, rowh='0.36in', data=[['10', 'Vocabulary review + 5 new words'], ['10', 'Listening or reading'], ['10', 'Speaking or writing prompt']])])],
             [Box('60 minutes a day', [Table([('Min', 0.5), ('Activity', 2.0)], rows=0, rowh='0.36in', data=[['10', 'Vocabulary review'], ['15', 'Grammar point + sentences'], ['15', 'Listening or reading'], ['15', 'Speaking or writing'], ['5', 'Log & plan tomorrow']])]),
              Box('Weekend extra', [Table([('Min', 0.5), ('Activity', 2.0)], rows=0, rowh='0.36in', data=[['30', 'Conversation practice'], ['20', 'Film or episode'], ['10', 'Weekly reflection']])])]),
        Lines(5, 'My routine', fill=True),
    ], kicker='Guide')
    d.divider('Direction', 'Goals, current level and how you will practise.', photo='lg2')
    tp('Personal language learning goals', [
        Fields(['Language I\'m learning', 'Date started', 'Native language(s)', 'Time I can give per week'], cols=2),
        Table([('Question', 2.2), ('My answer', 3.8)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[[q, ''] for q in ['Why am I learning this language?', 'What do I want to be able to do in 3 months?', 'In 12 months?', 'Which skills matter most to me?', 'Resources I will use', 'People I can practise with', 'How I will stay motivated']]),
        Box('My goal statement', [Lines(3)], tone='soft'),
    ], 'Direction')
    tp('Current proficiency self-assessment', [
        Prose('Rate yourself honestly for each skill. This is a personal snapshot, not an official test — repeat it every few months to see progress.'),
        Table([('Level', 1.4), ('General description', 4.6)], rows=0, rowh='0.34in', first_col_bold=True, data=[[l, dsc] for l, dsc in LEVELS]),
        Table([('Skill', 1.4), ('Level now', 1.1), ('Can do (examples)', 2.3), ('Next target', 1.2)], rows=0, rowh='0.6in', first_col_bold=True, title='My self-assessment',
              data=[[s, '', '', ''] for s in ['Listening', 'Reading', 'Speaking', 'Writing', 'Vocabulary', 'Grammar', 'Pronunciation']]),
        Fields(['Date', 'Next self-assessment date'], cols=2),
    ], 'Direction')
    d.divider('Plan & Log', 'Consistency beats intensity.', photo='lg7')
    tp('Weekly learning planner', [
        Fields(['Week of', 'Focus this week', 'Minutes goal', 'Minutes done'], cols=2),
        Table([('Day', 0.6), ('Vocab', 0.85), ('Grammar', 0.85), ('Listening', 0.85), ('Reading', 0.85), ('Speaking', 0.85), ('Writing', 0.85), ('Mins', 0.5)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[dd, '', '', '', '', '', '', ''] for dd in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']]),
        Cols([Box('This week\'s words & phrases', [Lines(6)])], [Box('This week\'s grammar focus', [Lines(6)])]),
    ], 'Plan', more=[('Weekly learning planner (2)', [Fields(['Week of', 'Focus this week', 'Minutes goal', 'Minutes done'], cols=2),
                                                      Table([('Day', 0.6), ('Vocab', 0.85), ('Grammar', 0.85), ('Listening', 0.85), ('Reading', 0.85), ('Speaking', 0.85), ('Writing', 0.85), ('Mins', 0.5)], rows=0, rowh='0.62in', first_col_bold=True,
                                                            data=[[dd, '', '', '', '', '', '', ''] for dd in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']]),
                                                      Cols([Box('This week\'s words & phrases', [Lines(6)])], [Box('This week\'s grammar focus', [Lines(6)])])])])
    dl = lambda: [Table([('Date', 0.7), ('Minutes', 0.6), ('What I did (skill & activity)', 2.4), ('New words / phrases', 1.5), ('Mood 1–5', 0.6)], rows=16, fill=True)]
    tp('Daily learning log', dl(), 'Log', more=[(f'Daily learning log ({k})', dl()) for k in (2, 3)])
    tp('30-day practice streak tracker', [
        Fields(['Month', 'Daily goal (minutes)'], cols=2),
        Table([('Day', 0.45), ('Minutes', 0.7), ('Skill(s)', 1.6), ('✓', 0.35), ('Day', 0.45), ('Minutes', 0.7), ('Skill(s)', 1.4), ('✓', 0.35)], rows=0, rowh='0.42in', check_cols={3, 7},
              data=[[str(i), '', '', '', str(i + 15), '', '', ''] for i in range(1, 16)]),
        Fields(['Days practised', 'Total minutes', 'Longest streak'], cols=3),
    ], 'Log')
    d.divider('Vocabulary & Grammar', 'Collect, review and use.', photo='lg1')
    vc = lambda: Table([('Word / phrase', 1.3), ('Meaning (from a reliable source)', 1.6), ('Example sentence', 2.4), ('Category', 0.7)], rows=17, fill=True)
    tp('Vocabulary collection pages', [Prose('Write words exactly as you found them, and check meanings with a reliable dictionary or teacher.'), vc()], 'Vocabulary',
       more=[(f'Vocabulary collection pages ({k})', [vc()]) for k in range(2, 8)])
    tp('Topic vocabulary planner', [
        Prose('Tick topics as you build vocabulary for them. Aim for 15–30 useful words per topic, plus a few phrases.'),
        Table([('Topic', 1.6), ('Words', 0.6), ('Phrases', 0.6), ('✓', 0.4), ('Topic', 1.6), ('Words', 0.6), ('Phrases', 0.6), ('✓', 0.4)], rows=0, rowh='0.46in', check_cols={3, 7},
              data=[[a, '', '', '', b, '', '', ''] for a, b in [('Greetings & introductions', 'Weather & seasons'), ('Family & friends', 'Health & body'), ('Home & furniture', 'Shopping & money'), ('Food & cooking', 'Travel & transport'),
                                                                  ('Restaurants & cafés', 'Directions & places'), ('Work & jobs', 'Hobbies & sport'), ('Study & school', 'Feelings & opinions'), ('Time & dates', 'Technology'), ('Clothes', 'Nature & animals'), ('Celebrations', 'Emergencies & help'),
                                                                  ('', ''), ('', '')]]),
    ], 'Vocabulary')
    tp('Vocabulary review tracker', [
        Prose('Review each word on the days shown. Tick when you remember it without looking. If you forget, start again from Day 1.'),
        Table([('Word / phrase', 1.8), ('Added', 0.6), ('Day 1', 0.6), ('Day 3', 0.6), ('Day 7', 0.6), ('Day 14', 0.6), ('Day 30', 0.6)], rows=0, rowh='0.42in', check_cols={2, 3, 4, 5, 6}, data=[[''] * 7 for _ in range(18)]),
    ], 'Vocabulary')
    tp('Grammar learning log', [
        Table([('Grammar point', 1.4), ('Rule in my own words', 2.0), ('My examples', 1.8), ('Confidence 1–5', 0.8)], rows=0, rowh='0.95in', data=[['', '', '', ''] for _ in range(8)]),
    ], 'Grammar')
    tp('Verb practice grid', [
        Prose('Use this grid for any verb. Adapt the column headings to the persons, tenses or forms your language uses (your course or grammar reference will show which).'),
        *[Box(f'Verb {k}: ____________   Meaning: ____________', [Table([('Person / form', 1.2), ('Form 1', 1.2), ('Form 2', 1.2), ('Form 3', 1.2), ('Example sentence', 1.2)], rows=6, rowh='0.3in')]) for k in (1, 2, 3)],
    ], 'Grammar')
    tp('Sentence construction exercises', [
        Prose('Build sentences step by step. Start simple, then add detail. Check them with a teacher, tutor or reliable resource.'),
        Table([('Step', 1.4), ('Prompt', 2.0), ('My sentence', 2.6)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[['1 · Simple', 'Subject + verb', ''], ['2 · Add object', '… + what / who', ''], ['3 · Add time', '… + when', ''], ['4 · Add place', '… + where', ''], ['5 · Add reason', '… because / so …', ''], ['6 · Make a question', 'Turn it into a question', ''], ['7 · Make it negative', 'Change the meaning', ''], ['8 · Change the tense', 'Past or future', '']]),
        Lines(4, 'Free practice: three new sentences using this week\'s words', fill=True),
    ], 'Grammar')
    d.divider('Four Skills', 'Listen, read, speak, write — and sound clearer.', photo='lg4')
    tp('Listening practice tracker', [
        Table([('Date', 0.6), ('Source / title', 1.6), ('Length', 0.6), ('Understood %', 0.8), ('Main idea', 1.4), ('New words', 1.0)], rows=14, rowh='0.48in'),
        Cols([Box('Listening strategies I\'ll try', [Checklist(['Listen once for gist', 'Listen again for details', 'Use subtitles, then remove them', 'Shadow short sections'], compact=True)])], [Box('Sources I enjoy', [Lines(4)])]),
    ], 'Listening')
    tp('Reading comprehension worksheet', [
        Fields(['Text title / source', 'Date', 'Level (easy / ok / hard)', 'Time spent'], cols=2),
        Table([('Question', 2.2), ('My answer', 3.8)], rows=0, rowh='0.6in', first_col_bold=True,
              data=[[q, ''] for q in ['What is the text about? (one sentence)', 'Three key points', 'Who / where / when?', 'What do I think about it?', 'Summary in the target language']]),
        Table([('New word', 1.6), ('Meaning (checked)', 2.0), ('Sentence from the text', 2.4)], rows=5, rowh='0.42in'),
    ], 'Reading')
    tp('Speaking practice log', [
        Table([('Date', 0.6), ('Topic / activity', 1.6), ('Minutes', 0.6), ('Recorded?', 0.6), ('What went well', 1.3), ('To improve', 1.3)], rows=14, rowh='0.5in'),
        Callout('Record yourself for one minute each week on the same topic. Listening back after a month shows real progress.', 'Tip'),
    ], 'Speaking')
    tp('Pronunciation improvement record', [
        Table([('Sound / word', 1.3), ('What I find hard', 1.6), ('Practice method', 1.6), ('Before 1–5', 0.7), ('After 1–5', 0.8)], rows=12, rowh='0.52in'),
        Cols([Checklist(['Listen to a reliable audio source', 'Record and compare', 'Practise minimal pairs', 'Exaggerate mouth positions', 'Shadow native audio'], title='Methods', compact=True)], [Box('Notes from teacher / tutor / partner', [Lines(5)])]),
    ], 'Pronunciation')
    wp = lambda k: [Fields(['Date', 'Prompt / topic', 'Word target', 'Time'], cols=2), Raw('<div class="lj-pg">Writing</div>', fill=True, docx_text=lambda w: [w.para('_' * 80) for _ in range(20)]),
                    Fields(['Words used from my list', 'Checked by / corrected on'], cols=2)]
    tp('Writing practice pages', wp(1), 'Writing', more=[(f'Writing practice pages ({k})', wp(k)) for k in (2, 3, 4, 5)])
    tp('Self-introduction builder', [
        Prose('Prepare a short introduction you can use in conversations, classes and exchanges. Write it in the target language and have it checked.'),
        Table([('Part', 1.4), ('Prompt', 2.0), ('My version (target language)', 2.6)], rows=0, rowh='0.7in', first_col_bold=True,
              data=[['Greeting & name', 'Say hello and your name', ''], ['Where I\'m from / live', 'Country, city', ''], ['What I do', 'Work, study or daily life', ''], ['Interests', 'Two hobbies or interests', ''], ['Why I\'m learning', 'Your reason', ''], ['A question back', 'Ask the other person something', '']]),
        Fields(['Checked by', 'Date', 'Time to say it'], cols=3),
    ], 'Speaking')
    tp('Media log', [
        Prose('Track films, series, podcasts, books, songs and videos you enjoy in the target language.'),
        Table([('Date', 0.6), ('Title', 1.6), ('Type', 0.8), ('Level', 0.6), ('Rating 1–5', 0.7), ('Useful words / phrases', 1.7)], rows=16, rowh='0.46in'),
    ], 'Listening & reading')
    tp('Conversation practice notes', [
        Fields(['Date', 'Partner / tutor / group', 'Topic(s)', 'Length'], cols=2),
        Cols([Box('Words or phrases I needed but didn\'t know', [Lines(6)])], [Box('Useful phrases I heard', [Lines(6)])]),
        Table([('Question', 2.2), ('Notes', 3.8)], rows=0, rowh='0.6in', first_col_bold=True, data=[[q, ''] for q in ['What did we talk about?', 'What did I say well?', 'Corrections I received', 'Topics to prepare for next time']]),
    ], 'Conversation', more=[('Conversation practice notes (2)', [Fields(['Date', 'Partner / tutor / group', 'Topic(s)', 'Length'], cols=2),
                                                               Cols([Box('Words or phrases I needed but didn\'t know', [Lines(6)])], [Box('Useful phrases I heard', [Lines(6)])]),
                                                               Table([('Question', 2.2), ('Notes', 3.8)], rows=0, rowh='0.6in', first_col_bold=True, data=[[q, ''] for q in ['What did we talk about?', 'What did I say well?', 'Corrections I received', 'Topics to prepare for next time']])])])
    d.divider('Correct & Reflect', 'Learn from mistakes and see your progress.', photo='lg5')
    tp('Mistake correction log', [
        Prose('Mistakes are useful data. Write the incorrect version, the correction (from a reliable source) and the rule.'),
        Table([('Date', 0.6), ('What I said / wrote', 1.7), ('Correct version', 1.7), ('Why / rule', 1.4), ('Type', 0.6)], rows=14, rowh='0.48in'),
        Prose('Types: V = vocabulary · G = grammar · P = pronunciation · S = spelling · W = word order.'),
    ], 'Correction', more=[('Mistake correction log (2)', [Table([('Date', 0.6), ('What I said / wrote', 1.7), ('Correct version', 1.7), ('Why / rule', 1.4), ('Type', 0.6)], rows=17, fill=True)])])
    tp('Weekly progress reflection', [
        Fields(['Week of', 'Total minutes', 'New words', 'Days practised'], cols=4),
        Table([('Question', 2.4), ('Reflection', 3.6)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[q, ''] for q in ['What did I practise most?', 'What felt easier than last week?', 'What still feels difficult?', 'A moment I felt proud', 'What will I change next week?', 'My focus for next week']]),
        Fields(['Motivation (1–5)', 'Confidence (1–5)'], cols=2),
    ], 'Reflection', more=[('Weekly progress reflection (2)', [Fields(['Week of', 'Total minutes', 'New words', 'Days practised'], cols=4),
                                                              Table([('Question', 2.4), ('Reflection', 3.6)], rows=0, rowh='0.62in', first_col_bold=True,
                                                                    data=[[q, ''] for q in ['What did I practise most?', 'What felt easier than last week?', 'What still feels difficult?', 'A moment I felt proud', 'What will I change next week?', 'My focus for next week']]),
                                                              Fields(['Motivation (1–5)', 'Confidence (1–5)'], cols=2)])])
    tp('Monthly proficiency review', [
        Fields(['Month', 'Total hours', 'Words added', 'Words mastered'], cols=4),
        Table([('Skill', 1.4), ('Start of month 1–5', 0.9), ('End of month 1–5', 0.9), ('Evidence', 2.8)], rows=0, rowh='0.5in', first_col_bold=True, data=[[s, '', '', ''] for s in ['Listening', 'Reading', 'Speaking', 'Writing', 'Vocabulary', 'Grammar', 'Pronunciation']]),
        Cols([Box('Biggest wins', [Lines(5)])], [Box('Plan for next month', [Lines(5)])]),
    ], 'Review')
    tp('Language milestone tracker', [
        Prose('Milestones turn a long journey into visible steps. Add your own and celebrate each one.'),
        Table([('Milestone', 3.2), ('Target date', 0.9), ('Done ✓', 0.6), ('Date reached', 1.3)], rows=0, rowh='0.42in', check_cols={2},
              data=[[m, '', '', ''] for m in ['Introduce myself without notes', 'Learn my first 100 words', 'Hold a 5-minute conversation', 'Understand a short video without subtitles', 'Read a short story or graded reader', 'Write a one-page text',
                                               'Learn 500 words', 'Order food or ask for directions in the language', 'Have a 20-minute conversation', 'Watch a film or episode with target-language subtitles', '', '', '', '']]),
    ], 'Milestones')

    d.divider('50 Practice Prompts', 'Original exercises you can use with any language.', photo='lg6')
    d.page('How to use the practice prompts', [
        Prose('These 50 prompts are written in English so they work for any target language. Do them in the language you are learning, at your own level — a beginner might write three simple sentences where an advanced learner writes a full page.'),
        Table([('#', 0.8), ('Category', 1.6), ('Best for', 3.6)], rows=0, rowh='0.36in', data=[[f'{i * 10 + 1:02d}–{i * 10 + 10:02d}', c, b] for i, (c, b) in enumerate(zip(PROMPTS, ['Building and using new words', 'Practising structures in context', 'Fluency and confidence', 'Understanding real language', 'Accuracy and expression']))]),
        Steps([('Choose', 'Pick a prompt that matches your weekly focus.'), ('Do it', 'Complete it in the target language.'), ('Check', 'Ask a teacher, tutor, partner or reliable resource to check your work.'), ('Log', 'Add new words to your collection and errors to your mistake log.')]),
    ], kicker='Prompts')
    for ci, (c, ps) in enumerate(PROMPTS.items()):
        d.page(f'{c} prompts', [Table([('#', 0.4), ('Prompt', 3.9), ('Done / notes', 1.7)], rows=0, rowh='minmax(0.72in,auto)', data=[[f'{ci * 10 + k + 1:02d}', p_, ''] for k, p_ in enumerate(ps)])], kicker=f'Prompts · {c}')
    d.page('Phrase bank', [Prose('Collect useful everyday phrases by situation. Check each with a reliable source.'),
                           *[Box(s, [Table([('Phrase', 2.6), ('Meaning / when to use', 3.4)], rows=3, rowh='0.34in')]) for s in ['Greetings & introductions', 'Asking for help', 'Shopping & eating out', 'Opinions & reactions']]], kicker='Bonus')
    d.page('Phrase bank (2)', [*[Box(s, [Table([('Phrase', 2.6), ('Meaning / when to use', 3.4)], rows=3, rowh='0.34in')]) for s in ['Travel & directions', 'Work & study', 'Agreeing & disagreeing', 'Small talk']]], kicker='Bonus')
    d.page('Phrase bank (3)', [*[Box(s, [Table([('Phrase', 2.6), ('Meaning / when to use', 3.4)], rows=3, rowh='0.34in')]) for s in ['Saying sorry & thank you', 'Time & plans', 'Feelings', 'Phone & online']]], kicker='Bonus')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


def card_html(c):
    if c['kind'] == 'p':
        return f'<div class="lp" style="--c:{c["col"]}"><div class="lp-h"><span>{esc(c["cat"])}</span><span>{c["n"]:02d}</span></div><div class="lp-b">{esc(c["p"])}</div><div class="lp-l"></div></div>'
    lab = 'Word / phrase' if c['side'] == 'Front' else 'Meaning + example sentence'
    return f'<div class="vf"><div class="vf-h"><span>{c["side"]}</span><span>#____</span></div><div class="vf-b">{lab}</div><div class="vf-f"><span>Category:</span><span>Date:</span></div></div>'


def cards_doc():
    d = Doc(P.info, 'Printable Flashcards', T, short='Flashcards')
    d.cover('Printable *Flashcards*', 'Blank vocabulary flashcards plus 50 practice prompt cards — for any language.', photo='lg7', style='frame', kicker='The Language Learning Practice Journal')
    d.page('How to use the flashcards', [
        Steps([('Print', 'Print at 100% on card stock. Eight cards per page.'), ('Vocabulary cards', 'Print a Front page and its Back page double-sided (flip on long edge), or write the back by hand.'),
               ('Fill in', 'Write the word on the front; the meaning (checked with a reliable source) and an example sentence on the back.'), ('Review', 'Use three piles — Not yet · Nearly · Know it — and review "Not yet" daily.'),
               ('Prompt cards', 'Draw a prompt card each day and complete it in your target language.')]),
        Table([('Pile', 1.3), ('Review again in', 1.6), ('Move when…', 3.1)], rows=0, rowh='0.36in', first_col_bold=True, title='Simple spaced repetition',
              data=[['Not yet', 'Tomorrow', 'Correct → Nearly'], ['Nearly', '3 days', 'Correct → Know it; wrong → Not yet'], ['Know it', '1–2 weeks', 'Wrong → Not yet']]),
        Callout(NOTE, 'Note'),
    ], kicker='Flashcards')
    for side in ('Front', 'Back', 'Front', 'Back', 'Front', 'Back'):
        d.cards([dict(kind='v', side=side, docx=(lambda side=side: (lambda w: w.para(f'{side}: ______________________')))()) for _ in range(8)], card_html, per=8)
    cs = []
    for ci, (c, ps) in enumerate(PROMPTS.items()):
        for k, p_ in enumerate(ps):
            cs.append(dict(kind='p', n=ci * 10 + k + 1, cat=c, p=p_, col=PCOL[ci], docx=(lambda c=c, p_=p_: (lambda w: (w.heading(c, 3), w.para(p_))))()))
    d.cards(cs, card_html, per=8)
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
MASTERY = ['New', 'Learning', 'Reviewing', 'Mastered']
INTERVAL = {'New': 1, 'Learning': 2, 'Reviewing': 7, 'Mastered': 30}
CATS = ['Everyday', 'Food & drink', 'Travel', 'Work & study', 'Feelings', 'Home', 'Verbs', 'Phrases', 'Other']
SKILLS = ['Vocabulary', 'Grammar', 'Listening', 'Reading', 'Speaking', 'Writing', 'Pronunciation', 'Conversation']
# Sample data uses English vocabulary (as if the learner's target language were English) so that every meaning is accurate.
VOCAB = [('reluctant', 'unwilling and hesitant to do something', 'She was reluctant to leave the party early.', 'Feelings', 'Medium', D(-20), D(-2), 'Reviewing'),
         ('commute', 'the regular journey between home and work', 'My commute takes about forty minutes by train.', 'Work & study', 'Easy', D(-18), D(-1), 'Learning'),
         ('itinerary', 'a planned route or list of places to visit on a trip', 'Our itinerary includes three cities in five days.', 'Travel', 'Medium', D(-15), D(-30), 'Mastered'),
         ('simmer', 'to cook gently just below boiling point', 'Let the soup simmer for twenty minutes.', 'Food & drink', 'Medium', D(-12), D(-3), 'Learning'),
         ('cosy', 'warm, comfortable and relaxing', 'The café was small but very cosy.', 'Home', 'Easy', D(-10), D(-8), 'Reviewing'),
         ('postpone', 'to arrange for something to happen later than planned', 'They decided to postpone the meeting until Friday.', 'Verbs', 'Medium', D(-8), D(-1), 'Learning'),
         ('grateful', 'feeling or showing thanks', 'I\'m grateful for your help with the move.', 'Feelings', 'Easy', D(-7), D(-7), 'Reviewing'),
         ('fluent', 'able to speak a language easily and well', 'He became fluent after living abroad for two years.', 'Work & study', 'Easy', D(-5), None, 'New'),
         ('make up your mind', 'to decide', 'I can\'t make up my mind which film to watch.', 'Phrases', 'Hard', D(-3), D(-2), 'Learning'),
         ('nevertheless', 'in spite of that; however', 'It was raining; nevertheless, we went for a walk.', 'Everyday', 'Hard', D(-2), None, 'New'),
         ('leftovers', 'food remaining after a meal', 'We had the leftovers for lunch the next day.', 'Food & drink', 'Easy', D(-1), None, 'New'),
         ('appointment', 'an arrangement to meet someone at a particular time', 'I have a dentist appointment at ten.', 'Everyday', 'Easy', D(0), None, 'New')]
LOG = [(D(-6), 'Vocabulary', 20, 'Flashcards'), (D(-5), 'Listening', 25, 'Podcast episode'), (D(-4), 'Speaking', 15, 'Recorded 1-minute talk'), (D(-3), 'Grammar', 20, 'Past tense practice'), (D(-2), 'Reading', 30, 'Graded reader chapter'),
       (D(-1), 'Conversation', 30, 'Online exchange partner'), (D(0), 'Writing', 20, 'Diary entry')]


def spreadsheet(sample, path, charts=True):
    x = XL(accent='#D2553F', soft='#FBEFEB', ink='#2A2340', accent2='#2F7D7A')
    x.instructions('Vocabulary Tracker', 'A vocabulary list with automatic review dates, mastery tracking, a practice log and a dashboard — for any language.', [
        ('Set up', ['1. Settings — your target language, daily practice goal (minutes) and categories.']),
        ('Vocabulary', ['2. Add each word: word, meaning, example sentence, category, difficulty, date added, last reviewed and mastery status.',
                        '   Next review date is automatic: New → 1 day, Learning → 2 days, Reviewing → 7 days, Mastered → 30 days after the last review (or the date added).',
                        '   "DUE" means review today. After reviewing, update "Last reviewed" and, if you remembered it, move the mastery status up.']),
        ('Practice log', ['3. Practice log — date, skill, minutes and activity. The dashboard shows minutes this week and by skill.']),
        ('Important', [NOTE, 'The sample file uses English vocabulary as an example (as if English were the language being learned) so every meaning is accurate. Replace it with your own words.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. A Google Sheets–ready copy (no charts) is included. Functions: COUNTIFS, SUMIFS, INDEX, MATCH, CHOOSE, IFERROR, TODAY, WEEKDAY. Not tested inside Google Sheets itself — check results after importing.'])])
    S = x.sheet('Settings', 'Settings', 'Edit the yellow cells.', widths=[32, 18, 4, 20, 4, 18, 4, 14])
    for i, (lab, v) in enumerate([('Target language', 'English (sample)' if sample else None), ('Daily practice goal (minutes)', 20), ('New words goal per week', 20)]):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); S.cell(row=5 + i, column=2, value=v)
    x.grid(S, 5, 7, 1, 2, inputs={2})
    x.headers(S, 10, ['Categories', '', '', 'Skills', '', 'Mastery', '', 'Interval (days)'])
    for i, c in enumerate(CATS + [None] * 3):
        S.cell(row=11 + i, column=1, value=c)
    for i, c in enumerate(SKILLS):
        S.cell(row=11 + i, column=4, value=c)
    for i, m in enumerate(MASTERY):
        S.cell(row=11 + i, column=6, value=m); S.cell(row=11 + i, column=8, value=INTERVAL[m])
    x.grid(S, 11, 22, 1, 1, inputs={1}); x.grid(S, 11, 18, 4, 4, inputs={4}); x.grid(S, 11, 14, 6, 8, inputs={8})
    V = x.sheet('Vocabulary', 'Vocabulary', 'Meanings must come from a reliable source. Next review and status calculate automatically.', widths=[22, 34, 44, 14, 11, 12, 12, 12, 13, 10])
    x.headers(V, 4, ['Word / phrase', 'Meaning', 'Example sentence', 'Category', 'Difficulty', 'Date added', 'Last reviewed', 'Mastery', 'Next review', 'Status'])
    if sample:
        for i, v in enumerate(VOCAB):
            x.put(V, 5 + i, 1, [list(v)])
    NV = 2000
    for r in range(5, 5 + NV):
        V[f'I{r}'] = f'=IF(OR(A{r}="",H{r}=""),"",IF(G{r}<>"",G{r},F{r})+IFERROR(INDEX(Settings!$H$11:$H$14,MATCH(H{r},Settings!$F$11:$F$14,0)),1))'
        V[f'J{r}'] = f'=IF(A{r}="","",IF(OR(I{r}="",F{r}=""),"",IF(I{r}<=TODAY(),"DUE","")))'
    x.grid(V, 5, 4 + NV, 1, 10, inputs=set(range(1, 9)), fmt={6: 'dd mmm yyyy', 7: 'dd mmm yyyy', 9: 'dd mmm yyyy'})
    x.dv_list(V, f'D5:D{4+NV}', formula='Settings!$A$11:$A$22'); x.dv_list(V, f'E5:E{4+NV}', ['Easy', 'Medium', 'Hard']); x.dv_list(V, f'H5:H{4+NV}', formula='Settings!$F$11:$F$14'); x.dv_date(V, f'F5:G{4+NV}')
    x.cf(V, f'J5:J{4+NV}', 'J5="DUE"', 'FFF1D6', '9A6A10', bold=True)
    for m, bg, fg in (('Mastered', 'E3F6EA', '1E7B46'), ('Reviewing', 'E6F2F1', '2F7D7A'), ('Learning', 'FBEFEB', 'B5422B'), ('New', 'F1F1F1', '666666')):
        x.cf(V, f'H5:H{4+NV}', f'H5="{m}"', bg, fg, bold=True)
    V.freeze_panes = 'B5'; V.auto_filter.ref = f'A4:J{4+NV}'
    Lg = x.sheet('Practice log', 'Practice Log', 'One row per practice session.', widths=[13, 16, 10, 40, 11])
    x.headers(Lg, 4, ['Date', 'Skill', 'Minutes', 'Activity / notes', 'Week'])
    if sample:
        for i, l in enumerate(LOG):
            x.put(Lg, 5 + i, 1, [list(l)])
    NL = 1500
    for r in range(5, 5 + NL):
        Lg[f'E{r}'] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'
    x.grid(Lg, 5, 4 + NL, 1, 5, inputs={1, 2, 3, 4}, fmt={1: 'ddd dd mmm yyyy', 5: 'dd mmm'})
    x.dv_date(Lg, f'A5:A{4+NL}'); x.dv_list(Lg, f'B5:B{4+NL}', formula='Settings!$D$11:$D$18'); x.dv_num(Lg, f'C5:C{4+NL}', 1, 600)
    Lg.column_dimensions['E'].hidden = True; Lg.freeze_panes = 'A5'
    W = x.sheet('Weekly', 'Weekly Practice', 'Last 8 weeks (Monday start).', widths=[14, 12, 12, 12, 10])
    x.headers(W, 4, ['Week starting', 'Minutes', 'Goal', 'Words added', 'Goal %'])
    for i in range(8):
        r = 5 + i
        W[f'A{r}'] = f'=TODAY()-WEEKDAY(TODAY(),2)+1-7*{7 - i}'
        W[f'B{r}'] = f"=SUMIFS('Practice log'!$C$5:$C${4+NL},'Practice log'!$E$5:$E${4+NL},A{r})"
        W[f'C{r}'] = '=Settings!$B$6*7'
        W[f'D{r}'] = f'=COUNTIFS(Vocabulary!$F$5:$F${4+NV},">="&A{r},Vocabulary!$F$5:$F${4+NV},"<"&(A{r}+7))'
        W[f'E{r}'] = f'=IF(C{r}=0,"",B{r}/C{r})'
    x.grid(W, 5, 12, 1, 5, fmt={1: 'dd mmm yyyy', 5: '0%'})
    if charts:
        x.chart(W, 'col', 'G4', Reference(W, min_col=2, max_col=3, min_row=4, max_row=12), Reference(W, min_col=1, min_row=5, max_row=12), 'Practice minutes vs goal', w=16, hgt=8)
    Db = x.sheet('Dashboard', 'Vocabulary Dashboard', None, widths=[26, 13, 4, 26, 13, 4, 26, 13])
    VC = lambda c: f'Vocabulary!${c}$5:${c}${4+NV}'
    x.kpi(Db, 4, 1, 'TOTAL WORDS', f'=COUNTA({VC("A")})', '0')
    x.kpi(Db, 4, 4, 'DUE FOR REVIEW TODAY', f'=COUNTIF({VC("J")},"DUE")', '0')
    x.kpi(Db, 4, 7, 'MASTERED', f'=COUNTIF({VC("H")},"Mastered")', '0')
    x.kpi(Db, 7, 1, 'MASTERY RATE', '=IF(A5=0,0,G5/A5)', '0%')
    x.kpi(Db, 7, 4, 'WORDS ADDED THIS WEEK', '=Weekly!D12', '0')
    x.kpi(Db, 7, 7, 'MINUTES THIS WEEK', '=Weekly!B12', '0')
    x.section(Db, 'A11', 'Words by mastery')
    x.headers(Db, 12, ['Mastery', 'Words'], fill='2F7D7A')
    for i in range(4):
        Db[f'A{13+i}'] = f'=Settings!F{11+i}'; Db[f'B{13+i}'] = f'=COUNTIF({VC("H")},A{13+i})'
    x.grid(Db, 13, 16, 1, 2)
    x.section(Db, 'D11', 'Words by category')
    x.headers(Db, 12, ['Category', 'Words', '', 'Due'], col=4, fill='2F7D7A')
    for i in range(12):
        r = 13 + i
        Db[f'D{r}'] = f'=IF(Settings!A{11+i}="","",Settings!A{11+i})'
        Db[f'E{r}'] = f'=IF(D{r}="","",COUNTIF({VC("D")},D{r}))'
        Db[f'G{r}'] = f'=IF(D{r}="","",COUNTIFS({VC("D")},D{r},{VC("J")},"DUE"))'
    x.grid(Db, 13, 24, 4, 7)
    x.section(Db, 'A19', 'Minutes by skill (all time)')
    x.headers(Db, 20, ['Skill', 'Minutes'], fill='D2553F')
    for i in range(8):
        Db[f'A{21+i}'] = f'=Settings!D{11+i}'; Db[f'B{21+i}'] = f"=SUMIFS('Practice log'!$C$5:$C${4+NL},'Practice log'!$B$5:$B${4+NL},A{21+i})"
    x.grid(Db, 21, 28, 1, 2)
    if charts:
        x.chart(Db, 'pie', 'J4', Reference(Db, min_col=2, min_row=12, max_row=16), Reference(Db, min_col=1, min_row=13, max_row=16), 'Words by mastery', w=12, hgt=7.5)
        x.chart(Db, 'bar', 'J20', Reference(Db, min_col=2, min_row=20, max_row=28), Reference(Db, min_col=1, min_row=21, max_row=28), 'Minutes by skill', w=12, hgt=7.5)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Language Learning Practice Journal', price='$11',
    tagline='A reusable practice journal for any language — 23 templates, 50 original practice prompts, printable flashcards and a vocabulary tracker with automatic review dates.',
    cover_text='THE LANGUAGE LEARNING PRACTICE JOURNAL — 23 templates · 50 practice prompts · Flashcards · Vocabulary tracker',
    description="""Practise any language with structure and consistency. **The Language Learning Practice Journal** helps you set goals, plan your week, build vocabulary, practise all four skills, correct mistakes and see your progress.

**23 templates (60 pages):** personal goals · proficiency self-assessment · weekly planner · daily log · 30-day streak tracker · topic vocabulary planner · verb practice grid · self-introduction builder · media log · vocabulary collection pages · vocabulary review tracker · grammar log · sentence construction exercises · listening tracker · reading comprehension worksheet · speaking log · pronunciation record · writing practice pages · conversation notes · mistake correction log · weekly reflection · monthly proficiency review · milestone tracker.

**50 original practice prompts** in five categories — vocabulary, grammar, speaking, listening & reading, writing — written in English so they work with any target language and any level.

**Printable flashcards:** blank vocabulary flashcards (front & back) plus all 50 prompts as cards.

**Vocabulary tracker spreadsheet:** word, meaning, example sentence, category, difficulty, review date and mastery status — with automatic next-review dates, a practice log and a dashboard. Blank, sample and Google Sheets–ready versions.

*Honest note: this journal is a practice tool. It does not teach a specific language or include translations — use a course, teacher or reliable dictionary alongside it.*""",
    customer='Self-taught learners, students and travellers learning any foreign language who want a structured, motivating way to practise.',
    benefits=['Practise every skill, not just vocabulary', 'Build a consistent daily habit', 'Review words at the right time', 'Learn from your mistakes', 'Track minutes and progress', 'Prepare for conversations',
              'Use 50 ready-made practice prompts', 'Celebrate milestones', 'Works with any language and level', 'Reusable for years'],
    included=['Practice journal (PDF, Letter & A4 + fillable)', 'Printable flashcards (PDF)', '23 templates as separate editable DOCX files', 'Vocabulary tracker — blank, sample & Google Sheets–ready', 'Quick-Start Guide'],
    how=['Set goals and assess your level.', 'Plan your week and log daily practice.', 'Collect vocabulary and review it on schedule.', 'Practise with prompts across all four skills.', 'Reflect weekly and review monthly.'],
    faq=[('Which languages does it work for?', 'Any. The journal and prompts are language-neutral; you do the practice in your target language.'), ('Does it include translations or lessons?', 'No. It is a practice and organisation tool to use alongside a course, teacher, app or textbook.'),
         ('How do review dates work?', 'Each word\'s next review is calculated from its mastery status: New 1 day, Learning 2, Reviewing 7, Mastered 30. You can change the intervals in Settings.'), ('Does it work in Google Sheets?', 'A Google Sheets–ready copy (no charts) is included. Formulas were tested in LibreOffice Calc, not inside Google Sheets — check after importing.'),
         ('Is it suitable for beginners?', 'Yes — every template and prompt works at any level.')],
    alt_titles=['Language Learning Journal & Vocabulary Tracker', 'Any-Language Practice Planner', 'Foreign Language Study Journal', 'Vocabulary Notebook & Tracker', 'Language Learner\'s Workbook'],
    keywords=['language learning', 'language journal', 'vocabulary tracker', 'language planner', 'learn a language', 'flashcards printable', 'study journal', 'polyglot', 'self study', 'language goals'],
    pins=['50 language practice prompts for any language', 'How to review vocabulary with spaced repetition', 'Language learning weekly planner', 'Mistake correction log for learners', 'Speaking practice tracker', 'Language milestone ideas',
          'Printable vocabulary flashcards', 'Daily language learning log', 'Monthly language progress review', 'Vocabulary spreadsheet with review dates'],
    carousels=['Practise all four skills', '5 speaking prompts for any language', 'Spaced repetition made simple', 'Turn mistakes into progress', 'Inside the Language Practice Journal'],
    ads=['Vocab tracker: "Know which words to review today."', 'Prompt cards: "50 ways to practise."', 'Journal spread: "Every skill, every week."', 'Milestones: "See how far you\'ve come."', 'Flashcards: "Print, cut, practise."'],
    hooks=['Learning a language on your own?', 'Practise every skill — not just vocab.', 'Which words should you review today?', 'Mistakes are data.', 'Any language. Any level.'],
    upsells=['Student Study & Revision System (Product 25)', 'Bundle: Education Collection'],
)


def build():
    P.setup()
    wb = workbook()
    P.add_doc(wb, 'Language_Practice_Journal', 'Language learning practice journal (23 templates)', docx=True, docx_desc='Full journal in one editable Word file', fillable=True)
    cd = cards_doc()
    P.add_doc(cd, 'Printable_Flashcards', 'Blank vocabulary flashcards and 50 prompt cards', docx=False, fillable=False)
    qs = quickstart(P, T, 'Welcome! Set your goals, then practise a little every day — the tracker tells you which words to review.',
                    [('Direction', 'Goals and self-assessment.'), ('Plan & log', 'Weekly planner, daily log.'), ('Vocabulary & grammar', 'Collect, review, construct.'), ('Four skills', 'Listen, read, speak, write.'), ('Reflect', 'Mistakes, weekly & monthly reviews.')],
                    [('Language_Practice_Journal_*.pdf', 'Journal'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Printable_Flashcards_*.pdf', 'Flashcards & prompt cards'), ('Templates_US_LETTER / A4', '23 editable DOCX'), ('Vocabulary_Tracker_*.xlsx', 'Tracker (blank, sample, Google Sheets)')],
                    sheet_steps=[('Settings', 'Language, goals, categories.'), ('Vocabulary', 'Words + automatic review dates.'), ('Practice log', 'Minutes by skill.'), ('Weekly', '8-week summary.'), ('Dashboard', 'Your progress.')],
                    tips=['Little and often', 'Check meanings with reliable sources', 'Speak out loud', 'Log mistakes kindly', 'Not a course or translator'], photo='lg3')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, wb, 'Templates', 'tid', 'Template')
    blank, samp, gs = (P.path('SPREADSHEETS', f'Vocabulary_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); spreadsheet(True, samp); spreadsheet(False, gs, charts=False)
    for f, dsc in [('BLANK', 'Vocabulary tracker — blank'), ('SAMPLE', 'Vocabulary tracker — sample data (English example words)'), ('GOOGLE_SHEETS_READY', 'Vocabulary tracker — Google Sheets–ready copy (no charts)')]:
        P.add_file(f'SPREADSHEETS/Vocabulary_Tracker_{f}.xlsx', dsc)
    nxt = lambda v: (v[6] or v[5]) + dt.timedelta(days=INTERVAL[v[7]])
    due = sum(1 for v in VOCAB if nxt(v) <= TODAY)
    mast = sum(1 for v in VOCAB if v[7] == 'Mastered')
    wk = TODAY - dt.timedelta(days=TODAY.weekday())
    mins = sum(l[2] for l in LOG if l[0] >= wk)
    added = sum(1 for v in VOCAB if wk <= v[5] < wk + dt.timedelta(days=7))
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    EMPTY = lambda v: v in (None, '')
    checks = [('Dashboard', 'A5', len(VOCAB), 'Total words'), ('Dashboard', 'D5', due, f'Due today {due}'), ('Dashboard', 'G5', mast, 'Mastered'), ('Dashboard', 'A8', near(mast / len(VOCAB)), 'Mastery rate'),
              ('Dashboard', 'D8', added, f'Words added this week {added}'), ('Dashboard', 'G8', mins, f'Minutes this week {mins}'), ('Dashboard', 'B13', sum(1 for v in VOCAB if v[7] == 'New'), 'New count'),
              ('Dashboard', 'B21', 20, 'Vocabulary minutes'), ('Dashboard', 'E14', 2, 'Food & drink words'),
              ('Vocabulary', 'I5', lambda v: str(v)[:10] == nxt(VOCAB[0]).isoformat(), 'Reviewing → +7 from last review'), ('Vocabulary', 'I12', lambda v: str(v)[:10] == nxt(VOCAB[7]).isoformat(), 'New, never reviewed → added +1'),
              ('Vocabulary', 'I7', lambda v: str(v)[:10] == nxt(VOCAB[2]).isoformat(), 'Mastered → +30'), ('Vocabulary', 'J5', 'DUE' if nxt(VOCAB[0]) <= TODAY else EMPTY, 'Reviewing status'),
              ('Vocabulary', 'J16', 'DUE' if nxt(VOCAB[11]) <= TODAY else EMPTY, 'Added today status'), ('Weekly', 'B12', mins, 'Weekly minutes')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank total 0'), ('Dashboard', 'A8', 0, 'Blank mastery rate 0')]))
    P.add_xlsx_test(test_xlsx(gs, [('Dashboard', 'A5', 0, 'Google copy total 0'), ('Dashboard', 'D5', 0, 'Google copy due 0')]))
    pg = wb.find
    pv = Previews(P, T, ['lg3', 'lg2', 'lg5'], P.path('PDF', 'Language_Practice_Journal_US_LETTER.pdf'),
                  [pg('Weekly learning planner'), pg('Vocabulary collection pages'), pg('Speaking prompts'), pg('Mistake correction log'), pg('Current proficiency self-assessment'), pg('Sentence construction exercises'),
                   pg('Language milestone tracker'), pg('Conversation practice notes'), pg('Reading comprehension worksheet')],
                  ['23 templates', '50 prompts', 'Flashcards', 'Vocabulary tracker'],
                  ['Goals & self-assessment', 'Weekly planner & daily log', 'Vocabulary collection & review', 'Grammar log & sentence building', 'Listening & reading trackers', 'Speaking & pronunciation logs', 'Writing practice pages',
                   'Conversation notes', 'Mistake correction log', 'Weekly & monthly reviews', 'Milestone tracker', '50 original practice prompts', 'Vocabulary tracker + Google Sheets copy'],
                  labels={pg('Weekly learning planner'): 'Weekly planner', pg('Vocabulary collection pages'): 'Vocabulary', pg('Speaking prompts'): 'Practice prompts', pg('Mistake correction log'): 'Mistake log',
                          pg('Current proficiency self-assessment'): 'Self-assessment', pg('Sentence construction exercises'): 'Sentence building', pg('Language milestone tracker'): 'Milestones', pg('Conversation practice notes'): 'Conversation',
                          pg('Reading comprehension worksheet'): 'Reading', 'use_head': 'Practise any language, every day', 'use_sub': 'All four skills, organised — on paper or on screen.',
                          'files': [('PDF', 'Journal — Letter & A4'), ('PDF', 'Flashcards & prompt cards'), ('DOCX', '23 editable templates'), ('XLSX', 'Vocabulary tracker + Google copy')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Vocabulary', max_rows=11, max_cols=10, start_row=4, title='Vocabulary_Tracker.xlsx', col_w=[110, 190, 230, 90, 70, 86, 86, 80, 86, 56]),
                  xlsx_slides=[('Vocabulary dashboard', 'See your progress at a glance', 'Words due today, mastery rate, words by category and minutes by skill.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=26, max_cols=8, start_row=4, title='Vocabulary_Tracker.xlsx — Dashboard', col_w=[230, 100, 20, 210, 100, 20, 200, 100]))])
    pv.build()
    finish(P, 'A reusable language learning practice journal for any language: 23 templates (60 pages), 50 original practice prompts, printable flashcards and a formula-tested vocabulary tracker (blank, sample and Google Sheets–ready).',
           '1. Read the Quick-Start Guide.\n2. Work through `PDF/Language_Practice_Journal_*.pdf` (or the fillable PDF / Word templates).\n3. Track vocabulary in `SPREADSHEETS/Vocabulary_Tracker_BLANK.xlsx`.', SALES, compat=COMPAT, extra=NOTE)


if __name__ == '__main__':
    build()
