"""Supplementary Table S1: completed PRISMA-ScR checklist for the revised manuscript."""
import docx
from docx.shared import Pt, Inches
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
d = docx.Document(); s = d.sections[0]
s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = s.page_height, s.page_width
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(s, m, Inches(0.7))
st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(9.5)
p = d.add_paragraph(); p.add_run('Supplementary Table S1. ').bold = True
p.add_run('Preferred Reporting Items for Systematic Reviews and Meta-Analyses extension for Scoping Reviews (PRISMA-ScR) checklist')
R = [
('TITLE',),
('Title', '1', 'Identify the report as a scoping review.', '1', 'Title: “… a PRISMA-ScR scoping review of narrative mobility, determinism, and fragmented temporal structures.”'),
('ABSTRACT',),
('Structured summary', '2', 'Provide a structured summary that includes (as applicable): background, objectives, eligibility criteria, sources of evidence, charting methods, results, and conclusions that relate to the review questions and objectives.', '1', 'Abstract (unstructured, as required by the journal) reports background, objectives, eligibility (English, 1978–2026), sources and dates of both search rounds, single-reviewer charting and coding, flow counts (1,826 identified; 1,519 screened; 155 full texts; 84 included), results, and conclusions.'),
('INTRODUCTION',),
('Rationale', '3', 'Describe the rationale for the review in the context of what is already known. Explain why the review questions/objectives lend themselves to a scoping review approach.', '1–3', 'Introduction, Rationale; paragraph “Why a scoping review.”'),
('Objectives', '4', 'Provide an explicit statement of the questions and objectives being addressed with reference to their key elements (e.g., population or participants, concepts, and context) or other relevant key elements used to conceptualize the review questions and/or objectives.', '3–4', 'Objectives: RQ1–RQ4 and the secondary interpretive objective; PCC elements in Table 1; Conceptual Framework (p. 4).'),
('METHODS',),
('Protocol and registration', '5', 'Indicate whether a review protocol exists; state if and where it can be accessed (e.g., a Web address); and if available, provide registration information, including the registration number.', '5', 'Protocol and Registration: no protocol was registered or published; the review was run in two search rounds, the second added after the first had been charted, with unchanged criteria.'),
('Eligibility criteria', '6', 'Specify characteristics of the sources of evidence used as eligibility criteria (e.g., years considered, language, and publication status), and provide a rationale.', '5–6', 'Eligibility Criteria; Table 2 (publication type, language, date, subject matter, relation to the primary texts, narrative form and time, each with rationale).'),
('Information sources*', '7', 'Describe all information sources in the search (e.g., databases with dates of coverage and contact with authors to identify additional sources), as well as the date the most recent search was executed.', '7', 'Information Sources: first round, MLA International Bibliography, JSTOR, Project MUSE, ProQuest Dissertations and Theses (September 2026); second round, OpenAlex and SciSpace plus citation searching (most recent search 2 December 2026). No hand-searching, grey literature, or author contact.'),
('Search', '8', 'Present the full electronic search strategy for at least 1 database, including any limits used, such that it could be repeated.', '7–8', 'Search; Table 3 (first-round pairings, full OpenAlex Boolean string, SciSpace questions and cut-off, citation searching, limits).'),
('Selection of sources of evidence†', '9', 'State the process for selecting sources of evidence (i.e., screening and eligibility) included in the scoping review.', '9', 'Selection of Sources of Evidence: de-duplication in each round, removal of second-round records of studies already included, single-reviewer title/abstract and full-text screening.'),
('Data charting process‡', '10', 'Describe the methods of charting data from the included sources of evidence (e.g., calibrated forms or forms that have been tested by the team before their use, and whether data charting was done independently or in duplicate) and any processes for obtaining and confirming data from investigators.', '9', 'Data Charting Process: structured form, single reviewer, not in duplicate; no investigators contacted; deductive coding against four predefined categories.'),
('Data items', '11', 'List and define all variables for which data were sought and any assumptions and simplifications made.', '9–10', 'Data Items: source, text and focus, theoretical framework, principal themes, mobility model; four stated assumptions and simplifications (including the rule for recording attention to narrative time).'),
('Critical appraisal of individual sources of evidence§', '12', 'If done, provide a rationale for conducting a critical appraisal of included sources of evidence; describe the methods used and how this information was used in any data synthesis (if appropriate).', '9–10', 'Critical Appraisal of Individual Sources of Evidence: not undertaken, with rationale.'),
('Synthesis of results', '13', 'Describe the methods of handling and summarizing the data that were charted.', '10', 'Synthesis of Results (Methods): descriptive counts, deductive coding and cross-tabulation, narrative synthesis, treatment of narrative time (RQ3).'),
('RESULTS',),
('Selection of sources of evidence', '14', 'Give numbers of sources of evidence screened, assessed for eligibility, and included in the review, with reasons for exclusions at each stage, ideally using a flow diagram.', '11; Fig. 1', 'Selection of Sources of Evidence (Results); Fig. 1 (two-round flow diagram with reasons); Supplementary Table S3 (second-round full-text exclusions).'),
('Characteristics of sources of evidence', '15', 'For each source of evidence, present characteristics for which data were charted and provide the citations.', '11–12; Table 4', 'Characteristics of Sources of Evidence; Table 4 (by search round); Supplementary Table S2 (each source); citations in the reference list (included sources marked *).'),
('Critical appraisal within sources of evidence', '16', 'If done, present data on critical appraisal of included sources of evidence (see item 12).', '12', 'Not applicable; stated in Results.'),
('Results of individual sources of evidence', '17', 'For each included source of evidence, present the relevant data that were charted that relate to the review questions and objectives.', '12; Table S2', 'Results of Individual Sources of Evidence; Supplementary Table S2 (text and focus, framework, themes, mobility model, narrative time).'),
('Synthesis of results', '18', 'Summarize and/or present the charting results as they relate to the review questions and objectives.', '13–17; Table 5', 'Evidence Map (Table 5); Four Models of Mobility in the Scholarship; Narrative Time in the Scholarship.'),
('DISCUSSION',),
('Summary of evidence', '19', 'Summarize the main results (including an overview of concepts, themes, and types of evidence available), link to the review questions and objectives, and consider the relevance to key groups.', '20–21', 'Summary of Evidence: results by RQ1–RQ4; relevance to scholars, teachers, and digital humanities researchers.'),
('Limitations', '20', 'Discuss the limitations of the scoping review process.', '21–22', 'Limitations: no registration and an unplanned second round; single reviewer; sources searched and SciSpace ranking cut-off; de-duplication across rounds; language; vocabulary; no appraisal; comparative design; reader standpoint.'),
('Conclusions', '21', 'Provide a general interpretation of the results with respect to the review questions and objectives, as well as potential implications and/or next steps.', '22–23', 'Conclusions: interpretation and three next steps.'),
('FUNDING',),
('Funding', '22', 'Describe sources of funding for the included sources of evidence, as well as sources of funding for the scoping review. Describe the role of the funders of the scoping review.', '9; [to add]', 'Funding of included sources not charted (Data Items, with reason). Funding of the review: [funding statement to be added to the declarations].'),
]
t = d.add_table(rows=1, cols=5); t.style = 'Table Grid'; t.autofit = False
W = [1.6, 0.5, 3.6, 0.9, 3.0]
for c, h in zip(t.rows[0].cells, ['Section', 'Item', 'PRISMA-ScR checklist item', 'Reported on page #', 'Location and how addressed']):
    c.paragraphs[0].add_run(h).bold = True
for r in R:
    cells = t.add_row().cells
    if len(r) == 1:
        m = cells[0].merge(cells[-1]); m.paragraphs[0].add_run(r[0]).bold = True
        sh = m._tc.get_or_add_tcPr(); el = docx.oxml.OxmlElement('w:shd'); el.set(qn('w:val'), 'clear'); el.set(qn('w:fill'), 'E7E6E6'); sh.append(el)
    else:
        for c, v in zip(cells, r): c.paragraphs[0].add_run(v)
for gc, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), W): gc.set(qn('w:w'), str(int(w * 1440)))
for row in t.rows:
    for c, w in zip(row.cells, W): c.width = Inches(w)
for txt in [
    'Page numbers refer to the revised manuscript as submitted and should be checked against the final typeset version.',
    '* Where sources of evidence (see second footnote) are compiled from, such as bibliographic databases, social media platforms, and Web sites.',
    '† A more inclusive/heterogeneous term used to account for the different types of evidence or data sources (e.g., quantitative and/or qualitative research, expert opinion, and policy documents) that may be eligible in a scoping review as opposed to only studies. This is not to be confused with information sources (see first footnote).',
    '‡ The frameworks by Arksey and O’Malley, Levac and colleagues, and the JBI guidance refer to the process of data extraction in a scoping review as data charting.',
    '§ The process of systematically examining research evidence to assess its validity, results, and relevance before using it to inform a decision. This term is used for items 12 and 19 instead of “risk of bias” (which is more applicable to systematic reviews of interventions) to include and acknowledge the various sources of evidence that may be used in a scoping review (e.g., quantitative and/or qualitative research, expert opinion, and policy document).',
    'From: Tricco AC, Lillie E, Zarin W, O’Brien KK, Colquhoun H, Levac D, et al. PRISMA Extension for Scoping Reviews (PRISMA-ScR): checklist and explanation. Ann Intern Med. 2018;169:467–473. doi:10.7326/M18-0850.']:
    q = d.add_paragraph(txt); q.runs[0].font.size = Pt(8.5)
d.save('revision/Supplementary_Table_S1_PRISMA-ScR_checklist.docx'); print('ok')
