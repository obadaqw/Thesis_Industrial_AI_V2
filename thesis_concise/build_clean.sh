#!/usr/bin/env bash
# Clean build: delete all auxiliary files, run 3 XeLaTeX passes, then
# report errors, undefined references, multiply-defined labels, overfull
# boxes > 10pt, and the page count. Copies the resulting PDF to main.pdf.
# Usage: bash build_clean.sh   (from thesis_concise/)
set -u
cd "$(dirname "$0")"
OUT=../.claude_scratch
mkdir -p "$OUT"
rm -f "$OUT"/main.{aux,toc,lof,lot,out,log,pdf} main.{aux,toc,lof,lot,out,log}
for p in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory="$OUT" main.tex > /dev/null 2>&1
done
LOG="$OUT/main.log"
echo "errors:            $(grep -c '^!' "$LOG")"
echo "undefined:         $(grep -ci 'undefined' "$LOG")"
echo "multiply-defined:  $(grep -ci 'multiply' "$LOG")"
echo "overfull >10pt:    $(grep -o 'Overfull \\hbox ([0-9.]*pt' "$LOG" | grep -o '[0-9.]*' | awk '$1>10' | wc -l)"
echo "overfull (all):    $(grep -c 'Overfull \\hbox' "$LOG")"
echo "pages:             $(pdfinfo "$OUT/main.pdf" 2>/dev/null | awk '/^Pages/{print $2}')"
cp "$OUT/main.pdf" main.pdf
