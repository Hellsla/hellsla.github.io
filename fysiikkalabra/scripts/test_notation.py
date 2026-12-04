"""Vector notation everywhere (project rule 14, teacher 2026-10-29): a vector is \\overline{F}, never \\vec{F},
\\mathbf{F}, \\boldsymbol{F} or \\overrightarrow{F}. lint_lesson.py checks a lesson's maths; this test covers every
source a student can see, in every language: lesson and exercise texts, inquiry and Sovella files, figures.py and the
figure texts, the simulations (sim.js) and the interface strings (lang/*.json). Bold numbers (\\mathbf{12}) in a
readout and bold signs (\\boldsymbol{+}) in a figure are not vectors and pass. Reviews and packets are reports about the text, not the text, and are skipped.
One equation is one formula (teacher 2026-12-04, B 209): `$0\\,\\text{K} = -273{,}15\\,{}^\\circ\\text{C}$`, never two formulas with a text "=" or "≈"
between them (`$a$ = $b$`): the line breaks at the sign and the sign is set in the text font. A figure label that is only `$=$` passes.
Usage: python scripts/test_notation.py   (exit 1 with file:line for each finding)"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
BAD = re.compile(r"\\{1,2}(?:vec|overrightarrow)\s*\{|\\{1,2}(?:mathbf|boldsymbol)\s*\{\s*[A-Za-z\\]")
SPAN = re.compile(r"(?<![$\\])\$(?!\$)((?:[^$\\\n]|\\.)+?)(?<!\\)\$(?!\$)")   # one inline formula $…$ (JSON's doubled backslashes included)
SPLIT_SIGNS = {" = ", " ≈ ", " + "}


def split_equations(line):
    """The places where two inline formulas have only " = " or " ≈ " between them (`$a$ = $b$`), as short excerpts; a
    sum `$a$ + $b$ = $c$` counts when its sum is closed by such a sign. A formula that is only a sign (`$=$`) is a label."""
    sp = list(SPAN.finditer(line))
    out = []
    for k, (a, b) in enumerate(zip(sp, sp[1:])):
        gap = line[a.end():b.start()]
        if a.group(1).strip() in ("=", "≈") or b.group(1).strip() in ("=", "≈"): continue
        if gap in (" = ", " ≈ ") or (gap == " + " and k + 2 < len(sp) and line[b.end():sp[k + 2].start()] in (" = ", " ≈ ")):
            out.append(line[max(0, a.start() - 10):b.end() + 10].strip())
    return out


SOURCES = [("content", "*.md"), ("content", "*.json"), ("lessons", "*.md"), ("lessons", "*.json"), ("lessons", "*.py"),
           ("lessons", "*.js"), ("lessons", "*.tsv"), ("assets/sims", "*.js"), ("lang", "*.json")]


def known_splits():
    """docs/split-equations-known.tsv: (path, text) of the few equations that stay two formulas because one formula is too wide for a phone."""
    f = ROOT / "docs" / "split-equations-known.tsv"
    rows = [l.split("\t", 1) for l in f.read_text(encoding="utf8").splitlines() if l.strip() and not l.startswith("#")] if f.exists() else []
    return [(a, b) for a, b in rows]


def findings():
    out, known = [], known_splits()
    for top, pat in SOURCES:
        for f in sorted((ROOT / top).rglob(pat)):
            if "review" in f.parts: continue
            for i, line in enumerate(f.read_text(errors="replace").splitlines(), 1):
                for m in BAD.finditer(line):
                    out.append(f"{f.relative_to(ROOT)}:{i}: {line[max(0, m.start() - 20):m.end() + 20].strip()}")
                if f.suffix in (".md", ".json") and "$" in line and "foreignObject" not in line:
                    if not any(p == f.relative_to(ROOT).as_posix() and t in line for p, t in known):
                        out += [f"{f.relative_to(ROOT)}:{i}: two formulas with a sign between, write one formula: {x}" for x in split_equations(line)]
    return out


if __name__ == "__main__":
    assert BAD.search(r"$\vec{F}$") and BAD.search(r"'$\\mathbf{v}$'") and BAD.search(r"\overrightarrow{AB}")
    assert not BAD.search(r"$\overline{F}_\mu$") and not BAD.search(r"\\mathbf{${Math.round(W)}}") and not BAD.search(r"\mathbf{12}")
    assert BAD.search(r"\boldsymbol{v}") and not BAD.search(r"\boldsymbol{-}")
    assert split_equations(r"on $0\,\text{K}$ = $-273{,}15\,{}^\circ\text{C}$.") and split_equations("$a$ ≈ $b$") and split_equations(r"$66$ + $38$ = $104$")
    assert split_equations(r'"$0\\,\\text{K}$ = $1$"') and split_equations("$g$ = $9{,}81$ ja $h$ on")
    assert not split_equations(r"on $0\,\text{K} = -273{,}15\,{}^\circ\text{C}$.") and not split_equations(r'<div>$=$</div>') and not split_equations("$a$ ja $b$ = 3")
    assert not split_equations("$a$ + $b$ ja $c = d$")
    bad = findings()
    for b in bad: print(b)
    print(f"{len(bad)} notation errors: vector not written with an overline, or an equation split into two formulas" if bad else "ok   every vector is written \\overline{…} (rule 14), every equation is one formula")
    sys.exit(1 if bad else 0)
