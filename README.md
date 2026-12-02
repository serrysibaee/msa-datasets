# MSA Datasets

A curated list of **Modern Standard Arabic (MSA) datasets** from the foundation-model era (2020-2026), organised by their role in the model lifecycle, together with the data and code behind the list.

This repository accompanies the systematic review **"Modern Standard Arabic Datasets in the Foundation-Model Era: A Systematic Review across the Data Lifecycle"** by Serry Sibaee, Hasan Akhras, Adel Ammar, and Wadii Boulila (Robotics and Internet of Things Laboratory, Prince Sultan University), 2026. Paper link: to be added.

The list covers **170 records**. Each dataset is described by its task, domain, access, and licence as stated by its paper or observed at its release (checks of 3, 22, and 24 November 2026). A dataset with two roles appears under both. Each paper link is labelled with its venue (for preprints, the preprint server), and each data link with the platform that hosts the data. Where the paper (or, for a corpus released without a paper, its card) names no location of the data, the data column says "Not stated in the paper", with "(on request)" where the paper says the data are available from the authors; "Not established" marks the records whose full text could not be read. Copies of the data found only by search are not linked (codebook, rule R5). Datasets whose paper explicitly states a reasoning objective are also listed together in a [separate section](#datasets-with-a-stated-reasoning-objective).

## Contents

- [Pre-training corpora](#pre-training-corpora) (22)
- [Instruction-tuning data](#instruction-tuning-data) (10)
- [Task-specific training data](#task-specific-training-data) (86)
- [Evaluation benchmarks](#evaluation-benchmarks) (95)
- [Datasets with a stated reasoning objective](#datasets-with-a-stated-reasoning-objective) (26)
- [Data, code, and reproduction](#data-code-and-reproduction)
- [Licence and citation](#licence-and-citation)

## Pre-training corpora

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| CC100-Arabic | 2020 | General-purpose | Web | Stated, no location | Not stated | [ACL](https://aclanthology.org/2020.acl-main.747/) | Not stated in the paper |
| COVID-19 Arabic Twitter Dataset | 2020 | General-purpose | Social media, Biomedical | Repository | CC-BY-NC-SA-4.0 (release) | [arXiv](https://arxiv.org/abs/2004.04315) | [GitHub](https://github.com/SarahAlqurashi/COVID-19-Arabic-Tweets-Dataset) |
| mC4 | 2021 | General-purpose | Web | Repository | Not stated | [NAACL](https://aclanthology.org/2021.naacl-main.41/) | [Project site](https://goo.gle/mt5-code) |
| ArabicText-2022 | 2022 | General-purpose | News, Web, Social media, Wikipedia | Restricted | Non-standard terms | [BAAI (dataset page)](https://data.baai.ac.cn/details/ArabicText-2022) | [BAAI](https://data.baai.ac.cn/details/ArabicText-2022) |
| AraNPCC | 2022 | General-purpose | News | Repository | Non-standard terms | [OSACT](https://aclanthology.org/2022.osact-1.4/) | [Project site](https://archive.org/details/AraNPCC) |
| BigScience ROOTS Corpus | 2022 | General-purpose | General, Web, Wikipedia | Restricted | Non-standard terms | [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2022/hash/ce9e92e3de2372a4b93353eb7f3dc0bd-Abstract.html) | [Hugging Face](https://hf.co/bigscience-data) |
| OSCAR 22.01 | 2022 | General-purpose | Web | Restricted | CC0-1.0 (release) | [LREC](https://aclanthology.org/2022.lrec-1.463/) | [Project site](https://oscar-corpus.com) |
| Fatwaset | 2023 | General-purpose | Religious, Legal | Repository | Not stated | [Data (MDPI)](https://www.mdpi.com/2306-5729/8/10/155) | [GitHub](https://github.com/ohoud/Fatwaset.git) |
| MADLAD-400 | 2023 | General-purpose | Web | Stated, no location | ODC-BY | [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d49042a5d49818711c401d34172f9900-Abstract.html) | Not stated in the paper |
| 101 Billion Arabic Words Dataset | 2024 | General-purpose | Web | Repository | APACHE-2.0 | [arXiv](https://arxiv.org/abs/2405.01590) | [Hugging Face](https://huggingface.co/datasets/ClusterlabAi/101_billion_arabic_words_dataset) |
| AMINA | 2024 | General-purpose | News | Repository | Not stated | [Neural Computing and Applications](https://link.springer.com/article/10.1007/s00521-024-10277-0) | [Hugging Face](https://huggingface.co/datasets/MohamedZayton/AMINA) |
| Arabic Books and Research Dataset | 2024 | General-purpose | Literature, Religious, Scientific | Repository | MIT | [Hugging Face (dataset card)](https://huggingface.co/datasets/riotu-lab/Arabic-books-and-research-dataset) | [Hugging Face](https://huggingface.co/datasets/riotu-lab/Arabic-books-and-research-dataset) |
| ArabicWeb24 | 2024 | General-purpose | Web | Restricted | ODC-BY | [Hugging Face (dataset card)](https://huggingface.co/datasets/lightonai/ArabicWeb24) | [Hugging Face](https://huggingface.co/datasets/lightonai/ArabicWeb24) |
| CulturaX | 2024 | General-purpose | Web | Restricted | Non-standard terms | [LREC-COLING](https://aclanthology.org/2024.lrec-main.377/) | [Hugging Face](https://huggingface.co/datasets/uonlp/CulturaX) |
| FineWeb-Edu-Ar | 2024 | General-purpose | Web, Educational | Restricted | CC-BY-NC-4.0 | [arXiv](https://arxiv.org/abs/2411.06402) | [Hugging Face](https://huggingface.co/datasets/kaust-generative-ai/fineweb-edu-ar) |
| AMCrawl | 2025 | General-purpose | Web | Stated, no location | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.37/) | Not stated in the paper |
| AraMix | 2025 | General-purpose | Web | Repository | Non-standard terms | [arXiv](https://arxiv.org/abs/2512.18834) | [Hugging Face](https://huggingface.co/datasets/AdaMLLab/AraMix) |
| CuAra | 2025 | General-purpose | Web | Stated, no location | Not stated | [arXiv](https://arxiv.org/abs/2510.13481) | Not stated in the paper |
| FinePDFs (Arabic section) | 2025 | General-purpose | Web | Repository | ODC-BY | [Hugging Face (dataset card)](https://huggingface.co/datasets/HuggingFaceFW/finepdfs) | [Hugging Face](https://huggingface.co/datasets/HuggingFaceFW/finepdfs) |
| FineWeb-2 (Arabic section) | 2025 | General-purpose | Web | Repository | ODC-BY | [arXiv](https://arxiv.org/abs/2506.20920) | [Hugging Face](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) |
| HPLT v2 | 2025 | General-purpose | Web | Project site | CC0 | [ACL](https://aclanthology.org/2025.acl-long.854/) | [Project site](https://hplt-project.org/datasets/v2.0) |
| PolyNews | 2025 | General-purpose | News | Repository | CC-BY-NC-4.0 (release) | [ECIR](https://doi.org/10.1007/978-3-031-88711-6_8) | [Hugging Face](https://huggingface.co/datasets/aiana94/polynews) |

## Instruction-tuning data

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| Aya Dataset | 2024 | General-purpose | General, Culture | Repository | APACHE-2.0 | [ACL](https://aclanthology.org/2024.acl-long.620/) | [Hugging Face](https://hf.co/datasets/CohereForAI/aya_dataset) |
| BiMed1.3M | 2024 | General-purpose | Biomedical | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.989/) | [GitHub](https://github.com/mbzuai-oryx/BiMediX) |
| CIDAR | 2024 | General-purpose | General, Culture | Repository | APACHE-2.0 | [Findings of ACL](https://aclanthology.org/2024.findings-acl.764/) | [Hugging Face](https://huggingface.co/datasets/arbml/CIDAR) |
| Gazelle | 2024 | General-purpose | General, Educational | Not reported | Not stated | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.941/) | Not stated in the paper |
| InstAr-500k | 2024 | General-purpose | General | Not reported | Not stated | [arXiv](https://arxiv.org/abs/2407.02147) | Not stated in the paper |
| AMCrawl | 2025 | General-purpose | Web | Stated, no location | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.37/) | Not stated in the paper |
| CARE | 2025 | General-purpose | Culture | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2025.emnlp-main.1669.pdf) | [GitHub](https://github.com/Guochry/CARE) |
| Palm | 2025 | General-purpose | General, Culture | Restricted | CC-BY-NC-ND-4.0 (release) | [ACL](https://aclanthology.org/2025.acl-long.1579/) | [GitHub](https://github.com/UBC-NLP/palm) |
| SmolKalam | 2025 | General-purpose | General, Scientific | Restricted | Not stated | [arXiv](https://arxiv.org/abs/2511.18411) | [Hugging Face](https://huggingface.co/datasets/SultanR/smolkalam) |
| HALA | 2026 | General-purpose | General | Repository | CC-BY-NC-4.0 (release) | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.32/) | [Hugging Face](https://huggingface.co/collections/hammh0a/hala) |

## Task-specific training data

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| Arabic Commonsense Explanation | 2020 | Question answering | General | Repository | CC-BY-SA-4.0 | [arXiv](https://arxiv.org/abs/2012.10251) | [GitHub](https://github.com/msmadi/) |
| Arabic Empathetic Chatbot Dataset | 2020 | General-purpose | General | Repository | Not stated | [WANLP](https://aclanthology.org/2020.wanlp-1.6/) | [GitHub](https://github.com/aub-mind/Arabic-Empathetic-Chatbot) |
| Arabic Readability Lexicon | 2020 | Text classification | General, News, Literature | Restricted | Non-standard terms | [LREC](https://aclanthology.org/2020.lrec-1.373/) | [CAMeL Lab](http://resources.camel-lab.com/) |
| Arabic Stance & Claim Veriﬁcation Corpus | 2020 | Text classification | News | Repository | APACHE-2.0 (release) | [FEVER](https://aclanthology.org/2020.fever-1.2/) | [GitHub](https://github.com/latynt/ans) |
| Arabic-English cross-language similarity corpus (Aljuaid) | 2020 | Semantic analysis | General | Not reported | Not stated | [Springer](https://link.springer.com/chapter/10.1007/978-981-15-1465-4_52) | Not established |
| SNAD | 2020 | Text classification | News | Stated, no location | Not stated | [Springer](https://link.springer.com/chapter/10.1007/978-3-030-55180-3_47) | Not established |
| TyDi QA | 2020 | Question answering | Wikipedia | Repository | APACHE-2.0 (release) | [TACL](https://aclanthology.org/2020.tacl-1.30/) | [GitHub](https://github.com/google-research-datasets/tydiqa) |
| ANT Corpus v2.1 | 2021 | Summarization | News | Project site | Not stated | [Arabian Journal for Science and Engineering](https://link.springer.com/article/10.1007/s13369-020-05258-z) | [Project site](https://antcorpus.github.io/) |
| AraFacts | 2021 | Text classification | News | Repository | CC-BY-NC-4.0 (release) | [WANLP](https://aclanthology.org/2021.wanlp-1.26/) | [GitLab](https://gitlab.com/bigirqu/AraFacts/) |
| I3rab | 2021 | Sequence labelling and information extraction | News | Not reported | Not stated | [ACM TALLIP](https://dl.acm.org/doi/10.1145/3472295) | Not stated in the paper |
| XL-Sum | 2021 | Summarization | News | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2021.findings-acl.413/) | [GitHub](https://github.com/csebuetnlp/xl-sum) |
| APGC v2.0 | 2022 | Sequence labelling and information extraction | Other | Restricted | Non-standard terms | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.199.pdf) | [CAMeL Lab](http://resources.camel-lab.com/) |
| ArMATH | 2022 | Question answering | Educational | Repository | Not stated | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.37.pdf) | [GitHub](https://github.com/reem-codes/ArMATH) |
| CamelTB | 2022 | Sequence labelling and information extraction | General, News, Literature, Religious, Educational | Restricted | Not stated | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.286.pdf) | [CAMeL Lab](http://treebank.camel-lab.com/) |
| CAraNER | 2022 | Sequence labelling and information extraction | News | Repository | Not stated | [WANLP](https://aclanthology.org/2022.wanlp-1.1/) | [GitHub](https://github.com/kacst-ncdaai/caraner) |
| LACAL | 2022 | Sequence labelling and information extraction | General | Not reported | Not stated | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-14748-7_12) | Not stated in the paper |
| Mintaka | 2022 | Question answering | General, Wikipedia | Repository | CC-BY-4.0 (release) | [COLING](https://aclanthology.org/2022.coling-1.138/) | [GitHub](https://github.com/amazon-research/mintaka) |
| SPIRAL | 2022 | Sequence labelling and information extraction | General | Repository | Not stated | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-08277-1_21) | [MEGA](https://mega.nz/file/sa50BaKL#i9qjD52tt-QzLiKWM-rOQ9XrC1anyOwSOJ_kpzutN7M) |
| WikiMulti | 2022 | Summarization | Wikipedia | Repository | Not stated | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-23372-2_6) | [GitHub](https://github.com/tikhonovpavel/wikimulti) |
| Wojood | 2022 | Sequence labelling and information extraction | General, Web, Social media, Other | Restricted | Not stated | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.387.pdf) | [Birzeit University](https://ontology.birzeit.edu/wojood) |
| XLEL-WD | 2022 | Sequence labelling and information extraction | Wikipedia, News | Repository | CC-BY-4.0 | [MIA](https://aclanthology.org/2022.mia-1.5/) | [GitHub](https://github.com/adithya7/xlel-wd) |
| ZAEBUC | 2022 | Sequence labelling and information extraction | Educational | Restricted | Not stated | [LREC](http://www.lrec-conf.org/proceedings/lrec2022/pdf/2022.lrec-1.9.pdf) | [Project site](http://www.zaebuc.org) |
| AGS | 2023 | Summarization | News, Wikipedia | Stated, no location | Not stated | [IEEE](https://ieeexplore.ieee.org/document/10441794) | Not stated in the paper |
| ANAD | 2023 | Text classification | News | Repository | Non-standard terms | [Data in Brief](https://doi.org/10.1016/j.dib.2023.109460) | [GitHub](https://github.com/alaybaa/ArabicArticlesDataset/tree/main) |
| Arabic GED labels and GEC outputs (Alhafni et al., 2023) | 2023 | Sequence labelling and information extraction | Web, Educational | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2023.emnlp-main.396/) | [GitHub](https://github.com/CAMeL-Lab/arabic-gec) |
| Arabic-ECQA / Arabic-OMCS | 2023 | Machine translation | General | Repository | CDLA-SHARING-1.0 (release) | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-42430-4_43) | [GitHub](https://github.com/MohamedELGhaly/Arabic-ECQA) |
| ArBNTopic | 2023 | Text classification | News, Literature | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.32.pdf) | [Hugging Face](https://huggingface.co/datasets/dru-ac/ArBNTopic) |
| ArTrivia | 2023 | Question answering | General, Wikipedia | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.17.pdf) | [GitHub](https://github.com/salrowili/ArTrivia) |
| AuFIN | 2023 | Question answering | Social media | Repository | Not stated | [Information Processing and Management](https://doi.org/10.1016/j.ipm.2023.103366) | [GitHub](https://github.com/Fatima-Haouari/AuFIN) |
| CASAD | 2023 | Text classification | Literature | Restricted | Not stated | [Neural Processing Letters](https://link.springer.com/article/10.1007/s11063-022-11111-1) | Not stated in the paper (on request) |
| LANS | 2023 | Summarization | News | Restricted | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.8.pdf) | Not stated in the paper (on request) |
| MIRACL | 2023 | Question answering | Wikipedia | Project site | APACHE-2.0 (release) | [TACL](https://aclanthology.org/2023.tacl-1.63/) | [Project site](http://miracl.ai/) |
| RED-FM / SRED-FM | 2023 | Sequence labelling and information extraction | Wikipedia | Repository | CC-BY-SA-NC-4.0 (release) | [ACL](https://aclanthology.org/2023.acl-long.237/) | [GitHub](https://www.github.com/babelscape/rebel) |
| AFTD Corpus | 2024 | Text classification | General, Web | Repository | APACHE-2.0 (release) | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.29/) | [Hugging Face](https://huggingface.co/datasets/zeydferhat/functional_text_dimensions_for_arabic_text_classification) |
| AMINA | 2024 | General-purpose | News | Repository | Not stated | [Neural Computing and Applications](https://link.springer.com/article/10.1007/s00521-024-10277-0) | [Hugging Face](https://huggingface.co/datasets/MohamedZayton/AMINA) |
| AR-AES | 2024 | Text classification | Educational | Repository | Not stated | [arXiv](https://arxiv.org/abs/2407.11212) | [OSF](https://osf.io/dp2nh) |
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
| HumVI | 2024 | Text classification | News, Other | Repository | MIT (release) | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.743/) | [GitHub](https://github.com/dataminr-ai/humvi-dataset) |
| MCWC | 2024 | Machine translation | Legal | Repository | MIT (release) | [OSACT](https://aclanthology.org/2024.osact-1.7/) | [Hugging Face](https://huggingface.co/collections/ezzini) |
| MentalQA | 2024 | Text classification | Biomedical | Not reported | Not stated | [IEEE Access](https://ieeexplore.ieee.org/document/10600466) | Not stated in the paper |
| MultiMUC | 2024 | Sequence labelling and information extraction | News | Repository | MIT (release) | [EACL](https://aclanthology.org/2024.eacl-long.21/) | [GitHub](https://github.com/wgantt/multimuc) |
| PARSEME-AR | 2024 | Sequence labelling and information extraction | News | Repository | CC-BY-4.0 (release) | [Language Resources and Evaluation](https://link.springer.com/article/10.1007/s10579-024-09763-7) | [GitLab](https://gitlab.com/parseme/parseme_corpus_ar) |
| ReadMe++ | 2024 | Text classification | General, Wikipedia, News, Social media, Literature, Legal, Educational | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2024.emnlp-main.682/) | [GitHub](https://github.com/tareknaous/readme) |
| SAMER Corpus | 2024 | Sequence labelling and information extraction | Literature | Restricted | Non-standard terms | [LREC-COLING](https://aclanthology.org/2024.lrec-main.1398/) | [CAMeL Lab](http://samer.camel-lab.com/) |
| SIB-200 | 2024 | Text classification | Wikipedia, Other | Repository | CC-BY-SA-4.0 | [EACL](https://aclanthology.org/2024.eacl-long.14/) | [GitHub](https://github.com/dadelani/SIB-200) |
| Wikidata Demographic Dataset | 2024 | Text classification | Social media, Wikipedia | Project site | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.1/) | [QCRI](https://alt.qcri.org/resources/WikidataDemographics.zip) |
| ALARB | 2025 | Question answering | Legal | Repository | APACHE-2.0 (release) | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.32/) | [Hugging Face](https://huggingface.co/datasets/THIQAH-RD/ALARB) |
| Arabic AES Synthetic Dataset | 2025 | Text classification | Educational | Repository | Not stated | [BEA](https://aclanthology.org/2025.bea-1.40/) | [GitHub](https://github.com/mbzuai-nlp/arabic-aes-bea25) |
| Arabic AI Fingerprint (Detection Dataset) | 2025 | Text classification | Social media, Scientific | Repository | Not stated | [Expert Systems with Applications](https://doi.org/10.1016/j.eswa.2025.130644) | [Hugging Face](https://huggingface.co/datasets/KFUPM-JRCAI/arabic-generated-abstracts) |
| Arabic Short-Text Dataset for Sentiment Analysis of Tourism and Leisure Events | 2025 | Text classification | Social media, Other | Repository | Not stated | [Expert Systems](https://onlinelibrary.wiley.com/doi/10.1111/exsy.70030) | [GitHub](https://github.com/sbasabain/SAtour-A-dataset-with-Zero-shot-automatic-labelling-for-Arabic-short-text-Sentiment-Analysis.git) |
| Arabic-Clue-Instruct | 2025 | General-purpose | Wikipedia, Educational | Repository | Standard licence (release) | [LoResLM](https://aclanthology.org/2025.loreslm-1.36/) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/Arabic-Clue-Instruct) |
| ArabicSense | 2025 | Text classification | General, Wikipedia, Culture | Repository | MIT (release) | [WACL](https://aclanthology.org/2025.wacl-1.1.pdf) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| ArabicWeb-Edu (seed set) | 2025 | Text classification | Web, Educational | Repository | APACHE-2.0 (release) | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.36/) | [Hugging Face](https://hf.co/datasets/sboughorbel/arabic-web-edu-seed) |
| AraEventCoref | 2025 | Sequence labelling and information extraction | News | Repository | APACHE-2.0 (release) | [ACM TALLIP](https://dl.acm.org/doi/epdf/10.1145/3743047) | [Hugging Face](https://huggingface.co/datasets/AldawsariNLP/AraEventCoref) |
| ARAFA | 2025 | Text classification | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [Research Square](https://doi.org/10.21203/rs.3.rs-7335564/v1) | [Zenodo](https://zenodo.org/records/15020544) |
| AraFinNews | 2025 | Summarization | News, Finance | Repository | CC-BY-NC-4.0 (release) | [IEEE BigData](https://doi.org/10.1109/BigData66926.2025.11400861) | [GitHub](https://github.com/ArabicNLP-UK/AraFinNews) |
| BAREC | 2025 | Text classification | General, Literature, Educational | Project site | CC-BY-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2025.findings-acl.842/) | [CAMeL Lab](http://barec.camel-lab.com) |
| DEAST | 2025 | Machine translation | Scientific, Educational | Repository | CC-BY-4.0 (release) | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340925010947) | [Zenodo](https://doi.org/10.5281/zenodo.17754563) |
| Diwan | 2025 | Text classification | Literature | Paper page only | Non-standard terms | [IEEE Access](https://ieeexplore.ieee.org/document/10925379/authors#authors) | Not established |
| DocHPLT | 2025 | Machine translation | Web | Repository | CC0-1.0 (release) | [WMT](https://aclanthology.org/2025.wmt-1.17/) | [Hugging Face](https://huggingface.co/datasets/HPLT/DocHPLT) |
| EverGreenQA | 2025 | Text classification | General | Repository | MIT | [EMNLP](https://aclanthology.org/2025.emnlp-main.434.pdf) | [GitHub](https://github.com/s-nlp/Evergreen) |
| HPLT v2 | 2025 | General-purpose | Web | Project site | CC0 | [ACL](https://aclanthology.org/2025.acl-long.854/) | [Project site](https://hplt-project.org/datasets/v2.0) |
| Jordanian Laws QA | 2025 | Question answering | Legal | Repository | MIT (release) | [IEEE](https://ieeexplore.ieee.org/document/11013375/) | [GitHub](https://github.com/msfasha/Research-Resources/tree/main/ArabicLegalLLM) |
| Ma’aks | 2025 | Machine translation | General | Stated, no location | Not stated | [Language Resources and Evaluation](https://www.researchgate.net/publication/394575152_Ma'aks_manually-curated_parallel_dataset_for_Arabic_text_sentiment_swap) | Not stated in the paper |
| PalmX 2025 | 2025 | Question answering | Web, Religious, Culture | Restricted | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-sharedtasks.107.pdf) | [GitHub](https://github.com/UBC-NLP/palmx_2025) |
| PsiloQA | 2025 | Sequence labelling and information extraction | General, Wikipedia | Repository | CC-BY-4.0 | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.626.pdf) | [GitHub](https://github.com/s-nlp/psiloqa) |
| ThatiAR | 2025 | Text classification | News | Stated, no location | Not stated | [ICWSM](https://doi.org/10.1609/icwsm.v19i1.35960) | Not stated in the paper |
| Tibyan Corpus | 2025 | Sequence labelling and information extraction | General, Educational | Repository | CC-BY-4.0 (release) | [PeerJ Computer Science](https://peerj.com/articles/cs-2724/) | [Zenodo](https://doi.org/10.5281/zenodo.14623621) |
| WojoodRelations | 2025 | Sequence labelling and information extraction | News, Finance, Culture | Project site | CC-BY-4.0 | [EMNLP](https://aclanthology.org/2025.emnlp-main.1741/) | [Birzeit University](https://sina.birzeit.edu/relations/) |
| ArabGEC synthetic data | 2026 | Sequence labelling and information extraction | News | Repository | Not stated | [IEEE/ACM Transactions on Audio, Speech and Language Processing](https://doi.org/10.1109/TASLPRO.2026.3712241) | [GitHub](https://github.com/Ahlam-alrehili/ArabGEC) |
| ArabiCCR | 2026 | Text classification | Legal | Repository | CC-BY-4.0 (release) | [Data in Brief](https://doi.org/10.1016/j.dib.2026.112844) | [Mendeley Data](https://data.mendeley.com/datasets/np538c95yy/2) |
| Legal Case Documents (ALCD) | 2026 | Text classification | Legal | Restricted | ODBL (release) | [Data in Brief](https://doi.org/10.1016/j.dib.2025.112429) | [Kaggle](https://doi.org/10.34740/KAGGLE/DSV/10529826) |
| MAWARITH | 2026 | Question answering | Religious, Legal | Repository | Not stated | [arXiv](https://arxiv.org/abs/2603.07539) | [GitLab](https://gitlab.com/nlpresearcher/mawarith) |
| MedAraBench | 2026 | Question answering | Biomedical, Educational | Repository | Not stated | [OpenReview](https://openreview.net/forum?id=1BXojAgNrg) | [GitHub](https://github.com/nyuad-cai/MedAraBench) |
| MirathQA | 2026 | Question answering | Religious, Legal, Educational | Repository | CC-BY-4.0 (release) | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [Mendeley Data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| QurSci-Onto | 2026 | Semantic analysis | Religious, Scientific | Repository | CC-BY-NC-SA-4.0 (release) | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.22.pdf) | [GitHub](https://github.com/Ebad-urRehman/QurSci-Onto) |
| SAHM | 2026 | Question answering | Religious, Finance, Educational | Repository | CC-BY-NC-4.0 | [arXiv](https://arxiv.org/pdf/2604.19098v2) | [Hugging Face](https://huggingface.co/SahmBenchmark) |

## Evaluation benchmarks

| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|---|
| AR-ASAG | 2020 | Text classification | Educational, Other | Stated, no location | Not stated | [LREC](https://aclanthology.org/2020.lrec-1.321/) | Not stated in the paper |
| Arabic Commonsense Explanation | 2020 | Question answering | General | Repository | CC-BY-SA-4.0 | [arXiv](https://arxiv.org/abs/2012.10251) | [GitHub](https://github.com/msmadi/) |
| JUPlag | 2020 | Text classification | Scientific, Educational | Restricted | Not stated | [Int. J. Educ. Technol. High. Educ.](https://link.springer.com/article/10.1186/s41239-019-0174-x) | Not stated in the paper (on request) |
| MLQA | 2020 | Question answering | Wikipedia | Repository | CC-BY-SA-3.0 (release) | [ACL](https://aclanthology.org/2020.acl-main.653/) | [GitHub](https://github.com/facebookresearch/mlqa) |
| TyDi QA | 2020 | Question answering | Wikipedia | Repository | APACHE-2.0 (release) | [TACL](https://aclanthology.org/2020.tacl-1.30/) | [GitHub](https://github.com/google-research-datasets/tydiqa) |
| XQuAD | 2020 | Question answering | Wikipedia | Repository | CC-BY-SA-4.0 (release) | [ACL](https://aclanthology.org/2020.acl-main.421/) | [GitHub](https://github.com/deepmind/xquad) |
| XL-Sum | 2021 | Summarization | News | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2021.findings-acl.413/) | [GitHub](https://github.com/csebuetnlp/xl-sum) |
| FLORES-101 | 2022 | Machine translation | Wikipedia, Other | Project site | Not stated | [TACL](https://aclanthology.org/2022.tacl-1.30/) | [Project site](https://dynabench.org/flores) |
| Mintaka | 2022 | Question answering | General, Wikipedia | Repository | CC-BY-4.0 (release) | [COLING](https://aclanthology.org/2022.coling-1.138/) | [GitHub](https://github.com/amazon-research/mintaka) |
| XLEL-WD | 2022 | Sequence labelling and information extraction | Wikipedia, News | Repository | CC-BY-4.0 | [MIA](https://aclanthology.org/2022.mia-1.5/) | [GitHub](https://github.com/adithya7/xlel-wd) |
| AlGhafa | 2023 | General-purpose | General, Social media, News, Educational | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.21/) | [GitLab](https://gitlab.com/tiiuae/alghafa) |
| ARCOQ | 2023 | Semantic analysis | General, Educational | Repository | Not stated | [arXiv](https://arxiv.org/abs/2310.14384) | [GitHub](https://github.com/SandraRizkallah/ARCOQ-dataset) |
| AuFIN | 2023 | Question answering | Social media | Repository | Not stated | [Information Processing and Management](https://doi.org/10.1016/j.ipm.2023.103366) | [GitHub](https://github.com/Fatima-Haouari/AuFIN) |
| AuSTR | 2023 | Text classification | Social media | Repository | Not stated | [ECIR](https://doi.org/10.1007/978-3-031-28238-6_33) | [GitHub](https://github.com/Fatima-Haouari/AuSTR) |
| MIRACL | 2023 | Question answering | Wikipedia | Project site | APACHE-2.0 (release) | [TACL](https://aclanthology.org/2023.tacl-1.63/) | [Project site](http://miracl.ai/) |
| RED-FM / SRED-FM | 2023 | Sequence labelling and information extraction | Wikipedia | Repository | CC-BY-SA-NC-4.0 (release) | [ACL](https://aclanthology.org/2023.acl-long.237/) | [GitHub](https://www.github.com/babelscape/rebel) |
| SALMA | 2023 | Sequence labelling and information extraction | General, News | Project site | Non-standard terms | [ArabicNLP](https://aclanthology.org/2023.arabicnlp-1.29.pdf) | [Birzeit University](https://sina.birzeit.edu/salma/) |
| AFTD Corpus | 2024 | Text classification | General, Web | Repository | APACHE-2.0 (release) | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.29/) | [Hugging Face](https://huggingface.co/datasets/zeydferhat/functional_text_dimensions_for_arabic_text_classification) |
| AR-AES | 2024 | Text classification | Educational | Repository | Not stated | [arXiv](https://arxiv.org/abs/2407.11212) | [OSF](https://osf.io/dp2nh) |
| ArabicaQA | 2024 | Question answering | Wikipedia | Repository | MIT (release) | [SIGIR](https://dl.acm.org/doi/10.1145/3626772.3657889) | [GitHub](https://github.com/DataScienceUIBK/ArabicaQA) |
| ArabicMMLU | 2024 | Question answering | General, Educational | Repository | CC-BY-NC-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2024.findings-acl.334/) | [GitHub](https://github.com/mbzuai-nlp/ArabicMMLU) |
| AraLexSubD Fin | 2024 | Semantic analysis | General, Literature, Religious, Biomedical, Finance | Repository | Not stated | [Data (MDPI)](https://www.mdpi.com/2306-5729/9/8/98) | [GitHub](https://github.com/karajah2024/Arabic-Lexical-Substitution.git) |
| AraMed | 2024 | Question answering | Biomedical | Restricted | Non-standard terms | [OSACT](https://aclanthology.org/2024.osact-1.6/) | Not stated in the paper (on request) |
| AraSTEM | 2024 | Question answering | Biomedical, Scientific, Educational | Stated, no location | Not stated | [arXiv](https://arxiv.org/abs/2501.00559) | Not stated in the paper |
| ArQuAD | 2024 | Question answering | Wikipedia | Repository | Non-standard terms | [Cognitive Computation](https://link.springer.com/article/10.1007/s12559-024-10248-6) | [GitHub](https://github.com/RashaMObeidat/ArQuAD) |
| AuRED | 2024 | Text classification | Social media | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.3/) | [GitHub](https://github.com/Fatima-Haouari/AuRED) |
| Belebele | 2024 | Question answering | Wikipedia, Other | Repository | CC-BY-SA4.0 | [ACL](https://aclanthology.org/2024.acl-long.44/) | [Project site](https://dl.fbaipublicfiles.com/belebele/Belebele.zip) |
| BLEnD | 2024 | Question answering | Culture | Repository | CC-BY-SA-4.0 | [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8eb88844dafefa92a26aaec9f3acad93-Abstract-Datasets_and_Benchmarks_Track.html) | [GitHub](https://github.com/nlee0212/BLEnD) |
| BorderLines | 2024 | Question answering | Wikipedia, Other | Repository | Not stated | [NAACL](https://aclanthology.org/2024.naacl-long.213/) | [GitHub](https://github.com/manestay/borderlines) |
| CIDAR | 2024 | General-purpose | General, Culture | Repository | APACHE-2.0 | [Findings of ACL](https://aclanthology.org/2024.findings-acl.764/) | [Hugging Face](https://huggingface.co/datasets/arbml/CIDAR) |
| Event-Arguments Corpus | 2024 | Sequence labelling and information extraction | General, News | Restricted | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.26/) | [Birzeit University](https://sina.birzeit.edu/wojood) |
| Gazelle | 2024 | General-purpose | General, Educational | Not reported | Not stated | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.941/) | Not stated in the paper |
| HumVI | 2024 | Text classification | News, Other | Repository | MIT (release) | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.743/) | [GitHub](https://github.com/dataminr-ai/humvi-dataset) |
| m-ArenaHard | 2024 | General-purpose | General | Repository | APACHE-2.0 (release) | [arXiv](https://arxiv.org/abs/2412.04261) | [Hugging Face](https://hf.co/datasets/CohereForAI/m-ArenaHard) |
| MultiMUC | 2024 | Sequence labelling and information extraction | News | Repository | MIT (release) | [EACL](https://aclanthology.org/2024.eacl-long.21/) | [GitHub](https://github.com/wgantt/multimuc) |
| PARSEME-AR | 2024 | Sequence labelling and information extraction | News | Repository | CC-BY-4.0 (release) | [Language Resources and Evaluation](https://link.springer.com/article/10.1007/s10579-024-09763-7) | [GitLab](https://gitlab.com/parseme/parseme_corpus_ar) |
| ReadMe++ | 2024 | Text classification | General, Wikipedia, News, Social media, Literature, Legal, Educational | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2024.emnlp-main.682/) | [GitHub](https://github.com/tareknaous/readme) |
| SIB-200 | 2024 | Text classification | Wikipedia, Other | Repository | CC-BY-SA-4.0 | [EACL](https://aclanthology.org/2024.eacl-long.14/) | [GitHub](https://github.com/dadelani/SIB-200) |
| Wikidata Demographic Dataset | 2024 | Text classification | Social media, Wikipedia | Project site | Not stated | [ArabicNLP](https://aclanthology.org/2024.arabicnlp-1.1/) | [QCRI](https://alt.qcri.org/resources/WikidataDemographics.zip) |
| Wild2MaxDiacs / WikiNewsMaxDiacs | 2024 | Sequence labelling and information extraction | General, News, Literature, Legal, Other | Repository | CC-BY-SA-4.0 (release) | [ACL](https://aclanthology.org/2024.acl-long.792/) | [GitHub](https://github.com/CAMeL-Lab/wild_diacritics) |
| 3LM | 2025 | Question answering | Scientific, Educational, Other | Repository | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.4/) | [GitHub](https://github.com/tiiuae/3LM-benchmark) |
| ADMD (Arabic Depth Mini Dataset) | 2025 | Question answering | General, Religious, Scientific, Culture | Repository | MIT (release) | [arXiv](https://arxiv.org/abs/2506.01920) | [Hugging Face](https://huggingface.co/datasets/riotu-lab/ADMD) |
| ALARB | 2025 | Question answering | Legal | Repository | APACHE-2.0 (release) | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.32/) | [Hugging Face](https://huggingface.co/datasets/THIQAH-RD/ALARB) |
| ArabCulture Commonsense | 2025 | Question answering | Culture | Repository | CC-BY-NC-SA-4.0 (release) | [ACL](https://aclanthology.org/2025.acl-long.380/) | [Hugging Face](https://huggingface.co/datasets/MBZUAI/ArabCulture) |
| Arabic LLM Safeguard Dataset | 2025 | General-purpose | Culture, Other | Repository | Not stated | [NAACL](https://aclanthology.org/2025.naacl-long.285/) | [GitHub](https://github.com/mbzuai-nlp/Arabic_safety_evaluation) |
| ArabicSense | 2025 | Text classification | General, Wikipedia, Culture | Repository | MIT (release) | [WACL](https://aclanthology.org/2025.wacl-1.1.pdf) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| AraEventCoref | 2025 | Sequence labelling and information extraction | News | Repository | APACHE-2.0 (release) | [ACM TALLIP](https://dl.acm.org/doi/epdf/10.1145/3743047) | [Hugging Face](https://huggingface.co/datasets/AldawsariNLP/AraEventCoref) |
| ARAFA | 2025 | Text classification | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [Research Square](https://doi.org/10.21203/rs.3.rs-7335564/v1) | [Zenodo](https://zenodo.org/records/15020544) |
| AraFinNews | 2025 | Summarization | News, Finance | Repository | CC-BY-NC-4.0 (release) | [IEEE BigData](https://doi.org/10.1109/BigData66926.2025.11400861) | [GitHub](https://github.com/ArabicNLP-UK/AraFinNews) |
| AraHalluEval | 2025 | Question answering | General | Repository | Not stated | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.12.pdf) | [GitHub](https://github.com/aishaalansari57/AraHalluEval) |
| AraTable | 2025 | Question answering | General, Wikipedia, Other | Repository | CC0-1.0 (release) | [arXiv](https://arxiv.org/abs/2507.18442) | [GitHub](https://github.com/rana-alshaikh/AraTable-Benchmark) |
| AraTrust | 2025 | Question answering | General, Biomedical, Other | Repository | MIT (release) | [COLING](https://aclanthology.org/2025.coling-main.579/) | [Hugging Face](https://huggingface.co/datasets/asas-ai/AraTrust) |
| BAREC | 2025 | Text classification | General, Literature, Educational | Project site | CC-BY-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2025.findings-acl.842/) | [CAMeL Lab](http://barec.camel-lab.com) |
| BenchMAX | 2025 | General-purpose | General, Scientific, Other | Repository | CC-BY-4.0 (release) | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.909.pdf) | [Hugging Face](https://huggingface.co/collections/LLaMAX/benchmax-674d7a815a57baf97b5539f4) |
| BordIRLines | 2025 | Question answering | Wikipedia, Other | Repository | MIT (release) | [Findings of ACL](https://aclanthology.org/2025.findings-acl.219.pdf) | [Hugging Face](https://huggingface.co/datasets/borderlines/bordirlines) |
| CaLMQA | 2025 | Question answering | Web, Social media, Culture | Repository | MIT | [ACL](https://aclanthology.org/2025.acl-long.578.pdf) | [GitHub](https://github.com/2015aroras/CaLMQA) |
| CARE | 2025 | General-purpose | Culture | Repository | MIT (release) | [EMNLP](https://aclanthology.org/2025.emnlp-main.1669.pdf) | [GitHub](https://github.com/Guochry/CARE) |
| EverGreenQA | 2025 | Text classification | General | Repository | MIT | [EMNLP](https://aclanthology.org/2025.emnlp-main.434.pdf) | [GitHub](https://github.com/s-nlp/Evergreen) |
| Fann or Flop | 2025 | Semantic analysis | Literature | Repository | APACHE-2.0 (release) | [EMNLP](https://aclanthology.org/2025.emnlp-main.1023/) | [Hugging Face](https://huggingface.co/datasets/omkarthawakar/FannOrFlop) |
| Fleurs-SLU | 2025 | Text classification | Wikipedia, Other | Repository | CC-BY-SA-4.0 (release) | [OpenReview](https://openreview.net/forum?id=Tqj3fYqhwS) | [Hugging Face](https://huggingface.co/datasets/WueNLP/sib-fleurs) |
| GATmath & GATLc | 2025 | Question answering | Educational | Restricted | CC-BY-NC-SA (release) | [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0329129#amendment-0) | [Kaggle](https://kaggle.com/datasets/c1adf50de06a2d0ecce0141840f602d4de7d838e81224d9a7fc2af4f357e216c) |
| Global MMLU | 2025 | Question answering | General, Scientific, Educational | Repository | APACHE-2.0 | [ACL](https://aclanthology.org/2025.acl-long.919.pdf) | [Hugging Face](https://hf.co/datasets/CohereForAI/Global-MMLU) |
| How Much Do LLMs Hallucinate across Languages? | 2025 | Sequence labelling and information extraction | General, Wikipedia | Repository | Non-standard terms | [EMNLP](https://aclanthology.org/2025.emnlp-main.1481/) | [GitHub](https://github.com/WorldHellow/mHallucinations-LLM) |
| M-RewardBench | 2025 | General-purpose | General | Repository | ODC-BY | [ACL](https://aclanthology.org/2025.acl-long.3.pdf) | [Hugging Face](https://hf.co/datasets/CohereLabsCommunity/multilingual-reward-bench) |
| MCLM | 2025 | Question answering | Scientific | Repository | MIT | [ACL](https://aclanthology.org/2025.acl-long.699/) | [GitHub](https://github.com/gauss5930/MCLM) |
| MedArabiQ | 2025 | Question answering | Biomedical, Educational | Repository | Non-standard terms | [MLHC (PMLR)](https://proceedings.mlr.press/v298/daoud25a.html) | [GitHub](https://github.com/nyuad-cai/MedArabiQ) |
| MIRACL-VISION | 2025 | Question answering | Wikipedia | Repository | CC-BY-SA-4.0 (release) | [arXiv](https://arxiv.org/abs/2505.11651) | [Hugging Face](https://huggingface.co/datasets/nvidia/miracl-vision) |
| MM-Eval | 2025 | Text classification | General, Other | Repository | CC-BY-SA-4.0 | [ICLR](https://iclr.cc/virtual/2026/10012639) | [GitHub](https://github.com/guijinSON/MM-Eval) |
| OntologyRAG-Q | 2025 | Question answering | Religious | Repository | Non-standard terms | [EMNLP](https://aclanthology.org/2025.emnlp-main.784.pdf) | [GitHub](https://github.com/sazani/OntologyRAG-Q.git) |
| Palm | 2025 | General-purpose | General, Culture | Restricted | CC-BY-NC-ND-4.0 (release) | [ACL](https://aclanthology.org/2025.acl-long.1579/) | [GitHub](https://github.com/UBC-NLP/palm) |
| PalmX 2025 | 2025 | Question answering | Web, Religious, Culture | Restricted | Non-standard terms | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-sharedtasks.107.pdf) | [GitHub](https://github.com/UBC-NLP/palmx_2025) |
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
| Kaleidoscope | 2026 | Question answering | Educational | Repository | APACHE-2.0 (release) | [OpenReview](https://openreview.net/challenge?redirect=%2Fforum%3Fid%3DzCYXhSy9UH) | [Hugging Face](https://hf.co/datasets/CohereForAI/kaleidoscope) |
| MAWARITH | 2026 | Question answering | Religious, Legal | Repository | Not stated | [arXiv](https://arxiv.org/abs/2603.07539) | [GitLab](https://gitlab.com/nlpresearcher/mawarith) |
| MedAraBench | 2026 | Question answering | Biomedical, Educational | Repository | Not stated | [OpenReview](https://openreview.net/forum?id=1BXojAgNrg) | [GitHub](https://github.com/nyuad-cai/MedAraBench) |
| MirathQA | 2026 | Question answering | Religious, Legal, Educational | Repository | CC-BY-4.0 (release) | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [Mendeley Data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| MultiWikiQA | 2026 | Question answering | Wikipedia | Repository | CC-BY-NC-SA-4.0 (release) | [LREC](https://lrec.elra.info/lrec2026-main-499) | [Hugging Face](https://huggingface.co/datasets/alexandrainst/multi-wiki-qa) |
| Muradif | 2026 | Semantic analysis | General | Repository | CC-BY-SA-4.0 (release) | [Findings of ACL](https://aclanthology.org/2026.findings-acl.1293.pdf) | [Project site](https://acr.ps/muradif) |
| Nahw | 2026 | Sequence labelling and information extraction | Educational | Repository | APACHE-2.0 (release) | [EACL](https://aclanthology.org/2026.eacl-long.296.pdf) | [GitHub](https://github.com/qcri/nahw-arabic-grammar-benchmark/) |
| Poly-FEVER | 2026 | Text classification | General, Wikipedia, Scientific | Repository | Not stated | [Findings of EMNLP](https://aclanthology.org/2026.findings-emnlp.540/) | [Hugging Face](https://huggingface.co/datasets/HanzhiZhang/Poly-FEVER) |
| Root-Pattern Morphology Evaluation | 2026 | Sequence labelling and information extraction | General | Repository | MIT (release) | [LREC](https://aclanthology.org/2026.lrec-1.923/) | [GitHub](https://github.com/YaraAlakeel/morphems_without_borders) |
| SAHM | 2026 | Question answering | Religious, Finance, Educational | Repository | CC-BY-NC-4.0 | [arXiv](https://arxiv.org/pdf/2604.19098v2) | [Hugging Face](https://huggingface.co/SahmBenchmark) |
| Telco-GAIA | 2026 | Question answering | Web, Other | Repository | CC-BY-NC-4.0 | [EMNLP Industry](https://aclanthology.org/2026.emnlp-industry.67/) | [Hugging Face](https://huggingface.co/datasets/kaust-generative-ai/telco-gaia) |

## Datasets with a stated reasoning objective

Reasoning is recorded as a capability flag, not as a task family (rule R3 of the codebook): it is set only when the paper explicitly states that the dataset assesses or trains reasoning. Each dataset below also appears in the role sections above.

| Dataset | Year | Role | Task | Reasoning type | Paper (venue) | Data (host) |
|---|---|---|---|---|---|---|
| TyDi QA | 2020 | Task-specific training, Evaluation benchmark | Question answering | Document-level (reasoning over long articles; primary tasks) | [TACL](https://aclanthology.org/2020.tacl-1.30/) | [GitHub](https://github.com/google-research-datasets/tydiqa) |
| XLEL-WD | 2022 | Task-specific training, Evaluation benchmark | Sequence labelling and information extraction | Temporal and spatial reasoning (stated as a requirement of the task; borderline under R3) | [MIA](https://aclanthology.org/2022.mia-1.5/) | [GitHub](https://github.com/adithya7/xlel-wd) |
| Arabic-ECQA / Arabic-OMCS | 2023 | Task-specific training | Machine translation | Commonsense | [Springer](https://link.springer.com/chapter/10.1007/978-3-031-42430-4_43) | [GitHub](https://github.com/MohamedELGhaly/Arabic-ECQA) |
| ArabicMMLU | 2024 | Evaluation benchmark | Question answering | General 'reasoning and knowledge' (generic statement) | [Findings of ACL](https://aclanthology.org/2024.findings-acl.334/) | [GitHub](https://github.com/mbzuai-nlp/ArabicMMLU) |
| BiMed1.3M | 2024 | Instruction tuning | General-purpose | Medical | [Findings of EMNLP](https://aclanthology.org/2024.findings-emnlp.989/) | [GitHub](https://github.com/mbzuai-oryx/BiMediX) |
| 3LM | 2025 | Evaluation benchmark | Question answering | Scientific/STEM | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.4/) | [GitHub](https://github.com/tiiuae/3LM-benchmark) |
| ALARB | 2025 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [ArabicNLP](https://aclanthology.org/2025.arabicnlp-main.32/) | [Hugging Face](https://huggingface.co/datasets/THIQAH-RD/ALARB) |
| ArabCulture Commonsense | 2025 | Evaluation benchmark | Question answering | Commonsense | [ACL](https://aclanthology.org/2025.acl-long.380/) | [Hugging Face](https://huggingface.co/datasets/MBZUAI/ArabCulture) |
| ArabicSense | 2025 | Task-specific training, Evaluation benchmark | Text classification | Commonsense | [WACL](https://aclanthology.org/2025.wacl-1.1.pdf) | [Hugging Face](https://huggingface.co/datasets/Kamyar-zeinalipour/ArabicSense) |
| AraTable | 2025 | Evaluation benchmark | Question answering | Mathematical | [arXiv](https://arxiv.org/abs/2507.18442) | [GitHub](https://github.com/rana-alshaikh/AraTable-Benchmark) |
| BenchMAX | 2025 | Evaluation benchmark | General-purpose | Mathematical | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.909.pdf) | [Hugging Face](https://huggingface.co/collections/LLaMAX/benchmax-674d7a815a57baf97b5539f4) |
| Fann or Flop | 2025 | Evaluation benchmark | Semantic analysis | Interpretive/cultural | [EMNLP](https://aclanthology.org/2025.emnlp-main.1023/) | [Hugging Face](https://huggingface.co/datasets/omkarthawakar/FannOrFlop) |
| GATmath & GATLc | 2025 | Evaluation benchmark | Question answering | Mathematical | [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0329129#amendment-0) | [Kaggle](https://kaggle.com/datasets/c1adf50de06a2d0ecce0141840f602d4de7d838e81224d9a7fc2af4f357e216c) |
| M-RewardBench | 2025 | Evaluation benchmark | General-purpose | Inherited from RewardBench (math/code) | [ACL](https://aclanthology.org/2025.acl-long.3.pdf) | [Hugging Face](https://hf.co/datasets/CohereLabsCommunity/multilingual-reward-bench) |
| MCLM | 2025 | Evaluation benchmark | Question answering | Mathematical | [ACL](https://aclanthology.org/2025.acl-long.699/) | [GitHub](https://github.com/gauss5930/MCLM) |
| MedArabiQ | 2025 | Evaluation benchmark | Question answering | Medical | [MLHC (PMLR)](https://proceedings.mlr.press/v298/daoud25a.html) | [GitHub](https://github.com/nyuad-cai/MedArabiQ) |
| SmolKalam | 2025 | Instruction tuning | General-purpose | Reasoning traces in SFT data | [arXiv](https://arxiv.org/abs/2511.18411) | [Hugging Face](https://huggingface.co/datasets/SultanR/smolkalam) |
| XRAG | 2025 | Evaluation benchmark | Question answering | Cross-document | [Findings of EMNLP](https://aclanthology.org/2025.findings-emnlp.849.pdf) | [Hugging Face](https://huggingface.co/datasets/AmazonScience/XRAG) |
| AraLingBench | 2026 | Evaluation benchmark | Question answering | Grammatical | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.45/) | Not stated in the paper |
| Double-Bench | 2026 | Evaluation benchmark | Question answering | Multi-step | [AAAI](https://doi.org/10.1609/aaai.v40i39.40574) | [Project site](https://double-bench.github.io) |
| HALA | 2026 | Instruction tuning | General-purpose | Instruction content | [AbjadNLP](https://aclanthology.org/2026.abjadnlp-1.32/) | [Hugging Face](https://huggingface.co/collections/hammh0a/hala) |
| Kaleidoscope | 2026 | Evaluation benchmark | Question answering | Interpretive/cultural | [OpenReview](https://openreview.net/challenge?redirect=%2Fforum%3Fid%3DzCYXhSy9UH) | [Hugging Face](https://hf.co/datasets/CohereForAI/kaleidoscope) |
| MAWARITH | 2026 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [arXiv](https://arxiv.org/abs/2603.07539) | [GitLab](https://gitlab.com/nlpresearcher/mawarith) |
| MirathQA | 2026 | Task-specific training, Evaluation benchmark | Question answering | Legal/inheritance | [Data in Brief](https://www.sciencedirect.com/science/article/pii/S2352340926001423?via%3Dihub) | [Mendeley Data](https://data.mendeley.com/datasets/7jhycpbdpw/4) |
| SAHM | 2026 | Task-specific training, Evaluation benchmark | Question answering | Financial/Shariah | [arXiv](https://arxiv.org/pdf/2604.19098v2) | [Hugging Face](https://huggingface.co/SahmBenchmark) |
| Telco-GAIA | 2026 | Evaluation benchmark | Question answering | Multi-step | [EMNLP Industry](https://aclanthology.org/2026.emnlp-industry.67/) | [Hugging Face](https://huggingface.co/datasets/kaust-generative-ai/telco-gaia) |

## Data, code, and reproduction

`run_all.sh` regenerates, from `data/` and `provenance/`, the statistics behind the numbers of the paper, the LaTeX tables that the paper takes from generated files (Tables 8, 10, 11, 13, 15, and 16, and the appendix Tables A.1, B.1, and B.2), and the results figures (Figs. 3 to 11). The other tables of the paper are written in the manuscript sources. Fig. 1 (the methodology pipeline) and Fig. 2 (the PRISMA flow diagram) are drawn separately, and the PRISMA counts are taken from the screening records (see `logs/eligibility_decisions.md`); they are not computed by these scripts.

```bash
pip install -r requirements.txt
bash run_all.sh
```

`run_all.sh` writes these files into `outputs/` and then runs `scripts/check_paper_numbers.py`, which recomputes 139 headline numbers of the paper from `data/`, `provenance/`, and `outputs/` and compares them with the values of the paper as entered in that script (the script does not read the manuscript files). The scripts need Python 3 with matplotlib and numpy (`requirements.txt`); they run from the repository root.

| Path | Content |
|---|---|
| `data/catalogue.json`, `data/catalogue.csv` | The coded catalogue, one record per row (170 records): codes, the extraction-workbook cells, and the evidence behind every code. The CSV flattens the nested fields. Field definitions are in the codebook. |
| `data/MSA_Survey_Workbook.xlsx` | The survey workbook in its original format: sheet Datasets lists the 446 screened records (one row per paper after removing duplicates) with a Screening outcome column whose totals equal the PRISMA flow (244 excluded on title and abstract, 1 not retrieved, 31 excluded at full text, 170 included); sheet Working_Sheet holds the 170 included records with the extraction columns. |
| `data/MSA_catalogue_170.xlsx` | The catalogue as a workbook: one row per record with the extraction-workbook columns and the main coded columns, plus the codebook and a README sheet. |
| `data/msa_tier_evidence.json` | Per record: the MSA evidence tier, the three variety questions, and the evidence behind them. |
| `data/qc_sup.json`, `data/access_sup.json`, `data/origin_sup.json`, `data/sup_percode.json` | Supplementary code sets: quality-control practices; access, licence, and version classes; origin of the data; size and source indicators. |
| `data/channel.json`, `data/keymap.json`, `data/paper_links.json`, `data/paper_venues.json` | Publication channel, BibTeX keys, and the paper links and venue labels used on this page. |
| `provenance/reuse_edges.json` | The reuse network: each link with the reused resource, the reuse mode, the stated version, a supporting passage, and `verification` (`verified`, or `pending` for a link without a supporting passage). |
| `provenance/upstream_links.json` | Paper and data links of the upstream resources. |
| `provenance/reuse_status_by_record.json` | Per record: verified reuse, pending reuse link only, or no reuse link. |
| `codebook/codebook.md` | Field dictionary and coding rules (R1 to R6, Rulings 1 to 5, S1, A1, L1, SP1 to SP6, provenance, completeness). |
| `scripts/` | Analysis scripts (`rq1.py` to `rq5.py`, `reftables.py`, `completeness.py`, `sensitivity.py`, `catalogue.py`, `appendix_sup.py`, shared definitions in `msa_common.py`), `check_paper_numbers.py`, and `make_readme.py`, which builds this page from the catalogue. |
| `outputs/` | The generated statistics, the generated LaTeX tables, and the results figures as used in the paper. |
| `logs/change_log.json`, `logs/eligibility_decisions.md` | The changes applied to the catalogue from 4 to 24 November 2026, with their basis (the changes of the October 2026 re-checks are not in it), and the eligibility decisions. |
| `logs/prisma_single_flow.csv`, `logs/prisma_single_flow_records.csv` | The PRISMA flow of Fig. 2 record by record: one row per identified record (494; route, duplicate of, stage and criterion of that record, catalogue record) and one row per paper (446; all its records, the furthest stage reached, the criterion at that stage, the catalogue record). Ids: R, records of the original search; X, extended searches around the pre-training corpora; U and N, citation searching. |

## Licence and citation

Code: MIT. Catalogue, codebook, logs, and documentation: CC BY 4.0. The supporting passages are short quotations from the cited papers and remain under their authors' copyright. To add a dataset or report an error, please open an issue.

Please cite the paper (see `CITATION.cff`). The publication details and DOI will be added here once available.

```bibtex
@article{202612.0219,
	doi = {10.20944/preprints202612.0219.v1},
	url = {https://doi.org/10.20944/preprints202612.0219.v1},
	year = 2026,
	month = {December},
	publisher = {Preprints},
	author = {Serry Sibaee and Hasan Akhras and Adel Ammar and Wadii Boulila},
	title = {Modern Standard Arabic Datasets in the Foundation-Model Era: A Systematic Review Across the Data Lifecycle},
	journal = {Preprints}
}

```
