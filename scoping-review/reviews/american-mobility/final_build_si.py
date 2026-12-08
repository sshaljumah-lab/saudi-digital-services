"""Supplementary Information (single file): Note 1 search strategies; Tables S1 (PRISMA-ScR checklist, author's format
updated), S2 (charted data), S3 (second-round full-text exclusions), S4 (charting form and codebook)."""
import sys, re, json, copy, csv
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml.ns import qn
S1SRC = sys.argv[1]; ENR = sys.argv[2]
sys.argv = ['x', ENR]
exec(open('charting/coding.py').read()); exec(open('charting/refs.py').read())
charted = {x['key']: x for x in csv.DictReader(open('charting/charted_sources.csv'))}
Q = json.load(open('imports/scispace_2026-12-02.csv.queries.json'))

d = docx.Document(S1SRC)
body = d.element.body
orig_blocks = [el for el in body.iterchildren() if el.tag != qn('w:sectPr')]
st = d.styles['Normal']
def para(text='', bold=False, italic=False, size=None, before=None, style=None):
    p = d.add_paragraph(style=style)
    if text:
        for part in re.split(r'(_.+?_)', text):
            if not part: continue
            r = p.add_run(part[1:-1] if part.startswith('_') else part)
            r.italic = italic or part.startswith('_'); r.bold = bold
            if size: r.font.size = Pt(size)
    return p
def todo(p, text):
    r = p.add_run(text); r.font.highlight_color = WD_COLOR_INDEX.YELLOW
def table(head, rows, widths, size=9):
    t = d.add_table(rows=1, cols=len(head)); t.autofit = False
    from docx.oxml import OxmlElement
    tblPr = t._tbl.tblPr; bd = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:space'), '0'); x.set(qn('w:color'), '808080'); bd.append(x)
    tblPr.append(bd)
    for c, h in zip(t.rows[0].cells, head):
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(size)
    for row in rows:
        cs = t.add_row().cells
        for c, v in zip(cs, row):
            v = str(v)
            for part in re.split(r'(_.+?_|\[\[.+?\]\])', v):
                if not part: continue
                if part.startswith('[['):
                    rr = c.paragraphs[0].add_run(part[2:-2]); rr.font.highlight_color = WD_COLOR_INDEX.YELLOW
                else:
                    rr = c.paragraphs[0].add_run(part[1:-1] if part.startswith('_') else part); rr.italic = part.startswith('_')
                rr.font.size = Pt(size)
    for gc, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), widths): gc.set(qn('w:w'), str(int(w * 1440)))
    for row in t.rows:
        for c, w in zip(row.cells, widths): c.width = Inches(w)
    return t
ital = lambda s: re.sub(r'(Ragged Dick|Hospital Sketches|The House of Mirth|Sister Carrie|An American Tragedy|La Princesse de Clèves|So Big)', r'_\1_', s)

# ------------------------------------------------ front matter + Note 1 (moved before the existing S1 content)
start = len(list(body.iterchildren()))
para('Supplementary Information', bold=True, size=14)
para('Social mobility in American realism and naturalism: a PRISMA-ScR scoping review of narrative mobility, determinism, and fragmented temporal structures', italic=True)
para('Contents', bold=True)
for line in ['Supplementary Note 1. Full search strategies for all sources (primary database search and supplementary expansion search)',
             'Supplementary Table S1. PRISMA-ScR checklist',
             'Supplementary Table S2. Charted data for the sources included in the scoping review (n = 84)',
             'Supplementary Table S3. Records excluded at full-text assessment in the expansion search, with reasons',
             'Supplementary Table S4. Data-charting form and codebook',
             'Supplementary Data 1 (separate Excel file). Search log, bibliographic records and screening decisions for both search stages, charting form, charted data, and data underlying Tables 4 and 5']:
    para('• ' + line)
para('Supplementary Note 1. Full search strategies for all sources', bold=True, size=12)
para('The search had two stages with the same eligibility criteria (Table 2 of the article). Four disciplinary databases formed the primary search and the foundation of the review. Three secondary expansion strategies were then used to reach scholarship that disciplinary databases index less fully: OpenAlex for open-access journals, institutional repositories and journals outside literary studies; SciSpace semantic search for studies described in vocabulary that keyword queries miss; and citation searching to follow the citation network of the review. Records from each stage were de-duplicated and screened by a single reviewer. The record-level search log and screening decisions are given in Supplementary Data 1.')
para('Primary database search (2 September 2026)', bold=True)
p = para('Sources: MLA International Bibliography, JSTOR, Project MUSE, and ProQuest Dissertations and Theses. Each source was searched across its full available coverage within the date limits. The same seven pairings were entered in each source as quoted phrases joined by AND, adapted to the syntax of each platform. Limits applied at the search stage: publication date 1978–2026; English language. Publication type and subject matter were applied at screening. ')
rows1 = [['Genre and concept', '“American realism” AND “social mobility”'], ['Genre and concept', '“American naturalism” AND “determinism”'],
         ['Text and concept', '“House of Mirth” AND “mobility”'], ['Text and concept', '“Sister Carrie” AND “consumption”'],
         ['Text and concept', '“Hospital Sketches” AND “gender”'], ['Text and concept', '“Ragged Dick” AND “class”'], ['Method and form', '“fragmented temporality” AND “narrative”']]
table(['Query type', 'Search string (entered in each primary database)'], rows1, [1.8, 4.6])
para('')
table(['Source', 'Platform or interface', 'Date searched', 'Fields searched', 'Records retrieved'],
      [[db, pf, '2 September 2026', 'Not recorded', n + ' (from search notes)'] for db, pf, n in [('MLA International Bibliography', 'EBSCOhost', '125'), ('JSTOR', 'jstor.org', '78'), ('Project MUSE', 'muse.jhu.edu', '62'), ('ProQuest Dissertations and Theses', 'ProQuest', '47')]] +
      [['Total, primary database search', '', '2 September 2026', '', '312']], [1.9, 1.4, 1.3, 1.2, 0.8])
para('')
para('Record-level exports from the primary database search were not retained, and the fields searched in each database were not recorded. The number of records retrieved from each database is taken from the author’s notes made at the time of searching (MLA International Bibliography, 125; JSTOR, 78; Project MUSE, 62; ProQuest Dissertations and Theses, 47); the four yields sum to the combined total of 312. The counts at each stage are reported in Fig. 1 and in Supplementary Data 1 (sheet Primary_search_flow). Full-text exclusion reasons for this stage were recorded collectively, without counts by reason.')
para('Supplementary expansion search: secondary strategies (2 December 2026)', bold=True)
para('OpenAlex (api.openalex.org/works). Field: titles and abstracts (filter title_and_abstract.search). Limit: publication_year 1978–2026. Language applied at screening. Records retrieved: 1,063.')
para('(“Ragged Dick” OR “Horatio Alger” OR “Hospital Sketches” OR “House of Mirth” OR “Sister Carrie” OR “American naturalism” OR “American literary naturalism” OR “American realism” OR “American literary realism”) AND (mobility OR class OR status OR success OR ambition OR determinism OR consumption OR gender OR labor OR labour OR time OR temporality OR serial OR market)', italic=False, size=9.5)
para('SciSpace (scispace.com), semantic search. SciSpace ranks records by semantic relevance rather than Boolean matching. Each of the following twelve questions was entered with the filters year:1978-2026 and limit:50, and the 50 highest-ranked results were exported (600 results; 436 unique records). Language applied at screening.')
table(['#', 'Question entered', 'Results'], [[i, ital(q), n] for i, (q, n) in enumerate(Q, 1)], [0.3, 5.4, 0.7])
para('')
para('Citation searching. Fifteen studies cited as context in the manuscript, including those found in a preliminary scan of Semantic Scholar and OpenAlex in November 2026, were entered as records from other sources (listed in Supplementary Data 1, sheet Expansion_records).')
para('De-duplication. Records were matched on DOI and then on normalised title similarity with publication years within one year. In the expansion search, 183 duplicates and 16 records of studies already included from the primary search were removed before screening.')
new_front = list(body.iterchildren())[start:]
new_front = [el for el in new_front if el.tag != qn('w:sectPr')]
first = orig_blocks[0]
for el in new_front:
    first.addprevious(el)
# page break before original S1 content
pb = d.add_paragraph(); pb.add_run().add_break(docx.enum.text.WD_BREAK.PAGE); first.addprevious(pb._p)

# ------------------------------------------------ S1: update the author's checklist table
t1 = d.tables[[i for i, t in enumerate(d.tables) if t.rows[0].cells[0].text.startswith('Section and topic')][0]]
upd = {
 '5': 'Methods: Protocol and Registration (no protocol registered; primary database search and supplementary expansion search explained)',
 '7': 'Methods: Information Sources (four disciplinary databases as the primary search; OpenAlex, SciSpace, and citation searching as secondary expansion strategies); Supplementary Note 1',
 '8': 'Methods: Search; Table 3; Supplementary Note 1 (full strategies for all sources); Supplementary Data 1 (Search_log)',
 '9': 'Methods: Selection of Sources of Evidence; Supplementary Data 1 (Primary_search_flow, Expansion_records)',
 '10': 'Methods: Data Charting Process; Supplementary Table S4',
 '11': 'Methods: Data Items; Supplementary Table S4',
 '14': 'Results: Selection of Sources of Evidence; Figure 1; Supplementary Table S3; Supplementary Data 1',
 '15': 'Results: Characteristics of Sources of Evidence; Table 4; Supplementary Table S2',
 '17': 'Results: Results of Individual Sources of Evidence; Supplementary Table S2',
 '18': 'Results: Evidence Map (Table 5); Four Models of Mobility in the Scholarship; Narrative Time in the Scholarship; Supplementary Data 1 (Table4_data, Table5_data)',
 '20': 'Discussion: Limitations; Methods: Validity of the Design',
 '22': 'Acknowledgements (end of the manuscript; funding details withheld for double-anonymised review and given in the cover letter). Funding of included sources not charted (Methods: Data Items)',
}
pages = {'1': '1', '2': '1', '3': '1–4', '4': '3–4', '5': '5', '6': '5–6', '7': '7', '8': '7–8', '9': '9', '10': '9', '11': '9–10', '12': '10', '13': '11',
         '14': '12', '15': '12–13', '16': '13', '17': '13', '18': '14–18', '19': '21', '20': '11, 23', '21': '24', '22': '32'}
# add a page column
tbl = t1._tbl
gc = tbl.tblGrid.findall(qn('w:gridCol'))
newgc = copy.deepcopy(gc[-1]); tbl.tblGrid.append(newgc)
for row in t1.rows:
    tcs = row._tr.findall(qn('w:tc'))
    if len(tcs) == 1 or (len(row.cells) > 1 and row.cells[0]._tc is row.cells[1]._tc):
        tcPr = tcs[0].get_or_add_tcPr(); gs = tcPr.find(qn('w:gridSpan'))
        if gs is None:
            from docx.oxml import OxmlElement
            gs = OxmlElement('w:gridSpan'); tcPr.append(gs); gs.set(qn('w:val'), '1')
        gs.set(qn('w:val'), str(int(gs.get(qn('w:val'))) + 1))
        continue
    tc = copy.deepcopy(tcs[-1]); row._tr.append(tc)
W1 = [1.7, 0.55, 3.3, 0.75]
for g, w in zip(tbl.tblGrid.findall(qn('w:gridCol')), W1): g.set(qn('w:w'), str(int(w * 1440)))
for row in t1.rows:
    cells = row.cells
    item = cells[1].text.strip()
    def setc(c, txt, bold=False):
        p0 = c.paragraphs[0]
        for r in p0.runs[1:]: r._r.getparent().remove(r._r)
        if p0.runs: p0.runs[0].text = txt
        else: p0.add_run(txt)
        if bold: p0.runs[0].bold = True
    if item == 'Item no.':
        setc(cells[-1], 'Page', bold=True)
    elif item in upd:
        setc(cells[2], upd[item]); setc(cells[3], pages[item])
    elif item in pages:
        setc(cells[3], pages[item])
    if cells[0]._tc is not cells[1]._tc:
        for c, w in zip(cells, W1): c.width = Inches(w)
for p in d.paragraphs:
    if p.text.startswith('Items follow the Preferred Reporting Items'):
        for r in p.runs[1:]: r._r.getparent().remove(r._r)
        p.runs[0].text = 'Items follow the Preferred Reporting Items for Systematic Reviews and Meta-Analyses extension for Scoping Reviews (Tricco et al., 2018). Locations refer to section headings, tables, and figures in the revised manuscript; page numbers refer to the clean revised manuscript as submitted.'

# ------------------------------------------------ S4 (portrait)
para('')
pb = d.add_paragraph(); pb.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
para('Supplementary Table S4. Data-charting form and codebook', bold=True)
form = [
 ['Source', 'Author(s), year of publication, publication venue', 'Copied from the source'],
 ['Search stage', 'Stage in which the source was retrieved', 'Primary database search or expansion search'],
 ['Publication type', 'Journal article; chapter in an edited volume; doctoral dissertation; book review in a peer-reviewed journal', 'Monographs, chapters of single-author monographs, and master’s or undergraduate theses are ineligible'],
 ['Text and focus', 'Primary text(s) discussed, or the genre-level subject', 'A source discussing several texts within a genre-level argument is coded to the genre'],
 ['Theoretical framework', 'Critical or theoretical approach the author employs', 'Free text (e.g. economic-historical, feminist, genre-theoretical)'],
 ['Principal themes and findings', 'Author’s primary findings related to mobility or temporality', 'Recorded in the reviewer’s own words; records what the author claims, not whether the claim is persuasive'],
 ['Mobility model', 'Category of mobility the source analyses (up to two categories)', 'Records the pattern analysed, not the author’s endorsement of it'],
 ['Treats narrative time', 'Whether the source analyses the arrangement of narrative time as a means of representing mobility', 'Yes only where the order, duration, repetition, or omission of events is analysed in the stated findings; otherwise No'],
]
table(['Field', 'Definition', 'Coding rule'], form, [1.6, 2.6, 2.3])
para('')
para('Codebook: mobility categories (defined before charting)', bold=True)
table(['Category', 'Definition'], [
 ['Meritocratic ascent', 'Mobility represented as the reward of virtue, effort, or merit, including studies that test or critique the Alger myth'],
 ['Performative refinement', 'Mobility depends on the successful performance of elite codes of manners, taste, and status; failure of performance is punished by exclusion'],
 ['Gendered labour', 'Women’s paid, caring, or emotional labour as the ground of standing, whether moral, symbolic, or economic'],
 ['Determinist constraint', 'Heredity, environment, or economic and technological forces limit or shape ascent and decline'],
 ['Realist framework', 'Residual category: a genre-level account of realism not attached to a single mobility model']], [1.8, 4.7])

# ------------------------------------------------ landscape section: S2, S3
sec = d.add_section(WD_SECTION.NEW_PAGE)
sec.orientation = WD_ORIENT.LANDSCAPE
if sec.page_width < sec.page_height: sec.page_width, sec.page_height = sec.page_height, sec.page_width
para('Supplementary Table S2. Charted data for the sources included in the scoping review (n = 84)', bold=True)
rows = []
for i, s in enumerate(S, 1):
    rows.append([i, charted[s[0]]['short_citation'], 'Primary' if s[1] == 'orig' else 'Expansion', ital(s[3]), s[7], ital(s[8]), '; '.join(s[5]), 'Yes' if s[6] == 'Y' else 'No'])
table(['#', 'Source and venue', 'Search stage', 'Primary text or focus', 'Theoretical framework', 'Principal themes (charted)', 'Mobility model', 'Treats narrative time'], rows, [0.3, 1.8, 0.55, 1.25, 1.2, 2.9, 1.1, 0.6], size=8.5)
para('Note. Principal themes are recorded in the reviewer’s own words. A source is coded to a second category where its argument spans two. Full citations are given in the reference list of the article (included sources are marked with an asterisk).', size=9)
pb = d.add_paragraph(); pb.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
para('Supplementary Table S3. Records excluded at full-text assessment in the expansion search, with reasons (21 records)', bold=True)
X3 = [('Strand (2008)', 'Vocal (im)propriety and the management of sociopolitical mobility in The Wide, Wide World and Ragged Dick', 'Chapter of a single-author monograph', 'Ineligible publication type'),
('Huber (2023)', '“A great blaze of electric light”: illuminating sleeplessness in Edith Wharton’s The House of Mirth', 'Chapter of a single-author monograph (Sleep fictions)', 'Ineligible publication type'),
('Humburg (2020)', 'Naturalist narratives of poverty', 'Chapter of a single-author monograph (Television and precarity)', 'Ineligible publication type'),
('Rohy (2019)', 'Chances are: contingency, queer theory, and American literature', 'Monograph', 'Ineligible publication type'),
('Lawson (2012)', 'Downwardly mobile: the changing fortunes of American realism', 'Monograph', 'Ineligible publication type'),
('Sherman (2013)', 'Sacramental shopping: Louisa May Alcott, Edith Wharton, and the spirit of modern consumerism', 'Monograph', 'Ineligible publication type'),
('Boone (2011)', 'Performative patriarchy in three turn-of-the-century naturalist novels', 'Master’s thesis', 'Ineligible publication type'),
('Roth (2013)', 'Socio-economic class mobility in American naturalist fiction', 'Master’s thesis', 'Ineligible publication type'),
('Fuqua (2014)', 'Windy City radicals: Sister Carrie, organized labor, and the problem of Chicago', 'Undergraduate independent-study thesis', 'Ineligible publication type'),
('Brenkman (2011)', 'Review of B. Robbins, Upward mobility and the common good', 'Book reviewed concerns mainly British and European fiction', 'Other works, media, or non-American focus'),
('Windon (2023)', 'Review of M. V. Dawson, Edith Wharton and the modern privileges of age', 'Focal text not substantially discussed', 'Other works, media, or non-American focus'),
('Luedecke (2019)', 'Financial frictions: money and materiality in American literary naturalism, 1890–1925', 'Doctoral dissertation on other naturalist texts; no focal text or genre-level account', 'Other works, media, or non-American focus'),
('Ellis (2006)', 'Temporality and queer consciousness in The House of Mirth', 'Study of the 2000 film adaptation', 'Other works, media, or non-American focus'),
('Rorty (1989)', 'The barber of Kasbeam: Nabokov on cruelty', 'Unrelated to the focal texts', 'Other works, media, or non-American focus'),
('Moon (1991)', '“The gentle boy from the dangerous classes”', 'Reprint of Moon (1987) in an edited volume', 'Reprint of included study or duplicate record'),
('Moon (2023)', '“The gentle boy from the dangerous classes”', 'Reprint of Moon (1987) in an edited volume', 'Reprint of included study or duplicate record'),
('Kassanoff (2003)', 'Extinction, taxidermy, tableaux vivants', 'Reprint of Kassanoff (2000) in a casebook', 'Reprint of included study or duplicate record'),
('Huber (2023)', '“A great blaze of electric light”', 'Second record of the same chapter', 'Reprint of included study or duplicate record'),
('Luo (2026)', 'A study of class mobility and the alienation of needs in Sister Carrie from a naturalist perspective', 'Article in Chinese', 'Not in English'),
('An (2026)', 'The promise of a “happy home”: cruel optimism in Edith Wharton’s The House of Mirth', 'Article in Korean', 'Not in English'),
('Nackenoff (2010)', 'Keeping New England’s factories off limits: Horatio Alger’s erasure of the industrial landscape', 'Place and type of publication could not be verified', 'Publication type not verifiable')]
table(['Record', 'Title', 'Detail', 'Reason'], [[a, ital(b), ital(c), r] for a, b, c, r in X3], [1.3, 3.8, 2.6, 2.0])
para('Note. Reason categories match Fig. 1: ineligible publication type, 9; other works, media, or non-American focus, 5; reprint of an included study or duplicate record, 4; not in English, 2; publication type not verifiable, 1. Full-text exclusions in the primary search (n = 50) were recorded collectively by reason, without record-level detail (Supplementary Data 1, sheet Primary_search_flow).', size=9)
cp = d.core_properties; cp.author = ''; cp.last_modified_by = ''; cp.title = 'Supplementary Information'
d.save('final/Supplementary_Information_HSSC.docx'); print('saved SI')
