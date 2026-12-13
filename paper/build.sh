#!/bin/sh
# Build the main paper and the online supplement.
set -e
cd "$(dirname "$0")"
for t in main supplement; do
  pdflatex -interaction=nonstopmode $t.tex >/dev/null
  bibtex $t >/dev/null || true
  pdflatex -interaction=nonstopmode $t.tex >/dev/null
  pdflatex -interaction=nonstopmode $t.tex >/dev/null
  echo "$t: $(pdfinfo $t.pdf | grep Pages) ; errors: $(grep -c '^!' $t.log) ; overfull: $(grep -c Overfull $t.log) ; undefined: $(grep -c 'undefined' $t.log)"
done
