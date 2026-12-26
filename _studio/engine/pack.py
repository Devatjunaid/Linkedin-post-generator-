"""Product packaging: render PDFs (Letter + A4), DOCX, fillable PDFs, test spreadsheets,
build previews, README, listing copy and ZIP."""
import json
import os
import shutil
import subprocess
import zipfile
import glob
import datetime

from .core import OUT, BUILD, ROOT, REPO

SUB = ['PDF', 'EDITABLE_FILES', 'SPREADSHEETS', 'PREVIEW_IMAGES', 'INSTRUCTIONS']


def run_render(jobs, tag):
    os.makedirs(os.path.join(BUILD, 'jobs'), exist_ok=True)
    jp = os.path.join(BUILD, 'jobs', f'{tag}.json')
    json.dump(jobs, open(jp, 'w'))
    subprocess.run(['node', os.path.join(ROOT, 'engine', 'render.js'), jp], check=True, cwd=ROOT,
                   env={**os.environ, 'NODE_PATH': subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()})
    return json.load(open(jp.replace('.json', '.report.json')))


def docx_fit(doc, path, size, only):
    """Build the DOCX, render it with LibreOffice, and trim writing lines on pages that spill onto an otherwise blank page."""
    import fitz, subprocess, tempfile, re as _re
    trim = {}
    nobreak = set()
    for it in range(7):
        doc.to_docx(path, size=size, only=only, trim=trim, nobreak=nobreak)
        tmp = tempfile.mkdtemp()
        subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, path], capture_output=True, timeout=240)
        pdfs = [f for f in os.listdir(tmp) if f.endswith('.pdf')]
        if not pdfs:
            return []
        texts = [pg.get_text() for pg in fitz.open(os.path.join(tmp, pdfs[0]))]
        blank = [k for k, t in enumerate(texts) if len(_re.sub(r'[\d\s]', '', t)) < 3]
        if not blank:
            return []
        added = False
        order = getattr(doc, '_docx_order', [])
        for k in blank:
            for back in range(k - 1, max(-1, k - 4), -1):
                top = texts[back][:400]
                cands = sorted((top.find(ttl[:40]), -len(ttl), i) for i, ttl in order if len(ttl) > 3 and ttl[:40] in top)
                hit = [cands[0][2]] if cands else []
                if hit:
                    if trim.get(hit[-1], 0) < 3:
                        trim[hit[-1]] = trim.get(hit[-1], 0) + 1; added = True
                    else:
                        idx = [i for i, _ in order]
                        pos = idx.index(hit[-1])
                        if pos + 1 < len(idx) and idx[pos + 1] not in nobreak:
                            nobreak.add(idx[pos + 1]); added = True
                    break
        if not added:
            return [k + 1 for k in blank]
    return [k + 1 for k in blank]


def make_fillable(pdf_in, fields_json, pdf_out):
    import pymupdf
    fields = json.load(open(fields_json))
    doc = pymupdf.open(pdf_in)
    for k, f in enumerate(fields):
        pg = doc[f['p']]
        r = pymupdf.Rect(f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h'])
        w = pymupdf.Widget()
        w.rect = r
        w.field_name = f'f{k}'
        if f['t'] == 'check':
            w.field_type = pymupdf.PDF_WIDGET_TYPE_CHECKBOX
            w.field_value = False
        else:
            w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
            w.text_fontsize = 0 if f['t'] == 'text' else 9
            w.text_font = 'Helv'
            if f['t'] == 'multi':
                w.field_flags |= pymupdf.PDF_TX_FIELD_IS_MULTILINE
        w.border_width = 0
        w.fill_color = None
        pg.add_widget(w)
    doc.save(pdf_out, garbage=3, deflate=True)
    return len(fields)


def recalc(xlsx):
    out = os.path.join(BUILD, 'recalc')
    os.makedirs(out, exist_ok=True)
    subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', out, xlsx],
                   capture_output=True, timeout=180)
    return os.path.join(out, os.path.basename(xlsx))


def test_xlsx(xlsx, checks=None):
    """Recalculate in LibreOffice, scan for errors, run value checks.
    checks: list of (sheet, cell, expected|callable, description)."""
    import openpyxl
    rc = recalc(xlsx)
    res = {'file': os.path.basename(xlsx), 'errors': [], 'checks': [], 'formulas': 0}
    wbf = openpyxl.load_workbook(xlsx)
    for ws in wbf.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith('='):
                    res['formulas'] += 1
    wb = openpyxl.load_workbook(rc, data_only=True)
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith('#') and c.value.rstrip('!?0/') in ('#REF', '#NAME', '#VALUE', '#DIV', '#N/A', '#NUM', '#NULL', '#ERR') or (isinstance(c.value, str) and c.value[:4] in ('#REF', '#NAM', '#VAL', '#DIV', '#N/A', '#NUM', 'Err:')):
                    res['errors'].append(f'{ws.title}!{c.coordinate}={c.value}')
    for sheet, cell, exp, desc in (checks or []):
        v = wb[sheet][cell].value
        ok = exp(v) if callable(exp) else (abs(float(v or 0) - exp) < 0.01 if isinstance(exp, (int, float)) else v == exp)
        res['checks'].append({'desc': desc, 'cell': f'{sheet}!{cell}', 'value': v if not isinstance(v, datetime.datetime) else v.date().isoformat(), 'ok': bool(ok)})
    res['pass'] = not res['errors'] and all(c['ok'] for c in res['checks'])
    return res


def thumbs(pdf, outdir, pages, res=70):
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for p in pages:
        base = os.path.join(outdir, f'p{p:03d}')
        subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-r', str(res), '-png', '-singlefile', pdf, base], check=True)
        paths.append(base + '.png')
    return paths


def pdf_pages(pdf):
    from pypdf import PdfReader
    return len(PdfReader(pdf).pages)


class Product:
    def __init__(self, num, folder, title, tagline, theme, price, category):
        self.num, self.folder, self.title, self.tagline = num, folder, title, tagline
        self.theme, self.price, self.category = theme, price, category
        self.dir = os.path.join(OUT, folder)
        self.docs = []        # (doc, basename, opts)
        self.files = {}       # relative path -> description (for README)
        self.qa = {'product': f'{num:02d} {title}', 'pdf': [], 'xlsx': [], 'docx': [], 'notes': []}
        self.info = {'num': num, 'title': title}

    def path(self, sub, name):
        return os.path.join(self.dir, sub, name)

    def setup(self):
        if os.environ.get('PREVIEW_ONLY'):  # redesign previews only: keep the built product files
            return
        if os.path.exists(self.dir):
            shutil.rmtree(self.dir)
        for s in SUB:
            os.makedirs(os.path.join(self.dir, s), exist_ok=True)

    def add_doc(self, doc, base, desc, docx=False, docx_desc=None, fillable=False, instructions=False, docx_only=None):
        self.docs.append((doc, base, dict(desc=desc, docx=docx, docx_desc=docx_desc, fillable=fillable, instructions=instructions, docx_only=docx_only)))

    def render_docs(self):
        if os.environ.get('PREVIEW_ONLY'):
            return
        jobs = []
        tmp = os.path.join(BUILD, 'html', self.folder)
        os.makedirs(tmp, exist_ok=True)
        for doc, base, o in self.docs:
            sub = 'INSTRUCTIONS' if o['instructions'] else 'PDF'
            for size, tag in (('letter', 'US_LETTER'), ('a4', 'A4')):
                hp = os.path.join(tmp, f'{base}_{tag}.html')
                open(hp, 'w').write(doc.to_html(size))
                pdf = self.path(sub, f'{base}_{tag}.pdf')
                job = {'html': hp, 'pdf': pdf}
                if o['fillable'] and size == 'letter':
                    job['fields'] = hp + '.fields.json'
                if o['fillable'] and size == 'a4':
                    job['fields'] = hp + '.fields.json'
                jobs.append(job)
                self.files[f'{sub}/{base}_{tag}.pdf'] = o['desc'] + (' (US Letter, 8.5×11 in)' if size == 'letter' else ' (A4, 210×297 mm)')
        rep = run_render(jobs, self.folder)
        for r in rep:
            if 'pdf' in r:
                self.qa['pdf'].append({'file': os.path.basename(r['pdf']), 'pages': r['pages'], 'overflow': r['overflow'], 'clipped': r['clipped'], 'clippedSamples': r['clippedSamples']})
        for doc, base, o in self.docs:
            if o['fillable']:
                for tag in ('US_LETTER', 'A4'):
                    sub = 'INSTRUCTIONS' if o['instructions'] else 'PDF'
                    src = self.path(sub, f'{base}_{tag}.pdf')
                    dst = self.path(sub, f'{base}_{tag}_FILLABLE.pdf')
                    n = make_fillable(src, os.path.join(tmp, f'{base}_{tag}.html.fields.json'), dst)
                    self.files[f'{sub}/{base}_{tag}_FILLABLE.pdf'] = f'Fillable digital version ({n} form fields) — type directly in Adobe Acrobat Reader, Preview, or a browser'
                    self.qa['notes'].append(f'{base}_{tag}_FILLABLE.pdf: {n} fields')
            if o['docx']:
                for size, tag in (('letter', 'US_LETTER'), ('a4', 'A4')):
                    name = f'{base}_EDITABLE_{tag}.docx'
                    blanks = docx_fit(doc, self.path('EDITABLE_FILES', name), size, o['docx_only'])
                    if blanks:
                        self.qa.setdefault('docx_blank_pages', []).append((name, blanks))
                    self.files[f'EDITABLE_FILES/{name}'] = (o['docx_desc'] or ('Editable Word version of ' + o['desc'].lower())) + f' ({"US Letter" if size == "letter" else "A4"})'
                    self.qa['docx'].append(name)
        return rep

    def add_file(self, rel, desc):
        self.files[rel] = desc

    def add_xlsx_test(self, res):
        self.qa['xlsx'].append(res)

    def readme(self, intro, how, compat=None, extra=None):
        lines = [f'# {self.title}', '', f'*{self.tagline}*', '', intro, '', '## What is in this download', '']
        groups = {}
        for rel, d in sorted(self.files.items()):
            if rel.startswith('PREVIEW_IMAGES'):
                continue
            groups.setdefault(rel.split('/')[0], []).append((rel, d))
        names = {'PDF': 'Printable PDFs', 'EDITABLE_FILES': 'Editable files', 'SPREADSHEETS': 'Spreadsheets', 'INSTRUCTIONS': 'Instructions'}
        for g in ['PDF', 'EDITABLE_FILES', 'SPREADSHEETS', 'INSTRUCTIONS']:
            if g in groups:
                lines += [f'### {names[g]}', '']
                for rel, d in groups[g]:
                    lines.append(f'- `{rel}` — {d}')
                lines.append('')
        lines += ['## How to start', '', how, '']
        lines += ['## Printing tips', '',
                  '- Choose the PDF that matches your paper: **US_LETTER** (USA/Canada) or **A4** (UK/Australia/most other countries).',
                  '- Print at **100% / Actual size** (not "Fit to page") so the writing spaces stay generous.',
                  '- Pages are designed with 0.55 in (14 mm) margins, so they print cleanly on home printers and can be hole-punched for a binder.',
                  '- You can print the whole file once, or reprint individual tracker pages as often as you need for personal use.', '']
        if compat:
            lines += ['## Spreadsheet compatibility', '', compat, '']
        if extra:
            lines += [extra, '']
        lines += ['## Licence', '', 'Personal use licence: you may print and use these files for your own household or business as many times as you like. Please do not resell, share or redistribute the files themselves.', '']
        open(os.path.join(self.dir, 'README.md'), 'w').write('\n'.join(lines))
        # plain text copy for customers without a markdown viewer
        open(os.path.join(self.dir, 'README.txt'), 'w').write('\n'.join(lines).replace('`', '').replace('**', '').replace('### ', '').replace('## ', '').replace('# ', ''))

    def listing(self, sales):
        from .sales import listing_md
        open(os.path.join(self.dir, 'GUMROAD_LISTING.md'), 'w').write(listing_md(self, sales))
        self.info['sales'] = sales

    def zip(self):
        zdir = os.path.join(OUT, '_ZIP_PACKAGES')
        os.makedirs(zdir, exist_ok=True)
        zp = os.path.join(zdir, f'{self.folder}.zip')
        if os.path.exists(zp):
            os.remove(zp)
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for root, _, fs in os.walk(self.dir):
                for f in fs:
                    full = os.path.join(root, f)
                    rel = os.path.relpath(full, self.dir)
                    if rel.startswith('PREVIEW_IMAGES') or rel == 'GUMROAD_LISTING.md':
                        continue  # promo material stays out of the customer download
                    z.write(full, os.path.join(self.folder, rel))
        self.qa['zip'] = {'file': os.path.basename(zp), 'mb': round(os.path.getsize(zp) / 1e6, 2)}
        return zp

    def save_qa(self):
        d = os.path.join(BUILD, 'qa')
        os.makedirs(d, exist_ok=True)
        self.info['price'] = self.price
        self.info['category'] = self.category
        self.info['tagline'] = self.tagline
        self.info['folder'] = self.folder
        json.dump({'qa': self.qa, 'info': self.info}, open(os.path.join(d, f'{self.num:02d}.json'), 'w'), indent=1, default=str)
