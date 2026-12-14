import sys,re,csv,json,docx
from docx.shared import Pt, Inches
from docx.enum.section import WD_ORIENT
sys.argv=['x',sys.argv[1]]
exec(open('charting/coding.py').read()); exec(open('charting/refs.py').read())
ORIG={  # existing reference strings for the first-round 17 (from the manuscript)
'Brennan1987':"Brennan (1987), Modern Language Studies",'Clarke2016':"Clarke (2016), College Literature",'Dimock1985':"Dimock (1985), PMLA",'Egnal2018':"Egnal (2018), Canadian Review of American Studies",
'DalyGaleano2018':"Daly-Galeano (2018), Arizona Quarterly",'Habegger1990':"Habegger (1990), The New England Quarterly",'Jones2003':"Jones (2003), Comparative American Studies",'Merish1996':"Merish (1996), NOVEL: A Forum on Fiction",
'Pizer1995b':"Pizer (1995b), Twentieth Century Literature",'Sarachek1978':"Sarachek (1978), The Journal of Economic History",'Shaheen2005':"Shaheen (2005), Children’s Literature",'Shim2014':"Shim (2014), Gender and Society",
'Shinbrot2012':"Shinbrot (2012), Orbis Litterarum",'Slatus2022':"Slatus (2022), Studies in the American Short Story",'Soybnazarov2026':"Soybnazarov (2026), International Journal of Literature and Languages",'Woll2017':"Wöll (2017), Emotion, Space and Society",'Wonham2021':"Wonham (2021), American Literature",'Potgieter2012':"Potgieter (2012), aspeers: emerging voices in american studies"}
def short(k):
    if k in ORIG: return ORIG[k]
    m=MAN[k]; a=re.match(r'(.+?) \((\d{4})\)',m); names=[x.strip().rsplit(' ',1)[0] for x in a.group(1).split(',')]
    au=names[0] if len(names)==1 else ' and '.join(names[:2]); y=a.group(2)
    if ' In: ' in m: v=re.search(r'In: .*?\) (.+?)\.',m).group(1)
    elif 'Dissertation' in m: v='Dissertation, '+re.search(r'Dissertation, ([^.]+)',m).group(1)
    else:
        rest=m.split(' https')[0]; f=re.findall(r'[._”?!\]]\.? ([A-Z][^.]*?) \d+(?:\(|:|$)',rest); v=f[-1] if f else rest
    return f"{au} ({y}), {v}"
def doc(landscape=True):
    d=docx.Document(); s=d.sections[0]
    if landscape: s.orientation=WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = s.page_height, s.page_width
    for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(s,m,Inches(0.7))
    st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(9)
    return d
def add_runs(p,txt):
    for part in re.split(r'(_.+?_)',txt):
        if part: r=p.add_run(part.strip('_') if part.startswith('_') else part); r.italic=part.startswith('_')
def table(d,head,rows,widths):
    t=d.add_table(rows=1,cols=len(head)); t.style='Table Grid'
    for c,h in zip(t.rows[0].cells,head): c.paragraphs[0].add_run(h).bold=True
    for r in rows:
        cs=t.add_row().cells
        for c,v in zip(cs,r): add_runs(c.paragraphs[0],str(v))
    t.autofit=False
    from docx.oxml.ns import qn
    for gc,w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')),widths): gc.set(qn('w:w'),str(int(w*1440)))
    for row in t.rows:
        for c,w in zip(row.cells,widths): c.width=Inches(w)
ital=lambda s: re.sub(r'(Ragged Dick|Hospital Sketches|The House of Mirth|Sister Carrie|An American Tragedy|La Princesse de Clèves|So Big)',r'_\1_',s)
# ---- S2
d=doc(); p=d.add_paragraph(); p.add_run('Supplementary Table S2. ').bold=True; p.add_run('Charted data for the sources included in the scoping review (n = 84)')
rows=[]
for i,s in enumerate(S,1):
    rows.append([i,short(s[0]),'First' if s[1]=='orig' else 'Second',ital(s[3]),s[7],ital(s[8]),'; '.join(s[5]),'Yes' if s[6]=='Y' else 'No'])
table(d,['#','Source and venue','Round','Primary text or focus','Theoretical framework','Principal themes (charted)','Mobility model','Treats narrative time'],rows,[0.3,1.9,0.55,1.3,1.2,3.0,1.1,0.6])
p=d.add_paragraph(); add_runs(p,'Note. Principal themes are recorded in my own words. A source is coded to a second model where its argument spans two categories. “Treats narrative time” is recorded only where the source analyses the order, duration, repetition, or omission of events as a means of representing mobility. Full citations are given in the reference list of the article.')
d.save('revision/Supplementary_Table_S2_charted_data.docx')
# ---- S3
X3=[('Strand (2008)','Vocal (im)propriety and the management of sociopolitical mobility in The Wide, Wide World and Ragged Dick','Chapter of a single-author monograph (Language, gender, and citizenship in American literature, 1789–1919)','Ineligible publication type'),
('Huber (2023)','“A great blaze of electric light”: illuminating sleeplessness in Edith Wharton’s The House of Mirth','Chapter of a single-author monograph (Sleep fictions); two records','Ineligible publication type'),
('Humburg (2020)','Naturalist narratives of poverty','Chapter of a single-author monograph (Television and precarity)','Ineligible publication type'),
('Rohy (2019)','Chances are: contingency, queer theory, and American literature','Monograph','Ineligible publication type'),
('Lawson (2012)','Downwardly mobile: the changing fortunes of American realism','Monograph','Ineligible publication type'),
('Sherman (2013)','Sacramental shopping: Louisa May Alcott, Edith Wharton, and the spirit of modern consumerism','Monograph','Ineligible publication type'),
('Boone (2011)','Performative patriarchy in three turn-of-the-century naturalist novels','Master’s thesis','Ineligible publication type'),
('Roth (2013)','Socio-economic class mobility in American naturalist fiction','Master’s thesis','Ineligible publication type'),
('Fuqua (2014)','Windy City radicals: Sister Carrie, organized labor, and the problem of Chicago','Undergraduate independent-study thesis','Ineligible publication type'),
('Brenkman (2011)','Review of B. Robbins, Upward mobility and the common good','Book reviewed concerns mainly British and European fiction','Other works or non-American focus'),
('Windon (2023)','Review of M. V. Dawson, Edith Wharton and the modern privileges of age','Book reviewed concerns Wharton’s later fiction; focal text not substantially discussed','Other works or non-American focus'),
('Luedecke (2019)','Financial frictions: money and materiality in American literary naturalism, 1890–1925','Doctoral dissertation on other naturalist texts (e.g. The Financier); no focal text or genre-level account','Other works or non-American focus'),
('Ellis (2006)','Temporality and queer consciousness in The House of Mirth','Study of the 2000 film adaptation','Other works or media'),
('Rorty (1989)','The barber of Kasbeam: Nabokov on cruelty','Unrelated to the focal texts (retrieved by semantic search)','Other works or media'),
('Moon (1991; 2023)','“The gentle boy from the dangerous classes”','Reprints in edited volumes of Moon (1987); two records','Reprint of included study'),
('Kassanoff (2003)','Extinction, taxidermy, tableaux vivants','Reprint in a casebook of Kassanoff (2000)','Reprint of included study'),
('Huber (2023)','“A great blaze of electric light”','Second record of the same chapter','Reprint / duplicate record'),
('Luo (2026)','A study of class mobility and the alienation of needs in Sister Carrie from a naturalist perspective','Article in Chinese (World Literature Studies)','Not in English'),
('An (2026)','The promise of a “happy home”: cruel optimism in Edith Wharton’s The House of Mirth','Article in Korean (19th Century Literature in English)','Not in English'),
('Nackenoff (2010)','Keeping New England’s factories off limits: Horatio Alger’s erasure of the industrial landscape','Faculty repository deposit; place and type of publication could not be verified','Publication type not verifiable')]
d=doc(); p=d.add_paragraph(); p.add_run('Supplementary Table S3. ').bold=True; p.add_run('Records excluded at full-text assessment in the second search round, with reasons (21 records)')
table(d,['Record','Title','Detail','Reason'],[[a,ital(b),ital(c),r] for a,b,c,r in X3],[1.2,3.6,3.2,1.9])
p=d.add_paragraph(); add_runs(p,'Note. Exclusions at full text in the first round (n = 50) are summarised in Fig. 1. Records counted: Huber (2023) and Moon (1991; 2023) each account for two records, giving 21 records from 19 rows. Reason categories match Fig. 1: ineligible publication type (monograph, chapter of a single-author monograph, or master’s or undergraduate thesis), 9; other works, media, or non-American focus, 5; reprint of an included study, 4; not in English, 2; publication type not verifiable, 1.')
d.save('revision/Supplementary_Table_S3_fulltext_exclusions.docx')
# CSV for the repo
with open('charting/charted_sources.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['key','round','primary_text_or_focus','publication_type','mobility_model','treats_narrative_time','framework','principal_themes','short_citation'])
    for s in S: w.writerow([s[0],'first' if s[1]=='orig' else 'second',s[3],s[4],'; '.join(s[5]),s[6],s[7],s[8],short(s[0])])
print('ok')
