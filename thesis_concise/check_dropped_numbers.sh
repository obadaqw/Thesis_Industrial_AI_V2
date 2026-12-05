#!/usr/bin/env bash
# Lists every number (decimal, percentage, count, p-value) that appears in
# thesis_latex/'s chapters but does not appear anywhere in thesis_concise/'s
# chapters or appendices. Section numbers ("§3.2"), table/figure/chapter/
# appendix numbers ("Table 3.4", "Chapter 4", "Appendix B"), and LaTeX table
# column-width markup (\real{0.1667}, N\tabcolsep) are excluded before
# extraction, since those are not data.
#
# This is a candidate list for human triage, not a formal proof: it reports
# every number present on the old side and absent on the new side as a
# plain set difference, with no attempt to track which *sentence* a number
# belonged to. Each item must be checked against context and marked
# "restored" or "intentionally removed (reason)" by hand; a result value
# may never be marked intentionally removed.
#
# Usage: ./check_dropped_numbers.sh

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

OLD_DIR="../thesis_latex/chapters"
TMP="$ROOT/../.claude_scratch/dropped_numbers"
mkdir -p "$TMP"

clean() {
  # Strip comments, markup arguments, and table-width numbers; leave prose
  # numbers (decimals, percentages, counts, p-values) intact.
  sed -E '
    s/(^|[^\\])%.*$/\1/;
    s/\\label\{[^}]*\}//g;
    s/\\ref\{[^}]*\}//g;
    s/\\cref\{[^}]*\}//g;
    s/\\Cref\{[^}]*\}//g;
    s/\\cite\{[^}]*\}//g;
    s/\\hypertarget\{[^}]*\}//g;
    s/\\includegraphics(\[[^]]*\])?\{[^}]*\}//g;
    s/\\real\{[0-9.]*\}//g;
    s/[0-9]+\\tabcolsep//g;
    s/\\columnwidth//g;
    s/§[0-9]+(\.[0-9]+)*//g;
    s/[Ss]ections?[ ~][0-9]+(\.[0-9]+)*(--[0-9]+(\.[0-9]+)*)?//g;
    s/[Tt]able[ ~][0-9]+(\.[0-9]+)*//g;
    s/[Ff]igure[ ~][0-9]+(\.[0-9]+)*//g;
    s/[Cc]hapter[ ~][0-9]+//g;
    s/[Aa]ppendix[ ~][A-Z]//g;
    s/\{\[\}[0-9]+\{\]\}//g;
  '
}

extract_numbers() {
  # decimals, percentages (with or without decimal), and bare counts of
  # 1-6 digits, one per line.
  grep -oE '[0-9]+\.[0-9]+%?|[0-9]+%|[0-9]{1,6}' | sort -u
}

cat "$OLD_DIR"/*.tex | clean | extract_numbers > "$TMP/old_numbers.txt"
cat chapters/*.tex appendices/*.tex | clean | extract_numbers > "$TMP/new_numbers.txt"

comm -23 "$TMP/old_numbers.txt" "$TMP/new_numbers.txt" > "$TMP/dropped_candidates.txt"

COUNT=$(wc -l < "$TMP/dropped_candidates.txt" | tr -d ' ')
echo "Candidates present in thesis_latex/chapters but absent from thesis_concise/{chapters,appendices}: $COUNT"
echo "Full list: $TMP/dropped_candidates.txt"
echo "---"
cat "$TMP/dropped_candidates.txt"
