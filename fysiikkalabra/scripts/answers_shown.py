"""The answer an exercise shows (teacher 2026-10-30): the exact value, the tolerance and the shown value are kept apart.

- exercises.json `answer` is the exact value the answer check compares with (data-answer), `tolerance` its relative
  tolerance; neither is ever printed on the page.
- The shown answer ("Vastaus" under the exercise) is the model solution's own answer step, rounded as the solution
  rounds and justifies it, in the page language (decimal sign, units). An exercise without a solution shows the exact
  value rounded to three significant figures.

`python scripts/answers_shown.py` (CI) checks every language: each numeric exercise's solution states its answer as a
number in its answer step, and that number agrees with `answer` within the tolerance or the rounding of its last digit,
so the solution and the shown answer never disagree with the value the check accepts."""
import json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n, subpart

ROOT = pathlib.Path(__file__).resolve().parents[1]


def numbers(tex):
    """The numbers of a LaTeX answer, each as (value, mantissa, size of half its last digit), one per "=" or "≈" part:
    24{,}0 · 1{,}5 \\cdot 10^{3} · −0{,}50 · 800\\,\\text{J} = 0{,}8\\,\\text{kJ}."""
    out = []
    for part in re.split(r"=|\\approx|\\leq?|\\geq?|<|>", tex):
        t = part.replace("{,}", ".").replace("−", "-").replace("\\,", "").replace("\\ ", "").replace("~", "").replace(" ", "")
        m = re.match(r"([+-]?)(\d+(?:[.,]\d+)?)(?:(?:\\cdot|\\times)10\^\{?([+-]?\d+)\}?)?", t)
        if not m: continue
        digits = m.group(2).replace(",", "."); exp = int(m.group(3)) if m.group(3) else 0
        dec = len(digits.split(".")[1]) if "." in digits else 0
        mant = float(m.group(1) + digits)
        out.append((mant * 10 ** exp, mant, 0.5 * 10 ** (exp - dec), 0.5 * 10 ** -dec))
    return out


PART_MARK = re.compile(r"(?:^|(?<=[\s>.;]))([a-e])\)(?=\s)")


def part_of(step_text, part):
    """The piece of an answer step that answers part `part` ("c) …" up to the next part's letter), or ""."""
    marks = list(PART_MARK.finditer(step_text))
    return " ".join(step_text[m.end():marks[i + 1].start() if i + 1 < len(marks) else len(step_text)]
                    for i, m in enumerate(marks) if m.group(1) == part)


def shown(block, label, answer, tolerance=0.02, part=None):
    """The $…$ of a solution's answer step that states the checked answer (rounded), or None: the first whose number
    agrees with `answer` within the tolerance or the rounding of its last digit (a value given as a·10^n in the
    exercise's unit agrees by its mantissa). `part` (subpart.asked) is looked at before the rest of the step."""
    m = re.search(rf"\*\*{re.escape(label)}:\*\*(.*?)(?=^\*\*[^*\n]+:\*\*|\Z)", block, re.S | re.M)   # the whole step: up to the next step's bold lead-in or the end
    if not m: return None
    tol = tolerance * abs(answer) if answer else tolerance
    texs = lambda t: re.findall(r"\$([^$]+)\$", t)
    asked = texs(part_of(m.group(1), part)) if part else []   # the asked part first: another part's number can sit inside the tolerance (fy3-14-L3-04)
    for tex in asked + texs(m.group(1)):
        for v, mant, half, mhalf in numbers(tex):
            if abs(v - answer) <= max(tol, half * 1.0001) or abs(mant - answer) <= max(tol, mhalf * 1.0001): return tex
    return None


def derives(tex, answer):
    """True when a number of the shown $…$ is `answer` rounded, rounded down or rounded up at its own last significant
    digit (a whole number's trailing zeros may or may not be significant: any of those digits counts)."""
    for v, mant, half, mhalf in numbers(tex):
        for x, q in ((v, 2 * half), (mant, 2 * mhalf)):
            r = round(x / q) if q else 0
            while r and r % 10 == 0: q, r = q * 10, r // 10
            if abs(x - answer) < q * 0.9999: return True
    return False


def known():
    """{exercise id: reason} of docs/answers-shown-known.tsv: shown answers that are right although they are not a
    rounding of the checked value (a safety-rounded limit whose key is moved, a graph reading)."""
    f = ROOT / "docs" / "answers-shown-known.tsv"
    rows = (l.split("\t") for l in (f.read_text().splitlines() if f.exists() else []) if l and not l.startswith("#"))
    return {r[0]: r[1] for r in rows}


def step(tex, answer):
    """One unit in the last significant digit of the shown answer (teacher 2026-11-03, 2026-11-10: the check accepts ±2 %
    or half of this unit, whichever is larger), in the unit of `answer`; None when no number of `tex` is that answer.
    A whole number's trailing zeros count as significant, so 7000 gives 1, never 1000."""
    for v, mant, half, mhalf in numbers(tex or ""):
        if answer and abs(v - answer) <= 0.05 * abs(answer): return round(2 * half, 12)
        if answer and abs(mant - answer) <= 0.05 * abs(answer): return round(2 * mhalf, 12)
        if not answer and abs(v) <= 2 * half: return round(2 * half, 12)
    return None


def fallback(x):
    """An exact value rounded to three significant figures (no float artefacts), with a plain point."""
    if x == 0: return "0"
    d = max(0, 2 - int(math.floor(math.log10(abs(x)))))
    return f"{round(x, d):.{d}f}"


def blocks(text):
    out = {}
    for block in re.split(r"^## ", text or "", flags=re.M)[1:]:
        head, _, body = block.partition("\n"); out[head.strip()] = body
    return out


def test():
    """A multi-line answer step is read to its end, and stops at the next step."""
    two = "**Vastaus:** a) noin $331\\,\\text{J}$\nc) korjattu $335\\,\\text{J}$\n"
    assert shown(two, "Vastaus", 335) == "331\\,\\text{J}" and not derives(shown(two, "Vastaus", 335), 335)
    assert shown(two, "Vastaus", 335, part="c") == "335\\,\\text{J}"
    assert subpart.asked("a) x\nc) Laske. Anna c)-kohdan tulos vastauslaatikkoon.") == "c"
    assert derives("6{,}1", 6.167) and derives("1{,}42", 1.4142) and derives("1{,}2\\cdot10^{2}", 118) and not derives("0{,}98", 0.9659)
    blk = "**Vastaus:** a) $2{,}0\\,\\text{m}$\nb) $5{,}0\\,\\text{s}$\n**Järkevyys:** $7{,}0$\n"
    assert shown(blk, "Vastaus", 5.0) == "5{,}0\\,\\text{s}", shown(blk, "Vastaus", 5.0)
    assert shown(blk, "Vastaus", 2.0) is not None and shown(blk, "Vastaus", 7.0) is None
    print("answers_shown self-test ok")


def check():
    bad = n = 0
    listed, seen = known(), set()
    for lang in i18n.languages():
        label = i18n.lookup(i18n.strings(lang), "lesson.solution_answer_step")
        for ex in sorted((ROOT / "content" / lang).glob("*/*/exercises/exercises.json")):
            sol = ex.parent / "solutions.md"
            sols = blocks(sol.read_text()) if sol.exists() else {}
            for e in (x for lvl in json.loads(ex.read_text()).values() for x in lvl):
                if not isinstance(e.get("answer"), (int, float)) or isinstance(e["answer"], bool): continue
                n += 1; where = f"{ex.parent.relative_to(ROOT)} {e['id']}"
                if e["id"] not in sols: continue                                  # check_solutions.py reports it
                tex = shown(sols[e["id"]], label, e["answer"], e.get("tolerance", 0.02), subpart.asked(e["text"]))
                if tex is None:
                    bad += 1; print(f"{where}: no number in the answer step agrees with the checked value {e['answer']}")
                elif not derives(tex, e["answer"]):
                    seen.add(e["id"])
                    if e["id"] not in listed:
                        bad += 1; print(f"{where}: the answer box would show ${tex}$, which is not the checked value {e['answer']} rounded "
                                        "(another part's number? if it is right, add the id and the reason to docs/answers-shown-known.tsv)")
    for i in sorted(set(listed) - seen): print(f"warning: {i} in docs/answers-shown-known.tsv no longer differs: delete the row")
    print(f"{n} numeric answers checked" + (f", {bad} problems" if bad else ": every shown answer agrees with the checked value"))
    return bad


if __name__ == "__main__":
    test()
    sys.exit(1 if check() else 0)
