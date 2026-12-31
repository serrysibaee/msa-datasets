"""Compact versions of the generated tables for the main text: the References column
is removed (the full tables with references are printed in Appendix C of the paper).
Input: outputs/tab_*.tex written by rq2.py, rq3.py, rq4.py, rq5.py.
Output: outputs/compact/tab_*.tex with the same labels and numbers."""
import re, os, glob
SRC = "outputs"; DST = SRC + "/compact"
os.makedirs(DST, exist_ok=True)
for p in sorted(glob.glob(SRC + "/tab_*.tex")):
    s = open(p).read()
    # drop the last column spec (P{...}) of the tabular and the References header
    s = re.sub(r"\\begin\{tabular\}\{@\{\}(.*?)P\{[0-9.]+cm\}@\{\}\}", r"\\begin{tabular}{@{}\1@{}}", s, count=1)
    s = s.replace(" & \\textbf{References} \\\\", " \\\\")
    # drop the citation cell at the end of each data row
    s = re.sub(r" & \\cite\{[^}]*\} \\\\", r" \\\\", s)
    s = re.sub(r" & \\textit\{[^}]*\} \\\\", r" \\\\", s)
    s = s.replace("& 100.0 & \\\\", "& 100.0 \\\\")
    # widen the first column a little since the table is now narrow
    s = s.replace("\\footnotesize", "\\small")
    if "tab_readiness_all4" in p or "tab_role_" in p: continue
    assert "\\cite{" not in s, p
    # multicolumn block headers spanned the old column count
    s = re.sub(r"\\multicolumn\{(\d+)\}", lambda m: "\\multicolumn{%d}" % (int(m.group(1)) - 1), s)
    open(DST + "/" + os.path.basename(p), "w").write(s)
    print("compact", os.path.basename(p), s.count("\\\\"), "rows")
