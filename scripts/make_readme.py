"""Builds README.md: a browsable list of the catalogued datasets by lifecycle role, generated from data/catalogue.json.
Run from the repository root:  python scripts/make_readme.py"""
import json, re
cat = json.load(open("data/catalogue.json"))
PL = json.load(open("data/paper_links.json"))  # paper links from the bibliography, for records whose workbook link is not a paper link
def plink(m):
    x = m.get("xl", {})
    for v in (x.get("new link"), PL.get(str(m["ref"])), x.get("link")):
        if str(v or "").startswith("http"): return str(v).strip()
    return ""
ROLE = [("PT", "Pre-training corpora"), ("IT", "Instruction-tuning data"), ("TS", "Task-specific training data"), ("EB", "Evaluation benchmarks")]
TASK = {"QA": "Question answering", "TC": "Text classification", "GP": "General-purpose", "SL": "Sequence labelling and information extraction", "SEM": "Semantic analysis", "MT": "Machine translation", "SUM": "Summarization"}
DOM = {"Gen": "General", "Web": "Web", "News": "News", "Soc": "Social media", "Lit": "Literature", "Rel": "Religious", "Edu": "Educational", "Sci": "Scientific", "Leg": "Legal", "Bio": "Biomedical", "Fin": "Finance", "Cult": "Culture", "Wiki": "Wikipedia", "Oth": "Other"}
ACC = {"Repo": "Repository", "Proj": "Project site", "Restr": "Restricted", "Claim": "Stated, no location", "Paper": "Paper page only", "NR": "Not reported"}
LIC = re.compile(r"(CC[ -]?BY(?:[ -](?:NC|SA|ND))*(?:[ -]?\d\.\d)?|CC0(?:[ -]?\d\.\d)?|MIT|Apache[ -]?2\.0|GPL[- ]?v?\d(?:\.\d)?|ODC-BY|ODbL|CDLA[\w .-]*\d\.\d|BSD[- ]?\d?)", re.I)
def lic(m):
    if m["lic"] in ("Std", "Std*"):
        x = LIC.search(str(m.get("lic_observed") or ""))
        name = x.group(1).upper().replace(" ", "-") if x else ("CC-BY-SA-3.0" if "ShareAlike License 3.0" in str(m.get("lic_observed")) else "Standard licence")
        return name + ("" if m["lic"] == "Std" else " (release)")
    return "Non-standard terms" if m["lic"] == "Vague" else "Not stated"
def url(s):
    s = str(s or "")
    x = re.search(r"https?://[^\s;,)\]]+", s)
    if x: return x.group(0).rstrip(".")
    x = re.search(r"\b((?:github\.com|hf\.co|huggingface\.co|kaggle\.com)/[^\s;,)\]]+)", s)
    return "https://" + x.group(1).rstrip(".") if x else ""
def rea(m):
    r = m["reasoning"]
    if r == "none": return ""
    r = esc(r[7:] if r.startswith("other: ") else r)
    return r[0].upper() + r[1:]
# Link labels: the venue of the paper link and the host of the data link, as shown in the tables.
ACL = {"acl-main": "ACL", "acl-long": "ACL", "fever": "FEVER", "lrec": "LREC", "lrec-main": "LREC-COLING", "wanlp": "WANLP",
       "arabicnlp": "ArabicNLP", "arabicnlp-main": "ArabicNLP", "arabicnlp-sharedtasks": "ArabicNLP", "eacl-long": "EACL",
       "findings-emnlp": "Findings of EMNLP", "findings-acl": "Findings of ACL", "bea": "BEA", "emnlp-main": "EMNLP",
       "loreslm": "LoResLM", "naacl-long": "NAACL", "wacl": "WACL", "wmt": "WMT", "abjadnlp": "AbjadNLP",
       "emnlp-industry": "EMNLP Industry", "coling-main": "COLING", "coling": "COLING", "osact": "OSACT", "tacl": "TACL",
       "naacl-main": "NAACL", "mia": "MIA"}
VENUE = json.load(open("data/paper_venues.json"))  # venue of the linked paper, for links outside the ACL Anthology and arXiv
def venue(m, p):
    a = re.search(r"aclanthology\.org/\d{4}\.([a-z-]+?)(?:-\d+)?\.", p)
    if a: return ACL[a.group(1)]
    if "arxiv.org" in p: return "arXiv"
    return VENUE[str(m["ref"])]
HOST = [("github.io", "Project site"), ("github.com", "GitHub"), ("gitlab.com", "GitLab"), ("huggingface.co", "Hugging Face"), ("hf.co", "Hugging Face"),
        ("kaggle", "Kaggle"), ("zenodo", "Zenodo"), ("mendeley.com", "Mendeley Data"), ("osf.io", "OSF"), ("camel-lab.com", "CAMeL Lab"),
        ("birzeit.edu", "Birzeit University"), ("qcri.org", "QCRI"), ("baai.ac.cn", "BAAI"), ("mega.nz", "MEGA")]
def host(d):
    return next((h for k, h in HOST if k in d.lower()), "Project site")
def esc(s): return str(s).replace("|", "/")
# Data locations identified from the paper (acc3.location_identified = yes) that the legacy access text does not carry as a URL.
# ALARB: target of the hyperlinked word in the paper (arXiv HTML), huggingface.co/datasets/HarethahMo/ALARB, which resolves to THIQAH-RD/ALARB.
# SPIRAL: the MEGA download address in Note 1 of the chapter. SmolKalam: the Hugging Face page named by the paper (SultanR/smolkalam).
DATA_LOC = {5: "https://huggingface.co/datasets/THIQAH-RD/ALARB",
            6: "https://mega.nz/file/sa50BaKL#i9qjD52tt-QzLiKWM-rOQ9XrC1anyOwSOJ_kpzutN7M",
            39: "https://huggingface.co/datasets/SultanR/smolkalam"}
def dcell(m):
    d = url(m["access_stated"]) if m["access"] in ("Repo", "Proj", "Restr") else ""
    a = m.get("acc3", {})
    if not d and a.get("location_identified") == "yes":
        d = DATA_LOC.get(m["ref"], "")
    if d: return "[" + host(d) + "](" + d + ")"
    if a.get("location_identified") == "not established": return "Not established"
    if a.get("location_identified") == "yes": return "Location identified, no link"
    return "Not stated in the paper" + (" (on request)" if a.get("access_conditions") == "on request" else "")
RSEC = "Datasets with a stated reasoning objective"
RNAME = {"PT": "Pre-training", "IT": "Instruction tuning", "TS": "Task-specific training", "EB": "Evaluation benchmark"}
out = []
A = out.append
A("# MSA Datasets")
A("")
A("A curated list of **Modern Standard Arabic (MSA) datasets** from the foundation-model era (2020-2026), organised by their role in the model lifecycle, together with the data and code behind the list.")
A("")
A('This repository accompanies the systematic review **"Modern Standard Arabic Datasets in the Foundation-Model Era: A Systematic Review across the Data Lifecycle"** by Serry Sibaee, Hasan Akhras, Adel Ammar, and Wadii Boulila (Robotics and Internet of Things Laboratory, Prince Sultan University), 2026. Paper link: to be added.')
A("")
A(f"The list covers **{len(cat)} records**. Each dataset is described by its task, domain, access, and licence as stated by its paper or observed at its release (checks of 3, 22, and 24 November 2026). A dataset with two roles appears under both. Each paper link is labelled with its venue (for preprints, the preprint server), and each data link with the platform that hosts the data. Where the paper (or, for a corpus released without a paper, its card) names no location of the data, the data column says \"Not stated in the paper\", with \"(on request)\" where the paper says the data are available from the authors; \"Not established\" marks the records whose full text could not be read. Copies of the data found only by search are not linked (codebook, rule R5). Datasets whose paper explicitly states a reasoning objective are also listed together in a [separate section](#datasets-with-a-stated-reasoning-objective).")
A("")
A("## Contents")
A("")
for k, lab in ROLE:
    n = sum(1 for m in cat if k in m["role"].split("/"))
    A(f"- [{lab}](#{lab.lower().replace(' ', '-')}) ({n})")
A(f"- [{RSEC}](#{RSEC.lower().replace(' ', '-')}) ({sum(1 for m in cat if rea(m))})")
A("- [Data, code, and reproduction](#data-code-and-reproduction)")
A("- [Licence and citation](#licence-and-citation)")
A("")
for k, lab in ROLE:
    rows = sorted([m for m in cat if k in m["role"].split("/")], key=lambda m: (int(m["year"]), m["name"].lower()))
    A(f"## {lab}")
    A("")
    A("| Dataset | Year | Task | Domain | Access | Licence | Paper (venue) | Data (host) |")
    A("|---|---|---|---|---|---|---|---|")
    for m in rows:
        p = plink(m)
        dom = ", ".join(DOM.get(x.strip(), x.strip()) for x in m["domain"].split(","))
        A(f"| {esc(m['name'])} | {m['year']} | {TASK[m['task']]} | {dom} | {ACC[m['access']]} | {lic(m)} | {'[' + venue(m, p) + '](' + p + ')' if p else ''} | {dcell(m)} |")
    A("")
A(f"## {RSEC}")
A("")
A("Reasoning is recorded as a capability flag, not as a task family (rule R3 of the codebook): it is set only when the paper explicitly states that the dataset assesses or trains reasoning. Each dataset below also appears in the role sections above.")
A("")
A("| Dataset | Year | Role | Task | Reasoning type | Paper (venue) | Data (host) |")
A("|---|---|---|---|---|---|---|")
for m in sorted([m for m in cat if rea(m)], key=lambda m: (int(m["year"]), m["name"].lower())):
    p = plink(m)
    role = ", ".join(RNAME[x] for x in m["role"].split("/"))
    A(f"| {esc(m['name'])} | {m['year']} | {role} | {TASK[m['task']]} | {rea(m)} | {'[' + venue(m, p) + '](' + p + ')' if p else ''} | {dcell(m)} |")
A("")
A("## Data, code, and reproduction")
A("")
A("`run_all.sh` regenerates, from `data/` and `provenance/`, the statistics behind the numbers of the paper, the LaTeX tables that the paper takes from generated files (Tables 8, 10, 11, 13, 15, and 16, and the appendix Tables A.1, B.1, and B.2), and the results figures (Figs. 3 to 11). The other tables of the paper are written in the manuscript sources. Fig. 1 (the methodology pipeline) and Fig. 2 (the PRISMA flow diagram) are drawn separately, and the PRISMA counts are taken from the screening records (see `logs/eligibility_decisions.md`); they are not computed by these scripts.")
A("")
A("```bash\npip install -r requirements.txt\nbash run_all.sh\n```")
A("")
import re as _re
NCHECK = len(_re.findall(r'^    \("', open("scripts/check_paper_numbers.py").read(), _re.M)) + len(_re.findall(r'\), \("', open("scripts/check_paper_numbers.py").read()))
A(f"`run_all.sh` writes these files into `outputs/` and then runs `scripts/check_paper_numbers.py`, which recomputes {NCHECK} headline numbers of the paper from `data/`, `provenance/`, and `outputs/` and compares them with the values of the paper as entered in that script (the script does not read the manuscript files). The scripts need Python 3 with matplotlib and numpy (`requirements.txt`); they run from the repository root.")
A("")
A("| Path | Content |")
A("|---|---|")
for a, b in [
    ("`data/catalogue.json`, `data/catalogue.csv`", f"The coded catalogue, one record per row ({len(cat)} records): codes, the extraction-workbook cells, and the evidence behind every code. The CSV flattens the nested fields. Field definitions are in the codebook."),
    ("`data/MSA_Survey_Workbook.xlsx`", "The survey workbook in its original format: sheet Datasets lists the 446 screened records (one row per paper after removing duplicates) with a Screening outcome column whose totals equal the PRISMA flow (244 excluded on title and abstract, 1 not retrieved, 31 excluded at full text, 170 included); sheet Working_Sheet holds the 170 included records with the extraction columns."),
    ("`data/MSA_catalogue_170.xlsx`", "The catalogue as a workbook: one row per record with the extraction-workbook columns and the main coded columns, plus the codebook and a README sheet."),
    ("`data/msa_tier_evidence.json`", "Per record: the MSA evidence tier, the three variety questions, and the evidence behind them."),
    ("`data/qc_sup.json`, `data/access_sup.json`, `data/origin_sup.json`, `data/sup_percode.json`", "Supplementary code sets: quality-control practices; access, licence, and version classes; origin of the data; size and source indicators."),
    ("`data/channel.json`, `data/keymap.json`, `data/paper_links.json`, `data/paper_venues.json`", "Publication channel, BibTeX keys, and the paper links and venue labels used on this page."),
    ("`provenance/reuse_edges.json`", "The reuse network: each link with the reused resource, the reuse mode, the stated version, a supporting passage, and `verification` (`verified`, or `pending` for a link without a supporting passage)."),
    ("`provenance/upstream_links.json`", "Paper and data links of the upstream resources."),
    ("`provenance/reuse_status_by_record.json`", "Per record: verified reuse, pending reuse link only, or no reuse link."),
    ("`codebook/codebook.md`", "Field dictionary and coding rules (R1 to R6, Rulings 1 to 5, S1, A1, L1, SP1 to SP6, provenance, completeness)."),
    ("`scripts/`", "Analysis scripts (`rq1.py` to `rq5.py`, `reftables.py`, `completeness.py`, `sensitivity.py`, `catalogue.py`, `appendix_sup.py`, shared definitions in `msa_common.py`), `check_paper_numbers.py`, and `make_readme.py`, which builds this page from the catalogue."),
    ("`outputs/`", "The generated statistics, the generated LaTeX tables, and the results figures as used in the paper."),
    ("`logs/change_log.json`, `logs/eligibility_decisions.md`", "The changes applied to the catalogue from 4 to 24 November 2026, with their basis (the changes of the October 2026 re-checks are not in it), and the eligibility decisions."),
    ("`logs/prisma_single_flow.csv`, `logs/prisma_single_flow_records.csv`", "The PRISMA flow of Fig. 2 record by record: one row per identified record (494; route, duplicate of, stage and criterion of that record, catalogue record) and one row per paper (446; all its records, the furthest stage reached, the criterion at that stage, the catalogue record). Ids: R, records of the original search; X, extended searches around the pre-training corpora; U and N, citation searching."),
]:
    A(f"| {a} | {b} |")
A("")
A("## Licence and citation")
A("")
A("Code: MIT. Catalogue, codebook, logs, and documentation: CC BY 4.0. The supporting passages are short quotations from the cited papers and remain under their authors' copyright. To add a dataset or report an error, please open an issue.")
A("")
A("Please cite the paper (see `CITATION.cff`). The publication details and DOI will be added here once available.")
open("README.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("README.md written:", len(out), "lines")
