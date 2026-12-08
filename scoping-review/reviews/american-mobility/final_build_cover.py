import docx, copy, re
from docx.oxml.ns import qn
d = docx.Document('/root/.claude/uploads/cfe00e6a-8659-592c-b39e-b525bf512eee/7f40497f-Cover_Letter_HSSC.docx')
ps = d.paragraphs
def setp(p, markup, bold=None):
    rpr = copy.deepcopy(p.runs[0]._r.rPr) if p.runs and p.runs[0]._r.rPr is not None else None
    for r in list(p.runs): r._r.getparent().remove(r._r)
    for part in re.split(r'(_.+?_)', markup):
        if not part: continue
        r = p.add_run(part[1:-1] if part.startswith('_') else part)
        if rpr is not None:
            x = copy.deepcopy(rpr)
            for t in ('w:i', 'w:iCs'):
                for e in x.findall(qn(t)): x.remove(e)
            r._r.insert(0, x)
        if part.startswith('_'): r.italic = True
        if bold is not None: r.bold = bold
print(ps[4].text); print(ps[8].text)
setp(ps[0], '3 December 2026')
setp(ps[2], 'Subject: Revised Submission of an Article (Submission ID: 617a3cb6-9317-42d6-b099-a4193addfedb), “Social mobility in American realism and naturalism: a PRISMA-ScR scoping review of narrative mobility, determinism, and fragmented temporal structures”', bold=True)
intro = copy.deepcopy(ps[3]._p); ps[3]._p.addnext(intro)
pi = docx.text.paragraph.Paragraph(intro, d)
setp(pi, 'Thank you for the technical check of my manuscript. I enclose the revised version, prepared in response to the editor’s comments, together with an anonymised point-by-point response. The revision reports the results in full across an expanded search, rewrites conclusions that went beyond the evidence, explains the limitations of the review in full, and provides all the materials that underpin the review, as requested.')
ps = d.paragraphs
t4 = ps[5].text.replace('Please consider the enclosed manuscript for publication', 'The manuscript is submitted for publication')
setp(ps[5], re.sub(r'(Ragged Dick|Hospital Sketches|The House of Mirth|Sister Carrie|Humanities and Social Sciences Communications)', r'_\1_', t4))
setp(ps[6], '_'.join(['The scoping review at its core follows the PRISMA-ScR guidelines. Four disciplinary databases, the MLA International Bibliography, JSTOR, Project MUSE, and ProQuest Dissertations and Theses, form the primary search and the foundation of the review (312 records: MLA International Bibliography, 125; JSTOR, 78; Project MUSE, 62; ProQuest Dissertations and Theses, 47). In the revision, three secondary expansion strategies, OpenAlex, SciSpace semantic search, and citation searching, were added to capture open-access, cross-disciplinary, and citation-linked scholarship (1,514 records). Across both stages, 84 sources met the inclusion criteria. Coding against four predefined categories of mobility (meritocratic ascent, performative refinement, gendered labour, and determinist constraint) maps how this scholarship is distributed. Only six included sources treat narrative time explicitly, and none does so for ', 'Hospital Sketches', ' or ', 'The House of Mirth', '. Exploratory close readings then show how temporal form may carry the ideology of mobility in each text.']))
t8 = ps[9].text.replace('The manuscript and supplementary file have been anonymised', 'The manuscript, the response letter, and the supplementary files have been anonymised')
setp(ps[9], t8)
setp(ps[10], 'The revised submission comprises the anonymised manuscript in a clean version and in a version with tracked changes against the first submission (tables embedded and the figure legend at the end); Figure 1 (revised PRISMA-ScR flow diagram, TIFF, 300 dpi); the Supplementary Information file (Supplementary Note 1, full search strategies, and Supplementary Tables S1–S4, comprising the PRISMA-ScR checklist, the charted data, the full-text exclusions, and the data-charting form and codebook); Supplementary Data 1 (Excel workbook with the search log, records, screening decisions, charted data, and synthesis tables); and the anonymised point-by-point response to the editor.')
d.save('final/Cover_Letter_HSSC_revised.docx')
for p in d.paragraphs: print('>', p.text[:160])
