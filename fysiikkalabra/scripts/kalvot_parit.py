"""The pairing of the Finnish and English lesson slides (work queue 116.1): the EN+FI decks are generated from the two
sources, never written. Slides pair by their id; the blocks of a column by their "id" when they have one, else by place,
and only when the two have the same kind, step, figure and length. A paired text must carry the same formulas, so two
blocks that changed places do not pass. kalvot_enfi.json (beside the English source, optional) holds what the two
languages' decks do not need: shorter lines for the bilingual slide and a slide's own layout. A null instead of a line
drops the Finnish block or list item that holds it (a formula the other language writes inside its sentence). Where the
two sources differ only in how they write the same thing (a unit as a word, a symbol named in one language only), the
slide's "same": {"left 1": "why"} says that a person has read both and the pairing may pass there (116.3).

  python scripts/kalvot_parit.py                 how the 256 sources differ (every chapter with both languages)
  python scripts/kalvot_parit.py --report FILE   the same as a Markdown report
"side": ["left block text", …] puts those blocks under the picture, for a slide too tall otherwise; where that is not enough,
"split": "a block's English text" makes the slide two, from that block on, for a slide too full for both languages (116.3);
the Finnish and English decks keep the one slide, and the switch keeps the place.
"""
import collections, functools, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import i18n

ADJUST = "kalvot_enfi.json"
TERMS = i18n.ROOT / "assets/shared/oppituntikalvot/avainsanat.json"


class Pair:
    """One text in the two languages; fi is "" when the line needs no Finnish (a formula, a number, the same words)."""
    bar = False                             # a slide with a vocabulary bar (kalvot_sanasto.py): the terms are marked by the bar
    def __init__(self, en, fi): self.en, self.fi = en, fi


MATH = re.compile(r"\$([^$]*)\$")
LABEL = re.compile(r"^(\*\*(?:[A-D][.:]?|[a-d]\))\*\*)\s*")
LETTERS = re.compile(r"[^\W\d_]{2,}")


def words(t):
    return LETTERS.findall(MATH.sub(" ", t).replace("**", " "))


def pair(en, fi):
    if en is None or fi is None: raise ValueError(f"a text in one language only: {en!r} / {fi!r}")
    if not words(en) and not words(fi): return Pair(en, "")
    if en == fi: return Pair(en, "")
    m, n = LABEL.match(en), LABEL.match(fi)
    # "**A**" stands before the English line; not so where one line lists several choices ("**A** …, **B** …")
    if m and n and m[1].rstrip(".:*") == n[1].rstrip(".:*") and not re.search(r"\*\*[A-D][.:]?\*\*", fi[n.end():]):
        fi = fi[n.end():]
        fi = fi[:1].upper() + fi[1:]     # "**C:** kun …" starts a line of its own without the label
    return Pair(en, fi)


def formulas(t):
    """The formulas of a text, without what differs between the languages: the decimal mark, words in \\text{}, spaces."""
    out = []
    for f in MATH.findall(t):
        f = f.replace("{,}", ".")
        f = re.sub(r"\\(?:text|mathrm)\{[^{}]*\}", "T", f)
        out.append(re.sub(r"\\[ ,;]|\s", "", f))
    return sorted(out)


def math_key(tex):
    return formulas(f"${tex}$")


def phrases(tex):
    """The words of a display formula that are a phrase of the language ("kN taaksepäin"), not a unit or a subscript."""
    return [p for p in re.findall(r"\\text\{([^{}]*)\}", tex) if re.search(r"\S\s+[^\W\d_]{2,}|^\s+[^\W\d_]{2,}", p)]


KINDS_OF_BLOCK = ("p", "h", "math", "answer", "symbols", "list", "fig", "img", "options")


def signature(b):
    kind = next((k for k in KINDS_OF_BLOCK if k in b), None)
    v = b.get(kind)
    size = len(v) if kind in ("symbols", "list", "options") else 0
    return (kind, b.get("f", True), v if kind in ("fig", "img") else None, size)


def differences(en, fi, path=""):
    """What keeps two slides from pairing: [(where, what)]."""
    out = []
    for side in ("left", "right"):
        a, b = en.get(side, []), fi.get(side, [])
        if len(a) != len(b):
            out.append((side, f"{len(a)} blocks in English, {len(b)} in Finnish")); continue
        b = ordered(a, b)
        for i, (x, y) in enumerate(zip(a, b)):
            where = f"{side} {i + 1}"
            sx, sy = signature(x), signature(y)
            if sx != sy: out.append((where, f"block {sx} in English, {sy} in Finnish")); continue
            for k in ("p", "h", "answer"):
                if k in x and formulas(x[k]) != formulas(y[k]): out.append((where, f"other formulas: {x[k]!r} / {y[k]!r}"))
            if "math" in x and math_key(x["math"]) != math_key(y["math"]): out.append((where, f"another formula: {x['math']!r} / {y['math']!r}"))
            for k in ("list",):
                for u, v in zip(x.get(k, []), y.get(k, [])):
                    if formulas(u) != formulas(v): out.append((where, f"other formulas in a list item: {u!r} / {v!r}"))
            for u, v in zip(x.get("symbols", []), y.get("symbols", [])):
                if formulas(u[0]) != formulas(v[0]): out.append((where, f"another symbol: {u[0]!r} / {v[0]!r}"))
            for u, v in zip(x.get("options", []), y.get("options", [])):
                if (u.get("fig"), bool(u.get("right"))) != (v.get("fig"), bool(v.get("right"))) or formulas(u.get("text", "")) != formulas(v.get("text", "")):
                    out.append((where, f"another option: {u} / {v}"))
    for k in ("fig", "poster", "sim"):
        if en.get(k) != fi.get(k): out.append((k, f"{en.get(k)!r} / {fi.get(k)!r}"))
    if len(en.get("keys", [])) != len(fi.get("keys", [])): out.append(("keys", "not as many"))
    return out


def ordered(a, b):
    """b in the order of a when every block of both has an "id"; else as it is."""
    if a and all("id" in x for x in a) and all("id" in x for x in b):
        by = {x["id"]: x for x in b}
        if set(by) == {x["id"] for x in a}: return [by[x["id"]] for x in a]
    return b


def adjustments(folder):
    f = folder / ADJUST
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {"slides": {}}


DROP = object()


def adjust(slide, table):
    """The slide with the bilingual deck's own shorter lines: {"old source string": "new"}; every one must be there. A null
    "new" drops the block or list item that holds the string."""
    used = set()

    def walk(o):
        if isinstance(o, str):
            if o in table: used.add(o); return DROP if table[o] is None else table[o]
            return o
        if isinstance(o, list): return [y for y in map(walk, o) if y is not DROP]
        if isinstance(o, dict):
            out = {k: (v if k in ("id", "type", "fig", "poster") else walk(v)) for k, v in o.items()}
            return DROP if any(v is DROP for v in out.values()) else out
        return o
    out = walk(slide)
    if set(table) - used: raise ValueError(f"{ADJUST}: {slide.get('id')}: no such text on the slide: {sorted(set(table) - used)}")
    return out


def merge(en, fi, adjust_of, name_of, notes=True):
    """The bilingual deck of two loaded decks (numbers filled in): the English one with a Pair in every text's place.
    name_of(slide, lang): the name on the slide's badge in that language."""
    ids = [(s.get("id"), s["type"]) for s in en["slides"]]
    if ids != [(s.get("id"), s["type"]) for s in fi["slides"]]: raise ValueError(f"{en['id']}: the two decks have other slides")
    unknown = set(adjust_of["slides"]) - {i for i, _ in ids}
    if unknown: raise ValueError(f"{en['id']}: {ADJUST} names no slide of the deck: {sorted(unknown)}")
    out = {"id": en["id"], "title": pair(en["title"], fi["title"]), "slides": []}
    for a, b in zip(en["slides"], fi["slides"]):
        own = adjust_of["slides"].get(a["id"], {})
        drops = {k: None for k, v in own.get("fi", {}).items() if v is None}
        found = differences(a, adjust(b, drops) if drops else b)     # the sources as they are: a new line never makes two pair
        same = own.get("same", {})       # places a person has read in both languages and accepted, with the reason
        if set(same) - {w for w, _ in found}: raise ValueError(f"{en['id']} {a['id']}: {ADJUST} \"same\": the sources no longer differ at {sorted(set(same) - {w for w, _ in found})}")
        bad = [(w, x) for w, x in found if w not in same]
        if bad: raise ValueError(f"{en['id']} {a['id']}: the languages do not pair: " + "; ".join(f"{w}: {x}" for w, x in bad))
        a, b = adjust(a, own.get("en", {})), adjust(b, own.get("fi", {}))
        for side in ("left", "right"):     # an accepted difference never leaves a block without its pair
            if len(a.get(side, [])) != len(b.get(side, [])): raise ValueError(f"{en['id']} {a['id']}: {side}: not as many blocks in the two languages")
        s = {k: v for k, v in a.items() if k not in ("left", "right", "notes")}
        for k in ("title", "eyebrow"):
            if k in a: s[k] = pair(a[k], b.get(k))
        e = s.get("eyebrow")             # "FY3 · chapter 1" / "FY3 · luku 1": the course once
        if e and e.fi.split(" · ")[0] == e.en.split(" · ")[0]: e.fi = " · ".join(e.fi.split(" · ")[1:])
        if "keys" in a: s["keys"] = [pair(x, y) for x, y in zip(a["keys"], b["keys"])]
        s["box"] = pair(name_of(a, "en"), name_of(b, "fi"))
        s["pairs"] = True
        if "cols" in own: s["cols"] = own["cols"]
        if "class" in own: s["class"] = own["class"]
        gloss = dict(own.get("gloss", {}))
        for side in ("left", "right"):
            if side not in a: continue
            s[side] = []
            for x, y in zip(a[side], ordered(a[side], b.get(side, []))):
                block = dict(x)
                for k in ("p", "h", "answer"):
                    if k in x: block[k] = pair(x[k], y[k])
                if "list" in x: block["list"] = [pair(u, v) for u, v in zip(x["list"], y["list"])]
                if "symbols" in x: block["symbols"] = [[u[0], pair(u[1], v[1])] for u, v in zip(x["symbols"], y["symbols"])]
                if "options" in x:
                    block["options"] = [{**u, "text": pair(u["text"], v["text"])} if "text" in u else u for u, v in zip(x["options"], y["options"])]
                if "math" in x:
                    words_fi = gloss.pop(y["math"], None)
                    if words_fi: block["gloss"] = words_fi
                    elif phrases(x["math"]) != phrases(y["math"]) and phrases(y["math"]):
                        raise ValueError(f"{en['id']} {a['id']}: the formula has words; give them in {ADJUST} \"gloss\": {y['math']!r}")
                s[side].append(block)
        for text in own.get("side", []):        # a left block that goes under the picture, so a tall slide fits
            hit = [n for n, x in enumerate(a.get("left", [])) if text in x.values()]
            if not hit: raise ValueError(f"{en['id']} {a['id']}: {ADJUST} \"side\": no such block on the left: {text!r}")
            s.setdefault("right", []).append(s["left"].pop(hit[0] - (len(a["left"]) - len(s["left"]))))
        if gloss: raise ValueError(f"{en['id']} {a['id']}: {ADJUST} gloss: no such formula: {sorted(gloss)}")
        if notes and (a.get("notes") or b.get("notes")): s["notes"] = pair(a.get("notes", ""), b.get("notes", ""))
        out["slides"] += split(s, a, own["split"], en["id"]) if "split" in own else [s]
    return out


PICTURES = ("fig", "img", "options")


def split(s, a, at, chapter):
    """The slide `s` as two: the column's blocks from the one that holds the source string `at` go to the second. Pictures
    and picture options stand on both, as they are (never a step of their own again); the other column's texts go along."""
    where = next(((side, i) for side in ("left", "right") for i, x in enumerate(a.get(side, []))
                  if at in x.values() or at in x.get("list", [])), None)
    if not where: raise ValueError(f"{chapter} {s['id']}: {ADJUST} \"split\": no such block: {at!r}")
    side, i = where
    still = lambda blocks: [{**x, "f": False} for x in blocks if any(k in x for k in PICTURES)]
    one, two = dict(s), {k: v for k, v in s.items() if k != "notes"}
    one[side], two[side] = s[side][:i], still(s[side][:i]) + s[side][i:]
    other = "right" if side == "left" else "left"
    if other in s:
        one[other] = [x for x in s[other] if any(k in x for k in PICTURES)]
        two[other] = [x if not any(k in x for k in PICTURES) else {**x, "f": False} for x in s[other]]
    for n, part in enumerate((one, two), 1):
        if "title" in s: part["title"] = Pair(f"{s['title'].en} ({n}/2)", s["title"].fi)
    two["id"], two["of"] = f"{s['id']}-2", s["id"]
    return [one, two]


# ---------- key terms ----------

@functools.lru_cache(maxsize=4)
def _compiled(source):
    """The table of one text of the terms file. Kept, because the slides ask for it at every **bold** piece, and `re`'s own
    cache holds only 512 patterns: with more terms than that every call compiled all of them again (most of the build's time)."""
    return tuple((t["id"], {l: re.compile(rf"(?:the |a |an )?(?:{t[l]})" if l == "en" else t[l], re.I) for l in ("en", "fi")})
                 for t in json.loads(source))


def terms():
    return _compiled(TERMS.read_text(encoding="utf-8"))   # read every time: a changed file is compiled again


def term_of(bold, lang, table):
    """The concept a **bold** piece is, or None: only a whole piece that is a term (with its endings) is one."""
    t = re.sub(r"\s+", " ", bold.replace("\xad", "")).strip().rstrip(".,:;")
    return next((i for i, rx in table if rx[lang].fullmatch(t)), None)


def concepts(t, lang, table):
    return collections.Counter(c for c in (term_of(b, lang, table) for b in re.findall(r"\*\*(.+?)\*\*", t)) if c)


def pairs_of(deck):
    """Every Pair of a merged deck with its place."""
    def walk(o, where):
        if isinstance(o, Pair): yield where, o
        elif isinstance(o, list):
            for i, x in enumerate(o): yield from walk(x, f"{where}[{i}]")
        elif isinstance(o, dict):
            for k, v in o.items(): yield from walk(v, f"{where}.{k}" if where else k)
    for s in deck["slides"]:
        yield from walk({k: v for k, v in s.items() if k != "notes"}, s["id"])


# ---------- the report over every chapter ----------

def sources():
    base = i18n.ROOT / "content"
    fi = {p.parent.relative_to(base / "fi").as_posix(): p for p in (base / "fi").glob("*/*/kalvot.json")}
    en = {p.parent.relative_to(base / "en").as_posix(): p for p in (base / "en").glob("*/*/kalvot.json")}
    return fi, en


def compare(a, b):
    """The differences of two source files (English a, Finnish b) as [(kind, slide, text)]; kind: "stops" (the EN+FI deck
    cannot be built as the sources are), "layout" (a difference the generator handles), "terms" (key terms)."""
    out, table = [], terms()
    sa, sb = a["slides"], b["slides"]
    if [s.get("id") for s in sa] != [s.get("id") for s in sb]: return [("stops", "-", "other slides")]
    for x, y in zip(sa, sb):
        sid = x["id"]
        if x["type"] != y["type"]: out.append(("stops", sid, f"type {x['type']} / {y['type']}"))
        for w, t in differences(x, y): out.append(("stops", sid, f"{w}: {t}"))
        for k in ("box", "cols", "pen", "crop", "start"):
            if (k in x) != (k in y) or (k in ("cols", "pen") and x.get(k) != y.get(k)):
                out.append(("layout", sid, f"{k}: {x.get(k)!r} in English, {y.get(k)!r} in Finnish"))
        for side in ("left", "right"):
            if len(x.get(side, [])) != len(y.get(side, [])): continue
            for u, v in zip(x.get(side, []), y.get(side, [])):
                if "math" in u and "math" in v and phrases(u["math"]) != phrases(v["math"]):
                    out.append(("layout", sid, f"words inside a formula: {phrases(v['math'])}"))
                if "p" in u and "p" in v:
                    ca, cb = concepts(u["p"], "en", table), concepts(v["p"], "fi", table)
                    if set(ca) != set(cb): out.append(("terms", sid, f"{sorted(ca)} / {sorted(cb)}: {u['p']!r}"))
    return out


def report():
    fi, en = sources()
    load = lambda p: json.loads(p.read_text(encoding="utf-8"))
    both = sorted(set(fi) & set(en), key=lambda k: (k.split("/")[0], int(k.rsplit("-", 1)[1]) if k.rsplit("-", 1)[1].isdigit() else 0, k))
    found = {k: compare(load(en[k]), load(fi[k])) for k in both}
    slides = sum(len(load(en[k])["slides"]) for k in both)
    stops = [k for k in both if any(t == "stops" for t, _, _ in found[k])]
    lines = ["# FI ja EN: kalvorakenteiden vertailu", "",
             "Tuotettu komennolla `python scripts/kalvot_parit.py --report <tiedosto>`; ei muokata käsin. Parit tehdään dian",
             "tunnisteella, lohkot paikan ja allekirjoituksen (laji, paljastusvaihe, kuva, pituus) mukaan ja tekstit tarkistetaan",
             "kaavojen samuudella.", "",
             f"- Lukuja, joilla on suomi: **{len(fi)}**, englanti: **{len(en)}**, molemmat: **{len(both)}**.",
             f"- Vain toinen kieli: {sorted(set(fi) ^ set(en)) or 'ei yhtään'}.",
             f"- Dioja (molemmilla kielillä): **{slides}**; dian tunniste ja järjestys samat kaikissa: "
             f"**{'kyllä' if not any('other slides' in x for v in found.values() for _, _, x in v) else 'ei'}**.",
             f"- Lukuja, joiden EN+FI-esitys syntyy sellaisenaan: **{len(both) - len(stops)}** / {len(both)}.",
             f"- Lukuja, joissa on kohta, joka pitää ensin ratkaista (`stops`): **{len(stops)}**.", ""]
    for kind, head in (("stops", "## Kohdat, jotka estävät parituksen"), ("layout", "## Erot, jotka generaattori hoitaa"),
                       ("terms", "## Avainsanat eri tavalla lihavoitu (tarkistetaan käsin laajennuksessa)")):
        rows = [(k, s, t) for k in both for k2, s, t in found[k] if k2 == kind]
        lines += [head, "", f"{len(rows)} kohtaa, {len({r[0] for r in rows})} luvussa.", ""]
        if kind == "layout":
            count = collections.Counter(t.split(":")[0] for _, _, t in rows)
            lines += [f"- `{k}`: {n}" for k, n in sorted(count.items())] + [""]
            rows = [r for r in rows if not r[2].startswith("box:")]
            if rows: lines += ["Muut kuin laatikon nimi (`box`, asetettu vain toisessa kielessä):", ""]
        lines += [f"- `{k}` `{s}`: {t}" for k, s, t in rows] + [""]
    return "\n".join(lines)


if __name__ == "__main__":
    text = report()
    if "--report" in sys.argv:
        out = pathlib.Path(sys.argv[sys.argv.index("--report") + 1]); out.write_text(text, encoding="utf-8"); print("wrote", out)
    else:
        print(text)
