# MSA Datasets

A curated list of **Modern Standard Arabic (MSA) datasets** from the foundation-model era (2020-2026), organised by their role in the model lifecycle, together with the data and code behind the list.

This repository accompanies the systematic review **"Modern Standard Arabic Datasets in the Foundation-Model Era: A Systematic Review across the Data Lifecycle"** by Serry Sibaee, Hasan Akhras, Adel Ammar, and Wadii Boulila (Robotics and Internet of Things Laboratory, Prince Sultan University), 2026. Paper link: to be added.

The list covers **135 papers**. Each dataset is described by its task, domain, access, and licence as stated by its paper or observed at its release on 3 November 2026. A dataset with two roles appears under both. Datasets whose paper explicitly states a reasoning objective carry the tag `reasoning` and are listed together in a [separate section](#datasets-with-a-stated-reasoning-objective).

## Contents

- [Pre-training corpora](#pre-training-corpora) (15)
- [Instruction-tuning data](#instruction-tuning-data) (7)
- [Task-specific training data](#task-specific-training-data) (71)
- [Evaluation benchmarks](#evaluation-benchmarks) (72)
- [Datasets with a stated reasoning objective](#datasets-with-a-stated-reasoning-objective) (23)
- [Data, code, and reproduction](#data-code-and-reproduction)
- [Licence and citation](#licence-and-citation)

## Pre-training corpora

| Dataset | Year | Task | Domain | Access | Licence | Paper | Data |
|---|---|---|---|---|---|---|---|
| CC100-Arabic | 2020 | General-purpose | Web | Not reported | Not stated | [paper](https://aclanthology.org/2020.acl-main.747/) |  |
| COVID-19 Arabic Twitter Dataset | 2020 | General-purpose | Social media, Biomedical | Repository | CC-BY-NC-SA-4.0 (release) | [paper](https://arxiv.org/abs/2004.04315) | [data](https://github.com/SarahAlqurashi/COVID-19-Arabic-Tweets-Dataset) |
| ArabicText-2022 | 2022 | General-purpose | News, Web, Social media, Wikipedia | Restricted | Non-standard terms | [paper](https://data.baai.ac.cn/details/ArabicText-2022) | [data](https://data.baai.ac.cn/details/ArabicText-2022) |
| BigScience ROOTS Corpus | 2022 | General-purpose | General, Web, Wikipedia | Restricted | Non-standard terms | [paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/ce9e92e3de2372a4b93353eb7f3dc0bd-Abstract.html) | [data](https://hf.co/bigscience-data) |
| Fatwaset | 2023 | General-purpose | Religious, Legal | Repository | Not stated | [paper](https://www.mdpi.com/2306-5729/8/10/155) | [data](https://github.com/ohoud/Fatwaset.git) |
| 101 Billion Arabic Words Dataset | 2024 | General-purpose | Web | Repository | APACHE-2.0 | [paper](https://arxiv.org/abs/2405.01590) | [data](https://huggingface.co/datasets/ClusterlabAi/101_billion_arabic_words_dataset) |
| AMINA | 2024 | General-purpose | News | Repository | Not stated | [paper](https://link.springer.com/article/10.1007/s00521-024-10277-0) | [data](https://huggingface.co/datasets/MohamedZayton/AMINA) |
| Arabic Books and Research Dataset | 2024 | General-purpose | Literature, Religious, Scientific | Repository | MIT (release) | [paper](https://huggingface.co/datasets/riotu-lab/Arabic-books-and-research-dataset) | [data](https://huggingface.co/datasets/riotu-lab/Arabic-books-and-research-dataset) |
| ArabicWeb24 | 2024 | General-purpose | Web | Restricted | ODC-BY | [paper](https://huggingface.co/datasets/lightonai/ArabicWeb24) | [data](https://huggingface.co/datasets/lightonai/ArabicWeb24) |
| CulturaX | 2024 | General-purpose | Web | Restricted | Non-standard terms | [paper](https://aclanthology.org/2024.lrec-main.377/) | [data](https://huggingface.co/datasets/uonlp/CulturaX) |
| FineWeb-Edu-Ar | 2024 | General-purpose | Web, Educational | Restricted | CC-BY-NC-4.0 | [paper](https://arxiv.org/abs/2411.06402) | [data](https://huggingface.co/datasets/kaust-generative-ai/fineweb-edu-ar) |
| ArabicWeb-Edu (seed set) | 2025 | General-purpose | Web, Educational | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2025.arabicnlp-main.36/) |  |
| AraMix | 2025 | General-purpose | Web | Repository | Non-standard terms | [paper](https://arxiv.org/abs/2512.18834) | [data](https://huggingface.co/datasets/AdaMLLab/AraMix) |
| FineWeb-2 (Arabic section) | 2025 | General-purpose | Web | Repository | ODC-BY | [paper](https://arxiv.org/abs/2506.20920) | [data](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) |
| PolyNews | 2025 | General-purpose | News | Repository | CC-BY-NC-4.0 (release) | [paper](https://doi.org/10.1007/978-3-031-88711-6_8) | [data](https://huggingface.co/datasets/aiana94/polynews) |

## Instruction-tuning data

| Dataset | Year | Task | Domain | Access | Licence | Paper | Data |
|---|---|---|---|---|---|---|---|
| Aya Dataset | 2024 | General-purpose | General, Culture | Repository | APACHE-2.0 | [paper](https://aclanthology.org/2024.acl-long.620/) | [data](https://hf.co/datasets/CohereForAI/aya_dataset) |
| BiMed1.3M [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2024 | General-purpose | Biomedical | Repository | CC-BY-NC-SA-4.0 (release) | [paper](https://aclanthology.org/2024.findings-emnlp.989/) | [data](https://github.com/mbzuai-oryx/BiMediX) |
| Gazelle | 2024 | General-purpose | General, Educational | Not reported | Not stated | [paper](https://aclanthology.org/2024.findings-emnlp.941/) |  |
| InstAr-500k | 2024 | General-purpose | General | Not reported | Not stated | [paper](https://arxiv.org/abs/2407.02147) |  |
| CARE | 2025 | General-purpose | Culture | Repository | MIT (release) | [paper](https://aclanthology.org/2025.emnlp-main.1669.pdf) | [data](https://github.com/Guochry/CARE) |
| SmolKalam [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | General-purpose | General, Scientific | Restricted | Not stated | [paper](https://arxiv.org/abs/2511.18411) |  |
| HALA [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | General-purpose | General | Repository | CC-BY-NC-4.0 (release) | [paper](https://aclanthology.org/2026.abjadnlp-1.32/) | [data](https://huggingface.co/collections/hammh0a/hala) |

## Task-specific training data

| Dataset | Year | Task | Domain | Access | Licence | Paper | Data |
|---|---|---|---|---|---|---|---|
| Arabic Commonsense Explanation | 2020 | Question answering | General | Repository | CC-BY-SA-4.0 | [paper](https://arxiv.org/abs/2012.10251) | [data](https://github.com/msmadi/) |
| Arabic Empathetic Chatbot Dataset | 2020 | General-purpose | General | Repository | Not stated | [paper](https://aclanthology.org/2020.wanlp-1.6/) | [data](https://github.com/aub-mind/Arabic-Empathetic-Chatbot) |
| Arabic Readability Lexicon | 2020 | Text classification | General, News, Literature | Restricted | Non-standard terms | [paper](https://aclanthology.org/2020.lrec-1.373/) | [data](http://resources.camel-lab.com/) |
| Arabic Stance & Claim Veriﬁcation Corpus | 2020 | Text classification | News | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2020.fever-1.2/) | [data](https://github.com/latynt/ans) |
| Arabic-English STS Dataset | 2020 | Semantic analysis | General | Not reported | Not stated | [paper](https://link.springer.com/chapter/10.1007/978-981-15-1465-4_52) |  |
| SNAD | 2020 | Text classification | News | Stated, no location | Not stated | [paper](https://link.springer.com/chapter/10.1007/978-3-030-55180-3_47) |  |
| ANT Corpus v2.1 | 2021 | Summarization | News | Repository | Not stated | [paper](https://link.springer.com/article/10.1007/s13369-020-05258-z) | [data](https://antcorpus.github.io/) |
| I3rab | 2021 | Sequence labelling / IE | News | Not reported | Not stated | [paper](https://dl.acm.org/doi/10.1145/3472295) |  |
| APGC v2.0 | 2022 | Sequence labelling / IE | Other | Restricted | Non-standard terms | [paper](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.199.pdf) | [data](http://resources.camel-lab.com/) |
| ArMATH | 2022 | Question answering | Educational | Repository | Not stated | [paper](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.37.pdf) | [data](https://github.com/reem-codes/ArMATH) |
| ArMIS | 2022 | Text classification | Social media | Stated, no location | Not stated | [paper](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.244.pdf) |  |
| CamelTB | 2022 | Sequence labelling / IE | General, News, Literature, Religious, Educational | Restricted | Not stated | [paper](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.286.pdf) | [data](http://treebank.camel-lab.com/) |
| CAraNER | 2022 | Sequence labelling / IE | News | Repository | Not stated | [paper](https://aclanthology.org/2022.wanlp-1.1/) | [data](https://github.com/kacst-ncdaai/caraner) |
| LACAL | 2022 | Sequence labelling / IE | General | Not reported | Not stated | [paper](https://link.springer.com/chapter/10.1007/978-3-031-14748-7_12) |  |
| SPIRAL | 2022 | Sequence labelling / IE | General | Restricted | Not stated | [paper](https://link.springer.com/chapter/10.1007/978-3-031-08277-1_21) |  |
| WikiMulti | 2022 | Summarization | Wikipedia | Repository | CC-BY-SA-3.0 | [paper](https://link.springer.com/chapter/10.1007/978-3-031-23372-2_6) | [data](https://github.com/tikhonovpavel/wikimulti) |
| Wojood | 2022 | Sequence labelling / IE | General, Web, Social media, Other | Restricted | Not stated | [paper](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.387.pdf) | [data](https://ontology.birzeit.edu/wojood) |
| ZAEBUC | 2022 | Sequence labelling / IE | Educational | Restricted | Not stated | [paper](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.9.pdf) | [data](http://www.zaebuc.org) |
| AGS | 2023 | Summarization | News, Wikipedia | Repository | CC-BY-NC-4.0 (release) | [paper](https://ieeexplore.ieee.org/document/10441794) | [data](https://huggingface.co/datasets/FahdSeddik/AGS-Corpus) |
| Arabic-ECQA / Arabic-OMCS [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2023 | Machine translation | General | Repository | CDLA-SHARING-1.0 | [paper](https://link.springer.com/chapter/10.1007/978-3-031-42430-4_43) | [data](https://github.com/MohamedELGhaly/Arabic-ECQA) |
| ArBNTopic | 2023 | Text classification | News, Literature | Repository | Not stated | [paper](https://aclanthology.org/2023.arabicnlp-1.32.pdf) | [data](https://huggingface.co/datasets/dru-ac/ArBNTopic) |
| ArTrivia | 2023 | Question answering | General, Wikipedia | Repository | Not stated | [paper](https://aclanthology.org/2023.arabicnlp-1.17.pdf) | [data](https://github.com/salrowili/ArTrivia) |
| CASAD | 2023 | Text classification | Literature | Restricted | Not stated | [paper](https://link.springer.com/article/10.1007/s11063-022-11111-1) |  |
| LANS | 2023 | Summarization | News | Restricted | Not stated | [paper](https://aclanthology.org/2023.arabicnlp-1.8.pdf) |  |
| AFTD Corpus | 2024 | Text classification | General, Web | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2024.arabicnlp-1.29/) | [data](https://huggingface.co/datasets/zeydferhat/functional_text_dimensions_for_arabic_text_classification) |
| AMINA | 2024 | General-purpose | News | Repository | Not stated | [paper](https://link.springer.com/article/10.1007/s00521-024-10277-0) | [data](https://huggingface.co/datasets/MohamedZayton/AMINA) |
| AR-AES | 2024 | Text classification | Educational | Repository | Not stated | [paper](https://arxiv.org/abs/2407.11212) | [data](https://osf.io/dp2nh) |
| ArabicaQA | 2024 | Question answering | Wikipedia | Repository | MIT (release) | [paper](https://dl.acm.org/doi/10.1145/3626772.3657889) | [data](https://github.com/DataScienceUIBK/ArabicaQA) |
| ArEntail | 2024 | Semantic analysis | News | Paper page only | Not stated | [paper](https://link.springer.com/article/10.1007/s10579-024-09731-1) |  |
| ArQuAD | 2024 | Question answering | Wikipedia | Repository | Non-standard terms | [paper](https://link.springer.com/article/10.1007/s12559-024-10248-6) | [data](https://github.com/RashaMObeidat/ArQuAD) |
| ArSRED | 2024 | Sequence labelling / IE | General, Wikipedia | Not reported | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.6/) |  |
| AuRED | 2024 | Text classification | Social media | Repository | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.3/) | [data](https://github.com/Fatima-Haouari/AuRED) |
| Coptic MT Corpus | 2024 | Machine translation | Religious | Repository | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.25/) | [data](https://github.com/UBC-NLP/copticmt) |
| Event-Arguments Corpus | 2024 | Sequence labelling / IE | General, News | Restricted | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.26/) | [data](https://sina.birzeit.edu/wojood) |
| FigNews 2024 (Sina) | 2024 | Text classification | Social media | Project site | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.69/) | [data](https://sina.birzeit.edu/fada) |
| HumVI | 2024 | Text classification | News, Other | Repository | MIT (release) | [paper](https://aclanthology.org/2024.findings-emnlp.743/) | [data](https://github.com/dataminr-ai/humvi-dataset) |
| MentalQA | 2024 | Text classification | Biomedical | Repository | MIT (release) | [paper](https://ieeexplore.ieee.org/document/10600466) |  |
| MultiMUC | 2024 | Sequence labelling / IE | News | Repository | MIT (release) | [paper](https://aclanthology.org/2024.eacl-long.21/) | [data](https://github.com/wgantt/multimuc) |
| PARSEME-AR | 2024 | Sequence labelling / IE | News | Repository | CC-BY-4.0 (release) | [paper](https://link.springer.com/article/10.1007/s10579-024-09763-7) | [data](https://gitlab.com/parseme/parseme_corpus_ar) |
| SAMER Corpus | 2024 | Sequence labelling / IE | Literature | Restricted | Non-standard terms | [paper](https://aclanthology.org/2024.lrec-main.1398/) | [data](http://samer.camel-lab.com/) |
| Wikidata Demographic Dataset | 2024 | Text classification | Social media, Wikipedia | Project site | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.1/) | [data](https://alt.qcri.org/resources/WikidataDemographics.zip) |
| ALARB [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | Legal | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2025.arabicnlp-main.32/) |  |
| ArabGEC synthetic data | 2025 | Sequence labelling / IE | News | Repository | Not stated | [paper](https://arxiv.org/abs/2502.05312) | [data](https://github.com/Ahlam-alrehili/ArabGEC) |
| Arabic AES Synthetic Dataset | 2025 | Text classification | Educational | Repository | Not stated | [paper](https://aclanthology.org/2025.bea-1.40/) | [data](https://github.com/mbzuai-nlp/arabic-aes-bea25) |
| Arabic AI Fingerprint (Detection Dataset) | 2025 | Text classification | Social media, Scientific | Repository | Not stated | [paper](https://arxiv.org/abs/2505.23276) | [data](https://huggingface.co/datasets/KFUPM-JRCAI/arabic-generated-abstracts) |
| Arabic Short-Text Dataset for Sentiment Analysis of Tourism and Leisure Events | 2025 | Text classification | Social media, Other | Repository | Not stated | [paper](https://onlinelibrary.wiley.com/doi/10.1111/exsy.70030) | [data](https://github.com/sbasabain/SAtour-A-dataset-with-Zero-shot-automatic-labelling-for-Arabic-short-text-Sentiment-Analysis.git) |
| Arabic-Clue-Instruct | 2025 | General-purpose | Wikipedia, Educational | Repository | Not stated | [paper](https://aclanthology.org/2025.loreslm-1.36/) | [data](https://huggingface.co/datasets/Kamyar-zeinalipour/Arabic-Clue-Instruct) |
| ArabicSense [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Text classification | General, Wikipedia, Culture | Repository | MIT (release) | [paper](https://aclanthology.org/2025.wacl-1.1.pdf) | [data](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| AraEventCoref | 2025 | Sequence labelling / IE | News | Repository | APACHE-2.0 (release) | [paper](https://dl.acm.org/doi/epdf/10.1145/3743047) | [data](https://huggingface.co/datasets/AldawsariNLP/AraEventCoref) |
| ARAFA | 2025 | Text classification | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [paper](https://www.researchsquare.com/article/rs-7335564/v1) | [data](https://zenodo.org/records/15020544) |
| AraFinNews | 2025 | Summarization | News, Finance | Repository | CC-BY-NC-4.0 (release) | [paper](https://arxiv.org/abs/2511.01265) | [data](https://github.com/ArabicNLP-UK/AraFinNews) |
| BAREC | 2025 | Text classification | General, Literature, Educational | Project site | CC-BY-SA-4.0 (release) | [paper](https://aclanthology.org/2025.findings-acl.842/) | [data](http://barec.camel-lab.com) |
| DEAST | 2025 | Machine translation | Scientific, Educational | Repository | CC-BY-4.0 (release) | [paper](https://www.sciencedirect.com/science/article/pii/S2352340925010947) | [data](https://doi.org/10.5281/zenodo.17754563) |
| Diwan | 2025 | Text classification | Literature | Paper page only | Non-standard terms | [paper](https://ieeexplore.ieee.org/document/10925379/authors#authors) |  |
| DocHPLT | 2025 | Machine translation | Web | Repository | CC0-1.0 (release) | [paper](https://aclanthology.org/2025.wmt-1.17/) | [data](https://huggingface.co/datasets/HPLT/DocHPLT) |
| EverGreenQA | 2025 | Text classification | General | Repository | MIT | [paper](https://aclanthology.org/2025.emnlp-main.434.pdf) | [data](https://github.com/s-nlp/Evergreen) |
| Jordanian Laws QA | 2025 | Question answering | Legal | Repository | MIT (release) | [paper](https://ieeexplore.ieee.org/document/11013375/) | [data](https://github.com/msfasha/Research-Resources/tree/main/ArabicLegalLLM) |
| Ma’aks | 2025 | Machine translation | General | Repository | Not stated | [paper](https://www.researchgate.net/publication/394575152_Ma'aks_manually-curated_parallel_dataset_for_Arabic_text_sentiment_swap) | [data](https://github.com/sabudalfa/ArabicTextSentimentSwap) |
| PalmX 2025 | 2025 | Question answering | Web, Religious, Culture | Restricted | Non-standard terms | [paper](https://aclanthology.org/2025.arabicnlp-sharedtasks.107.pdf) | [data](https://github.com/UBC-NLP/palmx_2025) |
| PsiloQA | 2025 | Sequence labelling / IE | General, Wikipedia | Repository | CC-BY-4.0 | [paper](https://aclanthology.org/2025.findings-emnlp.626.pdf) | [data](https://github.com/s-nlp/psiloqa) |
| Sadeed | 2025 | Sequence labelling / IE | General, News, Web | Restricted | Non-standard terms | [paper](https://arxiv.org/abs/2504.21635) | [data](https://huggingface.co/datasets/Misraj/Sadeed_Tashkeela) |
| ThatiAR | 2025 | Text classification | News | Stated, no location | Not stated | [paper](https://doi.org/10.1609/icwsm.v19i1.35960) |  |
| Tibyan Corpus | 2025 | Sequence labelling / IE | General, Educational | Repository | CC-BY-4.0 (release) | [paper](https://doi.org/10.7717/peerj-cs.2724) | [data](https://doi.org/10.5281/zenodo.14623621) |
| WojoodRelations | 2025 | Sequence labelling / IE | News, Finance, Culture | Restricted | CC-BY-4.0 | [paper](https://aclanthology.org/2025.emnlp-main.1741/) | [data](https://sina.birzeit.edu/relations/) |
| ArabiCCR | 2026 | Text classification | Legal | Repository | CC-BY-4.0 (release) | [paper](https://pdf.sciencedirectassets.com/311593/1-s2.0-S2352340926X20029/1-s2.0-S2352340926003963/main.pdf?X-Amz-Security-Token=IQoJb3JpZ2luX2VjEIL%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJGMEQCIEu3FDA7j3%2BJKNRy0g35NUGXVXSqSoEbr%2FctChlPf9WDAiA%2BJBL%2B5cRxvx%2BC82JPMjr5jzJFMhtz82v7VpVFkNC2%2FSqzBQhLEAUaDDA1OTAwMzU0Njg2NSIMVjb8VAWVGJ0zqUmuKpAFVkZ7i0TOayoBdhltz0cwqLkbFZePvyCDlV4q%2B6rqpRMgsOKirB8PscXp79pwGAXrsRTxrtsOm1FTpicbjecV5T1bZy0kcDL9GaEewrcryafC5kAsgDjGuEK%2BIQVWEdhpI9RJkGdwG6Kpe6RHHKQeQGC8R%2FrUqksAoOFdOC2J6tZ6yq0S%2FjLW1Xw3QSUfV%2BwzSV95NxAv2AR2fIUJj%2Ft8GrnKpdZIAaPBEWWVLP0ZRWEP9medivdeVZEHh%2BUBqkwfum%2BUoF39qJcT6AKnQAaLuHMWui5dMasj608EF71AHyAoB%2Fr1Xdn5ZFhw%2BC5gPGEEsqEYL1jgbBN5myFDZOpLJmbJhydwhnTgoFkX6U82ExPYSyq1MB2UVkAzD05WwJoeN2MGUwt1gcRCCSXkFCvBxViAViU%2F2KJ0Cjl%2BYP6VL1vrFH%2B8DIG0U7WOnnnG4LTQ6VOmDKoscB9%2B2B44%2FMjr184sHI9vW0gED0hZ765WB7KmORti%2FWYPWiBlVZ61ZRUuJXPaWhXnRVscDHafC7tRnQ2TrtR4pvqMXrN3P25fnlJ%2FOuKmFMKAS24ufUhZaGYZttpFozKCB8AaBz%2BYr9allD6D%2FMG4o2ofM7XqIYSok0aFi161kh9uDwF3VYZuh7mWEmrGktfKePHhlr5HClUBPEW8hYwCLBOqYhSM23eRGRmId4z74Pay9j%2BPzcW05FoIgTnuzhvd4owaK2AGlzvoSqLbaw%2BDXiTS%2B%2Bc5G9vI2XE%2FQIWwDbSNn%2BGkpN6lUFu4CtStfZhiL47gQfUO%2BHJJV5E6KV2WxEpmSTEQKzhFzQ9JjcvC8ElmaiShTaXJKXiGLgnLQFBUO73xAurBC4U0801v%2FV4CMzwO19x5Un0Zkh4wy5mN1AY6sgH%2Fudsg08ug1eq5i59YgEQxNn10s92dASWRHEvcU3O9sFhi6yCAEorFakcDACcWuS7DnTepWRNwHj57Eynr8A3WYZcvfA0TjPewFYgJkkqN0YXNvBJU9Ns3kyn02cnPQ5mZ%2FRw%2Ff68yrtpaGrUfq1NX8BQNBF%2Bs5ig%2FuzgDbQSmzn%2FhQui6bvhm8K1Ha9E9%2Fypa1HohP81sDXcsVW0gdbyyyqnUDAB7LoqZmuDhDHZv6gIt&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Date=20260817T183621Z&X-Amz-SignedHeaders=host&X-Amz-Expires=300&X-Amz-Credential=ASIAQ3PHCVTYWBLURW7X%2F20260817%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Signature=31a1b68156650f8a0924ca6a60dc3cca056883ad4dc31169c7c38eafc6758efb&hash=07f5d83daa48c1e0b24d4d0a024afa81fcf5cb43edc33804e4f3c3fb6cf2c7c8&host=68042c943591013ac2b2430a89b270f6af2c76d8dfd086a07176afe7c76c2c61&pii=S2352340926003963&tid=spdf-931b8ba9-36f9-48d0-bd11-6bbe046324df&sid=f4a7e0c97e5fb841598a086971f8d05e9502gxrqa&type=client&tsoh=d3d3LnNjaWVuY2VkaXJlY3QuY29t&rh=d3d3LnNjaWVuY2VkaXJlY3QuY29t&ua=090406530503005c01560a&rr=a2cac8a8e8975276&cc=sa) | [data](https://data.mendeley.com/datasets/np538c95yy/2) |
| Legal Case Documents (ALCD) | 2026 | Text classification | Legal | Repository | ODBL (release) | [paper](https://doi.org/10.1016/j.dib.2025.112429) | [data](https://doi.org/10.34740/KAGGLE/DSV/10529826) |
| MAWARITH [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Religious, Legal | Repository | Not stated | [paper](https://arxiv.org/abs/2603.07539) | [data](https://gitlab.com/nlpresearcher/mawarith) |
| MedAraBench | 2026 | Question answering | Biomedical, Educational | Repository | Not stated | [paper](https://openreview.net/forum?id=1BXojAgNrg) | [data](https://github.com/nyuad-cai/MedAraBench) |
| MirathQA [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Religious, Legal, Educational | Repository | CC-BY-4.0 (release) | [paper](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| QurSci-Onto | 2026 | Semantic analysis | Religious, Scientific | Repository | CC-BY-NC-4.0 (release) | [paper](https://aclanthology.org/2026.abjadnlp-1.22.pdf) | [data](https://github.com/Ebad-urRehman/QurSci-Onto) |
| SAHM [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Religious, Finance, Educational | Repository | CC-BY-NC-4.0 | [paper](https://arxiv.org/pdf/2604.19098v2) | [data](https://huggingface.co/SahmBenchmark) |

## Evaluation benchmarks

| Dataset | Year | Task | Domain | Access | Licence | Paper | Data |
|---|---|---|---|---|---|---|---|
| AR-ASAG | 2020 | Text classification | Educational, Other | Stated, no location | Not stated | [paper](https://aclanthology.org/2020.lrec-1.321/) |  |
| Arabic Commonsense Explanation | 2020 | Question answering | General | Repository | CC-BY-SA-4.0 | [paper](https://arxiv.org/abs/2012.10251) | [data](https://github.com/msmadi/) |
| JUPlag | 2020 | Text classification | Scientific, Educational | Restricted | Not stated | [paper](https://link.springer.com/article/10.1186/s41239-019-0174-x) |  |
| ARCOQ | 2023 | Semantic analysis | General, Educational | Repository | Not stated | [paper](https://arxiv.org/abs/2310.14384) | [data](https://github.com/SandraRizkallah/ARCOQ-dataset) |
| SALMA | 2023 | Sequence labelling / IE | General, News | Restricted | Non-standard terms | [paper](https://aclanthology.org/2023.arabicnlp-1.29.pdf) | [data](https://sina.birzeit.edu/salma/) |
| AFTD Corpus | 2024 | Text classification | General, Web | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2024.arabicnlp-1.29/) | [data](https://huggingface.co/datasets/zeydferhat/functional_text_dimensions_for_arabic_text_classification) |
| AR-AES | 2024 | Text classification | Educational | Repository | Not stated | [paper](https://arxiv.org/abs/2407.11212) | [data](https://osf.io/dp2nh) |
| ArabicaQA | 2024 | Question answering | Wikipedia | Repository | MIT (release) | [paper](https://dl.acm.org/doi/10.1145/3626772.3657889) | [data](https://github.com/DataScienceUIBK/ArabicaQA) |
| AraLexSubD Fin | 2024 | Semantic analysis | General, Literature, Religious, Biomedical, Finance | Repository | Not stated | [paper](https://www.mdpi.com/2306-5729/9/8/98) | [data](https://github.com/karajah2024/Arabic-Lexical-Substitution.git) |
| AraSTEM | 2024 | Question answering | Biomedical, Scientific, Educational | Stated, no location | Not stated | [paper](https://arxiv.org/abs/2501.00559) |  |
| ArQuAD | 2024 | Question answering | Wikipedia | Repository | Non-standard terms | [paper](https://link.springer.com/article/10.1007/s12559-024-10248-6) | [data](https://github.com/RashaMObeidat/ArQuAD) |
| AuRED | 2024 | Text classification | Social media | Repository | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.3/) | [data](https://github.com/Fatima-Haouari/AuRED) |
| Event-Arguments Corpus | 2024 | Sequence labelling / IE | General, News | Restricted | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.26/) | [data](https://sina.birzeit.edu/wojood) |
| Gazelle | 2024 | General-purpose | General, Educational | Not reported | Not stated | [paper](https://aclanthology.org/2024.findings-emnlp.941/) |  |
| HumVI | 2024 | Text classification | News, Other | Repository | MIT (release) | [paper](https://aclanthology.org/2024.findings-emnlp.743/) | [data](https://github.com/dataminr-ai/humvi-dataset) |
| MultiMUC | 2024 | Sequence labelling / IE | News | Repository | MIT (release) | [paper](https://aclanthology.org/2024.eacl-long.21/) | [data](https://github.com/wgantt/multimuc) |
| PARSEME-AR | 2024 | Sequence labelling / IE | News | Repository | CC-BY-4.0 (release) | [paper](https://link.springer.com/article/10.1007/s10579-024-09763-7) | [data](https://gitlab.com/parseme/parseme_corpus_ar) |
| Wikidata Demographic Dataset | 2024 | Text classification | Social media, Wikipedia | Project site | Not stated | [paper](https://aclanthology.org/2024.arabicnlp-1.1/) | [data](https://alt.qcri.org/resources/WikidataDemographics.zip) |
| Wild2MaxDiacs / WikiNewsMaxDiacs | 2024 | Sequence labelling / IE | General, News, Literature, Legal, Other | Repository | CC-BY-SA-4.0 (release) | [paper](https://aclanthology.org/2024.acl-long.792/) | [data](https://github.com/CAMeL-Lab/wild_diacritics) |
| 3LM [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | Scientific, Educational, Other | Repository | Non-standard terms | [paper](https://aclanthology.org/2025.arabicnlp-main.4/) | [data](https://github.com/tiiuae/3LM-benchmark) |
| ADMD (Arabic Depth Mini Dataset) | 2025 | Question answering | General, Religious, Scientific, Culture | Stated, no location | Not stated | [paper](https://arxiv.org/abs/2506.01920) |  |
| ALARB [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | Legal | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2025.arabicnlp-main.32/) |  |
| ArabCulture Commonsense [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | Culture | Repository | CC-BY-NC-SA-4.0 (release) | [paper](https://aclanthology.org/2025.acl-long.380/) | [data](https://huggingface.co/datasets/MBZUAI/ArabCulture) |
| Arabic LLM Safeguard Dataset | 2025 | General-purpose | Culture, Other | Repository | Not stated | [paper](https://aclanthology.org/2025.naacl-long.285/) | [data](https://github.com/mbzuai-nlp/Arabic_safety_evaluation) |
| ArabicSense [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Text classification | General, Wikipedia, Culture | Repository | MIT (release) | [paper](https://aclanthology.org/2025.wacl-1.1.pdf) | [data](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| AraEventCoref | 2025 | Sequence labelling / IE | News | Repository | APACHE-2.0 (release) | [paper](https://dl.acm.org/doi/epdf/10.1145/3743047) | [data](https://huggingface.co/datasets/AldawsariNLP/AraEventCoref) |
| ARAFA | 2025 | Text classification | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [paper](https://www.researchsquare.com/article/rs-7335564/v1) | [data](https://zenodo.org/records/15020544) |
| AraFinNews | 2025 | Summarization | News, Finance | Repository | CC-BY-NC-4.0 (release) | [paper](https://arxiv.org/abs/2511.01265) | [data](https://github.com/ArabicNLP-UK/AraFinNews) |
| AraHalluEval | 2025 | Question answering | General | Stated, no location | Not stated | [paper](https://aclanthology.org/2025.arabicnlp-main.12.pdf) |  |
| AraTable [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | General, Wikipedia, Other | Repository | CC0-1.0 (release) | [paper](https://arxiv.org/abs/2507.18442) | [data](https://github.com/rana-alshaikh/AraTable-Benchmark) |
| BAREC | 2025 | Text classification | General, Literature, Educational | Project site | CC-BY-SA-4.0 (release) | [paper](https://aclanthology.org/2025.findings-acl.842/) | [data](http://barec.camel-lab.com) |
| BenchMAX [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | General-purpose | General, Scientific, Other | Repository | CC-BY-4.0 (release) | [paper](https://aclanthology.org/2025.findings-emnlp.909.pdf) | [data](https://huggingface.co/collections/LLaMAX/benchmax-674d7a815a57baf97b5539f4) |
| BordIRLines | 2025 | Question answering | Wikipedia, Other | Repository | MIT (release) | [paper](https://aclanthology.org/2025.findings-acl.219.pdf) | [data](https://huggingface.co/datasets/borderlines/bordirlines) |
| CaLMQA | 2025 | Question answering | Web, Social media, Culture | Repository | MIT | [paper](https://aclanthology.org/2025.acl-long.578.pdf) | [data](https://github.com/2015aroras/CaLMQA) |
| CARE | 2025 | General-purpose | Culture | Repository | MIT (release) | [paper](https://aclanthology.org/2025.emnlp-main.1669.pdf) | [data](https://github.com/Guochry/CARE) |
| EverGreenQA | 2025 | Text classification | General | Repository | MIT | [paper](https://aclanthology.org/2025.emnlp-main.434.pdf) | [data](https://github.com/s-nlp/Evergreen) |
| Fann or Flop [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Semantic analysis | Literature | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2025.emnlp-main.1023/) | [data](https://huggingface.co/datasets/omkarthawakar/FannOrFlop) |
| Fleurs-SLU | 2025 | Text classification | Wikipedia, Other | Repository | CC-BY-SA-4.0 (release) | [paper](https://openreview.net/forum?id=Tqj3fYqhwS) |  |
| GATmath & GATLc [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | Educational | Repository | Not stated | [paper](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0329129#amendment-0) | [data](https://kaggle.com/datasets/c1adf50de06a2d0ecce0141840f602d4de7d838e81224d9a7fc2af4f357e216c) |
| Global MMLU | 2025 | Question answering | General, Scientific, Educational | Repository | APACHE-2.0 | [paper](https://aclanthology.org/2025.acl-long.919.pdf) | [data](https://hf.co/datasets/CohereForAI/Global-MMLU) |
| How Much Do LLMs Hallucinate across Languages? | 2025 | Sequence labelling / IE | General, Wikipedia | Repository | Non-standard terms | [paper](https://aclanthology.org/2025.emnlp-main.1481/) | [data](https://github.com/WorldHellow/mHallucinations-LLM) |
| M-RewardBench [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | General-purpose | General | Repository | ODC-BY | [paper](https://aclanthology.org/2025.acl-long.3.pdf) | [data](https://hf.co/datasets/CohereLabsCommunity/multilingual-reward-bench) |
| MCLM [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | Scientific | Repository | MIT | [paper](https://aclanthology.org/2025.acl-long.699/) | [data](https://github.com/gauss5930/MCLM) |
| MedArabiQ [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | Biomedical, Educational | Repository | Non-standard terms | [paper](https://proceedings.mlr.press/v298/daoud25a.html) | [data](https://github.com/nyuad-cai/MedArabiQ) |
| MIRACL-VISION | 2025 | Question answering | Wikipedia | Repository | CC-BY-SA-4.0 (release) | [paper](https://arxiv.org/abs/2505.11651) | [data](https://huggingface.co/datasets/nvidia/miracl-vision) |
| MM-Eval | 2025 | Text classification | General, Other | Repository | CC-BY-SA-4.0 | [paper](https://iclr.cc/virtual/2026/10012639) | [data](https://github.com/guijinSON/MM-Eval) |
| OntologyRAG-Q | 2025 | Question answering | Religious | Repository | Non-standard terms | [paper](https://aclanthology.org/2025.emnlp-main.784.pdf) | [data](https://github.com/sazani/OntologyRAG-Q.git) |
| PalmX 2025 | 2025 | Question answering | Web, Religious, Culture | Restricted | Non-standard terms | [paper](https://aclanthology.org/2025.arabicnlp-sharedtasks.107.pdf) | [data](https://github.com/UBC-NLP/palmx_2025) |
| Poly-FEVER | 2025 | Text classification | General, Wikipedia, Scientific | Repository | Not stated | [paper](https://arxiv.org/abs/2503.16541) | [data](https://huggingface.co/datasets/HanzhiZhang/Poly-FEVER) |
| PsiloQA | 2025 | Sequence labelling / IE | General, Wikipedia | Repository | CC-BY-4.0 | [paper](https://aclanthology.org/2025.findings-emnlp.626.pdf) | [data](https://github.com/s-nlp/psiloqa) |
| Sacred or Synthetic? | 2025 | Question answering | Religious | Repository | MIT (release) | [paper](https://ojs.aaai.org/index.php/AIES/article/view/36543) | [data](https://huggingface.co/datasets/MBZUAI/FiqhQA) |
| Sadeed | 2025 | Sequence labelling / IE | General, News, Web | Restricted | Non-standard terms | [paper](https://arxiv.org/abs/2504.21635) | [data](https://huggingface.co/datasets/Misraj/Sadeed_Tashkeela) |
| SHADES | 2025 | Text classification | Culture | Restricted | Non-standard terms | [paper](https://aclanthology.org/2025.naacl-long.600.pdf) | [data](https://huggingface.co/datasets/LanguageShades/BiasShades) |
| Tarjama-25 | 2025 | Machine translation | General, News, Religious, Biomedical, Scientific, Culture | Repository | Not stated | [paper](https://arxiv.org/abs/2505.17894) | [data](https://huggingface.co/datasets/Misraj/Tarjama-25) |
| ThatiAR | 2025 | Text classification | News | Stated, no location | Not stated | [paper](https://doi.org/10.1609/icwsm.v19i1.35960) |  |
| Tiny QA Benchmark++ | 2025 | Question answering | General | Repository | Non-standard terms | [paper](https://arxiv.org/abs/2505.12058) | [data](https://huggingface.co/datasets/vincentkoc/tiny_qa_benchmark_pp) |
| WojoodRelations | 2025 | Sequence labelling / IE | News, Finance, Culture | Restricted | CC-BY-4.0 | [paper](https://aclanthology.org/2025.emnlp-main.1741/) | [data](https://sina.birzeit.edu/relations/) |
| XRAG [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2025 | Question answering | News | Repository | CC-BY-NC-4.0 (release) | [paper](https://aclanthology.org/2025.findings-emnlp.849.pdf) | [data](https://huggingface.co/datasets/AmazonScience/XRAG) |
| Ar-APT | 2026 | Text classification | General, News, Web | Repository | Not stated | [paper](https://link.springer.com/article/10.1186/s40537-026-01492-8) | [data](https://github.com/Saleh-Almohaimeed/Ar-APT) |
| AraLingBench [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | General | Stated, no location | Not stated | [paper](https://aclanthology.org/2026.abjadnlp-1.45/) |  |
| AraREQ | 2026 | Text classification | Scientific, Other | Restricted | Non-standard terms | [paper](http://www.lrec-conf.org/proceedings/lrec2026/pdf/2026.lrec2026-1.553.pdf) | [data](https://sina.birzeit.edu/ArReqConflicts/) |
| Double-Bench [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Web, Wikipedia, Scientific, Other | Project site | CC-BY-NC-4.0 (release) | [paper](https://doi.org/10.1609/aaai.v40i39.40574) | [data](https://double-bench.github.io) |
| Kaleidoscope [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Educational | Repository | APACHE-2.0 (release) | [paper](https://openreview.net/challenge?redirect=%2Fforum%3Fid%3DzCYXhSy9UH) | [data](https://hf.co/datasets/CohereForAI/kaleidoscope) |
| MAWARITH [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Religious, Legal | Repository | Not stated | [paper](https://arxiv.org/abs/2603.07539) | [data](https://gitlab.com/nlpresearcher/mawarith) |
| MedAraBench | 2026 | Question answering | Biomedical, Educational | Repository | Not stated | [paper](https://openreview.net/forum?id=1BXojAgNrg) | [data](https://github.com/nyuad-cai/MedAraBench) |
| MirathQA [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Religious, Legal, Educational | Repository | CC-BY-4.0 (release) | [paper](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| MultiWikiQA | 2026 | Question answering | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [paper](https://lrec.elra.info/lrec2026-main-499) | [data](https://huggingface.co/datasets/alexandrainst/multi-wiki-qa) |
| Muradif | 2026 | Semantic analysis | General | Repository | CC-BY-SA-4.0 (release) | [paper](https://aclanthology.org/2026.findings-acl.1293.pdf) | [data](https://acr.ps/muradif) |
| Nahw | 2026 | Sequence labelling / IE | Educational | Repository | APACHE-2.0 (release) | [paper](https://aclanthology.org/2026.eacl-long.296.pdf) | [data](https://github.com/qcri/nahw-arabic-grammar-benchmark/) |
| Root-Pattern Morphology Evaluation | 2026 | Sequence labelling / IE | General | Repository | MIT (release) | [paper](https://aclanthology.org/2026.lrec-1.923/) | [data](https://github.com/YaraAlakeel/morphems_without_borders) |
| SAHM [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Religious, Finance, Educational | Repository | CC-BY-NC-4.0 | [paper](https://arxiv.org/pdf/2604.19098v2) | [data](https://huggingface.co/SahmBenchmark) |
| Telco-GAIA [`reasoning`](#datasets-with-a-stated-reasoning-objective) | 2026 | Question answering | Web, Other | Repository | CC-BY-NC-4.0 | [paper](https://arxiv.org/abs/2607.20510) | [data](https://huggingface.co/datasets/kaust-generative-ai/telco-gaia) |

## Datasets with a stated reasoning objective

Reasoning is recorded as a capability flag, not as a task family (rule R3 of the codebook): it is set only when the paper explicitly states that the dataset assesses or trains reasoning. Each dataset below also appears in the role sections above.

| Dataset | Year | Role | Task | Reasoning type | Paper | Data |
|---|---|---|---|---|---|---|
| Arabic-ECQA / Arabic-OMCS | 2023 | Task-specific training | Machine translation | Commonsense | [paper](https://link.springer.com/chapter/10.1007/978-3-031-42430-4_43) | [data](https://github.com/MohamedELGhaly/Arabic-ECQA) |
| BiMed1.3M | 2024 | Instruction tuning | General-purpose | Medical | [paper](https://aclanthology.org/2024.findings-emnlp.989/) | [data](https://github.com/mbzuai-oryx/BiMediX) |
| 3LM | 2025 | Evaluation benchmark | Question answering | Scientific/STEM | [paper](https://aclanthology.org/2025.arabicnlp-main.4/) | [data](https://github.com/tiiuae/3LM-benchmark) |
| ALARB | 2025 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [paper](https://aclanthology.org/2025.arabicnlp-main.32/) |  |
| ArabCulture Commonsense | 2025 | Evaluation benchmark | Question answering | Commonsense | [paper](https://aclanthology.org/2025.acl-long.380/) | [data](https://huggingface.co/datasets/MBZUAI/ArabCulture) |
| ArabicSense | 2025 | Task-specific training, Evaluation benchmark | Text classification | Commonsense | [paper](https://aclanthology.org/2025.wacl-1.1.pdf) | [data](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| AraTable | 2025 | Evaluation benchmark | Question answering | Mathematical | [paper](https://arxiv.org/abs/2507.18442) | [data](https://github.com/rana-alshaikh/AraTable-Benchmark) |
| BenchMAX | 2025 | Evaluation benchmark | General-purpose | Mathematical | [paper](https://aclanthology.org/2025.findings-emnlp.909.pdf) | [data](https://huggingface.co/collections/LLaMAX/benchmax-674d7a815a57baf97b5539f4) |
| Fann or Flop | 2025 | Evaluation benchmark | Semantic analysis | Interpretive/cultural | [paper](https://aclanthology.org/2025.emnlp-main.1023/) | [data](https://huggingface.co/datasets/omkarthawakar/FannOrFlop) |
| GATmath & GATLc | 2025 | Evaluation benchmark | Question answering | Mathematical | [paper](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0329129#amendment-0) | [data](https://kaggle.com/datasets/c1adf50de06a2d0ecce0141840f602d4de7d838e81224d9a7fc2af4f357e216c) |
| M-RewardBench | 2025 | Evaluation benchmark | General-purpose | Inherited from RewardBench (math/code) | [paper](https://aclanthology.org/2025.acl-long.3.pdf) | [data](https://hf.co/datasets/CohereLabsCommunity/multilingual-reward-bench) |
| MCLM | 2025 | Evaluation benchmark | Question answering | Mathematical | [paper](https://aclanthology.org/2025.acl-long.699/) | [data](https://github.com/gauss5930/MCLM) |
| MedArabiQ | 2025 | Evaluation benchmark | Question answering | Medical | [paper](https://proceedings.mlr.press/v298/daoud25a.html) | [data](https://github.com/nyuad-cai/MedArabiQ) |
| SmolKalam | 2025 | Instruction tuning | General-purpose | Reasoning traces in SFT data | [paper](https://arxiv.org/abs/2511.18411) |  |
| XRAG | 2025 | Evaluation benchmark | Question answering | Cross-document | [paper](https://aclanthology.org/2025.findings-emnlp.849.pdf) | [data](https://huggingface.co/datasets/AmazonScience/XRAG) |
| AraLingBench | 2026 | Evaluation benchmark | Question answering | Grammatical | [paper](https://aclanthology.org/2026.abjadnlp-1.45/) |  |
| Double-Bench | 2026 | Evaluation benchmark | Question answering | Multi-step | [paper](https://doi.org/10.1609/aaai.v40i39.40574) | [data](https://double-bench.github.io) |
| HALA | 2026 | Instruction tuning | General-purpose | Instruction content | [paper](https://aclanthology.org/2026.abjadnlp-1.32/) | [data](https://huggingface.co/collections/hammh0a/hala) |
| Kaleidoscope | 2026 | Evaluation benchmark | Question answering | Interpretive/cultural | [paper](https://openreview.net/challenge?redirect=%2Fforum%3Fid%3DzCYXhSy9UH) | [data](https://hf.co/datasets/CohereForAI/kaleidoscope) |
| MAWARITH | 2026 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [paper](https://arxiv.org/abs/2603.07539) | [data](https://gitlab.com/nlpresearcher/mawarith) |
| MirathQA | 2026 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [paper](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| SAHM | 2026 | Task-specific training, Evaluation benchmark | Question answering | Financial/Shariah | [paper](https://arxiv.org/pdf/2604.19098v2) | [data](https://huggingface.co/SahmBenchmark) |
| Telco-GAIA | 2026 | Evaluation benchmark | Question answering | Multi-step | [paper](https://arxiv.org/abs/2607.20510) | [data](https://huggingface.co/datasets/kaust-generative-ai/telco-gaia) |

## Data, code, and reproduction

Everything reported in the paper (numbers, tables, figures) is generated from the files in this repository.

```bash
pip install -r requirements.txt
bash run_all.sh
```

`run_all.sh` regenerates all statistics, tables, and figures into `outputs/` and then runs `scripts/check_paper_numbers.py`, which recomputes 66 headline numbers of the paper and compares them with the printed values.

| Path | Content |
|---|---|
| `data/catalogue.csv`, `data/catalogue.json` | The coded catalogue, one row per paper. Field definitions are in the codebook. |
| `data/finalcopy.xlsx` | The catalogue as one readable sheet in the authors' extraction template. |
| `data/msa_tier_evidence.json` | Record-level evidence behind the MSA evidence tier. |
| `data/*_sup.json`, `data/sup_percode.json`, `data/channel.json`, `data/keymap.json` | Supplementary code sets: quality control, access, licence and version classes, origin of the data, size and source indicators, publication channel, BibTeX keys. |
| `provenance/reuse_edges.json` | The verified reuse network: each link with the reused resource, the reuse mode, the stated version, and a supporting passage. |
| `codebook/codebook.md` | Field dictionary and coding rules R1 to R6. |
| `scripts/` | Analysis scripts (`rq1.py` to `rq5.py`, `reftables.py`, `completeness.py`, `sensitivity.py`, `catalogue.py`, `appendix_sup.py`), `check_paper_numbers.py`, and `make_readme.py`, which builds this page from the catalogue. |
| `outputs/` | The generated statistics, LaTeX tables, and figures as used in the paper. |
| `logs/change_log.json`, `logs/eligibility_decisions.md` | Changes made to the catalogue during the record-level audit, and the eligibility decisions. |

## Licence and citation

Code: MIT. Catalogue, codebook, logs, and documentation: CC BY 4.0. The supporting passages are short quotations from the cited papers and remain under their authors' copyright. To add a dataset or report an error, please open an issue.

Please cite the paper (see `CITATION.cff`). The publication details and DOI will be added here once available.
