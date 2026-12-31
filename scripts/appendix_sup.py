"""Generate appendix_sup.tex: (B) per-record documentation codes with the
completeness score, and (C) the reuse links (verified and pending). Run from the repository root:  python3 scripts/appendix_sup.py   (writes outputs/appendix_sup.tex)
The counting unit is the RECORD; captions say 'records'.

DEFINITIONS
Score      : the completeness score of completeness.py, taken from the same functions
             (msa_common.indicators): indicators met / indicators applicable, printed as
             'met/applicable'. 'Annotation method reported' is not applicable to
             unannotated corpora (annot == 'None'), so their score is out of eight.
QC codes   : H human validation, I inter-annotator agreement (agreement between annotators
             only), R other reliability statistic (records removed from the IAA set by the
             exclusion list in msa_common, e.g. Cronbach's alpha), F filtering,
             A automatic checks, G guidelines.
Row order  : msa_common.role_sort_key (any role string accepted), year, name.
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import msa_common as K
cat = json.load(open("data/catalogue.json")); by = {m["ref"]: m for m in cat}
km = json.load(open("data/keymap.json"))
P = json.load(open("data/sup_percode.json"))
qc = K.qc_sets(json.load(open("data/qc_sup.json")), cat)
A = K.access_sets(json.load(open("data/access_sup.json")), cat)
E = json.load(open("provenance/reuse_edges.json"))
assert all(e.get("version_label") for e in E if e.get("version_stated") is True) and not any(e.get("version_label") for e in E if e.get("version_stated") is not True)
UL = json.load(open("provenance/upstream_links.json"))
_keys = {e["resource_key"] for e in E}
_with_address = {u["resource_key"] for u in UL if u["resource_key"] in _keys and any(str(u.get(k, "")).startswith("http") for k in ("paper_url", "data_url"))}
IND = K.indicators(by, P, qc, A)
score = {r: K.score(IND, r) for r in by}          # (met, applicable)
n_ind = len(IND)
n_na = sum(1 for r in by if score[r][1] < n_ind)

def tex(s):
    s = str(s).replace("ﬁ", "fi").replace("ﬂ", "fl").replace("’", "'")
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_\allowbreak{}"), ("#", r"\#"), ("$", r"\$")]:
        s = s.replace(a, b)
    s = re.sub(r"(^|[\s(:;,])'([^']+)'(?=$|[\s).,;:])", r"\1`\2'", s)   # a phrase in single quotes gets an opening quote (an apostrophe inside a word is left alone)
    return s
def short(s, n):
    s = re.sub(r"\s+", " ", str(s)).strip()
    for a, b in [("\u05f3", "'"), ("\u2018", "'"), ("\u2019", "'"), ("\u201c", "\""), ("\u201d", "\""), ("\u2013", "-"), ("\u2014", "-")]:
        s = s.replace(a, b)
    return s   # names are printed in full (n, the former length limit, is no longer applied)

ORDER = K.role_sort_key
rows = sorted(cat, key=lambda m: (ORDER(m["role"]), int(m["year"]), m["name"].lower()))

def qccode(r):
    c = [l for s, l in [("HUM", "H"), ("IAA", "I"), ("OTHER_REL", "R"), ("FILT", "F"), ("AUTO", "A"), ("GUID", "G")] if r in qc[s]]
    return ",".join(c) if c else ("None" if r in qc["NONE"] else "NR")
def vercode(r):
    for s, l in [("VER_NUM", "Num"), ("VER_YEAR", "Year"), ("VER_UPD", "Upd")]:
        if r in A[s]: return l
    return "None"
SPLIT = {"multi": "Multi", "single": "Single", "cv": "CV", "none": "None"}

linesB = []
for m in rows:
    r = m["ref"]
    linesB.append(f"{tex(short(m['name'],46))}~\\cite{{{km[str(r)]}}} & {qccode(r)} & {vercode(r)} & {SPLIT.get(m['split_kind'], m['split_kind'])} & {score[r][0]}/{score[r][1]} \\\\")

headB = r"\textbf{Dataset} & \textbf{QC practices} & \textbf{Version} & \textbf{Split} & \textbf{Score} \\"
tabB = (r"""\section{Per-record documentation codes and verified reuse links}
\label{app:sup}
The two tables of this appendix complement Table~\ref{tab:catalogue} with the per-record codes behind RQ2, RQ4, and RQ5: the quality-control practices, version and split codes, and the reporting-completeness score of every record (Table~\ref{tab:catalogue_sup}), and the complete list of reuse links (Table~\ref{tab:catalogue_reuse}). The released extraction files additionally record, for every entry, the access status, licence, and version observed at the authors' release on the inspection dates (3, 22, and 24 November and 8 and 13 December 2026), for every reuse link the location of its supporting passage, and the paper or data address of @@NUL@@ of the @@NRES@@ upstream resources.

{\scriptsize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.12}
\begin{longtable}{@{}P{6.0cm}P{2.6cm}ccc@{}}
\caption{Per-record documentation codes of the @@N@@ reviewed records, in the order of Table~\ref{tab:catalogue}. QC practices: H human validation or review, I inter-annotator agreement statistic, R another reliability statistic that is not agreement between annotators, F filtering or deduplication, A automatic checks, G annotation guidelines; None: the paper describes no QC practice. Version: Num version number, Year edition year or dated release, Upd update statement only, None no version information. Split: Multi several partitions, Single one named partition, CV cross-validation folds. Score: reporting indicators met out of those applicable to the record (Fig.~\ref{fig:rq5_completeness}); @@NIND@@ indicators apply@@NATXT@@.}
\label{tab:catalogue_sup}\\
\toprule
""" + headB + r"""
\midrule
\endfirsthead
\multicolumn{5}{@{}l}{\tablename~\thetable{} (continued)}\\
\toprule
""" + headB + r"""
\midrule
\endhead
\midrule
\multicolumn{5}{r@{}}{\footnotesize (continued on the next page)}\\
\endfoot
\bottomrule
\endlastfoot
""" + "\n".join(linesB) + r"""
\end{longtable}
}
""").replace("@@NUL@@", str(len(_with_address))).replace("@@NRES@@", str(len(_keys))).replace("@@N@@", str(len(cat))).replace("@@NIND@@", str(n_ind)).replace("@@NATXT@@",
    "" if not n_na else f", and {n_ind - 1} to the {n_na} records with no label layer, for which the annotation-method indicator is not applicable")

_np = sum(1 for e in E if e["verification"] == "pending")
_nq = sum(1 for e in E if str(e.get("quote", "")).strip())
_ptxt = "no link" if _np == 0 else ("one pending link that is kept from the first extraction without a passage" if _np == 1 else f"{_np} pending links without a passage")
_nc = sum(1 for e in E if "companion paper" in str(e.get("status", "")))
_ctxt = {0: "no links", 1: "one link", 2: "two links", 3: "three links"}.get(_nc, f"{_nc} links")
MODE = {"T": "T", "A": "A", "F": "F"}
linesC = []
for e in sorted(E, key=lambda e: (ORDER(by[e["ref"]]["role"]), int(by[e["ref"]]["year"]), by[e["ref"]]["name"].lower(), str(e["canonical"]).lower())):
    m = by[e["ref"]]
    ver = tex(e["version_label"]) if e.get("version_stated") is True else "NR"   # the short label; the reviewers' note stays in the field version
    linesC.append(f"{tex(short(m['name'],38))}~\\cite{{{km[str(e['ref'])]}}} & {tex(short(e['canonical'],52))}{'$^{p}$' if e['verification'] == 'pending' else ''} & {MODE.get(e['mode'], e['mode'])} & {ver} \\\\")

headC = r"\textbf{Dataset} & \textbf{Reused resource (content enters the dataset)} & \textbf{Mode} & \textbf{Version} \\"
tabC = (r"""{\scriptsize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.12}
\begin{longtable}{@{}P{4.9cm}P{7.2cm}cP{2.4cm}@{}}
\caption{The @@E@@ reuse links@@VP@@ of the @@R@@ records that name at least one upstream dataset whose content enters the released data (RQ4), in the order of Table~\ref{tab:catalogue}. The links were verified against the full text or dataset card by two independent checks, with a third check on disputed items, and carry the location of the supporting passage (section, table, or dataset card) in the released extraction files, with the passage itself quoted for @@Q@@ of them@@PTXT2@@; @@CTXT@@ rest on a companion paper by the same author. Mode: T translation or adaptation into Arabic, A new annotation layer on or extension of existing data, F filtering, sampling, or recombination. Version: the version, edition, or dated release of the reused resource as the paper itself states it; NR: the paper states none, also where the name under which the resource is listed here contains a version number or a year.@@PMARK@@}
\label{tab:catalogue_reuse}\\
\toprule
""" + headC + r"""
\midrule
\endfirsthead
\multicolumn{4}{@{}l}{\tablename~\thetable{} (continued)}\\
\toprule
""" + headC + r"""
\midrule
\endhead
\midrule
\multicolumn{4}{r@{}}{\footnotesize (continued on the next page)}\\
\endfoot
\bottomrule
\endlastfoot
""" + "\n".join(linesC) + r"""
\end{longtable}
}
""").replace("@@E@@", str(len(E))).replace("@@R@@", str(len({e["ref"] for e in E}))).replace("@@V@@", str(sum(1 for e in E if e["verification"] == "verified"))).replace("@@P@@", str(sum(1 for e in E if e["verification"] == "pending"))).replace("@@PTXT2@@", "" if _np == 0 else f", except {_ptxt}").replace("@@Q@@", str(_nq)).replace("@@VP@@", "" if _np == 0 else f" ({sum(1 for e in E if e['verification'] == 'verified')} verified, {_np} pending)").replace("@@CTXT@@", _ctxt).replace("@@PMARK@@", " Pending links are marked $^{p}$." if _np else "")

open("outputs/appendix_sup.tex", "w", encoding="utf-8").write(
    "% Auto-generated by appendix_sup.py; do not edit by hand.\n" + tabB + "\n" + tabC)
print("rows B:", len(linesB), "rows C:", len(linesC))
