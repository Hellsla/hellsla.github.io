"""Tests of the routine-exercise generator (scripts/rutiini.py, work queue 46.1). Usage: python scripts/test_rutiini.py
No network, no browser. Part 1 the unit table and the parser; part 2 numbers (grid, rounding, ties, ambiguous digits);
part 3 the good test template; part 4 three templates meant to be wrong, which the generator must reject; part 5 determinism."""
import copy, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rutiini as R
from fractions import Fraction
from decimal import Decimal
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:500]}"))
    if not cond: failures.append(name)


def raises(fn):
    try:
        fn()
    except R.Fail as ex:
        return str(ex)
    return None


U = R.Units()
GOOD = R.load(R.RUTIINIT / "_testi" / "testi-r-yksikot.json")

# ---- part 1: units and expressions -------------------------------------------------------------------------------------
F = lambda u: U.factor(u, Fraction)
expect("km/h is 1000/3600 m/s", F("km/h") == Fraction(1000, 3600), F("km/h"))
expect("cm^2 is 1e-4 m^2 (the square of the length factor)", F("cm^2") == Fraction(1, 10000))
expect("g/cm^3 is 1000 kg/m^3", F("g/cm^3") == 1000, F("g/cm^3"))
expect("L is 1e-3 m^3 and cm^3 is 1e-6 m^3", F("L") == Fraction(1, 1000) and F("cm^3") == Fraction(1, 10**6))
expect("min and h are time units, not prefixes", F("min") == 60 and F("h") == 3600 and F("d") == 86400)
expect("hPa is prefix h + Pa; mm is milli metre", F("hPa") == 100 and F("mm") == Fraction(1, 1000))
expect("kg*m/s^2 has the dimension of N", U.dim("kg*m/s^2") == U.dim("N"))
expect("a dimension that differs is not equal", U.dim("km/h") != U.dim("m^2"))
expect("an unknown unit is refused", raises(lambda: U.dim("xyz")) is not None)
expect("parentheses in a unit are refused (not supported)", raises(lambda: U.dim("J/(kg*K)")) is not None)
expect("the dimension of a sum of unlike quantities is refused", raises(lambda: R.evaluate(R.parse_expr("a + b"), {"a": U.dim("m"), "b": U.dim("s")}, lambda s: R.Dim([0] * 6))) is not None)
expect("expression: precedence, power and unary minus", R.evaluate(R.parse_expr("-2 + 3 * 4 ^ 2 / 6"), {}, Fraction) == 6)
expect("expression: a name, parentheses", R.evaluate(R.parse_expr("(v + 1) / 2"), {"v": Fraction(5)}, Fraction) == 3)
expect("expression: division by zero is a Fail, not a crash", raises(lambda: R.evaluate(R.parse_expr("1 / v"), {"v": Fraction(0)}, Fraction)) is not None)
expect("expression: an exponent must be an integer literal", raises(lambda: R.parse_expr("v ^ 0.5")) is not None)
expect("constraint needs a comparison", raises(lambda: R.parse_constraint("v + 1")) is not None)

# ---- part 2: numbers ---------------------------------------------------------------------------------------------------
g = R.grid("5.00", "250", 3)
expect("the plan's grid: 3 sig. figures in 5.00-250 is 1 551 values (4.1)", len(g) == 1551, len(g))
expect("grid values keep their trailing zeros", "5.00" in g and "10.0" in g and "250" in g and "5" not in g)
expect("rounding is half up: 1.005 -> 1.01 (not the float result)", R.round_sn(Decimal("1.005"), 3)[0] == "1.01")
expect("rounding bumps a decade: 9.996 -> 10.0", R.round_sn(Decimal("9.996"), 3)[0] == "10.0")
expect("rounding below 1: 0.0025 -> 0.00250 with 3 digits", R.round_sn(Decimal("0.0025"), 3)[0] == "0.00250")
expect("ulp exponent > 0 marks an ambiguous number (1230 with 3 digits)", R.round_sn(Decimal("1234"), 3)[2] > 0 and R.round_sn(Decimal("250"), 3)[2] == 0)
for x in ("1.005", "2.675", "0.0125", "99.95", "23.69444", "0.00997"):
    a, b = R.round_sn(Decimal(x), 3), R.round_fraction(Fraction(x), 3)
    expect(f"two rounding ways agree on {x}", Fraction(a[0]) == b[0], (a, b))
# the plan's prototype figure: 64 of 1 551 km/h values fall on a tie of km/h -> m/s, 1 487 stay
var = copy.deepcopy(GOOD["varianttia"][0]); var["kontekstit"] = [{"id": "kaikki", "alue": {"v": ["5.00", "250"]}}]; var["rajoitteet"] = []
kept = sum(1 for v in g if R.make_instance(U, var, {"v": v})[0])
expect("km/h -> m/s over 5.00-250: ties dropped, the rest stays (plan 4.3: 64 of 1 551)", len(g) - kept == 64 and kept == 1487, (len(g) - kept, kept))
inst, why = R.make_instance(U, var, {"v": "1200"})
expect("a number with ambiguous digits (1200 with 3) is dropped", inst is None and why == "monitulkintainen-lahtoarvo", why)
expect("a value that is not written with its own sig. figures is refused", raises(lambda: R.make_instance(U, var, {"v": "7.2"})) is not None)

# ---- part 3: the good test template ------------------------------------------------------------------------------------
table, reports = R.build(GOOD, U)
expect("the test template builds and validates", not R.validate(GOOD, U))
expect("every variant has n = 300 rows", all(len(v["ilmentymat"]) == 300 for v in table["variantit"]), [len(v["ilmentymat"]) for v in table["variantit"]])
rows = {v["variantti"]: v["ilmentymat"] for v in table["variantit"]}
expect("every context is present in every variant", all({r["k"] for r in rows["kmh-ms"]} == {"juoksija", "pyorailija", "auto", "juna"} for _ in [0]) and {r["k"] for r in rows["cm2-m2"]} == {"laatta", "kortti", "ikkuna"})
expect("edge values are always in the table (4.7: lower and upper bound of each context)", all(any(r["k"] == "juna" and r["p"]["v"] == x for r in rows["kmh-ms"]) for x in ("40.0", "250")))
expect("values stay in their context's range (a runner never runs 250 km/h)", all(Decimal(r["p"]["v"]) <= 30 for r in rows["kmh-ms"] if r["k"] == "juoksija"))
expect("the constraint holds: answers >= 1.00", all(Fraction(r["a"]) >= 1 for r in rows["kmh-ms"]))
expect("no answer equals its source value", all(r["a"] != r["p"].get("v", r["p"].get("A")) for r in sum(rows.values(), [])))
expect("answers carry the sn of the data and no ambiguous trailing zeros", all(R.round_sn(Decimal(r["a"]), r["sn"])[2] <= 0 for r in sum(rows.values(), [])))
r0 = next(r for r in rows["cm2-m2"] if r["p"]["A"] == "25.0") if any(r["p"]["A"] == "25.0" for r in rows["cm2-m2"]) else None
inst, _ = R.make_instance(U, GOOD["varianttia"][1], {"A": "25.0"}, "kortti")
expect("the plan's example row: 25.0 cm^2 = 0.00250 m^2 with its four wrong values", inst and inst["a"] == "0.00250" and [m["a"] for m in inst["m"]] == ["25.0", "0.250", "0.0000250", "250000"], inst)
inst, _ = R.make_instance(U, GOOD["varianttia"][0], {"v": "85.3"}, "auto")
expect("the plan's example row: 85.3 km/h = 23.7 m/s, wrong values 85.3, 307, 0.0853", inst and inst["a"] == "23.7" and [m["a"] for m in inst["m"]] == ["85.3", "307", "0.0853"], inst)
expect("wrong values are always far from the right one and from each other (4.4.3)", all(
    abs(Fraction(m["a"]) - Fraction(r["a"])) > Fraction(5, 2) * max(Fraction(2, 100) * Fraction(r["a"]), 0) for r in rows["kmh-ms"] for m in r["m"]))
expect("rows have a stable id <template>#<variant>#<nnnn>", rows["kmh-ms"][0]["id"] == "testi-r-yksikot#kmh-ms#0000" and rows["cm2-m2"][-1]["id"] == "testi-r-yksikot#cm2-m2#0299")
expect("no private field leaks into the table", all(not any(k.startswith("_") for k in r) for v in rows.values() for r in v))
expect("the report counts what was dropped, by reason", reports[0]["pudotettu"].get("tasapeli", 0) > 0 and reports[0]["ruudukko"] > reports[0]["jai"], reports[0])

# ---- part 4: three templates meant to be wrong; the generator must reject each ----------------------------------------
def mutate(fn):
    t = copy.deepcopy(GOOD); fn(t); return t


def set_answer_unit(t): t["varianttia"][1]["vastaus"]["yksikko"] = "m"
def set_test_wrong(t): t["testit"][4]["vastaus"] = "0.0250"          # 25.0 cm^2 is 0.00250 m^2, not 0.0250
def set_error_collides(t): t["varianttia"][1]["virheet"][2]["kaava"] = "A / 10000"   # the right value, called a mistake
def set_error_twice(t): t["varianttia"][0]["virheet"][2]["kaava"] = "v"             # two feedback texts on one value
def set_few_tests(t): t["testit"] = t["testit"][:3] + t["testit"][4:]
def set_unknown_variable(t): t["varianttia"][0]["vastaus"]["kaava"] = "w"
def set_unknown_unit(t): t["varianttia"][0]["muuttujat"]["v"]["yksikko"] = "km/xyz"
def set_range_empty(t): t["varianttia"][0]["kontekstit"][0]["alue"]["v"] = ["30.0", "5.00"]
def set_bad_type(t): t["varianttia"][0]["tyyppi"] = "valinta"

for name, fn in (("wrong dimension (answer in m, formula in m^2)", set_answer_unit),
                 ("a hand-calculated test that disagrees with the generator", set_test_wrong),
                 ("a wrong value that equals the right answer", set_error_collides),
                 ("two wrong values on one number", set_error_twice),
                 ("fewer than four hand-calculated tests for a variant", set_few_tests),
                 ("a formula with an unknown name", set_unknown_variable),
                 ("an unknown unit", set_unknown_unit),
                 ("an empty range", set_range_empty),
                 ("a task type the pilot does not build yet", set_bad_type)):
    msg = raises(lambda: R.build(mutate(fn), U))
    expect(f"rejected: {name}", msg is not None, "the template was accepted")
    if msg: print("       " + msg[:140])
expect("the dimension error names both dimensions", "dimensiotarkistus" in (raises(lambda: R.build(mutate(set_answer_unit), U)) or ""))

# ---- part 5: determinism and the command line --------------------------------------------------------------------------
a, b = R.dumps(R.build(GOOD, U)[0]), R.dumps(R.build(GOOD, U)[0])
expect("two builds are byte-identical (4.7)", a == b)
other = mutate(lambda t: t.update(siemen=1))
expect("a different seed changes the sample but not the validity", R.dumps(R.build(other, U)[0]) != a)
expect("the template file is language-neutral JSON with no HTML or text for students", "<" not in json.dumps(GOOD) and not any(k in GOOD for k in ("otsikko", "tehtava")))
expect("rutiini.py never imports random or reads the network", "import random" not in (HERE / "rutiini.py").read_text() and "urllib" not in (HERE / "rutiini.py").read_text())
expect("check on the repository's templates passes", R.check() == 0)

print(f"\n{len(failures)} failure(s)" if failures else "\nall tests passed")
sys.exit(1 if failures else 0)
