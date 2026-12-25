"""Batch quality audit: python3 engine/audit.py FIRST LAST
Checks every product folder for required deliverables, render QA, spreadsheet tests,
DOCX validity, fillable fields, preview images, ZIP integrity and risky wording."""
import glob
import json
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), 'GUMROAD_PRODUCTS')
BUILD = os.path.join(ROOT, 'build')

RISKY = [r'\bguarantee[sd]?\b', r'\bproven\b', r'\bclinically\b', r'\bscientifically\b', r'\bdoctor[- ]approved\b', r'\bvet[- ]approved\b', r'\b\d{2,3}% of\b',
         r'\bbest[- ]selling\b', r'\btestimonial', r'\bcure[sd]?\b', r'\bwill (?:save|earn|make) you\b', r'\b20[2-3]\d\b']
OK_CONTEXT = ['no guarantee', 'not guarantee', 'cannot guarantee', 'does not guarantee', 'without guarantee', 'guarantees are', 'no fake', 'not a guarantee', "can't guarantee", 'never guarantee', 'no fabricated', 'warrant', 'guarantee on work', 'cost guarantee']


def text_of_pdf(p):
    import fitz
    return '\n'.join(pg.get_text() for pg in fitz.open(p))


def audit(n):
    folder = glob.glob(os.path.join(OUT, f'{n:02d}_*'))
    r = {'num': n, 'issues': [], 'notes': []}
    if not folder:
        r['issues'].append('folder missing'); return r
    f = folder[0]; r['folder'] = os.path.basename(f)
    for sub in ['PDF', 'EDITABLE_FILES', 'PREVIEW_IMAGES', 'INSTRUCTIONS']:
        files = [x for x in glob.glob(os.path.join(f, sub, '*')) if os.path.getsize(x) > 0]
        if not files:
            r['issues'].append(f'{sub} empty')
        empties = [x for x in glob.glob(os.path.join(f, sub, '*')) if os.path.getsize(x) == 0]
        if empties:
            r['issues'].append(f'empty files: {empties}')
    for req in ['README.md', 'GUMROAD_LISTING.md']:
        if not os.path.exists(os.path.join(f, req)):
            r['issues'].append(f'{req} missing')
    pdfs = sorted(glob.glob(os.path.join(f, 'PDF', '*.pdf')))
    letters = [p for p in pdfs if 'US_LETTER' in p and 'FILLABLE' not in p]
    for p in letters:
        a4 = p.replace('US_LETTER', 'A4')
        if not os.path.exists(a4):
            r['issues'].append(f'A4 twin missing for {os.path.basename(p)}')
    import fitz
    for p in pdfs:
        doc = fitz.open(p)
        w, h = doc[0].rect.width, doc[0].rect.height
        want = (612, 792) if 'US_LETTER' in p else (595, 842)
        if abs(w - want[0]) > 2 or abs(h - want[1]) > 2:
            r['issues'].append(f'page size wrong {os.path.basename(p)} {w:.0f}x{h:.0f}')
        if 'FILLABLE' in p:
            nw = sum(len(list(pg.widgets())) for pg in doc)
            r['notes'].append(f'{os.path.basename(p)}: {nw} form fields')
            if nw < 20:
                r['issues'].append(f'few form fields in {os.path.basename(p)}')
    pv = glob.glob(os.path.join(f, 'PREVIEW_IMAGES', '*.png')) + glob.glob(os.path.join(f, 'PREVIEW_IMAGES', '*.jpg'))
    if len(pv) < 5:
        r['issues'].append(f'only {len(pv)} preview images')
    from docx import Document
    for d in glob.glob(os.path.join(f, 'EDITABLE_FILES', '*.docx')):
        try:
            doc = Document(d)
            words = sum(len(p.text.split()) for p in doc.paragraphs) + sum(len(c.text.split()) for t in doc.tables for row in t.rows for c in row.cells)
            r['notes'].append(f'{os.path.basename(d)}: {words} words, {len(doc.tables)} tables')
            if words < 150:
                r['issues'].append(f'thin docx {os.path.basename(d)}')
        except Exception as e:
            r['issues'].append(f'docx error {d}: {e}')
    qa = os.path.join(BUILD, 'qa', f'{n:02d}.json')
    if os.path.exists(qa):
        q = json.load(open(qa))['qa']
        for x in q['pdf']:
            if x['overflow'] or x['clipped']:
                r['issues'].append(f"render QA {x['file']}: overflow {len(x['overflow'])} clipped {x['clipped']}")
        for nm, bl in q.get('docx_blank_pages', []):
            r['issues'].append(f'docx blank pages {nm}: {bl}')
        for x in q['xlsx']:
            bad = [c['desc'] for c in x['checks'] if not c['ok']]
            if x['errors'] or bad:
                r['issues'].append(f"xlsx {x['file']}: errors {x['errors'][:3]} failed {bad}")
            r['notes'].append(f"{x['file']}: {x['formulas']} formulas, {len(x['checks'])} checks passed")
    else:
        r['issues'].append('qa json missing')
    if glob.glob(os.path.join(f, 'SPREADSHEETS', '*.xlsx')):
        names = [os.path.basename(x) for x in glob.glob(os.path.join(f, 'SPREADSHEETS', '*.xlsx'))]
        if not any('BLANK' in x for x in names) or not any('SAMPLE' in x for x in names):
            r['issues'].append('spreadsheet blank/sample pair missing')
    z = os.path.join(OUT, '_ZIP_PACKAGES', f'{os.path.basename(f)}.zip')
    if not os.path.exists(z):
        r['issues'].append('zip missing')
    else:
        zf = zipfile.ZipFile(z)
        bad = zf.testzip()
        if bad:
            r['issues'].append(f'zip corrupt {bad}')
        r['notes'].append(f'zip: {len(zf.namelist())} files, {os.path.getsize(z) / 1e6:.1f} MB')
    # risky wording in listing + all PDF text
    texts = {'GUMROAD_LISTING.md': open(os.path.join(f, 'GUMROAD_LISTING.md')).read() if os.path.exists(os.path.join(f, 'GUMROAD_LISTING.md')) else ''}
    for p in pdfs:
        if 'FILLABLE' not in p and 'A4' not in p:
            texts[os.path.basename(p)] = text_of_pdf(p)
    for name, t in texts.items():
        low = t.lower()
        for pat in RISKY:
            for m in re.finditer(pat, low):
                ctx = low[max(0, m.start() - 80): m.end() + 40].replace('\n', ' ')
                if any(o in ctx for o in OK_CONTEXT):
                    continue
                r['issues'].append(f'wording "{m.group(0)}" in {name}: …{ctx}…')
    # listing completeness
    L = texts['GUMROAD_LISTING.md']
    for sec in ['Tagline', 'Description', 'Benefits', 'Questions', 'Price', 'Pinterest', 'Hooks', 'Upsells']:
        if sec.lower() not in L.lower():
            r['issues'].append(f'listing missing section ~{sec}')
    return r


if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    res = [audit(n) for n in range(a, b + 1)]
    for r in res:
        print(f"\n== {r['num']:02d} {r.get('folder', '')}  issues: {len(r['issues'])}")
        for i in r['issues']:
            print('   ISSUE', i[:300])
        for nt in r['notes']:
            print('   ·', nt)
    json.dump(res, open(os.path.join(BUILD, f'audit_{a:02d}_{b:02d}.json'), 'w'), indent=1)
