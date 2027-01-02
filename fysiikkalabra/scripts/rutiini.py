#!/usr/bin/env python3
"""Randomised routine exercises: the generator and its checks (work queue 46.1; plan docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md,
parts 3-5; decisions 1, 4, 5, 13, 14 of B 230). Authoring guide: docs/rutiinit.md.

  python scripts/rutiini.py check [<template file> ...]   every template under rutiinit/ (or the files named): shape, units, dimensions,
                                                          hand-calculated tests, error-value separation, determinism; exit 1 on any failure
  python scripts/rutiini.py build <template> [-o FILE]    the instance table (JSON, language-neutral), N rows per variant (default 300)
  python scripts/rutiini.py review <template>             the review packet: every row, ranges, distributions, dropped counts by reason

Python is the only place the answer is computed (decision 1). The browser (PR 2) draws a row of the table and formats it; it
calculates nothing. The table is generated in CI and never committed (decision 14). No network, no random module: the
sampling uses the template's own integer seed (4.7), so two builds are byte-identical.

Numbers are decimal strings with a point. A value is a grid value: `sn` significant digits within [min, max]. The answer is
computed twice, independently (Decimal and exact Fractions), rounded half up with the sn of the data, and an instance whose
rounding is a tie (or nearer than 1e-6 of one), whose sn would be ambiguous (1200 with 3 digits), or whose wrong-answer values
the page could not tell apart from the right one is dropped and counted (4.2-4.4).
No student data is collected here: this is a build-time tool and writes nothing a browser sends anywhere."""
import math
import argparse, concurrent.futures, functools, itertools, json, multiprocessing, os, pathlib, re, struct, sys
from decimal import Decimal, ROUND_HALF_UP, localcontext
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
RUTIINIT = ROOT / "rutiinit"
UNITS_FILE = RUTIINIT / "yksikot.json"
VERSION = 1                      # generator version: part of the review fingerprint (PR 3)
DEFAULT_N = 300                  # decision 13
CAP = 20000                      # largest grid product that is enumerated; a larger one is sampled with the seed
TIE = Fraction(1, 10**6)         # 4.3: a rounding this near a tie is dropped
SEPARATION = Fraction(5, 2)      # 4.4.3: a wrong value is at least 2.5 acceptance widths from the right one
MIN_PER_VARIANT = 50             # fewer survivors than this means the template is wrong, not that the grid is small
MIN_PER_CONTEXT = 5
MIN_TESTS = 4                    # 4.5: typical, lower bound, upper bound, rounding boundary
TASK_KINDS = ("numero", "valinta")
PICS = ROOT / "assets" / "pics"      # a variant's picture is `pics/<course>/<file>` here (work queue 46.8); a test points this elsewhere
PIC_MAX_BYTES = 150 * 1024
PIC_RE = re.compile(r"^pics/[a-z0-9]+/[A-Za-z0-9._-]+\.(png|webp)$")
MAX_OPTIONS = 6
ID_RE = re.compile(r"^[a-z0-9]+-r-[a-z0-9-]+$")
NAME_RE = re.compile(r"^[a-z][a-zA-Z0-9_]*$|^[A-Za-z]$")


class Fail(Exception):
    """A template or an instance the generator rejects; the message says what."""


# ---- the integer-based generator (4.7) ---------------------------------------------------------------------------------
class Rng:
    def __init__(self, seed):
        self.s = (int(seed) * 2862933555777941757 + 3037000493) % 2**64

    def next(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % 2**64
        return self.s >> 24

    def below(self, n):
        return self.next() % n


def seed_of(seed, *names):
    s = int(seed)
    for name in names:
        for ch in name:
            s = (s * 131 + ord(ch)) % 2**61
    return s


# ---- dimensions: SI exponent vectors that also act as numbers in the expression evaluator -------------------------------
class Dim(tuple):
    def _check(self, o):
        if not isinstance(o, Dim): raise Fail("dimensio: luku ja suure sekoitettu laskussa")
        return o

    def __add__(self, o):
        if self._check(o) != self: raise Fail(f"dimensio: eri dimensioiden yhteen- tai vähennyslasku ({tuple(self)} ja {tuple(o)})")
        return self
    __sub__ = __add__

    def __mul__(self, o): return Dim(a + b for a, b in zip(self, self._check(o)))
    def __truediv__(self, o): return Dim(a - b for a, b in zip(self, self._check(o)))
    def __pow__(self, n): return Dim(a * n for a in self)
    def __neg__(self): return self


def dimension_name(d, names):
    parts = [f"{n}^{e}" for n, e in zip(names, d) if e]
    return " ".join(parts) or "1"


# ---- expressions: + - * / ^ (integer power), parentheses, numbers, names; one parser, three number domains -------------
TOKEN = re.compile(r"\s*(?:(\d+\.?\d*|\.\d+)|([A-Za-z_][A-Za-z_0-9]*)|(>=|<=|==|!=|[-+*/^()<>]))")


def tokenize(text):
    pos, out = 0, []
    text = text.strip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m: raise Fail(f"lauseke '{text}': odottamaton merkki kohdassa {pos}")
        out.append(("num", m.group(1)) if m.group(1) else ("name", m.group(2)) if m.group(2) else ("op", m.group(3)))
        pos = m.end()
    return out


class Parser:
    def __init__(self, text):
        self.text, self.t, self.i = text, tokenize(text), 0

    def peek(self): return self.t[self.i] if self.i < len(self.t) else ("end", None)

    def eat(self, op=None):
        tok = self.peek()
        if op and tok != ("op", op): raise Fail(f"lauseke '{self.text}': odotettiin '{op}'")
        self.i += 1
        return tok

    def expr(self):
        node = self.term()
        while self.peek() in (("op", "+"), ("op", "-")):
            node = (self.eat()[1], node, self.term())
        return node

    def term(self):
        node = self.unary()
        while self.peek() in (("op", "*"), ("op", "/")):
            node = (self.eat()[1], node, self.unary())
        return node

    def unary(self):
        if self.peek() == ("op", "-"):
            self.eat()
            return ("neg", self.unary())
        return self.power()

    def power(self):
        node = self.atom()
        if self.peek() == ("op", "^"):
            self.eat()
            if node == ("num", "10") and self.peek()[0] != "num" and self.peek() != ("op", "-"):
                return ("fn", "pow10", self.atom())      # 10^x and 10^(L/10-12); an integer exponent stays the exact power below
            sign = -1 if self.peek() == ("op", "-") and self.eat() else 1
            tok = self.eat()
            if tok[0] != "num" or "." in tok[1]: raise Fail(f"lauseke '{self.text}': potenssi on kokonaisluku")
            node = ("^", node, sign * int(tok[1]))
        return node

    def atom(self):
        tok = self.eat()
        if tok[0] == "num": return ("num", tok[1])
        if tok[0] == "name" and tok[1] in FUNCTIONS and self.peek() == ("op", "("):
            self.eat()
            node = self.expr()
            self.eat(")")
            return ("fn", tok[1], node)
        if tok == ("name", "sqrt") and self.peek() == ("op", "("):
            self.eat()
            node = self.expr()
            self.eat(")")
            return ("sqrt", node)
        if tok[0] == "name": return ("name", tok[1])
        if tok == ("op", "("):
            node = self.expr()
            self.eat(")")
            return node
        raise Fail(f"lauseke '{self.text}': odottamaton '{tok[1]}'")


@functools.lru_cache(maxsize=None)   # the tree is an immutable tuple and the same expression is evaluated for every instance of a variant (46.9: build time)
@functools.lru_cache(maxsize=None)   # the nodes are tuples; a template parses the same formulas for every row
def parse_expr(text):
    p = Parser(text)
    node = p.expr()
    if p.peek()[0] != "end": raise Fail(f"lauseke '{text}': ylimääräistä loppua")
    return node


COMPARE = {">=": lambda a, b: a >= b, "<=": lambda a, b: a <= b, ">": lambda a, b: a > b, "<": lambda a, b: a < b,
           "==": lambda a, b: a == b, "!=": lambda a, b: a != b}


@functools.lru_cache(maxsize=None)
@functools.lru_cache(maxsize=None)
def parse_constraint(text):
    p = Parser(text)
    left = p.expr()
    tok = p.eat()
    if tok[0] != "op" or tok[1] not in COMPARE: raise Fail(f"rajoite '{text}': vertailu puuttuu (>=, <=, >, <, ==, !=)")
    right = p.expr()
    if p.peek()[0] != "end": raise Fail(f"rajoite '{text}': ylimääräistä loppua")
    return tok[1], left, right


def names_of(node):
    if node[0] == "name": return {node[1]}
    if node[0] == "num": return set()
    if node[0] in ("neg", "sqrt"): return names_of(node[1])
    if node[0] == "fn": return names_of(node[2])
    if node[0] == "^": return names_of(node[1])
    return names_of(node[1]) | names_of(node[2])


FUNCTIONS = ("sin", "cos", "tan", "arcsin", "arccos", "arctan", "lg", "ln", "exp")   # angles are in degrees
PI = Decimal("3.14159265358979323846264338327950288419716939937510582097494459")


class OutOfDomain(Fail):
    """A function or a root outside its domain: the instance is dropped, never a build fault."""


def _series_sin(x):
    term, total, k = x, x, 1
    while abs(term) > Decimal("1e-45"):
        term = -term * x * x / ((2 * k) * (2 * k + 1)); total += term; k += 1
    return total


def _series_atan(x):
    halvings = 0
    while abs(x) > Decimal("0.1"): x = x / (1 + (1 + x * x).sqrt()); halvings += 1
    term, total, k = x, x, 1
    while abs(term) > Decimal("1e-45"):
        term = -term * x * x; total += term / (2 * k + 1); k += 1
    return total * 2 ** halvings


def _decimal_function(name, x):
    """The Decimal way: its own ln, log10 and exp, and series for the angles."""
    with localcontext() as c:
        c.prec = 50
        if name in ("ln", "lg"): return x.ln() if name == "ln" else x.log10()
        if name == "exp": return x.exp()
        if name == "pow10": return Decimal(10) ** x
        if name in ("sin", "cos", "tan"):
            r = (x % 360) * PI / 180
            if name == "sin": return _series_sin(r)
            if name == "cos": return _series_sin(PI / 2 - r)
            return _series_sin(r) / _series_sin(PI / 2 - r)
        if name == "arctan": return _series_atan(x) * 180 / PI
        angle = Decimal(90) if x == 1 else Decimal(-90) if x == -1 else _series_atan(x / (1 - x * x).sqrt()) * 180 / PI
        return angle if name == "arcsin" else 90 - angle


def _float_function(name, x):
    """The Fraction way: the C library, so the two ways stay independent (a rounding near a tie is dropped anyway)."""
    x = float(x)
    if name == "ln": return math.log(x)
    if name == "lg": return math.log10(x)
    if name == "exp": return math.exp(x)
    if name == "pow10": return 10.0 ** x
    if name in ("sin", "cos", "tan"): return getattr(math, name)(math.radians(x))
    return math.degrees(getattr(math, "a" + name[3:])(x))


def apply_function(name, x):
    if isinstance(x, Dim):
        if any(x): raise Fail(f"{name}: argumentin pitää olla yksikötön")
        return x
    if name in ("ln", "lg") and x <= 0: raise OutOfDomain(f"{name} ei-positiivisesta luvusta")
    if name in ("arcsin", "arccos") and abs(x) > 1: raise OutOfDomain(f"{name}: itseisarvo yli 1")
    if name == "tan" and x % 180 == 90: raise OutOfDomain("tan 90 asteen kulmasta")
    if name in ("sin", "cos") and (x + (90 if name == "cos" else 0)) % 180 == 0: return x * 0   # sin 180 and cos 90 are exactly zero
    try: return _decimal_function(name, x) if isinstance(x, Decimal) else Fraction(_float_function(name, x))
    except (ArithmeticError, ValueError): raise OutOfDomain(f"{name}: arvo ei ole laskettavissa")


class NegativeRoot(OutOfDomain):
    """sqrt of a negative number: the instance is dropped, never a build fault."""


def square_root(x):
    """sqrt in each number domain: a dimension is halved, a Decimal uses its own sqrt, a Fraction an integer square root (exact for a
    perfect square, else within 1e-60 relative), so the two ways of computing an instance stay independent."""
    if isinstance(x, Dim):
        if any(e % 2 for e in x): raise Fail("neliöjuuren alla dimension potenssit eivät ole parillisia")
        return Dim([e // 2 for e in x])
    if x < 0: raise NegativeRoot("neliöjuuri negatiivisesta luvusta")
    if isinstance(x, Decimal): return x.sqrt()
    n, d, k = x.numerator, x.denominator, 10 ** 60
    return Fraction(math.isqrt(n * d * k * k), d * k)


def evaluate(node, env, num):
    """`num` makes a number of this domain from a literal string; env maps names to domain values."""
    k = node[0]
    if k == "num": return num(node[1])
    if k == "name":
        if node[1] not in env: raise Fail(f"tuntematon nimi '{node[1]}'")
        return env[node[1]]
    if k == "neg": return -evaluate(node[1], env, num)
    if k == "sqrt": return square_root(evaluate(node[1], env, num))
    if k == "fn": return apply_function(node[1], evaluate(node[2], env, num))
    if k == "^": return evaluate(node[1], env, num) ** node[2]
    a, b = evaluate(node[1], env, num), evaluate(node[2], env, num)
    try:
        if k == "+": return a + b
        if k == "-": return a - b
        if k == "*": return a * b
        if k == "/": return a / b
    except ZeroDivisionError:
        raise Fail("nollalla jako")
    except ArithmeticError:
        raise Fail("nollalla jako")
    raise Fail(f"tuntematon operaatio {k}")


# ---- the unit table ----------------------------------------------------------------------------------------------------
# Units the generator knows besides yksikot.json (work queue 101.1b). They are here, like "%" and Wh, because yksikot.json is in every template's
# fingerprint: a new row there would stale all published reviews. Dimensions in the order of yksikot.json "dimensiot": kg m s A K mol.
EXTRA_UNITS = {
    "Ω":  {"dim": [1, 2, -3, -2, 0, 0], "kerroin": "1"},
    "F":  {"dim": [-1, -2, 4, 2, 0, 0], "kerroin": "1"},
    "T":  {"dim": [1, 0, -2, -1, 0, 0], "kerroin": "1"},     # an exact atom, so "T" is tesla and "TJ" still tera-joule
    "Wb": {"dim": [1, 2, -2, -1, 0, 0], "kerroin": "1"},
    "Bq": {"dim": [0, 0, -1, 0, 0, 0], "kerroin": "1"},
    "Gy": {"dim": [0, 2, -2, 0, 0, 0], "kerroin": "1"},
    "Sv": {"dim": [0, 2, -2, 0, 0, 0], "kerroin": "1"},
    "eV": {"dim": [1, 2, -2, 0, 0, 0], "kerroin": "1.602176634e-19"},   # exact since the SI of 2019
    "Ah": {"dim": [0, 0, 1, 1, 0, 0], "kerroin": "3600"},
    # work queue 103.1. "°" is the number of degrees (sin and arcsin work in degrees). "°C" is the number in degrees Celsius with the dimension
    # of K, for differences and mixtures; an absolute temperature needs + 273,15 K in the formula. € and snt are plain numbers, snt = 0,01 €.
    "°":   {"dim": [0, 0, 0, 0, 0, 0], "kerroin": "1"},
    "°C":  {"dim": [0, 0, 0, 0, 1, 0], "kerroin": "1"},
    "dB":  {"dim": [0, 0, 0, 0, 0, 0], "kerroin": "1"},
    "€":   {"dim": [0, 0, 0, 0, 0, 0], "kerroin": "1"},
    "snt": {"dim": [0, 0, 0, 0, 0, 0], "kerroin": "0.01"},
    "pc":  {"dim": [0, 1, 0, 0, 0, 0], "kerroin": "3.085677581491367e16"},
    # work queue 125.3: the litre (chemistry; "ml" is prefix m + this)
    "l":   {"dim": [0, 3, 0, 0, 0, 0], "kerroin": "0.001"},
}


class Units:
    def __init__(self, path=UNITS_FILE):
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        self.names, self.prefix, self.atom = d["dimensiot"], d["etuliitteet"], d["yksikot"]
        self.atom = {**EXTRA_UNITS, **self.atom}
        for k, a in self.atom.items():
            if len(a["dim"]) != len(self.names): raise Fail(f"yksikkö {k}: dimension pituus")

    def atom_of(self, token):
        """(prefix factor string or None, atom id): an exact atom first (min, h, d), then prefix + atom (km, cm, hPa)."""
        if token in self.atom: return None, token
        if token[:1] in self.prefix and token[1:] in self.atom: return token[0], token[1:]
        raise Fail(f"tuntematon yksikkö '{token}'")

    def parts(self, unit):
        c = self.__dict__.setdefault("_parts", {})
        if unit not in c: c[unit] = self._parts_of(unit)
        return c[unit]

    def _parts_of(self, unit):
        """[(atom factor, prefix factor, dim, power)] from 'kg/m^3', 'cm^2', 'm/s^2', 'kg*m/s^2' (left to right; no parentheses)."""
        if unit == "%":   # percent (work queue 101.1a, B 531): a dimensionless display unit of the generator, on its own only; kept out of yksikot.json, which is in every fingerprint
            return [("0.01", "1", [0] * len(self.names), 1)]
        if unit == "1": return [("1", "1", [0] * len(self.names), 1)]   # a quantity without a unit (103.1)
        if "(" in unit or ")" in unit: raise Fail(f"yksikkö '{unit}': sulkuja ei tueta")
        out, sign, pos = [], 1, 0
        unit = unit.replace("\u2126", "Ω")   # the ohm sign is the Greek capital omega
        for m in re.finditer(r"([*/·]?)([A-Za-zµΩ°€]+)(?:\^(-?\d+))?", unit.replace(" ", "")):
            if m.start() != pos: raise Fail(f"yksikkö '{unit}' ei ole luettavissa")
            pos = m.end()
            if m.group(1) == "/": sign = -1
            elif m.group(1) in ("*", "·"): sign = 1
            elif out: raise Fail(f"yksikkö '{unit}': erotin puuttuu")
            tok = m.group(2)
            if tok.endswith("Wh") and (tok == "Wh" or tok[:-2] in self.prefix):   # watt hour (101.1a): the generator's own, like "%"; 1 Wh = 3600 J
                out.append(("3600", self.prefix.get(tok[:-2], "1"), self.atom["J"]["dim"], sign * int(m.group(3) or 1)))
                if m.group(1) == "/": sign = 1
                continue
            pf, aid = self.atom_of(m.group(2))
            a = self.atom[aid]
            out.append((a["kerroin"], self.prefix.get(pf, "1"), a["dim"], sign * int(m.group(3) or 1)))
            if m.group(1) == "/": sign = 1            # a "/" divides the next factor only
        if pos != len(unit.replace(" ", "")) or not out: raise Fail(f"yksikkö '{unit}' ei ole luettavissa")
        return out

    def factor(self, unit, conv):
        if conv is Fraction:   # exact and immutable: one value per unit (a Decimal result depends on the context's precision, so it is not kept)
            c = self.__dict__.setdefault("_ffac", {})
            if unit not in c: c[unit] = self._factor(unit, conv)
            return c[unit]
        return self._factor(unit, conv)

    def _factor(self, unit, conv):
        f = conv("1")
        for af, pf, _, p in self.parts(unit):
            f = f * (conv(af) * conv(pf)) ** p
        return f

    def dim(self, unit):
        c = self.__dict__.setdefault("_dims", {})
        if unit not in c: c[unit] = self._dim(unit)
        return c[unit]

    def _dim(self, unit):
        d = Dim([0] * len(self.names))
        for _, _, dm, p in self.parts(unit):
            d = d * (Dim(dm) ** p)
        return d


# ---- numbers: grid, rounding, formatting -------------------------------------------------------------------------------
def grid(lo, hi, sn):
    """Every number with `sn` significant digits in [lo, hi], as decimal strings with their trailing zeros (4.1)."""
    lo, hi = Decimal(lo), Decimal(hi)
    if not (0 < lo <= hi): raise Fail(f"alue [{lo}, {hi}] ei ole kelvollinen")
    out = []
    for e in range(lo.adjusted(), hi.adjusted() + 1):
        for m in range(10 ** (sn - 1), 10 ** sn):
            v = Decimal(m).scaleb(e - sn + 1)
            if lo <= v <= hi: out.append(format(v, "f"))
    return out


def to_decimal(x):
    with localcontext() as c:
        c.prec = 28
        return Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fraction) else Decimal(x)


def round_sn(x, sn):
    """(string, Decimal, ulp exponent) of x rounded half up to sn significant digits (Decimal path)."""
    with localcontext() as c:
        c.prec = 60
        x = to_decimal(x) if isinstance(x, Fraction) else x
        e = x.adjusted()
        q = x.quantize(Decimal(1).scaleb(e - sn + 1), rounding=ROUND_HALF_UP)
        if q.adjusted() > e:
            e = q.adjusted()
            q = x.quantize(Decimal(1).scaleb(e - sn + 1), rounding=ROUND_HALF_UP)
        return format(q, "f"), q, e - sn + 1


def round_fraction(x, sn):
    """The same rounding on exact Fractions (the independent second way, 4.4.1)."""
    neg = x < 0
    x = abs(x)
    e = len(str(x.numerator)) - len(str(x.denominator))
    while Fraction(10) ** e > x: e -= 1
    while Fraction(10) ** (e + 1) <= x: e += 1
    ulp = Fraction(10) ** (e - sn + 1)
    m = int(x / ulp + Fraction(1, 2))               # floor for positive numbers: half up
    r = m * ulp
    return -r if neg else r, ulp, (x / ulp) % 1


LARGE, SMALL = Decimal("1e6"), Decimal("1e-3")   # in a variant with "kymmenpotenssit": true, from here on a number is shown as a power of ten ("3.10e15", "1.20e-5"), which keeps its digits


def shown(s, sn):
    """The string the page gets for a number with `sn` significant digits."""
    d = Decimal(s)
    if not d or SMALL <= abs(d) < LARGE: return s
    e = d.adjusted()
    return f"{d.scaleb(-e).quantize(Decimal(1).scaleb(1 - sn)):f}e{e}"


def sn_of(spec, svars):
    if isinstance(spec, int): return spec
    names = [spec] if isinstance(spec, str) else spec
    return min(svars[n] for n in names)


# ---- choice tasks (46.8) and pictures ---------------------------------------------------------------------------------
def count_sn(s):
    """The significant digits a decimal string shows, or 0 when the reading is ambiguous (a whole number ending in zeros: 1200)."""
    t = s.strip().lstrip("+-")
    digits = t.replace(".", "").lstrip("0")
    if not digits: return 0
    if "." not in t and digits.endswith("0"): return 0
    return len(digits)


def sn_list(spec):
    return [spec] if isinstance(spec, int) else list(spec)


def choice_grid(lo, hi, sns):
    """The union of the grids of the allowed digit counts (a choice task may show 2, 3 or 4 digits), each string once, in order of size."""
    if len(sns) == 1: return grid(lo, hi, sns[0])
    seen = {}
    for sn in sns:
        for v in grid(lo, hi, sn): seen.setdefault(v, None)
    return sorted(seen, key=Decimal)


def image_info(path):
    """(width, height, ok-text) of a PNG or WebP file read from its header; PNG must be palette coded (at most 256 colours)."""
    d = pathlib.Path(path).read_bytes()
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        w, h, depth, ctype = struct.unpack(">IIBB", d[16:26])
        if ctype != 3: raise Fail(f"kuva {pathlib.Path(path).name}: PNG ei ole 256 värin paletti (väritapa {ctype}); pienennä värit")
        return w, h
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        kind = d[12:16]
        if kind == b"VP8 ": return struct.unpack("<HH", d[26:30])[0] & 0x3FFF, struct.unpack("<HH", d[26:30])[1] & 0x3FFF
        if kind == b"VP8L":
            b = struct.unpack("<I", d[21:25])[0]
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        if kind == b"VP8X": return int.from_bytes(d[24:27], "little") + 1, int.from_bytes(d[27:30], "little") + 1
    raise Fail(f"kuva {pathlib.Path(path).name}: ei PNG- eikä WebP-tiedosto")


def picture(var, course):
    """{'src', 'w', 'h'} of a variant's `kuva` (or None); raises Fail for a missing, large or wrongly coded file."""
    ref = var.get("kuva")
    if ref is None: return None
    if not isinstance(ref, str) or not PIC_RE.match(ref): raise Fail(f"kuva {ref!r}: muotoa pics/<kurssi>/<tiedosto>.png tai .webp")
    if ref.split("/")[1] != course.lower(): raise Fail(f"kuva {ref}: kurssin {course} kuva on kansiossa pics/{course.lower()}/")
    f = PICS / ref.split("/", 1)[1]
    if not f.is_file(): raise Fail(f"kuva {ref}: tiedostoa ei ole ({f})")
    if f.stat().st_size > PIC_MAX_BYTES: raise Fail(f"kuva {ref}: {f.stat().st_size // 1024} KB, enintään {PIC_MAX_BYTES // 1024} KB")
    w, h = image_info(f)
    return {"src": ref, "w": w, "h": h}


# ---- constants of a context (125.3): variant "vakiot": {name: unit}, context "vakiot": {name: decimal string} -------------------
# Values that belong to the context (a molar mass, an atomic number, Avogadro's constant): used like variables in the formulas, the
# constraints and the texts, but not drawn from a grid, so their digits are their own.
CONST_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
UNROUNDED = "tarkka-luku"      # vastaus.sn: the answer is the exact value, never rounded (a molar mass, a count of particles)


def constants(variant, ctx_id):
    """{name: decimal string} of the context's constants; {} for a variant without them."""
    if not variant.get("vakiot"): return {}
    ctx = next((c for c in variant["kontekstit"] if c["id"] == ctx_id), None)
    if ctx is None: raise Fail(f"{variant['id']}: konteksti {ctx_id!r} puuttuu (variantilla on vakioita)")
    return dict(ctx.get("vakiot") or {})


def decimals_of(s):
    return max(0, -Decimal(s).as_tuple().exponent)


def exact_string(x, places):
    """The Fraction x written with exactly `places` decimals; Fail when that would round it."""
    q = x * 10 ** places
    if q.denominator != 1: raise Fail(f"tarkka-luku: {float(x)} ei ole tarkka {places} desimaalilla")
    return format(Decimal(q.numerator).scaleb(-places), "f")


# ---- template shape ----------------------------------------------------------------------------------------------------
def variant_var_ranges(variant, ctx):
    out = {}
    for name, v in variant["muuttujat"].items():
        rng = (ctx.get("alue") or {}).get(name) or v.get("alue")
        if not rng or len(rng) != 2: raise Fail(f"{variant['id']}/{ctx['id']}: muuttujalla {name} ei ole aluetta")
        out[name] = rng
    return out


def validate(tpl, units):
    """Error strings for the template's shape and its formulas' dimensions (nothing is generated)."""
    err = []

    def bad(msg): err.append(f"{tpl.get('id', '?')}: {msg}")
    for k in ("v", "id", "kurssi", "taito", "siemen", "varianttia", "testit"):
        if k not in tpl: bad(f"puuttuu kenttä '{k}'")
    if err: return err
    if tpl["v"] != 1: bad("v on 1")
    if not ID_RE.match(tpl["id"]): bad("tunnus muotoa <kurssi>-r-<taito>")
    if not isinstance(tpl["siemen"], int): bad("siemen on kokonaisluku")
    n = tpl.get("n", DEFAULT_N)
    if not (isinstance(n, int) and 1 <= n <= 2000): bad("n on kokonaisluku 1…2000")
    if not tpl["varianttia"]: bad("ei variantteja")
    seen = set()
    for var in tpl["varianttia"]:
        vid = var.get("id", "?")
        tag = f"{vid}"
        try:
            if vid in seen: raise Fail("variantin tunnus kahdesti")
            seen.add(vid)
            if var.get("tyyppi") not in TASK_KINDS: raise Fail(f"tyyppi {var.get('tyyppi')!r}: vain {TASK_KINDS} (valinta tulee pohjien 3–5 yhteydessä)")
            if not (isinstance(var.get("paino"), int) and var["paino"] >= 1): raise Fail("paino on kokonaisluku ≥ 1")
            mv = var.get("muuttujat") or {}
            choice = var["tyyppi"] == "valinta"
            kv = var.get("vakiot") or {}
            if not mv and not kv and not choice: raise Fail("ei muuttujia")
            if set(kv) & set(mv) or "vastaus" in kv or not all(CONST_RE.match(n) for n in kv): raise Fail("vakion nimi on jo käytössä tai virheellinen")
            dims = {}
            for name, spec in mv.items():
                if not NAME_RE.match(name): raise Fail(f"muuttujan nimi {name!r}")
                sns = sn_list(spec.get("sn")) if choice and isinstance(spec.get("sn"), (int, list)) else [spec.get("sn")]
                if not (sns and all(isinstance(x, int) and 1 <= x <= 6 for x in sns)): raise Fail(f"{name}: sn 1…6" + (" (tai luettelo)" if choice else ""))
                dims[name] = units.dim(spec["yksikko"])
            for name, unit in kv.items(): dims[name] = units.dim(unit)
            if var.get("nappaimisto") not in (None, "teksti"): raise Fail("nappaimisto on teksti tai puuttuu")
            ctxs = var.get("kontekstit") or []
            if not ctxs: raise Fail("ei konteksteja")
            if len({c["id"] for c in ctxs}) != len(ctxs): raise Fail("kontekstin tunnus kahdesti")
            for c in ctxs:
                for name, rng in variant_var_ranges(var, c).items():
                    choice_grid(rng[0], rng[1], sn_list(mv[name]["sn"]))
            for c in ctxs:
                have = c.get("vakiot") or {}
                if set(have) != set(kv): raise Fail(f"kontekstin {c['id']} vakiot {sorted(have)}, variantin {sorted(kv)}")
                if not all(isinstance(x, str) and re.match(r"^-?\d+(\.\d+)?([eE]-?\d+)?$", x) for x in have.values()): raise Fail(f"kontekstin {c['id']} vakio on desimaaliluku merkkijonona")
            picture(var, tpl["kurssi"])
            if choice:
                validate_choice(var, {**mv, **kv})
                continue
            ans = var.get("vastaus") or {}
            if ans.get("tarkistus") not in ("tavallinen", "tarkka"): raise Fail("vastaus.tarkistus on tavallinen tai tarkka")
            f = parse_expr(ans["kaava"])
            known = set(mv) | set(kv)
            if not names_of(f) <= known: raise Fail(f"kaavassa tuntemattomia nimiä {sorted(names_of(f) - known)}")
            got, want = evaluate(f, dims, lambda s: Dim([0] * len(units.names))), units.dim(ans["yksikko"])
            if got != want:
                raise Fail(f"dimensiotarkistus: kaava on {dimension_name(got, units.names)}, vastausyksikkö {ans['yksikko']} on {dimension_name(want, units.names)}")
            sns = ans.get("sn")
            if not (isinstance(sns, int) or sns == UNROUNDED or isinstance(sns, str) and sns in mv or isinstance(sns, list) and sns and all(s in mv for s in sns)):
                raise Fail("vastaus.sn on kokonaisluku, muuttujan nimi tai luettelo nimiä")
            for r in var.get("rajoitteet") or []:
                _, a, b = parse_constraint(r)
                if not (names_of(a) | names_of(b)) <= known | {"vastaus"}: raise Fail(f"rajoite '{r}': tuntematon nimi")
            ids = [e.get("id") for e in var.get("virheet") or []]
            if len(set(ids)) != len(ids) or not all(ids): raise Fail("virheiden tunnukset puuttuvat tai toistuvat")
            for e in var.get("virheet") or []:
                if not names_of(parse_expr(e["kaava"])) <= known: raise Fail(f"virhe {e['id']}: tuntemattomia nimiä")
        except (Fail, KeyError, TypeError) as ex:
            bad(f"{tag}: {ex if isinstance(ex, Fail) else 'kenttä puuttuu tai on väärän tyyppinen: ' + repr(ex)}")
    variants = {v.get("id") for v in tpl["varianttia"]}
    for variant in variants:
        cnt = sum(1 for t in tpl["testit"] if t.get("variantti") == variant)
        need = MIN_TESTS if next(v for v in tpl["varianttia"] if v.get("id") == variant).get("muuttujat") else 1
        if cnt < need: bad(f"{variant}: käsin laskettuja testejä {cnt}, vaaditaan vähintään {need}")
    for t in tpl["testit"]:
        if t.get("variantti") not in variants: bad(f"testi viittaa tuntemattomaan varianttiin {t.get('variantti')!r}")
    return err


def validate_choice(var, mv):
    """The shape of a `valinta` variant (46.8): options with ids (and the error id whose feedback a wrong choice gets), one right option
    named by `oikea` or found by each option's `kun` condition (names: the variables and sn_<variable>, the digits the value shows)."""
    for k in ("vastaus", "virheet"):
        if var.get(k): raise Fail(f"valinta-variantilla ei ole kenttää '{k}' (vaihtoehdot ja niiden virhe-tunnukset)")
    opts = var.get("vaihtoehdot") or []
    if not (2 <= len(opts) <= MAX_OPTIONS): raise Fail(f"vaihtoehtoja 2…{MAX_OPTIONS}")
    ids = [o.get("id") for o in opts]
    if len(set(ids)) != len(ids) or not all(isinstance(i, str) and re.match(r"^[a-z0-9-]+$", i) for i in ids): raise Fail("vaihtoehtojen tunnukset puuttuvat tai toistuvat")
    known = set(mv) | {f"sn_{n}" for n in mv}
    if var.get("oikea") is not None:
        if var["oikea"] not in ids: raise Fail(f"oikea {var['oikea']!r} ei ole vaihtoehto")
        if any("kun" in o for o in opts): raise Fail("oikea ja vaihtoehtojen kun ovat vaihtoehtoja toisilleen")
    elif not all(isinstance(o.get("kun"), str) for o in opts): raise Fail("joko oikea tai jokaisella vaihtoehdolla kun")
    for o in opts:
        if "kun" in o:
            _, a, b = parse_constraint(o["kun"])
            if not (names_of(a) | names_of(b)) <= known: raise Fail(f"vaihtoehto {o['id']}: kun '{o['kun']}': tuntematon nimi")
        if o.get("virhe") is not None and not (isinstance(o["virhe"], str) and o["virhe"]): raise Fail(f"vaihtoehto {o['id']}: virhe on tunnus")
    if var.get("oikea") is not None and any(o.get("virhe") for o in opts if o["id"] == var["oikea"]): raise Fail("oikealla vaihtoehdolla ei ole virhe-tunnusta")
    for r in var.get("rajoitteet") or []:
        _, a, b = parse_constraint(r)
        if not (names_of(a) | names_of(b)) <= known: raise Fail(f"rajoite '{r}': tuntematon nimi")


def make_choice(variant, values, ctx_id=None):
    """(instance, None) or (None, drop reason) of a `valinta` variant: the answer `a` is the id of the one right option."""
    mv = variant["muuttujat"]
    p, env = {}, {}
    for name, spec in mv.items():
        s = values[name]
        n = count_sn(s)
        if not n: return None, "monitulkintainen-lahtoarvo"
        if n not in sn_list(spec["sn"]) or round_sn(Decimal(s), n)[0] != s: raise Fail(f"{name} = {s}: ei ole sallittu luku ({sn_list(spec['sn'])} merkitsevää numeroa)")
        p[name], env[name], env[f"sn_{name}"] = s, Fraction(s), Fraction(n)
    for name, s in constants(variant, ctx_id).items():
        p[name], env[name] = s, Fraction(s)
    for r in variant.get("rajoitteet") or []:
        op, a, b = parse_constraint(r)
        try: ok = COMPARE[op](evaluate(a, env, Fraction), evaluate(b, env, Fraction))
        except NegativeRoot: return None, "juuri-negatiivisesta"
        except OutOfDomain: return None, "maarittelyjoukko"
        if not ok: return None, "rajoite"
    if variant.get("oikea") is not None: right = [variant["oikea"]]
    else:
        right = []
        for o in variant["vaihtoehdot"]:
            op, a, b = parse_constraint(o["kun"])
            if COMPARE[op](evaluate(a, env, Fraction), evaluate(b, env, Fraction)): right.append(o["id"])
    if len(right) != 1: return None, "valinta-ei-yksiselitteinen"
    return {"k": ctx_id, "p": p, "a": right[0], "sn": 0, "m": [], "_tie": 1.0, "_x": Fraction(0)}, None


# ---- one instance ------------------------------------------------------------------------------------------------------
def make_instance(units, variant, values, ctx_id=None):
    """(instance dict, None) or (None, drop reason). Raises Fail when the two ways of computing disagree (a generator fault)."""
    if variant.get("tyyppi") == "valinta": return make_choice(variant, values, ctx_id)
    mv = variant["muuttujat"]
    powers = bool(variant.get("kymmenpotenssit"))
    dims = {n: units.dim(s["yksikko"]) for n, s in mv.items()}
    svars = {n: s["sn"] for n, s in mv.items()}
    p = {}
    for name, spec in mv.items():
        s = values[name]
        canon, _, ulp_exp = round_sn(Decimal(s), spec["sn"])
        if canon != s: raise Fail(f"{name} = {s}: ei ole {spec['sn']} merkitsevän numeron luku (odotettiin {canon})")
        if ulp_exp > 0 and not (powers and abs(Decimal(s)) >= LARGE): return None, "monitulkintainen-lahtoarvo"
        p[name] = s
    kv, consts = variant.get("vakiot") or {}, constants(variant, ctx_id)
    units_of = {**{n: mv[n]["yksikko"] for n in mv}, **kv}
    given_s = {**p, **consts}
    ans = variant["vastaus"]
    formula = parse_expr(ans["kaava"])
    unrounded = ans["sn"] == UNROUNDED
    sn = 0 if unrounded else sn_of(ans["sn"], svars)
    # first way: exact rationals
    env_f = {n: Fraction(v) * units.factor(units_of[n], Fraction) for n, v in given_s.items()}
    try: x = evaluate(formula, env_f, Fraction) / units.factor(ans["yksikko"], Fraction)
    except NegativeRoot: return None, "juuri-negatiivisesta"
    except OutOfDomain: return None, "maarittelyjoukko"
    if x <= 0: return None, "ei-positiivinen"
    if unrounded:   # the exact value, with as many decimals as the most precise number the formula uses
        places = max([decimals_of(given_s[n]) for n in names_of(formula)] or [0])
        rs = exact_string(x, places)
        rf, ulp, frac = x, Fraction(1, 10 ** places), Fraction(0)
    else:
        # second way: Decimal
        with localcontext() as c:
            c.prec = 28
            env_d = {n: Decimal(v) * units.factor(units_of[n], Decimal) for n, v in given_s.items()}
            xd = evaluate(formula, env_d, Decimal) / units.factor(ans["yksikko"], Decimal)
        rs, rq, ulp_exp = round_sn(xd, sn)
        rf, ulp, frac = round_fraction(x, sn)
        if abs(frac - Fraction(1, 2)) < TIE: return None, "tasapeli"
        if Fraction(rs) != rf: raise Fail(f"laskentatavat eroavat: Decimal {rs}, Fraction {to_decimal(rf)} ({p})")
        if ulp_exp > 0 and not (variant.get("kymmenpotenssit") and abs(rf) >= LARGE): return None, "monitulkintainen-vastaus"
        if any(Fraction(v) == rf for v in p.values()): return None, "sama-kuin-lahtoarvo"
    given = {n: Fraction(v) for n, v in given_s.items()}
    for r in variant.get("rajoitteet") or []:
        op, a, b = parse_constraint(r)
        env = {**given, "vastaus": rf}
        if not COMPARE[op](evaluate(a, env, Fraction), evaluate(b, env, Fraction)): return None, "rajoite"
    # dimension round trip: the rounded answer in its own unit is the SI quantity divided by the unit's factor
    if evaluate(formula, env_f, Fraction) != x * units.factor(ans["yksikko"], Fraction): raise Fail("paluumuunnos ei täsmää")
    accept = ulp / 2 if ans["tarkistus"] == "tarkka" else max(Fraction(2, 100) * rf, ulp / 2)
    # a count (unrounded and checked exactly) has no acceptance window: a wrong value only has to be more than 5 % off (B 1263's constraint)
    count = unrounded and ans["tarkistus"] == "tarkka"
    mist = []
    for e in variant.get("virheet") or []:
        try:
            ev = evaluate(parse_expr(e["kaava"]), given, Fraction)
        except Fail:
            return None, "virhe-maarittelematon"
        if ev <= 0: return None, "virhe-maarittelematon"
        es = exact_string(ev, places) if unrounded else round_sn(to_decimal(ev), sn)[0]
        mist.append((e["id"], es, Fraction(es)))
    for i, (_, _, a) in enumerate(mist):
        if abs(a - rf) <= (Fraction(5, 100) * rf if count else SEPARATION * accept): return None, "virhe-lahella-oikeaa"
        if any(abs(a - b) <= max(0 if count else accept, Fraction(2, 100) * max(a, b)) for _, _, b in mist[:i]): return None, "virheet-eivat-erotu"   # the page gives a mistake 2 % of its own value (rutiini.js)
    inst = {"k": ctx_id, "p": given_s, "a": rs, "sn": sn, "m": [{"id": i, "a": s} for i, s, _ in mist]}
    inst["_tie"] = float(abs(frac - Fraction(1, 2)))     # build-time only (selection); removed before output
    inst["_x"] = rf
    return inst, None


# ---- one variant: grid, filters, selection (4.7) ----------------------------------------------------------------------
def contexts_candidates(variant, ctx, rng, cap=CAP):
    mv = variant["muuttujat"]
    ranges = variant_var_ranges(variant, ctx)
    names = list(mv)
    grids = [choice_grid(ranges[n][0], ranges[n][1], sn_list(mv[n]["sn"])) for n in names]
    total = 1
    for g in grids: total *= len(g)
    if total <= cap:
        return [dict(zip(names, c)) for c in itertools.product(*grids)]
    out = {tuple(g[0] for g in grids), tuple(g[-1] for g in grids)}
    while len(out) < cap: out.add(tuple(g[rng.below(len(g))] for g in grids))
    return [dict(zip(names, c)) for c in sorted(out, key=lambda c: tuple(grids[i].index(v) for i, v in enumerate(c)))]


def generate_variant(units, tpl, variant):
    """(instances, report). Deterministic: the same template gives the same table byte for byte."""
    n = tpl.get("n", DEFAULT_N)
    rng = Rng(seed_of(tpl["siemen"], tpl["id"], variant["id"]))
    ctxs = variant["kontekstit"]
    dropped, per_ctx, grid_total = {}, [], 0
    for ctx in ctxs:
        keep = []
        cands = contexts_candidates(variant, ctx, rng)
        grid_total += len(cands)
        for vals in cands:
            inst, why = make_instance(units, variant, vals, ctx["id"])
            if inst: keep.append(inst)
            else: dropped[why] = dropped.get(why, 0) + 1
        per_ctx.append(keep)
    survivors = sum(len(k) for k in per_ctx)
    min_var, min_ctx = (MIN_PER_VARIANT, MIN_PER_CONTEXT) if variant["muuttujat"] else (1, 1)
    if survivors < min_var: raise Fail(f"{variant['id']}: vain {survivors} ilmentymää jäi jäljelle (pudotettu: {dropped})")
    chosen = []
    for ci, keep in enumerate(per_ctx):
        if len(keep) < min_ctx: raise Fail(f"{variant['id']}/{ctxs[ci]['id']}: vain {len(keep)} ilmentymää jäi jäljelle")
        quota = n // len(ctxs) + (1 if ci < n % len(ctxs) else 0)
        if len(keep) <= quota:
            chosen += keep
            continue
        if variant["tyyppi"] == "valinta":      # every right option equally often (a grid of 4-digit numbers is a thousand times larger than one of 1-digit)
            groups = {}
            for i, inst in enumerate(keep): groups.setdefault(inst["a"], []).append(i)
            for g in groups.values():
                for j in range(len(g) - 1, 0, -1):
                    k = rng.below(j + 1)
                    g[j], g[k] = g[k], g[j]
            pick = []
            while len(pick) < quota and any(groups.values()):
                for key in sorted(groups):
                    if groups[key] and len(pick) < quota: pick.append(groups[key].pop())
            chosen += [keep[i] for i in sorted(pick)]
            continue
        must = []
        for name in variant["muuttujat"]:
            by = sorted(range(len(keep)), key=lambda i: (Fraction(keep[i]["p"][name]), i))
            must += [by[0], by[-1]]
        by = sorted(range(len(keep)), key=lambda i: (keep[i]["_x"], i))
        must += [by[0], by[-1], min(range(len(keep)), key=lambda i: (keep[i]["_tie"], i))]   # edges and the nearest surviving tie
        pick = []
        for i in must:
            if i not in pick: pick.append(i)
        pick = pick[:quota]
        rest = [i for i in range(len(keep)) if i not in pick]
        for j in range(len(rest) - 1, 0, -1):                  # Fisher-Yates with the template's own generator
            k = rng.below(j + 1)
            rest[j], rest[k] = rest[k], rest[j]
        pick += rest[:quota - len(pick)]
        chosen += [keep[i] for i in sorted(pick)]
    out = []
    for i, inst in enumerate(chosen):
        row = {"id": f"{tpl['id']}#{variant['id']}#{i:04d}", **{k: v for k, v in inst.items() if not k.startswith("_")}}
        if variant.get("kymmenpotenssit"):
            mv = variant["muuttujat"]
            row["p"] = {k: shown(v, mv[k]["sn"] if isinstance(mv[k]["sn"], int) else count_sn(v) or 1) if k in mv else v for k, v in row["p"].items()}
            if variant["tyyppi"] != "valinta":
                if row["sn"]: row["a"] = shown(row["a"], row["sn"])
                row["m"] = [{**m, "a": shown(m["a"], row["sn"])} for m in row["m"]]
        out.append(row)
    report = {"variantti": variant["id"], "ruudukko": grid_total, "jai": survivors, "valittu": len(out), "pudotettu": dropped,
              "kontekstit": {c["id"]: sum(1 for r in out if r["k"] == c["id"]) for c in ctxs}}
    return out, report


def build(tpl, units):
    err = validate(tpl, units)
    if err: raise Fail("; ".join(err))
    table, reports = [], []
    for variant in tpl["varianttia"]:
        rows, rep = generate_variant(units, tpl, variant)
        if variant["tyyppi"] == "valinta":
            entry = {"variantti": variant["id"], "paino": variant["paino"], "tarkistus": "valinta", "yksikko": "", "tyyppi": "valinta", "ilmentymat": rows,
                     "vaihtoehdot": [[o["id"], o.get("virhe")] for o in variant["vaihtoehdot"]]}
        else:
            entry = {"variantti": variant["id"], "paino": variant["paino"], "tarkistus": variant["vastaus"]["tarkistus"], "yksikko": variant["vastaus"]["yksikko"], "ilmentymat": rows}
        pic = picture(variant, tpl["kurssi"])
        if pic: entry["kuva"] = pic
        if variant.get("nappaimisto"): entry["nappaimisto"] = variant["nappaimisto"]
        table.append(entry)
        reports.append(rep)
    check_tests(tpl, units)
    return {"v": 1, "generaattori": VERSION, "id": tpl["id"], "n": tpl.get("n", DEFAULT_N), "variantit": table}, reports


def check_tests(tpl, units):
    """4.5: the hand-calculated tests, computed apart from the generator, must all match; one miss stops the build."""
    by = {v["id"]: v for v in tpl["varianttia"]}
    for t in tpl["testit"]:
        variant = by[t["variantti"]]
        if set(t["syote"]) != set(variant["muuttujat"]): raise Fail(f"testi {t['syote']}: muuttujat eivät täsmää")
        inst, why = make_instance(units, variant, t["syote"], t.get("konteksti"))
        if not inst: raise Fail(f"testi {t['variantti']} {t['syote']}: ilmentymä pudotettiin ({why})")
        if inst["a"] != t["vastaus"]: raise Fail(f"testi {t['variantti']} {t['syote']}: generaattori antoi {inst['a']}, käsin laskettu {t['vastaus']}")


def dumps(table):
    return json.dumps(table, ensure_ascii=False, separators=(",", ":"), sort_keys=False)


# ---- the commands ------------------------------------------------------------------------------------------------------
def template_files(names=()):
    if names: return [pathlib.Path(n) for n in names]
    return sorted(p for p in RUTIINIT.rglob("*.json") if p != UNITS_FILE)


def load(path):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def shard_files(files, shard):
    """The template files of part `shard` ("i/n") of `files`: balanced by the seconds of ci_durations.json (kind rutiini, key the path under rutiinit/), every file in exactly one part."""
    import ci_shard
    key = lambda f: f.relative_to(RUTIINIT).as_posix() if RUTIINIT in f.parents else f.name
    by = {key(f): f for f in files}
    return [by[k] for k in ci_shard.pick("rutiini", list(by), shard)]


def _check_file(path):
    """(line, failed) of one template file: built twice (determinism)."""
    f = pathlib.Path(path)
    try:
        units, tpl = Units(), load(f)
        a, reports = build(tpl, units)
        b, _ = build(tpl, units)
        if dumps(a) != dumps(b): raise Fail("kaksi rakennusta antoi eri taulukon (determinismi)")
        rows = sum(len(v["ilmentymat"]) for v in a["variantit"])
        return f"ok   {f.name}: {len(tpl['varianttia'])} varianttia, {rows} ilmentymää, pudotettu " + ", ".join(f"{r['variantti']} {sum(r['pudotettu'].values())}" for r in reports), 0
    except (Fail, KeyError, ValueError, OSError) as ex:
        return f"FAIL {f.name}: {ex}", 1


def check(names=(), shard=None):
    Units()   # the unit table itself is checked even when there is no template
    files = template_files(names)
    if shard: files = shard_files(files, shard)
    workers = min(len(files), os.cpu_count() or 1)
    if workers > 1 and "fork" in multiprocessing.get_all_start_methods():   # one file per process; a row order and a report do not depend on it
        with concurrent.futures.ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
            results = list(pool.map(_check_file, [str(f) for f in files]))
    else:
        results = [_check_file(f) for f in files]
    for line, _ in results: print(line)
    if not files: print("ei pohjia (rutiinit/): yksikkötaulukko tarkistettu")
    return 1 if any(bad for _, bad in results) else 0


def review(path):
    units = Units()
    tpl = load(path)
    table, reports = build(tpl, units)
    print(f"# Katselmointipaketti: {tpl['id']}\n\nGeneraattori {VERSION}, siemen {tpl['siemen']}, n {tpl.get('n', DEFAULT_N)}. Kaikki rivit; luvut merkkijonoja.\n")
    for v, rep in zip(table["variantit"], reports):
        rows = v["ilmentymat"]
        print(f"## {rep['variantti']}\n\nRuudukko {rep['ruudukko']}, ehdot läpäisi {rep['jai']}, valittu {rep['valittu']}. Pudotettu syittäin: {rep['pudotettu'] or '-'}.\n")
        print("Kontekstit: " + ", ".join(f"{k} {n}" for k, n in rep["kontekstit"].items()) + "\n")
        names = list(rows[0]["p"])
        for n in names:
            vals = sorted((Fraction(r["p"][n]) for r in rows))
            print(f"- {n}: pienin {float(vals[0]):g}, suurin {float(vals[-1]):g}, mediaani {float(vals[len(vals) // 2]):g}")
        if v.get("tyyppi") == "valinta":
            from collections import Counter
            print("- vaihtoehdot (id → virhe-tunnus): " + ", ".join(f"{i}→{e or '-'}" for i, e in v["vaihtoehdot"]) + "\n- oikeat vaihtoehdot: " + ", ".join(f"{k} {n}" for k, n in sorted(Counter(r["a"] for r in rows).items())))
            if v.get("kuva"): print(f"- kuva: {v['kuva']['src']} ({v['kuva']['w']}×{v['kuva']['h']})")
            print("\n| id | k | " + " | ".join(names) + " | oikea |\n|---|---|" + "---|" * len(names) + "---|")
            for r in rows: print(f"| {r['id']} | {r['k']} | " + " | ".join(r["p"][n] for n in names) + f" | {r['a']} |")
            print()
            continue
        ans = sorted(Fraction(r["a"]) for r in rows)
        if v.get("kuva"): print(f"- kuva: {v['kuva']['src']} ({v['kuva']['w']}×{v['kuva']['h']})")
        print(f"- vastaus ({v['yksikko']}, {v['tarkistus']}): pienin {float(ans[0]):g}, suurin {float(ans[-1]):g}, mediaani {float(ans[len(ans) // 2]):g}\n")
        print("| id | k | " + " | ".join(names) + " | vastaus | sn | virhearvot |\n|---|---|" + "---|" * len(names) + "---|---|---|")
        for r in rows:
            print(f"| {r['id']} | {r['k']} | " + " | ".join(r["p"][n] for n in names) + f" | {r['a']} | {r['sn']} | " + ", ".join(f"{m['id']}={m['a']}" for m in r["m"]) + " |")
        print()
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("files", nargs="*"); c.add_argument("--shard", help="i/n: only the i-th of n parts of the template files (CI; every file is in exactly one part)")
    b = sub.add_parser("build"); b.add_argument("file"); b.add_argument("-o", "--out")
    r = sub.add_parser("review"); r.add_argument("file")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "check": return check(a.files, a.shard)
        if a.cmd == "review": return review(a.file)
        table, _ = build(load(a.file), Units())
        text = dumps(table)
        if a.out: pathlib.Path(a.out).write_text(text, encoding="utf-8")
        else: print(text)
        return 0
    except Fail as ex:
        print(f"FAIL {ex}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
