"""Editable DOCX writer used by Doc.to_docx and by standalone template builders."""
import re
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, Mm, RGBColor

HEAD_FONT = 'Georgia'
BODY_FONT = 'Calibri'


def _hex(c):
    c = c.lstrip('#')
    return RGBColor(int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))


def _shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), color.lstrip('#'))
    tcPr.append(shd)


def _borders(table, color='BFB6AA', sz=4, inside=True):
    tbl = table._tbl
    tblPr = tbl.tblPr
    b = OxmlElement('w:tblBorders')
    edges = ['top', 'left', 'bottom', 'right'] + (['insideH', 'insideV'] if inside else [])
    for e in edges:
        el = OxmlElement(f'w:{e}')
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), str(sz)); el.set(qn('w:space'), '0'); el.set(qn('w:color'), color)
        b.append(el)
    tblPr.append(b)


def _row_height(row, inches):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement('w:trHeight')
    h.set(qn('w:val'), str(int(inches * 1440))); h.set(qn('w:hRule'), 'atLeast')
    trPr.append(h)


def _para_bottom_border(p, color='999999'):
    pPr = p._p.get_or_add_pPr()
    pb = OxmlElement('w:pBdr')
    bt = OxmlElement('w:bottom')
    bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '4'); bt.set(qn('w:space'), '1'); bt.set(qn('w:color'), color)
    pb.append(bt); pPr.append(pb)


class DocxWriter:
    def __init__(self, theme=None, size='letter', landscape=False):
        self.doc = Document()
        self.accent = (theme.accent if theme else '#555555').lstrip('#')
        self.soft = (theme.soft if theme else '#EEEEEE').lstrip('#')
        self.line_c = (theme.line if theme else '#BBBBBB').lstrip('#')
        sec = self.doc.sections[0]
        if size == 'letter':
            sec.page_width, sec.page_height = Inches(8.5), Inches(11)
        else:
            sec.page_width, sec.page_height = Mm(210), Mm(297)
        if landscape:
            sec.orientation = WD_ORIENT.LANDSCAPE
            sec.page_width, sec.page_height = sec.page_height, sec.page_width
        for m in ('left_margin', 'right_margin'):
            setattr(sec, m, Inches(0.7))
        sec.top_margin, sec.bottom_margin = Inches(0.6), Inches(0.6)
        st = self.doc.styles['Normal']
        st.font.name = BODY_FONT; st.font.size = Pt(10.5)
        st.element.rPr.rFonts.set(qn('w:eastAsia'), BODY_FONT)
        st.paragraph_format.space_after = Pt(4)
        for lvl, sz in ((1, 20), (2, 14), (3, 11.5)):
            hs = self.doc.styles[f'Heading {lvl}']
            hs.font.name = HEAD_FONT; hs.font.size = Pt(sz); hs.font.bold = lvl == 3
            hs.font.color.rgb = _hex('#222222') if lvl < 3 else _hex(self.accent)
            rpr = hs.element.get_or_add_rPr()
            rf = rpr.find(qn('w:rFonts'))
            if rf is None:
                rf = OxmlElement('w:rFonts'); rpr.append(rf)
            for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
                rf.set(qn(a), HEAD_FONT)
            hs.paragraph_format.space_before = Pt(10 if lvl > 1 else 0)
            hs.paragraph_format.space_after = Pt(6)
        # footer page number
        fp = sec.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r = fp.add_run()
        for t, v in (('begin', None), (None, 'PAGE'), ('end', None)):
            if t:
                fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), t); r._r.append(fc)
            else:
                it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = v; r._r.append(it)
        r.font.size = Pt(8)

    # ------------------------------------------------------------------
    def title_page(self, title, product, note):
        p = self.doc.add_paragraph(); p.paragraph_format.space_before = Pt(160)
        r = p.add_run(product.upper()); r.font.size = Pt(9); r.font.color.rgb = _hex(self.accent); r.bold = True
        h = self.doc.add_paragraph(); r = h.add_run(title); r.font.name = HEAD_FONT; r.font.size = Pt(30)
        n = self.doc.add_paragraph(); r = n.add_run(note); r.italic = True; r.font.color.rgb = _hex('#777777')
        self.page_break()

    def page_break(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def heading(self, text, lvl=1):
        self.doc.add_heading(re.sub(r'\*', '', text), level=lvl)

    def para(self, text, bold=False, italic=False, size=None, color=None, align=None):
        p = self.doc.add_paragraph()
        self._runs(p, text, bold, italic, size, color)
        if align == 'center':
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return p

    def _runs(self, p, text, bold=False, italic=False, size=None, color=None):
        parts = re.split(r'(\*\*.+?\*\*)', str(text))
        for part in parts:
            if not part:
                continue
            b = part.startswith('**') and part.endswith('**')
            r = p.add_run(part[2:-2] if b else part.replace('*', ''))
            r.bold = bold or b; r.italic = italic
            if size:
                r.font.size = Pt(size)
            if color:
                r.font.color.rgb = _hex(color)

    def md(self, text):
        for raw in text.strip().split('\n'):
            line = raw.strip()
            if not line:
                continue
            if line.startswith('### '):
                self.heading(line[4:], 3)
            elif line.startswith('## '):
                self.heading(line[3:], 2)
            elif re.match(r'^[-•]\s+', line):
                p = self.doc.add_paragraph(style='List Bullet'); self._runs(p, re.sub(r'^[-•]\s+', '', line))
            elif re.match(r'^\d+[.)]\s+', line):
                p = self.doc.add_paragraph(style='List Number'); self._runs(p, re.sub(r'^\d+[.)]\s+', '', line))
            else:
                self.para(line)

    def check(self, text):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run('☐  '); r.font.size = Pt(12); r.font.color.rgb = _hex(self.accent)
        self._runs(p, text)

    def lines(self, n=6):
        for _ in range(n):
            p = self.doc.add_paragraph(); p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(10)
            _para_bottom_border(p, self.line_c)

    def fields(self, pairs, cols=2):
        cols = max(1, min(cols, 3))
        rows = (len(pairs) + cols - 1) // cols
        t = self.doc.add_table(rows=rows, cols=cols * 2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, (lab, val) in enumerate(pairs):
            r, c = divmod(i, cols)
            lc = t.cell(r, c * 2); vc = t.cell(r, c * 2 + 1)
            lc.text = ''; lr = lc.paragraphs[0].add_run(lab); lr.font.size = Pt(8.5); lr.bold = True; lr.font.color.rgb = _hex('#666666')
            vc.text = str(val)
            # bottom border on value cell
            tcPr = vc._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders'); bt = OxmlElement('w:bottom')
            bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '6'); bt.set(qn('w:color'), '555555'); b.append(bt); tcPr.append(b)
        sec = self.doc.sections[0]
        avail = sec.page_width - sec.left_margin - sec.right_margin
        t.autofit = False
        ws = [1, 2] * cols
        for row in t.rows:
            _row_height(row, 0.34)
            for i, w in enumerate(ws):
                row.cells[i].width = int(avail * w / sum(ws))
        for i, w in enumerate(ws):
            t.columns[i].width = int(avail * w / sum(ws))
        self.doc.add_paragraph()

    def table(self, cols_head, rows, widths=None, head=True, check_cols=None, small=False, plain=False):
        head_on = head and bool(cols_head)
        head = cols_head
        ncols = len(head) if head else max(len(r) for r in rows)
        t = self.doc.add_table(rows=(1 if (head and head_on) else 0) + len(rows), cols=ncols)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        _borders(t, self.line_c)
        fs = Pt(7 if small else 9)
        ri = 0
        if head and head_on:
            for i, h in enumerate(head):
                c = t.rows[0].cells[i]; c.text = ''
                r = c.paragraphs[0].add_run(str(h)); r.bold = True; r.font.size = Pt(7 if small else 8.5)
                _shade(c, self.soft)
            ri = 1
        check_cols = set(check_cols or [])
        for rr in rows:
            row = t.rows[ri]
            for ci in range(ncols):
                v = rr[ci] if ci < len(rr) else ''
                if ci in check_cols and not v:
                    v = '☐'
                c = row.cells[ci]; c.text = ''
                self._runs(c.paragraphs[0], str(v), size=fs.pt)
            _row_height(row, 0.3 if not small else 0.26)
            ri += 1
        widths = list(widths or [1] * ncols)[:ncols]
        widths += [1] * (ncols - len(widths))
        tot = sum(widths)
        sec = self.doc.sections[0]
        avail = sec.page_width - sec.left_margin - sec.right_margin
        t.autofit = False
        for i, w in enumerate(widths):
            t.columns[i].width = int(avail * w / tot)
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = int(avail * w / tot)
        self.doc.add_paragraph()
        return t

    def save(self, path):
        self.doc.core_properties.author = ''
        self.doc.save(path)


def card_grid(w, cards, cols=2, width_in=3.4, height_in=2.15, title_color=None):
    """Grid of editable cards. cards: list of (heading, [labels])."""
    from docx.enum.table import WD_ROW_HEIGHT_RULE
    rows = (len(cards) + cols - 1) // cols
    t = w.doc.add_table(rows=rows, cols=cols)
    t.autofit = False
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    _borders(t, 'A9B1BA', 6)
    for i, (head, labels) in enumerate(cards):
        cell = t.cell(i // cols, i % cols)
        cell.width = Inches(width_in)
        p = cell.paragraphs[0]
        r = p.add_run(head.upper()); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = _hex('#' + (title_color or w.accent))
        for lab in labels:
            q = cell.add_paragraph()
            q.paragraph_format.space_after = Pt(1)
            a = q.add_run(lab + ': '); a.font.size = Pt(7.5); a.bold = True
            b = q.add_run('_' * max(4, 44 - len(lab))); b.font.size = Pt(7.5); b.font.color.rgb = _hex('#B0B0B0')
    for row in t.rows:
        row.height = Inches(height_in); row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    for col in t.columns:
        for c in col.cells:
            c.width = Inches(width_in)
    return t
