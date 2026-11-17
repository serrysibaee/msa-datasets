"""Regenerates sensitivity_msa.json: headline findings on all 135 records,
on the verified+inferred (VI) subset, and on verified+inferred+mixed (VIM).
Definitions match rq3.tex: location = REPO or PROJ in access_sup; std licence
= LIC_STD or LIC_REPO; preprint-only from channel.json; splits = split_kind
other than 'none'; reasoning flag = reasoning field other than 'none'."""
import json
from collections import Counter

cat = json.load(open("data/catalogue.json"))
qc = {k: set(v) for k, v in json.load(open("data/qc_sup.json")).items()}
acc = {k: set(v) for k, v in json.load(open("data/access_sup.json")).items()}
chan = json.load(open("data/channel.json"))
LOC = acc["REPO"] | acc["PROJ"]
LIC = acc["LIC_STD"] | acc["LIC_REPO"]
QCANY = {m["ref"] for m in cat} - qc["NONE"]
TASKS = ("QA","TC","GP","SL","SEM","MT","SUM")

def roles(m): return m["role"].split("/")
def block(recs):
    n = len(recs); refs = {m["ref"] for m in recs}
    def p(x): return f"{x} ({100*x/n:.1f}%)"
    y25 = [m for m in recs if str(m["year"]) == "2025"]
    gt25 = [m for m in y25 if m["constr"] in ("Tr","Syn","Mix")]
    tc = Counter()
    for m in recs:
        for t in m["task"].split("/"):
            if t in TASKS: tc[t] += 1
    return {
        "n": n,
        "since 2024": p(sum(1 for m in recs if int(m["year"]) >= 2024)),
        "role TS": p(sum(1 for m in recs if "TS" in roles(m))),
        "role EB": p(sum(1 for m in recs if "EB" in roles(m))),
        "role PT": p(sum(1 for m in recs if "PT" in roles(m))),
        "role IT": p(sum(1 for m in recs if "IT" in roles(m))),
        "EB from 2025-26": f"{sum(1 for m in recs if 'EB' in roles(m) and int(m['year'])>=2025)}/{sum(1 for m in recs if 'EB' in roles(m))}",
        "top tasks": tc.most_common(3),
        "preprint-only": p(sum(1 for m in recs if chan.get(str(m["ref"])) == "Preprint only")),
        "native constr": p(sum(1 for m in recs if m["constr"] == "Nat")),
        "gen/transl 2025": f"{len(gt25)}/{len(y25)}",
        "manual annot": p(sum(1 for m in recs if m["annot"] == "Man")),
        "any QC": p(len(refs & QCANY)),
        "IAA": p(len(refs & qc["IAA"])),
        "reasoning flag": p(sum(1 for m in recs if str(m.get("reasoning","none")) != "none")),
        "data location": p(len(refs & LOC)),
        "std licence": p(len(refs & LIC)),
        "splits": p(sum(1 for m in recs if m.get("split_kind","none") != "none")),
    }

out = {
    "all": block(cat),
    "VI": block([m for m in cat if m["msa_tier"] in ("Verified","Inferred")]),
    "VIM": block([m for m in cat if m["msa_tier"] in ("Verified","Inferred","Mixed")]),
}
json.dump(out, open("outputs/sensitivity_msa.json", "w"), indent=1)
print(json.dumps(out, indent=1))
