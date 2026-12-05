"""Summarise overfull hboxes in a XeLaTeX log by source file.

Usage: py overfull_report.py [path/to/main.log] [threshold_pt] [top_n]
Tracks the current input file by following "(./file.tex" opens in the log.
"""
import re
import sys
from collections import Counter

log_path = sys.argv[1] if len(sys.argv) > 1 else "../.claude_scratch/main.log"
thr = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
top = int(sys.argv[3]) if len(sys.argv) > 3 else 40

log = open(log_path, encoding="latin-1").read()
pat = re.compile(
    r"\(((?:\./)?(?:chapters|appendices|frontmatter)/[^\s()]+\.tex|(?:\./)?references\.tex)"
    r"|Overfull \\hbox \(([\d.]+)pt too wide\) (?:in paragraph|in alignment|detected) at lines? (\d+)"
)
cur = None
res = []
for m in pat.finditer(log):
    if m.group(1):
        cur = m.group(1)
    elif float(m.group(2)) > thr:
        res.append((cur, int(m.group(3)), float(m.group(2))))

print(f"overfull > {thr}pt: {len(res)}")
for f, n in Counter(r[0] for r in res).most_common():
    print(f"  {n:4d}  {f}")
print()
for r in sorted(res, key=lambda x: -x[2])[:top]:
    print(f"  {r[2]:8.2f}pt  {r[0]}:{r[1]}")
