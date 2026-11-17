"""RQ2 analysis: construction, annotation, quality control."""
import json, os
from collections import Counter, defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, PathPatch, Patch
from matplotlib.path import Path
import numpy as np

os.makedirs("outputs/fig", exist_ok=True)
cat = json.load(open("data/catalogue.json"))
qc = json.load(open("data/qc_sup.json"))
N = len(cat)
INK, INK2, GRID, NRG = "#0b0b0b", "#52514e", "#e4e3df", "#b9b8b2"
SL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6, "pdf.fonttype": 42})

def roles(m): return m["role"].split("/")
def period(y): y = int(y); return "2020–2023" if y <= 2023 else str(y)
PER = ["2020–2023", "2024", "2025", "2026"]

CON = ["Nat", "Tr", "Der", "Syn", "Mix"]
CONL = {"Nat": "Native collection", "Tr": "Translated or adapted", "Der": "Derived from existing resources",
        "Syn": "Synthetic or LLM-generated", "Mix": "Mixed", "NR": "Not reported"}
CONC = dict(zip(CON, SL + [NRG]))
ANN = ["Man", "Semi", "LLM", "Auto", "None"]
ANNL = {"Man": "Manual", "Semi": "Semi-automatic", "LLM": "LLM-assisted", "Auto": "Automatic",
        "None": "None (raw text)", "NR": "Not reported"}
ANNC = dict(zip(ANN, SL + [NRG]))
anyq = set(qc["IAA"] + qc["HUM"] + qc["AUTO"] + qc["FILT"] + qc["GUID"])
def qcs(m):
    r = m["ref"]
    return "Any" if r in anyq else "None"
QCL = {"Any": "At least one QC practice", "None": "No QC practice described"}

S = {}
S["constr"] = dict(Counter(m["constr"] for m in cat))
S["annot"] = dict(Counter(m["annot"] for m in cat))
S["qc_status"] = dict(Counter(qcs(m) for m in cat))
S["qc_practices"] = {k: len(v) for k, v in qc.items()}
multi = Counter()
for k in ["IAA", "HUM", "AUTO", "FILT", "GUID"]:
    for r in qc[k]: multi[r] += 1
S["qc_more_than_one"] = sum(1 for v in multi.values() if v > 1)
# non-native share per period
nonnat = {"Tr", "Syn", "Mix"}
pc = defaultdict(Counter)
for m in cat: pc[period(m["year"])][m["constr"]] += 1
S["constr_by_period"] = {p: dict(pc[p]) for p in PER}
S["nonnative_share"] = {p: sum(pc[p][c] for c in nonnat) / sum(pc[p].values()) for p in PER}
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
man = [m for m in cat if m["annot"] == "Man"]
S["iaa_among_manual"] = sum(1 for m in man if m["ref"] in qc["IAA"])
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
json.dump(S, open("outputs/rq2_stats.json", "w"), indent=1)

# ---------- Figure 5: construction and annotation share per period ----------
fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.35), gridspec_kw={"wspace": 0.12})
for k, (a, data, order, lab, col, title) in enumerate([
        (ax[0], pc, CON, CONL, CONC, "(a) Construction method"),
        (ax[1], ac, ANN, ANNL, ANNC, "(b) Annotation method")]):
    for i, p in enumerate(PER):
        tot = sum(data[p].values()); left = 0; y = len(PER) - 1 - i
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
    a.set_xlim(0, 100); a.set_xlabel("Share of papers in period (%)")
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
# order papers so flows are tidy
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

for k in ["constr", "annot", "qc_status", "qc_practices", "qc_more_than_one", "nonnative_share", "synmix_2025",
          "synmix_total", "llm_2025", "iaa_among_manual", "hum_among_llm", "hum_among_synmix", "check_among_tr",
          "filt_among_pt", "anyqc_by_role", "anyqc_by_constr", "anyqc_by_annot", "constr_by_role", "annot_by_role", "annot_by_period"]:
    print(k, S[k])
