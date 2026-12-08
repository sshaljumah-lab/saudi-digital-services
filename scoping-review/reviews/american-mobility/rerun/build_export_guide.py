"""One-page search-and-export guides for re-running the primary database search."""
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = docx.Document()
st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
for s in d.sections:
    s.left_margin = s.right_margin = Inches(0.8); s.top_margin = s.bottom_margin = Inches(0.7)

STRINGS = ['"American realism" AND "social mobility"', '"American naturalism" AND "determinism"', '"House of Mirth" AND "mobility"',
           '"Sister Carrie" AND "consumption"', '"Hospital Sketches" AND "gender"', '"Ragged Dick" AND "class"', '"fragmented temporality" AND "narrative"']

def P(text='', bold=False, size=None, after=4, italic=False, color=None):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return p
def H(text): return P(text, bold=True, size=15, after=2, color='1F3864')
def S(text): return P(text, bold=True, size=11.5, after=2, color='1F3864')
def step(n, text):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0.3); p.paragraph_format.first_line_indent = Inches(-0.3)
    r = p.add_run(f'{n}.  '); r.bold = True
    for part in text.split('**'):
        pass
    bits = text.split('**')
    for i, b in enumerate(bits):
        rr = p.add_run(b); rr.bold = (i % 2 == 1)
def borders(t):
    bd = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '808080'); bd.append(x)
    t._tbl.tblPr.append(bd)
def tally(dbname):
    t = d.add_table(rows=1, cols=3); borders(t)
    for c, h in zip(t.rows[0].cells, ['#', 'Search string', 'Hits']):
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(9.5)
    for i, s in enumerate(STRINGS, 1):
        cs = t.add_row().cells
        for c, v in zip(cs, [str(i), s, '']):
            r = c.paragraphs[0].add_run(v); r.font.size = Pt(9.5)
    t.autofit = False
    for g, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), [0.35, 4.9, 1.0]): g.set(qn('w:w'), str(int(w * 1440)))
    for row in t.rows:
        for c, w in zip(row.cells, [0.35, 4.9, 1.0]): c.width = Inches(w)
def record_box(fields_hint):
    t = d.add_table(rows=4, cols=2); borders(t)
    for row, (a, b) in zip(t.rows, [('Date searched', ''), ('Platform', ''), ('Field(s) searched', fields_hint), ('Limits applied', 'Publication date 1978–2026; English')]):
        r = row.cells[0].paragraphs[0].add_run(a); r.bold = True; r.font.size = Pt(9.5)
        r = row.cells[1].paragraphs[0].add_run(b); r.font.size = Pt(9.5); r.italic = bool(b)
        row.cells[0].width = Inches(1.6); row.cells[1].width = Inches(4.65)
    t.autofit = False
    for g, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), [1.6, 4.65]): g.set(qn('w:w'), str(int(w * 1440)))
def pagebreak():
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ------------------------------------------------ cover page
H('Re-running the primary database search: search and export guide')
P('Use this guide to re-run the primary search in the four disciplinary databases and export every record. The exports will give the review a record-level screening log for this stage. Interfaces change from time to time: if a button has a different name, use the closest equivalent and note what you did.', after=6)
S('The seven search strings (use exactly as written, with the quotation marks)')
for i, s in enumerate(STRINGS, 1):
    P(f'{i}.   {s}', after=1)
P('', after=2)
S('Limits for every search')
P('Publication date: 1978 to 2026.   Language: English.   Do not apply any other filter (no subject, document type, or full-text-only filters).', after=6)
S('Rules that keep the re-run clean')
for t in ['Run each string as a separate search, one database at a time.',
          'Write down the hit count before exporting (tally table on each database page).',
          'Export every result, not only the ones that look relevant. Do not delete duplicates or screen anything yourself; that is done afterwards and logged.',
          'Export in RIS format. If RIS is not offered, use CSV, BibTeX, or EndNote (in that order).',
          'Name each file DATABASE_S#.ris, for example JSTOR_S3.ris or MLA_S6.ris. If a search needs more than one export, add a part number: JSTOR_S1_part2.ris.',
          'If a search returns 0 results, record 0; no file is needed.',
          'When you have finished, upload all files together with the four completed tally tables (a photo of the pages is fine).']:
    P('•  ' + t, after=2)
S('Direct links')
for t in ['MLA International Bibliography (EBSCOhost): https://search.ebscohost.com/login.aspx?direct=true&db=mzh (sign in through your institution or the Saudi Digital Library, https://sdl.edu.sa)',
          'JSTOR advanced search: https://www.jstor.org/action/showAdvancedSearch',
          'Project MUSE search: https://muse.jhu.edu/search',
          'ProQuest Dissertations & Theses Global advanced search: https://www.proquest.com/pqdtglobal/advanced']:
    P('•  ' + t, after=2)
pagebreak()

# ------------------------------------------------ MLA IB
H('1. MLA International Bibliography (EBSCOhost)')
record_box('Default fields (record what the search box was set to, e.g. "Select a field (optional)")')
P('', after=2)
S('Search')
step(1, 'Sign in through your institution or the Saudi Digital Library and open **EBSCOhost**. Under **Choose databases**, make sure only **MLA International Bibliography** is ticked.')
step(2, 'Open **Advanced Search**. Paste the string into the first search box. Leave the field menu on its default ("Select a field (optional)") and write down that you did so.')
step(3, 'Under **Limit your results** (or **Filters** in the new interface), set **Publication date** from 1978 to 2026 and **Language** to English. Click **Search**.')
step(4, 'Write the number of results in the tally table below.')
S('Export')
step(5, 'Classic interface: on each results page click **Add to folder** for all results (use the page-level "Add (1–50)" option and repeat for every page). New interface: tick **Select all** (or each page), then choose **Export**.')
step(6, 'Open the **Folder**, select all items, click **Export**, choose **Direct Export in RIS Format** (or **RIS**), and save as MLA_S#.ris.')
step(7, 'Empty the folder before the next string so that the files do not mix.')
tally('MLA IB')
pagebreak()

# ------------------------------------------------ JSTOR
H('2. JSTOR')
record_box('JSTOR default (full text and metadata); record if you changed it')
P('', after=2)
S('Search')
step(1, 'Sign in through your institution so that all content is searchable. Open **Advanced Search** (https://www.jstor.org/action/showAdvancedSearch).')
step(2, 'Paste the string into the first box and leave the field on **All fields**.')
step(3, 'Under **Narrow by**, set the date range **From 1978 To 2026** and **Language: English**. Leave content type on its default (journals and books). Click **Search**.')
step(4, 'Write the number of results in the tally table below.')
S('Export')
step(5, 'On the results page, tick **Select all** (top of the list). Set the page to show the maximum number of results if that option is offered, and repeat for each page.')
step(6, 'Click **Export Selected Citations** (or **Cite** → **Export**) and choose **RIS**. Save as JSTOR_S#.ris (add _part2, _part3 for further pages).')
step(7, 'Clear the selection before the next string.')
P('Note: the pre-filled search links sent earlier apply the date range automatically, but you still need to set Language to English after the results load.', italic=True, after=4)
tally('JSTOR')
pagebreak()

# ------------------------------------------------ MUSE
H('3. Project MUSE')
record_box('All content (default); record if you changed it')
P('', after=2)
S('Search')
step(1, 'Open https://muse.jhu.edu/search (complete the brief "verify you are human" check if it appears). Sign in through your institution if you have access.')
step(2, 'Use **Advanced Search** if offered; otherwise paste the string into the main search box exactly as written.')
step(3, 'In the filters on the left, set the **year / published date** range to 1978–2026 and **Language** to English. Leave content type on its default (articles and books). Apply.')
step(4, 'Write the number of results in the tally table below.')
S('Export')
step(5, 'Tick **Select all** on the results page, then choose **Export citations** (or **Save** → **Export**) and select **RIS**. Save as MUSE_S#.ris. Repeat for each page.')
step(6, 'If MUSE offers no bulk export for your account, print each results page to PDF (File → Print → Save as PDF) and name it MUSE_S#_page1.pdf, MUSE_S#_page2.pdf, and so on. Records can be extracted from the PDF afterwards.')
step(7, 'Clear the selection before the next string.')
tally('MUSE')
pagebreak()

# ------------------------------------------------ ProQuest
H('4. ProQuest Dissertations & Theses Global')
record_box('Record the field selected, e.g. "Anywhere" or "Anywhere except full text (NOFT)"')
P('', after=2)
S('Search')
step(1, 'Sign in through your institution or the Saudi Digital Library and open **ProQuest Dissertations & Theses Global** → **Advanced Search** (https://www.proquest.com/pqdtglobal/advanced).')
step(2, 'Paste the string into the first box. Leave the field menu on its default and write down what it says.')
step(3, 'Set **Publication date** to **Specific date range**: 1978 to 2026, and **Language** to English. Do not limit the manuscript type (master’s theses are excluded later, at screening). Click **Search**.')
step(4, 'Write the number of results in the tally table below.')
S('Export')
step(5, 'Tick the **Select all** box at the top of the results (ProQuest selects one page at a time; set results per page to 100 if offered and repeat for each page).')
step(6, 'Click **Cite / Email / Save** (or the "…" menu) → **RIS** (for EndNote, Citavi, etc.) → **Continue**, and save as PROQUEST_S#.ris.')
step(7, 'Clear the selection (**Clear selected items**) before the next string.')
tally('ProQuest')

d.save('rerun/Primary_Search_Rerun_Export_Guide.docx'); print('saved')
