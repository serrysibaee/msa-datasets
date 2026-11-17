#!/usr/bin/env bash
# Regenerates every statistic, table, and figure of the paper from data/ and provenance/.
# Run from the repository root:  bash run_all.sh
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p outputs/fig
for s in rq1 rq2 rq3 rq4 rq5 reftables completeness sensitivity catalogue appendix_sup; do
  echo "== scripts/$s.py"
  python3 "scripts/$s.py" > "outputs/$s.log"
done
python3 scripts/check_paper_numbers.py
