"""Point-by-point response to the editor (anonymised)."""
import docx, re
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = docx.Document()
st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
for s in d.sections:
    s.left_margin = s.right_margin = Inches(1); s.top_margin = s.bottom_margin = Inches(1)

def P(text='', bold=False, italic=False, size=None, align=None, after=6, indent=None):
    p = d.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    if indent: p.paragraph_format.left_indent = Inches(indent)
    if align: p.alignment = align
    for part in re.split(r'(\*\*.+?\*\*|_.+?_)', text):
        if not part: continue
        b = part.startswith('**'); i = part.startswith('_') and not b
        r = p.add_run(part[2:-2] if b else part[1:-1] if i else part)
        r.bold = bold or b; r.italic = italic or i
        if size: r.font.size = Pt(size)
    return p
def H(text): return P(text, bold=True, size=13, after=6)
def bullet(text, level=0):
    p = P('• ' + text, indent=0.3 + 0.3 * level, after=3)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    return p
def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:fill'), fill); tcPr.append(sh)
def comment_box(label, text):
    t = d.add_table(rows=1, cols=1)
    tblPr = t._tbl.tblPr; bd = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right'):
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '7F7F7F'); bd.append(x)
    tblPr.append(bd)
    c = t.rows[0].cells[0]; shade(c, 'F2F2F2')
    p = c.paragraphs[0]; r = p.add_run(label + ' '); r.bold = True
    r = p.add_run(text); r.italic = True
    d.add_paragraph().paragraph_format.space_after = Pt(2)
def loc_table(rows):
    t = d.add_table(rows=1, cols=3)
    tblPr = t._tbl.tblPr; bd = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), 'A6A6A6'); bd.append(x)
    tblPr.append(bd)
    for c, h in zip(t.rows[0].cells, ['Change', 'Location in the revised manuscript', 'Page']):
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(10.5); shade(c, 'DDEBF7')
    for row in rows:
        cs = t.add_row().cells
        for c, v in zip(cs, row):
            for part in re.split(r'(_.+?_)', v):
                if not part: continue
                r = c.paragraphs[0].add_run(part[1:-1] if part.startswith('_') else part); r.italic = part.startswith('_'); r.font.size = Pt(10.5)
    for row in t.rows:
        for c, w in zip(row.cells, [2.6, 3.1, 0.8]): c.width = Inches(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)

# ------------------------------------------------------------------ header
P('Point-by-Point Response to the Editor', bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, after=4)
P('Humanities and Social Sciences Communications', italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
P('Submission ID: 617a3cb6-9317-42d6-b099-a4193addfedb', align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
P('Manuscript: “Social mobility in American realism and naturalism: a PRISMA-ScR scoping review of narrative mobility, determinism, and fragmented temporal structures”', align=WD_ALIGN_PARAGRAPH.CENTER, after=14)

P('Dear Editor,')
P('Thank you for the technical check of my manuscript and for the clear account of what is needed before peer review. I have revised the manuscript and its supporting materials to address every point. The main change goes beyond the specific requests. In preparing the data package, I re-examined the mapped studies and found that the four-database search had missed eligible scholarship, including several studies I had cited as context in the close readings. I have therefore kept the four disciplinary databases (MLA International Bibliography, JSTOR, Project MUSE, and ProQuest Dissertations and Theses) as the primary search and foundation of the review, and added a supplementary expansion search using three secondary strategies (OpenAlex, SciSpace semantic search, and citation searching). Both stages apply the same eligibility criteria. The review now includes 84 sources rather than 17, and the results, tables, flow diagram, discussion, and conclusions have been revised accordingly.')
P('Below, each of your comments is reproduced in a shaded box and followed by my response and a table showing where the change appears. Page numbers refer to the clean revised manuscript. A version with tracked changes against the submitted manuscript is also provided.')

H('Summary of the revision')
for b in [
 '**Mapped studies re-checked.** All 17 originally included studies were verified against Crossref, OpenAlex, JSTOR, or Project MUSE; their bibliographic details are correct.',
 '**Sources of evidence expanded.** The four disciplinary databases remain the primary search. A supplementary expansion search (2 December 2026) used three secondary strategies chosen to capture open-access, cross-disciplinary, and citation-linked scholarship: OpenAlex, SciSpace semantic search, and citation searching. It identified 1,514 records, of which 1,315 were screened after de-duplication and 88 were assessed in full text. It added 67 sources, giving 84 in total (64 journal articles, 9 chapters in edited volumes, 6 doctoral dissertations, and 5 book reviews).',
 '**Results re-reported.** The abstract, Methods, Results, Fig. 1, and Tables 3–5 report the primary search and the expansion search separately. Two findings of the submitted version were artefacts of the original queries and have been corrected: _Sister Carrie_ now has 20 text-specific studies, not one, and six sources, not one, treat narrative time explicitly.',
 '**Overstated conclusions rewritten.** The text no longer says that the scholarship “yields” or “supports” four models, because the four categories were defined before charting. Interpretive claims from the close readings are now presented as exploratory and as hypotheses for testing.',
 '**Limitations expanded.** The section now explains that the expansion search was added after the primary search had been charted, the SciSpace ranking cut-off, de-duplication across the two stages, the predefined categories, the rule for coding narrative time, and the exploratory status of the close readings.',
 '**Data and documentation provided.** A single Supplementary Information file contains Supplementary Note 1 (full search strategies) and Supplementary Tables S1–S4 (PRISMA-ScR checklist, charted data, full-text exclusions, and charting form and codebook). Supplementary Data 1, an Excel workbook, contains the search log, the record-level screening log for the expansion search, the stage counts and flow for the primary database search (whose record-level exports were not retained), the charted data, and the data underlying Tables 4 and 5.',
 '**Data Availability statement rewritten** to state what is shared and where.',
 '**References verified.** Every reference was checked against an authoritative record, and ten entries were corrected (see Additional changes below).',
]: bullet(b)

# ------------------------------------------------------------------ comment 1
H('Comment 1. Accuracy of reported results')
comment_box('Editor:', 'Please ensure the results are accurately reported …')
P('**Response.** I agree, and I am grateful for this prompt. Checking the reported results against the evidence led to three corrections.')
P('First, the scope of the evidence. I checked each of the 17 mapped studies against Crossref and OpenAlex, and the bibliographic details of all 17 are correct. I then extended the search beyond the disciplinary databases. A single OpenAlex query searched titles and abstracts and combined the four texts and both genres with the vocabulary the original pairings had missed, such as success, ambition, status, market, labour, time, temporality, and serial. Twelve natural-language questions were run in SciSpace, and citation searching was added. The expansion search showed that the primary search strings had missed eligible studies, so the numbers in the submitted version understated the scholarship. In particular, the statements that _Sister Carrie_ had “a single text-specific study” and that “only one mapped source treated narrative time explicitly” described the reach of the queries, not the field. Both statements have been corrected and the new counts reported, and the Discussion says plainly that these findings of the primary search were artefacts of its queries.')
P('The design of the search is now stated explicitly (Methods: Protocol and Registration, p. 5; Information Sources, p. 7). The MLA International Bibliography, JSTOR, Project MUSE, and ProQuest Dissertations and Theses form the primary search and the disciplinary foundation of the review. OpenAlex, SciSpace, and citation searching are secondary expansion strategies, each chosen to reach scholarship that disciplinary databases index less fully. OpenAlex covers open-access journals, institutional repositories, and journals outside literary studies. SciSpace retrieves studies by meaning rather than exact terms. Citation searching follows the citation network of the review. The Results report what each strategy contributed (p. 12). Of the 67 sources added, 15 are open access, among them all six doctoral dissertations, which are held in university repositories, and five appeared in journals outside literary studies. OpenAlex retrieved 54 of the 67, SciSpace 31, and citation searching 14. The Results also state that most of the added sources were literary-journal articles that the primary search strings had missed because of their vocabulary. The Methods and Limitations say that the expansion search was added after the primary search had been charted (pp. 5, 23).')
P('Second, the flow of sources. Fig. 1 and the Results now report the two stages separately and give exclusion reasons at each step. Primary database search: 312 records identified, 204 screened, 67 assessed in full text, 17 included. Supplementary expansion search: 1,514 records identified, 1,315 screened, 88 assessed in full text, 67 included. In total, 84 sources were included.')
P('Third, the description of the coding. The four mobility categories were defined before charting and applied deductively. The submitted version said that coding “yielded” four models and that the scholarship “supports” them. The revised text says instead that the sources were coded against four predefined categories, and that the counts describe the coding, not a typology proposed by the scholarship itself.')
loc_table([
 ['Abstract rewritten with the primary database search and the secondary expansion strategies, the full flow counts, and the deductive coding against predefined categories', 'Abstract', '1'],
 ['Primary database search and supplementary expansion search described', 'Methods: Protocol and Registration', '5'],
 ['Four disciplinary databases presented as the primary search; OpenAlex, SciSpace, and citation searching presented as secondary expansion strategies, with the purpose of each', 'Methods: Information Sources', '7'],
 ['Expansion-search strategies added; full strategies for every source in Supplementary Note 1', 'Methods: Search; Table 3', '7–8'],
 ['Selection process for both stages; screening log in Supplementary Data 1', 'Methods: Selection of Sources of Evidence', '9'],
 ['Coding described as deductive against predefined categories; charting form and codebook in Supplementary Table S4', 'Methods: Data Charting Process', '9'],
 ['Flow of records through both stages, with reasons for exclusion; contribution of each expansion strategy', 'Results: Selection of Sources of Evidence; Fig. 1; Supplementary Table S3', '12'],
 ['Characteristics of the 84 sources by search stage', 'Results: Characteristics of Sources of Evidence; Table 4', '12–13'],
 ['Charted data for every included source', 'Supplementary Table S2', 'SI'],
 ['Evidence map re-computed', 'Results: Evidence Map; Table 5', '15'],
 ['Four categories re-reported with the new sources', 'Results: Four Models of Mobility in the Scholarship', '16–17'],
 ['Narrative time: six sources, none on _Hospital Sketches_ or _The House of Mirth_', 'Results: Narrative Time in the Scholarship', '18'],
 ['Close readings cite the newly included studies as mapped evidence', 'Results: Close Readings', '18–20'],
 ['Findings by RQ re-stated; artefacts of the primary search acknowledged', 'Discussion: Summary of Evidence', '21'],
])

# ------------------------------------------------------------------ comment 2
H('Comment 2. Overstated conclusions')
comment_box('Editor:', '… any overstated conclusions are rewritten …')
P('**Response.** I have revised every passage in which an interpretive claim went beyond what the review and the four close readings can support. The review maps what critics have argued. The close readings interpret four texts. Neither part establishes a general law about realism and naturalism, and the revised text now says so wherever the earlier wording implied more. The principal changes are listed below.')
loc_table([
 ['“Coding yielded four mobility models” → “Deductive coding against four mobility categories defined before charting assigned the sources to …”', 'Abstract', '1'],
 ['“Fragmented temporal analysis links narrative form to the ideology of social ascent” → “These readings suggest that fragmented temporal analysis can connect narrative form to the ideology of social ascent; the contrast … is offered as a hypothesis to be tested on a wider corpus”', 'Abstract', '1'],
 ['“Fragmented temporality is an ideological instrument …” → “I argue that fragmented temporality can work as an ideological instrument … the close readings test this claim on four texts”', 'Introduction: Rationale (Narrative temporality)', '2'],
 ['“the scholarship supports four models of mobility” → “every included source could be coded to at least one of the four predefined categories”', 'Discussion: Summary of Evidence', '21'],
 ['Analogy with social-science research on mobility marked as an analogy only: “The analogy offers no evidence for the readings …”', 'Discussion: Summary of Evidence', '22'],
 ['“identifies temporal form as an under-used analytic category” → “suggests that temporal form is under-used as an analytic category in this body of work”', 'Discussion: Summary of Evidence', '22'],
 ['“the four texts put time to different ideological uses” → “appear to put time to different ideological uses”; “fragmentation carries ideological weight” → “seems to carry ideological weight”', 'Discussion: Comparative Analysis', '22'],
 ['“Temporality mediates ideology” → “In these readings, temporality appears to mediate ideology”; claim about “who gets to succeed in America” qualified, with the statement that the pattern has still to be tested beyond the four texts', 'Discussion: Comparative Analysis', '22'],
 ['“The debate about determinism can therefore be conducted …” → “could therefore also be conducted …, alongside philosophical outlook”', 'Discussion: Comparative Analysis', '23'],
 ['“The close readings suggest that temporal structure helps drive …” → “The exploratory close readings suggest that temporal structure contributes to …”; “exposes the structural constraints” → “appears to expose”', 'Conclusions', '24'],
])
P('The Conclusions keep the earlier statement that the contrast between the mid-century narratives and the turn-of-the-century novels is “best treated as a hypothesis to test against a wider corpus” and “not yet a conclusion about the two genres”. The first of the suggested next steps has been replaced, because the fuller search it called for has now been carried out.')

# ------------------------------------------------------------------ comment 3
H('Comment 3. Limitations')
comment_box('Editor:', '… and the limitations of the work fully explained.')
P('**Response.** The Limitations section (p. 23) has been rewritten and now sets out ten limitations. The new or substantially expanded items are:')
for b in [
 'the expansion search was added after the primary search had been charted and was therefore not planned in advance, although it applied the same criteria;',
 'SciSpace ranks results by semantic relevance and only the 50 highest-ranked results of each question were screened, so its contribution cannot be reproduced exactly (each source it contributed was checked against Crossref or OpenAlex);',
 'expansion-search records were de-duplicated against the studies included from the primary search but not against the records excluded there, so some records may have been screened, and counted, in both stages;',
 'two expansion-search records were excluded on language alone;',
 'the four mobility categories were predefined and applied deductively, so the counts describe the coding rather than a typology proposed by the scholarship, and studies that fit no category well may be represented less precisely;',
 'the rule for recording attention to narrative time counts only analyses evident in a source’s stated findings and may undercount implicit treatments of time;',
 'the close readings are exploratory and are not part of the systematic evidence, and fragmented temporal analysis needs application to a wider corpus before its claims can be generalised.',
]: bullet(b)
P('The existing limitations are retained: no registered protocol; a single reviewer, so inter-rater reliability is unknown; no hand-searching, grey literature, or author contact; English-language scholarship only; no critical appraisal; the comparison across period, audience, and form of publication; and the reader’s standpoint. The Methods also state that the coding shows how sources distribute across predefined categories (Data Charting Process, p. 9).')

# ------------------------------------------------------------------ comment 4
H('Comment 4. Data and supporting documentation')
comment_box('Editor:', 'To support the evaluation of your research, we ask that you make available all datasets and/or materials underpinning your research … This should include: the completed PRISMA checklist and flow diagram; full search strategies for all databases and sources consulted; extracted records, screening logs, and any inclusion/exclusion criteria applied; data extraction forms, synthesis tables, and any other materials necessary to verify your methodology and findings.')
P('**Response.** All materials are provided as supplementary files with the submission, so that referees and editors can open them directly without visiting an external site that might reveal the author’s identity. Each requested item is listed below with its location.')
loc_table([
 ['Completed PRISMA-ScR checklist', 'Supplementary Information: Supplementary Table S1 (all 22 items, with section and page)', 'SI'],
 ['Flow diagram', 'Fig. 1 (revised to show the primary database search and the supplementary expansion search, with reasons for exclusion at each step; TIFF, 300 dpi)', 'Fig. 1'],
 ['Full search strategies for all databases and sources', 'Supplementary Note 1 (strings, platforms, fields, limits, dates, and records retrieved for every expansion-search source; strings, limits, platforms, date of searching, per-database yields from my search notes, and combined total for the primary database search, whose fields searched were not recorded); Table 3; Supplementary Data 1, sheet Search_log', 'SI; 8'],
 ['Extracted records and screening logs', 'Expansion search: Supplementary Data 1, sheet Expansion_records (all 1,514 records with de-duplication status, title-and-abstract decision, full-text decision, and reason for exclusion). Primary database search: sheet Primary_search_flow (per-database yields from my search notes, stage counts with arithmetic checks, flow diagram linked to the counts, collective exclusion reasons, and the 17 included sources); see the explanation below', 'Data 1'],
 ['Inclusion and exclusion criteria applied', 'Table 2 (criteria with rationale); exclusion reasons per record in Supplementary Data 1; full-text exclusions in Supplementary Table S3', '6; SI'],
 ['Data extraction (charting) form', 'Supplementary Table S4 (fields, definitions, coding rules, and the codebook for the mobility categories); Supplementary Data 1, sheet Charting_form', 'SI'],
 ['Synthesis tables', 'Supplementary Table S2 (charted data for all 84 sources); Tables 4 and 5; Supplementary Data 1, sheets Charted_data, Table4_data, and Table5_data', 'SI; 13–15'],
])
P('Abstracts of the retrieved records are not reproduced in Supplementary Data 1 because they are copyrighted by their publishers. Each record is identified by its bibliographic details and, where available, its DOI or URL, so every screening decision can be traced to the source.')
P('**Primary database search records.** I must report one limit on what can be shared. The record-level exports from the primary search of the MLA International Bibliography, JSTOR, Project MUSE, and ProQuest Dissertations and Theses were not retained, and the fields searched in each database were not recorded. The platforms and the date of searching (2 September 2026) are reported. For this stage I can provide the number of records retrieved from each database, which I take from the notes I made at the time of searching (MLA International Bibliography, 125; JSTOR, 78; Project MUSE, 62; ProQuest Dissertations and Theses, 47) and which sums to the combined total, together with the counts at every step of selection: 312 identified, 108 duplicates, 204 screened, 137 excluded on title and abstract, 67 assessed in full text, 50 excluded, and 17 included. I can also provide the reasons for full-text exclusion, which were recorded collectively without counts by reason, and the 17 included sources, each charted in Supplementary Table S2. These are given in Supplementary Data 1 (sheet Primary_search_flow), Fig. 1, and Supplementary Note 1. The manuscript states this in the Methods (Selection of Sources of Evidence, p. 9), the Limitations (p. 23), and the Data Availability statement (p. 32). The expansion search, which accounts for 67 of the 84 included sources, is documented record by record. If the editors require a record-level log for the primary search, I will re-run its seven search strings in the four databases with the same limits, report the re-run with its own date and counts, and provide the full export and screening decisions.')

# ------------------------------------------------------------------ comment 5
H('Comment 5. Data Availability statement')
comment_box('Editor:', 'Please ensure that you include a ‘Data Availability’ statement at the end of your manuscript file, detailing what materials have been shared, where they can be accessed, and, if applicable, the reasons why any materials or data cannot be shared.')
P('**Response.** The Data Availability statement at the end of the manuscript (p. 32) has been rewritten. It now reads:')
P('“The materials that support this review are provided with the article. The Supplementary Information file contains the full search strategies for all sources in both search stages (Supplementary Note 1), the completed PRISMA-ScR checklist (Supplementary Table S1), the charted data for each included source (Supplementary Table S2), the records excluded at full text in the expansion search with reasons (Supplementary Table S3), and the data-charting form and codebook (Supplementary Table S4). Supplementary Data 1, an Excel workbook, contains the search log; for the expansion search, the bibliographic records retrieved with their de-duplication status and the screening decisions and exclusion reasons at the title-and-abstract and full-text stages; for the primary database search, the stage counts with a linked flow diagram, the collective reasons for full-text exclusion, and the included sources; the charted data; and the data underlying Tables 4 and 5. The PRISMA-ScR flow diagram is Fig. 1, and the eligibility criteria are given in Table 2. Abstracts of retrieved records are not reproduced, because they are copyrighted by their publishers; each record is identified by its bibliographic details and, where available, its DOI. The included sources are published works listed in the References. Record-level exports from the primary database search were not retained, and the fields searched in each of its four databases were not recorded; these cannot therefore be shared. The number of records retrieved from each database is reported from the author’s notes made at the time of searching. No other materials were withheld.”', italic=True, indent=0.4)

# ------------------------------------------------------------------ comment 6
H('Comment 6. Anonymity')
comment_box('Editor:', 'Kindly do not include the author’s name or details in the point-by-point response letter or in any of the files, except the cover letter.')
P('**Response.** This response letter, the clean and tracked manuscripts, the Supplementary Information file, Supplementary Data 1, and Fig. 1 contain no author name or affiliation. The author field in the document properties has been cleared, and the tracked changes are attributed to “Author”. The Acknowledgements remain redacted for double-anonymised review, and funding details appear only in the cover letter.')

# ------------------------------------------------------------------ additional
H('Additional changes')
P('**Disclosure of AI-tool use.** In line with Springer Nature’s policy on large language models, a new Methods subsection, Use of Artificial Intelligence Tools (p. 11), documents how AI tools were used in the revision: SciSpace as an expansion-search source, and an AI assistant, Claude (Anthropic), for record retrieval and de-duplication, proposed screening decisions and charting entries, bibliographic verification, and drafting and language editing. Every screening decision, charting entry, and passage of text was checked and finalised by the author, who takes full responsibility for the content.')
P('**Verification of references.** Every entry in the reference list was checked against an authoritative record: Crossref or OpenAlex for items with a DOI; JSTOR, Project MUSE, publisher pages, or university repositories for the rest. Every in-text citation was matched to the reference list. The following corrections were made:')
for b in [
 'Palmer: year corrected from 2016 to 2017 (_American Literary Realism_ 49(2), issued 2017), in the text and the reference list;',
 'Laffrado: year corrected to 2002 (_ESQ_ 48(1–2)), title punctuation corrected (“… full of men?”), and page range corrected to 71–95;',
 'page ranges completed for Dudley (53–82), Gerard (409–427), Gillan (151–166), Kim 2006 (187–210), Navarro (1–29), Smith (182–197), St. Jean (240–256), and Von Rosk (322–350).',
]: bullet(b)
P('Four entries still lack a closing page number because no authoritative record gives one: Bäder (1985, _International Fiction Review_ 12(2), online without pagination), Dutoit (1999, _Tropismes_ 9, first page 113), Leypoldt (2014, _REAL_ 30), and Zhang and Zhang (2009, _Asian Social Science_ 5(6), first page 64). Each work was confirmed to exist with the details given.')
P('**Fig. 1.** The figure has been redrawn to show the primary database search and the supplementary expansion search side by side, with reasons for exclusion at every stage, and is supplied as a 300 dpi TIFF. The figure legend has been revised to match.')

H('Files submitted with this revision')
for b in ['Revised manuscript, clean version (anonymised)', 'Revised manuscript with tracked changes against the submitted version (anonymised)', 'Fig. 1 (TIFF, 300 dpi)',
          'Supplementary Information (Supplementary Note 1; Supplementary Tables S1–S4)', 'Supplementary Data 1 (Excel workbook)', 'This point-by-point response (anonymised)', 'Cover letter (the only file that identifies the author)']:
    bullet(b)
P('')
P('I hope that the revised manuscript and the supporting materials meet the requirements of the technical check, and I would be glad to provide anything further.')
P('Yours sincerely,')
P('The Author')
cp = d.core_properties; cp.author = ''; cp.last_modified_by = ''; cp.title = 'Response to the Editor'
d.save('final/Response_to_Editor_HSSC.docx'); print('saved response')
