"""RQ1 analysis: composition of the catalogue (years, roles, channels, tasks, domains, scale)
and the two RQ1 figures. Run from the repository root:  python3 scripts/rq1.py

The counting unit is the RECORD (review note 15). Nothing is tied to a record count.

DEFINITIONS
Channel summary (note 15)
    peer-reviewed publications = records whose channel is neither 'Preprint only' nor
    'Data repository only'; preprint-only records = channel 'Preprint only';
    repository-only releases = channel 'Data repository only'. The three sum to N.
Scale (note 6)
    Every scale statistic is computed from size_rec: the number is size_rec.value and
    the unit family is size_rec.unit_family. The workbook Size string is not used.
    For multilingual and bilingual records the value is the Arabic part when the source
    states it (size_rec.scope == 'arabic'). Records whose value is null are excluded and
    listed under 'scale_excluded'. Medians are computed within one unit family only
    (per family, and per lifecycle role x family), never across families; n is given
    for every cell. A multi-role record enters each of its roles. Records whose value
    is a whole-resource figure because no Arabic figure is stated (scope == 'total' with
    a non-null value) are included, are listed under 'scale_scope_total_included', and
    the medians without them are given under 'scale_excl_scope_total'.
    The previous result (first number parsed from the workbook Size string, family
    guessed from the Unit and Size strings, cells with n >= 3 only) is kept under
    'scale_old_rule' and 'n_with_size_old_rule'.
Trends (note 17)
    One period binning: 2020-2023, 2024, 2025, 2026. Every trend share is given as
    count, n, share and a 95% Wilson interval per bin under 'trends'. The earlier
    two-group keys (ts_share_early, ts_share_late, eb_share_late, preprint_share_2020_23,
    preprint_share_2024_26, specialised_early, specialised_late) keep their previous
    definition for comparison only and are listed under 'legacy_binning_keys'; they do
    not follow the single binning and should not be cited as trends.
"""
import json, re, statistics, os, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = "outputs/fig"
os.makedirs(OUT, exist_ok=True)
cat = json.load(open("data/catalogue.json"))
chan = {int(k): v for k, v in json.load(open("data/channel.json")).items()}
N = len(cat)
assert {m["ref"] for m in cat} <= set(chan), "channel.json does not cover every record"

# ---------- palette (validated, dataviz reference slots 1-5) ----------
C = {"PT": "#2a78d6", "IT": "#eb6834", "TS": "#1baf7a", "EB": "#eda100", "MR": "#e87ba4"}
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
ROLES = K.role_list(cat)          # the four canonical roles plus any other role present in the data
RNAME = {r: K.role_name(r) for r in ROLES}
for r in ROLES: C.setdefault(r, "#8f8e88")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.linewidth": 0.6, "pdf.fonttype": 42})

roles = K.roles
yrs_present = [int(m["year"]) for m in cat]
years = list(range(min(2020, min(yrs_present)), max(2026, max(yrs_present)) + 1))
PRE, REPO_ONLY = "Preprint only", "Data repository only"

# ---------- stats ----------
S = {"n_records": N, "unit": "records", "period_binning": K.PERIOD_DEFINITION}
yc = Counter(int(m["year"]) for m in cat)
S["year"] = {y: yc[y] for y in years}
assert sum(S["year"].values()) == N
S["since2024"] = sum(yc[y] for y in years if y >= 2024)
rc = Counter(r for m in cat for r in roles(m))
S["role_counts"] = dict(rc)
S["role_strings"] = dict(Counter(m["role"] for m in cat))
assert sum(S["role_strings"].values()) == N
S["multi_role"] = sum(1 for m in cat if len(roles(m)) > 1)
ry = defaultdict(Counter)
for m in cat:
    for r in roles(m): ry[r][int(m["year"])] += 1
S["role_year"] = {r: {y: ry[r][y] for y in years} for r in ROLES}
S["eb_2025_26"] = ry["EB"][2025] + ry["EB"][2026]
early = [m for m in cat if int(m["year"]) <= 2023]; late = [m for m in cat if int(m["year"]) >= 2025]
fr = lambda k, n: (k / n if n else None)
S["ts_share_early"] = fr(sum("TS" in roles(m) for m in early), len(early))
S["ts_share_late"] = fr(sum("TS" in roles(m) for m in late), len(late))
S["eb_share_late"] = fr(sum("EB" in roles(m) for m in late), len(late))
cc = Counter(chan[m["ref"]] for m in cat); S["channels"] = dict(cc)
assert sum(cc.values()) == N
peer = N - cc[PRE] - cc[REPO_ONLY]; S["peer_reviewed"] = peer
S["channel_summary"] = {"peer-reviewed publications": K.share_ci(peer, N),
                        "preprint-only records": K.share_ci(cc[PRE], N),
                        "repository-only releases": K.share_ci(cc[REPO_ONLY], N)}
assert sum(v["count"] for v in S["channel_summary"].values()) == N
S["channel_summary_text"] = (f"{N} included records: {peer} peer-reviewed publications, {cc[PRE]} preprint-only records, "
                             f"and {cc[REPO_ONLY]} repository-only releases")
acl = cc["Arabic-NLP venues"] + cc["Main *ACL conferences"] + cc["LREC"] + cc["Other *ACL workshops"]
S["acl_anthology"] = acl
pre_e = [m for m in cat if int(m["year"]) <= 2023]; pre_l = [m for m in cat if int(m["year"]) >= 2024]
S["preprint_share_2020_23"] = fr(sum(chan[m["ref"]] == PRE for m in pre_e), len(pre_e))
S["preprint_share_2024_26"] = fr(sum(chan[m["ref"]] == PRE for m in pre_l), len(pre_l))
ebs = [m for m in cat if "EB" in roles(m)]
S["eb_preprint"] = sum(chan[m["ref"]] == PRE for m in ebs)
S["preprint_by_role"] = K.by_role(cat, lambda m: chan[m["ref"]] == PRE, ROLES)
S["repository_only_roles"] = [m["role"] for m in cat if chan[m["ref"]] == REPO_ONLY]
TASK = {"QA": "Question answering", "TC": "Text classification", "GP": "General-purpose", "SL": "Sequence labelling / IE",
        "SEM": "Semantic analysis", "MT": "Machine translation", "SUM": "Summarization", "RSN": "Reasoning", "-": "Not coded"}
tc = Counter(m["task"] for m in cat); S["tasks"] = dict(tc)
assert sum(tc.values()) == N
tr = defaultdict(Counter)
for m in cat:
    for r in roles(m): tr[m["task"]][r] += 1
S["task_role"] = {t: dict(v) for t, v in tr.items()}
DOM = {"Gen": "General / multi-genre", "News": "News", "Edu": "Educational / academic", "Rel": "Religious",
       "Oth": "Other", "Web": "Web", "Sci": "Scientific / technical", "Lit": "Literature / poetry",
       "Cult": "Culture", "Wiki": "Wikipedia", "Leg": "Legal", "Soc": "Social media", "Bio": "Biomedical / health",
       "Fin": "Finance"}
def doms(m): return [d.strip() for d in m["domain"].split(",") if d.strip()]
dc = Counter(d for m in cat for d in doms(m)); S["domains"] = dict(dc)
S["multi_domain_records"] = sum(1 for m in cat if len(doms(m)) > 1)
dr = defaultdict(Counter)
for m in cat:
    for d in doms(m):
        for r in roles(m): dr[d][r] += 1
S["domain_role"] = {d: dict(v) for d, v in dr.items()}
spec = {"Rel", "Leg", "Bio", "Fin", "Sci", "Edu"}
is_spec = lambda m: bool(spec & set(doms(m)))
S["specialised"] = sum(1 for m in cat if is_spec(m))
S["specialised_early"] = sum(1 for m in cat if is_spec(m) and int(m["year"]) <= 2023)
S["specialised_late"] = sum(1 for m in cat if is_spec(m) and int(m["year"]) >= 2025)
S["legacy_binning_keys"] = ["ts_share_early", "ts_share_late", "eb_share_late", "preprint_share_2020_23",
                            "preprint_share_2024_26", "specialised_early", "specialised_late"]

# ---------- trends: one binning, count / n / share / 95% Wilson interval per bin (note 17) ----------
S["period_counts"] = dict(Counter(K.period_of(m) for m in cat))
S["period_counts"] = {p: S["period_counts"].get(p, 0) for p in K.PERIODS}
assert sum(S["period_counts"].values()) == N
S["trends"] = {
    "role_share": {r: K.trend(cat, lambda m, r=r: r in roles(m)) for r in ROLES},
    "preprint_only_share": K.trend(cat, lambda m: chan[m["ref"]] == PRE),
    "repository_only_share": K.trend(cat, lambda m: chan[m["ref"]] == REPO_ONLY),
    "peer_reviewed_share": K.trend(cat, lambda m: chan[m["ref"]] not in (PRE, REPO_ONLY)),
    "specialised_domain_share": K.trend(cat, is_spec),
    "task_share": {t: K.trend(cat, lambda m, t=t: m["task"] == t) for t in sorted(tc, key=lambda t: -tc[t])},
}

# ---------- scale (note 6): from size_rec only ----------
def cell(recs):
    v = [m["size_rec"]["value"] for m in recs]
    return {"n": len(v), "median": statistics.median(v), "min": min(v), "max": max(v),
            "units": dict(Counter(m["size_rec"]["unit"] for m in recs))}
sized = [m for m in cat if m["size_rec"]["value"] is not None]
unsized = [m for m in cat if m["size_rec"]["value"] is None]
assert len(sized) + len(unsized) == N
FAMS = sorted({m["size_rec"]["unit_family"] for m in cat})
S["n_with_size"] = len(sized)
S["scale_excluded"] = [{"ref": m["ref"], "name": m["name"], "role": m["role"], "unit_family": m["size_rec"]["unit_family"],
                        "scope": m["size_rec"]["scope"], "value_total": m["size_rec"]["value_total"],
                        "reason": "size_rec.value is null"} for m in unsized]
S["scale_scope"] = dict(Counter(m["size_rec"]["scope"] for m in sized))
tot_inc = [m for m in sized if m["size_rec"]["scope"] == "total"]
S["scale_scope_total_included"] = [{"ref": m["ref"], "name": m["name"], "role": m["role"], "value": m["size_rec"]["value"],
                                    "unit": m["size_rec"]["unit"], "unit_family": m["size_rec"]["unit_family"]} for m in tot_inc]
def scale_tables(recs):
    fam = {f: cell([m for m in recs if m["size_rec"]["unit_family"] == f]) for f in FAMS
           if any(m["size_rec"]["unit_family"] == f for m in recs)}
    rf = {}
    for r in ROLES:
        for f in FAMS:
            g = [m for m in recs if r in roles(m) and m["size_rec"]["unit_family"] == f]
            if g: rf[f"{r}|{f}"] = cell(g)
    return fam, rf
S["scale_by_family"], S["scale"] = scale_tables(sized)
assert sum(v["n"] for v in S["scale_by_family"].values()) == len(sized)
for r in ROLES:
    assert sum(v["n"] for k, v in S["scale"].items() if k.split("|")[0] == r) == sum(1 for m in sized if r in roles(m))
S["scale_n_by_role"] = {r: {"with_value": sum(1 for m in sized if r in roles(m)),
                            "value_null": sum(1 for m in unsized if r in roles(m)),
                            "n": rc[r]} for r in ROLES}
fam_x, rf_x = scale_tables([m for m in sized if m["size_rec"]["scope"] != "total"])
S["scale_excl_scope_total"] = {"by_family": fam_x, "by_role_family": rf_x}
S["scale_definition"] = ("size_rec.value with size_rec.unit_family; value null excluded; Arabic part for multilingual "
                         "records when stated (scope 'arabic'); medians within one unit family only")

# ---------- scale, old rule (kept for the change report): first quantity parsed from the workbook string ----------
MUL = {"k": 1e3, "thousand": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "billion": 1e9, "t": 1e12, "trillion": 1e12}
def first_qty(s):
    s = re.sub(r"(?i)not (verified|specified)\s*/?", " ", s).replace("\u2009", " ")
    m = re.search(r"(\d[\d,]*\.?\d*)\s*(trillion|billion|million|thousand|[kKmMbBtT](?![a-z]))?", s)
    if not m: return None
    v = float(m.group(1).replace(",", ""))
    if m.group(2): v *= MUL[m.group(2).lower()]
    return v
def unit_family(u, s):
    t = (u + " " + s).lower()
    if re.search(r"\bgb\b|\btb\b|bytes", t): return "storage"
    if re.search(r"token|word", t) and not re.search(r"question|pair|sentence|lemma", t): return "volume"
    if re.search(r"instruction|dialog|conversation|interaction|prompt-completion", t): return "instructions"
    if re.search(r"question|prompt|item|instance|sample|problem|task|query|claim|test", t): return "items"
    if re.search(r"sentence|pair", t): return "pairs"
    if re.search(r"document|article|record|tweet|essay|dissertation|post|title|page|case|verse|ayah|file", t): return "documents"
    return "other"
sz = []
for m in cat:
    s, u = str(m.get("xl", {}).get("Size", "")), str(m.get("xl", {}).get("Unit", ""))
    q = first_qty(s)
    if q is None: continue
    for r in roles(m): sz.append((r, unit_family(u, s), q, m["name"]))
groups = defaultdict(list)
for r, f, q, n in sz: groups[(r, f)].append(q)
S["scale_old_rule"] = {f"{r}|{f}": {"n": len(v), "median": statistics.median(v)} for (r, f), v in groups.items() if len(v) >= 3}
S["n_with_size_old_rule"] = len({n for _, _, _, n in sz})
json.dump(S, open("outputs/rq1_stats.json", "w"), indent=1, default=str)

# ---------- Figure A: 2x2 overview (Hajjaji-style) ----------
fig, ax = plt.subplots(2, 2, figsize=(6.6, 5.0), gridspec_kw={"hspace": 0.55, "wspace": 0.62})
# (a) cumulative records per lifecycle role
a = ax[0, 0]
for r in ROLES:
    cum = np.cumsum([ry[r][y] for y in years])
    a.plot(years, cum, color=C[r], lw=2, marker="o", ms=3.2, label=RNAME[r])
    dy = {"PT": 4, "IT": -4, "EB": 6, "TS": -6}.get(r, 0)
    a.annotate(f"{cum[-1]}", (years[-1], cum[-1]), xytext=(5, dy), textcoords="offset points", va="center", color=INK, fontsize=7)
a.set_xticks(years); a.set_xticklabels([str(y) if y != 2026 else "2026†" for y in years], fontsize=6.5)
a.set_ylabel("Cumulative records"); a.set_title("(a) Cumulative records by lifecycle role", loc="left", fontsize=8, color=INK)
a.grid(axis="y", color=GRID, lw=0.6); a.set_axisbelow(True); a.spines[["top", "right"]].set_visible(False)
a.legend(frameon=False, fontsize=6.3, loc="upper left", borderaxespad=0.2); a.set_xlim(years[0] - 0.4, years[-1] + 0.8); a.set_ylim(0, 1.07 * max(rc.values()))
# (b) release channels
b = ax[0, 1]
order = [k for k, _ in sorted(cc.items(), key=lambda kv: -kv[1])]
vals = [cc[k] for k in order]
cols = [C["PT"] if k not in ("Preprint only", "Data repository only") else C["IT"] for k in order]
yb = np.arange(len(order))[::-1]
b.barh(yb, vals, color=cols, height=0.62)
for y_, v in zip(yb, vals): b.text(v + 0.6, y_, str(v), va="center", fontsize=6.5, color=INK)
b.set_yticks(yb); b.set_yticklabels(order, fontsize=6.5); b.set_xlabel("Records")
b.set_title("(b) Release channel", loc="left", fontsize=8, color=INK)
from matplotlib.patches import Patch
b.legend(handles=[Patch(color=C["PT"], label="Peer-reviewed"), Patch(color=C["IT"], label="Not peer-reviewed")],
         frameon=False, fontsize=6.3, loc="lower right")
b.spines[["top", "right"]].set_visible(False); b.set_xlim(0, max(vals) * 1.18)
# (c) task families (reasoning is a separate capability flag, R3; hatched overlay = flagged records)
c = ax[1, 0]
torder = ["QA", "TC", "GP", "SL", "SEM", "MT", "SUM"]
torder += sorted(t for t in tc if t not in torder)   # any other task code present in the data
tv = [tc.get(t, 0) for t in torder]
rsn = Counter(m["task"] for m in cat if m.get("reasoning", "none") != "none")
rv = [rsn.get(t, 0) for t in torder]
yt = np.arange(len(torder))[::-1]
c.barh(yt, tv, color=C["PT"], height=0.62)
c.barh(yt, rv, color=C["EB"], height=0.62, hatch="///", edgecolor="white", linewidth=0.4,
       label="carries reasoning flag")
for y_, v in zip(yt, tv): c.text(v + 0.5, y_, str(v), va="center", fontsize=6.5, color=INK)
c.set_yticks(yt); c.set_yticklabels([TASK.get(t, t) for t in torder], fontsize=6.5); c.set_xlabel("Records")
c.set_title("(c) Task family", loc="left", fontsize=8, color=INK)
c.legend(frameon=False, fontsize=6.3, loc="lower right")
c.spines[["top", "right"]].set_visible(False); c.set_xlim(0, max(tv) * 1.18)
# (d) domains
d = ax[1, 1]
dorder = [k for k, _ in dc.most_common()]
dv = [dc[k] for k in dorder]; yd = np.arange(len(dorder))[::-1]
d.barh(yd, dv, color=C["PT"], height=0.62)
for y_, v in zip(yd, dv): d.text(v + 0.5, y_, str(v), va="center", fontsize=6.5, color=INK)
d.set_yticks(yd); d.set_yticklabels([DOM.get(k, k) for k in dorder], fontsize=6.3); d.set_xlabel("Records (multi-label)")
d.set_title("(d) Domain", loc="left", fontsize=8, color=INK)
d.spines[["top", "right"]].set_visible(False); d.set_xlim(0, max(dv) * 1.18)
fig.savefig(f"{OUT}/rq1_overview.pdf", bbox_inches="tight"); fig.savefig(f"{OUT}/rq1_overview.png", dpi=170, bbox_inches="tight")

# ---------- Figure B: coverage gap map (domain x lifecycle role) ----------
from matplotlib.colors import ListedColormap, BoundaryNorm
ramp = ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]
rows_ = dorder
M = np.array([[dr[k].get(r, 0) for r in ROLES] for k in rows_], dtype=float)
bounds = [0.5, 1.5, 2.5, 4.5, 8.5, 14.5, 22.5, max(60, M.max() + 0.5)]   # top bound follows the data
cmap = ListedColormap(ramp); norm = BoundaryNorm(bounds, cmap.N)
fig2, g = plt.subplots(figsize=(4.4, 4.6))
Mm = np.ma.masked_where(M == 0, M)
g.imshow(Mm, cmap=cmap, norm=norm, aspect="auto")
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        v = int(M[i, j])
        if v == 0:
            g.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, hatch="////", edgecolor="#c3c2b7", lw=0))
            g.text(j, i, "0", ha="center", va="center", fontsize=7, color=INK2)
        else:
            g.text(j, i, str(v), ha="center", va="center", fontsize=7, color="white" if v >= 5 else INK)
XL = {"PT": "Pre-\ntraining", "IT": "Instruction\ntuning", "TS": "Task-\nspecific", "EB": "Evaluation\nbenchmark"}
g.set_xticks(range(len(ROLES))); g.set_xticklabels([XL.get(r, r) for r in ROLES], fontsize=6.8)
g.set_yticks(range(len(rows_))); g.set_yticklabels([f"{DOM.get(k, k)} ({dc[k]})" for k in rows_], fontsize=6.8)
g.tick_params(length=0); g.xaxis.tick_top()
for sp in g.spines.values(): sp.set_visible(False)
g.set_xticks(np.arange(-.5, len(ROLES), 1), minor=True); g.set_yticks(np.arange(-.5, len(rows_), 1), minor=True)
g.grid(which="minor", color="white", lw=1.5); g.tick_params(which="minor", length=0)
fig2.savefig(f"{OUT}/rq1_gapmap.pdf", bbox_inches="tight"); fig2.savefig(f"{OUT}/rq1_gapmap.png", dpi=170, bbox_inches="tight")

zero = [(DOM.get(k, k), RNAME[r]) for k in rows_ for r in ROLES if dr[k].get(r, 0) == 0]
S["empty_cells"] = len(zero); S["empty_list"] = zero
json.dump(S, open("outputs/rq1_stats.json", "w"), indent=1, default=str)
print(json.dumps({k: S[k] for k in ["n_records", "year", "since2024", "role_counts", "multi_role", "eb_2025_26", "peer_reviewed",
      "acl_anthology", "eb_preprint", "tasks", "specialised", "n_with_size", "n_with_size_old_rule", "empty_cells"]}, default=str))
print(S["channel_summary_text"])
def _f(d): return f"{d['count']}/{d['n']}" + (f" = {100*d['share']:.1f}% [{100*d['ci95_low']:.1f}, {100*d['ci95_high']:.1f}]" if d["n"] else "")
for r in ROLES: print("trend role", r, {p: _f(v) for p, v in S["trends"]["role_share"][r].items()})
for k in ["preprint_only_share", "peer_reviewed_share", "specialised_domain_share"]:
    print("trend", k, {p: _f(v) for p, v in S["trends"][k].items()})
for k, v in sorted(S["scale_by_family"].items()): print("scale family", k, {x: v[x] for x in ("n", "median", "min", "max")})
for k, v in sorted(S["scale"].items()): print("scale", k, {x: v[x] for x in ("n", "median")})
print("scale excluded (value null):", [(e["ref"], e["name"]) for e in S["scale_excluded"]])
print("scale, whole-resource value included (scope total):", [(e["ref"], e["name"]) for e in S["scale_scope_total_included"]])
for k, v in sorted(S["scale_old_rule"].items()): print("scale_old_rule", k, v)
