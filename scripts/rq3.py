"""RQ3: documentation of MSA coverage and separation (variety codes from the 132-paper catalogue)."""
import json, os
from collections import Counter, defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

os.makedirs("outputs/fig", exist_ok=True)
cat = json.load(open("data/catalogue.json"))
N = len(cat)
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
BLUE, BLUE_L, ORANGE = "#2a78d6", "#9ec5f4", "#eb6834"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6, "pdf.fonttype": 42})
def V(m): return "ML" if m["variety"].startswith("ML") else m["variety"]
def roles(m): return m["role"].split("/")
named = {"MSA", "MSA+V", "MSA+L"}
c = Counter(V(m) for m in cat)

fig = plt.figure(figsize=(7.4, 2.8))
gs = fig.add_gridspec(1, 3, width_ratios=[1.45, 1, 1.05], wspace=0.5)
# (a) documentation funnel
a = fig.add_subplot(gs[0])
steps = [("Included as MSA datasets", N), ("Name MSA explicitly", sum(c[k] for k in named)),
         ("Name MSA with other\nArabic varieties", c["MSA+V"])]
for i, (lab, v) in enumerate(steps):
    y = len(steps) - 1 - i
    a.barh(y, v, color=[BLUE_L, BLUE, "#184f95"][i], height=0.6)
    a.text(v + 2, y, f"{v} ({100 * v / N:.1f}%)" if i else f"{v}", va="center", fontsize=6.8, color=INK)
    a.text(-3, y, lab, ha="right", va="center", fontsize=6.8, color=INK)
a.set_xlim(0, N * 1.32); a.set_yticks([]); a.set_xlabel("Papers")
a.spines[["top", "right", "left"]].set_visible(False)
a.set_title("(a) Documentation funnel", loc="left", fontsize=8, color=INK, x=-0.62)
# (b) share naming MSA by lifecycle role
b = fig.add_subplot(gs[1])
R = [("PT", "PT"), ("IT", "IT"), ("TS", "TS"), ("EB", "EB")]
rr = defaultdict(lambda: [0, 0])
for m in cat:
    for r in roles(m): rr[r][1] += 1; rr[r][0] += V(m) in named
vals = [100 * rr[r][0] / rr[r][1] for r, _ in R]
xs = range(len(R))
b.bar(xs, vals, color=BLUE, width=0.6)
for x, (r, _), v in zip(xs, R, vals): b.text(x, v + 1.5, f"{v:.0f}%\n({rr[r][0]}/{rr[r][1]})", ha="center", fontsize=5.9, color=INK)
b.set_xticks(list(xs)); b.set_xticklabels([l for _, l in R], fontsize=7)
b.set_ylim(0, 55); b.set_xlim(-0.8, len(R) - 0.2); b.set_ylabel("Papers naming MSA (%)")
b.spines[["top", "right"]].set_visible(False); b.grid(axis="y", color=GRID, lw=0.6); b.set_axisbelow(True)
b.set_title("(b) By lifecycle role", loc="left", fontsize=8, color=INK)
# (c) by period
cc = fig.add_subplot(gs[2])
P = ["2020–2023", "2024", "2025", "2026"]
pp = defaultdict(lambda: [0, 0])
for m in cat:
    p = "2020–2023" if int(m["year"]) <= 2023 else m["year"]
    pp[p][1] += 1; pp[p][0] += V(m) in named
vals = [100 * pp[p][0] / pp[p][1] for p in P]
cc.bar(range(4), vals, color=BLUE, width=0.6)
for x, p, v in zip(range(4), P, vals): cc.text(x, v + 1.5, f"{v:.0f}%\n({pp[p][0]}/{pp[p][1]})", ha="center", fontsize=5.9, color=INK)
cc.set_xticks(range(4)); cc.set_xticklabels(["2020–\n2023", "2024", "2025", "2026†"], fontsize=6.0)
cc.set_ylim(0, 55); cc.set_xlim(-0.8, 3.8); cc.spines[["top", "right"]].set_visible(False); cc.grid(axis="y", color=GRID, lw=0.6); cc.set_axisbelow(True)
cc.set_title("(c) By period", loc="left", fontsize=8, color=INK)
fig.savefig("outputs/fig/rq3_variety.pdf", bbox_inches="tight"); fig.savefig("outputs/fig/rq3_variety.png", dpi=170, bbox_inches="tight")
print("ok", dict(c))
