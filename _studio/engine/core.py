"""Core document engine.

A Doc is a list of pages; each page holds blocks. The same structure renders to
print-ready HTML (-> PDF via Chromium, in US Letter and A4) and to editable DOCX.
"""
import html as _h
import os
import re
import json
from dataclasses import dataclass, field

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
PHOTOS = os.path.join(ROOT, 'assets', 'photos')
FONTDIR = os.path.expanduser('~/.fonts')
OUT = os.path.join(REPO, 'GUMROAD_PRODUCTS')
BUILD = os.path.join(ROOT, 'build')


def esc(s):
    return _h.escape(str(s), quote=True)


def md_inline(s):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)', r'<i>\1</i>', s)
    return s


def md(text):
    """Tiny markdown: ### h, - bullets, 1. numbers, paragraphs, **b**, *i*."""
    out, lst = [], None
    for raw in text.strip().split('\n'):
        line = raw.strip()
        if not line:
            if lst:
                out.append(f'</{lst}>'); lst = None
            continue
        m_b = re.match(r'^[-•]\s+(.*)', line)
        m_n = re.match(r'^\d+[.)]\s+(.*)', line)
        if m_b or m_n:
            tag = 'ul' if m_b else 'ol'
            if lst != tag:
                if lst:
                    out.append(f'</{lst}>')
                out.append(f'<{tag}>'); lst = tag
            out.append(f'<li>{md_inline((m_b or m_n).group(1))}</li>')
            continue
        if lst:
            out.append(f'</{lst}>'); lst = None
        if line.startswith('### '):
            out.append(f'<h3>{md_inline(line[4:])}</h3>')
        elif line.startswith('## '):
            out.append(f'<h2>{md_inline(line[3:])}</h2>')
        else:
            out.append(f'<p>{md_inline(line)}</p>')
    if lst:
        out.append(f'</{lst}>')
    return '\n'.join(out)


def photo_path(key, hi=False):
    p = os.path.join(PHOTOS if hi else PHOTOS + '_pdf', key + '.jpg')
    if not os.path.exists(p):
        raise FileNotFoundError(p)
    return p


def photo_url(key, hi=False):
    return 'file://' + photo_path(key, hi)


# ----------------------------------------------------------------------------
# Theme
# ----------------------------------------------------------------------------
@dataclass
class Theme:
    head: str = 'Fraunces'
    body: str = 'Inter'
    paper: str = '#FBF8F3'
    ink: str = '#2B2622'
    muted: str = '#857B71'
    accent: str = '#A0705A'
    accent2: str = '#6F7D6A'
    soft: str = '#F1EAE0'
    line: str = '#D8CFC3'
    header: str = 'rule'        # rule | band | left | center
    radius: str = '4px'
    cb: str = 'square'          # square | round
    head_weight: int = 500
    head_case: str = 'none'     # none | uppercase
    head_track: str = '-0.01em'
    script: str = 'Caveat'      # handwriting font for completed examples
    hw_color: str = '#2A4B8D'
    body_size: str = '10pt'
    extra_css: str = ''


FONT_FILES = {
    'Fraunces': [('FrauncesSOFTWONKopszwght.ttf', 'normal', '100 900'), ('Fraunces-ItalicSOFTWONKopszwght.ttf', 'italic', '100 900')],
    'Playfair Display': [('PlayfairDisplaywght.ttf', 'normal', '400 900'), ('PlayfairDisplay-Italicwght.ttf', 'italic', '400 900')],
    'Cormorant Garamond': [('CormorantGaramondwght.ttf', 'normal', '300 700'), ('CormorantGaramond-Italicwght.ttf', 'italic', '300 700')],
    'Lora': [('Lorawght.ttf', 'normal', '400 700'), ('Lora-Italicwght.ttf', 'italic', '400 700')],
    'EB Garamond': [('EBGaramondwght.ttf', 'normal', '400 800'), ('EBGaramond-Italicwght.ttf', 'italic', '400 800')],
    'Libre Baskerville': [('LibreBaskervillewght.ttf', 'normal', '400 700'), ('LibreBaskerville-Italicwght.ttf', 'italic', '400 700')],
    'Source Serif 4': [('SourceSerif4opszwght.ttf', 'normal', '200 900')],
    'DM Serif Display': [('DMSerifDisplay-Regular.ttf', 'normal', '400'), ('DMSerifDisplay-Italic.ttf', 'italic', '400')],
    'Italiana': [('Italiana-Regular.ttf', 'normal', '400')],
    'Nunito': [('Nunitowght.ttf', 'normal', '200 1000'), ('Nunito-Italicwght.ttf', 'italic', '200 1000')],
    'Space Grotesk': [('SpaceGroteskwght.ttf', 'normal', '300 700')],
    'Outfit': [('Outfitwght.ttf', 'normal', '100 900')],
    'Manrope': [('Manropewght.ttf', 'normal', '200 800')],
    'DM Sans': [('DMSansopszwght.ttf', 'normal', '100 1000')],
    'Fredoka': [('Fredokawdthwght.ttf', 'normal', '300 700')],
    'Bricolage Grotesque': [('BricolageGrotesqueopszwdthwght.ttf', 'normal', '200 800')],
    'Work Sans': [('WorkSanswght.ttf', 'normal', '100 900')],
    'Caveat': [('Caveatwght.ttf', 'normal', '400 700')],
    'Archivo': [('Archivowdthwght.ttf', 'normal', '100 900')],
    'Syne': [('Synewght.ttf', 'normal', '400 800')],
    'Baloo 2': [('Baloo2wght.ttf', 'normal', '400 800')],
    'Quicksand': [('Quicksandwght.ttf', 'normal', '300 700')],
    'Lexend': [('Lexendwght.ttf', 'normal', '100 900')],
    'Poppins': [('Poppins-Regular.ttf', 'normal', '400'), ('Poppins-Medium.ttf', 'normal', '500'), ('Poppins-SemiBold.ttf', 'normal', '600'), ('Poppins-Bold.ttf', 'normal', '700'), ('Poppins-ExtraBold.ttf', 'normal', '800')],
    'Barlow': [('Barlow-Regular.ttf', 'normal', '400'), ('Barlow-Medium.ttf', 'normal', '500'), ('Barlow-SemiBold.ttf', 'normal', '600'), ('Barlow-Bold.ttf', 'normal', '700')],
    'Barlow Condensed': [('BarlowCondensed-SemiBold.ttf', 'normal', '600'), ('BarlowCondensed-Bold.ttf', 'normal', '700')],
    'IBM Plex Serif': [('IBMPlexSerif-Regular.ttf', 'normal', '400'), ('IBMPlexSerif-SemiBold.ttf', 'normal', '600')],
    'IBM Plex Mono': [('IBMPlexMono-Regular.ttf', 'normal', '400'), ('IBMPlexMono-Medium.ttf', 'normal', '500')],
    'Atkinson Hyperlegible': [('AtkinsonHyperlegible-Regular.ttf', 'normal', '400'), ('AtkinsonHyperlegible-Bold.ttf', 'normal', '700')],
}


def font_faces(names):
    css = []
    for n in names:
        for fn, style, w in FONT_FILES.get(n, []):
            p = os.path.join(FONTDIR, fn)
            if os.path.exists(p):
                css.append(f"@font-face{{font-family:'{n}';src:url('file://{p}');font-style:{style};font-weight:{w};}}")
    return '\n'.join(css)


# ----------------------------------------------------------------------------
# Blocks
# ----------------------------------------------------------------------------
class Block:
    fill = False

    def html(self, ctx):
        raise NotImplementedError

    def docx(self, d):
        pass

    def fcls(self):
        return ' fill' if self.fill else ''


class Prose(Block):
    def __init__(self, text, cols=1, size=None, fill=False):
        self.text, self.cols, self.size, self.fill = text, cols, size, fill

    def html(self, ctx):
        st = f'column-count:{self.cols};column-gap:0.35in;' if self.cols > 1 else ''
        if self.size:
            st += f'font-size:{self.size};'
        return f'<div class="prose{self.fcls()}" style="{st}">{md(self.text)}</div>'

    def docx(self, d):
        d.md(self.text)


class Lead(Block):
    def __init__(self, text):
        self.text = text

    def html(self, ctx):
        return f'<p class="lead">{md_inline(self.text)}</p>'

    def docx(self, d):
        d.para(self.text, italic=True, size=12)


class Heading(Block):
    def __init__(self, text, sub=None):
        self.text, self.sub = text, sub

    def html(self, ctx):
        s = f'<span class="bh-sub">{esc(self.sub)}</span>' if self.sub else ''
        return f'<h2 class="bh">{esc(self.text)}{s}</h2>'

    def docx(self, d):
        d.heading(self.text, 2)


class Checklist(Block):
    """items: list of str | (str, note). groups: dict title->items."""

    def __init__(self, items=None, groups=None, cols=1, title=None, fill=False, compact=False, example=None):
        self.items, self.groups, self.cols, self.title = items, groups, cols, title
        self.fill, self.compact = fill, compact
        self.example = set(example or [])  # indices/texts ticked for completed examples

    def _item(self, it, ctx):
        note = ''
        if isinstance(it, (tuple, list)):
            it, note = it[0], it[1]
        ticked = it in self.example
        cbc = 'cb on' if ticked else 'cb'
        nt = f'<span class="ck-note">{md_inline(note)}</span>' if note else ''
        return f'<div class="ck-item"><span class="{cbc}" data-field="check"></span><span class="ck-t">{md_inline(it)}{nt}</span></div>'

    def html(self, ctx):
        cls = f'ck cols-{self.cols}' + (' compact' if self.compact else '') + self.fcls()
        t = f'<div class="blk-title">{esc(self.title)}</div>' if self.title else ''
        if self.groups:
            inner = ''
            for g, its in self.groups.items():
                inner += f'<div class="ck-group"><div class="ck-gt">{esc(g)}</div>' + ''.join(self._item(i, ctx) for i in its) + '</div>'
        else:
            inner = ''.join(self._item(i, ctx) for i in self.items)
        return f'{t}<div class="{cls}">{inner}</div>'

    def docx(self, d):
        if self.title:
            d.heading(self.title, 3)
        if self.groups:
            for g, its in self.groups.items():
                d.para(g, bold=True, color=d.accent)
                for i in its:
                    d.check(i if isinstance(i, str) else f'{i[0]} — {i[1]}')
        else:
            for i in self.items:
                d.check(i if isinstance(i, str) else f'{i[0]} — {i[1]}')


class Table(Block):
    """cols: list of str or (label, weight). rows: blank row count.
    data: prefilled rows (list of lists). example=True renders data in handwriting."""

    def __init__(self, cols, rows=10, data=None, fill=False, example=False, title=None,
                 rowh=None, head=True, first_col_bold=False, small=False, check_cols=None, zebra=False):
        self.cols = [(c, 1) if isinstance(c, str) else c for c in cols]
        self.rows, self.data, self.fill, self.example, self.title = rows, data or [], fill, example, title
        self.rowh, self.head, self.fcb, self.small = rowh, head, first_col_bold, small
        self.check_cols = set(check_cols or [])
        self.zebra = zebra

    def html(self, ctx):
        tmpl = ' '.join(f'{w}fr' for _, w in self.cols)
        n = max(self.rows, len(self.data))
        rows_css = f'repeat({n}, minmax(0,1fr))' if self.fill else f'repeat({n}, {self.rowh or "0.34in"})'
        head_css = 'auto ' if self.head else ''
        cls = 'tbl' + self.fcls() + (' small' if self.small else '') + (' zebra' if self.zebra else '')
        out = []
        if self.title:
            out.append(f'<div class="blk-title">{esc(self.title)}</div>')
        out.append(f'<div class="{cls}" style="grid-template-columns:{tmpl};grid-template-rows:{head_css}{rows_css}">')
        if self.head:
            for c, _ in self.cols:
                out.append(f'<div class="th">{esc(c)}</div>')
        for r in range(n):
            row = self.data[r] if r < len(self.data) else None
            for ci in range(len(self.cols)):
                v = row[ci] if row and ci < len(row) else ''
                cc = 'td'
                if ci == 0 and self.fcb and v:
                    cc += ' b'
                if ci in self.check_cols and not v:
                    out.append(f'<div class="{cc} ctr"><span class="cb" data-field="check"></span></div>')
                    continue
                if v and self.example and not (ci == 0 and self.fcb):
                    cc += ' hw'
                if v in ('✓', '✔'):
                    out.append(f'<div class="{cc} ctr"><span class="cb on"></span></div>')
                    continue
                fld = '' if v else ' data-field="text"'
                out.append(f'<div class="{cc}"{fld}>{md_inline(v) if v else ""}</div>')
        out.append('</div>')
        return ''.join(out)

    def docx(self, d):
        if self.title:
            d.heading(self.title, 3)
        n = max(self.rows, len(self.data))
        d.table([c for c, _ in self.cols], [r for r in self.data] + [[''] * len(self.cols)] * (n - len(self.data)),
                widths=[w for _, w in self.cols], check_cols=self.check_cols)


class Lines(Block):
    def __init__(self, n=6, label=None, fill=False, gap='0.32in', text=None):
        self.n, self.label, self.fill, self.gap, self.text = n, label, fill, gap, text

    def html(self, ctx):
        lab = f'<div class="blk-title">{esc(self.label)}</div>' if self.label else ''
        h = '' if self.fill else f'height:calc({self.n} * {self.gap});'
        txt = f'<div class="hw lines-text" style="line-height:{self.gap}">{esc(self.text)}</div>' if self.text else ''
        fld = '' if self.text else ' data-field="multi"'
        return f'{lab}<div class="lines{self.fcls()}" style="--gap:{self.gap};{h}"{fld}>{txt}</div>'

    def docx(self, d):
        tr = getattr(d, 'trim', 0)
        if tr >= 2 and self.fill:
            return
        if self.label:
            d.para(self.label, bold=True, color=d.accent)
        if self.text:
            d.para(self.text, italic=True)
        n = min(self.n, 14) if not self.fill else 2
        if tr:
            n = 0 if self.fill else max(1, n // (2 * tr))
        d.lines(n)


class Fields(Block):
    """labels: list of str or (label, value)."""

    def __init__(self, labels, cols=2, title=None, example=False, tall=False):
        self.labels, self.cols, self.title, self.example, self.tall = labels, cols, title, example, tall

    def html(self, ctx):
        t = f'<div class="blk-title">{esc(self.title)}</div>' if self.title else ''
        items = []
        for l in self.labels:
            v = ''
            if isinstance(l, (tuple, list)):
                l, v = l
            vv = f'<span class="hw">{esc(v)}</span>' if v else ''
            fld = '' if v else ' data-field="text"'
            items.append(f'<div class="fld"><label>{esc(l)}</label><span class="ln"{fld}>{vv}</span></div>')
        cls = f'fields cols-{self.cols}' + (' tall' if self.tall else '')
        return f'{t}<div class="{cls}">{"".join(items)}</div>'

    def docx(self, d):
        if self.title:
            d.heading(self.title, 3)
        d.fields([(l if isinstance(l, str) else l[0], '' if isinstance(l, str) else l[1]) for l in self.labels], self.cols)


class Callout(Block):
    def __init__(self, text, label='Tip', kind='tip'):
        self.text, self.label, self.kind = text, label, kind

    def html(self, ctx):
        return f'<div class="callout {self.kind}"><div class="co-l">{esc(self.label)}</div><div class="co-t">{md(self.text)}</div></div>'

    def docx(self, d):
        d.para(f'{self.label.upper()}: ' + re.sub(r'\*\*?', '', self.text.replace('\n', ' ')), italic=True, color=d.accent)


class Steps(Block):
    def __init__(self, steps, cols=1):
        self.steps, self.cols = steps, cols  # list of (title, text)

    def html(self, ctx):
        items = ''.join(f'<div class="step"><div class="sn">{i+1}</div><div><div class="st">{md_inline(t)}</div><div class="sx">{md_inline(x)}</div></div></div>'
                        for i, (t, x) in enumerate(self.steps))
        return f'<div class="steps cols-{self.cols}">{items}</div>'

    def docx(self, d):
        for i, (t, x) in enumerate(self.steps):
            d.para(f'{i+1}. {t}', bold=True)
            d.para(x)


class KV(Block):
    """Reference list: rows of (key, value[, value2...]) with optional header."""

    def __init__(self, rows, head=None, widths=None, title=None, small=False):
        self.rows, self.head, self.title, self.small = rows, head, title, small
        n = len(rows[0]) if rows else 2
        self.widths = widths or [1] + [2] * (n - 1)

    def html(self, ctx):
        t = f'<div class="blk-title">{esc(self.title)}</div>' if self.title else ''
        tmpl = ' '.join(f'{w}fr' for w in self.widths)
        out = [f'{t}<div class="kv{" small" if self.small else ""}" style="grid-template-columns:{tmpl}">']
        if self.head:
            out += [f'<div class="kh">{esc(h)}</div>' for h in self.head]
        for r in self.rows:
            for i, c in enumerate(r):
                out.append(f'<div class="{"kk" if i == 0 else "kvv"}">{c if str(c).startswith("<") else md_inline(c)}</div>')
        out.append('</div>')
        return ''.join(out)

    def docx(self, d):
        if self.title:
            d.heading(self.title, 3)
        rows = [[re.sub(r'<[^>]+>', '', str(c)) for c in r] for r in self.rows]
        d.table(self.head or [''] * len(self.rows[0]), rows, widths=self.widths, head=bool(self.head), plain=True)


class Calendar(Block):
    """Challenge calendar. tasks: list of short strings (len = days)."""

    def __init__(self, days=30, tasks=None, cols=5, fill=True, label='Day'):
        self.days, self.tasks, self.cols, self.fill, self.label = days, tasks, cols, fill, label

    def html(self, ctx):
        rows = (self.days + self.cols - 1) // self.cols
        cells = []
        for i in range(self.days):
            t = f'<div class="cal-t">{md_inline(self.tasks[i])}</div>' if self.tasks else '<div class="cal-blank" data-field="multi"></div>'
            cells.append(f'<div class="cal-c"><div class="cal-h"><span class="cal-n">{self.label} {i+1}</span><span class="cb" data-field="check"></span></div>{t}</div>')
        return (f'<div class="cal{self.fcls()}" style="grid-template-columns:repeat({self.cols},1fr);'
                f'grid-template-rows:repeat({rows},minmax(0,1fr))">{"".join(cells)}</div>')

    def docx(self, d):
        cols = self.cols
        rows = []
        for r in range(0, self.days, cols):
            rows.append([f'☐ {self.label} {i+1}\n' + (self.tasks[i] if self.tasks else '') for i in range(r, min(r + cols, self.days))])
        d.table(None, rows, head=False)


class Week(Block):
    """Week planner grid: day columns x row labels."""

    def __init__(self, rows, days=None, fill=True, label_w=1.1, data=None):
        self.rows_l = rows
        self.days = days or ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        self.fill, self.label_w, self.data = fill, label_w, data or {}

    def html(self, ctx):
        tmpl = f'{self.label_w}fr ' + ' '.join('1fr' for _ in self.days)
        n = len(self.rows_l)
        rt = f'auto repeat({n},minmax(0,1fr))' if self.fill else f'auto repeat({n},0.5in)'
        out = [f'<div class="tbl week{self.fcls()}" style="grid-template-columns:{tmpl};grid-template-rows:{rt}"><div class="th"></div>']
        out += [f'<div class="th ctr">{esc(dy)}</div>' for dy in self.days]
        for ri, r in enumerate(self.rows_l):
            out.append(f'<div class="td rl">{esc(r)}</div>')
            for di in range(len(self.days)):
                v = self.data.get((ri, di), '')
                out.append(f'<div class="td{" hw" if v else ""}"{"" if v else " data-field=\"multi\""}>{esc(v)}</div>')
        out.append('</div>')
        return ''.join(out)

    def docx(self, d):
        d.table([''] + self.days, [[r] + [self.data.get((ri, di), '') for di in range(len(self.days))] for ri, r in enumerate(self.rows_l)],
                widths=[self.label_w] + [1] * len(self.days))


class Habit(Block):
    """Rows of items x day boxes."""

    def __init__(self, items, days=31, fill=False, label='Item', ticks=None, heads=None, lw='3.4fr'):
        self.items, self.days, self.fill, self.label = items, days, fill, label
        self.ticks = ticks or {}
        self.heads, self.lw = heads, lw
        if heads:
            self.days = len(heads)

    def html(self, ctx):
        tmpl = f'{self.lw} repeat({self.days}, 1fr)'
        n = len(self.items)
        rt = f'auto repeat({n},minmax(0,1fr))' if self.fill else f'auto repeat({n},0.28in)'
        out = [f'<div class="tbl habit{self.fcls()}" style="grid-template-columns:{tmpl};grid-template-rows:{rt}"><div class="th">{esc(self.label)}</div>']
        out += [f'<div class="th ctr hd">{esc(self.heads[i]) if self.heads else i+1}</div>' for i in range(self.days)]
        for ri, it in enumerate(self.items):
            out.append(f'<div class="td rl">{esc(it)}</div>')
            for i in range(self.days):
                on = ' on' if i in self.ticks.get(ri, ()) else ''
                out.append(f'<div class="td ctr hb"><span class="dot{on}" data-field="check"></span></div>')
        out.append('</div>')
        return ''.join(out)

    def docx(self, d):
        d.table([self.label] + (list(self.heads) if self.heads else [str(i + 1) for i in range(self.days)]), [[it] + [''] * self.days for it in self.items],
                widths=[6] + [1] * self.days, small=True)


class Cols(Block):
    def __init__(self, *cols, widths=None, fill=False, gap='0.3in'):
        self.cols, self.widths, self.fill, self.gap = cols, widths, fill, gap

    def html(self, ctx):
        tmpl = ' '.join(f'{w}fr' for w in (self.widths or [1] * len(self.cols)))
        inner = ''.join(f'<div class="col">{"".join(b.html(ctx) for b in c)}</div>' for c in self.cols)
        return f'<div class="cols{self.fcls()}" style="grid-template-columns:{tmpl};column-gap:{self.gap}">{inner}</div>'

    def docx(self, d):
        for c in self.cols:
            for b in c:
                b.docx(d)


class Box(Block):
    def __init__(self, title, blocks, fill=False, tone='line'):
        self.title, self.blocks, self.fill, self.tone = title, blocks, fill, tone

    def html(self, ctx):
        t = f'<div class="box-t">{esc(self.title)}</div>' if self.title else ''
        return f'<div class="box {self.tone}{self.fcls()}">{t}<div class="box-b">{"".join(b.html(ctx) for b in self.blocks)}</div></div>'

    def docx(self, d):
        if self.title:
            d.heading(self.title, 3)
        for b in self.blocks:
            b.docx(d)


class Photo(Block):
    def __init__(self, key, h='2.6in', fill=False, pos='center', caption=None):
        self.key, self.h, self.fill, self.pos, self.caption = key, h, fill, pos, caption

    def html(self, ctx):
        h = '' if self.fill else f'height:{self.h};'
        cap = f'<div class="ph-cap">{esc(self.caption)}</div>' if self.caption else ''
        return f'<div class="photo{self.fcls()}" style="{h}background-image:url(\'{photo_url(self.key)}\');background-position:{self.pos}">{cap}</div>'

    def docx(self, d):
        pass


class GridPaper(Block):
    def __init__(self, fill=True, h='4in', step='0.25in', dots=False):
        self.fill, self.h, self.step, self.dots = fill, h, step, dots

    def html(self, ctx):
        h = '' if self.fill else f'height:{self.h};'
        if self.dots:
            bg = f'background-image:radial-gradient(circle,var(--line) 1px,transparent 1.2px);background-size:{self.step} {self.step}'
        else:
            bg = (f'background-image:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);'
                  f'background-size:{self.step} {self.step}')
        return f'<div class="gridpaper{self.fcls()}" style="{h}{bg};border:1px solid var(--line);border-radius:var(--radius)" data-field="multi"></div>'

    def docx(self, d):
        d.para('(Sketch area — print the PDF version for a grid.)', italic=True)
        d.lines(10)


class Spacer(Block):
    def __init__(self, h='0.1in', fill=False):
        self.h, self.fill = h, fill

    def html(self, ctx):
        return f'<div class="spacer{self.fcls()}" style="height:{self.h}"></div>'


class Raw(Block):
    def __init__(self, html_s, docx_text=None, fill=False):
        self.s, self.t, self.fill = html_s, docx_text, fill

    def html(self, ctx):
        return f'<div class="raw{self.fcls()}">{self.s}</div>' if self.fill else self.s

    def docx(self, d):
        if callable(self.t):
            self.t(d)
        elif self.t:
            d.md(self.t)


class Scale(Block):
    """Rating rows: label + 1..n circles."""

    def __init__(self, items, n=5, low='Low', high='High', title=None):
        self.items, self.n, self.low, self.high, self.title = items, n, low, high, title

    def html(self, ctx):
        t = f'<div class="blk-title">{esc(self.title)}</div>' if self.title else ''
        rows = ''.join(f'<div class="sc-r"><span class="sc-l">{esc(i)}</span><span class="sc-d">' +
                       ''.join(f'<span class="sc-o" data-field="check">{k+1}</span>' for k in range(self.n)) + '</span></div>' for i in self.items)
        return f'{t}<div class="scale"><div class="sc-r sc-h"><span></span><span class="sc-lh">{esc(self.low)} → {esc(self.high)}</span></div>{rows}</div>'

    def docx(self, d):
        d.table(['Item'] + [str(k + 1) for k in range(self.n)], [[i] + ['○'] * self.n for i in self.items], widths=[5] + [1] * self.n)


class Tracker(Block):
    """Visual progress tracker (thermometer / boxes) for savings etc."""

    def __init__(self, n=100, cols=10, label_fn=None, fill=True):
        self.n, self.cols, self.label_fn, self.fill = n, cols, label_fn, fill

    def html(self, ctx):
        rows = (self.n + self.cols - 1) // self.cols
        cells = ''.join(f'<div class="trk-c" data-field="check"><span>{esc(self.label_fn(i) if self.label_fn else i+1)}</span></div>' for i in range(self.n))
        return f'<div class="trk{self.fcls()}" style="grid-template-columns:repeat({self.cols},1fr);grid-template-rows:repeat({rows},minmax(0,1fr))">{cells}</div>'

    def docx(self, d):
        rows = [[(self.label_fn(i) if self.label_fn else str(i + 1)) for i in range(r, min(r + self.cols, self.n))] for r in range(0, self.n, self.cols)]
        d.table(None, rows, head=False)


# ----------------------------------------------------------------------------
# Document
# ----------------------------------------------------------------------------
@dataclass
class Page:
    kind: str
    title: str = ''
    blocks: list = field(default_factory=list)
    sub: str = ''
    kicker: str = ''
    data: dict = field(default_factory=dict)
    cls: str = ''
    docx: bool = True


class Doc:
    def __init__(self, product, name, theme, short=None, docx_name=None):
        self.product, self.name, self.theme = product, name, theme
        self.short = short or name
        self.pages = []
        self.section = ''
        self.sections = []  # (title, page index)
        self.extra_fonts = []
        self.cls = ''  # default css class for new pages (e.g. colour-coded sections)

    # --- page constructors -------------------------------------------------
    def cover(self, title, sub, photo=None, style='split', badge=None, kicker=None, note=None, pos='center'):
        self.pages.append(Page('cover', title, sub=sub, kicker=kicker or '', data=dict(photo=photo, style=style, badge=badge, note=note, pos=pos)))

    def toc(self, title='Contents'):
        self.pages.append(Page('toc', title))

    def divider(self, title, sub='', photo=None, num=None, pos='center'):
        self.section = title
        self.sections.append((title, len(self.pages)))
        self.pages.append(Page('divider', title, sub=sub, data=dict(photo=photo, num=num, pos=pos), cls=self.cls))

    def page(self, title, blocks, sub='', kicker=None, cls='', docx=True):
        self.pages.append(Page('page', title, blocks=blocks, sub=sub, kicker=kicker if kicker is not None else self.section, cls=cls or self.cls, docx=docx))

    def cards(self, cards, render, per=2, title=None, cls=''):
        """cards: list of dicts; render(card)->html. per: 1, 2 or 4 per page."""
        for i in range(0, len(cards), per):
            self.pages.append(Page('cards', title or '', data=dict(cards=cards[i:i + per], render=render, per=per), cls=cls))

    def custom(self, html_s, cls='', docx_text=None):
        self.pages.append(Page('custom', '', data=dict(html=html_s, docx_text=docx_text), cls=cls))

    def find(self, text):
        for i, p in enumerate(self.pages):
            if text.lower() in (p.title or '').lower():
                return i + 1
        raise KeyError(text)

    def certificate(self, title, line1, line2='', sign=('Signed', 'Date')):
        self.pages.append(Page('cert', title, sub=line1, data=dict(line2=line2, sign=sign)))

    # --- rendering ----------------------------------------------------------
    def css(self, size):
        t = self.theme
        pw, ph = ('8.5in', '11in') if size == 'letter' else ('210mm', '297mm')
        fonts = font_faces({t.head, t.body, t.script, 'Inter', *self.extra_fonts})
        base = open(os.path.join(ROOT, 'engine', 'base.css')).read()
        vars_ = f""":root{{--pw:{pw};--ph:{ph};--head:'{t.head}';--body:'{t.body}';--script:'{t.script}';
--paper:{t.paper};--ink:{t.ink};--muted:{t.muted};--accent:{t.accent};--accent2:{t.accent2};--soft:{t.soft};--line:{t.line};
--radius:{t.radius};--hw:{t.hw_color};--hweight:{t.head_weight};--hcase:{t.head_case};--htrack:{t.head_track};--bsize:{t.body_size};}}
@page{{size:{pw} {ph};margin:0}}"""
        return fonts + '\n' + vars_ + '\n' + base + '\n' + t.extra_css

    def _page_html(self, i, p, ctx):
        t = self.theme
        num = i + 1
        foot = f'<footer class="pf"><span>{esc(self.short)}</span><span class="pn">{num:02d}</span></footer>'
        if p.kind == 'cover':
            d = p.data
            ph = f"background-image:url('{photo_url(d['photo'])}');background-position:{d.get('pos','center')}" if d['photo'] else ''
            badge = f'<div class="cv-badge">{esc(d["badge"])}</div>' if d.get('badge') else ''
            note = f'<div class="cv-note">{esc(d["note"])}</div>' if d.get('note') else ''
            kick = f'<div class="cv-kick">{esc(p.kicker)}</div>' if p.kicker else ''
            return (f'<section class="page cover cv-{d["style"]}"><div class="cv-photo" style="{ph}"></div>'
                    f'<div class="cv-body">{kick}<h1 class="cv-title">{md_inline(p.title)}</h1><div class="cv-rule"></div>'
                    f'<div class="cv-sub">{md_inline(p.sub)}</div>{note}{badge}</div></section>')
        if p.kind == 'toc':
            rows = ''.join(f'<div class="toc-r"><span class="toc-n">{k+1:02d}</span><span class="toc-t">{esc(s)}</span><span class="toc-d"></span><span class="toc-p">{pi+1}</span></div>'
                           for k, (s, pi) in enumerate(self.sections))
            return (f'<section class="page toc-page"><header class="ph"><div class="kicker">{esc(self.name)}</div><h1>{esc(p.title)}</h1></header>'
                    f'<div class="pc"><div class="toc">{rows}</div></div>{foot}</section>')
        if p.kind == 'divider':
            d = p.data
            k = self.sections.index((p.title, i)) + 1 if (p.title, i) in self.sections else ''
            ph = f'<div class="dv-photo" style="background-image:url(\'{photo_url(d["photo"])}\');background-position:{d.get("pos","center")}"></div>' if d.get('photo') else ''
            return (f'<section class="page divider {p.cls}{" has-photo" if d.get("photo") else ""}">{ph}<div class="dv-body"><div class="dv-num">{k:02d}</div>'
                    f'<h1 class="dv-title">{esc(p.title)}</h1><div class="dv-sub">{md_inline(p.sub)}</div></div>{foot}</section>')
        if p.kind == 'cards':
            d = p.data
            inner = ''.join(f'<div class="card-slot">{d["render"](c)}</div>' for c in d['cards'])
            return f'<section class="page cardpage per-{d["per"]} {p.cls}"><div class="cards">{inner}</div></section>'
        if p.kind == 'custom':
            return f'<section class="page custom {p.cls}">{p.data["html"]}{foot if "nofoot" not in p.cls else ""}</section>'
        if p.kind == 'cert':
            d = p.data
            sg = ''.join(f'<div class="cert-s"><span class="ln" data-field="text"></span><label>{esc(s)}</label></div>' for s in d['sign'])
            return (f'<section class="page cert"><div class="cert-frame"><div class="cert-kick">{esc(self.name)}</div><h1 class="cert-title">{esc(p.title)}</h1>'
                    f'<div class="cert-l1">{md_inline(p.sub)}</div><div class="cert-name"><span class="ln" data-field="text"></span></div>'
                    f'<div class="cert-l2">{md_inline(d["line2"])}</div><div class="cert-sign">{sg}</div></div></section>')
        # standard page
        body = ''.join(b.html(ctx) for b in p.blocks)
        sub = f'<p class="sub">{md_inline(p.sub)}</p>' if p.sub else ''
        kick = f'<div class="kicker">{esc(p.kicker)}</div>' if p.kicker else ''
        return (f'<section class="page std {p.cls}"><header class="ph">{kick}<h1>{md_inline(p.title)}</h1>{sub}</header>'
                f'<div class="pc">{body}</div>{foot}</section>')

    def to_html(self, size):
        ctx = {'size': size}
        pages = ''.join(self._page_html(i, p, ctx) for i, p in enumerate(self.pages))
        t = self.theme
        return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{esc(self.name)}</title><style>{self.css(size)}</style></head>'
                f'<body class="hs-{t.header} cb-{t.cb}">{pages}</body></html>')

    # --- docx ---------------------------------------------------------------
    def to_docx(self, path, size='letter', title=None, only=None, trim=(), nobreak=()):
        from .docxw import DocxWriter
        w = DocxWriter(self.theme, size)
        if not getattr(self, 'docx_no_title', False):
            w.title_page(title or self.name, self.product.get('title', ''), 'Editable version — type directly into the tables and fields, or print.')
        first = True
        for i, p in enumerate(self.pages):
            if p.kind not in ('page', 'cards', 'cert', 'custom') or not p.docx:
                continue
            if p.kind == 'custom' and not p.data.get('docx_text'):
                continue
            if only and not only(p):
                continue
            body = w.doc.element.body
            n0 = len(body)
            w.trim = trim.get(i, 0) if isinstance(trim, dict) else (1 if i in trim else 0)
            self._docx_order = getattr(self, '_docx_order', []) if not first else []
            self._docx_order.append((i, re.sub(r'\*', '', p.title or '')))
            need_break = not first and i not in nobreak
            first = False
            if p.kind == 'page':
                if p.kicker:
                    w.para(p.kicker.upper(), size=8, color=w.accent, bold=True)
                w.heading(re.sub(r'\*', '', p.title), 1)
                if p.sub:
                    w.para(re.sub(r'\*', '', p.sub), italic=True, color='777777')
                for b in p.blocks:
                    b.docx(w)
            elif p.kind == 'cards':
                for c in p.data['cards']:
                    if 'docx' in c:
                        c['docx'](w)
            elif p.kind == 'cert':
                w.heading(p.title, 1)
                w.para(p.sub)
                w.lines(2)
                w.para(p.data['line2'])
            elif p.kind == 'custom' and callable(p.data.get('docx_text')):
                p.data['docx_text'](w)
            elif p.kind == 'custom' and p.data.get('docx_text'):
                w.md(p.data['docx_text'])
            if need_break and len(body) > n0:
                from docx.text.paragraph import Paragraph
                kids = list(body)
                has_sect = kids[-1].tag.endswith('}sectPr')
                new_el = kids[n0 - 1] if has_sect else kids[n0]
                if new_el.tag.endswith('}p'):
                    Paragraph(new_el, w.doc).paragraph_format.page_break_before = True
                else:
                    bp = w.doc.add_paragraph()
                    bp.paragraph_format.page_break_before = True
                    new_el.addprevious(bp._p)
        w.save(path)
