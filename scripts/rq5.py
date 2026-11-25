"""RQ5: retrievability, licensing, versions, splits + future-directions wheel.
Run from the repository root:  python3 scripts/rq5.py
Writes rq5_stats.json (new), fig/rq5_readiness.(pdf|png), fig/rq5_wheel.(pdf|png).
The counting unit is the RECORD (note 15). Nothing is tied to a record count.

DEFINITIONS (note 7: three separate fields, recorded in acc3)
location identified   : acc3.location_identified  ('yes' | 'no' | 'not established')
access conditions     : acc3.access_conditions    (open, gated (automatic), registration or
                        form, on request, restricted licence only, not stated)
observed availability : acc3.observed_availability ('data files present' | 'location
                        reachable, no data files' | 'location unreachable' | 'not observed')
The three fields are reported separately (counts and shares over all records).
Indicator 'data location given' = location_identified == 'yes'.
Reuse-readiness funnel, stage 'location':
    new rule                 : location_identified == 'yes' AND observed_availability ==
                               'data files present'
    location identified only : location_identified == 'yes'
    old rule                 : legacy access code Repo or Proj (access_sup REPO | PROJ)
  The later stages are the same in all three: standard licence (LIC_STD | LIC_REPO), split
  information (split_kind != 'none'), version identifier (VER_NUM | VER_YEAR).
Persistent identifiers : a record has one when acc3.pid_host is not empty; counted by
                         host over ALL hosts in acc3.pid_host (a record with identifiers
                         at two hosts counts once under each host and once in the total).
                         Old rule (kept): the word 'zenodo' in the workbook availability
                         or link cells.
Legacy access-code table : counts of the legacy codes (access, lic) are kept.
Trends (note 17)       : one binning 2020-2023, 2024, 2025, 2026 with 95% Wilson intervals.
"""
import json, os, math, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle

os.makedirs("outputs/fig", exist_ok=True)
cat = json.load(open("data/catalogue.json")); byref = {m["ref"]: m for m in cat}
A = K.access_sets(json.load(open("data/access_sup.json")), cat)
N = len(cat)
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
SL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6, "pdf.fonttype": 42})
loc_old = A["LOC_OLD"]; loc = A["LOC_ID"]; locf = A["LOC_FILES"]
lic = A["LIC"]; ver = A["VER"]; spl = A["SPLIT"]
roles = K.roles
RO = K.role_list(cat)
acc = lambda m: m["acc3"]

# ---------- stats ----------
S = {"n_records": N, "unit": "records", "period_binning": K.PERIOD_DEFINITION}
# three fields, reported separately
S["location_identified"] = K.with_shares(K.counts(cat, lambda m: acc(m)["location_identified"], K.LOC_ID_ORDER), N)
S["access_conditions"] = K.with_shares(K.counts(cat, lambda m: acc(m)["access_conditions"], K.ACC_COND_ORDER), N)
S["observed_availability"] = K.with_shares(K.counts(cat, lambda m: acc(m)["observed_availability"], K.OBS_AVAIL_ORDER), N)
for k in ("location_identified", "access_conditions", "observed_availability"):
    assert sum(v["count"] for v in S[k].values()) == N, k
S["location_by_observed"] = {a: {b: sum(1 for m in cat if acc(m)["location_identified"] == a and acc(m)["observed_availability"] == b)
                                 for b in S["observed_availability"]} for a in S["location_identified"]}
S["location_by_conditions"] = {a: {b: sum(1 for m in cat if acc(m)["location_identified"] == a and acc(m)["access_conditions"] == b)
                                   for b in S["access_conditions"]} for a in S["location_identified"]}
S["conditions_by_observed"] = {a: {b: sum(1 for m in cat if acc(m)["access_conditions"] == a and acc(m)["observed_availability"] == b)
                                   for b in S["observed_availability"]} for a in S["access_conditions"]}
S["observed_dates"] = dict(Counter(acc(m).get("observed_date", "") for m in cat))
S["data_location_given"] = K.share_ci(len(loc), N)                 # indicator, new rule
S["data_location_given_old_rule"] = K.share_ci(len(loc_old), N)
S["location_identified_and_files_present"] = K.share_ci(len(locf), N)
S["files_present_any_location_status"] = K.share_ci(sum(1 for m in cat if acc(m)["observed_availability"] == "data files present"), N)
S["location_new_vs_old"] = {"identified, old rule located": len(loc & loc_old), "identified, old rule not located": len(loc - loc_old),
                            "not identified, old rule located": len(loc_old - loc), "not identified, old rule not located": N - len(loc | loc_old)}
assert sum(S["location_new_vs_old"].values()) == N
S["location_changed_refs"] = {"identified, old rule not located": sorted(loc - loc_old), "not identified, old rule located": sorted(loc_old - loc)}
# legacy access-code table, licence, version, split
ACC_L = ["Repo", "Proj", "Restr", "Paper", "Claim", "NR"]; LIC_L = ["Std", "Std*", "Vague", "NR"]
S["legacy_access_code"] = K.with_shares(K.counts(cat, lambda m: m["access"], ACC_L), N)
S["legacy_access_by_location_identified"] = {a: {b: sum(1 for m in cat if m["access"] == a and acc(m)["location_identified"] == b)
                                                 for b in S["location_identified"]} for a in S["legacy_access_code"]}
S["licence_class"] = K.with_shares(K.counts(cat, lambda m: m["lic"], LIC_L), N)
assert sum(v["count"] for v in S["legacy_access_code"].values()) == N and sum(v["count"] for v in S["licence_class"].values()) == N
for code, key in (("Repo", "REPO"), ("Proj", "PROJ"), ("Restr", "RESTR"), ("Paper", "PAPER"), ("Claim", "CLAIM"), ("NR", "ACC_NR")):
    assert S["legacy_access_code"][code]["count"] == len(A[key]), ("access code and access_sup.json disagree", code)
for code, key in (("Std", "LIC_STD"), ("Std*", "LIC_REPO"), ("Vague", "LIC_VAGUE"), ("NR", "LIC_NR")):
    assert S["licence_class"][code]["count"] == len(A[key]), ("licence code and access_sup.json disagree", code)
S["standard_licence"] = K.share_ci(len(lic), N)
S["standard_licence_stated_in_paper"] = K.share_ci(len(A["LIC_STD"]), N)
S["licence_stated_where"] = K.counts(cat, lambda m: acc(m).get("licence_stated_where", ""))
ver_upd_only = A["VER_UPD"] - A["VER_NUM"] - A["VER_YEAR"]
nover = set(byref) - A["VER_NUM"] - A["VER_YEAR"] - A["VER_UPD"]
S["version_class"] = K.with_shares({"Version number": len(A["VER_NUM"] - A["VER_YEAR"]) + len(A["VER_NUM"] & A["VER_YEAR"]),
                                    "Edition year or dated release": len(A["VER_YEAR"] - A["VER_NUM"]),
                                    "Continuously updated, no identifier": len(ver_upd_only),
                                    "No version information": len(nover)}, N)
assert sum(v["count"] for v in S["version_class"].values()) == N
S["version_identifier"] = K.share_ci(len(ver), N)
S["split_kind"] = K.with_shares(K.counts(cat, lambda m: m["split_kind"], ["multi", "single", "cv", "none"]), N)
assert sum(v["count"] for v in S["split_kind"].values()) == N
S["split_information"] = K.share_ci(len(spl), N)
# persistent identifiers by host (all hosts)
pidrec = [m for m in cat if acc(m).get("pid_host")]
hosts = Counter(h for m in pidrec for h in acc(m)["pid_host"])
S["persistent_identifiers"] = {
    "records_with_identifier": K.share_ci(len(pidrec), N),
    "by_host": dict(sorted(hosts.items(), key=lambda kv: (-kv[1], kv[0]))),
    "host_record_pairs": sum(hosts.values()),
    "records_with_two_or_more_hosts": sorted(m["ref"] for m in pidrec if len(set(acc(m)["pid_host"])) > 1),
    "records": [{"ref": m["ref"], "name": m["name"], "hosts": acc(m)["pid_host"], "identifier": acc(m)["persistent_identifier"]} for m in pidrec],
    "identifier_text_without_host": sorted(m["ref"] for m in cat if acc(m).get("persistent_identifier") and not acc(m).get("pid_host")),
}
av = [(str(m.get("xl", {}).get("Availability", "")) + " " + str(m.get("xl", {}).get("new link", "")) + " " + str(m.get("xl", {}).get("link", ""))).lower() for m in cat]
S["persistent_identifiers"]["zenodo_old_rule"] = sum("zenodo" in a for a in av)
# funnel, three definitions side by side
S["funnel"] = {}; S["funnel_final_records"] = {}
for name, key, text in K.FUNNEL_DEFS:
    f, last = K.funnel(A, N, key)
    S["funnel"][name] = {"location_stage_definition": text, "stages": f}
    S["funnel_final_records"][name] = [{"ref": r, "name": byref[r]["name"]} for r in sorted(last)]
S["funnel_old_rule"] = S["funnel"]["old_rule"]
# by role
def role_block(pred_sets):
    return {r: {k: K.share_ci(sum(1 for m in cat if r in roles(m) and m["ref"] in s), sum(1 for m in cat if r in roles(m))) for k, s in pred_sets.items()} for r in RO}
S["by_role"] = role_block({"location_identified": loc, "location_identified_and_files_present": locf, "data_location_old_rule": loc_old,
                           "standard_licence": lic, "standard_licence_stated_in_paper": A["LIC_STD"], "split_information": spl,
                           "version_identifier": ver, "no_licence_found": A["LIC_NR"],
                           "persistent_identifier": {m["ref"] for m in pidrec}})
S["trends"] = {"location_identified_share": K.trend(cat, lambda m: m["ref"] in loc),
               "location_identified_and_files_present_share": K.trend(cat, lambda m: m["ref"] in locf),
               "data_location_share_old_rule": K.trend(cat, lambda m: m["ref"] in loc_old),
               "open_access_conditions_share": K.trend(cat, lambda m: acc(m)["access_conditions"] == "open"),
               "standard_licence_share": K.trend(cat, lambda m: m["ref"] in lic),
               "split_information_share": K.trend(cat, lambda m: m["ref"] in spl),
               "version_identifier_share": K.trend(cat, lambda m: m["ref"] in ver),
               "persistent_identifier_share": K.trend(cat, lambda m: bool(acc(m).get("pid_host")))}
json.dump(S, open("outputs/rq5_stats.json", "w"), indent=1)

# ---------- Figure: reuse readiness (new rule) ----------
fig = plt.figure(figsize=(6.6, 2.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1], wspace=0.55)
a = fig.add_subplot(gs[0])
steps = [("All reviewed records", set(byref)), ("Location identified,\ndata files present", locf),
         ("... and standard licence", locf & lic), ("... and split information", locf & lic & spl),
         ("... and version identifier", locf & lic & spl & ver)]
ramp = ["#cde2fb", "#86b6ef", "#3987e5", "#256abf", "#184f95"]
for i, (lab, s) in enumerate(steps):
    y = len(steps) - 1 - i; v = len(s)
    a.barh(y, max(v, 0.0001), color=ramp[i], height=0.62)
    a.text(v + 0.015 * N, y, f"{v}" + (f" ({100 * v / N:.1f}%)" if i else ""), va="center", fontsize=6.8, color=INK)
    a.text(-0.02 * N, y, lab, ha="right", va="center", fontsize=6.8, color=INK)
a.set_xlim(0, N * 1.3); a.set_yticks([]); a.set_xlabel("Records")
a.spines[["top", "right", "left"]].set_visible(False)
a.set_title("(a) Reuse-readiness funnel", loc="left", fontsize=8, color=INK, x=-0.55)
b = fig.add_subplot(gs[1])
R = defaultdict(Counter)
for m in cat:
    for r in roles(m):
        R[r]["n"] += 1; R[r]["loc"] += m["ref"] in loc; R[r]["lic"] += m["ref"] in lic; R[r]["spl"] += m["ref"] in spl; R[r]["licp"] += m["ref"] in A["LIC_STD"]
ind = [("loc", "Data location identified"), ("spl", "Split information given"), ("lic", "Standard licence (paper or repository)"), ("licp", "Standard licence stated in the paper")]
nR = len(RO); sh = lambda r, key: (100 * R[r][key] / R[r]["n"] if R[r]["n"] else 0)
for k, (key, lab) in enumerate(ind):
    xs = [sh(r, key) for r in RO]
    ys = [nR - 1 - i for i in range(nR)]
    b.plot(xs, ys, "o", color=SL[k], ms=6, label=lab, zorder=3)
for i in range(nR):
    vals = [sh(RO[i], key) for key, _ in ind]
    b.plot([min(vals), max(vals)], [nR - 1 - i, nR - 1 - i], color=GRID, lw=2, zorder=1)
b.set_yticks(range(nR)); b.set_yticklabels([f"{r} (n={R[r]['n']})" for r in RO][::-1], fontsize=7)
b.set_xlim(0, 100); b.set_xlabel("Records in role (%)"); b.grid(axis="x", color=GRID, lw=0.6); b.set_axisbelow(True)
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
for k in ("location_identified", "access_conditions", "observed_availability", "legacy_access_code", "licence_class", "version_class", "split_kind"):
    print(k, {x: f"{v['count']} ({100*v['share']:.1f}%)" for x, v in S[k].items()})
print("location identified x observed availability", S["location_by_observed"])
print("new vs old location", S["location_new_vs_old"])
for name in S["funnel"]:
    print("funnel", name, {lab: f"{v['count']} ({100*v['share']:.1f}%)" for lab, v in S["funnel"][name]["stages"].items()})
print("persistent identifiers:", S["persistent_identifiers"]["records_with_identifier"]["count"], "records;", S["persistent_identifiers"]["by_host"],
      "| old rule (zenodo string):", S["persistent_identifiers"]["zenodo_old_rule"])
