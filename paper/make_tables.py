"""Copy the generated tables into the paper folders and fit their column widths to the
acmsmall text width (395.8pt = 13.9cm). Only the P{..cm} widths are rescaled; numbers,
labels, and captions are unchanged. Run from paper/ after run_all.sh."""
import re, os, shutil, glob
R = "../outputs"; P = "."
TW = 13.2   # usable width in cm, leaving a margin for column separation
def fit(s, other_cm=0.85):
    def fix(m):
        spec = m.group(1)
        widths = [float(x) for x in re.findall(r"P\{([0-9.]+)cm\}", spec)]
        ncol_other = sum(ch in "crl" for ch in re.sub(r"P\{[0-9.]+cm\}|@\{\}", "", spec))
        avail = TW - other_cm * ncol_other
        if not widths or sum(widths) <= avail: return m.group(0)
        f = avail / sum(widths)
        new = re.sub(r"P\{([0-9.]+)cm\}", lambda w: "P{%.2fcm}" % (float(w.group(1)) * f), spec)
        return m.group(0).replace(spec, new)
    return re.sub(r"\\begin\{(?:tabular|longtable)\}\{(.*?)\}\n", fix, s)
os.makedirs(P + "/tables", exist_ok=True); os.makedirs(P + "/supp", exist_ok=True)
for src in sorted(glob.glob(R + "/compact/tab_*.tex")) + [R + "/tab_role_pt.tex", R + "/tab_role_it.tex", R + "/tab_readiness_all4.tex"]:
    t = open(src).read()
    if os.path.basename(src) == "tab_rq5_access.tex":   # the summary stated-availability block is kept in the supplement only
        t = re.sub(r"\\multicolumn\{3\}\{@\{\}l\}\{\\textit\{Retrievability\}\} \\\\\n(?:.*\n)*?\\midrule\n", "", t, count=1)
        t = t.replace("The retrievability block is the summary stated-availability code; location, access conditions, and observed availability are reported separately in Table~\\ref{tab:rq5_access3}. ", "Location, access conditions, and observed availability are reported in Table~\\ref{tab:rq5_access3}. ")
        t = t.replace("Retrievability, licensing, and version identification", "Licensing and version identification")
        assert "Retrievability" not in t, "retrievability block still present"
    open(P + "/tables/" + os.path.basename(src), "w").write(fit(t))
for name in ["catalogue.tex", "appendix_sup.tex", "tab_excluded_fulltext.tex"] + [os.path.basename(x) for x in glob.glob(R + "/tab_rq*.tex")]:
    s = open(R + "/" + name).read()
    if name == "appendix_sup.tex":   # the supplement's completeness figure is in the main text
        s = s.replace("(Fig.~\\ref{fig:rq5_completeness})", "(the reporting-completeness figure of the main text)").replace("Fig.~\\ref{fig:rq5_completeness}", "the reporting-completeness figure of the main text")
    open(P + "/supp/" + name, "w").write(fit(s))
for f in glob.glob(R + "/fig/*.pdf"): shutil.copy(f, P + "/fig/")
print("tables and figures copied")
