"""Regenerates sensitivity_msa.json: every headline composition finding recomputed on
  'all'              all catalogue records
  'authors'          the MSA evidence includes the authors' statement or counts
  'authors_or_rule'  the authors' statement or counts, or a documented source rule
  'sample_present'   the evidence includes a sample of the release
  'noML'             excluding multilingual records (variety code starting with 'ML';
                     bilingual and trilingual sets 'Ar+L', 'MSA+L' stay in)
  'single_language'  only records whose size_rec.scope is 'single-language resource'
                     (excludes multilingual AND bilingual sets).
The first three subsets are defined by the MSA evidence (msa_evidence_code). Run from the repository root:  python3 scripts/sensitivity.py

DEFINITIONS
data location            acc3.location_identified == 'yes'
location and files       location identified AND observed_availability == 'data files present'
std licence              LIC_STD | LIC_REPO
splits                   split_kind != 'none'
version identifier       VER_NUM | VER_YEAR
funnel                   location and files, standard licence, splits, version identifier
preprint-only            channel.json == 'Preprint only'
reasoning flag           reasoning field other than 'none'
any QC                   records not in the NONE list of qc_sup.json
IAA                      agreement between annotators only (exclusion list in msa_common);
                         given over all records and over annot in ('Man','Semi')
names MSA                var3.q1 in ('yes','partly')
gen/transl               constr in ('Tr','Syn','Mix'), per period (2020-2023, 2024, 2025, 2026)
completeness             mean of 100 * met / applicable
Values are 'count (share%)' strings. '_meta' holds the subset sizes and definitions.
"""
import json, os, sys, statistics as st
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K

cat = json.load(open("data/catalogue.json")); by = {m["ref"]: m for m in cat}
Q = K.qc_sets(json.load(open("data/qc_sup.json")), cat)
A = K.access_sets(json.load(open("data/access_sup.json")), cat)
P = json.load(open("data/sup_percode.json"))
chan = json.load(open("data/channel.json"))
QCANY = {m["ref"] for m in cat} - Q["NONE"]
TASKS = ("QA","TC","GP","SL","SEM","MT","SUM")
IND = K.indicators(by, P, Q, A)
NONNAT = ("Tr","Syn","Mix")

roles = K.roles
def block(recs):
    n = len(recs); refs = {m["ref"] for m in recs}
    def p(x, d=None):
        d = n if d is None else d
        return f"{x} ({100*x/d:.1f}%)" if d else f"{x} (n=0)"
    y25 = [m for m in recs if str(m["year"]) == "2025"]
    gt25 = [m for m in y25 if m["constr"] in NONNAT]
    tc = Counter()
    for m in recs:
        for t in m["task"].split("/"):
            if t in TASKS: tc[t] += 1
    elig = [m for m in recs if K.iaa_eligible(m)]
    eb = [m for m in recs if "EB" in roles(m)]
    f_new, _ = K.funnel({k: v & refs for k, v in A.items()}, n, "LOC_FILES")
    q1 = Counter(m["var3"]["q1"] for m in recs)
    out = {
        "n": n,
        "since 2024": p(sum(1 for m in recs if int(m["year"]) >= 2024)),
        "role TS": p(sum(1 for m in recs if "TS" in roles(m))),
        "role EB": p(sum(1 for m in recs if "EB" in roles(m))),
        "role PT": p(sum(1 for m in recs if "PT" in roles(m))),
        "role IT": p(sum(1 for m in recs if "IT" in roles(m))),
        "EB from 2025-26": f"{sum(1 for m in eb if int(m['year'])>=2025)}/{len(eb)}",
        "top tasks": tc.most_common(3),
        "preprint-only": p(sum(1 for m in recs if chan.get(str(m["ref"])) == "Preprint only")),
        "repository-only": p(sum(1 for m in recs if chan.get(str(m["ref"])) == "Data repository only")),
        "native constr": p(sum(1 for m in recs if m["constr"] == "Nat")),
        "gen/transl 2025": f"{len(gt25)}/{len(y25)}",
        "gen/transl by period": {q: f"{sum(1 for m in recs if K.period_of(m)==q and m['constr'] in NONNAT)}/{sum(1 for m in recs if K.period_of(m)==q)}" for q in K.PERIODS},
        "manual annot": p(sum(1 for m in recs if m["annot"] == "Man")),
        "any QC": p(len(refs & QCANY)),
        "IAA": p(len(refs & Q["IAA"])),
        "IAA among manual or semi-automatic": p(sum(1 for m in elig if m["ref"] in Q["IAA"]), len(elig)),
        "reasoning flag": p(sum(1 for m in recs if str(m.get("reasoning","none")) != "none")),
        "data location": p(len(refs & A["LOC_ID"])),
        "location and data files present": p(len(refs & A["LOC_FILES"])),
        "std licence": p(len(refs & A["LIC"])),
        "splits": p(sum(1 for m in recs if m.get("split_kind","none") != "none")),
        "version identifier": p(len(refs & A["VER"])),
        "funnel": [f_new[k]["count"] for k in f_new],
        "names MSA (q1 yes or partly)": p(q1["yes"] + q1["partly"]),
        "names MSA q1 split yes/partly/no": [q1["yes"], q1["partly"], q1["no"]],
        "varieties distinguishable (q3 yes)": p(sum(1 for m in recs if m["var3"]["q3"] == "yes")),
        "multilingual": p(sum(1 for m in recs if K.is_multilingual(m))),
        "completeness mean %": (round(st.mean(100 * K.score(IND, r)[0] / K.score(IND, r)[1] for r in refs), 1) if refs else None),
        "all applicable indicators met": sum(1 for r in refs if K.score(IND, r)[0] == K.score(IND, r)[1]),
    }
    return out

SUBSETS = [("all", lambda m: True),
           ("authors", lambda m: K.evidence_group(m) == "authors"),
           ("authors_or_rule", lambda m: K.evidence_group(m) in ("authors", "rule")),
           ("sample_present", lambda m: "sample" in K.evidence_kinds(m)),
           ("noML", lambda m: not K.is_multilingual(m)),
           ("single_language", lambda m: m["size_rec"]["scope"] == "single-language resource")]
out = {name: block([m for m in cat if f(m)]) for name, f in SUBSETS}
groups = K.counts(cat, K.evidence_group, K.EVIDENCE_GROUPS)
assert sum(groups.values()) == len(cat)
out["_meta"] = {"evidence_group_counts": groups,
                "subset_sizes": {name: out[name]["n"] for name, _ in SUBSETS},
                "subset_definitions": {"all": "all records", "authors": "MSA evidence includes the authors' statement or counts", "authors_or_rule": "authors' statement or counts, or a documented source rule", "sample_present": "the evidence includes a sample of the release",
                                       "noML": "variety code does not start with 'ML'",
                                       "single_language": "size_rec.scope == 'single-language resource'"},
                "multilingual_records": sum(1 for m in cat if K.is_multilingual(m)),
                "funnel_stages": ["all records", "location", "and standard licence", "and split information", "and version identifier"]}
json.dump(out, open("outputs/sensitivity_msa.json", "w"), indent=1)
print(json.dumps(out, indent=1))
