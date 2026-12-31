# MSA Datasets

A curated list of Arabic datasets of the foundation-model era (2020-2026) whose Arabic text is more than 75 percent **Modern Standard Arabic (MSA)**, organised by their role in the model lifecycle, together with the data and code behind the list. For every dataset the evidence for its MSA share (the authors' statement, counts by variety, a documented source rule, or a sample of the release) is recorded in `data/catalogue.json` and in the sheet Evidence of the workbook.

This repository accompanies the systematic review **"Modern Standard Arabic Datasets for Foundation Models: A Systematic Review across the Data Lifecycle"** by Serry Sibaee, Hasan Akhras, Adel Ammar, Yasser Alhabashi, and Wadii Boulila (Robotics and Internet of Things Laboratory, Prince Sultan University; H. Akhras: Umm Al-Qura University), 2026. The paper is under review; its link will be added here.

The list covers **174 records**. Each dataset is described by its task, domain, access, and licence as stated by its paper or observed at its release (inspections between 3 November and 13 December 2026). A dataset with two roles appears under both. Each paper link is labelled with the venue of the paper (for a few, with the publisher or host of the linked page: IEEE, Springer, HAL); a preprint is labelled arXiv, and "arXiv copy" marks a published paper whose link leads to its arXiv copy. The publication status of every record is that of 8 December 2026 (`data/channel.json`). Each data link is labelled with the platform that hosts the data. A licence followed by "(release)" is stated only at the release that the paper names, not in the paper. Where the paper (or, for a corpus released without a paper, its card) names no location of the data, the data column says "Not stated in the paper", with "(on request)" where the paper says the data are available from the authors. A data link is the location that the paper names; the files were not present at every location on the inspection dates (`acc3.observed_availability` in the catalogue). Copies of the data found only by search are not linked (codebook, rule R5). Datasets whose paper explicitly states a reasoning objective are also listed together in a [separate section](#datasets-with-a-stated-reasoning-objective).

## Contents

- [Pre-training corpora](#pre-training-corpora) (19)
- [Instruction-tuning data](#instruction-tuning-data) (10)
- [Task-specific training data](#task-specific-training-data) (92)
- [Evaluation benchmarks](#evaluation-benchmarks) (104)
- [Datasets with a stated reasoning objective](#datasets-with-a-stated-reasoning-objective) (29)
- [Data, code, and reproduction](#data-code-and-reproduction)
- [Licence and citation](#licence-and-citation)

## Pre-training corpora

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| CC100-Arabic | 2020 | General-purpose | Web | Stated, no location | Not stated | [ACL](https://aclanthology.org/2020.acl-main.747/) | Not stated in the paper |
| mC4 | 2021 | General-purpose | Web | Repository | Not stated | [NAACL](https://aclanthology.org/2021.naacl-main.41/) | [Project site](https://goo.gle/mt5-code) |
| AraNPCC | 2022 | General-purpose | News | Repository | Non-standard terms | [OSACT](https://aclanthology.org/2022.osact-1.4/) | [Project site](https://archive.org/details/AraNPCC) |
| OSCAR 22.01 | 2022 | General-purpose | Web | Restricted | CC0-1.0 (release) | [LREC](https://aclanthology.org/2022.lrec-1.463/) | [Project site](https://oscar-corpus.com) |
| Fatwaset | 2023 | General-purpose | Religious, Legal | Repository | Not stated | [Data (MDPI)](https://www.mdpi.com/2306-5729/8/10/155) | [GitHub](https://github.com/ohoud/Fatwaset.git) |
| Hindawi Books Dataset | 2023 | General-purpose | General, Literature | Repository | CC-BY-NC-4.0 | [Hugging Face (dataset card)](https://huggingface.co/datasets/alielfilali01/Hindawi-Books-dataset) | [Hugging Face](https://huggingface.co/datasets/alielfilali01/Hindawi-Books-dataset) |
| MADLAD-400 | 2023 | General-purpose | Web | Stated, no location | ODC-By | [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d49042a5d49818711c401d34172f9900-Abstract.html) | Not stated in the paper |
| 101 Billion Arabic Words Dataset | 2024 | General-purpose | Web | Repository | Apache-2.0 | [arXiv](https://arxiv.org/abs/2405.01590) | [Hugging Face](https://huggingface.co/datasets/ClusterlabAi/101_billion_arabic_words_dataset) |
| AMINA | 2024 | General-purpose | News | Repository | Not stated | [Neural Computing and Applications](https://link.springer.com/article/10.1007/s00521-024-10277-0) | [Hugging Face](https://huggingface.co/datasets/MohamedZayton/AMINA) |
| ArabicWeb24 | 2024 | General-purpose | Web | Restricted | ODC-By | [Hugging Face (dataset card)](https://huggingface.co/datasets/lightonai/ArabicWeb24) | [Hugging Face](https://huggingface.co/datasets/lightonai/ArabicWeb24) |
| CulturaX | 2024 | General-purpose | Web | Restricted | Non-standard terms | [LREC-COLING](https://aclanthology.org/2024.lrec-main.377/) | [Hugging Face](https://huggingface.co/datasets/uonlp/CulturaX) |
| FineWeb-Edu-Ar | 2024 | General-purpose | Web, Educational | Restricted | CC-BY-NC-4.0 | [arXiv](https://arxiv.org/abs/2411.06402) | [Hugging Face](https://huggingface.co/datasets/kaust-generative-ai/fineweb-edu-ar) |
| AraMix | 2025 | General-purpose | Web | Repository | Non-standard terms | [arXiv](https://arxiv.org/abs/2512.18834) | [Hugging Face](https://huggingface.co/datasets/AdaMLLab/AraMix) |
| FinePDFs (Arabic section) | 2025 | General-purpose | Web | Repository | ODC-By | [Hugging Face (dataset card)](https://huggingface.co/datasets/HuggingFaceFW/finepdfs) | [Hugging Face](https://huggingface.co/datasets/HuggingFaceFW/finepdfs) |
| FineWeb-2 (Arabic section) | 2025 | General-purpose | Web | Repository | ODC-By | [COLM](https://openreview.net/forum?id=jnRBe6zatP) | [Hugging Face](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) |
| FineWeb2-HQ (Arabic section) | 2025 | General-purpose | Web | Repository | ODC-By | [SwissText](https://aclanthology.org/2025.swisstext-1.4/) | [Hugging Face](https://huggingface.co/datasets/epfml/FineWeb2-HQ) |
| HPLT v2 | 2025 | General-purpose | Web | Project site | CC0 | [ACL](https://aclanthology.org/2025.acl-long.854/) | [Project site](https://hplt-project.org/datasets/v2.0) |
| MegaWika 2 (Arabic section) | 2025 | General-purpose | Wikipedia | Repository | Not stated | [arXiv](https://arxiv.org/abs/2508.03828) | [Hugging Face](https://huggingface.co/datasets/jhu-clsp/megawika-2) |
| PolyNews | 2025 | General-purpose | News | Repository | CC-BY-NC-4.0 (release) | [ECIR](https://doi.org/10.1007/978-3-031-88711-6_8) | [Hugging Face](https://huggingface.co/datasets/aiana94/polynews) |

## Instruction-tuning data

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| Aya Dataset | 2024 | General-purpose | General, Culture | Repository | Apache-2.0 | [ACL](https://aclanthology.org/2024.acl-long.620/) | [Hugging Face](https://hf.co/datasets/CohereForAI/aya_dataset) |
| BiMed1.3M | 2024 | General-purpose | Biomedical | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.989/) | [GitHub](https://github.com/mbzuai-oryx/BiMediX) |
| CIDAR | 2024 | General-purpose | General, Culture | Repository | CC-BY-NC | [Findings of ACL](https://aclanthology.org/2024.findings-acl.764/) | [Hugging Face](https://huggingface.co/datasets/arbml/CIDAR) |
| Gazelle | 2024 | General-purpose | General, Educational | Not reported | Not stated | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.941/) | Not stated in the paper |
| InstAr-500k | 2024 | General-purpose | General | Not reported | Not stated | [arXiv](https://arxiv.org/abs/2407.02147) | Not stated in the paper |
| CARE | 2025 | General-purpose | Culture | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2025.emnlp-main.1669.pdf) | [GitHub](https://github.com/Guochry/CARE) |
| Palm | 2025 | General-purpose | General, Culture | Restricted | CC-BY-NC-ND-4.0 (release) | [ACL](https://aclanthology.org/2025.acl-long.1579/) | [GitHub](https://github.com/UBC-NLP/palm) |
| Pearl | 2025 | Question answering | Culture, Wikipedia | Restricted | CC-BY-NC-ND-4.0 (release) | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.1254/) | [GitHub](https://github.com/UBC-NLP/pearl) |
| SmolKalam | 2025 | General-purpose | General, Scientific | Restricted | Not stated | [arXiv](https://arxiv.org/abs/2511.18411) | [Hugging Face](https://huggingface.co/datasets/SultanR/smolkalam) |
| HALA | 2026 | General-purpose | General | Repository | CC-BY-NC-4.0 (release) | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.32/) | [Hugging Face](https://huggingface.co/collections/hammh0a/hala) |

## Task-specific training data

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| AQAD | 2020 | Question answering | Wikipedia | Repository | Not stated | [IEEE](https://doi.org/10.1109/AICCSA50499.2020.9316526) | [GitHub](https://github.com/adelmeleka/AQAD) |
| Arabic Commonsense Explanation | 2020 | Question answering | General | Repository | CC-BY-SA-4.0 | [arXiv](https://arxiv.org/abs/2012.10251) | [GitHub](https://github.com/msmadi/) |
| Arabic Empathetic Chatbot Dataset | 2020 | General-purpose | General | Repository | Not stated | [WANLP](https://aclanthology.org/2020.wanlp-1.6/) | [GitHub](https://github.com/aub-mind/Arabic-Empathetic-Chatbot) |
| Arabic Readability Lexicon | 2020 | Text classification | General, News, Literature | Restricted | Non-standard terms | [LREC](https://aclanthology.org/2020.lrec-1.373/) | [CAMeL Lab](http://resources.camel-lab.com/) |
| Arabic Stance & Claim Verification Corpus | 2020 | Text classification | News | Repository | Apache-2.0 (release) | [FEVER](https://aclanthology.org/2020.fever-1.2/) | [GitHub](https://github.com/latynt/ans) |
| SNAD | 2020 | Text classification | News | Stated, no location | Not stated | [Springer](https://link.springer.com/chapter/10.1007/978-3-030-55180-3_47) | Not stated in the paper |
| Topic-Aligned Multilingual Wikipedia Corpus (Roy et al.) | 2020 | General-purpose | Wikipedia | Project site | Not stated | [LREC](https://aclanthology.org/2020.lrec-1.289/) | [Project site](https://tiny.cc/wikipedia-parallel-corpus) |
| TyDi QA | 2020 | Question answering | Wikipedia | Repository | Apache-2.0 (release) | [TACL](https://aclanthology.org/2020.tacl-1.30/) | [GitHub](https://github.com/google-research-datasets/tydiqa) |
| ANT Corpus v2.1 | 2021 | Summarisation | News | Project site | Not stated | [Arabian Journal for Science and Engineering](https://link.springer.com/article/10.1007/s13369-020-05258-z) | [Project site](https://antcorpus.github.io/) |
| AraFacts | 2021 | Text classification | News | Repository | CC-BY-NC-4.0 (release) | [WANLP](https://aclanthology.org/2021.wanlp-1.26/) | [GitLab](https://gitlab.com/bigirqu/AraFacts/) |
| I3rab | 2021 | Sequence labelling and information extraction | News | Not reported | Not stated | [ACM TALLIP](https://dl.acm.org/doi/10.1145/3472295) | Not stated in the paper |
| XL-Sum | 2021 | Summarisation | News | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2021.findings-acl.413/) | [GitHub](https://github.com/csebuetnlp/xl-sum) |
| ACQAD | 2022 | Question answering | Wikipedia | Stated, no location | Not stated | [HAL](https://hal.science/hal-03992129) | Not stated in the paper |
| APGC v2.0 | 2022 | Sequence labelling and information extraction | Other | Restricted | Non-standard terms | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.199.pdf) | [CAMeL Lab](http://resources.camel-lab.com/) |
| ArMATH | 2022 | Question answering | Educational | Repository | Not stated | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.37.pdf) | [GitHub](https://github.com/reem-codes/ArMATH) |
| CAraNER | 2022 | Sequence labelling and information extraction | News | Repository | Not stated | [WANLP](https://aclanthology.org/2022.wanlp-1.1/) | [GitHub](https://github.com/kacst-ncdaai/caraner) |
| Mintaka | 2022 | Question answering | General, Wikipedia | Repository | CC-BY-4.0 (release) | [COLING](https://aclanthology.org/2022.coling-1.138/) | [GitHub](https://github.com/amazon-research/mintaka) |
| WikiMulti | 2022 | Summarisation | Wikipedia | Repository | Not stated | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-23372-2_6) | [GitHub](https://github.com/tikhonovpavel/wikimulti) |
| Wojood | 2022 | Sequence labelling and information extraction | General, Web, Social media, Other | Restricted | Not stated | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.387.pdf) | [Birzeit University](https://ontology.birzeit.edu/wojood) |
| XLEL-WD | 2022 | Sequence labelling and information extraction | Wikipedia, News | Repository | CC-BY-SA-3.0 | [MIA](https://aclanthology.org/2022.mia-1.5/) | [GitHub](https://github.com/adithya7/xlel-wd) |
| ZAEBUC | 2022 | Sequence labelling and information extraction | Educational | Restricted | Not stated | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.9.pdf) | [Project site](http://www.zaebuc.org) |
| AGS | 2023 | Summarisation | News, Wikipedia | Stated, no location | Not stated | [IEEE](https://ieeexplore.ieee.org/document/10441794) | Not stated in the paper |
| ANAD | 2023 | Text classification | News | Repository | Non-standard terms | [Data in Brief](https://doi.org/10.1016/j.dib.2023.109460) | [GitHub](https://github.com/alaybaa/ArabicArticlesDataset/tree/main) |
| Arabic GED labels and GEC outputs (Alhafni et al., 2023) | 2023 | Sequence labelling and information extraction | Web, Educational | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2023.emnlp-main.396/) | [GitHub](https://github.com/CAMeL-Lab/arabic-gec) |
| Arabic-ECQA / Arabic-OMCS | 2023 | Machine translation | General | Repository | CDLA-SHARING-1.0 (release) | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-42430-4_43) | [GitHub](https://github.com/MohamedELGhaly/Arabic-ECQA) |
| ArBNTopic | 2023 | Text classification | News, Literature | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.32.pdf) | [Hugging Face](https://huggingface.co/datasets/dru-ac/ArBNTopic) |
| ArTrivia | 2023 | Question answering | General, Wikipedia | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.17.pdf) | [GitHub](https://github.com/salrowili/ArTrivia) |
| AuFIN | 2023 | Question answering | Social media | Repository | Not stated | [Information Processing and Management](https://doi.org/10.1016/j.ipm.2023.103366) | [GitHub](https://github.com/Fatima-Haouari/AuFIN) |
| LANS | 2023 | Summarisation | News | Restricted | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.8.pdf) | Not stated in the paper (on request) |
| MIRACL | 2023 | Question answering | Wikipedia | Project site | Apache-2.0 (release) | [TACL](https://aclanthology.org/2023.tacl-1.63/) | [Project site](http://miracl.ai/) |
| RED-FM / SRED-FM | 2023 | Sequence labelling and information extraction | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [ACL](https://aclanthology.org/2023.acl-long.237/) | [GitHub](https://www.github.com/babelscape/rebel) |
| WojoodFine | 2023 | Sequence labelling and information extraction | General, Web, Social media, Other | Restricted | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.25/) | [Birzeit University](https://sina.birzeit.edu/wojood/) |
| AFTD Corpus | 2024 | Text classification | General, Web | Repository | Apache-2.0 (release) | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.29/) | [Hugging Face](https://huggingface.co/datasets/zeydferhat/functional_text_dimensions_for_arabic_text_classification) |
| AMINA | 2024 | General-purpose | News | Repository | Not stated | [Neural Computing and Applications](https://link.springer.com/article/10.1007/s00521-024-10277-0) | [Hugging Face](https://huggingface.co/datasets/MohamedZayton/AMINA) |
| AR-AES | 2024 | Text classification | Educational | Repository | Not stated | [arXiv](https://arxiv.org/abs/2407.11212) | [OSF](https://osf.io/dp2nh) |
| Arabic Punctuation Dataset | 2024 | Sequence labelling and information extraction | Literature, Other | Repository | CC-BY-4.0 (release) | [Data in Brief](https://doi.org/10.1016/j.dib.2024.110118) | [Project site](https://doi.org/10.17632/2pkxckwgs3.1) |
| ArabicaQA | 2024 | Question answering | Wikipedia | Repository | MIT (release) | [SIGIR](https://dl.acm.org/doi/10.1145/3626772.3657889) | [GitHub](https://github.com/DataScienceUIBK/ArabicaQA) |
| AraMed | 2024 | Question answering | Biomedical | Restricted | Non-standard terms | [OSACT](https://aclanthology.org/2024.osact-1.6/) | Not stated in the paper (on request) |
| ArEntail | 2024 | Semantic analysis | News | Repository | Non-standard terms | [Language Resources and Evaluation](https://link.springer.com/article/10.1007/s10579-024-09731-1) | [GitHub](https://github.com/RashaMObeidat/ArEntail) |
| ArQuAD | 2024 | Question answering | Wikipedia | Repository | Non-standard terms | [Cognitive Computation](https://link.springer.com/article/10.1007/s12559-024-10248-6) | [GitHub](https://github.com/RashaMObeidat/ArQuAD) |
| ArSRED | 2024 | Sequence labelling and information extraction | General, Wikipedia | Stated, no location | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.6/) | Not stated in the paper |
| AuRED | 2024 | Text classification | Social media | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.3/) | [GitHub](https://github.com/Fatima-Haouari/AuRED) |
| Coptic MT Corpus | 2024 | Machine translation | Religious | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.25/) | [GitHub](https://github.com/UBC-NLP/copticmt) |
| Event-Arguments Corpus | 2024 | Sequence labelling and information extraction | General, News | Restricted | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.26/) | [Birzeit University](https://sina.birzeit.edu/wojood) |
| FIGNEWS 2024 | 2024 | Text classification | Social media | Repository | CC-BY-SA-4.0 (release) | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.56/) | [GitHub](https://github.com/CAMeL-Lab/FIGNEWS-2024) |
| FigNews 2024 (Sina) | 2024 | Text classification | Social media | Project site | Non-standard terms | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.69/) | [Birzeit University](https://sina.birzeit.edu/fada) |
| GeniL | 2024 | Text classification | Web | Stated, no location | Not stated | [COLM](https://openreview.net/forum?id=kLH4ccaL21) | Not stated in the paper |
| HumVI | 2024 | Text classification | News, Other | Repository | MIT (release) | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.743/) | [GitHub](https://github.com/dataminr-ai/humvi-dataset) |
| MCWC | 2024 | Machine translation | Legal | Repository | MIT (release) | [OSACT](https://aclanthology.org/2024.osact-1.7/) | [Hugging Face](https://huggingface.co/collections/ezzini) |
| MultiMUC | 2024 | Sequence labelling and information extraction | News | Repository | MIT (release) | [EACL](https://aclanthology.org/2024.eacl-long.21/) | [GitHub](https://github.com/wgantt/multimuc) |
| PARSEME-AR | 2024 | Sequence labelling and information extraction | News | Repository | CC-BY-4.0 (release) | [Language Resources and Evaluation](https://link.springer.com/article/10.1007/s10579-024-09763-7) | [GitLab](https://gitlab.com/parseme/parseme_corpus_ar) |
| ReadMe++ | 2024 | Text classification | General, Wikipedia, News, Social media, Literature, Legal, Educational | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2024.emnlp-main.682/) | [GitHub](https://github.com/tareknaous/readme) |
| SAMER Corpus | 2024 | Sequence labelling and information extraction | Literature | Restricted | Non-standard terms | [LREC-COLING](https://aclanthology.org/2024.lrec-main.1398/) | [CAMeL Lab](http://samer.camel-lab.com/) |
| SIB-200 | 2024 | Text classification | Wikipedia, Other | Repository | CC-BY-SA-4.0 | [EACL](https://aclanthology.org/2024.eacl-long.14/) | [GitHub](https://github.com/dadelani/SIB-200) |
| ALARB | 2025 | Question answering | Legal | Repository | Apache-2.0 (release) | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.32/) | [Hugging Face](https://huggingface.co/datasets/HarethahMo/ALARB) |
| ALHD | 2025 | Text classification | News, Social media | Repository | CC-BY-NC-4.0 | [arXiv](https://arxiv.org/abs/2510.03502) | [Zenodo](https://doi.org/10.5281/zenodo.17249602) |
| Ar-SParC | 2025 | Question answering | General | Repository | Not stated | [IEEE](https://doi.org/10.1109/IJCNN64981.2025.11228397) | [GitHub](https://github.com/Saleh-Almohaimeed/ar-sparc) |
| Arabic AES Synthetic Dataset | 2025 | Text classification | Educational | Repository | Not stated | [BEA](https://aclanthology.org/2025.bea-1.40/) | [GitHub](https://github.com/mbzuai-nlp/arabic-aes-bea25) |
| Arabic AI Fingerprint (Detection Dataset) | 2025 | Text classification | Social media, Scientific | Repository | Not stated | [Expert Systems with Applications](https://doi.org/10.1016/j.eswa.2025.130644) | [Hugging Face](https://huggingface.co/datasets/KFUPM-JRCAI/arabic-generated-abstracts) |
| Arabic-Clue-Instruct | 2025 | General-purpose | Wikipedia, Educational | Repository | CC-BY-SA-4.0 (release) | [LoResLM](https://aclanthology.org/2025.loreslm-1.36/) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/Arabic-Clue-Instruct) |
| ArabicSense | 2025 | Text classification | General, Wikipedia, Culture | Repository | CC-BY-SA-4.0 (release) | [WACL](https://aclanthology.org/2025.wacl-1.1.pdf) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| ArabicWeb-Edu (seed set) | 2025 | Text classification | Web, Educational | Repository | Apache-2.0 (release) | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.36/) | [Hugging Face](https://huggingface.co/datasets/sboughorbel/arabic-web-edu-seed) |
| AraEventCoref | 2025 | Sequence labelling and information extraction | News | Repository | Apache-2.0 (release) | [ACM TALLIP](https://dl.acm.org/doi/epdf/10.1145/3743047) | [Hugging Face](https://huggingface.co/datasets/AldawsariNLP/AraEventCoref) |
| ARAFA | 2025 | Text classification | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [Research Square](https://doi.org/10.21203/rs.3.rs-7335564/v1) | [Zenodo](https://zenodo.org/records/15020544) |
| AraFinNews | 2025 | Summarisation | News, Finance | Repository | CC-BY-NC-4.0 (release) | [IEEE BigData](https://doi.org/10.1109/BigData66926.2025.11400861) | [GitHub](https://github.com/ArabicNLP-UK/AraFinNews) |
| AraSafe | 2025 | Text classification | General, Other | Repository | Non-standard terms | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.529/) | [GitHub](https://github.com/qcri/AraSafe-benchmark) |
| BAREC | 2025 | Text classification | General, Literature, Educational | Project site | CC-BY-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2025.findings-acl.842/) | [CAMeL Lab](http://barec.camel-lab.com) |
| DEAST | 2025 | Machine translation | Scientific, Educational | Repository | CC-BY-4.0 (release) | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340925010947) | [Zenodo](https://doi.org/10.5281/zenodo.17754563) |
| DocHPLT | 2025 | Machine translation | Web | Repository | CC0-1.0 (release) | [WMT](https://aclanthology.org/2025.wmt-1.17/) | [Hugging Face](https://huggingface.co/datasets/HPLT/DocHPLT) |
| EverGreenQA | 2025 | Text classification | General | Repository | MIT | [EMNLP](https://aclanthology.org/2025.emnlp-main.434.pdf) | [GitHub](https://github.com/s-nlp/Evergreen) |
| HPLT v2 | 2025 | General-purpose | Web | Project site | CC0 | [ACL](https://aclanthology.org/2025.acl-long.854/) | [Project site](https://hplt-project.org/datasets/v2.0) |
| Jordanian Laws QA | 2025 | Question answering | Legal | Repository | MIT (release) | [IEEE](https://ieeexplore.ieee.org/document/11013375/) | [GitHub](https://github.com/msfasha/Research-Resources/tree/main/ArabicLegalLLM) |
| M-ABSA (Arabic section) | 2025 | Sequence labelling and information extraction | Web, Educational | Repository | Apache-2.0 (release) | [EMNLP](https://aclanthology.org/2025.emnlp-main.128/) | [Hugging Face](https://huggingface.co/datasets/Multilingual-NLP/M-ABSA) |
| Ma’aks | 2025 | Machine translation | General | Stated, no location | Not stated | [Language Resources and Evaluation](https://doi.org/10.1007/s10579-025-09895-4) | Not stated in the paper |
| MultiProSE | 2025 | Text classification | News | Repository | Not stated | [Springer](https://doi.org/10.1007/978-3-031-97141-9_11) | [GitHub](https://github.com/LubnaAlhenaki/MultiProSE) |
| PalmX 2025 | 2025 | Question answering | Web, Religious, Culture | Restricted | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-sharedtasks.107.pdf) | [GitHub](https://github.com/UBC-NLP/palmx_2025) |
| PolyGuardMix / PolyGuardPrompts (Arabic section) | 2025 | Text classification | General, Other | Repository | ODC-By | [COLM](https://doi.org/10.52202/087201-0057) | [Hugging Face](https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix) |
| PsiloQA | 2025 | Sequence labelling and information extraction | General, Wikipedia | Repository | CC-BY-4.0 | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.626.pdf) | [GitHub](https://github.com/s-nlp/psiloqa) |
| SMOL (Standard Arabic SMOLDOC sets) | 2025 | Machine translation | General | Repository | CC-BY-4.0 (release) | [WMT](https://aclanthology.org/2025.wmt-1.85/) | [Hugging Face](https://huggingface.co/datasets/google/smol) |
| ThatiAR | 2025 | Text classification | News | Stated, no location | Not stated | [ICWSM](https://doi.org/10.1609/icwsm.v19i1.35960) | Not stated in the paper |
| Tibyan Corpus | 2025 | Sequence labelling and information extraction | General, Educational | Repository | CC-BY-4.0 (release) | [PeerJ Computer Science](https://doi.org/10.7717/peerj-cs.2724) | [Zenodo](https://doi.org/10.5281/zenodo.14623621) |
| WojoodRelations | 2025 | Sequence labelling and information extraction | News, Finance, Culture | Project site | CC-BY-4.0 | [EMNLP](https://aclanthology.org/2025.emnlp-main.1741/) | [Birzeit University](https://sina.birzeit.edu/relations/) |
| Alkhalil Corpus | 2026 | Text classification | News, Literature | Repository | Not stated | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.27/) | [Hugging Face](https://huggingface.co/datasets/oujda-nlp-team/AlkhalilCorpusTopic) |
| ArabGEC synthetic data | 2026 | Sequence labelling and information extraction | News | Repository | Not stated | [IEEE/ACM Transactions on Audio, Speech and Language Processing](https://doi.org/10.1109/TASLPRO.2026.3712241) | [GitHub](https://github.com/Ahlam-alrehili/ArabGEC) |
| ArabiCCR | 2026 | Text classification | Legal | Repository | CC-BY-4.0 (release) | [Data in Brief](https://doi.org/10.1016/j.dib.2026.112844) | [Mendeley Data](https://data.mendeley.com/datasets/np538c95yy/2) |
| AraDhati+ | 2026 | Text classification | News, Social media | Repository | Not stated | [Language Resources and Evaluation](https://doi.org/10.1007/s10579-026-09906-y) | [GitHub](https://github.com/Attia14/AraDhati) |
| LAILA | 2026 | Text classification | Educational | Repository | Non-standard terms | [EACL](https://aclanthology.org/2026.eacl-long.142/) | [GitLab](https://gitlab.com/bigirqu/laila) |
| Legal Case Documents (ALCD) | 2026 | Text classification | Legal | Restricted | ODbL (release) | [Data in Brief](https://doi.org/10.1016/j.dib.2025.112429) | [Kaggle](https://doi.org/10.34740/KAGGLE/DSV/10529826) |
| MAWARITH | 2026 | Question answering | Religious, Legal | Repository | Not stated | [arXiv](https://arxiv.org/abs/2603.07539) | [GitLab](https://gitlab.com/nlpresearcher/mawarith) |
| MedAraBench | 2026 | Question answering | Biomedical, Educational | Repository | Not stated | [ICLR](https://openreview.net/forum?id=1BXojAgNrg) | [GitHub](https://github.com/nyuad-cai/MedAraBench) |
| MirathQA | 2026 | Question answering | Religious, Legal, Educational | Repository | CC-BY-4.0 (release) | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [Mendeley Data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| SAHM | 2026 | Question answering | Religious, Finance, Educational | Repository | CC-BY-NC-4.0 | [ACL, arXiv copy](https://arxiv.org/pdf/2604.19098v2) | [Hugging Face](https://huggingface.co/SahmBenchmark) |

## Evaluation benchmarks

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| AQAD | 2020 | Question answering | Wikipedia | Repository | Not stated | [IEEE](https://doi.org/10.1109/AICCSA50499.2020.9316526) | [GitHub](https://github.com/adelmeleka/AQAD) |
| AR-ASAG | 2020 | Text classification | Educational, Other | Stated, no location | Not stated | [LREC](https://aclanthology.org/2020.lrec-1.321/) | Not stated in the paper |
| Arabic Commonsense Explanation | 2020 | Question answering | General | Repository | CC-BY-SA-4.0 | [arXiv](https://arxiv.org/abs/2012.10251) | [GitHub](https://github.com/msmadi/) |
| JUPlag | 2020 | Text classification | Scientific, Educational | Restricted | Not stated | [Int. J. Educ. Technol. High. Educ.](https://link.springer.com/article/10.1186/s41239-019-0174-x) | Not stated in the paper (on request) |
| MLQA | 2020 | Question answering | Wikipedia | Repository | CC-BY-SA-3.0 (release) | [ACL](https://aclanthology.org/2020.acl-main.653/) | [GitHub](https://github.com/facebookresearch/mlqa) |
| TyDi QA | 2020 | Question answering | Wikipedia | Repository | Apache-2.0 (release) | [TACL](https://aclanthology.org/2020.tacl-1.30/) | [GitHub](https://github.com/google-research-datasets/tydiqa) |
| XQuAD | 2020 | Question answering | Wikipedia | Repository | CC-BY-SA-4.0 (release) | [ACL](https://aclanthology.org/2020.acl-main.421/) | [GitHub](https://github.com/deepmind/xquad) |
| XL-Sum | 2021 | Summarisation | News | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2021.findings-acl.413/) | [GitHub](https://github.com/csebuetnlp/xl-sum) |
| ACQAD | 2022 | Question answering | Wikipedia | Stated, no location | Not stated | [HAL](https://hal.science/hal-03992129) | Not stated in the paper |
| FLORES-101 | 2022 | Machine translation | Wikipedia, Other | Project site | Not stated | [TACL](https://aclanthology.org/2022.tacl-1.30/) | [Project site](https://dynabench.org/flores) |
| Mintaka | 2022 | Question answering | General, Wikipedia | Repository | CC-BY-4.0 (release) | [COLING](https://aclanthology.org/2022.coling-1.138/) | [GitHub](https://github.com/amazon-research/mintaka) |
| XLEL-WD | 2022 | Sequence labelling and information extraction | Wikipedia, News | Repository | CC-BY-SA-3.0 | [MIA](https://aclanthology.org/2022.mia-1.5/) | [GitHub](https://github.com/adithya7/xlel-wd) |
| ARCOQ | 2023 | Semantic analysis | General, Educational | Repository | Not stated | [arXiv](https://arxiv.org/abs/2310.14384) | [GitHub](https://github.com/SandraRizkallah/ARCOQ-dataset) |
| AuFIN | 2023 | Question answering | Social media | Repository | Not stated | [Information Processing and Management](https://doi.org/10.1016/j.ipm.2023.103366) | [GitHub](https://github.com/Fatima-Haouari/AuFIN) |
| AuSTR | 2023 | Text classification | Social media | Repository | Not stated | [ECIR](https://doi.org/10.1007/978-3-031-28238-6_33) | [GitHub](https://github.com/Fatima-Haouari/AuSTR) |
| MIRACL | 2023 | Question answering | Wikipedia | Project site | Apache-2.0 (release) | [TACL](https://aclanthology.org/2023.tacl-1.63/) | [Project site](http://miracl.ai/) |
| RED-FM / SRED-FM | 2023 | Sequence labelling and information extraction | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [ACL](https://aclanthology.org/2023.acl-long.237/) | [GitHub](https://www.github.com/babelscape/rebel) |
| SALMA | 2023 | Sequence labelling and information extraction | General, News | Project site | Non-standard terms | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.29.pdf) | [Birzeit University](https://sina.birzeit.edu/salma/) |
| AFTD Corpus | 2024 | Text classification | General, Web | Repository | Apache-2.0 (release) | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.29/) | [Hugging Face](https://huggingface.co/datasets/zeydferhat/functional_text_dimensions_for_arabic_text_classification) |
| AR-AES | 2024 | Text classification | Educational | Repository | Not stated | [arXiv](https://arxiv.org/abs/2407.11212) | [OSF](https://osf.io/dp2nh) |
| ArabicaQA | 2024 | Question answering | Wikipedia | Repository | MIT (release) | [SIGIR](https://dl.acm.org/doi/10.1145/3626772.3657889) | [GitHub](https://github.com/DataScienceUIBK/ArabicaQA) |
| ArabicMMLU | 2024 | Question answering | General, Educational | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2024.findings-acl.334/) | [GitHub](https://github.com/mbzuai-nlp/ArabicMMLU) |
| AraLexSubD | 2024 | Semantic analysis | General, Literature, Religious, Biomedical, Finance | Repository | Not stated | [Data (MDPI)](https://www.mdpi.com/2306-5729/9/8/98) | [GitHub](https://github.com/karajah2024/Arabic-Lexical-Substitution.git) |
| AraMed | 2024 | Question answering | Biomedical | Restricted | Non-standard terms | [OSACT](https://aclanthology.org/2024.osact-1.6/) | Not stated in the paper (on request) |
| AraSTEM | 2024 | Question answering | Biomedical, Scientific, Educational | Stated, no location | Not stated | [arXiv](https://arxiv.org/abs/2501.00559) | Not stated in the paper |
| ArQuAD | 2024 | Question answering | Wikipedia | Repository | Non-standard terms | [Cognitive Computation](https://link.springer.com/article/10.1007/s12559-024-10248-6) | [GitHub](https://github.com/RashaMObeidat/ArQuAD) |
| AuRED | 2024 | Text classification | Social media | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.3/) | [GitHub](https://github.com/Fatima-Haouari/AuRED) |
| Belebele | 2024 | Question answering | Wikipedia, Other | Repository | CC-BY-SA-4.0 | [ACL](https://aclanthology.org/2024.acl-long.44/) | [Project site](https://dl.fbaipublicfiles.com/belebele/Belebele.zip) |
| BLEnD | 2024 | Question answering | Culture | Repository | CC-BY-SA-4.0 | [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8eb88844dafefa92a26aaec9f3acad93-Abstract-Datasets_and_Benchmarks_Track.html) | [GitHub](https://github.com/nlee0212/BLEnD) |
| BorderLines | 2024 | Question answering | Wikipedia, Other | Repository | Not stated | [NAACL](https://aclanthology.org/2024.naacl-long.213/) | [GitHub](https://github.com/manestay/borderlines) |
| CIDAR | 2024 | General-purpose | General, Culture | Repository | CC-BY-NC | [Findings of ACL](https://aclanthology.org/2024.findings-acl.764/) | [Hugging Face](https://huggingface.co/datasets/arbml/CIDAR) |
| Event-Arguments Corpus | 2024 | Sequence labelling and information extraction | General, News | Restricted | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.26/) | [Birzeit University](https://sina.birzeit.edu/wojood) |
| Gazelle | 2024 | General-purpose | General, Educational | Not reported | Not stated | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.941/) | Not stated in the paper |
| GeniL | 2024 | Text classification | Web | Stated, no location | Not stated | [COLM](https://openreview.net/forum?id=kLH4ccaL21) | Not stated in the paper |
| HumVI | 2024 | Text classification | News, Other | Repository | MIT (release) | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.743/) | [GitHub](https://github.com/dataminr-ai/humvi-dataset) |
| m-ArenaHard | 2024 | General-purpose | General | Repository | Apache-2.0 (release) | [arXiv](https://arxiv.org/abs/2412.04261) | [Hugging Face](https://hf.co/datasets/CohereForAI/m-ArenaHard) |
| MultiMUC | 2024 | Sequence labelling and information extraction | News | Repository | MIT (release) | [EACL](https://aclanthology.org/2024.eacl-long.21/) | [GitHub](https://github.com/wgantt/multimuc) |
| PARSEME-AR | 2024 | Sequence labelling and information extraction | News | Repository | CC-BY-4.0 (release) | [Language Resources and Evaluation](https://link.springer.com/article/10.1007/s10579-024-09763-7) | [GitLab](https://gitlab.com/parseme/parseme_corpus_ar) |
| ReadMe++ | 2024 | Text classification | General, Wikipedia, News, Social media, Literature, Legal, Educational | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2024.emnlp-main.682/) | [GitHub](https://github.com/tareknaous/readme) |
| SemRel2024 (arb) | 2024 | Semantic analysis | Other, News | Project site | Not stated | [Findings of ACL](https://aclanthology.org/2024.findings-acl.147/) | [Project site](https://semantic-textual-relatedness.github.io) |
| SIB-200 | 2024 | Text classification | Wikipedia, Other | Repository | CC-BY-SA-4.0 | [EACL](https://aclanthology.org/2024.eacl-long.14/) | [GitHub](https://github.com/dadelani/SIB-200) |
| Wild2MaxDiacs / WikiNewsMaxDiacs | 2024 | Sequence labelling and information extraction | General, News, Literature, Legal, Other | Repository | CC-BY-SA-4.0 (release) | [ACL](https://aclanthology.org/2024.acl-long.792/) | [GitHub](https://github.com/CAMeL-Lab/wild_diacritics) |
| 3LM | 2025 | Question answering | Scientific, Educational, Other | Repository | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.4/) | [GitHub](https://github.com/tiiuae/3LM-benchmark) |
| ADMD (Arabic Depth Mini Dataset) | 2025 | Question answering | General, Religious, Scientific, Culture | Stated, no location | Not stated | [arXiv](https://arxiv.org/abs/2506.01920) | Not stated in the paper |
| ALARB | 2025 | Question answering | Legal | Repository | Apache-2.0 (release) | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.32/) | [Hugging Face](https://huggingface.co/datasets/HarethahMo/ALARB) |
| ALHD | 2025 | Text classification | News, Social media | Repository | CC-BY-NC-4.0 | [arXiv](https://arxiv.org/abs/2510.03502) | [Zenodo](https://doi.org/10.5281/zenodo.17249602) |
| Ar-SParC | 2025 | Question answering | General | Repository | Not stated | [IEEE](https://doi.org/10.1109/IJCNN64981.2025.11228397) | [GitHub](https://github.com/Saleh-Almohaimeed/ar-sparc) |
| ArabCulture Commonsense | 2025 | Question answering | Culture | Repository | CC-BY-NC-SA-4.0 (release) | [ACL](https://aclanthology.org/2025.acl-long.380/) | [Hugging Face](https://huggingface.co/datasets/MBZUAI/ArabCulture) |
| Arabic LLM Safeguard Dataset | 2025 | General-purpose | Culture, Other | Repository | Not stated | [NAACL](https://aclanthology.org/2025.naacl-long.285/) | [GitHub](https://github.com/mbzuai-nlp/Arabic_safety_evaluation) |
| ArabicSense | 2025 | Text classification | General, Wikipedia, Culture | Repository | CC-BY-SA-4.0 (release) | [WACL](https://aclanthology.org/2025.wacl-1.1.pdf) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| AraEventCoref | 2025 | Sequence labelling and information extraction | News | Repository | Apache-2.0 (release) | [ACM TALLIP](https://dl.acm.org/doi/epdf/10.1145/3743047) | [Hugging Face](https://huggingface.co/datasets/AldawsariNLP/AraEventCoref) |
| ARAFA | 2025 | Text classification | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [Research Square](https://doi.org/10.21203/rs.3.rs-7335564/v1) | [Zenodo](https://zenodo.org/records/15020544) |
| AraFinNews | 2025 | Summarisation | News, Finance | Repository | CC-BY-NC-4.0 (release) | [IEEE BigData](https://doi.org/10.1109/BigData66926.2025.11400861) | [GitHub](https://github.com/ArabicNLP-UK/AraFinNews) |
| AraHalluEval | 2025 | Question answering | General | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.12.pdf) | [GitHub](https://github.com/aishaalansari57/AraHalluEval) |
| AraSafe | 2025 | Text classification | General, Other | Repository | Non-standard terms | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.529/) | [GitHub](https://github.com/qcri/AraSafe-benchmark) |
| AraTable | 2025 | Question answering | General, Wikipedia, Other | Repository | CC0-1.0 (release) | [arXiv](https://arxiv.org/abs/2507.18442) | [GitHub](https://github.com/rana-alshaikh/AraTable-Benchmark) |
| AraTrust | 2025 | Question answering | General, Biomedical, Other | Repository | MIT (release) | [COLING](https://aclanthology.org/2025.coling-main.579/) | [Hugging Face](https://huggingface.co/datasets/asas-ai/AraTrust) |
| BAREC | 2025 | Text classification | General, Literature, Educational | Project site | CC-BY-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2025.findings-acl.842/) | [CAMeL Lab](http://barec.camel-lab.com) |
| BenchMAX | 2025 | General-purpose | General, Scientific, Other | Repository | CC-BY-4.0 (release) | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.909.pdf) | [Hugging Face](https://huggingface.co/collections/LLaMAX/benchmax-674d7a815a57baf97b5539f4) |
| BordIRLines | 2025 | Question answering | Wikipedia, Other | Repository | MIT (release) | [Findings of ACL](https://aclanthology.org/2025.findings-acl.219.pdf) | [Hugging Face](https://huggingface.co/datasets/borderlines/bordirlines) |
| CaLMQA | 2025 | Question answering | Web, Social media, Culture | Repository | CC-BY-4.0 | [ACL](https://aclanthology.org/2025.acl-long.578.pdf) | [GitHub](https://github.com/2015aroras/CaLMQA) |
| CARE | 2025 | General-purpose | Culture | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2025.emnlp-main.1669.pdf) | [GitHub](https://github.com/Guochry/CARE) |
| EverGreenQA | 2025 | Text classification | General | Repository | MIT | [EMNLP](https://aclanthology.org/2025.emnlp-main.434.pdf) | [GitHub](https://github.com/s-nlp/Evergreen) |
| Fleurs-SLU | 2025 | Text classification | Wikipedia, Other | Repository | CC-BY-SA-4.0 (release) | [COLM](https://openreview.net/forum?id=Tqj3fYqhwS) | [Hugging Face](https://huggingface.co/datasets/WueNLP/sib-fleurs) |
| GATmath & GATLc | 2025 | Question answering | Educational | Restricted | CC-BY-NC-SA-4.0 (release) | [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0329129#amendment-0) | [Kaggle](https://kaggle.com/datasets/c1adf50de06a2d0ecce0141840f602d4de7d838e81224d9a7fc2af4f357e216c) |
| Global MMLU | 2025 | Question answering | General, Scientific, Educational | Repository | Apache-2.0 | [ACL](https://aclanthology.org/2025.acl-long.919.pdf) | [Hugging Face](https://hf.co/datasets/CohereForAI/Global-MMLU) |
| How Much Do LLMs Hallucinate across Languages? | 2025 | Sequence labelling and information extraction | General, Wikipedia | Repository | Non-standard terms | [EMNLP](https://aclanthology.org/2025.emnlp-main.1481/) | [GitHub](https://github.com/WorldHellow/mHallucinations-LLM) |
| M-ABSA (Arabic section) | 2025 | Sequence labelling and information extraction | Web, Educational | Repository | Apache-2.0 (release) | [EMNLP](https://aclanthology.org/2025.emnlp-main.128/) | [Hugging Face](https://huggingface.co/datasets/Multilingual-NLP/M-ABSA) |
| M-RewardBench | 2025 | General-purpose | General | Repository | ODC-By | [ACL](https://aclanthology.org/2025.acl-long.3.pdf) | [Hugging Face](https://hf.co/datasets/CohereLabsCommunity/multilingual-reward-bench) |
| MCLM | 2025 | Question answering | Scientific | Repository | CC-BY-NC-ND | [ACL](https://aclanthology.org/2025.acl-long.699/) | [GitHub](https://github.com/gauss5930/MCLM) |
| MedArabiQ | 2025 | Question answering | Biomedical, Educational | Repository | Non-standard terms | [MLHC (PMLR)](https://proceedings.mlr.press/v298/daoud25a.html) | [GitHub](https://github.com/nyuad-cai/MedArabiQ) |
| MIRACL-VISION | 2025 | Question answering | Wikipedia | Repository | CC-BY-SA-4.0 (release) | [arXiv](https://arxiv.org/abs/2505.11651) | [Hugging Face](https://huggingface.co/datasets/nvidia/miracl-vision) |
| Palm | 2025 | General-purpose | General, Culture | Restricted | CC-BY-NC-ND-4.0 (release) | [ACL](https://aclanthology.org/2025.acl-long.1579/) | [GitHub](https://github.com/UBC-NLP/palm) |
| PalmX 2025 | 2025 | Question answering | Web, Religious, Culture | Restricted | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-sharedtasks.107.pdf) | [GitHub](https://github.com/UBC-NLP/palmx_2025) |
| Pearl | 2025 | Question answering | Culture, Wikipedia | Restricted | CC-BY-NC-ND-4.0 (release) | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.1254/) | [GitHub](https://github.com/UBC-NLP/pearl) |
| PolyGuardMix / PolyGuardPrompts (Arabic section) | 2025 | Text classification | General, Other | Repository | ODC-By | [COLM](https://doi.org/10.52202/087201-0057) | [Hugging Face](https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix) |
| PsiloQA | 2025 | Sequence labelling and information extraction | General, Wikipedia | Repository | CC-BY-4.0 | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.626.pdf) | [GitHub](https://github.com/s-nlp/psiloqa) |
| Sacred or Synthetic? | 2025 | Question answering | Religious | Repository | MIT (release) | [AIES](https://ojs.aaai.org/index.php/AIES/article/view/36543) | [Hugging Face](https://huggingface.co/datasets/MBZUAI/FiqhQA) |
| SHADES | 2025 | Text classification | Culture | Restricted | Non-standard terms | [NAACL](https://aclanthology.org/2025.naacl-long.600.pdf) | [Hugging Face](https://huggingface.co/datasets/LanguageShades/BiasShades) |
| SpokenNativQA | 2025 | Question answering | Web, Culture, Other | Repository | CC-BY-NC-SA-4.0 (release) | [Interspeech](https://www.isca-archive.org/interspeech_2025/alam25_interspeech.html) | [Hugging Face](https://huggingface.co/datasets/QCRI/SpokenNativQA) |
| Tarjama-25 | 2025 | Machine translation | General, News, Religious, Biomedical, Scientific, Culture | Repository | Not stated | [arXiv](https://arxiv.org/abs/2505.17894) | [Hugging Face](https://huggingface.co/datasets/Misraj/Tarjama-25) |
| ThatiAR | 2025 | Text classification | News | Stated, no location | Not stated | [ICWSM](https://doi.org/10.1609/icwsm.v19i1.35960) | Not stated in the paper |
| Tiny QA Benchmark++ | 2025 | Question answering | General | Repository | Non-standard terms | [arXiv](https://arxiv.org/abs/2505.12058) | [Hugging Face](https://huggingface.co/datasets/vincentkoc/tiny_qa_benchmark_pp) |
| WojoodRelations | 2025 | Sequence labelling and information extraction | News, Finance, Culture | Project site | CC-BY-4.0 | [EMNLP](https://aclanthology.org/2025.emnlp-main.1741/) | [Birzeit University](https://sina.birzeit.edu/relations/) |
| XRAG | 2025 | Question answering | News | Repository | CC-BY-NC-4.0 (release) | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.849.pdf) | [Hugging Face](https://huggingface.co/datasets/AmazonScience/XRAG) |
| Ar-APT | 2026 | Text classification | General, News, Web | Repository | Not stated | [Journal of Big Data](https://link.springer.com/article/10.1186/s40537-026-01492-8) | [GitHub](https://github.com/Saleh-Almohaimeed/Ar-APT) |
| AraLingBench | 2026 | Question answering | General | Stated, no location | Not stated | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.45/) | Not stated in the paper |
| AraREQ | 2026 | Text classification | Scientific, Other | Project site | Non-standard terms | [LREC](http://www.lrec-conf.org/proceedings/lrec2026/pdf/2026.lrec2026-1.553.pdf) | [Birzeit University](https://sina.birzeit.edu/ArReqConflicts/) |
| Double-Bench | 2026 | Question answering | Web, Wikipedia, Scientific, Other | Project site | CC-BY-NC-4.0 (release) | [AAAI](https://doi.org/10.1609/aaai.v40i39.40574) | [Project site](https://double-bench.github.io) |
| Global PIQA (Modern Standard Arabic section) | 2026 | Question answering | Culture, General | Repository | CC-BY-SA-4.0 | [NeurIPS, arXiv copy](https://arxiv.org/abs/2510.24081) | [Hugging Face](https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel) |
| Kaleidoscope | 2026 | Question answering | Educational | Repository | Apache-2.0 (release) | [ICLR](https://openreview.net/forum?id=zCYXhSy9UH) | [Hugging Face](https://hf.co/datasets/CohereForAI/kaleidoscope) |
| LAILA | 2026 | Text classification | Educational | Repository | Non-standard terms | [EACL](https://aclanthology.org/2026.eacl-long.142/) | [GitLab](https://gitlab.com/bigirqu/laila) |
| MAPS (Arabic section) | 2026 | General-purpose | General, Scientific, Other | Repository | CC-BY-4.0 (release) | [Findings of EACL](https://aclanthology.org/2026.findings-eacl.42/) | [Hugging Face](https://huggingface.co/datasets/Fujitsu-FRE/MAPS) |
| MAWARITH | 2026 | Question answering | Religious, Legal | Repository | Not stated | [arXiv](https://arxiv.org/abs/2603.07539) | [GitLab](https://gitlab.com/nlpresearcher/mawarith) |
| MedAraBench | 2026 | Question answering | Biomedical, Educational | Repository | Not stated | [ICLR](https://openreview.net/forum?id=1BXojAgNrg) | [GitHub](https://github.com/nyuad-cai/MedAraBench) |
| MirathQA | 2026 | Question answering | Religious, Legal, Educational | Repository | CC-BY-4.0 (release) | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [Mendeley Data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| MM-Eval | 2026 | Text classification | General, Other | Repository | CC-BY-SA | [ICLR](https://iclr.cc/virtual/2026/10012639) | [GitHub](https://github.com/guijinSON/MM-Eval) |
| MultiWikiQA | 2026 | Question answering | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [LREC](https://lrec.elra.info/lrec2026-main-499) | [Hugging Face](https://huggingface.co/datasets/alexandrainst/multi-wiki-qa) |
| Muradif | 2026 | Semantic analysis | General | Repository | CC-BY-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2026.findings-acl.1293.pdf) | [Project site](https://acr.ps/muradif) |
| Nahw | 2026 | Sequence labelling and information extraction | Educational | Repository | Apache-2.0 (release) | [EACL](https://aclanthology.org/2026.eacl-long.296.pdf) | [GitHub](https://github.com/qcri/nahw-arabic-grammar-benchmark/) |
| Poly-FEVER | 2026 | Text classification | General, Wikipedia, Scientific | Repository | Not stated | [Findings of EMNLP](https://aclanthology.org/2026.findings-emnlp.540/) | [Hugging Face](https://huggingface.co/datasets/HanzhiZhang/Poly-FEVER) |
| Root-Pattern Morphology Evaluation | 2026 | Sequence labelling and information extraction | General | Repository | MIT (release) | [LREC](https://aclanthology.org/2026.lrec-1.923/) | [GitHub](https://github.com/YaraAlakeel/morphems_without_borders) |
| SAHM | 2026 | Question answering | Religious, Finance, Educational | Repository | CC-BY-NC-4.0 | [ACL, arXiv copy](https://arxiv.org/pdf/2604.19098v2) | [Hugging Face](https://huggingface.co/SahmBenchmark) |
| Telco-GAIA | 2026 | Question answering | Web, Other | Repository | CC-BY-NC-4.0 (release) | [EMNLP Industry](https://aclanthology.org/2026.emnlp-industry.67/) | [Hugging Face](https://huggingface.co/datasets/kaust-generative-ai/telco-gaia) |

## Datasets with a stated reasoning objective

Reasoning is recorded as a capability flag, not as a task family (rule R3 of the codebook): it is set only when the paper explicitly states that the dataset assesses or trains reasoning. Each dataset below also appears in the role sections above.

| Dataset | Year | Role | Task | Reasoning type | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|
| TyDi QA | 2020 | Task-specific training, Evaluation benchmark | Question answering | Document-level (reasoning over long articles; primary tasks) | [TACL](https://aclanthology.org/2020.tacl-1.30/) | [GitHub](https://github.com/google-research-datasets/tydiqa) |
| ACQAD | 2022 | Task-specific training, Evaluation benchmark | Question answering | Multi-step | [HAL](https://hal.science/hal-03992129) | Not stated in the paper |
| XLEL-WD | 2022 | Task-specific training, Evaluation benchmark | Sequence labelling and information extraction | Temporal and spatial reasoning (stated as a requirement of the task; borderline under R3) | [MIA](https://aclanthology.org/2022.mia-1.5/) | [GitHub](https://github.com/adithya7/xlel-wd) |
| Arabic-ECQA / Arabic-OMCS | 2023 | Task-specific training | Machine translation | Commonsense | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-42430-4_43) | [GitHub](https://github.com/MohamedELGhaly/Arabic-ECQA) |
| ArabicMMLU | 2024 | Evaluation benchmark | Question answering | General 'reasoning and knowledge' (generic statement) | [Findings of ACL](https://aclanthology.org/2024.findings-acl.334/) | [GitHub](https://github.com/mbzuai-nlp/ArabicMMLU) |
| BiMed1.3M | 2024 | Instruction tuning | General-purpose | Medical | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.989/) | [GitHub](https://github.com/mbzuai-oryx/BiMediX) |
| 3LM | 2025 | Evaluation benchmark | Question answering | Scientific/STEM | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.4/) | [GitHub](https://github.com/tiiuae/3LM-benchmark) |
| ALARB | 2025 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.32/) | [Hugging Face](https://huggingface.co/datasets/HarethahMo/ALARB) |
| ArabCulture Commonsense | 2025 | Evaluation benchmark | Question answering | Commonsense | [ACL](https://aclanthology.org/2025.acl-long.380/) | [Hugging Face](https://huggingface.co/datasets/MBZUAI/ArabCulture) |
| ArabicSense | 2025 | Task-specific training, Evaluation benchmark | Text classification | Commonsense | [WACL](https://aclanthology.org/2025.wacl-1.1.pdf) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| AraTable | 2025 | Evaluation benchmark | Question answering | Mathematical | [arXiv](https://arxiv.org/abs/2507.18442) | [GitHub](https://github.com/rana-alshaikh/AraTable-Benchmark) |
| BenchMAX | 2025 | Evaluation benchmark | General-purpose | Mathematical | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.909.pdf) | [Hugging Face](https://huggingface.co/collections/LLaMAX/benchmax-674d7a815a57baf97b5539f4) |
| GATmath & GATLc | 2025 | Evaluation benchmark | Question answering | Mathematical | [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0329129#amendment-0) | [Kaggle](https://kaggle.com/datasets/c1adf50de06a2d0ecce0141840f602d4de7d838e81224d9a7fc2af4f357e216c) |
| M-RewardBench | 2025 | Evaluation benchmark | General-purpose | Inherited from RewardBench (math/code) | [ACL](https://aclanthology.org/2025.acl-long.3.pdf) | [Hugging Face](https://hf.co/datasets/CohereLabsCommunity/multilingual-reward-bench) |
| MCLM | 2025 | Evaluation benchmark | Question answering | Mathematical | [ACL](https://aclanthology.org/2025.acl-long.699/) | [GitHub](https://github.com/gauss5930/MCLM) |
| MedArabiQ | 2025 | Evaluation benchmark | Question answering | Medical | [MLHC (PMLR)](https://proceedings.mlr.press/v298/daoud25a.html) | [GitHub](https://github.com/nyuad-cai/MedArabiQ) |
| Pearl | 2025 | Instruction tuning, Evaluation benchmark | Question answering | Interpretive/cultural | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.1254/) | [GitHub](https://github.com/UBC-NLP/pearl) |
| SmolKalam | 2025 | Instruction tuning | General-purpose | Reasoning traces in SFT data | [arXiv](https://arxiv.org/abs/2511.18411) | [Hugging Face](https://huggingface.co/datasets/SultanR/smolkalam) |
| XRAG | 2025 | Evaluation benchmark | Question answering | Cross-document | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.849.pdf) | [Hugging Face](https://huggingface.co/datasets/AmazonScience/XRAG) |
| AraLingBench | 2026 | Evaluation benchmark | Question answering | Grammatical | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.45/) | Not stated in the paper |
| Double-Bench | 2026 | Evaluation benchmark | Question answering | Multi-step | [AAAI](https://doi.org/10.1609/aaai.v40i39.40574) | [Project site](https://double-bench.github.io) |
| Global PIQA (Modern Standard Arabic section) | 2026 | Evaluation benchmark | Question answering | Commonsense | [NeurIPS, arXiv copy](https://arxiv.org/abs/2510.24081) | [Hugging Face](https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel) |
| HALA | 2026 | Instruction tuning | General-purpose | Instruction content | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.32/) | [Hugging Face](https://huggingface.co/collections/hammh0a/hala) |
| Kaleidoscope | 2026 | Evaluation benchmark | Question answering | Interpretive/cultural | [ICLR](https://openreview.net/forum?id=zCYXhSy9UH) | [Hugging Face](https://hf.co/datasets/CohereForAI/kaleidoscope) |
| MAPS (Arabic section) | 2026 | Evaluation benchmark | General-purpose | Mathematical | [Findings of EACL](https://aclanthology.org/2026.findings-eacl.42/) | [Hugging Face](https://huggingface.co/datasets/Fujitsu-FRE/MAPS) |
| MAWARITH | 2026 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [arXiv](https://arxiv.org/abs/2603.07539) | [GitLab](https://gitlab.com/nlpresearcher/mawarith) |
| MirathQA | 2026 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [Mendeley Data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| SAHM | 2026 | Task-specific training, Evaluation benchmark | Question answering | Financial/Shariah | [ACL, arXiv copy](https://arxiv.org/pdf/2604.19098v2) | [Hugging Face](https://huggingface.co/SahmBenchmark) |
| Telco-GAIA | 2026 | Evaluation benchmark | Question answering | Multi-step | [EMNLP Industry](https://aclanthology.org/2026.emnlp-industry.67/) | [Hugging Face](https://huggingface.co/datasets/kaust-generative-ai/telco-gaia) |

## Data, code, and reproduction

`run_all.sh` regenerates, from `data/`, `provenance/`, and `logs/`, every statistic behind the numbers of the paper, the LaTeX tables and figures that the paper takes from generated files, the tables of the appendices and of the supplementary material, and this README; it then runs `scripts/check_paper_numbers.py`, which reads the numbers printed in the paper sources (`paper/*.tex`) and compares them with the regenerated statistics. The PRISMA counts are recomputed from the screening ledger by `scripts/prisma_counts.py`. The PRISMA diagram is drawn in the manuscript sources.

```bash
pip install -r requirements.txt
bash run_all.sh
```

The checker holds 127 checks, each anchored on a sentence of the paper; `run_all.sh` ends with `127 of 127 checks passed` when the paper and the data agree.

| Path | Content |
|---|---|
| `data/catalogue.json`, `data/catalogue.csv` | The coded catalogue, one record per row (174 records): codes, the extraction-sheet cells, the three access fields, the three variety questions, the size record, and the evidence that MSA is above 75 percent of the Arabic text (statement, counts, source rule, sample). The CSV is a flat view of the main codes. |
| `data/MSA_Survey_Workbook.xlsx` | The survey workbook: the screened records with their outcome and criterion, the included records with the extraction sheet, and the sheet Evidence with the IC2 evidence and the independent checks of every record. The sheets Evals, Resources, Models, and Apps belong to the team's wider survey workbook, from which the extraction sheet comes; this review does not use them. |
| `data/qc_sup.json`, `data/access_sup.json`, `data/origin_sup.json`, `data/sup_percode.json` | Supplementary code sets: quality-control practices; access, licence, and version classes; origin of the data; whether the source of the text is named concretely. |
| `data/channel.json`, `data/keymap.json`, `data/paper_links.json`, `data/paper_venues.json` | Publication channel, BibTeX keys, and the paper links and venue labels used on this page. |
| `provenance/reuse_edges.json` | The reuse network: each link with the reused resource, the reuse mode, the stated version, the location of the supporting passage (the passage itself where quoted), and `verification` (`verified` for every link). |
| `provenance/upstream_links.json`, `provenance/reuse_status_by_record.json` | Paper and data addresses of the upstream resources, keyed like the links (`resource_key`; not every resource has an entry); per record, verified reuse link(s) or no reuse link. |
| `codebook/codebook.md` | Field dictionary and coding rules. |
| `logs/ledger_records.csv` | The screening ledger: one row per identified record with its route, stage, criterion, duplicate grouping, catalogue record, and reading note. `scripts/prisma_counts.py` recomputes the PRISMA flow from it. |
| `logs/change_log.json`, `logs/change_log_2026-12-13.json`, `logs/change_log_2026-12-14.json`, `logs/change_log_2026-12-29.json` | The changes made to recorded values during verification, each with the record, the field, the old and new value, the basis, and the date: the record-level audit of November 2026 (`change_log.json`) and the checks of December 2026. The logs list changes to values; the records added or removed by screening are in the ledger. |
| `scripts/` | Analysis scripts (`rq1.py` to `rq5.py`, `reftables.py`, `completeness.py`, `sensitivity.py`, `insights.py`, `sample_stats.py`, `catalogue.py`, `appendix_sup.py`, `excluded_table.py`, `readiness_table.py`, `role_profiles.py`, `tables_compact.py`, `prisma_counts.py`; shared definitions in `msa_common.py`), `check_paper_numbers.py`, and `make_readme.py`. |
| `outputs/` | The generated statistics, the generated LaTeX tables, and the results figures as used in the paper. |
| `paper/` | The manuscript sources (elsarticle template): `main.tex` with its three appendices, and `supplementary.tex` with the records excluded at full text and the PRISMA 2020 checklist. The appendix and supplementary tables are the generated files of `outputs/` with their labels and column widths adapted to the template; the body tables are their compact forms. |

## Licence and citation

Code: MIT. Catalogue, codebook, logs, and documentation: CC BY 4.0. The supporting passages are short quotations from the cited papers and remain under their authors' copyright. To add a dataset or report an error, please open an issue.

Please cite the paper (see `CITATION.cff`). The repository is archived on Zenodo: [10.5281/zenodo.25166391](https://doi.org/10.5281/zenodo.25166391) (all versions; this is version 3.2; the DOI of each version is listed on the Zenodo page). The publication details of the paper will be added to `CITATION.cff` once available.
