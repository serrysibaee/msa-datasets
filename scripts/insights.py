"""Record-level cross-tabulations for the Connected insights section
(review v3, issue 6: test the 'two gaps at once' claim on the same records).
Reads data/catalogue.json and provenance/reuse_edges.json; writes outputs/insights_stats.json."""
import json, collections
D = "."
M = json.load(open(D + "/data/catalogue.json")); by = {m["ref"]: m for m in M}
E = json.load(open(D + "/provenance/reuse_edges.json"))
def period(y): y = int(y); return "2020-2023" if y <= 2023 else str(y)
def grp(m):
    c = m["msa_evidence_code"]
    return "authors" if ("statement" in c or "counts" in c) else ("rule" if "rule" in c else "sample")
tr_refs = {e["ref"] for e in E if e["mode"] == "T"}
reuse_refs = {e["ref"] for e in E}
S = {"n": len(M), "unit": "records"}
# (a) evidence group x period
S["evidence_by_period"] = {p: dict(collections.Counter(grp(m) for m in M if period(m["year"]) == p)) for p in ("2020-2023", "2024", "2025", "2026")}
# (b) the same records: recent (2024+) AND sample-only AND translated upstream
recent = [m for m in M if int(m["year"]) >= 2024]
S["recent_n"] = len(recent)
S["recent_sample_only"] = sum(1 for m in recent if grp(m) == "sample")
S["recent_translated"] = sum(1 for m in recent if m["ref"] in tr_refs)
S["recent_sample_only_and_translated"] = sum(1 for m in recent if grp(m) == "sample" and m["ref"] in tr_refs)
S["recent_sample_only_and_translated_names"] = sorted(m["name"] for m in recent if grp(m) == "sample" and m["ref"] in tr_refs)
S["recent_multilingual"] = sum(1 for m in recent if m["variety"].startswith("ML"))
S["recent_multilingual_and_sample_only"] = sum(1 for m in recent if m["variety"].startswith("ML") and grp(m) == "sample")
S["all_translated"] = len(tr_refs)
S["translated_by_evidence"] = dict(collections.Counter(grp(by[r]) for r in tr_refs))
S["translated_by_period"] = dict(collections.Counter(period(by[r]["year"]) for r in tr_refs))
# (c) translated records: does the source identify MSA?
S["translated_q1"] = dict(collections.Counter(by[r]["var3"]["q1"] for r in tr_refs))
# (d) version stated on translation links, among translated records
S["translated_records_with_version_on_any_link"] = len({e["ref"] for e in E if e["mode"] == "T" and e.get("version_stated") in (True, "yes")})
# (e) evidence group x role (multi-counted)
S["evidence_by_role"] = {r: dict(collections.Counter(grp(m) for m in M if r in m["role"])) for r in ("PT", "IT", "TS", "EB")}
json.dump(S, open(D + "/outputs/insights_stats.json", "w"), ensure_ascii=False, indent=1)
for k, v in S.items(): print(k, v)
