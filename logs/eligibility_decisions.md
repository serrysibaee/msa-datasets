# Eligibility decisions documented during the review

This file gives the PRISMA totals of Fig. 2 of the paper, a breakdown of the same flow by the route through which each record was identified, and lists, with the criterion applied, the full-text exclusions among the records of the original search and the eligibility decisions that were re-assessed or added after the first full-text reading. The stage and criterion of every identified record are given in `prisma_single_flow_records.csv` (one row per record, 494 rows) and `prisma_single_flow.csv` (one row per paper, 446 rows). The criteria (IC1 to IC6, EC1 to EC5) are defined in the paper. The wording of IC2 is: "The dataset is in MSA, or MSA is its main content (for a multilingual resource, of its Arabic section)." For multilingual resources, the Arabic section is the part labelled Modern Standard Arabic or coded arb; where no such part exists, it is the part labelled Arabic without a dialect name; parts labelled as dialects are excluded.

## PRISMA 2020 totals (Fig. 2)

Every identified record is listed once; records that are the same paper are removed as duplicates before screening, and each paper is counted once, at the furthest stage it reached.

| PRISMA item | n |
|---|---|
| Records identified from databases and proceedings | 310 |
| Records identified from other methods (repositories, citation tracking, and expert recommendation of the original search; extended backward and forward searches around the pre-training corpora; citation searching of the upstream resources named by the included datasets) | 184 |
| Duplicates removed | 48 |
| Records screened | 446 |
| Records excluded on title and abstract (EC3: 130; IC2: 61; IC4: 44; EC1: 2; IC1: 1; no criterion recorded: 6) | 244 |
| Reports sought for retrieval | 202 |
| Reports not retrieved (EC5) | 1 |
| Reports assessed for eligibility (full text) | 201 |
| Reports excluded (EC3: 6; IC2: 6; IC4: 4; other criteria: 15, namely IC1: 8, IC3: 2, EC1: 1, IC5: 1, no reason recorded: 3) | 31 |
| Studies included | 170 |

Of the 130 EC3 exclusions on title and abstract, 70 are records of the original search labelled Dialect by the screeners (the criterion is derived from that label; no decision column was kept) and 60 are records of the citation searching. Of the eight IC1 exclusions at full text, five are attributed from the extraction cells of the original search, which describe a model, a method, or a framework.

The 48 duplicates are 33 repeated records of the original search (same title, same link, or a title variant), 7 records of the citation searching that are papers already among the records of the original search (AraFacts, Aya Collection = Aya Dataset, CIDAR, HPLT v2, Habibi, OSIAN, Palm), and 8 records of the citation searching that repeat the paper of another candidate (four further entries of the 2015 multi-domain sentiment resources of ElSahar and El-Beltagy, iCliniq-10k with HealthCareMagic-100k, MBPP+ with HumanEval+, Curras with Baladi, and SREDFM with RED-FM). The records of the extended searches overlap with no other record.

## Breakdown by route (log)

The route is that of the record through which each paper reached its furthest stage. The split of the 320 records of the original search into the 310 from databases and proceedings and 10 from other routes is not recorded record by record.

| Route | Records identified | Duplicate records | Excluded on title and abstract | Reports sought | Not retrieved | Excluded at full text | Included |
|---|---|---|---|---|---|---|---|
| Original search (databases, proceedings, repositories, citation tracking, expert recommendation) | 320 | 33 | 137 | 145 | 0 | 15 (EC3: 4; IC4: 1; IC2: 2; other criteria: 8) | 130 |
| Extended backward and forward searches around the pre-training corpora (November 2026) | 6 | 0 | 0 | 6 | 0 | 0 | 6 |
| Citation searching of upstream resources (November 2026) | 168 | 15 | 107 (EC3: 60; IC4: 44; EC1: 2; IC1: 1) | 51 | 1 (EC5) | 16 (IC2: 4; IC1: 3; IC4: 3; IC3: 2; EC3: 2; EC1: 1; IC5: 1) | 34 |
| Total | 494 | 48 | 244 | 202 | 1 | 31 | 170 |

The 51 reports reached by citation searching include five papers excluded on title and abstract in the original search: CIDAR, Palm, HPLT v2, and AraFacts (included) and Habibi (excluded, IC2); each is counted once. Counted per candidate, before duplicates across routes were removed, the citation searching gave 115 exclusions at screening, 53 reports sought, 1 not retrieved, 52 assessed, 18 excluded (including EC4: 2, Aya Collection and SREDFM, which are duplicates in the flow above), and 34 included.

## IC2 at title-and-abstract screening: records that mix MSA and dialects

Records that the screeners labelled from their title and abstract as covering both MSA and dialects were excluded under IC2 at the title-and-abstract step, on the basis of the title and abstract and without a full-text assessment. Of the 64 records of the original search labelled in this way, 61 are among the 244 title-and-abstract exclusions; the other three (CIDAR, Palm, and HPLT v2) were also identified by citation searching, assessed in full text, and included. Mixed-variety resources whose main content is MSA may therefore be under-represented; the paper states this as a limitation.

## Excluded under IC2 after full-text assessment (November 2026)

| Resource | Route | Decision | Reason |
|---|---|---|---|
| Sadeed | Original search | Excluded, IC2 | MSA is not the main content of the data. |
| ArMIS | Original search | Excluded, IC2 | MSA is not the main content of the data. |
| AraBench | Citation searching | Excluded, IC2 | MSA is not the main content of the data. |
| Habibi | Citation searching | Excluded, IC2 | MSA is not the main content of the data. |

A record leaves under IC2 only when the paper, the card, or the data show that MSA is not its main content; a record whose paper describes its data only as "Arabic" and gives no such evidence is retained with the MSA evidence tier `Uncertain`.

## Report not retrieved

| Resource | Decision | Reason |
|---|---|---|
| AQAD | Excluded, EC5 | Report not retrieved (202 reports sought, 1 not retrieved; the report was sought through citation searching). The record would be re-assessed if the full text is obtained. |

## Excluded at the full-text stage (original search, 15 records)

The 15 full-text exclusions among the records of the original search are listed below, each with its criterion and the basis for it. Ten papers were rejected at the first full-text reading; one of them, PolyNews, was re-admitted later (see "Re-assessed and included"), so nine of the 15 exclusions date from that reading. The other six were made later: the three EC3 exclusions with a recorded reason and the IC4 exclusion during the re-checks, and the two IC2 exclusions in November 2026.

The screening records of the first full-text reading hold no decision column. The nine papers rejected at that reading are identified by comparing the extraction sheets: each has a row in the sheet of records carried to full-text extraction and no row in the next sheet. Their criterion is taken from what the records hold: a reason written in the extraction notes (two records), or the record type or variety entered in the extraction cells (four records). For three papers the records hold no reason, and none is given here.

| # | Resource (paper title) | Year | Criterion | When | Basis |
|---|---|---|---|---|---|
| 1 | Challenging the Transformer-based models with a Classical Arabic dataset: Quran and Hadith (LREC 2022) | 2022 | EC3: the data consist of Classical Arabic text only (Quran and Hadith pairs). | Re-checks | Reason recorded with the decision. |
| 2 | ATHAR: A High-Quality and Diverse Dataset for Classical Arabic to English Translation (arXiv 2407.19835) | 2024 | EC3: the data consist of Classical Arabic sources from the 8th to the 14th century. | Re-checks | Reason recorded with the decision. |
| 3 | Leveraging large language models for detecting and preserving emotions in Quran translations (Quran Emotions Dataset) | 2025 | EC3: the data consist of Quran verses with English translations. | Re-checks | Reason recorded with the decision. |
| 4 | OSIAN: Open Source International Arabic News Corpus | 2019 | IC4: published before the review window (2020 to 2026). | Re-checks | Reason recorded with the decision. |
| 5 | Sadeed: Advancing Arabic Diacritization Through Small Language Model | 2025 | IC2: MSA is not the main content of the data. | November 2026 | Reason recorded with the decision (see "Excluded under IC2 after full-text assessment"). |
| 6 | ArMIS: The Arabic Misogyny and Sexism Corpus with Annotator Subjective Disagreements | 2022 | IC2: MSA is not the main content of the data. | November 2026 | Reason recorded with the decision (see "Excluded under IC2 after full-text assessment"). |
| 7 | Quran-Ayah-Corpus: A Multi-Reciter Arabic Quranic Speech Dataset | 2025/2026 (as recorded) | EC3 (Classical Arabic only). | First full-text reading | Attributed from the variety cell of the extraction record ("Classical Arabic"); no reason was written with the decision. |
| 8 | Déjà Vu: Multilingual LLM Evaluation through the Lens of Machine Translation Evaluation | 2025 | IC1 (no new dataset). | First full-text reading | Attributed from the extraction note ("Framework and checklist for mLLM evaluation; not a dataset"). |
| 9 | Making, not Taking, the Best of N | 2025 | IC1 (no new dataset). | First full-text reading | Attributed from the extraction note ("Method paper, not a dataset"). |
| 10 | SIDON: Fast and Robust Open-Source Multilingual Speech Restoration for Large-Scale Dataset Cleansing | 2025 | IC1 (no new dataset). | First full-text reading | Attributed from the record type entered in the extraction cells ("Model"); no reason was written with the decision. |
| 11 | Judging Quality Across Languages: A Multilingual Approach to Pretraining Data Filtering with Language Models | 2025 | IC1 (no new dataset). | First full-text reading | Attributed from the record type entered in the extraction cells ("Method"); no reason was written with the decision. |
| 12 | X-ALMA: Plug & Play Modules and Adaptive Rejection for Quality Translation at Scale | 2025 | IC1 (no new dataset). | First full-text reading | Attributed from the record type entered in the extraction cells ("Model"); no reason was written with the decision. |
| 13 | Sentimental Analysis of Arabic Tweets related to COVID-19 using AraBERT model | 2023 | Not recorded. | First full-text reading | No reason recorded. |
| 14 | A Topic-Aligned Multilingual Corpus of Wikipedia Articles for Studying Information Asymmetry in Low Resource Languages | 2020 | Not recorded. | First full-text reading | No reason recorded. |
| 15 | An Exploration of Knowledge Editing for Arabic | 2025 | Not recorded. | First full-text reading | No reason recorded (the extraction cells of this row describe a different paper). |

Counts by criterion, as in Fig. 2 of the paper: EC3: 4 (rows 1 to 3 and 7); IC4: 1 (row 4); IC2: 2 (rows 5 and 6); other criteria: 8 (rows 8 to 15), of which five are attributed to IC1 (rows 8 to 12) and three have no recorded reason (rows 13 to 15).

EC3 is applied to the content of the data, not to the authors' label: a dataset is excluded only when all of its text is Classical Arabic. Three further datasets first recorded as Classical Arabic only were retained because their data are not limited to Classical text; their variety labels were corrected and their MSA status is recorded under the evidence-tier rule (codebook, rule R4).

## Re-assessed and included

| Resource | Decision | Reason |
|---|---|---|
| WojoodRelations | Included | Set aside before extraction; its full text was then extracted and it meets all inclusion criteria. |
| PolyNews | Included | Rejected at the first full-text reading; on re-assessment its Arabic section is listed as Modern Standard Arabic in the language table and it meets all inclusion criteria. |
| AMCrawl | Included (re-admitted) | First set aside because no data had been publicly released at the time of screening; since a data release is not an inclusion criterion for papers, it was re-admitted. |
| CuAra | Included (re-admitted) | Same reason as AMCrawl. |
| SpokenNativQA | Included | Excluded on title and abstract in the original search; re-assessed in full text (November 2026) and included. The evidence shows MSA as the main content of its text. |

## Added by the extended backward and forward search around the pre-training corpora (November 2026)

| Resource | Decision | Reason |
|---|---|---|
| ArabicWeb24 | Included | Pre-training corpus with a documented public data release (IC4 provision for pre-training corpora). |
| AraMix | Included | Meets all inclusion criteria. |
| ArabicWeb-Edu (seed set) | Included | Meets all inclusion criteria. |
| FineWeb-2 (Arabic section) | Included | Meets all inclusion criteria; the Arabic section is one language of a multilingual corpus. |
| AMCrawl, CuAra | Included | Identified again by this search; see "Re-assessed and included". |

## Added by citation searching of upstream resources (November 2026)

Citation searching of upstream resources reached 34 included records, among them ArabicMMLU, Belebele, CIDAR, AlGhafa, AraTrust, TyDi QA, MLQA, XQuAD, XL-Sum, mC4, and MADLAD-400. The field `added` in `data/catalogue.json` gives the date on which each of them entered the catalogue (2026-11-22, except AuFIN, 2026-11-23); the same field is set for AMCrawl and CuAra (re-admitted, 2026-11-22) and for SpokenNativQA (2026-11-24).
