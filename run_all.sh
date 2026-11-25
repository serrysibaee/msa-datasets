#!/usr/bin/env bash
# Regenerates from data/ and provenance/ the statistics behind the numbers of the paper, the LaTeX
# tables that the paper takes from generated files (Tables 8, 10, 11, 13, 15, 16, A.1, B.1, B.2),
# and the results figures (Figs. 3 to 11), then checks the headline numbers against the values of
# the paper as entered in scripts/check_paper_numbers.py. Fig. 1, Fig. 2 (PRISMA), the PRISMA counts,
# and the other tables are not produced here; they are drawn or written in the manuscript sources.
# Run from the repository root:  bash run_all.sh
set -euo pipefail
cd "$(dirname "$0")"
rm -rf outputs
mkdir -p outputs/fig
for s in rq1 rq2 rq3 rq4 rq5 reftables completeness sensitivity catalogue appendix_sup; do
  echo "== scripts/$s.py"
  python3 "scripts/$s.py" > "outputs/$s.log"
done
python3 scripts/check_paper_numbers.py
