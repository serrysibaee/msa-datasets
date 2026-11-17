"""Generate appendix_sup.tex: (B) per-record documentation codes with the
completeness score, and (C) the verified reuse links. Run from data/."""
import json, re
cat = json.load(open("data/catalogue.json")); by = {m["ref"]: m for m in cat}
km = json.load(open("data/keymap.json"))
P = json.load(open("data/sup_percode.json"))
qc = {k: set(v) for k, v in json.load(open("data/qc_sup.json")).items()}
A = {k: set(v) for k, v in json.load(open("data/access_sup.json")).items()}
E = json.load(open("provenance/reuse_edges.json"))
anyq = qc["HUM"] | qc["IAA"] | qc["FILT"] | qc["AUTO"] | qc["GUID"]
loc = A["REPO"] | A["PROJ"]; lic = A["LIC_STD"] | A["LIC_REPO"]

IND = [lambda r: P[str(r)]["size"] == "Quantity reported",
       lambda r: by[r]["constr"] != "NR",
       lambda r: by[r]["annot"] != "NR",
       lambda r: r in anyq,
       lambda r: by[r]["variety"] in ("MSA", "MSA+V", "MSA+L"),
       lambda r: P[str(r)]["spec"] == "Named source",
       lambda r: r in loc,
       lambda r: r in lic,
       lambda r: by[r]["split_kind"] != "none"]
score = {r: sum(f(r) for f in IND) for r in by}

def tex(s):
    s = str(s).replace("ﬁ", "fi").replace("ﬂ", "fl").replace("’", "'")
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_\allowbreak{}"), ("#", r"\#"), ("$", r"\$")]:
        s = s.replace(a, b)
    return s
def short(s, n):
    s = re.sub(r"\s+", " ", str(s)).strip()
    for a, b in [("\u05f3", "'"), ("\u2018", "'"), ("\u2019", "'"), ("\u201c", "\""), ("\u201d", "\""), ("\u2013", "-"), ("\u2014", "-")]:
        s = s.replace(a, b)
    return s if len(s) <= n else s[:n-1].rstrip() + "…"

ORDER = {"PT": 0, "PT/TS": 1, "IT": 2, "IT/EB": 3, "TS": 4, "TS/EB": 5, "EB": 6}
rows = sorted(cat, key=lambda m: (ORDER[m["role"]], int(m["year"]), m["name"].lower()))

def qccode(r):
    c = [l for s, l in [("HUM", "H"), ("IAA", "I"), ("FILT", "F"), ("AUTO", "A"), ("GUID", "G")] if r in qc[s]]
    return ",".join(c) if c else ("None" if r in qc["NONE"] else "NR")
def vercode(r):
    for s, l in [("VER_NUM", "Num"), ("VER_YEAR", "Year"), ("VER_UPD", "Upd")]:
        if r in A[s]: return l
    return "None"
SPLIT = {"multi": "Multi", "single": "Single", "cv": "CV", "none": "None"}

linesB = []
for m in rows:
    r = m["ref"]
    linesB.append(f"{tex(short(m['name'],46))}~\\cite{{{km[str(r)]}}} & {qccode(r)} & {vercode(r)} & {SPLIT[m['split_kind']]} & {score[r]} \\\\")

headB = r"\textbf{Dataset} & \textbf{QC practices} & \textbf{Version} & \textbf{Split} & \textbf{Score} \\"
tabB = (r"""\section{Per-record documentation codes and verified reuse links}
\label{app:sup}
The two tables of this appendix complement Table~\ref{tab:catalogue} with the per-record codes behind RQ2, RQ4, and RQ5: the quality-control practices, version and split codes, and the reporting-completeness score of every paper (Table~\ref{tab:catalogue_sup}), and the complete list of verified reuse links (Table~\ref{tab:catalogue_reuse}). The released extraction files additionally record, for every entry, the supporting passage, the access status, licence, and version observed at the authors' release on 3 November 2026, and the URL of every retrievable upstream resource.

{\scriptsize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.12}
\begin{longtable}{@{}P{6.0cm}P{2.6cm}ccc@{}}
\caption{Per-record documentation codes of the @@N@@ reviewed papers, in the order of Table~\ref{tab:catalogue}. QC practices: H human validation or review, I inter-annotator agreement statistic, F filtering or deduplication, A automatic checks, G annotation guidelines; None: the paper describes no QC practice. Version: Num numbered version or release, Year edition year or dated release, Upd update statement only, None no version information. Split: Multi several partitions, Single one named partition, CV cross-validation folds. Score: number of the nine reporting indicators met (Fig.~\ref{fig:rq5_completeness}).}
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
""").replace("@@N@@", str(len(cat)))

MODE = {"T": "T", "A": "A", "F": "F"}
linesC = []
for e in sorted(E, key=lambda e: (ORDER[by[e["ref"]]["role"]], int(by[e["ref"]]["year"]), by[e["ref"]]["name"].lower(), str(e["canonical"]).lower())):
    m = by[e["ref"]]
    ver = tex(short(e["version"], 26)) if e.get("version_stated") is True else "NR"
    linesC.append(f"{tex(short(m['name'],38))}~\\cite{{{km[str(e['ref'])]}}} & {tex(short(e['canonical'],52))} & {MODE[e['mode']]} & {ver} \\\\")

headC = r"\textbf{Dataset} & \textbf{Reused resource (content enters the dataset)} & \textbf{Mode} & \textbf{Version} \\"
tabC = (r"""{\scriptsize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.12}
\begin{longtable}{@{}P{4.9cm}P{7.2cm}cP{2.4cm}@{}}
\caption{The @@E@@ verified reuse links of the @@R@@ papers that name at least one upstream dataset whose content enters the released data (RQ4), in the order of Table~\ref{tab:catalogue}. The links were verified against the full text or dataset card by two independent checks, with a third check on disputed items, and carry a supporting passage in the released extraction files, except one link that is kept from the first extraction without a passage; two links rest on a companion paper by the same author. Mode: T translation or adaptation into Arabic, A new annotation layer on or extension of existing data, F filtering, sampling, or recombination. Version: the version of the reused resource as stated by the paper; NR: no numbered version, release, or edition is stated.}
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
""").replace("@@E@@", str(len(E))).replace("@@R@@", str(len({e["ref"] for e in E})))

open("outputs/appendix_sup.tex", "w", encoding="utf-8").write(
    "% Auto-generated by appendix_sup.py -- do not edit by hand.\n" + tabB + "\n" + tabC)
print("rows B:", len(linesB), "rows C:", len(linesC))
