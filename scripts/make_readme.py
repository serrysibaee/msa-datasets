"""Builds README.md: a browsable list of the catalogued datasets by lifecycle role, generated from data/catalogue.json.
Run from the repository root:  python scripts/make_readme.py"""
import json, re
cat = json.load(open("data/catalogue.json"))
PL = json.load(open("data/paper_links.json"))  # paper links from the bibliography, for records whose extraction-sheet link is not a paper link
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
        t = str(m["acc3"].get("licence_text") or "")
        x = LIC.search(t)
        name = x.group(1).upper().replace(" ", "-") if x else ("CC-BY-SA-3.0" if "ShareAlike License 3.0" in t else "Standard licence")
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
       "naacl-main": "NAACL", "mia": "MIA", "findings-eacl": "Findings of EACL", "swisstext": "SwissText"}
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
# Data locations identified from the paper (acc3.location_identified = yes) that the access text does not carry as a URL.
# ALARB: target of the hyperlinked word in the paper (arXiv HTML), huggingface.co/datasets/HarethahMo/ALARB, which resolves to THIQAH-RD/ALARB.
# SPIRAL: the MEGA download address in Note 1 of the chapter. SmolKalam: the Hugging Face page named by the paper (SultanR/smolkalam).
DATA_LOC = {5: "https://huggingface.co/datasets/THIQAH-RD/ALARB",
            6: "https://mega.nz/file/sa50BaKL#i9qjD52tt-QzLiKWM-rOQ9XrC1anyOwSOJ_kpzutN7M",
            39: "https://huggingface.co/datasets/SultanR/smolkalam"}
def dcell(m):
    d = url(m["acc3"].get("location_where")) if m["access"] in ("Repo", "Proj", "Restr") else ""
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
A("A curated list of Arabic datasets of the foundation-model era (2020-2026) whose Arabic text is more than 75 percent **Modern Standard Arabic (MSA)**, organised by their role in the model lifecycle, together with the data and code behind the list. For every dataset the evidence for its MSA share (the authors' statement, counts by variety, a documented source rule, or a sample of the release) is recorded in `data/catalogue.json` and in the sheet Evidence of the workbook.")
A("")
A('This repository accompanies the systematic review **"Modern Standard Arabic Datasets in the Foundation-Model Era: A Systematic Review across the Data Lifecycle"** by Serry Sibaee, Hasan Akhras, Adel Ammar, Yasser Alhabashi, and Wadii Boulila (Robotics and Internet of Things Laboratory, Prince Sultan University), 2026. Paper link: to be added.')
A("")
A(f"The list covers **{len(cat)} records**. Each dataset is described by its task, domain, access, and licence as stated by its paper or observed at its release (inspections between 3 November and 13 December 2026). A dataset with two roles appears under both. Each paper link is labelled with its venue (for preprints, the preprint server), and each data link with the platform that hosts the data. Where the paper (or, for a corpus released without a paper, its card) names no location of the data, the data column says \"Not stated in the paper\", with \"(on request)\" where the paper says the data are available from the authors; \"Not established\" marks the records whose full text could not be read. Copies of the data found only by search are not linked (codebook, rule R5). Datasets whose paper explicitly states a reasoning objective are also listed together in a [separate section](#datasets-with-a-stated-reasoning-objective).")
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
A("`run_all.sh` regenerates, from `data/`, `provenance/`, and `logs/`, every statistic behind the numbers of the paper, the LaTeX tables and figures that the paper takes from generated files, the tables of the online supplement, and this README; it then runs `scripts/check_paper_numbers.py`, which reads the numbers printed in the paper sources (`paper/*.tex`) and compares them with the regenerated statistics. The PRISMA counts are recomputed from the screening ledger by `scripts/prisma_counts.py`. The PRISMA diagram and the methodology figure are drawn in the manuscript sources.")
A("")
A("```bash\npip install -r requirements.txt\nbash run_all.sh\n```")
A("")
import re as _re
NCHECK = len(_re.findall(r'^c\("', open("scripts/check_paper_numbers.py").read(), _re.M))
A(f"The checker holds {NCHECK} checks, each anchored on a sentence of the paper; `run_all.sh` ends with `{NCHECK} of {NCHECK} checks passed` when the paper and the data agree.")
A("")
A("| Path | Content |")
A("|---|---|")
for a, b in [
    ("`data/catalogue.json`, `data/catalogue.csv`", f"The coded catalogue, one record per row ({len(cat)} records): codes, the extraction-sheet cells, the three access fields, the three variety questions, the size record, and the evidence that MSA is above 75 percent of the Arabic text (statement, counts, source rule, sample). The CSV is a flat view of the main codes."),
    ("`data/MSA_Survey_Workbook.xlsx`", "The survey workbook: the screened records with their outcome and criterion, the included records with the extraction sheet, and the sheet Evidence with the IC2 evidence and the independent checks of every record."),
    ("`data/qc_sup.json`, `data/access_sup.json`, `data/origin_sup.json`, `data/sup_percode.json`", "Supplementary code sets: quality-control practices; access, licence, and version classes; origin of the data; size and source indicators."),
    ("`data/channel.json`, `data/keymap.json`, `data/paper_links.json`, `data/paper_venues.json`", "Publication channel, BibTeX keys, and the paper links and venue labels used on this page."),
    ("`provenance/reuse_edges.json`", "The reuse network: each link with the reused resource, the reuse mode, the stated version, the location of the supporting passage (the passage itself where quoted), and `verification` (`verified` for every link)."),
    ("`provenance/upstream_links.json`, `provenance/reuse_status_by_record.json`", "Paper and data links of the upstream resources; per record, verified reuse link(s) or no reuse link."),
    ("`codebook/codebook.md`", "Field dictionary and coding rules."),
    ("`logs/ledger_records.csv`", "The screening ledger: one row per identified record with its route, stage, criterion, duplicate grouping, catalogue record, and reading note. `scripts/prisma_counts.py` recomputes the PRISMA flow from it."),
    ("`logs/change_log.json`, `logs/change_log_2026-12-13.json`, `logs/change_log_2026-12-14.json`", "Every change made to a recorded value during verification, with the record, the field, the old and new value, the basis, and the date."),
    ("`scripts/`", "Analysis scripts (`rq1.py` to `rq5.py`, `reftables.py`, `completeness.py`, `sensitivity.py`, `insights.py`, `sample_stats.py`, `catalogue.py`, `appendix_sup.py`, `excluded_table.py`, `readiness_table.py`, `role_profiles.py`, `tables_compact.py`, `prisma_counts.py`; shared definitions in `msa_common.py`), `check_paper_numbers.py`, and `make_readme.py`."),
    ("`outputs/`", "The generated statistics, the generated LaTeX tables, and the results figures as used in the paper."),
    ("`paper/`", "The manuscript sources (ACM template) and the online supplement; `paper/make_tables.py` copies the generated tables and figures into them."),
]:
    A(f"| {a} | {b} |")
A("")
A("## Licence and citation")
A("")
A("Code: MIT. Catalogue, codebook, logs, and documentation: CC BY 4.0. The supporting passages are short quotations from the cited papers and remain under their authors' copyright. To add a dataset or report an error, please open an issue.")
A("")
A("Please cite the paper (see `CITATION.cff`). The repository is archived on Zenodo: [10.5281/zenodo.25166391](https://doi.org/10.5281/zenodo.25166391) (all versions; version 3.1 is [10.5281/zenodo.25185350](https://doi.org/10.5281/zenodo.25185350)). The publication details of the paper will be added here once available.")
open("README.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("README.md written:", len(out), "lines")
