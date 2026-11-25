"""Shared definitions for the analysis scripts (rq1 to rq5, reftables, completeness,
sensitivity, catalogue, appendix_sup). Everything here is data-driven: no value is
tied to a record count.

DEFINITIONS (fixed by the authors' decisions on review notes 6, 7, 8, 13, 15, 17)

Counting unit (note 15)
    The unit is the RECORD (one catalogue row), not the paper.

Roles (spec item 8)
    A record's role string is split on '/'; every component found in the data is
    accepted. The canonical order is PT, IT, TS, EB; any other component present in
    the data is appended in alphabetical order. A multi-role record is counted under
    each of its roles.

Period binning (note 17)
    ONE binning for every time trend: '2020-2023', '2024', '2025', '2026'.
    A year outside 2020 to 2026 raises an error instead of being binned silently.
    Every trend share is reported as count, n, share and a 95% Wilson score interval.

Inter-annotator agreement (note 13b)
    The IAA set holds only records that report agreement BETWEEN annotators. Records
    listed in IAA_NOT_BETWEEN_ANNOTATORS are removed from the IAA set read from
    qc_sup.json and reported separately as 'other reliability statistic'. They still
    count as naming a quality-control practice ('any QC').
    Eligible denominator for the IAA share: annot in ('Man', 'Semi').

Size indicator (note 6)
    met when size_rec.reported == 'yes' AND size_rec.arabic_figure_stated is not False.

Access (note 7)
    location identified : acc3.location_identified == 'yes'
    funnel stage 'location' (new rule): location_identified == 'yes'
                                        AND observed_availability == 'data files present'
    old rule            : ref in REPO or PROJ of access_sup.json
    standard licence    : ref in LIC_STD or LIC_REPO of access_sup.json   (unchanged)
    split information   : split_kind != 'none'                            (unchanged)
    version identifier  : ref in VER_NUM or VER_YEAR of access_sup.json   (unchanged)

Variety (note 8)
    names MSA (new)     : var3.q1 in ('yes', 'partly')
    names MSA (old rule): variety code in ('MSA', 'MSA+V', 'MSA+L')
    separation (new)    : var3.q3 ('yes' | 'no' | 'not determined' | 'not applicable')
    separation (old)    : variety code == 'MSA+V'

Completeness indicators (note 13a)
    Nine indicators. 'Annotation method reported' is NOT APPLICABLE to records with
    annot == 'None' (unannotated corpora). Score = indicators met out of those
    applicable to the record.
"""
import math

# ------------------------------------------------------------------ roles
ROLE_BASE = ["PT", "IT", "TS", "EB"]
ROLE_NAME = {"PT": "Pre-training", "IT": "Instruction tuning", "TS": "Task-specific", "EB": "Evaluation benchmark"}
# legacy listing order of the role strings (catalogue and appendix tables)
_LEGACY_ROLE_ORDER = {"PT": 0, "PT/TS": 1, "PT/IT": 2, "IT": 3, "IT/EB": 4, "TS": 5, "TS/EB": 6, "EB": 7}


def roles(m):
    """Role components of a record; accepts any role string."""
    return [r.strip() for r in str(m["role"]).split("/") if r.strip()]


def role_list(cat):
    """Canonical roles first (always all four, so empty roles show as 0), then any
    other role component present in the data, alphabetically."""
    present = {r for m in cat for r in roles(m)}
    return ROLE_BASE + sorted(present - set(ROLE_BASE))


def role_name(r):
    return ROLE_NAME.get(r, r)


def role_sort_key(role_string):
    """Sort key for a full role string: by first role (canonical order), single-role
    records before multi-role ones, then the legacy order where it is defined, then
    the string itself. Reproduces the previous fixed order for the eight role strings
    it listed and accepts any other string."""
    parts = [r.strip() for r in str(role_string).split("/") if r.strip()]
    first = parts[0] if parts else ""
    fi = ROLE_BASE.index(first) if first in ROLE_BASE else len(ROLE_BASE)
    norm = "/".join(parts)
    return (fi, first, 0 if len(parts) <= 1 else 1, _LEGACY_ROLE_ORDER.get(norm, 10 ** 6), norm)


# ------------------------------------------------------------------ periods
PERIODS = ["2020-2023", "2024", "2025", "2026"]
PERIOD_DEFINITION = "2020-2023 | 2024 | 2025 | 2026 (one binning for every trend)"


def period(year):
    y = int(year)
    if y < 2020 or y > 2026:
        raise ValueError(f"year {y} is outside the period binning 2020 to 2026")
    return "2020-2023" if y <= 2023 else str(y)


def period_of(m):
    return period(m["year"])


# ------------------------------------------------------------------ intervals
Z95 = 1.959963984540054


def wilson(k, n, z=Z95):
    """95% Wilson score interval for k successes out of n; (None, None) when n == 0."""
    if n == 0:
        return (None, None)
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def share_ci(k, n):
    """count, n, share and the 95% Wilson interval (all as fractions of 1)."""
    lo, hi = wilson(k, n)
    return {"count": int(k), "n": int(n), "share": (k / n if n else None), "ci95_low": lo, "ci95_high": hi}


def trend(recs, pred):
    """Share of records satisfying pred in each period bin, with Wilson intervals.
    Every bin is reported, including 2026 and empty bins."""
    out = {}
    for p in PERIODS:
        g = [m for m in recs if period_of(m) == p]
        out[p] = share_ci(sum(1 for m in g if pred(m)), len(g))
    return out


def by_role(recs, pred, role_order):
    """Share of records satisfying pred within each role (multi-role counted per role)."""
    out = {}
    for r in role_order:
        g = [m for m in recs if r in roles(m)]
        out[r] = share_ci(sum(1 for m in g if pred(m)), len(g))
    return out


def counts(recs, key, order=()):
    """Counts of key(record) in a stable order: the given order first, then any other
    value present. Values in `order` that do not occur are reported as 0."""
    from collections import Counter
    c = Counter(key(m) for m in recs)
    keys = list(order) + sorted(k for k in c if k not in order)
    return {k: c.get(k, 0) for k in keys}


def with_shares(cnt, n):
    return {k: {"count": v, "share": (v / n if n else None)} for k, v in cnt.items()}


# ------------------------------------------------------------------ quality control
# Records whose reported statistic is NOT agreement between annotators. They are taken
# out of the IAA set in the script logic (qc_sup.json is not edited) and reported as
# 'other reliability statistic'.
#   ref 52, CASAD: Cronbach's alpha 0.804 is an internal-consistency statistic, not
#   agreement between annotators (review note 13).
IAA_NOT_BETWEEN_ANNOTATORS = {52: ("CASAD", "Cronbach's alpha 0.804 (internal consistency, not agreement between annotators)")}
IAA_ELIGIBLE_ANNOT = ("Man", "Semi")
QC_PRACTICES = ["HUM", "IAA", "FILT", "AUTO", "GUID"]


def qc_sets(qc_raw, cat):
    """Returns the QC sets restricted to the catalogue, with
    IAA       = agreement between annotators only (exclusion list applied),
    IAA_RAW   = the IAA list exactly as stored in qc_sup.json (old rule),
    OTHER_REL = records moved out of IAA by the exclusion list,
    ANY       = HUM | IAA | OTHER_REL | FILT | AUTO | GUID (equals the old union)."""
    refs = {m["ref"] for m in cat}
    name = {m["ref"]: m["name"] for m in cat}
    q = {k: set(v) & refs for k, v in qc_raw.items()}
    for ref, (expected, _) in IAA_NOT_BETWEEN_ANNOTATORS.items():
        if ref in refs and expected.lower() not in name[ref].lower():
            raise ValueError(f"IAA exclusion list: ref {ref} is '{name[ref]}', expected '{expected}'")
    other = {r for r in IAA_NOT_BETWEEN_ANNOTATORS if r in q.get("IAA", set())}
    q["IAA_RAW"] = set(q.get("IAA", set()))
    q["IAA"] = q["IAA_RAW"] - other
    q["OTHER_REL"] = other
    q["ANY"] = q["HUM"] | q["IAA"] | q["OTHER_REL"] | q["FILT"] | q["AUTO"] | q["GUID"]
    assert q["ANY"] == q["HUM"] | q["IAA_RAW"] | q["FILT"] | q["AUTO"] | q["GUID"]
    return q


def iaa_eligible(m):
    return m["annot"] in IAA_ELIGIBLE_ANNOT


# ------------------------------------------------------------------ size
def size_reported_new(m):
    s = m["size_rec"]
    return s["reported"] == "yes" and s["arabic_figure_stated"] is not False


def size_reported_only(m):
    return m["size_rec"]["reported"] == "yes"


def size_printed_total(m):
    return m["size_rec"]["printed_total"] is True


# ------------------------------------------------------------------ access
LOC_ID_ORDER = ["yes", "no", "not established"]
ACC_COND_ORDER = ["open", "gated (automatic)", "registration or form", "on request", "restricted licence only", "not stated"]
OBS_AVAIL_ORDER = ["data files present", "location reachable, no data files", "location unreachable", "not observed"]


def loc_identified(m):
    return m["acc3"]["location_identified"] == "yes"


def loc_files_present(m):
    return loc_identified(m) and m["acc3"]["observed_availability"] == "data files present"


def access_sets(A_raw, cat):
    refs = {m["ref"] for m in cat}
    A = {k: set(v) & refs for k, v in A_raw.items()}
    A["LOC_OLD"] = A["REPO"] | A["PROJ"]
    A["LIC"] = A["LIC_STD"] | A["LIC_REPO"]
    A["VER"] = A["VER_NUM"] | A["VER_YEAR"]
    A["SPLIT"] = {m["ref"] for m in cat if m["split_kind"] != "none"}
    A["LOC_ID"] = {m["ref"] for m in cat if loc_identified(m)}
    A["LOC_FILES"] = {m["ref"] for m in cat if loc_files_present(m)}
    return A


FUNNEL_DEFS = [("new_rule", "LOC_FILES", "location identified AND data files present"),
               ("location_identified_only", "LOC_ID", "location identified (acc3.location_identified == 'yes')"),
               ("old_rule", "LOC_OLD", "old rule: access code Repo or Proj (access_sup REPO | PROJ)")]


def funnel(A, n, loc_key):
    """Reuse-readiness funnel: location, then standard licence, then split information,
    then version identifier. Only the 'location' stage differs between the three
    definitions."""
    s1 = A[loc_key]; s2 = s1 & A["LIC"]; s3 = s2 & A["SPLIT"]; s4 = s3 & A["VER"]
    stages = [("all records", None), ("location", s1), ("and standard licence", s2),
              ("and split information", s3), ("and version identifier", s4)]
    return {lab: ({"count": n, "share": 1.0} if s is None else {"count": len(s), "share": (len(s) / n if n else None)})
            for lab, s in stages}, s4


# ------------------------------------------------------------------ variety
Q1_ORDER = ["yes", "partly", "no"]
Q2_ORDER = ["yes, stated", "yes, evident", "no, stated", "not stated"]
Q3_ORDER = ["yes", "no", "not determined", "not applicable"]
NAMED_OLD = ("MSA", "MSA+V", "MSA+L")
TIER_ORDER = ["Verified", "Inferred", "Mixed", "Verified-Classical", "Uncertain"]


def names_msa(m):
    return m["var3"]["q1"] in ("yes", "partly")


def names_msa_old(m):
    return m["variety"] in NAMED_OLD


def variety_class(m):
    return "ML" if m["variety"].startswith("ML") else m["variety"]


def is_multilingual(m):
    """Multilingual record = variety code 'ML' (one language of a multilingual set).
    Bilingual or trilingual sets ('Ar+L', 'MSA+L', 'CAL+L') are not multilingual."""
    return m["variety"].startswith("ML")


# ------------------------------------------------------------------ completeness
def indicators(by, P, qc, A):
    """The nine reporting indicators. Returns a list of
    (name, RQ, met(ref) -> bool, applicable(ref) -> bool, definition text).
    by: ref -> record; P: sup_percode; qc: qc_sets(); A: access_sets()."""
    yes = lambda r: True
    return [
        ("Size reported", "RQ1",
         lambda r: size_reported_new(by[r]), yes,
         "size_rec.reported == 'yes' AND size_rec.arabic_figure_stated is not False"),
        ("Construction reported", "RQ2",
         lambda r: by[r]["constr"] != "NR", yes,
         "constr != 'NR'"),
        ("Annotation method reported", "RQ2",
         lambda r: by[r]["annot"] not in ("NR", "None"), lambda r: by[r]["annot"] != "None",
         "annot != 'NR'; NOT APPLICABLE when annot == 'None' (unannotated corpus)"),
        ("QC practice named", "RQ2",
         lambda r: r in qc["ANY"], yes,
         "ref in HUM | IAA | other reliability statistic | FILT | AUTO | GUID"),
        ("MSA named explicitly", "RQ3",
         lambda r: names_msa(by[r]), yes,
         "var3.q1 in ('yes', 'partly')"),
        ("Source named", "RQ4",
         lambda r: P[str(r)]["spec"] == "Named source", yes,
         "sup_percode spec == 'Named source'"),
        ("Data location given", "RQ5",
         lambda r: loc_identified(by[r]), yes,
         "acc3.location_identified == 'yes'"),
        ("Standard licence", "RQ5",
         lambda r: r in A["LIC"], yes,
         "ref in LIC_STD | LIC_REPO"),
        ("Split information given", "RQ5",
         lambda r: by[r]["split_kind"] != "none", yes,
         "split_kind != 'none'"),
    ]


def indicators_old(by, P, qc, A):
    """The nine indicators under the previous rule (all applicable to every record)."""
    yes = lambda r: True
    anyq_old = qc["HUM"] | qc["IAA_RAW"] | qc["FILT"] | qc["AUTO"] | qc["GUID"]
    return [
        ("Size reported", "RQ1", lambda r: P[str(r)]["size"] == "Quantity reported", yes,
         "sup_percode size == 'Quantity reported'"),
        ("Construction reported", "RQ2", lambda r: by[r]["constr"] != "NR", yes, "constr != 'NR'"),
        ("Annotation method reported", "RQ2", lambda r: by[r]["annot"] != "NR", yes,
         "annot != 'NR' (records coded 'None' receive the point)"),
        ("QC practice named", "RQ2", lambda r: r in anyq_old, yes, "ref in HUM | IAA | FILT | AUTO | GUID"),
        ("MSA named explicitly", "RQ3", lambda r: names_msa_old(by[r]), yes,
         "variety code in ('MSA', 'MSA+V', 'MSA+L')"),
        ("Source named", "RQ4", lambda r: P[str(r)]["spec"] == "Named source", yes,
         "sup_percode spec == 'Named source'"),
        ("Data location given", "RQ5", lambda r: r in A["LOC_OLD"], yes, "ref in REPO | PROJ"),
        ("Standard licence", "RQ5", lambda r: r in A["LIC"], yes, "ref in LIC_STD | LIC_REPO"),
        ("Split information given", "RQ5", lambda r: by[r]["split_kind"] != "none", yes, "split_kind != 'none'"),
    ]


def score(ind, r):
    """(met, applicable) for record r."""
    app = [(f, a) for _, _, f, a, _ in ind if a(r)]
    return sum(1 for f, _ in app if f(r)), len(app)


def pct(k, n, d=1):
    return round(100 * k / n, d) if n else None
