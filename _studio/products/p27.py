from products.common import *
import datetime as dt
from openpyxl.styles import Font

CSS = '''.page h1,.ph-t{letter-spacing:0}
.rv-stars{display:flex;gap:6px;align-items:center;font-size:18pt;color:var(--accent2);letter-spacing:4px}
.raw:has(.rv-lined){display:flex;flex-direction:column;min-height:0}.rv-lined{flex:1;min-height:0;display:flex;flex-direction:column;border-top:1px solid var(--line);padding-top:6px}.rv-lined>b{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:700}.rv-lined>i{flex:1;border-bottom:1px solid var(--line);min-height:0.22in}
.yr{display:grid;grid-template-columns:repeat(10,1fr);gap:5px}.yr div{height:0.6in;border:1px solid var(--line);border-radius:3px;position:relative;background:#fff}
.yr div span{position:absolute;left:4px;top:2px;font-size:6pt;color:var(--muted);font-family:var(--body)}
.ch-l{columns:2;column-gap:24px;font-size:8.8pt;line-height:1.5}.ch-l div{break-inside:avoid;padding:5px 0;border-bottom:1px solid var(--line);display:flex;gap:8px}.ch-l b{color:var(--accent);font-family:var(--head);font-size:11pt;min-width:22px}
'''
T0 = Theme(head='Cormorant Garamond', body='Source Serif 4', paper='#FBF7F0', ink='#2B2320', muted='#6E6259', accent='#7A2E3A', accent2='#B08A4E',
           soft='#F3EBDD', line='#E2D6C3', header='left', cb='round', head_weight=600, radius='4px', head_track='0', body_size='9.3pt')
T = Theme(**{**T0.__dict__, 'extra_css': CSS})
P = Product(27, '27_ULTIMATE_READING_COMPANION', 'The Ultimate Reading Companion',
            'A premium reading journal — 20 templates, 30 original reading challenges, 30 book review pages, a fillable digital edition and a reading tracker spreadsheet.', T, '$12', 'Personal Interests')

CHALLENGES = ['A book recommended by a friend', 'A book by an author you have never read', 'A book set in a country you have never visited', 'A book under 200 pages', 'A book over 500 pages', 'A classic you have always meant to read',
              'A book in a genre you rarely choose', 'A debut novel', 'A book of short stories', 'A non-fiction book about a topic you know nothing about', 'A memoir or autobiography', 'A book with a one-word title',
              'A book you can finish in one sitting', 'A book chosen only by its cover', 'A book from the bottom of your to-be-read pile', 'A book translated from another language', 'A book of poetry', 'A book a family member loved',
              'A book with a main character very different from you', 'A book set in the past', 'A book set in the future', 'A book you started but never finished', 'A book recommended by a librarian or bookseller', 'A book about nature or the outdoors',
              'A book that has been made into a film or series — read it first', 'A book written over a century ago', 'A book with a number in the title', 'A re-read of a childhood favourite', 'A book you would normally consider "not for you"', 'A book you will pass on to someone else']
assert len(CHALLENGES) == 30
RATING = [('5 stars', 'Unforgettable — a new favourite I will recommend and re-read'), ('4 stars', 'Excellent — really enjoyed it, minor reservations'), ('3 stars', 'Good — enjoyable, some parts worked better than others'),
          ('2 stars', 'Mixed — some moments, but it didn\'t hold me'), ('1 star', 'Not for me — finished it (or didn\'t)')]


def review_page():
    return [
        Fields(['Title', 'Author', 'Genre', 'Format', 'Pages', 'Started', 'Finished', 'Recommended by'], cols=2),
        Cols([Box('Rating', [Raw('<div class="rv-stars">☆ ☆ ☆ ☆ ☆</div>', docx_text=lambda w: w.para('Rating: ☆ ☆ ☆ ☆ ☆')), Fields(['Story', 'Characters', 'Writing', 'Pace'], cols=2)])],
             [Box('In one sentence', [Lines(3)])]),
        Table([('Prompt', 1.8), ('My thoughts', 4.2)], rows=0, rowh='0.55in', first_col_bold=True, data=[[q, ''] for q in ['What it\'s about (no spoilers)', 'What I loved', 'What didn\'t work for me', 'Favourite moment or character']]),
        Raw('<div class="rv-lined"><b>Favourite quote · Final thoughts</b>' + '<i></i>' * 7 + '</div>', fill=True, docx_text=lambda w: [w.para('_' * 80) for _ in range(6)]),
        Fields(['Would I recommend it? To whom?', 'Re-read? (yes / maybe / no)'], cols=2),
    ]


def journal():
    d = Doc(P.info, 'The Ultimate Reading Companion', T, short='The Reading Companion')
    d.cover('The Ultimate *Reading* Companion', 'Record, organise and reflect on every book you read.', photo='bk1', style='split', kicker='Reading journal', badge='30 challenges')
    d.page('Welcome, reader', [
        Lead('This companion is a home for your reading life: what you want to read, what you are reading now, what you thought, and how your reading grows over time.'),
        Steps([('Set intentions', 'Goals, annual tracker and monthly plans.'), ('Collect', 'Reading list, to-be-read collection, favourite authors and recommendations.'), ('Reflect', 'Book reviews, ratings, characters, quotations, plot and theme.'),
               ('Play', '30 original reading challenges and book comparisons.'), ('Track & review', 'Habit tracker, reading time, lending log, dashboard, monthly and year-end reviews.')]),
        Cols([Box('Use it your way', [Checklist(['Print the pages you love most', 'Fill in the digital (fillable) edition on a tablet', 'Track numbers in the reading spreadsheet'], compact=True)])],
             [Box('This journal belongs to', [Fields(['Name', 'Started on'], cols=1)])]),
    ], kicker='Begin')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'{kicker}')
            d.pages[-1].tid = n[0]

    d.divider('Intentions', 'Goals, plans and the year ahead in books.', photo='bk2')
    tp('Personal reading goals', [
        Fields(['Books I\'d like to read this year', 'Pages / hours goal (optional)'], cols=2),
        Table([('Question', 2.2), ('My answer', 3.8)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[q, ''] for q in ['Why do I read?', 'Genres I want to explore', 'Authors I want to read more of', 'Books I want to finally finish', 'When and where will I read?', 'How will I make more time to read?', 'What would make this a great reading year?']]),
        Box('My reading intention', [Lines(3)], tone='soft'),
    ], 'Intentions')
    tp('Annual reading tracker', [
        Prose('Colour or write the title on a spine for every book you finish. Use your own colour key for genres or ratings.'),
        Raw('<div class="yr">' + ''.join(f'<div><span>{i}</span></div>' for i in range(1, 101)) + '</div>', docx_text=lambda w: w.table(['#', 'Title', '#', 'Title'], [[str(i), '', str(i + 50), ''] for i in range(1, 51)], widths=[0.4, 2.8, 0.4, 2.8])),
        Fields(['Colour key 1', 'Colour key 2', 'Colour key 3', 'Colour key 4'], cols=4),
    ], 'Intentions')
    mp = lambda: [Fields(['Month', 'Books planned', 'Books finished'], cols=3),
                  Table([('Title', 2.2), ('Author', 1.4), ('Why this month?', 1.6), ('Done', 0.5)], rows=0, rowh='0.42in', check_cols={3}, title='Reading plan', data=[[''] * 4 for _ in range(6)]),
                  Table([(dd, 0.857) for dd in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']], rows=5, rowh='0.66in', title='Reading days'),
                  Cols([Box('Book club / events', [Lines(3)])], [Box('Notes', [Lines(3)])])]
    tp('Monthly reading planner', mp(), 'Intentions', more=[('Monthly reading planner (2)', mp())])

    d.divider('Collections', 'Lists, wishes and the authors you love.', photo='bk6')
    rl = lambda: [Table([('#', 0.35), ('Title', 2.2), ('Author', 1.4), ('Genre', 0.9), ('Rating', 0.6), ('Finished', 0.55)], rows=0, rowh='0.38in', data=[[str(i), '', '', '', '', ''] for i in range(1, 23)])]
    tp('Reading list', rl(), 'Collections', more=[('Reading list (2)', rl())])
    tbr = lambda: [Table([('Title', 2.0), ('Author', 1.3), ('Where I heard of it', 1.4), ('Owned?', 0.6), ('Priority', 0.7)], rows=0, rowh='0.4in', data=[[''] * 5 for _ in range(21)])]
    tp('To-be-read collection', tbr(), 'Collections', more=[('To-be-read collection (2)', tbr())])
    tp('Favourite author collection', [
        *[Box(f'Author {k}', [Fields(['Name', 'Why I love their writing'], cols=2), Table([('Books I\'ve read', 3.0), ('Books still to read', 3.0)], rows=4, rowh='0.34in')]) for k in range(1, 4)],
    ], 'Collections')
    tp('Book recommendation list', [
        Table([('Title', 1.8), ('Author', 1.2), ('Recommended by / to', 1.3), ('Why', 1.4), ('Read?', 0.5)], rows=0, rowh='0.42in', check_cols={4}, data=[[''] * 5 for _ in range(19)]),
    ], 'Collections')

    d.divider('Reflections', 'Reviews, ratings, characters, quotations and ideas.', photo='bk7')
    d.page('My book rating system', [
        Prose('A consistent rating system makes your reviews more useful over time. Adapt this one to suit you.'),
        Table([('Stars', 1.4), ('What it means to me', 4.6)], rows=0, rowh='0.5in', first_col_bold=True, data=[list(r) for r in RATING]),
        Table([('Element', 1.6), ('What I consider', 3.2), ('Weight (my choice)', 1.2)], rows=0, rowh='0.42in', first_col_bold=True, title='Optional detailed scores',
              data=[['Story / ideas', 'Plot, originality, argument', ''], ['Characters', 'Depth, believability, growth', ''], ['Writing', 'Style, language, voice', ''], ['Pace', 'Did it hold my attention?', ''], ['Impact', 'Did it stay with me?', '']]),
        Box('My own rating notes', [Lines(4)], tone='soft'),
    ], kicker='Reflections')
    tp('Book review page', review_page(), 'Book review', more=[(f'Book review page ({k})', review_page()) for k in range(2, 31)])
    ca = lambda: [Fields(['Book', 'Character'], cols=2),
                  Table([('Aspect', 1.6), ('Notes', 4.4)], rows=0, rowh='0.6in', first_col_bold=True,
                        data=[[a, ''] for a in ['First impression', 'Personality & motivations', 'Relationships', 'How they change', 'Key moments', 'What they taught me', 'Who they remind me of']]),
                  Box('Character quote', [Lines(3)], tone='soft')]
    tp('Character analysis sheet', ca(), 'Reflections', more=[('Character analysis sheet (2)', ca())])
    qp = lambda: [Table([('Quotation', 4.2), ('Book & page', 1.8)], rows=0, rowh='0.92in', data=[['', ''] for _ in range(9)])]
    tp('Favourite quotation pages', qp(), 'Reflections', more=[(f'Favourite quotation pages ({k})', qp()) for k in (2, 3)])
    pt = lambda: [Fields(['Book', 'Author'], cols=2),
                  Table([('Prompt', 1.9), ('My reflection', 4.1)], rows=0, rowh='0.7in', first_col_bold=True,
                        data=[[q, ''] for q in ['Plot in brief (beginning, middle, end)', 'Turning point', 'Main themes', 'Symbols or motifs I noticed', 'What the author might be saying', 'Questions it left me with', 'How it connects to my life']])]
    tp('Plot and theme reflection', pt(), 'Reflections', more=[('Plot and theme reflection (2)', pt())])
    bc = lambda: [Fields(['Book A', 'Book B'], cols=2),
                  Table([('Element', 1.6), ('Book A', 2.2), ('Book B', 2.2)], rows=0, rowh='0.62in', first_col_bold=True,
                        data=[[e, '', ''] for e in ['Premise', 'Main character', 'Setting', 'Themes', 'Writing style', 'Pacing', 'Ending', 'Rating']]),
                  Box('Which did I prefer, and why?', [Lines(3)], tone='soft')]
    tp('Book comparison worksheet', bc(), 'Reflections', more=[('Book comparison worksheet (2)', bc())])

    d.divider('Challenges & Habits', 'Thirty original challenges and gentle tracking.', photo='bk3')
    d.page('30 reading challenges', [
        Prose('Original, timeless challenges to stretch your reading. Complete them in any order, at your own pace — one book can count for several.'),
        Raw('<div class="ch-l">' + ''.join(f'<div><b>{i + 1:02d}</b><span>{esc(c)}</span></div>' for i, c in enumerate(CHALLENGES)) + '</div>', docx_text=lambda w: [w.para(f'{i + 1:02d}. {c}') for i, c in enumerate(CHALLENGES)]),
    ], kicker='Challenges')
    ct = lambda a, b: [Table([('#', 0.35), ('Challenge', 2.6), ('Book I chose', 2.0), ('Date', 0.6), ('✓', 0.45)], rows=0, rowh='0.5in', check_cols={4}, data=[[f'{i + 1:02d}', CHALLENGES[i], '', '', ''] for i in range(a, b)])]
    tp('Reading challenge tracker', ct(0, 15), 'Challenges', more=[('Reading challenge tracker (2)', ct(15, 30))])
    tp('Reading habit tracker', [
        Fields(['Month', 'Daily goal (pages or minutes)'], cols=2),
        Table([('Day', 0.4), ('Read?', 0.45), ('Pages / mins', 0.75), ('Book', 1.4), ('Day', 0.4), ('Read?', 0.45), ('Pages / mins', 0.75), ('Book', 1.4)], rows=0, rowh='0.38in', check_cols={1, 5},
              data=[[str(i), '', '', '', str(i + 16) if i + 16 <= 31 else '', '', '', ''] for i in range(1, 17)]),
        Fields(['Days read', 'Longest streak', 'Total pages / minutes'], cols=3),
    ], 'Habits')
    tp('Reading time log', [
        Table([('Date', 0.6), ('Book', 1.9), ('Start–end', 0.9), ('Minutes', 0.6), ('Pages', 0.6), ('Where I read', 0.8), ('Mood', 0.6)], rows=0, rowh='0.4in', data=[[''] * 7 for _ in range(21)]),
    ], 'Habits')
    tp('Books lent and borrowed tracker', [
        Table([('Title', 1.7), ('Lent to', 1.1), ('Date', 0.6), ('Returned', 0.7)], rows=0, rowh='0.38in', title='Books I have lent', check_cols={3}, data=[[''] * 4 for _ in range(9)]),
        Table([('Title', 1.7), ('Borrowed from', 1.1), ('Date', 0.6), ('Returned', 0.7)], rows=0, rowh='0.38in', title='Books I have borrowed (including library)', check_cols={3}, data=[[''] * 4 for _ in range(9)]),
    ], 'Habits')
    d.divider('Reviews', 'Look back, celebrate and plan what\'s next.', photo='bk4')
    tp('Reading progress dashboard', [
        Fields(['Period', 'Books finished', 'Pages read', 'Hours read'], cols=4),
        Table([('Genre', 1.6), ('Books', 0.6), ('Genre', 1.6), ('Books', 0.6)], rows=0, rowh='0.36in', title='Books by genre',
              data=[['Literary fiction', '', 'Non-fiction', ''], ['Mystery & thriller', '', 'Memoir & biography', ''], ['Fantasy & sci-fi', '', 'History', ''], ['Romance', '', 'Self-development', ''], ['Classics', '', 'Poetry', ''], ['Other: ______', '', 'Other: ______', '']]),
        Cols([Box('Format', [Table([('Format', 1.2), ('Books', 0.6)], rows=0, rowh='0.32in', data=[['Print', ''], ['E-book', ''], ['Audiobook', ''], ['Library', '']])])],
             [Box('Ratings', [Table([('Stars', 1.2), ('Books', 0.6)], rows=0, rowh='0.26in', data=[['5 stars', ''], ['4 stars', ''], ['3 stars', ''], ['2 stars', ''], ['1 star', '']])])]),
        Fields(['Challenges completed (of 30)', 'Longest book', 'Shortest book', 'Favourite so far'], cols=2),
    ], 'Reviews')
    mr = lambda: [Fields(['Month', 'Books finished', 'Pages / hours', 'Days read'], cols=4),
                  Table([('Title', 2.4), ('Author', 1.5), ('Rating', 0.9), ('Format', 1.2)], rows=6, rowh='0.38in', title='Books I finished'),
                  Table([('Prompt', 2.0), ('Reflection', 4.0)], rows=0, rowh='0.6in', first_col_bold=True, data=[[q, ''] for q in ['Book of the month', 'Most surprising read', 'A quote that stayed with me', 'What I want to read next month']])]
    tp('End-of-month review', mr(), 'Reviews', more=[('End-of-month review (2)', mr())])
    tp('Year-end reading reflection', [
        Fields(['Year', 'Books read', 'Pages read', 'Goal met?'], cols=4),
        Table([('Award', 2.0), ('Book', 4.0)], rows=0, rowh='0.42in', first_col_bold=True, title='My reading awards',
              data=[[a, ''] for a in ['Book of the year', 'Best fiction', 'Best non-fiction', 'Most memorable character', 'Best opening line', 'Biggest surprise', 'Most beautiful writing', 'Book I recommended most', 'Best re-read']]),
        Box('Favourite quote of the year', [Lines(3)], tone='soft'),
    ], 'Reviews', more=[('Year-end reading reflection (2)', [Table([('Question', 2.2), ('Reflection', 3.8)], rows=0, rowh='0.8in', first_col_bold=True,
                                                                     data=[[q, ''] for q in ['How did my reading change this year?', 'Which genres or authors did I discover?', 'What did reading give me this year?', 'Books I abandoned — and why', 'Reading goals for next year', 'Ten books I most want to read next']])])])
    d.divider('Extras', 'Book club notes and series tracking.', photo='bk5')
    bkc = lambda: [Fields(['Book', 'Meeting date', 'Host / location', 'Attendees'], cols=2),
                   Table([('Discussion prompt', 2.4), ('Notes', 3.6)], rows=0, rowh='0.7in', first_col_bold=True,
                         data=[[q, ''] for q in ['First reactions', 'Favourite / least favourite moments', 'Characters we discussed', 'Themes & big questions', 'Different opinions in the group', 'Next book chosen']])]
    tp('Book club notes', bkc(), 'Extras', more=[('Book club notes (2)', bkc())])
    tp('Series tracker', [
        *[Box(f'Series {k}', [Fields(['Series name', 'Author'], cols=2), Table([('#', 0.4), ('Title', 3.0), ('Owned', 0.7), ('Read', 0.7), ('Rating', 1.2)], rows=4, rowh='0.28in', check_cols={2, 3})]) for k in (1, 2, 3)],
    ], 'Extras')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
D = lambda n: TODAY + dt.timedelta(days=n)
GENRES = ['Literary fiction', 'Mystery & thriller', 'Fantasy & sci-fi', 'Romance', 'Classics', 'Non-fiction', 'Memoir & biography', 'History', 'Self-development', 'Poetry', 'Other']
FORMATS = ['Print', 'E-book', 'Audiobook', 'Library']
STATUSES = ['To read', 'Reading', 'Finished', 'Paused', 'Did not finish']
# Fictional titles and authors only.
BOOKS = [('The Lantern Keeper', 'Iris Calloway', 'Literary fiction', 'Print', 342, 'Finished', D(-80), D(-66), None, 5),
         ('A Quiet Arithmetic', 'Tomas Reyner', 'Mystery & thriller', 'E-book', 410, 'Finished', D(-64), D(-52), None, 4),
         ('Salt and Starlight', 'Mara Delacroix', 'Fantasy & sci-fi', 'Print', 512, 'Finished', D(-50), D(-31), None, 4),
         ('Small Rooms, Big Windows', 'Hana Okafor', 'Memoir & biography', 'Audiobook', 288, 'Finished', D(-30), D(-21), None, 3),
         ('The Cartographer\'s Daughter', 'Elias Brandt', 'Literary fiction', 'Library', 376, 'Finished', D(-20), D(-9), None, 5),
         ('Tidelines', 'June Mercer', 'Poetry', 'Print', 96, 'Finished', D(-8), D(-6), None, 4),
         ('The Long Way Round', 'Omar Haddad', 'Non-fiction', 'Print', 304, 'Reading', D(-5), None, 120, None),
         ('Winter Orchard', 'Clara Voss', 'Romance', 'E-book', 352, 'Reading', D(-3), None, 60, None),
         ('Ninth Hour', 'Sebastian Wylde', 'Mystery & thriller', 'Print', 420, 'Did not finish', D(-40), None, 90, 2),
         ('Notes on Kindness', 'Priya Lal', 'Self-development', 'Print', 210, 'To read', None, None, None, None),
         ('The Glass Archive', 'Leo Marchetti', 'Fantasy & sci-fi', 'Print', 468, 'To read', None, None, None, None),
         ('Harbour of Bells', 'Nadia Stroud', 'Classics', 'Library', 330, 'Finished', D(-420), D(-405), None, 4)]
LOGS = [(D(-6), 'The Long Way Round', 40, 35), (D(-5), 'The Long Way Round', 30, 25), (D(-3), 'Winter Orchard', 25, 20), (D(-2), 'The Long Way Round', 50, 40), (D(-1), 'Winter Orchard', 35, 30), (D(0), 'Winter Orchard', 0, 0)]
LOGS = LOGS[:-1]
CH_DONE = {0: 'The Lantern Keeper', 3: 'Tidelines', 9: 'The Long Way Round', 10: 'Small Rooms, Big Windows', 16: 'Tidelines'}


def spreadsheet(sample, path, charts=True):
    x = XL(accent='#7A2E3A', soft='#F3EBDD', ink='#2B2320', accent2='#B08A4E')
    x.instructions('Reading Tracker', 'Your book inventory with status, ratings and progress — plus a reading log, challenge tracker and dashboard.', [
        ('Set up', ['1. Settings — yearly book goal, daily pages goal, and your genres and formats.']),
        ('Library', ['2. Library — one row per book: title, author, genre, format, pages, status, dates, current page and rating (1–5).',
                     '   Progress %, star rating, days to read and the finished year/month are calculated automatically.']),
        ('Log & challenges', ['3. Reading log — date, book, pages and minutes.', '4. Challenges — 30 original challenges; enter the book you used and the date.']),
        ('Dashboard', ['Books finished this year vs goal, pages, currently reading with progress, average rating, books by genre and month.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. A Google Sheets–ready copy (no charts) is included. Functions: COUNTIFS, SUMIFS, AVERAGEIFS, INDEX, SMALL, REPT, IFERROR, TODAY, YEAR, MONTH. Not tested inside Google Sheets itself — check results after importing.',
                           'Sample titles and authors are fictional.'])])
    S = x.sheet('Settings', 'Settings', 'Edit the yellow cells.', widths=[30, 12, 4, 22, 4, 16, 4, 18])
    for i, (lab, v) in enumerate([('Books goal this year', 24), ('Daily reading goal (pages)', 20)]):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); S.cell(row=5 + i, column=2, value=v)
    x.grid(S, 5, 6, 1, 2, inputs={2})
    x.headers(S, 9, ['Genres', '', '', 'Formats', '', 'Statuses'])
    for i, g in enumerate(GENRES + [None]):
        S.cell(row=10 + i, column=1, value=g)
    for i, f in enumerate(FORMATS + [None] * 2):
        S.cell(row=10 + i, column=4, value=f)
    for i, s in enumerate(STATUSES):
        S.cell(row=10 + i, column=6, value=s)
    x.grid(S, 10, 21, 1, 1, inputs={1}); x.grid(S, 10, 15, 4, 4, inputs={4}); x.grid(S, 10, 14, 6, 6)
    Lb = x.sheet('Library', 'Library', 'Status: To read · Reading · Finished · Paused · Did not finish. Grey columns calculate automatically.', widths=[30, 20, 18, 11, 8, 14, 12, 12, 10, 10, 8, 11, 10, 9, 9])
    x.headers(Lb, 4, ['Title', 'Author', 'Genre', 'Format', 'Pages', 'Status', 'Started', 'Finished', 'Current page', 'Progress', 'Rating', 'Stars', 'Days to read', 'Year', 'Month'])
    if sample:
        for i, b in enumerate(BOOKS):
            x.put(Lb, 5 + i, 1, [list(b[:9]) + [None, b[9]]])
    NB = 1500
    for r in range(5, 5 + NB):
        Lb[f'J{r}'] = f'=IF(A{r}="","",IF(F{r}="Finished",1,IF(OR(N(E{r})=0,I{r}=""),0,MIN(1,I{r}/E{r}))))'
        Lb[f'L{r}'] = f'=IF(OR(A{r}="",K{r}=""),"",REPT("★",K{r})&REPT("☆",5-K{r}))'
        Lb[f'M{r}'] = f'=IF(OR(G{r}="",H{r}=""),"",H{r}-G{r}+1)'
        Lb[f'N{r}'] = f'=IF(OR(H{r}="",F{r}<>"Finished"),"",YEAR(H{r}))'
        Lb[f'O{r}'] = f'=IF(OR(H{r}="",F{r}<>"Finished"),"",MONTH(H{r}))'
    x.grid(Lb, 5, 4 + NB, 1, 15, inputs={1, 2, 3, 4, 5, 6, 7, 8, 9, 11}, fmt={7: 'dd mmm yyyy', 8: 'dd mmm yyyy', 10: '0%'})
    x.dv_list(Lb, f'C5:C{4+NB}', formula='Settings!$A$10:$A$21'); x.dv_list(Lb, f'D5:D{4+NB}', formula='Settings!$D$10:$D$15'); x.dv_list(Lb, f'F5:F{4+NB}', formula='Settings!$F$10:$F$14')
    x.dv_date(Lb, f'G5:H{4+NB}'); x.dv_num(Lb, f'K5:K{4+NB}', 1, 5); x.dv_num(Lb, f'E5:E{4+NB}', 1, 5000)
    x.bar_auto(Lb, f'J5:J{4+NB}', 'B08A4E')
    for s, bg, fg in (('Finished', 'E8F0E3', '3E6B2E'), ('Reading', 'F3EBDD', '7A2E3A'), ('Did not finish', 'EEEEEE', '777777'), ('Paused', 'FFF4DC', '8A6A1E')):
        x.cf(Lb, f'F5:F{4+NB}', f'F5="{s}"', bg, fg, bold=True)
    Lb.column_dimensions['N'].hidden = True; Lb.column_dimensions['O'].hidden = True
    Lb['L4'].font = Font(bold=True, color='FFFFFF')
    Lb.freeze_panes = 'B5'; Lb.auto_filter.ref = f'A4:M{4+NB}'
    for r in range(5, 5 + NB):
        Lb[f'L{r}'].font = Font(color='B08A4E', size=11)
    G = x.sheet('Reading log', 'Reading Log', 'Daily pages and minutes. Choose the book from the dropdown.', widths=[13, 32, 10, 10])
    x.headers(G, 4, ['Date', 'Book', 'Pages', 'Minutes'])
    if sample:
        for i, l in enumerate(LOGS):
            x.put(G, 5 + i, 1, [list(l)])
    NG = 2000
    x.grid(G, 5, 4 + NG, 1, 4, inputs={1, 2, 3, 4}, fmt={1: 'ddd dd mmm yyyy'})
    x.dv_date(G, f'A5:A{4+NG}'); x.dv_list(G, f'B5:B{4+NG}', formula=f'Library!$A$5:$A${4+NB}'); x.dv_num(G, f'C5:D{4+NG}', 0, 2000)
    G.freeze_panes = 'A5'
    C = x.sheet('Challenges', '30 Reading Challenges', 'Enter the book you chose and the date you finished it.', widths=[5, 58, 30, 13, 10])
    x.headers(C, 4, ['#', 'Challenge', 'Book', 'Date', 'Done'])
    for i, ch in enumerate(CHALLENGES):
        r = 5 + i
        C[f'A{r}'] = i + 1; C[f'B{r}'] = ch
        if sample and i in CH_DONE:
            C[f'C{r}'] = CH_DONE[i]; C[f'D{r}'] = D(-5)
        C[f'E{r}'] = f'=IF(C{r}="","","✓")'
    x.grid(C, 5, 34, 1, 5, inputs={3, 4}, fmt={4: 'dd mmm yyyy'}); x.dv_date(C, 'D5:D34')
    x.cf(C, 'A5:E34', '$E5="✓"', 'E8F0E3', '3E6B2E')
    M = x.sheet('Monthly', 'This Year by Month', 'Books finished, pages and average rating for the current year.', widths=[12, 12, 12, 14])
    x.headers(M, 4, ['Month', 'Books', 'Pages', 'Avg rating'])
    LB = lambda c: f'Library!${c}$5:${c}${4+NB}'
    for i in range(12):
        r = 5 + i
        M[f'A{r}'] = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][i]
        M[f'B{r}'] = f'=COUNTIFS({LB("N")},YEAR(TODAY()),{LB("O")},{i + 1})'
        M[f'C{r}'] = f'=SUMIFS({LB("E")},{LB("N")},YEAR(TODAY()),{LB("O")},{i + 1})'
        M[f'D{r}'] = f'=IFERROR(AVERAGEIFS({LB("K")},{LB("N")},YEAR(TODAY()),{LB("O")},{i + 1}),"")'
    x.grid(M, 5, 16, 1, 4, fmt={4: '0.0'})
    if charts:
        x.chart(M, 'col', 'F4', Reference(M, min_col=2, min_row=4, max_row=16), Reference(M, min_col=1, min_row=5, max_row=16), 'Books finished by month', w=15, hgt=7.5)
    Db = x.sheet('Dashboard', 'Reading Dashboard', None, widths=[28, 13, 4, 26, 13, 4, 26, 13])
    x.kpi(Db, 4, 1, 'BOOKS FINISHED THIS YEAR', f'=COUNTIF({LB("N")},YEAR(TODAY()))', '0')
    x.kpi(Db, 4, 4, 'GOAL PROGRESS', '=IF(Settings!B5=0,0,A5/Settings!B5)', '0%')
    x.kpi(Db, 4, 7, 'PAGES READ THIS YEAR', f'=SUMIFS({LB("E")},{LB("N")},YEAR(TODAY()))', '#,##0')
    x.kpi(Db, 7, 1, 'CURRENTLY READING', f'=COUNTIF({LB("F")},"Reading")', '0')
    x.kpi(Db, 7, 4, 'TO-BE-READ', f'=COUNTIF({LB("F")},"To read")', '0')
    x.kpi(Db, 7, 7, 'AVERAGE RATING (FINISHED)', f'=IFERROR(AVERAGEIFS({LB("K")},{LB("F")},"Finished"),0)', '0.0')
    x.kpi(Db, 10, 1, 'AVG DAYS PER BOOK', f'=IFERROR(AVERAGEIFS({LB("M")},{LB("F")},"Finished"),0)', '0')
    x.kpi(Db, 10, 4, 'CHALLENGES COMPLETED', '=COUNTIF(Challenges!$E$5:$E$34,"✓")', '0')
    x.kpi(Db, 10, 7, 'PAGES LOGGED (LAST 7 DAYS)', f"=SUMIFS('Reading log'!$C$5:$C${4+NG},'Reading log'!$A$5:$A${4+NG},\">\"&(TODAY()-7))", '0')
    x.section(Db, 'A14', 'Currently reading')
    x.headers(Db, 15, ['Title', 'Progress', '', 'Author', 'Page'], fill='B08A4E')
    for r in range(5, 5 + NB):
        Lb[f'Z{r}'] = f'=IF(F{r}="Reading",ROW(),"")'
    Lb.column_dimensions['Z'].hidden = True
    for i in range(5):
        r = 16 + i
        Db[f'Z{r}'] = f'=IFERROR(SMALL(Library!$Z$5:$Z${4+NB},{i + 1}),"")'
        Db[f'A{r}'] = f'=IF(Z{r}="","",INDEX(Library!$A:$A,Z{r}))'
        Db[f'B{r}'] = f'=IF(Z{r}="","",INDEX(Library!$J:$J,Z{r}))'
        Db[f'D{r}'] = f'=IF(Z{r}="","",INDEX(Library!$B:$B,Z{r}))'
        Db[f'E{r}'] = f'=IF(Z{r}="","",INDEX(Library!$I:$I,Z{r})&" / "&INDEX(Library!$E:$E,Z{r}))'
    Db.column_dimensions['Z'].hidden = True
    x.grid(Db, 16, 20, 1, 5, fmt={2: '0%'}); x.bar_auto(Db, 'B16:B20', 'B08A4E')
    x.section(Db, 'A23', 'Books finished by genre (all time)')
    x.headers(Db, 24, ['Genre', 'Books', '', 'Avg rating'], fill='7A2E3A')
    for i in range(12):
        r = 25 + i
        Db[f'A{r}'] = f'=IF(Settings!A{10+i}="","",Settings!A{10+i})'
        Db[f'B{r}'] = f'=IF(A{r}="","",COUNTIFS({LB("C")},A{r},{LB("F")},"Finished"))'
        Db[f'D{r}'] = f'=IF(A{r}="","",IFERROR(AVERAGEIFS({LB("K")},{LB("C")},A{r},{LB("F")},"Finished"),""))'
    x.grid(Db, 25, 36, 1, 4, fmt={4: '0.0'})
    if charts:
        x.chart(Db, 'bar', 'J4', Reference(Db, min_col=2, min_row=24, max_row=35), Reference(Db, min_col=1, min_row=25, max_row=35), 'Books finished by genre', w=13, hgt=8)
        x.chart(Db, 'col', 'J21', Reference(M, min_col=2, min_row=4, max_row=16), Reference(M, min_col=1, min_row=5, max_row=16), 'Books finished this year by month', w=13, hgt=7)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Ultimate Reading Companion', price='$12',
    tagline='A premium reading journal — 20 templates, 30 book review pages, 30 original reading challenges, a fillable digital edition and a reading tracker spreadsheet.',
    cover_text='THE ULTIMATE READING COMPANION — Reading journal · 30 review pages · 30 challenges · Fillable PDF · Reading tracker',
    description="""A beautiful home for your reading life. **The Ultimate Reading Companion** is a literary-style journal for recording, organising and reflecting on every book you read.

**Inside (75+ pages, 20 templates):** personal reading goals · annual reading tracker (100 spines) · monthly reading planner · reading list · to-be-read collection · **30 book review pages** · book rating system · character analysis sheets · favourite quotation pages · plot and theme reflection · favourite author collection · book comparison worksheets · reading challenge tracker · reading habit tracker · reading time log · book recommendation list · books lent and borrowed tracker · reading progress dashboard · end-of-month review · year-end reading reflection — plus book club notes and a series tracker.

**30 original reading challenges** — timeless, not tied to any season or year.

**Fillable digital edition** for tablets and computers, plus every template as an editable Word file.

**Reading tracker spreadsheet:** book inventory with status, ratings (stars), progress %, days to read, reading log, the 30 challenges and a dashboard with your yearly goal. Blank, sample and Google Sheets–ready versions.""",
    customer='Book lovers, book club members and anyone who wants to read more intentionally and remember what they read.',
    benefits=['Remember every book you read', 'Write thoughtful reviews quickly', 'Keep your TBR organised', 'Collect favourite quotes in one place', 'Stretch your reading with 30 challenges', 'Track progress towards a yearly goal',
              'See your reading by genre and month', 'Never lose track of lent books', 'Run better book club discussions', 'Celebrate your reading year'],
    included=['Reading journal (PDF, Letter & A4)', 'Fillable digital edition (PDF)', '20 templates as separate editable DOCX files', 'Reading tracker — blank, sample & Google Sheets–ready', 'Quick-Start Guide'],
    how=['Set your reading goals.', 'Plan each month and collect your TBR.', 'Review every book you finish.', 'Complete challenges and track habits.', 'Look back monthly and at year end.'],
    faq=[('Is it dated?', 'No — everything is undated and reusable, and the challenges are timeless.'), ('Can I use it on a tablet?', 'Yes — use the fillable PDF in any PDF app that supports form fields.'),
         ('How many review pages are included?', '30 in the journal; print more anytime or use the Word file.'), ('Does the spreadsheet work in Google Sheets?', 'A Google Sheets–ready copy (no charts) is included. Formulas were tested in LibreOffice Calc, not inside Google Sheets — check after importing.'),
         ('Are the sample books real?', 'No — sample titles and authors in the spreadsheet are fictional.')],
    alt_titles=['Book Journal & Reading Tracker', 'Reading Log Journal', 'Book Review Journal', 'Reader\'s Companion Planner', 'Literary Reading Journal'],
    keywords=['reading journal', 'book journal', 'reading tracker', 'book review template', 'reading log', 'book lover gift', 'tbr list', 'reading challenge', 'book club', 'bookish printable'],
    pins=['30 reading challenges for any time of year', 'Book review journal page', 'Track 100 books in a year', 'Favourite quotes journal page', 'Reading habit tracker', 'Book club discussion notes',
          'Character analysis worksheet', 'To-be-read list printable', 'Year-end reading awards', 'Reading spreadsheet with dashboard'],
    carousels=['30 reading challenges (part 1)', 'How to write a quick book review', 'Make your TBR manageable', 'Your reading year in awards', 'Inside the Reading Companion'],
    ads=['Review page close-up: "Remember every book."', 'Spines tracker: "100 books, one page."', 'Challenges list: "Read beyond your usual shelf."', 'Dashboard: "Your reading, beautifully tracked."', 'Fillable PDF on tablet: "Print it or go digital."'],
    hooks=['Forgot what you read last year?', 'Your TBR deserves a home.', '30 challenges to shake up your shelf.', 'Read with intention.', 'Every book has a story — so does your reading.'],
    upsells=['Travel Planning Command Center (Product 28)', 'Bundle: Personal Interests Collection'],
)


def build():
    P.setup()
    j = journal()
    P.add_doc(j, 'Reading_Companion', 'Reading journal (75+ pages)', docx=True, docx_desc='Full journal in one editable Word file', fillable=True)
    qs = quickstart(P, T, 'Welcome! Set your goals, then review every book you finish — the spreadsheet keeps the numbers.',
                    [('Intentions', 'Goals, annual tracker, monthly plans.'), ('Collections', 'Lists, TBR, authors, recommendations.'), ('Reflections', 'Reviews, characters, quotes, themes.'), ('Challenges', '30 challenges, habits, time log.'), ('Reviews', 'Dashboard, monthly & year-end.')],
                    [('Reading_Companion_*.pdf', 'Print edition'), ('*_FILLABLE.pdf', 'Digital fillable edition'), ('Templates_US_LETTER / A4', '20 editable DOCX'), ('Reading_Tracker_*.xlsx', 'Tracker (blank, sample, Google Sheets)')],
                    sheet_steps=[('Settings', 'Goal, genres, formats.'), ('Library', 'Every book & status.'), ('Reading log', 'Pages & minutes.'), ('Challenges', '30 challenges.'), ('Dashboard', 'Your reading year.')],
                    tips=['Review while it\'s fresh', 'Note page numbers for quotes', 'One book can meet many challenges', 'DNF is allowed', 'Read for joy'], photo='bk1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, j, 'Templates', 'tid', 'Template')
    blank, samp, gs = (P.path('SPREADSHEETS', f'Reading_Tracker_{t}.xlsx') for t in ('BLANK', 'SAMPLE', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); spreadsheet(True, samp); spreadsheet(False, gs, charts=False)
    for f, dsc in [('BLANK', 'Reading tracker — blank'), ('SAMPLE', 'Reading tracker — sample data (fictional books)'), ('GOOGLE_SHEETS_READY', 'Reading tracker — Google Sheets–ready copy (no charts)')]:
        P.add_file(f'SPREADSHEETS/Reading_Tracker_{f}.xlsx', dsc)
    fin = [b for b in BOOKS if b[5] == 'Finished']
    fy = [b for b in fin if b[7].year == TODAY.year]
    pages = sum(b[4] for b in fy)
    avg_r = sum(b[9] for b in fin) / len(fin)
    avg_d = sum((b[7] - b[6]).days + 1 for b in fin) / len(fin)
    p7 = sum(l[2] for l in LOGS if l[0] > TODAY - dt.timedelta(days=7))
    lit = sum(1 for b in fin if b[2] == 'Literary fiction')
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    checks = [('Dashboard', 'A5', len(fy), f'Finished this year {len(fy)}'), ('Dashboard', 'D5', near(len(fy) / 24), 'Goal progress'), ('Dashboard', 'G5', pages, f'Pages this year {pages}'), ('Dashboard', 'A8', 2, 'Currently reading 2'),
              ('Dashboard', 'D8', 2, 'TBR 2'), ('Dashboard', 'G8', near(avg_r), f'Avg rating {avg_r:.2f}'), ('Dashboard', 'A11', near(avg_d), f'Avg days {avg_d:.1f}'), ('Dashboard', 'D11', len(CH_DONE), 'Challenges done'),
              ('Dashboard', 'G11', p7, f'Pages last 7 days {p7}'), ('Dashboard', 'A16', 'The Long Way Round', 'Currently reading #1'), ('Dashboard', 'B16', near(120 / 304), 'Progress 39%'), ('Dashboard', 'E16', '120 / 304', 'Page of total'),
              ('Dashboard', 'B25', lit, 'Literary fiction finished'), ('Library', 'L5', '★★★★★', '5 stars'), ('Library', 'L8', '★★★☆☆', '3 stars'), ('Library', 'J10', near(1), 'Finished = 100%'), ('Library', 'M5', 15, 'Days to read 15'),
              ('Library', 'J13', near(90 / 420), 'DNF progress')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'A5', 0, 'Blank finished 0'), ('Dashboard', 'G8', 0, 'Blank avg rating 0')]))
    P.add_xlsx_test(test_xlsx(gs, [('Dashboard', 'A5', 0, 'Google copy finished 0'), ('Dashboard', 'D11', 0, 'Google copy challenges 0')]))
    pg = j.find
    pv = Previews(P, T, ['bk1', 'bk2', 'bk4'], P.path('PDF', 'Reading_Companion_US_LETTER.pdf'),
                  [pg('Book review page'), pg('Annual reading tracker'), pg('30 reading challenges'), pg('Favourite quotation pages'), pg('Character analysis sheet'), pg('Monthly reading planner'),
                   pg('Year-end reading reflection'), pg('Book comparison worksheet'), pg('To-be-read collection')],
                  ['30 review pages', '30 challenges', 'Fillable PDF', 'Reading tracker'],
                  ['Reading goals & annual tracker', 'Monthly planner', 'Reading list & TBR collection', '30 book review pages', 'Rating system', 'Character analysis', 'Quotation pages', 'Plot & theme reflection',
                   'Author collection & comparisons', '30 original reading challenges', 'Habit tracker & time log', 'Lent & borrowed tracker', 'Monthly & year-end reviews'],
                  labels={pg('Book review page'): 'Book review', pg('Annual reading tracker'): '100-book tracker', pg('30 reading challenges'): '30 challenges', pg('Favourite quotation pages'): 'Quotations',
                          pg('Character analysis sheet'): 'Characters', pg('Monthly reading planner'): 'Monthly plan', pg('Year-end reading reflection'): 'Year-end awards', pg('Book comparison worksheet'): 'Comparison',
                          pg('To-be-read collection'): 'TBR', 'use_head': 'A home for your reading life', 'use_sub': 'Print it, fill it digitally, or track it in the spreadsheet.',
                          'files': [('PDF', 'Journal — Letter & A4'), ('PDF', 'Fillable digital edition'), ('DOCX', '20 editable templates'), ('XLSX', 'Reading tracker + Google copy')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Library', max_rows=12, max_cols=13, start_row=4, title='Reading_Tracker.xlsx — Library', col_w=[170, 110, 110, 70, 50, 80, 76, 76, 60, 60, 46, 80, 60]),
                  xlsx_slides=[('Reading dashboard', 'Your reading year at a glance', 'Goal progress, pages, currently reading, ratings, challenges and books by genre.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=33, max_cols=8, start_row=4, title='Reading_Tracker.xlsx — Dashboard', col_w=[230, 100, 20, 200, 100, 20, 220, 100]))])
    pv.build()
    finish(P, 'A premium literary reading journal: 20 templates across 75+ pages (including 30 book review pages and 30 original reading challenges), a fillable digital edition, editable Word templates and a formula-tested reading tracker spreadsheet.',
           '1. Read the Quick-Start Guide.\n2. Print `PDF/Reading_Companion_*.pdf` or use the `_FILLABLE` edition on a tablet.\n3. Track books in `SPREADSHEETS/Reading_Tracker_BLANK.xlsx`.', SALES, compat=COMPAT)


if __name__ == '__main__':
    build()
