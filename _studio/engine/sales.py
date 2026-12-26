"""Gumroad listing writer."""


def _list(items, numbered=False):
    return '\n'.join((f'{i+1}. ' if numbered else '- ') + x for i, x in enumerate(items))


def listing_md(p, s):
    out = [f'# Gumroad Listing — {s["name"]}', '',
           f'**Suggested price:** {s["price"]}  ', f'**Category:** {p.category}', '',
           '## Product name', s['name'], '', '## Short tagline', s['tagline'], '',
           '## Suggested product cover text', s['cover_text'], '',
           '## Long-form sales description', s['description'].strip(), '',
           '## Who it is for', s['customer'].strip(), '',
           '## 10 benefits', _list(s['benefits'], True), '',
           "## What's included", _list(s['included']), '',
           '## How it works', _list(s['how'], True), '',
           '## Frequently asked questions']
    for q, a in s['faq']:
        out += ['', f'**{q}**  ', a]
    out += ['', '## Five alternative product titles', _list(s['alt_titles'], True), '',
            '## Ten Pinterest search keywords', _list(s['keywords']), '',
            '## Ten Pinterest pin headline concepts', _list(s['pins'], True), '',
            '## Five Pinterest carousel concepts', _list(s['carousels'], True), '',
            '## Five single-image Pinterest ad concepts', _list(s['ads'], True), '',
            '## Five opening hooks', _list(s['hooks'], True), '',
            '## Suggested bundle upsells', _list(s['upsells']), '',
            '## Preview images (upload in this order)',
            '1. `PREVIEW_IMAGES/01_cover.jpg` — main cover (16:9, use as Gumroad cover)',
            '2. `PREVIEW_IMAGES/02_whats_included.jpg` — everything in the download',
            '3. `PREVIEW_IMAGES/03_inside_pages.jpg` — close look at real interior pages',
            '4. `PREVIEW_IMAGES/04_in_use.jpg` — lifestyle / in-use mockup',
            '5. `PREVIEW_IMAGES/05_bundle.jpg` — full bundle presentation',
            '6. `PREVIEW_IMAGES/06_thumbnail_square.jpg` — square thumbnail (1:1) for the Gumroad product card',
            '7. `PREVIEW_IMAGES/07_benefits.jpg` — 10 benefits at a glance',
            '8. `PREVIEW_IMAGES/08_feature_*.jpg` — feature close-ups (spreadsheet dashboard or key component), where included', '',
            '*The shop name in the preview logo ("The Planner Library") is a placeholder: change `BRAND` in `_studio/engine/preview.py` (or set the `SHOP_BRAND` environment variable) and rebuild to use your own.*', '',
            '*Copy is written to be accurate: no fabricated testimonials, statistics or guaranteed results. Edit freely to match your shop voice.*']
    return '\n'.join(out) + '\n'
