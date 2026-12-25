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
        fonts = font_faces({t.head, t.body, 'Inter', t.script})
        hw = t.head_weight
        v = (f":root{{--bg:{t.paper};--ink:{t.ink};--accent:{t.accent};--accent2:{t.accent2};--soft:{t.soft};--muted:{t.muted};--line:{t.line};"
             f"--head:'{t.head}';--body:'{t.body}';--hw:{hw}}}")
        return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{fonts}{v}{BASE.replace("W", f"{w}px").replace("H", f"{h}px")}{css}{self.extra_css}</style></head>'
                f'<body>{body}</body></html>')

    def build(self):
        pages = [1] + list(self.page_nums)
        imgs = thumbs(self.cover_pdf, os.path.join(self.dir, 'th'), sorted(set(pages)), res=110)
        th = {p: 'file://' + i for p, i in zip(sorted(set(pages)), imgs)}
        cov = th[1]
        inner = [th[p] for p in self.page_nums]
        P = [photo_url(k, hi=True) for k in self.photos]
        t = self.t
        out = os.path.join(self.p.dir, 'PREVIEW_IMAGES')
        jobs = []

        def add(name, body, w=1920, h=1080, css=''):
            hp = os.path.join(self.dir, name + '.html')
            open(hp, 'w').write(self._doc(body, w, h, css))
            jobs.append({'html': hp, 'png': os.path.join(out, name + '.jpg'), 'w': w, 'h': h, 'scale': 1, 'wait': 300})

        chips = ''.join(f'<span class="chip">{E(s)}</span>' for s in self.stats[:4])
        ratio = 1.294  # letter page h/w
        # 01 cover ---------------------------------------------------------
        add('01_cover', f"""
<div class="photo" style="left:0;top:0;width:1060px;height:1080px;background-image:url('{P[0]}')"></div>
<div style="position:absolute;left:0;top:0;width:1060px;height:1080px;background:linear-gradient(90deg,rgba(0,0,0,0) 60%,{t.paper} 100%)"></div>
<div class="pg" style="left:520px;top:205px;width:430px;height:{430*ratio}px;background-image:url('{inner[0]}');transform:rotate(7deg)"></div>
<div class="pg" style="left:430px;top:175px;width:450px;height:{450*ratio}px;background-image:url('{inner[1]}');transform:rotate(2.5deg)"></div>
<div class="pg" style="left:300px;top:150px;width:470px;height:{470*ratio}px;background-image:url('{cov}');transform:rotate(-3deg)"></div>
<div style="position:absolute;left:1110px;top:0;bottom:0;width:740px;display:flex;flex-direction:column;justify-content:center">
<div class="kick">{E(self.p.category)}</div>
<div class="hd" style="font-size:84px;margin:26px 0 28px">{E(self.headline)}</div>
<div style="font-size:27px;line-height:1.45;color:var(--muted);margin-bottom:36px">{E(self.sub)}</div>
<div>{chips}</div></div>""")
        # 02 included --------------------------------------------------------
        grid_pages = inner[:8]
        cap = self.labels
        gp = ''.join(f'<div style="position:relative"><div style="width:190px;height:{190*ratio}px;background:#fff url(\'{u}\') top/cover;box-shadow:0 12px 28px rgba(0,0,0,.16)"></div>'
                     f'<div style="font-size:15px;margin-top:10px;color:var(--ink);font-weight:600;width:190px">{E(cap.get(self.page_nums[i], ""))}</div></div>'
                     for i, u in enumerate(grid_pages))
        incl = ''.join(f'<div style="display:flex;gap:14px;align-items:flex-start;margin-bottom:13px;font-size:21px;line-height:1.3"><span style="color:var(--accent);font-weight:800">✓</span><span>{E(x)}</span></div>' for x in self.included[:12])
        add('02_whats_included', f"""
<div style="position:absolute;left:90px;top:80px;right:90px"><div class="kick">What's included</div>
<div class="hd" style="font-size:60px;margin-top:14px">Everything you need, ready to print</div></div>
<div style="position:absolute;left:90px;top:270px;width:900px;display:grid;grid-template-columns:repeat(4,190px);gap:34px 30px">{gp}</div>
<div style="position:absolute;left:1120px;top:270px;width:700px;background:#fff;border-radius:22px;padding:44px 46px;box-shadow:0 20px 50px rgba(0,0,0,.08)">{incl}</div>""")
        # 03 inside pages ----------------------------------------------------
        a, b = (inner[2], inner[3]) if len(inner) > 3 else (inner[0], inner[1])
        la = cap.get(self.page_nums[2] if len(inner) > 3 else self.page_nums[0], '')
        lb = cap.get(self.page_nums[3] if len(inner) > 3 else self.page_nums[1], '')
        add('03_inside_pages', f"""
<div style="position:absolute;inset:0;background:var(--soft)"></div>
<div style="position:absolute;left:80px;top:80px;width:560px">
<div class="kick">A look inside</div><div class="hd" style="font-size:58px;margin:16px 0 26px">Real pages, carefully designed</div>
<div style="font-size:23px;line-height:1.5;color:var(--muted)">Generous writing space, clear structure and completed examples — every page is fully usable, nothing is filler.</div>
<div style="margin-top:34px">{chips}</div></div>
<div class="pg" style="left:690px;top:70px;width:560px;height:{560*ratio}px;background-image:url('{a}')"></div>
<div class="pg" style="left:1290px;top:70px;width:560px;height:{560*ratio}px;background-image:url('{b}')"></div>
<div style="position:absolute;left:690px;top:{70+560*ratio+18}px;font-size:17px;font-weight:600;color:var(--ink)">{E(la)}</div>
<div style="position:absolute;left:1290px;top:{70+560*ratio+18}px;font-size:17px;font-weight:600;color:var(--ink)">{E(lb)}</div>""")
        # 04 in use ------------------------------------------------------------
        ph2 = P[1] if len(P) > 1 else P[0]
        tabpage = inner[4] if len(inner) > 4 else inner[0]
        add('04_in_use', f"""
<div class="photo" style="inset:0;background-image:url('{ph2}')"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.66) 0%,rgba(0,0,0,.35) 45%,rgba(0,0,0,0) 75%)"></div>
<div style="position:absolute;left:90px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:center;color:#fff">
<div class="kick" style="color:#fff;opacity:.85">Print it or go digital</div>
<div class="hd" style="font-size:66px;margin:20px 0 24px;color:#fff">{E(self.labels.get('use_head', 'Made for real, everyday use'))}</div>
<div style="font-size:24px;line-height:1.5;opacity:.92">{E(self.labels.get('use_sub', 'Print the pages you need, use the editable files on your computer, or annotate the PDF on a tablet.'))}</div></div>
<div class="tab" style="left:1130px;top:150px;width:560px;height:{560*ratio+44}px;transform:rotate(4deg)"><div class="scr" style="background-image:url('{tabpage}')"></div></div>
<div class="pg" style="left:900px;top:300px;width:420px;height:{420*ratio}px;background-image:url('{inner[1] if len(inner)>1 else cov}');transform:rotate(-6deg)"></div>""")
        # 05 bundle --------------------------------------------------------------
        fan = [cov] + inner[:6]
        fanh = ''.join(f'<div class="pg" style="left:{120+i*95}px;top:{250+abs(i-3)*18}px;width:360px;height:{360*ratio}px;background-image:url(\'{u}\');transform:rotate({(i-3)*5}deg);z-index:{10-abs(i-3)}"></div>' for i, u in enumerate(fan))
        ft = ''
        colors = {'PDF': '#C8463B', 'DOCX': '#2B5797', 'XLSX': '#1E6E43', 'A4': '#C8463B', 'ZIP': '#555'}
        for lab, desc in self.labels.get('files', [('PDF', 'Printable PDF — US Letter'), ('PDF', 'Printable PDF — A4'), ('DOCX', 'Editable Word files'), ('XLSX', 'Excel & Google Sheets tracker')]):
            ft += f'<div class="ftype" style="margin-bottom:18px"><b style="background:{colors.get(lab, "#555")}">{lab}</b>{E(desc)}</div>'
        xm = ''
        if self.xlsx_mock:
            xm = f'<div style="position:absolute;left:1000px;top:560px;width:840px;transform:rotate(-1.5deg);z-index:20">{self.xlsx_mock}</div>'
            ftpos = 'top:110px'
        else:
            ftpos = 'top:300px'
        add('05_bundle', f"""
<div style="position:absolute;left:90px;top:70px"><div class="kick">The complete bundle</div><div class="hd" style="font-size:{56 if len(self.headline) <= 40 else 46 if len(self.headline) <= 50 else 40}px;margin-top:12px;max-width:1080px">{E(self.headline)}</div></div>
{fanh}
<div style="position:absolute;left:1180px;{ftpos};width:640px;z-index:30">{ft}</div>{xm}""")
        # 06 square ----------------------------------------------------------------
        sq = P[2] if len(P) > 2 else P[0]
        add('06_thumbnail_square', f"""
<div class="photo" style="left:0;top:0;width:1200px;height:560px;background-image:url('{sq}')"></div>
<div style="position:absolute;left:0;top:560px;width:1200px;height:640px;background:var(--bg)"></div>
<div class="pg" style="left:740px;top:250px;width:380px;height:{380*ratio}px;background-image:url('{inner[0]}');transform:rotate(7deg)"></div>
<div class="pg" style="left:640px;top:215px;width:400px;height:{400*ratio}px;background-image:url('{cov}');transform:rotate(-2deg);outline:10px solid #fff"></div>
<div style="position:absolute;left:70px;top:620px;width:520px"><div class="kick" style="font-size:17px">{E(self.p.category)}</div>
<div class="hd" style="font-size:60px;margin:18px 0 22px">{E(self.headline)}</div>
<div style="font-size:22px;color:var(--muted);line-height:1.45">{E(' · '.join(self.stats[:2]))}</div></div>""", 1200, 1200)
        for n, (kick, head, sub, mock) in enumerate(self.xlsx_slides):
            add(f'{7 + n:02d}_spreadsheet_{n + 1}', f"""
<div style="position:absolute;inset:0;background:var(--soft)"></div>
<div style="position:absolute;left:80px;top:0;bottom:0;width:430px;display:flex;flex-direction:column;justify-content:center">
<div class="kick">{E(kick)}</div><div class="hd" style="font-size:54px;margin:18px 0 24px">{E(head)}</div>
<div style="font-size:22px;line-height:1.5;color:var(--muted)">{E(sub)}</div></div>
<div style="position:absolute;left:560px;top:50%;transform:translateY(-50%);width:1300px;display:flex;flex-direction:column;gap:36px">{''.join(mock) if isinstance(mock, list) else mock}</div>""")
        run_render(jobs, self.p.folder + '_preview')
        for j in jobs:
            self.p.add_file('PREVIEW_IMAGES/' + os.path.basename(j['png']), 'Promotional image')
        return [j['png'] for j in jobs]
