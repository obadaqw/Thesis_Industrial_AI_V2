#!/usr/bin/env bash
# Fails (nonzero exit) if any \bibitem{refN} in references.tex is no longer
# cited anywhere in the body.
#
# Rationale: citations in this document are typed numerals ("{[}N{]}", a
# pandoc-conversion artefact standing in for "[N]"), not \cite{}, so removing
# an entry from references.tex or letting its last citation be edited away
# would force renumbering every citation after it. Rule: never remove an
# entry from references.tex; this script is the guard that catches a
# reference losing its last citation before that becomes a renumbering
# problem.
#
# Scope: cites are searched for across chapters/*.tex and appendices/*.tex
# (front matter excepted, consistent with check_crossrefs.sh).
#
# Usage: ./check_uncited_refs.sh

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

if [ ! -f references.tex ]; then
  echo "check_uncited_refs.sh: references.tex not found" >&2
  exit 2
fi

BODY_FILES=$(find chapters appendices -name '*.tex' | sort)

FAIL=0
UNCITED=0

REFS=$(grep -oE '\\bibitem\{ref[0-9]+\}' references.tex | grep -oE '[0-9]+' | sort -n -u)

for n in $REFS; do
  token="{[}${n}{]}"
  count=0
  for f in $BODY_FILES; do
    c=$(grep -oF "$token" "$f" | wc -l)
    count=$((count + c))
  done
  if [ "$count" -eq 0 ]; then
    echo "ref${n}: uncited (0 occurrences of ${token} in the body)"
    FAIL=1
    UNCITED=$((UNCITED + 1))
  fi
done

echo "---"
echo "Total references in references.tex: $(echo "$REFS" | wc -w)"
echo "Uncited: $UNCITED"
exit $FAIL
