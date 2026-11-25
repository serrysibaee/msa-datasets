"""RQ3: documentation of language variety. Run from the repository root:  python3 scripts/rq3.py
Writes rq3_stats.json (new) and fig/rq3_variety.(pdf|png). The counting unit is the RECORD.

DEFINITIONS (note 8: three separate questions, recorded in var3)
q1  Does the source identify MSA in the released data?  'yes' | 'partly' | 'no'
q2  Are other varieties present?  'yes, stated' | 'yes, evident' | 'no, stated' | 'not stated'
q3  Can users distinguish the varieties in the record (for a multilingual resource, in its Arabic section)?
    'yes' | 'no' | 'not determined' | 'not applicable'
Names MSA (new rule)   : q1 in ('yes', 'partly'); always reported with the split
                         yes / partly / no.
Names MSA (old rule)   : variety code in ('MSA', 'MSA+V', 'MSA+L'); kept under '_old_rule'.
Separation (new rule)  : q3, reported next to q2 (cross-table q2 x q3).
Separation (old rule)  : variety code == 'MSA+V' (names MSA alongside another Arabic
                         variety); kept under '_old_rule'.
Tiers                  : msa_tier as coded (corrected tiers).
Trends (note 17)       : one binning 2020-2023, 2024, 2025, 2026; count, n, share and
                         95% Wilson interval per bin.
"""
import json, os, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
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
V = K.variety_class
roles = K.roles
ROLES = K.role_list(cat)
named = set(K.NAMED_OLD)
c = Counter(V(m) for m in cat)
q1 = lambda m: m["var3"]["q1"]; q2 = lambda m: m["var3"]["q2"]; q3 = lambda m: m["var3"]["q3"]

# ---------- stats ----------
S = {"n_records": N, "unit": "records", "period_binning": K.PERIOD_DEFINITION}
S["variety"] = dict(c)
S["q1"] = K.with_shares(K.counts(cat, q1, K.Q1_ORDER), N)
S["q2"] = K.with_shares(K.counts(cat, q2, K.Q2_ORDER), N)
S["q3"] = K.with_shares(K.counts(cat, q3, K.Q3_ORDER), N)
for k in ("variety", "q1", "q2", "q3"):
    assert sum((v["count"] if isinstance(v, dict) else v) for v in S[k].values()) == N, k
S["names_msa"] = K.share_ci(sum(1 for m in cat if K.names_msa(m)), N)
S["names_msa"]["yes"] = S["q1"]["yes"]["count"]; S["names_msa"]["partly"] = S["q1"]["partly"]["count"]; S["names_msa"]["no"] = S["q1"]["no"]["count"]
S["names_msa_yes_only"] = K.share_ci(S["q1"]["yes"]["count"], N)
S["names_msa_old_rule"] = K.share_ci(sum(1 for m in cat if K.names_msa_old(m)), N)
S["names_msa_new_vs_old"] = {f"new {a} | old {b}": sum(1 for m in cat if K.names_msa(m) == (a == "named") and K.names_msa_old(m) == (b == "named"))
                             for a in ("named", "not named") for b in ("named", "not named")}
assert sum(S["names_msa_new_vs_old"].values()) == N
S["names_msa_changed"] = {"named under the new rule only": sorted(m["ref"] for m in cat if K.names_msa(m) and not K.names_msa_old(m)),
                          "named under the old rule only": sorted(m["ref"] for m in cat if not K.names_msa(m) and K.names_msa_old(m))}
def split_q1(recs):
    k = Counter(q1(m) for m in recs); n = len(recs)
    d = K.share_ci(k["yes"] + k["partly"], n); d.update({"yes": k["yes"], "partly": k["partly"], "no": k["no"]}); return d
S["names_msa_by_role"] = {r: split_q1([m for m in cat if r in roles(m)]) for r in ROLES}
S["names_msa_by_role_old_rule"] = K.by_role(cat, K.names_msa_old, ROLES)
S["names_msa_by_period"] = {p: split_q1([m for m in cat if K.period_of(m) == p]) for p in K.PERIODS}
S["names_msa_by_period_old_rule"] = K.trend(cat, K.names_msa_old)
S["names_msa_by_tier"] = {t: split_q1([m for m in cat if m["msa_tier"] == t]) for t in K.counts(cat, lambda m: m["msa_tier"], K.TIER_ORDER)}
# separation
S["separation"] = {"definition": "q3: can users distinguish varieties in the record (for a multilingual resource, in its Arabic section)", "q3": S["q3"],
                   "q3_yes": K.share_ci(S["q3"]["yes"]["count"], N),
                   "other_varieties_present": K.share_ci(sum(1 for m in cat if q2(m) in ("yes, stated", "yes, evident")), N)}
n_other = S["separation"]["other_varieties_present"]["count"]
S["separation"]["q3_yes_among_other_varieties_present"] = K.share_ci(
    sum(1 for m in cat if q2(m) in ("yes, stated", "yes, evident") and q3(m) == "yes"), n_other)
S["separation_old_rule"] = K.share_ci(c["MSA+V"], N)
S["q2_by_q3"] = {a: {b: sum(1 for m in cat if q2(m) == a and q3(m) == b) for b in K.counts(cat, q3, K.Q3_ORDER)} for a in K.counts(cat, q2, K.Q2_ORDER)}
S["q1_by_q2"] = {a: {b: sum(1 for m in cat if q1(m) == a and q2(m) == b) for b in K.counts(cat, q2, K.Q2_ORDER)} for a in K.counts(cat, q1, K.Q1_ORDER)}
S["q1_by_q3"] = {a: {b: sum(1 for m in cat if q1(m) == a and q3(m) == b) for b in K.counts(cat, q3, K.Q3_ORDER)} for a in K.counts(cat, q1, K.Q1_ORDER)}
assert sum(v for d in S["q2_by_q3"].values() for v in d.values()) == N
S["q3_by_role"] = {r: K.counts([m for m in cat if r in roles(m)], q3, K.Q3_ORDER) for r in ROLES}
S["q2_by_role"] = {r: K.counts([m for m in cat if r in roles(m)], q2, K.Q2_ORDER) for r in ROLES}
# tiers
S["tiers"] = K.with_shares(K.counts(cat, lambda m: m["msa_tier"], K.TIER_ORDER), N)
assert sum(v["count"] for v in S["tiers"].values()) == N
S["tiers_by_role"] = {r: K.counts([m for m in cat if r in roles(m)], lambda m: m["msa_tier"], K.TIER_ORDER) for r in ROLES}
S["tier_by_variety"] = {t: dict(Counter(V(m) for m in cat if m["msa_tier"] == t)) for t in S["tiers"]}
S["multilingual_records"] = K.share_ci(sum(1 for m in cat if K.is_multilingual(m)), N)
S["trends"] = {
    "names_msa_share": K.trend(cat, K.names_msa),
    "names_msa_yes_only_share": K.trend(cat, lambda m: q1(m) == "yes"),
    "names_msa_share_old_rule": K.trend(cat, K.names_msa_old),
    "other_varieties_present_share": K.trend(cat, lambda m: q2(m) in ("yes, stated", "yes, evident")),
    "distinguishable_share_q3_yes": K.trend(cat, lambda m: q3(m) == "yes"),
    "verified_or_inferred_tier_share": K.trend(cat, lambda m: m["msa_tier"] in ("Verified", "Inferred")),
    "uncertain_tier_share": K.trend(cat, lambda m: m["msa_tier"] == "Uncertain"),
    "multilingual_share": K.trend(cat, K.is_multilingual),
}
S["period_counts"] = {p: sum(1 for m in cat if K.period_of(m) == p) for p in K.PERIODS}
assert sum(S["period_counts"].values()) == N
# Release-level separation (D25): among multilingual records, whether the whole release keeps MSA and dialects in separate named parts
ML = [m for m in cat if str(m["variety"]).startswith("ML")]
S["release_separation"] = {"n_multilingual": len(ML), "counts": dict(Counter(m["var3"].get("release_separation", "missing") for m in ML)),
                           "refs": {k: sorted(m["ref"] for m in ML if m["var3"].get("release_separation") == k) for k in sorted(set(m["var3"].get("release_separation", "missing") for m in ML))}}
json.dump(S, open("outputs/rq3_stats.json", "w"), indent=1)

# ---------- figure ----------
fig = plt.figure(figsize=(7.4, 2.8))
gs = fig.add_gridspec(1, 3, width_ratios=[1.45, 1, 1.05], wspace=0.5)
DARK = "#184f95"
# (a) variety documentation: q1 (yes + partly), q2 (other varieties present), q3 (distinguishable)
a = fig.add_subplot(gs[0])
ny, npart = S["q1"]["yes"]["count"], S["q1"]["partly"]["count"]
steps = [("Included records", [(N, BLUE_L)]),
         ("Source identifies MSA in the\nreleased data (yes + partly)", [(ny, BLUE), (npart, BLUE_L)]),
         ("Other varieties present\n(stated or evident)", [(n_other, BLUE)]),
         ("Varieties can be told apart\nin the record", [(S["q3"]["yes"]["count"], DARK)])]
for i, (lab, parts) in enumerate(steps):
    y = len(steps) - 1 - i; left = 0
    for v, col in parts:
        a.barh(y, v, left=left, color=col, height=0.6, edgecolor="white", linewidth=0.6); left += v
    txt = f"{left}" if i == 0 else f"{left} ({100 * left / N:.1f}%)" + (f"\n{ny} yes, {npart} partly" if i == 1 else "")
    a.text(left + 0.015 * N, y, txt, va="center", fontsize=6.4, color=INK)
    a.text(-0.02 * N, y, lab, ha="right", va="center", fontsize=6.6, color=INK)
a.set_xlim(0, N * 1.36); a.set_yticks([]); a.set_xlabel("Records")
a.spines[["top", "right", "left"]].set_visible(False)
a.set_title("(a) Variety documentation", loc="left", fontsize=8, color=INK, x=-0.62)
# (b) share identifying MSA by lifecycle role
def bars(axis, keys, data, labels):
    xs = range(len(keys)); top = 0
    for x, k in zip(xs, keys):
        d = data[k]; n = d["n"]
        if not n: continue
        vy, vp = 100 * d["yes"] / n, 100 * d["partly"] / n
        axis.bar(x, vy, color=BLUE, width=0.6); axis.bar(x, vp, bottom=vy, color=BLUE_L, width=0.6)
        lo, hi = 100 * d["ci95_low"], 100 * d["ci95_high"]
        axis.plot([x, x], [lo, hi], color=INK2, lw=0.8)
        axis.text(x, hi + 1.5, f"{vy + vp:.0f}%\n({d['count']}/{n})", ha="center", fontsize=5.9, color=INK)
        top = max(top, hi)
    axis.set_xticks(list(xs)); axis.set_xticklabels(labels)
    axis.set_xlim(-0.8, len(keys) - 0.2); axis.set_ylim(0, min(118, top + 16))
    axis.spines[["top", "right"]].set_visible(False); axis.grid(axis="y", color=GRID, lw=0.6); axis.set_axisbelow(True)
b = fig.add_subplot(gs[1])
bars(b, ROLES, S["names_msa_by_role"], ROLES)
b.tick_params(axis="x", labelsize=7); b.set_ylabel("Records identifying MSA (%)")
b.set_title("(b) By lifecycle role", loc="left", fontsize=8, color=INK)
b.legend(handles=[Patch(color=BLUE, label="yes"), Patch(color=BLUE_L, label="partly")], frameon=False, fontsize=5.8,
         loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, handlelength=1.2)
# (c) by period (single binning, 95% Wilson intervals)
cc = fig.add_subplot(gs[2])
bars(cc, K.PERIODS, S["names_msa_by_period"], [p.replace("2020-2023", "2020\nto 2023").replace("2026", "2026†") for p in K.PERIODS])
cc.tick_params(axis="x", labelsize=6.0)
cc.set_title("(c) By period", loc="left", fontsize=8, color=INK)
fig.savefig("outputs/fig/rq3_variety.pdf", bbox_inches="tight"); fig.savefig("outputs/fig/rq3_variety.png", dpi=170, bbox_inches="tight")

def _f(d): return f"{d['count']}/{d['n']}" + (f" = {100*d['share']:.1f}% [{100*d['ci95_low']:.1f}, {100*d['ci95_high']:.1f}]" if d["n"] else "")
print("ok", dict(c))
print("q1", {k: v["count"] for k, v in S["q1"].items()}, "| names MSA (yes + partly)", _f(S["names_msa"]), "| old rule", _f(S["names_msa_old_rule"]))
print("new vs old", S["names_msa_new_vs_old"])
print("q2", {k: v["count"] for k, v in S["q2"].items()}); print("q3", {k: v["count"] for k, v in S["q3"].items()})
print("q2 x q3", S["q2_by_q3"])
print("separation old rule (MSA+V)", _f(S["separation_old_rule"]), "| q3 yes", _f(S["separation"]["q3_yes"]))
print("tiers", {k: v["count"] for k, v in S["tiers"].items()})
for r in ROLES: print("names MSA", r, _f(S["names_msa_by_role"][r]), {k: S["names_msa_by_role"][r][k] for k in ("yes", "partly", "no")}, "| old", _f(S["names_msa_by_role_old_rule"][r]))
for p in K.PERIODS: print("names MSA", p, _f(S["names_msa_by_period"][p]), {k: S["names_msa_by_period"][p][k] for k in ("yes", "partly", "no")}, "| old", _f(S["names_msa_by_period_old_rule"][p]))
