#!/usr/bin/env python3
"""
10_check_placeholders.py — Refuse to let a placeholder reach the examiners.

Scans .tex / .md / .txt files for markers that must not survive into a submitted
document: simulated values, unfilled inserts, unresolved either/or branches, and
your existing \\needsdone{} flags.

Exits 1 if anything is found, so it can gate a build.

Usage:
    python3 10_check_placeholders.py thesis_latex/chapters/ch4.tex
    python3 10_check_placeholders.py thesis_latex/            # walks the tree
"""

import os
import re
import sys

PATTERNS = [
    (r"\[SIM:[^\]]*\]", "SIMULATED VALUE — must never reach a submitted document"),
    (r"\[INSERT:[^\]]*\]", "unfilled insert"),
    (r"\[IF [A-Z0-9 \-]+\]", "unresolved either/or branch — delete the wrong one"),
    (r"\\needsdone\{", "needsdone flag"),
    (r"\bTODO\b|\bTBD\b|\bFIXME\b", "TODO marker"),
    (r"\bXX+\b|\?\?\?", "stub value"),
]
EXTS = (".tex", ".md", ".txt", ".rst")
SKIP_DIRS = {".git", "node_modules", "__pycache__", "_build"}


def scan(path):
    hits = []
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError as e:
        print(f"  cannot read {path}: {e}")
        return hits
    for n, line in enumerate(text.splitlines(), 1):
        for pat, why in PATTERNS:
            for m in re.finditer(pat, line):
                hits.append((n, why, m.group(0)[:70], line.strip()[:100]))
    return hits


def targets(root):
    if os.path.isfile(root):
        return [root]
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if f.endswith(EXTS):
                out.append(os.path.join(dirpath, f))
    return sorted(out)


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: 10_check_placeholders.py <file-or-directory> [...]")

    total, files_hit, sim_hits = 0, 0, 0
    for root in sys.argv[1:]:
        for path in targets(root):
            # the drafting documents are supposed to contain placeholders
            base = os.path.basename(path)
            if "SIMULATED" in base or base in ("WRITING_NOW.md",
                                               "SIMULATION_REPORT.md",
                                               "FILE_INDEX.md", "README.md"):
                continue
            hits = scan(path)
            if not hits:
                continue
            files_hit += 1
            print(f"\n{path}")
            for n, why, tok, line in hits:
                total += 1
                if "SIMULATED" in why:
                    sim_hits += 1
                print(f"  line {n:>5}  {tok:<72}  {why}")
                print(f"             {line}")

    print()
    if total == 0:
        print("Clean — no placeholders found.")
        return 0
    print(f"{total} placeholder(s) across {files_hit} file(s).")
    if sim_hits:
        print(f"*** {sim_hits} of them are SIMULATED VALUES. "
              f"Do not submit while any remain. ***")
    return 1


if __name__ == "__main__":
    sys.exit(main())
