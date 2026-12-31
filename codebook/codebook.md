# Codebook

Coding rules and field definitions for the catalogue of the systematic review
**"Modern Standard Arabic Datasets for Foundation Models: A Systematic Review across the Data Lifecycle"** (Sibaee, Akhras, Ammar, Alhabashi, Boulila, 2026).

Version of 31 December 2026. The catalogue holds **174 records**.

**Unit of analysis.** The unit is the **record**, that is, one row of the catalogue. The 174 records comprise 152 peer-reviewed publications, 19 preprint-only records, and 3 repository-only releases (pre-training corpora released without a paper, for which the dataset card serves as the full text). Five records bundle two closely related releases described in one paper (four names carry a slash, for example Arabic-ECQA / Arabic-OMCS, and one an ampersand, GATmath & GATLc). The fields were extracted from the full texts of the papers and then re-checked, field by field, against the papers and the authors' own data releases (repository, dataset card, or project page). The changes made to recorded values are listed, each with its basis, in the four logs of `logs/`: `change_log.json` (the record-level audit of November 2026) and `change_log_2026-12-13.json`, `change_log_2026-12-14.json`, and `change_log_2026-12-29.json` (December 2026). Each log uses the field names of its date. The records added or removed by screening are in the ledger (Section 6), not in the logs.

---

## 1. Eligibility as applied to the records

**IC2.** Modern Standard Arabic makes up more than 75 percent of the Arabic text of the dataset as released (for a multilingual resource, of its Arabic section). Text in other scripts or languages inside a row is outside the denominator. A mixed row is classified by its dominant Arabic variety; a short quotation (a verse, a hadith, a proverb, a dialect phrase inside standard prose) does not change the class of the row (mixed-row rule). Text written in the twentieth or twenty-first century in the standard register is MSA even when it is fully vocalised or in a scholarly or religious register (for example the Kuwaiti Fiqh Encyclopedia, modern fatwa prose, court judgments); Classical Arabic means pre-modern texts (the Quran, hadith, pre-modern poetry and prose) and quotations from them (modern-standard rule).

**Unit judged.** The unit is the dataset as released. A part released under its own language or variety code is a separate unit (unit rule): the Arabic section of a multilingual resource is judged alone, and a dialect part released under its own code does not enter the share.

**Other criteria.** IC1: the paper introduces a new Arabic dataset or a new annotation layer over Arabic text. IC3: the dataset belongs to at least one lifecycle role. IC4: published between 2020 and 2026 as a peer-reviewed article or a publicly accessible preprint (for pre-training corpora, a documented public data release is also accepted); the year and channel are those of the formal publication where there is one. Publication status is that of 8 December 2026: a record counts as formally published if its paper had appeared, or its acceptance at a conference had been announced, by that day; a paper that appeared later stays a preprint in this version. IC5: the paper reports enough information to identify the dataset and its role. IC6: the paper is written in English. EC1: papers that only evaluate models or only reuse existing datasets. EC2: shared-task overviews without a new dataset. EC3: non-Arabic resources and datasets limited to dialectal or Classical Arabic (at full text, judged on the content). EC4: duplicates. EC5: papers whose full text could not be assessed.

**Period binning.** All trends use one binning: 2020 to 2023, 2024, 2025, and 2026 (up to the search cutoff); shares carry 95 percent Wilson intervals in Figure 6.

**Evidence for IC2.** A record is included only when the share can be shown by at least one of four kinds of evidence, recorded per record in `msa_evidence_code`: `statement` (the authors name MSA for the data in the paper or their card); `counts` (the authors print counts by variety from which the share follows); `rule` (a documented source rule applies, see R4); `sample` (rows of the release, or of a public copy of it, were read and classified by variety; the file, the rows read and the counts are recorded). When none of the four can show the share, the record is excluded under IC2 (for example a list of names with no running text).

**Arabic section.** For multilingual resources, the Arabic section is the part labelled Modern Standard Arabic or coded arb; where no such part exists, it is the part labelled Arabic without a dialect name; parts labelled as dialects are excluded.

For multilingual resources, inclusion (IC2), the MSA evidence (`msa_evidence_code`), the three variety questions (`var3.q1` to `var3.q3`), size, and data splits describe the Arabic section, whereas the variety code (`variety`), access, licence, version, and release separation (`var3.release_separation`) describe the whole release.

Every record in the catalogue meets IC2 with recorded evidence; no record is retained on the ground that its share is unknown. The records that the screeners had labelled from their title and abstract as covering both MSA and dialects were read at full text in December 2026 and judged by the same rule; the ledger (`logs/ledger_records.csv`) gives the decision for each of them.

---

## 2. Fields of `data/catalogue.json` and `data/catalogue.csv`

Both files hold the same 174 records. The JSON holds every field below, with the nested objects (`xl`, `acc3`, `var3`, `size_rec`); the CSV is a summary with 21 columns: `ref`, `name`, `year`, `role`, `task`, `domain`, `constr`, `annot`, `variety`, `access`, `lic`, `split_kind`, `reasoning`, `msa_evidence_code`, `multilingual`, `q1`, `location_identified`, `access_conditions`, `observed_availability`, `size_value`, `size_unit`.

### 2.1 Identification

| Field | Values | Definition |
|---|---|---|
| `ref` | integer | Stable record identifier used across all files of this repository. Identifiers are not consecutive. |
| `name` | text | Dataset name as given by its paper or card; a descriptive name where the paper names no dataset. |
| `name_full` | text | Longer form of the name, where recorded. |
| `year` | 2020 to 2026 | Publication year under rule **R6**. |
| `published_version` | object | Venue, pages, DOI and BibTeX entry of the formal publication, where a preprint-linked record was later published. |
| `xl` | object | The cells of the record's row in the sheet `Working_Sheet` of `data/MSA_Survey_Workbook.xlsx` (Dataset Name, Kind, Category, Sub-category, Task, MSA Type, Domain, Size, Unit, Source, Human/Synthetic, Annotation, Data Collection, Availability, License, Year, Quality Control, Train/Dev/Test, Notes, `paper title`, `link`, `cite (bibtex)`). A date in square brackets in a cell is the date on which the cell was checked against its source. The keys `new link`, `Kind 2`, `year_pub`, and `cite (bibtex) 2` exist only for the records whose workbook row has these columns filled. These cells are the authors' extraction text; the coded fields below, not the cells, are what the scripts count. |
| `multilingual` | `yes`, `no` | Derived from `variety`: `yes` when the variety code starts with `ML`. |
| `arabic_section_name` | text | The name under which the release holds its Arabic section, where it is recorded (filled for 10 records). |
| `sources_read` | list | The sources read for the record (paper versions, cards, files), where they were listed (28 records). |

### 2.2 Coded fields

| Field | Values | Definition |
|---|---|---|
| `role` | `PT`, `IT`, `TS`, `EB`, or combinations joined by `/` (e.g. `TS/EB`) | Lifecycle role(s): pre-training corpus, instruction-tuning data, task-specific training data, evaluation benchmark. Rule **R2**. A multi-role record is counted under each of its roles. |
| `task` | `MT`, `QA`, `TC`, `SL`, `SUM`, `SEM`, `GP` | Task family under rule **R1**: machine translation; question answering; text classification; sequence labelling and information extraction; summarisation; semantic analysis; general-purpose. |
| `domain` | comma-separated list | `Gen` (general/multi-genre), `Web`, `News`, `Soc` (social media), `Lit` (literature/poetry), `Rel` (religious), `Edu` (educational/academic), `Sci` (scientific/technical), `Leg` (legal), `Bio` (biomedical), `Fin` (finance), `Cult` (culture), `Wiki` (Wikipedia/Wikidata), `Oth` (other). |
| `constr` | `Nat`, `Der`, `Tr`, `Syn`, `Mix` | Construction: natively collected Arabic text; derived from existing named datasets; translated or adapted into Arabic; synthetic or LLM-generated; a mix of methods. The code gives the main method by which the record was built. The reuse links (Section 3) record every named upstream dataset whose content enters the release, so a record with another construction code than `Der` can carry links (16 natively collected records do). |
| `annot` | `Man`, `Semi`, `Auto`, `LLM`, `None`, `NR` | Annotation method: manual; semi-automatic (automatic or LLM output corrected or verified by humans); automatic (metadata, structure, rules, or a model); LLM-produced labels or content without systematic human correction; no labels (rule **A1**); not reported. |
| `variety` | `MSA`, `MSA+V`, `MSA+L`, `CAL`, `CAL+L`, `Ar`, `Ar+L`, `ML (n)` | Variety code of the whole release, as stated by the authors: MSA named; MSA with other Arabic varieties; MSA with non-Arabic language(s); labelled Classical Arabic by its authors (with English: `CAL+L`); described only as "Arabic"; Arabic with one or two other languages; one language of a multilingual set of *n* languages. For corpora released per language-script pair (FineWeb-2, FinePDFs), *n* counts the language-script pairs that the source states. No record of this version carries `CAL` or `CAL+L`. |
| `msa_evidence_code` | `statement`, `counts`, `rule`, `sample`, joined by `+` | Kinds of evidence that MSA is above 75 percent of the Arabic text (IC2), assigned on the Arabic section. |
| `msa_evidence` | object | The evidence itself: the authors' statement and where it is, the source rule, counts by variety, and the sample (file, rows read, MSA, dialect and other counts, date), with the decision text. `independent_checks` lists the independent checks made on the evidence of the record, each with its date and outcome (the same text as the column `Independent checks` of the sheet `Evidence` in the workbook). |
| `msa_evidence_third_party_copy` | `yes`, `no` | `yes` when the sample was read from a public copy of the release rather than from the release itself (14 records); the copy is named in `msa_evidence.sample_file` and, for seven records, after the word `yes` in this field. For two of the 14 the sample comes from a related release: for BiMed1.3M, which is announced but not released, from a sibling release of the same pipeline, and for FigNews 2024 (Sina) from the shared-task release whose posts it annotates. |
| `reasoning` | `none`, or a flag value | Reasoning capability flag under rule **R3**: `mathematical`, `commonsense`, `legal/inheritance`, `interpretive/cultural`, `multi-step`, or `other: ...`. |
| `access` | `Repo`, `Proj`, `Paper`, `Claim`, `Restr`, `NR` | Summary stated-availability code: data repository; project or lab site; paper or publisher page only; stated as available without a location; restricted (registration, request, form, or gating); not reported. Reported next to the three access fields of `acc3`. No record of this version carries `Paper`. |
| `lic` | `Std`, `Std*`, `Vague`, `NR` | Licence class: standard licence (CC, MIT, Apache, ODC, CDLA, ...) stated in the paper (for card-only corpora, on the card); standard licence found only at the release that the paper or card points to; non-standard terms; not reported. Rule **R5**. |
| `split_kind` | `multi`, `single`, `cv`, `none` | Data splits under rule **S1**: two or more partitions; one named partition; cross-validation folds; none. |

### 2.3 Variety questions (`var3`)

Answered for the record and, for a multilingual resource, for its Arabic section.

| Field | Values | Definition |
|---|---|---|
| `q1` | `yes`, `partly`, `no` | Does the source (paper or authors' card) identify MSA in the released data? The term MSA, Modern Standard Arabic, or Standard Arabic used for the data themselves counts, including as an entry in a table of languages; `partly` when it is used for part of the data. A label assigned by an automatic language identifier does not count, and neither does an MSA statement about another resource. |
| `q1_where` | text | Where the evidence for `q1` is. |
| `q2` | `yes, stated`, `yes, evident`, `no, stated`, `not stated` | Are other varieties (dialects or Classical Arabic) present? `evident`: observed in the data or in a source list of the data (Ruling 1, Ruling 2). |
| `q2_varieties` | text | The other varieties and the evidence. |
| `q3` | `yes`, `no`, `not determined`, `not applicable` | Can users distinguish the varieties in the record (for a multilingual resource, in its Arabic section)? `not applicable` when no other variety is present. |
| `q3_how` | text | How the varieties can or cannot be told apart. |
| `evidence_is_about` | text | What the variety evidence describes: this dataset's released data, another resource, a label assigned automatically, the language in general, or none stored. |
| `release_separation` | `yes, labelled by the authors`, `yes, by automatic language identification`, `no`, `not applicable`, empty, or absent | Multilingual records only: whether the whole release keeps MSA and dialects in separate parts. For the other records the field is empty or absent; one record carries `not applicable`. |
| `release_separation_how` | text | The parts and the evidence. |

### 2.4 Access, licence and version (`acc3` and the observed fields)

| Field | Values | Definition |
|---|---|---|
| `acc3.location_identified` | `yes`, `no`, `not established` | Does the paper or the authors' card identify a location of the data (URL, DOI, named platform page, or words hyperlinked to the data, rule **L1**)? A restricted location counts as a location. A card counts where the paper points to it or where it stands in for the paper (rule **R5**). `not established` is kept for a record whose paper and release cannot be matched; no record of this version carries it. |
| `acc3.location_where` | text | The stated location and where it is stated. |
| `acc3.access_conditions` | `open`, `registration or form`, `gated (automatic)`, `on request`, `restricted licence only`, `not stated` | Access conditions as stated by the paper or card, or as observed at the location. Where the paper names no location, the conditions observed at a release that the reviewers found are recorded (13 records are `open` in this way; the release itself is not counted, R5), and `not stated` where no condition is stated or observed. A download that requires an account on the hosting platform counts as registration (R5). |
| `acc3.observed_availability` | `data files present`, `location reachable, no data files`, `location unreachable`, `not observed` | Availability of the data files observed at the check. |
| `acc3.observed_what`, `acc3.observed_date` | text, date | What was observed, and the date of the check (3, 22, or 24 November 2026, or 8 or 13 December 2026). |
| `acc3.persistent_identifier`, `acc3.pid_host` | text, list | Persistent identifier of the data release (DOI or equivalent) and its host. |
| `acc3.licence_stated_where`, `acc3.licence_text` | text | Where the licence is stated and its wording. Values of `licence_stated_where`: `paper`; `release named by the paper` (for the three card-only corpora with the remark that the card stands for the paper); `elsewhere only` (a licence at a release that neither the paper nor the card names; it is not counted, R5); `none`. Two records carry a longer text of the same meaning. The licence class that the scripts count is `lic`. |

**Version.** A version is identified when the paper or the release identifies a specific version, release, or edition (a version number, an edition year, or a dated release); subset, split, or sample descriptions do not count. The version codes are in `data/access_sup.json` (`VER_NUM` version number, `VER_YEAR` edition year or dated release, `VER_UPD` update statement only, `VER_NONE`).

### 2.5 Size (`size_rec`)

| Field | Definition |
|---|---|
| `value`, `unit` | The main size value and its unit as printed, under rules **SP1** to **SP6**; empty when only parts are printed and cannot be summed (SP2). |
| `unit_family` | `items`, `documents`, `pairs`, `instructions`, `volume` (tokens, words, characters), `storage` (bytes), `other`, `not stated`. Sizes are compared only within a lifecycle role and a unit family. No record of this version carries `storage` or `not stated`. |
| `scope` | `arabic` (Arabic section of a multilingual or bilingual resource), `single-language resource`, `total`, `arabic_and_total`. |
| `value_arabic`, `value_total` | Arabic-section value and whole-resource value. |
| `exact_or_rounded`, `derived`, `printed_total` | Whether the value is exact or rounded; derived (a sum of printed parts or a figure uniform by construction); whether a total is printed. |
| `reported`, `arabic_figure_stated` | Whether a size is reported, and whether an Arabic figure is stated: `n/a` for single-language resources; true or false; `release count` where the Arabic section was counted in the release (rule SP3); for a few records a short text that starts with `yes`, `no`, or `uniform by construction` and names the place. Only the value false fails indicator 1 of the completeness score. |
| `evidence_source`, `evidence_where` | Source of the value (`paper`, `release`, `paper_and_release` or `both` for the two together, `derived`; seven records carry one of these words followed by a remark) and the exact location. |
| `conflict`, `secondary_quantities` | Recorded conflicts between sources, and other printed quantities. |

### 2.6 Other text fields

`note`, `var_note`: free-text remarks with their dates.

---

## 3. Coding rules

**R1. Task families.** The task family describes what the dataset trains or tests, not the source text. Information extraction (relation, event, template filling) falls under sequence labelling (`SL`). Natural-language inference, semantic similarity, word-sense disambiguation, and poetry comprehension fall under semantic analysis (`SEM`). One primary family per dataset.

**R2. Role boundary.** A dataset is an evaluation benchmark (`EB`) when the paper's stated purpose is to evaluate existing models (test-only or held-out release, LLM benchmarking, or a leaderboard). It is task-specific (`TS`) when it provides training data for a defined task. Both roles are assigned, and counted, when both purposes are stated.

**R3. Reasoning flag.** Reasoning is not a task family but a capability flag, orthogonal to `task`, set only when the paper explicitly states that the dataset assesses or trains reasoning.

**R4. MSA evidence** (assigned on the Arabic section of a multilingual resource).
- `statement`: the paper or the authors' dataset card names MSA (or Standard Arabic) for the data. A per-language table in the authors' own paper or card that labels the Arabic section as Modern Standard Arabic counts; a label assigned by an automatic language identifier does not; an MSA statement that refers to another resource rather than to the dataset's own data does not; a statement that names MSA alongside dialects without shares, or that is contradicted by the authors' own card, does not establish the share, and the record is then decided on a sample.
- `counts`: the authors print counts by variety (or by source, where each source has a known variety) from which the MSA share follows.
- `rule`: MSA is not named, but a documented source rule applies (inference list): formal news, Wikipedia, official, legal, and academic documents, modern religious and scholarly text in the standard register, professional translation into Arabic, school curricula and textbooks, children's educational material, and writing produced under supervision (for example exam essays); and no dialectal content is reported.
- `sample`: rows of the release were read and each row classified as MSA, dialect, Classical Arabic, or other (mixed rows by their dominant variety); random or spread rows, at several offsets when a file is ordered by category; where the whole files could be measured, the share was computed from character counts instead of rows. Releases near the threshold were re-read by an independent reader, and so was the sample of 60 of the 65 records whose inclusion rests on a sample alone (of the other five, one was measured on its whole files, two were read blind from the paper and the card, and two received a full-record audit); a sample was also read, as a check, for 32 records with a statement or counts whose release could be opened.
A contemporary publication, modern poetry, or a modern book is not by itself proof of MSA. Where the kinds of evidence disagree, the record is decided on the evidence closest to the released data (a sample of the release over a statement about another resource).

**Rulings on the variety evidence** (applied to `msa_evidence_code` and `var3`):
- **Ruling 1.** Classical content implied by the stated time span of the sources (for example, poetry from its beginnings to the present day) is evident Classical content and counts as non-MSA in the share.
- **Ruling 2.** Dialect is `evident` only when it is observed in the data or in a source list of the data; search keywords that suggest dialect are an indication, not an observation.
- **Ruling 3.** Dialect words that appear as errors to be corrected inside otherwise standard text are not a second variety alongside MSA.
- **Ruling 4.** Writing produced by students under supervision (exam essays, course assignments with fixed prompts) is on the inference list of R4; informal student posts are not.
- **Ruling 5.** Text generated by a language model does not inherit the rule of its source: questions or clues generated from Wikipedia are not covered by the Wikipedia rule, so a generated part needs a statement, counts, or a sample.

**R5. Stated versus observed access; found by search.** The stated location is coded from the paper or the authors' card and counts even when the link is broken at the check; the access conditions at that location are recorded separately (`acc3.access_conditions`). A download that requires an account on the hosting platform counts as registration. A release found only by search, at a location that neither the paper nor the authors' card points to, is recorded as observed but is not counted, and neither is its licence or its version. `Std*` and the version codes follow what the release named by the paper or card carries. For the three card-only corpora, the card stands in for the paper, so a licence on the card is `Std`. The authors' card counts as a source of the location in two cases only: the paper points to it, or it stands in for the paper. A release on the authors' own account that the paper does not name is a release found by search, also when its card cites the paper: it is recorded as observed and not counted. This holds for every record, the three records that involve authors of the review (ADMD, Palm, and Pearl) included.

**L1. Hyperlinked words.** Words of the paper that are hyperlinked to the data (for example "available here") count as a stated location. The link must lead to the data; a footnote that points to a code repository without a link to the data does not count.

**R6. Year.** The year of the formal publication; for journal articles, the year of online publication; for papers available only as preprints, the year of the version at the recorded link; for the corpora released only in a data repository, the year of the documented public release.

**S1. Splits.** Data splits are coded from the paper first and, where the paper states none, from the release that the paper or card points to. A lone default training split is not counted as a partition.

**A1. Records without a label layer.** The annotation code describes the label layer created for the dataset. It is `None` when the release carries no labels beyond the text and its metadata, whatever the role of the record: unlabelled corpora, prompt-only sets, newly written text without labels, and metadata carried over from a source catalogue. Newly written text is recorded under construction, not annotation. For corpora, annotation is coded `Auto` when the release carries automatically produced per-document content or quality labels, and `None` when it carries only language identification, deduplication counts, or provenance.

**Agreement.** Inter-annotator agreement is counted only as agreement between annotators (another reliability statistic is recorded separately), and its share is also reported over the manually or semi-automatically annotated records, to which it applies.

**Size rules SP1 to SP6.**
- **SP1.** The main value is the figure that the paper (or the card, for card-only corpora) prints for the dataset as released, for the Arabic section where the resource is multilingual.
- **SP2.** If only parts are printed, a derived sum is used only when the parts are printed and disjoint; otherwise the main value is empty and the parts are kept in `secondary_quantities`.
- **SP3.** If the paper and card print no figure, a count of the release that the paper or card points to is used (flagged as a release count); copies found by search are not used (R5).
- **SP4.** Paper versus release: the paper figure leads and the release figure is recorded as a conflict; if the paper itself prints several figures for the same quantity and none is tied to the release, the stated release figure is the tie-break.
- **SP5.** The unit is the unit as printed; for pre-training corpora, tokens or words when printed for the scope, never converted; for annotation layers, the annotated units.
- **SP6.** An exact figure is preferred to a rounded one for the same quantity.

For a multilingual resource the size is that of its Arabic section: the figure printed for that section by the paper or card, the sum of printed parts or a figure uniform by construction (flagged derived), or, where the paper and card print none, a count in the release that the paper or card points to (flagged release count). No record leaves for lacking an Arabic figure.

**Provenance (reuse) links.** A reuse link (`provenance/reuse_edges.json`) is recorded only when the paper names a published dataset, corpus, treebank, or lexicon whose content (text, items, or labels) enters the released dataset. Reuse modes: `T` translation or adaptation into Arabic; `A` a new annotation layer on, or extension of, existing data; `F` filtering, sampling, or recombination. Resources used only in auxiliary roles (for example training an annotation tool or deduplication) and raw sources (Wikipedia dumps, Common Crawl, social platforms, books, exams) do not form links; where a multilingual dataset documents its sources per language, resources that contribute no Arabic content are recorded but not counted. Each link carries the reused resource, its stated version, the mode, and the place of the supporting passage. `version_stated` is true when the citing paper itself identifies a version of the reused resource: a version number, an edition (also an edition year in the name by which the paper cites the resource, as in QALB-2014), a dated or attributed release, or a versioned address; a version that appears only in the title of the cited reference, and a subset, split, variant, or sample description, do not count. `version_label` gives the stated version in a few words for the 23 links where it is stated. The passage is quoted (`quote`) for 180 of the 239 links; for the other 59 the link was confirmed against the full text or the dataset card and its place is recorded (`where`) without the wording. No link of this version is pending. A link is mapped to a catalogue record (`in_catalogue_upstream_ref`) when the paper names that record's resource and, where the record describes one release or edition, that release; otherwise the link is external and the record is listed as related (`related_catalogue_record`). For translation links, the source language is recorded with its evidence. A record with at least one verified reuse link is coded as drawing on existing datasets (`EXIST` in `origin_sup.json`) and as naming its source (`spec` in `sup_percode.json`).

Fields of `provenance/reuse_edges.json` (one object per link):

| Field | Content |
|---|---|
| `edge_id` | Identifier of the link. The prefix has no meaning for the analysis: `E` for most links, `N` for five links added or settled by a third check, `R` for four links of record 114. |
| `ref`, `dataset` | The catalogue record that reuses, and its name. |
| `upstream`, `canonical`, `resource_key` | The reused resource as the paper names it, its usual name, and the key under which links to the same resource are counted. Where papers cite one resource under different names, the links share the key and may differ in `canonical`. |
| `version`, `version_stated`, `version_label` | The reviewers' note on the version, whether the paper states one (rule above), and the stated version in a few words. |
| `mode` | `T`, `A`, or `F`. |
| `quote`, `where` | The supporting passage and its place in the paper or card. |
| `status`, `verification`, `pending` | How the link was confirmed (two checks; the re-checked extraction; extraction and independent audit; a third check on a disputed item), `verified` for every link, and `false` for every link. |
| `source_language`, `source_language_evidence`, `source_language_evidence_type` | For translation links: the language translated from and its evidence. |
| `in_catalogue_upstream_ref` | The catalogue record of the reused resource, when it is one (58 links). |
| `cited_release`, `release_match`, `related_catalogue_record`, `related_note`, `mapping_decision` | For a link whose resource is related to a catalogue record without being the same release: the release that the paper cites, how it differs, and the related record. |
| `caveat`, `flag` | Remarks on single links. |

`provenance/upstream_links.json` gives, per reused resource (`resource_key`, as in the links), the paper address and the data address found for it, with a note; 168 of the 193 resources have an entry. `provenance/reuse_status_by_record.json` says for each of the 174 records whether it carries verified reuse links.

**Publication channel** (`data/channel.json`). Main *ACL conferences: ACL, EMNLP, NAACL, EACL, AACL and COLING main conferences and Findings; Arabic-NLP venues: WANLP/ArabicNLP, OSACT, WACL, AbjadNLP and their shared tasks, wherever hosted; journals include TACL; further classes: LREC, ML/AI and IR conferences, other *ACL workshops, other conferences, preprint only, data repository only.

---

## 4. Completeness score

Nine indicators per record:
1. **Size reported**: the paper, the authors' card, or the release they point to gives the size of the dataset; for a multilingual resource the size must be that of its Arabic section (printed, summed from printed parts, or counted in the stated release). In the data: `size_rec.reported` is `yes` and `size_rec.arabic_figure_stated` is not `false`; a release that prints only a total for all languages (`size_rec.scope` = `total`) does not meet the indicator.
2. **Construction method reported**: `constr` is not `NR` (the indicator is met by every record of this version).
3. **Annotation method reported**: `annot` is not `NR`; does not apply to records without a label layer (`annot` = `None`, rule A1).
4. **Quality-control practice named**: the record is in at least one QC set (human validation, inter-annotator agreement, another reliability statistic, filtering or deduplication, automatic checks, annotation guidelines).
5. **Source identifies MSA (Q1)**: `var3.q1` is `yes` or `partly`.
6. **Source named concretely**: `spec` = `Named source` in `sup_percode.json`.
7. **Data location given**: `acc3.location_identified` = `yes`.
8. **Standard licence**: `LIC_STD` or `LIC_REPO`.
9. **Split information given**: `split_kind` is not `none`.

The completeness score of a record is the number of indicators met out of those that apply to it (nine, or eight for records without a label layer), reported both as a count and as a percentage; indicator shares are given over the records to which the indicator applies. The score per record is in the appendix table of per-record documentation codes and is recomputed by `scripts/completeness.py`.

---

## 5. Supplementary code sets in `data/`

- `qc_sup.json`: sets of `ref` values per quality-control practice: `HUM` human validation or review; `IAA` agreement statistic (the scripts count agreement between annotators only, see `scripts/msa_common.py`); `FILT` filtering or deduplication; `AUTO` automatic checks or model-based scoring; `GUID` annotation guidelines; `NONE` no QC practice described; `NR` is empty in this version. A record can appear in several sets.
- `access_sup.json`: sets of `ref` values for the summary access classes (`REPO`, `PROJ`, `PAPER`, `CLAIM`, `RESTR`, `ACC_NR`), the licence classes (`LIC_STD`, `LIC_REPO`, `LIC_VAGUE`, `LIC_NR`), and the version codes (`VER_NUM`, `VER_YEAR`, `VER_UPD`, `VER_NONE`).
- `origin_sup.json`: sets of `ref` values for the origin of the data (`EXIST` existing datasets, `WEB`, `WIKI`, `SOC` social media, `BOOK`, `INST` institutional or official sources, `WRIT` newly written text, `LLM` model-generated text, `NR`).
- `sup_percode.json`: per record, whether the source is named concretely (`spec`).
- `channel.json`: publication channel of each record.
- `keymap.json`: `ref` to BibTeX key.
- `paper_links.json`, `paper_venues.json`: paper links and venue labels used by `scripts/make_readme.py`.

---

## 6. Screening ledger (`logs/ledger_records.csv`)

One row per identified record (498 rows).

| Column | Content |
|---|---|
| `id` | Row identifier. The prefix gives the route: `R` the protocol searches (320 rows), `S` three records found by search in December 2026 for which a source type and a date were noted, `X` the search of the data repositories for pre-training corpora (6 rows), `U` and `N` citation searching (169 rows). |
| `route` | How the record was identified: the protocol searches, the search of the data repositories, or citation searching of the upstream resources named by the included datasets. |
| `query`, `search_date` | Filled for three rows only: the note `protocol keywords` (the terms of the protocol queries; for one row with the name of the dataset through which the paper was found) and the month or day of the search. For no record found by search does the ledger record which of the six protocol queries returned it. |
| `title` | Title of the record. |
| `stage` | `removed as duplicate`, `excluded at title and abstract`, `excluded at full text`, or `included`. |
| `criterion` | The criterion of the exclusion (every excluded row and every duplicate row carries one; included rows carry none). Two labels say how the criterion was assigned: `EC3 (Kind label Dialect; derived, decision not recorded)` (72 rows excluded at title and abstract: the screeners labelled the record as dialectal and did not write down a criterion, so EC3 was derived from that label) and `IC1 (attributed from extraction cells)` (5 rows excluded at full text: the criterion was attributed from the cells of the extraction sheet). |
| `evidence` | A short evidence note, filled for a few rows only; the evidence of every included record is in `data/catalogue.json` (`msa_evidence`). |
| `duplicate_of` | The row of which this row is a duplicate (the same paper identified twice, or two rows grouped as one paper). |
| `catalogue_ref` | The record number (`ref`) under which the row was extracted: the catalogue record of every included row; 19 rows excluded at full text keep the number under which they were extracted. |
| `reading` | A note of the reading on which the decision rests, where one was recorded. |

**Counting rule of the PRISMA flow** (`scripts/prisma_counts.py`). Rows linked through `duplicate_of` belong to one paper. The number of duplicates is the number of rows minus the number of papers (498 rows, 450 papers, 48 duplicates), whatever the stage written in the duplicate rows. A paper is counted once, at the furthest stage reached by any of its rows (excluded at title and abstract, then excluded at full text, then included), so the stage counts of the rows differ from the counts of the flow: the rows give 193, 95 and 177, the papers 183, 93 and 174.
