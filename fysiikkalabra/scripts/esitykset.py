"""The catalogue of the presentations (ruukkilab.fi/esitykset), made from the presentations themselves (work queue 87.3, teacher 2026-12-13, B 413 and B 451;
plan docs/audits/2026-12-13-esitykset/ D.2 and C.1).

  python scripts/esitykset.py              check every presentation and print what the catalogue would hold
  python scripts/esitykset.py --write DIR  write DIR/esitykset.json and DIR/index.html (build.py does this into site/esitykset/)

Nothing here is typed twice. Read from the presentation's HTML (so it cannot grow old):
  slides (section.slide, or g.scene for the animation), reveal steps (.f, data-f groups share a step: the rule of kalvot.js and of test_esitykset.py),
  languages (<l-t lang>, .L[lang]), the date of the last change (git log -1 for the file; left out when the clone is shallow or the file is not in git,
  never the modification time), the preview (esikatselu/<deck>-<lang>.webp, made by scripts/esitykset_esikatselut.py; no <img> when the file is not there).
Written by hand on the <html> element of each presentation (the teacher's own words; this file only reads them):
  data-fi-title / data-en-title        the title                           data-fi-kortti / data-en-kortti      the text of the card
  data-fi-kysymys / data-en-kysymys    the central question                data-fi-yleisö / data-en-yleisö      the audience
  data-kesto                           minutes, the presenter's estimate (not measured; the card says "n." / "about")
  data-ryhma                           1, 2, 3: the three questions of the portfolio (GROUPS); 4: a presentation that answers none of them
assets/shared/esitykset/index.html is the template of the page: the line <!--KORTIT--> is replaced by the cards. A new presentation needs its attributes and
nothing else (a presentation not named in ORDER is listed last in its group). Work queue 87.21 (teacher 2026-12-25): the card shows the title, the question, one
row of minutes, slides and audience, and the buttons; the text of the card (kortti) and the date of the last change stay in esitykset.json only. The Lue (read) button of a card is written for a presentation of kalvot.js (the reading mode is in it; work queue 87.4);
the two decks with an engine of their own have none yet. No fetch at run time: the cards are plain HTML, so the page works from file:// too."""
import html, json, pathlib, re, subprocess, sys
from html.parser import HTMLParser

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
EX = ROOT / "assets/shared/esitykset"
LANGS = ("fi", "en")
MARK = "<!--KORTIT-->"

# The three questions of the portfolio, and a fourth group for what answers none of them (the teacher decides which presentation goes where: data-ryhma).
GROUPS = {
    1: ("Miten opiskelijat oppivat?", "How do students learn?"),
    2: ("Miten digitaaliset ympäristöt tukevat oppimista?", "How do digital environments support learning?"),
    3: ("Miten tekoäly voi auttaa rakentamaan oppimisympäristöjä vastuullisesti?", "How can AI help to build learning environments responsibly?"),
    4: ("Muut esitykset", "Other presentations"),
}
# The order the teacher has had in the list so far (file names without .html); a new one comes last in its group, by name.
ORDER = ["kielitietoinen-fysiikan-opetus", "flare", "ruukkilabran-pedagogiikka", "reflective-education-in-the-ai-era", "tekoalyagentit",
         "kehitystyon-organisointi", "kiviruukin-lukion-painotus", "kiviruukin-lukio-9lk"]
FIELDS = ("title", "kortti", "kysymys", "yleisö")
# The words of the card itself (fi, en).
TXT = {
    "present": ("Avaa esitys", "Open presentation"), "read": ("Lue tekstinä", "Read as text"),
    "slides": ("{n} diaa", "{n} slides"), "scenes": ("{n} kohtausta", "{n} scenes"),
    "minutes": ("n. {n} min", "about {n} min"), "audience": ("Yleisö: {s}", "Audience: {s}"),
}
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


class Scan(HTMLParser):
    """One pass over a presentation: <html> attributes, slides (or scenes), reveal steps, languages, duplicate slide ids."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = {}; self.slides = 0; self.scenes = 0; self.steps = 0; self.langs = set(); self.ids = []
        self._keys = None; self.kalvot = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs); cls = (a.get("class") or "").split()
        if tag == "html" and not self.root: self.root = a
        if tag == "script" and (a.get("src") or "").endswith("kalvot.js"): self.kalvot = True
        if tag == "section" and "slide" in cls:
            self.slides += 1; self._keys = set()
            if a.get("id"): self.ids.append(a["id"])
        if tag == "g" and "scene" in cls: self.scenes += 1
        if self._keys is not None and "f" in cls:      # kalvot.js: an .f without data-f is a step of its own, .f with the same data-f share one
            k = a.get("data-f")
            if k is None: self.steps += 1
            elif k not in self._keys: self._keys.add(k); self.steps += 1
        if (tag == "l-t" or "L" in cls) and a.get("lang") in LANGS: self.langs.add(a["lang"])


def scan(path):
    s = Scan(); s.feed(pathlib.Path(path).read_text(encoding="utf-8")); s.close(); return s


def git_date(path, root=ROOT):
    """The date (YYYY-MM-DD) of the last commit that changed the file; None when git cannot say it truthfully (shallow clone, not tracked, no git)."""
    try:
        if subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=root, capture_output=True, text=True).stdout.strip() != "false": return None
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], cwd=root, capture_output=True, text=True).stdout.strip()
        return out if re.fullmatch(r"\d{4}-\d\d-\d\d", out) else None
    except Exception:
        return None


def decks(src=EX):
    names = sorted(p.stem for p in pathlib.Path(src).glob("*.html") if p.name != "index.html")
    return [n for n in ORDER if n in names] + [n for n in names if n not in ORDER]


def collect(src=EX, out=None, dates=True):
    """The catalogue: one dict per presentation, in the order of the page. `out`: the folder whose esikatselu/ holds the previews."""
    out = pathlib.Path(out) if out else None; res = []
    for n in decks(src):
        p = pathlib.Path(src) / f"{n}.html"; s = scan(p); r = s.root
        d = {"id": n, "file": f"{n}.html", "slides": s.slides or s.scenes, "kind": "slides" if s.slides else "scenes", "steps": s.steps, "read": s.kalvot,
             "langs": [l for l in LANGS if l in s.langs],
             "group": int(r["data-ryhma"]) if (r.get("data-ryhma") or "").isdigit() else None,
             "minutes": int(r["data-kesto"]) if (r.get("data-kesto") or "").isdigit() else None,
             "updated": git_date(p) if dates else None, "preview": {}, "_ids": s.ids}
        for f in FIELDS: d[f] = {l: (r.get(f"data-{l}-{f}") or "").strip() for l in LANGS}
        for l in LANGS:
            if out and (out / "esikatselu" / f"{n}-{l}.webp").is_file(): d["preview"][l] = f"esikatselu/{n}-{l}.webp"
        res.append(d)
    return res


def validate(cat):
    """Every presentation has every field, a group that exists, and slides whose ids are unique. Returns the list of faults."""
    errs = []
    for d in cat:
        n = d["id"]
        for f in FIELDS:
            for l in LANGS:
                if not d[f][l]: errs.append(f"{n}: data-{l}-{f} is missing on <html>")
        if d["group"] not in GROUPS: errs.append(f"{n}: data-ryhma is {d['group']!r}; it must be one of {sorted(GROUPS)}")
        if not d["minutes"]: errs.append(f"{n}: data-kesto (minutes, the presenter's estimate) is missing on <html>")
        if not d["slides"]: errs.append(f"{n}: no slide (section.slide) and no scene (g.scene) was found")
        if sorted(d["langs"]) != sorted(LANGS): errs.append(f"{n}: both languages are not found in the text (found {d['langs']})")
        if len(set(d["_ids"])) != len(d["_ids"]): errs.append(f"{n}: two slides have the same id")
    return errs


def date_text(iso, lang):
    y, m, dd = iso.split("-")
    return f"{int(dd)}.{int(m)}.{y}" if lang == "fi" else f"{int(dd)} {MONTHS[int(m) - 1]} {y}"


def lt(fi, en):
    return f'<l-t lang="fi">{fi}</l-t><l-t lang="en">{en}</l-t>'


def card(d):
    e = html.escape
    t = lambda key, **kw: lt(*(e(x.format(**{k: (e(v) if isinstance(v, str) else v) for k, v in kw.items()})) for x in TXT[key]))
    pre = "".join(f'<l-t lang="{l}"><img class="pre" src="{e(d["preview"][l])}" alt="" width="480" height="270" loading="lazy" decoding="async"></l-t>' for l in LANGS if l in d["preview"])
    meta = [t("minutes", n=d["minutes"]), t("scenes" if d["kind"] == "scenes" else "slides", n=d["slides"]),
            lt(*(e(TXT["audience"][i].format(s=d["yleisö"][l])) for i, l in enumerate(LANGS)))]
    if d["langs"] != list(LANGS): meta.append(" · ".join(l.upper() for l in d["langs"]))      # said only when a language is missing: the lead says "all in Finnish and in English"
    btn = f'<a class="btn" href="{e(d["file"])}">{t("present")}</a>' + (f'<a class="btn alt" href="{e(d["file"])}?tila=lue">{t("read")}</a>' if d["read"] else "")
    return (f'<li class="card" id="{e(d["id"])}">{"<div class=pic>" + pre + "</div>" if pre else ""}<div class="txt"><h3>{lt(e(d["title"]["fi"]), e(d["title"]["en"]))}</h3>'
            f'<p class="q">{lt(e(d["kysymys"]["fi"]), e(d["kysymys"]["en"]))}</p>'
            f'<ul class="meta">{"".join("<li>" + m + "</li>" for m in meta)}</ul><p class="btns">{btn}</p></div></li>')


def cards_html(cat):
    out = []
    for g, (fi, en) in GROUPS.items():
        ds = [d for d in cat if d["group"] == g]
        if ds: out.append(f'<section class="grp" aria-labelledby="g{g}"><h2 id="g{g}">{lt(html.escape(fi), html.escape(en))}</h2><ul class="cards">\n' + "\n".join(card(d) for d in ds) + "\n</ul></section>")
    return "\n".join(out)


def render_index(src=EX, out=None, dates=True):
    """(index.html as it is published, the catalogue). The template is src/index.html; its line <!--KORTIT--> becomes the cards."""
    cat = collect(src, out, dates); tpl = (pathlib.Path(src) / "index.html").read_text(encoding="utf-8")
    if tpl.count(MARK) != 1: raise SystemExit(f"{MARK} must appear exactly once in {src}/index.html")
    return tpl.replace(MARK, cards_html(cat)), cat


def build(out, src=EX):
    """Called by build.py after the presentations are copied into `out` (site/esitykset). Returns a list of faults (empty: the files are written)."""
    cat = collect(src, out)
    errs = validate(cat)
    if errs: return errs
    page, cat = render_index(src, out)
    pub = [{k: v for k, v in d.items() if not k.startswith("_")} for d in cat]
    out = pathlib.Path(out)
    (out / "esitykset.json").write_text(json.dumps(pub, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (out / "index.html").write_text(page, encoding="utf-8")
    return []


def main():
    args = sys.argv[1:]
    cat = collect()
    errs = validate(cat)
    for e in errs: print("ERROR", e)
    if "--write" in args:
        if errs: sys.exit(1)
        out = pathlib.Path(args[args.index("--write") + 1]); out.mkdir(parents=True, exist_ok=True)
        sys.exit(1 if build(out) else 0)
    for d in cat: print(f'{d["id"]:36} group {d["group"]}  {d["slides"]:3} {d["kind"]}  {d["steps"]:3} steps  {d["minutes"]} min  {",".join(d["langs"])}  {d["updated"]}')
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
