# Supplementary-source check of the mapped studies

Manuscript: *Social mobility in American realism and naturalism: a PRISMA-ScR scoping review* (HSSC submission, anonymised).
Search date: 2 December 2026. Eligibility: manuscript Table 2, unchanged.

## 1. What was done

The original review searched MLA International Bibliography, JSTOR, Project MUSE and ProQuest Dissertations & Theses (September 2026). This check adds three sources:

| Source | Strategy | Records |
|---|---|---|
| OpenAlex (title and abstract field) | `("Ragged Dick" OR "Horatio Alger" OR "Hospital Sketches" OR "House of Mirth" OR "Sister Carrie" OR "American naturalism" OR "American literary naturalism" OR "American realism" OR "American literary realism") AND (mobility OR class OR status OR success OR ambition OR determinism OR consumption OR gender OR labor OR labour OR time OR temporality OR serial OR market)`, 1978–2026 | 1,063 |
| SciSpace (semantic search) | 12 natural-language queries covering each text, each genre, success/ambition, money/exchange, serial publication and narrative time; top 50 per query, `year:1978-2026` (queries listed in `imports/scispace_2026-12-02.csv.queries.json`) | 600 hits, 436 unique |
| Citation searching | Studies the manuscript cites outside the mapped evidence (Limitations, close readings) | 15 |

The new query set adds the vocabulary that Limitations names as missing (success, ambition, time, temporality, serial) and takes the four texts in one Boolean search instead of one text–concept pair each.

Scopus was also tried, but the API key was rejected (HTTP 401), so it is not included.

## 2. Verification of the 17 mapped studies

All 16 DOIs in the reference list resolve in Crossref to the cited author, year, journal, volume, issue and pages. Shim (2014) has no DOI; OpenAlex indexes it in *여성연구논집* (2014). Minor metadata notes:

- Wonham (2021) and McNeilly (2023) appeared online in 2020 and 2022; the issue years in the reference list are correct.
- Dimock (1985) is also indexed as a 2003 reprint in the Oxford casebook. Count it once.
- Shaheen (2005): Crossref gives issue 33(1).

Which added source retrieved each mapped study:

| Study | Retrieved by |
|---|---|
| Brennan 1987 | NOT RETRIEVED (the OpenAlex hit was Cassell's 1986 review of the same book) |
| Clarke 2016 | OpenAlex; SciSpace |
| Daly-Galeano 2018 | SciSpace |
| Dimock 1985 | SciSpace |
| Egnal 2018 | OpenAlex; SciSpace |
| Habegger 1990 | OpenAlex; SciSpace |
| Jones 2003 | OpenAlex; SciSpace |
| Merish 1996 | NOT RETRIEVED |
| Pizer 1995b | OpenAlex; SciSpace |
| Sarachek 1978 | OpenAlex |
| Shaheen 2005 | OpenAlex |
| Shim 2014 | OpenAlex |
| Shinbrot 2012 | SciSpace |
| Slatus 2022 | SciSpace |
| Soybnazarov 2026 | OpenAlex; SciSpace |
| Wöll 2017 | OpenAlex |
| Wonham 2021 | OpenAlex |

The added sources retrieve 15 of the 17 mapped studies. Brennan (1987) and Merish (1996) were not retrieved by either source, although their DOIs resolve, so their inclusion rests on the original search alone.

## 3. Flow of the supplementary search (PRISMA-ScR item 14)

| Stage | n |
|---|---|
| Records identified: OpenAlex 1,063; SciSpace 436; citation searching 15 | 1,514 |
| Duplicates removed (DOI, then title similarity) | 183 |
| Records screened on title and abstract | 1,331 |
| Excluded on title and abstract (suggested) | 1,226 |
| &nbsp;&nbsp;focal text or genre not discussed, or other works or authors only | 311 |
| &nbsp;&nbsp;focal text only mentioned in passing in the abstract | 376 |
| &nbsp;&nbsp;no mobility, class, gender or determinism | 26 |
| &nbsp;&nbsp;excluded after reading the title (other works, film or translation studies, non-scholarly, editorials and reviews of other books) | 513 |
| Records for full-text assessment | 105 |
| &nbsp;&nbsp;already among the 17 mapped studies | 18 records (16 studies) |
| &nbsp;&nbsp;probable new eligible studies | 51 records (**47 studies**) |
| &nbsp;&nbsp;need a closer check (publication type, focus or language) | 36 |

**These are suggested title and abstract decisions, not final ones.** They are in `screening/ta_R1_prescreen_suggestions.csv` with a reason for each record. The official sheet `screening/ta_R1.csv` is left blank for the reviewer. Full texts have not been assessed.

## 4. Probable new eligible studies (47)

The `time` tag marks studies whose titles or abstracts say they analyse narrative or represented time.


### Ragged Dick (2)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 2008 | Amy Dunham Strand | Vocal (Im)Propriety and the Management of Sociopolitical Mobility in The Wide, Wide World and Ragged Dick | Routledge eBooks | 10.4324/9780203888520-7 | sociopolitical mobility |
| 2017 | Michael Jay Lewis | The Myth Isn’t Mine but Its Fictionality Is: Alger’s Ragged Dick, Twain/Beach’s “Stephen Girard,” and the Read | Lit-literature Interpretation Theory | 10.1080/10436928.2017.1388738 | success myth; cited in MS |

### Alger (4)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 1987 | Michael Moon | "The Gentle Boy from the Dangerous Classes": Pederasty, Domesticity, and Capitalism in Horatio Alger | Representations | 10.2307/2928532 | capitalism/domesticity; cited in MS |
| 1996 | Glenn Hendler | Pandering in the Public Sphere: Masculinity and the Market in Horatio Alger | American Quarterly | 10.1353/aq.1996.0033 | masculinity/market |
| 2006 | Hildegard Hoeller | Freaks and the American Dream: Horatio Alger, P. T. Barnum, and the Art of Humbug | Studies in American Fiction |  | success myth |
| 2022 | Emily Gowen | “Ain’t Any Chance to Rise in the Paper Business”: Horatio Alger, Newsboys, and the Racialization of Poverty | American Literature |  | poverty/mobility |

### Hospital Sketches (5)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 1994 | Mary Cappello | "Looking About Me With All My Eyes": Censored Viewing, Carnival, and Louisa May Alcott's Hospital Sketches | Arizona Quarterly: A Journal of American |  | gender/authority |
| 2004 | Laura Laffrado | 'How Could You Leave Me Alone When the Room Was Full of Men!': Gender and Self- Representation in Louisa May A | ESQ |  | gender/self-representation |
| 2015 | Daniela Daniele | Domestic Wounds: Nursing in Louisa May Alcott’s War tales | European Journal of American Studies | 10.4000/ejas.10747 | nursing/gender; cited in MS |
| 2017 | Ana Choperena | Louisa May Alcott and Hospital Sketches: An innovative approach to gender and nursing professionalization | Journal of Advanced Nursing | 10.1111/jan.13510 | gender/nursing labour |
| 2018 | Kaitlyn Smith | "A Fellow Feeling for Lads": Civil War Nursing and Queer Family-Making in Louisa May Alcott's Hospital Sketche | Pacific Coast Philology |  | nursing labour/gender |

### House of Mirth (13)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 1997 | Eileen Connell | Edith Wharton joins the working classes:The house of mirth and the New York City working girls’ clubs | Women s Studies | 10.1080/00497878.1997.9979186 | class/working women |
| 1999 | Thomas Dutoit | Symbolic or monetary exchange: money, hospitality and the home in Edith Wharton's The House of Mirth | Tropismes | 10.64977/pabd4252 | money/exchange |
| 2000 | Jennie A. Kassanoff | Extinction, Taxidermy, Tableaux Vivants: Staging Race and Class in The House of Mirth | PMLA/Publications of the Modern Language | 10.2307/463231 | race/class |
| 2001 | Nancy Von Rosk | Spectacular Homes and Pastoral Theaters: Gender, Urbanity and Domesticity in the House of Mirth | Studies in the novel |  | gender/class |
| 2006 | Sharon Kim | Lamarckism and the Construction of Transcendence in the House of Mirth | Studies in the novel |  | heredity/determinism |
| 2009 | Patrick Mullen | The Aesthetics of Self-Management: Intelligence, Capital, and The House of Mirth | NOVEL A Forum on Fiction | 10.1215/00295132-2008-003 | capital/self-management |
| 2011 | Laura Saltz | "The Vision-Building Faculty": Naturalistic Vision in The House of Mirth | Modern fiction studies | 10.1353/mfs.2011.0029 | naturalism/determinism |
| 2011 | Meredith Goldsmith | Cigarettes, Tea, Cards, and Chloral: Addictive Habits and Consumer Culture in The House of Mirth | American Literary Realism | 10.5406/amerlitereal.43.3.0242 | consumer culture |
| 2014 | James Dorson | Intimate Exchanges: Work, Affect, and Exploitation in Edith Wharton’s The House of Mirth | American Studies in Scandinavia | 10.22439/asca.v46i1.5150 | work/exploitation |
| 2019 | Wisam Abughosh Chaleila | The collapse of the American upper-class collective identity: Capitalism and the nouveaux riches in Edith Whar | Cogent Arts and Humanities | 10.1080/23311983.2019.1594515 | class/nouveaux riches |
| 2021 | Adele Kudish | “At the very moment of attainment”: Self-Deception in La Princesse de Clèves and The House of Mirth | Edith Wharton Review | 10.5325/editwharrevi.37.2.0132 | **time** (delay); cited in MS |
| 2023 | Hannah L. Huber | “A Great Blaze of Electric Light”: Illuminating Sleeplessness in Edith Wharton’s The House of Mirth | University of Illinois Press eBooks | 10.5622/illinois/9780252045400.003.0004 | **time** (sleep, social calendar); class |
| 2024 | Alexis Schmidt | The “vast gilded void” of Leisure: Energy and Work in The House of Mirth | Edith Wharton Review | 10.5325/editwharrevi.40.1-2.0054 | labour/energy; cited in MS |

### Sister Carrie + House of Mirth (1)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 2017 | Allan Johnson | The Pleasures of “Conspicuous Leisure” in Sister Carrie and The House of Mirth | English Studies | 10.1080/0013838x.2017.1365520 | leisure/class; cited in MS |

### Sister Carrie (18)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 1985 | Rudolf Bäder | Dreiser's Sister Carrie, More Pupil than Victim | International fiction review |  | determinism |
| 1993 | Clare Virginia Eby | The psychology of desire: Veblen's `pecuniary emulation' and `invidious comparison' in | Studies in American Fiction |  | emulation/class |
| 2001 | Shawn St. Jean | "Aye, Chance, Free Will, and Necessity": Sister Carrie's Literary Interweavings | The Midwest quarterly |  | determinism |
| 2004 | Catherine Jurca | Dreiser, class, and the home | Cambridge University Press eBooks | 10.1017/ccol052181555x.007 | class |
| 2007 | Joewon Yoon | Desiring Women in American Naturalism: Frank Norris’s McTeague and Theodore Dreiser’s Sister Carrie | Feminist Studies in English Literature | 10.15796/fsel.2007.15.1.003 | gender/desire |
| 2012 | Koen Potgieter | “This Disintegrating Force”: Reading Theodore Dreiser’s Sister Carrie as a Narrative of Black Upward Mobility | aspeers emerging voices in american stud | 10.54465/aspeers.05-07 | upward mobility |
| 2014 | Günter Leypoldt | What Carrie Wants: Romantic Longing and Balzac’s Upward Mobility Novel in Theodore Dreiser’s Sister Carrie | REAL- YEARBOOK OF RESEARCH IN ENGLISH AN |  | upward mobility |
| 2015 | Liz Stoehr | Time-Tables, Visual Culture, and the Reconfiguration of Subjectivity in Theodore Dreiser's Sister Carrie and A | LIT Literature Interpretation Theory | 10.1080/10436928.2015.1062689 | **time**; cited in MS |
| 2016 | Elham Omrani | Class oppression, commodification, and consumerism in Dreiser’s Sister Carrie | Khazar journal of humanities and social  | 10.5782/2223-2621.2016.19.3.39 | class/consumption |
| 2016 | Ashley Palmer | Forgetting the Uncomfortable: Reading the Shadows of Retail Labor in Sister Carrie and Susan Lenox | American Literary Realism | 10.5406/amerlitereal.49.2.0129 | retail labour |
| 2017 | Ulfried Reichardt | Counting Success and Measuring Value: Money, Numbers, and Abstraction in Theodore Dreiser's Sister Carrie | Studies in American naturalism | 10.1353/san.2017.0005 | success/money |
| 2017 | Elissa Gurman | “Onward, Onward”: Sister Carrie and the Railroad | Canadian Review of American Studies | 10.3138/cras.2016.015 | determinism/technology; cited in MS |
| 2018 | J. Bret Maney | "A Bit of Ashes in Their Hands": The Dysphoria of Success in Sister Carrie | Studies in American naturalism | 10.1353/san.2018.0000 | success; cited in MS outside mapped evidence |
| 2018 | Myrto Drizou | Wavering in Delight: Time, Progress, and the Turn of the Century in Theodore Dreiser’s Sister Carrie | University Press of Florida eBooks | 10.5744/florida/9780813056043.003.0002 | **time**; cited in MS |
| 2019 | Windon NA | The Slope of the Years: Sister Carrie and Narratives of Aging in Late Nineteenth-Century American Literature | Studies in American Fiction | 10.1353/saf.2019.0014 | **time**/aging; cited in MS |
| 2021 | Wendy Graham | Pecuniary Emulation, Anomie, and the Alleged Metropolitan Conversion of Sister Carrie | Routledge eBooks | 10.4324/9781003008354-31 | emulation/class |
| 2022 | Sam McNeilly | The forces of fossil capital: Sister Carrie and American literary naturalism’s industrial middle-class ideolog | Textual Practice | 10.1080/0950236x.2022.2056766 | class/determinism; cited in MS |
| 2026 | 鑫 罗 | A Study of Class Mobility and the Alienation of Needs in Sister Carrie from a Naturalist Perspective | World Literature Studies | 10.12677/wls.2026.145096 | class mobility |

### Naturalism (genre) (3)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 2011 | Ian F. Roberts | Determinism, Free Will, and Moral Responsibility in American Literary Naturalism | Oxford University Press eBooks | 10.1093/oxfordhb/9780195368932.013.0007 | determinism |
| 2011 | Mary E. Papke | Naturalism and Commodity Culture | Oxford University Press eBooks | 10.1093/oxfordhb/9780195368932.013.0017 | consumption |
| 2020 | Jasmin Humburg | Naturalist Narratives of Poverty | J.B. Metzler eBooks | 10.1007/978-3-476-05660-3_4 | poverty/class |

### Realism (genre) (1)

| Year | Author(s) | Title | Venue | DOI | Note |
|---|---|---|---|---|---|
| 2019 | Gary Totten | Spaces of Consumption in American Literary Realism | Oxford University Press eBooks | 10.1093/oxfordhb/9780190642891.013.24 | consumption |

## 5. What this means for the manuscript

1. **The Sister Carrie gap is mainly an effect of the search.** The added sources retrieve about 18 probable eligible studies on *Sister Carrie* plus one comparative study, compared with one in the mapped evidence. Table 5, the evidence-map paragraph and the second Summary of Evidence gap would change. The manuscript already suspects this (Limitations, Conclusions); this check confirms it.
2. **Narrative time is treated more often than RQ3 reports.** At least six probable eligible studies analyse time directly: Drizou 2018, Stoehr 2015, Windon 2019, Kudish 2021, Huber 2023 (sleep and the social calendar in *The House of Mirth*), and Schmidt 2024 (depletion over time). Two dissertations in the "check" group (*Time material*, 2008; *Affective Time*, 2018) also do. "Only one mapped source treated narrative time explicitly" holds only for the original queries.
3. **Hospital Sketches and Alger gain studies across the gendered-labour and meritocratic-ascent models.** Examples are Choperena & Fairman 2017, *A Fellow Feeling for Lads* 2018, the *ESQ* 2004 article, Moon 1987, Hendler 1996 (*American Quarterly*) and the *American Literature* 2022 article on newsboys. The model balance in Table 5 would shift.
4. **Options:**
   - (a) Merge the supplementary search into the review. Report seven sources, add a second identification box to Fig. 1, re-screen, re-chart and redo Tables 4 and 5. This is the most defensible option, but it is a substantial revision.
   - (b) Keep the 17-study map. Report this search as a sensitivity check in Limitations, with the counts above.
   - Under either option, the abstract sentences "Sister Carrie had one text-specific study" and "Only one mapped source treated narrative time explicitly" need qualifying.

## 6. Files

- `protocol.yaml`: the supplementary protocol
- `imports/`: SciSpace export with its query log, and the citation-search list
- `data/records.json`, `data/search_log.json`, `data/duplicates.csv`: pipeline store, search log and duplicate pairs
- `screening/ta_R1.csv`: blank screening sheet for the reviewer
- `screening/ta_R1_prescreen_suggestions.csv`: suggested decision and reason for every record


## 7. Update: second round merged into the review (option 1)

After full-text-stage assessment, the second round adds **67 sources**, so the review now includes **84** (17 from the first round and 67 from the second).

| Second-round stage | n |
|---|---|
| Records identified | 1,514 |
| Duplicates removed | 183 |
| Records of studies already included in the first round, removed | 16 |
| Records screened | 1,315 |
| Excluded on title and abstract (includes the Kaplan 1988 monograph) | 1,227 |
| Full texts assessed | 88 |
| Excluded at full text (see Supplementary Table S3) | 21 |
| Included | 67 |

Changes from section 4:
- **Excluded at full text:** Strand 2008, Huber 2023 and Humburg 2020 (chapters of single-author monographs); the 2026 *World Literature Studies* article (in Chinese); An 2026 (in Korean); and three master's or undergraduate theses.
- **Added:** Cassell 1986, a review of Howard's book, included on the same grounds as Brennan 1987, plus 23 records from the check group.
- **Charting:** narrative time is coded "yes" only where a source analyses the arrangement of time. On that rule, 6 of the 84 sources treat it: Shaheen, Stoehr, Drizou, Windon, Fusco and Bald.

The charted data are in `charting/charted_sources.csv` (codes in `charting/coding.py`, references in `charting/refs.py`). The revised manuscript, Figure 1 and Supplementary Tables S2 and S3 are in `revision/` and are produced by `revision/revise_manuscript.py` and `revision/build_supplements.py`.

**Still to confirm on the full texts:** the second-round eligibility decisions were made from abstracts and publication metadata. Page ranges are incomplete for nine entries: Bäder, Dudley, Gerard, Gillan, Kim 2006, Leypoldt, Navarro, St. Jean and Von Rosk.

The revised manuscript marks new content in red: new or changed words in revised paragraphs and table cells (compared word by word with the original), Table 4, the new rows of Table 3, the 55 new references, and the asterisks added to 14 existing references. Deleted text is not shown.
A tracked-changes version against the original manuscript is in `revision/Manuscript_Anonymized_HSSC_tracked_changes.docx`. It is built with `python revision/revise_manuscript.py ORIGINAL.docx ENRICHED.json OUT.docx track`. Accepting all changes gives the revised text, and rejecting all gives the original.
