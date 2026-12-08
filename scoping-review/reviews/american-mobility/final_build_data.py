"""Build Supplementary Data 1 (Excel): search log, screening logs, charting form, charted data, synthesis tables."""
import json, csv, re, collections, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
sys.argv = ['x', sys.argv[1]]
exec(open('charting/coding.py').read()); exec(open('charting/refs.py').read())
recs = json.load(open('data/records.json')); recs = recs if isinstance(recs, list) else list(recs.values())
byid = {r['id']: r for r in recs}
sg = {x['id']: x for x in csv.DictReader(open('screening/ta_R1_prescreen_suggestions.csv'))}
charted = {x['key']: x for x in csv.DictReader(open('charting/charted_sources.csv'))}
low = lambda s: (s or '').lower()

FT_EXCL = [  # (title substring, year or None, reason category, detail)
 ('vocal (im)propriety', None, 'Ineligible publication type', 'Chapter of a single-author monograph'),
 ('a great blaze of electric light', 'Illuminating', 'Ineligible publication type', 'Chapter of a single-author monograph (Sleep fictions)'),
 ('a great blaze of electric light', None, 'Duplicate record', 'Second record of the same chapter'),
 ('naturalist narratives of poverty', None, 'Ineligible publication type', 'Chapter of a single-author monograph (Television and precarity)'),
 ('chances are', None, 'Ineligible publication type', 'Monograph'),
 ('downwardly mobile', None, 'Ineligible publication type', 'Monograph'),
 ('sacramental shopping', None, 'Ineligible publication type', 'Monograph'),
 ('performantive patriarchy', None, 'Ineligible publication type', 'Master’s thesis'),
 ('socio-economic class mobility in american naturalist', None, 'Ineligible publication type', 'Master’s thesis'),
 ('windy city radicals', None, 'Ineligible publication type', 'Undergraduate independent-study thesis'),
 ('bruce robbins', None, 'Other works or non-American focus', 'Book reviewed concerns mainly British and European fiction'),
 ('modern privileges of age', None, 'Other works or non-American focus', 'Focal text not substantially discussed'),
 ('financial frictions', None, 'Other works or non-American focus', 'Other naturalist texts; no focal text or genre-level account'),
 ('temporality and queer consciousness', None, 'Other works or media', 'Study of the 2000 film adaptation'),
 ('barber of kasbeam', None, 'Other works or media', 'Unrelated to the focal texts'),
 ('extinction, taxidermy', '2003', 'Reprint of included study', 'Reprint of Kassanoff (2000)'),
 ('a study of class mobility and the alienation', None, 'Not in English', 'Article in Chinese'),
 ('the promise of a', None, 'Not in English', 'Article in Korean'),
 ('keeping new england', None, 'Publication type not verifiable', 'Place and type of publication could not be verified'),
]
TA_REASON = {
 'Focal text or genre not substantially discussed': 'No focal text or genre, or other works only',
 'Focal text or genre not substantially discussed (single passing mention in abstract)': 'Focal text mentioned only in passing',
 'Mobility, class, gender or determinism not addressed': 'No attention to mobility, class, gender, or determinism',
}
def ta_reason(x):
    r = x['suggested_reason']
    if r in TA_REASON: return TA_REASON[r]
    return 'Other ineligible on title (adaptation, translation, teaching note, editorial, monograph, or non-scholarly)'

def match_key(r):
    t = low(r['title'])
    for s in S:
        if s[1] != 'supp': continue
        if any(p in t for p in s[2].split('|')):
            return s[0]
    return None

rows = []
for r in recs:
    r = dict(r); r['year'] = str(r['year'] or '')
    row = dict(record_id=r['id'], source=r['source'].replace(' (studies cited in manuscript outside mapped evidence)', ''),
               title=r['title'], authors='; '.join(r['authors'][:3]) + (' et al.' if len(r['authors']) > 3 else ''),
               year=r['year'], venue=r['venue'], doi=r['doi'], url=r['url'],
               dedup='', ta_decision='', ta_reason='', ft_decision='', ft_reason='', included_as='')
    if r.get('duplicate_of'):
        row['dedup'] = f"Duplicate of {r['duplicate_of']}"
        rows.append(row); continue
    x = sg[r['id']]
    if x['tier'] == 'mapped' and 'labor of words' not in low(r['title']) and not (r['year'] == '1988' and 'social construction' in low(r['title'])):
        row['dedup'] = 'Removed: study already included from the primary search'
        rows.append(row); continue
    row['dedup'] = 'Unique'
    if x['suggested_decision'] == 'exclude' or (r['year'] == '1988' and 'social construction' in low(r['title'])):
        row['ta_decision'] = 'Exclude'
        row['ta_reason'] = 'Other ineligible on title (adaptation, translation, teaching note, editorial, monograph, or non-scholarly)' if r['year'] == '1988' and 'social construction' in low(r['title']) else ta_reason(x)
        rows.append(row); continue
    row['ta_decision'] = 'Include for full text'
    hit = None
    for sub, yr, cat, det in FT_EXCL:
        if sub in low(r['title']) and (yr is None or yr in (r['year'] or '') or (yr == 'Illuminating' and 'illuminating' in low(r['title']))):
            if sub == 'a great blaze of electric light' and yr is None and 'illuminating' in low(r['title']):
                continue
            hit = (cat, det); break
    if 'gentle boy from the dangerous' in low(r['title']) and r['year'] != '1987':
        hit = ('Reprint of included study', 'Reprint of Moon (1987)')
    if hit:
        row['ft_decision'] = 'Exclude'; row['ft_reason'] = f'{hit[0]}: {hit[1]}'
    else:
        k = match_key(r)
        assert k, r['title']
        row['ft_decision'] = 'Include'; row['included_as'] = charted[k]['short_citation']
    rows.append(row)
c = collections.Counter((x['dedup'] if x['dedup'] != 'Unique' else 'Unique', x['ta_decision'], x['ft_decision']) for x in rows)
for k, v in sorted(c.items(), key=lambda kv: -kv[1]): print(v, k)
inc = [x for x in rows if x['ft_decision'] == 'Include']
print('included', len(inc), len({x['included_as'] for x in inc}))
print(collections.Counter(x['ta_reason'] for x in rows if x['ta_decision'] == 'Exclude'))
print(collections.Counter(x['ft_reason'].split(':')[0] for x in rows if x['ft_decision'] == 'Exclude'))
json.dump(rows, open(sys.argv[1] + '/round2_log.json', 'w'))

# ------------------------------------------------------------------ workbook
for x in rows:
    x['ft_reason'] = x['ft_reason'].replace('Duplicate record:', 'Reprint of included study or duplicate record:').replace('Reprint of included study:', 'Reprint of included study or duplicate record:')
wb = Workbook()
H = Font(bold=True); FILL = PatternFill('solid', fgColor='DDEBF7'); TODO = PatternFill('solid', fgColor='FFFF00')
def sheet(name, header, data, widths=None):
    ws = wb.create_sheet(name)
    ws.append(header)
    for c in ws[1]: c.font = H; c.fill = FILL; c.alignment = Alignment(wrap_text=True, vertical='top')
    for r in data: ws.append(r)
    for i, w in enumerate(widths or [], 1): ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = 'A2'
    return ws
ws = wb.active; ws.title = 'README'
readme = [
 'Supplementary Data 1. Search log, records, screening decisions, charting form, charted data and synthesis tables',
 'Social mobility in American realism and naturalism: a PRISMA-ScR scoping review of narrative mobility, determinism, and fragmented temporal structures',
 '',
 'Sheets',
 'Search_log: every search in both stages (primary database search; supplementary expansion search), with source, platform, date, fields, query, limits and number of records.',
 'Primary_search_flow: primary database search (MLA International Bibliography, JSTOR, Project MUSE, ProQuest Dissertations and Theses): stage counts with arithmetic checks, a flow diagram linked to the counts, the reasons for full-text exclusion, and the 17 included sources. Record-level exports from this stage were not retained.',
 'Expansion_records: all 1,514 records from the supplementary expansion search (secondary strategies: OpenAlex, SciSpace, citation searching) with de-duplication status, title-and-abstract decision and reason, full-text decision and reason, and the included source each record corresponds to.',
 'Charting_form: the data-charting form and codebook (also Supplementary Table S4).',
 'Charted_data: charted data for the 84 included sources (also Supplementary Table S2).',
 'Table4_data and Table5_data: counts underlying Tables 4 and 5 of the article.',
 '',
 'Notes',
 'Abstracts are not reproduced because they are copyrighted by their publishers. Records are identified by bibliographic details and, where available, DOI or URL.',
 'Record IDs in Expansion_records are internal identifiers; “Duplicate of” gives the ID of the record retained.',
 'All screening decisions were made by a single reviewer, as reported in the article.',
 'Record-level exports from the primary database search were not retained. That stage is documented by its per-database yields (from the author’s search notes), stage counts, collective exclusion reasons, and included sources (sheet Primary_search_flow).',
]
for line in readme: ws.append([line])
ws['A1'].font = Font(bold=True, size=12); ws.column_dimensions['A'].width = 150

Q = json.load(open('imports/scispace_2026-12-02.csv.queries.json'))
oa_q = '("Ragged Dick" OR "Horatio Alger" OR "Hospital Sketches" OR "House of Mirth" OR "Sister Carrie" OR "American naturalism" OR "American literary naturalism" OR "American realism" OR "American literary realism") AND (mobility OR class OR status OR success OR ambition OR determinism OR consumption OR gender OR labor OR labour OR time OR temporality OR serial OR market)'
r1_pairs = ['"American realism" AND "social mobility"', '"American naturalism" AND "determinism"', '"House of Mirth" AND "mobility"', '"Sister Carrie" AND "consumption"', '"Hospital Sketches" AND "gender"', '"Ragged Dick" AND "class"', '"fragmented temporality" AND "narrative"']
log = []
for db, n_db in [('MLA International Bibliography', 125), ('JSTOR', 78), ('Project MUSE', 62), ('ProQuest Dissertations and Theses', 47)]:
    log.append(['Primary database search', db, {'MLA International Bibliography': 'EBSCOhost', 'JSTOR': 'jstor.org', 'Project MUSE': 'muse.jhu.edu', 'ProQuest Dissertations and Theses': 'ProQuest'}[db], '2026-09-02', 'Not recorded', ' ; '.join(r1_pairs), 'Publication date 1978–2026; English', f'{n_db} (from the author’s search notes; export not retained)'])
log.append(['Primary database search', 'All four databases', '', '2026-09-02', '', '', '', 312])
log.append(['Expansion search (secondary strategy)', 'OpenAlex', 'OpenAlex API (api.openalex.org/works)', '2026-12-02', 'Titles and abstracts (filter title_and_abstract.search)', oa_q, 'publication_year 1978–2026; language applied at screening', 1063])
for q, n in Q:
    log.append(['Expansion search (secondary strategy)', 'SciSpace', 'SciSpace semantic search (scispace.com)', '2026-12-02', 'Full record (semantic relevance ranking)', q + ' year:1978-2026 limit:50', 'Publication year 1978–2026; 50 highest-ranked results; language applied at screening', n])
log.append(['Expansion search (secondary strategy)', 'SciSpace (unique records across the 12 questions)', '', '2026-12-02', '', '', '', 436])
log.append(['Expansion search (secondary strategy)', 'Citation searching', 'Studies cited as context in the manuscript, including those from a preliminary scan of Semantic Scholar and OpenAlex (November 2026)', '2026-12-02', '', '', '', 15])
ws = sheet('Search_log', ['Search stage', 'Source', 'Platform', 'Date', 'Fields', 'Query or question', 'Limits', 'Records'], log, [8, 30, 40, 22, 30, 90, 40, 10])
for row in ws.iter_rows(min_row=2):
    for c in row:
        if isinstance(c.value, str) and 'TO BE COMPLETED' in c.value: c.fill = TODO

# ---- primary database search: stage-level flow (record-level exports were not retained)
from openpyxl.styles import Border, Side
ws = wb.create_sheet('Primary_search_flow')
thin = Side(style='thin', color='000000'); box = Border(left=thin, right=thin, top=thin, bottom=thin)
ws['A1'] = 'Stage'; ws['B1'] = 'Count'
for c in (ws['A1'], ws['B1']): c.font = H; c.fill = FILL
flow = [('Records identified', 312), ('Duplicates removed', 108), ('Records screened', '=B2-B3'), ('Records excluded at title/abstract', 137),
        ('Full texts assessed', '=B4-B5'), ('Full texts excluded', 50), ('Sources included', '=B6-B7')]
for r, (a, b) in enumerate(flow, 2):
    ws.cell(r, 1, a); ws.cell(r, 2, b)
ws['D2'] = 'Records identified, by database (from the author’s search notes; exports not retained)'; ws['D2'].font = H
for k, (db, n_db) in enumerate([('MLA International Bibliography', 125), ('JSTOR', 78), ('Project MUSE', 62), ('ProQuest Dissertations and Theses', 47)], 3):
    ws.cell(k, 4, db); ws.cell(k, 5, n_db)
ws['D7'] = 'Sum of database yields'; ws['E7'] = '=SUM(E3:E6)'; ws['D7'].font = H
ws['D8'] = 'Equals records identified'; ws['E8'] = '=IF(E7=B2,"OK","CHECK")'
ws['A10'] = 'Arithmetic checks'; ws['A10'].font = H
ws['A11'] = 'Records screened = 204'; ws['B11'] = '=IF(B4=204,"OK","CHECK")'
ws['A12'] = 'Full texts assessed = 67'; ws['B12'] = '=IF(B6=67,"OK","CHECK")'
ws['A13'] = 'Sources included = 17'; ws['B13'] = '=IF(B8=17,"OK","CHECK")'
ws['A14'] = 'Included sources listed below (row 36 onward)'; ws['B14'] = '=IF(COUNTA(A36:A52)=B8,"OK","CHECK")'
ws.column_dimensions['A'].width = 38; ws.column_dimensions['B'].width = 10
# cell-based flow diagram (boxes linked to the counts)
for col, w in zip('DEFGH', [30, 8, 30, 4, 30]): ws.column_dimensions[col].width = w
ws['D22'] = 'Flow of sources: primary database search (2 September 2026)'; ws['D22'].font = Font(bold=True, size=12)
def boxcell(ref, formula):
    c = ws[ref]; c.value = formula; c.border = box; c.alignment = Alignment(wrap_text=True, horizontal='center', vertical='center')
    ws.row_dimensions[c.row].height = 42
boxcell('D24', '="Records identified from four databases"&CHAR(10)&"(n = "&TEXT(B2,"#,##0")&")"')
ws['D25'] = '↓'; ws['E24'] = '→'
boxcell('F24', '="Duplicates removed"&CHAR(10)&"(n = "&TEXT(B3,"#,##0")&")"')
boxcell('D26', '="Records screened (title and abstract)"&CHAR(10)&"(n = "&TEXT(B4,"#,##0")&")"')
ws['D27'] = '↓'; ws['E26'] = '→'
boxcell('F26', '="Records excluded"&CHAR(10)&"(n = "&TEXT(B5,"#,##0")&")"')
boxcell('D28', '="Full texts assessed for eligibility"&CHAR(10)&"(n = "&TEXT(B6,"#,##0")&")"')
ws['D29'] = '↓'; ws['E28'] = '→'
boxcell('F28', '="Full texts excluded (n = "&TEXT(B7,"#,##0")&"): non-American focus; no sustained engagement with the texts or genres; no attention to mobility, class, gender, or determinism"')
ws.row_dimensions[28].height = 75
boxcell('D30', '="Sources included"&CHAR(10)&"(n = "&TEXT(B8,"#,##0")&")"')
for ref in ('D25', 'D27', 'D29', 'E24', 'E26', 'E28'):
    ws[ref].alignment = Alignment(horizontal='center', vertical='center'); ws[ref].font = Font(size=14, bold=True)
ws['D31'] = ('Note. Primary search across four databases (MLA International Bibliography, JSTOR, Project MUSE, ProQuest Dissertations and Theses). '
             'Record-level exports were not retained; per-database yields (cells D3:E6) are taken from the author’s search notes and sum to the combined total. '
             'Full-text exclusion reasons were recorded collectively, without counts by reason.')
ws.merge_cells('D31:H33'); ws['D31'].alignment = Alignment(wrap_text=True, vertical='top')
ws['A16'] = 'Reasons for full-text exclusion (recorded collectively, without counts by reason)'; ws['A16'].font = H
for k, t in enumerate(['Primary focus on non-American literature', 'No sustained analytical engagement with the four texts or the genres',
                       'No attention to social mobility, class, gender, or determinism'], 17):
    ws.cell(k, 1, '• ' + t)
ws['A35'] = 'Sources included from the primary database search (n = 17)'; ws['A35'].font = H
for k, s_ in enumerate([s for s in S if s[1] == 'orig'], 36):
    ws.cell(k, 1, charted[s_[0]]['short_citation']); ws.cell(k, 2, s_[3])
ws.column_dimensions['B'].width = 10


ws = sheet('Expansion_records', ['Record ID', 'Source', 'Title', 'Authors', 'Year', 'Venue', 'DOI', 'URL', 'De-duplication', 'Title/abstract decision', 'Title/abstract reason', 'Full-text decision', 'Full-text reason', 'Included as'],
           [[x['record_id'], x['source'], x['title'], x['authors'], x['year'], x['venue'], x['doi'], x['url'], x['dedup'], x['ta_decision'], x['ta_reason'], x['ft_decision'], x['ft_reason'], x['included_as']] for x in rows],
           [13, 18, 60, 30, 7, 30, 28, 30, 30, 18, 40, 14, 45, 40])

form = [
 ['Source', 'Author(s), year of publication, publication venue', 'Free text', 'Copied from the source'],
 ['Search stage', 'Stage in which the source was retrieved', 'Primary / Expansion', ''],
 ['Publication type', 'Type of publication', 'Journal article / Chapter in edited volume / Doctoral dissertation / Book review', 'Monographs, chapters of single-author monographs and master’s or undergraduate theses are ineligible'],
 ['Text and focus', 'Primary text(s) discussed, or the genre-level subject', 'Ragged Dick and the Alger myth / Hospital Sketches and Alcott / The House of Mirth / Sister Carrie / Sister Carrie and The House of Mirth (comparative) / Naturalism (genre-level) / Realism (genre-level)', 'A source discussing several texts within a genre-level argument is coded to the genre'],
 ['Theoretical framework', 'Critical or theoretical approach the author employs', 'Free text (e.g. economic-historical, feminist, genre-theoretical)', ''],
 ['Principal themes and findings', 'Author’s primary findings related to mobility or temporality', 'Free text, in the reviewer’s own words', 'Records what the author claims, not whether the claim is persuasive'],
 ['Mobility model', 'Category of mobility the source analyses (up to two)', 'Meritocratic ascent / Performative refinement / Gendered labour / Determinist constraint / Realist framework', 'See definitions below; records the pattern analysed, not the author’s endorsement of it'],
 ['Treats narrative time', 'Whether the source analyses the arrangement of narrative time as a means of representing mobility', 'Yes / No', 'Yes only where order, duration, repetition or omission of events is analysed in the stated findings'],
 ['Category: Meritocratic ascent', 'Mobility represented as the reward of virtue, effort or merit, including studies that test or critique the Alger myth', '', ''],
 ['Category: Performative refinement', 'Mobility depends on the successful performance of elite codes of manners, taste and status; failure of performance is punished by exclusion', '', ''],
 ['Category: Gendered labour', 'Women’s paid, caring or emotional labour as the ground of standing, whether moral, symbolic or economic', '', ''],
 ['Category: Determinist constraint', 'Heredity, environment, economic or technological forces limit or shape ascent and decline', '', ''],
 ['Category: Realist framework', 'Genre-level account of realism not attached to a single mobility model (residual category)', '', ''],
]
sheet('Charting_form', ['Field or category', 'Definition', 'Values', 'Coding rule'], form, [32, 70, 70, 60])
sheet('Charted_data', ['Key', 'Search stage', 'Primary text or focus', 'Publication type', 'Mobility model', 'Treats narrative time', 'Theoretical framework', 'Principal themes (charted)', 'Source and venue'],
      [[x['key'], {'first': 'Primary', 'second': 'Expansion'}[x['round']], x['primary_text_or_focus'], x['publication_type'], x['mobility_model'], x['treats_narrative_time'], x['framework'], x['principal_themes'], x['short_citation']] for x in charted.values()],
      [18, 8, 30, 14, 40, 10, 30, 80, 50])
# synthesis tables
yr = lambda k: int(re.search(r'\d{4}', k).group())
dec = lambda y: '1970s' if y < 1980 else '1980s' if y < 1990 else '1990s' if y < 2000 else '2000s' if y < 2010 else '2010s' if y < 2020 else '2020s'
t4 = []
for lab, f in [('Publication type', lambda s: {'article': 'Peer-reviewed journal article', 'chapter': 'Chapter in edited volume', 'dissertation': 'Doctoral dissertation', 'review': 'Book review in peer-reviewed journal'}[s[4]]), ('Decade of publication', lambda s: dec(yr(s[0]))), ('Primary text or focus', lambda s: s[3]), ('Treats narrative time explicitly', lambda s: 'Yes' if s[6] == 'Y' else 'No')]:
    c = collections.Counter((f(s), s[1]) for s in S)
    for v in sorted({k[0] for k in c}):
        t4.append([lab, v, c[(v, 'orig')], c[(v, 'supp')], c[(v, 'orig')] + c[(v, 'supp')]])
sheet('Table4_data', ['Characteristic', 'Value', 'Primary databases', 'Expansion strategies', 'Total'], t4, [30, 50, 12, 12, 10])
models = [MA, PR, GL, DC, RF]; X = collections.defaultdict(collections.Counter); G = collections.Counter(s[3] for s in S)
for s in S:
    for m in s[5]: X[s[3]][m] += 1
t5 = [[g] + [X[g][m] for m in models] + [G[g]] for g in [RD, HM, HS, SC, CMP, NAT, REA]]
t5.append(['Total'] + [sum(X[g][m] for g in X) for m in models] + [84])
sheet('Table5_data', ['Text or focus'] + models + ['Sources (n)'], t5, [45, 14, 14, 14, 14, 14, 10])
import os; os.makedirs('final', exist_ok=True)
wb.properties.creator = ''; wb.properties.lastModifiedBy = ''
wb.save('final/Supplementary_Data_1_HSSC.xlsx'); print('saved workbook')
