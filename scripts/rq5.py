"""RQ5: retrievability, licensing, versions, splits + future-directions wheel."""
import json, os, math
from collections import Counter, defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle

os.makedirs("outputs/fig", exist_ok=True)
cat = json.load(open("data/catalogue.json"))
A = {k: set(v) for k, v in json.load(open("data/access_sup.json")).items()}
N = len(cat)
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
SL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6, "pdf.fonttype": 42})
loc = A["REPO"] | A["PROJ"]; lic = A["LIC_STD"] | A["LIC_REPO"]; ver = A["VER_NUM"] | A["VER_YEAR"]
spl = {m["ref"] for m in cat if m["split_kind"] != "none"}
def roles(m): return m["role"].split("/")

# ---------- Figure: reuse readiness ----------
fig = plt.figure(figsize=(6.6, 2.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1], wspace=0.55)
a = fig.add_subplot(gs[0])
steps = [("All reviewed papers", set(m["ref"] for m in cat)), ("Data location given", loc),
         ("... and standard licence", loc & lic), ("... and split information", loc & lic & spl),
         ("... and version identifier", loc & lic & spl & ver)]
ramp = ["#cde2fb", "#86b6ef", "#3987e5", "#256abf", "#184f95"]
for i, (lab, s) in enumerate(steps):
    y = len(steps) - 1 - i; v = len(s)
    a.barh(y, max(v, 0.0001), color=ramp[i], height=0.62)
    a.text(v + 2, y, f"{v}" + (f" ({100 * v / N:.1f}%)" if i else ""), va="center", fontsize=6.8, color=INK)
    a.text(-3, y, lab, ha="right", va="center", fontsize=6.8, color=INK)
a.set_xlim(0, N * 1.3); a.set_yticks([]); a.set_xlabel("Papers")
a.spines[["top", "right", "left"]].set_visible(False)
a.set_title("(a) Reuse-readiness funnel", loc="left", fontsize=8, color=INK, x=-0.55)
b = fig.add_subplot(gs[1])
RO = ["PT", "IT", "TS", "EB"]
R = defaultdict(Counter)
for m in cat:
    for r in roles(m):
        R[r]["n"] += 1; R[r]["loc"] += m["ref"] in loc; R[r]["lic"] += m["ref"] in lic; R[r]["spl"] += m["ref"] in spl; R[r]["licp"] += m["ref"] in A["LIC_STD"]
ind = [("loc", "Data location given"), ("spl", "Split information given"), ("lic", "Standard licence (paper or repository)"), ("licp", "Standard licence stated in the paper")]
for k, (key, lab) in enumerate(ind):
    xs = [100 * R[r][key] / R[r]["n"] for r in RO]
    ys = [3 - i for i in range(4)]
    b.plot(xs, ys, "o", color=SL[k], ms=6, label=lab, zorder=3)
for i in range(4):
    vals = [100 * R[RO[i]][key] / R[RO[i]]["n"] for key, _ in ind]
    b.plot([min(vals), max(vals)], [3 - i, 3 - i], color=GRID, lw=2, zorder=1)
b.set_yticks(range(4)); b.set_yticklabels([f"{r} (n={R[r]['n']})" for r in RO][::-1], fontsize=7)
b.set_xlim(0, 100); b.set_xlabel("Papers in role (%)"); b.grid(axis="x", color=GRID, lw=0.6); b.set_axisbelow(True)
b.spines[["top", "right", "left"]].set_visible(False); b.tick_params(axis="y", length=0)
b.set_title("(b) By lifecycle role", loc="left", fontsize=8, color=INK)
b.legend(frameon=False, fontsize=6.3, loc="upper center", bbox_to_anchor=(0.3, -0.28), ncol=1)
fig.savefig("outputs/fig/rq5_readiness.pdf", bbox_inches="tight"); fig.savefig("outputs/fig/rq5_readiness.png", dpi=170, bbox_inches="tight")

# ---------- Figure: future directions wheel ----------
DIRS = [
    ("Balance the\ndata lifecycle", "RQ1", ["Open MSA pre-training", "and SFT corpora", "Preference data"]),
    ("Close task and\ndomain gaps", "RQ1", ["Reasoning training data", "MT and summarization", "benchmarks"]),
    ("Make quality\ncontrol measurable", "RQ2", ["Agreement statistics", "Checks on generated", "and translated items"]),
    ("State the\nlanguage variety", "RQ3", ["Name MSA and", "other varieties", "Instance-level tags"]),
    ("Build from\nArabic sources", "RQ4", ["Native benchmarks", "Named upstream", "datasets and versions"]),
    ("Release\nreusable artefacts", "RQ5", ["Standard licence,", "version, splits", "Persistent identifiers"]),
]
fig, ax = plt.subplots(figsize=(5.2, 5.2))
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.36, 1.36); ax.set_ylim(-1.36, 1.36)
n = len(DIRS); fills = ["#e6effc", "#cde2fb"]
for i, (title, rq, bullets) in enumerate(DIRS):
    t0 = 120 - i * 360 / n; t1 = t0 - 360 / n
    ax.add_patch(Wedge((0, 0), 1.0, t1, t0, width=0.62, facecolor=fills[i % 2], edgecolor="white", lw=2))
    ax.add_patch(Wedge((0, 0), 1.09, t1, t0, width=0.07, facecolor="#2a78d6", edgecolor="white", lw=2))
    mid = math.radians((t0 + t1) / 2)
    # RQ label on outer ring
    ax.text(1.2 * math.cos(mid), 1.2 * math.sin(mid), rq, ha="center", va="center", fontsize=7.4, color="#1c5cab",
            fontweight="bold")
    r = 0.69
    cx, cy = r * math.cos(mid), r * math.sin(mid)
    ax.text(cx, cy + 0.09, title, ha="center", va="bottom", fontsize=6.2, fontweight="bold", color=INK, linespacing=1.1)
    ax.text(cx, cy + 0.05, "\n".join(bullets), ha="center", va="top", fontsize=5.5, color=INK2, linespacing=1.15)
ax.add_patch(Circle((0, 0), 0.37, facecolor="#2a78d6", edgecolor="white", lw=2))
ax.text(0, 0, "Future\ndirections\nfor MSA\ndatasets", ha="center", va="center", fontsize=8.2, color="white",
        fontweight="bold", linespacing=1.15)
fig.savefig("outputs/fig/rq5_wheel.pdf", bbox_inches="tight"); fig.savefig("outputs/fig/rq5_wheel.png", dpi=170, bbox_inches="tight")
print("ok")
