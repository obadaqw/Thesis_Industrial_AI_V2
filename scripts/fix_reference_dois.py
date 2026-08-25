"""Repair malformed DOI \\url{} markup in thesis_latex/references.tex.

Every entry currently reads:
    doi: \\url{https://doi.org/10}.XXXX.
i.e. the \\url{} scope was truncated at "10", leaving the rest of the DOI as
plain text after the closing brace. This rewrites it to:
    doi: \\url{https://doi.org/10.XXXX}.
and un-escapes any "\\_" to "_" for the part that moves inside \\url{}, since
the url package's catcode handling treats "_" literally and does not expect
the LaTeX escape.

papers_latex/paper1.tex and paper2.tex use bare "doi: 10.xxxx" (no \\url{}
wrapper at all) and are untouched by this pattern; verified by grep before
running this script.
"""
import re
import sys
from pathlib import Path

REFERENCES = Path(__file__).resolve().parent.parent / "thesis_latex" / "references.tex"

PATTERN = re.compile(r"\\url\{https://doi\.org/10\}\.([^\s]+?)\.$", re.MULTILINE)


def fix_line(match: re.Match) -> str:
    doi_suffix = match.group(1).replace(r"\_", "_")
    return r"\url{https://doi.org/10." + doi_suffix + "}."


def main() -> None:
    text = REFERENCES.read_text(encoding="utf-8")
    before = len(PATTERN.findall(text))
    fixed = PATTERN.sub(fix_line, text)
    after = len(PATTERN.findall(fixed))
    REFERENCES.write_text(fixed, encoding="utf-8")
    print(f"{REFERENCES}: {before} malformed DOI(s) found, {after} remaining after fix.")
    if after != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
