"""Convert identifier-like \\texttt{...} to \\path{...} so xurl can break them.

Only converts when the content looks like a file name, path or code
identifier (letters, digits, escaped underscores, dots, hyphens, slashes,
escaped braces, commas) AND contains an underscore or a dot -- the long,
unbreakable tokens that cause overfull boxes in narrow table columns.
Lines inside figure environments, verbatim blocks, captions and sectioning
commands are left alone (\\path is fragile in moving arguments).

Usage: py texttt_to_path.py file.tex [file.tex ...]
"""
import re
import sys

TT = re.compile(r"\\texttt\{((?:[A-Za-z0-9.,/=\-]|\\_|\\\{|\\\})+)\}")
SKIP_LINE = re.compile(r"\\(caption|chapter|section|subsection|paragraph|hypertarget|label)\b")


def convert(content: str) -> str | None:
    breakable_marks = ("\\_", ".", "=")
    if not any(m in content for m in breakable_marks) and len(content) < 13:
        return None
    raw = content.replace("\\_", "_").replace("\\{", "{").replace("\\}", "}")
    return "\\path{" + raw + "}"


for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    out, n = [], 0
    in_fig = in_verb = False
    for line in text.split("\n"):
        if re.search(r"\\begin\{(figure|Verbatim|verbatim)\}", line):
            in_fig = "figure" in line
            in_verb = not in_fig
        if not (in_fig or in_verb or SKIP_LINE.search(line)):
            def rep(m):
                global_n = convert(m.group(1))
                return global_n if global_n else m.group(0)
            new = TT.sub(rep, line)
            n += sum(1 for a, b in zip(TT.findall(line), [0] * 999) if convert(a))
            line = new
        if re.search(r"\\end\{(figure|Verbatim|verbatim)\}", line):
            in_fig = in_verb = False
        out.append(line)
    open(path, "w", encoding="utf-8", newline="").write("\n".join(out))
    print(f"{path}: {n} converted")
