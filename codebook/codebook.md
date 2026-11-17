# Codebook

Coding rules and field definitions for the catalogue of the systematic review
**"Modern Standard Arabic Datasets in the Foundation-Model Era: A Systematic Review across the Data Lifecycle"** (Sibaee, Akhras, Ammar, Boulila, 2026).

The unit of analysis is the **paper** (one row per included paper, 135 rows). The fields were extracted from the full texts of the papers. A record-level audit then re-checked the coded fields against the papers and the authors' own data releases (repository, dataset card, or project page); every change was confirmed by a second, independent check, with a third check on disputed items, and is recorded in `logs/change_log.json` with its supporting evidence.

---

## 1. Fields of `data/catalogue.csv` / `data/catalogue.json`

Both files hold the same 135 records; the CSV is for reading, the JSON is read by the scripts.

| Field | Values | Definition |
|---|---|---|
| `ref` | integer | Stable record identifier used across all files in this repository. |
| `name` | text | Dataset name as given by its paper or card. |
| `year` | 2020-2026 | Publication year under rule **R6** below. |
| `role` | `PT`, `IT`, `TS`, `EB`, or combinations joined by `/` (e.g. `TS/EB`) | Lifecycle role(s): pre-training corpus, instruction-tuning data, task-specific training data, evaluation benchmark. Assigned under rule **R2**. Multi-role datasets are counted under each role in all statistics. |
| `task` | `MT`, `QA`, `TC`, `SL`, `SUM`, `SEM`, `GP` | Task family under rule **R1**: machine translation; question answering; text classification; sequence labelling and information extraction; summarization; semantic analysis; general-purpose. |
| `domain` | comma-separated list | Text domain(s): `Gen` (general/multi-genre), `Web`, `News`, `Soc` (social media), `Lit` (literature/poetry), `Rel` (religious), `Edu` (educational/academic), `Sci` (scientific/technical), `Leg` (legal), `Bio` (biomedical), `Fin` (finance), `Cult` (culture), `Wiki` (Wikipedia/Wikidata), `Oth` (other). Coded from the paper and the data release; a paper can belong to several domains. |
| `constr` | `Nat`, `Der`, `Tr`, `Syn`, `Mix` | Construction method: natively collected Arabic text; derived from existing resources; translated or adapted into Arabic; synthetic / LLM-generated; a mix of methods. |
| `annot` | `Man`, `Semi`, `Auto`, `LLM`, `None` | Annotation method: manual; semi-automatic (automatic or LLM output corrected/verified by humans); fully automatic (metadata, structure, rules, or a model); LLM-produced labels or content without systematic human correction; no labels. |
| `variety` | `MSA`, `MSA+V`, `MSA+L`, `CAL`, `CAL+L`, `Ar`, `Ar+L`, `ML (n)` | Language variety **as stated by the authors**: MSA named; MSA with other Arabic varieties; MSA with non-Arabic language(s); labelled Classical Arabic by its authors (with English: `CAL+L`); described only as "Arabic"; Arabic with one or two other languages; one language of a multilingual set of *n* languages. |
| `msa_tier` | `Verified`, `Inferred`, `Mixed`, `Verified-Classical`, `Uncertain` | MSA evidence tier under rule **R4**. |
| `msa_tier_note` | text | The evidence note behind the tier assignment. |
| `reasoning` | `none`, or a flag value | Reasoning **capability flag** under rule **R3**: `mathematical`, `commonsense`, `legal/inheritance`, `interpretive/cultural`, `multi-step`, or `other: ...`. Set only when the paper explicitly states that the dataset assesses or trains reasoning. |
| `access` | `Repo`, `Proj`, `Paper`, `Claim`, `Restr`, `NR` | Stated availability class: data repository (GitHub, Hugging Face, Zenodo, Mendeley, etc.); project or lab site; paper/publisher page only; stated as available without a location; restricted (registration, request, or gating); not reported. A stated repository or site counts as a location even when the link is broken at the check; releases that require a request, form, registration, or approval are coded `Restr` and are not counted as a stated location (rule **R5**). |
| `lic` | `Std`, `Std*`, `Vague`, `NR` | Licence class: standard licence (CC, MIT, Apache, ...) stated in the paper; standard licence found only at the release stated by the paper or card; non-standard terms ("research use only", custom agreements); not reported anywhere. |
| `split_kind` | `multi`, `single`, `cv`, `none` | Data-split information: two or more partitions; a single named partition (usually a test set); cross-validation folds; none. |
| `size`, `unit` | text | Size of the dataset and its unit as reported by the paper or the release (free text, not normalised). |
| `access_stated` | text | The location stated by the paper or card (URL and where it is stated). |
| `access_observed` | text | Access status actually observed at that release on the check date (open / gated / broken / notes). |
| `lic_observed` | text | Licence actually observed at the release on the check date. |
| `ver_observed` | text | Version information actually observed at the release on the check date. |
| `access_checked` | date | Date of the access check (2026-11-03 for the systematic pass). |
| `bibkey` | text | BibTeX key of the paper in the manuscript's bibliography. |
| `link` | URL | Link to the paper (the published version where one exists). |
| `note` | text | Free-text remarks. |

## 2. Coding rules

**R1 - Task families.** The task family describes what the dataset trains or tests, not the source text. Information extraction (relation, event, template filling) falls under sequence labelling (`SL`). Natural-language inference, semantic similarity, word-sense disambiguation, and poetry comprehension fall under semantic analysis (`SEM`). One primary family per dataset.

**R2 - Role boundary.** A dataset is an **evaluation benchmark** (`EB`) when the paper's stated purpose is to evaluate existing models (test-only or held-out release, LLM benchmarking, or a leaderboard). It is **task-specific** (`TS`) when it provides training data for a defined task. Both roles are assigned, and counted, when both purposes are stated; a supporting passage was recorded for each assignment.

**R3 - Reasoning flag.** Reasoning is not a task family but a capability flag, orthogonal to `task`, set only when the source explicitly states that the dataset assesses or trains reasoning.

**R4 - MSA evidence tier.**
- `Verified`: the paper or the authors' dataset card names MSA for the data. A per-language table in the authors' own card that labels the Arabic portion as Modern Standard Arabic counts; a label assigned by an automatic language identifier does not; an MSA statement that refers to another resource rather than to the dataset's own data does not.
- `Inferred`: MSA is not named, but a documented rule applies: the source is formal news, Wikipedia, official or academic documents, official religious text in standard Arabic, or professional translation into Arabic, and no dialectal content is reported.
- `Mixed`: dialects or Classical Arabic are stated or evident alongside MSA.
- `Verified-Classical`: the authors label the data Classical Arabic (one record, CASAD, whose sources are modern).
- `Uncertain`: no evidence either way. **A contemporary publication, modern poetry, or a modern book is not by itself proof of MSA.** Uncertain records stay in the catalogue, flagged; the paper reports a sensitivity analysis on the Verified + Inferred subset.

**R5 - Stated vs. observed access.** The stated location (`access`) is coded from the paper or card and counts even when the link is broken at the check; a release that requires a request, form, registration, or approval is coded as restricted. Separately, the URL, the observed access status, licence, and version were recorded at the release with the check date (`*_observed`, `access_checked`). `Std*` and version codes follow what the release **stated by the paper or card** carries; a licence or version found only on a copy that the paper does not point to is not counted.

**R6 - Year.** The year of the formal publication; for journal articles, the year of online publication; for papers available only as preprints, the year of the version at the recorded link; for the corpora released only in a data repository, the year of the documented public release.

**Provenance (reuse) links.** A reuse link (`provenance/reuse_edges.json`) is recorded only when the paper names a published dataset, corpus, treebank, or lexicon whose **content** (text, items, or labels) enters the released dataset. Reuse modes: `T` translation or adaptation into Arabic; `A` a new annotation layer on or extension of existing data; `F` filtering, sampling, or recombination. Resources used only in auxiliary roles (e.g., training an annotation tool, deduplication) and raw sources (Wikipedia dumps, Common Crawl, social platforms, books, exams) do not form links; where a multilingual dataset documents its sources per language, resources contributing no Arabic content are recorded but not counted. Each edge carries the reused resource, its stated version (`version_stated` is true only for a numbered version, release, or edition; subset, split, or sample descriptions do not count), the mode, and a supporting passage (one edge is kept from the first extraction without a passage). The origin and source codes are aligned with this network: a paper with at least one verified reuse link is coded as drawing on existing datasets (`EXIST` in `origin_sup.json`) and as naming its source (`spec` in `sup_percode.json`).

## 3. Supplementary code sets

**Quality control (`data/qc_sup.json`).**

Sets of `ref` values per practice, as described by the papers: `HUM` human validation or review; `IAA` inter-annotator agreement or another consistency statistic; `FILT` filtering or deduplication; `AUTO` automatic checks or model-based scoring; `GUID` annotation guidelines; `NONE` no QC practice described. A paper can appear in several sets.

## 4. Completeness score

Nine binary indicators per paper: size reported; construction method reported; annotation method reported; a QC practice named; MSA named explicitly; source named concretely; data location given; standard licence (paper or repository); split information given. The score (0-9) per record is in the paper's appendix Table B.17 and is recomputed by `scripts/completeness.py`.

## 5. Other files in `data/`

- `access_sup.json`: sets of `ref` values for the access classes (`REPO`, `PROJ`, `PAPER`, `CLAIM`, `RESTR`, `ACC_NR`), the licence classes (`LIC_STD` stated in the paper, `LIC_REPO` only at the stated release, `LIC_VAGUE`, `LIC_NR`), and the version codes (`VER_NUM` numbered version, `VER_YEAR` dated edition, `VER_UPD` continuously updated, `VER_NONE`). A data location means `REPO` or `PROJ`; a standard licence means `LIC_STD` or `LIC_REPO`; a version identifier means `VER_NUM` or `VER_YEAR`.
- `origin_sup.json`: sets of `ref` values for the origin of the data and how specifically it is stated (RQ4, point 1).
- `sup_percode.json`: per record, whether a size is reported (`size`) and whether the source is named concretely (`spec`).
- `msa_tier_evidence.json`: per record, the final tier with the quoted passage and location recorded by the first check (`first_check`) and by the independent second check (`second_check`). Where the two checks disagreed, the final tier follows the documented decision in `logs/change_log.json`.
- `channel.json`: publication channel of each paper.
- `keymap.json`: `ref` to BibTeX key.
