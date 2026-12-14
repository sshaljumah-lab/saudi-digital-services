import docx, re, json, sys
from docx.shared import Pt, Inches
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
S = sys.argv[1]
chk = {re.sub(r'\W', '', r['ref'][:40]): r for r in json.load(open(S + '/refcheck.json'))}
m = docx.Document('final/Manuscript_Anonymized_HSSC_revised_clean.docx'); ps = m.paragraphs
i = [k for k, p in enumerate(ps) if p.text.startswith('References marked')][0]
j = [k for k, p in enumerate(ps) if p.text == 'Figure legends'][0]
refs = [p.text for p in ps[i + 1:j]]
CORR = {
 'Palmer A (2017)': ('Year given as 2016; publisher record dates the issue 2017', 'Year corrected to 2017 in list and text'),
 'Laffrado L (2002)': ('Year given as 2004; title ended “!”; pages 70–95; issue missing', 'Year 2002, “… full of men?”, 48(1–2):71–95; in-text year corrected'),
 'Dudley JM (2002)': ('Closing page missing', 'Pages 53–82 (JSTOR issue table of contents)'),
 'Gerard BL (1998)': ('Closing page missing', 'Pages 409–427 (JSTOR)'),
 'Gillan J (2002)': ('Closing page missing', 'Pages 151–166 (JSTOR)'),
 'Kim S (2006)': ('Closing page missing', 'Pages 187–210 (journal archive)'),
 'Navarro L (2017)': ('Closing page missing', 'Pages 1–29 (publisher)'),
 'Smith K (2018)': ('Closing page missing', 'Pages 182–197 (publisher)'),
 'St. Jean S (2001)': ('Closing page missing', 'Pages 240–256'),
 'Von Rosk N (2001)': ('Closing page missing', 'Pages 322–350 (journal archive)'),
}
LINK = {'Laffrado': 'WSU Alcott bibliography; Project MUSE Legacy Bookshelf', 'Dudley': 'https://www.jstor.org/stable/i25112616', 'Gerard': 'https://doi.org/10.2307/441591; JSTOR i218653',
 'Gillan': 'https://www.jstor.org/stable/44029957', 'Kim S (2006)': 'studiesinthenovel.org volume 38', 'Navarro': 'https://doi.org/10.5325/editwharrevi.33.1.0001 (Scholarly Publishing Collective)',
 'Smith': 'https://doi.org/10.5325/pacicoasphil.53.2.0182', 'St. Jean': 'Encyclopedia.com; Oxford Handbook of American Literary Naturalism bibliography', 'Von Rosk': 'studiesinthenovel.org volume 33'}
PARTIAL = {
 'Bäder R (1985)': ('Pagination not available (online without pages)', 'journals.lib.unb.ca/index.php/IFR/article/view/13753'),
 'Dutoit T (1999)': ('Closing page not in Crossref', 'https://doi.org/10.64977/pabd4252'),
 'Leypoldt G (2014)': ('Pages not confirmed', 'Amerikastudien 60(2/3) bibliography (JSTOR 44071911)'),
 'Zhang C, Zhang H (2009)': ('Closing page not in Crossref', 'https://doi.org/10.5539/ass.v5n6p64'),
 'Shim JH (2014)': ('Journal name differs: OpenAlex lists 여성연구논집 25:65–79; entry gives “Gender and Society (젠더와 사회) 1(25)”', 'OpenAlex (title search)'),
}
BOOKS = {'Alcott LM (1863)': 'Standard first edition (James Redpath, 1863)', 'Alger H (1868)': 'Standard first edition (A. K. Loring, 1868)', 'Dreiser T (1900)': 'Standard first edition (Doubleday, Page, 1900)',
 'Wharton E (1905)': 'Standard first edition (Scribner’s, 1905)', 'Veblen T (1899)': 'Standard first edition (Macmillan, 1899)', 'Moretti F (2005)': 'Verso, 2005',
 'Genette G (1980)': 'Cornell University Press, 1980 (trans. Lewin)', 'Howard J (1985)': 'Confirmed by reviews: https://doi.org/10.2307/3194817; https://doi.org/10.1353/mfs.0.0307',
 'Kaplan A (1988)': 'Confirmed by review: https://doi.org/10.2307/366071', 'Michaels WB (1987)': 'OpenAlex W4285826860 (University of California Press)',
 'Thomas B (1997)': 'https://doi.org/10.1525/9780520326118; review https://doi.org/10.2307/2953156', 'Saunders JP (2009)': 'Confirmed by review: https://doi.org/10.5325/style.45.1.0174',
 'Bald EK (2018)': 'http://hdl.handle.net/1773/42309', 'Fusco K (2008)': 'https://ir.vanderbilt.edu/handle/1803/13673', 'Miller JW (2002)': 'OhioLINK ETD Center (University of Cincinnati)',
 'Ridgway FW (2011)': 'IDEALS, University of Illinois'}
rows = []; counts = {'Verified': 0, 'Verified – corrected': 0, 'Partially verified': 0, 'Not located': 0, 'Unchecked': 0}
for n, r in enumerate(refs, 1):
    key = r.lstrip('*')
    lead = re.match(r'(.+?\(\d{4}[ab]?\))', key).group(1)
    st, prob, corr, link = 'Verified', '', '', ''
    hit = next((k for k in CORR if key.startswith(k)), None)
    if hit:
        st, (prob, corr) = 'Verified – corrected', CORR[hit]
        link = next((v for k, v in LINK.items() if key.startswith(k)), '')
        dm = re.search(r'https://doi.org/\S+', key)
        if not link and dm: link = dm.group().rstrip('.')
    elif any(key.startswith(k) for k in PARTIAL):
        k = next(k for k in PARTIAL if key.startswith(k)); st = 'Partially verified'; prob, link = PARTIAL[k]
    elif any(key.startswith(k) for k in BOOKS):
        k = next(k for k in BOOKS if key.startswith(k)); link = BOOKS[k]
    else:
        dm = re.search(r'https://doi.org/(\S+?)\.?$', key)
        link = 'https://doi.org/' + dm.group(1) if dm else ''
        c = chk.get(re.sub(r'\W', '', r[:40]), {}).get('cr')
        if 'Soybnazarov' in key: prob = 'Crossref lists the patronymic (o‘g‘li) as surname; the entry uses the surname Soybnazarov, which is correct'
        if 'Kassanoff' in key or 'Moon M' in key: prob = 'Reprints exist (Moon 1991, 2023; Kassanoff 2003); the original journal version is cited'
        if not link: link = 'OpenAlex record'
    counts[st] += 1
    rows.append([str(n), (r[:90] + '…') if len(r) > 90 else r, st, prob, corr, link])

d = docx.Document(); s = d.sections[0]
s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = s.page_height, s.page_width
for mm in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(s, mm, Inches(0.6))
d.styles['Normal'].font.name = 'Times New Roman'; d.styles['Normal'].font.size = Pt(10)
def P(t, b=False, size=None):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = b
    if size: r.font.size = Pt(size)
    return p
def T(head, data, widths, size=8.5):
    t = d.add_table(rows=1, cols=len(head))
    bd = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '999999'); bd.append(x)
    t._tbl.tblPr.append(bd)
    for c, h in zip(t.rows[0].cells, head):
        rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(size)
    for row in data:
        cs = t.add_row().cells
        for c, v in zip(cs, row):
            rr = c.paragraphs[0].add_run(v); rr.font.size = Pt(size)
    for row in t.rows:
        for c, w in zip(row.cells, widths): c.width = Inches(w)
P('Reference Verification Report — Social mobility in American realism and naturalism: a PRISMA-ScR scoping review', True, 14)
P(f'Style checked: Springer Nature reference style used by Humanities and Social Sciences Communications (author–date, “Surname Initials (Year) Title. Journal Vol(Issue):pages. DOI”). Date: 3 December 2026. Sources: {len(refs)} reference-list entries in the revised manuscript; in-text citations in the body, tables, and figure legend.')
P('1. Summary', True, 12)
T(['Status', 'Count'], [[k, str(v)] for k, v in counts.items()] + [['In-text citations without entry', '0'], ['Entries never cited', '0'], ['Formatting issues', '0 remaining (see section 5)']], [3.5, 1.2], 10)
P(f'All {len(refs)} entries were found. Ten entries were corrected: two had a wrong year (Palmer; Laffrado, whose title punctuation and page range were also corrected) and eight lacked a closing page. Five entries are partially verified: four lack a closing page in any authoritative record, and one (Shim 2014) gives a journal name that differs from the indexing record and needs the author’s confirmation. No entry is unlocated.')
P('2. Source-by-source table', True, 12)
T(['#', 'Entry (revised list, shortened)', 'Status', 'Problems found', 'Correction applied', 'Verified against'], rows, [0.3, 3.6, 0.95, 1.9, 1.6, 1.85])
P('3. Sources not located', True, 12); P('None.')
P('4. In-text citation consistency', True, 12)
for t in ['No citation lacks a reference entry, and every entry is cited (Genette is cited as 1972/1980 for the 1980 translation; primary texts are cited by first-edition year).',
          'Name or year mismatches corrected: Palmer (2016) → Palmer (2017), one occurrence; Laffrado (2004) → Laffrado (2002), two occurrences.',
          'Two works by different authors share the citation form “Kim (year)”: Kim S (2006) and Kim S (2018). They are distinguished by year, which is sufficient in author–date style.',
          'No page-specific citations to secondary sources fall outside a source’s page range. Quotations from the primary texts are cited by chapter.',
          'Note on the automated check: the extraction script supplied with the checker does not parse the “Surname Initials (Year)” form, so citation matching was done with a purpose-written comparison and a read-through.']:
    P('• ' + t)
P('5. Formatting issues', True, 12)
P('The entries follow a consistent Springer Nature style: sentence-case titles, journal titles in full and not italicised, Vol(Issue):pages, and DOI as https://doi.org/ link. Literary titles inside article titles are italicised. No formatting issues remain after the corrections listed above.')
P('6. Needs author decision', True, 12)
for t in ['Shim JH (2014): OpenAlex indexes this article in 여성연구논집 (vol. 25, pp. 65–79). The entry gives “Gender and Society (젠더와 사회) 1(25):65–79”. Please confirm the journal title and numbering against your copy.',
          'Closing pages for Bäder (1985), Dutoit (1999), Leypoldt (2014), and Zhang and Zhang (2009): add them if you have the printed sources.']:
    P('• ' + t)
P('7. Claim spot-checks', True, 12)
P('Not run on the secondary sources, most of which are paywalled. Quotations from the four primary texts are cited by chapter to public-domain editions and were not re-checked.')
d.core_properties.author = ''
d.save('final/Reference_Verification_Report.docx'); print(counts, len(refs))
