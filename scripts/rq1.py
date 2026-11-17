"""RQ1 analysis stats + figures, computed from the catalogue."""
import json, re, statistics
from collections import Counter, defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = "outputs/fig"
import os; os.makedirs(OUT, exist_ok=True)
cat = json.load(open("data/catalogue.json"))
chan = {int(k): v for k, v in json.load(open("data/channel.json")).items()}
N = len(cat)

# ---------- palette (validated, dataviz reference slots 1-5) ----------
C = {"PT": "#2a78d6", "IT": "#eb6834", "TS": "#1baf7a", "EB": "#eda100", "MR": "#e87ba4"}
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
ROLES = ["PT", "IT", "TS", "EB"]
RNAME = {"PT": "Pre-training", "IT": "Instruction tuning", "TS": "Task-specific", "EB": "Evaluation benchmark"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.linewidth": 0.6, "pdf.fonttype": 42})

def roles(m): return m["role"].split("/")
years = list(range(2020, 2027))

# ---------- stats ----------
S = {}
yc = Counter(int(m["year"]) for m in cat)
S["year"] = {y: yc[y] for y in years}
S["since2024"] = sum(yc[y] for y in years if y >= 2024)
rc = Counter(r for m in cat for r in roles(m))
S["role_counts"] = dict(rc)
S["multi_role"] = sum(1 for m in cat if "/" in m["role"])
ry = defaultdict(Counter)
for m in cat:
    for r in roles(m): ry[r][int(m["year"])] += 1
S["role_year"] = {r: {y: ry[r][y] for y in years} for r in ROLES}
S["eb_2025_26"] = ry["EB"][2025] + ry["EB"][2026]
early = [m for m in cat if int(m["year"]) <= 2023]; late = [m for m in cat if int(m["year"]) >= 2025]
S["ts_share_early"] = sum("TS" in roles(m) for m in early) / len(early)
S["ts_share_late"] = sum("TS" in roles(m) for m in late) / len(late)
S["eb_share_late"] = sum("EB" in roles(m) for m in late) / len(late)
cc = Counter(chan.values()); S["channels"] = dict(cc)
peer = N - cc["Preprint only"] - cc["Data repository only"]; S["peer_reviewed"] = peer
acl = cc["Arabic-NLP venues"] + cc["Main *ACL conferences"] + cc["LREC"] + cc["Other *ACL workshops"]
S["acl_anthology"] = acl
pre_e = [m for m in cat if int(m["year"]) <= 2023]; pre_l = [m for m in cat if int(m["year"]) >= 2024]
S["preprint_share_2020_23"] = sum(chan[m["ref"]] == "Preprint only" for m in pre_e) / len(pre_e)
S["preprint_share_2024_26"] = sum(chan[m["ref"]] == "Preprint only" for m in pre_l) / len(pre_l)
ebs = [m for m in cat if "EB" in roles(m)]
S["eb_preprint"] = sum(chan[m["ref"]] == "Preprint only" for m in ebs)
TASK = {"QA": "Question answering", "TC": "Text classification", "GP": "General-purpose", "SL": "Sequence labelling / IE",
        "SEM": "Semantic analysis", "MT": "Machine translation", "SUM": "Summarization", "RSN": "Reasoning", "–": "Not coded"}
tc = Counter(m["task"] for m in cat); S["tasks"] = dict(tc)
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
dr = defaultdict(Counter)
for m in cat:
    for d in doms(m):
        for r in roles(m): dr[d][r] += 1
S["domain_role"] = {d: dict(v) for d, v in dr.items()}
spec = {"Rel", "Leg", "Bio", "Fin", "Sci", "Edu"}
S["specialised"] = sum(1 for m in cat if spec & set(doms(m)))
S["specialised_early"] = sum(1 for m in cat if spec & set(doms(m)) and int(m["year"]) <= 2023)
S["specialised_late"] = sum(1 for m in cat if spec & set(doms(m)) and int(m["year"]) >= 2025)

# ---------- scale: first reported quantity ----------
MUL = {"k": 1e3, "thousand": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "billion": 1e9, "t": 1e12, "trillion": 1e12}
def first_qty(s):
    s = re.sub(r"(?i)not (verified|specified)\s*/?", " ", s).replace(" ", " ")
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
    s, u = m.get("size", ""), m.get("unit", "")
    q = first_qty(s)
    if q is None: continue
    for r in roles(m): sz.append((r, unit_family(u, s), q, m["name"]))
groups = defaultdict(list)
for r, f, q, n in sz: groups[(r, f)].append(q)
S["scale"] = {f"{r}|{f}": {"n": len(v), "median": statistics.median(v)} for (r, f), v in groups.items() if len(v) >= 3}
S["n_with_size"] = len({n for _, _, _, n in sz})
json.dump(S, open("outputs/rq1_stats.json", "w"), indent=1, default=str)

# ---------- Figure A: 2x2 overview (Hajjaji-style) ----------
fig, ax = plt.subplots(2, 2, figsize=(6.6, 5.0), gridspec_kw={"hspace": 0.55, "wspace": 0.62})
# (a) cumulative papers per lifecycle role
a = ax[0, 0]
for r in ROLES:
    cum = np.cumsum([ry[r][y] for y in years])
    a.plot(years, cum, color=C[r], lw=2, marker="o", ms=3.2, label=RNAME[r])
    dy = {"PT": 4, "IT": -4, "EB": 6, "TS": -6}.get(r, 0)
    a.annotate(f"{cum[-1]}", (years[-1], cum[-1]), xytext=(5, dy), textcoords="offset points", va="center", color=INK, fontsize=7)
a.set_xticks(years); a.set_xticklabels([str(y) if y < 2026 else "2026†" for y in years], fontsize=6.5)
a.set_ylabel("Cumulative papers"); a.set_title("(a) Cumulative papers by lifecycle role", loc="left", fontsize=8, color=INK)
a.grid(axis="y", color=GRID, lw=0.6); a.set_axisbelow(True); a.spines[["top", "right"]].set_visible(False)
a.legend(frameon=False, fontsize=6.3, loc="upper left", borderaxespad=0.2); a.set_xlim(2019.6, 2026.8); a.set_ylim(0, 92)
# (b) release channels
b = ax[0, 1]
order = [k for k, _ in sorted(Counter(chan.values()).items(), key=lambda kv: -kv[1])]
vals = [cc[k] for k in order]
cols = [C["PT"] if k not in ("Preprint only", "Data repository only") else C["IT"] for k in order]
yb = np.arange(len(order))[::-1]
b.barh(yb, vals, color=cols, height=0.62)
for y_, v in zip(yb, vals): b.text(v + 0.6, y_, str(v), va="center", fontsize=6.5, color=INK)
b.set_yticks(yb); b.set_yticklabels(order, fontsize=6.5); b.set_xlabel("Papers")
b.set_title("(b) Release channel", loc="left", fontsize=8, color=INK)
from matplotlib.patches import Patch
b.legend(handles=[Patch(color=C["PT"], label="Peer-reviewed"), Patch(color=C["IT"], label="Not peer-reviewed")],
         frameon=False, fontsize=6.3, loc="lower right")
b.spines[["top", "right"]].set_visible(False); b.set_xlim(0, max(vals) * 1.18)
# (c) task families (reasoning is a separate capability flag, R3; hatched overlay = flagged papers)
c = ax[1, 0]
torder = ["QA", "TC", "GP", "SL", "SEM", "MT", "SUM"]
tv = [tc.get(t, 0) for t in torder]
rsn = Counter(m["task"] for m in cat if m.get("reasoning", "none") != "none")
rv = [rsn.get(t, 0) for t in torder]
yt = np.arange(len(torder))[::-1]
c.barh(yt, tv, color=C["PT"], height=0.62)
c.barh(yt, rv, color=C["EB"], height=0.62, hatch="///", edgecolor="white", linewidth=0.4,
       label="carries reasoning flag")
for y_, v in zip(yt, tv): c.text(v + 0.5, y_, str(v), va="center", fontsize=6.5, color=INK)
c.set_yticks(yt); c.set_yticklabels([TASK[t] for t in torder], fontsize=6.5); c.set_xlabel("Papers")
c.set_title("(c) Task family", loc="left", fontsize=8, color=INK)
c.legend(frameon=False, fontsize=6.3, loc="lower right")
c.spines[["top", "right"]].set_visible(False); c.set_xlim(0, max(tv) * 1.18)
# (d) domains
d = ax[1, 1]
dorder = [k for k, _ in dc.most_common()]
dv = [dc[k] for k in dorder]; yd = np.arange(len(dorder))[::-1]
d.barh(yd, dv, color=C["PT"], height=0.62)
for y_, v in zip(yd, dv): d.text(v + 0.5, y_, str(v), va="center", fontsize=6.5, color=INK)
d.set_yticks(yd); d.set_yticklabels([DOM[k] for k in dorder], fontsize=6.3); d.set_xlabel("Papers (multi-label)")
d.set_title("(d) Domain", loc="left", fontsize=8, color=INK)
d.spines[["top", "right"]].set_visible(False); d.set_xlim(0, max(dv) * 1.18)
fig.savefig(f"{OUT}/rq1_overview.pdf", bbox_inches="tight"); fig.savefig(f"{OUT}/rq1_overview.png", dpi=170, bbox_inches="tight")

# ---------- Figure B: coverage gap map (domain x lifecycle role) ----------
from matplotlib.colors import ListedColormap, BoundaryNorm
ramp = ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]
bounds = [0.5, 1.5, 2.5, 4.5, 8.5, 14.5, 22.5, 60]
cmap = ListedColormap(ramp); norm = BoundaryNorm(bounds, cmap.N)
rows_ = dorder
M = np.array([[dr[k].get(r, 0) for r in ROLES] for k in rows_], dtype=float)
fig2, g = plt.subplots(figsize=(4.4, 4.6))
Mm = np.ma.masked_where(M == 0, M)
g.imshow(Mm, cmap=cmap, norm=norm, aspect="auto")
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        v = int(M[i, j])
        if v == 0:
            g.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, hatch="////", edgecolor="#c3c2b7", lw=0))
            g.text(j, i, "–", ha="center", va="center", fontsize=7, color=INK2)
        else:
            g.text(j, i, str(v), ha="center", va="center", fontsize=7, color="white" if v >= 5 else INK)
g.set_xticks(range(4)); g.set_xticklabels(["Pre-\ntraining", "Instruction\ntuning", "Task-\nspecific", "Evaluation\nbenchmark"], fontsize=6.8)
g.set_yticks(range(len(rows_))); g.set_yticklabels([f"{DOM[k]} ({dc[k]})" for k in rows_], fontsize=6.8)
g.tick_params(length=0); g.xaxis.tick_top()
for sp in g.spines.values(): sp.set_visible(False)
g.set_xticks(np.arange(-.5, 4, 1), minor=True); g.set_yticks(np.arange(-.5, len(rows_), 1), minor=True)
g.grid(which="minor", color="white", lw=1.5); g.tick_params(which="minor", length=0)
fig2.savefig(f"{OUT}/rq1_gapmap.pdf", bbox_inches="tight"); fig2.savefig(f"{OUT}/rq1_gapmap.png", dpi=170, bbox_inches="tight")

zero = [(DOM[k], RNAME[r]) for k in rows_ for r in ROLES if dr[k].get(r, 0) == 0]
S["empty_cells"] = len(zero); S["empty_list"] = zero
json.dump(S, open("outputs/rq1_stats.json", "w"), indent=1, default=str)
print(json.dumps({k: S[k] for k in ["year", "since2024", "role_counts", "multi_role", "eb_2025_26", "peer_reviewed",
      "acl_anthology", "eb_preprint", "tasks", "specialised", "specialised_early", "specialised_late", "n_with_size", "empty_cells"]}, default=str))
print("ts early/late", round(S["ts_share_early"], 3), round(S["ts_share_late"], 3), "eb late", round(S["eb_share_late"], 3))
print("preprint 20-23 / 24-26", round(S["preprint_share_2020_23"], 3), round(S["preprint_share_2024_26"], 3))
for k, v in sorted(S["scale"].items()): print("scale", k, v)
