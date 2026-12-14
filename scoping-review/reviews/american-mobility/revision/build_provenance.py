"""List each paragraph of the revised manuscript as original, lightly revised, substantially revised, or new."""
import docx, difflib, subprocess, re, sys, json
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
ORIG, REV, PDF = sys.argv[1:4]
o = docx.Document(ORIG); r = docx.Document(REV)
def body(d):
    out = []; sec = ''; sub = ''
    for p in d.paragraphs:
        t = ' '.join(p.text.split())
        if not t: continue
        st = p.style.name
        if st == 'Heading 1': sec = t; sub = ''
        elif st.startswith('Heading'): sub = t
        out.append(dict(text=t, style=st, sec=sec, sub=sub))
    return out
O = body(o); R = body(r)
otexts = [x['text'] for x in O]
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', PDF], capture_output=True, text=True).stdout).group(1))
pages = [' '.join(subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), PDF, '-'], capture_output=True, text=True).stdout.split()) for i in range(1, n + 1)]
def page_of(t):
    key = t[:60]
    for i, pg in enumerate(pages):
        if key in pg: return str(i + 1)
    key = t[:30]
    for i, pg in enumerate(pages):
        if key in pg: return str(i + 1)
    return ''
rows = []
for x in R:
    t = x['text']
    if t in otexts: status, sim = 'Original (unchanged)', 1.0
    else:
        cands = sorted(otexts, key=lambda ot: difflib.SequenceMatcher(None, ot, t, autojunk=False).quick_ratio(), reverse=True)[:12]
        cands += [ot for ot in otexts if ot[:25] == t[:25]]
        def kept(ot):
            # share of the original paragraph's words that survive in order in the revised paragraph, and overall similarity
            sm = difflib.SequenceMatcher(None, ot.split(), t.split(), autojunk=False)
            m = sum(bl.size for bl in sm.get_matching_blocks())
            return 2 * m / (len(ot.split()) + len(t.split()))
        sim = max(kept(ot) for ot in cands)
        status = 'Lightly revised' if sim >= 0.85 else 'Substantially revised' if sim >= 0.5 else 'New'
    x.update(status=status, sim=sim, page=page_of(t)); rows.append(x)
# summary
skip = lambda x: x['style'].startswith('Heading')
refs = [x for x in rows if x['sec'] == 'References' and not skip(x) and not x['text'].startswith('References marked')]
bodyrows = [x for x in rows if x['sec'] != 'References' and not skip(x)]
from collections import Counter, OrderedDict
summary = OrderedDict()
for x in bodyrows:
    summary.setdefault(x['sec'], Counter())[x['status']] += 1
json.dump(dict(summary={k: dict(v) for k, v in summary.items()}, refs=dict(Counter(x['status'] for x in refs))), open(sys.argv[4], 'w'), indent=1)
# document
d = docx.Document(); s = d.sections[0]
s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = s.page_height, s.page_width
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(s, m, Inches(0.6))
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9.5)
def P(t, b=False, size=None):
    p = d.add_paragraph(); rr = p.add_run(t); rr.bold = b
    if size: rr.font.size = Pt(size)
P('Paragraph provenance: revised manuscript compared with the submitted manuscript', True, 14)
P('For the author’s use only; not a submission file. Each paragraph of the clean revised manuscript is compared with the submitted version. '
  'Original = word for word unchanged; Lightly revised = at least 85% of the wording kept; Substantially revised = 50–85% kept; New = less than 50% kept or no counterpart. '
  'Page numbers refer to the clean revised manuscript. Tables, the reference list, and headings are summarised separately.')
P('Summary by section', True, 12)
t = d.add_table(rows=1, cols=5)
bd = OxmlElement('w:tblBorders')
for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
    z = OxmlElement('w:' + e); z.set(qn('w:val'), 'single'); z.set(qn('w:sz'), '4'); z.set(qn('w:color'), '999999'); bd.append(z)
t._tbl.tblPr.append(bd)
cols = ['Original (unchanged)', 'Lightly revised', 'Substantially revised', 'New']
for c, h in zip(t.rows[0].cells, ['Section'] + cols):
    c.paragraphs[0].add_run(h).bold = True
for sec, cnt in summary.items():
    cs = t.add_row().cells; cs[0].paragraphs[0].add_run(sec)
    for c, k in zip(cs[1:], cols): c.paragraphs[0].add_run(str(cnt.get(k, 0)))
rc = Counter(x['status'] for x in refs)
cs = t.add_row().cells; cs[0].paragraphs[0].add_run('References (entries)')
for c, k in zip(cs[1:], cols): c.paragraphs[0].add_run(str(rc.get(k, 0)))
P('')
P('Paragraph-by-paragraph list (body text, excluding the reference list)', True, 12)
t2 = d.add_table(rows=1, cols=5); t2._tbl.tblPr.append(__import__('copy').deepcopy(bd))
for c, h in zip(t2.rows[0].cells, ['Page', 'Section / subsection', 'Opening words', 'Status', '% wording kept']):
    c.paragraphs[0].add_run(h).bold = True
colour = {'Original (unchanged)': '000000', 'Lightly revised': '1F6E43', 'Substantially revised': 'B35C00', 'New': 'C00000'}
for x in rows:
    if x['sec'] == 'References' and not skip(x): continue
    cs = t2.add_row().cells
    vals = [x['page'], x['sec'] + (' / ' + x['sub'] if x['sub'] and not skip(x) else ''), ('[heading] ' if skip(x) else '') + x['text'][:110] + ('…' if len(x['text']) > 110 else ''), x['status'], f"{round(x['sim'] * 100)}%"]
    for c, v in zip(cs, vals):
        rr = c.paragraphs[0].add_run(v)
        if c is cs[3]: rr.font.color.rgb = RGBColor.from_string(colour[x['status']]); rr.bold = x['status'] == 'New'
for row in t2.rows:
    for c, w in zip(row.cells, [0.5, 2.2, 5.3, 1.4, 0.8]): c.width = Inches(w)
P('')
P('Reference list', True, 12)
P(f"{rc.get('Original (unchanged)', 0)} entries unchanged; {rc.get('Lightly revised', 0)} lightly revised (asterisk added, or a corrected year or page range); {rc.get('New', 0) + rc.get('Substantially revised', 0)} new entries added for sources included through the expansion search.")
P('Tables: Table 1 (population wording) and Table 2 (publication-type row) lightly revised; Table 3 partly new (expansion-strategy rows); Table 4 entirely new; Table 5 counts recomputed with one new row. Figure 1 redrawn.')
d.save(sys.argv[5])
print(json.dumps(dict(summary={k: dict(v) for k, v in summary.items()}, refs=dict(rc)), indent=1))
