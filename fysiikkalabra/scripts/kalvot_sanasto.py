"""The vocabulary bar of the EN+FI lesson slides (work queue 119). A deck with kalvot_sanasto.json beside its English source
is shown in English, with the Finnish terms of each slide in a bar under it; the Finnish lines stay on the page for reading
mode and the translation (key T). The file is the choice of terms, never a copy of the deck:

  {"slides": {"massa": [["net-force"], ["mass"], ["acceleration", "right2"]], "karry": []}}

Every slide is listed (an empty list: no bar). A term is an id of assets/shared/oppituntikalvot/sanasto.json, in the order of
the bar; a second value is the step it appears at: the name of a step on the slide ("g1"), or a block ("left2", "right1", the
column's n:th block), whose own step it then shares, or a row of a list ("left1.3"), which then has that step alone. A term without a step is there from the start."""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import i18n, kalvot_parit as parit

FILE = "kalvot_sanasto.json"
WORDS = i18n.ROOT / "assets/shared/oppituntikalvot/sanasto.json"
MOST = 5                                    # the commission's section 6
MARK = ("\x01", "\x02")                     # a term in a line of text: oppituntikalvot.md makes it <b class="key-term">
MATHS = re.compile(r"(\$[^$]*\$)")
BLOCK = re.compile(r"(left|right)(\d+)(?:\.(\d+))?")


def of(folder):
    """The deck's choice of terms, None for a deck that has none (its EN+FI slides are as before)."""
    f = folder / FILE
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def table():
    return json.loads(WORDS.read_text(encoding="utf-8"))


def layout_free(adjust):
    """kalvot_enfi.json without what only the old two-language layout needs: the bar's slides are the English slides."""
    keep = lambda own: {**{k: own[k] for k in ("same", "gloss") if k in own}, **({"fi": d} if (d := {k: v for k, v in own.get("fi", {}).items() if v is None}) else {})}
    return {"slides": {sid: keep(own) for sid, own in adjust["slides"].items()}}


def pattern(term):
    """How a term is found in a line: its own "match", else its English words with an optional plural."""
    return re.compile(rf"(?<![\w-])(?:{term.get('match') or re.escape(term['en']) + '(?:e?s)?'})(?![\w-])", re.I)


def mark(pair, rx):
    """Marks the first place of a term in the English line, outside formulas. True if it was there."""
    parts = MATHS.split(pair.en)
    for i in range(0, len(parts), 2):
        m = rx.search(parts[i])
        if m:
            parts[i] = parts[i][:m.start()] + MARK[0] + m[0] + MARK[1] + parts[i][m.end():]
            pair.en = "".join(parts)
            return True
    return False


def lines(slide):
    """Every text line of a slide with the step of its block (None: there from the start)."""
    for k in slide.get("keys", []): yield k, None
    for side in ("left", "right"):
        for b in slide.get(side, []):
            if b.get("read"): continue
            f = b.get("f", True)
            step = f if isinstance(f, str) else None
            for k in ("p", "h", "answer"):
                if isinstance(b.get(k), parit.Pair): yield b[k], step
            for i, x in enumerate(b.get("list", []), 1): yield x, b.get("item_f", {}).get(i, step)
            for _, x in b.get("symbols", []): yield x, step
            for o in b.get("options", []):
                if "text" in o: yield o["text"], step


def early(slide, rx):
    """True when the slide says the term only in a later step: in the bar from the start it would come too soon."""
    said = lambda p: bool(rx.search(MATHS.sub(" ", p.en)))
    if any(isinstance(slide.get(k), parit.Pair) and said(slide[k]) for k in ("title", "eyebrow")): return False
    later, now = False, False
    for side in ("left", "right"):
        for b in slide.get(side, []):
            if b.get("read"): continue
            hit = any(said(p) for _, p in parit.pairs_of({"slides": [{"id": "x", **b}]}))
            if b.get("f", True) is False: now = now or hit
            else: later = later or hit
    return later and not now and not any(said(k) for k in slide.get("keys", []))


def picture_words(folder):
    """The Finnish words of the deck's pictures: the keys of the figure dictionaries beside the English source."""
    out = set()
    for name in ("figures.json", "kalvot_figures.json"):
        f = folder / name
        if f.is_file(): out |= set(json.loads(f.read_text(encoding="utf-8")))
    return out


def choices(deck, choice, pictured):
    """A prediction whose choices have their words inside the picture: the same words in Finnish, for the translation."""
    listed = choice.get("choices", {})
    slides = {s["id"]: s for s in deck["slides"]}
    for sid, rows in listed.items():
        where = f"{deck['id']} {sid}: {FILE} choices"
        if not slides.get(sid, {}).get("vocab"): raise ValueError(f"{where}: no slide with a bar")
        for _, *said in rows:
            lost = [w for w in said if w not in pictured]
            if lost or not said: raise ValueError(f"{where}: not the words of the Finnish pictures: {lost}")
        slides[sid]["choices"] = rows


def apply(deck, choice, words, pictured=frozenset()):
    """The merged deck (kalvot_parit.merge) with each slide's bar in "vocab" and its terms marked in the English text."""
    ids = [s["id"] for s in deck["slides"]]
    missing, unknown = [i for i in ids if i not in choice["slides"]], sorted(set(choice["slides"]) - set(ids))
    if missing: raise ValueError(f"{deck['id']}: {FILE}: slides not listed: {missing}")
    if unknown: raise ValueError(f"{deck['id']}: {FILE} names no slide of the deck: {unknown}")
    for s in deck["slides"]:
        where = f"{deck['id']} {s['id']}: {FILE}"
        chosen = choice["slides"][s["id"]]
        if len(chosen) > MOST: raise ValueError(f"{where}: more than {MOST} terms")
        s["bar"], s["vocab"], seen = True, [], set()
        for row in chosen:
            tid, step = (row + [None])[:2]
            term = words.get(tid)
            if term is None: raise ValueError(f"{where}: no such term in {WORDS.name}: {tid!r}")
            if not term.get("en") or not term.get("fi"): raise ValueError(f"{where}: {tid}: a term needs both languages")
            said = {term["en"].lower(), term["fi"].lower().replace("\xad", "")}
            if said & seen: raise ValueError(f"{where}: {tid}: the term stands twice")
            seen |= said
            m = BLOCK.fullmatch(step or "")
            if m:
                column, n, row = s.get(m[1], []), int(m[2]), int(m[3] or 0)
                if not 1 <= n <= len(column) or (m[3] and not 1 <= row <= len(column[n - 1].get("list", []))): raise ValueError(f"{where}: {tid}: no block {step}")
                f = column[n - 1].get("f", True)
                if f is False: raise ValueError(f"{where}: {tid}: the block {step} shows at once")
                if m[3]:                    # one row of a list; a list that is one group keeps its own step
                    if f is True: f = column[n - 1].setdefault("item_f", {}).setdefault(row, f"t-{step}")
                elif f is True: column[n - 1]["f"] = f = f"t-{step}"
                step = f
            s["vocab"].append({"en": term["en"], "fi": term["fi"], "step": step, "rx": pattern(term)})
        for _, pair in parit.pairs_of({"slides": [s]}): pair.bar = True
        for v in s["vocab"]:
            rx = v.pop("rx")
            if v["step"] is None and early(s, rx): raise ValueError(f"{where}: {v['en']}: the term would show before the step whose text says it")
            any(mark(pair, rx) for pair, at in lines(s) if v["step"] is None or at == v["step"])
    choices(deck, choice, pictured)
    return deck
