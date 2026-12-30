"""Misconception engine, the build-time core (work queue 86.8, B 409): wrong answers derived from the task's own
answer expression in `lessons/<course>/<lesson>/answers.py`, and the rule of sufficient evidence (plan
docs/briefs/loydettavyys-2026-12-13-suunnitelma.md 4.2-4.3).

No new task fields. `a["fy3-4-L1-01"] = 720 / 0.30` is parsed (ast, never eval of text) into a chain of factors; each
family turns the chain into a candidate wrong value ("what a student who made this mistake would type"):

  kerto-jako   one `*` and `/` swapped (F/A -> F*A)
  kaanteinen   a quotient the wrong way round (F/A -> A/F), only for exactly two factors
  potenssi     a square or a square root forgotten (m * v**2 -> m * v), exponents 2, -2 and 1/2 only; always needs the same mistake twice

kerto-jako swaps one factor at a time, so for a / (b * c) it gives a*b/c and a*c/b (the calculator mistake a / b * c), not a*b*c; plain numbers
(2, 1/2, 10^k, 3,6, 60, 3600), pi and sqrt(2), sqrt(3) are never swapped or taken as a forgotten power; exponents must be written in the
expression (2, -2, 1/2), never computed from the data; a whole-number coefficient such as the 3 in 4/3*pi*r**3 still looks like data and can be swapped, and there is no `kaanteinen` for them: the hints talk about quantities.

Sign, order of magnitude (10^k), time/speed (3,6, 60, 3600) and kelvin are already named by templates/virhe.js
`flMistake`; a candidate that rule would name (or that the answer's own check would call "Lähellä") is dropped here, so
the engine never competes with it. Unit-conversion mistakes are therefore reported as "covered", not derived again.

Sufficient evidence (plan 4.3), decided here at build time and again in the browser (templates/virhe.js `flDiagnose`):
  - a candidate differs from the answer by more than 5 %;
  - two candidates of different families that are within 5 % of each other are both dropped (the build report lists them);
  - a chain with exactly two factors is level A: one wrong attempt matching it is enough ("need": 1);
  - a longer chain or a power is level B: the same family must be matched twice ("need": 2), unless no other
    candidate lies within 10 % of it (then 1);
  - the browser also drops a diagnosis when the typed value falls in the band of two candidates.
The engine never prints a candidate value, the answer or the expression to the student: the page only carries numbers
for comparison, and the hint texts name quantities and concepts (lang `virhe_<family>_<step>`).

Usage:
  python scripts/virhe_saannot.py report [--course FY3]   coverage report (per course and family, collisions, no family)
  python scripts/virhe_saannot.py show <exercise id>      the candidates of one task
  python scripts/virhe_saannot.py check                   the pilot tasks derive what the plan says (exit 1 on failure)
"""
import ast, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from courses import ROOT  # noqa: E402

FAMILIES = ("kerto-jako", "kaanteinen", "potenssi")
# the pilot: tasks whose page carries data-wrong (work queue 86.8, one task; 86.9 widens it with approved texts)
PILOT = ("fy3-4-L1-01",)
DISTINCT = 0.05            # a candidate must differ from the answer by more than this (relative), and two candidates of different families by as much
LEVEL_B_CLEAR = 0.10       # a level-B candidate with no other candidate this close needs one attempt only
BAND = 0.02                # the check's own relative band (templates/virhe.js flJudge)
TIME_UNIT = re.compile(r"(?:^|[/·*])(?:s|min|h|a|d)(?:$|[/·*²³^⁻])|^[kMGm]?(?:W|Wh|Hz|A|Bq)$|Wh$")
SAFE_CALLS = {"sqrt": math.sqrt, "radians": math.radians, "degrees": math.degrees, "sin": math.sin, "cos": math.cos, "tan": math.tan,
              "log10": math.log10, "log": math.log, "exp": math.exp, "abs": abs, "pi": math.pi, "e": math.e}


# ----------------------------------------------------------------------------------------------- reading answers.py

def _num(node, env):
    """The value of a numeric ast node (constants, names bound earlier, + - * / ** and a few math calls), else None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool): return float(node.value)
    if isinstance(node, ast.Name): return env.get(node.id, SAFE_CALLS.get(node.id) if isinstance(SAFE_CALLS.get(node.id), float) else None)
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "math": return SAFE_CALLS.get(node.attr) if isinstance(SAFE_CALLS.get(node.attr), float) else None
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = _num(node.operand, env); return None if v is None else (-v if isinstance(node.op, ast.USub) else v)
    if isinstance(node, ast.BinOp):
        l, r = _num(node.left, env), _num(node.right, env)
        if l is None or r is None: return None
        try:
            if isinstance(node.op, ast.Add): return l + r
            if isinstance(node.op, ast.Sub): return l - r
            if isinstance(node.op, ast.Mult): return l * r
            if isinstance(node.op, ast.Div): return l / r
            if isinstance(node.op, ast.Pow): return l ** r
        except (ZeroDivisionError, OverflowError, ValueError): return None
        return None
    if isinstance(node, ast.Call):
        f = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", None)
        fn = SAFE_CALLS.get(f)
        args = [_num(x, env) for x in node.args]
        if callable(fn) and len(args) == 1 and args[0] is not None and not node.keywords:
            try: return float(fn(args[0]))
            except (ValueError, OverflowError): return None
    return None


def read_answers(path):
    """[(exercise id, ast of the expression, env of constants at that point)] from an answers.py; only `a["id"] = expr`."""
    tree = ast.parse(pathlib.Path(path).read_text(encoding="utf-8"))
    env, out = {}, []
    for st in tree.body:
        if not isinstance(st, ast.Assign) or len(st.targets) != 1: continue
        t = st.targets[0]
        if isinstance(t, ast.Name):
            v = _num(st.value, env)
            if v is not None: env[t.id] = v
        elif isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) and t.value.id == "a":
            key = t.slice
            if isinstance(key, ast.Constant) and isinstance(key.value, str): out.append((key.value, st.value, dict(env)))
    return out


# ----------------------------------------------------------------------------------------------- deriving candidates

def _literal(n):
    """A written exponent (2, -2, 0.5, 1/2), never one computed from the data (0.5 ** (t / T))."""
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub): n = n.operand
    if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
        return isinstance(n.left, ast.Constant) and isinstance(n.right, ast.Constant) and (n.left.value, n.right.value) == (1, 2)
    return isinstance(n, ast.Constant)


class Factor:
    """One factor of a product/quotient chain: a leaf (constant or name), a leaf to a power, or a square root of a leaf."""
    def __init__(self, node, env, inv):
        self.inv, self.pow, self.base = inv, None, None
        n = node
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow) and _literal(n.right) and _num(n.right, env) is not None and _leaf(n.left, env):
            self.base, self.pow = _num(n.left, env), _num(n.right, env)
        elif isinstance(n, ast.Call) and getattr(n.func, "attr", getattr(n.func, "id", "")) == "sqrt" and len(n.args) == 1 and _leaf(n.args[0], env):
            self.base, self.pow = _num(n.args[0], env), 0.5
        elif _leaf(n, env): self.base = _num(n, env)
        self.ok = self.base is not None
        # a coefficient that is not a quantity: pi, or the square root of 2 or 3 (4 pi**2 / T**2, sqrt(3) * U * I); `e` is the elementary charge, a quantity
        bn = n.left if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow) else n.args[0] if isinstance(n, ast.Call) and n.args else n
        self.coef = getattr(bn, "id", None) == "pi" or (isinstance(bn, ast.Attribute) and bn.attr == "pi") or (self.pow == 0.5 and isinstance(bn, ast.Constant) and bn.value in (2, 3))
        # a plain number of a formula or a unit factor (2, ½, 10^k, 3,6, 60, 3600) is not a quantity: the hints talk about quantities
        v = self.base
        self.plain = isinstance(n, ast.Constant) and v is not None and (v in (2.0, 0.5, 3.6, 60.0, 3600.0) or any(abs(abs(math.log10(abs(v))) - k) < 1e-9 for k in range(1, 10)) if v else False)

    def value(self, drop_power=False):
        v = self.base ** math.copysign(1, self.pow) if (self.pow is not None and drop_power) else self.base if self.pow is None else self.base ** self.pow
        return 1 / v if self.inv else v


def _leaf(n, env):
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub): n = n.operand
    return isinstance(n, (ast.Constant, ast.Name)) and _num(n, env) is not None


def chain(node, env, inv=False):
    """The factors of a pure product/quotient (parentheses allowed), or None when the expression has a sum, a call, a
    comparison... (the engine does not guess for those)."""
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Mult, ast.Div)):
        l, r = chain(node.left, env, inv), chain(node.right, env, inv if isinstance(node.op, ast.Mult) else not inv)
        return None if l is None or r is None else l + r
    f = Factor(node, env, inv)
    return [f] if f.ok else None


def _product(factors, swap=None, drop_power=None):
    v = 1.0
    for i, f in enumerate(factors):
        x = f.value(drop_power=(drop_power == i))
        if swap == i: x = 1 / x
        v *= x
    return v


def general_covers(w, ans, unit="", tol=BAND):
    """True when templates/virhe.js flMistake would name w (sign, 10^k, time ratios, kelvin) or the check calls it "Lähellä" or right."""
    if ans == 0 or w == 0 or not math.isfinite(w): return True
    if abs(w - ans) <= max(DISTINCT, tol) * abs(ans) * (1 + 1e-9): return True
    if abs(w + ans) <= max(BAND, tol) * abs(ans): return True
    r = abs(w / ans)
    if math.copysign(1, w) == math.copysign(1, ans):
        rel = max(BAND, tol)
        if any(abs(r / 10 ** (s * k) - 1) <= rel for k in range(1, 10) for s in (1, -1)): return True
        u = re.sub(r"[\s  ]", "", unit or "")
        if TIME_UNIT.search(u) and any(abs(r / t - 1) <= rel or abs(r * t - 1) <= rel for t in (3.6, 60, 3600)): return True
    return False


def candidates(node, env, unit="", tol=BAND):
    """Derive the candidates of one answer expression. Returns (answer, list of dicts {id, v, level, why}, dropped list of (id, v, reason))."""
    ans = _num(node, env)
    if ans is None or ans == 0: return ans, [], []
    fs = chain(node, env)
    raw = []                                    # (family, value, level)
    if fs is not None and len(fs) >= 2 and not any(f.base == 0 for f in fs):
        level = "A" if len(fs) == 2 and all(f.pow is None for f in fs) else "B"
        for i in range(len(fs) - 1):            # swap one operator between factor i and i+1 == invert the factors from i+1 on one at a time
            pass
        # a swapped operator inverts exactly one factor's role: F/A -> F*A inverts A; so each factor except the first in the
        # written order is a place where the operator could have been swapped. The first factor's role is the sign of the product only.
        first_inv = fs[0].inv
        for i, f in enumerate(fs):
            if i == 0 and not first_inv: continue          # the leading factor has no operator in front of it
            if f.pow is not None or f.plain or f.coef: continue       # a power: the potenssi family; a plain number or unit factor is not a quantity
            raw.append(("kerto-jako", _product(fs, swap=i), level))
        if len(fs) == 2 and fs[0].pow is None and fs[1].pow is None and fs[1].inv and not fs[0].inv and not fs[0].plain and not fs[1].plain:
            raw.append(("kaanteinen", 1 / ans, "A"))
        for i, f in enumerate(fs):
            if f.pow is not None and not f.coef and f.pow in (2.0, 0.5, -2.0): raw.append(("potenssi", _product(fs, drop_power=i), "B"))
    cands, dropped = [], []
    for fam, v, lv in raw:
        if not math.isfinite(v) or v == 0: continue
        if general_covers(v, ans, unit, tol): dropped.append((fam, v, "kattaa-yleinen-sääntö")); continue
        cands.append({"id": fam, "v": v, "level": lv})
    # the same family twice with values within the band is one candidate; equal values of two families: both dropped
    merged = []
    for c in cands:
        same = [m for m in merged if m["id"] == c["id"] and abs(m["v"] - c["v"]) <= DISTINCT * abs(m["v"])]
        if same: same[0]["level"] = "B"; continue
        merged.append(dict(c))
    keep = []
    for c in merged:
        clash = [o for o in merged if o is not c and o["id"] != c["id"] and abs(o["v"] - c["v"]) <= DISTINCT * max(abs(o["v"]), abs(c["v"]))]
        if clash: dropped.append((c["id"], c["v"], "törmää:" + "+".join(sorted({o["id"] for o in clash})))); continue
        keep.append(c)
    for c in keep:
        close = [o for o in merged if o is not c and abs(o["v"] - c["v"]) <= LEVEL_B_CLEAR * max(abs(o["v"]), abs(c["v"]))]
        c["need"] = 2 if c["id"] == "potenssi" else 1 if c["level"] == "A" or not close else 2   # a forgotten power: always the same mistake twice (plan 4.3)
    return ans, keep, dropped


# ----------------------------------------------------------------------------------------------- the build's side

def lesson_tasks(course, lesson):
    """{exercise id: task} of the lesson's exercises.json (the Finnish one carries the same numbers as the translations)."""
    p = ROOT / "content" / "fi" / course / lesson / "exercises" / "exercises.json"
    if not p.exists(): return {}
    return {t["id"]: t for level in json.loads(p.read_text(encoding="utf-8")).values() for t in level}


def lesson_candidates(course, lesson, unit_of=None):
    """{exercise id: {answer, wrong: [{id, v, need}]}} for one lesson's answers.py (empty when there is none). A candidate
    only exists when answers.py computes the same number the page compares with: a task whose answer is given in another
    scale (answers.py in joules, the task in 10⁻¹⁶ J or eV) or that has no numeric answer gets none, since a number derived
    in the wrong scale would name a mistake nobody made."""
    from courses import lesson_file
    p = lesson_file(ROOT / "lessons" / course / lesson, "answers.py") if (ROOT / "lessons" / course / lesson).is_dir() else None
    if not p or not pathlib.Path(p).exists(): return {}
    res, tasks = {}, lesson_tasks(course, lesson)
    for eid, node, env in read_answers(p):
        task = tasks.get(eid, {})
        tol, shown = task.get("tolerance", BAND), task.get("answer")
        ans, keep, dropped = candidates(node, env, (unit_of or {}).get(eid, task.get("unit", "")), tol)
        if keep and not (isinstance(shown, (int, float)) and shown != 0 and abs(ans - shown) <= max(BAND, tol) * abs(shown)):
            dropped, keep = dropped + [(c["id"], c["v"], "eri-mittakaava") for c in keep], []
        res[eid] = {"answer": ans, "wrong": [{"id": c["id"], "v": c["v"], "need": c["need"], "level": c["level"]} for c in keep], "dropped": dropped}
    return res


def _short(v):
    x = float(f"{v:.6g}")
    return int(x) if x == int(x) and abs(x) < 1e15 else x


def page_data(exercise_id, unit=""):
    """The JSON for the form's data-wrong, or "" (not a pilot task, no derivable candidate). The id "fy3-4-L1-01" names its lesson."""
    if exercise_id not in PILOT: return ""
    m = re.match(r"(fy\d+)-(\d+)-", exercise_id)
    if not m: return ""
    course, lesson = m.group(1).upper(), f"{m.group(1)}-{m.group(2)}"
    r = lesson_candidates(course, lesson, {exercise_id: unit}).get(exercise_id)
    if not r or not r["wrong"]: return ""
    return json.dumps([{"id": c["id"], "v": _short(c["v"]), "n": c["need"]} for c in r["wrong"]], ensure_ascii=False, separators=(",", ":"))


def report(course_filter=None):
    from courses import ROOT as R
    lessons = sorted(p for p in (R / "lessons").glob("FY*/*/") if (p / "answers.py").exists() or list(p.glob("answers.py")))
    total = {}
    for lp in lessons:
        course = lp.parent.name
        if course_filter and course != course_filter: continue
        try: res = lesson_candidates(course, lp.name)
        except Exception as ex: print(f"! {course}/{lp.name}: {ex}"); continue
        t = total.setdefault(course, {"tasks": 0, "with": 0, "fam": {}, "dropped": 0, "A": 0})
        for eid, r in res.items():
            t["tasks"] += 1
            if r["wrong"]:
                t["with"] += 1
                if any(c["need"] == 1 for c in r["wrong"]): t["A"] += 1
            for c in r["wrong"]: t["fam"][c["id"]] = t["fam"].get(c["id"], 0) + 1
            t["dropped"] += len(r["dropped"])
    print(f"{'kurssi':7}{'tehtäviä':>9}{'ehdokas':>9}{'yhden yrityksen':>17}{'pudotettu':>11}   ehdokkaita perheittäin")
    sums = [0, 0, 0, 0]
    for c in sorted(total):
        t = total[c]; sums = [sums[0] + t["tasks"], sums[1] + t["with"], sums[2] + t["A"], sums[3] + t["dropped"]]
        print(f"{c:7}{t['tasks']:>9}{t['with']:>9}{t['A']:>17}{t['dropped']:>11}   " + ", ".join(f"{k} {v}" for k, v in sorted(t["fam"].items())))
    print(f"{'yht.':7}{sums[0]:>9}{sums[1]:>9}{sums[2]:>17}{sums[3]:>11}")
    return total


def check():
    fails = 0
    def expect(name, ok, detail=""):
        nonlocal fails
        print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  {detail}")); fails += not ok
    r = lesson_candidates("FY3", "fy3-4", {"fy3-4-L1-01": "Pa"})["fy3-4-L1-01"]
    got = {c["id"]: c for c in r["wrong"]}
    expect("fy3-4-L1-01: answer 2400", abs(r["answer"] - 2400) < 1e-6, r["answer"])
    expect("fy3-4-L1-01: kerto-jako 216, level A, one attempt", "kerto-jako" in got and abs(got["kerto-jako"]["v"] - 216) < 1e-6 and got["kerto-jako"]["need"] == 1, got)
    expect("fy3-4-L1-01: kaanteinen 0,000417 (A/F), one attempt", "kaanteinen" in got and abs(got["kaanteinen"]["v"] - 1 / 2400) < 1e-9, got)
    expect("page data of the pilot", page_data("fy3-4-L1-01", "Pa") == '[{"id":"kerto-jako","v":216,"n":1},{"id":"kaanteinen","v":0.000416667,"n":1}]', page_data("fy3-4-L1-01", "Pa"))
    expect("no data-wrong outside the pilot", page_data("fy3-4-L1-02") == "")
    return fails


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "report": report(sys.argv[sys.argv.index("--course") + 1] if "--course" in sys.argv else None)
    elif cmd == "show":
        eid = sys.argv[2]; m = re.match(r"(fy\d+)-(\d+)", eid); course = m.group(1).upper(); lid = f"{m.group(1)}-{m.group(2)}"
        print(json.dumps(lesson_candidates(course, lid).get(eid), ensure_ascii=False, indent=1))
    elif cmd == "check": sys.exit(1 if check() else 0)
    else: print(__doc__); sys.exit(2)
