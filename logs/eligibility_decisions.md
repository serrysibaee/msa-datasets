# Eligibility decisions documented during the review

This file lists the eligibility decisions that were re-assessed or added after the first full-text reading, with the criterion applied. The criteria (IC1 to IC6, EC1 to EC5) are defined in the paper. PRISMA totals: 326 records identified, 30 duplicates removed, 146 excluded at title and abstract screening, 150 assessed in full text, 15 excluded, 135 included.

## Excluded at the full-text stage (itemised decisions)

| Resource | Decision | Reason |
|---|---|---|
| Quran and Hadith dataset (LREC 2022) | Excluded, EC3 | The data consist of Classical Arabic text only (Quran and Hadith pairs). |
| ATHAR (arXiv 2407.19835) | Excluded, EC3 | The data consist of Classical Arabic sources from the 8th to the 14th century. |
| Quran Emotions Dataset (2025) | Excluded, EC3 | The data consist of Quran verses with English translations. |
| OSIAN (2019) | Excluded, IC4 | Published before the review window (2020 to 2026). |
| AMCrawl (ArabicNLP 2025) | Excluded | No data had been publicly released at the time of screening: the repository named by the paper was empty. |
| CuAra (arXiv 2510.13481) | Excluded | No data had been publicly released at the time of screening: the paper announces a future release. |

EC3 is applied to the content of the data, not to the authors' label: a dataset is excluded only when all of its text is Classical Arabic. Three further datasets first recorded as Classical Arabic only were retained because their data are not limited to Classical text; their variety labels were corrected and their MSA status is recorded under the evidence-tier rule (codebook, rule R4).

The remaining nine full-text exclusions were made at the first full-text reading and are not itemised in this file.

## Re-assessed and included

| Resource | Decision | Reason |
|---|---|---|
| WojoodRelations | Included | Set aside before extraction; its full text was then extracted and it meets all inclusion criteria. |
| PolyNews | Included | Rejected at the first full-text reading; on re-assessment its Arabic portion is listed as Modern Standard Arabic in the language table and it meets all inclusion criteria. |

## Added by the extended backward and forward search around the pre-training corpora (November 2026)

| Resource | Decision | Reason |
|---|---|---|
| ArabicWeb24 | Included | Pre-training corpus with a documented public data release (IC4 provision for pre-training corpora). |
| AraMix | Included | Meets all inclusion criteria. |
| ArabicWeb-Edu (seed set) | Included | Meets all inclusion criteria. |
| FineWeb-2 (Arabic section) | Included | Meets all inclusion criteria; the Arabic section is one language of a multilingual corpus. |
