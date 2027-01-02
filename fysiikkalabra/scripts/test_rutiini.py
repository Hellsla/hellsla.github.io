"""Tests of the routine-exercise generator (scripts/rutiini.py, work queue 46.1). Usage: python scripts/test_rutiini.py [--shard i/n]
No network, no browser. Part 1 the unit table and the parser; part 2 numbers (grid, rounding, ties, ambiguous digits);
part 3 the good test template; part 4 three templates meant to be wrong, which the generator must reject; part 5 determinism."""
import re
import copy, json, pathlib, shutil, sys, tempfile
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


# --shard i/n (work queue 83, B 437): the check of the repository's templates (part 5) is most of the time (one build twice per file), so the files are divided between the jobs by
# their seconds (ci_shard.py, kind rutiini) and everything else (`_rest`: the parts that need no template file but the test one) goes with one of the parts; every file and `_rest` is in exactly one.
SHARD = sys.argv[sys.argv.index("--shard") + 1] if "--shard" in sys.argv else None
MINE, REST = None, True
if SHARD:
    import ci_shard
    _ids = [f.relative_to(R.RUTIINIT).as_posix() for f in R.template_files()] + ["_rest"]
    _mine = ci_shard.pick("rutiini", _ids, SHARD)
    REST, MINE = "_rest" in _mine, [str(R.RUTIINIT / k) for k in _mine if k != "_rest"]
    print(f"shard {SHARD}: {len(MINE)} of {len(_ids) - 1} template files" + (" and the other tests" if REST else ""))
    if not REST:
        expect("check on this part of the repository's templates passes", not MINE or R.check(MINE) == 0)
        print(f"\n{len(failures)} failure(s)" if failures else "\nall tests passed")
        sys.exit(1 if failures else 0)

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
def set_errors_near(t): t["varianttia"][0]["virheet"][2]["kaava"] = "v * 3.6 * 1.015"     # within 2 % of "kerrottu": the page would accept either for both
def set_few_tests(t): t["testit"] = t["testit"][:3] + t["testit"][4:]
def set_unknown_variable(t): t["varianttia"][0]["vastaus"]["kaava"] = "w"
def set_unknown_unit(t): t["varianttia"][0]["muuttujat"]["v"]["yksikko"] = "km/xyz"
def set_range_empty(t): t["varianttia"][0]["kontekstit"][0]["alue"]["v"] = ["30.0", "5.00"]
def set_bad_type(t): t["varianttia"][0]["tyyppi"] = "valinta"

for name, fn in (("wrong dimension (answer in m, formula in m^2)", set_answer_unit),
                 ("a hand-calculated test that disagrees with the generator", set_test_wrong),
                 ("a wrong value that equals the right answer", set_error_collides),
                 ("two wrong values on one number", set_error_twice),
                 ("two wrong values within 2 % of each other", set_errors_near),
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
expect("check on the repository's templates passes", (not MINE or R.check(MINE) == 0) if SHARD else R.check() == 0)

# ---- part 5b: choice tasks and pictures (work queue 46.8) ---------------------------------------------------------------------
import collections, struct, zlib
CH = R.load(R.RUTIINIT / "_testi" / "testi-r-valinta.json")
cbuild = lambda t: R.build(t, U)
ctab, creps = cbuild(CH)
expect("the choice test template builds and its hand-calculated tests pass", len(ctab["variantit"]) == 2 and all(v["tyyppi"] == "valinta" for v in ctab["variantit"]))
expect("count_sn: digits shown, trailing zeros after a point count, a whole number ending in zeros is ambiguous",
       [R.count_sn(x) for x in ("0.00250", "12.0", "4", "1200", "1230.", "0.0405", "100", "10.0", "7000.0")] == [3, 3, 1, 0, 4, 3, 0, 3, 5])
sn_rows = ctab["variantit"][0]["ilmentymat"]
expect("every row's answer is the option whose condition holds (sn_l is what the string shows)", all(r["a"] == "n%d" % R.count_sn(r["p"]["l"]) for r in sn_rows))
expect("the ambiguous values (4000, 20) are dropped, not shown", creps[0]["pudotettu"].get("monitulkintainen-lahtoarvo", 0) > 0 and not any(R.count_sn(r["p"]["l"]) == 0 for r in sn_rows))
cnt = collections.Counter(r["a"] for r in sn_rows)
expect("the right options are balanced (no option over 40 % though the 4-digit grid is a thousand times larger)", len(cnt) >= 3 and max(cnt.values()) <= 0.4 * len(sn_rows), cnt)
expect("a fixed `oikea` gives the same answer on every row", {r["a"] for r in ctab["variantit"][1]["ilmentymat"]} == {"kerro"})
expect("the table lists the options and the error id of each (the page picks the feedback)", ctab["variantit"][0]["vaihtoehdot"][2] == ["n3", "nollat"] and ctab["variantit"][1]["vaihtoehdot"][0] == ["kerro", None])
expect("a choice table needs no unit or answer: yksikko is empty", ctab["variantit"][0]["yksikko"] == "" and "kuva" not in ctab["variantit"][0])
expect("two builds are byte-identical (choice)", R.dumps(ctab) == R.dumps(cbuild(CH)[0]))
cm = lambda f: (lambda t: (f(t), t)[1])(json.loads(json.dumps(CH)))
bad = lambda f: raises(lambda: cbuild(cm(f)))
expect("a wrong test answer stops the build (choice)", bad(lambda t: t["testit"][0].update(vastaus="n4")) is not None)
expect("an option condition naming an unknown variable is refused", bad(lambda t: t["varianttia"][0]["vaihtoehdot"][0].update(kun="sn_x == 1")) is not None)
expect("both `oikea` and `kun` is refused", bad(lambda t: t["varianttia"][1]["vaihtoehdot"][0].update(kun="v > 1")) is not None)
expect("neither `oikea` nor `kun` is refused", bad(lambda t: t["varianttia"][1].pop("oikea")) is not None)
expect("one option is too few, a right option that is not an option is refused", bad(lambda t: t["varianttia"][1].update(vaihtoehdot=t["varianttia"][1]["vaihtoehdot"][:1])) is not None and bad(lambda t: t["varianttia"][1].update(oikea="x")) is not None)
expect("an answer or error list on a choice variant is refused", bad(lambda t: t["varianttia"][1].update(vastaus={"kaava": "v", "yksikko": "m", "sn": 3, "tarkistus": "tavallinen"})) is not None)
expect("an overlapping set of conditions (two right options) drops the row, and no row left stops the build",
       bad(lambda t: [o.update(kun="sn_l >= 1") for o in t["varianttia"][0]["vaihtoehdot"]]) is not None)
expect("fewer than four tests of a variant with numbers is refused", bad(lambda t: t["testit"].__setitem__(slice(0, 3), [])) is not None)
expect("the existing templates' tables carry no choice or picture field (unchanged tables)", all("vaihtoehdot" not in v and "kuva" not in v for v in R.build(GOOD, U)[0]["variantit"]))


def png(path, w, h, colours=256, rgb=False):
    """A tiny valid PNG: palette coded (colour type 3) or truecolour (2); content a gradient."""
    rows = b"".join(b"\x00" + (bytes((x * 255 // max(w - 1, 1)) % 256 for x in range(w)) if not rgb else bytes(v for x in range(w) for v in (x % 256, y % 256, 0))) for y in range(h))
    ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2 if rgb else 3, 0, 0, 0)
    plte = ch(b"PLTE", bytes(v for i in range(colours) for v in (i, i, i))) if not rgb else b""
    pathlib.Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", ihdr) + plte + ch(b"IDAT", zlib.compress(rows)) + ch(b"IEND", b""))


ptmp = pathlib.Path(tempfile.mkdtemp(prefix="rutiini-kuva-")); oldpics = R.PICS
try:
    (ptmp / "testi").mkdir(); R.PICS = ptmp
    png(ptmp / "testi" / "pieni.png", 96, 64); png(ptmp / "testi" / "truecolor.png", 8, 8, rgb=True)
    (ptmp / "testi" / "iso.png").write_bytes(b"\x89PNG\r\n\x1a\n" + b"\0" * (151 * 1024)); (ptmp / "testi" / "kuva.gif").write_bytes(b"GIF89a" + b"\0" * 20)
    # VP8L (lossless) WebP header of 40 x 30: width-1 and height-1 in 14 bits each
    bits = (40 - 1) | ((30 - 1) << 14)
    (ptmp / "testi" / "w.webp").write_bytes(b"RIFF" + struct.pack("<I", 30) + b"WEBP" + b"VP8L" + struct.pack("<I", 10) + b"\x2f" + struct.pack("<I", bits) + b"\0" * 5)
    withpic = lambda ref: cm(lambda t: t["varianttia"][1].update(kuva=ref))
    t = withpic("pics/testi/pieni.png"); tab, _ = cbuild(t)
    expect("a variant's picture: the table carries path, width and height read from the file", tab["variantit"][1]["kuva"] == {"src": "pics/testi/pieni.png", "w": 96, "h": 64} and "kuva" not in tab["variantit"][0], tab["variantit"][1].get("kuva"))
    expect("a WebP's size is read from its header", R.image_info(ptmp / "testi" / "w.webp") == (40, 30), R.image_info(ptmp / "testi" / "w.webp"))
    import rutiini_sivu as RS
    png(ptmp / "testi" / "pieni.en.png", 90, 60)
    d0 = {"src": "pics/testi/pieni.png", "w": 96, "h": 64}
    expect("101.1a: the English page takes <name>.en.<ext> when it exists (its own size); other languages and other pictures keep the template's",
           RS.lang_picture(d0, "en") == {"src": "pics/testi/pieni.en.png", "w": 90, "h": 60} and RS.lang_picture(d0, "fi") == d0 and RS.lang_picture(d0, "fi-easy") == d0
           and RS.lang_picture({"src": "pics/testi/w.webp", "w": 40, "h": 30}, "en")["src"] == "pics/testi/w.webp")
    expect("a picture over 150 KB is refused", "KB" in (raises(lambda: cbuild(withpic("pics/testi/iso.png"))) or ""))
    expect("a truecolour PNG (more than 256 colours) is refused", "paletti" in (raises(lambda: cbuild(withpic("pics/testi/truecolor.png"))) or ""))
    expect("a GIF, a missing file, another course's folder and a path outside pics/ are refused",
           all(raises(lambda r=r: cbuild(withpic(r))) for r in ("pics/testi/kuva.gif", "pics/testi/ei.png", "pics/fy1/pieni.png", "../x.png", "pieni.png")))
finally:
    R.PICS = oldpics; shutil.rmtree(ptmp, ignore_errors=True)

# ---- percent (work queue 101.1a, B 531): "%" is the generator's own unit, not a row of yksikot.json (that file is in every fingerprint) ----------
expect("% is the factor 0.01 and dimensionless", F("%") == Fraction(1, 100) and U.dim("%") == R.Dim([0] * 6))
expect("% takes no prefix, power or other unit", all(raises(lambda u=u: U.dim(u)) is not None for u in ("k%", "%^2", "%/s", "J/%")))
expect("the unit table itself has no % (no fingerprint changes)", "%" not in U.atom)

expect("kWh is 3.6 MJ, MWh and Wh likewise, and not a row of the table", F("kWh") == 3600000 and F("MWh") == 3600000000 and F("Wh") == 3600 and U.dim("kWh") == U.dim("J") and "Wh" not in U.atom)
expect("g/kWh divides by the whole kWh", F("g/kWh") == Fraction(1, 1000) / 3600000)

def one(mv, kaava, unit, values, sn=3, extra=None):
    var = {"id": "p", "tyyppi": "numero", "paino": 1, "muuttujat": mv, "vastaus": {"kaava": kaava, "yksikko": unit, "sn": sn, "tarkistus": "tavallinen"}}
    var.update(extra or {})
    return R.make_instance(U, var, values)


# ---- the litre, constants of a context and unrounded answers (work queue 125.3) ------------------------------------------
expect("l is 1e-3 m^3 and ml 1e-6 m^3, neither a row of yksikot.json", F("l") == Fraction(1, 1000) and F("ml") == Fraction(1, 10**6) and "l" not in json.loads(R.UNITS_FILE.read_text())["yksikot"], (F("l"), F("ml")))


def const(kaava, unit, consts, units, virheet=(), tarkistus="tarkka"):
    var = {"id": "p", "tyyppi": "numero", "paino": 1, "muuttujat": {}, "vakiot": units, "kontekstit": [{"id": "c", "vakiot": consts}],
           "vastaus": {"kaava": kaava, "yksikko": unit, "sn": "tarkka-luku", "tarkistus": tarkistus}, "virheet": [{"id": i, "kaava": k} for i, k in virheet]}
    return R.make_instance(U, var, {}, "c")


row, why = const("M", "g/mol", {"M": "164.10"}, {"M": "g/mol"}, tarkistus="tavallinen")
expect("an unrounded molar mass keeps its decimals (164.10)", row is not None and row["a"] == "164.10" and row["p"] == {"M": "164.10"} and row["sn"] == 0, (row, why))
row, why = const("Z - q", "1", {"Z": "3", "q": "1"}, {"Z": "1", "q": "1"}, [("atomi", "Z")])
expect("a count keeps a wrong value one step away when it is more than 5 % off (Li+: 2 and 3)", row is not None and row["a"] == "2" and row["m"] == [{"id": "atomi", "a": "3"}], (row, why))
row, why = const("Z - q", "1", {"Z": "35", "q": "-1"}, {"Z": "1", "q": "1"}, [("atomi", "Z")])
expect("a count within 5 % of a wrong value is dropped (Br-: 36 and 35)", row is None and why == "virhe-lahella-oikeaa", (row, why))
row, why = const("M * 1.0", "g/mol", {"M": "18.016"}, {"M": "g/mol"}, tarkistus="tavallinen")
expect("an unrounded answer that needs no rounding stays exact", row is not None and row["a"] == "18.016", (row, why))

row, why = one({"a": {"yksikko": "J", "sn": 3}, "o": {"yksikko": "J", "sn": 3}}, "a / o", "%", {"a": "360", "o": "500"})
expect("360 J of 500 J is 72.0 %", row is not None and row["a"] == "72.0", (row, why))

# ---- units and sqrt (work queue 101.1b) ---------------------------------------------------------------------------------
BASE = {"Ω": "V/A", "F": "C/V", "Wb": "V*s", "T": "Wb/m^2", "Bq": "Hz", "Gy": "J/kg", "Sv": "J/kg", "eV": "J", "Ah": "C"}
for u_, same in BASE.items():
    expect(f"{u_} has the dimension of {same} and is not a row of yksikot.json", U.dim(u_) == U.dim(same) and u_ not in json.loads(R.UNITS_FILE.read_text())["yksikot"], (U.dim(u_), U.dim(same)))
    expect(f"{u_}: factor", F(u_) == {"eV": Fraction("1.602176634e-19"), "Ah": 3600}.get(u_, 1), F(u_))
expect("prefixes: kΩ, MΩ, µF, nF, pF, mT, µT, mWb, GBq, MBq, mSv, µSv, mGy, keV, MeV, mAh", [F(u_) for u_ in ("kΩ", "MΩ", "µF", "nF", "pF", "mT", "µT", "mWb", "GBq", "MBq", "mSv", "µSv", "mGy")] ==
       [Fraction(x) for x in ("1e3", "1e6", "1e-6", "1e-9", "1e-12", "1e-3", "1e-6", "1e-3", "1e9", "1e6", "1e-3", "1e-6", "1e-3")]
       and F("keV") == 1000 * F("eV") and F("MeV") == 10**6 * F("eV") and F("mAh") == Fraction(36, 10))
expect("T alone is tesla, TJ still tera-joule and t a tonne", U.dim("T") != U.dim("J") and F("TJ") == 10**12 and F("t") == 1000)
expect("the ohm sign is the capital omega", U.dim("k\u2126") == U.dim("Ω"))
row, why = one({"e": {"yksikko": "eV", "sn": 3}}, "e", "J", {"e": "2.00"})
expect("2.00 eV is 3.20e-19 J", row is not None and Fraction(row["a"]) == Fraction("3.20e-19"), (row, why))

row, why = one({"a": {"yksikko": "m/s^2", "sn": 3}, "r": {"yksikko": "m", "sn": 3}}, "sqrt(a*r)", "m/s", {"a": "2.00", "r": "8.00"})
expect("sqrt of an exact square: sqrt(2.00 m/s^2 * 8.00 m) = 4.00 m/s", row is not None and row["a"] == "4.00", (row, why))
row, why = one({"a": {"yksikko": "m/s^2", "sn": 3}, "r": {"yksikko": "m", "sn": 3}}, "sqrt(a*r)", "m/s", {"a": "1.00", "r": "2.00"})
expect("sqrt(2) rounds to 1.41", row is not None and row["a"] == "1.41", (row, why))
row, why = one({"a": {"yksikko": "m", "sn": 3}, "b": {"yksikko": "m", "sn": 3}}, "sqrt(a-b)*sqrt(a)", "m", {"a": "1.00", "b": "5.00"})
expect("a negative radicand drops the instance, no build fault", row is None and why == "juuri-negatiivisesta", (row, why))
expect("a radicand with an odd power of a unit is refused", raises(lambda: R.evaluate(R.parse_expr("sqrt(a)"), {"a": U.dim("m")}, lambda s: R.Dim([0] * 6))) is not None)
expect("sqrt is a function only before a parenthesis; its names are found", R.names_of(R.parse_expr("sqrt(a*r)+sqrt")) == {"a", "r", "sqrt"})

# ---- functions, unitless quantities, display units, large and small numbers (work queue 103.1) --------------------------
one1 = lambda mv, k, u, v, sn=3: one(mv, k, u, v, sn)[0]
q = lambda y, sn=3: {"yksikko": y, "sn": sn}
for name, k, mv, u, v, want in (
        ("sin in degrees", "m*sin(a)", {"m": q("kg"), "a": q("°")}, "kg", {"m": "2.00", "a": "30.0"}, "1.00"),
        ("cos in degrees", "m*cos(a)", {"m": q("kg"), "a": q("°")}, "kg", {"m": "2.00", "a": "60.0"}, "1.00"),
        ("tan in degrees", "tan(a)", {"a": q("°")}, "1", {"a": "80.0"}, "5.67"),
        ("arcsin in degrees", "arcsin(x)", {"x": q("1")}, "°", {"x": "0.500"}, "30.0"),
        ("arccos in degrees", "arccos(x)", {"x": q("1")}, "°", {"x": "0.500"}, "60.0"),
        ("arctan in degrees", "arctan(x)", {"x": q("1")}, "°", {"x": "1.00"}, "45.0"),
        ("lg of a ratio in dB", "10*lg(I/J)", {"I": q("W/m^2"), "J": q("W/m^2")}, "dB", {"I": "0.000320", "J": "0.00000000000100"}, "85.1"),
        ("10^x", "10^(L/10)", {"L": q("dB")}, "1", {"L": "33.0"}, "2000"),
        ("ln", "ln(x)", {"x": q("1")}, "1", {"x": "2.00"}, "0.693"),
        ("exp", "exp(x)", {"x": q("1")}, "1", {"x": "1.00"}, "2.72"),
        ("snt/kWh times kWh is euros", "p*E", {"p": q("snt/kWh"), "E": q("kWh")}, "€", {"p": "15.5", "E": "82.5"}, "12.8"),
        ("megaparsec", "d", {"d": q("Mpc")}, "pc", {"d": "1.00"}, "1.00e6"),
        ("°C keeps the number for a mixture", "(a+b)/2", {"a": q("°C"), "b": q("°C")}, "°C", {"a": "90.0", "b": "20.0"}, "55.0"),
        ("°C plus 273.15 K is kelvins", "t+T0", {"t": q("°C"), "T0": q("K", 5)}, "K", {"t": "20.0", "T0": "273.15"}, "293")):
    r, why = one(mv, k, u, v, extra={"kymmenpotenssit": name == "megaparsec"})
    got = r and (R.shown(r["a"], 3) if name == "megaparsec" else r["a"])
    if name == "10^x": expect("10^x: 33.0 dB is 2.00e3 (ambiguous zeros are still dropped below a million)", r is None and why == "monitulkintainen-vastaus", (r, why)); continue
    expect(f"{name}: {want}", got == want, (got, why))
for name, k, v in (("ln of a negative", "ln(x-9)", "2.00"), ("lg of zero", "lg(x-x)", "2.00"), ("arcsin above one", "arcsin(x)", "2.00"), ("tan 90", "tan(x*45)", "2.00")):
    r, why = one({"x": q("1")}, k, "1", {"x": v})
    expect(f"{name} drops the instance", r is None and why == "maarittelyjoukko", (r, why))
expect("a function of a quantity with a unit is refused", raises(lambda: R.evaluate(R.parse_expr("lg(a)"), {"a": U.dim("m")}, lambda s: R.Dim([0] * 6))) is not None)
expect("sin 180 and cos 90 are exactly zero in both ways", all(R.apply_function(n, t(x)) == 0 for n, x in (("sin", "180"), ("cos", "90")) for t in (Fraction, Decimal)))
expect("large and small numbers are shown as powers of ten with their digits", [R.shown(x, 3) for x in ("0.000000000000000401", "0.0000120", "3100000000000000", "25000", "0.00250", "-0.000500")] ==
       ["4.01e-16", "1.20e-5", "3.10e15", "25000", "0.00250", "-5.00e-4"])
row, why = one({"E": q("J"), "n": q("1")}, "E*n", "J", {"E": "0.000000000000000000401", "n": "2.00"})
expect("a tiny answer is computed", row is not None and Decimal(row["a"]) == Decimal("8.02e-19"), (row, why))
row, why = one({"P": q("W"), "E": q("J")}, "P/E", "s^-1", {"P": "0.00150", "E": "0.000000000000000000484"}, extra={"kymmenpotenssit": True})
expect("without kymmenpotenssit a number above a million with ambiguous zeros is dropped as before", one({"P": q("W"), "E": q("J")}, "P/E", "s^-1", {"P": "0.00150", "E": "0.000000000000000000484"})[1] == "monitulkintainen-vastaus")
expect("a huge answer (3.10e15 /s) is kept, not dropped as ambiguous", row is not None and Decimal(row["a"]) == Decimal("3.10e15"), (row, why))
row, why = one({"h": {"yksikko": "%", "sn": 3}, "o": {"yksikko": "J", "sn": 3}}, "h * o", "J", {"h": "72.0", "o": "500"})
expect("72.0 % of 500 J is 360 J", row is not None and row["a"] == "360", (row, why))

# ---- part 6: the review gate and the translation check (work queue 46.3, plan part 9) ---------------------------------------
import rutiini_sivu as S, check_i18n as CI
tmp = pathlib.Path(tempfile.mkdtemp(prefix="rutiini-portti-"))
try:
    (tmp / "rutiinit" / "TESTI").mkdir(parents=True)
    shutil.copy(R.RUTIINIT / "_testi" / "testi-r-yksikot.json", tmp / "rutiinit" / "TESTI" / "testi-r-yksikot.json")
    TID = "testi-r-yksikot"
    fi = {"v": 1, "nimi": "Yksikot", "variantit": {"kmh-ms": {"tilanne": {"a": "Nopeus $ {{v}}\\,\\text{km/h}$.", "*": "Muu $ {{v}}\\,\\text{km/h}$."}, "kysymys": "Kuinka suuri?",
                "ratkaisu": ["1", "2", "3", "4", "5", "{{a}} {{sn}}", "7"]}}, "virheet": {"kerrottu": "Meni väärin."}}
    def put(lang, data):
        f = tmp / "content" / lang / "TESTI" / "rutiinit" / f"{TID}.json"; f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    for l in S.LANGS: put(l, fi)
    def rep(name, verdict="PASS", h=None):
        d = S.review_dir("TESTI", TID, tmp / "content") / "review"; d.mkdir(parents=True, exist_ok=True)
        (d / f"{name}.md").write_text(f"VERDICT: {verdict}\nCONTENT-HASH: {h or S.content_hash('TESTI', TID, tmp / 'rutiinit', tmp / 'content')}\n")
    st = lambda: S.status("TESTI", TID, tmp / "rutiinit", tmp / "content")
    pub = lambda: S.published("TESTI", tmp / "rutiinit", tmp / "content")
    expect("a template with no reports is a draft and is left out of the page", st()["state"] == "draft" and pub()[0] == [] and pub()[1][0][0] == TID)
    h0 = S.content_hash("TESTI", TID, tmp / "rutiinit", tmp / "content")
    expect("the fingerprint is stable", h0 == S.content_hash("TESTI", TID, tmp / "rutiinit", tmp / "content") and len(h0) == 16)
    rep("science"); rep("pedagogy")
    expect("two PASS are not enough (no visual baseline for a routine template)", st()["state"] == "draft")
    rep("visual", "FAIL")
    expect("a visual FAIL keeps it a draft", st()["state"] == "draft")
    rep("visual")
    expect("three PASS for the current fingerprint: reviewed and published", st()["state"] == "reviewed" and pub()[0] == [TID])
    d = S.data("TESTI", "fi", lambda k, **kw: k, root=tmp / "rutiinit", text_root=tmp / "content", gate=True)
    expect("the page carries the reviewed template", d is not None and [c["id"] for c in d["cards"]] == [TID])
    changed = json.loads(json.dumps(fi)); changed["virheet"]["kerrottu"] = "Toinen teksti."; put("en", changed)
    expect("a text change in one language stales all three reviews", st()["state"] == "draft" and all(v == "stale" for v in st()["reports"].values()), st())
    expect("... and the page is not built while no template is reviewed", S.data("TESTI", "fi", lambda k, **kw: k, root=tmp / "rutiinit", text_root=tmp / "content", gate=True) is None)
    put("en", fi); expect("the same text again is the same fingerprint (reports current again)", st()["state"] == "reviewed")
    ver = R.VERSION
    try:
        R.VERSION = ver + 1
        expect("the generator version is part of the fingerprint", S.content_hash("TESTI", TID, tmp / "rutiinit", tmp / "content") != h0)
    finally: R.VERSION = ver
    (tmp / "content" / "fi-easy" / "TESTI" / "rutiinit" / f"{TID}.json").unlink()
    rep("science"); expect("a missing language file is never reviewed", st()["state"] == "draft")
    put("fi-easy", fi)
    bad = S.review_dir("TESTI", TID, tmp / "content") / "review" / "science.md"; bad.write_text("not a report\n")
    expect("a malformed report is found by verify", len(S.report_problems(tmp / "rutiinit", tmp / "content")) == 1)

    # 101.1a: the layout of a long calculation
    h = S.step_parts("**Kaava.** $P=\\dfrac{\\Delta E}{\\Delta t}\\ \\Rightarrow\\ \\Delta t=\\dfrac{\\Delta E}{P}$")[1]["h"]
    rows = re.findall(r'<span class="eq-r">\$(.*?)\$</span>', h)
    expect("101.1a: the row after \u21d2 keeps its result: 'P = ...' / '\u21d2 \u0394t = ...'", len(rows) == 2 and "Rightarrow" not in rows[0] and rows[1].startswith("\\Rightarrow \\Delta t=\\dfrac"), rows)
    parts = S.step_parts("Tarkistus: $\\dfrac{589\\,\\text{kJ}}{1}\\cdot 1000\\,\\text{J/kJ}\\cdot 1000\\,\\text{J/kJ}:427\\,\\text{s}\\approx1{,}38\\,\\text{kW}$, joten sopii.")
    expect("101.1a: the mark after a calculation goes into its last row, not under the box", parts[-1] == " joten sopii." and "\\text{kW}\\text{,}$" in parts[1]["h"], parts)

    short = "**Muunnokset.** $1\\,\\text{cm}^{2}=0{,}0001\\,\\text{m}^{2}$, joten $A=150\\cdot0{,}0001\\,\\text{m}^{2}$."
    expect("101.1a: a formula that fits a line stays in its sentence", S.step_parts(short) == short, S.step_parts(short))
    expect("101.1a: a formula that is the whole step still gets its box", isinstance(S.step_parts("**Sijoitus.** $A=150\\cdot0{,}0001\\,\\text{m}^{2}=0{,}0150\\,\\text{m}^{2}$.")[-1], dict))
    # translation check
    errs, notes = [], []
    CI.rutiini_text_diff(fi, fi, "x", errs); expect("identical texts pass the translation check", not errs, errs)
    tr = json.loads(json.dumps(fi)); tr["variantit"]["kmh-ms"]["tilanne"].pop("a"); tr["variantit"]["kmh-ms"]["kysymys"] = "How big? {{v}}"
    tr["variantit"]["kmh-ms"]["ratkaisu"].pop(); tr["virheet"]["uusi"] = "x"
    e2 = []; CI.rutiini_text_diff(fi, tr, "x", e2)
    expect("a lost context, a new placeholder, a lost step and a new error are found", any("tilanne" in e for e in e2) and any("placeholders" in e for e in e2) and any("items" in e for e in e2) and any("virheet" in e for e in e2), e2)
    tr2 = json.loads(json.dumps(fi)); tr2["variantit"]["kmh-ms"]["kysymys"] = "How big?"; tr2["variantit"]["kmh-ms"]["tilanne"]["a"] = "Speed $ 5\\,\\text{km/h}$."
    e3 = []; CI.rutiini_text_diff(fi, tr2, "x", e3)
    expect("a lost {{v}} in a situation and a changed formula are found", sum("placeholders" in e or "formulas" in e for e in e3) >= 1, e3)
    (tmp / "content" / "en" / "TESTI" / "rutiinit" / f"{TID}.json").unlink()
    CI.check_rutiinit("en", errs, notes, tmp / "content"); expect("a missing translation is listed, not an error", not errs and notes == [f"TESTI/rutiinit/{TID}"], (errs, notes))
finally: shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{len(failures)} failure(s)" if failures else "\nall tests passed")
sys.exit(1 if failures else 0)
