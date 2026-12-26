from products.common import *
import re
import os

T = Theme(head='Playfair Display', body='Inter', paper='#FFFFFF', ink='#1A1D21', muted='#6B7078', accent='#1A1D21', accent2='#B08D57',
          soft='#F5F2EC', line='#E3DED4', header='left', cb='square', head_weight=600, radius='4px', head_track='-0.01em', body_size='9.5pt')
P = Product(16, '16_FREELANCER_CLIENT_ONBOARDING_KIT', 'The Professional Freelancer Client Onboarding Kit',
            '25 client-ready templates and 12 email scripts — from first inquiry to five-star offboarding.', T, '$15', 'Freelancers & Business')

CSS = '''.ph{background:#F3EBDD;color:#7A5A2A;border-radius:3px;padding:0 3px;font-weight:600}
.mail{border:1px solid var(--line);border-radius:8px;overflow:hidden;margin-bottom:10px;break-inside:avoid}.mail-h{background:var(--soft);padding:7px 12px;border-bottom:1px solid var(--line);display:flex;gap:10px;align-items:baseline}
.mail-k{font-size:7pt;letter-spacing:.15em;text-transform:uppercase;font-weight:700;color:var(--accent2);white-space:nowrap}.mail-s{font-weight:700;font-size:9.5pt}
.mail-b{padding:9px 12px;font-size:8.8pt;line-height:1.5;white-space:pre-line}.mail-n{padding:6px 12px;border-top:1px dashed var(--line);font-size:7.5pt;color:var(--muted);font-style:italic}
.brandbar{display:flex;justify-content:space-between;align-items:center;border:1px dashed #CDBF9F;border-radius:6px;padding:8px 12px;font-size:8pt;color:var(--muted)}.brandbar b{font-family:var(--head);font-size:12pt;color:var(--ink)}'''


def ph(s):
    return re.sub(r'\[([^\]]+)\]', lambda m: f'<span class="ph">[{esc(m.group(1))}]</span>', esc(s))


def mail(label, subject, body, note=None):
    html = (f'<div class="mail"><div class="mail-h"><span class="mail-k">{esc(label)}</span><span class="mail-s">Subject: {ph(subject)}</span></div><div class="mail-b">{ph(body)}</div>'
            + (f'<div class="mail-n">{esc(note)}</div>' if note else '') + '</div>')
    return Raw(html, docx_text=lambda w: (w.para(label, bold=True, color=w.accent), w.para('Subject: ' + subject, bold=True), [w.para(line) for line in body.split('\n')], w.para(note, italic=True) if note else None))


def brand():
    return Raw('<div class="brandbar"><b>[Your Business Name]</b><span>[your logo] · [email] · [website]</span></div>', docx_text=lambda w: w.para('[Your Business Name]  ·  [email]  ·  [website]', bold=True))


QS = lambda items: Table([('Question', 2.4), ('Answer', 3.6)], rows=0, rowh='0.52in', first_col_bold=True, data=[[q, ''] for q in items])

EMAILS = [
    ('Inquiry reply', 'Thanks for getting in touch, [Client First Name]', '''Hi [Client First Name],

Thank you for reaching out about [project type] — it sounds like a great project.

To make sure I can help, I'd love to learn a little more. Could you fill in my short discovery questionnaire? [link]. It takes about 10 minutes and helps me prepare properly for our call.

Once I have your answers, I'll suggest a few times for a 30-minute call. If it's easier, you can book directly here: [booking link].

Looking forward to hearing more,
[Your Name]
[Your Business Name]''', 'Send within one business day of an inquiry.'),
    ('Proposal follow-up', 'Your proposal for [Project Name]', '''Hi [Client First Name],

Thank you for a really useful call on [day]. As promised, I've attached the proposal for [Project Name]. It covers the scope, timeline, investment and next steps.

The proposal is valid until [date]. If everything looks right, simply [sign / reply "approved"] and I'll send the onboarding pack and first invoice.

Happy to jump on a quick call if you have any questions.

Best,
[Your Name]''', None),
    ('Welcome email — standard', 'Welcome aboard, [Client First Name]! Next steps for [Project Name]', '''Hi [Client First Name],

I'm delighted to be working with you on [Project Name]. Here's what happens next:

1. Onboarding form — please complete the client information and communication preference forms: [link]
2. Kickoff call — booked for [date and time] ([video link]). I'll send the agenda the day before.
3. Assets — please share [logos / brand files / access details] in this folder: [link] by [date].
4. Invoice — the deposit invoice is attached and due on [date]. Work begins once it is received.

My working hours are [days, hours, time zone], and I reply to emails within [timeframe].

Thank you for choosing [Your Business Name]. Let's make something great.
[Your Name]''', 'Send as soon as the contract is signed.'),
    ('Welcome email — short', 'You\'re booked in — welcome!', '''Hi [Client First Name],

Thanks for confirming! You're officially booked in for [service], starting [date].

Everything you need is in your welcome pack: [link]. The only thing I need from you before we start is [item] by [date].

Speak soon,
[Your Name]''', 'For smaller, quick-turnaround projects.'),
    ('Kickoff confirmation', 'Kickoff agenda for [Project Name] — [date]', '''Hi [Client First Name],

Looking forward to our kickoff on [date] at [time, time zone]. Here's the link: [video link].

Agenda (45 minutes):
• Introductions and roles
• Goals and what success looks like
• Scope, deliverables and timeline
• Communication and feedback process
• Next steps and open questions

If anyone else from your team should join, please forward this email to them.

See you then,
[Your Name]''', None),
    ('Weekly progress update', '[Project Name] — update for week of [date]', '''Hi [Client First Name],

Here's this week's update on [Project Name].

Completed: [item], [item]
In progress: [item] — on track for [date]
Coming next: [item]
Needed from you: [feedback / content / approval] by [date]

Overall status: On track.

Have a great weekend,
[Your Name]''', 'Same day each week builds trust.'),
    ('Feedback request', 'Ready for your feedback: [deliverable]', '''Hi [Client First Name],

The [deliverable] is ready for your review: [link].

To keep things on schedule, please send all feedback in one round by [date], using the feedback form: [link]. This is revision round [1] of [2] included in your project.

If you'd like to talk it through, I'm happy to set up a quick call.

Thanks,
[Your Name]''', None),
    ('Revision received', 'Thanks — revisions received for [deliverable]', '''Hi [Client First Name],

Thank you for the clear feedback. I've received your revision request and will have the updated [deliverable] back to you by [date].

Just to confirm, the changes are:
• [change 1]
• [change 2]
• [change 3]

If I've missed anything, let me know today and I'll include it.

Best,
[Your Name]''', None),
    ('Approval request', 'Final approval needed: [deliverable]', '''Hi [Client First Name],

The final version of [deliverable] is ready: [link].

If you're happy, please reply "Approved" or sign the approval form here: [link] by [date]. Once approved, I'll [prepare final files / move to the next phase].

Any changes after approval may be quoted separately, as outlined in our agreement.

Thanks so much,
[Your Name]''', None),
    ('Final delivery', 'Your final files for [Project Name] 🎉', '''Hi [Client First Name],

It's been a pleasure working on [Project Name] with you. Your final files are ready here: [link].

Included:
• [file / format]
• [file / format]
• [guide or handover document]

The final invoice is attached and due on [date]. Files remain available for download until [date] — please save a copy.

Thank you for trusting me with this project.
[Your Name]''', None),
    ('Testimonial request', 'A quick favour, [Client First Name]?', '''Hi [Client First Name],

Thank you again for a great project. If you were happy with the work, would you be willing to share a few words about your experience? It really helps other clients decide whether I'm the right fit.

You could answer any of these:
• What was the challenge before we worked together?
• What was the experience like?
• What has changed since?

You can simply reply to this email, or use this form: [link]. I'll always ask before publishing your name or business.

With thanks,
[Your Name]''', 'Send 1–2 weeks after delivery. Never write or edit a testimonial for a client without their explicit approval.'),
    ('Offboarding & stay in touch', 'Thank you — and what\'s next', '''Hi [Client First Name],

Now that [Project Name] is wrapped up, I've sent a short satisfaction survey: [link]. It takes three minutes and helps me improve.

A few reminders:
• Your files are at [link] until [date].
• Access you shared with me has been [removed / returned].
• If you need [support / updates] in future, just reply to this email.

I'll check in again in [timeframe] to see how [deliverable] is performing.

Warmly,
[Your Name]''', None),
]


def kit():
    d = Doc(P.info, 'Client Onboarding Templates', Theme(**{**T.__dict__, 'extra_css': CSS}), short='Client Onboarding Kit')
    d.cover('Client *Onboarding* Kit', '25 professional templates and 12 email scripts for freelancers, consultants, designers, developers and service providers.', photo='free6', style='split',
            kicker='The Professional Freelancer', badge='25 templates', note='Inquiry · Onboard · Deliver · Offboard')
    d.page('How to use this kit', [
        Lead('A smooth onboarding process makes you look established, sets clear expectations and prevents most project problems before they start. This kit covers the whole client journey.'),
        Table([('Stage', 1.1), ('Templates', 4.9)], rows=0, rowh='0.42in', first_col_bold=True,
              data=[['1. Inquiry', 'New client inquiry form · Client discovery questionnaire · Business information form'], ['2. Scoping', 'Project requirements questionnaire · Project brief · Client goals worksheet · Scope definition · Deliverables checklist · Timeline'],
                    ['3. Onboarding', 'Client onboarding checklist · Welcome emails · Kickoff agenda · Communication preference form · Client information sheet'], ['4. Delivery', 'Progress update · Meeting notes · Feedback form · Revision request · Client approval form'],
                    ['5. Offboarding', 'Handover checklist · Final delivery email · Testimonial request · Satisfaction survey · Offboarding checklist · Relationship review']]),
        Steps([('Brand it', 'Open the DOCX files, replace [Your Business Name], add your logo and change the fonts or colours if you like.'), ('Customise the placeholders', 'Everything in [square brackets] is for you to replace.'),
               ('Send or share', 'Export to PDF, paste into your form tool, or use the fillable PDF versions.'), ('Reuse', 'Save your branded versions as your own templates for every new client.')], cols=2),
        Callout('These templates are not legal documents. Use your own contract or terms of service for legal terms, and get local professional advice if you need it.', 'Important'),
    ], kicker='Start here')
    d.toc()
    n = [0]

    def tp(title, blocks, stage):
        n[0] += 1
        d.page(title, [brand()] + blocks, kicker=f'Template {n[0]:02d} · {stage}')
        d.pages[-1].tid = n[0]

    d.divider('Inquiry & Discovery', 'First impressions that qualify the right clients.', photo='free4')
    tp('New client inquiry form', [Prose('Thank you for your interest! Please share a few details and I will be in touch within [one business day].'),
                                   Fields(['Name', 'Business / organisation', 'Email', 'Phone', 'Website', 'How did you hear about me?'], cols=2),
                                   QS(['What do you need help with?', 'What is the main goal of the project?', 'Do you have a deadline?', 'What budget range do you have in mind?', 'Is there anything else I should know?']),
                                   Checklist(['I am happy to be contacted by email about this inquiry'], compact=True)], 'Inquiry')
    tp('Client discovery questionnaire', [Prose('This helps me understand your business and prepare for our call. There are no wrong answers — short notes are fine.'),
                                          QS(['Tell me about your business in a few sentences.', 'Who are your ideal customers?', 'What problem are you trying to solve with this project?', 'What have you tried already?', 'What would make this project a success for you?',
                                              'Who else is involved in decisions?', 'What is your ideal timeline?', 'Are there examples you like (and why)?', 'Anything you definitely do not want?'])], 'Inquiry')
    tp('Business information form', [Fields(['Legal business name', 'Trading name', 'Contact person', 'Role', 'Billing email', 'Phone', 'Address line 1', 'Address line 2', 'City / town', 'Postcode / ZIP', 'Country', 'Tax / VAT number (if needed for invoices)',
                                             'Purchase order required?', 'Accounts payable contact', 'Preferred payment method', 'Website'], cols=2),
                                     Box('Brand & access', [Fields(['Brand guidelines link', 'Logo files link', 'Shared folder link', 'Tools we use'], cols=2)]),
                                     Callout('Never send passwords by email. Use a password manager share or your platform\'s user invitation feature.', 'Security')], 'Inquiry')
    d.divider('Scoping & Planning', 'Clear scope, clear expectations.', photo='free2')
    tp('Project requirements questionnaire', [QS(['What exactly needs to be created or delivered?', 'Who will use it, and how?', 'Must-have features or elements', 'Nice-to-have features or elements', 'Technical requirements or platforms',
                                                  'Content: who provides it, and by when?', 'Accessibility or legal requirements', 'Integrations with other tools', 'Constraints (budget, brand, approvals)'])], 'Scoping')
    tp('Project brief template', [Fields(['Project name', 'Client', 'Prepared by', 'Date', 'Version'], cols=3),
                                  Table([('Section', 1.6), ('Details', 4.4)], rows=0, rowh='0.55in', first_col_bold=True,
                                        data=[[s, ''] for s in ['Background', 'Objectives', 'Target audience', 'Key message', 'Deliverables', 'Timeline & milestones', 'Budget / investment', 'Success measures', 'Stakeholders & approvals']])], 'Scoping')
    tp('Client goals worksheet', [Table([('Goal', 1.6), ('Why it matters', 1.6), ('How we will measure it', 1.6), ('Target / date', 1.0)], rows=6, rowh='0.62in'),
                                  Cols([Box('What success looks like in 3 months', [Lines(4)])], [Box('Biggest risks or worries', [Lines(4)])]),
                                  Callout('Agree goals together. Your role is to deliver the work agreed — results also depend on factors outside your control, so avoid promising specific outcomes.', 'Tip')], 'Scoping')
    tp('Scope definition worksheet', [Cols([Box('In scope', [Lines(9)])], [Box('Out of scope', [Lines(9)])]),
                                      Table([('Item', 2.2), ('Included', 0.9), ('Quantity / limit', 1.2), ('Notes', 1.7)], rows=0, rowh='0.36in', data=[['Revision rounds', '', '', ''], ['Meetings / calls', '', '', ''], ['Content writing', '', '', ''], ['Stock images / licences', '', '', ''], ['Training / handover', '', '', ''], ['Post-launch support', '', '', '']]),
                                      Lines(2, 'How changes to scope will be handled (change request process)', fill=True)], 'Scoping')
    tp('Project deliverables checklist', [Table([('Deliverable', 2.0), ('Format', 0.9), ('Due date', 0.8), ('Owner', 0.8), ('Status', 0.8), ('Approved', 0.6)], rows=16, fill=True, check_cols={5})], 'Scoping')
    tp('Project timeline template', [Fields(['Project start', 'Target launch / delivery'], cols=2),
                                     Table([('Phase / milestone', 1.8), ('Start', 0.7), ('End', 0.7), ('Owner', 0.8), ('Client input needed', 1.4), ('Done', 0.5)], rows=0, rowh='0.42in', check_cols={5},
                                           data=[['Kickoff', '', '', '', '', ''], ['Discovery / research', '', '', '', '', ''], ['First draft / concept', '', '', '', '', ''], ['Feedback round 1', '', '', '', '', ''], ['Revisions', '', '', '', '', ''], ['Feedback round 2', '', '', '', '', ''],
                                                 ['Final version', '', '', '', '', ''], ['Approval', '', '', '', '', ''], ['Delivery / launch', '', '', '', '', ''], ['Handover & support', '', '', '', '', '']]),
                                     Callout('Timelines depend on timely client feedback. Note any dates that will move if input is late.', 'Note')], 'Scoping')
    d.divider('Onboarding', 'Welcome, kickoff and working together.', photo='free7')
    tp('Client onboarding checklist', [Cols([Checklist(['Inquiry received & replied', 'Discovery questionnaire received', 'Discovery call held', 'Proposal sent', 'Proposal accepted', 'Contract / terms signed', 'Deposit invoice sent', 'Deposit received'], title='Before work starts')],
                                            [Checklist(['Welcome email sent', 'Client information sheet completed', 'Communication preferences agreed', 'Shared folder created', 'Access & assets received', 'Kickoff call booked', 'Kickoff agenda sent', 'Project added to my tracker'], title='Onboarding')]),
                                       Lines(4, 'Notes', fill=True)], 'Onboarding')
    tp('Welcome email templates', [mail(*EMAILS[2][:3], EMAILS[2][3]), mail(*EMAILS[3][:3], EMAILS[3][3])], 'Onboarding')
    tp('Project kickoff agenda', [Fields(['Project', 'Date & time', 'Location / link', 'Attendees'], cols=2),
                                  Table([('Time', 0.6), ('Topic', 2.0), ('Led by', 0.8), ('Notes', 2.6)], rows=0, rowh='0.55in',
                                        data=[['5 min', 'Introductions & roles', '', ''], ['10 min', 'Goals & what success looks like', '', ''], ['10 min', 'Scope, deliverables & what is out of scope', '', ''], ['5 min', 'Timeline & key dates', '', ''],
                                              ['5 min', 'Communication, feedback & approvals', '', ''], ['5 min', 'Assets & access needed', '', ''], ['5 min', 'Questions & next steps', '', '']]),
                                  Lines(3, 'Actions agreed (who / what / when)', fill=True)], 'Onboarding')
    tp('Communication preference form', [Table([('Preference', 2.2), ('Your choice', 3.8)], rows=0, rowh='0.5in', first_col_bold=True,
                                               data=[['Main point of contact', ''], ['Preferred channel (email, project tool, chat, phone)', ''], ['Best days & times to reach you', ''], ['Time zone', ''], ['How often would you like updates?', ''],
                                                     ['Preferred meeting length & tool', ''], ['Who gives final approval?', ''], ['Anything to avoid?', '']]),
                                         Box('My working hours & response times', [Fields(['Working days & hours', 'Email response time', 'Urgent issues', 'Out of office'], cols=2)], tone='soft')], 'Onboarding')
    tp('Client information sheet', [Fields(['Client / business', 'Main contact', 'Email', 'Phone', 'Billing contact', 'Time zone', 'Website', 'Social / other links'], cols=2),
                                    Table([('Project detail', 1.8), ('Information', 4.2)], rows=0, rowh='0.44in', first_col_bold=True,
                                          data=[[s, ''] for s in ['Project / service', 'Start date', 'Rate / fee & terms', 'Payment schedule', 'Shared folder', 'Tools & access granted', 'Key dates', 'Notes & preferences']])], 'Onboarding')
    d.divider('Delivery', 'Updates, feedback, revisions and approval.', photo='free1')
    tp('Project progress update template', [Fields(['Project', 'Update for (week / date)', 'Prepared by', 'Overall status (on track / at risk / delayed)'], cols=2),
                                            Table([('', 1.6), ('Details', 4.4)], rows=0, rowh='0.65in', first_col_bold=True, data=[['Completed', ''], ['In progress', ''], ['Coming next', ''], ['Needed from client', ''], ['Risks / blockers', ''], ['Hours / budget used', '']]),
                                            mail(*EMAILS[5][:3])], 'Delivery')
    tp('Project meeting notes', [Fields(['Meeting', 'Date', 'Attendees', 'Prepared by'], cols=2), Box('Agenda', [Lines(3)]), Box('Discussion & decisions', [Lines(7)]),
                                 Table([('Action', 3.0), ('Owner', 1.2), ('Due', 1.0), ('Done', 0.5)], rows=6, check_cols={3})], 'Delivery')
    tp('Feedback collection form', [Fields(['Project', 'Deliverable / version', 'Reviewed by', 'Date'], cols=2),
                                    Table([('#', 0.3), ('Page / section / time-stamp', 1.4), ('Feedback (what & why)', 3.0), ('Priority (must / nice)', 1.0)], rows=0, rowh='0.5in', data=[[str(i), '', '', ''] for i in range(1, 11)]),
                                    Callout('Please send all feedback in one round, and say what you would like changed and why — it helps me find the best solution.', 'Tip')], 'Delivery')
    tp('Revision request form', [Fields(['Project', 'Deliverable', 'Revision round', 'Requested by', 'Date requested', 'Requested deadline'], cols=2),
                                 Table([('#', 0.3), ('Change requested', 3.0), ('Reason', 1.6), ('In scope?', 0.6)], rows=0, rowh='0.5in', check_cols={3}, data=[[str(i), '', '', ''] for i in range(1, 9)]),
                                 Box('For [Your Business Name] use', [Fields(['Revisions remaining after this round', 'Additional cost (if out of scope)', 'New delivery date', 'Confirmed by'], cols=2)], tone='soft')], 'Delivery')
    tp('Client approval form', [Fields(['Project', 'Deliverable', 'Version / file name', 'Date presented'], cols=2),
                                Checklist(['I have reviewed the deliverable in full', 'It meets the agreed brief and scope', 'I approve it for [delivery / launch / next phase]', 'I understand further changes may be quoted separately'], title='Approval'),
                                Table([('Approval', 1.4), ('Name', 1.6), ('Signature', 1.8), ('Date', 1.0)], rows=0, rowh='0.6in', data=[['Approved', '', '', ''], ['Approved with minor changes', '', '', '']]),
                                Lines(4, 'Minor changes (if any)', fill=True)], 'Delivery')
    d.divider('Offboarding', 'Finish strong and keep the relationship.', photo='free3')
    tp('Project handover checklist', [Cols([Checklist(['Final files delivered in agreed formats', 'Source / working files (if included)', 'Handover guide or training', 'Logins & ownership transferred', 'Licences & fonts listed', 'Backups made'], title='Deliver')],
                                           [Checklist(['Final invoice sent', 'Payment received', 'My access removed (if required)', 'Shared folders archived', 'Support period explained', 'Project archived in my system'], title='Close')]),
                                      Table([('Item handed over', 2.6), ('Where / how', 2.0), ('Date', 0.8), ('✓', 0.4)], rows=8, check_cols={3})], 'Offboarding')
    tp('Final delivery email', [mail(*EMAILS[9][:3]), Callout('Attach the final invoice and handover guide. Keep a copy of everything delivered.', 'Tip')], 'Offboarding')
    tp('Testimonial request email', [mail(*EMAILS[10][:3], EMAILS[10][3]), Box('Testimonial permission record', [Fields(['Client name', 'Approved wording received on', 'Name / business shown?', 'Where it will be used'], cols=2)], tone='soft')], 'Offboarding')
    tp('Client satisfaction survey', [Prose('Thank you for working with me! Your honest answers help me improve. (1 = poor, 5 = excellent)'),
                                      Table([('Question', 3.6), ('1', 0.4), ('2', 0.4), ('3', 0.4), ('4', 0.4), ('5', 0.4)], rows=0, rowh='0.4in', check_cols={1, 2, 3, 4, 5},
                                            data=[[q, '', '', '', '', ''] for q in ['Overall experience', 'Quality of the work', 'Communication', 'Meeting deadlines', 'Ease of giving feedback', 'Value for money']]),
                                      QS(['What did you like most?', 'What could I improve?', 'Would you recommend me? Why / why not?', 'May I quote your answers as a testimonial? (yes / no)'])], 'Offboarding')
    tp('Client offboarding checklist', [Checklist(['Final delivery confirmed', 'Final invoice paid', 'Satisfaction survey sent', 'Testimonial requested (with permission)', 'Access & passwords removed or returned', 'Files archived with retention date',
                                                   'Client moved to "past clients" in CRM', 'Thank-you note sent', 'Follow-up date set', 'Lessons learned recorded', 'Portfolio permission confirmed', 'Referral / repeat work opportunity noted'], cols=2, title='Offboarding steps'),
                                        Fields(['Follow-up date', 'Retainer / future work offered?'], cols=2), Lines(4, 'Notes', fill=True)], 'Offboarding')
    tp('Client relationship review', [Fields(['Client', 'Period reviewed', 'Projects completed', 'Total invoiced'], cols=2),
                                      Table([('Area', 1.8), ('Rating 1–5', 0.8), ('Notes', 3.4)], rows=0, rowh='0.46in', first_col_bold=True,
                                            data=[[a, '', ''] for a in ['Communication', 'Paying on time', 'Clear feedback', 'Respect for scope & boundaries', 'Enjoyment of the work', 'Fit with my ideal client', 'Growth / repeat opportunity']]),
                                      Cols([Box('Keep doing', [Lines(3)])], [Box('Change next time', [Lines(3)])]), Fields(['Decision (continue / adjust / part ways)', 'Review again on'], cols=2)], 'Offboarding')
    d.divider('Email Library', '12 realistic email scripts — copy, personalise, send.', photo='free5')
    for k in range(0, 12, 2):
        d.page(f'Email scripts {k + 1}–{k + 2}', [mail(*EMAILS[k][:3], EMAILS[k][3]), mail(*EMAILS[k + 1][:3], EMAILS[k + 1][3])], kicker='Email library')
    return d


SALES = dict(
    name='The Professional Freelancer Client Onboarding Kit', price='$15', tagline='25 client-ready templates and 12 email scripts that take clients from first inquiry to five-star offboarding — editable in Word.',
    cover_text='CLIENT ONBOARDING KIT — 25 editable templates · 12 email scripts · Word + PDF · For freelancers, consultants & agencies',
    description="""Clients judge your professionalism before you deliver anything. **The Professional Freelancer Client Onboarding Kit** gives you a polished, consistent process for every stage of the client journey.

**25 editable templates:**
- **Inquiry & discovery:** new client inquiry form, client discovery questionnaire, business information form
- **Scoping & planning:** project requirements questionnaire, project brief, client goals worksheet, scope definition, deliverables checklist, project timeline
- **Onboarding:** client onboarding checklist, welcome email templates, kickoff agenda, communication preference form, client information sheet
- **Delivery:** progress update template, meeting notes, feedback collection form, revision request form, client approval form
- **Offboarding:** handover checklist, final delivery email, testimonial request email, client satisfaction survey, offboarding checklist, client relationship review

**12 realistic email scripts** — inquiry reply, proposal follow-up, two welcome emails, kickoff confirmation, weekly update, feedback request, revisions received, approval request, final delivery, testimonial request and offboarding.

Every template comes as a **separate editable DOCX** (US Letter and A4) plus **beautifully designed PDFs** with a premium modern look and fillable fields. Placeholders appear only where you need to personalise — your business name, client name, dates and links.""",
    customer='Freelancers, consultants, designers, developers, copywriters, virtual assistants, photographers and small agencies who want to look established and run smoother projects.',
    benefits=['Look professional from the first reply', 'Qualify clients before the call', 'Define scope clearly and prevent scope creep', 'Run focused kickoff meetings', 'Collect organised feedback in one round', 'Get written approvals',
              'Hand over projects cleanly', 'Ask for testimonials the right way', 'Save hours writing emails', 'Editable in Word, Google Docs or Pages'],
    included=['25 editable DOCX templates (US Letter & A4)', 'Designed PDF kit (Letter & A4)', 'Fillable PDF version', '12 email scripts', 'Full kit DOCX', 'Quick-Start Guide'],
    how=['Add your business name and logo to the templates.', 'Send the inquiry form and discovery questionnaire to new leads.', 'Use the scoping and onboarding templates once a project is confirmed.', 'Manage delivery with the update, feedback and approval forms.', 'Offboard with the handover, survey and testimonial templates.'],
    faq=[('Can I edit everything?', 'Yes — each template is a separate Word file. Change text, fonts, colours and add your logo.'), ('Does it work in Google Docs?', 'Yes — upload the DOCX files to Google Drive and open with Google Docs.'),
         ('Is this a legal contract?', 'No. Use your own contract or terms of service for legal terms.'), ('Which industries?', 'Any service business — design, development, writing, marketing, consulting, coaching, VA work and more.'), ('Is it a physical product?', 'No — instant digital download.')],
    alt_titles=['Freelancer Client Onboarding Templates', 'Client Welcome Kit for Freelancers', 'Freelance Business Templates Bundle', 'Client Onboarding Forms & Emails', 'Agency Client Process Kit'],
    keywords=['client onboarding template', 'freelancer templates', 'client welcome packet', 'client questionnaire template', 'freelance business forms', 'project brief template', 'welcome email template', 'freelance onboarding checklist', 'client intake form', 'freelance designer templates'],
    pins=['The client onboarding process that prevents scope creep', 'Freelancer welcome email template', 'Client discovery questionnaire: 9 questions', '25 templates every freelancer needs', 'How to run a project kickoff call', 'Revision request form for freelancers',
          'Ask for testimonials (the right way)', 'Client offboarding checklist', 'Project brief template', 'Freelancer email scripts that save hours'],
    carousels=['The 5 stages of client onboarding', 'Welcome email anatomy', 'Scope: in vs out', 'Feedback in one round', 'Inside the onboarding kit'],
    ads=['Laptop with welcome email: "Look established from day one."', 'Template stack: "25 templates. Every stage."', 'Scope worksheet: "End scope creep before it starts."', 'Email script close-up: "Never write these emails from scratch again."', 'Approval form: "Get it in writing."'],
    hooks=['Your onboarding is your first deliverable.', 'Scope creep starts at the inquiry.', 'Stop rewriting the same emails.', 'Clients notice process.', 'From inquiry to testimonial.'],
    upsells=['Freelancer Project Management System (Product 17)', 'Small Business SOP Starter Kit (Product 18)', 'Bundle: Freelancer Business Collection'],
)


def build():
    P.setup()
    k = kit()
    P.add_doc(k, 'Client_Onboarding_Kit', '25 client onboarding templates and 12 email scripts — designed PDF', docx=True, docx_desc='Full kit in one editable Word file', fillable=True)
    qs = quickstart(P, T, 'Welcome! Brand the templates once, then reuse them for every client. Each template is also a separate Word file in EDITABLE_FILES/Individual_Templates.',
                    [('Brand it', 'Replace [Your Business Name], add your logo.'), ('Inquiry', 'Inquiry form + discovery questionnaire.'), ('Onboard', 'Welcome email, kickoff agenda, preferences.'), ('Deliver', 'Updates, feedback, revisions, approval.'), ('Offboard', 'Handover, survey, testimonial.')],
                    [('Client_Onboarding_Kit_*.pdf', 'Designed kit'), ('*_FILLABLE.pdf', 'Fillable forms'), ('Individual_Templates_US_LETTER / A4', '25 separate DOCX templates'), ('Client_Onboarding_Kit_EDITABLE_*.docx', 'Whole kit in one file')],
                    tips=['Use [square brackets] search to find placeholders', 'Save branded copies as your masters', 'Send the welcome email within 24 hours', 'Agree feedback rounds up front', 'Templates are not legal contracts'], photo='free2')
    P.add_doc(qs, 'Quick_Start_Guide', 'Quick-Start Guide', instructions=True)
    P.render_docs()
    from engine.pack import docx_fit
    k.docx_no_title = True
    titles = {pg.tid: pg.title for pg in k.pages if getattr(pg, 'tid', None)}
    nfiles = 0
    for size, tag in (('letter', 'US_LETTER'), ('a4', 'A4')):
        folder = f'Individual_Templates_{tag}'
        os.makedirs(P.path('EDITABLE_FILES', folder), exist_ok=True)
        for tid, ttl in titles.items():
            name = f'{tid:02d}_' + re.sub(r'[^A-Za-z0-9]+', '_', ttl).strip('_') + '.docx'
            blanks = docx_fit(k, P.path('EDITABLE_FILES', f'{folder}/{name}'), size, lambda pg, tid=tid: getattr(pg, 'tid', None) == tid)
            if blanks:
                P.qa.setdefault('docx_blank_pages', []).append((name, blanks))
            P.add_file(f'EDITABLE_FILES/{folder}/{name}', f'Template {tid:02d}: {ttl} — editable Word ({"US Letter" if size == "letter" else "A4"})')
            nfiles += 1
    P.qa['notes'].append(f'{nfiles} individual DOCX templates')
    pg = k.find
    pv = Previews(P, T, ['free6', 'free2', 'free7'], P.path('PDF', 'Client_Onboarding_Kit_US_LETTER.pdf'),
                  [pg('New client inquiry form'), pg('Client discovery questionnaire'), pg('Scope definition'), pg('Project timeline template'), pg('Welcome email templates'), pg('Project kickoff agenda'), pg('Client approval form'), pg('Client satisfaction survey'), pg('Email scripts 1')],
                  ['25 templates', '12 email scripts', 'Word + PDF', 'Agency-grade design'],
                  ['Inquiry & discovery forms', 'Business information form', 'Requirements & project brief', 'Goals & scope worksheets', 'Deliverables & timeline', 'Onboarding checklist', 'Welcome emails & kickoff agenda', 'Communication preferences',
                   'Updates, feedback & revisions', 'Approval & handover', 'Survey, testimonial & offboarding', '25 separate editable DOCX files'],
                  labels={pg('New client inquiry form'): 'Inquiry form', pg('Client discovery questionnaire'): 'Discovery', pg('Scope definition'): 'Scope', pg('Project timeline template'): 'Timeline', pg('Welcome email templates'): 'Welcome emails',
                          pg('Project kickoff agenda'): 'Kickoff agenda', pg('Client approval form'): 'Approval form', pg('Client satisfaction survey'): 'Survey', pg('Email scripts 1'): 'Email library',
                          'use_head': 'Look established from day one', 'use_sub': 'A complete client journey — editable in Word, designed as PDF.',
                          'files': [('PDF', 'Designed kit — Letter & A4'), ('PDF', 'Fillable forms'), ('DOCX', '25 individual templates (Letter & A4)'), ('DOCX', 'Complete kit in one file')]})
    pv.build()
    finish(P, '25 client onboarding templates and 12 email scripts for freelancers and service providers, as a designed PDF kit (Letter & A4, plus fillable) and separate editable Word files for every template.',
           '1. Read the Quick-Start Guide.\n2. Open `EDITABLE_FILES/Individual_Templates_US_LETTER` (or `_A4`) and brand each template.\n3. Use the PDF kit as a reference or send the fillable PDFs directly.', SALES,
           extra='Templates are not legal documents; use your own contract or terms for legal matters. Placeholders in [square brackets] mark only what you need to personalise.')


if __name__ == '__main__':
    build()
