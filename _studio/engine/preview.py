"""Promotional preview images (kept separate from customer files)."""
import os
import html as _h
import datetime
from .core import photo_url, font_faces, BUILD
from .pack import run_render, thumbs

E = lambda s: _h.escape(str(s))


STATUS_COLORS = {'OVERDUE': ('FDE2DC', 'B5422B'), 'LATE': ('FDE2DC', 'B5422B'), 'BEHIND': ('FFF1D6', '9A6A10'), 'DUE SOON': ('FFF1D6', '9A6A10'), 'PART-PAID': ('FFF1D6', '9A6A10'), 'SOON': ('FFF1D6', '9A6A10'),
                 'ON TRACK': ('E3F6EA', '1E7B46'), 'PAID': ('E3F6EA', '1E7B46'), 'DONE': ('E3F6EA', '1E7B46'), 'COMPLETE': ('E3F6EA', '1E7B46'), 'APPROVED': ('E3F6EA', '1E7B46'), 'DUE': ('E8EEFF', '2D5BFF'), 'ON HOLD': ('F0F0F0', '666666')}


def xlsx_html(xlsx_recalc, sheet, max_rows=16, max_cols=8, start_row=1, title=None, col_w=None, status_colors=True):
    """Render a spreadsheet region as an app-window mock using real computed values."""
    import openpyxl
    wb = openpyxl.load_workbook(xlsx_recalc, data_only=True)
    ws = wb[sheet]
    names = wb.sheetnames
    k = names.index(sheet)
    win = names[:7] if k < 7 else names[k - 6:k + 1]
    tabs = ''.join(f'<span class="xt{" on" if n == sheet else ""}">{E(n)}</span>' for n in win)
    rows = []
    letters = [openpyxl.utils.get_column_letter(c) for c in range(1, max_cols + 1)]
    rows.append('<tr><th class="xc"></th>' + ''.join(f'<th class="xc">{l}</th>' for l in letters) + '</tr>')
    for r in range(start_row, start_row + max_rows):
        cells = [f'<td class="xr">{r}</td>']
        for c in range(1, max_cols + 1):
            cell = ws.cell(row=r, column=c)
            v = cell.value
            if isinstance(v, int) and not isinstance(v, bool):
                fmt = cell.number_format or ''
                v = f'{v*100:.0f}%' if '%' in fmt else (f'{v:,.2f}' if '0.00' in fmt else f'{v:,}')
            elif isinstance(v, float):
                fmt = cell.number_format or ''
                if '%' in fmt:
                    v = f'{v*100:.0f}%'
                elif '0.00' in fmt or '#,##0.00' in fmt:
                    v = f'{v:,.2f}'
                else:
                    v = f'{v:,.0f}' if abs(v) >= 100 else f'{v:,.2f}'.rstrip('0').rstrip('.')
            elif isinstance(v, (datetime.datetime, datetime.date)):
                v = v.strftime('%d %b %Y')
            elif v is None:
                v = ''
            st = []
            fill = cell.fill.fgColor.rgb if cell.fill and cell.fill.fill_type == 'solid' else None
            if isinstance(fill, str) and fill not in ('00000000',):
                st.append(f'background:#{fill[-6:]}')
            if cell.font and cell.font.bold:
                st.append('font-weight:700')
            if cell.font and cell.font.color is not None and isinstance(cell.font.color.rgb, str):
                st.append(f'color:#{cell.font.color.rgb[-6:]}')
            if cell.font and cell.font.sz and cell.font.sz > 13:
                st.append(f'font-size:{min(cell.font.sz, 20)*1.0}px')
            if status_colors and isinstance(v, str) and v in STATUS_COLORS:
                bg, fg = STATUS_COLORS[v]
                st += [f'background:#{bg}', f'color:#{fg}', 'font-weight:700']
            cells.append(f'<td style="{";".join(st)}">{E(v)}</td>')
        rows.append('<tr>' + ''.join(cells) + '</tr>')
    colgroup = ''
    if col_w:
        colgroup = '<colgroup><col style="width:34px">' + ''.join(f'<col style="width:{w}px">' for w in col_w) + '</colgroup>'
    return (f'<div class="xwin"><div class="xbar"><i></i><i></i><i></i><span>{E(title or os.path.basename(xlsx_recalc))}</span></div>'
            f'<table class="xg">{colgroup}{"".join(rows)}</table><div class="xtabs">{tabs}</div></div>')


BASE = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:W;height:H;overflow:hidden;font-family:'Inter',sans-serif;background:var(--bg);color:var(--ink)}
.hd{font-family:var(--head);font-weight:var(--hw);letter-spacing:-0.01em;line-height:1.03}
.pg{background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.22),0 8px 18px rgba(0,0,0,.12);position:absolute;background-size:cover;background-position:top center;border-radius:2px}
.chip{display:inline-block;padding:10px 20px;border-radius:40px;background:var(--soft);color:var(--accent);font-weight:600;font-size:20px;margin:0 10px 10px 0;letter-spacing:.02em}
.kick{font-size:20px;letter-spacing:.28em;text-transform:uppercase;color:var(--accent);font-weight:600}
.photo{background-size:cover;background-position:center;position:absolute}
.xwin{background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.25);font-size:13px}
.xbar{height:34px;background:#1E6E43;display:flex;align-items:center;gap:7px;padding:0 14px;color:#fff;font-weight:600;font-size:13px}
.xbar i{width:11px;height:11px;border-radius:50%;background:rgba(255,255,255,.55);display:inline-block}
.xbar span{margin-left:12px}
.xg{border-collapse:collapse;width:100%;table-layout:fixed}
.xg td,.xg th{border:1px solid #E2E2E2;padding:5px 7px;height:28px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:13px;color:#222}
.xg th.xc,.xg td.xr{background:#F3F3F3;color:#888;font-weight:500;text-align:center;font-size:11px;width:34px}
.xtabs{display:flex;gap:2px;background:#F3F3F3;padding:6px 10px;border-top:1px solid #ddd}
.xt{padding:4px 12px;font-size:12px;color:#666;border-radius:4px}
.xt.on{background:#fff;color:#1E6E43;font-weight:700;box-shadow:0 1px 2px rgba(0,0,0,.15)}
.badge{position:absolute;border-radius:50%;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;letter-spacing:.06em;text-transform:uppercase;line-height:1.2}
.ftype{display:flex;align-items:center;gap:14px;background:#fff;border-radius:14px;padding:16px 22px;box-shadow:0 10px 30px rgba(0,0,0,.12);font-size:19px;font-weight:600}
.ftype b{display:inline-flex;width:58px;height:58px;border-radius:10px;color:#fff;align-items:center;justify-content:center;font-size:15px;letter-spacing:.04em}
.tab{position:absolute;background:#1b1b1b;border-radius:38px;padding:22px;box-shadow:0 40px 80px rgba(0,0,0,.35)}
.tab .scr{width:100%;height:100%;background-size:cover;background-position:top;border-radius:14px}
"""


ICON_DIR = os.path.join(os.path.dirname(__file__), 'icons')

# Shop name shown in the logo on every preview image. Change it once here (or set SHOP_BRAND) and rebuild.
BRAND = os.environ.get('SHOP_BRAND', 'The Planner Library')
BRAND_SUB = os.environ.get('SHOP_BRAND_SUB', 'Printable systems for real life')

PRODUCT_ICONS = {
    1: ['home', 'checklist', 'calendar-week', 'sparkles', 'bucket-droplet', 'wash-machine', 'clock', 'trophy'],
    2: ['box', 'trash', 'heart', 'checklist', 'calendar-event', 'sparkles', 'recycle', 'gift'],
    3: ['truck', 'box', 'key', 'map-pin', 'checklist', 'calendar', 'home-move', 'tool'],
    4: ['home', 'tool', 'bolt', 'droplet', 'flame', 'calendar-repeat', 'file-certificate', 'shield-check'],
    5: ['first-aid-kit', 'phone', 'users', 'shield-check', 'file-text', 'heartbeat', 'map-pin', 'lock'],
    6: ['dog', 'bone', 'calendar', 'heartbeat', 'home', 'checklist', 'paw', 'clock'],
    7: ['dog', 'puzzle', 'ball-tennis', 'brain', 'paw', 'clock', 'star', 'cards'],
    8: ['cat', 'puzzle', 'feather', 'paw', 'home', 'brain', 'star', 'cards'],
    9: ['paw', 'phone', 'first-aid-kit', 'home', 'key', 'pill', 'calendar', 'clipboard-list'],
    10: ['chef-hat', 'salad', 'calendar-week', 'shopping-cart', 'fridge', 'clock', 'list-check', 'flame'],
    11: ['fridge', 'snowflake', 'box', 'list-check', 'calendar-due', 'shopping-cart', 'chart-pie', 'tag'],
    12: ['shopping-cart', 'receipt', 'coin', 'chart-bar', 'tag', 'calendar', 'pig-money', 'list-check'],
    13: ['wallet', 'coin', 'chart-pie', 'calendar-dollar', 'receipt', 'pig-money', 'file-invoice', 'target'],
    14: ['chart-line', 'coin', 'target', 'calendar', 'trophy', 'credit-card', 'flag', 'trending-down'],
    15: ['pig-money', 'target', 'trophy', 'chart-bar', 'coin', 'calendar', 'star', 'gift'],
    16: ['briefcase', 'file-text', 'mail', 'user-check', 'calendar', 'clipboard-list', 'signature', 'folders'],
    17: ['briefcase', 'clock', 'file-invoice', 'chart-bar', 'calendar', 'users', 'list-check', 'coin'],
    18: ['building-store', 'list-numbers', 'clipboard-check', 'users', 'settings', 'file-text', 'chart-dots', 'shield-check'],
    19: ['shopping-bag', 'rocket', 'chart-line', 'mail', 'bulb', 'target', 'calendar', 'tag'],
    20: ['refresh', 'video', 'microphone', 'article', 'photo', 'calendar', 'share', 'bulb'],
    21: ['video', 'camera', 'briefcase', 'mail', 'file-invoice', 'user-star', 'calendar', 'chart-bar'],
    22: ['briefcase', 'search', 'file-cv', 'calendar', 'mail', 'target', 'chart-bar', 'users'],
    23: ['message-circle', 'user-check', 'bulb', 'list-check', 'star', 'cards', 'target', 'notes'],
    24: ['file-cv', 'trophy', 'chart-line', 'pencil', 'star', 'target', 'list-check', 'briefcase'],
    25: ['school', 'book', 'calendar', 'clock', 'brain', 'chart-bar', 'cards', 'pencil'],
    26: ['language', 'message-circle', 'book', 'headphones', 'microphone', 'cards', 'calendar', 'pencil'],
    27: ['book', 'bookmark', 'star', 'books', 'calendar', 'heart', 'coffee', 'notes'],
    28: ['plane', 'map', 'luggage', 'camera', 'wallet', 'calendar', 'list-check', 'map-pin'],
    29: ['heart', 'diamond', 'flower', 'calendar-heart', 'users', 'cake', 'gift', 'list-check'],
    30: ['car', 'gas-station', 'tool', 'calendar', 'receipt', 'gauge', 'shield-check', 'file-text'],
}

# keyword -> icon, used to give every list item a matching icon
KEYWORD_ICONS = [
    (('spreadsheet', 'excel', 'sheets', 'tracker', 'workbook', 'dashboard', 'xlsx'), 'table'),
    (('budget', 'money', 'cost', 'expense', 'price', 'spend', 'savings', 'saving', 'debt', 'income', 'bill', 'fee', 'paid', 'payment'), 'coin'),
    (('calendar', 'schedule', 'monthly', 'weekly', 'daily', 'countdown', 'timeline', 'date', 'year', 'day'), 'calendar'),
    (('checklist', 'check', 'list', 'to-do', 'todo', 'tasks'), 'list-check'),
    (('word', 'docx', 'editable', 'edit'), 'pencil'),
    (('guide', 'quick-start', 'instructions', 'manual', 'handbook'), 'book'),
    (('card', 'cards', 'deck', 'flashcard'), 'cards'),
    (('fillable', 'digital', 'tablet', 'ipad', 'goodnotes'), 'device-tablet'),
    (('print', 'printable', 'letter', 'a4'), 'printer'),
    (('chart', 'progress', 'graph', 'report', 'analysis'), 'chart-bar'),
    (('goal', 'target', 'plan', 'planner', 'strategy'), 'target'),
    (('contact', 'phone', 'call', 'emergency'), 'phone'),
    (('email', 'mail', 'message', 'pitch', 'outreach'), 'mail'),
    (('guest', 'client', 'family', 'team', 'people', 'group', 'vendor'), 'users'),
    (('journal', 'notes', 'reflection', 'review', 'log', 'record'), 'notes'),
    (('time', 'routine', 'clock', 'hour', 'minute'), 'clock'),
    (('idea', 'prompt', 'tips', 'example', 'framework'), 'bulb'),
    (('safety', 'secure', 'protect', 'insurance', 'warranty'), 'shield-check'),
    (('home', 'house', 'room', 'kitchen'), 'home'),
    (('photo', 'image', 'picture'), 'photo'),
]


def icon_svg(name, size=28, color='currentColor', sw=1.8):
    p = os.path.join(ICON_DIR, name + '.svg')
    if not os.path.exists(p):
        p = os.path.join(ICON_DIR, 'circle-check.svg')
    s = open(p).read()
    s = s[s.index('<svg'):]
    s = s.replace('width="24"', f'width="{size}"', 1).replace('height="24"', f'height="{size}"', 1)
    s = s.replace('stroke="currentColor"', f'stroke="{color}"', 1).replace('stroke-width="2"', f'stroke-width="{sw}"', 1)
    return ' '.join(s.split())


def pick_icon(text, fallback, i=0):
    t = ' ' + text.lower() + ' '
    for keys, ic in KEYWORD_ICONS:
        for k in keys:
            if f' {k}' in t or f'{k} ' in t or f'-{k}' in t:
                return ic
    return fallback[i % len(fallback)]


def short(text, n=34):
    import re
    t = re.sub(r'\s*\([^)]*\)', '', str(text)).strip()
    t = t.split(' — ')[0].split(': ')[0]
    return t if len(t) <= n else t[:n - 1].rsplit(' ', 1)[0] + '…'


def split_stat(s):
    """'22 templates' -> ('22', 'templates'); 'Fillable PDF' -> (None, 'Fillable PDF')."""
    import re
    m = re.match(r'^([0-9][0-9,+]*)[\s-]+(.*)$', s.strip())
    return (m.group(1), m.group(2)) if m else (None, s)


def starburst(text, size=200, bg='var(--accent2)', fg='#fff', rot=-12, pts=22):
    import math
    poly = []
    for k in range(pts * 2):
        r = 50 if k % 2 == 0 else 42
        a = math.pi * k / pts
        poly.append(f'{50 + r * math.cos(a):.2f},{50 + r * math.sin(a):.2f}')
    return (f'<div class="burst" style="width:{size}px;height:{size}px;transform:rotate({rot}deg)">'
            f'<svg viewBox="0 0 100 100" width="{size}" height="{size}"><polygon points="{" ".join(poly)}" style="fill:{bg}"/></svg>'
            f'<span style="color:{fg};font-size:{size * 0.115:.0f}px">{text}</span></div>')


def barcode(seed, w=210, h=64):
    import random
    rnd = random.Random(seed)
    bars, x = [], 0
    while x < w:
        bw = rnd.choice([1, 1, 2, 2, 3, 4])
        if rnd.random() > 0.42:
            bars.append(f'<rect x="{x}" y="0" width="{bw}" height="{h}"/>')
        x += bw + rnd.choice([1, 1, 2])
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="#111">{"".join(bars)}</svg>'


def seal(num, icon, size=190, ring='#fff', fg='var(--accent)', text=None, style=''):
    text = (text or f'{BRAND} · {BRAND_SUB} · ').upper()
    r = 38
    return (f'<div class="seal" style="width:{size}px;height:{size}px;{style}">'
            f'<svg viewBox="0 0 100 100" width="{size}" height="{size}"><defs><path id="sc{num}" d="M50,50 m-{r},0 a{r},{r} 0 1,1 {2 * r},0 a{r},{r} 0 1,1 -{2 * r},0"/></defs>'
            f'<circle cx="50" cy="50" r="49" fill="{ring}"/><circle cx="50" cy="50" r="45.5" fill="none" stroke="{fg}" stroke-width="0.8"/>'
            f'<circle cx="50" cy="50" r="30" fill="{fg}"/>'
            f'<text style="font:700 6.3px Inter;letter-spacing:1.1px;fill:{fg}"><textPath href="#sc{num}" textLength="{2 * 3.14159 * r - 4:.1f}">{E(text)}</textPath></text></svg>'
            f'<div class="seal-in">{icon_svg(icon, size * 0.2, "#fff", 1.7)}<b style="font-size:{size * 0.085:.0f}px">No.{num:02d}</b></div></div>')


def lockup(num, light=True, scale=1.0):
    c = '#fff' if light else 'var(--ink)'
    s = scale
    return (f'<div class="lock" style="color:{c}"><div class="mono" style="width:{54 * s}px;height:{54 * s}px;font-size:{24 * s}px;'
            f'border-color:{c}">{"".join(w[0] for w in BRAND.split()[-2:]).upper()}</div>'
            f'<div><div style="font-size:{19 * s}px;font-weight:800;letter-spacing:.16em;text-transform:uppercase">{E(BRAND)}</div>'
            f'<div style="font-size:{13 * s}px;letter-spacing:.22em;text-transform:uppercase;opacity:.75;margin-top:{4 * s}px">{E(BRAND_SUB)}</div></div></div>')


MAG_CSS = """
.burst{position:absolute;display:flex;align-items:center;justify-content:center;filter:drop-shadow(0 10px 18px rgba(0,0,0,.28))}
.burst>svg{position:absolute;inset:0}
.burst span{position:relative;font-weight:900;text-align:center;line-height:1.05;letter-spacing:.04em;text-transform:uppercase;font-family:Inter}
.seal{position:absolute;filter:drop-shadow(0 12px 24px rgba(0,0,0,.3))}
.seal>svg{position:absolute;inset:0}
.seal-in{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;gap:2px}
.seal-in b{font-family:Inter;font-weight:800;letter-spacing:.08em}
.lock{display:flex;align-items:center;gap:16px;font-family:Inter}
.mono{border:3px solid;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:900;letter-spacing:.02em;font-family:var(--head)}
.mast{position:absolute;left:0;right:0;top:0;height:104px;display:flex;align-items:center;justify-content:space-between;padding:0 64px;font-family:Inter;z-index:40}
.mast .mid{font-size:17px;letter-spacing:.34em;text-transform:uppercase;font-weight:700}
.mast .rt{font-size:15px;letter-spacing:.2em;text-transform:uppercase;font-weight:700;text-align:right;line-height:1.5}
.strip{position:absolute;left:0;right:0;height:12px;background:repeating-linear-gradient(90deg,var(--accent) 0 140px,var(--accent2) 140px 280px,var(--ink) 280px 420px)}
.cl{display:flex;gap:16px;align-items:center}
.cl .num{font-family:var(--head);font-weight:var(--hw);font-size:76px;line-height:.9;color:var(--accent2)}
.cl .lab{font-size:18px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;line-height:1.25}
.cl .ic{width:76px;height:76px;border-radius:50%;background:var(--accent2);display:flex;align-items:center;justify-content:center;flex:none}
.note{position:absolute;background:#FFF3A8;color:#2B2B2B;font-family:'Caveat';font-weight:700;line-height:1.05;padding:30px 28px 24px;box-shadow:0 18px 30px rgba(0,0,0,.25);z-index:35}
.note:before{content:'';position:absolute;top:-16px;left:50%;width:120px;height:34px;margin-left:-60px;background:rgba(255,255,255,.55);transform:rotate(-3deg);box-shadow:0 1px 3px rgba(0,0,0,.1)}
.band{position:absolute;left:0;right:0;bottom:0;background:var(--bg);display:flex;align-items:center;gap:26px;padding:0 56px;z-index:30;border-top:6px solid var(--accent)}
.feat{display:flex;align-items:center;gap:12px;flex:1;min-width:0}
.feat i{width:56px;height:56px;border-radius:14px;background:var(--soft);display:flex;align-items:center;justify-content:center;flex:none}
.feat span{font-size:16px;font-weight:700;line-height:1.2;color:var(--ink);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.fb{display:inline-flex;align-items:center;justify-content:center;height:40px;padding:0 12px;border-radius:7px;color:#fff;font-weight:800;font-size:15px;letter-spacing:.06em;font-family:Inter}
.bc{display:flex;flex-direction:column;align-items:center;background:#fff;padding:8px 10px 4px;border-radius:4px;flex:none}
.bc small{font:700 11px Inter;letter-spacing:.3em;color:#111;margin-top:2px}
.pill{display:inline-flex;align-items:center;gap:10px;padding:10px 20px;border-radius:40px;font-weight:800;font-size:17px;letter-spacing:.16em;text-transform:uppercase}
.card{background:#fff;border-radius:18px;box-shadow:0 14px 34px rgba(0,0,0,.09)}
.ann{position:absolute;display:flex;align-items:center;gap:12px;background:#fff;border-radius:40px;padding:10px 20px 10px 10px;box-shadow:0 12px 28px rgba(0,0,0,.16);font-weight:700;font-size:18px;z-index:30;white-space:nowrap}
.ann i{width:42px;height:42px;border-radius:50%;background:var(--accent);display:flex;align-items:center;justify-content:center}
.zoom{position:absolute;border-radius:50%;border:10px solid #fff;box-shadow:0 26px 50px rgba(0,0,0,.3);background-repeat:no-repeat;z-index:25}
.glass{background:rgba(255,255,255,.14);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.3);border-radius:18px}
.dots{position:absolute;inset:0;background-image:radial-gradient(color-mix(in srgb,var(--accent) 22%,transparent) 1.6px,transparent 1.6px);background-size:30px 30px}
.tick{display:flex;gap:14px;align-items:flex-start}
.tick i{width:40px;height:40px;border-radius:10px;background:var(--soft);display:flex;align-items:center;justify-content:center;flex:none}
"""

FB_COLORS = {'PDF': '#C8463B', 'DOCX': '#2B5797', 'XLSX': '#1E6E43', 'A4': '#C8463B', 'ZIP': '#555', 'GSHEET': '#188038'}


class Previews:
    def __init__(self, product, theme, photos, cover_pdf, page_nums, stats, included, headline=None, sub=None,
                 xlsx_mock=None, card_pages=None, extra_css='', labels=None, xlsx_slides=None):
        self.p, self.t, self.photos = product, theme, photos
        self.cover_pdf, self.page_nums = cover_pdf, page_nums
        self.stats, self.included = stats, included
        self.headline = headline or product.title
        self.sub = sub or product.tagline
        self.xlsx_mock = xlsx_mock
        self.xlsx_slides = xlsx_slides or []
        self.labels = labels or {}
        self.extra_css = extra_css
        self.dir = os.path.join(BUILD, 'preview', product.folder)
        os.makedirs(self.dir, exist_ok=True)

    def _doc(self, body, w=1920, h=1080, css=''):
        t = self.t
        fonts = font_faces({t.head, t.body, 'Inter', 'Caveat'})
        hw = t.head_weight
        v = (f":root{{--bg:{t.paper};--ink:{t.ink};--accent:{t.accent};--accent2:{t.accent2};--soft:{t.soft};--muted:{t.muted};--line:{t.line};"
             f"--head:'{t.head}';--body:'{t.body}';--hw:{hw}}}")
        return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{fonts}{v}{BASE.replace("W", f"{w}px").replace("H", f"{h}px")}{MAG_CSS}{css}{self.extra_css}</style></head>'
                f'<body>{body}</body></html>')

    # ------------------------------------------------------------------ data
    def _sales(self):
        import json
        q = os.path.join(BUILD, 'qa', f'{self.p.num:02d}.json')
        try:
            return json.load(open(q))['info'].get('sales') or {}
        except Exception:
            return {}

    def _counts(self):
        import glob
        import pymupdf
        d = self.p.dir
        with pymupdf.open(self.cover_pdf) as doc:
            pages = doc.page_count
        pdfs = glob.glob(os.path.join(d, '**', '*.pdf'), recursive=True)
        return dict(pages=pages, pdf=len(pdfs), docx=len(glob.glob(os.path.join(d, '**', '*.docx'), recursive=True)),
                    xlsx=len(glob.glob(os.path.join(d, 'SPREADSHEETS', '*.xlsx'))), fillable=any('FILLABLE' in f for f in pdfs),
                    gsheet=bool(glob.glob(os.path.join(d, 'SPREADSHEETS', '*GOOGLE*'))))

    def build(self):
        import glob
        out = os.path.join(self.p.dir, 'PREVIEW_IMAGES')
        os.makedirs(out, exist_ok=True)
        for f in glob.glob(os.path.join(out, '*.jpg')):
            os.remove(f)
        pages = [1] + list(self.page_nums)
        imgs = thumbs(self.cover_pdf, os.path.join(self.dir, 'th'), sorted(set(pages)), res=150)
        th = {p: 'file://' + i for p, i in zip(sorted(set(pages)), imgs)}
        cov = th[1]
        inner = [th[p] for p in self.page_nums]
        while len(inner) < 8:
            inner += inner[:8 - len(inner)]
        P = [photo_url(k, hi=True) for k in self.photos]
        while len(P) < 3:
            P.append(P[0])
        t, n, cap = self.t, self.p.num, self.labels
        S = self._sales()
        C = self._counts()
        icons = PRODUCT_ICONS.get(n, ['star', 'check', 'calendar', 'notes', 'bulb', 'target', 'heart', 'book'])
        benefits = S.get('benefits') or self.included
        hooks = S.get('hooks') or [self.sub]
        how = S.get('how') or []
        jobs = []
        ratio = 1.294
        hl = self.headline
        hsize = 104 if len(hl) <= 26 else 92 if len(hl) <= 34 else 80 if len(hl) <= 42 else 70

        def add(name, body, w=1920, h=1080, css=''):
            hp = os.path.join(self.dir, name + '.html')
            open(hp, 'w').write(self._doc(body, w, h, css))
            jobs.append({'html': hp, 'png': os.path.join(out, name + '.jpg'), 'w': w, 'h': h, 'scale': 1, 'wait': 400})

        files = self.labels.get('files') or [('PDF', 'Printable PDF — US Letter'), ('PDF', 'Printable PDF — A4'), ('DOCX', 'Editable Word files')] + ([('XLSX', 'Excel & Google Sheets tracker')] if C['xlsx'] else [])
        ftypes = []
        for lab, _ in files:
            if lab not in ftypes:
                ftypes.append(lab)
        if C['fillable'] and 'FILLABLE' not in ftypes:
            ftypes.append('FILLABLE')
        fbadges = ''.join(f'<span class="fb" style="background:{FB_COLORS.get(x, "#555")}">{x}</span>' for x in ftypes)
        edition = f'No. {n:02d} &nbsp;·&nbsp; {E(self.p.category)} Edition'

        def statlines(items, light=True, k=4):
            h = ''
            for i, s in enumerate(items[:k]):
                num, lab = split_stat(s)
                if num:
                    h += f'<div class="cl"><div class="num">{E(num)}</div><div class="lab">{E(lab)}</div></div>'
                else:
                    h += f'<div class="cl"><div class="ic">{icon_svg(pick_icon(s, icons, i), 38, "#fff")}</div><div class="lab">{E(s)}</div></div>'
            return h

        feats = ''.join(f'<div class="feat"><i>{icon_svg(pick_icon(x, icons, i), 30, t.accent)}</i><span>{E(short(x, 40))}</span></div>' for i, x in enumerate(self.included[:5]))
        scale_note = 26 if len(hooks[0]) < 30 else 23 if len(hooks[0]) < 44 else 20 if len(hooks[0]) < 60 else 14

        # 01 cover — magazine ---------------------------------------------------
        add('01_cover', f"""
<div class="photo" style="inset:0;background-image:url('{P[0]}')"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,color-mix(in srgb,var(--ink) 94%,transparent) 0%,color-mix(in srgb,var(--ink) 86%,transparent) 40%,color-mix(in srgb,var(--ink) 25%,transparent) 68%,rgba(0,0,0,.05) 100%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:230px;background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,0))"></div>
<div class="strip" style="top:0"></div>
<div class="mast" style="top:12px;color:#fff;border-bottom:1px solid rgba(255,255,255,.28)">{lockup(n)}<div class="mid">{edition}</div>
<div class="rt">Printable &nbsp;·&nbsp; {'Fillable' if C['fillable'] else 'Digital'} &nbsp;·&nbsp; Editable<br><span style="opacity:.7">Instant digital download</span></div></div>
<div id="lcol" style="position:absolute;left:64px;top:140px;width:860px;color:#fff;z-index:20">
<div class="pill" style="background:var(--accent2);color:#fff">{icon_svg(icons[0], 24, '#fff', 2)}{E(self.p.category)}</div>
<div id="hl" class="hd" style="font-size:{hsize}px;margin:24px 0 18px;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.3)">{E(hl)}</div>
<div style="width:150px;height:8px;background:var(--accent2);margin-bottom:22px"></div>
<div style="font-size:25px;line-height:1.42;opacity:.92;max-width:800px">{E(self.sub)}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px 34px;margin-top:34px">{statlines(self.stats)}</div>
<div style="margin-top:30px;padding-top:16px;border-top:1px solid rgba(255,255,255,.3);font-size:17px;line-height:1.5;max-width:820px"><b style="color:var(--accent2);letter-spacing:.2em">INSIDE &nbsp;</b>{' &nbsp;·&nbsp; '.join(E(short(x, 34)) for x in self.included[5:9] or self.included[:4])}</div></div>
<div class="pg" style="left:1340px;top:250px;width:390px;height:{390 * ratio}px;background-image:url('{inner[1]}');transform:rotate(9deg);z-index:11"></div>
<div class="pg" style="left:1250px;top:215px;width:410px;height:{410 * ratio}px;background-image:url('{inner[0]}');transform:rotate(3deg);z-index:12"></div>
<div class="pg" style="left:1060px;top:180px;width:440px;height:{440 * ratio}px;background-image:url('{cov}');transform:rotate(-4deg);z-index:13;outline:8px solid #fff"></div>
<div class="tab" style="left:1590px;top:560px;width:300px;height:{300 * ratio + 44}px;transform:rotate(6deg);z-index:14;padding:14px;border-radius:30px"><div class="scr" style="background-image:url('{inner[2]}');border-radius:12px"></div></div>
<div style="position:absolute;left:1640px;top:120px;z-index:20">{starburst('Instant<br>download', 190, rot=-10).replace('position:absolute;', 'position:relative;')}</div>
<div class="note" style="left:960px;top:690px;width:300px;font-size:{scale_note + 14}px;transform:rotate(-5deg)">{E(hooks[0])}</div>
<div class="band" style="height:150px">{feats}<div style="display:flex;flex-direction:column;gap:8px;align-items:flex-end;flex:none"><div style="display:flex;gap:6px">{fbadges}</div>
<div style="font:700 13px Inter;letter-spacing:.2em;color:var(--muted)">US LETTER + A4</div></div>
<div class="bc">{barcode(n)}<small>PL-{n:04d}</small></div></div>
<div style="position:absolute;left:990px;top:110px;z-index:36">{seal(n, icons[0], 150, style='position:relative')}</div>
<script>document.fonts.ready.then(()=>{{const c=document.getElementById('lcol'),h=document.getElementById('hl');let s=parseFloat(h.style.fontSize);
while(c.getBoundingClientRect().bottom>912&&s>48){{s-=2;h.style.fontSize=s+'px';}}}});</script>""")

        # 02 what's included -------------------------------------------------------
        tiles = [(C['pages'], 'page main PDF', 'file-text'), (C['pdf'], 'PDF files', 'printer'), (C['docx'], 'editable Word files', 'pencil')]
        tiles.append((C['xlsx'], 'spreadsheets', 'table') if C['xlsx'] else (len(self.included), 'components', 'box'))
        tileh = ''.join(f'<div style="flex:1;display:flex;align-items:center;gap:16px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:16px;padding:14px 20px">'
                        f'{icon_svg(ic, 40, "#fff", 1.6)}<div><div class="hd" style="font-size:46px;color:#fff;line-height:1">{v}</div><div style="font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.85">{E(l)}</div></div></div>'
                        for v, l, ic in tiles)
        gp = ''.join(f'<div style="position:relative"><div style="width:196px;height:{196 * ratio}px;background:#fff url(\'{u}\') top/cover;box-shadow:0 12px 26px rgba(0,0,0,.18);border-radius:3px"></div>'
                     f'<div style="position:absolute;top:-14px;left:-14px;width:40px;height:40px;border-radius:50%;background:var(--accent2);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:17px;box-shadow:0 4px 10px rgba(0,0,0,.2)">{i + 1:02d}</div>'
                     f'<div style="font-size:15px;margin-top:10px;font-weight:700;width:196px;line-height:1.25;height:38px;overflow:hidden">{E(cap.get(self.page_nums[i], "") if i < len(self.page_nums) else "")}</div></div>'
                     for i, u in enumerate(inner[:8]))
        incl = ''.join(f'<div class="tick" style="margin-bottom:12px"><i>{icon_svg(pick_icon(x, icons, i), 24, t.accent)}</i><span style="font-size:19px;line-height:1.3;padding-top:7px">{E(x)}</span></div>' for i, x in enumerate(self.included[:12]))
        add('02_whats_included', f"""
<div style="position:absolute;left:0;right:0;top:0;height:330px;background:var(--accent)"></div>
<div class="dots" style="opacity:.35;height:330px"></div>
<div class="mast" style="color:#fff">{lockup(n, scale=.85)}<div class="mid">What's inside the download</div><div style="display:flex;gap:6px">{fbadges}</div></div>
<div style="position:absolute;left:64px;top:110px;right:64px;color:#fff"><div class="hd" style="font-size:54px;color:#fff">{E(hl)}</div>
<div style="display:flex;gap:18px;margin-top:22px">{tileh}</div></div>
<div style="position:absolute;left:80px;top:372px;width:900px;display:grid;grid-template-columns:repeat(4,196px);gap:30px 34px">{gp}</div>
<div class="card" style="position:absolute;left:1050px;top:370px;width:810px;bottom:110px;padding:30px 36px;overflow:hidden">
<div class="kick" style="margin-bottom:18px">Everything included</div><div style="column-count:{2 if len(self.included) > 7 else 1};column-gap:30px">{incl}</div>
<div style="position:absolute;left:36px;right:36px;bottom:24px;display:flex;flex-wrap:wrap;gap:8px">{''.join(f'<span class="chip" style="font-size:15px;padding:7px 14px;margin:0;background:var(--accent);color:#fff">{E(s)}</span>' for s in self.stats[:4])}</div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:80px;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:center;gap:46px;font-size:18px;font-weight:700;letter-spacing:.12em;text-transform:uppercase">
<span style="display:flex;gap:10px;align-items:center">{icon_svg('cloud-download', 26, '#fff')}Instant download</span><span style="display:flex;gap:10px;align-items:center">{icon_svg('printer', 26, '#fff')}Print at home</span>
<span style="display:flex;gap:10px;align-items:center">{icon_svg('device-tablet', 26, '#fff')}Use on tablet</span><span style="display:flex;gap:10px;align-items:center">{icon_svg('ruler-2', 26, '#fff')}US Letter + A4</span>
<span style="display:flex;gap:10px;align-items:center">{icon_svg('pencil', 26, '#fff')}Editable files</span></div>""")

        # 03 inside pages ------------------------------------------------------------
        a, b = inner[2], inner[3]
        la = cap.get(self.page_nums[2], '') if len(self.page_nums) > 3 else ''
        lb = cap.get(self.page_nums[3], '') if len(self.page_nums) > 3 else ''
        bl = ''.join(f'<div class="tick" style="margin-bottom:14px"><i>{icon_svg(pick_icon(x, icons, i + 2), 24, t.accent)}</i><span style="font-size:20px;line-height:1.3;padding-top:7px;font-weight:600">{E(x)}</span></div>' for i, x in enumerate(benefits[:6]))
        anns = [('Generous writing space', 'writing'), ('US Letter + A4 sizes', 'ruler-2')]
        anns.insert(1, ('Fillable on tablet or computer', 'device-tablet') if C['fillable'] else ('Editable Word version', 'pencil'))
        add('03_inside_pages', f"""
<div style="position:absolute;inset:0;background:var(--soft)"></div><div class="dots"></div>
<div class="mast" style="color:var(--ink)">{lockup(n, light=False, scale=.8)}<div class="mid" style="color:var(--accent)">A look inside</div><div class="rt" style="color:var(--muted)">{edition}</div></div>
<div style="position:absolute;left:64px;top:130px;width:560px">
<div class="hd" style="font-size:56px;margin-bottom:16px">Real pages. Real structure. Zero filler.</div>
<div style="font-size:21px;line-height:1.5;color:var(--muted);margin-bottom:26px">Every page is designed to be used — clear sections, completed examples and room to write.</div>{bl}
<div style="display:flex;gap:14px;margin-top:22px">{''.join(f'<div class="card" style="flex:1;padding:14px 16px;display:flex;gap:10px;align-items:center">{icon_svg(ic, 30, t.accent)}<div><div class="hd" style="font-size:30px;line-height:1">{v}</div><div style="font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)">{l}</div></div></div>' for v, l, ic in [(C['pages'], 'pages', 'file-text'), (C['docx'], 'Word files', 'pencil'), (C['pdf'], 'PDFs', 'printer')])}</div></div>
<div class="pg" style="left:690px;top:140px;width:540px;height:{540 * ratio}px;background-image:url('{a}');transform:rotate(-1.5deg)"></div>
<div class="pg" style="left:1290px;top:160px;width:540px;height:{540 * ratio}px;background-image:url('{b}');transform:rotate(1.5deg)"></div>
<div class="zoom" style="left:1090px;top:500px;width:310px;height:310px;background-image:url('{a}');background-size:1250px auto;background-position:4% 3%"></div>
<div style="position:absolute;left:690px;top:{140 + 540 * ratio + 22}px;font-size:18px;font-weight:800;color:var(--ink)">{icon_svg('arrow-right', 18, t.accent)} {E(la)}</div>
<div style="position:absolute;left:1290px;top:{160 + 540 * ratio + 16}px;font-size:18px;font-weight:800;color:var(--ink)">{icon_svg('arrow-right', 18, t.accent)} {E(lb)}</div>
<div class="ann" style="left:1450px;top:120px"><i>{icon_svg(anns[0][1], 24, '#fff')}</i>{anns[0][0]}</div>
<div class="ann" style="left:1450px;top:520px"><i>{icon_svg(anns[1][1], 24, '#fff')}</i>{anns[1][0]}</div>
<div class="ann" style="left:660px;top:840px"><i>{icon_svg(anns[2][1], 24, '#fff')}</i>{anns[2][0]}</div>
<div style="position:absolute;left:1700px;top:820px">{starburst(f'{C["pages"]}<br>pages', 170, rot=8).replace('position:absolute;', 'position:relative;')}</div>""")

        # 04 in use --------------------------------------------------------------------
        steps = ''.join(f'<div class="glass" style="display:flex;gap:16px;align-items:center;padding:14px 18px;margin-bottom:12px"><div style="width:44px;height:44px;border-radius:50%;background:var(--accent2);color:#fff;font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center;flex:none">{i + 1}</div>'
                        f'<div style="font-size:19px;line-height:1.3;font-weight:600">{E(short(x, 70))}</div></div>' for i, x in enumerate(how[:4]))
        add('04_in_use', f"""
<div class="photo" style="inset:0;background-image:url('{P[1]}')"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.5) 42%,rgba(0,0,0,.05) 75%)"></div>
<div class="mast" style="color:#fff">{lockup(n, scale=.85)}<div class="mid">How it works</div><div class="rt">{edition}</div></div>
<div style="position:absolute;left:64px;top:140px;width:700px;color:#fff">
<div class="pill" style="background:#fff;color:var(--accent)">{icon_svg('device-tablet', 22, t.accent, 2)}Print it or go digital</div>
<div class="hd" style="font-size:62px;margin:20px 0 18px;color:#fff">{E(self.labels.get('use_head', 'Made for real, everyday use'))}</div>
<div style="font-size:22px;line-height:1.5;opacity:.92;margin-bottom:26px">{E(self.labels.get('use_sub', 'Print the pages you need, use the editable files on your computer, or annotate the PDF on a tablet.'))}</div>{steps}
<div style="display:flex;gap:8px;margin-top:20px;align-items:center">{fbadges}<span style="font:700 14px Inter;letter-spacing:.18em;margin-left:10px;opacity:.85">US LETTER + A4</span></div></div>
<div class="tab" style="left:1250px;top:170px;width:520px;height:{520 * ratio + 44}px;transform:rotate(4deg)"><div class="scr" style="background-image:url('{inner[4]}')"></div></div>
<div class="pg" style="left:960px;top:360px;width:390px;height:{390 * ratio}px;background-image:url('{inner[1]}');transform:rotate(-7deg)"></div>
<div class="ann" style="left:880px;top:180px"><i>{icon_svg('printer', 24, '#fff')}</i>Print at home</div>
<div class="ann" style="left:1520px;top:940px"><i>{icon_svg('device-tablet', 24, '#fff')}</i>Annotate on a tablet</div>
<div class="ann" style="left:900px;top:960px"><i>{icon_svg('pencil', 24, '#fff')}</i>Edit in Word</div>
<div style="position:absolute;left:1690px;top:135px">{seal(n, icons[1], 170, style='position:relative')}</div>""")

        # 05 bundle ----------------------------------------------------------------------
        fan = [cov] + inner[:6]
        fanh = ''.join(f'<div class="pg" style="left:{90 + i * 92}px;top:{300 + abs(i - 3) * 18}px;width:340px;height:{340 * ratio}px;background-image:url(\'{u}\');transform:rotate({(i - 3) * 5}deg);z-index:{10 - abs(i - 3)}"></div>' for i, u in enumerate(fan))
        ft = ''.join(f'<div class="ftype" style="margin-bottom:14px;padding:12px 18px;font-size:18px"><b style="background:{FB_COLORS.get(lab, "#555")};width:52px;height:52px;font-size:13px">{lab}</b>{E(desc)}</div>' for lab, desc in files[:5])
        if self.xlsx_mock:
            xm = f'<div style="position:absolute;left:1010px;top:600px;width:850px;transform:rotate(-1.5deg);z-index:20">{self.xlsx_mock}</div>'
        else:
            pf = ''.join(f'<div class="tick" style="margin-bottom:12px"><i>{icon_svg(pick_icon(x, icons, i + 4), 22, t.accent)}</i><span style="font-size:18px;font-weight:600;padding-top:8px;line-height:1.3">{E(x)}</span></div>' for i, x in enumerate(benefits[5:10]))
            xm = (f'<div class="card" style="position:absolute;left:1160px;top:{250 + 92 * len(files[:5]) + 20}px;width:680px;padding:26px 30px;z-index:20">'
                  f'<div class="kick" style="margin-bottom:16px">Why it works</div>{pf}</div>')
        ftpos = 'top:150px' if self.xlsx_mock else 'top:250px'
        note2 = hooks[1] if len(hooks) > 1 else hooks[0]
        add('05_bundle', f"""
<div class="dots" style="opacity:.6"></div>
<div class="strip" style="bottom:0"></div>
<div class="mast" style="color:var(--ink)">{lockup(n, light=False, scale=.8)}<div class="mid" style="color:var(--accent)">The complete bundle</div><div style="display:flex;gap:6px">{fbadges}</div></div>
<div style="position:absolute;left:70px;top:120px;width:1000px"><div class="hd" style="font-size:{56 if len(hl) <= 40 else 48}px">{E(hl)}</div>
<div style="display:flex;gap:12px;margin-top:16px;flex-wrap:wrap">{''.join(f'<span class="chip" style="font-size:17px;padding:8px 16px">{E(s)}</span>' for s in self.stats[:4])}</div></div>
{fanh}
<div style="position:absolute;left:1160px;{ftpos};width:680px;z-index:30">{ft}</div>{xm}
<div style="position:absolute;left:60px;top:880px;z-index:40">{starburst('Everything<br>in one ZIP', 170, rot=-8).replace('position:absolute;', 'position:relative;')}</div>
<div class="note" style="left:{560 if self.xlsx_mock else 600}px;top:{870 if self.xlsx_mock else 880}px;width:330px;font-size:34px;transform:rotate(3deg)">{E(note2)}</div>""")

        # 06 square ------------------------------------------------------------------------
        sq_feats = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;width:150px;text-align:center"><div style="width:64px;height:64px;border-radius:50%;background:var(--soft);display:flex;align-items:center;justify-content:center">{icon_svg(ic, 32, t.accent)}</div></div>' for ic in icons[:5])
        add('06_thumbnail_square', f"""
<div class="photo" style="left:0;top:0;width:1200px;height:620px;background-image:url('{P[2]}')"></div>
<div style="position:absolute;left:0;top:0;width:1200px;height:620px;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 30%)"></div>
<div class="strip" style="top:0"></div>
<div class="mast" style="top:12px;color:#fff;padding:0 44px">{lockup(n, scale=.8)}<div class="rt">No. {n:02d}<br><span style="opacity:.75">{E(self.p.category)}</span></div></div>
<div style="position:absolute;left:0;top:620px;width:1200px;height:580px;background:var(--bg)"></div>
<div class="pg" style="left:760px;top:300px;width:360px;height:{360 * ratio}px;background-image:url('{inner[0]}');transform:rotate(8deg)"></div>
<div class="pg" style="left:650px;top:250px;width:390px;height:{390 * ratio}px;background-image:url('{cov}');transform:rotate(-3deg);outline:10px solid #fff"></div>
<div style="position:absolute;left:880px;top:120px;z-index:20">{starburst('Instant<br>download', 170, rot=12).replace('position:absolute;', 'position:relative;')}</div>
<div style="position:absolute;left:56px;top:660px;width:560px">
<div class="pill" style="background:var(--accent);color:#fff;font-size:15px;padding:8px 16px">{icon_svg(icons[0], 20, '#fff', 2)}{E(self.p.category)}</div>
<div class="hd" style="font-size:{60 if len(hl) <= 34 else 52 if len(hl) <= 44 else 46}px;margin:16px 0 14px">{E(hl)}</div>
<div style="display:flex;flex-wrap:wrap;gap:8px">{''.join(f'<span class="chip" style="font-size:16px;padding:7px 14px;margin:0">{icon_svg(pick_icon(s, icons, i), 16, t.accent, 2)} {E(s)}</span>' for i, s in enumerate(self.stats[:4]))}</div>
<div style="display:flex;gap:16px;margin-top:22px;font-size:14px;font-weight:800;letter-spacing:.1em;white-space:nowrap;text-transform:uppercase;color:var(--muted)">{''.join(f'<span style="display:flex;gap:6px;align-items:center">{icon_svg(ic, 20, t.accent, 2.2)}{lab}</span>' for ic, lab in [('cloud-download', 'Instant'), ('printer', 'Printable'), ('pencil', 'Editable'), ('ruler-2', 'Letter + A4')])}</div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:120px;border-top:5px solid var(--accent);display:flex;align-items:center;justify-content:space-between;padding:0 40px;background:#fff">
<div style="display:flex;gap:0;margin-left:-40px">{sq_feats}</div><div style="display:flex;gap:5px">{''.join(f'<span class="fb" style="background:{FB_COLORS.get(x, "#555")}">{x}</span>' for x in ftypes if x != 'FILLABLE')}</div></div>
<div style="position:absolute;left:880px;top:820px">{seal(n, icons[0], 150, style='position:relative')}</div>""", 1200, 1200)

        # 07 benefits -------------------------------------------------------------------------
        bcards = ''.join(f'<div class="card" style="padding:22px 22px 20px;display:flex;flex-direction:column;gap:12px">'
                         f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="width:58px;height:58px;border-radius:16px;background:var(--soft);display:flex;align-items:center;justify-content:center">{icon_svg(pick_icon(x, icons, i), 30, t.accent)}</div>'
                         f'<div class="hd" style="font-size:40px;color:color-mix(in srgb,var(--accent) 28%,transparent)">{i + 1:02d}</div></div>'
                         f'<div style="font-size:20px;font-weight:700;line-height:1.28;min-height:78px">{E(x)}</div>'
                         f'<div style="flex:1;min-height:0;border-radius:10px;border:1px solid var(--line);background:#fff url(\'{inner[i % 8]}\') no-repeat;background-size:200% auto;background-position:{"0% 0%" if i % 2 == 0 else "100% 30%"}"></div></div>' for i, x in enumerate(benefits[:10]))
        add('07_benefits', f"""
<div style="position:absolute;inset:0;background:var(--soft)"></div><div class="dots" style="opacity:.6"></div>
<div class="photo" style="left:0;top:0;width:470px;height:1080px;background-image:url('{P[2]}')"></div>
<div style="position:absolute;left:0;top:0;width:470px;height:1080px;background:linear-gradient(0deg,color-mix(in srgb,var(--ink) 92%,transparent) 0%,color-mix(in srgb,var(--ink) 30%,transparent) 55%,rgba(0,0,0,.1) 100%)"></div>
<div style="position:absolute;left:48px;top:48px">{lockup(n, scale=.75)}</div>
<div style="position:absolute;left:48px;bottom:60px;width:380px;color:#fff"><div class="kick" style="color:#fff;opacity:.8">Why you'll use it</div>
<div class="hd" style="font-size:58px;color:#fff;margin:14px 0 18px">10 ways it makes life easier</div>
<div style="font-size:19px;line-height:1.45;opacity:.88">{E(hl)}</div></div>
<div style="position:absolute;left:530px;top:60px;right:60px;bottom:60px;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:1fr 1fr;gap:22px">{bcards}</div>""")

        # 08+ feature slides ----------------------------------------------------------------------
        for k, (kick, head, sub, mock) in enumerate(self.xlsx_slides):
            mh = ''.join(mock) if isinstance(mock, list) else mock
            sheet = 'class="xwin"' in mh
            ticks = [('circle-check', 'Formulas tested'), ('table', 'Sample + blank versions'), ('book', 'Instructions tab included')] if sheet else \
                [('printer', 'US Letter + A4'), ('pencil', 'Editable Word version'), ('circle-check', 'Ready to use today')]
            burst = 'Auto<br>calculates' if sheet else 'Ready<br>to use'
            add(f'{8 + k:02d}_feature_{k + 1}', f"""
<div style="position:absolute;inset:0;background:var(--soft)"></div><div class="dots" style="opacity:.5"></div>
<div class="strip" style="top:0"></div>
<div style="position:absolute;left:64px;top:56px">{lockup(n, light=False, scale=.75)}</div>
<div style="position:absolute;left:64px;top:0;bottom:0;width:440px;display:flex;flex-direction:column;justify-content:center">
<div class="pill" style="background:var(--accent);color:#fff;font-size:15px;align-self:flex-start">{icon_svg('table' if sheet else icons[0], 20, '#fff', 2)}{E(kick)}</div>
<div class="hd" style="font-size:52px;margin:20px 0 22px">{E(head)}</div>
<div style="font-size:21px;line-height:1.5;color:var(--muted);margin-bottom:26px">{E(sub)}</div>
{''.join(f'<div class="tick" style="margin-bottom:10px"><i>{icon_svg(ic, 22, t.accent)}</i><span style="font-size:18px;font-weight:700;padding-top:8px">{lab}</span></div>' for ic, lab in ticks)}</div>
<div style="position:absolute;left:560px;top:50%;transform:translateY(-50%);width:1300px;display:flex;flex-direction:column;gap:36px">{mh}</div>
<div style="position:absolute;right:40px;bottom:30px">{starburst(burst, 150, rot=10).replace('position:absolute;', 'position:relative;')}</div>""")
        run_render(jobs, self.p.folder + '_preview')
        for j in jobs:
            self.p.add_file('PREVIEW_IMAGES/' + os.path.basename(j['png']), 'Promotional image')
        return [j['png'] for j in jobs]
