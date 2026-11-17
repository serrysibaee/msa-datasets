"""RQ4: provenance and reuse. The reuse network is read from the verified
edge list logs/prov2/network_final_2026-11-18.json (two independent checks
plus a third check on decision items; every edge carries a supporting quote).
Origin coding comes from origin_sup.json as before."""
import json, os, re
from collections import Counter, defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

os.makedirs("outputs/fig", exist_ok=True)
cat = json.load(open("data/catalogue.json")); byref = {m["ref"]: m for m in cat}
org = {k: set(v) for k, v in json.load(open("data/origin_sup.json")).items()}
E = json.load(open("provenance/reuse_edges.json"))
INK, INK2 = "#0b0b0b", "#52514e"
C = {"PT": "#8a63d2", "IT": "#eb6834", "TS": "#2a78d6", "EB": "#1baf7a"}
MODE_C = {"T": "#eb6834", "A": "#2a78d6", "F": "#1baf7a"}
MODE_N = {"T": "Translation", "A": "New annotation layer or extension", "F": "Filtering, sampling, or recombination"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "pdf.fonttype": 42})

def roles(m): return m["role"].split("/")
def norm(s): return re.sub(r"[^a-z0-9]+", "", str(s).lower())

netrefs = sorted({e["ref"] for e in E})
ups = Counter(norm(e["canonical"]) for e in E)
upname = {norm(e["canonical"]): e["canonical"] for e in E}
incat = [e for e in E if "in_catalogue_upstream_ref" in e]

S = {"records_with_reuse": len(netrefs), "edges": len(E),
     "distinct_upstream": len(ups),
     "upstream_reused_by_2plus": sum(1 for v in ups.values() if v > 1),
     "versions_stated": sum(1 for e in E if e.get("version_stated") is True),
     "modes": dict(Counter(e["mode"] for e in E)),
     "mode_by_role_links": {m: dict(Counter(r for e in E if e["mode"] == m for r in roles(byref[e["ref"]]))) for m in MODE_C},
     "reuse_records_by_role": {},
     "in_catalogue_links": len(incat),
     "in_catalogue_pairs": [(e["in_catalogue_upstream_ref"], e["ref"], e["mode"]) for e in incat],
     "origin_counts": {k: len(v) for k, v in org.items()}}
tot = Counter()
for m in cat:
    for r in roles(m): tot[r] += 1
got = Counter()
for ref in netrefs:
    for r in roles(byref[ref]): got[r] += 1
S["reuse_records_by_role"] = {r: [got[r], tot[r]] for r in tot}
rc = defaultdict(lambda: Counter())
for m in cat:
    for r in roles(m):
        rc[r]["n"] += 1
        for k, v in org.items():
            if m["ref"] in v: rc[r][k] += 1
S["origin_by_role"] = {r: dict(v) for r, v in rc.items()}
json.dump(S, open("outputs/rq4_stats.json", "w"), indent=1)
print(json.dumps(S, indent=1))

# ---------- Figure: four panels ----------
RO = ["PT", "IT", "TS", "EB"]
RN = {"PT": "Pre-training", "IT": "Instruction tuning", "TS": "Task-specific", "EB": "Evaluation benchmark"}
fig, ax = plt.subplots(2, 2, figsize=(10.6, 7.6))
fig.subplots_adjust(hspace=0.5, wspace=0.34)

# (a) documentation of reuse across the catalogue
a = ax[0, 0]
cats = [("Names the upstream datasets it builds on\n(verified, with quote; one link kept without)", len(netrefs), "#2a78d6"),
        ("No recorded reuse link (mostly original collection,\nor resources only in auxiliary roles)", len(cat) - len(netrefs), "#9aa5b1")]
y = range(len(cats))[::-1]
a.barh(list(y), [c[1] for c in cats], color=[c[2] for c in cats], height=0.58)
for yi, c in zip(y, cats):
    a.text(c[1] + 1.2, yi, f"{c[1]} ({100*c[1]/len(cat):.1f}%)", va="center", fontsize=7, color=INK)
a.set_yticks(list(y)); a.set_yticklabels([c[0] for c in cats], fontsize=6.8)
a.set_xlabel("Papers"); a.set_xlim(0, 95)
a.set_title("(a) Documented reuse across the 135 papers", loc="left", fontsize=8, color=INK)

# (b) share of records with named reuse per role
b = ax[0, 1]
vals = [100 * got[r] / tot[r] for r in RO]
b.bar(range(4), vals, color=[C[r] for r in RO], width=0.6)
for i, (r, v) in enumerate(zip(RO, vals)):
    b.text(i, v + 1.5, f"{got[r]}/{tot[r]}", ha="center", fontsize=7, color=INK)
b.set_xticks(range(4)); b.set_xticklabels([RN[r] for r in RO], fontsize=6.6)
b.set_ylabel("% of records in the role"); b.set_ylim(0, 108)
b.set_title("(b) Records naming at least one upstream dataset, per lifecycle role", loc="left", fontsize=8, color=INK)

# (c) links by reuse mode and downstream role
c = ax[1, 0]
width = 0.26
for j, m in enumerate(["T", "A", "F"]):
    mv = [S["mode_by_role_links"][m].get(r, 0) for r in RO]
    c.bar([i + (j - 1) * width for i in range(4)], mv, width=width, color=MODE_C[m], label=MODE_N[m])
    for i, v in enumerate(mv):
        if v: c.text(i + (j - 1) * width, v + 0.6, str(v), ha="center", fontsize=6.2, color=INK2)
c.set_xticks(range(4)); c.set_xticklabels([RN[r] for r in RO], fontsize=6.6)
c.set_ylabel("Reuse links"); c.legend(frameon=False, fontsize=6.4, loc="upper left")
c.set_title("(c) Verified reuse links by mode and downstream role (multi-role counted per role)", loc="left", fontsize=8, color=INK)

# (d) reuse among the reviewed datasets themselves
d = ax[1, 1]; d.axis("off")
d.set_title("(d) Reuse links between two reviewed datasets", loc="left", fontsize=8, color=INK)
pairs = S["in_catalogue_pairs"]
upsL = sorted({p[0] for p in pairs}, key=lambda r: (roles(byref[r])[0], byref[r]["name"]))
dsR = sorted({p[1] for p in pairs}, key=lambda r: (roles(byref[r])[0], byref[r]["name"]))
yl = {r: 1 - (i + 0.5) / len(upsL) for i, r in enumerate(upsL)}
yr = {r: 1 - (i + 0.5) / len(dsR) for i, r in enumerate(dsR)}
def short(r):
    n = byref[r]["name"].split(" (")[0].split(":")[0]
    n = n.replace(" Veri\ufb01cation", "").replace(" Verification", "")
    return n if len(n) <= 24 else n[:22] + "…"
for r, yy in yl.items():
    d.text(0.295, yy, short(r), ha="right", va="center", fontsize=6.4, color=INK)
    d.scatter([0.33], [yy], s=14, color=C[roles(byref[r])[0]], zorder=3)
for r, yy in yr.items():
    d.text(0.705, yy, short(r), ha="left", va="center", fontsize=6.4, color=INK)
    d.scatter([0.67], [yy], s=14, color=C[roles(byref[r])[0]], zorder=3)
for (u, ds, m) in pairs:
    d.plot([0.33, 0.67], [yl[u], yr[ds]], color=MODE_C[m], lw=1.3, alpha=0.85)
d.text(0.33, 1.03, "Reused dataset (role colour)", ha="center", fontsize=6.6, color=INK2)
d.text(0.67, 1.03, "Built on it", ha="center", fontsize=6.6, color=INK2)
d.set_xlim(0, 1); d.set_ylim(-0.22, 1.08)
leg = [Line2D([0], [0], color=MODE_C[m], lw=2, label=MODE_N[m].split(",")[0]) for m in ["T", "A", "F"]]
leg += [Line2D([0], [0], marker="o", color="none", markerfacecolor=C[r], markersize=5, label=RN[r]) for r in RO]
d.legend(handles=leg, frameon=False, fontsize=5.8, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.12))

fig.savefig("outputs/fig/rq4_network.pdf", bbox_inches="tight")
fig.savefig("outputs/fig/rq4_network.png", dpi=170, bbox_inches="tight")
print("figure done")

# origins table is generated by reftables.py
