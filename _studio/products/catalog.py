"""Build GUMROAD_PRODUCTS/MASTER_CATALOG from the finished product folders and their QA records."""
import glob
import json
import os
import re

import pymupdf as fitz
from docx import Document
from docx.shared import Pt, RGBColor
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'GUMROAD_PRODUCTS'))
QA = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'build', 'qa'))
OUT = os.path.join(ROOT, 'MASTER_CATALOG')
CATEGORY = {**{n: 'Home & Lifestyle' for n in range(1, 6)}, **{n: 'Pets' for n in range(6, 10)}, **{n: 'Food & Household' for n in range(10, 13)},
            **{n: 'Personal Finance' for n in range(13, 16)}, **{n: 'Freelancers & Business' for n in range(16, 22)}, **{n: 'Career & Education' for n in range(22, 27)},
            27: 'Personal Interests', 28: 'Travel', 29: 'Wedding', 30: 'Home & Lifestyle'}
INK, ACC, SOFT = '1F2A37', '0F7C8C', 'E8F4F5'


def pdf_pages(p):
    with fitz.open(p) as d:
        return d.page_count


def collect():
    rows = []
    for n in range(1, 31):
        folder = glob.glob(os.path.join(ROOT, f'{n:02d}_*'))[0]
        q = json.load(open(os.path.join(QA, f'{n:02d}.json')))
        s, qa = q['info']['sales'], q['qa']
        pdfs = sorted(glob.glob(os.path.join(folder, 'PDF', '*.pdf')))
        letter = [p for p in pdfs if 'US_LETTER' in p and 'FILLABLE' not in p]
        main = max(letter, key=pdf_pages)
        checks = [c for x in qa.get('xlsx', []) for c in x['checks']]
        zp = os.path.join(ROOT, '_ZIP_PACKAGES', os.path.basename(folder) + '.zip')
        rows.append(dict(
            n=n, folder=os.path.basename(folder), name=s['name'], price=s['price'], tagline=s['tagline'], category=CATEGORY[n], sales=s,
            main_pdf=os.path.basename(main), main_pages=pdf_pages(main), pdf_files=len(pdfs),
            fillable=any('FILLABLE' in p for p in pdfs), a4=any('_A4' in p for p in pdfs),
            docx=len(glob.glob(os.path.join(folder, 'EDITABLE_FILES', '**', '*.docx'), recursive=True)),
            xlsx=len(glob.glob(os.path.join(folder, 'SPREADSHEETS', '*.xlsx'))),
            gsheets=bool(glob.glob(os.path.join(folder, 'SPREADSHEETS', '*GOOGLE*'))),
            previews=len(glob.glob(os.path.join(folder, 'PREVIEW_IMAGES', '*.jpg'))),
            guide=bool(glob.glob(os.path.join(folder, 'INSTRUCTIONS', '*.pdf'))),
            readme=os.path.exists(os.path.join(folder, 'README.md')), listing=os.path.exists(os.path.join(folder, 'GUMROAD_LISTING.md')),
            zip=os.path.exists(zp), zip_mb=round(os.path.getsize(zp) / 1e6, 1) if os.path.exists(zp) else 0,
            checks_ok=sum(c['ok'] for c in checks), checks=len(checks),
            overflow=sum(len(p['overflow']) for p in qa.get('pdf', [])), clipped=sum(p['clipped'] for p in qa.get('pdf', []))))
    return rows


def money(p):
    return float(p.replace('$', ''))


def hdr(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = Font(bold=True, color='FFFFFF'); cell.fill = PatternFill('solid', fgColor=ACC)
        cell.alignment = Alignment(vertical='center', wrap_text=True)
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def title(ws, t, sub):
    ws['A1'] = t; ws['A1'].font = Font(bold=True, size=16, color=INK)
    ws['A2'] = sub; ws['A2'].font = Font(italic=True, color='5E6E80')


def body(ws, r1, r2, ncol):
    thin = Side(style='thin', color='D5E3E6')
    for r in range(r1, r2 + 1):
        for c in range(1, ncol + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = Border(bottom=thin); cell.alignment = Alignment(vertical='top', wrap_text=True)
            if (r - r1) % 2:
                cell.fill = PatternFill('solid', fgColor='F7FAFB')


def workbook(rows):
    wb = Workbook()
    ws = wb.active; ws.title = 'Catalog'
    title(ws, 'Master Product Catalog — 30 Gumroad Products', 'One row per product. Status column is a dropdown — update it as you publish.')
    cols = ['#', 'Product', 'Category', 'Price (USD)', 'Tagline', 'Folder', 'Main PDF pages', 'PDF files', 'DOCX files', 'Spreadsheets', 'Preview images', 'Spreadsheet checks', 'ZIP (MB)', 'Gumroad status', 'Gumroad URL']
    hdr(ws, 4, cols, [5, 40, 22, 11, 60, 40, 11, 9, 9, 11, 10, 14, 9, 16, 30])
    for i, r in enumerate(rows):
        v = [r['n'], r['name'], r['category'], money(r['price']), r['tagline'], r['folder'], r['main_pages'], r['pdf_files'], r['docx'], r['xlsx'], r['previews'],
             f"{r['checks_ok']}/{r['checks']}" if r['checks'] else '—', r['zip_mb'], 'Ready to upload', '']
        for c, val in enumerate(v, 1):
            ws.cell(row=5 + i, column=c, value=val)
        ws.cell(row=5 + i, column=4).number_format = '$#,##0.00'
    last = 4 + len(rows)
    body(ws, 5, last, len(cols))
    dv = DataValidation(type='list', formula1='"Ready to upload,Draft on Gumroad,Published,Paused"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'N5:N{last}')
    ws.cell(row=last + 2, column=2, value='Total products').font = Font(bold=True); ws.cell(row=last + 2, column=4, value=f'=COUNTA(B5:B{last})')
    ws.cell(row=last + 3, column=2, value='Average price').font = Font(bold=True); ws.cell(row=last + 3, column=4, value=f'=AVERAGE(D5:D{last})'); ws.cell(row=last + 3, column=4).number_format = '$#,##0.00'
    ws.cell(row=last + 4, column=2, value='Published').font = Font(bold=True); ws.cell(row=last + 4, column=4, value=f'=COUNTIF(N5:N{last},"Published")')
    ws.auto_filter.ref = f'A4:O{last}'

    pr = wb.create_sheet('Pricing')
    title(pr, 'Pricing Suggestions', 'Regular price is the price in each listing. Launch and bundle prices are optional suggestions — adjust to your shop.')
    hdr(pr, 4, ['#', 'Product', 'Category', 'Regular price', 'Launch price (−20%)', 'Suggested range', 'Why this price'], [5, 40, 22, 13, 16, 16, 70])
    for i, r in enumerate(rows):
        p = money(r['price']); rr = 5 + i
        pr.cell(row=rr, column=1, value=r['n']); pr.cell(row=rr, column=2, value=r['name']); pr.cell(row=rr, column=3, value=r['category']); pr.cell(row=rr, column=4, value=p)
        pr.cell(row=rr, column=5, value=f'=ROUND(D{rr}*0.8,0)-0.01'); pr.cell(row=rr, column=6, value=f'${max(5, p - 3):.0f}–${min(15, p + 2):.0f}')
        pr.cell(row=rr, column=7, value=price_reason(r))
        for c in (4, 5):
            pr.cell(row=rr, column=c).number_format = '$#,##0.00'
    body(pr, 5, 4 + len(rows), 7)
    b0 = 6 + len(rows)
    pr.cell(row=b0, column=1, value='Suggested bundles').font = Font(bold=True, size=13, color=INK)
    hdr_row = b0 + 1
    for i, c in enumerate(['Bundle', 'Products', 'Combined regular price', 'Suggested bundle price (~35% off)'], 1):
        cell = pr.cell(row=hdr_row, column=i + 1, value=c); cell.font = Font(bold=True, color='FFFFFF'); cell.fill = PatternFill('solid', fgColor=ACC)
    for j, (bn, nums) in enumerate(bundles()):
        rr = hdr_row + 1 + j
        pr.cell(row=rr, column=2, value=bn); pr.cell(row=rr, column=3, value=', '.join(f'{k:02d}' for k in nums))
        tot = sum(money(rows[k - 1]['price']) for k in nums)
        pr.cell(row=rr, column=4, value=tot); pr.cell(row=rr, column=5, value=f'=ROUND(D{rr}*0.65,0)-0.01')
        pr.cell(row=rr, column=4).number_format = '$#,##0.00'; pr.cell(row=rr, column=5).number_format = '$#,##0.00'

    kw = wb.create_sheet('Pinterest keywords')
    title(kw, '300 Pinterest Keywords', '10 unique search keywords per product (300 in total, no duplicates).')
    hdr(kw, 4, ['#', 'Product', 'Keyword', 'Board suggestion'], [5, 40, 36, 26])
    rr = 5
    for r in rows:
        for k in r['sales']['keywords']:
            for c, val in enumerate([r['n'], r['name'], k, r['category']], 1):
                kw.cell(row=rr, column=c, value=val)
            rr += 1
    body(kw, 5, rr - 1, 4); kw.auto_filter.ref = f'A4:D{rr - 1}'

    pc = wb.create_sheet('Pin concepts')
    title(pc, 'Pinterest Marketing Concepts', 'Pin headlines, carousels, single-image ads and opening hooks for every product.')
    hdr(pc, 4, ['#', 'Product', 'Type', 'Concept', 'Suggested image', 'Used? (date)'], [5, 36, 16, 60, 34, 14])
    rr = 5
    for r in rows:
        s = r['sales']
        items = [('Pin headline', x, '01_cover / 03_inside_pages') for x in s['pins']] + [('Carousel', x, '03_inside_pages + page close-ups') for x in s['carousels']] + \
                [('Single-image ad', x, '04_in_use or 05_bundle') for x in s['ads']] + [('Opening hook', x, 'Any — text overlay') for x in s['hooks']]
        for t, x, img in items:
            for c, val in enumerate([r['n'], r['name'], t, x, img, ''], 1):
                pc.cell(row=rr, column=c, value=val)
            rr += 1
    body(pc, 5, rr - 1, 6); pc.auto_filter.ref = f'A4:F{rr - 1}'

    ck = wb.create_sheet('Completion checklist')
    title(ck, 'Production Completion Checklist', 'Verified from the files on disk when this catalog was generated. ✓ = present.')
    cols = ['#', 'Product', 'Main PDF (Letter & A4)', 'Fillable PDF', 'Editable DOCX', 'Spreadsheet(s)', 'Google Sheets copy', 'Quick-start guide', '5+ preview images', 'README', 'Gumroad listing', 'ZIP package', 'Layout QA (0 issues)', 'Formula tests passed']
    hdr(ck, 4, cols, [5, 40] + [12] * 12)
    for i, r in enumerate(rows):
        marks = [r['a4'], r['fillable'] or None, r['docx'] > 0, (r['xlsx'] > 0) or None, r['gsheets'] or None, r['guide'], r['previews'] >= 5, r['readme'], r['listing'], r['zip'],
                 r['overflow'] == 0 and r['clipped'] == 0, (r['checks'] > 0 and r['checks_ok'] == r['checks']) or None]
        v = [r['n'], r['name']] + ['✓' if m else ('n/a' if m is None else '✗') for m in marks]
        for c, val in enumerate(v, 1):
            cell = ck.cell(row=5 + i, column=c, value=val)
            if c > 2:
                cell.alignment = Alignment(horizontal='center')
                cell.font = Font(bold=True, color='1E7B46' if val == '✓' else ('B42318' if val == '✗' else '8A94A0'))
    body(ck, 5, 4 + len(rows), len(cols))
    for rr in range(5, 5 + len(rows)):
        for c in range(3, len(cols) + 1):
            ck.cell(row=rr, column=c).alignment = Alignment(horizontal='center', vertical='top')
    ck.cell(row=6 + len(rows), column=2, value='n/a = not required by that product\'s spec (fillable PDF, spreadsheet or Google Sheets copy).').font = Font(italic=True, color='5E6E80')
    os.makedirs(OUT, exist_ok=True)
    wb.save(os.path.join(OUT, 'Product_Catalog.xlsx'))


def price_reason(r):
    p = money(r['price'])
    extra = []
    if r['xlsx']:
        extra.append('formula-tested spreadsheet')
    if r['fillable']:
        extra.append('fillable PDF')
    extra.append(f"{r['main_pages']}-page main PDF")
    extra.append(f"{r['docx']} editable DOCX files")
    tier = 'premium tier' if p >= 14 else ('core tier' if p >= 11 else 'entry tier')
    return f'{tier.capitalize()} within the $5–$15 range: ' + ', '.join(extra) + '.'


def bundles():
    return [('Home & Family Organisation', [1, 2, 3, 4, 5]), ('Pet Owner Collection', [6, 7, 8, 9]), ('Kitchen & Grocery Collection', [10, 11, 12]),
            ('Money Collection', [13, 14, 15]), ('Freelancer & Creator Business Collection', [16, 17, 18, 19, 20, 21]), ('Career Launch Collection', [22, 23, 24]),
            ('Learning Collection', [25, 26, 27]), ('Life Events & Admin Collection', [28, 29, 30])]


def md_descriptions(rows):
    out = ['# 30 Gumroad Sales Descriptions', '', 'Copy-ready product name, price, tagline and long description for each product. The full listing (FAQ, benefits, Pinterest copy) is in each product folder\'s `GUMROAD_LISTING.md`.', '']
    for r in rows:
        s = r['sales']
        out += [f'---', '', f'## {r["n"]:02d}. {s["name"]}', '', f'**Price:** {s["price"]} · **Category:** {r["category"]}  ', f'**Tagline:** {s["tagline"]}', '', s['description'].strip(), '',
                '**What\'s included**', *[f'- {x}' for x in s['included']], '', f'**Who it is for:** {s["customer"].strip()}', '']
    open(os.path.join(OUT, 'Gumroad_Sales_Descriptions.md'), 'w').write('\n'.join(out) + '\n')
    d = Document()
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
    d.add_heading('30 Gumroad Sales Descriptions', 0)
    for r in rows:
        s = r['sales']
        d.add_heading(f'{r["n"]:02d}. {s["name"]}', 1)
        p = d.add_paragraph(); run = p.add_run(f'{s["price"]} · {r["category"]}'); run.bold = True; run.font.color.rgb = RGBColor(0x0F, 0x7C, 0x8C)
        d.add_paragraph(s['tagline']).runs[0].italic = True
        for para in s['description'].strip().split('\n\n'):
            par = d.add_paragraph()
            for k, chunk in enumerate(re.split(r'\*\*', para.replace('*Honest note', 'Honest note'))):
                rn = par.add_run(chunk.replace('*', '')); rn.bold = bool(k % 2)
        d.add_paragraph('What\'s included:').runs[0].bold = True
        for x in s['included']:
            d.add_paragraph(x, style='List Bullet')
    d.save(os.path.join(OUT, 'Gumroad_Sales_Descriptions.docx'))


def md_pricing(rows):
    out = ['# Pricing Suggestions — 30 Products', '', 'All prices sit in the $5–$15 range set for this collection. The **regular price** matches each product\'s listing. '
           'A launch price (about 20% off for the first week) and bundles are optional ideas, not predictions of sales.', '',
           '| # | Product | Category | Regular | Launch | Range | Why |', '|---|---|---|---|---|---|---|']
    for r in rows:
        p = money(r['price'])
        out.append(f'| {r["n"]:02d} | {r["name"]} | {r["category"]} | ${p:.0f} | ${round(p * 0.8) - 0.01:.2f} | ${max(5, p - 3):.0f}–${min(15, p + 2):.0f} | {price_reason(r)} |')
    out += ['', '## Suggested bundles', '', '| Bundle | Products | Combined price | Bundle price (~35% off) |', '|---|---|---|---|']
    for bn, nums in bundles():
        tot = sum(money(rows[k - 1]['price']) for k in nums)
        out.append(f'| {bn} | {", ".join(f"{k:02d}" for k in nums)} | ${tot:.0f} | ${round(tot * 0.65) - 0.01:.2f} |')
    out += ['', '## Pricing notes', '', '- Products with a spreadsheet, fillable PDF and 50+ pages sit at $12–$15; focused kits at $10–$12.',
            '- Consider "pay what you want" with the regular price as the minimum only if it suits your shop — Gumroad supports both.',
            '- Keep prices consistent across Pinterest pins and the Gumroad page.']
    open(os.path.join(OUT, 'Pricing_Suggestions.md'), 'w').write('\n'.join(out) + '\n')


def md_keywords(rows):
    out = ['# 300 Pinterest Keywords', '', '10 unique keywords per product — 300 in total, no duplicates. Use them in pin titles, descriptions and board names.', '']
    for r in rows:
        out += [f'## {r["n"]:02d}. {r["name"]}', '', *[f'{i}. {k}' for i, k in enumerate(r['sales']['keywords'], 1)], '']
    open(os.path.join(OUT, 'Pinterest_Keywords_300.md'), 'w').write('\n'.join(out) + '\n')


def md_concepts(rows):
    out = ['# Pinterest Marketing Concepts', '',
           '## How to use these', '',
           '1. **Boards:** create one board per category (Home & Lifestyle, Pets, Food & Household, Personal Finance, Freelancers & Business, Career & Education, Personal Interests, Travel, Wedding) plus one board per product with 5+ pins.',
           '2. **Images:** each product folder has `PREVIEW_IMAGES/` — use `01_cover` and `03_inside_pages` for standard pins, `04_in_use` for lifestyle pins, and `05_bundle` for "what\'s included" pins. Vertical 2:3 crops work best.',
           '3. **Text:** use a headline below as the overlay text, a keyword from `Pinterest_Keywords_300.md` in the pin title, and 2–3 keywords naturally in the description.',
           '4. **Links:** link every pin to the product\'s Gumroad page.',
           '5. **Honesty:** keep claims to what the product contains — no invented results, reviews or statistics.', '']
    for r in rows:
        s = r['sales']
        out += [f'---', '', f'## {r["n"]:02d}. {s["name"]}', '', '**Pin headlines**', *[f'- {x}' for x in s['pins']], '', '**Carousel concepts**', *[f'- {x}' for x in s['carousels']], '',
                '**Single-image ad concepts**', *[f'- {x}' for x in s['ads']], '', '**Opening hooks**', *[f'- {x}' for x in s['hooks']], '', f'**Cover text:** {s["cover_text"]}', '']
    open(os.path.join(OUT, 'Pinterest_Marketing_Concepts.md'), 'w').write('\n'.join(out) + '\n')


def md_checklist(rows):
    out = ['# Production Completion Checklist', '', 'Generated from the files on disk. ✓ present · n/a not required by that product\'s spec.', '',
           '| # | Product | Main PDF pages | Letter+A4 | Fillable | DOCX | Spreadsheets | Google copy | Guide | Previews | README | Listing | ZIP | Layout QA | Formula tests |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    m = lambda b: '✓' if b else '✗'
    for r in rows:
        out.append(f'| {r["n"]:02d} | {r["name"]} | {r["main_pages"]} | {m(r["a4"])} | {"✓" if r["fillable"] else "n/a"} | {r["docx"]} | {r["xlsx"] or "n/a"} | {"✓" if r["gsheets"] else "n/a"} | {m(r["guide"])} | {r["previews"]} | '
                   f'{m(r["readme"])} | {m(r["listing"])} | {m(r["zip"])} | {m(r["overflow"] == 0 and r["clipped"] == 0)} | {f"{r["checks_ok"]}/{r["checks"]}" if r["checks"] else "n/a"} |')
    tot_ok = sum(r['checks_ok'] for r in rows); tot = sum(r['checks'] for r in rows)
    out += ['', f'**Totals:** {len(rows)} products · {sum(r["zip"] for r in rows)} ZIP packages · {sum(r["docx"] for r in rows)} DOCX files · {sum(r["xlsx"] for r in rows)} spreadsheets · '
            f'{sum(r["previews"] for r in rows)} preview images · spreadsheet checks passed {tot_ok}/{tot}.', '',
            '## Before publishing each product on Gumroad', '', '- [ ] Upload the ZIP from `_ZIP_PACKAGES/` as the product file', '- [ ] Upload preview images in the order listed in `GUMROAD_LISTING.md`',
            '- [ ] Paste name, tagline, description and price from `GUMROAD_LISTING.md`', '- [ ] Set the Gumroad cover (16:9) and thumbnail (square) images', '- [ ] Buy/test-download your own product once',
            '- [ ] Update the status column in `Product_Catalog.xlsx`']
    open(os.path.join(OUT, 'Production_Completion_Checklist.md'), 'w').write('\n'.join(out) + '\n')
    return tot_ok, tot


def readme(rows):
    out = ['# MASTER_CATALOG', '', 'Everything you need to manage and market the 30-product collection.', '',
           '| File | What it is |', '|---|---|',
           '| `Product_Catalog.xlsx` | Catalog (all 30 products with prices, files and status dropdown), pricing & bundles, 300 Pinterest keywords, pin concepts, completion checklist |',
           '| `Gumroad_Sales_Descriptions.md` / `.docx` | 30 copy-ready sales descriptions |', '| `Pricing_Suggestions.md` | 30 pricing suggestions plus bundle ideas |',
           '| `Pinterest_Keywords_300.md` | 300 unique Pinterest keywords (10 per product) |', '| `Pinterest_Marketing_Concepts.md` | Board plan, pin headlines, carousels, ads and hooks per product |',
           '| `Production_Completion_Checklist.md` | Deliverables verified per product, plus a pre-publishing checklist |', '',
           'Product files live in `../NN_PRODUCT_NAME/`; customer-ready downloads are in `../_ZIP_PACKAGES/`.']
    open(os.path.join(OUT, 'README.md'), 'w').write('\n'.join(out) + '\n')


def main():
    rows = collect()
    workbook(rows); md_descriptions(rows); md_pricing(rows); md_keywords(rows); md_concepts(rows)
    ok, tot = md_checklist(rows); readme(rows)
    json.dump([{k: v for k, v in r.items() if k != 'sales'} for r in rows], open(os.path.join(QA, 'catalog_summary.json'), 'w'), indent=1)
    print('catalog written', OUT, 'checks', ok, tot)


if __name__ == '__main__':
    main()
