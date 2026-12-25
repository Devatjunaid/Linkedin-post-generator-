"""openpyxl helpers for consistent, tested, Google-Sheets-friendly workbooks.
Only functions supported by Excel, LibreOffice and Google Sheets are used
(SUM, SUMIFS, COUNTIFS, AVERAGEIFS, IF, IFERROR, INDEX, MATCH, TODAY, EDATE,
EOMONTH, DATE, YEAR, MONTH, TEXT, ROUND, MAX, MIN, NPER, AND, OR)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule, DataBarRule, CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L
from openpyxl.chart import BarChart, LineChart, PieChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList

THIN = Side(style='thin', color='D9D9D9')
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def h(c):
    return c.lstrip('#').upper()


class XL:
    def __init__(self, accent='#2F5D50', soft='#EAF1EE', ink='#1F2A28', accent2=None, font='Calibri'):
        self.wb = Workbook()
        self.wb.remove(self.wb.active)
        self.a, self.s, self.i = h(accent), h(soft), h(ink)
        self.a2 = h(accent2 or accent)
        self.font = font
        self.input_fill = PatternFill('solid', fgColor='FFFDF2')

    # ------------------------------------------------------------------
    def sheet(self, name, title, sub=None, tab=None, widths=None, landscape=True):
        ws = self.wb.create_sheet(name)
        ws.sheet_properties.tabColor = h(tab) if tab else self.a
        ws.sheet_view.showGridLines = False
        ws['A1'] = title
        ws['A1'].font = Font(name=self.font, size=18, bold=True, color=self.i)
        ws.row_dimensions[1].height = 30
        if sub:
            ws['A2'] = sub
            ws['A2'].font = Font(name=self.font, size=10, italic=True, color='777777')
        if widths:
            for i, w in enumerate(widths):
                ws.column_dimensions[L(i + 1)].width = w
        ws.page_setup.orientation = 'landscape' if landscape else 'portrait'
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_options.horizontalCentered = True
        ws.page_margins.left = ws.page_margins.right = 0.4
        return ws

    def headers(self, ws, row, labels, col=1, fill=None, height=30):
        for k, lab in enumerate(labels):
            c = ws.cell(row=row, column=col + k, value=lab)
            c.font = Font(name=self.font, bold=True, color='FFFFFF', size=10)
            c.fill = PatternFill('solid', fgColor=fill or self.a)
            c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
            c.border = BOX
        ws.row_dimensions[row].height = height

    def grid(self, ws, r1, r2, c1, c2, inputs=None, fmt=None, wrap=False):
        """Style a body range. inputs: set of column numbers that are user-input (light yellow)."""
        inputs = inputs or set()
        fmt = fmt or {}
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                cell = ws.cell(row=r, column=c)
                cell.border = BOX
                cell.font = Font(name=self.font, size=10, color=self.i)
                cell.alignment = Alignment(vertical='center', wrap_text=wrap)
                if c in inputs:
                    cell.fill = self.input_fill
                if c in fmt:
                    cell.number_format = fmt[c]

    def put(self, ws, r, c, rows):
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                if v is not None:
                    ws.cell(row=r + i, column=c + j, value=v)

    def label(self, ws, cell, text, size=10, bold=True, color=None, italic=False):
        ws[cell] = text
        ws[cell].font = Font(name=self.font, size=size, bold=bold, italic=italic, color=color or self.i)

    def section(self, ws, cell, text):
        ws[cell] = text
        ws[cell].font = Font(name=self.font, size=12, bold=True, color=self.a)

    def kpi(self, ws, r, c, label, formula, fmt='#,##0', span=2):
        lc = ws.cell(row=r, column=c, value=label)
        lc.font = Font(name=self.font, size=9, bold=True, color='777777')
        vc = ws.cell(row=r + 1, column=c, value=formula)
        vc.font = Font(name=self.font, size=20, bold=True, color=self.a)
        vc.number_format = fmt
        vc.alignment = Alignment(horizontal='left')
        for rr in (r, r + 1):
            for cc in range(c, c + span):
                ws.cell(row=rr, column=cc).fill = PatternFill('solid', fgColor=self.s)
        if span > 1:
            ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + span - 1)
            ws.merge_cells(start_row=r + 1, start_column=c, end_row=r + 1, end_column=c + span - 1)
        ws.row_dimensions[r + 1].height = 32

    def dv_list(self, ws, rng, items=None, formula=None, prompt=None):
        f = formula if formula else '"' + ','.join(items) + '"'
        dv = DataValidation(type='list', formula1=f, allow_blank=True, showDropDown=False)
        dv.error = 'Please choose from the list.'
        dv.errorTitle = 'Invalid entry'
        if prompt:
            dv.prompt = prompt; dv.showInputMessage = True
        ws.add_data_validation(dv)
        dv.add(rng)

    def dv_date(self, ws, rng):
        dv = DataValidation(type='date', operator='greaterThan', formula1='DATE(1990,1,1)', allow_blank=True)
        dv.error = 'Please enter a valid date (e.g. 2025-03-14).'
        ws.add_data_validation(dv); dv.add(rng)

    def dv_num(self, ws, rng, mn=0, mx=None):
        if mx is None:
            dv = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1=str(mn), allow_blank=True)
        else:
            dv = DataValidation(type='decimal', operator='between', formula1=str(mn), formula2=str(mx), allow_blank=True)
        dv.error = 'Please enter a number.'
        ws.add_data_validation(dv); dv.add(rng)

    def cf(self, ws, rng, formula, fill, font=None, bold=False):
        ws.conditional_formatting.add(rng, FormulaRule(formula=[formula], fill=PatternFill('solid', fgColor=h(fill), bgColor=h(fill)),
                                                       font=Font(color=h(font), bold=bold) if font else None, stopIfTrue=False))

    def bar(self, ws, rng, color=None):
        ws.conditional_formatting.add(rng, DataBarRule(start_type='num', start_value=0, end_type='num', end_value=1, color=h(color or self.a)))

    def bar_auto(self, ws, rng, color=None):
        ws.conditional_formatting.add(rng, DataBarRule(start_type='min', end_type='max', color=h(color or self.a)))

    def chart(self, ws, kind, anchor, data_ref, cats_ref, title, y_title=None, w=16, hgt=8, series_titles=True, colors=None, stacked=False):
        ch = {'bar': BarChart, 'col': BarChart, 'line': LineChart, 'pie': PieChart, 'doughnut': DoughnutChart}[kind]()
        if kind == 'bar':
            ch.type = 'bar'
        if kind == 'col':
            ch.type = 'col'
        if stacked and kind in ('bar', 'col'):
            ch.grouping = 'stacked'; ch.overlap = 100
        ch.title = title
        ch.add_data(data_ref, titles_from_data=series_titles)
        ch.set_categories(cats_ref)
        ch.width, ch.height = w, hgt
        if y_title and kind not in ('pie', 'doughnut'):
            ch.y_axis.title = y_title
        cols = colors or [self.a, self.a2, 'C9A227', '8E6C8A', '5B8DB8', 'D17A5B', '7A9E7E', 'A0A0A0']
        if kind in ('pie', 'doughnut'):
            from openpyxl.chart.series import DataPoint
            s = ch.series[0]
            n = data_ref.max_row - data_ref.min_row + (0 if series_titles else 1)
            for i in range(max(n, 1)):
                pt = DataPoint(idx=i)
                pt.graphicalProperties.solidFill = cols[i % len(cols)]
                s.dPt.append(pt)
            ch.dataLabels = DataLabelList(); ch.dataLabels.showPercent = True
        else:
            for i, s in enumerate(ch.series):
                s.graphicalProperties.solidFill = cols[i % len(cols)]
                s.graphicalProperties.line.solidFill = cols[i % len(cols)]
            try:
                ch.y_axis.delete = False; ch.x_axis.delete = False
            except Exception:
                pass
        ws.add_chart(ch, anchor)
        return ch

    def instructions(self, title, intro, sections, name='Start Here', widths=(3, 110)):
        ws = self.wb.create_sheet(name, 0)
        ws.sheet_properties.tabColor = self.a
        ws.sheet_view.showGridLines = False
        ws.column_dimensions['A'].width = widths[0]
        ws.column_dimensions['B'].width = widths[1]
        ws['B2'] = title
        ws['B2'].font = Font(name=self.font, size=22, bold=True, color=self.i)
        ws['B3'] = intro
        ws['B3'].font = Font(name=self.font, size=11, italic=True, color='666666')
        ws['B3'].alignment = Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[3].height = 48
        r = 5
        for head, lines in sections:
            ws.cell(row=r, column=2, value=head).font = Font(name=self.font, size=13, bold=True, color=self.a)
            r += 1
            for ln in lines:
                c = ws.cell(row=r, column=2, value=ln)
                c.font = Font(name=self.font, size=10.5, color=self.i)
                c.alignment = Alignment(wrap_text=True, vertical='top')
                ws.row_dimensions[r].height = max(16, 15 * (1 + len(ln) // 120))
                r += 1
            r += 1
        ws.cell(row=r, column=2, value='Colour key: light-yellow cells are for your entries. White cells with formulas calculate automatically — avoid typing over them.').font = Font(name=self.font, size=9.5, italic=True, color='888888')
        return ws

    def save(self, path):
        self.wb.active = 0
        self.wb.save(path)


COMPAT = ("Built and formula-tested with LibreOffice Calc (automatic recalculation, zero formula errors). "
          "The workbook uses only functions that Microsoft Excel (2010 or later, including Microsoft 365 and Excel for Mac), "
          "Google Sheets and Apple Numbers support, plus standard data validation and conditional formatting. "
          "**Google Sheets:** open drive.google.com → New → File upload → choose the .xlsx → open it → File → Save as Google Sheets. "
          "Dropdowns, formulas and colour rules convert automatically; charts convert but may need a quick restyle. "
          "**Apple Numbers:** open the .xlsx directly; charts and drop-downs import, some conditional colours may display differently.")
