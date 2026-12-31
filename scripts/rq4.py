"""RQ4: provenance and reuse. The reuse network is read from the edge list
provenance/reuse_edges.json. Every edge carries 'verification' ('verified' or
'pending') and 'resource_key'; translation links (mode T) carry 'source_language'.
Origin coding comes from origin_sup.json.
Run from the repository root:  python3 scripts/rq4.py. The counting unit is the RECORD.

DEFINITIONS
link                : one edge (one upstream dataset named separately by the paper)
verified / pending  : edge field 'verification'; verified and pending links are reported
                      separately (headline: verified links, and records with at least one
                      verified link)
record with reuse   : a record with at least one edge (any verification); the verified
                      headline uses records with at least one verified edge
distinct upstream   : distinct 'resource_key' values (the ElSahar and El-Beltagy 2015 names and
                      RED-FM / SRED-FM share one key each)
distinct pair       : distinct (record, resource_key) combinations
reused by 2 or more : resources named by two or more DISTINCT records
in-catalogue link   : an edge that carries 'in_catalogue_upstream_ref'; in-catalogue pairs are
                      the SET of distinct (upstream record, downstream record) pairs
version stated      : edge with version_stated is True
translation source  : split of the mode-T links by the edge field 'source_language'
Trend     : share of records with at least one reuse link per period, one
                      binning 2020-2023, 2024, 2025, 2026, with 95% Wilson intervals.
Roles               : every role string present in the data is accepted.
"""
import json, os, re, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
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
# Link modes use neutral greys and line styles, so that hue is reserved for the lifecycle roles.
MODE_C = {"T": "#2b2b2b", "A": "#777777", "F": "#b3b3b3"}
MODE_LS = {"T": "-.", "A": "-", "F": (0, (1, 1.6))}
MODE_N = {"T": "Translation", "A": "New annotation layer or extension", "F": "Filtering, sampling, or recombination"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "pdf.fonttype": 42})

roles = K.roles
RO = K.role_list(cat)
for r in RO: C.setdefault(r, "#8f8e88")
MODES = ["T", "A", "F"] + sorted({e["mode"] for e in E} - {"T", "A", "F"})   # any other mode present
for m_ in MODES:
    MODE_C.setdefault(m_, "#d0d0d0"); MODE_LS.setdefault(m_, ":"); MODE_N.setdefault(m_, m_)
assert all(e["ref"] in byref for e in E), "edge list names a record that is not in the catalogue"
def norm(s): return re.sub(r"[^a-z0-9]+", "", str(s).lower())

assert all(e.get("verification") in ("verified", "pending") for e in E), "every edge needs verification = verified | pending"
assert all(e.get("resource_key") for e in E), "every edge needs a resource_key"
netrefs = sorted({e["ref"] for e in E})
EV = [e for e in E if e["verification"] == "verified"]
EP = [e for e in E if e["verification"] == "pending"]
vrefs = sorted({e["ref"] for e in EV})
def res_counts(EE):
    "links per resource_key and distinct downstream records per resource_key"
    lk = Counter(e["resource_key"] for e in EE); rr = defaultdict(set)
    for e in EE: rr[e["resource_key"]].add(e["ref"])
    return lk, rr
ups, ups_recs = res_counts(E)
ups_v, ups_recs_v = res_counts(EV)
upname = {e["resource_key"]: e["canonical"] for e in E if norm(e["canonical"]) == e["resource_key"]}   # label of a merged resource: its own canonical
for e in E: upname.setdefault(e["resource_key"], e["canonical"])
incat = [e for e in E if "in_catalogue_upstream_ref" in e]
incat_pairs = sorted({(e["in_catalogue_upstream_ref"], e["ref"]) for e in incat})
incat_links_modes = sorted({(e["in_catalogue_upstream_ref"], e["ref"], e["mode"]) for e in incat})
TR = [e for e in E if e["mode"] == "T"]
assert all(e.get("source_language") for e in TR), "every translation link needs source_language"
tr_split = Counter(e["source_language"] for e in TR)

S = {"records_with_reuse": len(netrefs), "edges": len(E),
     "distinct_upstream": len(ups),
     "upstream_reused_by_2plus": sum(1 for v in ups_recs.values() if len(v) > 1),
     "versions_stated": sum(1 for e in E if e.get("version_stated") is True),
     "modes": dict(Counter(e["mode"] for e in E)),
     "mode_by_role_links": {m: dict(Counter(r for e in E if e["mode"] == m for r in roles(byref[e["ref"]]))) for m in MODES},
     "reuse_records_by_role": {},
     "in_catalogue_links": len(incat),
     "in_catalogue_pairs": [list(p) for p in incat_pairs],
     "origin_counts": {k: len(v) for k, v in org.items()}}
# verified versus pending (headline: verified links, and records with at least one verified link)
S["verified_links"] = len(EV)
S["pending_links"] = len(EP)
S["pending_edges"] = [{"edge_id": e["edge_id"], "ref": e["ref"], "record": byref[e["ref"]]["name"], "upstream": e["canonical"]} for e in EP]
S["records_with_verified_link"] = len(vrefs)
S["records_with_verified_link_share"] = K.share_ci(len(vrefs), len(cat))
S["records_with_only_pending_links"] = sorted(set(netrefs) - set(vrefs))
S["distinct_pairs"] = len({(e["ref"], e["resource_key"]) for e in E})
S["distinct_pairs_verified"] = len({(e["ref"], e["resource_key"]) for e in EV})
S["distinct_upstream_verified"] = len(ups_v)
S["upstream_reused_by_2plus_verified"] = sum(1 for v in ups_recs_v.values() if len(v) > 1)
S["upstream_reused_by_2plus_list"] = sorted(upname[k] for k, v in ups_recs.items() if len(v) > 1)
S["versions_stated_verified"] = sum(1 for e in EV if e.get("version_stated") is True)
S["modes_verified"] = dict(Counter(e["mode"] for e in EV))
S["in_catalogue_distinct_pairs"] = len(incat_pairs)
S["in_catalogue_links_verified"] = sum(1 for e in incat if e["verification"] == "verified")
S["in_catalogue_records_involved"] = len({p[0] for p in incat_pairs} | {p[1] for p in incat_pairs})
S["translation_links"] = len(TR)
S["translation_source_language"] = dict(sorted(tr_split.items()))
S["translation_english_or_multilingual"] = tr_split.get("English", 0) + tr_split.get("multilingual including English", 0)
S["translation_source_evidence_type"] = dict(Counter(e.get("source_language_evidence_type", "") for e in TR))
# previous definitions, kept for comparison
# alignment of origin set EXIST with the network (codebook: at least one verified link)
ex = org.get("EXIST", set())
S["exist_check"] = {"EXIST_without_verified_link": sorted(ex - set(vrefs)), "verified_link_records_not_in_EXIST": sorted(set(vrefs) - ex)}
tot = Counter()
for m in cat:
    for r in roles(m): tot[r] += 1
got = Counter()
for ref in netrefs:
    for r in roles(byref[ref]): got[r] += 1
S["reuse_records_by_role"] = {r: [got[r], tot[r]] for r in tot}
S["n_records"] = len(cat); S["unit"] = "records"
S["records_with_reuse_share"] = K.share_ci(len(netrefs), len(cat))
S["records_without_reuse"] = len(cat) - len(netrefs)
S["versions_stated_share"] = K.share_ci(S["versions_stated"], len(E))
S["links_per_record_with_reuse"] = {"max": max(Counter(e["ref"] for e in E).values()) if E else 0,
                                    "mean": (len(E) / len(netrefs) if netrefs else None)}
assert sum(S["modes"].values()) == len(E)
inset = set(netrefs)
S["period_binning"] = K.PERIOD_DEFINITION
S["trends"] = {"records_with_reuse_share": K.trend(cat, lambda m: m["ref"] in inset),
               "origin_existing_datasets_share": K.trend(cat, lambda m: m["ref"] in org.get("EXIST", set()))}
S["reuse_records_by_role_ci"] = K.by_role(cat, lambda m: m["ref"] in inset, RO)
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
RN = {r: K.role_name(r) for r in RO}
nR = len(RO)
fig = plt.figure(figsize=(10.6, 14.0))
_gs = fig.add_gridspec(3, 2, height_ratios=[1, 1, 2.8], hspace=0.42, wspace=0.34)
ax = {(0, 0): fig.add_subplot(_gs[0, 0]), (0, 1): fig.add_subplot(_gs[0, 1]),
      (1, 0): fig.add_subplot(_gs[1, :]), (1, 1): fig.add_subplot(_gs[2, :])}  # (d) full width and tall so that every label is readable

# (a) documentation of reuse across the catalogue
a = ax[0, 0]
cats = [("Names the upstream datasets it builds on\n(at least one verified link)", len(vrefs), "#4a4a4a")]
if len(netrefs) > len(vrefs):
    cats.append(("Only a pending link\n(not verified)", len(netrefs) - len(vrefs), "#c9c9c9"))
cats.append(("No reuse link recorded (the paper names no upstream\ndataset whose content enters the release)", len(cat) - len(netrefs), "#9aa5b1"))
y = range(len(cats))[::-1]
a.barh(list(y), [c[1] for c in cats], color=[c[2] for c in cats], height=0.58)
for yi, c in zip(y, cats):
    a.text(c[1] + 1.2, yi, f"{c[1]} ({100*c[1]/len(cat):.1f}%)", va="center", fontsize=7, color=INK)
a.set_yticks(list(y)); a.set_yticklabels([c[0] for c in cats], fontsize=6.8)
a.set_xlabel("Records"); a.set_xlim(0, 1.35 * max(c[1] for c in cats))
a.set_title(f"(a) Documented reuse across the {len(cat)} records", loc="left", fontsize=8, color=INK)

# (b) share of records with named reuse per role
b = ax[0, 1]
vals = [100 * got[r] / tot[r] if tot[r] else 0 for r in RO]
b.bar(range(nR), vals, color=[C[r] for r in RO], width=0.6)
for i, (r, v) in enumerate(zip(RO, vals)):
    b.text(i, v + 1.5, f"{got[r]}/{tot[r]}", ha="center", fontsize=7, color=INK)
b.set_xticks(range(nR)); b.set_xticklabels([RN[r] for r in RO], fontsize=6.6)
b.set_ylabel("% of records in the role"); b.set_ylim(0, 108)
b.set_title("(b) Records naming at least one upstream dataset, per lifecycle role", loc="left", fontsize=8, color=INK)

# (c) links by reuse mode and downstream role
c = ax[1, 0]
width = 0.78 / len(MODES)
for j, m in enumerate(MODES):
    mv = [S["mode_by_role_links"][m].get(r, 0) for r in RO]
    c.bar([i + (j - (len(MODES) - 1) / 2) * width for i in range(nR)], mv, width=width, color=MODE_C[m], label=MODE_N[m])
    for i, v in enumerate(mv):
        if v: c.text(i + (j - (len(MODES) - 1) / 2) * width, v + 0.6, str(v), ha="center", fontsize=6.2, color=INK2)
c.set_xticks(range(nR)); c.set_xticklabels([RN[r] for r in RO], fontsize=6.6)
c.set_ylabel("Reuse links"); c.legend(frameon=False, fontsize=6.4, loc="upper left")
c.set_ylim(0, 1.14 * max(max(S["mode_by_role_links"][m].get(r, 0) for r in RO) for m in MODES))   # room for the label of the tallest bar
c.set_title(f"(c) Reuse links by mode and downstream role\n({len(EV)} verified" + (f", {len(EP)} pending" if EP else "") + "; multi-role counted per role)", loc="left", fontsize=8, color=INK)

# (d) reuse among the reviewed datasets themselves
d = ax[1, 1]; d.axis("off")
d.set_title("(d) Reuse links between two reviewed datasets", loc="left", fontsize=8, color=INK)
pairs = incat_links_modes          # one line per distinct (upstream record, downstream record, mode)
upsL = sorted({p[0] for p in pairs}, key=lambda r: (roles(byref[r])[0], byref[r]["name"]))
dsR = sorted({p[1] for p in pairs}, key=lambda r: (roles(byref[r])[0], byref[r]["name"]))
yl = {r: 1 - (i + 0.5) / max(1, len(upsL)) for i, r in enumerate(upsL)}
yr = {r: 1 - (i + 0.5) / max(1, len(dsR)) for i, r in enumerate(dsR)}
def _short(r):
    n = byref[r]["name"].split(" (")[0].split(":")[0]
    n = n.replace(" Veri\ufb01cation", "").replace(" Verification", "")
    return n if len(n) <= 24 else n[:22] + "…"
_seen = {}
for _r in set(upsL) | set(dsR): _seen.setdefault(_short(_r).lower(), set()).add(_r)
def short(r):
    """Short name of a record; two records whose short names would differ only by case keep their full names."""
    n = byref[r]["name"]
    return _short(r) if len(_seen[_short(r).lower()]) == 1 else (n if len(n) <= 24 else n[:22] + "…")
for r, yy in yl.items():
    d.text(0.295, yy, short(r), ha="right", va="center", fontsize=6.4, color=INK)
    d.scatter([0.33], [yy], s=14, color=C[roles(byref[r])[0]], zorder=3)
for r, yy in yr.items():
    d.text(0.705, yy, short(r), ha="left", va="center", fontsize=6.4, color=INK)
    d.scatter([0.67], [yy], s=14, color=C[roles(byref[r])[0]], zorder=3)
for (u, ds, m) in pairs:
    d.plot([0.33, 0.67], [yl[u], yr[ds]], color="#3a3a3a", lw=1.2, ls=MODE_LS[m])
d.text(0.33, 1.03, "Reused dataset", ha="center", fontsize=6.6, color=INK2)
d.text(0.67, 1.03, "Built on it", ha="center", fontsize=6.6, color=INK2)
d.set_xlim(0, 1); d.set_ylim(-0.10, 1.05)
leg = [Line2D([0], [0], marker="o", color="none", markerfacecolor=C[r], markeredgecolor="none", markersize=5, label=RN[r]) for r in RO]
leg += [Line2D([0], [0], color="#3a3a3a", lw=1.4, ls=MODE_LS[m], label=MODE_N[m].split(",")[0]) for m in MODES if any(p[2] == m for p in pairs)]
d.legend(handles=leg, frameon=False, fontsize=5.8, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.06), handlelength=3.2)

fig.savefig("outputs/fig/rq4_network.pdf", bbox_inches="tight")
fig.savefig("outputs/fig/rq4_network.png", dpi=170, bbox_inches="tight")
print("figure done")

# origins table is generated by reftables.py
