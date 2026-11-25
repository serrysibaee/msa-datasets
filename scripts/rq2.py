"""RQ2 analysis: construction, annotation, quality control. Run from the repository root:  python3 scripts/rq2.py
The counting unit is the RECORD (note 15). Nothing is tied to a record count.

DEFINITIONS
Inter-annotator agreement (note 13b)
    IAA = records in the IAA list of qc_sup.json that report agreement BETWEEN annotators.
    Records in msa_common.IAA_NOT_BETWEEN_ANNOTATORS (ref 52, CASAD: Cronbach's alpha 0.804
    is an internal-consistency statistic) are removed in the script logic and reported
    under 'other_reliability_statistic'. qc_sup.json is not edited.
    Main figure: IAA share over records with manual or semi-automatic annotation
    (annot in 'Man', 'Semi'): numerator = IAA records with such annotation, denominator =
    all records with such annotation. The share over all records is kept for comparison.
    Both are given by lifecycle role.
Any QC practice
    HUM | IAA | other reliability statistic | FILT | AUTO | GUID (identical to the old
    union, so a record moved out of IAA still counts as naming a QC practice).
Insight (i) (note 13c)
    'Translated or generated' = constr in ('Tr', 'Syn'); 'native' = constr == 'Nat';
    'training data' = records without the EB role; 'benchmarks' = records with the EB role.
    For each group the script outputs the annotation breakdown and the IAA-eligible
    denominator (annot in 'Man', 'Semi'); records with annot 'None', 'Auto' or 'LLM' are
    not eligible for inter-annotator agreement.
Trends (note 17)
    One binning: 2020-2023, 2024, 2025, 2026; count, n, share and 95% Wilson interval per
    bin under 'trends'. 'Generated, translated or mixed' = constr in ('Tr', 'Syn', 'Mix').
"""
import json, os, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, PathPatch, Patch
from matplotlib.path import Path
import numpy as np

os.makedirs("outputs/fig", exist_ok=True)
cat = json.load(open("data/catalogue.json")); byref = {m["ref"]: m for m in cat}
qc_file = json.load(open("data/qc_sup.json"))
N = len(cat)
Q = K.qc_sets(qc_file, cat)                         # IAA with the exclusion list applied
qc = {k: sorted(Q[k]) for k in ["IAA", "HUM", "AUTO", "FILT", "GUID"]}   # new rule (lists, as before)
for k in qc_file:
    if k not in qc: qc[k] = sorted(Q[k])
qc_old = {k: sorted(set(v) & {m["ref"] for m in cat}) for k, v in qc_file.items()}   # as stored
INK, INK2, GRID, NRG = "#0b0b0b", "#52514e", "#e4e3df", "#b9b8b2"
SL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6, "pdf.fonttype": 42})

roles = K.roles
ROLES = K.role_list(cat)
def period(y): return {"2020-2023": "2020 to 2023"}.get(K.period(y), K.period(y))   # display label of the single binning
PER = ["2020 to 2023", "2024", "2025", "2026"]

CON = ["Nat", "Tr", "Der", "Syn", "Mix"]
CON += sorted({m["constr"] for m in cat} - set(CON))   # any other code present
CONL = {"Nat": "Native collection", "Tr": "Translated or adapted", "Der": "Derived from existing resources",
        "Syn": "Synthetic or LLM-generated", "Mix": "Mixed", "NR": "Not reported"}
CONC = {c: (SL + [NRG] * len(CON))[i] for i, c in enumerate(CON)}
ANN = ["Man", "Semi", "LLM", "Auto", "None"]
ANN += sorted({m["annot"] for m in cat} - set(ANN))   # any other code present
ANNL = {"Man": "Manual", "Semi": "Semi-automatic", "LLM": "LLM-assisted", "Auto": "Automatic",
        "None": "None (raw text)", "NR": "Not reported"}
ANNC = {c: (SL + [NRG] * len(ANN))[i] for i, c in enumerate(ANN)}
anyq = Q["ANY"]
def qcs(m):
    r = m["ref"]
    return "Any" if r in anyq else "None"
QCL = {"Any": "At least one QC practice", "None": "No QC practice described"}

S = {"n_records": N, "unit": "records", "period_binning": K.PERIOD_DEFINITION}
S["constr"] = dict(Counter(m["constr"] for m in cat))
S["annot"] = dict(Counter(m["annot"] for m in cat))
S["qc_status"] = dict(Counter(qcs(m) for m in cat))
assert sum(S["constr"].values()) == N and sum(S["annot"].values()) == N and sum(S["qc_status"].values()) == N
S["qc_practices"] = {k: len(v) for k, v in qc.items()}
S["qc_practices"]["OTHER_REL"] = len(Q["OTHER_REL"])
S["qc_practices_old_rule"] = {k: len(v) for k, v in qc_old.items()}
PRACT = ["IAA", "HUM", "AUTO", "FILT", "GUID"]
# a record moved from IAA to 'other reliability statistic' keeps that practice in the count of practices
S["qc_more_than_one"] = sum(1 for m in cat if sum(m["ref"] in Q[k] for k in PRACT + ["OTHER_REL"]) > 1)
S["qc_more_than_one_excl_other_reliability"] = sum(1 for m in cat if sum(m["ref"] in Q[k] for k in PRACT) > 1)
S["qc_more_than_one_old_rule"] = sum(1 for m in cat if sum(m["ref"] in qc_old[k] for k in PRACT) > 1)
# non-native share per period
nonnat = {"Tr", "Syn", "Mix"}
pc = defaultdict(Counter)
for m in cat: pc[period(m["year"])][m["constr"]] += 1
S["constr_by_period"] = {p: dict(pc[p]) for p in PER}
S["nonnative_share"] = {p: (sum(pc[p][c] for c in nonnat) / sum(pc[p].values()) if sum(pc[p].values()) else None) for p in PER}
S["synmix_2025"] = sum(1 for m in cat if m["constr"] in ("Syn", "Mix") and m["year"] == "2025")
S["synmix_total"] = sum(1 for m in cat if m["constr"] in ("Syn", "Mix"))
ac = defaultdict(Counter)
for m in cat: ac[period(m["year"])][m["annot"]] += 1
S["annot_by_period"] = {p: dict(ac[p]) for p in PER}
S["llm_2025"] = sum(1 for m in cat if m["annot"] == "LLM" and m["year"] == "2025")
rc = defaultdict(Counter); ra = defaultdict(Counter); rq = defaultdict(Counter)
for m in cat:
    for r in roles(m):
        rc[r][m["constr"]] += 1; ra[r][m["annot"]] += 1; rq[r][qcs(m)] += 1
        rq[r]["n"] += 1
S["constr_by_role"] = {r: dict(v) for r, v in rc.items()}
S["annot_by_role"] = {r: dict(v) for r, v in ra.items()}
S["anyqc_by_role"] = {r: rq[r]["Any"] / rq[r]["n"] for r in rq}
S["anyqc_by_role_counts"] = K.by_role(cat, lambda m: qcs(m) == "Any", ROLES)
man = [m for m in cat if m["annot"] == "Man"]
S["iaa_among_manual"] = sum(1 for m in man if m["ref"] in Q["IAA"])
S["iaa_among_manual_old_rule"] = sum(1 for m in man if m["ref"] in Q["IAA_RAW"])
S["n_manual"] = len(man)
llm = [m for m in cat if m["annot"] == "LLM"]
S["hum_among_llm"] = sum(1 for m in llm if m["ref"] in qc["HUM"])
sm = [m for m in cat if m["constr"] in ("Syn", "Mix")]
S["hum_among_synmix"] = sum(1 for m in sm if m["ref"] in qc["HUM"])
tr = [m for m in cat if m["constr"] == "Tr"]
S["check_among_tr"] = sum(1 for m in tr if m["ref"] in set(qc["HUM"] + qc["AUTO"]))
pt = [m for m in cat if "PT" in roles(m)]
S["filt_among_pt"] = sum(1 for m in pt if m["ref"] in qc["FILT"])
# QC by construction (for the flow narrative)
S["anyqc_by_constr"] = {c: (sum(1 for m in cat if m["constr"] == c and qcs(m) == "Any"), S["constr"].get(c, 0)) for c in CON}
S["anyqc_by_annot"] = {a: (sum(1 for m in cat if m["annot"] == a and qcs(m) == "Any"), S["annot"].get(a, 0)) for a in ANN}

# ---------- inter-annotator agreement: two denominators (note 13b) ----------
in_iaa = lambda m: m["ref"] in Q["IAA"]
in_iaa_raw = lambda m: m["ref"] in Q["IAA_RAW"]
elig = [m for m in cat if K.iaa_eligible(m)]
def iaa_block(recs, pred):
    e = [m for m in recs if K.iaa_eligible(m)]
    return {"eligible_denominator": K.share_ci(sum(1 for m in e if pred(m)), len(e)),
            "all_records_denominator": K.share_ci(sum(1 for m in recs if pred(m)), len(recs)),
            "iaa_records_not_eligible": sorted(m["ref"] for m in recs if pred(m) and not K.iaa_eligible(m))}
S["iaa"] = {
    "definition": "agreement between annotators only; eligible = annot in ('Man', 'Semi')",
    "excluded_from_iaa": {str(r): {"name": n, "reason": why} for r, (n, why) in K.IAA_NOT_BETWEEN_ANNOTATORS.items() if r in Q["OTHER_REL"]},
    "n_iaa": len(Q["IAA"]), "n_iaa_old_rule": len(Q["IAA_RAW"]),
    "n_eligible": len(elig), "eligible_by_annot": dict(Counter(m["annot"] for m in elig)),
    "overall": iaa_block(cat, in_iaa),
    "overall_old_rule": iaa_block(cat, in_iaa_raw),
    "by_role": {r: iaa_block([m for m in cat if r in roles(m)], in_iaa) for r in ROLES},
    "by_role_old_rule": {r: iaa_block([m for m in cat if r in roles(m)], in_iaa_raw) for r in ROLES},
    "by_annot": {a: K.share_ci(sum(1 for m in cat if m["annot"] == a and in_iaa(m)), S["annot"].get(a, 0)) for a in ANN},
    "by_constr": {c: K.share_ci(sum(1 for m in cat if m["constr"] == c and in_iaa(m)), S["constr"].get(c, 0)) for c in CON},
    "by_constr_eligible": {c: K.share_ci(sum(1 for m in elig if m["constr"] == c and in_iaa(m)), sum(1 for m in elig if m["constr"] == c)) for c in CON},
}
S["other_reliability_statistic"] = [{"ref": r, "name": byref[r]["name"], "annot": byref[r]["annot"], "role": byref[r]["role"],
                                     "statistic": K.IAA_NOT_BETWEEN_ANNOTATORS[r][1]} for r in sorted(Q["OTHER_REL"])]

# ---------- insight (i): eligible denominators (note 13c) ----------
def grp(recs):
    e = [m for m in recs if K.iaa_eligible(m)]
    ab = Counter(m["annot"] for m in recs)
    return {"n": len(recs), "annot": {a: ab.get(a, 0) for a in ANN if ab.get(a, 0)},
            "unannotated": ab.get("None", 0), "auto_or_llm_annotated": ab.get("Auto", 0) + ab.get("LLM", 0),
            "iaa_not_applicable": len(recs) - len(e), "iaa_eligible": len(e),
            "iaa_all": sum(1 for m in recs if in_iaa(m)), "iaa_among_eligible": sum(1 for m in e if in_iaa(m)),
            "human_validation": sum(1 for m in recs if m["ref"] in Q["HUM"]),
            "human_validation_among_eligible": sum(1 for m in e if m["ref"] in Q["HUM"]),
            "refs": sorted(m["ref"] for m in recs)}
trsyn = [m for m in cat if m["constr"] in ("Tr", "Syn")]; nat = [m for m in cat if m["constr"] == "Nat"]
isEB = lambda m: "EB" in roles(m)
S["insight_i"] = {
    "definition": "translated or generated = constr in ('Tr','Syn'); native = constr 'Nat'; training data = no EB role; IAA eligible = annot in ('Man','Semi')",
    "translated_or_generated": {"all": grp(trsyn), "benchmarks": grp([m for m in trsyn if isEB(m)]), "training_data": grp([m for m in trsyn if not isEB(m)]),
                                "translated": sum(1 for m in trsyn if m["constr"] == "Tr"), "generated": sum(1 for m in trsyn if m["constr"] == "Syn")},
    "native": {"all": grp(nat), "benchmarks": grp([m for m in nat if isEB(m)]), "training_data": grp([m for m in nat if not isEB(m)])},
}

# ---------- trends: one binning with Wilson intervals (note 17) ----------
S["period_counts"] = {p: sum(1 for m in cat if K.period_of(m) == p) for p in K.PERIODS}
assert sum(S["period_counts"].values()) == N
S["trends"] = {
    "generated_translated_or_mixed_share": K.trend(cat, lambda m: m["constr"] in nonnat),
    "constr_share": {c: K.trend(cat, lambda m, c=c: m["constr"] == c) for c in CON},
    "annot_share": {a: K.trend(cat, lambda m, a=a: m["annot"] == a) for a in ANN},
    "any_qc_share": K.trend(cat, lambda m: qcs(m) == "Any"),
    "iaa_share_all_records": K.trend(cat, in_iaa),
    "iaa_share_eligible": K.trend(elig, in_iaa),
}
json.dump(S, open("outputs/rq2_stats.json", "w"), indent=1)

# ---------- Figure 5: construction and annotation share per period ----------
fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.35), gridspec_kw={"wspace": 0.12})
for k, (a, data, order, lab, col, title) in enumerate([
        (ax[0], pc, CON, CONL, CONC, "(a) Construction method"),
        (ax[1], ac, ANN, ANNL, ANNC, "(b) Annotation method")]):
    for i, p in enumerate(PER):
        tot = sum(data[p].values()); left = 0; y = len(PER) - 1 - i
        if not tot: continue
        for c in order:
            v = data[p][c]
            if not v: continue
            w = 100 * v / tot
            a.barh(y, w, left=left, color=col[c], height=0.62, edgecolor="white", linewidth=1.2)
            if w >= 7: a.text(left + w / 2, y, f"{w:.0f}%", ha="center", va="center", fontsize=6.3,
                              color="white" if c in ("Nat", "Man") else INK)
            left += w
    a.set_yticks(range(len(PER)))
    a.set_yticklabels([f"{p}{'†' if p == '2026' else ''} (n={sum(data[p].values())})" for p in PER][::-1] if k == 0 else [])
    a.set_xlim(0, 100); a.set_xlabel("Share of records in period (%)")
    a.set_title(title, loc="left", fontsize=8, color=INK)
    a.spines[["top", "right", "left"]].set_visible(False); a.tick_params(axis="y", length=0)
    a.legend(handles=[Patch(color=col[c], label=lab[c]) for c in order], frameon=False, fontsize=6.2,
             ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.32))
fig.savefig("outputs/fig/rq2_trends.pdf", bbox_inches="tight"); fig.savefig("outputs/fig/rq2_trends.png", dpi=170, bbox_inches="tight")

# ---------- Figure 6: alluvial construction -> annotation -> QC ----------
QCO = ["Any", "None"]
QCC = {"Any": "#1c5cab", "None": "#c3c2b7", "NR": "#8f8e88"}
cols = [CON, ANN, QCO]
key = [lambda m: m["constr"], lambda m: m["annot"], qcs]
labs = [CONL, ANNL, QCL]
X = [0.0, 1.0, 2.0]; W = 0.06; GAP = 3.2; H = N + GAP * 5
pos = []
for ci, order in enumerate(cols):
    cnt = Counter(key[ci](m) for m in cat)
    present = [o for o in order if cnt[o]]
    total = sum(cnt.values()) + GAP * (len(present) - 1)
    y = (H - total) / 2; d = {}
    for o in present:
        d[o] = [y, y + cnt[o]]; y += cnt[o] + GAP
    pos.append(d)
fig, ax = plt.subplots(figsize=(6.6, 4.1))
def ribbon(x0, y0a, y0b, x1, y1a, y1b, color):
    xm = (x0 + x1) / 2
    verts = [(x0, y0a), (xm, y0a), (xm, y1a), (x1, y1a), (x1, y1b), (xm, y1b), (xm, y0b), (x0, y0b), (x0, y0a)]
    codes = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor=color, edgecolor="none", alpha=0.55))
# order records so flows are tidy
papers = sorted(cat, key=lambda m: (CON.index(m["constr"]), ANN.index(m["annot"]), QCO.index(qcs(m))))
for s in range(2):
    outc = {o: pos[s][o][0] for o in pos[s]}; inc = {o: pos[s + 1][o][0] for o in pos[s + 1]}
    # group by (src, dst, colour) keeping order of the destination for the second stage
    if s == 0:
        seq = sorted(papers, key=lambda m: (CON.index(m["constr"]), ANN.index(m["annot"])))
    else:
        seq = sorted(papers, key=lambda m: (ANN.index(m["annot"]), QCO.index(qcs(m)), CON.index(m["constr"])))
    # destination stacking must follow source order to avoid crossings within a node
    groups = defaultdict(int)
    for m in seq: groups[(key[s](m), key[s + 1](m), m["constr"])] += 1
    gl = list(groups.items())
    src_sorted = sorted(gl, key=lambda g: (cols[s].index(g[0][0]), cols[s + 1].index(g[0][1]), CON.index(g[0][2])))
    dst_sorted = sorted(gl, key=lambda g: (cols[s + 1].index(g[0][1]), cols[s].index(g[0][0]), CON.index(g[0][2])))
    srcy = {}; dsty = {}
    for (k, n) in src_sorted: srcy[k] = outc[k[0]]; outc[k[0]] += n
    for (k, n) in dst_sorted: dsty[k] = inc[k[1]]; inc[k[1]] += n
    for (k, n) in gl:
        ribbon(X[s] + W / 2, srcy[k], srcy[k] + n, X[s + 1] - W / 2, dsty[k], dsty[k] + n, CONC[k[2]])
for ci in range(3):
    for o, (a0, a1) in pos[ci].items():
        colr = [CONC, ANNC, QCC][ci][o]
        ax.add_patch(Rectangle((X[ci] - W / 2, a0), W, a1 - a0, facecolor=colr, edgecolor="white", lw=0.8))
        n = round(a1 - a0)
        txt = f"{labs[ci][o]} ({n})"
        if ci == 0: ax.text(X[ci] - W / 2 - 0.03, (a0 + a1) / 2, txt, ha="right", va="center", fontsize=6.6, color=INK)
        elif ci == 2: ax.text(X[ci] + W / 2 + 0.03, (a0 + a1) / 2, txt, ha="left", va="center", fontsize=6.6, color=INK)
        else:
            ax.text(X[ci] + W / 2 + 0.02, (a0 + a1) / 2, txt, ha="left", va="center", fontsize=6.2, color=INK,
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
for ci, t in enumerate(["Construction method", "Annotation method", "Quality control"]):
    ax.text(X[ci], -3.0, t, ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=INK)
ax.set_xlim(-0.75, 2.75); ax.set_ylim(H + 2, -9); ax.axis("off")
fig.savefig("outputs/fig/rq2_flow.pdf", bbox_inches="tight"); fig.savefig("outputs/fig/rq2_flow.png", dpi=170, bbox_inches="tight")

for k in ["constr", "annot", "qc_status", "qc_practices", "qc_practices_old_rule", "qc_more_than_one", "nonnative_share", "synmix_2025",
          "synmix_total", "llm_2025", "iaa_among_manual", "iaa_among_manual_old_rule", "hum_among_llm", "hum_among_synmix", "check_among_tr",
          "filt_among_pt", "anyqc_by_role", "anyqc_by_constr", "anyqc_by_annot", "constr_by_role", "annot_by_role", "annot_by_period",
          "other_reliability_statistic"]:
    print(k, S[k])
def _f(d): return f"{d['count']}/{d['n']}" + (f" = {100*d['share']:.1f}% [{100*d['ci95_low']:.1f}, {100*d['ci95_high']:.1f}]" if d["n"] else "")
print("IAA eligible denominator", _f(S["iaa"]["overall"]["eligible_denominator"]), "| all records", _f(S["iaa"]["overall"]["all_records_denominator"]),
      "| IAA records outside the eligible set", S["iaa"]["overall"]["iaa_records_not_eligible"])
for r in ROLES: print("IAA", r, "eligible", _f(S["iaa"]["by_role"][r]["eligible_denominator"]), "| all", _f(S["iaa"]["by_role"][r]["all_records_denominator"]))
for g in ("translated_or_generated", "native"):
    for sub in ("all", "benchmarks", "training_data"):
        d = S["insight_i"][g][sub]; print("insight (i)", g, sub, {k: d[k] for k in d if k != "refs"})
for k in ["generated_translated_or_mixed_share", "any_qc_share", "iaa_share_all_records", "iaa_share_eligible"]:
    print("trend", k, {p: _f(v) for p, v in S["trends"][k].items()})
