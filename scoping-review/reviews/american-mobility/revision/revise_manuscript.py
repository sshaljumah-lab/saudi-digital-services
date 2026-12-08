"""Apply the merged-review revision (option 1) to the anonymised HSSC manuscript.

Usage: python revise_manuscript.py ORIGINAL.docx ENRICHED_JSON OUT.docx
Markup in replacement text: **bold**, _italic_.
"""
import copy, re, sys, unicodedata
import docx
from docx.shared import Inches, Pt
from docx.oxml.ns import qn

SRC, ENR, OUT = sys.argv[1:4]
TRACK = len(sys.argv) > 4 and sys.argv[4] == 'track'
CLEAN = len(sys.argv) > 4 and sys.argv[4] == 'clean'
sys.argv = ['refs', ENR.rsplit('/', 1)[0]]
exec(open('charting/coding.py').read())
exec(open('charting/refs.py').read())

d = docx.Document(SRC)
body = d.element.body
blocks = list(body.iterchildren())
P = lambda i: docx.text.paragraph.Paragraph(blocks[i], d)

# ------------------------------------------------------------------ helpers
TOK = re.compile(r'(\*\*.+?\*\*|_.+?_)')

def base_rpr(p):
    for r in p.runs:
        if r._r.rPr is not None:
            rpr = copy.deepcopy(r._r.rPr)
            for tag in ('w:b', 'w:i', 'w:bCs', 'w:iCs'):
                for el in rpr.findall(qn(tag)):
                    rpr.remove(el)
            return rpr
    return None

import difflib
from docx.shared import RGBColor
RED = RGBColor(0xC0, 0x00, 0x00)

def _segments(markup):
    """markup -> list of (text, bold, italic)."""
    out = []
    for part in TOK.split(markup):
        if not part:
            continue
        bold = part.startswith('**') and part.endswith('**')
        ital = (not bold) and part.startswith('_') and part.endswith('_') and len(part) > 1
        out.append((part[2:-2] if bold else part[1:-1] if ital else part, bold, ital))
    return out

from docx.oxml import OxmlElement
_rev = [1000]
AUTHOR, DATE = 'Author', '2026-12-03T00:00:00Z'
def _mark(tag):
    el = OxmlElement(tag); _rev[0] += 1
    el.set(qn('w:id'), str(_rev[0])); el.set(qn('w:author'), AUTHOR); el.set(qn('w:date'), DATE)
    return el
def _run(p, text, rpr, b, i):
    run = p.add_run(text)
    if rpr is not None:
        run._r.insert(0, copy.deepcopy(rpr))
    if b: run.bold = True
    if i: run.italic = True
    return run
def _wrap(p, run, kind):
    w = _mark('w:' + kind)
    run._r.addprevious(w); w.append(run._r)
    if kind == 'del':
        for t in run._r.findall(qn('w:t')):
            t.tag = qn('w:delText')
def mark_row(tr, kind):
    trPr = tr.find(qn('w:trPr'))
    if trPr is None:
        trPr = OxmlElement('w:trPr'); tr.insert(0, trPr)
    trPr.append(_mark('w:' + kind))
def mark_par(p, kind):
    pPr = p._p.get_or_add_pPr()
    rPr = pPr.find(qn('w:rPr'))
    if rPr is None:
        rPr = OxmlElement('w:rPr'); pPr.append(rPr)
    rPr.insert(0, _mark('w:' + kind))
def delete_runs_tracked(container_el, p_parent):
    for r in container_el.iter(qn('w:r')):
        if r.getparent().tag in (qn('w:del'),):
            continue
        for t in r.findall(qn('w:t')):
            t.tag = qn('w:delText')
        w = _mark('w:del'); r.addprevious(w); w.append(r)

def _track_par(p, markup, rpr, red, old_fmt):
    new = []
    for text, b, i in _segments(markup):
        new += [(ch, b, i) for ch in text]
    def toks(chars):
        txt = ''.join(c for c, _, _ in chars)
        out = [(m.start(), m.end()) for m in re.finditer(r'\S+\s*', txt)]
        if txt and (not out or out[0][0] > 0):
            out.insert(0, (0, out[0][0] if out else len(txt)))
        return txt, out
    def emit(chars, kind):
        k = 0
        while k < len(chars):
            b, i = chars[k][1], chars[k][2]; j = k
            while j < len(chars) and (chars[j][1], chars[j][2]) == (b, i):
                j += 1
            run = _run(p, ''.join(c for c, _, _ in chars[k:j]), rpr, b, i)
            if kind: _wrap(p, run, kind)
            k = j
    if red == 'all':
        emit(new, 'ins'); return
    otxt, ot = toks(old_fmt); ntxt, nt = toks(new)
    sm = difflib.SequenceMatcher(None, [otxt[a:b].strip() for a, b in ot], [ntxt[a:b].strip() for a, b in nt], autojunk=False)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        oc = old_fmt[ot[a1][0]:ot[a2 - 1][1]] if a2 > a1 else []
        nc = new[nt[b1][0]:nt[b2 - 1][1]] if b2 > b1 else []
        if op == 'equal':
            emit(nc, None)
        else:
            if oc: emit(oc, 'del')
            if nc: emit(nc, 'ins')

def set_par(p, markup, rpr=None, red='diff'):
    """Replace a paragraph's text. red='diff' colours words that are new relative to the
    paragraph's previous text; red='all' colours everything; red=None colours nothing."""
    old = p.text
    old_fmt = [(ch, bool(r.bold), bool(r.italic)) for r in p.runs for ch in r.text]
    rpr = rpr if rpr is not None else base_rpr(p)
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    for h in p._p.findall(qn('w:hyperlink')):
        p._p.remove(h)
    if TRACK and red is not None:
        _track_par(p, markup, rpr, red, old_fmt)
        return p
    # character-level format flags
    chars = []
    for text, b, i in _segments(markup):
        chars += [(ch, b, i) for ch in text]
    plain = ''.join(c for c, _, _ in chars)
    redflag = [red == 'all'] * len(plain)
    if red == 'diff':
        tok = lambda t: [(m.start(), m.end(), m.group()) for m in re.finditer(r'\S+', t)]
        nt, ot = tok(plain), tok(old)
        sm = difflib.SequenceMatcher(None, [x[2] for x in ot], [x[2] for x in nt], autojunk=False)
        for op, a1, a2, b1, b2 in sm.get_opcodes():
            if op in ('insert', 'replace') and b2 > b1:
                st, en = nt[b1][0], nt[b2 - 1][1]
                for k in range(st, en):
                    redflag[k] = True
    # group into runs
    k = 0
    while k < len(chars):
        b, i, rd = chars[k][1], chars[k][2], redflag[k]
        j = k
        while j < len(chars) and (chars[j][1], chars[j][2], redflag[j]) == (b, i, rd):
            j += 1
        run = p.add_run(plain[k:j])
        if rpr is not None:
            run._r.insert(0, copy.deepcopy(rpr))
        if b: run.bold = True
        if i: run.italic = True
        if rd and not CLEAN: run.font.color.rgb = RED
        k = j
    return p

def replace_in_par(p, old, new):
    for r in p.runs:
        if old in r.text:
            r.text = r.text.replace(old, new)
            return True
    raise ValueError(f'not found in a single run: {old[:50]}')

def set_cell(cell, markup, bold=False, red='diff'):
    paras = cell.paragraphs
    old = cell.text
    for extra in paras[1:]:
        extra._p.getparent().remove(extra._p)
    paras[0].runs and None
    # put the whole old cell text in the first paragraph so the diff sees it
    if len(old) and paras[0].runs:
        paras[0].runs[0].text = old; [r._r.getparent().remove(r._r) for r in paras[0].runs[1:]]
    set_par(paras[0], f'**{markup}**' if bold and markup else markup, red=red)

def it(s):
    """Italicise the four primary titles and a few others in plain text."""
    for t in ['Ragged Dick', 'Hospital Sketches', 'The House of Mirth', 'Sister Carrie', 'An American Tragedy', 'So Big']:
        s = re.sub(r'(?<![_\w])' + re.escape(t) + r'(?![_\w])', f'_{t}_', s)
    return s

# ------------------------------------------------------------------ numbers
from collections import Counter, defaultdict
yr = lambda k: int(re.search(r'\d{4}', k).group())
dec = lambda y: '1970s' if y < 1980 else '1980s' if y < 1990 else '1990s' if y < 2000 else '2000s' if y < 2010 else '2010s' if y < 2020 else '2020s'
N = Counter((s[1], s[4]) for s in S)
DEC = Counter((s[1], dec(yr(s[0]))) for s in S)
GRP = Counter((s[1], s[3]) for s in S)
TIME = Counter(s[1] for s in S if s[6] == 'Y')
X = defaultdict(Counter)
for s in S:
    for m in s[5]:
        X[s[3]][m] += 1
assert len(S) == 84 and sum(1 for s in S if s[1] == 'supp') == 67

# ------------------------------------------------------------------ text
T = {}
T[2] = it("American realist and naturalist fiction made social mobility a central narrative problem, but the scholarship is dispersed, and how often it treats narrative time as an analytic category has not been mapped. This review maps scholarship on mobility, determinism, and narrative form in Ragged Dick, Hospital Sketches, The House of Mirth, and Sister Carrie, and introduces fragmented temporal analysis as a lens on mobility narratives. Following the Preferred Reporting Items for Systematic Reviews and Meta-Analyses extension for Scoping Reviews (PRISMA-ScR), the MLA International Bibliography, JSTOR, Project MUSE, and ProQuest Dissertations and Theses were searched in September 2026, and OpenAlex and SciSpace, with citation searching, in December 2026, for English-language scholarship published 1978–2026. One reviewer screened, charted, and coded all sources against four predefined mobility categories. Of 1,826 records, 1,519 were screened, 155 were assessed in full text, and 84 sources were included (64 journal articles, 9 book chapters, 6 doctoral dissertations, and 5 book reviews). Coding yielded four mobility models: determinist constraint (n = 35), performative refinement (n = 24), gendered labour (n = 15), and meritocratic ascent (n = 12), plus genre-level realist frameworks (n = 9). The House of Mirth (n = 25) and Sister Carrie (n = 20) attracted most of the text-specific scholarship. Only six sources treated narrative time explicitly, and none did so for Hospital Sketches or The House of Mirth. Close readings identify episodic uplift in Alger, recursive stalling in Wharton, episodic intensity in Alcott, and centrifugal drift in Dreiser. In the texts read here, the mid-century narratives of self-making (Alger, Alcott) present mobility as conditionally achievable; the turn-of-the-century novels (Wharton, Dreiser) present ascent as stalled or hollow. Fragmented temporal analysis links narrative form to the ideology of social ascent and identifies gaps in the mapped scholarship. The review was not registered.")

T[30] = "No review protocol was registered or published before the review began. The eligibility criteria, search queries, and charting variables reported below are those that were used in the review. The review was conducted in two search rounds. The first round searched four bibliographic databases. When the sources it yielded had been charted, a check of the studies I cited as context in the close readings showed that several of them met the eligibility criteria but had not been retrieved. I therefore ran a second round in further sources with broader terms. Both rounds applied the same eligibility criteria, screening procedure, and charting form."

T[32] = "Sources were included if they met the criteria in Table 2, which also gives the rationale for each criterion. Theoretical and contextual works that address neither the four texts nor American realism and naturalism inform the analytic framework but are not counted as included sources. Examples are Veblen (1899), Moretti (2005), Freeman (2010), and Genette (1972/1980). Monographs, including Howard (1985), Michaels (1987), Kaplan (1988), Thomas (1997), and Fleissner (2004), fell outside the eligible publication types and are likewise cited as context; so did chapters of single-author monographs, and master’s and undergraduate theses. In the reference list, included sources are marked with an asterisk."

T[36] = "The first round searched four bibliographic sources: the MLA International Bibliography, JSTOR, Project MUSE, and ProQuest Dissertations and Theses. Each was searched across its full available coverage within the date limits stated above, and the final search was executed in September 2026. The second round, executed on 2 December 2026, searched two further sources: OpenAlex, an open index of scholarly works that covers journal articles, book chapters, and dissertations, and SciSpace, a semantic search engine for scholarly literature. It also added citation searching: the studies I had cited as context, including those found in a preliminary scan of Semantic Scholar and OpenAlex in November 2026, were entered as records from other sources. Neither round included hand-searching of journals, searches of grey literature, or contact with authors."

T[38] = "In the first round, search strings were constructed by pairing genre or text identifiers with mobility concepts and temporality keywords. Each pairing was entered as quoted phrases joined by AND (Table 3). Two limits were applied at the search stage, publication date (1978–2026) and language (English); publication type and subject matter were applied during screening. The same query set was used in each database, adapted to the syntax of the platform. The second round widened the vocabulary to include terms the first-round pairings had not covered, such as success, ambition, status, market, labour, time, temporality, and serial. In OpenAlex, a single Boolean query combining the four texts and both genres with these concepts was run against titles and abstracts, limited to 1978–2026. SciSpace ranks results by semantic relevance rather than Boolean matching, so I entered twelve natural-language questions covering each text, each genre, success and the Alger myth, money and exchange, serial publication, and narrative time, and exported the 50 highest-ranked results of each, limited to 1978–2026 (Table 3). In the second round, language was applied at screening."

T[42] = "In each round, duplicate records were removed before screening. At the same step, second-round records of studies already included in the first round were removed. A single reviewer (the author) then screened titles and abstracts against the criteria in Table 2 and assessed the full text of the remaining records in a second stage. Because one reviewer made all selection decisions, there was no independent duplicate screening, no calibration exercise, and no disagreement to resolve; this is acknowledged as a limitation."

T[65] = "The charted data were handled in three steps. First, I summarised the sources descriptively, counting them by publication date, venue type, primary text, and genre. Second, I coded the findings deductively into the four predefined categories and cross-tabulated those categories against primary text to produce an evidence map. Third, I synthesised the categories narratively and examined, for each source, whether narrative time was treated as an object of analysis, in order to answer RQ3. Results are presented in a flow diagram (Fig. 1), a summary of source characteristics by search round (Table 4), the charted data for each source (Supplementary Table S2), an evidence map (Table 5), and narrative text."

T[70] = "The first-round database searches returned 312 records. After 108 duplicates were removed, 204 unique records remained. Screening of titles and abstracts excluded 137 records that did not meet the core criteria, leaving 67 for full-text assessment. A further 50 were excluded at that stage. They focused primarily on non-American literature, lacked sustained engagement with the primary texts or genres, or did not address socioeconomic mobility, class, gender, or determinism. Seventeen sources were included from the first round. The second round identified 1,514 records (OpenAlex, 1,063; SciSpace, 436; citation searching, 15). After 183 duplicates and 16 records of studies already included had been removed, 1,315 records were screened. Title and abstract screening excluded 1,227 of them. Most of these did not discuss the four texts or the genres beyond a passing mention, or concerned other works by the same authors; others were studies of film adaptations or translations, teaching notes, or non-scholarly material. Of the 88 records assessed in full text, 21 were excluded. Nine were monographs, chapters of single-author monographs, or master’s and undergraduate theses. Five concerned other works, other media, or non-American literature, and four were reprints of included studies. Two were not in English, and the publication type of one could not be verified. Sixty-seven sources were included from the second round, giving 84 in total. Figure 1 shows the flow of sources through both rounds, and Supplementary Table S3 lists the records excluded at full text, with reasons."

T[72] = it("Of the 84 included sources, 64 are peer-reviewed journal articles, nine are chapters in edited scholarly volumes, six are doctoral dissertations, and five are book reviews published in peer-reviewed journals. The reviews are charted for the monographs they assess, which as books fell outside the eligible publication types: Howard (1985), reviewed by Cassell (1986) and Brennan (1987); Kaplan (1988), reviewed by Habegger (1990); Thomas (1997), reviewed by Lindley (1997); and Saunders (2009), reviewed by Joslin (2011). The sources were published between 1978 and 2026: one in the 1970s, five in the 1980s, ten in the 1990s, 19 in the 2000s, 40 in the 2010s, and nine since 2020. Of the 69 journal publications, 62 appeared in literary, cultural, or American-studies journals. The other seven appeared in journals of history (Sarachek, 1978; Lindley, 1997), nursing (Choperena and Fairman, 2018), women’s studies (Connell, 1997), and the social sciences (Wöll, 2017; Zhang and Zhang, 2009; Omrani and Royan, 2016). Sixty-six sources centred on one of the four primary texts or authors, or compared two of them. Eighteen offered genre-level accounts of naturalism (n = 9) or realism (n = 9). By text, 25 concerned The House of Mirth, 20 concerned Sister Carrie, ten concerned Alger, nine concerned Alcott, and two compared Sister Carrie with The House of Mirth. The second round changed the distribution most for Sister Carrie, which rose from one text-specific study to 20. Table 4 summarises these characteristics by search round.")

T[76] = "Supplementary Table S2 presents, for each included source, the data charted in relation to the review questions: the citation and venue, the search round, the primary text and focus, the theoretical framework, the principal themes, the mobility model to which the source contributes most directly, and whether the source treats narrative time. Table 4 summarises the characteristics of the sources by search round."

T[77] = "**Table 4.** Characteristics of the Sources Included in the Scoping Review, by Search Round (n = 84)"

T[79] = "_Note._ Decades are given by year of publication. Book chapters appeared in edited volumes; chapters of single-author monographs were excluded with monographs. “Treats narrative time” follows the definition given in the Conceptual Framework. The charted data for each source are given in Supplementary Table S2. Studies cited in the close readings and the Discussion that are not included, and monographs outside the eligible publication types, are cited as context and are not part of the mapped evidence."

T[82] = it("Table 5 cross-tabulates the sources by primary text and mobility model. The evidence is uneven. The House of Mirth is the most studied text (n = 25), and 20 of its studies are coded to performative refinement. Sister Carrie follows (n = 20), with 18 of its studies coded to determinist constraint. Determinist constraint is the most frequent code overall (n = 35) and draws mainly on the Sister Carrie studies and the genre-level studies of naturalism. Gendered labour is concentrated in the Alcott studies (n = 9) and in four readings of Wharton, and meritocratic ascent is largely confined to the Alger studies. All nine Alcott studies are coded to gendered labour, and all ten Alger studies to meritocratic ascent, one of them also to performative refinement. The scholarship on the two mid-century texts is thus narrower in the models it applies than the scholarship on the two novels.")

T[85] = it("_Note._ Eleven sources were coded to two models, so the model columns sum to 95 assignments across 84 sources. The two studies that compare Sister Carrie with The House of Mirth (Johnson, 2017; Tajibaeva, 2012) are listed separately. Merish (1996) and Wonham (2021), which draw on both novels within a genre-level argument, are listed with the genre-level studies.")

T[87] = it("**Meritocratic ascent (n = 12).** Ten of the twelve sources concern Alger. Sarachek (1978) tests the rags-to-riches story against the biographies of 187 American entrepreneurs. He finds that many who rose from humble origins grew up with absent or inadequate fathers, which moves the explanation of ascent from rewarded virtue to family circumstance. Shaheen (2005), Wöll (2017), and Kim (2018) examine how Alger constructs the city: as an open frontier detached from history, as a classless and emotionally reconciling New York, and as a game board on which Dick plays for respectability. A second strand reads the success story through the market and the print trade. Moon (1987) finds domesticity and capitalist uplift entangled in the bonds between men and boys, Hendler (1996) ties Alger’s masculinity to the market, Hoeller (2006) sets his heroes beside Barnum’s art of humbug, and Gowen (2022) shows how the newsboy novels racialise poverty. Lewis (2017) argues that Ragged Dick trains its readers in the fictionality of the myth it seems to endorse, and Nader (2018) shows that the book version added whole episodes to the serial. The two remaining sources read Sister Carrie as a plot of ascent: Leypoldt (2014) as a Balzacian novel of upward mobility and Potgieter (2012) as a narrative of Black migration. Across this strand, the representation of place, market, and print does ideological work, making the reward of virtue appear plausible.")

T[88] = it("**Performative refinement (n = 24).** Twenty of the 24 sources concern The House of Mirth. Clarke (2016) distinguishes economic class from social status and shows how status governs Lily Bart’s prospects. Dimock (1985) and Dutoit (1999) read her circulation through exchange, Shinbrot (2012) treats speculation as both a route to advancement and a source of ruin, and Mullen (2009) reads her self-management as a gendered response to the flows of capital. Gillan (2002) and Blanco Hidalga (2019) treat the self that Lily performs as produced by contract and by capitalist reification. Kassanoff (2000) and Harrison-Kahan (2004) show that race and whiteness underwrite the class position she performs, and Chaleila (2019) traces the absorption of the old elite by the nouveaux riches. Several studies follow performance into consumption and the body: food and drugs in Gerard (1998) and Navarro (2017), addictive habits in Goldsmith (2011), and the spectacle of domestic space in Von Rosk (2001). Blair (2004) shows that the novel’s first readers wanted a happy ending for an upwardly mobile heroine, Kudish (2021) reads Lily as faltering at the moment of attainment, and Petrie (2021) frames the novel through survival and thriving. Jones (2003), Pizer (1995b), and Connell (1997), coded also to other models, complete the Wharton group. Outside Wharton, Eby (1993) and Graham (2021) read Carrie’s self-construction as pecuniary emulation, Johnson (2017) asks what roles the leisure industry offers both heroines, and Kim (2018) reads Dick’s progress as a quest for respectability. In this strand, mobility depends on the successful performance of elite codes, and failure of performance is punished by exclusion.")

T[89] = it("**Gendered labour (n = 15).** Nine sources concern Alcott, four concern Wharton, and one each concerns Dreiser and the realist genre. The Alcott studies treat nursing and caregiving as the ground of the narrator’s authority. Slatus (2022) links nursing labour to moral authority, Shim (2014) reads the narrator’s androgyny as supporting that authority, and Daly-Galeano (2018) treats women’s medical authority as unruly and resistant to prescribed gender roles. Cappello (1994) and Laffrado (2002) examine how the narrator represents herself within the hospital’s constraints on looking and speaking, Smith (2018) reads the hospital as a site of queer family-making, and Daniele (2015) shows nurses cast as mothers of the nation. Choperena and Fairman (2018) read the sketches as evidence of nursing’s professionalisation, and Entel (2014) shows how their serial publication opened Alcott’s career as a writer. On Wharton, Jones (2003) ties poverty to women’s limited economic options, Connell (1997) sets Lily’s descent beside the working girls’ clubs of New York, Dorson (2014) reads the novel through emotional labour, and Schmidt (2024) reframes Lily’s decline as a depletion of energy produced by gendered labour. Palmer (2017) recovers the retail labour behind the scenes of consumption in Sister Carrie, and Campbell (2019) shows gender shaping realism as a genre. These studies suggest that women’s labour yields moral or symbolic standing more readily than economic advancement.")

T[90] = it("**Determinist constraint (n = 35).** This group draws on two main bodies of work. The first is the genre-level scholarship on naturalism (n = 9). Brennan (1987) and Cassell (1986), reviewing Howard (1985), discuss her account linking naturalist narrative form to the historical conditions of industrial capitalism. Egnal (2018) and Long (2006) reassess the boundaries and the gendering of the genre, Merish (1996) and Papke (2011) connect naturalism to commodity culture, and Roberts (2011) examines determinism and moral responsibility. Dudley (2002) reads sport as a figure for naturalism’s struggle for survival, and Fusco (2008) reads naturalist narrative beside silent film. The second is the scholarship on Sister Carrie (n = 18). Some studies test the determinist reading: Bäder (1985) argues that Carrie learns from her environment, St. Jean (2001) traces the novel’s sources for chance, free will, and necessity, and Soybnazarov (2026) treats her consumer appetite as morally ambiguous. Others relocate the constraint: in class and the home (Jurca, 2004; Omrani and Royan, 2016), in gendered desire (Yoon, 2007), in the railroad and its technologies (Gurman, 2017; Kornhiser, 2010; Stoehr, 2015), in money and abstraction (Reichardt, 2017), in energy and entropy (McNeilly, 2023), and in age (Windon, 2019). Maney (2018) shows that success in the novel yields dysphoria rather than pleasure, Drizou (2018) reads its two plotlines as progress and decline, and Zhang and Zhang (2009) compare it with An American Tragedy as an account of helplessness before social forces. Eby (1993), Graham (2021), and Potgieter (2012), coded also to other models, read Carrie’s rise against the forces that shape it. Six studies bring determinist readings to The House of Mirth, through exchange (Dimock, 1985), genre (Pizer, 1995b), evolutionary thought (Kim, 2006; Saltz, 2011; Joslin, 2011), and energy (Schmidt, 2024). The two comparative studies (Johnson, 2017; Tajibaeva, 2012) read both heroines through consumer culture and leisure.")

T[91] = "**Realist framework (n = 9).** Habegger (1990), reviewing Kaplan (1988), engages her argument that realism manages social instability by offering middle-class readers a containable account of change. Lindley (1997), reviewing Thomas (1997), engages the argument that realism records the failed promise of contract in the shift to corporate capitalism. Wonham (2018, 2021) connects realist fiction to economic debate and to marginalist theories of value, Totten (2019) to consumer culture’s production of social space, and Campbell (2019) to the gender of its writers and subjects. Three dissertations read realism through cultural capital and reform (Miller, 2002), through class experience of new spaces and speeds (Ridgway, 2011), and through clock time and factory discipline (Bald, 2018). None attaches to a single mobility model, but together they supply the frame within which the conditional promise of ascent in the realist texts can be read."

T[93] = it("In the charted data, narrative time is seldom the object of analysis. Six of the 84 sources (7%) treat it explicitly. Shaheen (2005) examines how Alger reconstructs place and time, in a way that bears on episodic temporal structure. Three studies of Sister Carrie read its time directly. Stoehr (2015) shows railway time-tables compressing time and reconfiguring subjectivity, Drizou (2018) reads Carrie’s anticipation of the future and Hurstwood’s retreat into the past as two temporal plotlines, and Windon (2019) binds fortune to the body’s rise and decline in Hurstwood’s “slope of the years.” Two dissertations treat time at the level of genre: Fusco (2008) reads naturalist narrative beside the temporality of silent film, and Bald (2018) reads realism as a negotiation between felt time and the clock time of factory labour and class stratification. Other studies come close without analysing the arrangement of time (its sequence, duration, repetition, or omission) as the means by which mobility is represented. Examples are Kudish (2021) on Lily’s faltering at the moment of attainment, Schmidt (2024) on depletion, Nader (2018) on the episodes added in revision, and Kornhiser (2010) on deep time. No included source applies a sustained temporal analysis to Hospital Sketches or The House of Mirth, and none compares temporal form across the four texts. The second search round raised the count from one source to six but did not change the pattern: narrative time is a marginal category in this scholarship, and the attention it receives is concentrated on Dreiser.")

T[99] = it("This reading is consistent with the mapped scholarship. Shaheen (2005), Wöll (2017), and Kim (2018) describe a setting that absorbs inequality. Sarachek’s (1978) study of entrepreneurs explains many documented rags-to-riches careers through family circumstance, a frame quite different from the novel’s moral economy. Shaheen’s attention to place and time approaches episodic structure directly, and Nader’s (2018) evidence on revision bears on it. Neither, however, analyses the episodes as the means by which advancement is granted, so the marker of episodic segmentation extends the scholarship rather than repeating it.")

T[103] = "The mapped scholarship converges on the novel’s market logic. Dimock (1985) reads Lily’s circulation through exchange, Shinbrot (2012) treats speculation as both route and ruin, and Pizer (1995b) reads the plot as naturalist. Clarke (2016), separating class from status, cautions that such readings overestimate economic forces. Studies of consumption and the body, from Gerard (1998) to Navarro (2017), follow the same decline as a slow wasting. Recursive stalling gives a temporal account of what these studies describe as exchange, risk, and depletion: the same opportunities return, and each return costs Lily more."

T[107] = "Slatus (2022) and Shim (2014), on nursing authority and androgyny, Daly-Galeano (2018), on unruly medical authority, and Cappello (1994), Laffrado (2002), and Smith (2018), on the narrator’s self-representation and the hospital household, supply the gendered-labour frame within which this intensity operates. The temporal analysis adds that the rhythm of crisis and pause is itself the means by which symbolic capital is accumulated."

T[111] = it("Merish’s (1996) account of commodity display and Soybnazarov’s (2026) reading of Carrie’s consumer appetite as morally ambiguous both fit these abrupt shifts of setting. Among the mapped studies, Drizou (2018) offers the closest temporal reading of the novel. Drizou argues that Dreiser presents the turn of the century as a moment wavering between an uncertain future and an inherited past. Carrie’s anticipation of what is to come and Hurstwood’s retreat into what has been embody that wavering. Centrifugal drift complements this reading by locating the novel’s temporality in the arrangement of its scenes rather than in its characters’ orientations towards time. Other mapped studies find the same dislocation in the novel’s technologies and timescales. Stoehr (2015) shows how the railroad compresses time and space in Carrie’s first journey. Gurman (2017) reads the novel’s determinism as mechanical and technological, and Windon (2019) shows how Dreiser binds fortune to the body’s rise and decline in Hurstwood’s “slope of the years.” Maney (2018) adds that success in the novel yields little pleasure. That is the experiential counterpart of centrifugal drift: Carrie arrives without the sense of having progressed.")

T[114] = it("This review identified 84 sources (64 peer-reviewed journal articles, nine chapters in edited volumes, six doctoral dissertations, and five book reviews) on social mobility, determinism, and narrative form in the four texts. On RQ1, the evidence is uneven. It is densest for The House of Mirth (n = 25) and Sister Carrie (n = 20), thinner for Alger (n = 10) and Hospital Sketches (n = 9), and 18 sources give genre-level accounts. On RQ2, the scholarship supports four models of mobility: determinist constraint, performative refinement, gendered labour, and meritocratic ascent. A realist framework conditions how they are read. On RQ3, narrative time is seldom the object of analysis; six sources treat it explicitly, and four of these concern Alger or Dreiser. On RQ4, three gaps stand out. The first is the absence of sustained temporal analysis of Hospital Sketches and The House of Mirth. The second is the narrow range of models applied to the mid-century texts: every Alcott study is coded to gendered labour and every Alger study to meritocratic ascent. The third is the lack of work linking the four models to the formal means that produce them. The second search round corrected two findings of the first. After the first round alone, Sister Carrie had a single text-specific study, and only one source treated narrative time. Both results reflected the reach of the original queries, not the state of the scholarship.")

T[122] = "First, the review was not registered and no protocol was published, so its decisions cannot be checked against a pre-specified plan. The second search round was added after the first had been charted, because the first round had missed eligible studies. Both rounds applied the same criteria, but the decision to search again was not planned in advance. Second, a single reviewer selected, charted, and coded all sources. Without independent duplicate work, inter-rater reliability is unknown, and the thematic categories reflect one reader’s judgement. Third, the searches covered six sources and citation searching of studies already known to me, without hand-searching, systematic reference-list scanning, grey literature, or author contact. Relevant studies may still have been missed, particularly monographs and book chapters. SciSpace ranks results by semantic relevance, and only the 50 highest-ranked results of each question were screened, so its contribution cannot be reproduced exactly; every source it contributed was checked against Crossref or OpenAlex. Second-round records were de-duplicated against the studies included in the first round but not against the records excluded there, so some records may have been screened, and counted, in both rounds. Fourth, the searches were limited to English-language scholarship and may have missed international perspectives on American literary temporality; two second-round records were excluded on language alone. Fifth, even the broader vocabulary of the second round combined text and genre names with a limited set of concepts. Recent work on the nonhuman in naturalism, such as the essays collected by Brandt and Danielsson (2023), illustrates what the queries were not designed to capture. Sixth, no critical appraisal was undertaken, so the review maps what has been argued, not how well. Seventh, setting mid-century narratives of self-making beside turn-of-the-century novels risks reducing differences of period, audience, and form of publication to a single contrast of temporal form. The close readings treat serial publication as a competing explanation, but four texts cannot fully separate these factors. Eighth, the readings are those of a scholar trained in comparative and transnational literary studies. That standpoint may foreground mobility as a cross-cultural narrative problem more than a specialist in nineteenth-century American literature would. Finally, the focus on four canonical texts was chosen to test whether the method is viable. As a new critical approach, fragmented temporal analysis needs further refinement and application to a wider range of literary styles."

T[124] = it("This article has combined a PRISMA-ScR scoping review with a newly defined framework, fragmented temporal analysis, to examine how American realism and naturalism represent social mobility. The review maps 84 sources into four models of mobility and shows that narrative time is rarely the object of analysis: six sources treat it explicitly, and none does so for Hospital Sketches or The House of Mirth. The close readings suggest that temporal structure helps drive the ideological claims of these texts. In the mid-century narratives of self-making read here, episodic fragmentation creates conditional, morally legible opportunities for ascent. In the turn-of-the-century novels, temporal fragmentation exposes the structural constraints of modern capitalism and narrows the room for agency. The two pairs of texts also differ in period, audience, and form of publication, and neither Ragged Dick nor Hospital Sketches is a realist novel in the strict sense. The contrast is therefore best treated as a hypothesis to test against a wider corpus, including realist mobility novels such as Howells’s _The Rise of Silas Lapham_. It is not yet a conclusion about the two genres.")

T[125] = it("These results suggest three next steps. First, the gaps in the evidence map can be addressed directly: by temporal readings of Hospital Sketches and The House of Mirth, and by studies that apply models other than meritocratic ascent and gendered labour to the mid-century texts. Second, future research could add African American, immigrant, and working-class narratives from the same period and ask whether marginalised authors use temporal fragmentation differently. Comparative work across national literary traditions would also test how far the four mobility models generalise. Third, digital humanities methods could map episodic structures and temporal shifts quantitatively across large corpora of nineteenth-century fiction, revealing broader trends in how American fiction represents social mobility.")

T[179] = "**Figure 1.** Flow of sources of evidence through the scoping review. The diagram, in PRISMA-ScR format, shows the two search rounds. First round (September 2026; MLA International Bibliography, JSTOR, Project MUSE, ProQuest Dissertations and Theses): records identified (n = 312), screened by title and abstract (n = 204), full texts assessed for eligibility (n = 67), and sources included (n = 17). Second round (December 2026; OpenAlex, SciSpace, citation searching): records identified (n = 1,514), screened (n = 1,315), full texts assessed (n = 88), and sources included (n = 67). In total, 84 sources were included. The number excluded at each stage is shown with reasons. Adapted from Tricco et al. (2018)."

T[181] = "All data generated or analysed during this study are included in this published article and its supplementary information files. The sources analysed are published works listed in the References, and the search strategies are reported in Table 3. The charted data for each source are given in Supplementary Table S2, and the records excluded at full text are listed with reasons in Supplementary Table S3."

exec(open('revision/editor_revisions.py').read())
exec(open('revision/framing_revisions.py').read())
for i, txt in T.items():
    set_par(P(i), txt)

T102 = P(102).text.replace('Recent criticism outside the mapped evidence supports this temporal reading.', 'Two mapped studies support this temporal reading.')
assert 'Two mapped studies' in T102
set_par(P(102), T102)

# ------------------------------------------------------------------ disclosure of AI-tool use (new subsection after Validity of the Design)
AI_HEAD = "Use of Artificial Intelligence Tools"
AI_TEXT = ("Artificial intelligence tools were used in the revision of this review. SciSpace, a semantic search engine for scholarly literature, was one of the expansion-search sources (see Information Sources). "
           "An AI assistant, Claude (Anthropic), was used to retrieve and de-duplicate records in the expansion search, to propose title-and-abstract screening decisions and draft charting entries for the records it retrieved, "
           "to verify bibliographic details against Crossref and OpenAlex, and to assist with drafting and language editing of the revised text. "
           "The author checked and finalised every screening decision, charting entry, and passage of text, and takes full responsibility for the content of the article.")
_h = copy.deepcopy(blocks[66]); _p = copy.deepcopy(blocks[67])
blocks[67].addnext(_h); _h.addnext(_p)
_hp = docx.text.paragraph.Paragraph(_h, d); _pp = docx.text.paragraph.Paragraph(_p, d)
for _el in (_hp, _pp):
    for r in list(_el.runs): r._r.getparent().remove(r._r)
set_par(_hp, AI_HEAD, red='all'); set_par(_pp, AI_TEXT, red='all')
if TRACK:
    mark_par(_hp, 'ins'); mark_par(_pp, 'ins')

# ------------------------------------------------------------------ tables
tables = d.tables
# Table 1 (PCC): population wording
c = tables[0].rows[1].cells[1]
set_cell(c, it("Scholarly sources (peer-reviewed articles, book reviews in peer-reviewed journals, chapters in edited scholarly volumes, and doctoral dissertations) that address one or more of four primary texts, Ragged Dick (1868), Hospital Sketches (1863), Sister Carrie (1900), and The House of Mirth (1905), or that offer genre-level accounts of American realism and naturalism applicable to them"))
# Table 2 (eligibility): publication type row
r = tables[1].rows[1].cells
set_cell(r[1], "Peer-reviewed journal articles, book reviews published in peer-reviewed journals, chapters in edited scholarly volumes, and doctoral dissertations")
set_cell(r[2], "Non-scholarly and non-peer-reviewed material; monographs and chapters of single-author monographs; master’s and undergraduate theses")

# Table 3 (search): relabel first-round rows, add second-round rows
t3 = tables[2]
lab = {'Genre and concept': 'Primary databases: genre and concept', 'Text and concept': 'Primary databases: text and concept', 'Method and form': 'Primary databases: method and form'}
for row in t3.rows:
    k = row.cells[0].text.strip()
    if k in lab:
        set_cell(row.cells[0], lab[k])
set_cell(t3.rows[0].cells[1], t3.rows[0].cells[1].text.replace('Search pairings (quoted phrases joined by AND)', 'Search strings'), bold=True) if 'Search pairings' in t3.rows[0].cells[1].text else None
limits_tr = t3.rows[-1]._tr
new_rows = [
    ('Expansion strategy: OpenAlex (titles and abstracts)', '(“Ragged Dick” OR “Horatio Alger” OR “Hospital Sketches” OR “House of Mirth” OR “Sister Carrie” OR “American naturalism” OR “American literary naturalism” OR “American realism” OR “American literary realism”) AND (mobility OR class OR status OR success OR ambition OR determinism OR consumption OR gender OR labor OR labour OR time OR temporality OR serial OR market)'),
    ('Expansion strategy: SciSpace (semantic ranking)', 'Twelve natural-language questions on each primary text, each genre, success and the Alger myth, money and marriage in The House of Mirth, serial publication of Alcott’s sketches, a comparison of the two novels, and narrative time in Sister Carrie and The House of Mirth (for example, “How do critics analyse narrative time, temporality, delay, or repetition in Sister Carrie or The House of Mirth?”); 50 highest-ranked results of each'),
    ('Expansion strategy: citation searching', 'Studies cited as context in the close readings and the Discussion, including those found in a preliminary scan of Semantic Scholar and OpenAlex (November 2026)'),
]
for a, b in new_rows:
    tr = copy.deepcopy(limits_tr)
    limits_tr.addprevious(tr)
    row = docx.table._Row(tr, t3)
    if TRACK: mark_row(tr, 'ins')
    set_cell(row.cells[0], a, red='all')
    set_cell(row.cells[1], it(b), red='all')
set_cell(t3.rows[-1].cells[1], "Publication date 1978–2026 in both stages. English language: applied when searching in the primary database search and at screening in the expansion search. No other filters were applied.")

# Table 4: rebuild as characteristics by round (drop last column)
t4 = tables[3]
tbl = t4._tbl
if TRACK:
    old_tbl = copy.deepcopy(tbl)
    for tr in old_tbl.findall(qn('w:tr')):
        mark_row(tr, 'del')
    delete_runs_tracked(old_tbl, None)
    tbl.addprevious(old_tbl)
    sep = copy.deepcopy(blocks[77]); tbl.addprevious(sep)   # spacer paragraph between the two tables
    for ch in list(sep):
        if ch.tag != qn('w:pPr'): sep.remove(ch)
    sp = docx.text.paragraph.Paragraph(sep, d)
    mark_par(sp, 'ins')
grid = tbl.tblGrid
gcs = grid.findall(qn('w:gridCol'))
grid.remove(gcs[-1])
for tr in tbl.findall(qn('w:tr')):
    tcs = tr.findall(qn('w:tc'))
    tr.remove(tcs[-1])
rows4 = [('Characteristic', 'Primary databases (n = 17)', 'Expansion strategies (n = 67)', 'Total (n = 84)', 'H')]
def trio(o, s): return (str(o), str(s), str(o + s))
rows4.append(('Publication type', '', '', '', 'S'))
for lab_, key in [('Peer-reviewed journal article', 'article'), ('Chapter in edited volume', 'chapter'), ('Doctoral dissertation', 'dissertation'), ('Book review in peer-reviewed journal', 'review')]:
    rows4.append((lab_,) + trio(N[('orig', key)], N[('supp', key)]) + ('',))
rows4.append(('Decade of publication', '', '', '', 'S'))
for dd in ['1970s', '1980s', '1990s', '2000s', '2010s', '2020s']:
    rows4.append((dd,) + trio(DEC[('orig', dd)], DEC[('supp', dd)]) + ('',))
rows4.append(('Primary text or focus', '', '', '', 'S'))
for g in [RD, HS, HM, SC, CMP, NAT, REA]:
    rows4.append((it(g),) + trio(GRP[('orig', g)], GRP[('supp', g)]) + ('',))
rows4.append(('Treats narrative time explicitly',) + trio(TIME['orig'], TIME['supp']) + ('S',))
trs = tbl.findall(qn('w:tr'))
body_tpl = copy.deepcopy(trs[1])
for tr in trs[1:]:
    tbl.remove(tr)
for r_ in rows4[1:]:
    tbl.append(copy.deepcopy(body_tpl))
trs = tbl.findall(qn('w:tr'))
widths = [Inches(3.0), Inches(1.15), Inches(1.15), Inches(1.0)]
for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
    gc.set(qn('w:w'), str(int(w.twips if hasattr(w, 'twips') else w / 635)))
for tr, r_ in zip(trs, rows4):
    if TRACK: mark_row(tr, 'ins')
    row = docx.table._Row(tr, t4)
    for j in range(4):
        row.cells[j].width = widths[j]
        indent = '' if (r_[4] in ('H', 'S') or j) else '    '
        set_cell(row.cells[j], indent + r_[j] if r_[j] else '', bold=(r_[4] == 'H' or (r_[4] == 'S' and j == 0)), red='all')

# Table 5: evidence map
t5 = tables[4]
rows5 = []
order = [RD, HM, HS, SC, CMP, NAT, REA]
need = 1 + len(order) + 1
while len(t5.rows) < need:
    newtr = copy.deepcopy(t5.rows[4]._tr)
    t5.rows[4]._tr.addnext(newtr)
    for t in newtr.iter(qn('w:t')):
        t.text = ''
    if TRACK: mark_row(newtr, 'ins')
models = [MA, PR, GL, DC, RF]
tot = Counter()
for i, g in enumerate(order, start=1):
    row = t5.rows[i]
    set_cell(row.cells[0], it(g))
    for j, m in enumerate(models, start=1):
        v = X[g][m]; tot[m] += v
        set_cell(row.cells[j], str(v) if v else '–')
    n = GRP[('orig', g)] + GRP[('supp', g)]
    set_cell(row.cells[6], str(n))
last = t5.rows[need - 1]
set_cell(last.cells[0], 'Total', bold=True)
for j, m in enumerate(models, start=1):
    set_cell(last.cells[j], str(tot[m]), bold=True)
set_cell(last.cells[6], '84', bold=True)
assert sum(tot.values()) == 95
w5 = [Inches(1.35)] + [Inches(0.95)] * 5 + [Inches(0.45)]
set_cell(t5.rows[0].cells[6], 'n', bold=True)
for gc, w in zip(t5._tbl.tblGrid.findall(qn('w:gridCol')), w5):
    gc.set(qn('w:w'), str(int(w / 635)))
for row in t5.rows:
    for c, w in zip(row.cells, w5):
        c.width = w
        for pp in c.paragraphs:
            for rr in pp.runs:
                rr.font.size = Pt(9 if row._tr is t5.rows[0]._tr else 10)

# ------------------------------------------------------------------ references
ref_start = next(i for i in range(len(blocks)) if blocks[i].tag == qn('w:p') and P(i).text.startswith('References marked with an asterisk'))
ref_end = next(i for i in range(ref_start, len(blocks)) if blocks[i].tag == qn('w:p') and P(i).style.name == 'Heading 1')
ref_paras = [blocks[i] for i in range(ref_start + 1, ref_end)]
already = {  # context references that are now included: add asterisk
    'Daniele D (2015)', 'Drizou M (2018)', 'Entel R (2014)', 'Gurman E (2017)', 'Johnson A (2017)', 'Kudish A (2021)', 'Lewis MJ (2017)',
    'Maney JB (2018)', 'McNeilly S (2023)', 'Moon M (1987)', 'Nader JM (2018)', 'Schmidt A (2024)', 'Stoehr L (2015)', 'Windon NA (2019)'}
existing_keys = set()
for el in ref_paras:
    p = docx.text.paragraph.Paragraph(el, d)
    for a in already:
        if p.text.startswith(a):
            star = copy.deepcopy(p.runs[0]._r); p.runs[0]._r.addprevious(star)
            sr = docx.text.run.Run(star, p); sr.text = '*'; sr.italic = False
            if TRACK: _wrap(p, sr, 'ins')
            elif not CLEAN: sr.font.color.rgb = RED
            existing_keys.add(a)
assert existing_keys == already, already - existing_keys
skip = {'Daniele2015', 'Drizou2018', 'Entel2014', 'Gurman2017', 'Johnson2017', 'Kudish2021', 'Lewis2017', 'Maney2018', 'McNeilly2023', 'Moon1987', 'Nader2018', 'Schmidt2024', 'Stoehr2015', 'Windon2019'}
new_refs = ['*' + MAN[s[0]] for s in S if s[1] == 'supp' and s[0] not in skip]
new_refs += ['Thomas B (1997) American literary realism and the failed promise of contract. University of California Press, Berkeley',
             'Saunders JP (2009) Reading Edith Wharton through a Darwinian lens: evolutionary biology issues in her fiction. McFarland, Jefferson']
tpl = next(el for el in ref_paras if docx.text.paragraph.Paragraph(el, d).text.startswith('*Clarke'))
anchor = ref_paras[-1]
for txt in new_refs:
    el = copy.deepcopy(tpl)
    anchor.addnext(el); anchor = el
    set_par(docx.text.paragraph.Paragraph(el, d), txt, red='all')
    if TRACK: mark_par(docx.text.paragraph.Paragraph(el, d), 'ins')
# sort all reference paragraphs
def sk(el):
    t = ''.join(x.text or '' for x in el.iter(qn('w:t'))).lstrip('*').strip()
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    m = re.match(r'(.+?)\((\d{4})([ab]?)\)', t)
    return (re.sub(r'[^a-z ]', '', m.group(1)).strip(), m.group(2), m.group(3)) if m else (t, '', '')
head = blocks[ref_start]
all_refs = [el for el in head.itersiblings() if el.tag == qn('w:p')]
all_refs = all_refs[:all_refs.index(next(el for el in all_refs if docx.text.paragraph.Paragraph(el, d).style.name == 'Heading 1'))]
for el in all_refs:
    el.getparent().remove(el)
prev = head
for el in sorted(all_refs, key=sk):
    prev.addnext(el); prev = el

cp = d.core_properties
cp.author = ''; cp.last_modified_by = ''; cp.comments = ''; cp.title = ''; cp.subject = ''; cp.keywords = ''
d.save(OUT)
print('saved', OUT, 'refs', len(all_refs))
