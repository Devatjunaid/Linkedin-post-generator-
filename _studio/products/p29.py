from products.common import *
import datetime as dt
from openpyxl.styles import Font

CSS = '''.raw:has(.st-g){display:flex;flex-direction:column;min-height:0}.st-g{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:12px}
.st-t{border:1px solid var(--line);border-radius:6px;padding:8px 10px;display:flex;flex-direction:column;background:#fff}
.st-h{display:flex;align-items:center;gap:8px;margin-bottom:4px}.st-c{width:0.5in;height:0.5in;border-radius:50%;border:1.3px solid var(--accent2);display:flex;align-items:center;justify-content:center;font-family:var(--head);font-size:8pt;color:var(--accent2)}
.st-h span{font-size:6.8pt;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}.st-t i{flex:1;border-bottom:1px solid var(--line);font-style:normal;font-size:6.5pt;color:#b9b3a6;display:flex;align-items:flex-end;padding-bottom:1px}
.wc{height:100%;border:1px solid var(--line);outline:1px solid var(--line);outline-offset:-7px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:#fff;padding:14px}
.wc-k{font-size:7pt;letter-spacing:.3em;text-transform:uppercase;color:var(--accent2)}.wc-n{font-family:var(--head);font-size:64pt;font-style:italic;color:var(--ink);line-height:1}
.wc-r{width:40%;height:1px;background:var(--accent2);margin:8px 0}.wc-l{width:80%;border-bottom:1px solid var(--line);height:0.34in}.wc-h{font-family:var(--head);font-size:17pt;font-style:italic;color:var(--ink)}
.wc-ls{width:86%;flex:1;display:flex;flex-direction:column;margin-top:6px}.wc-ls i{flex:1;border-bottom:1px solid var(--line)}
'''
T0 = Theme(head='Playfair Display', body='Work Sans', paper='#FFFDF9', ink='#34312C', muted='#7A746A', accent='#6F8570', accent2='#B4945F',
           soft='#F3F0E8', line='#E4DDD0', header='left', cb='round', head_weight=500, radius='6px', head_track='0', body_size='9.2pt')
T = Theme(**{**T0.__dict__, 'extra_css': CSS})
P = Product(29, '29_COMPLETE_WEDDING_PLANNING_SYSTEM', 'The Complete Wedding Planning System',
            'An elegant, reusable wedding planner — 25 planning templates plus 7 bonus templates across 80+ pages, printable cards and a wedding spreadsheet for guests, RSVPs, budget, vendor payments, tasks and the timeline.', T, '$14', 'Wedding')
CATS = ['Venue', 'Catering', 'Attire & accessories', 'Photography & video', 'Flowers & decor', 'Music & entertainment', 'Stationery', 'Cake & desserts', 'Rings', 'Hair & beauty',
        'Transport', 'Favours & gifts', 'Accommodation', 'Officiant & fees', 'Other']


def seating_page():
    tbl = '<div class="st-t"><div class="st-h"><div class="st-c">No.</div><span>Table name / theme</span></div>' + ''.join(f'<i>{k}</i>' for k in range(1, 11)) + '</div>'
    return [Raw('<div class="st-g">' + tbl * 6 + '</div>', fill=True, docx_text=lambda w: [w.table(['Table', 'Guests (1–10)'], [['Table ___', ''] for _ in range(6)], widths=[1.2, 5.2])])]


def planner():
    d = Doc(P.info, 'The Complete Wedding Planning System', T, short='Wedding Planning System')
    d.cover('The Complete *Wedding* Planning System', 'Every detail, beautifully organised — from first ideas to thank-you notes.', photo='wd1', style='split', kicker='Wedding planner', badge='25 templates')
    d.page('Welcome', [
        Lead('Congratulations! This planner gathers your vision, budget, suppliers, guests and the day itself in one calm, organised place.'),
        Steps([('Vision & budget', 'Decide what matters most and how you will pay for it.'), ('Venue & suppliers', 'Compare, choose, contract and keep track of payments.'),
               ('Guests', 'Guest list, invitations, RSVPs, dietary needs and seating.'), ('Details', 'Décor, photography, music, outfits, transport and accommodation.'),
               ('The day', 'Ceremony and reception timelines, master schedule, wedding party roles, final week and emergency kit.'), ('Afterwards', 'Post-wedding tasks and thank-you notes.')]),
        Cols([Box('Use it your way', [Checklist(['Print and keep in a binder', 'Type into the fillable PDF or Word templates', 'Track numbers in the wedding spreadsheet'], compact=True)])],
             [Box('Our wedding', [Fields(['Couple', 'Date', 'Venue'], cols=1)])]),
    ], kicker='Begin')
    d.toc()
    n = [0]

    def tp(title, blocks, kicker, more=()):
        n[0] += 1
        for t2, b2 in [(title, blocks), *more]:
            d.page(t2, b2, kicker=f'Template {n[0]:02d} · {kicker}')
            d.pages[-1].tid = n[0]

    d.page('Planning countdown', [
        Prose('A flexible guide — move tasks to suit your timeline. Tick each one as you go.'),
        Cols([Checklist(['Set budget & priorities', 'Draft guest list', 'Choose date & venue', 'Book officiant'], title='12+ months', compact=True),
              Checklist(['Book photographer & caterer', 'Book music / entertainment', 'Choose wedding party', 'Send save-the-dates'], title='9–12 months', compact=True),
              Checklist(['Order attire', 'Book florist & décor', 'Arrange transport', 'Reserve guest accommodation'], title='6–9 months', compact=True)],
             [Checklist(['Order invitations', 'Plan ceremony details', 'Order cake', 'Book hair & beauty'], title='4–6 months', compact=True),
              Checklist(['Send invitations', 'Buy rings', 'Final fittings scheduled', 'Plan music lists'], title='2–4 months', compact=True),
              Checklist(['Chase RSVPs', 'Seating plan', 'Confirm all suppliers', 'Final payments & timeline'], title='Final month', compact=True)]),
    ], kicker='Overview')
    d.divider('Vision & Budget', 'What matters most — and how you will pay for it.', photo='wd8')
    tp('Wedding vision worksheet', [
        Table([('Question', 2.2), ('Our answer', 3.8)], rows=0, rowh='0.68in', first_col_bold=True,
              data=[[q, ''] for q in ['Three words to describe our wedding', 'Season / time of day', 'Size: intimate, medium or large?', 'Setting (city, countryside, home, abroad…)', 'Colours & style', 'Our top 3 priorities', 'What we can do without', 'How we want guests to feel']]),
        Cols([Box('Partner A\'s must-haves', [Lines(4)])], [Box('Partner B\'s must-haves', [Lines(4)])]),
    ], 'Vision')
    tp('Wedding budget planner', [
        Fields(['Total budget', 'Our contribution', 'Family contributions', 'Contingency (5–10%)'], cols=2),
        Table([('Source', 2.0), ('Amount', 1.0), ('Received', 1.0), ('Notes', 2.0)], rows=4, rowh='0.38in', title='Where the money comes from'),
        Table([('Month', 1.2), ('Planned saving', 1.2), ('Actual', 1.2), ('Running total', 1.2), ('Notes', 1.2)], rows=12, rowh='0.36in', title='Savings plan'),
    ], 'Budget')
    tp('Budget category breakdown', [
        Table([('Category', 1.7), ('Estimate', 0.9), ('Actual', 0.9), ('Deposit paid', 0.9), ('Balance', 0.8), ('Due', 0.8)], rows=0, rowh='0.42in', first_col_bold=True, data=[[c, '', '', '', '', ''] for c in CATS + ['TOTAL']]),
    ], 'Budget')
    d.divider('Venue & Suppliers', 'Compare, choose and keep every payment in view.', photo='wd2')
    vc = [Table([('Factor', 1.5), ('Venue A', 1.5), ('Venue B', 1.5), ('Venue C', 1.5)], rows=0, rowh='0.56in', first_col_bold=True,
                data=[[f, '', '', ''] for f in ['Name & location', 'Available dates', 'Capacity (seated / standing)', 'Hire cost', 'What\'s included', 'Catering (in-house / external)', 'Ceremony on site?', 'Accessibility & parking',
                                                 'Accommodation nearby', 'Curfew / noise limits', 'Deposit & cancellation', 'Overall feel / score']]),
          Fields(['Our choice', 'Booked on'], cols=2)]
    tp('Venue comparison worksheet', vc, 'Venue')
    vd = lambda: [Table([('Service', 1.1), ('Company / contact', 1.5), ('Phone', 1.0), ('Email / website', 1.5), ('Booked', 0.4)], rows=0, rowh='0.48in', check_cols={4},
                        data=[[c, '', '', '', ''] for c in CATS[:15]])]
    tp('Vendor contact directory', vd(), 'Suppliers')
    vcm = lambda: [Fields(['Service', 'Budget for this service'], cols=2),
                   Table([('Factor', 1.5), ('Supplier A', 1.5), ('Supplier B', 1.5), ('Supplier C', 1.5)], rows=0, rowh='0.64in', first_col_bold=True,
                         data=[[f, '', '', ''] for f in ['Name & contact', 'Available on our date?', 'Package / what\'s included', 'Price', 'Deposit & payment terms', 'Cancellation policy', 'Style / portfolio notes', 'Recommended by / reviews', 'Score /10']]),
                   Fields(['Our choice', 'Contract signed'], cols=2)]
    tp('Vendor comparison tracker', vcm(), 'Suppliers', more=[(f'Vendor comparison tracker — {s}', vcm()) for s in ('Photography & video', 'Catering', 'Flowers & décor', 'Music & entertainment', 'Cake', 'Hair & beauty')])
    pt = lambda: [Table([('Supplier', 1.3), ('Total', 0.7), ('Deposit', 0.7), ('Paid on', 0.7), ('Next payment', 0.8), ('Due', 0.6), ('Balance', 0.7), ('✓', 0.5)], rows=0, rowh='0.46in', check_cols={7}, data=[[''] * 8 for _ in range(17)])]
    tp('Payment and deposit tracker', pt(), 'Payments', more=[(f'Payment and deposit tracker ({k})', pt()) for k in (2, 3)])
    d.divider('Guests', 'Invitations, RSVPs, dietary needs and seating.', photo='wd5')
    gl = lambda: [Table([('#', 0.35), ('Name(s)', 1.7), ('Side', 0.55), ('Adults', 0.5), ('Children', 0.55), ('Address / email', 1.65), ('Phone', 0.7)], rows=0, rowh='0.38in',
                        data=[[''] * 7 for _ in range(22)])]
    tp('Guest list manager', gl(), 'Guests', more=[(f'Guest list manager ({k})', gl()) for k in range(2, 9)])
    rs = lambda: [Table([('Name(s)', 1.8), ('Invited', 0.55), ('Attending', 0.65), ('Declined', 0.6), ('Number', 0.55), ('Meal', 0.8), ('Date replied', 1.05)], rows=0, rowh='0.38in', check_cols={2, 3},
                        data=[[''] * 7 for _ in range(22)])]
    tp('RSVP tracker', rs(), 'RSVP', more=[(f'RSVP tracker ({k})', rs()) for k in range(2, 6)])
    dr = lambda: [Prose('Record dietary needs and allergies exactly as guests describe them, and share the list with your caterer.'),
                  Table([('Guest', 1.6), ('Requirement', 1.3), ('Allergy? (severity)', 1.2), ('Table', 0.5), ('Caterer told', 0.7), ('Notes', 0.7)], rows=0, rowh='0.44in', check_cols={4}, data=[[''] * 6 for _ in range(18)])]
    tp('Guest dietary requirements', dr(), 'Dietary', more=[(f'Guest dietary requirements ({k})', dr()) for k in (2, 3)])
    tp('Seating arrangement planner', seating_page(), 'Seating', more=[(f'Seating arrangement planner ({k})', seating_page()) for k in range(2, 7)])
    it = lambda: [Table([('Name(s)', 1.7), ('Save-the-date', 0.8), ('Invite sent', 0.8), ('Reply by', 0.7), ('Followed up', 0.8), ('Thank-you sent', 0.9)], rows=0, rowh='0.38in', check_cols={1, 2, 4, 5}, data=[[''] * 6 for _ in range(22)])]
    tp('Invitation tracking', it(), 'Invitations', more=[(f'Invitation tracking ({k})', it()) for k in (2, 3)])
    d.divider('The Details', 'Décor, photos, music, outfits, travel and stays.', photo='wd7')
    dc = lambda: [Fields(['Area (ceremony, reception, entrance…)', 'Colours / theme'], cols=2),
                  Table([('Item', 1.6), ('Description', 1.6), ('Qty', 0.5), ('Source / supplier', 1.1), ('Cost', 0.6), ('Who sets up', 0.6)], rows=0, rowh='0.42in', data=[[''] * 6 for _ in range(12)]),
                  Cols([Box('Inspiration notes', [Lines(4)])], [Box('Sketch / layout', [Lines(4)])])]
    tp('Decoration planning sheet', dc(), 'Décor', more=[(f'Decoration planning sheet ({k})', dc()) for k in (2, 3, 4)])
    SHOTS = {'Getting ready': ['Dress / outfit details', 'Rings & accessories', 'Hair & make-up', 'Partner A with family', 'Partner B with family', 'Wedding party getting ready'],
             'Ceremony': ['Venue before guests arrive', 'Entrance / walk down the aisle', 'Exchange of vows', 'Ring exchange', 'First kiss', 'Signing', 'Exit / confetti'],
             'Portraits': ['Couple portraits', 'Wedding party', 'Immediate families', 'Grandparents', 'Extended family', 'Friends groups'],
             'Reception': ['Room & table details', 'Cake', 'Entrance', 'Speeches', 'First dance', 'Cake cutting', 'Guests dancing', 'Send-off']}
    tp('Photography shot list', [Cols([Checklist(SHOTS['Getting ready'], title='Getting ready', compact=True), Checklist(SHOTS['Ceremony'], title='Ceremony', compact=True)],
                                      [Checklist(SHOTS['Portraits'], title='Portraits', compact=True), Checklist(SHOTS['Reception'], title='Reception', compact=True)]),
                                 Fields(['Photographer', 'Contact on the day'], cols=2)], 'Photography',
       more=[('Photography shot list (2)', [Prose('Family and group photos: list each group and who to gather. Give this page to a helper who knows the families.'),
                                            Table([('#', 0.35), ('Group', 2.4), ('Names', 2.6), ('✓', 0.65)], rows=0, rowh='0.46in', check_cols={3}, data=[[str(i), '', '', ''] for i in range(1, 17)])])])
    tp('Music and entertainment planning', [
        Fields(['Musician / band / DJ', 'Contact', 'Arrival time', 'Sound check'], cols=2),
        Table([('Moment', 1.8), ('Song / piece', 2.2), ('Artist', 1.2), ('Notes', 0.8)], rows=0, rowh='0.44in', first_col_bold=True,
              data=[[m, '', '', ''] for m in ['Guests arriving', 'Processional', 'Signing', 'Recessional', 'Drinks reception', 'Grand entrance', 'First dance', 'Parent dance(s)', 'Cake cutting', 'Last song']]),
        Cols([Box('Must-play', [Lines(4)])], [Box('Do-not-play', [Lines(4)])]),
    ], 'Music')
    tp('Outfit and accessories checklist', [
        Cols([Checklist(['Dress / suit', 'Alterations booked', 'Shoes', 'Veil / headpiece / tie', 'Jewellery / cufflinks', 'Underwear & shapewear', 'Something old, new, borrowed, blue'], title='Partner A', compact=True)],
             [Checklist(['Dress / suit', 'Alterations booked', 'Shoes', 'Veil / headpiece / tie', 'Jewellery / cufflinks', 'Underwear & shapewear', 'Pocket square / buttonhole'], title='Partner B', compact=True)]),
        Table([('Fitting / appointment', 2.0), ('Date', 0.9), ('Time', 0.8), ('Where', 1.5), ('✓', 0.8)], rows=8, rowh='0.4in', check_cols={4}, title='Fittings & appointments'),
        Table([('Person', 1.6), ('Outfit', 2.0), ('Ordered', 0.8), ('Fitted', 0.8), ('Collected', 0.8)], rows=5, rowh='0.38in', check_cols={2, 3, 4}, title='Wedding party outfits'),
    ], 'Outfits')
    tp('Transportation planning', [
        Table([('Journey', 1.6), ('Who', 1.2), ('Vehicle / provider', 1.2), ('Pick-up time & place', 1.3), ('Cost', 0.7)], rows=0, rowh='0.64in', first_col_bold=True,
              data=[[j, '', '', '', ''] for j in ['To the ceremony (Partner A)', 'To the ceremony (Partner B)', 'Wedding party', 'Ceremony → reception', 'Guest shuttle', 'Guests home', 'Couple departure', '', '']]),
        Fields(['Provider contact', 'Driver phone on the day'], cols=2),
    ], 'Transport')
    tp('Accommodation planning', [
        Table([('Hotel / property', 1.6), ('Distance', 0.7), ('Room block / code', 1.0), ('Rate', 0.6), ('Release date', 0.8), ('Contact', 1.3)], rows=4, rowh='0.48in', title='Guest accommodation options'),
        Table([('Guest(s)', 1.8), ('Where staying', 1.6), ('Nights', 0.6), ('Booked', 0.6), ('Notes', 1.4)], rows=12, rowh='0.38in', check_cols={3}, title='Who is staying where'),
    ], 'Accommodation')
    d.divider('The Day', 'Timelines, roles and the final countdown.', photo='wd3')
    tl = lambda name, rows: [Fields(['Location', 'Start time', 'Coordinator on the day', 'Phone'], cols=2),
                             Table([('Time', 0.7), ('What happens', 2.4), ('Who', 1.3), ('Notes', 1.6)], rows=0, rowh='0.5in', data=[['', r, '', ''] for r in rows])]
    tp('Ceremony timeline', tl('c', ['Suppliers arrive / set-up', 'Wedding party arrives', 'Guests arrive / ushers seat guests', 'Music begins', 'Processional', 'Welcome', 'Readings', 'Vows', 'Ring exchange', 'Declaration', 'Signing', 'Recessional', 'Photos', '', '']), 'Ceremony')
    tp('Reception timeline', tl('r', ['Drinks reception', 'Guests seated', 'Couple\'s entrance', 'Welcome speech', 'Meal service — starter', 'Main course', 'Dessert', 'Speeches', 'Cake cutting', 'First dance', 'Dancing opens', 'Late food', 'Last song', 'Send-off', 'Venue clear']), 'Reception')
    ms = lambda: [Table([('Time', 0.7), ('Event', 1.8), ('Location', 1.1), ('Partner A', 0.9), ('Partner B', 0.9), ('Suppliers / helpers', 0.6)], rows=0, rowh='0.4in',
                        data=[[t, '', '', '', '', ''] for t in ['07:00', '08:00', '09:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00', '18:00', '19:00', '20:00', '21:00', '22:00', '23:00', '00:00']])]
    tp('Wedding day master schedule', ms(), 'Schedule', more=[('Wedding day master schedule (2)', ms())])
    tp('Wedding party responsibility chart', [
        Table([('Name', 1.3), ('Role', 1.0), ('Responsibilities', 2.4), ('Phone', 1.0), ('Outfit ✓', 0.3)], rows=0, rowh='0.52in', data=[[''] * 5 for _ in range(10)]),
        Box('Jobs to assign', [Checklist(['Hold the rings', 'Guest book & cards box', 'Emergency kit', 'Pay suppliers on the day', 'Gather family for photos', 'Collect décor at the end', 'Look after gifts'], cols=2, compact=True)], tone='soft'),
    ], 'Roles')
    tp('Final week checklist', [
        Cols([Checklist(['Confirm final numbers with caterer & venue', 'Give seating plan to venue', 'Confirm times with every supplier', 'Final payments ready (labelled envelopes)', 'Share timeline with wedding party', 'Collect outfits'], title='7–4 days', compact=True),
              Checklist(['Pack overnight / honeymoon bags', 'Prepare place cards & table numbers', 'Rings ready', 'Vows & speeches printed'], title='3–2 days', compact=True)],
             [Checklist(['Deliver décor to venue', 'Rehearsal', 'Hand over emergency kit', 'Charge phones & cameras', 'Early night'], title='Day before', compact=True),
              Checklist(['Eat breakfast', 'Hand phone to someone trusted', 'Enjoy every moment'], title='Morning of', compact=True)]),
        Lines(4, 'Our own last-minute list', fill=True),
    ], 'Final week')
    tp('Wedding day emergency kit checklist', [
        Cols([Checklist(['Safety pins & sewing kit', 'Fashion tape', 'Stain remover', 'Spare buttons', 'Lint roller'], title='Outfit fixes', compact=True),
              Checklist(['Pain relief', 'Plasters / blister pads', 'Personal medication', 'Tissues', 'Hand sanitiser'], title='First aid', compact=True)],
             [Checklist(['Make-up for touch-ups', 'Hairpins & hairspray', 'Deodorant', 'Breath mints', 'Mirror & comb'], title='Beauty', compact=True),
              Checklist(['Phone charger', 'Supplier contacts & timeline', 'Pen, tape & scissors', 'Snacks & water', 'Umbrella'], title='Practical', compact=True)]),
        Lines(5, 'Other items for our kit', fill=True),
        Fields(['Kit keeper', 'Phone'], cols=2),
    ], 'Emergency kit')
    d.divider('Afterwards', 'Wrap up, say thank you and celebrate.', photo='wd6')
    tp('Post-wedding task list', [
        Checklist(['Return hired items', 'Pay any final supplier balances', 'Collect gifts & cards', 'Write thank-you notes', 'Leave reviews for suppliers', 'Clean & store outfit', 'Preserve bouquet (optional)', 'Order photo album / prints',
                   'Update name / documents (if applicable)', 'Update accounts & insurance', 'Final budget review'], title='After the wedding', cols=2, compact=True),
        Table([('Guest(s)', 1.8), ('Gift', 1.8), ('Thank-you sent', 1.0), ('Date', 1.4)], rows=0, rowh='0.38in', check_cols={2}, title='Gifts & thank-you notes', data=[[''] * 4 for _ in range(14)]),
    ], 'After', more=[('Thank-you note tracker', [Table([('Guest(s)', 1.8), ('Gift', 1.8), ('Thank-you sent', 1.0), ('Date', 1.4)], rows=0, rowh='0.38in', check_cols={2}, data=[[''] * 4 for _ in range(22)])])])
    d.divider('Bonus Planning Pages', 'Monthly planning, meetings, words and celebrations.', photo='wd4')
    mo = lambda: [Fields(['Month', 'Months to go', 'Budget spent this month', 'Focus'], cols=2),
                  Table([('To do', 3.2), ('Who', 0.9), ('Due', 0.9), ('✓', 1.0)], rows=0, rowh='0.4in', check_cols={3}, data=[[''] * 4 for _ in range(12)]),
                  Cols([Box('Appointments', [Lines(5)])], [Box('Notes & ideas', [Lines(5)])])]
    tp('Monthly planning page', mo(), 'Bonus', more=[(f'Monthly planning page ({k})', mo()) for k in range(2, 7)])
    mt = lambda: [Fields(['Supplier', 'Date & time', 'Location / call', 'Attending'], cols=2),
                  Table([('Topic', 1.6), ('Notes', 4.4)], rows=0, rowh='0.7in', first_col_bold=True, data=[[q, ''] for q in ['Questions to ask', 'What\'s included', 'Price & payment terms', 'Decisions made', 'Next steps', 'Follow-up date']]),
                  Box('Overall impression', [Lines(3)], tone='soft')]
    tp('Vendor meeting notes', mt(), 'Bonus', more=[(f'Vendor meeting notes ({k})', mt()) for k in (2, 3)])
    tp('Ceremony details worksheet', [
        Fields(['Officiant', 'Type of ceremony', 'Location', 'Start time'], cols=2),
        Table([('Element', 1.6), ('Details', 3.0), ('Who', 1.4)], rows=0, rowh='0.62in', first_col_bold=True,
              data=[[e, '', ''] for e in ['Processional order', 'Who gives / accompanies', 'Welcome', 'Reading 1', 'Reading 2', 'Vows (traditional / own)', 'Ring bearer', 'Signing witnesses', 'Special rituals', 'Recessional order']]),
    ], 'Bonus')
    tp('Vow writing page', [Prose('Jot down memories, promises and phrases, then shape them into your vows. Read them aloud to time them.'),
                            Cols([Box('Memories & moments', [Lines(5)])], [Box('Promises I want to make', [Lines(5)])]),
                            Lines(10, 'My vows — draft', fill=True)], 'Bonus')
    tp('Speeches and toasts planner', [
        Table([('Speaker', 1.4), ('Relationship', 1.1), ('Order', 0.6), ('Length (mins)', 0.8), ('Confirmed', 0.7), ('Notes', 1.4)], rows=0, rowh='0.5in', check_cols={4}, data=[[''] * 6 for _ in range(7)]),
        Fields(['Microphone / sound check', 'Who introduces speakers', 'Toast drinks ready by', 'Speeches start'], cols=2),
        Lines(5, 'Our thank-you speech notes', fill=True),
    ], 'Bonus')
    tp('Gift registry tracker', [
        Fields(['Registry / fund', 'Link or details', 'Shared with guests on'], cols=1),
        Table([('Item / fund', 1.8), ('From', 1.4), ('Received', 0.7), ('Thank-you sent', 0.9), ('Notes', 1.2)], rows=0, rowh='0.4in', check_cols={2, 3}, data=[[''] * 5 for _ in range(18)]),
    ], 'Bonus')
    tp('Pre-wedding events planner', [
        *[Box(e, [Fields(['Date', 'Location', 'Organiser', 'Budget'], cols=4), Table([('Guests / notes', 6.0)], rows=3, rowh='0.4in')]) for e in ['Pre-wedding party (hen / stag / joint)', 'Rehearsal & dinner', 'Day-after gathering']],
    ], 'Bonus')
    d.page('Notes', [Lines(fill=True)], kicker='Notes')
    d.page('Notes (2)', [Lines(fill=True)], kicker='Notes')
    return d


def card_html(c):
    if c['kind'] == 'n':
        return f'<div class="wc"><div class="wc-k">Table</div><div class="wc-n">{c["n"]}</div><div class="wc-r"></div></div>'
    if c['kind'] == 'p':
        return '<div class="wc"><div class="wc-k">Welcome</div><div class="wc-r"></div><div class="wc-l"></div><div class="wc-k" style="margin-top:8px;font-size:6pt">Table ____</div></div>'
    return '<div class="wc"><div class="wc-k">For the couple</div><div class="wc-h">Wishes &amp; advice</div><div class="wc-r"></div><div class="wc-ls">' + '<i></i>' * 6 + '</div><div class="wc-k" style="font-size:6pt;margin-top:6px">With love from ____________</div></div>'


def cards_doc():
    d = Doc(P.info, 'Printable Wedding Cards', T, short='Wedding Cards')
    d.cover('Printable Wedding *Cards*', 'Table numbers 1–24, place cards and wishes & advice cards.', photo='wd2', style='frame', kicker='The Complete Wedding Planning System')
    d.page('Printing your cards', [
        Steps([('Paper', 'Print at 100% (actual size) on matte card stock, 250–300 gsm, in white or ivory.'), ('Table numbers', 'Four per page — cut along the outer border and fold or place in a stand.'),
               ('Place cards', 'Eight per page — write names by hand or use the editable Word version.'), ('Wishes & advice cards', 'Four per page — leave at each table with pens and collect in a box.'),
               ('Test first', 'Print one page on plain paper to check size and colour before using card stock.')]),
        Callout('Need more? Print the pages again — every card is undated and unnamed so they work for any wedding.', 'Tip'),
    ], kicker='Cards')
    d.cards([dict(kind='n', n=i, docx=(lambda i=i: (lambda w: w.heading(f'Table {i}', 2)))()) for i in range(1, 25)], card_html, per=4)
    for _ in range(2):
        d.cards([dict(kind='p', docx=lambda w: w.para('Name: ____________________   Table ____')) for _ in range(8)], card_html, per=8)
    for _ in range(2):
        d.cards([dict(kind='w', docx=lambda w: (w.heading('Wishes & advice for the couple', 3), [w.para('_' * 60) for _ in range(4)])) for _ in range(4)], card_html, per=4)
    return d


# ---------------- spreadsheet ----------------
TODAY = dt.date.today()
WD = TODAY + dt.timedelta(days=150)
D = lambda n: TODAY + dt.timedelta(days=n)
RSVP = ['Pending', 'Attending', 'Declined']
DIET = ['None', 'Vegetarian', 'Vegan', 'Gluten-free', 'Dairy-free', 'Nut allergy', 'Halal', 'Kosher', 'Other']
GUESTS = [('Eleanor & Hugh Marsh', 'Partner A', 'Family', 2, 0, D(-20), 'Attending', 2, 0, 'None', None, 1),
          ('Priya Shah', 'Partner B', 'Friends', 1, 0, D(-20), 'Attending', 1, 0, 'Vegetarian', None, 3),
          ('The Okafor family', 'Partner B', 'Family', 2, 2, D(-20), 'Attending', 2, 1, 'Nut allergy', 'Child: tree nuts (severe)', 2),
          ('Tom Ellery', 'Partner A', 'Work', 1, 0, D(-20), 'Declined', 0, 0, None, None, None),
          ('Grace & Liam Doyle', 'Both', 'Friends', 2, 0, D(-20), 'Pending', 0, 0, None, None, None),
          ('Margaret Hale', 'Partner A', 'Family', 1, 0, D(-20), 'Attending', 1, 0, 'Gluten-free', 'Coeliac', 1),
          ('Sofia Romano', 'Partner B', 'Friends', 1, 0, D(-20), 'Pending', 0, 0, None, None, None),
          ('Daniel & Mei Chen', 'Both', 'Friends', 2, 1, D(-20), 'Attending', 2, 1, 'Vegan', 'Mei only', 3)]
VEND = [('Willowbrook Barn', 'Venue', 'Events team', 6500, 2000, D(-60), 4500, D(20), 'Booked'),
        ('Harvest Table Catering', 'Catering', 'Ana', 5200, 1000, D(-40), 4200, D(-3), 'Booked'),
        ('Lumen Photography', 'Photography & video', 'Josh', 2400, 600, D(-30), 1800, D(5), 'Booked'),
        ('Petal & Stem', 'Flowers & decor', 'Ruth', 1500, 0, None, 1500, D(60), 'Quote received'),
        ('The Groove Set', 'Music & entertainment', 'Marcus', 1200, 300, D(-10), 900, D(140), 'Booked'),
        ('Sweet Layers', 'Cake & desserts', 'Bea', 450, 450, D(-5), 0, None, 'Paid in full')]
EST = [7000, 5500, 2500, 2500, 1800, 1300, 500, 500, 1200, 600, 400, 300, 0, 400, 500]
TASKS = [('Send invitations', 'Guests', D(-2), 'Both', 'Done'), ('Book florist', 'Suppliers', D(-1), 'Partner B', 'In progress'), ('Order wedding rings', 'Attire', D(3), 'Both', 'Not started'),
         ('Book hair & make-up trial', 'Attire', D(10), 'Partner A', 'Not started'), ('Choose readings', 'Ceremony', D(30), 'Both', 'Not started'), ('Confirm final numbers', 'Guests', D(136), 'Partner A', 'Not started')]
TIMELINE = [('13:30', 'Guests arrive', 'Garden lawn', 'Ushers'), ('14:00', 'Ceremony', 'Garden lawn', 'Officiant'), ('14:45', 'Drinks reception & photos', 'Courtyard', 'Photographer'),
            ('16:30', 'Wedding breakfast', 'Barn', 'Caterer'), ('18:30', 'Speeches', 'Barn', 'Best friend'), ('19:30', 'Cake & first dance', 'Barn', 'Band')]


def spreadsheet(sample, path, charts=True):
    x = XL(accent='#6F8570', soft='#F3F0E8', ink='#34312C', accent2='#B4945F')
    x.instructions('Wedding Planner Spreadsheet', 'Guests and RSVPs, budget, vendor payment balances, task deadlines and the wedding-day timeline — with an automatic dashboard.', [
        ('Set up', ['1. Settings — names, wedding date, total budget and guest limit. Budget estimates per category go in the Budget tab.']),
        ('Guests', ['2. Guests — one row per invitation (household). Enter adults and children invited, RSVP status and how many are attending, dietary needs and table.']),
        ('Money', ['3. Vendors — contract total, amounts paid, next payment date. Balance and payment flags are automatic.', '4. Budget — estimate per category; contracted, paid and remaining come from Vendors.']),
        ('Plan', ['5. Tasks — due date and status; OVERDUE / DUE SOON flags are automatic.', '6. Timeline — the wedding-day running order.']),
        ('Compatibility', ['Excel 2016+ / Microsoft 365; formula-tested in LibreOffice Calc. A Google Sheets–ready copy (no charts) is included. Functions: SUMIFS, COUNTIFS, SUMPRODUCT, INDEX, SMALL, IFERROR, TODAY. Not tested inside Google Sheets itself — check results after importing.',
                           'Amounts carry no currency symbol, so any currency works. Sample names and suppliers are fictional.'])])
    S = x.sheet('Settings', 'Wedding Settings', 'Edit the yellow cells.', widths=[30, 22])
    for i, (lab, v) in enumerate([('Partner A', 'Alex' if sample else None), ('Partner B', 'Jamie' if sample else None), ('Wedding date', WD if sample else None), ('Total budget', 30000 if sample else None),
                                  ('Guest limit (people)', 120 if sample else None), ('Days before due to flag "DUE SOON"', 14)]):
        S.cell(row=5 + i, column=1, value=lab).font = Font(bold=True); S.cell(row=5 + i, column=2, value=v)
    x.grid(S, 5, 10, 1, 2, inputs={2}, fmt={2: 'General'}); S['B7'].number_format = 'dd mmm yyyy'; S['B8'].number_format = '#,##0'
    G = x.sheet('Guests', 'Guest List & RSVPs', 'One row per invitation. Attending total counts only when RSVP = Attending.', widths=[28, 12, 11, 8, 9, 12, 11, 9, 10, 13, 24, 7, 10])
    x.headers(G, 4, ['Name(s)', 'Side', 'Group', 'Adults', 'Children', 'Invite sent', 'RSVP', 'Adults att.', 'Children att.', 'Dietary', 'Dietary notes', 'Table', 'Total att.'])
    if sample:
        for i, g in enumerate(GUESTS):
            x.put(G, 5 + i, 1, [list(g)])
    NG = 600
    for r in range(5, 5 + NG):
        G[f'M{r}'] = f'=IF(OR(A{r}="",G{r}<>"Attending"),0,N(H{r})+N(I{r}))'
    x.grid(G, 5, 4 + NG, 1, 13, inputs=set(range(1, 13)), fmt={6: 'dd mmm yyyy'})
    x.dv_list(G, f'B5:B{4+NG}', ['Partner A', 'Partner B', 'Both']); x.dv_list(G, f'C5:C{4+NG}', ['Family', 'Friends', 'Work', 'Other']); x.dv_list(G, f'G5:G{4+NG}', RSVP)
    x.dv_list(G, f'J5:J{4+NG}', DIET); x.dv_num(G, f'D5:E{4+NG}', 0, 20); x.dv_num(G, f'H5:I{4+NG}', 0, 20); x.dv_date(G, f'F5:F{4+NG}')
    for s, bg, fg in (('Attending', 'E6EFE4', '42613F'), ('Declined', 'EEEEEE', '777777'), ('Pending', 'FFF4DC', '8A6A1E')):
        x.cf(G, f'G5:G{4+NG}', f'G5="{s}"', bg, fg, bold=True)
    G.freeze_panes = 'B5'; G.auto_filter.ref = f'A4:M{4+NG}'
    V = x.sheet('Vendors', 'Vendors & Payments', 'Balance = contract total − paid. Flags show payments due soon or overdue.', widths=[26, 22, 16, 12, 12, 13, 12, 13, 16, 14])
    x.headers(V, 4, ['Vendor', 'Category', 'Contact', 'Contract total', 'Paid to date', 'Last paid', 'Balance', 'Next due', 'Status', 'Flag'])
    if sample:
        for i, v in enumerate(VEND):
            x.put(V, 5 + i, 1, [[v[0], v[1], v[2], v[3], v[4], v[5], None, v[7], v[8]]])
    NV = 100
    for r in range(5, 5 + NV):
        V[f'G{r}'] = f'=IF(A{r}="","",MAX(0,N(D{r})-N(E{r})))'
        V[f'J{r}'] = f'=IF(OR(A{r}="",N(G{r})=0),"",IF(H{r}="","",IF(H{r}<TODAY(),"OVERDUE",IF(H{r}-TODAY()<=Settings!$B$10,"DUE SOON",""))))'
    x.grid(V, 5, 4 + NV, 1, 10, inputs={1, 2, 3, 4, 5, 6, 8, 9}, fmt={4: '#,##0.00', 5: '#,##0.00', 6: 'dd mmm yyyy', 7: '#,##0.00', 8: 'dd mmm yyyy'})
    x.dv_list(V, f'B5:B{4+NV}', formula='Budget!$A$5:$A$19'); x.dv_list(V, f'I5:I{4+NV}', ['Researching', 'Quote received', 'Booked', 'Paid in full', 'Cancelled']); x.dv_date(V, f'F5:F{4+NV}'); x.dv_date(V, f'H5:H{4+NV}')
    x.cf(V, f'J5:J{4+NV}', 'J5="OVERDUE"', 'FDE2E1', 'B42318', bold=True); x.cf(V, f'J5:J{4+NV}', 'J5="DUE SOON"', 'FFF1D6', '9A6A10', bold=True)
    V.freeze_panes = 'B5'
    Bu = x.sheet('Budget', 'Budget', 'Edit category names and estimates. Contracted and paid come from the Vendors tab.', widths=[26, 13, 13, 13, 13, 13, 11])
    x.headers(Bu, 4, ['Category', 'Estimate', 'Contracted', 'Paid', 'Still to pay', 'Est. − contracted', '% of budget'])
    VC = lambda c: f'Vendors!${c}$5:${c}${4+NV}'
    for i, c in enumerate(CATS):
        r = 5 + i
        Bu[f'A{r}'] = c; Bu[f'B{r}'] = EST[i] if sample else None
        Bu[f'C{r}'] = f'=SUMIFS({VC("D")},{VC("B")},A{r},{VC("I")},"<>Cancelled")'
        Bu[f'D{r}'] = f'=SUMIFS({VC("E")},{VC("B")},A{r})'
        Bu[f'E{r}'] = f'=MAX(0,C{r}-D{r})'
        Bu[f'F{r}'] = f'=N(B{r})-C{r}'
        Bu[f'G{r}'] = f'=IF(N(Settings!$B$8)=0,"",N(B{r})/Settings!$B$8)'
    Bu['A20'] = 'TOTAL'
    for c in 'BCDEF':
        Bu[f'{c}20'] = f'=SUM({c}5:{c}19)'
    Bu['G20'] = '=IF(N(Settings!$B$8)=0,"",B20/Settings!$B$8)'
    x.grid(Bu, 5, 20, 1, 7, inputs={1, 2}, fmt={2: '#,##0', 3: '#,##0', 4: '#,##0', 5: '#,##0', 6: '#,##0', 7: '0%'})
    for c in 'ABCDEFG':
        Bu[f'{c}20'].font = Font(bold=True)
    x.cf(Bu, 'F5:F19', 'F5<0', 'FDE2E1', 'B42318', bold=True)
    if charts:
        x.chart(Bu, 'bar', 'I4', Reference(Bu, min_col=2, max_col=3, min_row=4, max_row=19), Reference(Bu, min_col=1, min_row=5, max_row=19), 'Estimate vs contracted', w=16, hgt=10)
    Tk = x.sheet('Tasks', 'Tasks & Deadlines', 'Status: Not started · In progress · Done.', widths=[34, 14, 13, 13, 14, 10, 13])
    x.headers(Tk, 4, ['Task', 'Area', 'Due', 'Owner', 'Status', 'Days left', 'Flag'])
    if sample:
        for i, t in enumerate(TASKS):
            x.put(Tk, 5 + i, 1, [list(t)])
    NT = 400
    for r in range(5, 5 + NT):
        Tk[f'F{r}'] = f'=IF(OR(A{r}="",C{r}="",E{r}="Done"),"",C{r}-TODAY())'
        Tk[f'G{r}'] = f'=IF(A{r}="","",IF(E{r}="Done","DONE",IF(C{r}="","",IF(C{r}<TODAY(),"OVERDUE",IF(C{r}-TODAY()<=Settings!$B$10,"DUE SOON","")))))'
    x.grid(Tk, 5, 4 + NT, 1, 7, inputs={1, 2, 3, 4, 5}, fmt={3: 'dd mmm yyyy'})
    x.dv_list(Tk, f'E5:E{4+NT}', ['Not started', 'In progress', 'Done']); x.dv_date(Tk, f'C5:C{4+NT}')
    x.dv_list(Tk, f'B5:B{4+NT}', ['Budget', 'Venue', 'Suppliers', 'Guests', 'Attire', 'Ceremony', 'Reception', 'Décor', 'Admin', 'Other'])
    x.cf(Tk, f'G5:G{4+NT}', 'G5="OVERDUE"', 'FDE2E1', 'B42318', bold=True); x.cf(Tk, f'G5:G{4+NT}', 'G5="DUE SOON"', 'FFF1D6', '9A6A10', bold=True); x.cf(Tk, f'A5:G{4+NT}', '$G5="DONE"', 'E6EFE4', '42613F')
    Tk.freeze_panes = 'A5'
    Tl = x.sheet('Timeline', 'Wedding Day Timeline', 'Running order for the day. Share with suppliers and the wedding party.', widths=[10, 34, 20, 20, 30])
    x.headers(Tl, 4, ['Time', 'Event', 'Location', 'Lead', 'Notes'])
    if sample:
        for i, t in enumerate(TIMELINE):
            x.put(Tl, 5 + i, 1, [list(t)])
    x.grid(Tl, 5, 44, 1, 5, inputs={1, 2, 3, 4, 5})
    Db = x.sheet('Dashboard', 'Wedding Dashboard', None, widths=[28, 13, 4, 26, 13, 4, 26, 13])
    GC = lambda c: f'Guests!${c}$5:${c}${4+NG}'
    x.kpi(Db, 4, 1, 'DAYS TO GO', '=IF(Settings!B7="",0,MAX(0,Settings!B7-TODAY()))', '0')
    x.kpi(Db, 4, 4, 'PEOPLE INVITED', f'=SUM({GC("D")})+SUM({GC("E")})', '0')
    x.kpi(Db, 4, 7, 'PEOPLE ATTENDING', f'=SUM({GC("M")})', '0')
    x.kpi(Db, 7, 1, 'INVITATIONS PENDING', f'=COUNTIF({GC("G")},"Pending")', '0')
    x.kpi(Db, 7, 4, 'INVITATIONS DECLINED', f'=COUNTIF({GC("G")},"Declined")', '0')
    x.kpi(Db, 7, 7, 'SPACES LEFT (LIMIT)', '=IF(N(Settings!B9)=0,0,Settings!B9-G5)', '0')
    x.kpi(Db, 10, 1, 'TOTAL BUDGET', '=N(Settings!B8)', '#,##0')
    x.kpi(Db, 10, 4, 'CONTRACTED', '=Budget!C20', '#,##0')
    x.kpi(Db, 10, 7, 'PAID SO FAR', '=Budget!D20', '#,##0')
    x.kpi(Db, 13, 1, 'VENDOR BALANCES DUE', '=Budget!E20', '#,##0')
    x.kpi(Db, 13, 4, 'BUDGET REMAINING', '=A11-D11', '#,##0')
    x.kpi(Db, 13, 7, 'TASKS OVERDUE', f'=COUNTIF(Tasks!$G$5:$G${4+NT},"OVERDUE")', '0')
    x.section(Db, 'A17', 'Attending by side')
    x.headers(Db, 18, ['Side', 'People'], fill='6F8570')
    for i, s in enumerate(['Partner A', 'Partner B', 'Both']):
        Db[f'A{19+i}'] = s; Db[f'B{19+i}'] = f'=SUMIFS({GC("M")},{GC("B")},A{19+i})'
    Db['A22'] = 'Adults'; Db['B22'] = f'=SUMIFS({GC("H")},{GC("G")},"Attending")'
    Db['A23'] = 'Children'; Db['B23'] = f'=SUMIFS({GC("I")},{GC("G")},"Attending")'
    x.grid(Db, 19, 23, 1, 2)
    x.section(Db, 'D17', 'Dietary needs (attending invitations)')
    x.headers(Db, 18, ['Requirement', 'Invitations'], col=4, fill='B4945F')
    for i, dname in enumerate(DIET[1:]):
        Db[f'D{19+i}'] = dname; Db[f'E{19+i}'] = f'=COUNTIFS({GC("J")},D{19+i},{GC("G")},"Attending")'
    x.grid(Db, 19, 26, 4, 5)
    x.section(Db, 'A28', 'Next vendor payments')
    x.headers(Db, 29, ['Vendor', 'Due', '', 'Balance'], fill='34312C')
    for r in range(5, 5 + NV):
        V[f'Z{r}'] = f'=IF(OR(H{r}="",N(G{r})=0),"",H{r}+ROW()/100000)'
    V.column_dimensions['Z'].hidden = True
    for i in range(4):
        r = 30 + i
        Db[f'Z{r}'] = f'=IFERROR(SMALL(Vendors!$Z$5:$Z${4+NV},{i + 1}),"")'
        Db[f'Y{r}'] = f'=IF(Z{r}="","",ROUND((Z{r}-INT(Z{r}))*100000,0))'
        Db[f'A{r}'] = f'=IF(Y{r}="","",INDEX(Vendors!$A:$A,Y{r}))'; Db[f'B{r}'] = f'=IF(Y{r}="","",INDEX(Vendors!$H:$H,Y{r}))'; Db[f'D{r}'] = f'=IF(Y{r}="","",INDEX(Vendors!$G:$G,Y{r}))'
    x.grid(Db, 30, 33, 1, 4, fmt={2: 'dd mmm yyyy', 4: '#,##0'})
    x.section(Db, 'G17', 'Next tasks')
    x.headers(Db, 18, ['Task', 'Due'], col=7, fill='34312C')
    for r in range(5, 5 + NT):
        Tk[f'Z{r}'] = f'=IF(OR(A{r}="",C{r}="",E{r}="Done"),"",C{r}+ROW()/100000)'
    Tk.column_dimensions['Z'].hidden = True
    for i in range(5):
        r = 19 + i
        Db[f'X{r}'] = f'=IFERROR(SMALL(Tasks!$Z$5:$Z${4+NT},{i + 1}),"")'
        Db[f'W{r}'] = f'=IF(X{r}="","",ROUND((X{r}-INT(X{r}))*100000,0))'
        Db[f'G{r}'] = f'=IF(W{r}="","",INDEX(Tasks!$A:$A,W{r}))'; Db[f'H{r}'] = f'=IF(W{r}="","",INDEX(Tasks!$C:$C,W{r}))'
    x.grid(Db, 19, 23, 7, 8, fmt={8: 'dd mmm yyyy'})
    for c in 'WXYZ':
        Db.column_dimensions[c].hidden = True
    if charts:
        x.chart(Db, 'pie', 'J4', Reference(Db, min_col=2, min_row=18, max_row=21), Reference(Db, min_col=1, min_row=19, max_row=21), 'Attending by side', w=12, hgt=7.5)
    x.wb.move_sheet('Dashboard', offset=-(len(x.wb.sheetnames) - 2))
    x.save(path)


SALES = dict(
    name='The Complete Wedding Planning System', price='$14',
    tagline='An elegant, reusable wedding planner — 25 templates across 80+ pages, printable table numbers, place cards and wishes cards, plus a wedding spreadsheet for guests, RSVPs, budget, vendor payments, tasks and timeline.',
    cover_text='THE COMPLETE WEDDING PLANNING SYSTEM — 80+ page planner · Printable cards · Guest, budget & vendor spreadsheet',
    description="""Plan your wedding calmly, beautifully and in one place. **The Complete Wedding Planning System** keeps your vision, budget, suppliers, guests and the day itself organised.

**80+ page planner (25 core templates + 7 bonus):** wedding vision · budget planner · budget category breakdown · venue comparison · vendor contact directory · vendor comparison tracker · payment & deposit tracker · guest list manager · RSVP tracker · guest dietary requirements · seating arrangement planner · ceremony timeline · reception timeline · wedding day master schedule · decoration planning · photography shot list · music & entertainment · outfit & accessories checklist · invitation tracking · transportation planning · accommodation planning · wedding party responsibility chart · final week checklist · emergency kit checklist · post-wedding task list — plus bonus monthly planning pages, vendor meeting notes, ceremony details, vow writing, speeches planner, gift registry tracker, pre-wedding events, a planning countdown and a thank-you tracker.

**Printable cards:** table numbers 1–24, place cards and "wishes & advice" cards.

**Wedding spreadsheet:** guest counts (adults & children), RSVP status, dietary summary, budget vs contracted vs paid, vendor payment balances with due-date flags, task deadlines and the wedding-day timeline — with an automatic dashboard. Sample, blank and Google Sheets–ready versions.

Undated and reusable — and amounts carry no currency symbol, so it works anywhere.""",
    customer='Engaged couples (and the friends or family helping them) who want an elegant, complete and practical way to plan a wedding of any size.',
    benefits=['See the whole wedding plan in one place', 'Stay on budget with live totals', 'Never miss a supplier payment', 'Know exactly who is coming', 'Share dietary needs accurately with caterers', 'Plan seating with ease',
              'Give everyone a clear role and timeline', 'Remember every must-have photo', 'Arrive calm with the final-week checklist', 'Finish well with thank-you tracking'],
    included=['Wedding planner (PDF, Letter & A4 + fillable)', 'Printable wedding cards (PDF)', '32 templates as separate editable DOCX files', 'Wedding spreadsheet — sample, blank & Google Sheets–ready', 'Quick-Start Guide'],
    how=['Define your vision and budget.', 'Compare and book venue and suppliers.', 'Manage guests, RSVPs and seating.', 'Plan the details and the day\'s timeline.', 'Wrap up with post-wedding tasks.'],
    faq=[('Is it dated?', 'No — it is undated and works for any wedding date.'), ('Can we use it for a small or large wedding?', 'Yes — add as many guests, vendors and tasks as you need.'),
         ('Which currency does it use?', 'Any — amounts have no currency symbol.'), ('Does the spreadsheet work in Google Sheets?', 'A Google Sheets–ready copy (no charts) is included. Formulas were tested in LibreOffice Calc, not inside Google Sheets — check after importing.'),
         ('Can I edit the cards?', 'Place cards and wishes cards are blank to write on; table numbers are ready to print.')],
    alt_titles=['Wedding Planner Binder & Spreadsheet', 'Elegant Wedding Planning Kit', 'Wedding Organizer Printable', 'Wedding Budget & Guest List Planner', 'Complete Wedding Binder'],
    keywords=['wedding planner', 'wedding binder', 'wedding budget spreadsheet', 'guest list template', 'rsvp tracker', 'seating chart', 'wedding checklist', 'table numbers printable', 'wedding timeline', 'bride to be'],
    pins=['The wedding planner that has everything', 'Wedding budget: estimate vs actual', 'Guest list & RSVP tracker', 'Wedding day timeline template', 'Photography shot list for weddings', 'Final week wedding checklist',
          'Wedding emergency kit list', 'Printable table numbers 1–24', 'Seating plan made simple', 'Vendor payment tracker'],
    carousels=['12-month wedding countdown', 'What to pack in a wedding emergency kit', 'Never miss a vendor payment', 'Build your shot list', 'Inside the Wedding Planning System'],
    ads=['Binder flat lay: "Every detail, beautifully organised."', 'Dashboard: "Guests, budget and payments — automatic."', 'Table numbers: "Print, place, celebrate."', 'Seating planner: "Seating, solved."', 'Timeline: "A calm wedding day starts here."'],
    hooks=['Wedding planning in 20 apps?', 'Who has RSVP\'d?', 'Where did the budget go?', 'Calm, organised, beautiful.', 'Your wedding, in one place.'],
    upsells=['Travel Planning Command Center — for the honeymoon (Product 28)', 'Bundle: Life Events Collection'],
)


def build():
    P.setup()
    pl = planner()
    P.add_doc(pl, 'Wedding_Planner', 'Wedding planner (80+ pages, 25 templates)', docx=True, docx_desc='Full planner in one editable Word file', fillable=True)
    cd = cards_doc()
    P.add_doc(cd, 'Printable_Wedding_Cards', 'Table numbers, place cards and wishes cards', docx=True, docx_desc='Editable cards text', fillable=False)
    qs = quickstart(P, T, 'Congratulations! Start with your vision and budget, then let the spreadsheet keep the numbers.',
                    [('Vision & budget', 'Priorities and money.'), ('Suppliers', 'Compare, book, pay.'), ('Guests', 'List, RSVP, dietary, seating.'), ('Details', 'Décor, photos, music, outfits.'), ('The day', 'Timelines, roles, final week.')],
                    [('Wedding_Planner_*.pdf', 'Planner'), ('*_FILLABLE.pdf', 'Fill in on screen'), ('Printable_Wedding_Cards_*.pdf', 'Cards'), ('Templates_US_LETTER / A4', '32 editable DOCX'), ('Wedding_Planner_*.xlsx', 'Spreadsheet (sample, blank, Google Sheets)')],
                    sheet_steps=[('Settings', 'Names, date, budget.'), ('Guests', 'RSVPs & dietary.'), ('Vendors', 'Payments & balances.'), ('Budget', 'Estimate vs contracted.'), ('Tasks & Timeline', 'Deadlines & the day.')],
                    tips=['Agree priorities first', 'Keep a 5–10% contingency', 'Get every quote in writing', 'Chase RSVPs early', 'Delegate on the day'], photo='wd1')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    individual_docx(P, pl, 'Templates', 'tid', 'Template')
    blank, samp, gs = (P.path('SPREADSHEETS', f'Wedding_Planner_{t}.xlsx') for t in ('BLANK', 'SAMPLE', 'GOOGLE_SHEETS_READY'))
    spreadsheet(False, blank); spreadsheet(True, samp); spreadsheet(False, gs, charts=False)
    for f, dsc in [('BLANK', 'Wedding spreadsheet — blank'), ('SAMPLE', 'Wedding spreadsheet — sample data (fictional)'), ('GOOGLE_SHEETS_READY', 'Wedding spreadsheet — Google Sheets–ready copy (no charts)')]:
        P.add_file(f'SPREADSHEETS/Wedding_Planner_{f}.xlsx', dsc)
    invited = sum(g[3] + g[4] for g in GUESTS)
    att = sum(g[7] + g[8] for g in GUESTS if g[6] == 'Attending')
    contracted = sum(v[3] for v in VEND); paid = sum(v[4] for v in VEND); bal = sum(max(0, v[3] - v[4]) for v in VEND)
    over = [t for t in TASKS if t[4] != 'Done' and t[2] < TODAY]
    near = lambda v0, tol=1e-6: (lambda v: v is not None and not isinstance(v, str) and abs(float(v) - v0) < tol)
    pending_v = sorted([(v[7], v[0]) for v in VEND if v[7] and v[3] - v[4] > 0])
    open_t = sorted([(t[2], t[0]) for t in TASKS if t[4] != 'Done'])
    checks = [('Dashboard', 'A5', 150, 'Days to go'), ('Dashboard', 'D5', invited, f'Invited {invited}'), ('Dashboard', 'G5', att, f'Attending {att}'), ('Dashboard', 'A8', 2, 'Pending 2'), ('Dashboard', 'D8', 1, 'Declined 1'),
              ('Dashboard', 'G8', 120 - att, 'Spaces left'), ('Dashboard', 'D11', contracted, 'Contracted'), ('Dashboard', 'G11', paid, 'Paid'), ('Dashboard', 'A14', bal, 'Vendor balances'),
              ('Dashboard', 'D14', 30000 - contracted, 'Budget remaining'), ('Dashboard', 'G14', len(over), 'Tasks overdue'), ('Dashboard', 'B23', sum(g[8] for g in GUESTS if g[6] == 'Attending'), 'Children attending'),
              ('Dashboard', 'E23', 1, 'Nut allergy count'), ('Dashboard', 'A30', pending_v[0][1], 'First vendor payment'), ('Dashboard', 'G19', open_t[0][1], 'First open task'),
              ('Vendors', 'J6', 'OVERDUE', 'Catering overdue'), ('Vendors', 'J7', 'DUE SOON', 'Photography due soon'), ('Vendors', 'J10', lambda v: v in (None, ''), 'Paid in full: no flag'),
              ('Tasks', 'G5', 'DONE', 'Done flag'), ('Tasks', 'G6', 'OVERDUE', 'Overdue flag'), ('Tasks', 'G7', 'DUE SOON', 'Due soon flag'), ('Budget', 'C6', 5200, 'Catering contracted'),
              ('Budget', 'F5', 500, 'Venue est − contracted'), ('Guests', 'M7', 3, 'Okafor attending 3'), ('Guests', 'M8', 0, 'Declined = 0')]
    P.add_xlsx_test(test_xlsx(samp, checks))
    P.add_xlsx_test(test_xlsx(blank, [('Dashboard', 'G5', 0, 'Blank attending 0'), ('Dashboard', 'D11', 0, 'Blank contracted 0')]))
    P.add_xlsx_test(test_xlsx(gs, [('Dashboard', 'G5', 0, 'Google copy attending 0'), ('Budget', 'C20', 0, 'Google copy contracted 0')]))
    pg = pl.find
    pv = Previews(P, T, ['wd1', 'wd8', 'wd3'], P.path('PDF', 'Wedding_Planner_US_LETTER.pdf'),
                  [pg('Wedding vision worksheet'), pg('Seating arrangement planner'), pg('Budget category breakdown'), pg('Photography shot list'), pg('Venue comparison worksheet'), pg('RSVP tracker'),
                   pg('Wedding day master schedule'), pg('Final week checklist'), pg('Wedding day emergency kit checklist')],
                  ['80+ pages', '25 + 7 bonus templates', 'Printable cards', 'Wedding spreadsheet'],
                  ['Vision worksheet & countdown', 'Budget planner & category breakdown', 'Venue & vendor comparisons', 'Vendor directory & payment tracker', 'Guest list, RSVPs & invitations', 'Dietary requirements',
                   'Seating planner', 'Ceremony & reception timelines', 'Master schedule & party roles', 'Décor, photo shot list, music', 'Outfits, transport, accommodation', 'Final week & emergency kit', 'Table numbers, place & wishes cards'],
                  labels={pg('Wedding vision worksheet'): 'Vision', pg('Seating arrangement planner'): 'Seating', pg('Budget category breakdown'): 'Budget', pg('Photography shot list'): 'Shot list',
                          pg('Venue comparison worksheet'): 'Venues', pg('RSVP tracker'): 'RSVPs', pg('Wedding day master schedule'): 'Master schedule', pg('Final week checklist'): 'Final week',
                          pg('Wedding day emergency kit checklist'): 'Emergency kit', 'use_head': 'Every detail, beautifully organised', 'use_sub': 'Plan on paper, track numbers in the spreadsheet.',
                          'files': [('PDF', 'Planner — Letter & A4'), ('PDF', 'Printable wedding cards'), ('DOCX', '32 editable templates'), ('XLSX', 'Wedding spreadsheet + Google copy')]},
                  xlsx_mock=xlsx_html(recalc(samp), 'Guests', max_rows=9, max_cols=13, start_row=4, title='Wedding_Planner.xlsx — Guests', col_w=[160, 70, 62, 46, 52, 76, 70, 56, 60, 76, 120, 40, 56]),
                  xlsx_slides=[('Wedding dashboard', 'Guests, budget and payments at a glance', 'Days to go, RSVPs, dietary summary, vendor balances and the next payments and tasks.',
                                xlsx_html(recalc(samp), 'Dashboard', max_rows=30, max_cols=8, start_row=4, title='Wedding_Planner.xlsx — Dashboard', col_w=[210, 90, 20, 200, 90, 20, 200, 100])),
                               ('Printable cards', 'Table numbers, place cards & wishes cards', 'Print on card stock — undated and unnamed, ready for any wedding.',
                                pages_mock(P.path('PDF', 'Printable_Wedding_Cards_US_LETTER.pdf'), [3, 9, 11]))])
    pv.build()
    finish(P, 'An elegant, complete wedding planning system: an 80+ page planner with 25 templates (Letter & A4 + fillable), printable wedding cards, editable Word templates and a formula-tested wedding spreadsheet (sample, blank and Google Sheets–ready).',
           '1. Read the Quick-Start Guide.\n2. Print `PDF/Wedding_Planner_*.pdf` (or use the fillable PDF / Word templates).\n3. Track guests, budget and payments in `SPREADSHEETS/Wedding_Planner_BLANK.xlsx`.', SALES, compat=COMPAT)


def pages_mock(pdf, pages):
    import pymupdf as fitz, base64
    d = fitz.open(pdf); out = []
    for p in pages:
        pix = d[p - 1].get_pixmap(dpi=130)
        out.append(f'<img src="data:image/png;base64,{base64.b64encode(pix.tobytes("png")).decode()}" style="width:300px;box-shadow:0 10px 30px rgba(0,0,0,.18);border-radius:4px">')
    return '<div style="display:flex;gap:22px;justify-content:center">' + ''.join(out) + '</div>'


if __name__ == '__main__':
    build()
