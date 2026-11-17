"""Recompute the headline numbers of the paper from data/ and provenance/ and compare them with the values printed in the paper.

Run from the repository root:  python scripts/check_paper_numbers.py
Exit status 0 means that every number matches.
"""
import json, statistics, sys
from collections import Counter

cat = json.load(open("data/catalogue.json")); by = {m["ref"]: m for m in cat}; refs = set(by)
ch = {int(k): v for k, v in json.load(open("data/channel.json")).items()}
P = json.load(open("data/sup_percode.json"))
qc = {k: set(v) & refs for k, v in json.load(open("data/qc_sup.json")).items()}
A = {k: set(v) & refs for k, v in json.load(open("data/access_sup.json")).items()}
E = json.load(open("provenance/reuse_edges.json"))

anyq = qc["HUM"] | qc["IAA"] | qc["FILT"] | qc["AUTO"] | qc["GUID"]
loc = A["REPO"] | A["PROJ"]; lic = A["LIC_STD"] | A["LIC_REPO"]; ver = A["VER_NUM"] | A["VER_YEAR"]
has = lambda m, x: x in m["role"].split("/")
n = lambda f: sum(1 for m in cat if f(m))
year = lambda m: int(m["year"])
flag = lambda m: m["reasoning"] != "none"
split = lambda m: m["split_kind"] != "none"
named = lambda m: m["variety"] in ("MSA", "MSA+V", "MSA+L")
score = {r: (P[str(r)]["size"] == "Quantity reported") + (m["constr"] != "NR") + (m["annot"] != "NR") + (r in anyq) + named(m)
            + (P[str(r)]["spec"] == "Named source") + (r in loc) + (r in lic) + split(m) for r, m in by.items()}
edge_refs = Counter(int(e["ref"]) for e in E)
incat = [e for e in E if e.get("in_catalogue_upstream_ref")]
incat_records = {int(e["ref"]) for e in incat} | {int(e["in_catalogue_upstream_ref"]) for e in incat}
tiers = Counter(m["msa_tier"] for m in cat); tasks = Counter(m["task"] for m in cat); con = Counter(m["constr"] for m in cat)

CHECKS = [
    ("Included papers", 135, len(cat)),
    ("Role: task-specific (TS)", 71, n(lambda m: has(m, "TS"))),
    ("Role: evaluation benchmark (EB)", 72, n(lambda m: has(m, "EB"))),
    ("Role: pre-training (PT)", 15, n(lambda m: has(m, "PT"))),
    ("Role: instruction tuning (IT)", 7, n(lambda m: has(m, "IT"))),
    ("Role assignments", 165, sum(len(m["role"].split("/")) for m in cat)),
    ("Datasets with two roles", 30, n(lambda m: "/" in m["role"])),
    ("Task: QA", 34, tasks["QA"]), ("Task: TC", 32, tasks["TC"]), ("Task: GP", 27, tasks["GP"]), ("Task: SL", 24, tasks["SL"]),
    ("Task: SEM", 7, tasks["SEM"]), ("Task: MT", 6, tasks["MT"]), ("Task: SUM", 5, tasks["SUM"]),
    ("Papers from 2024", 29, n(lambda m: year(m) == 2024)), ("Papers from 2025", 55, n(lambda m: year(m) == 2025)), ("Papers from 2026", 18, n(lambda m: year(m) == 2026)),
    ("Share of papers since 2024 (%)", 75.6, round(100 * n(lambda m: year(m) >= 2024) / len(cat), 1)),
    ("Benchmarks from 2025-2026", 53, n(lambda m: has(m, "EB") and year(m) >= 2025)),
    ("Preprint only", 25, n(lambda m: ch[m["ref"]] == "Preprint only")),
    ("Data repository only", 3, n(lambda m: ch[m["ref"]] == "Data repository only")),
    ("Peer-reviewed", 107, n(lambda m: ch[m["ref"]] not in ("Preprint only", "Data repository only"))),
    ("Construction: Nat", 56, con["Nat"]), ("Construction: Mix", 33, con["Mix"]), ("Construction: Der", 26, con["Der"]),
    ("Construction: Tr", 13, con["Tr"]), ("Construction: Syn", 7, con["Syn"]),
    ("Generated, translated, or mixed among 2025 papers", 31, n(lambda m: year(m) == 2025 and m["constr"] in ("Mix", "Tr", "Syn"))),
    ("Manual annotation", 57, n(lambda m: m["annot"] == "Man")),
    ("At least one QC practice", 121, len(anyq)), ("Agreement statistic reported", 33, len(qc["IAA"])),
    ("MSA named by the authors", 40, n(named)),
    ("Tier: Verified", 34, tiers["Verified"]), ("Tier: Inferred", 27, tiers["Inferred"]), ("Tier: Mixed", 16, tiers["Mixed"]),
    ("Tier: Verified-Classical", 1, tiers["Verified-Classical"]), ("Tier: Uncertain", 57, tiers["Uncertain"]),
    ("Reasoning flag set", 23, n(flag)), ("Reasoning flag: benchmarks", 19, n(lambda m: flag(m) and has(m, "EB"))),
    ("Reasoning flag: with training data", 9, n(lambda m: flag(m) and m["role"] != "EB")),
    ("Verified reuse links", 207, len(E)), ("Papers with a reuse link", 74, len(edge_refs)),
    ("Papers drawing on existing datasets", 75, len(set(json.load(open("data/origin_sup.json"))["EXIST"]) & refs)),
    ("Source named concretely", 112, sum(1 for r in refs if P[str(r)]["spec"] == "Named source")),
    ("Distinct upstream resources", 178, len({e["canonical"] for e in E})),
    ("Links by mode T / A / F", (58, 48, 101), tuple(Counter(e["mode"] for e in E)[k] for k in "TAF")),
    ("Links with a numbered version stated", 16, sum(1 for e in E if e.get("version_stated") is True)),
    ("Links between two reviewed datasets", 18, len(incat)), ("Records involved in those links", 26, len(incat_records)),
    ("Data location given", 95, len(loc)), ("Restricted access", 23, len(A["RESTR"])),
    ("Standard licence (paper or release)", 63, len(lic)), ("Standard licence stated in the paper", 18, len(A["LIC_STD"])),
    ("Standard licence only at the release", 45, len(A["LIC_REPO"])), ("No licence reported", 53, len(A["LIC_NR"])), ("Non-standard terms", 19, len(A["LIC_VAGUE"])),
    ("Numbered or dated version", 30, len(ver)), ("No version information", 103, len(refs - A["VER_NUM"] - A["VER_YEAR"] - A["VER_UPD"])),
    ("Split information given", 71, n(split)),
    ("Funnel: location and licence", 60, len(loc & lic)),
    ("Funnel: location, licence, splits", 37, sum(1 for r in loc & lic if split(by[r]))),
    ("Funnel: all four criteria", 11, sum(1 for r in loc & lic & ver if split(by[r]))),
    ("Completeness: mean", 6.44, round(statistics.mean(score.values()), 2)), ("Completeness: median", 7, statistics.median(score.values())),
    ("Completeness: all nine indicators", 6, sum(1 for v in score.values() if v == 9)),
    ("Completeness: score of 7 or more", 72, sum(1 for v in score.values() if v >= 7)),
]
bad = 0
for label, paper, got in CHECKS:
    ok = paper == got
    bad += not ok
    print(f"{'OK   ' if ok else 'DIFF '} {label}: paper {paper}, recomputed {got}")
print(f"\n{len(CHECKS) - bad} of {len(CHECKS)} numbers match.")
sys.exit(1 if bad else 0)
