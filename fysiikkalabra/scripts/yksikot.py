"""Unit strings of the numeric tasks, and which of them a small unit table can read (work queue 88.1a, 2026-12-13).
Usage: python scripts/yksikot.py report [--json]

Read-only. It changes no file and no page. It collects every distinct `unit` string of the numeric tasks whose answer is a number
(exercises.json of every Finnish lesson, 218 strings: the 217 the plan 88.1 counts and mol/l of ke1-8; the numeric activities of inquiry.json are listed
after them), and tries to read each string with the PROPOSED table of 88.1b: SI base units, the derived units (N, J, W, Pa, V, Ω, C,
Hz, T, Wb, F, eV, Wh, l, h, min, ...), the prefixes p ... T, products and quotients (m/s², kg·m/s, J/(kg·K), N m), and a leading power of
ten (10⁻⁶ 1/K). A string it reads is a dimension (exponents of m, kg, s, A, K, mol, cd, rad) and a factor to SI.
The report names every string it cannot read (counts such as `kertaa`, `kpl`, `€`, the empty unit, `dB`): the safety valve of 88.1b
turns the unit check off for exactly those tasks, so they behave as today.

The table here is the proposal that 88.1b's `flUnit` is checked against; changing it changes no behaviour of the site."""
import json, math, pathlib, re, sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT

DIMS = ("m", "kg", "s", "A", "K", "mol", "cd", "rad")


def _d(**kw):
    return tuple(kw.get(k, 0) for k in DIMS)


def _mul(a, b, s=1):
    return tuple(x + s * y for x, y in zip(a, b))


NONE = _d()
# symbol -> (dimension, factor to the SI unit); prefixes are tried only on symbols with `PREFIXABLE`
SYMBOLS = {
    "m": (_d(m=1), 1), "g": (_d(kg=1), 1e-3), "s": (_d(s=1), 1), "A": (_d(A=1), 1), "K": (_d(K=1), 1), "mol": (_d(mol=1), 1),
    "N": (_d(kg=1, m=1, s=-2), 1), "J": (_d(kg=1, m=2, s=-2), 1), "W": (_d(kg=1, m=2, s=-3), 1), "Pa": (_d(kg=1, m=-1, s=-2), 1),
    "V": (_d(kg=1, m=2, s=-3, A=-1), 1), "Ω": (_d(kg=1, m=2, s=-3, A=-2), 1), "C": (_d(A=1, s=1), 1), "Hz": (_d(s=-1), 1),
    "T": (_d(kg=1, s=-2, A=-1), 1), "Wb": (_d(kg=1, m=2, s=-2, A=-1), 1), "F": (_d(kg=-1, m=-2, s=4, A=2), 1),
    "H": (_d(kg=1, m=2, s=-2, A=-2), 1), "S": (_d(kg=-1, m=-2, s=3, A=2), 1),
    "Bq": (_d(s=-1), 1), "Gy": (_d(m=2, s=-2), 1), "Sv": (_d(m=2, s=-2), 1), "lx": (_d(cd=1, m=-2), 1),
    "eV": (_d(kg=1, m=2, s=-2), 1.602176634e-19), "Wh": (_d(kg=1, m=2, s=-2), 3600.0), "Ah": (_d(A=1, s=1), 3600.0),
    "l": (_d(m=3), 1e-3), "L": (_d(m=3), 1e-3), "bar": (_d(kg=1, m=-1, s=-2), 1e5),
    "u": (_d(kg=1), 1.66053906660e-27), "pc": (_d(m=1), 3.0856775814913673e16), "AU": (_d(m=1), 1.495978707e11),
    "rad": (_d(rad=1), 1), "mmHg": (_d(kg=1, m=-1, s=-2), 133.322387415),
}
PREFIXABLE = {"m", "g", "s", "A", "K", "mol", "N", "J", "W", "Pa", "V", "Ω", "C", "Hz", "T", "Wb", "F", "H", "S", "Bq", "Gy", "Sv", "lx",
              "eV", "Wh", "Ah", "l", "L", "bar", "pc", "u", "rad"}
PREFIX = {"p": 1e-12, "n": 1e-9, "µ": 1e-6, "μ": 1e-6, "m": 1e-3, "c": 1e-2, "d": 1e-1, "k": 1e3, "M": 1e6, "G": 1e9, "T": 1e12, "P": 1e15}
# whole units that are not a prefix + symbol
EXACT = {
    "min": (_d(s=1), 60.0), "h": (_d(s=1), 3600.0), "d": (_d(s=1), 86400.0), "vrk": (_d(s=1), 86400.0), "a": (_d(s=1), 31557600.0),
    "t": (_d(kg=1), 1000.0), "ha": (_d(m=2), 1e4), "°": (_d(rad=1), math.pi / 180), "%": (NONE, 0.01), "ppm": (NONE, 1e-6),
    "Nm": (_d(kg=1, m=2, s=-2), 1), "kt": (_d(kg=1), 1e6), "Mpc": (_d(m=1), 3.0856775814913673e22),
}
# a temperature on the Celsius scale: the same dimension as K, but an offset, so 88.1b must treat it as its own case
OFFSET = {"°C", "℃"}
SUPER = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")


def _atom(a):
    """symbol, optionally with a prefix -> (dim, factor), or None."""
    if a in OFFSET:
        return SYMBOLS["K"]          # inside a product (J/(kg·°C)): a temperature difference, as large as a kelvin
    if a in EXACT:
        return EXACT[a]
    if a in SYMBOLS:
        return SYMBOLS[a]
    if len(a) > 1 and a[0] in PREFIX and a[1:] in PREFIXABLE:
        d, f = SYMBOLS[a[1:]]
        return d, f * PREFIX[a[0]]
    if len(a) > 1 and a[0] in PREFIX and a[1:] in EXACT and a[1:] in ("t",):
        d, f = EXACT[a[1:]]
        return d, f * PREFIX[a[0]]
    return None


def _term(t):
    """one factor with an optional exponent (m², s⁻¹, m^2, m^-1) or a product written without a separator (Vs, Am) -> (dim, factor)."""
    if t == "1":
        return NONE, 1.0
    m = re.fullmatch(r"([^\d⁰¹²³⁴⁵⁶⁷⁸⁹⁻^]+?)(?:\^?\s*([+\-−]?\d+)|([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+))?", t)
    if not m:
        return None
    sym = m.group(1)
    e = 1
    if m.group(2):
        e = int(m.group(2).replace("−", "-"))
    elif m.group(3):
        e = int(m.group(3).translate(SUPER))
    r = _atom(sym)
    if r is None and len(sym) > 1:          # Vs = V·s, Am = A·m (two symbols written together)
        for i in range(1, len(sym)):
            x, y = _atom(sym[:i]), _atom(sym[i:])
            if x and y and not (sym[:i] in PREFIX and sym[i:] in PREFIXABLE):
                r = (_mul(x[0], y[0]), x[1] * y[1])
                break
    if r is None:
        return None
    return tuple(x * e for x in r[0]), r[1] ** e


def _product(s):
    """a·b/c products with ·, *, spaces and /, left to right; one level of (...) ("J/(kg·K)")."""
    s = s.strip()
    if not s:
        return None
    dim, fac, pos = NONE, 1.0, 0
    for tok in re.finditer(r"([·*/ ]*)(\([^()]*\)|[^·*/ ()]+)", s):
        sep, t = tok.group(1), tok.group(2)
        sign = -1 if "/" in sep else 1
        r = _product(t[1:-1]) if t.startswith("(") else _term(t)
        if r is None:
            return None
        dim, fac = _mul(dim, r[0], sign), fac * (r[1] ** sign)
    return dim, fac


def parse_unit(u):
    """-> ('si', dim, factor) | ('offset', dim, 1) | ('power10', dim, factor) | ('none', None, None) with a reason string last."""
    u0 = (u or "").replace(" ", " ").replace(" ", " ").strip()
    u0 = re.sub(r"(?<![A-Za-z])ohm(?![A-Za-z])", "Ω", u0.replace("\u2126", "Ω"), flags=re.I).rstrip(".").strip()   # ohm for Ω, a full stop after the unit (88.1b: the typed unit)
    if not u0:
        return "empty", None, None
    if u0 in OFFSET:
        return "offset", _d(K=1), 1.0
    m = re.match(r"^(?:·\s*)?10\s*([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\s*[+\-−]?\d+)\s*(.*)$", u0)
    kind, rest, fac10 = "si", u0, 1.0
    if m:
        e = m.group(1).replace("^", "").replace(" ", "").replace("−", "-").translate(SUPER)
        kind, rest, fac10 = "power10", m.group(2), 10.0 ** int(e)
    r = _product(rest) if rest.strip() else (NONE, 1.0)
    if r is None:
        return "unparsed", None, None
    return kind, r[0], r[1] * fac10


def collect():
    """{unit string: count} of the numeric tasks of exercises.json (218: the plan's 217 and mol/l) and of inquiry.json (extra)."""
    def num(a):
        return isinstance(a, (int, float)) and not isinstance(a, bool)
    ex, inq = Counter(), Counter()
    for p in sorted((ROOT / "content" / "fi").glob("*/*/exercises/exercises.json")):
        for lvl in json.loads(p.read_text(encoding="utf-8")).values():
            for t in lvl:
                if num(t.get("answer")):
                    ex[t.get("unit", "")] += 1
    for p in sorted((ROOT / "content" / "fi").glob("*/*/inquiry.json")):
        for a in json.loads(p.read_text(encoding="utf-8")).get("activities", []):
            if a.get("type") == "numeric" and num(a.get("answer")):
                inq[a.get("unit", "")] += 1
    return ex, inq


def summarise(counter):
    rows = []
    for u, n in sorted(counter.items(), key=lambda x: (-x[1], x[0])):
        kind, dim, fac = parse_unit(u)
        rows.append({"unit": u, "tasks": n, "kind": kind, "dim": dict(zip(DIMS, dim)) if dim else None, "factor": fac})
    return rows


def dimstr(dim):
    return "·".join(f"{k}{'' if v == 1 else v}" for k, v in (dim or {}).items() if v) or "1"


def report(as_json=False):
    ex, inq = collect()
    rows, extra = summarise(ex), summarise(Counter({u: n for u, n in inq.items() if u not in ex}))
    tot = sum(r["tasks"] for r in rows)
    stat = {k: [sum(1 for r in rows if r["kind"] == k), sum(r["tasks"] for r in rows if r["kind"] == k)] for k in ("si", "offset", "power10", "unparsed", "empty")}
    out = {"strings": len(rows), "tasks": tot, "by_kind": stat, "rows": rows, "inquiry_only": extra}
    if as_json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return out
    print(f"exercises.json: {len(rows)} distinct unit strings, {tot} numeric tasks (inquiry.json adds {len(extra)} further strings, listed last)")
    names = {"si": "reads as SI or a derived unit (dimension + factor)", "offset": "reads, Celsius scale (offset: a case of its own in 88.1b)",
             "power10": "reads with a leading power of ten (10⁻⁶ 1/K)", "unparsed": "cannot be read (a count, a currency, a word, a logarithmic unit)",
             "empty": "no unit (a bare number)"}
    for k, label in names.items():
        print(f"  {k:9} {stat[k][0]:4} strings {stat[k][1]:5} tasks  {label}")
    ok = stat["si"][0] + stat["offset"][0] + stat["power10"][0]
    print(f"  READ: {ok} of {len(rows)} strings ({sum(stat[k][1] for k in ('si', 'offset', 'power10'))} of {tot} tasks); "
          f"{ok - stat['power10'][0] - stat['offset'][0]} plain SI/derived; not read: {stat['unparsed'][0]} strings + the empty unit")
    for k in ("unparsed", "empty", "offset", "power10", "si"):
        print(f"\n== {k} ==")
        for r in (x for x in rows if x["kind"] == k):
            print(f"{r['unit']!r:28} {r['tasks']:4}  " + ("" if r["kind"] in ("unparsed", "empty") else f"{dimstr(r['dim'])}  × {r['factor']:.6g}"))
    if extra:
        print("\n== only in inquiry.json ==")
        for r in extra:
            print(f"{r['unit']!r:28} {r['tasks']:4}  {r['kind']}")
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] != ["report"]:
        sys.exit(__doc__)
    report("--json" in args)
