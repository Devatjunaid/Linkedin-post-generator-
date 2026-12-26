"""Shared helpers for product builders."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine.core import *  # noqa
from engine.pack import Product, test_xlsx, recalc, pdf_pages  # noqa
from engine.xl import XL, COMPAT, Reference  # noqa
from engine.preview import Previews, xlsx_html  # noqa


def quickstart(product, theme, intro, steps, files, sheet_steps=None, tips=None, faq=None, photo=None):
    """A short, designed Quick-Start Guide (PDF in /INSTRUCTIONS)."""
    d = Doc({'title': product.title}, 'Quick-Start Guide', theme, short=product.title)
    d.cover('Quick-Start Guide', f'{product.title} — everything you need to get going in ten minutes.', photo=photo,
            style='split' if photo else 'type', kicker=product.title)
    d.page('Welcome — start here', [
        Lead(intro),
        Heading('Your first steps'),
        Steps(steps),
    ], kicker='Getting started')
    rows = [[f, desc] for f, desc in files]
    blocks = [KV(rows, head=['File', 'What it is for'], widths=[2, 3]),
              Callout('Choose **US Letter** files if you live in the USA or Canada, and **A4** files for the UK, Australia and most other countries. '
                      'Always print at **100% / Actual size**.', 'Paper size')]
    d.page('What is in your download', blocks, kicker='Your files')
    if sheet_steps:
        d.page('Using the spreadsheet', [
            Steps(sheet_steps),
            Callout('Light-yellow cells are for your entries. White cells containing formulas calculate automatically — avoid typing over them. '
                    'Start with the SAMPLE workbook to see how everything works, then switch to the BLANK workbook for your own data.', 'Colour key'),
            Box('Opening in Google Sheets', [Prose(
                '1. Go to drive.google.com and click **New → File upload**.\n2. Select the BLANK .xlsx file.\n'
                '3. Open it, then choose **File → Save as Google Sheets**.\n4. Drop-downs, formulas and colour rules carry over. Charts carry over but may need a quick restyle.\n\n'
                'In **Apple Numbers**, open the .xlsx directly. In **Excel**, just double-click the file (Excel 2010 or later).')]),
        ], kicker='Spreadsheet guide')
    extra = []
    if tips:
        extra.append(Box('Tips for success', [Checklist(tips)]))
    if faq:
        extra.append(KV([[q, a] for q, a in faq], head=['Question', 'Answer'], widths=[2, 3]))
    if extra:
        d.page('Tips & common questions', extra, kicker='Make it stick')
    return d


def finish(P, readme_intro, readme_how, sales, compat=None, extra=None):
    if os.environ.get('PREVIEW_ONLY'):
        print('preview-only build done', P.folder)
        return
    P.readme(readme_intro, readme_how, compat=compat, extra=extra)
    P.listing(sales)
    P.zip()
    P.save_qa()
    print('QA', P.qa['product'])
    for f in P.qa['pdf']:
        print('  ', f['file'], f['pages'], 'pages', 'overflow:', f['overflow'][:6], 'clipped:', f['clipped'], f['clippedSamples'][:3])
    for x in P.qa['xlsx']:
        print('  ', x['file'], 'formulas', x['formulas'], 'errors', x['errors'][:5], 'checks', [(c['desc'], c['value'], c['ok']) for c in x['checks']])


def individual_docx(P, doc, folder, attr='tid', desc='Template'):
    """Export each page tagged with `attr` (an int id) as its own DOCX, US Letter and A4."""
    import re as _re
    from engine.pack import docx_fit
    doc.docx_no_title = True
    items = {}
    for pg in doc.pages:
        k = getattr(pg, attr, None)
        if k is not None and k not in items:
            items[k] = _re.sub(r'\*', '', pg.title or '')
    n = 0
    for size, tag in (('letter', 'US_LETTER'), ('a4', 'A4')):
        sub = f'{folder}_{tag}'
        os.makedirs(P.path('EDITABLE_FILES', sub), exist_ok=True)
        for k, ttl in items.items():
            name = f'{k:02d}_' + _re.sub(r'[^A-Za-z0-9]+', '_', ttl).strip('_') + '.docx'
            blanks = docx_fit(doc, P.path('EDITABLE_FILES', f'{sub}/{name}'), size, lambda pg, k=k: getattr(pg, attr, None) == k)
            if blanks:
                P.qa.setdefault('docx_blank_pages', []).append((name, blanks))
            P.add_file(f'EDITABLE_FILES/{sub}/{name}', f'{desc} {k:02d}: {ttl} — editable Word ({"US Letter" if size == "letter" else "A4"})')
            n += 1
    doc.docx_no_title = False
    P.qa['notes'].append(f'{n} individual DOCX files in {folder}_*')
    return n
