"""The Python mirror of the experiment export (work queue 52.1; templates/inquiry.js part 3c, window.flExport).

The exported table of an experiment with an `export` key is a CSV that Graphical Analysis Pro opens (header
`h (m),p (kPa)`, comma separator, decimal point, no meta row; teacher 2026-12-05 "a toimii", 2026-12-13 "toimii vienti - ok").
A column with `noise` (sigma) carries a built-in scatter (teacher B 255: the student does not choose it). The scatter is a
function of the experiment's state, never a random number, so the same state gives the same number on every device and
every number a student can get can be checked once (test_export_noise.py):

    key   = "<page>|<experiment id>|<column key>|<locked name=value, sorted by name, joined by ,>|<vary>=<value>"
    s     = FNV-1a 32 bit of the key (UTF-8)
    u1,u2 = two numbers of mulberry32(s)
    z     = clamp(sqrt(-2 ln u1) cos(2 pi u2), -2, 2)
    value = round(true + sigma * z, decimals)

Numbers are written with the column's `decimals` and without trailing zeros (4, 151.7). Nothing here reads a clock or a
random source. Plan: docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md chapter 6."""
import math
from decimal import Decimal, ROUND_HALF_UP

CLIP = 2.0


def fnv1a(text):
    h = 0x811C9DC5
    for b in text.encode("utf-8"):
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h


def mulberry32(seed):
    a = seed & 0xFFFFFFFF
    def nxt():
        nonlocal a
        a = (a + 0x6D2B79F5) & 0xFFFFFFFF
        t = ((a ^ (a >> 15)) * (1 | a)) & 0xFFFFFFFF
        t = ((t + (((t ^ (t >> 7)) * (61 | t)) & 0xFFFFFFFF)) & 0xFFFFFFFF) ^ t
        return (((t ^ (t >> 14)) & 0xFFFFFFFF)) / 4294967296
    return nxt


def short(v):
    """A parameter value as the shortest decimal (4, 0.5): part of a scatter key."""
    r = round(float(v), 6)
    return str(int(r)) if r == int(r) else repr(r)


def key_of(page, exp_id, column, locked, vary, value):
    """locked: {name: value}; sorted by name."""
    lk = ",".join(f"{k}={short(v)}" for k, v in sorted(locked.items()))
    return f"{page}|{exp_id}|{column}|{lk}|{vary}={short(value)}"


def z_of(key):
    nxt = mulberry32(fnv1a(key))
    u1 = nxt() or 1 / 4294967296
    u2 = nxt()
    z = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
    return max(-CLIP, min(CLIP, z))


def fmt(x, decimals):
    """Half up on the exact binary value, as JavaScript's toFixed, then without trailing zeros."""
    s = str(Decimal(x).quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP))
    if "." in s: s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def noisy(true, sigma, key):
    return true + sigma * z_of(key)


def header(columns):
    return ",".join(f"{c['name']} ({c['unit']})" if c.get("unit") else c["name"] for c in columns)


def number(v):
    """The value as a finite number, else None (a missing reading; a NaN comes back from localStorage as null)."""
    if v is None or isinstance(v, bool) or v == "": return None
    try: x = float(v)
    except (TypeError, ValueError): return None
    return x if math.isfinite(x) else None


def csv_text(page, exp_id, columns, locked, vary, rows):
    """rows: [{vary: value, <measure key>: true value}] as the page records them; columns: the `export.columns` list."""
    out = [header(columns)]
    for r in rows:
        values = [number(r.get("vary" if c["key"] == vary else c["key"])) for c in columns]
        if None in values: continue   # never 0, NaN or an empty line in the file
        cells = []
        for c, v in zip(columns, values):
            if c.get("noise") and c["key"] != vary:
                v = noisy(v, c["noise"], key_of(page, exp_id, c["key"], locked, vary, r["vary"]))
            cells.append(fmt(v, c.get("decimals", 1)))
        out.append(",".join(cells))
    return "\n".join(out) + "\n"


def filename(page, n, scatter, tags):
    """ruukkilabra-<page>-koe<n>-<tag>.csv; tags = (without scatter, with scatter) in the page's language."""
    return f"ruukkilabra-{page}-koe{n}-{tags[1] if scatter else tags[0]}.csv"
