"""Builds README.md: a browsable list of the 135 datasets by lifecycle role, generated from data/catalogue.json.
Run from the repository root:  python scripts/make_readme.py"""
import json, re
cat = json.load(open("data/catalogue.json"))
PL = json.load(open("data/paper_links.json"))  # arXiv or preprint links from the bibliography, for records whose link field is not a URL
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
       "loreslm": "LoResLM", "naacl-long": "NAACL", "wacl": "WACL", "wmt": "WMT", "abjadnlp": "AbjadNLP"}
VENUE = json.load(open("data/paper_venues.json"))  # venue of the linked paper, for links outside the ACL Anthology and arXiv
def venue(m, p):
    a = re.search(r"aclanthology\.org/\d{4}\.([a-z-]+?)(?:-\d+)?\.", p)
    if a: return ACL[a.group(1)]
    if "arxiv.org" in p: return "arXiv"
    return VENUE[str(m["ref"])]
HOST = [("github.io", "Project site"), ("github.com", "GitHub"), ("gitlab.com", "GitLab"), ("huggingface.co", "Hugging Face"), ("hf.co", "Hugging Face"),
        ("kaggle", "Kaggle"), ("zenodo", "Zenodo"), ("mendeley.com", "Mendeley Data"), ("osf.io", "OSF"), ("camel-lab.com", "CAMeL Lab"),
        ("birzeit.edu", "Birzeit University"), ("qcri.org", "QCRI"), ("baai.ac.cn", "BAAI")]
def host(d):
    return next((h for k, h in HOST if k in d.lower()), "Project site")
def esc(s): return str(s).replace("|", "/")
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
A(f"The list covers **{len(cat)} papers**. Each dataset is described by its task, domain, access, and licence as stated by its paper or observed at its release on 3 November 2026. A dataset with two roles appears under both. Each paper link is labelled with its venue (for preprints, the preprint server), and each data link with the platform that hosts the data. Datasets whose paper explicitly states a reasoning objective are also listed together in a [separate section](#datasets-with-a-stated-reasoning-objective).")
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
        p = m["link"] if str(m["link"]).startswith("http") else PL.get(str(m["ref"]), "")
        d = url(m["access_stated"]) if m["access"] in ("Repo", "Proj", "Restr") else ""
        dom = ", ".join(DOM.get(x.strip(), x.strip()) for x in m["domain"].split(","))
        A(f"| {esc(m['name'])} | {m['year']} | {TASK[m['task']]} | {dom} | {ACC[m['access']]} | {lic(m)} | {'[' + venue(m, p) + '](' + p + ')' if p else ''} | {'[' + host(d) + '](' + d + ')' if d else ''} |")
    A("")
A(f"## {RSEC}")
A("")
A("Reasoning is recorded as a capability flag, not as a task family (rule R3 of the codebook): it is set only when the paper explicitly states that the dataset assesses or trains reasoning. Each dataset below also appears in the role sections above.")
A("")
A("| Dataset | Year | Role | Task | Reasoning type | Paper (venue) | Data (host) |")
A("|---|---|---|---|---|---|---|")
for m in sorted([m for m in cat if rea(m)], key=lambda m: (int(m["year"]), m["name"].lower())):
    p = m["link"] if str(m["link"]).startswith("http") else PL.get(str(m["ref"]), "")
    d = url(m["access_stated"]) if m["access"] in ("Repo", "Proj", "Restr") else ""
    role = ", ".join(RNAME[x] for x in m["role"].split("/"))
    A(f"| {esc(m['name'])} | {m['year']} | {role} | {TASK[m['task']]} | {rea(m)} | {'[' + venue(m, p) + '](' + p + ')' if p else ''} | {'[' + host(d) + '](' + d + ')' if d else ''} |")
A("")
A("## Data, code, and reproduction")
A("")
A("Everything reported in the paper (numbers, tables, figures) is generated from the files in this repository.")
A("")
A("```bash\npip install -r requirements.txt\nbash run_all.sh\n```")
A("")
A("`run_all.sh` regenerates all statistics, tables, and figures into `outputs/` and then runs `scripts/check_paper_numbers.py`, which recomputes 66 headline numbers of the paper and compares them with the printed values.")
A("")
A("| Path | Content |")
A("|---|---|")
for a, b in [
    ("`data/catalogue.csv`, `data/catalogue.json`", "The coded catalogue, one row per paper. Field definitions are in the codebook."),
    ("`data/finalcopy.xlsx`", "The catalogue as one readable sheet in the authors' extraction template."),
    ("`data/msa_tier_evidence.json`", "Record-level evidence behind the MSA evidence tier."),
    ("`data/*_sup.json`, `data/sup_percode.json`, `data/channel.json`, `data/keymap.json`", "Supplementary code sets: quality control, access, licence and version classes, origin of the data, size and source indicators, publication channel, BibTeX keys."),
    ("`provenance/reuse_edges.json`", "The verified reuse network: each link with the reused resource, the reuse mode, the stated version, and a supporting passage."),
    ("`codebook/codebook.md`", "Field dictionary and coding rules R1 to R6."),
    ("`scripts/`", "Analysis scripts (`rq1.py` to `rq5.py`, `reftables.py`, `completeness.py`, `sensitivity.py`, `catalogue.py`, `appendix_sup.py`), `check_paper_numbers.py`, and `make_readme.py`, which builds this page from the catalogue."),
    ("`outputs/`", "The generated statistics, LaTeX tables, and figures as used in the paper."),
    ("`logs/change_log.json`, `logs/eligibility_decisions.md`", "Changes made to the catalogue during the record-level audit, and the eligibility decisions."),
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
