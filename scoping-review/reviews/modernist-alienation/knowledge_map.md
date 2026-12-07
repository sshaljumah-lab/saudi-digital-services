# Domain knowledge map: alienation in Eliot, Faulkner, and Hurston criticism

Working reference for the scoping review set out in [`protocol.yaml`](protocol.yaml). It
collects what the team needs to know about the field to run each PRISMA-ScR stage
consistently: what the key terms mean in different critical traditions, where each focal
text's criticism lives, which records look relevant but are not, and how to code what we
find. Each section names the PRISMA-ScR items it supports.

The map is a screening and charting aid. It does not decide eligibility and it does not
predict results. The counts in section 9 come from string matching on titles and abstracts
of the OpenAlex set (831 records after deduplication, searched 2026-11-23). They are not
screening decisions.

**Contents**

1. [The domain at a glance](#1-the-domain-at-a-glance)
2. [The concept: what "alienation" can mean](#2-the-concept-what-alienation-can-mean)
3. [The focal texts](#3-the-focal-texts)
4. [Theoretical frameworks](#4-theoretical-frameworks)
5. [Formal loci](#5-formal-loci)
6. [Running the review: stage by stage](#6-running-the-review-stage-by-stage)
   - [6.1 Protocol and registration (items 1–6)](#61-protocol-and-registration-items-16)
   - [6.2 Information sources and search (items 7–8)](#62-information-sources-and-search-items-78)
   - [6.3 Selection of sources (item 9)](#63-selection-of-sources-item-9)
   - [6.4 Data charting (items 10–11)](#64-data-charting-items-1011)
   - [6.5 Critical appraisal (items 12, 16)](#65-critical-appraisal-items-12-16)
   - [6.6 Synthesis of results (items 13, 17–18)](#66-synthesis-of-results-items-13-1718)
   - [6.7 Discussion and limitations (items 19–21)](#67-discussion-and-limitations-items-1921)
7. [Boundary cases: decision log](#7-boundary-cases-decision-log)
8. [Seed sources for citation searching](#8-seed-sources-for-citation-searching)
9. [Baseline profile of the OpenAlex set](#9-baseline-profile-of-the-openalex-set)
10. [Open questions for the team](#10-open-questions-for-the-team)
11. [References](#11-references)

---

## 1. The domain at a glance

```mermaid
flowchart LR
  subgraph C["Concept: alienation"]
    C1[Marxian / economic]
    C2["Sociological: Seeman's five senses"]
    C3[Existential / phenomenological]
    C4["Psychoanalytic: uncanny, melancholia"]
    C5["Racial: double consciousness"]
    C6[Gendered]
    C7[Linguistic / dialect]
    C8["Spatial: exile, region, home"]
    C9["Formalist 'estrangement' (ostranenie)<br/>FALSE FRIEND, see 2.2"]
  end
  subgraph T["Focal texts"]
    T1["The Waste Land (1922)"]
    T2["The Sound and the Fury (1929)"]
    T3["Their Eyes Were Watching God (1937)"]
  end
  subgraph F["Formal loci"]
    F1[Allusion / intertextuality]
    F2[Narrative voice]
    F3[Stream of consciousness]
    F4[Dialect / vernacular]
    F5[Fragmentation / structure]
    F6[Genre]
    F7[Reader effect]
  end
  subgraph K["Frameworks"]
    K1[Marxist]
    K2[Psychoanalytic]
    K3[Bakhtinian]
    K4[Feminist]
    K5[Black studies / critical race]
    K6[New historicist / cultural]
    K7[Existentialist]
    K8[Disability studies]
    K9[Ecocritical]
    K10[Formalist close reading]
  end
  C --> T
  T --> F
  K --> C
  T1 --- F1
  T1 --- F5
  T2 --- F3
  T2 --- F2
  T3 --- F4
  T3 --- F2
```

The review charts each included source along four axes, which map onto the charting form
in `protocol.yaml`:

| Axis | Charting field | Section |
|---|---|---|
| Which text(s) | `focal_texts`, `comparative_scope` | 3 |
| Which kind of alienation | `alienation_concept`, `definition_of_alienation` | 2 |
| Where in the form | `formal_locus` | 5 |
| Through which theory | `theoretical_framework`, `intersectional` | 4 |

The thin lines in the diagram are the pairings each subfield has traditionally favoured
(allusion and fragmentation for Eliot, interior monologue for Faulkner, voice and dialect for
Hurston). Whether criticism since 1990 keeps to those pairings is one of the things the
review tests; it is not an assumption to screen by.

---

## 2. The concept: what "alienation" can mean

Critics rarely define alienation, and when they do they draw on different traditions. The
charting field `definition_of_alienation` records the source's own wording; the field
`alienation_concept` records which family below it belongs to.

### 2.1 Families of meaning

| `alienation_concept` | Core idea | Typical cue words in criticism | Anchor works (theory) |
|---|---|---|---|
| `economic-marxian` | Separation of workers from product, activity, others and "species-being"; reification of social relations into things | commodity, reification, labour, capital, class consciousness, mass culture | Marx 1844; Lukács 1923; Lukács 1962 on modernism |
| `social-class` | Exclusion from a class, community or social order (not necessarily Marxian) | outsider, community, gossip, status, respectability | Seeman 1959 (isolation, normlessness) |
| `psychological` | Self-estrangement, splitting, loss of a coherent self | self, identity, fragmentation of the self, madness, neurosis | Seeman 1959 (self-estrangement); Jaeggi 2014 |
| `existential` | Estrangement from meaning, God or a world that does not answer | absurd, nothingness, despair, authenticity, time | Sartre 1939 on Faulkner; Camus |
| `racial` | Being seen through others' eyes; exclusion by the colour line | double consciousness, veil, colour line, Jim Crow, whiteness, passing | Du Bois 1903 |
| `gendered` | Woman as object of exchange, silenced or confined | voice, silence, marriage, body, patriarchy, desire | Johnson 1984; feminist readings of Caddy and Janie |
| `linguistic-dialect` | Estrangement in or from language: dialect as exclusion, loss of shared speech | dialect, vernacular, idiom, speakerly, heteroglossia, babel | Bakhtin 1981; Gates 1988; North 1994 |
| `cultural-aesthetic` | The modern artist's or intellectual's distance from mass society and tradition | tradition, impersonality, culture, mass society, elite | Eliot 1919; Williams 1989; Berman 1982 |
| `regional-spatial` | Exile, displacement, homelessness, the city, the South | exile, home, migration, the South, metropolis, landscape | Simmel 1903; Williams 1989 |
| `religious` | Separation from the sacred; spiritual drought | grace, sin, ritual, myth, redemption, Grail | Readings of *The Waste Land*'s Grail and Upanishad sources |
| `multiple` | Use only when a source gives two or more families equal analytical weight | | |

Seeman's five senses (powerlessness, meaninglessness, normlessness, isolation,
self-estrangement) are a useful check when a source uses "alienation" loosely: if the
reading fits one of them, code to the family it sits in above.

### 2.2 False friends

These are the term clashes most likely to cause errors at screening and charting.

| Term | Meaning that is **in scope** | Meaning that is **not** | How to handle |
|---|---|---|---|
| estrangement | Alienation (Entfremdung) of a character, group or speaker | Shklovsky's *ostranenie* ("making strange", defamiliarisation), a device of art | Formalist estrangement alone is **not** alienation. Include only if the source links the device to alienation (e.g. form estranges the reader to enact the characters' alienation). Code `formal_locus = reader-effect` |
| alienation effect | | Brecht's *Verfremdungseffekt*, a theatre technique | Same rule as above |
| isolation | Social or psychological isolation of a character or speaker | Laboratory or clinical "isolation", isolated variables | Clinical noise is already flagged by the absence of focal terms |
| displacement | Geographic or cultural displacement; exile | Freudian displacement (dream-work); displacement in physics | Freudian displacement is in scope only if tied to an alienation reading |
| exile | Literal or figurative exile | | Usually in scope if the focal text is discussed |
| Eliot | T. S. Eliot | George Eliot | Exclude George Eliot (`Wrong author / search noise`) |
| Quentin | Quentin Compson in *The Sound and the Fury* | Quentin in *Absalom, Absalom!*; Miss Quentin | Check which novel the reading is about |

---

## 3. The focal texts

For each text: where alienation has traditionally been read, which formal features carry
it, and which records look relevant but are not.

### 3.1 T. S. Eliot, *The Waste Land* (1922)

| | |
|---|---|
| **Alienation loci** | Speaker and city ("Unreal City"); failed sexual and marital relations (Part II, the typist); spiritual drought; the speaker's fragmented self; the poem's distance from its sources |
| **Formal features** | Allusion and quotation; multilingual collage; fragmentation; shifting, unstable voice; notes; the "mythical method" |
| **Critical traditions** | Formalist and New Critical (impersonality, tradition); biographical (marriage, breakdown, the Lausanne drafts); textual (the 1971 facsimile and drafts); postcolonial and race (Eliot's blackface and minstrel dialect, North 1994); gender and sexuality; religious (Grail, Upanishads) |
| **Pre-1990 touchstones** | Eliot 1919, 1923; Kenner 1959; Ellmann 1987 |
| **Post-1990 touchstones in the set** | North 1994; Rainey 2005 |
| **Noise to expect** | George Eliot; Eliot's other poems only (*Prufrock*, *Four Quartets*, *Ash-Wednesday*); Eliot's criticism only; Eliot as a reference point in studies of other poets; Korean and Japanese Eliot society journals (check article language, not venue) |
| **Exclude when** | The poem is cited in passing (title, epigraph, "April is the cruellest month") in a study of another work |

### 3.2 William Faulkner, *The Sound and the Fury* (1929)

| | |
|---|---|
| **Alienation loci** | Benjy's exclusion and cognitive difference; Quentin's estrangement from time, family and the South; Jason's resentment and isolation; Caddy's absence and silence; Dilsey and the Black household as observers outside the family's decline |
| **Formal features** | Four sections with three interior monologues; stream of consciousness; disrupted chronology; italics and time shifts; the 1945 appendix |
| **Critical traditions** | Existentialist and temporal (Sartre 1939); psychoanalytic (Irwin 1975; Bleikasten 1976); race and the South (Davis 1983); subjectivity (Weinstein 1992); feminist (Caddy); disability studies (Benjy); textual (the appendix, the colour-printed edition) |
| **Noise to expect** | Faulkner's other novels only (*Absalom, Absalom!*, *Light in August*, *As I Lay Dying*, *Go Down, Moses*); "Faulkner" as a reference point in Southern literature surveys; book reviews in *The Mississippi Quarterly* and *The Faulkner Journal* |
| **Exclude when** | The novel is one of many examples in a survey of Southern fiction without a sustained reading |

### 3.3 Zora Neale Hurston, *Their Eyes Were Watching God* (1937)

| | |
|---|---|
| **Alienation loci** | Janie's estrangement within marriages (Logan Killicks, Jody Starks); the porch community and gossip; colourism (Mrs Turner); the Everglades workers and the hurricane; the trial (Janie before a white court and a Black audience) |
| **Formal features** | Frame narrative (Janie to Pheoby); free indirect discourse that merges narrator and dialect; dialect and vernacular; "speakerly text" (Gates 1988); metaphor and the pear tree |
| **Critical traditions** | Contemporary reception (Wright 1937's attack); recovery (Walker 1975); Black feminist; vernacular and voice (Johnson 1984; Gates 1988); anthropology and the folk (Carby 1990); ecocritical (the hurricane); Bakhtinian |
| **Noise to expect** | Hurston's short stories only ("Sweat", "The Gilded Six-Bits"), *Mules and Men*, *Barracoon*, *Dust Tracks on a Road*; Hurston as anthropologist only; Harlem Renaissance surveys |
| **Exclude when** | The novel stands for "Harlem Renaissance women writers" in general with no reading of the text |

### 3.4 Comparative readings

Readings that put two or three focal texts together are the review's highest-value records
and probably its rarest (section 9). Known routes by which the texts meet in criticism:

- **Race and dialect across modernism:** North 1994 reads Eliot's (and Pound's) use of
  Black dialect alongside Harlem Renaissance writing, including Hurston.
- **The South:** Faulkner and Hurston as Southern modernists; disaster and environment
  (e.g. the 2015 "Slow Violence" chapter in the OpenAlex set).
- **Home and belonging:** studies of alienation and home across periods (e.g. *Fictions of
  Home*, 2018, in the set).
- **Modernism and the Harlem Renaissance:** Baker 1987 sets the terms of debate over whether
  Harlem writing is modernist at all, which shapes whether critics pair Hurston with Eliot
  or Faulkner.

Code these with `comparative_scope = focal-texts-compared` (two or three focal texts) or
`with-other-modernists` (one focal text plus other modernists).

---

## 4. Theoretical frameworks

Values for `theoretical_framework`. Code the framework the source **uses**, not one it
mentions. Where two frameworks are equally central, pick the one that defines alienation in
the source and note the other in `key_argument`.

| Value | Recognise it by | Often pairs with concept |
|---|---|---|
| `marxist` | Commodity, reification, class, capitalism, Adorno, Jameson, Lukács | `economic-marxian` |
| `psychoanalytic` | Freud, Lacan, Kristeva; melancholia, trauma, repression, the uncanny | `psychological` |
| `bakhtinian-dialogic` | Heteroglossia, dialogism, polyphony, carnival | `linguistic-dialect` |
| `feminist` | Gender, patriarchy, female voice, desire, the body | `gendered` |
| `black-studies-critical-race` | Du Bois, Gates, Morrison's *Playing in the Dark*, whiteness, the colour line | `racial` |
| `new-historicist-cultural` | Archives, periodicals, publishing history, contexts of production | `cultural-aesthetic`, `regional-spatial` |
| `reader-response` | Reader's experience, difficulty, reception | (any), `formal_locus = reader-effect` |
| `existentialist-phenomenological` | Sartre, Camus, Heidegger, Merleau-Ponty; time, being, absurdity | `existential` |
| `disability-studies` | Disability as social construction, normalcy, cognitive difference (Garland-Thomson 1997) | `psychological`, `social-class` |
| `ecocritical` | Environment, landscape, disaster, nonhuman | `regional-spatial` |
| `formalist-close-reading` | No named theory; argument rests on close reading of form | (any) |
| `other` | Anything else; write the name in `key_argument` (e.g. queer theory, translation studies, cognitive poetics) | |

**`intersectional` field.**
`yes`: the source analyses how two or more axes (race, gender, class, disability, region)
interact to produce the alienation it describes. `partial`: two or more axes are discussed
but separately. `no`: one axis, or none.

---

## 5. Formal loci

Values for `formal_locus`: the feature of the text in which the source locates alienation.

| Value | Covers | Most associated with |
|---|---|---|
| `allusion-intertextuality` | Quotation, allusion, sources, myth, the notes | *The Waste Land* |
| `narrative-voice` | Narrator, frame, free indirect discourse, point of view, multiple narrators | *Their Eyes*; *The Sound and the Fury* |
| `stream-of-consciousness` | Interior monologue, associative time shifts | *The Sound and the Fury* |
| `dialect-vernacular` | Dialect, idiom, speech, orthography | *Their Eyes*; Eliot's minstrel voices |
| `fragmentation-structure` | Collage, juxtaposition, section structure, disrupted chronology | *The Waste Land*; *The Sound and the Fury* |
| `genre` | Elegy, tragedy, romance, gothic, folk tale | All three |
| `reader-effect` | Difficulty, defamiliarisation, the reader's estrangement | All three |
| `none` | Alienation read as theme only, with no formal argument | |

The companion article argues that alienation is a formal principle in all three texts. The
share of sources coded `none` is therefore a direct test of how far that position is shared
in the criticism, and should be reported as such, whichever way it falls.

---

## 6. Running the review: stage by stage

### 6.1 Protocol and registration (items 1–6)

| PRISMA-ScR item | Domain knowledge needed | Where it is |
|---|---|---|
| 1 Title | Name the design ("a scoping review") and all three texts | `protocol.yaml: title` |
| 3 Rationale | Alienation is a contested keyword; the three subfields developed separately; no mapping exists that we know of (confirm with the review search in 6.2) | Section 2; `protocol.yaml: rationale` |
| 4 Objectives | Each objective must map to at least one charting field (table below) | Section 1 |
| 5 Protocol and registration | Register on OSF before screening; record deviations (Crossref already dropped) | `prisma-scr protocol` |
| 6 Eligibility | PCC; years 1990–2026 justified as the period after the recovery of Hurston and the rise of race-and-gender readings of all three authors | `protocol.yaml: pcc, eligibility` |

**Objective-to-field trace.** Every objective has a field; every field serves an
objective. Keep this table true if the form changes after piloting.

| Objective | Charting fields |
|---|---|
| Volume, chronology, venues | year, venue (from record), `source_type` |
| Conceptions of alienation | `alienation_concept`, `definition_of_alienation` |
| Formal features | `formal_locus` |
| Frameworks; comparative and intersectional readings | `theoretical_framework`, `comparative_scope`, `intersectional` |
| Gaps | `focal_texts` × other fields; `gaps_or_future_work_noted` |

**Check before registering:** search OSF Registries and the MLA International Bibliography
for an existing review or bibliographic essay on alienation in any of the three texts
(PROSPERO does not apply: there is no health outcome). Record the result in the protocol so the rationale's
claim is evidenced.

### 6.2 Information sources and search (items 7–8)

**Concept blocks.** A (alienation terms) AND B (focal texts and authors); full syntax per
database in [`search_strategies.md`](search_strategies.md).

| Block A term | Recall gain | Precision risk |
|---|---|---|
| alienat\* | Core | Low |
| estrang\* | High for Hurston and Faulkner | Formalist *ostranenie* (2.2) |
| isolat\* | High | Clinical and statistical noise |
| displac\* | Moderate | Freudian and physical senses |
| exclu\*, marginal\* | Moderate (race and gender readings) | Generic usage |
| exile\*, outsider\* | Moderate (Eliot as expatriate; Janie) | Biographical expatriation studies |
| deracinat\*, homeless\*, "not at home" | Low volume, high precision | |

**Databases and what each contributes.**

| Source | Why | Domain-specific caution |
|---|---|---|
| MLA International Bibliography | Core index for literary criticism; subject headings for authors and works | Author headings include life dates; check the thesaurus form |
| JSTOR | Back runs of the main journals | Full-text search by default: confine to title and abstract |
| Project MUSE | Current journals (*Modernism/modernity*, *Callaloo*, *The Mississippi Quarterly*) | Many items lack abstracts |
| Web of Science A&HCI | Citation links for forward searching | Thin pre-2000 abstracts |
| Scopus | Breadth, book chapters | Arts coverage uneven |
| ProQuest Dissertations | Dissertations (in the PCC) | Abstracts long and keyword-rich: expect high recall, low precision |
| OpenAlex (done) | Open index, run by the program | Abstract coverage thin for humanities; noise from management and medicine |

**Hand-searching list** (from `protocol.yaml: other_sources`), with what each covers:

| Venue | Focal text |
|---|---|
| *The Faulkner Journal*; *Faulkner Studies*; *The Mississippi Quarterly* (annual Faulkner issue) | *The Sound and the Fury* |
| *Time Present*; *The T. S. Eliot Studies Annual* | *The Waste Land* |
| *Zora Neale Hurston Forum*; *African American Review*; *Callaloo* | *Their Eyes* |
| *Modernism/modernity* | Comparative |
| *American Literary Scholarship* (annual chapters) | All three |

Venues that already appear often in the OpenAlex set (section 9) are a check that the
hand-search list is right: *Modernism/modernity*, *The Mississippi Quarterly*, *Modern
Fiction Studies*, *The Southern Literary Journal*, *The Faulkner Journal* and *Callaloo* all
appear. *Modern Fiction Studies*, *The Southern Literary Journal* and *Twentieth Century
Literature* are not on the hand-search list; the team should decide whether to add them.

### 6.3 Selection of sources (item 9)

Decision rules, in the order to apply them. The first rule that gives a decision ends the
check.

1. **Wrong author or noise?** George Eliot, non-literary "alienation" or "isolation" →
   exclude, `Wrong author / search noise`.
2. **Ineligible type?** Book review, encyclopedia entry, study guide, editorial, conference
   abstract → exclude, `Ineligible publication type`. A **review essay** that makes its own
   argument about a focal text is eligible; a review of one book is not.
3. **Out of range?** Before 1990 or not in English → exclude, `Outside date range or not in
   English`. Language is the language of the article, not of the journal.
4. **Focal text substantially discussed?** At least a sustained paragraph-level reading,
   not a citation or an epigraph. Other works by the same author only → exclude,
   `Focal text not substantially discussed`.
5. **Alienation an analytical concern?** The term or a cognate (2.1) recurs as part of the
   argument, not once in passing. Formalist "estrangement" alone does not count (2.2) →
   exclude, `Alienation not an analytical concern`.
6. **Duplicate publication?** An article later reprinted as a chapter: keep the first
   publication, exclude the other, `Duplicate publication`.

At title/abstract stage, choose **maybe** when rules 4 or 5 cannot be judged from the
abstract (common for books and chapters). Full text settles it.

**Pilot calibration.** The 50-record pilot is for testing these rules. After reconciling,
add every disagreement that came from the rules (not from a slip) to section 7, and amend
the rules here and in `protocol.yaml` before main screening. Report κ for the pilot and the
main stage separately.

### 6.4 Data charting (items 10–11)

1. Pilot the form on five sources, ideally one per focal text plus two comparative ones.
2. Both reviewers chart those five independently and compare field by field. Fix the
   codebook (sections 2, 4, 5) where they differ for a reason, not by error.
3. One reviewer charts the rest; the second verifies a random 20 %.
4. Record the source's own definition of alienation verbatim (with page) in
   `definition_of_alienation`. Write "none given" if the source never defines it. This is
   evidence, not a coding judgement, and the synthesis relies on it.

**Coding rules that come up repeatedly**

| Situation | Rule |
|---|---|
| Book with chapters on several texts | Chart the whole book once; `focal_texts` lists every focal text with a sustained reading |
| Two concepts equally central | `multiple`; name both in `key_argument` |
| Framework named but not used | Do not code it; code what the argument actually does |
| "Isolation" of a character with no wider claim | `psychological` (or `social-class` if the cause is communal exclusion) |
| Alienation located in the reader's experience | `formal_locus = reader-effect` |
| Dissertation later published as a book | Chart the book; note the dissertation in `key_argument` |

### 6.5 Critical appraisal (items 12, 16)

Not done, as `critical_appraisal: false` in the protocol. Report this under item 12 with the
reason: the review maps interpretive positions, and there is no accepted standard for
judging the quality of a literary-critical reading. Item 16 is then reported as not
applicable.

### 6.6 Synthesis of results (items 13, 17–18)

Descriptive counts plus qualitative content analysis of the text fields
(`definition_of_alienation`, `key_argument`, `gaps_or_future_work_noted`), using deductive
categories from sections 2, 4 and 5 and inductive categories for anything that does not
fit.

**Planned displays** (matching the results plan in [`README.md`](README.md)):

| Display | Rows × columns | Answers |
|---|---|---|
| Flow diagram | | Item 14 |
| Characteristics table | year band × source type × focal text | Volume and chronology |
| Concept matrix | `alienation_concept` × `focal_texts` | Which alienation in which text |
| Form matrix | `formal_locus` × `focal_texts` | Where in the form |
| Frameworks over time | `theoretical_framework` × decade (1990s, 2000s, 2010s, 2020s) | Shifts in method |
| Comparative and intersectional | `comparative_scope` and `intersectional` × `focal_texts` | Comparative work; how race, gender and class meet |
| Evidence map of gaps | Empty or thin cells of the two matrices | Gaps |

**Questions the data can answer** (to be reported whichever way they fall):

- Does each subfield keep to its traditional concept and form (section 1)? For example,
  are racial readings of alienation found only in Hurston criticism, or also in Eliot and
  Faulkner criticism after North 1994?
- How many sources read two or three focal texts together?
- How often is alienation located in form rather than theme (`formal_locus = none`)?
- Is disability-studies criticism of Benjy present, and from when?
- Do critics define the term, and from which tradition do the definitions come?

### 6.7 Discussion and limitations (items 19–21)

Domain points to weigh when interpreting results:

- **Indexing bias.** Humanities abstracts are short or absent, and older items in A&HCI and
  OpenAlex often have none. Books and chapters are under-indexed compared with articles.
  Report this as a limitation of the evidence, not just of the search.
- **The term itself.** A study can be about alienation without using the word (loneliness,
  silence, exile). The search uses cognates, but the review maps criticism that names the
  concept. Say so.
- **Canon effects.** *The Waste Land* has far more criticism than the two novels
  (section 9). Report proportions within each text as well as raw counts.
- **English only.** French criticism of Faulkner (from Sartre on) and Japanese and Korean
  Eliot and Faulkner scholarship are substantial. Their exclusion is a known limitation.
- **Interpretive charting.** Coding a reading's concept and framework is a judgement; report
  the verification rate and how disagreements were resolved.

---

## 7. Boundary cases: decision log

Add a row each time the team settles a case that the rules in 6.3 did not decide. The
first rows are cases already seen in the OpenAlex set or the pilot.

| Case | Decision | Reason | Date / who |
|---|---|---|---|
| Hurston's "Sweat" (short story), not *Their Eyes* | Exclude | Focal text not substantially discussed | Proposed (pilot) |
| "Defamiliarization of the reader in Faulkner's *Go Down, Moses*" (1990) | Exclude | Other work by the author; formalist sense of estrangement | Proposed |
| Eliot as a reference point in a study of another poet (e.g. Brodsky and Eliot) | Exclude unless *The Waste Land* gets a sustained reading tied to alienation | Rule 4 | Proposed |
| *The Dialect of Modernism* (North 1994) | Likely include at full text; check that alienation is an analytical concern | Comparative; race and dialect | Proposed |
| Survey chapter, "Introduction to Modern Literature" style | Exclude unless one focal text has a sustained reading | Rule 4 | Proposed |
| Book review of a monograph on a focal text | Exclude | Rule 2 | Proposed |
| Article in a Korean-language Eliot society journal | Decide on the article's language | Rule 3 | Proposed |
| | | | |

---

## 8. Seed sources for citation searching

These are widely cited touchstones. Those published before 1990 are outside the date range
and will not be charted, but searching who cites them (forward citation searching in Web of
Science, Scopus or Google Scholar) is an efficient way to find post-1990 criticism that the
database searches miss. Log the results with
`prisma-scr import FILE --source "Citation searching" --kind other`.

| Seed | Focal text | Why it is a good seed |
|---|---|---|
| Sartre 1939 | *The Sound and the Fury* | Founding existential and temporal reading |
| Irwin 1975 | *The Sound and the Fury* | Psychoanalytic reading of Quentin |
| Bleikasten 1976 | *The Sound and the Fury* | Standard monograph on the novel |
| Davis 1983 | *The Sound and the Fury* | Race and the Southern context |
| Weinstein 1992 | *The Sound and the Fury* | Subjectivity; in date range |
| Wright 1937; Walker 1975 | *Their Eyes* | Reception and recovery |
| Johnson 1984 | *Their Eyes* | Voice, metaphor and gender |
| Gates 1988 | *Their Eyes* | Free indirect discourse, the speakerly text |
| Carby 1990 | *Their Eyes* | The folk, anthropology and class; in date range |
| Kenner 1959; Ellmann 1987 | *The Waste Land* | Voice and impersonality |
| North 1994 | All three | Race and dialect across modernism; in date range |
| Rainey 2005 | *The Waste Land* | Composition and publication history; in date range |

Use forward citation searching for seeds, and backward searching (reference lists) for
every included source.

---

## 9. Baseline profile of the OpenAlex set

Title and abstract string matching on 831 deduplicated OpenAlex records (search of
2026-11-23). Useful for planning screening effort and for sanity-checking results later.
These are not eligibility decisions.

| Measure | Count |
|---|---|
| Records with an abstract | 801 of 832 |
| Mention author (Faulkner / Eliot / Hurston); "Eliot" includes George Eliot | 373 / 315 / 86 |
| Name the focal text or its characters (*Waste Land* / *Sound and the Fury* / *Their Eyes*) | 157 / 53 / 25 |
| … of which also use "alienat-" or "estrang-" | 107 / 30 / 17 |
| Name two or more focal texts | 0 |
| Name two or more of the three authors | 25 (mostly surveys, reviews and books on wider modernism) |
| Not in English | 58 |
| Typed as book review, editorial, conference abstract, letter, paratext | 47 |
| Look like management, marketing or clinical noise | about 140 |
| Records by decade (1990s / 2000s / 2010s / 2020s) | 92 / 151 / 319 / 270 |

Alienation-family terms across all records: alienat- 396, isolat- 265, displac- 141,
estrang- 97, exclu- 74, marginal- 54, exile 36, loneli- 24, outsider 20.

What this suggests for planning (to be confirmed by screening, not assumed):

- *The Waste Land* records outnumber records on the two novels combined, so the final set
  may be dominated by Eliot criticism. MLA IB and the hand-search of Faulkner and Hurston
  venues matter for balance.
- No record names two focal texts in its title or abstract. Comparative work, if it exists,
  is likely to be in books and chapters, so citation searching and full-text reading of
  monographs matter.
- Growth after 2010 partly reflects better OpenAlex coverage of recent items, not only
  more criticism. Do not read the decade counts as a trend in scholarship without the
  subscription databases.

To regenerate these numbers after new imports, re-run the profiling on `data/records.json`.

---

## 10. Open questions for the team

1. Add *Modern Fiction Studies*, *The Southern Literary Journal* and *Twentieth Century
   Literature* to the hand-search list?
2. Should Eliot's minstrel and dialect voices in *The Waste Land* drafts (the facsimile)
   count as the focal text? Proposed: yes, if the reading ties the drafts to the published
   poem.
3. Does the 1945 Compson appendix count as part of *The Sound and the Fury*? Proposed: yes.
4. Should `formal_locus` allow two values? At present it takes one; sources that locate
   alienation in both voice and structure are common.
5. Who is the subject librarian for the PRESS review of the MLA IB strategy, and by when?

---

## 11. References

Checked against OpenAlex on 2026-12-06 and against publisher and library records on
2026-12-07; results are in
[`reference_check.md`](reference_check.md).

**Methodology**

- Arksey H, O'Malley L. Scoping studies: towards a methodological framework. *Int J Soc Res
  Methodol.* 2005;8(1):19–32. doi:10.1080/1364557032000119616
- Hsieh H-F, Shannon SE. Three approaches to qualitative content analysis. *Qual Health Res.*
  2005;15(9):1277–1288. doi:10.1177/1049732305276687
- Levac D, Colquhoun H, O'Brien KK. Scoping studies: advancing the methodology. *Implement
  Sci.* 2010;5:69. doi:10.1186/1748-5908-5-69
- McGowan J, Sampson M, Salzwedel DM, et al. PRESS Peer Review of Electronic Search
  Strategies: 2015 guideline statement. *J Clin Epidemiol.* 2016;75:40–46.
  doi:10.1016/j.jclinepi.2016.01.021
- Peters MDJ, Marnie C, Tricco AC, et al. Updated methodological guidance for the conduct of
  scoping reviews. *JBI Evid Synth.* 2020;18(10):2119–2126. doi:10.11124/JBIES-20-00167
- Pollock D, Peters MDJ, Khalil H, et al. Recommendations for the extraction, analysis, and
  presentation of results in scoping reviews. *JBI Evid Synth.* 2023;21(3):520–532.
  doi:10.11124/JBIES-22-00123
- Tricco AC, Lillie E, Zarin W, et al. PRISMA Extension for Scoping Reviews (PRISMA-ScR):
  checklist and explanation. *Ann Intern Med.* 2018;169(7):467–473. doi:10.7326/M18-0850

**Theory of alienation and modernity**

- Bakhtin MM. *The Dialogic Imagination.* Austin: University of Texas Press; 1981.
- Berman M. *All That Is Solid Melts into Air: The Experience of Modernity.* New York: Simon
  & Schuster; 1982.
- Du Bois WEB. *The Souls of Black Folk.* Chicago: A. C. McClurg; 1903.
- Freud S. The "uncanny" (1919). In: Strachey J, ed. and trans. *The Standard Edition of the
  Complete Psychological Works of Sigmund Freud.* Vol. 17. London: Hogarth Press; 1955:217–256.
- Garland-Thomson R. *Extraordinary Bodies: Figuring Physical Disability in American Culture
  and Literature.* New York: Columbia University Press; 1997.
- Jaeggi R. *Alienation.* Neuhouser F, Smith AE, trans. New York: Columbia University Press;
  2014. doi:10.7312/jaeg15198
- Lukács G. Reification and the consciousness of the proletariat (1923). In: *History and Class
  Consciousness.* Livingstone R, trans. London: Merlin Press; Cambridge, MA: MIT Press;
  1971:83–222.
- Lukács G. The ideology of modernism. In: *The Meaning of Contemporary Realism.* London:
  Merlin; 1962.
- Marx K. *Economic and Philosophic Manuscripts of 1844.* Milligan M, trans. Moscow: Foreign
  Languages Publishing House; 1959. ("Estranged labour" is the key section.)
- Seeman M. On the meaning of alienation. *Am Sociol Rev.* 1959;24(6):783–791.
  doi:10.2307/2088565
- Shklovsky V. Art as technique (1917). In: Lemon LT, Reis MJ, eds. *Russian Formalist
  Criticism: Four Essays.* Lincoln: University of Nebraska Press; 1965.
- Simmel G. The metropolis and mental life (1903). In: Wolff KH, ed. and trans. *The Sociology
  of Georg Simmel.* New York: Free Press; 1950:409–424.
- Williams R. *The Politics of Modernism.* London: Verso; 1989.

**Criticism of the focal texts**

- Baker HA Jr. *Modernism and the Harlem Renaissance.* Chicago: University of Chicago Press;
  1987. doi:10.7208/chicago/9780226156293.001.0001
- Bleikasten A. *The Most Splendid Failure: Faulkner's The Sound and the Fury.* Bloomington:
  Indiana University Press; 1976.
- Carby HV. The politics of fiction, anthropology, and the folk: Zora Neale Hurston. In:
  Awkward M, ed. *New Essays on Their Eyes Were Watching God.* Cambridge: Cambridge
  University Press; 1990:71–94. doi:10.1017/CBO9780511570346
- Davis TM. *Faulkner's "Negro": Art and the Southern Context.* Baton Rouge: Louisiana State
  University Press; 1983.
- Eliot TS. Tradition and the individual talent. *The Egoist.* 1919.
- Eliot TS. *Ulysses*, order, and myth. *The Dial.* 1923;75 (November):480–483.
- Ellmann M. *The Poetics of Impersonality: T. S. Eliot and Ezra Pound.* Brighton:
  Harvester; 1987.
- Gates HL Jr. *The Signifying Monkey: A Theory of African-American Literary Criticism.* New
  York: Oxford University Press; 1988.
- Irwin JT. *Doubling and Incest / Repetition and Revenge: A Speculative Reading of
  Faulkner.* Baltimore: Johns Hopkins University Press; 1975.
- Johnson B. Metaphor, metonymy and voice in *Their Eyes Were Watching God*. In: Gates HL Jr,
  ed. *Black Literature and Literary Theory.* New York: Methuen; 1984.
- Kenner H. *The Invisible Poet: T. S. Eliot.* New York: McDowell, Obolensky; 1959.
- North M. *The Dialect of Modernism: Race, Language, and Twentieth-Century Literature.* New
  York: Oxford University Press; 1994. doi:10.1093/oso/9780195085167.001.0001
- Rainey L. *Revisiting The Waste Land.* New Haven: Yale University Press; 2005.
- Sartre J-P. À propos de *Le Bruit et la fureur*: la temporalité chez Faulkner. *La Nouvelle
  Revue Française.* 1939;52(309):1057–1061 (June) and 53(310):147–151 (July). Reprinted in
  *Situations I.* Paris: Gallimard; 1947.
- Walker A. In search of Zora Neale Hurston. *Ms.* March 1975:74–79, 85–89.
- Weinstein PM. *Faulkner's Subject: A Cosmos No One Owns.* Cambridge: Cambridge University
  Press; 1992.
- Wright R. Between laughter and tears. *New Masses.* 5 October 1937.
