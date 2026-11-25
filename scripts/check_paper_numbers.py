"""Recompute the headline numbers of the paper from data/, provenance/ and outputs/ and compare them with
the values printed in the paper (manuscript of 24 November 2026, 170 records).

Run from the repository root after the analysis scripts (run_all.sh does both):
    python3 scripts/check_paper_numbers.py
Exit status 0 means that every number matches. Percentages are compared at the one decimal printed.
"""
import json, statistics, sys
from collections import Counter

cat = json.load(open("data/catalogue.json")); by = {m["ref"]: m for m in cat}; refs = set(by); N = len(cat)
ch = {int(k): v for k, v in json.load(open("data/channel.json")).items()}
P = {int(k): v for k, v in json.load(open("data/sup_percode.json")).items()}
qc = {k: set(v) & refs for k, v in json.load(open("data/qc_sup.json")).items()}
A = {k: set(v) & refs for k, v in json.load(open("data/access_sup.json")).items()}
O = {k: set(v) & refs for k, v in json.load(open("data/origin_sup.json")).items()}
E = json.load(open("provenance/reuse_edges.json"))
S1 = json.load(open("outputs/rq1_stats.json")); S2 = json.load(open("outputs/rq2_stats.json"))
SC = json.load(open("outputs/completeness_stats.json")); SS = json.load(open("outputs/sensitivity_msa.json"))

roles = lambda m: m["role"].split("/")
has = lambda m, r: r in roles(m)
n = lambda f, recs=cat: sum(1 for m in recs if f(m))
pct = lambda a, b: round(100 * a / b, 1)
year = lambda m: int(m["year"])
period = lambda m: "2020-2023" if year(m) <= 2023 else str(year(m))
q1 = lambda m: m["var3"]["q1"]; q2 = lambda m: m["var3"]["q2"]; q3 = lambda m: m["var3"]["q3"]
VI = [m for m in cat if m["msa_tier"] in ("Verified", "Inferred")]
gen = lambda m: m["constr"] in ("Tr", "Syn", "Mix")
EB = [m for m in cat if has(m, "EB")]; TS = [m for m in cat if has(m, "TS")]
IAA = qc["IAA"] - {52}          # agreement between annotators only (scripts/msa_common.py: CASAD reports another statistic)
anyqc = qc["HUM"] | qc["IAA"] | qc["FILT"] | qc["AUTO"] | qc["GUID"]
man_semi = [m for m in cat if m["annot"] in ("Man", "Semi")]
peer = [m for m in cat if ch[m["ref"]] not in ("Preprint only", "Data repository only")]
acl_classes = ("Main *ACL conferences", "Arabic-NLP venues", "LREC", "Other *ACL workshops")
EV = [e for e in E if e["verification"] == "verified"]; EP = [e for e in E if e["verification"] == "pending"]
incat_v = [e for e in EV if e.get("in_catalogue_upstream_ref")]
incat_records = {int(e["ref"]) for e in incat_v} | {int(e["in_catalogue_upstream_ref"]) for e in incat_v}
tr = [e for e in E if e["mode"] == "T"]
loc = {m["ref"] for m in cat if m["acc3"]["location_identified"] == "yes"}
files = {m["ref"] for m in cat if m["acc3"]["location_identified"] == "yes" and m["acc3"]["observed_availability"] == "data files present"}
lic = A["LIC_STD"] | A["LIC_REPO"]; ver = A["VER_NUM"] | A["VER_YEAR"]
split = {m["ref"] for m in cat if m["split_kind"] != "none"}
cond = Counter(m["acc3"]["access_conditions"] for m in cat)
tiers = Counter(m["msa_tier"] for m in cat); var = Counter(m["variety"] for m in cat)
ML = [m for m in cat if m["variety"].startswith("ML")]
dom = lambda m: [d.strip() for d in m["domain"].split(",")]
rea = [m for m in cat if m["reasoning"] != "none"]
monoling = lambda m: m["variety"] in ("MSA", "MSA+V", "Ar", "CAL")
eb_items = S1["scale"]["EB|items"]

CHECKS = [
    # abstract and RQ1
    ("Included records", 170, N),
    ("Records from 2024 onwards", 119, n(lambda m: year(m) >= 2024)),
    ("Share of records from 2024 onwards (%)", 70.0, pct(n(lambda m: year(m) >= 2024), N)),
    ("Records from 2025", 59, n(lambda m: year(m) == 2025)),
    ("Share of records from 2025 (%)", 34.7, pct(n(lambda m: year(m) == 2025), N)),
    ("Role EB share (%)", 55.9, pct(len(EB), N)), ("Role TS share (%)", 50.6, pct(len(TS), N)),
    ("Role IT share (%)", 5.9, pct(n(lambda m: has(m, "IT")), N)), ("Role PT share (%)", 12.9, pct(n(lambda m: has(m, "PT")), N)),
    ("Records with two roles", 43, n(lambda m: len(roles(m)) == 2)), ("Records with roles TS and EB", 36, n(lambda m: m["role"] == "TS/EB")),
    ("Benchmarks from 2025 or 2026 (%)", 57.9, pct(n(lambda m: year(m) >= 2025, EB), len(EB))),
    ("Verified or inferred records", 78, len(VI)),
    ("TS share among verified or inferred (%)", 65.4, pct(n(lambda m: has(m, "TS"), VI), len(VI))),
    ("EB share among verified or inferred (%)", 53.8, pct(n(lambda m: has(m, "EB"), VI), len(VI))),
    ("Peer-reviewed records", 145, len(peer)), ("Peer-reviewed share (%)", 85.3, pct(len(peer), N)),
    ("Preprint-only records", 21, n(lambda m: ch[m["ref"]] == "Preprint only")),
    ("Preprint-only share (%)", 12.4, pct(n(lambda m: ch[m["ref"]] == "Preprint only"), N)),
    ("Repository-only records", 4, n(lambda m: ch[m["ref"]] == "Data repository only")),
    ("ACL Anthology venues among peer-reviewed (%)", 64.1, pct(n(lambda m: ch[m["ref"]] in acl_classes, peer), len(peer))),
    ("Preprint-only share of benchmarks (%)", 13.7, pct(n(lambda m: ch[m["ref"]] == "Preprint only", EB), len(EB))),
    ("QA share (%)", 27.6, pct(n(lambda m: m["task"] == "QA"), N)),
    ("QA share of benchmarks (%)", 46.3, pct(n(lambda m: m["task"] == "QA", EB), len(EB))),
    ("Reasoning flag set", 26, len(rea)), ("Reasoning flag share (%)", 15.3, pct(len(rea), N)),
    ("Reasoning flag: benchmarks", 22, n(lambda m: has(m, "EB"), rea)),
    ("Reasoning flag: with training data", 11, n(lambda m: set(roles(m)) & {"PT", "IT", "TS"}, rea)),
    ("General domain share (%)", 30.6, pct(n(lambda m: "Gen" in dom(m)), N)),
    ("Records with several domains", 76, n(lambda m: len(dom(m)) > 1)),
    ("Empty domain-role cells", 11, len(S1["empty_list"]) if isinstance(S1["empty_list"], list) else S1["empty_cells"]),
    ("Domains covered by instruction-tuning data", 6, len({d for m in cat if has(m, "IT") for d in dom(m)})),
    ("Median size of the benchmarks counted in items", 4199, eb_items["median"]),
    # RQ2
    ("Construction Nat (%)", 44.7, pct(n(lambda m: m["constr"] == "Nat"), N)),
    ("Construction Mix (%)", 23.5, pct(n(lambda m: m["constr"] == "Mix"), N)),
    ("Construction Der (%)", 16.5, pct(n(lambda m: m["constr"] == "Der"), N)),
    ("Mixed and derived records", 68, n(lambda m: m["constr"] in ("Mix", "Der"))),
    ("Generated, translated or mixed, 2020 to 2023 (%)", 27.5, pct(n(lambda m: gen(m) and period(m) == "2020-2023"), n(lambda m: period(m) == "2020-2023"))),
    ("Generated, translated or mixed, 2025 (%)", 50.8, pct(n(lambda m: gen(m) and year(m) == 2025), n(lambda m: year(m) == 2025))),
    ("Generated, translated or mixed, 2026 (%)", 55.0, pct(n(lambda m: gen(m) and year(m) == 2026), n(lambda m: year(m) == 2026))),
    ("Generated, translated or mixed, 2025, verified or inferred (%)", 38.1, pct(n(lambda m: gen(m) and year(m) == 2025, VI), n(lambda m: year(m) == 2025, VI))),
    ("Benchmarks translated, synthetic or mixed (%)", 50.5, pct(n(gen, EB), len(EB))),
    ("Instruction-tuning records translated, synthetic or mixed", 7, n(lambda m: has(m, "IT") and gen(m))),
    ("Manual annotation (%)", 42.4, pct(n(lambda m: m["annot"] == "Man"), N)),
    ("Automatic annotation (%)", 20.0, pct(n(lambda m: m["annot"] == "Auto"), N)),
    ("Semi-automatic annotation (%)", 14.7, pct(n(lambda m: m["annot"] == "Semi"), N)),
    ("LLM-annotated records", 19, n(lambda m: m["annot"] == "LLM")),
    ("Manual annotation, 2024 (%)", 57.5, pct(n(lambda m: m["annot"] == "Man" and year(m) == 2024), n(lambda m: year(m) == 2024))),
    ("Manual annotation, 2025 (%)", 35.6, pct(n(lambda m: m["annot"] == "Man" and year(m) == 2025), n(lambda m: year(m) == 2025))),
    ("Manual annotation, 2026 (%)", 25.0, pct(n(lambda m: m["annot"] == "Man" and year(m) == 2026), n(lambda m: year(m) == 2026))),
    ("At least one QC practice (%)", 91.2, pct(len(anyqc), N)),
    ("Human validation (%)", 68.2, pct(len(qc["HUM"]), N)), ("Filtering or deduplication (%)", 64.1, pct(len(qc["FILT"]), N)),
    ("Agreement statistic (%)", 24.7, pct(len(IAA), N)),
    ("Agreement among manually or semi-automatically annotated (%)", 36.1, pct(sum(1 for m in man_semi if m["ref"] in IAA), len(man_semi))),
    ("Agreement among manually annotated (%)", 43.1, pct(sum(1 for m in cat if m["annot"] == "Man" and m["ref"] in IAA), n(lambda m: m["annot"] == "Man"))),
    ("Human validation among LLM-annotated", 13, sum(1 for m in cat if m["annot"] == "LLM" and m["ref"] in qc["HUM"])),
    ("Human validation among synthetic or mixed", 40, sum(1 for m in cat if m["constr"] in ("Syn", "Mix") and m["ref"] in qc["HUM"])),
    ("Synthetic or mixed records", 47, n(lambda m: m["constr"] in ("Syn", "Mix"))),
    ("Mixed records reporting agreement", 10, sum(1 for m in cat if m["constr"] == "Mix" and m["ref"] in IAA)),
    # RQ3
    ("Source identifies MSA (q1 yes or partly)", 53, n(lambda m: q1(m) in ("yes", "partly"))),
    ("Source identifies MSA (%)", 31.2, pct(n(lambda m: q1(m) in ("yes", "partly")), N)),
    ("q1 yes", 45, n(lambda m: q1(m) == "yes")), ("q1 partly", 8, n(lambda m: q1(m) == "partly")), ("q1 no", 117, n(lambda m: q1(m) == "no")),
    ("Variety code names MSA", 46, var["MSA"] + var["MSA+V"] + var["MSA+L"]),
    ("Variety code names MSA (%)", 27.1, pct(var["MSA"] + var["MSA+V"] + var["MSA+L"], N)),
    ("Variety MSA", 37, var["MSA"]), ("Variety MSA+V", 8, var["MSA+V"]), ("Variety MSA+L", 1, var["MSA+L"]),
    ("Variety Ar", 58, var["Ar"]), ("Variety Ar+L", 14, var["Ar+L"]), ("Variety ML", 50, len(ML)), ("Variety CAL or CAL+L", 2, var["CAL"] + var["CAL+L"]),
    ("Other varieties present (q2)", 22, n(lambda m: q2(m) in ("yes, stated", "yes, evident"))),
    ("Other varieties present (%)", 12.9, pct(n(lambda m: q2(m) in ("yes, stated", "yes, evident")), N)),
    ("q2 yes, stated", 14, n(lambda m: q2(m) == "yes, stated")), ("q2 yes, evident", 8, n(lambda m: q2(m) == "yes, evident")),
    ("q3 yes", 4, n(lambda m: q3(m) == "yes")), ("q3 no", 11, n(lambda m: q3(m) == "no")), ("q3 not determined", 6, n(lambda m: q3(m) == "not determined")),
    ("Release separation labelled by the authors", 5, n(lambda m: m["var3"].get("release_separation") == "yes, labelled by the authors", ML)),
    ("Release separation by automatic language identification", 4, n(lambda m: m["var3"].get("release_separation") == "yes, by automatic language identification", ML)),
    ("No release separation", 41, n(lambda m: m["var3"].get("release_separation") == "no", ML)),
    ("Tier Verified", 44, tiers["Verified"]), ("Tier Inferred", 34, tiers["Inferred"]), ("Tier Mixed", 21, tiers["Mixed"]),
    ("Tier Verified-Classical", 1, tiers["Verified-Classical"]), ("Tier Uncertain", 70, tiers["Uncertain"]),
    ("Tier Uncertain (%)", 41.2, pct(tiers["Uncertain"], N)),
    ("Uncertain among pre-training corpora", 13, n(lambda m: has(m, "PT") and m["msa_tier"] == "Uncertain")),
    ("Uncertain among benchmarks", 41, n(lambda m: m["msa_tier"] == "Uncertain", EB)),
    ("Uncertain among task-specific", 23, n(lambda m: m["msa_tier"] == "Uncertain", TS)),
    ("Uncertain among instruction tuning", 5, n(lambda m: has(m, "IT") and m["msa_tier"] == "Uncertain")),
    # RQ4
    ("Origin: existing datasets (%)", 48.8, pct(len(O["EXIST"]), N)), ("Origin: web (%)", 25.3, pct(len(O["WEB"]), N)),
    ("Origin not reported (%)", 2.4, pct(len(O["NR"]), N)),
    ("Source named concretely (%)", 85.3, pct(sum(1 for r in refs if P[r]["spec"] == "Named source"), N)),
    ("Source described only generically (%)", 14.1, pct(sum(1 for r in refs if P[r]["spec"] == "Generic description"), N)),
    ("Records with a reuse link", 85, len({int(e["ref"]) for e in E})),
    ("Reuse links", 235, len(E)), ("Verified links", 230, len(EV)), ("Pending links", 5, len(EP)),
    ("Records with a verified link", 83, len({int(e["ref"]) for e in EV})),
    ("Distinct upstream resources (by resource key)", 189, len({e["resource_key"] for e in E})),
    ("Verified links between two reviewed records", 53, len(incat_v)),
    ("Records involved in those links", 68, len(incat_records)),
    ("Translation links", 63, len(tr)),
    ("Translation links from English or multilingual sources", 61, sum(1 for e in tr if str(e.get("source_language", "")).startswith(("English", "multilingual")))),
    ("Links stating a version (%)", 7.7, pct(sum(1 for e in E if e.get("version_stated") is True), len(E))),
    ("Verified links to resources outside the reviewed set (%)", 77.0, pct(len(EV) - len(incat_v), len(EV))),
    # RQ5
    ("Location identified", 147, len(loc)), ("Location identified (%)", 86.5, pct(len(loc), N)),
    ("Located with data files present", 119, len(files)), ("Located with data files present (%)", 70.0, pct(len(files), N)),
    ("Records with access conditions", 28, cond["registration or form"] + cond["gated (automatic)"] + cond["on request"] + cond["restricted licence only"]),
    ("Records with access conditions (%)", 16.5, pct(cond["registration or form"] + cond["gated (automatic)"] + cond["on request"] + cond["restricted licence only"], N)),
    ("Records with a persistent identifier", 16, n(lambda m: bool(m["acc3"]["persistent_identifier"]))),
    ("Standard licence", 89, len(lic)), ("Standard licence (%)", 52.4, pct(len(lic), N)),
    ("Standard licence stated in the paper", 25, len(A["LIC_STD"])), ("Standard licence stated in the paper (%)", 14.7, pct(len(A["LIC_STD"]), N)),
    ("No licence anywhere (%)", 33.5, pct(len(A["LIC_NR"]), N)),
    ("Split information", 90, len(split)), ("Split information (%)", 52.9, pct(len(split), N)),
    ("Version identified", 42, len(ver)), ("Version identified (%)", 24.7, pct(len(ver), N)),
    ("No version information", 123, len(A["VER_NONE"])),
    ("Pre-training corpora with split information", 4, n(lambda m: has(m, "PT") and m["ref"] in split)),
    ("Funnel: located, files present, licensed", 82, len(files & lic)),
    ("Funnel: and split information", 53, len(files & lic & split)),
    ("Funnel: all four conditions", 16, len(files & lic & split & ver)),
    ("Funnel: all four, Arabic-only resources", 6, sum(1 for r in files & lic & split & ver if monoling(by[r]))),
    ("Funnel: all four, paper-stated licences only", 6, len(files & A["LIC_STD"] & split & ver)),
    ("Completeness: median indicators met", 7, SC["median"]),
    ("Completeness: median share of applicable indicators (%)", 77.8, round(SC["median_pct"], 1)),
    ("Completeness: mean share of applicable indicators (%)", 77.0, round(SC["mean_pct"], 1)),
    ("Completeness: records meeting all applicable indicators", 14, SC["all_applicable"]),
    ("Size indicator met (%)", 98, round(SC["share"]["Size reported"] * 100) if SC["share"]["Size reported"] <= 1 else round(SC["share"]["Size reported"])),
]
bad = 0
for label, paper, got in CHECKS:
    ok = paper == got
    bad += not ok
    print(f"{'OK   ' if ok else 'DIFF '} {label}: paper {paper}, recomputed {got}")
print(f"\n{len(CHECKS) - bad} of {len(CHECKS)} numbers match.")
sys.exit(1 if bad else 0)
