#!/usr/bin/env bash
# Regenerates from data/, provenance/ and logs/ the statistics behind the numbers of the paper, the LaTeX
# tables and figures that the paper takes from generated files, the tables of the appendices and of the
# supplementary material, and the README list; then checks the numbers printed in the paper sources
# (paper/*.tex) against the regenerated statistics. The PRISMA counts are recomputed from logs/ledger_records.csv.
# Run from the repository root:  bash run_all.sh
set -euo pipefail
cd "$(dirname "$0")"
rm -rf outputs
mkdir -p outputs/fig outputs/compact
for s in rq1 rq2 rq3 rq4 rq5 reftables completeness sensitivity insights sample_stats catalogue appendix_sup excluded_table readiness_table role_profiles tables_compact prisma_counts; do
  echo "== scripts/$s.py"
  python3 "scripts/$s.py" > "outputs/$s.log"
done
python3 scripts/make_readme.py > outputs/make_readme.log
python3 scripts/check_paper_numbers.py
