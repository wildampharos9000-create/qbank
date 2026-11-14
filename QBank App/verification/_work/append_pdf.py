"""Append the 29 July - 8 August worked solutions to ME_Board_Computational_Solutions.pdf.

APPEND ONLY. The original pages are copied through untouched; the new material is
rendered to a separate PDF and concatenated after them. Never rebuilds the original.

Run from ME FILES V2/.
"""
import re, os, glob, html
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle)
from pypdf import PdfReader, PdfWriter

SRC = 'ME_Board_Computational_Solutions.pdf'
SOL = 'QBank App/verification/solutions'
PART = 'QBank App/verification/_work/_append_part.pdf'

ORDER = ['SOLUTIONS 2026-08-09 - cards recovered by re-extraction.md']

# ---------------------------------------------------------------- LaTeX -> text
GREEK = {'alpha':'alpha','beta':'beta','gamma':'gamma','Delta':'d','delta':'d',
         'epsilon':'eps','eta':'eta','theta':'theta','lambda':'lambda','mu':'mu',
         'nu':'nu','pi':'pi','rho':'rho','sigma':'sigma','tau':'tau','phi':'phi',
         'psi':'psi','omega':'omega','Omega':'Omega','gamma_':'gamma'}
SYM = {r'\\times':' x ', r'\\cdot':'.', r'\\approx':' ~ ', r'\\Rightarrow':' => ',
       r'\\rightarrow':' -> ', r'\\to':' -> ', r'\\ge':' >= ', r'\\le':' <= ',
       r'\\neq':' != ', r'\\pm':' +/- ', r'\\propto':' proportional to ',
       r'\\infty':'infinity', r'\\int':'integral', r'\\sum':'sum',
       r'\\partial':'d', r'\\ldots':'...', r'\\qquad':'    ', r'\\quad':'  ',
       r'\\Big\[':'[', r'\\Big\]':']', r'\\big\[':'[', r'\\big\]':']',
       r'\\left':'', r'\\right':'', r'\\!':'', r'\\,':' ', r'\\;':' ',
       r'\\displaystyle':'', r'\\ ':' '}

def _braces(s, cmd, fmt):
    """Replace \\cmd{a}{b} or \\cmd{a} honouring nesting one level deep."""
    out, i = [], 0
    pat = '\\' + cmd + '{'
    while True:
        j = s.find(pat, i)
        if j < 0:
            out.append(s[i:]); break
        out.append(s[i:j])
        k = j + len(pat); depth = 1; a0 = k
        while k < len(s) and depth:
            if s[k] == '{': depth += 1
            elif s[k] == '}': depth -= 1
            k += 1
        a = s[a0:k-1]
        if fmt.count('%s') == 2:
            if k < len(s) and s[k] == '{':
                k += 1; depth = 1; b0 = k
                while k < len(s) and depth:
                    if s[k] == '{': depth += 1
                    elif s[k] == '}': depth -= 1
                    k += 1
                b = s[b0:k-1]
            else:
                b = ''
            out.append(fmt % (a, b))
        else:
            out.append(fmt % a)
        i = k
    return ''.join(out)

def delatex(s):
    s = s.replace('\\\\', ' ; ')
    for _ in range(3):
        s = _braces(s, 'frac', '(%s)/(%s)')
        s = _braces(s, 'dfrac', '(%s)/(%s)')
        s = _braces(s, 'tfrac', '(%s)/(%s)')
        s = _braces(s, 'sqrt', 'sqrt(%s)')
        s = _braces(s, 'text', '%s')
        s = _braces(s, 'mathbf', '%s')
        s = _braces(s, 'mathrm', '%s')
        s = _braces(s, 'operatorname', '%s')
        s = _braces(s, 'overline', 'avg %s')
        s = _braces(s, 'boxed', '%s')
    # longest command first, otherwise \le eats the front of \left
    for k in sorted(SYM, key=len, reverse=True):
        s = re.sub(k, SYM[k], s)
    s = re.sub(r'\^\\circ\s*', ' deg', s)
    s = s.replace('\\circ', 'deg')
    # \b will not fire before a subscript underscore, so test for a non-letter instead
    for g in sorted(GREEK, key=len, reverse=True):
        s = re.sub(r'\\' + g + r'(?![a-zA-Z])', GREEK[g], s)
    s = re.sub(r'\\(sin|cos|tan|arctan|ln|log|exp|max|min)\b', r'\1', s)
    s = re.sub(r'_\{([^{}]*)\}', r'_\1', s)
    s = re.sub(r'\^\{([^{}]*)\}', r'^\1', s)
    s = s.replace('{', '').replace('}', '')
    s = re.sub(r'\\[a-zA-Z]+', '', s)
    return re.sub(r'\s{2,}', ' ', s).strip()

def inline(s):
    """Markdown inline -> reportlab markup, with LaTeX flattened."""
    s = re.sub(r'\$([^$]+)\$', lambda m: '\x01' + delatex(m.group(1)) + '\x01', s)
    s = html.escape(s, quote=False)
    s = s.replace('\x01', '')
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', s)
    s = re.sub(r'`([^`]+)`', r'<font face="Courier">\1</font>', s)
    return s

# ---------------------------------------------------------------- styles
ss = getSampleStyleSheet()
H1 = ParagraphStyle('h1', ss['Heading1'], fontSize=15, spaceBefore=14, spaceAfter=8,
                    textColor=colors.HexColor('#1a3a5c'))
H2 = ParagraphStyle('h2', ss['Heading2'], fontSize=12, spaceBefore=12, spaceAfter=5,
                    textColor=colors.HexColor('#2c5f8a'))
H3 = ParagraphStyle('h3', ss['Heading3'], fontSize=10, spaceBefore=9, spaceAfter=3,
                    textColor=colors.HexColor('#333333'))
BODY = ParagraphStyle('body', ss['BodyText'], fontSize=8.6, leading=11.4, spaceAfter=4)
MATH = ParagraphStyle('math', BODY, fontName='Courier', fontSize=8.2, leading=10.6,
                      leftIndent=16, spaceBefore=3, spaceAfter=5,
                      textColor=colors.HexColor('#102040'))
BUL = ParagraphStyle('bul', BODY, leftIndent=14, bulletIndent=4)
CELL = ParagraphStyle('cell', BODY, fontSize=7.6, leading=9.4, spaceAfter=0)

def flush_table(rows, story):
    if not rows: return
    data = [[Paragraph(inline(c), CELL) for c in r] for r in rows]
    n = max(len(r) for r in data)
    data = [r + [Paragraph('', CELL)] * (n - len(r)) for r in data]
    t = Table(data, colWidths=[(6.9 * inch) / n] * n, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.25, colors.HexColor('#b0b8c0')),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e8edf2')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 3),
        ('RIGHTPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]))
    story.append(t); story.append(Spacer(1, 6))

def render(md, story):
    lines = md.split('\n')
    i = 0; para = []; tbl = []
    def flush_para():
        if para:
            story.append(Paragraph(inline(' '.join(para)), BODY)); para.clear()
    while i < len(lines):
        ln = lines[i].rstrip()
        # display math block
        if ln.strip().startswith('$$'):
            flush_para()
            buf = [ln.strip().strip('$')]
            if ln.strip().count('$$') < 2:
                i += 1
                while i < len(lines) and '$$' not in lines[i]:
                    buf.append(lines[i]); i += 1
                if i < len(lines): buf.append(lines[i].replace('$$', ''))
            txt = delatex(' '.join(buf).strip())
            if txt:
                story.append(Paragraph(html.escape(txt, quote=False), MATH))
            i += 1; continue
        if ln.startswith('|'):
            flush_para()
            cells = [c.strip() for c in ln.strip().strip('|').split('|')]
            if not all(re.fullmatch(r':?-{2,}:?', c or '-') for c in cells):
                tbl.append(cells)
            i += 1; continue
        if tbl:
            flush_table(tbl, story); tbl = []
        if not ln.strip():
            flush_para(); i += 1; continue
        if ln.startswith('#'):
            flush_para()
            lvl = len(ln) - len(ln.lstrip('#'))
            story.append(Paragraph(inline(ln.lstrip('# ').strip()),
                                   {1: H1, 2: H2}.get(lvl, H3)))
            i += 1; continue
        if ln.strip() in ('---', '***'):
            flush_para(); story.append(Spacer(1, 8)); i += 1; continue
        if re.match(r'^\s*[-*]\s+', ln):
            flush_para()
            story.append(Paragraph(inline(re.sub(r'^\s*[-*]\s+', '', ln)), BUL,
                                   bulletText='\u2022'))
            i += 1; continue
        if re.match(r'^\s*\d+\.\s+', ln):
            flush_para()
            story.append(Paragraph(inline(ln.strip()), BUL))
            i += 1; continue
        para.append(ln.strip()); i += 1
    flush_para()
    if tbl: flush_table(tbl, story)

# ---------------------------------------------------------------- build
story = [Paragraph('Addendum &mdash; cards recovered by re-extraction, 9 August 2026', H1),
         Paragraph(
             'Five cards became solvable only after their text was recovered from their source '
             'on 9 August 2026. Two had their operands printed as graphics and had to be read out '
             'of a page image. With these the record is complete: every card in the bank whose '
             'verification rested on a recomputation has a written solution, 1,608 in all.', BODY),
         Spacer(1, 10)]

for name in ORDER:
    p = os.path.join(SOL, name)
    if not os.path.exists(p):
        print('MISSING', name); continue
    story.append(PageBreak())
    render(open(p, encoding='utf-8').read(), story)
    print('rendered', name)

doc = SimpleDocTemplate(PART, pagesize=letter,
                        leftMargin=0.8 * inch, rightMargin=0.8 * inch,
                        topMargin=0.7 * inch, bottomMargin=0.7 * inch,
                        title='ME Board Computational Solutions - catch-up addendum')
doc.build(story)

old = PdfReader(SRC); new = PdfReader(PART)
w = PdfWriter()
for pg in old.pages: w.add_page(pg)
for pg in new.pages: w.add_page(pg)
with open(SRC, 'wb') as f: w.write(f)
print('original %d + appended %d = %d pages' % (len(old.pages), len(new.pages),
                                                len(old.pages) + len(new.pages)))
