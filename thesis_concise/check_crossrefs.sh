#!/usr/bin/env bash
# Fails (nonzero exit) if any hard-coded "§<digit>", "Chapter <digit>" or
# "Appendix <letter>" cross-reference remains in the thesis body.
#
# Rationale: this document cites sections/chapters/appendices as typed text
# ("§3.2", "Chapter 4", "Appendix B") rather than \ref/\cref, so LaTeX cannot
# detect a stale number after a renumbering. The existing convention for a
# *correct* reference is to type the symbol/word and use \ref for the number
# only (e.g. "§\ref{some-label}", "Chapter~\ref{ch4-label}") -- so a bare
# digit or letter immediately after the symbol/word means the number was
# typed by hand and will not update.
#
# Scope: chapters/*.tex and appendices/*.tex only. Front matter is excepted
# per instruction (abstracts, declaration, acknowledgements, titlepage do not
# carry structural cross-references in the same way the body does).
#
# Usage: ./check_crossrefs.sh           (whole body)
#        ./check_crossrefs.sh ch3.tex   (one file, by basename, still checked
#                                         against chapters/ or appendices/)

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

if [ "$#" -gt 0 ]; then
  FILES=""
  for name in "$@"; do
    if [ -f "chapters/$name" ]; then
      FILES="$FILES chapters/$name"
    elif [ -f "appendices/$name" ]; then
      FILES="$FILES appendices/$name"
    elif [ -f "$name" ]; then
      FILES="$FILES $name"
    else
      echo "check_crossrefs.sh: no such file: $name" >&2
      exit 2
    fi
  done
else
  FILES=$(find chapters appendices -name '*.tex' | sort)
fi

FAIL=0
TOTAL=0

for f in $FILES; do
  n1=$(grep -noE '§[0-9]+(\.[0-9]+)*' "$f" | wc -l)
  n2=$(grep -noE 'Chapter[ ~][0-9]+' "$f" | wc -l)
  n3=$(grep -noE 'Appendix[ ~][A-Z]\b' "$f" | wc -l)
  n=$((n1 + n2 + n3))
  if [ "$n" -gt 0 ]; then
    echo "$f: $n hard-coded reference(s)  (section=$n1 chapter=$n2 appendix=$n3)"
    FAIL=1
  fi
  TOTAL=$((TOTAL + n))
done

echo "---"
echo "Total hard-coded cross-references remaining in the scanned body: $TOTAL"
exit $FAIL
